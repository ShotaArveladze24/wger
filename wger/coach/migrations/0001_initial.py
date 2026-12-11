import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('exercises', '0040_alter_exercise_license_author_and_more'),
        ('manager', '0029_alter_workoutsession_options_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='YoutubeVideo',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('youtube_id', models.CharField(max_length=11)),
                ('title', models.CharField(blank=True, max_length=200)),
                ('channel', models.CharField(blank=True, max_length=100)),
                ('language', models.CharField(blank=True, help_text='Language spoken in the video, e.g. en or it',
                                              max_length=5)),
                ('curated', models.BooleanField(default=False)),
                ('created', models.DateTimeField(auto_now_add=True)),
                ('added_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL,
                                               related_name='+', to=settings.AUTH_USER_MODEL)),
                ('exercise', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE,
                                               related_name='youtube_videos', to='exercises.exercise')),
            ],
            options={'ordering': ['-curated', 'id']},
        ),
        migrations.AddConstraint(
            model_name='youtubevideo',
            constraint=models.UniqueConstraint(fields=('exercise', 'youtube_id'), name='coach_video_once_per_exercise'),
        ),
        migrations.CreateModel(
            name='Playlist',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=80, verbose_name='Name')),
                ('description', models.CharField(blank=True, max_length=300, verbose_name='Description')),
                ('created', models.DateTimeField(auto_now_add=True)),
                ('updated', models.DateTimeField(auto_now=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='coach_playlists',
                                           to=settings.AUTH_USER_MODEL)),
            ],
            options={'ordering': ['-updated']},
        ),
        migrations.CreateModel(
            name='PlaylistItem',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('youtube_id', models.CharField(max_length=11)),
                ('title', models.CharField(blank=True, max_length=200)),
                ('channel', models.CharField(blank=True, max_length=100)),
                ('position', models.PositiveIntegerField(default=0)),
                ('exercise', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL,
                                               related_name='+', to='exercises.exercise')),
                ('playlist', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='items',
                                               to='coach.playlist')),
            ],
            options={'ordering': ['position', 'id']},
        ),
        migrations.CreateModel(
            name='GeneratedPlan',
            fields=[
                ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('level', models.CharField(max_length=20)),
                ('goal', models.CharField(max_length=20)),
                ('equipment', models.CharField(max_length=20)),
                ('days_per_week', models.PositiveSmallIntegerField()),
                ('created', models.DateTimeField(auto_now_add=True)),
                ('routine', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='coach_plan',
                                                 to='manager.routine')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='coach_plans',
                                           to=settings.AUTH_USER_MODEL)),
            ],
            options={'ordering': ['-created']},
        ),
    ]
