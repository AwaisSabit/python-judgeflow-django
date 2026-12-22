"""Restricted runner for student Python code.

Student code runs in a separate Python subprocess with:

- an AST pre-check that only allows a small set of safe imports and
  blocks dangerous calls (open, eval, exec, __import__, ...) and
  dunder attribute access tricks;
- a hard timeout per run;
- CPU, memory and file-size limits on POSIX systems;
- a temporary working directory that is deleted afterwards;
- capped stdout/stderr.

Honest limit: this reduces risk a lot, but it is NOT a hardened
sandbox for untrusted strangers. Run JudgeFlow for a trusted class
or team, not as a public anonymous code runner.
"""

import ast
import os
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass

ALLOWED_IMPORTS = {
    'math',
    'random',
    'string',
    'collections',
    'itertools',
    'statistics',
    'datetime',
    'decimal',
    'fractions',
    'heapq',
    'bisect',
    're',
}

BLOCKED_NAMES = {
    'open',
    'eval',
    'exec',
    'compile',
    '__import__',
    'globals',
    'locals',
    'vars',
    'getattr',
    'setattr',
    'delattr',
    'breakpoint',
    'help',
    'exit',
    'quit',
    'memoryview',
    'object',
    'super',
}

MAX_OUTPUT_CHARS = 20000
MAX_FILE_BYTES = 2 * 1024 * 1024
MAX_MEMORY_BYTES = 256 * 1024 * 1024


@dataclass
class RunResult:
    status: str  # 'ok', 'timeout', 'error', 'blocked', 'syntax'
    stdout: str = ''
    stderr: str = ''
    runtime_ms: int = 0
    message: str = ''


def check_code(code):
    """Return an error message when the code is not allowed, else None.

    Also catches syntax errors early so they can be reported as a
    Syntax Error verdict instead of a runtime error.
    """
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return ('syntax', f'Line {exc.lineno}: {exc.msg}')
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split('.')[0]
                if root not in ALLOWED_IMPORTS:
                    return ('blocked', f'Import of "{alias.name}" is not allowed.')
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or '').split('.')[0]
            if root not in ALLOWED_IMPORTS:
                return ('blocked', f'Import from "{node.module}" is not allowed.')
            for alias in node.names:
                if alias.name.startswith('_'):
                    return ('blocked', 'Importing private names is not allowed.')
        elif isinstance(node, ast.Name):
            if node.id in BLOCKED_NAMES:
                return ('blocked', f'Using "{node.id}" is not allowed.')
            if node.id.startswith('__') and node.id != '__name__':
                return ('blocked', 'Using dunder names is not allowed.')
        elif isinstance(node, ast.Attribute):
            if node.attr.startswith('_'):
                return ('blocked', 'Accessing private attributes is not allowed.')
    return None


def _limit_resources():
    """Apply resource limits in the child process (POSIX only)."""
    try:
        import resource
    except ImportError:  # Windows: no resource module
        return
    resource.setrlimit(
        resource.RLIMIT_AS, (MAX_MEMORY_BYTES, MAX_MEMORY_BYTES)
    )
    resource.setrlimit(
        resource.RLIMIT_FSIZE, (MAX_FILE_BYTES, MAX_FILE_BYTES)
    )
    resource.setrlimit(resource.RLIMIT_NOFILE, (64, 64))
    if hasattr(resource, 'RLIMIT_NPROC'):
        try:
            resource.setrlimit(resource.RLIMIT_NPROC, (64, 64))
        except (ValueError, OSError):
            pass


def run_code(code, stdin_text='', timeout_seconds=2.0):
    """Run student code once and return a RunResult."""
    problem = check_code(code)
    if problem:
        status, message = problem
        return RunResult(status=status, message=message, stderr=message)

    timeout_seconds = max(0.1, min(float(timeout_seconds), 30.0))
    started = time.monotonic()
    with tempfile.TemporaryDirectory(prefix='judgeflow-') as tmp_dir:
        solution_path = os.path.join(tmp_dir, 'solution.py')
        with open(solution_path, 'w', encoding='utf-8') as handle:
            handle.write(code)
        stdout_path = os.path.join(tmp_dir, 'stdout.txt')
        stderr_path = os.path.join(tmp_dir, 'stderr.txt')
        env = {
            'PATH': os.environ.get('PATH', ''),
            'PYTHONIOENCODING': 'utf-8',
            'PYTHONHASHSEED': '0',
        }
        if os.name == 'nt':  # Windows needs these to start Python
            for key in ('SystemRoot', 'TEMP', 'TMP'):
                if key in os.environ:
                    env[key] = os.environ[key]
        try:
            with open(stdout_path, 'wb') as out_handle, open(
                stderr_path, 'wb'
            ) as err_handle:
                process = subprocess.Popen(
                    [sys.executable, '-I', solution_path],
                    stdin=subprocess.PIPE,
                    stdout=out_handle,
                    stderr=err_handle,
                    cwd=tmp_dir,
                    env=env,
                    preexec_fn=_limit_resources if os.name == 'posix' else None,
                )
                try:
                    process.communicate(
                        input=stdin_text.encode('utf-8'),
                        timeout=timeout_seconds,
                    )
                    timed_out = False
                except subprocess.TimeoutExpired:
                    timed_out = True
                    process.kill()
                    process.communicate()
        except OSError as exc:  # could not even start the interpreter
            return RunResult(status='error', message=str(exc), stderr=str(exc))

        runtime_ms = int((time.monotonic() - started) * 1000)
        stdout = _read_capped(stdout_path)
        stderr = _read_capped(stderr_path)

    if timed_out:
        return RunResult(
            status='timeout',
            stdout=stdout,
            stderr=stderr,
            runtime_ms=runtime_ms,
            message=f'Time limit of {timeout_seconds:g} seconds exceeded.',
        )
    if process.returncode != 0:
        return RunResult(
            status='error',
            stdout=stdout,
            stderr=stderr,
            runtime_ms=runtime_ms,
            message=_last_error_line(stderr),
        )
    return RunResult(status='ok', stdout=stdout, stderr=stderr, runtime_ms=runtime_ms)


def _read_capped(path):
    try:
        with open(path, 'rb') as handle:
            data = handle.read(MAX_OUTPUT_CHARS * 4)
    except OSError:
        return ''
    text = data.decode('utf-8', errors='replace')
    if len(text) > MAX_OUTPUT_CHARS:
        text = text[:MAX_OUTPUT_CHARS] + '\n... output truncated ...'
    return text


def _last_error_line(stderr):
    lines = [line.strip() for line in stderr.splitlines() if line.strip()]
    return lines[-1] if lines else 'Program exited with an error.'
