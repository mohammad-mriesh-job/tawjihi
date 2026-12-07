"""Full-year mock paper 22, items 1-25 (units 1-4); imported by mock_fy.py. Papers 21-30 were written in parts:
units 1, 2 and 4 (items 1-8 and 19-25) in fy_p22_a1.py, unit 3 (items 9-18) in fy_p22_a2.py; the comment above each item
starts with its [code] (n22-<item> = an idea new to the full-year papers) and names its model."""
from fy_p22_a1 import A22_1
from fy_p22_a2 import A22_2

A22 = A22_1[:8] + A22_2 + A22_1[8:]
