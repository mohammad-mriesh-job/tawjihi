"""Full-year mock paper 8, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap8 = Symbol('a', positive=True)
bb8 = Symbol('b', positive=True)
k8, m8, c8, kq8 = symbols('k m c kq')
VT30_8 = [(0, 0), (1, 2), (2, 2), (3, 0), (4, -3), (6, -3), (7, 0)]   # item 30: 4 m above the t-axis, 9 m below
D30_8 = pw_integral(VT30_8, 0, 7)
A38_8, B38_8, C38_8 = V(3, 1, -2), V(2, 3, -1), V(4, k8, -5)         # items 38-39 (shared stem)
TRI40_8 = {'O': (0.0, 0.0), 'A': (1.2, 2.6), 'B': (4.6, 0.0), 'P': (3.75, 0.65)}   # P = A + (3/4)(B - A)
PG41_8 = {'A': (0.0, 0.0), 'B': (3.2, 0.0), 'C': (4.2, 1.8), 'D': (1.0, 1.8)}
ZS8 = (R(32, 100), R(99, 100), R(7, 5), R(3, 2), R(8, 5))            # the one table of items 49-50

B8 = [
# ---------------- unit 5
# [t1] 2026 #26: integral of cot(x/2); second use: cot(kx) with an integer k, here cot 4x (cot 2x is u5e15q1, cot 3x n9q1;
# paper 3 has tan(x/6)); options = ln|sin| vs -ln|cos| (the antiderivative of tan) x 1/4 (divided by the chain factor 4)
# vs 4 (multiplied)
Q('f8q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cot 4x', cot(4*x))),
  [A(r'\frac{1}{4}\ln\left|\sin 4x\right|+C', log(sin(4*x))/4), A(r'-\frac{1}{4}\ln\left|\cos 4x\right|+C', -log(cos(4*x))/4),
   A(r'4\ln\left|\sin 4x\right|+C', 4*log(sin(4*x))), A(r'-4\ln\left|\cos 4x\right|+C', -4*log(cos(4*x)))],
  r"$\cot4x=\dfrac{\cos4x}{\sin4x}$ ، ومشتقة المقام $(\sin4x)'=4\cos4x$ ، فالبسط ربع مشتقة المقام: $\displaystyle\int\cot4x\,dx=\frac14\ln\left|\sin4x\right|+C$",
  truth=cot(4*x), tag='تكامل الاقترانات المثلثية'),
# [g3] 2025 #4: integral from a to 2a of (x + 1)/x = ln 6 -> a; here (x + 2)/x = ln 20 (published: (x + 3)/x = ln 24,
# (x - 2)/x = ln 3): a + 2 ln 2 = ln 20 -> a = ln 5; options = 2x2: [x] from a to 2a right (a) or with the lower limit
# added (3a) x ln 20 - ln 4 right (ln 5) or taken as ln(20 - 4) = ln 16 (the log of a difference)
Q('f8q27', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{a}^{2a}«0»\,dx=\ln 20$ ، حيث $a>0$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{x+2}{x}', (x + 2)/x)),
  [O(r'\ln 5', log(5)), O(r'\ln 16', log(16)), O(r'\frac{\ln 5}{3}', log(5)/3), O(r'\frac{\ln 16}{3}', log(16)/3)],
  r"$\displaystyle\int_a^{2a}\left(1+\frac2x\right)dx=\Big[x+2\ln x\Big]_a^{2a}=(2a-a)+2(\ln2a-\ln a)=a+2\ln2$" "\n"
  r"$a+2\ln2=\ln20 \Rightarrow a=\ln20-\ln4=\ln\dfrac{20}{4}=\ln5$",
  truth=solve(Eq(expand_log(ig((x + 2)/x, (x, ap8, 2*ap8)), force=True), log(20)), ap8)[0], tag='التكامل المحدود: إيجاد ثابت'),
# [c3] 2023s #5: f'(x) = e^x + e^(-x) through (0, -1) -> f; here 4e^x - 3e^(-x) through (0, 4) (published: 2e^x + 3e^(-x)
# through (0, 2), e^x - e^(-x) through (0, 3)); options = sign of the e^(-x) term (+3e^(-x) right, -3e^(-x) when the
# division by the inner -1 is forgotten) x sign of the constant (each row with the constant its own working gives: -3, 3)
Q('f8q28', U5[1], 'easy',
  F(r"إذا كان: $f'(x)=«0»$ يُمثّل ميل المماس لمنحنى الاقتران $f$ ، وكان منحنى الاقتران يمرّ بالنقطة $(0,\,4)$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'4e^{x}-3e^{-x}', 4*exp(x) - 3*exp(-x))),
  [O(r'f(x)=4e^{x}+3e^{-x}-3', 4*exp(x) + 3*exp(-x) - 3, 'eq'), O(r'f(x)=4e^{x}+3e^{-x}+3', 4*exp(x) + 3*exp(-x) + 3, 'eq'),
   O(r'f(x)=4e^{x}-3e^{-x}+3', 4*exp(x) - 3*exp(-x) + 3, 'eq'), O(r'f(x)=4e^{x}-3e^{-x}-3', 4*exp(x) - 3*exp(-x) - 3, 'eq')],
  r"$f(x)=\displaystyle\int\left(4e^x-3e^{-x}\right)dx=4e^x+3e^{-x}+C$" "\n"
  r"$f(0)=4+3+C=4 \Rightarrow C=-3$ ، إذن $f(x)=4e^x+3e^{-x}-3$",
  truth=(lambda F_: F_ + 4 - F_.subs(x, 0))(ig(4*exp(x) - 3*exp(-x), x)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [m3] 2023s #6: displacement for v = 12t - 3t^2 on [0, 6] (the particle returns to its start: 0); here v = 10t - 3t^2 on
# [0, 5], also 0 (published sibling: 9 - t^2, -18); options as the model: the right displacement, v(T) = -25, -v(T) = 25,
# v'(T) = -20 (the acceleration)
Q('f8q29', U5[1], 'easy',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته المتجهة بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ السرعة المتجهة بالمتر لكل ثانية. فإنّ إزاحة الجُسيم بالأمتار في الفترة $[0,\,5]$ تساوي:", (r'10t-3t^{2}', 10*t - 3*t**2)),
  [O('0', 0), O('-25', -25), O('25', 25), O('-20', -20)],
  r"الإزاحة $=\displaystyle\int_0^5\left(10t-3t^2\right)dt=\Big[5t^2-t^3\Big]_0^5=125-125=0$ ، أي أن الجُسيم عاد إلى موقعه الابتدائي",
  truth=ig(10*t - 3*t**2, (t, 0, 5)), tag='الحركة: الإزاحة من السرعة'),
# [v3] 2025 #11: displacement from a v-t graph answered with its direction, the start x0 given but not needed; first use
# (paper 4 has the signed number): a graph from rest to rest on [0, 7], 4 m above the t-axis and 9 m below, so the
# displacement is to the left (published: 3 and 4 to the right); options = displacement 5 vs distance 13 x left/right
IndexQ('f8q30', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة $[0,\,7]$ ، إذا بدأ الجسم الحركة من $x=6$ عندما $t=0$ ، فإنّ إزاحة الجسم في الفترة الزمنية المعطاة هي:",
  [T(r"$5\ \text{m}$ إلى اليسار", (5, -1)), T(r"$5\ \text{m}$ إلى اليمين", (5, 1)),
   T(r"$13\ \text{m}$ إلى اليسار", (13, -1)), T(r"$13\ \text{m}$ إلى اليمين", (13, 1))],
  r"فوق محور $t$ في $[0,\,3]$: $\frac12(3+1)(2)=4$ ، وتحته في $[3,\,7]$: $\frac12(4+2)(3)=9$" "\n"
  r"الإزاحة $=4-9=-5$ ، سالبة، إذن $5\ \text{m}$ إلى اليسار",
  truth=lambda vals: only(vals, lambda v_: v_ == (abs(D30_8), sign(D30_8))),
  figure=figure('f8q30', vt5(VT30_8, 7, -3, 2), 4.0, 3.0), tag='الحركة من منحنى السرعة–الزمن'),
# [q4] 2024s #4: ((x + 1)^4 - 21)/(x^2 + 2x + 1)^2 = 1 - 21(x + 1)^(-4); here ((x + 3)^4 - 12)/(x^2 + 6x + 9)^2
# = 1 - 12(x + 3)^(-4) (published: (x - 2), 6); options = sign (the two minus signs give +4) x the power rule on
# (x + 3)^(-4) or on the quadratic as a block (its derivative ignored: 12/(x^2 + 6x + 9))
Q('f8q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{(x+3)^{4}-12}{(x^{2}+6x+9)^{2}}', ((x + 3)**4 - 12)/(x**2 + 6*x + 9)**2)),
  [A(r'x+\frac{4}{(x+3)^{3}}+C', x + 4/(x + 3)**3), A(r'x-\frac{4}{(x+3)^{3}}+C', x - 4/(x + 3)**3),
   A(r'x+\frac{12}{x^{2}+6x+9}+C', x + 12/(x**2 + 6*x + 9)), A(r'x-\frac{12}{x^{2}+6x+9}+C', x - 12/(x**2 + 6*x + 9))],
  r"$(x^2+6x+9)^2=\big((x+3)^2\big)^2=(x+3)^4$ ، إذن المقدار $=\dfrac{(x+3)^4}{(x+3)^4}-\dfrac{12}{(x+3)^4}=1-12(x+3)^{-4}$" "\n"
  r"$\displaystyle\int\left(1-12(x+3)^{-4}\right)dx=x-12\cdot\frac{(x+3)^{-3}}{-3}+C=x+\frac{4}{(x+3)^3}+C$",
  truth=((x + 3)**4 - 12)/(x**2 + 6*x + 9)**2, tag='التكامل بالتعويض بعد التبسيط'),
# [d1] 2024s #10 / 2026r #9: definite integral of x times a root of (x + c) with the leftover x written in u; the square-
# root form (published: x sqrt(x + 2) on [-2, -1]; cube roots of (x - 2)^2 and (x + 3)^2): here x sqrt(x - 3) on [3, 4],
# u = x - 3, x = u + 3; options = sign x (x = u + 3 vs u - 3)
Q('f8q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{3}^{4}«0»\,dx$ هي:", (r'x\sqrt{x-3}', x*sqrt(x - 3))),
  [O(r'\frac{12}{5}', R(12, 5)), O(r'-\frac{12}{5}', -R(12, 5)), O(r'-\frac{8}{5}', -R(8, 5)), O(r'\frac{8}{5}', R(8, 5))],
  r"$u=x-3 \Rightarrow du=dx$ ، و $x=u+3$ ، والحدود: $x=3\to u=0$ ، $x=4\to u=1$" "\n"
  r"$\displaystyle\int_0^1(u+3)\sqrt u\,du=\int_0^1\left(u^{\frac32}+3u^{\frac12}\right)du=\left[\frac25u^{\frac52}+2u^{\frac32}\right]_0^1=\frac25+2=\frac{12}{5}$",
  truth=ig(x*sqrt(x - 3), (x, 3, 4)), tag='التكامل المحدود بالتعويض'),
# [f3] 2025 #10: 1/(x^2 (x - 1)), a repeated linear factor; second use: x (x - c)^2, here a repeated (x + 1)^2 and a linear
# numerator: (5x + 3)/(x (x + 1)^2) = 3/x - 3/(x + 1) + 2/(x + 1)^2 (published: 4/(x (x - 2)^2); paper 4: (x + 2)/(x^2 (x - 2)));
# options = which log carries the minus x sign of the 2/(x + 1) term (the integral of 2/(x + 1)^2 is -2/(x + 1))
Q('f8q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{5x+3}{x(x+1)^{2}}', (5*x + 3)/(x*(x + 1)**2))),
  [A(r'3\ln\left|x\right|-3\ln\left|x+1\right|-\frac{2}{x+1}+C', 3*log(x) - 3*log(x + 1) - 2/(x + 1)),
   A(r'3\ln\left|x\right|-3\ln\left|x+1\right|+\frac{2}{x+1}+C', 3*log(x) - 3*log(x + 1) + 2/(x + 1)),
   A(r'3\ln\left|x+1\right|-3\ln\left|x\right|-\frac{2}{x+1}+C', 3*log(x + 1) - 3*log(x) - 2/(x + 1)),
   A(r'3\ln\left|x+1\right|-3\ln\left|x\right|+\frac{2}{x+1}+C', 3*log(x + 1) - 3*log(x) + 2/(x + 1))],
  r"$\dfrac{5x+3}{x(x+1)^2}=\dfrac Ax+\dfrac{B}{x+1}+\dfrac{D}{(x+1)^2} \Rightarrow 5x+3=A(x+1)^2+Bx(x+1)+Dx$" "\n"
  r"عند $x=0$: $3=A$ ، وعند $x=-1$: $-2=-D \Rightarrow D=2$ ، ومعامل $x^2$: $0=A+B \Rightarrow B=-3$" "\n"
  r"$\displaystyle\int\left(\frac3x-\frac{3}{x+1}+\frac{2}{(x+1)^2}\right)dx=3\ln|x|-3\ln|x+1|-\frac{2}{x+1}+C$",
  truth=(5*x + 3)/(x*(x + 1)**2), tag='التكامل بالكسور الجزئية: عامل مكرر'),
# [h1] 2026 #34: sec^2(sqrt x) by the substitution u = sqrt x, then parts; second use: an exponential of sqrt x (e^(sqrt x)
# is n5q12, e^(-sqrt x) u5e12q9; paper 5 has cos(sqrt(x)/2)), here e^(-2 sqrt x): dx = 2u du, then parts on 2u e^(-2u) (the
# chain factor -2 in each integration, as n8q12 has its 2); options = signs of the two terms
Q('f8q34', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'e^{-2\sqrt{x}}', exp(-2*sqrt(x)))),
  [A(r'-\sqrt{x}\,e^{-2\sqrt{x}}-\frac{1}{2}e^{-2\sqrt{x}}+C', -sqrt(x)*exp(-2*sqrt(x)) - exp(-2*sqrt(x))/2),
   A(r'\sqrt{x}\,e^{-2\sqrt{x}}-\frac{1}{2}e^{-2\sqrt{x}}+C', sqrt(x)*exp(-2*sqrt(x)) - exp(-2*sqrt(x))/2),
   A(r'-\sqrt{x}\,e^{-2\sqrt{x}}+\frac{1}{2}e^{-2\sqrt{x}}+C', -sqrt(x)*exp(-2*sqrt(x)) + exp(-2*sqrt(x))/2),
   A(r'\sqrt{x}\,e^{-2\sqrt{x}}+\frac{1}{2}e^{-2\sqrt{x}}+C', sqrt(x)*exp(-2*sqrt(x)) + exp(-2*sqrt(x))/2)],
  r"$u=\sqrt x \Rightarrow x=u^2$ ، $dx=2u\,du$: $\displaystyle\int e^{-2\sqrt x}dx=\int2u\,e^{-2u}du$" "\n"
  r"بالأجزاء: $2u$ تُشتق، و $dv=e^{-2u}du \Rightarrow v=-\frac12e^{-2u}$: $\displaystyle\int2u\,e^{-2u}du=-u\,e^{-2u}+\int e^{-2u}du=-u\,e^{-2u}-\frac12e^{-2u}+C$" "\n"
  r"الناتج: $-\sqrt x\,e^{-2\sqrt x}-\frac12e^{-2\sqrt x}+C$",
  truth=exp(-2*sqrt(x)), tag='التكامل بالتعويض ثم بالأجزاء'),
# [a6] 2026 #36: volume of sqrt(ln x) up to x = e^2, the lower limit 1 (ln x = 0) not printed, one round of parts; here
# sqrt(x ln x - 2x) up to x = e^3, the lower limit e^2 from x(ln x - 2) = 0 (published: x^2 ln x, x ln x, (x - 1)e^x,
# (x - 1)/x^2, x sin x; paper 4: x - 1/x), one round of parts (v = x^2/2) and a power term; options = 2x2 as the model:
# the lower-limit value -e^4/4 subtracted (+) or its sign lost (-) x the parts sign slip (e^6 vs 3e^6)
Q('f8q35', U5[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=e^{3}$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{x\ln x-2x}', sqrt(x*log(x) - 2*x))),
  [O(r'\frac{\pi(e^{6}+e^{4})}{4}', pi*(E**6 + E**4)/4), O(r'\frac{\pi(e^{6}-e^{4})}{4}', pi*(E**6 - E**4)/4),
   O(r'\frac{\pi(3e^{6}-e^{4})}{4}', pi*(3*E**6 - E**4)/4), O(r'\frac{\pi(3e^{6}+e^{4})}{4}', pi*(3*E**6 + E**4)/4)],
  r"بداية المنطقة: $x\ln x-2x=x(\ln x-2)=0 \Rightarrow \ln x=2 \Rightarrow x=e^2$" "\n"
  r"$V=\pi\displaystyle\int_{e^2}^{e^3}\left(x\ln x-2x\right)dx=\pi\left[\frac{x^2}{2}\ln x-\frac{x^2}{4}-x^2\right]_{e^2}^{e^3}=\pi\left(\frac{e^6}{4}+\frac{e^4}{4}\right)=\frac{\pi(e^6+e^4)}{4}$",
  truth=pi*ig(x*log(x) - 2*x, (x, E**2, E**3)),
  figure=figure('f8q35', vol_fig(sqrt(x*log(x) - 2*x), E**2, E**3, 21.6, (-1.6, 23.8), (-0.5, 5.8), r'$x=e^{3}$', (11.0, 2.9)), 3.6, 2.8),
  tag='الحجوم الدورانية من الشكل'),
# [a8] E (expected: the area between two curves from their formulas, essays 2023s Q2b (x^2 + 2 and 12 - 9/x^2) and 2025s
# Q2b), template 2026 #35: here a parabola and a line, x^2 - x and x + 3, meeting at x = -1 and x = 3 (published: two
# parabolas, 3x^2 and 4 - x^4; paper 1: 4 - x and 3/x); options = the curves in the wrong order (negative), the lower
# intersection replaced by 0 (F(-1) not subtracted: 9), the cube's sign slip in F(-1) (34/3)
Q('f8q36', U5[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ (بالوحدات المربعة) هي:", (r'x^{2}-x', x**2 - x), (r'x+3', x + 3)),
  [O(r'\frac{32}{3}', R(32, 3)), O(r'-\frac{32}{3}', -R(32, 3)), O('9', 9), O(r'\frac{34}{3}', R(34, 3))],
  r"التقاطع: $x^2-x=x+3 \Rightarrow x^2-2x-3=0 \Rightarrow (x-3)(x+1)=0$ ، أي $x=-1$ و $x=3$ ، و $g\ge f$ بينهما (عند $x=0$: $3>0$)" "\n"
  r"$\displaystyle\int_{-1}^{3}\left(3+2x-x^2\right)dx=\left[3x+x^2-\frac{x^3}{3}\right]_{-1}^{3}=9-\left(-\frac53\right)=\frac{32}{3}$",
  truth=(lambda r_: Abs(ig((x + 3) - (x**2 - x), (x, r_[0], r_[1]))))(sorted(solve(Eq(x**2 - x, x + 3), x))), tag='المساحة بين منحنيين'),
# [e5] 2024 #13: dy/dx = e^(x + y) through (0, 0) -> e^(-y) = 2 - e^x; here e^(x - 3y) (published: e^(x + 2y), e^(2x + y),
# e^(2x - y)): e^(3y) dy = e^x dx, (1/3)e^(3y) = e^x - 2/3; options = the integral of e^(3y) with the 3 divided (e^(3y)/3)
# or multiplied (3e^(3y)) x sign of the constant; 3e^(3y) = e^x + 2 passes through (0, 0) but fails the equation
IndexQ('f8q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ ، الذي يُحقّق النقطة $(0,\,0)$ ، هو:", (r'e^{x-3y}', exp(x - 3*y))),
  [O(r'e^{3y}=3e^{x}-2', exp(3*y) - 3*exp(x) + 2, 'rel'), O(r'e^{3y}=3e^{x}+2', exp(3*y) - 3*exp(x) - 2, 'rel'),
   O(r'3e^{3y}=e^{x}+2', 3*exp(3*y) - exp(x) - 2, 'rel'), O(r'3e^{3y}=e^{x}-2', 3*exp(3*y) - exp(x) + 2, 'rel')],
  r"$\dfrac{dy}{dx}=e^xe^{-3y} \Rightarrow e^{3y}dy=e^xdx \Rightarrow \dfrac13e^{3y}=e^x+C$" "\n"
  r"عند $(0,0)$: $\dfrac13=1+C \Rightarrow C=-\dfrac23$ ، ونضرب في $3$: $e^{3y}=3e^x-2$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, exp(x - 3*y), 0, 0)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [VP] 2026 #39-40 (two items under one shared stem), form 2: A, B, C(., k, .) given; item 1: E with AE = 3AB -> the
# position vector of E (the model's AB = BD with a factor 3); options = the grid of 2026 #39: 3B - 2A, 4A - 3B (AE written
# as A - E), 3(B - A) (the vector AE itself, A not added), -(3B - 2A)
Q('f8q38', U6[1], 'easy',
  r"إذا كانت $E$ نقطة في الفضاء بحيث $\overrightarrow{AE}=3\overrightarrow{AB}$ ، فإنّ متجه الموقع للنقطة $E$ هو:",
  [vec_opt(0, 7, 1), vec_opt(6, -5, -5), vec_opt(-3, 6, 3), vec_opt(0, -7, -1)],
  r"$\overrightarrow{AB}=B-A=\langle 2-3,\ 3-1,\ -1+2\rangle=\langle -1,\,2,\,1\rangle$ ، و $\overrightarrow{AE}=3\overrightarrow{AB}=\langle -3,\,6,\,3\rangle$" "\n"
  r"$E=A+\overrightarrow{AE}=\langle 3-3,\ 1+6,\ -2+3\rangle=\langle 0,\,7,\,1\rangle$",
  truth=T3(A38_8 + 3*(B38_8 - A38_8)), tag='المتجهات: نقطة ومتجه موقع (نص مشترك)',
  lead=shared(r"إذا كانت: $A(3,\,1,\,-2),\ B(2,\,3,\,-1),\ C(4,\,k,\,-5)$ ثلاث نقاط في الفضاء", 38, 39)),
# [VP] form 2, item 2: |BC| = 6 with k > 0 -> k; options = positive values (as n6q19): the right root, the (k + 3) sign
# slip, the root before adding 3 (k - 3 = 4 read as k), no square root taken (k - 3 = 16)
Q('f8q39', U6[1], 'medium',
  r"إذا كان: $|\overrightarrow{BC}|=6$ ، فإنّ قيمة الثابت $k$ ، حيث $k>0$ ، هي:",
  [O('7', 7), O('1', 1), O('4', 4), O('19', 19)],
  r"$\overrightarrow{BC}=\langle 4-2,\ k-3,\ -5+1\rangle=\langle 2,\,k-3,\,-4\rangle$ ، و $4+(k-3)^2+16=36$" "\n"
  r"$(k-3)^2=16 \Rightarrow k-3=\pm4$ ، أي $k=7$ أو $k=-1$ ، وبما أنّ $k>0$ فإنّ $k=7$",
  truth=lambda: [s_ for s_ in solve(Eq((C38_8 - B38_8).dot(C38_8 - B38_8), 36), k8) if s_ > 0][0],
  tag='المتجهات: المقدار وإيجاد ثابت (نص مشترك)'),
# [v3c] 2024s #16: triangle OAB, P on AB in a given ratio, PO = k(...) (figure); here OA = 12a, OB = 4b and AP:PB = 3:1
# (published u6e6q6: 3a, 6b, 1:2, k = -2; n2q18: 4a, 2b): OP = (1/4)OA + (3/4)OB = 3(a + b), PO = -3(a + b); options = k,
# -k (OP taken for PO), 1/k, -1/k
Q('f8q40', U6[1], 'medium',
  r"في الشكل الآتي $OAB$ مثلث، فيه: $\overrightarrow{OA}=12\vec{\mathbf{a}}$ ، $\overrightarrow{OB}=4\vec{\mathbf{b}}$ ، والنقطة $P$ تقع على $\overline{AB}$ بحيث $AP:PB=3:1$. إذا كان: $\overrightarrow{PO}=k(\vec{\mathbf{a}}+\vec{\mathbf{b}})$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('-3', -3), O('3', 3), O(r'-\frac{1}{3}', -R(1, 3)), O(r'\frac{1}{3}', R(1, 3))],
  r"$\overrightarrow{AB}=\overrightarrow{AO}+\overrightarrow{OB}=-12\vec{\mathbf{a}}+4\vec{\mathbf{b}}$ ، و $\overrightarrow{AP}=\dfrac34\overrightarrow{AB}=-9\vec{\mathbf{a}}+3\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{OP}=\overrightarrow{OA}+\overrightarrow{AP}=12\vec{\mathbf{a}}-9\vec{\mathbf{a}}+3\vec{\mathbf{b}}=3(\vec{\mathbf{a}}+\vec{\mathbf{b}})$ ، إذن $\overrightarrow{PO}=-3(\vec{\mathbf{a}}+\vec{\mathbf{b}})$ و $k=-3$",
  truth=lambda: (lambda P_: solve(list(-P_ - kq8*Matrix([1, 1])), kq8, dict=True)[0][kq8])(Matrix([12, 0]) + R(3, 4)*(Matrix([0, 4]) - Matrix([12, 0]))),
  figure=figure('f8q40', poly_fig(TRI40_8, [('A', 'B')], [('O', 'A', r'$12\vec{\mathbf{a}}$', (-1.0, 0.0)), ('O', 'B', r'$4\vec{\mathbf{b}}$', (-0.2, -0.5))],
                                  {'O': (-0.32, -0.2), 'A': (-0.1, 0.14), 'B': (0.1, -0.12), 'P': (0.1, 0.08)}, dashed=[('P', 'O')]), 3.6, 2.6),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v7b] 2025 #17: square ABCD from three vertices (figure, no coordinates) -> D = A + C - B; here a parallelogram ABCD
# (published n8q19: a square); options = A + C - B, 2A - B (AD taken as BA), A + B - C (AD taken as CB), the vertex B
Q('f8q41', U6[1], 'medium',
  r"إذا كان الشكل الآتي يُمثّل متوازي الأضلاع $ABCD$ الذي فيه: $A(3,\,-1,\,4)$ ، $B(5,\,2,\,1)$ ، $C(4,\,6,\,-1)$ ، فإنّ متجه الموقع للنقطة $D$ هو:",
  [vec_opt(2, 3, 2), vec_opt(1, -4, 7), vec_opt(4, -5, 6), vec_opt(5, 2, 1)],
  r"في متوازي الأضلاع $ABCD$: $\overrightarrow{AD}=\overrightarrow{BC}=C-B=\langle -1,\,4,\,-2\rangle$" "\n"
  r"$D=A+\overrightarrow{AD}=\langle 3-1,\ -1+4,\ 4-2\rangle=\langle 2,\,3,\,2\rangle$",
  truth=T3(V(3, -1, 4) + V(4, 6, -1) - V(5, 2, 1)),
  figure=figure('f8q41', poly_fig(PG41_8, [('A', 'B'), ('B', 'C'), ('C', 'D'), ('D', 'A')], [],
                                  {'A': (-0.3, -0.25), 'B': (0.08, -0.25), 'C': (0.1, 0.02), 'D': (-0.3, 0.02)}), 3.4, 2.0),
  tag='متوازي الأضلاع في الفضاء'),
# [v15] E (expected: showing that three points are collinear, essays 2023-2025), template 2026 #42 (AB and AC given, the
# unknown in AB): here the three points are given and the unknown is a coordinate of C, so the student forms AB = <2, 3, -1>
# and AC = <6, m + 2, -3> (the x components fix the ratio 3); options as 2026 #42: the right value, the constant with the
# wrong sign (m - 2 = 9), the ratio forgotten (AC = AB: m + 2 = 3), the middle component matched with the first (m + 2 = 6)
Q('f8q42', U6[1], 'medium',
  r"إذا كانت: $A(0,\,-2,\,5)$ ، $B(2,\,1,\,4)$ ، $C(6,\,m,\,2)$ ثلاث نقاط في الفضاء، فإنّ قيمة $m$ التي تجعل النقاط $A,\ B,\ C$ تقع على استقامة واحدة هي:",
  [O('7', 7), O('11', 11), O('1', 1), O('4', 4)],
  r"$\overrightarrow{AB}=\langle 2,\,3,\,-1\rangle$ ، $\overrightarrow{AC}=\langle 6,\,m+2,\,-3\rangle$ ، والمطلوب $\overrightarrow{AC}=k\overrightarrow{AB}$" "\n"
  r"من المركبة الأولى: $6=2k \Rightarrow k=3$ (والثالثة: $-3=3(-1)$ ✔) ، ومن الثانية: $m+2=3(3)=9 \Rightarrow m=7$",
  truth=lambda: solve(list((V(6, m8, 2) - V(0, -2, 5)).cross(V(2, 1, 4) - V(0, -2, 5))), m8)[m8], tag='النقاط على استقامة واحدة'),
# [L3] 2024 #19 / 2025s #17: the point where a line meets a coordinate plane; use 1: the xy plane (z = 4 - 2t = 0, t = 2;
# published xy: <3, -2, 4> + t<1, 2, -2>, <-3, 6, -4> + t<3, -2, 2>; paper 1: xz); options = the right point, the sign of
# t slipped (t = -2, z written 0), the points on the xz plane (t = 5) and on the yz plane (t = 1)
Q('f8q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle -1,\,5,\,4\rangle+t\langle 1,\,-1,\,-2\rangle$ معادلة متجهة للمستقيم $l$ ، فإنّ إحداثيات نقطة تقاطع المستقيم $l$ مع المستوى $xy$ هي:",
  [pt_opt(1, 3, 0), pt_opt(-3, 7, 0), pt_opt(4, 0, -6), pt_opt(0, 4, 2)],
  r"على المستوى $xy$ يكون $z=0$: $4-2t=0 \Rightarrow t=2$" "\n" r"النقطة: $(-1+2,\ 5-2,\ 0)=(1,\,3,\,0)$",
  truth=lambda: (lambda p_: T3(p_.subs(t, solve(p_[2], t)[0])))(V(-1, 5, 4) + t*V(1, -1, -2)), tag='تقاطع مستقيم مع مستوى إحداثي'),
# [D1a] 2023 #19: perpendicular vectors, linear in the unknown; first use (<> notation; paper 7 has i, j, k), the unknown in
# the third component (published: in the first); options = right, the constant moved without its sign changed (6c = 6),
# a sign slip in one product ((-2)(3) taken as +6: c = -3), third components equated (3c = 2)
Q('f8q44', U6[3], 'easy',
  r"إذا كان المتجهان: $\vec{\mathbf{u}}=\langle 4,\,-2,\,3c\rangle$ ، $\vec{\mathbf{v}}=\langle 3,\,3,\,2\rangle$ متعامدين، فإنّ قيمة الثابت $c$ هي:",
  [O('-1', -1), O('1', 1), O('-3', -3), O(r'\frac{2}{3}', R(2, 3))],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=0$: $(4)(3)+(-2)(3)+(3c)(2)=12-6+6c=0 \Rightarrow 6c=-6 \Rightarrow c=-1$",
  truth=solve(V(4, -2, 3*c8).dot(V(3, 3, 2)), c8)[0], tag='التعامد وإيجاد ثوابت'),
# [D6] 2024s #20: |b| from the angle, the dot product and |a| (published: 30 degrees twice); here 45 degrees, |a| = 2,
# a . b = 6 -> |b| = 3 sqrt 2; options = right, cos ignored (3), multiplied by cos instead of divided (3 sqrt 2 / 2),
# |a| ignored (6 sqrt 2)
Q('f8q45', U6[3], 'medium',
  r"إذا كان قياس الزاوية بين المتجهين $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو $45^\circ$ ، وكان: $|\vec{\mathbf{a}}|=2$ ، $\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=6$ ، فإنّ مقدار المتجه $\vec{\mathbf{b}}$ هو:",
  [O(r'3\sqrt{2}', 3*sqrt(2)), O('3', 3), O(r'\frac{3\sqrt{2}}{2}', 3*sqrt(2)/2), O(r'6\sqrt{2}', 6*sqrt(2))],
  r"$\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=|\vec{\mathbf{a}}||\vec{\mathbf{b}}|\cos45^\circ \Rightarrow 6=2|\vec{\mathbf{b}}|\cdot\dfrac{\sqrt2}{2}=\sqrt2\,|\vec{\mathbf{b}}|$" "\n"
  r"$|\vec{\mathbf{b}}|=\dfrac{6}{\sqrt2}=\dfrac{6\sqrt2}{2}=3\sqrt2$",
  truth=solve(Eq(2*bb8*cos(pi/4), 6), bb8)[0], tag='الضرب القياسي: إيجاد مقدار متجه'),
# ---------------- unit 7
# [G3] 2023s #23: E(X) of a geometric variable; here in a short context (a driver passes parking spaces until the first
# empty one, p = 1/4 read from the context; published u7e7q6: Geo(0.125) given); options = 1/p, p, q/p, 1/q
Q('f8q46', U7[1], 'easy',
  r"يبحث سائق عن موقف فارغ لسيّارته، فيمرّ بالمواقف واحدًا تلو الآخر حتى يجد أوّل موقف فارغ. إذا كان احتمال أن يكون الموقف الواحد فارغًا $\frac{1}{4}$ ، ودلّ المتغيّر العشوائي $X$ على عدد المواقف التي يمرّ بها حتى يجد أوّل موقف فارغ، فإنّ توقّع المتغيّر العشوائي $X$ هو:",
  [O('4', 4), O(r'\frac{1}{4}', R(1, 4)), O('3', 3), O(r'\frac{4}{3}', R(4, 3))],
  r"$X\sim Geo\left(\frac14\right)$ ، و $E(X)=\dfrac1p=\dfrac{1}{\frac14}=4$",
  truth=1/R(1, 4), tag='التوزيع الهندسي: التوقع والاحتمال'),
# [B2] 2023s #22 / 2024 #21: P(X = k) of a binomial variable in a short context; first use (fractions): guessing the answers
# of 3 multiple-choice questions with 5 options each, exactly 2 right -> 3(1/5)^2(4/5) = 12/125 (paper 3: seeds, decimals);
# options = 2x2 grid: the coefficient C(3, 2) kept or forgotten x the exponents right or swapped (= p and q swapped)
Q('f8q47', U7[1], 'easy',
  r"يُجيب طالب بالتخمين العشوائي عن $3$ أسئلة من نوع الاختيار من متعدّد، لكلّ سؤال منها $5$ بدائل، واحد منها فقط صحيح. احتمال أن يُجيب الطالب عن سؤالين منها بالضبط إجابة صحيحة هو:",
  [O(r'\frac{12}{125}', R(12, 125)), O(r'\frac{4}{125}', R(4, 125)), O(r'\frac{48}{125}', R(48, 125)), O(r'\frac{16}{125}', R(16, 125))],
  r"$X\sim B\left(3,\,\frac15\right)$: $P(X=2)=\binom32\left(\frac15\right)^2\left(\frac45\right)^1=3\times\frac{1}{25}\times\frac45=\frac{12}{125}$",
  truth=binom(3, R(1, 5), 2), tag='توزيع ذي الحدين: حساب احتمال'),
# [N4] 2024s #24 / 2026r #23: a shaded area under the standard normal curve, the needed P(Z < z) values given in the stem;
# second use: the two tails shaded (Z < -1.15 and Z > 0.64; paper 2: between -0.85 and 1.46); options = the 2x2 grid of
# u7e4q10: the negative bound handled by symmetry or taken as positive x the two tails or the middle (the complement)
Q('f8q48', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P(Z<0.64)=0.7389$ ، و $P(Z<1.15)=0.8749$ ، فإنّ مساحة المنطقة المُظلَّلة أسفل منحنى التوزيع الطبيعي المعياري المُبيَّنة في الشكل الآتي هي:",
  [D('0.3862'), D('0.6138'), D('0.8640'), D('0.1360')],
  r"المنطقة المُظلَّلة طرفان: $P(Z<-1.15)+P(Z>0.64)=\big(1-0.8749\big)+\big(1-0.7389\big)=0.1251+0.2611=0.3862$",
  truth=(1 - Ph(R(115, 100))) + (1 - Ph(R(64, 100))),
  figure=figure('f8q48', bell([(-3.6, -1.15), (0.64, 3.6)], [-1.15, 0.64]), 4.0, 2.4), tag='التوزيع الطبيعي: مساحة من الشكل'),
# [N1] 2026 #48 family, use 5: P(X > a) with a below the mean, with the table shared by items 49-50: X ~ N(60, 25),
# P(X > 52) = P(Z > -1.6) = 0.9452; options = complement or not x z right (-1.6) or the variance used as sigma (-8/25 = -0.32)
Q('f8q49', U7[2], 'medium',
  r"إذا كان: $X\sim N(60,\,25)$ ، فإنّ $P(X>52)$ هو:",
  [D('0.9452'), D('0.0548'), D('0.6255'), D('0.3745')],
  r"$\sigma=\sqrt{25}=5$ ، $z=\dfrac{52-60}{5}=-1.6$" "\n" r"$P(X>52)=P(Z>-1.6)=P(Z<1.6)=0.9452$",
  truth=lambda: 1 - Ph(R(52 - 60, 5)), lead=ztable_note([49, 50], *ZS8), group=2, tag='التوزيع الطبيعي: حساب احتمال'),
# [N6] 2026 #49: P(-k/c < Z < k/c) given -> k; use 3, the model's Z form with c = 7 (published c = 12, 5, 8, 20, 10, 6;
# paper 6: 15; paper 2: the X form) and P = 0.8384 (z = 1.4; 0.8664 is u7e1q9's); options = c z (right), c times the
# neighbouring entry 1.5, the probability looked up directly (closest entry 0.8389: z = 0.99), c/z (the equation inverted)
Q('f8q50', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P\left(-\dfrac{k}{7}<Z<\dfrac{k}{7}\right)=0.8384$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [D('9.8'), D('10.5'), D('6.93'), O('5', 5)],
  r"$2P\left(Z<\dfrac{k}{7}\right)-1=0.8384 \Rightarrow P\left(Z<\dfrac{k}{7}\right)=0.9192$ ، ومن الجدول $\dfrac{k}{7}=1.4$ ، إذن $k=9.8$",
  truth=lambda: 7*zclosest((1 + R(8384, 10000))/2, ZS8), tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
]
