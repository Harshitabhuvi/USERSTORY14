# 🧾 Employee Attendance & Payroll Processing System

## 📌 Project Overview

This project is a Python-based application that processes employee attendance data and calculates salary deductions based on absenteeism.

It reads employee and attendance records from CSV files, validates the data, computes attendance summaries, and generates payroll reports automatically.

---

## 🎯 Objective

* Load employee and attendance data
* Validate records (employee existence & date format)
* Calculate present and absent days
* Apply payroll deduction rules
* Generate reports

---

## ⚙️ Features

* ✅ Data validation (invalid employee & date handling)
* ✅ Attendance summary generation
* ✅ Automatic salary deduction calculation
* ✅ Final payroll computation
* ✅ CSV report generation
* ✅ Unit testing using `unittest`
* ✅ Code coverage support

---

## 📁 Project Structure

```
payroll_system/
│── data/
│   ├── employees.csv
│   ├── attendance.csv
│
│── src/
│   ├── loader.py
│   ├── validator.py
│   ├── processor.py
│   ├── report.py
│
│── tests/
│   ├── test_processor.py
│
│── output/
│
│── main.py
```

---

## 📄 Input Files

### employees.csv

```
employee_id,name,monthly_salary
1,Alice,30000
2,Bob,25000
```

### attendance.csv

```
employee_id,date,status
1,2024-04-01,Present
1,2024-04-02,Absent
2,2024-04-01,Present
```

---

## 📊 Output Files

After execution, the following files are generated:

* `output/payroll_report.csv`
* `output/attendance_summary.csv`

---

## 🧮 Payroll Rules

* Salary deduction per absent day = `monthly_salary / 30`
* Final salary = `monthly_salary - total_deductions`

---

## 🚀 How to Run

### 1. Clone / Navigate to project

```
cd payroll_system
```

### 2. Create virtual environment

```
python -m venv venv
```

### 3. Activate environment

**Windows:**

```
venv\Scripts\activate
```

### 4. Install dependencies

```
pip install pandas
```

### 5. Run application

```
python main.py
```

---

## 🧪 Running Unit Tests

```
python -m unittest discover tests -v
```

---

## 📊 Test Coverage

### Run coverage

```
coverage run --source=src -m unittest discover tests
```

### View report

```
coverage report
```

### Generate HTML report

```
coverage html
```

---

## 🧠 Key Concepts Used

* Python Programming
* Pandas (Data Processing)
* File Handling (CSV)
* Data Validation
* Unit Testing (`unittest`)
* Test Coverage

---

## 📌 Sample Output

* Attendance summary per employee
* Salary deductions based on absence
* Final payroll calculation

---

## ❗ Error Handling

* Invalid employee IDs are ignored
* Invalid dates are filtered out
* Missing attendance categories handled safely

---

## 📚 Future Enhancements

* Add GUI using Streamlit
* Integrate database (MySQL / SQLite)
* Add employee leave management
* Deploy as web application

---

## 👨‍💻 Author

Developed as part of academic project for payroll processing system.

---
