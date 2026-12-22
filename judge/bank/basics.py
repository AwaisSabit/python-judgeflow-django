"""Input/output, arithmetic and conditions exercises."""

from .common import E

TOPIC_IO = 'Input, Output and Arithmetic'
TOPIC_CONDITIONS = 'Conditions'

EXERCISES = [
    # --- Input, Output and Arithmetic ---------------------------------
    dict(topic=TOPIC_IO, **E(
        'Greet by Name', 'easy',
        'Read a name and print a greeting for that person.',
        'One line containing a name.',
        'Print: Hello, <name>!',
        ['input() reads one line as text.', 'Use an f-string to build the greeting.'],
        '''
# Read the name as text (input always gives a string).
name = input()
# Build the greeting with an f-string and print it.
print(f"Hello, {name}!")
''',
        'input() reads the whole line. An f-string places the name inside the greeting text.',
        ['Ali\n', 'Fatima Noor\n'],
        ['Ahmed\n', 'Ayesha Khan\n', 'Bilal\n'],
        tags='input, print, strings',
    )),
    dict(topic=TOPIC_IO, **E(
        'Add Two Numbers', 'easy',
        'Read two integers and print their sum.',
        'Two integers, each on its own line.',
        'Print the sum as an integer.',
        ['Convert each input with int() before adding.'],
        '''
# input() gives text, so convert both values to integers.
first = int(input())
second = int(input())
# Add them and print the result.
print(first + second)
''',
        'Without int() the two values would join as text instead of adding as numbers.',
        ['3\n4\n', '10\n25\n'],
        ['0\n0\n', '-5\n5\n', '123\n877\n'],
        tags='input, arithmetic',
    )),
    dict(topic=TOPIC_IO, **E(
        'Rectangle Area and Perimeter', 'easy',
        'Read the length and width of a rectangle. Print its area on the first line and its perimeter on the second line.',
        'Two integers: length, then width.',
        'Area on line one, perimeter on line two.',
        ['Area = length * width.', 'Perimeter = 2 * (length + width).'],
        '''
length = int(input())
width = int(input())
# Area is length times width.
print(length * width)
# Perimeter goes around all four sides: two lengths + two widths.
print(2 * (length + width))
''',
        'Two separate formulas, two print statements, one answer per line.',
        ['5\n3\n', '10\n10\n'],
        ['1\n1\n', '7\n2\n', '12\n9\n'],
        tags='arithmetic, geometry',
    )),
    dict(topic=TOPIC_IO, **E(
        'Average of Three Marks', 'easy',
        'A student scored marks in three subjects. Print the average rounded to 2 decimal places.',
        'Three integers, one per line.',
        'Print the average with exactly 2 decimal places.',
        ['Add the marks and divide by 3.', 'Format with f"{value:.2f}".'],
        '''
# Read the three subject marks.
a = int(input())
b = int(input())
c = int(input())
# The average is the total divided by the number of subjects.
average = (a + b + c) / 3
# :.2f keeps exactly two digits after the decimal point.
print(f"{average:.2f}")
''',
        'Division with / always gives a float, and the format spec .2f rounds it neatly.',
        ['80\n90\n100\n', '70\n75\n80\n'],
        ['100\n100\n100\n', '33\n34\n35\n', '0\n0\n1\n'],
        tags='arithmetic, formatting',
    )),
    dict(topic=TOPIC_IO, **E(
        'Celsius to Fahrenheit', 'easy',
        'Convert a temperature from Celsius to Fahrenheit using the formula F = C * 9/5 + 32. Print the result rounded to 1 decimal place.',
        'One number (can be decimal), the Celsius temperature.',
        'Print the Fahrenheit temperature with 1 decimal place.',
        ['Read the value with float().', 'Apply the formula exactly as written.'],
        '''
# float() allows decimal temperatures like 36.5.
celsius = float(input())
# Apply the conversion formula.
fahrenheit = celsius * 9 / 5 + 32
print(f"{fahrenheit:.1f}")
''',
        'The formula is applied directly; .1f rounds the answer to one decimal place.',
        ['0\n', '100\n'],
        ['37\n', '-40\n', '25.5\n'],
        tags='arithmetic, float',
    )),
    dict(topic=TOPIC_IO, **E(
        'Swap Two Values', 'easy',
        'Read two integers and print them swapped: the second value first, then the first value, separated by a space.',
        'Two integers, each on its own line.',
        'Print "<second> <first>".',
        ['Python can swap in one line: a, b = b, a.'],
        '''
a = int(input())
b = int(input())
# Tuple assignment swaps both values at the same time,
# so no temporary variable is needed.
a, b = b, a
print(a, b)
''',
        'Python evaluates the right side first, then assigns, which makes swapping safe in one line.',
        ['3\n9\n', '100\n1\n'],
        ['0\n0\n', '-4\n7\n', '55\n55\n'],
        tags='variables',
    )),
    dict(topic=TOPIC_IO, **E(
        'Seconds to Hours Minutes Seconds', 'medium',
        'A video length is given in seconds. Convert it to hours, minutes and seconds.',
        'One integer: total seconds.',
        'Print "<hours>h <minutes>m <seconds>s", for example 1h 1m 1s.',
        ['Use // for whole hours and % for the remainder.', 'Repeat the same idea for minutes.'],
        '''
total = int(input())
# Whole hours: how many full groups of 3600 seconds fit?
hours = total // 3600
# Whatever is left after removing the hours.
remaining = total % 3600
# Whole minutes inside the remainder.
minutes = remaining // 60
seconds = remaining % 60
print(f"{hours}h {minutes}m {seconds}s")
''',
        'Integer division // gives whole groups and % gives the leftover. Apply it twice: hours, then minutes.',
        ['3661\n', '45\n'],
        ['0\n', '3600\n', '86399\n'],
        tags='arithmetic, division',
    )),
    dict(topic=TOPIC_IO, **E(
        'Shopping Bill with Discount', 'medium',
        'A shop gives 10% discount when the bill is Rs 5000 or more, otherwise no discount. Read the bill amount and print the amount to pay, rounded to 2 decimal places.',
        'One number: the bill amount in rupees.',
        'Print the payable amount with 2 decimal places.',
        ['Check the amount with if before applying the discount.'],
        '''
bill = float(input())
# The discount only applies at Rs 5000 or above.
if bill >= 5000:
    # Paying 90% of the bill means 10% is removed.
    bill = bill * 0.9
print(f"{bill:.2f}")
''',
        'Multiplying by 0.9 keeps 90% of the amount, which is the same as removing 10%.',
        ['6000\n', '2500\n'],
        ['5000\n', '4999.99\n', '10000\n'],
        tags='conditions, money',
    )),
    dict(topic=TOPIC_IO, **E(
        'Split the Bill', 'easy',
        'Friends share a restaurant bill equally. Read the total bill and the number of friends, then print how much each friend pays, rounded to 2 decimal places.',
        'First line: total bill (number). Second line: number of friends (integer).',
        'Print each share with 2 decimal places.',
        ['Divide the bill by the number of friends.'],
        '''
bill = float(input())
friends = int(input())
# Equal share means simple division.
share = bill / friends
print(f"{share:.2f}")
''',
        'One division, formatted to two decimal places like money.',
        ['1000\n4\n', '999\n3\n'],
        ['500\n1\n', '1234.50\n5\n', '100\n7\n'],
        tags='arithmetic, money',
    )),
    dict(topic=TOPIC_IO, **E(
        'Circle Area', 'medium',
        'Read the radius of a circle and print its area using pi = 3.14159, rounded to 2 decimal places.',
        'One number: the radius.',
        'Print the area with 2 decimal places.',
        ['Area = pi * radius * radius.'],
        '''
radius = float(input())
pi = 3.14159
# Area of a circle is pi times radius squared.
area = pi * radius * radius
print(f"{area:.2f}")
''',
        'Use the given value of pi so every answer matches exactly.',
        ['1\n', '5\n'],
        ['0\n', '2.5\n', '10\n'],
        tags='arithmetic, geometry',
    )),
    dict(topic=TOPIC_IO, **E(
        'Simple Interest', 'medium',
        'Calculate simple interest: interest = principal * rate * years / 100. Read principal, yearly rate percent and years. Print the interest rounded to 2 decimal places.',
        'Three numbers, one per line: principal, rate, years.',
        'Print the interest with 2 decimal places.',
        ['Follow the formula in the statement exactly.'],
        '''
principal = float(input())
rate = float(input())
years = float(input())
# Simple interest formula from the statement.
interest = principal * rate * years / 100
print(f"{interest:.2f}")
''',
        'Each input has a named variable, which keeps the formula readable.',
        ['10000\n5\n2\n', '5000\n10\n1\n'],
        ['100000\n7.5\n3\n', '0\n5\n5\n', '2500\n4\n2.5\n'],
        tags='arithmetic, money',
    )),
    dict(topic=TOPIC_IO, **E(
        'Last Digit and First Digit', 'medium',
        'Read a positive integer with at least two digits. Print its first digit and last digit separated by a space.',
        'One integer.',
        'Print "<first digit> <last digit>".',
        ['The last digit is number % 10.', 'Keep dividing by 10 to reach the first digit, or use string indexing.'],
        '''
number = int(input())
# The remainder after dividing by 10 is the last digit.
last = number % 10
# Keep removing the last digit until one digit remains.
first = number
while first >= 10:
    first = first // 10
print(first, last)
''',
        '% 10 peels off the last digit; repeated // 10 shrinks the number to its first digit.',
        ['4729\n', '81\n'],
        ['100\n', '99999\n', '305\n'],
        tags='arithmetic, loops',
    )),

    # --- Conditions ----------------------------------------------------
    dict(topic=TOPIC_CONDITIONS, **E(
        'Even or Odd', 'easy',
        'Read an integer and print "Even" if it is even, otherwise print "Odd".',
        'One integer.',
        'Print Even or Odd.',
        ['A number is even when number % 2 == 0.'],
        '''
number = int(input())
# Even numbers leave remainder 0 when divided by 2.
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
''',
        'The modulo operator % gives the remainder, which decides even versus odd.',
        ['4\n', '7\n'],
        ['0\n', '-3\n', '1000000\n'],
        tags='conditions, modulo',
    )),
    dict(topic=TOPIC_CONDITIONS, **E(
        'Largest of Three', 'easy',
        'Read three integers and print the largest one.',
        'Three integers, one per line.',
        'Print the largest integer.',
        ['Compare step by step, or use max().'],
        '''
a = int(input())
b = int(input())
c = int(input())
# max() returns the biggest of the values given to it.
print(max(a, b, c))
''',
        'max() compares all three values and returns the largest.',
        ['5\n9\n2\n', '10\n10\n3\n'],
        ['-1\n-5\n-2\n', '7\n7\n7\n', '0\n-1\n1\n'],
        tags='conditions, max',
    )),
    dict(topic=TOPIC_CONDITIONS, **E(
        'Grade from Marks', 'medium',
        'Convert marks (0 to 100) to a grade: 90 or above is A, 80 or above is B, 70 or above is C, 60 or above is D, below 60 is F. Print the grade letter.',
        'One integer: marks.',
        'Print one letter: A, B, C, D or F.',
        ['Check from the highest grade downwards with elif.'],
        '''
marks = int(input())
# Check the highest band first; elif stops at the first match.
if marks >= 90:
    grade = "A"
elif marks >= 80:
    grade = "B"
elif marks >= 70:
    grade = "C"
elif marks >= 60:
    grade = "D"
else:
    grade = "F"
print(grade)
''',
        'Ordering the checks from high to low means each elif only needs one comparison.',
        ['95\n', '72\n'],
        ['60\n', '59\n', '80\n'],
        tags='conditions, elif',
    )),
    dict(topic=TOPIC_CONDITIONS, **E(
        'Leap Year Check', 'medium',
        'Read a year and print "Leap" if it is a leap year, otherwise print "Not Leap". A year is a leap year when it is divisible by 400, or divisible by 4 and not by 100.',
        'One integer: the year.',
        'Print Leap or Not Leap.',
        ['Combine the rules with and / or.', 'Check divisibility with %.'],
        '''
year = int(input())
# Leap rule: divisible by 400, or by 4 but not by 100.
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap")
else:
    print("Not Leap")
''',
        'The two parts of the rule are joined with or; parentheses keep the and-part together.',
        ['2024\n', '2023\n'],
        ['2000\n', '1900\n', '2100\n'],
        tags='conditions, modulo',
    )),
    dict(topic=TOPIC_CONDITIONS, **E(
        'Positive Negative or Zero', 'easy',
        'Read an integer and print "Positive", "Negative" or "Zero".',
        'One integer.',
        'Print Positive, Negative or Zero.',
        ['Three cases need if, elif and else.'],
        '''
number = int(input())
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    # The only remaining possibility is zero.
    print("Zero")
''',
        'if/elif/else covers all three cases exactly once.',
        ['15\n', '-8\n'],
        ['0\n', '1\n', '-1000\n'],
        tags='conditions',
    )),
    dict(topic=TOPIC_CONDITIONS, **E(
        'Ticket Price by Age', 'medium',
        'A cinema ticket costs Rs 500 for adults. Children below 12 pay half price. Senior citizens aged 60 or above pay Rs 300. Read an age and print the ticket price as an integer.',
        'One integer: age.',
        'Print the price as an integer.',
        ['Check the child and senior cases before the normal price.'],
        '''
age = int(input())
if age < 12:
    # Half of 500.
    price = 250
elif age >= 60:
    price = 300
else:
    price = 500
print(price)
''',
        'The special cases are checked first; everyone else falls into the else branch.',
        ['8\n', '30\n'],
        ['12\n', '60\n', '59\n'],
        tags='conditions, money',
    )),
    dict(topic=TOPIC_CONDITIONS, **E(
        'Triangle Type', 'medium',
        'Read three side lengths of a triangle. Print "Equilateral" if all sides are equal, "Isosceles" if exactly two sides are equal, otherwise print "Scalene".',
        'Three integers, one per line.',
        'Print Equilateral, Isosceles or Scalene.',
        ['Check all-equal first, then any pair equal.'],
        '''
a = int(input())
b = int(input())
c = int(input())
if a == b == c:
    # Chained comparison checks all three at once.
    print("Equilateral")
elif a == b or b == c or a == c:
    # At least one pair matches (but not all three).
    print("Isosceles")
else:
    print("Scalene")
''',
        'Checking equilateral first matters, because it also satisfies the isosceles condition.',
        ['5\n5\n5\n', '5\n5\n8\n'],
        ['3\n4\n5\n', '7\n7\n7\n', '2\n9\n9\n'],
        tags='conditions',
    )),
    dict(topic=TOPIC_CONDITIONS, **E(
        'Divisible by 3 and 5', 'easy',
        'Read an integer. Print "Both" if it is divisible by both 3 and 5, "Only 3" or "Only 5" if divisible by just one of them, otherwise print "None".',
        'One integer.',
        'Print Both, Only 3, Only 5 or None.',
        ['Store the two divisibility checks in variables first.'],
        '''
number = int(input())
# Check both divisibility rules once and reuse the answers.
by_three = number % 3 == 0
by_five = number % 5 == 0
if by_three and by_five:
    print("Both")
elif by_three:
    print("Only 3")
elif by_five:
    print("Only 5")
else:
    print("None")
''',
        'Naming the two boolean checks makes the four cases easy to read.',
        ['15\n', '9\n'],
        ['10\n', '7\n', '30\n'],
        tags='conditions, modulo',
    )),
    dict(topic=TOPIC_CONDITIONS, **E(
        'Password Strength', 'medium',
        'Read a password. Print "Strong" if it has at least 8 characters and contains at least one digit, "Medium" if it has at least 8 characters but no digit, otherwise print "Weak".',
        'One line: the password.',
        'Print Strong, Medium or Weak.',
        ['len() gives the length.', 'Check each character with isdigit().'],
        '''
password = input()
# Scan the password once to see if any character is a digit.
has_digit = False
for ch in password:
    if ch.isdigit():
        has_digit = True
if len(password) >= 8 and has_digit:
    print("Strong")
elif len(password) >= 8:
    print("Medium")
else:
    print("Weak")
''',
        'A flag variable remembers whether a digit was seen during the scan.',
        ['hello123\n', 'abcdefgh\n'],
        ['abc1\n', 'passw0rd\n', 'short\n'],
        tags='conditions, strings',
    )),
    dict(topic=TOPIC_CONDITIONS, **E(
        'Electricity Bill Slab', 'hard',
        'Electricity is charged in slabs: first 100 units at Rs 5 per unit, next 100 units at Rs 8 per unit, every unit above 200 at Rs 12. Read the units used and print the total bill as an integer.',
        'One integer: units used.',
        'Print the total bill as an integer.',
        ['Charge each slab separately.', 'Use min() to cap how many units fall in a slab.'],
        '''
units = int(input())
bill = 0
# First slab: up to 100 units at Rs 5.
first = min(units, 100)
bill += first * 5
units -= first
# Second slab: the next 100 units at Rs 8.
second = min(units, 100)
bill += second * 8
units -= second
# Everything left is charged at Rs 12.
bill += units * 12
print(bill)
''',
        'Each slab takes min(remaining, slab size) units, so the same pattern repeats cleanly.',
        ['50\n', '150\n'],
        ['200\n', '250\n', '0\n'],
        tags='conditions, money, slabs',
    )),
]
