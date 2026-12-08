"""Full-year mock paper 31, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template."""
from s2_helpers import *
from u6_helpers import poly_fig, ijk_opt, iso_box
from u7_helpers import zclosest
from fy_helpers import *

kq_31 = Symbol('k')
A38_31, B38_31 = V(2, -1, 3), V(6, -1, 0)                                         # items 38-39: the points of the shared stem
C38_31 = V(kq_31, 1, 9)
U39_31 = V(-3, 1, 3)                                                              # item 39: the vector AC is parallel to
PG40_31 = {'S': (0.0, 0.0), 'T': (4.2, 0.0), 'U': (5.6, 2.6), 'V': (1.4, 2.6), 'Y': (2.8, 1.3), 'Z': (5.367, 2.167)}  # TZ = (5/6) TU
B41_31 = (5, 7, 3)                                                                # item 41: the far vertex B of the box
VTX41_31 = (lambda dx, dy, dz: {'O': (0, 0, 0), 'E': (dx, 0, 0), 'F': (dx, dy, 0), 'G': (0, dy, 0), 'D': (0, 0, dz), 'A': (dx, 0, dz),
                                'B': (dx, dy, dz), 'C': (0, dy, dz)})(*B41_31)   # the vertices as iso_box draws them
TRI43_31 = {'K': (0.0, 0.0), 'L': (4.6, 0.0), 'M': (1.2, 3.0), 'P': (1.725, 0.0), 'Q': (0.45, 1.125)}  # KP = (3/8) KL, KQ = (3/8) KM
Q44_31 = (V(1, -2, 0), V(4, -2, 4), V(4, 2, 7), V(1, 2, 3))                       # item 44: A, B, C, D
A45_31, B45_31, C45_31 = V(3, -2, 1), V(2, -1, 1), V(1, 1, -1)                    # item 45: the triangle ABC
ZS31 = (R(12, 10), R(15, 10), R(18, 10), R(2))                                    # the one table of items 49 and 50


def quad_kind31(a_, b_, c_, d_):
    """(adjacent sides equal?, right angle?) of the parallelogram ABCD (AB = DC is checked first)"""
    ab, ad = b_ - a_, d_ - a_
    assert ab == c_ - d_, 'ABCD is not a parallelogram'
    return (ab.dot(ab) == ad.dot(ad), ab.dot(ad) == 0)


def prob31(v_):
    """P(X = k) for X ~ Geo(0.5) ('g', k) or Y ~ B(5, 0.5) ('b', k): zero outside the values the variable can take"""
    kind, k_ = v_
    if kind == 'g':
        return geo(R(1, 2), k_) if k_ >= 1 else 0
    return binom(5, R(1, 2), k_) if 0 <= k_ <= 5 else 0


