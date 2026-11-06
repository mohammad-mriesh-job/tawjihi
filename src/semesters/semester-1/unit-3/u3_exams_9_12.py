"""Unit-3 exams 9-12 (imported by u3.py). Every item names its model in the comment above it: 2026 = the 2008-generation
paper; 2026r = 2026 repeaters; 2025/2024/2023 = summer paper 1; 2025s/2024s = supplementary; E = expected (a 2008-book skill the
ministry has not asked yet; WB = exercise-book exercise), written with a ministry template, no harder than the ministry items of its lesson."""
from s1_helpers import *
from s1_helpers import _sketch

# ------------------------------------------------------------------ exam 9: figures and curves
G9 = 6 - (x - 3)**2/2     # u3e9q4: g on [1, 5], a smooth maximum at (3, 6)


def fig_hump9():
    """graph of g on a grid (2025s #3 style): straight pieces of slope 1 and -1 joined by a smooth hump with its maximum at (3, 6) (u3e9q4)."""
    g_num = lambdify(x, G9, 'numpy')

    def draw(fig, ax):
        axes_style(ax, (-2.6, 9.6), (-0.7, 7.6), grid=True)
        ax.set_xticks(range(-2, 10)); ax.set_yticks(range(1, 8)); ax.tick_params(labelsize=8)
        xs = np.linspace(1, 5, 120)
        ax.plot([-2, 1], [1, 4], color='#1f5fbf', lw=2)
        ax.plot(xs, g_num(xs), color='#1f5fbf', lw=2)
        ax.plot([5, 9], [4, 0], color='#1f5fbf', lw=2)
        ax.text(6.9, 2.75, r'$g(x)$', color='#1f5fbf', fontsize=12)
    return draw


def fig_board9():
    """a board pulled up a wall by a rope (WB u3-l5 #8): the wall, the board with its length, the rate of the upper end, the distance x of the lower end (u3e9q12)."""
    def draw(fig, ax):
        from matplotlib.patches import Circle, Rectangle
        _sketch(fig, ax)
        ax.plot([-3.6, 8.3], [0, 0], color='#333333', lw=1.6)
        ax.add_patch(Rectangle((-3.0, 0), 3.0, 10.6, fc='#d5d9e0', ec='#333333', lw=1.2))
        ax.plot([0.05, 0.05], [8.0, 11.9], color='#555555', lw=1.0)
        ax.plot([0, 6], [8, 0], color='#8a5a2b', lw=5, solid_capstyle='round', zorder=3)
        ax.plot(0, 8, 'o', color='#333333', ms=4, zorder=4)
        ax.plot([-1.5, -1.5], [11.5, 12.6], color='#333333', lw=1.8)                   # the worker on the roof
        ax.plot([-1.85, -1.5, -1.15], [10.6, 11.5, 10.6], color='#333333', lw=1.5)
        ax.plot([-1.5, 0.05], [12.3, 11.9], color='#333333', lw=1.4)
        ax.add_patch(Circle((-1.5, 12.95), 0.34, color='#333333'))
        ax.annotate('', (0.75, 10.0), (0.75, 8.3), arrowprops=dict(arrowstyle='->', color='#d04a1a', lw=1.4))
        ax.text(1.0, 8.95, r'$0.3\ \mathrm{m/s}$', fontsize=10, color='#d04a1a')
        ax.text(3.45, 4.5, r'$10\ \mathrm{m}$', fontsize=10)
        ax.plot([0.45, 0.45, 0], [0, 0.45, 0.45], color='#333333', lw=0.9)
        ax.annotate('', (-0.35, 0), (-0.35, 8), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(-1.0, 3.7, r'$y$', fontsize=12, color='#1f5fbf')
        ax.annotate('', (0, -0.8), (6, -0.8), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(2.8, -1.75, r'$x$', fontsize=12, color='#1f5fbf')
        ax.set_xlim(-3.8, 8.5); ax.set_ylim(-2.0, 13.5)
    return draw


# ================================================================== Exam 9
E9 = [
# [6p] 2026r #10: an expression that collapses by an identity to one reciprocal function (1 + cot^2 x = csc^2 x, so 3 csc x), then f'(x); options = sec/csc x sign
Q('u3e9q1', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'3(1+\cot^{2}x)\sin x', 3*(1+cot(x)**2)*sin(x))),
  [O(r'-3\csc x\cot x', -3*csc(x)*cot(x)), O(r'3\csc x\cot x', 3*csc(x)*cot(x)), O(r'3\sec x\tan x', 3*sec(x)*tan(x)), O(r'-3\sec x\tan x', -3*sec(x)*tan(x))],
  r"$1+\cot^2x=\csc^2x$ ، إذن: $f(x)=3\csc^2x\sin x=3\csc x$" "\n" r"$f'(x)=-3\csc x\cot x$",
  truth=Dx(3*(1+cot(x)**2)*sin(x))),
# [6b1] 2025 #1: f'(x) of ln(a x^5) with a constant parameter a; options = a kept x 1/x vs x
Q('u3e9q2', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، حيث: $a>0\ ,\ a\ne1$ ، فإنّ $f'(x)$ هي:", (r'\ln(ax^{5})', log(a*x**5))),
  [O(r'\frac{5}{x}', 5/x), O(r'\frac{5a}{x}', 5*a/x), O(r'5x', 5*x), O(r'5ax', 5*a*x)],
  r"$f(x)=\ln a+5\ln x$ ، و $\ln a$ عدد ثابت" "\n" r"$f'(x)=\dfrac5x$",
  truth=Dx(log(a*x**5))),
# [6n1] 2023 #15: interval of motion in the negative direction for t^3 - k t^2 + c; options = list of intervals built from t = 5 (a = 0), t = 10 (v = 0), infinity
IndexQ('u3e9q3', U3[1], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»\ ,\ t\ge 0$ موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. ما الفترة الزمنية التي يتحرّك فيها الجسم في الاتجاه السالب؟", (r't^{3}-15t^{2}+6', t**3-15*t**2+6)),
  [T(r'$(0,\ 10)$', Interval.open(0, 10)), T(r'$(10,\ \infty)$', Interval.open(10, oo)), T(r'$(5,\ 10)$', Interval.open(5, 10)), T(r'$(5,\ \infty)$', Interval.open(5, oo))],
  r"$v(t)=3t^2-30t=3t(t-10)$" "\n" r"$v(t)<0$ عندما $0<t<10$ ، فيتحرّك الجسم في الاتجاه السالب في الفترة $(0,\,10)$",
  truth=lambda vals: only(vals, lambda iv: iv == solve_univariate_inequality(diff(t**3-15*t**2+6, t) < 0, t, relational=False))),
# [7c3] 2025s #3: h = g(x) e^(-x), g from a graph, h' at the smooth maximum of g (g' = 0 there); options = sign x magnitude (g' taken as 1, the slope of the straight piece)
Q('u3e9q4', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $g(x)$. إذا كان: $h(x)=g(x)e^{-x}$ ، فإنّ $h'(3)$ هي:",
  [O(r'-6e^{-3}', -6*exp(-3)), O(r'6e^{-3}', 6*exp(-3)), O(r'-5e^{-3}', -5*exp(-3)), O(r'5e^{-3}', 5*exp(-3))],
  r"$h'(x)=g'(x)e^{-x}-g(x)e^{-x}$" "\n" r"من الشكل: $g(3)=6$ ، و $g'(3)=0$ (قمة ملساء)، إذن: $h'(3)=(0-6)e^{-3}=-6e^{-3}$",
  truth=diff(G9*exp(-x), x).subs(x, 3),
  figure=figure('u3e9q4', fig_hump9(), 3.9, 2.9)),
# [7f] 2025s #7: point on k/(x + c) with x < -c where f' has a given value; options = which root x sign of y (not m1q13's function)
Q('u3e9q5', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x<-2$ ، فإنّ إحداثيَّي النقطة التي يكون عندها $f'(x)=-3$ هما:", (r'\frac{12}{x+2}', 12/(x+2))),
  [O(r'(-4,\ -6)', Tuple(-4, -6), 'tuple'), O(r'(-4,\ 6)', Tuple(-4, 6), 'tuple'), O(r'(0,\ 6)', Tuple(0, 6), 'tuple'), O(r'(0,\ -6)', Tuple(0, -6), 'tuple')],
  r"$f'(x)=-\dfrac{12}{(x+2)^2}=-3 \Rightarrow (x+2)^2=4 \Rightarrow x=0$ أو $x=-4$" "\n" r"الشرط $x<-2$ يرفض $x=0$ ، إذن $x=-4$ ، و $f(-4)=\dfrac{12}{-2}=-6$",
  truth=lambda: (lambda r_: Tuple(r_, 12/(r_+2)))([r_ for r_ in solve(Dx(12/(x+2))+3, x) if r_ < -2][0])),
# [8c1] 2026r #8: x of the horizontal tangent of a^(c - x^2); options = list (the zeros of the exponent, f(0) instead of x)
Q('u3e9q6', U3[3], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ قيمة $x$ التي يكون عندها لمنحنى الاقتران $f(x)$ مماس أفقيّ هي:", (r'2^{4-x^{2}}', 2**(4-x**2))),
  [O('0', 0), O('2', 2), O('-2', -2), O('16', 16)],
  r"$f'(x)=2^{4-x^2}\ln2\cdot(-2x)$" "\n" r"$2^{4-x^2}\ln2\ne0$ دائمًا، فـ $-2x=0 \Rightarrow x=0$",
  truth=lambda: solve(Dx(2**(4-x**2)), x)[0]),
# [8d2] 2023 #8: parametric x = k cot^2 t, y = csc^2 t, dy/dx constant (csc^2 = 1 + cot^2); options = list (sign, chain factor dropped in dx/dt, in both derivatives)
Q('u3e9q7', U3[3], 'medium',
  F(r"إذا كان: $x=«0»\ ,\ y=«1»\ ,\ 0<t<\frac{\pi}{2}$ ، فإنّ مشتقة المعادلة الوسيطية $\dfrac{dy}{dx}$ هي:", (r'2\cot^{2}t', 2*cot(t)**2), (r'\csc^{2}t', csc(t)**2)),
  [O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{2}', -R(1, 2)), O(r'-\frac{1}{2}\csc^{2}t', -csc(t)**2/2), O(r'\frac{1}{2}\sec t', sec(t)/2)],
  r"$\dfrac{dy}{dt}=-2\csc^2t\cot t$ ، و $\dfrac{dx}{dt}=-4\cot t\csc^2t$" "\n" r"$\dfrac{dy}{dx}=\dfrac{-2\csc^2t\cot t}{-4\cot t\csc^2t}=\dfrac12$",
  truth=diff(csc(t)**2, t)/diff(2*cot(t)**2, t)),
# [l3f] E (expected; WB u3-l3 #16), template 2026 #9 (trig derivative + identity): f = 6 sin x - 2 sin^3 x, f' simplifies to 6 cos^3 x; options = power x sign
Q('u3e9q8', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'6\sin x-2\sin^{3}x', 6*sin(x)-2*sin(x)**3)),
  [O(r'6\cos^{3}x', 6*cos(x)**3), O(r'-6\cos^{3}x', -6*cos(x)**3), O(r'6\cos^{2}x', 6*cos(x)**2), O(r'-6\cos^{2}x', -6*cos(x)**2)],
  r"$f'(x)=6\cos x-6\sin^2x\cos x=6\cos x(1-\sin^2x)$" "\n" r"$f'(x)=6\cos x\cdot\cos^2x=6\cos^3x$",
  truth=Dx(6*sin(x)-2*sin(x)**3)),
