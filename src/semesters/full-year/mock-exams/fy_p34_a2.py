"""Full-year mock paper 34, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that papers 1-30 do not
ask (BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
S34Q9 = 3*exp(t) - 9*t                           # f34q9: position; v = 3e^t - 9 = 0 at t = ln 3, a = 3e^t = 9 there
S34Q10 = -t**3 + 6*t**2 + 36*t + 4               # f34q10: position; v = -3(t - 6)(t + 2), a = -6t + 12 (zero at t = 2)
F34Q11 = [(0, 4), (4, 0), (6, 2)]                # f34q11: graph of f; f'(2) = -1 on the falling piece
G34Q11 = [(0, -4), (3, -1), (6, -1)]             # f34q11: graph of g, BELOW the x-axis; g(2) = -2, g'(2) = 1 on the rising piece
N34Q13 = 400*sqrt(2*t + 1)                       # f34q13: blood donors of a national campaign after t days; N'(12) = 400/5 = 80
C34Q16 = y**2 - x**3 - 4*x                       # f34q16: y^2 = x^3 + 4x through (2, 4)
C34Q17 = x**2/9 + y**2/3 - 1                     # f34q17: ellipse through (sqrt6, -1) in the 4th quadrant


def fig_two34(fpts, gpts, xr, yr, flabel, glabel):
    """f34q11: two piecewise-linear graphs on a grid that runs below the x-axis (g is negative on the whole drawing, so g(2) < 0)."""
    def draw(fig, ax):
        axes_style(ax, (xr[0] - 0.6, xr[1] + 0.6), (yr[0] - 0.6, yr[1] + 0.8), grid=True)
        ax.set_xticks(range(xr[0], xr[1] + 1)); ax.set_yticks(range(yr[0], yr[1] + 1)); ax.tick_params(labelsize=8)
        ax.set_xlabel('')
        ax.text(xr[1] + 0.45, 0.3, r'$x$', fontsize=11)
        ax.plot(*zip(*fpts), color='#1f5fbf', lw=2)
        ax.plot(*zip(*gpts), color='#d04a1a', lw=2)
        ax.text(*flabel, r'$f(x)$', color='#1f5fbf', fontsize=12)
        ax.text(*glabel, r'$g(x)$', color='#d04a1a', fontsize=12)
    return draw


def fig_lamp34():
    """f34q18 (book S1 p. 141 Ex 4 figure): a lamp L on the ground, 8 m from a straight wall, A the point of the wall nearest to L,
    the turning beam LP and its light spot P on the wall at the distance x from A, theta = angle ALP; drawn at a generic angle
    (about 40 deg), not at the moment's 6 m."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Circle, Rectangle, FancyArrowPatch
        ax.set_aspect('equal'); ax.axis('off')
        D_, th_ = 4.0, math.radians(40)
        X_ = D_*math.tan(th_)
        x0_, x1_ = -1.4, X_ + 1.6
        ax.add_patch(Rectangle((x0_, D_), x1_ - x0_, 0.55, color='#d9b38c', zorder=1))
        for r_, yb_ in enumerate((D_, D_ + 0.275)):
            for xb_ in np.arange(x0_ + (0.3 if r_ else 0), x1_, 0.6):
                ax.plot([xb_, xb_], [yb_, yb_ + 0.275], color='#a0785a', lw=0.7, zorder=2)
        ax.plot([x0_, x1_], [D_ + 0.275, D_ + 0.275], color='#a0785a', lw=0.7, zorder=2)
        ax.plot([x0_, x1_], [D_, D_], color='#6b4f3a', lw=1.6, zorder=3)
        ax.fill([0, X_ - 0.22, X_ + 0.22], [0, D_, D_], color='#f7e08a', alpha=0.75, zorder=2)
        ax.plot([0, X_], [0, D_], color='#e0a000', lw=1.4, zorder=3)
        ax.plot([0, 0], [0, D_], color='#333333', lw=1.1, ls='--', zorder=3)
        ax.add_patch(Circle((X_, D_), 0.16, color='#f5c518', ec='#c08a00', lw=0.8, zorder=5))
        ax.add_patch(Rectangle((-0.2, -0.32), 0.4, 0.3, color='#333333', zorder=5))
        ax.add_patch(Circle((0, 0), 0.14, color='#f5c518', ec='#333333', lw=0.8, zorder=6))
        ax.add_patch(Arc((0, 0), 1.7, 1.7, theta1=90 - math.degrees(th_), theta2=90, color='#d04a1a', lw=1.3, zorder=4))
        ax.text(0.22, 1.0, r'$\theta$', fontsize=12, color='#d04a1a')
        rr_ = 1.75
        ax.add_patch(FancyArrowPatch((rr_*math.cos(math.radians(68)), rr_*math.sin(math.radians(68))),
                                     (rr_*math.cos(math.radians(30)), rr_*math.sin(math.radians(30))),
                                     connectionstyle='arc3,rad=-0.22', arrowstyle='-|>', mutation_scale=10, color='#555555', lw=1.0, zorder=4))
        ax.text(-0.7, -0.55, r'$L$', fontsize=12)
        ax.text(-0.42, D_ - 0.45, r'$A$', fontsize=12)
        ax.text(X_ + 0.25, D_ - 0.45, r'$P$', fontsize=12)
        ax.annotate('', (-0.75, 0), (-0.75, D_), arrowprops=dict(arrowstyle='<->', color='#333333', lw=0.9))
        ax.text(-0.9, D_/2 - 0.1, r'$8\ \mathrm{m}$', fontsize=10, ha='right')
        ax.annotate('', (0, D_ - 0.75), (X_, D_ - 0.75), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=0.9))
        ax.text(X_/2 + 0.05, D_ - 1.2, r'$x$', fontsize=12, color='#1f5fbf')
        ax.set_xlim(-2.2, x1_ + 0.1); ax.set_ylim(-0.8, D_ + 0.7)
    return draw


