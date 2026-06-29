# Staffing Advisor

A tiny, dependency-free tool that reads a monthly **sales-by-salesperson** CSV and
tells a shop owner how many sales staff to keep — and whether to replace someone
who resigns — by maximising expected gross margin.

It was built for one store's question ("my salesperson sp12 resigned — do I
replace her, and do I keep going to 8 staff during notice periods?") but works
for **any** shop whose data has the same columns.

---

## 1. What the script does?

Given a CSV like `RevI-Test.csv`:

```
Month, Sales, sale sp1, sale sp2, ... , sale spK
1, 23.10, 7.23, 6.34, 9.53, 0, 0, ...
```

(`Sales` = the store's total that month; each `sale spN` = that person's
contribution; `0` = not employed that month), it:

1. **Validates** the data (the per-person columns should sum to total `Sales`).
2. **Rebuilds the staffing timeline** — who was hired/when, who resigned,
   headcount each month, and the months you ran "one over" (hire/resignation
   overlaps).
3. **Decomposes sales** into `store-maturity-level × seasonal-index × noise`,
   auto-detecting the seasonal cycle (≈ 12 months for an annual retail pattern).
4. **Estimates the *marginal* sales of one extra salesperson** and compares it to
   the **break-even** a head must clear to pay for its own salary + commission.
5. **Forecasts the next 6 months** and computes expected gross margin if you run
   **one fewer / the same / one more** head.
6. Prints a **plain-English recommendation** plus better staffing rules of thumb.

The economic model (all overridable):

```
monthly gross margin = margin_rate*Sales − salary*headcount − commission*Sales
break-even sales per extra head = salary / (margin_rate − commission)
```

---

## 2. How to run it

No installation, no libraries — just Python 3 (3.6+):

```bash
python3 staffing_advisor.py RevI-Test.csv
```

Upload a new month of data and re-run any time. Other shop owners point it at
their own file:

```bash
python3 staffing_advisor.py my_store.csv
```

### Options (defaults match the assignment)

| Flag               | Default | Meaning                                            |
|--------------------|---------|----------------------------------------------------|
| `--salary`         | `3`     | fully-loaded cost per salesperson per month        |
| `--margin-rate`    | `0.50`  | gross margin as a fraction of sales                |
| `--commission`     | `0.05`  | commission as a fraction of sales                  |
| `--horizon`        | `6`     | forecast / decision window in months               |
| `--season-period`  | `0`     | seasonal cycle length; `0` = auto-detect (~12)     |

Example — a shop with different economics and a 3-month horizon:

```bash
python3 staffing_advisor.py my_store.csv --salary 2.5 --commission 0.04 --horizon 3
```

---

## 3. How to read the output

The report has five sections:

1. **Current staffing** — headcount now, who's active, and the overlap months.
2. **What drives sales** — the seasonal swing and the (flat) maturity level. The
   punchline: sales move with *season and store maturity*, not headcount.
3. **Marginal value of one salesperson** — the estimated extra sales per head vs.
   the break-even. If the head is *below* break-even, extra staff lose money.
4. **Next-6-months forecast & economics** — expected sales and the margin for
   one-fewer / same / one-more head.
5. **Recommendation** — replace-or-not, overlap-or-not, and better rules of thumb.

See **RECOMMENDATION.md** for the full written analysis of `RevI-Test.csv`.

### Want to see the working?

`analysis_appendix.py` reproduces every number cited in `RECOMMENDATION.md`
directly from the raw CSV — the partition check, staffing timeline, seasonal
indices, the (fragile) headcount effect, the customer re-absorption test around
each departure, the new-hire ramp, sp12's profile, and the margin sensitivity
table:

```bash
python3 analysis_appendix.py RevI-Test.csv
```

---

## 4. Assumptions & limits (read these)

- A `0` means "not employed that month" (verified: no salesperson has a gap in
  the middle of their tenure).
- The per-person columns are assumed to *partition* total sales; the script warns
  if they don't (your data may then mean something different).
- The marginal-value estimate needs the data to contain **some** variation in
  headcount. If you always ran exactly the same number of staff, the data cannot
  measure a head's value and the script says so.
- The tool optimises the **stated margin formula**. It cannot see the *service-
  capacity floor* (the minimum staff needed to physically serve peak-season
  footfall) because well-run stores rarely understaff enough to reveal it — treat
  that as the key judgement call the numbers can't make for you.
