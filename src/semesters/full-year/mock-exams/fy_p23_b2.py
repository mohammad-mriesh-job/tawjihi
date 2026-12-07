"""Full-year mock paper 23, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from u6_helpers import iso_box, ijk
from fy_helpers import *

PTS45_23 = {'A': V(2, -1, 3), 'B': V(4, 1, 2), 'C': V(5, -1, 0)}                 # item 45: the right angle is at B


def right_vertex23(P_):
    """the vertex of triangle ABC whose two side vectors (both starting at it) have a zero dot product, else 'none'"""
    hits = [v_ for v_ in 'ABC' if (lambda o1, o2: (P_[o1] - P_[v_]).dot(P_[o2] - P_[v_]))(*[w_ for w_ in 'ABC' if w_ != v_]) == 0]
    return hits[0] if len(hits) == 1 else 'none'


B23_2 = [
# ---------------- unit 6
# [v14a] 2026 #41: cuboid in the ministry's drawing, vertex B given -> the midpoint of a segment joining two vertices; here the face diagonal DG of
# the BACK face x = 0, both ends on the axes (D on z, G on y), so the midpoint has x = 0 (published segments: AF (the model), AC, BE, CF, GA, AF
# asked the other way, the centre of the box (u6e4q4); vectors AG, EC, AF; lengths FD, DE); a new box 6 x 10 x 8; options = one vertex misread
# each time, as u6e4q4: D read as A (the midpoint of AG, the centre of the box), D read as C (CG), G read as C (DC)
Q('f23q38', U6[1], 'easy',
  r"في متوازي المستطيلات الآتي، إذا كانت إحداثيات الرأس $B$ هي: $(6,\,10,\,8)$ ، فإنّ إحداثيات نقطة منتصف $\overline{DG}$ هي:",
  [pt_opt(0, 5, 4), pt_opt(3, 5, 4), pt_opt(0, 10, 4), pt_opt(0, 5, 8)],
  r"من الشكل: $D(0,\,0,\,8)$ على المحور $z$ ، و $G(0,\,10,\,0)$ على المحور $y$" "\n"
  r"منتصف $\overline{DG}$: $\left(\dfrac{0+0}{2},\ \dfrac{0+10}{2},\ \dfrac{8+0}{2}\right)=(0,\,5,\,4)$",
  truth=T3((V(0, 0, 8) + V(0, 10, 0))/2), figure=figure('f23q38', iso_box(6, 10, 8), 3.4, 3.4),
  tag='المتجهات من شكل ثلاثي الأبعاد'),
# [v2a] 2026 #42: collinear points, here the three POINTS given (as in the stem of 2026 #39-40) and the unknown in the MIDDLE
# point B, so AB carries the unknown and AC is known (published: AB and AC given with the unknown in AB (f4q38, f26q40) or in
# AC (f3q40, f18q39); the unknown in the third point K or M of a shared stem (f1q39, f14q39)); AC = 3 AB; options as the
# model: the right value (-1), the constant moved with the wrong sign (-5), the ratio forgotten (AC = AB: -7), the first
# component of AB written 2 - a (5)
Q('f23q39', U6[1], 'medium',
  r"إذا كانت النقاط: $A(2,\,-1,\,3)$ ، $B(a,\,1,\,1)$ ، $C(-7,\,5,\,-3)$ تقع على استقامة واحدة، فإنّ قيمة الثابت $a$ هي:",
  [O('-1', -1), O('-5', -5), O('-7', -7), O('5', 5)],
  r"$\overrightarrow{AB}=\langle a-2,\,2,\,-2\rangle$ ، $\overrightarrow{AC}=\langle -9,\,6,\,-6\rangle$ ، و $\overrightarrow{AC}=k\,\overrightarrow{AB}$: من المركبة الثانية $6=2k \Rightarrow k=3$ (ومن الثالثة $-6=3(-2)$ ✔)" "\n"
  r"$-9=3(a-2) \Rightarrow a-2=-3 \Rightarrow a=-1$",
  truth=lambda: solve(list((V(a, 1, 1) - V(2, -1, 3)).cross(V(-7, 5, -3) - V(2, -1, 3))), a)[a], tag='النقاط على استقامة واحدة'),
# [v5] 2025s #15 / 2026r #17: the displacement vector with a double negative; published: from M to N, from D to E (no context),
# a balloon A -> B, a submarine rising (context), all asking the displacement from the two points; here the other question:
# the displacement and the END point given, the START point asked (A = B - AB), a new context (a crane on a building site
# moves a load to B(2, -1, 5), AB = <-3, 4, 6> in metres); options = 2x2 grid: the displacement subtracted from B (right) or
# added x the double negative in x right (2 - (-3) = 5) or slipped (2 - 3 = -1; in B + AB: 2 + 3 = 5)
Q('f23q40', U6[1], 'easy',
  r"نقلت رافعة في موقع بناء حمولةً من النقطة $A$ إلى النقطة $B(2,\,-1,\,5)$ ، فكان متجه إزاحة الحمولة $\overrightarrow{AB}=\langle -3,\,4,\,6\rangle$ (المسافات بالأمتار). إحداثيات النقطة $A$ هي:",
  [pt_opt(5, -5, -1), pt_opt(-1, -5, -1), pt_opt(-1, 3, 11), pt_opt(5, 3, 11)],
  r"$\overrightarrow{AB}=B-A \Rightarrow A=B-\overrightarrow{AB}$" "\n"
  r"$A=\big(2-(-3),\ -1-4,\ 5-6\big)=(5,\,-5,\,-1)$",
  truth=T3(V(2, -1, 5) - V(-3, 4, 6)), tag='المتجهات: متجه الإزاحة'),
# [v1c] 2025s #13: the midpoint with unknowns in both ends; published: a + b with A(2a, 5, b), B(-2, -1, a) (f5q38) and with
# A(-3, 4, 2a), B(a, -8, b) (f13q38), b alone, the midpoint's own k; here the unknowns cross over (b is A's y and B's x,
# a is A's x and B's z), each one comes at once from one coordinate (y: b - 4 = -6, z: 1 + a = 4, x confirms), and the point
# B itself is asked; options = 2x2 grid as the published siblings: the midpoint values doubled or not (b - 4 = -3, 1 + a = 2:
# B(1, -4, 1)) x the sign slip when moving -4 (b = -6 - 4 = -10; with the halves: b = -3 - 4 = -7)
Q('f23q41', U6[1], 'medium',
  r"إذا كانت النقطة $M(2,\,-3,\,2)$ منتصف القطعة المستقيمة $\overline{AB}$ ، حيث: $A(2a,\,b,\,1)$ ، $B(b,\,-4,\,a)$ ، فإنّ إحداثيات النقطة $B$ هي:",
  [pt_opt(-2, -4, 3), pt_opt(1, -4, 1), pt_opt(-10, -4, 3), pt_opt(-7, -4, 1)],
  r"من $y$: $\dfrac{b+(-4)}{2}=-3 \Rightarrow b-4=-6 \Rightarrow b=-2$ ، ومن $z$: $\dfrac{1+a}{2}=2 \Rightarrow a=3$" "\n"
  r"تحقّق من $x$: $\dfrac{2(3)+(-2)}{2}=2$ ✔ ، إذن $B(b,\,-4,\,a)=(-2,\,-4,\,3)$",
  truth=lambda: (lambda s_: T3(V(s_[b], -4, s_[a])))(
      solve(list((V(2*a, b, 1) + V(b, -4, a))/2 - V(2, -3, 2)), [a, b], dict=True)[0]),
  tag='المتجهات: منتصف قطعة مستقيمة'),
# [L8] E (expected; essays: the point of intersection of two lines), template 2024 #19 (one coordinate equation gives the
# parameter at once); published: l2 with a zero z-component (f10q43), l1 with a zero x-component (f18q43); here l2 is
# parallel to the z-axis (direction <0, 0, 1>: x = 1 and y = 1 all along it), so x on l1 gives t = 2 at once and y confirms
# it; options = 2x2 grid as the published siblings: t = 2 or the sign slip t = -2 x put in l1 (right) or in l2 as its
# parameter
Q('f23q42', U6[2], 'medium',
  r"نقطة تقاطع المستقيمين: $l_1:\ \vec{\mathbf{r}}=\langle 5,\,-1,\,2\rangle+t\langle -2,\,1,\,3\rangle$ ، $l_2:\ \vec{\mathbf{r}}=\langle 1,\,1,\,-4\rangle+s\langle 0,\,0,\,1\rangle$ هي:",
  [pt_opt(1, 1, 8), pt_opt(1, 1, -2), pt_opt(9, -3, -4), pt_opt(1, 1, -6)],
  r"على $l_2$: $x=1$ و $y=1$ دائمًا. من $x$ في $l_1$: $5-2t=1 \Rightarrow t=2$ ، ومن $y$ للتحقّق: $-1+2=1$ ✔" "\n"
  r"نعوّض $t=2$ في $l_1$: $(5-4,\ -1+2,\ 2+6)=(1,\,1,\,8)$ ، وهي على $l_2$ عند $s=12$",
  truth=lambda: (lambda s_: T3(V(5, -1, 2) + s_[t]*V(-2, 1, 3)))(
      solve(list(V(5, -1, 2) + t*V(-2, 1, 3) - V(1, 1, -4) - s*V(0, 0, 1)), [t, s], dict=True)[0]),
  tag='نقطة تقاطع مستقيمين'),
# [n23-43] NEW (not in papers 1-10; another form in f20q42): the point of a line at a given distance from the line's own point (|t d| = 9 with
# |d| = 3, t > 0); source: the 2008 book, lines in space (a point of a line at a given distance); template 2024 #18 / 2026r
# #14 (a vector of a given magnitude along v): AP = t d with |AP| = 9 -> t = 3; options = 2x2 grid: t = 3 or -3 (the
# condition t > 0 ignored) x the length of d used (t = 3) or forgotten (t = 9)
Q('f23q43', U6[2], 'medium',
  r"إذا كانت النقطة $P$ تقع على المستقيم: $\vec{\mathbf{r}}=\langle 1,\,2,\,-3\rangle+t\langle 2,\,-1,\,2\rangle$ عند قيمة موجبة للوسيط $t$ ، وكان بُعدها عن النقطة $A(1,\,2,\,-3)$ يساوي $9$ وحدات، فإنّ إحداثيات النقطة $P$ هي:",
  [pt_opt(7, -1, 3), pt_opt(-5, 5, -9), pt_opt(19, -7, 15), pt_opt(-17, 11, -21)],
  r"$\overrightarrow{AP}=t\langle 2,\,-1,\,2\rangle$ ، و $|\overrightarrow{AP}|=|t|\sqrt{4+1+4}=3|t|=9 \Rightarrow |t|=3$ ، و $t>0$ ، إذن $t=3$" "\n"
  r"$P=(1+6,\ 2-3,\ -3+6)=(7,\,-1,\,3)$",
  truth=lambda: (lambda t_: T3(V(1, 2, -3) + t_*V(2, -1, 2)))(
      [r_ for r_ in solve((t*V(2, -1, 2)).dot(t*V(2, -1, 2)) - 81, t) if r_ > 0][0]),
  tag='نقطة على مستقيم على بعد معلوم'),
# [D11] E (expected: the foot of the perpendicular from a point to a line, essays 2023-2025), template 2026r #20 (P not on l
# and F the foot of the perpendicular); published: t (f1q45) and the foot F (f14q45) from a point P with the general point
# PF handed over; here the other configuration, the foot from the ORIGIN (the point of the line nearest to O: OF = r(t)
# itself, so no subtraction): (r0 + t d) . d = -9 + 9t = 0 -> t = 1; options = F at the t of each slip, 2x2 grid: the sign
# of t x d . d (9) or |d| (3) as the coefficient of t (-9 + 3t = 0: t = 3)
Q('f23q44', U6[3], 'medium',
  r"إذا كانت $F$ مسقط العمود المرسوم من نقطة الأصل $O$ على المستقيم: $\vec{\mathbf{r}}=\langle -3,\,4,\,1\rangle+t\langle 1,\,-2,\,2\rangle$ ، فإنّ إحداثيات النقطة $F$ هي:",
  [pt_opt(-2, 2, 3), pt_opt(-4, 6, -1), pt_opt(0, -2, 7), pt_opt(-6, 10, -5)],
  r"$F$ على المستقيم: $\overrightarrow{OF}=\langle -3+t,\ 4-2t,\ 1+2t\rangle$ ، وهو عمودي على اتجاه المستقيم:" "\n"
  r"$\overrightarrow{OF}\cdot\langle 1,\,-2,\,2\rangle=(-3+t)-2(4-2t)+2(1+2t)=9t-9=0 \Rightarrow t=1$ ، إذن $F(-2,\,2,\,3)$",
  truth=lambda: (lambda t_: T3(V(-3, 4, 1) + t_*V(1, -2, 2)))(
      solve((V(-3, 4, 1) + t*V(1, -2, 2)).dot(V(1, -2, 2)), t)[0]),
  tag='مسقط العمود من نقطة على مستقيم'),
# [n23-45] NEW (not in papers 1-10; another form in f11q44): which vertex of a triangle given by its three vertices holds the right angle (the two
# side vectors that START at a vertex, one dot product per vertex); source: the 2008 book, the dot product (perpendicular
# vectors in a triangle) and the essays of 2023-2025; template 2026 #45 (the right angle not stated, found from a zero dot
# product): A(2, -1, 3), B(4, 1, 2), C(5, -1, 0), BA . BC = 0; options = the statements: at B (right), at A and at C (the
# zero product AB . BC read as the angle at the first or the last letter), not right-angled (the position vectors
# multiplied instead of the side vectors: OA . OB = 13, OA . OC = 11, OB . OC = 19)
IndexQ('f23q45', U6[3], 'medium',
  r"إذا كانت: $A(2,\,-1,\,3)$ ، $B(4,\,1,\,2)$ ، $C(5,\,-1,\,0)$ رؤوس المثلث $ABC$ ، فإنّ المثلث $ABC$:",
  [T('قائم الزاوية في الرأس $B$', 'B'), T('قائم الزاوية في الرأس $A$', 'A'), T('قائم الزاوية في الرأس $C$', 'C'),
   T('ليس قائم الزاوية', 'none')],
  r"الزاوية عند الرأس $B$ بين $\overrightarrow{BA}=\langle -2,\,-2,\,1\rangle$ و $\overrightarrow{BC}=\langle 1,\,-2,\,-2\rangle$: $\overrightarrow{BA}\cdot\overrightarrow{BC}=-2+4-2=0$" "\n"
  r"وعند $A$: $\overrightarrow{AB}\cdot\overrightarrow{AC}=\langle 2,2,-1\rangle\cdot\langle 3,0,-3\rangle=9\ne0$ ، وعند $C$: $\overrightarrow{CA}\cdot\overrightarrow{CB}=\langle -3,0,3\rangle\cdot\langle -1,2,2\rangle=9\ne0$ ، إذن المثلث قائم الزاوية في $B$",
  truth=lambda vals: only(vals, lambda v_: v_ == right_vertex23(PTS45_23)),
  tag='تحديد الزاوية القائمة في مثلث من رؤوسه'),
# ---------------- unit 7
# [G3] 2023s #23: E(X) of a geometric variable read from a context; published: parking spaces p = 1/4 (f8q46), an angler
# p = 1/5 (f14q46), Geo(0.125) given (u7e7q6); here p given as a small percentage (4 %: electric cars passing a traffic
# light), so E(X) = 25 is large and the failures-before-the-first-success trap q/p = 24 sits next to it; options = the
# model's list: 1/p, q/p (the cars before the first electric one), p, 1/q
Q('f23q46', U7[1], 'easy',
  r"تراقب سلمى السيارات التي تمرّ أمام إشارة ضوئية واحدة تلو الأخرى، وتتوقّف عند مرور أوّل سيارة كهربائية. إذا كانت نسبة السيارات الكهربائية بين السيارات المارّة $4\%$ ، فإنّ التوقّع لعدد السيارات التي تراقبها سلمى حتى مرور أوّل سيارة كهربائية (بما فيها تلك السيارة) هو:",
  [O('25', 25), O('24', 24), O(r'\frac{1}{25}', R(1, 25)), O(r'\frac{25}{24}', R(25, 24))],
  r"$X$: عدد السيارات حتى أوّل سيارة كهربائية، $X\sim Geo(0.04)$" "\n"
  r"$E(X)=\dfrac{1}{p}=\dfrac{1}{0.04}=25$",
  truth=1/R(4, 100), tag='التوزيع الهندسي: التوقع والاحتمال'),
# [n23-47] NEW (not in papers 1-10, which asked only the geometric version twice; another form in f13q47): which experiment is BINOMIAL; source:
# the 2008 book (the conditions of a binomial experiment: a fixed number of independent trials, two outcomes, a constant
# probability of success, X counts the successes) and u7e7q3's idea (its options are not reused); template 2025 #21 (which
# experiment is geometric); options = one experiment per broken condition: draws WITH replacement counting red balls
# (right), the same draws WITHOUT replacement (dependent trials), draws until the first red ball (geometric: no fixed
# number of trials), a die thrown 5 times recording the SUM (X does not count successes)
IndexQ('f23q47', U7[1], 'easy',
  r"كيس فيه $4$ كرات حمراء و $6$ كرات زرقاء متماثلة. إحدى التجارب الآتية تُمثّل تجربة احتمالية ذات حدّين:",
  [T('سحب $5$ كرات من الكيس واحدة تلو الأخرى مع الإرجاع، ثم تسجيل عدد الكرات الحمراء المسحوبة', 'bin'),
   T('سحب $5$ كرات من الكيس واحدة تلو الأخرى دون إرجاع، ثم تسجيل عدد الكرات الحمراء المسحوبة', 'norep'),
   T('سحب كرات من الكيس واحدة تلو الأخرى مع الإرجاع، ثم التوقّف عند سحب أوّل كرة حمراء', 'geo'),
   T('إلقاء حجر نرد منتظم $5$ مرّات، ثم تسجيل مجموع الأعداد الظاهرة', 'sum')],
  r"تجربة ذات الحدّين: عدد **ثابت** من المحاولات المستقلّة، لكلّ منها نتيجتان (نجاح أو فشل) واحتمال النجاح ثابت، والمتغيّر يعدّ مرّات النجاح." "\n"
  r"السحب مع الإرجاع $5$ مرّات: محاولات مستقلّة احتمال النجاح في كلّ منها $\dfrac{4}{10}$ ، و $X$ عدد الكرات الحمراء، إذن $X\sim B(5,\,0.4)$",
  truth=lambda vals: only(vals, lambda v_: v_ == 'bin'), tag='تمييز تجربة ذات الحدين'),
# [N3] 2025 #24 / 2025s #24 / 2026r #24: symmetry of the normal curve without a table; published asks: a tail from the other
# tail (f4q49, f19q48), the interval from a tail (f3q48, f15q49; u7e4q12), P(X < mu + c) from the lower tail (f5q49),
# P(X > mu - c) (f20q48); here the reverse of the interval form: P(mu - c < X < mu + c) = 0.64 given -> one tail
# P(X > mu + c) = (1 - 0.64)/2 = 0.18, a new context (the burning times of candles, N(36, sigma^2) in hours); options = (1 - b)/2,
# 1 - b (both tails), b/2 (half the interval), (1 + b)/2 (P(X < 40), the complement of the tail)
Q('f23q48', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(36,\,\sigma^2)$ على مدّة احتراق الشموع (بالساعات) التي ينتجها أحد المصانع. إذا كان: $P(32<X<40)=0.64$ ، فإنّ $P(X>40)$ هو:",
  [D('0.18'), D('0.36'), D('0.32'), D('0.82')],
  r"$32=36-4$ و $40=36+4$ متماثلتان حول الوسط $36$ ، فالمساحة خارج الفترة $1-0.64=0.36$ مقسومة بالتساوي على الطرفين" "\n"
  r"$P(X>40)=\dfrac{0.36}{2}=0.18$",
  truth=lambda: (lambda s_: R(str(round(float(1 - (1 + erf((40 - 36)/(s_*sqrt(2))))/2), 4))))(4/(sqrt(2)*erfinv(R(64, 100)))),
  tag='التوزيع الطبيعي: التماثل'),
# [n29-48] (first form f29q48: P(X < a) = P(X > b) -> mu = (a + b)/2) the mean from the symmetry of the normal curve; here
# the COMPLEMENT form P(X < 15) = 1 - P(X < 27): the right side must first be read as the upper tail P(X > 27) (f29q48 gives
# the two tails directly); a new context, the masses of passengers' suitcases on a flight, N(mu, 9) (sigma given and not
# needed); template 2025 #24 / 2026r #24 (symmetry without a table); options = the grid of f29q48: the sum or the difference
# of 15 and 27 x halved or not (21, 42, 6, 12)
Q('f23q49', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(\mu,\,9)$ على كتل حقائب المسافرين (بالكيلوغرام) على إحدى الرحلات الجوية. إذا كان: $P(X<15)=1-P(X<27)$ ، فإنّ قيمة $\mu$ هي:",
  [O('21', 21), O('42', 42), O('6', 6), O('12', 12)],
  r"$1-P(X<27)=P(X>27)$ ، إذن $P(X<15)=P(X>27)$: مساحتان متساويتان على يسار $15$ وعلى يمين $27$" "\n"
  r"المنحنى متماثل حول $\mu$ ، فـ $\mu$ في منتصف المسافة بينهما: $\mu=\dfrac{15+27}{2}=21$",
  truth=lambda: (lambda m_: nsimplify(round(nsolve(1 - (1 + erf((27 - m_)/(3*sqrt(2))))/2 - (1 + erf((15 - m_)/(3*sqrt(2))))/2, m_, 20), 8)))(Symbol('m')),
  tag='التوزيع الطبيعي: إيجاد الوسط الحسابي'),
# [n28-49] (first form f28q49: two marks above their means) comparing two results from two normal distributions by their
# z-scores; here BOTH results BELOW their means, so both z are negative and the better one is the nearer to 0, and two athletes
# in two throwing events (higher is better; the marks of one student are f28q49's and f24's): a javelin throw of 50 m in N(58, 100)
# (z = -0.8) and a discus throw of 42 m in N(47, 16) (z = -1.25); template 2023s #25 / 2024 #24 (a z-score with the variance in
# the stem); options = the grid of f28q49: the athlete with the larger z or with the smaller raw distance below the mean (5 < 8:
# the discus thrower) x z computed with sigma or with the variance sigma^2
IndexQ('f23q50', U7[2], 'medium',
  r"في بطولة لألعاب القوى، رمى عمر الرمح مسافة $50\ \text{m}$ ، ورمى زيد القرص مسافة $42\ \text{m}$. إذا كانت مسافات متسابقي رمي الرمح تتبع التوزيع الطبيعي $N(58,\,100)$ ، ومسافات متسابقي رمي القرص تتبع التوزيع الطبيعي $N(47,\,16)$ ، فإنّ المتسابق الذي كان أداؤه أفضل مقارنةً بمتسابقي مسابقته، وقيمته المعيارية، هما:",
  [T(r'عمر ، $z=-0.8$', ('omar', -R(4, 5))), T(r'عمر ، $z=-0.08$', ('omar', -R(2, 25))),
   T(r'زيد ، $z=-1.25$', ('zaid', -R(5, 4))), T(r'زيد ، $z=-0.3125$', ('zaid', -R(5, 16)))],
  r"الرمح: $\sigma=\sqrt{100}=10$ ، $z=\dfrac{50-58}{10}=-0.8$ ؛ القرص: $\sigma=\sqrt{16}=4$ ، $z=\dfrac{42-47}{4}=-1.25$" "\n"
  r"$-0.8>-1.25$ (أقرب إلى الوسط بوحدات الانحراف المعياري) ، إذن أداء عمر أفضل، وقيمته المعيارية $z=-0.8$",
  truth=lambda vals: (lambda zo_, zz_: only(vals, lambda v_: v_ == (('omar', zo_) if zo_ > zz_ else ('zaid', zz_))))(
      (50 - 58)/sqrt(100), (42 - 47)/sqrt(16)),
  tag='التوزيع الطبيعي: المقارنة بالقيم المعيارية'),
]