A34_2 = [
# ---------------- unit 3
# [bg3.1-3] BOOK gap (not in papers 1-30): an EXPONENTIAL position function, the acceleration at the instant the velocity is zero
# (v = 3e^t - 9 = 0 at t = ln 3, where a = 3e^(ln 3) = 9); book S1 p. 91 ex 18-19 (s = e^t - 4t); template 2023 #3 (v(t) = 0 of a given
# s(t), the motion stem; f29q10 asks a at rest of a cubic, the unit bank u3e3q3 e^t - 6t with a list of values); options = the
# coefficient 3 of a = 3e^t kept or dropped (a = e^t = 3) x e^(ln 3) = 3 vs the instant taken as t = 3 (3e^3)
Q('f34q9', U3[1], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»\ ,\ t\ge0$ موقع جُسيم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. تسارع الجُسيم عندما تكون سرعته صفرًا هو:",
    (r'3e^{t}-9t', S34Q9)),
  [O('9', 9, units='m/s^2'), O('3', 3, units='m/s^2'), O(r'3e^{3}', 3*exp(3), units='m/s^2'), O(r'e^{3}', exp(3), units='m/s^2')],
  r"$v(t)=3e^t-9=0 \Rightarrow e^t=3 \Rightarrow t=\ln3$" "\n"
  r"$a(t)=v'(t)=3e^t \Rightarrow a(\ln3)=3e^{\ln3}=3\times3=9\ \text{m/s}^2$",
  truth=lambda: diff(S34Q9, t, 2).subs(t, solve(diff(S34Q9, t), t)[0]), tag='الحركة: السرعة والتسارع'),
