"""Full-year mock paper 43, items 46-49 (unit 6) and 50 (unit 7); imported by mock_fy.py. Papers 43 and 44 ask only what no question of the site asked before:
the ideas left open by papers 41 and 42, and combinations of two taught skills ([N..], NEW FORM).
The comment above each item starts with its [code]: GAP book = the 2008 student book (S2, with the page)."""
from s2_helpers import *
from fy_helpers import *


def dist_cut43():
    """T = common point of the first two lines, then its distance from the third (item 46)"""
    a_, b_, u_ = symbols('a_ b_ u_')
    l1, l2, l3 = V(0, -1, 1)+a_*V(1, 1, 1), V(4, 1, 3)+b_*V(-1, 1, 1), V(2, 3, 0)+u_*V(2, 1, 2)
    s_ = solve(list(l1-l2), [a_, b_], dict=True)[0]
    T_ = l1.subs(s_); w_ = l3-T_
    w_ = w_.subs(u_, solve(w_.dot(V(2, 1, 2)), u_)[0])
    return sqrt(w_.dot(w_))


def has_meaning43(kinds):
    """item 47: each option is written as (left kind, operation, right kind); a dot needs two vectors, a product by a number needs a number"""
    l_, op, r_ = kinds
    return {'dot': l_ == r_ == 'v', 'times': 'n' in (l_, r_), 'minus': l_ == r_}[op]


def mirror43(p_, a_, d_):
    """item 48: the point Q whose midpoint with P is the foot of the perpendicular from P to the line"""
    u_ = symbols('u_')
    w_ = a_ + u_*d_
    F_ = w_.subs(u_, solve((w_ - p_).dot(d_), u_)[0])
    return Tuple(*(2*F_ - p_))


def right_points43():
    """item 49: the points of the line where PA and PB are perpendicular"""
    u_ = symbols('u_')
    P_ = V(0, 1, 2) + u_*V(1, 1, 0)
    return {tuple(P_.subs(u_, r_)) for r_ in solve((V(4, 2, 3) - P_).dot(V(0, 4, 5) - P_), u_)}


