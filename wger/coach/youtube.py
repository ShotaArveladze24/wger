"""Small YouTube helpers: read a video id from what people paste, check a video with oEmbed, search."""

import json
import logging
import re
import urllib.parse
import urllib.request

from django.core.cache import cache

logger = logging.getLogger(__name__)

ID_RE = re.compile(r'^[A-Za-z0-9_-]{11}$')
_URL_RES = [
    re.compile(r'(?:youtube\.com/(?:watch\?(?:.*&)?v=|embed/|shorts/|live/|v/)|youtu\.be/)([A-Za-z0-9_-]{11})'),
]
UA = 'Mozilla/5.0 (X11; Linux aarch64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'


def parse_id(text: str) -> str | None:
    """The 11-character video id in a YouTube link (or the id itself), else None."""
    text = (text or '').strip()
    if ID_RE.match(text):
        return text
    for regex in _URL_RES:
        m = regex.search(text)
        if m:
            return m.group(1)
    return None


def oembed(video_id: str) -> dict | None:
    """Title and channel of a public, embeddable video; None if it does not exist or cannot be embedded."""
    key = f'coach-oembed-{video_id}'
    hit = cache.get(key)
    if hit is not None:
        return hit or None
    url = 'https://www.youtube.com/oembed?format=json&url=' + urllib.parse.quote(
        f'https://www.youtube.com/watch?v={video_id}')
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=10) as r:
            data = json.load(r)
        info = {'title': data.get('title', '')[:200], 'channel': data.get('author_name', '')[:100]}
    except urllib.error.HTTPError as e:
        if e.code not in (401, 403, 404):
            logger.warning('YouTube oEmbed failed for %s: %s', video_id, e)
            return None
        info = {}
    except Exception as e:  # network trouble: do not remember the answer
        logger.warning('YouTube oEmbed failed for %s: %s', video_id, e)
        return None
    cache.set(key, info, 24 * 3600)
    return info or None


def _walk(node, out):
    if isinstance(node, dict):
        v = node.get('videoRenderer')
        if isinstance(v, dict) and 'videoId' in v:
            try:
                out.append({
                    'id': v['videoId'],
                    'title': ''.join(r.get('text', '') for r in v['title']['runs'])[:200],
                    'channel': v.get('ownerText', {}).get('runs', [{}])[0].get('text', '')[:100],
                    'length': v.get('lengthText', {}).get('simpleText', ''),
                })
            except (KeyError, IndexError, TypeError):
                pass
        for value in node.values():
            _walk(value, out)
    elif isinstance(node, list):
        for value in node:
            _walk(value, out)


def search(query: str, language: str = 'en', limit: int = 8) -> list[dict] | None:
    """Videos YouTube finds for the query, or None if YouTube could not be asked."""
    query = query.strip()[:120]
    if not query:
        return []
    key = 'coach-search-' + urllib.parse.quote(f'{language}:{query}')[:200]
    hit = cache.get(key)
    if hit is not None:
        return hit
    url = 'https://www.youtube.com/results?' + urllib.parse.urlencode(
        {'search_query': query, 'hl': language, 'gl': {'it': 'IT', 'es': 'ES'}.get(language, 'US')})
    headers = {'User-Agent': UA, 'Accept-Language': f'{language},en;q=0.8', 'Cookie': 'CONSENT=YES+1'}
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=15) as r:
            html = r.read().decode('utf-8', 'replace')
        m = re.search(r'var ytInitialData = (\{.*?\});</script>', html, re.S)
        if not m:
            logger.warning('YouTube search page had no results data')
            return None
        out = []
        _walk(json.loads(m.group(1)), out)
    except Exception as e:
        logger.warning('YouTube search failed: %s', e)
        return None
    seen, results = set(), []
    for item in out:
        if item['id'] not in seen:
            seen.add(item['id'])
            results.append(item)
    results = results[:limit]
    cache.set(key, results, 6 * 3600)
    return results