# [9b2] 2024 #10: dy/dx of x^(k/x) by logarithmic differentiation, answer in x and y; options = factor y kept/forgotten x denominator x^2 kept/dropped (not m5q20, m7q21)
Q('u3e9q9', U3[4], 'medium',
  F(r"إذا كانت: $y=«0»\ ,\ x>0$ ، فإنّ ميل المماس لمنحنى العلاقة $y$ عند أيّ نقطة تقع عليها، هو:", (r'x^{\frac{3}{x}}', x**(3/x))),
  [O(r'\frac{3y(1-\ln x)}{x^{2}}', 3*x**(3/x)*(1-log(x))/x**2, sym={'y': x**(3/x)}), O(r'\frac{3(1-\ln x)}{x^{2}}', 3*(1-log(x))/x**2),
   O(r'3y(1-\ln x)', 3*x**(3/x)*(1-log(x)), sym={'y': x**(3/x)}), O(r'3(1-\ln x)', 3*(1-log(x)))],
  r"$\ln y=\dfrac{3\ln x}{x}$" "\n" r"$\dfrac1y\dfrac{dy}{dx}=\dfrac{3-3\ln x}{x^2} \Rightarrow \dfrac{dy}{dx}=\dfrac{3y(1-\ln x)}{x^2}$",
  truth=Dx(x**(3/x))),
# [l4f] E (expected; WB u3-l4 #15), template 2025s #7 (a point where the slope has a given value): the first-quadrant point of an ellipse with slope -3/4; options = points
# (the other lattice point of the curve, from the slope taken as -y/x; the coordinates swapped; y^2 = 4 read as y = 4)
Q('u3e9q10', U3[4], 'medium',
  F(r"إحداثيا النقطة الواقعة في الربع الأول على منحنى العلاقة: $«0»=52$ ، التي يكون عندها ميل المماس $-\frac{3}{4}$ ، هما:", (r'x^{2}+4y^{2}', x**2+4*y**2)),
  [O(r'(6,\ 2)', Tuple(6, 2), 'tuple'), O(r'(4,\ 3)', Tuple(4, 3), 'tuple'), O(r'(2,\ 6)', Tuple(2, 6), 'tuple'), O(r'(12,\ 4)', Tuple(12, 4), 'tuple')],
  r"$2x+8y\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{x}{4y}=-\dfrac34 \Rightarrow x=3y$" "\n" r"$9y^2+4y^2=52 \Rightarrow y^2=4$ ، وفي الربع الأول: $y=2$ ، $x=6$",
  truth=lambda: [Tuple(a_, b_) for a_, b_ in solve([x**2+4*y**2-52, idiff(x**2+4*y**2-52, y, x)+R(3, 4)], [x, y]) if a_ > 0 and b_ > 0][0]),
# [10j] 2023 written Q3c: sand from a truck forms a cone whose height equals its base diameter (h = 2r), dV/dt given -> dh/dt at a height, V formula given;
# options = list of values (r = h, r = 2h, r treated as a constant)
Q('u3e9q11', U3[5], 'medium',
  r"يسقط رمل من شاحنة متوقّفة بمعدّل $50\ \text{cm}^3\text{/s}$ ، فيتجمّع على شكل مخروط دائري قائم، ارتفاعه يساوي طول قُطر قاعدته دائمًا. إذا كان حجم المخروط: $V=\frac{1}{3}\pi r^{2}h$ ، فإنّ معدّل تغيّر ارتفاع المخروط عندما يكون ارتفاعه $10\ \text{cm}$ هو:",
  [O(r'\frac{2}{\pi}', 2/pi, units='cm/s'), O(r'\frac{1}{2\pi}', 1/(2*pi), units='cm/s'), O(r'\frac{1}{8\pi}', 1/(8*pi), units='cm/s'), O(r'\frac{6}{\pi}', 6/pi, units='cm/s')],
  r"$h=2r \Rightarrow r=\dfrac h2 \Rightarrow V=\dfrac13\pi\left(\dfrac h2\right)^2h=\dfrac{\pi h^3}{12}$" "\n" r"$\dfrac{dV}{dt}=\dfrac{\pi h^2}{4}\dfrac{dh}{dt} \Rightarrow 50=25\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=\dfrac{2}{\pi}\ \text{cm/s}$",
  truth=50/diff(pi*(s/2)**2*s/3, s).subs(s, 10)),
# [l5c] E (expected; WB u3-l5 #8), template 2023 #11 (sign in a distance rate): a 10 m board pulled up a wall (figure), the upper end rises at 0.3 m/s,
# rate of the distance of the lower end at 6 m; options = sign x ratio y/x vs x/y (not u3e2q12's ladder)
Q('u3e9q12', U3[5], 'medium',
  r"يسحب عامل بناء لوحًا خشبيًّا طوله $10\ \text{m}$ إلى الأعلى بجانب جدار مبنى، باستعمال حبل رُبط بأحد طرفيه كما في الشكل الآتي، فيرتفع هذا الطرف مُلامسًا الجدار بمعدّل $0.3\ \text{m/s}$ ، وينزلق الطرف الآخر على الأرض. معدّل تغيّر بُعد الطرف الآخر عن الجدار عندما يكون على بُعد $6\ \text{m}$ منه هو:",
  [D('-0.4', units='m/s'), D('0.4', units='m/s'), D('-0.225', units='m/s'), D('0.225', units='m/s')],
  r"$x^2+y^2=100$ ، وعند $x=6$: $y=8$" "\n" r"$x\dfrac{dx}{dt}+y\dfrac{dy}{dt}=0 \Rightarrow 6\dfrac{dx}{dt}+8(0.3)=0 \Rightarrow \dfrac{dx}{dt}=-0.4\ \text{m/s}$",
  truth=lambda: (lambda x0, L0, rate: -sqrt(L0**2-x0**2)*rate/x0)(6, 10, R(3, 10)),
  figure=figure('u3e9q12', fig_board9(), 3.2, 3.4)),
]

