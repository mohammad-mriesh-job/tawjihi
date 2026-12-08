"""Full-year mock paper 22, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

p22 = Symbol('p')
q22 = Symbol('q')
mu22 = Symbol('mu')
sg22 = Symbol('sigma', positive=True)
ZS22 = (R(1, 2), R(4, 5), R(103, 100), R(104, 100), R(3, 2))   # the one table of items 48-50


def fig_mid22(fig, ax):
    """item 39: triangle OEF, the vectors a = OE and b = OF drawn with their heads at E and F (as the ministry draws
    2024 #14), G and H the midpoints of OE and OF (a tick on each half) and the asked segment GH dashed"""
    ax.axis('off'); ax.set_aspect('equal')
    O_, E_, F_ = np.array([0.0, 0.0]), np.array([4.6, 0.0]), np.array([1.5, 2.8])
    G_, H_ = (O_ + E_)/2, (O_ + F_)/2
    ax.plot([E_[0], F_[0]], [E_[1], F_[1]], color='#1f5fbf', lw=1.6)
    for end in (E_, F_):
        ax.annotate('', xy=end, xytext=O_, arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.8, mutation_scale=16,
                                                           shrinkA=0, shrinkB=0))
    ax.plot([G_[0], H_[0]], [G_[1], H_[1]], color='#d04a1a', lw=1.4, ls='--')
    for a_, b_ in ((O_, G_), (G_, E_), (O_, H_), (H_, F_)):           # equal-halves ticks
        m_ = (a_ + b_)/2; d_ = (b_ - a_)/np.linalg.norm(b_ - a_); n_ = np.array([-d_[1], d_[0]])*0.12
        ax.plot([m_[0] - n_[0], m_[0] + n_[0]], [m_[1] - n_[1], m_[1] + n_[1]], color='#222', lw=1.1)
    ax.text(3.3, -0.55, r'$\vec{\mathbf{a}}$', fontsize=15, color='#1f5fbf')
    ax.text(0.55, 2.05, r'$\vec{\mathbf{b}}$', fontsize=15, color='#1f5fbf')
    for nm, p_, off in (('O', O_, (-0.38, -0.12)), ('E', E_, (0.14, -0.12)), ('F', F_, (-0.1, 0.18)),
                        ('G', G_, (-0.1, -0.45)), ('H', H_, (-0.42, 0.0))):
        ax.plot(*p_, 'o', color='#222', ms=3.5)
        ax.text(p_[0] + off[0], p_[1] + off[1], f'${nm}$', fontsize=14)
    ax.set_xlim(-0.7, 5.2); ax.set_ylim(-0.8, 3.2)


B22_2 = [
# ---------------- unit 6
# [v11] 2025 #16: p a - q b equals a given vector, a zero component hands over one constant at once -> p + q; published: the
# zero in a (z), handing over q (f5q42: p + q; f17q42: p - q); here the zero in b (its i component), so the i equation hands
# over p at once (2p = 6), all three vectors written with i, j, k; options = the model's list: +-(p + q), +-(p - q) (the q sign
# slip, -q b read as +q b, gives q = 2 and p + q = 5)
Q('f22q38', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{a}}=2\hat{i}-\hat{j}+3\hat{k}$ ، $\vec{\mathbf{b}}=3\hat{j}-2\hat{k}$ ، وكان: $p\vec{\mathbf{a}}-q\vec{\mathbf{b}}=6\hat{i}+3\hat{j}+5\hat{k}$ ، حيث $p,\ q$ ثابتان، فإنّ قيمة $p+q$ هي:",
  [O('1', 1), O('-1', -1), O('5', 5), O('-5', -5)],
  r"$p\vec{\mathbf{a}}-q\vec{\mathbf{b}}=\langle 2p,\ -p-3q,\ 3p+2q\rangle=\langle 6,\,3,\,5\rangle$" "\n"
  r"من المركبة الأولى: $2p=6 \Rightarrow p=3$ ، ومن الثانية: $-3-3q=3 \Rightarrow q=-2$ (ومن الثالثة: $9-4=5$ ✔) ، إذن $p+q=1$",
  truth=lambda: (lambda s_: s_[p22] + s_[q22])(solve(list(p22*V(2, -1, 3) - q22*V(0, 3, -2) - V(6, 3, 5)), [p22, q22], dict=True)[0]),
  tag='المتجهات: إيجاد معاملين'),
