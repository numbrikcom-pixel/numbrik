# Dec 16, 2026: researched reference data so each core calculator page carries something a generic
# calculator page does not. Every figure is either sourced (named under the table) or computed here.
from datetime import date, timedelta
import more

M = more.MORE

def money(x, d=0):
    return f"${x:,.{d}f}"

def tbl(head, rows, cls=""):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tbl"><table{(" class=" + chr(34) + cls + chr(34)) if cls else ""}><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def add(tid, html):
    M[tid] = M.get(tid, "") + html

# ---------- Sales tax: Tax Foundation, rates as of July 1, 2026 ----------
SALES = [("Alabama",4.00,5.46),("Alaska",0.00,1.82),("Arizona",5.60,2.94),("Arkansas",6.50,2.98),("California",7.25,1.78),
 ("Colorado",2.90,4.99),("Connecticut",6.35,0.00),("Delaware",0.00,0.00),("District of Columbia",6.00,0.00),("Florida",6.00,0.98),
 ("Georgia",4.00,3.56),("Hawaii",4.00,0.50),("Idaho",6.00,0.03),("Illinois",6.25,2.73),("Indiana",7.00,0.00),("Iowa",6.00,0.94),
 ("Kansas",6.50,2.21),("Kentucky",6.00,0.00),("Louisiana",5.00,5.13),("Maine",5.50,0.00),("Maryland",6.00,0.00),("Massachusetts",6.25,0.00),
 ("Michigan",6.00,0.00),("Minnesota",6.88,1.26),("Mississippi",7.00,0.06),("Missouri",4.23,4.22),("Montana",0.00,0.00),("Nebraska",5.50,1.48),
 ("Nevada",6.85,1.39),("New Hampshire",0.00,0.00),("New Jersey",6.63,-0.02),("New Mexico",4.88,2.80),("New York",4.00,4.54),
 ("North Carolina",4.75,2.35),("North Dakota",5.00,2.09),("Ohio",5.75,1.54),("Oklahoma",4.50,4.56),("Oregon",0.00,0.00),
 ("Pennsylvania",6.00,0.34),("Rhode Island",7.00,0.00),("South Carolina",6.00,1.49),("South Dakota",4.20,1.91),("Tennessee",7.00,2.61),
 ("Texas",6.25,1.95),("Utah",6.10,1.32),("Vermont",6.00,0.43),("Virginia",5.30,0.47),("Washington",6.50,3.07),("West Virginia",6.00,0.60),
 ("Wisconsin",5.00,0.72),("Wyoming",4.00,1.39)]
_comb = {"New Jersey": 6.60}
_rows = []
for s, st, lo in SALES:
    c = _comb.get(s, round(st + lo, 2))
    _rows.append((s, f"{st:.2f}%", f"{max(lo,0):.2f}%" if lo >= 0 else f"{lo:.2f}%", f"<strong>{c:.2f}%</strong>", money(100 * (1 + c / 100), 2), money(1000 * c / 100, 2)))
add("salestax", f"""
<h2 id="rates-by-state">Sales tax rates by state (2026)</h2>
<p>The rate you pay is the state rate plus any county, city and district taxes where the sale happens. The table shows each state's rate, the population-weighted average local rate, and what that average combined rate means for a $100 and a $1,000 purchase. Your exact rate depends on your address, so check your receipt or your state revenue department for the precise figure.</p>
{tbl(["State", "State rate", "Avg. local rate", "Combined rate", "$100 item costs", "Tax on $1,000"], _rows)}
<p class="hint">Source: Tax Foundation, <em>State and Local Sales Tax Rates, Midyear 2026</em> (rates as of July 1, 2026). Local rates are population-weighted averages. California, Utah and Virginia include mandatory statewide local add-ons in the state rate. Salem County, New Jersey, collects a lower local rate, which is why New Jersey's average local figure is slightly negative. Resort-area and special district taxes are not included.</p>
<h3>Highest and lowest sales tax states</h3>
<p>The highest average combined rates in 2026 are in Louisiana (10.13%), Tennessee (9.61%), Washington (9.57%), Arkansas (9.48%) and Alabama (9.46%). Delaware, Montana, New Hampshire and Oregon have no statewide or local general sales tax. Alaska has no state sales tax but lets local governments charge one, averaging 1.82%.</p>
""")

