def process(attendance, employees):
    summary = attendance.groupby(['employee_id', 'status']).size().unstack(fill_value=0)

    # ✅ Ensure both columns always exist
    if 'Present' not in summary.columns:
        summary['Present'] = 0
    if 'Absent' not in summary.columns:
        summary['Absent'] = 0

    summary = summary.reset_index()

    summary.rename(columns={
        'Present': 'total_present_days',
        'Absent': 'total_absent_days'
    }, inplace=True)

    merged = employees.merge(summary, on='employee_id', how='left').fillna(0)

    # ✅ Now safe to use
    merged['deduction'] = (merged['monthly_salary'] / 30) * merged['total_absent_days']
    merged['final_salary'] = merged['monthly_salary'] - merged['deduction']

    return merged, summary