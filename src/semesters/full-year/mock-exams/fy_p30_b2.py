"""Full-year mock paper 30, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from u6_helpers import poly_fig, pair_opt, ijk_opt, rel_opts, classify, on_line, ang
from u7_helpers import zclosest
from fy_helpers import *

kq_30 = Symbol('k')
kr_30 = Symbol('k', real=True)
aq_30 = Symbol('a')
mu30 = Symbol('mu', positive=True)
TRI38_30 = {'O': (0.0, 0.0), 'A': (1.0, 2.6), 'B': (4.6, 0.0), 'P': (3.4, 0.8667)}   # P = A + (2/3)(B - A)
A43_30, B43_30 = (1, -2, 4), (3, 1, 2)                                              # item 43: the two points of the line
ZS30 = (R(13, 10), R(14, 10), R(15, 10), R(2))                                    # the one table of items 48 and 50

B30_2 = [
# ---------------- unit 6
# [v3c] 2024s #16: triangle OAB, P on AB in a given ratio, a vector = k(...) (figure); published: PO with OA = 12a, OB = 4b,
# AP:PB = 3:1 (f8q40), OP with OA = 5a, OB = 5b, AP:PB = 1:2 (f17q41); here another vector of the same figure, PA (from P to
# the vertex A, along the side): OA = 9a, OB = 12b, AP:PB = 2:1, AP = (2/3)AB = 8b - 6a, so PA = 6a - 8b = 2(3a - 4b) -> k = 2;
# options = the model's grid: sign (AP taken for PA) x reciprocal (the ratio inverted)
Q('f30q38', U6[1], 'medium',
  r"في الشكل الآتي $OAB$ مثلث، فيه: $\overrightarrow{OA}=9\vec{\mathbf{a}}$ ، $\overrightarrow{OB}=12\vec{\mathbf{b}}$. إذا كانت النقطة $P$ تقع على $\overline{AB}$ بحيث $AP:PB=2:1$ ، وكان: $\overrightarrow{PA}=k(3\vec{\mathbf{a}}-4\vec{\mathbf{b}})$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('2', 2), O('-2', -2), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{2}', -R(1, 2))],
  r"$\overrightarrow{AB}=\overrightarrow{AO}+\overrightarrow{OB}=-9\vec{\mathbf{a}}+12\vec{\mathbf{b}}$ ، و $\overrightarrow{AP}=\dfrac23\overrightarrow{AB}=-6\vec{\mathbf{a}}+8\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{PA}=-\overrightarrow{AP}=6\vec{\mathbf{a}}-8\vec{\mathbf{b}}=2(3\vec{\mathbf{a}}-4\vec{\mathbf{b}})$ ، إذن $k=2$",
  truth=lambda: (lambda pa_: solve(list(pa_ - kq_30*Matrix([3, -4])), kq_30, dict=True)[0][kq_30])(
      Matrix([9, 0]) - (Matrix([9, 0]) + R(2, 3)*(Matrix([0, 12]) - Matrix([9, 0])))),
  figure=figure('f30q38', poly_fig(TRI38_30, [('A', 'B')],
                                   [('O', 'A', r'$9\vec{\mathbf{a}}$', (-0.78, 0.0)), ('O', 'B', r'$12\vec{\mathbf{b}}$', (-0.25, -0.45))],
                                   {'O': (-0.32, -0.24), 'A': (-0.1, 0.12), 'B': (0.1, -0.12), 'P': (0.1, 0.08)}), 3.6, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v2c] 2025 #18: v = <4, a, 6>, u = <-6, 9, b>, u || v -> a; published: always a NEGATIVE ratio (<8, -2, a> || <-12, 3, 6>,
# <3, a, -6> || <-4, 12, 8>, 3i - j + 2k || -6i + 2j + alpha k, -4i + aj + 2k || 8i + 10j - 4k); here a POSITIVE fractional
# ratio, u = <6, -4, a> = (2/3)<9, -6, 12> -> a = 8; options = the model's grid: sign (the ratio taken negative) x the ratio
# inverted (3/2 of 12 = 18)
Q('f30q39', U6[1], 'easy',
  r"إذا كان المتجه $\vec{\mathbf{u}}=\langle 6,\,-4,\,a\rangle$ يوازي المتجه $\vec{\mathbf{v}}=\langle 9,\,-6,\,12\rangle$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('8', 8), O('-8', -8), O('18', 18), O('-18', -18)],
  r"المتجهان متوازيان، فمركّباتهما متناسبة: $\dfrac{6}{9}=\dfrac{-4}{-6}=\dfrac{a}{12}=\dfrac23$" "\n"
  r"$a=\dfrac23\times12=8$",
  truth=lambda: solve(list(V(6, -4, aq_30).cross(V(9, -6, 12))), aq_30, dict=True)[0][aq_30],
  tag='توازي المتجهات وإيجاد ثابت'),
# [v4b] 2025s #14: a combination in i, j, k with a vanishing component; published: 2u - v with the k component vanishing
# (f5q40), a - 3b with the i component vanishing (f11q38), both with one coefficient 1; here 4u - 3v (both coefficients
# greater than 1) with the j component vanishing (4(3) - 3(4) = 0) and a double negative in i (4 - (-6) = 10); options = the
# published grid: the order (4u - 3v or 3v - 4u) x the vanishing component kept as 0 or written 12 + 12 = 24
Q('f30q40', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=\hat{i}+3\hat{j}-2\hat{k}$ ، $\vec{\mathbf{v}}=-2\hat{i}+4\hat{j}+\hat{k}$ ، فإنّ $4\vec{\mathbf{u}}-3\vec{\mathbf{v}}$ هو:",
  [ijk_opt(10, 0, -11), ijk_opt(-10, 0, 11), ijk_opt(10, 24, -11), ijk_opt(-10, -24, 11)],
  r"$4\vec{\mathbf{u}}=4\hat{i}+12\hat{j}-8\hat{k}$ ، $3\vec{\mathbf{v}}=-6\hat{i}+12\hat{j}+3\hat{k}$" "\n"
  r"$4\vec{\mathbf{u}}-3\vec{\mathbf{v}}=(4+6)\hat{i}+(12-12)\hat{j}+(-8-3)\hat{k}=10\hat{i}-11\hat{k}$",
  truth=T3(4*V(1, 3, -2) - 3*V(-2, 4, 1)), tag='العمليات على المتجهات'),
# [n30-41] NEW (not in papers 1-10; another form in f12q39): the magnitude of a scalar multiple, |k v| = |k| |v| = m -> the two values of k; source:
# the 2008 book (u6-l1, properties of the magnitude); template 2024s #15 / 2024 #15 (a magnitude with an unknown, the options
# mirrored pairs): v = <4, -4, 2> (|v| = 6), |k v| = 18 -> k = +-3; options = list of +- pairs from nameable slips: 18/6
# (right), 18 divided by |v|^2 = 36 (+-1/2), 18 multiplied by |v| (+-108), |v| ignored (+-18)
Q('f30q41', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{v}}=\langle 4,\,-4,\,2\rangle$ ، وكان: $|k\vec{\mathbf{v}}|=18$ ، فإنّ قِيَم الثابت $k$ هي:",
  [pair_opt(r'-3,\ 3', -3, 3), pair_opt(r'-\frac{1}{2},\ \frac{1}{2}', -R(1, 2), R(1, 2)), pair_opt(r'-108,\ 108', -108, 108),
   pair_opt(r'-18,\ 18', -18, 18)],
  r"$|\vec{\mathbf{v}}|=\sqrt{16+16+4}=\sqrt{36}=6$ ، و $|k\vec{\mathbf{v}}|=|k|\,|\vec{\mathbf{v}}|=6|k|$" "\n"
  r"$6|k|=18 \Rightarrow |k|=3 \Rightarrow k=3$ أو $k=-3$",
  truth=lambda: FiniteSet(*solve((kr_30*V(4, -4, 2)).dot(kr_30*V(4, -4, 2)) - 18**2, kr_30)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [L7] E (expected: the relation between two lines, the book's lesson and the essays of 2023-2025), template 2024 #19;
# published: a pair that intersects (f2q43) and a parallel pair that does not meet (f19q43); here the fourth relation, two
# COINCIDENT lines written with different points and directions (<-4, -2, 2> = -2<2, 1, -1>, and the point (5, 0, 1) of the
# second line lies on the first at t = 2); options = the four relations (the book's list)
Q('f30q42', U6[2], 'medium',
  r"العلاقة بين المستقيمين: $\vec{\mathbf{r}}_1=\langle 1,\,-2,\,3\rangle+t\langle 2,\,1,\,-1\rangle$ و $\vec{\mathbf{r}}_2=\langle 5,\,0,\,1\rangle+s\langle -4,\,-2,\,2\rangle$ هي أنّهما:",
  rel_opts('coincident'),
  r"$\langle -4,\,-2,\,2\rangle=-2\langle 2,\,1,\,-1\rangle$ ، فالمستقيمان متوازيان أو منطبقان." "\n"
  r"هل النقطة $(5,\,0,\,1)$ على المستقيم الأول؟ $1+2t=5 \Rightarrow t=2$ ، و $-2+2=0$ ✔ ، و $3-2=1$ ✔ ، فهي عليه، والمستقيمان منطبقان",
  truth=classify((1, -2, 3), (2, 1, -1), (5, 0, 1), (-4, -2, 2)), tag='العلاقة بين مستقيمين'),
# [L9] E (expected; the book: the line through two points), template 2026 #38 (each option names its own line r, m, n, p);
# published: A, B with the right option through A in the direction B - A (f4q43), P, Q the same way (f11q43); here the
# right option is written the other way round, through B in the direction A - B = <-2, -3, 2>, so the student checks that
# both points lie on it; options = the line through B in the direction A - B (right), the position vectors added (A + B)
# as the direction, B's position vector as the direction through A, the point and the direction swapped (2026 #38's slip)
IndexQ('f30q43', U6[2], 'medium',
  r"إذا كانت: $A(1,\,-2,\,4)$ ، $B(3,\,1,\,2)$ ، فإنّ معادلة متجهة للمستقيم المارّ بالنقطتين $A$ و $B$ هي:",
  [named_line('r', (3, 1, 2), (-2, -3, 2)), named_line('m', (3, 1, 2), (4, -1, 6)), named_line('n', (1, -2, 4), (3, 1, 2)),
   named_line('p', (2, 3, -2), (1, -2, 4))],
  r"متجه الاتجاه $\overrightarrow{BA}=A-B=\langle 1-3,\ -2-1,\ 4-2\rangle=\langle -2,\,-3,\,2\rangle$ (أو $\overrightarrow{AB}$ ، فهما متوازيان)" "\n"
  r"والمستقيم يمرّ بالنقطة $B$: $\vec{\mathbf{r}}=\langle 3,1,2\rangle+t\langle -2,-3,2\rangle$ ، وعند $t=1$ نحصل على $A(1,\,-2,\,4)$ ✔",
  truth=lambda vals: only(vals, lambda ln: on_line(A43_30, ln) and on_line(B43_30, ln)),
  tag='معادلة المستقيم في الفضاء'),
# [D8] E (expected; the book: the angle between two vectors given by components), template 2025 #20; published: 45 degrees
# (f10q45), 2pi/3 (f5q45), 30 degrees (f16q45), 5pi/6 (f17q45); here 3pi/4 in radians (cos = -9/(3 x 3 sqrt 2) = -1/sqrt 2;
# f10q45 had 135 only as a distractor in degrees); options = 2x2 grid: the sign of the dot product kept or lost x |v| = sqrt 18
# right or read as 6 (cos = -1/2)
Q('f30q44', U6[3], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 2,\,1,\,-2\rangle$ ، $\vec{\mathbf{v}}=\langle -4,\,1,\,1\rangle$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ هو:",
  [O(r'\frac{3\pi}{4}', 3*pi/4), O(r'\frac{\pi}{4}', pi/4), O(r'\frac{2\pi}{3}', 2*pi/3), O(r'\frac{\pi}{3}', pi/3)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=-8+1-2=-9$ ، $|\vec{\mathbf{u}}|=\sqrt{4+1+4}=3$ ، $|\vec{\mathbf{v}}|=\sqrt{16+1+1}=3\sqrt2$" "\n"
  r"$\cos\theta=\dfrac{-9}{3\times3\sqrt2}=-\dfrac{1}{\sqrt2}$ ، إذن $\theta=\dfrac{3\pi}{4}$",
  truth=ang((2, 1, -2), (-4, 1, 1)), tag='الزاوية بين متجهين'),
# [n30-45] NEW (not in papers 1-10; another form in f13q45): two PERPENDICULAR LINES with an unknown in their directions -> the constant (the
# directions' dot product is 0); source: the 2008 book (u6-l3, the angle between two lines: perpendicular lines); template
# 2023 #19 (perpendicular vectors, linear in the unknown): d1 = <3, -2, k>, d2 = <2, k, -4>, 6 - 6k = 0 -> k = 1; options =
# 2x2 grid: the direction of l2 or its point (2, 1, 1) dotted with d1 (4 + k = 0) x the sign when solving
Q('f30q45', U6[3], 'medium',
  r"إذا كان المستقيمان: $\vec{\mathbf{r}}_1=\langle 2,\,0,\,-1\rangle+t\langle 3,\,-2,\,k\rangle$ و $\vec{\mathbf{r}}_2=\langle 2,\,1,\,1\rangle+s\langle 2,\,k,\,-4\rangle$ متعامدين، فإنّ قيمة الثابت $k$ هي:",
  [O('1', 1), O('-1', -1), O('-4', -4), O('4', 4)],
  r"المستقيمان متعامدان إذا تعامد متجها اتجاههما: $\langle 3,\,-2,\,k\rangle\cdot\langle 2,\,k,\,-4\rangle=0$" "\n"
  r"$6-2k-4k=0 \Rightarrow 6-6k=0 \Rightarrow k=1$",
  truth=lambda: solve(V(3, -2, kq_30).dot(V(2, kq_30, -4)), kq_30)[0], tag='التعامد وإيجاد ثوابت'),
# ---------------- unit 7
# [G6] E (expected; the book: cumulative geometric probabilities, P(X <= k) = 1 - (1 - p)^k), template 2023 #21; published:
# at most 3 calls with p = 0.2 in decimals (f20q46); here fractions and a strict inequality in words, FEWER than 4 throws
# (P(X < 4) = P(X <= 3) = 1 - (2/3)^3 = 19/27); options = 2x2 grid: the complement or not x 3 or 4 trials (< 4 read as <= 4)
Q('f30q46', U7[1], 'medium',
  r"تُلقي لاعبة كرةً نحو هدف مرّةً تلو الأخرى حتى تُصيبه أوّل مرّة. إذا كان احتمال إصابتها الهدف في كلّ رمية $\dfrac{1}{3}$ ، وكانت الرميات مستقلّة، فإنّ احتمال أن تحتاج إلى أقلّ من $4$ رميات هو:",
  [O(r'\frac{19}{27}', R(19, 27)), O(r'\frac{8}{27}', R(8, 27)), O(r'\frac{65}{81}', R(65, 81)), O(r'\frac{16}{81}', R(16, 81))],
  r"$X\sim Geo\left(\frac13\right)$ ، وأقلّ من $4$ رميات تعني $X\le3$. تحتاج إلى أكثر من $3$ رميات فقط إذا أخطأت الثلاث الأولى: $P(X>3)=\left(\frac23\right)^3=\frac{8}{27}$" "\n"
  r"$P(X<4)=P(X\le3)=1-\dfrac{8}{27}=\dfrac{19}{27}$",
  truth=sum(geo(R(1, 3), k_) for k_ in range(1, 4)), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B1] 2026 #47: quality control, 7 chips, 10 % defective, rejected when 2 or more are defective (0.1497); published and used: the event asked
# is always the one the rule names (rejected if >= 2, >= 1, >= 3; accepted if <= 1 or if >= 4 of 5 work; samples of 4, 5, 6, 7, 8, 10 items,
# 5, 10, 20, 90 %); here the rule is stated as the REJECTION (2 or more spoiled) but the ACCEPTANCE is asked, P(X <= 1), in a new context (a
# greengrocer's tomato crates) with a sample size and a rate no B1 item uses (9 tested, 15 % spoiled); options = 2x2 grid: acceptance or
# rejection (the event the rule names) x the cut-off 2 or 1 (P(X = 0) only: "2 or more" read as "1 or more")
Q('f30q47', U7[1], 'medium',
  r"يشتري تاجر خضار الطماطم في صناديق، ويفحص عيّنة عشوائية مكوّنة من $9$ حبّات من كلّ صندوق، ويرفض الصندوق إذا وُجدت في العيّنة حبّتان تالفتان فأكثر. إذا كانت نسبة حبّات الطماطم التالفة في الصناديق $15\%$ ، فإنّ احتمال قبول الصندوق هو تقريبًا:",
  [D('0.5995'), D('0.4005'), D('0.2316'), D('0.7684')],
  r"$X$ عدد الحبّات التالفة في العيّنة: $X\sim B(9,\,0.15)$ ، ويُقبَل الصندوق إذا كان $X\le1$" "\n"
  r"$P(X\le1)=(0.85)^9+\binom91(0.15)(0.85)^8\approx0.23162+0.36786=0.59948\approx0.5995$",
  truth=r4(binom(9, R(3, 20), 0) + binom(9, R(3, 20), 1)), tag='توزيع ذي الحدين: احتمال «على الأكثر»'),
# [N8] 2023s #25 / 2024 #24: sigma written in terms of mu; published: P(X > 2 mu) with the variances mu^2/4, 16 mu^2/25,
# 25 mu^2/36, P(X < mu/2) with mu^2/25 (a probability asked) and the z-score of x = 1 given -> sigma for N(mu, mu^2) (f18q50);
# here the other way round through the table (u7e2q10 has a numeric sigma): the tail P(X > 48) = 0.0228 for N(mu, mu^2/16)
# -> P(Z < z) = 0.9772, z = 2 -> (48 - mu)/(mu/4) = 2 -> mu = 32 (the table shared by items 48 and 50); options = list from
# nameable slips: the right mu, the complement not taken (z = -2: 96), the variance mu^2/16 used as sigma (16), sigma
# forgotten (48 - mu = 2: 46)
Q('f30q48', U7[2], 'hard',
  r"إذا كان: $X\sim N\left(\mu,\,\dfrac{\mu^{2}}{16}\right)$ ، حيث $\mu>0$ ، وكان: $P(X>48)=0.0228$ ، فإنّ قيمة $\mu$ هي:",
  [O('32', 32), O('96', 96), O('16', 16), O('46', 46)],
  r"$\sigma=\dfrac{\mu}{4}$ ، و $P(X<48)=1-0.0228=0.9772$ ، ومن الجدول $z=2$" "\n"
  r"$\dfrac{48-\mu}{\frac{\mu}{4}}=2 \Rightarrow 48-\mu=\dfrac{\mu}{2} \Rightarrow 48=\dfrac{3\mu}{2} \Rightarrow \mu=32$",
  truth=lambda: (lambda z_: [m_ for m_ in solve((48 - mu30)/sqrt(mu30**2/16) - z_, mu30) if m_ > 0][0])(
      zclosest(1 - R(228, 10000), ZS30)),
  lead=ztable_note([48, 50], *ZS30), group=3, tag='التوزيع الطبيعي: إيجاد الوسط الحسابي'),
# [n30-49] NEW (not in papers 1-10; another form in f14q50): standardising an interval, P(a < X < b) written as P(c < Z < d) (the step every table
# item starts with, asked on its own); source: the 2008 book (u7-l2, the standard normal variable Z = (X - mu)/sigma);
# template 2024 #25 (P(-a < Z < b), options in the model's grid): N(30, 4), P(27 < X < 34) = P(-1.5 < Z < 2); options = 2x2
# grid: divided by sigma = 2 or by the variance 4 x (x - mu) or (mu - x) (both signs reversed: P(-2 < Z < 1.5))
Q('f30q49', U7[2], 'easy',
  r"إذا كان: $X\sim N(30,\,4)$ ، فإنّ $P(27<X<34)$ تساوي:",
  [T(r'$P(-1.5<Z<2)$', '(-3/2, 2)'), T(r'$P(-0.75<Z<1)$', '(-3/4, 1)'), T(r'$P(-2<Z<1.5)$', '(-2, 3/2)'), T(r'$P(-1<Z<0.75)$', '(-1, 3/4)')],
  r"$\sigma=\sqrt{4}=2$ ، و $z_1=\dfrac{27-30}{2}=-1.5$ ، $z_2=\dfrac{34-30}{2}=2$" "\n"
  r"إذن $P(27<X<34)=P(-1.5<Z<2)$",
  truth=lambda: '(%s, %s)' % (R(27 - 30, 2), R(34 - 30, 2)), tag='التوزيع الطبيعي: حساب احتمال'),
# [N7] 2026 #50: sigma from the percentage above a value (N(3.2, sigma^2), 2 % above 4 kg, the closest table entry below, two
# decimals); published: a percentage above a value (f1q49, f17q50), below a value (f4q50, f13q50), mu instead of sigma
# (f7q50, f19q50); the other new papers take a percentage between the mean and a value; here the share above a value given
# as a COUNT out of N (40 of 500 watermelons heavier than 8.1 kg, N(6, sigma^2)) -> 8 % above -> P(Z < z) = 0.92, the closest
# entry below, 1.4 (0.9192) -> sigma = 2.1/1.4 = 1.50; options = the model's list (as f17q50): sigma = d/z, the z itself, d z, z/d
Q('f30q50', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(6,\,\sigma^2)$ على كُتل ثمار البطيخ (بالكيلوغرام) في أحد الحقول. إذا قُطفت $500$ ثمرة من الحقل، فكانت كُتل $40$ منها تزيد على $8.1\ \text{kg}$ ، فإنّ قيمة الانحراف المعياري لكُتل الثمار (مُقرَّبًا إلى أقرب منزلتين عشريتين) هي:",
  [D('1.50', 'kg'), D('1.40', 'kg'), D('2.94', 'kg'), D('0.67', 'kg')],
  r"نسبة الثمار التي تزيد كُتلها على $8.1$ هي $\dfrac{40}{500}=0.08$ ، إذن $P(X<8.1)=1-0.08=0.92$ ، وأقرب قيمة أقلّ منها في الجدول $P(Z<1.4)=0.9192$ ، إذن $z=1.4$" "\n"
  r"$\dfrac{8.1-6}{\sigma}=1.4 \Rightarrow \sigma=\dfrac{2.1}{1.4}=1.50\ \text{kg}$",
  truth=lambda: R(str(round(float(R(21, 10)/zclosest(1 - R(40, 500), ZS30)), 2))), tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
]
