"""Full-year mock paper 37, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses; BOOK gap = an idea of the 2008
student book that papers 1-30 do not ask (BOOK_GAPS.md)."""
from s2_helpers import *
from u6_helpers import poly_fig, pair_opt, on_line, par
from u7_helpers import ztable, emp_fig, emp, Ph
from fy_helpers import *

aq_37 = Symbol('a')
kr_37 = Symbol('k', real=True)
tq_37 = Symbol('t')
BIN_37, GEO_37 = Symbol('Bin'), Symbol('Geo')                 # item 47: the two distributions as option values
A38_37 = V(6, 2, -3)                                         # item 38: the point of the sphere centred at O (r = 7)
PG40_37 = {'A': (0.0, 0.0), 'B': (3.4, 0.0), 'C': (4.5, 1.9), 'D': (1.1, 1.9), 'M': (2.825, 0.475)}   # M = B + (1/4)(D - B)
ZS37 = (R(3, 5), 1, R(6, 5), 2)                              # the table of item 48 (the only table item of this half)

B37_2 = [
# ---------------- unit 6
# [bg6.1-2] BOOK gap (not in papers 1-30): a sphere centred at the origin through a given point A: is a point inside, on or
# outside it (|OP| compared with r = |OA|); book S2 p. 123 ex. 43 (أكتشف الخطأ: A(7, -3, 3), B(2, -8, -1)); template 2024s #14 /
# f9q38 (the magnitude of a position vector, |OM|): A(6, 2, -3), r = 7, r^2 = 49; options = four points by their squared distance:
# (-4, 5, 2) inside (45), (2, -3, 6) ON the sphere (49: inside and on confused), (5, 1, -5) outside although each coordinate is
# smaller than A's (51: coordinates compared instead of distances), (7, 3, -2) outside next to A (62: the centre taken as A)
IndexQ('f37q38', U6[1], 'medium',
  r"إذا كانت النقطة $A(6,\,2,\,-3)$ تقع على كرة مركزها نقطة الأصل، فأيُّ النقاط الآتية تقع داخل الكرة؟",
  [pt_opt(-4, 5, 2), pt_opt(2, -3, 6), pt_opt(5, 1, -5), pt_opt(7, 3, -2)],
  r"نصف قطر الكرة: $r=|\overrightarrow{OA}|=\sqrt{36+4+9}=\sqrt{49}=7$ ، والنقطة $P$ داخل الكرة إذا كان $|\overrightarrow{OP}|<7$ ، أي $|\overrightarrow{OP}|^2<49$" "\n"
  r"$(-4,\,5,\,2)$: $16+25+4=45<49$ ، فهي داخل الكرة (أمّا $(2,-3,6)$ فعليها: $49$ ، و $(5,1,-5)$: $51$ و $(7,3,-2)$: $62$ فخارجها)",
  truth=lambda vals: only(vals, lambda P_: sum(c_**2 for c_ in P_) < A38_37.dot(A38_37)),
  tag='الكرة: موقع نقطة بالنسبة إلى كرة'),
# [bg6.1-5] BOOK gap (not in papers 1-30): a magnitude equation that is a full quadratic (the unknown in every component and a
# linear term that does not cancel, so the two roots are unrelated); book S2 p. 122 ex. 41 (|<u - 3, u + 1, u - 2>| = 17 -> 11,
# -25/3); template 2024 #15 (v = <a, a - 1, a + 1>, |v| = sqrt 5; there the cross terms cancel, options +-k): v = <a + 1, a - 2, a>,
# |v| = sqrt 13 -> 3a^2 - 2a + 5 = 13 -> 3a^2 - 2a - 8 = 0 -> a = 2 or -4/3 (published: one unknown coordinate f4q39, f6q39,
# cross terms that cancel f13q42); options = list of pairs from nameable slips: the right roots, the roots' signs reversed (the
# middle term of (a - 2)^2 dropped gives 3a^2 + 2a - 8 = 0 too), every middle term dropped (3a^2 + 5 = 13: +-2 sqrt6/3), the 3 of
# 3a^2 lost (a^2 - 2a - 8 = 0: 4, -2)
Q('f37q39', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{v}}=\langle a+1,\,a-2,\,a\rangle$ ، وكان: $|\vec{\mathbf{v}}|=\sqrt{13}$ ، فإنّ قِيَم الثابت $a$ هي:",
  [pair_opt(r'2,\ -\frac{4}{3}', 2, -R(4, 3)), pair_opt(r'-2,\ \frac{4}{3}', -2, R(4, 3)), pair_opt(r'\pm\frac{2\sqrt{6}}{3}', 2*sqrt(6)/3, -2*sqrt(6)/3),
   pair_opt(r'4,\ -2', 4, -2)],
  r"$|\vec{\mathbf{v}}|^2=(a+1)^2+(a-2)^2+a^2=\left(a^2+2a+1\right)+\left(a^2-4a+4\right)+a^2=3a^2-2a+5$" "\n"
  r"$3a^2-2a+5=13 \Rightarrow 3a^2-2a-8=0 \Rightarrow (3a+4)(a-2)=0 \Rightarrow a=2$ أو $a=-\dfrac43$",
  truth=lambda: FiniteSet(*solve(Eq(V(aq_37 + 1, aq_37 - 2, aq_37).dot(V(aq_37 + 1, aq_37 - 2, aq_37)), 13), aq_37)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [v3d] 2025s #19: parallelogram with a, b on the sides, a point on a diagonal in a given ratio, a vector = k(...) -> k; published
# configurations (every vertex-to-the-other-diagonal vector): DM with M on AC (f6q41), CM with M on DB (n8q22), GN with N on HF
# (u6e5q6), AM with M on BD (f20q39), BN with N on AC (f24q38); here ANOTHER QUESTION on the same object, the model read backwards
# (as 2026 #44 asks a ratio, XW : WZ = k : 1, from vectors in a parallelogram figure):
# the vector MC from M on BD to the vertex C is given, MC = (1/4)a + (3/4)b, and the RATIO BM:MD is asked (BM = t BD, MC = t a +
# (1 - t) b -> t = 1/4 -> 1:3); options = 2x2 grid: part to part or part to the whole diagonal (1:4) x BM's share first or MD's
# (3:1, 3:4)
Q('f37q40', U6[1], 'medium',
  r"في الشكل الآتي $ABCD$ متوازي أضلاع، فيه: $\overrightarrow{AB}=\vec{\mathbf{a}}$ ، $\overrightarrow{AD}=\vec{\mathbf{b}}$. إذا كانت النقطة $M$ تقع على القطر $\overline{BD}$ ، وكان: $\overrightarrow{MC}=\dfrac14\vec{\mathbf{a}}+\dfrac34\vec{\mathbf{b}}$ ، فإنّ النسبة $BM:MD$ هي:",
  [T(r'$1:3$', R(1, 3)), T(r'$3:1$', 3), T(r'$1:4$', R(1, 4)), T(r'$3:4$', R(3, 4))],
  r"نكتب $\overrightarrow{BM}=t\,\overrightarrow{BD}=t(\vec{\mathbf{b}}-\vec{\mathbf{a}})$ ، فيكون $\overrightarrow{MC}=\overrightarrow{MB}+\overrightarrow{BC}=-t(\vec{\mathbf{b}}-\vec{\mathbf{a}})+\vec{\mathbf{b}}=t\vec{\mathbf{a}}+(1-t)\vec{\mathbf{b}}$" "\n"
  r"بالمقارنة: $t=\dfrac14$ ، أي $BM=\dfrac14BD$ و $MD=\dfrac34BD$ ، إذن $BM:MD=1:3$",
  truth=lambda: (lambda t_: t_/(1 - t_))(solve(list(Matrix([1, 1]) - Matrix([1 - tq_37, tq_37]) - Matrix([R(1, 4), R(3, 4)])), tq_37)[tq_37]),
  figure=figure('f37q40', poly_fig(PG40_37, [('B', 'C'), ('D', 'C'), ('B', 'D')],
                                   [('A', 'B', r'$\vec{\mathbf{a}}$', (0.0, -0.32)), ('A', 'D', r'$\vec{\mathbf{b}}$', (-0.4, 0.0))],
                                   {'A': (-0.22, -0.22), 'B': (0.06, -0.24), 'C': (0.08, 0.04), 'D': (-0.2, 0.06), 'M': (-0.05, -0.3)},
                                   dashed=[('M', 'C')]), 3.6, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [n30-41] NEW idea (not in papers 1-10; first form f30q41): the magnitude of a scalar multiple, |k v| = |k| |v| = m -> the two
# values of k; source: as f30q41 (the 2008 book, u6-l1, properties of the magnitude); template 2024s #15 / 2024 #15 (a magnitude
# with an unknown, the options mirrored pairs); published: m given as a number (f30q41: |v| = 6, |kv| = 18; f12q39: v = AB, |kAB| =
# 36); here m is the magnitude of a SECOND vector, |k v| = |w| (v = 2i - j + 2k, |v| = 3; w = 4i + 8j - k, |w| = 9) -> k = +-3, in
# i, j, k notation; options = 2x2 grid of +- pairs: |w|/|v| (right) or the division inverted (+-1/3) x the square root of k^2 = 9
# taken or forgotten (+-9, +-1/9)
Q('f37q41', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{v}}=2\hat{i}-\hat{j}+2\hat{k}$ ، $\vec{\mathbf{w}}=4\hat{i}+8\hat{j}-\hat{k}$ ، وكان: $|k\vec{\mathbf{v}}|=|\vec{\mathbf{w}}|$ ، حيث $k$ ثابت، فإنّ قِيَم $k$ هي:",
  [pair_opt(r'\pm 3', -3, 3), pair_opt(r'\pm\frac{1}{3}', -R(1, 3), R(1, 3)), pair_opt(r'\pm 9', -9, 9), pair_opt(r'\pm\frac{1}{9}', -R(1, 9), R(1, 9))],
  r"$|\vec{\mathbf{v}}|=\sqrt{4+1+4}=3$ ، $|\vec{\mathbf{w}}|=\sqrt{16+64+1}=\sqrt{81}=9$" "\n"
  r"$|k\vec{\mathbf{v}}|=|k|\,|\vec{\mathbf{v}}|=3|k|=9 \Rightarrow |k|=3 \Rightarrow k=\pm3$",
  truth=lambda: FiniteSet(*solve(kr_37**2*V(2, -1, 2).dot(V(2, -1, 2)) - V(4, 8, -1).dot(V(4, 8, -1)), kr_37)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [L1] 2026 #38: the line through a position vector parallel to v, the four options naming their own lines r, m, n, p; earlier
# uses: f4q42, f5q43, f9q42, f13q43, f14q43, f15q42, f21q43, f27q43 (the missing component always in the POSITION vector: one of i,
# j, k, two of them (3k), or the same one in both); here the position vector is complete, -3i + 4j + k, and only the DIRECTION
# has a missing component, v = 5i - 2k (its j); options = the model's grid: point and direction swapped x the missing j of v put
# in the last slot (<5, -2, 0>)
IndexQ('f37q42', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المتجه: $\vec{\mathbf{v}}=5\hat{i}-2\hat{k}$ ، ويمرّ بالنقطة $A$ التي متجه موقعها: $-3\hat{i}+4\hat{j}+\hat{k}$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [named_line('m', (-3, 4, 1), (5, 0, -2)), named_line('p', (5, 0, -2), (-3, 4, 1)),
   named_line('r', (-3, 4, 1), (5, -2, 0)), named_line('n', (5, -2, 0), (-3, 4, 1))],
  r"متجه موقع النقطة: $\langle -3,\,4,\,1\rangle$ ، ومتجه الاتجاه: $5\hat{i}-2\hat{k}=\langle 5,\,0,\,-2\rangle$ (مركبة $\hat{j}$ صفر)" "\n"
  r"$\vec{\mathbf{m}}=\langle -3,\,4,\,1\rangle+t\langle 5,\,0,\,-2\rangle$",
  truth=lambda vals: only(vals, lambda ln: on_line((-3, 4, 1), ln) and par(ln[1], (5, 0, -2))),
  tag='معادلة المستقيم في الفضاء'),
# [bg6.2-8] BOOK gap (not in papers 1-30): the points of a line at a given distance from the ORIGIN, |r0 + t d| = D (a quadratic in
# t); book S2 p. 140 ex. 40 (تحدٍّ: distance 29 -> t = 9, (12, 16, 21)); template 2024 #18 / 2026r #14 (a vector of a given magnitude
# along v), as f23q43 (the distance from the line's own point, |t||d| = D): r = <5, 2, 4> + t<-2, 1, 2>, r0 . d = 0 so the quadratic
# has no linear term, |r|^2 = 45 + 9t^2 = 81 -> t = +-2, t > 0 -> (1, 4, 8); options = the right point, t = -2 (the condition
# ignored: (9, 0, 0)), the distance measured from the line's point (3|t| = 9, t = 3: (-1, 5, 10)), t d alone (the line's point
# forgotten: (-4, 2, 4))
Q('f37q43', U6[2], 'hard',
  r"النقطة الواقعة على المستقيم: $\vec{\mathbf{r}}=\langle 5,\,2,\,4\rangle+t\langle -2,\,1,\,2\rangle$ ، والتي تبعد $9$ وحدات عن نقطة الأصل، حيث $t>0$ ، هي:",
  [pt_opt(1, 4, 8), pt_opt(9, 0, 0), pt_opt(-1, 5, 10), pt_opt(-4, 2, 4)],
  r"النقطة على المستقيم: $(5-2t,\ 2+t,\ 4+2t)$ ، ومربّع بعدها عن نقطة الأصل: $(5-2t)^2+(2+t)^2+(4+2t)^2=45+9t^2$" "\n"
  r"$45+9t^2=81 \Rightarrow t^2=4 \Rightarrow t=\pm2$ ، و $t>0$ ، إذن $t=2$ والنقطة $(1,\,4,\,8)$",
  truth=lambda: (lambda t_: T3(V(5, 2, 4) + t_*V(-2, 1, 2)))(
      [r_ for r_ in solve((V(5, 2, 4) + tq_37*V(-2, 1, 2)).dot(V(5, 2, 4) + tq_37*V(-2, 1, 2)) - 81, tq_37) if r_ > 0][0]),
  tag='نقطة على مستقيم على بعد معلوم'),
# [D5] 2026 #45: triangle area from two side vectors whose dot product is zero (the right angle not stated); earlier uses: f3q45
# (AC & BC, both into C), f4q45 (AB & AC), f5q44 (BA & BC, the model's), f19q44 (CA & CB), f22q45 (AB & BC head to tail at B), and AB
# & CB; here the two sides head to tail at C, BC and CA (BC . CA = 0, so the angle C is right); legs 10 and 17 (published: 6 & 12,
# 6 & 9, 6 & 15, 7 & 14, 9 & 18, 9 & 12, 3 & 12, 10 & 13, 11 & 22, 12 & 15); options = the model's list: (1/2)|BC||CA| = 85,
# without the 1/2 (170), the two lengths added (27), |CA| taken as the sum of its components (12 + 9 + 8 = 29: 145)
Q('f37q44', U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{BC}=\langle 6,\,-8,\,0\rangle$ ، $\overrightarrow{CA}=\langle 12,\,9,\,8\rangle$ ، فإنّ مساحته بالوحدات المربعة تساوي:",
  [O('85', 85), O('170', 170), O('27', 27), O('145', 145)],
  r"$\overrightarrow{BC}\cdot\overrightarrow{CA}=72-72+0=0$ ، و $\overrightarrow{CB}\cdot\overrightarrow{CA}=-\overrightarrow{BC}\cdot\overrightarrow{CA}=0$ ، إذن الزاوية $C$ قائمة" "\n"
  r"$|\overrightarrow{BC}|=\sqrt{36+64}=10$ ، $|\overrightarrow{CA}|=\sqrt{144+81+64}=\sqrt{289}=17$ ، والمساحة $\dfrac12\times10\times17=85$",
  truth=V(6, -8, 0).cross(V(12, 9, 8)).norm()/2, tag='مساحة مثلث باستعمال الضرب القياسي'),
# [D8] E (expected; the book: the angle between two vectors given by components), template 2025 #20; published: special angles
# only, 45 degrees (f10q45), 2pi/3 (f5q45), 30 degrees (f16q45), 3pi/4 (f30q44), whose sign x reference-angle grids already cover
# every special-angle option set a natural slip gives; here another question on the same object, the book's form for an angle
# that is not special: cos(theta) itself (n3q24 asks it with u = <1, -2, 2> and -4/9; other vectors here), u = <2, 2, 1>,
# v = <1, -8, -4>, u . v = -18, |u| = 3, |v| = 9 -> cos(theta) = -2/3; options = 2x2 grid: the sign of the dot product kept or lost x
# the magnitudes with their square roots or without them (|u|^2 |v|^2 = 9 x 81: -18/729 = -2/81)
Q('f37q45', U6[3], 'medium',
  r"إذا كانت $\theta$ هي الزاوية بين المتجهين: $\vec{\mathbf{u}}=\langle 2,\,2,\,1\rangle$ و $\vec{\mathbf{v}}=\langle 1,\,-8,\,-4\rangle$ ، فإنّ $\cos\theta$ يساوي:",
  [O(r'-\frac{2}{3}', -R(2, 3)), O(r'\frac{2}{3}', R(2, 3)), O(r'-\frac{2}{81}', -R(2, 81)), O(r'\frac{2}{81}', R(2, 81))],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=2-16-4=-18$ ، $|\vec{\mathbf{u}}|=\sqrt{4+4+1}=3$ ، $|\vec{\mathbf{v}}|=\sqrt{1+64+16}=9$" "\n"
  r"$\cos\theta=\dfrac{-18}{3\times9}=-\dfrac{2}{3}$",
  truth=lambda: cos(ang((2, 2, 1), (1, -8, -4))), tag='الزاوية بين متجهين'),
# ---------------- unit 7
# [bg7.1-2] BOOK gap (not in papers 1-30): the expected number of trials BEFORE the first success, E(X) - 1 = (1 - p)/p; book S2
# pp. 165-166 Example 3 (5 %: E = 20, so 19 visitors before) and p. 199 end-of-unit 22 (20 %: 4 students before); template 2023s #23
# (E(X) of a geometric variable in a context; options 1/p, p, q/p, 1/q), turned round: q/p is now the answer (published: E(X) =
# 1/p with q/p as a decoy, f11q46, f23q46): a researcher asks passers-by until the first agrees to fill in a questionnaire, p = 1/4
# -> 3 before, asked with the book's verb (p. 199: "before COMING ACROSS the first student") so the one who agrees is plainly not counted; options =
# 2x2 grid: the one who agrees counted (1/p = 4) or not (q/p = 3) x the ratio inverted (p, p/q)
Q('f37q46', U7[1], 'easy',
  r"تقف باحثة عند مدخل مركز تجاري، وتسأل المارّة واحدًا تلو الآخر إن كانوا يرغبون في تعبئة استبانة، حتى يوافق أحدهم. إذا كان احتمال موافقة أيّ شخص تسأله $\dfrac{1}{4}$ ، وكانت إجابات الأشخاص مستقلة، فإنّ العدد المتوقَّع للأشخاص الذين تسألهم الباحثة قبل أن تصادف أوّل شخص يوافق هو:",
  [O('3', 3), O('4', 4), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{1}{4}', R(1, 4))],
  r"$X$: عدد الأشخاص الذين تسألهم حتى أوّل موافقة (مع الموافِق)، $X\sim Geo\left(\frac14\right)$ ، و $E(X)=\dfrac{1}{p}=4$" "\n"
  r"عدد الذين تسألهم قبل أوّل موافِق هو $X-1$ ، والعدد المتوقَّع: $E(X)-1=4-1=3=\dfrac{1-p}{p}$",
  truth=lambda: summation((Symbol('j_') - 1)*geo(R(1, 4), Symbol('j_')), (Symbol('j_'), 1, oo)),
  tag='التوزيع الهندسي: التوقع والاحتمال'),
# [n26-47] NEW idea (not in papers 1-10; first form f26q47): the distribution of X with its parameters from a context (a fixed
# number n of independent trials, X = the number of successes -> B(n, p)); source: as f26q47 (the 2008 book, unit 7 lesson 1,
# writing X ~ B(n, p) and X ~ Geo(p) from a context); template 2025 #21 (which experiment is geometric); published: the rate given
# as a percentage, X counting it (f26q47: 30 %, B(12, 0.3)) or its complement (f17q47: 90 % protected, X the unprotected); here p
# is read from a RATIO of two groups, walkers to bus riders 2 : 3 -> p = 2/5, 10 pupils -> B(10, 2/5); options = 2x2 grid:
# binomial or geometric x p = 2/5 (part to the whole) or the ratio 2 : 3 read as p = 2/3 (part to part)
Q('f37q47', U7[1], 'easy',
  r"تأتي طالبات إحدى المدارس إليها إمّا سيرًا على الأقدام وإمّا بالحافلة، والنسبة بين عدد اللواتي يأتين سيرًا وعدد اللواتي يأتين بالحافلة $2:3$. إذا اختيرت $10$ طالبات من المدرسة عشوائيًّا، وكان المتغيّر العشوائي $X$ يدلّ على عدد اللواتي يأتين سيرًا على الأقدام منهنّ، فإنّ توزيع المتغيّر العشوائي $X$ هو:",
  [T(r'$X\sim B\left(10,\,\frac{2}{5}\right)$', Tuple(BIN_37, 10, R(2, 5))), T(r'$X\sim B\left(10,\,\frac{2}{3}\right)$', Tuple(BIN_37, 10, R(2, 3))),
   T(r'$X\sim Geo\left(\frac{2}{5}\right)$', Tuple(GEO_37, R(2, 5))), T(r'$X\sim Geo\left(\frac{2}{3}\right)$', Tuple(GEO_37, R(2, 3)))],
  r"عدد المحاولات ثابت ($n=10$ طالبات)، والمحاولات مستقلة، ولكلٍّ منها نتيجتان، و $X$ يعدّ النجاحات (تأتي سيرًا)" "\n"
  r"من كلّ $2+3=5$ طالبات تأتي $2$ سيرًا، فاحتمال النجاح $p=\dfrac{2}{5}$ ، إذن $X\sim B\left(10,\,\frac25\right)$",
  truth=lambda: (lambda w_, b_: Tuple(BIN_37, 10, R(w_, w_ + b_)))(2, 3),
  tag='تحديد توزيع المتغير العشوائي ومعلمتيه'),
# [n25-48] NEW idea (not in papers 1-10; first form f25q48): the expected NUMBER of individuals, N x P(...), with the normal table;
# source: as f25q48 (the 2008 book, the normal distribution: the expected number of individuals); template 2026 #48 (a probability
# with the short table, a value below the mean); published: the upper tail (f25q48), the lower tail (f16q49), an interval symmetric
# about the mean (f20q49), an interval across the mean (f29q50), both ends above the mean (f32q49); here the LARGER side of a value
# below the mean, P(X > a) with a < mu: the weekly data use of 1500 internet subscribers, N(16, 4) GB (N(12, 4) is f2q49), more
# than 13.6 GB -> z = -1.2, P = P(Z < 1.2) = 0.8849 -> 1327 (the only table item of this half, so the table is in the stem);
# options = 2x2 grid: the side asked or its complement (173) x z right or the variance used as sigma (z = -0.6: 1089, 411)
Q('f37q48', U7[2], 'medium',
  r"تتبع كمية البيانات التي يستهلكها المشترك أسبوعيًّا (بالغيغابايت) لدى إحدى شركات الإنترنت التوزيع الطبيعي $N(16,\,4)$. إذا كان لدى الشركة $1500$ مشترك، فإنّ العدد المتوقَّع للمشتركين الذين يزيد استهلاكهم الأسبوعي على $13.6\ \text{GB}$ تقريبًا هو:" + ztable(*ZS37),
  [O('1327', 1327), O('173', 173), O('1089', 1089), O('411', 411)],
  r"$\sigma=\sqrt4=2$ ، و $z=\dfrac{13.6-16}{2}=-1.2$" "\n"
  r"$P(X>13.6)=P(Z>-1.2)=P(Z<1.2)=0.8849$ ، والعدد المتوقَّع: $1500\times0.8849\approx1327$ مشتركًا",
  truth=lambda: round(1500*(1 - Ph(R(136 - 160, 10)/sqrt(4)))),
  tag='التوزيع الطبيعي: العدد المتوقع من الجدول'),
# [N2] 2023 #24 family (2024 #23): the empirical rule with the curve figure and the note; published forms: percentages and counts
# in bands above the mean or across it (f1q48, f6q48, f7q48, f28q48), one side in words (f10q48), outside mu +- sigma (f18q49),
# sigma from the 95 % / 68 % interval or one tail (f9q49, f14q49, f32q50), a value (f4q48), the mean (f26q48); here a PERCENTAGE
# with BOTH ends BELOW the mean over TWO bands, mu - 3 sigma to mu - sigma (a percentage, not a count: item 48 already asks an
# expected number): the monthly salaries of a company's employees (no item uses salaries), N(600, 50^2) dinars, between 450 and
# 550 -> 2.35 % + 13.5 % = 15.85 %; options = 2x2 grid: both bands or the band next to mu - sigma only (13.5 %) x the interval or
# its complement (84.15 %, 86.5 %)
Q('f37q49', U7[2], 'medium',
  r"تتبع الرواتب الشهرية لموظفي إحدى الشركات التوزيع الطبيعي $N(600,\,50^2)$ ، حيث الراتب بالدينار. النسبة المئوية للموظفين الذين تتراوح رواتبهم بين $450$ و $550$ دينارًا هي:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O(r'15.85\%', R(1585, 100)), O(r'13.5\%', R(135, 10)), O(r'84.15\%', R(8415, 100)), O(r'86.5\%', R(865, 10))],
  r"$450=600-3(50)=\mu-3\sigma$ ، و $550=600-50=\mu-\sigma$" "\n"
  r"من الشكل: $P(\mu-3\sigma<X<\mu-\sigma)=2.35\%+13.5\%=15.85\%$",
  truth=lambda: 100*emp(-3, -1), figure=figure('f37q49', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [n24-48] NEW idea (not in papers 1-10; first form f24q48): the value with the same standard value z in a second normal
# distribution; source: as f24q48 (the 2008 book, the standard value z = (x - mu)/sigma, comparing two values); template 2024 #24
# (the standard value of a given x); published: the matched value above the mean (f24q48, marks) and below it (f12q48, a child's
# heights), the second mean (f16q48), the second variance (f29q49), always stated as "the same z"; here the link is given as EQUAL
# PERCENTAGES below the two values (the same area to the left means the same z): the reading speeds of grade 6 and grade 10 pupils,
# N(120, 225) and N(175, 400) words per minute (N(200, 400) with 176 and 224 is n4q29), 102 -> z = -1.2 -> 175 - 1.2(20) = 151;
# options = 2x2 grid: the sign of z kept or lost (199) x the distance from the mean scaled by the sigmas (24) or kept (18: 157, 193)
Q('f37q50', U7[2], 'medium',
  r"تتبع سرعة القراءة (بالكلمة في الدقيقة) لدى طلبة الصف السادس التوزيع الطبيعي $N(120,\,225)$ ، ولدى طلبة الصف العاشر التوزيع الطبيعي $N(175,\,400)$. إذا كانت نسبة طلبة الصف السادس الذين تقلّ سرعة قراءتهم عن $102$ كلمة في الدقيقة تساوي نسبة طلبة الصف العاشر الذين تقلّ سرعة قراءتهم عن $v$ كلمة في الدقيقة، فإنّ قيمة $v$ هي:",
  [O('151', 151), O('199', 199), O('157', 157), O('193', 193)],
  r"النسبتان متساويتان، فللقيمتين القيمة المعيارية نفسها: $z=\dfrac{102-120}{\sqrt{225}}=\dfrac{-18}{15}=-1.2$" "\n"
  r"$v=\mu+z\sigma=175+(-1.2)(20)=175-24=151$",
  truth=lambda: 175 + R(102 - 120, 15)*sqrt(400), tag='التوزيع الطبيعي: القيمة المعيارية والمقارنة'),
]
