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

sp15 = Symbol('s', positive=True)                          # item 37: the position s > 0 in ds/dt = 4/s
A38_15, C38_15 = (5, 0, 2), (0, 6, 2)                      # item 38: the two given top vertices; F = (x of A, y of C, 0)
q39_15 = {'P': (0, 0), 'Q': (1, 3), 'R': (5, 4), 'S': (7, 0)}             # item 39: a = PQ, b = QR, c = RS head to tail, d = PS
a39_15, b39_15, c39_15, d39_15 = (Matrix(q39_15['Q']) - Matrix(q39_15['P']), Matrix(q39_15['R']) - Matrix(q39_15['Q']),
                                  Matrix(q39_15['S']) - Matrix(q39_15['R']), Matrix(q39_15['S']) - Matrix(q39_15['P']))
lo35_15 = [s_ for s_ in solve(exp(x) - exp(2 - x), x) if s_.is_real][0]   # item 35: the x-intercept (x = 1), not printed
pg40_15 = plane_pts((0.0, 0.0), (0.15, 0.4), (0.45, 0.0),
                    {'E': 0, 'F': 6*vb, 'G': 4*va + 6*vb, 'H': 4*va, 'Y': 2*va + 3*vb, 'Z': 4*va - 2*vb})
DEG15 = {'circ': 1}


def vtx15(dx, dy, dz):
    """item 38: the vertices of iso_box(dx, dy, dz) by their letters (the ministry's drawing of 2026 #41)"""
    return {'O': (0, 0, 0), 'E': (dx, 0, 0), 'F': (dx, dy, 0), 'G': (0, dy, 0),
            'D': (0, 0, dz), 'A': (dx, 0, dz), 'B': (dx, dy, dz), 'C': (0, dy, dz)}


