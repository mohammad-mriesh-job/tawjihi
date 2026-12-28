"""Explanations: full-year mock paper 43, items 1-24, joined from explain_fy_p43_a1.py and explain_fy_p43_a2.py."""
from explain_fy_p43_a1 import EXPLAIN as _E1
from explain_fy_p43_a2 import EXPLAIN as _E2

assert not set(_E1) & set(_E2), sorted(set(_E1) & set(_E2))
EXPLAIN = {**_E1, **_E2}
