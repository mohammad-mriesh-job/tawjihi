"""Full-year mock paper 18, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap18 = Symbol('a', positive=True)
k18 = Symbol('k', positive=True)
mu18 = Symbol('mu', positive=True)
pp18 = Symbol('p', positive=True)
n18, c18, s18 = Symbol('n'), Symbol('c'), Symbol('s')
pw30_18 = [(0, -2), (1, -2), (2, 0), (3, 2), (5, 2), (6, 0), (7, -2)]   # item 30: below, above, below the x-axis
rate32_18 = -R(2, 5)*exp(-R(2, 5)*t)/(1 + exp(-R(2, 5)*t))**2

B18 = [
# ---------------- unit 5
# [x3] 2025s #1: integral of 3 sqrt(x) - 2^(-x); here 5 times the cube root of x^2 minus 8^(-x) (published roots: sqrt x,
# the fourth root of x, sqrt(x^3), the cube root of x; bases 2, 3, 4, 7); options = the model's grid: 5 divided by the
# new exponent 5/3 (3) or multiplied by it (25/3) x the sign of the exponential term (the chain factor -1 of -x dropped)
Q('f18q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'5\sqrt[3]{x^{2}}-8^{-x}', 5*(x**2)**R(1, 3) - 8**(-x))),
  [A(r'3\sqrt[3]{x^{5}}+\frac{8^{-x}}{\ln 8}+C', 3*(x**5)**R(1, 3) + 8**(-x)/log(8)),
   A(r'3\sqrt[3]{x^{5}}-\frac{8^{-x}}{\ln 8}+C', 3*(x**5)**R(1, 3) - 8**(-x)/log(8)),
   A(r'\frac{25}{3}\sqrt[3]{x^{5}}+\frac{8^{-x}}{\ln 8}+C', R(25, 3)*(x**5)**R(1, 3) + 8**(-x)/log(8)),
   A(r'\frac{25}{3}\sqrt[3]{x^{5}}-\frac{8^{-x}}{\ln 8}+C', R(25, 3)*(x**5)**R(1, 3) - 8**(-x)/log(8))],
  r"$\displaystyle\int5x^{\frac23}dx=5\cdot\frac{x^{\frac53}}{\frac53}=3x^{\frac53}=3\sqrt[3]{x^5}$ ، و $\displaystyle\int-8^{-x}dx=-\frac{8^{-x}}{-\ln8}=\frac{8^{-x}}{\ln8}$" "\n"
  r"الناتج: $3\sqrt[3]{x^5}+\dfrac{8^{-x}}{\ln8}+C$",
  truth=5*(x**2)**R(1, 3) - 8**(-x), tag='تكامل الاقتران الأسي'),
# [i4] 2023s #3: tan^2 2x - sec^2 2x collapses to -1; here the same pair with one more term, 2x + tan^2 5x - sec^2 5x
# (published: tan^2 2x, tan^2(x/2), cot^2(x/3), cot^2 4x, all without another term); options = the model's: x^2 - x,
# x^2 + x (identity with the wrong sign), x^2 + x - (2/5)tan 5x (tan^2 = 1 - sec^2), x^2 - x + (2/5)tan 5x (the minus
# before sec^2 ignored)
Q('f18q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'2x+\tan^{2}5x-\sec^{2}5x', 2*x + tan(5*x)**2 - sec(5*x)**2)),
  [A(r'x^{2}-x+C', x**2 - x), A(r'x^{2}+x+C', x**2 + x),
   A(r'x^{2}+x-\frac{2}{5}\tan 5x+C', x**2 + x - R(2, 5)*tan(5*x)), A(r'x^{2}-x+\frac{2}{5}\tan 5x+C', x**2 - x + R(2, 5)*tan(5*x))],
  r"$\tan^2 5x=\sec^2 5x-1$ ، إذن $\tan^2 5x-\sec^2 5x=-1$ ، والمكامَل $2x-1$" "\n"
  r"$\displaystyle\int(2x-1)\,dx=x^2-x+C$",
  truth=2*x + tan(5*x)**2 - sec(5*x)**2, tag='تكامل باستعمال متطابقات فيثاغورس'),
# [g1] 2026r #4: 6/(2x + 2) on [0, 1] -> 3 ln 2 (the lower limit gives ln 2, not ln 1 = 0); here 10/(5x + 3) on [0, 3]
# -> 2(ln 18 - ln 3) = 2 ln 6 (published: 6/(2x + 5), 8/(2x - 1), 12/(3x + 3)); options = k ln m: the lower limit
# dropped (2 ln 18), ln 18 - ln 3 taken as ln 15, the chain factor 5 multiplied (50 ln 6)
Q('f18q28', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{0}^{3}«0»\,dx$ هي:", (r'\frac{10}{5x+3}', 10/(5*x + 3))),
  [O(r'2\ln 6', 2*log(6)), O(r'2\ln 18', 2*log(18)), O(r'2\ln 15', 2*log(15)), O(r'50\ln 6', 50*log(6))],
  r"$\displaystyle\int\frac{10}{5x+3}dx=\frac{10}{5}\ln|5x+3|=2\ln|5x+3|$" "\n"
  r"$\big[2\ln(5x+3)\big]_0^3=2\ln18-2\ln3=2\ln\dfrac{18}{3}=2\ln6$",
  truth=ig(10/(5*x + 3), (x, 0, 3)), tag='التكامل المحدود: ناتج لوغاريتمي'),
# [m1] 2026 #30: total distance for v = 4 sin t on [0, 2pi] (two equal arches, displacement 0); use 1 (two arches; f12q28
# is the one-zero use): v = pi sin(pi t) on [0, 2] (the factor pi inside the sine; published: sin t, cos t, sin 2t, sin 3t,
# sin(t/2), cos(t/2), cos(t/3), cos 3t); options = a list of nameable slips: the displacement (0), one arch only (2),
# the chain factor pi not divided (-pi cos(pi t): 4 pi)
Q('f18q29', U5[1], 'medium',
  F(r"إذا تحرّك جُسيم في مسار مستقيم، وكانت سرعته تُعطى بالاقتران: $v(t)=«0»$ ، حيث $v$ سرعته بالمتر لكل ثانية، و $t$ الزمن بالثواني، فإنّ المسافة الكلية بالأمتار التي قطعها الجُسيم في الفترة $[0,\,2]$ هي:", (r'\pi\sin(\pi t)', pi*sin(pi*t))),
  [O('4', 4), O('0', 0), O('2', 2), O(r'4\pi', 4*pi)],
  r"$v=0$ عندما $\sin(\pi t)=0$ ، أي عند $t=1$ داخل الفترة، و $\displaystyle\int\pi\sin(\pi t)\,dt=-\cos(\pi t)$" "\n"
  r"المسافة: $\displaystyle\left|\int_0^1v\,dt\right|+\left|\int_1^2v\,dt\right|=|1+1|+|-1-1|=2+2=4$",
  truth=num(Integral(Abs(pi*sin(pi*t)), (t, 0, 2))), tag='الحركة: المسافة الكلية من السرعة'),
# [o4] E (old curriculum: 2022s #3, 2021s #16: the integral of f and of |f| from a piecewise-linear graph; 2023o #8),
# template 2024 #4: the published two ask the signed integral, so here the AREA between the graph and the x-axis on
# [0, 7] (parts below, above and below the axis: 3, 6 and 1); options = the area (10), the signed integral (6 - 4 = 2),
# the part above the axis only (6), the parts below it only (4)
Q('f18q30', U5[1], 'medium',
  r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى الاقتران $f$ في الفترة $[0,\,7]$ ، فإنّ مساحة المنطقة المحصورة بين منحنى الاقتران $f$ والمحور $x$ والمستقيمين: $x=0\ ,\ x=7$ (بالوحدات المربعة) هي:",
  [O('10', 10), O('2', 2), O('6', 6), O('4', 4)],
  r"تحت المحور $x$: على $[0,\,2]$ مستطيل ومثلث مساحتهما $2+1=3$ ، وعلى $[6,\,7]$ مثلث مساحته $1$" "\n"
  r"فوق المحور $x$: على $[2,\,6]$ شبه منحرف مساحته $1+4+1=6$ ، والمساحة الكلية $3+6+1=10$",
  truth=pw_integral(pw30_18, 0, 7, absolute=True),
  figure=figure('f18q30', pw_graph(pw30_18, (-0.6, 7.8), (-2.8, 2.9), range(0, 8), (-2, -1, 1, 2), (3.3, 2.3)), 3.9, 2.9),
  tag='التكامل المحدود: اقتران متعدد القاعدة'),
# [l1] 2023 #7: (ln x)^4 / x -> (1/5)(ln x)^5 by u = ln x; every power 2-6 is published with ln x, so here ln 5x:
# (ln 5x)^3 / x (u = ln 5x, du = dx/x: the 5 cancels in the derivative); options = 2x2 grid: divided by the new power 4
# or by the old one 3 x the 5 kept out of du or divided (du taken as 5 dx/x)
Q('f18q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{(\ln 5x)^{3}}{x}', log(5*x)**3/x)),
  [A(r'\frac{1}{4}(\ln 5x)^{4}+C', log(5*x)**4/4), A(r'\frac{1}{3}(\ln 5x)^{4}+C', log(5*x)**4/3),
   A(r'\frac{1}{20}(\ln 5x)^{4}+C', log(5*x)**4/20), A(r'\frac{1}{15}(\ln 5x)^{4}+C', log(5*x)**4/15)],
  r"$u=\ln5x \Rightarrow du=\dfrac{5}{5x}\,dx=\dfrac1x\,dx$" "\n"
  r"$\displaystyle\int u^3\,du=\frac{u^4}{4}+C=\frac14(\ln5x)^4+C$",
  truth=log(5*x)**3/x, tag='التكامل بالتعويض: لوغاريتمات'),
# [k2] 2025s #9: a quantity from its rate -k e^(-kt)/(1 + e^(-kt))^2 and its initial value (drug concentration); here
# the length of a metal rod cooling after it leaves a furnace, k = 0.4, L(0) = 100.5 cm (published: a river level,
# water in a tank, newspaper subscribers); options = the grid of f6q32: the sign of the fraction x the constant found
# from L(0) (with 1/(1 + e^0) = 1/2) or taken as the initial value
IndexQ('f18q32', U5[2], 'hard',
  F(r"يُمثّل الاقتران $L(t)$ طول قضيب فلزّي (بالسنتيمتر) بعد $t$ دقيقة من إخراجه من فرن. إذا كان طول القضيب لحظة إخراجه من الفرن $100.5\ \text{cm}$ ، وأخذ يتغيّر بمعدّل $L'(t)=«0»$ ، فإنّ قاعدة الاقتران $L(t)$ هي:", (r'\frac{-0.4\,e^{-0.4t}}{(1+e^{-0.4t})^{2}}', rate32_18)),
  [O(r'L(t)=\frac{-1}{1+e^{-0.4t}}+101', -1/(1 + exp(-R(2, 5)*t)) + 101, 'eq'), O(r'L(t)=\frac{1}{1+e^{-0.4t}}+100', 1/(1 + exp(-R(2, 5)*t)) + 100, 'eq'),
   O(r'L(t)=\frac{-1}{1+e^{-0.4t}}+100.5', -1/(1 + exp(-R(2, 5)*t)) + R(201, 2), 'eq'), O(r'L(t)=\frac{1}{1+e^{-0.4t}}+100.5', 1/(1 + exp(-R(2, 5)*t)) + R(201, 2), 'eq')],
  r"$u=1+e^{-0.4t} \Rightarrow du=-0.4e^{-0.4t}\,dt$ ، إذن $\displaystyle\int\frac{du}{u^2}=-\frac1u+C$ ، أي $L(t)=\dfrac{-1}{1+e^{-0.4t}}+C$" "\n"
  r"$L(0)=-\dfrac12+C=100.5 \Rightarrow C=101$",
  truth=lambda vals: only(vals, lambda L_: ode_t_ok(L_, rate32_18, 0, R(201, 2))), tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [f4] 2025 #2: improper rational function, one-step division x + c/(x - a); second use (f15q33 is the cubic of 2026r #3):
# a quadratic whose first two terms are 2x(x - 5): (2x^2 - 10x + 3)/(x - 5) = 2x + 3/(x - 5) (published divisors: x - 4,
# x - 3, x + 1, x + 2, x + 3); options = the model's grid: x^2 vs 2x^2 (the power rule not divided) x sign of the ln term
Q('f18q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2x^{2}-10x+3}{x-5}', (2*x**2 - 10*x + 3)/(x - 5))),
  [A(r'x^{2}+3\ln|x-5|+C', x**2 + 3*log(x - 5)), A(r'x^{2}-3\ln|x-5|+C', x**2 - 3*log(x - 5)),
   A(r'2x^{2}+3\ln|x-5|+C', 2*x**2 + 3*log(x - 5)), A(r'2x^{2}-3\ln|x-5|+C', 2*x**2 - 3*log(x - 5))],
  r"$2x^2-10x+3=2x(x-5)+3$ ، إذن $\dfrac{2x^2-10x+3}{x-5}=2x+\dfrac{3}{x-5}$" "\n"
  r"$\displaystyle\int\left(2x+\frac{3}{x-5}\right)dx=x^2+3\ln|x-5|+C$",
  truth=(2*x**2 - 10*x + 3)/(x - 5), tag='التكامل بالكسور الجزئية: كسر غير فعلي'),
# [h6] 2023 #11: the integral from 0 to 1 of x 4^x by parts; bases 2, 3, 4, 5 and 10 are published, so here the base e
# with a chain factor: x e^(4x) on [0, 1] (v = e^(4x)/4, the second part e^(4x)/16; x e^(2x) and x e^(3x) are used by
# other patterns); options = the model's grid: sign of the second part x the lower-limit term e^0/16 = 1/16 kept or forgotten
Q('f18q34', U5[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'x\,e^{4x}', x*exp(4*x))),
  [O(r'\frac{3e^{4}+1}{16}', (3*E**4 + 1)/16), O(r'\frac{5e^{4}-1}{16}', (5*E**4 - 1)/16),
   O(r'\frac{3e^{4}}{16}', 3*E**4/16), O(r'\frac{5e^{4}}{16}', 5*E**4/16)],
  r"بالأجزاء: $u=x$ ، $dv=e^{4x}dx \Rightarrow v=\dfrac{e^{4x}}{4}$: $\displaystyle\int xe^{4x}dx=\frac{xe^{4x}}{4}-\frac{e^{4x}}{16}$" "\n"
  r"$\left[\dfrac{xe^{4x}}{4}-\dfrac{e^{4x}}{16}\right]_0^1=\left(\dfrac{e^4}{4}-\dfrac{e^4}{16}\right)-\left(0-\dfrac{1}{16}\right)=\dfrac{3e^4+1}{16}$",
  truth=ig(x*exp(4*x), (x, 0, 1)), tag='التكامل المحدود بالأجزاء'),
# [a1] 2026r #6: the shaded area under k/x from 1 to a (figure) equals m -> a; second use (the figure; f16q35 is 1/(2x),
# stem only): 10/x and 50 -> ln a = 5 (published coefficients 2-9 and 1/2; published ratios m/k: 2, 3, 4, 6); options =
# powers of e: the coefficient as the exponent (e^10), ln 1 taken as 1 (10(ln a - 1) = 50: e^6), the area as the exponent
Q('f18q35', U5[5], 'easy',
  F(r"يُبيّن التمثيل البياني الآتي مُنحنى الاقتران: $f(x)=«0»\ ,\ x\neq 0$ . إذا كانت مساحة المنطقة المُظلَّلة هي $50$ وحدة مربعة، فإنّ قيمة الثابت $a$ هي:", (r'\frac{10}{x}', 10/x)),
  [O(r'e^{5}', E**5), O(r'e^{10}', E**10), O(r'e^{6}', E**6), O(r'e^{50}', E**50)],
  r"$\displaystyle\int_1^a\frac{10}{x}\,dx=10\big[\ln x\big]_1^a=10\ln a-10\ln1=10\ln a$" "\n"
  r"$10\ln a=50 \Rightarrow \ln a=5 \Rightarrow a=e^5$",
  truth=lambda: solve(ig(10/x, (x, 1, ap18)) - 50, ap18)[0],
  figure=figure('f18q35', kx_fig(10/x, 1, 4.6, (-0.5, 6.4), (-1.3, 11.6), {0: '$0$', 1: '$1$', 4.6: '$a$'}, (2.1, 5.7, r'$f(x)=\frac{10}{x}$')), 3.8, 2.8),
  tag='المساحة: إيجاد ثابت'),
# [a2] 2024s #8: the area under k/(x + 3) on [0, 9] equals ln 16 -> k = 2 (the rule printed on the figure only); use 1:
# k/(x + 16) on [0, 16] and ln 8 -> k ln 2 = 3 ln 2 (the ratio 32 : 16 = 2; published ratios 3, 4, 5, 9 and divisors
# x + 1, 2, 3, 4, 5, 8, 9); options = k and its reciprocal (the ratio of logarithms inverted) x the lower limit k ln 16
# subtracted or forgotten (k ln 32 = ln 8: 3/5)
Q('f18q36', U5[5], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كانت مساحة المنطقة المُظلَّلة تساوي $«0»$ وحدة مربعة، فإنّ قيمة الثابت $k$ هي:", (r'\ln 8', log(8))),
  [O('3', 3), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{3}{5}', R(3, 5)), O(r'\frac{5}{3}', R(5, 3))],
  r"$\displaystyle\int_0^{16}\frac{k}{x+16}\,dx=k\big[\ln(x+16)\big]_0^{16}=k(\ln32-\ln16)=k\ln2$" "\n"
  r"$k\ln2=\ln8=3\ln2 \Rightarrow k=3$",
  truth=lambda: solve(ig(k18/(x + 16), (x, 0, 16)) - log(8), k18)[0],
  figure=figure('f18q36', shaded(3/(x + 16), 0, 16, (-1.8, 19.6), (-0.02, 0.235), {0: '$0$', 16: '$16$'}, (5.6, 0.19, r'$f(x)=\frac{k}{x+16}$')), 3.8, 2.8),
  tag='المساحة: إيجاد ثابت'),
# [e5] 2024 #13: dy/dx = e^(x + y) through (0, 0) -> e^(-y) = 2 - e^x; here e^(x/2 + y) (a fractional chain factor on the
# x side: the integral of e^(x/2) is 2e^(x/2); published: x + 2y, 2x + y, 2x - y, x - 3y); options = 2x2 grid: the factor
# 2 multiplied or 1/2 (divided the wrong way) x the minus of the integral of e^(-y) kept or lost; all four pass through
# (0, 0), so only the equation decides (the model's trap)
IndexQ('f18q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ ، الذي يُحقّق النقطة $(0,\,0)$ ، هو:", (r'e^{\frac{x}{2}+y}', exp(x/2 + y))),
  [O(r'e^{-y}=3-2e^{\frac{x}{2}}', exp(-y) - 3 + 2*exp(x/2), 'rel'), O(r'e^{-y}=2e^{\frac{x}{2}}-1', exp(-y) - 2*exp(x/2) + 1, 'rel'),
   O(r'2e^{-y}=3-e^{\frac{x}{2}}', 2*exp(-y) - 3 + exp(x/2), 'rel'), O(r'2e^{-y}=e^{\frac{x}{2}}+1', 2*exp(-y) - exp(x/2) - 1, 'rel')],
  r"$\dfrac{dy}{dx}=e^{\frac x2}e^{y} \Rightarrow e^{-y}dy=e^{\frac x2}dx \Rightarrow -e^{-y}=2e^{\frac x2}+C$" "\n"
  r"عند $(0,\,0)$: $-1=2+C \Rightarrow C=-3$ ، إذن $-e^{-y}=2e^{\frac x2}-3$ ، أي $e^{-y}=3-2e^{\frac x2}$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, exp(x/2 + y), 0, 0)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v1a] 2024 #17: the position vector of the midpoint of a segment whose ends are given with i, j, k; here the ends are
# given as points P and Q (published: OC, OD and OA, OB with i, j, k); options = the model's grid: sum or difference
# (Q - P) x halved or not
Q('f18q38', U6[1], 'easy',
  r"إذا كانت: $P(-3,\,7,\,2)$ ، $Q(5,\,-1,\,4)$ ، وكانت $M$ نقطة منتصف $\overline{PQ}$ ، فإنّ متجه الموقع للنقطة $M$ هو:",
  [ijk_opt(1, 3, 3), ijk_opt(2, 6, 6), ijk_opt(4, -4, 1), ijk_opt(8, -8, 2)],
  r"$M\left(\dfrac{-3+5}{2},\ \dfrac{7-1}{2},\ \dfrac{2+4}{2}\right)=(1,\,3,\,3)$ ، إذن $\overrightarrow{OM}=\hat{i}+3\hat{j}+3\hat{k}$",
  truth=T3((V(-3, 7, 2) + V(5, -1, 4))/2), tag='المتجهات: منتصف قطعة مستقيمة'),
# [v2a] 2026 #42: collinear points, AB (with the unknown) and AC given; use 2: the unknown inside AC, in its last component
# (published inside AC: the first and the middle component; f15q39 has it in the last component of PQ), AC = 4 AB;
# options as the model: the right value (7), the constant moved with the wrong sign (17), a + 5 matched with AC's
# first component (3), the ratio forgotten (AC = AB: -2)
Q('f18q39', U6[1], 'medium',
  r"إذا كانت $A,\ B,\ C$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{AB}=\langle 2,\,-1,\,3\rangle$ ، و $\overrightarrow{AC}=\langle 8,\,-4,\,a+5\rangle$ ، فإنّ قيمة $a$ التي تجعل النقاط $A,\ B,\ C$ تقع على استقامة واحدة هي:",
  [O('7', 7), O('17', 17), O('3', 3), O('-2', -2)],
  r"$\overrightarrow{AC}=k\,\overrightarrow{AB}$: من المركبة الأولى $8=2k \Rightarrow k=4$ (ومن الثانية $-4=-1\times4$ ✔)" "\n"
  r"المركبة الثالثة: $a+5=3k=12 \Rightarrow a=7$",
  truth=lambda: solve(list(V(8, -4, a + 5).cross(V(2, -1, 3))), a)[a], tag='النقاط على استقامة واحدة'),
# [v9] 2024 #18 / 2026r #14: the vector of a given magnitude; use 2: opposite to v, given with i, j, k, here |v| = 3 and
# the magnitude 15 (published opposite: |v| = 7 and 13, scale 2; same direction: |v| = 7, 9, 11); options = the grid of
# f6q42: scaled (-5v) vs the unit vector (stopped early) x opposite vs same direction
Q('f18q40', U6[1], 'medium',
  r"المتجه الذي مقداره $15$ وحدة، وفي عكس اتجاه المتجه $\vec{\mathbf{v}}=2\hat{i}+\hat{j}-2\hat{k}$ ، هو:",
  [ijk_opt(-10, -5, 10), ijk_opt(10, 5, -10), ijk_opt(-R(2, 3), -R(1, 3), R(2, 3)), ijk_opt(R(2, 3), R(1, 3), -R(2, 3))],
  r"$|\vec{\mathbf{v}}|=\sqrt{4+1+4}=3$ ، ومتجه الوحدة في عكس اتجاهه $-\dfrac{\vec{\mathbf{v}}}{3}$" "\n"
  r"المتجه المطلوب: $15\cdot\left(-\dfrac{\vec{\mathbf{v}}}{3}\right)=-5\vec{\mathbf{v}}=-10\hat{i}-5\hat{j}+10\hat{k}$",
  truth=T3(-15*V(2, 1, -2)/V(2, 1, -2).norm()), tag='متجه بمقدار معلوم في اتجاه معلوم'),
# [v14a] 2026 #41: cuboid in the ministry's drawing, vertex B given; use 1: the midpoint of a segment joining two vertices,
# here the diagonal BE of the front face x = 6 (published midpoints: GA, AC, CF; f12q42 is the vector AF); options = one
# vertex misread each time (E read as O: the centre (3, 1, 2); E read as A: (6, 1, 4); E read as F: (6, 2, 2))
Q('f18q41', U6[1], 'medium',
  r"في متوازي المستطيلات الآتي، إذا كانت إحداثيات الرأس $B$ هي: $(6,\,2,\,4)$ ، فإنّ إحداثيات نقطة منتصف $\overline{BE}$ هي:",
  [pt_opt(6, 1, 2), pt_opt(3, 1, 2), pt_opt(6, 1, 4), pt_opt(6, 2, 2)],
  r"من الشكل: $E(6,\,0,\,0)$ (على المحور $x$ تحت $A$)" "\n"
  r"منتصف $\overline{BE}$: $\left(\dfrac{6+6}{2},\ \dfrac{2+0}{2},\ \dfrac{4+0}{2}\right)=(6,\,1,\,2)$",
  truth=T3((V(6, 2, 4) + V(6, 0, 0))/2), figure=figure('f18q41', iso_box(6, 2, 4), 3.6, 3.2), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [v15] E (expected: showing that three points are collinear, essays 2023-2025), template 2026 #42: three points given
# and the unknown is the FIRST coordinate of the third point (f8q42: the second); DE = <2, -1, 2>, DF = <n - 1, -4, 8>,
# the second component gives the ratio 4; options as 2026 #42: the right value (9), the constant moved with the wrong
# sign (7), the ratio forgotten (DF = DE: 3), n - 1 matched with the neighbouring component -4 (-3)
Q('f18q42', U6[1], 'medium',
  r"إذا كانت: $D(1,\,3,\,-2)$ ، $E(3,\,2,\,0)$ ، $F(n,\,-1,\,6)$ ثلاث نقاط في الفضاء، فإنّ قيمة $n$ التي تجعل النقاط $D,\ E,\ F$ تقع على استقامة واحدة هي:",
  [O('9', 9), O('7', 7), O('3', 3), O('-3', -3)],
  r"$\overrightarrow{DE}=\langle 2,\,-1,\,2\rangle$ ، $\overrightarrow{DF}=\langle n-1,\,-4,\,8\rangle$ ، و $\overrightarrow{DF}=k\,\overrightarrow{DE}$: من المركبة الثانية $-4=-k \Rightarrow k=4$" "\n"
  r"(والثالثة $8=2\times4$ ✔) ، و $n-1=2k=8 \Rightarrow n=9$",
  truth=lambda: solve(list((V(n18, -1, 6) - V(1, 3, -2)).cross(V(3, 2, 0) - V(1, 3, -2))), n18)[n18],
  tag='النقاط على استقامة واحدة'),
# [L8] E (expected; essays: the point of intersection of two lines), template 2024 #19 (one coordinate equation gives the
# parameter at once): here l1 has a zero x-component (f10q43: l2 with a zero z-component), so x = 3 on it and 1 + s = 3
# gives s = 2 at once; options = 2x2 grid: s = 2 or the sign slip s = 4 (1 moved without its sign changed) x put in l2
# (right) or in l1 as t
Q('f18q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 3,\,-2,\,-2\rangle+t\langle 0,\,2,\,1\rangle$ معادلة متجهة للمستقيم $l_1$ ، وكانت: $\vec{\mathbf{r}}=\langle 1,\,6,\,-3\rangle+s\langle 1,\,-1,\,2\rangle$ معادلة متجهة للمستقيم $l_2$ ، وكان المستقيمان متقاطعين، فإنّ إحداثيات نقطة تقاطعهما هي:",
  [pt_opt(3, 4, 1), pt_opt(5, 2, 5), pt_opt(3, 2, 0), pt_opt(3, 6, 2)],
  r"على $l_1$ يكون $x=3$ دائمًا، فعند التقاطع: $1+s=3 \Rightarrow s=2$" "\n"
  r"النقطة على $l_2$: $(1+2,\ 6-2,\ -3+4)=(3,\,4,\,1)$ ، وهي على $l_1$ عند $t=3$: $(3,\ -2+6,\ -2+3)$ ✔",
  truth=lambda: (lambda s_: T3(V(3, -2, -2) + s_[t]*V(0, 2, 1)))(solve(list(V(3, -2, -2) + t*V(0, 2, 1) - V(1, 6, -3) - s18*V(1, -1, 2)), [t, s18], dict=True)[0]),
  tag='نقطة تقاطع مستقيمين'),
# [D1a] 2023 #19: perpendicular vectors, linear in the unknown; first use (<> notation; f11q44 has i, j, k with the unknown
# in the j component): the unknown alone in the last component of the second vector; options = right, the sign lost
# when moving -2 (2c = -2), a sign slip in one product ((-1)(6) taken as +6: c = -5), the third components equated (c = 2)
Q('f18q44', U6[3], 'easy',
  r"إذا كان المتجهان: $\vec{\mathbf{u}}=\langle 4,\,-1,\,2\rangle$ ، $\vec{\mathbf{v}}=\langle 1,\,6,\,c\rangle$ متعامدين، فإنّ قيمة الثابت $c$ هي:",
  [O('1', 1), O('-1', -1), O('-5', -5), O('2', 2)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=0$: $(4)(1)+(-1)(6)+(2)(c)=4-6+2c=2c-2=0 \Rightarrow c=1$",
  truth=lambda: solve(V(4, -1, 2).dot(V(1, 6, c18)), c18)[0], tag='التعامد وإيجاد ثوابت'),
# [D9] E (expected: the angle of a triangle from its vertices, essays 2023-2025), template 2025 #20 (the angle between two
# vectors): the angle KLM needs LK and LM (both starting at L); a 30-60-90 triangle with the right angle at K and the
# asked angle the 60-degree one (f2q45 asked the 30-degree one, n4q25 a 120-degree one); options = the right angle, the
# supplement (one vector reversed: KL with LM), the angle at K (pi/2) and the angle at M (pi/6): the vertex misread
Q('f18q45', U6[3], 'medium',
  r"إذا كانت: $K(1,\,0,\,2)$ ، $L(2,\,1,\,2)$ ، $M(2,\,-1,\,4)$ رؤوس المثلث $KLM$ ، فإنّ قياس الزاوية $KLM$ هو:",
  [O(r'\frac{\pi}{3}', pi/3), O(r'\frac{2\pi}{3}', 2*pi/3), O(r'\frac{\pi}{2}', pi/2), O(r'\frac{\pi}{6}', pi/6)],
  r"$\overrightarrow{LK}=\langle -1,\,-1,\,0\rangle$ ، $\overrightarrow{LM}=\langle 0,\,-2,\,2\rangle$ ، $\overrightarrow{LK}\cdot\overrightarrow{LM}=0+2+0=2$" "\n"
  r"$\cos\theta=\dfrac{2}{\sqrt2\times\sqrt8}=\dfrac24=\dfrac12 \Rightarrow \theta=\dfrac{\pi}{3}$",
  truth=ang(V(1, 0, 2) - V(2, 1, 2), V(2, -1, 4) - V(2, 1, 2)), tag='الزاوية بين متجهين: زاوية في مثلث'),
# ---------------- unit 7
# [G1] 2025s #21 / 2024s #21: repeated independent trials until the first success; use 2: a spinner (figure) with a named
# event, here 6 congruent sectors numbered 1-6 and a number greater than 4 (p = 1/3), P(X = 3) (published spinners ask
# E(X): 10 and 5 sectors; the die of f6q46 has p = 1/4); options = q^2 p, q p (X = 2), q^3 p (X = 4), q^2 (p forgotten)
Q('f18q46', U7[1], 'easy',
  r"يُمثّل الشكل الآتي قرصًا مُقسّمًا إلى $6$ قطاعات دائرية متطابقة. إذا أُدير مؤشّر القرص مرّة تلو الأخرى حتى يقف عند قطاع يحمل عددًا أكبر من $4$ أوّل مرّة، فإنّ احتمال أن يُدار المؤشّر $3$ مرّات بالضبط هو:",
  [O(r'\frac{4}{27}', R(4, 27)), O(r'\frac{2}{9}', R(2, 9)), O(r'\frac{8}{81}', R(8, 81)), O(r'\frac{4}{9}', R(4, 9))],
  r"العددان الأكبر من $4$ هما $5$ و $6$ ، إذن $p=\dfrac26=\dfrac13$ و $X\sim Geo\left(\frac13\right)$" "\n"
  r"$P(X=3)=\left(\dfrac23\right)^2\left(\dfrac13\right)=\dfrac{4}{27}$",
  truth=geo(R(1, 3), 3),
  figure=figure('f18q46', spinner_fig([str(i_) for i_ in range(1, 7)], pointer_deg=200), 2.6, 2.6),
  tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [G4] 2026 #46: a ratio of two geometric probabilities -> E(X); second use: P(X = 5)/P(X = 8) = 512/343 (three apart,
# (1 - p)^3 = 343/512, 1 - p = 7/8, p = 1/8 (the sets of 1 - p = 5/8 and 7/10 are u7e8q6's and f2q46's); published 1 - p: 5/6, 4/5, 5/7, 3/7, 9/10, 3/4, 3/5, 2/3, 6/7 and the
# pairs (4, 7), (5, 7), (1, 4), (2, 5), (3, 5), (2, 4), (6, 3)); options = 1/p, p, 1 - p, 1/(1 - p)
Q('f18q47', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $\dfrac{P(X=5)}{P(X=8)}=\dfrac{512}{343}$ ، فإنّ التوقّع للمتغيّر العشوائي $X$ هو:",
  [O('8', 8), O(r'\frac{1}{8}', R(1, 8)), O(r'\frac{7}{8}', R(7, 8)), O(r'\frac{8}{7}', R(8, 7))],
  r"$\dfrac{P(X=5)}{P(X=8)}=\dfrac{(1-p)^4p}{(1-p)^7p}=\dfrac{1}{(1-p)^3}=\dfrac{512}{343} \Rightarrow (1-p)^3=\dfrac{343}{512} \Rightarrow 1-p=\dfrac78 \Rightarrow p=\dfrac18$" "\n"
  r"$E(X)=\dfrac1p=8$",
  truth=lambda: 1/[s_ for s_ in solve(Eq(geo(pp18, 5)/geo(pp18, 8), R(512, 343)), pp18) if s_.is_real and 0 < s_ < 1][0],
  tag='التوزيع الهندسي: نسبة احتمالين والتوقع'),
# [B4] 2024 #22: X ~ B(4, p), P(X = 1) = P(X = 2) -> p = 0.4, then the VARIANCE (0.96; options 0.4, 1.6, 0.96, 2.4); use 5
# (form 5), asked as the model asks it (f5q48 asked E(X)); the pair (1, 2) is in u7e4q5 and n5q27 and (0, 1) in f5q48,
# so here P(X = 2) = P(X = 3) with B(8, p): 28 q = 56 p -> p = 1/3; options = the model's list: npq, p, np, nq
Q('f18q48', U7[1], 'medium',
  r"إذا كان: $X\sim B(8,\,p)$ ، وكان: $P(X=2)=P(X=3)$ ، فإنّ التباين للمتغيّر العشوائي $X$ هو:",
  [O(r'\frac{16}{9}', R(16, 9)), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{8}{3}', R(8, 3)), O(r'\frac{16}{3}', R(16, 3))],
  r"$\binom82p^2(1-p)^6=\binom83p^3(1-p)^5 \Rightarrow 28(1-p)=56p \Rightarrow 1-p=2p \Rightarrow p=\dfrac13$" "\n"
  r"$\text{Var}(X)=np(1-p)=8\times\dfrac13\times\dfrac23=\dfrac{16}{9}$",
  truth=lambda: (lambda p_: 8*p_*(1 - p_))([s_ for s_ in solve(binom(8, pp18, 2) - binom(8, pp18, 3), pp18) if 0 < s_ < 1][0]),
  tag='توزيع ذي الحدين: معادلة احتمالين والتباين'),
# [N2] 2023s #24 / 2024 #23: the empirical rule with the curve figure and the note; use 4 (form 4): the number of items
# out of N expected OUTSIDE mu +- sigma (the daily sleep hours of 800 university students, 7 h and 0.5 h; f1q48 counted a
# band between mu + sigma and mu + 2 sigma); options = neighbouring band sums times 800: 32 % (right), 68 % (inside), 16 % (one side only), 5 %
# (outside mu +- 2 sigma)
Q('f18q49', U7[2], 'easy',
  r"تتوزّع ساعات النوم اليومية لـ $800$ طالب في إحدى الجامعات توزيعًا طبيعيًّا وسطه الحسابي $7\ \text{h}$ وانحرافه المعياري $0.5\ \text{h}$. العدد المتوقَّع للطلبة الذين تقلّ ساعات نومهم اليومية عن $6.5\ \text{h}$ أو تزيد على $7.5\ \text{h}$ هو:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O('256', 256), O('544', 544), O('128', 128), O('40', 40)],
  r"$6.5=7-0.5=\mu-\sigma$ ، و $7.5=7+0.5=\mu+\sigma$ ، والنسبة بينهما $68\%$ ، فالنسبة خارجهما $100\%-68\%=32\%$" "\n"
  r"العدد المتوقَّع: $0.32\times800=256$ طالبًا",
  truth=800*(1 - emp(-1, 1)), figure=figure('f18q49', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N8] 2024 #24: X ~ N(mu, mu^2), mu > 0, the z-score of x = 1 is 2 -> sigma = 1/3 (options 1/3, 1/2, 3, 2); use 2 (model
# for this use 2024 #24; the 2023s #25 table form is paper 20's): the standard deviation half the mean, N(mu, mu^2/4), and
# the z-score of x = 12 is 2 -> mu = 6, sigma = 3 (u7e7q11 is N(mu, mu^2) with x = 15); options = sigma, the mean (6),
# the variance (9), the variance mu^2/4 put for sigma in the z formula (mu = 4, sigma = 2, also the z itself)
Q('f18q50', U7[2], 'hard',
  r"إذا كان: $X\sim N\left(\mu,\,\dfrac{\mu^{2}}{4}\right)$ ، حيث $\mu>0$ ، وكانت قيمة $z$ المعيارية المقابلة لقيمة $x=12$ هي $2$ ، فإنّ قيمة الانحراف المعياري لهذا التوزيع هي:",
  [O('3', 3), O('6', 6), O('9', 9), O('2', 2)],
  r"$\sigma=\sqrt{\dfrac{\mu^2}{4}}=\dfrac{\mu}{2}$ ، و $z=\dfrac{12-\mu}{\frac{\mu}{2}}=2 \Rightarrow 12-\mu=\mu \Rightarrow \mu=6$" "\n"
  r"$\sigma=\dfrac{6}{2}=3$",
  truth=lambda: solve(Eq((12 - mu18)/(mu18/2), 2), mu18)[0]/2, tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
]