# [v3e] 2024 #14: triangle OAB with OA = a, OB = b on the sides and D the midpoint of AB -> OD = (1/2)(a + b); published: the
# median OM (f16q40) and the median PN from another vertex (f2q39); here another question on the same triangle: G and H the
# midpoints of the two sides OE and OF that carry a and b -> the midsegment GH = (1/2)(b - a); options = 2x2 grid: GH or the
# reversed HG x halved or not (EF = b - a, the half forgotten)
Q('f22q39', U6[1], 'easy',
  r"في الشكل الآتي $OEF$ مثلث فيه: $\overrightarrow{OE}=\vec{\mathbf{a}}$ ، $\overrightarrow{OF}=\vec{\mathbf{b}}$. إذا كانت $G$ نقطة منتصف $\overline{OE}$ ، و $H$ نقطة منتصف $\overline{OF}$ ، فإنّ $\overrightarrow{GH}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو:",
  [vopt(vb/2 - va/2), vopt(va/2 - vb/2), vopt(vb - va), vopt(va - vb)],
  r"$\overrightarrow{GH}=\overrightarrow{GO}+\overrightarrow{OH}=-\dfrac12\vec{\mathbf{a}}+\dfrac12\vec{\mathbf{b}}$ (لأنّ $G$ منتصف $\overline{OE}$ و $H$ منتصف $\overline{OF}$)",
  truth=vb/2 - va/2, figure=figure('f22q39', fig_mid22, 3.6, 2.6), tag='المتجهات: الجمع الهندسي من الشكل'),
# [v4a] 2026r #15 / 2023 #16: a linear combination of given vectors in components; published: 3u - 2v (f7q39), three vectors
# with 1/2 (f10q40, f13q41), u - 3v (f19q40), all computed directly; here another question on the same operations: the
# unknown vector w from the vector equation 2u - w = v (w = 2u - v); options = 2x2 grid: w isolated with its sign or not
# (w = v - 2u) x v moved with its sign changed or not (w = 2u + v)
Q('f22q40', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=\langle -2,\,5,\,1\rangle$ ، $\vec{\mathbf{v}}=\langle 3,\,-1,\,4\rangle$ ، وكان: $2\vec{\mathbf{u}}-\vec{\mathbf{w}}=\vec{\mathbf{v}}$ ، فإنّ المتجه $\vec{\mathbf{w}}$ هو:",
  [vec_opt(-7, 11, -2), vec_opt(7, -11, 2), vec_opt(-1, 9, 6), vec_opt(1, -9, -6)],
  r"$2\vec{\mathbf{u}}-\vec{\mathbf{w}}=\vec{\mathbf{v}} \Rightarrow \vec{\mathbf{w}}=2\vec{\mathbf{u}}-\vec{\mathbf{v}}$" "\n"
  r"$\vec{\mathbf{w}}=\langle -4,\,10,\,2\rangle-\langle 3,\,-1,\,4\rangle=\langle -7,\,11,\,-2\rangle$",
  truth=T3(2*V(-2, 5, 1) - V(3, -1, 4)), tag='العمليات على المتجهات'),