B31_2 = [
# ---------------- unit 6
# [VP] 2026 #39-40: shared stem A(2, -1, 3), B(6, -1, 0), C(k, 1, 9) (the unknown in the first coordinate of C); published VP pairs: unit
# vector + collinear (f1, f14), midpoint + parallelogram (f3), AB = BD + |AC| (f6, the model), AE = 3AB + |BC| (f8), C between A and B +
# |k AB| (f12), AB = DC + the kind of triangle (f17), a ratio point + |EG| (f19); this item asks the vector of magnitude 10 in the direction
# of BA (as 2024 #18 / 2026r #14, the direction from two points and against the order they are named in; f25q40: along PQ, 18 = 2|PQ|);
# |BA| = 5 (published direction vectors have the magnitudes 3, 7, 9, 11, 13, and the asked magnitudes 6, 14, 15, 18, 21, 22, 26, 27);
# options = 2x2 grid: divided by |BA| = 5 or by |BA|^2 = 25 (the root forgotten) x BA or AB
Q('f31q38', U6[1], 'medium',
  r"المتجه الذي مقداره $10$ وحدات وفي اتجاه $\overrightarrow{BA}$ هو:",
  [vec_opt(-8, 0, 6), vec_opt(8, 0, -6), vec_opt(R(-8, 5), 0, R(6, 5)), vec_opt(R(8, 5), 0, R(-6, 5))],
  r"$\overrightarrow{BA}=A-B=\langle 2-6,\ -1-(-1),\ 3-0\rangle=\langle -4,\,0,\,3\rangle$ ، و $|\overrightarrow{BA}|=\sqrt{16+0+9}=5$" "\n"
  r"المتجه المطلوب $10\times\dfrac{1}{5}\langle -4,\,0,\,3\rangle=2\langle -4,\,0,\,3\rangle=\langle -8,\,0,\,6\rangle$",
  truth=(lambda d_: T3(10*d_/d_.norm()))(A38_31 - B38_31),
  tag='متجه بمقدار معلوم في اتجاه معلوم',
  lead=shared(r"إذا كانت: $A(2,\,-1,\,3)$ ، $B(6,\,-1,\,0)$ ، $C(k,\,1,\,9)$ ثلاث نقاط في الفضاء، حيث $k$ ثابت", 38, 39)),
# [VP] 2026 #39-40: shared stem A, B, C(k, 1, 9); this item asks k when the vector AC is parallel to the given u = <-3, 1, 3> (as 2025 #18,
# u || v -> a; no VP item asks a parallel condition: f6, f8, f19 take k from a magnitude, f1, f12, f14 from collinear points): AC =
# <k - 2, 2, 6> = 2u -> k - 2 = -6 -> k = -4; options = 2x2 grid: A's coordinate subtracted (k - 2) or added (k + 2) x the ratio 2 or its
# reciprocal 1/2 (u = 2 AC read for AC = 2u)
Q('f31q39', U6[1], 'medium',
  r"إذا كان المتجه $\overrightarrow{AC}$ يوازي المتجه $\vec{\mathbf{u}}=\langle -3,\,1,\,3\rangle$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('-4', -4), O('-8', -8), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{7}{2}', -R(7, 2))],
  r"$\overrightarrow{AC}=C-A=\langle k-2,\ 1-(-1),\ 9-3\rangle=\langle k-2,\,2,\,6\rangle$ ، ومن المركّبتين الثانية والثالثة: $\dfrac21=\dfrac63=2$ ، إذن $\overrightarrow{AC}=2\vec{\mathbf{u}}$" "\n"
  r"$k-2=2(-3)=-6 \Rightarrow k=-4$",
  truth=lambda: solve(list((C38_31 - A38_31).cross(U39_31)), kq_31, dict=True)[0][kq_31],
  tag='توازي المتجهات وإيجاد ثابت'),
# [v3a] 2026 #44: parallelogram, Y the midpoint of a diagonal, Z on a side with a ratio k:1, k from the given YZ; earlier uses: f3q41,
# f5q39, f13q40, f15q40, f21q40, f28q38 (Z always on a PRODUCED side, beyond the first, second, third or fourth vertex, and the ratio
# whole side : extension) and f10q39 (Z between the ends, 6a, 8b, k = 3); here Z lies ON the side TU itself, between its ends, and the ratio
# is part : part, TZ:ZU = k:1 (new letters STUV, ST = 4a, SV = 12b; published sides 4 and 6, 8 and 6, 6 and 8, 4 and 10): YU = (1/2)SU =
# 2a + 6b, UZ = YZ - YU = -2b, so ZU = 2b, TZ = 10b and k = 5; options = the model's list: k, the coefficient of TZ (stopped early: 10),
# the coefficient of the whole side TU (12), the ratio read the other way (1/5)
Q('f31q40', U6[1], 'medium',
  r"في الشكل الآتي $STUV$ متوازي أضلاع، فيه: $\overrightarrow{ST}=4\vec{\mathbf{a}}$ ، $\overrightarrow{SV}=12\vec{\mathbf{b}}$ ، والنقطة $Y$ منتصف القطر $\overline{SU}$. إذا كانت النقطة $Z$ تقع على $\overline{TU}$ بحيث $TZ:ZU=k:1$ ، وكان: $\overrightarrow{YZ}=2\vec{\mathbf{a}}+4\vec{\mathbf{b}}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('5', 5), O('10', 10), O('12', 12), O(r'\frac{1}{5}', R(1, 5))],
  r"$\overrightarrow{YU}=\dfrac12\overrightarrow{SU}=\dfrac12(4\vec{\mathbf{a}}+12\vec{\mathbf{b}})=2\vec{\mathbf{a}}+6\vec{\mathbf{b}}$ ، و $\overrightarrow{UZ}=\overrightarrow{YZ}-\overrightarrow{YU}=-2\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{TU}=\overrightarrow{SV}=12\vec{\mathbf{b}}$ ، و $ZU=2$ (بوحدة $\vec{\mathbf{b}}$) ، $TZ=12-2=10$ ، إذن $TZ:ZU=10:2=5:1$ و $k=5$",
  truth=lambda: (lambda T_, U_, Y_: solve(list(T_ + kq_31/(kq_31 + 1)*(U_ - T_) - Y_ - Matrix([2, 4])), kq_31, dict=True)[0][kq_31])(
      Matrix([4, 0]), Matrix([4, 12]), Matrix([4, 12])/2),
  figure=figure('f31q40', poly_fig(PG40_31, [('T', 'U'), ('U', 'V'), ('S', 'U')],
                                   [('S', 'T', r'$4\vec{\mathbf{a}}$', (-0.25, -0.42)), ('S', 'V', r'$12\vec{\mathbf{b}}$', (-0.85, 0.0))],
                                   {'S': (-0.3, -0.2), 'T': (0.08, -0.3), 'U': (0.1, 0.06), 'V': (-0.2, 0.1), 'Y': (-0.08, -0.36),
                                    'Z': (0.14, -0.1)},
                                   dashed=[('Y', 'Z')]), 3.6, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v14b] 2023 #14: the coordinates of one labelled vertex read from the ministry's drawing; earlier uses: the vertex above the x-axis end
# of a cube (the model), the top front vertex B with the edge lengths on the edges (f10q42), F from the two top vertices A and C
# (f15q38), C from the far vertex B (f27q40), all asking COORDINATES; here the question the other way round: the far vertex B(5, 7, 3)
# is given and the student names the vertex whose coordinates are (5, 0, 3) (the drawing of 2026 #41, a new box 5 x 7 x 3; published
# boxes 4 x 6 x 3, 3 x 5 x 4, 4 x 5 x 3, 4 x 6 x 4, 6 x 2 x 4, 2 x 8 x 6 and cubes); options = 2x2 grid: the x and y axes read right or
# swapped (C) x the height read or lost (E, and G for both slips)
IndexQ('f31q41', U6[1], 'easy',
  r"في الشكل الآتي متوازي مستطيلات أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. إذا كانت إحداثيات الرأس $B$ هي $(5,\,7,\,3)$ ، فإنّ الرأس الذي إحداثياته $(5,\,0,\,3)$ هو:",
  [T('$A$', 'A'), T('$C$', 'C'), T('$E$', 'E'), T('$G$', 'G')],
  r"الرأس $B$ يقابل نقطة الأصل، فأطوال الأحرف: $OE=5$ (على المحور $x$) ، $OG=7$ (على المحور $y$) ، $OD=3$ (على المحور $z$)" "\n"
  r"النقطة $(5,\,0,\,3)$: نسير $5$ على المحور $x$ فنصل إلى $E$ ، ولا نتحرّك في اتجاه $y$ ، ثم نصعد $3$ ، فنصل إلى الرأس $A$ الذي فوق $E$",
  truth=lambda vals: only(vals, lambda v_: VTX41_31[v_] == (5, 0, 3)),
  figure=figure('f31q41', iso_box(*B41_31, sides={'O': (-1.1, 0.68), 'B': (1.0, -0.55)}), 3.4, 3.2), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [v1a] 2024 #17: the position vector of the midpoint of a segment whose ends are given with i, j, k; earlier uses: OC, OD (f2q38), A, B
# under one stem (f3q38), points P, Q (f18q38), OA and AB (f22q41), ends with missing components (f25q38), a cable in a context (f14q42),
# all asking the POSITION vector OM; here another question on the same object: the vector PM from one END to the midpoint, PM = (1/2)PQ;
# options = the vector PM, OM = (1/2)(OP + OQ) (the position vector the model asks), PQ (the half forgotten), MP (reversed)
Q('f31q42', U6[1], 'easy',
  r"إذا كانت $M$ نقطة منتصف $\overline{PQ}$ ، وكان: $\overrightarrow{OP}=3\hat{i}-5\hat{j}+2\hat{k}$ ، $\overrightarrow{OQ}=-\hat{i}+7\hat{j}+6\hat{k}$ ، فإنّ المتجه $\overrightarrow{PM}$ هو:",
  [ijk_opt(-2, 6, 2), ijk_opt(1, 1, 4), ijk_opt(-4, 12, 4), ijk_opt(2, -6, -2)],
  r"$\overrightarrow{PQ}=\overrightarrow{OQ}-\overrightarrow{OP}=-4\hat{i}+12\hat{j}+4\hat{k}$" "\n"
  r"$M$ منتصف $\overline{PQ}$ ، إذن $\overrightarrow{PM}=\dfrac12\overrightarrow{PQ}=-2\hat{i}+6\hat{j}+2\hat{k}$",
  truth=T3((V(-1, 7, 6) - V(3, -5, 2))/2), tag='المتجهات: منتصف قطعة مستقيمة'),
# [bg6.2-2] BOOK gap (not in papers 1-30): parallel segments in a figure, P and Q divide two sides of a triangle in the same ratio, so PQ is
# a multiple of the third side, PQ = k LM; book S2 p. 126-127 Ex. 2 (OP:PM = 2:5, ON = (7/2)OQ -> PQ = (2/7)MN) and its أتحقق, p. 140
# ex. 38; template 2024s #16 (a triangle with its two side vectors on the figure, points dividing sides in a given ratio, a vector =
# k(...) -> k): triangle KLM, KL = 8a, KM = 16b, KP:PL = KQ:QM = 3:5 -> KP = 3a, KQ = 6b, PQ = 6b - 3a = (3/8)(16b - 8a) = (3/8)LM
# (nearest: f22q39 the midsegment GH, f8q40 and f17q41 k for OP or PO); options = 2x2 grid: the fraction 3/8 of the side or the
# part-to-part ratio 3/5 x PQ against LM or along ML (QP for PQ)
Q('f31q43', U6[2], 'medium',
  r"في الشكل الآتي $KLM$ مثلث، فيه: $\overrightarrow{KL}=8\vec{\mathbf{a}}$ ، $\overrightarrow{KM}=16\vec{\mathbf{b}}$. إذا كانت النقطة $P$ تقع على $\overline{KL}$ بحيث $KP:PL=3:5$ ، والنقطة $Q$ تقع على $\overline{KM}$ بحيث $KQ:QM=3:5$ ، وكان: $\overrightarrow{PQ}=k\,\overrightarrow{LM}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O(r'\frac{3}{8}', R(3, 8)), O(r'-\frac{3}{8}', -R(3, 8)), O(r'\frac{3}{5}', R(3, 5)), O(r'-\frac{3}{5}', -R(3, 5))],
  r"$\overrightarrow{KP}=\dfrac38\overrightarrow{KL}=3\vec{\mathbf{a}}$ ، $\overrightarrow{KQ}=\dfrac38\overrightarrow{KM}=6\vec{\mathbf{b}}$ ، إذن $\overrightarrow{PQ}=\overrightarrow{KQ}-\overrightarrow{KP}=6\vec{\mathbf{b}}-3\vec{\mathbf{a}}$" "\n"
  r"$\overrightarrow{LM}=\overrightarrow{KM}-\overrightarrow{KL}=16\vec{\mathbf{b}}-8\vec{\mathbf{a}}$ ، و $6\vec{\mathbf{b}}-3\vec{\mathbf{a}}=\dfrac38(16\vec{\mathbf{b}}-8\vec{\mathbf{a}})$ ، إذن $k=\dfrac38$",
  truth=lambda: (lambda KL_, KM_: solve(list(R(3, 8)*KM_ - R(3, 8)*KL_ - kq_31*(KM_ - KL_)), kq_31, dict=True)[0][kq_31])(
      Matrix([8, 0]), Matrix([0, 16])),
  figure=figure('f31q43', poly_fig(TRI43_31, [('L', 'M')],
                                   [('K', 'L', r'$8\vec{\mathbf{a}}$', (0.0, -0.5)), ('K', 'M', r'$16\vec{\mathbf{b}}$', (-1.05, 0.25))],
                                   {'K': (-0.32, -0.22), 'L': (0.1, -0.22), 'M': (-0.1, 0.12), 'P': (-0.06, -0.38), 'Q': (-0.36, 0.02)},
                                   dashed=[('P', 'Q')]), 3.6, 2.6),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [bg6.3-2] BOOK gap (not in papers 1-30): the kind of a quadrilateral from its vertices (parallelogram, rectangle, rhombus or square:
# equal parallel opposite sides, equal adjacent sides, a right angle); book S2 p. 137 ex. 5, p. 140 ex. 38, p. 153 ex. 16-19, p. 154
# ex. 37 (rhombus); template 2026 #45 (a figure in space whose right angle is not stated, checked with the dot product) with the text
# options of 2025 #21 (as f29q38, the kind of a triangle): A(1, -2, 0), B(4, -2, 4), C(4, 2, 7), D(1, 2, 3): AB = DC = <3, 0, 4>,
# AD = <0, 4, 3>, |AB| = |AD| = 5, AB . AD = 12 (not 0), so a rhombus that is not a square (its diagonals ARE perpendicular, AC . BD = 0,
# the trap); options = 2x2 grid: the equal adjacent sides found or missed x a right angle claimed (from AC . BD = 0) or not
IndexQ('f31q44', U6[3], 'medium',
  r"إذا كانت النقاط: $A(1,\,-2,\,0)$ ، $B(4,\,-2,\,4)$ ، $C(4,\,2,\,7)$ ، $D(1,\,2,\,3)$ رؤوس الشكل الرباعي $ABCD$ ، فإنّ العبارة الصحيحة التي تصف الشكل $ABCD$ هي:",
  [T('معيّن ليس مربّعًا', (True, False)), T('مربّع', (True, True)), T('مستطيل ليس مربّعًا', (False, True)),
   T('متوازي أضلاع ليس مستطيلًا ولا معيّنًا', (False, False))],
  r"$\overrightarrow{AB}=\langle 3,\,0,\,4\rangle=\overrightarrow{DC}$ ، فالشكل متوازي أضلاع، و $\overrightarrow{AD}=\langle 0,\,4,\,3\rangle$" "\n"
  r"$|\overrightarrow{AB}|=\sqrt{9+16}=5=|\overrightarrow{AD}|$ ، و $\overrightarrow{AB}\cdot\overrightarrow{AD}=0+0+12=12\neq0$ ، إذن الشكل معيّن ليس مربّعًا",
  truth=lambda vals: only(vals, lambda v_: v_ == quad_kind31(*Q44_31)),
  tag='نوع الشكل الرباعي من رؤوسه'),
# [D9] E (expected: the angle of a triangle from its vertices, essays 2023-2025), template 2025 #20 (the angle between two vectors): the
# angle ABC needs BA and BC (both starting at B); earlier uses: 30-60-90 triangles from coordinates (f2q45: pi/6, f18q45: pi/3), position
# vectors in i, j, k with the slip of the angle between the position vectors (f22q44: 5 pi/6), a 120-degree angle at B(2, 1, -1) (n4q25);
# here an OBTUSE angle of the pi/4 family, 3 pi/4, from coordinates: BA = <1, -1, 0>, |BA| = sqrt 2, BC = <-1, 2, -2>, |BC| = 3, cos B =
# -3/(3 sqrt 2); options = a list of four nameable slips (every grid {t, pi - t, s, pi - s} of special angles is already an option set of
# u6-l3): the right angle, one vector reversed (pi/4), the root of |BA|^2 = 2 forgotten (cos = -1/2: 2 pi/3), the angle AOC between the
# position vectors of A and C (OA . OC = 0: pi/2)
Q('f31q45', U6[3], 'medium',
  r"إذا كانت النقاط: $A(3,\,-2,\,1)$ ، $B(2,\,-1,\,1)$ ، $C(1,\,1,\,-1)$ رؤوس المثلث $ABC$ ، فإنّ قياس الزاوية $ABC$ هو:",
  [O(r'\frac{3\pi}{4}', 3*pi/4), O(r'\frac{\pi}{4}', pi/4), O(r'\frac{2\pi}{3}', 2*pi/3), O(r'\frac{\pi}{2}', pi/2)],
  r"$\overrightarrow{BA}=\langle 1,\,-1,\,0\rangle$ ، $\overrightarrow{BC}=\langle -1,\,2,\,-2\rangle$ ، $\overrightarrow{BA}\cdot\overrightarrow{BC}=-1-2+0=-3$" "\n"
  r"$|\overrightarrow{BA}|=\sqrt2$ ، $|\overrightarrow{BC}|=3$ ، و $\cos\theta=\dfrac{-3}{\sqrt2\times3}=-\dfrac{1}{\sqrt2}$ ، إذن $\theta=\dfrac{3\pi}{4}$",
  truth=ang(A45_31 - B45_31, C45_31 - B45_31), tag='الزاوية بين متجهين: زاوية في مثلث'),
# ---------------- unit 7
# [bg7.1-3] BOOK gap (not in papers 1-30): the values a variable can take (its support): a geometric variable takes x = 1, 2, 3, ...
# (P(X = 0) = 0: the first success needs at least one trial), a binomial B(n, p) takes 0, 1, ..., n; book S2 p. 163 «أفكّر», p. 168
# «أتعلّم», p. 198 end-of-unit MCQ 2 (B(5, 0.1), P(X = 6) = 0); template 2025 #21 (which of four statements about the distributions is
# right; the geometric item of this paper): X ~ Geo(0.5), Y ~ B(5, 0.5) -> which probability is zero (nearest: f7q46 has P(X = 1) = p
# as a decoy, f14q48 and f28q47 P(X = 0) of a binomial, nonzero); options = 2x2 grid: the variable (Geo or B) x the value (0 or n = 5)
IndexQ('f31q46', U7[1], 'easy',
  r"إذا كان: $X\sim Geo(0.5)$ ، $Y\sim B(5,\,0.5)$ ، فأيُّ الآتية قيمتها صفر؟",
  [T(r'$P(X=0)$', ('g', 0)), T(r'$P(X=5)$', ('g', 5)), T(r'$P(Y=0)$', ('b', 0)), T(r'$P(Y=5)$', ('b', 5))],
  r"$X$ رقم المحاولة التي يقع فيها أوّل نجاح، فأقلّ قيمة له $1$ ، ولا يأخذ القيمة $0$: $P(X=0)=0$" "\n"
  r"أمّا $P(X=5)=(0.5)^4(0.5)$ ، $P(Y=0)=(0.5)^5$ ، $P(Y=5)=(0.5)^5$ فكلّها أعداد موجبة",
  truth=lambda vals: only(vals, lambda v_: prob31(v_) == 0),
  tag='القيم الممكنة للمتغيّر العشوائي'),
# [B4] 2025s #22: E(X) and p given -> Var(X); earlier uses: Var of a given B (f4q47, f11q47), n from E and Var (f7q47), Var from E and p
# (f2q47, f13), p from Var (f6q47, f14), P(X = a) = P(X = b) -> p -> E or Var (f5q48, f18q48), p from E and sigma (f29q47); here the
# model asked the other way round: Var(X) and p given -> E(X) = Var/(1 - p), with p above 1/2 (X ~ B(n, 0.6), Var = 4.8 -> E = 12, n = 20;
# u7e5q2 goes forward, B(n, 0.3) with E = 6 -> Var); options = list of nameable slips: Var/(1 - p) (right), Var/p (p and 1 - p swapped: 8),
# n = Var/(p(1 - p)) (stopped early: 20), Var x (1 - p) (multiplied instead of divided: 1.92)
Q('f31q47', U7[1], 'easy',
  r"إذا كان: $X\sim B(n,\,0.6)$ ، وكان: $\text{Var}(X)=4.8$ ، فإنّ $E(X)$ يساوي:",
  [O('12', 12), O('8', 8), O('20', 20), D('1.92')],
  r"$\text{Var}(X)=np(1-p)=E(X)\times(1-p)$ ، إذن $4.8=E(X)\times0.4$" "\n"
  r"$E(X)=\dfrac{4.8}{0.4}=12$ (ويكون $n=\dfrac{12}{0.6}=20$)",
  truth=lambda: (lambda n_: n_*R(6, 10))(solve(Symbol('n')*R(6, 10)*R(4, 10) - R(48, 10), Symbol('n'))[0]),
  tag='توزيع ذي الحدين: التوقع والتباين'),
# [bg7.2-4] BOOK gap (not in papers 1-30): discrete vs continuous random variable («المتغيّر العشوائي المنفصل / المتّصل»): counts (geometric,
# binomial, a number of things) are discrete, measurements (time, mass, length) are continuous; book S2 p. 180 «مفهوم أساسي» and
# «أتعلّم», p. 163 and p. 168 «أتعلّم» (Geo and B are discrete); template 2025 #21 (which experiment is geometric: four described
# experiments, one of the asked kind; nearest f3q46 and f23q47 classify experiments, not variables); options = one measured variable
# (the time to solve a problem) and three counts: the number of students taller than 170 cm in a sample (a count that mentions a length),
# a geometric count (throws until the first 6) and a count in an interval (messages in an hour)
IndexQ('f31q48', U7[2], 'easy',
  r"أيُّ المتغيّرات العشوائية الآتية متغيّر عشوائي متّصل؟",
  [T(r'الزمن الذي يستغرقه طالب يُختار عشوائيًّا لحلّ مسألة (بالدقائق)', 'c'),
   T(r'عدد الطلبة الذين تزيد أطوالهم على $170\ \text{cm}$ في عيّنة عشوائية من $30$ طالبًا', 'd'),
   T(r'عدد مرّات إلقاء حجر نرد حتى ظهور العدد $6$ أوّل مرّة', 'd'),
   T(r'عدد الرسائل التي تصل إلى هاتف خلال ساعة', 'd')],
  r"المتغيّر المتّصل يأخذ أيّ قيمة في فترة، ويأتي من القياس (الزمن، الكتلة، الطول)؛ أمّا المنفصل فيأتي من العدّ" "\n"
  r"الزمن الذي يستغرقه الطالب قياس يمكن أن يكون $3.5$ أو $3.47$ دقيقة، فهو متّصل؛ والبدائل الأخرى أعداد $0,1,2,\ldots$ فهي منفصلة",
  truth=lambda vals: only(vals, lambda v_: v_ == 'c'),
  tag='المتغيّر العشوائي المنفصل والمتّصل'),
# [N1] 2026 #48: a probability with the short table; earlier forms: P(X < a) below the mean (f3q49, f24q50), P(X > a) above the mean
# (f5q50, f6q49), P(X > a) below the mean (f8q49, f15q50, f19q49), P(a < X < b) across the mean (f2q49, f16q49), P(-a < Z < b) (f10q49,
# f13q49), from the mean to a value (f24q50), both bounds below the mean (f28q50) (f34q48 now: a percentage below a value); here the TWO
# TAILS outside an interval in a context: chocolate bars N(100, 16) g rejected when lighter than 94 g or heavier than 108 g, z = -1.5
# and 2, P = 0.0668 + 0.0228 = 0.0896 (the table shared by items 49-50); options = the grid of u7e4q10: the negative bound handled by
# symmetry or read as P(Z < 1.5) x the two tails or the middle (the accepted bars)
Q('f31q49', U7[2], 'medium',
  r"يُنتج مصنع قطع شوكولاتة كُتلها تتبع التوزيع الطبيعي: $X\sim N(100,\,16)$ بالغرام، وتُرفَض القطعة إذا قلّت كتلتها عن $94\ \text{g}$ أو زادت على $108\ \text{g}$. إذا اختيرت قطعة عشوائيًّا، فإنّ احتمال أن تكون مرفوضة هو:",
  [D('0.0896'), D('0.9104'), D('0.9560'), D('0.0440')],
  r"$\sigma=4$ ، $z_1=\dfrac{94-100}{4}=-1.5$ ، $z_2=\dfrac{108-100}{4}=2$" "\n"
  r"$P(Z<-1.5)+P(Z>2)=(1-0.9332)+(1-0.9772)=0.0668+0.0228=0.0896$",
  truth=lambda: (1 - Phi4(R(3, 2))) + (1 - Phi4(2)),
  lead=ztable_note([49, 50], *ZS31), tag='التوزيع الطبيعي: حساب احتمال'),
# [N5] 2023 #25 / 2024s #25: x from a given probability with the table; earlier forms: P(mu < X < x) (f7q49), P(X < x) above 0.5 (f9q50,
# f17q49), an upper tail with x above the mean (f10q50) or below it (f12q49: P(X > x) = 0.9332), P(x < X < mu) (f22q48), the top 10 % with
# the closest entry (f24q49); here the LOWER tail given directly, a small P(X < x) = 0.1151 (the table has no negative z: P(Z < z) = 0.1151
# -> P(Z < -z) = 0.8849, z = -1.2), in a context: exam marks N(62, 25), the lowest 11.51 % join a support programme -> the highest mark that
# sends a student there, x = 62 - 1.2(5) = 56 (f9q50 has N(65, 25) with P(X < x) = 0.9192); options = 2x2 grid (as f24q49): the lowest
# read as the lowest (- z sigma) or as the highest (+ z sigma: 68) x sigma = 5 or the variance 25 used (32, 92)
Q('f31q50', U7[2], 'medium',
  r"تتوزّع علامات الطلبة في اختبار توزيعًا طبيعيًّا: $X\sim N(62,\,25)$ ، ويلتحق الطلبة الذين علاماتهم ضمن أدنى $11.51\%$ من العلامات ببرنامج دعم. أعلى علامة يلتحق صاحبها ببرنامج الدعم هي:",
  [O('56', 56), O('68', 68), O('32', 32), O('92', 92)],
  r"المطلوب $x$ حيث $P(X<x)=0.1151$ ، و $1-0.1151=0.8849=P(Z<1.2)$ ، إذن $P(Z<-1.2)=0.1151$ و $z=-1.2$" "\n"
  r"$\dfrac{x-62}{5}=-1.2 \Rightarrow x=62-6=56$",
  truth=lambda: (lambda z_: 62 - z_*5)(zclosest(1 - R(1151, 10000), ZS31)), tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
]
