"""Full-year mock paper 39, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses; BOOK gap = an idea of the 2008 book
that papers 1-30 do not ask (BOOK_GAPS.md)."""
from s2_helpers import *
from u6_helpers import pair_opt
from u7_helpers import zclosest
from fy_helpers import *

aq_39, bq_39, kq_39, tq_39 = symbols('a b k t')
s_39 = Symbol('s_39')                                                              # item 40: the unknown side OS
kz_39 = Symbol('k')
mu39 = Symbol('mu', positive=True)
xs_39 = Symbol('x', real=True)
A39_39, B39_39, C39_39 = (2, 1, -1), (2, 1, 2), (-1, 4, 2)                          # item 39: three vertices of the cube (edge 3)
ZS39 = (R(3, 2), R(31, 20), R(39, 25), R(8, 5))                                     # the one table of items 49 and 50


def cube_vtx39(p_):
    """item 39: is p_ a vertex (other than A, B, C) of the cube whose faces are parallel to the coordinate planes and which has
    A, B, C among its vertices? Each coordinate of a vertex takes one of the two values the given vertices show, and the two
    values of every coordinate differ by the edge (the shortest distance between two of the given vertices)"""
    pts = (A39_39, B39_39, C39_39)
    edge = min((Matrix(u_) - Matrix(v_)).norm() for u_ in pts for v_ in pts if u_ != v_)
    vals = [sorted({q_[i] for q_ in pts}) for i in range(3)]
    assert all(len(v_) == 2 and v_[1] - v_[0] == edge for v_ in vals), 'the three points do not fix the cube'
    return all(p_[i] in vals[i] for i in range(3)) and tuple(p_) not in pts


def nprop39(key):
    """item 48: each statement about the normal curve checked on the density of N(5, 2^2) (any mu, sigma would do)"""
    m_, s_ = 5, 2
    f_ = exp(-(xs_39 - m_)**2/(2*s_**2))/(s_*sqrt(2*pi))
    h_ = Symbol('h', positive=True)
    if key == 'cross':                                     # does the curve meet the x-axis at mu - 3 sigma and mu + 3 sigma?
        return f_.subs(xs_39, m_ + 3*s_) == 0 and f_.subs(xs_39, m_ - 3*s_) == 0
    if key == 'centre':                                    # mean = median = mode = mu
        mean_ = integrate(xs_39*f_, (xs_39, -oo, oo))
        median_ok = simplify(integrate(f_, (xs_39, -oo, m_)) - R(1, 2)) == 0
        return simplify(mean_ - m_) == 0 and median_ok and solve(diff(f_, xs_39), xs_39) == [m_]
    if key == 'area':
        return simplify(integrate(f_, (xs_39, -oo, oo)) - 1) == 0
    if key == 'sym':
        return simplify(f_.subs(xs_39, m_ + h_) - f_.subs(xs_39, m_ - h_)) == 0
    raise ValueError(key)


def fig_med39(fig, ax):
    """item 40: triangle ORS, the vectors a = OR and c = ON (N the midpoint of RS) drawn with their heads at R and N (as the
    ministry draws 2024 #14), a tick on each half of RS, and the asked side OS dashed"""
    import numpy as np
    ax.axis('off'); ax.set_aspect('equal')
    O_, R_, S_ = np.array([0.0, 0.0]), np.array([4.6, 0.0]), np.array([1.4, 2.8])
    N_ = (R_ + S_)/2
    ax.plot([R_[0], S_[0]], [R_[1], S_[1]], color='#1f5fbf', lw=1.6)
    ax.plot([O_[0], S_[0]], [O_[1], S_[1]], color='#d04a1a', lw=1.4, ls='--')
    for end in (R_, N_):
        ax.annotate('', xy=end, xytext=O_, arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.8, mutation_scale=16,
                                                           shrinkA=0, shrinkB=0))
    for a_, b_ in ((R_, N_), (N_, S_)):                    # equal-halves ticks on RS
        m_ = (a_ + b_)/2; d_ = (b_ - a_)/np.linalg.norm(b_ - a_); n_ = np.array([-d_[1], d_[0]])*0.12
        ax.plot([m_[0] - n_[0], m_[0] + n_[0]], [m_[1] - n_[1], m_[1] + n_[1]], color='#222', lw=1.1)
    ax.text(2.15, -0.55, r'$\vec{\mathbf{a}}$', fontsize=15, color='#1f5fbf')
    ax.text(1.2, 0.78, r'$\vec{\mathbf{c}}$', fontsize=15, color='#1f5fbf')
    for nm, p_, off in (('O', O_, (-0.38, -0.12)), ('R', R_, (0.14, -0.12)), ('S', S_, (-0.1, 0.18)), ('N', N_, (0.16, 0.02))):
        ax.plot(*p_, 'o', color='#222', ms=3.5)
        ax.text(p_[0] + off[0], p_[1] + off[1], f'${nm}$', fontsize=14)
    ax.set_xlim(-0.7, 5.2); ax.set_ylim(-0.8, 3.2)


