"""Full-year mock paper 40, items 1-25 (units 1-4); imported by mock_fy.py. Papers 31-40 were written in parts:
units 1, 2 and 4 (items 1-8 and 19-25) in fy_p40_a1.py, unit 3 (items 9-18) in fy_p40_a2.py; the comment above each item
starts with its [code] (bg<unit>.<lesson>-<n> = an idea of the 2008 book that papers 1-30 do not ask, BOOK_GAPS.md) and
names its model."""
from fy_p40_a1 import A40_1
from fy_p40_a2 import A40_2

A40 = A40_1[:8] + A40_2 + A40_1[8:]
