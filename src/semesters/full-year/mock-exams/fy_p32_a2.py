"""Full-year mock paper 32, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that papers 1-30 do not
ask (BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
S32Q9 = 18*t - t**3                              # f32q9: position; v(3) = -9 < 0 while s(3) = 27 > 0
F32Q10 = [(0, -1), (4, 7), (6, 6)]               # f32q10: graph of f; rising piece of slope 2 on [0, 4], f(3) = 5
G32Q10 = [(0, 2), (1, 4), (4, -2), (6, 0)]       # f32q10: graph of g; falling piece of slope -2 on [1, 4], crosses the x-axis at x = 3
F32Q11 = log(x)**2                               # f32q11: f(x); x^2 f'' + x f' = x (x f')' = x (2 ln x)' = 2
C32Q15 = 3**x*log(y) - log(x*y)                  # f32q15: the relation 3^x ln y = ln(xy), written as C = 0
C32Q16 = sqrt(x)*y**3 - 16                       # f32q16: the relation sqrt(x) y^3 = 16


def fig_two32(fpts, gpts, xr, yr, flabel, glabel):
    """two piecewise-linear graphs on a grid that goes below the x-axis (f32q10; draw_two starts the y-axis at 0)."""
    def draw(fig, ax):
        axes_style(ax, (xr[0] - 0.6, xr[1] + 0.6), (yr[0] - 0.6, yr[1] + 0.8), grid=True)
        ax.set_xticks(range(xr[0], xr[1] + 1)); ax.set_yticks(range(yr[0], yr[1] + 1)); ax.tick_params(labelsize=8)
        ax.plot(*zip(*fpts), color='#1f5fbf', lw=2); ax.plot(*zip(*gpts), color='#d04a1a', lw=2)
        ax.text(*flabel, r'$f(x)$', color='#1f5fbf', fontsize=12)
        ax.text(*glabel, r'$g(x)$', color='#d04a1a', fontsize=12)
    return draw


def cube_side32():
    """f32q17: the side s of a cube with V' = 3 s^2 s' = 150 and S' = 12 s s' = 60 at the same instant (both unknowns solved)."""
    s_, r_ = symbols('s_32 r_32', positive=True)
    sol = solve([diff(s_**3, s_)*r_ - 150, diff(6*s_**2, s_)*r_ - 60], [s_, r_], dict=True)
    return sol[0][s_]


def pulley_speed32(L_, H_, a0, va):
    """f32q18: carts A and B on the ground tied by a rope of length L_ over a pulley at height H_ above Q; A is a0 from Q and moves
    away at va. B's distance from Q as a function of time, b(t) = sqrt((L_ - sqrt(a(t)^2 + H_^2))^2 - H_^2); the speed of approach is
    -b'(0)."""
    a_t = a0 + va*t
    b_t = sqrt((L_ - sqrt(a_t**2 + H_**2))**2 - H_**2)
    return -diff(b_t, t).subs(t, 0)


