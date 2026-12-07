"""Full-year mock paper 16, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap16 = Symbol('a', positive=True)                                  # item 35
uu16 = Symbol('u', nonnegative=True)                               # item 32: u = x + 4
DEG16 = {'circ': 1}                                                # item 45: options in degrees
vt16 = [(0, 2), (1, 2), (3, -2), (5, -2), (7, 2)]                  # item 29: forward, backward for 2 s, forward again
L43_16 = ((4, -1, -2), (2, 1, -3))                                 # item 43: the line l (a point of it and its direction)
ZS16 = (R(1, 2), R(61, 100), R(3, 4), 1, R(11, 10), R(3, 2))       # the one table of items 49-50


def tri_fig16(fig, ax):
    """item 40: triangle OKL, the vectors a = OK and b = OL drawn with their heads at K and L (as the ministry draws
    2024 #14), M the midpoint of KL and the asked segment OM dashed"""
    ax.axis('off'); ax.set_aspect('equal')
    O_, K_, L_ = np.array([0.0, 0.0]), np.array([4.6, 0.0]), np.array([3.0, 2.7])
    M_ = (K_ + L_)/2
    ax.plot([K_[0], L_[0]], [K_[1], L_[1]], color='#1f5fbf', lw=1.6)
    for end in (K_, L_):
        ax.annotate('', xy=end, xytext=O_, arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.8, mutation_scale=16,
                                                           shrinkA=0, shrinkB=0))
    ax.plot([O_[0], M_[0]], [O_[1], M_[1]], color='#d04a1a', lw=1.4, ls='--')
    ax.text(2.15, -0.55, r'$\vec{\mathbf{a}}$', fontsize=15, color='#1f5fbf')
    ax.text(1.0, 1.55, r'$\vec{\mathbf{b}}$', fontsize=15, color='#1f5fbf')
    for nm, p_, off in (('O', O_, (-0.38, -0.12)), ('K', K_, (0.14, -0.12)), ('L', L_, (-0.1, 0.18)), ('M', M_, (0.16, -0.02))):
        ax.plot(*p_, 'o', color='#222', ms=3.5)
        ax.text(p_[0] + off[0], p_[1] + off[1], f'${nm}$', fontsize=14)
    ax.set_xlim(-0.6, 5.2); ax.set_ylim(-0.8, 3.1)


