"""Full-year mock paper 12, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

al12 = Symbol('alpha')
pp12 = Symbol('p')
DEG12 = {'circ': 1}
u12 = Symbol('u')                                               # item 32: the variable of the substituted integrals
vt29_12 = [(0, 4), (1, 4), (2, 0), (3, 0), (4, -2), (6, -2)]   # item 29: above the axis, at rest on [2, 3], below it
cf34_12 = symbols('c0:3')                                       # item 34: f = c0 + c1 x + c2 x^2 through the given data
f34_12 = cf34_12[0] + cf34_12[1]*x + cf34_12[2]*x**2
f34s_12 = f34_12.subs(solve([f34_12.subs(x, 1) - 4, f34_12.subs(x, 4) - 3, integrate(f34_12, (x, 1, 4)) - 2], cf34_12, dict=True)[0])
n38_12, k39_12 = Symbol('n'), Symbol('k', real=True)          # items 38-39 (shared stem): C(n, 4, 4) lies between A and B
A38_12, B38_12, C38_12 = V(-1, 5, 2), V(5, 2, 8), V(n38_12, 4, 4)
# item 40: parallelogram KLMN (K top left, L bottom left, M bottom right, N top right), KN = 6b, KL = 10a, Y on LM with
# LY = 5YM, Z on NM produced with NM = 5MZ (K, Y, Z collinear, as in the ministry's figure)
pg40_12 = plane_pts((0.5, 2.6), (-0.08, -0.26), (0.75, 0.0),
                    {'K': 0, 'L': 10*va, 'M': 10*va + 6*vb, 'N': 6*vb, 'Y': 10*va + 5*vb, 'Z': 12*va + 6*vb})
P41_12, Q41_12 = V(-10, -3, 5), V(14, 9, -7)
k41_12 = Matrix(symbols('k1:4'))
d45a_12, d45b_12 = V(1, 1, 2), V(-2, 1, -1)                    # item 45: the direction vectors of l1 and l2
ZS12 = (R(123, 100), R(3, 2), R(8, 5), R(17, 10))               # the one table of items 49-50


def fig_ic12():
    """item 28: the curve y = x^3 + cos x + 2 on a grid, its y-intercept (0, 3) marked (the initial condition is read here)"""
    def draw(fig, ax):
        axes_style(ax, (-2.5, 2.1), (-2.7, 5.7), grid=True)
        xs = np.linspace(-1.62, 1.36, 400)
        ax.plot(xs, xs**3 + np.cos(xs) + 2, color='#1f5fbf', lw=2)
        ax.plot([0], [3], 'o', color='#d04a1a', ms=5, zorder=5)
        ax.text(-0.12, 3.22, r'$(0,\,3)$', fontsize=11, color='#d04a1a', ha='right', va='bottom')
        ax.set_xticks([-2, -1, 1, 2]); ax.set_yticks([-2, -1, 1, 2, 3, 4, 5])
        ax.set_yticklabels(['−2', '−1', '1', '2', '', '4', '5'])      # the label 3 would sit on the curve; the point is labelled
        ax.tick_params(axis='y', pad=7)
    return draw


B12 = [
# ---------------- unit 5
# [x5] 2024s #1: definite integral of (1/a)^(kx + b) (a base below 1); here (1/3)^(x - 1) on [0, 2]: the exponent
# vanishes inside the interval (at x = 1), not at a limit as in f5q26, u5e10q2, u5e18q2, and the lower limit 0 does not
# give 0 (an effective base 1/3: the published ones are 1/4, 1/9, 1/8); options = the model's grid: the sign of
# ln(1/3) = -ln 3 kept or lost x the lower limit subtracted or forgotten (taken as 0 because x = 0)
Q('f12q26', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{2}«0»\,dx$ هي:", (r'\left(\frac{1}{3}\right)^{x-1}', R(1, 3)**(x - 1))),
  [O(r'\frac{8}{3\ln 3}', 8/(3*log(3))), O(r'-\frac{8}{3\ln 3}', -8/(3*log(3))), O(r'-\frac{1}{3\ln 3}', -1/(3*log(3))), O(r'\frac{1}{3\ln 3}', 1/(3*log(3)))],
  r"$\displaystyle\int\left(\frac13\right)^{x-1}dx=\frac{\left(\frac13\right)^{x-1}}{\ln\frac13}=-\frac{\left(\frac13\right)^{x-1}}{\ln3}$" "\n"
  r"$\left[-\dfrac{\left(\frac13\right)^{x-1}}{\ln3}\right]_{0}^{2}=-\dfrac{1}{3\ln3}+\dfrac{3}{\ln3}=\dfrac{8}{3\ln3}$",
  truth=ig(R(1, 3)**(x - 1), (x, 0, 2)), tag='التكامل المحدود للاقتران الأسي'),
# [b3] 2024s #5: integral of |linear| across its zero, split at the zero; here |9 - 3x| on [-1, 5] (a negative x
# coefficient and the zero x = 3 found by dividing; published: |2x - 4|, |x + 2|, |2x - 2|, all increasing); options =
# list: the right value, the absolute value dropped (18), the part before the zero only (24), the two triangles without
# the 1/2 (48 + 12 = 60)
Q('f12q27', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{-1}^{5}«0»\,dx$ هي:", (r'\left|9-3x\right|', Abs(9 - 3*x))),
  [O('30', 30), O('18', 18), O('24', 24), O('60', 60)],
  r"$9-3x=0$ عند $x=3$: $\displaystyle\int_{-1}^{3}(9-3x)\,dx+\int_{3}^{5}(3x-9)\,dx=\left[9x-\frac{3x^2}{2}\right]_{-1}^{3}+\left[\frac{3x^2}{2}-9x\right]_{3}^{5}=24+6=30$",
  truth=num(Integral(Abs(9 - 3*x), (x, -1, 5))), tag='التكامل المحدود: القيمة المطلقة'),
# [n27-29] NEW idea (not in papers 1-10; first form f27q29): the curve from its slope, the point read from a figure (the y-intercept on a
# grid); here a trigonometric slope, dy/dx = 3x^2 - sin x (f27q29: e^(-x) + 2x), whose antiderivative cos x is 1 at x = 0, the curve drawn
# meeting the y-axis at (0, 3); source: as f27q29 (old curriculum: an initial condition read from a figure, semester-2 ANALYSIS section 10,
# source 3); template 2026 #29 (the curve from dy/dx through (0, 2)): options = the model's grid: the sign of the cos x term (the integral of
# -sin x taken as -cos x) x the constant (the 1 of cos 0 moved to the other side with its sign kept: 3 + 1 instead of 3 - 1)
Q('f12q28', U5[1], 'medium',
  F(r"يُمثّل الاقتران: $\dfrac{dy}{dx}=«0»$ ميل المماس لمنحنى الاقتران $y$ المُبيَّن في الشكل الآتي. معتمدًا على الشكل، فإنّ قاعدة الاقتران $y$ هي:", (r'3x^{2}-\sin x', 3*x**2 - sin(x))),
  [O(r'y=x^{3}+\cos x+2', x**3 + cos(x) + 2, 'eq'), O(r'y=x^{3}-\cos x+4', x**3 - cos(x) + 4, 'eq'),
   O(r'y=x^{3}+\cos x+4', x**3 + cos(x) + 4, 'eq'), O(r'y=x^{3}-\cos x+2', x**3 - cos(x) + 2, 'eq')],
  r"من الشكل: المنحنى يقطع المحور $y$ عند النقطة $(0,\,3)$" "\n"
  r"$y=\displaystyle\int\left(3x^2-\sin x\right)dx=x^3+\cos x+C$ ، و $3=0+\cos0+C=1+C \Rightarrow C=2$ ، إذن $y=x^3+\cos x+2$",
  truth=(lambda F_: F_ + 3 - F_.subs(x, 0))(ig(3*x**2 - sin(x), x)),
  figure=figure('f12q28', fig_ic12(), 3.6, 3.6), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [v2] 2024s #12: v-t graph, the start given -> the total distance; a new shape: a plateau v = 4, a fall to rest at t = 2,
# rest on [2, 3] (v = 0: no area), then a fall below the axis to a plateau v = -2 (f10q30 rises from 0 and crosses the
# axis, f11q30 is a triangle above and a trapezoid below, f3q30/n8q14 start below the axis); start x = 3; options =
# distance (6 + 5 = 11), displacement (6 - 5 = 1), final position (3 + 1 = 4), the area above the axis only (6)
Q('f12q29', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,6]$. إذا بدأ الجسم الحركة من $x=3$ عندما $t=0$ ، فإنّ المسافة التي قطعها الجسم في الفترة الزمنية المُعطاة هي:",
  [O('11', 11, units='m'), O('1', 1, units='m'), O('4', 4, units='m'), O('6', 6, units='m')],
  r"فوق محور $t$: شبه منحرف على $[0,2]$ مساحته $\frac{2+1}{2}\times4=6$ ، وعلى $[2,3]$ السرعة صفر (الجسم ساكن)" "\n"
  r"تحت محور $t$: شبه منحرف على $[3,6]$ مساحته $\frac{3+2}{2}\times2=5$ ، والمسافة $6+5=11\ \text{m}$ (الموقع الابتدائي لا يدخل في المسافة)",
  truth=pw_integral(vt29_12, 0, 6, absolute=True), figure=figure('f12q29', vt5(vt29_12, 6, -2, 4), 4.0, 3.0),
  tag='الحركة من منحنى السرعة–الزمن'),
# [o1] E (old curriculum: 2023o #5, 2022 #7, 2021s #9), template 2023s #11: properties of the definite integral from given
# values; here the directive's other form: f and g on one interval [-2, 3] (published: adjacent intervals in f6q30 and
# u5e14q5), the asked integral of 2f - g + 2 with its limits reversed; options = the sign from the reversed limits x the
# constant 2 integrated over the length 5 (10) or left as 2
Q('f12q30', U5[1], 'medium',
  r"إذا كان: $\displaystyle\int_{-2}^{3}f(x)\,dx=4$ ، $\displaystyle\int_{-2}^{3}g(x)\,dx=-3$ ، فإنّ قيمة $\displaystyle\int_{3}^{-2}\big(2f(x)-g(x)+2\big)\,dx$ هي:",
  [O('-21', -21), O('21', 21), O('-13', -13), O('13', 13)],
  r"$\displaystyle\int_{-2}^{3}\big(2f(x)-g(x)+2\big)\,dx=2(4)-(-3)+2\big(3-(-2)\big)=8+3+10=21$" "\n"
  r"عكس الحدّين يعكس الإشارة: $\displaystyle\int_{3}^{-2}\big(2f(x)-g(x)+2\big)\,dx=-21$",
  truth=integrate(2*R(4, 5) - (-R(3, 5)) + 2, (x, 3, -2)), tag='خصائص التكامل المحدود'),
# [q2] 2025 #7: e^(6x)(2 - 2/e^x)^5 = 32 e^x (e^x - 1)^5 on [-2, 0] (only one limit contributes); here a bracket that
# vanishes at x = ln 2 instead of 0: e^(4x)(1 - 2/e^x)^3 = e^x (e^x - 2)^3 on [0, ln 2] (u = e^x - 2, no chain factor, as
# in the model; published brackets: e^x - 1 with k = 2, 3, 4, 5 and e^x - 3 indefinite), so only the lower limit
# contributes and the answer is a number; options = the model's grid: sign x power raised (4) or not (3)
Q('f12q31', U5[2], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{\ln 2}«0»\,dx$ هي:", (r'e^{4x}\left(1-\frac{2}{e^{x}}\right)^{3}', exp(4*x)*(1 - 2/exp(x))**3)),
  [O(r'-\frac{1}{4}', -R(1, 4)), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{3}', R(1, 3)), O(r'-\frac{1}{3}', -R(1, 3))],
  r"$e^{4x}\left(1-\frac{2}{e^x}\right)^3=e^{4x}\left(\frac{e^x-2}{e^x}\right)^3=e^x(e^x-2)^3$ ، و $u=e^x-2 \Rightarrow du=e^x\,dx$ ، والحدود: $x=0\to u=-1$ ، $x=\ln2\to u=0$" "\n"
  r"$\displaystyle\int_{-1}^{0}u^3\,du=\left[\frac{u^4}{4}\right]_{-1}^{0}=0-\frac14=-\frac14$",
  truth=ig(exp(4*x)*(1 - 2/exp(x))**3, (x, 0, log(2))), tag='التكامل المحدود بالتعويض'),
# [n28-32] NEW idea (not in papers 1-10; first form f28q32): which integral in u equals a given definite integral after a substitution (the
# new limits and the factor from du), asked before any value is computed; here a trigonometric integrand, (1 + sin 2x)^3 cos 2x on [0, pi/4]
# with u = 1 + sin 2x (du = 2cos 2x dx, u from 1 to 2; f28q32: x^2 sqrt(x^3 + 1) with u = x^3 + 1); source: as f28q32 (the 2008 book: definite
# integrals by substitution, changing the limits; the old-curriculum items "using u = ..., the integral becomes"); template 2024 #8 (a definite
# integral by substitution): options = 2x2 grid: the factor 1/2 of du or its reciprocal 2 x the limits changed to 1, 2 or kept 0, pi/4
Q('f12q32', U5[2], 'medium',
  F(r"باستخدام التعويض: $u=«0»$ ، فإنّ $\displaystyle\int_{0}^{\frac{\pi}{4}}«1»\,dx$ يساوي:", (r'1+\sin 2x', 1 + sin(2*x)), (r'(1+\sin 2x)^{3}\cos 2x', (1 + sin(2*x))**3*cos(2*x))),
  [O(r'\frac{1}{2}\int_{1}^{2}u^{3}\,du', R(1, 2)*ig(u12**3, (u12, 1, 2))), O(r'2\int_{1}^{2}u^{3}\,du', 2*ig(u12**3, (u12, 1, 2))),
   O(r'\frac{1}{2}\int_{0}^{\frac{\pi}{4}}u^{3}\,du', R(1, 2)*ig(u12**3, (u12, 0, pi/4))), O(r'2\int_{0}^{\frac{\pi}{4}}u^{3}\,du', 2*ig(u12**3, (u12, 0, pi/4)))],
  r"$u=1+\sin2x \Rightarrow du=2\cos2x\,dx \Rightarrow \cos2x\,dx=\dfrac12\,du$ ، والحدود: $x=0\to u=1$ ، $x=\frac{\pi}{4}\to u=1+\sin\frac{\pi}{2}=2$" "\n"
  r"$\displaystyle\int_0^{\frac{\pi}{4}}(1+\sin2x)^3\cos2x\,dx=\frac12\int_1^2u^3\,du$",
  truth=ig((1 + sin(2*x))**3*cos(2*x), (x, 0, pi/4)), tag='التكامل المحدود بالتعويض'),
# [f2] 2024s #11: (2x + 1)/(x - x^2), a factor 1 - x (use 2 of this set's three); here (x + 8)/(4x - x^2) = 2/x + 3/(4 - x)
# (published c - x: 1 - x, 2 - x, 3 - x, 5 - x); options = the model's grid: constants swapped x sign of the second term
# (the chain factor -1 of the integral of 1/(4 - x) forgotten)
Q('f12q33', U5[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x+8}{4x-x^{2}}', (x + 8)/(4*x - x**2))),
  [A(r'2\ln\left|x\right|-3\ln\left|4-x\right|+C', 2*log(x) - 3*log(4 - x)), A(r'2\ln\left|x\right|+3\ln\left|4-x\right|+C', 2*log(x) + 3*log(4 - x)),
   A(r'3\ln\left|x\right|-2\ln\left|4-x\right|+C', 3*log(x) - 2*log(4 - x)), A(r'3\ln\left|x\right|+2\ln\left|4-x\right|+C', 3*log(x) + 2*log(4 - x))],
  r"$4x-x^2=x(4-x)$ ، و $\dfrac{x+8}{x(4-x)}=\dfrac{A}{x}+\dfrac{B}{4-x} \Rightarrow x+8=A(4-x)+Bx$" "\n"
  r"عند $x=0$: $8=4A \Rightarrow A=2$ ، وعند $x=4$: $12=4B \Rightarrow B=3$" "\n"
  r"$\displaystyle\int\left(\frac2x+\frac{3}{4-x}\right)dx=2\ln|x|-3\ln|4-x|+C$",
  truth=(x + 8)/(4*x - x**2), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h7] 2023s #11: the integral of x f'(x) from given values (by parts: [x f] minus the integral of f); here a lower limit
# 1 instead of 0 (published: [0, 1] twice, [0, 2], [0, 3], [0, 4]), so the boundary term is 4 f(4) - 1 f(1) and f(1) is
# needed; options as the model: right, the boundary term [x f] only (8), the lower boundary term dropped as if the limit
# were 0 (12 - 2 = 10), f(4) - f(1) minus the given integral (the x forgotten in the boundary term: -3)
Q('f12q34', U5[4], 'medium',
  r"إذا كان: $f(1)=4$ ، $f(4)=3$ ، $\displaystyle\int_{1}^{4}f(x)\,dx=2$ ، فإنّ قيمة $\displaystyle\int_{1}^{4}x\,f'(x)\,dx$ تساوي:",
  [O('6', 6), O('8', 8), O('10', 10), O('-3', -3)],
  r"بالأجزاء: $u=x$ ، $dv=f'(x)\,dx \Rightarrow du=dx$ ، $v=f(x)$" "\n"
  r"$\displaystyle\int_1^4x\,f'(x)\,dx=\big[x\,f(x)\big]_1^4-\int_1^4f(x)\,dx=\big(4\times3-1\times4\big)-2=6$",
  truth=integrate(x*diff(f34s_12, x), (x, 1, 4)), tag='التكامل بالأجزاء: من قيم معطاة'),
# [a7] E (expected; essays 2023 Q2b, 2024 Q2b, 2024s Q2b), template 2025 #3: the area between a parabola and a line read
# from a figure without numbers (use 1 of this set's three); here the parabola 2x^2 - 6x + 4 = 2(x - 1)(x - 2) and the
# rising line 2x + 4, meeting at x = 0 and 4 (published pairs: x^2 - 4 / 2 - x, 2 - x^2 / x, 6x - x^2 / 5, 2x^2 - 4x / 2x,
# two cubics; f13q36 is x^2 - 2x / 8 with the area 36; the area 64/3 is new); options = the curves in the wrong order
# (-64/3), a wrong intersection (the sign of 2x not changed when moving it: 2x^2 - 4x = 0 -> 0, 2: 32/3), the parabola's
# own zeros 1, 2 taken as the limits (22/3)
Q('f12q35', U5[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'2x^{2}-6x+4', 2*x**2 - 6*x + 4), (r'2x+4', 2*x + 4)),
  [O(r'\frac{64}{3}', R(64, 3)), O(r'-\frac{64}{3}', -R(64, 3)), O(r'\frac{32}{3}', R(32, 3)), O(r'\frac{22}{3}', R(22, 3))],
  r"التقاطع: $2x^2-6x+4=2x+4 \Rightarrow 2x^2-8x=0 \Rightarrow 2x(x-4)=0$ ، أي $x=0$ و $x=4$ ، والمستقيم فوق القطع بينهما" "\n"
  r"$\displaystyle\int_{0}^{4}\left(8x-2x^2\right)dx=\left[4x^2-\frac{2x^3}{3}\right]_{0}^{4}=64-\frac{128}{3}=\frac{64}{3}$",
  truth=(lambda r_: Abs(ig((2*x + 4) - (2*x**2 - 6*x + 4), (x, r_[0], r_[1]))))(sorted(solve(Eq(2*x**2 - 6*x + 4, 2*x + 4), x))),
  figure=figure('f12q35', bare_fill([(2*x**2 - 6*x + 4, '#1f5fbf'), (2*x + 4, '#d04a1a')], (2*x + 4, 2*x**2 - 6*x + 4, 0, 4), (-1.2, 5.2), (-2.0, 14.5),
                                    labels=[(1.75, -1.7, r'$f(x)$', '#1f5fbf'), (4.3, 10.0, r'$g(x)$', '#d04a1a')]), 3.8, 3.4),
  tag='المساحة بين منحنيين'),
# [a10] E (expected; essay 2025 Q3a: 2 + sin x and y = 2 on [0, pi], washers), template 2026 #36: here the curve BELOW the
# line, 3 - 2 sin x and y = 3 over [0, pi] (the dip; limits from sin x = 0, not printed): the outer radius is the line
# (published: 1 + 2 sin x and 1 + cos x, both above their line); options = the sign of 4 sin^2 x lost when the bracket is
# subtracted (24pi + 2pi^2), (g - f)^2 instead of g^2 - f^2 (2pi^2), pi forgotten (24 - 2pi)
Q('f12q36', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'3-2\sin x', 3 - 2*sin(x)), (r'3', Integer(3))),
  [O(r'24\pi-2\pi^{2}', 24*pi - 2*pi**2), O(r'24\pi+2\pi^{2}', 24*pi + 2*pi**2), O(r'2\pi^{2}', 2*pi**2), O(r'24-2\pi', 24 - 2*pi)],
  r"$3-2\sin x=3 \Rightarrow \sin x=0$ ، فالمنطقة على $[0,\pi]$ ، والمستقيم $y=3$ هو الأبعد عن المحور: $V=\pi\displaystyle\int_0^{\pi}\left(3^2-(3-2\sin x)^2\right)dx=\pi\int_0^{\pi}(12\sin x-4\sin^2x)\,dx$" "\n"
  r"$V=\pi\big(24-2\pi\big)=24\pi-2\pi^2$",
  truth=pi*ig(9 - (3 - 2*sin(x))**2, (x, 0, pi)),
  figure=figure('f12q36', bare_area([(3 - 2*sin(x), '#1f5fbf'), (Integer(3) + 0*x, '#d04a1a')], [(Integer(3) + 0*x, 3 - 2*sin(x), 0, pi)],
                                    (-1.6, 4.9), (-0.8, 5.6), [(1.2, 0.35, r'$f(x)$', '#1f5fbf'), (3.65, 2.45, r'$g(x)$', '#d04a1a')]), 3.8, 2.8),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [e1] 2026 #37: dy/dx = 1/(sin^2 x cos^2 y), separable, power reduction on the y side; here sec x tan x/cos^2 y (pairs used:
# csc^2 x / cos^2 y (model), sec^2 x / sin^2 y, csc^2 x / sin^2 y, sec x tan x / sin^2 y, sin x / cos^2 y, sec^2 x / cos^2 y,
# csc x cot x / cos^2 y, cos x / sin^2 y (f11q37)); options = the model's grid: 1/4 vs 1/2 on sin 2y (the 1/2 of the
# integral of cos 2y forgotten) x sign of the x side (sec x vs -sec x, the integral of csc x cot x confused)
IndexQ('f12q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ هو:", (r'\frac{\sec x\tan x}{\cos^{2}y}', sec(x)*tan(x)/cos(y)**2)),
  [O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=\sec x+C', y/2 + sin(2*y)/4 - sec(x) - Cc, 'rel'), O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=-\sec x+C', y/2 + sin(2*y)/4 + sec(x) - Cc, 'rel'),
   O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=\sec x+C', y/2 + sin(2*y)/2 - sec(x) - Cc, 'rel'), O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=-\sec x+C', y/2 + sin(2*y)/2 + sec(x) - Cc, 'rel')],
  r"$\cos^2y\,dy=\sec x\tan x\,dx$ ، و $\cos^2y=\dfrac{1+\cos2y}{2}$ ، إذن $\dfrac12y+\dfrac14\sin2y=\sec x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, sec(x)*tan(x)/cos(y)**2)), tag='المعادلات التفاضلية: الحل العام'),
# ---------------- unit 6
# [v15] E (expected: showing that three points are collinear, essays 2023-2025), template 2026 #42 (AB and AC given, the unknown in AB);
# first item of a shared stem in the VP layout of 2026 #39-40 (the points given once, two items; the lead was rewritten for this pair);
# published: the unknown point beyond the other two (ratios 3 in f8q42 and 4 in f18q42) or on the other side (-2 in f21q41); here C lies
# BETWEEN A and B, AC = (1/3) AB, and the unknown is the first coordinate of C after a negative coordinate of A (AC = <n + 1, -1, 2>,
# AB = <6, -3, 6>); options = 2x2 grid: the ratio 1/3 or inverted to 3 (-1 = -3t solved as t = -3/-1: n + 1 = 18) x A's coordinate -1
# subtracted right or as +1 (n - 1 instead of n + 1)
Q('f12q38', U6[1], 'medium',
  r"قيمة $n$ التي تجعل النقاط $A,\ B,\ C$ تقع على استقامة واحدة هي:",
  [O('1', 1), O('17', 17), O('3', 3), O('19', 19)],
  r"$\overrightarrow{AB}=\langle 5-(-1),\ 2-5,\ 8-2\rangle=\langle 6,\,-3,\,6\rangle$ ، $\overrightarrow{AC}=\langle n+1,\ -1,\ 2\rangle$ ، والمطلوب $\overrightarrow{AC}=t\,\overrightarrow{AB}$" "\n"
  r"من المركبة الثانية: $-1=-3t \Rightarrow t=\frac13$ (والثالثة: $2=\frac13(6)$ ✔) ، ومن الأولى: $n+1=\frac13(6)=2 \Rightarrow n=1$",
  truth=lambda: solve(list((C38_12 - A38_12).cross(B38_12 - A38_12)), n38_12)[n38_12], tag='النقاط على استقامة واحدة',
  lead=shared(r"إذا كانت: $A(-1,\,5,\,2)$ ، $B(5,\,2,\,8)$ ، $C(n,\,4,\,4)$ ثلاث نقاط في الفضاء، حيث $n$ ثابت", 38, 39)),
# [n30-41] NEW idea (not in papers 1-10; first form f30q41): the magnitude of a scalar multiple, |k v| = |k||v| = m -> the two values of k; here
# the second item of the shared stem, v = AB formed from the given points, without n (f30q41: v given in components, |v| = 6, |kv| = 18):
# AB = <6, -3, 6>, |AB| = 9, |k AB| = 36 -> k = +-4; source: as f30q41 (the 2008 book, u6-l1, properties of the magnitude); template 2024s #15 /
# 2024 #15 (a magnitude with an unknown, the options mirrored pairs): options = +- pairs from nameable slips: 36/9 (right), the division
# inverted (9/36: +-1/4), 36 divided by |AB|^2 = 81 (+-4/9), |AB| ignored (+-36)
Q('f12q39', U6[1], 'easy',
  r"إذا كان: $|k\,\overrightarrow{AB}|=36$ ، حيث $k$ ثابت، فإنّ قِيَم $k$ هي:",
  [pair_opt(r'-4,\ 4', -4, 4), pair_opt(r'-\frac{1}{4},\ \frac{1}{4}', -R(1, 4), R(1, 4)), pair_opt(r'-\frac{4}{9},\ \frac{4}{9}', -R(4, 9), R(4, 9)),
   pair_opt(r'-36,\ 36', -36, 36)],
  r"$\overrightarrow{AB}=\langle 6,\,-3,\,6\rangle$ ، و $|\overrightarrow{AB}|=\sqrt{36+9+36}=\sqrt{81}=9$" "\n"
  r"$|k\,\overrightarrow{AB}|=|k|\,|\overrightarrow{AB}|=9|k|=36 \Rightarrow |k|=4 \Rightarrow k=4$ أو $k=-4$",
  truth=lambda: FiniteSet(*solve((k39_12*(B38_12 - A38_12)).dot(k39_12*(B38_12 - A38_12)) - 36**2, k39_12)),
  tag='المتجهات: المقدار وإيجاد ثابت (نص مشترك)'),
# [v3b] 2026r #18: parallelogram, Y on a side in a given ratio, Z on a produced side, k from the given YZ; here KLMN with
# KN = 6b, KL = 10a, LY = 5YM, NM = k MZ, YZ = 2a + b -> k = 5 (published: QY = 3YR, k = 3; EY = 4YF, k = 4; DE = 2EC,
# k = 2); options = k, 1/k (the relation read the other way), 3 (KN's coefficient 6 used for NM: 6a = k(2a)), 2 (the
# coefficient of a in YZ taken as k)
Q('f12q40', U6[1], 'hard',
  r"في الشكل الآتي $KLMN$ متوازي أضلاع. إذا كان: $\overrightarrow{KN}=6\vec{\mathbf{b}}$ ، و $\overrightarrow{KL}=10\vec{\mathbf{a}}$ ، وكان: $\overrightarrow{NM}=k\,\overrightarrow{MZ}$ ، وكانت النقطة $Y$ تقع على $\overline{LM}$ حيث: $LY=5YM$ ، و $\overrightarrow{YZ}=2\vec{\mathbf{a}}+\vec{\mathbf{b}}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('5', 5), O(r'\frac{1}{5}', R(1, 5)), O('3', 3), O('2', 2)],
  r"$\overrightarrow{YM}=\frac16\overrightarrow{LM}=\frac16(6\vec{\mathbf{b}})=\vec{\mathbf{b}}$ ، إذن $\overrightarrow{MZ}=\overrightarrow{YZ}-\overrightarrow{YM}=2\vec{\mathbf{a}}$" "\n"
  r"$\overrightarrow{NM}=\overrightarrow{KL}=10\vec{\mathbf{a}}=5(2\vec{\mathbf{a}})=5\,\overrightarrow{MZ}$ ، إذن $k=5$",
  truth=lambda: solve_k((10*va + 6*vb + 10*va/k) - (10*va + 5*vb), 2*va + vb),
  figure=figure('f12q40', poly_fig(pg40_12, [('L', 'M'), ('N', 'M'), ('M', 'Z')],
                                    [('K', 'N', r'$6\vec{\mathbf{b}}$', (-0.2, 0.18)), ('K', 'L', r'$10\vec{\mathbf{a}}$', (-0.85, 0.0))],
                                    {'K': (-0.22, 0.12), 'N': (0.1, 0.1), 'L': (-0.3, -0.3), 'M': (0.16, 0.02), 'Y': (-0.14, -0.42), 'Z': (0.14, -0.3)},
                                    thick=[('K', 'Z')]), 3.8, 2.6),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v8] 2025 #15: TN = (1/3) NM -> N (a quarter of the way); use 2 (PK = 1/3 KQ): here written the other way round as a
# vector relation, KQ = 3 PK (published: AC = 1/3 CB, PK = 1/3 KQ, TN = 1/3 NM); options = the model's grid: the ratio
# right (1/4 of PQ) or naive (1/3) x measured from P or from Q (every option an integer point)
Q('f12q41', U6[1], 'medium',
  r"إذا كانت: $P(-10,\,-3,\,5)$ ، $Q(14,\,9,\,-7)$ ، وكانت النقطة $K$ تقع على $\overline{PQ}$ بحيث $\overrightarrow{KQ}=3\overrightarrow{PK}$ ، فإنّ إحداثيات النقطة $K$ هي:",
  [pt_opt(-4, 0, 2), pt_opt(-2, 1, 1), pt_opt(8, 6, -4), pt_opt(6, 5, -3)],
  r"$PK:KQ=1:3$ ، إذن $\overrightarrow{PK}=\dfrac14\overrightarrow{PQ}=\dfrac14\langle 24,\,12,\,-12\rangle=\langle 6,\,3,\,-3\rangle$" "\n"
  r"$K=P+\overrightarrow{PK}=(-10+6,\ -3+3,\ 5-3)=(-4,\,0,\,2)$",
  truth=lambda: (lambda s_: T3(k41_12.subs(s_)))(solve(list((Q41_12 - k41_12) - 3*(k41_12 - P41_12)), list(k41_12), dict=True)[0]),
  tag='تقسيم قطعة مستقيمة بنسبة'),
# [v14a] 2026 #41: cuboid in the ministry's drawing, vertex B given; use 2: the vector between two vertices, here the
# face diagonal from A to F on the front face x = 4 (published vectors: AG and EC, both space diagonals); options = the
# order (FA) and one vertex misread each time (A read as D on the z-axis: DF; F read as G on the y-axis: AG)
Q('f12q42', U6[1], 'medium',
  r"في متوازي المستطيلات الآتي، إذا كانت إحداثيات الرأس $B$ هي: $(4,\,5,\,2)$ ، فإنّ الصورة الإحداثية للمتجه $\overrightarrow{AF}$ هي:",
  [vec_opt(0, 5, -2), vec_opt(0, -5, 2), vec_opt(4, 5, -2), vec_opt(-4, 5, -2)],
  r"من الشكل: $A(4,\,0,\,2)$ (فوق $E$ على ارتفاع $2$) ، و $F(4,\,5,\,0)$ (على المستوى $xy$ تحت $B$)" "\n"
  r"$\overrightarrow{AF}=F-A=\langle 4-4,\ 5-0,\ 0-2\rangle=\langle 0,\,5,\,-2\rangle$",
  truth=T3(V(4, 5, 0) - V(4, 0, 2)), figure=figure('f12q42', iso_box(4, 5, 2), 3.6, 3.2), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [L6] 2026r #20: the distance from P to a line when the foot F is given (the model hands F over); use 1: a surd answer,
# here one that simplifies (sqrt 18 = 3 sqrt 2; published: sqrt 29, sqrt 26, 6, 7, 3 sqrt 2/2 from fractions); options =
# |PF| or |PF|^2 x the sign slip with the negative coordinate (3 - (-1) taken as 3 - 1: sqrt 6)
Q('f12q43', U6[2], 'medium',
  r"إذا كانت $P(3,\,-1,\,5)$ نقطة غير واقعة على المستقيم $l$ ، وكانت $F(4,\,3,\,6)$ مسقط العمود من النقطة $P$ على المستقيم $l$ ، فإنّ البُعد بين النقطة $P$ والمستقيم $l$ (بوحدات الطول) هو:",
  [O(r'3\sqrt{2}', 3*sqrt(2)), O('18', 18), O(r'\sqrt{6}', sqrt(6)), O('6', 6)],
  r"$\overrightarrow{PF}=\langle 4-3,\ 3-(-1),\ 6-5\rangle=\langle 1,\,4,\,1\rangle$" "\n" r"البُعد $=|\overrightarrow{PF}|=\sqrt{1+16+1}=\sqrt{18}=3\sqrt2$",
  truth=(V(4, 3, 6) - V(3, -1, 5)).norm(), tag='بعد نقطة عن مستقيم'),
# [D1b] 2026r #19: perpendicular vectors with the parameter in several components -> a quadratic; here written with
# i, j, k (published: all in brackets): u = alpha i + 3j - 2k, v = alpha i - alpha j + 5k -> alpha^2 - 3alpha - 10 = 0 ->
# -2, 5; options = the right factor pair of 10 or the other pair (1, 10) x which root is negative
Q('f12q44', U6[3], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\alpha\hat{i}+3\hat{j}-2\hat{k}$ ، $\vec{\mathbf{v}}=\alpha\hat{i}-\alpha\hat{j}+5\hat{k}$ ، وكان المتجهان $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ متعامدين، فإنّ القيمتين المُمكنتين للثابت $\alpha$ هما:",
  [pair_opt(r'-2,\ 5', -2, 5), pair_opt(r'2,\ -5', 2, -5), pair_opt(r'-1,\ 10', -1, 10), pair_opt(r'1,\ -10', 1, -10)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=\alpha^2-3\alpha-10=0 \Rightarrow (\alpha-5)(\alpha+2)=0 \Rightarrow \alpha=-2$ أو $\alpha=5$",
  truth=lambda: FiniteSet(*solve(V(al12, 3, -2).dot(V(al12, -al12, 5)), al12)), tag='التعامد وإيجاد ثوابت'),
# [D12] E (expected; the book: the angle between two lines), template 2025 #20 (the angle from the dot product, options in
# degrees): two intersecting lines with direction vectors <1, 1, 2> and <-2, 1, -1>: cos = -3/6 = -1/2, so the vectors
# make 120 degrees and the acute angle between the lines is 60; options = 2x2 grid: the acute angle or its supplement (the
# absolute value forgotten) x cos = 1/2 read correctly or as a sine (30, 150)
Q('f12q45', U6[3], 'medium',
  r"إذا كان: $l_1:\ \vec{\mathbf{r}}=\langle 0,\,1,\,1\rangle+t\langle 1,\,1,\,2\rangle$ ، $l_2:\ \vec{\mathbf{r}}=\langle 3,\,1,\,4\rangle+s\langle -2,\,1,\,-1\rangle$ مستقيمين متقاطعين، فإنّ قياس الزاوية الحادّة بين المستقيمين $l_1$ و $l_2$ هو:",
  [O(r'60^{\circ}', 60, sym=DEG12), O(r'120^{\circ}', 120, sym=DEG12), O(r'30^{\circ}', 30, sym=DEG12), O(r'150^{\circ}', 150, sym=DEG12)],
  r"متجها الاتجاه: $\langle 1,\,1,\,2\rangle$ و $\langle -2,\,1,\,-1\rangle$ ، ضربهما القياسي $-2+1-2=-3$ ، ومقدار كل منهما $\sqrt6$" "\n"
  r"$\cos\theta=\dfrac{|-3|}{\sqrt6\times\sqrt6}=\dfrac12 \Rightarrow \theta=60^{\circ}$",
  truth=lambda: acos(Abs(d45a_12.dot(d45b_12))/(d45a_12.norm()*d45b_12.norm()))*180/pi, tag='الزاوية بين مستقيمين'),
# ---------------- unit 7
# [G4] 2026 #46: a ratio of two geometric probabilities -> E(X); use 3 of this set: the ratio given the other way round and
# p asked (f10q46 took P(X = 6)/P(X = 4) = 9/25, two apart); here three apart, P(X = 6)/P(X = 3) = (1 - p)^3 = 27/64
# (f11q46 asks E(X) from 49/36, two apart); options = the grid of f10q46: the cube root taken or forgotten (1 - p = 27/64) x p or 1 - p
# reported
Q('f12q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $\dfrac{P(X=6)}{P(X=3)}=\dfrac{27}{64}$ ، فإنّ قيمة $p$ هي:",
  [O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{37}{64}', R(37, 64)), O(r'\frac{27}{64}', R(27, 64))],
  r"$\dfrac{P(X=6)}{P(X=3)}=\dfrac{(1-p)^5p}{(1-p)^2p}=(1-p)^3=\dfrac{27}{64} \Rightarrow 1-p=\dfrac34 \Rightarrow p=\dfrac14$",
  truth=lambda: [s_ for s_ in solve(geo(pp12, 6)/geo(pp12, 3) - R(27, 64), pp12) if s_.is_real and 0 < s_ < 1][0],
  tag='التوزيع الهندسي: نسبة احتمالين والتوقع'),
# [n27-47] NEW idea (not in papers 1-10; first form f27q47): n and p read from the given formula of a binomial distribution; here the
# VARIANCE is asked (f27q47: E(X) from C(12, x)(1/4)^x(3/4)^(12 - x)), the formula in the book's order p^x (1 - p)^(n - x):
# P(X = x) = C(100, x)(0.1)^x(0.9)^(100 - x) -> n = 100, p = 0.1, Var(X) = np(1 - p) = 9 (parameters of no published binomial item);
# source: as f27q47 (the 2008 book, the binomial probability function); template 2024s #22 (the variance of a given B(n, p); options the
# model's list, as u7e5q5): Var = npq (9), E = np taken for the variance (10), sigma (3), p(1 - p) with n forgotten (0.09)
Q('f12q47', U7[1], 'easy',
  r"إذا كان $X$ متغيّرًا عشوائيًّا ذا حدّين، وكان: $P(X=x)=\binom{100}{x}(0.1)^{x}(0.9)^{100-x}$ ، حيث $x=0,\,1,\,2,\,\dots,\,100$ ، فإنّ التباين للمتغيّر العشوائي $X$ هو:",
  [O('9', 9), O('10', 10), O('3', 3), D('0.09')],
  r"صيغة توزيع ذي الحدين $P(X=x)=\binom{n}{x}p^{x}(1-p)^{n-x}$ ، فمن الصيغة المعطاة: $n=100$ ، $p=0.1$" "\n"
  r"$\text{Var}(X)=np(1-p)=100\times0.1\times0.9=9$",
  truth=(lambda P_: sum(x_**2*P_(x_) for x_ in range(101)) - sum(x_*P_(x_) for x_ in range(101))**2)(
      lambda x_: binomial(100, x_)*R(1, 10)**x_*R(9, 10)**(100 - x_)),
  tag='توزيع ذي الحدين: التوقع والتباين'),
# [n24-48] NEW idea (not in papers 1-10; first form f24q48): the value with the same standard value z in a second normal distribution; here a
# value BELOW the mean (z = -1.4; f24q48: a mark above it, z = 1.5) in a growth context, a child's height at 6 and at 9 years, N(115, 25) and
# N(132, 36): 108 cm -> z = (108 - 115)/5 = -1.4 -> 132 - 1.4(6) = 123.6 cm; source: as f24q48 (the 2008 book: the standard value
# z = (x - mu)/sigma, comparing two values); template 2024 #24 (the standard value of a given x): options = 2x2 grid: the sign of z kept or lost
# (the child placed above the mean: 140.4) x the distance from the mean scaled by the sigmas (8.4) or kept (7: 125, 139)
Q('f12q48', U7[2], 'medium',
  r"تتبع أطوال الأطفال في عمر $6$ سنوات التوزيع الطبيعي $N(115,\,25)$ ، وتتبع أطوالهم في عمر $9$ سنوات التوزيع الطبيعي $N(132,\,36)$ ، حيث الطول بالسنتيمتر. إذا كان طول طفل في عمر $6$ سنوات $108\ \text{cm}$ ، فإنّ طوله في عمر $9$ سنوات إذا حافظ على القيمة المعيارية $z$ نفسها هو:",
  [D('123.6', 'cm'), D('140.4', 'cm'), D('125', 'cm'), D('139', 'cm')],
  r"في عمر $6$ سنوات: $\sigma=\sqrt{25}=5$ ، و $z=\dfrac{108-115}{5}=-1.4$" "\n"
  r"في عمر $9$ سنوات: $\sigma=\sqrt{36}=6$ ، و $x=\mu+z\sigma=132+(-1.4)(6)=132-8.4=123.6\ \text{cm}$",
  truth=lambda: solve(Eq((x - 132)/sqrt(36), (108 - 115)/sqrt(25)), x)[0], tag='التوزيع الطبيعي: القيمة المعيارية والمقارنة'),
# [N5] 2024s #25: x from a given probability with the table; use 2 of this set, an upper-tail probability, and (as the
# model 2024s #25) x below the mean: N(32, 4), P(X > x) = 0.9332 -> P(Z < z) = 0.0668, z = -1.5 -> x = 29 (f10q50 took an
# upper tail below 0.5, x above the mean); options = the model's list: mu - z sigma, mu + z sigma (the sign of z lost),
# mu - z (sigma forgotten), mu - z sigma^2 (the variance used)
Q('f12q49', U7[2], 'medium',
  r"إذا كان: $X\sim N(32,\,4)$ ، فإنّ قيمة $x$ التي تُحقّق الاحتمال $P(X>x)=0.9332$ هي:",
  [D('29'), D('35'), D('30.5'), D('26')],
  r"$0.9332>0.5$ ، فالقيمة $x$ أقلّ من الوسط: $P(X<x)=1-0.9332=0.0668=P(Z<-1.5)$ ، إذن $z=-1.5$" "\n"
  r"$\sigma=\sqrt4=2$ ، و $x=\mu+z\sigma=32+(-1.5)(2)=29$",
  truth=lambda: 32 - 2*zclosest(R(9332, 10000), ZS12),
  lead=ztable_note([49, 50], *ZS12), group=2, tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
# [N6] 2026 #49: P(-k/c < Z < k/c) given -> k; use 1 of this set, the model's Z form with c = 4 (published c = 12, 5, 8, 20,
# 10, 6, 15, 7 and the X form) and P = 0.8904 (z = 1.6); options = c z (right), c times the neighbouring entry 1.5, the
# probability looked up directly (closest entry 0.8907: z = 1.23), c/z (the equation inverted)
Q('f12q50', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P\left(-\dfrac{k}{4}<Z<\dfrac{k}{4}\right)=0.8904$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [D('6.4'), D('6'), D('4.92'), D('2.5')],
  r"$2P\left(Z<\dfrac{k}{4}\right)-1=0.8904 \Rightarrow P\left(Z<\dfrac{k}{4}\right)=0.9452$ ، ومن الجدول $\dfrac{k}{4}=1.6$ ، إذن $k=6.4$",
  truth=lambda: 4*zclosest((1 + R(8904, 10000))/2, ZS12), tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
]
