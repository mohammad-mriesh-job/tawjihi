"""Full-year mock paper 26, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names its
model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary); E = expected
(a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20 uses, written with a ministry template and no harder
than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
S26_9 = [(0, 1), (2, -1), (5, 3), (7, 1), (9, 3)]   # f26q9: the turning points of s(t); s = 0 at t = 1 and t = 3
F26Q12 = 2*x - 1                                 # f26q12: a function with f(3) = 5, f'(3) = 2 (the truth only; the stem gives the four values)
G26Q12 = 5 - x                                   # f26q12: a function with g(3) = 2, g'(3) = -1
S26Q10 = 2*sin(3*t) + 5*cos(3*t)                 # f26q10: position of the particle
R26Q16 = exp(3*y) + y*log(x) - x                 # f26q16: the relation e^(3y) + y ln x = x through (1, 0)
R26Q17 = x*sqrt(y) - 12                          # f26q17: the relation x sqrt(y) = 12 through the lattice point (6, 4)


def s26(ts):
    """s(t) of f26q9: half-cosine arcs between the knots of S26_9 (a horizontal tangent at every knot only); each crossing arc
    is symmetric about its mid-value, so the curve meets the t-axis exactly at t = 1 and t = 3."""
    ts = np.asarray(ts, dtype=float)
    out = np.zeros_like(ts)
    for (t0, v0), (t1, v1) in zip(S26_9, S26_9[1:]):
        m_ = (ts >= t0) & (ts <= t1)
        out[m_] = (v0 + v1)/2 + (v0 - v1)/2*np.cos(np.pi*(ts[m_] - t0)/(t1 - t0))
    return out


def rising26():
    """the intervals of [0, 9] where the plotted curve rises (motion in the positive direction), read numerically from the curve (f26q9)."""
    ts = np.linspace(0, 9, 1801)
    up = np.diff(s26(ts)) > 0
    edges = [0] + [i + 1 for i in range(len(up) - 1) if up[i] != up[i + 1]] + [len(up)]
    return FiniteSet(*[Tuple(int(round(ts[p_])), int(round(ts[q_]))) for p_, q_ in zip(edges, edges[1:]) if up[p_]])


def fig_st26():
    """graph of s(t) on a grid (2024s #16 style): falls, rises, falls, rises on [0, 9], below the t-axis between t = 1 and t = 3 (f26q9)."""
    def draw(fig, ax):
        axes_style(ax, (-0.5, 9.7), (-1.7, 3.9), xlabel='t', ylabel='s(t)', grid=True)
        ax.set_xticks(range(1, 10)); ax.set_yticks([-1, 1, 2, 3]); ax.tick_params(labelsize=8)
        ax.tick_params(axis='x', pad=7)          # the t labels a little lower, clear of the crossings at 1 and 3
        ax.text(-0.12, -0.12, '0', fontsize=8, ha='right', va='top')
        ts = np.linspace(0, 9, 600)
        ax.plot(ts, s26(ts), color='#1f5fbf', lw=2)
    return draw


def fig_cone26():
    """inverted conical water tank (f26q18): vertex down, water up to a depth h with surface radius r; no numbers (the stem gives
    r = h/2), drawn at a generic level."""
    def draw(fig, ax):
        from matplotlib.patches import Ellipse
        ax.set_aspect('equal'); ax.axis('off')
        R_, H_, e_ = 2.0, 4.6, 0.55
        lv = 0.62*H_
        rw = R_*lv/H_
        ax.plot([-R_, 0, R_], [H_, 0, H_], color='#333333', lw=1.6)
        ax.add_patch(Ellipse((0, H_), 2*R_, e_, fill=False, color='#333333', lw=1.4))
        ax.fill([-rw, 0, rw], [lv, 0, lv], color='#9cc3ef', alpha=0.85, lw=0)
        ax.add_patch(Ellipse((0, lv), 2*rw, e_*rw/R_, color='#7fb0e6', ec='#1f5fbf', lw=0.8))
        ax.plot([0, 0], [0, lv], color='#555555', lw=0.9, ls='--')
        ax.plot([0, rw], [lv, lv], color='#d04a1a', lw=1.4)
        ax.text(rw/2 - 0.08, lv + 0.12, r'$r$', fontsize=12, color='#d04a1a')
        ax.annotate('', (-R_ - 0.35, 0), (-R_ - 0.35, lv), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.plot([-R_ - 0.45, 0], [0, 0], color='#999999', lw=0.7, ls=':')
        ax.plot([-R_ - 0.45, -rw], [lv, lv], color='#999999', lw=0.7, ls=':')
        ax.text(-R_ - 0.5, lv/2 - 0.12, r'$h$', fontsize=12, color='#1f5fbf', ha='right')
        ax.set_xlim(-R_ - 1.1, R_ + 0.4); ax.set_ylim(-0.3, H_ + 0.5)
    return draw


A26_2 = [
# ---------------- unit 3
# [6n2] 2024s #16: graph of s(t) on a grid (figure), the intervals of motion in the positive direction; used: falls, rises, falls, all above the
# axis (the model, the positive direction), falls, rises, falls, below the axis on (2, 6) (f13q10, the negative direction); here FOUR pieces,
# falls, rises, falls, rises on [0, 9], below the t-axis on (1, 3), so the curve rises while s < 0 on (2, 3) and falls while s > 0 on (5, 7);
# the one graph item of unit 3 in this paper; options = the rising parts (right), the falling parts (the negative direction), the parts above
# the t-axis (positive position taken for positive direction), the parts both above the axis and rising
Q('f26q9', U3[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $s(t)$ الذي يُمثّل موقع جسم يتحرّك في مسار مستقيم في الفترة الزمنية $[0,\,9]$ ، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. الفترات الزمنية التي يتحرّك فيها الجسم في الاتجاه الموجب هي:",
  [O(r'(2,\ 5),\ (7,\ 9)', S_(Tuple(2, 5), Tuple(7, 9)), 'tset'), O(r'(0,\ 2),\ (5,\ 7)', S_(Tuple(0, 2), Tuple(5, 7)), 'tset'),
   O(r'(0,\ 1),\ (3,\ 9)', S_(Tuple(0, 1), Tuple(3, 9)), 'tset'), O(r'(3,\ 5),\ (7,\ 9)', S_(Tuple(3, 5), Tuple(7, 9)), 'tset')],
  r"الاتجاه الموجب يعني $v(t)=s'(t)>0$ ، أي أنّ منحنى $s(t)$ صاعد" "\n"
  r"المنحنى نازل في $(0,\,2)$ ، صاعد في $(2,\,5)$ ، نازل في $(5,\,7)$ ، صاعد في $(7,\,9)$ ؛ إذن الفترتان $(2,\,5)$ و $(7,\,9)$",
  truth=rising26, figure=figure('f26q9', fig_st26(), 4.0, 3.0), tag='الحركة: اتجاه الحركة والسكون'),
# [n26-10] NEW (not in papers 1-20): the acceleration as a multiple of the position, a(t) = k s(t) for s = A sin kt + B cos kt; source: the 2008 book's
# motion in a straight line with a trigonometric position function (the motion items of papers 1-20 ask instants of rest, positions and velocities only);
# template 2025 #4 (s = A sin kt, «يتحرّك جسيم»): s(t) = 2 sin 3t + 5 cos 3t, a = -9 s; options = sign (the two minus signs of (sin)'' and (cos)'' lost)
# x the chain factor 3 applied in one derivative only (k = -3 instead of -9)
Q('f26q10', U3[1], 'medium',
  F(r"يتحرّك جسيم في مسار مستقيم، ويُعطى موقعه بالاقتران: $s(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $s$ الموقع بالأمتار. إذا كان تسارع الجسيم يُعطى بالعلاقة: $a(t)=k\,s(t)$ ، حيث $k$ ثابت، فإنّ قيمة $k$ هي:",
    (r'2\sin 3t+5\cos 3t', S26Q10)),
  [O('-9', -9), O('9', 9), O('-3', -3), O('3', 3)],
  r"$v(t)=6\cos 3t-15\sin 3t$" "\n" r"$a(t)=-18\sin 3t-45\cos 3t=-9(2\sin 3t+5\cos 3t)=-9\,s(t)$ ، إذن $k=-9$",
  truth=lambda: simplify(diff(S26Q10, t, 2)/S26Q10), tag='الحركة: السرعة والتسارع'),
# [l2e] E (expected; WB u3-l2 #18), template 2024 #5 (second derivative at a point): f = (1 + ln x)/x at x = e, where ln e = 1 (used: ln x/x^2
# at 1, 4 ln x/x at 1, the book's ln x/x); f' = -ln x/x^2 and f'' = (2 ln x - 1)/x^3 -> 1/e^3; options = 2x2 grid: the sign of f' (the numerator
# of the quotient rule in reverse order: ln x/x^2) x the minus inside the quotient rule of f'' taken as a plus (1 + 2 ln x, up to the sign)
Q('f26q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، $x>0$ ، فإنّ $f''(e)$ هي:", (r'\frac{1+\ln x}{x}', (1 + log(x))/x)),
  [O(r'\frac{1}{e^{3}}', exp(-3)), O(r'-\frac{1}{e^{3}}', -exp(-3)), O(r'-\frac{3}{e^{3}}', -3*exp(-3)), O(r'\frac{3}{e^{3}}', 3*exp(-3))],
  r"$f'(x)=\dfrac{\frac1x\cdot x-(1+\ln x)\cdot1}{x^2}=-\dfrac{\ln x}{x^2}$" "\n"
  r"$f''(x)=-\dfrac{\frac1x\cdot x^2-\ln x\cdot2x}{x^4}=\dfrac{2\ln x-1}{x^3}$ ، و $f''(e)=\dfrac{2-1}{e^3}=\dfrac{1}{e^3}$",
  truth=diff((1 + log(x))/x, x, 2).subs(x, E), tag='المشتقات العليا'),
# [n26-12] NEW (not in papers 1-10; another form in f20q11): the quotient rule from a list of four values f(3), f'(3), g(3), g'(3), no graph (papers 1-20 and m7q15 read the values
# of a product or quotient from graphs only); source: the 2008 book's product/quotient-rule exercises with given values; template 2025s #9 (a list of
# values in the stem) and 2026r #3 (f/(g + c) from graphs); g'(3) is negative, so the numerator is 4 + 5; options = the order of the numerator
# (f'g - fg' vs fg' - f'g) x the square of g(3) kept or lost
Q('f26q12', U3[2], 'easy',
  r"إذا كان: $f(3)=5$ ، $f'(3)=2$ ، $g(3)=2$ ، $g'(3)=-1$ ، وكان: $h(x)=\dfrac{f(x)}{g(x)}$ ، فإنّ $h'(3)$ هي:",
  [O(r'\frac{9}{4}', R(9, 4)), O(r'-\frac{9}{4}', -R(9, 4)), O(r'\frac{9}{2}', R(9, 2)), O(r'-\frac{9}{2}', -R(9, 2))],
  r"$h'(3)=\dfrac{f'(3)g(3)-f(3)g'(3)}{\big(g(3)\big)^2}=\dfrac{(2)(2)-(5)(-1)}{2^2}=\dfrac{4+5}{4}=\dfrac94$",
  truth=Dx(F26Q12/G26Q12).subs(x, 3), tag='مشتقة القسمة'),
# [l3d] E (expected; WB u3-l3 #19-20), template 2025s #7 (a point where f' has a given value): the point of y = 4e^(x/2) where the tangent slope is 1,
# a coefficient and a fractional exponent, so the slope equation gives e^(x/2) = 1/2 and a NEGATIVE x (published: the normal x + y = k to e^(x/3) in
# f13q13; the point of e^(2x) with slope 1 in u3e7q7); options = ln(1/2) = -ln 2 vs +ln 2 x the chain factor 1/2 kept or lost (4e^(x/2) = 1)
Q('f26q13', U3[3], 'medium',
  F(r"النقطة الواقعة على منحنى الاقتران: $y=«0»$ ، التي يكون عندها ميل المماس $1$ هي:", (r'4e^{\frac{x}{2}}', 4*exp(x/2))),
  [O(r'(-2\ln 2,\ 2)', Tuple(-2*log(2), 2), 'tuple'), O(r'(2\ln 2,\ 2)', Tuple(2*log(2), 2), 'tuple'),
   O(r'(-4\ln 2,\ 1)', Tuple(-4*log(2), 1), 'tuple'), O(r'(4\ln 2,\ 1)', Tuple(4*log(2), 1), 'tuple')],
  r"$y'=4e^{\frac{x}{2}}\cdot\dfrac12=2e^{\frac{x}{2}}=1 \Rightarrow e^{\frac{x}{2}}=\dfrac12 \Rightarrow \dfrac{x}{2}=\ln\dfrac12=-\ln2 \Rightarrow x=-2\ln2$" "\n"
  r"$y=4e^{\frac{x}{2}}=4\times\dfrac12=2$",
  truth=lambda: (lambda x0: Tuple(x0, 4*exp(x0/2)))(solve(Dx(4*exp(x/2))-1, x)[0]), tag='نقطة بمعلومية قيمة المشتقة'),
# [8f4] 2025s #11: f'(a) of (log_a(inner))^n with an integer log value; here the inner function has a coefficient, (log_5(2x + 5))^2 at x = 10 where
# the log is 2, so the chain factor 2 of (2x + 5)' enters (published: (log_2(x - 1))^3 the model, (log_2(x - 3))^3 at 7, (log_3(x + 2))^3 at 7,
# (log_2(x + 1))^4 at 3, (log_3(x + 1))^2 at 8, all with inner x + c); options = the chain factor 2 kept or lost x ln 5 kept or missing (2024s #11 grid)
Q('f26q14', U3[3], 'medium',
  r"إذا كان: $f(x)=\left(\log_{5}(2x+5)\right)^{2}$ ، فإنّ $f'(10)$ هي:",
  [O(r'\frac{8}{25\ln 5}', 8/(25*log(5))), O(r'\frac{4}{25\ln 5}', 4/(25*log(5))), O(r'\frac{8}{25}', R(8, 25)), O(r'\frac{4}{25}', R(4, 25))],
  r"$f'(x)=2\log_5(2x+5)\cdot\dfrac{2}{(2x+5)\ln5}$" "\n"
  r"$2(10)+5=25$ ، $\log_525=2$ ، إذن $f'(10)=2(2)\cdot\dfrac{2}{25\ln5}=\dfrac{8}{25\ln5}$",
  truth=diff((log(2*x+5)/log(5))**2, x).subs(x, 10), tag='مشتقة اللوغاريتم لأساس غير e'),
# [n26-15] NEW (not in papers 1-10; another form in f11q14): the chain rule for a function known only by the rule of its derivative, f'(x) = sqrt(x^2 + 5) and h(x) = f(sqrt x)
# (papers 1-20 and the unit banks give f through values, a list or a graph); source: the 2008 book's chain-rule lesson (composites of a function given
# only through f'); template 2025s #9 ((f o g)'(a)): h'(4) = f'(2) x 1/(2 sqrt 4) = 3/4; options = f' evaluated at g(4) = 2 vs at 4 x the chain factor
# 1/(2 sqrt x) = 1/4 kept or lost
Q('f26q15', U3[3], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، وكان: $h(x)=f\left(\sqrt{x}\right)$ ، فإنّ $h'(4)$ هي:", (r'\sqrt{x^{2}+5}', sqrt(x**2+5))),
  [O(r'\frac{3}{4}', R(3, 4)), O('3', 3), O(r'\frac{\sqrt{21}}{4}', sqrt(21)/4), O(r'\sqrt{21}', sqrt(21))],
  r"$h'(x)=f'\left(\sqrt x\right)\cdot\dfrac{1}{2\sqrt x}$" "\n" r"$h'(4)=f'(2)\cdot\dfrac{1}{2\sqrt4}=\sqrt{2^2+5}\cdot\dfrac14=3\times\dfrac14=\dfrac34$",
  truth=lambda: diff(Integral(sqrt(X**2+5), (X, 0, sqrt(x))), x).subs(x, 4), tag='قاعدة السلسلة بمعلومية قاعدة المشتقة'),
# [l4d] E (expected; WB u3-l4 #8: x e^y + y ln x = 2 at (1, ln 2)), template 2026 #16: slope of the tangent to e^(3y) + y ln x = x at (1, 0), where
# x = 1 kills the term y' ln x and y = 0 kills y/x (published: y e^x - x ln y = 3 at (0, 3), e^y ln x + xy = 2 at (1, 2)); options = unit fractions as
# the model: the chain factor 3 of e^(3y) kept or lost x (y ln x)' taken as y' x (ln x)' = y'/x (1/4; both slips: 1/2)
Q('f26q16', U3[4], 'medium',
  F(r"ميل المماس لمنحنى العلاقة: $«0»=x$ عند النقطة $(1,\,0)$ هو:", (r'e^{3y}+y\ln x', exp(3*y)+y*log(x))),
  [O(r'\frac{1}{3}', R(1, 3)), O('1', 1), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{2}', R(1, 2))],
  r"$3e^{3y}\dfrac{dy}{dx}+\dfrac{dy}{dx}\ln x+\dfrac{y}{x}=1$" "\n"
  r"عند $(1,\,0)$: $3(1)\dfrac{dy}{dx}+0+0=1 \Rightarrow \dfrac{dy}{dx}=\dfrac13$",
  truth=imp(R26Q16, (1, 0)), tag='الاشتقاق الضمني عند نقطة'),
# [9c] 2026 #17 (sqrt x + sqrt y = 5 at (4, 9): the y-intercept of the tangent): another relation, the product x sqrt(y) = 12 at the lattice point (6, 4)
# (published: sqrt x + sqrt y = 6, 7, 4; sqrt x - sqrt y = 1; x^2 + xy = 15; x^2 - xy + 2y^2 = 4; 1/x + 1/y; cube roots of squares); slope -4/3,
# tangent y = -4x/3 + 12; options = the factor 1/2 of (sqrt y)' kept or lost (slope -2/3: 8) x the slope's sign (-4; both slips: 0)
Q('f26q17', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=12$ عند النقطة $(6,\,4)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'x\sqrt{y}', x*sqrt(y))),
  [O('12', 12), O('8', 8), O('-4', -4), O('0', 0)],
  r"$\sqrt y+x\cdot\dfrac{1}{2\sqrt y}\dfrac{dy}{dx}=0$ ، وعند $(6,\,4)$: $2+\dfrac{6}{4}\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac43$" "\n"
  r"$l$: $y-4=-\dfrac43(x-6)$ ، وعند $x=0$: $y=4+8=12$",
  truth=lambda: 4-6*imp(R26Q17, (6, 4)), tag='مماس منحنى علاقة ضمنية'),
# [10j] 2023 written Q3c (a cone whose radius is tied to its height, dV/dt given -> dh/dt at a height, V formula given): a new context, water pumped
# into an inverted conical tank (figure) whose surface radius is always half the depth, r = h/2 (published: gravel from a conveyor belt, r = 2h; sand
# from a truck, h = 2r); options = list of the model's slips: the ratio inverted (r = 2h: 1/(32 pi)), r treated as a constant (r = 2: 3/(2 pi)),
# the 1/2 of r = h/2 not squared (1/(4 pi))
Q('f26q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي خزّان ماء على شكل مخروط دائري قائم رأسه إلى الأسفل، يُضَخّ فيه الماء بمعدّل $2\ \text{m}^3\text{/min}$ ، ونصف قطر سطح الماء فيه يساوي نصف عمق الماء دائمًا. إذا كان حجم الماء في الخزّان: $V=\frac{1}{3}\pi r^{2}h$ ، فإنّ معدّل تغيّر عمق الماء عندما يكون عمقه $4\ \text{m}$ هو:",
  [O(r'\frac{1}{2\pi}', 1/(2*pi), units='m/min'), O(r'\frac{1}{32\pi}', 1/(32*pi), units='m/min'), O(r'\frac{3}{2\pi}', 3/(2*pi), units='m/min'),
   O(r'\frac{1}{4\pi}', 1/(4*pi), units='m/min')],
  r"$r=\dfrac{h}{2}$ ، إذن $V=\dfrac13\pi\left(\dfrac{h}{2}\right)^2h=\dfrac{\pi}{12}h^3$" "\n"
  r"$\dfrac{dV}{dt}=\dfrac{\pi}{4}h^2\dfrac{dh}{dt} \Rightarrow 2=\dfrac{\pi}{4}(4)^2\dfrac{dh}{dt}=4\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=\dfrac{1}{2\pi}\ \text{m/min}$",
  truth=lambda: 2/diff(pi*(X/2)**2*X/3, X).subs(X, 4),
  figure=figure('f26q18', fig_cone26(), 2.6, 3.2), tag='معدلات مرتبطة: مخروط'),
]
