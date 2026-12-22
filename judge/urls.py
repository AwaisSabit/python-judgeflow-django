"""URL routes for JudgeFlow."""

from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('', views.exercise_list, name='exercise_list'),
    path('healthz/', views.health, name='health'),
    path('register/', views.register, name='register'),
    path(
        'login/',
        auth_views.LoginView.as_view(template_name='judge/login.html'),
        name='login',
    ),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('leaderboard/', views.leaderboard, name='leaderboard'),
    path('submissions/', views.my_submissions, name='my_submissions'),
    path('submissions/<int:pk>/', views.submission_detail, name='submission_detail'),
    path('exercises/<slug:slug>/', views.exercise_detail, name='exercise_detail'),
    path('exercises/<slug:slug>/run/', views.run_custom, name='exercise_run'),
    path('exercises/<slug:slug>/submit/', views.submit, name='exercise_submit'),
    path('exercises/<slug:slug>/solution/', views.view_solution, name='view_solution'),
    path(
        'exercises/<slug:slug>/hints/<int:index>/',
        views.reveal_hint,
        name='reveal_hint',
    ),
    path('teacher/', views.teacher_dashboard, name='teacher_dashboard'),
    path('teacher/exercises/new/', views.exercise_create, name='teacher_exercise_create'),
    path(
        'teacher/exercises/<slug:slug>/',
        views.exercise_edit,
        name='teacher_exercise_edit',
    ),
    path(
        'teacher/exercises/<slug:slug>/delete/',
        views.exercise_delete,
        name='teacher_exercise_delete',
    ),
    path(
        'teacher/exercises/<slug:slug>/tests/add/',
        views.test_case_add,
        name='teacher_test_add',
    ),
    path(
        'teacher/exercises/<slug:slug>/tests/<int:pk>/delete/',
        views.test_case_delete,
        name='teacher_test_delete',
    ),
    path(
        'teacher/exercises/<slug:slug>/submissions/',
        views.exercise_submissions,
        name='teacher_exercise_submissions',
    ),
    path(
        'teacher/exercises/<slug:slug>/similarity/',
        views.exercise_similarity,
        name='teacher_exercise_similarity',
    ),
]
