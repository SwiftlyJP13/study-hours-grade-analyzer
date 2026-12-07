"""
Study Hours and Grades Application
 lets the user:
A. Determine hours to study based on desired grade
B. Determine grade based on study hours
C. Display averages and totals
"""

#CONSTANTS 

MAX_CREDITS = 21   # maximum credits allowed in one semester

STUDY_HOURS_FILE = "StudyHours.txt"
GRADES_FILE = "Grades.txt"
HOW_MANY_HOURS_FILE = "HowManyHours.txt"


#FUNCTIONS

def welcome_screen():
    """
    Displays a welcome screen with program information.
    No arguments.
    """
    print("===============================================")
    print("        Study Hours and Grades Program")
    print("===============================================")
    print("This program helps students calculate:")
    print("- How many hours they should study per week")
    print("- What grade they might earn based on study hours")
    print("- Averages and totals for all students")
    print()
    print("Developer: Your Name Here")   # <-- change this
    print("===============================================")
    print()


def show_menu_get_choice():
    """
    Displays the main menu and gets a valid choice from the user.
    Returns: a single character 'A', 'B', 'C', or 'D'
    """
    print("Main Menu")
    print("A. Determine Hours to Study")
    print("B. Determine Grade")
    print("C. Display Averages and Totals")
    print("D. Quit")
    print()

    user_choice = input("Please enter your choice (A, B, C, or D): ").strip().upper()

    while user_choice not in ["A", "B", "C", "D"]:
        print("Invalid choice. Please enter A, B, C, or D.")
        user_choice = input("Enter your choice: ").strip().upper()

    return user_choice


def validate_credits(raw_credits):
    """
    makes sure of the number of credits read from the file.
    If invalid, asks the user to enter a correct value.

    Arguments:
        raw_credits: the string for credits that was read from the file

    Returns:
        valid_credits: an integer between 1 and MAX_Credits 
    """
    # convert the string to an int
    try:
        credit_value = int(raw_credits)
    except ValueError:
        credit_value = -1

    # If invalid propt user to fix 
    while credit_value < 1 or credit_value > MAX_CREDITS:
        print()
        print("Invalid number of credits found in file:", raw_credits)
        print("Credits must be a whole number between 1 and", MAX_CREDITS, "for one semester.")
        user_input = input("Please enter the correct number of credits: ")

        try:
            credit_value = int(user_input)
        except ValueError:
            credit_value = -1

    return credit_value


def validate_grade(raw_grade):
    """
    Validates the grade read from the file.
    If invalid, asks the user to enter a correct grade.

    Arguments:
        raw_grade: the string grade that was read from the file

    Returns:
        valid_grade: 'A', 'B', 'C', 'D', or 'F'
    """
    grade = raw_grade.strip().upper()

    while grade not in ["A", "B", "C", "D", "F"]:
        print()
        print("Invalid grade found in file:", raw_grade)
        grade = input("Please enter the correct grade (A, B, C, D, or F): ").strip().upper()

    return grade


def validate_hours(raw_hours):
    """
    Validates the total study hours read from the file.
    If invalid, asks the user to enter a correct value.

    Arguments:
        raw_hours: the string hours that was read from the file

    Returns:
        valid_hours: a float greater than or equal to 0.0
    """
    try:
        hours_value = float(raw_hours)
    except ValueError:
        hours_value = -1.0

    while hours_value < 0.0:
        print()
        print("Invalid total weekly study hours found in file:", raw_hours)
        print("Study hours must be a number greater than or equal to 0.")
        user_input = input("Please enter the correct total weekly study hours (example: 15.5): ")

        try:
            hours_value = float(user_input)
        except ValueError:
            hours_value = -1.0

    return hours_value


