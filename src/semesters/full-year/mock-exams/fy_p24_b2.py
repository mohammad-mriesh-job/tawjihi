"""Full-year mock paper 24, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from u6_helpers import pair_opt, poly_fig
from u7_helpers import zclosest
from fy_helpers import named_line

m24 = Symbol('m')
c24 = Symbol('c')
k24 = Symbol('k')
ZS24 = (R(1, 2), R(32, 25), R(129, 100), R(3, 2))   # the one table of items 49-50
PG38_24 = {'A': (0.0, 0.0), 'B': (3.2, 0.0), 'C': (4.2, 1.8), 'D': (1.0, 1.8), 'N': (1.05, 0.45)}   # N = A + (1/4)(C - A)

B24_2 = [
# ---------------- unit 6
# [v3d] 2025s #19: parallelogram with a, b on the sides, a point on a diagonal in a given ratio, a vector = k(...) -> k;
# published configurations: DM with M on AC (f6q41), CM with M on DB (n8q22), GN with N on HF (u6e5q6), AM with M on BD
# (f20q39), DM with M on AC from 2a and b; here the vector from B, the end of a, to N on the diagonal AC with AN:NC = 1:3:
# BN = -a + (1/4)(a + b) = (1/4)(b - 3a) -> k = 1/4 (the sets +-1/5, +-1/3, +-2/3 are published); options = the model's
# grid: the sign (NB taken for BN) x the reciprocal (the relation read the other way)
Q('f24q38', U6[1], 'medium',
  r"في الشكل الآتي $ABCD$ متوازي أضلاع، فيه: $\overrightarrow{AB}=\vec{\mathbf{a}}$ ، $\overrightarrow{AD}=\vec{\mathbf{b}}$. إذا كانت النقطة $N$ تقع على القطر $\overline{AC}$ بحيث $AN:NC=1:3$ ، وكان: $\overrightarrow{BN}=k(\vec{\mathbf{b}}-3\vec{\mathbf{a}})$ ، فإنّ قيمة الثابت $k$ هي:",
  [O(r'\frac{1}{4}', R(1, 4)), O(r'-\frac{1}{4}', -R(1, 4)), O('4', 4), O('-4', -4)],
  r"$\overrightarrow{AC}=\vec{\mathbf{a}}+\vec{\mathbf{b}}$ ، و $\overrightarrow{AN}=\dfrac14\overrightarrow{AC}=\dfrac14\vec{\mathbf{a}}+\dfrac14\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{BN}=\overrightarrow{BA}+\overrightarrow{AN}=-\vec{\mathbf{a}}+\dfrac14\vec{\mathbf{a}}+\dfrac14\vec{\mathbf{b}}=-\dfrac34\vec{\mathbf{a}}+\dfrac14\vec{\mathbf{b}}=\dfrac14(\vec{\mathbf{b}}-3\vec{\mathbf{a}})$",
  truth=lambda: (lambda bn_: solve(list(bn_ - k24*Matrix([-3, 1])), k24, dict=True)[0][k24])(-Matrix([1, 0]) + R(1, 4)*(Matrix([1, 0]) + Matrix([0, 1]))),
  figure=figure('f24q38', poly_fig(PG38_24, [('B', 'C'), ('D', 'C'), ('A', 'C')],
                                   [('A', 'B', r'$\vec{\mathbf{a}}$', (0.0, -0.3)), ('A', 'D', r'$\vec{\mathbf{b}}$', (-0.38, 0.0))],
                                   {'A': (-0.22, -0.22), 'B': (0.06, -0.22), 'C': (0.08, 0.04), 'D': (-0.2, 0.06), 'N': (-0.2, 0.1)},
                                   dashed=[('B', 'N')]), 3.6, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v6a] 2024 #15: v = <a, a - 1, a + 1>, |v| = sqrt 5 -> a = +-1 (a magnitude with an unknown -> its two values; published:
# |v| = sqrt 51 with a + 4 and a - 4 (f13q42), |AB| = 9 with an unknown coordinate (f4q39)); here another question on the
# magnitude: u = <1/3, c, -2/3> is a UNIT vector, |u| = 1 -> c^2 = 4/9; options = 2x2 grid: 5/9 moved to the other side with
# its sign right (c^2 = 4/9) or wrong (c^2 = 14/9) x the square root taken or forgotten
Q('f24q39', U6[1], 'medium',
  r"إذا كان المتجه: $\vec{\mathbf{u}}=\left\langle \dfrac{1}{3},\,c,\,-\dfrac{2}{3}\right\rangle$ متجه وحدة، فإنّ قيمتي الثابت $c$ هما:",
  [pair_opt(r'\pm\frac{2}{3}', -R(2, 3), R(2, 3)), pair_opt(r'\pm\frac{4}{9}', -R(4, 9), R(4, 9)),
   pair_opt(r'\pm\frac{\sqrt{14}}{3}', -sqrt(14)/3, sqrt(14)/3), pair_opt(r'\pm\frac{14}{9}', -R(14, 9), R(14, 9))],
  r"متجه الوحدة مقداره $1$: $\left(\dfrac13\right)^2+c^2+\left(-\dfrac23\right)^2=1 \Rightarrow \dfrac19+c^2+\dfrac49=1$" "\n"
  r"$c^2=1-\dfrac59=\dfrac49 \Rightarrow c=\pm\dfrac23$",
  truth=lambda: FiniteSet(*solve(Eq(V(R(1, 3), c24, -R(2, 3)).dot(V(R(1, 3), c24, -R(2, 3))), 1), c24)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [v8] 2023 #17 / 2025 #15: a point dividing a segment in a given ratio (published here: the dividing point asked, f1q41,
# f9q40, f12q41, f19q42); here another question on the same object: C on AB with AC = (1/3) AB and the END POINT B asked
# (B = A + 3 AC); options = 2x2 grid: AC = C - A or reversed (A - C) x 3 AC counted from A (right) or from C (the ratio read
# as AC : CB = 1 : 3)
Q('f24q40', U6[1], 'medium',
  r"إذا كانت: $A(2,\,-1,\,4)$ ، $C(3,\,1,\,2)$ ، وكانت النقطة $C$ تقع على $\overline{AB}$ بحيث $\overrightarrow{AC}=\dfrac{1}{3}\overrightarrow{AB}$ ، فإنّ إحداثيات النقطة $B$ هي:",
  [pt_opt(5, 5, -2), pt_opt(6, 7, -4), pt_opt(-1, -7, 10), pt_opt(0, -5, 8)],
  r"$\overrightarrow{AC}=\langle 1,\,2,\,-2\rangle$ ، و $\overrightarrow{AB}=3\overrightarrow{AC}=\langle 3,\,6,\,-6\rangle$" "\n"
  r"$B=A+\overrightarrow{AB}=(2+3,\ -1+6,\ 4-6)=(5,\,5,\,-2)$",
  truth=T3(V(2, -1, 4) + 3*(V(3, 1, 2) - V(2, -1, 4))), tag='تقسيم قطعة مستقيمة بنسبة'),
# [n24-41] NEW (not in papers 1-10; another form in f16q41): the point on a coordinate axis at equal distances from two given points; source: the
# 2008 book (the distance between two points in space: another question on the magnitude); template 2024s #15 (|PQ| = |QR|
# with an unknown coordinate -> the unknown): P(0, 0, c) on the z-axis, |PA| = |PB| -> the c^2 terms cancel, a linear
# equation; options = points on the z-axis, 2x2 grid: the brackets (4 - c), (1 - c) right or with the sign slipped
# ((4 + c), (1 + c)) x the middle terms -8c, -2c doubled or not
Q('f24q41', U6[1], 'medium',
  r"إذا كانت النقطة $P$ تقع على المحور $z$ ، وكان بُعدها عن النقطة $A(1,\,-2,\,4)$ يساوي بُعدها عن النقطة $B(2,\,-2,\,1)$ ، فإنّ إحداثيات النقطة $P$ هي:",
  [pt_opt(0, 0, 2), pt_opt(0, 0, -2), pt_opt(0, 0, 4), pt_opt(0, 0, -4)],
  r"$P(0,\,0,\,c)$: $|\overrightarrow{PA}|^2=1+4+(4-c)^2$ ، $|\overrightarrow{PB}|^2=4+4+(1-c)^2$" "\n"
  r"$5+16-8c+c^2=8+1-2c+c^2 \Rightarrow 21-8c=9-2c \Rightarrow 6c=12 \Rightarrow c=2$",
  truth=lambda: (lambda s_: Tuple(0, 0, s_[0]))(solve(Eq((V(1, -2, 4) - V(0, 0, c24)).dot(V(1, -2, 4) - V(0, 0, c24)),
                                                         (V(2, -2, 1) - V(0, 0, c24)).dot(V(2, -2, 1) - V(0, 0, c24))), c24)),
  tag='نقطة على محور متساوية البعد عن نقطتين'),
# [L9] E (expected; the book: the line through two points), template 2026 #38 (each option names its own line r, m, n, p;
# the point given by a position vector with a missing component, 2i - k): the published L9 uses give both points by
# coordinates (f4q43, f11q43); here A by its position vector 4i - 3k (the j component missing; n1q17 has 3i - 2k with a
# given direction) and B(2, 5, -1); options = 2x2 grid: the missing component read right (A(4, 0, -3)) or put in the wrong
# slot (A(4, -3, 0), as the model's grid) x the direction B - A or the position vector of B used as the direction
IndexQ('f24q42', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يمرّ بالنقطة $A$ التي متجه موقعها: $4\hat{i}-3\hat{k}$ ، وبالنقطة $B(2,\,5,\,-1)$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [named_line('r', (4, 0, -3), (-2, 5, 2)), named_line('m', (4, -3, 0), (-2, 8, -1)),
   named_line('n', (4, 0, -3), (2, 5, -1)), named_line('p', (4, -3, 0), (2, 5, -1))],
  r"$A(4,\,0,\,-3)$ (المركبة $\hat{j}$ غائبة فهي صفر) ، و $\overrightarrow{AB}=\langle 2-4,\ 5-0,\ -1+3\rangle=\langle -2,\,5,\,2\rangle$" "\n"
  r"$\vec{\mathbf{r}}=\langle 4,\,0,\,-3\rangle+t\langle -2,\,5,\,2\rangle$",
  truth=lambda vals: only(vals, lambda ln: on_line((4, 0, -3), ln) and on_line((2, 5, -1), ln)),
  tag='معادلة المستقيم في الفضاء'),
# [n24-43] NEW (not in papers 1-10; another form in f14q43): the line through a point parallel to a given LINE (the direction read from the line's
# equation, not its point); source: the 2008 book (lines in space: parallel lines have parallel direction vectors); template
# 2026 #38 (a line through a point parallel to a given vector): P(2, -3, 1) and l1: r = <4, 0, -1> + s<-1, 2, 5>;
# options = 2x2 grid: through P or through the point of l1 x the direction of l1 or its point used as the direction
IndexQ('f24q43', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يمرّ بالنقطة $P(2,\,-3,\,1)$ ، ويوازي المستقيم: $\vec{\mathbf{r}}=\langle 4,\,0,\,-1\rangle+s\langle -1,\,2,\,5\rangle$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [line_opt((2, -3, 1), (-1, 2, 5)), line_opt((2, -3, 1), (4, 0, -1)), line_opt((4, 0, -1), (-1, 2, 5)), line_opt((4, 0, -1), (2, -3, 1))],
  r"المستقيمان متوازيان، فمتجه اتجاه المستقيم المعطى $\langle -1,\,2,\,5\rangle$ متجه اتجاه للمستقيم $l$ أيضًا، والنقطة $P$ عليه" "\n"
  r"$\vec{\mathbf{r}}=\langle 2,\,-3,\,1\rangle+t\langle -1,\,2,\,5\rangle$",
  truth=lambda vals: only(vals, lambda ln: on_line((2, -3, 1), ln) and par(ln[1], (-1, 2, 5))),
  tag='معادلة مستقيم يوازي مستقيمًا معلومًا'),
# [D1b] 2026r #19: perpendicular vectors with the parameter in several components -> a quadratic (published: alpha^2 -
# 4 alpha - 12 (f10q44) and alpha^2 - 3 alpha - 10 (f12q44), one negative and one positive root); here both roots positive,
# the constant term from the middle components and the linear term from the third (u = <k, 3, -5>, v = <k, 2, k>):
# k^2 - 5k + 6 = 0 -> 2, 3; options = 2x2 grid: the right factor pair of 6 or the other pair (1, 6) x the signs of the
# roots right or reversed
Q('f24q44', U6[3], 'medium',
  r"إذا كان المتجهان: $\vec{\mathbf{u}}=\langle k,\,3,\,-5\rangle$ ، $\vec{\mathbf{v}}=\langle k,\,2,\,k\rangle$ متعامدين، فإنّ قِيَم الثابت $k$ هي:",
  [pair_opt(r'2,\ 3', 2, 3), pair_opt(r'1,\ 6', 1, 6), pair_opt(r'-2,\ -3', -2, -3), pair_opt(r'-1,\ -6', -1, -6)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=0$: $k^2+6-5k=0 \Rightarrow k^2-5k+6=0 \Rightarrow (k-2)(k-3)=0$" "\n" r"$k=2$ أو $k=3$",
  truth=lambda: FiniteSet(*solve(V(k24, 3, -5).dot(V(k24, 2, k24)), k24)), tag='التعامد وإيجاد ثوابت'),
# [D10] E (expected; the book: properties of the dot product, a . a = |a|^2), template 2026 #43 (a dot product built from
# given data): published |a - b| from a . b (f7q45) and |2a - b| (f20q45); here the reverse question, a . b from |a|, |b|
# and |a - b| (n5q24 asks the angle from |a + b|), the sides 5, 6, 7: 49 = 25 - 2 a.b + 36 -> a . b = 6; options =
# 2x2 grid: the cross term -2 a.b with its sign or with + x the 2 of the cross term kept or forgotten
Q('f24q45', U6[3], 'medium',
  r"إذا كان: $|\vec{\mathbf{a}}|=5$ ، $|\vec{\mathbf{b}}|=6$ ، $|\vec{\mathbf{a}}-\vec{\mathbf{b}}|=7$ ، فإنّ $\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}$ يساوي:",
  [O('6', 6), O('-6', -6), O('12', 12), O('-12', -12)],
  r"$|\vec{\mathbf{a}}-\vec{\mathbf{b}}|^2=|\vec{\mathbf{a}}|^2-2\,\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}+|\vec{\mathbf{b}}|^2$" "\n"
  r"$49=25-2\,\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}+36 \Rightarrow 2\,\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=12 \Rightarrow \vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=6$",
  truth=(lambda a_, b_: a_.dot(b_) if (a_ - b_).dot(a_ - b_) == 49 and a_.norm() == 5 and b_.norm() == 6 else None)(V(5, 0, 0), V(R(6, 5), 12*sqrt(6)/5, 0)),
  tag='خصائص الضرب القياسي'),
# ---------------- unit 7
# [G2] 2023 #21: P(X > k) for a geometric variable (Geo(0.6), P(X > 2) = 0.16); published: decimals in symbols (f9q46,
# Geo(0.6), P(X > 3)) and in a context (f17q46: an archer, 0.7^3), and P(X > 3) given -> E(X) (f5q46, f13q46); here a
# fraction in a new context (a student trying to open the exam-results website, p = 1/4) and "more than two attempts" =
# P(X > 2) = (3/4)^2; options = q^2, q p (P(X = 2)), 1 - q^2 (the complement P(X <= 2)), q^3 (one failure too many)
Q('f24q46', U7[1], 'easy',
  r"تحاول طالبة الدخول إلى موقع نتائج امتحان الثانوية العامة يوم إعلانها، فتكرّر المحاولة حتى تنجح أوّل مرّة. إذا كان احتمال نجاح المحاولة الواحدة $\dfrac{1}{4}$ ، فإنّ احتمال أن تحتاج الطالبة إلى أكثر من محاولتين هو:",
  [O(r'\frac{9}{16}', R(9, 16)), O(r'\frac{3}{16}', R(3, 16)), O(r'\frac{7}{16}', R(7, 16)), O(r'\frac{27}{64}', R(27, 64))],
  r"$X\sim Geo\left(\dfrac14\right)$: تحتاج إلى أكثر من محاولتين إذا فشلت المحاولتان الأوليان: $P(X>2)=\left(\dfrac34\right)^2=\dfrac{9}{16}$",
  truth=1 - sum(geo(R(1, 4), k_) for k_ in range(1, 3)), tag='التوزيع الهندسي: احتمال «أكبر من»'),
# [B2] 2023s #22 / 2024 #21: P(X = k) of a binomial variable in a short context; published: n = 3 or 4 (seeds, a guess,
# free throws, serves); here n = 5 in a new context (a driver meets a red traffic light, p = 0.3, 5 times a week, exactly
# twice: C(5, 2)(0.3)^2(0.7)^3 = 0.3087); options = 2x2 grid: the coefficient C(5, 2) kept or forgotten x the exponents
# right or swapped (= p and q swapped)
Q('f24q47', U7[1], 'easy',
  r"إذا كان احتمال أن يجد سائقٌ الإشارةَ الضوئية عند أحد التقاطعات حمراء هو $0.3$ ، ومرّ السائق بهذا التقاطع $5$ مرّات في أسبوع، فإنّ احتمال أن يجد الإشارة حمراء مرّتين فقط هو:",
  [D('0.3087'), D('0.1323'), D('0.03087'), D('0.01323')],
  r"$X\sim B(5,\,0.3)$: $P(X=2)=\binom52(0.3)^2(0.7)^3=10\times0.09\times0.343=0.3087$",
  truth=binom(5, R(3, 10), 2), tag='توزيع ذي الحدين: حساب احتمال'),
# [n24-48] NEW (not in papers 1-10; another form in f12q48, f16q48): the value with the same standard value z in a second normal distribution (comparing two
# marks); source: the 2008 book (the standard value z = (x - mu)/sigma, comparing two marks); template 2024 #24 (the standard
# value of a given x): N(70, 64) and N(60, 100), the mark 82 -> z = 1.5 -> 60 + 1.5(10) = 75; options = 2x2 grid: the
# distance from the mean scaled by the sigmas (15) or kept (12) x added to the mean of the second test (right) or of the first
Q('f24q48', U7[2], 'medium',
  r"تتبع علامات طلبة صفٍّ في امتحان الرياضيات التوزيع الطبيعي $N(70,\,64)$ ، وعلاماتهم في امتحان الفيزياء التوزيع الطبيعي $N(60,\,100)$. إذا حصلت سلمى على العلامة $82$ في الرياضيات، فإنّ العلامة في الفيزياء التي لها القيمة المعيارية $z$ نفسها هي:",
  [O('75', 75), O('72', 72), O('85', 85), O('82', 82)],
  r"في الرياضيات: $\sigma=\sqrt{64}=8$ ، و $z=\dfrac{82-70}{8}=1.5$" "\n"
  r"في الفيزياء: $\sigma=\sqrt{100}=10$ ، و $x=\mu+z\sigma=60+1.5(10)=75$",
  truth=lambda: solve(Eq((x - 60)/sqrt(100), (82 - 70)/sqrt(64)), x)[0], tag='التوزيع الطبيعي: القيمة المعيارية والمقارنة'),
# [N5] 2025 #25 / 2026r #25: x from a given probability with the table (published: P(mu < X < x) (f7q49, f17q49), P(X < x)
# above 0.5 (f9q50, f12q49), upper tails (f10q50, f11q50), all with an exact table entry; f22q48: P(x < X < mu)); here the
# cut-off value of the top 10 % in a context, read with the CLOSEST table entry as 2026 #50 does: plant heights N(42, 9),
# the tallest 10 % chosen -> P(Z < z) = 0.90, closest entry 1.28 (0.8997) -> x = 42 + 1.28(3) = 45.84; options = 2x2 grid:
# the top read as the top (+ z sigma) or as the bottom 10 % (- z sigma) x sigma = 3 or the variance 9 used
Q('f24q49', U7[2], 'medium',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(42,\,9)$ على أطوال نبتات (بالسنتيمتر) في أحد المشاتل. إذا اختيرت أطول $10\%$ من النبتات للعرض في معرض زراعي، فإنّ أقلّ طول لنبتة مختارة هو تقريبًا:",
  [D('45.84'), D('38.16'), D('53.52'), D('30.48')],
  r"$P(X>x)=0.10 \Rightarrow P\left(Z<\dfrac{x-42}{3}\right)=0.90$ ، وأقرب قيمة في الجدول $0.8997$ عند $z=1.28$" "\n"
  r"$\dfrac{x-42}{3}=1.28 \Rightarrow x=42+3.84=45.84$",
  truth=lambda: 42 + 3*zclosest(R(9, 10), ZS24),
  lead=ztable_note([49, 50], *ZS24), group=2, tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
# [N1] 2026 #48: a probability with the short table (N(105, 225), P(X < 96)); published forms: P(X < a) below the mean,
# P(X > a) on either side, P(a < X < b) across the mean, P(-a < Z < b); new papers: both bounds above or below the mean,
# two tails outside an interval; here the interval FROM THE MEAN to a value, P(mu < X < b) = P(Z < z) - 0.5, in a context
# (waiting times at a clinic, N(16, 9), P(16 < X < 20.5), z = 1.5); options = 2x2 grid: 0.5 subtracted or not (P(X < b))
# x sigma = 3 or the variance 9 used (z = 0.5)
Q('f24q50', U7[2], 'medium',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(16,\,9)$ على زمن انتظار المراجعين (بالدقائق) في إحدى العيادات. إذا اختير مراجع عشوائيًّا، فإنّ احتمال أن يكون زمن انتظاره بين $16$ دقيقة و $20.5$ دقيقة هو:",
  [D('0.4332'), D('0.9332'), D('0.1915'), D('0.6915')],
  r"$\sigma=3$ ، و $P(16<X<20.5)=P\left(0<Z<\dfrac{20.5-16}{3}\right)=P(0<Z<1.5)$" "\n"
  r"$P(0<Z<1.5)=P(Z<1.5)-P(Z<0)=0.9332-0.5=0.4332$",
  truth=lambda: Ph(R(3, 2)) - R(1, 2), tag='التوزيع الطبيعي: حساب احتمال'),
]
