# Student
# Student Performance Trend Analysis

## Python Activity Based Learning – Case Study 02

### Student Details

- **Name:** [Enter Your Name]
- **Roll Number:** [Enter Your Roll Number]
- **Branch:** [Enter Your Branch]
- **Section:** [Enter Your Section]
- **Subject:** Python Programming

---

## 1. Problem Statement

Educational institutions conduct multiple examinations to evaluate student performance. Comparing examination results manually is time-consuming and makes it difficult to identify improvement trends and consistently weak subjects.

The aim of this project is to develop a Python program that analyses student marks across multiple examinations, calculates average scores, identifies improvements and declines, detects consistently weak subjects, and classifies students according to their academic performance.

## 2. Objectives

1. To analyse student marks across multiple examinations.
2. To calculate examination-wise average marks.
3. To identify improvements and declines in performance.
4. To detect consistently weak subjects.
5. To calculate the overall average performance.
6. To classify students into different performance categories.
7. To generate a performance analysis report.

## 3. Assumptions

1. Each student writes the same number of examinations.
2. Each examination contains the same subjects.
3. Marks are entered out of 100.
4. A subject is considered consistently weak if marks are below 40 in every examination.
5. Student performance is classified using the overall average.

### Performance Classification

| Average Marks | Classification |
|---|---|
| 85–100 | Excellent |
| 70–84.99 | Good |
| 50–69.99 | Average |
| Below 50 | Needs Improvement |

## 4. Algorithm

1. Start the program.
2. Read the number of students.
3. Read the number of subjects and examinations.
4. Enter the subject names.
5. For each student:
   - Read the student's name and roll number.
   - Read subject-wise marks for every examination.
   - Store examination marks in a list.
6. Calculate the average marks for each examination.
7. Compare consecutive examination averages.
8. Display improvements, declines, or no change.
9. Check each subject for consistently low marks.
10. Calculate the overall average.
11. Classify the student's performance.
12. Display the complete performance report.
13. Stop the program.

## 5. Pseudocode

```text
START

READ number_of_students
READ number_of_subjects
READ number_of_exams

READ subject names

FOR each student:

    READ student name
    READ roll number

    FOR each examination:

        FOR each subject:
            READ marks

        STORE examination marks

    END FOR

    FOR each examination:
        CALCULATE average marks
        DISPLAY average

    END FOR

    FOR each consecutive examination:
        COMPARE average marks

        IF current average > previous average:
            DISPLAY improvement

        ELSE IF current average < previous average:
            DISPLAY decline

        ELSE:
            DISPLAY no change

    END FOR

    FOR each subject:

        CHECK marks in all examinations

        IF marks are below 40 in every examination:
            DISPLAY weak subject

    END FOR

    CALCULATE overall average

    IF average >= 85:
        CLASSIFY as Excellent

    ELSE IF average >= 70:
        CLASSIFY as Good

    ELSE IF average >= 50:
        CLASSIFY as Average

    ELSE:
        CLASSIFY as Needs Improvement

    DISPLAY performance report

END FOR

STOP
```

## 6. Flowchart

```text
              START
                |
                v
       Enter Student Details
                |
                v
        Enter Subject Names
                |
                v
      Enter Examination Marks
                |
                v
       Calculate Exam Average
                |
                v
       Compare Exam Averages
                |
                v
      Identify Improvement/
             Decline
                |
                v
      Identify Weak Subjects
                |
                v
       Calculate Overall Average
                |
                v
       Classify Student
                |
                v
       Display Performance Report
                |
                v
               STOP
```

## 7. Python Source Code

The complete Python program is available in:

`performance_analysis.py`

## 8. Test Cases

| Test | Overall Average | Subject Marks | Expected Classification |
|---|---:|---|---|
| 1 | 90 | All subjects above 85 | Excellent |
| 2 | 75 | All subjects above 40 | Good |
| 3 | 60 | One subject below 40 in every exam | Average |
| 4 | 45 | One subject below 40 in every exam | Needs Improvement |
| 5 | 85 | All subjects above 40 | Excellent |

### Additional Trend Test Cases

| Previous Average | Current Average | Expected Result |
|---:|---:|---|
| 60 | 75 | Improved by 15 |
| 80 | 70 | Declined by 10 |
| 75 | 75 | No Change |

## 9. Sample Output

```text
STUDENT PERFORMANCE TREND ANALYSIS

Enter number of students: 1
Enter number of subjects: 2
Enter number of examinations: 3

Enter subject 1: Mathematics
Enter subject 2: English

Enter details for Student 1
Enter student name: Rahul
Enter roll number: 101

Examination 1
Enter marks in Mathematics: 30
Enter marks in English: 70

Examination 2
Enter marks in Mathematics: 35
Enter marks in English: 80

Examination 3
Enter marks in Mathematics: 38
Enter marks in English: 90

========== PERFORMANCE REPORT ==========

Student Name: Rahul
Roll Number: 101

Examination-wise Average Marks:

Examination 1: 50.0
Examination 2: 57.5
Examination 3: 64.0

Performance Trend:

Exam 1 to Exam 2:
Improved by 7.5

Exam 2 to Exam 3:
Improved by 6.5

Consistently Weak Subjects:

Mathematics

Overall Average: 57.17

Performance Classification: Average

Analysis Completed Successfully.
```

## 10. Conclusion

The Student Performance Trend Analysis program was successfully developed using Python. It analyses student examination results, calculates average marks, identifies improvements and declines, detects consistently weak subjects, and classifies students according to their academic performance.

This project demonstrates the practical application of Python concepts such as variables, conditional statements, loops, lists, dictionaries, and functions.

The system helps educational institutions monitor academic progress and identify students who require additional academic support.

---

**End of Case Study 02**