def fig_pulley32():
    """f32q18 (book S1 p. 147 Ex 22 style): pulley P above the point Q on the ground, the rope from cart A up to P and down to cart B,
    PQ dashed and labelled 12 m, the ground distances x = QA and y = QB, arrows: A moves away from Q, B moves toward Q (both to the
    left). Drawn about to scale (16 : 9 : 12), the moment's distances are in the stem only."""
    def draw(fig, ax):
        from matplotlib.patches import Circle, Rectangle
        ax.set_aspect('equal'); ax.axis('off')
        H, xa, xb = 4.8, 6.4, 3.6
        ax.plot([-xa - 1.6, xb + 1.6], [0, 0], color='#555555', lw=1.3)
        for xh_ in np.arange(-xa - 1.5, xb + 1.6, 0.4):
            ax.plot([xh_, xh_ - 0.18], [0, -0.16], color='#999999', lw=0.7)
        ax.plot([-0.9, 0.9], [H + 0.75, H + 0.75], color='#6b4f3a', lw=4, solid_capstyle='butt')
        ax.plot([0, 0], [H + 0.75, H + 0.3], color='#6b4f3a', lw=1.5)
        ax.add_patch(Circle((0, H), 0.3, fc='#dddddd', ec='#333333', lw=1.2, zorder=4))
        ax.plot(0, H, 'o', color='#333333', ms=2.5, zorder=5)
        ax.plot([0, 0], [0, H - 0.3], color='#333333', lw=1, ls='--')
        for cx_, col in ((-xa, '#1f5fbf'), (xb, '#d04a1a')):
            ax.add_patch(Rectangle((cx_ - 0.6, 0.18), 1.2, 0.55, color=col, zorder=3))
            for wx_ in (cx_ - 0.35, cx_ + 0.35):
                ax.add_patch(Circle((wx_, 0.13), 0.13, color='#333333', zorder=4))
        ax.plot([-xa, 0], [0.73, H], color='#333333', lw=1.3)
        ax.plot([xb, 0], [0.73, H], color='#333333', lw=1.3)
        ax.text(0.4, H + 0.05, r'$P$', fontsize=12)
        ax.text(-0.15, -0.75, r'$Q$', fontsize=12)
        ax.text(-xa - 1.35, 0.3, r'$A$', fontsize=12, color='#1f5fbf')
        ax.text(xb + 0.75, 0.3, r'$B$', fontsize=12, color='#d04a1a')
        ax.text(0.15, H/2 - 0.3, r'$12\ \mathrm{m}$', fontsize=10)
        ax.annotate('', (-xa - 1.4, 1.25), (-xa - 0.2, 1.25), arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.5))
        ax.annotate('', (xb + 0.2, 1.25), (xb + 1.4, 1.25), arrowprops=dict(arrowstyle='-|>', color='#d04a1a', lw=1.5))
        ax.annotate('', (-xa, -1.15), (0, -1.15), arrowprops=dict(arrowstyle='<->', color='#333333', lw=0.9))
        ax.text(-xa/2 - 0.1, -1.7, r'$x$', fontsize=12)
        ax.annotate('', (0, -1.15), (xb, -1.15), arrowprops=dict(arrowstyle='<->', color='#333333', lw=0.9))
        ax.text(xb/2 - 0.1, -1.7, r'$y$', fontsize=12)
        ax.set_xlim(-xa - 1.8, xb + 1.8); ax.set_ylim(-2.0, H + 1.0)
    return draw


