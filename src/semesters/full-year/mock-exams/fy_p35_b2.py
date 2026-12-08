"""Full-year mock paper 35, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses; BOOK gap = an idea of the 2008 book
that papers 1-30 do not ask (BOOK_GAPS.md)."""
from s2_helpers import *
from u6_helpers import poly_fig, iso_box, ijk_opt, on_line
from u7_helpers import zclosest
from fy_helpers import *

pq_35, qq_35 = symbols('p q')
aq_35, bq_35 = symbols('a b')
asq_35 = Symbol('a', positive=True)                                                # f35q49: the constant in N(mu, a mu^2)
mu35 = Symbol('mu', positive=True)
A38_35, B38_35, C38_35 = V(1, -2, -1), V(2, -1, 1), V(3, 0, -1)                    # item 38: AB = BC = sqrt 6, AC = sqrt 8
TRI42_35 = {'O': (0.0, 0.0), 'A': (1.0, 2.6), 'B': (4.6, 0.0), 'P': (1.72, 2.08)}  # P = A + (1/5)(B - A)
C43_35, M43_35 = (0, 6, 6), (6, 3, 0)                                              # item 43: the vertex C, M the midpoint of EF
ZS35 = (R(73, 100), 1, R(6, 5), R(7, 5))                                           # the one table of items 48 and 49
MU50_35, SG50_35 = {'A': 54, 'B': 74}, {'A': 4, 'B': 7}                            # item 50: the two drawn curves


def tri_kind35(a_, b_, c_):
    """(right-angled?, isosceles?) of the triangle with vertices a_, b_, c_, from the squared side lengths"""
    s2 = sorted([(b_ - a_).dot(b_ - a_), (c_ - b_).dot(c_ - b_), (a_ - c_).dot(a_ - c_)])
    return (s2[0] + s2[1] == s2[2], len(set(s2)) < 3)


def geo_ok35(back, stop):
    """the draws form a geometric experiment only if the probability of success stays the same from draw to draw
    (every disc put back) and the drawing stops at the FIRST success"""
    return back and stop == 1


def fig_curves35(fig, ax):
    """item 50: the curves of A ~ N(54, 16) (tall, narrow) and B (wide, low, to the right); only A's mean is marked"""
    import numpy as np
    xs = np.linspace(34, 104, 600)
    for nm, col, lx, ly in (('A', '#1f5fbf', 1.3, 0.9), ('B', '#d04a1a', 1.35, 0.8)):
        m_, s_ = MU50_35[nm], SG50_35[nm]
        ys = np.exp(-(xs - m_)**2/(2*s_**2))/(s_*np.sqrt(2*np.pi))
        ax.plot(xs, ys, color=col, lw=1.8)
        top = 1/(s_*np.sqrt(2*np.pi))
        ax.plot([m_, m_], [0, top], color=col, lw=0.9, ls='--')
        ax.text(m_ + lx*s_, ly*top, f'${nm}$', fontsize=13, color=col)
    ax.axhline(0, color='black', lw=0.8)
    ax.set_xticks([54]); ax.set_xticklabels(['54']); ax.set_yticks([])
    for side in ('top', 'right', 'left'):
        ax.spines[side].set_visible(False)
    ax.spines['bottom'].set_visible(False)
    ax.text(102.3, -0.009, '$x$', fontsize=12)
    ax.set_xlim(34, 104); ax.set_ylim(-0.002, 0.108)