# [6n1] 2023 #15: interval of motion in the negative direction of a cubic s(t); here a NEGATIVE leading coefficient, -t^3 + 6t^2 + 36t + 4,
# v = -3(t - 6)(t + 2): the particle moves forward first and backward after t = 6, and the root t = -2 is rejected (published and f9q9:
# t^3 - 9t^2 + 24t, t^3 - 15t^2 + 6, t^3 - 18t^2 + 96t, all with a positive leading coefficient and the negative direction between two
# times); options = v vs a (a = -6t + 12 < 0 for t > 2) x the sign of v read after or before its zero (the factor -3 forgotten)
IndexQ('f34q10', U3[1], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»\ ,\ t\ge 0$ موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. ما الفترة الزمنية التي يتحرّك فيها الجسم في الاتجاه السالب؟",
    (r'-t^{3}+6t^{2}+36t+4', S34Q10)),
  [T(r'$(6,\ \infty)$', Interval.open(6, oo)), T(r'$(0,\ 6)$', Interval.open(0, 6)), T(r'$(2,\ \infty)$', Interval.open(2, oo)),
   T(r'$(0,\ 2)$', Interval.open(0, 2))],
  r"$v(t)=-3t^2+12t+36=-3(t^2-4t-12)=-3(t-6)(t+2)$" "\n"
  r"عندما $t\ge0$: العامل $t+2$ موجب، فإشارة $v$ عكس إشارة $t-6$: موجبة على $(0,6)$ ، وسالبة على $(6,\infty)$" "\n"
  r"فالحركة في الاتجاه السالب في الفترة $(6,\ \infty)$",
  truth=lambda vals: only(vals, lambda v_: v_ == solveset(diff(S34Q10, t) < 0, t, Interval(0, oo))),
  tag='الحركة: اتجاه الحركة والسكون'),
# [7c2] 2025 #3: two piecewise-linear graphs, u = f + k/g, u'(a); here g lies BELOW the x-axis, g(2) = -2 (rising piece, g'(2) = 1), and
# f falls with slope -1: u = f + 8/g at 2 (published: f + 2/g at 3, f + 4/g at 2, f + 3/g at 3; papers 2, 13, 16, 27: f + 2/g, f + 8/g at 5,
# f + 16/g at 2, f - 4/g at 4, g(a) = 2, 3 or 4 in every one, always positive); options = sign of the quotient term x the square of g(2)
# kept or forgotten (m10q16's grid; forgetting the square also flips the sign here, because g(2) < 0)
Q('f34q11', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $u(x)=f(x)+\dfrac{8}{g(x)}$ ، فإنّ $u'(2)$ هي:",
  [O('-3', -3), O('1', 1), O('3', 3), O('-5', -5)],
  r"من الشكل: $f'(2)=-1$ (ميل القطعة من $(0,4)$ إلى $(4,0)$) ، $g(2)=-2$ ، $g'(2)=1$ (ميل القطعة من $(0,-4)$ إلى $(3,-1)$)" "\n"
  r"$u'(x)=f'(x)-\dfrac{8g'(x)}{\big(g(x)\big)^2} \Rightarrow u'(2)=-1-\dfrac{8(1)}{(-2)^2}=-1-2=-3$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(2) - 8*gs(2)/gv(2)**2)(*pw(F34Q11), *pw(G34Q11)),
  figure=figure('f34q11', fig_two34(F34Q11, G34Q11, (0, 6), (-4, 4), (4.45, 1.45), (4.2, -1.75)), 3.6, 3.8),
  tag='المشتقة من التمثيل البياني'),
# [7b2] 2024s #7: f'''(x) of ax - 1/x type; here the reciprocal has a coefficient in its DENOMINATOR, 5x^2 - 1/(2x) = 5x^2 - (1/2)x^(-1)
# (published: 3x^2 - 2/x, 4x - 3/x; f13q11: 2x^3 + 1/x; f22q11: 5x - 2/x^2; u3 bank: ax - k/x, every coefficient in the numerator);
# options = sign (one minus of the power rule lost) x 1/(2x) rewritten as (1/2)x^(-1) or wrongly as 2x^(-1) (12/x^4)
Q('f34q12', U3[2], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x\ne0$ ، فإنّ $f'''(x)$ هي:", (r'5x^{2}-\frac{1}{2x}', 5*x**2 - 1/(2*x))),
  [O(r'\frac{3}{x^{4}}', 3/x**4), O(r'-\frac{3}{x^{4}}', -3/x**4), O(r'\frac{12}{x^{4}}', 12/x**4), O(r'-\frac{12}{x^{4}}', -12/x**4)],
  r"$f(x)=5x^2-\frac12x^{-1} \Rightarrow f'(x)=10x+\frac12x^{-2}$ ، $f''(x)=10-x^{-3}$" "\n" r"$f'''(x)=3x^{-4}=\dfrac{3}{x^4}$",
  truth=diff(5*x**2 - 1/(2*x), x, 3), tag='المشتقات العليا'),
