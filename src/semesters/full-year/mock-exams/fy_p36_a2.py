"""Full-year mock paper 36, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
S36Q9 = 4*cos(3*t)                              # f36q9: position of the piston; a = 0 exactly at the equilibrium s = 0
S36Q10 = 2*t**3 - t**4 + 3                      # f36q10: s(t) = s(0) = 3 gives t^3(2 - t) = 0, so t = 2
G36Q11 = -R(1, 8)*x**3 + R(3, 2)*x + 4          # f36q11: g(x); smooth maximum (2, 6), smooth minimum (-2, 2)
S36Q15 = log(t**2 - 4*t + 8)                    # f36q15: s(t) = ln((t - 2)^2 + 4); at rest at t = 2 only
C36Q16 = y*exp(x) + 6*log(y)                    # f36q16: the left side of the relation (= 1), through (0, 1)


def speed_at_a0_36():
    """f36q9: the speeds |v| at every instant in [0, 2 pi] where the acceleration of S36Q9 is zero (one value: 12)."""
    vals = {abs(diff(S36Q9, t).subs(t, r_)) for r_ in solveset(diff(S36Q9, t, 2), t, Interval(0, 2*pi))}
    assert len(vals) == 1, vals
    return vals.pop()


def fig_g36():
    """graph of the smooth g (f36q11) on a grid: a local maximum at (2, 6) and a local minimum at (-2, 2), both marked."""
    g_num = lambdify(x, G36Q11, 'numpy')

    def draw(fig, ax):
        axes_style(ax, (-4.6, 4.6), (-1.4, 8.4), grid=True)
        ax.set_xticks(range(-4, 5)); ax.set_yticks(range(-1, 9)); ax.tick_params(labelsize=8)
        xs = np.linspace(-4.15, 4.3, 300)
        ax.plot(xs, g_num(xs), color='#1f5fbf', lw=2)
        ax.plot([-2, 2], [2, 6], 'o', color='#1f5fbf', ms=4)
        ax.text(2.45, 6.75, r'$g(x)$', color='#1f5fbf', fontsize=12)
    return draw


def fig_walk36():
    """two walkers leaving the junction O at the same moment on two straight roads with the angle 2 pi/3 between them (f36q18): A on
    the right road, B on the upper-left road (dots with arrows for the direction of walking), the distance D between them dashed,
    the walked lengths x and y, the angle marked."""
    def draw(fig, ax):
        from matplotlib.patches import Arc
        ax.set_aspect('equal'); ax.axis('off')
        th_ = math.radians(120)
        ux, uy = math.cos(th_), math.sin(th_)
        ax.plot([0, 5.4], [0, 0], color='#555555', lw=1.2, zorder=1)
        ax.plot([0, 6.4*ux], [0, 6.4*uy], color='#555555', lw=1.2, zorder=1)
        ra, rb = 3.0, 5.0  # x : y = 3 : 5, as the speeds
        ax_, ay_ = ra, 0.0
        bx_, by_ = rb*ux, rb*uy
        ax.plot([ax_, bx_], [ay_, by_], color='#333333', lw=1.3, ls='--', zorder=4)
        ax.plot(ax_, ay_, 'o', color='#1f5fbf', ms=8, zorder=5)
        ax.plot(bx_, by_, 'o', color='#d04a1a', ms=8, zorder=5)
        ax.annotate('', (ax_ + 1.1, 0), (ax_ + 0.2, 0), arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.5))
        ax.annotate('', ((rb + 1.1)*ux, (rb + 1.1)*uy), ((rb + 0.2)*ux, (rb + 0.2)*uy),
                    arrowprops=dict(arrowstyle='-|>', color='#d04a1a', lw=1.5))
        ax.plot(0, 0, 'o', color='#333333', ms=5, zorder=6)
        ax.text(-0.15, -0.6, r'$O$', fontsize=12)
        ax.text(ax_ - 0.1, -0.75, r'$A$', fontsize=12, color='#1f5fbf')
        ax.text(bx_ - 0.75, by_ + 0.05, r'$B$', fontsize=12, color='#d04a1a')
        ax.text(ra/2 - 0.1, -0.55, r'$x$', fontsize=12)
        ax.text(rb/2*ux - 0.55, rb/2*uy - 0.05, r'$y$', fontsize=12)
        ax.text((ax_ + bx_)/2 + 0.3, (ay_ + by_)/2 + 0.3, r'$D$', fontsize=12)
        ax.add_patch(Arc((0, 0), 1.3, 1.3, theta1=0, theta2=120, color='#333333', lw=1.1, zorder=3))
        ax.text(0.3, 0.75, r'$\frac{2\pi}{3}$', fontsize=13)
        ax.set_xlim(-3.9, 5.7); ax.set_ylim(-1.1, 5.9)
    return draw


A36_2 = [
# ---------------- unit 3
# [bg3.1-1] BOOK gap (not in papers 1-30): simple harmonic motion, the speed when the acceleration is zero: a = -36 cos 3t = 0 exactly at
# the equilibrium s = 0, where |sin 3t| = 1, so the speed is the greatest one, A k = 12 (papers 1-30 ask v when a = 0 only for a cubic, f7q10,
# and give A k only as a distractor, f5q10: 2.5 sin 4t of a weight on a spring); book S1 p. 89 Ex 6 (2) (s = 5 cos t: the speed is greatest
# at equilibrium, where a = 0) and p. 91 ex 22; template 2024s #4 (velocity when the acceleration is zero) with the trigonometric position of
# 2025 #4 (A sin kt); a piston, s = 4 cos 3t (new context and function); options = list of speeds: A k (right), A (the chain factor 3 lost),
# A k^2 = 36 (the greatest acceleration), 0 (the speed at the turning points, where v = 0)
Q('f36q9', U3[1], 'medium',
  F(r"يتحرّك مكبس في محرّك إلى الأمام وإلى الخلف حول موقع اتزانه، ويُمثّل الاقتران: $s(t)=«0»$ موقعه بعد $t$ ثانية، حيث $s$ الموقع بالسنتيمترات. سرعة المكبس القياسية لحظة يكون تسارعه صفرًا هي:",
    (r'4\cos 3t', S36Q9)),
  [O('12', 12, units='cm/s'), O('4', 4, units='cm/s'), O('36', 36, units='cm/s'), O('0', 0, units='cm/s')],
  r"$v(t)=-12\sin3t$ ، $a(t)=-36\cos3t$" "\n"
  r"$a(t)=0 \Rightarrow \cos3t=0 \Rightarrow \sin3t=\pm1$ ، فإنّ $|v|=12\ \text{cm/s}$ (عند موقع الاتزان، وهي أكبر سرعة قياسية للمكبس)",
  truth=speed_at_a0_36, tag='الحركة: السرعة والتسارع'),
# [6m] 2024 #3: velocity when the particle returns to its starting position (solve s(t) = s(0), t > 0); the published forms and f12q9 are all
# cubics (t^3 - 6t^2 + 5, 3t^2 - t^3 + 7, 5t^2 - t^3 + 36; f12q9: 16t - t^3 + 10); here a QUARTIC, 2t^3 - t^4 + 3, where t^3 factors out:
# t^3(2 - t) = 0, so t = 2; options = sign (the speed) x the velocity v(2) = -8 vs the acceleration a(2) = -24 at that instant
Q('f36q10', U3[1], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»$ ، $t\ge0$ موقع جُسيم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. سرعة الجُسيم المتجهة لحظة عودته إلى موقعه الابتدائي هي:",
    (r'2t^{3}-t^{4}+3', S36Q10)),
  [O('-8', -8, units='m/s'), O('8', 8, units='m/s'), O('-24', -24, units='m/s'), O('24', 24, units='m/s')],
  r"الموقع الابتدائي $s(0)=3$ ؛ $s(t)=3 \Rightarrow 2t^3-t^4=0 \Rightarrow t^3(2-t)=0 \Rightarrow t=2$ (لأنّ $t>0$)" "\n"
  r"$v(t)=6t^2-4t^3 \Rightarrow v(2)=24-32=-8\ \text{m/s}$",
  truth=lambda: diff(S36Q10, t).subs(t, [r_ for r_ in solve(S36Q10 - S36Q10.subs(t, 0), t) if r_.is_real and r_ > 0][0]),
  tag='الحركة: السرعة والتسارع'),
# [7c3] 2025s #3 (g e^(-x) at a smooth maximum of g): the one graph item of unit 3 in this paper, one smooth graph on a grid with a marked
# maximum (2, 6) and minimum (-2, 2); here a LOGARITHMIC second factor, h = g(x) ln(4 - x) at the smooth MAXIMUM x = 2: g'(2) = 0 kills the
# term with ln 2, and the chain factor -1 of ln(4 - x) plays the role of the -1 of e^(-x) (published: g e^(-x) at its maximum x = 3, g e^(-x)
# at (-2, 3); f9q11: e^(2x) g, f11q11: g sqrt(1 - x), f28q11: g/x; never a logarithm); options = sign (the chain factor -1 lost) x
# (ln u)' = u'/u divided by u(2) = 2 or not
Q('f36q11', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $g(x)$. إذا كان: $h(x)=g(x)\ln(4-x)$ ، فإنّ $h'(2)$ هي:",
  [O('-3', -3), O('3', 3), O('-6', -6), O('6', 6)],
  r"$h'(x)=g'(x)\ln(4-x)+g(x)\cdot\dfrac{-1}{4-x}$ ، ومن الشكل: $g(2)=6$ و $g'(2)=0$ (قمة ملساء، المماس عندها أفقي)" "\n"
  r"$h'(2)=0\cdot\ln2+6\cdot\dfrac{-1}{2}=-3$",
  truth=diff(G36Q11*log(4 - x), x).subs(x, 2), figure=figure('f36q11', fig_g36(), 3.4, 3.4), tag='المشتقة من التمثيل البياني'),
# [l2a] E (expected; WB u3-l2 #19-20: v(t) = 10/(2t + 15)), template 2026 #12 (rate of a rational model, units in the options): another
# function family, a QUADRATIC denominator, so the chain factor is 2t and not a constant: a boat after its engine is turned off,
# v(t) = 40/(t^2 + 3), a(1) = -80/16 (published and used: a constant over a linear denominator, 45/(3t + 2) of a motorcycle, 20/(2t + 3) of a
# cart; f22q12: 12t/(t + 3) of a train); options = sign of (1/u)' x the chain factor 2t (= 2 at t = 1) kept or lost
Q('f36q12', U3[2], 'easy',
  F(r"يُمثّل الاقتران: $v(t)=«0»$ ، $t\ge0$ سرعة قارب (بالمتر لكل ثانية) بعد إطفاء محرّكه، حيث $t$ الزمن بالثواني. تسارع القارب عندما $t=1$ هو:",
    (r'\frac{40}{t^{2}+3}', 40/(t**2 + 3))),
  [O('-5', -5, units='m/s^2'), O('5', 5, units='m/s^2'), O(r'-\frac{5}{2}', -R(5, 2), units='m/s^2'), O(r'\frac{5}{2}', R(5, 2), units='m/s^2')],
  r"$a(t)=v'(t)=-\dfrac{40\times2t}{(t^2+3)^2}=-\dfrac{80t}{(t^2+3)^2}$" "\n"
  r"$a(1)=-\dfrac{80}{16}=-5\ \text{m/s}^2$",
  truth=diff(40/(t**2 + 3), t).subs(t, 1), tag='الحركة: السرعة والتسارع'),
# [8d1] 2026 #15: parametric x = a sec t, y = tan t + c, dy/dx at a special t; earlier uses: f6q13 (4 csc t, 2 cot t + 1 at pi/4), f9q13
# (5 sec t, tan t + 3 at pi/6), f20q14 (5 csc t, 3 cot t - 1 at pi/6), f29q15 (2 cot t, 3 csc t + 1 at pi/3); published: 2 csc t, cot t + 3
# at pi/6; 3 csc t, cot t - 2 at pi/3; 3 sec t, tan t - 1 at pi/3; 2 sec t, 3 tan t at pi/3; 1 + 2 tan t, sec t; here a NEGATIVE special
# angle, x = 4 sec t, y = tan t + 5 at t = -pi/3 (fourth quadrant: tan t < 0 while sec t > 0), so dy/dx = 1/(4 sin t) = -sqrt3/6 is negative;
# options = sign (tan(-pi/3) taken positive) x dy/dx vs dx/dy, as the model
Q('f36q13', U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، حيث: $-\frac{\pi}{2}<t<\frac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ عندما $t=-\frac{\pi}{3}$ هو:",
    (r'4\sec t', 4*sec(t)), (r'\tan t+5', tan(t) + 5)),
  [O(r'-\frac{\sqrt{3}}{6}', -sqrt(3)/6), O(r'\frac{\sqrt{3}}{6}', sqrt(3)/6), O(r'-2\sqrt{3}', -2*sqrt(3)), O(r'2\sqrt{3}', 2*sqrt(3))],
  r"$\dfrac{dx}{dt}=4\sec t\tan t$ ، $\dfrac{dy}{dt}=\sec^2t$ ، وعند $t=-\frac{\pi}{3}$: $\sec t=2$ ، $\tan t=-\sqrt3$" "\n"
  r"$\dfrac{dy}{dx}=\dfrac{\sec^2t}{4\sec t\tan t}=\dfrac{4}{4(2)(-\sqrt3)}=-\dfrac{1}{2\sqrt3}=-\dfrac{\sqrt3}{6}$",
  truth=(diff(tan(t) + 5, t)/diff(4*sec(t), t)).subs(t, -pi/3), tag='مشتقة المعادلات الوسيطية'),
# [bg3.3-1] BOOK gap (not in papers 1-30): the rate of a logistic model P(t) = c/(1 + e^(k - t)), chain rule on (1 + e^(k - t))^(-1); at
# t = k the rate is c/4; book S1 p. 106 مسألة اليوم (influenza in a school, 100/(1 + e^(3 - t)) at t = 3 -> 25); template 2026 #12 (the rate
# of a model in context, the unit in the stem); here a new technique spreading among the farmers of a region (drip irrigation), months,
# 160/(1 + e^(4 - t)) at t = 4 (the published story of the people who heard a news item, f24q13, and the book's influenza are not
# reused); options = the chain factor -1 of (4 - t) kept or lost (sign) x the denominator squared (4) or not (2)
Q('f36q14', U3[3], 'easy',
  F(r"يُمثّل الاقتران: $P(t)=«0»$ عدد المزارعين في إحدى المناطق الذين استخدموا نظام الري بالتنقيط بعد $t$ شهرًا من إدخاله إليها. معدّل تغيّر عدد هؤلاء المزارعين (مزارع لكل شهر) بعد $4$ أشهر من إدخال النظام هو:",
    (r'\frac{160}{1+e^{4-t}}', 160/(1 + exp(4 - t)))),
  [O('40', 40), O('-40', -40), O('80', 80), O('-80', -80)],
  r"$P(t)=160\left(1+e^{4-t}\right)^{-1} \Rightarrow P'(t)=-160\left(1+e^{4-t}\right)^{-2}\cdot\left(-e^{4-t}\right)=\dfrac{160e^{4-t}}{\left(1+e^{4-t}\right)^2}$" "\n"
  r"$P'(4)=\dfrac{160e^{0}}{(1+1)^2}=\dfrac{160}{4}=40$",
  truth=diff(160/(1 + exp(4 - t)), t).subs(t, 4), tag='معدل التغير في سياق حياتي'),
# [bg3.3-5] BOOK gap (not in papers 1-30): motion with a COMPOSITE (logarithmic) position s(t) = ln(quadratic); the acceleration at the
# instant of rest; book S1 p. 122 ex. 53-55 (s = ln(t^2 - 2t + 1.9): v and a, the position and the acceleration when v = 0, the return to
# the start); template 2023 #3 (the instant of rest from v = 0), asked as the book's ex. 54; here ln(t^2 - 4t + 8) = ln((t - 2)^2 + 4): v = 0
# at t = 2 only, where u' = 0, so a(2) = u''/u = 2/4 (papers 1-30: polynomial or sine positions, f29q10 the acceleration at rest of a cubic;
# f15q14 a composite VELOCITY); the return to the start (the book's ex. 55) is left to f36q10 of this paper; options = sign (the quotient
# rule's numerator reversed) x the denominator u(2)^2 = 16 vs u(2) = 4
Q('f36q15', U3[3], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»$ ، $t\ge0$ موقع جُسيم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. تسارع الجُسيم عندما تكون سرعته صفرًا هو:",
    (r'\ln\left(t^{2}-4t+8\right)', S36Q15)),
  [O(r'\frac{1}{2}', R(1, 2), units='m/s^2'), O(r'-\frac{1}{2}', -R(1, 2), units='m/s^2'), O('2', 2, units='m/s^2'), O('-2', -2, units='m/s^2')],
  r"$v(t)=\dfrac{2t-4}{t^2-4t+8}=0 \Rightarrow t=2$" "\n"
  r"$a(t)=\dfrac{2(t^2-4t+8)-(2t-4)(2t-4)}{(t^2-4t+8)^2} \Rightarrow a(2)=\dfrac{2(4)-0}{4^2}=\dfrac12\ \text{m/s}^2$",
  truth=lambda: diff(S36Q15, t, 2).subs(t, [r_ for r_ in solve(diff(S36Q15, t), t) if r_ >= 0][0]), tag='الحركة: السرعة والتسارع'),
# [l4d] E (expected; WB u3-l4 #8: x e^y + y ln x = 2 at (1, ln 2)), template 2026 #17 (the tangent to an implicit curve): the other question
# of the pattern, the x-INTERCEPT of the tangent (every earlier use asks the slope: f4q17 y e^x - x ln y = 3 at (0, 3), f20q17 e^y ln x + xy = 2
# at (1, 2), f26q16 e^(3y) + y ln x = x at (1, 0); published x e^y + y ln x = e at (1, 1), 2^x y + ln y = 2 at (1, 1)); here y e^x + 6 ln y = 1
# at (0, 1), where e^0 = 1 and ln 1 = 0 (a new point): slope -1/7, tangent y = 1 - x/7, x-intercept 7 (the coefficient 6 so that the option set
# +-7, +-1/7 is new in the lesson: +-3, +-1/3 is u3e11q9's, +-4, +-1/4 f27q16's); options = the y' of (6 ln y)' = 6y'/y kept or lost (slope
# -1/7 vs -7) x the slope's sign, read through the intercept -1/m
Q('f36q16', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=1$ عند النقطة $(0,\,1)$ ، فإنّ المقطع $x$ للمستقيم $l$ هو:", (r'y\,e^{x}+6\ln y', C36Q16)),
  [O('7', 7), O('-7', -7), O(r'\frac{1}{7}', R(1, 7)), O(r'-\frac{1}{7}', -R(1, 7))],
  r"$\dfrac{dy}{dx}e^x+y\,e^x+\dfrac{6}{y}\dfrac{dy}{dx}=0$ ، وعند $(0,\,1)$: $\dfrac{dy}{dx}+1+6\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac17$" "\n"
  r"$l$: $y-1=-\dfrac17(x-0)$ ، وعند $y=0$: $x=7$",
  truth=lambda: (lambda m_: 0 - 1/m_)(imp(C36Q16 - 1, (0, 1))), tag='مماس منحنى علاقة ضمنية'),
# [9a3] 2024 #9 (y^2 = ln(xy) at a point): the LEFT side changed, a root instead of a power, sqrt(y) = ln(xy) at (e, 1) (published: y^3 and
# y^4 = ln(xy) at (e, 1); f1q16: y^2 = ln(x/y), f20q16: y^2 = ln(x y^3), f22q16: y^2 = 1 + ln(x^2 y); every use a power y^2, y^3, y^4 on the left);
# (sqrt y)' = y'/(2 sqrt y) gives y'/2 = 1/e + y', a negative slope -2/e; options = list as 2026 #16 (the y'/y term moved with the wrong sign:
# 2/(3e); dropped: 2/e; the y' of (sqrt y)' lost: (e - 2)/(2e))
Q('f36q17', U3[4], 'medium',
  F(r"إذا كانت: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(e,\,1)$ هي:", (r'\sqrt{y}', sqrt(y)), (r'\ln(xy)', log(x*y))),
  [O(r'-\frac{2}{e}', -2/E), O(r'\frac{2}{3e}', 2/(3*E)), O(r'\frac{2}{e}', 2/E), O(r'\frac{e-2}{2e}', (E - 2)/(2*E))],
  r"$\ln(xy)=\ln x+\ln y$ ، فباشتقاق الطرفين: $\dfrac{1}{2\sqrt y}\dfrac{dy}{dx}=\dfrac1x+\dfrac1y\dfrac{dy}{dx}$" "\n"
  r"عند $(e,\,1)$: $\dfrac12\dfrac{dy}{dx}=\dfrac1e+\dfrac{dy}{dx} \Rightarrow -\dfrac12\dfrac{dy}{dx}=\dfrac1e \Rightarrow \dfrac{dy}{dx}=-\dfrac2e$",
  truth=imp(sqrt(y) - log(x*y), (E, 1)), tag='الاشتقاق الضمني عند نقطة'),
# [bg3.5-3] BOOK gap (not in papers 1-30): two straight paths at a NON-right angle (law of cosines), the rate at which two objects leaving one
# point at the same moment separate, constant in time (every distance item of papers 1-30 is a right triangle, f10q18, f30q18); book S1 p. 146
# ex. 14 (two motorcycles, pi/3, 15 and 20 km/h, after 2 h -> 5 sqrt13 km/h); template 2023 #11 (the rate of a distance between two moving
# objects, units in the options), applied figure as 2026 #18; here two people WALKING from a junction (a new story: two cars from one point
# at the same moment, east and north, is u3e4q12's, a rising balloon and a bicycle f38q18's), the OBTUSE angle 2 pi/3, 3 and 5 km/h, after 2 hours
# (D = 7t, so dD/dt = 7 at every moment); options = the sign of cos(2 pi/3) = -1/2 right or lost (sqrt19) x the rate vs the distance D(2)
# itself (14 km)
Q('f36q18', U3[5], 'hard',
  r"يُبيّن الشكل الآتي طريقين مستقيمين يلتقيان عند النقطة $O$ ، وقياس الزاوية بينهما $\frac{2\pi}{3}$. انطلق شخصان $A$ و $B$ سيرًا على الأقدام في اللحظة نفسها من $O$ ، كلّ منهما على أحد الطريقين، حيث يسير $A$ بسرعة $3\ \text{km/h}$ ، ويسير $B$ بسرعة $5\ \text{km/h}$. سرعة ابتعاد أحدهما عن الآخر بعد ساعتين من انطلاقهما هي:",
  [O('7', 7, units='km/h'), O(r'\sqrt{19}', sqrt(19), units='km/h'), O('14', 14, units='km/h'), O(r'2\sqrt{19}', 2*sqrt(19), units='km/h')],
  r"$D^2=x^2+y^2-2xy\cos\frac{2\pi}{3}=x^2+y^2+xy$ ، و $x=3t$ ، $y=5t$" "\n"
  r"$D^2=(9+25+15)t^2=49t^2 \Rightarrow D=7t \Rightarrow \dfrac{dD}{dt}=7\ \text{km/h}$ (في أيّ لحظة، ومنها بعد ساعتين)",
  truth=lambda: simplify(diff(sqrt((3*t)**2 + (5*t)**2 - 2*(3*t)*(5*t)*cos(2*pi/3)), t).subs(t, 2)),
  figure=figure('f36q18', fig_walk36(), 3.6, 2.6), tag='معدلات مرتبطة: قانون جيوب التمام'),
]
