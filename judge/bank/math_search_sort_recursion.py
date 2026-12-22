"""Math, searching/sorting and recursion exercises."""

from .common import E

TOPIC_MATH = 'Math and Number Theory'
TOPIC_SEARCH_SORT = 'Searching and Sorting'
TOPIC_RECURSION = 'Recursion'

EXERCISES = [
    # --- Math and Number Theory ---------------------------------------
    dict(topic=TOPIC_MATH, **E(
        'Prime or Not', 'medium',
        'Read an integer and print "Prime" if it is a prime number, otherwise print "Not Prime".',
        'One integer.',
        'Print Prime or Not Prime.',
        ['Check divisors from 2 up to the square root.'],
        '''
n = int(input())
is_prime = n >= 2
divisor = 2
# Any factor above the square root pairs with one below it.
while divisor * divisor <= n:
    if n % divisor == 0:
        is_prime = False
        break
    divisor += 1
print("Prime" if is_prime else "Not Prime")
''',
        'Stopping at the square root keeps the check fast even for large numbers.',
        ['29\n', '30\n'],
        ['2\n', '1\n', '104729\n'],
        tags='math, prime',
    )),
    dict(topic=TOPIC_MATH, **E(
        'Primes up to N', 'hard',
        'Read N and print all prime numbers up to N, separated by spaces. If there are none, print "None".',
        'One integer N.',
        'Print the primes up to N, or None.',
        ['Test each number, or use the sieve idea: cross out multiples.'],
        '''
n = int(input())
# Test every candidate from 2 up to n.
primes = []
for candidate in range(2, n + 1):
    is_prime = True
    divisor = 2
    while divisor * divisor <= candidate:
        if candidate % divisor == 0:
            is_prime = False
            break
        divisor += 1
    if is_prime:
        primes.append(str(candidate))
print(" ".join(primes) if primes else "None")
''',
        'Each candidate gets the same square-root divisor test.',
        ['20\n', '2\n'],
        ['1\n', '50\n', '10\n'],
        tags='math, prime',
    )),
    dict(topic=TOPIC_MATH, **E(
        'Armstrong Number', 'hard',
        'An Armstrong number equals the sum of its digits each raised to the power of the number of digits. For example 153 = 1^3 + 5^3 + 3^3. Read a number and print "Armstrong" or "Not Armstrong".',
        'One non-negative integer.',
        'Print Armstrong or Not Armstrong.',
        ['Count digits from the string form.', 'Raise each digit to that power.'],
        '''
number = int(input())
digits = str(number)
power = len(digits)
total = 0
for ch in digits:
    # Each digit is raised to the count of digits.
    total += int(ch) ** power
print("Armstrong" if total == number else "Not Armstrong")
''',
        'The string form gives both the digit count and easy access to each digit.',
        ['153\n', '123\n'],
        ['9\n', '9474\n', '100\n'],
        tags='math, digits',
    )),
    dict(topic=TOPIC_MATH, **E(
        'Perfect Number', 'hard',
        'A perfect number equals the sum of its proper divisors (divisors smaller than itself). For example 6 = 1 + 2 + 3. Read a number and print "Perfect" or "Not Perfect".',
        'One positive integer.',
        'Print Perfect or Not Perfect.',
        ['Add every divisor from 1 to n - 1.'],
        '''
n = int(input())
total = 0
# Proper divisors are all divisors below n itself.
for divisor in range(1, n):
    if n % divisor == 0:
        total += divisor
print("Perfect" if total == n else "Not Perfect")
''',
        'Summing proper divisors and comparing with n is the definition itself.',
        ['6\n', '12\n'],
        ['28\n', '1\n', '496\n'],
        tags='math, divisors',
    )),
    dict(topic=TOPIC_MATH, **E(
        'Count Divisors', 'medium',
        'Read a positive integer and print how many divisors it has, including 1 and itself.',
        'One positive integer.',
        'Print the divisor count.',
        ['Test every number from 1 to N.'],
        '''
n = int(input())
count = 0
# Every exact division marks one divisor.
for divisor in range(1, n + 1):
    if n % divisor == 0:
        count += 1
print(count)
''',
        'Every exact division marks one divisor.',
        ['12\n', '7\n'],
        ['1\n', '36\n', '100\n'],
        tags='math, divisors',
    )),
    dict(topic=TOPIC_MATH, **E(
        'LCM of Two Numbers', 'medium',
        'Read two positive integers and print their least common multiple.',
        'Two integers, one per line.',
        'Print the LCM.',
        ['LCM = a * b / GCD(a, b).'],
        '''
a = int(input())
b = int(input())
# First find the GCD with the Euclidean algorithm.
x, y = a, b
while y != 0:
    x, y = y, x % y
gcd = x
# Then use the relation between LCM and GCD.
print(a * b // gcd)
''',
        'The product of two numbers equals GCD times LCM, so LCM follows from GCD.',
        ['4\n6\n', '7\n5\n'],
        ['12\n18\n', '1\n9\n', '15\n20\n'],
        tags='math, gcd, lcm',
    )),
    dict(topic=TOPIC_MATH, **E(
        'Binary to Decimal', 'medium',
        'Read a binary number as text (only 0s and 1s) and print its decimal value. Do not use int(x, 2).',
        'One line: a binary number.',
        'Print the decimal value.',
        ['Each position is worth double the one to its right.', 'Build the value left to right: value = value * 2 + bit.'],
        '''
binary = input()
value = 0
for bit in binary:
    # Shifting left in binary means multiplying by 2.
    value = value * 2 + int(bit)
print(value)
''',
        'Processing bits left to right, each step doubles the value so far.',
        ['1010\n', '1111\n'],
        ['0\n', '100000\n', '101101\n'],
        tags='math, binary',
    )),
    dict(topic=TOPIC_MATH, **E(
        'Decimal to Binary', 'medium',
        'Read a non-negative integer and print its binary form. Do not use bin(). Zero should print 0.',
        'One non-negative integer.',
        'Print the binary digits.',
        ['Repeatedly take number % 2 and divide by 2.', 'The remainders come out in reverse order.'],
        '''
n = int(input())
if n == 0:
    print(0)
else:
    bits = []
    while n > 0:
        # The remainder is the next bit from the right.
        bits.append(str(n % 2))
        n = n // 2
    # Bits were collected right to left, so reverse them.
    print("".join(reversed(bits)))
''',
        'Remainders of division by 2 are the binary digits, produced in reverse.',
        ['10\n', '0\n'],
        ['255\n', '1\n', '45\n'],
        tags='math, binary',
    )),
    dict(topic=TOPIC_MATH, **E(
        'Sum of Squares', 'easy',
        'Read N and print the sum 1^2 + 2^2 + ... + N^2.',
        'One integer N.',
        'Print the sum of squares.',
        ['Accumulate i * i in a loop.'],
        '''
n = int(input())
total = 0
# Add each square to the running total.
for i in range(1, n + 1):
    total += i * i
print(total)
''',
        'The accumulator pattern with squares instead of plain numbers.',
        ['3\n', '1\n'],
        ['10\n', '0\n', '5\n'],
        tags='math, series',
    )),
    dict(topic=TOPIC_MATH, **E(
        'Nth Odd Number Sum', 'easy',
        'Read N and print the sum of the first N odd numbers: 1 + 3 + 5 + ...',
        'One integer N.',
        'Print the sum.',
        ['The i-th odd number is 2*i - 1.', 'There is also a neat pattern in the answers.'],
        '''
n = int(input())
total = 0
for i in range(1, n + 1):
    # Odd numbers: 1, 3, 5, ... the i-th is 2*i - 1.
    total += 2 * i - 1
print(total)
''',
        'The sum of the first N odd numbers always equals N squared — try to see why.',
        ['4\n', '1\n'],
        ['10\n', '0\n', '7\n'],
        tags='math, series',
    )),
    dict(topic=TOPIC_MATH, **E(
        'Check Power of Two', 'medium',
        'Read a positive integer and print "Yes" if it is a power of two (1, 2, 4, 8, ...), otherwise print "No".',
        'One positive integer.',
        'Print Yes or No.',
        ['Keep halving while the number is even; you should reach 1.'],
        '''
n = int(input())
# Remove every factor of 2.
while n % 2 == 0:
    n = n // 2
# Only a pure power of two reduces all the way to 1.
print("Yes" if n == 1 else "No")
''',
        'After removing all factors of 2, anything left over means another prime factor existed.',
        ['16\n', '24\n'],
        ['1\n', '1024\n', '100\n'],
        tags='math, powers',
    )),
    dict(topic=TOPIC_MATH, **E(
        'Trailing Zeros in Factorial', 'hard',
        'Read N and print how many trailing zeros N! (N factorial) has. For example 10! = 3628800 has 2 trailing zeros. Do not compute the factorial itself.',
        'One integer N.',
        'Print the number of trailing zeros.',
        ['Each trailing zero comes from a factor pair 2 x 5.', 'Count factors of 5: N//5 + N//25 + ...'],
        '''
n = int(input())
zeros = 0
power_of_five = 5
# Count multiples of 5, then 25, then 125, and so on.
while power_of_five <= n:
    zeros += n // power_of_five
    power_of_five *= 5
print(zeros)
''',
        'Factors of 2 are plentiful; factors of 5 are the limiting ingredient of each trailing zero.',
        ['10\n', '5\n'],
        ['25\n', '100\n', '3\n'],
        tags='math, factorial',
    )),

    # --- Searching and Sorting -----------------------------------------
    dict(topic=TOPIC_SEARCH_SORT, **E(
        'Linear Search', 'easy',
        'The first line gives N and a target. The second line has N integers. Print the index (starting from 0) of the first occurrence of the target, or -1 if it is not present.',
        'Line 1: N target. Line 2: N integers.',
        'Print the index or -1.',
        ['Scan left to right and stop at the first match.'],
        '''
n, target = map(int, input().split())
numbers = list(map(int, input().split()))
answer = -1
for index, value in enumerate(numbers):
    if value == target:
        answer = index
        # First occurrence found; no need to keep looking.
        break
print(answer)
''',
        'enumerate gives index and value together; break stops at the first match.',
        ['5 7\n3 7 1 7 9\n', '4 10\n1 2 3 4\n'],
        ['1 5\n5\n', '6 0\n-1 0 0 2 3 4\n', '3 8\n8 8 8\n'],
        tags='searching, lists',
    )),
    dict(topic=TOPIC_SEARCH_SORT, **E(
        'Sort Ascending', 'easy',
        'The first line gives N. The second line has N integers. Print them sorted in ascending order, separated by spaces.',
        'Line 1: N. Line 2: N integers.',
        'Print the sorted numbers.',
        ['sorted() returns a new sorted list.'],
        '''
n = int(input())
numbers = list(map(int, input().split()))
# sorted() does not change the original list.
ordered = sorted(numbers)
print(" ".join(map(str, ordered)))
''',
        'Built-in sorting is fast and correct; learn its interface well.',
        ['5\n3 1 4 1 5\n', '1\n9\n'],
        ['4\n10 -5 0 7\n', '6\n6 5 4 3 2 1\n', '3\n2 2 2\n'],
        tags='sorting, lists',
    )),
    dict(topic=TOPIC_SEARCH_SORT, **E(
        'Sort Words by Length', 'medium',
        'Read a sentence of words. Print the words sorted by length, shortest first. Words of equal length keep their original order. Separate words with single spaces.',
        'One line: the sentence.',
        'Print the sorted words.',
        ['sorted() accepts a key function: key=len.'],
        '''
words = input().split()
# key=len sorts by word length; equal lengths keep input order.
ordered = sorted(words, key=len)
print(" ".join(ordered))
''',
        'Python sorting is stable, so equal-length words stay in their original order.',
        ['the quick brown fox\n', 'a bb ccc\n'],
        ['hello hi hey\n', 'one two three four\n', 'zz yy xx\n'],
        tags='sorting, strings',
    )),
    dict(topic=TOPIC_SEARCH_SORT, **E(
        'Binary Search Steps', 'hard',
        'The first line gives N and a target. The second line has N integers sorted ascending. Use binary search and print the index of the target, or -1 if absent. If the target appears more than once, any matching index is accepted by the tests only when values are distinct, so inputs here have distinct values.',
        'Line 1: N target. Line 2: N sorted distinct integers.',
        'Print the index or -1.',
        ['Keep low and high bounds and check the middle.', 'Halve the search range each step.'],
        '''
n, target = map(int, input().split())
numbers = list(map(int, input().split()))
low, high = 0, n - 1
answer = -1
# The target, if present, always lies between low and high.
while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == target:
        answer = mid
        break
    elif numbers[mid] < target:
        # Target must be in the right half.
        low = mid + 1
    else:
        # Target must be in the left half.
        high = mid - 1
print(answer)
''',
        'Each comparison throws away half the remaining range, which is why binary search is fast.',
        ['7 9\n1 3 5 7 9 11 13\n', '5 4\n2 4 6 8 10\n'],
        ['5 100\n2 4 6 8 10\n', '1 5\n5\n', '6 1\n1 2 3 4 5 6\n'],
        tags='searching, binary search',
    )),
    dict(topic=TOPIC_SEARCH_SORT, **E(
        'Bubble Sort Swaps', 'hard',
        'The first line gives N. The second line has N integers. Sort them with bubble sort (repeatedly swap neighbouring out-of-order pairs) and print the sorted list on line one and the total number of swaps on line two.',
        'Line 1: N. Line 2: N integers.',
        'Line 1: sorted numbers. Line 2: swap count.',
        ['Each pass pushes the largest remaining value to the end.', 'Count every swap you make.'],
        '''
n = int(input())
numbers = list(map(int, input().split()))
swaps = 0
# After each pass, the largest unsorted value sits at the end.
for end in range(n - 1, 0, -1):
    for i in range(end):
        if numbers[i] > numbers[i + 1]:
            numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
            swaps += 1
print(" ".join(map(str, numbers)))
print(swaps)
''',
        'The swap count equals the number of inverted pairs in the original list.',
        ['5\n3 1 4 1 5\n', '3\n1 2 3\n'],
        ['4\n4 3 2 1\n', '1\n9\n', '6\n5 2 8 1 9 3\n'],
        tags='sorting, bubble sort',
    )),
    dict(topic=TOPIC_SEARCH_SORT, **E(
        'Top Three Scores', 'medium',
        'The first line gives N (at least 3). The second line has N scores. Print the three highest scores in descending order, separated by spaces. Duplicates count separately.',
        'Line 1: N. Line 2: N integers.',
        'Print the top three scores.',
        ['Sort descending and take the first three.'],
        '''
n = int(input())
scores = list(map(int, input().split()))
# reverse=True sorts from largest to smallest.
ordered = sorted(scores, reverse=True)
print(" ".join(map(str, ordered[:3])))
''',
        'Sorting descending puts the podium scores at the front.',
        ['6\n50 90 70 90 60 80\n', '3\n10 30 20\n'],
        ['5\n100 100 100 100 100\n', '7\n1 2 3 4 5 6 7\n', '4\n-5 0 5 10\n'],
        tags='sorting, lists',
    )),

    # --- Recursion ------------------------------------------------------
    dict(topic=TOPIC_RECURSION, **E(
        'Recursive Factorial', 'medium',
        'Write a recursive function factorial(n) and use it to print the factorial of the given number. 0! is 1.',
        'One integer N (0 or more).',
        'Print N factorial.',
        ['Base case: factorial(0) is 1.', 'Otherwise n * factorial(n - 1).'],
        '''
def factorial(n):
    # Base case stops the recursion.
    if n == 0:
        return 1
    # Smaller problem: factorial of n - 1.
    return n * factorial(n - 1)

number = int(input())
print(factorial(number))
''',
        'Every recursive function needs a base case and a step towards it.',
        ['5\n', '0\n'],
        ['1\n', '10\n', '7\n'],
        tags='recursion, math',
        starter='def factorial(n):\n    # Return n factorial using recursion.\n    pass\n\nnumber = int(input())\nprint(factorial(number))\n',
    )),
    dict(topic=TOPIC_RECURSION, **E(
        'Recursive Fibonacci', 'medium',
        'Write a recursive function fib(n) where fib(0) = 0 and fib(1) = 1. Read N and print fib(N).',
        'One integer N.',
        'Print fib(N).',
        ['Two base cases: 0 and 1.', 'Otherwise fib(n-1) + fib(n-2).'],
        '''
def fib(n):
    # Two base cases start the series.
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)

number = int(input())
print(fib(number))
''',
        'This simple version repeats a lot of work for big N; that is fine for learning recursion.',
        ['10\n', '0\n'],
        ['1\n', '15\n', '20\n'],
        tags='recursion, series',
        starter='def fib(n):\n    # Return the n-th Fibonacci number using recursion.\n    pass\n\nnumber = int(input())\nprint(fib(number))\n',
    )),
    dict(topic=TOPIC_RECURSION, **E(
        'Recursive Sum 1 to N', 'easy',
        'Write a recursive function total(n) that returns 1 + 2 + ... + n. Read N and print total(N).',
        'One integer N (0 or more).',
        'Print the sum.',
        ['Base case: total(0) is 0.'],
        '''
def total(n):
    if n == 0:
        return 0
    # Add n to the sum of everything below it.
    return n + total(n - 1)

number = int(input())
print(total(number))
''',
        'The recursion peels off one number at a time until nothing remains.',
        ['10\n', '0\n'],
        ['1\n', '100\n', '5\n'],
        tags='recursion',
        starter='def total(n):\n    # Return 1 + 2 + ... + n using recursion.\n    pass\n\nnumber = int(input())\nprint(total(number))\n',
    )),
    dict(topic=TOPIC_RECURSION, **E(
        'Recursive Power', 'medium',
        'Write a recursive function power(base, exponent) that returns base raised to exponent. The exponent is 0 or more. Read base and exponent and print the result.',
        'Two integers: base, then exponent.',
        'Print base raised to exponent.',
        ['Base case: exponent 0 gives 1.', 'Otherwise base * power(base, exponent - 1).'],
        '''
def power(base, exponent):
    # Anything to the power 0 is 1.
    if exponent == 0:
        return 1
    return base * power(base, exponent - 1)

base = int(input())
exponent = int(input())
print(power(base, exponent))
''',
        'Each call reduces the exponent by one until it reaches zero.',
        ['2\n10\n', '5\n0\n'],
        ['3\n5\n', '10\n4\n', '-2\n3\n'],
        tags='recursion, math',
        starter='def power(base, exponent):\n    # Return base raised to exponent using recursion.\n    pass\n\nbase = int(input())\nexponent = int(input())\nprint(power(base, exponent))\n',
    )),
    dict(topic=TOPIC_RECURSION, **E(
        'Recursive Reverse String', 'hard',
        'Write a recursive function reverse(text) that returns the text reversed. Read a word and print reverse of it. Do not use slicing with [::-1].',
        'One line: a word.',
        'Print the reversed word.',
        ['Base case: empty or one-letter text returns itself.', 'Otherwise reverse the rest and add the first letter at the end.'],
        '''
def reverse(text):
    # Short strings are already reversed.
    if len(text) <= 1:
        return text
    # Reverse everything after the first letter,
    # then put the first letter at the end.
    return reverse(text[1:]) + text[0]

word = input()
print(reverse(word))
''',
        'The first letter travels to the end while the rest is reversed recursively.',
        ['python\n', 'a\n'],
        ['hello\n', 'JudgeFlow\n', 'abcd\n'],
        tags='recursion, strings',
        starter='def reverse(text):\n    # Return text reversed using recursion (no [::-1]).\n    pass\n\nword = input()\nprint(reverse(word))\n',
    )),
    dict(topic=TOPIC_RECURSION, **E(
        'Count Digits Recursively', 'medium',
        'Write a recursive function count_digits(n) that returns how many digits n has. Read a non-negative integer and print the digit count. Zero has 1 digit.',
        'One non-negative integer.',
        'Print the number of digits.',
        ['Base case: n below 10 has 1 digit.', 'Otherwise 1 + count_digits(n // 10).'],
        '''
def count_digits(n):
    # A single digit needs no more splitting.
    if n < 10:
        return 1
    # One digit here, plus the digits of the rest.
    return 1 + count_digits(n // 10)

number = int(input())
print(count_digits(number))
''',
        'Each call removes one digit and adds one to the count.',
        ['4729\n', '0\n'],
        ['9\n', '100000\n', '42\n'],
        tags='recursion, digits',
        starter='def count_digits(n):\n    # Return how many digits n has, using recursion.\n    pass\n\nnumber = int(input())\nprint(count_digits(number))\n',
    )),
]