def fig_region15(f_, g_, a_, b_, xlim, ylim, labels):
    """item 36: the region bounded by the two curves and the x-axis, under the LOWER of the two curves on [a, b] (the line f
    rises from the origin, the parabola g falls to the x-axis, they meet in between), drawn as the ministry draws areas: no
    numbers on the axes except 0 at the origin"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=False)
        xs = np.linspace(xlim[0], xlim[1], 800)
        with np.errstate(all='ignore'):
            for e_, col in ((f_, '#1f5fbf'), (g_, '#d04a1a')):
                ys = np.asarray(lambdify(x, e_, 'numpy')(xs) + 0*xs, dtype=float)
                ys[(ys > ylim[1] + 1) | (ys < ylim[0] - 1)] = np.nan
                ax.plot(xs, ys, color=col, lw=1.8)
            xr = np.linspace(float(a_), float(b_), 500)
            top = np.minimum(lambdify(x, f_, 'numpy')(xr) + 0*xr, lambdify(x, g_, 'numpy')(xr) + 0*xr)
            ax.fill_between(xr, top, 0*xr, color='#9cc3ef', alpha=0.85, lw=0)
        for (tx_, ty_, s_, col) in labels:
            ax.text(tx_, ty_, s_, color=col, fontsize=11)
        ax.set_xticks([]); ax.set_yticks([])
        ax.text(-0.02*(xlim[1] - xlim[0]), -0.03*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)
    return draw


B15 = [
# ---------------- unit 5
# [n27-28] NEW idea (not in papers 1-10; first form f27q28): a multiple-angle quotient that an identity reduces before
# integrating; source: as f27q28 (old curriculum: other trig identities; semester-2 ANALYSIS section 10, source 3); template
# 2025 #1 (a trig quotient that an identity collapses): here a DIFFERENCE of two sines over the cosine of the middle angle,
# (sin 7x - sin x)/cos 4x: difference to product, sin 7x - sin x = 2cos 4x sin 3x, the whole denominator cancels and a
# single term is left, 2 sin 3x -> -(2/3)cos 3x + C (f27q28: one multiple angle over the simple angle, sin 3x / sin x =
# 1 + 2cos 2x, two terms; u5 bank: the sum (sin 3x + sin x)/sin 2x; f14q6 reduces sin 6x/(sin 5x - sin x) without
# integrating); options = 2x2 grid: the sign of the sine integral right or lost (+(2/3)cos 3x) x the chain factor 3 of
# sin 3x divided or forgotten (-2cos 3x)
Q('f15q26', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin 7x-\sin x}{\cos 4x}', (sin(7*x) - sin(x))/cos(4*x))),
  [A(r'-\frac{2}{3}\cos 3x+C', -R(2, 3)*cos(3*x)), A(r'\frac{2}{3}\cos 3x+C', R(2, 3)*cos(3*x)),
   A(r'-2\cos 3x+C', -2*cos(3*x)), A(r'2\cos 3x+C', 2*cos(3*x))],
  r"$\sin7x-\sin x=2\cos\dfrac{7x+x}{2}\sin\dfrac{7x-x}{2}=2\cos4x\sin3x$ ، إذن $\dfrac{\sin7x-\sin x}{\cos4x}=2\sin3x$" "\n"
  r"$\displaystyle\int2\sin3x\,dx=2\cdot\frac{-\cos3x}{3}+C=-\frac23\cos3x+C$",
  truth=(sin(7*x) - sin(x))/cos(4*x), tag='تكامل باستعمال تحويل المجموع إلى ضرب'),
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
# [n29-30] NEW idea (not in papers 1-10; first form f29q30): a double-angle denominator turned into a squared ratio before
# integrating; source: as f29q30 (the 2008 book, u5-l1 integrals with the double-angle identities; the old-curriculum list of
# other trig identities); template 2026 #28 (an identity first, then integrate) with the options of 2023 #2 (the integral of
# sec^2 kx or csc^2 kx): here the PLUS form, 1 + cos 2kx = 2cos^2 kx, so 6/(1 + cos 4x) = 3 sec^2 2x -> (3/2) tan 2x + C
# (f29q30: 1 - cos 6x = 2 sin^2 3x, csc^2 and cot); options = 2x2 grid: the identity right (cos^2 -> sec^2 -> tan) or
# switched with the minus form (sin^2 -> csc^2 -> -cot) x the angle halved (2x) or kept (4x: 3 sec^2 4x -> (3/4) tan 4x)
Q('f15q30', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{6}{1+\cos 4x}', 6/(1 + cos(4*x)))),
  [A(r'\frac{3}{2}\tan 2x+C', R(3, 2)*tan(2*x)), A(r'-\frac{3}{2}\cot 2x+C', -R(3, 2)*cot(2*x)),
   A(r'\frac{3}{4}\tan 4x+C', R(3, 4)*tan(4*x)), A(r'-\frac{3}{4}\cot 4x+C', -R(3, 4)*cot(4*x))],
  r"$1+\cos4x=2\cos^22x$ ، إذن $\dfrac{6}{1+\cos4x}=\dfrac{6}{2\cos^22x}=3\sec^22x$" "\n"
  r"$\displaystyle\int3\sec^22x\,dx=3\cdot\frac{\tan2x}{2}+C=\frac32\tan2x+C$",
  truth=6/(1 + cos(4*x)), tag='تكامل باستعمال متطابقات ضعف الزاوية'),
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
# [n25-36] NEW idea (not in papers 1-10; first form f25q36): the region bounded by two curves AND the x-axis, whose upper
# boundary changes where the curves meet, so the area is split there; source: as f25q36 (2008 book u5-l5, area of a region
# bounded by several curves, and the essays' area between curves); template 2025 #3 (an area read from a figure without
# numbers, the limits from the formulas): here a rising LINE and a falling PARABOLA, 3x and 4 - x^2, meeting at x = 1
# (x^2 + 3x - 4 = 0, the root -4 outside the region), the parabola reaching the x-axis at x = 2 (f25q36: the root curve
# sqrt x and the line 2 - x); area = int_0^1 3x + int_1^2 (4 - x^2) = 3/2 + 5/3 = 19/6; options = list as f25q36: the
# right area, the region between the curves (the integral of (4 - x^2) - 3x on [0, 1] = 13/6), the parabola only on [0, 2]
# (16/3), the line only on [0, 1] (3/2)
Q('f15q36', U5[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة المحصورة بين المنحنيين والمحور $x$ (بالوحدات المربعة) هي:", (r'3x', 3*x), (r'4-x^{2}', 4 - x**2)),
  [O(r'\frac{19}{6}', R(19, 6)), O(r'\frac{13}{6}', R(13, 6)), O(r'\frac{16}{3}', R(16, 3)), O(r'\frac{3}{2}', R(3, 2))],
  r"التقاطع: $3x=4-x^2 \Rightarrow x^2+3x-4=0 \Rightarrow (x+4)(x-1)=0$ ، و $x=1$ هو الحلّ في المنطقة ، و $g(x)=0$ عند $x=2$" "\n"
  r"المساحة $=\displaystyle\int_0^1 3x\,dx+\int_1^2\left(4-x^2\right)dx=\frac32+\left(\frac{16}{3}-\frac{11}{3}\right)=\frac32+\frac53=\frac{19}{6}$",
  truth=(lambda m_, e_: ig(3*x, (x, 0, m_)) + ig(4 - x**2, (x, m_, e_)))(
      [r_ for r_ in solve(Eq(3*x, 4 - x**2), x) if r_ > 0][0], [r_ for r_ in solve(4 - x**2, x) if r_ > 0][0]),
  figure=figure('f15q36', fig_region15(3*x, 4 - x**2, 0, 2, (-0.45, 2.6), (-0.45, 4.6),
                                       [(1.55, 4.15, r'$f(x)$', '#1f5fbf'), (1.95, 1.0, r'$g(x)$', '#d04a1a')]), 3.6, 2.9),
  tag='المساحة تحت منحنى من الشكل'),
# [n21-37] NEW idea (not in papers 1-10; first form f21q37): a separable differential equation in a motion context, the
# velocity given through the position; source: as f21q37 (old-curriculum candidates, semester-2 ANALYSIS section 10,
# sources 3); template 2026r #12 (separable, through a point): here a velocity INVERSELY proportional to the position,
# ds/dt = 4/s (f21q37: 2 sqrt s, a root), the start given in words (1 m) -> s ds = 4 dt -> s^2/2 = 4t + 1/2 -> s^2 = 8t + 1,
# s(6) = 7; options = 2x2 grid: the integral of s right (s^2/2) or with the half lost (s^2 = 4t + 1: 5) x the square root
# taken at the end or s^2 given as the position (49, 25)
Q('f15q37', U5[6], 'medium',
  r"يتحرّك جُسيم في مسار مستقيم، وتتناسب سرعته عكسيًّا مع موقعه، بحيث: $\dfrac{ds}{dt}=\dfrac{4}{s}$ ، حيث $s>0$ موقع الجُسيم بالأمتار بعد $t$ ثانية. إذا كان الموقع الابتدائي للجُسيم $1\ \text{m}$ ، فإنّ موقعه بعد $6$ ثوانٍ هو:",
  [O('7', 7, units='m'), O('49', 49, units='m'), O('5', 5, units='m'), O('25', 25, units='m')],
  r"بفصل المتغيّرات: $s\,ds=4\,dt \Rightarrow \dfrac{s^2}{2}=4t+C$ ، و $s(0)=1$: $\dfrac12=0+C \Rightarrow C=\dfrac12$" "\n"
  r"$s^2=8t+1$ ، و $s(6)=\sqrt{49}=7\ \text{m}$",
  truth=lambda: (lambda L_, R_: solve(L_ - (R_.subs(t, 6) + L_.subs(sp15, 1) - R_.subs(t, 0)), sp15)[0])(
      integrate(sp15, sp15), integrate(4 + 0*t, t)),
  tag='المعادلات التفاضلية: تطبيق على الحركة'),
# ---------------- unit 6
# [v14b] 2023 #14: the coordinates of one labelled vertex read from the ministry's drawing; published: the vertex above the
# x-axis end of a cube (the model), the one above the y-axis end (n10q19), the top front vertex with the edge lengths
# written on the edges (f10q42), C from the far vertex B (f27q40); here TWO top vertices are given, A(5, 0, 2) above the
# x-axis end and C(0, 6, 2) above the y-axis end (the ministry's drawing of 2026 #41, a new box 5 x 6 x 2), and the bottom
# vertex F is asked: its x from A, its y from C, on the floor (5, 6, 0); options = other readings: B(5, 6, 2) (the height
# of the given vertices kept: the vertex above F), A + C = (5, 6, 4) (the two position vectors added), (6, 5, 0) (x and y
# swapped)
Q('f15q38', U6[1], 'easy',
  r"في الشكل الآتي متوازي مستطيلات أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. إذا كانت إحداثيات الرأسين $A$ و $C$ هي $(5,\,0,\,2)$ و $(0,\,6,\,2)$ على الترتيب، فإنّ إحداثيات الرأس $F$ هي:",
  [pt_opt(5, 6, 0), pt_opt(5, 6, 2), pt_opt(5, 6, 4), pt_opt(6, 5, 0)],
  r"الرأس $A$ فوق الرأس $E$ ، فطول الحرف $OE=5$ (على المحور $x$) ، والارتفاع $OD=2$ ؛ والرأس $C$ فوق الرأس $G$ ، فطول الحرف $OG=6$ (على المحور $y$)" "\n"
  r"الرأس $F$ في المستوى $xy$ (على الأرضية) مقابل نقطة الأصل: $F(5,\,6,\,0)$",
  truth=Tuple(*vtx15(A38_15[0], C38_15[1], A38_15[2])['F']),
  figure=figure('f15q38', iso_box(A38_15[0], C38_15[1], A38_15[2]), 3.4, 3.2), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [v13] 2023s #16: arrows around a figure -> a geometric relation; published: three arrows in a closed loop (n6q21), two
# paths between the same two corners of a quadrilateral asking which relation is right (f10q41), two arrows leaving one
# corner of a triangle (f11q41); here three arrows head to tail along three sides of a quadrilateral and the fourth arrow d
# straight from the first tail to the last head (a + b + c = d), and ONE arrow is asked in terms of the others: c = d - a - b;
# options = 2x2 grid: c read in its direction or reversed (a + b - d) x d on the same side as a + b (right) or the four
# arrows taken as a closed loop (a + b + c + d = 0: c = -a - b - d)
IndexQ('f15q39', U6[1], 'easy',
  r"معتمدًا على الشكل الآتي الذي يُمثّل كلًّا من المتجهات $\vec{\mathbf{a}},\ \vec{\mathbf{b}},\ \vec{\mathbf{c}},\ \vec{\mathbf{d}}$ ، فإنّ المتجه $\vec{\mathbf{c}}$ يساوي:",
  [T(r"$\vec{\mathbf{d}}-\vec{\mathbf{a}}-\vec{\mathbf{b}}$", T3(c39_15 - (d39_15 - a39_15 - b39_15))),
   T(r"$\vec{\mathbf{a}}+\vec{\mathbf{b}}-\vec{\mathbf{d}}$", T3(c39_15 - (a39_15 + b39_15 - d39_15))),
   T(r"$-\vec{\mathbf{a}}-\vec{\mathbf{b}}-\vec{\mathbf{d}}$", T3(c39_15 - (-a39_15 - b39_15 - d39_15))),
   T(r"$\vec{\mathbf{a}}+\vec{\mathbf{b}}+\vec{\mathbf{d}}$", T3(c39_15 - (a39_15 + b39_15 + d39_15)))],
  r"الأسهم $\vec{\mathbf{a}}$ ثم $\vec{\mathbf{b}}$ ثم $\vec{\mathbf{c}}$ (رأس كلّ سهم عند ذيل الذي يليه) تبدأ من ذيل $\vec{\mathbf{d}}$ وتنتهي عند رأسه، إذن $\vec{\mathbf{a}}+\vec{\mathbf{b}}+\vec{\mathbf{c}}=\vec{\mathbf{d}}$" "\n"
  r"$\vec{\mathbf{c}}=\vec{\mathbf{d}}-\vec{\mathbf{a}}-\vec{\mathbf{b}}$",
  truth=lambda vals: only(vals, lambda r_: all(c_ == 0 for c_ in r_)),
  figure=figure('f15q39', loop_fig(q39_15, [('P', 'Q', r'$\vec{\mathbf{a}}$', (-0.45, 0.05)), ('Q', 'R', r'$\vec{\mathbf{b}}$', (0, 0.42)),
                                            ('R', 'S', r'$\vec{\mathbf{c}}$', (0.45, 0.1)), ('P', 'S', r'$\vec{\mathbf{d}}$', (0, -0.55))]), 3.4, 2.4),
  tag='المتجهات: الجمع الهندسي من الشكل'),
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
# [n26-43] NEW idea (not in papers 1-10; first form f26q43): two PARALLEL lines with unknowns in a direction vector -> the
# constants; source: as f26q43 (the 2008 book, lines in space: parallel lines have parallel direction vectors); template
# 2026 #42 (parallel vectors -> a constant, one component gives the multiple, the model's multiple a fraction, 3/4): here
# BOTH unknowns in the direction vector of the second line, <a, 1, b> = k<6, -2, -4>, the multiple a negative fraction from
# the middle components, k = -1/2 -> a = -3, b = 2, and a - b asked (f26q43: one unknown in each line, k = -2, a + b);
# options = 2x2 grid: the sign of k right or lost (k = 1/2: a = 3, b = -2) x k right or inverted (the ratio taken the other
# way: k = -2, a = -12, b = 8)
Q('f15q43', U6[2], 'medium',
  r"إذا كان المستقيمان: $\vec{\mathbf{r}}_1=\langle 0,\,3,\,-5\rangle+t\langle 6,\,-2,\,-4\rangle$ و $\vec{\mathbf{r}}_2=\langle 4,\,-1,\,0\rangle+s\langle a,\,1,\,b\rangle$ متوازيين، فإنّ قيمة $a-b$ هي:",
  [O('-5', -5), O('5', 5), O('-20', -20), O('20', 20)],
  r"المستقيمان متوازيان، إذن متجها اتجاههما متوازيان: $\langle a,\,1,\,b\rangle=k\langle 6,\,-2,\,-4\rangle$" "\n"
  r"من المركبة الثانية: $1=-2k \Rightarrow k=-\dfrac12$ ، ثم $a=6k=-3$ ، و $b=-4k=2$" "\n"
  r"$a-b=-3-2=-5$",
  truth=lambda: (lambda s_: s_[a] - s_[b])(solve(list(V(a, 1, b).cross(V(6, -2, -4))), [a, b], dict=True)[0]),
  tag='توازي مستقيمين وإيجاد ثوابت'),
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
# [n22-50] NEW idea (not in papers 1-10; first form f22q50): mu and sigma from two given tail percentages, two equations
# mu + z sigma = x; source: as f22q50 (the essays of 2023-2025, "mu and sigma from two tails", and the unit bank's idea
# u7e3q11); template 2023s #24 / 2024 #23 (the empirical rule with the curve figure and the note, no table): here the two
# tails are read from the empirical-rule figure, not from a table (f22q50: 30.85 % and 6.68 % with the table), and sigma
# is asked (f22q50 asked mu): repair times of mobile phones, 2.5 % under 22 min -> mu - 2 sigma = 22, 16 % over 34 min ->
# mu + sigma = 34 -> 3 sigma = 12, sigma = 4 (mu = 30); options = list: the right sigma, both values taken as mu -+ sigma
# (6), both taken as mu -+ 2 sigma (the symmetric 2.5 % habit: 3), the gap 34 - 22 taken as one sigma (the sign of the
# lower z lost: 2 sigma - sigma = 12)
Q('f15q48', U7[2], 'medium',
  r"تتوزّع الأزمنة التي يستغرقها إصلاح الهواتف المحمولة في أحد مراكز الصيانة توزيعًا طبيعيًّا. إذا كان إصلاح $2.5\%$ من الهواتف يستغرق أقلّ من $22\ \text{min}$ ، وإصلاح $16\%$ منها يستغرق أكثر من $34\ \text{min}$ ، فإنّ الانحراف المعياري لأزمنة الإصلاح هو:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O('4', 4, units='min'), O('6', 6, units='min'), O('3', 3, units='min'), O('12', 12, units='min')],
  r"$2.5\%=2.35\%+0.15\%$ ، أي المساحة على يسار $\mu-2\sigma$ ، إذن $\mu-2\sigma=22$" "\n"
  r"$16\%=13.5\%+2.35\%+0.15\%$ ، أي المساحة على يمين $\mu+\sigma$ ، إذن $\mu+\sigma=34$" "\n"
  r"بالطرح: $3\sigma=12 \Rightarrow \sigma=4\ \text{min}$ (و $\mu=30\ \text{min}$)",
  truth=lambda: (lambda z1_, z2_: solve([a + z1_*b - 22, a + z2_*b - 34], [a, b])[b])(
      [k_ for k_ in range(-3, 0) if R(1, 2) - emp(k_, 0) == R(25, 1000)][0],
      [k_ for k_ in range(1, 4) if R(1, 2) - emp(0, k_) == R(16, 100)][0]),
  figure=figure('f15q48', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: إيجاد الوسط والانحراف'),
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
