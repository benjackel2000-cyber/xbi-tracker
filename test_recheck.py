"""Checks which saved outcomes get looked at again. Run: python test_recheck.py"""
import sys, types
for m in ("yfinance", "newsrss"):
    sys.modules.setdefault(m, types.ModuleType(m))
from fda_outcomes import needs_recheck as n
def o(outcome, **k): return {"outcome": outcome, "pdufa_date": "2026-12-17", **k}
new, same = {"date": "2027-03-17"}, {"date": "2026-12-17"}
assert n(o("Extended", final=True), new)            # extended, then re-dated: check again
assert n(o("Extended", manual=True), new)           # also when corrected by hand
assert not n(o("Extended", final=True), same)       # no new date yet
assert not n(o("Approved", final=True), new)        # decided: done
assert not n(o("CRL", manual=True), new)
assert n(o("No news found", final=False), same)
print("6/6 passed")
