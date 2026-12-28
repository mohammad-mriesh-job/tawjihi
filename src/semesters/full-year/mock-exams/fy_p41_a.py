"""Full-year mock paper 41, items 1-25 (units 1-4); imported by mock_fy.py. Joined from two parts: units 1, 2 and 4 (items 1-8
and 19-25) in fy_p41_a1.py, unit 3 (items 9-18) in fy_p41_a2.py. The comment above each item starts with its [gap ...] code and
says where the idea comes from and what the site asked before."""
from fy_p41_a1 import A41_1
from fy_p41_a2 import A41_2

A41 = A41_1[:8] + A41_2 + A41_1[8:]
