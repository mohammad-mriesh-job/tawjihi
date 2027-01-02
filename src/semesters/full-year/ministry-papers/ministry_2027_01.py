"""The supplementary ministry paper of 2 January 2027 (2008 generation, model 1): its 50 items, added on the exam day at the
user's request so that the student enters the answers she gave in the hall and reads her mark out of 175.
Data, option values, option order, item order and items per page are those of the paper; the STEMS ARE OUR OWN SHORT WORDING
(unlike ministry_2026.py, which transcribes a paper of the ministry archive) because this paper was only read on a news site
(jotawjihinews.com/math-exam-answers-2008), never downloaded. The figures are redrawn from the numbers in them.
No official answers were published when it was added: KEY is ours, and every item is verified by qb.verify.
When the ministry archive has the paper, compare it with this file (and add the PDF to previous-ministry/)."""
import cmath
import math
import numpy as np
from s1_helpers import *
from s2_helpers import U5, U6, U7, A, V, T3, Ph, ztable_lead, binom, geo, r4, vec_opt, vopt, vt_graph, pw_integral, par, on_line
from u5_helpers import ode_gen_ok
from u6_helpers import poly_fig, plane_pts, va, vb
from u7_helpers import emp_fig, zclosest

KEY = 'cbdabddcba' 'acbcaddaba' 'bbdcbdacdb' 'bcadacabcd' 'cabdccacdb'      # items 1-50
ITEMS_PER_PAGE = [3, 5, 4, 5, 4, 5, 4, 4, 4, 4, 4, 4]                       # the paper's 12 pages
# patterns the full-year papers do not have, with the skill group of the results analysis
NEW_PATTERNS = {'معادلة خطية في نسبة مثلثية': 'حل المعادلات المثلثية', 'تساوي متجهين وإيجاد ثابت': 'المتجهات: المقدار والوحدة والنقاط',
                'تحديد متجه يوازي متجهًا معلومًا': 'التوازي والاستقامة'}


def put(q_, n_, group=None):
    """options written in the printed order a-d -> the framework's order (the correct one first); place = printed position"""
    i_ = 'abcd'.index(KEY[n_ - 1])
    q_.opts = [q_.opts[i_]] + q_.opts[:i_] + q_.opts[i_ + 1:]
    q_.place, q_.group = i_, group
    return q_


def MQ(n_, lesson, diff_, text, opts, solution, group=None, **kw):
    return put(Q(f'm27jq{n_}', lesson, diff_, text, opts, solution, **kw), n_, group)


def MIQ(n_, lesson, diff_, text, opts, solution, group=None, **kw):
    return put(IndexQ(f'm27jq{n_}', lesson, diff_, text, opts, solution, **kw), n_, group)


# ------------------------------------------------------------------ figures
BLUE, RED, GREY = '#1f5fbf', '#d04a1a', '#333333'
F12 = (x - 2)**2 + 3                                                    # item 12: F for x <= 3, then the line through (3, 4), (7, 5)
G12 = [(0, 1), (4, 3), (7, 1)]                                          # G: two segments


def fig12(fig, ax):
    axes_style(ax, (-1, 8), (-1, 6.4), grid=True)
    ax.set_aspect('equal')
    ax.set_xticks(range(-1, 9)); ax.set_yticks(range(-1, 7))
    ax.set_xticklabels(['1' if v_ == 1 else '' for v_ in range(-1, 9)])
    ax.set_yticklabels(['1' if v_ == 1 else '' for v_ in range(-1, 7)])
    ax.text(-0.2, -0.2, '$0$', ha='right', va='top', fontsize=10)
    xs = np.linspace(0.27, 3, 120)
    ax.plot(xs, (xs - 2)**2 + 3, color=BLUE, lw=2)
    ax.plot([3, 7.8], [4, 5.2], color=BLUE, lw=2)
    ax.plot(*zip(*[(0.1, 1.05), (4, 3), (7.8, 3 - 3.8*2/3)]), color=RED, lw=2)
    for tip, tail, col in (((0.2, 6.24), (0.27, 5.99), BLUE), ((7.95, 5.24), (7.6, 5.15), BLUE), ((0.02, 1.01), (0.4, 1.2), RED),
                           ((7.95, 3 - 3.95*2/3), (7.6, 3 - 3.6*2/3), RED)):
        ax.annotate('', xy=tip, xytext=tail, arrowprops=dict(arrowstyle='-|>', color=col, lw=1.6))
    ax.text(3.6, 4.75, '$F(x)$', color=BLUE, fontsize=12); ax.text(4.1, 1.45, '$G(x)$', color=RED, fontsize=12)


def fig18(fig, ax):
    """boat B pulled by a rope to a pulley P, 2 m above the level of B on the dock"""
    from matplotlib.patches import Circle, Polygon, Rectangle
    ax.set_aspect('equal'); ax.axis('off')
    B, P_ = (0, 0), (7.2, 2.9)
    ax.add_patch(Polygon([(-3.1, 0.05), (0, 0), (-0.7, -1.05), (-2.5, -1.05)], closed=True, fc='#e6d3b3', ec=GREY, lw=1.3))
    ax.add_patch(Rectangle((6.9, 1.85), 2.7, 0.4, fc='#cfd6df', ec=GREY, lw=1.2))
    ax.add_patch(Rectangle((8.6, -1.3), 0.45, 3.15, fc='#cfd6df', ec=GREY, lw=1.2))
    ax.plot([7.2, 7.2], [2.25, 2.9], color=GREY, lw=2.4)
    ax.plot([B[0], P_[0]], [B[1], P_[1]], color=BLUE, lw=1.8)
    ax.add_patch(Circle(P_, 0.33, fc='white', ec=GREY, lw=1.6, zorder=4)); ax.plot(*P_, 'o', color=GREY, ms=3, zorder=5)
    ax.plot(*B, 'o', color=GREY, ms=4)
    ax.plot([0, 7.2], [0, 0], color=GREY, lw=1, ls='--'); ax.plot([7.2, 7.2], [0, 1.85], color=GREY, lw=1, ls='--')
    ax.plot([6.95, 6.95, 7.2], [0, 0.25, 0.25], color=GREY, lw=0.9)
    ax.plot([5.5, 6.9], [2.9, 2.9], color=GREY, lw=0.9, ls='--')
    ax.annotate('', (5.9, 0), (5.9, 2.9), arrowprops=dict(arrowstyle='<|-|>', color=GREY, lw=1))
    ax.text(5.9, 1.35, r'$2\ \mathrm{m}$', fontsize=11, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=1.5))
    ax.annotate('', (0, -0.45), (7.2, -0.45), arrowprops=dict(arrowstyle='|-|,widthA=0.25,widthB=0.25', color=GREY, lw=1))
    ax.text(3.6, -0.45, '$x$', fontsize=12, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=2))
    w_ = np.linspace(-3.6, 9.8, 400)
    ax.plot(w_, -1.3 + 0.07*np.sin(5*w_), color='#5b9bd5', lw=1.2)
    ax.set_xlim(-3.8, 10); ax.set_ylim(-1.6, 3.5)


