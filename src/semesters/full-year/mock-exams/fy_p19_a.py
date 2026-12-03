"""Full-year mock paper 19, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
import numpy as np
from sympy import solveset, Interval, Add, symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F19Q12F = [(0, 0), (2, 4), (6, 0)]               # f19q12: graph of f; x = 3 on the falling piece of slope -1, f(3) = 3
F19Q12G = [(0, 1), (2, -3), (5, 3)]              # f19q12: graph of g; x = 3 on the rising piece of slope 2, g(3) = -1 (below the axis)
X19, Y19 = symbols('X19 Y19', real=True)         # f19q24: z = X19 + i Y19
R19_25 = both(disk(3+0j, 3, strict=True), sector(0j, -math.pi/3, 0))
PR19_25 = [('arc', 3+0j, 3, True, (0.0, 2*math.pi)), ('seg', 0j, 6.8+0j, False),
           ('seg', 0j, ray_end(0j, -math.pi/3, 4.4), False), ('open', 0j)]


def pol19(r_, th_):
    """the value r (cos th + i sin th) of a trigonometric-form option (f19q20)"""
    return r_*(cos(th_) + I*sin(th_))


def fig_two19(fpts, gpts, xr, yr, flabel, glabel):
    """two piecewise-linear graphs on a grid that goes below the x-axis (f19q12; draw_two starts the y-axis at 0)."""
    def draw(fig, ax):
        axes_style(ax, (xr[0] - 0.6, xr[1] + 0.6), (yr[0] - 0.6, yr[1] + 0.8), grid=True)
        ax.set_xticks(range(xr[0], xr[1] + 1)); ax.set_yticks(range(yr[0], yr[1] + 1)); ax.tick_params(labelsize=8)
        ax.plot(*zip(*fpts), color='#1f5fbf', lw=2); ax.plot(*zip(*gpts), color='#d04a1a', lw=2)
        ax.text(*flabel, r'$f(x)$', color='#1f5fbf', fontsize=12)
        ax.text(*glabel, r'$g(x)$', color='#d04a1a', fontsize=12)
    return draw


def fig_iso19():
    """isosceles triangle, equal sides 8 cm, apex angle 45 deg (f19q5); no altitude drawn, so the half angle is the student's step."""
    def draw(fig, ax):
        from matplotlib.patches import Arc
        ax.set_aspect('equal'); ax.axis('off')
        half = math.radians(22.5)
        b_, h_ = 8*math.sin(half), 8*math.cos(half)
        ax.fill([-b_, b_, 0], [0, 0, h_], color='#dbe9f8')
        ax.plot([-b_, b_, 0, -b_], [0, 0, h_, 0], color='#333333', lw=1.6)
        ax.add_patch(Arc((0, h_), 3.0, 3.0, theta1=270 - 22.5, theta2=270 + 22.5, color='#d04a1a', lw=1.2))
        ax.text(0, h_ - 2.75, r'$45^\circ$', fontsize=10, color='#d04a1a', ha='center')
        ax.text(-b_/2 - 0.45, h_/2, r'$8\ \mathrm{cm}$', fontsize=10, ha='right')
        ax.text(b_/2 + 0.45, h_/2, r'$8\ \mathrm{cm}$', fontsize=10, ha='left')
        ax.set_xlim(-5.6, 5.6); ax.set_ylim(-0.5, h_ + 0.5)
    return draw


def fig_bump19():
    """tunnel entrance: the arch x = 15 sin t, y = 5 + 5 cos 2t over the road (the x-axis) on a grid, lengths in m (f19q13)."""
    def draw(fig, ax):
        axes_style(ax, (-17.5, 17.5), (-1.2, 12.4), grid=True)
        ax.set_xticks([v_ for v_ in range(-15, 16, 5) if v_ != 0]); ax.set_yticks(range(2, 10, 2)); ax.tick_params(labelsize=7)
        ts = np.linspace(-np.pi/2, np.pi/2, 240)
        ax.fill_between(15*np.sin(ts), 0*ts, 5 + 5*np.cos(2*ts), color='#d9d9d9')
        ax.plot(15*np.sin(ts), 5 + 5*np.cos(2*ts), color='#1f5fbf', lw=2)
    return draw


def fig_book19():
    """top view of a book being opened (f19q18): two covers of 24 cm hinged at the spine, the angle theta between them,
    the dashed segment joining the free edges."""
    def draw(fig, ax):
        from matplotlib.patches import Arc
        ax.set_aspect('equal'); ax.axis('off')
        L_, th_ = 6.0, math.radians(56)
        A_ = (L_*math.sin(th_/2), L_*math.cos(th_/2)); B_ = (-A_[0], A_[1])
        ax.fill([0, A_[0], B_[0]], [0, A_[1], B_[1]], color='#eef4fb')
        for s_ in np.linspace(-0.75, 0.75, 7):          # pages fanning out between the covers
            ang = s_*th_/2
            ax.plot([0, 0.93*L_*math.sin(ang)], [0, 0.93*L_*math.cos(ang)], color='#b5b5b5', lw=0.8)
        ax.plot([0, A_[0]], [0, A_[1]], color='#8a5a2b', lw=4, solid_capstyle='round')
        ax.plot([0, B_[0]], [0, B_[1]], color='#8a5a2b', lw=4, solid_capstyle='round')
        ax.plot([A_[0], B_[0]], [A_[1], B_[1]], color='#555555', lw=1.1, ls='--')
        ax.add_patch(Arc((0, 0), 2.2, 2.2, theta1=90 - 28, theta2=90 + 28, color='#d04a1a', lw=1.3))
        ax.text(0, 1.3, r'$\theta$', fontsize=12, color='#d04a1a', ha='center')
        ax.text(A_[0]/2 + 0.45, A_[1]/2 - 0.2, r'$24\ \mathrm{cm}$', fontsize=10, ha='left')
        ax.text(B_[0]/2 - 0.45, B_[1]/2 - 0.2, r'$24\ \mathrm{cm}$', fontsize=10, ha='right')
        ax.set_xlim(-5.4, 5.4); ax.set_ylim(-0.5, A_[1] + 0.5)
    return draw


