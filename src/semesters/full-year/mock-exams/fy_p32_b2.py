"""Full-year mock paper 32, items 38-50 (units 6-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses; BOOK gap = an idea of the 2008 book
that papers 1-30 do not ask (BOOK_GAPS.md)."""
from s2_helpers import *
from u6_helpers import poly_fig, vopt, va, vb
from u7_helpers import zclosest, emp_fig, emp
from fy_helpers import *
import numpy as np

aq_32, bq_32, kq_32, tq_32 = symbols('a b k t')
mq_32 = Symbol('m', positive=True)
P39_32 = (0, -5, 0)                                                   # item 39: the point on an axis
A40_32, B40_32 = V(3, 1, -2), V(7, -5, 4)                             # item 40: C(k - 1, k + 2, -5) on the line AB
TZ41_32 = {'A': (1.0, 2.0), 'B': (3.2, 2.0), 'C': (4.4, 0.0), 'D': (0.0, 0.0)}   # item 41: DC = 2 AB
U42_32, W42_32 = V(1, 2, -2), V(-1, 1, 2)                             # item 42: v = a U + b W along the positive y-axis
ZS32 = (R(1, 4), R(73, 100), R(74, 100), R(5, 4))                     # the one table of items 48 and 49


def where32(loc, p_):
    """f32q39: does the point p_ lie on the place loc = ('axis', 'y') or ('plane', 'xz')?"""
    kind_, nm_ = loc
    if kind_ == 'axis':
        return all(p_[j_] == 0 for j_ in range(3) if 'xyz'[j_] != nm_)
    return all(p_[j_] == 0 for j_ in range(3) if 'xyz'[j_] not in nm_)


def panels32(angles):
    """f32q44: four panels (1)-(4) as u6_helpers.sign_panels (u along the horizontal, v at the marked angle), with the two
    extreme cases drawn too: 0 degrees (v shorter, on u's ray) and 180 degrees (v opposite, a half-circle arc)"""
    def draw(fig, ax):
        ax.axis('off'); ax.set_aspect('equal')
        L = 1.7
        for i, th_ in enumerate(angles):
            cx, cy = (i % 2)*5.8, -(i // 2)*3.4
            a1 = np.radians(th_)
            for ang_, lab, len_ in ((0.0, 'u', L), (a1, 'v', 1.05 if th_ == 0 else L)):
                end = (cx + len_*np.cos(ang_), cy + len_*np.sin(ang_))
                ax.annotate('', xy=end, xytext=(cx, cy), arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.6))
                pos = (cx + len_, cy + 0.42) if (th_ == 0 and lab == 'v') else \
                    (cx + (len_ + 0.32)*np.cos(ang_), cy + (len_ + 0.32)*np.sin(ang_))
                ax.text(*pos, r'$\vec{\mathbf{' + lab + '}}$', fontsize=12, color='#1f5fbf', ha='center', va='center')
            if th_ == 90:
                s_ = 0.28
                ax.plot([cx + s_, cx + s_, cx], [cy, cy + s_, cy + s_], color='#d04a1a', lw=1.2)
            elif th_ == 0:
                ax.text(cx + 0.55, cy - 0.32, r'$0^\circ$', fontsize=11, color='#d04a1a', ha='center', va='center')
            else:
                arc = np.linspace(0, a1, 60)
                ax.plot(cx + 0.5*np.cos(arc), cy + 0.5*np.sin(arc), color='#d04a1a', lw=1.2)
                ax.text(cx + 0.95*np.cos(a1/2), cy + 0.95*np.sin(a1/2), f'${th_}^\\circ$', fontsize=11,
                        color='#d04a1a', ha='center', va='center')
            ax.plot(cx, cy, 'o', color='#222', ms=3)
            ax.text(cx, cy - 0.75, f'$({i + 1})$', fontsize=12, ha='center', va='center')
        ax.set_xlim(-2.5, 8.3); ax.set_ylim(-4.6, 2.3)
    return draw


