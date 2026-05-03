#!/usr/bin/env python3
"""
Helper script to manually add holidays to holidays.json
Usage: python add_holidays.py <month> <day1> <day2> ...
Example: python add_holidays.py 2 15 22 29
"""

import sys
import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
HOLIDAYS_FILE = DATA_DIR / "holidays.json"

def main():
    if len(sys.argv) < 2:
        print("Usage: python add_holidays.py <month> <day1> <day2> ...")
        print("Example: python add_holidays.py 2 15 22 29")
        sys.exit(1)
    
    month = sys.argv[1]
    days = [int(d) for d in sys.argv[2:]]
    
    # Load existing data
    if HOLIDAYS_FILE.exists():
        with open(HOLIDAYS_FILE, 'r') as f:
            data = json.load(f)
    else:
        data = {}
    
    # Update holidays for the month
    data[month] = sorted(days)
    
    # Save
    with open(HOLIDAYS_FILE, 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"✓ Added {len(days)} holidays to month {month}: {days}")
    print(f"✓ Saved to {HOLIDAYS_FILE}")

if __name__ == "__main__":
    main()
