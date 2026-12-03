"""Full-year mock paper 19, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

y19 = Symbol('y')
k19 = Symbol('k', positive=True)
a19 = Symbol('a')
VT30_19 = [(0, -3), (2, 0), (4, 4), (6, 4), (7, 0)]          # item 30: 3 m below the t-axis, then 14 m above
D30_19 = pw_integral(VT30_19, 0, 7)
E38_19, F38_19 = V(1, -4, 5), V(7, 8, -1)                    # items 38-39 (shared stem), G(a, -2, 4)
L41_19, M41_19, N41_19 = V(2, -5, 3), V(-1, 4, 6), V(5, 1, -2)
P42_19, Q42_19 = V(-4, 3, 7), V(6, -2, -8)
DEG19 = {'circ': 1}
ZS19 = (R(12, 10), R(125, 100), R(128, 100), R(129, 100), R(13, 10))  # the one table of items 49-50

B19 = [
# ---------------- unit 5
# [x2] 2026r #1: integral of 2e^(4x) + 2^(4x) (one chain factor m = 4); here the base term written first, 6^(5x) + 15e^(5x)
# (published: 8e^(4x) + 5^(4x), 3e^(2x) + 3^(2x), 9e^(3x) + 7^(3x), 6e^(3x) + 5^(2x)); options = the model's grid: the
# chain factor 5 divided under 6^(5x) or not x the coefficient 15/5 = 3 kept or the 15 lost (e^(5x)/5)
Q('f19q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'6^{5x}+15e^{5x}', 6**(5*x) + 15*exp(5*x))),
  [A(r'\frac{6^{5x}}{5\ln 6}+3e^{5x}+C', 6**(5*x)/(5*log(6)) + 3*exp(5*x)), A(r'\frac{6^{5x}}{\ln 6}+3e^{5x}+C', 6**(5*x)/log(6) + 3*exp(5*x)),
   A(r'\frac{6^{5x}}{5\ln 6}+\frac{e^{5x}}{5}+C', 6**(5*x)/(5*log(6)) + exp(5*x)/5), A(r'\frac{6^{5x}}{\ln 6}+\frac{e^{5x}}{5}+C', 6**(5*x)/log(6) + exp(5*x)/5)],
  r"$\displaystyle\int6^{5x}dx=\frac{6^{5x}}{5\ln6}$ ، و $\displaystyle\int15e^{5x}dx=\frac{15}{5}e^{5x}=3e^{5x}$" "\n"
  r"الناتج: $\dfrac{6^{5x}}{5\ln6}+3e^{5x}+C$",
  truth=6**(5*x) + 15*exp(5*x), tag='تكامل الاقتران الأسي'),
# [i3] 2024 #2: the integral of cot^2 3x + 2 through 1 + cot^2 = csc^2; here tan^2 with a constant subtracted, tan^2 4x - 3
# = sec^2 4x - 4 (published: cot^2 5x + 4, cot^2 x + 3, tan^2 2x + 3); options = 2x2 grid: the -1 of the identity used (-4x)
# or dropped (-3x) x the chain factor 4 divided (1/4 tan 4x) or forgotten (tan 4x)
Q('f19q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\tan^{2}4x-3', tan(4*x)**2 - 3)),
  [A(r'\frac{1}{4}\tan 4x-4x+C', tan(4*x)/4 - 4*x), A(r'\frac{1}{4}\tan 4x-3x+C', tan(4*x)/4 - 3*x),
   A(r'\tan 4x-4x+C', tan(4*x) - 4*x), A(r'\tan 4x-3x+C', tan(4*x) - 3*x)],
  r"$\tan^2 4x=\sec^2 4x-1$ ، إذن $\tan^2 4x-3=\sec^2 4x-4$" "\n"
  r"$\displaystyle\int\left(\sec^2 4x-4\right)dx=\frac14\tan4x-4x+C$",
  truth=tan(4*x)**2 - 3, tag='تكامل باستعمال متطابقات فيثاغورس'),
# [p1] 2024s #6: P' = -0.42 e^(-0.06t), P(0) = 548 -> P(t); use 2 (growth; paper 17 has the decay) in a new context: the
# trees planted in a reforestation project (thousands), the rate written dT/dt = 0.3e^(0.05t), T(0) = 10 (published growth:
# electric cars, a town's population, a water plant, fish); options = the model's grid: decimal slip in 0.3/0.05 (6 vs 0.6)
# x the constant adjusted with e^0 = 1 or taken as the initial value
IndexQ('f19q28', U5[1], 'medium',
  F(r"في دراسة لمشروع تشجير في إحدى المحافظات، تبيّن أنّ عدد الأشجار المزروعة $T(t)$ (بالآلاف) يتغيّر بمعدّل $\dfrac{dT}{dt}=«0»$ ، حيث $t$ الزمن بالأشهر منذ بدء الدراسة. إذا كان عدد الأشجار المزروعة عند بدء الدراسة $10$ آلاف شجرة، فإنّ قاعدة الاقتران $T(t)$ هي:", (r'0.3e^{0.05t}', R(3, 10)*exp(R(5, 100)*t))),
  [O(r'T(t)=6e^{0.05t}+4', 6*exp(R(5, 100)*t) + 4, 'eq'), O(r'T(t)=6e^{0.05t}+10', 6*exp(R(5, 100)*t) + 10, 'eq'),
   O(r'T(t)=0.6e^{0.05t}+9.4', R(6, 10)*exp(R(5, 100)*t) + R(94, 10), 'eq'), O(r'T(t)=0.6e^{0.05t}+10', R(6, 10)*exp(R(5, 100)*t) + 10, 'eq')],
  r"$T(t)=\displaystyle\int0.3e^{0.05t}dt=\frac{0.3}{0.05}e^{0.05t}+C=6e^{0.05t}+C$" "\n"
  r"$T(0)=6+C=10 \Rightarrow C=4$ ، إذن $T(t)=6e^{0.05t}+4$",
  truth=lambda vals: only(vals, lambda N_: ode_t_ok(N_, R(3, 10)*exp(R(5, 100)*t), 0, 10)),
  tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [m3] 2023s #6: displacement for v = 12t - 3t^2 on [0, 6] (the particle returns to its start); here a three-term
# velocity, v = t^2 - 6t + 8 on [0, 6] (it changes sign twice and the particle does not return; published: 10t - 3t^2,
# 9 - t^2); options as the model: the right displacement 12, v(6) = 8, -v(6) = -8, v'(6) = 6 (the acceleration)
Q('f19q29', U5[1], 'easy',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته المتجهة بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ السرعة المتجهة بالمتر لكل ثانية. فإنّ إزاحة الجُسيم بالأمتار في الفترة $[0,\,6]$ تساوي:", (r't^{2}-6t+8', t**2 - 6*t + 8)),
  [O('12', 12), O('8', 8), O('-8', -8), O('6', 6)],
  r"الإزاحة $=\displaystyle\int_0^6\left(t^2-6t+8\right)dt=\left[\frac{t^3}{3}-3t^2+8t\right]_0^6=72-108+48=12$",
  truth=ig(t**2 - 6*t + 8, (t, 0, 6)), tag='الحركة: الإزاحة من السرعة'),
# [v3] 2025 #11: displacement from a v-t graph answered with its direction, the start x0 given but not needed; use 1
# (paper 14 has the signed number): a graph that starts below the t-axis (v = -3, the body moves left first) and ends at
# rest on [0, 7]: 3 m below the axis, then 14 m above, so the displacement is 11 m to the right (the published graphs of
# papers 4 and 8 start at rest or above the axis); options = displacement 11 vs distance 17 x right/left
IndexQ('f19q30', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة $[0,\,7]$ ، إذا بدأ الجسم الحركة من $x=-2$ عندما $t=0$ ، فإنّ إزاحة الجسم في الفترة الزمنية المعطاة هي:",
  [T(r"$11\ \text{m}$ إلى اليمين", (11, 1)), T(r"$11\ \text{m}$ إلى اليسار", (11, -1)),
   T(r"$17\ \text{m}$ إلى اليمين", (17, 1)), T(r"$17\ \text{m}$ إلى اليسار", (17, -1))],
  r"تحت محور $t$ في $[0,\,2]$: مثلث مساحته $\frac12(2)(3)=3$ ، وفوقه في $[2,\,7]$: شبه منحرف مساحته $\frac12(5+2)(4)=14$" "\n"
  r"الإزاحة $=-3+14=11$ ، موجبة، إذن $11\ \text{m}$ إلى اليمين",
  truth=lambda vals: only(vals, lambda v_: v_ == (abs(D30_19), sign(D30_19))),
  figure=figure('f19q30', vt5(VT30_19, 7, -3, 4), 4.0, 3.0), tag='الحركة من منحنى السرعة–الزمن'),
# [q4] 2024s #4: ((x + 1)^4 - 21)/(x^2 + 2x + 1)^2 = 1 - 21(x + 1)^(-4); here a plus sign in the numerator:
# ((x + 4)^4 + 9)/(x^2 + 8x + 16)^2 = 1 + 9(x + 4)^(-4) (published: (x + 3) with -12, (x - 2) with -6); options = the model's
# grid: the sign (the -3 of the power rule kept or lost) x the power rule on (x + 4)^(-4) or on the quadratic as a block
# (its derivative ignored: 9/(x^2 + 8x + 16))
Q('f19q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{(x+4)^{4}+9}{(x^{2}+8x+16)^{2}}', ((x + 4)**4 + 9)/(x**2 + 8*x + 16)**2)),
  [A(r'x-\frac{3}{(x+4)^{3}}+C', x - 3/(x + 4)**3), A(r'x+\frac{3}{(x+4)^{3}}+C', x + 3/(x + 4)**3),
   A(r'x-\frac{9}{x^{2}+8x+16}+C', x - 9/(x**2 + 8*x + 16)), A(r'x+\frac{9}{x^{2}+8x+16}+C', x + 9/(x**2 + 8*x + 16))],
  r"$(x^2+8x+16)^2=\big((x+4)^2\big)^2=(x+4)^4$ ، إذن المقدار $=1+9(x+4)^{-4}$" "\n"
  r"$\displaystyle\int\left(1+9(x+4)^{-4}\right)dx=x+\frac{9(x+4)^{-3}}{-3}+C=x-\frac{3}{(x+4)^3}+C$",
  truth=((x + 4)**4 + 9)/(x**2 + 8*x + 16)**2, tag='التكامل بالتعويض بعد التبسيط'),
# [r5] 2025 #9: tan x sec^3 x on [0, pi/4] (u = sec x); the sec form is published with the powers 3, 4 and 5 (n10q7,
# u5e17q6, f10q31), so here the directive's other form, tan^3 x sec^2 x on [0, pi/3] (u = tan x, tan(pi/3) = sqrt 3)
# -> (sqrt 3)^4/4 = 9/4; options = 2x2 grid: the new power 4 divided or forgotten (9) x tan(pi/3) = sqrt 3 or 1/sqrt 3
# (the value at pi/6: 1/36, 1/9)
Q('f19q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{3}}«0»\,dx$ هي:", (r'\tan^{3}x\sec^{2}x', tan(x)**3*sec(x)**2)),
  [O(r'\frac{9}{4}', R(9, 4)), O('9', 9), O(r'\frac{1}{36}', R(1, 36)), O(r'\frac{1}{9}', R(1, 9))],
  r"$u=\tan x \Rightarrow du=\sec^2x\,dx$ ، والحدود: $x=0\to u=0$ ، $x=\frac{\pi}{3}\to u=\sqrt3$" "\n"
  r"$\displaystyle\int_0^{\sqrt3}u^3\,du=\left[\frac{u^4}{4}\right]_0^{\sqrt3}=\frac{9}{4}$",
  truth=num(Integral(tan(x)**3*sec(x)**2, (x, 0, pi/3))), tag='التكامل المحدود بالتعويض'),
# [f2] 2025s #10: (2x + 3)/(x^2 - 3x), two distinct linear factors x(x - c); third use, the 2025s #10 form (paper 12 has
# 1 - x, paper 13 the factors x - 4 and x + 4): (3x + 14)/(x^2 - 7x) = -2/x + 5/(x - 7); options = the model's grid: B from
# a sign slip at x = 7 (21 + 14 taken as 21 - 14: B = 1) x the sign of A (14/(0 - 7) taken as +2)
Q('f19q33', U5[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3x+14}{x^{2}-7x}', (3*x + 14)/(x**2 - 7*x))),
  [A(r'5\ln\left|x-7\right|-2\ln\left|x\right|+C', 5*log(x - 7) - 2*log(x)), A(r'5\ln\left|x-7\right|+2\ln\left|x\right|+C', 5*log(x - 7) + 2*log(x)),
   A(r'\ln\left|x-7\right|-2\ln\left|x\right|+C', log(x - 7) - 2*log(x)), A(r'\ln\left|x-7\right|+2\ln\left|x\right|+C', log(x - 7) + 2*log(x))],
  r"$x^2-7x=x(x-7)$ ، و $\dfrac{3x+14}{x(x-7)}=\dfrac{A}{x}+\dfrac{B}{x-7}$" "\n"
  r"عند $x=0$: $14=-7A \Rightarrow A=-2$ ، وعند $x=7$: $35=7B \Rightarrow B=5$" "\n"
  r"$\displaystyle\int\left(\frac{5}{x-7}-\frac{2}{x}\right)dx=5\ln|x-7|-2\ln|x|+C$",
  truth=(3*x + 14)/(x**2 - 7*x), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h1] 2026 #34: sec^2(sqrt x) by the substitution u = sqrt x, then parts; use 1 (a trig function; paper 14 has
# e^(sqrt(x)/2)): cos sqrt x, sin sqrt x, cos 2 sqrt x, sin 2 sqrt x and cos(sqrt(x)/2) are all published, so here the root
# of 2x: cos sqrt(2x), t = sqrt(2x), x = t^2/2, dx = t dt, then parts on t cos t; options = 2x2 grid: the sign of the second
# term (the integral of sin t is -cos t) x dx = t dt or dx = 2t dt copied from t = sqrt x (both terms doubled)
Q('f19q34', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cos\left(\sqrt{2x}\right)', cos(sqrt(2*x)))),
  [A(r'\sqrt{2x}\,\sin\left(\sqrt{2x}\right)+\cos\left(\sqrt{2x}\right)+C', sqrt(2*x)*sin(sqrt(2*x)) + cos(sqrt(2*x))),
   A(r'\sqrt{2x}\,\sin\left(\sqrt{2x}\right)-\cos\left(\sqrt{2x}\right)+C', sqrt(2*x)*sin(sqrt(2*x)) - cos(sqrt(2*x))),
   A(r'2\sqrt{2x}\,\sin\left(\sqrt{2x}\right)+2\cos\left(\sqrt{2x}\right)+C', 2*sqrt(2*x)*sin(sqrt(2*x)) + 2*cos(sqrt(2*x))),
   A(r'2\sqrt{2x}\,\sin\left(\sqrt{2x}\right)-2\cos\left(\sqrt{2x}\right)+C', 2*sqrt(2*x)*sin(sqrt(2*x)) - 2*cos(sqrt(2*x)))],
  r"$t=\sqrt{2x} \Rightarrow x=\dfrac{t^2}{2} \Rightarrow dx=t\,dt$ ، فيصبح التكامل $\displaystyle\int t\cos t\,dt$" "\n"
  r"بالأجزاء: $\displaystyle\int t\cos t\,dt=t\sin t-\int\sin t\,dt=t\sin t+\cos t+C=\sqrt{2x}\,\sin\sqrt{2x}+\cos\sqrt{2x}+C$",
  truth=cos(sqrt(2*x)), tag='التكامل بالتعويض ثم بالأجزاء'),
# [a2] 2024s #8: the area under k/(x + 3) on [0, 9] equals ln 16 -> k = 2 (the rule printed on the figure only); use 2:
# k/(x + 6) on [0, 30] (the ratio 36 : 6 = 6) and ln 216 -> k ln 6 = 3 ln 6, k = 3 (published divisors x + 1, 2, 3, 4, 5,
# 8, 9, and paper 18's x + 16 with the ratio 2); options = k and its reciprocal (the ratio of the logarithms inverted)
# x the lower limit k ln 6 subtracted or forgotten (k ln 36 = ln 216: k = 3/2)
Q('f19q35', U5[5], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كانت مساحة المنطقة المُظلَّلة تساوي $«0»$ وحدة مربعة، فإنّ قيمة الثابت $k$ هي:", (r'\ln 216', log(216))),
  [O('3', 3), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{2}{3}', R(2, 3))],
  r"$\displaystyle\int_0^{30}\frac{k}{x+6}dx=k\big[\ln(x+6)\big]_0^{30}=k(\ln36-\ln6)=k\ln6$" "\n"
  r"$k\ln6=\ln216=3\ln6 \Rightarrow k=3$",
  truth=lambda: solve(ig(k19/(x + 6), (x, 0, 30)) - log(216), k19)[0],
  figure=figure('f19q35', shaded(3/(x + 6), 0, 30, (-1.2, 38), (-0.05, 0.7), {0: '$0$', 30: '$30$'}, (9, 0.45, r'$f(x)=\frac{k}{x+6}$')), 3.8, 2.8),
  tag='المساحة: إيجاد ثابت'),
# [a8] E (expected: the area between two curves from their formulas, essays 2023s Q2b and 2025s Q2b), template 2026 #35;
# use 2 (paper 15 has x^3 and 2x^2): a root and a line, 2 sqrt x and x, meeting at x = 0 and x = 4 (published pairs: a
# line and 3/x, a parabola and a line, two parabolas, 3x^2 and 4 - x^4); options = list: the right area 8/3, the curves in
# the wrong order (-8/3), the area under 2 sqrt x alone (the line not subtracted: 32/3), the power-rule slip (the integral
# of x^(1/2) multiplied by 3/2 instead of divided: 24 - 8 = 16)
Q('f19q36', U5[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ (بالوحدات المربعة) هي:", (r'2\sqrt{x}', 2*sqrt(x)), (r'x', x)),
  [O(r'\frac{8}{3}', R(8, 3)), O(r'-\frac{8}{3}', -R(8, 3)), O(r'\frac{32}{3}', R(32, 3)), O('16', 16)],
  r"التقاطع: $2\sqrt x=x \Rightarrow 4x=x^2 \Rightarrow x(x-4)=0$ ، أي عند $x=0$ و $x=4$ ، و $f\ge g$ بينهما" "\n"
  r"$\displaystyle\int_0^4\left(2\sqrt x-x\right)dx=\left[\frac43x^{\frac32}-\frac{x^2}{2}\right]_0^4=\frac{32}{3}-8=\frac83$",
  truth=(lambda r_: Abs(ig(2*sqrt(x) - x, (x, r_[0], r_[1]))))(sorted(solve(Eq(2*sqrt(x), x), x))), tag='المساحة بين منحنيين'),
# [e4] 2026r #12: dy/dx = y + 2xy through (1, 1) -> ln|y| = x + x^2 - 2; here a quadratic factor, dy/dx = 3x^2 y - y
# through (2, 1) -> ln|y| = x^3 - x - 6 (published: y - 6xy, 2y - 2xy, 4xy - y, xy + 3y, all with linear factors);
# options = the model's grid as f9q37: the minus of -y kept or lost (x^3 + x, its constant -10) x the sign of the constant
IndexQ('f19q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(2,\,1)$ هو:", (r'3x^{2}y-y', 3*x**2*y19 - y19)),
  [O(r'\ln|y|=x^{3}-x-6', log(y19) - (x**3 - x - 6), 'rel'), O(r'\ln|y|=x^{3}-x+6', log(y19) - (x**3 - x + 6), 'rel'),
   O(r'\ln|y|=x^{3}+x-10', log(y19) - (x**3 + x - 10), 'rel'), O(r'\ln|y|=x^{3}+x+10', log(y19) - (x**3 + x + 10), 'rel')],
  r"$\dfrac{dy}{dx}=y(3x^2-1) \Rightarrow \dfrac{dy}{y}=(3x^2-1)\,dx \Rightarrow \ln|y|=x^3-x+C$" "\n"
  r"عند $(2,\,1)$: $0=8-2+C \Rightarrow C=-6$ ، إذن $\ln|y|=x^3-x-6$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, 3*x**2*y19 - y19, 2, 1)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [VP] 2026 #39-40 (two items under one shared stem), form 2 of this set: E, F given and G(a, ., .) -> the position
# vector of the point K with EK : KF = 1 : 2 ; a < 0 from |EG| = sqrt 14. Item 1: options = list of the ratio slips:
# E + EF/3 (right), E + EF/2 (1 : 2 read as half of EF: the midpoint), E + 2EF/3 (measured from F: the ratio 2 : 1),
# EF/3 (E not added)
Q('f19q38', U6[1], 'easy',
  r"إذا كانت النقطة $K$ تقع على $\overline{EF}$ بحيث $EK:KF=1:2$ ، فإنّ متجه الموقع للنقطة $K$ هو:",
  [vec_opt(3, 0, 3), vec_opt(4, 2, 2), vec_opt(5, 4, 1), vec_opt(2, 4, -2)],
  r"$EK:KF=1:2$ ، إذن $EK$ ثلث $EF$: $\overrightarrow{EK}=\dfrac13\overrightarrow{EF}=\dfrac13\langle 6,\,12,\,-6\rangle=\langle 2,\,4,\,-2\rangle$" "\n"
  r"$K=E+\overrightarrow{EK}=\langle 1+2,\ -4+4,\ 5-2\rangle=\langle 3,\,0,\,3\rangle$",
  truth=lambda: (lambda k_: T3(k_.subs(solve(list(2*(k_ - E38_19) - (F38_19 - k_)), list(k_), dict=True)[0])))(Matrix(symbols('k1:4'))),
  tag='المتجهات: نقطة ومتجه موقع (نص مشترك)',
  lead=shared(r"إذا كانت: $E(1,\,-4,\,5)$ ، $F(7,\,8,\,-1)$ ، $G(a,\,-2,\,4)$ ثلاث نقاط في الفضاء، حيث $a$ ثابت", 38, 39)),
# [VP] 2026 #40, item 2: |EG| = sqrt 14 with a < 0 -> a; options = negative values (as f6q39): the right root (-2), the
# (a + 1) sign slip (-4), the root before adding 1 (a - 1 = -3 read as a), no square root taken (a - 1 = -9: -8)
Q('f19q39', U6[1], 'medium',
  r"إذا كان: $|\overrightarrow{EG}|=\sqrt{14}$ ، فإنّ قيمة الثابت $a$ ، حيث $a<0$ ، هي:",
  [O('-2', -2), O('-4', -4), O('-3', -3), O('-8', -8)],
  r"$\overrightarrow{EG}=\langle a-1,\ -2+4,\ 4-5\rangle=\langle a-1,\,2,\,-1\rangle$ ، و $(a-1)^2+4+1=14$" "\n"
  r"$(a-1)^2=9 \Rightarrow a-1=\pm3$ ، أي $a=4$ أو $a=-2$ ، وبما أنّ $a<0$ فإنّ $a=-2$",
  truth=lambda: [s_ for s_ in solve(((V(a19, -2, 4) - E38_19).T*(V(a19, -2, 4) - E38_19))[0] - 14, a19) if s_ < 0][0],
  tag='المتجهات: المقدار وإيجاد ثابت (نص مشترك)'),
# [v4a] 2023 #16: 2u - v for u = <3, -5, -2>, v = <1, 3, 1>; use 1 (two vectors; paper 13 has three with 1/2): u - 3v with a
# zero component in u (published: 3u - 2v, 2u - 3v, 2u - v + w/2); options = component variants from real slips: all
# reversed (3v - u), the second component's 0 - 3(-3) taken as -9, the third component's -5 - 3(-1) taken as -5 - 3 = -8
Q('f19q40', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 4,\,0,\,-5\rangle$ ، و $\vec{\mathbf{v}}=\langle 2,\,-3,\,-1\rangle$ ، فإنّ $\vec{\mathbf{u}}-3\vec{\mathbf{v}}$ تساوي:",
  [vec_opt(-2, 9, -2), vec_opt(2, -9, 2), vec_opt(-2, -9, -2), vec_opt(-2, 9, -8)],
  r"$3\vec{\mathbf{v}}=\langle 6,\,-9,\,-3\rangle$" "\n"
  r"$\vec{\mathbf{u}}-3\vec{\mathbf{v}}=\langle 4-6,\ 0-(-9),\ -5-(-3)\rangle=\langle -2,\,9,\,-2\rangle$",
  truth=T3(V(4, 0, -5) - 3*V(2, -3, -1)), tag='العمليات على المتجهات'),
# [v7a] 2026r #16: A, B, D given and C with AD = BC -> C = B + D - A (four points; the published siblings f4q40 and u6e8q2
# are the three-point form GH = HD of 2025s #16); here L, M, N given and S with LN = MS -> S = M + N - L; options = list of
# nameable slips: S right, one of the two vectors reversed (NL = MS: S = L + M - N), the vector LN itself taken as the
# position vector (M not added), the wrong pair of opposite vertices (L + N = M + S: S = L + N - M)
Q('f19q41', U6[1], 'medium',
  r"إذا كانت: $L(2,\,-5,\,3)$ ، $M(-1,\,4,\,6)$ ، $N(5,\,1,\,-2)$ ، وكانت $S$ نقطة في الفضاء بحيث $\overrightarrow{LN}=\overrightarrow{MS}$ ، فإنّ متجه الموقع للنقطة $S$ هو:",
  [vec_opt(2, 10, 1), vec_opt(-4, -2, 11), vec_opt(3, 6, -5), vec_opt(8, -8, -5)],
  r"$\overrightarrow{LN}=N-L=\langle 3,\,6,\,-5\rangle$ ، و $\overrightarrow{MS}=S-M$" "\n"
  r"$S=M+\overrightarrow{LN}=\langle -1+3,\ 4+6,\ 6-5\rangle=\langle 2,\,10,\,1\rangle$",
  truth=lambda: (lambda s_: T3(s_.subs(solve(list((N41_19 - L41_19) - (s_ - M41_19)), list(s_), dict=True)[0])))(Matrix(symbols('s1:4'))),
  tag='المتجهات: نقطة ومتجه موقع'),
# [v8] 2023 #17: F on PQ with PF = (2/3) PQ -> the position vector of F; use 1 (paper 12 has KQ = 3 PK); the ratios 3/4
# (f9q40, n7q19) and 2/3 (u6e7q6) are published, so here PF = (3/5) PQ, the points given by coordinates and the position
# vector asked; options = the model's grid: 3/5 of PQ or 2/5 (measured from Q) x P added or not
Q('f19q42', U6[1], 'medium',
  r"إذا كانت: $P(-4,\,3,\,7)$ ، $Q(6,\,-2,\,-8)$ ، وكانت $F$ نقطة على $\overline{PQ}$ بحيث $\overrightarrow{PF}=\frac{3}{5}\overrightarrow{PQ}$ ، فإنّ متجه الموقع للنقطة $F$ هو:",
  [vec_opt(2, 0, -2), vec_opt(0, 1, 1), vec_opt(6, -3, -9), vec_opt(4, -2, -6)],
  r"$\overrightarrow{PQ}=\langle 10,\,-5,\,-15\rangle$ ، و $\overrightarrow{PF}=\dfrac35\langle 10,\,-5,\,-15\rangle=\langle 6,\,-3,\,-9\rangle$" "\n"
  r"$F=P+\overrightarrow{PF}=\langle -4+6,\ 3-3,\ 7-9\rangle=\langle 2,\,0,\,-2\rangle$",
  truth=T3(P42_19 + R(3, 5)*(Q42_19 - P42_19)), tag='تقسيم قطعة مستقيمة بنسبة'),
# [L7] E (expected: the relation between two lines, the book's lesson and the essays of 2023-2025), template 2024 #19; this
# set: a pair that does not intersect, here parallel and distinct (published: intersecting f2q43, n5q21, skew n2q22,
# coincident n3q22): the directions are multiples (<-3, 6, -6> = -3<1, -2, 2>) and the point (4, -5, 5) of the second line
# satisfies the x and y equations of the first with t = 2 but not the z equation (the trap: coincident); options = the
# four words
Q('f19q43', U6[2], 'medium',
  r"العلاقة بين المستقيمين: $\vec{\mathbf{r}}_1=\langle 2,\,-1,\,3\rangle+t\langle 1,\,-2,\,2\rangle$ و $\vec{\mathbf{r}}_2=\langle 4,\,-5,\,5\rangle+s\langle -3,\,6,\,-6\rangle$ هي أنّهما:",
  rel_opts('parallel'),
  r"$\langle -3,\,6,\,-6\rangle=-3\langle 1,\,-2,\,2\rangle$ ، فالمستقيمان متوازيان أو منطبقان." "\n"
  r"هل النقطة $(4,\,-5,\,5)$ على المستقيم الأول؟ $2+t=4 \Rightarrow t=2$ ، و $-1-2(2)=-5$ ✔ ، لكن $3+2(2)=7\ne5$ ، فليست عليه، والمستقيمان متوازيان",
  truth=classify((2, -1, 3), (1, -2, 2), (4, -5, 5), (-3, 6, -6)), tag='العلاقة بين مستقيمين'),
# [D5] 2026 #45: the triangle from BA and BC with a zero dot product (the right angle not stated); use 2: the right angle
# at C with CA and CB given (both out of C); legs 10 and 13 (published: 6 & 12, 6 & 9, 6 & 15, 7 & 14, 9 & 18, 9 & 12,
# 3 & 12); options = the model's list: (1/2)|CA||CB| = 65, without the 1/2 (130), the two lengths added (23), |CB| taken as
# the sum of its components (3 - 4 + 12 = 11: 55)
Q('f19q44', U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{CA}=\langle 8,\,6,\,0\rangle$ ، $\overrightarrow{CB}=\langle 3,\,-4,\,12\rangle$ ، فإنّ مساحته بالوحدات المربعة تساوي:",
  [O('65', 65), O('130', 130), O('23', 23), O('55', 55)],
  r"$\overrightarrow{CA}\cdot\overrightarrow{CB}=24-24+0=0$ ، فالزاوية $C$ قائمة، و $CA$ و $CB$ ضلعا القائمة" "\n"
  r"$|\overrightarrow{CA}|=\sqrt{64+36}=10$ ، $|\overrightarrow{CB}|=\sqrt{9+16+144}=13$ ، والمساحة $\dfrac12\times10\times13=65$",
  truth=V(8, 6, 0).cross(V(3, -4, 12)).norm()/2, tag='مساحة مثلث باستعمال الضرب القياسي'),
# [D7] 2025 #20: the angle between two vectors from their magnitudes and their dot product; use 1 (paper 15 has the obtuse
# one): a positive dot product, cos = 12/(3 sqrt 2 x 4) = sqrt 2/2 -> 45 degrees (published: 60, 2pi/3, 135, 5pi/6, 120);
# options in degrees = list (the option set of f10q45, 45/135/60/120, is not repeated): 45, sqrt 2 taken as 2 (|c| read as
# 6: cos = 1/2, 60), sqrt 2 dropped (|c| read as 3: cos = 1, 0), the supplement of 45 (135: the obtuse angle of cos = -sqrt 2/2)
Q('f19q45', U6[3], 'medium',
  r"إذا كان: $|\vec{\mathbf{c}}|=3\sqrt{2}$ ، $|\vec{\mathbf{d}}|=4$ ، $\vec{\mathbf{c}}\cdot\vec{\mathbf{d}}=12$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{c}}$ و $\vec{\mathbf{d}}$ هو:",
  [O(r'45^{\circ}', 45, sym=DEG19), O(r'60^{\circ}', 60, sym=DEG19), O(r'0^{\circ}', 0, sym=DEG19), O(r'135^{\circ}', 135, sym=DEG19)],
  r"$\cos\theta=\dfrac{12}{3\sqrt2\times4}=\dfrac{12}{12\sqrt2}=\dfrac{1}{\sqrt2}=\dfrac{\sqrt2}{2} \Rightarrow \theta=45^{\circ}$",
  truth=acos(12/(3*sqrt(2)*4))*180/pi, tag='الزاوية بين متجهين'),
# ---------------- unit 7
# [G5] 2025 #21: which experiment is geometric; options = geometric (two dice thrown until the first double), binomial (two
# dice thrown 8 times, the number of doubles counted), balls drawn without replacement until the first white one (the
# probability of success changes), students asked until the second one who studies engineering (published contexts: blood
# group O, cards, a coin, 3 balls together, heights)
IndexQ('f19q46', U7[1], 'easy',
  r"إحدى التجارب الآتية تُمثّل تجربة احتمالية هندسية:",
  [T('إلقاء حجري نرد منتظمين معًا بشكل متكرّر، ثم التوقّف عند ظهور العدد نفسه على الحجرين أوّل مرّة', 'geo'),
   T('إلقاء حجري نرد منتظمين معًا $8$ مرّات، ثم تسجيل عدد مرّات ظهور العدد نفسه على الحجرين', 'bin'),
   T('سحب كرات واحدة تلو الأخرى دون إرجاع من كيس فيه $3$ كرات بيضاء و $5$ كرات سوداء، ثم التوقّف عند سحب أوّل كرة بيضاء', 'norep'),
   T('سؤال طلبة إحدى الجامعات واحدًا تلو الآخر عن تخصّصهم، ثم التوقّف عند ثاني طالب يدرس الهندسة', 'second')],
  r"التجربة الهندسية: محاولات مستقلّة متكرّرة باحتمال نجاح ثابت، **وتتوقّف عند أوّل نجاح** (عدد المحاولات غير محدّد مسبقًا)." "\n"
  r"إلقاء الحجرين $8$ مرّات تجربة ذات حدّين (عدد ثابت من المحاولات)، والسحب دون إرجاع يغيّر احتمال النجاح من سحبة إلى أخرى، والتوقّف عند ثاني طالب ليس توقّفًا عند أوّل نجاح.",
  truth=lambda vals: only(vals, lambda v_: v_ == 'geo'), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B2] 2023s #22 / 2024 #21: P(X = k) of a binomial variable in a short context; use 2 (decimals; paper 16 has fractions):
# a tennis player's serve succeeds with probability 0.8, 4 serves, exactly 3 -> 4(0.8)^3(0.2) = 0.4096; options = 2x2
# grid: the coefficient C(4, 3) kept or forgotten x the exponents right or swapped (= p and q swapped)
Q('f19q47', U7[1], 'easy',
  r"احتمال أن ينجح لاعب تنس في إرساله هو $0.8$. إذا أرسل اللاعب $4$ إرسالات، فإنّ احتمال أن ينجح في $3$ منها بالضبط هو:",
  [D('0.4096'), D('0.1024'), D('0.0256'), D('0.0064')],
  r"$X\sim B(4,\,0.8)$: $P(X=3)=\binom43(0.8)^3(0.2)=4\times0.512\times0.2=0.4096$",
  truth=binom(4, R(8, 10), 3), tag='توزيع ذي الحدين: حساب احتمال'),
# [N3] 2025 #24: symmetry of the normal curve without a table; use 1 (the first ask): P(X > mu + c) = a given -> P(X < mu - c),
# with a numeric mean and BOTH the given and the ask written in words (the given as a percentage of the cups, the ask for a
# cup chosen at random; f4q49 has both in P(...) symbols, n7q30 a symbolic mean): the coffee a machine pours,
# X ~ N(200, sigma^2), 23 % of the cups above 212 mL, i.e. P(X > 212) = 0.23 (published contexts: watermelons, restaurant
# orders, screws, phone calls, olive-oil tins); options = a, 1 - a, 1 - 2a, 2a
Q('f19q48', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(200,\,\sigma^2)$ على حجم القهوة (بالمللتر) الذي تصبّه آلة في الكوب الواحد. إذا كان حجم القهوة يزيد على $212\ \text{mL}$ في $23\%$ من الأكواب، فإنّ احتمال أن يقلّ حجم القهوة في كوب يُختار عشوائيًّا عن $188\ \text{mL}$ هو:",
  [D('0.23'), D('0.77'), D('0.54'), D('0.46')],
  r"$23\%$ من الأكواب تعني: $P(X>212)=0.23$ ؛ و $212=200+12$ و $188=200-12$ متماثلتان حول الوسط $200$ ، والمنحنى متماثل حول الوسط، إذن $P(X<188)=P(X>212)=0.23$",
  truth=lambda: R(str(round(float((1 + erf(-erfinv(2*R(77, 100) - 1)))/2), 4))), tag='التوزيع الطبيعي: التماثل'),
# [N1] 2025s #23: a probability in a context given in words (the mean and the SD), with the table shared by items 49-50;
# use 5 (P(X > a) with a below the mean; paper 15 has it with N(30, 25) in symbols): the time shoppers spend in a shopping
# centre, mu = 32 min, sigma = 8 min, P(X > 22) = P(Z > -1.25) = 0.8944; options = the grid of f6q49: P(Z < 1.25) (right),
# its complement 0.1056, the area between 22 and the mean only (0.3944), 0.5 + the tail beyond 1.25 (0.6056)
Q('f19q49', U7[2], 'medium',
  r"تتوزّع الأزمنة التي يقضيها المتسوّقون في أحد المراكز التجارية توزيعًا طبيعيًّا وسطه الحسابي $32\ \text{min}$ وانحرافه المعياري $8\ \text{min}$. إذا اختير متسوّق عشوائيًّا، فإنّ احتمال أن يزيد الزمن الذي يقضيه في المركز على $22\ \text{min}$ هو:",
  [D('0.8944'), D('0.1056'), D('0.3944'), D('0.6056')],
  r"$z=\dfrac{22-32}{8}=-1.25$ ، و $P(X>22)=P(Z>-1.25)=P(Z<1.25)=0.8944$",
  truth=lambda: 1 - Ph(R(22 - 32, 8)), lead=ztable_note([49, 50], *ZS19), group=2, tag='التوزيع الطبيعي: حساب احتمال'),
# [N7] 2026 #50: sigma from the percentage above a value (closest table entry, two decimals); use 3: mu (papers 13 and 17
# have sigma), from a percentage ABOVE a value with the variance in N(mu, 0.09) (f7q50 has a percentage below, n9q29 an
# exact entry): a sprinter's 100 m times, 10 % above 12 s, P(Z < z) = 0.90 -> closest entry 0.8997 (z = 1.28); options =
# 2x2 grid: the sign of z sigma right (12 - 0.384) or slipped (12 + 0.384) x sigma = 0.3 or the variance 0.09 used as sigma
Q('f19q50', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(\mu,\,0.09)$ على الأزمنة (بالثواني) التي يقطع فيها عدّاء مسافة $100\ \text{m}$ في تدريباته. إذا كانت $10\%$ من أزمنته تزيد على $12\ \text{s}$ ، فإنّ قيمة $\mu$ (مُقرَّبًا إلى أقرب منزلتين عشريتين) هي:",
  [D('11.62', 's'), D('12.38', 's'), D('11.88', 's'), D('12.12', 's')],
  r"$P(X>12)=0.10$ ، فالقيمة $12$ أكبر من الوسط، و $P(Z<z)=0.90$ أقرب قيمة لها في الجدول $0.8997$ عند $z=1.28$" "\n"
  r"$\dfrac{12-\mu}{0.3}=1.28 \Rightarrow \mu=12-1.28\times0.3=11.616\approx11.62\ \text{s}$",
  truth=lambda: R(str(round(float(12 - R(3, 10)*zclosest(R(90, 100), ZS19)), 2))), tag='التوزيع الطبيعي: إيجاد الوسط الحسابي'),
]
