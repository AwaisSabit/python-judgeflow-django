"""Tests for points, streaks, leaderboard and similarity."""

from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from judge import progress
from judge.models import HintReveal, Submission
from judge.similarity import flagged_pairs, similarity

from .helpers import make_exercise, make_user


def add_submission(student, exercise, score, verdict='accepted', when=None):
    submission = Submission.objects.create(
        exercise=exercise, student=student, code='print(1)\n',
        verdict=verdict, score=score, tests_passed=3, tests_total=3,
    )
    if when is not None:
        Submission.objects.filter(pk=submission.pk).update(created_at=when)
        submission.created_at = when
    return submission


class ProgressTests(TestCase):
    def setUp(self):
        self.teacher = make_user('teacher', teacher=True)
        self.student = make_user('ali')
        self.exercise = make_exercise(self.teacher)
        self.other = make_exercise(
            self.teacher, title='Other', slug='other', points=50
        )

    def test_best_score_kept(self):
        add_submission(self.student, self.exercise, 33, 'wrong_answer')
        add_submission(self.student, self.exercise, 100)
        add_submission(self.student, self.exercise, 0, 'wrong_answer')
        self.assertEqual(progress.total_points(self.student), 100)

    def test_points_sum_across_exercises(self):
        add_submission(self.student, self.exercise, 100)
        add_submission(self.student, self.other, 50)
        self.assertEqual(progress.total_points(self.student), 150)

    def test_hint_cost_deducted_from_best(self):
        self.exercise.hint_cost = 10
        self.exercise.save()
        add_submission(self.student, self.exercise, 100)
        HintReveal.objects.create(
            exercise=self.exercise, student=self.student, hint_index=0
        )
        HintReveal.objects.create(
            exercise=self.exercise, student=self.student, hint_index=1
        )
        self.assertEqual(progress.total_points(self.student), 80)

    def test_hint_cost_never_below_zero(self):
        self.exercise.hint_cost = 60
        self.exercise.save()
        add_submission(self.student, self.exercise, 33, 'wrong_answer')
        HintReveal.objects.create(
            exercise=self.exercise, student=self.student, hint_index=0
        )
        self.assertEqual(progress.total_points(self.student), 0)

    def test_solved_and_attempted_sets(self):
        add_submission(self.student, self.exercise, 100)
        add_submission(self.student, self.other, 0, 'wrong_answer')
        self.assertEqual(
            progress.solved_exercise_ids(self.student), {self.exercise.id}
        )
        self.assertEqual(
            progress.attempted_exercise_ids(self.student),
            {self.exercise.id, self.other.id},
        )

    def test_streak_counts_consecutive_days(self):
        today = timezone.localdate()
        for offset in (0, 1, 2, 4):
            when = timezone.now() - timedelta(days=offset)
            add_submission(self.student, self.exercise, 100, when=when)
        self.assertEqual(progress.current_streak(self.student, today=today), 3)

    def test_streak_alive_from_yesterday(self):
        today = timezone.localdate()
        add_submission(
            self.student, self.exercise, 100,
            when=timezone.now() - timedelta(days=1),
        )
        self.assertEqual(progress.current_streak(self.student, today=today), 1)

    def test_streak_zero_without_accepted(self):
        add_submission(self.student, self.exercise, 0, 'wrong_answer')
        self.assertEqual(progress.current_streak(self.student), 0)

    def test_leaderboard_ordering(self):
        fatima = make_user('fatima')
        ahmed = make_user('ahmed')
        add_submission(self.student, self.exercise, 100)
        add_submission(fatima, self.exercise, 100)
        add_submission(fatima, self.other, 50)
        add_submission(ahmed, self.exercise, 33, 'wrong_answer')
        entries = progress.leaderboard()
        names = [entry['student'].username for entry in entries]
        self.assertEqual(names, ['fatima', 'ali', 'ahmed'])
        self.assertEqual(entries[0]['points'], 150)
        self.assertEqual(entries[0]['rank'], 1)

    def test_leaderboard_tie_goes_to_earliest(self):
        fatima = make_user('fatima')
        add_submission(
            fatima, self.exercise, 100,
            when=timezone.now() - timedelta(hours=2),
        )
        add_submission(self.student, self.exercise, 100)
        entries = progress.leaderboard()
        self.assertEqual(entries[0]['student'].username, 'fatima')

    def test_exercise_stats(self):
        fatima = make_user('fatima')
        add_submission(self.student, self.exercise, 100)
        add_submission(fatima, self.exercise, 0, 'wrong_answer')
        stats = progress.exercise_stats(self.exercise)
        self.assertEqual(stats['attempts'], 2)
        self.assertEqual(stats['acceptance_rate'], 50)
        self.assertEqual(stats['unique_students'], 2)
        self.assertEqual(len(stats['first_solvers']), 1)


class SimilarityTests(TestCase):
    def test_identical_code_scores_one(self):
        code = 'a = int(input())\nprint(a + 1)\n'
        self.assertEqual(similarity(code, code), 1.0)

    def test_renamed_variables_still_similar(self):
        first = 'total = 0\nfor i in range(5):\n    total += i\nprint(total)\n'
        second = 'result = 0\nfor x in range(5):\n    result += x\nprint(result)\n'
        self.assertGreaterEqual(similarity(first, second), 0.85)

    def test_different_code_scores_low(self):
        first = 'print("hello")\n'
        second = (
            'numbers = [3, 1, 2]\nfor n in sorted(numbers):\n'
            '    if n > 1:\n        print(n * n)\n'
        )
        self.assertLess(similarity(first, second), 0.85)

    def test_flagged_pairs_only_different_students(self):
        teacher = make_user('teacher', teacher=True)
        ali = make_user('ali')
        fatima = make_user('fatima')
        exercise = make_exercise(teacher)
        code = 'a = int(input())\nb = int(input())\nprint(a + b)\n'
        subs = []
        for student in (ali, ali, fatima):
            subs.append(
                Submission.objects.create(
                    exercise=exercise, student=student, code=code,
                    verdict='accepted', score=100,
                    tests_passed=3, tests_total=3,
                )
            )
        pairs = flagged_pairs(subs)
        self.assertEqual(len(pairs), 1)
        self.assertEqual(pairs[0][2], 1.0)
