import unittest
import pandas as pd
from src.processor import process
from src.validator import validate


class TestProcessor(unittest.TestCase):

    def test_salary_deduction(self):
        employees = pd.DataFrame({
            'employee_id': [1],
            'monthly_salary': [30000]
        })

        attendance = pd.DataFrame({
            'employee_id': [1, 1],
            'status': ['Absent', 'Absent']
        })

        result, _ = process(attendance, employees)

        self.assertEqual(result['deduction'][0], 2000)

    def test_final_salary(self):
        employees = pd.DataFrame({
            'employee_id': [1],
            'monthly_salary': [30000]
        })

        attendance = pd.DataFrame({
            'employee_id': [1],
            'status': ['Absent']
        })

        result, _ = process(attendance, employees)

        self.assertEqual(result['final_salary'][0], 29000)

    def test_attendance_count(self):
        employees = pd.DataFrame({
            'employee_id': [1],
            'monthly_salary': [30000]
        })

        attendance = pd.DataFrame({
            'employee_id': [1, 1, 1],
            'status': ['Present', 'Absent', 'Present']
        })

        result, summary = process(attendance, employees)

        self.assertEqual(summary['total_present_days'][0], 2)
        self.assertEqual(summary['total_absent_days'][0], 1)

    def test_invalid_employee_rejected(self):
        employees = pd.DataFrame({
            'employee_id': [1]
        })

        attendance = pd.DataFrame({
            'employee_id': [2],  # invalid
            'date': ['2024-04-01'],
            'status': ['Present']
        })

        valid = validate(attendance, employees)

        self.assertEqual(len(valid), 0)

    def test_invalid_date_ignored(self):
        employees = pd.DataFrame({
            'employee_id': [1]
        })

        attendance = pd.DataFrame({
            'employee_id': [1],
            'date': ['invalid-date'],
            'status': ['Present']
        })

        valid = validate(attendance, employees)

        self.assertEqual(len(valid), 0)


if __name__ == '__main__':
    unittest.main()