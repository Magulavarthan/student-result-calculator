# Student Result Calculator
# Community Project

def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F - Fail"

def calculate_result():
    print("===== Student Result Calculator =====")
    name = input("Enter Student Name: ")
    subjects = int(input("Enter Number of Subjects: "))
    
    total = 0
    for i in range(subjects):
        mark = float(input(f"Enter marks for Subject {i+1}: "))
        total += mark
    
    average = total / subjects
    grade = calculate_grade(average)
    
    print("\n====== RESULT ======")
    print(f"Student Name : {name}")
    print(f"Total Marks  : {total}")
    print(f"Average      : {average:.2f}")
    print(f"Grade        : {grade}")
    print("====================")

calculate_result()