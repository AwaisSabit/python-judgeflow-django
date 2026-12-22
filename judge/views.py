"""Pages and JSON endpoints for JudgeFlow.

Hidden test cases are only ever exposed to teachers. Student-facing
responses include sample test details and, for hidden tests, nothing
more than pass/fail.
"""

import json

from django.conf import settings
from django.contrib import messages
from django.contrib.auth import get_user_model, login
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.http import Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from . import progress
from .forms import ExerciseForm, RegisterForm, TestCaseForm
from .grading import grade_submission
from .models import (
    Exercise,
    HintReveal,
    Profile,
    SolutionView,
    Submission,
    TestCase,
    is_teacher,
)
from .runner import run_code
from .similarity import flagged_pairs

User = get_user_model()


def health(request):
    return JsonResponse({'status': 'ok', 'version': settings.JUDGEFLOW_VERSION})


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            Profile.objects.create(user=user, is_teacher=False)
            login(request, user)
            messages.success(request, 'Welcome to JudgeFlow. Pick an exercise to start.')
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'judge/register.html', {'form': form})


def _visible_exercises(request):
    if is_teacher(request.user):
        return Exercise.objects.all()
    return Exercise.objects.filter(is_published=True)


def exercise_list(request):
    exercises = _visible_exercises(request)
    query = request.GET.get('q', '').strip()
    difficulty = request.GET.get('difficulty', '')
    topic = request.GET.get('topic', '')
    sort = request.GET.get('sort', 'title')
    if query:
        exercises = exercises.filter(
            Q(title__icontains=query)
            | Q(description__icontains=query)
            | Q(tags__icontains=query)
            | Q(topic__icontains=query)
        )
    if difficulty in Exercise.Difficulty.values:
        exercises = exercises.filter(difficulty=difficulty)
    if topic:
        exercises = exercises.filter(topic=topic)
    exercises = exercises.annotate(
        attempt_count=Count('submissions'),
        accepted_count=Count(
            'submissions',
            filter=Q(submissions__verdict=Submission.Verdict.ACCEPTED),
        ),
    )
    if sort == 'points':
        exercises = exercises.order_by('-points', 'title')
    elif sort == 'acceptance':
        exercises = exercises.order_by('-accepted_count', 'title')
    elif sort == 'newest':
        exercises = exercises.order_by('-created_at')
    else:
        exercises = exercises.order_by('difficulty', 'title')

    topics = (
        Exercise.objects.filter(is_published=True)
        .exclude(topic='')
        .values_list('topic', flat=True)
        .distinct()
        .order_by('topic')
    )
    paginator = Paginator(exercises, 12)
    page = paginator.get_page(request.GET.get('page'))

    solved = set()
    attempted = set()
    best = {}
    if request.user.is_authenticated:
        solved = progress.solved_exercise_ids(request.user)
        attempted = progress.attempted_exercise_ids(request.user)
        best = progress.effective_scores(request.user)
    for exercise in page:
        exercise.is_solved = exercise.id in solved
        exercise.is_attempted = exercise.id in attempted
        exercise.best_score = best.get(exercise.id)
        exercise.acceptance_rate = (
            round(100 * exercise.accepted_count / exercise.attempt_count)
            if exercise.attempt_count
            else None
        )
    return render(
        request,
        'judge/exercise_list.html',
        {
            'page': page,
            'topics': topics,
            'query': query,
            'difficulty': difficulty,
            'topic': topic,
            'sort': sort,
            'total_count': paginator.count,
        },
    )


def _get_exercise(request, slug):
    exercise = get_object_or_404(Exercise, slug=slug)
    if not exercise.is_published and not is_teacher(request.user):
        raise Http404('Exercise not found.')
    return exercise


@login_required
def exercise_detail(request, slug):
    exercise = _get_exercise(request, slug)
    last_submission = (
        Submission.objects.filter(exercise=exercise, student=request.user).first()
    )
    revealed = set(
        HintReveal.objects.filter(exercise=exercise, student=request.user)
        .values_list('hint_index', flat=True)
    )
    hints = [
        {'index': index, 'text': text if index in revealed else None}
        for index, text in enumerate(exercise.hint_list)
    ]
    return render(
        request,
        'judge/exercise_detail.html',
        {
            'exercise': exercise,
            'sample_tests': exercise.sample_tests(),
            'hidden_count': exercise.hidden_tests().count(),
            'initial_code': last_submission.code
            if last_submission
            else exercise.starter_code,
            'hints': hints,
            'stats': progress.exercise_stats(exercise),
            'my_submissions': Submission.objects.filter(
                exercise=exercise, student=request.user
            )[:10],
            # The commented solution unlocks after the first submission.
            # Only the unlock flag is sent; the code itself is fetched
            # from the solution endpoint, which re-checks the rule.
            'solution_available': bool(exercise.solution_code),
            'solution_unlocked': is_teacher(request.user)
            or Submission.objects.filter(
                exercise=exercise, student=request.user
            ).exists(),
            'solution_viewed': SolutionView.objects.filter(
                exercise=exercise, student=request.user
            ).exists(),
        },
    )


