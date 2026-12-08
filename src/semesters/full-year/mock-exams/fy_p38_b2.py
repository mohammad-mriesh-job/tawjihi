"""Full-year mock paper 38, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses; BOOK gap = an idea of the 2008 book
that papers 1-30 do not ask (BOOK_GAPS.md)."""
from sympy.stats import Normal as Normal38, Binomial as Binomial38, P as Pr38
from s2_helpers import *
from u6_helpers import poly_fig, pair_opt
from u7_helpers import zclosest, ztable
from fy_helpers import *

ab38 = symbols('a b')
kr_38 = Symbol('k', real=True)
pq_38 = Symbol('p', positive=True)
PG40_38 = {'O': (0.0, 0.0), 'A': (3.6, 0.0), 'B': (4.6, 1.9), 'C': (1.0, 1.9)}     # item 40: parallelogram OABC (O the origin)
A40_38, C40_38 = V(4, -2, 1), V(-1, 3, 5)                                          # item 40: the vertices A and C
BOX42_38 = (3, R(22, 5), R(13, 5))                                                 # item 42: the cuboid's edges (x, y, z)
ZS38 = (R(3, 2), 2, R(5, 2), 3)                                                    # item 50: the table in its stem
X48_38, Y48_38 = Normal38('X', 60, 4), Binomial38('Y', 6, R(1, 2))                # item 48: N(60, 16) and B(6, 0.5)


def vtx42_38(nm):
    """item 42: a vertex of the cuboid (the letters of iso_box: O at the back, D above O, A above E, B above F)"""
    dx, dy, dz = BOX42_38
    return V(*{'O': (0, 0, 0), 'E': (dx, 0, 0), 'F': (dx, dy, 0), 'G': (0, dy, 0),
               'D': (0, 0, dz), 'A': (dx, 0, dz), 'B': (dx, dy, dz), 'C': (0, dy, dz)}[nm])


ARR42_38 = {'a': ('D', 'A'), 'b': ('A', 'B'), 'c': ('B', 'F'), 'd': ('D', 'F')}    # item 42: each arrow from tail to head
a42_38, b42_38, c42_38, d42_38 = [vtx42_38(ARR42_38[k_][1]) - vtx42_38(ARR42_38[k_][0]) for k_ in 'abcd']


def fig_box42_38(fig, ax):
    """item 42: a cuboid with no letters and no axes; a, b, c along three edges head to tail, d the space diagonal from
    the tail of a to the head of c"""
    def proj(p_):
        return (float(-0.7*p_[0] + p_[1]), float(-0.5*p_[0] - 0.25*p_[1] + p_[2]))
    ax.axis('off'); ax.set_aspect('equal')
    for e_ in ('OE', 'OG', 'OD', 'EF', 'FG', 'EA', 'FB', 'GC', 'DA', 'AB', 'BC', 'CD'):
        (x1, y1), (x2, y2) = proj(vtx42_38(e_[0])), proj(vtx42_38(e_[1]))
        ax.plot([x1, x2], [y1, y2], ls='--' if 'O' in e_ else '-', color='#777', lw=1.1)
    labs = {'a': (-1.35, 2.13), 'b': (-0.9, 0.42), 'c': (2.62, -1.3), 'd': (1.2, -1.1)}   # clear of the dashed hidden edges
    for k_, (s_, e_) in ARR42_38.items():
        col = '#d04a1a' if k_ == 'd' else '#1f5fbf'
        (x1, y1), (x2, y2) = proj(vtx42_38(s_)), proj(vtx42_38(e_))
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='-|>', color=col, lw=1.8, mutation_scale=16, shrinkA=0, shrinkB=0))
        ax.text(*labs[k_], r'$\vec{\mathbf{' + k_ + '}}$', fontsize=14, color=col, ha='center', va='center')
    ax.set_xlim(-2.7, 4.9); ax.set_ylim(-3.0, 3.0)


