import pandas as pd

def load_data(emp_path, att_path):
    employees = pd.read_csv(emp_path)
    attendance = pd.read_csv(att_path)
    return employees, attendance