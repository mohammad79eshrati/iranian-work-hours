from core.storage import *
from core.iranian_holidays import get_holidays as get_builtin_holidays
import requests
from bs4 import BeautifulSoup
from pathlib import Path
from persiantools.jdatetime import JalaliDate
from datetime import timedelta

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR / "data"

FILENAME = DATA_DIR / "holidays.json"
WORKED_FILENAME = DATA_DIR / "worked.json"

# ---------------------------
# TIME UTILITIES
# ---------------------------
def hours_to_minutes(hours):
    return int(round(hours * 60))


def minutes_to_hours(m):
    h = m // 60
    m = m % 60
    return f"{h:02}:{m:02}"


def parse_hours_input(value):
    value = value.strip()
    if ":" in value:
        h, m = value.split(":")
        return int(h) + int(m) / 60
    return float(value)


def last_day_of_month(year, month):
    if month == 12:
        next_month = JalaliDate(year + 1, 1, 1)
    else:
        next_month = JalaliDate(year, month + 1, 1)
    return (next_month - timedelta(days=1)).day


# ---------------------------
# HOLIDAY FETCHING
# ---------------------------

def fetch_holidays(month):
    """
    Fetch holidays for the given month.
    Priority: 1) Cached data, 2) Built-in database, 3) Web scraping
    """
    today = JalaliDate.today()
    year = today.year
    
    data = load_json(FILENAME, {})

    # Check cache first
    if str(month) in data:
        return data[str(month)]

    # Try built-in database
    try:
        holidays = get_builtin_holidays(year, month)
        if holidays is not None:
            print(f"\n✓ Using built-in holiday database for {year}/{month}")
            print(f"  Holidays: {holidays}")
            data[str(month)] = holidays
            save_json(FILENAME, data)
            return holidays
    except Exception as e:
        print(f"Warning: Built-in holiday database failed: {e}")

    # Fallback to web scraping
    try:
        print(f"\nAttempting to fetch holidays from time.ir...")
        session = requests.Session()
        session.trust_env = False
        session.proxies = {'http': None, 'https': None}
        res = session.get("http://www.time.ir", verify=False, timeout=10)
        soup = BeautifulSoup(res.text, "html.parser")
        
        holidays = []
        for e in soup.find_all("div"):
            classes = e.get("class")
            if not classes:
                continue
            if any("CalendarDaysItem_root__mainDate__holiday" in c for c in classes):
                try:
                    day = int(digits.fa_to_en(e.text))
                    holidays.append(day)
                except:
                    pass
        
        print(f"✓ Fetched {len(holidays)} holidays from time.ir")
        data[str(month)] = holidays
        save_json(FILENAME, data)
        return holidays
        
    except Exception as e:
        print(f"✗ Could not fetch from time.ir: {type(e).__name__}")
        print(f"\n{'='*60}")
        print(f"ERROR: Cannot determine holidays for month {month}")
        print(f"{'='*60}")
        print(f"\nThe built-in database doesn't have data for {year}/{month}")
        print(f"and web scraping failed due to network issues.")
        print(f"\nPlease update src/core/iranian_holidays.py with holidays")
        print(f"for year {year}, or manually edit data/holidays.json")
        print(f"\nExample holidays.json format:")
        print(f'  {{"{month}": [1, 15, 22]}}')
        print(f"{'='*60}\n")
        raise SystemExit(1)
