"""Full-year mock paper 25, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
(or [n25-<item>] for an idea no item of papers 1-20 uses) and names its model: 2026 = the 2008-generation paper (items 26-50);
2026r = repeaters paper 2; 2023-2025 = paper 2 (s = supplementary); E = expected (a 2008-book skill the ministry has not asked
yet), written with a ministry template and no harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, ode_ok_rel
from fy_helpers import *
from qb import axes_style
import numpy as np

k25b = Symbol('k')
VT27_25 = [(0, 0), (2, 4), (3, 4), (5, 0), (6, -2), (8, -2)]   # item 27: 12 m above the t-axis on [0, 5], 5 m below on [5, 8]
D27_25 = pw_integral(VT27_25, 2, 8)                            # the asked part [2, 8]: 8 - 5 = 3 (right)
y25b = Symbol('y')                                             # item 37: the y of the relations ln|y| = ...


def fig_tent25():
    """item 28 (2024 #4 drawing, the other way up): the inverted V of 7 - |x - 5| (arms of slope 1, top (5, 7)) on a grid
    covering [1, 9] x [0, 7], arrowheads on both arms, nothing shaded; the limits of the integral are only in the stem"""
    def draw(fig, ax):
        axes_style(ax, (-0.7, 10.4), (-0.6, 8.0), grid=True)
        ax.set_xticks(range(1, 11)); ax.set_yticks(range(1, 8))
        xs = np.linspace(0.4, 9.6, 401)
        ys = 7 - np.abs(xs - 5)
        ax.plot(xs, ys, color='#1f5fbf', lw=2)
        for i_, j_ in ((6, 0), (-7, -1)):
            ax.annotate('', xy=(xs[j_], ys[j_]), xytext=(xs[i_], ys[i_]),
                        arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.4, mutation_scale=12))
        ax.text(7.4, 5.4, r'$f(x)$', color='#1f5fbf', fontsize=12)
    return draw


def fig_region25(f_, g_, a_, m_, b_, xlim, ylim, labels):
    """item 36: the region under f on [a, m] and under g on [m, b] (bounded by the two curves and the x-axis; the lower of
    the two curves is the upper boundary, m is where they meet), drawn as the
    ministry draws areas: no numbers on the axes except 0 at the origin"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=False)
        xs = np.linspace(xlim[0], xlim[1], 800)
        with np.errstate(all='ignore'):
            for e_, col in ((f_, '#1f5fbf'), (g_, '#d04a1a')):
                ys = np.asarray(lambdify(x, e_, 'numpy')(xs + 0j) + 0*xs, dtype=complex)
                ys = np.where(np.abs(ys.imag) < 1e-12, ys.real, np.nan)
                ys[(ys > ylim[1] + 1) | (ys < ylim[0] - 1)] = np.nan
                ax.plot(xs, ys, color=col, lw=1.8)
            xr = np.linspace(float(a_), float(b_), 500)
            top = np.minimum(np.real(lambdify(x, f_, 'numpy')(xr + 0j) + 0*xr), np.real(lambdify(x, g_, 'numpy')(xr + 0j) + 0*xr))
            ax.fill_between(xr, top, 0*xr, color='#9cc3ef', alpha=0.85, lw=0)
        for (tx_, ty_, s_, col) in labels:
            ax.text(tx_, ty_, s_, color=col, fontsize=11)
        ax.set_xticks([]); ax.set_yticks([])
        ax.text(-0.02*(xlim[1] - xlim[0]), -0.03*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)
    return draw


B25_1 = [
# ---------------- unit 5
# [n26-30] NEW idea (not in papers 1-10; first form f26q30; another form in f13q30): the square of a trigonometric sum or difference expanded first (sin^2 + cos^2 = 1, and
# 2 sin cos = the sine of the double angle), then integrated; source: 2008 book, lesson 1 exercises (integrals after an identity); template 2024s #2
# (an integrand turned into a double angle first): here the sum of the angles 2x, so 2 sin 2x cos 2x = sin 4x, definite over [0, pi/8], where
# -(1/4) cos 4x runs from -1/4 to 0 (u5e4q2: (sin x + cos x)^2 indefinite; f13q30: (cos 3x - sin 3x)^2 indefinite); the end pi/8 keeps the double
# angle necessary (on [0, pi/4] sin 2x and sin 4x have the same integral, 1/2); options = list of the same kind: the right value, the middle term
# 2 sin 2x cos 2x lost ((a + b)^2 read as a^2 + b^2: pi/8), the chain factor 1/4 lost (pi/8 + 1), the sign of the antiderivative of sin 4x
# slipped (pi/8 - 1/4)
Q('f25q26', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{8}}«0»\,dx$ هي:", (r'(\sin 2x+\cos 2x)^{2}', (sin(2*x) + cos(2*x))**2)),
  [O(r'\frac{\pi}{8}+\frac{1}{4}', pi/8 + R(1, 4)), O(r'\frac{\pi}{8}', pi/8), O(r'\frac{\pi}{8}+1', pi/8 + 1), O(r'\frac{\pi}{8}-\frac{1}{4}', pi/8 - R(1, 4))],
  r"$(\sin 2x+\cos 2x)^2=\sin^{2}2x+\cos^{2}2x+2\sin 2x\cos 2x=1+\sin4x$" "\n"
  r"$\displaystyle\int_0^{\frac\pi8}(1+\sin4x)\,dx=\left[x-\frac14\cos4x\right]_0^{\frac\pi8}=\left(\frac\pi8-0\right)-\left(0-\frac14\right)=\frac\pi8+\frac14$",
  truth=ig((sin(2*x) + cos(2*x))**2, (x, 0, pi/8)), tag='تكامل باستعمال متطابقات ضعف الزاوية'),
# [v3] 2025 #11: displacement from a v-t graph answered with its direction; published and used: always the whole interval
# of the graph (f4q30, f8q30, f14q29, f19q30); here another question on the same object, the displacement in a PART of the
# drawn interval, [2, 8] of [0, 8] (the graph starts at rest, 4 m/s on [2, 3], through the axis at t = 5, -2 m/s on
# [6, 8]: 8 m above the axis and 5 m below inside [2, 8]; the whole interval would give 7 m); options = the model's grid:
# displacement 3 vs distance 13 x right/left
IndexQ('f25q27', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة $[0,\,8]$ ، فإنّ إزاحة الجسم في الفترة الزمنية $[2,\,8]$ هي:",
  [T(r"$3\ \text{m}$ إلى اليمين", (3, 1)), T(r"$3\ \text{m}$ إلى اليسار", (3, -1)),
   T(r"$13\ \text{m}$ إلى اليمين", (13, 1)), T(r"$13\ \text{m}$ إلى اليسار", (13, -1))],
  r"فوق محور $t$ في $[2,\,5]$: شبه منحرف قاعدتاه $3$ و $1$ وارتفاعه $4$: $\frac12(3+1)(4)=8$" "\n"
  r"تحت المحور في $[5,\,8]$: شبه منحرف قاعدتاه $3$ و $2$ وارتفاعه $2$: $\frac12(3+2)(2)=5$" "\n"
  r"الإزاحة $=8-5=3$ ، موجبة، إذن $3\ \text{m}$ إلى اليمين",
  truth=lambda vals: only(vals, lambda v_: v_ == (abs(D27_25), sign(D27_25))),
  figure=figure('f25q27', vt5(VT27_25, 8, -2, 4), 4.2, 3.0), tag='الحركة من منحنى السرعة–الزمن'),
# [b2] 2024 #4: integral from 0 to 4 of |x - 2| + 1 read from its graph (two triangles and a rectangle); used: the upright V's |x - 3| + 2
# on [0, 6] (f1q27, legs of 3) and |x + 1| + 2 on [-3, 1] (u5e13q3), and the steep |2x - 8| + 1 on [2, 6] (f11q30); here an INVERTED V
# (a tent) on a grid, f(x) = 7 - |x - 5| on [1, 9], symmetric about its top (5, 7), legs of 4 (a size no V or tent uses; [1, 9] keeps the
# left arm clear of the y-axis labels): the rectangle 8 x 3 under the two ends and ONE triangle on it (base 8, height 4) -> 24 + 16 = 40;
# options = list of the same kind: the right value, the absolute value dropped (7 - (x - 5) = 12 - x: 56, also the whole 8 x 7 rectangle),
# the graph read as an upright V (the two corner triangles 8 + 8 added to the 8 x 7 rectangle: 72), the rectangle under the ends only (24)
Q('f25q28', U5[1], 'medium',
  F(r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى الاقتران: $f(x)=«0»$ ، فإنّ قيمة $\displaystyle\int_{1}^{9}f(x)\,dx$ هي:", (r'7-\left|x-5\right|', 7 - Abs(x - 5))),
  [O('40', 40), O('56', 56), O('72', 72), O('24', 24)],
  r"المنطقة تحت المنحنى من $1$ إلى $9$: مستطيل ارتفاعه $f(1)=f(9)=3$ ومساحته $8\times3=24$ ، وفوقه مثلث قاعدته $8$ وارتفاعه $7-3=4$ ومساحته $\frac12\times8\times4=16$" "\n"
  r"$\displaystyle\int_1^9f(x)\,dx=24+16=40$",
  truth=num(Integral(7 - Abs(x - 5), (x, 1, 9))),
  figure=figure('f25q28', fig_tent25(), 3.9, 3.3), tag='التكامل المحدود: القيمة المطلقة'),
# [n25-29] NEW (not in papers 1-10; another form in f20q27): the double-angle identity read backwards to cancel a denominator, 1 - cos 2x = 2 sin^2 x,
# so (1 - cos 2x)/sin x = 2 sin x; source: 2008 book u5-l1 (integrals with an identity first) and old-curriculum trig
# identities; template 2026 #28 (sin^2 x by power reduction, the same identity used the other way; papers 1-20 use it only
# to reduce a power, i1, or 1/(sin^2 x cos^2 x) = 4 csc^2 2x, i5); options = 2x2 grid: the sign of the integral of sin
# (-cos x, slipped to +cos x) x the 2 of 2 sin^2 x kept or lost (1 - cos 2x taken as sin^2 x)
Q('f25q29', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{1-\cos 2x}{\sin x}', (1 - cos(2*x))/sin(x))),
  [A(r'-2\cos x+C', -2*cos(x)), A(r'2\cos x+C', 2*cos(x)), A(r'-\cos x+C', -cos(x)), A(r'\cos x+C', cos(x))],
  r"$1-\cos2x=2\sin^2x$ ، إذن $\dfrac{1-\cos2x}{\sin x}=\dfrac{2\sin^2x}{\sin x}=2\sin x$" "\n"
  r"$\displaystyle\int2\sin x\,dx=-2\cos x+C$",
  truth=(1 - cos(2*x))/sin(x), tag='تكامل باستعمال متطابقات ضعف الزاوية'),
# [n25-30] NEW (not in papers 1-10; another form in f19q30): a hidden power, e^(3 ln x) = e^(ln x^3) = x^3, before a definite integral; source: 2008
# book u5-l1 exercises (simplify with the laws of exponents and logarithms before integrating; papers 1-20 simplify only by
# factoring, identities or exponent laws on a^x); template 2023 #1 (a definite integral of an exponential on a short
# interval); options = 2x2 grid: e^(3 ln x) = x^3 or slipped to 3x (the 3 taken out of the exponent: 3 e^(ln x)) x the
# lower-limit value subtracted or forgotten
Q('f25q30', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{1}^{2}«0»\,dx$ هي:", (r'e^{3\ln x}', exp(3*log(x)))),
  [O(r'\frac{15}{4}', R(15, 4)), O(r'\frac{9}{2}', R(9, 2)), O('4', 4), O('6', 6)],
  r"$e^{3\ln x}=e^{\ln x^3}=x^3$ لكلّ $x>0$" "\n"
  r"$\displaystyle\int_1^2x^3\,dx=\left[\frac{x^4}{4}\right]_1^2=4-\frac14=\frac{15}{4}$",
  truth=ig(exp(3*log(x)), (x, 1, 2)), tag='التكامل بعد التبسيط'),
# [d2] 2024 #8: the integral from 0 to 1 of 20x(1 - x)^3 by u = 1 - x (dx = -du flips the limits, the leftover x = 1 - u);
# published and used: integer powers only (20x(1 - x)^3, 12x(1 - x)^3, 10x(1 - x)^4 (f7q32), 12x(1 - x)^5, 28x(1 - x)^6
# (f15q32), 5x(2 - x)^3); here another function family, a root: 15x sqrt(1 - x) = 15(1 - u) u^(1/2) on the model's [0, 1]
# (no item writes a root of c - x); options = the model's grid: sign (dx = -du with the limits not handled) x x = 1 - u or
# 1 + u (2/3 + 2/5: 16)
Q('f25q31', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'15x\sqrt{1-x}', 15*x*sqrt(1 - x))),
  [O('4', 4), O('-4', -4), O('16', 16), O('-16', -16)],
  r"$u=1-x \Rightarrow du=-dx$ ، و $x=1-u$ ، والحدود: $x=0\to u=1$ ، $x=1\to u=0$" "\n"
  r"$\displaystyle\int_1^0 15(1-u)u^{\frac12}(-du)=15\int_0^1\left(u^{\frac12}-u^{\frac32}\right)du=15\left(\frac23-\frac25\right)=15\cdot\frac{4}{15}=4$",
  truth=ig(15*x*sqrt(1 - x), (x, 0, 1)), tag='التكامل المحدود بالتعويض'),
