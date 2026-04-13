def generate_reports(payroll, summary):
    payroll.to_csv('output/payroll_report.csv', index=False)
    summary.to_csv('output/attendance_summary.csv', index=False)