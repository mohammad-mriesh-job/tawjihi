"""Full-year mock paper 35, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template."""
from s2_helpers import *
from u5_helpers import ode_ok_rel
from fy_helpers import *

a35 = Symbol('a', positive=True)
ap35 = Symbol('ap35', positive=True)
A35 = Symbol('A35')


B35_1 = [
# ---------------- unit 5
# [bg5.1-14] BOOK gap (not in papers 1-30): a parameter that cancels with an f'/f integrand (the integral of x/(x^2 + a^2)
# from 0 to a multiple of a is the same number for every a); book S2 p. 23 ex 35 («أثبت»: x/(x^2 + a^2) on [0, a] = (1/2) ln 2);
# template 2024 #3 (the integral from 0 to a of 1/(a + x/2), the parameter cancels; published: 1/(a + 2x), 5/(5a + x),
# 4/(3a - x), all with LINEAR denominators): here x/(x^2 + a^2) on [0, 2a] -> (1/2)(ln 5a^2 - ln a^2) = (1/2) ln 5;
# options = the model's two constants and two expressions in a: the 1/2 of du = 2x dx kept or lost x the lower-limit
# value (1/2) ln a^2 subtracted or dropped (the lower limit 0 taken as giving 0)
Q('f35q26', U5[1], 'medium',
  F(r"إذا كان: $a>0$ ، فإنّ قيمة: $\displaystyle\int_{0}^{2a}«0»\,dx$ هي:", (r'\frac{x}{x^{2}+a^{2}}', x/(x**2 + a**2))),
  [O(r'\frac{1}{2}\ln 5', log(5)/2), O(r'\ln 5', log(5)), O(r'\frac{1}{2}\ln(5a^{2})', log(5*a**2)/2), O(r'\ln(5a^{2})', log(5*a**2))],
  r"$u=x^2+a^2 \Rightarrow du=2x\,dx$ ، إذن $\displaystyle\int\frac{x}{x^2+a^2}\,dx=\frac12\ln(x^2+a^2)+C$" "\n"
  r"$\dfrac12\big[\ln(x^2+a^2)\big]_0^{2a}=\dfrac12\big(\ln5a^2-\ln a^2\big)=\dfrac12\ln\dfrac{5a^2}{a^2}=\dfrac12\ln5$",
  truth=lambda: simplify(expand_log(ig(x/(x**2 + a35**2), (x, 0, 2*a35)), force=True)), tag='التكامل المحدود: ناتج لوغاريتمي'),
# [g1] 2026r #4: 6/(2x + 2) on [0, 1] -> 3 ln 2 (the lower limit gives ln 2, not ln 1 = 0); published: 6/(2x + 5) on [0, 10],
# 10/(5x + 3) on [0, 3], 6/(9 - 3x) on [0, 2] (f3q29, f18q28, f21q26), 12/(3x + 3), 8/(2x - 1) in the unit exams, every interval
# starting at x = 0; here a NEGATIVE lower limit on a symmetric interval, 6/(3x + 8) on [-2, 2] (x = -2 gives ln 2, x = 2 gives
# ln 14) -> 2 ln 7; options = 2x2 grid (the published uses are lists or the sign grid): the chain factor 3 divided (2) or
# forgotten (6) x the lower-limit value ln 2 subtracted (ln 7) or dropped (ln 14)
Q('f35q27', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{-2}^{2}«0»\,dx$ هي:", (r'\frac{6}{3x+8}', 6/(3*x + 8))),
  [O(r'2\ln 7', 2*log(7)), O(r'6\ln 7', 6*log(7)), O(r'2\ln 14', 2*log(14)), O(r'6\ln 14', 6*log(14))],
  r"$\displaystyle\int\frac{6}{3x+8}\,dx=\frac63\ln|3x+8|+C=2\ln|3x+8|+C$" "\n"
  r"$\big[2\ln|3x+8|\big]_{-2}^{2}=2\ln14-2\ln2=2\ln\dfrac{14}{2}=2\ln7$",
  truth=ig(6/(3*x + 8), (x, -2, 2)), tag='التكامل المحدود: ناتج لوغاريتمي'),
# [g3] 2025 #4: integral from a to 2a of (x + 1)/x = ln 6 -> a; published: (x + 2)/x = ln 20 (f8q27), (x - 1)/x on [a, 3a] = ln 12
# (f17q27), (2x + 3)/x = ln 72 (f23q26), (x - 2)/x, (x + 3)/x in the unit exams, all over x alone; here a coefficient in the
# DENOMINATOR, (x + 4)/(2x) = 1/2 + 2/x on [a, 2a] = ln 12: a/2 + 2 ln 2 = ln 12 -> a/2 = ln 3 -> a = ln 9; options = 2x2 grid:
# the 1/2 of x/(2x) kept (a/2) or lost (a: ln 3) x ln 12 - ln 4 right (ln 3) or taken as ln(12 - 4) = ln 8 (the model's log of
# a difference: ln 64, and both slips ln 8)
Q('f35q28', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{a}^{2a}«0»\,dx=\ln 12$ ، حيث $a>0$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{x+4}{2x}', (x + 4)/(2*x))),
  [O(r'\ln 9', log(9)), O(r'\ln 3', log(3)), O(r'\ln 64', log(64)), O(r'\ln 8', log(8))],
  r"$\dfrac{x+4}{2x}=\dfrac12+\dfrac2x$ ، و $\displaystyle\int_a^{2a}\left(\frac12+\frac2x\right)dx=\left[\frac x2+2\ln x\right]_a^{2a}=\frac a2+2\ln2=\frac a2+\ln4$" "\n"
  r"$\dfrac a2+\ln4=\ln12 \Rightarrow \dfrac a2=\ln12-\ln4=\ln3 \Rightarrow a=2\ln3=\ln9$",
  truth=lambda: solve(expand_log(ig((x + 4)/(2*x), (x, ap35, 2*ap35)), force=True) - log(12), ap35)[0],
  tag='التكامل المحدود: إيجاد ثابت'),
# [x4] 2023 #1 / 2023s #1: the definite integral of a^x on [-1, 1] or [0, 1]; published: (sqrt 5)^x on [0, 1], 7^x on [-2, 0],
# 9^x on [-1/2, 1/2] (f2q26, f13q27, f29q26), bases 2-7, 10, 3^pi in the unit exams, the base always written as ONE power;
# here the base given as a product, 3^x 4^x = 12^x on the model's [0, 1] (the laws of exponents first, as (a^c)^x needs;
# base 12 is new) -> 11/ln 12; options = 2x2 grid: one base ln 12 or each factor integrated alone, (3^x/ln 3)(4^x/ln 4)
# (the integral of a product taken as the product of the integrals: ln 3 ln 4) x the lower value 12^0 = 1 subtracted or
# forgotten
Q('f35q29', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'3^{x}\cdot 4^{x}', 3**x*4**x)),
  [O(r'\frac{11}{\ln 12}', 11/log(12)), O(r'\frac{12}{\ln 12}', 12/log(12)),
   O(r'\frac{11}{(\ln 3)(\ln 4)}', 11/(log(3)*log(4))), O(r'\frac{12}{(\ln 3)(\ln 4)}', 12/(log(3)*log(4)))],
  r"$3^x\cdot4^x=(3\cdot4)^x=12^x$ ، و $\displaystyle\int_0^112^x\,dx=\left[\frac{12^x}{\ln12}\right]_0^1=\frac{12-1}{\ln12}=\frac{11}{\ln12}$",
  truth=ig(3**x*4**x, (x, 0, 1)), tag='التكامل المحدود للاقتران الأسي'),
