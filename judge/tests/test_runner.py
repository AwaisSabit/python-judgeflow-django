"""Tests for the restricted code runner."""

from django.test import SimpleTestCase

from judge.runner import check_code, run_code


class RunnerTests(SimpleTestCase):
    def test_simple_program_with_input(self):
        result = run_code('a = int(input())\nprint(a * 2)\n', '21\n')
        self.assertEqual(result.status, 'ok')
        self.assertEqual(result.stdout, '42\n')

    def test_syntax_error_reported(self):
        result = run_code('print(\n')
        self.assertEqual(result.status, 'syntax')
        self.assertIn('Line 1', result.message)

    def test_runtime_error_reported(self):
        result = run_code('x = 1 / 0\n')
        self.assertEqual(result.status, 'error')
        self.assertIn('ZeroDivisionError', result.message)

    def test_timeout_kills_infinite_loop(self):
        result = run_code('while True:\n    pass\n', '', 0.5)
        self.assertEqual(result.status, 'timeout')

    def test_import_os_blocked(self):
        result = run_code('import os\nprint(os.getcwd())\n')
        self.assertEqual(result.status, 'blocked')

    def test_import_sys_blocked(self):
        self.assertEqual(run_code('import sys\n').status, 'blocked')

    def test_import_subprocess_blocked(self):
        self.assertEqual(run_code('import subprocess\n').status, 'blocked')

    def test_import_socket_blocked(self):
        self.assertEqual(run_code('import socket\n').status, 'blocked')

    def test_from_import_blocked(self):
        self.assertEqual(run_code('from os import path\n').status, 'blocked')

    def test_open_blocked(self):
        self.assertEqual(run_code('open("x.txt")\n').status, 'blocked')

    def test_eval_blocked(self):
        self.assertEqual(run_code('print(eval("1+1"))\n').status, 'blocked')

    def test_exec_blocked(self):
        self.assertEqual(run_code('exec("print(1)")\n').status, 'blocked')

    def test_dunder_access_blocked(self):
        code = 'x = ""\nprint(x.__class__)\n'
        self.assertEqual(run_code(code).status, 'blocked')

    def test_private_attribute_blocked(self):
        code = 'import collections\nprint(collections._something)\n'
        self.assertEqual(run_code(code).status, 'blocked')

    def test_allowed_imports_work(self):
        code = (
            'import math\nimport collections\nimport itertools\n'
            'print(math.sqrt(16))\n'
            'print(collections.Counter("aab")["a"])\n'
        )
        result = run_code(code)
        self.assertEqual(result.status, 'ok')
        self.assertEqual(result.stdout, '4.0\n2\n')

    def test_check_code_allows_student_basics(self):
        code = 'name = input()\nprint(len(name), sorted([3, 1]))\n'
        self.assertIsNone(check_code(code))

    def test_output_is_capped(self):
        result = run_code('print("x" * 100000)\n', '', 5)
        self.assertLess(len(result.stdout), 30000)

    def test_runtime_measured(self):
        result = run_code('print(1)\n')
        self.assertGreaterEqual(result.runtime_ms, 0)
