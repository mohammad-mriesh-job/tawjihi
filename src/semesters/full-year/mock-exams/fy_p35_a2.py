"""Full-year mock paper 35, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F35Q9 = 2*exp(x) + 3*x                          # f35q9: f'(x) = 2e^x + 3 > 3 for every x
F35Q11 = x**2/exp(x)                            # f35q11: f'(x) = x(2 - x)/e^x
F35Q12 = [(0, 3), (2, 5), (6, 1)]               # f35q12: graph of f; f(1) = 4 (slope 1), f'(3) = -1 on the falling piece
G35Q12 = [(0, 0), (2, 6), (6, 4)]               # f35q12: graph of g; g(1) = 3 (slope 3), g'(4) = -1/2 on the falling piece
F35Q14 = 2*exp(cos(x))*sqrt(6*x + 9)            # f35q14: f(x)
C35Q15 = y**2 + 2*y - 4*x                       # f35q15: the relation (= 0); at x = 2: y = 2 or y = -4


def no_tangent_slope35(m_):
    """f35q9: True when no tangent of F35Q9 has the slope m_ (f'(x) = m_ has no real solution)."""
    return solveset(Eq(Dx(F35Q9), m_), x, S.Reals) == S.EmptySet


def fig_wheel35():
    """f35q17: a wheel of radius 12 cm turning anticlockwise about its centre O on coordinate axes, the point P on the rim at a generic
    angle theta (about 50 deg, not the stem's pi/6), the radius OP and the horizontal coordinate x of P dashed down to the x-axis."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Circle, FancyArrowPatch
        ax.set_aspect('equal'); ax.axis('off')
        R_ = 3.0
        ax.add_patch(Circle((0, 0), R_, fill=False, color='#333333', lw=2.4, zorder=2))
        ax.add_patch(Circle((0, 0), 0.16, color='#555555', zorder=4))
        ax.annotate('', (R_ + 1.0, 0), (-R_ - 0.6, 0), arrowprops=dict(arrowstyle='-|>', color='#555555', lw=0.9))
        ax.annotate('', (0, R_ + 1.0), (0, -R_ - 0.6), arrowprops=dict(arrowstyle='-|>', color='#555555', lw=0.9))
        ax.text(R_ + 1.05, -0.12, r'$x$', fontsize=11, color='#555555')
        ax.text(-0.15, R_ + 1.1, r'$y$', fontsize=11, color='#555555')
        th_ = math.radians(50)
        px_, py_ = R_*math.cos(th_), R_*math.sin(th_)
        ax.plot([0, px_], [0, py_], color='#1f5fbf', lw=2, zorder=3)
        ax.plot(px_, py_, 'o', color='#d04a1a', ms=7, zorder=5)
        ax.plot([px_, px_], [0, py_], color='#555555', lw=1, ls='--', zorder=3)
        ax.add_patch(Arc((0, 0), 1.6, 1.6, theta1=0, theta2=50, color='#d04a1a', lw=1.4, zorder=4))
        ax.text(0.92, 0.32, r'$\theta$', fontsize=12, color='#d04a1a')
        ax.text(px_ + 0.2, py_ + 0.15, r'$P$', fontsize=12, color='#d04a1a')
        ax.text(-0.55, -0.5, r'$O$', fontsize=12)
        ax.text(0.78, 1.72, r'$12\ \mathrm{cm}$', fontsize=10, color='#1f5fbf', rotation=50, ha='center', va='center')
        ax.annotate('', (0, -0.55), (px_, -0.55), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(px_/2 - 0.12, -1.1, r'$x$', fontsize=12, color='#1f5fbf')
        ax.add_patch(FancyArrowPatch((-(R_ + 0.45)*math.cos(math.radians(70)), (R_ + 0.45)*math.sin(math.radians(70))),
                                     (-(R_ + 0.45)*math.cos(math.radians(20)), (R_ + 0.45)*math.sin(math.radians(20))),
                                     connectionstyle='arc3,rad=0.38', arrowstyle='-|>', mutation_scale=14, color='#333333', lw=1.3))
        ax.set_xlim(-R_ - 0.9, R_ + 1.4); ax.set_ylim(-R_ - 0.8, R_ + 1.4)
    return draw


A35_2 = [
# ---------------- unit 3
# [bg3.1-7] BOOK gap (not in papers 1-30): a nonzero slope that no tangent has, f'(x) = 2e^x + 3 > 3 because e^x > 0 (papers 1-30 ask only
# whether a curve has a horizontal tangent, f20q9, f27q10); book S1 p. 92 ex 24 (2e^x + 3x + 5x^3: «there is no tangent of slope 2»; here the
# book's function without the cubic term); template 2024 #6 (e^x - kx: solve f'(x) = m) with the «أيُّ الآتية» stem of f20q9; options = list of
# slopes: the bound 3 itself (never reached, the answer) vs values that are reached, f'(-ln 2) = 4, f'(0) = 5, f'(ln 2) = 7
IndexQ('f35q9', U3[1], 'easy',
  F(r"أيُّ الآتية لا يمكن أن يكون ميلًا لمماس منحنى الاقتران: $f(x)=«0»$ ؟", (r'2e^{x}+3x', F35Q9)),
  [O('3', 3), O('4', 4), O('5', 5), O('7', 7)],
  r"$f'(x)=2e^x+3$ ، وبما أنّ $e^x>0$ لكل $x$ فإنّ $f'(x)>3$ ، فلا يوجد مماس ميله $3$" "\n"
  r"أمّا $4$ و $5$ و $7$ فهي ميول عند $x=-\ln2$ ، $x=0$ ، $x=\ln2$ على الترتيب",
  truth=lambda vals: only(vals, no_tangent_slope35), tag='ميل لا يمكن أن يكون لمماس'),
# [bg3.2-1] BOOK gap (not in papers 1-30): simplify a root quotient by factoring before differentiating, (16 - x)/(4 + sqrt x) = 4 - sqrt x
# (a difference of squares in sqrt x), then f''(9); book S1 p. 103 ex 17 ((1 - x)/(1 + sqrt x), f''(4) = 1/32); template 2024 #5: f'' at a
# point (as f8q12, f26q11), simplified first as 2024s #2 (6c: f19q9 divides by a power, f2q9 uses an identity; none cancels a factor);
# options = sign (the factoring written sqrt x - 4) x the power of x lowered in f'' (x^(-3/2): 1/108) or not (x^(-1/2): 1/12)
Q('f35q10', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، $x>0$ ، فإنّ $f''(9)$ تساوي:", (r'\frac{16-x}{4+\sqrt{x}}', (16 - x)/(4 + sqrt(x)))),
  [O(r'\frac{1}{108}', R(1, 108)), O(r'-\frac{1}{108}', -R(1, 108)), O(r'\frac{1}{12}', R(1, 12)), O(r'-\frac{1}{12}', -R(1, 12))],
  r"$16-x=(4-\sqrt x)(4+\sqrt x)$ ، إذن $f(x)=4-\sqrt x$" "\n"
  r"$f'(x)=-\dfrac{1}{2}x^{-\frac12}$ ، $f''(x)=\dfrac14x^{-\frac32}=\dfrac{1}{4x\sqrt x}$ ، و $f''(9)=\dfrac{1}{4(9)(3)}=\dfrac{1}{108}$",
  truth=diff((16 - x)/(4 + sqrt(x)), x, 2).subs(x, 9), tag='المشتقات العليا'),
# [l2c] E (expected; WB u3-l2 #13: x^2/(x^2 + 1)), template 2023 #7: the points of a horizontal tangent of a quotient with an EXPONENTIAL
# denominator, x^2/e^x: f' = x(2 - x)/e^x, so one point is the origin (published and used: (x^2 - 4)/(x^2 + 2), (2x - 2)/(x^2 + 3), x/(x^2 + 9),
# x^2/(x + 2), all rational); options = the root x = 0 kept or lost (dividing by x) x the second root 2 or -2 (written x^2 e^(-x) with the
# minus of (e^(-x))' lost: f' = x(2 + x)e^(-x))
Q('f35q11', U3[2], 'medium',
  F(r"النقاط التي يكون عندها لمنحنى الاقتران: $f(x)=«0»$ مماس أفقي هي:", (r'\frac{x^{2}}{e^{x}}', F35Q11)),
  [O(r'(0,\ 0),\ (2,\ \frac{4}{e^{2}})', S_(Tuple(0, 0), Tuple(2, 4*exp(-2))), 'tset'),
   O(r'(0,\ 0),\ (-2,\ 4e^{2})', S_(Tuple(0, 0), Tuple(-2, 4*exp(2))), 'tset'),
   O(r'(2,\ \frac{4}{e^{2}})', S_(Tuple(2, 4*exp(-2))), 'tset'),
   O(r'(-2,\ 4e^{2})', S_(Tuple(-2, 4*exp(2))), 'tset')],
  r"$f'(x)=\dfrac{2x\,e^x-x^2e^x}{e^{2x}}=\dfrac{x(2-x)}{e^x}$" "\n"
  r"$f'(x)=0 \Rightarrow x=0$ أو $x=2$ ، و $f(0)=0$ ، $f(2)=\dfrac{4}{e^2}$",
  truth=lambda: FiniteSet(*[Tuple(r_, F35Q11.subs(x, r_)) for r_ in solve(Dx(F35Q11), x)]), tag='نقاط المماس الأفقي'),
# [8k2] E (expected: chain rule from two graphs), template 2026 #14: the composition in the book's NOTATION, (f o g)'(1) = f'(g(1)) g'(1) with
# g(1) = 3 on the rising piece of g (slope 3) and f'(3) = -1 on the falling piece of f (published: h = f(g(x)) at 1 with g(1) = 4; f8q14 at 3,
# f20q15 at 5, f22q15 g(f(x)) at 1, all written h(x) = ..., none of these graphs nor f8q14's options +-3/2, +-1/2); options = the order of
# the composition read right, or as (g o f)'(1) = g'(f(1)) f'(1) = (-1/2)(1) = -1/2 x the sign of the falling piece's slope
Q('f35q12', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. قيمة $(f\circ g)'(1)$ هي:",
  [O('-3', -3), O('3', 3), O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{2}', R(1, 2))],
  r"$(f\circ g)'(1)=f'\big(g(1)\big)\cdot g'(1)$" "\n"
  r"من الشكل: $g(1)=3$ ، $g'(1)=3$ (ميل القطعة من $(0,0)$ إلى $(2,6)$) ، و $f'(3)=-1$ (ميل القطعة من $(2,5)$ إلى $(6,1)$)" "\n"
  r"$(f\circ g)'(1)=f'(3)\cdot g'(1)=(-1)(3)=-3$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(gv(1))*gs(1))(*pw(F35Q12), *pw(G35Q12)),
  figure=figure('f35q12', draw_two(F35Q12, G35Q12, 6, 6, (4.75, 1.2), (2.2, 6.2)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [8h2] 2026r #6: h = (c - k f)^n with f(a) given; here the other question on the same object, h'(2) = 36 is given and f'(2) asked (the reverse
# step of 2026 #10, a constant from a derivative value), (9 - 4f)^3 with f(2) = 2 (published and used: (3 - 2f)^4, (5 - 2f)^3, (1 - 3f)^3,
# (4 - 3f)^5, (12 - 5f)^3, all asking h'(a)); options = sign (the minus of -4f' lost) x the inner factor 4 kept or lost (-12 f' vs -3 f')
Q('f35q13', U3[3], 'easy',
  r"إذا كان: $h(x)=\big(9-4f(x)\big)^{3}$ ، وكان: $f(2)=2$ ، $h'(2)=36$ ، فإنّ $f'(2)$ هي:",
  [O('-3', -3), O('3', 3), O('-12', -12), O('12', 12)],
  r"$h'(x)=3\big(9-4f(x)\big)^2\cdot\big(-4f'(x)\big)$" "\n"
  r"$h'(2)=3(9-8)^2(-4)f'(2)=-12f'(2)=36 \Rightarrow f'(2)=-3$",
  truth=lambda: solve(diff((9 - 4*X)**3, X).subs(X, 2)*Y - 36, Y)[0], tag='قاعدة السلسلة من قيم معطاة'),
# [8g] 2025 #8 (f'(0) of c e^(x^n) sqrt(kx + b), the first term vanishes at 0): an exponential of a TRIG function, 2e^(cos x) sqrt(6x + 9),
# where (e^(cos x))' = -sin x e^(cos x) vanishes at 0 but e^(cos 0) = e, not 1 (published and used: e^(x^n), e^(-x^2) times a root of a linear,
# e^(-2x) sqrt(x^2 + 9), 6 sqrt(4x + 9) cos 2x); options = e^(cos 0) = e or taken as 1 x the inner factor 6 of the root kept or lost
Q('f35q14', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(0)$ هي:", (r'2e^{\cos x}\sqrt{6x+9}', F35Q14)),
  [O('2e', 2*E), O(r'\frac{e}{3}', E/3), O('2', 2), O(r'\frac{1}{3}', R(1, 3))],
  r"$f'(x)=2\left(-\sin x\,e^{\cos x}\sqrt{6x+9}+e^{\cos x}\cdot\dfrac{6}{2\sqrt{6x+9}}\right)$" "\n"
  r"$f'(0)=2\left(0+e^{1}\cdot\dfrac{6}{2\cdot3}\right)=2e$",
  truth=Dx(F35Q14).subs(x, 0), tag='مشتقة الضرب'),
# [bg3.4-1] BOOK gap (not in papers 1-30): the slope at a given x where the relation has TWO points with different slopes, y^2 + 2y = 4x at
# x = 2 (y = 2 and y = -4, slopes 2/3 and -2/3; papers 1-30 find ONE admissible point, 9a1, or two points with a common slope, l4h); book S1
# p. 128 Ex 3.2 (y^2 = x at x = 4: +-1/4) and p. 132 ex. 13-14; template 2026 #16: implicit slope with the point found from one coordinate;
# options = both points vs the positive y only x dy/dx vs its reciprocal dx/dy; the stem in the book's words («أجد ميل مماس منحنى
# العلاقة ... عندما x = 4»), singular, so the stem does not tell that there are two points
Q('f35q15', U3[4], 'medium',
  F(r"ميل مماس منحنى العلاقة: $«0»=4x$ عندما $x=2$ هو:", (r'y^{2}+2y', y**2 + 2*y)),
  [O(r'\pm\frac{2}{3}', S_(R(2, 3), -R(2, 3)), 'set'), O(r'\frac{2}{3}', S_(R(2, 3)), 'set'),
   O(r'\pm\frac{3}{2}', S_(R(3, 2), -R(3, 2)), 'set'), O(r'\frac{3}{2}', S_(R(3, 2)), 'set')],
  r"عند $x=2$: $y^2+2y-8=0 \Rightarrow (y-2)(y+4)=0 \Rightarrow y=2$ أو $y=-4$ ، أي نقطتان" "\n"
  r"$(2y+2)\dfrac{dy}{dx}=4 \Rightarrow \dfrac{dy}{dx}=\dfrac{2}{y+1}$ ، وعند $(2,\,2)$: $\dfrac23$ ، وعند $(2,\,-4)$: $-\dfrac23$",
  truth=lambda: FiniteSet(*[imp(C35Q15, (2, y0_)) for y0_ in solve(C35Q15.subs(x, 2), y)]), tag='الاشتقاق الضمني عند نقطة'),
# [bg3.4-4] BOOK gap (not in papers 1-30): every tangent of sqrt x + sqrt y = sqrt k has intercepts summing to k, here sqrt x + sqrt y = 3 at
# (1, 4): intercepts 3 and 6, sum 9 (papers 1-30 ask ONE intercept); book S1 p. 134 ex. 41 (a proof); template 2026 #17: the tangent to
# sqrt x + sqrt y = 5, its y-intercept (used c = 6, 7, 4 and sqrt x - sqrt y = 1; c = 3 is new); options = the sum vs the y-intercept alone
# (the model's question) x the slope -2 vs its reciprocal -1/2
Q('f35q16', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=3$ عند النقطة $(1,\,4)$ ، فإنّ مجموع المقطعين $x$ و $y$ للمستقيم $l$ هو:", (r'\sqrt{x}+\sqrt{y}', sqrt(x) + sqrt(y))),
  [O('9', 9), O('6', 6), O(r'\frac{27}{2}', R(27, 2)), O(r'\frac{9}{2}', R(9, 2))],
  r"$\dfrac{1}{2\sqrt x}+\dfrac{1}{2\sqrt y}\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{\sqrt y}{\sqrt x}=-\dfrac{2}{1}=-2$" "\n"
  r"$l$: $y-4=-2(x-1) \Rightarrow y=-2x+6$ ، فالمقطع $y$ هو $6$ ، والمقطع $x$ هو $3$ ، ومجموعهما $9$",
  truth=lambda: (lambda m_: (4 - m_) + (1 - 4/m_))(imp(sqrt(x) + sqrt(y) - 3, (1, 4))), tag='مماس منحنى علاقة ضمنية'),
# [bg3.5-6] BOOK gap (not in papers 1-30): a point on a rotating wheel, x = 12 cos theta, dx/dt = -12 sin theta dtheta/dt with dtheta/dt =
# 5 rev/s = 10 pi rad/s (f27q18 has x = 10 cos theta for a ladder, the other direction, and never revolutions); book S1 p. 147 ex. 19-20
# (r = 30 cm, 10 rev/s, theta = pi/4); template 2026 #18 (applied figure, a unit conversion inside the rate, units in the options);
# options = revolutions converted to radians (x 2 pi) or not x the sign of (cos theta)' = -sin theta
Q('f35q17', U3[5], 'medium',
  r"يُبيّن الشكل الآتي عجلة نصف قطرها $12\ \text{cm}$ ، تدور حول مركزها $O$ عكس اتجاه دوران عقارب الساعة بمعدّل $5$ دورات في الثانية. إذا كان الإحداثي الأفقي للنقطة $P$ على حافّة العجلة هو: $x=12\cos\theta$ ، حيث $\theta$ الزاوية بين $OP$ والاتجاه الموجب للمحور $x$ ، فإنّ معدّل تغيّر $x$ لحظة $\theta=\frac{\pi}{6}$ هو:",
  [O(r'-60\pi', -60*pi, units='cm/s'), O(r'60\pi', 60*pi, units='cm/s'), O('-30', -30, units='cm/s'), O('30', 30, units='cm/s')],
  r"الدورة الواحدة $2\pi$ راديان، إذن $\dfrac{d\theta}{dt}=5\times2\pi=10\pi\ \text{rad/s}$" "\n"
  r"$\dfrac{dx}{dt}=-12\sin\theta\,\dfrac{d\theta}{dt}=-12\left(\frac12\right)(10\pi)=-60\pi\ \text{cm/s}$",
  truth=diff(12*cos(t), t).subs(t, pi/6)*(5*2*pi),
  figure=figure('f35q17', fig_wheel35(), 3.2, 3.2), tag='معدلات مرتبطة: معدل تغير زاوية'),
# [bg3.5-8] BOOK gap (not in papers 1-30): a particle on a curve, the rate of its DISTANCE from the origin, D^2 = x^2 + y^2 with y = x^3,
# dx/dt = 2 cm/s at (1, 1): dy/dt = 6, D = sqrt 2, dD/dt = 8/sqrt 2 = 4 sqrt 2 (10e asks dy/dt only: f6q18, f15q18); book S1 p. 147 ex. 18
# (y = 2 sin(pi x/2)); template 2025s #12 (particle on a curve, dx/dt given); options = dy/dt = 3x^2 dx/dt or taken equal to dx/dt x
# divided by D or not (D^2 differentiated as 2 dD/dt)
Q('f35q18', U3[5], 'hard',
  F(r"يتحرّك جُسيم على منحنى الاقتران: $y=«0»$ ، بحيث يزداد الإحداثي $x$ لموقعه بمعدّل $2\ \text{cm/s}$. معدّل تغيّر بُعد الجُسيم عن نقطة الأصل لحظة مروره بالنقطة $(1,\,1)$ هو:", (r'x^{3}', x**3)),
  [O(r'4\sqrt{2}', 4*sqrt(2), units='cm/s'), O(r'2\sqrt{2}', 2*sqrt(2), units='cm/s'), O('8', 8, units='cm/s'), O('4', 4, units='cm/s')],
  r"$D^2=x^2+y^2 \Rightarrow 2D\dfrac{dD}{dt}=2x\dfrac{dx}{dt}+2y\dfrac{dy}{dt}$ ، و $\dfrac{dy}{dt}=3x^2\dfrac{dx}{dt}=3(1)(2)=6$" "\n"
  r"عند $(1,\,1)$: $D=\sqrt2$ ، إذن $\sqrt2\,\dfrac{dD}{dt}=1(2)+1(6)=8 \Rightarrow \dfrac{dD}{dt}=\dfrac{8}{\sqrt2}=4\sqrt2\ \text{cm/s}$",
  truth=lambda: (lambda X0, VX: (X0*VX + X0**3*(3*X0**2*VX))/sqrt(X0**2 + X0**6))(1, 2), tag='معدلات مرتبطة: جسيم على منحنى'),
]
