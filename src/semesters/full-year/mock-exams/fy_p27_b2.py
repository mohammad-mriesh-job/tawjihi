"""Full-year mock paper 27, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20
uses, written with a ministry template and no harder than the ministry items of its lesson."""
from s2_helpers import *
from u6_helpers import poly_fig, iso_box, pt_opt, on_line, par
from u7_helpers import emp_fig, emp, geo, ztable, zclosest
from fy_helpers import *

kq27 = Symbol('k')
mu27 = Symbol('mu', positive=True)
B40_27 = (4, 6, 3)                                       # item 40: the vertex B opposite O
PG39_27 = {'K': (0.0, 0.0), 'L': (3.4, 0.0), 'M': (4.4, 1.8), 'N': (1.0, 1.8)}
PG41_27 = {'A': (0, 0), 'B': (4, 0), 'C': (5, 2), 'D': (1, 2)}   # item 41: parallelogram ABCD (C = B + D - A)
a41_27, b41_27, c41_27 = (Matrix(PG41_27['B']) - Matrix(PG41_27['A']), Matrix(PG41_27['D']) - Matrix(PG41_27['A']),
                          Matrix(PG41_27['C']) - Matrix(PG41_27['A']))          # a = AB, b = AD, c = AC
MU48_27, SG48_27 = {'A': 12, 'B': 12, 'C': 16}, {'A': 1, 'B': 2, 'C': 1}      # item 48: leaf lengths (cm); A, B one mean, A, C one spread


def eq_pair27(d_):
    """item 48: the two curves (letters) whose parameter in d_ is the same"""
    ks_ = sorted(d_)
    return [p_ + q_ for i_, p_ in enumerate(ks_) for q_ in ks_[i_ + 1:] if d_[p_] == d_[q_]][0]


def fig_curves27(fig, ax):
    """item 48: three normal curves on one axis, no numbers (A and B peak over the same point, B wider and lower; C as tall as A, to the right)"""
    xs = np.linspace(5, 21, 600)
    for nm, col, lx, ly in (('A', '#1f5fbf', -1.85, 0.9), ('B', '#d04a1a', -2.5, 0.42), ('C', '#2e8b57', 1.25, 0.9)):
        m_, s_ = MU48_27[nm], SG48_27[nm]
        ys = np.exp(-(xs - m_)**2/(2*s_**2))/(s_*np.sqrt(2*np.pi))
        ax.plot(xs, ys, color=col, lw=1.8)
        top = 1/(s_*np.sqrt(2*np.pi))
        ax.plot([m_, m_], [0, top], color=col, lw=0.9, ls='--')
        ax.text(m_ + lx*s_, ly*top, f'${nm}$', fontsize=13, color=col)
    ax.axhline(0, color='black', lw=0.8)
    ax.set_xticks([]); ax.set_yticks([])
    for side in ('top', 'right', 'left', 'bottom'):
        ax.spines[side].set_visible(False)
    ax.text(20.6, -0.03, '$x$', fontsize=12)
    ax.set_xlim(5, 21); ax.set_ylim(-0.01, 0.44)

