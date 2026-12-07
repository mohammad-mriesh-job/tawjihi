"""Full-year mock paper 17, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap17 = Symbol('a', positive=True)                        # item 27: the unknown limit
u31_17 = x**2 - 6*x + 10                                 # item 31: positive for every x, so the cube root is real
kk17 = Symbol('k')                                       # items 38-39: the unknown coordinate of C
A38_17, B38_17, C38_17 = V(5, 1, 3), V(2, 3, -2), V(3, -1, kk17)
kq17 = Symbol('k')                                       # item 41
TRI41_17 = {'O': (0.0, 0.0), 'A': (1.0, 2.6), 'B': (4.6, 0.0), 'P': (2.2, 1.733)}   # P = A + (1/3)(B - A)
p17, q17 = symbols('p q')                                # item 42
ZS17 = (R(4, 10), R(5, 10), R(6, 10), R(127, 100), R(128, 100), R(129, 100))   # the one table of items 49-50
BIN17, GEO17 = Symbol('Bin'), Symbol('Geo')               # item 47: the two distributions as option values


def fig_semi17():
    """f17q30: the graph of 1 + sqrt(4 - x^2) on a grid: the upper half of the circle with centre (0, 0) and radius 2, lifted by 1"""
    def draw(fig, ax):
        axes_style(ax, (-3.0, 3.0), (-0.7, 3.8), grid=True)
        ax.set_xticks(range(-2, 3)); ax.set_yticks(range(1, 4)); ax.set_yticklabels(['1', '2', ''])
        ax.text(-0.13, 3.1, '3', ha='right', va='bottom', fontsize=11)   # the label 3 above the top of the arc, not on it
        xs = np.linspace(-2, 2, 801)
        ax.plot(xs, 1 + np.sqrt(np.maximum(4 - xs**2, 0)), color='#1f5fbf', lw=2)
        ax.plot([-2, 2], [1, 1], 'o', color='#1f5fbf', ms=4)
        ax.text(1.55, 2.75, r'$f(x)$', color='#1f5fbf', fontsize=12)
    return draw


def tri_kind17(a_, b_, c_):
    """f17q39: (right-angled?, two equal sides?) of the triangle with vertices a_, b_, c_, from the squared side lengths"""
    s2 = sorted([(b_ - a_).dot(b_ - a_), (c_ - b_).dot(c_ - b_), (a_ - c_).dot(a_ - c_)])
    return (s2[0] + s2[1] == s2[2], len(set(s2)) < 3)

B17 = [
# ---------------- unit 5
# [i5] 2024s #2: 1/(sin^2 x cos^2 x) = 4 csc^2 2x (the double angle); here the directive's form 1/(sin x cos x)^2 with a
# coefficient and a new angle, 2/(sin 4x cos 4x)^2 = 8 csc^2 8x -> -cot 8x (published: x/2, 2x, 3x, 3/(sin x cos x)^2);
# options = the model's grid: sign x the integral of csc^2 taken as cot or as tan
Q('f17q26', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2}{(\sin 4x\cos 4x)^{2}}', 2/(sin(4*x)*cos(4*x))**2)),
  [A(r'-\cot 8x+C', -cot(8*x)), A(r'\cot 8x+C', cot(8*x)), A(r'-\tan 8x+C', -tan(8*x)), A(r'\tan 8x+C', tan(8*x))],
  r"$\sin4x\cos4x=\dfrac12\sin8x$ ، إذن $\dfrac{2}{(\sin4x\cos4x)^2}=\dfrac{2}{\frac14\sin^28x}=8\csc^28x$" "\n"
  r"$\displaystyle\int8\csc^28x\,dx=8\times\frac{-\cot8x}{8}=-\cot8x+C$",
  truth=2/(sin(4*x)*cos(4*x))**2, tag='تكامل باستعمال متطابقات ضعف الزاوية'),
# [g3] 2025 #4: integral from a to 2a of (x + 1)/x = ln 6 -> a; here the directive's general upper limit na with n = 3 and
# the log term subtracted: integral from a to 3a of (x - 1)/x = ln 12 -> 2a - ln 3 = ln 12 -> a = ln 6 (published: [a, 2a]
# with (x + 2)/x, (x - 2)/x, (x + 3)/x); options = 2x2: [x] from a to 3a right (2a) or with the lower limit added (4a)
# x ln 12 + ln 3 right (ln 36) or taken as ln(12 + 3)
Q('f17q27', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{a}^{3a}«0»\,dx=\ln 12$ ، حيث $a>0$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{x-1}{x}', (x - 1)/x)),
  [O(r'\ln 6', log(6)), O(r'\frac{\ln 15}{2}', log(15)/2), O(r'\frac{\ln 6}{2}', log(6)/2), O(r'\frac{\ln 15}{4}', log(15)/4)],
  r"$\displaystyle\int_a^{3a}\left(1-\frac1x\right)dx=\Big[x-\ln x\Big]_a^{3a}=(3a-\ln3a)-(a-\ln a)=2a-\ln3$" "\n"
  r"$2a-\ln3=\ln12 \Rightarrow 2a=\ln12+\ln3=\ln36 \Rightarrow a=\dfrac12\ln36=\ln6$",
  truth=lambda: solve(Eq(expand_log(ig((x - 1)/x, (x, ap17, 3*ap17)), force=True), log(12)), ap17)[0],
  tag='التكامل المحدود: إيجاد ثابت'),
# [t5] 2023 #3: the integral of cot(-x) = ln|csc x| + C (the factor -1 of the inner, the answer written through csc); published:
# cot(-2x) (f10q26), tan(-4x) (f20q27), tan(-x) (u5e17q1), cot(-x/3) (f30q30), each answer through sec or csc; here a coefficient in
# front and the answer written the other way, through cos: 6 tan(-3x) = -6 tan 3x -> -2 ln|sec 3x| = 2 ln|cos 3x| + C
# (ln|sec u| = -ln|cos u|); options = 2x2 grid: the sign (the -1 of the inner ignored: 2 ln|sec 3x|) x the coefficient 6 divided by
# the chain factor 3 (2) or multiplied by it (18)
Q('f17q28', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'6\tan(-3x)', 6*tan(-3*x))),
  [A(r'2\ln|\cos 3x|+C', 2*log(cos(3*x))), A(r'2\ln|\sec 3x|+C', 2*log(sec(3*x))),
   A(r'18\ln|\cos 3x|+C', 18*log(cos(3*x))), A(r'18\ln|\sec 3x|+C', 18*log(sec(3*x)))],
  r"$6\tan(-3x)=-6\tan3x$ ، و $\displaystyle\int-6\tan3x\,dx=-6\times\frac13\ln|\sec3x|+C=-2\ln|\sec3x|+C$" "\n"
  r"$-2\ln|\sec3x|=-2\ln\left|\frac{1}{\cos3x}\right|=2\ln|\cos3x|$ ، إذن الناتج $2\ln|\cos3x|+C$",
  truth=6*tan(-3*x), tag='تكامل الاقترانات المثلثية'),
# [c2] 2023 #5: f'(x) = (3x^3 + 1)/x split term by term, and f(1) -> f; here the denominator x^3, so the x^2 term gives
# the ln and the constant gives a negative power: (3x^2 + 4)/x^3 = 3/x + 4x^(-3), f(1) = 1 (published: (8x^4 - 3)/x,
# (6x^3 + 2)/x, (6x^2 + 5)/x, (4x^4 - 2)/x^2); options = one slip each, its constant recomputed from f(1) = 1 as the
# model's list: the 4/x^3 term left un-integrated, the sign of the constant, the power rule divided by +2 instead of -2
Q('f17q29', U5[1], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، وكان: $f(1)=1$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'\frac{3x^{2}+4}{x^{3}}', (3*x**2 + 4)/x**3)),
  [O(r'f(x)=3\ln\left|x\right|-\frac{2}{x^{2}}+3', 3*log(Abs(x)) - 2/x**2 + 3, 'eq'), O(r'f(x)=3\ln\left|x\right|+\frac{4}{x^{3}}-3', 3*log(Abs(x)) + 4/x**3 - 3, 'eq'),
   O(r'f(x)=3\ln\left|x\right|-\frac{2}{x^{2}}-3', 3*log(Abs(x)) - 2/x**2 - 3, 'eq'), O(r'f(x)=3\ln\left|x\right|+\frac{2}{x^{2}}-1', 3*log(Abs(x)) + 2/x**2 - 1, 'eq')],
  r"$f'(x)=\dfrac{3x^2}{x^3}+\dfrac{4}{x^3}=\dfrac3x+4x^{-3}$ ، إذن $f(x)=3\ln|x|+\dfrac{4x^{-2}}{-2}+C=3\ln|x|-\dfrac{2}{x^2}+C$" "\n"
  r"$f(1)=0-2+C=1 \Rightarrow C=3$ ، فتكون $f(x)=3\ln|x|-\dfrac{2}{x^2}+3$",
  truth=(lambda F_: F_ + 1 - F_.subs(x, 1))(integrate((3*x**2 + 4)/x**3, x).subs(log(x), log(Abs(x)))),
  tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [n24-30] NEW idea (not in papers 1-10; first form f24q30): a definite integral read as the area of part of a circle (the semicircle has
# no antiderivative in the course, so the figure is the method); here the half-disc LIFTED by 1, f(x) = 1 + sqrt(4 - x^2) on [-2, 2]: a
# 4 x 1 rectangle under a half-disc of radius 2 -> 4 + 2pi (f24q30: sqrt(6x - x^2) from 0 to 3, a quarter of the circle with centre (3, 0));
# source: as f24q30 (old curriculum: the definite integral as a geometric area; the 2008 book, area under a curve); template 2024 #4 (the
# integral of |x - 2| + 1 read from its graph as triangles and a rectangle): options = 2x2 grid: the rectangle under the arc counted or
# forgotten x half the disc (2pi) or the whole disc (4pi)
Q('f17q30', U5[1], 'medium',
  F(r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى الاقتران: $f(x)=«0»$ ، فإنّ قيمة $\displaystyle\int_{-2}^{2}f(x)\,dx$ هي:", (r'1+\sqrt{4-x^{2}}', 1 + sqrt(4 - x**2))),
  [O(r'4+2\pi', 4 + 2*pi), O(r'2\pi', 2*pi), O(r'4+4\pi', 4 + 4*pi), O(r'4\pi', 4*pi)],
  r"$y=\sqrt{4-x^2}$ نصف الدائرة العلوي الذي مركزه $(0,\,0)$ ونصف قطره $2$ ، و $f(x)$ هو نصف الدائرة مرفوعًا وحدة واحدة" "\n"
  r"$\displaystyle\int_{-2}^{2}f(x)\,dx=\int_{-2}^{2}1\,dx+\int_{-2}^{2}\sqrt{4-x^2}\,dx=4+\frac12\pi(2)^2=4+2\pi$",
  truth=num(Integral(1 + sqrt(4 - x**2), (x, -2, 2))),
  figure=figure('f17q30', fig_semi17(), 3.8, 2.9),
  tag='التكامل المحدود: مساحة جزء من دائرة'),
# [l2] 2023s #7: (1 - 2x) times the cube root of (x^2 - x) (the given factor is -f'); here (6 - 2x) times the cube root of
# the SQUARE of x^2 - 6x + 10 (a power under the root: u^(2/3); positive for every x; published roots: cube, fourth and
# square roots of u itself); options = the model's grid: sign (the factor taken as +du) x root index and power swapped
Q('f17q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'(6-2x)\sqrt[3]{(x^{2}-6x+10)^{2}}', (6 - 2*x)*(u31_17**2)**R(1, 3))),
  [A(r'-\frac{3\sqrt[3]{(x^{2}-6x+10)^{5}}}{5}+C', -R(3, 5)*(u31_17**5)**R(1, 3)), A(r'\frac{3\sqrt[3]{(x^{2}-6x+10)^{5}}}{5}+C', R(3, 5)*(u31_17**5)**R(1, 3)),
   A(r'-\frac{3\sqrt[5]{(x^{2}-6x+10)^{3}}}{5}+C', -R(3, 5)*(u31_17**3)**R(1, 5)), A(r'\frac{3\sqrt[5]{(x^{2}-6x+10)^{3}}}{5}+C', R(3, 5)*(u31_17**3)**R(1, 5))],
  r"$u=x^2-6x+10 \Rightarrow du=(2x-6)\,dx=-(6-2x)\,dx$ ، و $\sqrt[3]{u^2}=u^{\frac23}$" "\n"
  r"$\displaystyle-\int u^{\frac23}du=-\frac35u^{\frac53}+C=-\frac{3\sqrt[3]{(x^2-6x+10)^5}}{5}+C$",
  truth=(6 - 2*x)*(u31_17**2)**R(1, 3), tag='التكامل بالتعويض: جذور'),
# [k1] 2025 #8: price from P'(x) = -6x/sqrt(8 + x^2) (x in hundreds) and one value; here a rising price in a new context
# (the price of a flight ticket rises as the tickets sold grow; price, cost and assembly time are published, all falling):
# P'(x) = 8x/sqrt(x^2 + 12), x in hundreds, 120 JD at 200 tickets (x = 2); options = the model's grid: coefficient 8 vs 2
# (u^(-1/2) integrated as (1/2)u^(1/2)) x sign of the constant (each constant fits its coefficient)
Q('f17q32', U5[2], 'medium',
  F(r"يُمثّل الاقتران $P(x)$ سعر تذكرة السفر (بالدينار) على إحدى رحلات الطيران، حيث $x$ عدد التذاكر المَبيعة على الرحلة بالمئات. إذا كان: $P'(x)=«0»$ هو معدّل التغيّر في سعر التذكرة، وكان سعر التذكرة $120$ JD عندما يكون عدد التذاكر المَبيعة $200$ تذكرة، فإنّ قاعدة الاقتران $P(x)$ هي:",
    (r'\frac{8x}{\sqrt{x^{2}+12}}', 8*x/sqrt(x**2 + 12))),
  [O(r'P(x)=8\sqrt{x^{2}+12}+88', 8*sqrt(x**2 + 12) + 88, 'eq'), O(r'P(x)=8\sqrt{x^{2}+12}-88', 8*sqrt(x**2 + 12) - 88, 'eq'),
   O(r'P(x)=2\sqrt{x^{2}+12}+112', 2*sqrt(x**2 + 12) + 112, 'eq'), O(r'P(x)=2\sqrt{x^{2}+12}-112', 2*sqrt(x**2 + 12) - 112, 'eq')],
  r"$u=x^2+12 \Rightarrow du=2x\,dx$: $\displaystyle\int\frac{8x}{\sqrt{x^2+12}}dx=4\int u^{-\frac12}du=8u^{\frac12}=8\sqrt{x^2+12}+C$" "\n"
  r"$200$ تذكرة تعني $x=2$: $P(2)=8\sqrt{16}+C=32+C=120 \Rightarrow C=88$",
  truth=lambda: (lambda F_: F_ - F_.subs(x, 2) + 120)(integrate(8*x/sqrt(x**2 + 12), x)),
  tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [f1] 2026 #33: (x^2 + 3)/(x^3 + x) = 3/x - 2x/(x^2 + 1); use 1, the x^3 + bx form, with a negative x^2 coefficient in the
# numerator: (16 - 2x^2)/(x^3 + 4x) = 4/x - 6x/(x^2 + 4) (A = 4, B = -6 a multiple of 2x, no constant, as in the model;
# published b = 1, 3, 5, 6, 7 and the grouping forms); options = the model's grid: which ln carries which coefficient x
# sign of the second term
Q('f17q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{16-2x^{2}}{x^{3}+4x}', (16 - 2*x**2)/(x**3 + 4*x))),
  [A(r'4\ln\left|x\right|-3\ln(x^{2}+4)+C', 4*log(x) - 3*log(x**2 + 4)), A(r'4\ln\left|x\right|+3\ln(x^{2}+4)+C', 4*log(x) + 3*log(x**2 + 4)),
   A(r'3\ln\left|x\right|-4\ln(x^{2}+4)+C', 3*log(x) - 4*log(x**2 + 4)), A(r'3\ln\left|x\right|+4\ln(x^{2}+4)+C', 3*log(x) + 4*log(x**2 + 4))],
  r"$x^3+4x=x(x^2+4)$ ، و $\dfrac{16-2x^2}{x(x^2+4)}=\dfrac{A}{x}+\dfrac{Bx+D}{x^2+4}$" "\n"
  r"عند $x=0$: $16=4A \Rightarrow A=4$ ، ومعامل $x^2$: $-2=A+B \Rightarrow B=-6$ ، ومعامل $x$: $0=D$" "\n"
  r"$\displaystyle\int\left(\frac{4}{x}-\frac{6x}{x^2+4}\right)dx=4\ln|x|-3\ln(x^2+4)+C$",
  truth=(16 - 2*x**2)/(x**3 + 4*x), tag='التكامل بالكسور الجزئية: عامل تربيعي'),
# [h8] E (expected; 2024s essay Q2a-2: e^(3x) cos 5x by parts twice), template 2023 #9: here e^(4x) sin 3x (published:
# e^(2x) cos x, e^(3x) sin x, e^(3x) cos 2x); options = the denominator a^2 + b^2 = 25 vs a^2 - b^2 = 7 (the sign slip when
# I is moved to the left) x sign of the cos 3x term
Q('f17q34', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'e^{4x}\sin 3x', exp(4*x)*sin(3*x))),
  [A(r'\frac{e^{4x}}{25}\left(4\sin 3x-3\cos 3x\right)+C', exp(4*x)*(4*sin(3*x) - 3*cos(3*x))/25),
   A(r'\frac{e^{4x}}{25}\left(4\sin 3x+3\cos 3x\right)+C', exp(4*x)*(4*sin(3*x) + 3*cos(3*x))/25),
   A(r'\frac{e^{4x}}{7}\left(4\sin 3x-3\cos 3x\right)+C', exp(4*x)*(4*sin(3*x) - 3*cos(3*x))/7),
   A(r'\frac{e^{4x}}{7}\left(4\sin 3x+3\cos 3x\right)+C', exp(4*x)*(4*sin(3*x) + 3*cos(3*x))/7)],
  r"بالأجزاء مرّتين ($u$ الاقتران المثلثي، و $dv=e^{4x}dx$):" "\n"
  r"$I=\dfrac14e^{4x}\sin3x-\dfrac34\displaystyle\int e^{4x}\cos3x\,dx=\dfrac14e^{4x}\sin3x-\dfrac{3}{16}e^{4x}\cos3x-\dfrac{9}{16}I$" "\n"
  r"$\dfrac{25}{16}I=\dfrac{1}{16}e^{4x}(4\sin3x-3\cos3x) \Rightarrow I=\dfrac{e^{4x}}{25}(4\sin3x-3\cos3x)+C$",
  truth=exp(4*x)*sin(3*x), tag='التكامل بالأجزاء: تكرار التكامل'),
# [a3] 2025 #3: first-quadrant area under c - a^x read from a figure without numbers (the limits 0 and the zero of f come
# from the formula; the model is 5 - 5^x, zero at x = 1); here 36 - 6^x, zero at x = 2, a base no item uses (published:
# 4 - 2^x, 9 - 3^x, 16 - 4^x, 25 - 5^x; a new constant on one of these bases would be that item shifted); options = the
# model's grid: divided vs multiplied by ln 6 x the lower-limit value 6^0 = 1 kept or forgotten
Q('f17q35', U5[5], 'medium',
  F(r"إذا كان الاقتران المُبيّن مُنحناه في الشكل الآتي هو: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة بالوحدات المربعة هي:", (r'36-6^{x}', 36 - 6**x)),
  [O(r'72-\frac{35}{\ln 6}', 72 - 35/log(6)), O(r'72-\frac{36}{\ln 6}', 72 - 36/log(6)), O(r'72-35\ln 6', 72 - 35*log(6)),
   O(r'72-36\ln 6', 72 - 36*log(6))],
  r"المنحنى يقطع المحور $x$ عندما $6^x=36$ ، أي $x=2$ ، والمنطقة من $x=0$ إلى $x=2$" "\n"
  r"$\displaystyle\int_0^2\left(36-6^x\right)dx=\left[36x-\frac{6^x}{\ln6}\right]_0^2=\left(72-\frac{36}{\ln6}\right)-\left(0-\frac{1}{\ln6}\right)=72-\frac{35}{\ln6}$",
  truth=ig(36 - 6**x, (x, 0, [s_ for s_ in solve(36 - 6**x, x) if s_.is_real][0])),
  figure=figure('f17q35', bare_area([(36 - 6**x, '#1f5fbf')], [(36 - 6**x, 0*x, 0, 2)], (-0.5, 2.5), (-9, 43),
                                    [(1.6, 30, r'$f(x)$', '#1f5fbf')]), 3.4, 2.9),
  tag='المساحة تحت منحنى من الشكل'),
# [n23-36] NEW idea (not in papers 1-10; first form f23q36): the area between a curve that CROSSES the x-axis inside the interval and the
# axis (split at the zero; the signed integral is the trap); here a trigonometric curve, sin 2x between x = 0 and x = 2pi/3 with its zero
# pi/2 inside: 1 above the axis and 1/4 below -> 5/4 (f23q36: the quadratic x^2 - x - 2 on [1, 3]); source: as f23q36 (2008 book u5-l5,
# the area when the function changes sign; old-curriculum signed integral vs area); template 2026 #35 (the area between a curve, the x-axis
# and two lines, stem only): options = list: the area (5/4), the signed integral (3/4), the part above the axis only (1), the part below
# only (1/4)
Q('f17q36', U5[5], 'hard',
  F(r"مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيمين: $x=0\ ,\ x=\frac{2\pi}{3}$ بالوحدات المربعة هي:", (r'\sin 2x', sin(2*x))),
  [O(r'\frac{5}{4}', R(5, 4)), O(r'\frac{3}{4}', R(3, 4)), O('1', 1), O(r'\frac{1}{4}', R(1, 4))],
  r"$\sin2x=0$ عند $x=\frac{\pi}{2}$ (داخل الفترة): $f(x)>0$ على $\left(0,\,\frac{\pi}{2}\right)$ و $f(x)<0$ على $\left(\frac{\pi}{2},\,\frac{2\pi}{3}\right]$" "\n"
  r"$\displaystyle\int_0^{\frac{\pi}{2}}\sin2x\,dx=\left[-\frac{\cos2x}{2}\right]_0^{\frac{\pi}{2}}=1$ ، و $\displaystyle\int_{\frac{\pi}{2}}^{\frac{2\pi}{3}}\sin2x\,dx=-\frac{\cos\frac{4\pi}{3}}{2}+\frac{\cos\pi}{2}=\frac14-\frac12=-\frac14$" "\n"
  r"$A=1+\left|-\frac14\right|=\frac54$",
  truth=lambda: (lambda cuts_: sum(Abs(integrate(sin(2*x), (x, l_, r_))) for l_, r_ in zip(cuts_, cuts_[1:])))(
      [0] + sorted(solveset(sin(2*x), x, Interval.open(0, 2*pi/3))) + [2*pi/3]),
  tag='المساحة بين منحنى والمحور x'),
# [n24-37] NEW idea (not in papers 1-10; first form f24q37): which function satisfies a differential equation (check by substitution, or
# solve); here a power of y on the right, dy/dx = y^2 (separable: dy/y^2 = dx -> -1/y = x + c -> y = -1/(x + c); f24q37: x dy/dx = 3y,
# y = A x^3); source: as f24q37 (2008 book, the meaning of a solution of a differential equation); template 2024 #11 (general solution of a
# separated equation, four solutions as options): options = 2x2 grid: the minus of the integral of y^(-2) kept or lost (+1/y) x the constant
# inside the fraction (y = -1/(x + c)) or added outside (y = -1/x + c)
IndexQ('f17q37', U5[6], 'easy',
  r"أيُّ الاقترانات الآتية يُحقّق المعادلة التفاضلية: $\dfrac{dy}{dx}=y^{2}$ ؟",
  [O(r'y=-\frac{1}{x+2}', -1/(x + 2), 'eq'), O(r'y=\frac{1}{x+2}', 1/(x + 2), 'eq'),
   O(r'y=-\frac{1}{x}+2', -1/x + 2, 'eq'), O(r'y=\frac{1}{x}+2', 1/x + 2, 'eq')],
  r"$y=-\dfrac{1}{x+2}=-(x+2)^{-1} \Rightarrow \dfrac{dy}{dx}=(x+2)^{-2}=\dfrac{1}{(x+2)^2}=y^2$ ✔" "\n"
  r"أو بالحل: $\dfrac{dy}{y^2}=dx \Rightarrow -\dfrac{1}{y}=x+c \Rightarrow y=-\dfrac{1}{x+c}$",
  truth=lambda vals: only(vals, lambda Y_: same(diff(Y_, x) - Y_**2, 0)), tag='المعادلات التفاضلية: التحقق من الحل'),
# ---------------- unit 6
# [VP] 2026 #39-40 (two items under one shared stem), form 1 of this set: A, B given and C(., ., k) -> the point D with
# AB = DC ; item 2 gives k = 1 and asks the kind of the triangle ABC. Item 1 is answerable without k's value: its options carry k.
# Item 1: options = the slips of 2026 #40's kind: A + C - B, B + C - A (DC read as D - C), C - B (A not added: the vector
# BC itself), A + B - C (the vertices taken in another order)
Q('f17q38', U6[1], 'easy',
  r"إذا كانت $D$ نقطة في الفضاء بحيث $\overrightarrow{AB}=\overrightarrow{DC}$ ، فإنّ إحداثيات النقطة $D$ هي:",
  [pt_opt(6, -3, kk17 + 5), pt_opt(0, 1, kk17 - 5), pt_opt(1, -4, kk17 + 2), pt_opt(4, 5, 1 - kk17)],
  r"$\overrightarrow{AB}=\overrightarrow{DC} \Rightarrow B-A=C-D \Rightarrow D=A+C-B$" "\n"
  r"$D=(5+3-2,\ 1+(-1)-3,\ 3+k-(-2))=(6,\,-3,\,k+5)$",
  truth=lambda: (lambda d_: T3(d_.subs(solve(list((B38_17 - A38_17) - (C38_17 - d_)), list(d_), dict=True)[0])))(Matrix(symbols('d1:4'))),
  tag='المتجهات: نقطة ومتجه موقع (نص مشترك)',
  lead=shared(r"إذا كانت: $A(5,\,1,\,3)$ ، $B(2,\,3,\,-2)$ ، $C(3,\,-1,\,k)$ ثلاث نقاط في الفضاء، حيث $k$ ثابت", 38, 39)),
# [n29-38] NEW idea (not in papers 1-10; first form f29q38): the kind of a triangle from its three vertices (the distance between two points
# in space, then the converse of Pythagoras); here item 2 of the shared stem, k = 1 given: AB^2 = 38, BC^2 = 26, AC^2 = 12 and 12 + 26 = 38,
# right-angled at C and scalene (f29q38: right-angled and isosceles at B); source: as f29q38 (the book, u6-l1, distance between two points:
# "show that the triangle is right-angled"); template 2026 #45 (a triangle in space whose right angle is not stated) with the text options of
# 2025 #21: options = 2x2 grid: the right angle found (12 + 26 = 38) or missed x two equal sides claimed or not
IndexQ('f17q39', U6[1], 'medium',
  r"إذا كان: $k=1$ ، فإنّ العبارة الصحيحة التي تصف المثلث $ABC$ هي:",
  [T('قائم الزاوية ومختلف الأضلاع', (True, False)), T('قائم الزاوية ومتطابق الضلعين', (True, True)),
   T('مختلف الأضلاع وليس قائم الزاوية', (False, False)), T('متطابق الضلعين وليس قائم الزاوية', (False, True))],
  r"عند $k=1$: $C(3,\,-1,\,1)$ ، و $AB^2=(2-5)^2+(3-1)^2+(-2-3)^2=9+4+25=38$" "\n"
  r"$BC^2=(3-2)^2+(-1-3)^2+(1+2)^2=1+16+9=26$ ، $AC^2=(3-5)^2+(-1-1)^2+(1-3)^2=4+4+4=12$" "\n"
  r"الأطوال مختلفة، و $AC^2+BC^2=12+26=38=AB^2$ ، إذن المثلث قائم الزاوية في $C$ ومختلف الأضلاع",
  truth=lambda vals: only(vals, lambda v_: v_ == tri_kind17(A38_17, B38_17, C38_17.subs(kk17, 1))),
  tag='المسافة بين نقطتين: نوع المثلث'),
# [v2c] 2025 #18: v = <4, a, 6>, u = <-6, 9, b>, u || v -> a; use 1: components in brackets, the unknown in the third
# component of the shorter vector and a ratio below one, u = <8, -2, a> = -(2/3)<-12, 3, 6> (none of the model's numbers 4, 6, -6, 9) (published ratios: -3/4, -3/2, -2, -1/2);
# options = the model's grid: the ratio -2/3 or its reciprocal -3/2 (v = k u solved the other way) x sign
Q('f17q40', U6[1], 'easy',
  r"إذا كان المتجه $\vec{\mathbf{u}}=\langle 8,\,-2,\,a\rangle$ يوازي المتجه $\vec{\mathbf{v}}=\langle -12,\,3,\,6\rangle$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('-4', -4), O('4', 4), O('-9', -9), O('9', 9)],
  r"$\vec{\mathbf{u}}=m\vec{\mathbf{v}}$: من المركبة الأولى $8=-12m \Rightarrow m=-\dfrac23$ (ومن الثانية: $-2=3m$ ✔)" "\n"
  r"$a=6m=6\times\left(-\dfrac23\right)=-4$",
  truth=lambda: solve(list(V(8, -2, a).cross(V(-12, 3, 6))), a)[a], tag='توازي المتجهات وإيجاد ثابت'),
# [v3c] 2024s #16: triangle OAB, P on AB in a given ratio, PO = k(a + b) (figure); here OP (not PO) and the combination
# 2a + b with a fractional k: OA = 5a, OB = 5b, AP:PB = 1:2 -> OP = (2/3)OA + (1/3)OB = (10/3)a + (5/3)b = (5/3)(2a + b)
# (published: 12a, 4b, 3:1, k = -3; 3a, 6b, 1:2, k = -2; 4a, 2b; the sets of 3/2 and 3/4 are f6q41's and u6e5q6's);
# options = k, -k (PO taken for OP), 1/k, -1/k
Q('f17q41', U6[1], 'medium',
  r"في الشكل الآتي $OAB$ مثلث، فيه: $\overrightarrow{OA}=5\vec{\mathbf{a}}$ ، $\overrightarrow{OB}=5\vec{\mathbf{b}}$ ، والنقطة $P$ تقع على $\overline{AB}$ بحيث $AP:PB=1:2$. إذا كان: $\overrightarrow{OP}=k(2\vec{\mathbf{a}}+\vec{\mathbf{b}})$ ، فإنّ قيمة الثابت $k$ هي:",
  [O(r'\frac{5}{3}', R(5, 3)), O(r'-\frac{5}{3}', -R(5, 3)), O(r'\frac{3}{5}', R(3, 5)), O(r'-\frac{3}{5}', -R(3, 5))],
  r"$\overrightarrow{AB}=\overrightarrow{AO}+\overrightarrow{OB}=-5\vec{\mathbf{a}}+5\vec{\mathbf{b}}$ ، و $\overrightarrow{AP}=\dfrac13\overrightarrow{AB}=-\dfrac53\vec{\mathbf{a}}+\dfrac53\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{OP}=\overrightarrow{OA}+\overrightarrow{AP}=5\vec{\mathbf{a}}-\dfrac53\vec{\mathbf{a}}+\dfrac53\vec{\mathbf{b}}=\dfrac{10}{3}\vec{\mathbf{a}}+\dfrac53\vec{\mathbf{b}}=\dfrac53(2\vec{\mathbf{a}}+\vec{\mathbf{b}})$ ، إذن $k=\dfrac53$",
  truth=lambda: (lambda P_: solve(list(P_ - kq17*Matrix([2, 1])), kq17, dict=True)[0][kq17])(Matrix([5, 0]) + R(1, 3)*(Matrix([0, 5]) - Matrix([5, 0]))),
  figure=figure('f17q41', poly_fig(TRI41_17, [('A', 'B')], [('O', 'A', r'$5\vec{\mathbf{a}}$', (-0.75, 0.0)), ('O', 'B', r'$5\vec{\mathbf{b}}$', (-0.2, -0.5))],
                                   {'O': (-0.32, -0.2), 'A': (-0.1, 0.14), 'B': (0.1, -0.12), 'P': (0.1, 0.08)}, dashed=[('O', 'P')]), 3.6, 2.6),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v11] 2025 #16: p a - q b equals a given vector, a has a zero component that hands over q at once -> p + q; here the
# directive's other question p - q, with the zero in the z component of a and q negative; options = the model's list:
# +-(p - q), +-(p + q) (difference vs sum x sign; the q sign slip gives p + q)
Q('f17q42', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{a}}=\langle 1,\,3,\,0\rangle$ ، $\vec{\mathbf{b}}=\langle 2,\,-1,\,4\rangle$ ، وكان: $p\vec{\mathbf{a}}-q\vec{\mathbf{b}}=\langle 6,\,11,\,4\rangle$ ، حيث $p,\ q$ ثابتان، فإنّ قيمة $p-q$ هي:",
  [O('5', 5), O('-5', -5), O('3', 3), O('-3', -3)],
  r"$p\vec{\mathbf{a}}-q\vec{\mathbf{b}}=\langle p-2q,\ 3p+q,\ -4q\rangle=\langle 6,\,11,\,4\rangle$" "\n"
  r"من المركبة الثالثة: $-4q=4 \Rightarrow q=-1$ ، ومن الأولى: $p+2=6 \Rightarrow p=4$ (ومن الثانية: $12-1=11$ ✔) ، إذن $p-q=5$",
  truth=lambda: (lambda s_: s_[p17] - s_[q17])(solve(list(p17*V(1, 3, 0) - q17*V(2, -1, 4) - V(6, 11, 4)), [p17, q17], dict=True)[0]),
  tag='المتجهات: إيجاد معاملين'),
# [L5] 2023s #18: F the foot of the perpendicular from P to the line -> PF in terms of t (the first step of finding F);
# here a direction with a negative middle component and P below the xy-plane, every component of PF depending on t;
# options = F - P, F + P, the constant part reversed (P - r0 + t d), P used as the line's point (P + t d)
Q('f17q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 4,\,-1,\,-3\rangle+t\langle 1,\,-3,\,2\rangle$ معادلة متجهة للمستقيم $l$ ، و $P(1,\,2,\,-5)$ نقطة غير واقعة عليه، وكانت النقطة $F$ مسقط العمود من النقطة $P$ على المستقيم $l$ ، فإنّ $\overrightarrow{PF}$ هو:",
  [O(r'\langle 3+t,\,-3-3t,\,2+2t\rangle', Tuple(3 + t, -3 - 3*t, 2 + 2*t), 'vec'), O(r'\langle 5+t,\,1-3t,\,-8+2t\rangle', Tuple(5 + t, 1 - 3*t, -8 + 2*t), 'vec'),
   O(r'\langle -3+t,\,3-3t,\,-2+2t\rangle', Tuple(-3 + t, 3 - 3*t, -2 + 2*t), 'vec'), O(r'\langle 1+t,\,2-3t,\,-5+2t\rangle', Tuple(1 + t, 2 - 3*t, -5 + 2*t), 'vec')],
  r"النقطة $F$ على المستقيم، فإحداثياتها $F(4+t,\ -1-3t,\ -3+2t)$" "\n"
  r"$\overrightarrow{PF}=F-P=\langle 4+t-1,\ -1-3t-2,\ -3+2t+5\rangle=\langle 3+t,\,-3-3t,\,2+2t\rangle$",
  truth=T3(V(4, -1, -3) + t*V(1, -3, 2) - V(1, 2, -5)), tag='مسقط العمود من نقطة على مستقيم'),
# [D3] 2023s #19: u . c with u = AB built from two points; here c written with i, j, k (published: c in brackets);
# options = AB or BA x a sign slip in one product ((-4)(-2) taken as -8), as f6q44
Q('f17q44', U6[3], 'easy',
  r"إذا كانت: $A(-2,\,3,\,1)$ ، $B(1,\,-1,\,2)$ ، وكان: $\vec{\mathbf{u}}=\overrightarrow{AB}$ ، $\vec{\mathbf{c}}=3\hat{i}-2\hat{j}-5\hat{k}$ ، فإنّ $\vec{\mathbf{u}}\cdot\vec{\mathbf{c}}$ يساوي:",
  [O('12', 12), O('-12', -12), O('-4', -4), O('4', 4)],
  r"$\vec{\mathbf{u}}=\overrightarrow{AB}=\langle 1+2,\ -1-3,\ 2-1\rangle=\langle 3,\,-4,\,1\rangle$ ، و $\vec{\mathbf{c}}=\langle 3,\,-2,\,-5\rangle$" "\n"
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{c}}=3(3)+(-4)(-2)+1(-5)=9+8-5=12$",
  truth=(V(1, -1, 2) - V(-2, 3, 1)).dot(V(3, -2, -5)), tag='الضرب القياسي ومتجهات بين نقاط'),
# [n21-45] NEW idea (not in papers 1-10; first form f21q45): the dot product of two side vectors of a regular figure from the definition
# u . v = |u||v| cos(theta), no coordinates; here a side and a diagonal of a square, AB . BD in the square ABCD with side 4: the vectors
# follow each other head to tail, so the angle between them is 135 (not the interior 45), and |BD| = 4 sqrt2 -> 4(4 sqrt2) cos 135 = -16
# (f21q45: AB . BC in an equilateral triangle); source: as f21q45 (the 2008 book, the definition of the dot product and the angle between
# two vectors drawn from one point); template 2025 #20 / 2024s #20 (the dot product, the magnitudes and the angle linked by the
# definition): options = 2x2 grid: the angle 135 or the interior 45 (sign) x the diagonal 4 sqrt2 or the side 4 taken for |BD|
Q('f17q45', U6[3], 'medium',
  r"إذا كان $ABCD$ مربعًا طول ضلعه $4$ وحدات، فإنّ $\overrightarrow{AB}\cdot\overrightarrow{BD}$ يساوي:",
  [O('-16', -16), O('16', 16), O(r'-8\sqrt{2}', -8*sqrt(2)), O(r'8\sqrt{2}', 8*sqrt(2))],
  r"الزاوية بين متجهين تُقاس عندما يبدآن من النقطة نفسها؛ $\overrightarrow{AB}$ و $\overrightarrow{BD}$ متتاليان، و $\angle ABD=45^{\circ}$ ، فالزاوية بينهما $180^{\circ}-45^{\circ}=135^{\circ}$" "\n"
  r"$|\overrightarrow{BD}|=4\sqrt2$ (قطر المربع) ، و $\overrightarrow{AB}\cdot\overrightarrow{BD}=4\times4\sqrt2\times\cos135^{\circ}=16\sqrt2\times\left(-\dfrac{\sqrt2}{2}\right)=-16$",
  truth=(lambda A_, B_, D_: (B_ - A_).dot(D_ - B_))(V(0, 0, 0), V(4, 0, 0), V(0, 4, 0)),
  tag='الضرب القياسي بمعلومية المقدارين والزاوية'),
# ---------------- unit 7
# [G2] 2023 #21: P(X > k) for a given geometric variable (the model: Geo(0.6), P(X > 2) = 0.16); use 1, in a context (an archer shoots until
# the first hit, p = 0.3, more than three arrows: P(X > 3) = 0.7^3; published: Geo(0.6) P(X > 3), Geo(0.1) P(X > 2) without context; p = 0.4
# with k = 2 would be the model with p and 1 - p swapped); options = q^3, q^2 p (P(X = 3)), 1 - q^3 (the complement P(X <= 3)), q^4 (one
# failure too many)
Q('f17q46', U7[1], 'medium',
  r"يُطلق رامٍ سهامه نحو هدف سهمًا تلو الآخر، ويتوقّف عند أوّل سهم يُصيب الهدف. إذا كان احتمال إصابته الهدف في الرمية الواحدة $0.3$ ، فإنّ احتمال أن يحتاج الرامي إلى أكثر من ثلاثة سهام هو:",
  [D('0.343'), D('0.147'), D('0.657'), D('0.2401')],
  r"$X\sim Geo(0.3)$ ، و «أكثر من ثلاثة سهام» تعني $X>3$: الأسهم الثلاثة الأولى تخطئ الهدف: $P(X>3)=(1-0.3)^3=(0.7)^3=0.343$",
  truth=1 - sum(geo(R(3, 10), k_) for k_ in range(1, 4)), tag='التوزيع الهندسي: احتمال «أكبر من»'),
# [n26-47] NEW idea (not in papers 1-10; first form f26q47): the distribution of X with its parameters from a context (a fixed number n of
# independent trials, X = the number of successes -> B(n, p)); here X counts the COMPLEMENT of the rate given: a vaccine protects 90 % of
# those who take it, 15 people, X = the number NOT protected -> B(15, 0.1) (f26q47: X counts the people with the given rate 30 %,
# B(12, 0.3)); source: as f26q47 (the 2008 book, unit 7 lesson 1, writing X ~ B(n, p) and X ~ Geo(p) from a context); template 2025 #21
# (which experiment is geometric): options = 2x2 grid: binomial or geometric x p = 0.1 (the event X counts) or the printed rate 0.9
Q('f17q47', U7[1], 'easy',
  r"إذا كانت نسبة الذين يحميهم لقاح من مرض معيّن $90\%$ ممّن يتلقّونه، واختير $15$ شخصًا ممّن تلقّوا اللقاح عشوائيًّا، وكان المتغيّر العشوائي $X$ يدلّ على عدد الذين **لا** يحميهم اللقاح منهم، فإنّ توزيع المتغيّر العشوائي $X$ هو:",
  [T(r'$X\sim B(15,\,0.1)$', Tuple(BIN17, 15, R(1, 10))), T(r'$X\sim B(15,\,0.9)$', Tuple(BIN17, 15, R(9, 10))),
   T(r'$X\sim Geo(0.1)$', Tuple(GEO17, R(1, 10))), T(r'$X\sim Geo(0.9)$', Tuple(GEO17, R(9, 10)))],
  r"عدد المحاولات ثابت ($n=15$ شخصًا)، والمحاولات مستقلة، ولكلٍّ منها نتيجتان، و $X$ يعدّ الذين لا يحميهم اللقاح، فالنجاح هنا «لا يحميه اللقاح»" "\n"
  r"احتمال النجاح $p=1-0.9=0.1$ ، إذن $X\sim B(15,\,0.1)$",
  truth=lambda: (lambda n_, p_: Tuple(BIN17, n_, p_))(15, 1 - R(90, 100)),
  tag='تحديد توزيع المتغير العشوائي ومعلمتيه'),
# [n28-49] NEW idea (not in papers 1-10; first form f28q49): comparing marks from different normal distributions by their standard (z)
# scores; here FOUR marks, each in its own exam, and the option is the mark itself: 74 in N(68, 9) has z = 2, the best (f28q49: two
# subjects of one student, z = 1.5 and 2; f11q49: lower is better; f23q50: both below the means); source: as f28q49 (the 2008 book, the
# standard normal distribution: z-scores compare values of different distributions); template 2023s #25 / 2024 #24 (a z-score from
# N(mu, sigma^2) with the variance in the stem): options = list: the largest z (right), the largest raw mark (91: z = 1.5), the largest
# distance from the mean (79: 12, z = 4/3), the largest quotient by the variance instead of sigma (63: 3/4, z = 1.5)
IndexQ('f17q48', U7[2], 'medium',
  r"تقدّم أربعة طلبة لأربعة امتحانات مختلفة، وتتبع علامات المتقدّمين لكلّ امتحان توزيعًا طبيعيًّا. أيُّ الآتية تُمثّل الأداء الأفضل مقارنةً بالمتقدّمين للامتحان نفسه؟",
  [T(r'العلامة $74$ في امتحان علاماته $N(68,\,9)$', (74, 68, 9)), T(r'العلامة $91$ في امتحان علاماته $N(85,\,16)$', (91, 85, 16)),
   T(r'العلامة $79$ في امتحان علاماته $N(67,\,81)$', (79, 67, 81)), T(r'العلامة $63$ في امتحان علاماته $N(60,\,4)$', (63, 60, 4))],
  r"$z=\dfrac{x-\mu}{\sigma}$ و $\sigma$ هو الجذر التربيعي للتباين: $\dfrac{74-68}{3}=2$ ، $\dfrac{91-85}{4}=1.5$ ، $\dfrac{79-67}{9}=\dfrac43$ ، $\dfrac{63-60}{2}=1.5$" "\n"
  r"أكبر قيمة معيارية $z=2$ ، إذن العلامة $74$ تُمثّل الأداء الأفضل",
  truth=lambda vals: (lambda zs_: only(vals, lambda v_: (v_[0] - v_[1])/sqrt(v_[2]) == max(zs_)))([(m_ - mu_)/sqrt(var_) for m_, mu_, var_ in vals]),
  tag='التوزيع الطبيعي: المقارنة بالقيم المعيارية'),
# [N5] 2023 #25: x from a given probability with the table; use 1: P(X < x) above 0.5, N(45, 36), P(X < x) = 0.6915 ->
# z = 0.5 -> x = 48 (f9q50 took N(65, 25) with 0.9192); options = mu + z sigma, the z itself, z sigma (mu forgotten),
# mu + z sigma^2 (the variance used)
Q('f17q49', U7[2], 'medium',
  r"إذا كان: $X\sim N(45,\,36)$ ، فإنّ قيمة $x$ التي تُحقّق $P(X<x)=0.6915$ هي:",
  [D('48'), D('0.5'), D('3'), D('63')],
  r"من الجدول: $P(Z<0.5)=0.6915$ ، إذن $z=0.5$ ، و $\sigma=\sqrt{36}=6$" "\n"
  r"$\dfrac{x-45}{6}=0.5 \Rightarrow x=45+6(0.5)=48$",
  truth=lambda: 45 + 6*[z_ for z_ in ZS17 if Ph(z_) == R('0.6915')][0],
  lead=ztable_note([49, 50], *ZS17), group=2, tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
# [N7] 2026 #50: sigma from the percentage above a value (N(3.2, sigma^2), 2 % above 4 kg, closest table entry, two
# decimals); use 1: a percentage ABOVE a value, in a new context (basketball players' heights: 10 % taller than 205 cm,
# P(Z < z) = 0.90 -> closest entry 1.28; published 3 %, 1 %, 4 % above); options = sigma, the z itself, d z, z/d
Q('f17q50', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(196,\,\sigma^2)$ على أطوال لاعبي كرة السلة (بالسنتيمتر) في أحد الدوريات المحلية. إذا كانت أطوال $10\%$ من اللاعبين تزيد على $205\ \text{cm}$ ، فإنّ قيمة الانحراف المعياري لأطوال اللاعبين (مُقرَّبًا إلى أقرب منزلتين عشريتين) هي:",
  [D('7.03', 'cm'), D('1.28', 'cm'), D('11.52', 'cm'), D('0.14', 'cm')],
  r"$P(X<205)=0.90$ ، وأقرب قيمة في الجدول $P(Z<1.28)=0.8997$ ، إذن $z=1.28$" "\n"
  r"$\dfrac{205-196}{\sigma}=1.28 \Rightarrow \sigma=\dfrac{9}{1.28}\approx7.03\ \text{cm}$",
  truth=lambda: R(str(round(float(9/zclosest(R(9, 10), ZS17)), 2))), tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
]
