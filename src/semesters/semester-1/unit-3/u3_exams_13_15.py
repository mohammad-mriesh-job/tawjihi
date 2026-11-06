"""Unit-3 exams 13-15 (imported by u3.py). Every item names its model in the comment above it: 2026 = the 2008-generation
paper; 2026r = 2026 repeaters; 2025/2024/2023 = summer paper 1; 2025s/2024s = supplementary; E = expected (a 2008-book skill the
ministry has not asked yet; WB = exercise-book exercise), written with a ministry template, no harder than the ministry items of its lesson."""
from s1_helpers import *
from s1_helpers import _sketch

# ------------------------------------------------------------------ exam 13: figures and graphs
N13 = Symbol('N')                                                    # u3e13q1: the constant of the growth model
F13Q8, G13Q8 = [(1, 0), (4, 6), (6, 2)], [(0, 6), (4, 2), (6, 4)]    # u3e13q8: both graphs on a straight piece at x = 3


def fig_tower13():
    """guard at the top of a watchtower, a runner on the road moving towards the point below him (2025 #12 style):
    the height dashed with a right angle at its foot, the line of sight, theta at the guard (u3e13q11)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Circle, Rectangle
        _sketch(fig, ax)
        gy, rx = 4.0, -3.1                                           # height of the guard, position of the runner
        ax.plot([-4.9, 1.5], [0, 0], color='#333333', lw=1.6)
        for sx in (-1, 1):
            ax.plot([sx*0.62, sx*0.34], [0, gy - 0.15], color='#8a5a2b', lw=1.8)
        for y0, y1 in ((0.0, 1.1), (1.1, 2.2)):
            w0, w1 = 0.62 - 0.28*y0/(gy - 0.15), 0.62 - 0.28*y1/(gy - 0.15)
            ax.plot([-w0, w1], [y0, y1], color='#b08a5a', lw=0.8); ax.plot([w0, -w1], [y0, y1], color='#b08a5a', lw=0.8)
            ax.plot([-w1, w1], [y1, y1], color='#b08a5a', lw=0.8)
        ax.add_patch(Rectangle((-0.5, gy - 0.15), 1.0, 0.5, fc='#e7d3b4', ec='#8a5a2b', lw=1.2, zorder=3))
        ax.plot([-0.68, 0, 0.68], [gy + 0.35, gy + 0.78, gy + 0.35], color='#8a5a2b', lw=1.8, zorder=3)
        ax.plot([0, 0], [0, gy], color='#555555', lw=1.1, ls='--', zorder=4)
        ax.plot([-0.24, -0.24, 0], [0, 0.24, 0.24], color='#333333', lw=0.9, zorder=4)
        ax.text(0.78, 1.85, r'$15\ \mathrm{m}$', fontsize=10)
        ax.plot([0, rx], [gy, 0], color='#333333', lw=1.3, zorder=4)
        ax.plot(0, gy, 'o', color='#333333', ms=4, zorder=6)
        ang = math.degrees(math.atan2(-gy, rx))
        ax.add_patch(Arc((0, gy), 2.0, 2.0, theta1=ang % 360, theta2=270, color='#d04a1a', lw=1.2, zorder=5))
        ax.text(-0.3, gy - 1.5, r'$\theta$', fontsize=12, color='#d04a1a')
        ax.add_patch(Circle((rx - 0.02, 0.98), 0.13, color='#1f5fbf', zorder=6))             # the runner
        ax.plot([rx - 0.02, rx - 0.12], [0.85, 0.42], color='#1f5fbf', lw=2.0, zorder=6)
        ax.plot([rx - 0.12, rx + 0.14, rx + 0.02], [0.42, 0.22, 0.0], color='#1f5fbf', lw=1.8, zorder=6)
        ax.plot([rx - 0.12, rx - 0.3, rx - 0.55], [0.42, 0.14, 0.2], color='#1f5fbf', lw=1.8, zorder=6)
        ax.plot([rx - 0.32, rx - 0.05, rx + 0.2], [0.55, 0.72, 0.56], color='#1f5fbf', lw=1.6, zorder=6)
        ax.plot(rx, 0, 'o', color='#333333', ms=4, zorder=7)
        ax.annotate('', (rx + 1.5, -0.32), (rx + 0.2, -0.32), arrowprops=dict(arrowstyle='->', color='#333333', lw=1.2))
        ax.set_xlim(-5.0, 1.8); ax.set_ylim(-0.6, 5.0)
    return draw


# ================================================================== Exam 13
E13 = [
# [6h] 2025s #8: A(t) = N e^(kt), the rate at t = 1/k given as (c e) -> N; new context: users of a phone app
# options = list like the model's (the factor 0.2 forgotten, multiplied by 0.2 instead of dividing, decimal slip: divided by 0.02)
Q('u3e13q1', U3[1], 'medium',
  F(r"إذا كان الاقتران: $A(t)=«0»$ يُمثّل عدد مستخدمي تطبيق هاتفي بعد $t$ أسبوعًا من إطلاقه، وكان معدّل نموّ عدد المستخدمين بعد $5$ أسابيع هو $(600\,e)$ مستخدم لكلّ أسبوع، فإنّ قيمة الثابت $N$ هي:", (r'Ne^{0.2\,t}', N13*exp(t/5))),
  [O('3000', 3000), O('600', 600), O('120', 120), O('30000', 30000)],
  r"$A'(t)=0.2Ne^{0.2t}$ ، و $A'(5)=0.2Ne$" "\n" r"$0.2Ne=600e \Rightarrow N=\dfrac{600}{0.2}=3000$",
  truth=lambda: solve(diff(N13*exp(t/5), t).subs(t, 5)-600*E, N13)[0]),
# [6j1] 2023 #3: instants of rest of a cubic s(t), v = 0 has integer roots; options = pairs of times
# (the zero t = 2 of a(t) mixed in, as the model; the zeros of s(t) itself: s = t(t - 3)^2)
Q('u3e13q2', U3[1], 'easy',
  F(r"يُمثّل الاقتران: $s(t)=«0»$ ، $t\ge0$ موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. ما قيم $t$ بالثواني التي يكون عندها الجسم في حالة سكون لحظي؟", (r't^{3}-6t^{2}+9t', t**3-6*t**2+9*t)),
  [O(r'1,\ 3', S_(1, 3), 'set'), O(r'1,\ 2', S_(1, 2), 'set'), O(r'2,\ 3', S_(2, 3), 'set'), O(r'0,\ 3', S_(0, 3), 'set')],
  r"$v(t)=3t^2-12t+9=3(t-1)(t-3)$" "\n" r"$v(t)=0 \Rightarrow t=1,\ t=3$",
  truth=lambda: FiniteSet(*solve(diff(t**3-6*t**2+9*t, t), t))),
# [aE2] E (expected; WB u3-l1 #8), template 2026 #17 (tangent line at a point): equation of the tangent to ln x^2 at x = e^3;
# options = slope slip (the power 2 lost: 1/x) x point slip (y1 = ln e^3 = 3, the square forgotten)
Q('u3e13q3', U3[1], 'medium',
  F(r"معادلة المماس لمنحنى الاقتران: $f(x)=«0»$ ، $x>0$ عندما $x=e^{3}$ هي:", (r'\ln x^{2}', log(x**2))),
  [O(r'y=\frac{2}{e^{3}}x+4', 2*x/E**3+4, 'eq'), O(r'y=\frac{1}{e^{3}}x+5', x/E**3+5, 'eq'), O(r'y=\frac{2}{e^{3}}x+1', 2*x/E**3+1, 'eq'), O(r'y=\frac{1}{e^{3}}x+2', x/E**3+2, 'eq')],
  r"$f'(x)=\dfrac2x$ ، فالميل $\dfrac{2}{e^3}$ ، و $f(e^3)=2\ln e^3=6$" "\n" r"$y-6=\dfrac{2}{e^3}(x-e^3) \Rightarrow y=\dfrac{2}{e^3}x+4$",
  truth=lambda: Dx(log(x**2)).subs(x, exp(3))*(x-exp(3))+log(x**2).subs(x, exp(3))),
# [7b2] 2024s #7: f'''(x) of ax - k/x; options = the constant a kept x sign
Q('u3e13q4', U3[2], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x\ne0$ ، فإنّ $f'''(x)$ هي:", (r'4x-\frac{3}{x}', 4*x-3/x)),
  [O(r'\frac{18}{x^{4}}', 18/x**4), O(r'-\frac{18}{x^{4}}', -18/x**4), O(r'4+\frac{18}{x^{4}}', 4+18/x**4), O(r'4-\frac{18}{x^{4}}', 4-18/x**4)],
  r"$f'(x)=4+3x^{-2}$ ، $f''(x)=-6x^{-3}$" "\n" r"$f'''(x)=18x^{-4}=\dfrac{18}{x^4}$",
  truth=diff(4*x-3/x, x, 3)),
# [7g] 2026 #10: root times a polynomial with a constant b, f'(a) given -> b (second use: square root, positive a); options = small integers
# (the 1/2 of the root dropped, the term sqrt x dropped, that term subtracted)
Q('u3e13q5', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(4)=5$ ، فإنّ قيمة الثابت $b$ هي:", (r'\sqrt{x}\,(x+b)', sqrt(x)*(x+b))),
  [O('8', 8), O('2', 2), O('16', 16), O('24', 24)],
  r"$f'(x)=\dfrac{x+b}{2\sqrt x}+\sqrt x$ ، و $f'(4)=\dfrac{4+b}{4}+2$" "\n" r"$\dfrac{4+b}{4}+2=5 \Rightarrow 4+b=12 \Rightarrow b=8$",
  truth=lambda: solve(Dx(sqrt(x)*(x+b)).subs(x, 4)-5, b)[0]),
# [8f1] 2026 #13: derivative of log_a(c + ln x), second use asked at x = e^2 instead of e (first use: log_5(1 + ln x) at e);
# options = e^2 vs 1/e^2 x ln(a^(c+2)) vs ln(a^(c+1)) (ln e^2 read as 1), the model's grid
Q('u3e13q6', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(e^{2})$ هي:", (r'\log_{2}(4+\ln x)', log(4+log(x), 2))),
  [O(r'\frac{1}{e^{2}\ln 64}', 1/(E**2*log(64))), O(r'\frac{1}{e^{2}\ln 32}', 1/(E**2*log(32))), O(r'\frac{e^{2}}{\ln 64}', E**2/log(64)), O(r'\frac{e^{2}}{\ln 32}', E**2/log(32))],
  r"$f'(x)=\dfrac{1}{(4+\ln x)\ln2}\cdot\dfrac1x$" "\n" r"$f'(e^2)=\dfrac{1}{(4+2)\ln2\cdot e^2}=\dfrac{1}{e^2\cdot6\ln2}=\dfrac{1}{e^2\ln64}$",
  truth=Dx(log(4+log(x), 2)).subs(x, E**2)),
# [8h2] 2026r #6: h = (c - k f)^n from f(a), f'(a); options = inner factor -2 kept/lost x sign
Q('u3e13q7', U3[3], 'easy',
  r"إذا كان: $h(x)=\big(3-2f(x)\big)^{4}$ ، وكان: $f(2)=2$ ، $f'(2)=3$ ، فإنّ $h'(2)$ هي:",
  [O('24', 24), O('-24', -24), O('12', 12), O('-12', -12)],
  r"$h'(x)=4\big(3-2f(x)\big)^3\cdot\big(-2f'(x)\big)$" "\n" r"$h'(2)=4(3-4)^3(-2)(3)=4(-1)(-6)=24$",
  truth=diff((3-2*s)**4, s).subs(s, 2)*3),
# [8k1] 2026 #14: two piecewise-linear graphs (figure), form h = g^2 + k f; options = sign of g' x sign of f' (+-6 +-4)
Q('u3e13q8', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=g^{2}(x)+2f(x)$ ، فإنّ $h'(3)$ هي:",
  [O('-2', -2), O('2', 2), O('-10', -10), O('10', 10)],
  r"من الشكل: $g(3)=3$ ، $g'(3)=-1$ ، $f'(3)=2$" "\n" r"$h'(3)=2g(3)g'(3)+2f'(3)=2(3)(-1)+2(2)=-2$",
  truth=lambda: (lambda fv, fs, gv, gs: 2*gv(3)*gs(3)+2*fs(3))(*pw(F13Q8), *pw(G13Q8)),
  figure=figure('u3e13q8', draw_two(F13Q8, G13Q8, 6, 6, (1.0, 2.2), (0.45, 5.9)))),
# [9c] 2026 #17: tangent at a lattice point, y-intercept, another relation (cube roots of squares, not sqrt x + sqrt y);
# options = values from slips as the model (the x-intercept, -m x1 without y1, the slope's sign)
Q('u3e13q9', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=5$ عند النقطة $(1,\,8)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'\sqrt[3]{x^{2}}+\sqrt[3]{y^{2}}', x**R(2, 3)+y**R(2, 3))),
  [O('10', 10), O('5', 5), O('2', 2), O('6', 6)],
  r"$\dfrac23x^{-\frac13}+\dfrac23y^{-\frac13}\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{\sqrt[3]{y}}{\sqrt[3]{x}}=-2$" "\n" r"$l$: $y-8=-2(x-1)$ ، وعند $x=0$: $y=8+2=10$",
  truth=lambda: 8-1*imp(x**R(2, 3)+y**R(2, 3)-5, (1, 8))),
# [l4c] E (expected; WB u3-l4 #4), template 2026 #16: x sin y - y cos x = 0 at a simple point where two terms vanish; options = sign (cos pi = -1) x reciprocal
Q('u3e13q10', U3[4], 'medium',
  F(r"إذا كان: $«0»=0$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $\left(\frac{\pi}{2},\,\pi\right)$ هي:", (r'x\sin y-y\cos x', x*sin(y)-y*cos(x))),
  [O('2', 2), O('-2', -2), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{2}', -R(1, 2))],
  r"$\sin y+x\cos y\,\dfrac{dy}{dx}-\dfrac{dy}{dx}\cos x+y\sin x=0$" "\n" r"عند $\left(\frac{\pi}{2},\,\pi\right)$: $0-\dfrac{\pi}{2}\cdot\dfrac{dy}{dx}-0+\pi=0 \Rightarrow \dfrac{dy}{dx}=2$",
  truth=imp(x*sin(y)-y*cos(x), (pi/2, pi))),
# [10d] 2025 #12: observer at a height above a straight road, object at a constant speed, dtheta/dt when right below (figure);
# new context: a guard on a watchtower and a runner; options = sign x km/m conversion
Q('u3e13q11', U3[5], 'medium',
  r"إذا كان ارتفاع برج مراقبة عن سطح الأرض $15\ \text{m}$ ، ورصد حارس من أعلاه عدّاءً يركض على طريق مستقيم بسرعة ثابتة تبلغ $12\ \text{km/h}$ نحو النقطة الواقعة أسفله كما في الشكل الآتي، فإنّ معدّل تغيّر الزاوية $\theta$ عندما يكون العدّاء أسفل الحارس تمامًا هو:",
  [O('-800', -800, units='rad/h'), O('800', 800, units='rad/h'), D('-0.8', units='rad/h'), D('0.8', units='rad/h')],
  r"$\tan\theta=\dfrac{x}{15}$ ، حيث $x$ بُعد العدّاء الأفقي بالمتر، و $\dfrac{dx}{dt}=-12\ \text{km/h}=-12000\ \text{m/h}$" "\n" r"$\sec^2\theta\,\dfrac{d\theta}{dt}=\dfrac{1}{15}\cdot\dfrac{dx}{dt}$ ، وعند $\theta=0$: $\dfrac{d\theta}{dt}=\dfrac{-12000}{15}=-800\ \text{rad/h}$",
  truth=diff(atan(s/15), s).subs(s, 0)*(-12000),
  figure=figure('u3e13q11', fig_tower13(), 3.6, 3.0)),
# [10e] 2025s #12: particle on y = k/(c + sqrt x), the model's form (first use: 20/(1 + x^2)), dx/dt given -> dy/dt; options = sign x the factor 2 of (sqrt x)' lost
Q('u3e13q12', U3[5], 'medium',
  F(r"يتحرّك جُسيم على منحنى الاقتران: $f(x)=«0»\ ,\ x\ge0$. إذا كان معدّل تغيّر الإحداثي $x$ هو $2\ \text{cm/s}$ ، فإنّ معدّل تغيّر الإحداثي $y$ عندما $x=9\ \text{cm}$ هو:", (r'\frac{36}{3+\sqrt{x}}', 36/(3+sqrt(x)))),
  [O(r'-\frac{1}{3}', -R(1, 3), units='cm/s'), O(r'\frac{1}{3}', R(1, 3), units='cm/s'), O(r'-\frac{2}{3}', -R(2, 3), units='cm/s'), O(r'\frac{2}{3}', R(2, 3), units='cm/s')],
  r"$\dfrac{dy}{dx}=-\dfrac{36}{(3+\sqrt x)^2}\cdot\dfrac{1}{2\sqrt x}$ ، وعند $x=9$: $-\dfrac{36}{36}\cdot\dfrac16=-\dfrac16$" "\n" r"$\dfrac{dy}{dt}=\dfrac{dy}{dx}\cdot\dfrac{dx}{dt}=-\dfrac16(2)=-\dfrac13\ \text{cm/s}$",
  truth=Dx(36/(3+sqrt(x))).subs(x, 9)*2),
]

# ------------------------------------------------------------------ exam 14: figures and helpers
F14Q6 = sqrt(6 + log(x))                                             # u3e14q6: f(x)


class OptF14(O):
    """option written with f(x) (u3e14q6): f(x) stands for the function of the stem."""
    def parsed(self):
        return parse_tex(self.tex.replace('f(x)', r'\Phi '), {'Phi': F14Q6})


def s14(ts):
    """s(t) of u3e14q2 on [0, 8]: from (0, 5) down to (3, 1), up to (6, 6), down to (8, 3); horizontal tangents only at the two turning points."""
    ts = np.asarray(ts, dtype=float)
    return np.piecewise(ts, [ts <= 3, (ts > 3) & (ts <= 6), ts > 6],
                        [lambda v_: 1 + 4*((3 - v_)/3)**2,
                         lambda v_: 3.5 - 2.5*np.cos(np.pi*(v_ - 3)/3),
                         lambda v_: 6 - 3*((v_ - 6)/2)**2])


def rising14():
    """the intervals of [0, 8] where the plotted curve rises, read numerically from the curve itself (u3e14q2)."""
    ts = np.linspace(0, 8, 1601)
    up = np.diff(s14(ts)) > 0
    edges = [0] + [i + 1 for i in range(len(up) - 1) if up[i] != up[i + 1]] + [len(up)]
    return FiniteSet(*[Tuple(int(round(ts[p_])), int(round(ts[q_]))) for p_, q_ in zip(edges, edges[1:]) if up[p_]])


def fig_st14():
    """graph of s(t) on a grid (2024s #15-16 style): falls, rises, falls (u3e14q2)."""
    def draw(fig, ax):
        axes_style(ax, (-0.5, 8.7), (-0.5, 6.7), xlabel='t', ylabel='s(t)', grid=True)
        ax.set_xticks(range(0, 9)); ax.set_yticks(range(1, 7)); ax.tick_params(labelsize=8)
        ts = np.linspace(0, 8, 400)
        ax.plot(ts, s14(ts), color='#1f5fbf', lw=2)
    return draw


def no_flat14(f_):
    """True when f'(x) = 0 has no real solution; f' is periodic, so a dense scan of [0, 2 pi] decides (u3e14q3)."""
    g_ = lambdify(x, Dx(f_), 'numpy')
    return bool(np.abs(g_(np.linspace(0, 2*np.pi, 20001))).min() > 1e-3)


def b14q4():
    """for x < 0 the real cube root is -(-x)^(1/3); solves f'(-1) = 3 for b (u3e14q4)."""
    f_ = -(-x)**R(1, 3)*(b-x)
    return solve(Dx(f_).subs(x, -1)-3, b)[0]


def fig_gauss14():
    """rectangle under y = e^(-x^2/2) with its top corners on the curve, as in WB u3-l5 #9-10 (u3e14q12)."""
    def draw(fig, ax):
        axes_style(ax, (-3.3, 3.3), (-0.14, 1.28), ticks=False)
        xs = np.linspace(-3.2, 3.2, 300)
        ax.plot(xs, np.exp(-xs**2/2), color='#1f5fbf', lw=2, zorder=3)
        x0 = 1.15; y0 = math.exp(-x0**2/2)
        ax.fill([-x0, x0, x0, -x0], [0, 0, y0, y0], color='#9cc3ef', alpha=0.7, zorder=1)
        ax.plot([-x0, -x0, x0, x0], [0, y0, y0, 0], color='#333333', lw=1.4, zorder=2)
        ax.plot([-x0, x0], [y0, y0], 'o', color='#333333', ms=4, zorder=4)
        ax.text(x0 + 0.12, y0 + 0.05, r'$(x,\ e^{-x^{2}/2})$', fontsize=11, ha='left')
        ax.text(-x0 - 0.12, y0 + 0.05, r'$(-x,\ e^{-x^{2}/2})$', fontsize=11, ha='right')
        ax.text(x0 - 0.08, -0.11, r'$x$', fontsize=11); ax.text(-x0 - 0.25, -0.11, r'$-x$', fontsize=11)
        ax.text(0.08, 1.03, r'$1$', fontsize=10)
    return draw


# ================================================================== Exam 14
E14 = [
# [6a5] 2024s #6: k cot(nx) at a special angle (here 2 cot 3x at pi/6, n x = pi/2); options = sign of (cot)' x angle used (pi/6 instead of 3 x pi/6: csc^2 = 4)
Q('u3e14q1', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{\pi}{6}\right)$ هي:", (r'2\cot 3x', 2*cot(3*x))),
  [O('-6', -6), O('6', 6), O('-24', -24), O('24', 24)],
  r"$f'(x)=-6\csc^23x$" "\n" r"عند $x=\frac{\pi}{6}$: $3x=\frac{\pi}{2}$ ، و $\csc\frac{\pi}{2}=1$ ، إذن $f'\left(\frac{\pi}{6}\right)=-6$",
  truth=Dx(2*cot(3*x)).subs(x, pi/6)),
# [6n2] 2024s #16: graph of s(t) (figure), intervals of motion in the positive direction; options = list of interval sets
# (the falling parts = the negative direction, the values of s read from the vertical axis, the start taken up to the highest point)
Q('u3e14q2', U3[1], 'medium',
  r"يُمثّل الاقتران $s(t)$ المبيَّن منحناه في الشكل الآتي موقع جسم يتحرّك في مسار مستقيم في الفترة $[0,\,8]$ ، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. الفترة (الفترات) الزمنية التي يتحرّك فيها الجسم في الاتجاه الموجب هي:",
  [O(r'(3,\ 6)', S_(Tuple(3, 6)), 'tset'), O(r'(0,\ 3),\ (6,\ 8)', S_(Tuple(0, 3), Tuple(6, 8)), 'tset'), O(r'(1,\ 6)', S_(Tuple(1, 6)), 'tset'), O(r'(0,\ 6)', S_(Tuple(0, 6)), 'tset')],
  r"الاتجاه الموجب يعني $v(t)=s'(t)>0$ ، أي أنّ منحنى $s(t)$ صاعد" "\n" r"المنحنى نازل في $(0,\,3)$ ، صاعد في $(3,\,6)$ ، نازل في $(6,\,8)$ ؛ إذن الفترة هي $(3,\,6)$",
  truth=rising14,
  figure=figure('u3e14q2', fig_st14(), 3.8, 3.0)),
# [aE1] E (expected; WB u3-l1 #5), template «أيُّ الآتية»: which curve has no horizontal tangent: a x + b cos x + c, only |a| > |b| has none;
# options = the coefficients swapped, equal coefficients (f' touches 0), a smaller a with a special angle
IndexQ('u3e14q3', U3[1], 'medium',
  r"أيُّ الاقترانات الآتية ليس لمنحناه مماس أفقي؟",
  [O(r'f(x)=5x+3\cos x+1', 5*x+3*cos(x)+1, 'eq'), O(r'f(x)=3x+5\cos x+1', 3*x+5*cos(x)+1, 'eq'), O(r'f(x)=3x+3\cos x+1', 3*x+3*cos(x)+1, 'eq'), O(r'f(x)=x+2\cos x+1', x+2*cos(x)+1, 'eq')],
  r"المماس أفقي حيث $f'(x)=0$" "\n" r"$f(x)=5x+3\cos x+1 \Rightarrow f'(x)=5-3\sin x$ ، و $f'(x)=0$ تعني $\sin x=\dfrac53>1$ ، وهذا مستحيل",
  truth=lambda vals: only(vals, no_flat14)),
# [7g] 2026 #10: root times a polynomial with a constant b, f'(a) given -> b (first use: cube root, negative a, as the model);
# options = small integers (the 1/3 of the root dropped, sign of the second term, b - x at x = -1 written b - 1)
Q('u3e14q4', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(-1)=3$ ، فإنّ قيمة الثابت $b$ هي:", (r'\sqrt[3]{x}\,(b-x)', x**R(1, 3)*(b-x))),
  [O('5', 5), O('1', 1), O('11', 11), O('7', 7)],
  r"$f'(x)=\dfrac13x^{-\frac23}(b-x)-\sqrt[3]{x}$ ، و $f'(-1)=\dfrac{b+1}{3}+1$" "\n" r"$\dfrac{b+1}{3}+1=3 \Rightarrow b+1=6 \Rightarrow b=5$",
  truth=b14q4),
# [7e1] 2026 #12: context k/(t + c)^2 with units in the stem and the options; new context: the speed of a rolling ball; options = sign x magnitude (the factor 2 of the square lost)
Q('u3e14q5', U3[2], 'medium',
  F(r"إذا أمكن التعبير عن سرعة كرة تتدحرج على أرض ملعب بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ السرعة بالمتر لكل ثانية، فإنّ معدّل تغيّر سرعة الكرة عندما $t=1$ هو:", (r'\frac{48}{(t+3)^{2}}', 48/(t+3)**2)),
  [O(r'-\frac{3}{2}', -R(3, 2), units='m/s^2'), O(r'\frac{3}{2}', R(3, 2), units='m/s^2'), O(r'-\frac{3}{4}', -R(3, 4), units='m/s^2'), O(r'\frac{3}{4}', R(3, 4), units='m/s^2')],
  r"$v(t)=48(t+3)^{-2} \Rightarrow v'(t)=-96(t+3)^{-3}=-\dfrac{96}{(t+3)^3}$" "\n" r"$v'(1)=-\dfrac{96}{64}=-\dfrac32\ \text{m/s}^2$",
  truth=diff(48/(t+3)**2, t).subs(t, 1)),
# [8b] 2023 #6: f'(x) of sqrt(c + ln x) written through f(x) (m3q12 has sqrt(2 ln x)); options = the model's arrangements
# (the derivative of ln x inverted, the derivative of the root inverted, ln inverted and the 2 of the root dropped)
Q('u3e14q6', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>1$ ، فإنّ $f'(x)$ هي:", (r'\sqrt{6+\ln x}', F14Q6)),
  [OptF14(r'\frac{1}{2x\,f(x)}', 1/(2*x*F14Q6)), OptF14(r'\frac{x}{2f(x)}', x/(2*F14Q6)), OptF14(r'\frac{2f(x)}{x}', 2*F14Q6/x), OptF14(r'\frac{x}{f(x)}', x/F14Q6)],
  r"$f'(x)=\dfrac{1}{2\sqrt{6+\ln x}}\cdot\dfrac1x=\dfrac{1}{2x\sqrt{6+\ln x}}=\dfrac{1}{2x\,f(x)}$",
  truth=Dx(F14Q6)),
# [8f2] 2024s #11: f'(c) of log_a(quadratic); options = ln a missing/inverted x divided by u(c) or not, as the model
Q('u3e14q7', U3[3], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(1)$ هي:", (r'\log_{3}(x^{2}+4x)', log(x**2+4*x, 3))),
  [O(r'\frac{6}{5\ln 3}', 6/(5*log(3))), O(r'\frac{6}{\ln 3}', 6/log(3)), O(r'\frac{6}{5}', R(6, 5)), O(r'\frac{6\ln 3}{5}', 6*log(3)/5)],
  r"$f'(x)=\dfrac{2x+4}{(x^2+4x)\ln3}$" "\n" r"$f'(1)=\dfrac{6}{5\ln3}$",
  truth=Dx(log(x**2+4*x, 3)).subs(x, 1)),
# [l3a] E (expected; WB u3-l3 #24), template 2026 #15: x = sin^2 t, y = k cos t, dy/dx in terms of t; options = sign x dy/dx vs dx/dy
Q('u3e14q8', U3[3], 'medium',
  F(r"إذا كان: $x=«0»$ ، $y=«1»$ ، $0<t<\frac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'\sin^{2}t', sin(t)**2), (r'4\cos t', 4*cos(t))),
  [O(r'-2\sec t', -2/cos(t)), O(r'2\sec t', 2/cos(t)), O(r'-\frac{1}{2}\cos t', -cos(t)/2), O(r'\frac{1}{2}\cos t', cos(t)/2)],
  r"$\dfrac{dx}{dt}=2\sin t\cos t$ ، $\dfrac{dy}{dt}=-4\sin t$" "\n" r"$\dfrac{dy}{dx}=\dfrac{-4\sin t}{2\sin t\cos t}=-\dfrac{2}{\cos t}=-2\sec t$",
  truth=lambda: diff(4*cos(t), t)/diff(sin(t)**2, t)),
# [9a1] 2026 #16: a^x ln y = another relation (x - y^2, not x/y - 1 or xy - 1), dy/dx at the point where y = 1 (find x first); options = unit fractions
# (the factor 2 of (y^2)' lost, the term in dy/dx on the right dropped, its sign)
Q('u3e14q9', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عندما $y=1$ هو:", (r'7^{x}\ln y', 7**x*log(y)), (r'x-y^{2}', x-y**2)),
  [O(r'\frac{1}{9}', R(1, 9)), O(r'\frac{1}{8}', R(1, 8)), O(r'\frac{1}{7}', R(1, 7)), O(r'\frac{1}{5}', R(1, 5))],
  r"عندما $y=1$: $0=x-1 \Rightarrow x=1$" "\n" r"$7^x\ln7\ln y+\dfrac{7^x}{y}\dfrac{dy}{dx}=1-2y\dfrac{dy}{dx}$ ، وعند $(1,\,1)$: $7\dfrac{dy}{dx}=1-2\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=\dfrac19$",
  truth=lambda: imp(7**x*log(y)-x+y**2, (solve((x-y**2).subs(y, 1), x)[0], 1))),
# [9b1] 2023 #10: d/dx(ln y) for a variable base and exponent, second use: exponent k x (answer 3 + ln x^3; first use: x^(x^4)); options = sign x ln x^3 vs (ln x)^3
Q('u3e14q10', U3[4], 'easy',
  F(r"إذا كان: $y=«0»\ ,\ x>0$ ، فإنّ $\dfrac{d}{dx}(\ln y)$ هي:", (r'x^{3x}', x**(3*x))),
  [O(r'3+\ln x^{3}', 3+log(x**3)), O(r'3-\ln x^{3}', 3-log(x**3)), O(r'3+(\ln x)^{3}', 3+log(x)**3), O(r'3-(\ln x)^{3}', 3-log(x)**3)],
  r"$\ln y=3x\ln x$" "\n" r"$\dfrac{d}{dx}(\ln y)=3\ln x+3x\cdot\dfrac1x=3+3\ln x=3+\ln x^3$",
  truth=Dx(3*x*log(x))),
# [10c] 2024s #12: circle, dA/dt given -> dC/dt at a radius; new context: an ink stain on a cloth; options = dr/dt vs dC/dt (factor 2) x pi slip
Q('u3e14q11', U3[5], 'easy',
  r"سقطت قطرة حبر على قطعة قماش، فتكوّنت بقعة دائرية، فإذا ازدادت مساحة البقعة بمعدّل $20\ \text{cm}^2/\text{min}$ ، فإنّ معدّل تغيّر محيطها عندما يكون طول نصف قطرها $2\ \text{cm}$ هو:",
  [O('10', 10, units='cm/min'), O(r'\frac{5}{\pi}', 5/pi, units='cm/min'), O('5', 5, units='cm/min'), O(r'\frac{10}{\pi}', 10/pi, units='cm/min')],
  r"$A=\pi r^2 \Rightarrow 20=2\pi(2)\dfrac{dr}{dt} \Rightarrow \dfrac{dr}{dt}=\dfrac{5}{\pi}$" "\n" r"$C=2\pi r \Rightarrow \dfrac{dC}{dt}=2\pi\cdot\dfrac{5}{\pi}=10\ \text{cm/min}$",
  truth=lambda: 2*pi*solve(2*pi*2*s-20, s)[0]),
# [l5d] E (expected; WB u3-l5 #9-10), template 2023 #12 (rate of a geometric quantity, figure): rectangle under y = e^(-x^2/2), its area in x, the rate at given x and dx/dt;
# options = width 2x vs x x dx/dt kept/forgotten
Q('u3e14q12', U3[5], 'hard',
  F(r"يُبيّن الشكل الآتي مستطيلًا قاعدته على المحور $x$ ، ورأساه العلويان $\left(x,\ e^{-x^{2}/2}\right)$ و $\left(-x,\ e^{-x^{2}/2}\right)$ على منحنى الاقتران: $f(x)=«0»$ . إذا كان $x$ يتغيّر مع الزمن بمعدّل $3\ \text{cm/min}$ ، فإنّ معدّل تغيّر مساحة المستطيل عندما $x=2\ \text{cm}$ هو:", (r'e^{-x^{2}/2}', exp(-x**2/2))),
  [O(r'-\frac{18}{e^{2}}', -18/E**2, units='cm^2/min'), O(r'-\frac{9}{e^{2}}', -9/E**2, units='cm^2/min'), O(r'-\frac{6}{e^{2}}', -6/E**2, units='cm^2/min'), O(r'-\frac{3}{e^{2}}', -3/E**2, units='cm^2/min')],
  r"$A=2x\,e^{-x^2/2} \Rightarrow \dfrac{dA}{dx}=(2-2x^2)e^{-x^2/2}$" "\n" r"$\dfrac{dA}{dt}=\dfrac{dA}{dx}\cdot\dfrac{dx}{dt}=(2-8)e^{-2}(3)=-\dfrac{18}{e^2}\ \text{cm}^2\text{/min}$",
  truth=diff(2*s*exp(-s**2/2), s).subs(s, 2)*3,
  figure=figure('u3e14q12', fig_gauss14(), 4.0, 2.6)),
]

# ------------------------------------------------------------------ exam 15: figures
F15Q8 = [(1, 0), (3, 4), (5, 0), (6, 2)]                             # u3e15q8: f'(2) = 2 and f'(4) = -2, so reading f' at x instead of x^2 flips the sign


def fig_mast15():
    """round hill of centre O and radius r with a mast of height h on its top; PT touches the hill at T (right angle there);
    theta = angle POT at the centre (2025 #7 style, u3e15q2)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc
        _sketch(fig, ax)
        r_, th_ = 1.0, math.radians(50)
        op, gy = r_/math.cos(th_), -0.42                             # O to P, ground level
        a0 = math.asin(gy/r_)
        ts = np.linspace(a0, math.pi - a0, 300)
        ax.fill(r_*np.cos(ts), r_*np.sin(ts), color='#d8e9c8', zorder=1)
        ax.plot(r_*np.cos(ts), r_*np.sin(ts), color='#4f7a3a', lw=1.5, zorder=2)
        ax.plot([-1.5, 1.5], [gy, gy], color='#333333', lw=1.4, zorder=2)
        tx, ty = r_*math.sin(th_), r_*math.cos(th_)
        ax.plot([0, 0], [0, r_], color='#555555', lw=1.1, ls='--', zorder=3)
        ax.plot([0, tx], [0, ty], color='#555555', lw=1.1, ls='--', zorder=3)
        ax.text(-0.13, 0.48, r'$r$', fontsize=11); ax.text(tx/2 + 0.04, ty/2 - 0.1, r'$r$', fontsize=11)
        ax.plot([0, 0], [r_, op], color='#1f5fbf', lw=2.6, zorder=4)
        ax.annotate('', (-0.12, r_), (-0.12, op), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(-0.3, (r_ + op)/2 - 0.04, r'$h$', fontsize=12, color='#1f5fbf')
        ax.plot([0, tx], [op, ty], color='#333333', lw=1.5, zorder=3)
        ux, uy = -tx, -ty                                            # T to O (unit)
        vx, vy = -tx, op - ty
        vn = math.hypot(vx, vy); vx, vy = vx/vn, vy/vn               # T to P (unit)
        q_ = 0.09
        ax.plot([tx + q_*ux, tx + q_*(ux + vx), tx + q_*vx], [ty + q_*uy, ty + q_*(uy + vy), ty + q_*vy], color='#333333', lw=0.9, zorder=4)
        ax.add_patch(Arc((0, 0), 0.62, 0.62, theta1=40, theta2=90, color='#d04a1a', lw=1.2, zorder=5))
        ax.text(0.09, 0.36, r'$\theta$', fontsize=12, color='#d04a1a')
        ax.plot(0, 0, 'o', color='#333333', ms=4, zorder=6); ax.text(-0.2, -0.2, r'$O$', fontsize=11)
        ax.plot(tx, ty, 'o', color='#333333', ms=3, zorder=6); ax.text(tx + 0.05, ty + 0.05, r'$T$', fontsize=11)
        ax.plot(0, op, 'o', color='#d04a1a', ms=4, zorder=6); ax.text(0.07, op + 0.03, r'$P$', fontsize=11)
        ax.set_xlim(-1.55, 1.55); ax.set_ylim(-0.6, op + 0.25)
    return draw


def fig_compass15():
    """a drawing compass: two legs of 20 cm hinged at the top, theta between them; the dashed segment between the tips closes the triangle (u3e15q11)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Circle, Rectangle
        _sketch(fig, ax)
        L_, half = 6.0, math.radians(26)
        hy, tip = L_*math.cos(half), L_*math.sin(half)
        ax.fill([0, -tip, tip], [hy, 0, 0], color='#dbe9f8', zorder=1)
        ax.plot([0, -tip], [hy, 0], color='#333333', lw=2.4, zorder=3); ax.plot([0, tip], [hy, 0], color='#333333', lw=2.4, zorder=3)
        ax.plot([-tip, tip], [0, 0], color='#555555', lw=1.1, ls='--', zorder=2)
        ax.add_patch(Rectangle((-0.16, hy), 0.32, 0.95, fc='#8a5a2b', ec='#8a5a2b', zorder=4))
        ax.add_patch(Circle((0, hy), 0.27, fc='#555555', ec='#333333', zorder=5))
        ax.add_patch(Arc((0, hy), 3.0, 3.0, theta1=244, theta2=296, color='#d04a1a', lw=1.2, zorder=5))
        ax.text(-0.16, hy - 2.25, r'$\theta$', fontsize=12, color='#d04a1a')
        ax.text(-tip/2 - 2.35, hy/2 - 0.1, r'$20\ \mathrm{cm}$', fontsize=10); ax.text(tip/2 + 0.35, hy/2 - 0.1, r'$20\ \mathrm{cm}$', fontsize=10)
        ax.set_xlim(-tip - 0.6, tip + 0.6); ax.set_ylim(-0.5, hy + 1.2)
    return draw


# ================================================================== Exam 15
E15 = [
# [6a8] 2026r #5: f'(a) of a trig function minus a bracket (constant + another trig function): tan x - (3 + cot x) at pi/3;
# options = list as the model (sign of -(cot x)', the tan part only, the cot part only)
Q('u3e15q1', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{\pi}{3}\right)$ هي:", (r'\tan x-(3+\cot x)', tan(x)-(3+cot(x)))),
  [O(r'\frac{16}{3}', R(16, 3)), O(r'\frac{8}{3}', R(8, 3)), O('4', 4), O(r'\frac{4}{3}', R(4, 3))],
  r"$f'(x)=\sec^2x+\csc^2x$" "\n" r"$f'\left(\frac{\pi}{3}\right)=4+\dfrac43=\dfrac{16}{3}$",
  truth=Dx(tan(x)-(3+cot(x))).subs(x, pi/3)),
# [6g] 2025 #7: applied right-triangle figure, form h = r sec(theta) - r: a mast on a round hill, theta at the centre, dh/dtheta at pi/4;
# options = sign x sqrt2 vs 1/sqrt2 (sec vs cos of pi/4)
Q('u3e15q2', U3[1], 'medium',
  r"يُبيّن الشكل الآتي سارية هوائي قابلة للرفع على قمة تلّة دائرية المقطع مركزها $O$ ، ويصل إرسال طرفها العلوي $P$ إلى النقطة $T$ التي يمسّ عندها الخطّ $PT$ سطح التلّة. إذا علمت أنّ $h$ يُمثّل ارتفاع السارية بالمتر، و $r$ يُمثّل نصف قطر التلّة ويساوي $200\ \text{m}$ ، و $\theta$ قياس الزاوية $POT$ بالراديان، فإنّ معدّل تغيّر $h$ بالنسبة إلى $\theta$ عندما $\theta=\frac{\pi}{4}$ هو:",
  [O(r'200\sqrt{2}', 200*sqrt(2)), O(r'-200\sqrt{2}', -200*sqrt(2)), O(r'\frac{200}{\sqrt{2}}', 200/sqrt(2)), O(r'-\frac{200}{\sqrt{2}}', -200/sqrt(2))],
  r"المثلث $OTP$ قائم في $T$: $\cos\theta=\dfrac{r}{r+h}$ ، إذن $h=r\sec\theta-r=200\sec\theta-200$" "\n" r"$\dfrac{dh}{d\theta}=200\sec\theta\tan\theta$ ، وعند $\theta=\frac{\pi}{4}$: $200(\sqrt2)(1)=200\sqrt2$",
  truth=diff(200/cos(th)-200, th).subs(th, pi/4),
  figure=figure('u3e15q2', fig_mast15(), 3.5, 2.8)),
# [6m] 2024 #3: velocity when the particle returns to its start (s = a t^2 - t^3 + c); options = list of the same kind
# (the acceleration at that instant, v(0), the sign lost)
Q('u3e15q3', U3[1], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»\ ,\ t\ge0$ موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، فإنّ سرعة الجسم المتجهة في اللحظة التي يعود فيها إلى موقعه الابتدائي هي:", (r'3t^{2}-t^{3}+7', 3*t**2-t**3+7)),
  [O('-9', -9, units='m/s'), O('-12', -12, units='m/s'), O('0', 0, units='m/s'), O('9', 9, units='m/s')],
  r"$s(0)=7$ ، و $s(t)=7 \Rightarrow t^2(3-t)=0 \Rightarrow t=3$" "\n" r"$v(t)=6t-3t^2$ ، و $v(3)=18-27=-9\ \text{m/s}$",
  truth=lambda: (lambda s_: diff(s_, t).subs(t, [r_ for r_ in solve(s_-s_.subs(t, 0), t) if r_ > 0][0]))(3*t**2-t**3+7)),
# [7b3] 2024 #5: f''(pi/4) of k csc x + e^2; options = product-rule term dropped x the constant e^2 differentiated as a power (e^2 -> 2e -> 2)
Q('u3e15q4', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''\left(\frac{\pi}{4}\right)$ هي:", (r'3\csc x+e^{2}', 3/sin(x)+E**2)),
  [O(r'9\sqrt{2}', 9*sqrt(2)), O(r'3\sqrt{2}', 3*sqrt(2)), O(r'9\sqrt{2}+2', 9*sqrt(2)+2), O(r'3\sqrt{2}+2', 3*sqrt(2)+2)],
  r"$f'(x)=-3\csc x\cot x$ ، و $f''(x)=3\csc x\cot^2x+3\csc^3x$" "\n" r"$f''\left(\frac{\pi}{4}\right)=3\sqrt2+3(2\sqrt2)=9\sqrt2$",
  truth=diff(3/sin(x)+E**2, x, 2).subs(x, pi/4)),
# [7e2] 2025s #4: context rational model t^2/(c + t^2), units in the options; new context: snow depth in a storm;
# options = list (plus instead of minus in the quotient rule, second term of the numerator dropped, denominator not squared)
Q('u3e15q5', U3[2], 'medium',
  F(r"إذا أمكن التعبير عن سماكة الثلج المتراكم في أثناء عاصفة ثلجية بالاقتران: $h(t)=«0»$ ، حيث $h$ السماكة بالأمتار، و $t$ الزمن بالأيام بعد بدء العاصفة، فإنّ معدّل تغيّر سماكة الثلج بالنسبة إلى الزمن عندما $t=2$ هو:", (r'\frac{t^{2}}{6+t^{2}}', t**2/(6+t**2))),
  [O(r'\frac{6}{25}', R(6, 25), units='m/day'), O(r'\frac{14}{25}', R(14, 25), units='m/day'), O(r'\frac{2}{5}', R(2, 5), units='m/day'), O(r'\frac{12}{5}', R(12, 5), units='m/day')],
  r"$h'(t)=\dfrac{2t(6+t^2)-t^2(2t)}{(6+t^2)^2}=\dfrac{12t}{(6+t^2)^2}$" "\n" r"$h'(2)=\dfrac{24}{100}=\dfrac{6}{25}\ \text{m/day}$",
  truth=diff(t**2/(6+t**2), t).subs(t, 2)),
# [8c2] 2024 #7: a^(quadratic) whose exponent vanishes at x0, f'(x0) given -> a (a power of e), not m4q19's numbers; options = chain factor kept/dropped x sign of the exponent
Q('u3e15q6', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ قيمة الثابت $a$ التي تجعل $f'(2)=6$ هي:", (r'a^{(x^{2}-2x)}', a**(x**2-2*x))),
  [O(r'e^{3}', exp(3)), O(r'e^{-3}', exp(-3)), O(r'e^{6}', exp(6)), O(r'e^{-6}', exp(-6))],
  r"$f'(x)=a^{x^2-2x}\ln a\,(2x-2)$ ، وعند $x=2$ الأسّ صفر: $f'(2)=1\cdot\ln a\cdot2$" "\n" r"$2\ln a=6 \Rightarrow \ln a=3 \Rightarrow a=e^3$",
  truth=lambda: solve(Dx(a**(x**2-2*x)).subs(x, 2)-6, a)[0]),
# [8f4] 2025s #11: f'(a) of (log_2(x + c))^n with an integer log value; options = list c/ln 2 as the model
# (the log not raised to the power 3, the power 4 kept without the power rule, the factor 1/(x + 1) dropped)
Q('u3e15q7', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(3)$ هي:", (r'(\log_{2}(x+1))^{4}', log(x+1, 2)**4)),
  [O(r'\frac{8}{\ln 2}', 8/log(2)), O(r'\frac{2}{\ln 2}', 2/log(2)), O(r'\frac{4}{\ln 2}', 4/log(2)), O(r'\frac{32}{\ln 2}', 32/log(2))],
  r"$f'(x)=4(\log_2(x+1))^3\cdot\dfrac{1}{(x+1)\ln2}$" "\n" r"$\log_24=2$ ، إذن $f'(3)=4(8)\cdot\dfrac{1}{4\ln2}=\dfrac{8}{\ln2}$",
  truth=Dx(log(x+1, 2)**4).subs(x, 3)),
# [8k3] E (expected: chain rule from one graph), template 2026 #14: h = f(x^2) from a piecewise-linear graph (figure);
# options = chain factor 2x kept/lost x sign (f' read at x = 2, on the rising piece, instead of at x^2 = 4)
Q('u3e15q8', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$. إذا كان: $h(x)=f(x^{2})$ ، فإنّ $h'(2)$ هي:",
  [O('-8', -8), O('8', 8), O('-2', -2), O('2', 2)],
  r"$h'(x)=f'(x^2)\cdot2x$ ، إذن $h'(2)=f'(4)\cdot4$" "\n" r"من الشكل: $f'(4)=-2$ (ميل القطعة من $(3,4)$ إلى $(5,0)$) ، إذن $h'(2)=-8$",
  truth=lambda: (lambda fv, fs: fs(2**2)*2*2)(*pw(F15Q8)),
  figure=figure('u3e15q8', fig_one(F15Q8, (0, 6), (0, 4), (3.75, 3.3)), 3.8, 2.9)),
# [9b1] 2023 #10: d/dx(ln y) for y = x^(x^n), first use: the model's form with n = 4 (m4q21 has n = 3); options = sign x ln x^4 vs (ln x)^4
Q('u3e15q9', U3[4], 'easy',
  F(r"إذا كان: $y=«0»\ ,\ x>0$ ، فإنّ $\dfrac{d}{dx}(\ln y)$ هي:", (r'x^{x^{4}}', x**(x**4))),
  [O(r'x^{3}(1+\ln x^{4})', x**3*(1+log(x**4))), O(r'x^{3}(1-\ln x^{4})', x**3*(1-log(x**4))), O(r'x^{3}(1+(\ln x)^{4})', x**3*(1+log(x)**4)), O(r'x^{3}(1-(\ln x)^{4})', x**3*(1-log(x)**4))],
  r"$\ln y=x^4\ln x$" "\n" r"$\dfrac{d}{dx}(\ln y)=4x^3\ln x+x^4\cdot\dfrac1x=x^3(1+4\ln x)=x^3(1+\ln x^4)$",
  truth=Dx(x**4*log(x))),
# [l4d] E (expected; WB u3-l4 #8), template 2026 #16: slope of the tangent to x e^y + y ln x = e at (1, 1);
# options = list (sign, the term y/x of the product rule dropped, the term e^y of the product rule dropped)
Q('u3e15q10', U3[4], 'medium',
  F(r"ميل المماس لمنحنى العلاقة: $«0»=e$ عند النقطة $(1,\,1)$ هو:", (r'xe^{y}+y\ln x', x*exp(y)+y*log(x))),
  [O(r'-1-\frac{1}{e}', -1-1/E), O(r'1+\frac{1}{e}', 1+1/E), O('-1', -1), O(r'-\frac{1}{e}', -1/E)],
  r"$e^y+xe^y\dfrac{dy}{dx}+\dfrac{dy}{dx}\ln x+\dfrac yx=0$" "\n" r"عند $(1,\,1)$: $e+e\dfrac{dy}{dx}+0+1=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{e+1}{e}=-1-\dfrac1e$",
  truth=imp(x*exp(y)+y*log(x)-E, (1, 1))),
# [10b] 2023 #12: isosceles triangle with fixed equal sides, angle rate -> area rate at a special angle (WB u3-l5 #4-5), figure;
# first use in a context: the legs of a drawing compass; options = cos vs sin x factor 1/2 of the area kept/lost
Q('u3e15q11', U3[5], 'medium',
  r"يُبيّن الشكل الآتي فرجارًا طول كلٍّ من ساقيه $20\ \text{cm}$ ، ويُفتح بحيث تزداد الزاوية $\theta$ بين ساقيه بمعدّل $\frac{1}{10}\ \text{rad/s}$ ، فإنّ معدّل تغيّر مساحة المثلث المتكوّن من الساقين والقطعة الواصلة بين طرفيهما عندما $\theta=\frac{\pi}{6}$ هو:",
  [O(r'10\sqrt{3}', 10*sqrt(3), units='cm^2/s'), O('10', 10, units='cm^2/s'), O(r'20\sqrt{3}', 20*sqrt(3), units='cm^2/s'), O('20', 20, units='cm^2/s')],
  r"$A=\dfrac12(20)(20)\sin\theta=200\sin\theta$" "\n" r"$\dfrac{dA}{dt}=200\cos\theta\cdot\dfrac{d\theta}{dt}=200\cdot\dfrac{\sqrt3}{2}\cdot\dfrac{1}{10}=10\sqrt3\ \text{cm}^2\text{/s}$",
  truth=diff(R(1, 2)*20*20*sin(s), s).subs(s, pi/6)*R(1, 10),
  figure=figure('u3e15q11', fig_compass15(), 3.0, 2.9)),
# [10i] 2026r #13, second use in the direction of WB u3-l5 #1: sphere, dV/dt -> dr/dt at r (first use: a soap bubble, dr/dt -> dV/dt); new context: an inflated beach ball;
# options = multiples of 1/pi (the 3 of r^3 lost, r not squared, V itself instead of its derivative)
Q('u3e15q12', U3[5], 'easy',
  r"تُنفخ كرة شاطئ بمضخة هواء بمعدّل $400\ \text{cm}^3/\text{s}$ ، وتبقى محافظة على شكلها الكروي، فإنّ معدّل تغيّر نصف قطرها عندما يكون نصف قطرها $10\ \text{cm}$ هو:",
  [O(r'\frac{1}{\pi}', 1/pi, units='cm/s'), O(r'\frac{3}{\pi}', 3/pi, units='cm/s'), O(r'\frac{10}{\pi}', 10/pi, units='cm/s'), O(r'\frac{3}{10\pi}', 3/(10*pi), units='cm/s')],
  r"$V=\dfrac43\pi r^3 \Rightarrow \dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt}$" "\n" r"$400=4\pi(100)\dfrac{dr}{dt} \Rightarrow \dfrac{dr}{dt}=\dfrac1\pi\ \text{cm/s}$",
  truth=lambda: solve(diff(R(4, 3)*pi*s**3, s).subs(s, 10)*w-400, w)[0]),
]

EXAMS_13_15 = [('الاختبار الثالث عشر', E13), ('الاختبار الرابع عشر', E14), ('الاختبار الخامس عشر', E15)]
