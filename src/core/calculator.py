from persiantools import digits

# ---------------------------
# CORE CALCULATION
# ---------------------------

MONTH_PAY = 30_000_000
BASE_DAILY_HOURS = 7.33

def compute_expected_daily_hours(total_workdays, thursdays):
    """
    Calculate expected daily hours for Mon-Wed workdays.
    Thursdays are not worked, but their hours are distributed across Mon-Wed.
    
    Total month hours = total_workdays * BASE_DAILY_HOURS
    Actual work days = total_workdays - thursdays (only Mon-Wed)
    Hours per work day = total_month_hours / actual_work_days
    """
    if total_workdays == 0:
        return BASE_DAILY_HOURS

    total_month_hours = total_workdays * BASE_DAILY_HOURS
    actual_work_days = total_workdays - thursdays
    
    if actual_work_days == 0:
        return BASE_DAILY_HOURS
    
    return total_month_hours / actual_work_days


def compute_salary_metrics(worked_minutes, expected_minutes, total_days, holidays_count):
    per_day_pay = MONTH_PAY / max(1, (total_days - holidays_count))
    per_hour_pay = per_day_pay / BASE_DAILY_HOURS

    diff = expected_minutes - worked_minutes

    return per_day_pay, per_hour_pay, diff