def calculate_hours_per_grade(credits, desired_grade):
    """
    Calculates total weekly study hours based on desired grade.

    Arguments:
        credits: integer number of credits the student is taking
        desired_grade: letter grade 'A', 'B', 'C', 'D', or 'F'

    Returns:
        total_hours: float total weekly study hours
    """
    desired_grade = desired_grade.upper()

    if desired_grade == "A":
        hours_per_class = 15
    elif desired_grade == "B":
        hours_per_class = 12
    elif desired_grade == "C":
        hours_per_class = 9
    elif desired_grade == "D":
        hours_per_class = 6
    else:   # F
        hours_per_class = 0

    total_hours = credits * hours_per_class
    return float(total_hours)


def calculate_grade_from_hours(credits, total_hours):
    """
    Determines the grade based on total weekly study hours.

    Arguments:
        credits: integer number of credits
        total_hours: float total weekly study hours

    Returns:
        grade: 'A', 'B', 'C', 'D', or 'F'
    """
    if credits <= 0:
        return "F"

    hours_per_class = total_hours / credits

    if hours_per_class >= 15:
        grade = "A"
    elif hours_per_class >= 12:
        grade = "B"
    elif hours_per_class >= 9:
        grade = "C"
    elif hours_per_class >= 6:
        grade = "D"
    else:
        grade = "F"

    return grade


def read_how_many_hours_records():
    """
    Reads all existing records from HowManyHours.txt.

    No arguments.

    Returns:
        records_list: a list of [name, credits, hours, grade]
    """
    records_list = []

    try:
        hours_file = open(HOW_MANY_HOURS_FILE, "r")
    except FileNotFoundError:
        # No file yet, so return an empty list
        return records_list

    while True:
        name_line = hours_file.readline()
        if name_line == "":
            break  # end of file

        credits_line = hours_file.readline()
        hours_line = hours_file.readline()
        grade_line = hours_file.readline()

        if credits_line == "" or hours_line == "" or grade_line == "":
            break  # incomplete record

        name = name_line.strip()
        try:
            credits = int(credits_line.strip())
        except ValueError:
            credits = 0

        try:
            hours = float(hours_line.strip())
        except ValueError:
            hours = 0.0

        grade = grade_line.strip().upper()

        records_list.append([name, credits, hours, grade])

    hours_file.close()
    return records_list


def write_how_many_hours_records(records_list):
    """
    Writes all records back to HowManyHours.txt.

    Arguments:
        records_list: list of [name, credits, hours, grade]
    """
    hours_file = open(HOW_MANY_HOURS_FILE, "w")

    for record in records_list:
        hours_file.write(record[0] + "\n")          # name
        hours_file.write(str(record[1]) + "\n")     # credits
        hours_file.write(str(record[2]) + "\n")     # hours
        hours_file.write(record[3] + "\n")          # grade

    hours_file.close()


def add_record_sorted(name, credits, hours, grade):
    """
    Adds a single record to HowManyHours.txt and keeps it
    in alphabetical order by first name.

    Arguments:
        name: full name of student (string)
        credits: integer
        hours: float
        grade: letter grade
    """
    # Format name and grade nicely
    formatted_name = name.strip().title()
    formatted_grade = grade.upper()

    # Read existing records
    records = read_how_many_hours_records()

    # Add new record
    new_record = [formatted_name, credits, hours, formatted_grade]
    records.append(new_record)

    # Sort records by first name
    # First name is the first word in the full name
    def first_name_key(record):
        full_name = record[0]
        parts = full_name.split()
        if len(parts) > 0:
            return parts[0].lower()
        else:
            return full_name.lower()

    records.sort(key=first_name_key)

    # Write them back to the file
    write_how_many_hours_records(records)


# MENU OPTION A 

