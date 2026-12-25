from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.db.models import Count, Max, Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.translation import get_language
from django.utils.translation import gettext as _
from django.views.decorators.http import require_POST

from wger.exercises.models import Exercise, Translation

from . import youtube
from .catalogue import EXERCISES
from .catalogue_es import SPANISH
from .models import GeneratedPlan, Playlist, PlaylistItem, YoutubeVideo
from .planner import DAYS, EQUIPMENT, GOALS, LEVELS, create_plan

BY_UUID = {e['uuid']: e for e in EXERCISES}


def _lang():
    return (get_language() or 'en')[:2]


def exercise_info(exercise: Exercise) -> dict:
    """Name (in the page language), form cues and picture of an exercise."""
    lang = _lang()
    entry = BY_UUID.get(str(exercise.uuid))
    if entry:
        if lang == 'es' and entry['key'] in SPANISH:
            name, cues = SPANISH[entry['key']]
        else:
            name = entry['it'] if lang == 'it' else entry['en']
            cues = entry['cues_it'] if lang == 'it' else entry['cues_en']
    else:
        translation = exercise.get_translation(lang)
        name = translation.name if translation else str(exercise.uuid)
        cues = []
    image = exercise.main_image or exercise.exerciseimage_set.first()
    return {'exercise': exercise, 'name': name, 'cues': cues, 'image': image.image.url if image else None,
            'entry': entry}


def videos_for(exercise: Exercise) -> list[YoutubeVideo]:
    """The exercise's videos: those in the page language first, then the English ones."""
    lang = _lang()
    videos = list(exercise.youtube_videos.all())
    videos.sort(key=lambda v: (v.language not in (lang, ''), v.language != 'en', not v.curated, v.id))
    return videos


def _my_playlists(user):
    return Playlist.objects.filter(user=user).order_by('name') if user.is_authenticated else []


@login_required
def index(request):
    return render(request, 'coach/index.html', {
        'plans': GeneratedPlan.objects.filter(user=request.user).select_related('routine')[:10],
        'playlists': Playlist.objects.filter(user=request.user).annotate(n=Count('items'))[:10],
        'video_count': YoutubeVideo.objects.count(),
    })


# ---------------------------------------------------------------- plan wizard

@login_required
def plan_new(request):
    answers = {'level': 'beginner', 'goal': 'muscle', 'equipment': 'gym', 'days': 3, 'weeks': 8}
    if request.method == 'POST':
        answers = {k: request.POST.get(k, '') for k in answers}
        try:
            answers['days'] = int(answers['days'])
            answers['weeks'] = int(answers['weeks'])
        except ValueError:
            answers['days'] = answers['weeks'] = 0
        valid = (answers['level'] in LEVELS and answers['goal'] in GOALS and answers['equipment'] in EQUIPMENT
                 and answers['days'] in DAYS and 4 <= answers['weeks'] <= 16)
        if not valid:
            messages.error(request, _('Please answer every question.'))
        else:
            try:
                plan = create_plan(request.user, answers['level'], answers['goal'], answers['equipment'],
                                   answers['days'], answers['weeks'])
            except LookupError:
                messages.error(request, _('The exercise database is still being downloaded. Try again in a few '
                                          'minutes.'))
            else:
                messages.success(request, _('Your plan is ready. It is also in Training → Routines.'))
                return redirect('coach:plan', pk=plan.pk)
    return render(request, 'coach/plan_new.html', {'answers': answers, 'days_choices': DAYS})


def _config_value(entry, name):
    config = getattr(entry, f'{name}_set').filter(iteration=1).first()
    if config is None or config.value is None:
        return None
    value = config.value
    return int(value) if value == int(value) else float(value)


def _plan_days(routine):
    days = []
    for day in routine.days.all().order_by('order'):
        rows = []
        for slot in day.slots.all().order_by('order'):
            for entry in slot.entries.all().select_related('exercise', 'repetition_unit'):
                info = exercise_info(entry.exercise)
                videos = videos_for(entry.exercise)
                reps, reps_max = _config_value(entry, 'repetitionsconfig'), _config_value(entry, 'maxrepetitionsconfig')
                seconds = entry.repetition_unit_id == 3
                rows.append({
                    **info,
                    'sets': _config_value(entry, 'setsconfig'),
                    'reps': f'{reps}–{reps_max}' if reps_max and reps_max != reps else reps,
                    'seconds': seconds,
                    'rest': _config_value(entry, 'restconfig'),
                    'rir': _config_value(entry, 'rirconfig'),
                    'video': videos[0] if videos else None,
                })
        days.append({'day': day, 'rows': rows})
    return days


