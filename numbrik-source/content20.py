"""Dec 10, 2026: exact-answer tables on hero pages that had none (or one), the format that earned impressions on the
sales tax page ("sales tax on 4000"). Every figure is computed here, so tables always match the calculators."""
from content import BYID
from datetime import date
import calendar

def tbl(head, rows):
    return ('<div class="tbl"><table><thead><tr>' + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")
def n(x, d=2):
    s = f"{x:,.{d}f}"
    return s.rstrip("0").rstrip(".") if "." in s else s
usd = lambda x: f"${x:,.0f}"

# ---- Percentage
P = BYID["percent"]
P["extra"] = P.get("extra", "") + (
  '<h3 id="percent-of">Percent of a number: quick answers</h3><p>Find the row for the percentage and the column for the number.</p>' +
  tbl(["Percent"] + [n(v, 0) for v in (50, 80, 100, 150, 200, 250, 500, 1000)],
      [[f"{p}%"] + [n(v * p / 100) for v in (50, 80, 100, 150, 200, 250, 500, 1000)] for p in (1, 2, 5, 10, 12, 15, 20, 25, 30, 33, 40, 50, 60, 75, 80, 90)]) +
  '<h3 id="what-percent">What percent is it? Common fractions</h3>' +
  tbl(["Part of whole", "Percent", "Part of whole", "Percent"],
      [(f"{a} of {b}", n(a / b * 100) + "%", f"{c} of {d}", n(c / d * 100) + "%") for (a, b), (c, d) in zip(
          [(1, 2), (1, 3), (1, 4), (1, 5), (1, 8), (3, 4), (2, 3), (3, 8)], [(7, 20), (12, 40), (9, 60), (18, 24), (40, 50), (17, 25), (7, 8), (45, 150)])]) +
  '<h3 id="increase">Increase or decrease by a percentage</h3>' +
  tbl(["Start", "+5%", "+10%", "+20%", "−10%", "−20%", "−25%"],
      [[usd(v)] + [usd(v * (1 + r)) for r in (.05, .10, .20, -.10, -.20, -.25)] for v in (20, 50, 100, 250, 500, 1000, 5000)]))

# ---- Days between dates (2027 calendar facts, computed)
D = BYID["days"]
Y = 2027
months = [(calendar.month_name[m], calendar.monthrange(Y, m)[1], (date(Y, m, calendar.monthrange(Y, m)[1]) - date(Y, 1, 1)).days + 1) for m in range(1, 13)]
D["extra"] = D.get("extra", "") + (
  f'<h3 id="year-{Y}">Days in each month of {Y}</h3><p>{Y} is not a leap year, so it has 365 days; February has 28. The running total is the day of the year on the last day of each month.</p>' +
  tbl(["Month", "Days", "Day of year at month end"], [(m, d, c) for m, d, c in months]) +
  '<h3 id="weeks-days">Days, weeks and months: quick conversions</h3>' +
  tbl(["Days", "Weeks", "Approx. months"], [(n(d, 0), n(d / 7, 1) if d % 7 else n(d // 7, 0), n(d / 30.44, 1)) for d in (7, 14, 30, 45, 60, 90, 100, 120, 180, 270, 365, 500, 1000)]) +
  f'<h3 id="from-jan-1">Days from January 1, {Y}</h3>' +
  tbl(["To", "Days later"], [(date(Y, m, dd).strftime("%B %-d, %Y"), (date(Y, m, dd) - date(Y, 1, 1)).days) for m, dd in ((2, 14), (3, 31), (5, 31), (6, 30), (7, 4), (9, 30), (10, 31), (11, 25), (12, 25), (12, 31))]))

# ---- Pay raise
R = BYID["raise"]
R["extra"] = R.get("extra", "") + (
  '<h3 id="raise-table">Raise amounts by salary</h3><p>New yearly salary after a raise, before tax.</p>' +
  tbl(["Current salary", "2%", "3%", "4%", "5%", "8%", "10%"],
      [[usd(s)] + [usd(s * (1 + r / 100)) for r in (2, 3, 4, 5, 8, 10)] for s in (35000, 40000, 50000, 60000, 75000, 90000, 100000, 120000, 150000)]) +
  '<h3 id="raise-hourly">Raise amounts by hourly wage</h3>' +
  tbl(["Hourly wage", "+3%", "+5%", "+$1/hr", "+$2/hr", "Yearly gain at +3% (2,080 hrs)"],
      [[f"${w:.2f}", f"${w * 1.03:.2f}", f"${w * 1.05:.2f}", f"${w + 1:.2f}", f"${w + 2:.2f}", usd(w * .03 * 2080)] for w in (12, 15, 18, 20, 22, 25, 30, 35, 40, 50)]))
