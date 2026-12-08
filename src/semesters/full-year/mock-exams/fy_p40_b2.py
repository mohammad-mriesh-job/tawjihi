"""Full-year mock paper 40, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses; BOOK gap = an idea of the 2008 book
that papers 1-30 do not ask (BOOK_GAPS.md), written with a ministry template."""
from s2_helpers import *
from u6_helpers import ijk_opt
from u7_helpers import zclosest, ztable
from fy_helpers import *

aq_40, bq_40 = symbols('a b')
pq_40 = Symbol('p', positive=True)
DEG40 = {'circ': 1}
A38_40, B38_40, C38_40 = V(1, 2, -1), V(3, -2, 1), V(0, 5, 4)          # items 38-39: the three shared points
A40_40, AB40_40 = V(8, 4, 2), V(-2, -6, -8)                            # item 40: the end A and the vector AB (B = (6, -2, -6))
A44_40, B44_40, D44_40 = V(-3, 2, -2), V(-1, 4, -3), V(-2, 3, 2)       # item 44: AB = <2, 2, -1>, AD = <1, 1, 4>, AB . AD = 0
P45A_40, D45A_40 = V(-2, -2, 0), V(-1, 2, -2)                          # item 45: l1 (meets l2 at (-4, 2, -4))
P45B_40, D45B_40 = V(1, 2, 1), V(1, 0, 1)                              # item 45: l2
ZS40 = (R(86, 100), R(87, 100), R(13, 10), R(14, 10))                  # item 50: the only table item of this half
T49_40 = {'A': (39, 33, 9), 'Q': (45, 41, 16), 'I': (32, 29, 4)}       # item 49: (x, mu, sigma^2) of Amman, Aqaba, Irbid