# [bg3.3-7] BOOK gap (not in papers 1-30): the MEANING of a derivative value in context (the rate of change, per unit of time, at that
# instant); book S1 pp. 112-113 Ex 5 (N(t) = 250000t^2/(2t + 1)^2, N'(52) = 22: sales grow by about 22 pieces a week at week 52);
# template 2026 #12 (a rate of change in context at an instant, units) asked through a chain-rule function: the blood donors of a
# national campaign after t DAYS, N = 400 sqrt(2t + 1), N'(12) = 80 (f3q10, f15q11, f5q15 and the other rate items ask the value with
# units only; the users of an app after t weeks are u3e13q1's context, so not used here); options = the rate read as a rate or as
# the total change over the 12 days x N'(12) = 80 or 40 (the chain factor 2 of 2t + 1 lost)
IndexQ('f34q13', U3[3], 'medium',
  F(r"يُمثّل الاقتران: $N(t)=«0»$ عدد المتبرّعين بالدم في حملة وطنية بعد $t$ يومًا من إطلاقها. أيُّ الآتية تفسير صحيح لقيمة $N'(12)$؟",
    (r'400\sqrt{2t+1}', N34Q13)),
  [T(r'يزداد عدد المتبرّعين بمعدّل $80$ متبرّعًا لكل يوم عندما $t=12$', ('rate', 80)),
   T(r'يزداد عدد المتبرّعين بمعدّل $40$ متبرّعًا لكل يوم عندما $t=12$', ('rate', 40)),
   T(r'زاد عدد المتبرّعين بمقدار $80$ متبرّعًا خلال أول $12$ يومًا', ('total', 80)),
   T(r'زاد عدد المتبرّعين بمقدار $40$ متبرّعًا خلال أول $12$ يومًا', ('total', 40))],
  r"$N'(t)=400\cdot\dfrac{1}{2\sqrt{2t+1}}\cdot2=\dfrac{400}{\sqrt{2t+1}}$ ، إذن $N'(12)=\dfrac{400}{\sqrt{25}}=80$" "\n"
  r"$N'(12)$ معدّل تغيّر عدد المتبرّعين لحظة $t=12$: يزداد عددهم بمعدّل $80$ متبرّعًا لكل يوم في تلك اللحظة",
  truth=lambda vals: only(vals, lambda v_: v_ == ('rate', diff(N34Q13, t).subs(t, 12))), tag='تفسير معدل التغير في سياق حياتي'),
# [8l] 2026r #7: f'(x) of x - k cos((ax)^2) type; here a CUBE inside the cosine, 7x - cos((2x)^3), so the inner derivative is
# 3(2x)^2 . 2 = 24x^2 (published: 2x - 3 cos((2x)^2), 3x + sin(pi x^2); f2q15: 4x + 2 cos((3x)^2); f18q14: 5x - 6 cos((x/2)^2), all squares);
# options = sign of (cos)' x the inner derivative 24x^2 or 12x^2 (the chain factor 2 of (2x) lost)
Q('f34q14', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'7x-\cos\left((2x)^{3}\right)', 7*x - cos((2*x)**3))),
  [O(r'7+24x^{2}\sin\left((2x)^{3}\right)', 7 + 24*x**2*sin(8*x**3)), O(r'7-24x^{2}\sin\left((2x)^{3}\right)', 7 - 24*x**2*sin(8*x**3)),
   O(r'7+12x^{2}\sin\left((2x)^{3}\right)', 7 + 12*x**2*sin(8*x**3)), O(r'7-12x^{2}\sin\left((2x)^{3}\right)', 7 - 12*x**2*sin(8*x**3))],
  r"مشتقة الزاوية: $\dfrac{d}{dx}(2x)^3=3(2x)^2\cdot2=24x^2$" "\n"
  r"$f'(x)=7-\left(-\sin\left((2x)^3\right)\right)\cdot24x^2=7+24x^2\sin\left((2x)^3\right)$",
  truth=Dx(7*x - cos((2*x)**3)), tag='قاعدة السلسلة مع الاقترانات المثلثية'),