def _json_body(request):
    try:
        return json.loads(request.body.decode('utf-8') or '{}')
    except (ValueError, UnicodeDecodeError):
        return {}


def _check_code_size(code):
    if len(code) > settings.RUNNER_MAX_CODE_CHARS:
        return JsonResponse(
            {'error': 'Code is too long.'}, status=400
        )
    if not code.strip():
        return JsonResponse({'error': 'Write some code first.'}, status=400)
    return None


@login_required
@require_POST
def run_custom(request, slug):
    """Run code with custom input. Not graded, nothing stored."""
    exercise = _get_exercise(request, slug)
    data = _json_body(request)
    code = data.get('code', '')
    problem = _check_code_size(code)
    if problem:
        return problem
    result = run_code(
        code, data.get('stdin', ''), exercise.time_limit_seconds
    )
    return JsonResponse(
        {
            'status': result.status,
            'stdout': result.stdout,
            'stderr': result.stderr,
            'runtime_ms': result.runtime_ms,
            'message': result.message,
        }
    )


@login_required
@require_POST
def submit(request, slug):
    exercise = _get_exercise(request, slug)
    if not exercise.test_cases.exists():
        return JsonResponse(
            {'error': 'This exercise has no test cases yet.'}, status=400
        )
    data = _json_body(request)
    code = data.get('code', '')
    problem = _check_code_size(code)
    if problem:
        return problem
    submission = grade_submission(exercise, request.user, code)
    tests = []
    for result in submission.test_results.select_related('test_case'):
        if result.test_case.is_sample:
            tests.append(
                {
                    'sample': True,
                    'passed': result.passed,
                    'stdin': result.test_case.stdin,
                    'expected': result.test_case.expected_stdout,
                    'actual': result.actual_stdout,
                    'stderr': result.stderr,
                }
            )
        else:
            # Hidden tests: pass/fail only, never the data.
            tests.append({'sample': False, 'passed': result.passed})
    return JsonResponse(
        {
            'submission_id': submission.id,
            'verdict': submission.verdict,
            'verdict_display': submission.get_verdict_display(),
            'score': submission.score,
            'points': exercise.points,
            'tests_passed': submission.tests_passed,
            'tests_total': submission.tests_total,
            'runtime_ms': submission.runtime_ms,
            'message': submission.message,
            'tests': tests,
        }
    )


@login_required
@require_POST
def reveal_hint(request, slug, index):
    exercise = _get_exercise(request, slug)
    hints = exercise.hint_list
    if index < 0 or index >= len(hints):
        raise Http404('Hint not found.')
    HintReveal.objects.get_or_create(
        exercise=exercise, student=request.user, hint_index=index
    )
    return JsonResponse({'index': index, 'text': hints[index]})


@login_required
def view_solution(request, slug):
    """Return the commented solution, locked until first submission."""
    exercise = _get_exercise(request, slug)
    if not exercise.solution_code:
        raise Http404('No solution for this exercise.')
    if not is_teacher(request.user):
        has_submitted = Submission.objects.filter(
            exercise=exercise, student=request.user
        ).exists()
        if not has_submitted:
            return JsonResponse(
                {
                    'error': 'Submit your own attempt first. '
                    'The commented solution unlocks after your first submission.'
                },
                status=403,
            )
        view_record, created = SolutionView.objects.get_or_create(
            exercise=exercise, student=request.user
        )
        if not created:
            view_record.view_count += 1
            view_record.save(update_fields=['view_count'])
    return JsonResponse(
        {
            'solution_code': exercise.solution_code,
            'explanation': exercise.solution_explanation,
        }
    )


@login_required
def dashboard(request):
    student = request.user
    solved_ids = progress.solved_exercise_ids(student)
    solved = Exercise.objects.filter(id__in=solved_ids)
    by_difficulty = {
        difficulty: solved.filter(difficulty=difficulty).count()
        for difficulty in Exercise.Difficulty.values
    }
    by_topic = list(
        solved.exclude(topic='')
        .values('topic')
        .annotate(total=Count('id'))
        .order_by('-total', 'topic')
    )
    return render(
        request,
        'judge/dashboard.html',
        {
            'points': progress.total_points(student),
            'solved_count': len(solved_ids),
            'by_difficulty': by_difficulty,
            'by_topic': by_topic,
            'streak': progress.current_streak(student),
            'recent': Submission.objects.filter(student=student)
            .select_related('exercise')[:10],
            'published_total': Exercise.objects.filter(is_published=True).count(),
        },
    )


def leaderboard(request):
    return render(
        request, 'judge/leaderboard.html', {'entries': progress.leaderboard()}
    )


@login_required
def my_submissions(request):
    submissions = Submission.objects.filter(student=request.user).select_related(
        'exercise'
    )
    paginator = Paginator(submissions, 20)
    page = paginator.get_page(request.GET.get('page'))
    return render(request, 'judge/submissions.html', {'page': page})


