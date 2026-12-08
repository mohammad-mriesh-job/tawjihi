"""Full-year mock paper 33, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
S33Q9 = (t - 1)**2*(4 - t)                       # f33q9: s(t) on [0, 4]; s(0) = 4, minimum (1, 0) ON the t-axis, maximum (3, 4), s(4) = 0
K33Q10 = Symbol('K33', positive=True)            # f33q10: the constant k of y = k e^x (k > 0)
M33Q11 = (360 - 10*t)*sqrt(t)/2                  # f33q11: total mass (kg) = number of fish N(t) x the mean mass of a fish m(t)
R33Q12 = 8*t/(t + 2)                             # f33q12: length of the crack in the wall (cm)
F33Q13 = (3*x + 1)/(x + 1)                       # f33q13: f(x), x < -1
X33Q14, Y33Q14 = t**3 + 4*t, 2*t**2 - 6*t         # f33q14: the parametric curve
LNA33 = Symbol('LNA33', real=True)               # f33q15: ln a
C33Q17 = x**2 + y**2 - 4                         # f33q17: the circle (radius 2)
H33Q18, D33Q18 = 12, 8                           # f33q18: height and top DIAMETER of the conical glass (cm)


def normal_k33():
    """f33q10: the normal to y = k e^x at its y-intercept P(0, k) meets the x-axis where 0 - k = (-1/y'(0))(X - 0); X = 25 gives k (> 0)."""
    f_ = K33Q10*exp(x)
    X_ = solve(Eq(0 - f_.subs(x, 0), -1/diff(f_, x).subs(x, 0)*(X - 0)), X)[0]
    return solve(X_ - 25, K33Q10)[0]


def tangent_at_angle33(eq, ang):
    """f33q17: the tangent to the circle eq = 0 in the first quadrant that makes the angle ang with the x-axis, the angle being the
    interior angle of the triangle it cuts off the axes (so the slope is -tan ang); returned as a x + b y - 4 (constant term -4)."""
    m_ = -tan(ang)
    pts = solve([eq, numer(together(idiff(eq, y, x) - m_))], [x, y], dict=True)
    p_ = [q_ for q_ in pts if q_[x] > 0 and q_[y] > 0][0]
    line = m_*(x - p_[x]) - (y - p_[y])
    return expand(line*(-4)/line.subs({x: 0, y: 0}))


def fig_st33():
    """graph of s(t) on a grid (2024s #15 style, f33q9): a smooth cubic on [0, 4] that starts at s = 4, comes down to a minimum ON the
    t-axis at (1, 0), rises to a maximum (3, 4) and comes back to the axis at t = 4."""
    s_num = lambdify(t, S33Q9, 'numpy')

    def draw(fig, ax):
        axes_style(ax, (-0.5, 4.6), (-0.6, 4.9), xlabel='t', ylabel='s(t)', grid=True)
        ax.set_xticks(range(1, 5)); ax.set_yticks(range(1, 5)); ax.tick_params(labelsize=8)
        ax.tick_params(axis='x', pad=6)
        ax.text(-0.12, -0.12, '0', fontsize=8, ha='right', va='top')
        ts = np.linspace(0, 4, 400)
        ax.plot(ts, s_num(ts), color='#1f5fbf', lw=2)
    return draw


def fig_circle33():
    """f33q17 (book S1 p. 134 ex. 36 style): the circle x^2 + y^2 = 4 and its first-quadrant tangent l, the interior angle pi/3 marked
    between l and the x-axis at the x-intercept; no ticks, no coordinates of the point of tangency."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Circle
        ax.set_aspect('equal')
        axes_style(ax, (-3.0, 4.3), (-2.9, 5.2), ticks=False)
        ax.add_patch(Circle((0, 0), 2, fill=False, color='#d04a1a', lw=1.8))
        xa = 4/math.sqrt(3)
        xs = np.array([-0.45, xa + 0.55])
        ax.plot(xs, 4 - math.sqrt(3)*xs, color='#1f5fbf', lw=1.8)
        ax.plot(math.sqrt(3), 1, 'o', color='#1f5fbf', ms=4, zorder=5)
        ax.add_patch(Arc((xa, 0), 1.0, 1.0, theta1=120, theta2=180, color='#333333', lw=1.2))
        ax.text(xa - 0.95, 0.42, r'$\frac{\pi}{3}$', fontsize=13)
        ax.text(0.45, 4.15, r'$l$', fontsize=13, color='#1f5fbf')
        ax.text(-2.95, 2.35, r'$x^{2}+y^{2}=4$', fontsize=11, color='#d04a1a',
                bbox=dict(boxstyle='square,pad=0.2', fc='white', ec='#d04a1a', lw=0.8))
        ax.text(-0.42, -0.5, r'$O$', fontsize=11)
    return draw


def fig_glass33():
    """f33q18: a conical glass, vertex down, height 12 cm and top diameter 8 cm (both labelled), juice up to a generic depth h with surface
    radius r (drawn at about 0.6 of the height, not at the stem's 6 cm = half)."""
    def draw(fig, ax):
        from matplotlib.patches import Ellipse
        ax.set_aspect('equal'); ax.axis('off')
        R_, H_, e_ = 2.0, 6.0, 0.6
        lv = 0.6*H_
        rw = R_*lv/H_
        ax.plot([-R_, 0, R_], [H_, 0, H_], color='#333333', lw=1.6)
        ax.add_patch(Ellipse((0, H_), 2*R_, e_, fill=False, color='#333333', lw=1.4))
        ax.fill([-rw, 0, rw], [lv, 0, lv], color='#f2b84b', alpha=0.85, lw=0)
        ax.add_patch(Ellipse((0, lv), 2*rw, e_*rw/R_, color='#f6cd74', ec='#c98a12', lw=0.8))
        ax.plot([0, 0], [0, lv], color='#555555', lw=0.9, ls='--')
        ax.plot([0, rw], [lv, lv], color='#d04a1a', lw=1.4)
        ax.text(rw/2 - 0.1, lv + 0.14, r'$r$', fontsize=12, color='#d04a1a')
        ax.text(0.12, lv/2 - 0.1, r'$h$', fontsize=12, color='#1f5fbf')
        ax.annotate('', (-R_, H_ + 0.75), (R_, H_ + 0.75), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.plot([-R_, -R_], [H_ + 0.05, H_ + 0.9], color='#999999', lw=0.7, ls=':')
        ax.plot([R_, R_], [H_ + 0.05, H_ + 0.9], color='#999999', lw=0.7, ls=':')
        ax.text(0, H_ + 0.95, r'$8\ \mathrm{cm}$', fontsize=10, ha='center')
        ax.annotate('', (R_ + 0.55, 0), (R_ + 0.55, H_), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.plot([0.05, R_ + 0.7], [0, 0], color='#999999', lw=0.7, ls=':')
        ax.text(R_ + 0.7, H_/2 - 0.1, r'$12\ \mathrm{cm}$', fontsize=10)
        ax.set_xlim(-R_ - 0.4, R_ + 2.3); ax.set_ylim(-0.3, H_ + 1.5)
    return draw


A33_2 = [
# ---------------- unit 3
# [6j2] 2024s #15: graph of s(t) on a grid, smooth -> instants of rest; here another function family and context, a toy car whose position is a
# cubic on [0, 4] that starts at s = 4, has its MINIMUM ON the t-axis at (1, 0) (at rest exactly at the origin), a maximum (3, 4), and meets the
# axis again at t = 4 (published: turning points 2 and 6 on [0, 8]; f15q10: a cosine wave, max 1 and min 5 on [0, 7]; f24q9: an M-shaped quartic
# with three turning points); options = list of readings (where s = 0: t = 1 and 4; the ends of the interval 0 and 4; the steepest instant 2,
# where a = 0)
Q('f33q9', U3[1], 'easy',
  r"يُبيّن الشكل الآتي منحنى الاقتران $s(t)$ الذي يُمثّل موقع سيارة لعبة تتحرّك على مسار مستقيم في الفترة $[0,\,4]$ ، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. ما قيم $t$ التي تكون عندها السيارة في حالة سكون لحظي؟",
  [O(r'1,\ 3', S_(1, 3), 'set'), O(r'1,\ 4', S_(1, 4), 'set'), O(r'0,\ 4', S_(0, 4), 'set'), O('2', S_(2), 'set')],
  r"السكون اللحظي يعني $v=s'(t)=0$ ، أي أنّ المماس لمنحنى $s(t)$ أفقي" "\n"
  r"المماس أفقي عند القاع $(1,\,0)$ (على المحور $t$) وعند القمة $(3,\,4)$ ، إذن: $t=1$ و $t=3$",
  truth=lambda: solveset(diff(S33Q9, t), t, Interval(0, 4)),
  figure=figure('f33q9', fig_st33(), 3.4, 3.2), tag='الحركة: اتجاه الحركة والسكون'),
# [bg3.1-6] BOOK gap (not in papers 1-30): a constant found from where the NORMAL meets an axis, y = k e^x and its normal at the y-intercept P(0, k)
# meets the x-axis at (k^2, 0); book S1 p. 92 ex. 25-26 (the normal through (100, 0) gives k = 10); template 2026 #17 (a line through a point of a
# curve and its intercept, as f22q10's normal intercept) asked backwards as 2024 #6 (a condition on the tangent gives the unknown): the normal
# meets the x-axis at (25, 0) -> k = 5; options = list of values of k (k^2 = 25 left without the root, which is also what dropping k from
# (k e^x)' gives; the negative root -5 although k > 0; the reciprocal 1/5, the normal's slope -1/k mixed with k)
Q('f33q10', U3[1], 'medium',
  F(r"إذا كان العمودي على المماس لمنحنى الاقتران: $y=«0»$ ، حيث $k>0$ ، عند نقطة تقاطعه مع المحور $y$ يقطع المحور $x$ عند النقطة $(25,\,0)$ ، فإنّ قيمة الثابت $k$ هي:",
    (r'ke^{x}', k*exp(x))),
  [O('5', 5), O('25', 25), O('-5', -5), O(r'\frac{1}{5}', R(1, 5))],
  r"نقطة التقاطع مع المحور $y$: $P(0,\,k)$ ، و $y'=ke^{x}$ ، فميل المماس عند $P$ يساوي $k$ ، وميل العمودي $-\dfrac1k$" "\n"
  r"معادلة العمودي: $y-k=-\dfrac1k(x-0)$ ، وعند $y=0$: $x=k^2$ ، إذن $k^2=25 \Rightarrow k=5$ (لأنّ $k>0$)",
  truth=normal_k33, tag='معادلة العمودي على المماس'),
# [l2b] E (expected; WB u3-l2 #21: a rectangle's area (6t + 5) sqrt t), template 2026 #12 (rate of change in context, units in the options):
# another context and a DECREASING factor, the total mass of the fish in a fish-farm pond M = N m with N(t) = 360 - 10t fish (fish are sold) and
# the mean mass of a fish m(t) = (1/2) sqrt t kg, at t = 4 weeks, so the term N'm is negative (published: a rectangle, a parallelogram, a
# triangle; f1q12: a parallelogram (4t + 6) sqrt t; f23q12: a shop's revenue (3 + 0.5t) 100 sqrt t, every factor increasing); options = list
# (each term of the product rule alone: N m' = 40, N'm = -10; the 1/2 of the root's derivative lost: 70)
Q('f33q11', U3[2], 'medium',
  F(r"في إحدى مزارع الأسماك، يُعطى عدد الأسماك في حوض بعد $t$ أسبوعًا بالاقتران: $N(t)=«0»$ ، ويُعطى متوسّط كتلة السمكة الواحدة بالكيلوغرامات بالاقتران: $m(t)=«1»$. معدّل تغيّر الكتلة الكلّية للأسماك في الحوض $M(t)=N(t)\,m(t)$ عندما $t=4$ هو:",
    (r'360-10t', 360-10*t), (r'\frac{1}{2}\sqrt{t}', sqrt(t)/2)),
  [O('30', 30, units='kg/week'), O('40', 40, units='kg/week'), O('-10', -10, units='kg/week'), O('70', 70, units='kg/week')],
  r"$M'(t)=N'(t)\,m(t)+N(t)\,m'(t)=(-10)\cdot\dfrac12\sqrt t+(360-10t)\cdot\dfrac{1}{4\sqrt t}$" "\n"
  r"$M'(4)=(-10)(1)+(320)\left(\dfrac18\right)=-10+40=30\ \text{kg/week}$",
  truth=diff(M33Q11, t).subs(t, 4), tag='معدل التغير في سياق حياتي'),
# [7e2] 2025s #4 (plant height t^2/(4 + t^2) at t = 1): another function family, a LINEAR over LINEAR model 8t/(t + 2) that levels off at 8
# (published: a t^2/(t^2 + c) and a t/(t^2 + c) only: plant heights, snow depth, drug concentrations; f3q10: a salt crystal 8t^2/(t^2 + 3);
# f15q11: a decreasing (3t^2 + 9)/(t^2 + 1)), in a new context, the length of a crack in a concrete wall in cm at t = 2 days (review: the
# spreading ink stain of the first form is u3e14q11's story); options = sign (numerator order of the quotient rule) x the denominator not
# squared (16/4 = 4), as the model
Q('f33q12', U3[2], 'medium',
  F(r"إذا أمكن التعبير عن طول شقٍّ في جدار إسمنتي بعد $t$ يومًا من ظهوره بالاقتران: $L(t)=«0»$ ، حيث $L$ طول الشقّ بالسنتيمترات، فإنّ معدّل تغيّر طول الشقّ بالنسبة إلى الزمن عندما $t=2$ هو:",
    (r'\frac{8t}{t+2}', R33Q12)),
  [O('1', 1, units='cm/day'), O('-1', -1, units='cm/day'), O('4', 4, units='cm/day'), O('-4', -4, units='cm/day')],
  r"$L'(t)=\dfrac{8(t+2)-8t(1)}{(t+2)^2}=\dfrac{16}{(t+2)^2}$" "\n" r"$L'(2)=\dfrac{16}{16}=1\ \text{cm/day}$",
  truth=diff(R33Q12, t).subs(t, 2), tag='معدل التغير في سياق حياتي'),
# [7f] 2025s #7: point on a curve with a domain restriction where f' has a given value; here another function family, a LINEAR over LINEAR
# (3x + 1)/(x + 1) on the left branch x < -1 (quotient rule: f' = 2/(x + 1)^2; published: 12/(x + 2), x < -2; 8/(x - 1), x < 1; f9q12:
# -27/(x + 2), x > -2; f16q11: 20/(x + 3), x > -3, all k/(x + c)); f'(x) = 1/2 gives (x + 1)^2 = 4; options = which root (x = 1 is rejected
# by x < -1) x sign of the y-coordinate (-8/-2 = 4), as the model
Q('f33q13', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x<-1$ ، فإنّ إحداثيَّي النقطة التي يكون عندها $f'(x)=\frac{1}{2}$ هما:", (r'\frac{3x+1}{x+1}', F33Q13)),
  [O(r'(-3,\ 4)', Tuple(-3, 4), 'tuple'), O(r'(1,\ 2)', Tuple(1, 2), 'tuple'), O(r'(-3,\ -4)', Tuple(-3, -4), 'tuple'), O(r'(1,\ -2)', Tuple(1, -2), 'tuple')],
  r"$f'(x)=\dfrac{3(x+1)-(3x+1)(1)}{(x+1)^2}=\dfrac{2}{(x+1)^2}=\dfrac12 \Rightarrow (x+1)^2=4 \Rightarrow x+1=\pm2$" "\n"
  r"$x=-3$ (يحقّق $x<-1$) أو $x=1$ (مرفوض) ، و $f(-3)=\dfrac{-8}{-2}=4$ ، فالنقطة $(-3,\ 4)$",
  truth=lambda: [Tuple(r_, F33Q13.subs(x, r_)) for r_ in solve(Dx(F33Q13) - R(1, 2), x) if r_ < -1][0], tag='نقطة بمعلومية قيمة المشتقة'),
# [bg3.3-3] BOOK gap (not in papers 1-30): the NORMAL to a parametric curve, its slope at a value of t; book S1 p. 121 ex. 39 (the cycloid's normal
# at pi/4), p. 122 ex. 46 (x = t^2, y = 2t); template 2026 #15 (parametric dy/dx at a given t) with the normal of 2026r #2 (slope of the normal):
# x = t^3 + 4t, y = 2t^2 - 6t at t = 1, dy/dx = -2/7 (review: y = t^2 - 4t at first, f22q14's x(t) with x and y swapped); options =
# reciprocal taken or not x sign changed or not (the tangent's slope -2/7, dx/dy = -7/2, the sign alone 2/7)
Q('f33q14', U3[3], 'easy',
  F(r"ميل العمودي على المماس لمنحنى المعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ عندما $t=1$ هو:", (r't^{3}+4t', X33Q14), (r'2t^{2}-6t', Y33Q14)),
  [O(r'\frac{7}{2}', R(7, 2)), O(r'-\frac{2}{7}', -R(2, 7)), O(r'-\frac{7}{2}', -R(7, 2)), O(r'\frac{2}{7}', R(2, 7))],
  r"$\dfrac{dx}{dt}=3t^2+4$ ، $\dfrac{dy}{dt}=4t-6$ ، وعند $t=1$: $\dfrac{dy}{dx}=\dfrac{4(1)-6}{3(1)^2+4}=-\dfrac27$ (ميل المماس)" "\n"
  r"ميل العمودي: $-\dfrac{1}{-2/7}=\dfrac72$",
  truth=lambda: (-diff(X33Q14, t)/diff(Y33Q14, t)).subs(t, 1), tag='العمودي على المماس لمنحنى وسيطي'),
# [8c2] 2024 #7: a^(quadratic) whose exponent vanishes at x0, f'(x0) given -> a; here the exponent x^2 + x - 2 = (x + 2)(x - 1) is asked at the
# NEGATIVE zero x0 = -2, u'(-2) = -3 and f'(-2) = 9 > 0, so ln a = -3 and the base a = e^(-3) is less than 1 (published: x^2 - 2x, x^2 - 3x;
# f3q13: 4x - x^2 at 4; f13q15: 1 - x^2 at 1; every answer e^k with k > 0); options = chain factor kept/dropped x sign of u'(-2), as the model
Q('f33q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ قيمة الثابت $a$ التي تجعل $f'(-2)=9$ هي:", (r'a^{(x^{2}+x-2)}', a**(x**2+x-2))),
  [O(r'e^{-3}', exp(-3)), O(r'e^{3}', exp(3)), O(r'e^{9}', exp(9)), O(r'e^{-9}', exp(-9))],
  r"$f'(x)=a^{x^2+x-2}\cdot\ln a\cdot(2x+1)$ ، وعند $x=-2$: $a^{0}=1$ و $2(-2)+1=-3$" "\n"
  r"$-3\ln a=9 \Rightarrow \ln a=-3 \Rightarrow a=e^{-3}$",
  truth=lambda: exp(solve(diff(exp(LNA33*(x**2+x-2)), x).subs(x, -2) - 9, LNA33)[0]), tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [8e] 2024s #8 (ln(sec^2 x) at pi/4 = 2 tan x = 2): the log of a PRODUCT of two different ratios, ln(sin x cos x) at pi/6 = cot x - tan x
# (every squared ratio is used directly or as its mirror: sec^2 the model, cos^2, csc^2, f4q15 cot^2; f19q15: ln(1 + sec^2 x)); u'/u with the
# product rule, or ln sin x + ln cos x; options = the sign of (sin x)' x the sign of (cos x)' (2/sqrt3, 4/sqrt3, -2/sqrt3, -4/sqrt3)
Q('f33q16', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، $0<x<\frac{\pi}{2}$ ، فإنّ $f'\left(\frac{\pi}{6}\right)$ هي:", (r'\ln(\sin x\cos x)', log(sin(x)*cos(x)))),
  [O(r'\frac{2\sqrt{3}}{3}', 2*sqrt(3)/3), O(r'\frac{4\sqrt{3}}{3}', 4*sqrt(3)/3), O(r'-\frac{2\sqrt{3}}{3}', -2*sqrt(3)/3), O(r'-\frac{4\sqrt{3}}{3}', -4*sqrt(3)/3)],
  r"$f(x)=\ln(\sin x)+\ln(\cos x) \Rightarrow f'(x)=\dfrac{\cos x}{\sin x}-\dfrac{\sin x}{\cos x}=\cot x-\tan x$" "\n"
  r"$f'\left(\frac{\pi}{6}\right)=\sqrt3-\dfrac{1}{\sqrt3}=\dfrac{2}{\sqrt3}=\dfrac{2\sqrt3}{3}$",
  truth=Dx(log(sin(x)*cos(x))).subs(x, pi/6), tag='قاعدة السلسلة مع اللوغاريتم'),
# [bg3.4-3] BOOK gap (not in papers 1-30): a tangent of a given inclination read from a figure -> its equation (circle); book S1 p. 134 ex. 36
# (x^2 + y^2 = 2, the first-quadrant tangent at pi/4 with the x-axis); template 2026 #17 (tangent to a relation, implicit dy/dx = -x/y) with the
# angle as f28q10: x^2 + y^2 = 4 and the angle pi/3 marked inside the triangle at the x-intercept, so the slope is -tan(pi/3) = -sqrt3 and the
# point is (sqrt3, 1); options = slope sign (the angle read as the inclination: +sqrt3) x tan vs cot of the angle (slope -1/sqrt3 at (1, sqrt3)),
# every option a tangent of the circle with the same right side 4
Q('f33q17', U3[4], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى العلاقة: $«0»=4$ ، والمستقيم $l$ المماس له في الربع الأوّل، الذي يصنع زاوية قياسها $\frac{\pi}{3}$ مع محور $x$ كما في الشكل. معادلة المستقيم $l$ هي:",
    (r'x^{2}+y^{2}', x**2+y**2)),
  [O(r'\sqrt{3}x+y=4', sqrt(3)*x+y-4, 'rel'), O(r'-\sqrt{3}x+y=4', -sqrt(3)*x+y-4, 'rel'), O(r'x+\sqrt{3}y=4', x+sqrt(3)*y-4, 'rel'),
   O(r'-x+\sqrt{3}y=4', -x+sqrt(3)*y-4, 'rel')],
  r"الزاوية مع محور $x$ داخل المثلث $\frac{\pi}{3}$ ، فزاوية الميل $\pi-\frac{\pi}{3}=\frac{2\pi}{3}$ ، والميل $\tan\frac{2\pi}{3}=-\sqrt3$" "\n"
  r"$2x+2y\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{x}{y}=-\sqrt3 \Rightarrow x=\sqrt3\,y$ ، و $3y^2+y^2=4 \Rightarrow y=1$ ، $x=\sqrt3$" "\n"
  r"$y-1=-\sqrt3\left(x-\sqrt3\right) \Rightarrow \sqrt3x+y=4$",
  truth=lambda: tangent_at_angle33(C33Q17, pi/3),
  figure=figure('f33q17', fig_circle33(), 3.3, 3.3), tag='مماس منحنى علاقة ضمنية'),
# [bg3.5-7] BOOK gap (not in papers 1-30): a conical vessel with its OWN dimensions in the figure, the ratio r/h from similar triangles, then
# dV/dt -> dh/dt; book S1 pp. 143-144 Ex 5 (h = 5, r = 2, leaking) and its check (10 m, 5 m); template 2023 written Q3c / 2026 #18 (a vessel
# filled at a constant rate, figure, units in the options): a conical glass 12 cm high whose top DIAMETER is 8 cm, juice poured in at
# 4 pi cm^3/s, depth 6 cm, r = h/3 (f4q18: r = 2h stated, f26q18: r = h/2 stated, f24q18: a trough); options = radius vs diameter in the
# ratio (r = 2h/3) x the ratio squared or not (r^2 = h^2/3)
Q('f33q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي كأسًا على شكل مخروط دائري قائم رأسه إلى الأسفل، ارتفاعه $12\ \text{cm}$ ، وطول قُطر فتحته العلوية $8\ \text{cm}$. إذا صُبّ فيه عصير بمعدّل $4\pi\ \text{cm}^3\text{/s}$ ، وكان حجم العصير في الكأس: $V=\frac{1}{3}\pi r^{2}h$ ، حيث $r$ نصف قطر سطح العصير، و $h$ عمقه، فإنّ معدّل تغيّر عمق العصير عندما يكون عمقه $6\ \text{cm}$ هو:",
  [O('1', 1, units='cm/s'), O(r'\frac{1}{4}', R(1, 4), units='cm/s'), O(r'\frac{1}{3}', R(1, 3), units='cm/s'), O(r'\frac{1}{6}', R(1, 6), units='cm/s')],
  r"من تشابه المثلثين: $\dfrac{r}{h}=\dfrac{4}{12}$ (نصف القطر $4$ لا القُطر $8$) ، إذن $r=\dfrac{h}{3}$ و $V=\dfrac13\pi\left(\dfrac{h}{3}\right)^2h=\dfrac{\pi}{27}h^3$" "\n"
  r"$\dfrac{dV}{dt}=\dfrac{\pi}{9}h^2\dfrac{dh}{dt} \Rightarrow 4\pi=\dfrac{\pi}{9}(6)^2\dfrac{dh}{dt}=4\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=1\ \text{cm/s}$",
  truth=lambda: (4*pi/diff(pi*(R(D33Q18, 2)*X/H33Q18)**2*X/3, X)).subs(X, 6),
  figure=figure('f33q18', fig_glass33(), 2.8, 3.4), tag='معدلات مرتبطة: مخروط'),
]