A32_2 = [
# ---------------- unit 3
# [bg3.1-4] BOOK gap (not in papers 1-30): the SPEED «السرعة القياسية» |v(t)| at an instant where v < 0 while s > 0 (the particle moves in the negative
# direction on the positive side of the origin), s(t) = 18t - t^3 at t = 3: v(3) = -9, s(3) = 27; book S1 p. 86 «مفهوم أساسي» (speed = |v(t)|), p. 87
# Ex 5 (3) (v(5) = -15 while s(5) = 25); template 2024s #4 (a cubic s(t), a velocity at an instant; f7q10 had the speed as a distractor of the
# velocity, here the speed is asked and the velocity is a distractor); options = |v| vs v (sign) x the first vs the second derivative (a(3) = -18)
Q('f32q9', U3[1], 'easy',
  F(r"يتحرّك جُسيم في مسار مستقيم، ويُعطى موقعه بالاقتران: $s(t)=«0»$ ، $t\ge0$ ، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. السرعة القياسية للجُسيم عندما $t=3$ هي:",
    (r'18t-t^{3}', S32Q9)),
  [O('9', 9, units='m/s'), O('-9', -9, units='m/s'), O('18', 18, units='m/s'), O('-18', -18, units='m/s')],
  r"$v(t)=s'(t)=18-3t^2 \Rightarrow v(3)=18-27=-9\ \text{m/s}$ (الجُسيم يتحرّك في الاتجاه السالب)" "\n"
  r"السرعة القياسية هي القيمة المطلقة للسرعة المتجهة: $|v(3)|=|-9|=9\ \text{m/s}$",
  truth=Abs(diff(S32Q9, t).subs(t, 3)), tag='الحركة: السرعة والتسارع'),
# [7c1] 2024s #5 (h = f g from two piecewise-linear graphs, h'(a)): here x = 3 is where g CROSSES the x-axis (g(3) = 0 on its falling piece of slope -2),
# so the term f'(3) g(3) vanishes and h'(3) = f(3) g'(3) (published points 3, 1, 1, 1; f5q12 at 2, f19q12 at 3 with g(3) = -1, f25q11 at 5 with f
# falling: all four readings nonzero); options = sign of g'(3) (the falling piece read as rising) x the product rule vs the product of the slopes
# f'(3) g'(3), a sign x magnitude grid as 2026 #14
Q('f32q10', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f(x)\,g(x)$ ، فإنّ $h'(3)$ هي:",
  [O('-10', -10), O('10', 10), O('-4', -4), O('4', 4)],
  r"$h'(x)=f'(x)g(x)+f(x)g'(x)$ ، ومن الشكل: $f(3)=5$ ، $f'(3)=2$ ، $g(3)=0$ ، $g'(3)=-2$" "\n"
  r"$h'(3)=(2)(0)+(5)(-2)=-10$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(3)*gv(3) + fv(3)*gs(3))(*pw(F32Q10), *pw(G32Q10)),
  figure=figure('f32q10', fig_two32(F32Q10, G32Q10, (0, 6), (-2, 7), (4.8, 6.95), (0.15, 4.25)), 3.6, 3.8), tag='المشتقة من التمثيل البياني'),
# [bg3.2-2] BOOK gap (not in papers 1-30): a combination of f'' and f' whose coefficients are POWERS of x simplifies to a constant, x^2 f'' + x f' = 2
# for f = (ln x)^2 (it is x (x f')' and x f' = 2 ln x); book S1 p. 105 Ex 40 (x^4 f'' + 4x^3 f' + 2x^2 f + 1 for ln x / x^2, after Ex 39); template 2026 #11
# (a combination of f'' and f' in which the terms cancel; f25q12: sign x the combination vs f'' alone); a power of ln x, not a quotient ln x / x^n:
# those are the f'' items of code l2e (u3e6q5 4 ln x / x, f8q12 ln x / x^2, f26q11 (1 + ln x)/x); options = the 2 of the power in f' kept or lost
# (1) x the combination vs the term x^2 f'' alone (x f' forgotten: 2 - 2 ln x; both: 1 - ln x)
Q('f32q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، فإنّ قيمة المقدار: $x^{2}f''(x)+x\,f'(x)$ هي:", (r'(\ln x)^{2}', F32Q11)),
  [O('2', 2), O('1', 1), O(r'2-2\ln x', 2-2*log(x)), O(r'1-\ln x', 1-log(x))],
  r"$f'(x)=2\ln x\cdot\dfrac1x=\dfrac{2\ln x}{x}$ ، $f''(x)=\dfrac{\frac2x\cdot x-2\ln x}{x^2}=\dfrac{2-2\ln x}{x^2}$" "\n"
  r"$x^2f''(x)+x\,f'(x)=(2-2\ln x)+2\ln x=2$",
  truth=simplify(x**2*diff(F32Q11, x, 2) + x*diff(F32Q11, x)), tag='المشتقات العليا وتراكيبها'),
# [8f1] 2026 #13: f'(e) of log_a(c + ln x); earlier uses: f2q13 (log_2(5 + ln x) at e), f5q13 (log_5(6 + ln x) at 1), f20q13 (log_7(9 + ln x) at e),
# f30q15 (log_2(8 + ln x) at 1/e); here ln x is SUBTRACTED, log_5(3 - ln x) at e: the chain factor is -1/x, the slope is negative and 3 - ln e = 2
# (every earlier use and the published (a, c) have c + ln x); options = e vs 1/e x ln 25 vs ln 125 (ln e forgotten: 3 ln 5), as the model, all four
# with the minus of (-ln x)'
Q('f32q12', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(e)$ هي:", (r'\log_{5}(3-\ln x)', log(3-log(x), 5))),
  [O(r'-\frac{1}{e\ln 25}', -1/(E*log(25))), O(r'-\frac{e}{\ln 25}', -E/log(25)), O(r'-\frac{1}{e\ln 125}', -1/(E*log(125))),
   O(r'-\frac{e}{\ln 125}', -E/log(125))],
  r"$f'(x)=\dfrac{1}{(3-\ln x)\ln5}\cdot\left(-\dfrac1x\right)$ ، و $\ln e=1$" "\n"
  r"$f'(e)=\dfrac{1}{(3-1)\ln5}\cdot\left(-\dfrac1e\right)=-\dfrac{1}{2e\ln5}=-\dfrac{1}{e\ln25}$",
  truth=diff(log(3-log(x), 5), x).subs(x, E), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8d2] 2023 #8 (parametric with a constant dy/dx: x = tan^2 t, y = sec^2 t): a LOGARITHMIC pair, x = ln 4t, y = ln t^2, where dx/dt = 1/t and
# dy/dt = 2/t, so dy/dx = 2 (y = 2x - 2 ln 4 is a line, as sec^2 t = 1 + tan^2 t makes the model's curve a line; published: tan^2/sec^2, cot^2/csc^2;
# f1q13: 3 sin^2 t, 2 cos^2 t; f21q13: cos 2t, 3 sin^2 t, all trigonometric); options = the chain factor 4 of ln 4t kept or lost (8) x the chain factor
# 2t of ln t^2 kept or lost (1/t; both: 4/t), two constants and two functions of t as f1q13
Q('f32q13', U3[3], 'easy',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، حيث: $t>0$ ، فإنّ $\dfrac{dy}{dx}$ تساوي:",
    (r'\ln 4t', log(4*t)), (r'\ln t^{2}', log(t**2))),
  [O('2', 2), O('8', 8), O(r'\frac{1}{t}', 1/t), O(r'\frac{4}{t}', 4/t)],
  r"$\dfrac{dx}{dt}=\dfrac{4}{4t}=\dfrac1t$ ، $\dfrac{dy}{dt}=\dfrac{2t}{t^2}=\dfrac2t$" "\n" r"$\dfrac{dy}{dx}=\dfrac{2/t}{1/t}=2$",
  truth=simplify(diff(log(t**2), t)/diff(log(4*t), t)), tag='مشتقة المعادلات الوسيطية'),
