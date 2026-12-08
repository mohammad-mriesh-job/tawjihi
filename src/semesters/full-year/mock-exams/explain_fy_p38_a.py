"""Explanations: full-year mock paper 38, items 1-25, joined from explain_fy_p38_a1.py and explain_fy_p38_a2.py."""
from explain_fy_p38_a1 import EXPLAIN as _E1
from explain_fy_p38_a2 import EXPLAIN as _E2

assert not set(_E1) & set(_E2), sorted(set(_E1) & set(_E2))
EXPLAIN = {**_E1, **_E2}
