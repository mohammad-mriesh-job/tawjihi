"""Full-year mock paper 28, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and
names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); NEW = an idea that no item of papers 1-20 uses, written with a ministry
template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from sympy import atan, cbrt, lambdify
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
G28Q11 = R(9, 32)*x**3 - R(27, 8)*x - R(1, 2)     # f28q11: g(x); smooth maximum (-2, 4), smooth minimum (2, -5)


def incl28(m_):
    """f28q10: the angle in [0, pi) whose tangent is the slope m_ (angle of the tangent with the positive x-axis)."""
    th_ = atan(m_)
    return th_ + pi if th_ < 0 else th_


def par_slope28(xt_, yt_, pt_):
    """f28q15: dy/dx of x = xt_(t), y = yt_(t) at the point pt_; t is found from BOTH coordinates (one root of x(t) = x0 is rejected)."""
    ts_ = [r_ for r_ in solve(xt_ - pt_[0], t) if r_.is_real and simplify(yt_.subs(t, r_) - pt_[1]) == 0]
    assert len(ts_) == 1, ts_
    return (diff(yt_, t)/diff(xt_, t)).subs(t, ts_[0])


def q1_point28(rel_, slope_):
    """f28q16: the first-quadrant point of the relation rel_ = 0 where dy/dx = slope_."""
    yp_ = idiff(rel_, y, x)
    pts_ = [s_ for s_ in solve([rel_, numer(together(yp_ - slope_))], [x, y], dict=True) if s_[x] > 0 and s_[y] > 0]
    assert len(pts_) == 1, pts_
    return Tuple(pts_[0][x], pts_[0][y])


def fig_g28():
    """graph of the smooth g (f28q11) on a grid: a local maximum at (-2, 4) and a local minimum at (2, -5), both marked."""
    g_num = lambdify(x, G28Q11, 'numpy')

    def draw(fig, ax):
        axes_style(ax, (-4.4, 4.4), (-6.2, 5.4), grid=True)
        ax.set_xticks(range(-4, 5)); ax.set_yticks(range(-6, 6)); ax.tick_params(labelsize=8)
        xs = np.linspace(-3.85, 3.85, 300)
        ax.plot(xs, g_num(xs), color='#1f5fbf', lw=2)
        ax.plot([-2, 2], [4, -5], 'o', color='#1f5fbf', ms=4)
        ax.text(2.55, 3.2, r'$g(x)$', color='#1f5fbf', fontsize=12)
    return draw


def fig_aquarium28():
    """upright cylindrical aquarium in a mall (f28q18, 2026 #18 style): the height on the right, the base diameter below, water up to
    a level h with a few fish, and the drain pipe at the bottom with an arrow for the water going out."""
    def draw(fig, ax):
        from matplotlib.patches import Ellipse, Polygon
        ax.set_aspect('equal'); ax.axis('off')
        W, H, e_ = 1.6, 4.0, 0.42
        wl = 0.68*H
        ax.fill_between([-W/2, W/2], [0, 0], [wl, wl], color='#cfe6f7', lw=0)
        ax.add_patch(Ellipse((0, 0), W, e_, fc='#cfe6f7', ec='#333333', lw=1.4))
        ax.add_patch(Ellipse((0, wl), W, e_, fc='#e4f1fb', ec='#7fa9cf', lw=0.8))
        ax.plot([-W/2, -W/2], [0, H], color='#333333', lw=1.6); ax.plot([W/2, W/2], [0, H], color='#333333', lw=1.6)
        ax.add_patch(Ellipse((0, H), W, e_, fill=False, ec='#333333', lw=1.4))
        for fx, fy, d_ in ((-0.22, 0.9, 1), (0.28, 1.65, -1), (-0.18, 2.25, -1)):
            ax.add_patch(Ellipse((fx, fy), 0.36, 0.16, fc='#e67e22', ec='#a04000', lw=0.6))
            ax.add_patch(Polygon([(fx - d_*0.16, fy), (fx - d_*0.3, fy + 0.09), (fx - d_*0.3, fy - 0.09)], closed=True,
                                 fc='#e67e22', ec='#a04000', lw=0.6))
        for bx, by in ((0.5, 0.75), (0.56, 1.1), (0.47, 1.45), (0.54, 1.85)):
            ax.add_patch(Ellipse((bx, by), 0.08, 0.08, fill=False, ec='#5d8fc0', lw=0.7))
        ax.plot([W/2, W/2 + 0.42], [0.22, 0.22], color='#555555', lw=3.4, solid_capstyle='butt')
        ax.plot([W/2 + 0.42, W/2 + 0.42], [0.22, -0.05], color='#555555', lw=3.4, solid_capstyle='butt')
        ax.annotate('', (W/2 + 0.42, -0.6), (W/2 + 0.42, -0.1), arrowprops=dict(arrowstyle='->', color='#1f5fbf', lw=1.3))
        ax.annotate('', (W/2 + 1.0, 0), (W/2 + 1.0, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(W/2 + 1.12, H/2 - 0.1, r'$4\ \mathrm{m}$', fontsize=10)
        ax.annotate('', (-W/2, -0.95), (W/2, -0.95), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(0, -1.45, r'$1.6\ \mathrm{m}$', fontsize=10, ha='center')
        ax.annotate('', (-W/2 - 0.35, 0), (-W/2 - 0.35, wl), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(-W/2 - 0.5, wl/2 - 0.12, r'$h$', fontsize=12, color='#1f5fbf', ha='right')
        ax.set_xlim(-W/2 - 1.0, W/2 + 1.9); ax.set_ylim(-1.75, H + 0.45)
    return draw


A28_2 = [
# ---------------- unit 3
# [6b2] 2025s #1 (ln(x^n/e)): log laws first, here ln of a cube root over an exponential of x, ln(cbrt(x)/e^(2x)) = (1/3) ln x - 2x, so the
# exponential part keeps a derivative (published: ln(e^3 x^2) (f5q9), x^3/e, 5x, sqrt(x)/e^3: a constant e-power or none); options = sign of the
# quotient's second term (ln of a quotient = difference) x the exponent 1/3 of the root kept or inverted (3/x)
Q('f28q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، فإنّ $f'(x)$ هي:", (r'\ln\left(\frac{\sqrt[3]{x}}{e^{2x}}\right)', log(cbrt(x)/exp(2*x)))),
  [O(r'\frac{1}{3x}-2', 1/(3*x)-2), O(r'\frac{1}{3x}+2', 1/(3*x)+2), O(r'\frac{3}{x}-2', 3/x-2), O(r'\frac{3}{x}+2', 3/x+2)],
  r"$f(x)=\ln\sqrt[3]{x}-\ln e^{2x}=\dfrac13\ln x-2x$" "\n" r"$f'(x)=\dfrac{1}{3x}-2$",
  truth=Dx(log(cbrt(x)/exp(2*x))), tag='مشتقة الاقتران اللوغاريتمي'),
# [n28-10] NEW (not in papers 1-20): the angle that the tangent makes with the positive x-axis (slope = tan of the angle); source: 2008 book
# u3-l1 (tangent slope) with the inclination angle of a line (grade 11), old-curriculum papers; template 2026r #5 / 2024 #2 (f'(a) of a trig
# combination at a special angle), here 2 sin x - sqrt3 x at pi/2 (slope -sqrt3); options = sign of the slope kept (obtuse) or dropped (acute)
# x tan of the angle = m vs cot of the angle = m (5 pi/6, pi/6)
Q('f28q10', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ قياس الزاوية التي يصنعها مماس منحنى الاقتران $f(x)$ عند $x=\frac{\pi}{2}$ مع الاتجاه الموجب لمحور $x$ هو:",
    (r'2\sin x-\sqrt{3}x', 2*sin(x)-sqrt(3)*x)),
  [O(r'\frac{2\pi}{3}', 2*pi/3), O(r'\frac{\pi}{3}', pi/3), O(r'\frac{5\pi}{6}', 5*pi/6), O(r'\frac{\pi}{6}', pi/6)],
  r"$f'(x)=2\cos x-\sqrt3$ ، $f'\left(\frac{\pi}{2}\right)=0-\sqrt3=-\sqrt3$" "\n"
  r"ميل المماس $=\tan\theta$ ، إذن $\tan\theta=-\sqrt3$ ، حيث $0\le\theta<\pi$ ، فإنّ $\theta=\pi-\frac{\pi}{3}=\frac{2\pi}{3}$",
  truth=incl28(Dx(2*sin(x)-sqrt(3)*x).subs(x, pi/2)), tag='زاوية ميل المماس'),
# [7c3] 2025s #3 (g e^(-x) at a smooth maximum): one smooth graph with a marked maximum (-2, 4) and minimum (2, -5); here the QUOTIENT
# h = g(x)/x at the smooth MINIMUM x = 2, where g' = 0 (published: g e^(-x) at its maximum x = 3, e^(2x) g at (-1, 3), g e^(-x) at (-2, 3),
# e^x f(x): always an exponential factor at a maximum); options = sign (quotient rule written g - x g') x the denominator x^2 vs x
Q('f28q11', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $g(x)$. إذا كان: $h(x)=\dfrac{g(x)}{x}$ ، فإنّ $h'(2)$ هي:",
  [O(r'\frac{5}{4}', R(5, 4)), O(r'-\frac{5}{4}', -R(5, 4)), O(r'\frac{5}{2}', R(5, 2)), O(r'-\frac{5}{2}', -R(5, 2))],
  r"$h'(x)=\dfrac{x\,g'(x)-g(x)}{x^2}$ ، ومن الشكل: $g(2)=-5$ و $g'(2)=0$ (قاع أملس، المماس عنده أفقي)" "\n"
  r"$h'(2)=\dfrac{2(0)-(-5)}{4}=\dfrac54$",
  truth=diff(G28Q11/x, x).subs(x, 2), figure=figure('f28q11', fig_g28(), 3.4, 3.4), tag='المشتقة من التمثيل البياني'),
# [7g] 2026 #10: root times a polynomial with the constant b, f'(a) given -> b; here the root of a SQUARE, cbrt(x^2)(x + b) = x^(2/3)(x + b)
# at x = 8 (published: cbrt(x)(b - x), cbrt(x)(x^2 + b), cbrt(x)(2x + b) at -1 and -8, sqrt(x)(x + b) at 4 and 9, the fourth root at 1,
# the fifth root times x^2 - b at 1: always a root of x itself); options = small integers as the model (the factor 3 not cleared: -6;
# the 2/3 of the power rule lost: -4; the second term of the product rule dropped: 10)
Q('f28q12', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(8)=6$ ، فإنّ قيمة الثابت $b$ هي:", (r'\sqrt[3]{x^{2}}\,(x+b)', cbrt(x**2)*(x+b))),
  [O('-2', -2), O('-6', -6), O('-4', -4), O('10', 10)],
  r"$f'(x)=\dfrac{2}{3\sqrt[3]{x}}(x+b)+\sqrt[3]{x^2}$" "\n"
  r"$f'(8)=\dfrac{2}{3(2)}(8+b)+4=\dfrac{8+b}{3}+4=6 \Rightarrow 8+b=6 \Rightarrow b=-2$",
  truth=solve(diff(cbrt(x**2)*(x+b), x).subs(x, 8) - 6, b)[0], tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [l3g] E (expected; WB u3-l3 #28-29: y = f(u), u = g(x)), template 2025s #9 ((f o g)'(a)): y = u^4 + u with u = ln x at x = e, a LOG inner
# function (published: u^5 + 1, u^3 + 2, 2u^3 + 1 with u = sqrt x; 4u^2 + u with u = 1/x (f15q15)); options = dy/du evaluated at u = ln e = 1
# vs at x = e (4e^3 + 1) x (ln x)' = 1/x vs x
Q('f28q13', U3[3], 'medium',
  F(r"إذا كان: $y=«0»$ ، و $u=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عندما $x=e$ هي:", (r'u^{4}+u', u**4+u), (r'\ln x', log(x))),
  [O(r'\frac{5}{e}', 5/E), O('5e', 5*E), O(r'\frac{4e^{3}+1}{e}', (4*E**3+1)/E), O(r'\left(4e^{3}+1\right)e', (4*E**3+1)*E)],
  r"$\dfrac{dy}{dx}=\dfrac{dy}{du}\cdot\dfrac{du}{dx}=\left(4u^3+1\right)\cdot\dfrac1x$" "\n"
  r"عندما $x=e$: $u=\ln e=1$ ، إذن $\dfrac{dy}{dx}=(4+1)\cdot\dfrac1e=\dfrac5e$",
  truth=diff((u**4+u).subs(u, log(x)), x).subs(x, E), tag='قاعدة السلسلة من قيم معطاة'),
# [8g] 2025 #8 (f'(0) of c e^(x^n) sqrt(kx + b), the first term vanishes at 0): another function family, a TRIG composite times a root,
# 6 sqrt(4x + 9) cos 2x, where (cos 2x)' = -2 sin 2x vanishes at 0 (published: 2e^(x^4) sqrt(5x + 1), 4e^(x^3) sqrt(2x + 9), 3e^(x^2) sqrt(2x + 1),
# 6e^(x^2) sqrt(3x + 4), c e^(-x^2) sqrt(kx + b): always an exponential); options = the inner factor 4 kept or lost x the 1/2 of the root kept or lost
Q('f28q14', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(0)$ هي:", (r'6\sqrt{4x+9}\,\cos 2x', 6*sqrt(4*x+9)*cos(2*x))),
  [O('4', 4), O('8', 8), O('1', 1), O('2', 2)],
  r"$f'(x)=6\cdot\dfrac{4}{2\sqrt{4x+9}}\cdot\cos2x+6\sqrt{4x+9}\cdot(-2\sin2x)$" "\n"
  r"$f'(0)=6\cdot\dfrac{4}{2(3)}\cdot1+6(3)(0)=4$",
  truth=Dx(6*sqrt(4*x+9)*cos(2*x)).subs(x, 0), tag='مشتقة الضرب'),
# [n28-15] NEW (not in papers 1-10; another form in f16q13): slope of a parametric curve at a given POINT (x, y), the parameter found first: x = 3 gives t = 1 or
# t = -3 and y = -1 keeps t = 1 only; source: 2008 book u3-l3 (parametric, «جد ميل المماس عند النقطة»); template 2026 #15 (dy/dx of a
# parametric curve) with the step of 2026 #16 (the point gives the variable first); options = the rejected root t = -3 vs t = 1 x dy/dx vs dx/dy
Q('f28q15', U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، فإنّ ميل المماس لهذا المنحنى عند النقطة $(3,\,-1)$ هو:",
    (r't^{2}+2t', t**2+2*t), (r't^{3}-2', t**3-2)),
  [O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{4}{3}', R(4, 3)), O(r'-\frac{27}{4}', -R(27, 4)), O(r'-\frac{4}{27}', -R(4, 27))],
  r"$t^2+2t=3 \Rightarrow t=1$ أو $t=-3$ ، و $t^3-2=-1 \Rightarrow t=1$ ، فالنقطة توافق $t=1$" "\n"
  r"$\dfrac{dy}{dx}=\dfrac{3t^2}{2t+2}$ ، وعند $t=1$: $\dfrac{dy}{dx}=\dfrac34$",
  truth=par_slope28(t**2+2*t, t**3-2, (3, -1)), tag='مشتقة المعادلات الوسيطية'),
# [l4f] E (expected; WB u3-l4 #15), template 2025s #7 (a point where the derivative has a given value): the first-quadrant point of the
# HYPERBOLA y^2 - x^2 = 12 where the slope is +1/2 (published: the ellipses x^2 + 4y^2 = 52, x^2 + 3y^2 = 28, x^2 + 9y^2 = 45 with negative
# slopes); options = points: the coordinates swapped x x^2 = 4 read as x = 4 (y = 2x = 8)
Q('f28q16', U3[4], 'medium',
  F(r"إحداثيا النقطة الواقعة في الربع الأول على منحنى العلاقة: $«0»=12$ ، التي يكون عندها ميل المماس $\frac{1}{2}$ ، هما:", (r'y^{2}-x^{2}', y**2-x**2)),
  [O(r'(2,\ 4)', Tuple(2, 4), 'tuple'), O(r'(4,\ 2)', Tuple(4, 2), 'tuple'), O(r'(4,\ 8)', Tuple(4, 8), 'tuple'), O(r'(8,\ 4)', Tuple(8, 4), 'tuple')],
  r"$2y\dfrac{dy}{dx}-2x=0 \Rightarrow \dfrac{dy}{dx}=\dfrac{x}{y}=\dfrac12 \Rightarrow y=2x$" "\n"
  r"$4x^2-x^2=12 \Rightarrow x^2=4 \Rightarrow x=2$ (الربع الأول) ، $y=4$",
  truth=lambda: q1_point28(y**2-x**2-12, R(1, 2)), tag='مماس منحنى علاقة ضمنية'),
# [n28-17] NEW (not in papers 1-10; another form in f16q16): an unknown constant k in an implicit relation from the given slope at a point, y^2 + k ln x = xy at (1, 1)
# (the point lies on the curve for every k, ln 1 = 0); source: 2008 book u3-l4 (implicit slope at a point) with the «find the constant» step
# of 2026 #10; template 2026 #16 (implicit slope at a point); options = small integers: the product rule of xy complete or x y' only x the
# chain factor of y^2 (2y y') kept or lost
Q('f28q17', U3[4], 'hard',
  F(r"إذا كان ميل المماس لمنحنى العلاقة: $«0»=«1»$ عند النقطة $(1,\,1)$ يساوي $3$ ، فإنّ قيمة الثابت $k$ هي:", (r'y^{2}+k\ln x', y**2+k*log(x)), (r'xy', x*y)),
  [O('-2', -2), O('-3', -3), O('2', 2), O('1', 1)],
  r"$2y\dfrac{dy}{dx}+\dfrac{k}{x}=y+x\dfrac{dy}{dx}$" "\n"
  r"عند $(1,\,1)$: $2\dfrac{dy}{dx}+k=1+\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=1-k=3 \Rightarrow k=-2$",
  truth=solve(imp(y**2+k*log(x)-x*y, (1, 1)) - 3, k)[0], tag='إيجاد ثابت بالاشتقاق الضمني'),
# [10h] 2026 #18: a cylinder (figure with height and diameter) drained in L/min, constant dh/dt in m/min; a new vessel: a cylindrical AQUARIUM in a
# mall, 4 m high with a base diameter 1.6 m (r^2 = 0.64), drained at 320 L/min for cleaning (published vessels: a pool, a milk vessel, rooftop and other
# tanks, a well, an oil barrel, a water heater, a grain silo; rates 3-450 L/min, never 320); options = L -> m^3 conversion done or not x base area
# pi r^2 vs the height used instead of r^2, as the model
Q('f28q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي حوض أسماك أسطوانيَّ الشكل في مركز تجاري، ارتفاعه $4\ \text{m}$ ، وطول قُطر قاعدته $1.6\ \text{m}$. إذا فُرِّغ الماء من الحوض لتنظيفه بمعدّل $320\ \text{L/min}$ ، فإنّ معدّل تغيّر ارتفاع الماء في الحوض عند أيّ لحظة هو:",
  [O(r'-\frac{1}{2\pi}', -1/(2*pi), units='m/min'), O(r'-\frac{2}{25\pi}', -2/(25*pi), units='m/min'), O(r'-\frac{500}{\pi}', -500/pi, units='m/min'),
   O(r'-\frac{80}{\pi}', -80/pi, units='m/min')],
  r"$320\ \text{L/min}=0.32\ \text{m}^3\text{/min}$ ، والماء يخرج من الحوض فإنّ $\dfrac{dV}{dt}=-0.32$ ، و $r=0.8\ \text{m}$" "\n"
  r"$V=\pi r^2h=0.64\pi h \Rightarrow -0.32=0.64\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=-\dfrac{1}{2\pi}\ \text{m/min}$",
  truth=-R(320, 1000)/(pi*R(16, 20)**2),
  figure=figure('f28q18', fig_aquarium28(), 2.8, 3.4), tag='معدلات مرتبطة مع تحويل الوحدات'),
]
