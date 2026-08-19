"""
Crew Productivity Tracker — Concrete Pours
------------------------------------------
Log each concrete pour (how much was placed, crew size, hours), then get a
productivity summary: the real production rate per job, how it compares to the
estimated target, and which jobs ran ahead or behind.

The construction idea behind it:
  production rate = cubic yards placed ÷ man-hours worked
  productivity factor (PF) = actual rate ÷ target rate
    PF >= 1.0  ->  on or ahead of estimate (good)
    PF <  1.0  ->  behind estimate (losing money on labour)

Built by a former construction worker learning Python. 🏗️
Run it with:  python productivity_tracker.py
"""

# The rate the job was estimated at. Adjust to your crew & method.
TARGET_RATE = 1.5   # target cubic yards placed per man-hour


def get_positive_number(prompt):
    """Ask for a number, re-asking until it's a valid positive one.
    (Same trusty input-validator from the estimator project.)"""
    while True:
        raw = input(prompt)
        try:
            value = float(raw)
        except ValueError:
            print("  ⚠️  Please type a number.")
            continue
        if value <= 0:
            print("  ⚠️  Please enter a number greater than zero.")
            continue
        return value


def log_entry():
    """Collect ONE pour from the user and hand it back as a dictionary.
    Returns None when the user presses Enter on the task name (they're done)."""
    task = input("\nTask / location (or press Enter to finish): ").strip()
    if task == "":
        return None

    cubic_yards = get_positive_number("  Cubic yards placed: ")
    crew_size = get_positive_number("  Crew size (# workers): ")
    hours = get_positive_number("  Hours worked: ")

    # The math
    man_hours = crew_size * hours
    rate = cubic_yards / man_hours
    pf = rate / TARGET_RATE

    # A DICTIONARY: one labeled record describing this single pour.
    # Think of it like a row on a form — each field has a name and a value.
    return {
        "task": task,
        "cubic_yards": cubic_yards,
        "man_hours": man_hours,
        "rate": rate,
        "pf": pf,
    }


def print_summary(entries):
    """Walk through every logged pour and print a productivity summary."""
    if not entries:                       # empty list = nothing to report
        print("\nNo pours logged. Nothing to summarize.")
        return

    print("\n" + "=" * 60)
    print("  PRODUCTIVITY SUMMARY")
    print("=" * 60)
    print(f"Target rate: {TARGET_RATE} cu yd per man-hour\n")

    # "Accumulator" variables — we add to these as we walk the list.
    total_yards = 0
    total_man_hours = 0
    best = None
    worst = None

    # THE LOOP: 'entry' becomes each dictionary in the list, one at a time.
    for entry in entries:
        flag = "✅ on/above target" if entry["pf"] >= 1 else "⚠️  BELOW target"
        print(f"{entry['task']}:")
        print(f"   {entry['cubic_yards']:.0f} cu yd in {entry['man_hours']:.0f} man-hours"
              f"  →  {entry['rate']:.2f} cu yd/man-hr  (PF {entry['pf']:.2f})  {flag}")

        total_yards += entry["cubic_yards"]
        total_man_hours += entry["man_hours"]

        # Track the best and worst as we go: assume the first is both,
        # then update whenever we find something better/worse.
        if best is None or entry["rate"] > best["rate"]:
            best = entry
        if worst is None or entry["rate"] < worst["rate"]:
            worst = entry

    overall_rate = total_yards / total_man_hours
    overall_pf = overall_rate / TARGET_RATE

    print("\n" + "-" * 60)
    print(f"Pours logged    : {len(entries)}")
    print(f"Total placed    : {total_yards:.0f} cu yd over {total_man_hours:.0f} man-hours")
    print(f"Overall rate    : {overall_rate:.2f} cu yd/man-hr  (PF {overall_pf:.2f})")
    print(f"Most productive : {best['task']} ({best['rate']:.2f} cu yd/man-hr)")
    print(f"Least productive: {worst['task']} ({worst['rate']:.2f} cu yd/man-hr)")
    print("=" * 60)


def main():
    print("=" * 60)
    print("  🏗️  CREW PRODUCTIVITY TRACKER — Concrete Pours")
    print("=" * 60)
    print("Log each pour, then get a productivity summary.")

    entries = []                          # an empty LIST to hold all our records

    while True:
        entry = log_entry()
        if entry is None:                 # user finished
            break
        entries.append(entry)             # add this dictionary to the list
        print(f"   ✔ logged: {entry['rate']:.2f} cu yd/man-hr (PF {entry['pf']:.2f})")

    print_summary(entries)


if __name__ == "__main__":
    main()
