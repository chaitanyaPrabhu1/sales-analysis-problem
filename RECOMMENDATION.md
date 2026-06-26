# Should you replace sp12? — Analysis & Recommendation

**Store:** branded-clothing, mall, Bangalore · 81 months of data
**Questions:** (1) sp12 resigned — replace her? (2) Keep going to 8 staff during notice periods?
**Objective:** maximise expected gross margin over the next 6 months, where
> `monthly margin = 0.50·Sales − 3·(staff) − 0.05·Sales = 0.45·Sales − 3·(staff)`

---

## Bottom line

**Recommendation in one line:** *Yes, replace sp12 now and hold 7 through the three peak months ahead — but do it as a deliberate, risk-managed choice, not the old "always 7" reflex; use a short handover (not a full padded month); and then test whether you actually need a 7th once the peak passes.*

Three findings drive this:

1. **Your sales are set by the calendar and the store's maturity — not by your headcount.** Headcount has been 7 for six years, yet sales swing **2.2× across the year** and have been flat since the store matured (~month 13). The months you ran 8 produced **no reliable extra sales**.
2. **A salesperson only "pays for themselves" in net-new sales if they add > 6.67/month** (= 3 ÷ (0.50 − 0.05)). The data cannot show a marginal head reliably clearing that bar — so on *revenue* grounds a 7th/8th head is, at best, a wash.
3. **When someone leaves, the team absorbs their customers** — you've lost 9 people (including your *best-ever* seller) and total sales never permanently fell. So the reason to replace sp12 is **not** "she sells ₹19/month"; it's narrower and real: **service coverage for the peak + smoothing her exit**.

| # | Action | Why | Confidence |
|---|--------|-----|-----------|
| **1** | **Replace sp12 now; hold 7 through months 82–84** (your seasonal peak). Use a **short handover**, not a full padded overlap month. | The data's *only* sign of a positive headcount effect is in peak months (the extra head "added" ~+17 in peak overlaps vs ~0 in slack); plus asymmetric risk (understaffing the peak loses sales you'll never see; overstaffing costs a known ~3/head) and a high-share exit's transient dip that a brief handover blunts. | Medium–High |
| **2** | **Kill the *automatic* "go to 8 during every notice."** Make the overlap **conditional**: a brief handover only for a high-share / hard-to-cover leaver; skip it otherwise. **Never carry a standing 8th head.** | A permanent 8th head's sales effect cannot be shown to clear break-even; the overlap only earns its keep by transferring a key person's customers, not by selling. | High |
| **3** | **Retire "always keep 7." Adopt a marginal-value rule + a lean test + seasonal flexing.** After the peak, trial running at 6 (even 5) to find your true floor. | Long-run, a 7th head barely pays for itself, and you've *never* tested below 7 — so "7 is optimal" is an untested habit, not a fact. | High |

The honest limit, stated up front: **you have run at essentially one headcount (7 in 70 of 81 months, 8 in 9, and 6 in *zero*).** No analysis can *prove* 6 vs 7 — that part is judgement. So I recommend the safe choice now (keep 7 into the peak) and *learning* the answer cheaply afterwards, rather than gambling during your best months.

---

## The trap (why the naive answer is wrong, in both directions)

The tempting reasoning: *"sp12 sells ~₹19/month and is my #2 earner, so losing her costs ~₹19 × 6 ≈ ₹114 over six months — obviously replace her."*

**That number is wrong, and it's the single biggest mistake to make with this data.**

The per-salesperson columns are an **accounting split of one pool of demand**, not nine independent sales engines. They sum *exactly* to total Sales every month because they *are* slices of the same pie. Proof that a slice isn't "owned" by the person:

- Over six years you lost **9 salespeople** — including **sp7, your all-time best seller**. After each exit, total sales dipped for a month or two and then **fully recovered to the same ~108 level**. Customers didn't leave with the salesperson.
- New hires ramp *slowly* — averaged over your 9 replacement hires, a newcomer does only **36% of an equal share in month 1, 50% by month 3, ~61% by month 6** (and ~75% only after a full year). Your most recent hire (sp16) is still earning ~6–10/month against a veteran's ~15–22 — yet adding rookies never lifted total sales. Their "sales" came out of colleagues' shares.

So the right question is **not** "how much does sp12 sell?" but **"how much would the store's *total* sales fall if she's gone?"** — and the answer is **a temporary dip, then re-absorption**, *not* her full ₹19.

