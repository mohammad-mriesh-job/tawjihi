"""Full-year mock paper 33, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template."""
from s2_helpers import *
from u6_helpers import poly_fig, plane_pts, va, vb
from u7_helpers import zclosest, ztable
from fy_helpers import *
import numpy as np

kq_33 = Symbol('k')
A38_33, B38_33, C38_33 = V(4, 1, -1), V(-2, 3, 1), V(0, 1, -5)      # items 38-39: the shared triangle ABC
J40_33, K40_33 = V(-1, 5, -2), V(3, -3, 6)                          # item 40: the ends of the diameter
P41_33 = (4, -2, -3)                                                # item 41: the point drawn with its construction box
ZS33 = (R(128, 100), R(129, 100), R(164, 100), R(165, 100))         # item 48: the only table item of this half
# item 42: parallelogram EFGH (EF = 9a, EH = 6b), M on FG drawn near its middle (the figure must not show FM : MG = 2 : 1),
# N on HG produced with GN = 3a
PG42_33 = plane_pts((0.0, 0.0), (0.46, 0.0), (0.16, 0.42),
                    {'E': 0, 'F': 9*va, 'G': 9*va + 6*vb, 'H': 6*vb, 'M': 9*va + R(33, 10)*vb, 'N': 12*va + 6*vb})
# item 43: triangle ABC (AB = 6a, AC = 9b), AP : PB = AQ : QC = 2 : 1
TR43_33 = plane_pts((0.0, 0.0), (0.62, 0.0), (0.12, 0.33),
                    {'A': 0, 'B': 6*va, 'C': 9*vb, 'P': 4*va, 'Q': 6*vb})


def proj33(p_):
    """item 41: the book's drawing of three-dimensional axes (x toward the lower left, y to the right, z up)"""
    x_, y_, z_ = p_
    return np.array([-0.7*x_ + y_, -0.5*x_ - 0.25*y_ + z_], dtype=float)


def fig_point33(P_):
    """item 41: the three axes with unit ticks (numbered on both sides, as the book's Example 1) and the point P drawn with
    the dashed box of its construction lines (O to P), so every coordinate is read on its own axis"""
    def draw(fig, ax):
        ax.axis('off'); ax.set_aspect('equal')
        axes_ = ((0, -4.6, 6.4, 'x', (0.5, -0.7), [-4, -3, -2, 1, 2, 3, 4, 5, 6]),
                 (1, -5.6, 5.8, 'y', (0.25, 1.0), [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]),
                 (2, -4.8, 4.6, 'z', (1.0, 0.0), [-4, -3, -2, -1, 1, 2, 3, 4]))
        for u_, lo, hi, lab, nrm, ticks in axes_:
            e_ = np.zeros(3); e_[u_] = 1.0
            p1, p2 = proj33(lo*e_), proj33(hi*e_)
            ax.annotate('', xy=p2, xytext=p1, arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.2, shrinkA=0, shrinkB=0))
            d_ = (p2 - p1)/np.linalg.norm(p2 - p1)
            ax.text(*(p2 + 0.4*d_), f'${lab}$', color='#1f5fbf', fontsize=13, ha='center', va='center')
            n_ = np.array(nrm, dtype=float); n_ = n_/np.linalg.norm(n_)
            tk = np.array([-d_[1], d_[0]])
            for t_ in ticks:
                q_ = proj33(t_*e_)
                ax.plot(*zip(q_ - 0.09*tk, q_ + 0.09*tk), color='#1f5fbf', lw=1.0)
                ax.text(*(q_ + 0.36*n_), f'${t_}$', fontsize=8.5, ha='center', va='center', color='#333')
        x0, y0, z0 = P_
        box = [((x0, 0, 0), (x0, y0, 0)), ((0, y0, 0), (x0, y0, 0)), ((x0, y0, 0), (x0, y0, z0)), ((x0, 0, 0), (x0, 0, z0)),
               ((0, y0, 0), (0, y0, z0)), ((0, 0, z0), (x0, 0, z0)), ((0, 0, z0), (0, y0, z0)), ((x0, 0, z0), (x0, y0, z0)),
               ((0, y0, z0), (x0, y0, z0))]
        for a_, b_ in box:
            pa, pb = proj33(a_), proj33(b_)
            ax.plot([pa[0], pb[0]], [pa[1], pb[1]], color='#d04a1a', lw=1.1, ls='--')
        pp = proj33(P_)
        ax.plot(*pp, 'o', color='#d04a1a', ms=5)
        ax.text(pp[0] - 0.45, pp[1] - 0.1, '$P$', fontsize=14, color='#d04a1a', ha='center', va='center')
        ax.text(-0.3, 0.38, '$O$', fontsize=11, ha='center', va='center')
        ax.set_xlim(-6.4, 6.6); ax.set_ylim(-5.5, 5.3)
    return draw


