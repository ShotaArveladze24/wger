"""Adds the curated YouTube videos (videos.py) to the exercises in this database. Safe to run again."""

from django.core.management.base import BaseCommand

from wger.coach.catalogue import EXERCISES
from wger.coach.models import YoutubeVideo
from wger.coach.videos import VIDEOS
from wger.exercises.models import Exercise


class Command(BaseCommand):
    help = 'Add the curated YouTube exercise videos'

    def handle(self, **options):
        by_uuid = {str(e.uuid): e for e in Exercise.objects.filter(uuid__in=[x['uuid'] for x in EXERCISES])}
        added = missing = 0
        for entry in EXERCISES:
            exercise = by_uuid.get(entry['uuid'])
            if exercise is None:
                missing += 1
                continue
            for language, video_id, title, channel in VIDEOS.get(entry['key'], []):
                video, created = YoutubeVideo.objects.get_or_create(
                    exercise=exercise, youtube_id=video_id,
                    defaults={'title': title, 'channel': channel, 'language': language, 'curated': True})
                if created:
                    added += 1
                elif video.language != language and video.curated:
                    # the same video is curated for both languages: it suits everybody
                    video.language = ''
                    video.save(update_fields=['language'])
        self.stdout.write(f'coach-seed: {added} videos added, {missing} exercises not in this database yet')
