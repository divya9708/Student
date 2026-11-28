
# Student Performance Trend Analysis

# Function to calculate average marks
def calculate_average(marks):
    total = 0

    for mark in marks:
        total = total + mark

    return total / len(marks)


# Function to classify student performance
def classify_student(average):
    if average >= 85:
        return "Excellent"
    elif average >= 70:
        return "Good"
    elif average >= 50:
        return "Average"
    else:
        return "Needs Improvement"


# Main program
print("STUDENT PERFORMANCE TREND ANALYSIS")

students = []

number_of_students = int(input("Enter number of students: "))
number_of_subjects = int(input("Enter number of subjects: "))
number_of_exams = int(input("Enter number of examinations: "))

subjects = []

for i in range(number_of_subjects):
    subject = input("Enter subject " + str(i + 1) + ": ")
    subjects.append(subject)


# Collect student examination marks
for i in range(number_of_students):

    print("\nEnter details for Student", i + 1)

    name = input("Enter student name: ")
    roll_no = input("Enter roll number: ")

    exam_marks = []

    for j in range(number_of_exams):

        print("\nExamination", j + 1)
        marks = []

        for k in range(number_of_subjects):
            mark = float(
                input("Enter marks in " + subjects[k] + ": ")
            )
            marks.append(mark)

        exam_marks.append(marks)

    student = {
        "name": name,
        "roll_no": roll_no,
        "exam_marks": exam_marks
    }

    students.append(student)


# Analyse student performance
print("\n========== PERFORMANCE REPORT ==========")

for student in students:

    print("\nStudent Name:", student["name"])
    print("Roll Number:", student["roll_no"])

    exam_averages = []

    for marks in student["exam_marks"]:
        average = calculate_average(marks)
        exam_averages.append(average)

    print("\nExamination-wise Average Marks:")

    for i in range(number_of_exams):
        print(
            "Examination", i + 1, ":",
            round(exam_averages[i], 2)
        )

    # Calculate improvement or decline
    print("\nPerformance Trend:")

    for i in range(1, number_of_exams):

        difference = exam_averages[i] - exam_averages[i - 1]

        if difference > 0:
            print("Exam", i, "to Exam", i + 1,
                  ": Improved by", round(difference, 2))

        elif difference < 0:
            print("Exam", i, "to Exam", i + 1,
                  ": Declined by", round(abs(difference), 2))

        else:
            print("Exam", i, "to Exam", i + 1,
                  ": No Change")

    # Identify consistently weak subjects
    print("\nConsistently Weak Subjects:")

    weak_found = False

    for j in range(number_of_subjects):

        weak_count = 0

        for i in range(number_of_exams):

            if student["exam_marks"][i][j] < 40:
                weak_count = weak_count + 1

        if weak_count == number_of_exams:
            print(subjects[j])
            weak_found = True

    if weak_found == False:
        print("No consistently weak subjects")

    # Calculate overall average
    total_average = calculate_average(exam_averages)

    print("\nOverall Average:", round(total_average, 2))

    # Classify student
    category = classify_student(total_average)

    print("Performance Classification:", category)

print("\nAnalysis Completed Successfully.")
