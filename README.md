# 📊 Work Hours Tracker

A Persian (Jalali) calendar-based work hours tracking and salary calculation tool for Iranian professionals.

## ✨ Features

- 🗓️ **Jalali Calendar Support** - Native Persian calendar integration
- 💰 **Salary Calculations** - Automatic hourly rate and loss/profit calculations
- 🎯 **Smart Hour Distribution** - Redistributes Thursday hours across working days
- 📅 **Holiday Management** - Built-in Iranian holiday database (1403-1405)
- 💾 **Persistent Storage** - Tracks your work hours across sessions
- 🌐 **Offline First** - Works without internet connection

## 🎯 Business Logic

This tool is designed for Iranian work schedules where:
- **Working Days**: Saturday-Wednesday (Shanbeh-Chaharshanbeh)
- **Thursday (Panjshanbeh)**: Day off, but hours are redistributed to other workdays
- **Friday (Jomeh)**: Official holiday
- **Base Hours**: 7.33 hours/day × workdays in month
- **Actual Hours**: Redistributed across Sat-Wed (typically ~9 hours/day)

## 📋 Requirements

- Python 3.7+
- Dependencies:
  - `persiantools` - Jalali calendar support
  - `requests` - HTTP requests (optional, for holiday fetching)
  - `beautifulsoup4` - HTML parsing (optional, for holiday fetching)

## 🚀 Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/work-hours.git
cd work-hours
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## 💻 Usage

Run the application:
```bash
cd src
python main.py
```

### First Time Usage

When you run the app for the first time in a month:
```
✓ Using built-in holiday database for 1405/2
  Holidays: []

How many hours you worked this month? : 68
```

### Subsequent Usage

The app remembers your hours:
```
You worked 68:00 till now.

Additional hours: 5
```

### Output Example

```
========================================
WORK SUMMARY
========================================
Days passed        : 11
Expected work      : 81:00
Daily target       : 09:00

========================================
FINANCIAL INFO
========================================
Hourly rate        : 132,024 Toman

========================================
STATUS
========================================
Time left          : 13:00
Loss               : 1,716,322 Toman
```

## 📁 Project Structure

```
work-hours/
├── src/
│   ├── main.py                    # Entry point
│   └── core/
│       ├── calculator.py          # Salary and hours calculations
│       ├── calendar.py            # Workday counting logic
│       ├── holidays.py            # Holiday fetching
│       ├── iranian_holidays.py    # Built-in holiday database
│       ├── cli.py                 # Output formatting
│       └── storage.py             # JSON persistence
├── data/
│   ├── worked.json                # Your work hours (auto-generated)
│   └── holidays.json              # Cached holidays (auto-generated)
├── requirements.txt
└── README.md
```

## ⚙️ Configuration

Edit `src/core/calculator.py` to customize:

```python
MONTH_PAY = 30_000_000        # Your monthly salary (Toman)
BASE_DAILY_HOURS = 7.33       # Base daily work hours
```

## 📅 Holiday Management

The app uses a three-tier holiday system:

1. **Cached Data** - `data/holidays.json` (fastest)
2. **Built-in Database** - `src/core/iranian_holidays.py` (offline)
3. **Web Scraping** - time.ir (requires internet)

### Supported Years

Built-in holidays for:
- 1403 (2024-2025)
- 1404 (2025-2026)
- 1405 (2026-2027)

### Manual Holiday Entry

If you need to add holidays manually:

```bash
# Edit data/holidays.json
{
  "2": [15, 22],  # Ordibehesht holidays on days 15 and 22
  "3": [14, 15]   # Khordad holidays
}
```

Or update `src/core/iranian_holidays.py` for permanent changes.

## 🔧 Troubleshooting

### "Cannot determine holidays" Error

If you see this error, the app couldn't fetch holidays. Solutions:

1. **Check your year** - Built-in database supports 1403-1405
2. **Add holidays manually** - Edit `data/holidays.json`
3. **Update database** - Add your year to `src/core/iranian_holidays.py`

### Incorrect Calculations

Make sure:
- Your monthly salary is set correctly in `calculator.py`
- You're entering hours in the correct format (e.g., `8` or `8:30`)
- The current date is correct on your system

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Adding Holiday Data

To add holidays for a new year, edit `src/core/iranian_holidays.py`:

```python
LUNAR_HOLIDAYS_1406 = {
    1: [20, 21, 22, 23],  # Your holiday data
    2: [],
    # ... rest of months
}
```

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- [persiantools](https://github.com/itmard/persiantools) - Jalali calendar support
- Iranian official calendar for holiday data

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

---

Made with ❤️ for Iranian professionals
