"""Full-year mock paper 34, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses; BOOK gap = an idea of the 2008
student book that papers 1-30 do not ask (BOOK_GAPS.md)."""
from s2_helpers import *
from u6_helpers import poly_fig, pair_opt, ijk_opt, iso_box
from u7_helpers import zclosest
from fy_helpers import *

kq_34 = Symbol('k')
ar_34 = Symbol('a', real=True)
tq_34 = Symbol('t')
mu34, sg34 = symbols('mu sigma', positive=True)
TRI42_34 = {'O': (0.0, 0.0), 'A': (1.2, 3.0), 'B': (4.5, 0.0), 'C': (3.4, 1.0), 'D': (5.1, 1.5)}   # a = (0.2, 0.5), b = (1.5, 0)
P45_34, A45_34, D45_34 = V(4, 3, 0), V(2, -1, 4), V(1, 2, -2)                                      # item 45: P is the point t = 2 of l
ZS34 = (R(4, 10), R(3, 4), R(3, 2), R(16, 10))                                                     # the one table of items 48 and 50

B34_2 = [
# ---------------- unit 6
# [v14a] 2026 #41: the midpoint of a segment joining two vertices of the box in the ministry's drawing, vertex B given;
# earlier uses: f9q41 (top face AC), f18q41 (front face BE), f23q38 (back face DG), f29q39 (AF asked the other way: M given,
# B asked), f1q42, f12q42 (vectors AG, AF), f4q41 (length FD), u6e4q4 (GA, the centre), n6q20 (CF, the face y = b); here the
# diagonal EG of the FLOOR (the face in the xy-plane, so the midpoint has z = 0), a new box 4 x 7 x 6 with a fractional
# answer as the model (2, 7/2, 0); options = one vertex misread each time, as the published uses: E read as A (the midpoint
# of AG, the centre of the box), G read as F (the midpoint of EF), E read as F (the midpoint of FG)
Q('f34q38', U6[1], 'easy',
  r"في متوازي المستطيلات الآتي، إذا كانت إحداثيات الرأس $B$ هي: $(4,\,7,\,6)$ ، فإنّ إحداثيات نقطة منتصف $\overline{EG}$ هي:",
  [pt_opt(2, R(7, 2), 0), pt_opt(2, R(7, 2), 3), pt_opt(4, R(7, 2), 0), pt_opt(2, 7, 0)],
  r"من الشكل: $E(4,\,0,\,0)$ على المحور $x$ ، و $G(0,\,7,\,0)$ على المحور $y$ (رأسان على أرضية متوازي المستطيلات)" "\n"
  r"منتصف $\overline{EG}$: $\left(\dfrac{4+0}{2},\ \dfrac{0+7}{2},\ \dfrac{0+0}{2}\right)=\left(2,\,\dfrac72,\,0\right)$",
  truth=T3((V(4, 0, 0) + V(0, 7, 0))/2), figure=figure('f34q38', iso_box(4, 7, 6), 3.4, 3.4),
  tag='المتجهات من شكل ثلاثي الأبعاد'),
# [v6a] 2024 #15: v = <a, a - 1, a + 1>, |v| = sqrt 5 -> a = +-1 (the unknown in several components); earlier uses: |AB| = 9
# with an unknown middle coordinate (f4q39), <a + 4, -1, a - 4> with |v| = sqrt 51 (f13q42: the cross terms cancel), a unit
# vector <1/3, c, -2/3> (f24q39); here the unknown with a COEFFICIENT in a second component, v = <a, 2a, -2>, |v| = 7:
# a^2 + 4a^2 + 4 = 49 -> a = +-3; options = 2x2 grid of the model's +-k list: (2a)^2 = 4a^2 or written 2a^2 (3a^2 = 45:
# +-sqrt 15) x the square root taken or forgotten (+-9, +-15)
Q('f34q39', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{v}}=\langle a,\,2a,\,-2\rangle$ ، وكان: $|\vec{\mathbf{v}}|=7$ ، فإنّ القيمتين المُمكنتين للثابت $a$ هما:",
  [pair_opt(r'\pm 3', -3, 3), pair_opt(r'\pm 9', -9, 9), pair_opt(r'\pm\sqrt{15}', -sqrt(15), sqrt(15)), pair_opt(r'\pm 15', -15, 15)],
  r"$|\vec{\mathbf{v}}|^2=a^2+(2a)^2+(-2)^2=a^2+4a^2+4=5a^2+4$" "\n"
  r"$5a^2+4=49 \Rightarrow 5a^2=45 \Rightarrow a^2=9 \Rightarrow a=\pm3$",
  truth=lambda: FiniteSet(*solve(Eq(V(ar_34, 2*ar_34, -2).dot(V(ar_34, 2*ar_34, -2)), 49), ar_34)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [n24-41] NEW idea (not in papers 1-10; first form f24q41; another form in f16q41): the point on a coordinate axis at equal distances
# from two given points; source: as f24q41 (the 2008 book, the distance between two points in space); template 2024s #15
# (|PQ| = |QR| with an unknown coordinate -> the unknown); published: the y-axis with the origin as one point (f16q41), the
# z-axis with two points off the axes (f24q41); here the third axis, the x-axis: P(a, 0, 0), A(5, 2, 1), B(1, -3, 2),
# (5 - a)^2 + 5 = (1 - a)^2 + 13 -> the a^2 terms cancel, 8a = 16, a = 2; options = points on the x-axis, 2x2 grid: the brackets
# (5 - a), (1 - a) right or with the sign slipped ((5 + a), (1 + a): a = -2) x the middle terms -10a, -2a doubled or not (a = 4)
Q('f34q40', U6[1], 'medium',
  r"إذا كانت النقطة $P$ تقع على المحور $x$ ، وكان بُعدها عن النقطة $A(5,\,2,\,1)$ يساوي بُعدها عن النقطة $B(1,\,-3,\,2)$ ، فإنّ إحداثيات النقطة $P$ هي:",
  [pt_opt(2, 0, 0), pt_opt(-2, 0, 0), pt_opt(4, 0, 0), pt_opt(-4, 0, 0)],
  r"$P(a,\,0,\,0)$: $|\overrightarrow{PA}|^2=(5-a)^2+4+1$ ، $|\overrightarrow{PB}|^2=(1-a)^2+9+4$" "\n"
  r"$25-10a+a^2+5=1-2a+a^2+13 \Rightarrow 30-10a=14-2a \Rightarrow 8a=16 \Rightarrow a=2$",
  truth=lambda: (lambda s_: Tuple(s_[0], 0, 0))(solve(Eq((V(5, 2, 1) - V(ar_34, 0, 0)).dot(V(5, 2, 1) - V(ar_34, 0, 0)),
                                                         (V(1, -3, 2) - V(ar_34, 0, 0)).dot(V(1, -3, 2) - V(ar_34, 0, 0))), ar_34)),
  tag='نقطة على محور متساوية البعد عن نقطتين'),
# [v1b] 2026r #13: one end and the midpoint -> the other end; earlier uses: the points written as coordinates (P, Q, M with a
# zero coordinate in f6q40; N with an unknown in f7q38; S of RT in f16q38), the vector AB from A and M (f11q41), B from A and
# the vector AM (f28q39); here the three points given by their POSITION VECTORS written with i, j, k (as 2026 #38), every
# component present (the missing-component slip is item 43's): OA = -2i + j - 5k, OM = 3i - 2j - 4k, OB = 2 OM - OA =
# 8i - 5j - 3k; options = 2x2 grid of the model's (2N - A, A - 2N, 2A - N): which vector doubled, OM or OA (the end and the
# midpoint exchanged: 2 OA - OM) x the subtraction in its order or reversed (OA - 2 OM, OM - 2 OA)
Q('f34q41', U6[1], 'easy',
  r"إذا كانت $M$ نقطة منتصف $\overline{AB}$ ، وكان متجه الموقع للنقطة $A$ هو: $\overrightarrow{OA}=-2\hat{i}+\hat{j}-5\hat{k}$ ، ومتجه الموقع للنقطة $M$ هو: $\overrightarrow{OM}=3\hat{i}-2\hat{j}-4\hat{k}$ ، فإنّ متجه الموقع للنقطة $B$ هو:",
  [ijk_opt(8, -5, -3), ijk_opt(-7, 4, -6), ijk_opt(-8, 5, 3), ijk_opt(7, -4, 6)],
  r"$\overrightarrow{OM}=\dfrac12\left(\overrightarrow{OA}+\overrightarrow{OB}\right)$ ، إذن $\overrightarrow{OB}=2\overrightarrow{OM}-\overrightarrow{OA}$" "\n"
  r"$\overrightarrow{OB}=\langle 6-(-2),\ -4-1,\ -8-(-5)\rangle=\langle 8,\,-5,\,-3\rangle=8\hat{i}-5\hat{j}-3\hat{k}$",
  truth=T3(2*V(3, -2, -4) - V(-2, 1, -5)), tag='المتجهات: منتصف قطعة مستقيمة'),
# [bg6.2-3] BOOK gap (not in papers 1-30): collinearity in a figure without coordinates, O, C, D on one line because
# OD = k OC; book S2 p. 127-128 Ex. 3 and its أتحقق, p. 137 ex. 6; template 2024s #16 (triangle OAB, a point on AB in a given
# ratio, a vector = k(...), figure): OA = 6a, OB = 3b, AC:CB = 2:1 -> OC = OA + (2/3)AB = 2a + 2b; BD = 3a (parallel to OA) ->
# OD = 3a + 3b = (3/2) OC, k = 3/2 (published figure items give the produced point as data: f5q39, f17q41; f8q42 uses
# coordinates); options = 2x2 grid: OD or CD compared with OC (the part beyond C, CD = OD - OC = (1/2)OC, the book's other
# way of showing the collinearity) x the ratio read directly or inverted (OC = k OD: 2/3; OC = k CD: 2)
Q('f34q42', U6[2], 'medium',
  r"في الشكل الآتي $OAB$ مثلث، فيه: $\overrightarrow{OA}=6\vec{\mathbf{a}}$ ، $\overrightarrow{OB}=3\vec{\mathbf{b}}$ ، والنقطة $C$ تقع على $\overline{AB}$ بحيث $AC:CB=2:1$. إذا كانت النقطة $D$ بحيث $\overrightarrow{BD}=3\vec{\mathbf{a}}$ ، وكانت النقاط $O,\ C,\ D$ على استقامة واحدة، حيث $\overrightarrow{OD}=k\,\overrightarrow{OC}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{1}{2}', R(1, 2)), O(r'\frac{2}{3}', R(2, 3)), O('2', 2)],
  r"$\overrightarrow{AB}=-6\vec{\mathbf{a}}+3\vec{\mathbf{b}}$ ، و $\overrightarrow{OC}=\overrightarrow{OA}+\dfrac23\overrightarrow{AB}=6\vec{\mathbf{a}}-4\vec{\mathbf{a}}+2\vec{\mathbf{b}}=2\vec{\mathbf{a}}+2\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{OD}=\overrightarrow{OB}+\overrightarrow{BD}=3\vec{\mathbf{a}}+3\vec{\mathbf{b}}=\dfrac32\left(2\vec{\mathbf{a}}+2\vec{\mathbf{b}}\right)=\dfrac32\overrightarrow{OC}$ ، إذن $k=\dfrac32$",
  truth=lambda: (lambda oc_, od_: solve(list(od_ - kq_34*oc_), kq_34, dict=True)[0][kq_34])(
      Matrix([6, 0]) + R(2, 3)*(Matrix([0, 3]) - Matrix([6, 0])), Matrix([0, 3]) + Matrix([3, 0])),
  figure=figure('f34q42', poly_fig(TRI42_34, [('A', 'B')],
                                   [('O', 'A', r'$6\vec{\mathbf{a}}$', (-0.85, 0.0)), ('O', 'B', r'$3\vec{\mathbf{b}}$', (-0.2, -0.45)),
                                    ('B', 'D', r'$3\vec{\mathbf{a}}$', (0.15, -0.2))],
                                   {'O': (-0.32, -0.24), 'A': (-0.1, 0.12), 'B': (0.05, -0.35), 'C': (-0.05, 0.15), 'D': (0.1, 0.08)},
                                   dashed=[('O', 'D')]), 3.6, 2.4),
  tag='النقاط على استقامة واحدة'),
# [L3] 2025s #17 / 2024 #19: the point where a line meets a coordinate plane; earlier uses: xz with t = 2 (f1q43), xy with
# t = 2 (f8q43), yz with t = 2 (f11q42), xz with t = -3 (f26q42), every line written in brackets; here the yz plane with a
# NEGATIVE parameter and the line written with i, j, k as in 2026 #38, its point 4i - k with the j-component missing
# (x = 4 + 2t = 0, t = -2: (0, -2, 5)); options = all four in the asked plane, 2x2 grid: the sign of t right or slipped
# (t = 2) x the point read right (4, 0, -1) or as (4, -1, 0) (the missing component, 2026 #38's slip)
Q('f34q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=(4\hat{i}-\hat{k})+t(2\hat{i}+\hat{j}-3\hat{k})$ معادلة متجهة للمستقيم $l$ ، فإنّ إحداثيات نقطة تقاطع المستقيم $l$ مع المستوى $yz$ هي:",
  [pt_opt(0, -2, 5), pt_opt(0, 2, -7), pt_opt(0, -3, 6), pt_opt(0, 1, -6)],
  r"نقطة المستقيم $(4,\,0,\,-1)$ ، ومتجه اتجاهه $\langle 2,\,1,\,-3\rangle$ ، وعلى المستوى $yz$ يكون $x=0$: $4+2t=0 \Rightarrow t=-2$" "\n"
  r"النقطة: $(0,\ 0+(-2),\ -1-3(-2))=(0,\,-2,\,5)$",
  truth=lambda: (lambda t_: T3(V(4, 0, -1) + t_*V(2, 1, -3)))(solve(4 + 2*tq_34, tq_34)[0]),
  tag='تقاطع مستقيم مع مستوى إحداثي'),
# [bg6.3-1] BOOK gap (not in papers 1-30): the area of a triangle whose angle is NOT right, (1/2)|BA||BC| sin B with cos B
# from the dot product (the book's method); book S2 p. 145-147 Ex. 4 and its أتحقق, p. 153 ex. 12-13; template 2026 #45 (the
# area of ABC from BA and BC, the angle not stated): BA = <1, 2, 1>, BC = <-2, -1, 1>, BA . BC = -3, |BA| = |BC| = sqrt 6,
# cos B = -1/2, B = 120 degrees -> (1/2)(6)(sqrt3/2) = 3 sqrt3/2 (every area item of papers 1-30 is right-angled: f5q44,
# f3q45, f22q45); options = list from named slips: right, the right angle of 2026 #45 assumed ((1/2)(6) = 3), |cos B| used for
# sin B (3/2), the 1/2 forgotten (3 sqrt 3)
Q('f34q44', U6[3], 'hard',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{BA}=\langle 1,\,2,\,1\rangle$ ، $\overrightarrow{BC}=\langle -2,\,-1,\,1\rangle$ ، فإنّ مساحته بالوحدات المربعة تساوي:",
  [O(r'\frac{3\sqrt{3}}{2}', 3*sqrt(3)/2), O('3', 3), O(r'\frac{3}{2}', R(3, 2)), O(r'3\sqrt{3}', 3*sqrt(3))],
  r"$\overrightarrow{BA}\cdot\overrightarrow{BC}=-2-2+1=-3$ ، $|\overrightarrow{BA}|=|\overrightarrow{BC}|=\sqrt6$ ، $\cos B=\dfrac{-3}{\sqrt6\times\sqrt6}=-\dfrac12 \Rightarrow B=120^{\circ}$" "\n"
  r"مساحة المثلث: $\dfrac12|\overrightarrow{BA}|\,|\overrightarrow{BC}|\sin B=\dfrac12\times6\times\dfrac{\sqrt3}{2}=\dfrac{3\sqrt3}{2}$",
  truth=lambda: (lambda u_, v_: R(1, 2)*u_.norm()*v_.norm()*sin(acos(u_.dot(v_)/(u_.norm()*v_.norm()))))(V(1, 2, 1), V(-2, -1, 1)),
  tag='مساحة مثلث باستعمال الضرب القياسي'),
# [bg6.3-5] BOOK gap (not in papers 1-30): a point ON the line is its own foot of the perpendicular, so its distance from
# the line is 0; book S2 p. 148 أفكر; template 2026r #20 (the shortest distance between a point and a line; published: the
# foot F handed over, f7q43, f27q42): P(4, 3, 0) is the point t = 2 of l = <2, -1, 4> + t<1, 2, -2> (the method gives
# PF . d = 0 -> t = 2, F = P); options = distances from named slips: 0 (right), |AP| = 6 (the line's own point A taken as
# the foot), 12 (the sign of t slipped: F at t = -2), |OP| = 5 (the distance from the origin)
Q('f34q45', U6[3], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 2,\,-1,\,4\rangle+t\langle 1,\,2,\,-2\rangle$ معادلة متجهة للمستقيم $l$ ، فإنّ أقصر مسافة بين النقطة $P(4,\,3,\,0)$ والمستقيم $l$ (بوحدات الطول) هي:",
  [O('0', 0), O('6', 6), O('12', 12), O('5', 5)],
  r"نجرّب: هل تقع $P$ على $l$؟ $2+t=4 \Rightarrow t=2$ ، و $-1+2(2)=3$ ✔ ، و $4-2(2)=0$ ✔" "\n"
  r"إذن $P$ نقطة على المستقيم، فهي نفسها مسقط العمود ($F=P$) ، وأقصر مسافة بينها وبين $l$ تساوي $0$",
  truth=lambda: (lambda t_: (A45_34 + t_*D45_34 - P45_34).norm())(solve((A45_34 + tq_34*D45_34 - P45_34).dot(D45_34), tq_34)[0]),
  tag='بعد نقطة عن مستقيم'),
# ---------------- unit 7
# [G1] 2026r #21: repeated independent trials until the first success, P(X = k) (chips, p = 0.1, stops after 3: 0.081);
# earlier uses: driving tests, a fingerprint lock, a photographer, a generator, an 8-faced die, spinners, balls drawn with
# replacement, X = 2 or X = 3 (f1q46, f2q46, f6q46, f7q46, f15q46, f18q46, f28q46), X = 4 (f25q46: p = 0.3; u7e5q4: p = 0.2;
# u7e8q2: p = 0.1); here X = 5 in a new context (a ring thrown onto a peg in a game, p = 0.3): 0.7^4 x 0.3 = 0.07203; options =
# 2x2 grid: the power k - 1 = 4 or k = 5 (0.7^5 x 0.3) x the last factor p kept or forgotten (0.7^4, 0.7^5)
Q('f34q46', U7[1], 'easy',
  r"في إحدى الألعاب، يرمي طفل حلقةً نحو وتدٍ مرّةً تلو الأخرى حتى تستقرّ الحلقة حول الوتد أوّل مرّة. إذا كان احتمال أن تستقرّ الحلقة حول الوتد في كلّ رمية $0.3$ ، وكانت الرميات مستقلّة، فإنّ احتمال أن يحتاج الطفل إلى $5$ رميات بالضبط هو:",
  [D('0.07203'), D('0.050421'), D('0.2401'), D('0.16807')],
  r"$X$ عدد الرميات حتى أوّل نجاح: $X\sim Geo(0.3)$ ، و $5$ رميات بالضبط تعني: تُخطئ الرميات الأربع الأولى وتنجح الخامسة" "\n"
  r"$P(X=5)=(1-0.3)^{4}(0.3)=(0.7)^4(0.3)=0.2401\times0.3=0.07203$",
  truth=geo(R(3, 10), 5), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B2] 2023s #22 / 2024 #21: P(X = k) of a binomial variable in a short context; earlier uses: n = 3 (seeds 0.9, a guess 1/5,
# free throws 2/3), n = 4 (serves 0.8, exactly 3), n = 5 (a red light 0.3, exactly 2) (f3q47, f8q47, f16q47, f19q47, f24q47);
# here EXACTLY ONE success out of 4 with a fraction in a new context (rainy days in January, p = 1/4): 4 (1/4)(3/4)^3 =
# 27/64; options = 2x2 grid: the coefficient C(4, 1) = 4 kept or forgotten (27/256) x the powers of p and 1 - p right or
# exchanged (4 (1/4)^3 (3/4) = 3/64; both slips 3/256)
Q('f34q47', U7[1], 'medium',
  r"إذا كان احتمال أن يكون اليوم ماطرًا في إحدى المدن خلال شهر كانون الثاني هو $\dfrac{1}{4}$ ، واختيرت $4$ أيام من هذا الشهر عشوائيًّا، فإنّ احتمال أن يكون يومٌ واحدٌ فقط منها ماطرًا هو:",
  [O(r'\frac{27}{64}', R(27, 64)), O(r'\frac{27}{256}', R(27, 256)), O(r'\frac{3}{64}', R(3, 64)), O(r'\frac{3}{256}', R(3, 256))],
  r"$X$ عدد الأيام الماطرة: $X\sim B\left(4,\,\frac14\right)$" "\n"
  r"$P(X=1)=\dbinom41\left(\dfrac14\right)^1\left(\dfrac34\right)^3=4\times\dfrac14\times\dfrac{27}{64}=\dfrac{27}{64}$",
  truth=binom(4, R(1, 4), 1), tag='توزيع ذي الحدين: حساب احتمال'),
# [N1] 2026 #48: N(105, 225), P(X < 96) = P(Z < -0.6) = 0.2743 (a value below the mean, the table and the symmetry); earlier
# uses: f3q49 (the model's form in symbols), f5q50, f6q49 (P(X > a) above the mean), f8q49, f15q50, f19q49 (P(X > a) below the
# mean), f2q49, f10q49 (two bounds across the mean), f24q50 (from the mean to a value), f28q50 (both bounds below); here the
# model's event asked as a PERCENTAGE of a population in a new context (the time a school's students take to solve a short
# quiz, N(20, 4) min, below 17 min: z = -1.5, 6.68 %; the honey of an apiary is f33q50's story), the table shared by items 48
# and 50; options in % = 2x2 grid: the symmetry step 1 - P(Z < 1.5) taken or not (93.32 %) x sigma = 2 or the variance 4 used
# (z = -0.75: 22.66 %, 77.34 %)
Q('f34q48', U7[2], 'medium',
  r"يتبع الزمن (بالدقائق) الذي يستغرقه طلبة إحدى المدارس لحلّ اختبار قصير في الرياضيات التوزيعَ الطبيعي: $X\sim N(20,\,4)$. النسبة المئوية للطلبة الذين يُنهون الاختبار في أقلّ من $17$ دقيقة هي:",
  [O(r'6.68\%', R(668, 100)), O(r'93.32\%', R(9332, 100)), O(r'22.66\%', R(2266, 100)), O(r'77.34\%', R(7734, 100))],
  r"$\sigma=\sqrt4=2$ ، و $z=\dfrac{17-20}{2}=-1.5$" "\n"
  r"$P(X<17)=P(Z<-1.5)=1-P(Z<1.5)=1-0.9332=0.0668$ ، أي $6.68\%$ من الطلبة",
  truth=lambda: 100*Ph(R(17 - 20, 2)),
  lead=ztable_note([48, 50], *ZS34), group=3, tag='التوزيع الطبيعي: حساب احتمال'),
# [N4] 2024s #24 / 2026r #23: a shaded area under the standard normal curve, the needed P(Z < z) value given in the stem
# (figure); earlier uses: between a negative and a positive z (f2q48), the two tails (f8q48, f11q48), between two negative z
# (f13q48), between two positive z (f21q49), the region to the right of a negative z (f27q49); here the region FROM 0 TO a
# positive z, 0 < Z < 1.35 (the half of the curve to the left of 0 is 0.5); options = 2x2 grid: 0.5 subtracted or not
# (the whole region left of 1.35: 0.9115) x the shaded area or its complement (0.5885, 0.0885)
Q('f34q49', U7[2], 'easy',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P(Z<1.35)=0.9115$ ، فإنّ مساحة المنطقة المُظلَّلة أسفل منحنى التوزيع الطبيعي المعياري المُبيَّنة في الشكل الآتي هي:",
  [D('0.4115'), D('0.9115'), D('0.5885'), D('0.0885')],
  r"المنطقة المُظلَّلة بين $z=0$ و $z=1.35$ ، والمساحة على يسار الصفر $0.5$ (نصف المساحة الكلية):" "\n"
  r"$P(0<Z<1.35)=P(Z<1.35)-P(Z<0)=0.9115-0.5=0.4115$",
  truth=Ph(R(135, 100)) - Ph(0),
  figure=figure('f34q49', bell([(0, 1.35)], [0, 1.35]), 4.0, 2.4), tag='التوزيع الطبيعي: مساحة من الشكل'),
# [n22-50] NEW idea (not in papers 1-10; first form f22q50; other forms f11q50, f15q48, f26q50): mu and sigma from two given
# tail percentages, two equations mu + z sigma = x; source: as f22q50 (the essays of 2023-2025, "mu and sigma from two
# tails"); template 2026 #50 (a percentage read with the table); published: one value below the mean and one above (f22q50:
# mu, f11q50: the distribution, f15q48: sigma by the empirical rule), both ABOVE the mean (f26q50: mu); here both values BELOW
# the mean and the VARIANCE asked: plastic pipes, 5.48 % shorter than 192 cm (z = -1.6) and 34.46 % shorter than 198 cm
# (z = -0.4) -> 1.2 sigma = 6, sigma = 5, sigma^2 = 25 (mu = 200), the table shared by items 48 and 50; options = 2x2 grid:
# the second z negative or taken positive (34.46 % read as above the mean: mu + 0.4 sigma = 198, 2 sigma = 6: sigma = 3) x
# sigma squared or not
Q('f34q50', U7[2], 'hard',
  r"تُنتج آلة أنابيب بلاستيكية تتبع أطوالها (بالسنتيمتر) التوزيع الطبيعي. إذا كانت أطوال $5.48\%$ من الأنابيب أقلّ من $192\ \text{cm}$ ، وأطوال $34.46\%$ منها أقلّ من $198\ \text{cm}$ ، فإنّ تباين أطوال الأنابيب هو:",
  [O('25', 25, units='cm^2'), O('5', 5, units='cm^2'), O('9', 9, units='cm^2'), O('3', 3, units='cm^2')],
  r"$P(Z<z_1)=0.0548 \Rightarrow P(Z<-z_1)=0.9452 \Rightarrow z_1=-1.6$ ، و $P(Z<z_2)=0.3446 \Rightarrow P(Z<-z_2)=0.6554 \Rightarrow z_2=-0.4$" "\n"
  r"$\mu-1.6\sigma=192$ ، $\mu-0.4\sigma=198$ ، بالطرح: $1.2\sigma=6 \Rightarrow \sigma=5$ ، إذن التباين $\sigma^2=25$ (و $\mu=200$)",
  truth=lambda: (lambda z1_, z2_: (lambda s_: s_[sg34]**2)(solve([mu34 + z1_*sg34 - 192, mu34 + z2_*sg34 - 198], [mu34, sg34], dict=True)[0]))(
      -zclosest(1 - R(548, 10000), ZS34), -zclosest(1 - R(3446, 10000), ZS34)),
  tag='التوزيع الطبيعي: إيجاد الوسط والانحراف'),
]
