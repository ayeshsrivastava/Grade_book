"""
GradeBook Analyzer
Author: [Your Name]
Date: November 11, 2025
Course: Programming for Problem Solving using Python
"""

import csv
import statistics

# Task 1: Welcome Message
print("Welcome to GradeBook Analyzer")
print("Analyze student grades\n")

# Task 2: Data Entry and CSV Import
marks = {}

while True:
    choice = input("1. Manual Entry\n2. CSV File\n3. Exit\nSelect: ")
    
    if choice == "1":
        # Manual Entry
        print("Enter student data. Press Enter twice to stop.\n")
        while True:
            name = input("Student name: ")
            if not name:
                break
            mark = int(input("Marks: "))
            marks[name] = mark
    
    elif choice == "2":
        # CSV Import
        file = input("Enter CSV filename: ")
        try:
            # Add .csv extension if not present
            if not file.endswith('.csv'):
                file = file + '.csv'
            
            with open(file) as f:
                reader = csv.DictReader(f)
                for row in reader:
                    marks[row['name']] = int(row['marks'])
            print(f"Loaded {len(marks)} students\n")
        except FileNotFoundError:
            print("File not found. Try again.\n")
            continue
    
    elif choice == "3":
        print("Goodbye")
        break
    
    else:
        continue
    
    if not marks:
        continue
    
    # Task 3: Statistics
    print("\n--- Statistics ---")
    avg = statistics.mean(marks.values())
    med = statistics.median(marks.values())
    print(f"Average: {avg:.2f}")
    print(f"Median: {med:.2f}")
    
    # Max and Min
    max_student = max(marks, key=marks.get)
    min_student = min(marks, key=marks.get)
    print(f"Max: {marks[max_student]} ({max_student})")
    print(f"Min: {marks[min_student]} ({min_student})")
    
    # Task 4: Grade Assignment and Distribution
    print("\n--- Grades ---")
    grades = {}
    grade_count = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    
    for name, mark in marks.items():
        if mark >= 90:
            grade = "A"
        elif mark >= 80:
            grade = "B"
        elif mark >= 70:
            grade = "C"
        elif mark >= 60:
            grade = "D"
        else:
            grade = "F"
        grades[name] = grade
        grade_count[grade] += 1
    
    for grade in "ABCDF":
        print(f"{grade}: {grade_count[grade]}")
    
    # Task 5: Pass/Fail with List Comprehension
    print("\n--- Pass/Fail ---")
    passed = [name for name, mark in marks.items() if mark >= 40]
    failed = [name for name, mark in marks.items() if mark < 40]
    
    print(f"Passed ({len(passed)}): {passed}")
    print(f"Failed ({len(failed)}): {failed}")
    
    # Task 6: Results Table
    print("\n--- Results ---")
    print(f"{'Name':<15} {'Marks':<8} {'Grade':<8}")
    print("-" * 35)
    for name in sorted(marks.keys()):
        print(f"{name:<15} {marks[name]:<8} {grades[name]:<8}")
    
    marks = {}
    print()