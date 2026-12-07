"""Full-year mock paper 26, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] (or [n26-<item>] for an idea no item of papers 1-20 uses) and names its model: 2026 = the 2008-generation paper
(items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2 (s = supplementary); E = expected (a 2008-book skill the
ministry has not asked yet), written with a ministry template and no harder than the ministry items of its lesson."""
from s2_helpers import *
from u6_helpers import vec_opt, pt_opt, poly_fig, vopt, va, vb
from u7_helpers import emp_fig, emp, zclosest, Ph, geo
from fy_helpers import *

a_26b2, b_26b2 = Symbol('a'), Symbol('b')
p_26b2, q_26b2 = Symbol('p'), Symbol('q')
sg_26b2 = Symbol('sigma', positive=True)         # sigma in item 50
pr_26b2 = Symbol('p', positive=True)             # p of the geometric variable in item 46
mu_26b2 = Symbol('mu', positive=True)
U45_26, W45_26 = Matrix([1, 2, -1]), Matrix([2, 0, 3])       # item 45: u and v
BIN_26, GEO_26 = Symbol('Bin'), Symbol('Geo')                 # item 47: the two distributions as option values
ZS26 = (R(17, 100), R(1, 2), R(3, 2), 2)                      # the one table of items 49-50
PG41_26 = {'A': (0.0, 0.0), 'B': (4.2, 0.0), 'C': (5.4, 2.2), 'D': (1.2, 2.2), 'E': (4.6, 2.2/3), 'F': (6.45, 2.2)}


def panels26(pairs):
    """item 44: four panels (1)-(4) as u6_helpers.sign_panels, but each pair TURNED: u drawn at its own base angle b and v at b + theta
    (pairs = [(theta, b), ...] in degrees), the angle marked by an arc and its measure (a right-angle box for 90 degrees)"""
    def draw(fig, ax):
        ax.axis('off'); ax.set_aspect('equal')
        L = 1.7
        for i, (th, b_) in enumerate(pairs):
            cx, cy = (i % 2)*5.8, -(i // 2)*3.4
            a0, a1 = np.radians(b_), np.radians(b_ + th)
            for (ang_, lab) in ((a0, 'u'), (a1, 'v')):
                end = (cx + L*np.cos(ang_), cy + L*np.sin(ang_))
                ax.annotate('', xy=end, xytext=(cx, cy), arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.6))
                ax.text(cx + (L + 0.32)*np.cos(ang_), cy + (L + 0.32)*np.sin(ang_), r'$\vec{\mathbf{' + lab + '}}$',
                        fontsize=12, color='#1f5fbf', ha='center', va='center')
            if th == 90:
                s_ = 0.28
                c0, c1 = np.array([np.cos(a0), np.sin(a0)]), np.array([np.cos(a1), np.sin(a1)])
                p_ = [np.array([cx, cy]) + s_*c0, np.array([cx, cy]) + s_*(c0 + c1), np.array([cx, cy]) + s_*c1]
                ax.plot([q_[0] for q_ in p_], [q_[1] for q_ in p_], color='#d04a1a', lw=1.2)
            else:
                arc = np.linspace(a0, a1, 60)
                ax.plot(cx + 0.5*np.cos(arc), cy + 0.5*np.sin(arc), color='#d04a1a', lw=1.2)
                mid = (a0 + a1)/2
                ax.text(cx + 0.95*np.cos(mid), cy + 0.95*np.sin(mid), f'${th}^\\circ$', fontsize=11,
                        color='#d04a1a', ha='center', va='center')
            ax.plot(cx, cy, 'o', color='#222', ms=3)
            ax.text(cx, cy - 0.75, f'$({i + 1})$', fontsize=12, ha='center', va='center')
        ax.set_xlim(-2.5, 8.3); ax.set_ylim(-4.6, 2.3)
    return draw

