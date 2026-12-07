"""Full-year mock paper 25, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] (or [n25-<item>] for an idea no item of papers 1-20 uses) and names its model: 2026 = the 2008-generation paper
(items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2 (s = supplementary); E = expected (a 2008-book skill the
ministry has not asked yet), written with a ministry template and no harder than the ministry items of its lesson."""
from s2_helpers import *
from u6_helpers import iso_box, pair_opt, ijk, ijk_opt, vec_opt, on_line, par, ang
from u7_helpers import zclosest
import numpy as np

k25 = Symbol('k')
a25, b25 = Symbol('a'), Symbol('b')
DEG25 = {'circ': 1}
ZS25 = (R(1, 4), 1, R(111, 100), R(3, 2), R(12, 5))      # the one table of items 48-50
L43_25 = ((5, -3, 0), (-2, 1, 4))                          # item 43: the line's point and direction


def cube_fig25():
    """item 45: the cube of edge 4 with the dashed diagonals OA and OF; the label O moved up-right of O (between OD and OG),
    because iso_box puts it below-right, where the diagonal OF runs"""
    base_ = iso_box(4, 4, 4, segs=[((0, 0, 0), (4, 0, 4)), ((0, 0, 0), (4, 4, 0))])
    def draw(fig, ax):
        base_(fig, ax)
        for tx_ in ax.texts:
            if tx_.get_text() == '$O$':
                tx_.set_position((0.36, 0.26))
    return draw


def para_ok25(e_):
    """item 43: the parametric option e_ = (x(t), y(t), z(t)) describes the line L43_25"""
    m_ = Matrix(list(e_))
    return on_line(list(m_.subs(t, 0)), L43_25) and par(list(m_.diff(t)), L43_25[1])