# [r4] 2023s #8: a power of a trig function times sin 2x (sin 2x = 2 sin x cos x, then a substitution); published and used:
# integer powers, indefinite (sin^2 x, sin^3 x, sin^4 x, cos^2 x, cos^3 x, cos^5 x); here a root, sqrt(cos x) sin 2x =
# 2 cos^(3/2) x sin x, definite on [0, pi/2] (u from 1 to 0); options = the grid of f14q32: the sign (du = -sin x dx
# forgotten) x the 2 of sin 2x kept or forgotten
Q('f25q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{2}}«0»\,dx$ هي:", (r'\sin 2x\,\sqrt{\cos x}', sin(2*x)*sqrt(cos(x)))),
  [O(r'\frac{4}{5}', R(4, 5)), O(r'-\frac{4}{5}', -R(4, 5)), O(r'\frac{2}{5}', R(2, 5)), O(r'-\frac{2}{5}', -R(2, 5))],
  r"$\sin2x\sqrt{\cos x}=2\sin x\cos x\cdot\cos^{\frac12}x=2\cos^{\frac32}x\,\sin x$ ، و $u=\cos x \Rightarrow du=-\sin x\,dx$" "\n"
  r"الحدود: $x=0\to u=1$ ، $x=\frac{\pi}{2}\to u=0$: $\displaystyle\int_1^0 2u^{\frac32}(-du)=2\int_0^1u^{\frac32}du=2\cdot\frac25=\frac45$",
  truth=ig(sin(2*x)*sqrt(cos(x)), (x, 0, pi/2)), tag='التكامل المحدود بالتعويض'),