# ---------- Hourly to salary: state minimum wages from January 1, 2027 ----------
MW = [("Washington",17.13,17.73),("Connecticut",16.94,17.48),("California",16.90,17.40),("Rhode Island",16.00,17.00),
      ("New Jersey",15.92,16.48),("Colorado",15.16,15.71),("Maine",15.10,15.70),("Arizona",15.15,15.65),("Nebraska",15.00,15.26),
      ("Michigan",13.73,15.00),("Vermont",14.42,14.91),("Virginia",12.77,13.75),("South Dakota",11.85,12.30),("Minnesota",11.41,11.87),
      ("Ohio",11.00,11.40),("Montana",10.85,11.20)]
_mw = [(s, money(a, 2), f"<strong>{money(b, 2)}</strong>", money(b * 2080), money(b * 2080 / 12), money((b - a) * 2080)) for s, a, b in MW]
add("salary", f"""
<h2 id="minimum-wage-2027">2027 minimum wage as a yearly salary</h2>
<p>Sixteen states raise their minimum wage on January 1, 2027. Here is what each new hourly rate works out to for a full-time worker (40 hours a week, 52 weeks, 2,080 hours), before taxes. The last column is the extra yearly pay from the raise.</p>
{tbl(["State", "2026 rate", "From Jan 1, 2027", "Yearly (full time)", "Monthly", "Extra per year"], _mw)}
<p>The federal minimum wage is still $7.25 an hour, which is {money(7.25*2080)} a year at full time. It applies in states with no minimum wage of their own or one below $7.25. New York stays at $17.00 in New York City, Long Island and Westchester and $16.00 elsewhere, and Missouri stays at $15.00. Many cities set higher local rates, and tipped, youth and training rates can be lower.</p>
<p class="hint">Sources: state labor departments' announced 2027 rates, as compiled in <em>Jan. 1, 2027 Minimum Wage Update</em> (JD Supra, December 2026). Yearly figures are computed by Numbrik.</p>
""")

# ---------- Mortgage: 2027 conforming loan limits + payment grid ----------
def pmt(P, r, y):
    i = r / 100 / 12; n = y * 12
    return P * i / (1 - (1 + i) ** -n)
_rates = [5.5, 6.0, 6.5, 7.0, 7.5]
_grid = []
for P in (250000, 400000, 600000, 855400):
    _grid.append((money(P),) + tuple(money(pmt(P, r, 30)) for r in _rates))
_grid15 = []
for P in (250000, 400000, 600000, 855400):
    _grid15.append((money(P),) + tuple(money(pmt(P, r, 15)) for r in _rates))
add("loan", f"""
<h2 id="payment-table">Monthly mortgage payments by loan size and rate</h2>
<p>Principal and interest only, so add property tax, homeowners insurance, PMI and any HOA fee to get your full payment. Use the calculator above for those.</p>
<h3>30-year fixed</h3>
{tbl(["Loan amount"] + [f"{r}%" for r in _rates], _grid)}
<h3>15-year fixed</h3>
{tbl(["Loan amount"] + [f"{r}%" for r in _rates], _grid15)}
<p>On a $400,000 loan at 6.5%, the 15-year payment is about {money(pmt(400000,6.5,15)-pmt(400000,6.5,30))} a month higher than the 30-year payment, but total interest falls from about {money(pmt(400000,6.5,30)*360-400000)} to {money(pmt(400000,6.5,15)*180-400000)}.</p>
<h2 id="loan-limits-2027">2027 conforming loan limits</h2>
<p>A conforming loan is one Fannie Mae or Freddie Mac can buy, and it usually gets better rates than a jumbo loan. For 2027 the Federal Housing Finance Agency raised the baseline limit for a one-unit home to <strong>$855,400</strong>, up $22,650 (2.72%) from $832,750 in 2026. In high-cost areas the ceiling is <strong>$1,283,100</strong> (150% of the baseline). Borrowing more than your county's limit means a jumbo loan.</p>
{tbl(["Property", "2027 baseline limit"], [("1 unit", "$855,400"), ("2 units", "$1,095,250"), ("3 units", "$1,323,900"), ("4 units", "$1,645,350")])}
<p class="hint">Source: Federal Housing Finance Agency announcement of November 24, 2026. Limits apply to loans acquired from January 1, 2027. Payment tables are computed by Numbrik.</p>
""")