A19 = [
# ---------------- unit 1
# [b5] E (expected; WB p.6 #1-2 example), template 2026 #3: long division of x^3 + 5 by x^2 - 3x + 1, two quotient terms; the dividend misses BOTH the
# x^2 and the x terms (published: one missing term, u1e8q4; none missing, u1e9q5), so zeros are written in two places; options = the real results of
# two sign slips: the first subtraction done without changing the signs of the product (q = x - 3, r = -8x + 8) x the last subtraction reversed
# (product minus dividend: r = -8x - 2); both slips give x - 3 and 8x - 8
Q('f19q1', U1[1], 'medium',
  F(r"عند قسمة $f(x)=«0»$ على $(x^{2}-3x+1)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r(x)$ هما:", (r'x^{3}+5', x**3+5)),
  [O(r'q(x)=x+3,\ r(x)=8x+2', Tuple(x+3, 8*x+2), 'pairs'), O(r'q(x)=x+3,\ r(x)=-8x-2', Tuple(x+3, -8*x-2), 'pairs'),
   O(r'q(x)=x-3,\ r(x)=-8x+8', Tuple(x-3, -8*x+8), 'pairs'), O(r'q(x)=x-3,\ r(x)=8x-8', Tuple(x-3, 8*x-8), 'pairs')],
  r"نكتب المقسوم بأصفار مكان الحدود الناقصة: $x^3+0x^2+0x+5$" "\n"
  r"$x\,(x^2-3x+1)=x^3-3x^2+x$ ، والفرق: $3x^2-x+5$ ؛ ثم $3\,(x^2-3x+1)=3x^2-9x+3$ ، والفرق: $8x+2$" "\n"
  r"إذن $q(x)=x+3$ ، $r(x)=8x+2$",
  truth=lambda: Tuple(*div(x**3+5, x**2-3*x+1, x)), tag='باقي القسمة على مقدار تربيعي'),
# [c2] E (expected), template 2026 #3: remainder of a cubic on (2x - 1): substitute the fractional zero 1/2 (published: (3x + 1) with the zero -1/3,
# u1e8q5); options = zero sign (f(-1/2) = -5/2) x the coefficient 2 ignored (the zero taken as 1 or -1: f(1) = 5, f(-1) = -13), as the published use
Q('f19q2', U1[1], 'medium',
  F(r"باقي قسمة الاقتران: $f(x)=«0»$ على $(2x-1)$ هو:", (r'4x^{3}-6x^{2}+5x+2', 4*x**3-6*x**2+5*x+2)),
  [O(r'\frac{7}{2}', R(7, 2)), O(r'-\frac{5}{2}', -R(5, 2)), O('5', 5), O('-13', -13)],
  r"صفر المقسوم عليه: $2x-1=0 \Rightarrow x=\frac12$" "\n"
  r"$f\left(\frac12\right)=4\cdot\frac18-6\cdot\frac14+5\cdot\frac12+2=\frac12-\frac32+\frac52+2=\frac72$",
  truth=lambda: div(4*x**3-6*x**2+5*x+2, 2*x-1, x)[1], tag='نظرية الباقي: القسمة على (ax−b)'),
# [p18] E (expected; WB u1-l2 #20), template 2026 #2: the student decomposes 4/(x(x + 2)) = 2/x - 2/(x + 2) herself (published: the decomposition given,
# numerators 3 and 1), then the telescoping sum that starts at 2 x 4 (its first fraction is 1/2, not 1); options = the factor 2 of the decomposition
# kept or lost (1/x - 1/(x + 2) used: 5/12) x the last fraction 1/12 vs 1/10 (stopped one term early: 4/5); both: 2/5
Q('f19q3', U1[2], 'medium',
  F(r"باستعمال تجزئة الكسر $«0»$ إلى كسور جزئية، فإنّ قيمة المجموع الآتي هي: $$\frac{4}{2\times4}+\frac{4}{4\times6}+\frac{4}{6\times8}+\dots+\frac{4}{10\times12}$$",
    (r'\frac{4}{x(x+2)}', 4/(x*(x+2)))),
  [O(r'\frac{5}{6}', R(5, 6)), O(r'\frac{5}{12}', R(5, 12)), O(r'\frac{4}{5}', R(4, 5)), O(r'\frac{2}{5}', R(2, 5))],
  r"$\dfrac{4}{x(x+2)}=\dfrac{2}{x}-\dfrac{2}{x+2}$" "\n"
  r"المجموع $=2\left(\frac12-\frac14+\frac14-\frac16+\dots+\frac{1}{10}-\frac{1}{12}\right)=2\left(\frac12-\frac{1}{12}\right)=\frac56$",
  truth=sum(R(4, k_*(k_ + 2)) for k_ in range(2, 11, 2)), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i10] E (expected), template 2026 #4: sin(A - B) from cos A = -15/17 (2nd quadrant) and sin B = -5/13 (3rd quadrant) (published: cos(A - B) with 4th/3rd,
# sin(A - B) with 4th/2nd, cos(A + B) with 2nd/4th, sin(A + B) with 3rd/4th, tan(A + B) with 3rd/2nd); options = sign x magnitude, each the real result
# of a slip: 21/221 = cos B taken positive (or sin A negative), -21/221 = a plus between the terms (sin(A + B)), 171/221 = both
Q('f19q4', U2[1], 'medium',
  r"إذا كان: $\cos A=-\frac{15}{17}$ ، $\frac{\pi}{2}<A<\pi$ ، و $\sin B=-\frac{5}{13}$ ، $\pi<B<\frac{3\pi}{2}$ ، فإنّ قيمة $\sin(A-B)$ تساوي:",
  [O(r'-\frac{171}{221}', -R(171, 221)), O(r'\frac{21}{221}', R(21, 221)), O(r'-\frac{21}{221}', -R(21, 221)), O(r'\frac{171}{221}', R(171, 221))],
  r"$\sin A=\frac{8}{17}$ (الربع الثاني) ، $\cos B=-\frac{12}{13}$ (الربع الثالث)" "\n"
  r"$\sin(A-B)=\sin A\cos B-\cos A\sin B=-\frac{96}{221}-\frac{75}{221}=-\frac{171}{221}$",
  truth=sin((pi-acos(R(15, 17)))-(pi+asin(R(5, 13)))), tag='المجموع والفرق بمعلومية نسب في أرباع مختلفة'),
# [d10] E (expected; WB u2-l2 #13-14), template 2026 #18 (figure, units in the options): isosceles triangle, equal sides 8 cm, APEX angle 45 deg (published:
# base angles 75 deg, u2e5q7; an apex of 75 deg would need sin 75 from the sum formula); the altitude bisects the apex angle: area = (8 sin 22.5)(8 cos 22.5)
# = 32 sin 45, the half angle 22.5 is not special, so the double angle is needed; options = list of real slips: the 1/2 of sin x cos x = (1/2) sin 2x lost
# (32 sqrt2), the half base used as the whole base (8 sqrt2), the double angle applied to the apex angle itself, 64 sin 45 cos 45 = 32
Q('f19q5', U2[2], 'medium',
  r"يُبيّن الشكل الآتي مثلثًا متطابق الضلعين، طول كلٍّ من ضلعيه المتطابقين $8\ \text{cm}$ ، وقياس زاوية رأسه $45^\circ$ ، فإنّ مساحة المثلث هي:",
  [O(r'16\sqrt{2}', 16*sqrt(2), units='cm^2'), O(r'32\sqrt{2}', 32*sqrt(2), units='cm^2'), O(r'8\sqrt{2}', 8*sqrt(2), units='cm^2'), O('32', 32, units='cm^2')],
  r"الارتفاع من الرأس ينصّف زاوية الرأس والقاعدة: نصف الزاوية $22.5^\circ$ ، ونصف القاعدة $8\sin22.5^\circ$ ، والارتفاع $8\cos22.5^\circ$" "\n"
  r"المساحة $=\frac12(2\cdot8\sin22.5^\circ)(8\cos22.5^\circ)=64\sin22.5^\circ\cos22.5^\circ=32\sin45^\circ=16\sqrt2\ \text{cm}^2$",
  truth=8*sin(pi/8)*8*cos(pi/8), figure=figure('f19q5', fig_iso19(), 3.0, 3.0), tag='قيم دقيقة بمتطابقات ضعف الزاوية'),
# [d1] 2026 #4: tan(theta/2), use 2 of 2: theta in the 4th quadrant with tan theta = -21/20 given (cos theta = 20/29 and sin theta = -21/29 first, from the
# 20-21-29 triangle; theta/2 in the 2nd quadrant: negative; published: cos theta = -12/13, -15/17, and sin theta = 12/13 in paper 15; the answer pairs
# 1/2, 2/3, 3/5, 1/4, 1/5 with their reciprocals are all taken in this lesson); options = sign (quadrant of theta/2) x reciprocal ((1 + cos theta)/sin theta
# = -7/3)
Q('f19q6', U2[2], 'medium',
  r"إذا كان: $\frac{3\pi}{2}<\theta<2\pi$ ، $\tan\theta=-\frac{21}{20}$ ، فإنّ قيمة $\tan\frac{\theta}{2}$ تساوي:",
  [O(r'-\frac{3}{7}', -R(3, 7)), O(r'\frac{3}{7}', R(3, 7)), O(r'-\frac{7}{3}', -R(7, 3)), O(r'\frac{7}{3}', R(7, 3))],
  r"$\cos\theta=\frac{20}{29}$ ، $\sin\theta=-\frac{21}{29}$ (الربع الرابع) ، و $\frac{3\pi}{4}<\frac{\theta}{2}<\pi$ (الربع الثاني) فالظل سالب" "\n"
  r"$\tan\frac{\theta}{2}=\dfrac{1-\cos\theta}{\sin\theta}=\dfrac{9/29}{-21/29}=-\dfrac37$",
  truth=tan((2*pi-atan(R(21, 20)))/2), tag='نصف الزاوية مع تحديد الربع'),
# [e9] E (expected; WB u2-l3 #9), template 2026 #8 (its interval (pi, 2 pi)): 3/(1 - cos x) + 3/(1 + cos x) = 8 -> 6/sin^2 x = 8 -> sin x = +-sqrt3/2,
# and only the negative root has solutions in (pi, 2 pi) (published: the sin form with numerators 1 and = 4 on [0, 2 pi) -> sec^2 x = 2, u2e6q10;
# (1 + tan^2 x)/tan^2 x = 4/3 on [0, 2 pi), u2e6q9, and csc^2 x = 4 in paper 14); options = the identity 1 - cos^2 x = sin^2 x kept or taken as cos^2 x
# (cos x = +-sqrt3/2) x the interval (pi, 2 pi) kept or ignored
Q('f19q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=8$ في الفترة $(\pi,\,2\pi)$ هي:", (r'\frac{3}{1-\cos x}+\frac{3}{1+\cos x}', 3/(1-cos(x))+3/(1+cos(x)))),
  [O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set'),
   O(st(r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(7*P/6, 11*P/6), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}', r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 2*P/3, 4*P/3, 5*P/3), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}', r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 5*P/6, 7*P/6, 11*P/6), 'set')],
  r"$\dfrac{3(1+\cos x)+3(1-\cos x)}{1-\cos^2x}=\dfrac{6}{\sin^2x}=8 \Rightarrow \sin^2x=\frac34 \Rightarrow \sin x=\pm\frac{\sqrt3}{2}$" "\n"
  r"في $(\pi,\,2\pi)$ الجيب سالب: $\sin x=-\frac{\sqrt3}{2}$ ، إذن $x=\frac{4\pi}{3},\ \frac{5\pi}{3}$",
  truth=lambda: sols(3/(1-cos(x))+3/(1+cos(x))-8, pi, 2*pi), tag='معادلة تربيعية بعد استعمال متطابقة فيثاغورس'),
