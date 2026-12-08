"""Full-year mock paper 36, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template."""
from s2_helpers import *
from u6_helpers import iso_box
from u7_helpers import zclosest, ztable
from fy_helpers import *

kq_36 = Symbol('k')
pq_36 = Symbol('p', positive=True)
mq_36 = Symbol('m')
A38_36, B38_36, C38_36 = V(3, -1, 2), V(-1, 5, 4), V(-5, kq_36, 3)   # items 38-39: the shared points (k in C)
BX40_36 = (4, 5, 6)                                                    # item 40: the box OE, OG, OD (B = (4, 5, 6))
P41_36, Q41_36 = V(7, -4, 9), V(-3, 11, 3)                             # item 41: the two ends of the zip line
U42_36, W42_36 = V(-3, 4, 2), V(2, -1, 1)                              # item 42: u and v
R43_36, D43_36, D43b_36 = V(1, -2, 2), V(3, -1, -2), V(0, -1, 1)       # item 43: l1 (point, direction), l2's direction
R45_36, D45_36, P45_36 = V(3, 4, 4), V(2, 1, 2), V(5, -1, 0)           # item 45: the path and the radar
ZS48_36 = (R(135, 100), R(14, 10), R(145, 100), R(15, 10), R(155, 100))  # item 48: the table in its stem (the paper's only one)


def nearest36(r0_, d_, p_):
    """item 45: the point of the line r0 + t d nearest to p (PF . d = 0)"""
    t_ = Symbol('t')
    t0 = solve((r0_ + t_*d_ - p_).dot(d_), t_)[0]
    return T3(r0_ + t0*d_)


