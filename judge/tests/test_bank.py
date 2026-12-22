"""Tests for the seeded exercise bank.

The whole-bank test runs every commented reference solution through
the real restricted runner against every sample and hidden test, so
a solution that does not pass its own tests fails the suite.
"""

from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from django.core.management import call_command
from django.test import TestCase

from judge.bank import EXERCISES
from judge.grading import outputs_match
from judge.models import Exercise, Submission, TestCase as JudgeTestCase
from judge.runner import run_code

EXPECTED_TOPICS = {
    'Input, Output and Arithmetic',
    'Conditions',
    'Loops',
    'Patterns',
    'Strings',
    'Lists',
    'Dictionaries',
    'Functions',
    'Math and Number Theory',
    'Searching and Sorting',
    'Recursion',
}


class BankShapeTests(TestCase):
    def test_at_least_100_exercises(self):
        self.assertGreaterEqual(len(EXERCISES), 100)

    def test_all_topics_covered_with_multiple_exercises(self):
        counts = Counter(exercise['topic'] for exercise in EXERCISES)
        self.assertEqual(set(counts), EXPECTED_TOPICS)
        for topic, count in counts.items():
            self.assertGreaterEqual(count, 6, topic)

    def test_difficulty_spread(self):
        counts = Counter(exercise['difficulty'] for exercise in EXERCISES)
        self.assertGreaterEqual(counts['easy'], 25)
        self.assertGreaterEqual(counts['medium'], 25)
        self.assertGreaterEqual(counts['hard'], 10)

    def test_every_exercise_complete(self):
        titles = set()
        for exercise in EXERCISES:
            self.assertNotIn(exercise['title'], titles)
            titles.add(exercise['title'])
            self.assertEqual(len(exercise['samples']), 2, exercise['title'])
            self.assertGreaterEqual(len(exercise['hidden']), 3, exercise['title'])
            self.assertTrue(exercise['description'].strip())
            self.assertTrue(exercise['input_format'].strip())
            self.assertTrue(exercise['output_format'].strip())
            self.assertTrue(exercise['hints'], exercise['title'])
            self.assertTrue(exercise['explanation'].strip())
            # Commented teaching-style solution.
            self.assertIn('#', exercise['solution'], exercise['title'])

    def test_no_brand_names_in_bank(self):
        banned = ['yemek', 'mugazi', 'ticzen', 'attendflow', 'jobboard',
                  'code asaan', 'codeasaan']
        for exercise in EXERCISES:
            text = ' '.join(
                str(exercise[key])
                for key in ('title', 'description', 'solution', 'explanation')
            ).lower()
            for word in banned:
                self.assertNotIn(word, text, exercise['title'])


class SeedTests(TestCase):
    def test_seed_creates_bank_and_is_idempotent(self):
        call_command('seed_demo', verbosity=0)
        self.assertGreaterEqual(Exercise.objects.count(), 100)
        self.assertEqual(
            JudgeTestCase.objects.count(),
            sum(
                len(e['samples']) + len(e['hidden']) for e in EXERCISES
            ),
        )
        submissions = Submission.objects.count()
        self.assertGreater(submissions, 0)
        # Second run changes nothing.
        call_command('seed_demo', verbosity=0)
        self.assertGreaterEqual(Exercise.objects.count(), 100)
        self.assertEqual(Submission.objects.count(), submissions)

    def test_seeded_solutions_pass_stored_tests(self):
        call_command('seed_demo', verbosity=0)
        jobs = []
        for exercise in Exercise.objects.prefetch_related('test_cases'):
            for test_case in exercise.test_cases.all():
                jobs.append(
                    (exercise.title, exercise.solution_code,
                     test_case.stdin, test_case.expected_stdout)
                )

        def check(job):
            title, solution, stdin_text, expected = job
            result = run_code(solution, stdin_text, 5)
            ok = result.status == 'ok' and outputs_match(
                result.stdout, expected
            )
            return title, ok, result

        failures = []
        with ThreadPoolExecutor(max_workers=8) as pool:
            for title, ok, result in pool.map(check, jobs):
                if not ok:
                    failures.append((title, result.status, result.stdout))
        self.assertEqual(failures, [])

    def test_seeded_exercises_have_solutions_and_samples(self):
        call_command('seed_demo', verbosity=0)
        for exercise in Exercise.objects.all():
            self.assertTrue(exercise.solution_code, exercise.title)
            self.assertTrue(exercise.solution_explanation, exercise.title)
            self.assertEqual(exercise.sample_tests().count(), 2)
            self.assertGreaterEqual(exercise.hidden_tests().count(), 3)
            self.assertTrue(exercise.is_published)
