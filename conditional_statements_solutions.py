# A. Python IF (Single Condition)
# Question 1. Write a Python program to check if a number is positive.
num = float(input("Enter Number: "))
if num > 0:
    print("Number is Postive")
else:
    print("Number is Negative or Zero")

# Question 2. Print "Eligible to vote" if age is 18 or above.
age = int(input("Enter age: "))
if age >= 18:
    print("Eligible to vote")
else:
    print("Not Eligible")

# Question 3. Check if a number is divisible by 7.
num = int(input("Enter a number: "))

if num % 7 == 0:
    print("Number is divisible by 7")
else:
    print("Number is not divisible by 7")

# Question 4. Print "Pass" if marks are greater than 40.
marks = int(input("Enter marks: "))

if marks > 40:
    print("Pass")
else:
    print("Fail")
# Question 5. Check if a number is greater than 100.
num = float(input("Enter a number: "))

if num > 100:
    print("Number is greater than 100")
else:
    print("Number is not greater than 100")

# Question 6. Display a message if temperature exceeds 45°C.
temp = float(input("Enter temperature in °C: "))

if temp > 45:
    print("Warning! Temperature exceeds 45°C")
else:
    print("Temperature is normal")

# Question 7. Check if a string length is more than 8 characters.
text = input("Enter a string: ")

if len(text) > 8:
    print("String length is more than 8 characters")
else:
    print("String length is 8 or less")

# Question 8. Print "Logged In" if password matches "admin123".
password = input("Enter password: ")

if password == "admin123":
    print("Logged In")
else:
    print("Incorrect Password")

# Question 9. Check if a number is a multiple of 10.
num = int(input("Enter a number: "))

if num % 10 == 0:
    print("Number is a multiple of 10")
else:
    print("Number is not a multiple of 10")

# Question 10. Print a warning if balance is below minimum limit.
balance = float(input("Enter account balance: "))
min_balance = 500  # Example minimum balance

if balance < min_balance:
    print("Warning! Balance is below minimum limit")
else:
    print("Balance is sufficient")

# Question 11. Check whether a number is even or odd.
num = int(input("Enter a number: "))

if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# Question 12. Find the largest of two numbers.
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

if a > b:
    print("Largest is", a)
else:
    print("Largest is", b)

# Question 13. Check whether a person is eligible for driving license.
age = int(input("Enter age: "))

if age >= 18:
    print("Eligible for driving license")
else:
    print("Not eligible for driving license")

# Question 14. Print "Pass" or "Fail" based on marks.
marks = float(input("Enter marks: "))

if marks >= 40:
    print("Pass")
else:
    print("Fail")
# Question 15. Check whether a number is positive or negative.
num = float(input("Enter a number: "))

if num >= 0:
    print("Positive")
else:
    print("Negative")

# Question 16. Check whether a character is a vowel or consonant.
char = input("Enter a character: ")

if char in "aeiouAEIOU":
    print("Vowel")
else:
    print("Consonant")

# Question 17. Check if a year is leap or not.
year = int(input("Enter a year: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap Year")
else:
    print("Not a Leap Year")

# Question 18. Print "Valid Password" or "Invalid Password".
password = input("Enter password: ")

if len(password) >= 8:
    print("Valid Password")
else:
    print("Invalid Password")

# Question 19. Determine whether salary is taxable or not.
salary = float(input("Enter salary: "))

if salary > 250000:
    print("Taxable")
else:
    print("Not Taxable")
# Question 20. Check whether a number is greater than 50 or not.
num = float(input("Enter a number: "))

if num > 50:
    print("Greater than 50")
else:
    print("50 or less")