B38_2 = [
# ---------------- unit 6
# [v9] 2024 #18 / 2026r #14: the vector of a given magnitude in a given direction; published: v written with i, j, k and a
# whole scale factor (|v| = 11, 13, 9 with the factor 2; |v| = 3 with 5), or the direction from two points (f25q40); here v in
# BRACKETS with a ZERO component, v = <6, 0, -8>, |v| = 10, and the magnitude 15, so the factor is the FRACTION 3/2 (15/10):
# (3/2)v = <9, 0, -12>; options = the model's grid: scaled (3/2 v) or the unit vector (stopped early) x same or opposite direction
Q('f38q38', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{v}}=\langle 6,\,0,\,-8\rangle$ ، فإنّ المتجه الذي له اتجاه $\vec{\mathbf{v}}$ نفسه، ومقداره $15$ وحدة، هو:",
  [vec_opt(9, 0, -12), vec_opt(-9, 0, 12), vec_opt(R(3, 5), 0, -R(4, 5)), vec_opt(-R(3, 5), 0, R(4, 5))],
  r"$|\vec{\mathbf{v}}|=\sqrt{36+0+64}=\sqrt{100}=10$ ، ومتجه الوحدة في اتجاهه $\dfrac{\vec{\mathbf{v}}}{10}$" "\n"
  r"المتجه المطلوب: $15\cdot\dfrac{\vec{\mathbf{v}}}{10}=\dfrac32\vec{\mathbf{v}}=\dfrac32\langle 6,\,0,\,-8\rangle=\langle 9,\,0,\,-12\rangle$",
  truth=T3(15*V(6, 0, -8)/V(6, 0, -8).norm()), tag='متجه بمقدار معلوم في اتجاه معلوم'),
