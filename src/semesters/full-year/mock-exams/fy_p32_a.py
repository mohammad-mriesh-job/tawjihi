"""Full-year mock paper 32, items 1-25 (units 1-4); imported by mock_fy.py. Papers 31-40 were written in parts:
units 1, 2 and 4 (items 1-8 and 19-25) in fy_p32_a1.py, unit 3 (items 9-18) in fy_p32_a2.py; the comment above each item
starts with its [code] (bg<unit>.<lesson>-<n> = an idea of the 2008 book that papers 1-30 do not ask, BOOK_GAPS.md) and
names its model."""
from fy_p32_a1 import A32_1
from fy_p32_a2 import A32_2

A32 = A32_1[:8] + A32_2 + A32_1[8:]
