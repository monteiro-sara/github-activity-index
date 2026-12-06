"""Contribution–Activity Index (CAI)."""
import argparse
import csv
import json
from datetime import date, timedelta
from math import sqrt

def metrics(contributions: int, active_days: int, days: int) -> dict:
    c, d, t = contributions, active_days, days
    if any(type(x) is not int for x in (c,d,t)) or not (t > 0 and 0 <= d <= min(c,t)) or (c > 0 and d == 0):
        raise ValueError("Require integer T > 0, 0 <= D <= min(C,T), and D > 0 when C > 0.")
    return dict(contributions=c, active_days=d, days=t, coverage=d/t,
                intensity=c/d if d else None, calendar_rate=c/t,
                cai=sqrt(c*d), normalized_cai=sqrt(c*d)/t)

def from_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = [(date.fromisoformat(r["date"]), int(r["contributions"])) for r in csv.DictReader(f)]
    if not rows or any(n < 0 for _,n in rows):
        raise ValueError("Expected nonempty daily counts, all nonnegative.")
    rows.sort()
    if any(b[0]-a[0] != timedelta(days=1) for a,b in zip(rows,rows[1:])):
        raise ValueError("Dates must be unique and consecutive; missing observations are not zero.")
    return metrics(sum(n for _,n in rows), sum(n>0 for _,n in rows), len(rows))

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--csv")
    p.add_argument("--contributions",type=int)
    p.add_argument("--active-days",type=int)
    p.add_argument("--days",type=int)
    a=p.parse_args()
    try:
        if a.csv:
            if any(x is not None for x in (a.contributions,a.active_days,a.days)):
                p.error("Use either CSV or aggregate counts.")
            result=from_csv(a.csv)
        else:
            if None in (a.contributions,a.active_days,a.days):
                p.error("Provide all three aggregate counts.")
            result=metrics(a.contributions,a.active_days,a.days)
        print(json.dumps(result,indent=2))
    except (ValueError, OSError, KeyError) as e:
        p.error(str(e))
if __name__=="__main__":
    main()