# [e17] E (expected), template 2026 #7: the SUM of the solutions (use 2 of 2) of the quadratic 2cos^2 x - 3cos x + 1 = 0 in [0, 2 pi): cos x = 1/2 (pi/3, 5 pi/3)
# or cos x = 1 (x = 0 only: 2 pi is outside); options = multiples of pi from two real slips: x = 2 pi counted (+2 pi: 4 pi) x the solutions of cos x = 1/2
# placed in quadrants 1 and 2 as for sin (pi/3 + 2 pi/3 = pi); both: 3 pi
Q('f19q8', U2[3], 'easy',
  F(r"مجموع حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هو:", (r'2\cos^{2}x-3\cos x+1', 2*cos(x)**2-3*cos(x)+1)),
  [O(r'2\pi', 2*pi), O(r'4\pi', 4*pi), O(r'\pi', pi), O(r'3\pi', 3*pi)],
  r"$(2\cos x-1)(\cos x-1)=0$ ، إذن $\cos x=\frac12$ أو $\cos x=1$" "\n"
  r"$x=\frac{\pi}{3},\ \frac{5\pi}{3},\ 0$ ، ومجموعها $\frac{\pi}{3}+\frac{5\pi}{3}+0=2\pi$",
  truth=lambda: Add(*solveset(2*cos(x)**2-3*cos(x)+1, x, Interval.Ropen(0, 2*pi))), tag='مجموع الحلول في فترة'),