# ---------- Pay raise: 2027 salary budget surveys ----------
_raise_rows = [(money(s), money(s * 0.035), money(s * 1.035), money(s * 0.035 / 26, 2), money(s * 0.035 / 2080, 2)) for s in (40000, 50000, 60000, 75000, 90000, 120000)]
add("raise", f"""
<h2 id="average-raise-2027">What is the average raise in 2027?</h2>
<p>US employers' salary surveys put the typical 2027 pay increase budget at about 3.4% to 3.5%. WTW expects US salary increase budgets to average 3.4% in 2027, slightly below the 3.5% actually given in 2026. Payscale's survey expects an average of 3.5% for 2027, up from 3.4% in 2026. Merit raises make up most of that budget, so individual raises vary widely: strong performers and people changing jobs often get more, and some get none.</p>
<h3>What a 3.5% raise is worth</h3>
{tbl(["Current salary", "Raise per year", "New salary", "Per biweekly paycheck", "Per hour (full time)"], _raise_rows)}
<p>Figures are before tax. To see whether a raise keeps up with prices, compare it with inflation over the same year: a raise smaller than inflation is a pay cut in real terms.</p>
<p class="hint">Sources: WTW Salary Budget Planning Report (July 15, 2026); Payscale Salary Budget Survey 2026–2027. Table computed by Numbrik.</p>
""")

# ---------- Working days: 2027 federal holidays and work days by month ----------
def _obs(d):
    return d - timedelta(1) if d.weekday() == 5 else (d + timedelta(1) if d.weekday() == 6 else d)
def _nth(y, m, wd, n):
    d = date(y, m, 1); d += timedelta((wd - d.weekday()) % 7); return d + timedelta(7 * (n - 1))
def _last(y, m, wd):
    d = date(y, m + 1, 1) - timedelta(1) if m < 12 else date(y, 12, 31); return d - timedelta((d.weekday() - wd) % 7)
def fed_holidays(y):
    h = [("New Year's Day", date(y, 1, 1)), ("Martin Luther King Jr. Day", _nth(y, 1, 0, 3)), ("Washington's Birthday (Presidents' Day)", _nth(y, 2, 0, 3)),
         ("Memorial Day", _last(y, 5, 0)), ("Juneteenth", date(y, 6, 19)), ("Independence Day", date(y, 7, 4)), ("Labor Day", _nth(y, 9, 0, 1)),
         ("Columbus Day", _nth(y, 10, 0, 2)), ("Veterans Day", date(y, 11, 11)), ("Thanksgiving Day", _nth(y, 11, 3, 4)), ("Christmas Day", date(y, 12, 25))]
    out = [(n, d, _obs(d)) for n, d in h]
    nxt = _obs(date(y + 1, 1, 1))
    if nxt.year == y: out.append(("New Year's Day 2028 (observed)", date(y + 1, 1, 1), nxt))
    return out
H27 = fed_holidays(2027)
_off = {o for _, _, o in H27 if o.year == 2027}
def _fmt(d): return f"{d:%a}, {d:%b} {d.day}"
_hrows = [(n, _fmt(d) if d.year == 2027 else f"{_fmt(d)}, {d.year}", ("<strong>" + _fmt(o) + "</strong>") if o != d else _fmt(o)) for n, d, o in H27]
_mrows = []
_tw = _th = 0
for m in range(1, 13):
    d = date(2027, m, 1); wd = hol = 0
    while d.month == m:
        if d.weekday() < 5:
            wd += 1
            if d in _off: hol += 1
        d += timedelta(1)
    _tw += wd; _th += hol
    _mrows.append((f"{date(2027, m, 1):%B}", wd, hol, wd - hol, (wd - hol) * 8))