# [g4] 2025s #4: the integral from -3 to a of -1/(x - 2) = ln(5/3) with a < 2 -> a = -1; published: -1/(x - 5) from -1 to a = ln 3
# with a < 5 (f7q27), 1/(6 - x) from 0 to a = ln 2 with a < 6 (f13q29), 1/(x - 3) from 5 to a = ln 4 with a > 3 (f28q29), 1/(x - 2) from 4
# to a = ln 3 with a > 2 (u5e16q2), all with a numerator +-1; here a numerator 2, 2/(x - 4) from 2 to a = ln 9 with a < 4:
# 2 ln|a - 4| - 2 ln 2 = ln 9 -> |a - 4| = 6 -> a = -2 (10 lies beyond the asymptote x = 4); options = 2x2 grid: the coefficient 2
# applied (|a - 4| = 6) or forgotten (ln|a - 4| - ln 2 = ln 9: |a - 4| = 18) x the root kept by the condition or the other root:
# -2, 10 | -14, 22
Q('f35q30', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{2}^{a}«0»\,dx=\ln 9$ ، حيث $a<4$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{2}{x-4}', 2/(x - 4))),
  [O('-2', -2), O('10', 10), O('-14', -14), O('22', 22)],
  r"$\displaystyle\int_2^a\frac{2}{x-4}\,dx=\big[2\ln|x-4|\big]_2^a=2\ln|a-4|-2\ln2$" "\n"
  r"$2\ln|a-4|-2\ln2=\ln9=2\ln3 \Rightarrow \ln|a-4|=\ln2+\ln3=\ln6 \Rightarrow |a-4|=6 \Rightarrow a=-2$ أو $a=10$ ، والشرط $a<4$ يعطي $a=-2$",
  truth=lambda: [r_ for r_ in solve(2*log(4 - A35) - 2*log(4 - 2) - log(9), A35) if r_ < 4][0],
  tag='التكامل المحدود: إيجاد ثابت'),
