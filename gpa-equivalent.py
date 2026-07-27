grade = float(input("Enter your grade: "))

if grade >= 90:
    print("You got an A!")
    print("Your GPA equivalent is: 4.0")
elif grade >= 80:
    print("You got a B!")
    print("Your GPA equivalent is: 3.0")
elif grade >= 70:
    print("You got a C!")
    print("Your GPA equivalent is: 2.0")
elif grade >= 60:
    print("You got a D!")
    print("Your GPA equivalent is: 1.0")
else:
    print("You got an F!")
    print("Your GPA equivalent is: 0.0")