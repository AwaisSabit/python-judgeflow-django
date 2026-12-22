"""Admin registrations for JudgeFlow."""

from django.contrib import admin

from .models import (
    Exercise,
    HintReveal,
    Profile,
    SolutionView,
    Submission,
    SubmissionTestResult,
    TestCase,
)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'is_teacher', 'created_at']
    list_filter = ['is_teacher']
    search_fields = ['user__username']


class TestCaseInline(admin.TabularInline):
    model = TestCase
    extra = 0


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'difficulty',
        'topic',
        'points',
        'is_published',
        'created_by',
    ]
    list_filter = ['difficulty', 'topic', 'is_published']
    search_fields = ['title', 'description', 'tags']
    prepopulated_fields = {'slug': ('title',)}
    inlines = [TestCaseInline]


@admin.register(TestCase)
class TestCaseAdmin(admin.ModelAdmin):
    list_display = ['exercise', 'is_sample', 'order']
    list_filter = ['is_sample']


class SubmissionTestResultInline(admin.TabularInline):
    model = SubmissionTestResult
    extra = 0
    readonly_fields = ['test_case', 'passed', 'actual_stdout', 'stderr', 'runtime_ms']


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ['student', 'exercise', 'verdict', 'score', 'created_at']
    list_filter = ['verdict']
    search_fields = ['student__username', 'exercise__title']
    inlines = [SubmissionTestResultInline]


@admin.register(SolutionView)
class SolutionViewAdmin(admin.ModelAdmin):
    list_display = ['student', 'exercise', 'first_viewed_at', 'view_count']


@admin.register(HintReveal)
class HintRevealAdmin(admin.ModelAdmin):
    list_display = ['student', 'exercise', 'hint_index', 'created_at']
