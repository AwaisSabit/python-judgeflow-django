"""Student progress: best scores, points, streaks and leaderboard.

Rules (also documented in the README):
- A student's score on an exercise is their best submission score,
  minus the exercise's hint cost for each hint they revealed
  (never below zero).
- Total points are the sum of those exercise scores.
- An exercise counts as solved when any submission was Accepted.
- The streak counts consecutive days, ending today or yesterday,
  with at least one Accepted submission.
- Leaderboard order: total points, then solved count, then whoever
  reached their current total earliest (their latest best-score
  submission time), then username.
"""

from collections import defaultdict
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.db.models import Count, Max
from django.utils import timezone

from .models import Exercise, HintReveal, Submission


def best_scores(student):
    """Map exercise_id -> best raw submission score for a student."""
    rows = (
        Submission.objects.filter(student=student)
        .values('exercise_id')
        .annotate(best=Max('score'))
    )
    return {row['exercise_id']: row['best'] or 0 for row in rows}


def hint_counts(student):
    rows = (
        HintReveal.objects.filter(student=student)
        .values('exercise_id')
        .annotate(total=Count('id'))
    )
    return {row['exercise_id']: row['total'] for row in rows}


def effective_scores(student):
    """Map exercise_id -> score after hint costs."""
    best = best_scores(student)
    hints = hint_counts(student)
    costs = dict(Exercise.objects.values_list('id', 'hint_cost'))
    return {
        exercise_id: max(0, score - costs.get(exercise_id, 0) * hints.get(exercise_id, 0))
        for exercise_id, score in best.items()
    }


def total_points(student):
    return sum(effective_scores(student).values())


def solved_exercise_ids(student):
    return set(
        Submission.objects.filter(
            student=student, verdict=Submission.Verdict.ACCEPTED
        ).values_list('exercise_id', flat=True)
    )


def attempted_exercise_ids(student):
    return set(
        Submission.objects.filter(student=student).values_list(
            'exercise_id', flat=True
        )
    )


def current_streak(student, today=None):
    today = today or timezone.localdate()
    # Convert each timestamp to local time so the day matches what
    # the student sees on their screen.
    days = {
        timezone.localtime(moment).date()
        for moment in Submission.objects.filter(
            student=student, verdict=Submission.Verdict.ACCEPTED
        ).values_list('created_at', flat=True)
    }
    start = today if today in days else today - timedelta(days=1)
    streak = 0
    day = start
    while day in days:
        streak += 1
        day -= timedelta(days=1)
    return streak


def leaderboard(limit=100):
    """Ranked list of students with points and solved counts."""
    User = get_user_model()
    students = User.objects.filter(profile__is_teacher=False).select_related('profile')
    entries = []
    for student in students:
        scores = effective_scores(student)
        solved = solved_exercise_ids(student)
        reached_at = (
            Submission.objects.filter(student=student)
            .order_by('-created_at')
            .values_list('created_at', flat=True)
            .first()
        )
        entries.append(
            {
                'student': student,
                'points': sum(scores.values()),
                'solved': len(solved),
                'reached_at': reached_at,
            }
        )
    far_future = timezone.now() + timedelta(days=36500)
    entries.sort(
        key=lambda entry: (
            -entry['points'],
            -entry['solved'],
            entry['reached_at'] or far_future,
            entry['student'].username,
        )
    )
    for index, entry in enumerate(entries[:limit], start=1):
        entry['rank'] = index
    return entries[:limit]


def exercise_stats(exercise):
    submissions = Submission.objects.filter(exercise=exercise)
    attempts = submissions.count()
    accepted = submissions.filter(verdict=Submission.Verdict.ACCEPTED).count()
    first_solvers = []
    seen = set()
    for submission in submissions.filter(
        verdict=Submission.Verdict.ACCEPTED
    ).order_by('created_at'):
        if submission.student_id not in seen:
            seen.add(submission.student_id)
            first_solvers.append(submission)
        if len(first_solvers) >= 5:
            break
    verdict_counts = defaultdict(int)
    for verdict in submissions.values_list('verdict', flat=True):
        verdict_counts[verdict] += 1
    return {
        'attempts': attempts,
        'accepted': accepted,
        'acceptance_rate': round(100 * accepted / attempts) if attempts else 0,
        'first_solvers': first_solvers,
        'verdict_counts': dict(verdict_counts),
        'unique_students': submissions.values('student').distinct().count(),
        'solution_viewers': exercise.solution_views.count(),
    }