# [8f5] 2024 #8 (dy/dx of log10(tan x), rewritten): the SINE of a double angle, log10(sin 2x) on (0, pi/2), rewritten as 2 cot 2x / ln 10
# (published: log10(cot x), log2(cos x) at pi/4; f15q13: log10(sec x); f22q13: log3(csc x), all of x itself); options = the chain factor 2
# of sin 2x kept or lost x the ratio cos 2x / sin 2x written as cot 2x or wrongly as tan 2x
Q('f34q15', U3[3], 'medium',
  r"إذا كان: $y=\log(\sin 2x)\ ,\ 0<x<\frac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ هي:",
  [O(r'\frac{2\cot 2x}{\ln 10}', 2*cot(2*x)/log(10)), O(r'\frac{\cot 2x}{\ln 10}', cot(2*x)/log(10)), O(r'\frac{2\tan 2x}{\ln 10}', 2*tan(2*x)/log(10)),
   O(r'\frac{\tan 2x}{\ln 10}', tan(2*x)/log(10))],
  r"$\dfrac{dy}{dx}=\dfrac{(\sin 2x)'}{\sin 2x\,\ln10}=\dfrac{2\cos 2x}{\sin 2x\,\ln10}$" "\n" r"و $\dfrac{\cos 2x}{\sin 2x}=\cot 2x$ ، إذن $\dfrac{dy}{dx}=\dfrac{2\cot 2x}{\ln10}$",
  truth=diff(log(sin(2*x), 10), x), tag='مشتقة اللوغاريتم لأساس غير e'),