# ---------------- unit 3
# [6c] 2024s #2 (((e x)^2 - x e^(2x))/x at x = 1): here the denominator x^2 cancels the whole power, ((e x)^2 + x^2 e^(2x))/x^2 = e^2 + e^(2x), so the e^2
# left is a CONSTANT (published: e^3 x^2 - e^(3x) and e^2 x - 3e^x after dividing by x); options = e^2 differentiated as 0 or as 2e x the chain factor 2
# of e^(2x) kept or lost
Q('f19q9', U3[1], 'medium',
  F(r"إذا كان: $y=«0»$ ، $x\ne0$ ، فإنّ $\dfrac{dy}{dx}$ عندما $x=1$ هي:", (r'\dfrac{(e\,x)^{2}+x^{2}e^{2x}}{x^{2}}', ((E*x)**2+x**2*exp(2*x))/x**2)),
  [O(r'2e^{2}', 2*E**2), O(r'2e^{2}+2e', 2*E**2+2*E), O(r'e^{2}', E**2), O(r'e^{2}+2e', E**2+2*E)],
  r"نبسّط أولًا: $y=\dfrac{e^2x^2}{x^2}+\dfrac{x^2e^{2x}}{x^2}=e^2+e^{2x}$ ، و $e^2$ عدد ثابت" "\n"
  r"$\dfrac{dy}{dx}=0+2e^{2x}$ ، وعند $x=1$: $2e^2$",
  truth=diff(((E*x)**2+x**2*exp(2*x))/x**2, x).subs(x, 1), tag='مشتقة الاقتران الأسي'),
# [6o] 2026 #9: f'(x) x f(x) collapses to a double angle, use 1 of 2: f = sqrt3 (cos x - sin x) (published constants 2, 1/2, sqrt2, 3, 1; paper 12: -4 with
# sin x + cos x); options = sign x sin/cos, as the model
Q('f19q10', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)\times f(x)$ هو:", (r'\sqrt{3}(\cos x-\sin x)', sqrt(3)*(cos(x)-sin(x)))),
  [O(r'-3\cos 2x', -3*cos(2*x)), O(r'3\cos 2x', 3*cos(2*x)), O(r'-3\sin 2x', -3*sin(2*x)), O(r'3\sin 2x', 3*sin(2*x))],
  r"$f'(x)=\sqrt3(-\sin x-\cos x)=-\sqrt3(\cos x+\sin x)$" "\n"
  r"$f'(x)f(x)=-3(\cos x+\sin x)(\cos x-\sin x)=-3(\cos^2x-\sin^2x)=-3\cos2x$",
  truth=Dx(sqrt(3)*(cos(x)-sin(x)))*sqrt(3)*(cos(x)-sin(x)), tag='مشتقات الاقترانات المثلثية'),
