"""Full-year mock paper 23, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names its model:
2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary); E = expected (a 2008-book
skill the ministry has not asked yet), written with a ministry template and no harder than the ministry items of its lesson; NEW = an idea that no
item of papers 1-20 uses."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F23Q15 = [(0, 0), (4, 6), (10, 3)]               # f23q15: graph of f; x = 6 on the falling piece (slope -1/2), f(6) = 5


def snow23():
    """f23q18: dS/dt of a sphere when dV/dt = -30 cm^3/min and r = 5 cm, through dr/dt (V = 4/3 pi r^3, S = 4 pi r^2)."""
    r_, w_ = symbols('r_ w_')
    drdt = solve(diff(R(4, 3)*pi*r_**3, r_).subs(r_, 5)*w_ + 30, w_)[0]
    return simplify(diff(4*pi*r_**2, r_).subs(r_, 5)*drdt)


def fig_snow23():
    """melting snowball (f23q18): a sphere with a dashed equator and the radius r drawn from the centre; no number on the figure."""
    def draw(fig, ax):
        from matplotlib.patches import Circle, Ellipse
        ax.set_aspect('equal'); ax.axis('off')
        ax.add_patch(Circle((0, 0), 1.0, facecolor='#eef5fc', edgecolor='#333333', lw=1.6))
        ax.add_patch(Circle((-0.35, 0.38), 0.22, facecolor='white', edgecolor='none', alpha=0.9))
        ts_ = np.linspace(0, np.pi, 120)
        ax.plot(np.cos(ts_), -0.28*np.sin(ts_), color='#555555', lw=1.0)
        ax.plot(np.cos(ts_), 0.28*np.sin(ts_), color='#555555', lw=1.0, ls='--')
        ax.plot([0, 1.0], [0, 0], color='#1f5fbf', lw=1.4)
        ax.plot(0, 0, 'o', color='#1f5fbf', ms=4, zorder=5)
        ax.text(0.45, 0.07, r'$r$', fontsize=13, color='#1f5fbf')
        for dx_, dy_ in ((-0.55, -1.22), (0.1, -1.3), (0.6, -1.2)):
            ax.add_patch(Ellipse((dx_, dy_), 0.07, 0.12, color='#7fb0e6'))
        ax.set_xlim(-1.25, 1.25); ax.set_ylim(-1.42, 1.12)
    return draw


def fig_lamp23():
    """f23q9: a lamp P above the centre O of a ball of radius r; PT touches the ball at T, theta = angle POT at the centre O,
    h = height of P above the top of the ball (drawn at a general angle, not at pi/3)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Circle
        ax.set_aspect('equal'); ax.axis('off')
        r_, th_ = 1.5, 0.9
        OP = r_/math.cos(th_)
        T = (r_*math.sin(th_), r_*math.cos(th_))
        P = (0.0, OP)
        ax.fill([P[0], T[0], -T[0]], [P[1], T[1], T[1]], color='#fff1b8', lw=0, zorder=0)
        ax.add_patch(Circle((0, 0), r_, facecolor='#dfe9f5', edgecolor='#333333', lw=1.6, zorder=1))
        ax.plot([0, 0], [0, OP], color='#333333', lw=1, ls='--', zorder=2)
        ax.plot([0, T[0]], [0, T[1]], color='#333333', lw=1, zorder=2)
        ax.plot([P[0], T[0]], [P[1], T[1]], color='#1f5fbf', lw=1.5, zorder=2)
        u_ = np.array([-T[0], -T[1]])/r_
        v_ = np.array([P[0] - T[0], P[1] - T[1]]); v_ = v_/np.linalg.norm(v_)
        q_ = 0.17
        ax.plot([T[0] + q_*u_[0], T[0] + q_*u_[0] + q_*v_[0], T[0] + q_*v_[0]],
                [T[1] + q_*u_[1], T[1] + q_*u_[1] + q_*v_[1], T[1] + q_*v_[1]], color='#333333', lw=0.9, zorder=3)
        ax.add_patch(Arc((0, 0), 0.9, 0.9, theta1=90 - math.degrees(th_), theta2=90, color='#d04a1a', lw=1.2, zorder=3))
        mid_ = math.radians(90 - math.degrees(th_)/2)
        ax.text(0.62*math.cos(mid_) - 0.05, 0.62*math.sin(mid_) - 0.04, r'$\theta$', fontsize=11, color='#d04a1a', zorder=4)
        ax.plot([0, 0], [OP, OP + 0.38], color='#333333', lw=1.2, zorder=3)
        ax.plot(*P, 'o', color='#f2c200', ms=9, mec='#333333', zorder=4)
        ax.text(P[0] + 0.2, P[1] + 0.02, r'$P$', fontsize=11)
        ax.text(T[0] + 0.1, T[1] + 0.05, r'$T$', fontsize=11)
        ax.plot(0, 0, 'o', color='#333333', ms=3, zorder=4); ax.text(0.08, -0.32, r'$O$', fontsize=11)
        ax.annotate('', (-0.3, r_), (-0.3, OP), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(-0.42, (r_ + OP)/2 - 0.08, r'$h$', fontsize=12, color='#1f5fbf', ha='right')
        ax.text(T[0]/2 + 0.12, T[1]/2 - 0.27, r'$r$', fontsize=11)
        ax.set_xlim(-1.9, 1.9); ax.set_ylim(-1.65, OP + 0.5)
    return draw


A23_2 = [
# ---------------- unit 3
# [6g] 2025 #7: applied right-triangle figure, here the SEC form with theta at the CENTRE, h = r sec(theta) - r: a lamp above the centre of a ball,
# r = 10 cm, lighting the ball down to the tangent point T, dh/dtheta at pi/3 (use 1, f7q9: a drone above a dome, csc with theta at the outer point;
# published: a satellite, the model; a boat and a round island, csc at pi/4; a mast on a round hill, sec at pi/4); options = sign (the derivative of sec
# taken as -sec tan) x sec vs cos of pi/3 (2 vs 1/2)
Q('f23q9', U3[1], 'medium',
  r"يُبيّن الشكل الآتي مصباحًا عند النقطة $P$ فوق مركز كرة مركزها $O$ ، يُضيء سطح الكرة حتى النقطة $T$ التي يمسّ عندها الشعاع $PT$ سطح الكرة. إذا علمت أنّ $h$ يُمثّل ارتفاع المصباح عن قمّة الكرة بالسنتيمتر، و $r$ يُمثّل نصف قطر الكرة ويساوي $10\ \text{cm}$ ، و $\theta$ قياس الزاوية $POT$ بالراديان، فإنّ معدّل تغيّر $h$ بالنسبة إلى $\theta$ عندما $\theta=\frac{\pi}{3}$ هو:",
  [O(r'20\sqrt{3}', 20*sqrt(3)), O(r'-20\sqrt{3}', -20*sqrt(3)), O(r'5\sqrt{3}', 5*sqrt(3)), O(r'-5\sqrt{3}', -5*sqrt(3))],
  r"المثلث $OTP$ قائم في $T$: $\cos\theta=\dfrac{r}{r+h}$ ، إذن $h=r\sec\theta-r=10\sec\theta-10$" "\n"
  r"$\dfrac{dh}{d\theta}=10\sec\theta\tan\theta$ ، وعند $\theta=\frac{\pi}{3}$: $10(2)(\sqrt3)=20\sqrt3$",
  truth=diff(10/cos(th)-10, th).subs(th, pi/3),
  figure=figure('f23q9', fig_lamp23(), 3.0, 3.2), tag='تطبيق هندسي على مشتقات الاقترانات المثلثية'),
# [n23-10] NEW (not in papers 1-20): the slope of the tangent is given and f'(a) = m becomes a QUADRATIC in e^a with one root rejected (e^a > 0); source:
# 2008 book u3-l1 (derivatives of e^x and e^-x) with the rejected root of 2026 #7; template 2024 #6 / 2025s #7 (the x where f' has a given value):
# f(x) = e^x + e^-x, f'(a) = 3/2 -> 2u^2 - 3u - 2 = 0, u = e^a = 2 (u = -1/2 rejected) -> a = ln 2; options = the ln taken or not (the answer left as
# the value of e^a) x the factors of 2u^2 - 3u - 2 with the right or the swapped signs (u = 1/2)
Q('f23q10', U3[1], 'medium',
  F(r"إذا كان ميل المماس لمنحنى الاقتران: $f(x)=«0»$ عند النقطة $(a,\,f(a))$ يساوي $\frac{3}{2}$ ، فإنّ قيمة $a$ هي:", (r'e^{x}+e^{-x}', exp(x)+exp(-x))),
  [O(r'\ln 2', log(2)), O(r'-\ln 2', -log(2)), O('2', 2), O(r'\frac{1}{2}', R(1, 2))],
  r"$f'(x)=e^x-e^{-x}$ ، فنضع $f'(a)=\frac32$ ، ونفرض $u=e^a>0$: $u-\dfrac1u=\dfrac32 \Rightarrow 2u^2-3u-2=0$" "\n"
  r"$(2u+1)(u-2)=0 \Rightarrow u=2$ أو $u=-\frac12$ (مرفوض؛ لأنّ $e^a>0$) ، إذن $e^a=2 \Rightarrow a=\ln2$",
  truth=lambda: [s_ for s_ in solve(Dx(exp(x)+exp(-x))-R(3, 2), x) if s_.is_real][0], tag='نقطة بمعلومية قيمة المشتقة'),
# [l2c] E (expected; WB u3-l2 #13: x^2/(x^2 + 1)), template 2023 #7: the points of a horizontal tangent of a quotient with a SHIFTED linear numerator,
# (2x - 2)/(x^2 + 3): f' = 0 is a quadratic with roots of opposite signs, x = 3 and x = -1, and the two points are not symmetric (published:
# (x^2 - 4)/(x^2 + 2), one point; x/(x^2 + 9), two symmetric points; x^2/(x + 2), a linear denominator); options = the roots of x^2 - 2x - 3 = 0 with the
# right or the wrong signs x y taken from f or from f' = 0 (y = 0)
Q('f23q11', U3[2], 'medium',
  F(r"النقطتان اللتان يكون عندهما لمنحنى الاقتران: $f(x)=«0»$ مماس أفقي هما:", (r'\frac{2x-2}{x^{2}+3}', (2*x-2)/(x**2+3))),
  [O(r'(3,\ \frac{1}{3}),\ (-1,\ -1)', S_(Tuple(3, R(1, 3)), Tuple(-1, -1)), 'tset'),
   O(r'(-3,\ -\frac{2}{3}),\ (1,\ 0)', S_(Tuple(-3, -R(2, 3)), Tuple(1, 0)), 'tset'),
   O(r'(3,\ 0),\ (-1,\ 0)', S_(Tuple(3, 0), Tuple(-1, 0)), 'tset'),
   O(r'(-3,\ 0),\ (1,\ 0)', S_(Tuple(-3, 0), Tuple(1, 0)), 'tset')],
  r"$f'(x)=\dfrac{2(x^2+3)-(2x-2)(2x)}{(x^2+3)^2}=\dfrac{-2x^2+4x+6}{(x^2+3)^2}=\dfrac{-2(x-3)(x+1)}{(x^2+3)^2}$" "\n"
  r"$f'(x)=0 \Rightarrow x=3$ أو $x=-1$ ، و $f(3)=\dfrac{4}{12}=\dfrac13$ ، $f(-1)=\dfrac{-4}{4}=-1$",
  truth=lambda: FiniteSet(*[Tuple(r_, ((2*x-2)/(x**2+3)).subs(x, r_)) for r_ in solve(Dx((2*x-2)/(x**2+3)), x)]), tag='نقاط المماس الأفقي'),
# [l2b] E (expected; WB u3-l2 #21: a rectangle's area (6t + 5) sqrt t), template 2026 #12 (rate of change in context, units in the options): the product
# rule in ANOTHER context, a shop's revenue R = p q with the price p(t) = 3 + 0.5t JD and the number sold q(t) = 100 sqrt t at t = 4 days (published: a
# rectangle, a parallelogram, a triangle, all areas); options = list (the 1/2 of the root's derivative lost: 350; each term of the product rule alone:
# p'q = 100, p q' = 125)
Q('f23q12', U3[2], 'medium',
  r"يبيع متجر نوعًا من الألعاب، فإذا كان سعر اللعبة بعد $t$ يومًا هو: $p(t)=3+0.5t$ دينارًا، وعدد الألعاب المبيعة في اليوم $t$ هو: $q(t)=100\sqrt{t}$ لعبة، فإنّ معدّل تغيّر الإيراد $R(t)=p(t)\,q(t)$ بالدينار عندما $t=4$ هو:",
  [O('225', 225, units='JD/day'), O('350', 350, units='JD/day'), O('100', 100, units='JD/day'), O('125', 125, units='JD/day')],
  r"$R'(t)=p'(t)\,q(t)+p(t)\,q'(t)=0.5\left(100\sqrt t\right)+(3+0.5t)\dfrac{50}{\sqrt t}$" "\n"
  r"$R'(4)=0.5(200)+5\left(\dfrac{50}{2}\right)=100+125=225\ \text{JD/day}$",
  truth=diff((3+R(1, 2)*t)*100*sqrt(t), t).subs(t, 4), tag='مشتقة الضرب'),
# [8i] 2025 #10 (k^(cot x), f'(5 pi/4) = 2 ln(1/27) -> k = 3): another exponent, k^(2 cos x) at pi/3, where 2 cos(pi/3) = 1 keeps the factor k^1 = k as the
# model's cot(5 pi/4) = 1 does (published: k^(cot x) at pi/4 twice, k^(tan x) at pi/4; paper 16: k^(cos 2x) at pi/4, where the factor is k^0 = 1);
# options = the factor k kept or forgotten (ln k = 3 ln 3 gives 27) x the minus of (cos x)' kept or lost (1/27, and 1/3 by the form, as the model)
IndexQ('f23q13', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ k>0$ ، وكان: $f'\left(\frac{\pi}{3}\right)=\sqrt{3}\,\ln\left(\frac{1}{27}\right)$ ، فإنّ قيمة الثابت $k$ هي:", (r'k^{2\cos x}', k**(2*cos(x)))),
  [O('3', 3), O('27', 27), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{1}{27}', R(1, 27))],
  r"$f'(x)=k^{2\cos x}\ln k\cdot(-2\sin x)$ ، و $2\cos\frac{\pi}{3}=1$ ، $2\sin\frac{\pi}{3}=\sqrt3$ ، إذن $f'\left(\frac{\pi}{3}\right)=-\sqrt3\,k\ln k$" "\n"
  r"$-\sqrt3\,k\ln k=\sqrt3\ln\frac{1}{27}=-3\sqrt3\ln3 \Rightarrow k\ln k=3\ln3 \Rightarrow k=3$",
  truth=lambda vals: only(vals, lambda v_: sympify(v_).is_positive and simplify(Dx(v_**(2*cos(x))).subs(x, pi/3)-sqrt(3)*log(R(1, 27))) == 0),
  tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [n23-14] NEW (not in papers 1-10; another form in f18q15): the derivative of a logarithm with a VARIABLE base, log_x 8 = ln 8 / ln x = 3 ln 2 (ln x)^-1 (change of base first,
# then the chain rule on (ln x)^-1); source: 2008 book u3-l3 (the chain rule) with the change of base of logarithms; template 2026 #13 (f'(e) of
# log_3(2 + ln x): one logarithm, one value, ln in the options): f'(2) = -3/(2 ln 2); options = sign of the derivative of 1/u x the square of ln x kept
# or forgotten (then ln 2 cancels completely: -3/2)
Q('f23q14', U3[3], 'medium',
  r"إذا كان: $f(x)=\log_{x}8\ ,\ x>1$ ، فإنّ $f'(2)$ هي:",
  [O(r'-\frac{3}{2\ln 2}', -3/(2*log(2))), O(r'\frac{3}{2\ln 2}', 3/(2*log(2))), O(r'-\frac{3}{2}', -R(3, 2)), O(r'\frac{3}{2}', R(3, 2))],
  r"بتغيير الأساس: $f(x)=\dfrac{\ln8}{\ln x}=3\ln2\,(\ln x)^{-1}$" "\n"
  r"$f'(x)=-3\ln2\,(\ln x)^{-2}\cdot\dfrac1x=-\dfrac{3\ln2}{x(\ln x)^2}$ ، إذن $f'(2)=-\dfrac{3\ln2}{2(\ln2)^2}=-\dfrac{3}{2\ln2}$",
  truth=diff(log(8)/log(x), x).subs(x, 2), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8k3] E (expected: chain rule from one graph), template 2026 #14: h = e^(f(x)), an EXPONENTIAL outside f (published: sqrt(f(x)), f(2x), f(x^2); in this
# set: ln f(x) in paper 24, f(sqrt x) from a formula of f' in paper 26), h'(6) = e^(f(6)) f'(6) with f(6) = 5 and f'(6) = -1/2 on the falling piece;
# options = the outer function evaluated at f(6) = 5 or at 6 x the chain factor f'(6) kept or lost
Q('f23q15', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$. إذا كان: $h(x)=e^{f(x)}$ ، فإنّ $h'(6)$ هي:",
  [O(r'-\frac{e^{5}}{2}', -exp(5)/2), O(r'-\frac{e^{6}}{2}', -exp(6)/2), O(r'e^{5}', exp(5)), O(r'e^{6}', exp(6))],
  r"$h'(x)=e^{f(x)}\cdot f'(x)$ ، إذن $h'(6)=e^{f(6)}\cdot f'(6)$" "\n"
  r"$x=6$ على القطعة من $(4,6)$ إلى $(10,3)$: $f(6)=5$ ، وميلها $f'(6)=\dfrac{3-6}{10-4}=-\dfrac12$ ، فـ $h'(6)=-\dfrac{e^{5}}{2}$",
  truth=lambda: (lambda fv, fs: exp(fv(6))*fs(6))(*pw(F23Q15)),
  figure=figure('f23q15', fig_one(F23Q15, (0, 10), (0, 6), (7.4, 4.75)), 4.0, 3.0), tag='المشتقة من التمثيل البياني'),
# [l4a] E (expected; WB u3-l4 #1: x^3 y^3 = 144), template 2026 #16: UNEQUAL powers, x^2 y^3 = 72 at (3, 2), so dy/dx = -2y/(3x) is no longer -y/x (published:
# x^3 y^3 = 125 at (1, 5), x^2 y^2 = 225 at (-5, 3), x^4 y^4 = 16 as an expression, x^3 y^3 = c in the unit bank); options = sign x the two exponents swapped
# (-3y/(2x) = -1)
Q('f23q16', U3[4], 'easy',
  F(r"إذا كان: $«0»=72$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(3,\,2)$ هي:", (r'x^{2}y^{3}', x**2*y**3)),
  [O(r'-\frac{4}{9}', -R(4, 9)), O(r'\frac{4}{9}', R(4, 9)), O('-1', -1), O('1', 1)],
  r"$2xy^3+3x^2y^2\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{2xy^3}{3x^2y^2}=-\dfrac{2y}{3x}$" "\n" r"عند $(3,\,2)$: $\dfrac{dy}{dx}=-\dfrac{2(2)}{3(3)}=-\dfrac{4}{9}$",
  truth=imp(x**2*y**3-72, (3, 2)), tag='الاشتقاق الضمني عند نقطة'),
# [9b2] 2024 #10 (dy/dx of x^(1/x) by logarithmic differentiation, answer in x and y): another question on the same object, the SLOPE of the tangent to
# y = (x + 1)^x at x = 1 (y = 2), a linear base (published: x^(1/x^2), (ln x)^x, (2x)^x as expressions; x^(3/x), x^(sin x), x^(sqrt x), x^(ln x));
# options = the factor y = 2 kept or forgotten x the second term of the product rule, x/(x + 1) = 1/2, kept or dropped
Q('f23q17', U3[4], 'medium',
  F(r"ميل المماس لمنحنى الاقتران: $y=«0»\ ,\ x>-1$ عندما $x=1$ هو:", (r'(x+1)^{x}', (x+1)**x)),
  [O(r'1+2\ln 2', 1+2*log(2)), O(r'\frac{1}{2}+\ln 2', R(1, 2)+log(2)), O(r'2\ln 2', 2*log(2)), O(r'\ln 2', log(2))],
  r"$\ln y=x\ln(x+1)$ ، فباشتقاق الطرفين: $\dfrac1y\dfrac{dy}{dx}=\ln(x+1)+\dfrac{x}{x+1}$" "\n"
  r"عندما $x=1$: $y=2^1=2$ ، إذن $\dfrac{dy}{dx}=2\left(\ln2+\dfrac12\right)=1+2\ln2$",
  truth=diff((x+1)**x, x).subs(x, 1), tag='الاشتقاق اللوغاريتمي'),
# [n23-18] NEW (not in papers 1-20): related rates with TWO formulas of one solid, a melting snowball whose volume decreases at 30 cm^3/min: the rate of its
# SURFACE AREA at r = 5 cm (V -> dr/dt -> dS/dt = 8 pi r dr/dt = 2 (dV/dt)/r; papers 1-20 ask dV/dt or dr/dt of a sphere only); source: 2008 book u3-l5
# (related rates of a sphere); template 2026r #13 (sphere, units in the options), both formulas given in the stem as 2023 Q3c gives V; figure;
# options = the factor 2 of (r^2)' kept or lost (-6) x the factor 3 of (r^3)' kept or lost (-36; both lost: -18)
Q('f23q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي كرة ثلج تذوب وتبقى كروية الشكل، ويتناقص حجمها $V=\frac{4}{3}\pi r^{3}$ بمعدّل $30\ \text{cm}^3\text{/min}$. إذا كانت مساحة سطحها $S=4\pi r^{2}$ ، فإنّ معدّل تغيّر مساحة سطحها عندما يكون طول نصف قطرها $5\ \text{cm}$ هو:",
  [O('-12', -12, units='cm^2/min'), O('-6', -6, units='cm^2/min'), O('-36', -36, units='cm^2/min'), O('-18', -18, units='cm^2/min')],
  r"$\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt} \Rightarrow -30=4\pi(25)\dfrac{dr}{dt} \Rightarrow \dfrac{dr}{dt}=-\dfrac{3}{10\pi}\ \text{cm/min}$" "\n"
  r"$\dfrac{dS}{dt}=8\pi r\dfrac{dr}{dt}=8\pi(5)\left(-\dfrac{3}{10\pi}\right)=-12\ \text{cm}^2\text{/min}$",
  truth=lambda: snow23(), figure=figure('f23q18', fig_snow23(), 2.6, 2.6), tag='معدلات مرتبطة: كرة'),
]
