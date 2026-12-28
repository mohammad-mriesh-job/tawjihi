"""Full-year mock paper 42, items 38-50 (units 6-7); imported by mock_fy.py. Papers 41 and 42 ask only ideas that no item of the site asked
before them. The comment above each item starts with its [code]: GAP book = the 2008 student book (S2, with the page), GAP ministry = a past
ministry paper (2017-2026, essays included), NEW FORM = a new combination of known steps, with no single source."""
from s2_helpers import *
from u6_helpers import plane_pts, poly_fig
from u7_helpers import zclosest
from fy_helpers import *

m42_, d42_ = symbols('m_ d_')
PG38_42 = plane_pts((0.0, 0.0), (4.3/6, 0.35), (0.3, 0.7), {'K': 0, 'L': 6*va-3*vb, 'M': 6*va, 'N': 3*vb, 'E': 4*va-2*vb})
AB39_42, AD39_42, AE39_42, B39_42 = V(4, 2, -4), V(1, 2, 2), V(4, -4, 2), V(3, 0, -1)      # item 39: the oblique box
TR40_42 = plane_pts((0.0, 0.0), (0.95, 0.0), (0.36, 0.86), {'A': 0, 'B': 4*va, 'C': 4*va+2*vb, 'M': va, 'N': 2*va+vb, 'D': 4*va+3*vb})
S43_42, T43_42, Q43_42, D43_42 = V(1, 2, 0), V(3, 6, 2), V(0, 10, -3), V(2, -1, 3)         # item 43
A44_42, B44_42, C44_42 = V(2, -1, 3), V(4, 1, 2), V(7, 3, 3)                               # item 44
A45_42, B45_42, C45_42 = V(1, 2, -1), V(3, 3, 1), V(1, 5, 3)                               # item 45
ZS42 = (1, R(12, 10), R(3, 2), 2)                                                          # items 49-50: the shared table
STEPS42_46 = (1 - R(36, 100), 1 - R(36, 100), 1 - (R(2, 10)*R(8, 10) + R(2, 10)*R(8, 10)**2), R(712, 1000))   # item 46: the four written lines


def quad42(ab_, bc_, cd_):
    """kind of the quadrilateral ABCD from its sides written in a and b (f42q42)"""
    par = lambda u_, w_: expand(u_.coeff(va)*w_.coeff(vb) - u_.coeff(vb)*w_.coeff(va)) == 0
    ad_ = expand(ab_ + bc_ + cd_)
    p1, p2 = par(ab_, cd_), par(bc_, ad_)
    return 'par' if p1 and p2 else 'AB' if p1 else 'BC' if p2 else 'none'


def cut43():
    """U = common point of ST and the line through Q parallel to the given vector; returns the length QU (f42q43)"""
    a_, b_ = symbols('a_ b_')
    s_ = solve(list(S43_42 + a_*(T43_42 - S43_42) - Q43_42 - b_*D43_42), [a_, b_], dict=True)[0]
    return simplify((s_[b_]*D43_42).norm())


def foot44():
    """D on the line AB with CD perpendicular to AB (f42q44)"""
    t_ = symbols('t_')
    D_ = A44_42 + t_*(B44_42 - A44_42)
    return T3(D_.subs(t_, solve((D_ - C44_42).dot(B44_42 - A44_42), t_)[0]))


def first_wrong42(vals, start):
    """the number of the first written line whose value differs from the value before it (f42q46)"""
    prev = start
    for k_, v_ in enumerate(vals, 1):
        if v_ != prev:
            return k_
        prev = v_
    return 0


def box_fig42(fig, ax):
    ax.axis('off'); ax.set_aspect('equal')
    A_, b_, d_, e_ = (0.0, 0.0), (2.7, -0.55), (1.15, 0.75), (0.25, 1.95)
    add = lambda *vs: (sum(v_[0] for v_ in vs), sum(v_[1] for v_ in vs))
    vtx = {'A': A_, 'B': b_, 'C': add(b_, d_), 'D': d_, 'E': e_, 'F': add(b_, e_), 'G': add(b_, d_, e_), 'H': add(d_, e_)}
    for s_ in ('AB', 'BC', 'CD', 'DA', 'EF', 'FG', 'GH', 'HE', 'AE', 'BF', 'CG', 'DH'):
        (x1, y1), (x2, y2) = vtx[s_[0]], vtx[s_[1]]
        ax.plot([x1, x2], [y1, y2], color='#1f5fbf', lw=1.5, ls='--' if 'D' in s_ else '-')
    off = {'A': (-0.3, -0.2), 'B': (0.02, -0.32), 'C': (0.14, -0.08), 'D': (0.1, 0.12), 'E': (-0.3, 0.02), 'F': (-0.3, -0.28), 'G': (0.12, 0.08), 'H': (-0.1, 0.14)}
    for nm, (px, py) in vtx.items():
        ax.plot(px, py, 'o', color='#222222', ms=3.5); ax.text(px + off[nm][0], py + off[nm][1], f'${nm}$', fontsize=13)
    ax.margins(0.12)


