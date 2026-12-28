"""Full-year mock paper 41, items 9-18 (unit 3); imported by mock_fy.py. Papers 41 and 42 ask only ideas that no item of the site asked
before them. The comment above each item starts with its [code]: GAP book = the 2008 student book (S1, with the page), GAP ministry = a past
ministry paper (2017-2026, essays included; m + number = a scanned 2017-2020 paper). Numbers and functions are never those of the source."""
import math
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
S41_9 = 6*cos(t)                                     # f41q9: position
F41Q10 = 3*exp(x)                                    # f41q10
Y41_11 = exp(2*x)*cos(x)                             # f41q11
F41Q14 = 3 + log(x)**2                               # f41q14
F41Q15 = sin(P/2*cos(x))**2                          # f41q15
C41_17 = tan(y) - 6*x/(x**2 + 8)                     # f41q17: tan(theta) - 6x/(x^2 + 8), theta written y


def tri_tn41(f_, a_):
    """area of the triangle bounded by the tangent, the normal at x = a_ and the x-axis (f41q10)"""
    h_, m_ = f_.subs(x, a_), Dx(f_).subs(x, a_)
    t_ = solve(h_ + m_*(x - a_), x)[0]
    n_ = solve(h_ - (x - a_)/m_, x)[0]
    return simplify(Abs(t_ - n_)*Abs(h_)/2)


def state41(s_, a_):
    """(sign of the position, sign of the velocity) at t = a_ (f41q9)"""
    return Tuple(sign(simplify(s_.subs(t, a_))), sign(simplify(diff(s_, t).subs(t, a_))))


def coeffs41(y_):
    """(a, b) with y'' = a y' + b y (f41q11)"""
    a_, b_ = symbols('a_ b_')
    e_ = expand(simplify((diff(y_, x, 2) - a_*Dx(y_) - b_*y_)/exp(2*x)))
    s_ = solve([e_.subs(x, 0), e_.subs(x, P/2)], [a_, b_], dict=True)[0]
    assert simplify(e_.subs(s_)) == 0
    return Tuple(s_[a_], s_[b_])


def inner41(g_, k_, u_, cond):
    """f'(u_) when f(g(x)) = k(x) for the x that satisfy cond (f41q13)"""
    vals = [simplify((Dx(k_)/Dx(g_)).subs(x, r_)) for r_ in solve(g_ - u_, x) if cond(r_)]
    assert len(vals) == 1
    return vals[0]


def ladder_rate41(L_, s0, v_):
    """rate of d, d^2 = s^2 + (L/2)^2 - 2 s (L/2) cos 60, when s = s0 and ds/dt = v_ (f41q18)"""
    s_ = symbols('s_', positive=True)
    d_ = sqrt(s_**2 + (L_*cos(P/3))**2 - 2*s_*(L_*cos(P/3))*cos(P/3))
    return simplify(diff(d_, s_).subs(s_, s0)*v_)


