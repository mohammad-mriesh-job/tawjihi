"""Full-year mock paper 37, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
S37Q9 = [(0, -2), (2, 2), (4, 2), (6, -2), (9, 1)]  # f37q9: corners of the broken line s(t); horizontal (rest) on (2, 4), s = 0 at t = 1, 5, 8
X37Q12 = t**2                                       # f37q12: x(t); x = 9 at t = 3 and t = -3
Y37Q12 = t**3 - 9*t                                 # f37q12: y(t); y = 0 at both, so the curve passes through (9, 0) twice


def rising37():
    """the intervals of [0, 9] where the broken line S37Q9 rises (s'(t) > 0: motion in the positive direction), adjacent rising pieces
    merged; the horizontal piece (2, 4) is rest, not motion (f37q9)."""
    ivs = []
    for (t0, s0), (t1, s1) in zip(S37Q9, S37Q9[1:]):
        if s1 > s0:
            if ivs and ivs[-1][1] == t0:
                ivs[-1] = (ivs[-1][0], t1)
            else:
                ivs.append((t0, t1))
    return FiniteSet(*[Tuple(a_, b_) for a_, b_ in ivs])


def slopes37():
    """every slope dy/dx of the curve x = t^2, y = t^3 - 9t at the point (9, 0): all t with x(t) = 9 and y(t) = 0 (f37q12)."""
    ts = [t0 for t0 in solve(X37Q12 - 9, t) if Y37Q12.subs(t, t0) == 0]
    return FiniteSet(*[simplify((diff(Y37Q12, t)/diff(X37Q12, t)).subs(t, t0)) for t0 in ts])


def fig_st37():
    """graph of s(t) on a grid made of line segments (f37q9): rises on (0, 2), horizontal on (2, 4), falls on (4, 6), rises on (6, 9)."""
    def draw(fig, ax):
        axes_style(ax, (-0.5, 9.7), (-2.8, 2.9), xlabel='t', ylabel='s(t)', grid=True)
        ax.set_xticks(range(1, 10)); ax.set_yticks([-2, -1, 1, 2]); ax.tick_params(labelsize=8)
        ax.tick_params(axis='x', pad=7)
        ax.text(-0.12, -0.12, '0', fontsize=8, ha='right', va='top')
        ax.plot(*zip(*S37Q9), color='#1f5fbf', lw=2)
    return draw


def fig_tank37():
    """upright cylindrical irrigation tank on a farm (f37q17, 2026 #18 style), wider than high (height 3 m, base diameter 6 m): the height
    on the right, the diameter below, water up to a level h, and the pipe from the well at the top with an arrow for the water coming in."""
    def draw(fig, ax):
        from matplotlib.patches import Ellipse
        ax.set_aspect('equal'); ax.axis('off')
        W, H, e_ = 4.4, 2.2, 0.8
        wl = 0.5*H
        ax.fill_between([-W/2, W/2], [0, 0], [wl, wl], color='#cfe6f7', lw=0)
        ax.add_patch(Ellipse((0, 0), W, e_, fc='#cfe6f7', ec='#333333', lw=1.4))
        ax.add_patch(Ellipse((0, wl), W, e_, fc='#e4f1fb', ec='#7fa9cf', lw=0.8))
        ax.plot([-W/2, -W/2], [0, H], color='#333333', lw=1.6); ax.plot([W/2, W/2], [0, H], color='#333333', lw=1.6)
        ax.add_patch(Ellipse((0, H), W, e_, fill=False, ec='#333333', lw=1.4))
        ax.plot([-2.9, -0.9], [H + 0.75, H + 0.75], color='#555555', lw=3.4, solid_capstyle='butt')
        ax.plot([-0.9, -0.9], [H + 0.75, H + 0.2], color='#555555', lw=3.4, solid_capstyle='butt')
        ax.annotate('', (-0.9, wl + 0.35), (-0.9, H + 0.12), arrowprops=dict(arrowstyle='->', color='#1f5fbf', lw=1.3))
        ax.annotate('', (W/2 + 0.45, 0), (W/2 + 0.45, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(W/2 + 0.6, H/2 - 0.1, r'$3\ \mathrm{m}$', fontsize=10)
        ax.annotate('', (-W/2, -0.75), (W/2, -0.75), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(0, -1.25, r'$6\ \mathrm{m}$', fontsize=10, ha='center')
        ax.annotate('', (-W/2 - 0.35, 0), (-W/2 - 0.35, wl), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(-W/2 - 0.5, wl/2 - 0.1, r'$h$', fontsize=12, color='#1f5fbf', ha='right')
        ax.set_xlim(-W/2 - 1.1, W/2 + 1.5); ax.set_ylim(-1.5, H + 1.05)
    return draw


def fig_wall37():
    """theatre stage (f37q18): a spotlight on the floor, the back wall 10 m away, an actor 1.8 m tall between them walking toward the light;
    the ray from the spotlight through his head ends at the top of his shadow H on the wall (a generic moment, no x on the figure)."""
    def draw(fig, ax):
        from matplotlib.patches import Wedge
        ax.set_aspect('equal'); ax.axis('off')
        Dw, h, X = 10.0, 1.8, 6.0
        top = h*Dw/X
        ax.plot([-0.8, Dw], [0, 0], color='#555555', lw=1.2)
        ax.add_patch(plt_wall37((Dw, -0.15), 0.45, top + 1.0))
        ax.add_patch(Wedge((0, 0), 0.38, 0, 180, fc='#f2b705', ec='#a07800', lw=0.8, zorder=5))
        ax.plot([0, Dw], [0, top], color='#d9a400', lw=1, ls='--')
        ax.plot([X, X], [0, h - 0.34], color='#1f5fbf', lw=2.6)
        ax.plot(X, h - 0.17, 'o', color='#1f5fbf', ms=7)
        ax.plot([Dw, Dw], [0, top], color='#222222', lw=5, alpha=0.6, solid_capstyle='butt', zorder=4)
        ax.text(Dw + 0.6, top/2, r'$H$', fontsize=12, color='#222222', va='center')
        ax.annotate('', (X + 0.35, 0), (X + 0.35, h), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(X + 0.5, h/2, r'$1.8\ \mathrm{m}$', fontsize=9, va='center')
        ax.annotate('', (X - 1.6, h + 0.3), (X - 0.4, h + 0.3), arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.2))
        ax.annotate('', (0, -0.55), (Dw, -0.55), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(Dw/2, -1.1, r'$10\ \mathrm{m}$', fontsize=10, ha='center')
        ax.set_xlim(-1.0, Dw + 1.3); ax.set_ylim(-1.4, top + 0.9)
    return draw


def plt_wall37(xy, w_, h_):
    """the back wall of the stage for fig_wall37: a grey filled rectangle."""
    from matplotlib.patches import Rectangle
    return Rectangle(xy, w_, h_, fc='#bbbbbb', ec='#777777', lw=0.8, zorder=1)


A37_2 = [
# ---------------- unit 3
# [6n2] 2024s #16: graph of s(t) on a grid (figure), the intervals of motion in the positive direction; used: smooth curves only (the model: falls, rises,
# falls above the axis; f13q10: below the axis on (2, 6), the negative direction; f26q9: four smooth pieces, below the axis on (1, 3)); here another
# function family, a BROKEN LINE (line segments on a grid, as the graphs of 2026 #14) with a HORIZONTAL piece on (2, 4), where the body is at rest,
# so s'(t) > 0 and s'(t) >= 0 differ; the one graph item of unit 3 in this paper; options = the rising parts (right), the rising parts with the
# rest piece (s' >= 0, the "<" vs "<=" switch), the falling part (the negative direction), the parts above the t-axis (position taken for direction)
Q('f37q9', U3[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $s(t)$ الذي يُمثّل موقع جسم يتحرّك في مسار مستقيم في الفترة الزمنية $[0,\,9]$ ، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، ويتكوّن المنحنى من قطع مستقيمة. الفترات الزمنية التي يتحرّك فيها الجسم في الاتجاه الموجب هي:",
  [O(r'(0,\ 2),\ (6,\ 9)', S_(Tuple(0, 2), Tuple(6, 9)), 'tset'), O(r'(0,\ 4),\ (6,\ 9)', S_(Tuple(0, 4), Tuple(6, 9)), 'tset'),
   O(r'(4,\ 6)', S_(Tuple(4, 6)), 'tset'), O(r'(1,\ 5),\ (8,\ 9)', S_(Tuple(1, 5), Tuple(8, 9)), 'tset')],
  r"الاتجاه الموجب يعني $v(t)=s'(t)>0$ ، أي أنّ منحنى $s(t)$ صاعد" "\n"
  r"المنحنى صاعد في $(0,\,2)$ و $(6,\,9)$ ، وأفقي في $(2,\,4)$ (الجسم ساكن: $v=0$) ، ونازل في $(4,\,6)$ ؛ إذن الفترتان $(0,\,2)$ و $(6,\,9)$",
  truth=rising37, figure=figure('f37q9', fig_st37(), 4.0, 3.0), tag='الحركة: اتجاه الحركة والسكون'),
# [7d] 2025 #6 (dy/dx of (a + sin 2x)/(b + cos 2x): the numerator simplified by sin^2 + cos^2 = 1, the denominator rewritten by a double-angle identity):
# another function family, the single-angle quotient sin x/(sin x + cos x), whose numerator cos x (sin x + cos x) - sin x (cos x - sin x) collapses to 1
# by sin^2 + cos^2 = 1 and whose denominator (sin x + cos x)^2 is rewritten as 1 + sin 2x, as the model rewrites its denominator (published:
# (3 + sin 2x)/(2 + cos 2x), (2 + sin 2x)/(4 + cos 2x); f7q12, f18q12: (1 +- sin 2x)/(c - cos 2x); f21q12: cos 2x/(1 + sin 2x), options +-2/(1 + sin 2x);
# the expression (sin x + cos x)/(sin x - cos x) is f29q5); options = sign (the numerator of the quotient rule in reverse order) x the identity
# (sin x + cos x)^2 = 1 + sin 2x vs 1 - sin 2x (the middle term's sign switched)
Q('f37q10', U3[2], 'hard',
  F(r"إذا كان: $y=«0»$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'\frac{\sin x}{\sin x+\cos x}', sin(x)/(sin(x)+cos(x)))),
  [O(r'\frac{1}{1+\sin 2x}', 1/(1+sin(2*x))), O(r'\frac{-1}{1+\sin 2x}', -1/(1+sin(2*x))),
   O(r'\frac{1}{1-\sin 2x}', 1/(1-sin(2*x))), O(r'\frac{-1}{1-\sin 2x}', -1/(1-sin(2*x)))],
  r"$\dfrac{dy}{dx}=\dfrac{\cos x(\sin x+\cos x)-\sin x(\cos x-\sin x)}{(\sin x+\cos x)^2}=\dfrac{\cos^2x+\sin^2x}{(\sin x+\cos x)^2}$" "\n"
  r"$\cos^2x+\sin^2x=1$ ، و $(\sin x+\cos x)^2=1+2\sin x\cos x=1+\sin 2x$ ، إذن $\dfrac{dy}{dx}=\dfrac{1}{1+\sin 2x}$",
  truth=Dx(sin(x)/(sin(x)+cos(x))), tag='مشتقة القسمة'),
# [l2e] E (expected; WB u3-l2 #18: f = ln x/x, f''), template 2024 #5 (second derivative at a point): another function family, the EXPONENTIAL over x^2,
# f = e^x/x^2 at x = 2 (used, all with ln x: ln x/x^2 at 1, (1 + ln x)/x at e, 4 ln x/x at 1, the book's ln x/x; e^x/x itself is f30q26), where
# f' = e^x(x - 2)/x^3 vanishes and f'' = e^x(x^2 - 4x + 6)/x^4 -> e^2/8; options = sign (the numerator of the quotient rule in reverse order) x the
# denominator (x^3)^2 = x^6 kept or left as x^3 (e^2)
Q('f37q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x\ne0$ ، فإنّ $f''(2)$ هي:", (r'\frac{e^{x}}{x^{2}}', exp(x)/x**2)),
  [O(r'\frac{e^{2}}{8}', exp(2)/8), O(r'-\frac{e^{2}}{8}', -exp(2)/8), O(r'e^{2}', exp(2)), O(r'-e^{2}', -exp(2))],
  r"$f'(x)=\dfrac{e^x\cdot x^2-e^x\cdot2x}{x^4}=\dfrac{e^x(x-2)}{x^3}$" "\n"
  r"$f''(x)=\dfrac{e^x(x-1)\cdot x^3-e^x(x-2)\cdot3x^2}{x^6}=\dfrac{e^x(x^2-4x+6)}{x^4}$ ، إذن $f''(2)=\dfrac{e^2(4-8+6)}{16}=\dfrac{e^2}{8}$",
  truth=diff(exp(x)/x**2, x, 2).subs(x, 2), tag='المشتقات العليا'),
# [bg3.3-9] BOOK gap (not in papers 1-30): a self-intersecting parametric curve, two values of t give one point, so there are two tangent slopes there;
# book S1 p. 122 ex. 52 (x = sin 2t, y = sin 3t at the origin); template 2026 #15 (dy/dx of a parametric curve) with the step of f28q15 (the parameter
# found from the point, where one root was REJECTED): x = t^2, y = t^3 - 9t at (9, 0), where t = 3 and t = -3 BOTH give the point, slopes
# (3t^2 - 9)/(2t) = 3 and -3; options = both values of t vs t = 3 only (the negative root dropped) x dy/dx vs dx/dy (+-1/3)
Q('f37q12', U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، فإنّ جميع قيم ميل المماس لهذا المنحنى عند النقطة $(9,\,0)$ هي:",
    (r't^{2}', X37Q12), (r't^{3}-9t', Y37Q12)),
  [O(r'\pm 3', S_(3, -3), 'set'), O('3', S_(3), 'set'), O(r'\pm\frac{1}{3}', S_(R(1, 3), -R(1, 3)), 'set'), O(r'\frac{1}{3}', S_(R(1, 3)), 'set')],
  r"$t^2=9 \Rightarrow t=3$ أو $t=-3$ ، وكلتا القيمتين تعطي $y=t^3-9t=0$ ، فالمنحنى يمرّ بالنقطة $(9,\,0)$ مرّتين" "\n"
  r"$\dfrac{dy}{dx}=\dfrac{3t^2-9}{2t}$: عند $t=3$: $\dfrac{18}{6}=3$ ، وعند $t=-3$: $\dfrac{18}{-6}=-3$",
  truth=slopes37, tag='مشتقة المعادلات الوسيطية'),
# [8f2] 2024s #11 (log_4 of a quadratic at a point, 7/(10 ln 4)): a FRACTIONAL base, log_(1/2)(x^2 + 3x) at x = 1 with u(1) = 4 and u'(1) = 5, where
# ln(1/2) = -ln 2 makes the slope negative although u increases (published: log_3(x^2 + 4x), log_5(x^2 + 1), log_2(x^2 + 4); f10q13: log_7(x^2 - 3x);
# f19q14: log_6(x^2 - 5); f24q14: log_5(12 + x - x^2), a downward quadratic; every base greater than 1); options = sign (ln(1/2) taken as ln 2) x
# divided by u(1) = 4 or not, the model's chain-factor slip
Q('f37q13', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، فإنّ $f'(1)$ هي:", (r'\log_{\frac{1}{2}}(x^{2}+3x)', log(x**2+3*x, R(1, 2)))),
  [O(r'-\frac{5}{4\ln 2}', -5/(4*log(2))), O(r'\frac{5}{4\ln 2}', 5/(4*log(2))), O(r'-\frac{5}{\ln 2}', -5/log(2)), O(r'\frac{5}{\ln 2}', 5/log(2))],
  r"$f'(x)=\dfrac{2x+3}{(x^2+3x)\ln\frac12}$ ، و $\ln\frac12=-\ln2$" "\n" r"$f'(1)=\dfrac{2+3}{(1+3)\ln\frac12}=\dfrac{5}{-4\ln2}=-\dfrac{5}{4\ln2}$",
  truth=diff(log(x**2+3*x, R(1, 2)), x).subs(x, 1), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8a] 2023 #1 (f'(x) of e^(cbrt x)): the root of a LINEAR function in the exponent, e^(sqrt(4x + 1)), so the chain rule acts twice and the inner 4
# cancels the 2 of the root (published: cbrt x, the fourth root, cbrt(x^2); f6q14: sqrt(x^3); f12q15: cbrt(x^5); f29q13: 1/sqrt x, all powers of x
# alone); options = the inner factor 4 kept (coefficient 2) or lost (1/2) x the root in the denominator or flipped to the numerator, the model's grid
Q('f37q14', U3[3], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>-\frac{1}{4}$ ، فإنّ $f'(x)$ هي:", (r'e^{\sqrt{4x+1}}', exp(sqrt(4*x+1)))),
  [O(r'\frac{2e^{\sqrt{4x+1}}}{\sqrt{4x+1}}', 2*exp(sqrt(4*x+1))/sqrt(4*x+1)), O(r'\frac{e^{\sqrt{4x+1}}}{2\sqrt{4x+1}}', exp(sqrt(4*x+1))/(2*sqrt(4*x+1))),
   O(r'2\sqrt{4x+1}\,e^{\sqrt{4x+1}}', 2*sqrt(4*x+1)*exp(sqrt(4*x+1))), O(r'\frac{\sqrt{4x+1}}{2}e^{\sqrt{4x+1}}', sqrt(4*x+1)/2*exp(sqrt(4*x+1)))],
  r"$f'(x)=e^{\sqrt{4x+1}}\cdot\big(\sqrt{4x+1}\big)'=e^{\sqrt{4x+1}}\cdot\dfrac{4}{2\sqrt{4x+1}}=\dfrac{2e^{\sqrt{4x+1}}}{\sqrt{4x+1}}$",
  truth=Dx(exp(sqrt(4*x+1))), tag='مشتقة الاقتران الأسي'),
# [9b2] 2024 #10 (dy/dx of x^(1/x) by logarithmic differentiation, answer in x and y): a ROOT as the base, y = (sqrt x)^x, so ln y = x ln sqrt x
# = (x/2) ln x and the log law brings down the 1/2 (published: x^(3/x), x^(sin x), x^(sqrt x), x^(ln x), (2x)^x; f9q16: x^(1/x^2); f11q16: (ln x)^x;
# f23q17: (x + 1)^x at x = 1; x^(e^x) is f1q17's 9b1); options = the factor y kept or forgotten x the 1/2 of ln sqrt x = (1/2) ln x kept or lost
Q('f37q15', U3[4], 'medium',
  F(r"إذا كانت: $y=«0»\ ,\ x>0$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'(\sqrt{x})^{x}', sqrt(x)**x)),
  [O(r'\frac{y}{2}(1+\ln x)', y/2*(1+log(x))), O(r'\frac{1}{2}(1+\ln x)', (1+log(x))/2), O(r'y(1+\ln x)', y*(1+log(x))), O(r'1+\ln x', 1+log(x))],
  r"$\ln y=x\ln\sqrt{x}=\dfrac{x}{2}\ln x$ ، فباشتقاق الطرفين: $\dfrac1y\dfrac{dy}{dx}=\dfrac12\ln x+\dfrac{x}{2}\cdot\dfrac1x=\dfrac12(1+\ln x)$" "\n"
  r"$\dfrac{dy}{dx}=\dfrac{y}{2}(1+\ln x)$",
  truth=y*diff(x*log(x)/2, x), tag='الاشتقاق اللوغاريتمي'),
# [l4b] E (expected; WB u3-l4 #2: xy = sin(x + y)), template 2026 #16: the product moved to the TRIG side, y = x sin(x + y) at (pi, 0), where
# sin(pi) = 0 kills the first term and y' appears on both sides (published: xy = sin(x + 2y) at (pi, 0); f8q17: xy = sin(y - x) at (0, pi); f12q17:
# xy = cos(x + y) at (0, pi/2); f24q16: xy^2 = tan(x + y) at (0, pi)); options = cos(pi) = -1 vs +1 x the inner derivative (1 + y') vs 1 (y treated
# as a constant inside the sine)
Q('f37q16', U3[4], 'medium',
  F(r"إذا كان: $y=«0»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(\pi,\,0)$ هي:", (r'x\sin(x+y)', x*sin(x+y))),
  [O(r'-\frac{\pi}{\pi+1}', -pi/(pi+1)), O(r'-\frac{\pi}{\pi-1}', -pi/(pi-1)), O(r'-\pi', -pi), O(r'\pi', pi)],
  r"$\dfrac{dy}{dx}=\sin(x+y)+x\cos(x+y)\left(1+\dfrac{dy}{dx}\right)$" "\n"
  r"عند $(\pi,\,0)$: $\sin\pi=0$ ، $\cos\pi=-1$: $\dfrac{dy}{dx}=-\pi\left(1+\dfrac{dy}{dx}\right) \Rightarrow (1+\pi)\dfrac{dy}{dx}=-\pi \Rightarrow \dfrac{dy}{dx}=-\dfrac{\pi}{\pi+1}$",
  truth=imp(x*sin(x+y)-y, (pi, 0)), tag='الاشتقاق الضمني عند نقطة'),
# [10h] 2026 #18: a cylinder (figure with height and diameter) filled in L/min, constant dh/dt in m/min; earlier uses: f1q18 (a pool), f3q18 (a milk
# vessel), f20q18 (a grain silo in m^3/h), f28q18 (an aquarium, drained), and in the banks rooftop tanks, a well, an oil barrel, a water heater; here
# a new vessel, a farm's IRRIGATION tank WIDER than high (3 m high, base diameter 6 m, r^2 = 9 > the height 3), filled from a well at 360 L/min
# (rates used 3-450 L/min, never 360); options = L -> m^3 conversion done or not x base area pi r^2 vs the height used instead of r^2, as the model
Q('f37q17', U3[5], 'medium',
  r"يُبيّن الشكل الآتي خزّانًا أسطوانيًّا لريّ مزرعة، ارتفاعه $3\ \text{m}$ ، وطول قُطر قاعدته $6\ \text{m}$. إذا ضُخّ الماء إلى الخزّان من بئر بمعدّل $360\ \text{L/min}$ ، فإنّ معدّل تغيّر ارتفاع الماء في الخزّان عند أيّ لحظة هو:",
  [O(r'\frac{1}{25\pi}', 1/(25*pi), units='m/min'), O(r'\frac{3}{25\pi}', 3/(25*pi), units='m/min'), O(r'\frac{40}{\pi}', 40/pi, units='m/min'),
   O(r'\frac{120}{\pi}', 120/pi, units='m/min')],
  r"$360\ \text{L/min}=0.36\ \text{m}^3\text{/min}$ ، و $r=3\ \text{m}$" "\n"
  r"$V=\pi r^2h=9\pi h \Rightarrow 0.36=9\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=\dfrac{0.04}{\pi}=\dfrac{1}{25\pi}\ \text{m/min}$",
  truth=R(360, 1000)/(pi*3**2),
  figure=figure('f37q17', fig_tank37(), 3.4, 2.6), tag='معدلات مرتبطة مع تحويل الوحدات'),
# [bg3.5-9] BOOK gap (not in papers 1-30): the shadow on a WALL from a lamp on the ground, H = k/x (a reciprocal, not the linear shadow of a lamp post,
# f25q18); book S1 p. 147 ex. 21 (wall 12 m, man 2 m walking toward the wall at 1.6 m/s, 4 m from the wall -> -0.6 m/s); template 2023 #11 (a rate with
# its sign) with the applied figure of 2026 #18: a spotlight on a theatre floor, the back wall 10 m away, an actor 1.8 m tall walking from the wall
# TOWARD the light at 1.6 m/s (the other direction from the book), 4 m from the wall: H = 18/x, x = 6, dH/dt = 0.8 m/s; options = sign (dx/dt = -1.6
# while approaching the light) x the distance from the light (6) vs the given distance from the wall (4) used as x
Q('f37q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي مصباحًا مثبّتًا على أرضية مسرح يُضيء الجدار الخلفي للمسرح الذي يبعد عنه $10\ \text{m}$. إذا سار ممثّل طوله $1.8\ \text{m}$ من الجدار نحو المصباح بسرعة $1.6\ \text{m/s}$ ، فإنّ معدّل تغيّر طول ظلّه على الجدار لحظة كان على بُعد $4\ \text{m}$ من الجدار هو:",
  [O('0.8', R(4, 5), units='m/s'), O('-0.8', -R(4, 5), units='m/s'), O('1.8', R(9, 5), units='m/s'), O('-1.8', -R(9, 5), units='m/s')],
  r"ليكن $x$ بُعد الممثّل عن المصباح، و $H$ طول ظلّه على الجدار. من تشابه المثلثين: $\dfrac{H}{10}=\dfrac{1.8}{x} \Rightarrow H=\dfrac{18}{x}$" "\n"
  r"$\dfrac{dH}{dt}=-\dfrac{18}{x^2}\cdot\dfrac{dx}{dt}$ ، والممثّل يقترب من المصباح: $\dfrac{dx}{dt}=-1.6\ \text{m/s}$ ، و $x=10-4=6\ \text{m}$" "\n"
  r"$\dfrac{dH}{dt}=-\dfrac{18}{36}\times(-1.6)=0.8\ \text{m/s}$",
  truth=lambda: (lambda D_, m_, v_, w_: -m_*D_/(D_ - w_)**2*v_)(10, R(9, 5), -R(8, 5), 4),
  figure=figure('f37q18', fig_wall37(), 3.8, 2.3), tag='معدلات مرتبطة: الظل وتشابه المثلثات'),
]
