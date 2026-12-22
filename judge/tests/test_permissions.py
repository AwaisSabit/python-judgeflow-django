"""Permission tests: hidden tests and the solution stay locked."""

import json

from django.test import TestCase
from django.urls import reverse

from judge.models import SolutionView, Submission

from .helpers import SOLUTION, make_exercise, make_user

HIDDEN_STDIN = '40\n2\n'
HIDDEN_EXPECTED = '42'


class HiddenTestProtectionTests(TestCase):
    def setUp(self):
        self.teacher = make_user('teacher', teacher=True)
        self.student = make_user('ali')
        self.exercise = make_exercise(self.teacher)
        self.client.force_login(self.student)

    def test_detail_page_hides_hidden_tests(self):
        response = self.client.get(
            reverse('exercise_detail', args=[self.exercise.slug])
        )
        self.assertEqual(response.status_code, 200)
        # Sample input is shown; hidden input never appears.
        self.assertContains(response, 'Sample input 1')
        self.assertNotContains(response, HIDDEN_STDIN)
        self.assertContains(response, 'hidden test')

    def test_submit_response_hides_hidden_data(self):
        response = self.client.post(
            reverse('exercise_submit', args=[self.exercise.slug]),
            data=json.dumps({'code': 'print(999)\n'}),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        hidden = [t for t in payload['tests'] if not t['sample']]
        self.assertEqual(len(hidden), 2)
        for test in hidden:
            self.assertEqual(set(test.keys()), {'sample', 'passed'})
        self.assertNotIn(HIDDEN_EXPECTED, response.content.decode())

    def test_submission_detail_hides_hidden_data_from_student(self):
        self.client.post(
            reverse('exercise_submit', args=[self.exercise.slug]),
            data=json.dumps({'code': SOLUTION}),
            content_type='application/json',
        )
        submission = Submission.objects.get(student=self.student)
        response = self.client.get(
            reverse('submission_detail', args=[submission.pk])
        )
        self.assertContains(response, 'Hidden test data is not shown')

    def test_teacher_sees_hidden_data_in_submission(self):
        self.client.post(
            reverse('exercise_submit', args=[self.exercise.slug]),
            data=json.dumps({'code': SOLUTION}),
            content_type='application/json',
        )
        submission = Submission.objects.get(student=self.student)
        self.client.force_login(self.teacher)
        response = self.client.get(
            reverse('submission_detail', args=[submission.pk])
        )
        self.assertContains(response, HIDDEN_EXPECTED)

    def test_student_cannot_open_teacher_pages(self):
        for name in ['teacher_dashboard', 'teacher_exercise_create']:
            response = self.client.get(reverse(name))
            self.assertEqual(response.status_code, 404, name)
        response = self.client.get(
            reverse('teacher_exercise_edit', args=[self.exercise.slug])
        )
        self.assertEqual(response.status_code, 404)

    def test_student_cannot_create_exercise(self):
        response = self.client.post(
            reverse('teacher_exercise_create'),
            {'title': 'Sneaky', 'description': 'x'},
        )
        self.assertEqual(response.status_code, 404)

    def test_draft_exercise_hidden_from_student(self):
        draft = make_exercise(
            self.teacher, published=False,
            title='Secret Draft', slug='secret-draft',
        )
        response = self.client.get(reverse('exercise_detail', args=[draft.slug]))
        self.assertEqual(response.status_code, 404)
        listing = self.client.get(reverse('exercise_list'))
        self.assertNotContains(listing, 'Secret Draft')

    def test_teacher_can_open_draft(self):
        draft = make_exercise(
            self.teacher, published=False,
            title='Secret Draft', slug='secret-draft',
        )
        self.client.force_login(self.teacher)
        response = self.client.get(reverse('exercise_detail', args=[draft.slug]))
        self.assertEqual(response.status_code, 200)

    def test_other_student_submission_not_visible(self):
        other = make_user('fatima')
        submission = Submission.objects.create(
            exercise=self.exercise, student=other, code=SOLUTION,
            verdict='accepted', score=100, tests_passed=3, tests_total=3,
        )
        response = self.client.get(
            reverse('submission_detail', args=[submission.pk])
        )
        self.assertEqual(response.status_code, 404)

    def test_anonymous_cannot_submit(self):
        self.client.logout()
        response = self.client.post(
            reverse('exercise_submit', args=[self.exercise.slug]),
            data=json.dumps({'code': SOLUTION}),
            content_type='application/json',
        )
        self.assertEqual(response.status_code, 302)


class SolutionLockTests(TestCase):
    def setUp(self):
        self.teacher = make_user('teacher', teacher=True)
        self.student = make_user('ali')
        self.exercise = make_exercise(self.teacher)
        self.client.force_login(self.student)
        self.solution_url = reverse('view_solution', args=[self.exercise.slug])

    def test_solution_not_in_detail_page_before_submission(self):
        response = self.client.get(
            reverse('exercise_detail', args=[self.exercise.slug])
        )
        self.assertNotContains(response, 'Read two numbers and print their sum')
        self.assertContains(response, 'Locked')

    def test_solution_endpoint_forbidden_before_submission(self):
        response = self.client.get(self.solution_url)
        self.assertEqual(response.status_code, 403)
        self.assertNotIn('print(a + b)', response.content.decode())

    def test_solution_unlocks_after_first_submission(self):
        self.client.post(
            reverse('exercise_submit', args=[self.exercise.slug]),
            data=json.dumps({'code': 'print(999)\n'}),
            content_type='application/json',
        )
        response = self.client.get(self.solution_url)
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertIn('print(a + b)', payload['solution_code'])
        self.assertIn('#', payload['solution_code'])
        self.assertTrue(payload['explanation'])

    def test_solution_view_tracked(self):
        self.client.post(
            reverse('exercise_submit', args=[self.exercise.slug]),
            data=json.dumps({'code': SOLUTION}),
            content_type='application/json',
        )
        self.client.get(self.solution_url)
        self.client.get(self.solution_url)
        record = SolutionView.objects.get(
            exercise=self.exercise, student=self.student
        )
        self.assertEqual(record.view_count, 2)

    def test_no_points_penalty_for_viewing_solution(self):
        self.client.post(
            reverse('exercise_submit', args=[self.exercise.slug]),
            data=json.dumps({'code': SOLUTION}),
            content_type='application/json',
        )
        self.client.get(self.solution_url)
        from judge import progress

        self.assertEqual(progress.total_points(self.student), 100)

    def test_teacher_can_view_solution_anytime(self):
        self.client.force_login(self.teacher)
        response = self.client.get(self.solution_url)
        self.assertEqual(response.status_code, 200)

    def test_exercise_without_solution_has_no_solution(self):
        plain = make_exercise(
            self.teacher, title='Plain', slug='plain',
            solution_code='', solution_explanation='',
        )
        response = self.client.get(reverse('view_solution', args=[plain.slug]))
        self.assertEqual(response.status_code, 404)
        detail = self.client.get(reverse('exercise_detail', args=[plain.slug]))
        self.assertNotContains(detail, 'Commented solution')