def fig_ladder41():
    """f41q18: a fixed ladder of 16 m that makes 60 degrees with the floor, a worker on it at the distance s from its foot A, and the
    distance d from the worker to the foot O of the wall (generic position)."""
    def draw(fig, ax):
        from matplotlib.patches import Rectangle, Arc, Circle
        ax.set_aspect('equal'); ax.axis('off')
        L, sw = 8.0, 3.4
        xa, top = -L*0.5, L*math.sin(math.pi/3)
        ax.add_patch(Rectangle((0, -0.05), 0.45, top + 1.0, fc='#dddddd', ec='#777777', lw=1.2, hatch='///'))
        ax.plot([xa - 1.4, 0], [0, 0], color='#555555', lw=1.8)
        ax.plot([xa, 0], [0, top], color='#8a5a2b', lw=4, solid_capstyle='round')
        wx, wy = xa + sw*0.5, sw*math.sin(math.pi/3)
        ax.plot([wx, 0], [wy, 0], color='#d04a1a', lw=1.5, ls='--')
        ax.add_patch(Circle((wx, wy), 0.17, color='#1f5fbf', zorder=5))
        ax.add_patch(Arc((xa, 0), 1.5, 1.5, theta1=0, theta2=60, color='#333333', lw=1.1))
        ax.text(xa + 0.85, 0.25, r'$60^{\circ}$', fontsize=10)
        ax.text(xa + 0.15, 1.55, r'$s$', fontsize=13, color='#1f5fbf', ha='center')
        ax.text((wx)/2 + 0.2, wy/2 + 0.25, r'$d$', fontsize=13, color='#d04a1a')
        off = (-0.55, 0.32)
        ax.annotate('', (xa + 1.75*off[0], 1.75*off[1]), (1.75*off[0], top + 1.75*off[1]), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(xa/2 - 1.3, top/2 + 0.75, r'$16\ \mathrm{m}$', fontsize=10, ha='right')
        ax.text(0, -0.6, r'$O$', fontsize=12, ha='center'); ax.text(xa, -0.6, r'$A$', fontsize=12, ha='center')
        ax.set_xlim(xa - 1.9, 0.9); ax.set_ylim(-0.95, top + 1.1)
    return draw


DD41 = r'\frac{dy}{dx}'

A41_2 = [
# ---------------- unit 3
# [gap b3.1-1] GAP book: at one instant of a harmonic motion decide BOTH the side of the origin (sign of s) and the direction of motion (sign of
# v), which are independent; S1 p. 78 opening problem and p. 87 example 5. Site before: directions only as intervals of a cubic or a graph.
# Options = sign of s x sign of v
IndexQ('f41q9', U3[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، ويُعطى موقعه بالاقتران: $s(t)=«0»\ ,\ t\ge0$ ، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. أيُّ الآتية صحيحة عندما $t=\frac{5\pi}{4}$ ؟", (r'6\cos t', S41_9)),
  [T("موقع الجُسيم سالب، ويتحرّك في الاتجاه الموجب", (-1, 1)), T("موقع الجُسيم سالب، ويتحرّك في الاتجاه السالب", (-1, -1)),
   T("موقع الجُسيم موجب، ويتحرّك في الاتجاه الموجب", (1, 1)), T("موقع الجُسيم موجب، ويتحرّك في الاتجاه السالب", (1, -1))],
  r"$s\left(\frac{5\pi}{4}\right)=6\cos\frac{5\pi}{4}=-3\sqrt2<0$ ، فالموقع سالب" "\n"
  r"$v(t)=-6\sin t$ ، و $v\left(\frac{5\pi}{4}\right)=-6\left(-\frac{1}{\sqrt2}\right)=3\sqrt2>0$ ، فالحركة في الاتجاه الموجب",
  truth=lambda vals: only(vals, lambda v_: Tuple(*v_) == state41(S41_9, 5*P/4)), tag='الحركة التوافقية: الموقع والاتجاه عند لحظة'),
# [gap m5989-23] GAP ministry: the triangle bounded by the tangent, the normal and the x-axis (a polynomial at a given point in the 2017-2020 paper).
# Site before: a triangle of the tangent with both axes (f39q15). Options = the half x the minus of the normal's slope
Q('f41q10', U3[1], 'medium',
  F(r"مساحة المثلث المحصور بين المماس لمنحنى الاقتران: $f(x)=«0»$ عندما $x=0$ ، والعمودي على المماس عند النقطة نفسها، والمحور $x$ بالوحدات المربّعة هي:", (r'3e^{x}', F41Q10)),
  [O('15', 15), O('30', 30), O('12', 12), O('24', 24)],
  r"$f(0)=3$ ، $f'(0)=3$: المماس $y=3x+3$ يقطع المحور $x$ عند $-1$ ، والعمودي $y=-\frac13x+3$ يقطعه عند $9$" "\n"
  r"القاعدة $9-(-1)=10$ ، والارتفاع $3$ ، والمساحة $\frac12\times10\times3=15$",
  truth=lambda: tri_tn41(F41Q10, 0), tag='مساحة المثلث بين المماس والعمودي'),
# [gap b3.2-2] GAP book: a product satisfies y'' = a y' + b y and BOTH constants are asked; S1 p. 104 ex 27-28. Site before: the combination given and
# its value asked. Options = read as if all terms were on one side, sign of b, (cos x)'' taken as + cos x
Q('f41q11', U3[2], 'hard',
  F(r"إذا كان: $y=«0»$ ، وكان: $\dfrac{d^{2}y}{dx^{2}}=a\dfrac{dy}{dx}+b\,y$ ، حيث $a$ و $b$ ثابتان، فإنّ قيمتَي $a$ و $b$ هما:", (r'e^{2x}\cos x', Y41_11)),
  [O(r'a=4,\ b=-5', Tuple(4, -5), 'pairs'), O(r'a=-4,\ b=5', Tuple(-4, 5), 'pairs'), O(r'a=4,\ b=5', Tuple(4, 5), 'pairs'), O(r'a=4,\ b=-3', Tuple(4, -3), 'pairs')],
  r"$\dfrac{dy}{dx}=2e^{2x}\cos x-e^{2x}\sin x$ ، $\dfrac{d^2y}{dx^2}=3e^{2x}\cos x-4e^{2x}\sin x$" "\n"
  r"مقارنة معاملات $e^{2x}\sin x$: $-4=-a \Rightarrow a=4$ ؛ ومعاملات $e^{2x}\cos x$: $3=2a+b \Rightarrow b=-5$",
  truth=lambda: coeffs41(Y41_11), tag='علاقة بين المشتقة الثانية والأولى والاقتران'),
# [gap m5989-22] GAP ministry: the derivative of f times h' from values, so h'' enters (a 2017-2020 paper). Site before: products and quotients of f
# and g themselves. Options = product of the derivatives, minus as in the quotient rule, h instead of h'
Q('f41q12', U3[2], 'medium',
  r"إذا كان الاقترانان $f$ و $h$ قابلين للاشتقاق مرتين، وكان: $f(2)=3\ ,\ f'(2)=-1\ ,\ h(2)=2\ ,\ h'(2)=4\ ,\ h''(2)=5$ ، فإنّ $(f\cdot h')'(2)$ تساوي:",
  [O('11', 11), O('-5', -5), O('19', 19), O('10', 10)],
  r"$(f\cdot h')'(x)=f'(x)\,h'(x)+f(x)\,h''(x)$" "\n"
  r"$(f\cdot h')'(2)=(-1)(4)+(3)(5)=11$",
  truth=lambda: diff((3 - (x-2))*diff(2 + 4*(x-2) + R(5, 2)*(x-2)**2, x), x).subs(x, 2), tag='مشتقة الضرب: مشتقة أحد العاملين'),
# [gap p1] GAP ministry: f(g(x)) = k(x) with a condition on x: differentiate both sides, find the x that gives the number, asked f' there;
# 2020 #16, 2021s #25, 2022 #9 and #15 and five papers of 2017-2020. Site before: no hit. Options = condition ignored, chain factor lost, x taken as 1
Q('f41q13', U3[3], 'medium',
  r"إذا كان: $f(x^{2}-3)=x^{3}$ ، حيث $x<0$ ، فإنّ $f'(1)$ تساوي:",
  [O('-3', -3), O('3', 3), O('12', 12), O(r'\frac{3}{2}', R(3, 2))],
  r"باشتقاق الطرفين: $f'(x^2-3)\cdot2x=3x^2 \Rightarrow f'(x^2-3)=\frac32x$" "\n"
  r"$x^2-3=1 \Rightarrow x=\pm2$ ، والشرط $x<0$ يعطي $x=-2$ ، إذن $f'(1)=\frac32(-2)=-3$",
  truth=lambda: inner41(x**2-3, x**3, 1, lambda r_: r_ < 0), tag='قاعدة السلسلة: قاعدة تركيب معلومة'),
# [gap b3.3-1] GAP book: the tangent is horizontal, so the normal is the VERTICAL line x = a and has no slope; S1 p. 112 check b.
# Site before: every normal has a finite non-zero slope. Options = tangent or normal x coordinate of the point
Q('f41q14', U3[3], 'medium',
  F(r"معادلة العمودي على المماس لمنحنى الاقتران: $f(x)=«0»\ ,\ x>0$ عندما $x=1$ هي:", (r'3+(\ln x)^{2}', F41Q14)),
  [O(r'x=1', x-1, 'rel'), O(r'y=3', y-3, 'rel'), O(r'x=3', x-3, 'rel'), O(r'y=1', y-1, 'rel')],
  r"$f(1)=3$ ، و $f'(x)=\dfrac{2\ln x}{x} \Rightarrow f'(1)=0$ ، فالمماس أفقي: $y=3$" "\n"
  r"العمودي على مستقيم أفقي هو المستقيم الرأسي المار بالنقطة $(1,\,3)$: $x=1$",
  truth=lambda: x - 1 if Dx(F41Q14).subs(x, 1) == 0 else None, tag='العمودي على مماس أفقي'),
# [gap ES-3.3-a] GAP ministry: a trigonometric function INSIDE a trigonometric function, each layer with its own factor; essays 2023s Q2b and
# 2024s Q2b. Site before: at most one trigonometric layer. Options = minus of (cos x)' x the inner factor pi/2
Q('f41q15', U3[3], 'hard',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{\pi}{3}\right)$ هي:", (r'\sin^{2}\left(\frac{\pi}{2}\cos x\right)', F41Q15)),
  [O(r'-\frac{\sqrt{3}\pi}{4}', -sqrt(3)*P/4), O(r'\frac{\sqrt{3}\pi}{4}', sqrt(3)*P/4), O(r'-\frac{\sqrt{3}}{2}', -sqrt(3)/2), O(r'\frac{\sqrt{3}}{2}', sqrt(3)/2)],
  r"$f'(x)=2\sin\left(\frac{\pi}{2}\cos x\right)\cos\left(\frac{\pi}{2}\cos x\right)\cdot\left(-\frac{\pi}{2}\sin x\right)$" "\n"
  r"عند $x=\frac{\pi}{3}$: $\frac{\pi}{2}\cos\frac{\pi}{3}=\frac{\pi}{4}$ ، إذن $f'\left(\frac{\pi}{3}\right)=2\cdot\frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2}\cdot\left(-\frac{\pi}{2}\cdot\frac{\sqrt3}{2}\right)=-\frac{\sqrt3\pi}{4}$",
  truth=Dx(F41Q15).subs(x, P/3), tag='قاعدة السلسلة: اقتران مثلثي داخل اقتران مثلثي'),
# [gap p3] GAP ministry: x given as a trigonometric function of y, the second derivative written through x and y' (m4231 Q3b x = sin y, 2020 #18
# x = sin 2y, 2021 #26, 2022 essay). Here x = tan y. Site before: `x = tan y`, `x = sin y`: no hit. Options = sign x the second y' forgotten
Q('f41q16', U3[4], 'hard',
  r"إذا كان: $x=\tan y$ ، حيث $-\frac{\pi}{2}<y<\frac{\pi}{2}$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ تساوي:",
  [T(r'$-2x\left(\frac{dy}{dx}\right)^{2}$', -2*x/(1+x**2)**2), T(r'$2x\left(\frac{dy}{dx}\right)^{2}$', 2*x/(1+x**2)**2),
   T(r'$-2x\,\frac{dy}{dx}$', -2*x/(1+x**2)), T(r'$2x\,\frac{dy}{dx}$', 2*x/(1+x**2))],
  r"$1=\sec^2y\cdot\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=\cos^2y$" "\n"
  r"$\dfrac{d^2y}{dx^2}=-2\cos y\sin y\cdot\dfrac{dy}{dx}=-2\tan y\cos^2y\cdot\dfrac{dy}{dx}=-2x\left(\dfrac{dy}{dx}\right)^2$",
  truth=lambda: simplify(idiff(tan(y)-x, y, x, 2).subs(y, atan(x))), tag='المشتقة الثانية لعلاقة مثلثية ضمنية'),
# [gap b3.4-1] GAP book: tan(theta) = a rational function of x: implicit differentiation, quotient rule, then sec^2 = 1 + tan^2 from the relation
# itself; S1 p. 123 opening problem (road sign). Site before: theta always from a right triangle with one constant leg.
# Options = sec^2 forgotten, multiplied instead of divided, quotient rule reversed
Q('f41q17', U3[4], 'hard',
  F(r"يقود سائق سيارته في اتجاه لافتة على طريق سريع. إذا كانت $\theta$ زاوية رؤية السائق للافتة، و $x$ المسافة بينه وبين اللافتة بالأمتار، وكانت العلاقة التي تربط $\theta$ بـ $x$ هي: $\tan\theta=«0»$ ، فإنّ معدّل تغيّر $\theta$ بالنسبة إلى $x$ عندما $x=2$ هو:", (r'\frac{6x}{x^{2}+8}', 6*x/(x**2+8))),
  [O(r'\frac{1}{12}', R(1, 12), units='rad/m'), O(r'\frac{1}{6}', R(1, 6), units='rad/m'),
   O(r'\frac{1}{3}', R(1, 3), units='rad/m'), O(r'-\frac{1}{12}', -R(1, 12), units='rad/m')],
  r"$\sec^2\theta\cdot\dfrac{d\theta}{dx}=\dfrac{6(x^2+8)-6x(2x)}{(x^2+8)^2}$ ، وعند $x=2$: الطرف الأيمن $\dfrac{72-48}{144}=\dfrac{1}{6}$" "\n"
  r"$\tan\theta=\dfrac{12}{12}=1 \Rightarrow \sec^2\theta=2$ ، إذن $\dfrac{d\theta}{dx}=\dfrac{1}{6}\div2=\dfrac{1}{12}\ \text{rad/m}$",
  truth=lambda: imp(C41_17, (2, P/4)), tag='الاشتقاق الضمني: زاوية تتغيّر مع المسافة'),
# [gap m3664-5a] GAP ministry: a FIXED leaning ladder and a man who climbs it; the distance to the foot of the wall by the law of cosines
# (m3664 Q5a: 20 m, at the middle; 2022s essay). Site before: only sliding ladders (u3e2q12, f27q18).
# Options = the 2 of (d^2)' x the middle term -8s forgotten
Q('f41q18', U3[5], 'hard',
  r"يُبيّن الشكل الآتي سُلّمًا ثابتًا طوله $16\ \text{m}$ يستند إلى جدار رأسي، ويصنع زاوية قياسها $60^{\circ}$ مع الأرض الأفقية. إذا صعد عامل على السُلّم بمعدّل $0.35\ \text{m/s}$ ، فإنّ معدّل تغيّر بُعد العامل $d$ عن النقطة $O$ أسفل الجدار، عندما يكون على بُعد $5\ \text{m}$ من طرف السُلّم السفلي $A$ ، هو:",
  [D('0.05', 'm/s'), D('0.1', 'm/s'), D('0.25', 'm/s'), D('0.5', 'm/s')],
  r"$OA=16\cos60^{\circ}=8$ ، وبقانون جيوب التمام: $d^2=s^2+64-2(s)(8)\cos60^{\circ}=s^2-8s+64$ ، وعند $s=5$: $d=\sqrt{49}=7$" "\n"
  r"$2d\dfrac{dd}{dt}=(2s-8)\dfrac{ds}{dt} \Rightarrow \dfrac{dd}{dt}=\dfrac{2(5)-8}{2(7)}\times0.35=0.05\ \text{m/s}$",
  truth=lambda: ladder_rate41(16, 5, R(35, 100)), figure=figure('f41q18', fig_ladder41(), 3.8, 3.6), tag='معدلات مرتبطة: قانون جيوب التمام'),
]