B16 = [
# ---------------- unit 5
# [t4] 2024 #1: integral of 3^(-x) + sin(-x); here 10^(-x) - sin(-x) (a base and a sign no sibling has: 6^(-x) + sin(-x),
# 2^(-x) + cos(-x), 5^(-x) - cos(-x)); options = the model's grid: the inner -1 used or forgotten in both terms x ln a in
# the denominator or missing
Q('f16q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'10^{-x}-\sin(-x)', 10**(-x) - sin(-x))),
  [A(r'-\frac{10^{-x}}{\ln 10}-\cos x+C', -10**(-x)/log(10) - cos(x)), A(r'\frac{10^{-x}}{\ln 10}+\cos x+C', 10**(-x)/log(10) + cos(x)),
   A(r'-10^{-x}-\cos x+C', -10**(-x) - cos(x)), A(r'10^{-x}+\cos x+C', 10**(-x) + cos(x))],
  r"$\displaystyle\int10^{-x}dx=\frac{10^{-x}}{-\ln10}$ ، و $\displaystyle\int-\sin(-x)\,dx=\int\sin x\,dx=-\cos x$" "\n"
  r"الناتج: $-\dfrac{10^{-x}}{\ln10}-\cos x+C$",
  truth=10**(-x) - sin(-x), tag='تكامل الاقتران الأسي'),
# [b5] 2023s #4: definite integral of a piecewise function across its break; here the cube of a linear piece first,
# (1 - 2x)^3 for x < 0, and 6x - 3x^2 for x >= 0, on [-1, 2] (the break at 0; published: squares and (5 - 2x)^3, breaks
# at 1 and 2); options = list: the right total, the first piece only (10), the second piece only (4), the chain-factor
# sign slip in the cube piece (divided by +2: -10 + 4 = -6)
Q('f16q27', U5[1], 'medium',
  r"إذا كان: $f(x)=\begin{cases}(1-2x)^{3}, & x<0\\ 6x-3x^{2}, & x\ge0\end{cases}$ ، فإنّ قيمة $\displaystyle\int_{-1}^{2}f(x)\,dx$ تساوي:",
  [O('14', 14), O('10', 10), O('4', 4), O('-6', -6)],
  r"$\displaystyle\int_{-1}^{0}(1-2x)^3dx=\left[-\frac{(1-2x)^4}{8}\right]_{-1}^{0}=-\frac18+\frac{81}{8}=10$" "\n"
  r"$\displaystyle\int_0^2(6x-3x^2)\,dx=\Big[3x^2-x^3\Big]_0^2=12-8=4$ ، والمجموع $10+4=14$",
  truth=ig((1 - 2*x)**3, (x, -1, 0)) + ig(6*x - 3*x**2, (x, 0, 2)), tag='التكامل المحدود: اقتران متعدد القاعدة'),
# [c3] 2023s #5: f'(x) = e^x + e^(-x) through (0, -1) -> f; here e^x + 4e^(-x) through (0, 1) (published: 4e^x - 3e^(-x),
# e^x - e^(-x), 2e^x + 3e^(-x)); options = sign of the e^(-x) term (-4e^(-x) right, +4e^(-x) when the division by the
# inner -1 is forgotten) x sign of the constant (each row's own working gives +4 or -4)
Q('f16q28', U5[1], 'easy',
  F(r"إذا كان: $f'(x)=«0»$ يُمثّل ميل المماس لمنحنى الاقتران $f$ ، وكان منحنى الاقتران يمرّ بالنقطة $(0,\,1)$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'e^{x}+4e^{-x}', exp(x) + 4*exp(-x))),
  [O(r'f(x)=e^{x}-4e^{-x}+4', exp(x) - 4*exp(-x) + 4, 'eq'), O(r'f(x)=e^{x}-4e^{-x}-4', exp(x) - 4*exp(-x) - 4, 'eq'),
   O(r'f(x)=e^{x}+4e^{-x}-4', exp(x) + 4*exp(-x) - 4, 'eq'), O(r'f(x)=e^{x}+4e^{-x}+4', exp(x) + 4*exp(-x) + 4, 'eq')],
  r"$f(x)=\displaystyle\int\left(e^x+4e^{-x}\right)dx=e^x-4e^{-x}+C$" "\n"
  r"$f(0)=1-4+C=1 \Rightarrow C=4$ ، إذن $f(x)=e^x-4e^{-x}+4$",
  truth=(lambda F_: F_ + 1 - F_.subs(x, 0))(ig(exp(x) + 4*exp(-x), x)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [v1] 2023 #12: v-t graph and the start -> the final position; use 2 of this set, a new shape: forward at 2 m/s, a
# straight fall through the axis at t = 2 to -2 m/s, backward at 2 m/s for 2 s, then a straight rise through the axis at
# t = 6 back to 2 m/s (areas +2 +1 -1 -4 -1 +1: displacement -2, distance 10), start x = 6; options = displacement or
# distance x start added or not (4, -2, 16, 10)
Q('f16q29', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة المتجهة – الزمن لجُسيم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,7]$. إذا بدأ الجُسيم حركته من $x=6$ عندما $t=0$ ، فإنّ الموقع النهائي للجُسيم هو:",
  [O('4', 4, units='m'), O('-2', -2, units='m'), O('16', 16, units='m'), O('10', 10, units='m')],
  r"الإزاحة: $(2+1+1)-(1+4+1)=-2\ \text{m}$ (المساحة فوق المحور ناقص المساحة تحته)، والموقع النهائي: $6+(-2)=4\ \text{m}$",
  truth=6 + pw_integral(vt16, 0, 7), figure=figure('f16q29', vt5(vt16, 7, -2, 2), 4.0, 3.0), tag='الحركة من منحنى السرعة–الزمن'),
# [m2] 2024 #6 / 2023 #6: displacement = the integral of v on an interval ending at a special angle; here v = 10 cos 5t on
# [0, pi/6]: the inner factor MULTIPLIES t (published: 2cos(t/3), 3cos(t/4), 4cos(t/5), 6sin(t/3), all with t divided), so the
# antiderivative is (10/5) sin 5t and the end angle 5pi/6 lies in the 2nd quadrant (sin = 1/2, the reference angle pi/6); v changes
# sign at pi/10 as in the model, and the displacement needs no split; options = sign (the integral of cos taken as -sin) x the
# special value (sin 5pi/6 = 1/2 or the cosine -sqrt3/2 read instead)
Q('f16q30', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»$ ، حيث $v$ السرعة بالمتر لكل ثانية، و $t$ الزمن بالثواني. إنّ إزاحة الجُسيم بالأمتار في الفترة $\left[0,\,\frac{\pi}{6}\right]$ هي:", (r'10\cos 5t', 10*cos(5*t))),
  [O('1', 1), O('-1', -1), O(r'-\sqrt{3}', -sqrt(3)), O(r'\sqrt{3}', sqrt(3))],
  r"الإزاحة: $\displaystyle\int_0^{\frac{\pi}{6}}10\cos5t\,dt=\left[2\sin5t\right]_0^{\frac{\pi}{6}}=2\sin\frac{5\pi}{6}-2\sin0=2\times\frac12=1$",
  truth=ig(10*cos(5*t), (t, 0, pi/6)), tag='الحركة: الإزاحة من السرعة'),
# [r1] 2026 #32: sin^2 3x/cos^4 3x = tan^2 3x sec^2 3x; here sin^3(x/3)/cos^5(x/3) = tan^3(x/3) sec^2(x/3) (u = tan(x/3);
# published (power, k) = (4, 3), (2, 1/2), (2, 4), (3, 2) and the cot form (2, 2)); options = the model's grid: coefficient
# 3/4 (divided by the chain factor 1/3 and the power 4) or 1/12 (multiplied by the chain factor) x tan vs sec
Q('f16q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin^{3}\frac{x}{3}}{\cos^{5}\frac{x}{3}}', sin(x/3)**3/cos(x/3)**5)),
  [A(r'\frac{3}{4}\tan^{4}\frac{x}{3}+C', R(3, 4)*tan(x/3)**4), A(r'\frac{1}{12}\tan^{4}\frac{x}{3}+C', tan(x/3)**4/12),
   A(r'\frac{3}{4}\sec^{4}\frac{x}{3}+C', R(3, 4)*sec(x/3)**4), A(r'\frac{1}{12}\sec^{4}\frac{x}{3}+C', sec(x/3)**4/12)],
  r"$\dfrac{\sin^3\frac x3}{\cos^5\frac x3}=\tan^3\dfrac x3\sec^2\dfrac x3$ ، و $u=\tan\dfrac x3 \Rightarrow du=\dfrac13\sec^2\dfrac x3\,dx$: $\displaystyle3\int u^3du=\frac{3u^4}{4}=\frac34\tan^4\frac x3+C$",
  truth=sin(x/3)**3/cos(x/3)**5, tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [d1] 2026r #9: definite integral of x times a cube root of (x + c)^2 with the leftover x written in u; here (x + 4)^2 on
# [-4, -3], u = x + 4, x = u - 4 (published: (x + 3)^2, (x - 2)^2 and the square roots of x - 3, x + 2); options = sign x
# (x = u - 4 vs u + 4)
Q('f16q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{-4}^{-3}«0»\,dx$ هي:", (r'x\sqrt[3]{(x+4)^{2}}', x*((x + 4)**2)**R(1, 3))),
  [O(r'-\frac{81}{40}', -R(81, 40)), O(r'\frac{81}{40}', R(81, 40)), O(r'\frac{111}{40}', R(111, 40)), O(r'-\frac{111}{40}', -R(111, 40))],
  r"$u=x+4 \Rightarrow du=dx$ ، و $x=u-4$ ، والحدود: $x=-4\to u=0$ ، $x=-3\to u=1$" "\n"
  r"$\displaystyle\int_0^1(u-4)u^{\frac23}du=\left[\frac38u^{\frac83}-\frac{12}{5}u^{\frac53}\right]_0^1=\frac38-\frac{12}{5}=-\frac{81}{40}$",
  truth=ig((uu16 - 4)*uu16**R(2, 3), (uu16, 0, 1)), tag='التكامل المحدود بالتعويض'),
# [f3] 2025 #10: 1/(x^2 (x - 1)), a repeated linear factor; use 2: x (x - c)^2, here (x + 8)/(x (x + 2)^2) = 2/x - 2/(x + 2)
# - 3/(x + 2)^2 (published: 4/(x (x - 2)^2), (5x + 3)/(x (x + 1)^2)); options = which log carries the minus x sign of the
# 3/(x + 2) term
Q('f16q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x+8}{x(x+2)^{2}}', (x + 8)/(x*(x + 2)**2))),
  [A(r'2\ln\left|x\right|-2\ln\left|x+2\right|+\frac{3}{x+2}+C', 2*log(x) - 2*log(x + 2) + 3/(x + 2)),
   A(r'2\ln\left|x\right|-2\ln\left|x+2\right|-\frac{3}{x+2}+C', 2*log(x) - 2*log(x + 2) - 3/(x + 2)),
   A(r'2\ln\left|x+2\right|-2\ln\left|x\right|+\frac{3}{x+2}+C', 2*log(x + 2) - 2*log(x) + 3/(x + 2)),
   A(r'2\ln\left|x+2\right|-2\ln\left|x\right|-\frac{3}{x+2}+C', 2*log(x + 2) - 2*log(x) - 3/(x + 2))],
  r"$\dfrac{x+8}{x(x+2)^2}=\dfrac Ax+\dfrac{B}{x+2}+\dfrac{D}{(x+2)^2} \Rightarrow x+8=A(x+2)^2+Bx(x+2)+Dx$" "\n"
  r"عند $x=0$: $8=4A \Rightarrow A=2$ ، وعند $x=-2$: $6=-2D \Rightarrow D=-3$ ، ومعامل $x^2$: $0=A+B \Rightarrow B=-2$" "\n"
  r"$\displaystyle\int\left(\frac2x-\frac{2}{x+2}-\frac{3}{(x+2)^2}\right)dx=2\ln|x|-2\ln|x+2|+\frac{3}{x+2}+C$",
  truth=(x + 8)/(x*(x + 2)**2), tag='التكامل بالكسور الجزئية: عامل مكرر'),
