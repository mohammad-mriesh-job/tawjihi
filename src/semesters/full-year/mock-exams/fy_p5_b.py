"""Full-year mock paper 5, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

C5 = Symbol('C')                                         # item 37: the constant of the general solution
q5 = Symbol('q')                                         # item 42: the second coefficient
pp5 = Symbol('pp', positive=True)                        # item 48: the success probability
vt29_5 = [(0, 1), (2, 3), (3, 3), (5, 0), (6, -1), (7, 0)]       # item 29: the velocity-time graph
pw30_5 = [(1, 0), (2, 2), (3, 2), (4, 0), (5, -2), (7, -2)]      # item 30: the graph of f
pg39_5 = plane_pts((0.0, 0.0), (0.5, 0.0), (0.16, 0.42),          # item 39: parallelogram JKLM, Y the centre, LZ = ML/4
                   {'J': 0, 'K': 8*va, 'L': 8*va + 6*vb, 'M': 6*vb, 'Y': 4*va + 3*vb, 'Z': 10*va + 6*vb})
A42_5, B42_5 = V(-2, 1, 0), V(3, 2, -1)

B5 = [
# ---------------- unit 5
# [x5] 2024s #1: definite integral of (1/a)^(kx + b) (a base below 1); here (1/4)^(x - 1) on [-1, 1] (the published ones
# are (1/2)^(3x - 3) and (1/3)^(2x - 2) on [0, 1], where the exponent vanishes at the upper limit); options = the model's
# grid: the sign of ln(1/4) = -ln 4 kept or lost x the lower limit subtracted or forgotten
Q('f5q26', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{-1}^{1}«0»\,dx$ هي:", (r'\left(\frac{1}{4}\right)^{x-1}', R(1, 4)**(x - 1))),
  [O(r'\frac{15}{\ln 4}', 15/log(4)), O(r'-\frac{15}{\ln 4}', -15/log(4)), O(r'-\frac{1}{\ln 4}', -1/log(4)), O(r'\frac{1}{\ln 4}', 1/log(4))],
  r"$\displaystyle\int\left(\frac14\right)^{x-1}dx=\frac{\left(\frac14\right)^{x-1}}{\ln\frac14}=-\frac{\left(\frac14\right)^{x-1}}{\ln4}$" "\n"
  r"$\left[-\dfrac{\left(\frac14\right)^{x-1}}{\ln4}\right]_{-1}^{1}=-\dfrac{1}{\ln4}+\dfrac{16}{\ln4}=\dfrac{15}{\ln4}$",
  truth=ig(R(1, 4)**(x - 1), (x, -1, 1)), tag='التكامل المحدود للاقتران الأسي'),
# [b1] 2023 #4: integral of |linear| on an interval where the inside keeps one sign (no split); here |x - 5| on [1, 3]
# (x - 5 < 0 there, so |x - 5| = 5 - x); options = +-k pairs: the absolute value dropped (the negative) x the 1/2 of
# x^2/2 forgotten ([5x - x^2] from 1 to 3 = 2): 6, -6, 2, -2
Q('f5q27', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{1}^{3}«0»\,dx$ هي:", (r'\left|x-5\right|', Abs(x - 5))),
  [O('6', 6), O('-6', -6), O('2', 2), O('-2', -2)],
  r"على الفترة $[1,\,3]$ يكون $x-5<0$ ، إذن $|x-5|=5-x$" "\n"
  r"$\displaystyle\int_1^3(5-x)\,dx=\left[5x-\frac{x^2}{2}\right]_1^3=\frac{21}{2}-\frac92=6$",
  truth=num(Integral(Abs(x - 5), (x, 1, 3))), tag='التكامل المحدود: القيمة المطلقة'),
# [p1] 2024s #6: P' = -0.42 e^(-0.06t), P(0) = 548 -> P(t); use 2 (growth) in a new context: the number of electric cars
# in a city (thousands), N' = 0.24 e^(0.06t), N(0) = 12; options = decimal slip in 0.24/0.06 (4 vs 0.4) x the constant
# adjusted with e^0 = 1 or taken as the initial value
IndexQ('f5q28', U5[1], 'medium',
  F(r"في دراسة لانتشار السيارات الكهربائية في إحدى المدن، تبيّن أنّ عددها $N(t)$ (بالآلاف) يتغيّر بمعدّل $N'(t)=«0»$ ، حيث $t$ الزمن بالسنوات منذ بدء الدراسة. إذا كان عدد السيارات الكهربائية في المدينة عند بدء الدراسة $12$ ألف سيارة، فإنّ قاعدة الاقتران $N(t)$ هي:",
    (r'0.24e^{0.06t}', R(24, 100)*exp(R(6, 100)*t))),
  [O(r'N(t)=4e^{0.06t}+8', 4*exp(R(6, 100)*t) + 8, 'eq'), O(r'N(t)=4e^{0.06t}+12', 4*exp(R(6, 100)*t) + 12, 'eq'),
   O(r'N(t)=0.4e^{0.06t}+11.6', R(4, 10)*exp(R(6, 100)*t) + R(116, 10), 'eq'), O(r'N(t)=0.4e^{0.06t}+12', R(4, 10)*exp(R(6, 100)*t) + 12, 'eq')],
  r"$N(t)=\displaystyle\int0.24e^{0.06t}dt=\frac{0.24}{0.06}e^{0.06t}+C=4e^{0.06t}+C$ ، و $N(0)=4+C=12 \Rightarrow C=8$",
  truth=lambda vals: only(vals, lambda N_: ode_t_ok(N_, R(24, 100)*exp(R(6, 100)*t), 0, 12)),
  tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [v1] 2026r #11 / 2023 #12: v-t graph and the start -> the final position; use 2: the options consecutive integers as
# 2026r #11 (start x = 1 and a part below the axis of area 1); a new shape: v starts at 1 m/s, rises to 3, stays, falls
# to 0 at t = 5, then a backward motion (-1 m/s at t = 6, at rest at t = 7); options = start + displacement (10),
# displacement (9), distance (11), start + distance (12)
Q('f5q29', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة $[0,\,7]$. إذا بدأ الجسم الحركة من $x=1$ عندما $t=0$ ، فإنّ الموقع النهائي للجسم هو:",
  [O('10', 10, units='m'), O('9', 9, units='m'), O('11', 11, units='m'), O('12', 12, units='m')],
  r"المساحة فوق محور $t$: $\frac{1+3}{2}(2)+3(1)+\frac12(2)(3)=4+3+3=10$ ، وتحته: $\frac12(2)(1)=1$" "\n"
  r"الإزاحة $10-1=9$ ، والموقع النهائي $1+9=10\ \text{m}$",
  truth=1 + pw_integral(vt29_5, 0, 7), figure=figure('f5q29', vt5(vt29_5, 7, -1, 3), 4.0, 3.0),
  tag='الحركة من منحنى السرعة–الزمن'),
# [o4] E (old curriculum: 2022s #3, 2021s #16: the integral of f and of |f| from a piecewise-linear graph; 2023o #8),
# template 2024 #4: here f on [1, 7], above the axis on [1, 4] (area 4) and below it on [4, 7] (area 5), the reverse
# order of u5e17q5; options = the signed integral (-1), the total area (9), |integral| (1), the area above the axis only (4)
Q('f5q30', U5[1], 'medium',
  r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى الاقتران $f$ في الفترة $[1,\,7]$ ، فإنّ قيمة $\displaystyle\int_{1}^{7}f(x)\,dx$ هي:",
  [O('-1', -1), O('9', 9), O('1', 1), O('4', 4)],
  r"فوق المحور $x$ (من $1$ إلى $4$): مثلث $\frac12(1)(2)=1$ ، ومستطيل $1\times2=2$ ، ومثلث $\frac12(1)(2)=1$ ، المجموع $4$" "\n"
  r"تحته (من $4$ إلى $7$): مثلث $\frac12(1)(2)=1$ ، ومستطيل $2\times2=4$ ، المجموع $5$" "\n"
  r"$\displaystyle\int_{1}^{7}f(x)\,dx=4-5=-1$",
  truth=pw_integral(pw30_5, 1, 7),
  figure=figure('f5q30', pw_graph(pw30_5, (-0.6, 7.8), (-2.8, 2.9), range(0, 8), range(-2, 3), (2.1, 2.3)), 3.9, 2.9),
  tag='التكامل المحدود: اقتران متعدد القاعدة'),
# [q3] 2025s #8: (x^2 - 2x + 1)^3/x^8 = (1 - 1/x)^6/x^2, u = 1 - 1/x; every (x^2 -+ 2x + 1)^k with k = 2, 3, 4 is published
# or the mirror image (x -> -x) of a published one, so here the square of 2x - 1: (4x^2 - 4x + 1)^3/x^8 = (2 - 1/x)^6/x^2,
# u = 2 - 1/x (du = +dx/x^2, no chain factor, as in the model); options = sign (du) x power raised (7) or not (6)
Q('f5q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{(4x^{2}-4x+1)^{3}}{x^{8}}', (4*x**2 - 4*x + 1)**3/x**8)),
  [A(r'\frac{1}{7}\left(2-\frac{1}{x}\right)^{7}+C', (2 - 1/x)**7/7), A(r'-\frac{1}{7}\left(2-\frac{1}{x}\right)^{7}+C', -(2 - 1/x)**7/7),
   A(r'\frac{1}{6}\left(2-\frac{1}{x}\right)^{6}+C', (2 - 1/x)**6/6), A(r'-\frac{1}{6}\left(2-\frac{1}{x}\right)^{6}+C', -(2 - 1/x)**6/6)],
  r"$4x^2-4x+1=(2x-1)^2$ ، إذن $\dfrac{(2x-1)^6}{x^8}=\left(\dfrac{2x-1}{x}\right)^6\cdot\dfrac{1}{x^2}=\left(2-\dfrac1x\right)^6\cdot\dfrac{1}{x^2}$" "\n"
  r"$u=2-\dfrac1x \Rightarrow du=\dfrac{1}{x^2}\,dx$: $\displaystyle\int u^6\,du=\frac{u^7}{7}+C=\frac17\left(2-\frac1x\right)^7+C$",
  truth=(4*x**2 - 4*x + 1)**3/x**8, tag='التكامل بالتعويض بعد التبسيط'),
# [l3] 2024s #3: 3x/(1 - 2x^2) -> -(3/4) ln|1 - 2x^2|; here 4x/(5 - 2x^2) (du = -4x dx, so the coefficient is -1);
# options = sign of du x divided by the derivative's 4 or by the coefficient of x^2 only (2)
Q('f5q32', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4x}{5-2x^{2}}', 4*x/(5 - 2*x**2))),
  [A(r'-\ln\left|5-2x^{2}\right|+C', -log(5 - 2*x**2)), A(r'\ln\left|5-2x^{2}\right|+C', log(5 - 2*x**2)),
   A(r'-2\ln\left|5-2x^{2}\right|+C', -2*log(5 - 2*x**2)), A(r'2\ln\left|5-2x^{2}\right|+C', 2*log(5 - 2*x**2))],
  r"$u=5-2x^2 \Rightarrow du=-4x\,dx$ ، أي $4x\,dx=-du$" "\n"
  r"$\displaystyle\int\frac{4x}{5-2x^2}\,dx=-\int\frac{du}{u}=-\ln|5-2x^2|+C$",
  truth=4*x/(5 - 2*x**2), tag='التكامل بالتعويض: لوغاريتمات'),
# [f2] 2024s #11: (2x + 1)/(x - x^2), a factor 1 - x (use 1); here (3x + 5)/(5x - x^2) = 1/x + 4/(5 - x) (u5e13q8 is
# (x + 6)/(3x - x^2), u5e10q7 (x + 3)/(2x - x^2)); options = constants swapped x sign of the second term (the chain factor
# -1 of the integral of 1/(5 - x) forgotten)
Q('f5q33', U5[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3x+5}{5x-x^{2}}', (3*x + 5)/(5*x - x**2))),
  [A(r'\ln\left|x\right|-4\ln\left|5-x\right|+C', log(x) - 4*log(5 - x)), A(r'\ln\left|x\right|+4\ln\left|5-x\right|+C', log(x) + 4*log(5 - x)),
   A(r'4\ln\left|x\right|-\ln\left|5-x\right|+C', 4*log(x) - log(5 - x)), A(r'4\ln\left|x\right|+\ln\left|5-x\right|+C', 4*log(x) + log(5 - x))],
  r"$5x-x^2=x(5-x)$ ، و $\dfrac{3x+5}{x(5-x)}=\dfrac{A}{x}+\dfrac{B}{5-x} \Rightarrow 3x+5=A(5-x)+Bx$" "\n"
  r"عند $x=0$: $5=5A \Rightarrow A=1$ ، وعند $x=5$: $20=5B \Rightarrow B=4$" "\n"
  r"$\displaystyle\int\left(\frac1x+\frac{4}{5-x}\right)dx=\ln|x|-4\ln|5-x|+C$",
  truth=(3*x + 5)/(5*x - x**2), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h1] 2026 #34: sec^2(sqrt x) by the substitution u = sqrt x, then parts; use 1: a trig function of sqrt x (cos sqrt x,
# sin sqrt x, cos 2 sqrt x and sin 2 sqrt x are all published: n1q13, n6q12, n8q12, u5e20q9), so here cos(sqrt(x)/2):
# dx = 2u du, then parts on 2u cos(u/2) (one chain factor in each integration, as n8q12); options = signs of the two terms
Q('f5q34', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cos\left(\frac{\sqrt{x}}{2}\right)', cos(sqrt(x)/2))),
  [A(r'4\sqrt{x}\,\sin\left(\frac{\sqrt{x}}{2}\right)+8\cos\left(\frac{\sqrt{x}}{2}\right)+C', 4*sqrt(x)*sin(sqrt(x)/2) + 8*cos(sqrt(x)/2)),
   A(r'4\sqrt{x}\,\sin\left(\frac{\sqrt{x}}{2}\right)-8\cos\left(\frac{\sqrt{x}}{2}\right)+C', 4*sqrt(x)*sin(sqrt(x)/2) - 8*cos(sqrt(x)/2)),
   A(r'-4\sqrt{x}\,\sin\left(\frac{\sqrt{x}}{2}\right)+8\cos\left(\frac{\sqrt{x}}{2}\right)+C', -4*sqrt(x)*sin(sqrt(x)/2) + 8*cos(sqrt(x)/2)),
   A(r'-4\sqrt{x}\,\sin\left(\frac{\sqrt{x}}{2}\right)-8\cos\left(\frac{\sqrt{x}}{2}\right)+C', -4*sqrt(x)*sin(sqrt(x)/2) - 8*cos(sqrt(x)/2))],
  r"$u=\sqrt x \Rightarrow x=u^2 ,\ dx=2u\,du$: $\displaystyle\int\cos\frac u2\cdot2u\,du$" "\n"
  r"بالأجزاء: $2u$ للاشتقاق، و $\cos\frac u2\,du$ تكاملها $2\sin\frac u2$: $\displaystyle4u\sin\frac u2-\int4\sin\frac u2\,du=4u\sin\frac u2+8\cos\frac u2+C$" "\n"
  r"الناتج: $4\sqrt x\,\sin\left(\dfrac{\sqrt x}{2}\right)+8\cos\left(\dfrac{\sqrt x}{2}\right)+C$",
  truth=cos(sqrt(x)/2), tag='التكامل بالتعويض ثم بالأجزاء'),
# [a2] 2024s #8: the area under k/(x + 3) on [0, 9] equals ln 16 -> k = 2 (the rule printed on the figure only); second use:
# k/(x + 5) on [0, 20] and ln 625 -> k = 4 (k ln 25 - k ln 5 = k ln 5); options = k and its reciprocal (the ratio of the
# logarithms inverted) x the lower limit k ln 5 subtracted or forgotten (k ln 25 = ln 625 gives 2)
Q('f5q35', U5[5], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كانت مساحة المنطقة المُظلَّلة تساوي $«0»$ وحدة مربعة، فإنّ قيمة الثابت $k$ هي:", (r'\ln 625', log(625))),
  [O('4', 4), O(r'\frac{1}{4}', R(1, 4)), O('2', 2), O(r'\frac{1}{2}', R(1, 2))],
  r"$\displaystyle\int_0^{20}\frac{k}{x+5}dx=k\big[\ln(x+5)\big]_0^{20}=k(\ln25-\ln5)=k\ln5$" "\n"
  r"$k\ln5=\ln625=4\ln5 \Rightarrow k=4$",
  truth=lambda: solve(ig(k/(x + 5), (x, 0, 20)) - log(625), k)[0],
  figure=figure('f5q35', shaded(4/(x + 5), 0, 20, (-2.5, 24.5), (-0.08, 0.98), {0: '$0$', 20: '$20$'}, (6.5, 0.52, r'$f(x)=\frac{k}{x+5}$')), 3.8, 2.8),
  tag='المساحة: إيجاد ثابت'),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36 (a curve and the line x = k on the
# figure): washers from a figure; use 2: a line and a hyperbola, y = x above y = 1/x from their meeting point x = 1 to the
# line x = 2 (the published pairs are a root and a line, a root and a parabola, a line and a parabola, a line and a cubic,
# two parabolas, a parabola under or over a horizontal line, 1 + cos x over y = 1; sin x with cos x is an area item);
# options = pi times the integral of (f - g)^2 (5pi/6), pi forgotten, the subtraction in the wrong order
Q('f5q36', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ والمستقيم $x=2$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:",
    (r'x', x), (r'\frac{1}{x}', 1/x)),
  [O(r'\frac{11\pi}{6}', 11*pi/6), O(r'\frac{5\pi}{6}', 5*pi/6), O(r'\frac{11}{6}', R(11, 6)), O(r'-\frac{11\pi}{6}', -11*pi/6)],
  r"التقاطع: $x=\dfrac1x \Rightarrow x^2=1 \Rightarrow x=1$ (لأن $x>0$)، والمنطقة من $x=1$ إلى المستقيم $x=2$ ، وفيها $x\ge\dfrac1x$" "\n"
  r"$V=\pi\displaystyle\int_1^2\left(x^2-\frac{1}{x^2}\right)dx=\pi\left[\frac{x^3}{3}+\frac1x\right]_1^2=\pi\left(\frac{19}{6}-\frac43\right)=\frac{11\pi}{6}$",
  truth=(lambda r_: pi*ig(x**2 - 1/x**2, (x, r_, 2)))(max(solve(x - 1/x, x))),
  figure=figure('f5q36', bare_fill([(x, '#d04a1a'), (1/x, '#1f5fbf')], (x, 1/x, 1, 2), (-0.35, 2.9), (-0.35, 3.0),
                                   [(2.3, 1.85, r'$f(x)$', '#d04a1a'), (2.4, 0.55, r'$g(x)$', '#1f5fbf')], vlines=[(2, r'$x=2$', 2.75)]), 3.4, 3.2),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [e1] 2026 #37: dy/dx = 1/(sin^2 x cos^2 y) (power reduction on the y side); use 2: the pair sec^2 x and cos^2 y, written as
# the model, 1/(cos^2 x cos^2 y) (published: csc^2 x with sin^2 y, sec^2 x with sin^2 y, sec x tan x with sin^2 y, sin x with
# cos^2 y); options = the blueprint's grid: 1/4 vs 1/2 on sin 2y (the chain factor 1/2 of the integral of cos 2y forgotten)
# x the sign of the x-side antiderivative (the integral of sec^2 x taken as -tan x, as the integral of csc^2 x is -cot x)
IndexQ('f5q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ هو:", (r'\frac{1}{\cos^{2}x\cos^{2}y}', 1/(cos(x)**2*cos(y)**2))),
  [O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=\tan x+C', y/2 + sin(2*y)/4 - tan(x) - C5, 'rel'), O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=-\tan x+C', y/2 + sin(2*y)/4 + tan(x) - C5, 'rel'),
   O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=\tan x+C', y/2 + sin(2*y)/2 - tan(x) - C5, 'rel'), O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=-\tan x+C', y/2 + sin(2*y)/2 + tan(x) - C5, 'rel')],
  r"$\cos^2y\,dy=\dfrac{dx}{\cos^2x}=\sec^2x\,dx$ ، و $\cos^2y=\dfrac{1+\cos2y}{2}$" "\n"
  r"$\displaystyle\int\frac{1+\cos2y}{2}\,dy=\int\sec^2x\,dx \Rightarrow \frac12y+\frac14\sin2y=\tan x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, 1/(cos(x)**2*cos(y)**2))), tag='المعادلات التفاضلية: الحل العام'),
# ---------------- unit 6
# [v1c] 2025s #13 / 2023 #15: midpoint with unknowns in both ends; here A(-3, 4, 2a), B(a, -8, b) and the midpoint
# M(2, -2, 5): a from x at once, then b from z -> a + b; options = the midpoint value doubled or not x the sign slip when
# moving -3: 3, 0 (not doubled), 9 (sign slip), 6 (both)
Q('f5q38', U6[1], 'medium',
  r"إذا كانت النقطة $M(2,\,-2,\,5)$ منتصف القطعة المستقيمة $\overline{AB}$ ، حيث: $A(-3,\,4,\,2a)$ ، $B(a,\,-8,\,b)$ ، فإنّ قيمة $a+b$ هي:",
  [O('3', 3), O('0', 0), O('9', 9), O('6', 6)],
  r"من الإحداثي $x$: $\dfrac{-3+a}{2}=2 \Rightarrow -3+a=4 \Rightarrow a=7$" "\n"
  r"من الإحداثي $z$: $\dfrac{2a+b}{2}=5 \Rightarrow 14+b=10 \Rightarrow b=-4$ ، إذن $a+b=3$",
  truth=lambda: (lambda s_: s_[a] + s_[b])(solve([(-3 + a)/2 - 2, (2*a + b)/2 - 5], [a, b], dict=True)[0]),
  tag='المتجهات: منتصف قطعة مستقيمة'),
# [v3a] 2026 #44: parallelogram, Y the midpoint of a diagonal, Z on a produced side, k from the given YZ (use 1); new letters
# JKLM and another produced side: Z on ML produced beyond L (the published ones produce the side through the third vertex
# parallel to the second side vector); options = k, the coefficient of LZ (stopped early), the coefficient of ML, the
# ratio read the other way
Q('f5q39', U6[1], 'hard',
  r"في الشكل الآتي $JKLM$ متوازي أضلاع. إذا كان: $\overrightarrow{JK}=8\vec{\mathbf{a}}$ ، $\overrightarrow{JM}=6\vec{\mathbf{b}}$ ، وكانت $Y$ نقطة منتصف $\overline{JL}$ ، وكان: $ML:LZ=k:1$ ، $\overrightarrow{YZ}=6\vec{\mathbf{a}}+3\vec{\mathbf{b}}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('4', 4), O('2', 2), O('8', 8), O(r'\frac{1}{4}', R(1, 4))],
  r"$\overrightarrow{YL}=\frac12\overrightarrow{JL}=\frac12(8\vec{\mathbf{a}}+6\vec{\mathbf{b}})=4\vec{\mathbf{a}}+3\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{LZ}=\overrightarrow{YZ}-\overrightarrow{YL}=2\vec{\mathbf{a}}$ ، و $\overrightarrow{ML}=\overrightarrow{JK}=8\vec{\mathbf{a}}$ ، إذن $ML:LZ=8:2=4:1$ و $k=4$",
  truth=lambda: solve_k((8*va + 6*vb)/2 + 8*va/k, 6*va + 3*vb),
  figure=figure('f5q39', poly_fig(pg39_5, [('K', 'L'), ('M', 'L'), ('L', 'Z'), ('J', 'L')],
                                    [('J', 'K', r'$8\vec{\mathbf{a}}$', (-0.3, -0.38)), ('J', 'M', r'$6\vec{\mathbf{b}}$', (-0.78, 0.0))],
                                    {'J': (-0.3, -0.22), 'K': (0.08, -0.28), 'L': (-0.05, 0.12), 'M': (-0.32, 0.1), 'Y': (-0.06, -0.36), 'Z': (0.08, 0.1)},
                                    dashed=[('Y', 'Z')]), 4.0, 2.6),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v4b] 2025s #14 / 2024s #17: a combination in i, j, k with a vanishing component; here 2u - v with the k component
# vanishing (2(-3) - (-6) = 0; the published ones are 2f - g and 3f - g with j); options = the vanishing component kept (0)
# or slipped (-6 - 6 = -12) x the sign of the rest (v - 2u)
Q('f5q40', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=3\hat{i}-2\hat{j}-3\hat{k}$ ، $\vec{\mathbf{v}}=-\hat{i}+4\hat{j}-6\hat{k}$ ، فإنّ $2\vec{\mathbf{u}}-\vec{\mathbf{v}}$ هو:",
  [ijk_opt(7, -8, 0), ijk_opt(-7, 8, 0), ijk_opt(7, -8, -12), ijk_opt(-7, 8, 12)],
  r"$2\vec{\mathbf{u}}=6\hat{i}-4\hat{j}-6\hat{k}$" "\n"
  r"$2\vec{\mathbf{u}}-\vec{\mathbf{v}}=\big(6-(-1)\big)\hat{i}+(-4-4)\hat{j}+\big(-6-(-6)\big)\hat{k}=7\hat{i}-8\hat{j}$",
  truth=T3(2*V(3, -2, -3) - V(-1, 4, -6)), tag='العمليات على المتجهات'),
# [v5] 2026r #17: displacement from A to B in context (use 1: a short context, a submarine rising from a depth of 5 to 1);
# options = the order (B - A or A - B) x the double-negative slip in z (-1 - (-5) taken as -1 - 5)
Q('f5q41', U6[1], 'easy',
  r"تحرّكت غوّاصة في خطّ مستقيم من النقطة $A(6,\,-2,\,-5)$ إلى النقطة $B(1,\,9,\,-1)$ ، فإنّ متجه إزاحتها هو:",
  [vec_opt(-5, 11, 4), vec_opt(5, -11, -4), vec_opt(-5, 11, -6), vec_opt(5, -11, 6)],
  r"متجه الإزاحة: $\overrightarrow{AB}=B-A=\langle 1-6,\ 9-(-2),\ -1-(-5)\rangle=\langle -5,\,11,\,4\rangle$",
  truth=T3(V(1, 9, -1) - V(6, -2, -5)), tag='المتجهات: متجه الإزاحة'),
# [v11] 2025 #16: p a - q b equals a given vector, a has a zero component that hands over q at once -> p + q; here the
# zero in z (q from -q(-1) = -2), then p from y; options = +-(p + q), +-(p - q) (the model's list: sum vs difference x sign)
Q('f5q42', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{a}}=\langle -2,\,1,\,0\rangle$ ، $\vec{\mathbf{b}}=\langle 3,\,2,\,-1\rangle$ ، وكان: $p\vec{\mathbf{a}}-q\vec{\mathbf{b}}=\langle -8,\,11,\,-2\rangle$ ، حيث $p,\ q$ ثابتان، فإنّ قيمة $p+q$ هي:",
  [O('5', 5), O('-5', -5), O('9', 9), O('-9', -9)],
  r"$p\vec{\mathbf{a}}-q\vec{\mathbf{b}}=\langle -2p-3q,\ p-2q,\ q\rangle$" "\n"
  r"من المركبة الثالثة: $q=-2$ ، ومن الثانية: $p-2(-2)=11 \Rightarrow p=7$ ، إذن $p+q=5$",
  truth=lambda: (lambda s_: s_[p] + s_[q5])(solve(list(p*A42_5 - q5*B42_5 - V(-8, 11, -2)), [p, q5], dict=True)[0]),
  tag='المتجهات: إيجاد معاملين'),
# [L1] 2026 #38: line parallel to v through a position vector with a missing component; use 1: the missing i (6j - k),
# v = 2i - 5j + 3k, the four lines named r, m, n, p as the model; options = point and direction swapped x the missing
# component put in the wrong slot
Q('f5q43', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المتجه: $\vec{\mathbf{v}}=2\hat{i}-5\hat{j}+3\hat{k}$ ، ويمرّ بالنقطة $A$ التي متجه موقعها: $6\hat{j}-\hat{k}$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [named_line('n', (0, 6, -1), (2, -5, 3)), named_line('r', (2, -5, 3), (0, 6, -1)),
   named_line('p', (6, -1, 0), (2, -5, 3)), named_line('m', (2, -5, 3), (6, -1, 0))],
  r"النقطة: $\langle 0,\,6,\,-1\rangle$ (مركبة $\hat{i}$ صفر)، والاتجاه: $\langle 2,\,-5,\,3\rangle$" "\n"
  r"$\vec{\mathbf{n}}=\langle 0,\,6,\,-1\rangle+t\langle 2,\,-5,\,3\rangle$",
  truth=Tuple(Tuple(0, 6, -1), Tuple(2, -5, 3)), tag='معادلة المستقيم في الفضاء'),
# [D5] 2026 #45: triangle from BA and BC with a zero dot product (the right angle not stated); use 1: the right angle at B
# as the model, BA = <4, 4, 2> (length 6), BC = <-5, 10, -10> (length 15; paper 3 has 6 and 12, paper 4 6 and 9); options =
# the model's list: (1/2)|BA||BC| = 45, without the 1/2 (90), the two lengths added (21), |BA| taken as the sum of its
# components 4 + 4 + 2 = 10 ((1/2)(10)(15) = 75)
Q('f5q44', U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{BA}=\langle 4,\,4,\,2\rangle$ ، $\overrightarrow{BC}=\langle -5,\,10,\,-10\rangle$ ، فإنّ مساحته بالوحدات المربعة تساوي:",
  [O('45', 45), O('90', 90), O('21', 21), O('75', 75)],
  r"$\overrightarrow{BA}\cdot\overrightarrow{BC}=-20+40-20=0$ ، فالزاوية $B$ قائمة" "\n"
  r"$|\overrightarrow{BA}|=\sqrt{16+16+4}=6$ ، $|\overrightarrow{BC}|=\sqrt{25+100+100}=15$ ، والمساحة $\frac12(6)(15)=45$",
  truth=V(4, 4, 2).cross(V(-5, 10, -10)).norm()/2, tag='مساحة مثلث باستعمال الضرب القياسي'),
# [D8] E (expected; the book: the angle between two vectors given by components), template 2025 #20; use 2: an obtuse
# special angle, u = <2, -1, 1>, v = <-1, 2, 1> (u . v = -3, both lengths root 6, cos = -1/2); options = special angles:
# 2pi/3, the minus sign dropped (pi/3), the value 1/2 read as a sine (5pi/6 with the obtuse angle kept, pi/6)
Q('f5q45', U6[3], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 2,\,-1,\,1\rangle$ ، $\vec{\mathbf{v}}=\langle -1,\,2,\,1\rangle$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ هو:",
  [O(r'\frac{2\pi}{3}', 2*pi/3), O(r'\frac{\pi}{3}', pi/3), O(r'\frac{5\pi}{6}', 5*pi/6), O(r'\frac{\pi}{6}', pi/6)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=-2-2+1=-3$ ، و $|\vec{\mathbf{u}}|=|\vec{\mathbf{v}}|=\sqrt{4+1+1}=\sqrt6$" "\n"
  r"$\cos\theta=\dfrac{-3}{\sqrt6\cdot\sqrt6}=-\dfrac12 \Rightarrow \theta=\dfrac{2\pi}{3}$",
  truth=ang(V(2, -1, 1), V(-1, 2, 1)), tag='الزاوية بين متجهين'),
# ---------------- unit 7
# [G2] 2025 #22: P(X > k) = q^k; use 2: P(X > 3) given as a cube (0.729 = 0.9^3) -> E(X); options = 1/p, 1/q (p and q
# swapped), q/p, p itself (as n7q27)
Q('f5q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $P(X>3)=0.729$ ، فإنّ توقّع المتغيّر العشوائي $X$ هو:",
  [O('10', 10), O(r'\frac{10}{9}', R(10, 9)), O('9', 9), D('0.1')],
  r"$P(X>3)=(1-p)^3=0.729=(0.9)^3 \Rightarrow 1-p=0.9 \Rightarrow p=0.1$" "\n"
  r"$E(X)=\dfrac1p=\dfrac{1}{0.1}=10$",
  truth=1/(1 - R(729, 1000)**R(1, 3)), tag='التوزيع الهندسي: احتمال «أكبر من»'),
# [B1] 2026 #47: quality control, reject when 2 or more are defective; use 2: the box is accepted if the sample has at most
# one defective item, a new context (6 glass cups, 10 %); options = P(X <= 1), P(X >= 2) (the complement: the rejection),
# P(X = 0) ("at most one" read as "none"), P(X = 1) (exactly one)
Q('f5q47', U7[1], 'medium',
  r"يختار قسم ضبط الجودة في مصنع للأكواب الزجاجية عيّنة عشوائية مكوّنة من $6$ أكواب من كلّ صندوق لفحصها، ويُقبَل الصندوق إذا وُجد في العيّنة كوب معيب واحد على الأكثر. إذا كانت نسبة الأكواب المعيبة في إنتاج المصنع $10\%$ ، فإنّ احتمال قبول الصندوق هو تقريبًا:",
  [D('0.8857'), D('0.1143'), D('0.5314'), D('0.3543')],
  r"$X\sim B(6,\,0.1)$: $P(X\le1)=P(X=0)+P(X=1)=(0.9)^6+6(0.1)(0.9)^5\approx0.53144+0.35429=0.88573\approx0.8857$",
  truth=r4(binom(6, R(1, 10), 0) + binom(6, R(1, 10), 1)), tag='توزيع ذي الحدين: احتمال «على الأكثر»'),
# [B4] 2024 #22: P(X = 1) = P(X = 2) -> p, then E(X) (form 5); the model's own condition is already in u7e4q5 (B(9, p)) and
# n5q27 (B(5, p)), so here the neighbouring pair: B(4, p) with P(X = 0) = P(X = 1) -> q^4 = 4pq^3 -> q = 4p -> p = 0.2,
# E(X) = 0.8 (the same steps, one binomial coefficient fewer); options = E(X), the variance npq (E and Var confused),
# p itself (stopped early), n(1 - p) (p and 1 - p swapped)
Q('f5q48', U7[1], 'medium',
  r"إذا كان: $X\sim B(4,\,p)$ ، وكان: $P(X=0)=P(X=1)$ ، فإنّ توقّع المتغيّر العشوائي $X$ هو:",
  [D('0.8'), D('0.64'), D('0.2'), D('3.2')],
  r"$(1-p)^4=\binom41p(1-p)^3 \Rightarrow 1-p=4p \Rightarrow 1=5p \Rightarrow p=0.2$" "\n"
  r"$E(X)=np=4\times0.2=0.8$",
  truth=lambda: 4*[s_ for s_ in solve(binom(4, pp5, 0) - binom(4, pp5, 1), pp5) if 0 < s_ < 1][0],
  tag='توزيع ذي الحدين: التوقع والتباين'),
# [N3] 2025s #24 / 2025 #24: symmetry of the normal curve without a table; use 3 (the third ask, P(X < mu + c)): the lower
# tail P(X < mu - c) is given, so the symmetry is still needed (the complement of a given P(X > mu + c) alone would not
# use it); lengths of screws; options = 1 - a, a (the two left tails taken as equal), 1 - 2a (the middle), 2a (both tails)
Q('f5q49', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(\mu,\,\sigma^2)$ على أطوال البراغي (بالمليمتر) التي تُنتجها إحدى الآلات. إذا كان: $P(X<\mu-0.4)=0.13$ ، فإنّ $P(X<\mu+0.4)$ هو:",
  [D('0.87'), D('0.13'), D('0.74'), D('0.26')],
  r"بالتماثل حول الوسط: $P(X>\mu+0.4)=P(X<\mu-0.4)=0.13$" "\n"
  r"$P(X<\mu+0.4)=1-P(X>\mu+0.4)=1-0.13=0.87$",
  truth=1 - R(13, 100), tag='التوزيع الطبيعي: التماثل'),
# [N1] 2026 #48 / 2025s #23: a probability with the short table; use 2: P(X > a) with a above the mean in a context (the
# masses of sheep, X ~ N(70, 36), P(X > 79)); the only table item of this half, so the table is in its stem (as 2023 #25);
# options = complement or not x z right (1.5) or the variance used as sigma (9/36 = 0.25)
Q('f5q50', U7[2], 'medium',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(70,\,36)$ على كتل الخراف (بالكيلوغرام) في إحدى المزارع. إذا اختير خروف عشوائيًّا، فإنّ احتمال أن تزيد كتلته على $79\ \text{kg}$ هو:"
  + ztable(R(1, 4), R(1, 2), R(5, 4), R(3, 2)),
  [D('0.0668'), D('0.9332'), D('0.4013'), D('0.5987')],
  r"$\sigma=\sqrt{36}=6$ ، $z=\dfrac{79-70}{6}=1.5$" "\n"
  r"$P(X>79)=P(Z>1.5)=1-P(Z<1.5)=1-0.9332=0.0668$",
  truth=1 - Ph(R(3, 2)), tag='التوزيع الطبيعي: حساب احتمال'),
]