# [7h] 2026 #11: f'' - k f' for a sum of two exponentials, use 1 of 2: e^(3x) + 2e^(-x) with f'' - 3f' (the e^(3x) terms cancel and the surviving term has a
# coefficient 2; published pairs (4, -2), (3, -2), (2, -4), (1, -3), (3, -3), (2, -1), all with coefficient 1; paper 11: e^x - e^(-2x) with f'' - f);
# options = sign slip in f'' ((-1)^2 kept negative: 4) x sign slip when distributing -3 over f' (-4); both: -8
Q('f19q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''(x)-3f'(x)$ هي:", (r'e^{3x}+2e^{-x}', exp(3*x)+2*exp(-x))),
  [O(r'8e^{-x}', 8*exp(-x)), O(r'4e^{-x}', 4*exp(-x)), O(r'-4e^{-x}', -4*exp(-x)), O(r'-8e^{-x}', -8*exp(-x))],
  r"$f'(x)=3e^{3x}-2e^{-x}$ ، $f''(x)=9e^{3x}+2e^{-x}$" "\n"
  r"$f''(x)-3f'(x)=9e^{3x}+2e^{-x}-9e^{3x}+6e^{-x}=8e^{-x}$",
  truth=diff(exp(3*x)+2*exp(-x), x, 2)-3*diff(exp(3*x)+2*exp(-x), x), tag='المشتقات العليا وتراكيبها'),
# [7c1] 2024s #5: two piecewise-linear graphs on a grid, h = f g at x = 3 where g is BELOW the x-axis (g(3) = -1, f'(3) = -1: a product of two negatives;
# published readings were all positive); options = list from the readings: f'g' (-2), the minus of the quotient numerator f'g - fg' (-5), the sign of
# g(3) lost (5)
Q('f19q12', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f(x)\,g(x)$ ، فإنّ $h'(3)$ هي:",
  [O('7', 7), O('-2', -2), O('-5', -5), O('5', 5)],
  r"$h'(x)=f'(x)g(x)+f(x)g'(x)$ ، ومن الشكل: $f(3)=3$ ، $f'(3)=-1$ ، $g(3)=-1$ ، $g'(3)=2$" "\n"
  r"$h'(3)=(-1)(-1)+(3)(2)=1+6=7$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(3)*gv(3)+fv(3)*gs(3))(*pw(F19Q12F), *pw(F19Q12G)),
  figure=figure('f19q12', fig_two19(F19Q12F, F19Q12G, (0, 6), (-3, 4), (0.05, 2.5), (5.1, 2.1)), 3.4, 3.4), tag='المشتقة من التمثيل البياني'),
# [l3b] E (expected; WB u3-l3 #30-31), template 2026 #15: the book's speed-bump curve in a new context (u3e8q7 has the speed bump itself,
# x = 12 sin t, y = 3 + 3 cos 2t at pi/6): a tunnel entrance x = 15 sin t, y = 5 + 5 cos 2t in metres (figure), slope at t = pi/3;
# dy/dx = -(4/3) sin t; options = sign x the chain factor 2 of cos 2t kept or lost
Q('f19q13', U3[3], 'medium',
  F(r"يُمثّل الشكل الآتي مدخل نفق على شكل قوس فوق طريق أفقي، حيث المحور $x$ سطح الطريق، والأطوال بالأمتار. إذا كانت المعادلتان الوسيطيتان لمنحنى القوس: $x=«0»$ ، $y=«1»$ ، حيث: $-\frac{\pi}{2}\le t\le\frac{\pi}{2}$ ، فإنّ ميل المماس لمنحنى القوس عندما $t=\frac{\pi}{3}$ هو:",
    (r'15\sin t', 15*sin(t)), (r'5+5\cos 2t', 5+5*cos(2*t))),
  [O(r'-\frac{2\sqrt{3}}{3}', -2*sqrt(3)/3), O(r'\frac{2\sqrt{3}}{3}', 2*sqrt(3)/3), O(r'-\frac{\sqrt{3}}{3}', -sqrt(3)/3), O(r'\frac{\sqrt{3}}{3}', sqrt(3)/3)],
  r"$\dfrac{dy}{dt}=-10\sin2t$ ، $\dfrac{dx}{dt}=15\cos t$ ، $\dfrac{dy}{dx}=\dfrac{-20\sin t\cos t}{15\cos t}=-\dfrac43\sin t$" "\n"
  r"عند $t=\frac{\pi}{3}$: $-\dfrac43\cdot\dfrac{\sqrt3}{2}=-\dfrac{2\sqrt3}{3}$",
  truth=lambda: (lambda xt, yt: (diff(yt, t)/diff(xt, t)).subs(t, pi/3))(15*sin(t), 5+5*cos(2*t)),
  figure=figure('f19q13', fig_bump19(), 4.2, 2.3), tag='مشتقة المعادلات الوسيطية'),
