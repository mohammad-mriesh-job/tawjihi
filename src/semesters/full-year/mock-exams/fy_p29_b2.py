"""Full-year mock paper 29, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from u6_helpers import ijk_opt, iso_box
from u7_helpers import ztable, zclosest
from fy_helpers import *

kq_29 = Symbol('k')
aq_29 = Symbol('a')
pq_29, qq_29 = symbols('p q')
sq_29 = Symbol('s')
sg_29 = Symbol('sigma', positive=True)                   # f29q49: the standard deviation of the second distribution
DEG29 = {'circ': 1}
A38_29, B38_29, C38_29 = V(3, 1, 1), V(1, 2, -1), V(3, 4, -2)
ZS29 = (R(1, 2), 1, R(3, 2), 2)                          # the table of item 50 (the only table item of this half)


def tri_kind29(a_, b_, c_):
    """(right-angled?, isosceles?) of the triangle with vertices a_, b_, c_, from the squared side lengths"""
    s2 = sorted([(b_ - a_).dot(b_ - a_), (c_ - b_).dot(c_ - b_), (a_ - c_).dot(a_ - c_)])
    return (s2[0] + s2[1] == s2[2], len(set(s2)) < 3)


B29_2 = [
# ---------------- unit 6
# [n29-38] NEW (not in papers 1-10; another form in f17q39): the kind of a triangle from its three vertices (the distance between two points in
# space, then the converse of Pythagoras); source: the book, u6-l1 (distance between two points: "show that the triangle is
# isosceles / right-angled"); template 2026 #45 (a triangle in space whose right angle is not stated) with the text options
# of 2025 #21; here AB = BC = 3 and AC = 3 sqrt 2 (right-angled and isosceles at B); options = 2x2 grid: the right angle
# found (9 + 9 = 18) or missed x the two equal sides found or missed
IndexQ('f29q38', U6[1], 'medium',
  r"إذا كانت النقاط: $A(3,\,1,\,1)$ ، $B(1,\,2,\,-1)$ ، $C(3,\,4,\,-2)$ رؤوس المثلث $ABC$ ، فإنّ العبارة الصحيحة التي تصف المثلث $ABC$ هي:",
  [T('قائم الزاوية ومتطابق الضلعين', (True, True)), T('قائم الزاوية ومختلف الأضلاع', (True, False)),
   T('متطابق الضلعين وليس قائم الزاوية', (False, True)), T('مختلف الأضلاع وليس قائم الزاوية', (False, False))],
  r"$AB=\sqrt{(1-3)^2+(2-1)^2+(-1-1)^2}=\sqrt{9}=3$ ، $BC=\sqrt{(3-1)^2+(4-2)^2+(-2+1)^2}=\sqrt{9}=3$" "\n"
  r"$AC=\sqrt{0^2+3^2+(-3)^2}=\sqrt{18}$ ، و $AB^2+BC^2=9+9=18=AC^2$ ، إذن المثلث قائم الزاوية في $B$ ومتطابق الضلعين",
  truth=lambda vals: only(vals, lambda v_: v_ == tri_kind29(A38_29, B38_29, C38_29)),
  tag='المسافة بين نقطتين: نوع المثلث'),
# [v14a] 2026 #41: cuboid in the ministry's drawing, vertex B given -> the midpoint of AF; published uses all give B and ask
# a midpoint (GA, AC, CF, BE), a vector (AG, AF) or a length (FD, DE); here the model asked the other way round: the
# midpoint M of AF given, the vertex B asked (A(a, 0, c), F(a, b, 0), so M = (a, b/2, c/2) and B = (2, 8, 6); a new box
# 2 x 8 x 6); options = one reading slip each time, as the published uses: M taken as the centre of the box (B = 2M), M
# taken as B itself, F read as B (the midpoint of AB: the height not doubled)
Q('f29q39', U6[1], 'medium',
  r"في متوازي المستطيلات الآتي، إذا كانت النقطة $M(2,\,4,\,3)$ نقطة منتصف $\overline{AF}$ ، فإنّ إحداثيات الرأس $B$ هي:",
  [pt_opt(2, 8, 6), pt_opt(4, 8, 6), pt_opt(2, 4, 3), pt_opt(2, 8, 3)],
  r"من الشكل: إذا كان $B(a,\,b,\,c)$ فإنّ $A(a,\,0,\,c)$ (فوق $E$) و $F(a,\,b,\,0)$ (على المستوى $xy$)" "\n"
  r"منتصف $\overline{AF}$: $\left(a,\ \dfrac b2,\ \dfrac c2\right)=(2,\,4,\,3) \Rightarrow a=2,\ b=8,\ c=6$ ، إذن $B(2,\,8,\,6)$",
  truth=lambda: (lambda s_: T3(V(s_[aq_29], s_[kq_29], s_[sq_29])))(solve(list((V(aq_29, 0, sq_29) + V(aq_29, kq_29, 0))/2 - V(2, 4, 3)), [aq_29, kq_29, sq_29], dict=True)[0]),
  figure=figure('f29q39', iso_box(2, 8, 6, marks=[('M', (2, 4, 3), (0.07, 0.03))], segs=[((2, 0, 6), (2, 8, 0))]), 3.6, 3.2),
  tag='المتجهات من شكل ثلاثي الأبعاد'),
# [v11] 2025 #16: p a - q b equals a given vector, a zero component hands one unknown over at once -> p + q; published: the
# zero in the third component of a (f5q42, f17q42); here the zero in the MIDDLE component of a, so the y-component reads
# -q(-1) = q = 2 at once, and the answer is small with negative parts (p = -1); options = 2x2 grid: the minus of -q b
# distributed over b's components or forgotten (p a + q b: q = -2) x the term 3q moved with its sign changed or not when
# solving for p
Q('f29q40', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{a}}=\langle 1,\,0,\,-3\rangle$ ، $\vec{\mathbf{b}}=\langle 3,\,-1,\,1\rangle$ ، وكان: $p\vec{\mathbf{a}}-q\vec{\mathbf{b}}=\langle -7,\,2,\,1\rangle$ ، حيث $p,\ q$ ثابتان، فإنّ قيمة $p+q$ هي:",
  [O('1', 1), O('-3', -3), O('-11', -11), O('-15', -15)],
  r"$p\vec{\mathbf{a}}-q\vec{\mathbf{b}}=\langle p-3q,\ q,\ -3p-q\rangle=\langle -7,\,2,\,1\rangle$" "\n"
  r"من المركبة الثانية: $q=2$ ، ومن الأولى: $p-6=-7 \Rightarrow p=-1$ (والثالثة $3-2=1$ ✔) ، إذن $p+q=1$",
  truth=lambda: (lambda s_: s_[pq_29] + s_[qq_29])(solve(list(pq_29*V(1, 0, -3) - qq_29*V(3, -1, 1) - V(-7, 2, 1)), [pq_29, qq_29], dict=True)[0]),
  tag='المتجهات: إيجاد معاملين'),
# [v4a] 2023 #16 / 2026r #15: a linear combination of two vectors in components; published: 3u - 2v (f7q39), 2u - v + w/2
# (f10q40), 2u - 3v with missing components (f13q41), u - 3v (f19q40), all with a positive first coefficient; here a NEGATIVE
# first coefficient and a third, -2u + (1/3)v; options = 2x2 grid: v divided by 3 or multiplied by 3 x the sign slip
# (-2)(-2) taken as -4 in the last component
Q('f29q41', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=\langle -1,\,3,\,-2\rangle$ ، $\vec{\mathbf{v}}=\langle 6,\,-3,\,9\rangle$ ، فإنّ المتجه $-2\vec{\mathbf{u}}+\dfrac{1}{3}\vec{\mathbf{v}}$ هو:",
  [vec_opt(4, -7, 7), vec_opt(20, -15, 31), vec_opt(4, -7, -1), vec_opt(20, -15, 23)],
  r"$-2\vec{\mathbf{u}}=\langle 2,\,-6,\,4\rangle$ ، و $\dfrac13\vec{\mathbf{v}}=\langle 2,\,-1,\,3\rangle$" "\n"
  r"$-2\vec{\mathbf{u}}+\dfrac13\vec{\mathbf{v}}=\langle 2+2,\ -6-1,\ 4+3\rangle=\langle 4,\,-7,\,7\rangle$",
  truth=T3(-2*V(-1, 3, -2) + V(6, -3, 9)/3), tag='العمليات على المتجهات'),
# [L5] 2023s #18: F the foot of the perpendicular from P to the line -> PF in terms of t (the first step of finding F);
# published: the line in brackets with every component present and P below the xy-plane (f6q43, f17q43); here the line
# written with i, j, k as in 2026 #38, its point 3i - k with the j-component missing, and P on the xy-plane; options = the
# model's: F - P, F + P, the constant part reversed (P - r0 + t d), P used as the line's point (P + t d)
Q('f29q42', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=(3\hat{i}-\hat{k})+t(2\hat{i}-\hat{j}+2\hat{k})$ معادلة متجهة للمستقيم $l$ ، و $P(1,\,4,\,0)$ نقطة غير واقعة عليه، وكانت النقطة $F$ مسقط العمود من النقطة $P$ على المستقيم $l$ ، فإنّ $\overrightarrow{PF}$ هو:",
  [O(r'\langle 2+2t,\,-4-t,\,-1+2t\rangle', Tuple(2 + 2*t, -4 - t, -1 + 2*t), 'vec'), O(r'\langle 4+2t,\,4-t,\,-1+2t\rangle', Tuple(4 + 2*t, 4 - t, -1 + 2*t), 'vec'),
   O(r'\langle -2+2t,\,4-t,\,1+2t\rangle', Tuple(-2 + 2*t, 4 - t, 1 + 2*t), 'vec'), O(r'\langle 1+2t,\,4-t,\,2t\rangle', Tuple(1 + 2*t, 4 - t, 2*t), 'vec')],
  r"نقطة المستقيم $(3,\,0,\,-1)$ ومتجه اتجاهه $\langle 2,\,-1,\,2\rangle$ ، و $F$ على المستقيم: $F(3+2t,\ -t,\ -1+2t)$" "\n"
  r"$\overrightarrow{PF}=F-P=\langle 3+2t-1,\ -t-4,\ -1+2t-0\rangle=\langle 2+2t,\,-4-t,\,-1+2t\rangle$",
  truth=T3(V(3, 0, -1) + t*V(2, -1, 2) - V(1, 4, 0)), tag='مسقط العمود من نقطة على مستقيم'),
# [L8] E (expected; essays: the point of intersection of two lines), template 2024 #19 (one coordinate equation gives the
# parameter at once); published: l2 with a zero z-component (f10q43), l1 with a zero x-component (f18q43); here l2 has a
# zero MIDDLE component, so y = -2 on it, and the parameter found is t of l1 (2 - 2t = -2; s = 1 on l2); options = 2x2
# grid: t = 2 or the sign slip t = -2 x put in l1 (right) or in l2 as s
Q('f29q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle -1,\,2,\,-1\rangle+t\langle 2,\,-2,\,3\rangle$ معادلة متجهة للمستقيم $l_1$ ، وكانت: $\vec{\mathbf{r}}=\langle 4,\,-2,\,3\rangle+s\langle -1,\,0,\,2\rangle$ معادلة متجهة للمستقيم $l_2$ ، وكان المستقيمان متقاطعين، فإنّ إحداثيات نقطة تقاطعهما هي:",
  [pt_opt(3, -2, 5), pt_opt(-5, 6, -7), pt_opt(2, -2, 7), pt_opt(6, -2, -1)],
  r"على $l_2$ يكون $y=-2$ دائمًا، فعند التقاطع: $2-2t=-2 \Rightarrow t=2$" "\n"
  r"النقطة على $l_1$: $(-1+4,\ 2-4,\ -1+6)=(3,\,-2,\,5)$ ، وهي على $l_2$ عند $s=1$: $(4-1,\ -2,\ 3+2)$ ✔",
  truth=lambda: (lambda s_: T3(V(-1, 2, -1) + s_[t]*V(2, -2, 3)))(solve(list(V(-1, 2, -1) + t*V(2, -2, 3) - V(4, -2, 3) - sq_29*V(-1, 0, 2)), [t, sq_29], dict=True)[0]),
  tag='نقطة تقاطع مستقيمين'),
# [D3] 2023s #19: u . c with u = AB built from two points; published: A and B given as points, c in brackets (f6q44) or with
# i, j, k (f17q44); here A and B given by their POSITION VECTORS written with i, j, k and c in brackets; options = AB or BA
# x a sign slip in one product ((-3)(-4) taken as -12), as f6q44
Q('f29q44', U6[3], 'easy',
  r"إذا كان متجها الموقع للنقطتين $A$ و $B$ هما: $\overrightarrow{OA}=4\hat{i}-\hat{j}+2\hat{k}$ ، $\overrightarrow{OB}=\hat{i}+3\hat{j}-\hat{k}$ ، وكان: $\vec{\mathbf{u}}=\overrightarrow{AB}$ ، $\vec{\mathbf{c}}=\langle 2,\,1,\,-4\rangle$ ، فإنّ $\vec{\mathbf{u}}\cdot\vec{\mathbf{c}}$ يساوي:",
  [O('10', 10), O('-10', -10), O('-14', -14), O('14', 14)],
  r"$\vec{\mathbf{u}}=\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}=\langle 1-4,\ 3+1,\ -1-2\rangle=\langle -3,\,4,\,-3\rangle$" "\n"
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{c}}=(-3)(2)+(4)(1)+(-3)(-4)=-6+4+12=10$",
  truth=(V(1, 3, -1) - V(4, -1, 2)).dot(V(2, 1, -4)), tag='الضرب القياسي ومتجهات بين نقاط'),
# [n29-45] NEW (not in papers 1-10; another form in f16q44): the angle between a vector and a coordinate axis (the positive x-axis taken as the unit
# vector i = <1, 0, 0>); source: the book, u6-l3 (the angle between two vectors; exercises on the angles a vector makes with
# the axes); template 2025 #20 (the angle from the dot product, options special angles); v = -i + j + sqrt2 k, |v| = 2,
# cos = -1/2 -> 120 degrees; options = special angles: the minus sign dropped (60), not divided by |v| (cos = -1: 180), the
# k-component used, i.e. the z-axis (cos = sqrt2/2: 45)
Q('f29q45', U6[3], 'medium',
  r"قياس الزاوية بين المتجه $\vec{\mathbf{v}}=-\hat{i}+\hat{j}+\sqrt{2}\,\hat{k}$ والاتجاه الموجب للمحور $x$ هو:",
  [O(r'120^{\circ}', 120, sym=DEG29), O(r'60^{\circ}', 60, sym=DEG29), O(r'180^{\circ}', 180, sym=DEG29), O(r'45^{\circ}', 45, sym=DEG29)],
  r"الاتجاه الموجب للمحور $x$ هو $\hat{i}=\langle 1,\,0,\,0\rangle$ ، و $|\vec{\mathbf{v}}|=\sqrt{1+1+2}=2$" "\n"
  r"$\cos\theta=\dfrac{\vec{\mathbf{v}}\cdot\hat{i}}{|\vec{\mathbf{v}}|\,|\hat{i}|}=\dfrac{-1}{2\times1}=-\dfrac12 \Rightarrow \theta=120^{\circ}$",
  truth=lambda: acos(V(-1, 1, sqrt(2)).dot(V(1, 0, 0))/V(-1, 1, sqrt(2)).norm())*180/pi, tag='الزاوية بين متجهين'),
# ---------------- unit 7
# [G2] 2023 #21: P(X > k) for a geometric variable (Geo(0.6), P(X > 2) = 0.16); published: decimals in symbols (f9q46: Geo(0.6), P(X > 3)) and in
# contexts (f17q46: an archer, 0.7^3; f24q46: a website, p = 1/4, P(X > 2)), and P(X > 3) given -> E(X) (f5q46, f13q46); here AT LEAST instead of
# more than, in a new context (throwing until a hit is f17q46 and f30q46): a cashier passes a product over a barcode scanner until it reads the code,
# p = 0.8, at least three passes, P(X >= 3) = P(X > 2) = 0.2^2 = 0.04; options = 2x2 grid: the power k - 1 (the first two passes fail) or k (>= read
# as >: 0.2^3) x the probability or its complement
Q('f29q46', U7[1], 'medium',
  r"تُمرِّر موظّفة الصندوق في أحد المتاجر منتجًا فوق الماسح الضوئي مرّةً بعد أخرى حتى يقرأ الماسح رمزه (الباركود) أوّل مرّة، والمحاولات مستقلّة واحتمال أن يقرأ الماسح الرمز في كلّ محاولة $0.8$. احتمال أن تحتاج الموظّفة إلى ثلاث محاولات على الأقل هو:",
  [D('0.04'), D('0.008'), D('0.96'), D('0.992')],
  r"$X\sim Geo(0.8)$ ، و «ثلاث محاولات على الأقل» تعني $X\ge3$ ، أي أنّ المحاولتين الأوليين فشلتا" "\n"
  r"$P(X\ge3)=P(X>2)=(1-0.8)^2=(0.2)^2=0.04$",
  truth=1 - sum(geo(R(4, 5), k_) for k_ in range(1, 3)), tag='التوزيع الهندسي: احتمال «أكبر من»'),
# [B4] 2025s #22 / 2026r #22: the mean and the spread of a binomial variable -> its parameter; published forms: Var of a
# given B (f4, f11), n from E and Var (f7q47, f12), Var from E and p (f13), p from Var (f6q47, f14), P(X = a) = P(X = b) -> p
# -> E or Var (f5q48, f18q48); here p from E and the STANDARD DEVIATION (not the variance): E = 20, sigma = 2 -> Var = 4,
# 1 - p = 0.2, p = 0.8 (n = 25); options = 2x2 grid: sigma squared or not (1 - p = 0.1) x p = 1 - (Var/E) or Var/E itself
Q('f29q47', U7[1], 'medium',
  r"إذا كان: $X\sim B(n,\,p)$ ، وكان: $E(X)=20$ ، والانحراف المعياري للمتغيّر العشوائي $X$ يساوي $2$ ، فإنّ قيمة $p$ هي:",
  [D('0.8'), D('0.2'), D('0.9'), D('0.1')],
  r"$Var(X)=2^2=4$ ، و $\dfrac{Var(X)}{E(X)}=\dfrac{np(1-p)}{np}=1-p \Rightarrow 1-p=\dfrac{4}{20}=0.2 \Rightarrow p=0.8$" "\n"
  r"(و $n=\dfrac{20}{0.8}=25$)",
  truth=lambda: (lambda s_: s_[pq_29])([s_ for s_ in solve([sq_29*pq_29 - 20, sq_29*pq_29*(1 - pq_29) - 2**2], [sq_29, pq_29], dict=True) if s_[pq_29] != 0][0]),
  tag='توزيع ذي الحدين: التوقع والتباين'),
# [n29-48] NEW (not in papers 1-10; another form in f19q50): the mean from the symmetry of the normal curve, P(X < a) = P(X > b) -> mu = (a + b)/2;
# source: the book, u7-l2 (the curve is symmetric about mu; the question asked the other way round: mu unknown, two equal
# tails given); template 2025 #24 / 2026r #24 (symmetry without a table, options built from the two numbers); daily maximum
# temperatures, P(X < 14) = P(X > 34) -> mu = 24 (sigma is given and not needed); options = 2x2 grid: the sum or the
# difference of 14 and 34 x halved or not (24, 48, 10, 20)
Q('f29q48', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(\mu,\,36)$ على درجات الحرارة العظمى اليومية (بالسلسيوس) في إحدى المدن خلال فصل الصيف. إذا كان: $P(X<14)=P(X>34)$ ، فإنّ قيمة $\mu$ هي:",
  [O('24', 24), O('48', 48), O('10', 10), O('20', 20)],
  r"منحنى التوزيع الطبيعي متماثل حول $\mu$ ، والمساحتان المتساويتان على يسار $14$ وعلى يمين $34$ متماثلتان حوله، فإنّ $\mu$ في منتصف المسافة بينهما" "\n"
  r"$\mu=\dfrac{14+34}{2}=24$",
  truth=lambda: solve((14 - Symbol('m'))/6 + (34 - Symbol('m'))/6, Symbol('m'))[0], tag='التوزيع الطبيعي: إيجاد الوسط الحسابي'),
# [n24-48] NEW (not in papers 1-10; first form f24q48; another form in f12q48, f16q48): the same standard value z in a second normal distribution; source: the 2008 book (the
# standard value z = (x - mu)/sigma, comparing two values); template 2024 #24 (the standard value of a given x); here another question on the same
# object, the VARIANCE of the second distribution from the matched value: the fuel economy of two car models, N(15, 4) and N(12, sigma^2), 19 km per
# litre -> z = 2, 18 km per litre -> sigma = 6/2 = 3, sigma^2 = 9 (published: the matched value asked, marks in f24q48); options = 2x2 grid: sigma =
# (x - mu)/z or the equation inverted (sigma = z (x - mu) = 12) x sigma^2 or sigma itself reported
Q('f29q49', U7[2], 'medium',
  r"تتبع المسافات (بالكيلومتر) التي تقطعها سيارات الطراز $A$ باستهلاك لتر واحد من الوقود التوزيع الطبيعي $N(15,\,4)$ ، وتتبع المسافات التي تقطعها سيارات الطراز $B$ باستهلاك لتر واحد التوزيع الطبيعي $N(12,\,\sigma^2)$. إذا كان للسيارة التي تقطع $19\ \text{km}$ من الطراز $A$ والسيارة التي تقطع $18\ \text{km}$ من الطراز $B$ القيمة المعيارية $z$ نفسها، فإنّ قيمة $\sigma^2$ هي:",
  [O('9', 9), O('3', 3), O('144', 144), O('12', 12)],
  r"للطراز $A$: $\sigma=\sqrt4=2$ ، و $z=\dfrac{19-15}{2}=2$" "\n"
  r"للطراز $B$: $\dfrac{18-12}{\sigma}=2 \Rightarrow \sigma=\dfrac62=3$ ، إذن $\sigma^2=9$",
  truth=lambda: solve(Eq((18 - 12)/sg_29, (19 - 15)/sqrt(4)), sg_29)[0]**2, tag='التوزيع الطبيعي: القيمة المعيارية والمقارنة'),
# [n25-48] NEW (not in papers 1-10; first form f25q48; another form in f16q49, f20q49): the expected NUMBER of individuals, N x P(...), with the normal table; source: the 2008 book
# (the normal distribution: the expected number of students / items); template 2026 #48 (a probability with the short table) and 2024 #25 (P(-a < Z < b),
# an area between a negative and a positive z); here the count BETWEEN two values on the two sides of the mean, an asymmetric interval: 2000 school bags
# N(6, 4) kg between 4 and 9 kg -> z = -1 and 1.5, P = 0.9332 - 0.1587 = 0.7745 -> 1549 (published: the upper tail in f25q48; f16q49 the lower tail,
# f20q49 a symmetric interval); the only table item of this half, so the table is in the stem; options = 2x2 grid: P(Z < -1) = 1 - 0.8413 or read
# as P(Z < 1) (0.0919: 184) x the interval or its complement (451, 1816)
Q('f29q50', U7[2], 'hard',
  r"تتبع كتل الحقائب المدرسية (بالكيلوغرام) لـ $2000$ طالب في إحدى المديريات التوزيع الطبيعي $N(6,\,4)$. العدد المتوقَّع للطلبة الذين تتراوح كتل حقائبهم بين $4\ \text{kg}$ و $9\ \text{kg}$ تقريبًا هو:" + ztable(*ZS29),
  [O('1549', 1549), O('184', 184), O('451', 451), O('1816', 1816)],
  r"$\sigma=\sqrt4=2$ ، و $z_1=\dfrac{4-6}{2}=-1$ ، $z_2=\dfrac{9-6}{2}=1.5$" "\n"
  r"$P(4<X<9)=P(-1<Z<1.5)=P(Z<1.5)-\big(1-P(Z<1)\big)=0.9332-0.1587=0.7745$" "\n"
  r"العدد المتوقَّع: $2000\times0.7745=1549$ طالبًا",
  truth=lambda: round(2000*(Ph(R(3, 2)) - Ph(-1))), tag='التوزيع الطبيعي: العدد المتوقع من الجدول'),
]