# [8j] 2025s #9 ((f o g)'(a) from a list of four values, one a decoy): another question on the same object, the composite's derivative h'(2) = 24 is
# GIVEN and f'(g(2)) = f'(4) is asked (divide by g'(2) = -3), f'(2) = 7 the decoy (published and f9q15, f14q15: h'(a) asked, decoys f(3), f'(-1),
# f'(3); u3e10q7: a = 1, g(1) = 3, g'(1) = 4; m8q18: g(f(x)) with g'(3)); options = divided by g'(2) or by the value g(2) = 4 (value and derivative
# of g confused) x the sign of g'(2) kept or lost
Q('f32q14', U3[3], 'easy',
  r"إذا كان: $h(x)=(f\circ g)(x)$ ، وكان: $g(2)=4$ ، $g'(2)=-3$ ، $f'(2)=7$ ، $h'(2)=24$ ، فإنّ $f'(4)$ هي:",
  [O('-8', -8), O('8', 8), O('6', 6), O('-6', -6)],
  r"$h'(x)=f'\big(g(x)\big)\cdot g'(x) \Rightarrow h'(2)=f'\big(g(2)\big)\cdot g'(2)=f'(4)\cdot(-3)$" "\n"
  r"$24=-3f'(4) \Rightarrow f'(4)=-8$",
  truth=lambda: (lambda fp4: solve(fp4*diff(4 - 3*(x - 2), x) - 24, fp4)[0])(Symbol('fp4_32')), tag='قاعدة السلسلة من قيم معطاة'),