# [8f2] 2024s #11 (log_4 of a quadratic at a point, 7/(10 ln 4)): log_6(x^2 - 5) at x = 3, u(3) = 4 and u'(3) = 6 (published: log_7(x^2 - 3x), log_3(x^2 + 4x),
# log_5(x^2 + 1), log_2(x^2 + 4)); options = not divided by u(3) / ln 6 missing / ln 6 in the numerator, as the model
Q('f19q14', U3[3], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(3)$ هي:", (r'\log_{6}(x^{2}-5)', log(x**2-5, 6))),
  [O(r'\frac{3}{2\ln 6}', 3/(2*log(6))), O(r'\frac{6}{\ln 6}', 6/log(6)), O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{3\ln 6}{2}', 3*log(6)/2)],
  r"$f'(x)=\dfrac{2x}{(x^2-5)\ln6}$" "\n" r"$f'(3)=\dfrac{6}{4\ln6}=\dfrac{3}{2\ln6}$",
  truth=Dx(log(x**2-5, 6)).subs(x, 3), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8e] 2024s #8 (ln(sec^2 x) at pi/4 = 2): every squared ratio is published directly or as its mirror (sec^2 the model, cos^2, csc^2, cot^2), so here
# ln(1 + sec^2 x) at pi/4: u'/u with u' = 2 sec^2 x tan x and u(pi/4) = 3, the same steps as the model without its collapse to 2 tan x; options = list of
# real slips: the factor 2 of the square lost (2/3), the model's 2 tan x used although the 1 is there (2), (sec^2 x)' taken as 2 sec x tan x (2 sqrt2/3,
# as the model's sqrt2 options)
Q('f19q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، $0<x<\frac{\pi}{2}$ ، فإنّ $f'\left(\frac{\pi}{4}\right)$ هي:", (r'\ln(1+\sec^{2}x)', log(1+sec(x)**2))),
  [O(r'\frac{4}{3}', R(4, 3)), O(r'\frac{2}{3}', R(2, 3)), O('2', 2), O(r'\frac{2\sqrt{2}}{3}', 2*sqrt(2)/3)],
  r"$f'(x)=\dfrac{2\sec x\cdot\sec x\tan x}{1+\sec^2x}=\dfrac{2\sec^2x\tan x}{1+\sec^2x}$" "\n"
  r"$\sec^2\frac{\pi}{4}=2$ ، $\tan\frac{\pi}{4}=1$: $f'\left(\frac{\pi}{4}\right)=\dfrac{2(2)(1)}{1+2}=\dfrac43$",
  truth=Dx(log(1+sec(x)**2)).subs(x, pi/4), tag='قاعدة السلسلة مع اللوغاريتم'),
# [9a1] 2026 #16 (a^x ln y = x/y - 1 at y = 1), use 2 of 2: the sum form ln y + 2^x = xy + 1, the point from x = 0 at once (ln y + 1 = 1 -> y = 1; with y = 1
# given, 2^x = x + 1 would have two roots, x = 0 and x = 1); published: 3^x ln y = y - x, 6^x ln y = x/y - 2, 9^x ln y = y/x - 1 (paper 14), 3^(xy) = x + y
# at x = 0; options = the term y of (xy)' kept or lost x the sign of ln 2 when it is moved across
Q('f19q16', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عندما $x=0$ هو:", (r'\ln y+2^{x}', log(y)+2**x), (r'xy+1', x*y+1)),
  [O(r'1-\ln 2', 1-log(2)), O(r'1+\ln 2', 1+log(2)), O(r'-\ln 2', -log(2)), O(r'\ln 2', log(2))],
  r"عند $x=0$: $\ln y+1=0+1 \Rightarrow \ln y=0 \Rightarrow y=1$" "\n"
  r"$\dfrac{1}{y}\dfrac{dy}{dx}+2^x\ln2=y+x\dfrac{dy}{dx}$ ، وعند $(0,\,1)$: $\dfrac{dy}{dx}+\ln2=1 \Rightarrow \dfrac{dy}{dx}=1-\ln2$",
  truth=lambda: imp(log(y)+2**x-x*y-1, (0, solve((log(y)+2**x-x*y-1).subs(x, 0), y)[0])), tag='الاشتقاق الضمني عند نقطة'),
# [l4e] E (expected; WB u3-l4 #10), template 2026 #16: slope of the ellipse 2x^2 + 9y^2 = 17 at (-2, 1), written with integer coefficients (published: the
# fraction form x^2/32 + y^2/50 = 1 at (4, 5), x^2/2 + y^2/18 = 1 at (1, 3), both in the 1st quadrant); the point is in the 2nd quadrant, so the slope is
# POSITIVE; options = sign x reciprocal (the pairs 1/2, 3/4, 1/6, 4/5, 1/3 with their reciprocals are taken in this lesson)
Q('f19q17', U3[4], 'easy',
  F(r"ميل المماس لمنحنى العلاقة: $«0»=17$ عند النقطة $(-2,\,1)$ هو:", (r'2x^{2}+9y^{2}', 2*x**2+9*y**2)),
  [O(r'\frac{4}{9}', R(4, 9)), O(r'-\frac{4}{9}', -R(4, 9)), O(r'\frac{9}{4}', R(9, 4)), O(r'-\frac{9}{4}', -R(9, 4))],
  r"$4x+18y\,\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{4x}{18y}=-\dfrac{2x}{9y}$" "\n"
  r"عند $(-2,\,1)$: $\dfrac{dy}{dx}=-\dfrac{2(-2)}{9(1)}=\dfrac49$",
  truth=imp(2*x**2+9*y**2-17, (-2, 1)), tag='الاشتقاق الضمني عند نقطة'),
# [10b] 2023 #12: isosceles triangle with fixed equal sides, angle rate -> area rate at a special angle (figure); new context: the two covers of a book being
# opened, 24 cm, 1/12 rad/s at pi/3 (published: plain triangles of 8 cm and 12 cm, the legs of a compass of 20 cm); options = cos vs sin x the factor 1/2 of
# the area kept or lost
Q('f19q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي منظرًا علويًّا لكتاب يُفتح، عرض كلٍّ من غلافيه $24\ \text{cm}$ ، وتزداد الزاوية $\theta$ بين الغلافين بمعدّل $\frac{1}{12}\ \text{rad/s}$ ، فإنّ معدّل تغيّر مساحة المثلث المتكوّن من الغلافين والقطعة الواصلة بين حافتيهما عندما $\theta=\frac{\pi}{3}$ هو:",
  [O('12', 12, units='cm^2/s'), O(r'12\sqrt{3}', 12*sqrt(3), units='cm^2/s'), O('24', 24, units='cm^2/s'), O(r'24\sqrt{3}', 24*sqrt(3), units='cm^2/s')],
  r"$A=\frac12(24)(24)\sin\theta=288\sin\theta$" "\n"
  r"$\dfrac{dA}{dt}=288\cos\theta\,\dfrac{d\theta}{dt}=288\cdot\frac12\cdot\frac{1}{12}=12\ \text{cm}^2\text{/s}$",
  truth=diff(R(1, 2)*24*24*sin(t), t).subs(t, pi/3)*R(1, 12), figure=figure('f19q18', fig_book19(), 3.0, 2.6), tag='معدلات مرتبطة: معدل تغير زاوية'),
# ---------------- unit 4
# [11e] 2024s #21: z = a + ik with |z| and an Arg interval -> k; the interval is the whole lower half-plane, -pi < Arg(z) < 0 (published: one quadrant each,
# II, III and IV), so Im z < 0 is read from it: z = 5 + ik, |z| = 13 -> k = -12; options = sign x magnitude (sqrt(13 - 5) = 2 sqrt2, the moduli subtracted
# without squaring)
Q('f19q19', U4[1], 'medium',
  r"إذا كان: $z=5+ik$ ، وكان: $|z|=13$ ، و $-\pi<\text{Arg}(z)<0$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('-12', -12), O('12', 12), O(r'-2\sqrt{2}', -2*sqrt(2)), O(r'2\sqrt{2}', 2*sqrt(2))],
  r"$|z|=\sqrt{25+k^2}=13 \Rightarrow 25+k^2=169 \Rightarrow k^2=144 \Rightarrow k=\pm12$" "\n"
  r"$-\pi<\text{Arg}(z)<0$ يعني أنّ النقطة تحت المحور الحقيقي، فالجزء التخيلي سالب: $k=-12$",
  truth=lambda: [r_ for r_ in solve(25+X**2-169, X) if -pi < arg(5+I*r_) < 0][0], tag='إيجاد ثابت بمعلومية المقياس', lead=NOTE_I(19, 25)),
# [11i] 2025 #18: trig form of a point drawn as a vector (figure); here (-6, -6 sqrt3) in the 3rd quadrant with reference angle pi/3 (published: (a sqrt3, -a)
# in IV with pi/6, III with pi/6, II with pi/3); options = sign of the argument (III vs II) x reference angle pi/3 vs pi/6 (Re and Im swapped)
Q('f19q20', U4[1], 'medium',
  r"الصورة المثلثية للعدد المركّب $w$ المُمثَّل في المستوى المركّب الآتي هي:",
  [O(trig('12', r'-\frac{2\pi}{3}'), pol19(12, -2*P/3)), O(trig('12', r'\frac{2\pi}{3}'), pol19(12, 2*P/3)),
   O(trig('12', r'-\frac{5\pi}{6}'), pol19(12, -5*P/6)), O(trig('12', r'\frac{5\pi}{6}'), pol19(12, 5*P/6))],
  r"$w=-6-6\sqrt3\,i$ ، $|w|=\sqrt{36+108}=12$ ، وهو في الربع الثالث" "\n"
  r"زاوية الإسناد: $\tan\theta=\dfrac{6\sqrt3}{6}=\sqrt3 \Rightarrow \theta=\frac{\pi}{3}$ ، و $\text{Arg}(w)=-\pi+\frac{\pi}{3}=-\frac{2\pi}{3}$",
  truth=-6-6*sqrt(3)*I, figure=figure('f19q20', fig_point(-2, -2*math.sqrt(3), r'$-6$', r'$-6\sqrt{3}$', 'w', 5), 3.0, 3.0),
  tag='الصورة المثلثية من الشكل'),
# [12F] 2026 #21 (the product zw): first item of the shared stem, zw (the model's own operation, not used by papers 11-18); options = real part
# (i^2 = -1 vs +1: -14 vs 10) x imaginary part (the cross term (-1)(3i) taken as +3i: 5 vs 11)
Q('f19q21', U4[2], 'easy',
  r"ناتج $zw$ هو:",
  [O('-14+5i', -14+5*I), O('10+5i', 10+5*I), O('-14+11i', -14+11*I), O('10+11i', 10+11*I)],
  r"$zw=(-1+4i)(2+3i)=-2-3i+8i+12i^2$" "\n" r"$i^2=-1$: $-2+5i-12=-14+5i$",
  truth=expand((-1+4*I)*(2+3*I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=-1+4i$ ، $w=2+3i$", 21, 22)),
# [12F] 2026 #20 (z + iw + k): second item of the shared stem, the conjugate of z + iw (a new form: the bar covers the whole sum, so iw is conjugated
# too); options = real part (i^2 = -1 vs +1 in iw: -4 vs 2) x imaginary part (the bar put on z alone, conj(z) + iw: -2 vs -6)
Q('f19q22', U4[2], 'medium',
  r"ناتج $\overline{z+iw}$ هو:",
  [O('-4-6i', -4-6*I), O('2-6i', 2-6*I), O('-4-2i', -4-2*I), O('2-2i', 2-2*I)],
  r"$iw=i(2+3i)=2i+3i^2=-3+2i$ ، $z+iw=-1+4i-3+2i=-4+6i$" "\n" r"المرافق: $\overline{z+iw}=-4-6i$",
  truth=conjugate(expand((-1+4*I)+I*(2+3*I))), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12l] 2026r #25: |z1 z2| for two given numbers (a surd): |-1 + 2i| |3 + i| = sqrt5 sqrt10 = 5 sqrt2 (published: 10 sqrt2, 13 sqrt2, 4 sqrt5); options = list as
# the published use m8q25 (|z1|^2 + |z2|^2 under one root: sqrt15, the moduli added, the root forgotten: 50)
Q('f19q23', U4[2], 'easy',
  r"إذا كان: $z_1=-1+2i$ ، و $z_2=3+i$ ، فإنّ $|z_1z_2|$ هو:",
  [O(r'5\sqrt{2}', 5*sqrt(2)), O(r'\sqrt{15}', sqrt(15)), O(r'\sqrt{5}+\sqrt{10}', sqrt(5)+sqrt(10)), O('50', 50)],
  r"$|z_1|=\sqrt{1+4}=\sqrt5$ ، $|z_2|=\sqrt{9+1}=\sqrt{10}$" "\n" r"$|z_1z_2|=|z_1|\,|z_2|=\sqrt5\cdot\sqrt{10}=\sqrt{50}=5\sqrt2$",
  truth=abs(expand((-1+2*I)*(3+I))), tag='المقياس والعمليات'),
# [12e] 2025 #19: z - k conj(z) = a + bi -> z, here k = 7 (published: k = 2, 3, 4, 5 and the + forms with k = 2, 3, 4): -6x + 8yi = 24 + 24i -> z = -4 + 3i;
# options = the actual results of the three conjugate slips, as f8q24: conj z taken as z (-6z: -4 - 4i), as -z (8z: 3 + 3i), as -x + yi (3 - 4i)
Q('f19q24', U4[2], 'medium',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $z-7\bar{z}=24+24i$ ، فإنّ $z$ هو:",
  [O('-4+3i', -4+3*I), O('-4-4i', -4-4*I), O('3+3i', 3+3*I), O('3-4i', 3-4*I)],
  r"نفرض $z=x+yi$ ، فيكون $\bar z=x-yi$: $x+yi-7x+7yi=-6x+8yi=24+24i$" "\n"
  r"$-6x=24 \Rightarrow x=-4$ ، $8y=24 \Rightarrow y=3$ ، إذن $z=-4+3i$",
  truth=lambda: (lambda s_: s_[X19]+I*s_[Y19])(solve([re(expand(X19+I*Y19-7*(X19-I*Y19)))-24, im(expand(X19+I*Y19-7*(X19-I*Y19)))-24], [X19, Y19])),
  tag='معادلة فيها العدد ومرافقه'),
# [l3e] E (expected; WB u4-l3 #13), template 2026 #25: a disc cut by a wedge whose vertex is the origin, -pi/3 <= Arg(z) <= 0 (one ray on the positive real
# axis); the circle |z - 3| = 3 passes through O and is DASHED, the rays are solid (published: |z - 2| <= 2 solid with -pi/4 < Arg z < pi/4 dashed);
# options = wedge from O (Arg z) vs from the centre of the disc (Arg(z - 3)) x which boundary is strict
IndexQ('f19q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z-3|<3$ ، $-\frac{\pi}{3}\le\text{Arg}(z)\le0$', R19_25),
   T(r'$|z-3|\le3$ ، $-\frac{\pi}{3}<\text{Arg}(z)<0$', both(disk(3+0j, 3), sector(0j, -math.pi/3, 0, lo_open=True, hi_open=True))),
   T(r'$|z-3|<3$ ، $-\frac{\pi}{3}\le\text{Arg}(z-3)\le0$', both(disk(3+0j, 3, strict=True), sector(3+0j, -math.pi/3, 0))),
   T(r'$|z-3|\le3$ ، $-\frac{\pi}{3}<\text{Arg}(z-3)<0$', both(disk(3+0j, 3), sector(3+0j, -math.pi/3, 0, lo_open=True, hi_open=True)))],
  r"الدائرة متقطّعة، مركزها $(3,0)$ ونصف قطرها $3$: $|z-3|<3$" "\n"
  r"الشعاعان يبدآن من نقطة الأصل: $\text{Arg}(z)$ بين $-\frac{\pi}{3}$ و $0$ ، وكلاهما متصل: $-\frac{\pi}{3}\le\text{Arg}(z)\le0$",
  truth=region_truth(R19_25, PR19_25, 7), figure=figure('f19q25', fig_region2(R19_25, PR19_25, 7), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