B27_2 = [
# ---------------- unit 6
# [v1d] 2024s #14: the magnitude of the position vector of a midpoint (options 3 root 2, 2 root 3, 2 root 6, 6 root 2);
# published: the ends given as points C, D (f9q38: 3 root 5) and G, H (f20q38: 5 root 3); here the ends given as position
# vectors with i, j, k and an integer answer, |OM| = 7; options = 2x2 grid: the sum (the midpoint) or the difference
# (half of AB) x halved or not
Q('f27q38', U6[1], 'easy',
  r"إذا كان: $\overrightarrow{OA}=7\hat{i}-5\hat{j}+4\hat{k}$ ، $\overrightarrow{OB}=-3\hat{i}-7\hat{j}+2\hat{k}$ ، وكانت $M$ نقطة منتصف $\overline{AB}$ ، فإنّ مقدار متجه الموقع للنقطة $M$ هو:",
  [O('7', 7), O('14', 14), O(r'3\sqrt{3}', 3*sqrt(3)), O(r'6\sqrt{3}', 6*sqrt(3))],
  r"$M=\left(\dfrac{7-3}{2},\ \dfrac{-5-7}{2},\ \dfrac{4+2}{2}\right)=(2,\,-6,\,3)$ ، و $|\overrightarrow{OM}|=\sqrt{4+36+9}=\sqrt{49}=7$",
  truth=((V(7, -5, 4) + V(-3, -7, 2))/2).norm(), tag='المتجهات: منتصف قطعة مستقيمة'),
# [v7b] 2025 #17: square ABCD from three vertices (figure, no coordinates) -> D = A + C - B; published: D of a square
# (n8q19), D of a parallelogram from A, B, C (f8q41), B of a rectangle (f20q41), C from AD = BC (f19q41, another code);
# here the FIRST vertex K of the parallelogram KLMN from L, M, N (KL = NM: K = L + N - M), new letters; options = the
# three parallelograms the three points complete (L + N - M right, L + M - N from KL = MN, M + N - L with K read
# opposite L) and the right one with the double negative of z slipped (1 + 3 - (-2) taken as 2)
Q('f27q39', U6[1], 'medium',
  r"إذا كان الشكل الآتي يُمثّل متوازي الأضلاع $KLMN$ الذي فيه: $L(2,\,-3,\,1)$ ، $M(5,\,1,\,-2)$ ، $N(-1,\,4,\,3)$ ، فإنّ متجه الموقع للرأس $K$ هو:",
  [vec_opt(-4, 0, 6), vec_opt(8, -6, -4), vec_opt(2, 8, 0), vec_opt(-4, 0, 2)],
  r"في متوازي الأضلاع $KLMN$: $\overrightarrow{KL}=\overrightarrow{NM}=M-N=\langle 6,\,-3,\,-5\rangle$" "\n"
  r"$K=L-\overrightarrow{KL}=\langle 2-6,\ -3+3,\ 1+5\rangle=\langle -4,\,0,\,6\rangle$",
  truth=T3(V(2, -3, 1) + V(-1, 4, 3) - V(5, 1, -2)),
  figure=figure('f27q39', poly_fig(PG39_27, [('K', 'L'), ('L', 'M'), ('M', 'N'), ('N', 'K')], [],
                                   {'K': (-0.3, -0.25), 'L': (0.08, -0.25), 'M': (0.08, 0.04), 'N': (-0.3, 0.04)}), 3.4, 2.0),
  tag='متوازي الأضلاع في الفضاء'),
# [v14b] 2023 #14: the coordinates of one labelled vertex read from the ministry's drawing; published: the vertex above the
# x-axis end of a cube (the model), the one above the y-axis end (n10q19) and the top front vertex (f10q42) of a cuboid
# with its edge lengths written on the edges; here no lengths on the figure: the far vertex
# B(4, 6, 3) is given (the ministry's drawing of 2026 #41) and C, the top vertex in the yz plane, is asked: (0, 6, 3);
# options = other readings: A(4, 0, 3) (the x and y edges confused), G(0, 6, 0) (the height lost), (0, 3, 6) (y and z swapped)
Q('f27q40', U6[1], 'easy',
  r"في الشكل الآتي متوازي مستطيلات أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. إذا كانت إحداثيات الرأس $B$ هي $(4,\,6,\,3)$ ، فإنّ إحداثيات الرأس $C$ هي:",
  [pt_opt(0, 6, 3), pt_opt(4, 0, 3), pt_opt(0, 6, 0), pt_opt(0, 3, 6)],
  r"الرأس $B$ يقابل نقطة الأصل، فأطوال الأحرف: $OE=4$ (على المحور $x$) ، $OG=6$ (على المحور $y$) ، $OD=3$ (على المحور $z$)" "\n"
  r"الرأس $C$ يقع فوق الرأس $G(0,\,6,\,0)$ بارتفاع $3$ ، في المستوى $yz$ ، إذن $C(0,\,6,\,3)$",
  truth=(lambda b_: Tuple(0, b_[1], b_[2]))(B40_27),
  figure=figure('f27q40', iso_box(*B40_27), 3.4, 3.2), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [v13] 2023s #16: arrows around a figure -> which geometric relation is right; here a PARALLELOGRAM ABCD with a and b on two adjacent sides
# leaving the same corner A and c on the diagonal from A: the parallelogram rule c = a + b, no head-to-tail path drawn (published: three arrows in
# a closed loop (n6q21), two paths between the same two corners of a quadrilateral (f10q41), three arrows head to tail and the direct fourth
# (f15q39)); options = the right relation, the relations of the OTHER diagonal (a - b and b - a: DB and BD taken for AC), and the three arrows
# taken as a closed loop (a + b + c = 0); values: lhs - rhs from the drawing's coordinates
IndexQ('f27q41', U6[1], 'medium',
  r"معتمدًا على الشكل الآتي، حيث $ABCD$ متوازي أضلاع، أيّ من الآتية يُمثّل علاقة صحيحة بين المتجهات $\vec{\mathbf{a}},\ \vec{\mathbf{b}},\ \vec{\mathbf{c}}$ ؟",
  [T(r"$\vec{\mathbf{c}}=\vec{\mathbf{a}}+\vec{\mathbf{b}}$", T3(c41_27 - a41_27 - b41_27)),
   T(r"$\vec{\mathbf{c}}=\vec{\mathbf{a}}-\vec{\mathbf{b}}$", T3(c41_27 - a41_27 + b41_27)),
   T(r"$\vec{\mathbf{c}}=\vec{\mathbf{b}}-\vec{\mathbf{a}}$", T3(c41_27 - b41_27 + a41_27)),
   T(r"$\vec{\mathbf{a}}+\vec{\mathbf{b}}+\vec{\mathbf{c}}=\vec{\mathbf{0}}$", T3(a41_27 + b41_27 + c41_27))],
  r"$\vec{\mathbf{a}}=\overrightarrow{AB}$ و $\vec{\mathbf{b}}=\overrightarrow{AD}$ ضلعان متجاوران يبدآن من الرأس $A$ ، و $\vec{\mathbf{c}}=\overrightarrow{AC}$ القطر الخارج من $A$" "\n"
  r"$\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AB}+\overrightarrow{AD}$ (لأنّ $\overrightarrow{BC}=\overrightarrow{AD}$) ، إذن $\vec{\mathbf{c}}=\vec{\mathbf{a}}+\vec{\mathbf{b}}$",
  truth=lambda vals: only(vals, lambda r_: all(c_ == 0 for c_ in r_)),
  figure=figure('f27q41', poly_fig(PG41_27, [('B', 'C'), ('D', 'C')],
                                   [('A', 'B', r'$\vec{\mathbf{a}}$', (0.0, -0.4)), ('A', 'D', r'$\vec{\mathbf{b}}$', (-0.45, 0.0)),
                                    ('A', 'C', r'$\vec{\mathbf{c}}$', (-0.15, 0.2))],
                                   {'A': (-0.3, -0.3), 'B': (0.08, -0.3), 'C': (0.1, 0.05), 'D': (-0.25, 0.08)}), 3.6, 2.2),
  tag='المتجهات: الجمع الهندسي من الشكل'),
# [L6] 2026r #20: the distance from P to a line when the foot F is given (the model hands F over); published: P a point
# off the line with integer (7, 11) or surd answers (f7q43, f9q43, f12q43, f15q43); here P is the ORIGIN and the line is
# written out, F(2, 1, -2) -> |OF| = 3; options = |OF|, |OF|^2 (the root forgotten), |OA| (the line's own point A taken as
# the nearest one: 3 root 3), |AF| (the segment on the line: 3 root 2)
Q('f27q42', U6[2], 'medium',
  r"إذا كانت النقطة $F(2,\,1,\,-2)$ مسقط العمود من نقطة الأصل $O$ على المستقيم $l$: $\vec{\mathbf{r}}=\langle -1,\,1,\,-5\rangle+t\langle 1,\,0,\,1\rangle$ ، فإنّ أقصر مسافة بين نقطة الأصل والمستقيم $l$ (بوحدات الطول) هي:",
  [O('3', 3), O('9', 9), O(r'3\sqrt{3}', 3*sqrt(3)), O(r'3\sqrt{2}', 3*sqrt(2))],
  r"أقصر مسافة هي طول العمود $\overline{OF}$: $\overrightarrow{OF}=\langle 2,\,1,\,-2\rangle$ ، و $|\overrightarrow{OF}|=\sqrt{4+1+4}=\sqrt9=3$",
  truth=lambda: (lambda a_, d_: (a_ - (a_.dot(d_)/d_.dot(d_))*d_).norm())(V(-1, 1, -5), V(1, 0, 1)),
  tag='بعد نقطة عن مستقيم'),
# [L1] 2026 #38: the line through 2i - k parallel to 3i - 5j + 2k (a position vector with a missing component); published: one
# missing component, i, j or k (f4q42, f5q43, f9q42, f13q43, f14q43, f15q42), also with a zero component in v; here the
# position vector has TWO missing components, 3k (the point lies on the z-axis), v = -4i + 3j + k; options = the model's grid: point and
# direction swapped x the 3 put in the right slot or in the first one (<3, 0, 0>)
IndexQ('f27q43', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المتجه: $-4\hat{i}+3\hat{j}+\hat{k}$ ، ويمرّ بالنقطة $A$ التي متجه موقعها: $3\hat{k}$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [line_opt((0, 0, 3), (-4, 3, 1)), line_opt((-4, 3, 1), (0, 0, 3)), line_opt((3, 0, 0), (-4, 3, 1)), line_opt((-4, 3, 1), (3, 0, 0))],
  r"متجه موقع النقطة: $3\hat{k}=\langle 0,\,0,\,3\rangle$ (المركبتان المفقودتان صفران)، ومتجه الاتجاه $\langle -4,\,3,\,1\rangle$" "\n"
  r"$\vec{\mathbf{r}}=\langle 0,\,0,\,3\rangle+t\langle -4,\,3,\,1\rangle$",
  truth=lambda vals: only(vals, lambda ln: on_line((0, 0, 3), ln) and par(ln[1], (-4, 3, 1))),
  tag='معادلة المستقيم في الفضاء'),
# [n27-44] NEW (not in papers 1-10; another form in f13q44): the values of k that make the angle between u and v obtuse (u . v < 0, an inequality);
# source: the 2008 book (the sign of the dot product and the kind of the angle); template 2023 #19 (u . v linear in the
# unknown) with the sign of 2023 #20: 2k - 14 < 0 -> k < 7 (u is never parallel to v); options = 2x2 grid: the inequality
# of the obtuse angle (< 0) or of the acute one (> 0) x the -14 moved with its sign or slipped (k < -7)
IndexQ('f27q44', U6[3], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle k,\,3,\,-2\rangle$ ، $\vec{\mathbf{v}}=\langle 2,\,-4,\,1\rangle$ ، فإنّ قِيَم الثابت $k$ التي تجعل الزاوية بين المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ منفرجة هي:",
  [T(r'$k<7$', Interval.open(-oo, 7)), T(r'$k>7$', Interval.open(7, oo)), T(r'$k<-7$', Interval.open(-oo, -7)), T(r'$k>-7$', Interval.open(-7, oo))],
  r"تكون الزاوية بين متجهين غير متوازيين منفرجة إذا كان ضربهما القياسي سالبًا:" "\n"
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=2k-12-2=2k-14<0 \Rightarrow 2k<14 \Rightarrow k<7$",
  truth=lambda vals: only(vals, lambda S_: S_ == solveset(V(kq27, 3, -2).dot(V(2, -4, 1)) < 0, kq27, S.Reals)),
  tag='الزاوية بين متجهين: إيجاد ثابت'),
# [D4] 2026 #43: three points, two side vectors given -> a dot product (MN . MP from MN and PN); published arrangements: the
# model's (f2q44, f15q44), QP and RP -> QP . QR (f3q44), AB and CB into B (f9q44), RS and TS -> RS . RT (f13q45); here the
# two given vectors both LEAVE A and the product is asked at B: BA . BC with BC = AC - AB; options = +- pairs of two slips:
# BA or AB (the sign) x BC = AC - AB or BC taken as AB + AC (|AB|^2 - AB . AC = 11 or -|AB|^2 - AB . AC = -17)
Q('f27q45', U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{AB}=\langle 2,\,3,\,-1\rangle$ ، $\overrightarrow{AC}=\langle 4,\,-1,\,2\rangle$ ، فإنّ $\overrightarrow{BA}\cdot\overrightarrow{BC}$ يساوي:",
  [O('11', 11), O('-11', -11), O('-17', -17), O('17', 17)],
  r"$\overrightarrow{BA}=-\overrightarrow{AB}=\langle -2,\,-3,\,1\rangle$ ، و $\overrightarrow{BC}=\overrightarrow{BA}+\overrightarrow{AC}=\overrightarrow{AC}-\overrightarrow{AB}=\langle 2,\,-4,\,3\rangle$" "\n"
  r"$\overrightarrow{BA}\cdot\overrightarrow{BC}=(-2)(2)+(-3)(-4)+(1)(3)=-4+12+3=11$",
  truth=(-V(2, 3, -1)).dot(V(4, -1, 2) - V(2, 3, -1)), tag='الضرب القياسي ومتجهات بين نقاط'),
# ---------------- unit 7
# [G5] 2025 #21: which experiment is geometric, asked the other way round: which one is NOT; three experiments repeated until the first success
# with a constant probability (random digits until the first 7, a message resent until it is delivered, a vending machine that gives a prize at
# random) and one whose probability of success changes (pupils chosen without replacement from a class of 20 until the first with glasses)
# (published: "which IS geometric" with a fixed number of trials, a draw without replacement and a second success as the wrong ones: passers-by
# until blood group O (f3q46), two dice until a double (f19q46)); options = the three geometric experiments and the one without replacement
IndexQ('f27q46', U7[1], 'easy',
  r"إحدى التجارب الآتية لا تُمثّل تجربة احتمالية هندسية:",
  [T('اختيار طلبة واحدًا تلو الآخر دون إرجاع من صفّ فيه $20$ طالبًا، منهم $5$ طلبة يلبسون نظّارات، ثم التوقّف عند اختيار أوّل طالب يلبس نظّارة', 'norep'),
   T('توليد أرقام عشوائية من $0$ إلى $9$ بالحاسوب رقمًا تلو الآخر، ثم التوقّف عند ظهور الرقم $7$ أوّل مرّة', 'geo_digits'),
   T('إرسال رسالة عبر شبكة ضعيفة مرّة تلو الأخرى، احتمال وصولها في كلّ مرّة $0.6$ ، ثم التوقّف عند أوّل مرّة تصل فيها الرسالة', 'geo_message'),
   T('شراء علب عصير واحدة تلو الأخرى من آلة بيع تمنح جائزة عشوائيًّا مع كلّ علبة باحتمال $0.15$ ، ثم التوقّف عند الحصول على أوّل جائزة', 'geo_prize')],
  r"التجربة الهندسية: محاولات مستقلّة متكرّرة باحتمال نجاح ثابت، **وتتوقّف عند أوّل نجاح**." "\n"
  r"الأرقام العشوائية والرسالة والآلة: محاولات مستقلّة باحتمال ثابت ($\frac{1}{10}$ ، $0.6$ ، $0.15$) حتى أوّل نجاح؛ أمّا الاختيار دون إرجاع فيغيّر احتمال النجاح من اختيار إلى آخر ($\frac{5}{20}$ ثم $\frac{5}{19}$ ...) ، فليس تجربة هندسية.",
  truth=lambda vals: only(vals, lambda v_: not v_.startswith('geo')), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [n27-47] NEW (not in papers 1-10; another form in f12q47): n and p read from the given formula of a binomial distribution, P(X = x) =
# C(12, x)(1/4)^x(3/4)^(12 - x) -> E(X) = np = 3; source: the 2008 book (the binomial probability function); template
# 2024s #22 (the mean or the variance of a given B(n, p); options the model's list): E = np, nq (p and 1 - p swapped),
# Var = npq, sigma
Q('f27q47', U7[1], 'easy',
  r"إذا كان $X$ متغيّرًا عشوائيًّا ذا حدّين، وكان: $P(X=x)=\binom{12}{x}\left(\dfrac{1}{4}\right)^{x}\left(\dfrac{3}{4}\right)^{12-x}$ ، حيث $x=0,\,1,\,2,\,\dots,\,12$ ، فإنّ التوقّع للمتغيّر العشوائي $X$ هو:",
  [O('3', 3), O('9', 9), O(r'\frac{9}{4}', R(9, 4)), O(r'\frac{3}{2}', R(3, 2))],
  r"صيغة توزيع ذي الحدين $P(X=x)=\binom{n}{x}p^{x}(1-p)^{n-x}$ ، فمن الصيغة المعطاة: $n=12$ ، $p=\dfrac14$" "\n"
  r"$E(X)=np=12\times\dfrac14=3$",
  truth=sum(x_*binomial(12, x_)*R(1, 4)**x_*R(3, 4)**(12 - x_) for x_ in range(13)),
  tag='توزيع ذي الحدين: التوقع والتباين'),
# [n21-48] (first form f21q48: two normal curves on one axis, mu > or < and sigma > or <) normal curves drawn on one axis -> compare the means and the
# standard deviations (the mean is where the curve peaks, the standard deviation its spread: the wider curve is the lower one); source: as f21q48 (the
# 2008 book, the effect of mu and sigma on the normal curve); template 2024s #24 / 2026r #23 (an item read from drawn normal curves) with «أيُّ الآتية صحيحة»: here
# THREE curves, the leaf lengths of three kinds of trees, and EQUAL parameters are asked: A and B peak over the same point (one mean, B wider and lower),
# C is as tall as A further right (one spread) (f21q48: two curves and inequalities; f13q49: one mean; f19q48: the reverse ask with four panels);
# options = 2x2 grid: the equal spread read from the equal heights (A, C, right) or from the common peak line (A, B) x the equal mean read from the
# common peak line (A, B, right) or from the equal heights (A, C)
IndexQ('f27q48', U7[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيات التوزيع الطبيعي لأطوال أوراق ثلاثة أنواع من الأشجار $A$ و $B$ و $C$ (بالسنتيمتر)، حيث: $X_A\sim N(\mu_A,\,\sigma_A^2)$ ، $X_B\sim N(\mu_B,\,\sigma_B^2)$ ، $X_C\sim N(\mu_C,\,\sigma_C^2)$. أيُّ الآتية صحيحة؟",
  [T(r'$\sigma_A=\sigma_C$ ، $\mu_A=\mu_B$', ('AC', 'AB')), T(r'$\sigma_A=\sigma_B$ ، $\mu_A=\mu_C$', ('AB', 'AC')),
   T(r'$\sigma_A=\sigma_B$ ، $\mu_A=\mu_B$', ('AB', 'AB')), T(r'$\sigma_A=\sigma_C$ ، $\mu_A=\mu_C$', ('AC', 'AC'))],
  r"الوسط هو موقع قمّة المنحنى على المحور الأفقي: قمّتا $A$ و $B$ فوق النقطة نفسها، إذن $\mu_A=\mu_B$" "\n"
  r"الانحراف المعياري يحدّد انتشار المنحنى (والمساحة تحت كلّ منحنى $1$ ، فالأعرض أقلّ ارتفاعًا): $A$ و $C$ لهما الانتشار نفسه والارتفاع نفسه، إذن $\sigma_A=\sigma_C$",
  truth=lambda vals: only(vals, lambda v_: v_ == (eq_pair27(SG48_27), eq_pair27(MU48_27))),
  figure=figure('f27q48', fig_curves27, 4.2, 2.4), tag='التوزيع الطبيعي: مقارنة منحنيين'),
# [N4] 2024s #24 / 2026r #23: a shaded area under the standard normal curve, the needed P(Z < z) value given in the stem;
# published regions: between a negative and a positive z (f2q48), the two tails (f8q48, f11q48), between two negative z
# (f13q48); new papers: between two positive z (f21q49), from a negative z to 0 (f29q49); here the ONE region to the right of
# a negative value, Z > -1.4 (= P(Z < 1.4) by symmetry); options = 2x2 grid: the whole region or only its part from 0
# (0.9192 - 0.5) x the shaded area or its complement
Q('f27q49', U7[2], 'easy',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P(Z<1.4)=0.9192$ ، فإنّ مساحة المنطقة المُظلَّلة أسفل منحنى التوزيع الطبيعي المعياري المُبيَّنة في الشكل الآتي هي:",
  [D('0.9192'), D('0.0808'), D('0.4192'), D('0.5808')],
  r"المنطقة المُظلَّلة على يمين $z=-1.4$: $P(Z>-1.4)=P(Z<1.4)=0.9192$ (بالتماثل حول الصفر)",
  truth=1 - Ph(-R(14, 10)),
  figure=figure('f27q49', bell([(-1.4, 3.6)], [-1.4]), 4.0, 2.4), tag='التوزيع الطبيعي: مساحة من الشكل'),
# [N3] 2025 #24 / 2025s #24 / 2026r #24: symmetry of the normal curve without a table; published asks: a tail from the other
# tail (f4q49, f19q48), the interval mu - c to mu + c (f3q48, f15q49), the complement side P(X > mu - c) (f5q49, f20q48);
# new papers: the tail from the middle interval (f23q48); here the HALF interval from the mean: P(X < 72) = 0.21 for
# N(75, sigma^2) -> P(75 < X < 78) = P(72 < X < 75) = 0.5 - 0.21 = 0.29 (button diameters in mm); options = 0.5 - a, 1 - a
# (the half below the mean not removed), 1 - 2a (the whole middle interval), a (the tail itself)
Q('f27q50', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(75,\,\sigma^2)$ على أقطار الأزرار التي يُنتجها أحد المصانع (بالمليمتر). إذا كان: $P(X<72)=0.21$ ، فإنّ $P(75<X<78)$ هو:",
  [D('0.29'), D('0.79'), D('0.58'), D('0.21')],
  r"$72=75-3$ و $78=75+3$ متماثلتان حول الوسط $75$ ، إذن $P(75<X<78)=P(72<X<75)$" "\n"
  r"$P(72<X<75)=P(X<75)-P(X<72)=0.5-0.21=0.29$",
  truth=lambda: (lambda s_: R(str(round(float(erf(3/(s_*sqrt(2)))/2), 4))))(3/(sqrt(2)*erfinv(R(58, 100)))),
  tag='التوزيع الطبيعي: التماثل'),
]
