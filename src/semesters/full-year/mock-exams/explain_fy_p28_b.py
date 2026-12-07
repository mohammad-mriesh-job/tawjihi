"""Explanations: full-year mock paper 28, items 26-50, joined from explain_fy_p28_b1.py and explain_fy_p28_b2.py."""
from explain_fy_p28_b1 import EXPLAIN as _E1
from explain_fy_p28_b2 import EXPLAIN as _E2

assert not set(_E1) & set(_E2), sorted(set(_E1) & set(_E2))
EXPLAIN = {**_E1, **_E2}
