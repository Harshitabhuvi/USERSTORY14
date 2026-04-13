from datetime import datetime

def validate(attendance, employees):
    valid_ids = set(employees['employee_id'])

    def is_valid_date(date):
        try:
            datetime.strptime(date, "%Y-%m-%d")
            return True
        except:
            return False

    attendance = attendance[
        attendance['employee_id'].isin(valid_ids)
    ]

    attendance = attendance[
        attendance['date'].apply(is_valid_date)
    ]

    return attendance