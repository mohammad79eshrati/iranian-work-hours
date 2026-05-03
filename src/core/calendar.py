from datetime import timedelta
from persiantools.jdatetime import JalaliDate

# ---------------------------
# CALENDAR LOGIC
# ---------------------------

def count_workdays_and_thursdays(today, holidays):
    """
    Count workdays (Sat-Thu) and Thursdays separately for passed and total days.
    Persian calendar: Shanbeh(0)-Panjshanbeh(5) are workdays, Jomeh(6) is Friday holiday.
    """
    first_day = today.replace(day=1)

    total = 0
    passed = 0
    total_thursdays = 0
    passed_thursdays = 0

    current = first_day
    while current.month == today.month:
        is_weekday = current.weekday() < 6  # Sat-Thu (0-5), Jomeh/Friday (6) is holiday
        is_holiday = current.day in holidays
        is_thursday = current.weekday() == 5  # Panjshanbeh = Thursday

        if is_weekday and not is_holiday:
            total += 1
            if is_thursday:
                total_thursdays += 1
            
            if current <= today:
                passed += 1
                if is_thursday:
                    passed_thursdays += 1

        current += timedelta(days=1)

    return passed, total, passed_thursdays, total_thursdays


def count_workdays(today, holidays):
    """Legacy function for backward compatibility"""
    passed, total, _, _ = count_workdays_and_thursdays(today, holidays)
    return passed, total


def count_thursdays(today, holidays):
    """Legacy function for backward compatibility"""
    _, _, _, total = count_workdays_and_thursdays(today, holidays)
    return total
