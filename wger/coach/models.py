from django.contrib.auth.models import User
from django.db import models
from django.utils.translation import gettext_lazy as _


class YoutubeVideo(models.Model):
    """A YouTube video showing how to do an exercise. Shared by everybody on this server."""

    exercise = models.ForeignKey('exercises.Exercise', on_delete=models.CASCADE, related_name='youtube_videos')
    youtube_id = models.CharField(max_length=11)
    title = models.CharField(max_length=200, blank=True)
    channel = models.CharField(max_length=100, blank=True)
    language = models.CharField(max_length=5, blank=True, help_text='Language spoken in the video, e.g. en or it')
    curated = models.BooleanField(default=False)
    added_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL, related_name='+')
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-curated', 'id']
        constraints = [
            models.UniqueConstraint(fields=['exercise', 'youtube_id'], name='coach_video_once_per_exercise'),
        ]

    def __str__(self):
        return f'{self.youtube_id} ({self.title})'


class Playlist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='coach_playlists')
    name = models.CharField(_('Name'), max_length=80)
    description = models.CharField(_('Description'), max_length=300, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-updated']

    def __str__(self):
        return self.name

    def video_ids(self):
        return [i.youtube_id for i in self.items.all()]


class PlaylistItem(models.Model):
    playlist = models.ForeignKey(Playlist, on_delete=models.CASCADE, related_name='items')
    youtube_id = models.CharField(max_length=11)
    title = models.CharField(max_length=200, blank=True)
    channel = models.CharField(max_length=100, blank=True)
    exercise = models.ForeignKey('exercises.Exercise', null=True, blank=True, on_delete=models.SET_NULL,
                                 related_name='+')
    position = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['position', 'id']


class GeneratedPlan(models.Model):
    """Remembers which wger routines the plan wizard made, and with which answers."""

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='coach_plans')
    routine = models.OneToOneField('manager.Routine', on_delete=models.CASCADE, related_name='coach_plan')
    level = models.CharField(max_length=20)
    goal = models.CharField(max_length=20)
    equipment = models.CharField(max_length=20)
    days_per_week = models.PositiveSmallIntegerField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created']