B40_2 = [
# ---------------- unit 6
# [VP] 2026 #39-40: shared stem A(1, 2, -1), B(3, -2, 1), C(0, 5, 4), three points with no unknown (as f3q38, f33q38); this
# item asks the point D with AD = 2 BA (the model's D from AB = BD; here the vector REVERSED and doubled from A, so D lies
# beyond A on the side away from B: D = A + 2(A - B) = 3A - 2B; published item 1: D with AB = BD (f6q38), E with AE = 3 AB
# (f8q38), D with AB = DC (f17q38), K with EK : KF = 1 : 2 (f19q38), D with AB = 2 CD (f33q38), a midpoint (f3q38), a unit
# vector (f1q38, f14q38), a vector of magnitude 21 along BA (f31q38), a vector parallel to AB (f36q38)); options = 2x2 grid as
# 2026 #39: the vector BA or AB (the direction) x D measured from A or from B (the start point)
Q('f40q38', U6[1], 'easy',
  r"إذا كانت $D$ نقطة في الفضاء بحيث $\overrightarrow{AD}=2\,\overrightarrow{BA}$ ، فإنّ إحداثيات النقطة $D$ هي:",
  [pt_opt(-3, 10, -5), pt_opt(5, -6, 3), pt_opt(-1, 6, -3), pt_opt(7, -10, 5)],
  r"$\overrightarrow{BA}=A-B=\langle 1-3,\ 2+2,\ -1-1\rangle=\langle -2,\,4,\,-2\rangle$ ، و $\overrightarrow{AD}=2\overrightarrow{BA}=\langle -4,\,8,\,-4\rangle$" "\n"
  r"$D=A+\overrightarrow{AD}=(1-4,\ 2+8,\ -1-4)=(-3,\,10,\,-5)$",
  truth=lambda: (lambda d_: T3(d_.subs(solve(list((d_ - A38_40) - 2*(A38_40 - B38_40)), list(d_), dict=True)[0])))(
      Matrix(symbols('d1:4'))),
  tag='المتجهات: نقطة ومتجه موقع (نص مشترك)',
  lead=shared(r"إذا كانت: $A(1,\,2,\,-1)$ ، $B(3,\,-2,\,1)$ ، $C(0,\,5,\,4)$ ثلاث نقاط في الفضاء", 38, 39)),
# [VP] 2026 #39-40: shared stem A, B, C as item 38; this item asks the vector AB - CB, the geometric addition of 2023s #16 in
# coordinates (-CB = BC, and AB + BC = AC head to tail, so the answer is AC = C - A; published item 2: an unknown from a
# magnitude (f6q39, f8q39, f19q39), collinear points (f1q39, f14q39), the fourth vertex of a parallelogram (f3q39), the kind
# of the triangle (f17q39), k from AC parallel to u (f31q39), the median |AM| (f33q39), k from AC = BC (f36q39)); options = 2x2
# grid: -CB taken as BC or as CB (the sign of the subtracted vector) x the sum read as AC or as CA (the head-to-tail order)
Q('f40q39', U6[1], 'easy',
  r"المتجه $\overrightarrow{AB}-\overrightarrow{CB}$ يساوي:",
  [vec_opt(-1, 3, 5), vec_opt(1, -3, -5), vec_opt(5, -11, -1), vec_opt(-5, 11, 1)],
  r"$-\overrightarrow{CB}=\overrightarrow{BC}$ ، إذن $\overrightarrow{AB}-\overrightarrow{CB}=\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$" "\n"
  r"$\overrightarrow{AC}=C-A=\langle 0-1,\ 5-2,\ 4+1\rangle=\langle -1,\,3,\,5\rangle$",
  truth=T3((B38_40 - A38_40) - (B38_40 - C38_40)), tag='العمليات على المتجهات'),
# [v1d] 2024s #14: the magnitude of the position vector of a midpoint (options 3 root 2, 2 root 3, 2 root 6, 6 root 2);
# published: the two ends given as points C, D (f9q38: 3 root 5), G, H (f20q38: 5 root 3) or as position vectors in i, j, k
# (f27q38: 7), n8q17 (5 root 2, M = (3, -4, 5)), u6e7q1 (3); f22q41 gave OA and the vector AB and asked the position VECTOR of M;
# here the point A and the VECTOR AB are given and the MAGNITUDE asked, with the new trap |AM|: M = A + (1/2)AB = (7, 1, -2),
# |OM| = root 54 = 3 root 6 (review: the first version's M = (3, 4, 5), 5 root 2, was n8q17's value); options = list of
# nameable slips: |OM| (right), the vector AB used as the point B in the midpoint rule ((A + AB)/2 = (3, -1, -3): root 19), the
# point B itself (the end, not halved: 2 root 19), |AM| = (1/2)|AB| (the distance from A, not from O: root 26)
Q('f40q40', U6[1], 'easy',
  r"إذا كانت $M$ نقطة منتصف $\overline{AB}$ ، حيث $A(8,\,4,\,2)$ ، و $\overrightarrow{AB}=\langle -2,\,-6,\,-8\rangle$ ، فإنّ مقدار متجه الموقع للنقطة $M$ يساوي:",
  [O(r'3\sqrt{6}', 3*sqrt(6)), O(r'\sqrt{19}', sqrt(19)), O(r'2\sqrt{19}', 2*sqrt(19)), O(r'\sqrt{26}', sqrt(26))],
  r"$\overrightarrow{OM}=\overrightarrow{OA}+\dfrac12\overrightarrow{AB}=\langle 8,\,4,\,2\rangle+\langle -1,\,-3,\,-4\rangle=\langle 7,\,1,\,-2\rangle$" "\n"
  r"$|\overrightarrow{OM}|=\sqrt{49+1+4}=\sqrt{54}=3\sqrt6$",
  truth=lambda: ((A40_40 + (A40_40 + AB40_40))/2).norm(), tag='المتجهات: منتصف قطعة مستقيمة'),
# [v4b] 2025s #14: a combination in i, j, k with a vanishing component; published: always a DIFFERENCE p u - q v (2u - v with
# k vanishing, f5q40; a - 3b with i vanishing, f11q38; 4u - 3v with j vanishing, f30q40); here a SUM 2u + 3v whose i component
# vanishes because the two components have opposite signs (2(3) + 3(-2) = 0); options = 2x2 grid: the sign of v's -2 in i
# kept or lost (6 + 6 = 12) x the sign of u's -1 in j kept or lost (2 + 15 = 17)
Q('f40q41', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=3\hat{i}-\hat{j}+4\hat{k}$ ، $\vec{\mathbf{v}}=-2\hat{i}+5\hat{j}-\hat{k}$ ، فإنّ $2\vec{\mathbf{u}}+3\vec{\mathbf{v}}$ هو:",
  [ijk_opt(0, 13, 5), ijk_opt(12, 13, 5), ijk_opt(0, 17, 5), ijk_opt(12, 17, 5)],
  r"$2\vec{\mathbf{u}}=6\hat{i}-2\hat{j}+8\hat{k}$ ، $3\vec{\mathbf{v}}=-6\hat{i}+15\hat{j}-3\hat{k}$" "\n"
  r"$2\vec{\mathbf{u}}+3\vec{\mathbf{v}}=(6-6)\hat{i}+(-2+15)\hat{j}+(8-3)\hat{k}=13\hat{j}+5\hat{k}$",
  truth=T3(2*V(3, -1, 4) + 3*V(-2, 5, -1)), tag='العمليات على المتجهات'),
# [v7a] 2025s #16 / 2026r #16: equal vectors between given points -> the missing point; published: KL = LM -> M (f4q40),
# LN = MS -> S (f19q41), RS = ST -> R (f26q39), always a whole point unknown; here all four points are given but one coordinate
# of A and one of C are unknown: AB = CD with A(2, a, -1), C(-1, 4, b) -> the components give 1 - a = 2 and 4 = -b, so a = -1,
# b = -4; options = 2x2 grid: a right or from a - 1 = 2 (AB's component written A - B) x b right or from b = 4 (CD's
# component written C - D)
Q('f40q42', U6[1], 'easy',
  r"إذا كانت: $A(2,\,a,\,-1)$ ، $B(5,\,1,\,3)$ ، $C(-1,\,4,\,b)$ ، $D(2,\,6,\,0)$ ، وكان: $\overrightarrow{AB}=\overrightarrow{CD}$ ، فإنّ قيمتي الثابتين $a$ و $b$ هما:",
  [O(r'a=-1,\ b=-4', Tuple(-1, -4), 'pairs'), O(r'a=3,\ b=-4', Tuple(3, -4), 'pairs'), O(r'a=-1,\ b=4', Tuple(-1, 4), 'pairs'),
   O(r'a=3,\ b=4', Tuple(3, 4), 'pairs')],
  r"$\overrightarrow{AB}=\langle 5-2,\ 1-a,\ 3+1\rangle=\langle 3,\,1-a,\,4\rangle$ ، $\overrightarrow{CD}=\langle 2+1,\ 6-4,\ 0-b\rangle=\langle 3,\,2,\,-b\rangle$" "\n"
  r"المتجهان متساويان، فمركّباتهما المتناظرة متساوية: $1-a=2 \Rightarrow a=-1$ ، و $4=-b \Rightarrow b=-4$",
  truth=lambda: (lambda s_: Tuple(s_[aq_40], s_[bq_40]))(
      solve(list((V(5, 1, 3) - V(2, aq_40, -1)) - (V(2, 6, 0) - V(-1, 4, bq_40))), [aq_40, bq_40], dict=True)[0]),
  tag='المتجهات: نقطة ومتجه موقع'),
# [bg6.2-4] BOOK gap (not in papers 1-30): a line in the coordinate plane given by a vector equation and its equation
# y = mx + b (the slope from the direction vector, the intercept from the point); book S2 p. 129 (أتعلّم: y = mx + b), p. 137
# ex. 7, 9 (lines in the plane, إرشاد); template 2026 #38 (the line r = r0 + t v, here read the other way): r = <4, -1> + t<2, -4>
# -> m = -4/2 = -2, b = -1 - (-2)(4) = 7; options = 2x2 grid: the slope dy/dx = -2 or dx/dy = -1/2 x the intercept from
# b = y0 - m x0 or with the sign slipped (b = y0 + m x0)
Q('f40q43', U6[2], 'medium',
  r"إذا كانت المعادلة المتجهة لمستقيم في المستوى الإحداثي هي: $\vec{\mathbf{r}}=\langle 4,\,-1\rangle+t\langle 2,\,-4\rangle$ ، فإنّ معادلة هذا المستقيم بالصورة $y=mx+b$ هي:",
  [O(r'y=-2x+7', -2*x + 7, 'eq'), O(r'y=-2x-9', -2*x - 9, 'eq'), O(r'y=-\frac{1}{2}x+1', -x/2 + 1, 'eq'),
   O(r'y=-\frac{1}{2}x-3', -x/2 - 3, 'eq')],
  r"متجه الاتجاه $\langle 2,\,-4\rangle$ ، فالميل $m=\dfrac{-4}{2}=-2$ ، والمستقيم يمرّ بالنقطة $(4,\,-1)$ (عند $t=0$)" "\n"
  r"$-1=-2(4)+b \Rightarrow b=7$ ، إذن $y=-2x+7$",
  truth=lambda: expand(R(-4, 2)*(x - 4) - 1), tag='معادلة المستقيم في المستوى الإحداثي'),
# [bg6.3-6] BOOK gap (not in papers 1-30): the area of a rectangle from its vertices, |AB| |AD| once AB . AD = 0 (published:
# only the right triangle, (1/2)|BA||BC|); book S2 p. 153 ex. 16, 18 (the position vectors of A, B, D given; prove AB _|_ AD,
# then the area of the rectangle ABCD); template 2026 #45 (the area of a right triangle from the dot product): A, B, D given by
# position vectors <-3, 2, -2>, <-1, 4, -3>, <-2, 3, 2> (review: the first version's A(1, -2, 3), B(3, -1, 1) were the two points
# of n5q17), AB = <2, 2, -1> (3), AD = <1, 1, 4> (3 root 2), AB . AD = 0, area 9 root 2; options = 2x2 grid: the second
# side AD or the diagonal BD (B and D taken as adjacent: BD = <-1, -1, 5>, |BD| = 3 root 3) x the rectangle or the triangle's 1/2 kept
Q('f40q44', U6[3], 'medium',
  r"إذا كانت متجهات مواقع النقاط $A$ ، $B$ ، $D$ هي: $\langle -3,\,2,\,-2\rangle$ ، $\langle -1,\,4,\,-3\rangle$ ، $\langle -2,\,3,\,2\rangle$ على الترتيب، وكان الشكل $ABCD$ مستطيلًا، فإنّ مساحة المستطيل $ABCD$ بالوحدات المربّعة تساوي:",
  [O(r'9\sqrt{2}', 9*sqrt(2)), O(r'\frac{9\sqrt{2}}{2}', 9*sqrt(2)/2), O(r'9\sqrt{3}', 9*sqrt(3)), O(r'\frac{9\sqrt{3}}{2}', 9*sqrt(3)/2)],
  r"$\overrightarrow{AB}=\langle 2,\,2,\,-1\rangle$ ، $\overrightarrow{AD}=\langle 1,\,1,\,4\rangle$ ، و $\overrightarrow{AB}\cdot\overrightarrow{AD}=2+2-4=0$ ، فالضلعان متعامدان" "\n"
  r"$|\overrightarrow{AB}|=\sqrt{4+4+1}=3$ ، $|\overrightarrow{AD}|=\sqrt{1+1+16}=3\sqrt2$ ، والمساحة $3\times3\sqrt2=9\sqrt2$",
  truth=lambda: (lambda ab_, ad_: ab_.norm()*ad_.norm() if ab_.dot(ad_) == 0 else None)(B44_40 - A44_40, D44_40 - A44_40),
  tag='مساحة مستطيل من إحداثيات رؤوسه'),
# [D12] E (expected; the book: the angle between two lines), template 2025 #20 (the angle from the dot product); published:
# directions <1, 1, 2>, <-2, 1, -1> in degrees (f12q45: the vectors make 120, the lines 60) and <1, 2, 1>, <-1, -1, 0> in
# radians (f21q44: 5pi/6, the lines pi/6), both asked as "the acute angle", as the book does (S2 p. 144 Ex 3: two intersecting
# lines make an acute and an obtuse angle, so the stem must say which; review: the first version asked "the angle" with 45 and
# 135 both among the options); here another special angle, 45: the directions <-1, 2, -2> (3) and <1, 0, 1> (root 2) make
# 135 degrees and the lines 45, and the two points of the equations have position vectors that make 150 degrees (the lines
# meet at (-4, 2, -4)); options = 2x2 grid: the directions or the points' position vectors (2026 #38's point-direction swap,
# new against the published grid with the sine) x the acute angle or the obtuse one kept
Q('f40q45', U6[3], 'medium',
  r"إذا كان: $l_1:\ \vec{\mathbf{r}}=\langle -2,\,-2,\,0\rangle+t\langle -1,\,2,\,-2\rangle$ ، $l_2:\ \vec{\mathbf{r}}=\langle 1,\,2,\,1\rangle+s\langle 1,\,0,\,1\rangle$ ، فإنّ قياس الزاوية الحادّة بين المستقيمين $l_1$ و $l_2$ هو:",
  [O(r'45^{\circ}', 45, sym=DEG40), O(r'135^{\circ}', 135, sym=DEG40), O(r'30^{\circ}', 30, sym=DEG40), O(r'150^{\circ}', 150, sym=DEG40)],
  r"متجها الاتجاه: $\langle -1,\,2,\,-2\rangle$ و $\langle 1,\,0,\,1\rangle$ ، ضربهما القياسي $-1+0-2=-3$ ، ومقداراهما $3$ و $\sqrt2$" "\n"
  r"$\cos\theta=\dfrac{|-3|}{3\times\sqrt2}=\dfrac{1}{\sqrt2} \Rightarrow \theta=45^{\circ}$",
  truth=lambda: acos(Abs(D45A_40.dot(D45B_40))/(D45A_40.norm()*D45B_40.norm()))*180/pi, tag='الزاوية بين مستقيمين'),
# ---------------- unit 7
# [bg7.1-4] BOOK gap (not in papers 1-30): geometric, P(X = 2) = p(1 - p) given -> p from a quadratic, a condition picks the
# root -> E(X); book S2 p. 175 ex. 38 (تحدٍّ: a survey resent until a reply, P(X = 2) = 0.21, p > 0.5 -> p = 0.7, E = 10/7);
# template 2025 #22 / 2023 #21 (E(X) of a geometric variable in context), as many steps as 2026 #46 (a ratio -> p -> E(X)): a
# tailor threading a needle until the first success (review: the first version's phone reconnecting to a network repeated the
# connection stories of f24q46, u7e5q4, n8q26), P(X = 2) = 0.16, p > 0.5 -> p^2 - p + 0.16 = 0, p = 0.8 (not 0.2) -> E(X) =
# 1/0.8 = 1.25; options = list of nameable slips: 1.25 (right), 5 (the other root 0.2: the condition ignored), 0.8 (p itself
# given as E(X)), 6.25 (0.16 taken as p)
Q('f40q46', U7[1], 'hard',
  r"يحاول خيّاط إدخال الخيط في ثقب إبرة مرّةً تلو الأخرى حتى ينجح أوّل مرّة، والمحاولات مستقلّة، واحتمال نجاح كلّ محاولة $p$ ، حيث $p>0.5$. إذا كان احتمال أن ينجح الخيّاط أوّل مرّة في المحاولة الثانية $0.16$ ، فإنّ العدد المتوقَّع من المحاولات حتى ينجح أوّل مرّة هو:",
  [D('1.25'), D('5'), D('0.8'), D('6.25')],
  r"$X\sim Geo(p)$: $P(X=2)=(1-p)\,p=0.16 \Rightarrow p^2-p+0.16=0 \Rightarrow (p-0.8)(p-0.2)=0$" "\n"
  r"$p>0.5$ ، إذن $p=0.8$ ، و $E(X)=\dfrac{1}{p}=\dfrac{1}{0.8}=1.25$",
  truth=lambda: 1/[p_ for p_ in solve(pq_40*(1 - pq_40) - R(16, 100), pq_40) if p_ > R(1, 2)][0],
  tag='التوزيع الهندسي: التوقع والاحتمال'),
# [B3] 2023 #22: at least n - 1 successes in n trials, the options written as expressions; published: n(1 - p) = 1 so the
# binomial coefficient cancels (f9q48: 4/5 and 5 days; f14q47: 7/8 and 8 orders) and the event through the failures (f21q47:
# 2/3, 4 penalties), all with fractions; with decimals p = 0.9 is taken (f25q47: 4 of 5 chargers, f3q47 seeds, u7e6q4 9/10,
# and eggs are n7q26's; review: the first version, 5 of 6 incubator eggs with 0.9, repeated them); here n = 7 and p = 0.8,
# smoke detectors that work with probability 0.8, at least 6 of 7 work: 7(0.8)^6(0.2) + (0.8)^7, n(1 - p) = 1.4 so the
# coefficient stays; options = 2x2 grid: the coefficient 7 kept or forgotten (one order of the 6 working) x p and q in place
# or swapped (at least 6 that FAIL)
Q('f40q47', U7[1], 'medium',
  r"احتمال أن يعمل كاشف الدخان عند وجود دخان هو $0.8$. إذا رُكِّبت في مستودع $7$ كواشف دخان، يعمل كلٌّ منها مستقلًّا عن غيره، فإنّ احتمال أن يعمل $6$ كواشف منها على الأقل عند وجود دخان هو:",
  [O(r'7\left(0.8\right)^{6}\cdot0.2+\left(0.8\right)^{7}', 7*R(8, 10)**6*R(2, 10) + R(8, 10)**7),
   O(r'\left(0.8\right)^{6}\cdot0.2+\left(0.8\right)^{7}', R(8, 10)**6*R(2, 10) + R(8, 10)**7),
   O(r'7\left(0.2\right)^{6}\cdot0.8+\left(0.2\right)^{7}', 7*R(2, 10)**6*R(8, 10) + R(2, 10)**7),
   O(r'\left(0.2\right)^{6}\cdot0.8+\left(0.2\right)^{7}', R(2, 10)**6*R(8, 10) + R(2, 10)**7)],
  r"$X$ عدد الكواشف التي تعمل: $X\sim B(7,\,0.8)$ ، و «$6$ على الأقل» تعني $X=6$ أو $X=7$" "\n"
  r"$P(X\ge6)=\binom76(0.8)^6(0.2)+\binom77(0.8)^7=7(0.8)^6(0.2)+(0.8)^7$",
  truth=binom(7, R(8, 10), 6) + binom(7, R(8, 10), 7), tag='توزيع ذي الحدين: احتمال «على الأقل»'),
# [bg7.2-1] BOOK gap (not in papers 1-30): the empirical rule with the VARIANCE in X ~ N(mu, sigma^2), a decimal variance
# (sigma = root 0.64 = 0.8, not 0.64; published: all 11 empirical-rule items state sigma in words); book S2 p. 197 ex. 41
# (أكتشف الخطأ: N(6.4, 0.09), 95 % between 5.8 and 7.0, not 6.22 and 6.58); template 2023 #24 / 2024 #23 (the empirical rule,
# the interval of 95 %): steel balls with diameters N(12, 0.64) mm -> (12 - 1.6, 12 + 1.6) = (10.4, 13.6) (review: not the
# variance 0.36, the variance-as-sigma trap of f33q49 N(25, 0.36); 0.09, 0.16, 0.25, 2.25 are published or new variances
# of the lesson); options = 2x2 grid: sigma = 0.8 or the variance 0.64 used as sigma x 2 sigma (95 %) or sigma (68 %)
Q('f40q48', U7[2], 'medium',
  r"تُنتج آلة كراتٍ فولاذية تُستعمل في المحامل، ويتبع قُطر الكرة (بالمليمتر) التوزيع الطبيعي: $X\sim N(12,\,0.64)$. الفترة التي تقع فيها أقطار $95\%$ من الكرات تقريبًا هي:",
  [O(r'(10.4,\ 13.6)', Tuple(R('10.4'), R('13.6')), 'tuple', units='mm'), O(r'(10.72,\ 13.28)', Tuple(R('10.72'), R('13.28')), 'tuple', units='mm'),
   O(r'(11.2,\ 12.8)', Tuple(R('11.2'), R('12.8')), 'tuple', units='mm'), O(r'(11.36,\ 12.64)', Tuple(R('11.36'), R('12.64')), 'tuple', units='mm')],
  r"$\sigma^2=0.64 \Rightarrow \sigma=\sqrt{0.64}=0.8$ ، و $95\%$ من البيانات تقع ضمن انحرافين معياريين من الوسط" "\n"
  r"$(\mu-2\sigma,\ \mu+2\sigma)=(12-1.6,\ 12+1.6)=(10.4,\ 13.6)$",
  truth=lambda: Tuple(12 - 2*sqrt(R(64, 100)), 12 + 2*sqrt(R(64, 100))), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [n28-49] (first form f28q49: two marks, the larger z is better) the standard (z) scores of two normal distributions; published:
# which of two results is better (two marks, f28q49; two times, f11q49; four marks, f17q48; both below the means, f23q50;
# opposite directions, f33q49; the value with the same z is the code n24-48: f12q48, f16q48, f24q48, f37q50 — review: the
# first version, the physics mark with the z of 76 in maths, N(70, 16) and N(60, 36), was f24q48 with new variances); here
# another question on the object, RANKING three results: the day's maximum temperatures of three cities against each city's
# usual August temperatures, Amman 39 in N(33, 9) (z = 2), Irbid 32 in N(29, 4) (z = 1.5), Aqaba 45 in N(41, 16) (z = 1);
# template 2023s #25 / 2024 #24 (a z-score with the variance in the stem), three z as f17q48 four; options = list of orders
# from nameable slips: by z (right), by the raw temperatures (Aqaba, Amman, Irbid), by the raw distances above the means
# x - mu = 6, 4, 3 (Amman, Aqaba, Irbid), by (x - mu)/sigma^2, the variance used as sigma (Irbid 0.75, Amman 0.67, Aqaba 0.25)
IndexQ('f40q49', U7[2], 'medium',
  r"سُجّلت في أحد أيام شهر آب درجات الحرارة العظمى الآتية: $39^{\circ}\text{C}$ في عمّان، و $45^{\circ}\text{C}$ في العقبة، و $32^{\circ}\text{C}$ في إربد. إذا كانت درجات الحرارة العظمى (بالسلسيوس) في شهر آب تتبع التوزيع الطبيعي: $N(33,\,9)$ في عمّان، و $N(41,\,16)$ في العقبة، و $N(29,\,4)$ في إربد، فإنّ ترتيب المدن الثلاث من الأعلى إلى الأدنى في درجة حرارتها ذلك اليوم مقارنةً بدرجات الحرارة المعتادة فيها هو:",
  [T('عمّان ، إربد ، العقبة', ('A', 'I', 'Q')), T('العقبة ، عمّان ، إربد', ('Q', 'A', 'I')),
   T('عمّان ، العقبة ، إربد', ('A', 'Q', 'I')), T('إربد ، عمّان ، العقبة', ('I', 'A', 'Q'))],
  r"عمّان: $z=\dfrac{39-33}{\sqrt9}=2$ ، العقبة: $z=\dfrac{45-41}{\sqrt{16}}=1$ ، إربد: $z=\dfrac{32-29}{\sqrt4}=1.5$" "\n"
  r"$2>1.5>1$ ، إذن الترتيب: عمّان ، إربد ، العقبة",
  truth=lambda vals: only(vals, lambda v_: v_ == tuple(sorted(T49_40, key=lambda c_: -(T49_40[c_][0] - T49_40[c_][1])/sqrt(T49_40[c_][2])))),
  tag='التوزيع الطبيعي: المقارنة بالقيم المعيارية'),
# [N6] 2026 #49: P(-k/16 < Z < k/16) = 0.516 -> k; earlier uses: the Z form with k divided by c (f6q50, f8q50, f12q50), the X
# form P(mu - k < X < mu + k) with no context (f2q50: N(45, 16); f16q50: N(70, 100)), P(-3k < Z < 3k) (f21q50), sigma unknown
# (f25q50), the two tails given (f35q48); here the X form in a CONTEXT with the probability as a PERCENTAGE of the cables whose
# lengths lie within k cm of the mean: N(200, 25), 2P(Z < k/5) - 1 = 0.8064 -> P(Z < k/5) = 0.9032, k/5 = 1.3, k = 6.5 cm
# (review: the first version's 0.7698, z = 1.2, was u7e4q8's and n6q29's, z = 1.2 also f35q48's; the only table item of this
# half, the table in the stem); options = the model's list: sigma z (right), sigma times the neighbouring entry 1.4 (7), the
# percentage looked up directly (0.8064: the closest entry below 0.8051, z = 0.86, 4.3), sigma/z (5/1.3 = 3.85)
Q('f40q50', U7[2], 'medium',
  r"تقطع آلة أسلاكًا كهربائية، ويتبع طول السلك (بالسنتيمتر) التوزيع الطبيعي: $X\sim N(200,\,25)$. إذا كانت أطوال $80.64\%$ من الأسلاك تقع بين $(200-k)$ و $(200+k)$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:" + ztable(*ZS40),
  [D('6.5', 'cm'), D('7', 'cm'), D('4.3', 'cm'), D('3.85', 'cm')],
  r"$\sigma=5$: $P\left(-\frac{k}{5}<Z<\frac{k}{5}\right)=2P\left(Z<\frac{k}{5}\right)-1=0.8064 \Rightarrow P\left(Z<\frac{k}{5}\right)=0.9032$" "\n"
  r"من الجدول $\dfrac{k}{5}=1.3$ ، إذن $k=5\times1.3=6.5\ \text{cm}$",
  truth=lambda: sqrt(25)*zclosest((1 + R(8064, 10000))/2, ZS40), tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
]