# [f2] 2026r #7 / 2024s #11 / 2025s #10: two distinct linear factors; published and used: monic factors only (1 - x, c - x,
# x(x - c), (x - 1)(x + 5), (x - 2)(x + 5), (x - 4)(x + 4)); here a non-monic factor, (6x + 3)/(2x^2 + x - 1) =
# 4/(2x - 1) + 1/(x + 1), so the chain factor 1/2 of the integral of 1/(2x - 1) enters; options = 2x2 grid: the 1/2 used
# (2 ln|2x - 1|) or forgotten (4 ln|2x - 1|) x B right or with a sign slip at x = -1
Q('f25q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{6x+3}{2x^{2}+x-1}', (6*x + 3)/(2*x**2 + x - 1))),
  [A(r'2\ln\left|2x-1\right|+\ln\left|x+1\right|+C', 2*log(2*x - 1) + log(x + 1)),
   A(r'4\ln\left|2x-1\right|+\ln\left|x+1\right|+C', 4*log(2*x - 1) + log(x + 1)),
   A(r'2\ln\left|2x-1\right|-\ln\left|x+1\right|+C', 2*log(2*x - 1) - log(x + 1)),
   A(r'4\ln\left|2x-1\right|-\ln\left|x+1\right|+C', 4*log(2*x - 1) - log(x + 1))],
  r"$2x^2+x-1=(2x-1)(x+1)$ ، و $\dfrac{6x+3}{(2x-1)(x+1)}=\dfrac{A}{2x-1}+\dfrac{B}{x+1}$: عند $x=\frac12$: $A=\dfrac{6}{\frac32}=4$ ، وعند $x=-1$: $B=\dfrac{-3}{-3}=1$" "\n"
  r"$\displaystyle\int\left(\frac{4}{2x-1}+\frac{1}{x+1}\right)dx=4\cdot\frac12\ln|2x-1|+\ln|x+1|+C=2\ln|2x-1|+\ln|x+1|+C$",
  truth=(6*x + 3)/(2*x**2 + x - 1), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h6] 2023 #11: the integral from 0 to 1 of x 4^x by parts; published and used: x a^x with a = 2, 3, 4, 5, 10 and x e^(4x),
