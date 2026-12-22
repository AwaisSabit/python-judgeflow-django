"""Shared helpers for JudgeFlow tests."""

import base64
import hashlib

from django.contrib.auth import get_user_model

from judge.models import Exercise, Profile, TestCase

User = get_user_model()

SOLUTION = '# Read two numbers and print their sum.\na = int(input())\nb = int(input())\nprint(a + b)\n'


def _fast_password(raw):
    # PBKDF2 with few iterations keeps the suite quick; Django reads
    # the iteration count from the stored value, so login still works.
    salt = 'judgeflowtestsalt'
    digest = hashlib.pbkdf2_hmac(
        'sha256', raw.encode(), salt.encode(), 1000
    )
    encoded = base64.b64encode(digest).decode()
    return f'pbkdf2_sha256$1000${salt}${encoded}'


def make_user(username, teacher=False):
    user = User(username=username)
    user.password = _fast_password('test-pass-123')
    user.save()
    Profile.objects.create(user=user, is_teacher=teacher)
    return user


def make_exercise(teacher=None, published=True, **overrides):
    data = {
        'title': 'Add Two Numbers',
        'slug': 'add-two-numbers',
        'description': 'Read two integers and print their sum.',
        'input_format': 'Two integers.',
        'output_format': 'The sum.',
        'difficulty': 'easy',
        'topic': 'Input, Output and Arithmetic',
        'points': 100,
        'starter_code': '# your code\n',
        'solution_code': SOLUTION,
        'solution_explanation': 'Convert both inputs to int and add them.',
        'hints': 'Use int().\nAdd them.',
        'is_published': published,
        'created_by': teacher,
    }
    data.update(overrides)
    exercise = Exercise.objects.create(**data)
    TestCase.objects.create(
        exercise=exercise, stdin='2\n3\n', expected_stdout='5\n',
        is_sample=True, order=1,
    )
    TestCase.objects.create(
        exercise=exercise, stdin='40\n2\n', expected_stdout='42\n',
        is_sample=False, order=2,
    )
    TestCase.objects.create(
        exercise=exercise, stdin='-1\n1\n', expected_stdout='0\n',
        is_sample=False, order=3,
    )
    return exercise