# ------------------------------------------------------------------ exam 10: figures and graphs
F10Q8, G10Q8 = [(0, 1), (3, 4), (6, 1)], [(0, 6), (2, 2), (6, 6)]     # u3e10q8: both on straight pieces at x = 4


def fig_bridge10():
    """observer on a bridge above a river watching a boat (2025 #12 style): the height with a right angle at its foot, the boat with its arrow, the sight line, theta at the observer (u3e10q11)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Circle, Polygon, Rectangle
        _sketch(fig, ax)
        oy, bx = 5.0, -4.0
        ax.add_patch(Rectangle((-5.6, -0.7), 8.1, 0.7, fc='#cfe3f7', ec='none'))
        ax.plot([-5.6, 2.5], [0, 0], color='#1f5fbf', lw=1.4)
        ax.add_patch(Rectangle((-0.9, oy - 0.3), 3.4, 0.3, fc='#8d939c', ec='#333333', lw=1))     # the bridge deck
        ax.add_patch(Rectangle((1.5, -0.7), 0.5, oy + 0.4, fc='#b4b9c1', ec='#333333', lw=1))     # a pier
        ax.plot([0, 0], [oy, oy + 0.75], color='#333333', lw=1.8)                                  # the observer
        ax.plot([-0.22, 0, 0.22], [oy, oy + 0.35, oy], color='#333333', lw=1.3)
        ax.add_patch(Circle((0, oy + 0.98), 0.22, color='#333333'))
        ax.plot([0, 0], [0, oy - 0.3], color='#555555', lw=1.1, ls='--')
        ax.plot([-0.25, -0.25, 0], [0, 0.25, 0.25], color='#333333', lw=0.9)
        ax.text(0.15, 2.1, r'$30\ \mathrm{m}$', fontsize=10)
        ax.plot([0, bx + 0.05], [oy - 0.3, 0.16], color='#555555', lw=1.2)
        ax.add_patch(Polygon([[bx - 0.75, 0.2], [bx + 0.75, 0.2], [bx + 0.45, -0.12], [bx - 0.5, -0.12]], closed=True, color='#d04a1a', zorder=5))
        ax.plot([bx - 0.1, bx - 0.1], [0.2, 0.95], color='#333333', lw=1.2, zorder=5)
        ax.add_patch(Polygon([[bx - 0.05, 0.95], [bx - 0.05, 0.3], [bx + 0.5, 0.3]], closed=True, color='#f2f2f2', ec='#555555', lw=0.8, zorder=5))
        ax.annotate('', (bx + 2.0, -0.42), (bx + 0.3, -0.42), arrowprops=dict(arrowstyle='->', color='#333333', lw=1.2))
        ang = math.degrees(math.atan2(0.16 - (oy - 0.3), bx + 0.05))
        ax.add_patch(Arc((0, oy - 0.3), 2.2, 2.2, theta1=ang % 360, theta2=270, color='#d04a1a', lw=1.2))
        ax.text(-0.72, oy - 1.72, r'$\theta$', fontsize=12, color='#d04a1a')
        ax.set_xlim(-5.7, 2.7); ax.set_ylim(-0.9, oy + 1.4)
    return draw


def fig_well10():
    """cylindrical well in the ground (2026 #18 style): the depth and the diameter labelled, water up to a level h (u3e10q12)."""
    def draw(fig, ax):
        from matplotlib.patches import Ellipse, Rectangle
        _sketch(fig, ax)
        H, wl = 6.0, 2.3
        ax.add_patch(Rectangle((-3.5, -0.6), 7.0, H + 0.6, fc='#eadfca', ec='none'))
        ax.add_patch(Rectangle((-2, 0), 4, H, fc='white', ec='none'))
        ax.add_patch(Ellipse((0, 0), 4, 0.8, fc='white', ec='none'))
        ax.plot([-3.5, -2], [H, H], color='#333333', lw=1.4); ax.plot([2, 3.5], [H, H], color='#333333', lw=1.4)
        ax.fill_between([-2, 2], [0, 0], [wl, wl], color='#9cc3ef', alpha=0.8)
        ax.add_patch(Ellipse((0, wl), 4, 0.8, color='#7fb0e6'))
        ax.add_patch(Ellipse((0, 0), 4, 0.8, color='#9cc3ef', ec='#333333', lw=1.4))
        ax.plot([-2, -2], [0, H], color='#333333', lw=1.6); ax.plot([2, 2], [0, H], color='#333333', lw=1.6)
        ax.add_patch(Ellipse((0, H), 4, 0.8, fc='white', ec='#333333', lw=1.4))
        ax.annotate('', (4.0, 0), (4.0, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(4.15, H/2 - 0.1, r'$20\ \mathrm{m}$', fontsize=10)
        ax.annotate('', (-2, H + 0.8), (2, H + 0.8), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(-0.45, H + 1.0, r'$2\ \mathrm{m}$', fontsize=10)
        ax.text(-0.25, wl/2 - 0.2, r'$h$', fontsize=12, color='#1f5fbf')
        ax.set_xlim(-3.6, 5.9); ax.set_ylim(-0.8, H + 1.7)
    return draw


# ================================================================== Exam 10
E10 = [
# [6a6] 2023 #4: dy/dx at x = pi/4 of k/sin x (csc derivative or quotient rule); options = sign x magnitude 6 vs 3 sqrt 2 (sin^2 x in the denominator vs sin x)
Q('u3e10q1', U3[1], 'easy',
  F(r"إذا كان: $y=«0»$ ، فإنّ $\left.\dfrac{dy}{dx}\right|_{x=\frac{\pi}{4}}$ هي:", (r'\frac{3\sqrt{2}}{\sin x}', 3*sqrt(2)/sin(x))),
  [O('-6', -6), O('6', 6), O(r'-3\sqrt{2}', -3*sqrt(2)), O(r'3\sqrt{2}', 3*sqrt(2))],
  r"$y=3\sqrt2\csc x \Rightarrow \dfrac{dy}{dx}=-3\sqrt2\csc x\cot x$" "\n" r"عند $x=\frac{\pi}{4}$: $-3\sqrt2\cdot\sqrt2\cdot1=-6$",
  truth=Dx(3*sqrt(2)/sin(x)).subs(x, pi/4)),
# [6f1] 2025 #5: slope of the normal to a^(-kx) at x = log_a b; options = sign (negative reciprocal vs plain reciprocal) x value of a^(-kx) there (1/25 vs 25)
Q('u3e10q2', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ ميل العمودي على المماس لمنحنى الاقتران $f(x)$ عندما $x=\log_{3}5$ هو:", (r'3^{-2x}', 3**(-2*x))),
  [O(r'\frac{25}{2\ln 3}', 25/(2*log(3))), O(r'-\frac{25}{2\ln 3}', -25/(2*log(3))), O(r'\frac{1}{50\ln 3}', 1/(50*log(3))), O(r'-\frac{1}{50\ln 3}', -1/(50*log(3)))],
  r"$f'(x)=-2\ln3\cdot3^{-2x}$ ، و $3^{-2\log_35}=5^{-2}=\dfrac{1}{25}$ ، فميل المماس $-\dfrac{2\ln3}{25}$" "\n" r"ميل العمودي: $-\dfrac{1}{f'}=\dfrac{25}{2\ln3}$",
  truth=-1/Dx(3**(-2*x)).subs(x, log(5, 3))),
# [6k1] 2024s #4: cubic s(t), velocity at the instant the acceleration is zero; options = sign (speed vs velocity) x magnitude (the single term 24 t at t = 4)
Q('u3e10q3', U3[1], 'medium',
  F(r"إذا كان الاقتران: $s(t)=«0»\ ,\ t\ge 0$ يُمثّل موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، فإنّ سرعة الجسم عندما يكون تسارعه صفرًا هي:", (r't^{3}-12t^{2}+3', t**3-12*t**2+3)),
  [O('-48', -48, units='m/s'), O('48', 48, units='m/s'), O('-96', -96, units='m/s'), O('96', 96, units='m/s')],
  r"$v(t)=3t^2-24t$ ، $a(t)=6t-24=0 \Rightarrow t=4$" "\n" r"$v(4)=3(16)-24(4)=48-96=-48\ \text{m/s}$",
  truth=lambda: (lambda s_: diff(s_, t).subs(t, solve(diff(s_, t, 2), t)[0]))(t**3-12*t**2+3)),
# [7d] 2025 #6: dy/dx of (a + sin 2x)/(b + cos 2x), numerator simplified by sin^2 + cos^2, denominator rewritten as (b - 1 + 2 cos^2 x)^2;
# options = numerator constant 2 vs 1 x denominator form (right, wrong identity, not rewritten); not m1q12's numbers
Q('u3e10q4', U3[2], 'hard',
  F(r"إذا كان: $y=«0»$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'\frac{3+\sin 2x}{2+\cos 2x}', (3+sin(2*x))/(2+cos(2*x)))),
  [O(r'\frac{6\sin 2x+4\cos 2x+2}{(1+2\cos^{2}x)^{2}}', (6*sin(2*x)+4*cos(2*x)+2)/(1+2*cos(x)**2)**2),
   O(r'\frac{6\sin 2x+4\cos 2x+1}{(1+2\cos^{2}x)^{2}}', (6*sin(2*x)+4*cos(2*x)+1)/(1+2*cos(x)**2)**2),
   O(r'\frac{6\sin 2x+4\cos 2x+2}{(3+2\cos^{2}x)^{2}}', (6*sin(2*x)+4*cos(2*x)+2)/(3+2*cos(x)**2)**2),
   O(r'\frac{6\sin 2x+4\cos 2x+1}{(2+\cos 2x)^{2}}', (6*sin(2*x)+4*cos(2*x)+1)/(2+cos(2*x))**2)],
  r"$\dfrac{dy}{dx}=\dfrac{2\cos2x\,(2+\cos2x)-(3+\sin2x)(-2\sin2x)}{(2+\cos2x)^2}=\dfrac{4\cos2x+6\sin2x+2(\cos^22x+\sin^22x)}{(2+\cos2x)^2}$" "\n"
  r"البسط $6\sin2x+4\cos2x+2$ ، و $2+\cos2x=2+2\cos^2x-1=1+2\cos^2x$",
  truth=diff((3+sin(2*x))/(2+cos(2*x)), x)),
# [l2a] E (expected; WB u3-l2 #19), template 2026 #12 (rate of a rational model, units in the options): v(t) = k/(2t + c), acceleration at a given t; options = sign x denominator squared or not
Q('u3e10q5', U3[2], 'easy',
  F(r"يُمثّل الاقتران: $v(t)=«0»\ ,\ t\ge 0$ سرعة عربة (بالمتر لكل ثانية) تتحرّك في مسار مستقيم، حيث $t$ الزمن بالثواني. تسارع العربة عندما $t=1$ هو:", (r'\frac{20}{2t+3}', 20/(2*t+3))),
  [O(r'-\frac{8}{5}', -R(8, 5), units='m/s^2'), O(r'\frac{8}{5}', R(8, 5), units='m/s^2'), O('-8', -8, units='m/s^2'), O('8', 8, units='m/s^2')],
  r"$a(t)=v'(t)=-\dfrac{20\cdot2}{(2t+3)^2}=-\dfrac{40}{(2t+3)^2}$" "\n" r"$a(1)=-\dfrac{40}{25}=-\dfrac85\ \text{m/s}^2$",
  truth=diff(20/(2*t+3), t).subs(t, 1)),
# [8d1] 2026 #15: parametric x = a sec t, y = tan t + c at a special t; options = dy/dx vs dx/dy x (sec t)' taken as sec^2 t
Q('u3e10q6', U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، حيث: $-\frac{\pi}{2}<t<\frac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ عندما $t=\frac{\pi}{3}$ هو:", (r'3\sec t', 3*sec(t)), (r'\tan t-1', tan(t)-1)),
  [O(r'\frac{2\sqrt{3}}{9}', 2*sqrt(3)/9), O(r'\frac{3\sqrt{3}}{2}', 3*sqrt(3)/2), O(r'\frac{1}{3}', R(1, 3)), O('3', 3)],
  r"$\dfrac{dy}{dx}=\dfrac{\sec^2t}{3\sec t\tan t}=\dfrac{\sec t}{3\tan t}$" "\n" r"عند $t=\frac{\pi}{3}$: $\dfrac{2}{3\sqrt3}=\dfrac{2\sqrt3}{9}$",
  truth=(diff(tan(t)-1, t)/diff(3*sec(t), t)).subs(t, pi/3)),
# [8j] 2025s #9: (f o g)'(a) from a list of four values (f(3) a decoy); options = sign x f'(3) vs f(3) as the outer factor
Q('u3e10q7', U3[3], 'easy',
  r"إذا كان: $h(x)=(f\circ g)(x)$ ، وكان: $f(3)=5$ ، $f'(3)=-1$ ، $g(1)=3$ ، $g'(1)=4$ ، فإنّ $h'(1)$ هي:",
  [O('-4', -4), O('4', 4), O('20', 20), O('-20', -20)],
  r"$h'(x)=f'\big(g(x)\big)\cdot g'(x)$" "\n" r"$h'(1)=f'\big(g(1)\big)\cdot g'(1)=f'(3)\cdot4=(-1)(4)=-4$",
  truth=lambda: (lambda f_, g_: diff(f_.subs(u, g_), x).subs(x, 1))(8-u, 4*x-1)),
# [8k1] 2026 #14: two piecewise-linear graphs, h = f^2 - 2g (the other use, u3e13q8, has g^2 + 2f); options = sign of f'(a) x sign of g'(a)
Q('u3e10q8', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f^{2}(x)-2g(x)$ ، فإنّ $h'(4)$ هي:",
  [O('-8', -8), O('-4', -4), O('4', 4), O('8', 8)],
  r"من الشكل: $f(4)=3$ ، $f'(4)=-1$ ، $g'(4)=1$" "\n" r"$h'(4)=2f(4)f'(4)-2g'(4)=2(3)(-1)-2(1)=-8$",
  truth=lambda: (lambda fv, fs, gv, gs: 2*fv(4)*fs(4)-2*gs(4))(*pw(F10Q8), *pw(G10Q8)),
  figure=figure('u3e10q8', draw_two(F10Q8, G10Q8, 6, 6, (0.05, 2.45), (3.95, 5.25)))),
# [9a2] 2023 #9: y^2 = k cos(c e^(ln x)) at a point, simplify e^(ln x) first; options = sign x sin vs cos value at pi/3
Q('u3e10q9', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ ميل المماس لمنحنى العلاقة عند النقطة $(2,\,1)$ هو:", (r'y^{2}', y**2), (r'2\cos\left(\frac{\pi}{6}e^{\ln x}\right)', 2*cos(pi*x/6))),
  [O(r'-\frac{\pi\sqrt{3}}{12}', -pi*sqrt(3)/12), O(r'\frac{\pi\sqrt{3}}{12}', pi*sqrt(3)/12), O(r'-\frac{\pi}{12}', -pi/12), O(r'\frac{\pi}{12}', pi/12)],
  r"$e^{\ln x}=x \Rightarrow y^2=2\cos\dfrac{\pi x}{6} \Rightarrow 2y\dfrac{dy}{dx}=-\dfrac{\pi}{3}\sin\dfrac{\pi x}{6}$" "\n" r"عند $(2,\,1)$: $2\dfrac{dy}{dx}=-\dfrac{\pi}{3}\cdot\dfrac{\sqrt3}{2} \Rightarrow \dfrac{dy}{dx}=-\dfrac{\pi\sqrt3}{12}$",
  truth=imp(y**2-2*cos(pi*x/6), (2, 1))),
# [9b2] 2024 #10: dy/dx of a variable base and exponent (x^(sin x), product rule after ln; the first use x^(3/x) has the quotient rule), answer in x and y;
# options = factor y kept/forgotten x denominator x kept/dropped ((ln x)' taken as 1); not m5q20, m7q21
Q('u3e10q10', U3[4], 'medium',
  F(r"إذا كانت: $y=«0»\ ,\ x>0$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'x^{\sin x}', x**sin(x))),
  [O(r'y\left(\cos x\ln x+\frac{\sin x}{x}\right)', x**sin(x)*(cos(x)*log(x)+sin(x)/x), sym={'y': x**sin(x)}), O(r'\cos x\ln x+\frac{\sin x}{x}', cos(x)*log(x)+sin(x)/x),
   O(r'y(\cos x\ln x+\sin x)', x**sin(x)*(cos(x)*log(x)+sin(x)), sym={'y': x**sin(x)}), O(r'\cos x\ln x+\sin x', cos(x)*log(x)+sin(x))],
  r"$\ln y=\sin x\ln x$" "\n" r"$\dfrac1y\dfrac{dy}{dx}=\cos x\ln x+\dfrac{\sin x}{x} \Rightarrow \dfrac{dy}{dx}=y\left(\cos x\ln x+\dfrac{\sin x}{x}\right)$",
  truth=Dx(x**sin(x))),
# [10d] 2025 #12: an observer at a height (on a bridge, 30 m above a river) watching a boat at 18 km/h, dtheta/dt when the boat is right below (figure); options = sign x km/h not converted to m/h
Q('u3e10q11', U3[5], 'medium',
  r"يقف راصد على جسر يرتفع $30\ \text{m}$ عن سطح نهر، ويتابع قاربًا يتحرّك في مسار مستقيم نحو النقطة الواقعة أسفله بسرعة ثابتة تبلغ $18\ \text{km/h}$ كما في الشكل الآتي، فإنّ معدّل تغيّر الزاوية $\theta$ عندما يكون القارب أسفل الراصد تمامًا هو:",
  [O('-600', -600, units='rad/h'), O('600', 600, units='rad/h'), D('-0.6', units='rad/h'), D('0.6', units='rad/h')],
  r"$\tan\theta=\dfrac{x}{30}$ ، حيث $x$ بُعد القارب الأفقي عن النقطة أسفل الراصد بالمتر، و $\dfrac{dx}{dt}=-18000\ \text{m/h}$" "\n" r"$\sec^2\theta\,\dfrac{d\theta}{dt}=\dfrac{1}{30}\cdot\dfrac{dx}{dt}$ ، وأسفل الراصد: $\theta=0$ ، $\sec^2\theta=1$: $\dfrac{d\theta}{dt}=-600\ \text{rad/h}$",
  truth=diff(atan(s/30), s).subs(s, 0)*(-18000),
  figure=figure('u3e10q11', fig_bridge10(), 3.5, 3.0)),
# [10h] 2026 #18: a well (figure with depth and diameter) drained in L/min, constant dh/dt in m/min; options = L -> m^3 conversion done or not x base area pi r^2 vs the depth used instead of r^2
Q('u3e10q12', U3[5], 'medium',
  r"يُبيّن الشكل الآتي بئر ماء أسطوانية، عمقها $20\ \text{m}$ ، وطول قُطر قاعدتها $2\ \text{m}$. سُحب الماء من البئر بمعدّل $200\ \text{L/min}$ ، فإنّ معدّل تغيّر ارتفاع الماء في البئر عند أيّ لحظة هو:",
  [O(r'-\frac{1}{5\pi}', -1/(5*pi), units='m/min'), O(r'-\frac{1}{100\pi}', -1/(100*pi), units='m/min'), O(r'-\frac{200}{\pi}', -200/pi, units='m/min'), O(r'-\frac{10}{\pi}', -10/pi, units='m/min')],
  r"$200\ \text{L/min}=0.2\ \text{m}^3\text{/min}$ ، و $r=1\ \text{m}$" "\n" r"$V=\pi r^2h=\pi h \Rightarrow -0.2=\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=-\dfrac{1}{5\pi}\ \text{m/min}$",
  truth=-R(200, 1000)/(pi*R(2, 2)**2),
  figure=figure('u3e10q12', fig_well10(), 3.1, 3.1)),
]

# ------------------------------------------------------------------ exam 11: figures and graphs
F11Q4, G11Q4 = [(0, 4), (1, 2), (7, 5)], [(0, 5), (2, 1), (6, 5)]     # u3e11q4: f has slope 1/2 at x = 3, g(3) = 2, g'(3) = 1


def fig_iso11():
    """isosceles triangle standing on its base (WB u3-l5 #4): the two equal sides marked and labelled, theta at the vertex (u3e11q11)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc
        _sketch(fig, ax)
        half, L_ = math.radians(32), 8.0
        sx, cx_ = math.sin(half), math.cos(half)
        A_, B_, C_ = (0.0, L_*cx_), (-L_*sx, 0.0), (L_*sx, 0.0)
        ax.fill([A_[0], B_[0], C_[0]], [A_[1], B_[1], C_[1]], color='#dbe9f8')
        ax.plot([A_[0], B_[0], C_[0], A_[0]], [A_[1], B_[1], C_[1], A_[1]], color='#333333', lw=1.6)
        ax.add_patch(Arc(A_, 3.0, 3.0, theta1=270 - 32, theta2=270 + 32, color='#d04a1a', lw=1.2))
        ax.text(-0.22, A_[1] - 2.35, r'$\theta$', fontsize=12, color='#d04a1a')
        for sgn in (-1, 1):                                                     # a tick on each equal side
            mx, my = sgn*L_*sx/2, L_*cx_/2
            ax.plot([mx - 0.28*cx_, mx + 0.28*cx_], [my - sgn*0.28*sx, my + sgn*0.28*sx], color='#333333', lw=1.2)
        ax.text(-5.15, 3.5, r'$12\ \mathrm{cm}$', fontsize=10); ax.text(2.75, 3.5, r'$12\ \mathrm{cm}$', fontsize=10)
        ax.set_xlim(-5.4, 5.4); ax.set_ylim(-0.6, L_*cx_ + 0.6)
    return draw


def fig_barrel11():
    """upright oil barrel (2026 #18 style): the height and the base diameter labelled, oil up to a level h, two hoops (u3e11q12)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Ellipse
        _sketch(fig, ax)
        H, wl = 6, 3.3
        ax.fill_between([-2, 2], [0, 0], [wl, wl], color='#ecc97f', alpha=0.9)
        ax.add_patch(Ellipse((0, wl), 4, 0.8, color='#dcae55'))
        ax.add_patch(Ellipse((0, 0), 4, 0.8, color='#ecc97f', ec='#333333', lw=1.4))
        ax.plot([-2, -2], [0, H], color='#333333', lw=1.6); ax.plot([2, 2], [0, H], color='#333333', lw=1.6)
        ax.add_patch(Ellipse((0, H), 4, 0.8, fill=False, color='#333333', lw=1.4))
        for y0 in (2.0, 4.0):
            ax.add_patch(Arc((0, y0), 4, 0.8, theta1=180, theta2=360, color='#666666', lw=1))
        ax.annotate('', (2.6, 0), (2.6, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(2.75, H/2 - 0.1, r'$90\ \mathrm{cm}$', fontsize=10)
        ax.annotate('', (-2, -0.9), (2, -0.9), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(-0.72, -1.5, r'$60\ \mathrm{cm}$', fontsize=10)
        ax.text(-0.25, wl/2 - 0.75, r'$h$', fontsize=12, color='#7a4a10')
        ax.set_xlim(-2.6, 4.9); ax.set_ylim(-1.9, H + 0.8)
    return draw


# ================================================================== Exam 11
E11 = [
# [6a3] 2024 #2: f'(pi/2) of k sin(x + pi) - c x^2/pi, the trig term vanishes; options = list (sign of the polynomial term, cos(3 pi/2) taken as 1, as -1)
Q('u3e11q1', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{\pi}{2}\right)$ هي:", (r'4\sin(x+\pi)-\frac{3x^{2}}{\pi}', 4*sin(x+pi)-3*x**2/pi)),
  [O('-3', -3), O('3', 3), O('1', 1), O('-7', -7)],
  r"$f'(x)=4\cos(x+\pi)-\dfrac{6x}{\pi}$" "\n" r"$f'\left(\frac{\pi}{2}\right)=4\cos\dfrac{3\pi}{2}-\dfrac{6}{\pi}\cdot\dfrac{\pi}{2}=0-3=-3$",
  truth=Dx(4*sin(x+pi)-3*x**2/pi).subs(x, pi/2)),
# [6o] 2026 #9: f' x f collapses to a double angle; the other combination, f = 3 cos x - 3 sin x (u3e8q2 has 2 sin x + 2 cos x, m6q11 sin x - cos x); options = sign x sin/cos
Q('u3e11q2', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)\times f(x)$ هو:", (r'3\cos x-3\sin x', 3*cos(x)-3*sin(x))),
  [O(r'-9\cos 2x', -9*cos(2*x)), O(r'9\cos 2x', 9*cos(2*x)), O(r'-9\sin 2x', -9*sin(2*x)), O(r'9\sin 2x', 9*sin(2*x))],
  r"$f'(x)=-3\sin x-3\cos x=-3(\cos x+\sin x)$" "\n" r"$f'(x)f(x)=-9(\cos x+\sin x)(\cos x-\sin x)=-9(\cos^2x-\sin^2x)=-9\cos2x$",
  truth=Dx(3*cos(x)-3*sin(x))*(3*cos(x)-3*sin(x))),
# [6q] 2024s #9: f'(x) of a root of a power of x, power rule, answer as a radical (the 4th root of x^3 is in m5q11; here the exponent 4/3 keeps the root in the numerator); options = sign x root in the numerator vs denominator
Q('u3e11q3', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'\sqrt[3]{x^{4}}', x**R(4, 3))),
  [O(r'\frac{4}{3}\sqrt[3]{x}', R(4, 3)*x**R(1, 3)), O(r'-\frac{4}{3}\sqrt[3]{x}', -R(4, 3)*x**R(1, 3)),
   O(r'\frac{4}{3\sqrt[3]{x}}', R(4, 3)*x**R(-1, 3)), O(r'-\frac{4}{3\sqrt[3]{x}}', -R(4, 3)*x**R(-1, 3))],
  r"$f(x)=x^{\frac43} \Rightarrow f'(x)=\frac43x^{\frac43-1}=\frac43x^{\frac13}=\frac43\sqrt[3]{x}$",
  truth=Dx(x**R(4, 3))),
# [7c2] 2025 #3: two piecewise-linear graphs, u = f + k/g at a, f with a fractional slope; options = list (the whole sign flipped, sign of the quotient term, f' forgotten)
Q('u3e11q4', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $u(x)=f(x)+\dfrac{3}{g(x)}$ ، فإنّ $u'(3)$ هي:",
  [O(r'-\frac{1}{4}', -R(1, 4)), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{5}{4}', R(5, 4)), O(r'-\frac{3}{4}', -R(3, 4))],
  r"من الشكل: $f'(3)=\dfrac12$ ، $g(3)=2$ ، $g'(3)=1$" "\n" r"$u'(3)=f'(3)-\dfrac{3g'(3)}{(g(3))^2}=\dfrac12-\dfrac34=-\dfrac14$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(3)-3*gs(3)/gv(3)**2)(*pw(F11Q4), *pw(G11Q4)),
  figure=figure('u3e11q4', draw_two(F11Q4, G11Q4, 7, 6, (6.15, 3.8), (4.5, 2.55)))),
# [l2d] E (expected; WB u3-l2 #11), template 2026 #17 (y-intercept of a tangent): tangent to (1 + 2 sin x)/cos x at (pi, -1); options = sign of the slope x sign of the point's y
Q('u3e11q5', U3[2], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى الاقتران: $f(x)=«0»$ عند النقطة $(\pi,\,-1)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'\frac{1+2\sin x}{\cos x}', (1+2*sin(x))/cos(x))),
  [O(r'-2\pi-1', -2*pi-1), O(r'2\pi-1', 2*pi-1), O(r'1-2\pi', 1-2*pi), O(r'1+2\pi', 1+2*pi)],
  r"$f'(x)=\dfrac{2\cos^2x+(1+2\sin x)\sin x}{\cos^2x}=\dfrac{2+\sin x}{\cos^2x}$ ، و $f'(\pi)=2$" "\n" r"$l$: $y+1=2(x-\pi)$ ، وعند $x=0$: $y=-2\pi-1$",
  truth=lambda: (lambda f_: f_.subs(x, pi)-pi*Dx(f_).subs(x, pi))((1+2*sin(x))/cos(x))),
# [8f5] 2024 #8: dy/dx of log10(cot x), rewritten with 1/cot x = tan x; options = look-alike list, all over ln 10 (csc vs csc^2, the square moved, sec^2 instead of csc^2)
Q('u3e11q6', U3[3], 'medium',
  r"إذا كان: $y=\log(\cot x)\ ,\ 0<x<\frac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ هي:",
  [O(r'\frac{-\csc^{2}x\tan x}{\ln 10}', -csc(x)**2*tan(x)/log(10)), O(r'\frac{-\csc x}{\cot x\ln 10}', -csc(x)/(cot(x)*log(10))),
   O(r'\frac{-\csc x\tan^{2}x}{\ln 10}', -csc(x)*tan(x)**2/log(10)), O(r'\frac{\sec^{2}x\tan x}{\ln 10}', sec(x)**2*tan(x)/log(10))],
  r"$\dfrac{dy}{dx}=\dfrac{-\csc^2x}{\cot x\ln10}$" "\n" r"و $\dfrac{1}{\cot x}=\tan x$ ، إذن: $\dfrac{dy}{dx}=\dfrac{-\csc^2x\tan x}{\ln10}$",
  truth=diff(log(cot(x), 10), x)),
# [8l] 2026r #7: f'(x) of cx - k cos((ax)^2); options = sign x inner derivative (8x vs the coefficient 4 alone); not m10q18
Q('u3e11q7', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'2x-3\cos\left((2x)^{2}\right)', 2*x-3*cos((2*x)**2))),
  [O(r'2+24x\sin\left((2x)^{2}\right)', 2+24*x*sin((2*x)**2)), O(r'2-24x\sin\left((2x)^{2}\right)', 2-24*x*sin((2*x)**2)),
   O(r'2+12\sin\left((2x)^{2}\right)', 2+12*sin((2*x)**2)), O(r'2-12\sin\left((2x)^{2}\right)', 2-12*sin((2*x)**2))],
  r"$(2x)^2=4x^2$ ، ومشتقته $8x$" "\n" r"$f'(x)=2-3\left(-\sin\left((2x)^2\right)\cdot8x\right)=2+24x\sin\left((2x)^2\right)$",
  truth=Dx(2*x-3*cos((2*x)**2))),
# [8m] 2026r #11: k a^(1/(t+1)) with a fractional base in context (bees in a hive), rate at t = 1, the unit in the stem; options = sign x magnitude (the square of (t + 1) missing)
Q('u3e11q8', U3[3], 'hard',
  F(r"إذا كان الاقتران: $N(t)=«0»\ ,\ t\ge 0$ يُمثّل عدد النحلات في خليّة بعد $t$ أسبوع من بدء تربيتها، فإنّ معدّل نموّ عدد النحلات بعد أسبوع واحد (بالنحلة لكل أسبوع) هو:", (r'480\left(\frac{1}{16}\right)^{\frac{1}{t+1}}', 480*R(1, 16)**(1/(t+1)))),
  [O(r'30\ln 16', 30*log(16)), O(r'-30\ln 16', -30*log(16)), O(r'60\ln 16', 60*log(16)), O(r'-60\ln 16', -60*log(16))],
  r"$N'(t)=480\left(\frac{1}{16}\right)^{\frac{1}{t+1}}\ln\frac{1}{16}\cdot\left(-\dfrac{1}{(t+1)^2}\right)$" "\n" r"$N'(1)=480\cdot\dfrac14\cdot(-\ln16)\cdot\left(-\dfrac14\right)=30\ln16$",
  truth=diff(480*R(1, 16)**(1/(t+1)), t).subs(t, 1)),
# [l4e] E (expected; WB u3-l4 #10), template 2026 #16: slope of an ellipse x^2/a + y^2/b = 1 at a point; options = sign x reciprocal
Q('u3e11q9', U3[4], 'easy',
  F(r"ميل المماس لمنحنى العلاقة: $«0»=1$ عند النقطة $(1,\,3)$ هو:", (r'\frac{x^{2}}{2}+\frac{y^{2}}{18}', x**2/2+y**2/18)),
  [O('-3', -3), O('3', 3), O(r'-\frac{1}{3}', -R(1, 3)), O(r'\frac{1}{3}', R(1, 3))],
  r"$x+\dfrac{y}{9}\cdot\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{9x}{y}$" "\n" r"عند $(1,\,3)$: $\dfrac{dy}{dx}=-3$",
  truth=imp(x**2/2+y**2/18-1, (1, 3))),
# [l4i] E (expected; WB u3-l4 #12), template 2026 #16: d2y/dx2 of x^2 + y^2 = c at a point; options = list (the term (y')^2 dropped, its sign, the overall sign); not u3e2q10, m2q19
Q('u3e11q10', U3[4], 'hard',
  F(r"إذا كان: $«0»=10$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عند النقطة $(3,\,1)$ تساوي:", (r'x^{2}+y^{2}', x**2+y**2)),
  [O('-10', -10), O('10', 10), O('-1', -1), O('8', 8)],
  r"$x+y\,y'=0$ ، وعند $(3,\,1)$: $y'=-3$" "\n" r"$1+(y')^2+y\,y''=0 \Rightarrow 1+9+y''=0 \Rightarrow y''=-10$",
  truth=imp(x**2+y**2-10, (3, 1), order=2)),
# [10b] 2023 #12: isosceles triangle with fixed equal sides (figure), the angle rate -> the area rate at a special angle; options = cos vs sin x factor 1/2 of the area kept/lost
Q('u3e11q11', U3[5], 'medium',
  r"يُبيّن الشكل الآتي مثلثًا متطابق الضلعين، طول كلٍّ من ضلعيه المتطابقين $12\ \text{cm}$ ، وقياس الزاوية بينهما $\theta$. إذا تغيّرت $\theta$ بمعدّل $\frac{\pi}{36}\ \text{rad/min}$ ، فإنّ معدّل تغيّر مساحة المثلث عندما $\theta=\frac{\pi}{3}$ هو:",
  [O(r'\pi', pi, units='cm^2/min'), O(r'\sqrt{3}\pi', sqrt(3)*pi, units='cm^2/min'), O(r'2\pi', 2*pi, units='cm^2/min'), O(r'2\sqrt{3}\pi', 2*sqrt(3)*pi, units='cm^2/min')],
  r"$A=\dfrac12(12)(12)\sin\theta=72\sin\theta \Rightarrow \dfrac{dA}{dt}=72\cos\theta\cdot\dfrac{d\theta}{dt}$" "\n" r"$\dfrac{dA}{dt}=72\cdot\dfrac12\cdot\dfrac{\pi}{36}=\pi\ \text{cm}^2\text{/min}$",
  truth=diff(R(1, 2)*12*12*sin(s), s).subs(s, pi/3)*pi/36,
  figure=figure('u3e11q11', fig_iso11(), 3.2, 2.5)),
# [10h] 2026 #18: an oil barrel (figure with height and diameter) filled in L/min, constant dh/dt in cm/min; options = L -> cm^3 conversion done or not x base area pi r^2 vs the height used instead of r^2
Q('u3e11q12', U3[5], 'medium',
  r"يُبيّن الشكل الآتي برميل زيت أسطوانيًّا، ارتفاعه $90\ \text{cm}$ ، وطول قُطر قاعدته $60\ \text{cm}$. مُلئ البرميل بالزيت بمعدّل $18\ \text{L/min}$ ، فإنّ معدّل تغيّر ارتفاع الزيت في البرميل عند أيّ لحظة هو:",
  [O(r'\frac{20}{\pi}', 20/pi, units='cm/min'), O(r'\frac{1}{50\pi}', 1/(50*pi), units='cm/min'), O(r'\frac{200}{\pi}', 200/pi, units='cm/min'), O(r'\frac{1}{5\pi}', 1/(5*pi), units='cm/min')],
  r"$18\ \text{L/min}=18000\ \text{cm}^3\text{/min}$ ، و $r=30\ \text{cm}$" "\n" r"$V=\pi r^2h=900\pi h \Rightarrow 18000=900\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=\dfrac{20}{\pi}\ \text{cm/min}$",
  truth=18000/diff(pi*30**2*s, s),
  figure=figure('u3e11q12', fig_barrel11(), 2.9, 3.0)),
]

# ------------------------------------------------------------------ exam 12: graphs and contexts
F12Q5 = [(0, 3), (1, 6), (3, 2), (6, 5)]     # u3e12q5: f(2) = 4 on the falling piece of slope -2

# ================================================================== Exam 12
E12 = [
# [6b2] 2025s #1: f'(x) of ln(x^n / e), log laws first; options = u'/u vs u' x constant -1 kept/dropped
Q('u3e12q1', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، فإنّ $f'(x)$ هي:", (r'\ln\left(\frac{x^{3}}{e}\right)', log(x**3/E))),
  [O(r'\frac{3}{x}', 3/x), O(r'3x^{2}', 3*x**2), O(r'\frac{3}{x}-1', 3/x-1), O(r'3x^{2}-1', 3*x**2-1)],
  r"$f(x)=\ln x^3-\ln e=3\ln x-1$" "\n" r"$f'(x)=\dfrac3x$",
  truth=Dx(log(x**3/E))),
# [6e] 2024s #10: b^(kx) with the value of f'(a) given -> a; options = small integers (sign, the coefficient of x, the power of 25 taken as the answer)
Q('u3e12q2', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(a)=-50\ln 5$ ، فإنّ قيمة الثابت $a$ هي:", (r'5^{-2x}', 5**(-2*x))),
  [O('-1', -1), O('1', 1), O('-2', -2), O('2', 2)],
  r"$f'(x)=-2\ln5\cdot5^{-2x}$" "\n" r"$-2\ln5\cdot5^{-2a}=-50\ln5 \Rightarrow 5^{-2a}=25=5^2 \Rightarrow a=-1$",
  truth=lambda: [r_ for r_ in solve(diff(5**(-2*s), s)+50*log(5), s) if r_.is_real][0]),
# [6f3] 2026r #2: slope of the normal for a ln x + b/x at x = 1; options = tangent vs normal x sign
Q('u3e12q3', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، فإنّ ميل العمودي على المماس لمنحنى الاقتران $f(x)$ عندما $x=1$ هو:", (r'5\ln x+\frac{12}{x}', 5*log(x)+12/x)),
  [O(r'\frac{1}{7}', R(1, 7)), O(r'-\frac{1}{7}', -R(1, 7)), O('-7', -7), O('7', 7)],
  r"$f'(x)=\dfrac5x-\dfrac{12}{x^2}$ ، و $f'(1)=-7$ (ميل المماس)" "\n" r"ميل العمودي: $-\dfrac{1}{-7}=\dfrac17$",
  truth=-1/Dx(5*log(x)+12/x).subs(x, 1)),
# [7h] 2026 #11 and WB u3-l3 #22 (f'' = k^2 f): f'' - k^2 f for a sum of two exponentials, one term cancels (with e^(kx) + e^(-kx) the result would be 0, so the second exponent differs);
# options = sign x surviving exponential
Q('u3e12q4', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''(x)-4f(x)$ هي:", (r'e^{2x}+e^{-x}', exp(2*x)+exp(-x))),
  [O(r'-3e^{-x}', -3*exp(-x)), O(r'3e^{-x}', 3*exp(-x)), O(r'-3e^{2x}', -3*exp(2*x)), O(r'3e^{2x}', 3*exp(2*x))],
  r"$f'(x)=2e^{2x}-e^{-x}$ ، $f''(x)=4e^{2x}+e^{-x}$" "\n" r"$f''(x)-4f(x)=4e^{2x}+e^{-x}-4e^{2x}-4e^{-x}=-3e^{-x}$",
  truth=diff(exp(2*x)+exp(-x), x, 2)-4*(exp(2*x)+exp(-x))),
# [7c4] 2024 #4: g = -1/f with f read from a graph on a segment; options = sign x f^2 vs f in the denominator; different from m2q16
Q('u3e12q5', U3[2], 'medium',
  r"يُمثّل الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كان: $g(x)=\dfrac{-1}{f(x)}$ ، فإنّ $g'(2)$ هي:",
  [O(r'-\frac{1}{8}', -R(1, 8)), O(r'\frac{1}{8}', R(1, 8)), O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{2}', R(1, 2))],
  r"من الشكل: $f(2)=4$ ، و $f'(2)=-2$ (ميل القطعة من $(1,6)$ إلى $(3,2)$)" "\n" r"$g'(x)=\dfrac{f'(x)}{(f(x))^2}$ ، إذن: $g'(2)=\dfrac{-2}{16}=-\dfrac18$",
  truth=lambda: (lambda fv, fs: fs(2)/fv(2)**2)(*pw(F12Q5)),
  figure=figure('u3e12q5', fig_one(F12Q5, (0, 6), (0, 6), (4.15, 4.2)), 3.4, 2.9)),
# [8a] 2023 #1: f'(x) of e^(root x), here the fourth root; options = u' = 1/(4 root(x^3)) vs 1/(2 root x) (the square-root rule) x in the denominator vs flipped to the numerator
Q('u3e12q6', U3[3], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، فإنّ $f'(x)$ هي:", (r'e^{\sqrt[4]{x}}', exp(x**R(1, 4)))),
  [O(r'\frac{1}{4\sqrt[4]{x^{3}}}e^{\sqrt[4]{x}}', exp(x**R(1, 4))/(4*x**R(3, 4))), O(r'\frac{1}{2\sqrt[4]{x}}e^{\sqrt[4]{x}}', exp(x**R(1, 4))/(2*x**R(1, 4))),
   O(r'4\sqrt[4]{x^{3}}\,e^{\sqrt[4]{x}}', 4*x**R(3, 4)*exp(x**R(1, 4))), O(r'2\sqrt[4]{x}\,e^{\sqrt[4]{x}}', 2*x**R(1, 4)*exp(x**R(1, 4)))],
  r"$\sqrt[4]{x}=x^{\frac14}$ ، ومشتقته $\dfrac14x^{-\frac34}=\dfrac{1}{4\sqrt[4]{x^3}}$" "\n" r"$f'(x)=\dfrac{1}{4\sqrt[4]{x^3}}e^{\sqrt[4]{x}}$",
  truth=Dx(exp(x**R(1, 4)))),
# [8d1] 2026 #15: parametric x = a csc t, y = cot t + c at a special t (the other use, u3e10q6, has sec/tan); options = dy/dx vs dx/dy x (csc t)' taken as -csc^2 t
Q('u3e12q7', U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، حيث: $0<t<\pi$ ، فإنّ $\dfrac{dy}{dx}$ عندما $t=\frac{\pi}{6}$ هو:", (r'2\csc t', 2*csc(t)), (r'\cot t+3', cot(t)+3)),
  [O(r'\frac{\sqrt{3}}{3}', sqrt(3)/3), O(r'\sqrt{3}', sqrt(3)), O(r'\frac{1}{2}', R(1, 2)), O('2', 2)],
  r"$\dfrac{dy}{dx}=\dfrac{-\csc^2t}{-2\csc t\cot t}=\dfrac{\csc t}{2\cot t}$" "\n" r"عند $t=\frac{\pi}{6}$: $\dfrac{2}{2\sqrt3}=\dfrac{\sqrt3}{3}$",
  truth=(diff(cot(t)+3, t)/diff(2*csc(t), t)).subs(t, pi/6)),
# [8i] 2025 #10: k^(cot x), f'(a) given as a logarithm -> k; options = +-k, +-1/k
IndexQ('u3e12q8', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'\left(\frac{\pi}{4}\right)=8\ln\left(\frac{1}{4}\right)$ ، فإنّ قيمة الثابت $k$ هي:", (r'k^{\cot x}', k**cot(x))),
  [O('4', 4), O('-4', -4), O(r'\frac{1}{4}', R(1, 4)), O(r'-\frac{1}{4}', -R(1, 4))],
  r"$f'(x)=k^{\cot x}\ln k\cdot(-\csc^2x)$ ، و $f'\left(\frac{\pi}{4}\right)=k\ln k\cdot(-2)$" "\n" r"$-2k\ln k=8\ln\dfrac14=-8\ln4 \Rightarrow k\ln k=4\ln4 \Rightarrow k=4$",
  truth=lambda vals: only(vals, lambda v_: sympify(v_).is_positive and simplify(Dx(v_**cot(x)).subs(x, pi/4)-8*log(R(1, 4))) == 0)),
# [9a3] 2024 #9: y^n = ln(xy) at (e, 1); options = y'/y kept or dropped x sign of that term when collected; not m1q20
Q('u3e12q9', U3[4], 'medium',
  F(r"إذا كانت: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(e,\,1)$ هي:", (r'y^{4}', y**4), (r'\ln(xy)', log(x*y))),
  [O(r'\frac{1}{3e}', 1/(3*E)), O(r'\frac{1}{5e}', 1/(5*E)), O(r'\frac{1+e}{4e}', (1+E)/(4*E)), O(r'\frac{1-e}{4e}', (1-E)/(4*E))],
  r"$\ln(xy)=\ln x+\ln y$ ، فباشتقاق الطرفين: $4y^3\dfrac{dy}{dx}=\dfrac1x+\dfrac1y\dfrac{dy}{dx}$" "\n" r"عند $(e,\,1)$: $4y'=\dfrac1e+y' \Rightarrow y'=\dfrac{1}{3e}$",
  truth=imp(y**4-log(x*y), (E, 1))),
# [9c] 2026 #17: tangent at a lattice point of another relation (1/x + 1/y = c instead of sqrt x + sqrt y = c), y-intercept; options = values from slips (the x-intercept, the slope's sign, -m x1 without y1)
Q('u3e12q10', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=\frac{1}{2}$ عند النقطة $(3,\,6)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'\frac{1}{x}+\frac{1}{y}', 1/x+1/y)),
  [O('18', 18), O(r'\frac{9}{2}', R(9, 2)), O('-6', -6), O('12', 12)],
  r"$-\dfrac{1}{x^2}-\dfrac{1}{y^2}\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{y^2}{x^2}=-4$" "\n" r"$l$: $y-6=-4(x-3)$ ، وعند $x=0$: $y=6+12=18$",
  truth=lambda: 6-3*imp(1/x+1/y-R(1, 2), (3, 6))),
# [10a] 2023 #11: two perpendicular lines, a train moving toward the intersection, a fixed station on the other line; options = sign (approaching) x magnitude (the fixed distance used instead of x)
Q('u3e12q11', U3[5], 'medium',
  r"$l$ سكّة قطار مستقيمة، و $m$ طريق مستقيم، وهما متعامدان في النقطة $C$. تقع محطة أرصاد جوية على الطريق $m$ وتبعد $9\ \text{km}$ عن نقطة التقاطع $C$. إذا تحرّك قطار على السكّة $l$ بسرعة $90\ \text{km/h}$ في اتجاه نقطة التقاطع $C$ ، فما معدّل تغيّر المسافة بين القطار ومحطة الأرصاد عندما يكون القطار على بُعد $12\ \text{km}$ من نقطة التقاطع؟",
  [O('-72', -72, units='km/h'), O('72', 72, units='km/h'), O('-54', -54, units='km/h'), O('54', 54, units='km/h')],
  r"$D^2=x^2+9^2$ ، وعند $x=12$: $D=15$" "\n" r"$D\dfrac{dD}{dt}=x\dfrac{dx}{dt} \Rightarrow \dfrac{dD}{dt}=\dfrac{12}{15}(-90)=-72\ \text{km/h}$",
  truth=lambda: (lambda x0, h0, rate: x0*rate/sqrt(x0**2+h0**2))(12, 9, -90)),
# [l5a] E (expected; WB u3-l5 #3), template 2024 #12 (update the dimension after a given time, then the rate): a balloon filled at a constant rate from empty, dr/dt after a given time;
# options = unit fractions ((r^3)' written r^2, r instead of r^2, the factor 4 lost)
Q('u3e12q12', U3[5], 'medium',
  r"مُلئ بالون كروي بالهيليوم بمعدّل $12\pi\ \text{cm}^3\text{/s}$ ، وكان فارغًا عند بدء ملئه. معدّل تغيّر نصف قطر البالون بعد $24\ \text{s}$ من بدء ملئه هو:",
  [O(r'\frac{1}{12}', R(1, 12), units='cm/s'), O(r'\frac{1}{4}', R(1, 4), units='cm/s'), O(r'\frac{1}{2}', R(1, 2), units='cm/s'), O(r'\frac{1}{3}', R(1, 3), units='cm/s')],
  r"$V=12\pi(24)=288\pi \Rightarrow \dfrac43\pi r^3=288\pi \Rightarrow r=6\ \text{cm}$" "\n" r"$\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt} \Rightarrow 12\pi=144\pi\dfrac{dr}{dt} \Rightarrow \dfrac{dr}{dt}=\dfrac{1}{12}\ \text{cm/s}$",
  truth=lambda: (lambda r0: 12*pi/diff(R(4, 3)*pi*s**3, s).subs(s, r0))([r_ for r_ in solve(R(4, 3)*pi*s**3-12*pi*24, s) if r_.is_real][0])),
]

EXAMS_9_12 = [('الاختبار التاسع', E9), ('الاختبار العاشر', E10), ('الاختبار الحادي عشر', E11), ('الاختبار الثاني عشر', E12)]
