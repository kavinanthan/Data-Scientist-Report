"""
Day 03 - Python Coding Practice
Topic: Conditional Statements (if / elif / else)

20 practice problems with solutions.
Difficulty increases gradually: easy -> medium -> a little harder.
Run this file to see all outputs.
"""


# Problem 1: Check whether a number is positive, negative, or zero.
def check_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"


# Problem 2: Check whether a number is even or odd.
def even_or_odd(number):
    return "Even" if number % 2 == 0 else "Odd"


# Problem 3: Find the largest of three numbers without using max().
def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c


# Problem 4: Check whether a year is a leap year.
def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False


# Problem 5: Give a grade based on marks.
# 90+ A, 75+ B, 60+ C, 40+ D, below 40 Fail.
def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"
    else:
        return "Fail"


# Problem 6: Check voting eligibility (age 18 or above).
def can_vote(age):
    return "Eligible to vote" if age >= 18 else "Not eligible to vote"


# Problem 7: Check whether a character is a vowel or consonant.
def vowel_or_consonant(char):
    if char.lower() in "aeiou":
        return "Vowel"
    elif char.isalpha():
        return "Consonant"
    else:
        return "Not a letter"


# Problem 8: Calculate electricity bill.
# First 100 units: Rs.2/unit, next 100: Rs.3/unit, above 200: Rs.5/unit.
def electricity_bill(units):
    if units <= 100:
        return units * 2
    elif units <= 200:
        return 100 * 2 + (units - 100) * 3
    else:
        return 100 * 2 + 100 * 3 + (units - 200) * 5


# Problem 9: Check whether a triangle is valid from its three sides.
def is_valid_triangle(a, b, c):
    return a + b > c and b + c > a and a + c > b


# Problem 10: Classify a triangle as equilateral, isosceles, or scalene.
def triangle_type(a, b, c):
    if not is_valid_triangle(a, b, c):
        return "Invalid triangle"
    elif a == b == c:
        return "Equilateral"
    elif a == b or b == c or a == c:
        return "Isosceles"
    else:
        return "Scalene"


# Problem 11: Simple ATM withdrawal check.
# Withdrawal must be a multiple of 100 and not more than the balance.
def atm_withdraw(balance, amount):
    if amount <= 0:
        return "Invalid amount"
    elif amount % 100 != 0:
        return "Amount must be a multiple of 100"
    elif amount > balance:
        return "Insufficient balance"
    else:
        return f"Withdrawal successful. New balance: {balance - amount}"


# Problem 12: Discount based on purchase amount.
# 5000+ : 20% off, 2000+ : 10% off, 1000+ : 5% off, else no discount.
def final_price(amount):
    if amount >= 5000:
        discount = 20
    elif amount >= 2000:
        discount = 10
    elif amount >= 1000:
        discount = 5
    else:
        discount = 0
    return amount - (amount * discount / 100)


# Problem 13: Check whether a number is divisible by both 3 and 5,
# only 3, only 5, or neither.
def divisible_by_3_and_5(number):
    if number % 3 == 0 and number % 5 == 0:
        return "Divisible by both 3 and 5"
    elif number % 3 == 0:
        return "Divisible by 3 only"
    elif number % 5 == 0:
        return "Divisible by 5 only"
    else:
        return "Divisible by neither"


# Problem 14: BMI category from weight (kg) and height (metres).
def bmi_category(weight, height):
    bmi = weight / (height ** 2)
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"
    return round(bmi, 2), category


# Problem 15: Login check with username and password.
def login(username, password):
    if username == "kavin" and password == "python123":
        return "Login successful"
    elif username != "kavin":
        return "Wrong username"
    else:
        return "Wrong password"


# Problem 16: Ticket price based on age.
# Below 5: free, 5-12: Rs.100, 13-59: Rs.200, 60+: Rs.120.
def ticket_price(age):
    if age < 5:
        return 0
    elif age <= 12:
        return 100
    elif age <= 59:
        return 200
    else:
        return 120


# Problem 17: Check whether a password is strong.
# Strong = at least 8 characters, has a digit and an uppercase letter.
def password_strength(password):
    has_digit = any(char.isdigit() for char in password)
    has_upper = any(char.isupper() for char in password)
    if len(password) >= 8 and has_digit and has_upper:
        return "Strong password"
    elif len(password) >= 8:
        return "Medium password"
    else:
        return "Weak password"


# Problem 18: Season from month number (1-12), Indian seasons.
def season(month):
    if month in (12, 1, 2):
        return "Winter"
    elif month in (3, 4, 5):
        return "Summer"
    elif month in (6, 7, 8, 9):
        return "Monsoon"
    elif month in (10, 11):
        return "Post-monsoon"
    else:
        return "Invalid month"


# Problem 19: Loan eligibility.
# Eligible if age 21-60, monthly salary >= 25000, and credit score >= 700.
# Give a clear reason when not eligible.
def loan_eligibility(age, salary, credit_score):
    if age < 21 or age > 60:
        return "Not eligible: age must be between 21 and 60"
    elif salary < 25000:
        return "Not eligible: salary is too low"
    elif credit_score < 700:
        return "Not eligible: credit score is too low"
    else:
        return "Eligible for loan"


# Problem 20: Student result with subject-wise pass check.
# Pass only if every subject >= 35 and average >= 40.
# Distinction if average >= 75, First class if average >= 60.
def student_result(marks):
    average = sum(marks) / len(marks)
    if any(mark < 35 for mark in marks):
        return f"Fail (average {average:.1f}) - failed in a subject"
    elif average < 40:
        return f"Fail (average {average:.1f})"
    elif average >= 75:
        return f"Distinction (average {average:.1f})"
    elif average >= 60:
        return f"First class (average {average:.1f})"
    else:
        return f"Pass (average {average:.1f})"


if __name__ == "__main__":
    print("1.", check_number(-5))
    print("2.", even_or_odd(17))
    print("3.", largest_of_three(45, 89, 67))
    print("4.", is_leap_year(2028))
    print("5.", grade(82))
    print("6.", can_vote(20))
    print("7.", vowel_or_consonant("e"))
    print("8.", electricity_bill(250))
    print("9.", is_valid_triangle(3, 4, 5))
    print("10.", triangle_type(5, 5, 8))
    print("11.", atm_withdraw(5000, 1500))
    print("12.", final_price(2500))
    print("13.", divisible_by_3_and_5(45))
    print("14.", bmi_category(65, 1.70))
    print("15.", login("kavin", "python123"))
    print("16.", ticket_price(65))
    print("17.", password_strength("Kavin2026"))
    print("18.", season(7))
    print("19.", loan_eligibility(24, 30000, 750))
    print("20.", student_result([85, 90, 78, 88, 92]))
