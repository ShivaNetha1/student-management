# 🎓 Student Management System (Python CLI Project)

A fully interactive **Command-Line Student Management System** built using core Python **lists**, **dictionaries**, **functions**, and **loops**.  
This project allows managing up to **8 students** with basic operations like adding, viewing, searching, updating, and deleting student records.

---

## 📌 Problem Statement

Build a Python program (without OOP & no file/database usage) that stores the details of **up to 8 students**:
- ID
- Name
- Course (CS, ECE, IT, MECH, CIVIL)
- Marks  

Users should be able to perform **CRUD** operations using a menu-driven interface.

---

## 🚀 Features

### ✔️ Add Student  
- Auto-generates student ID  
- Allows valid course selection  
- Restricts student count to max 8  

### ✔️ View Students  
- Displays all records in a readable format  

### ✔️ Search Student  
- Search using Student ID  

### ✔️ Update Student  
- Update course  
- Update marks  

### ✔️ Delete Student  
- Removes student by ID  

### ✔️ Exit Application  

---

## 🧰 Tech Stack

| Component | Details |
|----------|----------|
| Language | Python |
| Data Structures | List & Dictionary |
| Concepts | Loops, Conditionals, Functions, Exception Handling |
| Interface | Console/Terminal |

---

## 🗂️ Data Structure Used

```python
students = [
    {"id": 1, "name": "Ravi", "course": "CS", "marks": 87},
    {"id": 2, "name": "Priya", "course": "IT", "marks": 92}
]
