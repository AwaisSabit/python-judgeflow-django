"""Grading engine: run a submission against every test case.

Output comparison rule (also documented in the README): trailing
spaces/tabs on each line are ignored, trailing blank lines are
ignored, and line endings are normalised. Everything else must match
exactly, including letter case and inner spacing.
"""

from .models import Submission, SubmissionTestResult
from .runner import run_code


def normalize_output(text):
    lines = [line.rstrip(' \t\r') for line in (text or '').split('\n')]
    while lines and lines[-1] == '':
        lines.pop()
    return '\n'.join(lines)


def outputs_match(actual, expected):
    return normalize_output(actual) == normalize_output(expected)


def grade_submission(exercise, student, code):
    """Grade code against all test cases and store the submission."""
    test_cases = list(exercise.test_cases.all())
    results = []
    total_runtime = 0
    saw_timeout = False
    saw_error = False
    syntax_message = ''
    error_message = ''

    for test_case in test_cases:
        run = run_code(code, test_case.stdin, exercise.time_limit_seconds)
        total_runtime += run.runtime_ms
        passed = run.status == 'ok' and outputs_match(
            run.stdout, test_case.expected_stdout
        )
        if run.status == 'syntax':
            syntax_message = run.message
        elif run.status == 'timeout':
            saw_timeout = True
            error_message = run.message
        elif run.status in ('error', 'blocked'):
            saw_error = True
            error_message = run.message
        results.append((test_case, run, passed))

    tests_total = len(test_cases)
    tests_passed = sum(1 for _, _, passed in results if passed)

    if syntax_message:
        verdict = Submission.Verdict.SYNTAX_ERROR
        message = syntax_message
    elif tests_total and tests_passed == tests_total:
        verdict = Submission.Verdict.ACCEPTED
        message = 'All tests passed.'
    elif saw_timeout:
        verdict = Submission.Verdict.TIME_LIMIT
        message = error_message
    elif saw_error:
        verdict = Submission.Verdict.RUNTIME_ERROR
        message = error_message
    else:
        verdict = Submission.Verdict.WRONG_ANSWER
        message = f'{tests_passed} of {tests_total} tests passed.'

    score = 0
    if tests_total:
        score = round(exercise.points * tests_passed / tests_total)

    submission = Submission.objects.create(
        exercise=exercise,
        student=student,
        code=code,
        verdict=verdict,
        score=score,
        tests_passed=tests_passed,
        tests_total=tests_total,
        runtime_ms=total_runtime,
        message=message,
    )
    SubmissionTestResult.objects.bulk_create(
        [
            SubmissionTestResult(
                submission=submission,
                test_case=test_case,
                passed=passed,
                actual_stdout=run.stdout,
                stderr=run.stderr,
                runtime_ms=run.runtime_ms,
            )
            for test_case, run, passed in results
        ]
    )
    return submission