def fig34(fig, ax):
    axes_style(ax, (-1.7, 2.5), (-1.3, 3.1))
    ax.set_xticks([-1, 1, 2]); ax.set_yticks([-1, 1, 2])
    ax.text(-0.08, -0.1, '$0$', ha='right', va='top', fontsize=10)
    xs, xr = np.linspace(-1.5, 1.27, 200), np.linspace(0, 1, 80)
    ax.plot(xs, xs*2**xs, color=BLUE, lw=2)
    ax.fill_between(xr, xr*2**xr, color=FILL, alpha=0.9); ax.plot([1, 1], [0, 2], color=BLUE, lw=1.2)
    ax.text(0.2, 2.35, '$f(x)$', color=BLUE, fontsize=12)


def fig36(fig, ax):
    axes_style(ax, (-6.6, 6.9), (-6, 6.3))
    ax.set_aspect('equal')
    ax.set_xticks([v_ for v_ in range(-5, 6) if v_]); ax.set_yticks([v_ for v_ in range(-5, 6) if v_])
    ax.tick_params(labelsize=7.5)
    ts, xr = np.linspace(0, 2*np.pi, 300), np.linspace(-4, 4, 200)
    ax.fill_between(xr, np.sqrt(25 - xr**2), 3, color=FILL, alpha=0.9)
    ax.plot(5*np.cos(ts), 5*np.sin(ts), color=BLUE, lw=1.8); ax.plot([-6.2, 6.2], [3, 3], color=RED, lw=1.6)
    for s_, ha_ in ((-4, 'right'), (4, 'left')):
        ax.plot(s_, 3, 'o', color=GREY, ms=4)
        ax.text(s_ + (0.25 if s_ > 0 else -0.25), 3.3, rf'$({s_},\,3)$', fontsize=9, ha=ha_)
    ax.text(6.3, 2.8, '$l$', color=RED, fontsize=12)


V25J = -2 + 0j                                                          # item 25: vertex of the wedge
LO25, HI25 = -3*math.pi/4, -math.pi/4
R25J = sector(V25J, LO25, HI25, hi_open=True)
PR25J = [('seg', V25J, V25J + 4.2*cmath.exp(1j*LO25), False), ('seg', V25J, V25J + 4.2*cmath.exp(1j*HI25), True), ('open', V25J)]


def fig25(fig, ax):
    fig_region2(R25J, PR25J, 5)(fig, ax)
    ax.set_xlim(-5, 2); ax.set_ylim(-3, 2)


V35 = [(0, 2), (1, 0), (2, -2), (3, -2), (5, 0), (6, 1), (7, 0)]        # item 35: velocity graph
# item 40: A at the origin, AD : DB = 1 : 4, DB = b, BC = a
P40 = plane_pts((0, 0), (3.4, 0), (-0.64, 1.6), {'A': 0, 'D': vb/4, 'B': R(5, 4)*vb, 'C': R(5, 4)*vb + va, 'E': (R(5, 4)*vb + va)/2})

# ------------------------------------------------------------------ helpers of single items
aj, pj, bj, cj, vj, kj = (Symbol(n_, real=True) for n_ in ('a', 'p', 'b', 'c', 'v', 'k'))
ajp = Symbol('a', positive=True)
DEG27 = {'circ': 1}
ZJ, WJ = Symbol('zj'), Symbol('wj')                                      # item 22: complex unknowns
Z27 = (0, R(1, 2), 1, R(102, 100), R(3, 2), R(202, 100))                # the printed table of items 49-50
U41, W41 = V(2, -2, 6), V(2, 3, -6)
A43, B43 = V(-2, 3, 1), V(6, 5, -3)


def pair(A_, B_): return O(rf'A={A_},\ B={B_}', Tuple(A_, B_), 'pairs')
def argopt(lo_tex, v_tex, rel, hi_tex, pred): return T(rf'${lo_tex}\le\text{{Arg}}({v_tex}){rel}{hi_tex}$', pred)
def angle_deg(u_, w_): return math.degrees(math.acos(float(u_.dot(w_))/math.sqrt(float(u_.dot(u_)*w_.dot(w_)))))


