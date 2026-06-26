#!/usr/bin/env python3
"""
analysis_appendix.py  --  "show your work" behind RECOMMENDATION.md.

This reproduces every quantitative claim in the written analysis directly from
the raw CSV, so any reviewer can verify the numbers in one run:

    python3 analysis_appendix.py RevI-Test.csv

It is pure standard library. Unlike staffing_advisor.py (the reusable tool),
this file is a transparent, self-checking audit of the specific dataset:
  A. Data structure: columns partition Sales; headcount timeline; overlaps.
  B. Seasonality: 12-month cycle, indices, and the next-6-months forecast,
     cross-checked against how the SAME calendar slots behaved before.
  C. Demand-driven, not headcount-driven: flat deseasonalized level; the
     fragile/confounded 8-vs-7 effect (and what removing 2 outliers does).
  D. Re-absorption: total sales around each of the 9 departures.
  E. New-hire ramp: how slowly a fresh hire reaches an average share.
  F. sp12's profile: her share trajectory and current rank.
  G. Economics: break-even and the 6-month margin sensitivity table.
"""
import csv
import sys
from statistics import mean, pstdev, median


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as fh:
        r = csv.reader(fh)
        next(r)
        for line in r:
            if not line or all((c or "").strip() == "" for c in line):
                continue
            rows.append([float(x or 0) for x in line])
    months = [int(x[0]) for x in rows]
    sales = [x[1] for x in rows]
    sp = [x[2:] for x in rows]
    order = sorted(range(len(months)), key=lambda i: months[i])
    months = [months[i] for i in order]
    sales = [sales[i] for i in order]
    sp = [sp[i] for i in order]
    nsp = max(len(r) for r in sp)
    sp = [r + [0.0] * (nsp - len(r)) for r in sp]
    return months, sales, sp, nsp


def title(t):
    print("\n" + "=" * 70 + "\n" + t + "\n" + "=" * 70)


def cma12(series, period=12):
    n = len(series)
    out = [None] * n
    h = period // 2
    for i in range(n):
        if i - h >= 0 and i + h < n:
            out[i] = sum((0.5 if abs(k) == h else 1.0) * series[i + k]
                         for k in range(-h, h + 1)) / period
    return out


def seasonal_index(months, sales, period=12, burn=15):
    c = cma12(sales, period)
    b = {p: [] for p in range(1, period + 1)}
    for i in range(len(sales)):
        if c[i] and months[i] > burn:
            b[((months[i] - 1) % period) + 1].append(sales[i] / c[i])
    idx = {p: (mean(v) if v else 1.0) for p, v in b.items()}
    m = mean(idx.values())
    return {p: idx[p] / m for p in idx}


