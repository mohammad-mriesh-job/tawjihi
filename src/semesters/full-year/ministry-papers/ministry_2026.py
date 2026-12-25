"""The original ministry paper of 2 July 2026 (الثاني عشر الأكاديمي, subject 105, model 1): its 50 items in the ministry's
wording, order and option order, transcribed from semester-1/previous-ministry/2026-summer-items-01-25.pdf (pages 1-6) and
semester-2/previous-ministry/2026-summer-items-26-50.pdf (pages 6-12). The figures are redrawn from the scan.
No model answer came with the paper in the ministry archive: KEY is ours, and every item is verified by qb.verify."""
import cmath
import math
from s1_helpers import *
from s2_helpers import U5, U6, U7, A, V, T3, Ph, ztable_lead, binom, geo, r4, ode_ok, vec_opt
from u5_helpers import ode_gen_ok
from u6_helpers import iso_box, poly_fig, plane_pts, va, vb
from u7_helpers import zclosest
from fy_helpers import named_line, vol_fig

KEY = 'dcbbacddca' 'ddcbabadba' 'cbadcbdabc' 'bdaccbdadd' 'bcacbbddca'      # items 1-50
ITEMS_PER_PAGE = [3, 5, 5, 4, 5, 4, 4, 4, 4, 4, 4, 4]                       # the ministry's 12 pages


def put(q_, n_, group=None):
    """Turn an item written with its options in the printed order a, b, c, d into the framework's order (the correct one
    first); `place` is the printed position of the correct option."""
    i_ = 'abcd'.index(KEY[n_ - 1])
    q_.opts = [q_.opts[i_]] + q_.opts[:i_] + q_.opts[i_ + 1:]
    q_.place, q_.group = i_, group
    return q_


def MQ(n_, lesson, diff_, text, opts, solution, group=None, **kw):
    return put(Q(f'm26q{n_}', lesson, diff_, text, opts, solution, **kw), n_, group)


def MIQ(n_, lesson, diff_, text, opts, solution, group=None, **kw):
    return put(IndexQ(f'm26q{n_}', lesson, diff_, text, opts, solution, **kw), n_, group)


# ------------------------------------------------------------------ figures
F14 = [(R(4, 5), R(2, 5)), (2, 4), (R(28, 5), R(2, 5))]                 # item 14: f through (1, 1), (2, 4), (4, 2)
G14 = [(R(1, 10), R(49, 10)), (3, 2), (R(13, 2), R(11, 2))]             # g through (1, 4), (3, 2), (5, 4)


def fig14(fig, ax):
    axes_style(ax, (-2, 8), (-3, 7), grid=True)
    ax.set_aspect('equal')
    ax.set_xticks(range(-2, 9)); ax.set_yticks(range(-3, 8))
    ax.set_xticklabels([str(v_) if 1 <= v_ <= 7 else '' for v_ in range(-2, 9)])
    ax.set_yticklabels([str(v_) if 1 <= v_ <= 6 else '' for v_ in range(-3, 8)])
    ax.tick_params(labelsize=9)
    ax.text(-0.3, -0.25, '$0$', ha='right', va='top', fontsize=10)
    for pts, col, lab, pos in ((F14, '#1f5fbf', 'f(x)', (5.25, 1.35)), (G14, '#d04a1a', 'g(x)', (6.05, 4.35))):
        q_ = [(float(a_), float(b_)) for a_, b_ in pts]
        ax.plot(*zip(*q_), color=col, lw=2)
        for tail, tip in ((q_[1], q_[0]), (q_[1], q_[2])):
            ax.annotate('', xy=tip, xytext=(tip[0] + 0.12*(tail[0] - tip[0]), tip[1] + 0.12*(tail[1] - tip[1])),
                        arrowprops=dict(arrowstyle='-|>', color=col, lw=1.8))
        ax.text(*pos, f'${lab}$', color=col, fontsize=12)


def fig18(fig, ax):
    from matplotlib.patches import Arc, Ellipse
    ax.set_aspect('equal'); ax.axis('off')
    W, H, e_ = 4, 5.4, 1.2
    for x_ in (-W/2, W/2):
        ax.plot([x_, x_], [0, H], color='#333333', lw=1.6)
    ax.add_patch(Ellipse((0, H), W, e_, fill=False, color='#333333', lw=1.5))
    ax.add_patch(Arc((0, 0), W, e_, theta1=180, theta2=360, color='#333333', lw=1.5))
    ax.add_patch(Arc((0, 0), W, e_, theta1=0, theta2=180, color='#333333', lw=1.2, ls='--'))
    ax.annotate('', (W/2 + 0.6, 0), (W/2 + 0.6, H), arrowprops=dict(arrowstyle='|-|,widthA=0.25,widthB=0.25', color='#333333', lw=1.1))
    ax.text(W/2 + 0.6, H/2, r'$10\ \mathrm{m}$', fontsize=11, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=2))
    ax.annotate('', (-W/2, -1.15), (W/2, -1.15), arrowprops=dict(arrowstyle='|-|,widthA=0.25,widthB=0.25', color='#333333', lw=1.1))
    ax.text(0, -1.15, r'$4\ \mathrm{m}$', fontsize=11, ha='center', va='center', bbox=dict(fc='white', ec='none', pad=2))
    ax.set_xlim(-W/2 - 0.5, W/2 + 1.7); ax.set_ylim(-1.7, H + 0.9)


V25 = -1 + 0j                                                           # item 25: vertex of the wedge
R25 = both(disk(0j, 3), sector(V25, -math.pi/4, math.pi/2, lo_open=True))
PR25 = [('arc', 0j, 3, False, (0.0, 2*math.pi)), ('seg', V25, V25 + 3.9j, False),
        ('seg', V25, V25 + 4.5*cmath.exp(-1j*math.pi/4), True), ('open', V25)]


def rays25(c_, lo_, strict):
    return both(disk(0j, 3), sector(c_, lo_, math.pi/2, lo_open=strict))


# item 44: drawn as in the paper (the sides of UXWV measured on the scan); Y and Z follow from the vectors of the stem
P44 = plane_pts((0, 0), (-0.145, -0.71), (0.5325, 0.103), {'U': 0, 'X': 8*vb, 'V': 3*va, 'W': 3*va + 8*vb, 'Y': (3*va + 8*vb)/2,
                                                          'Z': (3*va + 8*vb)/2 + 4*vb + R(7, 2)*va})

