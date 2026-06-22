"""Erick Ginn
CIS 261
VIBE Coding - Student Grade Calculator"""

import os


class Student:
    """Class to represent a student with test scores and calculated grades."""
    
    def __init__(self, name, student_id, test1, test2, test3):
        """Initialize student with name, ID, and three test scores."""
        self.name = name
        self.id = student_id
        self.test1 = test1
        self.test2 = test2
        self.test3 = test3
        self.average = self.calculate_average()
        self.grade = self.calculate_grade()
    
    def calculate_average(self):
        """Calculate the average of the three test scores."""
        return (self.test1 + self.test2 + self.test3) / 3
    
    def calculate_grade(self):
        """Calculate the letter grade based on the average."""
        if self.average >= 90:
            return 'A'
        elif self.average >= 80:
            return 'B'
        elif self.average >= 70:
            return 'C'
        elif self.average >= 60:
            return 'D'
        else:
            return 'F'
    
    def to_file_format(self):
        """Return student data in pipe-delimited format for file storage."""
        return f"{self.name}|{self.id}|{self.test1:.2f}|{self.test2:.2f}|{self.test3:.2f}|{self.average:.2f}|{self.grade}"
    
    @staticmethod
    def from_file_format(line):
        """Create a Student object from a pipe-delimited line."""
        parts = line.strip().split('|')
        if len(parts) != 7:
            return None
        try:
            name = parts[0]
            student_id = parts[1]
            test1 = float(parts[2])
            test2 = float(parts[3])
            test3 = float(parts[4])
            return Student(name, student_id, test1, test2, test3)
        except (ValueError, IndexError):
            return None


# Global list to store students
students = []
FILE_NAME = "student_grades.txt"


def load_students_from_file():
    """Load student records from the file when program starts."""
    global students
    if not os.path.exists(FILE_NAME):
        print(f"No existing {FILE_NAME} found. Starting with empty student list.\n")
        return
    
    try:
        with open(FILE_NAME, 'r') as file:
            for line in file:
                student = Student.from_file_format(line)
                if student:
                    students.append(student)
        print(f"Successfully loaded {len(students)} student(s) from {FILE_NAME}.\n")
    except IOError as e:
        print(f"Error reading {FILE_NAME}: {e}\n")


def save_students_to_file():
    """Save all student records to a file."""
    try:
        with open(FILE_NAME, 'w') as file:
            for student in students:
                file.write(student.to_file_format() + '\n')
        print(f"\nSuccessfully saved {len(students)} student(s) to {FILE_NAME}.\n")
    except IOError as e:
        print(f"Error writing to {FILE_NAME}: {e}\n")


def add_student():
    """Add a new student record by prompting for name, ID, and three test scores."""
    print("\n" + "=" * 50)
    print("ADD NEW STUDENT")
    print("=" * 50)
    
    try:
        name = input("Enter student name: ").strip()
        if not name:
            print("Error: Student name cannot be empty.")
            return
        
        student_id = input("Enter student ID: ").strip()
        if not student_id:
            print("Error: Student ID cannot be empty.")
            return
        
        # Check if student ID already exists
        for student in students:
            if student.id == student_id:
                print(f"Error: Student ID {student_id} already exists.")
                return
        
        test1 = float(input("Enter Test 1 score (0-100): "))
        if not (0 <= test1 <= 100):
            print("Error: Test scores must be between 0 and 100.")
            return
        
        test2 = float(input("Enter Test 2 score (0-100): "))
        if not (0 <= test2 <= 100):
            print("Error: Test scores must be between 0 and 100.")
            return
        
        test3 = float(input("Enter Test 3 score (0-100): "))
        if not (0 <= test3 <= 100):
            print("Error: Test scores must be between 0 and 100.")
            return
        
        new_student = Student(name, student_id, test1, test2, test3)
        students.append(new_student)
        
        print(f"\nStudent '{name}' added successfully!")
        print(f"Average: {new_student.average:.2f}, Grade: {new_student.grade}")
        
    except ValueError:
        print("Error: Invalid input. Please enter numeric values for test scores.")


