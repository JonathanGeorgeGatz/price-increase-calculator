#!/usr/bin/env python3
"""
ref_price.py - INDEPENDENT reference implementation of the price-increase maths.

Deliberately uses a DIFFERENT method from the shipped JavaScript:

  - the JS solves break-even with a closed-form expression
  - this file does NOT use any break-even formula at all. It answers the
    question the way a person with a calculator and a lot of patience would:

      * BRUTE SEARCH for the integer answer: try losing 0 customers, then 1,
        then 2 ... and keep the largest number where you are still at least as
        profitable as you are today.
      * BISECTION for the continuous answer: profit is monotonic in the
        fraction lost, so bisect on [0,1] until the profit difference is zero
        to within 1e-12.

If the two disagree anywhere, one of them is wrong. That is the point.
"""
import json
import sys

RISES = [3, 5, 8, 10, 12, 15, 20]


def r2(x):
    # match the browser: round-half-away-from-zero at 2dp, epsilon-nudged
    return round(x + 1e-12, 2)


def r6(x):
    return round(x + 1e-12, 6)


def raise_price(price, rise_pct):
    """Money-exact price rise in whole cents, half up. Mirrors the tool exactly."""
    import math
    cents = round(price * 100)
    return math.floor(cents * (100 + rise_pct) / 100 + 0.5) / 100


def profit_at(kept, new_margin, fixed):
    """Profit if `kept` customers remain, each contributing `new_margin`."""
    return kept * new_margin - fixed


def breakeven_count_bruteforce(n, new_margin, fixed, today_profit):
    """Largest whole number of customers you can lose and still match today.

    Undefined when a customer still costs more than they pay after the rise:
    losing them makes you MORE money, so "how many can I afford to lose" has
    no useful answer. Say so instead of printing a true but useless number.
    """
    if new_margin <= 0:
        return None
    best = 0
    for lost in range(0, n + 1):
        if profit_at(n - lost, new_margin, fixed) >= today_profit - 1e-9:
            best = lost
        else:
            break
    return best


def breakeven_frac_bisect(n, new_margin, fixed, today_profit):
    """Continuous break-even fraction, by bisection. No formula."""
    if n <= 0:
        return 0.0

    def f(c):
        return profit_at(n * (1.0 - c), new_margin, fixed) - today_profit

    if new_margin <= 0:
        return None

    lo, hi = 0.0, 1.0
    if f(lo) < 0:          # even losing nobody is worse -> no headroom
        return 0.0
    if f(hi) >= 0:         # you could lose everyone -> capped at 1
        return 1.0
    for _ in range(200):
        mid = (lo + hi) / 2.0
        if f(mid) >= 0:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2.0


def analyze(state):
    n = int(state["customers"])
    price = float(state["price"])
    var_cost = float(state["varCost"])
    fixed = float(state["fixedCost"])

    margin = r2(price - var_cost)
    revenue = r2(n * price)
    contribution = r2(n * margin)
    today_profit = r2(n * margin - fixed)

    base = {
        "customers": n,
        "price": r2(price),
        "varCost": r2(var_cost),
        "fixedCost": r2(fixed),
        "marginPerCustomer": margin,
        "revenue": revenue,
        "contribution": contribution,
        "profit": today_profit,
        "marginPct": r6(today_profit / revenue) if revenue > 0 else 0,
    }

    rows = []
    for rise in RISES:
        new_price = raise_price(price, rise)
        new_margin = r2(new_price - var_cost)
        delta = r2(new_price - price)

        frac = breakeven_frac_bisect(n, new_margin, fixed, today_profit)
        if frac is not None:
            frac = r6(min(1.0, max(0.0, frac)))
        count = breakeven_count_bruteforce(n, new_margin, fixed, today_profit)

        rows.append({
            "rise": rise,
            "newPrice": new_price,
            "newMargin": new_margin,
            "delta": delta,
            "profitNoChurn": r2(n * new_margin - fixed),
            "gainNoChurn": r2(n * new_margin - fixed - today_profit),
            "breakEvenFrac": frac,
            "breakEvenCount": count,
        })

    pick_rise = int(state.get("pickRise", 0) or 0)
    lose = max(0, int(state.get("expectedLoss", 0) or 0))
    picked = None
    match = [r for r in rows if r["rise"] == pick_rise]
    if match:
        pr = match[0]
        kept = max(0, n - lose)
        profit_after = r2(kept * pr["newMargin"] - fixed)
        picked = {
            "rise": pick_rise,
            "newPrice": pr["newPrice"],
            "newMargin": pr["newMargin"],
            "lose": lose,
            "kept": kept,
            "profitAfter": profit_after,
            "changeVsToday": r2(profit_after - today_profit),
            "breakEvenCount": pr["breakEvenCount"],
            "breakEvenFrac": pr["breakEvenFrac"],
            "safe": (lose <= pr["breakEvenCount"]) if pr["breakEvenCount"] is not None else None,
            "headroom": (pr["breakEvenCount"] - lose) if pr["breakEvenCount"] is not None else None,
        }

    return {"base": base, "rows": rows, "picked": picked}


if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "state.json"
    out = sys.argv[2] if len(sys.argv) > 2 else "expected.json"
    base_state = json.load(open(src))
    scenarios = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else [{}]
    results = {}
    for sc in scenarios:
        st = json.loads(json.dumps(base_state))
        st.update(sc)
        g = lambda x: "%.10g" % float(x)
        key = "n%s_p%s_v%s_f%s_r%s_l%s" % (
            g(st["customers"]), g(st["price"]), g(st["varCost"]),
            g(st["fixedCost"]), g(st.get("pickRise", 0)), g(st.get("expectedLoss", 0)))
        results[key] = analyze(st)
    json.dump(results, open(out, "w"), indent=2)
    print("wrote", out, "with", len(results), "scenario(s)")