B36_2 = [
# ---------------- unit 6
# [VP] 2026 #39-40: shared stem A(3, -1, 2), B(-1, 5, 4), C(-5, k, 3) (the unknown in the second coordinate of C); this item asks
# which of four vectors is parallel to AB (needs A and B only, as 2026 #39 needs no C); published item 1: a unit vector (f1q38,
# f14q38), a midpoint (f3q38), D with AB = BD (f6q38), E with AE = 3AB (f8q38), D with AB = DC (f17q38), K with EK : KF = 1 : 2
# (f19q38), a vector of magnitude 21 along BA (f31q38), D with AB = 2CD (f33q38); the parallel condition was asked only with an
# unknown (f31q39, as 2025 #18); here AB = <-4, 6, 2> = -2<2, -3, -1>, the parallel vector in the OPPOSITE direction; options =
# the ministry's list of vectors whose components differ only in sign, each wrong one parallel to AB computed with ONE component
# subtracted the wrong way round (A - B in x: <4, 6, 2>, in y: <-4, -6, 2>, in z: <-4, 6, -2>)
IndexQ('f36q38', U6[1], 'easy',
  r"أيُّ المتجهات الآتية يوازي المتجه $\overrightarrow{AB}$ ؟",
  [vec_opt(2, -3, -1), vec_opt(2, 3, -1), vec_opt(2, -3, 1), vec_opt(2, 3, 1)],
  r"$\overrightarrow{AB}=B-A=\langle -1-3,\ 5-(-1),\ 4-2\rangle=\langle -4,\,6,\,2\rangle$" "\n"
  r"$\langle 2,\,-3,\,-1\rangle=-\dfrac12\langle -4,\,6,\,2\rangle=-\dfrac12\overrightarrow{AB}$ ، فهو يوازي $\overrightarrow{AB}$ (في عكس اتجاهه)",
  truth=lambda vals: only(vals, lambda v_: par(Matrix(list(v_)), B38_36 - A38_36)),
  tag='توازي المتجهات (نص مشترك)',
  lead=shared(r"إذا كانت النقاط: $A(3,\,-1,\,2)$ ، $B(-1,\,5,\,4)$ ، $C(-5,\,k,\,3)$ ، حيث $k$ ثابت", 38, 39)),
# [VP] 2026 #39-40: shared stem A, B, C(-5, k, 3) as item 38; this item asks k when the triangle ABC is isosceles with AC = BC (the
# model's unknown from a magnitude, 2026 #40, with two magnitudes set equal: the k^2 terms cancel, (k + 1)^2 + 65 = (k - 5)^2 + 17,
# 2k + 66 = -10k + 42, 12k = -24, k = -2; published item 2: an unknown from one magnitude (f6q39, f8q39, f19q39), collinear points
# (f1q39, f14q39), the fourth vertex of a parallelogram (f3q39), the kind of the triangle (f17q39), k from a parallel vector (f31q39),
# the median length (f33q39)); options = +-k pairs, 2x2 grid: (k - (-1))^2 right or written (k - 1)^2 (8k = -24: -3) x the constants
# collected in the right order or the wrong one (66 - 42 for 42 - 66: the sign of k lost)
Q('f36q39', U6[1], 'medium',
  r"إذا كان المثلث $ABC$ متطابق الضلعين، فيه: $AC=BC$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('-2', -2), O('-3', -3), O('2', 2), O('3', 3)],
  r"$|\overrightarrow{AC}|^2=(-5-3)^2+(k+1)^2+(3-2)^2=(k+1)^2+65$ ، و $|\overrightarrow{BC}|^2=(-5+1)^2+(k-5)^2+(3-4)^2=(k-5)^2+17$" "\n"
  r"$(k+1)^2+65=(k-5)^2+17 \Rightarrow k^2+2k+66=k^2-10k+42 \Rightarrow 12k=-24 \Rightarrow k=-2$",
  truth=lambda: solve((C38_36 - A38_36).dot(C38_36 - A38_36) - (C38_36 - B38_36).dot(C38_36 - B38_36), kq_36)[0],
  tag='المتجهات: المقدار وإيجاد ثابت (نص مشترك)'),
# [n28-41] E (expected; the 2008 book, vectors in space: a cuboid with OE = a, OG = b, OD = c), template 2026 #41 (the box in the
# ministry's drawing and a midpoint) with the centre of a solid of 2025 #19 (the line through a cube vertex and its centre):
# published forms: the space diagonal FD = -a - b + c (f28q41, vertices only) and EM = b + c - a/2 with M the midpoint of an EDGE
# (f19q42); here N the CENTRE of the box, the midpoint of the space diagonal OB: ON = (1/2)(a + b + c), OA = a + c, so
# AN = ON - OA = -(1/2)a + (1/2)b - (1/2)c (N is also the midpoint of AG); options = 2x2 grid: AN or NA (the direction, ON - OA or
# OA - ON) x OA = a + c or the vertical edge EA forgotten (OA taken as a, A confused with E below it: the vector EN)
Q('f36q40', U6[1], 'medium',
  r"في الشكل الآتي متوازي مستطيلات، أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. إذا كان: $\overrightarrow{OE}=\vec{\mathbf{a}}$ ، $\overrightarrow{OG}=\vec{\mathbf{b}}$ ، $\overrightarrow{OD}=\vec{\mathbf{c}}$ ، وكانت النقطة $N$ مركز متوازي المستطيلات (نقطة منتصف القطر $\overline{OB}$)، فإنّ $\overrightarrow{AN}$ يساوي:",
  [vopt(-va/2 + vb/2 - vc/2), vopt(va/2 - vb/2 + vc/2), vopt(-va/2 + vb/2 + vc/2), vopt(va/2 - vb/2 - vc/2)],
  r"$\overrightarrow{OB}=\vec{\mathbf{a}}+\vec{\mathbf{b}}+\vec{\mathbf{c}}$ ، إذن $\overrightarrow{ON}=\dfrac12(\vec{\mathbf{a}}+\vec{\mathbf{b}}+\vec{\mathbf{c}})$ ، و $\overrightarrow{OA}=\overrightarrow{OE}+\overrightarrow{EA}=\vec{\mathbf{a}}+\vec{\mathbf{c}}$" "\n"
  r"$\overrightarrow{AN}=\overrightarrow{ON}-\overrightarrow{OA}=-\dfrac12\vec{\mathbf{a}}+\dfrac12\vec{\mathbf{b}}-\dfrac12\vec{\mathbf{c}}$",
  truth=lambda: (lambda d_: d_[0]/BX40_36[0]*va + d_[1]/BX40_36[1]*vb + d_[2]/BX40_36[2]*vc)(
      Matrix([R(BX40_36[0], 2), R(BX40_36[1], 2), R(BX40_36[2], 2)]) - Matrix([BX40_36[0], 0, BX40_36[2]])),
  figure=figure('f36q40', iso_box(*BX40_36, marks=[('N', (R(BX40_36[0], 2), R(BX40_36[1], 2), R(BX40_36[2], 2)), (0.08, 0.0))],
                                  segs=[((0, 0, 0), BX40_36)]), 3.4, 3.4),
  tag='المتجهات من شكل ثلاثي الأبعاد'),
# [v10] 2025 #14: the unit vector in the direction of GH from two points; published: P, Q (|PQ| = 13, f2q41), S, T (11, f11q40),
# two position vectors with i, j, k, direction BA (7, f21q38), one end the origin, direction PO (9, f28q40), all bare points;
# here in a CONTEXT, the direction of MOTION of a person sliding down a taut ZIP LINE from P to Q (the direction is read from the
# story: from the start to the end), PQ = <-10, 15, -6>, |PQ| = 19 (the published straight-line stories ask the displacement: the
# drone A -> B of u6e4q1 with <8, -9, -12>, |AB| = 17, the balloon f14, the submarine f5, the helicopter f35; not reused); options =
# the model's grid: normalised or not x PQ or QP
Q('f36q41', U6[1], 'easy',
  r"ينزلق شخص على حبل انزلاق مشدود في خطّ مستقيم من النقطة $P(7,\,-4,\,9)$ إلى النقطة $Q(-3,\,11,\,3)$ ، حيث الإحداثيات بالمتر. متجه الوحدة في اتجاه حركة الشخص هو:",
  [vec_opt(-R(10, 19), R(15, 19), -R(6, 19)), vec_opt(R(10, 19), -R(15, 19), R(6, 19)), vec_opt(-10, 15, -6), vec_opt(10, -15, 6)],
  r"اتجاه الحركة من $P$ إلى $Q$: $\overrightarrow{PQ}=\langle -3-7,\ 11-(-4),\ 3-9\rangle=\langle -10,\,15,\,-6\rangle$" "\n"
  r"$|\overrightarrow{PQ}|=\sqrt{100+225+36}=\sqrt{361}=19$ ، ومتجه الوحدة $\dfrac{1}{19}\langle -10,\,15,\,-6\rangle=\left\langle -\dfrac{10}{19},\,\dfrac{15}{19},\,-\dfrac{6}{19}\right\rangle$",
  truth=(lambda w_: T3(w_/w_.norm()))(Q41_36 - P41_36), tag='متجه الوحدة'),
# [v4a] 2026r #15 / 2023 #16: a linear combination of given vectors in components; published: 3u - 2v (f7q39), 2u - v + w/2
# (f10q40), u/2 - v + w with missing components (f13q41), u - 3v (f19q40), w from 2u - w = v (f22q40), -2u + v/3 (f29q41), all
# written as one combination; here the combination comes in BRACKETS, 2(u - v) - (u - 3v) = u + v (the brackets opened first, or
# each bracket computed in components); options = 2x2 grid: the minus sign before the second bracket distributed to -3v or not
# (-u - 3v: u - 5v) x the factor 2 distributed to v or not (2u - v: u + 2v)
Q('f36q42', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=\langle -3,\,4,\,2\rangle$ ، $\vec{\mathbf{v}}=\langle 2,\,-1,\,1\rangle$ ، فإنّ $2(\vec{\mathbf{u}}-\vec{\mathbf{v}})-(\vec{\mathbf{u}}-3\vec{\mathbf{v}})$ يساوي:",
  [vec_opt(-1, 3, 3), vec_opt(-13, 9, -3), vec_opt(1, 2, 4), vec_opt(-11, 8, -2)],
  r"$2(\vec{\mathbf{u}}-\vec{\mathbf{v}})-(\vec{\mathbf{u}}-3\vec{\mathbf{v}})=2\vec{\mathbf{u}}-2\vec{\mathbf{v}}-\vec{\mathbf{u}}+3\vec{\mathbf{v}}=\vec{\mathbf{u}}+\vec{\mathbf{v}}$" "\n"
  r"$\vec{\mathbf{u}}+\vec{\mathbf{v}}=\langle -3+2,\ 4-1,\ 2+1\rangle=\langle -1,\,3,\,3\rangle$",
  truth=T3(2*(U42_36 - W42_36) - (U42_36 - 3*W42_36)), tag='العمليات على المتجهات'),
# [bg6.2-1] BOOK gap (not in papers 1-30): two lines that intersect -> an unknown in one of them; book S2 p. 139 ex. 34 (S(12, -23, a):
# a = 5) and p. 154 ex. 36 (AC and BD meet -> p = -12); template 2023 #18 (a point lies on a line -> a constant) with the meeting
# point of 2024 #19: l1 = <1, -2, 2> + t<3, -1, -2>, l2 = <-2, 1, a> + s<0, -1, 1>; x gives t = -1 at once (l2's x is constant), y
# gives s = 2, z: 2 + 2 = a + 2 -> a = 2, the point (-2, -1, 4) (published: the relation or the point of two GIVEN lines, f10q43,
# f26q43, f29q43; lines with unknowns only parallel); options = small integers from nameable slips: s from -1 = 1 - s with a sign slip
# (s = -2: a = 6), one parameter for both lines (s = t = -1: a = 5), the z of the meeting point taken for a (4)
Q('f36q43', U6[2], 'medium',
  r"إذا كان المستقيمان: $\vec{\mathbf{r}}_1=\langle 1,\,-2,\,2\rangle+t\langle 3,\,-1,\,-2\rangle$ و $\vec{\mathbf{r}}_2=\langle -2,\,1,\,a\rangle+s\langle 0,\,-1,\,1\rangle$ متقاطعين، فإنّ قيمة الثابت $a$ هي:",
  [O('2', 2), O('6', 6), O('5', 5), O('4', 4)],
  r"عند نقطة التقاطع: $1+3t=-2$ ، $-2-t=1-s$ ، $2-2t=a+s$" "\n"
  r"من الأولى $t=-1$ ، ومن الثانية $-1=1-s \Rightarrow s=2$ ، ومن الثالثة $2+2=a+2 \Rightarrow a=2$ ، ونقطة التقاطع $(-2,\,-1,\,4)$",
  truth=lambda: (lambda t_, s_: solve(list(R43_36 + t_*D43_36 - (V(-2, 1, kq_36) + s_*D43b_36)), [t_, s_, kq_36], dict=True)[0][kq_36])(
      Symbol('t'), Symbol('s')),
  tag='مستقيمان متقاطعان وإيجاد ثابت'),
# [D1a] 2023 #19: perpendicular vectors, linear in the unknown; published: the unknown in a component of ONE given vector (f7q44, f8q44,
# f18q44) or of both (f28q44), and u + k v perpendicular to v (n5q20); here the two vectors are not given: they are the SIDES of a
# triangle from the vertex of a RIGHT ANGLE, the angle PQR = 90 degrees -> QP . QR = 0 with R(k, 3, 0): QP = <2, 3, 1>, QR = <k - 3, 5,
# -3>, 2k - 6 + 15 - 3 = 2k + 6 = 0 -> k = -3 (published right-angle items find the right angle, never impose it); options = 2x2 grid:
# the vectors from the vertex Q (the middle letter) or from P (the first letter: PQ . PR = -2k + 8 = 0, k = 4) x the sign of the result
Q('f36q44', U6[3], 'medium',
  r"إذا كانت: $P(5,\,1,\,4)$ ، $Q(3,\,-2,\,3)$ ، $R(k,\,3,\,0)$ ، وكانت الزاوية $PQR$ قائمة، فإنّ قيمة الثابت $k$ هي:",
  [O('-3', -3), O('4', 4), O('3', 3), O('-4', -4)],
  r"رأس الزاوية $PQR$ هو $Q$ (الحرف الأوسط)، فالمتجهان $\overrightarrow{QP}$ و $\overrightarrow{QR}$ متعامدان: $\overrightarrow{QP}=\langle 2,\,3,\,1\rangle$ ، $\overrightarrow{QR}=\langle k-3,\,5,\,-3\rangle$" "\n"
  r"$\overrightarrow{QP}\cdot\overrightarrow{QR}=2(k-3)+15-3=2k+6=0 \Rightarrow k=-3$",
  truth=lambda: solve((V(5, 1, 4) - V(3, -2, 3)).dot(V(kq_36, 3, 0) - V(3, -2, 3)), kq_36)[0], tag='التعامد وإيجاد ثوابت'),
# [D11] E (expected: the foot of the perpendicular from a point to a line, essays 2023-2025), template 2026r #20 (P not on l and F
# the foot of the perpendicular); published: t (f1q45) and the foot F (f14q45) from a point P with the general point handed over, the
# foot from the ORIGIN (f23q44); here the same object as a CONTEXT question: the point of a plane's straight path NEAREST to a radar
# (the nearest point is the foot of the perpendicular, said in the stem): (r0 - P) . d + t d . d = 9 + 9t = 0 -> t = -1,
# F = (1, 3, 2), 6 km from the radar; options = F at the t of each slip, 2x2 grid: the sign of t x P subtracted or forgotten (the
# point nearest to the ORIGIN: (r0 + t d) . d = 18 + 9t = 0, t = -2)
Q('f36q45', U6[3], 'medium',
  r"تطير طائرة في مسار مستقيم معادلته المتجهة: $\vec{\mathbf{r}}=\langle 3,\,4,\,4\rangle+t\langle 2,\,1,\,2\rangle$ ، حيث الإحداثيات بالكيلومتر، ويوجد رادار على سطح الأرض عند النقطة $P(5,\,-1,\,0)$. إحداثيات النقطة $F$ على مسار الطائرة التي تكون عندها الطائرة أقرب ما يمكن إلى الرادار (مسقط العمود من $P$ على المسار) هي:",
  [pt_opt(1, 3, 2), pt_opt(5, 5, 6), pt_opt(-1, 2, 0), pt_opt(7, 6, 8)],
  r"$F(3+2t,\ 4+t,\ 4+2t)$ ، و $\overrightarrow{PF}=\langle -2+2t,\ 5+t,\ 4+2t\rangle$ عمودي على اتجاه المسار $\langle 2,\,1,\,2\rangle$:" "\n"
  r"$2(-2+2t)+(5+t)+2(4+2t)=0 \Rightarrow 9t+9=0 \Rightarrow t=-1$ ، إذن $F(1,\,3,\,2)$",
  truth=lambda: nearest36(R45_36, D45_36, P45_36), tag='مسقط العمود من نقطة على مستقيم'),
# ---------------- unit 7
# [G4] 2026 #46: a ratio of two geometric probabilities -> E(X); earlier uses: f4q46 (4 and 7), f9q47 (5 and 7), f10q46 and f12q46
# (p asked), f16q46 (a context, the ratio as a multiple), f22q46 (the reverse, E -> the ratio), f26q46 (one apart, 4 and 5); 1 - p
# in {5/6, 4/5, 3/5, 3/4, 8/9, 1/3, 5/7} (3/7 in u7e4q1, 5/8 in u7e8q6); here the FIRST trial is in the ratio, P(X = 1) = p (the power of
# 1 - p is 0), P(X = 1)/P(X = 3) = 1/(1 - p)^2 = 81/16 -> 1 - p = 4/9, p = 5/9 (a pair {p, 1 - p} no earlier item has, so the option set is
# new) -> E(X) = 9/5; options = the model's grid: p vs 1 - p x the reciprocal (1/p, p, 1 - p, 1/(1 - p))
Q('f36q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $\dfrac{P(X=1)}{P(X=3)}=\dfrac{81}{16}$ ، فإنّ التوقّع للمتغيّر العشوائي $X$ هو:",
  [O(r'\frac{9}{5}', R(9, 5)), O(r'\frac{5}{9}', R(5, 9)), O(r'\frac{4}{9}', R(4, 9)), O(r'\frac{9}{4}', R(9, 4))],
  r"$\dfrac{P(X=1)}{P(X=3)}=\dfrac{p}{(1-p)^2\,p}=\dfrac{1}{(1-p)^2}=\dfrac{81}{16} \Rightarrow (1-p)^2=\dfrac{16}{81} \Rightarrow 1-p=\dfrac49$" "\n"
  r"$p=\dfrac59$ ، و $E(X)=\dfrac1p=\dfrac95$",
  truth=lambda: 1/[s_ for s_ in solve(geo(pq_36, 1)/geo(pq_36, 3) - R(81, 16), pq_36) if 0 < s_ < 1][0],
  tag='التوزيع الهندسي: نسبة احتمالين والتوقع'),
# [bg7.1-5] BOOK gap (not in papers 1-30): a binomial probability of a two-sided interval with mixed < and <= (for a discrete X the
# sign decides which values count); book S2 p. 174 ex. 18 (P(1 < X <= 4)), 21, 22 and p. 198 end-of-unit 13; template 2023s #22 /
# 2024 #21 (P(X = k) of a binomial variable): X ~ B(4, 3/4), P(1 < X <= 3) = P(X = 2) + P(X = 3) = 54/256 + 108/256 = 81/128
# (published: one-sided cut-offs and complements only, f20q47, f30q47); options = 2x2 grid of the two ends: X = 1 left out or taken
# in (+12/256: 87/128) x X = 3 taken in or left out (27/128; both switched, P(1 <= X < 3): 33/128)
Q('f36q47', U7[1], 'medium',
  r"إذا كان: $X\sim B\left(4,\,\dfrac{3}{4}\right)$ ، فإنّ $P(1<X\le 3)$ يساوي:",
  [O(r'\frac{81}{128}', R(81, 128)), O(r'\frac{87}{128}', R(87, 128)), O(r'\frac{27}{128}', R(27, 128)), O(r'\frac{33}{128}', R(33, 128))],
  r"القيم التي تحقّق $1<X\le3$ هي $X=2$ و $X=3$ فقط" "\n"
  r"$P(X=2)+P(X=3)=\binom42\left(\frac34\right)^2\left(\frac14\right)^2+\binom43\left(\frac34\right)^3\left(\frac14\right)=\dfrac{54}{256}+\dfrac{108}{256}=\dfrac{162}{256}=\dfrac{81}{128}$",
  truth=sum(binom(4, R(3, 4), k_) for k_ in range(0, 5) if 1 < k_ <= 3), tag='توزيع ذي الحدين: احتمال فترة'),
# [bg7.2-6] BOOK gap (not in papers 1-30): two tails in a given ratio, P(mu - a < X < mu + b) = c and P(X > mu + b) = 2 P(X < mu - a)
# -> the outside 1 - c split 1 : 2, then b with the table; book S2 p. 197 ex. 45-46 (N(79, 144), 0.6463 -> the shaded tail 0.1179,
# b = 8.64); template 2026 #49 (a symmetric interval -> k with the table) in its X form (f2q50, f16q50), the only difference the
# 1 : 2 split instead of 1 : 1: wind speeds N(28, 25) km/h, c = 0.8788 -> the tails 0.1212, the lower 0.0404, the upper 0.0808
# -> P(X < 28 + b) = 0.9192 = P(Z < 1.4), an entry of the table as 2026 #49's 0.758 (read with zclosest, the book's rule) -> b =
# 1.4(5) = 7 km/h; the only table item of the paper, so the table is in its stem (published: equal tails only, f23q48 (1 - c)/2,
# f27q50 the half interval); options = 2x2 grid: the tails split 1 : 2 or equally as in the symmetric case (0.0606 each -> 0.9394
# = P(Z < 1.55): 7.75) x times sigma = 5 or times the variance 25 (35, 38.75)
Q('f36q48', U7[2], 'medium',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(28,\,25)$ على سرعات الرياح (بالكيلومتر لكلّ ساعة) التي تُسجّلها محطّة أرصاد جوية في إحدى المناطق. إذا كان: $P(28-a<X<28+b)=0.8788$ ، و $P(X>28+b)=2P(X<28-a)$ ، حيث $a$ و $b$ عددان موجبان، فإنّ قيمة الثابت $b$ هي:"
  + ztable(*ZS48_36),
  [D('7', 'km/h'), D('7.75', 'km/h'), D('35', 'km/h'), D('38.75', 'km/h')],
  r"المساحة خارج الفترة: $P(X<28-a)+P(X>28+b)=1-0.8788=0.1212$ ، والطرف الأيمن ضعف الأيسر: $3P(X<28-a)=0.1212$" "\n"
  r"$P(X<28-a)=0.0404$ ، و $P(X>28+b)=0.0808$ ، إذن $P(X<28+b)=0.9192=P(Z<1.4)$ ، و $b=1.4\sigma=1.4(5)=7\ \text{km/h}$",
  truth=lambda: sqrt(25)*zclosest(1 - (lambda s_: 2*s_[mq_36])(solve([mq_36 + 2*mq_36 - (1 - R(8788, 10000))], [mq_36], dict=True)[0]),
                                  ZS48_36),
  tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
# [n30-49] E (expected; the 2008 book, u7-l2: the table gives P(Z < z) only, so an interval is written as P(Z < d) - P(Z < c) before
# the table is read), template 2024 #25 (options in the model's grid): published forms: P(a < X < b) = P(c < Z < d) (f30q49), the
# reverse Z -> X (f14q50), a one-sided event in a context P(Z > -1.5) (f25q49); here the interval in a context written in the TABLE'S
# FORM, the time of a train trip N(42, 9) minutes, P(39 < X < 48) = P(Z < 2) - P(Z < -1); options = 2x2 grid: divided by sigma = 3
# or by the variance 9 (2/3, -1/3) x the sign of the lower z kept or lost
Q('f36q49', U7[2], 'easy',
  r"يتبع زمن رحلة قطار بين مدينتين (بالدقائق) التوزيع الطبيعي $N(42,\,9)$. احتمال أن يستغرق القطار في رحلة اختيرت عشوائيًّا بين $39$ دقيقة و $48$ دقيقة يساوي:",
  [T(r'$P(Z<2)-P(Z<-1)$', '(-1, 2)'), T(r'$P(Z<2)-P(Z<1)$', '(1, 2)'), T(r'$P(Z<\frac{2}{3})-P(Z<-\frac{1}{3})$', '(-1/3, 2/3)'),
   T(r'$P(Z<\frac{2}{3})-P(Z<\frac{1}{3})$', '(1/3, 2/3)')],
  r"$\sigma=\sqrt9=3$ ، و $z_1=\dfrac{39-42}{3}=-1$ ، $z_2=\dfrac{48-42}{3}=2$" "\n"
  r"$P(39<X<48)=P(-1<Z<2)=P(Z<2)-P(Z<-1)$",
  truth=lambda: '(%s, %s)' % ((39 - 42)/sqrt(9), (48 - 42)/sqrt(9)), tag='التوزيع الطبيعي: حساب احتمال'),
# [n29-48] E (expected; the book, u7-l2: the normal curve is symmetric about mu), template 2025 #24 / 2026r #24 (symmetry without a
# table, options built from the given numbers); published forms (all with TAILS): P(X < a) = P(X > b) in symbols (f29q48), two tails
# as percentages in words (f19q50), the complement form P(X < a) = 1 - P(X < b) (f23q49); here two equal INTERVALS of the same width,
# P(11 < X < 15) = P(23 < X < 27): they are mirror images about mu, mu = (11 + 27)/2 = (15 + 23)/2 = 19 (sigma given and not
# needed); options = the grid of f29q48: the sum or the difference of the mirrored ends x halved or not (19, 38, 8, 16)
Q('f36q50', U7[2], 'medium',
  r"إذا كان: $X\sim N(\mu,\,16)$ ، وكان: $P(11<X<15)=P(23<X<27)$ ، فإنّ قيمة $\mu$ هي:",
  [O('19', 19), O('38', 38), O('8', 8), O('16', 16)],
  r"الفترتان متساويتان في الطول ($4$ وحدات) والاحتمالان متساويان، والمنحنى متماثل حول $\mu$ ، فالفترتان متماثلتان حول $\mu$" "\n"
  r"$\mu$ منتصف المسافة بين $15$ و $23$ (وبين $11$ و $27$): $\mu=\dfrac{15+23}{2}=19$",
  truth=lambda: (lambda m_: nsimplify(round(nsolve(erf((15 - m_)/(4*sqrt(2))) - erf((11 - m_)/(4*sqrt(2)))
                                                   - erf((27 - m_)/(4*sqrt(2))) + erf((23 - m_)/(4*sqrt(2))), m_, 18.3), 8)))(Symbol('m')),
  tag='التوزيع الطبيعي: إيجاد الوسط الحسابي'),
]