def display_all_students():
    """Display all students with their information in a formatted table."""
    if not students:
        print("\nNo students in the database.\n")
        return
    
    print("\n" + "=" * 100)
    print("ALL STUDENTS")
    print("=" * 100)
    print(f"{'Name':<20} {'ID':<12} {'Test 1':<10} {'Test 2':<10} {'Test 3':<10} {'Average':<10} {'Grade':<8}")
    print("-" * 100)
    
    for student in students:
        print(f"{student.name:<20} {student.id:<12} {student.test1:<10.2f} {student.test2:<10.2f} "
              f"{student.test3:<10.2f} {student.average:<10.2f} {student.grade:<8}")
    
    print("=" * 100 + "\n")


def calculate_class_statistics():
    """Calculate and display class statistics (highest, lowest, and class average)."""
    if not students:
        print("\nNo students in the database.\n")
        return
    
    print("\n" + "=" * 50)
    print("CLASS STATISTICS")
    print("=" * 50)
    
    averages = [student.average for student in students]
    highest_student = max(students, key=lambda s: s.average)
    lowest_student = min(students, key=lambda s: s.average)
    class_average = sum(averages) / len(averages)
    
    print(f"Total Students: {len(students)}")
    print(f"\nHighest Average: {highest_student.average:.2f} ({highest_student.name})")
    print(f"Lowest Average: {lowest_student.average:.2f} ({lowest_student.name})")
    print(f"Class Average: {class_average:.2f}")
    
    # Grade distribution
    grade_counts = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
    for student in students:
        grade_counts[student.grade] += 1
    
    print("\nGrade Distribution:")
    for grade in ['A', 'B', 'C', 'D', 'F']:
        print(f"  {grade}: {grade_counts[grade]}")
    
    print("=" * 50 + "\n")


def search_student_by_name():
    """Search for a student by name (case-insensitive)."""
    if not students:
        print("\nNo students in the database.\n")
        return
    
    print("\n" + "=" * 50)
    print("SEARCH STUDENT")
    print("=" * 50)
    search_name = input("Enter student name to search (case-insensitive): ").strip().lower()
    
    found_students = [s for s in students if s.name.lower() == search_name]
    
    if not found_students:
        print(f"\nNo student found with name '{search_name}'.\n")
        return
    
    print(f"\nSearch Results for '{search_name}':")
    print("-" * 80)
    print(f"{'Name':<20} {'ID':<12} {'Test 1':<10} {'Test 2':<10} {'Test 3':<10} {'Average':<10} {'Grade':<8}")
    print("-" * 80)
    
    for student in found_students:
        print(f"{student.name:<20} {student.id:<12} {student.test1:<10.2f} {student.test2:<10.2f} "
              f"{student.test3:<10.2f} {student.average:<10.2f} {student.grade:<8}")
    
    print()


def display_menu():
    """Display the main menu and handle user input."""
    while True:
        print("\n" + "=" * 50)
        print("STUDENT GRADE CALCULATOR")
        print("=" * 50)
        print("1. Add new student")
        print("2. Display all students")
        print("3. Calculate class statistics")
        print("4. Search student by name")
        print("5. Save and exit (or press ESC)")
        print("=" * 50)
        
        choice = input("Enter your choice (1-5) or press ESC to exit: ").strip()
        
        # Check for ESC (some terminals represent ESC as empty or special char)
        if choice.lower() in ['esc', '']:
            if choice == '':
                confirm = input("Exit without saving? (y/n): ").strip().lower()
                if confirm == 'y':
                    print("Exiting program...")
                    break
                else:
                    continue
            else:
                save_students_to_file()
                print("Exiting program...")
                break
        
        if choice == '1':
            add_student()
        elif choice == '2':
            display_all_students()
        elif choice == '3':
            calculate_class_statistics()
        elif choice == '4':
            search_student_by_name()
        elif choice == '5':
            save_students_to_file()
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please enter 1-5.")


def main():
    """Main function to run the program."""
    print("=" * 50)
    print("WELCOME TO STUDENT GRADE CALCULATOR")
    print("=" * 50)
    
    # Load existing students from file
    load_students_from_file()
    
    # Display menu
    display_menu()


if __name__ == "__main__":
    main()