B26_2 = [
# ---------------- unit 6
# [v12] 2023s #14: a point with one zero coordinate lies in a coordinate plane; used: which of four points lies in the yz plane (f7q41), the plane
# or axis of P(6, -3, 0) (f14q41); here the other direction, the plane given and an UNKNOWN in the coordinates: P(a + 2, 3 - a, 2a) in the xz
# plane, so its y-coordinate is zero -> a = 3; options = list of the same kind: the right value, the x-coordinate set to zero (the plane yz: -2),
# the z-coordinate set to zero (the plane xy: 0), the sign slip in 3 - a = 0 (-3)
Q('f26q38', U6[1], 'easy',
  r"إذا كانت النقطة $P(a+2,\ 3-a,\ 2a)$ تقع في المستوى $xz$ ، فإنّ قيمة $a$ هي:",
  [O('3', 3), O('-2', -2), O('0', 0), O('-3', -3)],
  r"النقاط الواقعة في المستوى $xz$ إحداثيها $y$ صفر:" "\n"
  r"$3-a=0 \Rightarrow a=3$ ، والنقطة $P(5,\,0,\,6)$",
  truth=lambda: solve(3 - a_26b2, a_26b2)[0], tag='نقطة في مستوى إحداثي'),
# [v7a] 2025s #16 / 2026r #16: equal vectors between given points -> the missing point; published: KL = LM -> the LAST
# point M = 2L - K (f4q40), LN = MS -> S = M + N - L (f19q41); here the FIRST point is the unknown one: RS = ST with S, T
# given -> R = 2S - T; options = the list of f4q40: 2S - T, 2T - S (T taken as the shared point), and their negatives (the
# vector RO written for the position vector OR)
Q('f26q39', U6[1], 'medium',
  r"إذا كانت: $S(2,\,-1,\,4)$ ، $T(5,\,3,\,-2)$ ، وكانت $R$ نقطة في الفضاء بحيث: $\overrightarrow{RS}=\overrightarrow{ST}$ ، فإنّ متجه الموقع للنقطة $R$ هو:",
  [vec_opt(-1, -5, 10), vec_opt(8, 7, -8), vec_opt(1, 5, -10), vec_opt(-8, -7, 8)],
  r"$\overrightarrow{RS}=\overrightarrow{ST} \Rightarrow S-R=T-S \Rightarrow R=2S-T$" "\n"
  r"$R=\langle 4-5,\ -2-3,\ 8-(-2)\rangle=\langle -1,\,-5,\,10\rangle$",
  truth=lambda: (lambda xs_: T3(Matrix([solve(list(V(2, -1, 4) - Matrix(xs_) - (V(5, 3, -2) - V(2, -1, 4))), xs_, dict=True)[0][s_]
                                          for s_ in xs_])))(symbols('x_ y_ z_')),
  tag='المتجهات: نقطة ومتجه موقع'),
# [v2a] 2026 #42: collinear points, AB (with the unknown) and AC given (AC = (4/3) AB, a fractional ratio); published: the
# unknown in the middle component of AB (f4q38), in the middle and the last component of AC (f3q40, f18q39), in the last
# component of PQ with PQ = -1/2 PR (f15q39); here the unknown in the FIRST component of AB with the ratio -3/2 read from the
# second and third components; options as the model: the right value (-10), the constant moved with the wrong sign (-14),
# a - 2 matched with AC's middle component (-4), the ratio forgotten (AB = AC: 10)
Q('f26q40', U6[1], 'medium',
  r"إذا كانت النقاط $A$ و $B$ و $C$ تقع على استقامة واحدة، وكان: $\overrightarrow{AB}=\langle a-2,\,-6,\,9\rangle$ ، $\overrightarrow{AC}=\langle 8,\,4,\,-6\rangle$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('-10', -10), O('-14', -14), O('-4', -4), O('10', 10)],
  r"النقاط على استقامة واحدة، إذن $\overrightarrow{AB}=k\,\overrightarrow{AC}$: من المركبة الثانية $-6=4k \Rightarrow k=-\dfrac32$ ، والثالثة للتحقّق: $-\dfrac32\times(-6)=9$ ✔" "\n"
  r"من المركبة الأولى: $a-2=-\dfrac32\times8=-12 \Rightarrow a=-10$",
  truth=lambda: solve(list(V(a_26b2 - 2, -6, 9).cross(V(8, 4, -6))), a_26b2)[a_26b2],
  tag='النقاط على استقامة واحدة'),
# [v3b] 2026r #18: parallelogram, Y on a side in a given ratio, Z on a side produced, k from the given vector YZ; published:
# k asked each time (QY = 3YR -> k = 3, f10q39; LY = 5YM -> k = 5, f12q40; EY = 4YF -> k = 4, n9q18; DE = 2EC -> k = 2,
# u6e4q6); here the other question on the same figure: both ratios given (2BE = EC on BC, DC = 4CF on DC produced; sides
# 8a and 9b, a pair no v3 item uses) and the vector EF asked, EF = EC + CF = (2/3)(9b) + (1/4)(8a); options = 2x2 grid: EC
# (2/3 of BC) or BE (1/3 of BC) taken x the direction of EC right or reversed (CE)
Q('f26q41', U6[1], 'medium',
  r"في الشكل الآتي $ABCD$ متوازي أضلاع، فيه: $\overrightarrow{AB}=8\vec{\mathbf{a}}$ ، $\overrightarrow{AD}=9\vec{\mathbf{b}}$. إذا كانت النقطة $E$ تقع على $\overline{BC}$ بحيث $2BE=EC$ ، وكانت النقطة $F$ تقع على امتداد $\overline{DC}$ بحيث $DC=4CF$ ، فإنّ $\overrightarrow{EF}$ يساوي:",
  [vopt(2*va + 6*vb), vopt(2*va - 6*vb), vopt(2*va + 3*vb), vopt(2*va - 3*vb)],
  r"$\overrightarrow{EC}=\dfrac23\overrightarrow{BC}=\dfrac23\overrightarrow{AD}=6\vec{\mathbf{b}}$ ، و $\overrightarrow{CF}=\dfrac14\overrightarrow{DC}=\dfrac14\overrightarrow{AB}=2\vec{\mathbf{a}}$" "\n"
  r"$\overrightarrow{EF}=\overrightarrow{EC}+\overrightarrow{CF}=2\vec{\mathbf{a}}+6\vec{\mathbf{b}}$",
  truth=lambda: (lambda B_, C_, D_: expand((C_ + (C_ - D_)/4) - (B_ + R(1, 3)*(C_ - B_))))(8*va, 8*va + 9*vb, 9*vb),
  figure=figure('f26q41', poly_fig(PG41_26, [('B', 'C'), ('D', 'C'), ('C', 'F')],
                                   [('A', 'B', r'$8\vec{\mathbf{a}}$', (0.0, -0.45)), ('A', 'D', r'$9\vec{\mathbf{b}}$', (-0.6, 0.0))],
                                   {'A': (-0.3, -0.22), 'B': (0.06, -0.24), 'C': (-0.05, 0.08), 'D': (-0.2, 0.06), 'E': (0.12, -0.12),
                                    'F': (0.08, 0.06)},
                                   thick=[('E', 'F')]), 3.8, 2.3),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [L3] 2025s #17 / 2024 #19: the point where a line meets a coordinate plane; published: xz with t = 2 (f1q43), xy with
# t = 2 and t = 3 (f8q43, f16q43), yz with t = 2 (f11q42); here the xz plane with a NEGATIVE parameter (y = -6 - 2t = 0,
# t = -3) and a direction with two negative components; options as f1q43, all four in the asked plane = 2x2 grid: the sign
# of t right or slipped x the product (-1)(t) in x taken with its sign or as +t
Q('f26q42', U6[2], 'medium',
  r"إحداثيات نقطة تقاطع المستقيم: $\vec{\mathbf{r}}=\langle 2,\,-6,\,1\rangle+t\langle -1,\,-2,\,3\rangle$ مع المستوى الإحداثي $xz$ هي:",
  [pt_opt(5, 0, -8), pt_opt(-1, 0, 10), pt_opt(-1, 0, -8), pt_opt(5, 0, 10)],
  r"على المستوى $xz$ يكون $y=0$: $-6-2t=0 \Rightarrow t=-3$" "\n"
  r"$x=2-(-3)=5$ ، $z=1+3(-3)=-8$ ، فنقطة التقاطع $(5,\,0,\,-8)$",
  truth=lambda: (lambda t_: T3(V(2, -6, 1) + t_*V(-1, -2, 3)))(solve(-6 - 2*t, t)[0]),
  tag='تقاطع مستقيم مع مستوى إحداثي'),
# [n26-43] NEW (not in papers 1-10; another form in f15q43): two PARALLEL lines with unknowns in the direction vector of one of them -> the
# constants (the book: parallel lines have parallel direction vectors; papers 1-20 ask the relation between two given lines,
# f2q43 / f19q43, and parallel vectors or collinear points with one unknown); source: the 2008 book, lines in space (the
# relation between two lines); template 2026 #42 (parallel vectors -> a constant, one component gives the multiple):
# <2, a, -4> = k<-1, 3, b>, k = -2 from the first components, a = -6, b = 2 -> a + b = -4; options = 2x2 grid: the
# multiple k = -2 or its sign lost (k = 2) x b from -4 = kb or from the ratio inverted (b = -4k)
Q('f26q43', U6[2], 'medium',
  r"إذا كان المستقيمان: $\vec{\mathbf{r}}_1=\langle 1,\,0,\,-2\rangle+t\langle 2,\,a,\,-4\rangle$ و $\vec{\mathbf{r}}_2=\langle 3,\,-1,\,5\rangle+s\langle -1,\,3,\,b\rangle$ متوازيين، فإنّ قيمة $a+b$ هي:",
  [O('-4', -4), O('2', 2), O('4', 4), O('-2', -2)],
  r"المستقيمان متوازيان، إذن متجها اتجاههما متوازيان: $\langle 2,\,a,\,-4\rangle=k\langle -1,\,3,\,b\rangle$" "\n"
  r"من المركبة الأولى: $2=-k \Rightarrow k=-2$ ، ثم $a=3k=-6$ ، و $-4=kb=-2b \Rightarrow b=2$" "\n"
  r"$a+b=-6+2=-4$",
  truth=lambda: (lambda s_: s_[a_26b2] + s_[b_26b2])(
      solve(list(V(2, a_26b2, -4).cross(V(-1, 3, b_26b2))), [a_26b2, b_26b2], dict=True)[0]),
  tag='توازي مستقيمين وإيجاد ثوابت'),
# [D2] 2023s #20 (its wording: the figure that best shows u, v when u . v has a given sign); used: u . v < 0 (f1q44, f14q44), u . v = 0 (f4q44,
# n7q25), u . v > 0 in the unit bank (u6e7q10: 120, 45, 90, 180), every panel with u drawn horizontally; here u . v > 0 with each pair TURNED
# (u along another direction in every panel), so the marked angle, not the direction of v, decides; the acute 75 sits beside the near-right
# obtuse 105, a right angle and 160; options = the four panels
IndexQ('f26q44', U6[3], 'easy',
  r"إذا كان: $\vec{\mathbf{u}},\ \vec{\mathbf{v}}$ متجهين غير صفريين، وكان $\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}>0$ ، فإنّ الشكل الأنسب للتعبير عن المتجهين $\vec{\mathbf{u}},\ \vec{\mathbf{v}}$ هندسيًّا من الأشكال الآتية، هو:",
  [T('الشكل (4)', 75*pi/180), T('الشكل (1)', 105*pi/180), T('الشكل (2)', 160*pi/180), T('الشكل (3)', pi/2)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=|\vec{\mathbf{u}}||\vec{\mathbf{v}}|\cos\theta$ ، فإشارته إشارة $\cos\theta$: موجبة للزاوية الحادّة فقط." "\n"
  r"في الشكل (4) الزاوية $75^\circ$ حادّة، أمّا $105^\circ$ و $160^\circ$ فجيب تمامهما سالب، و $90^\circ$ تعطي صفرًا.",
  truth=lambda vals: only(vals, lambda th: bool(cos(th) > 0)),
  figure=figure('f26q44', panels26([(105, 20), (160, 10), (90, 35), (75, -15)]), 4.4, 3.0), tag='إشارة الضرب القياسي من الشكل'),
# [n26-45] NEW (not in papers 1-10; another form in f20q44): which of four vectors is perpendicular to BOTH given vectors (two dot products, each
# must be zero; papers 1-20 ask one pair of perpendicular vectors -> a constant, D1a / D1b); source: the 2008 book, the dot
# product lesson (a vector perpendicular to two vectors); template 2023 #19 (perpendicular vectors: the dot product is zero)
# with the option form of 2025 #21 (which of the following); options = 2x2 grid: perpendicular to u or not x perpendicular
# to v or not (the right one, u only, v only, neither), all four made of the numbers 4, 5, 6
IndexQ('f26q45', U6[3], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 1,\,2,\,-1\rangle$ ، $\vec{\mathbf{v}}=\langle 2,\,0,\,3\rangle$ ، فأيُّ المتجهات الآتية يُعامد كلًّا من المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$؟",
  [vec_opt(6, -5, -4), vec_opt(-4, 5, 6), vec_opt(6, 5, -4), vec_opt(-6, 5, -4)],
  r"المتجه يُعامد المتجهين إذا كان ضربه القياسي في كلٍّ منهما صفرًا:" "\n"
  r"$\langle 6,\,-5,\,-4\rangle\cdot\langle 1,\,2,\,-1\rangle=6-10+4=0$ ✔ ، و $\langle 6,\,-5,\,-4\rangle\cdot\langle 2,\,0,\,3\rangle=12+0-12=0$ ✔",
  truth=lambda vals: only(vals, lambda w_: Matrix(list(w_)).dot(U45_26) == 0 and Matrix(list(w_)).dot(W45_26) == 0),
  tag='متجه يعامد متجهين معلومين'),
# ---------------- unit 7
# [G4] 2026 #46: a ratio of two geometric probabilities -> E(X); published: two and three apart (4 and 7, 5 and 7, 2 and
# 4, 5 and 8; p asked from 6 and 4, 6 and 3), 1 - p in {5/6, 4/5, 6/7, 7/8, 3/5, 3/4}; here ONE apart, P(X = 4)/P(X = 5)
# = 1/(1 - p) = 9/8 (no root to take), 1 - p = 8/9; options = the model's list: 1/p, p, 1 - p, 1/(1 - p) (the given ratio)
Q('f26q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $\dfrac{P(X=4)}{P(X=5)}=\dfrac{9}{8}$ ، فإنّ التوقّع للمتغيّر العشوائي $X$ هو:",
  [O('9', 9), O(r'\frac{1}{9}', R(1, 9)), O(r'\frac{8}{9}', R(8, 9)), O(r'\frac{9}{8}', R(9, 8))],
  r"$\dfrac{P(X=4)}{P(X=5)}=\dfrac{(1-p)^3\,p}{(1-p)^4\,p}=\dfrac{1}{1-p}=\dfrac98 \Rightarrow 1-p=\dfrac89 \Rightarrow p=\dfrac19$" "\n"
  r"$E(X)=\dfrac1p=9$",
  truth=lambda: 1/[s_ for s_ in solve(geo(pr_26b2, 4)/geo(pr_26b2, 5) - R(9, 8), pr_26b2) if 0 < s_ < 1][0],
  tag='التوزيع الهندسي: نسبة احتمالين والتوقع'),
# [n26-47] NEW (not in papers 1-10; another form in f17q47): the distribution of X with its parameters from a context (a fixed number n of
# independent trials, X = the number of successes -> B(n, p)); papers 1-20 ask which experiment is geometric (f3q46,
# f19q46) and probabilities of a named distribution; source: the 2008 book, unit 7 lesson 1 (writing X ~ B(n, p) and
# X ~ Geo(p) from a context); template 2025 #21 (which experiment is geometric); options = 2x2 grid: binomial or geometric
# x the probability of success p = 0.3 or 1 - p = 0.7
Q('f26q47', U7[1], 'easy',
  r"إذا كانت نسبة الذين يستعملون وسائل النقل العام في تنقّلاتهم اليومية من سكّان إحدى المدن $30\%$ ، واختير $12$ شخصًا من سكّان المدينة عشوائيًّا، وكان المتغيّر العشوائي $X$ يدلّ على عدد الذين يستعملون وسائل النقل العام منهم، فإنّ توزيع المتغيّر العشوائي $X$ هو:",
  [T(r'$X\sim B(12,\,0.3)$', Tuple(BIN_26, 12, R(3, 10))), T(r'$X\sim B(12,\,0.7)$', Tuple(BIN_26, 12, R(7, 10))),
   T(r'$X\sim Geo(0.3)$', Tuple(GEO_26, R(3, 10))), T(r'$X\sim Geo(0.7)$', Tuple(GEO_26, R(7, 10)))],
  r"عدد المحاولات ثابت ($n=12$ شخصًا)، والمحاولات مستقلة، ولكلٍّ منها نتيجتان، واحتمال النجاح (استعمال النقل العام) ثابت $p=0.3$ ، و $X$ يعدّ النجاحات" "\n"
  r"إذن $X\sim B(12,\,0.3)$",
  truth=lambda: (lambda n_, p_: Tuple(BIN_26, n_, p_))(12, R(30, 100)),
  tag='تحديد توزيع المتغير العشوائي ومعلمتيه'),
# [N2] 2023s #24 / 2024 #23: the empirical rule with the curve figure and the note; published forms: percentages and counts
# in bands, sigma from the 95 % and the 68 % interval, the value above which 16 % lie or below which 97.5 % lie; here the
# MEAN from a percentage and sigma (sugar bags, sigma = 15 g, 2.5 % lighter than 970 g -> mu - 2 sigma = 970); options =
# 2x2 grid: the side of the mean (mu - 2 sigma or mu + 2 sigma) x two sigmas or one (2.5 % read as 16 %)
Q('f26q48', U7[2], 'easy',
  r"تتوزّع كتل أكياس السكّر التي يُعبّئها أحد المصانع توزيعًا طبيعيًّا انحرافه المعياري $15\ \text{g}$. إذا كانت كتل $2.5\%$ من الأكياس أقلّ من $970\ \text{g}$ ، فإنّ الوسط الحسابي لكتل الأكياس هو:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O('1000', 1000, units='g'), O('940', 940, units='g'), O('985', 985, units='g'), O('955', 955, units='g')],
  r"$2.5\%=2.35\%+0.15\%$ ، أي المساحة على يسار $\mu-2\sigma$ ، إذن $\mu-2\sigma=970$" "\n"
  r"$\mu=970+2(15)=1000\ \text{g}$",
  truth=lambda: 970 + 15*[k_ for k_ in range(1, 4) if R(1, 2) - emp(0, k_) == R(25, 1000)][0],
  figure=figure('f26q48', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N8] 2023s #25: X ~ N(mu, mu^2/4) -> P(X > 2 mu) from the table (z = 2); published: P(X > 2 mu) with the variances mu^2/4,
# 16 mu^2/25, 25 mu^2/36, P(X < mu/2) with mu^2/25, the z-score form with mu^2/4; here a symmetric INTERVAL around the mean,
# P(mu/2 < X < 3 mu/2), with the variance mu^2/9 (sigma = mu/3, z = -1.5 and 1.5); options = the model's grid: z right (1.5)
# or the factor of sigma inverted (sigma = 3 mu: z = 1/6, the entry 0.17) x the interval 2P - 1 or the table value P(Z < z)
Q('f26q49', U7[2], 'hard',
  r"إذا كان: $X\sim N\left(\mu,\,\dfrac{\mu^{2}}{9}\right)$ ، حيث $\mu>0$ ، فإنّ قيمة $P\left(\dfrac{\mu}{2}<X<\dfrac{3\mu}{2}\right)$ تساوي:",
  [D('0.8664'), D('0.9332'), D('0.1350'), D('0.5675')],
  r"$\sigma=\sqrt{\dfrac{\mu^2}{9}}=\dfrac{\mu}{3}$ ، و $z=\dfrac{\frac{3\mu}{2}-\mu}{\frac{\mu}{3}}=1.5$ ، و $z=\dfrac{\frac{\mu}{2}-\mu}{\frac{\mu}{3}}=-1.5$" "\n"
  r"$P(-1.5<Z<1.5)=2P(Z<1.5)-1=2(0.9332)-1=0.8664$",
  truth=lambda: 2*Ph(simplify((3*mu_26b2/2 - mu_26b2)/sqrt(mu_26b2**2/9))) - 1,
  lead=ztable_note([49, 50], *ZS26), group=2, tag='التوزيع الطبيعي: حساب احتمال'),
# [n22-50] NEW idea (not in papers 1-10; first form f22q50; another form in f11q50, f15q48): mu (and sigma) from two given tail percentages, two equations mu + z sigma = x;
# source: as f22q50 (the essays of 2023-2025, mu and sigma from two tails); template 2026 #50 (a percentage above a value read with the table);
# used: one value below the mean and one above (f22q50: mu; f11q50: the distribution; f15q48: the empirical rule); here BOTH values ABOVE the
# mean: car tyres, 30.85 % last more than 50000 km (z = 0.5) and 2.28 % more than 65000 km (z = 2) -> mu + 0.5 sigma = 50000, mu + 2 sigma =
# 65000 -> sigma = 10000, mu = 45000; options = 2x2 grid: the first z right (0.5) or taken negative as for a lower tail (-0.5: sigma = 6000,
# mu = 53000) x mu = x - z sigma or x + z sigma (the sign slipped when solving for mu)
Q('f26q50', U7[2], 'medium',
  r"تتوزّع المسافات التي تقطعها إطارات السيارات من أحد الأنواع قبل أن يلزم تبديلها توزيعًا طبيعيًّا. إذا كانت $30.85\%$ من الإطارات تقطع أكثر من $50000\ \text{km}$ ، و $2.28\%$ منها تقطع أكثر من $65000\ \text{km}$ ، فإنّ الوسط الحسابي للمسافات التي تقطعها الإطارات هو:",
  [O('45000', 45000, units='km'), O('53000', 53000, units='km'), O('55000', 55000, units='km'), O('47000', 47000, units='km')],
  r"$P(X>50000)=0.3085 \Rightarrow P(Z<z_1)=0.6915 \Rightarrow z_1=0.5$ ، و $P(X>65000)=0.0228 \Rightarrow P(Z<z_2)=0.9772 \Rightarrow z_2=2$" "\n"
  r"$\mu+0.5\sigma=50000$ ، $\mu+2\sigma=65000$ ، وبالطرح: $1.5\sigma=15000 \Rightarrow \sigma=10000$ ، إذن $\mu=50000-0.5(10000)=45000\ \text{km}$",
  truth=lambda: (lambda z1_, z2_: solve([mu_26b2 + z1_*sg_26b2 - 50000, mu_26b2 + z2_*sg_26b2 - 65000], [mu_26b2, sg_26b2], dict=True)[0][mu_26b2])(
      zclosest(1 - R(3085, 10000), ZS26), zclosest(1 - R(228, 10000), ZS26)),
  tag='التوزيع الطبيعي: إيجاد الوسط والانحراف'),
]
