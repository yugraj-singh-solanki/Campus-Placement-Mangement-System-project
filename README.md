# Campus-Placement-Mangement-System-project
# College Placement Management System

## 1. Project Overview
The College Placement Management System is a Python-based console application designed to manage student placement records.

It allows users to add student details, display records, sort students by CGPA, search students, and identify placement-eligible candidates.

The project demonstrates the use of fundamental Data Structures and Algorithms (DSA).

## 2. Features
- Add student details
- Display all registered students
- Sort students by CGPA using Selection Sort
- Search students by name using Linear Search
- Search students by roll number using Binary Search
- Store and search student records using a Binary Search Tree (BST)
- Display students in sorted roll number order using BST Inorder Traversal
- Display placement-eligible students
- Validate student input and prevent duplicate roll numbers

## 3. Technologies Used
- **Programming Language:** Python
- **Concepts:** Data Structures and Algorithms

## 4. Data Structures Used

### Array (Python List)
A list named `students` stores all student records.

### Binary Search Tree (BST)
A BST stores student records according to their roll numbers.

- Smaller roll numbers are placed in the left subtree.
- Greater or equal roll numbers are placed in the right subtree.

## 5. Algorithms Used

| Algorithm | Purpose |
|---|---|
| Selection Sort | Sort students by CGPA in descending order |
| Linear Search | Search students by name |
| Binary Search | Search students by roll number |
| BST Search | Search student records using the BST |
| Inorder Traversal | Display BST records in ascending roll number order |

## 6. Placement Eligibility
A student is considered eligible for placement if:

- CGPA is 7.0 or above
- Active backlogs are zero

## 7. Project Structure

```text
College-Placement-Management/
│
├── main.py
└── README.md
```

## 8. How to Run

1. Install Python 3 on your computer.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python3 main.py
```

5. Select an option from the menu to use the system.

## 9. Menu Options

```text
1. Add Student
2. Display Students
3. Sort by CGPA
4. Search by Name
5. Binary Search by Roll
6. Display BST
7. Search BST
8. Eligible Students
0. Exit
```

## 10. Learning Outcomes
- Understanding arrays and lists
- Implementing a Binary Search Tree
- Applying sorting and searching algorithms
- Understanding tree traversal
- Using functions and classes in Python
- Handling user input and validation

## 11. Conclusion
This project provides a simple and efficient way to manage student placement records while demonstrating the practical implementation of important Data Structures and Algorithms concepts in Python.