# [bg5.2-2] BOOK gap (not in papers 1-30): f(sqrt x)/sqrt x by u = sqrt x or u = c + sqrt x (the 1/sqrt x is the derivative of the
# inner up to the factor 1/2); book S2 p. 30 check b (e^(sqrt x)/(2 sqrt x)), p. 42 ex 24-25 (sqrt(2 + sqrt x)/sqrt x on [1, 4]);
# template 2025s #6 (a definite f'/f with an inner -> a ln value; n5q6 and the by-parts items h1 use u = sqrt x only as a first
# step): here 1/(sqrt x (1 + sqrt x)) on [1, 9], u = 1 + sqrt x, dx/sqrt x = 2 du, u from 2 to 4 -> 2 ln 2; options = 2x2 grid:
# dx/sqrt x = 2 du (x2) or read as (1/2) du x the u-limits 2, 4 or the x-limits 1, 9 kept (ln 9 - ln 1)
Q('f35q31', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{1}^{9}«0»\,dx$ هي:", (r'\frac{1}{\sqrt{x}\,(1+\sqrt{x})}', 1/(sqrt(x)*(1 + sqrt(x))))),
  [O(r'2\ln 2', 2*log(2)), O(r'\frac{1}{2}\ln 2', log(2)/2), O(r'2\ln 9', 2*log(9)), O(r'\frac{1}{2}\ln 9', log(9)/2)],
  r"$u=1+\sqrt x \Rightarrow du=\dfrac{1}{2\sqrt x}\,dx \Rightarrow \dfrac{dx}{\sqrt x}=2\,du$ ، والحدود: $x=1\to u=2$ ، $x=9\to u=4$" "\n"
  r"$\displaystyle\int_2^4\frac{2}{u}\,du=2\big[\ln u\big]_2^4=2(\ln4-\ln2)=2\ln2$",
  truth=ig(1/(sqrt(x)*(1 + sqrt(x))), (x, 1, 9)), tag='التكامل بالتعويض: جذور'),
