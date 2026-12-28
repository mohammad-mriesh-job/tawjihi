"""Full-year mock paper 44, items 48-50 (unit 6); imported by mock_fy.py. Papers 43 and 44 ask only what no question of the site asked before:
the ideas left open by papers 41 and 42, and combinations of two taught skills ([N..], NEW FORM).
The comment above each item starts with its [code]: GAP book = the 2008 student book (S2, with the page)."""
from s2_helpers import *
from u6_helpers import line_opt, on_line
from fy_helpers import *

DEG44 = {'circ': 1}                                  # item 49: degrees as plain numbers
A44v, B44v, C44v = V(1, 3, -2), V(5, -1, 4), V(8, 5, 1)          # item 48
M44, N44 = (A44v + B44v)/2, B44v + (C44v - B44v)/3
D44a, D44b = V(3, 1, 4) - V(2, -1, 3), V(3, 1, 1) - V(5, 2, 0)     # item 49

def gap44(a_, d_, b_):
    """item 50: the distance of the point b_ from the line a_ + t d_"""
    u_ = symbols('u_')
    w_ = a_ + u_*d_ - b_
    w_ = w_.subs(u_, solve(w_.dot(d_), u_)[0])
    return sqrt(w_.dot(w_))


B44_2 = [
# ---------------- unit 6
# [gap u62-7] GAP book: the line through two points that must first be FOUND: a midpoint and a point that divides a segment; S2 p. 139 ex 33. Site before: both points printed (f4q43, f30q43), or the midpoint and the ratio asked alone
# (u6e3q1, f12q41). Options = the ratio inverted x half of the difference in place of the midpoint
IndexQ('f44q48', U6[2], 'medium',
  r"إذا كانت: $A(1,\,3,\,-2)$ ، $B(5,\,-1,\,4)$ ، $C(8,\,5,\,1)$ ، وكانت $M$ نقطة منتصف $\overline{AB}$ ، والنقطة $N$ تقع على $\overline{BC}$ بحيث: $BN:NC=1:2$ ، فإنّ معادلة متجهة للمستقيم $MN$ هي:",
  [line_opt((3, 1, 1), (3, 0, 2)), line_opt((3, 1, 1), (4, 2, 1)), line_opt((2, -2, 3), (4, 3, 0)), line_opt((2, -2, 3), (5, 5, -1))],
  r"$M(3,\,1,\,1)$ ، و $\overrightarrow{BN}=\dfrac13\overrightarrow{BC}=\dfrac13\langle 3,\,6,\,-3\rangle=\langle 1,\,2,\,-1\rangle \Rightarrow N(6,\,1,\,3)$" "\n"
  r"$\overrightarrow{MN}=\langle 3,\,0,\,2\rangle$ ، والمعادلة: $\vec{\mathbf{r}}=\langle 3,\,1,\,1\rangle+t\langle 3,\,0,\,2\rangle$",
  truth=lambda vals: only(vals, lambda l_: on_line(M44, l_) and on_line(N44, l_)), tag='معادلة مستقيم بنقطتين تُحسبان أولًا'),
# [gap u63-5] GAP book: the acute angle between two lines each given by TWO POINTS: the directions come first; S2 p. 141 problem, p. 152 ex 8, p. 153 ex 22. Site before: both equations printed (f12q45, f40q45). Options = the
# obtuse angle between the directions x cos = 1/2 read as 30
Q('f44q49', U6[3], 'medium',
  r"يمرّ المستقيم $l_1$ بالنقطتين $A(2,\,-1,\,3)$ و $B(3,\,1,\,4)$ ، ويمرّ المستقيم $l_2$ بالنقطتين $C(5,\,2,\,0)$ و $D(3,\,1,\,1)$. قياس الزاوية الحادّة بين المستقيمين $l_1$ و $l_2$ هو:",
  [O(r'60^{\circ}', 60, sym=DEG44), O(r'120^{\circ}', 120, sym=DEG44), O(r'30^{\circ}', 30, sym=DEG44), O(r'150^{\circ}', 150, sym=DEG44)],
  r"$\overrightarrow{AB}=\langle 1,\,2,\,1\rangle$ ، $\overrightarrow{CD}=\langle -2,\,-1,\,1\rangle$ ، ضربهما القياسي $-2-2+1=-3$ ، ومقدار كلّ منهما $\sqrt6$" "\n"
  r"$\cos\theta=\dfrac{|-3|}{\sqrt6\times\sqrt6}=\dfrac12 \Rightarrow \theta=60^{\circ}$",
  truth=lambda: acos(Abs(D44a.dot(D44b))/(D44a.norm()*D44b.norm()))*180/pi, tag='الزاوية بين مستقيمين معطيين بنقاط'),
# [gap N17] NEW FORM: the distance between two PARALLEL lines: no point is given, so one is chosen on the first line, then its distance from the second; skills S2 pp. 124-140
# (parallel lines) and 141-155 (projection). Site before: the distance of a given point (f34q45 type). Options = the distance between the two printed points x the root
# forgotten
Q('f44q50', U6[3], 'hard',
  r"البُعد بين المستقيمين المتوازيين: $\vec{\mathbf{r}}_1=\langle -1,\,3,\,2\rangle+t\langle 1,\,1,\,2\rangle$ و $\vec{\mathbf{r}}_2=\langle 2,\,4,\,3\rangle+s\langle -2,\,-2,\,-4\rangle$ هو:",
  [O(r'\sqrt{5}', sqrt(5)), O(r'\sqrt{11}', sqrt(11)), O('5', 5), O('11', 11)],
  r"نختار النقطة $A(2,\,4,\,3)$ من الثاني؛ المتجه منها إلى نقطة على الأول: $\langle t-3,\ t-1,\ 2t-1\rangle$" "\n"
  r"ضربه القياسي في $\langle 1,\,1,\,2\rangle$: $6t-6=0 \Rightarrow t=1$ ، فالمتجه العمودي $\langle -2,\,0,\,1\rangle$ وطوله $\sqrt5$",
  truth=lambda: gap44(V(-1, 3, 2), V(1, 1, 2), V(2, 4, 3)), tag='البعد بين مستقيمين متوازيين'),
]
