"""Full-year mock paper 11, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
G11Q11 = -R(2, 9)*x**3 - x**2 + 5                # f11q11: g(x); smooth minimum (-3, 2), smooth maximum (0, 5)
XT11, YT11 = t + exp(-t), t**2 - 6*t             # f11q13: the parametric curve (t real); horizontal tangent at t = 3, vertical at t = 0
C11_25 = -2 + 0j                                 # f11q25: centre of the ring (the number -2)
R11_25 = both(outside(C11_25, 1), disk(C11_25, 3, strict=True))
PR11_25 = [('arc', C11_25, 3, True, (0.0, 2*math.pi)), ('arc', C11_25, 1, False, (0.0, 2*math.pi))]


def fig_rect11():
    """rectangle with one vertex at O, two sides on the axes and the opposite vertex (x, e^(-x)) on y = e^(-x)
    (WB u3-l5 #9-10 style, f11q18)."""
    def draw(fig, ax):
        axes_style(ax, (-0.45, 4.4), (-0.18, 1.3), ticks=False)
        xs = np.linspace(0, 4.25, 300)
        ax.plot(xs, np.exp(-xs), color='#1f5fbf', lw=2, zorder=3)
        x0 = 0.95; y0 = math.exp(-x0)
        ax.fill([0, x0, x0, 0], [0, 0, y0, y0], color='#9cc3ef', alpha=0.7, zorder=1)
        ax.plot([0, x0, x0], [y0, y0, 0], color='#333333', lw=1.4, zorder=2)
        ax.plot(x0, y0, 'o', color='#333333', ms=4, zorder=4)
        ax.text(x0 + 0.12, y0 + 0.06, r'$(x,\ e^{-x})$', fontsize=11, ha='left')
        ax.text(x0 - 0.06, -0.15, r'$x$', fontsize=11)
        ax.text(-0.3, -0.15, r'$O$', fontsize=10)
        ax.text(-0.25, 0.97, r'$1$', fontsize=10)
        ax.text(2.55, 0.2, r'$y=e^{-x}$', fontsize=11, color='#1f5fbf')
    return draw


def fig_g11():
    """graph of the smooth g (f11q11) on a grid: a local minimum at (-3, 2) and a local maximum at (0, 5), both marked."""
    g_num = lambdify(x, G11Q11, 'numpy')

    def draw(fig, ax):
        axes_style(ax, (-5.4, 2.4), (-0.7, 6.6), grid=True)
        ax.set_xticks([-5, -4, -3, -2, -1, 1, 2]); ax.set_yticks(range(1, 7)); ax.tick_params(labelsize=8)
        xs = np.linspace(-4.7, 1.75, 300)
        ax.plot(xs, g_num(xs), color='#1f5fbf', lw=2)
        ax.plot([-3, 0], [2, 5], 'o', color='#1f5fbf', ms=4)
        ax.text(1.0, 4.6, r'$g(x)$', color='#1f5fbf', fontsize=12)
    return draw


def htan_param11(xt_, yt_):
    """f11q13: the single real t where dy/dt = 0 and dx/dt != 0 (horizontal tangent of a parametric curve) -> the point (x, y)."""
    ts_ = [r_ for r_ in solve(diff(yt_, t), t) if r_.is_real and simplify(diff(xt_, t).subs(t, r_)) != 0]
    assert len(ts_) == 1, ts_
    return Tuple(xt_.subs(t, ts_[0]), yt_.subs(t, ts_[0]))


A11 = [
# ---------------- unit 1
# [b4] E (expected; WB p.6), template 2026 #3: missing power, (2x^3 + 3x^2 - 4) divided by (x + 2): the zero coefficient of x must be written
# (published: 2x^3 - 7x + 4 on (x - 2), the x^2 term missing); options = placeholder written or not x sign of the zero (-2 vs 2), as the published use
Q('f11q1', U1[1], 'easy',
  F(r"عند قسمة $f(x)=«0»$ على $(x+2)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r$ هما:", (r'2x^{3}+3x^{2}-4', 2*x**3+3*x**2-4)),
  [O(r'q(x)=2x^{2}-x+2,\ r=-8', Tuple(2*x**2-x+2, -8), 'pairs'), O(r'q(x)=2x-1,\ r=-2', Tuple(2*x-1, -2), 'pairs'),
   O(r'q(x)=2x^{2}+7x+14,\ r=24', Tuple(2*x**2+7*x+14, 24), 'pairs'), O(r'q(x)=2x+7,\ r=10', Tuple(2*x+7, 10), 'pairs')],
  r"نكتب معامل $x$ صفرًا: $2,\ 3,\ 0,\ -4$ ، وصفر المقسوم عليه $-2$ ، وبالقسمة التركيبية: $2,\ -1,\ 2,\ -8$" "\n"
  r"إذن $q(x)=2x^2-x+2$ ، و $r=-8$",
  truth=lambda: Tuple(*div(2*x**3+3*x**2-4, x+2, x)), tag='ناتج القسمة والباقي بالقسمة التركيبية'),
# [c8] E (expected), template 2026 #3 (two remainders given): composition, the remainders of f on (x - 4) and (x + 2) are 6 and -3 -> the remainder
# of f(3x + 1) on (x - 1) (published: one remainder given, f(2x - 1) on (x - 3); x f(x) on (x + 2)); the second remainder is the one a wrong zero
# (x = -1) leads to; options = f(inner value) vs the inner value itself x the zero of (x - 1) right or with the wrong sign (6, 4 | -3, -2)
Q('f11q2', U1[1], 'medium',
  r"إذا كان باقي قسمة كثير الحدود $f(x)$ على $(x-4)$ هو $6$ ، وباقي قسمته على $(x+2)$ هو $-3$ ، فإنّ باقي قسمة $f(3x+1)$ على $(x-1)$ هو:",
  [O('6', 6), O('-3', -3), O('4', 4), O('-2', -2)],
  r"صفر المقسوم عليه $(x-1)$ هو $x=1$ ، فالباقي $f(3(1)+1)=f(4)$" "\n"
  r"وباقي قسمة $f(x)$ على $(x-4)$ هو $f(4)=6$ ، إذن الباقي $6$",
  truth=lambda: rem((6+R(3, 2)*(x-4)+(x-4)*(x+2)*(x**2+1)).subs(x, 3*x+1), 1), tag='نظرية الباقي لاقتران مركّب'),
# [p6] E (expected; WB u1-l2 #5), template 2026 #2: three linear factors after taking x out, x(x - 2)(x - 5) with the numerator 7x + 10 -> B
# (published: x(x - 2)(x - 3) -> B = -5; x(x - 1)(x + 3) -> C = 3); options = sign of (2 - 5) x forgetting the factor x (24/(-3)), as the published uses
Q('f11q3', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x}+\dfrac{B}{x-2}+\dfrac{C}{x-5}$ ، فإنّ قيمة الثابت $B$ هي:", (r'\frac{7x+10}{x^{3}-7x^{2}+10x}', (7*x+10)/(x**3-7*x**2+10*x))),
  [O('-4', -4), O('4', 4), O('-8', -8), O('8', 8)],
  r"$x^3-7x^2+10x=x(x-2)(x-5)$ ، و $7x+10=A(x-2)(x-5)+Bx(x-5)+Cx(x-2)$" "\n"
  r"بتعويض $x=2$: $24=B(2)(-3)=-6B \Rightarrow B=-4$",
  truth=lambda: limit((x-2)*(7*x+10)/(x**3-7*x**2+10*x), x, 2), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [n29-5] NEW idea (not in papers 1-10; first form f29q5): the value of an expression in sin x and cos x from tan x alone, divided through by a power of
# cos x (no quadrant and no triangle needed); source: 2008 book u2-l1 (quotient identity), as f29q5; template 2026 #4 (a value from one given ratio): here
# a QUADRATIC expression, (sin^2 x + 2cos^2 x)/(sin x cos x) with tan x = 4, divided by cos^2 x -> (tan^2 x + 2)/tan x = 18/4 = 9/2 (f29q5: the linear
# (sin x + cos x)/(sin x - cos x) divided by cos x, tan x = 3); options = the fraction inverted (2/9) x the square of tan x lost ((4 + 2)/4 = 3/2)
Q('f11q4', U2[1], 'medium',
  F(r"إذا كان: $\tan x=4$ ، فإنّ قيمة المقدار $«0»$ هي:", (r'\dfrac{\sin^{2}x+2\cos^{2}x}{\sin x\cos x}', (sin(x)**2+2*cos(x)**2)/(sin(x)*cos(x)))),
  [O(r'\frac{9}{2}', R(9, 2)), O(r'\frac{2}{9}', R(2, 9)), O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{2}{3}', R(2, 3))],
  r"نقسم البسط والمقام على $\cos^2x$: $\dfrac{\tan^2x+2}{\tan x}$" "\n" r"$\dfrac{16+2}{4}=\dfrac{18}{4}=\dfrac92$",
  truth=lambda: simplify(((sin(x)**2+2*cos(x)**2)/(sin(x)*cos(x))).subs(x, atan(4))), tag='قيمة مقدار مثلثي بمعلومية الظل'),
# [i5] E (expected; WB u2-l1 #3), template 2026 #5: the book's (sec^2 x - 1)/sec^2 x -> sin^2 x (published: (csc^2 x - 1)/csc^2 x, (1 + tan^2 x)/tan^2 x,
# (1 + sin x)/(1 + csc x)); options = list, not the published set: the denominator forgotten (tan^2 x), the «1 -» lost after splitting (cos^2 x),
# the fraction inverted (csc^2 x)
Q('f11q5', U2[1], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{\sec^{2}x-1}{\sec^{2}x}', (sec(x)**2-1)/sec(x)**2)),
  [O(r'\sin^{2}x', sin(x)**2), O(r'\tan^{2}x', tan(x)**2), O(r'\cos^{2}x', cos(x)**2), O(r'\csc^{2}x', csc(x)**2)],
  r"$\sec^2x-1=\tan^2x$ ، إذن: $\dfrac{\tan^2x}{\sec^2x}=\dfrac{\sin^2x}{\cos^2x}\cdot\cos^2x=\sin^2x$",
  truth=(sec(x)**2-1)/sec(x)**2, tag='المتطابقات الأساسية'),
# [n24-6] NEW idea (not in papers 1-10; first form f24q6): theta in standard position given by a point on its terminal side with a SURD distance, then a
# double-angle value (the surd disappears in r^2); source: book (trig ratios of an angle in standard position) with the double angle of u2-l2, as f24q6;
# template 2026 #4 (a value of a multiple angle from one ratio and a quadrant): here (-2, 7) in the 2nd quadrant, r = sqrt53, and the COSINE of the
# double angle, cos 2theta = (x^2 - y^2)/r^2 = -45/53 (f24q6: (-1, -8) in the 3rd quadrant, sin 2theta); options = the published d3 grid: cos 2theta
# vs sin 2theta (2xy/r^2 = -28/53) x the sign (the difference taken as sin^2 - cos^2, or the 2nd-quadrant cosine taken positive)
Q('f11q6', U2[2], 'medium',
  r"إذا كانت $\theta$ زاوية في الوضع القياسي يمرّ ضلع انتهائها بالنقطة $(-2,\,7)$ ، حيث $0<\theta<2\pi$ ، فإنّ قيمة $\cos2\theta$ هي:",
  [O(r'-\frac{45}{53}', -R(45, 53)), O(r'\frac{45}{53}', R(45, 53)), O(r'-\frac{28}{53}', -R(28, 53)), O(r'\frac{28}{53}', R(28, 53))],
  r"$r=\sqrt{(-2)^2+7^2}=\sqrt{53}$ ، فـ $\cos\theta=-\frac{2}{\sqrt{53}}$ ، $\sin\theta=\frac{7}{\sqrt{53}}$ ($\theta$ في الربع الثاني)" "\n"
  r"$\cos2\theta=\cos^2\theta-\sin^2\theta=\frac{4}{53}-\frac{49}{53}=-\frac{45}{53}$",
  truth=cos(2*atan2(7, -2)), tag='ضعف الزاوية بمعلومية نسبة'),
# [e22] E (expected), template 2026 #7: use 1 of the new set, cos 2x with cos x: cos 2x + 5 cos x = 2 -> (2 cos x - 1)(cos x + 3) = 0, cos x = -3 rejected
# in the interval (-pi, pi), so the 4th-quadrant solution is written -pi/3 (published: cos 2x - 3 cos x = 1 with cos x = -1/2; cos 2x + 7 sin x = 4;
# cos 2x - 5 sin x = 3, all in [0, 2pi); in [0, 2pi) the answer pi/3, 5pi/3 and its slips would repeat the option set of f9q7); options = list: sign of
# cos x from a factoring slip (+-2pi/3), quadrants of sin instead of cos (I, II), reference angle pi/6 instead of pi/3 (+-pi/6)
Q('f11q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=2$ في الفترة $(-\pi,\,\pi)$ هي:", (r'\cos 2x+5\cos x', cos(2*x)+5*cos(x))),
  [O(st(r'-\frac{\pi}{3}', r'\frac{\pi}{3}'), S_(-P/3, P/3), 'set'), O(st(r'-\frac{2\pi}{3}', r'\frac{2\pi}{3}'), S_(-2*P/3, 2*P/3), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set'), O(st(r'-\frac{\pi}{6}', r'\frac{\pi}{6}'), S_(-P/6, P/6), 'set')],
  r"$\cos2x=2\cos^2x-1$ ، فتصبح المعادلة: $2\cos^2x+5\cos x-3=0$ ، أي $(2\cos x-1)(\cos x+3)=0$" "\n"
  r"$\cos x=-3$ مرفوض، و $\cos x=\frac12 \Rightarrow x=\frac{\pi}{3},\ -\frac{\pi}{3}$ (الربعان الأول والرابع)",
  truth=lambda: sols(cos(2*x)+5*cos(x)-2, -pi, pi, closed_lo=False), tag='معادلة باستعمال متطابقة ضعف الزاوية'),
# [e5] E (expected; WB u2-l3 #5), template 2026 #8: sin 4x - sqrt3 cos 4x = 0 -> tan 4x = sqrt3 in (0, pi/2) (published: sqrt3 sin 2x + cos 2x = 0 in (0, pi),
# sin 3x + sqrt3 cos 3x = 0 in (0, 2pi/3), the number of solutions of sqrt3 sin 3x - cos 3x = 0); options = divided by 4 or not x sign of tan 4x
Q('f11q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $\left(0,\,\frac{\pi}{2}\right)$ هي:", (r'\sin 4x-\sqrt{3}\cos 4x', sin(4*x)-sqrt(3)*cos(4*x))),
  [O(st(r'\frac{\pi}{12}', r'\frac{\pi}{3}'), S_(P/12, P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{4\pi}{3}'), S_(P/3, 4*P/3), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{12}'), S_(P/6, 5*P/12), 'set'), O(st(r'\frac{2\pi}{3}', r'\frac{5\pi}{3}'), S_(2*P/3, 5*P/3), 'set')],
  r"نقسم على $\cos4x\ne0$: $\tan4x=\sqrt3$ ، و $x\in\left(0,\frac{\pi}{2}\right) \Rightarrow 4x\in(0,2\pi)$" "\n"
  r"$4x=\frac{\pi}{3},\ \frac{4\pi}{3} \Rightarrow x=\frac{\pi}{12},\ \frac{\pi}{3}$",
  truth=lambda: sols(sin(4*x)-sqrt(3)*cos(4*x), 0, pi/2, closed_lo=False), tag='معادلة بزاوية مضاعفة في فترة'),
# ---------------- unit 3
# [6b1] 2025 #1: f'(x) of ln(a sqrt x) with a constant parameter a (published: ln 5x, ln(a x^5)); log laws split off ln a and bring down the 1/2;
# options = list: a kept in the numerator (a/(2x)), a kept in the denominator (1/(2ax)), the inner derivative forgotten (1/(a sqrt x))
Q('f11q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، حيث: $a>0$ ثابت، فإنّ $f'(x)$ هي:", (r'\ln\left(a\sqrt{x}\right)', log(a*sqrt(x)))),
  [O(r'\frac{1}{2x}', 1/(2*x)), O(r'\frac{a}{2x}', a/(2*x)), O(r'\frac{1}{2ax}', 1/(2*a*x)), O(r'\frac{1}{a\sqrt{x}}', 1/(a*sqrt(x)))],
  r"$f(x)=\ln a+\ln\sqrt x=\ln a+\frac12\ln x$ ، و $\ln a$ ثابت مشتقته صفر" "\n" r"$f'(x)=\frac12\cdot\dfrac1x=\dfrac{1}{2x}$",
  truth=diff(log(a*sqrt(x)), x), tag='مشتقة الاقتران اللوغاريتمي'),
# [6l2] 2025s #10: s = c + k sin t, position at the first instant of momentary rest (published: 8 - 3 sin t, 6 - 2 sin t; here the plus sign, so
# the first rest is the farthest point); options = integers with units (s(0), the second instant of rest, the coefficient k)
Q('f11q10', U3[1], 'medium',
  F(r"إذا كان الاقتران: $s(t)=«0»\ ,\ t\ge 0$ يُمثّل موقع جُسيم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، فإنّ موقع الجُسيم عندما كان في حالة سكون لحظي أوّل مرة بعد انطلاقه هو:",
    (r'7+4\sin t', 7+4*sin(t))),
  [O('11', 11, units='m'), O('7', 7, units='m'), O('3', 3, units='m'), O('4', 4, units='m')],
  r"$v(t)=4\cos t=0 \Rightarrow t=\frac{\pi}{2}$ (أوّل قيمة موجبة)" "\n" r"$s\left(\frac{\pi}{2}\right)=7+4(1)=11\ \text{m}$",
  truth=lambda: (7+4*sin(t)).subs(t, min(r_ for r_ in solve(diff(7+4*sin(t), t), t) if r_ > 0)), tag='الحركة: اتجاه الحركة والسكون'),
# [7c3] 2025s #3: h = g(x) times a second factor, g from a graph (a smooth curve with a marked maximum and minimum), h' where g' = 0 (published: g e^(-x)
# at its maximum x = 3, e^(2x) g at (-1, 3), g e^(-x) at (-2, 3); f28q11: the quotient g/x at a minimum; always an exponential or x with g); here a ROOT
# factor, h = g(x) sqrt(1 - x) at the smooth MINIMUM (-3, 2) of a new cubic (g' = 0 there, sqrt(1 - (-3)) = 2): h'(-3) = 2 x (-1/(2 x 2)) = -1/2; the
# one graph item of unit 3 in this paper; options = the chain factor -1 of sqrt(1 - x) kept or lost (1/2) x the 1/2 of the root's derivative kept or
# lost (-1)
Q('f11q11', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $g(x)$. إذا كان: $h(x)=g(x)\sqrt{1-x}$ ، فإنّ $h'(-3)$ هي:",
  [O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{2}', R(1, 2)), O('-1', -1), O('1', 1)],
  r"$h'(x)=g'(x)\sqrt{1-x}+g(x)\cdot\dfrac{-1}{2\sqrt{1-x}}$ ، ومن الشكل: $g(-3)=2$ و $g'(-3)=0$ (قاع أملس، المماس عنده أفقي)" "\n"
  r"$h'(-3)=0\cdot2+2\cdot\dfrac{-1}{2\sqrt4}=-\dfrac12$",
  truth=diff(G11Q11*sqrt(1 - x), x).subs(x, -3), figure=figure('f11q11', fig_g11(), 3.4, 3.4), tag='المشتقة من التمثيل البياني'),
# [7e1] 2026 #12: use 1, a decreasing quantity k/(t + c)^2 in a new context, the depth of a rain puddle 72/(t + 4)^2 cm at t = 2 h (published: a ball's
# speed 48/(t + 3)^2, a patient's temperature 37 + 3/(t + 1)^2, the ice on a lake 54/(t + 2)^2, a baby's mass a - k/(t + c)); units in the stem and the options; options = sign x the factor 2 of the
# power dropped (2026 #12 grid)
Q('f11q12', U3[2], 'medium',
  F(r"إذا أمكن التعبير عن عمق الماء في بِركة صغيرة بعد توقّف المطر بالاقتران: $D(t)=«0»$ ، حيث $t$ الزمن بالساعات، و $D$ العمق بالسنتيمترات، فإنّ معدّل تغيّر عمق الماء في البِركة عندما $t=2$ هو:",
    (r'\frac{72}{(t+4)^{2}}', 72/(t+4)**2)),
  [O(r'-\frac{2}{3}', -R(2, 3), units='cm/h'), O(r'\frac{2}{3}', R(2, 3), units='cm/h'), O(r'-\frac{1}{3}', -R(1, 3), units='cm/h'), O(r'\frac{1}{3}', R(1, 3), units='cm/h')],
  r"$D(t)=72(t+4)^{-2} \Rightarrow D'(t)=-144(t+4)^{-3}=-\dfrac{144}{(t+4)^3}$" "\n" r"$D'(2)=-\dfrac{144}{216}=-\dfrac23\ \text{cm/h}$",
  truth=diff(72/(t+4)**2, t).subs(t, 2), tag='معدل التغير في سياق حياتي'),
# [n22-14] NEW idea (not in papers 1-10; first form f22q14): the point of a HORIZONTAL tangent of a parametric curve (dy/dt = 0 with dx/dt != 0; papers
# 1-10 ask only dy/dx of a parametric curve); source: the book's parametric lesson (WB u3-l3 #24-26: where the tangent is vertical / horizontal), as
# f22q14; template 2026 #15 (the parametric stem) with the question of 2023 #7 (the point of a horizontal tangent): here an EXPONENTIAL x, x = t + e^(-t),
# y = t^2 - 6t for every real t (f22q14: two polynomials, t > 0): dy/dt = 2t - 6 = 0 at t = 3 -> (3 + e^(-3), -9); options = dy/dt = 0 vs dx/dt = 0 (the
# vertical tangent at t = 0: (1, 0)) x the point written (x, y) vs (t, y) ((3, -9), (0, 0))
Q('f11q13', U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، فإنّ النقطة التي يكون عندها للمنحنى مماس أفقي هي:",
    (r't+e^{-t}', XT11), (r't^{2}-6t', YT11)),
  [O(r'(3+e^{-3},\ -9)', Tuple(3 + exp(-3), -9), 'tuple'), O(r'(3,\ -9)', Tuple(3, -9), 'tuple'), O(r'(1,\ 0)', Tuple(1, 0), 'tuple'), O(r'(0,\ 0)', Tuple(0, 0), 'tuple')],
  r"$\dfrac{dy}{dx}=\dfrac{2t-6}{1-e^{-t}}$ ، والمماس أفقي عندما $2t-6=0$ (والمقام لا يساوي صفرًا) $\Rightarrow t=3$" "\n"
  r"$x=3+e^{-3}$ ، $y=9-18=-9$ ، فالنقطة $\left(3+e^{-3},\,-9\right)$",
  truth=lambda: htan_param11(XT11, YT11), tag='مماس أفقي لمنحنى وسيطي'),
# [n26-15] NEW idea (not in papers 1-10; first form f26q15): the chain rule for a function known only by the rule of its derivative (papers 1-10 give f
# through values, a list or a graph); source: the 2008 book's chain-rule lesson (composites of a function given only through f'), as f26q15; template
# 2025s #9 ((f o g)'(a)): here a RATIONAL f'(x) = 6/(x + 2) with the inner x^2 (f26q15: sqrt(x^2 + 5) with the inner sqrt x), h(x) = f(x^2), h'(2) =
# f'(4) x 2(2) = 1 x 4 = 4; options = f' evaluated at g(2) = 4 vs at 2 (6/4) x the chain factor 2x = 4 kept or lost
Q('f11q14', U3[3], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، وكان: $h(x)=f\left(x^{2}\right)$ ، فإنّ $h'(2)$ هي:", (r'\frac{6}{x+2}', 6/(x + 2))),
  [O('4', 4), O('6', 6), O('1', 1), O(r'\frac{3}{2}', R(3, 2))],
  r"$h'(x)=f'\left(x^2\right)\cdot2x$" "\n" r"$h'(2)=f'(4)\cdot4=\dfrac{6}{4+2}\cdot4=1\times4=4$",
  truth=lambda: diff(Integral(6/(X + 2), (X, 0, x**2)), x).subs(x, 2), tag='قاعدة السلسلة بمعلومية قاعدة المشتقة'),
# [n30-14] NEW idea (not in papers 1-10; first form f30q14): the chain rule on f composed with ITSELF, (f o f)'(a) = f'(f(a)) f'(a); source: the 2008
# book, chain rule ((f o g)'(a) with g = f), as f30q14; template 2025s #9 ((f o g)'(a) = f'(g(a)) g'(a)): here a ROOT, f(x) = sqrt x at a = 16 (f(16) = 4,
# so f' is needed at 4 and at 16: (1/4)(1/8) = 1/32; f30q14: the polynomial x^2 - 3 at 2); options = f' evaluated at f(16) = 4 or at 16 again (1/64) x
# the chain factor f'(16) kept or lost (1/4, 1/8)
Q('f11q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $(f\circ f)'(16)$ هي:", (r'\sqrt{x}', sqrt(x))),
  [O(r'\frac{1}{32}', R(1, 32)), O(r'\frac{1}{64}', R(1, 64)), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{8}', R(1, 8))],
  r"$(f\circ f)'(16)=f'\big(f(16)\big)\cdot f'(16)$ ، و $f(16)=4$ ، $f'(x)=\dfrac{1}{2\sqrt x}$" "\n"
  r"$(f\circ f)'(16)=f'(4)\cdot f'(16)=\dfrac14\times\dfrac18=\dfrac{1}{32}$",
  truth=Dx(sqrt(x).subs(x, sqrt(x))).subs(x, 16), tag='قاعدة السلسلة من قيم معطاة'),
# [9b2] 2024 #10: use 2, y = (ln x)^x by logarithmic differentiation, answer in x and y (published: x^(3/x), x^(sin x), x^(sqrt x), x^(ln x), x^(1/x^2));
# options = factor y kept/forgotten x the chain factor 1/x of ln(ln x) kept or forgotten (x/ln x)
Q('f11q16', U3[4], 'medium',
  F(r"إذا كانت: $y=«0»\ ,\ x>1$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'(\ln x)^{x}', log(x)**x)),
  [O(r'y\left(\ln(\ln x)+\frac{1}{\ln x}\right)', y*(log(log(x))+1/log(x))), O(r'\ln(\ln x)+\frac{1}{\ln x}', log(log(x))+1/log(x)),
   O(r'y\left(\ln(\ln x)+\frac{x}{\ln x}\right)', y*(log(log(x))+x/log(x))), O(r'\ln(\ln x)+\frac{x}{\ln x}', log(log(x))+x/log(x))],
  r"$\ln y=x\ln(\ln x)$ ، فباشتقاق الطرفين: $\dfrac1y\dfrac{dy}{dx}=\ln(\ln x)+x\cdot\dfrac{1}{\ln x}\cdot\dfrac1x$" "\n"
  r"$\dfrac{dy}{dx}=y\left(\ln(\ln x)+\dfrac{1}{\ln x}\right)$",
  truth=y*diff(x*log(log(x)), x), tag='الاشتقاق اللوغاريتمي'),
# [l4g] E (expected; WB u3-l4 #14: (x + y)^3 = x^2 + y at (1, 0)), template 2025s #5: slope of the normal to (x - y)^3 = x - y^2 at (2, 1), a power of
# x - y so the chain factor is (1 - y') (published: (x + y)^3 = x + 8y at (1, 0), (x + y)^2 = 5x^2 - y at (1, 1)); options = tangent vs normal x the chain
# factor written (1 + y'), which gives y' = -2/5
Q('f11q17', U3[4], 'medium',
  F(r"ميل العمودي على المماس لمنحنى العلاقة: $«0»=«1»$ عند النقطة $(2,\,1)$ هو:", (r'(x-y)^{3}', (x-y)**3), (r'x-y^{2}', x-y**2)),
  [O(r'-\frac{1}{2}', -R(1, 2)), O('2', 2), O(r'\frac{5}{2}', R(5, 2)), O(r'-\frac{2}{5}', -R(2, 5))],
  r"$3(x-y)^2\left(1-\dfrac{dy}{dx}\right)=1-2y\dfrac{dy}{dx}$ ، وعند $(2,1)$: $3-3y'=1-2y' \Rightarrow y'=2$" "\n"
  r"ميل العمودي: $m=-\dfrac{1}{2}$",
  truth=-1/imp((x-y)**3-(x-y**2), (2, 1)), tag='العمودي على المماس لمنحنى علاقة ضمنية'),
# [l5d] E (expected; WB u3-l5 #9-10: a rectangle under y = e^(-x^2/2)), template 2023 #12 (rate of a geometric quantity, figure): a rectangle with a vertex
# at O and the opposite vertex (x, e^(-x)) on y = e^(-x), A = x e^(-x), dA/dt at x = 3 with dx/dt = 4 (published: the symmetric rectangle under e^(-x^2/2));
# options = sign slip in (e^(-x))' x dx/dt kept/forgotten
Q('f11q18', U3[5], 'hard',
  F(r"يُبيّن الشكل الآتي مستطيلًا أحد رؤوسه نقطة الأصل، وضلعان منه على المحورين الإحداثيين، ورأسه المقابل $\left(x,\ e^{-x}\right)$ يقع على منحنى الاقتران: $f(x)=«0»$ ، حيث $x>0$. إذا كان $x$ يتغيّر مع الزمن بمعدّل $4\ \text{cm/s}$ ، فإنّ معدّل تغيّر مساحة المستطيل عندما $x=3\ \text{cm}$ هو:",
    (r'e^{-x}', exp(-x))),
  [O(r'-\frac{8}{e^{3}}', -8/E**3, units='cm^2/s'), O(r'-\frac{2}{e^{3}}', -2/E**3, units='cm^2/s'), O(r'\frac{16}{e^{3}}', 16/E**3, units='cm^2/s'), O(r'\frac{4}{e^{3}}', 4/E**3, units='cm^2/s')],
  r"$A=x\,e^{-x} \Rightarrow \dfrac{dA}{dx}=e^{-x}-xe^{-x}=(1-x)e^{-x}$" "\n"
  r"$\dfrac{dA}{dt}=\dfrac{dA}{dx}\cdot\dfrac{dx}{dt}=(1-3)e^{-3}(4)=-\dfrac{8}{e^3}\ \text{cm}^2\text{/s}$",
  truth=diff(x*exp(-x), x).subs(x, 3)*4,
  figure=figure('f11q18', fig_rect11(), 4.0, 2.5), tag='معدلات مرتبطة: مستطيل تحت منحنى'),
# ---------------- unit 4
# [n22-21] NEW idea (not in papers 1-10; first form f22q21): Arg z and Arg(-conj z) are linked by the reflection in the imaginary axis (the conjugate
# reflects in the real axis, the minus turns through pi); source: 2008 book u4-l1 (conj z and -z in the Argand plane), as f22q21; template 2024 #20 (the
# Arg of a related number from Arg z = alpha) and 2025s #20 (Arg(conj z)): here the REVERSE question, Arg(-conj z) = 3pi/4 is given and Arg z is asked
# (undo the minus, then the conjugate: pi - 3pi/4 = pi/4; f22q21: Arg z = 2pi/3 given -> Arg(-conj z) = pi/3); options = the conjugate undone or not x
# the minus undone or not (-pi/4 = Arg(conj z), -3pi/4 = Arg(-z), 3pi/4 kept as it is)
Q('f11q19', U4[1], 'easy',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $\text{Arg}(-\bar{z})=\frac{3\pi}{4}$ ، فإنّ $\text{Arg}(z)$ هي:",
  [O(r'\frac{\pi}{4}', P/4), O(r'-\frac{\pi}{4}', -P/4), O(r'-\frac{3\pi}{4}', -3*P/4), O(r'\frac{3\pi}{4}', 3*P/4)],
  r"$\bar z=-(-\bar z)$ يقابل $-\bar z$ عبر نقطة الأصل: $\text{Arg}(\bar z)=\frac{3\pi}{4}-\pi=-\frac{\pi}{4}$" "\n"
  r"$z$ انعكاس $\bar z$ في المحور الحقيقي: $\text{Arg}(z)=\frac{\pi}{4}$",
  truth=lambda: arg(-conjugate(pol(2, 3*pi/4))), tag='السعة الرئيسة', lead=NOTE_I(19, 25)),
# [11k] 2025s #18: |z^2| for z = 4 - 3i (published: 5 - 2i, 4 - i, |z^2| = 40 in a shared stem); options = |z| (5), Re(z^2) (7), the square root of |z^2|
# forgotten (625)
Q('f11q20', U4[1], 'easy',
  F(r"إذا كان: $z=«0»$ ، فإنّ $|z^{2}|$ هو:", (r'4-3i', 4-3*I)),
  [O('25', 25), O('5', 5), O('7', 7), O('625', 625)],
  r"$z^2=16-24i+9i^2=7-24i$" "\n" r"$|z^2|=\sqrt{7^2+(-24)^2}=\sqrt{625}=25$ (أو $|z|^2=16+9=25$)",
  truth=Abs(expand((4-3*I)**2)), tag='مقياس قوة عدد مركب'),
# [12F] 2026 #20 (one operation on the shared z, w): first item of the shared stem, |z|^2 + w (form 10 of the second set of ten pairs); options = real part
# (|z|^2 = 10, or 8 with i kept when squaring the imaginary part: 12 vs 10) x imaginary part (3, or -3 when |z|^2 is taken as z^2 = 8 - 6i)
Q('f11q21', U4[2], 'easy',
  r"ناتج $|z|^{2}+w$ هو:",
  [O('12+3i', 12+3*I), O('10+3i', 10+3*I), O('10-3i', 10-3*I), O('12-3i', 12-3*I)],
  r"$|z|^2=(-3)^2+1^2=10$" "\n" r"$|z|^2+w=10+2+3i=12+3i$",
  truth=expand(Abs(-3+I)**2+(2+3*I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=-3+i$ ، $w=2+3i$", 21, 22)),
# [12F] 2026 #21 (the product zw): second item of the shared stem, conj(z) w (form 10); options = real part (i^2 = -1 vs +1: -3 vs -9) x sign of the
# imaginary part (the conjugate taken of w instead of z gives z conj(w), the conjugate of the answer)
Q('f11q22', U4[2], 'medium',
  r"ناتج $\overline{z}\,w$ هو:",
  [O('-3-11i', -3-11*I), O('-9-11i', -9-11*I), O('-3+11i', -3+11*I), O('-9+11i', -9+11*I)],
  r"$\overline{z}=-3-i$" "\n" r"$\overline{z}\,w=(-3-i)(2+3i)=-6-9i-2i-3i^2=-6-11i+3=-3-11i$",
  truth=expand(conjugate(-3+I)*(2+3*I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [l2d] E (expected; WB u4-l2 #19: z1 conj(z1)), template 2023 #22: z conj(z) for z in trig form, 3(cos 3pi/8 + i sin 3pi/8) (published: z^3 for z in trig form);
# options = moduli multiplied vs added (9 vs 6) x the conjugate's angle -3pi/8 vs 3pi/8 kept (argument 0 vs 3pi/4)
Q('f11q23', U4[2], 'easy',
  F(r"إذا كان: $z=«0»$ ، فإنّ ناتج $z\,\bar{z}$ هو:", (r'3\left(\cos\frac{3\pi}{8}+i\sin\frac{3\pi}{8}\right)', pol(3, 3*P/8))),
  [O('9', 9), O(trig('9', r'\frac{3\pi}{4}'), pol(9, 3*P/4)), O('6', 6), O(trig('6', r'\frac{3\pi}{4}'), pol(6, 3*P/4))],
  r"$\bar z=3\left(\cos\left(-\frac{3\pi}{8}\right)+i\sin\left(-\frac{3\pi}{8}\right)\right)$" "\n"
  r"نضرب المقياسين: $3\times3=9$ ، ونجمع السعتين: $\frac{3\pi}{8}-\frac{3\pi}{8}=0$ ، فالناتج $9(\cos0+i\sin0)=9$",
  truth=simplify(expand(pol(3, 3*P/8)*conjugate(pol(3, 3*P/8)))), tag='الضرب والقسمة بالصورة المثلثية'),
# [12j1] 2026 #23: quadratic with a given complex root, use 1 of the new set: a negative real part, -4 + i (published roots: 1 + 3i, -2 + i, 3 - i, -1 + 2i,
# 3 - 2i, -5 + 2i, 2 - 5i); options = sign of the sum x sum and product swapped, as the model
IndexQ('f11q24', U4[2], 'easy',
  r"المعادلة التربيعية ذات المعاملات الحقيقية التي أحد جذريها العدد المركّب $(-4+i)$ هي:",
  [T(r'$x^{2}+8x+17=0$', x**2+8*x+17), T(r'$x^{2}-8x+17=0$', x**2-8*x+17), T(r'$x^{2}+17x+8=0$', x**2+17*x+8), T(r'$x^{2}-17x+8=0$', x**2-17*x+8)],
  r"الجذر الآخر هو المرافق $-4-i$ ، ومجموع الجذرين $-8$ ، وحاصل ضربهما $(-4)^2+1^2=17$" "\n"
  r"المعادلة: $x^2-(-8)x+17=0$ ، أي $x^2+8x+17=0$",
  truth=lambda vals: only(vals, lambda v: simplify(expand(v.subs(x, -4+I))) == 0), tag='معادلة تربيعية بمعلومية جذر مركب'),
# [13d] 2025 #25: annulus centred on the real axis (the number -2), inner circle solid and outer circle dashed (published centres 2i, 1 - 2i, 1 + i,
# -2 + i, -1 - 2i, -1 + i, none on the real axis); options = centre sign x which circle is strict
IndexQ('f11q25', U4[3], 'medium',
  r"متباينة المحل الهندسي (بدلالة $z$) التي تُمثِّل المنطقة المُظلَّلة في الشكل الآتي هي:",
  [T(r'$1\le|z+2|<3$', R11_25),
   T(r'$1<|z+2|\le3$', both(outside(C11_25, 1, strict=True), disk(C11_25, 3))),
   T(r'$1\le|z-2|<3$', both(outside(-C11_25, 1), disk(-C11_25, 3, strict=True))),
   T(r'$1<|z-2|\le3$', both(outside(-C11_25, 1, strict=True), disk(-C11_25, 3)))],
  r"المركز $(-2,\,0)$ أي العدد $-2$: $|z-(-2)|=|z+2|$" "\n"
  r"الدائرة الداخلية (نصف قطرها $1$) متصلة: $1\le$ ، والخارجية (نصف قطرها $3$) متقطّعة: $<3$ ، إذن $1\le|z+2|<3$",
  truth=region_truth(R11_25, PR11_25, 6), figure=figure('f11q25', fig_region2(R11_25, PR11_25, 6), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