# [h5] 2023s #10: x csc^2 x by parts (the second integral is the integral of cot); here x csc^2(x/2) (u = x, v = -2 cot(x/2);
# published: x csc^2 x, 3x csc^2 x, x csc^2 2x, x sec^2 x, 4x sec^2 2x); options = the grid of n7q13: sign of v (both terms
# flip) x ln|sin| vs ln|cos|
Q('f16q34', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x\csc^{2}\frac{x}{2}', x*csc(x/2)**2)),
  [A(r'-2x\cot\frac{x}{2}+4\ln\left|\sin\frac{x}{2}\right|+C', -2*x*cot(x/2) + 4*log(sin(x/2))),
   A(r'2x\cot\frac{x}{2}-4\ln\left|\sin\frac{x}{2}\right|+C', 2*x*cot(x/2) - 4*log(sin(x/2))),
   A(r'-2x\cot\frac{x}{2}+4\ln\left|\cos\frac{x}{2}\right|+C', -2*x*cot(x/2) + 4*log(cos(x/2))),
   A(r'2x\cot\frac{x}{2}-4\ln\left|\cos\frac{x}{2}\right|+C', 2*x*cot(x/2) - 4*log(cos(x/2)))],
  r"بالأجزاء: $u=x \Rightarrow du=dx$ ، $dv=\csc^2\frac x2\,dx \Rightarrow v=-2\cot\frac x2$" "\n"
  r"$\displaystyle\int x\csc^2\frac x2\,dx=-2x\cot\frac x2+2\int\cot\frac x2\,dx=-2x\cot\frac x2+4\ln\left|\sin\frac x2\right|+C$",
  truth=x*csc(x/2)**2, tag='التكامل بالأجزاء'),