# [9a1] 2026 #16: a^x ln y = (an expression in x and y), the point found from y = 1; earlier uses: f4q16 (3^x ln y = y - x), f6q16 (6^x ln y = x/y - 2),
# f19q16 (ln y + 2^x = xy + 1 at x = 0), f24q17 (2^x ln y = sqrt x - y); here the right side is the LOGARITHM of a product, 3^x ln y = ln(xy) (the
# ln(xy) of 2024 #9): y = 1 gives ln x = 0, x = 1 at once, and the y'/y of ln(xy) is the second y'-term (published right sides x/y - 1, xy - 1,
# x - y^2, x/y - y + 1); options = unit fractions as the model (the y'/y of ln(xy) dropped: 1/3; y' moved without its sign: 1/4) and 0 (ln(xy)
# differentiated as y'/y alone, the 1/x lost)
Q('f32q15', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عندما $y=1$ هو:", (r'3^{x}\ln y', 3**x*log(y)), (r'\ln(xy)', log(x*y))),
  [O(r'\frac{1}{2}', R(1, 2)), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{1}{4}', R(1, 4)), O('0', 0)],
  r"$y=1 \Rightarrow 3^x\ln1=\ln x \Rightarrow \ln x=0 \Rightarrow x=1$" "\n"
  r"$3^x\ln3\cdot\ln y+3^x\cdot\dfrac{y'}{y}=\dfrac{1}{x}+\dfrac{y'}{y}$ ، وعند $(1,\,1)$: $3y'=1+y' \Rightarrow 2y'=1 \Rightarrow y'=\dfrac12$",
  truth=lambda: imp(C32Q15, (solve(C32Q15.subs(y, 1), x)[0], 1)), tag='الاشتقاق الضمني عند نقطة'),
# [l4a] E (expected; WB u3-l4 #1: x^3 y^3 = 144), template 2026 #16: a ROOT factor, sqrt(x) y^3 = 16 at (4, 2), so dy/dx = -y/(6x) (the 1/2 of the root's
# derivative meets the 3 of y^3; published: x^3 y^3 = 125 at (1, 5); f9q17: x^2 y^2 = 225 at (-5, 3); f13q16: x^4 y^4 = 16 as an expression; f23q16:
# x^2 y^3 = 72 at (3, 2), all with integer powers); options = sign x the 2 of (sqrt x)' = 1/(2 sqrt x) kept or lost (-1/6)
Q('f32q16', U3[4], 'easy',
  F(r"إذا كان: $«0»=16$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(4,\,2)$ هي:", (r'\sqrt{x}\,y^{3}', sqrt(x)*y**3)),
  [O(r'-\frac{1}{12}', -R(1, 12)), O(r'\frac{1}{12}', R(1, 12)), O(r'-\frac{1}{6}', -R(1, 6)), O(r'\frac{1}{6}', R(1, 6))],
  r"$\dfrac{y^3}{2\sqrt x}+\sqrt x\cdot3y^2\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{y^3}{2\sqrt x\cdot3\sqrt x\,y^2}=-\dfrac{y}{6x}$" "\n"
  r"عند $(4,\,2)$: $\dfrac{dy}{dx}=-\dfrac{2}{24}=-\dfrac{1}{12}$",
  truth=imp(C32Q16, (4, 2)), tag='الاشتقاق الضمني عند نقطة'),
# [bg3.5-2] BOOK gap (not in papers 1-30): two rates of ONE solid at the same instant give its dimension: a cube whose volume grows at 150 cm^3/min
# while its total surface area grows at 60 cm^2/min -> the side s = 4 (dV/dt)/(dS/dt) = 10 cm (papers 1-30 go from one rate to the other at a GIVEN
# dimension: f23q18 sphere, f12q18 cube after a time); book S1 p. 148 unit test MCQ 8 (24 cm^3/min and 12 cm^2/min -> 8 cm); template 2024 #12 (a growing
# cube, cm^3/min, units in the options); options = the 3 of (s^3)' kept or lost (30) x the 2 of (6 s^2)' kept or lost (5; both lost: 15)
Q('f32q17', U3[5], 'medium',
  r"مكعّب يتمدّد محافظًا على شكله، فإذا كان حجمه يزداد بمعدّل $150\ \text{cm}^3\text{/min}$ ، وكانت مساحة سطحه الكلية تزداد بمعدّل $60\ \text{cm}^2\text{/min}$ في اللحظة نفسها، فإنّ طول ضلع المكعّب في تلك اللحظة هو:",
  [O('10', 10, units='cm'), O('30', 30, units='cm'), O('5', 5, units='cm'), O('15', 15, units='cm')],
  r"$V=s^3 \Rightarrow \dfrac{dV}{dt}=3s^2\dfrac{ds}{dt}$ ، $S=6s^2 \Rightarrow \dfrac{dS}{dt}=12s\dfrac{ds}{dt}$" "\n"
  r"بالقسمة: $\dfrac{150}{60}=\dfrac{3s^2}{12s}=\dfrac{s}{4} \Rightarrow s=4\times2.5=10\ \text{cm}$",
  truth=lambda: cube_side32(), tag='معدلات مرتبطة: مكعب'),
# [bg3.5-10] BOOK gap (not in papers 1-30): two carts tied by ONE rope over a pulley: the two slanted parts of the rope are hypotenuses with a constant
# sum, AP + BP = 35 m, so the speed of B follows from that of A (papers 1-30: one hypotenuse, f16q18 boat and lighthouse, f17q18 two roads); book S1
# p. 147 Ex 22 (rope 12 m, pulley 4 m, A at 3 m, 0.5 m/s); template 2023 #11 (a right triangle with one fixed leg, the rate of the hypotenuse), figure
# as 2026 #18; A at 16 m (AP = 20), B at 9 m (BP = 15), 1.5 m/s -> 2 m/s; options = the factor x/AP of d(AP)/dt kept or lost (2.5) x the factor
# y/BP of d(BP)/dt kept or lost (1.2; both lost: 1.5, the carts' speeds taken equal)
Q('f32q18', U3[5], 'hard',
  r"يُبيّن الشكل الآتي عربتين $A$ و $B$ مربوطتين بحبل طوله $35\ \text{m}$ ، يمرّ ببكرة $P$ مثبّتة على ارتفاع $12\ \text{m}$ فوق النقطة $Q$ الواقعة على الأرض بين العربتين. إذا تحرّكت العربة $A$ مبتعدةً عن $Q$ بسرعة $1.5\ \text{m/s}$ ، فإنّ سرعة اقتراب العربة $B$ من $Q$ لحظة كانت $A$ على بُعد $16\ \text{m}$ من $Q$ هي:",
  [O('2', 2, units='m/s'), D('2.5', 'm/s'), D('1.2', 'm/s'), D('1.5', 'm/s')],
  r"$AP=\sqrt{x^2+144}$ ، $BP=\sqrt{y^2+144}$ ، و $AP+BP=35$ ؛ عند $x=16$: $AP=20$ ، $BP=15$ ، $y=\sqrt{225-144}=9$" "\n"
  r"$\dfrac{x}{AP}\dfrac{dx}{dt}+\dfrac{y}{BP}\dfrac{dy}{dt}=0 \Rightarrow \dfrac{16}{20}(1.5)+\dfrac{9}{15}\dfrac{dy}{dt}=0 \Rightarrow \dfrac{dy}{dt}=-2$ ، فسرعة اقتراب $B$ هي $2\ \text{m/s}$",
  truth=lambda: pulley_speed32(35, 12, 16, R(3, 2)),
  figure=figure('f32q18', fig_pulley32(), 3.8, 2.4), tag='معدلات مرتبطة: نظرية فيثاغورس'),
]
