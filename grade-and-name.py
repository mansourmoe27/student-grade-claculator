name = input("Enter your name: ")
grade = float(input("Enter your grade: "))          
if grade >= 90:
    print(f"{name}, you got an A!")
    print("Your GPA equivalent is: 4.0")
elif grade >= 80:
    print(f"{name}, you got a B!")
    print("Your GPA equivalent is: 3.0")
elif grade >= 70:
    print(f"{name}, you got a C!")
    print("Your GPA equivalent is: 2.0")
elif grade >= 60:
    print(f"{name}, you got a D!")
    print("Your GPA equivalent is: 1.0")
elif grade == 0:
    print(f"{name}, input grade is invalid, please enter a valid grade.")
else:
    print(f"{name}, you got an F!")
    print("Your GPA equivalent is: 0.0") 
           