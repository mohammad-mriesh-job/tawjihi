"""Full-year mock paper 28, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20
uses, written with a ministry template and no harder than the ministry items of its lesson."""
from s2_helpers import *
from u6_helpers import iso_box, poly_fig
from u7_helpers import emp_fig, emp, ztable
from fy_helpers import *

kq_28 = Symbol('k')
mq_28 = Symbol('m')
PG38_28 = {'A': (0.0, 0.0), 'B': (3.4, 0.0), 'C': (4.5, 2.4), 'D': (1.1, 2.4), 'Y': (2.25, 1.2), 'Z': (-0.22, -0.48)}  # item 38: AZ = DA/5
BX41_28 = (4, 5, 3)                                      # item 41: the box OE, OG, OD (F = (4, 5, 0), D = (0, 0, 3))
L43_28 = ((1, -2, 3), (2, -1, 4))                        # item 43: the given line l
ZS50_28 = (R(1, 2), 1, R(3, 2), 2)                        # the table inside item 50 (the only table item; 0.5 and 1.5 used)
D42_28, M42_28 = (0, 0, 4), (4, 4, 2)                    # item 42: the vertex D and M, the midpoint of the edge FB

B28_2 = [
# ---------------- unit 6
# [v3a] 2026 #44: parallelogram, Y the midpoint of a diagonal, Z on a produced side with a ratio k:1, k from the given YZ; published: Z beyond the
# second (f3q41), the third (f5q39, f13q40, f21q40, the model) or the fourth vertex (f15q40); here Z on DA produced beyond the FIRST vertex A (AZ points
# against AD) and Y the midpoint of the other diagonal BD; ABCD with AB = 4a, AD = 10b (published sides 4 and 6, 8 and 6, 6 and 8), YZ = -2a - 7b ->
# AZ = -2b, DA:AZ = 10:2 = 5:1 (published k: 3, 4 and the model's 3/2); options = the model's list: k, the coefficient of AZ (stopped early: 2),
# the coefficient of DA (10), the ratio read the other way (1/5)
Q('f28q38', U6[1], 'medium',
  r"في الشكل الآتي $ABCD$ متوازي أضلاع، فيه: $\overrightarrow{AB}=4\vec{\mathbf{a}}$ ، $\overrightarrow{AD}=10\vec{\mathbf{b}}$ ، والنقطة $Y$ منتصف القطر $\overline{BD}$. إذا كانت النقطة $Z$ تقع على امتداد $\overline{DA}$ بحيث $DA:AZ=k:1$ ، وكان: $\overrightarrow{YZ}=-2\vec{\mathbf{a}}-7\vec{\mathbf{b}}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('5', 5), O('2', 2), O('10', 10), O(r'\frac{1}{5}', R(1, 5))],
  r"$\overrightarrow{BD}=-4\vec{\mathbf{a}}+10\vec{\mathbf{b}}$ ، و $\overrightarrow{YA}=\overrightarrow{YD}+\overrightarrow{DA}=-2\vec{\mathbf{a}}+5\vec{\mathbf{b}}-10\vec{\mathbf{b}}=-2\vec{\mathbf{a}}-5\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{AZ}=\overrightarrow{YZ}-\overrightarrow{YA}=-2\vec{\mathbf{b}}$ ، و $\overrightarrow{DA}=-10\vec{\mathbf{b}}$ ، إذن $DA:AZ=10:2=5:1$ و $k=5$",
  truth=lambda: (lambda A_, B_, D_: solve(list(A_ + (A_ - D_)/kq_28 - (B_ + D_)/2 - Matrix([-2, -7])), kq_28, dict=True)[0][kq_28])(
      Matrix([0, 0]), Matrix([4, 0]), Matrix([0, 10])),
  figure=figure('f28q38', poly_fig(PG38_28, [('B', 'C'), ('C', 'D'), ('B', 'D'), ('A', 'Z')],
                                   [('A', 'B', r'$4\vec{\mathbf{a}}$', (-0.2, -0.4)), ('A', 'D', r'$10\vec{\mathbf{b}}$', (-0.85, 0.0))],
                                   {'A': (-0.42, -0.06), 'B': (0.06, -0.3), 'C': (0.1, 0.06), 'D': (-0.22, 0.1), 'Y': (0.1, 0.06), 'Z': (-0.34, -0.16)},
                                   dashed=[('Y', 'Z')]), 3.6, 2.6),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v1b] 2026r #13: one end and the midpoint -> the other end; published: the midpoint given as a point (P, Q, M with a zero
# coordinate; N with an unknown; S of RT), always B = 2M - A; here another question on the same object: the end A and the
# VECTOR AM to the midpoint are given, so B = A + 2 AM (M is never written); options = 2x2 grid: AM doubled or not (B or M)
# x added or subtracted (AM read as MA)
Q('f28q39', U6[1], 'easy',
  r"إذا كانت $M$ نقطة منتصف $\overline{AB}$ ، وكانت: $A(5,\,-2,\,1)$ ، $\overrightarrow{AM}=\langle -3,\,4,\,2\rangle$ ، فإنّ إحداثيات النقطة $B$ هي:",
  [pt_opt(-1, 6, 5), pt_opt(2, 2, 3), pt_opt(11, -10, -3), pt_opt(8, -6, -1)],
  r"$\overrightarrow{AB}=2\overrightarrow{AM}=\langle -6,\,8,\,4\rangle$ لأن $M$ منتصف $\overline{AB}$" "\n"
  r"$B=A+\overrightarrow{AB}=(5-6,\ -2+8,\ 1+4)=(-1,\,6,\,5)$",
  truth=T3(2*(V(5, -2, 1) + V(-3, 4, 2)) - V(5, -2, 1)), tag='المتجهات: منتصف قطعة مستقيمة'),
# [v10] 2025 #14: the unit vector in the direction of GH from two points; published: P, Q given as points, direction PQ
# (|PQ| = 13, f2q41), S, T, direction ST (<2, -6, 9>, 11, f11q40), and two position vectors with i, j, k, direction BA
# (paper 21); here one end is the origin and the direction is TOWARD it, PO = -OP, |PO| = 9 (<4, -7, -4>); options = the
# model's grid: normalised or not x PO or OP
Q('f28q40', U6[1], 'easy',
  r"إذا كانت: $P(-4,\,7,\,4)$ ، وكانت $O$ نقطة الأصل، فإنّ متجه الوحدة في اتجاه $\overrightarrow{PO}$ هو:",
  [vec_opt(R(4, 9), R(-7, 9), R(-4, 9)), vec_opt(R(-4, 9), R(7, 9), R(4, 9)), vec_opt(4, -7, -4), vec_opt(-4, 7, 4)],
  r"$\overrightarrow{PO}=O-P=\langle 4,\,-7,\,-4\rangle$ ، و $|\overrightarrow{PO}|=\sqrt{16+49+16}=9$" "\n"
  r"متجه الوحدة: $\dfrac{\overrightarrow{PO}}{|\overrightarrow{PO}|}=\left\langle \dfrac49,\,-\dfrac79,\,-\dfrac49\right\rangle$",
  truth=T3((V(0, 0, 0) - V(-4, 7, 4))/(V(0, 0, 0) - V(-4, 7, 4)).norm()), tag='متجه الوحدة'),
# [n28-41] NEW (not in papers 1-10; another form in f19q42): a vector between two vertices of the box drawing written in terms of the three edge
# vectors a, b, c (no coordinates); source: the 2008 book, vectors in space (a cuboid with OE = a, OG = b, OD = c: write its
# edges and diagonals in terms of a, b, c); template 2026 #41 (the box in the ministry's drawing) with the geometric
# addition of 2023s #16: the space diagonal FD = FG + GO + OD = -a - b + c (published box items all use coordinates: a
# vertex, the vectors AG, EC or AF, a midpoint, a length); options = 2x2 grid: the floor edges FG, GO walked backwards
# (-a - b) or taken as +a + b x the vertical edge OD = c kept or forgotten (the floor diagonal FO)
Q('f28q41', U6[1], 'medium',
  r"في الشكل الآتي متوازي مستطيلات، أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. إذا كان: $\overrightarrow{OE}=\vec{\mathbf{a}}$ ، $\overrightarrow{OG}=\vec{\mathbf{b}}$ ، $\overrightarrow{OD}=\vec{\mathbf{c}}$ ، فإنّ $\overrightarrow{FD}$ يساوي:",
  [vopt(vc - va - vb), vopt(va + vb + vc), vopt(-va - vb), vopt(va + vb)],
  r"$\overrightarrow{FD}=\overrightarrow{FG}+\overrightarrow{GO}+\overrightarrow{OD}=-\vec{\mathbf{a}}-\vec{\mathbf{b}}+\vec{\mathbf{c}}$ ، لأنّ $\overrightarrow{FG}=-\overrightarrow{OE}$ و $\overrightarrow{GO}=-\overrightarrow{OG}$",
  truth=lambda: (lambda d_: d_[0]/BX41_28[0]*va + d_[1]/BX41_28[1]*vb + d_[2]/BX41_28[2]*vc)(
      Matrix([0, 0, BX41_28[2]]) - Matrix([BX41_28[0], BX41_28[1], 0])),
  figure=figure('f28q41', iso_box(*BX41_28), 3.4, 3.4),
  tag='المتجهات من شكل ثلاثي الأبعاد'),
# [L4] 2025 #19: a cube in the ministry's drawing, the line through a named vertex and a named point of the cube; published:
# E and the centre of the top face (f2q42), C or A and the centre of the cube (n9q23, u6e5q8), G and A of a cuboid (u6e8q9),
# G and N, the centre of the face OEAD (f20q43); here the other kind of named point, the midpoint M of an edge: D on the
# z-axis and M, the midpoint of the vertical edge FB (edge 4: M(4, 4, 2), DM = <4, 4, -2> = 2<2, 2, -1>); options = the
# grid of f20q43: direction M - D or the position vector of M x through D or through D misread as (4, 0, 0) (x and z swapped)
IndexQ('f28q42', U6[2], 'medium',
  r"في الشكل الآتي مكعّب طول حرفه $4$ وحدات، أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. إذا كانت $M$ نقطة منتصف الحرف $\overline{FB}$ ، فإنّ معادلة متجهة للمستقيم المارّ بالرأس $D$ والنقطة $M$ هي:",
  [line_opt((0, 0, 4), (2, 2, -1)), line_opt((0, 0, 4), (2, 2, 1)), line_opt((4, 0, 0), (2, 2, -1)), line_opt((4, 0, 0), (2, 2, 1))],
  r"من الشكل: $D(0,\,0,\,4)$ ، و $F(4,\,4,\,0)$ ، $B(4,\,4,\,4)$ ، فمنتصف $\overline{FB}$ هو $M(4,\,4,\,2)$" "\n"
  r"$\overrightarrow{DM}=\langle 4,\,4,\,-2\rangle=2\langle 2,\,2,\,-1\rangle$ ، فمعادلة المستقيم: $\vec{\mathbf{r}}=\langle 0,0,4\rangle+t\langle 2,2,-1\rangle$",
  truth=lambda vals: only(vals, lambda ln: on_line(D42_28, ln) and on_line(M42_28, ln)),
  figure=figure('f28q42', iso_box(4, 4, 4, marks=[('M', M42_28, (0.075, -0.04))]), 3.4, 3.4),
  tag='المستقيم المار بنقطتين من شكل ثلاثي الأبعاد'),
# [n28-43] NEW (not in papers 1-10; another form in f16q43): which equation is another vector equation of the SAME line (a line has infinitely many
# equations: any point of it with any vector parallel to it); source: the 2008 book, lesson "lines in space" (the
# equation of a line is not unique); template 2026 #38 (each option names its own line): l = <1, -2, 3> + t<2, -1, 4>; the
# right one takes the point at t = 1 and the direction times -2; options = 2x2 grid: the point of l or the direction vector
# taken as a point (the model's swap) x the direction -2d right or with a sign slip in its last component (not parallel)
IndexQ('f28q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 1,\,-2,\,3\rangle+t\langle 2,\,-1,\,4\rangle$ معادلة متجهة للمستقيم $l$ ، فأيُّ الآتية معادلة متجهة أخرى للمستقيم $l$ نفسه؟",
  [named_line('m', (3, -3, 7), (-4, 2, -8)), named_line('n', (3, -3, 7), (-4, 2, 8)),
   named_line('p', (2, -1, 4), (-4, 2, -8)), named_line('q', (2, -1, 4), (-4, 2, 8))],
  r"$\langle -4,\,2,\,-8\rangle=-2\langle 2,\,-1,\,4\rangle$ يوازي $l$ ، والنقطة $(3,\,-3,\,7)$ تقع على $l$ (عند $t=1$)" "\n"
  r"فالمستقيم $\vec{\mathbf{m}}$ هو $l$ نفسه",
  truth=lambda vals: only(vals, lambda ln: par(ln[1], L43_28[1]) and on_line(ln[0], L43_28)),
  tag='المستقيم نفسه بمعادلة متجهة أخرى'),
# [D1a] 2023 #19: perpendicular vectors, linear in the unknown; published: the unknown in ONE vector (f7q44, f11q44 with
# i, j, k; f8q44, f18q44 in brackets); here the unknown in both vectors, <2m, -3, 1> . <1, m, 6> = -m + 6 (still linear,
# the two m terms collect with a sign); options = 2x2 grid: (-3)(m) right or taken as +3m x the constant moved right or
# with the wrong sign
Q('f28q44', U6[3], 'medium',
  r"إذا كان المتجهان: $\vec{\mathbf{u}}=\langle 2m,\,-3,\,1\rangle$ ، $\vec{\mathbf{v}}=\langle 1,\,m,\,6\rangle$ متعامدين، فإنّ قيمة الثابت $m$ هي:",
  [O('6', 6), O('-6', -6), O(r'-\frac{6}{5}', -R(6, 5)), O(r'\frac{6}{5}', R(6, 5))],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=0$: $(2m)(1)+(-3)(m)+(1)(6)=2m-3m+6=-m+6=0 \Rightarrow m=6$",
  truth=solve(V(2*mq_28, -3, 1).dot(V(1, mq_28, 6)), mq_28)[0], tag='التعامد وإيجاد ثوابت'),
# [D6] 2024s #20: |b| from the angle, the dot product and |a|; published: 30 degrees twice, 45 degrees (f8q45), 60 degrees
# (f11q45), all acute, with a positive dot product; here an obtuse angle in degrees,
# 135 degrees (paper 26 has 2 pi/3 in radians), with a negative dot product and |a| = 3 root2 so that the root2 of cos 135
# cancels: -9 = 3 root2 |b| (-root2/2) = -3|b| -> |b| = 3; options = the grid of f11q45: right, cos ignored (3 root2/2),
# multiplied by cos instead of divided (3/2), |a| ignored (9 root2)
Q('f28q45', U6[3], 'medium',
  r"إذا كان قياس الزاوية بين المتجهين $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو $135^\circ$ ، وكان: $|\vec{\mathbf{a}}|=3\sqrt{2}$ ، $\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=-9$ ، فإنّ مقدار المتجه $\vec{\mathbf{b}}$ هو:",
  [O('3', 3), O(r'\frac{3\sqrt{2}}{2}', 3*sqrt(2)/2), O(r'\frac{3}{2}', R(3, 2)), O(r'9\sqrt{2}', 9*sqrt(2))],
  r"$\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=|\vec{\mathbf{a}}||\vec{\mathbf{b}}|\cos135^\circ$: $-9=3\sqrt2\times|\vec{\mathbf{b}}|\times\left(-\dfrac{\sqrt2}{2}\right)=-3|\vec{\mathbf{b}}| \Rightarrow |\vec{\mathbf{b}}|=3$",
  truth=-9/(3*sqrt(2)*cos(3*pi/4)), tag='الضرب القياسي: إيجاد مقدار متجه'),
# ---------------- unit 7
# [G1] 2026r #21: repeated trials until the first success in a context, P(X = k); published contexts: chips (p = 0.1), a
# spinner, an 8-faced die, a generator (2/5), an archer (3/4); here balls drawn WITH replacement from a bag (3 red, 5 blue)
# until the first red one, p = 3/8 read from the bag, P(X = 3) = (5/8)^2 (3/8); options = 2x2 grid: p and q in their
# places or swapped x two failures or three (X = 4)
Q('f28q46', U7[1], 'easy',
  r"يحتوي كيس على $3$ كرات حمراء و $5$ كرات زرقاء متماثلة. تسحب ليلى كرة عشوائيًّا وتُسجّل لونها ثم تُعيدها إلى الكيس، وتتوقّف عند سحب أوّل كرة حمراء. إنّ احتمال أن تتوقّف ليلى بعد $3$ سحبات بالضبط هو:",
  [O(r'\frac{75}{512}', R(75, 512)), O(r'\frac{45}{512}', R(45, 512)), O(r'\frac{375}{4096}', R(375, 4096)), O(r'\frac{135}{4096}', R(135, 4096))],
  r"$X\sim Geo\left(\frac38\right)$ لأن السحب مع الإرجاع: تتوقّف بعد $3$ سحبات إذا كانت الأوليان زرقاوين والثالثة حمراء:" "\n"
  r"$P(X=3)=\left(\frac58\right)^2\left(\frac38\right)=\frac{75}{512}$",
  truth=geo(R(3, 8), 3), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [n28-47] NEW (not in papers 1-10; another form in f14q48): binomial, the probability that ALL n trials succeed is given -> p (an n-th root) ->
# the probability that NONE succeeds; source: the 2008 book, binomial distribution (P(X = n) = p^n, P(X = 0) = q^n);
# template 2026 #46 (a given probability hands over p, then a second quantity) in the context form of 2024 #21: a headache
# drug given to 4 patients, P(X = 4) = 0.4096 -> p = 0.8 -> P(X = 0) = 0.2^4; options = a list of probabilities from named
# slips: right, "none" taken as the complement of "all" (0.5904), the power forgotten (0.2), C(4, 1) = 4 put in front (0.0064)
Q('f28q47', U7[1], 'medium',
  r"يُخفّف دواء الصداع لدى المريض باحتمال ثابت. إذا أُعطي الدواء لـ $4$ مرضى بشكل مستقلّ، وكان احتمال أن يخفّ الصداع لدى المرضى الأربعة جميعهم هو $0.4096$ ، فإنّ احتمال ألّا يخفّ الصداع لدى أيٍّ منهم هو:",
  [D('0.0016'), D('0.5904'), D('0.2'), D('0.0064')],
  r"$X\sim B(4,\,p)$: $P(X=4)=p^4=0.4096 \Rightarrow p=0.8$" "\n"
  r"$P(X=0)=\binom40(0.8)^0(0.2)^4=0.0016$",
  truth=lambda: (lambda p_: binom(4, p_, 0))([s_ for s_ in solve(Symbol('p')**4 - R('0.4096'), Symbol('p')) if s_.is_real and 0 < s_ < 1][0]),
  tag='توزيع ذي الحدين: p من احتمال معلوم'),
# [N2] 2023 #24 family: the empirical rule with the curve figure and the note; published intervals: mu - 2 sigma to
# mu + sigma, mu - sigma to mu + 2 sigma (both across the mean), one side of the mean in words, the tails beyond mu + 2 sigma
# or mu - sigma, counts out of N; here an interval with BOTH ends above the mean, mu + sigma to mu + 2 sigma (one band,
# 0.135), oranges N(180, 20^2) between 200 g and 220 g; options = neighbouring band sums: right, from the mean to mu + 2 sigma
# (0.475), 0.95 - 0.68 not halved (0.27), the band next to the mean (0.34)
Q('f28q48', U7[2], 'easy',
  r"تتوزّع كُتل حبّات البرتقال في إحدى المزارع توزيعًا طبيعيًّا وسطه الحسابي $180\ \text{g}$ وانحرافه المعياري $20\ \text{g}$. إذا اختيرت حبّة برتقال عشوائيًّا، فإنّ احتمال أن تتراوح كتلتها بين $200\ \text{g}$ و $220\ \text{g}$ هو:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [D('0.135'), D('0.475'), D('0.27'), D('0.34')],
  r"$200=180+20=\mu+\sigma$ ، و $220=180+2(20)=\mu+2\sigma$ ، ومن الشكل: المساحة بين $\mu+\sigma$ و $\mu+2\sigma$ هي $0.135$",
  truth=emp(1, 2), figure=figure('f28q48', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [n28-49] NEW (not in papers 1-10; another form in f11q49, f17q48): comparing two marks from two different normal distributions by their standard (z)
# scores; source: the 2008 book, the standard normal distribution (z-scores compare values of different distributions;
# old-curriculum essays); template 2023s #25 / 2024 #24 (a z-score from N(mu, sigma^2) with the variance in the stem):
# maths 82 in N(70, 64) (z = 1.5), physics 85 in N(75, 25) (z = 2); options = 2x2 grid: the subject with the larger z or
# with the larger raw distance from the mean (12 > 10) x z computed with sigma or with the variance sigma^2
IndexQ('f28q49', U7[2], 'medium',
  r"حصلت سلمى على العلامة $82$ في امتحان الرياضيات، وعلى العلامة $85$ في امتحان الفيزياء. إذا كانت علامات طلبة صفّها في الرياضيات تتبع التوزيع الطبيعي $N(70,\,64)$ ، وفي الفيزياء التوزيع الطبيعي $N(75,\,25)$ ، فإنّ المبحث الذي كان أداء سلمى فيه أفضل مقارنةً بطلبة صفّها، والقيمة المعيارية لعلامتها فيه، هما:",
  [T(r'الفيزياء ، $z=2$', ('phys', 2)), T(r'الفيزياء ، $z=0.4$', ('phys', R(2, 5))),
   T(r'الرياضيات ، $z=1.5$', ('math', R(3, 2))), T(r'الرياضيات ، $z=0.1875$', ('math', R(3, 16)))],
  r"الرياضيات: $\sigma=\sqrt{64}=8$ ، $z=\dfrac{82-70}{8}=1.5$ ؛ الفيزياء: $\sigma=\sqrt{25}=5$ ، $z=\dfrac{85-75}{5}=2$" "\n"
  r"$2>1.5$ ، إذن أداؤها في الفيزياء أفضل، وقيمتها المعيارية فيها $z=2$",
  truth=lambda vals: (lambda zm_, zp_: only(vals, lambda v_: v_ == (('phys', zp_) if zp_ > zm_ else ('math', zm_))))(
      (82 - 70)/sqrt(64), (85 - 75)/sqrt(25)),
  tag='التوزيع الطبيعي: المقارنة بالقيم المعيارية'),
# [N1] 2026 #48: a probability with the short table (N(105, 225), P(X < 96): a z below the mean through symmetry); published
# forms: P(X < a) and P(X > a) on either side of the mean, P(a < X < b) across the mean (f2q49, f16q49), P(-a < Z < b) (f10q49,
# f13q49), both bounds above the mean (paper 23); here both bounds BELOW the mean and not whole steps of sigma (so not an
# empirical-rule band), both z negative and the model's symmetry step used twice: the resting pulse of athletes N(60, 8^2),
# P(48 < X < 56) = P(-1.5 < Z < -0.5) = 0.9332 - 0.6915; options = a list of named slips: right, its complement (0.7583), the
# sign of z = -0.5 lost (P(-1.5 < Z < 0.5) = 0.6247), the lower bound ignored (P(X < 56) = 0.3085); the only table item of
# this half, so the table is in the stem
Q('f28q50', U7[2], 'medium',
  r"يتوزّع معدّل نبض القلب أثناء الراحة لدى لاعبي أحد أندية كرة القدم توزيعًا طبيعيًّا وسطه الحسابي $60$ نبضة في الدقيقة، وانحرافه المعياري $8$ نبضات في الدقيقة. إذا اختير لاعب عشوائيًّا، فإنّ احتمال أن يتراوح معدّل نبض قلبه أثناء الراحة بين $48$ و $56$ نبضة في الدقيقة هو:" + ztable(*ZS50_28),
  [D('0.2417'), D('0.7583'), D('0.6247'), D('0.3085')],
  r"$z_1=\dfrac{48-60}{8}=-1.5$ ، $z_2=\dfrac{56-60}{8}=-0.5$" "\n"
  r"$P(-1.5<Z<-0.5)=P(0.5<Z<1.5)=P(Z<1.5)-P(Z<0.5)=0.9332-0.6915=0.2417$",
  truth=lambda: Ph(R(56 - 60, 8)) - Ph(R(48 - 60, 8)), tag='التوزيع الطبيعي: حساب احتمال'),
]