B35_2 = [
# ---------------- unit 6
# [n29-38] E (expected; the book, u6-l1: the distance between two points, "show that the triangle is isosceles / right-angled"),
# template 2026 #45 (a triangle in space whose right angle is not stated) with the text options of 2025 #21; published: a right-angled
# isosceles triangle (f29q38) and a right-angled scalene one (f17q39), both with the right angle found by the converse of Pythagoras;
# here the other answer of the same grid, an isosceles triangle that is NOT right-angled: AB^2 = BC^2 = 6, AC^2 = 8 (6 + 6 = 12 is
# not 8), with double negatives in two sides; options = 2x2 grid: the right angle wrongly found (the double negative in AC's z
# slipped: AC^2 = 12 = 6 + 6) or not x the equal sides found or missed (the double negative in AB's y slipped: AB^2 = 14 = 6 + 8)
IndexQ('f35q38', U6[1], 'medium',
  r"إذا كانت النقاط: $A(1,\,-2,\,-1)$ ، $B(2,\,-1,\,1)$ ، $C(3,\,0,\,-1)$ رؤوس المثلث $ABC$ ، فإنّ العبارة الصحيحة التي تصف المثلث $ABC$ هي:",
  [T('مثلث متطابق الضلعين، وليس قائم الزاوية', (False, True)), T('مثلث متطابق الضلعين، وقائم الزاوية', (True, True)),
   T('مثلث مختلف الأضلاع، وقائم الزاوية', (True, False)), T('مثلث مختلف الأضلاع، وليس قائم الزاوية', (False, False))],
  r"$AB=\sqrt{1^2+1^2+2^2}=\sqrt6$ ، $BC=\sqrt{1^2+1^2+(-2)^2}=\sqrt6$ ، $AC=\sqrt{2^2+2^2+0^2}=\sqrt8$" "\n"
  r"$AB=BC$ فالمثلث متطابق الضلعين، و $AB^2+BC^2=6+6=12\ne8=AC^2$ ، فليس قائم الزاوية (وأكبر أضلاعه $AC$)",
  truth=lambda vals: only(vals, lambda v_: v_ == tri_kind35(A38_35, B38_35, C38_35)),
  tag='المسافة بين نقطتين: نوع المثلث'),
# [v11] 2025 #16: p a - q b equals a given vector, a zero component hands one unknown over at once -> p + q; published: the zero
# in a (z: f5q42, f17q42; y: f29q40; x: u6e6q2) and in b's i component (f22q38), the given vector always with three nonzero
# components; here the zero in b's k component, so -2p = -18 hands over p = 9, and the given vector 30i - 18k has NO j component,
# so its zero j equation p + 3q = 0 gives q = -3 (the student reads the missing j as 0); options = the model's list: +-(p + q),
# +-(p - q) (the q sign slip, -q b read as +q b, gives q = 3 and 12; the sign of p lost in -2p = -18 gives -6 and, with both, -12;
# not the list +-4, +-8 of n2q19, same lesson)
Q('f35q39', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{a}}=3\hat{i}+\hat{j}-2\hat{k}$ ، $\vec{\mathbf{b}}=\hat{i}-3\hat{j}$ ، وكان: $p\vec{\mathbf{a}}-q\vec{\mathbf{b}}=30\hat{i}-18\hat{k}$ ، حيث $p,\ q$ ثابتان، فإنّ قيمة $p+q$ هي:",
  [O('6', 6), O('-6', -6), O('12', 12), O('-12', -12)],
  r"$p\vec{\mathbf{a}}-q\vec{\mathbf{b}}=\langle 3p-q,\ p+3q,\ -2p\rangle=\langle 30,\,0,\,-18\rangle$ (المركّبة $\hat{j}$ في الطرف الأيمن صفر)" "\n"
  r"من المركّبة الثالثة: $-2p=-18 \Rightarrow p=9$ ، ومن الثانية: $9+3q=0 \Rightarrow q=-3$ (والأولى: $27+3=30$ ✔) ، إذن $p+q=6$",
  truth=lambda: (lambda s_: s_[pq_35] + s_[qq_35])(solve(list(pq_35*V(3, 1, -2) - qq_35*V(1, -3, 0) - V(30, 0, -18)), [pq_35, qq_35], dict=True)[0]),
  tag='المتجهات: إيجاد معاملين'),
