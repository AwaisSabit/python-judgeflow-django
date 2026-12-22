"""Tests for grading verdicts and scoring."""

from django.test import TestCase

from judge.grading import grade_submission, normalize_output, outputs_match
from judge.models import Submission

from .helpers import SOLUTION, make_exercise, make_user


class OutputComparisonTests(TestCase):
    def test_exact_match(self):
        self.assertTrue(outputs_match('5\n', '5\n'))

    def test_trailing_spaces_ignored(self):
        self.assertTrue(outputs_match('5   \n6\t\n', '5\n6\n'))

    def test_trailing_blank_lines_ignored(self):
        self.assertTrue(outputs_match('5\n\n\n', '5\n'))

    def test_inner_spacing_matters(self):
        self.assertFalse(outputs_match('1  2\n', '1 2\n'))

    def test_case_matters(self):
        self.assertFalse(outputs_match('Hello\n', 'hello\n'))

    def test_normalize_empty(self):
        self.assertEqual(normalize_output(''), '')
        self.assertEqual(normalize_output('\n\n'), '')


class GradingTests(TestCase):
    def setUp(self):
        self.teacher = make_user('teacher', teacher=True)
        self.student = make_user('ali')
        self.exercise = make_exercise(self.teacher)

    def test_correct_solution_accepted_full_score(self):
        submission = grade_submission(self.exercise, self.student, SOLUTION)
        self.assertEqual(submission.verdict, Submission.Verdict.ACCEPTED)
        self.assertEqual(submission.score, 100)
        self.assertEqual(submission.tests_passed, 3)
        self.assertEqual(submission.tests_total, 3)

    def test_wrong_answer_verdict_and_zero_score(self):
        submission = grade_submission(
            self.exercise, self.student, 'print(999)\n'
        )
        self.assertEqual(submission.verdict, Submission.Verdict.WRONG_ANSWER)
        self.assertEqual(submission.score, 0)

    def test_partial_score(self):
        # Passes only the sample test (2 + 3 = 5).
        code = 'a = int(input())\nb = int(input())\nprint(5 if a == 2 else 999)\n'
        submission = grade_submission(self.exercise, self.student, code)
        self.assertEqual(submission.tests_passed, 1)
        self.assertEqual(submission.score, 33)

    def test_syntax_error_verdict(self):
        submission = grade_submission(self.exercise, self.student, 'print(\n')
        self.assertEqual(submission.verdict, Submission.Verdict.SYNTAX_ERROR)

    def test_runtime_error_verdict(self):
        submission = grade_submission(
            self.exercise, self.student, 'x = 1 / 0\n'
        )
        self.assertEqual(submission.verdict, Submission.Verdict.RUNTIME_ERROR)
        self.assertIn('ZeroDivisionError', submission.message)

    def test_blocked_import_is_runtime_error(self):
        submission = grade_submission(
            self.exercise, self.student, 'import os\nprint(5)\n'
        )
        self.assertEqual(submission.verdict, Submission.Verdict.RUNTIME_ERROR)
        self.assertEqual(submission.tests_passed, 0)

    def test_time_limit_verdict(self):
        self.exercise.time_limit_seconds = 0.3
        self.exercise.save()
        submission = grade_submission(
            self.exercise, self.student, 'while True:\n    pass\n'
        )
        self.assertEqual(submission.verdict, Submission.Verdict.TIME_LIMIT)

    def test_whitespace_tolerant_grading(self):
        code = 'a = int(input())\nb = int(input())\nprint(str(a + b) + "   ")\nprint()\n'
        submission = grade_submission(self.exercise, self.student, code)
        self.assertEqual(submission.verdict, Submission.Verdict.ACCEPTED)

    def test_results_stored_per_test(self):
        submission = grade_submission(self.exercise, self.student, SOLUTION)
        self.assertEqual(submission.test_results.count(), 3)
        self.assertTrue(all(r.passed for r in submission.test_results.all()))
