"""URL configuration for JudgeFlow."""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('judge.urls')),
]
