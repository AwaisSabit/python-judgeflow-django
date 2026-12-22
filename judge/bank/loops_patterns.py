"""Loops and pattern-printing exercises."""

from .common import E

TOPIC_LOOPS = 'Loops'
TOPIC_PATTERNS = 'Patterns'

EXERCISES = [
    # --- Loops ---------------------------------------------------------
    dict(topic=TOPIC_LOOPS, **E(
        'Sum 1 to N', 'easy',
        'Read N and print the sum of all numbers from 1 to N.',
        'One integer N.',
        'Print the sum.',
        ['Loop from 1 to N and keep a running total.', 'range(1, N + 1) includes N.'],
        '''
n = int(input())
total = 0
# range stops before its end value, so use n + 1.
for number in range(1, n + 1):
    total += number
print(total)
''',
        'An accumulator variable adds one number per loop round.',
        ['5\n', '10\n'],
        ['1\n', '100\n', '0\n'],
        tags='loops, range',
    )),
    dict(topic=TOPIC_LOOPS, **E(
        'Multiplication Table', 'easy',
        'Read a number and print its multiplication table from 1 to 10, one line per row in the format "n x i = result".',
        'One integer.',
        'Print 10 lines like: 5 x 1 = 5',
        ['Loop i from 1 to 10.', 'Use an f-string for each row.'],
        '''
n = int(input())
for i in range(1, 11):
    # One formatted row per multiplier.
    print(f"{n} x {i} = {n * i}")
''',
        'The loop variable i is the multiplier; the f-string formats each row.',
        ['5\n', '3\n'],
        ['9\n', '12\n', '1\n'],
        tags='loops, formatting',
    )),
    dict(topic=TOPIC_LOOPS, **E(
        'Count Even Numbers', 'easy',
        'The first line gives N. The next line has N integers separated by spaces. Print how many of them are even.',
        'Line 1: N. Line 2: N integers separated by spaces.',
        'Print the count of even numbers.',
        ['Split the second line and convert with map(int, ...).'],
        '''
n = int(input())
# Convert the second line into a list of integers.
numbers = list(map(int, input().split()))
count = 0
for number in numbers:
    if number % 2 == 0:
        count += 1
print(count)
''',
        'map(int, ...) converts every piece of text to an integer in one step.',
        ['5\n1 2 3 4 5\n', '4\n2 4 6 8\n'],
        ['3\n1 3 5\n', '1\n0\n', '6\n10 15 20 25 30 35\n'],
        tags='loops, lists',
    )),
    dict(topic=TOPIC_LOOPS, **E(
        'Factorial', 'medium',
        'Read N and print N factorial (N! = 1 x 2 x ... x N). 0! is 1.',
        'One integer N (0 or more).',
        'Print the factorial.',
        ['Start the product at 1, not 0.'],
        '''
n = int(input())
result = 1
# Multiply by every number from 2 up to n.
# When n is 0 or 1 the loop does not run and result stays 1.
for number in range(2, n + 1):
    result *= number
print(result)
''',
        'Starting at 1 makes the empty cases (0! and 1!) correct automatically.',
        ['5\n', '0\n'],
        ['1\n', '10\n', '7\n'],
        tags='loops, math',
    )),
    dict(topic=TOPIC_LOOPS, **E(
        'Sum of Digits', 'medium',
        'Read a non-negative integer and print the sum of its digits.',
        'One integer.',
        'Print the digit sum.',
        ['Peel digits with % 10 and // 10 inside a while loop.'],
        '''
number = int(input())
total = 0
# Keep taking the last digit until nothing is left.
while number > 0:
    total += number % 10
    number = number // 10
print(total)
''',
        'Each round adds the last digit, then removes it with integer division.',
        ['4729\n', '100\n'],
        ['0\n', '999\n', '123456\n'],
        tags='loops, digits',
    )),
    dict(topic=TOPIC_LOOPS, **E(
        'Reverse a Number', 'medium',
        'Read a positive integer and print its digits reversed. Leading zeros in the reversed answer should be dropped, so 1200 becomes 21.',
        'One integer.',
        'Print the reversed number.',
        ['Build the answer as reversed = reversed * 10 + digit.'],
        '''
number = int(input())
reversed_number = 0
while number > 0:
    digit = number % 10
    # Shift the answer left by one digit and add the new digit.
    reversed_number = reversed_number * 10 + digit
    number = number // 10
print(reversed_number)
''',
        'Multiplying by 10 makes room for the next digit on the right.',
        ['4729\n', '1200\n'],
        ['5\n', '1001\n', '98765\n'],
        tags='loops, digits',
    )),
    dict(topic=TOPIC_LOOPS, **E(
        'Fibonacci Series', 'medium',
        'Read N and print the first N Fibonacci numbers separated by spaces. The series starts 0 1 1 2 3 5 ...',
        'One integer N (1 or more).',
        'Print N numbers separated by single spaces.',
        ['Keep the last two values and update them together.'],
        '''
n = int(input())
a, b = 0, 1
result = []
for _ in range(n):
    result.append(str(a))
    # Next pair: old b becomes a, and a + b becomes the new b.
    a, b = b, a + b
print(" ".join(result))
''',
        'Tuple assignment updates both values using the old pair, which is exactly what Fibonacci needs.',
        ['7\n', '1\n'],
        ['2\n', '10\n', '15\n'],
        tags='loops, series',
    )),
    dict(topic=TOPIC_LOOPS, **E(
        'Count Vowels in a Sentence', 'easy',
        'Read a sentence and print how many vowels (a, e, i, o, u, either case) it contains.',
        'One line: a sentence.',
        'Print the vowel count.',
        ['Convert to lowercase first, then check membership in "aeiou".'],
        '''
sentence = input().lower()
count = 0
for ch in sentence:
    # "in" checks whether the character is one of the vowels.
    if ch in "aeiou":
        count += 1
print(count)
''',
        'Lowercasing first means only the five small vowels need checking.',
        ['Hello World\n', 'Python\n'],
        ['AEIOU\n', 'xyz\n', 'Programming is fun\n'],
        tags='loops, strings',
    )),
    dict(topic=TOPIC_LOOPS, **E(
        'Average Until Zero', 'medium',
        'Numbers arrive one per line until a 0 appears. Print the average of the numbers before the 0, rounded to 2 decimal places. There is at least one number before the 0.',
        'Integers, one per line, ending with 0.',
        'Print the average with 2 decimal places.',
        ['Use while True and break when the value is 0.'],
        '''
total = 0
count = 0
while True:
    number = int(input())
    # Zero is the stop signal, not part of the data.
    if number == 0:
        break
    total += number
    count += 1
print(f"{total / count:.2f}")
''',
        'A sentinel-controlled loop: keep reading until the stop value arrives.',
        ['10\n20\n30\n0\n', '5\n0\n'],
        ['100\n50\n0\n', '1\n2\n3\n4\n0\n', '7\n7\n7\n0\n'],
        tags='loops, while',
    )),
    dict(topic=TOPIC_LOOPS, **E(
        'Collatz Steps', 'hard',
        'Start from N. Repeatedly: if the number is even, halve it; if odd, replace it with 3 * number + 1. Count how many steps it takes to reach 1.',
        'One integer N (1 or more).',
        'Print the number of steps.',
        ['Loop while the number is not 1.', 'Count one step per change.'],
        '''
number = int(input())
steps = 0
# Keep applying the rule until we reach 1.
while number != 1:
    if number % 2 == 0:
        number = number // 2
    else:
        number = 3 * number + 1
    steps += 1
print(steps)
''',
        'The Collatz rule always reaches 1 for the given inputs; we just count the rounds.',
        ['6\n', '1\n'],
        ['27\n', '2\n', '100\n'],
        tags='loops, while, math',
    )),

    # --- Patterns ------------------------------------------------------
    dict(topic=TOPIC_PATTERNS, **E(
        'Star Triangle', 'easy',
        'Read N and print a right triangle of stars: row 1 has 1 star, row 2 has 2 stars, and so on up to row N.',
        'One integer N.',
        'Print N rows of stars.',
        ['Row i is "*" * i.'],
        '''
n = int(input())
for row in range(1, n + 1):
    # String multiplication repeats the star row times.
    print("*" * row)
''',
        'Each row number is also the number of stars in that row.',
        ['4\n', '1\n'],
        ['5\n', '3\n', '7\n'],
        tags='patterns, loops',
    )),
    dict(topic=TOPIC_PATTERNS, **E(
        'Reverse Star Triangle', 'easy',
        'Read N and print a triangle of stars starting with N stars on the first row, decreasing by one each row down to 1.',
        'One integer N.',
        'Print N rows of stars.',
        ['Loop downwards with range(N, 0, -1).'],
        '''
n = int(input())
# Count down from n to 1.
for row in range(n, 0, -1):
    print("*" * row)
''',
        'A negative step in range counts downwards.',
        ['4\n', '2\n'],
        ['5\n', '1\n', '6\n'],
        tags='patterns, loops',
    )),
    dict(topic=TOPIC_PATTERNS, **E(
        'Number Triangle', 'medium',
        'Read N and print a number triangle: row 1 prints 1, row 2 prints 1 2, row 3 prints 1 2 3, and so on. Numbers in a row are separated by single spaces.',
        'One integer N.',
        'Print N rows of numbers.',
        ['Build each row as a list, then join with spaces.'],
        '''
n = int(input())
for row in range(1, n + 1):
    # Numbers from 1 up to the row number, as text.
    numbers = [str(i) for i in range(1, row + 1)]
    print(" ".join(numbers))
''',
        'join places exactly one space between numbers, with none at the ends.',
        ['4\n', '1\n'],
        ['5\n', '3\n', '6\n'],
        tags='patterns, loops',
    )),
    dict(topic=TOPIC_PATTERNS, **E(
        'Pyramid of Stars', 'medium',
        'Read N and print a centred pyramid of stars with N rows. Row 1 has 1 star, row 2 has 3 stars, row 3 has 5 stars, and so on, centred with leading spaces.',
        'One integer N.',
        'Print the pyramid rows.',
        ['Row i needs N - i leading spaces and 2*i - 1 stars.'],
        '''
n = int(input())
for row in range(1, n + 1):
    # Fewer spaces and more stars as we go down.
    spaces = " " * (n - row)
    stars = "*" * (2 * row - 1)
    print(spaces + stars)
''',
        'Spaces shrink by one each row while stars grow by two, keeping the pyramid centred.',
        ['4\n', '1\n'],
        ['5\n', '3\n', '2\n'],
        tags='patterns, loops',
    )),
    dict(topic=TOPIC_PATTERNS, **E(
        'Hollow Square', 'hard',
        'Read N and print a hollow square of stars with N rows and N columns. Border cells are stars; inner cells are spaces. For N = 1 print a single star.',
        'One integer N.',
        'Print N rows forming a hollow square.',
        ['A cell is a star when it is on the first/last row or column.'],
        '''
n = int(input())
for row in range(n):
    line = ""
    for col in range(n):
        # Border cells get a star, inner cells a space.
        if row == 0 or row == n - 1 or col == 0 or col == n - 1:
            line += "*"
        else:
            line += " "
    print(line.rstrip())
''',
        'Nested loops visit every cell; the border test decides star or space.',
        ['4\n', '1\n'],
        ['5\n', '2\n', '6\n'],
        tags='patterns, nested loops',
    )),
    dict(topic=TOPIC_PATTERNS, **E(
        'Floyd Triangle', 'medium',
        'Read N and print Floyd triangle: numbers count up across rows. Row 1: 1. Row 2: 2 3. Row 3: 4 5 6, and so on. Numbers in a row are separated by single spaces.',
        'One integer N.',
        'Print N rows of counting numbers.',
        ['Keep one counter running across all rows.'],
        '''
n = int(input())
# One counter keeps counting across all rows.
counter = 1
for row in range(1, n + 1):
    numbers = []
    for _ in range(row):
        numbers.append(str(counter))
        counter += 1
    print(" ".join(numbers))
''',
        'The counter never resets, so counting continues from row to row.',
        ['4\n', '1\n'],
        ['5\n', '3\n', '2\n'],
        tags='patterns, nested loops',
    )),
    dict(topic=TOPIC_PATTERNS, **E(
        'Diamond of Stars', 'hard',
        'Read N and print a diamond of stars: a pyramid of N rows followed by the same pyramid upside down without repeating the widest row. Total rows = 2*N - 1.',
        'One integer N.',
        'Print the diamond rows.',
        ['First loop rows 1..N, second loop rows N-1 down to 1.', 'Reuse the pyramid row formula.'],
        '''
n = int(input())
# Upper half including the widest middle row.
for row in range(1, n + 1):
    print(" " * (n - row) + "*" * (2 * row - 1))
# Lower half mirrors it, skipping the middle row.
for row in range(n - 1, 0, -1):
    print(" " * (n - row) + "*" * (2 * row - 1))
''',
        'The same row formula works for both halves; only the row sequence changes.',
        ['3\n', '1\n'],
        ['4\n', '2\n', '5\n'],
        tags='patterns, loops',
    )),
    dict(topic=TOPIC_PATTERNS, **E(
        'Alphabet Triangle', 'medium',
        'Read N (1 to 26) and print rows of letters: row 1 prints A, row 2 prints A B, row 3 prints A B C, and so on. Letters in a row are separated by single spaces.',
        'One integer N.',
        'Print N rows of capital letters.',
        ['chr(65) is "A", chr(66) is "B", and so on.'],
        '''
n = int(input())
for row in range(1, n + 1):
    # chr() turns a code number into a character; 65 is A.
    letters = [chr(64 + i) for i in range(1, row + 1)]
    print(" ".join(letters))
''',
        'Letter codes are consecutive, so chr(64 + i) walks through the alphabet.',
        ['4\n', '1\n'],
        ['5\n', '3\n', '26\n'],
        tags='patterns, strings',
    )),
]