_mrows.append(("<strong>2027 total</strong>", f"<strong>{_tw}</strong>", f"<strong>{_th}</strong>", f"<strong>{_tw - _th}</strong>", f"<strong>{(_tw - _th) * 8:,}</strong>"))
WD27 = _tw - _th
add("workdays", f"""
<h2 id="federal-holidays-2027">2027 federal holidays</h2>
<p>When a federal holiday falls on a Saturday, federal employees get the Friday before off; when it falls on a Sunday, they get the Monday after. In 2027 that moves four days off: Juneteenth, Independence Day, Christmas Day and New Year's Day 2028, which is observed on Friday, December 31, 2027.</p>
{tbl(["Holiday", "Date", "Day off (observed)"], _hrows)}
<h2 id="work-days-by-month-2027">Work days in each month of 2027</h2>
<p>Weekdays are Monday to Friday. Work days subtract the federal holidays observed on a weekday. Hours assume an 8-hour day.</p>
{tbl(["Month", "Weekdays", "Federal holidays", "Work days", "Work hours"], _mrows)}
<p>2027 has {_tw} weekdays and {_th} observed federal holidays, leaving <strong>{WD27} work days</strong> ({WD27*8:,} hours) for someone who gets every federal holiday off. Private employers choose their own holidays, so your count may differ: subtract your paid time off as well.</p>
<p class="hint">Holiday rules: 5 U.S.C. 6103 and the U.S. Office of Personnel Management's rule for holidays falling on a weekend. Counts computed by Numbrik.</p>
""")

# ---------- Compound interest: monthly saving grid ----------
def fv(m, r, y):
    i = r / 100 / 12; n = y * 12
    return m * ((1 + i) ** n - 1) / i
_ci = []
for m in (100, 250, 500):
    for r in (4, 6, 8):
        _ci.append((money(m), f"{r}%", money(fv(m, r, 10)), money(fv(m, r, 20)), money(fv(m, r, 30)), money(m * 360)))
add("compound", f"""
<h2 id="monthly-savings-table">How much monthly saving grows</h2>
<p>Deposits at the end of each month, interest compounded monthly, no starting balance. The last column is what you put in over 30 years; everything above that is interest.</p>
{tbl(["Monthly deposit", "Annual rate", "After 10 years", "After 20 years", "After 30 years", "Deposited in 30 years"], _ci)}
<p>Time matters more than the deposit size: $250 a month at 6% grows to about {money(fv(250,6,30))} in 30 years, more than {money(fv(500,6,20))} from $500 a month over 20 years. Rates here are examples, not predictions; real returns vary and investments can lose value.</p>
<p class="hint">Computed by Numbrik with the future value of an ordinary annuity formula.</p>
""")

# ---------- Auto loan: payment grid ----------
_al = []
for P in (20000, 30000, 40000, 50000):
    for r in (5, 7, 9):
        _al.append((money(P), f"{r}%") + tuple(money(pmt(P, r, t / 12)) for t in (36, 48, 60, 72)) + (money(pmt(P, r, 6) * 72 - P),))
add("autoloan", f"""
<h2 id="car-payment-table">Car payment table</h2>
<p>Monthly payment by amount financed, APR and term. The last column is the total interest on a 72-month loan, which shows how much longer terms cost.</p>
{tbl(["Amount financed", "APR", "36 months", "48 months", "60 months", "72 months", "Interest over 72 months"], _al)}
<p class="hint">Computed by Numbrik with the standard amortization formula. Your APR depends on credit score, lender, loan term and whether the car is new or used.</p>
""")

