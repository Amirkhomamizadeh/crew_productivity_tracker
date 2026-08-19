# 🏗️ Crew Productivity Tracker — Concrete Pours

A command-line tool that tracks concrete crew productivity across a week of pours. Log each job, and it tells you the real production rate, how it stacks up against the estimate, and which jobs ran ahead or behind.

Built while learning Python, using a metric that project managers actually track on real jobs.

---

## The idea behind it

Every job is estimated with an assumed **production rate** — for example, "the crew should place 1.5 cubic yards of concrete per man-hour." On the actual job, you measure what really happened and compare:

```
production rate = cubic yards placed ÷ man-hours worked
productivity factor (PF) = actual rate ÷ target rate
```

- **PF ≥ 1.0** → on or ahead of estimate ✅
- **PF < 1.0** → behind estimate — the job is losing money on labour ⚠️

That single number is how a PM catches a job going sideways *while there's still time to fix it*, instead of finding out when the invoices come in.

---

## What it does

- 📝 Log multiple pours in one session (task, cubic yards, crew size, hours)
- 📈 Calculates each job's **production rate** and **productivity factor**
- 🚩 Flags any job running **below target**
- 📊 Prints a summary: total placed, overall rate, and the **most / least productive** jobs

---

## Example

```
============================================================
  🏗️  CREW PRODUCTIVITY TRACKER — Concrete Pours
============================================================

Task / location: Garage slab
  Cubic yards placed: 18
  Crew size (# workers): 3
  Hours worked: 4
   ✔ logged: 1.50 cu yd/man-hr (PF 1.00)

... (more pours logged) ...

============================================================
  PRODUCTIVITY SUMMARY
============================================================
Target rate: 1.5 cu yd per man-hour

Garage slab:
   18 cu yd in 12 man-hours  →  1.50 cu yd/man-hr  (PF 1.00)  ✅ on/above target
Driveway:
   24 cu yd in 12 man-hours  →  2.00 cu yd/man-hr  (PF 1.33)  ✅ on/above target
Foundation walls:
   15 cu yd in 15 man-hours  →  1.00 cu yd/man-hr  (PF 0.67)  ⚠️  BELOW target

------------------------------------------------------------
Pours logged    : 3
Total placed    : 57 cu yd over 39 man-hours
Overall rate    : 1.46 cu yd/man-hr  (PF 0.97)
Most productive : Driveway (2.00 cu yd/man-hr)
Least productive: Foundation walls (1.00 cu yd/man-hr)
============================================================
```

In this run the driveway ran well ahead, but the foundation walls dragged the whole week just below target — exactly the kind of insight the tool is built to surface.

---

## How to run it

You'll need **Python 3**. Then:

```bash
python productivity_tracker.py
```

Log each pour, press **Enter** on the task name when you're done, and read your summary.

---

## How it works

The program is built around two core data structures:

- **Dictionaries** — each pour is stored as a labeled record: `{task, cubic_yards, man_hours, rate, pf}`
- **Lists** — all the pours are collected into one list so the whole week can be summarized

The summary uses a single loop with the **accumulator pattern** — walking through every record while building up totals and tracking the best and worst performers as it goes.

---

## Roadmap

- [ ] 💾 Save each week's data to a file so it persists between sessions
- [ ] 📅 Group and compare productivity by week or by crew
- [ ] 🌐 Web app version with a clickable live demo
- [ ] 📏 Support other trades and units (drywall sq ft, framing linear ft)

---

## About

Built by a former construction worker learning to code — turning hands-on trade knowledge into software, one project at a time. 🔨→💻
