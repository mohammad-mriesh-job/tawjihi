"""Full-year mock paper 20, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap20 = Symbol('a', positive=True)
mu20 = Symbol('mu', positive=True)
kq_20 = Symbol('k')
cc20 = Symbol('c')
PG39_20 = {'A': (0.0, 0.0), 'B': (3.2, 0.0), 'C': (4.2, 1.8), 'D': (1.0, 1.8), 'M': (2.32, 0.72)}   # M = B + (2/5)(D - B)
RC41_20 = {'A': (0.0, 0.0), 'B': (3.4, 0.0), 'C': (3.4, 1.8), 'D': (0.0, 1.8)}
G43_20, N43_20 = (0, 4, 0), (2, 0, 2)                    # item 43: the vertex G and N, the centre of the face OEAD
ZS20 = (R(83, 100), R(86, 100), R(6, 5), R(13, 10), R(7, 5))   # the one table of items 49-50

B20 = [
# ---------------- unit 5
# [t3] 2023s #2: integral of a trig function of (c - kx), a negative chain factor (published: sin(1 - 6x), sin(3 - 2x),
# cos(4 - 5x), cos(5 - 2x), all with an integer k); here a fractional chain factor, sin(4 - x/2): dividing by -1/2 is
# multiplying by -2; options = 2x2 grid: the sign of the chain factor kept or lost x divided by -1/2 (factor 2) or
# multiplied by it (factor 1/2)
Q('f20q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sin\left(4-\frac{x}{2}\right)', sin(4 - x/2))),
  [A(r'2\cos\left(4-\frac{x}{2}\right)+C', 2*cos(4 - x/2)), A(r'-2\cos\left(4-\frac{x}{2}\right)+C', -2*cos(4 - x/2)),
   A(r'\frac{1}{2}\cos\left(4-\frac{x}{2}\right)+C', cos(4 - x/2)/2), A(r'-\frac{1}{2}\cos\left(4-\frac{x}{2}\right)+C', -cos(4 - x/2)/2)],
  r"$\displaystyle\int\sin(ax+b)\,dx=-\frac{\cos(ax+b)}{a}+C$ ، وهنا $a=-\dfrac12$" "\n"
  r"$\displaystyle\int\sin\left(4-\frac x2\right)dx=-\frac{\cos\left(4-\frac x2\right)}{-\frac12}+C=2\cos\left(4-\frac x2\right)+C$",
  truth=sin(4 - x/2), tag='تكامل الاقترانات المثلثية'),
# [t5] 2023 #3: the integral of cot(-x) = ln|csc x| + C (the factor -1 of the inner, the answer written through csc);
# published: cot(-2x) (f10q26), tan(-x) (u5e17q1); here tan(-4x) = -tan 4x -> -(1/4) ln|sec 4x| + C; options = the model's
# grid: sign (the -1 of the inner ignored) x the argument sec 4x or the product sec 4x tan 4x (the model's filler)
Q('f20q27', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\tan(-4x)', tan(-4*x))),
  [A(r'-\frac{1}{4}\ln|\sec 4x|+C', -log(sec(4*x))/4), A(r'\frac{1}{4}\ln|\sec 4x|+C', log(sec(4*x))/4),
   A(r'-\frac{1}{4}\ln|\sec 4x\tan 4x|+C', -log(sec(4*x)*tan(4*x))/4), A(r'\frac{1}{4}\ln|\sec 4x\tan 4x|+C', log(sec(4*x)*tan(4*x))/4)],
  r"$\tan(-4x)=-\tan4x$ ، و $\displaystyle\int\tan4x\,dx=\frac14\ln|\sec4x|+C$" "\n"
  r"إذن $\displaystyle\int\tan(-4x)\,dx=-\frac14\ln|\sec4x|+C$",
  truth=tan(-4*x), tag='تكامل الاقترانات المثلثية'),
# [x1] 2026 #27: integral of 2^(2x+2)/ln 2 (the chain factor 2 = 2^1 absorbed in the exponent: 2^(2x+1)/(ln 2)^2);
# published: chain factors equal to the base or to its square (4^(4x-1), 2^(4x+3), 3^(3x+2), 5^(5x+2), 2^(2x+3)/ln 4); here
# the reciprocal form, a chain factor 1/3 = 3^(-1): dividing by 1/3 multiplies by 3, so the exponent RISES by one,
# 3^(x/3 - 1)/ln 3 -> 3^(x/3)/(ln 3)^2; options = the model's grid: the chain factor absorbed (x/3) or forgotten (x/3 - 1)
# x (ln 3)^2 or ln 3
Q('f20q28', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3^{\frac{x}{3}-1}}{\ln 3}', 3**(x/3 - 1)/log(3))),
  [A(r'\frac{3^{\frac{x}{3}}}{(\ln 3)^{2}}+C', 3**(x/3)/log(3)**2), A(r'\frac{3^{\frac{x}{3}-1}}{(\ln 3)^{2}}+C', 3**(x/3 - 1)/log(3)**2),
   A(r'\frac{3^{\frac{x}{3}}}{\ln 3}+C', 3**(x/3)/log(3)), A(r'\frac{3^{\frac{x}{3}-1}}{\ln 3}+C', 3**(x/3 - 1)/log(3))],
  r"$\displaystyle\int3^{\frac x3-1}dx=\frac{3^{\frac x3-1}}{\frac13\ln3}=\frac{3\cdot3^{\frac x3-1}}{\ln3}=\frac{3^{\frac x3}}{\ln3}$" "\n"
  r"وبالقسمة على الثابت $\ln3$: الناتج $\dfrac{3^{\frac x3}}{(\ln3)^2}+C$",
  truth=3**(x/3 - 1)/log(3), tag='تكامل الاقتران الأسي'),
# [b2] 2024 #4: integral from 0 to 4 of |x - 2| + 1 read from its graph (two triangles and a rectangle); published:
# |x - 3| + 2 on [0, 6], |x + 1| + 2 on [-3, 1] (both intervals symmetric about the vertex); here |x - 1| + 3 on [-1, 5], an
# interval NOT symmetric about the vertex (triangles 2 and 8 on a rectangle 18); options = list: the right value, the +3
# not integrated (the two triangles only), the 3 added once, the absolute value dropped (the left triangle counted
# negative: 18 + 8 - 2)
Q('f20q29', U5[1], 'medium',
  F(r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى الاقتران: $f(x)=«0»$ ، فإنّ قيمة $\displaystyle\int_{-1}^{5}f(x)\,dx$ هي:", (r'\left|x-1\right|+3', Abs(x - 1) + 3)),
  [O('28', 28), O('10', 10), O('13', 13), O('24', 24)],
  r"المنطقة تحت المنحنى من $-1$ إلى $5$: مستطيل مساحته $6\times3=18$ ، وفوقه مثلثان: الأيسر $\frac12\times2\times2=2$ والأيمن $\frac12\times4\times4=8$" "\n"
  r"$\displaystyle\int_{-1}^{5}f(x)\,dx=18+2+8=28$",
  truth=num(Integral(Abs(x - 1) + 3, (x, -1, 5))),
  figure=figure('f20q29', abs_fig(1, 3, (-1.9, 5.3), (-2.7, 6.6), (-0.6, 8.6), [-2, -1, 1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6, 7, 8], (4.2, 5.0)), 3.8, 3.4),
  tag='التكامل المحدود: القيمة المطلقة'),
# [b4] 2025s #2: |2x - 3|/(3 - 2x) on [2, 4] (a constant integrand -1); published: |4x - 7|/(7 - 4x), |5 - 2x|/(2x - 5),
# |2 - x|/(2 - x), all with the absolute value in the numerator; here the absolute value in the DENOMINATOR, (x - 6)/|6 - x|
# on [-3, 4], where 6 - x > 0, so the integrand is the constant -1 (length 7: a value set nobody used); options = sign
# (|6 - x| opened as x - 6) x the integrand's value vs the integral (times the length 7)
Q('f20q30', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{-3}^{4}«0»\,dx$ هي:", (r'\frac{x-6}{|6-x|}', (x - 6)/Abs(6 - x))),
  [O('-7', -7), O('7', 7), O('-1', -1), O('1', 1)],
  r"على الفترة $[-3,\,4]$: $6-x\ge2>0$ ، إذن $|6-x|=6-x$ ، والمقدار المكامَل $\dfrac{x-6}{6-x}=-1$" "\n"
  r"$\displaystyle\int_{-3}^{4}(-1)\,dx=-\big(4-(-3)\big)=-7$",
  truth=num(Integral((x - 6)/Abs(6 - x), (x, -3, 4))), tag='التكامل المحدود: القيمة المطلقة'),
# [l3] 2024s #3: 3x/(1 - 2x^2) -> -(3/4) ln|1 - 2x^2|; published: 4x/(5 - 2x^2), 2x/(1 - 4x^2), 5x/(2 - 3x^2), all with a
# coefficient of x^2 other than 1; here 4x/(7 - x^2) (du = -2x dx, so 4x dx = -2 du); options = the model's grid: sign of
# du x divided by the derivative's 2 or not (the derivative of x^2 taken as x)
Q('f20q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4x}{7-x^{2}}', 4*x/(7 - x**2))),
  [A(r'-2\ln\left|7-x^{2}\right|+C', -2*log(7 - x**2)), A(r'2\ln\left|7-x^{2}\right|+C', 2*log(7 - x**2)),
   A(r'-4\ln\left|7-x^{2}\right|+C', -4*log(7 - x**2)), A(r'4\ln\left|7-x^{2}\right|+C', 4*log(7 - x**2))],
  r"$u=7-x^2 \Rightarrow du=-2x\,dx$ ، أي $4x\,dx=-2\,du$" "\n"
  r"$\displaystyle\int\frac{4x}{7-x^2}\,dx=-2\int\frac{du}{u}=-2\ln|7-x^2|+C$",
  truth=4*x/(7 - x**2), tag='التكامل بالتعويض: لوغاريتمات'),
# [d3] 2025 #6: sqrt(x^2 - x^4) on [-1, 0] (|x| = -x), then u = 1 - x^2; published: sqrt(a^2 x^2 - x^4) on [-a, 0] with
# a = 2, 3, 4, 6 (always from -a to 0); here a^2 = 5 (not a square) on [-2, -1] (both limits non-zero, u from 1 to 4: 7/3);
# options = the model's grid: sign (|x| taken as x) x the 1/2 of du = -2x dx kept or lost
Q('f20q32', U5[2], 'hard',
  F(r"قيمة: $\displaystyle\int_{-2}^{-1}«0»\,dx$ هي:", (r'\sqrt{5x^{2}-x^{4}}', sqrt(5*x**2 - x**4))),
  [O(r'\frac{7}{3}', R(7, 3)), O(r'-\frac{7}{3}', -R(7, 3)), O(r'\frac{14}{3}', R(14, 3)), O(r'-\frac{14}{3}', -R(14, 3))],
  r"على $[-2,-1]$: $\sqrt{5x^2-x^4}=|x|\sqrt{5-x^2}=-x\sqrt{5-x^2}$ ، و $u=5-x^2 \Rightarrow du=-2x\,dx$ ، والحدود: $x=-2\to u=1$ ، $x=-1\to u=4$" "\n"
  r"$\displaystyle\frac12\int_1^4u^{\frac12}\,du=\frac12\cdot\frac23\big[u^{\frac32}\big]_1^4=\frac13(8-1)=\frac73$",
  truth=num(Integral(sqrt(5*x**2 - x**4), (x, -2, -1))), tag='التكامل المحدود بالتعويض'),
# [f5] E (expected; 2025s essay Q2a-1: u = e^x, then partial fractions), template 2026r #7: published 4e^x/(e^(2x) + 2e^x - 3)
# and 3e^x/(e^(2x) - e^x - 2) (one factor with a minus sign); here e^x/(e^(2x) + 3e^x + 2) -> 1/((u + 1)(u + 2)), both
# factors positive for every x (no absolute value needed); options = the factors right or with the signs of their
# constants swapped ((u - 1)(u - 2)) x which logarithm carries the plus sign
Q('f20q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{e^{x}}{e^{2x}+3e^{x}+2}', exp(x)/(exp(2*x) + 3*exp(x) + 2))),
  [A(r'\ln(e^{x}+1)-\ln(e^{x}+2)+C', log(exp(x) + 1) - log(exp(x) + 2)), A(r'\ln(e^{x}+2)-\ln(e^{x}+1)+C', log(exp(x) + 2) - log(exp(x) + 1)),
   A(r'\ln\left|e^{x}-1\right|-\ln\left|e^{x}-2\right|+C', log(exp(x) - 1) - log(exp(x) - 2)),
   A(r'\ln\left|e^{x}-2\right|-\ln\left|e^{x}-1\right|+C', log(exp(x) - 2) - log(exp(x) - 1))],
  r"$u=e^x \Rightarrow du=e^x\,dx$: $\displaystyle\int\frac{du}{u^2+3u+2}=\int\frac{du}{(u+1)(u+2)}$" "\n"
  r"$\dfrac{1}{(u+1)(u+2)}=\dfrac{1}{u+1}-\dfrac{1}{u+2}$ ، إذن الناتج $\ln(e^x+1)-\ln(e^x+2)+C$",
  truth=exp(x)/(exp(2*x) + 3*exp(x) + 2), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h2] 2023 #9: k x^n ln x by parts (published: n = 1, 2, 3, 4, 5); here a negative fractional power, ln x / sqrt x =
# x^(-1/2) ln x (v = 2 sqrt x, the second integral 4 sqrt x: integer coefficients); options = the model's grid: the power of
# x in the first term (v = 2x^(1/2) right, or the power not raised: 2x^(-1/2)) x the sign of the second term
Q('f20q34', U5[4], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\ln x}{\sqrt{x}}', log(x)/sqrt(x))),
  [A(r'2\sqrt{x}\ln x-4\sqrt{x}+C', 2*sqrt(x)*log(x) - 4*sqrt(x)), A(r'2\sqrt{x}\ln x+4\sqrt{x}+C', 2*sqrt(x)*log(x) + 4*sqrt(x)),
   A(r'\frac{2\ln x}{\sqrt{x}}-4\sqrt{x}+C', 2*log(x)/sqrt(x) - 4*sqrt(x)), A(r'\frac{2\ln x}{\sqrt{x}}+4\sqrt{x}+C', 2*log(x)/sqrt(x) + 4*sqrt(x))],
  r"بالأجزاء: $u=\ln x$ ، $dv=x^{-\frac12}dx \Rightarrow du=\dfrac1x\,dx$ ، $v=2x^{\frac12}=2\sqrt x$" "\n"
  r"$\displaystyle\int\frac{\ln x}{\sqrt x}\,dx=2\sqrt x\ln x-\int2\sqrt x\cdot\frac1x\,dx=2\sqrt x\ln x-\int2x^{-\frac12}dx=2\sqrt x\ln x-4\sqrt x+C$",
  truth=log(x)/sqrt(x), tag='التكامل بالأجزاء'),
# [a1] 2026 #35: the area under 4/x from x = 1 to x = a equals 12 -> a = e^3 (use 1: the stem form of the model); published
# coefficients 2-10 and 1/2 with the ratios area/k = 2, 3, 4, 5, 6; here 12/x and the area 84 (ratio 7, a = e^7); options =
# powers of e: the right one, ln 1 taken as 1 (12(ln a - 1) = 84: e^8), the coefficient as the exponent (e^12), the area
# as the exponent (not divided by 12)
Q('f20q35', U5[5], 'easy',
  F(r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»\ ,\ x>0$ والمحور $x$ والمستقيمين: $x=1\ ,\ x=a$ تساوي $84$ وحدة مربعة، فإنّ قيمة الثابت $a$ ، حيث $a>1$ هي:", (r'\frac{12}{x}', 12/x)),
  [O(r'e^{7}', E**7), O(r'e^{8}', E**8), O(r'e^{12}', E**12), O(r'e^{84}', E**84)],
  r"$\displaystyle\int_1^a\frac{12}{x}\,dx=12\big[\ln x\big]_1^a=12\ln a-12\ln1=12\ln a$ ، و $12\ln a=84 \Rightarrow \ln a=7 \Rightarrow a=e^7$",
  truth=lambda: solve(ig(12/x, (x, 1, ap20)) - 84, ap20)[0], tag='المساحة: إيجاد ثابت'),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36: washers from a figure; use 2: a root
# over a cubic, sqrt x above x^3 on [0, 1] (published pairs: x^2 & y = 1, x & 1/x & x = 2, 2x - x^2 & x^2, x + 1 & (x - 1)^2,
# x & x^3, 3 - x^2 & x^2 + 1, sqrt x & x, sqrt x & x^2, 2x & x^2, 5 - x^2 & x + 3, 9 - x^2 & y = 5, sqrt x & y = 1 & x = 4;
# the powers 1/2 and 3 together are not a scaled copy of any of them); options = pi times the integral of (f - g)^2
# (25pi/126), pi forgotten, the radii not squared (pi times the area of the region: 5pi/12)
Q('f20q36', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'\sqrt{x}', sqrt(x)), (r'x^{3}', x**3)),
  [O(r'\frac{5\pi}{14}', 5*pi/14), O(r'\frac{25\pi}{126}', 25*pi/126), O(r'\frac{5}{14}', R(5, 14)), O(r'\frac{5\pi}{12}', 5*pi/12)],
  r"التقاطع: $\sqrt x=x^3 \Rightarrow x=x^6 \Rightarrow x(1-x^5)=0$ ، أي عند $x=0$ و $x=1$ ، و $\sqrt x\ge x^3$ بينهما" "\n"
  r"$V=\pi\displaystyle\int_0^1\left((\sqrt x)^2-(x^3)^2\right)dx=\pi\int_0^1(x-x^6)\,dx=\pi\left(\frac12-\frac17\right)=\frac{5\pi}{14}$",
  truth=(lambda r_: pi*integrate(sqrt(x)**2 - (x**3)**2, (x, min(r_), max(r_))))([s_ for s_ in solve(x**6 - x, x) if s_.is_real and s_ >= 0]),
  figure=figure('f20q36', bare_fill([(sqrt(x), '#1f5fbf'), (x**3, '#d04a1a')], (sqrt(x), x**3, 0, 1), (-0.4, 1.55), (-0.45, 1.6),
                                    [(1.28, 0.9, r'$f(x)$', '#1f5fbf'), (0.72, 1.38, r'$g(x)$', '#d04a1a')]), 3.4, 3.0),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [e3] 2023 #13: dy = sec x tan x dx through (pi, -4), sec(pi) = -1; first use (a single trig derivative; published:
# sec^2 x, csc x cot x, csc^2 x and the model's sec x tan x; cos x and sin x appear only beside an exponential term, f3q37
# and f17q37); here dy = cos x dx alone through (3pi/2, 4), where sin(3pi/2) = -1 plays the model's sec(pi) = -1; options =
# 2x2 grid: the antiderivative sin x right or -sin x (sign slip) x sin(3pi/2) read right (-1) or as 1 (each option's
# constant computed from its own slip)
Q('f20q37', U5[6], 'easy',
  r"الحلّ الخاص للمعادلة التفاضلية: $dy=\cos x\,dx$ ، الذي يُحقّق النقطة $\left(\frac{3\pi}{2},\,4\right)$ هو:",
  [O(r'y=\sin x+5', sin(x) + 5, 'eq'), O(r'y=\sin x+3', sin(x) + 3, 'eq'),
   O(r'y=-\sin x+3', -sin(x) + 3, 'eq'), O(r'y=-\sin x+5', -sin(x) + 5, 'eq')],
  r"$y=\displaystyle\int\cos x\,dx=\sin x+C$ ، و $4=\sin\dfrac{3\pi}{2}+C=-1+C \Rightarrow C=5$" "\n" r"$y=\sin x+5$",
  truth=(lambda Y_: Y_ - Y_.subs(x, 3*pi/2) + 4)(ig(cos(x), x)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v1d] 2024s #14: the magnitude of the position vector of a midpoint (options 3 root 2, 2 root 3, 2 root 6, 6 root 2);
# here G, H and |OM| = 5 root 3 (published: 3 root 5, 5 root 2, 3); options = the model's: |OM|, |OG + OH| (not halved),
# and the coefficient and the radicand swapped in both
Q('f20q38', U6[1], 'medium',
  r"إذا كانت: $G(5,\,-9,\,3)$ ، $H(-3,\,-5,\,7)$ ، وكانت $M$ نقطة منتصف $\overline{GH}$ ، فإنّ مقدار متجه الموقع للنقطة $M$ هو:",
  [O(r'5\sqrt{3}', 5*sqrt(3)), O(r'10\sqrt{3}', 10*sqrt(3)), O(r'3\sqrt{5}', 3*sqrt(5)), O(r'3\sqrt{10}', 3*sqrt(10))],
  r"$M=\left(\dfrac{5-3}{2},\ \dfrac{-9-5}{2},\ \dfrac{3+7}{2}\right)=(1,\,-7,\,5)$ ، و $|\overrightarrow{OM}|=\sqrt{1+49+25}=\sqrt{75}=5\sqrt3$",
  truth=((V(5, -9, 3) + V(-3, -5, 7))/2).norm(), tag='المتجهات: منتصف قطعة مستقيمة'),
# [v3d] 2025s #19: parallelogram with a, b on the sides, a point on a diagonal in a given ratio, a vector = k(...) -> k;
# published configurations: DM with M on AC (f6q41), CM with M on DB (n8q22), GN with N on HF (u6e5q6); here a new one: the
# vector from A, where a and b start, to M on the OTHER diagonal BD with BM:MD = 2:3, AM = a + (2/5)(b - a) = (1/5)(3a + 2b)
# -> k = 1/5 (+-1/3, +-3 is f8q40's set, +-1/5, +-5 is unused); options = k, -k (MA), 1/k, -1/k
Q('f20q39', U6[1], 'medium',
  r"في الشكل الآتي $ABCD$ متوازي أضلاع، فيه: $\overrightarrow{AB}=\vec{\mathbf{a}}$ ، $\overrightarrow{AD}=\vec{\mathbf{b}}$. إذا كانت النقطة $M$ تقع على القطر $\overline{BD}$ بحيث $BM:MD=2:3$ ، وكان: $\overrightarrow{AM}=k(3\vec{\mathbf{a}}+2\vec{\mathbf{b}})$ ، فإنّ قيمة الثابت $k$ هي:",
  [O(r'\frac{1}{5}', R(1, 5)), O(r'-\frac{1}{5}', -R(1, 5)), O('5', 5), O('-5', -5)],
  r"$\overrightarrow{BD}=\overrightarrow{BA}+\overrightarrow{AD}=-\vec{\mathbf{a}}+\vec{\mathbf{b}}$ ، و $\overrightarrow{BM}=\dfrac25\overrightarrow{BD}=-\dfrac25\vec{\mathbf{a}}+\dfrac25\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{AM}=\overrightarrow{AB}+\overrightarrow{BM}=\vec{\mathbf{a}}-\dfrac25\vec{\mathbf{a}}+\dfrac25\vec{\mathbf{b}}=\dfrac35\vec{\mathbf{a}}+\dfrac25\vec{\mathbf{b}}=\dfrac15(3\vec{\mathbf{a}}+2\vec{\mathbf{b}})$",
  truth=lambda: (lambda am_: solve(list(am_ - kq_20*Matrix([3, 2])), kq_20, dict=True)[0][kq_20])(Matrix([1, 0]) + R(2, 5)*(Matrix([0, 1]) - Matrix([1, 0]))),
  figure=figure('f20q39', poly_fig(PG39_20, [('B', 'C'), ('D', 'C'), ('B', 'D')],
                                   [('A', 'B', r'$\vec{\mathbf{a}}$', (0.0, -0.3)), ('A', 'D', r'$\vec{\mathbf{b}}$', (-0.38, 0.0))],
                                   {'A': (-0.22, -0.22), 'B': (0.06, -0.22), 'C': (0.08, 0.04), 'D': (-0.2, 0.06), 'M': (0.08, 0.1)},
                                   dashed=[('A', 'M')]), 3.6, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v6b] 2024s #15: |PQ| = |QR| with an unknown coordinate -> its two values; published: the unknown in the LAST point (N's y,
# R's z, R's x); here the unknown in the FIRST point, A(4, k, 1) with |AB| = |BC| = 7 (BC = <2, 6, -3>): (k + 2)^2 = 36;
# options = mirrored pairs as the model: right (-8, 4), the k - (-2) sign slip (-4, 8), the x and z parts of AB forgotten
# ((k + 2)^2 = 49: -9, 5), both (-5, 9)
Q('f20q40', U6[1], 'medium',
  r"إذا كانت: $A(4,\,k,\,1)\ ,\ B(1,\,-2,\,3)\ ,\ C(3,\,4,\,0)$ نقاطًا في الفضاء، وكان: $|\overrightarrow{AB}|=|\overrightarrow{BC}|$ ، فإنّ قِيَم الثابت $k$ هي:",
  [pair_opt(r'-8,\ 4', -8, 4), pair_opt(r'-4,\ 8', -4, 8), pair_opt(r'-9,\ 5', -9, 5), pair_opt(r'-5,\ 9', -5, 9)],
  r"$|\overrightarrow{BC}|^2=2^2+6^2+(-3)^2=49$ ، و $\overrightarrow{AB}=\langle -3,\ -2-k,\ 2\rangle$ ، فإنّ $|\overrightarrow{AB}|^2=9+(k+2)^2+4=13+(k+2)^2$" "\n"
  r"$13+(k+2)^2=49 \Rightarrow (k+2)^2=36 \Rightarrow k+2=\pm6 \Rightarrow k=4$ أو $k=-8$",
  truth=lambda: (lambda w_, u_: FiniteSet(*solve(w_.dot(w_) - u_.dot(u_), kq_20)))(V(1, -2, 3) - V(4, kq_20, 1), V(3, 4, 0) - V(1, -2, 3)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [v7b] 2025 #17: square ABCD from three vertices (figure, no coordinates) -> D = A + C - B; published: D from A, B, C in a
# square (n8q19) and in a parallelogram (f8q41); here a rectangle, and the missing vertex is B (A, C, D given): AB = DC,
# B = A + C - D; options = A + C - D, A + D - C (AB taken as CD), 2A - D (AB taken as DA), the vertex D
Q('f20q41', U6[1], 'medium',
  r"إذا كان الشكل الآتي يُمثّل المستطيل $ABCD$ الذي فيه: $A(4,\,1,\,4)$ ، $C(4,\,-4,\,5)$ ، $D(2,\,-1,\,3)$ ، فإنّ متجه الموقع للنقطة $B$ هو:",
  [vec_opt(6, -2, 6), vec_opt(2, 4, 2), vec_opt(6, 3, 5), vec_opt(2, -1, 3)],
  r"في المستطيل (وهو متوازي أضلاع) $ABCD$: $\overrightarrow{AB}=\overrightarrow{DC}=C-D=\langle 2,\,-3,\,2\rangle$" "\n"
  r"$B=A+\overrightarrow{AB}=\langle 4+2,\ 1-3,\ 4+2\rangle=\langle 6,\,-2,\,6\rangle$",
  truth=T3(V(4, 1, 4) + V(4, -4, 5) - V(2, -1, 3)),
  figure=figure('f20q41', poly_fig(RC41_20, [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A')], [],
                                   {'A': (-0.3, -0.25), 'B': (0.08, -0.25), 'C': (0.08, 0.04), 'D': (-0.3, 0.04)}), 3.4, 2.0),
  tag='متوازي الأضلاع في الفضاء'),
# [L2] 2023 #18: a point with one unknown coordinate lies on a line (use 1); published: the unknown in y or z with t from x
# (f3q43, u6e4q7, n7q22); here the unknown is the x-coordinate and t comes from y: 1 - 2t = -3 (z confirms t = 2); options =
# the 2x2 grid of the published siblings: t right (2) or sign-slipped (-2) x the line's point added or forgotten
Q('f20q42', U6[2], 'medium',
  r"إذا كانت النقطة $(c,\,-3,\,-2)$ تقع على المستقيم: $\vec{\mathbf{r}}=\langle -3,\,1,\,4\rangle+t\langle 2,\,-2,\,-3\rangle$ ، فإنّ قيمة الثابت $c$ هي:",
  [O('1', 1), O('-7', -7), O('4', 4), O('-4', -4)],
  r"نساوي المركبات: من $y$: $1-2t=-3 \Rightarrow t=2$ ، ومن $z$ للتحقّق: $4-3(2)=-2$ ✔" "\n"
  r"من $x$: $c=-3+2(2)=1$",
  truth=lambda: (lambda s_: s_[cc20])(solve(list(V(-3, 1, 4) + t*V(2, -2, -3) - V(cc20, -3, -2)), [t, cc20], dict=True)[0]),
  tag='نقطة على مستقيم وإيجاد ثابت'),
# [L4] 2025 #19: a cube in the ministry's drawing, the line through a named vertex and the centre of the cube; published:
# E and the centre of the top face (f2q42), C or A and the centre of the cube (n9q23, u6e5q8), G and A of a cuboid (u6e8q9);
# here G on the y-axis and N, the centre of the face OEAD (the face in the xz-plane), edge 4; options = the grid of u6e5q8:
# direction N - G or the position vector of N x through G or through G misread as (4, 0, 0) (x and y swapped)
IndexQ('f20q43', U6[2], 'medium',
  r"في الشكل الآتي مكعّب طول حرفه $4$ وحدات، أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. إذا كانت $N$ مركز الوجه $OEAD$ ، فإنّ معادلة متجهة للمستقيم المارّ بالرأس $G$ والنقطة $N$ هي:",
  [line_opt((0, 4, 0), (1, -2, 1)), line_opt((0, 4, 0), (1, 0, 1)), line_opt((4, 0, 0), (-1, 0, 1)), line_opt((4, 0, 0), (1, 0, 1))],
  r"من الشكل: $G(0,\,4,\,0)$ ، والوجه $OEAD$ يقع في المستوى $xz$ ، ومركزه منتصف $\overline{OA}$ حيث $A(4,\,0,\,4)$: $N(2,\,0,\,2)$" "\n"
  r"$\overrightarrow{GN}=\langle 2,\,-4,\,2\rangle=2\langle 1,\,-2,\,1\rangle$ ، فمعادلة المستقيم: $\vec{\mathbf{r}}=\langle 0,4,0\rangle+t\langle 1,-2,1\rangle$",
  truth=lambda vals: only(vals, lambda ln: on_line(G43_20, ln) and on_line(N43_20, ln)),
  figure=figure('f20q43', iso_box(4, 4, 4, marks=[('N', N43_20, (0.0, 0.075))]), 3.4, 3.4),
  tag='المستقيم المار بنقطتين من شكل ثلاثي الأبعاد'),
# [D5] 2026 #45: triangle area from two side vectors whose dot product is zero (the right angle not stated); use 3: the right
# angle at B with AB and CB given (both point INTO B; BA . BC = AB . CB = 0); legs 11 and 22 (published 6 & 12, 6 & 9, 6 & 15,
# 7 & 14, 9 & 18, 9 & 12, 3 & 12); options = the model's list: (1/2)|AB||CB|, without the 1/2, the two lengths added, |AB|
# taken as the sum of its components (5)
Q('f20q44', U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{AB}=\langle 9,\,-6,\,2\rangle$ ، $\overrightarrow{CB}=\langle 4,\,12,\,18\rangle$ ، فإنّ مساحته بالوحدات المربعة تساوي:",
  [O('121', 121), O('242', 242), O('33', 33), O('55', 55)],
  r"$\overrightarrow{AB}\cdot\overrightarrow{CB}=36-72+36=0$ ، و $\overrightarrow{BA}\cdot\overrightarrow{BC}=(-\overrightarrow{AB})\cdot(-\overrightarrow{CB})=0$ ، إذن الزاوية $B$ قائمة" "\n"
  r"$|\overrightarrow{AB}|=\sqrt{81+36+4}=11$ ، $|\overrightarrow{CB}|=\sqrt{16+144+324}=22$ ، والمساحة $\dfrac12\times11\times22=121$",
  truth=(lambda u_, v_: (u_.cross(v_)).norm()/2)(V(9, -6, 2), V(4, 12, 18)), tag='مساحة مثلث باستعمال الضرب القياسي'),
# [D10] E (expected; the book: properties of the dot product, a . a = |a|^2), template 2026 #43: published |a - b| from |a|,
# |b|, a . b (f7q45), (2a - b) . (a + 3b) (n4q24), the angle from |a + b| (n5q24); here |2a - b| with |a| = 2, |b| = 5,
# a . b = 3 (the directive's form): 4|a|^2 - 4 a.b + |b|^2 = 29; options = the cross term with its sign (sqrt 29), forgotten
# (sqrt 41), with the wrong sign (sqrt 53), not doubled (sqrt 35)
Q('f20q45', U6[3], 'medium',
  r"إذا كان: $|\vec{\mathbf{a}}|=2$ ، $|\vec{\mathbf{b}}|=5$ ، $\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=3$ ، فإنّ $|2\vec{\mathbf{a}}-\vec{\mathbf{b}}|$ يساوي:",
  [O(r'\sqrt{29}', sqrt(29)), O(r'\sqrt{41}', sqrt(41)), O(r'\sqrt{53}', sqrt(53)), O(r'\sqrt{35}', sqrt(35))],
  r"$|2\vec{\mathbf{a}}-\vec{\mathbf{b}}|^2=(2\vec{\mathbf{a}}-\vec{\mathbf{b}})\cdot(2\vec{\mathbf{a}}-\vec{\mathbf{b}})=4|\vec{\mathbf{a}}|^2-4\,\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}+|\vec{\mathbf{b}}|^2=16-12+25=29$ ، إذن $|2\vec{\mathbf{a}}-\vec{\mathbf{b}}|=\sqrt{29}$",
  truth=(2*V(2, 0, 0) - V(R(3, 2), sqrt(91)/2, 0)).norm(), tag='خصائص الضرب القياسي'),
# ---------------- unit 7
# [G6] E (expected; the book: cumulative geometric probabilities, P(X <= k) = 1 - (1 - p)^k), template 2023 #21: a salesman
# calls customers until the first sale, p = 0.2, at most 3 calls; options = 1 - q^3, q^3 (the complement P(X > 3)), 1 - q^2
# (one trial too few), q^2 p (exactly the third call)
Q('f20q46', U7[1], 'medium',
  r"يتّصل مندوب مبيعات بالزبائن هاتفيًّا واحدًا تلو الآخر، ويتوقّف عند أوّل زبون يوافق على الشراء. إذا كان احتمال موافقة الزبون الواحد على الشراء هو $0.2$ ، فإنّ احتمال أن يتوقّف المندوب بعد $3$ اتصالات على الأكثر هو:",
  [D('0.488'), D('0.512'), D('0.36'), D('0.128')],
  r"$X\sim Geo(0.2)$: يحتاج إلى أكثر من $3$ اتصالات فقط إذا رفض الزبائن الثلاثة الأوائل: $P(X>3)=(0.8)^3=0.512$" "\n"
  r"$P(X\le3)=1-P(X>3)=1-0.512=0.488$",
  truth=sum(geo(R(1, 5), k_) for k_ in range(1, 4)), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B1] 2026 #47: quality control, 7 chips, 10 % defective, rejected when 2 or more are defective (0.1497); use 3: rejected if
# 3 or more with a small n (two terms, as the model's two), a new context (a second-hand bookshop, samples of 4 books, 20 %
# damaged); options = P(X >= 3), P(X <= 2) (the complement: the box kept), P(X = 3) (X = 4 forgotten), P(X >= 2) (the
# cut-off one too low)
Q('f20q47', U7[1], 'medium',
  r"يشتري صاحب مكتبة للكتب المستعملة الكتبَ في صناديق، ويفحص عيّنة عشوائية مكوّنة من $4$ كتب من كلّ صندوق، ويرفض الصندوق إذا وُجدت في العيّنة $3$ كتب تالفة فأكثر. إذا كانت نسبة الكتب التالفة في الصناديق $20\%$ ، فإنّ احتمال رفض الصندوق هو:",
  [D('0.0272'), D('0.9728'), D('0.0256'), D('0.1808')],
  r"$X\sim B(4,\,0.2)$: $P(X\ge3)=P(X=3)+P(X=4)=\binom43(0.2)^3(0.8)+(0.2)^4=0.0256+0.0016=0.0272$",
  truth=binom(4, R(1, 5), 3) + binom(4, R(1, 5), 4), tag='توزيع ذي الحدين: احتمال «على الأقل»'),
# [N3] 2026r #24: symmetry of the normal curve without a table; use 3, the third ask: P(X > mu + c) = a given -> P(X > mu - c)
# = 1 - a (paper 15 took the interval); a numeric mean, lemon seedlings N(30, sigma^2), P(X > 34) = 0.31 -> P(X > 26) (paper 19's set is 0.23);
# options = 1 - a, a, 1 - 2a, 2a
Q('f20q48', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(30,\,\sigma^2)$ على أطوال شتلات الليمون (بالسنتيمتر) في أحد المشاتل. إذا كان: $P(X>34)=0.31$ ، فإنّ $P(X>26)$ هو:",
  [D('0.69'), D('0.31'), D('0.38'), D('0.62')],
  r"$34=30+4$ و $26=30-4$ متماثلتان حول الوسط $30$ ، إذن $P(X<26)=P(X>34)=0.31$" "\n" r"$P(X>26)=1-P(X<26)=1-0.31=0.69$",
  truth=lambda: (lambda s_: R(str(round(float(1 - (1 + erf((26 - 30)/(s_*sqrt(2))))/2), 4))))(4/(sqrt(2)*erfinv(R(38, 100)))),
  tag='التوزيع الطبيعي: التماثل'),
# [N6] 2026 #49: P(-k/c < Z < k/c) given -> k; use 3, the model's Z form with c = 30 (published c = 12, 5, 8, 20, 10, 6, 15, 7,
# 4; paper 16: the X form) and P = 0.8064 (z = 1.3, unused); options = c z (right), c times the neighbouring entry 1.4, the
# probability looked up directly (closest entry 0.8051: z = 0.86), c/z (the equation inverted)
Q('f20q49', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P\left(-\dfrac{k}{30}<Z<\dfrac{k}{30}\right)=0.8064$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('39', 39), O('42', 42), D('25.8'), D('23.08')],
  r"$2P\left(Z<\dfrac{k}{30}\right)-1=0.8064 \Rightarrow P\left(Z<\dfrac{k}{30}\right)=0.9032$ ، ومن الجدول $\dfrac{k}{30}=1.3$ ، إذن $k=39$",
  truth=lambda: 30*zclosest((1 + R(8064, 10000))/2, ZS20),
  lead=ztable_note([49, 50], *ZS20), group=2, tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
# [N8] 2023s #25: X ~ N(mu, mu^2/4) -> P(X > 2 mu) from the table (z = 2); use 1 (P(X > 2 mu)) with the variance 25 mu^2/36
# (sigma = 5 mu/6, z = 1.2; published z: 2, 1.25, 1.5, -2.5); options = the model's grid: z right (1.2) or the factor of
# sigma inverted (5/6 = 0.83) x the complement or the table value
Q('f20q50', U7[2], 'hard',
  r"إذا كان: $X\sim N\left(\mu,\,\dfrac{25\mu^{2}}{36}\right)$ ، حيث $\mu>0$ ، فإنّ قيمة $P(X>2\mu)$ تساوي:",
  [D('0.1151'), D('0.8849'), D('0.2033'), D('0.7967')],
  r"$\sigma=\dfrac{5\mu}{6}$ ، و $z=\dfrac{2\mu-\mu}{\frac{5\mu}{6}}=\dfrac65=1.2$ ، إذن $P(X>2\mu)=1-P(Z<1.2)=1-0.8849=0.1151$",
  truth=lambda: 1 - Ph(simplify((2*mu20 - mu20)/sqrt(25*mu20**2/36))), tag='التوزيع الطبيعي: حساب احتمال'),
]
