"""Full-year mock paper 1, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap1 = Symbol('a', positive=True)
mu1 = Symbol('mu', positive=True)
u32_1 = x**2 - 3*x + 3                                   # item 32: positive for every x, so the fourth root is real
Nf1 = Function('N')
N37_1 = dsolve(Eq(Nf1(t).diff(t), Nf1(t)*(2 - t/2)), Nf1(t), ics={Nf1(0): 30}).rhs
G1, H1 = V(2, 2, -1), V(3, 0, 1)                         # items 38-39 (shared stem), K(a, -4, b)
A41_1, B41_1 = V(8, -9, -5), V(-4, 15, 7)
c41_1 = Matrix(symbols('c1:4'))
ZS1 = (R(1, 10), R(1, 2), 1, R(188, 100), R(189, 100), R(5, 2))  # the one table of items 49-50

B1 = [
# ---------------- unit 5
# [t4] 2024 #1: integral of 3^(-x) + sin(-x); here 6^(-x) + sin(-x) (the model's sin(-x) with a base used nowhere else);
# options = the model's grid: the inner -1 used or forgotten in both terms x ln a in the denominator or missing
Q('f1q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'6^{-x}+\sin(-x)', 6**(-x) + sin(-x))),
  [A(r'-\frac{6^{-x}}{\ln 6}+\cos x+C', -6**(-x)/log(6) + cos(x)), A(r'\frac{6^{-x}}{\ln 6}-\cos x+C', 6**(-x)/log(6) - cos(x)),
   A(r'-6^{-x}+\cos x+C', -6**(-x) + cos(x)), A(r'6^{-x}-\cos x+C', 6**(-x) - cos(x))],
  r"$\displaystyle\int6^{-x}dx=\frac{6^{-x}}{-\ln6}$ ، و $\displaystyle\int\sin(-x)\,dx=\frac{-\cos(-x)}{-1}=\cos x$" "\n"
  r"الناتج: $-\dfrac{6^{-x}}{\ln6}+\cos x+C$",
  truth=6**(-x) + sin(-x), tag='تكامل الاقتران الأسي'),
# [b2] 2024 #4: integral from 0 to 4 of |x - 2| + 1 read from its graph (two triangles and a rectangle); here |x - 3| + 2
# on [0, 6] (legs of 3, so the region is not a shift of the model's); options = list: the right value, the +2 not
# integrated (the two triangles only), the 2 added once, the absolute value dropped (= the rectangle only)
Q('f1q27', U5[1], 'medium',
  F(r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى الاقتران: $f(x)=«0»$ ، فإنّ قيمة $\displaystyle\int_{0}^{6}f(x)\,dx$ هي:", (r'\left|x-3\right|+2', Abs(x - 3) + 2)),
  [O('21', 21), O('9', 9), O('11', 11), O('12', 12)],
  r"المنطقة تحت المنحنى من $0$ إلى $6$: مستطيل مساحته $6\times2=12$ ، وفوقه مثلثان متطابقان مساحة كل منهما $\frac12\times3\times3=\frac92$" "\n"
  r"$\displaystyle\int_0^6f(x)\,dx=12+\frac92+\frac92=21$",
  truth=num(Integral(Abs(x - 3) + 2, (x, 0, 6))),
  figure=figure('f1q27', abs_fig(3, 2, (-0.7, 6.7), (-1.6, 7.7), (-0.6, 6.6), [-1, 1, 2, 3, 4, 5, 6, 7], [1, 2, 3, 4, 5, 6], (4.9, 3.15)), 3.8, 3.2),
  tag='التكامل المحدود: القيمة المطلقة'),
# [g2] 2024 #3: integral from 0 to a of 1/(a + x/2), the parameter cancels. The integrands with x/2, x/3 and x/4 are the
# model's and the two published siblings' (and 1/(ca + x/k) is one of them with a renamed), so here the coefficient
# multiplies x: 1/(a + 2x) on [0, 4a] (chain factor 1/2, ratio 9a : a, answer ln 3); options as the model = two constants
# (right, chain factor forgotten) and two expressions in a (the lower-limit value alone, the upper-limit value alone)
Q('f1q28', U5[1], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{4a}«0»\,dx\ ,\ a>0$ ، هي:", (r'\frac{1}{a+2x}', 1/(a + 2*x))),
  [O(r'\ln 3', log(3)), O(r'\ln 9', log(9)), O(r'\ln\sqrt{a}', log(sqrt(a))), O(r'\ln\left(3\sqrt{a}\right)', log(3*sqrt(a)))],
  r"$\displaystyle\int\frac{1}{a+2x}dx=\frac12\ln(a+2x)$ ، و $\left[\dfrac12\ln(a+2x)\right]_0^{4a}=\dfrac12\ln(9a)-\dfrac12\ln a=\dfrac12\ln9=\ln3$",
  truth=simplify(ig(1/(ap1 + 2*x), (x, 0, 4*ap1))), tag='التكامل المحدود: ناتج لوغاريتمي'),
# [m4] 2025s #7: v = 20 - (2t - 6)^2 and the initial position 4 m -> position after 3 s (the bracket vanishes at the
# asked time); here 10 - (t/2 - 3)^2, s(0) = 3, after 6 s (the inner factor is 1/2: the cube is multiplied by 2/3);
# options = start added or not x chain factor used or forgotten ((t/2 - 3)^3 / 3)
Q('f1q29', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»$ ، حيث $v$ السرعة بالمتر لكل ثانية و $t$ الزمن بالثواني. إذا كان الموقع الابتدائي للجُسيم هو $3\ \text{m}$ ، فإنّ موقع الجُسيم بعد $6$ ثوانٍ هو:", (r'10-\left(\frac{t}{2}-3\right)^{2}', 10 - (t/2 - 3)**2)),
  [O('45', 45, units='m'), O('42', 42, units='m'), O('54', 54, units='m'), O('51', 51, units='m')],
  r"$s(t)=10t-\dfrac23\left(\dfrac t2-3\right)^3+C$ ، و $s(0)=18+C=3 \Rightarrow C=-15$" "\n" r"$s(6)=60-0-15=45\ \text{m}$",
  truth=3 + ig(10 - (t/2 - 3)**2, (t, 0, 6)), tag='الحركة: الموقع بمعلومية الموقع الابتدائي'),
# [o6] E (expected: the antiderivative definition, old curriculum 2023o #2, 2022 #1, 2021s #1: differentiate a given
# indefinite integral), template 2026 #29: here the integral of f = x ln x - x + C -> the rule of f; options = 2x2 grid:
# the product rule right (ln x + 1) or each factor differentiated (1/x) x the derivative -1 of the term -x kept or forgotten
Q('f1q30', U5[1], 'easy',
  F(r"إذا كان: $\displaystyle\int f(x)\,dx=«0»+C$ ، حيث $x>0$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'x\ln x-x', x*log(x) - x)),
  [O(r'f(x)=\ln x', log(x), 'eq'), O(r'f(x)=\ln x+1', log(x) + 1, 'eq'), O(r'f(x)=\frac{1}{x}-1', 1/x - 1, 'eq'), O(r'f(x)=\frac{1}{x}', 1/x, 'eq')],
  r"$f(x)=\big(x\ln x-x\big)'=\ln x+x\cdot\dfrac1x-1=\ln x+1-1=\ln x$",
  truth=diff(x*log(x) - x, x), tag='الاقتران من تكامله غير المحدود'),
# [q1] 2026 #31: x^5 (1 + 1/x)^5 = (x + 1)^5, then the power rule; here x^7 (1 - 3/x)^7 = (x - 3)^7; options = right,
# power not raised, the bracket's power ignored (x^7 - 3x^6 integrated) with either sign
Q('f1q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x^{7}\left(1-\frac{3}{x}\right)^{7}', x**7*(1 - 3/x)**7)),
  [A(r'\frac{1}{8}(x-3)^{8}+C', (x - 3)**8/8), A(r'\frac{1}{7}(x-3)^{7}+C', (x - 3)**7/7),
   A(r'\frac{1}{8}x^{8}-\frac{3}{7}x^{7}+C', x**8/8 - R(3, 7)*x**7), A(r'\frac{1}{8}x^{8}+\frac{3}{7}x^{7}+C', x**8/8 + R(3, 7)*x**7)],
  r"$x^7\left(1-\frac3x\right)^7=\left(x\left(1-\frac3x\right)\right)^7=(x-3)^7$ ، إذن التكامل $=\frac18(x-3)^8+C$",
  truth=x**7*(1 - 3/x)**7, tag='التكامل بالتعويض بعد التبسيط'),
# [l2] 2023s #7: (1 - 2x) times the cube root of (x^2 - x) (the given factor is -f'); here (3 - 2x) times the fourth
# root of x^2 - 3x + 3 (same derivative 2x - 3, positive for every x); options = the model's grid: sign (the factor
# taken as +du) x root index and power swapped
Q('f1q32', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'(3-2x)\sqrt[4]{x^{2}-3x+3}', (3 - 2*x)*u32_1**R(1, 4))),
  [A(r'-\frac{4\sqrt[4]{(x^{2}-3x+3)^{5}}}{5}+C', -R(4, 5)*(u32_1**5)**R(1, 4)), A(r'\frac{4\sqrt[4]{(x^{2}-3x+3)^{5}}}{5}+C', R(4, 5)*(u32_1**5)**R(1, 4)),
   A(r'-\frac{4\sqrt[5]{(x^{2}-3x+3)^{4}}}{5}+C', -R(4, 5)*(u32_1**4)**R(1, 5)), A(r'\frac{4\sqrt[5]{(x^{2}-3x+3)^{4}}}{5}+C', R(4, 5)*(u32_1**4)**R(1, 5))],
  r"$u=x^2-3x+3 \Rightarrow du=(2x-3)\,dx=-(3-2x)\,dx$: $\displaystyle-\int u^{\frac14}du=-\frac45u^{\frac54}+C=-\frac{4\sqrt[4]{(x^2-3x+3)^5}}{5}+C$",
  truth=(3 - 2*x)*u32_1**R(1, 4), tag='التكامل بالتعويض: جذور'),
# [f1] 2026 #33: (x^2 + 3)/(x^3 + x) = 3/x - 2x/(x^2 + 1); second use: a denominator that factors by grouping (the 2025
# essay's form): x^3 - x^2 + 4x - 4 = (x - 1)(x^2 + 4), A = 5, B = -4 (a multiple of 2x, no constant, as in the model);
# options = the model's grid: which ln carries which coefficient x sign of the second term
Q('f1q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x^{2}+4x+20}{x^{3}-x^{2}+4x-4}', (x**2 + 4*x + 20)/(x**3 - x**2 + 4*x - 4))),
  [A(r'5\ln|x-1|-2\ln(x^{2}+4)+C', 5*log(x - 1) - 2*log(x**2 + 4)), A(r'5\ln|x-1|+2\ln(x^{2}+4)+C', 5*log(x - 1) + 2*log(x**2 + 4)),
   A(r'2\ln|x-1|-5\ln(x^{2}+4)+C', 2*log(x - 1) - 5*log(x**2 + 4)), A(r'2\ln|x-1|+5\ln(x^{2}+4)+C', 2*log(x - 1) + 5*log(x**2 + 4))],
  r"$x^3-x^2+4x-4=x^2(x-1)+4(x-1)=(x-1)(x^2+4)$ ، و $\dfrac{x^2+4x+20}{(x-1)(x^2+4)}=\dfrac{A}{x-1}+\dfrac{Bx+D}{x^2+4}$" "\n"
  r"عند $x=1$: $25=5A \Rightarrow A=5$ ، ومعامل $x^2$: $1=A+B \Rightarrow B=-4$ ، والحدّ الثابت: $20=4A-D \Rightarrow D=0$" "\n"
  r"$\displaystyle\int\left(\frac{5}{x-1}-\frac{4x}{x^2+4}\right)dx=5\ln|x-1|-2\ln(x^2+4)+C$",
  truth=(x**2 + 4*x + 20)/(x**3 - x**2 + 4*x - 4), tag='التكامل بالكسور الجزئية: عامل تربيعي'),
# [h4] 2023 #10: 5x cos 5x by parts; here 6x sin 6x (u = x, v = -cos 6x; the published siblings are cosines); options =
# the model's grid: sin and cos swapped in both terms (dv not integrated: v taken as sin 6x, carried through) x sign of
# the second term
Q('f1q34', U5[4], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'6x\sin 6x', 6*x*sin(6*x))),
  [A(r'-x\cos 6x+\frac{1}{6}\sin 6x+C', -x*cos(6*x) + sin(6*x)/6), A(r'-x\cos 6x-\frac{1}{6}\sin 6x+C', -x*cos(6*x) - sin(6*x)/6),
   A(r'x\sin 6x+\frac{1}{6}\cos 6x+C', x*sin(6*x) + cos(6*x)/6), A(r'x\sin 6x-\frac{1}{6}\cos 6x+C', x*sin(6*x) - cos(6*x)/6)],
  r"بالأجزاء: $u=x$ ، $dv=6\sin6x\,dx \Rightarrow v=-\cos6x$" "\n"
  r"$\displaystyle\int6x\sin6x\,dx=-x\cos6x+\int\cos6x\,dx=-x\cos6x+\frac16\sin6x+C$",
  truth=6*x*sin(6*x), tag='التكامل بالأجزاء'),
# [a5] 2026r #8: area under x e^(x^2) between x = 0 and x = 2 (substitution, the 1/2); here x/(x^2 + 2) between x = 1
# and x = 2 (u = x^2 + 2, a logarithm instead of e^u); options = the model's grid: the 1/2 present or not x the lower
# value ln 3 subtracted or added (the model's e^0 = 1 subtracted or added)
Q('f1q35', U5[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين مُنحنى الاقتران: $y=«0»$ والمحور $x$ والمستقيمين: $x=1\ ,\ x=2$ هي:", (r'\dfrac{x}{x^{2}+2}', x/(x**2 + 2))),
  [O(r'\frac{1}{2}\ln 2', log(2)/2), O(r'\ln 2', log(2)), O(r'\frac{1}{2}\ln 18', log(18)/2), O(r'\ln 18', log(18))],
  r"$u=x^2+2 \Rightarrow du=2x\,dx$ ، والحدود: $x=1\to u=3$ ، $x=2\to u=6$" "\n"
  r"$\displaystyle\int_1^2\frac{x}{x^2+2}\,dx=\frac12\int_3^6\frac{du}{u}=\frac12\left(\ln6-\ln3\right)=\frac12\ln2$",
  truth=ig(x/(x**2 + 2), (x, 1, 2)), tag='المساحة بين منحنى والمحور x'),
# [a8] E (expected: the area between two curves from their formulas, essays 2023s Q2b (x^2 + 2 and 12 - 9/x^2) and
# 2025s Q2b), template 2026 #35 (the area under 4/x, a logarithm): here the line 4 - x and the curve 3/x, meeting at
# x = 1 and x = 3; options = 2x2 grid: the curves in the right or the wrong order (negative) x F(1) subtracted or dropped
# (taken as zero because ln 1 = 0)
Q('f1q36', U5[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»\ ,\ x>0$ (بالوحدات المربعة) هي:", (r'4-x', 4 - x), (r'\dfrac{3}{x}', 3/x)),
  [O(r'4-3\ln 3', 4 - 3*log(3)), O(r'3\ln 3-4', 3*log(3) - 4), O(r'\frac{15}{2}-3\ln 3', R(15, 2) - 3*log(3)), O(r'3\ln 3-\frac{15}{2}', 3*log(3) - R(15, 2))],
  r"التقاطع: $4-x=\dfrac3x \Rightarrow x^2-4x+3=0 \Rightarrow (x-1)(x-3)=0$ ، أي عند $x=1$ و $x=3$ ، و $f\ge g$ بينهما" "\n"
  r"$\displaystyle\int_1^3\left(4-x-\frac3x\right)dx=\left[4x-\frac{x^2}{2}-3\ln x\right]_1^3=\left(\frac{15}{2}-3\ln3\right)-\frac72=4-3\ln3$",
  truth=(lambda r_: Abs(ig((4 - x) - 3/x, (x, r_[0], r_[1]))))(sorted(solve(Eq(4 - x, 3/x), x))), tag='المساحة بين منحنيين'),
# [e7] E (expected: a population model, 2025 essay Q3b: dN/dt = N(1 - t/2), N(0) = 202 -> N(2)), template 2026r #12
# (separable, through a point): here N(2 - t/2), N(0) = 30 -> N(2) = 30e^3; options = 2x2 grid: the exponent right or
# with the coefficient slip (the integral of t/2 taken as t^2/2) x the initial value as a factor or added
Q('f1q37', U5[6], 'medium',
  F(r"يُمكن نمذجة مُعدّل تغيّر عدد الفراشات في إحدى المحميّات الطبيعية بالمعادلة التفاضلية: $\dfrac{dN}{dt}=N\left(«0»\right)$ ، حيث $N$ عدد الفراشات في المحميّة بعد $t$ شهر من بدء دراسة عليها. إذا كان عدد الفراشات عند بدء الدراسة $30$ فراشة، فإنّ عددها بعد شهرين من بدء الدراسة هو:", (r'2-\frac{1}{2}t', 2 - t/2)),
  [O(r'30e^{3}', 30*E**3), O(r'30e^{2}', 30*E**2), O(r'e^{3}+30', E**3 + 30), O(r'e^{2}+30', E**2 + 30)],
  r"$\dfrac{dN}{N}=\left(2-\dfrac12t\right)dt \Rightarrow \ln N=2t-\dfrac{t^2}{4}+C$ ، و $N(0)=30 \Rightarrow C=\ln30$ ، إذن $N=30e^{2t-\frac{t^2}{4}}$" "\n"
  r"$N(2)=30e^{4-1}=30e^3$",
  truth=N37_1.subs(t, 2), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [VP] 2026 #39-40 (two items under one shared stem), form 3: G, H, K(a, ., b) given -> the unit vector in the direction
# of GH (as 2025 #14) ; a + b when the three points are collinear (as 2026 #42 / 2024 #20).
# Item 1: options = the grid of 2025 #14: normalised or not x GH or HG
Q('f1q38', U6[1], 'easy',
  r"متجه الوحدة في اتجاه $\overrightarrow{GH}$ هو:",
  [vec_opt(R(1, 3), -R(2, 3), R(2, 3)), vec_opt(-R(1, 3), R(2, 3), -R(2, 3)), vec_opt(1, -2, 2), vec_opt(-1, 2, -2)],
  r"$\overrightarrow{GH}=\langle 3-2,\ 0-2,\ 1+1\rangle=\langle 1,\,-2,\,2\rangle$ ، و $|\overrightarrow{GH}|=\sqrt{1+4+4}=3$" "\n"
  r"متجه الوحدة: $\dfrac13\langle 1,\,-2,\,2\rangle=\left\langle \dfrac13,\,-\dfrac23,\,\dfrac23\right\rangle$",
  truth=T3((H1 - G1)/(H1 - G1).norm()), tag='متجه الوحدة (نص مشترك)',
  lead=shared(r"إذا كانت: $G(2,\,2,\,-1),\ H(3,\,0,\,1),\ K(a,\,-4,\,b)$ ثلاث نقاط في الفضاء", 38, 39)),
# [VP] 2026 #39-40, form 3, item 2: G, H, K collinear -> a + b (GK = 3 GH); options = list of values from nameable
# slips: the right sum, b - 1 written for b - (-1) (12), G not added back (a = 3, b = 6: 9), the position vector of K
# taken parallel to GH (a = 2, b = 4: 6)
Q('f1q39', U6[1], 'medium',
  r"إذا كانت النقاط $G,\ H,\ K$ تقع على استقامة واحدة، فإنّ قيمة $a+b$ هي:",
  [O('10', 10), O('12', 12), O('9', 9), O('6', 6)],
  r"$\overrightarrow{GH}=\langle 1,\,-2,\,2\rangle$ ، $\overrightarrow{GK}=\langle a-2,\,-6,\,b+1\rangle$ ، و $\overrightarrow{GK}=k\,\overrightarrow{GH}$: من المركبة الثانية $-6=-2k \Rightarrow k=3$" "\n"
  r"$a-2=3 \Rightarrow a=5$ ، و $b+1=6 \Rightarrow b=5$ ، إذن $a+b=10$",
  truth=lambda: (lambda s_: s_[a] + s_[b])(solve(list((V(a, -4, b) - G1).cross(H1 - G1)), [a, b], dict=True)[0]),
  tag='النقاط على استقامة واحدة'),
# [v2c] 2025 #18: v = <4, a, 6>, u = <-6, 9, b>, u || v -> a; second use: the vectors written with i, j, k and a negative
# ratio (u = -1/2 v); options = the ratio or its reciprocal x sign
Q('f1q40', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=-4\hat{i}+a\hat{j}+2\hat{k}$ ، $\vec{\mathbf{v}}=8\hat{i}+10\hat{j}-4\hat{k}$ ، وكان: $\vec{\mathbf{u}}\parallel\vec{\mathbf{v}}$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('-5', -5), O('5', 5), O('-20', -20), O('20', 20)],
  r"$\vec{\mathbf{u}}=k\vec{\mathbf{v}}$: من $\hat{i}$: $-4=8k \Rightarrow k=-\dfrac12$ (ومن $\hat{k}$: $2=-4k$ ✔)" "\n" r"$a=10k=10\times\left(-\dfrac12\right)=-5$",
  truth=lambda: solve(list(V(-4, a, 2).cross(V(8, 10, -4))), a)[a], tag='توازي المتجهات وإيجاد ثابت'),
# [v8] 2025 #15: TN = (1/3) NM -> N (a quarter of the way); second use, with points A, B and C: AC = (1/3) CB;
# options = the ratio right (1/4) or naive (1/3) x measured from A or from B (every option an integer point)
Q('f1q41', U6[1], 'medium',
  r"إذا كانت: $A(8,\,-9,\,-5)$ ، $B(-4,\,15,\,7)$ ، وكانت النقطة $C$ تقع على $\overline{AB}$ بحيث $\overrightarrow{AC}=\frac{1}{3}\overrightarrow{CB}$ ، فإنّ إحداثيات النقطة $C$ هي:",
  [pt_opt(5, -3, -2), pt_opt(4, -1, -1), pt_opt(-1, 9, 4), pt_opt(0, 7, 3)],
  r"$AC:CB=1:3$ ، إذن $\overrightarrow{AC}=\dfrac14\overrightarrow{AB}=\dfrac14\langle -12,\,24,\,12\rangle=\langle -3,\,6,\,3\rangle$" "\n"
  r"$C=A+\overrightarrow{AC}=(8-3,\ -9+6,\ -5+3)=(5,\,-3,\,-2)$",
  truth=lambda: (lambda s_: T3(c41_1.subs(s_)))(solve(list((c41_1 - A41_1) - (B41_1 - c41_1)/3), list(c41_1), dict=True)[0]),
  tag='تقسيم قطعة مستقيمة بنسبة'),
# [v14a] 2026 #41: cuboid in the ministry's drawing, vertex B given; second use: the vector between two vertices (the
# space diagonal from A to G); options = the order (GA) and one vertex misread each time (A read as E on the floor,
# A read as D on the z-axis)
Q('f1q42', U6[1], 'medium',
  r"في متوازي المستطيلات الآتي، إذا كانت إحداثيات الرأس $B$ هي: $(4,\,6,\,3)$ ، فإنّ الصورة الإحداثية للمتجه $\overrightarrow{AG}$ هي:",
  [vec_opt(-4, 6, -3), vec_opt(4, -6, 3), vec_opt(-4, 6, 0), vec_opt(0, 6, -3)],
  r"من الشكل: $A(4,\,0,\,3)$ (فوق $E$ على ارتفاع $3$) ، و $G(0,\,6,\,0)$ (على المحور $y$)" "\n"
  r"$\overrightarrow{AG}=G-A=\langle 0-4,\ 6-0,\ 0-3\rangle=\langle -4,\,6,\,-3\rangle$",
  truth=T3(V(0, 6, 0) - V(4, 0, 3)), figure=figure('f1q42', iso_box(4, 6, 3), 3.6, 3.2), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [L3] 2025s #17 / 2024 #19: the point where a line meets a coordinate plane (xz here, t = 2); options as the two models,
# all four in the asked plane = 2x2 grid: the sign of t right or slipped x the sign of the product (-2)(t) in x kept or lost
Q('f1q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 5,\,-6,\,1\rangle+t\langle -2,\,3,\,4\rangle$ معادلة متجهة للمستقيم $l$ ، فإنّ إحداثيات نقطة تقاطع المستقيم $l$ مع المستوى $xz$ هي:",
  [pt_opt(1, 0, 9), pt_opt(9, 0, 9), pt_opt(9, 0, -7), pt_opt(1, 0, -7)],
  r"على المستوى $xz$ يكون $y=0$: $-6+3t=0 \Rightarrow t=2$" "\n" r"النقطة: $(5-2(2),\ 0,\ 1+4(2))=(1,\,0,\,9)$",
  truth=lambda: (lambda p_: T3(p_.subs(t, solve(p_[1], t)[0])))(V(5, -6, 1) + t*V(-2, 3, 4)), tag='تقاطع مستقيم مع مستوى إحداثي'),
# [D2] 2023 #20: which figure shows u . v > 0 (the sign of the dot product from the angle); first use: u . v < 0, with
# one obtuse angle among the four panels; options = the four panels (right angle, two acute angles, the obtuse one)
IndexQ('f1q44', U6[3], 'easy',
  r"إذا كان: $\vec{\mathbf{u}},\ \vec{\mathbf{v}}$ متجهين غير صفريين، فأيُّ الأشكال الآتية يكون فيه $\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}<0$؟",
  [T('الشكل (3)', 5*pi/6), T('الشكل (1)', pi/2), T('الشكل (2)', 5*pi/18), T('الشكل (4)', 7*pi/18)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=|\vec{\mathbf{u}}||\vec{\mathbf{v}}|\cos\theta$ ، فإشارته إشارة $\cos\theta$: سالبة للزاوية المنفرجة فقط." "\n"
  r"في الشكل (3) الزاوية $150^\circ$ منفرجة، أمّا $50^\circ$ و $70^\circ$ فجيب تمامهما موجب، و $90^\circ$ تعطي صفرًا.",
  truth=lambda vals: only(vals, lambda th: bool(cos(th) < 0)),
  figure=figure('f1q44', sign_panels([90, 50, 150, 70]), 4.4, 3.0), tag='إشارة الضرب القياسي من الشكل'),
# [D11] E (expected: the foot of the perpendicular from a point to a line, essays 2023-2025), template 2026r #20 (P not
# on l and F the foot of the perpendicular) with the general point handed over as in 2023s #18: PF . d = 0 is one linear
# equation, 6t - 12 = 0; options = 2x2 grid: the sign of t x the t-terms multiplied by the direction components or not
# (4t - 12 = 0, t = 3)
Q('f1q45', U6[3], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle -1,\,4,\,2\rangle+t\langle 2,\,1,\,1\rangle$ معادلة متجهة للمستقيم $l$ ، وكانت النقطة $F(-1+2t,\ 4+t,\ 2+t)$ مسقط العمود من النقطة $P(4,\,5,\,3)$ على المستقيم $l$ ، فإنّ قيمة $t$ هي:",
  [O('2', 2), O('-2', -2), O('3', 3), O('-3', -3)],
  r"$\overrightarrow{PF}=\langle 2t-5,\ t-1,\ t-1\rangle$ ، وهو عمودي على متجه الاتجاه $\langle 2,\,1,\,1\rangle$:" "\n"
  r"$2(2t-5)+(t-1)+(t-1)=0 \Rightarrow 6t-12=0 \Rightarrow t=2$",
  truth=lambda: solve((V(-1, 4, 2) + t*V(2, 1, 1) - V(4, 5, 3)).dot(V(2, 1, 1)), t)[0], tag='مسقط العمود من نقطة على مستقيم'),
# ---------------- unit 7
# [G1] 2026r #21: testing chips until the first defective one, p = 0.1, stops after 3 (0.081; options 0.90, 0.073, 0.09);
# first use: a context with decimals rounded as the ministry does (driving tests until the first pass, p = 0.4);
# options = q^2 p, q p, q^3 p (0.0864, printed 0.086 as the model prints 0.073), q^2
Q('f1q46', U7[1], 'easy',
  r"يتقدّم متدرّب لاختبار القيادة العملي مرّة تلو الأخرى، على أن يتوقّف عند أوّل اختبار ينجح فيه. إذا كان احتمال نجاحه في الاختبار الواحد هو $0.4$ ، فإنّ احتمال أن يتوقّف المتدرّب بعد تقدّمه لـ $3$ اختبارات هو:",
  [D('0.144'), D('0.24'), D('0.086'), D('0.36')],
  r"$X\sim Geo(0.4)$: يتوقّف بعد $3$ اختبارات إذا رسب في الاختبارين الأول والثاني ثم نجح في الثالث: $P(X=3)=(0.6)^2(0.4)=0.144$",
  truth=geo(R(4, 10), 3), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B1] 2026 #47: quality control, 7 chips, 10 % defective, rejected when 2 or more are defective (0.1497); first use:
# rejected if 2 or more, in a new context (8 solar panels, 10 %); options as the model = P(X >= 2), P(X <= 1), P(X = 0),
# P(X >= 1)
Q('f1q47', U7[1], 'medium',
  r"يختار قسم ضبط الجودة في أحد مصانع الألواح الشمسية عيّنة عشوائية مكوّنة من $8$ ألواح من كلّ شحنة لفحصها، وتُرفَض الشحنة إذا وُجد في العيّنة لوحان مَعيبان فأكثر. إذا كانت نسبة الألواح المَعيبة في إنتاج المصنع $10\%$ ، فإنّ احتمال رفض الشحنة هو تقريبًا:",
  [D('0.1869'), D('0.8131'), D('0.4305'), D('0.5695')],
  r"$X\sim B(8,\,0.1)$: $P(X\ge2)=1-(0.9)^8-8(0.1)(0.9)^7\approx1-0.43047-0.38264=0.18689\approx0.1869$",
  truth=r4(1 - binom(8, R(1, 10), 0) - binom(8, R(1, 10), 1)), tag='توزيع ذي الحدين: احتمال «على الأقل»'),
# [N2] 2023s #24 / 2024 #23: the empirical rule with the curve figure and the note; fourth use: the number of items out
# of N expected between two values (mu + sigma and mu + 2 sigma: one band away from the mean); options = neighbouring
# bands times N: 13.5 %, 34 % (the band next to the mean), 47.5 % (from the mean), 2.35 % (the next band)
Q('f1q48', U7[2], 'easy',
  r"يتوزّع الاستهلاك الشهري من الماء لـ $2000$ أسرة في أحد الأحياء توزيعًا طبيعيًّا وسطه الحسابي $20\ \text{m}^3$ وانحرافه المعياري $3\ \text{m}^3$. العدد المتوقَّع للأسر التي يتراوح استهلاكها الشهري بين $23\ \text{m}^3$ و $26\ \text{m}^3$ هو:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O('270', 270), O('680', 680), O('950', 950), O('47', 47)],
  r"$23=20+3=\mu+\sigma$ ، و $26=20+2(3)=\mu+2\sigma$ ، والنسبة بينهما من الشكل $13.5\%$" "\n" r"العدد المتوقَّع: $0.135\times2000=270$ أسرة",
  truth=2000*emp(1, 2), figure=figure('f1q48', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N7] 2026 #50: sigma from the percentage above a value (N(3.2, sigma^2), 2 % above 4 kg, closest table entry, two
# decimals); first use: a percentage ABOVE a value (3 % above 35 L, z = 1.88); options = sigma, the z itself, d z, z/d
Q('f1q49', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(28,\,\sigma^2)$ على كمية الحليب (باللتر) التي تُنتجها البقرة الواحدة يوميًّا في إحدى المزارع. إذا كانت $3\%$ من الأبقار تُنتج أكثر من $35\ \text{L}$ يوميًّا، فإنّ قيمة الانحراف المعياري لكمية الحليب (مُقرَّبًا إلى أقرب منزلتين عشريتين) هي:",
  [D('3.72', 'L'), D('1.88', 'L'), D('13.16', 'L'), D('0.27', 'L')],
  r"$P(X<35)=0.97$ ، وأقرب قيمة في الجدول $P(Z<1.88)=0.9699$ ، إذن $z=1.88$" "\n"
  r"$\dfrac{35-28}{\sigma}=1.88 \Rightarrow \sigma=\dfrac{7}{1.88}\approx3.72\ \text{L}$",
  truth=lambda: R(str(round(float(7/zclosest(R(97, 100), ZS1)), 2))),
  lead=ztable_note([49, 50], *ZS1), group=2, tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
# [N8] 2023s #25: X ~ N(mu, mu^2/4) -> P(X > 2 mu) from the table; second use: P(X < mu/2), with the variance mu^2/25
# (sigma = mu/5, z = -2.5); options = the model's grid: z right (-2.5) or the factor of sigma inverted (-0.1) x the
# complement or the table value
Q('f1q50', U7[2], 'hard',
  r"إذا كان: $X\sim N\left(\mu,\,\dfrac{\mu^{2}}{25}\right)$ ، حيث $\mu>0$ ، فإنّ قيمة $P\left(X<\dfrac{\mu}{2}\right)$ تساوي:",
  [D('0.0062'), D('0.9938'), D('0.4602'), D('0.5398')],
  r"$\sigma=\dfrac{\mu}{5}$ ، و $z=\dfrac{\frac{\mu}{2}-\mu}{\frac{\mu}{5}}=-\dfrac52=-2.5$ ، إذن $P\left(X<\dfrac{\mu}{2}\right)=P(Z<-2.5)=1-0.9938=0.0062$",
  truth=lambda: Ph(simplify((mu1/2 - mu1)/sqrt(mu1**2/25))), tag='التوزيع الطبيعي: حساب احتمال'),
]