# [v1a] 2024 #17: the position vector of the midpoint of a segment whose ends are given with i, j, k; published: both ends
# given (OC, OD in f2q38; points P, Q in f18q38); here one end and the side vector: OA and AB -> OM = OA + (1/2) AB; options =
# the right vector, OB = OA + AB (the half forgotten), (1/2) AB (OA forgotten), (1/2)(OA + AB) (the midpoint formula applied
# to OA and AB as if both were position vectors)
Q('f22q41', U6[1], 'medium',
  r"إذا كان: $\overrightarrow{OA}=2\hat{i}-4\hat{j}+6\hat{k}$ ، $\overrightarrow{AB}=6\hat{i}+2\hat{j}-4\hat{k}$ ، وكانت $M$ نقطة منتصف $\overline{AB}$ ، فإنّ متجه الموقع للنقطة $M$ هو:",
  [ijk_opt(5, -3, 4), ijk_opt(8, -2, 2), ijk_opt(3, 1, -2), ijk_opt(4, -1, 1)],
  r"$\overrightarrow{OM}=\overrightarrow{OA}+\overrightarrow{AM}=\overrightarrow{OA}+\dfrac12\overrightarrow{AB}$" "\n"
  r"$\overrightarrow{OM}=\langle 2,\,-4,\,6\rangle+\langle 3,\,1,\,-2\rangle=\langle 5,\,-3,\,4\rangle=5\hat{i}-3\hat{j}+4\hat{k}$",
  truth=T3(V(2, -4, 6) + V(6, 2, -4)/2), tag='المتجهات: منتصف قطعة مستقيمة'),
# [L7] E (expected: the relation between two lines, the book's lesson and the essays of 2023-2025), template 2024 #19 (one
# coordinate equation gives the parameter at once); published in this set: intersecting (f2q43), parallel and distinct
# (f19q43); here a pair of skew lines: the y equation gives t = 2 at once (r2 has a zero j-component), the x equation s = 2,
# and the z equation fails (0 vs 2: the trap is to stop after two equations and answer "intersecting"); options = the four
# words
Q('f22q42', U6[2], 'medium',
  r"العلاقة بين المستقيمين: $\vec{\mathbf{r}}_1=\langle 3,\,-1,\,2\rangle+t\langle 1,\,2,\,-1\rangle$ و $\vec{\mathbf{r}}_2=\langle 1,\,3,\,0\rangle+s\langle 2,\,0,\,1\rangle$ هي أنّهما:",
  rel_opts('skew'),
  r"المتجهان $\langle 1,\,2,\,-1\rangle$ و $\langle 2,\,0,\,1\rangle$ غير متوازيين، فالمستقيمان متقاطعان أو متخالفان." "\n"
  r"من $y$: $-1+2t=3 \Rightarrow t=2$ ، ومن $x$: $3+2=1+2s \Rightarrow s=2$ ، ومن $z$: $2-2=0$ بينما $0+2=2$ ، و $0\ne2$ ، فالمستقيمان متخالفان",
  truth=classify((3, -1, 2), (1, 2, -1), (1, 3, 0), (2, 0, 1)), tag='العلاقة بين مستقيمين'),
# [n22-43] NEW (not in papers 1-10; another form in f13q43): the line through a point parallel to a coordinate axis (the direction is a unit vector
# of the axis, j for the y-axis); source: the 2008 book, lines in space (lines parallel to the axes); template 2026 #38 (a
# line through a point parallel to a given vector, the four options naming their own lines r, m, n, p); options = 2x2 grid:
# point and direction swapped (the model's switch) x the direction j or <4, 0, 2> (the perpendicular from the axis to A:
# "parallel" confused with "perpendicular")
Q('f22q43', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المحور $y$ ، ويمرّ بالنقطة $A(4,\,-3,\,2)$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [named_line('m', (4, -3, 2), (0, 1, 0)), named_line('r', (0, 1, 0), (4, -3, 2)),
   named_line('p', (4, -3, 2), (4, 0, 2)), named_line('n', (4, 0, 2), (4, -3, 2))],
  r"المحور $y$ يوازي متجه الوحدة $\hat{j}=\langle 0,\,1,\,0\rangle$ ، فهو متجه اتجاه للمستقيم، والنقطة $A$ نقطة عليه" "\n"
  r"المعادلة: $\vec{\mathbf{m}}=\langle 4,\,-3,\,2\rangle+t\langle 0,\,1,\,0\rangle$",
  truth=Tuple(Tuple(4, -3, 2), Tuple(0, 1, 0)), tag='معادلة المستقيم في الفضاء'),