**The flip side (don't over-correct):** that same evidence means a *replacement* doesn't add ₹19 of net-new sales either — so don't justify replacing her with "the 7th head generates ₹19." The honest case for keeping 7 is **risk management** (peak coverage + a smoother transition), not revenue. Those are different arguments, and only the risk one survives scrutiny.

---

## Step-by-step logic

### 1. What the data is

- Each `sale spN` is that person's slice of the month; the slices **sum exactly to total Sales** (verified to 5e-8). "Sales" is the pie.
- **Headcount was 7 every mature month, except 9 one-month spikes to 8** (months 20, 30, 35, 38, 46, 57, 62, 66, 76) — each is your hire-one-month-early overlap.
- **sp12 was herself the replacement** you hired in month 46 when sp3 resigned. Over 36 months she ramped from a 5% to a **~19% share — now your #2 earner** (partly because your team is currently rookie-heavy: 4 of 7 hired in the last 24 months). Her low month-81 figure (13.3) is just a deep-trough month, not winding-down.
- A `0` always means "not employed" (no salesperson has a gap mid-tenure).

### 2. Sales = store-maturity × season × noise

- **Maturity:** sales ramped for ~12 months, then **plateaued at a deseasonalised ~108** and have been flat since (no significant trend). There is no growth you must staff up for.
- **Season (annual, 12-month cycle), a 2.2× swing:**

  | cycle-month | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
  |---|---|---|---|---|---|---|---|---|---|---|---|---|
  | index | 1.06 | 0.84 | **0.54** | 1.15 | 1.16 | 0.89 | 1.20 | 1.03 | **0.60** | **1.20** | 1.18 | 1.16 |

This matters because the **next 6 months (82–87) are front-loaded with your busiest months and end in your deepest trough.** Verified directly from how the *same calendar slots* behaved in prior years (no model needed):

| month | 82 | 83 | 84 | 85 | 86 | 87 |
|---|---|---|---|---|---|---|
| same-slot history (avg) | **127** | **125** | **124** | 114 | 91 | **59** |
| forecast (level×index) | ~130 | ~128 | ~126 | ~116 | ~92 | ~59 |

Both methods agree (±~10): **three strong months (~120–130), then a slide into a deep trough (~59) at month 87.** *This is the crux of the timing:* your coverage need is highest in months 82–84 and lowest at the very end — exactly when sp12's notice lands.

### 3. Does headcount drive sales? No.

- **Flat level despite churn:** ~108 for six years through 9 hires and 9 resignations.
- **8-staff ≈ 7-staff:** the effect is **so confounded by seasonal timing and two outlier months (35, 46) that it can't be cleanly estimated** — point estimates swing from roughly −6 to +9 depending on method, and *no* method robustly shows the 8th head clearing the 6.67 break-even. Translation: a standing 8th head does not pay.
- **…but the hint of value is *seasonal*.** Splitting the 9 overlap months by season, the extra head "added" **~+17 in the 3 peak-season overlaps** (driven by two record months) versus **~0 in the 6 slack-season ones**. This is confounded (I can't separate the 8th head from high demand) so it's a *hint, not proof* — but it points one way: **whatever value a marginal head has shows up in the peak, never in the trough.** It's modest, though: the *same* 7-person team's **per-staff output swings ~2× across the year** (~9 in the deep trough to ~18 in peak), so 7 are clearly not capacity-capped.
- **Re-absorption** (see "the trap"): exits cause only temporary dips, and even the top earner's exit didn't permanently lower sales. A high-share exit (like sp12's) causes a *deeper* transient dip than a low-share one — which is the one genuine reason a brief handover has value.
- **Net:** in the deep-trough months (cycle-months 3 and 9), per-staff sales roughly **halves** (~8.5 vs ~18 in peak) and extra heads add nothing — you are over-staffed there. In the peak, a head might just earn its keep. So the right policy is **seasonal**, not a fixed number.

### 4. The economics

- **Break-even per head** = 3 ÷ (0.50 − 0.05) = **6.67 in net-new sales/month.**
- **A marginal head cannot be shown to clear it.** Its long-run causal contribution to *total* sales is near zero (demand is the cap), so on revenue alone, 6 ≈ 7 ≈ 8.
- **What's actually at stake financially:** dropping one head saves its salary (3/month = **₹18 over six months**). How much sales you lose in return depends entirely on re-absorption:

  | if the head's net-new sales are… | running at 6 vs 7, over 6 months |
  |---|---|
  | ~0 (full re-absorption — what the churn evidence suggests) | **≈ +₹18** (~10% of margin) — running lean wins clearly |
  | ~6 (the tool's noisy point estimate) | ≈ +₹2 — a wash |
  | > 6.67 (break-even) | negative — keep the head |

  So the *upside* of running lean is real (up to ~₹18, ~₹36/yr), **but it is an untested extrapolation** (you've never run 6) **and it is offset, right now, by sp12's transition dip and the peak-season service risk.** Net during the peak: small and downside-skewed. Net in the trough: clearly positive. **That is exactly why the plan is "keep 7 through the peak, then test 6 in the trough" — it banks the saving when it's safe to.**

### 5. The lever you didn't ask about

In your formula, the kept-margin on sales over six months is `0.45 × ~650 ≈ ₹290`, while total labour is only `~₹126–144`. One head is worth ~₹18 over six months; a **5% lift in Sales is worth ~₹15** — comparable to a whole head, but with **no ceiling and no service-risk downside.** Headcount is a real lever (~10% of margin), but it is a *bounded, two-sided* one; **Sales is the unbounded, one-sided lever.** So give at least equal management attention to demand — peak-season execution, conversion, festival/wedding stocking, merchandising — and don't let the headcount question crowd it out.

---

## Recommendation, concretely

**(1) Replace sp12, hold 7 through the peak (months 82–84), with a short handover.**
Her notice lands right before your three biggest months, she's a high-share earner (so her exit dip is real but temporary). Keeping the 7th seat *forgoes* up to ~₹18 of six-month savings — but that's a price worth paying *now*, against the asymmetric risk of understaffing a peak you can't re-run, plus the transition dip a high-share exit causes. You recover that saving later by testing lean in the trough (step 3). A **few days–two weeks of handover** transfers her regulars and blunts the dip — you do **not** need to carry a fully padded extra salaried month.

**(2) Stop the automatic overlap; make it conditional.**
Going to 8 for *every* departure is not justified — the 8th head's sales never clearly cover its cost. Keep a brief handover **only** for a high-share or hard-to-cover leaver (where smoothing the transition is worth it); for an easily-covered role, time the hire to start as the leaver departs and **save the ~3**. Never run a standing headcount of 8.

**(3) Then test the thing you've never tested — in the trough, where the data says heads add nothing.**
"Always 7" is an untested habit. The deep-trough months (cycle-months 3 and 9 — your months 86–87 next, then 92–93, etc.) are where per-staff sales halve and extra heads demonstrably add ~0. So that is exactly where to **trial running at 6 (even 5)** and watch sales against the forecast. If you hold ~forecast, you've *proven* it works — bank ~3/month/head and standardise leaner trough-staffing (e.g. schedule staff leave into those months). The information is worth more than the small margin at stake, and the downside of testing in a trough is minimal. Keep the full team for the *peaks*, where any headcount value concentrates.

### Better rules of thumb (replacing "always 7" and "always 8 during notice")

1. **Marginal-value rule, not a magic number:** keep/add the Nth person only if you believe they add **> 6.67 in sales/month** (re-derive as `salary ÷ (margin − commission)` when costs change).
2. **Conditional handover, not automatic overlap:** brief handover for key/high-share leavers; otherwise no paid overlap. Never a standing 8th head.
3. **Flex with the season:** demand is 2.2× higher at peak than trough. Carry a lean permanent core; add **temporary/part-time** help for the 3 peak months; schedule staff leave into the troughs (cycle-months 3 and 9).
4. **Protect and grow Sales** — a head and a 5% sales lift are worth about the same (~₹15–18 over six months), but Sales has no ceiling and no service-risk downside, so it deserves at least equal attention.
5. **Minimise churn / keep veterans** — rookies take a year to ramp; your recent softening tracks a rookie-heavy team.
6. **Re-run monthly:** upload each new month to `staffing_advisor.py`; the recommendation updates with your data.

---

## Assumptions

1. **Units are arbitrary/normalised** (Sales ≈ 100, salary = 3). All recommendations depend only on *ratios*, so the currency unit doesn't change them.
2. **`0` = not employed that month** (verified: no mid-tenure gaps).
3. **Commission is 5% of sales** (per-person or total — it sums to the same 5% of total Sales).
4. **Salary 3 is the fully-loaded monthly cost** of a salesperson (the model excludes one-off hiring/training cash costs, which, if large, make replacing *less* attractive and reinforce running lean).
5. **Customers are loyal to the store/brand, not the individual**, so a leaver's customers are re-absorbed — *over a few months*, not instantly. Supported by the flat level through 9 departures. The transient dip is larger for high-share leavers, hence the handover.
6. **A service-capacity floor exists but is unobserved** (you never ran below 7). This is the one judgement the numbers can't make — hence "test it in the trough."
7. **The seasonal pattern is stable**; the next 6 months are 82–87, no modelled shocks.
8. **Resignations come with ~1 month notice** (consistent with your overlap pattern), so a handover is feasible.

---

*Full reproducible analysis and a reusable tool are in `staffing_advisor.py` (`python3 staffing_advisor.py RevI-Test.csv`); see `README.md`. Every quantitative claim above was independently re-derived from the raw CSV and adversarially stress-tested; figures are stated as data-grounded ranges where the data is genuinely uncertain.*