def option_determine_hours_to_study():
    """
    Menu Option A.
    Reads StudyHours.txt, validates data, calculates total study hours,
    displays info, and adds records to HowManyHours.txt in order.
    """
    print()
    print("Option A: Determine Hours to Study")
    print("----------------------------------")

    try:
        study_file = open(STUDY_HOURS_FILE, "r")
    except FileNotFoundError:
        print("Error: Could not find", STUDY_HOURS_FILE)
        print("Make sure the file is in the same folder as this program.")
        print()
        return

    while True:
        student_name_line = study_file.readline()
        if student_name_line == "":
            break  # end of file

        credits_line = study_file.readline()
        grade_line = study_file.readline()

        if credits_line == "" or grade_line == "":
            break  # incomplete record

        student_name = student_name_line.strip()
        raw_credits = credits_line.strip()
        raw_grade = grade_line.strip()

        # Validate data
        credits = validate_credits(raw_credits)
        desired_grade = validate_grade(raw_grade)

        # Calculate total hours
        total_study_hours = calculate_hours_per_grade(credits, desired_grade)

        # Display to the user
        print()
        print("Student Name:            ", student_name.title())
        print("Number of Credits:       ", credits)
        print("Desired Grade per Class: ", desired_grade)
        print("Total Weekly Study Hours:", total_study_hours)
        print("----------------------------------")

        # Add to HowManyHours.txt
        add_record_sorted(student_name, credits, total_study_hours, desired_grade)

    study_file.close()
    print("Finished reading data from", STUDY_HOURS_FILE)
    print()


#MENU OPTION B 

def option_determine_grade():
    """
    Menu Option B.
    Reads Grades.txt, validates data, calculates grade,
    displays info, and adds records to HowManyHours.txt in order.
    """
    print()
    print("Option B: Determine Grade")
    print("-------------------------")

    try:
        grades_file = open(GRADES_FILE, "r")
    except FileNotFoundError:
        print("Error: Could not find", GRADES_FILE)
        print("Make sure the file is in the same folder as this program.")
        print()
        return

    while True:
        student_name_line = grades_file.readline()
        if student_name_line == "":
            break  # end of file

        credits_line = grades_file.readline()
        hours_line = grades_file.readline()

        if credits_line == "" or hours_line == "":
            break  # incomplete record

        student_name = student_name_line.strip()
        raw_credits = credits_line.strip()
        raw_hours = hours_line.strip()

        # Validate credits and hours
        credits = validate_credits(raw_credits)
        total_study_hours = validate_hours(raw_hours)

        # Determine grade
        grade = calculate_grade_from_hours(credits, total_study_hours)

        # Display to the user
        print()
        print("Student Name:            ", student_name.title())
        print("Number of Credits:       ", credits)
        print("Total Weekly Study Hours:", total_study_hours)
        print("Calculated Grade:        ", grade)
        print("-------------------------")

        # Add to HowManyHours.txt
        add_record_sorted(student_name, credits, total_study_hours, grade)

    grades_file.close()
    print("Finished reading data from", GRADES_FILE)
    print()


#MENU OPTION C

def option_display_averages_and_totals():
    """
    Menu Option C.
    Reads HowManyHours.txt and displays:
    - total number of students
    - average credits taken
    - average study hours
    """
    print()
    print("Option C: Display Averages and Totals")
    print("-------------------------------------")

    records = read_how_many_hours_records()

    if len(records) == 0:
        print("There are no records in", HOW_MANY_HOURS_FILE)
        print("Use options A or B first to add students.")
        print()
        return

    total_students = len(records)
    total_credits = 0
    total_hours = 0.0

    for record in records:
        total_credits += record[1]
        total_hours += record[2]

    average_credits = total_credits / total_students
    average_hours = total_hours / total_students

    print("Total Students:", total_students)
    print("Average Credits: {:.2f}".format(average_credits))
    print("Average Study Hours: {:.2f}".format(average_hours))
    print()


# MAIN FUNCTION

def main():
    """
    Main function.
    Controls the menu loop and calls the correct option.
    """
    welcome_screen()

    user_choice = ""
    while user_choice != "D":
        user_choice = show_menu_get_choice()

        if user_choice == "A":
            option_determine_hours_to_study()
        elif user_choice == "B":
            option_determine_grade()
        elif user_choice == "C":
            option_display_averages_and_totals()
        elif user_choice == "D":
            print()
            print("Thank you for using the Study Hours and Grades Program.")
            print("Goodbye!")
            print()


#START

if __name__ == "__main__":
    main()
