"""Full-year mock paper 15, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

P30_15 = [(0, -2), (3, 4), (5, 0), (6, -2), (7, 0)]       # item 30: below the axis on [0, 1] and [5, 7], above it on [1, 5]
lo35_15 = [s_ for s_ in solve(exp(x) - exp(2 - x), x) if s_.is_real][0]   # item 35: the x-intercept (x = 1), not printed
pg40_15 = plane_pts((0.0, 0.0), (0.15, 0.4), (0.45, 0.0),
                    {'E': 0, 'F': 6*vb, 'G': 4*va + 6*vb, 'H': 4*va, 'Y': 2*va + 3*vb, 'Z': 4*va - 2*vb})
DEG15 = {'circ': 1}

B15 = [
# ---------------- unit 5
# [t1] 2026 #26: integral of cot(x/2); second use (paper 13 has cot(2x/3)): an inner with pi, tan(pi x / 2) (published
# inners: x/2 ... x/6, 2x, 3x, 4x, -x, -2x, 2x/3; pi x appears only in derivative items, never under an integral);
# options = the model's grid: -ln|cos| (tan) vs ln|sin| (the cot antiderivative) x 2/pi (divided by the inner's
# coefficient pi/2) vs pi/2 (multiplied by it)
Q('f15q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\tan\frac{\pi x}{2}', tan(pi*x/2))),
  [A(r'-\frac{2}{\pi}\ln\left|\cos\frac{\pi x}{2}\right|+C', -2/pi*log(cos(pi*x/2))),
   A(r'\frac{2}{\pi}\ln\left|\sin\frac{\pi x}{2}\right|+C', 2/pi*log(sin(pi*x/2))),
   A(r'-\frac{\pi}{2}\ln\left|\cos\frac{\pi x}{2}\right|+C', -pi/2*log(cos(pi*x/2))),
   A(r'\frac{\pi}{2}\ln\left|\sin\frac{\pi x}{2}\right|+C', pi/2*log(sin(pi*x/2)))],
  r"$\displaystyle\int\tan u\,du=-\ln|\cos u|+C$ ، والزاوية $\dfrac{\pi x}{2}$ معامل $x$ فيها $\dfrac{\pi}{2}$ ، فنقسم عليه (نضرب في $\dfrac{2}{\pi}$)" "\n"
  r"الناتج: $-\dfrac{2}{\pi}\ln\left|\cos\dfrac{\pi x}{2}\right|+C$",
  truth=tan(pi*x/2), tag='تكامل الاقترانات المثلثية'),
# [i1] 2026 #28: integral of sin^2 x on [0, pi] = a pi (power reduction); here sin^2(x/4) on [0, 2pi] (sin(x/2) vanishes at
# both limits; published: sin^2 x, sin^2 2x, sin^2 3x, sin^2(x/3), cos^2 x, cos^2 2x, cos^2(x/2), and cos^2 3x indefinite);
# options = +-k pairs as the model: the right a (1), the limits subtracted the other way (-1), the 1/2 of the identity
# dropped (2, -2) (+-2, +-4 is n8q3's set)
Q('f15q27', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{2\pi}«0»\,dx=a\pi$ ، فإنّ قيمة الثابت $a$ هي:", (r'\sin^{2}\frac{x}{4}', sin(x/4)**2)),
  [O('1', 1), O('-1', -1), O('2', 2), O('-2', -2)],
  r"$\sin^2\dfrac x4=\dfrac{1-\cos\frac x2}{2}$ ، و $\displaystyle\int_0^{2\pi}\frac{1-\cos\frac x2}{2}\,dx=\left[\frac x2-\sin\frac x2\right]_0^{2\pi}=(\pi-0)-(0-0)=\pi$" "\n"
  r"إذن $a\pi=\pi$ ، و $a=1$",
  truth=ig(sin(x/4)**2, (x, 0, 2*pi))/pi, tag='تكامل باستعمال تقليص القوة'),
# [c4] 2024 #5: f'(x) = (p e^x + q)^2 and f(0) -> f, all four options pass the point; here (3e^x - 2)^2 with f(0) = 1/2
# (a minus sign and a leading coefficient 3; published: (2e^x + 3)^2, (e^x + 3)^2, (2e^x - 1)^2, (e^x - 3)^2); options =
# the 1/2 of e^(2x) not applied (9e^(2x)), (3e^x)^2 taken as 3e^(2x) (the 3 not squared), the middle term -12e^x dropped
Q('f15q28', U5[1], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، وكان: $f(0)=\dfrac{1}{2}$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'(3e^{x}-2)^{2}', (3*exp(x) - 2)**2)),
  [O(r'f(x)=\frac{9}{2}e^{2x}-12e^{x}+4x+8', R(9, 2)*exp(2*x) - 12*exp(x) + 4*x + 8, 'eq'),
   O(r'f(x)=9e^{2x}-12e^{x}+4x+\frac{7}{2}', 9*exp(2*x) - 12*exp(x) + 4*x + R(7, 2), 'eq'),
   O(r'f(x)=\frac{3}{2}e^{2x}-12e^{x}+4x+11', R(3, 2)*exp(2*x) - 12*exp(x) + 4*x + 11, 'eq'),
   O(r'f(x)=\frac{9}{2}e^{2x}+4x-4', R(9, 2)*exp(2*x) + 4*x - 4, 'eq')],
  r"$f'(x)=9e^{2x}-12e^{x}+4$ ، إذن $f(x)=\dfrac92e^{2x}-12e^{x}+4x+C$" "\n" r"$f(0)=\dfrac92-12+C=\dfrac12 \Rightarrow C=8$",
  truth=(lambda F_: F_ - F_.subs(x, 0) + R(1, 2))(ig((3*exp(x) - 2)**2, x)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [m4] 2024s #7: v = sin(t/2) from the origin -> the position after 2pi s (4 m; options 1/2, 2, 4, 6); here 2 sin(2t/3)
# after 3pi/2 s, an inner with a non-unit coefficient 2/3 (published: sin(t/2), 3 sin(t/2), 4 sin(t/2), 2 sin(t/4),
# 3 sin(t/3), 4 sin 2t, 6 sin 2t, 6 sin 3t); options = the model's grid: the constant C = 3 from s(0) = 0 kept or
# forgotten x the chain factor divided (3/2) or multiplied (2/3)
Q('f15q29', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ سرعته بالمتر لكلّ ثانية. إذا بدأ الجُسيم حركته من نقطة الأصل، فإنّ موقعه بعد $\frac{3\pi}{2}$ ثانية من بدء الحركة هو:",
    (r'2\sin\frac{2t}{3}', 2*sin(2*t/3))),
  [O('6', 6, units='m'), O('3', 3, units='m'), O(r'\frac{8}{3}', R(8, 3), units='m'), O(r'\frac{4}{3}', R(4, 3), units='m')],
  r"$s(t)=\displaystyle\int2\sin\frac{2t}{3}\,dt=-3\cos\frac{2t}{3}+C$ ، و $s(0)=-3+C=0 \Rightarrow C=3$" "\n"
  r"$s\left(\dfrac{3\pi}{2}\right)=-3\cos\pi+3=3+3=6\ \text{m}$",
  truth=ig(2*sin(2*t/3), (t, 0, 3*pi/2)), tag='الحركة: الموقع بمعلومية الموقع الابتدائي'),
# [v1] 2024 #12: v-t graph from -4 m/s rising straight through the axis, a constant stretch, back to rest, start x = 2 ->
# the final position (4 m; options 12, 18, 2, 4); here a new shape: one straight rise from -2 m/s through the axis at
# t = 1 to a peak of 4 m/s at t = 3, a fall to rest at t = 5, then a backward triangle on [5, 7] (areas -1, +8, -2),
# start x = 3; options = displacement or distance x start added or not (8, 5, 14, 11)
Q('f15q30', U5[1], 'medium',
  r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى السرعة – الزمن لجُسيم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,7]$ ، إذا بدأ الجُسيم الحركة من $x=3$ عندما $t=0$ ، فإنّ الموقع النهائي للجُسيم هو:",
  [O('8', 8, units='m'), O('5', 5, units='m'), O('14', 14, units='m'), O('11', 11, units='m')],
  r"المساحات: تحت المحور على $[0,1]$: $\frac12\times1\times2=1$ ، وفوقه على $[1,5]$: $\frac12\times4\times4=8$ ، وتحته على $[5,7]$: $\frac12\times2\times2=2$" "\n"
  r"الإزاحة: $8-1-2=5\ \text{m}$ ، والموقع النهائي: $3+5=8\ \text{m}$",
  truth=3 + pw_integral(P30_15, 0, 7), figure=figure('f15q30', vt5(P30_15, 7, -2, 4), 4.0, 3.0), tag='الحركة من منحنى السرعة–الزمن'),
# [l5] 2025s #6: definite f'/f, cos 2x/(sin x cos x + 1) on [0, pi/4] -> ln(3/2); here a tangent inner: sec^2 x/(3 + tan x)
# on [0, pi/4] -> ln(4/3) (published: cos 2x/(sin x cos x + c), sin 2x/(4 + sin^2 x), e^(2x)/(e^(2x) + 1)); options = logs
# of simple numbers: the right ln 4 - ln 3, the lower-limit value dropped (ln 4), the limits reversed (ln 3/4), the lower
# value added instead of subtracted (ln 12)
Q('f15q31', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{4}}«0»\,dx$ هي:", (r'\frac{\sec^{2}x}{3+\tan x}', sec(x)**2/(3 + tan(x)))),
  [O(r'\ln\frac{4}{3}', log(R(4, 3))), O(r'\ln 4', log(4)), O(r'\ln\frac{3}{4}', log(R(3, 4))), O(r'\ln 12', log(12))],
  r"البسط مشتقة المقام: $(3+\tan x)'=\sec^2x$ ، إذن $\displaystyle\int\frac{\sec^2x}{3+\tan x}\,dx=\ln|3+\tan x|+C$" "\n"
  r"$\big[\ln(3+\tan x)\big]_0^{\frac\pi4}=\ln4-\ln3=\ln\dfrac43$",
  truth=ig(sec(x)**2/(3 + tan(x)), (x, 0, pi/4)), tag='التكامل بالتعويض: لوغاريتمات'),
# [d2] 2024 #8: the integral from 0 to 1 of 20x(1 - x)^3 by u = 1 - x; here 28x(1 - x)^6, the sixth power (published:
# 20x(1 - x)^3, 12x(1 - x)^3, 10x(1 - x)^4, 12x(1 - x)^5, 5x(2 - x)^3); options = the model's grid: sign (dx = -du with
# the limits not handled) x x = 1 - u or 1 + u
Q('f15q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'28x(1-x)^{6}', 28*x*(1 - x)**6)),
  [O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{15}{2}', R(15, 2)), O(r'-\frac{15}{2}', -R(15, 2))],
  r"$u=1-x \Rightarrow x=1-u$ ، $dx=-du$ ، والحدود: $x=0\to u=1$ ، $x=1\to u=0$" "\n"
  r"$\displaystyle\int_1^0 28(1-u)u^6(-du)=28\int_0^1\left(u^6-u^7\right)du=28\left(\frac17-\frac18\right)=\frac{28}{56}=\frac12$",
  truth=ig(28*x*(1 - x)**6, (x, 0, 1)), tag='التكامل المحدود بالتعويض'),
# [f4] 2026r #3: an improper fraction, a cubic over a linear factor whose first terms factor through it (one-step division:
# quotient x^2 - cx and a constant remainder); here (x^3 - 2x^2 - 3x + 4)/(x + 1) = x^2 - 3x + 4/(x + 1), with
# x^3 - 2x^2 - 3x = x(x - 3)(x + 1) (published: (x^3 - 4x + 1)/(x + 2), (2x^3 - 6x^2 - 7)/(x - 3), (x^3 + 3x^2 - 2)/(x + 3));
# options = the grid of f2q33: the power rule divided or not (x^3 - 3x^2: each quotient term multiplied by x) x the sign
# of the remainder's ln term
Q('f15q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x^{3}-2x^{2}-3x+4}{x+1}', (x**3 - 2*x**2 - 3*x + 4)/(x + 1))),
  [A(r'\frac{1}{3}x^{3}-\frac{3}{2}x^{2}+4\ln|x+1|+C', x**3/3 - R(3, 2)*x**2 + 4*log(x + 1)),
   A(r'\frac{1}{3}x^{3}-\frac{3}{2}x^{2}-4\ln|x+1|+C', x**3/3 - R(3, 2)*x**2 - 4*log(x + 1)),
   A(r'x^{3}-3x^{2}+4\ln|x+1|+C', x**3 - 3*x**2 + 4*log(x + 1)),
   A(r'x^{3}-3x^{2}-4\ln|x+1|+C', x**3 - 3*x**2 - 4*log(x + 1))],
  r"$x^3-2x^2-3x=x(x^2-2x-3)=x(x-3)(x+1)$ ، إذن $\dfrac{x^3-2x^2-3x+4}{x+1}=x(x-3)+\dfrac{4}{x+1}=x^2-3x+\dfrac{4}{x+1}$" "\n"
  r"$\displaystyle\int\left(x^2-3x+\frac{4}{x+1}\right)dx=\frac13x^3-\frac32x^2+4\ln|x+1|+C$",
  truth=(x**3 - 2*x**2 - 3*x + 4)/(x + 1), tag='التكامل بالكسور الجزئية: كسر غير فعلي'),
# [h9] E (expected; 2025s essay Q2a-2: x sec^2 x tan x by parts with v found by a substitution), template 2023s #10
# (x csc^2 x by parts): here x^3 e^(x^2) = x^2 . x e^(x^2): u = x^2, dv = x e^(x^2) dx, v = 1/2 e^(x^2) by the substitution
# w = x^2, and the second integral is the same substitution (published: x sec^2 x tan x, x csc^2 x cot x, and x^3 sin(x^2)
# in n2q13); options = the sign of the second term x the 1/2 of the second integral kept or lost
Q('f15q34', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x^{3}e^{x^{2}}', x**3*exp(x**2))),
  [A(r'\frac{x^{2}}{2}e^{x^{2}}-\frac{1}{2}e^{x^{2}}+C', x**2/2*exp(x**2) - exp(x**2)/2),
   A(r'\frac{x^{2}}{2}e^{x^{2}}+\frac{1}{2}e^{x^{2}}+C', x**2/2*exp(x**2) + exp(x**2)/2),
   A(r'\frac{x^{2}}{2}e^{x^{2}}-e^{x^{2}}+C', x**2/2*exp(x**2) - exp(x**2)),
   A(r'\frac{x^{2}}{2}e^{x^{2}}+e^{x^{2}}+C', x**2/2*exp(x**2) + exp(x**2))],
  r"بالأجزاء: $u=x^2$ ، $dv=xe^{x^2}dx \Rightarrow v=\dfrac12e^{x^2}$ (بالتعويض $w=x^2$)" "\n"
  r"$\displaystyle\int x^3e^{x^2}dx=\frac{x^2}{2}e^{x^2}-\int\frac12e^{x^2}\cdot2x\,dx=\frac{x^2}{2}e^{x^2}-\frac12e^{x^2}+C$",
  truth=x**3*exp(x**2), tag='التكامل بالتعويض ثم بالأجزاء'),
# [a6] 2026 #36: volume of sqrt(ln x) up to x = e^2, the lower limit 1 (ln x = 0) not printed; first use (paper 11 has the
# direct sqrt(ln x / x), paper 14 sqrt((x + 1) ln x)): a direct integral with a new function, f^2 = e^x - e^(2 - x), the
# lower limit 1 from e^x = e^(2 - x) (x = 2 - x), the line x = 2; options = the antiderivative e^x + e^(2 - x) with the
# lower-limit value 2e subtracted (right), added ((e + 1)^2) or forgotten (e^2 + 1), and the chain sign of e^(2 - x) lost
# (e^x - e^(2 - x), whose lower value is 0: e^2 - 1)
Q('f15q35', U5[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=2$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{e^{x}-e^{2-x}}', sqrt(exp(x) - exp(2 - x)))),
  [O(r'\pi(e-1)^{2}', pi*(E - 1)**2), O(r'\pi(e+1)^{2}', pi*(E + 1)**2), O(r'\pi(e^{2}+1)', pi*(E**2 + 1)), O(r'\pi(e^{2}-1)', pi*(E**2 - 1))],
  r"حدّ التكامل السفلي: $e^x-e^{2-x}=0 \Rightarrow e^x=e^{2-x} \Rightarrow x=2-x \Rightarrow x=1$" "\n"
  r"$V=\pi\displaystyle\int_1^2\left(e^x-e^{2-x}\right)dx=\pi\left[e^x+e^{2-x}\right]_1^2=\pi\big((e^2+1)-2e\big)=\pi(e-1)^2$",
  truth=pi*ig(exp(x) - exp(2 - x), (x, lo35_15, 2)),
  figure=figure('f15q35', vol_fig(sqrt(exp(x) - exp(2 - x)), 1, 2, 2.32, (-0.4, 2.75), (-0.35, 3.7), r'$x=2$', (1.05, 1.9)), 3.6, 2.8),
  tag='الحجوم الدورانية من الشكل'),
# [a8] E (expected: the area between two curves from their formulas, essays 2023s Q2b and 2025s Q2b), template 2026 #35:
# use 1, a cubic and a parabola meeting at a double root: x^3 and 2x^2, x^2(x - 2) = 0 -> x = 0, 2 (published: a line and
# 3/x, a parabola and a line, two parabolas, 3x^2 and 4 - x^4); options = the curves in the wrong order (negative), the
# area under the parabola alone (the cubic not subtracted: 16/3), the cubic added instead of subtracted (28/3)
Q('f15q36', U5[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ (بالوحدات المربعة) هي:", (r'x^{3}', x**3), (r'2x^{2}', 2*x**2)),
  [O(r'\frac{4}{3}', R(4, 3)), O(r'-\frac{4}{3}', -R(4, 3)), O(r'\frac{16}{3}', R(16, 3)), O(r'\frac{28}{3}', R(28, 3))],
  r"التقاطع: $x^3=2x^2 \Rightarrow x^2(x-2)=0$ ، أي عند $x=0$ و $x=2$ ، و $g\ge f$ بينهما (عند $x=1$: $2>1$)" "\n"
  r"$\displaystyle\int_0^2\left(2x^2-x^3\right)dx=\left[\frac{2x^3}{3}-\frac{x^4}{4}\right]_0^2=\frac{16}{3}-4=\frac43$",
  truth=(lambda r_: Abs(ig(2*x**2 - x**3, (x, r_[0], r_[-1]))))(sorted(solve(Eq(x**3, 2*x**2), x))), tag='المساحة بين منحنيين'),
# [e8] E (expected; essays 2023s Q3b, 2024s Q3b), template 2026r #12: a right side that factors by grouping before
# separating; here an exponential x-factor: e^x y + e^x - 2y - 2 = e^x(y + 1) - 2(y + 1) = (e^x - 2)(y + 1), through (0, 0)
# (published: (2x - 1)(y + 1), (x^2 - 4)(y + 1)); options = the model's grid: the factor y + 1 or the slip y - 1 (both give
# ln 1 = 0 at y = 0) x the sign of C (C = -1 from 0 = 1 - 0 + C)
IndexQ('f15q37', U5[6], 'hard',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(0,\,0)$ هو:", (r'e^{x}y+e^{x}-2y-2', exp(x)*y + exp(x) - 2*y - 2)),
  [O(r'\ln|y+1|=e^{x}-2x-1', log(y + 1) - (exp(x) - 2*x - 1), 'rel'), O(r'\ln|y+1|=e^{x}-2x+1', log(y + 1) - (exp(x) - 2*x + 1), 'rel'),
   O(r'\ln|y-1|=e^{x}-2x-1', log(y - 1) - (exp(x) - 2*x - 1), 'rel'), O(r'\ln|y-1|=e^{x}-2x+1', log(y - 1) - (exp(x) - 2*x + 1), 'rel')],
  r"$e^xy+e^x-2y-2=e^x(y+1)-2(y+1)=(e^x-2)(y+1)$" "\n"
  r"$\displaystyle\int\frac{dy}{y+1}=\int(e^x-2)\,dx \Rightarrow \ln|y+1|=e^x-2x+C$ ، وعند $(0,0)$: $0=1-0+C \Rightarrow C=-1$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, exp(x)*y + exp(x) - 2*y - 2, 0, 0)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v1b] 2026r #13: one end and the midpoint -> the other end; use 2: the midpoint has an unknown coordinate fixed by a
# condition on the other end, here the first coordinate with D in the yz plane (x_D = 0 gives a = 3 at once; f7q38 had the
# second coordinate and the xz plane), new letters C, D, L; options (all in the yz plane) = 2L - C, C - 2L, 2C - L, and
# 2L - C with a sign slip in z
Q('f15q38', U6[1], 'easy',
  r"إذا كانت $L(a,\,2,\,1)$ نقطة منتصف $\overline{CD}$ ، حيث $C(6,\,-1,\,4)$ ، وكانت النقطة $D$ تقع في المستوى $yz$ ، فإنّ إحداثيات النقطة $D$ هي:",
  [pt_opt(0, 5, -2), pt_opt(0, -5, 2), pt_opt(0, -4, 7), pt_opt(0, 5, 2)],
  r"$D=2L-C$: الإحداثي $y$: $2(2)-(-1)=5$ ، والإحداثي $z$: $2(1)-4=-2$ ، والنقطة $D$ في المستوى $yz$ فإحداثيها $x$ صفر (ومنه $2a-6=0$ ، أي $a=3$)" "\n"
  r"$D(0,\,5,\,-2)$",
  truth=lambda: (lambda D_: T3(D_.subs(a, solve(D_[0], a)[0])))(2*V(a, 2, 1) - V(6, -1, 4)), tag='المتجهات: منتصف قطعة مستقيمة'),
# [v2a] 2026 #42: collinear points, AB (with the unknown) and AC given; use 1: the unknown inside the first vector, here in
# its last component with a negative ratio (PQ = -1/2 PR) and new letters P, Q, R (published: the unknown in the middle
# component, or inside AC); options as the model: the right value (-7), the constant moved with the wrong sign (-3),
# a + 2 matched with PR's second component (1), the ratio forgotten (PQ = PR: 8)
Q('f15q39', U6[1], 'medium',
  r"إذا كانت $P,\ Q,\ R$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{PQ}=\langle -2,\,3,\,a+2\rangle$ ، و $\overrightarrow{PR}=\langle 4,\,-6,\,10\rangle$ ، فإنّ قيمة $a$ التي تجعل النقاط $P,\ Q,\ R$ تقع على استقامة واحدة هي:",
  [O('-7', -7), O('-3', -3), O('1', 1), O('8', 8)],
  r"$\overrightarrow{PQ}=k\,\overrightarrow{PR}$: من المركبة الأولى $-2=4k \Rightarrow k=-\dfrac12$ (ومن الثانية $3=-6k$ ✔)" "\n"
  r"$a+2=10k=-5 \Rightarrow a=-7$",
  truth=lambda: solve(list(V(-2, 3, a + 2).cross(V(4, -6, 10))), a)[a], tag='النقاط على استقامة واحدة'),
# [v3a] 2026 #44 asked the other way (use 2: the expression of YZ from the given ratio): parallelogram EFGH (new letters),
# EF = 6b, EH = 4a, Y the midpoint of the diagonal EG, Z on GH produced beyond the fourth vertex H with GH:HZ = 3:1
# (published: sides produced beyond the second or the third vertex; paper 13 has CDEF with FE produced beyond E;
# u6e7q4 and f3q41 have the ratio 2:1); options = HZ right or the ratio read the other way (HZ = 3 GH) x YZ or ZY
Q('f15q40', U6[1], 'hard',
  r"في الشكل الآتي $EFGH$ متوازي أضلاع، فيه: $\overrightarrow{EF}=6\vec{\mathbf{b}}$ ، $\overrightarrow{EH}=4\vec{\mathbf{a}}$ ، والنقطة $Y$ منتصف القطر $\overline{EG}$. إذا كانت النقطة $Z$ تقع على امتداد $\overline{GH}$ بحيث $GH:HZ=3:1$ ، فإنّ $\overrightarrow{YZ}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو:",
  [vopt(2*va - 5*vb), vopt(2*va - 21*vb), vopt(-2*va + 5*vb), vopt(-2*va + 21*vb)],
  r"$\overrightarrow{YE}=-\frac12\overrightarrow{EG}=-\frac12\left(4\vec{\mathbf{a}}+6\vec{\mathbf{b}}\right)=-2\vec{\mathbf{a}}-3\vec{\mathbf{b}}$ ، و $\overrightarrow{HZ}=\frac13\overrightarrow{GH}=\frac13\left(-6\vec{\mathbf{b}}\right)=-2\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{YZ}=\overrightarrow{YE}+\overrightarrow{EH}+\overrightarrow{HZ}=-2\vec{\mathbf{a}}-3\vec{\mathbf{b}}+4\vec{\mathbf{a}}-2\vec{\mathbf{b}}=2\vec{\mathbf{a}}-5\vec{\mathbf{b}}$",
  truth=(4*va + (4*va - (4*va + 6*vb))/3) - (4*va + 6*vb)/2,
  figure=figure('f15q40', poly_fig(pg40_15, [('F', 'G'), ('H', 'G'), ('E', 'G'), ('H', 'Z')],
                                   [('E', 'F', r'$6\vec{\mathbf{b}}$', (0.0, -0.3)), ('E', 'H', r'$4\vec{\mathbf{a}}$', (-0.42, 0.0))],
                                   {'E': (-0.2, -0.2), 'F': (0.06, -0.24), 'G': (0.14, 0.06), 'H': (0.0, 0.17), 'Y': (0.1, -0.2), 'Z': (-0.04, 0.17)},
                                   dashed=[('Y', 'Z')]), 4.0, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v9] 2024 #18 / 2026r #14: the vector of a given magnitude; use 1: in the direction of v with |v| = 9 an integer, v =
# -4i + 7j + 4k (published: |v| = 7, 9, 11, 13 with other components); options = 2v (right), -2v (the opposite
# direction), v/9 (the unit vector: stopped early), 2v/9 (the root forgotten: 18 v / 81)
Q('f15q41', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{v}}=-4\hat{i}+7\hat{j}+4\hat{k}$ ، فإنّ المتجه الذي له اتجاه $\vec{\mathbf{v}}$ نفسه، ومقداره $18$ وحدة، هو:",
  [ijk_opt(-8, 14, 8), ijk_opt(8, -14, -8), ijk_opt(-R(4, 9), R(7, 9), R(4, 9)), ijk_opt(-R(8, 9), R(14, 9), R(8, 9))],
  r"$|\vec{\mathbf{v}}|=\sqrt{16+49+16}=\sqrt{81}=9$ ، والمتجه المطلوب: $18\cdot\dfrac{\vec{\mathbf{v}}}{9}=2\vec{\mathbf{v}}=-8\hat{i}+14\hat{j}+8\hat{k}$",
  truth=T3(18*V(-4, 7, 4)/V(-4, 7, 4).norm()), tag='متجه بمقدار معلوم في اتجاه معلوم'),
# [L1] 2026 #38 / 2024s #18: line parallel to v through a point whose position vector has a missing component, each option
# naming its own line; use 2: the i component missing (2j - 7k) and v with a zero component too (its j: -3i + 4k);
# options = point and direction swapped x the missing component of A put in the wrong slot
Q('f15q42', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المتجه: $\vec{\mathbf{v}}=-3\hat{i}+4\hat{k}$ ، ويمرّ بالنقطة $A$ التي متجه موقعها: $2\hat{j}-7\hat{k}$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [named_line('p', (0, 2, -7), (-3, 0, 4)), named_line('m', (-3, 0, 4), (0, 2, -7)),
   named_line('n', (2, -7, 0), (-3, 0, 4)), named_line('r', (-3, 0, 4), (2, -7, 0))],
  r"النقطة: $\langle 0,\,2,\,-7\rangle$ (مركبة $\hat{i}$ صفر)، والاتجاه: $\langle -3,\,0,\,4\rangle$ (مركبة $\hat{j}$ صفر)" "\n"
  r"$\vec{\mathbf{p}}=\langle 0,\,2,\,-7\rangle+t\langle -3,\,0,\,4\rangle$",
  truth=Tuple(Tuple(0, 2, -7), Tuple(-3, 0, 4)), tag='معادلة المستقيم في الفضاء'),
# [L6] 2026r #20: the distance from P to a line when the foot F is given; use 2: an integer answer, worded as the shortest
# distance: PF = <-6, 6, -7> -> 11 (published: 7, 6 and surds); options = |PF| or |PF|^2 x the double negative
# 3 - (-3) right or slipped (3 - 3 = 0: sqrt 85)
Q('f15q43', U6[2], 'medium',
  r"إذا كانت $P(2,\,-3,\,5)$ نقطة غير واقعة على المستقيم $l$ ، وكانت $F(-4,\,3,\,-2)$ مسقط العمود من النقطة $P$ على المستقيم $l$ ، فإنّ أقصر مسافة بين النقطة $P$ والمستقيم $l$ (بوحدات الطول) هي:",
  [O('11', 11), O('121', 121), O(r'\sqrt{85}', sqrt(85)), O('85', 85)],
  r"$\overrightarrow{PF}=\langle -4-2,\ 3-(-3),\ -2-5\rangle=\langle -6,\,6,\,-7\rangle$" "\n"
  r"$|\overrightarrow{PF}|=\sqrt{36+36+49}=\sqrt{121}=11$",
  truth=(V(-4, 3, -2) - V(2, -3, 5)).norm(), tag='بعد نقطة عن مستقيم'),
# [D4] 2026 #43: three points, two side vectors given, one of them pointing into the common vertex -> a dot product; use 1
# (the model's arrangement) with the letters B, C, D: BC and DC given -> BC . BD, where BD = BC + CD = BC - DC (published:
# A B C, K L M, R S T, D E F, P Q R, E F G; paper 13 has L, M, N); options = +-(right value) (BD vs DB), +-(BC . DC used
# directly)
Q('f15q44', U6[3], 'medium',
  r"إذا كانت $B,\ C,\ D$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{BC}=\langle -2,\,3,\,1\rangle$ ، $\overrightarrow{DC}=\langle 3,\,1,\,-1\rangle$ ، فإنّ $\overrightarrow{BC}\cdot\overrightarrow{BD}$ يساوي:",
  [O('18', 18), O('-18', -18), O('-4', -4), O('4', 4)],
  r"$\overrightarrow{BD}=\overrightarrow{BC}+\overrightarrow{CD}=\overrightarrow{BC}-\overrightarrow{DC}=\langle -2-3,\ 3-1,\ 1+1\rangle=\langle -5,\,2,\,2\rangle$" "\n"
  r"$\overrightarrow{BC}\cdot\overrightarrow{BD}=(-2)(-5)+3(2)+1(2)=10+6+2=18$",
  truth=V(-2, 3, 1).dot(V(-2, 3, 1) - V(3, 1, -1)), tag='الضرب القياسي ومتجهات بين نقاط'),
# [D7] 2025 #20: the angle between two vectors from their magnitudes and their dot product; use 2: a negative dot product,
# an obtuse angle, in degrees: |m| = sqrt3, |n| = 2, m . n = -sqrt3 -> cos = -1/2 -> 120 degrees (published sets:
# 60/30/120/150, 2pi/3/pi/3/3pi/4/pi/4, 135/45/120/180, 5pi/6/pi/6/2pi/3/pi/3); options = special angles: the minus sign
# dropped (60), divided by |m| only (cos = -1: 180), divided by |n| only (cos = -sqrt3/2: 150)
Q('f15q45', U6[3], 'medium',
  r"إذا كان: $|\vec{\mathbf{m}}|=\sqrt{3}$ ، $|\vec{\mathbf{n}}|=2$ ، $\vec{\mathbf{m}}\cdot\vec{\mathbf{n}}=-\sqrt{3}$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{m}}$ و $\vec{\mathbf{n}}$ هو:",
  [O(r'120^{\circ}', 120, sym=DEG15), O(r'60^{\circ}', 60, sym=DEG15), O(r'180^{\circ}', 180, sym=DEG15), O(r'150^{\circ}', 150, sym=DEG15)],
  r"$\cos\theta=\dfrac{\vec{\mathbf{m}}\cdot\vec{\mathbf{n}}}{|\vec{\mathbf{m}}||\vec{\mathbf{n}}|}=\dfrac{-\sqrt3}{2\sqrt3}=-\dfrac12 \Rightarrow \theta=120^{\circ}$",
  truth=acos(-sqrt(3)/(2*sqrt(3)))*180/pi, tag='الزاوية بين متجهين'),
# ---------------- unit 7
# [G1] 2026r #21: testing chips until the first defective one, p = 0.1, stops after 3 (0.081; options 0.90, 0.073, 0.09);
# use 1: a context with decimals rounded as the ministry does (unlocking a phone by fingerprint, p = 0.7; published
# contexts: driving tests, a call centre, a generator, dice, spinners, a fisherman); options = q^2 p, q p (X = 2),
# q^3 p (0.0189, printed 0.019 as the model prints 0.073), q^2 (p forgotten)
Q('f15q46', U7[1], 'easy',
  r"يحاول شخص فتح قفل هاتفه ببصمة إصبعه مرّة تلو الأخرى، على أن يتوقّف عند أوّل محاولة ينفتح فيها القفل. إذا كان احتمال أن ينفتح القفل في المحاولة الواحدة هو $0.7$ ، فإنّ احتمال أن يتوقّف الشخص بعد $3$ محاولات بالضبط هو:",
  [D('0.063'), D('0.21'), D('0.019'), D('0.09')],
  r"$X\sim Geo(0.7)$: يتوقّف بعد $3$ محاولات إذا فشلت المحاولتان الأولى والثانية ثم نجحت الثالثة: $P(X=3)=(0.3)^2(0.7)=0.063$",
  truth=geo(R(7, 10), 3), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B1] 2026 #47: quality control, 7 chips, 10 % defective, rejected when 2 or more are defective (0.1497); use 2: the box
# is accepted if the sample has at most one faulty item, a new context (a stationery trader, 10 calculators, 10 %);
# options = P(X <= 1), P(X >= 2) (the complement: the rejection), P(X = 0) (at most one read as none), P(X >= 1) (at
# most one read as at least one)
Q('f15q47', U7[1], 'medium',
  r"يفحص تاجر قرطاسية عيّنة عشوائية مكوّنة من $10$ آلات حاسبة من كلّ صندوق يصله، ويقبل الصندوق إذا وُجدت في العيّنة آلة حاسبة معطّلة واحدة على الأكثر. إذا كانت نسبة الآلات الحاسبة المعطّلة في الصناديق $10\%$ ، فإنّ احتمال قبول الصندوق هو تقريبًا:",
  [D('0.7361'), D('0.2639'), D('0.3487'), D('0.6513')],
  r"$X\sim B(10,\,0.1)$: $P(X\le1)=(0.9)^{10}+10(0.1)(0.9)^9\approx0.34868+0.38742=0.73610\approx0.7361$",
  truth=r4(binom(10, R(1, 10), 0) + binom(10, R(1, 10), 1)), tag='توزيع ذي الحدين: احتمال «على الأكثر»'),
# [N2] 2023s #24 / 2024 #23 family: the empirical rule with the curve figure and the note; fifth use: P(X < mu - sigma) as a
# percentage with numbers (passengers' suitcases at an airport, mu = 20 kg, sigma = 2 kg, lighter than 18 kg: 16 %; n10q28
# asks it in words, f6q48 had the upper tail beyond mu + 2 sigma); options = neighbouring band sums: 16 % (13.5 + 2.35 +
# 0.15), 13.5 % (the band next to mu - sigma only: the far tails forgotten), 32 % (both tails outside mu +- sigma: 100 - 68,
# not halved), 84 % (the complement: heavier than 18 kg); n10q28's set has 34 % in place of 32 %
Q('f15q48', U7[2], 'easy',
  r"تتوزّع كتل حقائب المسافرين في أحد المطارات توزيعًا طبيعيًّا وسطه الحسابي $20\ \text{kg}$ وانحرافه المعياري $2\ \text{kg}$. النسبة المئوية للحقائب التي تقلّ كتلتها عن $18\ \text{kg}$ هي:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O(r'16\%', 16), O(r'13.5\%', R(135, 10)), O(r'32\%', 32), O(r'84\%', 84)],
  r"$18=20-2=\mu-\sigma$ ، والنسبة تحتها من الشكل: $13.5\%+2.35\%+0.15\%=16\%$",
  truth=100*(R(1, 2) - emp(0, 1)), figure=figure('f15q48', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N3] 2025s #24 / 2025 #24: symmetry of the normal curve without a table; use 2 (the second ask): P(X > mu + c) given with a
# numeric mean -> P(mu - c < X < mu + c) = 1 - 2a (tins of olive oil filled by an olive press, X ~ N(16, sigma^2),
# P(X > 16.3) = 0.14; f3q48 asked the interval with a symbolic mean, f4q49 the lower tail with a numeric mean); options =
# 1 - 2a, 1 - a (one tail removed only), 2a (the two tails), 0.5 - a (one half of the interval)
Q('f15q49', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(16,\,\sigma^2)$ على كتل صفائح زيت الزيتون (بالكيلوغرام) التي تُعبّئها إحدى المعاصر. إذا كان: $P(X>16.3)=0.14$ ، فإنّ $P(15.7<X<16.3)$ هو:",
  [D('0.72'), D('0.86'), D('0.28'), D('0.36')],
  r"$15.7=16-0.3$ و $16.3=16+0.3$ ، فالفترة متماثلة حول الوسط، وبالتماثل: $P(X<15.7)=P(X>16.3)=0.14$" "\n"
  r"$P(15.7<X<16.3)=1-0.14-0.14=0.72$",
  truth=1 - 2*R(14, 100), tag='التوزيع الطبيعي: التماثل'),
# [N1] 2026 #48: a probability with the short table; use 5 of the six forms, P(X > a) with a below the mean, in a context
# (paper 13 took this blueprint's P(-a < Z < b), and papers 11, 14, 16 took forms 1, 2, 3, so this half takes a form left
# free; f8q49 has it without a context, N(60, 25), z = -1.6): the ages of the members of a sports club, X ~ N(30, 25),
# P(X > 20) = P(Z > -2) = P(Z < 2); the only table item of this half, so the table is in its stem; options = complement or
# not x z right (-2) or the variance used as sigma (-10/25 = -0.4)
Q('f15q50', U7[2], 'medium',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(30,\,25)$ على أعمار المشتركين (بالسنوات) في أحد النوادي الرياضية. إذا اختير مشترك عشوائيًّا، فإنّ احتمال أن يزيد عمره على $20$ سنة هو:"
  + ztable(R(2, 5), R(1, 2), 2, R(5, 2)),
  [D('0.9772'), D('0.0228'), D('0.6554'), D('0.3446')],
  r"$\sigma=\sqrt{25}=5$ ، $z=\dfrac{20-30}{5}=-2$" "\n"
  r"$P(X>20)=P(Z>-2)=P(Z<2)=0.9772$",
  truth=Ph(2), tag='التوزيع الطبيعي: حساب احتمال'),
]
