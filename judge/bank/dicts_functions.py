"""Dictionary and function exercises."""

from .common import E

TOPIC_DICTS = 'Dictionaries'
TOPIC_FUNCTIONS = 'Functions'

EXERCISES = [
    # --- Dictionaries --------------------------------------------------
    dict(topic=TOPIC_DICTS, **E(
        'Word Frequency', 'medium',
        'Read a sentence of lowercase words separated by spaces. Print each distinct word with its count, one per line, in alphabetical order, in the format "word: count".',
        'One line: the sentence.',
        'Print "word: count" lines in alphabetical order.',
        ['Count with a dictionary, then sort the keys.'],
        '''
words = input().split()
counts = {}
for word in words:
    # get() returns 0 the first time a word is seen.
    counts[word] = counts.get(word, 0) + 1
for word in sorted(counts):
    print(f"{word}: {counts[word]}")
''',
        'A dictionary counts occurrences; sorted keys give alphabetical output.',
        ['apple banana apple\n', 'cat dog cat bird dog cat\n'],
        ['one\n', 'b a b a c\n', 'red blue red green blue red\n'],
        tags='dictionary, counting',
    )),
    dict(topic=TOPIC_DICTS, **E(
        'Most Frequent Number', 'medium',
        'The first line gives N. The second line has N integers. Print the value that appears most often. If there is a tie, print the smallest such value.',
        'Line 1: N. Line 2: N integers.',
        'Print the most frequent value.',
        ['Count frequencies, find the highest count, then the smallest value with it.'],
        '''
n = int(input())
numbers = list(map(int, input().split()))
counts = {}
for number in numbers:
    counts[number] = counts.get(number, 0) + 1
highest = max(counts.values())
# Among values with the highest count, choose the smallest.
answer = min(value for value, count in counts.items() if count == highest)
print(answer)
''',
        'Two steps: find the best frequency, then break ties by smallest value.',
        ['7\n1 2 2 3 3 3 1\n', '4\n5 5 6 6\n'],
        ['1\n9\n', '6\n4 4 4 2 2 2\n', '5\n-1 -1 0 0 0\n'],
        tags='dictionary, counting',
    )),
    dict(topic=TOPIC_DICTS, **E(
        'Student Marks Lookup', 'easy',
        'The first line gives N. Each of the next N lines has a name and marks. The last line is a name to look up. Print that student\'s marks, or "Not Found" if the name is not in the list.',
        'Line 1: N. Next N lines: name marks. Last line: name to find.',
        'Print the marks or Not Found.',
        ['Store name -> marks in a dictionary.'],
        '''
n = int(input())
marks_by_name = {}
for _ in range(n):
    name, marks = input().split()
    marks_by_name[name] = int(marks)
target = input()
# "in" checks whether the key exists before reading it.
if target in marks_by_name:
    print(marks_by_name[target])
else:
    print("Not Found")
''',
        'A dictionary is a lookup table: name in, marks out.',
        ['3\nAli 80\nFatima 95\nAhmed 70\nFatima\n', '2\nAli 80\nAhmed 70\nBilal\n'],
        ['1\nAyesha 100\nAyesha\n', '3\nA 10\nB 20\nC 30\nB\n', '2\nX 5\nY 6\nZ\n'],
        tags='dictionary, lookup',
    )),
    dict(topic=TOPIC_DICTS, **E(
        'Count Letters', 'medium',
        'Read a lowercase word. Print each distinct letter with its count, one per line in alphabetical order, in the format "letter count".',
        'One line: a word.',
        'Print "letter count" lines.',
        ['Same counting pattern as word frequency, per character.'],
        '''
word = input()
# Count how often each letter appears.
counts = {}
for ch in word:
    counts[ch] = counts.get(ch, 0) + 1
for ch in sorted(counts):
    print(ch, counts[ch])
''',
        'Iterating a string gives its characters one by one.',
        ['banana\n', 'hello\n'],
        ['aaa\n', 'abc\n', 'mississippi\n'],
        tags='dictionary, strings',
    )),
    dict(topic=TOPIC_DICTS, **E(
        'Shopping Cart Total', 'medium',
        'The first line gives N, the number of price entries. Each of the next N lines has an item name and its price. The last line lists items bought, separated by spaces (an item may appear more than once). Print the total cost as an integer.',
        'Line 1: N. Next N lines: item price. Last line: bought items.',
        'Print the total cost.',
        ['Build a price dictionary, then add up the bought items.'],
        '''
n = int(input())
prices = {}
for _ in range(n):
    item, price = input().split()
    prices[item] = int(price)
total = 0
for item in input().split():
    # Each appearance in the bought list adds the price again.
    total += prices[item]
print(total)
''',
        'The dictionary turns item names into prices for the summing loop.',
        ['3\napple 50\nbanana 30\nmango 80\napple mango apple\n', '2\npen 20\nbook 150\nbook\n'],
        ['1\nrice 200\nrice rice rice\n', '3\na 10\nb 20\nc 30\nc b a\n', '2\nx 5\ny 7\ny y x\n'],
        tags='dictionary, money',
    )),
    dict(topic=TOPIC_DICTS, **E(
        'First Non-Repeating Letter', 'hard',
        'Read a lowercase word and print the first letter that appears exactly once. If every letter repeats, print "None".',
        'One line: a word.',
        'Print the letter or None.',
        ['Count all letters first, then scan the word again in order.'],
        '''
word = input()
counts = {}
for ch in word:
    counts[ch] = counts.get(ch, 0) + 1
answer = "None"
# Second scan in original order finds the first unique letter.
for ch in word:
    if counts[ch] == 1:
        answer = ch
        break
print(answer)
''',
        'Counting first, then scanning in order, gives the first letter with count one.',
        ['swiss\n', 'aabb\n'],
        ['abcab\n', 'z\n', 'aabbcdd\n'],
        tags='dictionary, strings',
    )),
    dict(topic=TOPIC_DICTS, **E(
        'Group Words by Length', 'hard',
        'Read a sentence of lowercase words. For each word length present, print "<length>: <words>" where words of that length are listed in the order they appear, separated by spaces. Print lengths in increasing order.',
        'One line: the sentence.',
        'Print one line per length.',
        ['Use a dictionary mapping length to a list of words.'],
        '''
words = input().split()
groups = {}
for word in words:
    length = len(word)
    # setdefault creates the empty list the first time.
    groups.setdefault(length, []).append(word)
for length in sorted(groups):
    print(f"{length}: {' '.join(groups[length])}")
''',
        'A dictionary of lists groups items by their key while keeping order inside each group.',
        ['a cat dog bird fish\n', 'hi hello hey\n'],
        ['one two three\n', 'a bb ccc dddd\n', 'red green blue\n'],
        tags='dictionary, grouping',
    )),
    dict(topic=TOPIC_DICTS, **E(
        'Vote Winner', 'medium',
        'The first line gives N votes. Each of the next N lines is a candidate name. Print the candidate with the most votes. If there is a tie, print the alphabetically first among those tied.',
        'Line 1: N. Next N lines: candidate names.',
        'Print the winning name.',
        ['Count votes, then apply the tie rule.'],
        '''
n = int(input())
votes = {}
for _ in range(n):
    name = input()
    votes[name] = votes.get(name, 0) + 1
highest = max(votes.values())
# Alphabetically first among candidates with the highest votes.
winner = min(name for name, count in votes.items() if count == highest)
print(winner)
''',
        'Same pattern as most-frequent-number, with names instead of numbers.',
        ['5\nAli\nFatima\nAli\nAhmed\nAli\n', '4\nBilal\nAyesha\nBilal\nAyesha\n'],
        ['1\nZain\n', '6\nA\nB\nC\nA\nB\nA\n', '3\nSara\nOmar\nSara\n'],
        tags='dictionary, counting',
    )),

    # --- Functions -----------------------------------------------------
    dict(topic=TOPIC_FUNCTIONS, **E(
        'Square Function', 'easy',
        'Write a function square(n) that returns n squared. Read one integer and print square of it using your function.',
        'One integer.',
        'Print its square.',
        ['Define the function with def and return the value.'],
        '''
def square(n):
    # return sends the value back to the caller.
    return n * n

number = int(input())
print(square(number))
''',
        'The function does the calculation; the main code reads input and prints.',
        ['5\n', '-3\n'],
        ['0\n', '12\n', '100\n'],
        tags='functions',
        starter='def square(n):\n    # Return n squared.\n    pass\n\nnumber = int(input())\nprint(square(number))\n',
    )),
    dict(topic=TOPIC_FUNCTIONS, **E(
        'Is Prime Function', 'medium',
        'Write a function is_prime(n) that returns True when n is prime. Read one integer and print "Prime" or "Not Prime" using your function.',
        'One integer.',
        'Print Prime or Not Prime.',
        ['Numbers below 2 are not prime.', 'Test divisors up to the square root.'],
        '''
def is_prime(n):
    if n < 2:
        return False
    divisor = 2
    # Only test divisors up to the square root of n.
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True

number = int(input())
print("Prime" if is_prime(number) else "Not Prime")
''',
        'If a divisor exists above the square root, its partner below it would already have been found.',
        ['7\n', '9\n'],
        ['2\n', '1\n', '97\n'],
        tags='functions, math',
        starter='def is_prime(n):\n    # Return True when n is prime.\n    pass\n\nnumber = int(input())\nprint("Prime" if is_prime(number) else "Not Prime")\n',
    )),
    dict(topic=TOPIC_FUNCTIONS, **E(
        'Count Vowels Function', 'easy',
        'Write a function count_vowels(text) that returns how many vowels the text contains. Read a sentence and print the count using your function.',
        'One line: a sentence.',
        'Print the vowel count.',
        ['Lowercase inside the function so case does not matter.'],
        '''
def count_vowels(text):
    # Lowercase first so capital vowels count too.
    count = 0
    for ch in text.lower():
        if ch in "aeiou":
            count += 1
    return count

sentence = input()
print(count_vowels(sentence))
''',
        'The function owns the counting logic; the caller just passes the sentence.',
        ['Hello World\n', 'Python\n'],
        ['AEIOU\n', 'xyz\n', 'Education\n'],
        tags='functions, strings',
        starter='def count_vowels(text):\n    # Return the number of vowels in text.\n    pass\n\nsentence = input()\nprint(count_vowels(sentence))\n',
    )),
    dict(topic=TOPIC_FUNCTIONS, **E(
        'GCD Function', 'medium',
        'Write a function gcd(a, b) that returns the greatest common divisor using the Euclidean algorithm. Read two integers and print their GCD using your function.',
        'Two integers, one per line.',
        'Print the GCD.',
        ['Repeatedly replace (a, b) with (b, a % b) until b is 0.'],
        '''
def gcd(a, b):
    # Euclidean algorithm: shrink the pair using remainders.
    while b != 0:
        a, b = b, a % b
    return a

first = int(input())
second = int(input())
print(gcd(first, second))
''',
        'Each step replaces the larger number with the remainder, quickly reaching the GCD.',
        ['12\n18\n', '7\n5\n'],
        ['100\n10\n', '17\n17\n', '48\n36\n'],
        tags='functions, math',
        starter='def gcd(a, b):\n    # Return the greatest common divisor.\n    pass\n\nfirst = int(input())\nsecond = int(input())\nprint(gcd(first, second))\n',
    )),
    dict(topic=TOPIC_FUNCTIONS, **E(
        'Apply Discount Function', 'easy',
        'Write a function discounted(price, percent) that returns the price after removing percent percent. Read a price and a percent, then print the result rounded to 2 decimal places.',
        'Line 1: price. Line 2: percent.',
        'Print the discounted price with 2 decimal places.',
        ['The amount removed is price * percent / 100.'],
        '''
def discounted(price, percent):
    # Work out the money removed, then subtract it.
    removed = price * percent / 100
    return price - removed

price = float(input())
percent = float(input())
print(f"{discounted(price, percent):.2f}")
''',
        'Naming the intermediate value makes the formula easy to follow.',
        ['1000\n10\n', '500\n20\n'],
        ['999\n50\n', '250\n0\n', '80\n25\n'],
        tags='functions, money',
        starter='def discounted(price, percent):\n    # Return price after removing percent percent.\n    pass\n\nprice = float(input())\npercent = float(input())\nprint(f"{discounted(price, percent):.2f}")\n',
    )),
    dict(topic=TOPIC_FUNCTIONS, **E(
        'Power Function', 'medium',
        'Write a function power(base, exponent) that returns base raised to exponent using a loop (do not use ** or pow). The exponent is 0 or more. Read base and exponent and print the result.',
        'Two integers: base, then exponent.',
        'Print base raised to exponent.',
        ['Multiply the result by base, exponent times.'],
        '''
def power(base, exponent):
    result = 1
    # Multiply by base once per exponent step.
    for _ in range(exponent):
        result *= base
    return result

base = int(input())
exponent = int(input())
print(power(base, exponent))
''',
        'Starting from 1 makes exponent 0 return 1, as it should.',
        ['2\n10\n', '5\n0\n'],
        ['3\n4\n', '10\n3\n', '-2\n3\n'],
        tags='functions, loops',
        starter='def power(base, exponent):\n    # Return base raised to exponent using a loop.\n    pass\n\nbase = int(input())\nexponent = int(input())\nprint(power(base, exponent))\n',
    )),
    dict(topic=TOPIC_FUNCTIONS, **E(
        'Palindrome Function', 'easy',
        'Write a function is_palindrome(text) that returns True when the text reads the same both ways, ignoring case and spaces. Read a line and print "Yes" or "No" using your function.',
        'One line: text.',
        'Print Yes or No.',
        ['Remove spaces and lowercase before comparing with the reverse.'],
        '''
def is_palindrome(text):
    # Clean the text: lowercase, no spaces.
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

line = input()
print("Yes" if is_palindrome(line) else "No")
''',
        'Cleaning first means "Never odd or even" style phrases work too.',
        ['Never odd or even\n', 'hello world\n'],
        ['Race car\n', 'python\n', 'Was it a car or a cat I saw\n'],
        tags='functions, strings',
        starter='def is_palindrome(text):\n    # Return True when text is a palindrome, ignoring case and spaces.\n    pass\n\nline = input()\nprint("Yes" if is_palindrome(line) else "No")\n',
    )),
    dict(topic=TOPIC_FUNCTIONS, **E(
        'Digit Sum Function Repeated', 'hard',
        'Write a function digit_sum(n) that returns the sum of digits. Read a number and repeatedly replace it with its digit sum until one digit remains. Print that final digit. For example 9875 -> 29 -> 11 -> 2.',
        'One non-negative integer.',
        'Print the final single digit.',
        ['Reuse your function inside a while loop.'],
        '''
def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10
        n = n // 10
    return total

number = int(input())
# Keep collapsing until a single digit remains.
while number >= 10:
    number = digit_sum(number)
print(number)
''',
        'The function does one collapse; the outer loop repeats it until one digit is left.',
        ['9875\n', '5\n'],
        ['0\n', '999999\n', '12345\n'],
        tags='functions, digits',
        starter='def digit_sum(n):\n    # Return the sum of the digits of n.\n    pass\n\nnumber = int(input())\n# Keep applying digit_sum until one digit remains.\nprint(number)\n',
    )),
]