B39_2 = [
# ---------------- unit 6
# [v2a] 2026 #42: collinear points, AB = <3, a + 1, 3> with the unknown and AC = <4, 12, 4> given -> a = 8; earlier uses: f4q38
# (the unknown in AB's middle component, AB = 3 AC), f3q40 and f18q39 (the unknown in AC), f23q39 (the three points given),
# f26q40 (the unknown in AB's first component, ratio -3/2); here the two given vectors share the point B: AB (the unknown in its
# middle component) and BC, not AC, so the student uses AB || BC through the common point B, BC = (3/2) AB -> a + 2 = -6,
# a = -8; options as the model: the right value (-8), the constant moved with the wrong sign (-4), a + 2 matched with BC's
# first component (2), the ratio forgotten (AB = BC: -11)
Q('f39q38', U6[1], 'medium',
  r"إذا كانت النقاط $A$ و $B$ و $C$ تقع على استقامة واحدة، وكان: $\overrightarrow{AB}=\langle 4,\,a+2,\,-2\rangle$ ، $\overrightarrow{BC}=\langle 6,\,-9,\,-3\rangle$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('-8', -8), O('-4', -4), O('2', 2), O('-11', -11)],
  r"النقاط على استقامة واحدة، والمتجهان $\overrightarrow{AB}$ و $\overrightarrow{BC}$ يشتركان في النقطة $B$ ، إذن $\overrightarrow{BC}=k\,\overrightarrow{AB}$: من المركبة الأولى $6=4k \Rightarrow k=\dfrac32$ ، والثالثة للتحقّق: $\dfrac32\times(-2)=-3$ ✔" "\n"
  r"من المركبة الثانية: $-9=\dfrac32(a+2) \Rightarrow a+2=-6 \Rightarrow a=-8$",
  truth=lambda: solve(list(V(4, aq_39 + 2, -2).cross(V(6, -9, -3))), [aq_39], dict=True)[0][aq_39],
  tag='النقاط على استقامة واحدة'),
# [bg6.1-3] BOOK gap (not in papers 1-30): a cube whose faces are parallel to the coordinate planes, three vertices given: each
# coordinate of a vertex takes one of the two values the given vertices show (every box of papers 1-30 stands at O with its edges
# on the axes: f10q42, f15q38, f29q39); book S2 p. 123 ex. 45; template 2023 #14 / 2026 #41 (the coordinates of a vertex of a
# box, options = points): A(2, 1, -1), B(2, 1, 2), C(-1, 4, 2) (AB an edge of 3, BC a face diagonal) -> which point is another
# vertex: (2, 4, -1); options = the right vertex and three points with one edge laid off on the wrong side (B + 3i, C + 3k, A - 3j)
IndexQ('f39q39', U6[1], 'medium',
  r"إذا كانت النقاط: $A(2,\,1,\,-1)$ ، $B(2,\,1,\,2)$ ، $C(-1,\,4,\,2)$ ثلاثة من رؤوس مكعّب أوجهه توازي المستويات الإحداثية، فأيُّ الآتية رأسٌ آخر من رؤوس المكعّب؟",
  [pt_opt(2, 4, -1), pt_opt(-1, 4, 5), pt_opt(5, 1, 2), pt_opt(2, -2, -1)],
  r"$\overrightarrow{AB}=\langle 0,\,0,\,3\rangle$ يوازي المحور $z$ ، فهو حرف طوله $3$ ؛ و $\overrightarrow{BC}=\langle -3,\,3,\,0\rangle$ قطر وجه" "\n"
  r"أوجه المكعّب توازي المستويات الإحداثية، فكلّ إحداثي لأيّ رأس يأخذ إحدى قيمتين الفرق بينهما $3$: $x\in\{-1,\,2\}$ ، $y\in\{1,\,4\}$ ، $z\in\{-1,\,2\}$ ، والنقطة $(2,\,4,\,-1)$ وحدها بين البدائل تحقّق ذلك",
  truth=lambda vals: only(vals, cube_vtx39), tag='رؤوس مكعّب أوجهه توازي المستويات الإحداثية'),
# [v3e] 2024 #14: triangle OAB with OA = a, OB = b on the sides and D the midpoint of AB -> OD = (1/2)(a + b); published: the
# median OM (f16q40), the median PN from another vertex (f2q39), the midsegment GH (f22q39); here the model asked the other way
# round: the side OR = a and the median ON = c given (N the midpoint of RS) -> the other side OS = 2c - a; options = list of
# nameable slips: 2c - a (right), (1/2)(a + c) (the midpoint rule applied to the wrong pair of points), 2c - 2a (RS found, OR not
# added), c - a (RN, the half of RS)
Q('f39q40', U6[1], 'medium',
  r"في الشكل الآتي $ORS$ مثلث، فيه: $\overrightarrow{OR}=\vec{\mathbf{a}}$. إذا كانت $N$ نقطة منتصف $\overline{RS}$ ، وكان: $\overrightarrow{ON}=\vec{\mathbf{c}}$ ، فإنّ $\overrightarrow{OS}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{c}}$ هو:",
  [vopt(2*vc - va), vopt((va + vc)/2), vopt(2*vc - 2*va), vopt(vc - va)],
  r"$\overrightarrow{RN}=\overrightarrow{RO}+\overrightarrow{ON}=-\vec{\mathbf{a}}+\vec{\mathbf{c}}$ ، و $N$ منتصف $\overline{RS}$ ، إذن $\overrightarrow{RS}=2\overrightarrow{RN}=-2\vec{\mathbf{a}}+2\vec{\mathbf{c}}$" "\n"
  r"$\overrightarrow{OS}=\overrightarrow{OR}+\overrightarrow{RS}=\vec{\mathbf{a}}-2\vec{\mathbf{a}}+2\vec{\mathbf{c}}=2\vec{\mathbf{c}}-\vec{\mathbf{a}}$",
  truth=lambda: solve((va + s_39)/2 - vc, s_39)[0], figure=figure('f39q40', fig_med39, 3.6, 2.6),
  tag='المتجهات: الجمع الهندسي من الشكل'),
# [v8] 2025 #15 / 2023 #17: a point dividing a segment in a given ratio; published: the dividing point asked (f1q41 AC = 1/3 CB,
# f9q40 AD = 3/4 AB, f12q41 KQ = 3 PK) and the end point asked (f24q40); here another question on the same object: the three
# points given and the RATIO asked, AC = k CB -> k = 3 (A(1, 4, -3), C(7, -2, 0), B(9, -4, 1), points of no published item:
# AC = <6, -6, 3>, CB = <2, -2, 1>); options = 2x2 grid: part to part (AC : CB) or part to whole (AC : AB = 3/4) x the ratio right
# or inverted (1/3, 4/3)
Q('f39q41', U6[1], 'easy',
  r"إذا كانت: $A(1,\,4,\,-3)$ ، $B(9,\,-4,\,1)$ ، $C(7,\,-2,\,0)$ ، وكانت النقطة $C$ تقع على $\overline{AB}$ بحيث $\overrightarrow{AC}=k\,\overrightarrow{CB}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('3', 3), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{4}{3}', R(4, 3))],
  r"$\overrightarrow{AC}=\langle 7-1,\ -2-4,\ 0+3\rangle=\langle 6,\,-6,\,3\rangle$ ، $\overrightarrow{CB}=\langle 9-7,\ -4+2,\ 1-0\rangle=\langle 2,\,-2,\,1\rangle$" "\n"
  r"$\overrightarrow{AC}=3\,\overrightarrow{CB}$ ، إذن $k=3$ (أي $AC:CB=3:1$)",
  truth=lambda: solve(list((V(7, -2, 0) - V(1, 4, -3)) - kq_39*(V(9, -4, 1) - V(7, -2, 0))), [kq_39], dict=True)[0][kq_39],
  tag='تقسيم قطعة مستقيمة بنسبة'),
# [bg6.2-6] BOOK gap (not in papers 1-30): a combination with an unknown scalar that is parallel to a given vector -> the unknown
# (the scalar and the multiple k found together; nearest: f9q39 and f25q41 two parallel vectors, f5q42 a combination EQUAL to a
# vector); book S2 p. 138 ex. 23; template 2024 #20 (parallel vectors with an unknown -> its value): n + b m = <3 + b, 2b, 1 - b>
# = k <2, -8, 6> -> k = 1/2, b = -2; options = list of nameable slips: the right b, "parallel" read as "equal" (b from the
# y component: -4; from the x component: -1), the multiple k given instead of b (1/2)
Q('f39q42', U6[2], 'medium',
  r"إذا كان: $\vec{\mathbf{m}}=\langle 1,\,2,\,-1\rangle$ ، $\vec{\mathbf{n}}=\langle 3,\,0,\,1\rangle$ ، وكان المتجه $\vec{\mathbf{n}}+b\,\vec{\mathbf{m}}$ يوازي المتجه $\langle 2,\,-8,\,6\rangle$ ، فإنّ قيمة الثابت $b$ هي:",
  [O('-2', -2), O('-4', -4), O('-1', -1), O(r'\frac{1}{2}', R(1, 2))],
  r"$\vec{\mathbf{n}}+b\,\vec{\mathbf{m}}=\langle 3+b,\,2b,\,1-b\rangle=k\langle 2,\,-8,\,6\rangle$" "\n"
  r"من المركبة الثانية: $2b=-8k \Rightarrow b=-4k$ ، ومن الأولى: $3+b=2k \Rightarrow 3-4k=2k \Rightarrow k=\dfrac12$ ، إذن $b=-2$ (والثالثة للتحقّق: $1-(-2)=3=6\times\dfrac12$ ✔)",
  truth=lambda: solve(list((V(3, 0, 1) + bq_39*V(1, 2, -1)).cross(V(2, -8, 6))), [bq_39], dict=True)[0][bq_39],
  tag='توازي المتجهات وإيجاد ثابت'),
# [L6] 2026r #20: the distance from P to a line when the foot F is given (the model hands F over); published: P off the line with
# integer (7) or surd answers (f7q43, f9q43, f12q43) and P the origin with the line written out (f27q42), all without a context;
# here in a context with units: the shortest wire from a sensor at P(-3, 5, 0) to a straight pipe l, F(9, 1, 3), PF = <12, -4, 3>
# -> 13 m; options = |PF| or |PF|^2 x the double negative 9 - (-3) right or slipped (9 - 3: sqrt 61)
Q('f39q43', U6[2], 'easy',
  r"يُراد وصل جهاز استشعار مثبّت عند النقطة $P(-3,\,5,\,0)$ بأنبوب مستقيم $l$ في أحد المصانع بأقصر سلك ممكن. إذا كانت النقطة $F(9,\,1,\,3)$ مسقط العمود من $P$ على الأنبوب $l$ ، وكانت الإحداثيات بالأمتار، فإنّ طول هذا السلك هو:",
  [O('13', 13, units='m'), O('169', 169, units='m'), O(r'\sqrt{61}', sqrt(61), units='m'), O('61', 61, units='m')],
  r"أقصر سلك هو العمود $\overline{PF}$: $\overrightarrow{PF}=\langle 9-(-3),\ 1-5,\ 3-0\rangle=\langle 12,\,-4,\,3\rangle$" "\n"
  r"$|\overrightarrow{PF}|=\sqrt{144+16+9}=\sqrt{169}=13\ \text{m}$",
  truth=(V(9, 1, 3) - V(-3, 5, 0)).norm(), tag='بعد نقطة عن مستقيم'),
# [D1b] 2026r #19: perpendicular vectors with the parameter in several components -> a quadratic; published: monic quadratics
# alpha^2 - 4 alpha - 12 (f10q44), alpha^2 - 3 alpha - 10 (f12q44), k^2 - 5k + 6 (f24q44), all with integer roots; here a
# NON-MONIC quadratic with a fractional root: <2k, 3, -1> . <k, k, 5> = 2k^2 + 3k - 5 = (2k + 5)(k - 1) -> 1, -5/2; options =
# 2x2 grid: the right factor pair or the other one ((2k - 1)(k + 5): 1/2, -5) x the signs of the roots right or reversed
Q('f39q44', U6[3], 'medium',
  r"إذا كان المتجهان: $\vec{\mathbf{u}}=\langle 2k,\,3,\,-1\rangle$ ، $\vec{\mathbf{v}}=\langle k,\,k,\,5\rangle$ متعامدين، فإنّ قِيَم الثابت $k$ هي:",
  [pair_opt(r'1,\ -\frac{5}{2}', 1, -R(5, 2)), pair_opt(r'-1,\ \frac{5}{2}', -1, R(5, 2)), pair_opt(r'\frac{1}{2},\ -5', R(1, 2), -5),
   pair_opt(r'-\frac{1}{2},\ 5', -R(1, 2), 5)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=0$: $2k^2+3k-5=0 \Rightarrow (2k+5)(k-1)=0$" "\n" r"$k=1$ أو $k=-\dfrac52$",
  truth=lambda: FiniteSet(*solve(V(2*kq_39, 3, -1).dot(V(kq_39, kq_39, 5)), kq_39)), tag='التعامد وإيجاد ثوابت'),
# [n30-45] E (expected; the 2008 book u6-l3, perpendicular lines; first form f30q45, another in f13q45), template 2023 #19
# (perpendicular vectors, linear in the unknown): two PERPENDICULAR LINES with an unknown in a direction -> the constant;
# published: both lines in vector form with k in both directions (f30q45), l1 through two points (f13q45); here l1 by its
# PARAMETRIC equations x = 2 - t, y = 1 + 3t, z = -4 + 2t (its direction = the coefficients of t, <-1, 3, 2>) and the unknown in
# l2: -a + 9 - 2 = 0 -> a = 7; options = 2x2 grid: the direction or the constants (2, 1, -4) read as the direction of l1
# (2a + 7 = 0: -7/2) x the sign when solving
Q('f39q45', U6[3], 'medium',
  r"إذا كان المستقيم $l_1$ الذي معادلاته الوسيطية: $x=2-t\ ,\ y=1+3t\ ,\ z=-4+2t$ عموديًّا على المستقيم $l_2$: $\vec{\mathbf{r}}=\langle 0,\,5,\,-2\rangle+s\langle a,\,3,\,-1\rangle$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('7', 7), O('-7', -7), O(r'-\frac{7}{2}', -R(7, 2)), O(r'\frac{7}{2}', R(7, 2))],
  r"معاملات $t$ تعطي متجه اتجاه $l_1$: $\vec{\mathbf{d}}_1=\langle -1,\,3,\,2\rangle$ ، ومتجه اتجاه $l_2$: $\vec{\mathbf{d}}_2=\langle a,\,3,\,-1\rangle$" "\n"
  r"المستقيمان متعامدان: $\vec{\mathbf{d}}_1\cdot\vec{\mathbf{d}}_2=-a+9-2=0 \Rightarrow 7-a=0 \Rightarrow a=7$",
  truth=lambda: solve(diff(V(2 - tq_39, 1 + 3*tq_39, -4 + 2*tq_39), tq_39).dot(V(aq_39, 3, -1)), aq_39)[0],
  tag='التعامد وإيجاد ثوابت'),
# ---------------- unit 7
# [G2] 2023 #21: P(X > k) for a geometric variable (Geo(0.6), P(X > 2) = 0.16); published: decimals in symbols (f9q46), contexts in
# which the success is the good outcome (an archer's hit f17q46, a website login f24q46, a barcode read f29q46), and P(X > 3)
# given -> E(X) (f5q46, f13q46); here the "success" that ends the trials is the BAD outcome: a contestant answers until the first
# wrong answer, P(correct) = 0.7, so X ~ Geo(0.3) and P(X > 2) = 0.7^2 = 0.49; options = 2x2 grid: p right (0.3) or swapped
# with the probability given (0.3^2 = 0.09) x the probability or its complement P(X <= 2)
Q('f39q46', U7[1], 'medium',
  r"يُجيب متسابق عن أسئلة مسابقة سؤالًا تلو الآخر، وتنتهي مشاركته عند أوّل إجابة خاطئة. إذا كان احتمال أن يُجيب المتسابق عن أيّ سؤال إجابةً صحيحة $0.7$ باستقلال عن الأسئلة الأخرى، ودلّ المتغيّر العشوائي $X$ على رقم السؤال الذي يُخطئ فيه المتسابق أوّل مرّة، فإنّ $P(X>2)$ تساوي:",
  [D('0.49'), D('0.09'), D('0.51'), D('0.91')],
  r"التجربة تنتهي عند الإجابة الخاطئة، فهي «النجاح» هنا واحتمالها $1-0.7=0.3$ ، إذن $X\sim Geo(0.3)$" "\n"
  r"$X>2$ تعني أنّ إجابتَي السؤالين الأوّلين صحيحتان: $P(X>2)=(1-0.3)^2=(0.7)^2=0.49$",
  truth=1 - sum(geo(R(3, 10), k_) for k_ in range(1, 3)), tag='التوزيع الهندسي: احتمال «أكبر من»'),
# [bg7.1-7] BOOK gap (not in papers 1-30): an event on a linear function of X (a commission 20X > 60 -> X >= 4); book S2 p. 175
# ex. 35-36 (P(revenue > JD 80) for B(10, 0.1)); template 2026 #47 (a binomial in context, a rule turned into a cut-off on X;
# nearest f1q47, f30q47): B(5, 0.4), P(X >= 4) = 0.0768 + 0.01024 = 0.0870; options = 2x2 grid: the cut-off X >= 4 or X >= 3
# ("more than 60 JD" read as "at least 60 JD") x all the terms or the first only (P(X = 4), P(X = 3))
Q('f39q47', U7[1], 'medium',
  r"يتواصل مندوب مبيعات مع $5$ عائلات لبيع جهاز لتنقية المياه، واحتمال أن تشتري أيّ عائلة منها الجهاز $0.4$ باستقلال عن العائلات الأخرى. إذا كان المندوب يحصل على عمولة مقدارها $20\ \text{JD}$ عن كلّ جهاز يبيعه، فإنّ احتمال أن تزيد عمولته على $60\ \text{JD}$ هو:",
  [D('0.0870'), D('0.3174'), D('0.0768'), D('0.2304')],
  r"$X$ عدد الأجهزة المبيعة: $X\sim B(5,\,0.4)$ ، والعمولة $20X$ ، و $20X>60 \Rightarrow X>3 \Rightarrow X\ge4$" "\n"
  r"$P(X\ge4)=\binom54(0.4)^4(0.6)+(0.4)^5=0.0768+0.01024=0.08704\approx0.0870$",
  truth=r4(binom(5, R(2, 5), 4) + binom(5, R(2, 5), 5)), tag='توزيع ذي الحدين: حدث على اقتران خطي في المتغيّر'),
# [bg7.2-3] BOOK gap (not in papers 1-30): the properties of the normal curve as statements (bell-shaped and continuous, mean =
# median = mode at the centre, symmetric about mu, approaches the x-axis without touching it, total area 1; papers 1-30 ask only
# the effect of mu and sigma on drawn curves: f13q49, f19q48, f21q48, f27q48); book S2 p. 177 (key concept: the properties of
# the normal curve); template 2025 #21 (which of four statements is right): which statement is NOT true; options = the
# misconception the empirical-rule figure suggests (the curve meets the x-axis at mu - 3 sigma and mu + 3 sigma) and three true
# properties (mean = median = mode at the centre, total area 1, symmetric about x = mu)
IndexQ('f39q48', U7[2], 'easy',
  r"أيُّ العبارات الآتية غير صحيحة لمنحنى التوزيع الطبيعي للمتغيّر العشوائي $X\sim N(\mu,\,\sigma^2)$؟",
  [T(r'يقطع المنحنى المحور $x$ عند النقطتين $\mu-3\sigma$ و $\mu+3\sigma$', 'cross'),
   T(r'الوسط الحسابي والوسيط والمنوال متساوية، وتقع جميعها عند مركز المنحنى', 'centre'),
   T(r'المساحة الكلية أسفل المنحنى وفوق المحور $x$ تساوي $1$', 'area'),
   T(r'المنحنى متماثل حول المستقيم الرأسي $x=\mu$', 'sym')],
  r"المنحنى الطبيعي يقترب من المحور $x$ كلّما ابتعدنا عن الوسط الحسابي، لكنه لا يقطعه ولا يمسّه أبدًا؛ فالعبارة الأولى غير صحيحة" "\n"
  r"والعبارات الثلاث الأخرى من خصائص المنحنى الطبيعي: تساوي الوسط والوسيط والمنوال عند المركز، والمساحة الكلية أسفله $1$ ، وتماثله حول $x=\mu$",
  truth=lambda vals: only(vals, lambda v_: not nprop39(v_)), tag='خصائص منحنى التوزيع الطبيعي'),
# [N8] 2023s #25 / 2024 #24: sigma written in terms of mu; published: a probability from N(mu, c mu^2) (P(X > 2 mu) with c = 1/4,
# 16/25, 25/36; P(X < mu/2) with 1/25; P(mu/2 < X < 3 mu/2) with 1/9), sigma from a z-score (f18q50), mu from a numeric tail
# (f30q48) and the constant c from a tail (f35q49); here the value as a MULTIPLE of mu from a probability: N(mu, 4 mu^2/25),
# P(X < k mu) = 0.9332 -> z = 1.5 -> k = 1 + 1.5 (2/5) = 1.6 (the table shared by items 49-50); options = 2x2 grid: z sigma
# added to mu or subtracted (0.4) x sigma = 2 mu/5 or the root of the coefficient forgotten (sigma taken 4 mu/25: 1.24, 0.76)
Q('f39q49', U7[2], 'medium',
  r"إذا كان: $X\sim N\left(\mu,\,\dfrac{4\mu^{2}}{25}\right)$ ، حيث $\mu>0$ ، وكان: $P(X<k\mu)=0.9332$ ، فإنّ قيمة الثابت $k$ هي:",
  [D('1.6'), D('0.4'), D('1.24'), D('0.76')],
  r"$\sigma=\dfrac{2\mu}{5}$ ، ومن الجدول $P(Z<1.5)=0.9332$ ، إذن القيمة المعيارية للعدد $k\mu$ هي $z=1.5$" "\n"
  r"$\dfrac{k\mu-\mu}{\frac{2\mu}{5}}=1.5 \Rightarrow k\mu-\mu=0.6\mu \Rightarrow k=1.6$",
  truth=lambda: (lambda z_: solve((kz_39*mu39 - mu39)/sqrt(4*mu39**2/25) - z_, kz_39)[0])(zclosest(R(9332, 10000), ZS39)),
  lead=ztable_note([49, 50], *ZS39), group=2, tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
# [N7] 2026 #50: sigma from a percentage (2 % above 4 kg, the closest table entry below, two decimals); published: above a value
# (f1q49, f17q50), below a value (f4q50, f13q50), mu (f7q50, f19q50), between the mean and a value (f22q49), a count out of N
# (f30q50), both tails (f33q48); here the mean is NOT given: the drivers' reaction time (seconds) exceeds its mean by more than
# 0.31 s for 6 % of the drivers -> P(Z < z) = 0.94, the closest entry below, 1.55 (0.9394; 1.56 gives 0.9406) -> sigma = 0.31/1.55
# = 0.20 s (u7e4q9 asks 4 % above 31 with mean 24, z = 1.75 -> 4.00; no item has the reaction time or z = 1.55); options = the
# model's list: sigma = d/z, the z itself, d z (0.48), z/d (5.00)
Q('f39q50', U7[2], 'hard',
  r"يتبع زمن الاستجابة لدى السائقين (الزمن بين رؤية الخطر والضغط على المكابح) التوزيع الطبيعي. إذا كان زمن الاستجابة لدى $6\%$ من السائقين يزيد على وسطه الحسابي بأكثر من $0.31$ ثانية، فإنّ الانحراف المعياري لزمن الاستجابة (مُقرَّبًا إلى أقرب منزلتين عشريتين) هو:",
  [D('0.20', 's'), D('1.55', 's'), D('0.48', 's'), D('5.00', 's')],
  r"$P(X>\mu+0.31)=0.06$ ، إذن $P(X<\mu+0.31)=0.94$ ، وأقرب قيمة أقلّ منها في الجدول $P(Z<1.55)=0.9394$ ، إذن $z=1.55$" "\n"
  r"$\dfrac{(\mu+0.31)-\mu}{\sigma}=1.55 \Rightarrow \sigma=\dfrac{0.31}{1.55}=0.20\ \text{s}$",
  truth=lambda: R(str(round(float(R(31, 100)/zclosest(1 - R(6, 100), ZS39)), 2))), tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
]