# [l4j] E (expected; WB u3-l4 #11: y^2 = x^3 type), template 2026 #16: d2y/dx2 at a point of y^2 = x^3 + 4x, a cubic with a LINEAR term (so
# y' = (3x^2 + 4)/(2y)), at (2, 4) (published: y^2 = 2x^3; f7q17: x^2 y + x = 6 at (2, 1); f17q17: x y^2 = 4 at (1, 2); f22q17: y^2 = 6x in
# terms of y); options = list as the quotient rule on y' gives them (y treated as a constant: 3/2; the minus of the quotient rule turned
# plus: 5/2; the numerator in the reversed order: -1/2)
Q('f34q16', U3[4], 'hard',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عند النقطة $(2,\,4)$ تساوي:", (r'y^{2}', y**2), (r'x^{3}+4x', x**3 + 4*x)),
  [O(r'\frac{1}{2}', R(1, 2)), O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{5}{2}', R(5, 2)), O(r'-\frac{1}{2}', -R(1, 2))],
  r"$2y\,y'=3x^2+4$ ، وعند $(2,\,4)$: $8y'=16 \Rightarrow y'=2$" "\n"
  r"باشتقاق $2y\,y'=3x^2+4$ مرة أخرى: $2(y')^2+2y\,y''=6x \Rightarrow 2(4)+8y''=12 \Rightarrow y''=\dfrac12$",
  truth=imp(C34Q16, (2, 4), order=2), tag='المشتقة الثانية بالاشتقاق الضمني'),
# [l4e] E (expected; WB u3-l4 #10), template 2026 #16: slope of the ellipse x^2/9 + y^2/3 = 1 at (sqrt6, -1): a SURD coordinate (every earlier
# point is a lattice point) in the 4th quadrant, so the slope sqrt6/3 is positive, and its reciprocal 3/sqrt6 = sqrt6/2 is the likely slip
# (published: x^2/2 + y^2/18 = 1 at (1, 3); f6q17: x^2/32 + y^2/50 = 1 at (4, 5); f19q17: 2x^2 + 9y^2 = 17 at (-2, 1); f27q16: the normal to
# 4x^2 + y^2 = 20 at (-2, -2); all rational slopes); options = sign x reciprocal
Q('f34q17', U3[4], 'easy',
  F(r"ميل المماس لمنحنى العلاقة: $«0»=1$ عند النقطة $(\sqrt{6},\,-1)$ هو:", (r'\frac{x^{2}}{9}+\frac{y^{2}}{3}', x**2/9 + y**2/3)),
  [O(r'\frac{\sqrt{6}}{3}', sqrt(6)/3), O(r'-\frac{\sqrt{6}}{3}', -sqrt(6)/3), O(r'\frac{\sqrt{6}}{2}', sqrt(6)/2), O(r'-\frac{\sqrt{6}}{2}', -sqrt(6)/2)],
  r"$\dfrac{2x}{9}+\dfrac{2y}{3}\cdot\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{2x}{9}\cdot\dfrac{3}{2y}=-\dfrac{x}{3y}$" "\n"
  r"عند $(\sqrt6,\,-1)$: $\dfrac{dy}{dx}=-\dfrac{\sqrt6}{3(-1)}=\dfrac{\sqrt6}{3}$",
  truth=imp(C34Q17, (sqrt(6), -1)), tag='الاشتقاق الضمني عند نقطة'),
# [bg3.5-1] BOOK gap (not in papers 1-30): a ROTATING beam: a lamp turning 2 rev/min at 8 m from a straight wall, the speed of its light
# spot x = 8 tan theta when the spot is 6 m from the nearest point A (dtheta/dt = 2 x 2 pi = 4 pi rad/min, sec^2 theta = 1 + (6/8)^2 = 25/16);
# book S1 pp. 141-142 Ex 4 (3 rev/min, 4 m, 8 m) and p. 143 check (4 rev/min, 3 m, 1 m); template 2026 #18 (applied figure, a unit
# conversion, units in the options; f29q18 differentiates s = 30 cot theta with dtheta/dt in rad/h, f27q18 a ladder's angle); options =
# revolutions converted to radians (x 2 pi) or not (25) x sec^2 theta kept or lost (32 pi; both: 16), as 2026 #18's conversion x formula grid
Q('f34q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي مصباحًا $L$ مثبّتًا بالأرض على بُعد $8\ \text{m}$ من جدار مستقيم، ويدور حول نفسه بمعدّل دورتين في الدقيقة، فتتحرّك بقعة ضوئه $P$ على الجدار. إذا كانت $A$ أقرب نقطة من الجدار إلى المصباح، فإنّ سرعة حركة بقعة الضوء على الجدار عندما تكون على بُعد $6\ \text{m}$ من النقطة $A$ مبتعدةً عنها هي:",
  [O(r'50\pi', 50*pi, units='m/min'), O('25', 25, units='m/min'), O(r'32\pi', 32*pi, units='m/min'), O('16', 16, units='m/min')],
  r"من الشكل: $\tan\theta=\dfrac{x}{8} \Rightarrow x=8\tan\theta$ ، إذن $\dfrac{dx}{dt}=8\sec^2\theta\,\dfrac{d\theta}{dt}$" "\n"
  r"دورتان في الدقيقة: $\dfrac{d\theta}{dt}=2\times2\pi=4\pi\ \text{rad/min}$ ، وعندما $x=6$: $\tan\theta=\dfrac68=\dfrac34$ ، $\sec^2\theta=1+\dfrac{9}{16}=\dfrac{25}{16}$" "\n"
  r"$\dfrac{dx}{dt}=8\cdot\dfrac{25}{16}\cdot4\pi=50\pi\ \text{m/min}$",
  truth=lambda: (lambda th_: (diff(8*tan(th_), th_)*4*pi).subs(th_, atan(R(6, 8))))(Symbol('th34')),
  figure=figure('f34q18', fig_lamp34(), 3.6, 2.4), tag='معدلات مرتبطة: الحركة الدائرية'),
]
