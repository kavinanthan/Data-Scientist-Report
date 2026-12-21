# Day03
def check_number(number):
    if number > 0:
        return "Positive"
    elif number < 0:
        return "Negative"
    else:
        return "Zero"

def even_or_odd(number):
    return "Even" if number % 2 == 0 else "Odd"

def largest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

def is_leap_year(year):
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False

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

def can_vote(age):
    return "Eligible to vote" if age >= 18 else "Not eligible to vote"

def vowel_or_consonant(char):
    if char.lower() in "aeiou":
        return "Vowel"
    elif char.isalpha():
        return "Consonant"
    else:
        return "Not a letter"

def electricity_bill(units):
    if units <= 100:
        return units * 2
    elif units <= 200:
        return 100 * 2 + (units - 100) * 3
    else:
        return 100 * 2 + 100 * 3 + (units - 200) * 5

def is_valid_triangle(a, b, c):
    return a + b > c and b + c > a and a + c > b

def triangle_type(a, b, c):
    if not is_valid_triangle(a, b, c):
        return "Invalid triangle"
    elif a == b == c:
        return "Equilateral"
    elif a == b or b == c or a == c:
        return "Isosceles"
    else:
        return "Scalene"

def atm_withdraw(balance, amount):
    if amount <= 0:
        return "Invalid amount"
    elif amount % 100 != 0:
        return "Amount must be a multiple of 100"
    elif amount > balance:
        return "Insufficient balance"
    else:
        return f"Withdrawal successful. New balance: {balance - amount}"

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

def divisible_by_3_and_5(number):
    if number % 3 == 0 and number % 5 == 0:
        return "Divisible by both 3 and 5"
    elif number % 3 == 0:
        return "Divisible by 3 only"
    elif number % 5 == 0:
        return "Divisible by 5 only"
    else:
        return "Divisible by neither"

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

def login(username, password):
    if username == "kavin" and password == "python123":
        return "Login successful"
    elif username != "kavin":
        return "Wrong username"
    else:
        return "Wrong password"

def ticket_price(age):
    if age < 5:
        return 0
    elif age <= 12:
        return 100
    elif age <= 59:
        return 200
    else:
        return 120

def password_strength(password):
    has_digit = any(char.isdigit() for char in password)
    has_upper = any(char.isupper() for char in password)
    if len(password) >= 8 and has_digit and has_upper:
        return "Strong password"
    elif len(password) >= 8:
        return "Medium password"
    else:
        return "Weak password"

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

def loan_eligibility(age, salary, credit_score):
    if age < 21 or age > 60:
        return "Not eligible: age must be between 21 and 60"
    elif salary < 25000:
        return "Not eligible: salary is too low"
    elif credit_score < 700:
        return "Not eligible: credit score is too low"
    else:
        return "Eligible for loan"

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
