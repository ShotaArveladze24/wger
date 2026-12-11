from django.urls import path

from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('plan/new/', views.plan_new, name='plan-new'),
    path('plan/<int:pk>/', views.plan_detail, name='plan'),
    path('plan/<int:pk>/playlist/', views.plan_playlist, name='plan-playlist'),
    path('exercises/', views.exercises, name='exercises'),
    path('exercise/<int:pk>/', views.exercise_detail, name='exercise'),
    path('exercise/<int:pk>/videos/add/', views.video_add, name='video-add'),
    path('video/<int:pk>/delete/', views.video_delete, name='video-delete'),
    path('playlists/', views.playlists, name='playlists'),
    path('playlists/add/', views.playlist_add, name='playlist-add'),
    path('playlist/<int:pk>/', views.playlist_detail, name='playlist'),
    path('playlist/<int:pk>/delete/', views.playlist_delete, name='playlist-delete'),
    path('playlist-item/<int:pk>/', views.playlist_item, name='playlist-item'),
]