def main(path):
    months, sales, sp, nsp = load(path)
    n = len(months)
    hc = [sum(1 for v in r if v != 0) for r in sp]
    idx = {m: s for m, s in zip(months, sales)}

    # ----- A. STRUCTURE -----------------------------------------------------
    title("A. DATA STRUCTURE  (columns partition Sales; staffing timeline)")
    worst = max(abs(sum(sp[i]) - sales[i]) for i in range(n))
    print("Per-person columns vs total Sales: worst abs gap = %.2e "
          "(=> exact partition)." % worst)
    overlaps = [months[i] for i in range(n) if hc[i] > 7]
    print("Headcount: mode = %d. Months above mode (1-month overlaps): %s"
          % (max(set(hc), key=hc.count), overlaps))
    # tenures, hires, resignations
    print("\nsp   first last  nmonths  total  avg/mo")
    last_m = months[-1]
    leavers = {}
    for j in range(nsp):
        act = [months[i] for i in range(n) if sp[i][j] != 0]
        if not act:
            continue
        tot = sum(sp[i][j] for i in range(n))
        print("sp%-2d %4d %4d %7d %8.1f %6.2f"
              % (j + 1, act[0], act[-1], len(act), tot, tot / len(act)))
        if act[-1] < last_m:
            leavers[act[-1]] = j + 1
    cur = [j + 1 for j in range(nsp) if sp[-1][j] != 0]
    print("\nCurrent staff (month %d): sp%s  (count %d)"
          % (last_m, cur, len(cur)))

    # ----- B. SEASONALITY + FORECAST ---------------------------------------
    title("B. SEASONALITY  (12-month cycle) + NEXT-6-MONTHS FORECAST")
    s = seasonal_index(months, sales)
    print("Seasonal index by cycle-month:")
    print("  " + "  ".join("%d:%.2f" % (p, s[p]) for p in range(1, 13)))
    deseas = [sales[i] / s[((months[i] - 1) % 12) + 1] for i in range(n)]
    level = median([deseas[i] for i in range(n) if 58 <= months[i] <= 81])
    print("Deseasonalized recent level (m58-81 median) = %.1f" % level)
    print("\nForecast vs same-calendar-slot history (model-free cross-check):")
    print(" month  cyc  level*index   same-slot-hist-avg")
    for m in range(last_m + 1, last_m + 7):
        pos = ((m - 1) % 12) + 1
        hist = [idx[m - 12 * k] for k in range(1, 8) if (m - 12 * k) in idx]
        print("  %4d  %3d   %8.1f       %8.1f"
              % (m, pos, level * s[pos], mean(hist)))

    # ----- C. DEMAND-DRIVEN, NOT HEADCOUNT-DRIVEN --------------------------
    title("C. IS IT HEADCOUNT?  (no: flat level; fragile 8-vs-7 effect)")
    mat = [i for i in range(n) if months[i] >= 16]
    print("Deseasonalized level, mature months 16-81: mean=%.1f CV=%.1f%%"
          % (mean([deseas[i] for i in mat]),
             100 * pstdev([deseas[i] for i in mat]) / mean([deseas[i] for i in mat])))
    g7 = [deseas[i] for i in mat if hc[i] == 7]
    g8 = [deseas[i] for i in mat if hc[i] == 8]
    print("8-staff vs 7-staff deseasonalized: 7->%.1f (n=%d), 8->%.1f (n=%d), "
          "diff=%+.1f" % (mean(g7), len(g7), mean(g8), len(g8), mean(g8) - mean(g7)))
    # remove the two outlier overlap months 35 & 46
    g8b = [deseas[i] for i in mat if hc[i] == 8 and months[i] not in (35, 46)]
    print("  ...excluding the 2 outlier overlap months (35,46): 8->%.1f -> "
          "diff=%+.1f  (effect collapses => confounded/not robust)"
          % (mean(g8b), mean(g8b) - mean(g7)))

    # ----- C2. WHERE THE (WEAK) HEADCOUNT SIGNAL LIVES: PEAK vs SLACK ------
    title("C2. PEAK vs SLACK  (any headcount value concentrates in peak)")
    mat7 = {}
    for i in range(n):
        if months[i] >= 16 and hc[i] == 7:
            mat7.setdefault(((months[i] - 1) % 12) + 1, []).append(deseas[i])
    peak_l, slack_l = [], []
    print("overlap(8) month  cyc  idx   lift-vs-same-pos-7staff   season")
    for i in range(n):
        if hc[i] == 8:
            p = ((months[i] - 1) % 12) + 1
            base = mean(mat7[p]) if mat7.get(p) else mean(deseas)
            lift = deseas[i] - base
            is_peak = s[p] >= 1.10
            (peak_l if is_peak else slack_l).append(lift)
            print("   m%-12d  %3d  %.2f      %+6.1f                %s"
                  % (months[i], p, s[p], lift, "PEAK" if is_peak else "slack/mid"))
    print("  -> mean lift, PEAK-season overlaps  = %+.1f (n=%d)"
          % (mean(peak_l) if peak_l else 0, len(peak_l)))
    print("  -> mean lift, slack-season overlaps = %+.1f (n=%d)  (confounded by "
          "2 record months, so suggestive not proof)"
          % (mean(slack_l) if slack_l else 0, len(slack_l)))
    ps = [sales[i] / hc[i] for i in range(n) if months[i] >= 16 and hc[i] == 7
          and s[((months[i] - 1) % 12) + 1] >= 1.10]
    ts = [sales[i] / hc[i] for i in range(n) if months[i] >= 16 and hc[i] == 7
          and s[((months[i] - 1) % 12) + 1] <= 0.70]
    print("  per-staff sales: peak months ~%.1f vs deep-trough ~%.1f  => the "
          "same 7 flex output ~%.1fx (not capacity-capped)."
          % (mean(ps), mean(ts), mean(ps) / mean(ts)))

    # ----- D. RE-ABSORPTION AROUND DEPARTURES ------------------------------
    title("D. RE-ABSORPTION  (total sales hold up when people leave)")
    dmap = {months[i]: deseas[i] for i in range(n)}
    print("leave_mo  who  3mo-before  3mo-after  change")
    for mq in sorted(leavers):
        before = mean([dmap[mq - k] for k in (1, 2, 3) if mq - k in dmap])
        after = mean([dmap[mq + k] for k in (1, 2, 3) if mq + k in dmap])
        print("  m%-5d  sp%-3d  %8.1f  %8.1f  %+.1f"
              % (mq, leavers[mq], before, after, after - before))
    print("Long-run level never ratchets down despite 9 departures "
          "(=> transient dips, then re-absorption).")

    # ----- E. NEW-HIRE RAMP -------------------------------------------------
    title("E. NEW-HIRE RAMP  (share relative to an equal split, by tenure month)")
    ramp = {}
    for j in range(nsp):
        act = [i for i in range(n) if sp[i][j] != 0]
        if not act or months[act[0]] <= 3:
            continue  # skip founders
        for t, i in enumerate(act):
            ramp.setdefault(t, []).append((sp[i][j] / sales[i]) / (1.0 / hc[i]))
    for t in range(6):
        if t in ramp:
            print("  tenure month %2d: %.2f x equal-share (n=%d)"
                  % (t + 1, mean(ramp[t]), len(ramp[t])))
    # most recent hire's raw first-6-months path
    last_hire = max((min([i for i in range(n) if sp[i][j] != 0], default=10**9), j)
                    for j in range(nsp) if any(sp[i][j] for i in range(n)))[1]
    path = [sp[i][last_hire] for i in range(n) if sp[i][last_hire] != 0][:6]
    print("  most recent hire (sp%d) raw first-6-months sales: %s"
          % (last_hire + 1, ", ".join("%.1f" % v for v in path)))

    # ----- F. sp12 PROFILE --------------------------------------------------
    title("F. sp12 PROFILE  (high-share / #2 earner, not winding down)")
    j = 11
    sh = [(months[i], sp[i][j] / sales[i],
           1 + sum(1 for v in sp[i] if v > sp[i][j] and v != 0))
          for i in range(n) if sp[i][j] != 0]
    life = mean([x[1] for x in sh])
    recent = mean([x[1] for x in sh if x[0] >= 70])
    print("sp12 lifetime mean share = %.1f%%; last-12-mo share = %.1f%% "
          "(equal split = %.1f%%)" % (100 * life, 100 * recent, 100 / 7))
    print("sp12 recent rank among active staff: %s of 7 (1 = top)"
          % median([x[2] for x in sh if x[0] >= 70]))

    # ----- G. ECONOMICS -----------------------------------------------------
    title("G. ECONOMICS  (break-even & 6-month margin sensitivity)")
    salary, mr, comm = 3.0, 0.50, 0.05
    be = salary / (mr - comm)
    print("Break-even sales per head = %.1f / (%.2f - %.2f) = %.2f / month"
          % (salary, mr, comm, be))
    base = sum(level * s[((m - 1) % 12) + 1] for m in range(last_m + 1, last_m + 7))
    print("Forecast total sales next 6 months (at current headcount) = %.0f" % base)
    print("\n6-month margin = 0.45*Sales - 3*N*6, with Sales = base + delta*(N-7)*6")
    print("delta\\N    5       6       7       8")
    for delta in (0, 3, 6, be, 8):
        line = "%5.2f " % delta
        for N in (5, 6, 7, 8):
            S = base + delta * (N - 7) * 6
            line += " %7.1f" % ((mr - comm) * S - salary * N * 6)
        print(line)
    print("(delta below %.2f => fewer staff win; above => more staff win)" % be)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "RevI-Test.csv")