# [D9] E (expected: the angle of a triangle from its vertices, essays 2023-2025), template 2025 #20 (the angle between two vectors): the angle
# ABC needs BA and BC; here the vertices are given by their POSITION VECTORS in i, j, k notation, so the tempting slip is the angle between the
# given vectors a and c themselves (the angle AOC at the origin, pi/4); an OBTUSE angle, 5 pi/6, in a triangle without a right angle (published:
# 30-60-90 triangles from coordinates, pi/6 in f2q45 and pi/3 in f18q45; a 120-degree one in n4q25); options = 2x2 grid: BA, BC or the position
# vectors a, c x both from B or one reversed (the supplement)
Q('f22q44', U6[3], 'medium',
  r"إذا كانت متجهات المواقع للنقاط $A$ ، $B$ ، $C$ رؤوس المثلث $ABC$ هي على الترتيب: $\vec{\mathbf{a}}=-4\hat{i}-4\hat{j}+2\hat{k}$ ، $\vec{\mathbf{b}}=-2\hat{i}-3\hat{j}+\hat{k}$ ، $\vec{\mathbf{c}}=-\hat{j}+\hat{k}$ ، فإنّ قياس الزاوية $ABC$ هو:",
  [O(r'\frac{5\pi}{6}', 5*pi/6), O(r'\frac{\pi}{6}', pi/6), O(r'\frac{\pi}{4}', pi/4), O(r'\frac{3\pi}{4}', 3*pi/4)],
  r"$\overrightarrow{BA}=\vec{\mathbf{a}}-\vec{\mathbf{b}}=\langle -2,\,-1,\,1\rangle$ ، $\overrightarrow{BC}=\vec{\mathbf{c}}-\vec{\mathbf{b}}=\langle 2,\,2,\,0\rangle$ ، $\overrightarrow{BA}\cdot\overrightarrow{BC}=-4-2+0=-6$" "\n"
  r"$\cos\theta=\dfrac{-6}{\sqrt6\times\sqrt8}=\dfrac{-6}{4\sqrt3}=-\dfrac{\sqrt3}{2}$ ، إذن $\theta=\dfrac{5\pi}{6}$",
  truth=ang(V(-4, -4, 2) - V(-2, -3, 1), V(0, -1, 1) - V(-2, -3, 1)), tag='الزاوية بين متجهين: زاوية في مثلث'),
# [D5] 2026 #45: triangle area from two side vectors whose dot product is zero (the right angle not stated); published: BA, BC
# (the model), AB & AC, AC & BC, CA & CB, AB & CB (both into B); here the two sides head to tail, AB and BC (AB . BC = 0, so
# the angle B is right); legs 12 and 15 (published 6 & 12, 6 & 9, 6 & 15, 7 & 14, 9 & 18, 9 & 12, 3 & 12, 10 & 13, 11 & 22);
# options = the model's list: (1/2)|AB||BC|, without the 1/2, the two lengths added, |AB| taken as the sum of its components
# (4 - 8 + 8 = 4: (1/2)(4)(15) = 30)
Q('f22q45', U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{AB}=\langle 4,\,-8,\,8\rangle$ ، $\overrightarrow{BC}=\langle -14,\,-5,\,2\rangle$ ، فإنّ مساحته بالوحدات المربعة تساوي:",
  [O('90', 90), O('180', 180), O('27', 27), O('30', 30)],
  r"$\overrightarrow{AB}\cdot\overrightarrow{BC}=-56+40+16=0$ ، و $\overrightarrow{BA}\cdot\overrightarrow{BC}=-\overrightarrow{AB}\cdot\overrightarrow{BC}=0$ ، إذن الزاوية $B$ قائمة" "\n"
  r"$|\overrightarrow{AB}|=\sqrt{16+64+64}=12$ ، $|\overrightarrow{BC}|=\sqrt{196+25+4}=15$ ، والمساحة $\dfrac12\times12\times15=90$",
  truth=(lambda u_, v_: (u_.cross(v_)).norm()/2)(V(4, -8, 8), V(-14, -5, 2)), tag='مساحة مثلث باستعمال الضرب القياسي'),
