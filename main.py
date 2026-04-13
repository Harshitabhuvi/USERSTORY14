from src.loader import load_data
from src.validator import validate
from src.processor import process
from src.report import generate_reports

def main():
    emp_path = "data/employees.csv"
    att_path = "data/attendance.csv"

    employees, attendance = load_data(emp_path, att_path)
    attendance = validate(attendance, employees)

    payroll, summary = process(attendance, employees)

    generate_reports(payroll, summary)

    print("Reports generated successfully!")

if __name__ == "__main__":
    main()