B43_2 = [
# ---------------- unit 6
# [gap u63-4] GAP book: a chain: T is the intersection of two lines, then its distance from a THIRD line; S2 p. 153 ex 20-21, p. 155 ex 40-41. Site before: the point printed (f7q43, f34q45), or the
# intersection alone (f10q43, f36q43). Options = the distance from T to the printed point x the root forgotten
Q('f43q46', U6[3], 'hard',
  r"يتقاطع المستقيمان: $\vec{\mathbf{r}}_1=\langle 0,\,-1,\,1\rangle+t\langle 1,\,1,\,1\rangle$ و $\vec{\mathbf{r}}_2=\langle 4,\,1,\,3\rangle+s\langle -1,\,1,\,1\rangle$ في النقطة $T$. البُعد بين النقطة $T$ والمستقيم: $\vec{\mathbf{r}}_3=\langle 2,\,3,\,0\rangle+u\langle 2,\,1,\,2\rangle$ هو:",
  [O('3', 3), O(r'3\sqrt{2}', 3*sqrt(2)), O('9', 9), O('18', 18)],
  r"$t=4-s\ ,\ -1+t=1+s \Rightarrow t=3\ ,\ s=1$ ، و $T(3,\,2,\,4)$" "\n"
  r"المتجه من $T$ إلى نقطة على المستقيم الثالث: $\langle 2u-1,\ u+1,\ 2u-4\rangle$ ، وضربه القياسي في $\langle 2,\,1,\,2\rangle$ يساوي $9u-9=0 \Rightarrow u=1$: $\langle 1,\,2,\,-2\rangle$ ، وطوله $3$",
  truth=dist_cut43, tag='تقاطع مستقيمين ثم بعد نقطة عن مستقيم'),
# [gap u63-6] GAP book: the dot product is a NUMBER: which expression has no meaning; S2 p. 141 properties, p. 142 box. Site before: never asked. Options = a number times a vector, a sum inside the
# product, a length times a vector
IndexQ('f43q47', U6[3], 'easy',
  r"إذا كانت $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ و $\vec{\mathbf{w}}$ ثلاثة متجهات في الفضاء، فأيُّ العبارات الآتية **ليس** لها معنى؟",
  [T(r'$\vec{\mathbf{u}}\cdot(\vec{\mathbf{v}}\cdot\vec{\mathbf{w}})$', ('v', 'dot', 'n')), T(r'$(\vec{\mathbf{u}}\cdot\vec{\mathbf{v}})\,\vec{\mathbf{w}}$', ('n', 'times', 'v')),
   T(r'$\vec{\mathbf{u}}\cdot(\vec{\mathbf{v}}+\vec{\mathbf{w}})$', ('v', 'dot', 'v')), T(r'$|\vec{\mathbf{u}}|\,\vec{\mathbf{v}}-\vec{\mathbf{w}}$', ('v', 'minus', 'v'))],
  r"$\vec{\mathbf{v}}\cdot\vec{\mathbf{w}}$ عدد، والضرب القياسي لا يكون إلا بين متجهين، فلا معنى لضرب المتجه $\vec{\mathbf{u}}$ قياسيًّا في عدد" "\n"
  r"أمّا $(\vec{\mathbf{u}}\cdot\vec{\mathbf{v}})\,\vec{\mathbf{w}}$ فعدد مضروب في متجه، وله معنى",
  truth=lambda vals: only(vals, lambda k_: not has_meaning43(k_)), tag='الضرب القياسي: عبارة ليس لها معنى'),
# [gap N10] NEW FORM: the point on the OTHER side of a line: the foot of the perpendicular first, then the end of a segment whose midpoint is known; skills S2 pp. 108-123
# (midpoint) and 141-155 (projection). Site before: the foot alone (u6e2q9), the end from the midpoint alone (f6q40), never one after the other. Options = the foot itself, the vector PF
# read as a point, the segment continued on the side of P
Q('f43q48', U6[3], 'hard',
  r"النقطة $F$ هي مسقط العمود من النقطة $P(3,\,5,\,1)$ على المستقيم: $\vec{\mathbf{r}}=\langle 0,\,3,\,-1\rangle+t\langle 2,\,-1,\,1\rangle$. إذا كانت $F$ نقطة منتصف $\overline{PQ}$ ، فإنّ إحداثيات النقطة $Q$ هي:",
  [pt_opt(1, -1, -1), pt_opt(2, 2, 0), pt_opt(-1, -3, -1), pt_opt(4, 8, 2)],
  r"$\overrightarrow{PF}=\langle 2t-3,\ -t-2,\ t-2\rangle$ ، وضربه القياسي في $\langle 2,\,-1,\,1\rangle$ يساوي $6t-6=0 \Rightarrow t=1$ ، إذن $F(2,\,2,\,0)$" "\n"
  r"$F$ منتصف $\overline{PQ}$: $Q=2F-P=(4-3,\ 4-5,\ 0-1)=(1,\,-1,\,-1)$",
  truth=lambda: mirror43(V(3, 5, 1), V(0, 3, -1), V(2, -1, 1)), tag='نقطة على الجهة الأخرى من مستقيم'),
# [gap N11] NEW FORM: a point of a line from which a given segment is seen at a RIGHT ANGLE: the dot product is quadratic in t, so two points; skills S2 pp. 124-140 (lines)
# and 141-155 (dot product). Site before: one side of the right angle on the line, a linear equation (f42q44, n5q23). Options = the signs of the two roots x the 1 of the
# second coordinate forgotten
IndexQ('f43q49', U6[3], 'hard',
  r"إذا كانت: $A(4,\,2,\,3)$ ، $B(0,\,4,\,5)$ ، والنقطة $P$ تقع على المستقيم: $\vec{\mathbf{r}}=\langle 0,\,1,\,2\rangle+t\langle 1,\,1,\,0\rangle$ بحيث يكون: $m\angle APB=90^{\circ}$ ، فإنّ جميع إحداثيات $P$ الممكنة هي:",
  [T(r'$(1,\,2,\,2)\ ,\ (3,\,4,\,2)$', ((1, 2, 2), (3, 4, 2))), T(r'$(-1,\,0,\,2)\ ,\ (-3,\,-2,\,2)$', ((-1, 0, 2), (-3, -2, 2))),
   T(r'$(1,\,1,\,2)\ ,\ (3,\,3,\,2)$', ((1, 1, 2), (3, 3, 2))), T(r'$(-1,\,-1,\,2)\ ,\ (-3,\,-3,\,2)$', ((-1, -1, 2), (-3, -3, 2)))],
  r"$P(t,\ 1+t,\ 2)$: $\overrightarrow{PA}=\langle 4-t,\ 1-t,\ 1\rangle$ ، $\overrightarrow{PB}=\langle -t,\ 3-t,\ 3\rangle$" "\n"
  r"$\overrightarrow{PA}\cdot\overrightarrow{PB}=2t^2-8t+6=0 \Rightarrow (t-1)(t-3)=0$ ، فالنقطتان $(1,\,2,\,2)$ و $(3,\,4,\,2)$",
  truth=lambda vals: only(vals, lambda s_: set(s_) == right_points43()), tag='نقطة على مستقيم تصنع زاوية قائمة'),
# ---------------- unit 7
# [gap N12] NEW FORM: the LEAST NUMBER of trials that makes P(X >= 1) greater than a given value: 1 - q^n, an inequality in n; skills S2 pp. 160-175 (binomial). Site before: n
# from the mean and the variance (f7q47), or from an equality (f18q47). Options = p used instead of 1 - p x the value of n rounded down
Q('f43q50', U7[1], 'medium',
  r"احتمال أن تُصيب لاعبة الهدف في كل رمية يساوي $0.4$ ، والرميات مستقلة. أقلّ عدد من الرميات يجعل احتمال إصابة الهدف مرّة واحدة على الأقل أكبر من $0.9$ هو:",
  [O('5', 5), O('4', 4), O('3', 3), O('2', 2)],
  r"$P(X\ge1)=1-P(X=0)=1-(0.6)^n>0.9 \Rightarrow (0.6)^n<0.1$" "\n"
  r"$(0.6)^4\approx0.130$ و $(0.6)^5\approx0.078$ ، فأقلّ عدد هو $n=5$",
  truth=lambda: Integer(next(n_ for n_ in range(1, 60) if 1-R(3, 5)**n_ > R(9, 10))), tag='توزيع ذي الحدين: أقل عدد من المحاولات'),
]