# all increasing; here a negative exponent, x 2^(-x) (v = -2^(-x)/ln 2: the chain factor -1 enters v and the second
# integral); options = the signs of the two terms of 1/(2 (ln 2)^2) - 1/(2 ln 2), as 2026 #34's grid: the -1 of v lost
# (v = 2^(-x)/ln 2: the boundary term changes sign, in the second term the slip comes twice and cancels) x the sign of
# the second part
Q('f25q34', U5[4], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'x\,2^{-x}', x*2**(-x))),
  [O(r'\frac{1-\ln 2}{2(\ln 2)^{2}}', (1 - log(2))/(2*log(2)**2)), O(r'\frac{1+\ln 2}{2(\ln 2)^{2}}', (1 + log(2))/(2*log(2)**2)),
   O(r'-\frac{1+\ln 2}{2(\ln 2)^{2}}', -(1 + log(2))/(2*log(2)**2)), O(r'\frac{\ln 2-1}{2(\ln 2)^{2}}', (log(2) - 1)/(2*log(2)**2))],
  r"بالأجزاء: $u=x$ ، $dv=2^{-x}dx \Rightarrow du=dx$ ، $v=-\dfrac{2^{-x}}{\ln2}$" "\n"
  r"$\displaystyle\int_0^1x\,2^{-x}dx=\left[-\frac{x\,2^{-x}}{\ln2}\right]_0^1+\frac{1}{\ln2}\int_0^12^{-x}dx=-\frac{1}{2\ln2}+\frac{1}{\ln2}\left[-\frac{2^{-x}}{\ln2}\right]_0^1=-\frac{1}{2\ln2}+\frac{1}{2(\ln2)^2}=\frac{1-\ln2}{2(\ln2)^2}$",
  truth=integrate(x*2**(-x), (x, 0, 1)), tag='التكامل المحدود بالأجزاء'),
