# ============================================================
#        STUDENT RECORD MANAGEMENT SYSTEM
# =======================================================

# --- Constants ---
PASS_MARK = 50
GRADE_A = 70
GRADE_B = 60
GRADE_C = 50

# --- Global student records list ---
students = []


# ============================================================
# FUNCTION 1: Add a new student record
# ============================================================
def add_student():
    print("\n--- Add New Student ---")
    name = input("Enter student name: ").strip()
    student_id = input("Enter student ID: ").strip()

    # Validate ID is unique
    for s in students:
        if s["id"] == student_id:
            print(f"  [!] Student ID '{student_id}' already exists. Aborting.")
            return

    scores = []
    num_subjects = 0

    # Loop to collect subject scores
    while True:
        try:
            num_subjects = int(input("How many subjects? (1-10): "))
            if 1 <= num_subjects <= 10:
                break
            else:
                print("  Please enter a number between 1 and 10.")
        except ValueError:
            print("  Invalid input. Please enter a whole number.")

    for i in range(num_subjects):
        while True:
            try:
                score = float(input(f"  Enter score for Subject {i + 1} (0-100): "))
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("  Score must be between 0 and 100.")
            except ValueError:
                print("  Invalid input. Please enter a number.")

    # Build the student record dictionary
    record = {
        "name": name,
        "id": student_id,
        "scores": scores,
        "average": calculate_average(scores),
        "grade": calculate_grade(calculate_average(scores)),
        "status": "PASS" if calculate_average(scores) >= PASS_MARK else "FAIL"
    }

    students.append(record)
    print(f"\n  [✓] Student '{name}' added successfully!")


# ============================================================
# FUNCTION 2: Calculate average score
# ============================================================
def calculate_average(scores):
    if len(scores) == 0:
        return 0.0
    total = 0
    for score in scores:
        total += score
    return round(total / len(scores), 2)


# ============================================================
# FUNCTION 3: Calculate letter grade
# ============================================================
def calculate_grade(average):
    if average >= GRADE_A:
        return "A"
    elif average >= GRADE_B:
        return "B"
    elif average >= GRADE_C:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


# ============================================================
# FUNCTION 4: Display all student records
# ============================================================
def display_all_students():
    print("\n--- All Student Records ---")

    if len(students) == 0:
        print("  No records found.")
        return

    print(f"\n{'No.':<5} {'Name':<20} {'ID':<12} {'Avg Score':<12} {'Grade':<8} {'Status'}")
    print("-" * 65)

    count = 1
    for s in students:
        print(f"{count:<5} {s['name']:<20} {s['id']:<12} {s['average']:<12} {s['grade']:<8} {s['status']}")
        count += 1

    print("-" * 65)
    print(f"  Total students: {len(students)}")


# ============================================================
# FUNCTION 5: Search for a student by ID
# ============================================================
def search_student():
    print("\n--- Search Student ---")
    search_id = input("Enter student ID to search: ").strip()

    found = False
    for s in students:
        if s["id"] == search_id:
            found = True
            print(f"\n  Name     : {s['name']}")
            print(f"  ID       : {s['id']}")
            print(f"  Scores   : {s['scores']}")
            print(f"  Average  : {s['average']}")
            print(f"  Grade    : {s['grade']}")
            print(f"  Status   : {s['status']}")
            break

    if not found:
        print(f"  [!] No student found with ID '{search_id}'.")


# ============================================================
# FUNCTION 6: Delete a student record
# ============================================================
def delete_student():
    print("\n--- Delete Student Record ---")
    search_id = input("Enter student ID to delete: ").strip()

    for i in range(len(students)):
        if students[i]["id"] == search_id:
            removed = students.pop(i)
            print(f"  [✓] Record for '{removed['name']}' deleted successfully.")
            return

    print(f"  [!] No student found with ID '{search_id}'.")


# ============================================================
# FUNCTION 7: Display class summary / statistics
# ============================================================
def class_summary():
    print("\n--- Class Summary ---")

    if len(students) == 0:
        print("  No records to summarise.")
        return

    total_students = len(students)
    pass_count = 0
    fail_count = 0
    highest = students[0]["average"]
    lowest = students[0]["average"]
    top_student = students[0]["name"]
    all_averages = []

    for s in students:
        all_averages.append(s["average"])

        # Count pass/fail
        if s["status"] == "PASS":
            pass_count += 1
        else:
            fail_count += 1

        # Find highest
        if s["average"] > highest:
            highest = s["average"]
            top_student = s["name"]

        # Find lowest
        if s["average"] < lowest:
            lowest = s["average"]

    class_avg = calculate_average(all_averages)

    print(f"\n  Total Students  : {total_students}")
    print(f"  Passed          : {pass_count}")
    print(f"  Failed          : {fail_count}")
    print(f"  Class Average   : {class_avg}")
    print(f"  Highest Average : {highest}  ({top_student})")
    print(f"  Lowest Average  : {lowest}")

    # Grade distribution
    print("\n  Grade Distribution:")
    for grade in ["A", "B", "C", "D", "F"]:
        count = sum(1 for s in students if s["grade"] == grade)
        bar = "#" * count
        print(f"    Grade {grade}: {bar} ({count})")


# ============================================================
# MAIN MENU
# ============================================================
def main_menu():
    print("\n" + "=" * 50)
    print("    STUDENT RECORD MANAGEMENT SYSTEM")
    print("=" * 50)
    print("  1. Add Student Record")
    print("  2. View All Students")
    print("  3. Search Student by ID")
    print("  4. Delete Student Record")
    print("  5. Class Summary & Statistics")
    print("  6. Exit")
    print("=" * 50)
    return input("  Choose an option (1-6): ").strip()


# ============================================================
# MAIN PROGRAM ENTRY POINT
# ============================================================
def main():
    print("\nWelcome to the Student Record Management System")

    while True:
        choice = main_menu()

        if choice == "1":
            add_student()
        elif choice == "2":
            display_all_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            delete_student()
        elif choice == "5":
            class_summary()
        elif choice == "6":
            print("\n  Goodbye! Exiting system...\n")
            break
        else:
            print("  [!] Invalid option. Please choose between 1 and 6.")


# Run the program
if __name__ == "__main__":
    main()