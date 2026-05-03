
from core.holidays import *
from core.calculator import *
from core.calendar import *
from core.cli import *

import math

def main():
    today = JalaliDate.today()

    worked_data = load_json(WORKED_FILENAME, {})
    worked_till_now = float(worked_data.get(str(today.month), 0))

    holidays = fetch_holidays(today.month)

    # input
    prompt = "\nHow many hours you worked this month? : "
    if worked_till_now > 0:
        prompt = f"\nYou worked {minutes_to_hours(int(worked_till_now * 60))} till now.\n\nAdditional hours: "

    while True:
        try:
            extra = parse_hours_input(input(prompt))
            break
        except:
            if worked_till_now > 0:
                extra = 0
                break
            print("Invalid input")

    total_worked_hours = worked_till_now + extra
    worked_minutes = hours_to_minutes(total_worked_hours)

    # save
    worked_data[str(today.month)] = total_worked_hours
    save_json(WORKED_FILENAME, worked_data)

    # calendar
    passed_days, total_workdays, passed_thursdays, total_thursdays = count_workdays_and_thursdays(today, holidays)

    last_day = last_day_of_month(today.year, today.month)

    # Calculate expected hours for passed work days (excluding Thursdays)
    # Thursday hours are distributed across Mon-Wed
    expected_daily = compute_expected_daily_hours(total_workdays, total_thursdays)
    actual_passed_work_days = passed_days - passed_thursdays
    expected_minutes = actual_passed_work_days * hours_to_minutes(expected_daily)

    per_day, per_hour, diff = compute_salary_metrics(
        worked_minutes,
        expected_minutes,
        last_day,
        len(holidays)
    )

    # output
    print_report(
        per_hour_pay=per_hour,
        passed_days=passed_days,
        expected_work=minutes_to_hours(expected_minutes),
        daily_target=minutes_to_hours(hours_to_minutes(expected_daily)),
        diff=diff,
        is_done=(diff == 0),
        overtime=minutes_to_hours(abs(diff)) if diff < 0 else None,
        profit=abs(diff / 60 * per_hour) if diff < 0 else None,
        left=minutes_to_hours(diff) if diff > 0 else None,
        loss=diff / 60 * per_hour if diff > 0 else None
    )


if __name__ == "__main__":
    main()
