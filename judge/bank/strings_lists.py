"""String and list exercises."""

from .common import E

TOPIC_STRINGS = 'Strings'
TOPIC_LISTS = 'Lists'

EXERCISES = [
    # --- Strings -------------------------------------------------------
    dict(topic=TOPIC_STRINGS, **E(
        'Reverse a Word', 'easy',
        'Read a word and print it reversed.',
        'One line: a word.',
        'Print the reversed word.',
        ['Slicing with [::-1] reverses a string.'],
        '''
word = input()
# The slice [::-1] walks the string backwards.
print(word[::-1])
''',
        'A step of -1 in slicing reads the string from last to first.',
        ['python\n', 'hello\n'],
        ['a\n', 'JudgeFlow\n', '12345\n'],
        tags='strings, slicing',
    )),
    dict(topic=TOPIC_STRINGS, **E(
        'Palindrome Check', 'medium',
        'Read a word and print "Palindrome" if it reads the same forwards and backwards (ignore letter case), otherwise print "Not Palindrome".',
        'One line: a word.',
        'Print Palindrome or Not Palindrome.',
        ['Lowercase the word, then compare with its reverse.'],
        '''
word = input().lower()
# A palindrome equals its own reverse.
if word == word[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
''',
        'Comparing the word with its reverse is the whole test.',
        ['madam\n', 'hello\n'],
        ['Racecar\n', 'level\n', 'python\n'],
        tags='strings, slicing',
    )),
    dict(topic=TOPIC_STRINGS, **E(
        'Count Words', 'easy',
        'Read a sentence and print how many words it contains. Words are separated by spaces.',
        'One line: a sentence.',
        'Print the word count.',
        ['split() breaks the sentence into words.'],
        '''
sentence = input()
# split() with no argument splits on any run of spaces.
words = sentence.split()
print(len(words))
''',
        'split() also ignores extra spaces, so counting is reliable.',
        ['I love Python programming\n', 'Hello\n'],
        ['The quick brown fox jumps\n', 'one two\n', 'a b c d e f\n'],
        tags='strings, split',
    )),
    dict(topic=TOPIC_STRINGS, **E(
        'Uppercase Shout', 'easy',
        'Read a sentence and print it in all capital letters followed by an exclamation mark.',
        'One line: a sentence.',
        'Print the sentence in capitals with ! at the end.',
        ['upper() converts the whole string.'],
        '''
sentence = input()
# upper() returns a new string in capitals.
print(sentence.upper() + "!")
''',
        'Strings are immutable, so upper() builds a new string instead of changing the old one.',
        ['hello world\n', 'python is fun\n'],
        ['quiet please\n', 'a\n', 'Mixed Case Text\n'],
        tags='strings, methods',
    )),
    dict(topic=TOPIC_STRINGS, **E(
        'Remove Vowels', 'medium',
        'Read a sentence and print it with all vowels (a, e, i, o, u, either case) removed. Keep everything else, including spaces.',
        'One line: a sentence.',
        'Print the sentence without vowels.',
        ['Build a new string keeping only non-vowel characters.'],
        '''
sentence = input()
result = ""
for ch in sentence:
    # Keep the character only when it is not a vowel.
    if ch.lower() not in "aeiou":
        result += ch
print(result)
''',
        'Checking ch.lower() handles capital vowels with the same test.',
        ['Hello World\n', 'Python\n'],
        ['AEIOU test\n', 'xyz\n', 'Programming\n'],
        tags='strings, loops',
    )),
    dict(topic=TOPIC_STRINGS, **E(
        'First and Last Letter', 'easy',
        'Read a word and print its first and last letters separated by a space. If the word has one letter, print that letter twice.',
        'One line: a word.',
        'Print "<first> <last>".',
        ['Index 0 is the first letter, index -1 is the last.'],
        '''
word = input()
# Negative index -1 means the last character.
print(word[0], word[-1])
''',
        'Python indexes from both ends: 0 from the start, -1 from the end.',
        ['python\n', 'a\n'],
        ['hello\n', 'Judge\n', 'zz\n'],
        tags='strings, indexing',
    )),
    dict(topic=TOPIC_STRINGS, **E(
        'Count a Letter', 'easy',
        'The first line is a sentence and the second line is a single letter. Print how many times the letter appears in the sentence, ignoring case.',
        'Line 1: sentence. Line 2: one letter.',
        'Print the count.',
        ['Lowercase both, then use count().'],
        '''
sentence = input().lower()
letter = input().lower()
# count() finds every occurrence of the letter.
print(sentence.count(letter))
''',
        'Lowercasing both sides makes the count case-insensitive.',
        ['Banana\nA\n', 'Hello World\nl\n'],
        ['Mississippi\ns\n', 'abc\nz\n', 'AaAa\na\n'],
        tags='strings, methods',
    )),
    dict(topic=TOPIC_STRINGS, **E(
        'Title Case Name', 'easy',
        'Read a full name written in any case and print it in title case, where each word starts with a capital letter.',
        'One line: a full name.',
        'Print the name in title case.',
        ['The title() method does exactly this.'],
        '''
name = input()
# title() capitalises the first letter of every word.
print(name.title())
''',
        'One built-in method handles every word in the name.',
        ['ali raza\n', 'FATIMA NOOR\n'],
        ['aHmEd kHaN\n', 'ayesha\n', 'muhammad bilal ahmed\n'],
        tags='strings, methods',
    )),
    dict(topic=TOPIC_STRINGS, **E(
        'Longest Word', 'medium',
        'Read a sentence and print its longest word. If two words share the longest length, print the one that appears first.',
        'One line: a sentence.',
        'Print the longest word.',
        ['Track the best word so far and only replace it when a longer one appears.'],
        '''
words = input().split()
longest = ""
for word in words:
    # Strictly greater keeps the first word when lengths tie.
    if len(word) > len(longest):
        longest = word
print(longest)
''',
        'Using > instead of >= is what keeps the earliest longest word.',
        ['I love programming very much\n', 'a bb ccc\n'],
        ['hello world\n', 'one\n', 'aa bb cc\n'],
        tags='strings, loops',
    )),
    dict(topic=TOPIC_STRINGS, **E(
        'Anagram Check', 'hard',
        'Read two words. Print "Anagram" if they use exactly the same letters the same number of times (ignore case), otherwise print "Not Anagram".',
        'Two lines, one word each.',
        'Print Anagram or Not Anagram.',
        ['Sorting the letters of both words makes them comparable.'],
        '''
first = input().lower()
second = input().lower()
# Anagrams have identical sorted letters.
if sorted(first) == sorted(second):
    print("Anagram")
else:
    print("Not Anagram")
''',
        'Sorting removes order, leaving only which letters are used and how often.',
        ['listen\nsilent\n', 'hello\nworld\n'],
        ['Dormitory\ndirtyroom\n', 'abc\nabd\n', 'aab\naba\n'],
        tags='strings, sorting',
    )),
    dict(topic=TOPIC_STRINGS, **E(
        'Caesar Shift by One', 'hard',
        'Encrypt a lowercase message by shifting each letter one step forward in the alphabet: a becomes b, b becomes c, and z becomes a. Spaces stay as spaces. The input contains only lowercase letters and spaces.',
        'One line: the message.',
        'Print the encrypted message.',
        ['ord() and chr() convert between letters and codes.', 'Handle z wrapping back to a.'],
        '''
message = input()
result = ""
for ch in message:
    if ch == " ":
        result += " "
    elif ch == "z":
        # Wrap around to the start of the alphabet.
        result += "a"
    else:
        # Next letter: code + 1, back to a character.
        result += chr(ord(ch) + 1)
print(result)
''',
        'Letters have consecutive codes, so shifting is just adding 1 to the code.',
        ['abc xyz\n', 'hello\n'],
        ['zoo\n', 'python\n', 'a z\n'],
        tags='strings, cipher',
    )),
    dict(topic=TOPIC_STRINGS, **E(
        'Compress Repeated Letters', 'hard',
        'Compress a word by replacing each run of the same letter with the letter followed by its count. For example aaabbc becomes a3b2c1. Letters are lowercase.',
        'One line: a word.',
        'Print the compressed form.',
        ['Walk the word and count how long each run lasts.'],
        '''
word = input()
result = ""
i = 0
# i marks the start of the current run of equal letters.
while i < len(word):
    j = i
    # Extend j while the same letter continues.
    while j < len(word) and word[j] == word[i]:
        j += 1
    result += word[i] + str(j - i)
    i = j
print(result)
''',
        'Two pointers find each run: i at its start, j just past its end, so j - i is the count.',
        ['aaabbc\n', 'abc\n'],
        ['aaaa\n', 'aabbaa\n', 'z\n'],
        tags='strings, loops',
    )),

    # --- Lists ---------------------------------------------------------
    dict(topic=TOPIC_LISTS, **E(
        'Sum of a List', 'easy',
        'The first line gives N. The second line has N integers separated by spaces. Print their sum.',
        'Line 1: N. Line 2: N integers.',
        'Print the sum.',
        ['sum() adds a whole list at once.'],
        '''
n = int(input())
numbers = list(map(int, input().split()))
# sum() is the built-in way to total a list.
print(sum(numbers))
''',
        'After converting to integers, sum() does the adding.',
        ['5\n1 2 3 4 5\n', '3\n10 20 30\n'],
        ['1\n42\n', '4\n-1 -2 -3 -4\n', '6\n5 5 5 5 5 5\n'],
        tags='lists, sum',
    )),
    dict(topic=TOPIC_LISTS, **E(
        'Largest in a List', 'easy',
        'The first line gives N. The second line has N integers. Print the largest value.',
        'Line 1: N. Line 2: N integers.',
        'Print the largest integer.',
        ['max() works on a list directly.'],
        '''
n = int(input())
numbers = list(map(int, input().split()))
# max() scans the list for the biggest value.
print(max(numbers))
''',
        'max() scans the list and returns the biggest value.',
        ['5\n3 9 2 7 5\n', '1\n-4\n'],
        ['4\n10 10 9 10\n', '3\n-5 -1 -9\n', '6\n1 2 3 4 5 6\n'],
        tags='lists, max',
    )),
    dict(topic=TOPIC_LISTS, **E(
        'Average Marks of Class', 'easy',
        'The first line gives the number of students. The second line has their marks. Print the class average rounded to 2 decimal places.',
        'Line 1: N. Line 2: N integers.',
        'Print the average with 2 decimal places.',
        ['Average = sum / count.'],
        '''
n = int(input())
marks = list(map(int, input().split()))
# Total marks divided by number of students.
average = sum(marks) / len(marks)
print(f"{average:.2f}")
''',
        'len() gives the real count, so the average stays correct.',
        ['4\n80 90 70 60\n', '1\n95\n'],
        ['3\n33 34 35\n', '5\n100 100 100 100 99\n', '2\n0 100\n'],
        tags='lists, average',
    )),
    dict(topic=TOPIC_LISTS, **E(
        'Count Passing Students', 'easy',
        'The first line gives N. The second line has N marks. A student passes with 50 or more. Print how many students passed.',
        'Line 1: N. Line 2: N integers.',
        'Print the number of passing students.',
        ['Count values that are >= 50.'],
        '''
n = int(input())
marks = list(map(int, input().split()))
# Count every mark that reaches the pass mark of 50.
passed = 0
for mark in marks:
    if mark >= 50:
        passed += 1
print(passed)
''',
        'A counter with a condition is the standard counting pattern.',
        ['5\n45 60 50 30 90\n', '3\n10 20 30\n'],
        ['1\n50\n', '4\n49 50 51 52\n', '6\n100 0 100 0 100 0\n'],
        tags='lists, counting',
    )),
    dict(topic=TOPIC_LISTS, **E(
        'Second Largest', 'medium',
        'The first line gives N (at least 2). The second line has N integers with at least two different values. Print the second largest distinct value.',
        'Line 1: N. Line 2: N integers.',
        'Print the second largest distinct value.',
        ['Remove duplicates with set(), sort, then pick second from the end.'],
        '''
n = int(input())
numbers = list(map(int, input().split()))
# set() removes duplicates so equal largest values count once.
unique = sorted(set(numbers))
# After sorting ascending, index -2 is second largest.
print(unique[-2])
''',
        'Distinct values first, then sorting makes "second largest" a simple index.',
        ['5\n3 9 2 7 5\n', '4\n10 10 9 8\n'],
        ['2\n1 2\n', '6\n5 5 5 4 4 3\n', '3\n-1 -2 -3\n'],
        tags='lists, set, sorting',
    )),
    dict(topic=TOPIC_LISTS, **E(
        'Remove Duplicates Keep Order', 'medium',
        'The first line gives N. The second line has N integers. Print the values with duplicates removed, keeping the order in which each value first appears, separated by spaces.',
        'Line 1: N. Line 2: N integers.',
        'Print the unique values in first-seen order.',
        ['Remember seen values in a set while building the result.'],
        '''
n = int(input())
numbers = list(map(int, input().split()))
seen = set()
result = []
for number in numbers:
    # Only keep a value the first time it appears.
    if number not in seen:
        seen.add(number)
        result.append(str(number))
print(" ".join(result))
''',
        'The set answers "seen before?" quickly while the list preserves order.',
        ['7\n1 2 2 3 1 4 3\n', '3\n5 5 5\n'],
        ['1\n9\n', '6\n3 1 3 1 3 1\n', '5\n10 20 30 20 10\n'],
        tags='lists, set',
    )),
    dict(topic=TOPIC_LISTS, **E(
        'Rotate List Left', 'medium',
        'The first line gives N and K. The second line has N integers. Rotate the list left by K positions (K may be larger than N) and print the result separated by spaces.',
        'Line 1: N K. Line 2: N integers.',
        'Print the rotated list.',
        ['K % N is the real rotation amount.', 'Slicing can join the two parts.'],
        '''
n, k = map(int, input().split())
numbers = list(map(int, input().split()))
# Rotating by N brings the list back, so keep only the remainder.
k = k % n
rotated = numbers[k:] + numbers[:k]
print(" ".join(map(str, rotated)))
''',
        'Slicing splits the list at k and joins the parts in swapped order.',
        ['5 2\n1 2 3 4 5\n', '4 4\n10 20 30 40\n'],
        ['5 7\n1 2 3 4 5\n', '1 3\n9\n', '6 1\n5 6 7 8 9 10\n'],
        tags='lists, slicing',
    )),
    dict(topic=TOPIC_LISTS, **E(
        'Even Numbers Only', 'easy',
        'The first line gives N. The second line has N integers. Print only the even numbers, in order, separated by spaces. If there are none, print "None".',
        'Line 1: N. Line 2: N integers.',
        'Print the even numbers or None.',
        ['Filter the list, then check whether anything remains.'],
        '''
n = int(input())
numbers = list(map(int, input().split()))
# Keep only values divisible by 2.
evens = [str(x) for x in numbers if x % 2 == 0]
if evens:
    print(" ".join(evens))
else:
    print("None")
''',
        'A list comprehension filters in one readable line.',
        ['6\n1 2 3 4 5 6\n', '3\n1 3 5\n'],
        ['1\n0\n', '4\n-2 -1 0 1\n', '5\n10 15 20 25 30\n'],
        tags='lists, comprehension',
    )),
    dict(topic=TOPIC_LISTS, **E(
        'Squares of Numbers', 'easy',
        'The first line gives N. The second line has N integers. Print the square of each number, separated by spaces.',
        'Line 1: N. Line 2: N integers.',
        'Print the squares.',
        ['A list comprehension can transform every value.'],
        '''
n = int(input())
numbers = list(map(int, input().split()))
# Square each value and convert to text for joining.
squares = [str(x * x) for x in numbers]
print(" ".join(squares))
''',
        'Comprehensions are the clean way to transform a whole list.',
        ['4\n1 2 3 4\n', '1\n-5\n'],
        ['3\n0 10 20\n', '5\n2 4 6 8 10\n', '2\n100 200\n'],
        tags='lists, comprehension',
    )),
    dict(topic=TOPIC_LISTS, **E(
        'Running Total', 'medium',
        'The first line gives N. The second line has N integers. Print the running total after each number, separated by spaces. For 1 2 3 the answer is 1 3 6.',
        'Line 1: N. Line 2: N integers.',
        'Print the running totals.',
        ['Keep a total and append it after each addition.'],
        '''
n = int(input())
numbers = list(map(int, input().split()))
total = 0
result = []
for number in numbers:
    total += number
    # Record the total so far after each step.
    result.append(str(total))
print(" ".join(result))
''',
        'Appending the accumulator each round captures every intermediate total.',
        ['4\n1 2 3 4\n', '1\n7\n'],
        ['5\n10 -5 10 -5 10\n', '3\n100 200 300\n', '6\n1 1 1 1 1 1\n'],
        tags='lists, accumulator',
    )),
    dict(topic=TOPIC_LISTS, **E(
        'Pairs That Sum to Target', 'hard',
        'The first line gives N and a target T. The second line has N integers. Count the pairs of positions (i, j) with i < j whose values add up to T.',
        'Line 1: N T. Line 2: N integers.',
        'Print the number of pairs.',
        ['For each value, count how many earlier values complete the target.', 'A dictionary of seen counts makes it fast.'],
        '''
n, target = map(int, input().split())
numbers = list(map(int, input().split()))
seen = {}
pairs = 0
for number in numbers:
    # Earlier values equal to target - number form a pair with it.
    pairs += seen.get(target - number, 0)
    seen[number] = seen.get(number, 0) + 1
print(pairs)
''',
        'Counting complements seen so far counts each pair exactly once, in one pass.',
        ['5 6\n1 5 3 3 2\n', '4 10\n5 5 5 5\n'],
        ['3 100\n1 2 3\n', '6 7\n1 6 2 5 3 4\n', '2 0\n-1 1\n'],
        tags='lists, dictionary',
    )),
    dict(topic=TOPIC_LISTS, **E(
        'Longest Increasing Run', 'hard',
        'The first line gives N. The second line has N integers. Print the length of the longest run of strictly increasing consecutive values.',
        'Line 1: N. Line 2: N integers.',
        'Print the longest run length.',
        ['Track the current run length and the best so far.'],
        '''
n = int(input())
numbers = list(map(int, input().split()))
best = 1
current = 1
for i in range(1, n):
    if numbers[i] > numbers[i - 1]:
        # The run continues.
        current += 1
    else:
        # The run breaks; start a new one.
        current = 1
    if current > best:
        best = current
print(best)
''',
        'One pass keeps the current run and remembers the longest seen.',
        ['7\n1 2 3 1 2 3 4\n', '1\n5\n'],
        ['5\n5 4 3 2 1\n', '6\n1 3 2 4 6 5\n', '4\n2 2 2 2\n'],
        tags='lists, loops',
    )),
]
