"""Rough similarity check between accepted submissions.

This is a simple token-based signal for teacher review. It is NOT
proof of cheating: short exercises often have very similar correct
solutions, and students taught the same method will write similar
code. Flagged pairs deserve a human look, nothing more.
"""

import io
import tokenize
from collections import Counter

SIMILARITY_THRESHOLD = 0.85


def _tokens(code):
    """Normalised token stream: names and literals are generalised."""
    result = []
    try:
        stream = tokenize.generate_tokens(io.StringIO(code).readline)
        for token in stream:
            if token.type in (tokenize.COMMENT, tokenize.NL, tokenize.NEWLINE,
                              tokenize.INDENT, tokenize.DEDENT, tokenize.ENDMARKER):
                continue
            if token.type == tokenize.NAME:
                # Keep keywords, generalise variable names.
                result.append(token.string if token.string in _KEYWORDS else 'NAME')
            elif token.type in (tokenize.NUMBER, tokenize.STRING):
                result.append(tokenize.tok_name[token.type])
            else:
                result.append(token.string)
    except (tokenize.TokenError, IndentationError, SyntaxError):
        # Fall back to whitespace splitting for unparseable code.
        return code.split()
    return result


_KEYWORDS = {
    'and', 'as', 'assert', 'break', 'class', 'continue', 'def', 'del',
    'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if',
    'import', 'in', 'is', 'lambda', 'not', 'or', 'pass', 'raise',
    'return', 'try', 'while', 'with', 'yield', 'True', 'False', 'None',
}


def similarity(code_a, code_b):
    """Return a 0..1 similarity score between two code samples."""
    tokens_a = Counter(_tokens(code_a))
    tokens_b = Counter(_tokens(code_b))
    if not tokens_a or not tokens_b:
        return 0.0
    shared = sum((tokens_a & tokens_b).values())
    total = max(sum(tokens_a.values()), sum(tokens_b.values()))
    return shared / total if total else 0.0


def flagged_pairs(submissions, threshold=SIMILARITY_THRESHOLD):
    """Pairs of submissions (different students) above the threshold.

    Only the best (latest accepted) submission per student is compared.
    """
    latest_by_student = {}
    for submission in submissions:
        current = latest_by_student.get(submission.student_id)
        if current is None or submission.created_at > current.created_at:
            latest_by_student[submission.student_id] = submission
    chosen = list(latest_by_student.values())
    pairs = []
    for index, first in enumerate(chosen):
        for second in chosen[index + 1:]:
            score = similarity(first.code, second.code)
            if score >= threshold:
                pairs.append((first, second, round(score, 3)))
    pairs.sort(key=lambda pair: -pair[2])
    return pairs
