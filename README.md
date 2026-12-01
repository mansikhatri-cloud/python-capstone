# Student Marks Management System

A menu-driven Python application that stores student marks and calculates totals, percentages, grades and class statistics.

## Python concepts demonstrated
- **Lists:** `students` stores multiple student records; `SUBJECTS` stores the subject names.
- **Dictionaries:** each student is a dictionary containing name, roll number and a nested marks dictionary.
- **Functions:** separate functions handle adding, searching, updating, deleting, calculations, display and file operations.

## Features
1. Add a student with marks in five subjects.
2. View all student records.
3. Search by roll number.
4. Update marks for a selected subject.
5. Delete a student record.
6. Calculate class average and identify the topper.
7. Save and reload records using JSON file storage.

## Grading rules
| Percentage | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| Below 50 | F |

Each subject is marked out of 100.

## Run
Python 3.8 or newer is recommended. No external packages are required.

```bash
python main.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Project structure
```text
Student_Marks_Management_System/
├── main.py
├── README.md
├── data/
│   └── students.json
├── tests/
│   └── test_system.py
├── outputs/
│   └── sample_output.txt
└── report/
    └── Student_Marks_Management_Report.pdf
```