# [a2] 2024s #8: the area under k/(x + 3) on [0, 9] equals ln 16 -> k (the rule printed on the figure only); published and
# used: k/(x + c) with a monic denominator (x + 1, 2, 3, 4, 5, 6, 8, 9, 16); here a chain factor in the denominator,
# k/(2x + 1) on [0, 4] and ln 243 -> (k/2) ln 9 = k ln 3 = 5 ln 3 (the lower limit gives ln 1 = 0, so the chain factor is
# the trap); options = k and its reciprocal (the ratio of the logarithms inverted) x the 1/2 of the chain factor used or
# forgotten (k ln 9 = ln 243: 5/2)
Q('f25q35', U5[5], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كانت مساحة المنطقة المُظلَّلة تساوي $«0»$ وحدة مربعة، فإنّ قيمة الثابت $k$ هي:", (r'\ln 243', log(243))),
  [O('5', 5), O(r'\frac{1}{5}', R(1, 5)), O(r'\frac{5}{2}', R(5, 2)), O(r'\frac{2}{5}', R(2, 5))],
  r"$\displaystyle\int_0^{4}\frac{k}{2x+1}dx=\frac k2\big[\ln(2x+1)\big]_0^{4}=\frac k2(\ln9-\ln1)=\frac k2\ln9=k\ln3$" "\n"
  r"$k\ln3=\ln243=5\ln3 \Rightarrow k=5$",
  truth=lambda: solve(ig(k25b/(2*x + 1), (x, 0, 4)) - log(243), k25b)[0],
  figure=figure('f25q35', shaded(5/(2*x + 1), 0, 4, (-0.35, 5.3), (-0.3, 5.8), {0: '$0$', 4: '$4$'}, (1.2, 3.4, r'$f(x)=\frac{k}{2x+1}$')), 3.8, 2.8),
  tag='المساحة: إيجاد ثابت'),