@login_required
def submission_detail(request, pk):
    submission = get_object_or_404(
        Submission.objects.select_related('exercise', 'student'), pk=pk
    )
    teacher = is_teacher(request.user)
    if submission.student_id != request.user.id and not teacher:
        raise Http404('Submission not found.')
    results = []
    for result in submission.test_results.select_related('test_case'):
        show_data = teacher or result.test_case.is_sample
        results.append(
            {
                'result': result,
                'show_data': show_data,
            }
        )
    return render(
        request,
        'judge/submission_detail.html',
        {'submission': submission, 'results': results, 'teacher_view': teacher},
    )


# --- Teacher pages ---------------------------------------------------


def teacher_required(view):
    from functools import wraps

    @wraps(view)
    @login_required
    def wrapper(request, *args, **kwargs):
        if not is_teacher(request.user):
            raise Http404('Page not found.')
        return view(request, *args, **kwargs)

    return wrapper


@teacher_required
def teacher_dashboard(request):
    students = (
        User.objects.filter(profile__is_teacher=False)
        .select_related('profile')
        .order_by('username')
    )
    rows = []
    for student in students:
        rows.append(
            {
                'student': student,
                'points': progress.total_points(student),
                'solved': len(progress.solved_exercise_ids(student)),
                'attempts': Submission.objects.filter(student=student).count(),
                'streak': progress.current_streak(student),
            }
        )
    rows.sort(key=lambda row: -row['points'])
    exercises = Exercise.objects.annotate(
        attempt_count=Count('submissions', distinct=True),
        accepted_count=Count(
            'submissions',
            filter=Q(submissions__verdict=Submission.Verdict.ACCEPTED),
            distinct=True,
        ),
        solution_viewers=Count('solution_views', distinct=True),
    ).order_by('difficulty', 'title')
    return render(
        request,
        'judge/teacher_dashboard.html',
        {'rows': rows, 'exercises': exercises},
    )


@teacher_required
def exercise_create(request):
    if request.method == 'POST':
        form = ExerciseForm(request.POST)
        if form.is_valid():
            exercise = form.save(commit=False)
            exercise.created_by = request.user
            exercise.save()
            messages.success(request, 'Exercise created. Now add test cases.')
            return redirect('teacher_exercise_edit', slug=exercise.slug)
    else:
        form = ExerciseForm()
    return render(
        request, 'judge/exercise_form.html', {'form': form, 'creating': True}
    )


@teacher_required
def exercise_edit(request, slug):
    exercise = get_object_or_404(Exercise, slug=slug)
    if request.method == 'POST':
        form = ExerciseForm(request.POST, instance=exercise)
        if form.is_valid():
            form.save()
            messages.success(request, 'Exercise saved.')
            return redirect('teacher_exercise_edit', slug=exercise.slug)
    else:
        form = ExerciseForm(instance=exercise)
    return render(
        request,
        'judge/exercise_form.html',
        {
            'form': form,
            'exercise': exercise,
            'test_cases': exercise.test_cases.all(),
            'test_form': TestCaseForm(),
            'stats': progress.exercise_stats(exercise),
        },
    )


@teacher_required
@require_POST
def exercise_delete(request, slug):
    exercise = get_object_or_404(Exercise, slug=slug)
    exercise.delete()
    messages.success(request, 'Exercise deleted.')
    return redirect('teacher_dashboard')


@teacher_required
@require_POST
def test_case_add(request, slug):
    exercise = get_object_or_404(Exercise, slug=slug)
    form = TestCaseForm(request.POST)
    if form.is_valid():
        test_case = form.save(commit=False)
        test_case.exercise = exercise
        if not test_case.order:
            test_case.order = exercise.test_cases.count() + 1
        test_case.save()
        messages.success(request, 'Test case added.')
    else:
        messages.error(request, 'Test case was not added. Check the fields.')
    return redirect('teacher_exercise_edit', slug=slug)


@teacher_required
@require_POST
def test_case_delete(request, slug, pk):
    test_case = get_object_or_404(TestCase, pk=pk, exercise__slug=slug)
    test_case.delete()
    messages.success(request, 'Test case deleted.')
    return redirect('teacher_exercise_edit', slug=slug)


@teacher_required
def exercise_submissions(request, slug):
    exercise = get_object_or_404(Exercise, slug=slug)
    submissions = exercise.submissions.select_related('student')
    paginator = Paginator(submissions, 30)
    page = paginator.get_page(request.GET.get('page'))
    return render(
        request,
        'judge/exercise_submissions.html',
        {'exercise': exercise, 'page': page, 'stats': progress.exercise_stats(exercise)},
    )


@teacher_required
def exercise_similarity(request, slug):
    exercise = get_object_or_404(Exercise, slug=slug)
    accepted = exercise.submissions.filter(
        verdict=Submission.Verdict.ACCEPTED
    ).select_related('student')
    pairs = flagged_pairs(list(accepted))
    return render(
        request,
        'judge/exercise_similarity.html',
        {'exercise': exercise, 'pairs': pairs},
    )