B25_2 = [
# ---------------- unit 6
# [v1a] 2024 #17: the position vector of the midpoint of a segment whose ends are given with i, j, k; published: OC, OD with
# all three components (f2q38) and the ends as points P, Q (f18q38); here both ends have a MISSING component (OA = 6i - 4k,
# OB = -2i + 8j), so each coordinate of M pairs a number with a zero; options = the model's grid: sum or difference (OB - OA)
# x halved or not
Q('f25q38', U6[1], 'easy',
  r"إذا كان: $\overrightarrow{OA}=6\hat{i}-4\hat{k}$ ، $\overrightarrow{OB}=-2\hat{i}+8\hat{j}$ ، وكانت $M$ نقطة منتصف $\overline{AB}$ ، فإنّ متجه الموقع للنقطة $M$ هو:",
  [ijk_opt(2, 4, -2), ijk_opt(-4, 4, 2), ijk_opt(4, 8, -4), ijk_opt(-8, 8, 4)],
  r"$\overrightarrow{OA}=\langle 6,\,0,\,-4\rangle$ ، $\overrightarrow{OB}=\langle -2,\,8,\,0\rangle$" "\n"
  r"$\overrightarrow{OM}=\dfrac12\left(\overrightarrow{OA}+\overrightarrow{OB}\right)=\dfrac12\langle 4,\,8,\,-4\rangle=2\hat{i}+4\hat{j}-2\hat{k}$",
  truth=T3((V(6, 0, -4) + V(-2, 8, 0))/2), tag='المتجهات: منتصف قطعة مستقيمة'),
# [v6b] 2024s #15: |PQ| = |QR| with an unknown coordinate -> its two values; published: the unknown in the last point (N's y,
# R's z, R's x) and in the FIRST point's y (f20q40, (k + 2)^2 = 36 with |BC| = 7), always stated as |PQ| = |QR|; here the
# condition given geometrically (the triangle ABC is isosceles with AB = BC, to be translated into |AB| = |BC|), the unknown in
# the first point's x, |BC| = 9 and the y, z parts of AB summing to 32: (k + 3)^2 = 49 (both values give a triangle); options = mirrored pairs as the model: right (-10, 4), the -3 - k
# sign slip ((k - 3)^2 = 49: -4, 10), the y and z parts of AB forgotten ((k + 3)^2 = 81: -12, 6), both (-6, 12)
Q('f25q39', U6[1], 'medium',
  r"إذا كانت النقاط: $A(k,\,-2,\,5)\ ,\ B(-3,\,2,\,1)\ ,\ C(-2,\,-2,\,9)$ رؤوس مثلث متطابق الضلعين فيه الضلعان $\overline{AB}$ و $\overline{BC}$ متساويان في الطول، فإنّ قِيَم الثابت $k$ هي:",
  [pair_opt(r'-10,\ 4', -10, 4), pair_opt(r'-4,\ 10', -4, 10), pair_opt(r'-12,\ 6', -12, 6), pair_opt(r'-6,\ 12', -6, 12)],
  r"$\overrightarrow{BC}=\langle 1,\,-4,\,8\rangle$ ، $|\overrightarrow{BC}|^2=1+16+64=81$ ، و $\overrightarrow{AB}=\langle -3-k,\ 4,\ -4\rangle$ ، $|\overrightarrow{AB}|^2=(k+3)^2+32$" "\n"
  r"$(k+3)^2+32=81 \Rightarrow (k+3)^2=49 \Rightarrow k+3=\pm7 \Rightarrow k=4$ أو $k=-10$",
  truth=lambda: (lambda w_, u_: FiniteSet(*solve(w_.dot(w_) - u_.dot(u_), k25)))(V(-3, 2, 1) - V(k25, -2, 5), V(-2, -2, 9) - V(-3, 2, 1)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [v9] 2024 #18 / 2026r #14: the vector of a given magnitude in a given direction; published: the direction given as a vector
# v (|v| = 7, 9, 11, 13, 3; same or opposite); here the direction comes from TWO POINTS (PQ = <1, -4, 8>, |PQ| = 9) and the
# magnitude 18; options = the model's grid: scaled (2 PQ) or the unit vector (stopped early) x PQ or QP
Q('f25q40', U6[1], 'medium',
  r"إذا كانت: $P(2,\,3,\,-5)$ ، $Q(3,\,-1,\,3)$ ، فإنّ المتجه الذي مقداره $18$ وحدة وفي اتجاه $\overrightarrow{PQ}$ هو:",
  [vec_opt(2, -8, 16), vec_opt(-2, 8, -16), vec_opt(R(1, 9), R(-4, 9), R(8, 9)), vec_opt(R(-1, 9), R(4, 9), R(-8, 9))],
  r"$\overrightarrow{PQ}=\langle 1,\,-4,\,8\rangle$ ، $|\overrightarrow{PQ}|=\sqrt{1+16+64}=9$" "\n"
  r"المتجه المطلوب $18\times\dfrac{1}{9}\langle 1,\,-4,\,8\rangle=2\langle 1,\,-4,\,8\rangle=\langle 2,\,-8,\,16\rangle$",
  truth=(lambda d_: T3(18*d_/d_.norm()))(V(3, -1, 3) - V(2, 3, -5)), tag='متجه بمقدار معلوم في اتجاه معلوم'),
# [v2b] 2024 #20: two parallel vectors with an unknown in each -> a + b; published unknown places (u_x, v_z), (u_z, v_x),
# (u_y, v_x), (u_y, v_z) with integer ratios -2, -3; here (u_x, v_y) and a FRACTIONAL ratio, v = -(1/2) u (read from the z
# components 2 and -4); options = as f9q39: a + b, the sign of the ratio slipped (1/2: -8 + 3), a - b, one unknown only (b)
Q('f25q41', U6[1], 'medium',
  r"إذا كان المتجهان: $\vec{\mathbf{u}}=\langle a+2,\,6,\,-4\rangle$ ، $\vec{\mathbf{v}}=\langle -3,\,b,\,2\rangle$ متوازيين، فإنّ قيمة $a+b$ هي:",
  [O('1', 1), O('-5', -5), O('7', 7), O('-3', -3)],
  r"من المركبة الثالثة: $\vec{\mathbf{v}}=-\dfrac12\vec{\mathbf{u}}$ ، إذن $-3=-\dfrac12(a+2) \Rightarrow a=4$ ، و $b=-\dfrac12(6)=-3$" "\n"
  r"$a+b=4+(-3)=1$",
  truth=lambda: (lambda s_: s_[a25] + s_[b25])(solve(list(V(a25 + 2, 6, -4).cross(V(-3, b25, 2))), [a25, b25], dict=True)[0]),
  tag='توازي المتجهات وإيجاد ثابت'),
# [L2] 2023 #18: a point lies on a line -> a constant; published: the unknown in a coordinate of the POINT (y or z with t from
# x, z with t from x f3q43, x with t from y f20q42, all three coordinates f7q42, f16q42); here the unknown is in the line's
# DIRECTION vector, <a, -3, -2>, t = 2 from y (z confirms); options = the grid of the siblings: t right (2) or sign-slipped
# (-2) x the line's point added or forgotten
Q('f25q42', U6[2], 'medium',
  r"إذا كانت النقطة $(4,\,-1,\,-3)$ تقع على المستقيم: $\vec{\mathbf{r}}=\langle -2,\,5,\,1\rangle+t\langle a,\,-3,\,-2\rangle$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('3', 3), O('-3', -3), O('2', 2), O('-2', -2)],
  r"من $y$: $5-3t=-1 \Rightarrow t=2$ ، ومن $z$ للتحقّق: $1-2(2)=-3$ ✔" "\n"
  r"من $x$: $-2+2a=4 \Rightarrow a=3$",
  truth=lambda: (lambda s_: s_[a25])(solve(list(V(-2, 5, 1) + t*V(a25, -3, -2) - V(4, -1, -3)), [t, a25], dict=True)[0]),
  tag='نقطة على مستقيم وإيجاد ثابت'),
# [n25-43] NEW (not in papers 1-10; another form in f11q43): the PARAMETRIC equations of a line (the book's other form of the line, x = x0 + at, ...);
# source: the 2008 book, lines in space; template 2026 #38: the line through a position vector with a missing component
# (5i - 3j, no k) parallel to -2i + j + 4k; options = the model's grid: point and direction swapped x the missing component
# misplaced (the point read as (5, 0, -3))
IndexQ('f25q43', U6[2], 'medium',
  r"المعادلات الوسيطية للمستقيم المارّ بالنقطة التي متجه موقعها $5\hat{i}-3\hat{j}$ ، ويوازي المتجه $-2\hat{i}+\hat{j}+4\hat{k}$ هي:",
  [O(r'x=5-2t,\ y=-3+t,\ z=4t', Tuple(5 - 2*t, -3 + t, 4*t), 'pairs'),
   O(r'x=-2+5t,\ y=1-3t,\ z=4', Tuple(-2 + 5*t, 1 - 3*t, 4), 'pairs'),
   O(r'x=5-2t,\ y=t,\ z=-3+4t', Tuple(5 - 2*t, t, -3 + 4*t), 'pairs'),
   O(r'x=-2+5t,\ y=1,\ z=4-3t', Tuple(-2 + 5*t, 1, 4 - 3*t), 'pairs')],
  r"النقطة $(5,\,-3,\,0)$ (لا مركبة $\hat{k}$) ، ومتجه الاتجاه $\langle -2,\,1,\,4\rangle$" "\n"
  r"$\vec{\mathbf{r}}=\langle 5,\,-3,\,0\rangle+t\langle -2,\,1,\,4\rangle$ ، أي: $x=5-2t$ ، $y=-3+t$ ، $z=4t$",
  truth=lambda vals: only(vals, para_ok25), tag='المعادلات الوسيطية للمستقيم'),
# [D7] 2025 #20: the angle between two vectors from their magnitudes and their dot product; used: cos = 1/2 once sqrt3 cancels (60 degrees),
# -1/2 (2pi/3, 120 degrees), -sqrt3/2 (5pi/6), -sqrt2/2 (135 degrees), each from whole numbers or one root that cancels; here two DIFFERENT
# roots that leave a root, |u| = sqrt6, |w| = 2, u . w = 2 sqrt3 -> cos = sqrt3/sqrt6 = 1/sqrt2, an acute pi/4 in radians; options = 2x2 grid:
# the root of sqrt3/sqrt6 = sqrt(1/2) kept (pi/4) or lost (cos = 1/2: pi/3) x the acute angle or its supplement (the cosine taken negative)
Q('f25q44', U6[3], 'medium',
  r"إذا كان: $|\vec{\mathbf{u}}|=\sqrt{6}$ ، $|\vec{\mathbf{w}}|=2$ ، $\vec{\mathbf{u}}\cdot\vec{\mathbf{w}}=2\sqrt{3}$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{w}}$ هو:",
  [O(r'\frac{\pi}{4}', pi/4), O(r'\frac{3\pi}{4}', 3*pi/4), O(r'\frac{\pi}{3}', pi/3), O(r'\frac{2\pi}{3}', 2*pi/3)],
  r"$\cos\theta=\dfrac{\vec{\mathbf{u}}\cdot\vec{\mathbf{w}}}{|\vec{\mathbf{u}}||\vec{\mathbf{w}}|}=\dfrac{2\sqrt3}{2\sqrt6}=\dfrac{\sqrt3}{\sqrt6}=\dfrac{1}{\sqrt2}$" "\n"
  r"و $0\le\theta\le\pi$ ، إذن $\theta=\dfrac{\pi}{4}$",
  truth=acos(2*sqrt(3)/(sqrt(6)*2)), tag='الزاوية بين متجهين'),
# [n25-45] NEW (not in papers 1-10; another form in f19q45): the angle between two face diagonals of a cube, the vertices read from the figure; source:
# the 2008 book, dot product (the angle between two vectors) with the cube of 2026 #41; template 2025 #20 (the angle, options
# in degrees) + 2026 #41 (the ministry's box drawing): the diagonals OA (face OEAD) and OF (the floor OEFG), OA . OF = 16,
# |OA| = |OF| = 4 root 2 -> cos = 1/2, 60 degrees (OC was avoided: in the drawing it runs through B); options = 60, 120 (one
# vector reversed, AO . OF), 90 (diagonals of perpendicular faces taken as perpendicular: the shared x product forgotten), 30
# (cos = 1/2 read as a sine)
Q('f25q45', U6[3], 'medium',
  r"في الشكل الآتي مكعّب طول حرفه $4$ وحدات، أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. قياس الزاوية بين المتجهين $\overrightarrow{OA}$ و $\overrightarrow{OF}$ هو:",
  [O(r'60^{\circ}', 60, sym=DEG25), O(r'120^{\circ}', 120, sym=DEG25), O(r'90^{\circ}', 90, sym=DEG25), O(r'30^{\circ}', 30, sym=DEG25)],
  r"من الشكل: $A(4,\,0,\,4)$ ، $F(4,\,4,\,0)$ ، و $\overrightarrow{OA}\cdot\overrightarrow{OF}=16+0+0=16$ ، $|\overrightarrow{OA}|=|\overrightarrow{OF}|=4\sqrt2$" "\n"
  r"$\cos\theta=\dfrac{16}{4\sqrt2\times4\sqrt2}=\dfrac{16}{32}=\dfrac12 \Rightarrow \theta=60^{\circ}$",
  truth=ang((4, 0, 4), (4, 4, 0))*180/pi,
  figure=figure('f25q45', cube_fig25(), 3.4, 3.4),
  tag='الزاوية بين متجهين من شكل ثلاثي الأبعاد'),
# ---------------- unit 7
# [G1] 2026r #21: repeated trials until the first success in a context, P(X = k) (chips tested until the first defective one,
# p = 0.1, stops after 3: 0.081); published contexts: chips, a spinner, an 8-faced die, a generator, an archer, balls drawn
# with replacement (f28q46: P(X = 3) with p read off the bag), p = 0.1, 2/5, 3/8, 3/4, 1/8; here the count is given as
# FAILURES, exactly 3 blurred photos before the first sharp one -> X = 4, P(X = 4) = (0.7)^3 (0.3), in a new context (a
# photographer of a fast bird) with an unused p = 0.3;
# options = 2x2 grid: the power 3 (right) or 2 (the 3 failures read as X = 3) x p and q in their places or swapped
Q('f25q46', U7[1], 'medium',
  r"يلتقط مصوّر صورًا متتالية لطائر سريع الحركة حتى يحصل على أوّل صورة واضحة. إذا كان احتمال أن تكون الصورة الواحدة واضحة $0.3$ ، وكانت الصور مستقلّة، فإنّ احتمال أن يلتقط المصوّر $3$ صور غير واضحة بالضبط قبل أوّل صورة واضحة هو:",
  [D('0.1029'), D('0.147'), D('0.0189'), D('0.063')],
  r"$X\sim Geo(0.3)$ عدد الصور حتى أوّل صورة واضحة؛ $3$ صور غير واضحة ثم صورة واضحة تعني $X=4$" "\n"
  r"$P(X=4)=(0.7)^3(0.3)=0.343\times0.3=0.1029$",
  truth=geo(R(3, 10), 4), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B1] 2026 #47: quality control, 7 chips, 10 % defective, rejected when 2 or more are defective (0.1497); published: rejected
# if >= 2, >= 1, >= 3 and accepted if <= 1 defective, always counting the DEFECTIVE items; here the variable counts the GOOD
# items (p = 0.9): a box of chargers is accepted if at least 4 of the 5 tested work; options = 2x2 grid: p = 0.9 or 0.1 (the
# good and the defective swapped) x the acceptance or its complement
Q('f25q47', U7[1], 'medium',
  r"يفحص صاحب متجر عيّنة عشوائية مكوّنة من $5$ شواحن من كلّ صندوق يصله، ويقبل الصندوق إذا كان $4$ شواحن على الأقل من العيّنة صالحة. إذا كانت نسبة الشواحن التالفة في الصناديق $10\%$ ، فإنّ احتمال قبول الصندوق تقريبًا هو:",
  [D('0.9185'), D('0.0815'), D('0.0005'), D('0.9995')],
  r"$Y$ عدد الشواحن الصالحة: $Y\sim B(5,\,0.9)$" "\n"
  r"$P(Y\ge4)=\binom54(0.9)^4(0.1)+(0.9)^5=0.32805+0.59049=0.91854\approx0.9185$",
  truth=r4(binom(5, R(9, 10), 4) + binom(5, R(9, 10), 5)), tag='توزيع ذي الحدين: احتمال «على الأقل»'),
# [n25-48] NEW (not in papers 1-10; another form in f16q49, f20q49): the expected NUMBER of individuals, N x P(X > a), with the normal table (papers 1-20 count
# individuals only with the empirical rule, f1q48, f18q48); source: the 2008 book, the normal distribution (examples of the
# expected number of students / items); template 2026 #48 (a probability with the short table, z = 1): 600 cows, daily milk
# N(25, 16), more than 29 L; options = 2x2 grid: z right (1) or sigma^2 used as sigma (z = 0.25) x the upper tail or its
# complement
Q('f25q48', U7[2], 'medium',
  r"تتبع كميات الحليب اليومية (باللتر) التي تُنتجها $600$ بقرة في مزرعة توزيعًا طبيعيًّا: $X\sim N(25,\,16)$. العدد المتوقَّع للأبقار التي يزيد إنتاجها اليومي على $29\ \text{L}$ تقريبًا هو:",
  [O('95', 95), O('505', 505), O('241', 241), O('359', 359)],
  r"$\sigma=4$ ، و $z=\dfrac{29-25}{4}=1$ ، و $P(X>29)=1-P(Z<1)=1-0.8413=0.1587$" "\n"
  r"العدد المتوقَّع $600\times0.1587=95.22\approx95$ بقرة",
  truth=lambda: round(600*(1 - Ph(R(29 - 25, 4)))),
  lead=ztable_note([48, 50], *ZS25), group=3, tag='التوزيع الطبيعي: العدد المتوقع من الجدول'),
# [n30-49] NEW idea (not in papers 1-10; first form f30q49; another form in f14q50): standardising, an event of X written as the same event of Z (the step every table
# item starts with, asked on its own); source: as f30q49 (the 2008 book, u7-l2, the standard normal variable Z = (X - mu)/sigma); template
# 2024 #25 (options in the model's grid): here a ONE-SIDED event in a context, January rainfall N(90, 100) in mm, P(X > 75) = P(Z > -1.5)
# (f30q49: the interval P(27 < X < 34) in N(30, 4); f14q50: reversed, Z -> X; f15q50 asks the probability of P(X > 20) in N(30, 25), so the
# numbers here are new); no table is needed (the note above names items 48 and 50); options = f30q49's grid: divided by sigma = 10 or by the
# variance 100 (-0.15) x (x - mu) or (mu - x) (the sign of z reversed)
Q('f25q49', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(90,\,100)$ على كمية الأمطار (بالمليمتر) التي تهطل في شهر كانون الثاني على إحدى المدن. احتمال أن تزيد كمية الأمطار في شهر كانون الثاني من عام اختير عشوائيًّا على $75\ \text{mm}$ يساوي:",
  [T(r'$P(Z>-1.5)$', R(-3, 2)), T(r'$P(Z>-0.15)$', R(-3, 20)), T(r'$P(Z>1.5)$', R(3, 2)), T(r'$P(Z>0.15)$', R(3, 20))],
  r"$\sigma=\sqrt{100}=10$ ، و $z=\dfrac{75-90}{10}=-1.5$" "\n"
  r"إذن $P(X>75)=P(Z>-1.5)$",
  truth=lambda: R(75 - 90, 1)/sqrt(100), tag='التوزيع الطبيعي: حساب احتمال'),
# [N6] 2026 #49: P(-k/16 < Z < k/16) = 0.516 -> k; published: the Z form with c = 12, 5, 8, 20, 10, 6, 15, 7, 4, 30 and the X
# form P(mu - k < X < mu + k) -> k with sigma given (f2q50, f16q50); here asked the other way: the half-width 6 given and SIGMA
# unknown, P(mu - 6 < X < mu + 6) = 0.8664 -> 6/sigma = 1.5; options = 2x2 grid: z right (1.5) or the probability looked up
# directly (closest entry 0.8665: z = 1.11) x sigma = 6/z or 6z (the equation inverted)
Q('f25q50', U7[2], 'medium',
  r"إذا كان: $X\sim N(\mu,\,\sigma^2)$ ، وكان: $P(\mu-6<X<\mu+6)=0.8664$ ، فإنّ قيمة الانحراف المعياري $\sigma$ (مُقرَّبًا إلى أقرب منزلتين عشريتين) هي:",
  [O('4', 4), O('9', 9), D('5.41'), D('6.66')],
  r"$P\left(-\dfrac6\sigma<Z<\dfrac6\sigma\right)=2P\left(Z<\dfrac6\sigma\right)-1=0.8664 \Rightarrow P\left(Z<\dfrac6\sigma\right)=0.9332$" "\n"
  r"من الجدول: $\dfrac6\sigma=1.5 \Rightarrow \sigma=\dfrac{6}{1.5}=4$",
  truth=lambda: 6/zclosest((1 + R(8664, 10000))/2, ZS25), tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
]
