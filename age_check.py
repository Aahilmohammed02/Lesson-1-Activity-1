student_enter = input("Are you 10 years or 20 years old? (Y/N):").strip().upper()
if student_enter == "Y":
    print("The student is allowed to enter the class")
else:
    age = float(input("Enter your age:"))
    if age >= 20:
        print("Allowed")
    else:
        print("Not allowed")