@login_required
def plan_detail(request, pk):
    plan = get_object_or_404(GeneratedPlan.objects.select_related('routine'), pk=pk, user=request.user)
    return render(request, 'coach/plan_detail.html', {
        'plan': plan,
        'days': _plan_days(plan.routine),
        'routine_url': reverse('manager:routine:view', kwargs={'pk': plan.routine_id}),
    })


@login_required
@require_POST
def plan_playlist(request, pk):
    plan = get_object_or_404(GeneratedPlan.objects.select_related('routine'), pk=pk, user=request.user)
    playlist = Playlist.objects.create(user=request.user, name=plan.routine.name or _('My plan'),
                                       description=_('Videos for every exercise of my plan'))
    seen = set()
    position = 0
    for day in _plan_days(plan.routine):
        for row in day['rows']:
            video = row['video']
            if video and video.youtube_id not in seen:
                seen.add(video.youtube_id)
                position += 1
                PlaylistItem.objects.create(playlist=playlist, youtube_id=video.youtube_id, title=video.title,
                                            channel=video.channel, exercise=row['exercise'], position=position)
    messages.success(request, _('Playlist created with %(n)d videos.') % {'n': position})
    return redirect('coach:playlist', pk=playlist.pk)


# ---------------------------------------------------------------- exercises and their videos

def _search_exercises(query, lang):
    translations = Translation.objects.filter(
        Q(name__icontains=query) | Q(alias__alias__icontains=query)
    ).filter(language__short_name__in={lang, 'en'}).values_list('exercise_id', flat=True)
    ids = list(dict.fromkeys(translations))[:60]
    return list(Exercise.objects.filter(id__in=ids))


@login_required
def exercises(request):
    query = request.GET.get('q', '').strip()[:80]
    lang = _lang()
    if query:
        found = _search_exercises(query, lang)
        groups = [(_('Results'), [exercise_info(e) for e in found])]
    else:
        by_uuid = {str(e.uuid): e for e in Exercise.objects.filter(uuid__in=list(BY_UUID))}
        labels = {'bodyweight': _('No equipment'), 'dumbbells': _('Dumbbells and kettlebells'), 'gym': _('Gym')}
        groups = []
        for kit, label in labels.items():
            items = [exercise_info(by_uuid[e['uuid']]) for e in EXERCISES
                     if e['equipment'] == kit and e['uuid'] in by_uuid]
            groups.append((label, items))
    counts = dict(YoutubeVideo.objects.values_list('exercise_id').annotate(n=Count('id')))
    for _label, items in groups:
        for item in items:
            item['videos'] = counts.get(item['exercise'].id, 0)
    return render(request, 'coach/exercises.html', {'groups': groups, 'query': query})


@login_required
def exercise_detail(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk)
    info = exercise_info(exercise)
    lang = _lang()
    translation = exercise.get_translation(lang)
    query = request.GET.get('q')
    results = None
    if query is not None:
        query = query.strip()[:120] or info['name']
        results = youtube.search(query, lang)
    elif request.GET.get('search'):
        query = f"{info['name']} {_('proper form')}"
        results = youtube.search(query, lang)
    return render(request, 'coach/exercise.html', {
        **info,
        'description': translation.description if translation else '',
        'videos': videos_for(exercise),
        'playlists': _my_playlists(request.user),
        'query': query,
        'results': results,
        'wger_url': reverse('exercise:exercise:view', kwargs={'pk': exercise.pk}),
    })


@login_required
@require_POST
def video_add(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk)
    video_id = youtube.parse_id(request.POST.get('url', ''))
    if not video_id:
        messages.error(request, _('That is not a YouTube link.'))
        return redirect('coach:exercise', pk=pk)
    info = youtube.oembed(video_id)
    if not info:
        messages.error(request, _('YouTube does not allow this video to be shown here, or it does not exist.'))
        return redirect('coach:exercise', pk=pk)
    language = request.POST.get('language', '')[:5]
    try:
        YoutubeVideo.objects.create(exercise=exercise, youtube_id=video_id, title=info['title'],
                                    channel=info['channel'], language=language, added_by=request.user)
    except IntegrityError:
        messages.info(request, _('This video is already there.'))
    else:
        messages.success(request, _('Video added.'))
    return redirect('coach:exercise', pk=pk)


