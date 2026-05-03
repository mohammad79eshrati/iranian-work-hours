def format_money(value):
    return f"{int(value):,} Toman"

def print_section(title):
    print("\n" + "=" * 40)
    print(f"{title}")
    print("=" * 40)


def print_report(per_hour_pay, passed_days, expected_work, daily_target,
                 diff, is_done, overtime, profit, left, loss):

    print_section("WORK SUMMARY")

    print(f"Days passed        : {passed_days}")
    print(f"Expected work      : {expected_work}")
    print(f"Daily target       : {daily_target}")

    print_section("FINANCIAL INFO")

    print(f"Hourly rate        : {format_money(per_hour_pay)}")

    print_section("STATUS")

    if is_done:
        print("You are exactly on track. rare species detected.")
    elif overtime:
        print(f"Overtime           : {overtime}")
        print(f"Profit             : {format_money(profit)}")
    else:
        print(f"Time left          : {left}")
        print(f"Loss               : {format_money(loss)}")