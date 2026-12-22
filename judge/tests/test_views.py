"""Page and endpoint tests."""

import json

from django.test import TestCase
from django.urls import reverse

from judge.models import Exercise, HintReveal, Profile, Submission

from .helpers import SOLUTION, make_exercise, make_user


class AccountTests(TestCase):
    def test_register_creates_student_and_logs_in(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'newstudent',
                'email': 'new@example.com',
                'password1': 'Str0ng-pass-99',
                'password2': 'Str0ng-pass-99',
            },
        )
        self.assertEqual(response.status_code, 302)
        profile = Profile.objects.get(user__username='newstudent')
        self.assertFalse(profile.is_teacher)

    def test_login_and_logout(self):
        make_user('ali')
        response = self.client.post(
            reverse('login'),
            {'username': 'ali', 'password': 'test-pass-123'},
        )
        self.assertEqual(response.status_code, 302)
        response = self.client.post(reverse('logout'))
        self.assertEqual(response.status_code, 302)

    def test_health_endpoint(self):
        response = self.client.get(reverse('health'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['status'], 'ok')
        self.assertEqual(response.json()['version'], '1.0.0')


class ExerciseListTests(TestCase):
    def setUp(self):
        self.teacher = make_user('teacher', teacher=True)
        self.student = make_user('ali')
        self.easy = make_exercise(self.teacher)
        self.hard = make_exercise(
            self.teacher, title='Hard One', slug='hard-one',
            difficulty='hard', topic='Recursion', points=150,
        )
        self.client.force_login(self.student)

    def test_list_shows_published(self):
        response = self.client.get(reverse('exercise_list'))
        self.assertContains(response, 'Add Two Numbers')
        self.assertContains(response, 'Hard One')

    def test_search_filter(self):
        response = self.client.get(reverse('exercise_list'), {'q': 'Hard'})
        self.assertContains(response, 'Hard One')
        self.assertNotContains(response, 'Add Two Numbers')

    def test_difficulty_filter(self):
        response = self.client.get(
            reverse('exercise_list'), {'difficulty': 'hard'}
        )
        self.assertContains(response, 'Hard One')
        self.assertNotContains(response, 'Add Two Numbers')

    def test_topic_filter(self):
        response = self.client.get(
            reverse('exercise_list'), {'topic': 'Recursion'}
        )
        self.assertContains(response, 'Hard One')

    def test_solved_badge(self):
        Submission.objects.create(
            exercise=self.easy, student=self.student, code=SOLUTION,
            verdict='accepted', score=100, tests_passed=3, tests_total=3,
        )
        response = self.client.get(reverse('exercise_list'))
        self.assertContains(response, 'Solved')

    def test_pagination(self):
        for index in range(15):
            make_exercise(
                self.teacher, title=f'Extra {index}', slug=f'extra-{index}'
            )
        response = self.client.get(reverse('exercise_list'))
        self.assertEqual(len(response.context['page']), 12)
        response = self.client.get(reverse('exercise_list'), {'page': 2})
        self.assertGreaterEqual(len(response.context['page']), 1)


class RunAndSubmitTests(TestCase):
    def setUp(self):
        self.teacher = make_user('teacher', teacher=True)
        self.student = make_user('ali')
        self.exercise = make_exercise(self.teacher)
        self.client.force_login(self.student)

    def test_run_with_custom_input_not_graded(self):
        response = self.client.post(
            reverse('exercise_run', args=[self.exercise.slug]),
            data=json.dumps({'code': SOLUTION, 'stdin': '10\n20\n'}),
            content_type='application/json',
        )
        payload = response.json()
        self.assertEqual(payload['status'], 'ok')
        self.assertEqual(payload['stdout'], '30\n')
        self.assertEqual(Submission.objects.count(), 0)

    def test_submit_creates_submission(self):
        response = self.client.post(
            reverse('exercise_submit', args=[self.exercise.slug]),
            data=json.dumps({'code': SOLUTION}),
            content_type='application/json',
        )
        payload = response.json()
        self.assertEqual(payload['verdict'], 'accepted')
        self.assertEqual(payload['score'], 100)
        self.assertEqual(Submission.objects.count(), 1)

    def test_empty_code_rejected(self):
        response = self.client.post(
            reverse('exercise_submit', args=[self.exercise.slug]),
            data=json.dumps({'code': '   '}),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 400)

    def test_last_code_restored_on_detail(self):
        self.client.post(
            reverse('exercise_submit', args=[self.exercise.slug]),
            data=json.dumps({'code': 'print(12345)\n'}),
            content_type='application/json',
        )
        response = self.client.get(
            reverse('exercise_detail', args=[self.exercise.slug])
        )
        self.assertContains(response, 'print(12345)')

    def test_hint_reveal(self):
        response = self.client.post(
            reverse('reveal_hint', args=[self.exercise.slug, 0])
        )
        self.assertEqual(response.json()['text'], 'Use int().')
        self.assertTrue(
            HintReveal.objects.filter(
                exercise=self.exercise, student=self.student
            ).exists()
        )

    def test_dashboard_shows_points(self):
        Submission.objects.create(
            exercise=self.exercise, student=self.student, code=SOLUTION,
            verdict='accepted', score=100, tests_passed=3, tests_total=3,
        )
        response = self.client.get(reverse('dashboard'))
        self.assertContains(response, '100')
        self.assertContains(response, 'Day streak')

    def test_leaderboard_page(self):
        response = self.client.get(reverse('leaderboard'))
        self.assertContains(response, 'ali')


class TeacherCrudTests(TestCase):
    def setUp(self):
        self.teacher = make_user('teacher', teacher=True)
        self.client.force_login(self.teacher)

    def test_create_exercise_with_solution(self):
        response = self.client.post(
            reverse('teacher_exercise_create'),
            {
                'title': 'Double It',
                'slug': '',
                'description': 'Double the number.',
                'input_format': 'One integer.',
                'output_format': 'Doubled.',
                'difficulty': 'easy',
                'topic': 'Loops',
                'tags': 'math',
                'points': 50,
                'starter_code': '# code\n',
                'solution_code': '# Double it.\nprint(int(input()) * 2)\n',
                'solution_explanation': 'Multiply by two.',
                'hints': 'Use *.',
                'hint_cost': 0,
                'time_limit_seconds': 2,
                'is_published': 'on',
            },
        )
        self.assertEqual(response.status_code, 302)
        exercise = Exercise.objects.get(title='Double It')
        self.assertEqual(exercise.slug, 'double-it')
        self.assertIn('Double it', exercise.solution_code)

    def test_add_and_delete_test_case(self):
        exercise = make_exercise(self.teacher)
        response = self.client.post(
            reverse('teacher_test_add', args=[exercise.slug]),
            {'stdin': '1\n1\n', 'expected_stdout': '2\n', 'order': 9},
        )
        self.assertEqual(response.status_code, 302)
        self.assertEqual(exercise.test_cases.count(), 4)
        test_case = exercise.test_cases.get(order=9)
        self.client.post(
            reverse(
                'teacher_test_delete', args=[exercise.slug, test_case.pk]
            )
        )
        self.assertEqual(exercise.test_cases.count(), 3)

    def test_delete_exercise(self):
        exercise = make_exercise(self.teacher)
        self.client.post(
            reverse('teacher_exercise_delete', args=[exercise.slug])
        )
        self.assertFalse(Exercise.objects.filter(pk=exercise.pk).exists())

    def test_teacher_dashboard_and_analytics_pages(self):
        exercise = make_exercise(self.teacher)
        student = make_user('ali')
        Submission.objects.create(
            exercise=exercise, student=student, code=SOLUTION,
            verdict='accepted', score=100, tests_passed=3, tests_total=3,
        )
        for name, args in [
            ('teacher_dashboard', []),
            ('teacher_exercise_edit', [exercise.slug]),
            ('teacher_exercise_submissions', [exercise.slug]),
            ('teacher_exercise_similarity', [exercise.slug]),
        ]:
            response = self.client.get(reverse(name, args=args))
            self.assertEqual(response.status_code, 200, name)
        response = self.client.get(reverse('teacher_dashboard'))
        self.assertContains(response, 'Solution viewed by')