# [v5] 2025s #15 / 2026r #17: the displacement vector between two points with a double negative; published: from D to E, from M to N
# (no context), a submarine, a balloon (A -> B in context), the start point from the displacement (a crane, f23q40); here another
# question on the trip: a helicopter flies from its base A to B and RETURNS, and the displacement of the RETURN trip is asked
# (BA = A - B, the letters of the trip read from the context); options = 2x2 grid: the return trip A - B or the outgoing B - A x the
# double negative right or slipped (A - B: 2 - (-4) read as 2 - 4; B - A: 1 - (-3) read as 1 - 3)
Q('f35q40', U6[1], 'easy',
  r"أقلعت طائرة مروحية من قاعدتها عند النقطة $A(2,\,-3,\,1)$ إلى موقع إنقاذ عند النقطة $B(-4,\,1,\,3)$ ، ثم عادت إلى قاعدتها في خطّ مستقيم (المسافات بالكيلومترات). متجه إزاحة الطائرة في رحلة العودة هو:",
  [vec_opt(6, -4, -2), vec_opt(-6, 4, 2), vec_opt(-2, -4, -2), vec_opt(-6, -2, 2)],
  r"رحلة العودة تبدأ من $B$ وتنتهي عند $A$ ، فمتجه إزاحتها $\overrightarrow{BA}=A-B$" "\n"
  r"$\overrightarrow{BA}=\langle 2-(-4),\ -3-1,\ 1-3\rangle=\langle 6,\,-4,\,-2\rangle$",
  truth=T3(V(2, -3, 1) - V(-4, 1, 3)), tag='المتجهات: متجه الإزاحة'),
# [v2c] 2025 #18: v = <4, a, 6>, u = <-6, 9, b>, u || v -> a; published: ONE unknown, in the second or the third component, the ratio
# applied by multiplying (<8, -2, a> || <-12, 3, 6>, <3, a, -6> || <-4, 12, 8>, <6, -4, a> || <9, -6, 12>, ...); here the model's
# own layout, an unknown in EACH vector, with the asked one in the FIRST component of v, so the ratio u = -(5/2) v found from the
# y components is used by dividing: 10 = -(5/2) a -> a = -4 (b = -10 is not asked); options = the model's grid: sign x the ratio
# multiplied instead of divided (10 x (-5/2) = -25)
Q('f35q41', U6[1], 'easy',
  r"إذا كان المتجه $\vec{\mathbf{u}}=\langle 10,\,5,\,b\rangle$ يوازي المتجه $\vec{\mathbf{v}}=\langle a,\,-2,\,4\rangle$ ، حيث $a,\ b$ ثابتان، فإنّ قيمة الثابت $a$ هي:",
  [O('-4', -4), O('4', 4), O('-25', -25), O('25', 25)],
  r"المتجهان متوازيان: $\vec{\mathbf{u}}=c\,\vec{\mathbf{v}}$ ، ومن المركّبة الثانية: $5=-2c \Rightarrow c=-\dfrac52$" "\n"
  r"من المركّبة الأولى: $10=-\dfrac52\,a \Rightarrow a=-4$ (ومن الثالثة: $b=-\dfrac52(4)=-10$)",
  truth=lambda: solve(list(V(10, 5, bq_35).cross(V(aq_35, -2, 4))), [aq_35, bq_35], dict=True)[0][aq_35],
  tag='توازي المتجهات وإيجاد ثابت'),