# [d3] 2025 #6: sqrt(x^2 - x^4) on [-1, 0] (|x| = -x), then u = 1 - x^2; published: sqrt(a^2 x^2 - x^4) with a = 1, 2, 3, 4, 6 on
# [-a, 0] and a^2 = 5 on [-2, -1] (f10q32, f20q32), always a DIFFERENCE under the root (defined only for |x| <= a); here another
# family, a SUM, sqrt(x^4 + 9x^2) = |x| sqrt(x^2 + 9) on [-4, 0] (defined for every x; u = x^2 + 9 from 25 to 9) -> 98/3;
# options = the model's grid: the sign (|x| taken as x) x the 1/2 of du = 2x dx kept or lost
Q('f35q32', U5[2], 'hard',
  F(r"قيمة: $\displaystyle\int_{-4}^{0}«0»\,dx$ هي:", (r'\sqrt{x^{4}+9x^{2}}', sqrt(x**4 + 9*x**2))),
  [O(r'\frac{98}{3}', R(98, 3)), O(r'-\frac{98}{3}', -R(98, 3)), O(r'\frac{196}{3}', R(196, 3)), O(r'-\frac{196}{3}', -R(196, 3))],
  r"$\sqrt{x^4+9x^2}=\sqrt{x^2}\sqrt{x^2+9}=|x|\sqrt{x^2+9}=-x\sqrt{x^2+9}$ على $[-4,\,0]$" "\n"
  r"$u=x^2+9 \Rightarrow -x\,dx=-\dfrac12\,du$ ، والحدود: $x=-4\to u=25$ ، $x=0\to u=9$: $\displaystyle-\frac12\int_{25}^{9}\sqrt u\,du=\frac12\cdot\frac23\left(125-27\right)=\frac{98}{3}$",
  truth=num(Integral(sqrt(x**4 + 9*x**2), (x, -4, 0))), tag='التكامل المحدود بالتعويض'),
# [bg5.3-7] BOOK gap (not in papers 1-30): the area under a rational curve, from a figure, by partial fractions; book S2 PotD
# p. 45 (1/(x^3 + x) on [1, 2]), p. 56 ex 25 (1/(x^2 - 5x + 6) on [0, 1]); template 2024s #8 (the area under k/(x + c) from a
# figure, the rule printed) with the definite partial fractions of f28q33 (a plain integral): here the region under
# f = 3/(x^2 - 5x + 4) = 1/(x - 4) - 1/(x - 1) between x = -2 and the y-axis (left of both asymptotes, f > 0):
# [ln|(x - 4)/(x - 1)|] from -2 to 0 = ln 4 - ln 2 = ln 2; options = 2x2 grid: the numerator 3 kept (A, B = -1, 1) or lost
# (-1/3, 1/3) x the lower-limit value ln 2 subtracted or dropped (ln 4)
Q('f35q33', U5[3], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة المحصورة بين منحنى الاقتران $f$ والمحور $x$ والمستقيمين: $x=-2\ ,\ x=0$ (بالوحدات المربعة) هي:",
    (r'\frac{3}{x^{2}-5x+4}', 3/(x**2 - 5*x + 4))),
  [O(r'\ln 2', log(2)), O(r'\ln 4', log(4)), O(r'\frac{1}{3}\ln 2', log(2)/3), O(r'\frac{1}{3}\ln 4', log(4)/3)],
  r"$\dfrac{3}{(x-1)(x-4)}=\dfrac{A}{x-1}+\dfrac{B}{x-4}$: عند $x=1$: $A=\dfrac{3}{-3}=-1$ ، وعند $x=4$: $B=\dfrac33=1$" "\n"
  r"$f(x)>0$ على $[-2,\,0]$ ، و $\displaystyle\int_{-2}^{0}\left(\frac{1}{x-4}-\frac{1}{x-1}\right)dx=\left[\ln\left|\frac{x-4}{x-1}\right|\right]_{-2}^{0}=\ln4-\ln2=\ln2$",
  truth=ig(3/(x**2 - 5*x + 4), (x, -2, 0)),
  figure=figure('f35q33', bare_fill([(3/(x**2 - 5*x + 4), '#1f5fbf')], (3/(x**2 - 5*x + 4), 0*x, -2, 0), (-3.3, 1.2), (-0.35, 2.4),
                                    [(-1.45, 0.62, r'$f(x)$', '#1f5fbf')], [(-2, r'$x={-2}$', 1.95)]), 3.6, 2.8),
  tag='التكامل المحدود بالكسور الجزئية'),