B32_2 = [
# ---------------- unit 6
# [v2b] 2024 #20: two parallel vectors with an unknown in each -> a + b; published and used unknown places (u_x, v_z), (u_y, v_x),
# (u_y, v_z), (u_z, v_x) f16q39, (u_x, v_y) f25q41, and every earlier use has a NEGATIVE ratio (-2 f9q39, -3 f16q39, -1/2 f25q41); here
# the last place, (u_z, v_y), and a POSITIVE ratio read from the x components, v = 3u: u = <2, -3, a - 1>, v = <6, b + 2, 12> ->
# b = -11, a = 5; options = list of nameable slips as the earlier uses: a + b, both constants moved without their sign change
# (b = -7, a = 3), a - b, one unknown only (b)
Q('f32q38', U6[1], 'medium',
  r"إذا كان المتجهان: $\vec{\mathbf{u}}=\langle 2,\,-3,\,a-1\rangle$ ، $\vec{\mathbf{v}}=\langle 6,\,b+2,\,12\rangle$ متوازيين، فإنّ قيمة $a+b$ هي:",
  [O('-6', -6), O('-4', -4), O('16', 16), O('-11', -11)],
  r"من المركبة الأولى: $6=3(2)$ ، إذن $\vec{\mathbf{v}}=3\vec{\mathbf{u}}$" "\n"
  r"$b+2=3(-3)=-9 \Rightarrow b=-11$ ، و $12=3(a-1) \Rightarrow a-1=4 \Rightarrow a=5$ ، إذن $a+b=-6$",
  truth=lambda: (lambda s_: s_[aq_32] + s_[bq_32])(solve(list(V(2, -3, aq_32 - 1).cross(V(6, bq_32 + 2, 12))), [aq_32, bq_32], dict=True)[0]),
  tag='توازي المتجهات وإيجاد ثابت'),
# [v12] 2023s #14: a point and the coordinate planes and axes; published: one zero coordinate, so a plane (which of four
# points lies in the yz plane f7q41, the place of P(6, -3, 0) f14q41, an unknown with the plane given f26q38); here another
# question on the same object, a point with TWO zero coordinates, (0, -5, 0), which lies on an AXIS (the y-axis); options =
# the model's planes and axes: the y-axis, the plane named by the two zero coordinates (xz: the trap, the mirror of f14q41's
# axis of the zero coordinate), the two other axes
IndexQ('f32q39', U6[1], 'easy',
  r"النقطة $(0,\,-5,\,0)$ في نظام الإحداثيات ثلاثي الأبعاد تقع على:",
  [T(r'المحور $y$', ('axis', 'y')), T(r'المستوى $xz$', ('plane', 'xz')), T(r'المحور $x$', ('axis', 'x')), T(r'المحور $z$', ('axis', 'z'))],
  r"الإحداثيان $x$ و $z$ صفران، والإحداثي $y$ وحده غير صفري ($-5$)، فالنقطة على المحور $y$ (في الجزء السالب منه)." "\n"
  r"ولا تقع في المستوى $xz$ لأن نقاطه إحداثيها $y$ صفر، و $y=-5\neq0$",
  truth=lambda vals: only(vals, lambda v_: where32(v_, P39_32)), tag='نقطة في مستوى إحداثي'),
# [v15] E (expected: showing that three points are collinear, essays 2023-2025), template 2026 #42 (AB and AC given, the
# unknown in AB); published: one coordinate of C or Q unknown (f8q42, f18q42, f21q41, f12q38), the ratio 3, 4, -2, 1/3;
# here the unknown in TWO coordinates of C, C(k - 1, k + 2, -5), so the ratio is read from the only known component (z:
# -3 = 6t, t = -1/2: C on the other side of A, half as far) and k from x (y agrees); options = list of nameable slips: k,
# the ratio's sign lost (t = 1/2: 6), the ratio forgotten (AC = AB: 8), the ratio inverted (t = -2: -4)
Q('f32q40', U6[1], 'medium',
  r"إذا كانت النقاط: $A(3,\,1,\,-2)$ ، $B(7,\,-5,\,4)$ ، $C(k-1,\,k+2,\,-5)$ تقع على استقامة واحدة، فإنّ قيمة الثابت $k$ هي:",
  [O('2', 2), O('6', 6), O('8', 8), O('-4', -4)],
  r"$\overrightarrow{AB}=\langle 4,\,-6,\,6\rangle$ ، $\overrightarrow{AC}=\langle k-4,\,k+1,\,-3\rangle$ ، ومن المركبة الثالثة: $-3=6t \Rightarrow t=-\dfrac12$" "\n"
  r"$k-4=-\dfrac12(4)=-2 \Rightarrow k=2$ ، وللتحقّق: $k+1=3=-\dfrac12(-6)$ ✔",
  truth=lambda: solve(list((B40_32 - A40_32).cross(V(kq_32 - 1, kq_32 + 2, -5) - A40_32)), kq_32, dict=True)[0][kq_32],
  tag='النقاط على استقامة واحدة'),
# [n21-39] NEW idea (not in papers 1-10; first form f21q39): vectors in a TRAPEZIUM, the parallel sides in a given ratio (parallel vectors in the
# same direction are multiples of each other); source: the 2008 book (vectors in geometric figures, parallel vectors) and its exercises on
# trapezia; template 2024 #14 (triangle OAB, D the midpoint of AB -> OD = (1/2)(a + b)); published: the given vectors on AB and AD from A
# and a vector to a midpoint (AM, M the midpoint of the leg BC, DC = 3 AB in f21q39; AN, N the midpoint of DC, AB = 2 DC in f18q42); here
# another question on the same figure: the given vectors start at D, the vertex of the LONGER side (DA = a, DC = b, DC = 2 AB), and the
# other LEG is asked, BC = BA + AD + DC = -(1/2)b - a + b = -a + (1/2)b; options = 2x2 grid: AB = (1/2)b or the ratio inverted (AB = 2b)
# x BC or CB (the sign)
Q('f32q41', U6[1], 'medium',
  r"في الشكل الآتي $ABCD$ شبه منحرف، فيه: $\overline{AB}\parallel\overline{DC}$ ، و $DC=2AB$. إذا كان: $\overrightarrow{DA}=\vec{\mathbf{a}}$ ، $\overrightarrow{DC}=\vec{\mathbf{b}}$ ، فإنّ $\overrightarrow{BC}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو:",
  [vopt(-va + vb/2), vopt(va - vb/2), vopt(-va - vb), vopt(va + vb)],
  r"$\overrightarrow{AB}$ يوازي $\overrightarrow{DC}$ وفي اتجاهه وطوله نصف طوله، فإنّ $\overrightarrow{AB}=\dfrac12\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{BC}=\overrightarrow{BA}+\overrightarrow{AD}+\overrightarrow{DC}=-\dfrac12\vec{\mathbf{b}}-\vec{\mathbf{a}}+\vec{\mathbf{b}}=-\vec{\mathbf{a}}+\dfrac12\vec{\mathbf{b}}$",
  truth=(lambda A_, B_, C_: C_ - B_)(va, va + vb/2, vb),
  figure=figure('f32q41', poly_fig(TZ41_32, [('A', 'B'), ('B', 'C')],
                                   [('D', 'A', r'$\vec{\mathbf{a}}$', (-0.44, 0.0)), ('D', 'C', r'$\vec{\mathbf{b}}$', (-0.08, -0.38))],
                                   {'A': (-0.24, 0.1), 'B': (0.06, 0.1), 'C': (0.1, -0.22), 'D': (-0.28, -0.24)}), 3.6, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [bg6.2-7] BOOK gap (not in papers 1-30): a vector in the direction of a coordinate axis (two components zero, the third positive and equal
# to the magnitude) -> the constants; book S2 p. 138 ex. 24 (a<3, -5, 6> + b<1, 4, c> along the positive y-axis, |v| = 34); template 2025s #14
# (a combination of two vectors with a vanishing component, f5q40) and 2024 #15 (a magnitude gives the unknown): v = a<1, 2, -2> + b<-1, 1, 2>
# along the positive y-axis with |v| = 9: x = 0 and z = 0 give a = b, y = 3a = 9 -> a = b = 3, a + b = 6; options = 2x2 grid: the positive
# or the negative y-axis (3a = -9) x |v| = 9 used right or as |v|^2 = 9 ((3a)^2 = 9: a = 1)
Q('f32q42', U6[2], 'medium',
  r"إذا كان المتجه: $\vec{\mathbf{v}}=a\langle 1,\,2,\,-2\rangle+b\langle -1,\,1,\,2\rangle$ في اتجاه الجزء الموجب من المحور $y$ ، وكان: $|\vec{\mathbf{v}}|=9$ ، فإنّ قيمة $a+b$ هي:",
  [O('6', 6), O('-6', -6), O('2', 2), O('-2', -2)],
  r"$\vec{\mathbf{v}}=\langle a-b,\ 2a+b,\ -2a+2b\rangle$ ، وفي اتجاه المحور $y$ الموجب: المركبتان $x$ و $z$ صفران: $a-b=0 \Rightarrow b=a$" "\n"
  r"$\vec{\mathbf{v}}=\langle 0,\,3a,\,0\rangle$ ، و $3a=|\vec{\mathbf{v}}|=9$ (موجبة) $\Rightarrow a=3$ ، $b=3$ ، إذن $a+b=6$",
  truth=lambda: (lambda v_: [s_[aq_32] + s_[bq_32] for s_ in solve([v_[0], v_[2], v_.dot(v_) - 81], [aq_32, bq_32], dict=True)
                             if v_[1].subs(s_) > 0][0])(aq_32*U42_32 + bq_32*W42_32),
  tag='المتجهات: إيجاد معاملين'),
# [L2] 2023 #18: a point lies on a line -> a constant; published: the unknown in a coordinate of the POINT (f3q43, f20q42), in all three
# coordinates of the point (f7q42, f16q42), in the line's DIRECTION (f25q42); here the point is the ORIGIN and the unknown is in the line's
# own POINT, r = <a, 8, -12> + t<3, -2, 3> (another question on the object: for which a does the line pass through O): t = 4 from y, z
# confirms, a + 3t = 0 -> a = -12; options = 2x2 grid: t = 4 or the sign slip t = -4 (8 moved without its sign change: -2t = 8) x the
# factor 3 of the direction kept or dropped (a + t = 0); the option set differs from f26q43's (-4, 4, -2, 2, the same lesson)
Q('f32q43', U6[2], 'medium',
  r"إذا كان المستقيم: $\vec{\mathbf{r}}=\langle a,\,8,\,-12\rangle+t\langle 3,\,-2,\,3\rangle$ يمرّ بنقطة الأصل، فإنّ قيمة الثابت $a$ هي:",
  [O('-12', -12), O('12', 12), O('-4', -4), O('4', 4)],
  r"نقطة الأصل على المستقيم: $\langle a+3t,\ 8-2t,\ -12+3t\rangle=\langle 0,\,0,\,0\rangle$" "\n"
  r"من $y$: $8-2t=0 \Rightarrow t=4$ ، ومن $z$ للتحقّق: $-12+3(4)=0$ ✔ ، ومن $x$: $a+3(4)=0 \Rightarrow a=-12$",
  truth=lambda: solve(list(V(aq_32, 8, -12) + tq_32*V(3, -2, 3)), [aq_32, tq_32], dict=True)[0][aq_32],
  tag='نقطة على مستقيم وإيجاد ثابت'),
# [D2] 2023s #20 (its wording: the figure that best shows u, v when u . v has a given sign); published: u . v < 0 (f1q44, f14q44),
# u . v = 0 (f4q44, n7q25), u . v > 0 (u6e7q10, f26q44 with turned panels); here another question on the same object, the EXTREME value
# u . v = -|u||v| (cos theta = -1: opposite directions, 180 degrees), the panels 135, 0, 180 and 90 degrees (the extreme panels drawn too);
# options = the four panels: 180 (right), 135 (negative but not the least value: cos 135 = -root2/2), 0 (the same directions: +|u||v|,
# the sign), 90 (zero)
IndexQ('f32q44', U6[3], 'easy',
  r"إذا كان: $\vec{\mathbf{u}},\ \vec{\mathbf{v}}$ متجهين غير صفريين، وكان: $\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=-|\vec{\mathbf{u}}|\,|\vec{\mathbf{v}}|$ ، فإنّ الشكل الأنسب للتعبير عن المتجهين $\vec{\mathbf{u}},\ \vec{\mathbf{v}}$ هندسيًّا من الأشكال الآتية، هو:",
  [T('الشكل (3)', pi), T('الشكل (1)', 3*pi/4), T('الشكل (2)', 0), T('الشكل (4)', pi/2)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=|\vec{\mathbf{u}}||\vec{\mathbf{v}}|\cos\theta=-|\vec{\mathbf{u}}||\vec{\mathbf{v}}|$ ، إذن $\cos\theta=-1$ و $\theta=180^\circ$: المتجهان متعاكسان في الاتجاه، وهذا الشكل (3)." "\n"
  r"أمّا $135^\circ$ فجيب تمامها سالب لكنه $-\dfrac{\sqrt2}{2}$ لا $-1$ ، و $0^\circ$ تعطي $+|\vec{\mathbf{u}}||\vec{\mathbf{v}}|$ ، و $90^\circ$ تعطي صفرًا.",
  truth=lambda vals: only(vals, lambda th_: bool(cos(th_) == -1)),
  figure=figure('f32q44', panels32([135, 0, 180, 90]), 4.4, 3.0), tag='إشارة الضرب القياسي من الشكل'),
# [D6] 2024s #20: |b| from the angle, the dot product and |a|; published: 30 degrees twice, 45 (f8q45), 60 (f11q45, u6e2q11), 135 degrees
# (f28q45), 2 pi/3 in radians (paper 26), |a| always given; here another question on the same formula: the two vectors have EQUAL unknown
# magnitudes, |a| = |b|, the angle pi/3 in radians and a . b = 8 -> |a|^2 (1/2) = 8, |a| = 4; options = the list of f11q45: right, cos
# ignored (|a|^2 = 8: 2 root2), multiplied by cos instead of divided (|a|^2 = 4: 2), the square root not taken (16)
Q('f32q45', U6[3], 'medium',
  r"إذا كان قياس الزاوية بين المتجهين $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو $\dfrac{\pi}{3}$ ، وكان: $|\vec{\mathbf{a}}|=|\vec{\mathbf{b}}|$ ، $\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=8$ ، فإنّ مقدار المتجه $\vec{\mathbf{a}}$ هو:",
  [O('4', 4), O(r'2\sqrt{2}', 2*sqrt(2)), O('2', 2), O('16', 16)],
  r"$\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=|\vec{\mathbf{a}}||\vec{\mathbf{b}}|\cos\dfrac{\pi}{3}=|\vec{\mathbf{a}}|^2\times\dfrac12$" "\n"
  r"$\dfrac12|\vec{\mathbf{a}}|^2=8 \Rightarrow |\vec{\mathbf{a}}|^2=16 \Rightarrow |\vec{\mathbf{a}}|=4$",
  truth=lambda: solve(mq_32**2*cos(pi/3) - 8, mq_32)[0], tag='الضرب القياسي: إيجاد مقدار متجه'),
# ---------------- unit 7
# [G3] 2023s #23: E(X) of a geometric variable read from a context; published: p given for the awaited event (parking spaces 1/4 f8q46,
# an angler 1/5 f14q46, electric cars 4 % f23q46, Geo(0.125) u7e7q6), counted from two dice (f11q46), E(X) given -> p (f21q46); here the
# percentage given is that of the OTHER outcome (90 % of the passengers carry a ticket) while the awaited event is the first passenger
# WITHOUT a ticket, so p = 1 - 0.9 = 0.1 and E(X) = 10 (a ticket inspector on a train; no G item uses tickets or trains); options = 2x2
# grid: p = 0.1 or the given 0.9 taken as p x 1/p or q/p (the passengers BEFORE the first one without a ticket)
Q('f32q46', U7[1], 'easy',
  r"يفحص مفتّش في أحد القطارات تذاكر الركّاب واحدًا تلو الآخر حتى يجد أوّل راكب لا يحمل تذكرة. إذا كانت نسبة الركّاب الذين يحملون تذاكر $90\%$ ، وكانت حالات الركّاب مستقلّة، فإنّ العدد المتوقَّع للركّاب الذين يفحص المفتّش تذاكرهم هو:",
  [O('10', 10), O(r'\frac{10}{9}', R(10, 9)), O('9', 9), O(r'\frac{1}{9}', R(1, 9))],
  r"$X$ عدد الركّاب الذين تُفحص تذاكرهم حتى أوّل راكب لا يحمل تذكرة، والنجاح هنا ألّا يحمل الراكب تذكرة: $p=1-0.9=0.1$ ، إذن $X\sim Geo(0.1)$" "\n"
  r"$E(X)=\dfrac1p=\dfrac{1}{0.1}=10$",
  truth=1/(1 - R(9, 10)), tag='التوزيع الهندسي: التوقع والاحتمال'),
# [B1] 2026 #47: quality control, 7 chips, 10 % defective, rejected when 2 or more are defective (0.1497); earlier uses: f1q47, f5q47,
# f10q47, f15q47, f20q47, f25q47, f30q47 (the rule named as rejection and rejection asked, as acceptance and acceptance asked, as rejection
# and acceptance asked; samples of 4-10, 5-20 % and 90 % good); here the fourth combination, the rule stated as ACCEPTANCE (at most one
# defective shirt) and the REJECTION asked, P(X >= 2), in a new context (the quality control of a clothing factory; no item uses clothes)
# with a sample size no B1 item uses (12 shirts, 5 % defective); options = the model's four events, 2x2 grid: rejection or acceptance (the event the rule names) x the cut-off
# right or shifted ("at most one" read as "none": P(X = 0), and its complement P(X >= 1))
Q('f32q47', U7[1], 'medium',
  r"يختار قسم ضبط الجودة في أحد مصانع الملابس عيّنة عشوائية مكوّنة من $12$ قميصًا من كلّ دفعة لفحصها، وتُقبَل الدفعة إذا وُجد في العيّنة قميص معيب واحد على الأكثر. إذا كانت نسبة القمصان المعيبة في إنتاج المصنع $5\%$ ، فإنّ احتمال رفض الدفعة تقريبًا هو:",
  [D('0.1184'), D('0.8816'), D('0.4596'), D('0.5404')],
  r"$X$ عدد القمصان المعيبة في العيّنة: $X\sim B(12,\,0.05)$ ، وتُقبَل الدفعة إذا $X\le1$ ، فتُرفَض إذا $X\ge2$" "\n"
  r"$P(X\ge2)=1-(0.95)^{12}-\binom{12}{1}(0.05)(0.95)^{11}\approx1-0.54036-0.34128=0.11836\approx0.1184$",
  truth=r4(1 - binom(12, R(1, 20), 0) - binom(12, R(1, 20), 1)), tag='توزيع ذي الحدين: احتمال «على الأقل»'),
# [bg7.2-2] BOOK gap (not in papers 1-30): inverse table reading when the probability is not in the table, the book's rule «أستعمل أقرب
# قيمة أقلّ من الاحتمال المطلوب» (the closest LOWER entry, not the nearest); book S2 p. 190 (0.75 -> 0.7486, z = 0.67), p. 193 (0.98 ->
# 0.9798, z = 2.05), p. 199 test 31; template 2023 #25 / 2026r #25 (x from a given probability with the table) in the words of 2026 #50
# (a percentage above a value): apartment areas N(130, 100) m^2 (no normal item uses apartments; plant heights are the context of f10q48,
# f24q49 and u7e4q9, "4 % taller than 31 cm"), 23 % larger than h -> P(X < h) = 0.77 lies between 0.7673 (z = 0.73) and
# 0.7704 (z = 0.74), and the entry ABOVE is the nearer one (0.0004 against 0.0027), so only the book's rule gives z = 0.73, h = 137.3;
# the shared table prints both neighbours; options = 2x2 grid: the entry below (the book) or the nearest entry above x the complement
# taken (h above the mean) or not (P(X < h) = 0.23: z = -0.73)
Q('f32q48', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(130,\,100)$ على مساحات الشقق السكنية (بالمتر المربّع) في إحدى المدن. إذا كانت مساحات $23\%$ من الشقق تزيد على $h$ ، فإنّ قيمة $h$ هي:",
  [D('137.3', 'm^2'), D('137.4', 'm^2'), D('122.7', 'm^2'), D('122.6', 'm^2')],
  r"$P(X>h)=0.23$ ، إذن $P(X<h)=1-0.23=0.77$ ، وهذه القيمة ليست في الجدول؛ أقرب قيمة أقلّ منها (كما في الكتاب) $P(Z<0.73)=0.7673$ ، إذن $z=0.73$" "\n"
  r"$\sigma=\sqrt{100}=10$ ، و $h=\mu+z\sigma=130+0.73\times10=137.3\ \text{m}^2$",
  truth=lambda: 130 + 10*zclosest(1 - R(23, 100), ZS32),
  lead=ztable_note([48, 49], *ZS32), group=2, tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
# [n25-48] NEW idea (not in papers 1-10; first form f25q48): the expected NUMBER of individuals, N x P(...), with the normal table; source: the 2008
# book (the normal distribution: the expected number of individuals); template 2026 #48 (a probability with the short table) and 2024 #25 (an
# area between two z values); published: the upper tail (f25q48), the lower tail (f16q49), an interval symmetric about the mean (f20q49), an
# interval across the mean (f29q50); here an interval with BOTH ends ABOVE the mean, so both z are positive and the two table values are
# subtracted with no symmetry step: the purchases of 1200 customers of a store (no item uses purchases), N(30, 16) dinars, between 31 and
# 35 -> z = 0.25 and 1.25,
# 0.8944 - 0.5987 = 0.2957 -> 355; options = 2x2 grid (as f29q50): P(Z < 0.25) used as it is or complemented as if z were negative
# (0.4931: 592) x the interval or its complement (845, 608)
Q('f32q49', U7[2], 'medium',
  r"تتبع قيمة المشتريات (بالدينار) لكلّ زبون من $1200$ زبون زاروا أحد المتاجر الكبرى خلال أسبوع التوزيع الطبيعي $N(30,\,16)$. العدد المتوقَّع للزبائن الذين تتراوح قيمة مشترياتهم بين $31$ دينارًا و $35$ دينارًا تقريبًا هو:",
  [O('355', 355), O('592', 592), O('845', 845), O('608', 608)],
  r"$\sigma=\sqrt{16}=4$ ، و $z_1=\dfrac{31-30}{4}=0.25$ ، $z_2=\dfrac{35-30}{4}=1.25$" "\n"
  r"$P(31<X<35)=P(0.25<Z<1.25)=0.8944-0.5987=0.2957$ ، والعدد المتوقَّع: $1200\times0.2957\approx355$ زبونًا",
  truth=lambda: round(1200*(Ph(R(5, 4)) - Ph(R(1, 4)))), tag='التوزيع الطبيعي: العدد المتوقع من الجدول'),
# [N2] 2023 #24 family (2025s #25): the empirical rule with the curve figure and the note; published forms: percentages and counts in bands,
# sigma from the 95 % interval (f9q49) and the 68 % interval (f14q49), the value below which 97.5 % lie (f4q48), the MEAN from a percentage
# and sigma (f26q48), mu and sigma from two tails (f15q48, phone-repair times: 2.5 % under 22 min, 16 % over 34 min); here sigma from
# ONE tail and the mean: the depths of water wells (no normal item uses wells; service times in minutes with sigma asked are f15q48's,
# options 6, 4, 3, 12 min), mu = 250 m, 2.5 % of the wells
# deeper than 280 m -> 280 = mu + 2 sigma (2.35 % + 0.15 %), sigma = 15 m; options = the tail read at the neighbouring bands: 2 sigma
# (right), one sigma (the 16 % tail: 30), three sigma (the 0.15 % tail: 10), and 2 sigma = 30 solved by multiplying (60)
Q('f32q50', U7[2], 'easy',
  r"تتوزّع أعماق آبار المياه في إحدى المناطق توزيعًا طبيعيًّا وسطه الحسابي $250\ \text{m}$. إذا كان عمق $2.5\%$ من الآبار يزيد على $280\ \text{m}$ ، فإنّ الانحراف المعياري لأعماق الآبار هو:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O('15', 15, units='m'), O('30', 30, units='m'), O('10', 10, units='m'), O('60', 60, units='m')],
  r"من الشكل: المساحة على يمين $\mu+2\sigma$ هي $2.35\%+0.15\%=2.5\%$ ، إذن $280=\mu+2\sigma$" "\n"
  r"$250+2\sigma=280 \Rightarrow 2\sigma=30 \Rightarrow \sigma=15\ \text{m}$",
  truth=lambda: [R(280 - 250, k_) for k_ in (1, 2, 3) if emp(k_, 3) + R(15, 10000) == R(25, 1000)][0],
  figure=figure('f32q50', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
]