# ---------- BMI: weight ranges by height ----------
_bmi = []
for inch in range(58, 77, 2):
    lo = 18.5 * inch * inch / 703; hi = 24.9 * inch * inch / 703; ob = 30 * inch * inch / 703
    _bmi.append((f"{inch//12}′{inch%12}″", f"{inch*2.54:.0f} cm", f"{lo:.0f}–{hi:.0f} lb", f"{lo*0.4536:.0f}–{hi*0.4536:.0f} kg", f"{ob:.0f} lb"))
add("bmi", f"""
<h2 id="bmi-chart">BMI chart: healthy weight range by height</h2>
<p>The WHO adult categories are underweight below 18.5, healthy 18.5 to 24.9, overweight 25 to 29.9 and obese 30 or more. This table turns those cut-offs into weights for common heights.</p>
{tbl(["Height", "Height (cm)", "BMI 18.5–24.9 (lb)", "BMI 18.5–24.9 (kg)", "BMI 30 starts at"], _bmi)}
<p>BMI is a screening number, not a diagnosis. It does not separate muscle from fat, and it reads differently for children, older adults and some ethnic groups. Talk to a doctor about what a healthy weight is for you.</p>
<p class="hint">Computed by Numbrik from BMI = 703 × weight (lb) ÷ height (in)², using World Health Organization adult BMI categories.</p>
""")

# ---------- Titles and snippets (Dec 17, 2026) ----------
# Search Console (Sep 15 – Dec 14): "tip calculator" had 1,370 impressions at position 4.1 but 2 clicks, and the
# sales tax page 800 impressions at position 7.8 with none. Snippets now say what the page has that Google's
# own calculator box does not: the new state tables, 2027 figures and worked charts.
from content import BYID as _B
_NEW = {
 "tip": ("Tip Calculator & Bill Splitter – 15%, 18%, 20% Tips | Numbrik",
         "Enter the bill, tap 15%, 18%, 20% or 25%, and see the tip, the total and what each person pays. Plus the 10% trick for tipping in your head."),
 "salestax": ("Sales Tax Calculator + 2026 Sales Tax Rates by State | Numbrik",
              "Add or remove sales tax in one click, then check every state's 2026 combined rate (Tax Foundation data) and what a $100 purchase costs where you live."),
 "salary": ("Hourly to Salary Calculator + 2027 Minimum Wages | Numbrik",
            "Turn an hourly wage into yearly, monthly and weekly pay, or a salary back into hourly. Includes the 16 state minimum wage raises of Jan 1, 2027 as salaries."),
 "raise": ("Pay Raise Calculator vs the 2027 Average Raise | Numbrik",
           "See your new salary and paycheck after a raise, or the raise % between two salaries, and compare it with the 3.4–3.5% average raise planned for 2027."),
 "loan": ("Mortgage Calculator with PMI, Taxes & 2027 Limits | Numbrik",
          "Monthly mortgage payment with property tax, insurance, PMI and HOA, plus 15- and 30-year payment tables and the 2027 conforming loan limit of $855,400."),
 "autoloan": ("Car Payment Calculator with Tax, Fees & Table | Numbrik",
              "Monthly car payment with sales tax, fees, down payment and trade-in, plus a table of payments for $20k–$50k loans at 5–9% APR over 36 to 72 months."),
 "compound": ("Compound Interest Calculator with Monthly Deposits | Numbrik",
              "See what monthly saving grows to, with a year-by-year table and a quick chart of $100, $250 and $500 a month at 4%, 6% and 8% over 10, 20 and 30 years."),
 "workdays": ("How Many Working Days in 2027? 249 Work Days by Month | Numbrik",
              "2027 has 261 weekdays and 249 work days after 12 observed federal holidays. See work days and hours for every month, or count any year with your PTO."),
 "bmi": ("BMI Calculator + Healthy Weight Chart by Height | Numbrik",
         "Calculate your BMI in pounds and inches or kg and cm, then see the healthy weight range for every height from 4′10″ to 6′4″ on a WHO-based chart."),
}
for _k, (_t, _m) in _NEW.items():
    _B[_k]["title"] = _t; _B[_k]["meta"] = _m