# [bg5.4-2] BOOK gap (not in papers 1-30): the integral of ln(ax + b) by parts, where the remainder x/(x + 1) needs a division
# (or v = x + 1 in place of v = x); book S2 PotD p. 58 (350 ln(t + 1)), pp. 69-70 ex 4 (x ln(1 + x)), ex 31 (ln(9 - x^2)); template
# 2023s #9 (the integral from 1 to 2 of ln x^2 by parts; the papers' logarithms are ln of powers or roots of x only): here ln(x + 1)
# on [0, 2]: x ln(x + 1) - [x - ln(x + 1)] -> 3 ln 3 - 2; options = 2x2 grid: the log part of x/(x + 1) = 1 - 1/(x + 1) kept (3 ln 3)
# or lost (x/(x + 1) taken as 1: 2 ln 3) x the sign of the x term (uv - the integral of v du, or + by a sign slip)
Q('f35q34', U5[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{2}«0»\,dx$ هي:", (r'\ln(x+1)', log(x + 1))),
  [O(r'3\ln 3-2', 3*log(3) - 2), O(r'3\ln 3+2', 3*log(3) + 2), O(r'2\ln 3-2', 2*log(3) - 2), O(r'2\ln 3+2', 2*log(3) + 2)],
  r"بالأجزاء: $u=\ln(x+1)$ ، $dv=dx \Rightarrow du=\dfrac{dx}{x+1}$ ، $v=x$: $\displaystyle\int_0^2\ln(x+1)\,dx=\big[x\ln(x+1)\big]_0^2-\int_0^2\frac{x}{x+1}\,dx$" "\n"
  r"$\dfrac{x}{x+1}=1-\dfrac{1}{x+1}$ ، إذن $\displaystyle\int_0^2\frac{x}{x+1}\,dx=\big[x-\ln(x+1)\big]_0^2=2-\ln3$ ، والقيمة: $2\ln3-(2-\ln3)=3\ln3-2$",
  truth=ig(log(x + 1), (x, 0, 2)), tag='التكامل المحدود بالأجزاء'),
# [bg5.5-1] BOOK gap (not in papers 1-30): the area between two curves closed by two vertical lines, the curves not meeting inside
# the interval (the limits are the lines, not meeting points); book S2 Ex 1.1 p. 73 (e^x and x on [0, 2]), pp. 84-85 ex 1-9;
# template 2026 #35 (an area from the formulas, no figure; the only full-year item with a closing line, f14q35, asks a coefficient
# k): here e^x above y = -x between x = 0 and x = 1 (the region crosses the x-axis, top minus bottom needs no split):
# the integral of e^x + x -> e - 1/2; options = 2x2 grid: e^0 = 1 subtracted or forgotten x the 1/2 of x^2/2 kept or lost
Q('f35q35', U5[5], 'easy',
  F(r"مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ والمستقيمين: $x=0\ ,\ x=1$ (بالوحدات المربعة) هي:",
    (r'e^{x}', exp(x)), (r'-x', -x)),
  [O(r'e-\frac{1}{2}', E - R(1, 2)), O(r'e+\frac{1}{2}', E + R(1, 2)), O('e', E), O('e+1', E + 1)],
  r"على $[0,\,1]$: $e^x>0\ge-x$ ، فالمنحنى $f$ هو الأعلى، والمنحنيان لا يلتقيان في الفترة" "\n"
  r"$\displaystyle\int_0^1\left(e^x-(-x)\right)dx=\left[e^x+\frac{x^2}{2}\right]_0^1=\left(e+\frac12\right)-(1+0)=e-\frac12$",
  truth=ig(exp(x) + x, (x, 0, 1)), tag='المساحة بين منحنيين'),
# [bg5.5-3] BOOK gap (not in papers 1-30): two curves that cross INSIDE the given interval: split at the meeting point and take
# top minus bottom on each part; book S2 Ex 1.2 pp. 74-75 (cos x and sin x on [0, pi/2]), p. 87 ex 24-25; template 2026 #35 (an
# area from the formulas, no figure; the papers split only between loops, f7q36, or at a zero against the x-axis, f17q36,
# f23q36; the pair sqrt x and x is a washers item): here y = x^3 and y = x^2 between x = 0 and x = 2, meeting at x = 1 inside:
# 1/12 + 17/12 = 3/2; options = list: the area (3/2), the integral of x^3 - x^2 without a split (4/3), the part on [0, 1] only
# (1/12), the part on [1, 2] only (17/12)
Q('f35q36', U5[5], 'hard',
  F(r"مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ والمستقيمين: $x=0\ ,\ x=2$ (بالوحدات المربعة) هي:",
    (r'x^{3}', x**3), (r'x^{2}', x**2)),
  [O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{4}{3}', R(4, 3)), O(r'\frac{1}{12}', R(1, 12)), O(r'\frac{17}{12}', R(17, 12))],
  r"$x^3=x^2 \Rightarrow x^2(x-1)=0 \Rightarrow x=0$ أو $x=1$ ، فالمنحنيان يتقاطعان عند $x=1$ داخل الفترة: على $[0,\,1]$ $x^2\ge x^3$ ، وعلى $[1,\,2]$ $x^3\ge x^2$" "\n"
  r"$\displaystyle\int_0^1\left(x^2-x^3\right)dx+\int_1^2\left(x^3-x^2\right)dx=\frac{1}{12}+\frac{17}{12}=\frac32$",
  truth=lambda: (lambda c_: sum(Abs(ig(x**3 - x**2, (x, p_, q_))) for p_, q_ in zip(c_, c_[1:])))(
      sorted({0, 2} | {r_ for r_ in solve(x**3 - x**2, x) if 0 < r_ < 2})), tag='المساحة بين منحنيين متقاطعين'),
# [e6] 2025s #12: x dy/dx = sqrt(y) (3x + 1) through (1, 1) (divide by x: the x side (3x + 1)/x = 3 + 1/x); published: the 2025 #12
# cancelling-factor form with trig of y, ((x - 2) sin y)^2/(x - 2) and ((2x - 1) cos y)^2/(2x - 1) (f7q37, f16q37); unit exams:
# sqrt(y)(4x - 1), y^2(2x - 1); the sqrt(y) form is bg5.6-7 of paper 31; here another function of y, an EXPONENTIAL:
# x dy/dx = e^y (2x + 1) through (1, 0): e^(-y) dy = (2 + 1/x) dx -> -e^(-y) = 2x + ln|x| - 3; options = the grid of u5e8q12: the
# sign of the y side (the integral of e^(-y) is -e^(-y), or taken as +e^(-y)) x the sign of the constant (each row fitted to
# its own working: -1 = 2 + C, 1 = 2 + C)
IndexQ('f35q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $x\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(1,\,0)$ هو:", (r'e^{y}\,(2x+1)', exp(y)*(2*x + 1))),
  [O(r'-e^{-y}=2x+\ln|x|-3', -exp(-y) - 2*x - log(x) + 3, 'rel'), O(r'-e^{-y}=2x+\ln|x|+3', -exp(-y) - 2*x - log(x) - 3, 'rel'),
   O(r'e^{-y}=2x+\ln|x|-1', exp(-y) - 2*x - log(x) + 1, 'rel'), O(r'e^{-y}=2x+\ln|x|+1', exp(-y) - 2*x - log(x) - 1, 'rel')],
  r"$\dfrac{dy}{e^{y}}=\dfrac{2x+1}{x}\,dx \Rightarrow e^{-y}\,dy=\left(2+\dfrac1x\right)dx \Rightarrow -e^{-y}=2x+\ln|x|+C$" "\n"
  r"عند $(1,\,0)$: $-e^{0}=2+0+C \Rightarrow -1=2+C \Rightarrow C=-3$ ، إذن $-e^{-y}=2x+\ln|x|-3$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, exp(y)*(2*x + 1)/x, 1, 0)), tag='المعادلات التفاضلية: الحل الخاص'),
]