# [v3c] 2024s #16: triangle OAB, P on AB in a given ratio, a vector = k(...) (figure); published: k asked for PO (12a, 4b, 3:1;
# u6e6q6: 3a, 6b, 1:2), OP (5a, 5b, 1:2) and PA (9a, 12b, 2:1); here another question on the same figure: OP itself in terms of a
# and b (options are vectors, not k): OA = 20a, OB = 20b, AP:PB = 1:4 -> OP = OA + (1/5)AB = 16a + 4b; options = 2x2 grid: the
# fifth measured from A (right) or from B (the weights swapped: 4a + 16b) x 1:4 read as the fraction 1/5 (right) or 1/4 of AB
# (15a + 5b; from B: 5a + 15b)
Q('f35q42', U6[1], 'medium',
  r"في الشكل الآتي $OAB$ مثلث، فيه: $\overrightarrow{OA}=20\vec{\mathbf{a}}$ ، $\overrightarrow{OB}=20\vec{\mathbf{b}}$. إذا كانت النقطة $P$ تقع على $\overline{AB}$ بحيث $AP:PB=1:4$ ، فإنّ $\overrightarrow{OP}$ يساوي:",
  [vopt(16*va + 4*vb), vopt(4*va + 16*vb), vopt(15*va + 5*vb), vopt(5*va + 15*vb)],
  r"$\overrightarrow{AB}=\overrightarrow{AO}+\overrightarrow{OB}=-20\vec{\mathbf{a}}+20\vec{\mathbf{b}}$ ، و $AP:PB=1:4$ ، فإنّ $\overrightarrow{AP}=\dfrac15\overrightarrow{AB}=-4\vec{\mathbf{a}}+4\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{OP}=\overrightarrow{OA}+\overrightarrow{AP}=20\vec{\mathbf{a}}-4\vec{\mathbf{a}}+4\vec{\mathbf{b}}=16\vec{\mathbf{a}}+4\vec{\mathbf{b}}$",
  truth=lambda: expand(20*va + R(1, 5)*(20*vb - 20*va)),
  figure=figure('f35q42', poly_fig(TRI42_35, [('A', 'B')],
                                   [('O', 'A', r'$20\vec{\mathbf{a}}$', (-0.95, 0.0)), ('O', 'B', r'$20\vec{\mathbf{b}}$', (-0.3, -0.45))],
                                   {'O': (-0.32, -0.24), 'A': (-0.1, 0.12), 'B': (0.1, -0.12), 'P': (0.1, 0.1)}, dashed=[('O', 'P')]), 3.6, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [L4] 2025 #19: a cube in the ministry's drawing, the line through a named vertex and a named point of the cube; published: E and
# the centre of the top face (f2q42), C or A and the centre of the cube (n9q23, u6e5q8), G and A of a cuboid (u6e8q9), G and N, the
# centre of the face OEAD (f20q43), D and M, the midpoint of the vertical edge FB (f28q42); here the midpoint of an edge on the FLOOR
# of the cube, M of EF (M(6, 3, 0), on the xy-plane), and the top vertex C (edge 6: CM = <6, -3, -6> = 3<2, -1, -2>); options = the
# grid of f20q43: direction M - C or the position vector of M (<6, 3, 0> = 3<2, 1, 0>) x through C or through C misread as (6, 0, 6)
# (x and y swapped: the vertex A)
IndexQ('f35q43', U6[2], 'medium',
  r"في الشكل الآتي مكعّب طول حرفه $6$ وحدات، أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. إذا كانت $M$ نقطة منتصف الحرف $\overline{EF}$ ، فإنّ معادلة متجهة للمستقيم المارّ بالرأس $C$ والنقطة $M$ هي:",
  [line_opt((0, 6, 6), (2, -1, -2)), line_opt((0, 6, 6), (2, 1, 0)), line_opt((6, 0, 6), (2, -1, -2)), line_opt((6, 0, 6), (2, 1, 0))],
  r"من الشكل: $C(0,\,6,\,6)$ ، و $E(6,\,0,\,0)$ ، $F(6,\,6,\,0)$ ، فمنتصف $\overline{EF}$ هو $M(6,\,3,\,0)$" "\n"
  r"$\overrightarrow{CM}=\langle 6,\,-3,\,-6\rangle=3\langle 2,\,-1,\,-2\rangle$ ، فمعادلة المستقيم: $\vec{\mathbf{r}}=\langle 0,6,6\rangle+t\langle 2,-1,-2\rangle$",
  truth=lambda vals: only(vals, lambda ln: on_line(C43_35, ln) and on_line(M43_35, ln)),
  figure=figure('f35q43', iso_box(6, 6, 6, marks=[('M', M43_35, (0.0, 0.085))]), 3.4, 3.4),
  tag='المستقيم المار بنقطتين من شكل ثلاثي الأبعاد'),
# [D4] 2026 #43: three points, two side vectors given -> a dot product (MN . MP from MN and PN); earlier uses: f2q44, f15q44 (the
# model's arrangement, both given vectors pointing INTO the common vertex), f3q44, f13q45 (the same, other letters), f9q44 (AB and CB
# into B, the product at C), f27q45 (both given vectors LEAVE A, the product at B: <2, 3, -1>, <4, -1, 2>); here the one arrangement not used
# yet, a CHAIN: HK = <3, 2, -2> and KL = <-2, 1, 3> (one into K, one out of K), so the third side is a sum, HL = HK + KL = <1, 3, 1> (no
# reversal), and HK . HL = 7; options = the model's: +-(right value) (HL or LH) x +-(the given vectors multiplied directly, HK . KL = -10)
Q('f35q44', U6[3], 'medium',
  r"إذا كانت $H,\ K,\ L$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{HK}=\langle 3,\,2,\,-2\rangle$ ، $\overrightarrow{KL}=\langle -2,\,1,\,3\rangle$ ، فإنّ $\overrightarrow{HK}\cdot\overrightarrow{HL}$ يساوي:",
  [O('7', 7), O('-7', -7), O('-10', -10), O('10', 10)],
  r"$\overrightarrow{HL}=\overrightarrow{HK}+\overrightarrow{KL}=\langle 3-2,\ 2+1,\ -2+3\rangle=\langle 1,\,3,\,1\rangle$" "\n"
  r"$\overrightarrow{HK}\cdot\overrightarrow{HL}=3(1)+2(3)+(-2)(1)=3+6-2=7$",
  truth=V(3, 2, -2).dot(V(3, 2, -2) + V(-2, 1, 3)), tag='الضرب القياسي ومتجهات بين نقاط'),
# [bg6.3-3] BOOK gap (not in papers 1-30): the work done by a constant force, W = F . d, d the displacement between two points
# (N, m, J); book S2 p. 153 ex. 14 (a conveyor belt moves a bag from (1, 1, 1) to (9, 4, 7) with F = 5i - 3j + k, the rule
# W = F . d given in the exercise); template 2023s #19 (u . c with u = AB built from two points): a robotic arm moves a box from
# A(1, 4, -2) to B(5, 1, 0) with F = 3i - 2j + 4k, d = AB = <4, -3, 2>, W = 12 + 6 + 8 = 26 J (the rule given in the stem as the
# book does); options = 2x2 grid: d = AB (right) or BA x the product (-2)(-3) = 6 kept or taken as -6
Q('f35q45', U6[3], 'easy',
  r"تُحرّك ذراع آلية صندوقًا في مسار مستقيم من النقطة $A(1,\,4,\,-2)$ إلى النقطة $B(5,\,1,\,0)$ بقوّة ثابتة $\vec{\mathbf{F}}=3\hat{i}-2\hat{j}+4\hat{k}$ (القوّة بالنيوتن والمسافة بالمتر). إذا كان الشغل $W$ (بالجول) الذي تبذله قوّة ثابتة يساوي: $W=\vec{\mathbf{F}}\cdot\vec{\mathbf{d}}$ ، حيث $\vec{\mathbf{d}}$ متجه الإزاحة، فإنّ الشغل الذي تبذله القوّة $\vec{\mathbf{F}}$ هو:",
  [D('26', 'J'), D('-26', 'J'), D('14', 'J'), D('-14', 'J')],
  r"متجه الإزاحة: $\vec{\mathbf{d}}=\overrightarrow{AB}=\langle 5-1,\ 1-4,\ 0-(-2)\rangle=\langle 4,\,-3,\,2\rangle$" "\n"
  r"$W=\vec{\mathbf{F}}\cdot\vec{\mathbf{d}}=3(4)+(-2)(-3)+4(2)=12+6+8=26\ \text{J}$",
  truth=V(3, -2, 4).dot(V(5, 1, 0) - V(1, 4, -2)), tag='الضرب القياسي: الشغل المبذول'),
# ---------------- unit 7
# [G5] 2025 #21: which experiment is geometric; published: "which IS geometric" with four different experiments (passers-by until
# blood group O, f3q46; two dice until a double, f19q46) and "which is NOT" (f27q46: three geometric experiments and pupils chosen
# without replacement); here another question on ONE experiment: discs drawn from a bag (6 red, 14 blue), X = the number of discs
# drawn, and the options are the conditions under which X is geometric; options = 2x2 grid: every disc put back (the probability
# of a red disc stays 6/20) or not x the drawing stops at the first red disc or at the second
IndexQ('f35q46', U7[1], 'easy',
  r"يحتوي كيس على $20$ قرصًا متماثلًا، منها $6$ أقراص حمراء والباقي زرقاء، تُسحب منه أقراص عشوائيًّا واحدًا تلو الآخر، ويدلّ المتغيّر العشوائي $X$ على عدد الأقراص المسحوبة. يكون $X$ متغيّرًا عشوائيًّا هندسيًّا إذا:",
  [T('أُعيد كلّ قرص مسحوب إلى الكيس قبل سحب القرص التالي، وتوقّف السحب عند ظهور أوّل قرص أحمر', (True, 1)),
   T('لم يُعَد أيّ قرص مسحوب إلى الكيس، وتوقّف السحب عند ظهور أوّل قرص أحمر', (False, 1)),
   T('أُعيد كلّ قرص مسحوب إلى الكيس قبل سحب القرص التالي، وتوقّف السحب عند ظهور ثاني قرص أحمر', (True, 2)),
   T('لم يُعَد أيّ قرص مسحوب إلى الكيس، وتوقّف السحب عند ظهور ثاني قرص أحمر', (False, 2))],
  r"التجربة الهندسية: محاولات مستقلّة متكرّرة، احتمال النجاح في كلٍّ منها ثابت، **وتتوقّف عند أوّل نجاح**." "\n"
  r"بإعادة كلّ قرص يبقى احتمال سحب قرص أحمر $\frac{6}{20}=0.3$ في كلّ سحبة، والتوقّف عند أوّل قرص أحمر، إذن $X\sim Geo(0.3)$ ؛ دون إعادة يتغيّر الاحتمال ($\frac{6}{20}$ ثم $\frac{6}{19}$ ...) ، والتوقّف عند ثاني قرص أحمر ليس توقّفًا عند أوّل نجاح.",
  truth=lambda vals: only(vals, lambda v_: geo_ok35(*v_)), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [bg7.1-8] BOOK gap (not in papers 1-30): a binomial probability over an interval set by the mean and the standard deviation,
# P(mu - sigma <= X <= mu + sigma); book S2 p. 175 ex. 41 (challenge: B(30, 0.1), P(mu <= X < mu + sigma) = P(3) + P(4)); template
# 2026 #47 (a binomial probability of two values, P(X = 0) + P(X = 1)) with the mean and the variance of 2024s #22: X ~ B(3, 1/4),
# mu = sigma = 3/4, the closed interval [0, 1.5] holds X = 0, 1 (the model's two values) -> 27/64 + 27/64 = 27/32 (u7e2q4 has B(4, 1/2)
# with sigma = 1 and the strict interval, X = 2 only); options = list of nameable slips: the right pair, the complement (5/32), one value
# only (X = 0 at the end mu - sigma = 0 left out, as if the inequality were strict: 27/64), mu + sigma = 1.5 rounded up to 2 (X = 0, 1, 2: 63/64)
Q('f35q47', U7[1], 'medium',
  r"إذا كان: $X\sim B\left(3,\,\dfrac{1}{4}\right)$ ، وكان $\mu$ و $\sigma$ التوقّع والانحراف المعياري للمتغيّر العشوائي $X$ على الترتيب، فإنّ $P(\mu-\sigma\le X\le\mu+\sigma)$ تساوي:",
  [O(r'\frac{27}{32}', R(27, 32)), O(r'\frac{5}{32}', R(5, 32)), O(r'\frac{27}{64}', R(27, 64)), O(r'\frac{63}{64}', R(63, 64))],
  r"$\mu=np=\dfrac34=0.75$ ، $\sigma=\sqrt{np(1-p)}=\sqrt{\dfrac{9}{16}}=\dfrac34=0.75$ ، فالفترة $[0,\ 1.5]$ ، وفيها $X=0$ و $X=1$" "\n"
  r"$P(X=0)+P(X=1)=\left(\dfrac34\right)^3+3\cdot\dfrac14\left(\dfrac34\right)^2=\dfrac{27}{64}+\dfrac{27}{64}=\dfrac{27}{32}$",
  truth=lambda: (lambda m_, s_: sum(binom(3, R(1, 4), k_) for k_ in range(4) if m_ - s_ <= k_ <= m_ + s_))(R(3, 4), sqrt(R(9, 16))),
  tag='توزيع ذي الحدين: احتمال فترة حول التوقع'),
# [N6] 2026 #49: P(-k/16 < Z < k/16) = 0.516 -> k; earlier uses: f6q50, f8q50, f12q50 (the Z form, k divided by c = 15, 7, 4), f2q50,
# f16q50 (the X form P(mu - k < X < mu + k)), f21q50 (P(-3k < Z < 3k)), f25q50 (sigma unknown); here the other region of the same
# symmetric interval, the two TAILS outside it given: P(Z < -k/9) + P(Z > k/9) = 0.2302 -> each tail 0.1151 -> P(Z < k/9) = 0.8849
# -> k/9 = 1.2 -> k = 10.8 (c = 9 not used yet); options = 2x2 grid: z right (1.2) or the tails not halved (1 - 0.2302 = 0.7698
# looked up as P(Z < z): the closest entry below, 0.7673, z = 0.73) x 9z (right) or 9/z (the equation inverted)
Q('f35q48', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P\left(Z<-\dfrac{k}{9}\right)+P\left(Z>\dfrac{k}{9}\right)=0.2302$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [D('10.8'), D('7.5'), D('6.57'), D('12.33')],
  r"المنطقتان الطرفيتان متماثلتان حول $0$ ، فمساحة كلٍّ منهما $\dfrac{0.2302}{2}=0.1151$ ، إذن $P\left(Z<\dfrac k9\right)=1-0.1151=0.8849$" "\n"
  r"من الجدول: $\dfrac k9=1.2 \Rightarrow k=9\times1.2=10.8$",
  truth=lambda: 9*zclosest(1 - R(2302, 10000)/2, ZS35),
  lead=ztable_note([48, 49], *ZS35), group=2, tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
# [N8] 2023s #25 / 2024 #24: sigma written in terms of mu; published: a probability from N(mu, c mu^2) (P(X > 2 mu) with c = 1/4,
# 16/25, 25/36 and 4/9 (n9q30: 0.0668); P(X < mu/2) with 1/25; P(mu/2 < X < 3 mu/2) with 1/9), sigma from a z-score (f18q50) and mu from
# a tail with sigma = mu/4 (f30q48); here the model asked the other way round with a constant not used yet: the tail above 2 mu given,
# P(X > 2 mu) = 0.0808, and the constant a of the variance a mu^2 asked: P(Z < z) = 0.9192 -> z = 1.4 -> mu/(sqrt(a) mu) = 1.4 ->
# sqrt(a) = 5/7 -> a = 25/49 (the table shared with item 48); options = 2x2 grid: sqrt(a) = 1/z (right) or z (the equation inverted)
# x squared (the variance) or not
Q('f35q49', U7[2], 'hard',
  r"إذا كان: $X\sim N\left(\mu,\,a\mu^{2}\right)$ ، حيث $\mu>0$ ، وكان: $P(X>2\mu)=0.0808$ ، فإنّ قيمة الثابت $a$ هي:",
  [O(r'\frac{25}{49}', R(25, 49)), O(r'\frac{49}{25}', R(49, 25)), O(r'\frac{5}{7}', R(5, 7)), O(r'\frac{7}{5}', R(7, 5))],
  r"$\sigma=\sqrt{a\mu^2}=\sqrt a\,\mu$ ، و $P(X<2\mu)=1-0.0808=0.9192$ ، ومن الجدول $z=1.4$" "\n"
  r"$\dfrac{2\mu-\mu}{\sqrt a\,\mu}=1.4 \Rightarrow \dfrac{1}{\sqrt a}=\dfrac75 \Rightarrow \sqrt a=\dfrac57 \Rightarrow a=\dfrac{25}{49}$",
  truth=lambda: (lambda z_: solve((2*mu35 - mu35)/(sqrt(asq_35)*mu35) - z_, asq_35)[0])(zclosest(1 - R(808, 10000), ZS35)),
  tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
# [n21-48] E (expected; the 2008 book, the effect of mu and sigma on the normal curve), template 2024s #24 / 2026r #23 (an item
# read from a drawn normal curve) with «أيُّ الآتية»; published: the two curves given and the inequalities of mu and sigma asked
# (f21q48 apples, f13q49 swimmers: one mean), the two distributions given and the four panels as options (f19q48), three curves and the
# equal parameters (f27q48); here the mixed ask: ONE curve's distribution given (the drying times of paint A ~ N(54, 16), the tick 54
# under its peak; no published item uses paint, nor these means) and the possible distribution of the other drawn curve asked (B: to the right, wider and
# lower); options = 2x2 grid: the mean read from the position (74, right) or from the height (the lower curve given the smaller mean, 38)
# x the variance read from the spread (49 > 16, right) or from the height (the lower curve given the smaller variance, 9)
IndexQ('f35q50', U7[2], 'easy',
  r"يُبيّن الشكل الآتي منحنيي التوزيع الطبيعي لأزمنة جفاف نوعين من الطلاء $A$ و $B$ (بالدقائق)، حيث: $X_A\sim N(54,\,16)$. أيُّ الآتية يمكن أن يكون توزيع أزمنة جفاف الطلاء من النوع $B$؟",
  [T(r'$X_B\sim N(74,\,49)$', (74, 49)), T(r'$X_B\sim N(74,\,9)$', (74, 9)), T(r'$X_B\sim N(38,\,49)$', (38, 49)),
   T(r'$X_B\sim N(38,\,9)$', (38, 9))],
  r"قمّة المنحنى $B$ على يمين قمّة المنحنى $A$ (التي فوق $54$) ، إذن $\mu_B>54$" "\n"
  r"والمنحنى $B$ أكثر انتشارًا (أعرض وأقلّ ارتفاعًا)، إذن $\sigma_B>\sigma_A=4$ ، أي $\sigma_B^2>16$ ، وهذا في $N(74,\,49)$ فقط",
  truth=lambda vals: only(vals, lambda v_: sign(v_[0] - MU50_35['A']) == sign(MU50_35['B'] - MU50_35['A'])
                          and sign(v_[1] - SG50_35['A']**2) == sign(SG50_35['B'] - SG50_35['A'])),
  figure=figure('f35q50', fig_curves35, 4.2, 2.4), tag='التوزيع الطبيعي: مقارنة منحنيين'),
]