ITEMS = [
# ================================================================== page 1
MQ(1, U1[1], 'easy',
  F(r"باقي قسمة كثير الحدود $P(x)=«0»$ على $(2x+1)$ يساوي:", (r'8x^{3}+4x^{2}-4x+2', 8*x**3 + 4*x**2 - 4*x + 2)),
  [O('10', 10), O('6', 6), O('4', 4), O('2', 2)],
  r"$P\left(-\frac12\right)=-1+1+2+2=4$",
  truth=rem(8*x**3 + 4*x**2 - 4*x + 2, -R(1, 2)), tag='نظرية الباقي: القسمة على (ax−b)'),
MQ(2, U1[1], 'medium',
  r"نجد ناتج $(3x^{3}-2x+6)\div(x-1)$ بطريقة الجدول الآتي. بعد إكمال الجدول، الحدّ الذي يقع مكان إشارة الاستفهام هو:"
  r"$$\begin{array}{|c|c|c|c|c|}\hline \times & 3x^{2} & \quad & \quad & \\ \hline x & 3x^{3} & & ? & 7 \\ \hline -1 & & & & \\ \hline\end{array}$$",
  [O('3x', 3*x), O('x', x), O('-3x', -3*x), O('-x', -x)],
  r"ناتج القسمة $3x^2+3x+1$ والباقي $7$ ، وخانة الاستفهام: $x\times1=x$",
  truth=lambda: x*div(3*x**3 - 2*x + 6, x - 1)[0].subs(x, 0), tag='القسمة بطريقة الجدول'),
MQ(3, U1[2], 'easy',
  F(r"إذا كان: $«0»=\dfrac{A}{x-2}+\dfrac{B}{2x+1}$ ، فإنّ قيمتي $A$ و $B$ هما:", (r'\frac{6x+8}{2x^{2}-3x-2}', (6*x + 8)/(2*x**2 - 3*x - 2))),
  [pair(4, 2), pair(2, 4), pair(-4, 2), pair(4, -2)],
  r"$6x+8=A(2x+1)+B(x-2)$ ، عند $x=2$: $A=4$ ، وعند $x=-\frac12$: $B=-2$",
  truth=Tuple(limit((6*x + 8)/(2*x + 1), x, 2), limit((6*x + 8)/(x - 2), x, -R(1, 2))), tag='إيجاد ثوابت في التجزئة'),
# ================================================================== page 2
MQ(4, U2[2], 'easy',
  r"إذا كان: $\cos\theta=-\frac{\sqrt{5}}{3}$ ، حيث $\pi<\theta<\frac{3\pi}{2}$ ، فإنّ $\cos2\theta$ يساوي:",
  [O(r'\frac{1}{9}', R(1, 9)), O(r'-\frac{1}{9}', -R(1, 9)), O(r'\frac{4}{9}', R(4, 9)), O(r'-\frac{4}{9}', -R(4, 9))],
  r"$\cos2\theta=2\cos^2\theta-1=2\left(\frac59\right)-1=\frac19$",
  truth=cos(2*(2*pi - acos(-sqrt(5)/3))), tag='ضعف الزاوية بمعلومية نسبة'),
MQ(5, U2[1], 'easy',
  F(r"يُبسَّط المقدار $«0»$ إلى:", (r'\tan^{3}x-\sec^{2}x\tan x', tan(x)**3 - sec(x)**2*tan(x))),
  [O(r'\tan x', tan(x)), O(r'-\tan x', -tan(x)), O(r'\sec x', sec(x)), O(r'-\sec x', -sec(x))],
  r"$\tan x(\tan^2x-\sec^2x)=\tan x(-1)=-\tan x$",
  truth=tan(x)**3 - sec(x)**2*tan(x), tag='المتطابقات الأساسية'),
MQ(6, U2[1], 'easy',
  F(r"المقدار $«0»$ يكافئ:", (r'\frac{1+\tan x}{\sin x+\cos x}', (1 + tan(x))/(sin(x) + cos(x)))),
  [O(r'\cos x', cos(x)), O(r'\sin x', sin(x)), O(r'\csc x', csc(x)), O(r'\sec x', sec(x))],
  r"$1+\tan x=\dfrac{\cos x+\sin x}{\cos x}$ ، وبالقسمة على $(\sin x+\cos x)$ يبقى $\dfrac{1}{\cos x}=\sec x$",
  truth=(1 + tan(x))/(sin(x) + cos(x)), tag='المتطابقات: كسور يختصر بعضها بعضًا'),
MQ(7, U2[3], 'easy',
  F(r"حلّا المعادلة $«0»=2$ في الفترة $[0,\,2\pi)$ هما:", (r'\sqrt{2}\sin x+3', sqrt(2)*sin(x) + 3)),
  [O(st(r'\frac{\pi}{4}', r'\frac{3\pi}{4}'), S_(P/4, 3*P/4), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set'),
   O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set'), O(st(r'\frac{5\pi}{4}', r'\frac{7\pi}{4}'), S_(5*P/4, 7*P/4), 'set')],
  r"$\sin x=-\dfrac{1}{\sqrt2}$ ، فالحلّان في الربعين الثالث والرابع: $\frac{5\pi}{4},\ \frac{7\pi}{4}$",
  truth=lambda: sols(sqrt(2)*sin(x) + 1, 0, 2*pi), tag='معادلة خطية في نسبة مثلثية'),
MQ(8, U2[3], 'medium',
  F(r"حلّا المعادلة $«0»=0$ في الفترة $[0,\,2\pi)$ هما:", (r'2\cos^{2}\frac{x}{2}-\cos\frac{x}{2}-1', 2*cos(x/2)**2 - cos(x/2) - 1)),
  [O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set'), O(st(r'\frac{2\pi}{3}', r'\frac{5\pi}{3}'), S_(2*P/3, 5*P/3), 'set'),
   O(st('0', r'\frac{4\pi}{3}'), S_(0, 4*P/3), 'set'), O(st('0', r'\frac{2\pi}{3}'), S_(0, 2*P/3), 'set')],
  r"$\left(2\cos\frac x2+1\right)\left(\cos\frac x2-1\right)=0$ ، و $0\le\frac x2<\pi$: $\frac x2=\frac{2\pi}{3}$ أو $\frac x2=0$",
  truth=lambda: FiniteSet(*[2*acos(c_) for c_ in solve(2*X**2 - X - 1, X)]), tag='معادلة بنصف الزاوية'),
# ================================================================== page 3
MQ(9, U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(2)$ تساوي:", (r'\ln(x^{2}e^{2x})+\ln 2', log(x**2*exp(2*x)) + log(2))),
  [O('4', 4), O('3', 3), O(r'4+\ln 2', 4 + log(2)), O(r'3+\ln 2', 3 + log(2))],
  r"$f(x)=2\ln x+2x+\ln2$ ، إذن $f'(x)=\dfrac2x+2$ ، و $f'(2)=3$",
  truth=lambda: simplify(Dx(log(x**2*exp(2*x)) + log(2)).subs(x, 2)), tag='مشتقة الاقتران اللوغاريتمي'),
MQ(10, U3[2], 'medium',
  F(r"كتلة مركّب في أثناء تفاعل كيميائي (بالغرام) بعد $t$ ثانية من بدئه: $M(t)=«0»$. معدّل تغيّر الكتلة عندما $t=1.5$ هو:", (r'\frac{3.5t+1}{t+1.5}', (R(7, 2)*t + 1)/(t + R(3, 2)))),
  [O(r'\frac{4.25}{9}', R(425, 900), units='g/s'), O(r'\frac{5.25}{3}', R(525, 300), units='g/s'), O(r'\frac{5.25}{9}', R(525, 900), units='g/s'),
   O(r'\frac{4.25}{3}', R(425, 300), units='g/s')],
  r"$M'(t)=\dfrac{3.5(t+1.5)-(3.5t+1)}{(t+1.5)^2}=\dfrac{4.25}{(t+1.5)^2}$ ، و $M'(1.5)=\dfrac{4.25}{9}$",
  truth=diff((R(7, 2)*t + 1)/(t + R(3, 2)), t).subs(t, R(3, 2)), tag='معدل التغير في سياق حياتي'),
MQ(11, U3[2], 'easy',
  F(r"إذا كان: $y=«0»$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'e^{x}\tan x', exp(x)*tan(x))),
  [O(r'e^{x}\sec^{2}x+e^{x}\tan x', exp(x)*sec(x)**2 + exp(x)*tan(x)), O(r'e^{x}\sec x+e^{x}\tan x', exp(x)*sec(x) + exp(x)*tan(x)),
   O(r'e^{x}\sec^{2}x+\tan x', exp(x)*sec(x)**2 + tan(x)), O(r'e^{x}\sec x+\tan x', exp(x)*sec(x) + tan(x))],
  r"$(e^x)'\tan x+e^x(\tan x)'=e^x\tan x+e^x\sec^2x$",
  truth=Dx(exp(x)*tan(x)), tag='مشتقة الضرب'),
MQ(12, U3[2], 'medium',
  r"في الشكل منحنيا الاقترانين $F(x)$ و $G(x)$. إذا كان: $P(x)=F(x)-\dfrac{2}{G(x)}$ ، فإنّ $P'(2)$ تساوي:",
  [O(r'-\frac{1}{2}', -R(1, 2)), O(r'-\frac{1}{4}', -R(1, 4)), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{2}', R(1, 2))],
  r"$P'(2)=F'(2)+\dfrac{2G'(2)}{G(2)^2}=0+\dfrac{2\left(\frac12\right)}{4}=\dfrac14$",
  truth=lambda: Dx(F12).subs(x, 2) + 2*pw(G12)[1](2)/pw(G12)[0](2)**2, figure=figure('m27jq12', fig12, 3.9, 3.4), tag='المشتقة من التمثيل البياني'),
# ================================================================== page 4
MQ(13, U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'\sin^{2}(5x+1)', sin(5*x + 1)**2)),
  [O(r'5\cos^{2}(10x+2)', 5*cos(10*x + 2)**2), O(r'5\sin(10x+2)', 5*sin(10*x + 2)),
   O(r'5\sin(5x+1)\cos(5x+1)', 5*sin(5*x + 1)*cos(5*x + 1)), O(r'5\cos^{2}(5x+1)', 5*cos(5*x + 1)**2)],
  r"$2\sin(5x+1)\cos(5x+1)\cdot5=5\sin(10x+2)$",
  truth=Dx(sin(5*x + 1)**2), tag='قاعدة السلسلة مع الاقترانات المثلثية'),
MQ(14, U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(1)$ تساوي:", (r'\pi^{ex}', pi**(E*x))),
  [O(r'\pi^{e}\ln\pi', pi**E*log(pi)), O(r'\pi\ln\pi^{e}', pi*log(pi**E)), O(r'\pi^{e}\ln\pi^{e}', pi**E*log(pi**E)), O(r'e\pi\ln\pi^{e}', E*pi*log(pi**E))],
  r"$f'(x)=e\,\pi^{ex}\ln\pi$ ، إذن $f'(1)=\pi^e\cdot e\ln\pi=\pi^e\ln\pi^e$",
  truth=Dx(pi**(E*x)).subs(x, 1), tag='مشتقة الاقتران الأسي'),
MQ(15, U3[3], 'medium',
  F(r"يتحرّك جسم في مسار مستقيم، وموقعه بالأمتار بعد $t$ ثانية: $s(t)=«0»$ ، حيث $0\le t\le3$. سرعته عندما $t=2$ هي:", (r'\sqrt{(3t-t^{2})^{3}}', sqrt((3*t - t**2)**3))),
  [O(r'-\frac{3\sqrt{2}}{2}', -3*sqrt(2)/2, units='m/s'), O(r'\frac{3\sqrt{2}}{2}', 3*sqrt(2)/2, units='m/s'),
   O(r'-\frac{2\sqrt{2}}{3}', -2*sqrt(2)/3, units='m/s'), O(r'\frac{2\sqrt{2}}{3}', 2*sqrt(2)/3, units='m/s')],
  r"$v(t)=\frac32\sqrt{3t-t^2}\,(3-2t)$ ، و $v(2)=\frac32\sqrt2(-1)=-\dfrac{3\sqrt2}{2}$",
  truth=diff((3*t - t**2)**R(3, 2), t).subs(t, 2), tag='الحركة: السرعة والتسارع'),
MQ(16, U3[4], 'medium',
  F(r"مماس منحنى العلاقة $«0»=3$ عند النقطة $(1,\,2)$ معادلته:", (r'x^{2}+y^{2}-y', x**2 + y**2 - y)),
  [O(r'y=\frac{2}{3}x+\frac{7}{3}', 2*x/3 + R(7, 3), 'eq'), O(r'y=-\frac{2}{3}x+\frac{7}{3}', -2*x/3 + R(7, 3), 'eq'),
   O(r'y=\frac{2}{3}x+\frac{8}{3}', 2*x/3 + R(8, 3), 'eq'), O(r'y=-\frac{2}{3}x+\frac{8}{3}', -2*x/3 + R(8, 3), 'eq')],
  r"$\dfrac{dy}{dx}=\dfrac{-2x}{2y-1}=-\dfrac23$ ، إذن $y-2=-\frac23(x-1)$",
  truth=lambda: expand(2 + imp(x**2 + y**2 - y - 3, (1, 2))*(x - 1)), tag='مماس منحنى علاقة ضمنية'),
MQ(17, U3[4], 'hard',
  F(r"إذا كان: $«0»=7$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ هي:", (r'x^{2}+3y^{2}', x**2 + 3*y**2)),
  [O(r'\frac{3y^{2}+x^{2}}{9y^{3}}', (3*y**2 + x**2)/(9*y**3)), O(r'\frac{-3y^{2}+x^{2}}{9y^{3}}', (-3*y**2 + x**2)/(9*y**3)),
   O(r'\frac{3y^{2}-x^{2}}{9y^{3}}', (3*y**2 - x**2)/(9*y**3)), O(r'\frac{-3y^{2}-x^{2}}{9y^{3}}', (-3*y**2 - x**2)/(9*y**3))],
  r"$y'=-\dfrac{x}{3y}$ ، و $y''=-\dfrac{3y-3xy'}{9y^2}=\dfrac{-3y^2-x^2}{9y^3}$",
  truth=lambda: idiff(x**2 + 3*y**2 - 7, y, x, 2), tag='المشتقة الثانية بالاشتقاق الضمني'),
# ================================================================== page 5
MQ(18, U3[5], 'hard',
  r"يُسحَب قارب نحو رصيف بحبل يمرّ على بكرة ترتفع $2\ \text{m}$ عن موضع ربط الحبل بمقدّمة القارب (الشكل)، والبكرة تسحب الحبل بسرعة $\frac{3}{4}\ \text{m/min}$. إذا كان $x$ البُعد الأفقي بالأمتار بين مقدّمة القارب والبكرة، فإنّ $\dfrac{dx}{dt}$ عندما $x=15$ لأقرب جزء من مئة هو:",
  [D('-0.76', 'm/min'), D('0.76', 'm/min'), D('-0.74', 'm/min'), D('0.74', 'm/min')],
  r"$r^2=x^2+4$ ، و $\dfrac{dx}{dt}=\dfrac rx\cdot\dfrac{dr}{dt}=\dfrac{\sqrt{229}}{15}\left(-\dfrac34\right)\approx-0.76$",
  truth=lambda: R(str(round(float(-R(3, 4)*sqrt(15**2 + 2**2)/15), 2))), figure=figure('m27jq18', fig18, 4.6, 2.1), tag='معدلات مرتبطة: نظرية فيثاغورس'),
MQ(19, U4[1], 'easy',
  r"إذا كان: $z=8+\sqrt{-17}$ ، فإنّ $|z|$ يساوي:",
  [O(r'\sqrt{98}', sqrt(98)), O('9', 9), O('5', 5), O(r'\sqrt{47}', sqrt(47))],
  r"$z=8+\sqrt{17}\,i$ ، و $|z|=\sqrt{64+17}=\sqrt{81}=9$",
  truth=Abs(8 + sqrt(-17)), lead=r"❖ ملحوظة: في الفقرات من 19 إلى 25، $i=\sqrt{-1}$.", tag='المقياس والعمليات', group=1),
MQ(20, U4[1], 'easy',
  r"إذا كان: $x^{2}+i(x-2y)=9+i$ ، حيث $x$ و $y$ عددان حقيقيان و $x>0$ ، فإنّ قيمة $y$ هي:",
  [O('1', 1), O('-1', -1), O('2', 2), O('-2', -2)],
  r"$x^2=9 \Rightarrow x=3$ ، و $3-2y=1 \Rightarrow y=1$",
  truth=lambda: [s_[y] for s_ in solve([x**2 - 9, x - 2*y - 1], [x, y], dict=True) if s_[x] > 0][0], tag='تساوي عددين مركبين'),
MQ(21, U4[2], 'easy',
  r"إذا كان: $z=" + trig('2', r'\frac{\pi}{3}') + r"$ ، و $w=" + trig('3', r'-\frac{\pi}{6}') + r"$ ، فإنّ $zw$ يساوي:",
  [O(trig('6', r'-\frac{\pi}{6}'), pol(6, -P/6)), O(trig('6', r'\frac{\pi}{6}'), pol(6, P/6)), O(trig('6', r'-\frac{\pi}{2}'), pol(6, -P/2)),
   O(trig('6', r'\frac{\pi}{2}'), pol(6, P/2))],
  r"المقياس $2\times3=6$ ، والسعة $\frac{\pi}{3}+\left(-\frac{\pi}{6}\right)=\frac{\pi}{6}$",
  truth=pol(2, P/3)*pol(3, -P/6), tag='الضرب والقسمة بالصورة المثلثية'),
# ================================================================== page 6
MQ(22, U4[2], 'easy',
  r"العددان المركّبان $z$ و $w$ يحقّقان: $z+w=-6i$ و $w-z=6-8i$. العدد $w$ هو:",
  [O('-3+7i', -3 + 7*I), O('3-7i', 3 - 7*I), O('3-i', 3 - I), O('-3+i', -3 + I)],
  r"بجمع المعادلتين: $2w=6-14i \Rightarrow w=3-7i$",
  truth=lambda: solve([ZJ + WJ + 6*I, WJ - ZJ - 6 + 8*I], [ZJ, WJ])[WJ], tag='نظام معادلتين خطيتين في عددين مركبين'),
MQ(23, U4[2], 'medium',
  F(r"إذا كان $i\sqrt{2}$ جذرًا للمعادلة $«0»=0$ ، فإنّ قيمة الثابت $k$ هي:", (r'x^{3}-x^{2}+kx-2', x**3 - x**2 + k*x - 2)),
  [O('-1', -1), O('-2', -2), O('1', 1), O('2', 2)],
  r"$(i\sqrt2)^3-(i\sqrt2)^2+k\,i\sqrt2-2=\left(-2\sqrt2+k\sqrt2\right)i=0 \Rightarrow k=2$",
  truth=lambda: solve(expand((x**3 - x**2 + k*x - 2).subs(x, I*sqrt(2))), k)[0], tag='التعويض بجذر تخيلي لإيجاد معامل'),
MQ(24, U4[3], 'easy',
  r"العدد المركّب الذي يقع على المحلّين الهندسيين $|z|=5$ و $\text{Arg}(z)=-\frac{\pi}{2}$ معًا هو:",
  [O(r'-i\sqrt{5}', -I*sqrt(5)), O(r'i\sqrt{5}', I*sqrt(5)), O('-5i', -5*I), O('5i', 5*I)],
  r"على الجزء السالب من المحور التخيلي، وبُعده عن الأصل $5$ ، فهو $-5i$",
  truth=pol(5, -P/2), tag='تقاطع محلين هندسيين'),
MIQ(25, U4[3], 'medium',
  r"المنطقة المظلّلة في الشكل هي المحلّ الهندسي للمتباينة:",
  [argopt(r'-\frac{\pi}{4}', 'z+2', '<', r'\frac{\pi}{4}', sector(-2 + 0j, -math.pi/4, math.pi/4, hi_open=True)),
   argopt(r'-\frac{3\pi}{4}', 'z+2', '<', r'-\frac{\pi}{4}', R25J),
   argopt(r'-\frac{\pi}{4}', 'z+2i', '<', r'\frac{\pi}{4}', sector(-2j, -math.pi/4, math.pi/4, hi_open=True)),
   argopt(r'-\frac{3\pi}{4}', 'z+2i', r'\le ', r'-\frac{\pi}{4}', sector(-2j, LO25, HI25))],
  r"رأس الزاوية $-2$ ، فالمقدار $z+2$ ؛ الشعاع الأيسر ($-\frac{3\pi}{4}$) متصل، والأيمن ($-\frac{\pi}{4}$) متقطّع",
  truth=region_truth(R25J, PR25J, 5), figure=figure('m27jq25', fig25, 3.9, 2.9), tag='منطقة في المستوى المركب من الشكل'),
MQ(26, U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sec 2x', sec(2*x))),
  [A(r'-\frac{1}{2}\ln\left|\sec 2x+\tan 2x\right|+C', -log(sec(2*x) + tan(2*x))/2), A(r'-2\ln\left|\sec 2x+\tan 2x\right|+C', -2*log(sec(2*x) + tan(2*x))),
   A(r'2\ln\left|\sec 2x+\tan 2x\right|+C', 2*log(sec(2*x) + tan(2*x))), A(r'\frac{1}{2}\ln\left|\sec 2x+\tan 2x\right|+C', log(sec(2*x) + tan(2*x))/2)],
  r"$\displaystyle\int\sec u\,du=\ln|\sec u+\tan u|+C$ ، مع $u=2x$ و $dx=\frac{du}{2}$",
  truth=sec(2*x), tag='التكامل بالتعويض: اقترانات مثلثية'),
# ================================================================== page 7
MQ(27, U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sin 2x\csc x', sin(2*x)*csc(x))),
  [A(r'2\sin x+C', 2*sin(x)), A(r'-2\sin x+C', -2*sin(x)), A(r'2\cos x+C', 2*cos(x)), A(r'-2\cos x+C', -2*cos(x))],
  r"$\sin2x\csc x=\dfrac{2\sin x\cos x}{\sin x}=2\cos x$ ، وتكامله $2\sin x+C$",
  truth=sin(2*x)*csc(x), tag='تكامل باستعمال متطابقات ضعف الزاوية'),
MQ(28, U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{\ln a}\left(«0»\right)dx=\frac{15}{4}$ ، حيث $a>0$ ، فإنّ قيمة $a$ هي:", (r'e^{x}+e^{-x}', exp(x) + exp(-x))),
  [O(r'\frac{1}{2}', R(1, 2)), O(r'\frac{1}{4}', R(1, 4)), O('4', 4), O('2', 2)],
  r"$\left[e^x-e^{-x}\right]_0^{\ln a}=a-\dfrac1a=\dfrac{15}{4} \Rightarrow 4a^2-15a-4=0 \Rightarrow a=4$",
  truth=lambda: [s_ for s_ in solve(4*ajp**2 - 15*ajp - 4, ajp) if same(integrate(exp(x) + exp(-x), (x, 0, log(s_))), R(15, 4))][0],
  tag='التكامل المحدود: إيجاد ثابت'),
MQ(29, U5[1], 'medium',
  F(r"جُسيم يتحرّك في مسار مستقيم بسرعة $v(t)=«0»$ بالمتر لكل ثانية، حيث $t$ الزمن بالثواني. إزاحته بالأمتار في الفترة $[0,\,4]$ هي:", (r'\frac{-t}{2+t^{2}}', -t/(2 + t**2))),
  [O(r'\frac{\ln 18}{2}', log(18)/2), O(r'-\frac{\ln 18}{2}', -log(18)/2), O(r'\frac{\ln 9}{2}', log(9)/2), O(r'-\frac{\ln 9}{2}', -log(9)/2)],
  r"$-\frac12\left[\ln(2+t^2)\right]_0^4=-\frac12(\ln18-\ln2)=-\dfrac{\ln9}{2}$",
  truth=lambda: integrate(-t/(2 + t**2), (t, 0, 4)), tag='الحركة: الإزاحة من السرعة'),
MQ(30, U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\left(x+\frac{1}{x^{2}}\right)^{2}', (x + 1/x**2)**2)),
  [A(r'\frac{x^{3}}{3}+2\ln|x|+\frac{1}{3x^{3}}+C', x**3/3 + 2*log(x) + 1/(3*x**3)), A(r'\frac{x^{3}}{3}+2\ln|x|-\frac{1}{3x^{3}}+C', x**3/3 + 2*log(x) - 1/(3*x**3)),
   A(r'\frac{x^{3}}{3}+\ln|x|-\frac{1}{3x^{3}}+C', x**3/3 + log(x) - 1/(3*x**3)), A(r'\frac{x^{3}}{3}+\ln|x|+\frac{1}{3x^{3}}+C', x**3/3 + log(x) + 1/(3*x**3))],
  r"$\left(x+\frac{1}{x^2}\right)^2=x^2+\dfrac2x+x^{-4}$ ، وتكامله $\dfrac{x^3}{3}+2\ln|x|-\dfrac{1}{3x^3}+C$",
  truth=(x + 1/x**2)**2, tag='التكامل بعد التبسيط'),
# ================================================================== page 8
MQ(31, U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{1}{2-\sqrt{x}}', 1/(2 - sqrt(x)))),
  [A(r'-2\sqrt{x}+4\ln\left|2-\sqrt{x}\right|+C', -2*sqrt(x) + 4*log(2 - sqrt(x))), A(r'-2\sqrt{x}-4\ln\left|2-\sqrt{x}\right|+C', -2*sqrt(x) - 4*log(2 - sqrt(x))),
   A(r'2\sqrt{x}-4\ln\left|2-\sqrt{x}\right|+C', 2*sqrt(x) - 4*log(2 - sqrt(x))), A(r'2\sqrt{x}+4\ln\left|2-\sqrt{x}\right|+C', 2*sqrt(x) + 4*log(2 - sqrt(x)))],
  r"$u=\sqrt x$: $\displaystyle\int\frac{2u}{2-u}\,du=\int\left(-2+\frac{4}{2-u}\right)du=-2u-4\ln|2-u|+C$",
  truth=1/(2 - sqrt(x)), tag='التكامل بالتعويض: جذور'),
MQ(32, U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\csc x\cot x\sqrt{1+\csc x}', csc(x)*cot(x)*sqrt(1 + csc(x)))),
  [A(r'-\frac{2}{3}\sqrt[3]{1+\csc x}+C', -R(2, 3)*(1 + csc(x))**R(1, 3)), A(r'\frac{2}{3}\sqrt[3]{1+\csc x}+C', R(2, 3)*(1 + csc(x))**R(1, 3)),
   A(r'-\frac{2}{3}\sqrt{(1+\csc x)^{3}}+C', -R(2, 3)*(1 + csc(x))**R(3, 2)), A(r'\frac{2}{3}\sqrt{(1+\csc x)^{3}}+C', R(2, 3)*(1 + csc(x))**R(3, 2))],
  r"$u=1+\csc x$ ، $du=-\csc x\cot x\,dx$: $-\displaystyle\int\sqrt u\,du=-\frac23u^{3/2}+C$",
  truth=csc(x)*cot(x)*sqrt(1 + csc(x)), tag='التكامل بالتعويض: اقترانات مثلثية'),
MQ(33, U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4-x}{(x-2)^{2}}', (4 - x)/(x - 2)**2)),
  [A(r'-\ln|x-2|-\frac{2}{x-2}+C', -log(x - 2) - 2/(x - 2)), A(r'-\ln|x-2|+\frac{2}{x-2}+C', -log(x - 2) + 2/(x - 2)),
   A(r'\ln|x-2|-\frac{2}{x-2}+C', log(x - 2) - 2/(x - 2)), A(r'\ln|x-2|+\frac{2}{x-2}+C', log(x - 2) + 2/(x - 2))],
  r"$\dfrac{4-x}{(x-2)^2}=\dfrac{-1}{x-2}+\dfrac{2}{(x-2)^2}$ ، والتكامل: $-\ln|x-2|-\dfrac{2}{x-2}+C$",
  truth=(4 - x)/(x - 2)**2, tag='التكامل بالكسور الجزئية: عامل مكرر'),
MQ(34, U5[4], 'medium',
  F(r"في الشكل منحنى الاقتران $f(x)=«0»$. مساحة المنطقة المظلّلة بالوحدات المربّعة هي:", (r'x\,2^{x}', x*2**x)),
  [O(r'\frac{2}{\ln 2}+\frac{3}{(\ln 2)^{2}}', 2/log(2) + 3/log(2)**2), O(r'\frac{2}{\ln 2}-\frac{3}{(\ln 2)^{2}}', 2/log(2) - 3/log(2)**2),
   O(r'\frac{2}{\ln 2}+\frac{1}{(\ln 2)^{2}}', 2/log(2) + 1/log(2)**2), O(r'\frac{2}{\ln 2}-\frac{1}{(\ln 2)^{2}}', 2/log(2) - 1/log(2)**2)],
  r"$\displaystyle\int_0^1x2^x\,dx=\left[\frac{x2^x}{\ln2}-\frac{2^x}{(\ln2)^2}\right]_0^1=\frac{2}{\ln2}-\frac{1}{(\ln2)^2}$",
  truth=lambda: integrate(x*2**x, (x, 0, 1)), figure=figure('m27jq34', fig34, 3.2, 3.2), tag='التكامل المحدود بالأجزاء'),
# ================================================================== page 9
MQ(35, U5[1], 'medium',
  r"منحنى السرعة–الزمن الآتي لجسم يتحرّك على المحور $x$ في الفترة $[0,\,7]$ ، وكان الجسم عند $x=2$ لحظة $t=0$. المسافة التي قطعها الجسم في هذه الفترة هي:",
  [O('7', 7, units='m'), O('9', 9, units='m'), O('8', 8, units='m'), O('5', 5, units='m')],
  r"مجموع المساحات بين المنحنى ومحور الزمن: $1+5+1=7$",
  truth=pw_integral(V35, 0, 7, absolute=True), figure=figure('m27jq35', vt_graph(V35, 7, -2, 2), 4.0, 2.8), tag='الحركة من منحنى السرعة–الزمن'),
MQ(36, U5[5], 'hard',
  r"في الشكل الدائرة $x^{2}+y^{2}=25$ والمستقيم $l$. إذا دارت المنطقة المظلّلة حول المحور $x$ ، فإنّ حجم المجسّم الناتج بالوحدات المكعّبة هو:",
  [O(r'64\pi', 64*pi), O(r'128\pi', 128*pi), O(r'\frac{256\pi}{3}', 256*pi/3), O(r'\frac{512\pi}{3}', 512*pi/3)],
  r"$V=\pi\displaystyle\int_{-4}^{4}\left((25-x^2)-9\right)dx=2\pi\left(64-\frac{64}{3}\right)=\dfrac{256\pi}{3}$",
  truth=pi*integrate(25 - x**2 - 9, (x, -4, 4)), figure=figure('m27jq36', fig36, 3.9, 3.7), tag='الحجوم الدورانية من الشكل'),
MIQ(37, U5[6], 'easy',
  F(r"حلّ المعادلة التفاضلية $\dfrac{dy}{dx}=«0»$ هو:", (r'y\tan x', y*tan(x))),
  [O(r'\ln|y|=-\ln|\cos x|+C', log(y) + log(cos(x)) - Symbol('C'), 'rel'), O(r'\ln|y|=\ln|\cos x|+C', log(y) - log(cos(x)) - Symbol('C'), 'rel'),
   O(r'\ln|y|=\ln|\sin x|+C', log(y) - log(sin(x)) - Symbol('C'), 'rel'), O(r'\ln|y|=-\ln|\sin x|+C', log(y) + log(sin(x)) - Symbol('C'), 'rel')],
  r"$\displaystyle\int\frac{dy}{y}=\int\tan x\,dx \Rightarrow \ln|y|=-\ln|\cos x|+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, y*tan(x))), tag='المعادلات التفاضلية: الحل العام'),
MQ(38, U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 1,\,2,\,6+c\rangle$ ، و $\vec{\mathbf{v}}=\langle -2-b,\,-2,\,c\rangle$ ، وكان: $b\vec{\mathbf{u}}=\vec{\mathbf{v}}$ ، فإنّ قيمة $c$ هي:",
  [O('-4', -4), O('-3', -3), O('4', 4), O('3', 3)],
  r"$2b=-2 \Rightarrow b=-1$ ، ثم $-(6+c)=c \Rightarrow c=-3$",
  truth=lambda: solve([bj - (-2 - bj), 2*bj + 2, bj*(6 + cj) - cj], [bj, cj], dict=True)[0][cj], tag='تساوي متجهين وإيجاد ثابت'),
# ================================================================== page 10
MQ(39, U6[1], 'easy',
  r"متّجه الوحدة الذي له اتجاه المتّجه $\vec{\mathbf{v}}=-6\hat{i}+8\hat{k}$ هو:",
  [vec_opt(R(3, 5), 0, -R(4, 5)), vec_opt(R(3, 5), 0, R(4, 5)), vec_opt(-R(3, 5), 0, R(4, 5)), vec_opt(-R(3, 5), 0, -R(4, 5))],
  r"$|\vec{\mathbf{v}}|=\sqrt{36+64}=10$ ، و $\dfrac{1}{10}\langle -6,\,0,\,8\rangle=\left\langle -\frac35,\,0,\,\frac45\right\rangle$",
  truth=T3(V(-6, 0, 8)/V(-6, 0, 8).norm()), tag='متجه الوحدة'),
MQ(40, U6[1], 'hard',
  r"في المثلث $ABC$ الآتي، $E$ منتصف $\overline{AC}$ ، و $AD:DB=1:4$. إذا كان: $\overrightarrow{BC}=\vec{\mathbf{a}}$ و $\overrightarrow{DB}=\vec{\mathbf{b}}$ ، فإنّ $\overrightarrow{AE}$ يساوي:",
  [vopt(va + R(5, 4)*vb), vopt(va + vb/8), vopt(va/2 + R(4, 5)*vb), vopt(va/2 + R(5, 8)*vb)],
  r"$\overrightarrow{AB}=\frac54\vec{\mathbf{b}}$ ، و $\overrightarrow{AC}=\frac54\vec{\mathbf{b}}+\vec{\mathbf{a}}$ ، و $\overrightarrow{AE}=\frac12\overrightarrow{AC}=\frac12\vec{\mathbf{a}}+\frac58\vec{\mathbf{b}}$",
  truth=expand((vb/4 + vb + va)/2),
  figure=figure('m27jq40', poly_fig(P40, [('A', 'D'), ('A', 'C')], [('B', 'C', r'$\vec{\mathbf{a}}$', (-0.05, 0.12)), ('D', 'B', r'$\vec{\mathbf{b}}$', (-0.38, -0.05))],
                                   {'A': (-0.05, -0.32), 'D': (-0.3, -0.12), 'B': (-0.25, 0.08), 'C': (0.1, 0.02), 'E': (0.1, -0.22)}), 3.8, 2.6),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
MIQ(41, U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 2,\,-2,\,6\rangle$ ، و $\vec{\mathbf{v}}=\langle 2,\,3,\,-6\rangle$ ، فإنّ المتّجه الذي يوازي $\vec{\mathbf{u}}+2\vec{\mathbf{v}}$ من الآتية هو:",
  [vec_opt(R(3, 2), -R(1, 4), -R(3, 2)), vec_opt(1, R(1, 4), 0), vec_opt(R(3, 2), 1, -R(3, 2)), vec_opt(3, 1, -3)],
  r"$\vec{\mathbf{u}}+2\vec{\mathbf{v}}=\langle 6,\,4,\,-6\rangle=4\left\langle \frac32,\,1,\,-\frac32\right\rangle$",
  truth=lambda vals: only(vals, lambda o_: par(tuple(U41 + 2*W41), tuple(o_))), tag='تحديد متجه يوازي متجهًا معلومًا'),
MQ(42, U6[2], 'medium',
  r"المستقيم الذي معادلته $\vec{\mathbf{r}}=\langle -3,\,2,\,-8\rangle+t\langle 6,\,4,\,4\rangle$ يقطع المستوى $yz$ في نقطة إحداثيها $y$ يساوي:",
  [O('4', 4), O('2', 2), O('-6', -6), O('0', 0)],
  r"في المستوى $yz$: $x=0 \Rightarrow -3+6t=0 \Rightarrow t=\frac12$ ، إذن $y=2+4\left(\frac12\right)=4$",
  truth=lambda: 2 + 4*solve(-3 + 6*t, t)[0], tag='تقاطع مستقيم مع مستوى إحداثي'),
# ================================================================== page 11
MQ(43, U6[2], 'easy',
  r"النقطة $C(6,\,k,\,-3)$ تقع على المستقيم المارّ بالنقطتين $A(-2,\,3,\,1)$ و $B(6,\,5,\,-3)$. قيمة $k$ هي:",
  [O('3', 3), O('5', 5), O('2', 2), O('4', 4)],
  r"إحداثيا $C$ الأول والثالث هما إحداثيا $B$ نفسهما، فالنقطتان متطابقتان و $k=5$",
  truth=lambda: [s_ for s_ in solve((V(6, kj, -3) - A43).cross(B43 - A43)[0], kj) if (V(6, s_, -3) - A43).cross(B43 - A43) == zeros(3, 1)][0],
  tag='نقطة على مستقيم وإيجاد ثابت'),
MQ(44, U6[3], 'medium',
  r"المستقيم $l_1$ معادلته $\vec{\mathbf{r}}=\langle 3,\,-2,\,1\rangle+t\langle 3,\,0,\,4\rangle$ ، والمستقيم $l_2$ معادلته $\vec{\mathbf{r}}=\langle 1,\,3,\,0\rangle+u\langle 2,\,2,\,-1\rangle$. الزاوية الحادّة بينهما لأقرب عُشر درجة قياسها:",
  [O(r'7.7^{\circ}', R(77, 10), sym=DEG27), O(r'48.2^{\circ}', R(482, 10), sym=DEG27), O(r'87.9^{\circ}', R(879, 10), sym=DEG27), O(r'82.3^{\circ}', R(823, 10), sym=DEG27)],
  r"$\cos\theta=\dfrac{6+0-4}{5\times3}=\dfrac{2}{15} \Rightarrow \theta\approx82.3^{\circ}$",
  truth=lambda: R(str(round(angle_deg(V(3, 0, 4), V(2, 2, -1)), 1))), tag='الزاوية بين مستقيمين'),
MQ(45, U6[3], 'medium',
  r"الزاوية بين المتّجهين $\vec{\mathbf{m}}=\langle v,\,0,\,-1\rangle$ و $\vec{\mathbf{n}}=\langle 1,\,-1,\,0\rangle$ قياسها $60^{\circ}$. القيمة الممكنة للثابت $v$ هي:",
  [O('2', 2), O('-2', -2), O('1', 1), O('-1', -1)],
  r"$\dfrac{v}{\sqrt{v^2+1}\,\sqrt2}=\dfrac12 \Rightarrow v^2=1$ ، و $v>0$ لأنّ الطرف الأيمن موجب، إذن $v=1$",
  truth=lambda: [s_ for s_ in solve(4*vj**2 - 2*(vj**2 + 1), vj) if same(s_/(sqrt(s_**2 + 1)*sqrt(2)), R(1, 2))][0], tag='الزاوية بين متجهين: إيجاد ثابت'),
MQ(46, U7[1], 'medium',
  r"إذا كان: $X\sim B(12,\,p)$ ، وكان: $\text{Var}(X)=3$ ، فإنّ القيمة أو القيم الممكنة للمعامل $p$ هي:",
  [O(r'\frac{2}{25}', S_(R(2, 25)), 'set'), O(r'\frac{1}{4},\ 1', S_(R(1, 4), 1), 'set'), O(r'\frac{1}{2}', S_(R(1, 2)), 'set'),
   O(r'\frac{1}{4},\ \frac{3}{4}', S_(R(1, 4), R(3, 4)), 'set')],
  r"$12p(1-p)=3 \Rightarrow 4p^2-4p+1=0 \Rightarrow (2p-1)^2=0 \Rightarrow p=\dfrac12$",
  truth=lambda: FiniteSet(*solve(12*pj*(1 - pj) - 3, pj)), tag='توزيع ذي الحدين: التوقع والتباين'),
# ================================================================== page 12
MQ(47, U7[1], 'easy',
  r"يكرّر متسابق رمي سهم نحو هدف حتى يصيبه أوّل مرة، واحتمال إصابته في كل رمية $0.6$. احتمال أن يحتاج إلى أكثر من رميتين هو:",
  [D('0.16'), D('0.36'), D('0.64'), D('0.84')],
  r"$P(X>2)=(1-0.6)^2=0.16$",
  truth=1 - geo(R(6, 10), 1) - geo(R(6, 10), 2), tag='التوزيع الهندسي: احتمال «أكبر من»'),
MQ(48, U7[2], 'easy',
  r"أزمنة توصيل الطلبات في شركة تتبع منحنى طبيعيًّا. نسبة الطلبات التي يزيد زمن توصيلها على الوسط بانحرافين معياريين أو أكثر هي (القاعدة التجريبية في الشكل):",
  [O(r'16\%', 16), O(r'0.15\%', R(15, 100)), O(r'2.5\%', R(5, 2)), O(r'34\%', 34)],
  r"يمين $\mu+2\sigma$: $2.35\%+0.15\%=2.5\%$",
  truth=R(235, 100) + R(15, 100), figure=figure('m27jq48', emp_fig, 5.2, 2.5), tag='التوزيع الطبيعي: القاعدة التجريبية'),
MQ(49, U7[2], 'medium',
  r"علامات المتقدّمين لاختبار دولي في الرياضيات، علامته العظمى $100$ ، تتبع التوزيع الطبيعي $X\sim N(70,\,36)$. إذا اختير أحدهم عشوائيًّا، فإنّ احتمال أن تكون علامته بين $67$ و $79$ هو:",
  [D('0.2417'), D('0.4332'), D('0.1915'), D('0.6247')],
  r"$P(-0.5<Z<1.5)=0.9332-(1-0.6915)=0.6247$",
  truth=r4(Ph(R(79 - 70, 6)) - Ph(R(67 - 70, 6))), lead=ztable_lead([49, 50], *Z27), group=2, tag='التوزيع الطبيعي: حساب احتمال'),
MQ(50, U7[2], 'medium',
  r"إذا كان: $X\sim N(5,\,9)$ ، وكان: $P(X<x)=0.8461$ ، فإنّ قيمة $x$ هي:",
  [D('1.94'), D('8.06'), D('14.18'), D('4.18')],
  r"من الجدول $z=1.02$ ، و $x=5+1.02\times3=8.06$",
  truth=5 + 3*zclosest(R(8461, 10000), Z27), tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
]
assert [q_.id for q_ in ITEMS] == [f'm27jq{i_}' for i_ in range(1, 51)] and sum(ITEMS_PER_PAGE) == 50