# [a1] 2026 #35: the area under 4/x from x = 1 to x = a equals 12 -> a = e^3 (stem only, as the model); use 3: a fractional
# coefficient, 1/(2x) and the area 3 -> ln a = 6 (published coefficients 2-9 and 2/(x + 3)); options = powers of e: the
# coefficient 1/2 inverted (2 ln a = 3: e^(3/2)), ln 1 taken as 1 (e^7), the coefficient forgotten (e^3)
Q('f16q35', U5[5], 'easy',
  F(r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»\ ,\ x>0$ والمحور $x$ والمستقيمين: $x=1\ ,\ x=a$ تساوي $3$ وحدات مربعة، فإنّ قيمة الثابت $a$ ، حيث $a>1$ هي:", (r'\frac{1}{2x}', 1/(2*x))),
  [O(r'e^{6}', E**6), O(r'e^{\frac{3}{2}}', E**R(3, 2)), O(r'e^{7}', E**7), O(r'e^{3}', E**3)],
  r"$\displaystyle\int_1^a\frac{1}{2x}\,dx=\frac12\big[\ln x\big]_1^a=\frac12\ln a-\frac12\ln1=\frac12\ln a$ ، و $\dfrac12\ln a=3 \Rightarrow \ln a=6 \Rightarrow a=e^6$",
  truth=lambda: solve(ig(1/(2*x), (x, 1, ap16)) - 3, ap16)[0], tag='المساحة: إيجاد ثابت'),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36: washers from a figure; use 3: a root
# curve over a horizontal line, closed by a vertical line: sqrt x above y = 1 from their meeting point x = 1 to the line
# x = 4 (published pairs: sqrt x and x, sqrt x and x^2, 2x and x^2, x + 1 and (x - 1)^2, x and x^3, 3 - x^2 and x^2 + 1,
# 5 - x^2 and x + 3, x^2 and y = 1, 9 - x^2 and y = 5, x and 1/x with x = 2, 2x - x^2 and x^2); options = pi times the
# integral of (f - g)^2 (7pi/6), pi forgotten, the subtraction in the wrong order
Q('f16q36', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ والمستقيمين: $y=1\ ,\ x=4$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'\sqrt{x}', sqrt(x))),
  [O(r'\frac{9\pi}{2}', 9*pi/2), O(r'\frac{7\pi}{6}', 7*pi/6), O(r'\frac{9}{2}', R(9, 2)), O(r'-\frac{9\pi}{2}', -9*pi/2)],
  r"التقاطع: $\sqrt x=1 \Rightarrow x=1$ ، والمنطقة من $x=1$ إلى المستقيم $x=4$ ، وفيها $\sqrt x\ge1$" "\n"
  r"$V=\pi\displaystyle\int_1^4\left((\sqrt x)^2-1^2\right)dx=\pi\left[\frac{x^2}{2}-x\right]_1^4=\pi\left(4+\frac12\right)=\frac{9\pi}{2}$",
  truth=(lambda r_: pi*ig(sqrt(x)**2 - 1, (x, r_, 4)))(solve(Eq(sqrt(x), 1), x)[0]),
  figure=figure('f16q36', bare_fill([(sqrt(x), '#1f5fbf'), (1 + 0*x, '#d04a1a')], (sqrt(x), 1 + 0*x, 1, 4), (-0.4, 5.4), (-0.35, 2.75),
                                    [(1.75, 1.55, r'$f(x)$', '#1f5fbf'), (4.55, 0.72, r'$y=1$', '#d04a1a')], vlines=[(4, r'$x=4$', 2.45)]), 3.6, 2.8),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [e6] 2025 #12: dy/dx = ((linear) trig y)^2/(linear) through a point (a product with a cancelling factor); here