B33_2 = [
# ---------------- unit 6
# [VP] 2026 #39-40: shared stem A(4, 1, -1), B(-2, 3, 1), C(0, 1, -5), the vertices of a triangle (no unknown in the stem, as
# f3q38); this item asks the point D with AB = 2 CD (the model's D from AB = BD with a factor and a third point: CD = (1/2) AB,
# D = C + (1/2) AB; published item 1: D with AB = BD (f6q38), E with AE = 3 AB (f8q38), D with AB = DC (f17q38), K with EK : KF =
# 1 : 2 (f19q38), a midpoint (f3q38), a unit vector (f1q38, f14q38)); options = 2x2 grid as 2026 #39: CD or DC (D = C - (1/2) AB)
# x the factor 1/2 or 2 (CD = 2 AB)
Q('f33q38', U6[1], 'easy',
  r"إذا كانت $D$ نقطة في الفضاء بحيث $\overrightarrow{AB}=2\,\overrightarrow{CD}$ ، فإنّ إحداثيات النقطة $D$ هي:",
  [pt_opt(-3, 2, -4), pt_opt(3, 0, -6), pt_opt(-12, 5, -1), pt_opt(12, -3, -9)],
  r"$\overrightarrow{AB}=B-A=\langle -6,\,2,\,2\rangle$ ، و $\overrightarrow{CD}=\dfrac12\overrightarrow{AB}=\langle -3,\,1,\,1\rangle$" "\n"
  r"$D=C+\overrightarrow{CD}=(0-3,\ 1+1,\ -5+1)=(-3,\,2,\,-4)$",
  truth=lambda: (lambda d_: T3(d_.subs(solve(list((B38_33 - A38_33) - 2*(d_ - C38_33)), list(d_), dict=True)[0])))(Matrix(symbols('d1:4'))),
  tag='المتجهات: نقطة ومتجه موقع (نص مشترك)',
  lead=shared(r"إذا كانت النقاط: $A(4,\,1,\,-1)$ ، $B(-2,\,3,\,1)$ ، $C(0,\,1,\,-5)$ رؤوس المثلث $ABC$", 38, 39)),
# [VP] 2026 #39-40: shared stem A, B, C as item 38; this item asks the length of the median from A, |AM| with M the midpoint of
# BC (two steps: the midpoint, then the distance from A; published item 2: an unknown from a magnitude (f6q39, f8q39, f19q39),
# collinear points (f1q39, f14q39), the fourth vertex of a parallelogram (f3q39), the kind of the triangle (f17q39)); options =
# 2x2 grid: the midpoint halved or not (B + C) x the distance measured from A or from O (|OM|, the magnitude of the position
# vector, as 2024s #14)
Q('f33q39', U6[1], 'medium',
  r"إذا كانت $M$ نقطة منتصف $\overline{BC}$ ، فإنّ طول القطعة المستقيمة $\overline{AM}$ يساوي:",
  [O(r'3\sqrt{3}', 3*sqrt(3)), O('3', 3), O(r'3\sqrt{6}', 3*sqrt(6)), O('6', 6)],
  r"$M=\left(\dfrac{-2+0}{2},\ \dfrac{3+1}{2},\ \dfrac{1-5}{2}\right)=(-1,\,2,\,-2)$" "\n"
  r"$\overrightarrow{AM}=\langle -1-4,\ 2-1,\ -2+1\rangle=\langle -5,\,1,\,-1\rangle$ ، $|\overrightarrow{AM}|=\sqrt{25+1+1}=\sqrt{27}=3\sqrt3$",
  truth=lambda: ((B38_33 + C38_33)/2 - A38_33).norm(), tag='المتجهات: منتصف قطعة مستقيمة'),
# [bg6.1-1] BOOK gap (not in papers 1-30): a sphere on a given diameter JK, its centre the midpoint of JK and its radius |JK|/2;
# book S2 p. 123 ex. 44 (J(-4, 6, -1), K(-2, 2, 17): the points on that sphere); template 2024 #17 (the midpoint of a segment,
# the model's grid sum or difference) with a length (2023s #15): J(-1, 5, -2), K(3, -3, 6) -> centre (1, 1, 2), |JK| = 12,
# radius 6; options = 2x2 grid: the centre (J + K)/2 or half the vector JK, (K - J)/2 x the radius |JK|/2 or the diameter |JK|
IndexQ('f33q40', U6[1], 'medium',
  r"إذا كانت النقطتان $J(-1,\,5,\,-2)$ و $K(3,\,-3,\,6)$ طرفَي قطرٍ في كرة، فإنّ مركز الكرة وطول نصف قطرها هما:",
  [T(r'المركز $(1,\,1,\,2)$ ، ونصف القطر $6$', (Tuple(1, 1, 2), 6)), T(r'المركز $(1,\,1,\,2)$ ، ونصف القطر $12$', (Tuple(1, 1, 2), 12)),
   T(r'المركز $(2,\,-4,\,4)$ ، ونصف القطر $6$', (Tuple(2, -4, 4), 6)), T(r'المركز $(2,\,-4,\,4)$ ، ونصف القطر $12$', (Tuple(2, -4, 4), 12))],
  r"مركز الكرة منتصف القطر: $\left(\dfrac{-1+3}{2},\ \dfrac{5-3}{2},\ \dfrac{-2+6}{2}\right)=(1,\,1,\,2)$" "\n"
  r"$|\overrightarrow{JK}|=\sqrt{4^2+(-8)^2+8^2}=\sqrt{144}=12$ ، ونصف القطر $\dfrac{12}{2}=6$",
  truth=lambda vals: only(vals, lambda v_: v_ == (T3((J40_33 + K40_33)/2), (K40_33 - J40_33).norm()/2)),
  tag='الكرة: المركز ونصف القطر من طرفي قطر'),
# [bg6.1-4] BOOK gap (not in papers 1-30): the coordinates of a point drawn with its construction lines when some coordinates are
# NEGATIVE (along x, then along -y, then down); book S2 p. 109 Example 1 (B(2, -3, -1)) and its exercises a-d; template 2023 #14
# (the coordinates of a labelled point read from the ministry's drawing): P(4, -2, -3) with the dashed box from O to P, the
# axes numbered on both sides as in the book (published: box vertices in the first octant only, f10q42, f15q38, f27q40);
# options = 2x2 grid: the sign of y (the negative y half read as positive) x the sign of z (below the xy plane read as above)
Q('f33q41', U6[1], 'easy',
  r"إحداثيات النقطة $P$ المُبيَّنة في الشكل الآتي هي:",
  [pt_opt(4, -2, -3), pt_opt(4, 2, -3), pt_opt(4, -2, 3), pt_opt(4, 2, 3)],
  r"نتحرّك من نقطة الأصل $4$ وحدات في الاتجاه الموجب لمحور $x$ ، ثم وحدتين في الاتجاه السالب لمحور $y$ ، ثم $3$ وحدات إلى الأسفل (الاتجاه السالب لمحور $z$)" "\n"
  r"إذن $P(4,\,-2,\,-3)$",
  truth=T3(V(*P41_33)),
  figure=figure('f33q41', fig_point33(P41_33), 3.9, 3.5),
  tag='المتجهات من شكل ثلاثي الأبعاد'),
# [v3b] 2026r #18: parallelogram, a point on a side in a given ratio, a point on a side produced, a vector between them given;
# published: k in SR = k RZ asked each time (f10q39, f12q40; n9q18, u6e4q6) and the vector EF with both ratios given (f26q41);
# here the third question on the same figure, the RATIO on the side is the unknown: EFGH with EF = 9a, EH = 6b, M on FG with
# FM = k MG, N on HG produced with HG = 3 GN, MN = 3a + 2b -> GN = 3a, MG = 2b = (1/3) FG, so FM = 4b = 2 MG and k = 2 (M is drawn
# near the middle of FG so the figure does not give the ratio); options = 2x2 grid: the ratio of the two parts or a part to the
# whole side FG x FM or MG put first (MG : FM = 1/2, MG : FG = 1/3, FM : FG = 2/3)
Q('f33q42', U6[1], 'hard',
  r"في الشكل الآتي $EFGH$ متوازي أضلاع، فيه: $\overrightarrow{EF}=9\vec{\mathbf{a}}$ ، $\overrightarrow{EH}=6\vec{\mathbf{b}}$. إذا كانت النقطة $M$ تقع على $\overline{FG}$ بحيث $FM=k\,MG$ ، وكانت النقطة $N$ تقع على امتداد $\overline{HG}$ بحيث $HG=3\,GN$ ، وكان: $\overrightarrow{MN}=3\vec{\mathbf{a}}+2\vec{\mathbf{b}}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('2', 2), O(r'\frac{1}{2}', R(1, 2)), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{2}{3}', R(2, 3))],
  r"$\overrightarrow{GN}=\dfrac13\overrightarrow{HG}=\dfrac13\overrightarrow{EF}=3\vec{\mathbf{a}}$ ، إذن $\overrightarrow{MG}=\overrightarrow{MN}-\overrightarrow{GN}=2\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{FG}=\overrightarrow{EH}=6\vec{\mathbf{b}}$ ، و $\overrightarrow{FM}=6\vec{\mathbf{b}}-2\vec{\mathbf{b}}=4\vec{\mathbf{b}}=2\,\overrightarrow{MG}$ ، إذن $k=2$",
  truth=lambda: (lambda d_: [s_ for s_ in solve(d_.coeff(vb), kq_33) if simplify(d_.coeff(va).subs(kq_33, s_)) == 0][0])(
      expand(6*vb/(kq_33 + 1) + R(1, 3)*9*va - (3*va + 2*vb))),
  figure=figure('f33q42', poly_fig(PG42_33, [('F', 'G'), ('H', 'G'), ('G', 'N')],
                                   [('E', 'F', r'$9\vec{\mathbf{a}}$', (-0.3, -0.42)), ('E', 'H', r'$6\vec{\mathbf{b}}$', (-0.75, -0.05))],
                                   {'E': (-0.3, -0.24), 'F': (0.08, -0.26), 'G': (-0.12, 0.1), 'H': (-0.22, 0.08), 'M': (0.14, -0.1),
                                    'N': (0.06, 0.08)},
                                   thick=[('M', 'N')]), 3.9, 2.3),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [bg6.2-5] BOOK gap (not in papers 1-30): the area cut off by a segment parallel to a side (PQ = (2/3) BC, so the triangle APQ is
# (2/3)^2 = 4/9 of ABC); book S2 p. 140 ex. 39 (DE = 12a, DF = 8b, ratios 1 : 2, area 72 -> FEMN = 64); template 2024 #14 (a
# triangle with its side vectors, a vector inside it): AB = 6a, AC = 9b, AP : PB = AQ : QC = 2 : 1, area of ABC 45 -> PQ = 6b - 4a
# = (2/3)(9b - 6a) = (2/3) BC, the triangle APQ 20, PBCQ 25 (published: vectors in a trapezium, f18q42, f21q39); options = 2x2
# grid: the ratio squared or not (2/3 of 45 = 30) x the trapezium PBCQ or the small triangle APQ
Q('f33q43', U6[2], 'medium',
  r"في الشكل الآتي $ABC$ مثلث، فيه: $\overrightarrow{AB}=6\vec{\mathbf{a}}$ ، $\overrightarrow{AC}=9\vec{\mathbf{b}}$ ، والنقطة $P$ تقع على $\overline{AB}$ بحيث $AP:PB=2:1$ ، والنقطة $Q$ تقع على $\overline{AC}$ بحيث $AQ:QC=2:1$. إذا كانت مساحة المثلث $ABC$ تساوي $45$ وحدة مربعة، فإنّ مساحة الشكل $PBCQ$ بالوحدات المربعة هي:",
  [O('25', 25), O('20', 20), O('15', 15), O('30', 30)],
  r"$\overrightarrow{PQ}=\overrightarrow{AQ}-\overrightarrow{AP}=6\vec{\mathbf{b}}-4\vec{\mathbf{a}}=\dfrac23(9\vec{\mathbf{b}}-6\vec{\mathbf{a}})=\dfrac23\overrightarrow{BC}$ ، إذن $\overline{PQ}\parallel\overline{BC}$ والمثلثان $APQ$ و $ABC$ متشابهان بنسبة $\dfrac23$" "\n"
  r"مساحة $APQ=\left(\dfrac23\right)^2\times45=20$ ، ومساحة $PBCQ=45-20=25$",
  truth=lambda: (lambda r_: 45 - r_**2*45)(
      (lambda d_: [s_ for s_ in solve(d_.coeff(va), kq_33) if simplify(d_.coeff(vb).subs(kq_33, s_)) == 0][0])(
          expand((R(2, 3)*9*vb - R(2, 3)*6*va) - kq_33*(9*vb - 6*va)))),
  figure=figure('f33q43', poly_fig(TR43_33, [('B', 'C')],
                                   [('A', 'B', r'$6\vec{\mathbf{a}}$', (-0.2, -0.42)), ('A', 'C', r'$9\vec{\mathbf{b}}$', (-0.62, 0.0))],
                                   {'A': (-0.28, -0.22), 'B': (0.08, -0.22), 'C': (-0.1, 0.12), 'P': (-0.05, -0.32), 'Q': (-0.3, 0.06)},
                                   thick=[('P', 'Q')]), 3.6, 2.6),
  tag='المتجهات في الأشكال: نسبة المساحتين'),
# [D10] E (expected; the book: properties of the dot product, a . a = |a|^2 and the distributive law), template 2026 #43 (a dot
# product built from given data); published: |a - b| from a . b (f7q45), |2a - b| (f20q45), a . b from |a - b| (f24q45), (2a - b) .
# (a + 3b) with a . b given (n4q24); here a product whose cross terms CANCEL, so a . b is not needed and the value is negative:
# (2a + 3b) . (2a - 3b) = 4|a|^2 - 9|b|^2 with |a| = 4, |b| = 3 -> 64 - 81 = -17; options = 2x2 grid: the coefficients 2 and 3
# squared or not (2|a|^2 - 3|b|^2 = 5) x a . a taken as |a|^2 or as |a| (4(4) - 9(3) = -11; both: 2(4) - 3(3) = -1)
Q('f33q44', U6[3], 'medium',
  r"إذا كان: $|\vec{\mathbf{a}}|=4$ ، $|\vec{\mathbf{b}}|=3$ ، فإنّ $(2\vec{\mathbf{a}}+3\vec{\mathbf{b}})\cdot(2\vec{\mathbf{a}}-3\vec{\mathbf{b}})$ يساوي:",
  [O('-17', -17), O('5', 5), O('-11', -11), O('-1', -1)],
  r"$(2\vec{\mathbf{a}}+3\vec{\mathbf{b}})\cdot(2\vec{\mathbf{a}}-3\vec{\mathbf{b}})=4\,\vec{\mathbf{a}}\cdot\vec{\mathbf{a}}-6\,\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}+6\,\vec{\mathbf{b}}\cdot\vec{\mathbf{a}}-9\,\vec{\mathbf{b}}\cdot\vec{\mathbf{b}}=4|\vec{\mathbf{a}}|^2-9|\vec{\mathbf{b}}|^2$" "\n"
  r"$4(16)-9(9)=64-81=-17$",
  truth=lambda: (2*V(4, 0, 0) + 3*V(R(9, 5), R(12, 5), 0)).dot(2*V(4, 0, 0) - 3*V(R(9, 5), R(12, 5), 0)), tag='خصائص الضرب القياسي'),
# [D7] 2025 #20: the angle between two vectors from their magnitudes and their dot product; published: both magnitudes given
# each time (cos = 1/2: 60 degrees, f6q45; -1/2: 2pi/3, f9q45, and 120 degrees, f15q45; 1/sqrt2: pi/4, f25q44); here one of the
# two is a UNIT vector, so its magnitude 1 is not written in the stem, and the cosine is -sqrt3/2 (150 degrees, an answer no D7
# item has): |v| = 4, u . v = -2 sqrt3; options = a list of nameable slips (the published grid sign x table gives the set
# 30/60/120/150 of f6q45, f12q45, f16q45): the sign of the cosine dropped (30), the special values swapped (cos 120 = -1/2 taken
# for -sqrt3/2), the angle with the same cosine in the third quadrant (210: the angle between two vectors is at most 180)
Q('f33q45', U6[3], 'medium',
  r"إذا كان $\vec{\mathbf{u}}$ متجه وحدة، وكان: $|\vec{\mathbf{v}}|=4$ ، $\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=-2\sqrt{3}$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ هو:",
  [O(r'150^{\circ}', 150, sym={'circ': 1}), O(r'30^{\circ}', 30, sym={'circ': 1}), O(r'120^{\circ}', 120, sym={'circ': 1}),
   O(r'210^{\circ}', 210, sym={'circ': 1})],
  r"$\vec{\mathbf{u}}$ متجه وحدة، إذن $|\vec{\mathbf{u}}|=1$" "\n"
  r"$\cos\theta=\dfrac{\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}}{|\vec{\mathbf{u}}|\,|\vec{\mathbf{v}}|}=\dfrac{-2\sqrt3}{1\times4}=-\dfrac{\sqrt3}{2} \Rightarrow \theta=150^{\circ}$",
  truth=lambda: acos(-2*sqrt(3)/(1*4))*180/pi, tag='الزاوية بين متجهين'),
# ---------------- unit 7
# [bg7.1-1] BOOK gap (not in papers 1-30): the geometric probability of a two-sided interval, P(a <= X < b) = q^(a - 1) - q^(b - 1),
# where the strict and non-strict ends decide the powers; book S2 p. 173 ex. 4, 7, 8 (P(2 < X <= 5), P(1 <= X < 2), P(3 <= X <= 6))
# and p. 198 ex. 8, 10; template 2023 #21 (a geometric probability from p, in a context until the first success): a researcher
# breaks rocks one after another until the first one holding a fossil, p = 0.2 (review: the inspection story, items checked until
# the first defective one, is u7e8q2's; wells drilled until water came next, beside f32q50's well depths), P(2 <= X < 4) =
# P(X = 2) + P(X = 3) = 0.8 - 0.8^3 = 0.288 (published: one-sided only, P(X <= 3),
# P(X < 4), P(X >= 3), P(X > 3)); options = 2x2 grid of the two ends: X = 2 kept or left out (0.128) x X = 4 left out or taken in
# (0.3904; both: 0.2304)
Q('f33q46', U7[1], 'medium',
  r"يكسر باحث صخورًا من منطقة غنيّة بالأحافير صخرةً تلو الأخرى حتى يجد أوّل صخرة فيها أحفورة. إذا كان احتمال أن تحتوي الصخرة الواحدة على أحفورة $0.2$ ، ودلّ المتغيّر العشوائي $X$ على عدد الصخور التي يكسرها الباحث حتى يجد أوّل أحفورة، فإنّ $P(2\le X<4)$ تساوي:",
  [D('0.288'), D('0.128'), D('0.3904'), D('0.2304')],
  r"$X\sim Geo(0.2)$ ، و $P(2\le X<4)=P(X=2)+P(X=3)$" "\n"
  r"$=(0.8)(0.2)+(0.8)^2(0.2)=0.16+0.128=0.288$",
  truth=geo(R(1, 5), 2) + geo(R(1, 5), 3), tag='التوزيع الهندسي: احتمال فترة'),
# [bg7.1-6] BOOK gap (not in papers 1-30): p as an EXPERIMENTAL probability (the relative frequency of earlier trials), then the
# variance for a new number of trials; book S2 pp. 172-173 Example 7 (140 tails in 200 tosses -> p = 0.7) and its exercise;
# template 2024s #22 (the variance of a binomial variable, the model's list E / Var): a drawing pin tossed 150 times landed point
# up 90 times -> p = 0.6, a probability that can only be estimated from trials (review: basketball free throws are n9q26's and
# f16q47's story); tossed 40 more times -> Var(X) = 40(0.6)(0.4) = 9.6 (published: n and p given, f4q47, f12q47; E = np, f18q47,
# f27q47); options = 2x2 grid: the new n = 40 or the old n = 150 (36) x the variance or the expected value (24; with the old n:
# 90, the old count itself)
Q('f33q47', U7[1], 'easy',
  r"في تجربة، أُلقي دبّوس ضغط $150$ مرّة، فاستقرّ ورأسه المدبَّب إلى الأعلى $90$ مرّة. إذا أُلقي الدبّوس نفسه $40$ مرّة أخرى، ودلّ المتغيّر العشوائي $X$ على عدد المرّات التي يستقرّ فيها ورأسه المدبَّب إلى الأعلى، واعتُمد الاحتمال التجريبي من التجربة الأولى، فإنّ تباين $X$ هو:",
  [D('9.6'), D('36'), D('24'), D('90')],
  r"الاحتمال التجريبي: $p=\dfrac{90}{150}=0.6$ ، إذن $X\sim B(40,\,0.6)$" "\n"
  r"$Var(X)=np(1-p)=40(0.6)(0.4)=9.6$",
  truth=40*R(90, 150)*(1 - R(90, 150)), tag='توزيع ذي الحدين: الاحتمال التجريبي والتباين'),
# [N7] 2026 #50: sigma from a percentage (2 % above 4 kg, the closest table entry below, two decimals); earlier uses: f1q49,
# f17q50 (above a value), f4q50, f13q50 (below a value), f7q50, f19q50 (mu), f22q49 (between the mean and a value), f30q50 (a count
# out of N); here the percentage of BOTH tails together: 10 % of glass panes are rejected because their thickness differs from
# 8 mm by more than 0.3 mm (review: sugar bags of 1000 g with 15 g are f26q48's and n2q30's story) -> 5 % in each tail,
# P(Z < z) = 0.95, the closest entry below, 1.64 (0.9495; 1.65 gives 0.9505) -> sigma = 0.3/1.64 = 0.18 mm; options = 2x2 grid:
# the 10 % halved or not (P(Z < z) = 0.90, z = 1.28: 0.23) x sigma = d/z or d z (0.49; both: 0.38)
Q('f33q48', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(8,\,\sigma^2)$ على سُمك الألواح الزجاجية (بالملّيمتر) التي تُنتجها آلة في أحد المصانع، ويُرفَض اللوح إذا زاد سُمكه على $8\ \text{mm}$ بأكثر من $0.3\ \text{mm}$ ، أو نقص عنها بأكثر من $0.3\ \text{mm}$. إذا كانت نسبة الألواح المرفوضة $10\%$ ، فإنّ قيمة الانحراف المعياري لسُمك الألواح (مُقرَّبًا إلى أقرب منزلتين عشريتين) هي:" + ztable(*ZS33),
  [D('0.18', 'mm'), D('0.23', 'mm'), D('0.49', 'mm'), D('0.38', 'mm')],
  r"الألواح المرفوضة في الطرفين معًا، وبالتماثل: $P(X>8.3)=P(X<7.7)=\dfrac{10\%}{2}=0.05$ ، إذن $P(X<8.3)=0.95$" "\n"
  r"أقرب قيمة أقلّ من $0.95$ في الجدول $P(Z<1.64)=0.9495$ ، إذن $z=1.64$ ، و $\dfrac{8.3-8}{\sigma}=1.64 \Rightarrow \sigma=\dfrac{0.3}{1.64}\approx0.18\ \text{mm}$",
  truth=lambda: R(str(round(float(R(3, 10)/zclosest(1 - R(10, 100)/2, ZS33)), 2))),
  tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
# [n28-49] (first form f28q49: two marks, the larger z is better) comparing two results from two normal distributions by their
# z-scores; here the two results go in OPPOSITE directions in one item, a 200 m time (lower is better) and a high jump (higher is
# better) of one heptathlete: 24.1 s in N(25, 0.36) (z = -1.5, 1.5 sigma better than the mean) and 176 cm in N(170, 25) (z = 1.2)
# -> the run (review: the long jump N(6.5, sigma^2) is f14q49's; published: two marks, f28q49; two times, f11q49; four marks,
# f17q48; javelin and discus both below the means, f23q50); template 2023s #25 / 2024 #24 (a z-score with the variance in the
# stem); options = 2x2 grid: the direction of the time read right or the larger signed z taken (the jump) x z with sigma or with
# the variance (run -2.5, jump 0.24)
IndexQ('f33q49', U7[2], 'medium',
  r"في مسابقة السباعي لألعاب القوى، قطعت لاعبة سباق $200\ \text{m}$ في $24.1$ ثانية، وقفزت في الوثب العالي ارتفاع $176\ \text{cm}$. إذا كانت أزمنة المتسابقات في سباق $200\ \text{m}$ تتبع التوزيع الطبيعي $N(25,\,0.36)$ ، وارتفاعاتهنّ في الوثب العالي تتبع التوزيع الطبيعي $N(170,\,25)$ ، فإنّ المسابقة التي كان أداء اللاعبة فيها أفضل مقارنةً بالمتسابقات، والقيمة المعيارية لنتيجتها فيها، هما:",
  [T(r'سباق $200\ \text{m}$ ، $z=-1.5$', ('run', -R(3, 2))), T(r'الوثب العالي ، $z=1.2$', ('jump', R(6, 5))),
   T(r'سباق $200\ \text{m}$ ، $z=-2.5$', ('run', -R(5, 2))), T(r'الوثب العالي ، $z=0.24$', ('jump', R(6, 25)))],
  r"السباق: $\sigma=\sqrt{0.36}=0.6$ ، $z=\dfrac{24.1-25}{0.6}=-1.5$ (الزمن الأقلّ أفضل: أسرع من الوسط بـ $1.5$ انحراف معياري)" "\n"
  r"الوثب العالي: $\sigma=\sqrt{25}=5$ ، $z=\dfrac{176-170}{5}=1.2$ (أعلى من الوسط بـ $1.2$ انحراف معياري) ، و $1.5>1.2$ ، إذن أداؤها في السباق أفضل",
  truth=lambda vals: (lambda zr_, zj_: only(vals, lambda v_: v_ == (('run', zr_) if -zr_ > zj_ else ('jump', zj_))))(
      (R(241, 10) - 25)/sqrt(R(36, 100)), (176 - 170)/sqrt(25)),
  tag='التوزيع الطبيعي: المقارنة بالقيم المعيارية'),
# [N3] 2025 #24 / 2025s #24 / 2026r #24: symmetry of the normal curve without a table; published asks: a tail from the other tail
# (f4q49, f19q48), the interval from a tail (f3q48, f15q49), P(X < mu + c) from the lower tail (f5q49), P(X > mu - c) (f20q48), the
# tail from the middle interval (f23q48), the half interval from the other tail (f27q50); here the reverse of f27q50, the upper TAIL
# from the half interval below the mean: the honey in jars filled by an apiary N(500, sigma^2) g (review: bread loaves are
# u7e7q12's story), P(490 < X < 500) = 0.38 -> P(X > 510) = P(X < 490) =
# 0.5 - 0.38 = 0.12; options = the list of f27q50's kind: 0.5 - b, 1 - b (the half below the mean not taken out: 0.62), 1 - 2b
# (both tails: 0.24), b (the half interval itself, taken by symmetry as the tail)
Q('f33q50', U7[2], 'easy',
  r"تتبع كُتل العسل (بالغرام) في العبوات التي يُعبّئها أحد المناحل التوزيع الطبيعي $N(500,\,\sigma^2)$. إذا كان: $P(490<X<500)=0.38$ ، فإنّ $P(X>510)$ تساوي:",
  [D('0.12'), D('0.62'), D('0.24'), D('0.38')],
  r"المنحنى متماثل حول $\mu=500$ ، و $510$ و $490$ على بعدين متساويين منه، إذن $P(X>510)=P(X<490)$" "\n"
  r"$P(X<490)=P(X<500)-P(490<X<500)=0.5-0.38=0.12$",
  truth=lambda: R(1, 2) - R(38, 100), tag='التوزيع الطبيعي: التماثل'),
]
