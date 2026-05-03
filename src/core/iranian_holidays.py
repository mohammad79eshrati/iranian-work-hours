"""
Iranian (Jalali) holidays database
Includes both fixed solar holidays and calculated lunar Islamic holidays
"""

from persiantools.jdatetime import JalaliDate

# Fixed solar holidays (same date every year in Jalali calendar)
FIXED_HOLIDAYS = {
    1: [1, 2, 3, 4, 12, 13],  # Nowruz (1-4), Islamic Republic Day (12), Sizdah Bedar (13)
    3: [14, 15],              # Death of Khomeini (14), 15 Khordad uprising (15)
    11: [22],                 # Islamic Revolution Day (22 Bahman)
    12: [29],                 # Oil Nationalization Day (29 Esfand)
}

# Islamic lunar holidays for 1405 (2026-2027)
# These dates are approximate and shift ~11 days earlier each solar year
LUNAR_HOLIDAYS_1405 = {
    1: [22, 23, 24, 25],      # Ramadan & Eid al-Fitr (mid-late Farvardin)
    2: [],                     # Ordibehesht - no major Islamic holidays
    3: [30],                  # Eid al-Adha
    4: [7],                   # Eid al-Ghadir
    5: [15, 16],              # Tasua, Ashura
    6: [],
    7: [24],                  # Arbaeen
    8: [2, 30],               # Prophet's death, Imam Reza martyrdom
    9: [8],                   # Imam Hassan Askari martyrdom
    10: [5, 13],              # Prophet's birthday, Imam Sadiq birthday
    11: [],
    12: [9],                  # Imam Ali martyrdom
}

# Islamic lunar holidays for 1404 (2025-2026)
LUNAR_HOLIDAYS_1404 = {
    1: [],
    2: [3, 4, 5, 6],          # Ramadan & Eid al-Fitr
    3: [],
    4: [11, 19],              # Eid al-Adha, Eid al-Ghadir
    5: [26, 27],              # Tasua, Ashura
    6: [],
    7: [5],                   # Arbaeen
    8: [13],                  # Prophet's death
    9: [10, 19],              # Imam Reza martyrdom, Imam Hassan Askari martyrdom
    10: [17, 25],             # Prophet's birthday, Imam Sadiq birthday
    11: [],
    12: [20],                 # Imam Ali martyrdom
}

# Islamic lunar holidays for 1403 (2024-2025)
LUNAR_HOLIDAYS_1403 = {
    1: [14, 15, 16, 17],      # Ramadan & Eid al-Fitr
    2: [],
    3: [22],                  # Eid al-Adha
    4: [30],                  # Eid al-Ghadir
    5: [],
    6: [7, 8],                # Tasua, Ashura
    7: [16],                  # Arbaeen
    8: [24],                  # Prophet's death
    9: [21, 30],              # Imam Reza martyrdom, Imam Hassan Askari martyrdom
    10: [28],                 # Prophet's birthday
    11: [6],                  # Imam Sadiq birthday
    12: [],
}

def get_holidays(year, month):
    """
    Get all holidays for a given Jalali year and month
    
    Args:
        year: Jalali year (e.g., 1405)
        month: Jalali month (1-12)
    
    Returns:
        List of holiday day numbers, or None if data not available
    """
    holidays = []
    
    # Add fixed solar holidays
    if month in FIXED_HOLIDAYS:
        holidays.extend(FIXED_HOLIDAYS[month])
    
    # Add lunar holidays based on year
    lunar_data = None
    if year == 1405:
        lunar_data = LUNAR_HOLIDAYS_1405
    elif year == 1404:
        lunar_data = LUNAR_HOLIDAYS_1404
    elif year == 1403:
        lunar_data = LUNAR_HOLIDAYS_1403
    else:
        # No data for this year
        return None
    
    if lunar_data and month in lunar_data:
        holidays.extend(lunar_data[month])
    
    return sorted(set(holidays))


def get_current_month_holidays():
    """Get holidays for the current Jalali month"""
    today = JalaliDate.today()
    return get_holidays(today.year, today.month)


if __name__ == "__main__":
    # Test
    today = JalaliDate.today()
    holidays = get_holidays(today.year, today.month)
    print(f"Holidays for {today.year}/{today.month}: {holidays}")