# ---------------- unit 7
# [G4] 2026 #46: a ratio of two geometric probabilities and E(X); published: the ratio given and E(X) or p asked (one, two and three apart; in
# a context, f16q46); here the REVERSE question on the same object, with a pair and a mean no other item uses (E(X) = 3 -> P(X = 4) is f21q46):
# E(X) = 7/2 given -> p = 2/7, 1 - p = 5/7 -> P(X = 6)/P(X = 8) = 1/(1 - p)^2 = 49/25; options = the model's switches: p vs 1 - p
# (1/p^2 = 49/4) x the ratio or its reciprocal ((1 - p)^2 = 25/49, p^2 = 4/49)
Q('f22q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $E(X)=\dfrac{7}{2}$ ، فإنّ $\dfrac{P(X=6)}{P(X=8)}$ يساوي:",
  [O(r'\frac{49}{25}', R(49, 25)), O(r'\frac{25}{49}', R(25, 49)), O(r'\frac{49}{4}', R(49, 4)), O(r'\frac{4}{49}', R(4, 49))],
  r"$E(X)=\dfrac1p=\dfrac72 \Rightarrow p=\dfrac27$ ، و $1-p=\dfrac57$" "\n"
  r"$\dfrac{P(X=6)}{P(X=8)}=\dfrac{(1-p)^5\,p}{(1-p)^7\,p}=\dfrac{1}{(1-p)^2}=\dfrac{1}{\left(\frac57\right)^2}=\dfrac{49}{25}$",
  truth=geo(R(2, 7), 6)/geo(R(2, 7), 8), tag='التوزيع الهندسي: نسبة احتمالين والتوقع'),
# [n22-47] NEW (not in papers 1-10; another form in f18q47): the number of trials n of a binomial variable from a given P(X = 0) = (1 - p)^n, then
# E(X); source: the 2008 book (binomial distribution, exercises) and the unit bank's idea (u7e3q4: B(n, 0.5); here p = 1/4 so
# that p and 1 - p differ); template 2024 #22 (a parameter from a condition on the probabilities, then the mean); (3/4)^n =
# 81/256 -> n = 4 -> E(X) = 1; options = np, n(1 - p) (p and 1 - p swapped), n itself, np(1 - p) (the variance)
Q('f22q47', U7[1], 'medium',
  r"إذا كان: $X\sim B\left(n,\,\dfrac14\right)$ ، وكان: $P(X=0)=\dfrac{81}{256}$ ، فإنّ التوقّع $E(X)$ يساوي:",
  [O('1', 1), O('3', 3), O('4', 4), O(r'\frac{3}{4}', R(3, 4))],
  r"$P(X=0)=\binom n0\left(\dfrac14\right)^0\left(\dfrac34\right)^n=\left(\dfrac34\right)^n=\dfrac{81}{256}=\left(\dfrac34\right)^4 \Rightarrow n=4$" "\n"
  r"$E(X)=np=4\times\dfrac14=1$",
  truth=(lambda n_: n_*R(1, 4))(next(k_ for k_ in range(1, 40) if R(3, 4)**k_ == R(81, 256))),
  tag='توزيع ذي الحدين: التوقع والتباين'),
