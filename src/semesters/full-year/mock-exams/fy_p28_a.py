"""Full-year mock paper 28, items 1-25 (units 1-4); imported by mock_fy.py. Papers 21-30 were written in parts:
units 1, 2 and 4 (items 1-8 and 19-25) in fy_p28_a1.py, unit 3 (items 9-18) in fy_p28_a2.py; the comment above each item
starts with its [code] (n28-<item> = an idea new to the full-year papers) and names its model."""
from fy_p28_a1 import A28_1
from fy_p28_a2 import A28_2

A28 = A28_1[:8] + A28_2 + A28_1[8:]