# [v6b] 2024s #15: |PQ| = |QR| with an unknown coordinate -> its two values; published: three points with a shared middle point
# (|LM| = |MN|, |AB| = |BC|, the isosceles triangle with AB = BC), the unknown in the last or the first point; here FOUR points
# and two SEPARATE segments, |AB| = |CD| (no shared point), the unknown in D's x: |AB| = 9 (AB = <4, -4, 7>), CD = <k - 1, 4, 7>,
# (k - 1)^2 + 65 = 81 -> (k - 1)^2 = 16; options = mirrored pairs as the model: right (-3, 5), the k - 1 sign slip ((k + 1)^2:
# -5, 3), the y and z parts of CD forgotten ((k - 1)^2 = 81: -8, 10), both (-10, 8)
Q('f38q39', U6[1], 'medium',
  r"إذا كانت: $A(2,\,-1,\,3)\ ,\ B(6,\,-5,\,10)\ ,\ C(1,\,3,\,-2)\ ,\ D(k,\,7,\,5)$ نقاطًا في الفضاء، وكان: $|\overrightarrow{AB}|=|\overrightarrow{CD}|$ ، فإنّ قِيَم الثابت $k$ هي:",
  [pair_opt(r'-3,\ 5', -3, 5), pair_opt(r'-5,\ 3', -5, 3), pair_opt(r'-8,\ 10', -8, 10), pair_opt(r'-10,\ 8', -10, 8)],
  r"$\overrightarrow{AB}=\langle 4,\,-4,\,7\rangle$ ، $|\overrightarrow{AB}|^2=16+16+49=81$ ، و $\overrightarrow{CD}=\langle k-1,\ 4,\ 7\rangle$ ، $|\overrightarrow{CD}|^2=(k-1)^2+65$" "\n"
  r"$(k-1)^2+65=81 \Rightarrow (k-1)^2=16 \Rightarrow k-1=\pm4 \Rightarrow k=5$ أو $k=-3$",
  truth=lambda: FiniteSet(*solve((V(kr_38, 7, 5) - V(1, 3, -2)).dot(V(kr_38, 7, 5) - V(1, 3, -2))
                                 - (V(6, -5, 10) - V(2, -1, 3)).dot(V(6, -5, 10) - V(2, -1, 3)), kr_38)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [v7b] 2025 #17: square ABCD from three vertices (figure, no coordinates) -> D = A + C - B; published: D of a square (n8q19) and of
# a parallelogram (f8q41), B of a rectangle (f20q41), K the first vertex of KLMN (f27q39), C from AD = BC (f19q41), every time
# three vertices with coordinates; here ONE of the three vertices is the ORIGIN, the parallelogram OABC, so the vertex opposite O
# is the sum of the two position vectors (OB = OA + AB = OA + OC): B = A + C = (3, 1, 6); options = the vertex opposite O, the
# other two vertices the three points complete (A - C and C - A: the diagonals CA and AC taken for OB) and the centre of the
# parallelogram (the midpoint of AC, where the diagonals meet)
Q('f38q40', U6[1], 'medium',
  r"إذا كان الشكل الآتي يُمثّل متوازي الأضلاع $OABC$ ، حيث $O$ نقطة الأصل، و $A(4,\,-2,\,1)$ ، $C(-1,\,3,\,5)$ ، فإنّ متجه الموقع للرأس $B$ هو:",
  [vec_opt(3, 1, 6), vec_opt(5, -5, -4), vec_opt(-5, 5, 4), vec_opt(R(3, 2), R(1, 2), 3)],
  r"في متوازي الأضلاع $OABC$: $\overrightarrow{AB}=\overrightarrow{OC}=\langle -1,\,3,\,5\rangle$" "\n"
  r"$\overrightarrow{OB}=\overrightarrow{OA}+\overrightarrow{AB}=\langle 4-1,\ -2+3,\ 1+5\rangle=\langle 3,\,1,\,6\rangle$",
  truth=T3(A40_38 + C40_38),
  figure=figure('f38q40', poly_fig(PG40_38, [('O', 'A'), ('A', 'B'), ('B', 'C'), ('C', 'O')], [],
                                   {'O': (-0.3, -0.25), 'A': (0.08, -0.25), 'B': (0.08, 0.04), 'C': (-0.3, 0.04)}), 3.4, 2.0),
  tag='متوازي الأضلاع في الفضاء'),
# [v1c] 2025s #13 / 2023 #15: the midpoint with unknowns in both ends; published: a + b with A(-3, 4, 2a), B(a, -8, b) (f5q38), b with
# A(2a, 5, b), B(-2, -1, a) (f13q38), B itself with the unknowns crossing over (f23q41), always a midpoint with numbers; here the
# midpoint is the ORIGIN, so each sum of coordinates is 0 (the ends are opposite points): y: 5 + b = 0 -> b = -5 (z confirms:
# 2b + 10 = 0), x: a + 7 = 0 -> a = -7, a + b = -12; options = 2x2 grid of the sign slip when moving the number: a = -7 or 7
# (A's x taken equal to B's) x b = -5 or 5
Q('f38q41', U6[1], 'easy',
  r"إذا كانت نقطة الأصل $O$ منتصف القطعة المستقيمة $\overline{AB}$ ، حيث: $A(a,\,5,\,2b)$ ، $B(7,\,b,\,10)$ ، فإنّ قيمة $a+b$ هي:",
  [O('-12', -12), O('2', 2), O('-2', -2), O('12', 12)],
  r"المنتصف نقطة الأصل، فمجموع كلّ إحداثيين متناظرين صفر: من $y$: $5+b=0 \Rightarrow b=-5$ (ومن $z$: $2(-5)+10=0$ ✔)" "\n"
  r"من $x$: $a+7=0 \Rightarrow a=-7$ ، إذن $a+b=-12$",
  truth=lambda: (lambda s_: s_[ab38[0]] + s_[ab38[1]])(
      solve(list((V(ab38[0], 5, 2*ab38[1]) + V(7, ab38[1], 10))/2), list(ab38), dict=True)[0]),
  tag='المتجهات: منتصف قطعة مستقيمة'),
# [v13] 2023s #16: arrows around a figure -> which geometric relation is right; published: three arrows in a closed loop (n6q21), two
# paths between the same two corners of a quadrilateral (f10q41), three arrows head to tail and the direct fourth (f15q39), the
# parallelogram rule from one corner (f27q41), all in a plane figure; here a SOLID, a cuboid drawn with no letters: a, b, c along three
# edges head to tail (top-left, top-front, front-right) and d the space diagonal from the tail of a to the head of c: d = a + b + c;
# options = the right relation, the four arrows taken as a closed loop (a + b + c + d = 0) and two with one sign flipped (c, b);
# values: lhs - rhs from the cuboid's coordinates
IndexQ('f38q42', U6[1], 'medium',
  r"معتمدًا على الشكل الآتي الذي يُمثّل متوازي مستطيلات رُسمت عليه المتجهات $\vec{\mathbf{a}},\ \vec{\mathbf{b}},\ \vec{\mathbf{c}},\ \vec{\mathbf{d}}$ ، أيّ من الآتية يُمثّل علاقة صحيحة بين المتجهات؟",
  [T(r"$\vec{\mathbf{d}}=\vec{\mathbf{a}}+\vec{\mathbf{b}}+\vec{\mathbf{c}}$", T3(d42_38 - a42_38 - b42_38 - c42_38)),
   T(r"$\vec{\mathbf{a}}+\vec{\mathbf{b}}+\vec{\mathbf{c}}+\vec{\mathbf{d}}=\vec{\mathbf{0}}$", T3(a42_38 + b42_38 + c42_38 + d42_38)),
   T(r"$\vec{\mathbf{d}}=\vec{\mathbf{a}}+\vec{\mathbf{b}}-\vec{\mathbf{c}}$", T3(d42_38 - a42_38 - b42_38 + c42_38)),
   T(r"$\vec{\mathbf{d}}=\vec{\mathbf{a}}-\vec{\mathbf{b}}+\vec{\mathbf{c}}$", T3(d42_38 - a42_38 + b42_38 - c42_38))],
  r"الأسهم $\vec{\mathbf{a}}$ ثم $\vec{\mathbf{b}}$ ثم $\vec{\mathbf{c}}$ متتالية (رأس كلّ سهم عند ذيل الذي يليه) على ثلاثة أحرف، تبدأ من ذيل $\vec{\mathbf{d}}$ وتنتهي عند رأسه" "\n"
  r"إذن $\vec{\mathbf{a}}+\vec{\mathbf{b}}+\vec{\mathbf{c}}=\vec{\mathbf{d}}$",
  truth=lambda vals: only(vals, lambda r_: all(c_ == 0 for c_ in r_)),
  figure=figure('f38q42', fig_box42_38, 3.6, 2.9), tag='المتجهات: الجمع الهندسي من الشكل'),
# [L5] 2023s #18: F the foot of the perpendicular from P to the line -> PF in terms of t (the first step of finding F); published:
# PF for lines in brackets with every component present (f6q43, f17q43), with a zero middle component (f21q42) and for a line written
# with i, j, k (f29q42); here the OTHER vector of the step, FP (from the foot to P), for a line whose FIRST direction component is 0
# (x = -2 on the whole line): FP = P - F = <5, -4 + 3t, -5 - 2t>; options = 2x2 grid: the constant part P - r0 or r0 - P (FP or PF)
# x the t part subtracted or added (the minus not distributed over t d)
Q('f38q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle -2,\,5,\,1\rangle+t\langle 0,\,-3,\,2\rangle$ معادلة متجهة للمستقيم $l$ ، و $P(3,\,1,\,-4)$ نقطة غير واقعة عليه، وكانت النقطة $F$ مسقط العمود من النقطة $P$ على المستقيم $l$ ، فإنّ $\overrightarrow{FP}$ هو:",
  [O(r'\langle 5,\,-4+3t,\,-5-2t\rangle', Tuple(5, -4 + 3*t, -5 - 2*t), 'vec'), O(r'\langle -5,\,4-3t,\,5+2t\rangle', Tuple(-5, 4 - 3*t, 5 + 2*t), 'vec'),
   O(r'\langle 5,\,-4-3t,\,-5+2t\rangle', Tuple(5, -4 - 3*t, -5 + 2*t), 'vec'), O(r'\langle -5,\,4+3t,\,5-2t\rangle', Tuple(-5, 4 + 3*t, 5 - 2*t), 'vec')],
  r"النقطة $F$ على المستقيم، فإحداثياتها $F(-2,\ 5-3t,\ 1+2t)$ (المركّبة الأولى لمتجه الاتجاه صفر)" "\n"
  r"$\overrightarrow{FP}=P-F=\langle 3+2,\ 1-5+3t,\ -4-1-2t\rangle=\langle 5,\,-4+3t,\,-5-2t\rangle$",
  truth=T3(V(3, 1, -4) - (V(-2, 5, 1) + t*V(0, -3, 2))), tag='مسقط العمود من نقطة على مستقيم'),
# [bg6.3-4] BOOK gap (not in papers 1-30): the volume of a solid from the coordinates of its vertices (a cube: the edge length
# cubed); book S2 p. 154 ex. 30-32 (the cube ABCDEFGH from its vertices, "find the volume") and p. 152 (the pyramid, one third of
# the base area times the height); template 2026 #45 (a measure of a figure from the vectors of its vertices: the area of ABC):
# A(1, 3, -2), B(3, 2, -1) the ends of one edge, AB = <2, -1, 1>, |AB| = sqrt 6 -> V = (sqrt 6)^3 = 6 sqrt 6; options = 2x2 grid:
# the edge sqrt 6 or |AB|^2 = 6 taken as the edge (the root forgotten) x cubed (the volume) or squared (a face's area)
Q('f38q44', U6[3], 'easy',
  r"إذا كانت النقطتان: $A(1,\,3,\,-2)$ ، $B(3,\,2,\,-1)$ طرفي أحد أحرف مكعّب، فإنّ حجم المكعّب (بالوحدات المكعّبة) هو:",
  [O(r'6\sqrt{6}', 6*sqrt(6)), O('6', 6), O('216', 216), O('36', 36)],
  r"$\overrightarrow{AB}=\langle 2,\,-1,\,1\rangle$ ، وطول الحرف $|\overrightarrow{AB}|=\sqrt{4+1+1}=\sqrt6$" "\n"
  r"حجم المكعّب $=\left(\sqrt6\right)^3=6\sqrt6$",
  truth=(V(3, 2, -1) - V(1, 3, -2)).norm()**3, tag='حجم مجسّم من إحداثيات رؤوسه'),
# [D3] 2023s #19: u . c with u = AB built from two points; published: A and B given as points and c in brackets (f6q44) or with
# i, j, k (f17q44), A and B given by their position vectors (f29q44), c always given directly; here c is built too, the POSITION
# VECTOR of a third point C (c = OC), so the student builds both vectors from three points: AB = <-2, 5, -4>, OC = <-3, 2, -1>
# -> 6 + 10 + 4 = 20; options = AB or BA x a sign slip in one product ((-4)(-1) taken as -4), as f6q44
Q('f38q45', U6[3], 'easy',
  r"إذا كانت: $A(3,\,-1,\,2)$ ، $B(1,\,4,\,-2)$ ، $C(-3,\,2,\,-1)$ ، وكان: $\vec{\mathbf{u}}=\overrightarrow{AB}$ ، $\vec{\mathbf{c}}=\overrightarrow{OC}$ ، حيث $O$ نقطة الأصل، فإنّ $\vec{\mathbf{u}}\cdot\vec{\mathbf{c}}$ يساوي:",
  [O('20', 20), O('-20', -20), O('12', 12), O('-12', -12)],
  r"$\vec{\mathbf{u}}=\overrightarrow{AB}=\langle 1-3,\ 4+1,\ -2-2\rangle=\langle -2,\,5,\,-4\rangle$ ، و $\vec{\mathbf{c}}=\overrightarrow{OC}=\langle -3,\,2,\,-1\rangle$" "\n"
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{c}}=(-2)(-3)+(5)(2)+(-4)(-1)=6+10+4=20$",
  truth=(V(1, 4, -2) - V(3, -1, 2)).dot(V(-3, 2, -1)), tag='الضرب القياسي ومتجهات بين نقاط'),
# ---------------- unit 7
# [G6] E (expected; the book: cumulative geometric probabilities, P(X <= k) = 1 - (1 - p)^k), template 2023 #21 (P(X > 2) = (1 - p)^2
# for Geo(0.6)) read backwards as 2026 #46 does (p from given probabilities); published: P(X <= 3) asked with p = 0.2 in decimals (f20q46) and P(X < 4) with p = 1/3 in
# fractions (f30q46), always the probability asked; here the other way round, the cumulative probability GIVEN and p asked: an
# old car engine tried until it starts, P(X <= 2) = 0.64 -> (1 - p)^2 = 0.36 -> 1 - p = 0.6 -> p = 0.4; options = 2x2 grid:
# the complement taken (0.36) or not ((1 - p)^2 = 0.64) x p or 1 - p given as the answer
Q('f38q46', U7[1], 'medium',
  r"يحاول سائق تشغيل محرّك سيارة قديمة مرّةً تلو الأخرى حتى يعمل المحرّك أوّل مرّة، والمحاولات مستقلّة واحتمال أن يعمل المحرّك في كلّ منها ثابت. إذا كان احتمال أن يحتاج السائق إلى محاولتين على الأكثر هو $0.64$ ، فإنّ احتمال أن يعمل المحرّك في المحاولة الواحدة هو:",
  [D('0.4'), D('0.6'), D('0.2'), D('0.8')],
  r"$X$ رقم المحاولة التي يعمل فيها المحرّك أوّل مرّة: $X\sim Geo(p)$ ، و $P(X\le2)=1-(1-p)^2$" "\n"
  r"$1-(1-p)^2=0.64 \Rightarrow (1-p)^2=0.36 \Rightarrow 1-p=0.6 \Rightarrow p=0.4$",
  truth=lambda: [p_ for p_ in solve(sum(geo(pq_38, k_) for k_ in (1, 2)) - R(64, 100), pq_38) if p_ < 1][0],
  tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [bg7.1-9] BOOK gap (not in papers 1-30): n and p from E(X) and Var(X), then a probability (the book's chain; the papers stop at the
# parameter: f7q47 n, f29q47 p); book S2 p. 175 ex. 32 (E = 1.4, Var = 1.12 -> B(7, 0.2) -> P(X >= 6)) and p. 199 ex. 32; template
# 2025s #22 / 2024s #22 (n from E and Var): E = 2.4, Var = 1.44 -> q = 1.44/2.4 = 0.6, p = 0.4, n = 2.4/0.4 = 6 -> P(X = 0) = (0.6)^6;
# options = 2x2 grid: p and q right or swapped (p = 0.6 gives n = 4) x the power of q (no success) or of p (all successes)
Q('f38q47', U7[1], 'hard',
  r"إذا كان $X$ متغيّرًا عشوائيًّا ذا حدّين، وكان: $E(X)=2.4$ ، $Var(X)=1.44$ ، فإنّ $P(X=0)$ يساوي:",
  [O(r'(0.6)^{6}', R(3, 5)**6), O(r'(0.4)^{4}', R(2, 5)**4), O(r'(0.4)^{6}', R(2, 5)**6), O(r'(0.6)^{4}', R(3, 5)**4)],
  r"$\dfrac{Var(X)}{E(X)}=\dfrac{np(1-p)}{np}=1-p=\dfrac{1.44}{2.4}=0.6 \Rightarrow p=0.4$ ، و $n=\dfrac{2.4}{0.4}=6$" "\n"
  r"$P(X=0)=\binom60(0.4)^0(0.6)^6=(0.6)^6$",
  truth=lambda: (lambda q_: (lambda p_: binom(R(12, 5)/p_, p_, 0))(1 - q_))(R(144, 100)/R(24, 10)),
  tag='توزيع ذي الحدين: التوقع والتباين'),
# [bg7.2-5] BOOK gap (not in papers 1-30): for a continuous X, P(X = a) = 0, so P(X >= a) = P(X > a) (for a binomial the sign
# matters); book S2 p. 183 «أتعلّم»; template 2025 #21 (a list of statements, which one is right: which experiment is geometric):
# X ~ N(60, 16) and Y ~ B(6, 0.5); options = the right statement for X, the same statement for Y (P(Y >= 4) = P(Y > 4):
# the discrete case, P(Y = 4) = 15/64), P(X = 60) = 0.5 (P(X < mu) taken for P(X = mu)), P(Y = 3) = 0 (the continuous rule used for
# Y); values: lhs - rhs, computed with sympy.stats
IndexQ('f38q48', U7[2], 'easy',
  r"إذا كان: $X\sim N(60,\,16)$ ، و $Y\sim B(6,\,0.5)$ ، فأيُّ الآتية صحيحة؟",
  [T(r'$P(X\ge 64)=P(X>64)$', simplify(Pr38(X48_38 >= 64) - Pr38(X48_38 > 64))),
   T(r'$P(Y\ge 4)=P(Y>4)$', simplify(Pr38(Y48_38 >= 4) - Pr38(Y48_38 > 4))),
   T(r'$P(X=60)=0.5$', simplify(Pr38(Eq(X48_38, 60)) - R(1, 2))),
   T(r'$P(Y=3)=0$', simplify(Pr38(Eq(Y48_38, 3))))],
  r"$X$ متغيّر متّصل، فاحتمال أن يأخذ قيمة واحدة بعينها صفر: $P(X=64)=0$ ، إذن $P(X\ge64)=P(X>64)+P(X=64)=P(X>64)$" "\n"
  r"أمّا $Y$ فمنفصل: $P(Y=4)=\binom64(0.5)^6=\dfrac{15}{64}\neq0$ ، فلا تتساوى $P(Y\ge4)$ و $P(Y>4)$",
  truth=lambda vals: only(vals, lambda v_: v_ == 0), tag='المتغيّر العشوائي المنفصل والمتّصل'),
# [N3] 2025 #24 / 2025s #24 / 2026r #24: symmetry of the normal curve without a table; published asks: a tail from the other tail
# (f4q49, f19q48), the interval from a tail (f3q48, f15q49), P(X < mu + c) from the lower tail (f5q49), P(X > mu - c) (f20q48), the
# tail from the middle interval (f23q48), the half interval from the other tail (f27q50), the tail from the half interval (f33q50);
# here the CUMULATIVE probability up to the upper end from the middle interval: strawberry boxes N(180, sigma^2) g,
# P(171 < X < 189) = 0.58 -> P(X > 189) = (1 - 0.58)/2 = 0.21 -> P(X < 189) = 0.79; options = 0.5 + b/2, the tail (1 - b)/2 (the
# last step not taken), the half interval b/2 (the part below the mean forgotten), both tails 1 - b
Q('f38q49', U7[2], 'easy',
  r"تتبع كُتل علب الفراولة (بالغرام) التي تُعبّئها إحدى المزارع التوزيع الطبيعي $N(180,\,\sigma^2)$. إذا كان: $P(171<X<189)=0.58$ ، فإنّ $P(X<189)$ تساوي:",
  [D('0.79'), D('0.21'), D('0.29'), D('0.42')],
  r"$171=180-9$ و $189=180+9$ متماثلتان حول الوسط، فالمساحة خارج الفترة $1-0.58=0.42$ مقسومة بالتساوي: $P(X>189)=0.21$" "\n"
  r"$P(X<189)=1-0.21=0.79$",
  truth=1 - (1 - R(58, 100))/2, tag='التوزيع الطبيعي: التماثل'),
# [N5] 2023 #25 / 2024s #25: x from a given probability with the table; earlier forms: P(mu < X < x) (f7q49), P(X < x) above 0.5
# (f9q50, f17q49), an upper tail with x above the mean (f10q50) or below it (f12q49), P(x < X < mu) (f22q48), the top 10 % with the
# closest entry (f24q49), the lowest 11.51 % (f31q50), every time a probability or a percentage; here the lower tail given as a
# COUNT out of a total (114 of every 5000 washing machines replaced -> P(X < x) = 0.0228), the variance a decimal 2.25 (sigma = 1.5):
# 1 - 0.0228 = 0.9772 = P(Z < 2) -> z = -2 -> x = 9 - 2(1.5) = 6 years (the table in the stem, the only table item of the paper);
# options = 2x2 grid (as f31q50): the lowest read as the lowest (- z sigma) or the highest (+ z sigma) x sigma or the variance used
Q('f38q50', U7[2], 'medium',
  r"تتبع أعمار الغسّالات (بالسنوات) التي تُنتجها إحدى الشركات التوزيع الطبيعي $N(9,\,2.25)$ ، وتستبدل الشركة كلّ غسّالة يقلّ عمرها عن $x$ سنة. إذا كانت الشركة تستبدل $114$ غسّالة من كلّ $5000$ غسّالة تبيعها، فإنّ قيمة $x$ هي:"
  + ztable(*ZS38),
  [D('6'), D('12'), D('4.5'), D('13.5')],
  r"$P(X<x)=\dfrac{114}{5000}=0.0228$ ، و $1-0.0228=0.9772=P(Z<2)$ ، إذن $P(Z<-2)=0.0228$ و $z=-2$" "\n"
  r"$\sigma=\sqrt{2.25}=1.5$ ، و $x=\mu+z\sigma=9-2(1.5)=6$",
  truth=lambda: 9 - zclosest(1 - R(114, 5000), ZS38)*sqrt(R(225, 100)), tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
]