@login_required
@require_POST
def video_delete(request, pk):
    video = get_object_or_404(YoutubeVideo, pk=pk)
    if not (request.user.is_superuser or (video.added_by_id == request.user.id and not video.curated)):
        raise Http404
    exercise_id = video.exercise_id
    video.delete()
    messages.success(request, _('Video removed.'))
    return redirect('coach:exercise', pk=exercise_id)


# ---------------------------------------------------------------- playlists

@login_required
def playlists(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()[:80]
        if name:
            playlist = Playlist.objects.create(user=request.user, name=name,
                                               description=request.POST.get('description', '').strip()[:300])
            return redirect('coach:playlist', pk=playlist.pk)
        messages.error(request, _('Give the playlist a name.'))
    return render(request, 'coach/playlists.html', {
        'playlists': Playlist.objects.filter(user=request.user).annotate(n=Count('items')),
    })


@login_required
def playlist_detail(request, pk):
    playlist = get_object_or_404(Playlist, pk=pk, user=request.user)
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()[:80]
        if name:
            playlist.name = name
            playlist.description = request.POST.get('description', '').strip()[:300]
            playlist.save()
            messages.success(request, _('Saved.'))
        return redirect('coach:playlist', pk=pk)
    items = list(playlist.items.select_related('exercise'))
    query = request.GET.get('q')
    results = youtube.search(query, _lang()) if query else None
    ids = [i.youtube_id for i in items]
    return render(request, 'coach/playlist.html', {
        'playlist': playlist,
        'items': items,
        'ids': ids,
        'query': query or '',
        'results': results,
    })


def _safe_next(request, fallback):
    target = request.POST.get('next', '')
    return target if target.startswith('/') and not target.startswith('//') else fallback


@login_required
@require_POST
def playlist_add(request):
    """Adds a video to one of my playlists (or to a new one), from anywhere in the coach."""
    video_id = youtube.parse_id(request.POST.get('video', ''))
    choice = request.POST.get('playlist', '')
    if choice == 'new':
        name = request.POST.get('new_name', '').strip()[:80] or _('My playlist')
        playlist = Playlist.objects.create(user=request.user, name=name)
    else:
        playlist = get_object_or_404(Playlist, pk=choice or 0, user=request.user)
    fallback = reverse('coach:playlist', kwargs={'pk': playlist.pk})
    if not video_id:
        messages.error(request, _('That is not a YouTube link.'))
        return redirect(_safe_next(request, fallback))
    title, channel = request.POST.get('title', '')[:200], request.POST.get('channel', '')[:100]
    if not title:
        info = youtube.oembed(video_id)
        if not info:
            messages.error(request, _('YouTube does not allow this video to be shown here, or it does not exist.'))
            return redirect(_safe_next(request, fallback))
        title, channel = info['title'], info['channel']
    exercise = Exercise.objects.filter(pk=request.POST.get('exercise') or 0).first()
    last = playlist.items.aggregate(m=Max('position'))['m'] or 0
    PlaylistItem.objects.create(playlist=playlist, youtube_id=video_id, title=title, channel=channel,
                                exercise=exercise, position=last + 1)
    playlist.save()  # bumps "updated"
    messages.success(request, _('Added to "%(name)s".') % {'name': playlist.name})
    return redirect(_safe_next(request, fallback))


@login_required
@require_POST
def playlist_item(request, pk):
    item = get_object_or_404(PlaylistItem, pk=pk, playlist__user=request.user)
    playlist = item.playlist
    action = request.POST.get('action')
    items = list(playlist.items.all())
    index = next(i for i, x in enumerate(items) if x.pk == item.pk)
    if action == 'remove':
        item.delete()
        items.pop(index)
    elif action == 'up' and index > 0:
        items[index - 1], items[index] = items[index], items[index - 1]
    elif action == 'down' and index < len(items) - 1:
        items[index + 1], items[index] = items[index], items[index + 1]
    for position, x in enumerate(items, start=1):
        if x.position != position:
            x.position = position
            x.save(update_fields=['position'])
    playlist.save()
    return redirect('coach:playlist', pk=playlist.pk)


@login_required
@require_POST
def playlist_delete(request, pk):
    playlist = get_object_or_404(Playlist, pk=pk, user=request.user)
    playlist.delete()
    messages.success(request, _('Playlist deleted.'))
    return redirect('coach:playlists')