# [N5] 2025 #25 / 2024s #25: x from a given probability with the table; published: P(mu < X < x) (f7q49, f11q50), P(X < x)
# above 0.5 (f9q50, f17q49), an upper tail (f10q50, f12q49); here the interval on the OTHER side of the mean, P(x < X < mu)
# = 0.2881 for N(50, 25) -> P(Z < z) = 0.2119, z = -0.8 (a new entry) -> x = 46; options = the model's list: mu + z sigma
# (right), the sign of z lost (54), sigma forgotten (49.2), the variance used for sigma (30)
Q('f22q48', U7[2], 'medium',
  r"إذا كان: $X\sim N(50,\,25)$ ، وكان: $P(x<X<50)=0.2881$ ، فإنّ قيمة $x$ هي:",
  [O('46', 46), O('54', 54), D('49.2'), O('30', 30)],
  r"$P(X<x)=0.5-0.2881=0.2119$ ، و $P(Z<0.8)=0.7881$ ، إذن $P(Z<-0.8)=1-0.7881=0.2119$ ، فإنّ $z=-0.8$" "\n"
  r"$x=\mu+z\sigma=50+(-0.8)(5)=46$",
  truth=lambda: 50 - 5*zclosest(1 - (R(1, 2) - R(2881, 10000)), ZS22),
  lead=ztable_note([48, 49, 50], *ZS22), group=3, tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
# [N7] 2026 #50: sigma from a percentage (the closest table entry below, two decimals); published: a percentage above a value (f1q49,
# f17q50), below a value (f4q50, f13q50), mu from a percentage below or above with the variance given (f7q50, f19q50);
# here the percentage BETWEEN the mean and a value: 35 % of the delivery times between 45 and 50 min -> P(Z < z) = 0.85,
# the book's entry, the closest BELOW 0.85: 1.03 (0.8485; 1.04 gives 0.8508) -> sigma = 5/1.03 = 4.85; options = the
# model's list: sigma, the z itself, d z (5.15), z/d (0.21)
# (2026-12-08: read by the book's rule; it took the nearest entry 1.04 before, sigma 4.81, which the book's rule never gives)
Q('f22q49', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(45,\,\sigma^2)$ على الزمن (بالدقائق) الذي يستغرقه توصيل الطلبات في أحد المطاعم. إذا كان زمن توصيل $35\%$ من الطلبات بين $45$ دقيقة و $50$ دقيقة، فإنّ قيمة الانحراف المعياري $\sigma$ (مُقرَّبًا إلى أقرب منزلتين عشريتين) هي:",
  [D('4.85'), D('1.03'), D('5.15'), D('0.21')],
  r"$P(45<X<50)=0.35 \Rightarrow P(X<50)=0.5+0.35=0.85$ ، وأقرب قيمة أقلّ منها في الجدول $P(Z<1.03)=0.8485$ ، إذن $\dfrac{50-45}{\sigma}=1.03$" "\n"
  r"$\sigma=\dfrac{5}{1.03}\approx4.85$",
  truth=lambda: R(str(round(float(5/zclosest(R(1, 2) + R(35, 100), ZS22)), 2))),
  tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
# [n22-50] NEW (not in papers 1-10; another form in f11q50, f15q48): mu (and sigma) from two given tail percentages, two equations mu + z sigma = x; source:
# the essays of 2023-2025 ("mu and sigma from two tails", section 7 of the semester-2 analysis) and the unit bank's idea
# (u7e3q11, z = -1 and 2 there; here -0.5 and 1.5); template 2026 #50 (a percentage above a value read with the table);
# cucumbers: 30.85 % shorter than 19 cm and 6.68 % longer than 23 cm -> mu - 0.5 sigma = 19, mu + 1.5 sigma = 23 -> sigma
# = 2, mu = 20; options = mu, the two values taken as symmetric about mu (their midpoint 21), the two z values matched to
# the wrong tails (mu - 1.5 sigma = 19, mu + 0.5 sigma = 23: 22), the sign of the lower z lost (mu + 0.5 sigma = 19: 17)
Q('f22q50', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(\mu,\,\sigma^2)$ على أطوال ثمار الخيار (بالسنتيمتر) في إحدى المزارع. إذا كانت أطوال $30.85\%$ من الثمار تقلّ عن $19$ ، وأطوال $6.68\%$ منها تزيد على $23$ ، فإنّ قيمة الوسط الحسابي $\mu$ هي:",
  [O('20', 20), O('21', 21), O('22', 22), O('17', 17)],
  r"$P(Z<z_1)=0.3085 \Rightarrow P(Z<-z_1)=0.6915 \Rightarrow z_1=-0.5$ ، و $P(Z<z_2)=1-0.0668=0.9332 \Rightarrow z_2=1.5$" "\n"
  r"$\mu-0.5\sigma=19$ ، $\mu+1.5\sigma=23$ ، وبالطرح: $2\sigma=4 \Rightarrow \sigma=2$ ، إذن $\mu=19+0.5(2)=20$",
  truth=lambda: (lambda z1_, z2_: solve([mu22 - z1_*sg22 - 19, mu22 + z2_*sg22 - 23], [mu22, sg22], dict=True)[0][mu22])(
      zclosest(1 - R(3085, 10000), ZS22), zclosest(1 - R(668, 10000), ZS22)),
  tag='التوزيع الطبيعي: إيجاد الوسط والانحراف'),
]