# ((2x - 1) cos y)^2/(2x - 1) = (2x - 1) cos^2 y through (1, pi/4) -> tan y = x^2 - x + 1 (published: ((x - 2) sin y)^2/(x - 2)
# at (4, pi/4), ((x + 2) cos y)^2/(x + 2) at (0, pi/4)); options = the model's grid: tan y vs -cot y (sec^2 integrated by
# the csc^2 rule) x sign of the constant (each row with its own constant: +1, -1)
IndexQ('f16q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $\left(1,\,\frac{\pi}{4}\right)$ هو:", (r'\frac{\left((2x-1)\cos y\right)^{2}}{2x-1}', ((2*x - 1)*cos(y))**2/(2*x - 1))),
  [O(r'\tan y=x^{2}-x+1', tan(y) - x**2 + x - 1, 'rel'), O(r'\tan y=x^{2}-x-1', tan(y) - x**2 + x + 1, 'rel'),
   O(r'-\cot y=x^{2}-x-1', -cot(y) - x**2 + x + 1, 'rel'), O(r'-\cot y=x^{2}-x+1', -cot(y) - x**2 + x - 1, 'rel')],
  r"$\dfrac{dy}{dx}=(2x-1)\cos^2y \Rightarrow \sec^2y\,dy=(2x-1)\,dx \Rightarrow \tan y=x^2-x+C$" "\n"
  r"عند $\left(1,\frac{\pi}{4}\right)$: $1=1-1+C \Rightarrow C=1$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, ((2*x - 1)*cos(y))**2/(2*x - 1), 1, pi/4)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v1b] 2026r #13: one end and the midpoint -> the other end; use 1: S the midpoint of RT and R given (new letters;
# published: M with P, N with A); options = 2S - R, 2R - S (the end and the midpoint exchanged), R - 2S (the overall sign
# slip) and 2S - R with the sign of -3 lost in x (2 - 3 = -1)
Q('f16q38', U6[1], 'easy',
  r"إذا كانت النقطة $S(1,\,-2,\,3)$ منتصف القطعة المستقيمة $\overline{RT}$ ، وكانت $R(-3,\,4,\,5)$ ، فإنّ إحداثيات النقطة $T$ هي:",
  [pt_opt(5, -8, 1), pt_opt(-7, 10, 7), pt_opt(-5, 8, -1), pt_opt(-1, -8, 1)],
  r"$S=\dfrac{R+T}{2} \Rightarrow T=2S-R$" "\n"
  r"$T=\big(2(1)-(-3),\ 2(-2)-4,\ 2(3)-5\big)=(5,\,-8,\,1)$",
  truth=lambda: (lambda q_: T3(q_.subs(solve(list((V(-3, 4, 5) + q_)/2 - V(1, -2, 3)), list(q_), dict=True)[0])))(Matrix(symbols('q1:4'))),
  tag='المتجهات: منتصف قطعة مستقيمة'),
# [v2b] 2024 #20: two parallel vectors with an unknown in each -> a + b; here the unknowns in the third component of u and
# the first of v, u = <-1, 2, a + 3>, v = <b - 1, -6, 6> (v = -3u; published unknown places: (u_x, v_z), (u_y, v_x),
# (u_y, v_z)); options = a + b, the sign of the ratio slipped (k = 3: -1 - 2 = -3), a - b (-9), one unknown only (b = 4)
Q('f16q39', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle -1,\,2,\,a+3\rangle$ ، $\vec{\mathbf{v}}=\langle b-1,\,-6,\,6\rangle$ ، وكان: $\vec{\mathbf{u}}\parallel\vec{\mathbf{v}}$ ، فإنّ قيمة $(a+b)$ هي:",
  [O('-1', -1), O('-3', -3), O('-9', -9), O('4', 4)],
  r"$\vec{\mathbf{v}}=k\vec{\mathbf{u}}$: من المركبة الثانية $-6=2k \Rightarrow k=-3$" "\n"
  r"$b-1=-3(-1)=3 \Rightarrow b=4$ ، و $6=-3(a+3) \Rightarrow a+3=-2 \Rightarrow a=-5$ ، إذن $a+b=-1$",
  truth=lambda: (lambda s_: s_[a] + s_[b])(solve(list(V(-1, 2, a + 3).cross(V(b - 1, -6, 6))), [a, b], dict=True)[0]),
  tag='توازي المتجهات وإيجاد ثابت'),
# [v3e] 2024 #14: triangle OAB with OA = a, OB = b on the sides and D the midpoint of AB -> OD = (1/2)(a + b); here the
# model's median with new letters: triangle OKL, OK = a, OL = b, M the midpoint of KL -> OM (paper 2 took the median from
# another vertex); options = the model's four: (1/2)(a + b), a + b (the half forgotten), (1/2)(b - a) (KM), b - a (KL)
Q('f16q40', U6[1], 'easy',
  r"في الشكل الآتي $OKL$ مثلث فيه: $\overrightarrow{OK}=\vec{\mathbf{a}}$ ، $\overrightarrow{OL}=\vec{\mathbf{b}}$. إذا كانت $M$ نقطة منتصف $\overline{KL}$ ، فإنّ $\overrightarrow{OM}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو:",
  [vopt((va + vb)/2), vopt(va + vb), vopt((vb - va)/2), vopt(vb - va)],
  r"$\overrightarrow{OM}=\overrightarrow{OK}+\overrightarrow{KM}=\vec{\mathbf{a}}+\dfrac12\left(\vec{\mathbf{b}}-\vec{\mathbf{a}}\right)=\dfrac12\vec{\mathbf{a}}+\dfrac12\vec{\mathbf{b}}$ (لأن $M$ منتصف $\overline{KL}$)",
  truth=(va + vb)/2, figure=figure('f16q40', tri_fig16, 3.6, 2.6), tag='المتجهات: الجمع الهندسي من الشكل'),
# [n24-41] NEW idea (not in papers 1-10; first form f24q41): the point on a coordinate axis at equal distances from two given
# points; source: as f24q41 (the 2008 book, the distance between two points in space); template 2024s #15 (|PQ| = |QR| with an
# unknown coordinate -> the unknown): here on the y-axis and one of the two points is the ORIGIN (f24q41: the z-axis, two points
# off the axes): P(0, b, 0), |OP|^2 = b^2 = |PA|^2 = 16 + (2 - b)^2 + 4 -> 4b = 24, b = 6, one bracket only; options = points on the
# y-axis, 2x2 grid: the bracket (2 - b) right or with the sign slipped (2 + b) x the middle term -4b doubled or not (-2b)
Q('f16q41', U6[1], 'easy',
  r"إذا كانت النقطة $P$ تقع على المحور $y$ ، وكان بُعدها عن نقطة الأصل يساوي بُعدها عن النقطة $A(4,\,2,\,2)$ ، فإنّ إحداثيات النقطة $P$ هي:",
  [pt_opt(0, 6, 0), pt_opt(0, -6, 0), pt_opt(0, 12, 0), pt_opt(0, -12, 0)],
  r"$P(0,\,b,\,0)$: $|\overrightarrow{OP}|^2=b^2$ ، $|\overrightarrow{PA}|^2=16+(2-b)^2+4$" "\n"
  r"$b^2=20+4-4b+b^2 \Rightarrow 4b=24 \Rightarrow b=6$",
  truth=lambda: (lambda s_: Tuple(0, s_[0], 0))(solve(Eq(V(0, b, 0).dot(V(0, b, 0)), (V(4, 2, 2) - V(0, b, 0)).dot(V(4, 2, 2) - V(0, b, 0))), b)),
  tag='نقطة على محور متساوية البعد عن نقطتين'),
# [L2] 2024s #19: a point whose coordinates all contain the unknown lies on a line; use 2: (a + 1, 3 - 2a, 2a) on
# <6, -7, 1> + t<-1, 2, 1> (a = 2, t = 3; published: (2a - 1, a + 3, -3a), (1 - a, a, a + 3), (2a, a + 1, -a)); options = a,
# the parameter t (3), t = a - 5 (the sign of t lost in x: a = -4), t taken equal to a in z (a = 1)
Q('f16q42', U6[2], 'medium',
  r"إذا كانت النقطة $(a+1,\,3-2a,\,2a)$ تقع على المستقيم: $\vec{\mathbf{r}}=\langle 6,\,-7,\,1\rangle+t\langle -1,\,2,\,1\rangle$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('2', 2), O('3', 3), O('-4', -4), O('1', 1)],
  r"من المركبة $x$: $a+1=6-t \Rightarrow t=5-a$ ، ومن المركبة $z$: $2a=1+t=6-a \Rightarrow a=2$ (ومنه $t=3$)" "\n"
  r"تحقّق من المركبة $y$: $3-2(2)=-1$ و $-7+2(3)=-1$ ✔",
  truth=lambda: solve(list(V(a + 1, 3 - 2*a, 2*a) - V(6, -7, 1) - t*V(-1, 2, 1)), [a, t], dict=True)[0][a],
  tag='نقطة على مستقيم وإيجاد ثابت'),
# [n28-43] NEW idea (not in papers 1-10; first form f28q43): a line has infinitely many vector equations (any point of it with
# any vector parallel to it); source: as f28q43 (the 2008 book, lesson "lines in space": the equation of a line is not unique);
# template 2026 #38 (each option names its own line): here the question turned round, which one is NOT an equation of
# l = <4, -1, -2> + t<2, 1, -3> (f28q43: which one is another equation): all four directions are multiples of d, m and p keep l's own
# point (with -d and 3d) and n takes the point at t = 1 (with 2d), so at most one point is checked; q has the parallel direction -2d
# through (8, 1, 8), a sign slip of the point (8, 1, -8) at t = 2, off l; options = the four named lines (the parallel line off l)
IndexQ('f16q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 4,\,-1,\,-2\rangle+t\langle 2,\,1,\,-3\rangle$ معادلة متجهة للمستقيم $l$ ، فأيُّ الآتية ليست معادلة متجهة للمستقيم $l$ نفسه؟",
  [named_line('q', (8, 1, 8), (-4, -2, 6)), named_line('m', (4, -1, -2), (-2, -1, 3)),
   named_line('n', (6, 0, -5), (4, 2, -6)), named_line('p', (4, -1, -2), (6, 3, -9))],
  r"اتجاهات الخيارات الأربعة توازي $\langle 2,\,1,\,-3\rangle$ (مضاعفاته $-2$ ، $-1$ ، $2$ ، $3$)، فنفحص النقاط:" "\n"
  r"$\vec{\mathbf{m}}$ و $\vec{\mathbf{p}}$ تمرّان بالنقطة $(4,\,-1,\,-2)$ نفسها، و $(6,\,0,\,-5)$ تقع على $l$ عند $t=1$" "\n"
  r"أمّا $(8,\,1,\,8)$: من المركبة $x$: $4+2t=8 \Rightarrow t=2$ ، لكنّ $z=-2-3(2)=-8\ne8$ ، فالمستقيم $\vec{\mathbf{q}}$ يوازي $l$ ولا ينطبق عليه",
  truth=lambda vals: only(vals, lambda ln: not (par(ln[1], L43_16[1]) and on_line(ln[0], L43_16))),
  tag='المستقيم نفسه بمعادلة متجهة أخرى'),
# [n29-45] NEW idea (not in papers 1-10; first form f29q45): the angle between a vector and a coordinate axis (the axis taken as
# its unit vector); source: as f29q45 (the book, u6-l3, the angles a vector makes with the axes); template 2025 #20 (the angle
# from the dot product, options special angles): here the positive y-axis, j = <0, 1, 0>, the vector in brackets with |v| = 4
# and the answer in radians (f29q45: -i + j + sqrt2 k with the x-axis, |v| = 2, 120 degrees): v = <-2, -2sqrt2, 2>,
# cos = -2sqrt2/4 = -sqrt2/2 -> 3pi/4; options = the sign of the cosine kept or dropped (pi/4) x the y-component read or the
# first (x) component read (-1/2: 2pi/3; both: pi/3)
Q('f16q44', U6[3], 'medium',
  r"قياس الزاوية بين المتجه $\vec{\mathbf{v}}=\langle -2,\,-2\sqrt{2},\,2\rangle$ والاتجاه الموجب للمحور $y$ هو:",
  [O(r'\frac{3\pi}{4}', 3*pi/4), O(r'\frac{\pi}{4}', pi/4), O(r'\frac{2\pi}{3}', 2*pi/3), O(r'\frac{\pi}{3}', pi/3)],
  r"الاتجاه الموجب للمحور $y$ هو $\hat{j}=\langle 0,\,1,\,0\rangle$ ، و $|\vec{\mathbf{v}}|=\sqrt{4+8+4}=4$" "\n"
  r"$\cos\theta=\dfrac{\vec{\mathbf{v}}\cdot\hat{j}}{|\vec{\mathbf{v}}|\,|\hat{j}|}=\dfrac{-2\sqrt2}{4\times1}=-\dfrac{\sqrt2}{2} \Rightarrow \theta=\dfrac{3\pi}{4}$",
  truth=lambda: acos(V(-2, -2*sqrt(2), 2).dot(V(0, 1, 0))/V(-2, -2*sqrt(2), 2).norm()), tag='الزاوية بين متجهين'),
# [D8] E (expected; the book: the angle between two vectors given by components), template 2025 #20; use 1: an acute
# special angle, here 30 degrees (published: 45 degrees, pi/3, 2pi/3): u = <1, -2, -1>, v = <2, -2, 0>, u . v = 6,
# |u| = sqrt 6, |v| = 2 sqrt 2, cos = 6/(2 sqrt 12) = sqrt3/2; options in degrees: 30, the obtuse angle of the same reference
# (150: the sign of the cosine slipped), sqrt3/2 read as a sine (60), both (120)
Q('f16q45', U6[3], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 1,\,-2,\,-1\rangle$ ، $\vec{\mathbf{v}}=\langle 2,\,-2,\,0\rangle$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ هو:",
  [O(r'30^{\circ}', 30, sym=DEG16), O(r'150^{\circ}', 150, sym=DEG16), O(r'60^{\circ}', 60, sym=DEG16), O(r'120^{\circ}', 120, sym=DEG16)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=2+4+0=6$ ، $|\vec{\mathbf{u}}|=\sqrt{1+4+1}=\sqrt6$ ، $|\vec{\mathbf{v}}|=\sqrt{4+4+0}=2\sqrt2$" "\n"
  r"$\cos\theta=\dfrac{6}{\sqrt6\cdot2\sqrt2}=\dfrac{6}{2\sqrt{12}}=\dfrac{6}{4\sqrt3}=\dfrac{\sqrt3}{2} \Rightarrow \theta=30^{\circ}$",
  truth=lambda: acos(V(1, -2, -1).dot(V(2, -2, 0))/(V(1, -2, -1).norm()*V(2, -2, 0).norm()))*180/pi, tag='الزاوية بين متجهين'),
# ---------------- unit 7
# [G4] 2026 #46: a ratio of two geometric probabilities -> E(X); published: the ratio as a fraction in the stem of X ~ Geo(p),
# 1 - p = 5/6, 4/5, 3/5, 3/4, 8/9 (f4q46, f9q47, f10q46, f12q46, f26q46); here in a CONTEXT (a call centre redials a customer
# until the first answer) and the ratio written as a multiple: P(X = 2) = 9 P(X = 4) -> (1 - p)^2 = 1/9, 1 - p = 1/3, p = 2/3
# (above one half, as the model's p) -> E(X) = 3/2; options = the model's list: 1/p, p, 1 - p, 1/(1 - p)
Q('f16q46', U7[1], 'medium',
  r"يتّصل موظّف في مركز لخدمة العملاء بأحد الزبائن مرّةً بعد أخرى حتى يردّ الزبون أوّل مرّة، والمحاولات مستقلّة واحتمال الردّ في كل محاولة ثابت. إذا كان احتمال أن يردّ الزبون أوّل مرّة في المحاولة الثانية يساوي $9$ أمثال احتمال أن يردّ أوّل مرّة في المحاولة الرابعة، فإنّ العدد المتوقَّع من المحاولات حتى يردّ الزبون أوّل مرّة هو:",
  [O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{2}{3}', R(2, 3)), O(r'\frac{1}{3}', R(1, 3)), O('3', 3)],
  r"$X\sim Geo(p)$: $P(X=2)=9P(X=4) \Rightarrow (1-p)p=9(1-p)^3p \Rightarrow (1-p)^2=\dfrac19 \Rightarrow 1-p=\dfrac13$" "\n"
  r"$p=\dfrac23$ ، و $E(X)=\dfrac1p=\dfrac32$",
  truth=lambda: 1/[s_ for s_ in solve(geo(p, 2) - 9*geo(p, 4), p) if 0 < s_ < 1][0], tag='التوزيع الهندسي: نسبة احتمالين والتوقع'),
# [B2] 2023s #22 / 2024 #21: P(X = k) of a binomial variable in a short context; use 1 (fractions): a basketball player
# scores a free throw with probability 2/3, 3 throws, exactly 2 -> 3(2/3)^2(1/3) = 4/9 (paper 3: seeds, paper 8: a
# multiple-choice guess); options = 2x2 grid: the coefficient C(3, 2) kept or forgotten x the exponents right or swapped
Q('f16q47', U7[1], 'easy',
  r"احتمال أن يُصيب لاعب كرة سلّة الرمية الحرّة هو $\frac{2}{3}$. إذا سدّد اللاعب $3$ رميات حرّة، فإنّ احتمال أن يُصيب رميتين منها بالضبط هو:",
  [O(r'\frac{4}{9}', R(4, 9)), O(r'\frac{4}{27}', R(4, 27)), O(r'\frac{2}{9}', R(2, 9)), O(r'\frac{2}{27}', R(2, 27))],
  r"$X\sim B\left(3,\,\frac23\right)$: $P(X=2)=\binom32\left(\frac23\right)^2\left(\frac13\right)^1=3\times\frac49\times\frac13=\frac49$",
  truth=binom(3, R(2, 3), 2), tag='توزيع ذي الحدين: حساب احتمال'),
# [n24-48] NEW idea (not in papers 1-10; first form f24q48): a matched pair of values with the same standard value z in two normal
# distributions; source: as f24q48 (the 2008 book, the standard value z = (x - mu)/sigma, comparing two values); template 2024 #24
# (the standard value of a given x): here ANOTHER question on the pair, the MEAN of the second distribution from both matched values
# (f24q48 and f12q48 ask the matched value, f29q49 the second variance): systolic blood pressure N(115, 64) at ages 20-29, 131 -> z = 2;
# ages 60-69 with sigma = 12, and 158 has the same z -> mu = 158 - 2(12) = 134; options = 2x2 grid: z right (2) or the variance 64 used
# as sigma (z = 0.25) x mu = x - z sigma (right) or x + z sigma (the sign slipped when solving for mu)
Q('f16q48', U7[2], 'easy',
  r"يتبع ضغط الدم الانقباضي (بالمليمتر زئبق) لدى الأشخاص في الفئة العمرية من $20$ إلى $29$ سنة التوزيع الطبيعي $N(115,\,64)$ ، ويتبع لدى الأشخاص في الفئة العمرية من $60$ إلى $69$ سنة توزيعًا طبيعيًّا انحرافه المعياري $12$. إذا كان ضغط شخص من الفئة الأولى $131$ ، وضغط شخص من الفئة الثانية $158$ ، وللقيمتين القيمة المعيارية $z$ نفسها، فإنّ الوسط الحسابي لضغط الدم الانقباضي في الفئة الثانية هو:",
  [O('134', 134), O('182', 182), O('155', 155), O('161', 161)],
  r"في الفئة الأولى: $\sigma=\sqrt{64}=8$ ، و $z=\dfrac{131-115}{8}=2$" "\n"
  r"في الفئة الثانية: $\dfrac{158-\mu}{12}=2 \Rightarrow 158-\mu=24 \Rightarrow \mu=134$",
  truth=lambda: solve(Eq((158 - m)/12, R(131 - 115)/sqrt(64)), m)[0], tag='التوزيع الطبيعي: القيمة المعيارية والمقارنة'),
# [n25-48] NEW idea (not in papers 1-10; first form f25q48): the expected NUMBER of individuals, N x P, with the normal table;
# source: as f25q48 (the 2008 book, the normal distribution: the expected number of items); template 2026 #48 (a probability with
# the short table): here the LOWER tail in a production context (f25q48: the upper tail, 600 cows, z = 1): 5000 medicine
# bottles a day, N(120, 4) mL, rejected below 117 mL -> z = -1.5, P = 1 - 0.9332 = 0.0668 -> 334; options = 2x2 grid: z right
# (-1.5) or the variance used as sigma (-0.75: 0.2266, 1133) x the lower tail or its complement (4666, 3867)
Q('f16q49', U7[2], 'medium',
  r"تُعبّئ آلة في أحد مصانع الأدوية $5000$ قارورة دواء يوميًّا، وتتبع كمية الدواء في القارورة (بالمللتر) التوزيع الطبيعي: $X\sim N(120,\,4)$. إذا كانت القارورة تُستبعد عندما تقلّ كمية الدواء فيها عن $117\ \text{mL}$ ، فإنّ العدد المتوقَّع للقوارير المستبعدة يوميًّا هو:",
  [O('334', 334), O('4666', 4666), O('1133', 1133), O('3867', 3867)],
  r"$\sigma=\sqrt4=2$ ، و $z=\dfrac{117-120}{2}=-1.5$ ، و $P(X<117)=P(Z<-1.5)=1-P(Z<1.5)=1-0.9332=0.0668$" "\n"
  r"العدد المتوقَّع $5000\times0.0668=334$ قارورة",
  truth=lambda: 5000*Ph(R(117 - 120)/sqrt(4)),
  lead=ztable_note([49, 50], *ZS16), group=2, tag='التوزيع الطبيعي: العدد المتوقع من الجدول'),
# [N6] 2026 #49: a symmetric interval with a given probability -> k; use 2, the directive's second form P(mu - k < X < mu + k):
# X ~ N(70, 100), 2P(Z < k/10) - 1 = 0.7286 -> P(Z < k/10) = 0.8643, k/10 = 1.1, k = 11 (paper 2: N(45, 16) and 0.7888;
# paper 12: the Z form with 0.8904); options = sigma z (right), sigma times the neighbouring entry 1 (10), the probability
# looked up directly (closest entry 0.7291: z = 0.61, 6.1), sigma/z (the equation inverted, 9.09)
Q('f16q50', U7[2], 'medium',
  r"إذا كان: $X\sim N(70,\,100)$ ، وكان: $P(70-k<X<70+k)=0.7286$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('11', 11), O('10', 10), D('6.1'), D('9.09')],
  r"$\sigma=10$: $P\left(-\frac{k}{10}<Z<\frac{k}{10}\right)=2P\left(Z<\frac{k}{10}\right)-1=0.7286 \Rightarrow P\left(Z<\frac{k}{10}\right)=0.8643$" "\n"
  r"من الجدول $\dfrac{k}{10}=1.1$ ، إذن $k=10\times1.1=11$",
  truth=lambda: sqrt(100)*zclosest((1 + R(7286, 10000))/2, ZS16), tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
]
