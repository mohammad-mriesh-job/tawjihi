"""Full-year mock paper 29, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and
names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20 uses, written with a ministry
template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F29Q11 = [(0, 3), (2, 7), (5, 1), (7, 5)]        # f29q11: graph of f; x = 3 lies on the FALLING piece of slope -2, f(3) = 5
S29Q10 = t**3 - 6*t**2 - 15*t + 4                # f29q10: position; v = 3(t - 5)(t + 1), the only instant of rest for t >= 0 is t = 5
C29Q17 = 2*x**2 - x*y + 2*y**2 - 30              # f29q17: the implicit curve (an ellipse turned by 45 deg)


def flat_points29(eq):
    """f29q17: the points of eq = 0 where dy/dx = 0 (numerator of dy/dx zero, denominator not zero)."""
    d_ = together(idiff(eq, y, x))
    num_, den_ = fraction(d_)
    pts_ = solve([eq, num_], [x, y], dict=True)
    return FiniteSet(*[Tuple(p_[x], p_[y]) for p_ in pts_ if den_.subs(p_) != 0])


def fig_shadow29():
    """f29q18: a vertical tower (30 m), the sun's ray over its top, the shadow s on level ground and the elevation angle theta at the
    tip of the shadow; drawn at a generic angle (about 34 deg), not at the answer's pi/6."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Circle
        ax.set_aspect('equal'); ax.axis('off')
        H, th_ = 3.0, math.radians(34)
        S_len = H/math.tan(th_)
        ax.plot([-1.9, S_len + 0.9], [0, 0], color='#555555', lw=1.2)
        for xh_ in np.arange(-1.8, S_len + 0.9, 0.35):
            ax.plot([xh_, xh_ - 0.18], [0, -0.16], color='#999999', lw=0.7)
        ax.plot([0, 0], [0, H], color='#6b4f3a', lw=7, solid_capstyle='butt')
        ax.plot([0, S_len], [0, 0], color='#333333', lw=4.5, solid_capstyle='butt')
        k_ = 1.45
        sx_, sy_ = S_len - k_*S_len, k_*H
        ax.plot([S_len, sx_], [0, sy_], color='#e0a000', lw=1.3, ls='--')
        ax.add_patch(Circle((sx_, sy_), 0.32, color='#f5c518', zorder=4))
        for a_ in np.linspace(0, 2*np.pi, 9)[:-1]:
            ax.plot([sx_ + 0.42*np.cos(a_), sx_ + 0.6*np.cos(a_)], [sy_ + 0.42*np.sin(a_), sy_ + 0.6*np.sin(a_)], color='#f5c518', lw=1.2)
        ax.add_patch(Arc((S_len, 0), 1.5, 1.5, theta1=180 - math.degrees(th_), theta2=180, color='#d04a1a', lw=1.3))
        ax.text(S_len - 1.3, 0.1, r'$\theta$', fontsize=12, color='#d04a1a')
        ax.annotate('', (-0.45, 0), (-0.45, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(-0.6, H/2 - 0.12, r'$30\ \mathrm{m}$', fontsize=10, ha='right')
        ax.annotate('', (0, -0.55), (S_len, -0.55), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(S_len/2, -0.98, r'$s$', fontsize=13, color='#1f5fbf', ha='center')
        ax.set_xlim(-2.6, S_len + 1.0); ax.set_ylim(-1.2, k_*H + 0.75)
    return draw


A29_2 = [
# ---------------- unit 3
# [6f3] 2026r #2: the slope of the normal for a ln x + b/x at x = 1; here the REVERSE question on the same object, the normal slope 1/3 given and the
# coefficient a asked: f'(1) = a - 4 = -3 -> a = 1 (published: 5 ln x + 12/x at 1 (the model), 3 ln x - 6/x at 2, 7 ln x - 3/x at 1 (f3q9), all with the
# slope asked); options = 2x2 grid: the tangent slope taken as the reciprocal of 1/3 or as 1/3 itself x with the sign changed or not (7: slope 3;
# 11/3: slope -1/3; 13/3: slope 1/3)
Q('f29q9', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، حيث $a$ ثابت، وكان ميل العمودي على المماس لمنحنى الاقتران $f(x)$ عندما $x=1$ يساوي $\frac{1}{3}$ ، فإنّ قيمة الثابت $a$ هي:",
    (r'a\ln x+\frac{4}{x}', a*log(x)+4/x)),
  [O('1', 1), O('7', 7), O(r'\frac{11}{3}', R(11, 3)), O(r'\frac{13}{3}', R(13, 3))],
  r"$f'(x)=\dfrac{a}{x}-\dfrac{4}{x^2}$ ، فميل المماس عندما $x=1$: $f'(1)=a-4$" "\n"
  r"ميل العمودي $\dfrac13$ ، إذن ميل المماس $-3$ (مقلوبه بإشارة مخالفة): $a-4=-3 \Rightarrow a=1$",
  truth=lambda: solve(-1/Dx(a*log(x)+4/x).subs(x, 1) - R(1, 3), a)[0], tag='معادلة العمودي على المماس'),
# [n29-10] NEW (not in papers 1-20): the ACCELERATION at the instant of rest; source: WB u3-l1 motion exercises (another question on the
# same object; papers 1-20 ask the instants of rest, v when a = 0, s when a = 0 or v = 0); template 2023 #3 (cubic s(t), v = 0 with integer
# roots): t^3 - 6t^2 - 15t + 4, v = 3(t - 5)(t + 1), only t = 5 is a time; options = the rejected root t = -1 kept (sign) x the factor 3 of v
# lost (a = 2t - 4 from the bracket alone), in m/s^2
Q('f29q10', U3[1], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»$ ، $t\ge0$ موقع جُسيم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. تسارع الجُسيم عندما يكون في حالة سكون لحظي هو:",
    (r't^{3}-6t^{2}-15t+4', S29Q10)),
  [O('18', 18, units='m/s^2'), O('6', 6, units='m/s^2'), O('-18', -18, units='m/s^2'), O('-6', -6, units='m/s^2')],
  r"$v(t)=3t^2-12t-15=3(t-5)(t+1)$ ، و $v(t)=0 \Rightarrow t=5$ (نرفض $t=-1$ لأنّ $t\ge0$)" "\n"
  r"$a(t)=v'(t)=6t-12 \Rightarrow a(5)=30-12=18\ \text{m/s}^2$",
  truth=lambda: diff(S29Q10, t, 2).subs(t, [r_ for r_ in solve(diff(S29Q10, t), t) if r_ >= 0][0]), tag='الحركة: السرعة والتسارع'),
# [7c4] 2024 #4: g = -1/f with f(3), f'(3) read from ONE piecewise-linear graph; here x = 3 lies on a FALLING piece (slope -2) where f(3) = 5
# (published: f(3) = 2, f(1) = 3 (m2q16, slope 2), f(2) = 2; u3e12q5: f(2) = 4 on a falling piece of slope -2; f6q12: f(3) = 2 slope 3; f12q12:
# f(4) = -3 slope 1); options = sign (the minus of -1/f lost) x f^2 vs f in the denominator
Q('f29q11', U3[2], 'medium',
  r"يُمثّل الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كان: $g(x)=\dfrac{-1}{f(x)}$ ، فإنّ $g'(3)$ هي:",
  [O(r'-\frac{2}{25}', -R(2, 25)), O(r'\frac{2}{25}', R(2, 25)), O(r'-\frac{2}{5}', -R(2, 5)), O(r'\frac{2}{5}', R(2, 5))],
  r"$g(x)=-\left(f(x)\right)^{-1} \Rightarrow g'(x)=\dfrac{f'(x)}{(f(x))^2}$" "\n"
  r"من الشكل: $f(3)=5$ ، و $f'(3)=-2$ (ميل القطعة من $(2,7)$ إلى $(5,1)$) ، إذن $g'(3)=\dfrac{-2}{5^2}=-\dfrac{2}{25}$",
  truth=lambda: (lambda fv, fs: fs(3)/fv(3)**2)(*pw(F29Q11)),
  figure=figure('f29q11', fig_one(F29Q11, (0, 7), (0, 7), (3.4, 6.0)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [7h] 2026 #11 and WB u3-l3 #22 (f'' = k^2 f): another question on the same object, the exponent is the UNKNOWN: f = e^(kx) satisfies
# f'' - f' - 6f = 0 -> k^2 - k - 6 = 0 -> k = 3, -2 (published and papers 2, 4, 5, 11, 19: a given f = e^(ax) + e^(-bx) and a combination to
# simplify); options = the sign of each root, as 2026 #1 (the -f' term taken as +k: -3, 2; the constant -6 factored as +6: 3, 2; both: -3, -2)
Q('f29q12', U3[2], 'medium',
  r"إذا كان الاقتران: $f(x)=e^{kx}$ ، حيث $k$ ثابت، يُحقّق المعادلة: $f''(x)-f'(x)-6f(x)=0$ ، فإنّ قيمتَي الثابت $k$ هما:",
  [O(r'3,\ -2', S_(3, -2), 'set'), O(r'-3,\ 2', S_(-3, 2), 'set'), O(r'3,\ 2', S_(3, 2), 'set'), O(r'-3,\ -2', S_(-3, -2), 'set')],
  r"$f'(x)=ke^{kx}$ ، $f''(x)=k^2e^{kx}$ ، فالمعادلة: $e^{kx}\left(k^2-k-6\right)=0$" "\n"
  r"$e^{kx}\ne0 \Rightarrow k^2-k-6=0 \Rightarrow (k-3)(k+2)=0 \Rightarrow k=3$ أو $k=-2$",
  truth=lambda: (lambda kk: FiniteSet(*solve(simplify((diff(exp(kk*x), x, 2)-diff(exp(kk*x), x)-6*exp(kk*x))/exp(kk*x)), kk)))(Symbol('k29')),
  tag='المشتقات العليا وتراكيبها'),
# [8a] 2023 #1 (e^(cbrt x)): f'(x) of e^(root), here the root is in the DENOMINATOR of the exponent, e^(1/sqrt x) = e^(x^(-1/2)), so the
# chain factor is negative (published: cbrt x, the fourth root, cbrt(x^2); f6q14: sqrt(x^3); f12q15: cbrt(x^5)); options = sign of the chain
# factor -1/2 x^(-3/2) x the power -1/2 lowered to -3/2 (x sqrt x below) or left at -1/2 (sqrt x below)
Q('f29q13', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، فإنّ $f'(x)$ هي:", (r'e^{\frac{1}{\sqrt{x}}}', exp(1/sqrt(x)))),
  [O(r'\frac{-e^{\frac{1}{\sqrt{x}}}}{2x\sqrt{x}}', -exp(1/sqrt(x))/(2*x*sqrt(x))), O(r'\frac{e^{\frac{1}{\sqrt{x}}}}{2x\sqrt{x}}', exp(1/sqrt(x))/(2*x*sqrt(x))),
   O(r'\frac{-e^{\frac{1}{\sqrt{x}}}}{2\sqrt{x}}', -exp(1/sqrt(x))/(2*sqrt(x))), O(r'\frac{e^{\frac{1}{\sqrt{x}}}}{2\sqrt{x}}', exp(1/sqrt(x))/(2*sqrt(x)))],
  r"$\dfrac{1}{\sqrt x}=x^{-\frac12}$ ، ومشتقته: $-\frac12x^{-\frac32}=\dfrac{-1}{2x\sqrt x}$" "\n"
  r"$f'(x)=e^{\frac{1}{\sqrt{x}}}\cdot\dfrac{-1}{2x\sqrt x}=\dfrac{-e^{\frac{1}{\sqrt{x}}}}{2x\sqrt{x}}$",
  truth=Dx(exp(1/sqrt(x))), tag='مشتقة الاقتران الأسي'),
# [8h1] 2025 #9: h = root of (c + k f^m) from f(a), f'(a); here a CUBE root of a DIFFERENCE, cbrt(17 - f^2) with f(4) = 3, f'(4) = 2, inside = 8
# (published: cbrt(9 + 2f^2), sqrt(5 + f^3); f6q15: sqrt(1 + 3f^2); f17q15: sqrt(1 + 3f)); options = sign (the minus of -f^2 lost) x the power
# of the root's derivative: 8^(-2/3) = 1/4 or 8^(-1/3) = 1/2
Q('f29q14', U3[3], 'medium',
  r"إذا كان: $h(x)=\sqrt[3]{17-f^{2}(x)}$ ، وكان: $f(4)=3$ ، $f'(4)=2$ ، فإنّ $h'(4)$ هي:",
  [O('-1', -1), O('1', 1), O('-2', -2), O('2', 2)],
  r"$h(x)=\left(17-f^2(x)\right)^{\frac13} \Rightarrow h'(x)=\frac13\left(17-f^2(x)\right)^{-\frac23}\cdot\left(-2f(x)f'(x)\right)$" "\n"
  r"$17-f^2(4)=17-9=8$ ، و $8^{-\frac23}=\frac14$ ، إذن $h'(4)=\frac13\cdot\frac14\cdot(-2)(3)(2)=-1$",
  truth=diff((17-X**2)**R(1, 3), X).subs(X, 3)*2, tag='قاعدة السلسلة من قيم معطاة'),
# [8d1] 2026 #15: x = a csc t, y = b cot t + c with the roles SWAPPED, x = 2 cot t, y = 3 csc t + 1 at pi/3 (dy/dx = (3/2) cos t; published:
# x = 2 csc t, cot t + 3; 3 csc t, cot t - 2; 4 csc t, 2 cot t + 1; 5 csc t, 3 cot t - 1; the sec/tan forms; 1 + 2 tan t, sec t); options =
# dy/dx vs dx/dy x (csc t)' taken as -csc^2 t (dy/dx = 3/2)
Q('f29q15', U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، حيث: $0<t<\pi$ ، فإنّ $\dfrac{dy}{dx}$ عندما $t=\frac{\pi}{3}$ هو:",
    (r'2\cot t', 2*cot(t)), (r'3\csc t+1', 3*csc(t)+1)),
  [O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{4}{3}', R(4, 3)), O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{2}{3}', R(2, 3))],
  r"$\dfrac{dx}{dt}=-2\csc^2t$ ، $\dfrac{dy}{dt}=-3\csc t\cot t$ ، إذن $\dfrac{dy}{dx}=\dfrac{3\cot t}{2\csc t}=\dfrac32\cos t$" "\n"
  r"عند $t=\frac{\pi}{3}$: $\dfrac{dy}{dx}=\dfrac32\cdot\dfrac12=\dfrac34$",
  truth=(diff(3*csc(t)+1, t)/diff(2*cot(t), t)).subs(t, pi/3), tag='مشتقة المعادلات الوسيطية'),
# [l4g] E (expected; WB u3-l4 #14: (x + y)^3 = x^2 + y at (1, 0)), template 2025s #5: slope of the normal to (x + y)^3 = xy + 3 at (2, -1),
# a PRODUCT xy on the right (published: (x + y)^3 = x + 8y at (1, 0); f5q17: (x + y)^2 = 5x^2 - y at (1, 1); f11q17: (x - y)^3 = x - y^2 at
# (2, 1)); options = tangent vs normal x sign, as 2025 #5
Q('f29q16', U3[4], 'medium',
  F(r"ميل العمودي على المماس لمنحنى العلاقة: $«0»=«1»$ عند النقطة $(2,\,-1)$ هو:", (r'(x+y)^{3}', (x+y)**3), (r'xy+3', x*y+3)),
  [O(r'\frac{1}{4}', R(1, 4)), O(r'-\frac{1}{4}', -R(1, 4)), O('-4', -4), O('4', 4)],
  r"$3(x+y)^2\left(1+\dfrac{dy}{dx}\right)=y+x\dfrac{dy}{dx}$ ، وعند $(2,-1)$: $3+3y'=-1+2y' \Rightarrow y'=-4$" "\n"
  r"ميل العمودي: $m=-\dfrac{1}{-4}=\dfrac14$",
  truth=-1/imp((x+y)**3-(x*y+3), (2, -1)), tag='العمودي على المماس لمنحنى علاقة ضمنية'),
# [n29-17] NEW (not in papers 1-10; another form in f14q16): the points of a horizontal tangent of an IMPLICIT curve; source: WB u3-l4 (other questions on the
# curve x^2 + xy + y^2 = 7 of WB #16; papers 1-20 ask horizontal tangents of explicit functions only, f1q11, f20q12, and a point with a given
# slope on an ellipse without an xy term, f5q16); template 2023 #7 / l2c (the points of a horizontal tangent) with 2026 #16 (implicit slope):
# 2x^2 - xy + 2y^2 = 30 (a new curve; published implicit curves: x^2 + xy + y^2 = 7, x^2 - xy + y^2 = 7), y' = (y - 4x)/(4y - x) = 0 -> y = 4x ->
# 30x^2 = 30; options = numerator vs denominator set to 0 (the vertical tangents x = 4y) x (4x)^2 squared right or written 4x^2 (6x^2 = 30)
Q('f29q17', U3[4], 'medium',
  F(r"النقطتان اللتان يكون عندهما لمنحنى العلاقة: $«0»=30$ مماس أفقي هما:", (r'2x^{2}-xy+2y^{2}', 2*x**2-x*y+2*y**2)),
  [O(r'(1,\ 4),\ (-1,\ -4)', S_(Tuple(1, 4), Tuple(-1, -4)), 'tset'),
   O(r'(4,\ 1),\ (-4,\ -1)', S_(Tuple(4, 1), Tuple(-4, -1)), 'tset'),
   O(r'(\sqrt{5},\ 4\sqrt{5}),\ (-\sqrt{5},\ -4\sqrt{5})', S_(Tuple(sqrt(5), 4*sqrt(5)), Tuple(-sqrt(5), -4*sqrt(5))), 'tset'),
   O(r'(4\sqrt{5},\ \sqrt{5}),\ (-4\sqrt{5},\ -\sqrt{5})', S_(Tuple(4*sqrt(5), sqrt(5)), Tuple(-4*sqrt(5), -sqrt(5))), 'tset')],
  r"$4x-y-x\dfrac{dy}{dx}+4y\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=\dfrac{y-4x}{4y-x}$" "\n"
  r"المماس أفقي: $y-4x=0 \Rightarrow y=4x$ ، فبالتعويض: $2x^2-4x^2+32x^2=30x^2=30 \Rightarrow x=\pm1$ ، والنقطتان $(1,4)$ و $(-1,-4)$",
  truth=lambda: flat_points29(C29Q17), tag='نقاط المماس الأفقي'),
# [n29-18] NEW (not in papers 1-20): a tower's shadow as the sun's elevation angle falls, ds/dt from dtheta/dt (s = 30 cot theta); source: WB u3-l5
# (angle-of-elevation contexts; papers 1-20 and the published items ask dtheta/dt from a known motion, 10d/10f, or an area from an angle rate,
# 10b; the lamp-post shadow is paper 25's); template 2025 #12 (applied figure, an angle, units in the options); options = the figure's relation
# tan theta = 30/s (s = 30 cot theta) or inverted (s = 30 tan theta: -8) x the sign of the falling angle (dtheta/dt = -0.2)
Q('f29q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي برجًا رأسيًّا ارتفاعه $30\ \text{m}$ ، وظلَّه على أرض أفقية، وطول الظلّ $s$. إذا كانت زاوية ارتفاع الشمس $\theta$ تتناقص بمعدّل $0.2\ \text{rad/h}$ ، فإنّ معدّل تغيّر طول الظلّ عندما $\theta=\frac{\pi}{6}$ هو:",
  [O('24', 24, units='m/h'), O('-24', -24, units='m/h'), O('-8', -8, units='m/h'), O('8', 8, units='m/h')],
  r"من الشكل: $\tan\theta=\dfrac{30}{s} \Rightarrow s=30\cot\theta$ ، إذن $\dfrac{ds}{dt}=-30\csc^2\theta\,\dfrac{d\theta}{dt}$" "\n"
  r"$\dfrac{d\theta}{dt}=-0.2$ ، و $\csc^2\frac{\pi}{6}=4$ ، إذن $\dfrac{ds}{dt}=-30(4)(-0.2)=24\ \text{m/h}$",
  truth=diff(30*cot(t), t).subs(t, pi/6)*(-R(1, 5)),
  figure=figure('f29q18', fig_shadow29(), 3.4, 2.8), tag='معدلات مرتبطة: معدل تغير زاوية'),
]
