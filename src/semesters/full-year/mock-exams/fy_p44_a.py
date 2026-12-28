"""Full-year mock paper 44, items 1-25 (units 2-4); imported by mock_fy.py. Joined from two parts: items 1-2 (unit 2) and item 25 (unit 4)
in fy_p44_a1.py, items 3-24 (unit 3) in fy_p44_a2.py.
The comment above each item starts with its [gap ...] code and says where the idea comes from and what the site asked before."""
from fy_p44_a1 import A44_1
from fy_p44_a2 import A44_2

A44 = A44_1[:2] + A44_2 + A44_1[2:]
