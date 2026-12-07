"""Full-year mock paper 30, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from u5_helpers import ode_ok_rel
from fy_helpers import *

kp30 = Symbol('k', positive=True)

def fig_vol30(f_, lo, hi, xend, xlim, ylim, line_label, f_label, left):
    """f30q36: vol_fig of fy_helpers plus the arch of f over `left`, drawn but not shaded (sqrt(x^3 - x) is real on [-1, 0] too)"""
    base = vol_fig(f_, lo, hi, xend, xlim, ylim, line_label, f_label)

    def draw(fig, ax):
        import numpy as np
        from sympy import lambdify
        base(fig, ax)
        ff = lambdify(x, f_, 'numpy')
        xs = np.linspace(float(left[0]), float(left[1]), 300)
        ax.plot(xs, np.real(ff(xs + 0j)), color='#1f5fbf', lw=1.8)
    return draw


B30_1 = [
# ---------------- unit 5
# [o6] E (expected: the antiderivative definition, old curriculum 2023o #2, 2022 #1, 2021s #1: differentiate a given
# indefinite integral), template 2026 #29; published: x ln x - x -> f(x) (f1q30), x^2 sin x -> f(pi) (f13q30), x e^(2x) -> f(1)
# (all products); here a QUOTIENT, the integral of f = e^x / x + C -> f(2) = e^2/4 (the quotient rule); options = 2x2 grid:
# the numerator of the quotient rule in the right order (x - 1) or reversed (1 - x) x the denominator squared (x^2) or not
# (x: also F(2) itself)
Q('f30q26', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int f(x)\,dx=«0»+C$ ، فإنّ قيمة $f(2)$ هي:", (r'\frac{e^{x}}{x}', exp(x)/x)),
  [O(r'\frac{e^{2}}{4}', E**2/4), O(r'-\frac{e^{2}}{4}', -E**2/4), O(r'\frac{e^{2}}{2}', E**2/2), O(r'-\frac{e^{2}}{2}', -E**2/2)],
  r"$f(x)=\left(\dfrac{e^x}{x}\right)'=\dfrac{x\,e^x-e^x\cdot1}{x^2}=\dfrac{e^x(x-1)}{x^2}$" "\n"
  r"$f(2)=\dfrac{e^2(2-1)}{4}=\dfrac{e^2}{4}$",
  truth=diff(exp(x)/x, x).subs(x, 2), tag='الاقتران من تكامله غير المحدود'),
# [x5] 2024s #1: definite integral of (1/a)^(kx + b) (a base below 1); published: (1/2)^(3x - 3), (1/3)^(2x - 2) on [0, 1],
# (1/4)^(x - 1) on [-1, 1] (f5q26), (1/3)^(x - 1) on [0, 2] (f12q26), effective bases 1/4, 1/9, 1/8 in the unit exams (all unit
# fractions, the exponent vanishing at the upper limit or inside); here a base that is NOT a unit fraction, (2/3)^(x + 1) on
# [-1, 0], the exponent vanishing at the LOWER limit (so the lower limit gives 1/ln(2/3), not 0); options = the model's grid:
# the sign of ln(2/3) = -ln(3/2) kept or lost x the lower limit subtracted or forgotten
Q('f30q27', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{-1}^{0}«0»\,dx$ هي:", (r'\left(\frac{2}{3}\right)^{x+1}', R(2, 3)**(x + 1))),
  [O(r'\frac{1}{3\ln\frac{3}{2}}', 1/(3*log(R(3, 2)))), O(r'-\frac{1}{3\ln\frac{3}{2}}', -1/(3*log(R(3, 2)))),
   O(r'-\frac{2}{3\ln\frac{3}{2}}', -2/(3*log(R(3, 2)))), O(r'\frac{2}{3\ln\frac{3}{2}}', 2/(3*log(R(3, 2))))],
  r"$\displaystyle\int_{-1}^{0}\left(\frac23\right)^{x+1}dx=\left[\frac{\left(\frac23\right)^{x+1}}{\ln\frac23}\right]_{-1}^{0}=\frac{\frac23-1}{\ln\frac23}=\frac{-\frac13}{-\ln\frac32}=\frac{1}{3\ln\frac32}$",
  truth=ig(R(2, 3)**(x + 1), (x, -1, 0)), tag='التكامل المحدود للاقتران الأسي'),
# [b4] 2025s #2: |linear| over the same linear with the opposite sign, on an interval where the sign is fixed (a constant integrand); published
# and used: |2x - 3|/(3 - 2x), |4x - 7|/(7 - 4x), |5 - 2x|/(2x - 5), |2 - x|/(2 - x), (x - 6)/|6 - x|, always the constant +1 or -1; here the
# |linear| is TWICE the denominator, |2x - 10|/(5 - x) on [-1, 3] (2x - 10 < 0 there, so |2x - 10| = 10 - 2x = 2(5 - x)): the constant 2 -> 8;
# options = 2x2 grid: the sign (|2x - 10| opened as 2x - 10) x the factor 2 kept or lost (|2x - 10| read as |x - 5|, the familiar +-1)
Q('f30q28', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{-1}^{3}«0»\,dx$ هي:", (r'\frac{|2x-10|}{5-x}', Abs(2*x - 10)/(5 - x))),
  [O('8', 8), O('-8', -8), O('4', 4), O('-4', -4)],
  r"على الفترة $[-1,\,3]$: $2x-10\le-4<0$ ، إذن $|2x-10|=10-2x=2(5-x)$ ، والمقدار المكامَل يساوي $2$" "\n"
  r"$\displaystyle\int_{-1}^{3}2\,dx=2\big(3-(-1)\big)=8$",
  truth=num(Integral(Abs(2*x - 10)/(5 - x), (x, -1, 3))), tag='التكامل المحدود: القيمة المطلقة'),
# [p1] 2024s #6: P' = -0.42 e^(-0.06t), P(0) = 548 -> P(t); published contexts: electric cars, a dam's water, chlorine in a
# pool, planted trees (papers 5, 7, 17, 19), a town's population, a water plant, fish (unit exams), always asking the rule
# P(t) from the initial value; here another question on the same object: the NET CHANGE over the first 10 years as the
# definite integral of the rate (no initial value needed), in a context no item uses (the value of an investment, in
# thousands of dinars): the integral from 0 to 10 of 0.6e^(0.1t) = 6(e - 1); options = the model's grid: the division by 0.1
# done (6) or forgotten (0.6) x the lower limit e^0 = 1 subtracted or forgotten
Q('f30q29', U5[1], 'medium',
  F(r"تزداد قيمة استثمار $V(t)$ (بآلاف الدنانير) بمعدّل $\dfrac{dV}{dt}=«0»$ ، حيث $t$ الزمن بالسنوات منذ بدء الاستثمار. فإنّ الزيادة في قيمة الاستثمار (بآلاف الدنانير) خلال السنوات العشر الأولى هي:", (r'0.6e^{0.1t}', R(3, 5)*exp(t/10))),
  [O(r'6(e-1)', 6*(E - 1)), O(r'6e', 6*E), O(r'0.6(e-1)', R(3, 5)*(E - 1)), O(r'0.6e', R(3, 5)*E)],
  r"الزيادة خلال الفترة $[0,\,10]$ هي التكامل المحدود لمعدّل التغيّر:" "\n"
  r"$\displaystyle\int_0^{10}0.6e^{0.1t}\,dt=\left[\frac{0.6}{0.1}e^{0.1t}\right]_0^{10}=6e^{1}-6e^{0}=6(e-1)$",
  truth=ig(R(3, 5)*exp(t/10), (t, 0, 10)), tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [t5] 2023 #3: the integral of cot(-x) = ln|csc x| + C (the factor -1 of the inner, the answer written through csc);
# published: cot(-2x) (f10q26), tan(-4x) (f20q27), tan(-x) (u5e17q1), all with a whole chain factor; here a FRACTIONAL one,
# cot(-x/3) = -cot(x/3) -> -3 ln|sin(x/3)| = 3 ln|csc(x/3)| + C; options = 2x2 grid: the sign (the -1 of the inner ignored)
# x dividing by the chain factor 1/3 (factor 3) or multiplying by it (factor 1/3)
Q('f30q30', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cot\left(-\frac{x}{3}\right)', cot(-x/3))),
  [A(r'3\ln\left|\csc\frac{x}{3}\right|+C', 3*log(csc(x/3))), A(r'-3\ln\left|\csc\frac{x}{3}\right|+C', -3*log(csc(x/3))),
   A(r'\frac{1}{3}\ln\left|\csc\frac{x}{3}\right|+C', log(csc(x/3))/3), A(r'-\frac{1}{3}\ln\left|\csc\frac{x}{3}\right|+C', -log(csc(x/3))/3)],
  r"$\cot\left(-\dfrac x3\right)=-\cot\dfrac x3$ ، و $\displaystyle\int\cot\frac x3\,dx=3\ln\left|\sin\frac x3\right|+C$" "\n"
  r"إذن $\displaystyle\int\cot\left(-\frac x3\right)dx=-3\ln\left|\sin\frac x3\right|+C=3\ln\left|\csc\frac x3\right|+C$",
  truth=cot(-x/3), tag='تكامل الاقترانات المثلثية'),
# [q3] 2025s #8: (x^2 - 2x + 1)^3/x^8 = (1 - 1/x)^6/x^2, u = 1 - 1/x; published: (x - 1)^2 with k = 3, (x + 1)^2 with k = 2 and
# 4, (2x - 1)^2 with k = 3 (f5q31), (3x + 1)^2 with k = 2 (f11q32), all giving u = c +- 1/x with du = +-dx/x^2 (no constant
# factor); here the square of x + 2, (x^2 + 4x + 4)^2/x^6 = (1 + 2/x)^4/x^2, so u = 1 + 2/x and du = -2 dx/x^2 (a chain factor
# -2 the model does not have) -> -(1/10)(1 + 2/x)^5; options = 2x2 grid: the sign of du kept or lost x the 2 of du divided
# (1/10) or multiplied (2/5)
Q('f30q31', U5[2], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{(x^{2}+4x+4)^{2}}{x^{6}}', (x**2 + 4*x + 4)**2/x**6)),
  [A(r'-\frac{1}{10}\left(1+\frac{2}{x}\right)^{5}+C', -(1 + 2/x)**5/10), A(r'\frac{1}{10}\left(1+\frac{2}{x}\right)^{5}+C', (1 + 2/x)**5/10),
   A(r'-\frac{2}{5}\left(1+\frac{2}{x}\right)^{5}+C', -R(2, 5)*(1 + 2/x)**5), A(r'\frac{2}{5}\left(1+\frac{2}{x}\right)^{5}+C', R(2, 5)*(1 + 2/x)**5)],
  r"$\dfrac{(x^2+4x+4)^2}{x^6}=\dfrac{(x+2)^4}{x^4}\cdot\dfrac{1}{x^2}=\left(1+\dfrac2x\right)^4\dfrac{1}{x^2}$ ، و $u=1+\dfrac2x \Rightarrow du=-\dfrac{2}{x^2}\,dx$" "\n"
  r"$\displaystyle\int u^4\left(-\frac12\right)du=-\frac{u^5}{10}+C=-\frac{1}{10}\left(1+\frac2x\right)^5+C$",
  truth=(x**2 + 4*x + 4)**2/x**6, tag='التكامل بالتعويض بعد التبسيط'),
# [n30-32] NEW (not in papers 1-10; another form in f11q32): a trig function of ln x over x by u = ln x (the composite inner is ln x, the outer a
# cosine, not a power); source: book u5-l2 (substitution, f(g(x)) g'(x)); template 2023 #7 ((ln x)^n / x, u = ln x); here
# cos(3 ln x)/x -> (1/3) sin(3 ln x) + C (u = 3 ln x, du = 3 dx/x); options = the grid of 2023s #2 / 2026 #26: the sign of the
# antiderivative of cos (sin right or -sin) x the chain factor 3 divided (1/3) or multiplied (3)
Q('f30q32', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\cos(3\ln x)}{x}', cos(3*log(x))/x)),
  [A(r'\frac{1}{3}\sin(3\ln x)+C', sin(3*log(x))/3), A(r'-\frac{1}{3}\sin(3\ln x)+C', -sin(3*log(x))/3),
   A(r'3\sin(3\ln x)+C', 3*sin(3*log(x))), A(r'-3\sin(3\ln x)+C', -3*sin(3*log(x)))],
  r"$u=3\ln x \Rightarrow du=\dfrac{3}{x}\,dx$ ، أي $\dfrac{dx}{x}=\dfrac13\,du$" "\n"
  r"$\displaystyle\int\frac{\cos(3\ln x)}{x}\,dx=\frac13\int\cos u\,du=\frac13\sin u+C=\frac13\sin(3\ln x)+C$",
  truth=cos(3*log(x))/x, tag='التكامل بالتعويض: اقترانات مثلثية'),
# [f3] 2025 #10: 1/(x^2 (x - 1)), a repeated linear factor; published: x^2 (x - c) and x (x - c)^2 (one factor always x), and
# in papers 21-30 (x - 1)^2 (x + 1) and x^2 (x - c) forms; here the repeated factor ALONE, (2x + 5)/(x + 2)^2 =
# 2/(x + 2) + 1/(x + 2)^2 (no second factor: B by the cover-up at x = -2, A from the coefficients of x); options = 2x2 grid:
# A and B in place or swapped x the integral of (x + 2)^(-2) right (-1/(x + 2)) or with its sign lost
Q('f30q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2x+5}{(x+2)^{2}}', (2*x + 5)/(x + 2)**2)),
  [A(r'2\ln\left|x+2\right|-\frac{1}{x+2}+C', 2*log(x + 2) - 1/(x + 2)), A(r'2\ln\left|x+2\right|+\frac{1}{x+2}+C', 2*log(x + 2) + 1/(x + 2)),
   A(r'\ln\left|x+2\right|-\frac{2}{x+2}+C', log(x + 2) - 2/(x + 2)), A(r'\ln\left|x+2\right|+\frac{2}{x+2}+C', log(x + 2) + 2/(x + 2))],
  r"$\dfrac{2x+5}{(x+2)^2}=\dfrac{A}{x+2}+\dfrac{B}{(x+2)^2} \Rightarrow 2x+5=A(x+2)+B$ ، عند $x=-2$: $B=1$ ، ومعاملا $x$: $A=2$" "\n"
  r"$\displaystyle\int\left(\frac{2}{x+2}+(x+2)^{-2}\right)dx=2\ln|x+2|-\frac{1}{x+2}+C$",
  truth=(2*x + 5)/(x + 2)**2, tag='التكامل بالكسور الجزئية: عامل مكرر'),
# [h2] 2023 #9: k x^n ln x by parts; published: x ln x, 9x^2 ln x, 8x^3 ln x, 5x^4 ln x, 12x^5 ln x (f2q34), x^(-1/2) ln x
# (f20q34); here a root in the NUMERATOR, 9 sqrt(x) ln x = 9x^(1/2) ln x (v = 6x^(3/2), the second integral 6x^(1/2) -> 4x^(3/2));
# options = a grid the published uses do not have: the sign of the second term x the 1/x of du kept or forgotten in the
# second integral (6x^(3/2) integrated: (12/5) x^(5/2))
Q('f30q34', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'9\sqrt{x}\ln x', 9*sqrt(x)*log(x))),
  [A(r'6x^{\frac{3}{2}}\ln x-4x^{\frac{3}{2}}+C', 6*x**R(3, 2)*log(x) - 4*x**R(3, 2)), A(r'6x^{\frac{3}{2}}\ln x+4x^{\frac{3}{2}}+C', 6*x**R(3, 2)*log(x) + 4*x**R(3, 2)),
   A(r'6x^{\frac{3}{2}}\ln x-\frac{12}{5}x^{\frac{5}{2}}+C', 6*x**R(3, 2)*log(x) - R(12, 5)*x**R(5, 2)),
   A(r'6x^{\frac{3}{2}}\ln x+\frac{12}{5}x^{\frac{5}{2}}+C', 6*x**R(3, 2)*log(x) + R(12, 5)*x**R(5, 2))],
  r"بالأجزاء: $u=\ln x$ ، $dv=9x^{\frac12}dx \Rightarrow du=\dfrac1x\,dx$ ، $v=9\cdot\dfrac{x^{\frac32}}{\frac32}=6x^{\frac32}$" "\n"
  r"$\displaystyle\int9\sqrt x\ln x\,dx=6x^{\frac32}\ln x-\int6x^{\frac32}\cdot\frac1x\,dx=6x^{\frac32}\ln x-\int6x^{\frac12}dx=6x^{\frac32}\ln x-4x^{\frac32}+C$",
  truth=9*sqrt(x)*log(x), tag='التكامل بالأجزاء'),
# [n30-35] NEW (not in papers 1-10; another form in f14q35): the coefficient of a curve found from the area between two curves; source: 2008 book
# u5-l5 (the area between two curves) with the stem of 2026 #35 (a constant from a given area, limits given, as in the model;
# papers 1-20 find only a limit of k/x or the coefficient of k/(x + c) under ONE curve); here y = x above y = kx^2 between
# x = 0 and x = 1/2: 1/8 - k/24 = 1/24 -> k = 2; options = 2x2 grid: the upper curve right (x - kx^2) or reversed
# (k/24 - 1/8 = 1/24: k = 4) x the 1/2 of the power rule in the integral of x kept or lost (1/4 - k/24: k = 5; both: 7)
# (the region is named 'under the line and above the curve': with 'between the line, the curve and x = 0, x = 1/2' alone
# k = 1 + sqrt5 would also give 1/24, the curves crossing inside the interval)
Q('f30q35', U5[5], 'medium',
  r"إذا كانت مساحة المنطقة الواقعة تحت المستقيم $y=x$ وفوق منحنى الاقتران $y=kx^{2}$ بين المستقيمين: $x=0\ ,\ x=\frac{1}{2}$ تساوي $\dfrac{1}{24}$ وحدة مربعة، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('2', 2), O('4', 4), O('5', 5), O('7', 7)],
  r"على $\left[0,\,\frac12\right]$ المستقيم أعلى: $\displaystyle\int_0^{\frac12}\left(x-kx^2\right)dx=\left[\frac{x^2}{2}-\frac{kx^3}{3}\right]_0^{\frac12}=\frac18-\frac{k}{24}$" "\n"
  r"$\dfrac18-\dfrac{k}{24}=\dfrac{1}{24} \Rightarrow \dfrac{k}{24}=\dfrac{2}{24} \Rightarrow k=2$",
  truth=lambda: [r_ for r_ in solve(ig(x - kp30*x**2, (x, 0, R(1, 2))) - R(1, 24), kp30) if r_ > 0][0], tag='المساحة بين منحنيين'),
# [a6] 2026 #36: volume of sqrt(ln x) up to x = e^2, the lower limit 1 (ln x = 0) not printed; published and used f^2: ln x, x^n ln x, x e^x,
# (x - 1)e^x, x sin x, x - 1/x, 1/x - 1/x^2, (x - 1)/x^2, x ln x - 2x, e^(2x) - 1, ln x / x, (x + 1) ln x, e^x - e^(2 - x), 1 - 1/x (all with ln
# or e); here a POLYNOMIAL under the root, f = sqrt(x^3 - x) up to the line x = 2, the lower limit 1 from x^3 - x = x(x - 1)(x + 1) = 0 (the zero
# where the shaded region starts, right of the origin; the figure draws the arch over [-1, 0] unshaded), a direct integral; options = 2x2 grid: the lower-limit value 1/4 - 1/2 = -1/4 subtracted
# or dropped x pi kept or forgotten
Q('f30q36', U5[5], 'medium',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=2$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{x^{3}-x}', sqrt(x**3 - x))),
  [O(r'\frac{9\pi}{4}', 9*pi/4), O(r'2\pi', 2*pi), O(r'\frac{9}{4}', R(9, 4)), O('2', 2)],
  r"حدّ التكامل السفلي: $x^3-x=x(x-1)(x+1)=0$ ، والمنطقة المُظلَّلة تبدأ يمين نقطة الأصل، إذن $x=1$" "\n"
  r"$V=\pi\displaystyle\int_1^2\left(x^3-x\right)dx=\pi\left[\frac{x^4}{4}-\frac{x^2}{2}\right]_1^2=\pi\left((4-2)-\left(\frac14-\frac12\right)\right)=\frac{9\pi}{4}$",
  truth=pi*ig(x**3 - x, (x, [s_ for s_ in solve(x**3 - x, x) if s_ > 0][0], 2)),
  figure=figure('f30q36', fig_vol30(sqrt(x**3 - x), 1, 2, 2.2, (-1.3, 2.6), (-0.35, 3.6), r'$x=2$', (1.05, 1.9), (-1, 0)), 4.3, 2.8),
  tag='الحجوم الدورانية من الشكل'),
# [n30-37] NEW (not in papers 1-10; another form in f11q37): a particular solution written explicitly as a root, its sign chosen by the given point
# (y0 < 0); source: book u5-l6 (separable equations, the particular solution); template 2024 #11 (dy/dx = x^m/y^n, separated
# variables: papers 6 and 14 ask only the general solution) with the point of 2026r #12; here dy/dx = 4x/y through (0, -3):
# y^2 = 4x^2 + 9, y = -sqrt(4x^2 + 9); options = 2x2 grid: the sign of the root (the point's y = -3 ignored) x the 1/2 of the
# integral of 4x kept (4x^2) or lost (8x^2)
IndexQ('f30q37', U5[6], 'hard',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(0,\,-3)$ هو:", (r'\frac{4x}{y}', 4*x/y)),
  [O(r'y=-\sqrt{4x^{2}+9}', -sqrt(4*x**2 + 9), 'eq'), O(r'y=\sqrt{4x^{2}+9}', sqrt(4*x**2 + 9), 'eq'),
   O(r'y=-\sqrt{8x^{2}+9}', -sqrt(8*x**2 + 9), 'eq'), O(r'y=\sqrt{8x^{2}+9}', sqrt(8*x**2 + 9), 'eq')],
  r"$y\,dy=4x\,dx \Rightarrow \dfrac{y^2}{2}=2x^2+C_1 \Rightarrow y^2=4x^2+C$ ، وعند $(0,\,-3)$: $9=0+C \Rightarrow C=9$" "\n"
  r"$y^2=4x^2+9$ ، والنقطة فيها $y=-3<0$ ، إذن $y=-\sqrt{4x^2+9}$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, 4*x/y, 0, -3)), tag='المعادلات التفاضلية: الحل الخاص'),
]