B42_2 = [
# ---------------- unit 6
# [gap u61-4] GAP book: the given vector is a DIAGONAL of the parallelogram, so the side is a difference; S2 p. 114 check. Site before: both sides always
# given. Options = NE for EN x KL taken as KM + KN
Q('f42q38', U6[1], 'medium',
  r"في الشكل الآتي $KLMN$ متوازي أضلاع، فيه: $\overrightarrow{KM}=6\vec{\mathbf{a}}$ ، $\overrightarrow{KN}=3\vec{\mathbf{b}}$. إذا كانت النقطة $E$ تقع على $\overline{KL}$ بحيث $KE=2EL$ ، فإنّ $\overrightarrow{EN}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو:",
  [vopt(-4*va+5*vb), vopt(4*va-5*vb), vopt(-4*va+vb), vopt(4*va-vb)],
  r"$\overrightarrow{KL}=\overrightarrow{KM}-\overrightarrow{LM}=\overrightarrow{KM}-\overrightarrow{KN}=6\vec{\mathbf{a}}-3\vec{\mathbf{b}}$ ، و $\overrightarrow{KE}=\frac23\overrightarrow{KL}=4\vec{\mathbf{a}}-2\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{EN}=\overrightarrow{KN}-\overrightarrow{KE}=3\vec{\mathbf{b}}-4\vec{\mathbf{a}}+2\vec{\mathbf{b}}=-4\vec{\mathbf{a}}+5\vec{\mathbf{b}}$",
  truth=lambda: expand(3*vb - R(2, 3)*(6*va - 3*vb)),
  figure=figure('f42q38', poly_fig(PG38_42, [('K', 'L'), ('L', 'M'), ('N', 'M')], [('K', 'M', r'$6\vec{\mathbf{a}}$', (0.0, -0.36)), ('K', 'N', r'$3\vec{\mathbf{b}}$', (-0.48, 0.05))],
    {'K': (-0.3, -0.25), 'L': (0.1, -0.25), 'M': (0.12, 0.05), 'N': (-0.3, 0.08), 'E': (-0.08, -0.36)}, dashed=[('E', 'N')]), 3.9, 2.8),
  tag='المتجهات في الأشكال: القطر معلوم'),
# [gap u61-2] GAP book: a box in an OBLIQUE position known by three edge vectors and one vertex: another vertex by a path of edges; S2 p. 155 ex 44-46.
# Site before: boxes on the axes or without coordinates. Options = + AB for - AB, A not visited (G), AD forgotten (E)
Q('f42q39', U6[1], 'medium',
  r"في الشكل الآتي $ABCDEFGH$ متوازي مستطيلات، فيه: $\overrightarrow{AB}=4\hat{i}+2\hat{j}-4\hat{k}\ ,\ \overrightarrow{AD}=\hat{i}+2\hat{j}+2\hat{k}\ ,\ \overrightarrow{AE}=4\hat{i}-4\hat{j}+2\hat{k}$. إذا كانت إحداثيات النقطة $B$ هي $(3,\,0,\,-1)$ ، فإنّ إحداثيات النقطة $H$ هي:",
  [pt_opt(4, -4, 7), pt_opt(12, 0, -1), pt_opt(8, -2, 3), pt_opt(3, -6, 5)],
  r"$\overrightarrow{BH}=\overrightarrow{BA}+\overrightarrow{AD}+\overrightarrow{DH}=-\overrightarrow{AB}+\overrightarrow{AD}+\overrightarrow{AE}=\langle -4+1+4,\ -2+2-4,\ 4+2+2\rangle=\langle 1,\,-4,\,8\rangle$" "\n"
  r"$H(3+1,\ 0-4,\ -1+8)=(4,\,-4,\,7)$",
  truth=T3(B39_42 - AB39_42 + AD39_42 + AE39_42), figure=figure('f42q39', box_fig42, 3.8, 3.0), tag='رأس متوازي مستطيلات من متجهات أحرفه'),
# [gap ES-6.1-b] GAP ministry: a point on the EXTENSION of a side at an unknown ratio, fixed by the collinearity of three points on the three sides; essays 2025
# supplementary Q4a, 2023 supplementary Q4a, 2024s Q4a, 2026r Q4a. Site before: the ratio from a given vector. Options = ratio inverted, BD : DC, DC : BD
IndexQ('f42q40', U6[1], 'hard',
  r"في الشكل الآتي $ABC$ مثلث، فيه: $\overrightarrow{AB}=4\vec{\mathbf{a}}$ ، $\overrightarrow{BC}=2\vec{\mathbf{b}}$ ، والنقطة $M$ تقع على $\overline{AB}$ بحيث $AM:MB=1:3$ ، و $N$ نقطة منتصف $\overline{AC}$. إذا كانت $D$ على امتداد $\overline{BC}$ من جهة $C$ ، وكانت النقاط $M$ و $N$ و $D$ على استقامة واحدة، فإنّ النسبة $BC:CD$ هي:",
  [T(r'$2:1$', R(2)), T(r'$1:2$', R(1, 2)), T(r'$3:1$', R(3)), T(r'$1:3$', R(1, 3))],
  r"$\overrightarrow{MN}=\overrightarrow{AN}-\overrightarrow{AM}=(2\vec{\mathbf{a}}+\vec{\mathbf{b}})-\vec{\mathbf{a}}=\vec{\mathbf{a}}+\vec{\mathbf{b}}$ ، و $\overrightarrow{MD}=\overrightarrow{MB}+\overrightarrow{BD}=3\vec{\mathbf{a}}+\overrightarrow{BD}$" "\n"
  r"$\overrightarrow{MD}=3\,\overrightarrow{MN} \Rightarrow \overrightarrow{BD}=3\vec{\mathbf{b}}$ ، إذن $\overrightarrow{CD}=\vec{\mathbf{b}}$ و $BC:CD=2:1$",
  truth=lambda vals: only(vals, lambda r_: r_ == 2/solve(Matrix([[1, 1], [3, 2 + d42_]]).det(), d42_)[0]),
  figure=figure('f42q40', poly_fig(TR40_42, [('A', 'B'), ('A', 'C'), ('C', 'D')], [('B', 'C', r'$2\vec{\mathbf{b}}$', (0.2, -0.15))],
    {'A': (-0.3, -0.2), 'B': (0.12, -0.25), 'C': (0.16, -0.12), 'D': (0.14, 0.0), 'M': (-0.1, -0.36), 'N': (-0.28, 0.16)}, dashed=[('M', 'D')]), 3.9, 2.9),
  tag='المتجهات في الأشكال: نسبة مجهولة من الاستقامة'),
# [gap u62-2] GAP book: collinear points whose position vectors are written in a and b: subtract, then compare coefficients; S2 pp. 127-128 worked example 3,
# p. 157 unit test 21. Site before: components or points. Options = coefficient read as m, sum for difference, OC parallel to AB
Q('f42q41', U6[2], 'medium',
  r"إذا كان $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ متجهين غير متوازيين، وكان: $\overrightarrow{OA}=2\vec{\mathbf{a}}-\vec{\mathbf{b}}$ ، $\overrightarrow{OB}=5\vec{\mathbf{a}}+\vec{\mathbf{b}}$ ، $\overrightarrow{OC}=m\vec{\mathbf{a}}+7\vec{\mathbf{b}}$ ، فإنّ قيمة الثابت $m$ التي تجعل النقاط $A$ و $B$ و $C$ على استقامة واحدة هي:",
  [O('14', 14), O('12', 12), O('10', 10), O(r'\frac{21}{2}', R(21, 2))],
  r"$\overrightarrow{AB}=3\vec{\mathbf{a}}+2\vec{\mathbf{b}}$ ، $\overrightarrow{AC}=(m-2)\vec{\mathbf{a}}+8\vec{\mathbf{b}}$" "\n"
  r"$\dfrac{m-2}{3}=\dfrac82=4 \Rightarrow m-2=12 \Rightarrow m=14$",
  truth=lambda: solve(Matrix([[3, 2], [m42_-2, 8]]).det(), m42_)[0], tag='استقامة نقاط بدلالة متجهين'),
# [gap u62-5] GAP book: from the sides written in a and b decide WHICH quadrilateral it is; S2 p. 137 ex 5, p. 140 ex 38. Site before: the kind is told, or found
# from coordinates (f31q44). Options = lengths not compared, the wrong pair, the negative factor read as not parallel
IndexQ('f42q42', U6[2], 'medium',
  r"$ABCD$ شكل رباعي، فيه: $\overrightarrow{AB}=2\vec{\mathbf{a}}+4\vec{\mathbf{b}}$ ، $\overrightarrow{BC}=5\vec{\mathbf{a}}-\vec{\mathbf{b}}$ ، $\overrightarrow{CD}=-3\vec{\mathbf{a}}-6\vec{\mathbf{b}}$ ، حيث $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ متجهان غير متوازيين. الشكل $ABCD$ هو:",
  [T(r'شبه منحرف فيه $\overline{AB}\parallel\overline{DC}$', 'AB'), T('متوازي أضلاع', 'par'), T(r'شبه منحرف فيه $\overline{BC}\parallel\overline{AD}$', 'BC'), T('شكل رباعي ليس فيه ضلعان متوازيان', 'none')],
  r"$\overrightarrow{CD}=-\frac32\overrightarrow{AB}$ ، فالضلعان $\overline{AB}$ و $\overline{DC}$ متوازيان وغير متساويين" "\n"
  r"$\overrightarrow{AD}=\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CD}=4\vec{\mathbf{a}}-3\vec{\mathbf{b}}$ لا يوازي $\overrightarrow{BC}$ ، فالشكل شبه منحرف",
  truth=lambda vals: only(vals, lambda v_: v_ == quad42(2*va+4*vb, 5*va-vb, -3*va-6*vb)), tag='تحديد نوع شكل رباعي بالمتجهات'),
# [gap u62-4] GAP book: a line known by a point and a parallel direction meets the line through two points; then a LENGTH from the common point; S2 p. 140 ex 37.
# Site before: the item stops at the point. Options = length of the direction only, SU for QU, the direction of ST
Q('f42q43', U6[2], 'hard',
  r"يمرّ المستقيم $l_1$ بالنقطتين $S(1,\,2,\,0)$ و $T(3,\,6,\,2)$ ، ويمرّ المستقيم $l_2$ بالنقطة $Q(0,\,10,\,-3)$ ويوازي المتجه $\langle 2,\,-1,\,3\rangle$. إذا تقاطع المستقيمان في النقطة $U$ ، فإنّ طول $\overline{QU}$ هو:",
  [O(r'2\sqrt{14}', 2*sqrt(14)), O(r'\sqrt{14}', sqrt(14)), O(r'3\sqrt{6}', 3*sqrt(6)), O(r'\sqrt{6}', sqrt(6))],
  r"$l_1$: $\langle 1,\,2,\,0\rangle+t\langle 2,\,4,\,2\rangle$ ، $l_2$: $\langle 0,\,10,\,-3\rangle+s\langle 2,\,-1,\,3\rangle$ ؛ $1+2t=2s$ و $2+4t=10-s$ تعطيان $s=2\ ,\ t=\frac32$ ، و $U(4,\,8,\,3)$" "\n"
  r"$\overrightarrow{QU}=2\langle 2,\,-1,\,3\rangle$ ، وطوله $2\sqrt{4+1+9}=2\sqrt{14}$",
  truth=cut43, tag='تقاطع مستقيمين ثم طول قطعة'),
# [gap u63-1] GAP book: the foot of the perpendicular when the line is given by TWO POINTS and the condition is a right angle; S2 p. 157 unit test 11, p. 155 ex 39.
# Site before: the line's equation printed. Options = sign of t x started from B instead of A
Q('f42q44', U6[3], 'hard',
  r"إذا كانت: $A(2,\,-1,\,3)\ ,\ B(4,\,1,\,2)\ ,\ C(7,\,3,\,3)$ ، وكانت النقطة $D$ تقع على المستقيم المارّ بالنقطتين $A$ و $B$ بحيث تكون الزاوية $CDA$ قائمة، فإنّ إحداثيات النقطة $D$ هي:",
  [pt_opt(6, 3, 1), pt_opt(-2, -5, 5), pt_opt(8, 5, 0), pt_opt(0, -3, 4)],
  r"$\overrightarrow{AB}=\langle 2,\,2,\,-1\rangle$ ، $D(2+2t,\ -1+2t,\ 3-t)$ ، $\overrightarrow{CD}=\langle 2t-5,\ 2t-4,\ -t\rangle$" "\n"
  r"$\overrightarrow{CD}\cdot\overrightarrow{AB}=0 \Rightarrow 4t-10+4t-8+t=0 \Rightarrow 9t=18 \Rightarrow t=2$: $D(6,\,3,\,1)$",
  truth=foot44, tag='مسقط نقطة على مستقيم من نقطتين'),
# [gap ES-6.3-a] GAP ministry: the area of a triangle whose three VERTICES are given: two sides from one vertex, then the sine from the cosine; 2024 supplementary
# Q4b, 2026r Q4b, 2025s Q4b. Site before: two side vectors given. Options = the half x the cosine used for the sine
Q('f42q45', U6[3], 'medium',
  r"مساحة المثلث الذي إحداثيات رؤوسه: $A(1,\,2,\,-1)\ ,\ B(3,\,3,\,1)\ ,\ C(1,\,5,\,3)$ بالوحدات المربّعة تساوي:",
  [O(r'\sqrt{26}', sqrt(26)), O(r'2\sqrt{26}', 2*sqrt(26)), O(r'\frac{11}{2}', R(11, 2)), O('11', 11)],
  r"$\overrightarrow{AB}=\langle 2,\,1,\,2\rangle$ وطوله $3$ ، $\overrightarrow{AC}=\langle 0,\,3,\,4\rangle$ وطوله $5$ ، و $\cos A=\dfrac{0+3+8}{15}=\dfrac{11}{15}$" "\n"
  r"$\sin A=\sqrt{1-\frac{121}{225}}=\frac{2\sqrt{26}}{15}$ ، والمساحة $\frac12\times3\times5\times\frac{2\sqrt{26}}{15}=\sqrt{26}$",
  truth=lambda: (B45_42-A45_42).cross(C45_42-A45_42).norm()/2, tag='مساحة مثلث من إحداثيات رؤوسه'),
# ---------------- unit 7
# [gap u71-5] GAP book: «أكتشف الخطأ»: the first wrong line of a written solution, the exponent x for x - 1 in the geometric rule; S2 p. 175 ex 37.
# Site before: no question of this form. Options = the other lines
IndexQ('f42q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(0.2)$ ، فقد حسبت طالبة $P(X\ge3)$ على النحو الآتي:" "\n"
  r"(1) $P(X\ge3)=1-P(X\le2)$" "\n"
  r"(2) $P(X\ge3)=1-\big(P(X=1)+P(X=2)\big)$" "\n"
  r"(3) $P(X\ge3)=1-\big(0.2(0.8)^{1}+0.2(0.8)^{2}\big)$" "\n"
  r"(4) $P(X\ge3)=1-0.288=0.712$" "\n"
  r"أوّل خطوة وقع فيها خطأ هي:",
  [T('الخطوة (3)', 3), T('الخطوة (1)', 1), T('الخطوة (2)', 2), T('الخطوة (4)', 4)],
  r"$P(X=x)=p(1-p)^{x-1}$ ، فالأسّان الصحيحان في الخطوة (3) هما $0$ و $1$ لا $1$ و $2$" "\n"
  r"الناتج الصحيح: $1-\big(0.2+0.2(0.8)\big)=1-0.36=0.64$",
  truth=lambda vals: only(vals, lambda n_: n_ == first_wrong42(STEPS42_46, 1 - geo(R(2, 10), 1) - geo(R(2, 10), 2))), tag='اكتشاف الخطأ في حساب احتمال هندسي'),
# [gap u71-4] GAP book: count the failures instead: Y = n - X is B(n, 1 - p), and C(n, r) = C(n, n - r); S2 p. 170 question. Site before: probabilities computed
# directly. Options = p changed but not the number, the number changed but not p, complement
IndexQ('f42q47', U7[1], 'medium',
  r"إذا كان: $X\sim B(15,\,0.3)\ ,\ Y\sim B(15,\,0.7)$ ، فإنّ $P(X=4)$ يساوي:",
  [T(r'$P(Y=11)$', ('Y', 11)), T(r'$P(Y=4)$', ('Y', 4)), T(r'$P(X=11)$', ('X', 11)), T(r'$1-P(Y=4)$', ('c', 4))],
  r"$P(X=4)=\binom{15}{4}(0.3)^4(0.7)^{11}$ ، و $\binom{15}{4}=\binom{15}{11}$" "\n"
  r"$P(X=4)=\binom{15}{11}(0.7)^{11}(0.3)^4=P(Y=11)$ : أربعة نجاحات في $X$ تقابل $11$ فشلًا",
  truth=lambda vals: only(vals, lambda c_: {'Y': binom(15, R(7, 10), c_[1]), 'X': binom(15, R(3, 10), c_[1]), 'c': 1 - binom(15, R(7, 10), c_[1])}[c_[0]] == binom(15, R(3, 10), 4)),
  tag='توزيع ذي الحدين: عدد النجاحات وعدد مرات الفشل'),
# [gap u71-3] GAP book: E(X^2) of a binomial variable from Var(X) = E(X^2) - (E(X))^2; S2 p. 172 box. Site before: no E(X^2). Options = (E(X))^2 only, the variance
# subtracted, added to E(X)
Q('f42q48', U7[1], 'medium',
  r"إذا كان: $X\sim B(20,\,0.4)$ ، فإنّ قيمة $E(X^{2})$ هي:",
  [D('68.8'), D('64'), D('59.2'), D('12.8')],
  r"$E(X)=20\times0.4=8$ ، $Var(X)=8\times0.6=4.8$" "\n"
  r"$Var(X)=E(X^2)-\big(E(X)\big)^2 \Rightarrow E(X^2)=4.8+64=68.8$",
  truth=lambda: sum(k_**2*binom(20, R(4, 10), k_) for k_ in range(21)), tag='توزيع ذي الحدين: توقع مربع المتغير'),
# [gap C3] NEW FORM: the expected-number rule used backwards: the count above a value is known and the TOTAL is asked. Site before: the total always given.
# Options = the complement, two tails, the middle part used as the probability
Q('f42q49', U7[2], 'medium',
  r"تتبع كتل حبّات التفاح في مزرعة (بالغرام) التوزيع الطبيعي: $X\sim N(150,\,64)$. إذا كان عدد الحبّات التي تزيد كتلتها على $162\ \text{g}$ هو $167$ حبّة، فإنّ العدد الكلي لحبّات التفاح هو تقريبًا:",
  [O('2500', 2500), O('179', 179), O('1250', 1250), O('193', 193)],
  r"$P(X>162)=P\left(Z>\dfrac{162-150}{8}\right)=P(Z>1.5)=1-0.9332=0.0668$" "\n"
  r"$n\times0.0668=167 \Rightarrow n=\dfrac{167}{0.0668}=2500$",
  truth=lambda: Integer(round(167/(1-Ph(R(162-150, 8))))), lead=ztable_note([49, 50], *ZS42), group=2, tag='التوزيع الطبيعي: العدد الكلي من عدد معلوم'),
# [gap C4] NEW FORM: X differs from its mean by MORE than k, the mean not given: two equal tails. Site before: only intervals around the mean, inside.
# Options = one tail x the inside for the outside
Q('f42q50', U7[2], 'medium',
  r"تنتج آلة قضبانًا معدنية يتبع طول الواحد منها (بالسنتيمتر) التوزيع الطبيعي الذي انحرافه المعياري $0.5$. إذا اختير قضيب عشوائيًّا، فإنّ احتمال أن يختلف طوله عن الوسط الحسابي بأكثر من $0.6\ \text{cm}$ هو:",
  [D('0.2302'), D('0.1151'), D('0.7698'), D('0.8849')],
  r"الاختلاف بأكثر من $0.6$ يعني $X>\mu+0.6$ أو $X<\mu-0.6$ ، و $z=\dfrac{0.6}{0.5}=1.2$" "\n"
  r"$P(Z>1.2)+P(Z<-1.2)=2(1-0.8849)=0.2302$",
  truth=lambda: 2*(1-Ph(R(6, 5))), tag='التوزيع الطبيعي: الابتعاد عن الوسط بأكثر من قيمة'),
]
