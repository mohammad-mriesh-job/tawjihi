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
k36_20 = Symbol('k', real=True)                  # item 36: the dividing line x = k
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
# [n25-29] NEW idea (not in papers 1-10; first form f25q29): a double-angle identity used to cancel a denominator before integrating; source: as f25q29
# (2008 book u5-l1, integrals with an identity first); template 2026 #28 (a definite integral of a trig function after an identity): here the SINE form,
# sin 2x = 2 sin x cos x, so sin 2x/cos x = 2 sin x, in a DEFINITE integral on [0, pi/3] -> [-2 cos x] = 1 (f25q29: (1 - cos 2x)/sin x = 2 sin x,
# indefinite); options = 2x2 grid: the sign of the integral of sin (-cos x, slipped to +cos x) x the 2 of 2 sin x cos x kept or lost (sin 2x taken as
# sin x cos x)
Q('f20q27', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{3}}«0»\,dx$ هي:", (r'\frac{\sin 2x}{\cos x}', sin(2*x)/cos(x))),
  [O('1', 1), O('-1', -1), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{2}', -R(1, 2))],
  r"$\sin2x=2\sin x\cos x$ ، إذن $\dfrac{\sin2x}{\cos x}=\dfrac{2\sin x\cos x}{\cos x}=2\sin x$" "\n"
  r"$\displaystyle\int_0^{\frac{\pi}{3}}2\sin x\,dx=\Big[-2\cos x\Big]_0^{\frac{\pi}{3}}=-2\left(\frac12\right)+2(1)=1$",
  truth=num(Integral(sin(2*x)/cos(x), (x, 0, pi/3))), tag='تكامل باستعمال متطابقات ضعف الزاوية'),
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
# [n23-30] NEW idea (not in papers 1-10; first form f23q30): the laws of exponents first (two exponentials with the same exponent make one, a^x b^x =
# (ab)^x), then the integral of a^x; source: as f23q30 (2008 book u5-l1, integrals of exponential functions: simplify first); template 2026 #27 (an
# exponential whose answer carries ln a in the denominator): here one factor is e^x, 2^x e^x = (2e)^x with ln(2e) = 1 + ln 2 (f23q30: 5^x 2^x = 10^x,
# ln 10); options = 2x2 grid: the logarithm of the base 2e (1 + ln 2) or ln e forgotten (ln 2) x divided by it or multiplied by it
Q('f20q29', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'2^{x}\,e^{x}', 2**x*exp(x))),
  [A(r'\frac{(2e)^{x}}{1+\ln 2}+C', (2*E)**x/(1 + log(2))), A(r'\frac{(2e)^{x}}{\ln 2}+C', (2*E)**x/log(2)),
   A(r'(2e)^{x}(1+\ln 2)+C', (2*E)**x*(1 + log(2))), A(r'(2e)^{x}\ln 2+C', (2*E)**x*log(2))],
  r"$2^xe^x=(2e)^x$ ، وهو اقتران أسّي أساسه $2e$ ، و $\ln(2e)=\ln2+\ln e=1+\ln2$" "\n"
  r"$\displaystyle\int(2e)^x\,dx=\frac{(2e)^x}{\ln(2e)}+C=\frac{(2e)^x}{1+\ln2}+C$",
  truth=2**x*exp(x), tag='تكامل الاقتران الأسي'),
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
# [n28-36] NEW idea (not in papers 1-10; first form f28q36): the vertical line x = k that divides the area under a curve into two equal areas -> k; source:
# as f28q36 (the 2008 book, areas: a line dividing a region); template 2026 #35 (the area under 4/x from 1 to a equals 12 -> a): here an EXPONENTIAL,
# e^x between x = 0 and x = ln 5 (the whole area 5 - 1 = 4, each part 2: e^k - 1 = 2 -> k = ln 3; f28q36: 5/x on [3, 27]); options = list: the right k,
# the midpoint of [0, ln 5] (halving the interval, not the area: ln sqrt5), e^0 = 1 dropped in the whole area and in the part (e^k = 5/2), e^0 = 1 dropped
# in the part only (e^k = 2)
Q('f20q36', U5[5], 'medium',
  F(r"إذا كان المستقيم $x=k$ يقسم المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيمين: $x=0\ ,\ x=\ln 5$ إلى منطقتين متساويتين في المساحة، فإنّ قيمة الثابت $k$ هي:", (r'e^{x}', exp(x))),
  [O(r'\ln 3', log(3)), O(r'\ln\sqrt{5}', log(sqrt(5))), O(r'\ln\frac{5}{2}', log(R(5, 2))), O(r'\ln 2', log(2))],
  r"المساحة كلها: $\displaystyle\int_0^{\ln5}e^x\,dx=e^{\ln5}-e^0=5-1=4$ ، فمساحة كل جزء $2$" "\n"
  r"$\displaystyle\int_0^{k}e^x\,dx=e^k-1=2 \Rightarrow e^k=3 \Rightarrow k=\ln3$",
  truth=lambda: solve(ig(exp(x), (x, 0, k36_20)) - ig(exp(x), (x, k36_20, log(5))), k36_20)[0], tag='المساحة: إيجاد ثابت'),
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
# [n23-43] NEW idea (not in papers 1-10; first form f23q43): the point of a line at a given distance from the line's own point (AP = t d, |t||d| = the
# distance); source: as f23q43 (the 2008 book, lines in space); template 2024 #18 / 2026r #14 (a vector of a given magnitude along v): here the point is
# chosen by the SIGN OF A COORDINATE (its z positive), which picks the NEGATIVE root: |d| = 7 and |AP| = 14 give t = +-2, and z = 2 - 6t > 0 only for
# t = -2 (f23q43: t > 0 picks the positive root, |d| = 3, distance 9); options = 2x2 grid: t = -2 or the other root t = 2 (the condition ignored, the
# positive root taken by habit) x the line's point A added or forgotten (the vector AP = -2d given as P)
Q('f20q42', U6[2], 'medium',
  r"إذا كانت $P$ نقطة تقع على المستقيم: $\vec{\mathbf{r}}=\langle 1,\,4,\,2\rangle+t\langle 3,\,-2,\,-6\rangle$ ، وتبعد $14$ وحدة عن النقطة $A(1,\,4,\,2)$ ، وكان الإحداثي $z$ للنقطة $P$ موجبًا، فإنّ إحداثيات النقطة $P$ هي:",
  [pt_opt(-5, 8, 14), pt_opt(7, 0, -10), pt_opt(-6, 4, 12), pt_opt(6, -4, -12)],
  r"$\overrightarrow{AP}=t\langle 3,\,-2,\,-6\rangle$ ، و $|\overrightarrow{AP}|=|t|\sqrt{9+4+36}=7|t|=14 \Rightarrow t=\pm2$" "\n"
  r"$t=-2$: $P=(1-6,\ 4+4,\ 2+12)=(-5,\,8,\,14)$ ، وإحداثيها $z$ موجب ✔ (أمّا $t=2$ فتعطي $(7,\,0,\,-10)$)",
  truth=lambda: (lambda t_: T3(V(1, 4, 2) + t_*V(3, -2, -6)))(
      [r_ for r_ in solve((t*V(3, -2, -6)).dot(t*V(3, -2, -6)) - 196, t) if 2 - 6*r_ > 0][0]),
  tag='نقطة على مستقيم على بعد معلوم'),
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
# [n26-45] NEW idea (not in papers 1-10; first form f26q45): a vector perpendicular to BOTH given vectors (two dot products, each zero); source: as f26q45
# (the 2008 book, the dot product lesson); template 2023 #19 (perpendicular vectors: the dot product is zero -> a constant): here the vector has two
# UNKNOWN components, w = <a, b, 4> perpendicular to u = <2, 0, -3> and v = <0, 4, 1>, each dot product gives one unknown (2a - 12 = 0, 4b + 4 = 0;
# f26q45: which of four given vectors); options = 2x2 grid: perpendicular to u or not x perpendicular to v or not (the sign of a, the sign of b)
Q('f20q44', U6[3], 'medium',
  r"إذا كان المتجه $\vec{\mathbf{w}}=\langle a,\,b,\,4\rangle$ يُعامد كلًّا من المتجهين: $\vec{\mathbf{u}}=\langle 2,\,0,\,-3\rangle$ ، $\vec{\mathbf{v}}=\langle 0,\,4,\,1\rangle$ ، فإنّ المتجه $\vec{\mathbf{w}}$ هو:",
  [vec_opt(6, -1, 4), vec_opt(-6, -1, 4), vec_opt(6, 1, 4), vec_opt(-6, 1, 4)],
  r"$\vec{\mathbf{w}}\cdot\vec{\mathbf{u}}=2a+0-12=0 \Rightarrow a=6$" "\n"
  r"$\vec{\mathbf{w}}\cdot\vec{\mathbf{v}}=0+4b+4=0 \Rightarrow b=-1$ ، إذن $\vec{\mathbf{w}}=\langle 6,\,-1,\,4\rangle$",
  truth=lambda: (lambda s_: T3(V(s_[a], s_[b], 4)))(solve([V(a, b, 4).dot(V(2, 0, -3)), V(a, b, 4).dot(V(0, 4, 1))], [a, b], dict=True)[0]),
  tag='متجه يعامد متجهين معلومين'),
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
# [n25-48] NEW idea (not in papers 1-10; first form f25q48): the expected NUMBER of individuals, N x P, with the normal table; source: as f25q48 (the 2008
# book, the normal distribution: the expected number of individuals); template 2026 #49 (an interval symmetric about the mean, P(-z < Z < z) = 2P(Z < z) - 1)
# with the count of f25q48: here a SYMMETRIC INTERVAL, 2500 chickens with masses N(2, 0.25^2) kg between 1.65 and 2.35 kg -> z = +-1.4, P = 2(0.9192) - 1 =
# 0.8384 -> 2096 (f25q48: the upper tail, 600 cows; f16q49: the lower tail, 5000 bottles); options = 2x2 grid: both sides of the interval or one side only
# (P(Z < 1.4) = 0.9192: 2298) x the asked part or its complement (404, 202)
Q('f20q49', U7[2], 'medium',
  r"تُربّي مزرعة دواجن $2500$ دجاجة، وتتوزّع كتل الدجاجات فيها توزيعًا طبيعيًّا وسطه الحسابي $2\ \text{kg}$ وانحرافه المعياري $0.25\ \text{kg}$. العدد المتوقَّع للدجاجات التي تتراوح كتلها بين $1.65\ \text{kg}$ و $2.35\ \text{kg}$ هو:",
  [O('2096', 2096), O('2298', 2298), O('404', 404), O('202', 202)],
  r"$z_1=\dfrac{1.65-2}{0.25}=-1.4$ ، $z_2=\dfrac{2.35-2}{0.25}=1.4$" "\n"
  r"$P(-1.4<Z<1.4)=2P(Z<1.4)-1=2(0.9192)-1=0.8384$ ، والعدد المتوقَّع $2500\times0.8384=2096$ دجاجة",
  truth=lambda: 2500*(Ph(R(235 - 200, 25)) - Ph(R(165 - 200, 25))),
  lead=ztable_note([49, 50], *ZS20), group=2, tag='التوزيع الطبيعي: العدد المتوقع من الجدول'),
# [N8] 2023s #25: X ~ N(mu, mu^2/4) -> P(X > 2 mu) from the table (z = 2); use 1 (P(X > 2 mu)) with the variance 25 mu^2/36
# (sigma = 5 mu/6, z = 1.2; published z: 2, 1.25, 1.5, -2.5); options = the model's grid: z right (1.2) or the factor of
# sigma inverted (5/6 = 0.83) x the complement or the table value
Q('f20q50', U7[2], 'hard',
  r"إذا كان: $X\sim N\left(\mu,\,\dfrac{25\mu^{2}}{36}\right)$ ، حيث $\mu>0$ ، فإنّ قيمة $P(X>2\mu)$ تساوي:",
  [D('0.1151'), D('0.8849'), D('0.2033'), D('0.7967')],
  r"$\sigma=\dfrac{5\mu}{6}$ ، و $z=\dfrac{2\mu-\mu}{\frac{5\mu}{6}}=\dfrac65=1.2$ ، إذن $P(X>2\mu)=1-P(Z<1.2)=1-0.8849=0.1151$",
  truth=lambda: 1 - Ph(simplify((2*mu20 - mu20)/sqrt(25*mu20**2/36))), tag='التوزيع الطبيعي: حساب احتمال'),
]