# ------------------------------------------------------------------ helpers of single items
ap26 = Symbol('a', positive=True)
al26 = Symbol('alpha', real=True)
pp26 = Symbol('pp', positive=True)
CB26 = -(-x)**R(1, 3)                                                   # item 10: the real cube root for x < 0
A26, B26 = V(3, 4, -2), V(7, -5, 3)                                     # items 39-40
Z26 = (0, R(6, 10), R(64, 100), R(7, 10), R(205, 100), R(206, 100))     # the printed table of items 48-50
MN26, PN26 = V(2, 3, 1), V(-1, 9, -3)                                   # item 43
BA26, BC26 = V(4, -2, -4), V(10, -2, 11)                                # item 45


def half_pt(x_, y_, z_, tex):
    return O(tex, Tuple(x_, y_, z_), 'tuple')


ITEMS = [
# ================================================================== page 1
MQ(1, U1[1], 'easy',
  r"إذا كان $x=-1$ حلًّا للمعادلة: $x^{3}+3x^{2}=13x+15$ ، فإنّ لها حلَّين آخرين هما:",
  [O(st('3', '5'), S_(3, 5), 'set'), O(st('-3', '-5'), S_(-3, -5), 'set'), O(st('-3', '5'), S_(-3, 5), 'set'), O(st('3', '-5'), S_(3, -5), 'set')],
  r"$x^3+3x^2-13x-15=(x+1)(x^2+2x-15)=(x+1)(x+5)(x-3)$" "\n" r"الحلّان الآخران: $x=3,\ x=-5$",
  truth=lambda: other_roots(x**3 + 3*x**2 - 13*x - 15, -1), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
MQ(2, U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{6x+7}{(x+1)^{2}}', (6*x + 7)/(x + 1)**2)),
  [O(r'\frac{1}{x+1}+\frac{x+6}{(x+1)^{2}}', 1/(x + 1) + (x + 6)/(x + 1)**2), O(r'\frac{1}{x+1}+\frac{6}{(x+1)^{2}}', 1/(x + 1) + 6/(x + 1)**2),
   O(r'\frac{6}{x+1}+\frac{1}{(x+1)^{2}}', 6/(x + 1) + 1/(x + 1)**2), O(r'\frac{1}{x+1}-\frac{x+6}{(x+1)^{2}}', 1/(x + 1) - (x + 6)/(x + 1)**2)],
  r"$6x+7=A(x+1)+B$ ، ومنها $B=1$ و $A=6$",
  truth=(6*x + 7)/(x + 1)**2, tag='تجزئة: عامل خطي مكرر'),
MQ(3, U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-1)$ مساويًا لباقي قسمته على $(x+2)$ ، فإنّ قيمة الثابت $p$ هي:", (r'x^{4}+3x^{3}+px-32', x**4 + 3*x**3 + p*x - 32)),
  [O('-12', -12), O('-4', -4), O('4', 4), O('12', 12)],
  r"$f(1)=p-28$ ، $f(-2)=-40-2p$ ، وبالمساواة: $3p=-12 \Rightarrow p=-4$",
  truth=lambda: solve(rem(x**4 + 3*x**3 + p*x - 32, 1) - rem(x**4 + 3*x**3 + p*x - 32, -2), p)[0], tag='نظرية الباقي وإيجاد ثابت'),
# ================================================================== page 2
MQ(4, U2[2], 'medium',
  r"إذا كان $\cos\theta=\frac{2}{3}\ ,\ \frac{3\pi}{2}<\theta<2\pi$ ، فإنّ قيمة $\tan\frac{\theta}{2}$ تساوي:",
  [O(r'\frac{1}{\sqrt{5}}', 1/sqrt(5)), O(r'-\frac{1}{\sqrt{5}}', -1/sqrt(5)), O(r'\sqrt{5}', sqrt(5)), O(r'-\sqrt{5}', -sqrt(5))],
  r"$\frac{3\pi}{4}<\frac{\theta}{2}<\pi$ (الربع الثاني) فالظل سالب: $\tan\frac{\theta}{2}=-\sqrt{\dfrac{1-\frac23}{1+\frac23}}=-\dfrac{1}{\sqrt5}$",
  truth=tan((2*pi - acos(R(2, 3)))/2), tag='نصف الزاوية مع تحديد الربع'),
MQ(5, U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\cos\left(x+\frac{\pi}{6}\right)+\frac{1}{2}\sin x', cos(x + pi/6) + sin(x)/2)),
  [O(r'\frac{\sqrt{3}}{2}\cos x', sqrt(3)/2*cos(x)), O(r'\frac{1}{2}\cos x', cos(x)/2), O(r'\frac{\sqrt{3}}{2}\sin x', sqrt(3)/2*sin(x)), O(r'\frac{1}{2}\sin x', sin(x)/2)],
  r"$\cos\left(x+\frac{\pi}{6}\right)=\frac{\sqrt3}{2}\cos x-\frac12\sin x$ ، وبإضافة $\frac12\sin x$ يبقى $\frac{\sqrt3}{2}\cos x$",
  truth=cos(x + pi/6) + sin(x)/2, tag='تبسيط باستعمال متطابقات المجموع والفرق'),
MQ(6, U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\cos x+\sin x\tan x', cos(x) + sin(x)*tan(x))),
  [O(r'2\cos x', 2*cos(x)), O(r'\csc x', csc(x)), O(r'\sec x', sec(x)), O(r'2\sin x', 2*sin(x))],
  r"$\cos x+\dfrac{\sin^2x}{\cos x}=\dfrac{\cos^2x+\sin^2x}{\cos x}=\dfrac{1}{\cos x}=\sec x$",
  truth=cos(x) + sin(x)*tan(x), tag='المتطابقات الأساسية'),
MQ(7, U2[3], 'easy',
  F(r"حلّ المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هو:", (r'\cos^{2}x-3\cos x-4', cos(x)**2 - 3*cos(x) - 4)),
  [O(r'x=\frac{3\pi}{2}', S_(3*P/2), 'set'), O('x=0', S_(0), 'set'), O(r'x=\frac{\pi}{2}', S_(P/2), 'set'), O(r'x=\pi', S_(P), 'set')],
  r"$(\cos x-4)(\cos x+1)=0$ ، و $\cos x=4$ مرفوض، فيبقى $\cos x=-1 \Rightarrow x=\pi$",
  truth=lambda: FiniteSet(*[r_ for c_ in solve(X**2 - 3*X - 4, X) if abs(c_) <= 1 for r_ in solveset(cos(x) - c_, x, Interval.Ropen(0, 2*pi))]),
  tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
MQ(8, U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $(\pi,\,2\pi)$ هي:", (r'4\sin x+\sqrt{2}\sec x', 4*sin(x) + sqrt(2)*sec(x))),
  [O(st(r'\frac{5\pi}{8}', r'\frac{7\pi}{8}'), S_(5*P/8, 7*P/8), 'set'), O(st(r'\frac{5\pi}{4}', r'\frac{11\pi}{4}'), S_(5*P/4, 11*P/4), 'set'),
   O(st(r'\frac{13\pi}{4}', r'\frac{15\pi}{4}'), S_(13*P/4, 15*P/4), 'set'), O(st(r'\frac{13\pi}{8}', r'\frac{15\pi}{8}'), S_(13*P/8, 15*P/8), 'set')],
  r"نضرب في $\cos x$: $4\sin x\cos x=-\sqrt2 \Rightarrow \sin2x=-\frac{\sqrt2}{2}$" "\n"
  r"$2\pi<2x<4\pi$: $2x=\frac{13\pi}{4},\ \frac{15\pi}{4} \Rightarrow x=\frac{13\pi}{8},\ \frac{15\pi}{8}$",
  truth=lambda: sols(4*sin(x) + sqrt(2)*sec(x), pi, 2*pi, closed_lo=False), tag='معادلة فيها مقلوب نسبة وزاوية مضاعفة'),
# ================================================================== page 3
MQ(9, U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)\times f(x)$ هو:", (r'\sin x+\cos x', sin(x) + cos(x))),
  [O(r'-\sin 2x', -sin(2*x)), O(r'-\cos 2x', -cos(2*x)), O(r'\cos 2x', cos(2*x)), O(r'\sin 2x', sin(2*x))],
  r"$(\cos x-\sin x)(\sin x+\cos x)=\cos^2x-\sin^2x=\cos2x$",
  truth=Dx(sin(x) + cos(x))*(sin(x) + cos(x)), tag='مشتقات الاقترانات المثلثية'),
MQ(10, U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(-1)=2$ ، فإنّ قيمة الثابت $b$ هي:", (r'\sqrt[3]{x}\,(x^{3}+b)', x**R(1, 3)*(x**3 + b))),
  [O('16', 16), O('4', 4), O('9', 9), O('6', 6)],
  r"$f'(x)=\dfrac{1}{3\sqrt[3]{x^2}}(x^3+b)+\sqrt[3]{x}\,(3x^2)$" "\n" r"$f'(-1)=\dfrac{b-1}{3}-3=2 \Rightarrow b=16$",
  truth=lambda: solve(Dx(CB26*(x**3 + b)).subs(x, -1) - 2, b)[0], tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
MQ(11, U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''(x)+2f'(x)$ هي:", (r'e^{2x}+e^{-2x}', exp(2*x) + exp(-2*x))),
  [O(r'-8e^{2x}', -8*exp(2*x)), O(r'-8e^{-2x}', -8*exp(-2*x)), O(r'8e^{-2x}', 8*exp(-2*x)), O(r'8e^{2x}', 8*exp(2*x))],
  r"$f'=2e^{2x}-2e^{-2x}$ ، $f''=4e^{2x}+4e^{-2x}$" "\n" r"$f''+2f'=8e^{2x}$",
  truth=diff(exp(2*x) + exp(-2*x), x, 2) + 2*Dx(exp(2*x) + exp(-2*x)), tag='المشتقات العليا وتراكيبها'),
MQ(12, U3[2], 'medium',
  F(r"إذا أمكن التعبير عن درجة حرارة الجو في أحد أيام الشتاء بالاقتران: $A(t)=«0»$ ، حيث $t$ الزمن بالساعات بعد غروب الشمس، و $A$ درجة الحرارة بالسيلسيوس، فإنّ معدّل تغيّر درجة حرارة الجو عندما $t=2$ هو:",
    (r'\frac{16}{(t+2)^{2}}', 16/(t + 2)**2)),
  [O(r'\frac{1}{2}', R(1, 2), units='°C/h'), O(r'\frac{1}{4}', R(1, 4), units='°C/h'), O(r'-\frac{1}{4}', -R(1, 4), units='°C/h'), O(r'-\frac{1}{2}', -R(1, 2), units='°C/h')],
  r"$A'(t)=\dfrac{-32}{(t+2)^3}$ ، $A'(2)=\dfrac{-32}{64}=-\dfrac12$",
  truth=diff(16/(t + 2)**2, t).subs(t, 2), tag='معدل التغير في سياق حياتي'),
MQ(13, U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(e)$ هي:", (r'\log_{3}(2+\ln x)', log(2 + log(x), 3))),
  [O(r'\frac{e}{\ln 27}', E/log(27)), O(r'\frac{e}{\ln 9}', E/log(9)), O(r'\frac{1}{e\ln 27}', 1/(E*log(27))), O(r'\frac{1}{e\ln 9}', 1/(E*log(9)))],
  r"$f'(x)=\dfrac{1}{x(2+\ln x)\ln3}$ ، $f'(e)=\dfrac{1}{3e\ln3}=\dfrac{1}{e\ln27}$",
  truth=Dx(log(2 + log(x), 3)).subs(x, E), tag='مشتقة اللوغاريتم لأساس غير e'),
# ================================================================== page 4
MQ(14, U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f^{2}(x)-g(x)$ ، فإنّ $h'(1)$ هي:",
  [O('5', 5), O('7', 7), O('-5', -5), O('-7', -7)],
  r"$h'(1)=2f(1)f'(1)-g'(1)=2(1)(3)-(-1)=7$",
  truth=lambda: (lambda fv, fs, gs: 2*fv(1)*fs(1) - gs(1))(*pw(F14), pw(G14)[1]),
  figure=figure('m26q14', fig14, 3.7, 3.7), tag='المشتقة من التمثيل البياني'),
MQ(15, U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلة الوسيطية: $x=«0»\ ,\ y=«1»$ ، حيث: $-\frac{\pi}{2}<t<\frac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ عندما $t=\frac{\pi}{4}$ هو:", (r'2\sec t', 2*sec(t)), (r'\tan t+1', tan(t) + 1)),
  [O(r'\frac{\sqrt{2}}{2}', sqrt(2)/2), O(r'\frac{1}{2}', R(1, 2)), O(r'\sqrt{2}', sqrt(2)), O('2', 2)],
  r"$\dfrac{dy}{dx}=\dfrac{\sec^2t}{2\sec t\tan t}=\dfrac{\sec t}{2\tan t}$ ، وعند $\frac{\pi}{4}$: $\dfrac{\sqrt2}{2}$",
  truth=(diff(tan(t) + 1, t)/diff(2*sec(t), t)).subs(t, pi/4), tag='مشتقة المعادلات الوسيطية'),
MQ(16, U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عندما $y=1$ هو:", (r'4^{x}\ln y', 4**x*log(y)), (r'\frac{x}{y}-1', x/y - 1)),
  [O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{1}{5}', R(1, 5)), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{2}', R(1, 2))],
  r"عند $y=1$ يكون $x=1$ ، وبالاشتقاق الضمني: $4y'=1-y' \Rightarrow y'=\dfrac15$",
  truth=lambda: imp(4**x*log(y) - x/y + 1, (solve((4**x*log(y) - x/y + 1).subs(y, 1), x)[0], 1)), tag='الاشتقاق الضمني عند نقطة'),
MQ(17, U3[4], 'medium',
  F(r"إذا مَثَّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=5$ عند النقطة $(4,\,9)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'\sqrt{x}+\sqrt{y}', sqrt(x) + sqrt(y))),
  [O('15', 15), O('10', 10), O('6', 6), O('3', 3)],
  r"$\dfrac{dy}{dx}=-\dfrac{\sqrt y}{\sqrt x}=-\dfrac32$ ، والمماس: $y-9=-\frac32(x-4)$ ، وعند $x=0$: $y=15$",
  truth=lambda: 9 - 4*imp(sqrt(x) + sqrt(y) - 5, (4, 9)), tag='مماس منحنى علاقة ضمنية'),
# ================================================================== page 5
MQ(18, U3[5], 'medium',
  r"يُبيّن الشكل الآتي خزّانًا أسطوانيًّا ارتفاعه $10\ \text{m}$ ، وطول قُطر قاعدته $4\ \text{m}$. مُلئ الخزّان بالوقود بمعدّل $200\ \text{L/min}$ ، فإنّ معدّل تغيُّر ارتفاع الوقود في الخزّان عند أيّ لحظة هو:",
  [O(r'\frac{50}{\pi}', 50/pi, units='m/min'), O(r'\frac{20}{\pi}', 20/pi, units='m/min'), O(r'\frac{1}{50\pi}', 1/(50*pi), units='m/min'), O(r'\frac{1}{20\pi}', 1/(20*pi), units='m/min')],
  r"$200\ \text{L/min}=0.2\ \text{m}^3\text{/min}$ ، $V=4\pi h$ ، $\dfrac{dh}{dt}=\dfrac{0.2}{4\pi}=\dfrac{1}{20\pi}$",
  truth=R(200, 1000)/(pi*R(4, 2)**2), figure=figure('m26q18', fig18, 2.9, 3.3), tag='معدلات مرتبطة مع تحويل الوحدات'),
MQ(19, U4[1], 'medium',
  F(r"إذا كان: $z=«0»$ ، حيث $b<0$ ، وكان: $|z|=4$ ، فإنّ الصورة المثلثية للعدد المركّب $z$ هي:", (r'2+ib', 2 + I*b)),
  [O(trig('4', r'\frac{2\pi}{3}'), pol(4, 2*P/3)), O(trig('4', r'-\frac{\pi}{3}'), pol(4, -P/3)), O(trig('4', r'-\frac{\pi}{6}'), pol(4, -P/6)), O(trig('4', r'\frac{5\pi}{6}'), pol(4, 5*P/6))],
  r"$4+b^2=16 \Rightarrow b=-2\sqrt3$ ، فالعدد في الربع الرابع و $\text{Arg}(z)=-\frac{\pi}{3}$",
  truth=lambda: 2 + I*[r_ for r_ in solve(4 + X**2 - 16, X) if r_ < 0][0],
  lead=r"❖ ملحوظة: في جميع الفقرات من 19 إلى 25، فإن $\sqrt{-1}=i$ حيثما وردت.", tag='الصورة المثلثية بشروط', group=1),
MQ(20, U4[2], 'medium',
  r"ناتج $z+iw+12$ هو:",
  [O('4+i', 4 + I), O('24+5i', 24 + 5*I), O('24+i', 24 + I), O('4+5i', 4 + 5*I)],
  r"$iw=-2i+10i^2=-10-2i$ ، والمجموع: $(2-10+12)+(3-2)i=4+i$",
  truth=expand(2 + 3*I + I*(-2 + 10*I) + 12), lead=shared(r"إذا كان: $z=2+3i\ ,\ w=-2+10i$", 20, 21), group=2,
  tag='العمليات على الأعداد المركبة (نص مشترك)'),
MQ(21, U4[2], 'easy',
  r"ناتج $zw$ هو:",
  [O('26-14i', 26 - 14*I), O('-34-14i', -34 - 14*I), O('-34+14i', -34 + 14*I), O('26+14i', 26 + 14*I)],
  r"$(2+3i)(-2+10i)=-4+20i-6i+30i^2=-34+14i$",
  truth=expand((2 + 3*I)*(-2 + 10*I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
MQ(22, U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ القيمتين المُمكنتين للثابت $b$ اللّتين تجعلان $z$ عددًا حقيقيًّا هما:", (r'\frac{b+9i}{1+bi}', (b + 9*I)/(1 + b*I))),
  [O(r'\pm 2', S_(2, -2), 'set'), O(r'\pm 3', S_(3, -3), 'set'), O(r'\pm 4', S_(4, -4), 'set'), O(r'\pm 1', S_(1, -1), 'set')],
  r"$(b+9i)(1-bi)=10b+(9-b^2)i$ ، والعدد حقيقي عندما $9-b^2=0 \Rightarrow b=\pm3$",
  truth=lambda: FiniteSet(*solve(im(expand((X + 9*I)*(1 - X*I))), X)), tag='قيمة ثابت تجعل العدد حقيقيًا أو تخيليًا'),
# ================================================================== page 6
MIQ(23, U4[2], 'easy',
  r"المعادلة التربيعية التي أحد جذرَيْها العدد المركّب $(1-2i)$ هي:",
  [T(r'$x^{2}-2x+5=0$', x**2 - 2*x + 5), T(r'$x^{2}+2x+5=0$', x**2 + 2*x + 5), T(r'$x^{2}-5x+2=0$', x**2 - 5*x + 2), T(r'$x^{2}+5x+2=0$', x**2 + 5*x + 2)],
  r"الجذر الآخر $1+2i$ ، والمجموع $2$ ، والضرب $5$: $x^2-2x+5=0$",
  truth=lambda vals: only(vals, lambda v_: expand(v_.subs(x, 1 - 2*I)) == 0), tag='معادلة تربيعية بمعلومية جذر مركب'),
MQ(24, U4[1], 'medium',
  r"إذا كان: $z_1=\sqrt{3}-i\ ,\ z_2=-3-3i$ ، فإنّ قياس الزاوية الصغرى المحصورة بين $z_1$ و $z_2$ هو:",
  [O(r'\frac{3\pi}{4}', 3*P/4), O(r'\frac{\pi}{2}', P/2), O(r'\frac{11\pi}{12}', 11*P/12), O(r'\frac{7\pi}{12}', 7*P/12)],
  r"$\text{Arg}(z_1)=-\frac{\pi}{6}$ ، $\text{Arg}(z_2)=-\frac{3\pi}{4}$ ، والفرق $\frac{7\pi}{12}$",
  truth=smaller_angle(sqrt(3) - I, -3 - 3*I), tag='الزاوية بين عددين مركبين'),
MIQ(25, U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المظلّلة في الشكل الآتي هو:",
  [T(r'$|z|\le3\ ,\ \frac{\pi}{4}\le\text{Arg}(z-1)\le\frac{\pi}{2}$', rays25(1 + 0j, math.pi/4, False)),
   T(r'$|z|\le3\ ,\ -\frac{\pi}{4}\le\text{Arg}(z+1)\le\frac{\pi}{2}$', rays25(V25, -math.pi/4, False)),
   T(r'$|z|\le3\ ,\ -\frac{\pi}{4}<\text{Arg}(z+1)\le\frac{\pi}{2}$', R25),
   T(r'$|z|\le3\ ,\ \frac{\pi}{4}<\text{Arg}(z-1)\le\frac{\pi}{2}$', rays25(1 + 0j, math.pi/4, True))],
  r"الدائرة متصلة: $|z|\le3$ ، والشعاعان من $-1$: السفلي ($-\frac{\pi}{4}$) متقطّع، والرأسي ($\frac{\pi}{2}$) متصل",
  truth=region_truth(R25, PR25, 5), figure=figure('m26q25', fig_region2(R25, PR25, 5), 3.5, 3.5), tag='منطقة في المستوى المركب من الشكل'),
MQ(26, U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cot\frac{1}{2}x', cot(x/2))),
  [A(r'-2\ln\left|\cos\frac{1}{2}x\right|+C', -2*log(cos(x/2))), A(r'2\ln\left|\sin\frac{1}{2}x\right|+C', 2*log(sin(x/2))),
   A(r'-\frac{1}{2}\ln\left|\cos\frac{1}{2}x\right|+C', -log(cos(x/2))/2), A(r'\frac{1}{2}\ln\left|\sin\frac{1}{2}x\right|+C', log(sin(x/2))/2)],
  r"$\cot\frac12x=\dfrac{\cos\frac12x}{\sin\frac12x}$ ، والبسط ضعف مشتقة المقام: $2\ln\left|\sin\frac12x\right|+C$",
  truth=cot(x/2), tag='تكامل الاقترانات المثلثية'),
# ================================================================== page 7
MQ(27, U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2^{2x+2}}{\ln 2}', 2**(2*x + 2)/log(2))),
  [A(r'\frac{2^{2x+2}}{\ln 2}+C', 2**(2*x + 2)/log(2)), A(r'\frac{2^{2x+1}}{\ln 2}+C', 2**(2*x + 1)/log(2)),
   A(r'\frac{2^{2x+2}}{(\ln 2)^{2}}+C', 2**(2*x + 2)/log(2)**2), A(r'\frac{2^{2x+1}}{(\ln 2)^{2}}+C', 2**(2*x + 1)/log(2)**2)],
  r"$\dfrac{1}{\ln2}\cdot\dfrac{2^{2x+2}}{2\ln2}=\dfrac{2^{2x+1}}{(\ln2)^2}+C$",
  truth=2**(2*x + 2)/log(2), tag='تكامل الاقتران الأسي'),
MQ(28, U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{\pi}«0»\,dx=a\pi$ ، فإنّ قيمة الثابت $a$ هي:", (r'\sin^{2}x', sin(x)**2)),
  [O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{4}', R(1, 4)), O(r'-\frac{1}{4}', -R(1, 4))],
  r"$\displaystyle\int_0^{\pi}\frac{1-\cos2x}{2}\,dx=\frac{\pi}{2}$ ، إذن $a=\dfrac12$",
  truth=integrate(sin(x)**2, (x, 0, pi))/pi, tag='تكامل باستعمال تقليص القوة'),
MIQ(29, U5[1], 'medium',
  F(r"يُمثّل الاقتران: $\dfrac{dy}{dx}=«0»$ ميل المماس لمنحنى الاقتران $y$. إذا كان منحنى $y$ يمرّ بالنقطة $(0,\,2)$ ، فإنّ قاعدة الاقتران $y$ هي:", (r'e^{3x}-e^{-x}', exp(3*x) - exp(-x))),
  [O(r'y=\frac{2}{3}e^{3x}-e^{-x}+\frac{1}{3}', 2*exp(3*x)/3 - exp(-x) + R(1, 3), 'eq'), O(r'y=\frac{1}{3}e^{3x}+e^{-x}+\frac{2}{3}', exp(3*x)/3 + exp(-x) + R(2, 3), 'eq'),
   O(r'y=\frac{2}{3}e^{3x}-e^{-x}-\frac{1}{3}', 2*exp(3*x)/3 - exp(-x) - R(1, 3), 'eq'), O(r'y=\frac{1}{3}e^{3x}+e^{-x}-\frac{2}{3}', exp(3*x)/3 + exp(-x) - R(2, 3), 'eq')],
  r"$y=\frac13e^{3x}+e^{-x}+C$ ، و $\frac13+1+C=2 \Rightarrow C=\frac23$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, exp(3*x) - exp(-x), 0, 2)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
MQ(30, U5[1], 'medium',
  F(r"إذا تحرّك جُسيم في مسار مستقيم، وكانت سرعته تُعطى بالاقتران: $v(t)=«0»$ ، حيث $v$ سرعته بالمتر لكلّ ثانية، و $t$ الزمن بالثواني، فإنّ المسافة الكلّية بالأمتار التي قطعها الجُسيم في الفترة $[0,\,2\pi]$ هي:", (r'4\sin t', 4*sin(t))),
  [O('4', 4), O('5', 5), O('16', 16), O('32', 32)],
  r"$\displaystyle\int_0^{\pi}4\sin t\,dt=8$ ، و $\displaystyle\int_{\pi}^{2\pi}4\sin t\,dt=-8$ ، والمسافة $8+8=16$",
  truth=lambda: integrate(4*sin(t), (t, 0, pi)) - integrate(4*sin(t), (t, pi, 2*pi)), tag='الحركة: المسافة الكلية من السرعة'),
# ================================================================== page 8
MQ(31, U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x^{5}\left(1+\frac{1}{x}\right)^{5}', x**5*(1 + 1/x)**5)),
  [A(r'\frac{1}{6}x^{6}+\frac{1}{5}x^{5}+C', x**6/6 + x**5/5), A(r'\frac{1}{6}(x+1)^{6}+C', (x + 1)**6/6),
   A(r'\frac{1}{6}x^{6}-\frac{1}{5}x^{5}+C', x**6/6 - x**5/5), A(r'\frac{1}{5}(x+1)^{5}+C', (x + 1)**5/5)],
  r"$x^5\left(1+\frac1x\right)^5=(x+1)^5$ ، وتكامله $\frac16(x+1)^6+C$",
  truth=x**5*(1 + 1/x)**5, tag='التكامل بالتعويض بعد التبسيط'),
MQ(32, U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin^{2}3x}{\cos^{4}3x}', sin(3*x)**2/cos(3*x)**4)),
  [A(r'3\tan^{3}3x+C', 3*tan(3*x)**3), A(r'3\sec^{3}3x+C', 3*sec(3*x)**3), A(r'\frac{1}{9}\sec^{3}3x+C', sec(3*x)**3/9), A(r'\frac{1}{9}\tan^{3}3x+C', tan(3*x)**3/9)],
  r"$\tan^23x\sec^23x$ ، و $u=\tan3x$: $\dfrac13\displaystyle\int u^2\,du=\frac{u^3}{9}=\frac19\tan^33x+C$",
  truth=sin(3*x)**2/cos(3*x)**4, tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
MQ(33, U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x^{2}+3}{x^{3}+x}', (x**2 + 3)/(x**3 + x))),
  [A(r'3\ln|x|-\ln(x^{2}+1)+C', 3*log(x) - log(x**2 + 1)), A(r'3\ln|x|+\ln(x^{2}+1)+C', 3*log(x) + log(x**2 + 1)),
   A(r'\ln|x|-3\ln(x^{2}+1)+C', log(x) - 3*log(x**2 + 1)), A(r'\ln|x|+3\ln(x^{2}+1)+C', log(x) + 3*log(x**2 + 1))],
  r"$\dfrac{x^2+3}{x(x^2+1)}=\dfrac3x-\dfrac{2x}{x^2+1}$ ، والتكامل: $3\ln|x|-\ln(x^2+1)+C$",
  truth=(x**2 + 3)/(x**3 + x), tag='التكامل بالكسور الجزئية: عامل تربيعي'),
MQ(34, U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sec^{2}\sqrt{x}', sec(sqrt(x))**2)),
  [A(r'2\sqrt{x}\tan\sqrt{x}-2\ln\left|\cos\sqrt{x}\right|+C', 2*sqrt(x)*tan(sqrt(x)) - 2*log(cos(sqrt(x)))),
   A(r'-2\sqrt{x}\tan\sqrt{x}+2\ln\left|\cos\sqrt{x}\right|+C', -2*sqrt(x)*tan(sqrt(x)) + 2*log(cos(sqrt(x)))),
   A(r'2\sqrt{x}\tan\sqrt{x}+2\ln\left|\cos\sqrt{x}\right|+C', 2*sqrt(x)*tan(sqrt(x)) + 2*log(cos(sqrt(x)))),
   A(r'-2\sqrt{x}\tan\sqrt{x}-2\ln\left|\cos\sqrt{x}\right|+C', -2*sqrt(x)*tan(sqrt(x)) - 2*log(cos(sqrt(x))))],
  r"$u=\sqrt x$ ، $dx=2u\,du$: $\displaystyle\int2u\sec^2u\,du=2u\tan u+2\ln|\cos u|+C$",
  truth=sec(sqrt(x))**2, tag='التكامل بالتعويض ثم بالأجزاء'),
# ================================================================== page 9
MQ(35, U5[5], 'easy',
  r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=\frac{4}{x}\ ,\ x\ne0$ والمحور $x$ والمستقيمين: $x=1\ ,\ x=a$ تساوي $12$ وحدة مربّعة، فإنّ قيمة الثابت $a$ ، حيث $a>1$ هي:",
  [O('e', E), O('e^{2}', E**2), O('e^{3}', E**3), O('e^{4}', E**4)],
  r"$\displaystyle\int_1^a\frac4x\,dx=4\ln a=12 \Rightarrow \ln a=3 \Rightarrow a=e^3$",
  truth=lambda: solve(Eq(integrate(4/x, (x, 1, ap26)), 12), ap26)[0], tag='المساحة: إيجاد ثابت'),
MQ(36, U5[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=e^{2}$ ، فإنّ حجم المُجسّم الناتج من دوران المنطقة المُظلّلة حول المحور $x$ بالوحدات المكعّبة هو:", (r'\sqrt{\ln x}', sqrt(log(x)))),
  [O(r'\pi(e^{2}-1)', pi*(E**2 - 1)), O(r'\pi(e^{2}+1)', pi*(E**2 + 1)), O(r'\pi(2e^{2}-1)', pi*(2*E**2 - 1)), O(r'\pi(2e^{2}+1)', pi*(2*E**2 + 1))],
  r"$V=\pi\displaystyle\int_1^{e^2}\ln x\,dx=\pi\left[x\ln x-x\right]_1^{e^2}=\pi(e^2+1)$",
  truth=pi*integrate(log(x), (x, 1, E**2)),
  figure=figure('m26q36', vol_fig(sqrt(log(x)), 1, E**2, 12.2, (-2.0, 14.6), (-5.4, 8.8), r'$x=e^{2}$', (10.6, 2.2)), 3.9, 3.4), tag='الحجوم الدورانية من الشكل'),
MIQ(37, U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ هو:", (r'\frac{1}{\sin^{2}x\cos^{2}y}', 1/(sin(x)**2*cos(y)**2))),
  [O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=\cot x+C', y/2 + sin(2*y)/2 - cot(x) - Symbol('C'), 'rel'), O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=\cot x+C', y/2 + sin(2*y)/4 - cot(x) - Symbol('C'), 'rel'),
   O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=-\cot x+C', y/2 + sin(2*y)/2 + cot(x) - Symbol('C'), 'rel'), O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=-\cot x+C', y/2 + sin(2*y)/4 + cot(x) - Symbol('C'), 'rel')],
  r"$\cos^2y\,dy=\csc^2x\,dx \Rightarrow \frac12y+\frac14\sin2y=-\cot x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, 1/(sin(x)**2*cos(y)**2))), tag='المعادلات التفاضلية: الحل العام'),
MQ(38, U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المتّجه: $\vec{\mathbf{v}}=3\hat{i}-5\hat{j}+2\hat{k}$ ، ويمرّ بالنقطة $A$ التي متّجه موقعها هو: $2\hat{i}-\hat{k}$ ، فإنّ للمستقيم $l$ معادلة متّجهة هي:",
  [named_line('r', (2, 0, -1), (3, -5, 2)), named_line('m', (3, -5, 2), (2, 0, -1)), named_line('n', (0, 2, -1), (3, -5, 2)), named_line('p', (3, -5, 2), (0, 2, -1))],
  r"النقطة $\langle 2,\,0,\,-1\rangle$ ، والاتجاه $\langle 3,\,-5,\,2\rangle$",
  truth=Tuple(Tuple(2, 0, -1), Tuple(3, -5, 2)), tag='معادلة المستقيم في الفضاء'),
# ================================================================== page 10
MQ(39, U6[1], 'easy',
  r"متّجه الموقع للنقطة $D$ هو:",
  [vec_opt(-11, 14, -8), vec_opt(3, 4, -2), vec_opt(-3, -4, 2), vec_opt(11, -14, 8)],
  r"$\overrightarrow{AB}=\langle 4,\,-9,\,5\rangle=D-B \Rightarrow D=\langle 11,\,-14,\,8\rangle$",
  truth=T3(B26 + (B26 - A26)),
  lead=r"❖ إذا كانت: $A(3,\,4,\,-2),\allowbreak\ B(7,\,-5,\,3),\allowbreak\ C(\alpha,\,3,\,-4)$ ، وكانت $D$ نقطة في الفضاء، حيث: $\overrightarrow{AB}=\overrightarrow{BD}$ ، فاعتمد ذلك للإجابة عن الفقرتين (39) و (40) الآتيتين:",
  group=2, tag='المتجهات: نقطة ومتجه موقع (نص مشترك)'),
MQ(40, U6[1], 'medium',
  r"إذا كان: $|\overrightarrow{AC}|=\sqrt{21}$ ، فإنّ قيمة الثابت $\alpha$ ، حيث $\alpha<0$ هي:",
  [O('-19', -19), O('-7', -7), O('-4', -4), O('-1', -1)],
  r"$(\alpha-3)^2+1+4=21 \Rightarrow \alpha-3=\pm4 \Rightarrow \alpha=-1$ (القيمة السالبة)",
  truth=lambda: [r_ for r_ in solve((al26 - 3)**2 + (3 - 4)**2 + (-4 + 2)**2 - 21, al26) if r_ < 0][0], tag='المتجهات: المقدار وإيجاد ثابت (نص مشترك)'),
MQ(41, U6[1], 'medium',
  r"في متوازي المستطيلات الآتي، إذا كانت إحداثيات الرأس $B$ هي: $(3,\,5,\,6)$ ، فإنّ إحداثيات نقطة منتصف $\overline{AF}$ هي:",
  [half_pt(0, R(5, 2), 3, r'\left(0,\,\frac{5}{2},\,3\right)'), half_pt(3, R(5, 2), 3, r'\left(3,\,\frac{5}{2},\,3\right)'),
   half_pt(3, R(5, 2), 0, r'\left(3,\,\frac{5}{2},\,0\right)'), half_pt(3, 0, 3, r'(3,\,0,\,3)')],
  r"$A(3,\,0,\,6)$ ، $F(3,\,5,\,0)$ ، والمنتصف $\left(3,\,\frac52,\,3\right)$",
  truth=T3((V(3, 0, 6) + V(3, 5, 0))/2), figure=figure('m26q41', iso_box(3, 5, 6), 3.5, 3.6), tag='المتجهات من شكل ثلاثي الأبعاد'),
MQ(42, U6[1], 'medium',
  r"إذا كانت $A,\ B,\ C$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{AB}=\langle 3,\,a+1,\,3\rangle$ ، و $\overrightarrow{AC}=\langle 4,\,12,\,4\rangle$ ، فإنّ قيمة $a$ التي تجعل النقاط $A,\ B,\ C$ تقع على استقامة واحدة هي:",
  [O('3', 3), O('10', 10), O('8', 8), O('5', 5)],
  r"$\overrightarrow{AB}=\frac34\overrightarrow{AC} \Rightarrow a+1=\frac34(12)=9 \Rightarrow a=8$",
  truth=lambda: [r_ for r_ in solve(V(3, a + 1, 3).cross(V(4, 12, 4))[0], a) if V(3, r_ + 1, 3).cross(V(4, 12, 4)) == zeros(3, 1)][0], tag='النقاط على استقامة واحدة'),
# ================================================================== page 11
MQ(43, U6[3], 'medium',
  r"إذا كانت $P,\ N,\ M$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{MN}=\langle 2,\,3,\,1\rangle$ ، و $\overrightarrow{PN}=\langle -1,\,9,\,-3\rangle$ ، فإنّ $\overrightarrow{MN}\cdot\overrightarrow{MP}$ يساوي:",
  [O('-8', -8), O('8', 8), O('-22', -22), O('22', 22)],
  r"$\overrightarrow{MP}=\overrightarrow{MN}-\overrightarrow{PN}=\langle 3,\,-6,\,4\rangle$ ، والضرب القياسي: $6-18+4=-8$",
  truth=MN26.dot(MN26 - PN26), tag='الضرب القياسي ومتجهات بين نقاط'),
MQ(44, U6[1], 'hard',
  r"في الشكل الآتي $UXWV$ متوازي أضلاع. إذا كان: $\overrightarrow{UX}=8\vec{\mathbf{b}}$ ، و $\overrightarrow{UV}=3\vec{\mathbf{a}}$ ، وكانت $Y$ نقطة منتصف $\overline{UW}$ ، وكان: $XW:WZ=k:1$ ، وكان: $\overrightarrow{YZ}=4\vec{\mathbf{b}}+\frac{7}{2}\vec{\mathbf{a}}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('3', 3), O(r'\frac{5}{2}', R(5, 2)), O(r'\frac{3}{2}', R(3, 2)), O('2', 2)],
  r"$\overrightarrow{YW}=\frac32\vec{\mathbf{a}}+4\vec{\mathbf{b}}$ ، و $\overrightarrow{WZ}=\overrightarrow{YZ}-\overrightarrow{YW}=2\vec{\mathbf{a}}$ ، و $\overrightarrow{XW}=3\vec{\mathbf{a}}$ ، إذن $k=\frac32$",
  truth=lambda: simplify((3*va)/expand((4*vb + R(7, 2)*va) - (3*va + 8*vb)/2)),
  figure=figure('m26q44', poly_fig(P44, [('X', 'W'), ('W', 'Z'), ('V', 'W'), ('U', 'W')],
                                  [('U', 'X', r'$8\vec{\mathbf{b}}$', (-0.15, 0.22)), ('U', 'V', r'$3\vec{\mathbf{a}}$', (-0.7, -0.05))],
                                  {'U': (-0.32, 0.1), 'X': (0.05, 0.14), 'V': (-0.15, -0.42), 'W': (0.14, -0.28), 'Y': (-0.05, 0.2), 'Z': (0.16, -0.12)}), 4.0, 3.2),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
MQ(45, U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{BA}=\langle 4,\,-2,\,-4\rangle$ ، و $\overrightarrow{BC}=\langle 10,\,-2,\,11\rangle$ ، فإنّ مساحته بالوحدات المُربَّعة تساوي:",
  [O('90', 90), O('45', 45), O('30', 30), O('54', 54)],
  r"$\overrightarrow{BA}\cdot\overrightarrow{BC}=40+4-44=0$ ، فالزاوية $B$ قائمة، والمساحة $\frac12(6)(15)=45$",
  truth=BA26.cross(BC26).norm()/2, tag='مساحة مثلث باستعمال الضرب القياسي'),
MQ(46, U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $\dfrac{P(X=2)}{P(X=5)}=\dfrac{125}{8}$ ، فإنّ التوقّع للمتغيّر العشوائي $X$ هو:",
  [O(r'\frac{3}{5}', R(3, 5)), O(r'\frac{5}{3}', R(5, 3)), O(r'\frac{2}{5}', R(2, 5)), O(r'\frac{5}{2}', R(5, 2))],
  r"$\dfrac{1}{(1-p)^3}=\dfrac{125}{8} \Rightarrow 1-p=\dfrac25 \Rightarrow p=\dfrac35$ ، و $E(X)=\dfrac53$",
  truth=lambda: 1/[s_ for s_ in solve(Eq(geo(pp26, 2)/geo(pp26, 5), R(125, 8)), pp26) if s_.is_real and 0 < s_ < 1][0], tag='التوزيع الهندسي: نسبة احتمالين والتوقع'),
# ================================================================== page 12
MQ(47, U7[1], 'medium',
  r"يختار قسم ضَبْط الجودة في أحد مصانع الأجهزة الإلكترونية عيّنة عشوائية مكوّنة من $7$ رقاقات من كلّ شحنة لفحصها، وتُرفَض الشحنة إذا وُجدت في العيّنة رقاقتان مَعيبتان فأكثر. إذا كانت نسبة الرقاقات المَعيبة لدى أحد المورّدين $10\%$ ، فإنّ احتمال رَفْض الشركة لشحنة المورّد هو تقريبًا:",
  [D('0.5217'), D('0.4783'), D('0.8503'), D('0.1497')],
  r"$P(X\ge2)=1-(0.9)^7-7(0.1)(0.9)^6\approx1-0.4783-0.3720=0.1497$",
  truth=r4(1 - binom(7, R(1, 10), 0) - binom(7, R(1, 10), 1)), tag='توزيع ذي الحدين: احتمال «على الأقل»'),
MQ(48, U7[2], 'medium',
  r"إذا كان: $X\sim N(105,\,225)$ ، فإنّ $P(X<96)$ هو:",
  [D('0.4761'), D('0.5239'), D('0.7257'), D('0.2743')],
  r"$z=\dfrac{96-105}{15}=-0.6$ ، و $P(Z<-0.6)=1-0.7257=0.2743$",
  truth=Ph(R(96 - 105, 15)), lead=ztable_lead([48, 49, 50], *Z26), group=3, tag='التوزيع الطبيعي: حساب احتمال'),
MQ(49, U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P\left(-\frac{k}{16}<Z<\frac{k}{16}\right)=0.516$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [D('9.6'), D('22.9'), D('11.2'), D('10.24')],
  r"$2P\left(Z<\frac{k}{16}\right)-1=0.516 \Rightarrow P\left(Z<\frac{k}{16}\right)=0.758 \Rightarrow \frac{k}{16}=0.7 \Rightarrow k=11.2$",
  truth=lambda: 16*zclosest((1 + R(516, 1000))/2, Z26), tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
MQ(50, U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(3.2,\,\sigma^{2})$ ، على كُتل الأطفال حديثي الولادة (بالكيلوغرام) في أحد المستشفيات. إذا كانت كُتل $2\%$ منهم تزيد على $4\ \text{kg}$ ، فإنّ قيمة الانحراف المعياري لكُتل الأطفال (مُقَرَّبًا إلى أقرب منزلتين عشريتين) هي:",
  [D('0.39', 'kg'), D('2.5', 'kg'), D('0.81', 'kg'), D('2.05', 'kg')],
  r"$P(X<4)=0.98$ ، وأقرب قيمة أقلّ منها في الجدول $0.9798$ عند $z=2.05$ ، إذن $\sigma=\dfrac{0.8}{2.05}\approx0.39$",
  truth=lambda: r4(R(str(round(float(R(8, 10)/zclosest(R(98, 100), Z26)), 2)))), tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
]
assert [q_.id for q_ in ITEMS] == [f'm26q{i_}' for i_ in range(1, 51)] and sum(ITEMS_PER_PAGE) == 50
