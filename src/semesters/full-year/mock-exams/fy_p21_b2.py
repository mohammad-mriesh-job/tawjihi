"""Full-year mock paper 21, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from u6_helpers import poly_fig, ijk_opt, vopt, va, vb
from u7_helpers import ztable, zclosest
import numpy as np

kq_21 = Symbol('k')
s21 = Symbol('s')
VL43_21, AL43_21 = (1, -6, 0), (-4, 2, 0)                       # f21q43: v and the position vector of A, both without k
TZ39_21 = {'A': (1.2, 1.8), 'B': (2.6, 1.8), 'C': (4.2, 0.0), 'D': (0.0, 0.0), 'M': (3.4, 0.9)}   # DC = 3 AB, M the midpoint of BC
PG40_21 = {'R': (0.0, 0.0), 'S': (3.0, 0.0), 'T': (4.0, 2.0), 'U': (1.0, 2.0), 'Y': (2.0, 1.0), 'Z': (13/3, 8/3)}  # TZ = ST/3
MU48_21, SG48_21 = {'A': 180, 'B': 150}, {'A': 20, 'B': 10}      # item 48: the two curves drawn (A right and wide, B left and tall)
ZS50_21 = (R(111, 100), R(125, 100), R(15, 10), R(175, 100))      # the table inside item 50 (the only table item)


def nl21(nm, p_, d_):
    """f21q43: a line option written with its own vector name, as the model names the four lines r, m, n, p."""
    return O(r'\vec{\mathbf{' + nm + r'}}=' + vt(*p_) + '+t' + vt(*d_), Tuple(Tuple(*p_), Tuple(*d_)), 'line')


def fig_curves21(fig, ax):
    """item 48: two normal curves on one axis, no numbers (A: the wider, lower one on the right; B: taller, on the left)"""
    xs = np.linspace(100, 250, 500)
    for nm, col, lx, ly in (('A', '#1f5fbf', 1.25, 0.95), ('B', '#d04a1a', -1.9, 0.75)):
        m_, s_ = MU48_21[nm], SG48_21[nm]
        ys = np.exp(-(xs - m_)**2/(2*s_**2))/(s_*np.sqrt(2*np.pi))
        ax.plot(xs, ys, color=col, lw=1.8)
        top = 1/(s_*np.sqrt(2*np.pi))
        ax.plot([m_, m_], [0, top], color=col, lw=0.9, ls='--')
        ax.text(m_ + lx*s_, ly*top, f'${nm}$', fontsize=13, color=col)
    ax.axhline(0, color='black', lw=0.8)
    ax.set_xticks([]); ax.set_yticks([])
    for side in ('top', 'right', 'left', 'bottom'):
        ax.spines[side].set_visible(False)
    ax.text(246, -0.0035, '$x$', fontsize=12)
    ax.set_xlim(100, 250); ax.set_ylim(-0.001, 0.044)


B21_2 = [
# ---------------- unit 6
# [v10] 2025 #14: the unit vector in the direction of GH from two points; published: P, Q with |PQ| = 13 (f2q41), S, T with
# |ST| = 11 (f11q40), both from two points with coordinates in brackets and asked in the order the points are named; here the
# ends given as position vectors with i, j, k (OB with a missing j component), the direction asked from the SECOND to the
# first (BA), |BA| = 7, the options with i, j, k; options = the model's grid: normalised or not x BA or AB
Q('f21q38', U6[1], 'easy',
  r"إذا كان: $\overrightarrow{OA}=\hat{i}-2\hat{j}+4\hat{k}$ ، $\overrightarrow{OB}=-5\hat{i}+7\hat{k}$ ، فإنّ متجه الوحدة في اتجاه $\overrightarrow{BA}$ هو:",
  [ijk_opt(R(6, 7), R(-2, 7), R(-3, 7)), ijk_opt(R(-6, 7), R(2, 7), R(3, 7)), ijk_opt(6, -2, -3), ijk_opt(-6, 2, 3)],
  r"$B(-5,\,0,\,7)$ ، و $\overrightarrow{BA}=\overrightarrow{OA}-\overrightarrow{OB}=\langle 1+5,\ -2-0,\ 4-7\rangle=\langle 6,\,-2,\,-3\rangle$" "\n"
  r"$|\overrightarrow{BA}|=\sqrt{36+4+9}=7$ ، ومتجه الوحدة $\dfrac{1}{7}\langle 6,\,-2,\,-3\rangle=\dfrac67\hat{i}-\dfrac27\hat{j}-\dfrac37\hat{k}$",
  truth=(lambda w_: T3(w_/w_.norm()))(V(1, -2, 4) - V(-5, 0, 7)), tag='متجه الوحدة'),
# [n21-39] NEW (not in papers 1-10; another form in f18q42): vectors in a TRAPEZIUM, the parallel sides in a given ratio (DC = 3 AB, so the vector
# DC = 3a: parallel vectors in the same direction are multiples of each other) and the vector to the midpoint of a leg;
# source: the 2008 book (vectors in geometric figures, parallel vectors) and its exercises on trapezia; template 2024 #14
# (triangle OAB with OA = a, OB = b, D the midpoint of AB -> OD = (1/2)(a + b)): here AM is the median of triangle ABC,
# AM = (1/2)(AB + AC) with AC = AD + DC = b + 3a -> 2a + (1/2)b; options = the model's grid: halved or not x DC = 3a
# (right) or DC read as a (the ratio ignored, as if ABCD were a parallelogram)
Q('f21q39', U6[1], 'medium',
  r"في الشكل الآتي $ABCD$ شبه منحرف، فيه: $\overline{AB}\parallel\overline{DC}$ ، و $DC=3AB$. إذا كان: $\overrightarrow{AB}=\vec{\mathbf{a}}$ ، $\overrightarrow{AD}=\vec{\mathbf{b}}$ ، وكانت $M$ نقطة منتصف $\overline{BC}$ ، فإنّ $\overrightarrow{AM}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو:",
  [vopt(2*va + vb/2), vopt(va + vb/2), vopt(4*va + vb), vopt(2*va + vb)],
  r"$\overrightarrow{DC}$ يوازي $\overrightarrow{AB}$ وفي اتجاهه وطوله ثلاثة أمثال طوله، فإنّ $\overrightarrow{DC}=3\vec{\mathbf{a}}$ ، و $\overrightarrow{AC}=\overrightarrow{AD}+\overrightarrow{DC}=\vec{\mathbf{b}}+3\vec{\mathbf{a}}$" "\n"
  r"$M$ منتصف $\overline{BC}$: $\overrightarrow{AM}=\dfrac12\left(\overrightarrow{AB}+\overrightarrow{AC}\right)=\dfrac12\left(\vec{\mathbf{a}}+3\vec{\mathbf{a}}+\vec{\mathbf{b}}\right)=2\vec{\mathbf{a}}+\dfrac12\vec{\mathbf{b}}$",
  truth=(lambda B_, C_: (B_ + C_)/2)(va, vb + 3*va),
  figure=figure('f21q39', poly_fig(TZ39_21, [('B', 'C'), ('D', 'C')],
                                   [('A', 'B', r'$\vec{\mathbf{a}}$', (-0.08, 0.14)), ('A', 'D', r'$\vec{\mathbf{b}}$', (-0.42, 0.0))],
                                   {'A': (-0.24, 0.08), 'B': (0.04, 0.1), 'C': (0.08, -0.26), 'D': (-0.26, -0.26), 'M': (0.12, 0.0)},
                                   dashed=[('A', 'M')]), 3.6, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v3a] 2026 #44: parallelogram UXWV, Y the midpoint of the diagonal UW, Z on XW produced with XW:WZ = k:1, k from the given
# YZ; published uses: Y the midpoint of a named diagonal with Z on ML beyond L (f5q39) or FE beyond E (f13q40), and YZ asked
# from the ratio (f3q41, f15q40); here Y is the point of INTERSECTION OF THE DIAGONALS (the student uses that the diagonals
# bisect each other: Y is the midpoint of RT), parallelogram RSTU with RS = 4a, RU = 6b, Z on ST produced beyond T (the
# model's arrangement), YZ = 2a + 5b -> TZ = 2b, ST:TZ = 6:2 = 3:1; options = the model's list: k, the coefficient of TZ
# (stopped early: 2), the coefficient of ST (6), the ratio read the other way (1/3)
Q('f21q40', U6[1], 'medium',
  r"في الشكل الآتي $RSTU$ متوازي أضلاع، فيه: $\overrightarrow{RS}=4\vec{\mathbf{a}}$ ، $\overrightarrow{RU}=6\vec{\mathbf{b}}$ ، والنقطة $Y$ نقطة تقاطع قطريه. إذا كانت النقطة $Z$ تقع على امتداد $\overline{ST}$ بحيث $ST:TZ=k:1$ ، وكان: $\overrightarrow{YZ}=2\vec{\mathbf{a}}+5\vec{\mathbf{b}}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('3', 3), O('2', 2), O('6', 6), O(r'\frac{1}{3}', R(1, 3))],
  r"قطرا متوازي الأضلاع ينصّف كلٌّ منهما الآخر، فإنّ $Y$ منتصف $\overline{RT}$: $\overrightarrow{YT}=\dfrac12\overrightarrow{RT}=\dfrac12(4\vec{\mathbf{a}}+6\vec{\mathbf{b}})=2\vec{\mathbf{a}}+3\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{TZ}=\overrightarrow{YZ}-\overrightarrow{YT}=2\vec{\mathbf{b}}$ ، و $\overrightarrow{ST}=\overrightarrow{RU}=6\vec{\mathbf{b}}$ ، إذن $ST:TZ=6:2=3:1$ و $k=3$",
  truth=lambda: (lambda Y_, T_: solve(list(T_ + (T_ - Matrix([4, 0]))/kq_21 - Y_ - Matrix([2, 5])), kq_21, dict=True)[0][kq_21])(
      (Matrix([4, 0]) + Matrix([0, 6]))/2, Matrix([4, 6])),
  figure=figure('f21q40', poly_fig(PG40_21, [('S', 'T'), ('T', 'U'), ('T', 'Z'), ('R', 'T'), ('S', 'U')],
                                   [('R', 'S', r'$4\vec{\mathbf{a}}$', (-0.2, -0.36)), ('R', 'U', r'$6\vec{\mathbf{b}}$', (-0.62, 0.0))],
                                   {'R': (-0.22, -0.24), 'S': (0.06, -0.26), 'T': (0.14, -0.12), 'U': (-0.22, 0.08),
                                    'Y': (-0.2, -0.36), 'Z': (0.1, 0.02)},
                                   dashed=[('Y', 'Z')]), 3.6, 2.6),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v15] E (expected: showing that three points are collinear, essays 2023-2025), template 2026 #42 (AB and AC given, the
# unknown in AB); published: the unknown in the third point C, its second (f8q42) or first coordinate (f18q42), both with a
# positive ratio (3 and 4); here the unknown is the THIRD coordinate of the MIDDLE-named point Q and the ratio is negative
# (R lies on the other side of P: PR = -2 PQ); options = the 2x2 grid of the two slips: the ratio's sign kept (-2) or lost
# (2) x the constant moved with its sign changed or not: -6, 2, -2, 6
Q('f21q41', U6[1], 'medium',
  r"إذا كانت النقاط: $P(1,\,4,\,-2)$ ، $Q(-1,\,7,\,k)$ ، $R(5,\,-2,\,6)$ تقع على استقامة واحدة، فإنّ قيمة الثابت $k$ هي:",
  [O('-6', -6), O('2', 2), O('-2', -2), O('6', 6)],
  r"$\overrightarrow{PQ}=\langle -2,\,3,\,k+2\rangle$ ، $\overrightarrow{PR}=\langle 4,\,-6,\,8\rangle$ ، ومن المركبتين الأولى والثانية: $\overrightarrow{PR}=-2\,\overrightarrow{PQ}$" "\n"
  r"$8=-2(k+2) \Rightarrow k+2=-4 \Rightarrow k=-6$",
  truth=lambda: (lambda pq_, pr_: solve(list(pq_.cross(pr_)), kq_21, dict=True)[0][kq_21])(V(-1, 7, kq_21) - V(1, 4, -2), V(5, -2, 6) - V(1, 4, -2)),
  tag='النقاط على استقامة واحدة'),
# [L5] 2023s #18: F the foot of the perpendicular from P to the line -> PF in terms of t (the first step of finding F);
# published: directions with no zero component and P below the xy-plane, every component of PF depending on t (f6q43,
# f17q43); here the direction has a ZERO middle component, so the middle component of PF does not depend on t, and P lies
# above the xy-plane; options = the model's: F - P, F + P, the constant part reversed (P - r0 + t d), P + t d (P used as the
# line's point)
Q('f21q42', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 3,\,-1,\,2\rangle+t\langle 2,\,0,\,-1\rangle$ معادلة متجهة للمستقيم $l$ ، و $P(1,\,4,\,3)$ نقطة غير واقعة عليه، وكانت النقطة $F$ مسقط العمود من النقطة $P$ على المستقيم $l$ ، فإنّ $\overrightarrow{PF}$ هو:",
  [O(r'\langle 2+2t,\,-5,\,-1-t\rangle', Tuple(2 + 2*t, -5, -1 - t), 'vec'), O(r'\langle 4+2t,\,3,\,5-t\rangle', Tuple(4 + 2*t, 3, 5 - t), 'vec'),
   O(r'\langle -2+2t,\,5,\,1-t\rangle', Tuple(-2 + 2*t, 5, 1 - t), 'vec'), O(r'\langle 1+2t,\,4,\,3-t\rangle', Tuple(1 + 2*t, 4, 3 - t), 'vec')],
  r"النقطة $F$ على المستقيم، فإحداثياتها $F(3+2t,\ -1,\ 2-t)$ (المركبة الثانية لمتجه الاتجاه صفر)" "\n"
  r"$\overrightarrow{PF}=F-P=\langle 3+2t-1,\ -1-4,\ 2-t-3\rangle=\langle 2+2t,\,-5,\,-1-t\rangle$",
  truth=T3(V(3, -1, 2) + t*V(2, 0, -1) - V(1, 4, 3)), tag='مسقط العمود من نقطة على مستقيم'),
# [L1] 2026 #38: line parallel to v through a position vector with a missing component, each option naming its own line (r, m, n, p) as the
# model; published and used: ONE missing component in the position vector (i, j or k), sometimes a zero component of v in ANOTHER place, or two
# missing (3k); here the same component, k, is missing from BOTH, v = i - 6j and A = -4i + 2j (the line lies in the xy-plane); options = point
# and direction swapped x the missing k put in the first slot (<0, -4, 2>, <0, 1, -6>)
Q('f21q43', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المتجه: $\vec{\mathbf{v}}=\hat{i}-6\hat{j}$ ، ويمرّ بالنقطة $A$ التي متجه موقعها: $-4\hat{i}+2\hat{j}$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [nl21('m', AL43_21, VL43_21), nl21('r', VL43_21, AL43_21), nl21('p', (0, -4, 2), (0, 1, -6)), nl21('n', (0, 1, -6), (0, -4, 2))],
  r"متجه موقع النقطة: $-4\hat{i}+2\hat{j}=\langle -4,\,2,\,0\rangle$ ، ومتجه الاتجاه: $\hat{i}-6\hat{j}=\langle 1,\,-6,\,0\rangle$ (المركبة $\hat{k}$ صفر في كليهما)" "\n"
  r"$\vec{\mathbf{m}}=\langle -4,\,2,\,0\rangle+t\langle 1,\,-6,\,0\rangle$",
  truth=Tuple(Tuple(*AL43_21), Tuple(*VL43_21)), tag='معادلة المستقيم في الفضاء'),
# [D12] E (expected; the book: the angle between two lines), template 2025 #20 (the angle from the dot product); published:
# f12q45, degrees, cos = -1/2 (the vectors make 120, the lines 60); here the measure in RADIANS and another special angle:
# directions <1, 2, 1> and <-1, -1, 0>, dot product -3, lengths sqrt 6 and sqrt 2, cos = -sqrt3/2 (the vectors make 5pi/6),
# the acute angle between the lines pi/6; the lines meet at (2, 1, 3); options = 2x2 grid: the acute angle or its supplement
# (the absolute value forgotten) x cos = sqrt3/2 read correctly or as a sine (pi/3, 2pi/3)
Q('f21q44', U6[3], 'medium',
  r"إذا كان: $l_1:\ \vec{\mathbf{r}}=\langle 1,\,-1,\,2\rangle+t\langle 1,\,2,\,1\rangle$ ، $l_2:\ \vec{\mathbf{r}}=\langle 4,\,3,\,3\rangle+s\langle -1,\,-1,\,0\rangle$ مستقيمين متقاطعين، فإنّ قياس الزاوية الحادّة بين المستقيمين $l_1$ و $l_2$ بالراديان هو:",
  [O(r'\frac{\pi}{6}', pi/6), O(r'\frac{5\pi}{6}', 5*pi/6), O(r'\frac{\pi}{3}', pi/3), O(r'\frac{2\pi}{3}', 2*pi/3)],
  r"متجها الاتجاه: $\langle 1,\,2,\,1\rangle$ و $\langle -1,\,-1,\,0\rangle$ ، ضربهما القياسي $-1-2+0=-3$ ، ومقداراهما $\sqrt6$ و $\sqrt2$" "\n"
  r"$\cos\theta=\dfrac{|-3|}{\sqrt6\times\sqrt2}=\dfrac{3}{2\sqrt3}=\dfrac{\sqrt3}{2} \Rightarrow \theta=\dfrac{\pi}{6}$",
  truth=lambda: (lambda d1_, d2_: acos(Abs(d1_.dot(d2_))/(d1_.norm()*d2_.norm())))(V(1, 2, 1), V(-1, -1, 0)), tag='الزاوية بين مستقيمين'),
# [n21-45] NEW (not in papers 1-10; another form in f17q45): the dot product of two side vectors of a regular figure from the definition
# u . v = |u||v| cos(theta), no coordinates; source: the 2008 book (the definition of the dot product and the angle between
# two vectors drawn from one point); template 2025 #20 / 2024s #20 (the dot product, the magnitudes and the angle linked by
# the definition): ABC equilateral with side 6, AB . BC: the vectors follow each other head to tail, so the angle between
# them is 120 (not the interior 60) -> 36 cos 120 = -18; options = 2x2 grid: the angle 120 or the interior 60 x cos taken
# right (1/2) or as the sine (sqrt3/2)
Q('f21q45', U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا متطابق الأضلاع طول ضلعه $6$ وحدات، فإنّ $\overrightarrow{AB}\cdot\overrightarrow{BC}$ يساوي:",
  [O('-18', -18), O('18', 18), O(r'-18\sqrt{3}', -18*sqrt(3)), O(r'18\sqrt{3}', 18*sqrt(3))],
  r"الزاوية بين متجهين تُقاس عندما يبدآن من النقطة نفسها؛ $\overrightarrow{AB}$ و $\overrightarrow{BC}$ متتاليان، فالزاوية بينهما $180^{\circ}-60^{\circ}=120^{\circ}$" "\n"
  r"$\overrightarrow{AB}\cdot\overrightarrow{BC}=6\times6\times\cos120^{\circ}=36\times\left(-\dfrac12\right)=-18$",
  truth=(lambda A_, B_, C_: (B_ - A_).dot(C_ - B_))(V(0, 0, 0), V(6, 0, 0), V(3, 3*sqrt(3), 0)),
  tag='الضرب القياسي بمعلومية المقدارين والزاوية'),
# ---------------- unit 7
# [G3] 2023s #23: E(X) of a geometric variable; asked backwards, E(X) given -> p -> a probability (second use; published:
# n2q26, E(X) = 5/2 -> P(X = 3); f8q46 and f14q46 go from p to E(X) in a context); here E(X) = 3 -> p = 1/3 and the fourth
# trial, P(X = 4) = (2/3)^3 (1/3) = 8/81, the stem in the words of 2026 #46 (X ~ Geo(p) and a given fact -> another
# quantity); options = 2x2 grid: p right or p and 1 - p swapped (p = 1 - 1/E) x the power k - 1 (right) or k
Q('f21q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان التوقّع للمتغيّر العشوائي $X$ هو: $E(X)=3$ ، فإنّ $P(X=4)$ يساوي:",
  [O(r'\frac{8}{81}', R(8, 81)), O(r'\frac{2}{81}', R(2, 81)), O(r'\frac{16}{243}', R(16, 243)), O(r'\frac{2}{243}', R(2, 243))],
  r"$E(X)=\dfrac1p=3 \Rightarrow p=\dfrac13$ ، و $1-p=\dfrac23$" "\n"
  r"$P(X=4)=(1-p)^{3}\,p=\left(\dfrac23\right)^3\times\dfrac13=\dfrac{8}{27}\times\dfrac13=\dfrac{8}{81}$",
  truth=geo(1/R(3), 4), tag='التوزيع الهندسي: التوقع والاحتمال'),
# [B3] 2023 #22: at least n - 1 successes in n trials, the options written as expressions; published: "n - 1 successes at
# least" asked directly with n(1 - p) = 1 so the binomial coefficient cancels (f9q48: 4/5 and 5 days, f14q47: 7/8 and 8
# orders); here the same event asked through the FAILURES ("misses at most one"), and n(1 - p) = 4/3, so the coefficient 4
# stays: a footballer scores a penalty with probability 2/3, 4 penalties, P(X >= 3); options = the right sum, X = 4 only
# (no miss), the coefficient 4 forgotten (one order of the miss), X = 3 only (exactly one miss)
Q('f21q47', U7[1], 'medium',
  r"احتمال أن يُسجّل لاعب كرة قدم هدفًا من ركلة الجزاء هو $\dfrac{2}{3}$. إذا سدّد اللاعب $4$ ركلات جزاء مستقلّة، فإنّ احتمال أن يُخفق في ركلة واحدة منها على الأكثر هو:",
  [O(r'4\left(\frac{2}{3}\right)^{3}\cdot\frac{1}{3}+\left(\frac{2}{3}\right)^{4}', 4*R(2, 3)**3*R(1, 3) + R(2, 3)**4),
   O(r'\left(\frac{2}{3}\right)^{4}', R(2, 3)**4),
   O(r'\left(\frac{2}{3}\right)^{3}\cdot\frac{1}{3}+\left(\frac{2}{3}\right)^{4}', R(2, 3)**3*R(1, 3) + R(2, 3)**4),
   O(r'4\left(\frac{2}{3}\right)^{3}\cdot\frac{1}{3}', 4*R(2, 3)**3*R(1, 3))],
  r"$X$ عدد الأهداف: $X\sim B\left(4,\,\frac23\right)$ ، و «يُخفق مرّة واحدة على الأكثر» تعني $X\ge3$" "\n"
  r"$P(X\ge3)=\binom43\left(\frac23\right)^3\frac13+\binom44\left(\frac23\right)^4=4\left(\frac23\right)^3\cdot\frac13+\left(\frac23\right)^4$",
  truth=binom(4, R(2, 3), 3) + binom(4, R(2, 3), 4), tag='توزيع ذي الحدين: احتمال «على الأقل»'),
# [n21-48] NEW (not in papers 1-10; another form in f13q49, f19q48): two normal curves drawn on one axis -> compare the means and the standard deviations
# (the mean is where the curve peaks, the standard deviation is its spread: the wider curve is the lower one); source: the
# 2008 book (the properties of the normal curve and the effect of mu and sigma on it); template 2024s #24 / 2026r #23 (an
# item read from a drawn normal curve) with the ministry's "which of the following is right" stem; the taller curve is on
# the LEFT, so the two likely confusions (the taller curve has the larger mean, the taller curve has the larger sigma) are
# both wrong; options = 2x2 grid: mu read from the position (right) or from the height x sigma read from the spread
# (right) or from the height
IndexQ('f21q48', U7[2], 'easy',
  r"يُبيّن الشكل الآتي منحنيي التوزيع الطبيعي لكتل ثمار نوعين من التفاح $A$ و $B$ (بالغرام) في إحدى المزارع، حيث: $X_A\sim N(\mu_A,\,\sigma_A^2)$ ، $X_B\sim N(\mu_B,\,\sigma_B^2)$. أيُّ الآتية صحيحة؟",
  [T(r'$\mu_A>\mu_B$ ، $\sigma_A>\sigma_B$', (1, 1)), T(r'$\mu_A>\mu_B$ ، $\sigma_A<\sigma_B$', (1, -1)),
   T(r'$\mu_A<\mu_B$ ، $\sigma_A>\sigma_B$', (-1, 1)), T(r'$\mu_A<\mu_B$ ، $\sigma_A<\sigma_B$', (-1, -1))],
  r"الوسط هو موقع قمّة المنحنى على المحور الأفقي: قمّة $A$ على يمين قمّة $B$ ، إذن $\mu_A>\mu_B$" "\n"
  r"الانحراف المعياري يحدّد انتشار المنحنى: المنحنى $A$ أعرض (وأقلّ ارتفاعًا لأن المساحة تحت كلّ منحنى $1$)، إذن $\sigma_A>\sigma_B$",
  truth=lambda vals: only(vals, lambda v_: v_ == (sign(MU48_21['A'] - MU48_21['B']), sign(SG48_21['A'] - SG48_21['B']))),
  figure=figure('f21q48', fig_curves21, 4.2, 2.4), tag='التوزيع الطبيعي: مقارنة منحنيين'),
# [N4] 2024s #24 / 2026r #23: a shaded area under the standard normal curve, the needed P(Z < z) values given in the stem
# (figure); published: between a negative and a positive value (f2q48), the two tails (f8q48, f11q48), between two
# NEGATIVE values (f13q48); here between two POSITIVE values, 0.38 and 1.56; options = the grid of f13q48 turned round: the
# lower bound used as it is or taken through the symmetry rule as if it were negative (the area from -0.38 to 1.56) x the
# shaded area or its complement
Q('f21q49', U7[2], 'easy',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P(Z<0.38)=0.6480$ ، و $P(Z<1.56)=0.9406$ ، فإنّ مساحة المنطقة المُظلَّلة أسفل منحنى التوزيع الطبيعي المعياري المُبيَّنة في الشكل الآتي هي:",
  [D('0.2926'), D('0.7074'), D('0.5886'), D('0.4114')],
  r"$P(0.38<Z<1.56)=P(Z<1.56)-P(Z<0.38)=0.9406-0.6480=0.2926$",
  truth=Ph(R(156, 100)) - Ph(R(38, 100)),
  figure=figure('f21q49', bell([(0.38, 1.56)], [0.38, 1.56]), 4.0, 2.4), tag='التوزيع الطبيعي: مساحة من الشكل'),
# [N6] 2026 #49: P(-k/16 < Z < k/16) = 0.516 -> k; published: the model's Z form with k DIVIDED by c (c = 12, 5, 8, 20, 10,
# 6, 15, 7, 4, 30) and the X form (f2q50, f16q50); here k MULTIPLIED by 3 inside the interval, P(-3k < Z < 3k) = 0.8664
# -> P(Z < 3k) = 0.9332 -> 3k = 1.5 -> k = 0.5 (the last step divides instead of multiplying); the only table item of the
# part, so the table is in the stem; options = 2x2 grid: z right (1.5) or the probability looked up directly (closest
# entry 0.8665: z = 1.11) x divided by 3 (right) or multiplied by 3
Q('f21q50', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P(-3k<Z<3k)=0.8664$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:" + ztable(*ZS50_21),
  [D('0.5'), D('4.5'), D('0.37'), D('3.33')],
  r"$2P(Z<3k)-1=0.8664 \Rightarrow P(Z<3k)=0.9332$ ، ومن الجدول $3k=1.5$ ، إذن $k=0.5$",
  truth=lambda: zclosest((1 + R(8664, 10000))/2, ZS50_21)/3, tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
]
