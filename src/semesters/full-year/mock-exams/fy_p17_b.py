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
# [c1] 2026 #29: dy/dx = e^(3x) - e^(-x) is the slope of a curve through (0, c); here the directive's other form a^x - e^(-x):
# 2^x - e^(-x) through (0, 1) (published: e^(5x), e^(4x), e^(2x), e^(x/2) with -e^(-x), and e^x + 4e^(-2x)); options =
# 2x2: the integral of 2^x divided or multiplied by ln 2 (each row with the constant its own working gives) x the sign of
# the constant (the model's second switch)
IndexQ('f17q28', U5[1], 'medium',
  F(r"يُمثّل الاقتران: $\dfrac{dy}{dx}=«0»$ ميل المماس لمنحنى الاقتران $y$. إذا كان منحنى $y$ يمرّ بالنقطة $(0,\,1)$ ، فإنّ قاعدة الاقتران $y$ هي:", (r'2^{x}-e^{-x}', 2**x - exp(-x))),
  [O(r'y=\frac{2^{x}}{\ln 2}+e^{-x}-\frac{1}{\ln 2}', 2**x/log(2) + exp(-x) - 1/log(2), 'eq'),
   O(r'y=\frac{2^{x}}{\ln 2}+e^{-x}+\frac{1}{\ln 2}', 2**x/log(2) + exp(-x) + 1/log(2), 'eq'),
   O(r'y=2^{x}\ln 2+e^{-x}-\ln 2', 2**x*log(2) + exp(-x) - log(2), 'eq'),
   O(r'y=2^{x}\ln 2+e^{-x}+\ln 2', 2**x*log(2) + exp(-x) + log(2), 'eq')],
  r"$y=\displaystyle\int\left(2^x-e^{-x}\right)dx=\frac{2^x}{\ln2}+e^{-x}+C$ ، و $y(0)=\dfrac{1}{\ln2}+1+C=1 \Rightarrow C=-\dfrac{1}{\ln2}$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, 2**x - exp(-x), 0, 1)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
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
# [p1] 2024s #6: P' = -0.42 e^(-0.06t), P(0) = 548 -> P(t); use 1: decay, in a new context (the chlorine concentration in
# a swimming pool after it is treated): K' = -0.15 e^(-0.05t), K(0) = 4 mg/L; options = the model's grid: decimal slip in
# 0.15/0.05 (3 vs 0.3) x the constant adjusted with e^0 = 1 or taken as the initial value
IndexQ('f17q30', U5[1], 'medium',
  F(r"في دراسة لتغيّر تركيز الكلور في مياه أحد المسابح بعد معالجتها، تبيّن أنّ تركيز الكلور $K(t)$ (بالملّيغرام لكلّ لتر) يتغيّر بمعدّل $K'(t)=«0»$ ، حيث $t$ الزمن بالساعات منذ معالجة المياه. إذا كان تركيز الكلور في المياه لحظة معالجتها $4$ ملّيغرامات لكلّ لتر، فإنّ قاعدة الاقتران $K(t)$ هي:", (r'-0.15e^{-0.05t}', -R(15, 100)*exp(-R(5, 100)*t))),
  [O(r'K(t)=3e^{-0.05t}+1', 3*exp(-R(5, 100)*t) + 1, 'eq'), O(r'K(t)=3e^{-0.05t}+4', 3*exp(-R(5, 100)*t) + 4, 'eq'),
   O(r'K(t)=0.3e^{-0.05t}+3.7', R(3, 10)*exp(-R(5, 100)*t) + R(37, 10), 'eq'), O(r'K(t)=0.3e^{-0.05t}+4', R(3, 10)*exp(-R(5, 100)*t) + 4, 'eq')],
  r"$K(t)=\displaystyle\int-0.15e^{-0.05t}dt=\frac{-0.15}{-0.05}e^{-0.05t}+C=3e^{-0.05t}+C$ ، و $K(0)=3+C=4 \Rightarrow C=1$",
  truth=lambda vals: only(vals, lambda N_: ode_t_ok(N_, -R(15, 100)*exp(-R(5, 100)*t), 0, 4)),
  tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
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
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36: washers from a figure; use 1: a
# line above a parabola with the whole region lifted off the x-axis, y = x + 2 above y = x^2 + 2 on [0, 1], so the inner
# radius is never zero (published pairs: sqrt x and x, sqrt x and x^2, 2x and x^2, x + 1 and (x - 1)^2, x and x^3,
# 3 - x^2 and x^2 + 1, 5 - x^2 and x + 3, x^2 and y = 1, 9 - x^2 and y = 5, x and 1/x, 2x - x^2 and x^2, sqrt x and
# y = 1); options = pi times the integral of (f^2 - g^2) (4pi/5), pi times the integral of (f - g)^2 (pi/30), pi
# forgotten, the subtraction in the wrong order
Q('f17q36', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'x+2', x + 2), (r'x^{2}+2', x**2 + 2)),
  [O(r'\frac{4\pi}{5}', 4*pi/5), O(r'\frac{\pi}{30}', pi/30), O(r'\frac{4}{5}', R(4, 5)), O(r'-\frac{4\pi}{5}', -4*pi/5)],
  r"التقاطع: $x+2=x^2+2 \Rightarrow x(x-1)=0$ ، أي عند $x=0$ و $x=1$ ، و $f\ge g$ بينهما" "\n"
  r"$V=\pi\displaystyle\int_0^1\left((x+2)^2-(x^2+2)^2\right)dx=\pi\int_0^1\left(4x-3x^2-x^4\right)dx=\pi\left(2-1-\frac15\right)=\frac{4\pi}{5}$",
  truth=(lambda r_: pi*integrate((x + 2)**2 - (x**2 + 2)**2, (x, r_[0], r_[1])))(sorted(solve(Eq(x + 2, x**2 + 2), x))),
  figure=figure('f17q36', bare_fill([(x + 2, '#1f5fbf'), (x**2 + 2, '#d04a1a')], (x + 2, x**2 + 2, 0, 1), (-0.65, 1.75), (-0.3, 3.9),
                                    [(-0.42, 1.12, r'$f(x)$', '#1f5fbf'), (-0.62, 2.62, r'$g(x)$', '#d04a1a')]), 3.6, 2.8),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [e3] 2023s #13: dy/dx = tan x - x e^(-x^2) through (0, 0) (trig + an f' e^f term); use 2: here sin x - 4x e^(-2x^2)
# through (0, 3) (sin, whose antiderivative -cos x is -1 at 0, so the trig sign changes the constant; the exponential
# term is the whole derivative of e^(-2x^2), minus sign included); options = 2x2: the trig antiderivative -cos x or cos x
# (each with the constant that fits the point) x sign of the constant
Q('f17q37', U5[6], 'easy',
  F(r"إذا كانت: $\dfrac{dy}{dx}=«0»$ ، فإنّ الحلّ الخاص الذي يُحقّق النقطة $(0,\,3)$ هو:", (r'\sin x-4xe^{-2x^{2}}', sin(x) - 4*x*exp(-2*x**2))),
  [O(r'y=-\cos x+e^{-2x^{2}}+3', -cos(x) + exp(-2*x**2) + 3, 'eq'), O(r'y=-\cos x+e^{-2x^{2}}-3', -cos(x) + exp(-2*x**2) - 3, 'eq'),
   O(r'y=\cos x+e^{-2x^{2}}+1', cos(x) + exp(-2*x**2) + 1, 'eq'), O(r'y=\cos x+e^{-2x^{2}}-1', cos(x) + exp(-2*x**2) - 1, 'eq')],
  r"$y=\displaystyle\int\left(\sin x-4xe^{-2x^2}\right)dx=-\cos x+e^{-2x^2}+C$ (مشتقة $-2x^2$ هي $-4x$)" "\n"
  r"عند $(0,\,3)$: $3=-\cos0+e^0+C=-1+1+C \Rightarrow C=3$ ، إذن $y=-\cos x+e^{-2x^2}+3$",
  truth=lambda: (lambda F_: F_ + 3 - F_.subs(x, 0))(integrate(sin(x) - 4*x*exp(-2*x**2), x)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [VP] 2026 #39-40 (two items under one shared stem), form 1 of this set: A, B given and C(., ., k) -> the point D with
# AB = DC ; k > 0 from |BC| = sqrt 26. Item 1 is answerable without k's value: its options carry k.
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
# [VP] 2026 #40, item 2: |BC| = sqrt 26 with k > 0 -> k; options = positive values (as f12q39): the right root, the (k + 2)
# sign slip (k - 2 = 3: 5), the root before subtracting 2 (k + 2 = 3 read as k: 3), no square root taken (k + 2 = 9: 7)
Q('f17q39', U6[1], 'medium',
  r"إذا كان: $|\overrightarrow{BC}|=\sqrt{26}$ ، فإنّ قيمة الثابت $k$ ، حيث $k>0$ ، هي:",
  [O('1', 1), O('5', 5), O('3', 3), O('7', 7)],
  r"$\overrightarrow{BC}=C-B=\langle 1,\,-4,\,k+2\rangle$ ، و $1+16+(k+2)^2=26 \Rightarrow (k+2)^2=9 \Rightarrow k+2=\pm3$" "\n"
  r"$k=1$ أو $k=-5$ ، وبما أن $k>0$ فإن $k=1$",
  truth=lambda: [s_ for s_ in solve((C38_17 - B38_17).dot(C38_17 - B38_17) - 26, kk17) if s_ > 0][0],
  tag='المتجهات: المقدار وإيجاد ثابت (نص مشترك)'),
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
# [D8] E (expected: the angle between two vectors given by components), template 2025 #20; use 2: an obtuse special angle,
# here 5pi/6 (published: 45 degrees and 2pi/3 by components; f16q45 takes 30 degrees), the vectors written with i, j, k:
# u = i - k, v = -i + j + 2k, u . v = -3, |u| = sqrt 2, |v| = sqrt 6, cos = -3/(2 sqrt 3) = -sqrt3/2; options = special
# angles: the sign of the cosine dropped (pi/6), sqrt3/2 read as a sine (2pi/3), both (pi/3)
Q('f17q45', U6[3], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\hat{i}-\hat{k}$ ، $\vec{\mathbf{v}}=-\hat{i}+\hat{j}+2\hat{k}$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ هو:",
  [O(r'\frac{5\pi}{6}', 5*pi/6), O(r'\frac{\pi}{6}', pi/6), O(r'\frac{2\pi}{3}', 2*pi/3), O(r'\frac{\pi}{3}', pi/3)],
  r"$\vec{\mathbf{u}}=\langle 1,\,0,\,-1\rangle$ ، $\vec{\mathbf{v}}=\langle -1,\,1,\,2\rangle$ ، و $\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=-1+0-2=-3$" "\n"
  r"$|\vec{\mathbf{u}}|=\sqrt2$ ، $|\vec{\mathbf{v}}|=\sqrt6$ ، و $\cos\theta=\dfrac{-3}{\sqrt2\,\sqrt6}=\dfrac{-3}{2\sqrt3}=-\dfrac{\sqrt3}{2} \Rightarrow \theta=\dfrac{5\pi}{6}$",
  truth=ang(V(1, 0, -1), V(-1, 1, 2)), tag='الزاوية بين متجهين'),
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
# [B1] 2026 #47: quality control, 7 chips, 10 % defective, rejected when 2 or more are defective (0.1497); use 1: rejected
# if 2 or more, in a new context and a new rate (a seed company: 5 seeds from each bag, 20 % do not germinate); options as
# the model = P(X >= 2), P(X <= 1), P(X = 0), P(X >= 1)
Q('f17q47', U7[1], 'medium',
  r"تفحص شركة لإنتاج البذور عيّنة عشوائية مكوّنة من $5$ بذور من كلّ كيس قبل بيعه، ويُرفَض الكيس إذا وُجدت في العيّنة بذرتان غير صالحتين للإنبات فأكثر. إذا كانت نسبة البذور غير الصالحة للإنبات في إنتاج الشركة $20\%$ ، فإنّ احتمال رفض الكيس هو تقريبًا:",
  [D('0.2627'), D('0.7373'), D('0.3277'), D('0.6723')],
  r"$X\sim B(5,\,0.2)$: $P(X\ge2)=1-(0.8)^5-5(0.2)(0.8)^4=1-0.32768-0.4096=0.26272\approx0.2627$",
  truth=r4(1 - binom(5, R(1, 5), 0) - binom(5, R(1, 5), 1)), tag='توزيع ذي الحدين: احتمال «على الأقل»'),
# [N2] 2023 #24 family: the empirical rule with the curve figure and the note; sixth use: the value above which 16 % of the
# data lie (mu + sigma; f4q48 took the value below which 97.5 % lie, mu + 2 sigma), car speeds on a highway N(90, 8^2) km/h;
# options = neighbouring band values: mu + sigma (16 % above), mu + 2 sigma (2.5 % above), mu (50 %), mu - sigma (84 %
# above: the side switched)
Q('f17q48', U7[2], 'easy',
  r"تتوزّع سرعات السيارات على أحد الطرق الخارجية توزيعًا طبيعيًّا وسطه الحسابي $90\ \text{km/h}$ وانحرافه المعياري $8\ \text{km/h}$. السرعة التي تزيد عليها سرعات $16\%$ من السيارات هي:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O('98', 98, units='km/h'), O('106', 106, units='km/h'), O('90', 90, units='km/h'), O('82', 82, units='km/h')],
  r"$16\%=13.5\%+2.35\%+0.15\%$ ، أي المساحة على يمين $\mu+\sigma$" "\n" r"$\mu+\sigma=90+8=98\ \text{km/h}$",
  truth=lambda: 90 + 8*[k_ for k_ in range(-3, 4) if R(1, 2) - (emp(0, k_) if k_ >= 0 else -emp(k_, 0)) == R(16, 100)][0],
  figure=figure('f17q48', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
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
