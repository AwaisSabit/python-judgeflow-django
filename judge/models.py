"""Data model for JudgeFlow.

A teacher publishes exercises. Each exercise has test cases: sample
tests are visible to students, hidden tests are never shown to them.
A student submission is graded against every test case and the
per-test outcome is stored so the student can review it later.
"""

from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Profile(models.Model):
    """Extra information about a user: teacher or student."""

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile'
    )
    is_teacher = models.BooleanField(
        default=False,
        help_text='Teachers can create exercises and see hidden test cases.',
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        role = 'teacher' if self.is_teacher else 'student'
        return f'{self.user.username} ({role})'


def is_teacher(user):
    """Return True when the user may act as a teacher."""
    if not user or not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    profile = getattr(user, 'profile', None)
    return bool(profile and profile.is_teacher)


class Exercise(models.Model):
    class Difficulty(models.TextChoices):
        EASY = 'easy', 'Easy'
        MEDIUM = 'medium', 'Medium'
        HARD = 'hard', 'Hard'

    title = models.CharField(max_length=200)
    slug = models.SlugField(
        max_length=220, unique=True, blank=True,
        help_text='Leave empty to generate it from the title.',
    )
    description = models.TextField(
        help_text='Problem statement. Plain text; blank lines make paragraphs.'
    )
    input_format = models.TextField(blank=True)
    output_format = models.TextField(blank=True)
    difficulty = models.CharField(
        max_length=10, choices=Difficulty.choices, default=Difficulty.EASY
    )
    topic = models.CharField(max_length=80, blank=True, db_index=True)
    tags = models.CharField(
        max_length=200, blank=True, help_text='Comma separated, for example: loops, math'
    )
    points = models.PositiveIntegerField(default=100)
    starter_code = models.TextField(blank=True)
    solution_code = models.TextField(
        blank=True,
        help_text='Commented reference solution in teaching style. Students '
        'can view it only after their first submission on this exercise. '
        'Leave empty to hide the solution button.',
    )
    solution_explanation = models.TextField(
        blank=True,
        help_text='Short explanation of the approach, shown with the solution.',
    )
    hints = models.TextField(
        blank=True,
        help_text='One hint per line. Students reveal them one by one.',
    )
    hint_cost = models.PositiveIntegerField(
        default=0,
        help_text='Points deducted from the best score for each revealed hint. '
        'Zero means hints are free.',
    )
    time_limit_seconds = models.FloatField(
        default=2.0, help_text='Time limit for each test case, in seconds.'
    )
    is_published = models.BooleanField(default=False)
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='exercises_created',
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['difficulty', 'title']

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title) or 'exercise'
            slug = base
            counter = 2
            while Exercise.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base}-{counter}'
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    @property
    def tag_list(self):
        return [tag.strip() for tag in self.tags.split(',') if tag.strip()]

    @property
    def hint_list(self):
        return [line.strip() for line in self.hints.splitlines() if line.strip()]

    def sample_tests(self):
        return self.test_cases.filter(is_sample=True)

    def hidden_tests(self):
        return self.test_cases.filter(is_sample=False)


class TestCase(models.Model):
    exercise = models.ForeignKey(
        Exercise, on_delete=models.CASCADE, related_name='test_cases'
    )
    stdin = models.TextField(blank=True, help_text='Input fed to the program.')
    expected_stdout = models.TextField(
        blank=True, help_text='Exact expected output (trailing spaces are ignored).'
    )
    is_sample = models.BooleanField(
        default=False,
        help_text='Sample tests are visible to students. Hidden tests are not.',
    )
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        kind = 'sample' if self.is_sample else 'hidden'
        return f'{self.exercise.title} - {kind} test {self.pk}'


class Submission(models.Model):
    class Verdict(models.TextChoices):
        ACCEPTED = 'accepted', 'Accepted'
        WRONG_ANSWER = 'wrong_answer', 'Wrong Answer'
        TIME_LIMIT = 'time_limit', 'Time Limit Exceeded'
        RUNTIME_ERROR = 'runtime_error', 'Runtime Error'
        SYNTAX_ERROR = 'syntax_error', 'Syntax Error'

    exercise = models.ForeignKey(
        Exercise, on_delete=models.CASCADE, related_name='submissions'
    )
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='submissions'
    )
    code = models.TextField()
    verdict = models.CharField(max_length=20, choices=Verdict.choices)
    score = models.PositiveIntegerField(default=0)
    tests_passed = models.PositiveIntegerField(default=0)
    tests_total = models.PositiveIntegerField(default=0)
    runtime_ms = models.PositiveIntegerField(default=0)
    message = models.TextField(
        blank=True, help_text='Short explanation, for example the error text.'
    )
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.student.username} on {self.exercise.title}: {self.get_verdict_display()}'


class SubmissionTestResult(models.Model):
    """Outcome of one test case inside one submission.

    For hidden tests only the pass/fail flag is ever shown to the
    student; the actual output is stored for the teacher.
    """

    submission = models.ForeignKey(
        Submission, on_delete=models.CASCADE, related_name='test_results'
    )
    test_case = models.ForeignKey(
        TestCase, on_delete=models.CASCADE, related_name='results'
    )
    passed = models.BooleanField(default=False)
    actual_stdout = models.TextField(blank=True)
    stderr = models.TextField(blank=True)
    runtime_ms = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['test_case__order', 'test_case__id']

    def __str__(self):
        state = 'passed' if self.passed else 'failed'
        return f'{self.test_case} {state}'


class SolutionView(models.Model):
    """Records that a student opened the commented solution.

    The solution unlocks after the student's first submission on the
    exercise. There is no points penalty; this record exists so the
    teacher can see who looked at the solution.
    """

    exercise = models.ForeignKey(
        Exercise, on_delete=models.CASCADE, related_name='solution_views'
    )
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='solution_views'
    )
    first_viewed_at = models.DateTimeField(auto_now_add=True)
    view_count = models.PositiveIntegerField(default=1)

    class Meta:
        unique_together = [('exercise', 'student')]

    def __str__(self):
        return f'{self.student.username} viewed solution of {self.exercise.title}'


class HintReveal(models.Model):
    """Records that a student revealed a hint (for the point cost)."""

    exercise = models.ForeignKey(
        Exercise, on_delete=models.CASCADE, related_name='hint_reveals'
    )
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='hint_reveals'
    )
    hint_index = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [('exercise', 'student', 'hint_index')]

    def __str__(self):
        return f'{self.student.username} revealed hint {self.hint_index} on {self.exercise.title}'