# [n25-36] NEW (not in papers 1-10; another form in f15q36): the region bounded by two curves AND the x-axis, whose upper boundary changes where the
# curves meet, so the area is split there: under sqrt x on [0, 1] and under 2 - x on [1, 2]; source: 2008 book u5-l5
# (area of a region bounded by several curves) and the essays' area between curves; template 2025 #3 (an area read from a
# figure without numbers, the limits from the formulas); papers 1-20 shade only the region BETWEEN two curves (a7, a8) or
# under one curve; options = list: the right area 7/6, the region between the curves (the 2025 essay habit: the integral
# of (2 - x) - sqrt x on [0, 1] = 5/6), the curve sqrt x only (2/3), the line only on [0, 2] (the whole triangle: 2)
Q('f25q36', U5[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة المحصورة بين المنحنيين والمحور $x$ (بالوحدات المربعة) هي:", (r'\sqrt{x}', sqrt(x)), (r'2-x', 2 - x)),
  [O(r'\frac{7}{6}', R(7, 6)), O(r'\frac{5}{6}', R(5, 6)), O(r'\frac{2}{3}', R(2, 3)), O('2', 2)],
  r"التقاطع: $\sqrt x=2-x \Rightarrow x=(2-x)^2 \Rightarrow x^2-5x+4=0$ ، و $x=1$ هو الحلّ المقبول ($x=4$ يجعل $2-x<0$) ، و $g(x)=0$ عند $x=2$" "\n"
  r"المساحة $=\displaystyle\int_0^1\sqrt x\,dx+\int_1^2(2-x)\,dx=\frac23+\frac12=\frac76$",
  truth=(lambda m_: ig(sqrt(x), (x, 0, m_)) + ig(2 - x, (x, m_, solve(2 - x, x)[0])))([r_ for r_ in solve(Eq(sqrt(x), 2 - x), x)][0]),
  figure=figure('f25q36', fig_region25(sqrt(x), 2 - x, 0, 1, 2, (-0.45, 2.9), (-0.45, 2.3),
                                       [(1.55, 1.42, r'$f(x)$', '#1f5fbf'), (0.55, 1.95, r'$g(x)$', '#d04a1a')]), 3.6, 2.9),
  tag='المساحة تحت منحنى من الشكل'),
# [e4] 2026r #12: dy/dx = y + 2xy through (1, 1) -> ln|y| = x + x^2 - 2; used: y - 6xy at (-1, 1), 3x^2 y - y at (2, 1), and in the banks
# 2y - 2xy, 4xy - y, xy + 3y, every point with y = 1 (the constant from ln 1 = 0); here the point (0, e), so ln e = 1 gives the constant at once:
# dy/dx = 2xy - 3y -> ln|y| = x^2 - 3x + 1; options = 2x2 grid: the sign of the 3x term (the minus of -3y kept or lost) x the constant ln e = 1
# or e itself (the point's y used without its logarithm)
IndexQ('f25q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(0,\,e)$ هو:", (r'2xy-3y', 2*x*y25b - 3*y25b)),
  [O(r'\ln|y|=x^{2}-3x+1', log(y25b) - (x**2 - 3*x + 1), 'rel'), O(r'\ln|y|=x^{2}+3x+1', log(y25b) - (x**2 + 3*x + 1), 'rel'),
   O(r'\ln|y|=x^{2}-3x+e', log(y25b) - (x**2 - 3*x + E), 'rel'), O(r'\ln|y|=x^{2}+3x+e', log(y25b) - (x**2 + 3*x + E), 'rel')],
  r"$\dfrac{dy}{dx}=y(2x-3) \Rightarrow \displaystyle\int\frac{dy}{y}=\int(2x-3)\,dx \Rightarrow \ln|y|=x^2-3x+C$" "\n"
  r"عند $(0,\,e)$: $\ln e=0-0+C \Rightarrow C=1$ ، إذن $\ln|y|=x^2-3x+1$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, 2*x*y25b - 3*y25b, 0, E)), tag='المعادلات التفاضلية: الحل الخاص'),
]
