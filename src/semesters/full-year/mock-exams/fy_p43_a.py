"""Full-year mock paper 43, items 1-24 (units 2-4); imported by mock_fy.py. Joined from two parts: items 1-2 (unit 2) and 22-24 (unit 4)
in fy_p43_a1.py, items 3-21 (unit 3) in fy_p43_a2.py.
The comment above each item starts with its [gap ...] code and says where the idea comes from and what the site asked before."""
from fy_p43_a1 import A43_1
from fy_p43_a2 import A43_2

A43 = A43_1[:2] + A43_2 + A43_1[2:]
