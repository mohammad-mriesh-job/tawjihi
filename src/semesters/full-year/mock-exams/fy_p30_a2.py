"""Full-year mock paper 30, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20 uses, written with a ministry
template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F30Q11 = [(0, 2), (1, 4), (4, 4), (6, 0)]       # f30q11: graph of f; horizontal on [1, 4], so f(2) = 4 and f'(2) = 0
G30Q11 = [(0, 1), (4, 5), (6, 3)]               # f30q11: graph of g; g(2) = 3 on the rising piece of slope 1
F30Q13 = sqrt(exp(4*x) + 1)                     # f30q13: f(x)
F30Q14 = x**2 - 3                               # f30q14: f(x), composed with itself
C30Q16 = 3*x**2 - 2*x*y + y**2                  # f30q16: the left side of the relation (= 12)


def fig_roads30():
    """two perpendicular roads (f30q18, 2023 #11 style): car A on the east road moving away from the junction O, truck B on the north
    road moving toward O, the distance D between them dashed; generic lengths x, y (the moment's values are in the stem only)."""
    def draw(fig, ax):
        ax.set_aspect('equal'); ax.axis('off')
        ax.plot([-1.0, 7.4], [0, 0], color='#888888', lw=7, solid_capstyle='butt', zorder=1)
        ax.plot([0, 0], [-1.0, 6.4], color='#888888', lw=7, solid_capstyle='butt', zorder=1)
        ax.plot([-1.0, 7.4], [0, 0], color='white', lw=0.8, ls=(0, (4, 4)), zorder=2)
        ax.plot([0, 0], [-1.0, 6.4], color='white', lw=0.8, ls=(0, (4, 4)), zorder=2)
        xa, yb = 4.5, 3.8
        ax.add_patch(plt_rect30((xa - 0.35, -0.2), 0.7, 0.4, '#1f5fbf'))
        ax.add_patch(plt_rect30((-0.22, yb - 0.4), 0.44, 0.8, '#d04a1a'))
        ax.plot([xa, 0], [0, yb], color='#333333', lw=1.3, ls='--', zorder=4)
        ax.annotate('', (xa + 1.5, 0.55), (xa + 0.3, 0.55), arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.5))
        ax.annotate('', (-0.55, yb - 1.6), (-0.55, yb - 0.3), arrowprops=dict(arrowstyle='-|>', color='#d04a1a', lw=1.5))
        ax.text(xa - 0.1, -0.75, r'$A$', fontsize=12, color='#1f5fbf')
        ax.text(0.35, yb + 0.05, r'$B$', fontsize=12, color='#d04a1a')
        ax.text(-0.55, -0.7, r'$O$', fontsize=12)
        ax.annotate('', (0, -1.25), (xa, -1.25), arrowprops=dict(arrowstyle='<->', color='#333333', lw=0.9))
        ax.text(xa/2 - 0.1, -1.75, r'$x$', fontsize=12)
        ax.annotate('', (-1.25, 0), (-1.25, yb), arrowprops=dict(arrowstyle='<->', color='#333333', lw=0.9))
        ax.text(-1.75, yb/2 - 0.1, r'$y$', fontsize=12)
        ax.text(xa/2 + 0.25, yb/2 + 0.25, r'$D$', fontsize=12)
        ax.set_xlim(-2.0, 7.6); ax.set_ylim(-2.0, 6.5)
    return draw


def plt_rect30(xy, w_, h_, col):
    """a small filled rectangle (a vehicle seen from above) for fig_roads30."""
    from matplotlib.patches import Rectangle
    return Rectangle(xy, w_, h_, color=col, zorder=5)


A30_2 = [
# ---------------- unit 3
# [6e] 2024s #10 (b^(kx) with the value f'(a) given -> a): a FRACTIONAL base, (1/3)^(2x) with f'(a) = 18 ln(1/3), so a is negative (a = -1)
# (published: 5^(-2x), 3^(2x - 1); f4q10: 2^(4x) with 64 ln 2 -> 1); options = sign ((1/3)^(2a) = 9 = 3^2 solved as 2a = 2) x the exponent 2a not
# halved (-2), a sign x magnitude grid as the model
Q('f30q9', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان $f'(a)=18\ln\frac{1}{3}$ ، فإنّ قيمة الثابت $a$ هي:", (r'\left(\frac{1}{3}\right)^{2x}', R(1, 3)**(2*x))),
  [O('-1', -1), O('1', 1), O('-2', -2), O('2', 2)],
  r"$f'(x)=2\left(\frac13\right)^{2x}\ln\frac13$ ، فإنّ $2\left(\frac13\right)^{2a}\ln\frac13=18\ln\frac13$" "\n"
  r"$\left(\frac13\right)^{2a}=9 \Rightarrow 3^{-2a}=3^{2} \Rightarrow -2a=2 \Rightarrow a=-1$",
  truth=lambda: solve(diff(R(1, 3)**(2*x), x).subs(x, X) - 18*log(R(1, 3)), X)[0], tag='مشتقة الاقتران الأسي'),
# [6j1] 2023 #3: instants of rest of a cubic s(t), v = 0 has integer roots; here a NEGATIVE leading coefficient and a constant term (the particle
# does not start at the origin), -t^3 + 12t^2 - 45t + 10, v = -3(t - 3)(t - 5) (published and used, rest at: 1 and 6, 2 and 3, 1 and 3, 1 and 5,
# 2 and 4, 3 and 7, 4 and 8, always a positive leading coefficient); options = pairs of times as the model (the zero t = 4 of a(t) mixed in;
# 1, 15 = factors of 15 with the wrong sum when factoring t^2 - 8t + 15)
Q('f30q10', U3[1], 'easy',
  F(r"يُمثّل الاقتران: $s(t)=«0»$ ، $t\ge0$ موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. ما قيم $t$ بالثواني التي يكون عندها الجسم في حالة سكون لحظي؟", (r'-t^{3}+12t^{2}-45t+10', -t**3+12*t**2-45*t+10)),
  [O(r'3,\ 5', S_(3, 5), 'set'), O(r'3,\ 4', S_(3, 4), 'set'), O(r'4,\ 5', S_(4, 5), 'set'), O(r'1,\ 15', S_(1, 15), 'set')],
  r"$v(t)=-3t^2+24t-45=-3(t^2-8t+15)=-3(t-3)(t-5)$" "\n" r"$v(t)=0 \Rightarrow t=3,\ t=5$",
  truth=lambda: FiniteSet(*solve(diff(-t**3+12*t**2-45*t+10, t), t)), tag='الحركة: اتجاه الحركة والسكون'),
# [7c5] 2026r #3 (h = f/(g + c) from two graphs, g horizontal at a, so one term of the quotient rule vanishes): the other arrangement, the
# horizontal graph in the NUMERATOR, h = (f - 1)/g at x = 2 with f'(2) = 0, so only the term -(f - 1) g' survives (published: f/(g + 2) at 2,
# f/g twice; f3q11: f/(g + 3) at 3, f18q11: f/(g - 1) at 4, all with g horizontal); options = sign (the numerator of the quotient rule in the
# reversed order) x g(2)^2 vs g(2) in the denominator
Q('f30q11', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=\dfrac{f(x)-1}{g(x)}$ ، فإنّ $h'(2)$ هي:",
  [O(r'-\frac{1}{3}', -R(1, 3)), O(r'\frac{1}{3}', R(1, 3)), O('-1', -1), O('1', 1)],
  r"من الشكل: $f(2)=4$ ، $f'(2)=0$ (قطعة أفقية) ، $g(2)=3$ ، $g'(2)=1$" "\n"
  r"$h'(2)=\dfrac{f'(2)g(2)-\big(f(2)-1\big)g'(2)}{\big(g(2)\big)^2}=\dfrac{0-3\times1}{9}=-\dfrac13$",
  truth=lambda: (lambda fv, fs, gv, gs: (fs(2)*gv(2) - (fv(2) - 1)*gs(2))/gv(2)**2)(*pw(F30Q11), *pw(G30Q11)),
  figure=figure('f30q11', draw_two(F30Q11, G30Q11, 6, 5, (1.2, 4.3), (4.3, 5.25)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [n30-12] NEW (not in papers 1-10; another form in f17q11): the product rule for THREE factors (applied twice), f'(pi) of x e^x cos x; source: the 2008 book, product
# rule (a product of more than two functions); template 2023 #2 (product rule, a linear factor times a trig function) asked at a special angle
# as 2026r #1; options = sign (cos pi = -1 kept or taken as +1) x the term e^x cos x from (x)' = 1 kept or dropped
Q('f30q12', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(\pi)$ هي:", (r'x\,e^{x}\cos x', x*exp(x)*cos(x))),
  [O(r'-(1+\pi)e^{\pi}', -(1+pi)*exp(pi)), O(r'(1+\pi)e^{\pi}', (1+pi)*exp(pi)), O(r'-\pi e^{\pi}', -pi*exp(pi)), O(r'\pi e^{\pi}', pi*exp(pi))],
  r"$f'(x)=e^x\cos x+x\,e^x\cos x-x\,e^x\sin x$" "\n"
  r"$f'(\pi)=e^{\pi}(-1)+\pi e^{\pi}(-1)-\pi e^{\pi}(0)=-(1+\pi)e^{\pi}$",
  truth=Dx(x*exp(x)*cos(x)).subs(x, pi), tag='مشتقة الضرب'),
# [8b] 2023 #6 (f'(x) of sqrt(ln x) written through f(x)): an EXPONENTIAL under the root, sqrt(e^(4x) + 1) (published, all with ln x inside:
# sqrt(1 - ln x), sqrt(2 + 3 ln x), sqrt(6 + ln x), sqrt(2 ln x)); options = the chain factor 4 of e^(4x) kept or lost x the 1/2 of the root
# kept or lost
Q('f30q13', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'\sqrt{e^{4x}+1}', F30Q13)),
  [OptF(r'\frac{2e^{4x}}{f(x)}', 2*exp(4*x)/F30Q13, F30Q13), OptF(r'\frac{e^{4x}}{2f(x)}', exp(4*x)/(2*F30Q13), F30Q13),
   OptF(r'\frac{4e^{4x}}{f(x)}', 4*exp(4*x)/F30Q13, F30Q13), OptF(r'\frac{e^{4x}}{f(x)}', exp(4*x)/F30Q13, F30Q13)],
  r"$f'(x)=\dfrac{1}{2\sqrt{e^{4x}+1}}\cdot4e^{4x}=\dfrac{2e^{4x}}{\sqrt{e^{4x}+1}}=\dfrac{2e^{4x}}{f(x)}$",
  truth=Dx(F30Q13), tag='مشتقة الاقتران الأسي'),
# [n30-14] NEW (not in papers 1-10; another form in f11q15): the chain rule on f composed with ITSELF, (f o f)'(2) for f(x) = x^2 - 3 (f(2) = 1, so f' is needed at 1
# and at 2); source: the 2008 book, chain rule ((f o g)'(a) with g = f); template 2025s #9 ((f o g)'(a) = f'(g(a)) g'(a)); options = f' evaluated
# at f(2) = 1 or at 2 x the chain factor f'(2) kept or lost
Q('f30q14', U3[3], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $(f\circ f)'(2)$ هي:", (r'x^{2}-3', F30Q14)),
  [O('8', 8), O('16', 16), O('2', 2), O('4', 4)],
  r"$(f\circ f)'(2)=f'\big(f(2)\big)\cdot f'(2)$ ، و $f(2)=1$ ، $f'(x)=2x$" "\n" r"$(f\circ f)'(2)=f'(1)\cdot f'(2)=2\times4=8$",
  truth=Dx(F30Q14.subs(x, F30Q14)).subs(x, 2), tag='قاعدة السلسلة من قيم معطاة'),
# [8f1] 2026 #13: log base a of (c + ln x), asked at x = 1/e (new): ln(1/e) = -1 SUBTRACTS from c and 1/x = e moves e to the numerator,
# log_2(8 + ln x) (published (a, c): (5, 1), (2, 3), (3, 2) model, (2, 4) at e^2, (2, 5), (5, 6) at 1, (2, 7) at e^2, (7, 9) at e; c = 8 is new);
# options = e vs 1/e x the factor (c - 1) = 7 vs (c + 1) = 9 (ln(1/e) taken as +1), as the model
Q('f30q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{1}{e}\right)$ هي:", (r'\log_{2}(8+\ln x)', log(8+log(x), 2))),
  [O(r'\frac{e}{7\ln 2}', E/(7*log(2))), O(r'\frac{1}{7e\ln 2}', 1/(7*E*log(2))), O(r'\frac{e}{9\ln 2}', E/(9*log(2))), O(r'\frac{1}{9e\ln 2}', 1/(9*E*log(2)))],
  r"$f'(x)=\dfrac{1}{(8+\ln x)\ln2}\cdot\dfrac1x$ ، و $\ln\frac1e=-1$" "\n" r"$f'\left(\frac1e\right)=\dfrac{1}{(8-1)\ln2}\cdot e=\dfrac{e}{7\ln2}$",
  truth=diff(log(8+log(x), 2), x).subs(x, 1/E), tag='مشتقة اللوغاريتم لأساس غير e'),
# [l4h] E (expected; WB u3-l4 #16: x^2 + xy + y^2 = 7, its x-intercepts and the tangents there), template 2026 #17 (tangent to an implicit curve
# at a point): another question on the same object, the EQUATION of the tangent at the positive x-intercept of 3x^2 - 2xy + y^2 = 12 (x = 2);
# a negative xy term gives a positive slope 3 (published: the common slope at both intercepts of 2x^2 + 3xy + 2y^2 = 8, 4x^2 + 3xy + 2y^2 = 16,
# 3x^2 + xy + y^2 = 12); options = slope sign x reciprocal, every line through (2, 0)
Q('f30q16', U3[4], 'medium',
  F(r"معادلة المماس لمنحنى العلاقة: $«0»=12$ عند نقطة تقاطعه مع الجزء الموجب من المحور $x$ هي:", (r'3x^{2}-2xy+y^{2}', C30Q16)),
  [O(r'y=3x-6', 3*x-6, 'eq'), O(r'y=-3x+6', -3*x+6, 'eq'), O(r'y=\frac{1}{3}x-\frac{2}{3}', x/3-R(2, 3), 'eq'), O(r'y=-\frac{1}{3}x+\frac{2}{3}', -x/3+R(2, 3), 'eq')],
  r"عند $y=0$: $3x^2=12 \Rightarrow x=2$ (الجزء الموجب) ، والنقطة $(2,\,0)$" "\n"
  r"$6x-2y-2x\dfrac{dy}{dx}+2y\dfrac{dy}{dx}=0$ ، وعند $(2,\,0)$: $12-4\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=3$" "\n"
  r"$y-0=3(x-2) \Rightarrow y=3x-6$",
  truth=lambda: expand(imp(C30Q16 - 12, (2, 0))*(x - 2)), tag='مماس منحنى علاقة ضمنية'),
# [l4i] E (expected; WB u3-l4 #12), template 2026 #16: d2y/dx2 of an ELLIPSE with the coefficient on x^2, 2x^2 + y^2 = 3 at (1, 1) (published and
# used: the circles x^2 + y^2 = 10, 5, the ellipse x^2 + 4y^2 = 8, the hyperbola x^2 - y^2 = 3, the parabola y^2 = 4x); y' = -2x/y = -2, so (y')^2 = 4
# outweighs the constant 2; options = list as f10q17 (the term (y')^2 dropped, its sign, the overall sign)
Q('f30q17', U3[4], 'hard',
  F(r"إذا كان: $«0»=3$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عند النقطة $(1,\,1)$ تساوي:", (r'2x^{2}+y^{2}', 2*x**2+y**2)),
  [O('-6', -6), O('-2', -2), O('2', 2), O('6', 6)],
  r"$4x+2y\,y'=0$ ، أي $2x+y\,y'=0$ ، وعند $(1,\,1)$: $y'=-\dfrac{2x}{y}=-2$" "\n"
  r"باشتقاق $2x+y\,y'=0$ مرة أخرى: $2+(y')^2+y\,y''=0 \Rightarrow 2+4+y''=0 \Rightarrow y''=-6$",
  truth=imp(2*x**2+y**2-3, (1, 1), order=2), tag='المشتقة الثانية بالاشتقاق الضمني'),
# [n30-18] NEW (not in papers 1-20): BOTH vehicles move (both legs of the right triangle change), car A away from the junction at 30 km/h and
# truck B toward it at 60 km/h, at the moment x = 6 km, y = 8 km (D = 10 km); source: the 2008 book, related rates (two moving objects);
# template 2023 #11 (two perpendicular roads, the rate of a distance; there one object moves and the other point is fixed), figure as 2025 #12;
# options = the approaching truck's rate taken negative or positive x D^2 = x^2 + y^2 differentiated with the 2 kept on both sides or dropped
# on the right only (divided by 2D)
Q('f30q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي طريقين متعامدين يتقاطعان عند النقطة $O$. تتحرّك سيارة $A$ شرقًا مبتعدةً عن $O$ بسرعة $30\ \text{km/h}$ ، وتتحرّك شاحنة $B$ جنوبًا مقتربةً من $O$ بسرعة $60\ \text{km/h}$. معدّل تغيّر المسافة $D$ بين المركبتين لحظة كانت $A$ على بُعد $6\ \text{km}$ من $O$ ، و $B$ على بُعد $8\ \text{km}$ منها هو:",
  [O('-30', -30, units='km/h'), O('66', 66, units='km/h'), O('-15', -15, units='km/h'), O('33', 33, units='km/h')],
  r"$D^2=x^2+y^2$ ، و $\dfrac{dx}{dt}=30$ ، $\dfrac{dy}{dt}=-60$ (المسافة $y$ تتناقص) ، و $D=\sqrt{36+64}=10$" "\n"
  r"$2D\dfrac{dD}{dt}=2x\dfrac{dx}{dt}+2y\dfrac{dy}{dt} \Rightarrow 10\dfrac{dD}{dt}=6(30)+8(-60)=-300 \Rightarrow \dfrac{dD}{dt}=-30\ \text{km/h}$",
  truth=lambda: (lambda X0, Y0, VX, VY: (X0*VX + Y0*VY)/sqrt(X0**2 + Y0**2))(6, 8, 30, -60),
  figure=figure('f30q18', fig_roads30(), 3.2, 2.9), tag='معدلات مرتبطة: نظرية فيثاغورس'),
]
