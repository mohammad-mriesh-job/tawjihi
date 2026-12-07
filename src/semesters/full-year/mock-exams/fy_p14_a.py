"""Full-year mock paper 14, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F14Q14 = [(0, 1), (3, 7), (5, 1), (7, 5)]        # f14q14: graph of f; 2x = 4 lies on the falling piece (slope -3), x = 2 on the rising one (slope 2)
G14Q15 = -1 + 2*(x - 3)                           # f14q15: a g with g(3) = -1, g'(3) = 2
FP14Q15 = -5 + R(9, 4)*(x + 1)                    # f14q15: an f' with f'(-1) = -5 and f'(3) = 4 (the decoy)
Z14, W14 = 2 + 2j, -3 + 3j                        # f14q24: the two drawn numbers


def flat_points14(G):
    """f14q16: the points of the curve G(x, y) = 0 where dy/dx = -G_x/G_y is zero (G_x = 0 there and G_y is not)."""
    pts = solve([diff(G, x), G], [x, y], dict=True)
    return FiniteSet(*[Tuple(p_[x], p_[y]) for p_ in pts if p_[x].is_real and p_[y].is_real and diff(G, y).subs(p_) != 0])


def fig_cam14():
    """a camera hanging on cables above a football pitch follows a player running toward the point below it (f14q18): the height
    20 m, the distance x and the angle theta at the camera between the vertical and the line of sight."""
    def draw(fig, ax):
        from matplotlib.patches import Rectangle, Arc, Circle
        ax.set_aspect('equal'); ax.axis('off')
        H, px = 3.0, 4.2
        ax.plot([-1.7, 6.3], [0, 0], color='#2e7d32', lw=2.4)
        ax.plot([-1.5, 0, 1.5], [H + 0.85, H + 0.13, H + 0.85], color='#888888', lw=1)
        ax.add_patch(Rectangle((-0.24, H - 0.05), 0.48, 0.24, fc='#333333', ec='#333333'))
        ax.plot([0, 0], [0, H - 0.05], color='#555555', lw=1, ls='--')
        ax.add_patch(Circle((px, 0.78), 0.11, color='#d04a1a'))
        ax.plot([px, px], [0.67, 0.32], color='#d04a1a', lw=1.6)
        ax.plot([px - 0.16, px, px + 0.16], [0.02, 0.32, 0.02], color='#d04a1a', lw=1.6)
        ax.plot([px - 0.2, px, px + 0.2], [0.42, 0.58, 0.48], color='#d04a1a', lw=1.4)
        ax.plot([0, px], [H - 0.05, 0.45], color='#1f5fbf', lw=1.3)
        phi = math.degrees(math.atan2(0.45 - (H - 0.05), px))
        ax.add_patch(Arc((0, H - 0.05), 1.3, 1.3, theta1=-90, theta2=phi, color='#1f5fbf', lw=1))
        ax.text(0.3, H - 1.05, r'$\theta$', fontsize=12, color='#1f5fbf')
        ax.annotate('', (-1.2, 0), (-1.2, H - 0.05), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(-1.35, H/2, r'$20\ \mathrm{m}$', fontsize=10, ha='right', va='center')
        ax.annotate('', (0, -0.38), (px, -0.38), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(px/2, -0.82, r'$x$', fontsize=12, ha='center')
        ax.annotate('', (px - 1.0, 1.2), (px + 0.4, 1.2), arrowprops=dict(arrowstyle='->', color='#333333', lw=1.2))
        ax.set_xlim(-3.0, 6.5); ax.set_ylim(-1.05, H + 1.0)
    return draw


def fig_zw14():
    """the numbers z = 2 + 2i and w = -3 + 3i drawn as vectors on a grid (f14q24)."""
    def draw(fig, ax):
        complex_axes(ax, 4)
        for p_, nm, off in ((Z14, 'z', (0.18, -0.12)), (W14, 'w', (-0.6, 0.12))):
            ax.annotate('', (p_.real, p_.imag), (0, 0), arrowprops=dict(arrowstyle='->', color=LINE, lw=1.6))
            ax.plot(p_.real, p_.imag, 'o', color=LINE, ms=4, zorder=5)
            ax.text(p_.real + off[0], p_.imag + off[1], f'${nm}$', fontsize=12, color=LINE)
    return draw


A14 = [
# ---------------- unit 1
# [a8] E (expected), template 2026 #1: set of zeros of a cubic, no root given, x^3 - 7x^2 + 4x + 12: the rational zero -1 found at the second trial
# (published: x^3 - 4x^2 - 7x + 10, the zero 1 at the first trial); options = sets with sign slips (all signs reversed: the zeros read off the factors
# with their signs; the trial zero's sign: 1 for the factor (x + 1); the quadratic x^2 - 8x + 12 factored as (x + 2)(x + 6))
Q('f14q1', U1[1], 'medium',
  F(r"مجموعة أصفار الاقتران: $f(x)=«0»$ هي:", (r'x^{3}-7x^{2}+4x+12', x**3-7*x**2+4*x+12)),
  [O(r'\{-1,\ 2,\ 6\}', S_(-1, 2, 6), 'set'), O(r'\{1,\ -2,\ -6\}', S_(1, -2, -6), 'set'),
   O(r'\{1,\ 2,\ 6\}', S_(1, 2, 6), 'set'), O(r'\{-1,\ -2,\ -6\}', S_(-1, -2, -6), 'set')],
  r"$f(1)=1-7+4+12=10\ne0$ ، $f(-1)=-1-7-4+12=0$ ، وبالقسمة التركيبية على $(x+1)$: $1,\ -7,\ 4,\ 12 \to 1,\ -8,\ 12,\ 0$" "\n"
  r"$x^2-8x+12=(x-2)(x-6)=0$ ، فالأصفار: $-1,\ 2,\ 6$",
  truth=lambda: roots(x**3-7*x**2+4*x+12), tag='الأصفار النسبية وحل المعادلة'),
# [e3] E (expected; WB u1-l1 #11), template 2026 #17 (list of small integers): a conical paper cup, h = r + 5, V = 48 pi -> r^3 + 5r^2 - 144 = 0 -> r = 4
# (published: a cone with h = r + 1, V = 12 pi; no other cone than that 3-4-5 shape gives an integer when the 1/3 is forgotten, so that slip is not used);
# options = r, the height h = 9, the diameter 2r = 8, r halved = 2 (the value found taken as the diameter)
Q('f14q2', U1[1], 'medium',
  r"كوب ورقي على شكل مخروط دائري قائم، يزيد ارتفاعه $h$ بمقدار $5\ \text{cm}$ على طول نصف قُطر قاعدته $r$. إذا كانت سعة الكوب $48\pi\ \text{cm}^3$ ، وكان $V=\frac{1}{3}\pi r^{2}h$ ، فإنّ طول نصف قُطر قاعدة الكوب هو:",
  [O('4', 4, units='cm'), O('9', 9, units='cm'), O('8', 8, units='cm'), O('2', 2, units='cm')],
  r"$48\pi=\frac13\pi r^2(r+5) \Rightarrow r^3+5r^2-144=0$" "\n"
  r"$r=4$: $64+80-144=0$ ✔ ، والقسمة التركيبية تعطي $r^2+9r+36$ (لا أصفار حقيقية له) ، إذن $r=4\ \text{cm}$",
  truth=lambda: [r_ for r_ in solve(R(1, 3)*X**2*(X+5)-48, X) if r_.is_real and r_ > 0][0], tag='تطبيق حياتي على نظرية العوامل'),
# [p4] E (expected; WB u1-l2 #6: (36 + 5x)/(16 - x^2)), template 2026 #2: reversed difference of squares (14 + 3x)/(4 - x^2) (published: (15 + x)/(9 - x^2)):
# the sign trap of the factor (2 - x); options = factors (2 - x)(2 + x) kept or read as (x - 2)(x + 2) x sign of the second constant
Q('f14q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{14+3x}{4-x^{2}}', (14+3*x)/(4-x**2))),
  [O(r'\frac{5}{2-x}+\frac{2}{2+x}', 5/(2-x)+2/(2+x)), O(r'\frac{5}{x-2}-\frac{2}{x+2}', 5/(x-2)-2/(x+2)),
   O(r'\frac{5}{x-2}+\frac{2}{x+2}', 5/(x-2)+2/(x+2)), O(r'\frac{5}{2-x}-\frac{2}{2+x}', 5/(2-x)-2/(2+x))],
  r"$4-x^2=(2-x)(2+x)$ ، و $\dfrac{14+3x}{(2-x)(2+x)}=\dfrac{A}{2-x}+\dfrac{B}{2+x}$ ، فيكون $14+3x=A(2+x)+B(2-x)$" "\n"
  r"$x=2$: $20=4A \Rightarrow A=5$ ؛ $x=-2$: $8=4B \Rightarrow B=2$",
  truth=(14+3*x)/(4-x**2), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i2] 2026 #6 (cos x + sin x tan x = sec x): which is equivalent, here sin x cos x (1 + cot^2 x) -> cot x (use 2: the answer cot x; published starts:
# cos x/(1 - sin^2 x), sec^2 x/tan x - tan x, (csc x - sin x)/cos^2 x, sin x + cos x cot x, tan x + cot x): Pythagorean 1 + cot^2 x = csc^2 x, reciprocal,
# cancel, quotient; options = the identity of cot or of tan (csc^2 x vs sec^2 x) x the square of the identity kept or dropped
Q('f14q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'(1+\cot^{2}x)\sin x\cos x', sin(x)*cos(x)*(1+cot(x)**2))),
  [O(r'\cot x', cot(x)), O(r'\tan x', tan(x)), O(r'\cos x', cos(x)), O(r'\sin x', sin(x))],
  r"$1+\cot^2x=\csc^2x=\dfrac{1}{\sin^2x}$" "\n"
  r"$\sin x\cos x\cdot\dfrac{1}{\sin^2x}=\dfrac{\cos x}{\sin x}=\cot x$",
  truth=sin(x)*cos(x)*(1+cot(x)**2), tag='المتطابقات الأساسية'),
# [d15] E (expected), template 2026 #6: power reduction, cos^2 6x in terms of cos 12x (published: sin^2 5x); options = sign (cos vs sin formula) x angle doubled or not
Q('f14q5', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\cos^{2}6x', cos(6*x)**2)),
  [O(r'\frac{1+\cos 12x}{2}', (1+cos(12*x))/2), O(r'\frac{1-\cos 12x}{2}', (1-cos(12*x))/2),
   O(r'\frac{1+\cos 6x}{2}', (1+cos(6*x))/2), O(r'\frac{1-\cos 6x}{2}', (1-cos(6*x))/2)],
  r"$\cos^2\theta=\dfrac{1+\cos2\theta}{2}$ ، ومع $\theta=6x$ تكون $2\theta=12x$" "\n"
  r"$\cos^26x=\dfrac{1+\cos12x}{2}$",
  truth=cos(6*x)**2, tag='تقليص القوة ونصف الزاوية'),
# [d13] E (expected; WB u2-l2 #19: sin 10x/(sin 9x + sin x)), template 2026 #6: sin 6x/(sin 5x - sin x) -> sin 3x/sin 2x, the DIFFERENCE of sines
# (published: the sine sum sin 8x/(sin 5x + sin 3x), the cosine sum sin 10x/(cos 7x + cos 3x), cos 195 - cos 75); options = fraction inverted x
# the sum formula used for the difference (2 sin 3x cos 2x: cos 3x/cos 2x)
Q('f14q6', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\sin 6x}{\sin 5x-\sin x}', sin(6*x)/(sin(5*x)-sin(x)))),
  [O(r'\frac{\sin 3x}{\sin 2x}', sin(3*x)/sin(2*x)), O(r'\frac{\sin 2x}{\sin 3x}', sin(2*x)/sin(3*x)),
   O(r'\frac{\cos 3x}{\cos 2x}', cos(3*x)/cos(2*x)), O(r'\frac{\cos 2x}{\cos 3x}', cos(2*x)/cos(3*x))],
  r"$\sin5x-\sin x=2\cos\dfrac{5x+x}{2}\sin\dfrac{5x-x}{2}=2\cos3x\sin2x$ ، و $\sin6x=2\sin3x\cos3x$" "\n"
  r"$\dfrac{2\sin3x\cos3x}{2\cos3x\sin2x}=\dfrac{\sin3x}{\sin2x}$",
  truth=sin(6*x)/(sin(5*x)-sin(x)), tag='تحويل المجموع إلى ضرب'),
# [e3] E (expected; WB u2-l3 #3: (1 + cot^2 x)/cot^2 x = 2), template 2026 #8: (csc^2 x - 1)/cos^2 x = 4 -> cot^2 x/cos^2 x = csc^2 x = 4 -> sin x = +-1/2
# in [0, 2 pi) (published: (1 + tan^2 x)/tan^2 x = 4/3); options = csc vs sec x both signs kept or not
Q('f14q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=4$ في الفترة $[0,\,2\pi)$ هي:", (r'\frac{\csc^{2}x-1}{\cos^{2}x}', (csc(x)**2-1)/cos(x)**2)),
  [O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}', r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 5*P/6, 7*P/6, 11*P/6), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}', r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 2*P/3, 4*P/3, 5*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 5*P/3), 'set')],
  r"$\csc^2x-1=\cot^2x$ ، و $\dfrac{\cot^2x}{\cos^2x}=\dfrac{\cos^2x}{\sin^2x}\cdot\dfrac{1}{\cos^2x}=\dfrac{1}{\sin^2x}=\csc^2x$" "\n"
  r"$\csc^2x=4 \Rightarrow \sin^2x=\frac14 \Rightarrow \sin x=\pm\frac12$: $x=\frac{\pi}{6},\ \frac{5\pi}{6},\ \frac{7\pi}{6},\ \frac{11\pi}{6}$",
  truth=lambda: sols((csc(x)**2-1)/cos(x)**2-4, 0, 2*pi), tag='معادلة فيها مقلوب نسبة'),
# [e20] E (expected), template 2026 #8: multiple angle, tan 3x = -1 in [0, pi): 3x runs over [0, 3 pi), three solutions (published: cos 2x = -1/2 and
# tan 2x = -1 in [0, pi), where 2x covers one turn only); options = the interval of 3x extended to [0, 3 pi) or stopped at [0, 2 pi) x sign
# (the reference angle pi/4 used as if tan 3x = 1)
Q('f14q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-1$ في الفترة $[0,\,\pi)$ هي:", (r'\tan 3x', tan(3*x))),
  [O(st(r'\frac{\pi}{4}', r'\frac{7\pi}{12}', r'\frac{11\pi}{12}'), S_(P/4, 7*P/12, 11*P/12), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{7\pi}{12}'), S_(P/4, 7*P/12), 'set'),
   O(st(r'\frac{\pi}{12}', r'\frac{5\pi}{12}', r'\frac{3\pi}{4}'), S_(P/12, 5*P/12, 3*P/4), 'set'), O(st(r'\frac{\pi}{12}', r'\frac{5\pi}{12}'), S_(P/12, 5*P/12), 'set')],
  r"$0\le x<\pi \Rightarrow 0\le3x<3\pi$ ، و $\tan3x=-1 \Rightarrow 3x=\frac{3\pi}{4},\ \frac{7\pi}{4},\ \frac{11\pi}{4}$" "\n"
  r"$x=\frac{\pi}{4},\ \frac{7\pi}{12},\ \frac{11\pi}{12}$",
  truth=lambda: solveset(tan(3*x)+1, x, Interval.Ropen(0, pi)), tag='معادلة بزاوية مضاعفة في فترة'),
# ---------------- unit 3
# [6q] 2024s #9: f'(x) of a root of a power of x, here the fifth root of x^3 (published: the 4th root of x^3, the cube root of x^4), the answer with the root
# in the denominator; options = sign x root in the denominator (exponent -2/5) vs numerator (+2/5), as the published uses
Q('f14q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'\sqrt[5]{x^{3}}', x**R(3, 5))),
  [O(r'\frac{3}{5\sqrt[5]{x^{2}}}', R(3, 5)*x**R(-2, 5)), O(r'-\frac{3}{5\sqrt[5]{x^{2}}}', -R(3, 5)*x**R(-2, 5)),
   O(r'\frac{3}{5}\sqrt[5]{x^{2}}', R(3, 5)*x**R(2, 5)), O(r'-\frac{3}{5}\sqrt[5]{x^{2}}', -R(3, 5)*x**R(2, 5))],
  r"$f(x)=x^{\frac35}$ ، وبقاعدة القوة: $f'(x)=\frac35x^{\frac35-1}=\frac35x^{-\frac25}$" "\n"
  r"$x^{-\frac25}=\dfrac{1}{\sqrt[5]{x^2}}$ ، إذن $f'(x)=\dfrac{3}{5\sqrt[5]{x^2}}$",
  truth=Dx(x**R(3, 5)), tag='قاعدة القوة: اقتران جذري'),
# [6a5] 2024s #6 (3 cot 2x at pi/6) / 2025s #6 (cot pi x at 1/4): k cot of a multiple of x at a special angle, here 4 cot(x/2) at pi/2, the chain factor 1/2
# (published: 3 cot(pi x) at 1/6, 2 tan(pi x) at 1/3, 2 cot 3x at pi/6); options = sign of (cot)' x chain factor 1/2 kept or dropped
Q('f14q10', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{\pi}{2}\right)$ هي:", (r'4\cot\left(\frac{x}{2}\right)', 4*cot(x/2))),
  [O('-4', -4), O('4', 4), O('-8', -8), O('8', 8)],
  r"$f'(x)=4\left(-\csc^2\dfrac{x}{2}\right)\cdot\dfrac12=-2\csc^2\dfrac{x}{2}$" "\n"
  r"$\csc\dfrac{\pi}{4}=\sqrt2$ ، إذن $f'\left(\dfrac{\pi}{2}\right)=-2(2)=-4$",
  truth=Dx(4*cot(x/2)).subs(x, pi/2), tag='مشتقات الاقترانات المثلثية'),
# [7g] 2026 #10: a cube root times a polynomial with the constant b, f'(a) given at a negative a, here a = -8 (use 2 of the second set; published at -1:
# cbrt(x)(b - x), cbrt(x)(x^2 + b), cbrt(x)(2x + b); sqrt(x)(x + b) at 4, sqrt(x)(b - x) at 9, the 4th root at 1); options = small integers
# (the 1/3 of the root's derivative dropped: 12; cbrt(-8) taken as 2: -28; the second term of the product rule dropped: -4)
Q('f14q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(-8)=-1$ ، فإنّ قيمة الثابت $b$ هي:", (r'\sqrt[3]{x}\,(x+b)', x**R(1, 3)*(x+b))),
  [O('20', 20), O('12', 12), O('-28', -28), O('-4', -4)],
  r"$f'(x)=\frac13x^{-\frac23}(x+b)+\sqrt[3]{x}$ ، و $\sqrt[3]{-8}=-2$ ، $(-8)^{\frac23}=4$" "\n"
  r"$f'(-8)=\dfrac{b-8}{12}-2=-1 \Rightarrow \dfrac{b-8}{12}=1 \Rightarrow b=20$",
  truth=lambda: solve(diff(-(-x)**R(1, 3)*(x+b), x).subs(x, -8)+1, b)[0], tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [n25-12] NEW idea (not in papers 1-10; first form f25q12): a combination of derivatives of a PRODUCT (the product rule twice); source: the 2008
# book's higher derivatives (as f25q12); template 2026 #11 (a combination of f'' and f' in which terms cancel): another function family, a
# polynomial times a trig function, f = x sin x, and the combination f'' + f = 2 cos x (the x sin x terms cancel; f25q12: e^(-x) sin x with
# f'' + 2f'); options = the grid of f25q12: the sign of (cos x)' kept or slipped to +sin x in f'' x the combination or f'' alone (f not added)
Q('f14q12', U3[2], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''(x)+f(x)$ هي:", (r'x\sin x', x*sin(x))),
  [O(r'2\cos x', 2*cos(x)), O(r'2\cos x+2x\sin x', 2*cos(x)+2*x*sin(x)), O(r'2\cos x-x\sin x', 2*cos(x)-x*sin(x)),
   O(r'2\cos x+x\sin x', 2*cos(x)+x*sin(x))],
  r"$f'(x)=\sin x+x\cos x$" "\n"
  r"$f''(x)=\cos x+\cos x-x\sin x=2\cos x-x\sin x$" "\n"
  r"$f''(x)+f(x)=2\cos x-x\sin x+x\sin x=2\cos x$",
  truth=Dx(Dx(x*sin(x))) + x*sin(x), tag='المشتقات العليا وتراكيبها'),
# [8g] 2025 #8 (f'(0) of c e^(x^n) sqrt(kx + b), one term vanishes at 0): another form, the ROOT term vanishes: e^(-2x) sqrt(x^2 + 9), where
# (sqrt(x^2 + 9))' = x/sqrt(x^2 + 9) is 0 at x = 0 and the exponential, with a linear exponent, survives (published: 6e^(x^2) sqrt(3x + 4),
# 2e^(x^4) sqrt(5x + 1), 4e^(x^3) sqrt(2x + 9), 3e^(x^2) sqrt(2x + 1), 8e^(-x^2) sqrt(6x + 16), 6 sqrt(4x + 9) cos 2x: the root of a linear inner
# always survives there); options = sign x magnitude of the chain factor -2 of e^(-2x) (its minus lost: 6; the factor 2 lost: -3; both: 3)
Q('f14q13', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(0)$ هي:", (r'e^{-2x}\sqrt{x^{2}+9}', exp(-2*x)*sqrt(x**2+9))),
  [O('-6', -6), O('6', 6), O('-3', -3), O('3', 3)],
  r"$f'(x)=-2e^{-2x}\sqrt{x^2+9}+e^{-2x}\cdot\dfrac{2x}{2\sqrt{x^2+9}}=-2e^{-2x}\sqrt{x^2+9}+\dfrac{x\,e^{-2x}}{\sqrt{x^2+9}}$" "\n"
  r"$f'(0)=-2(1)(3)+0=-6$",
  truth=Dx(exp(-2*x)*sqrt(x**2+9)).subs(x, 0), tag='مشتقة الضرب'),
# [8k3] E (expected: chain rule from one graph), template 2026 #14: h = f(2x) from a piecewise-linear graph (figure; published: sqrt(f(x)) and f(x^2));
# options = chain factor 2 kept or lost x f' read at 2x = 4 (the falling piece) or at x = 2 (the rising piece)
Q('f14q14', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$. إذا كان: $h(x)=f(2x)$ ، فإنّ $h'(2)$ هي:",
  [O('-6', -6), O('-3', -3), O('4', 4), O('2', 2)],
  r"$h'(x)=2f'(2x)$ ، إذن $h'(2)=2f'(4)$" "\n"
  r"$x=4$ على القطعة من $(3,7)$ إلى $(5,1)$ وميلها $\dfrac{1-7}{5-3}=-3$ ، فـ $h'(2)=2(-3)=-6$",
  truth=lambda: (lambda fv, fs: 2*fs(4))(*pw(F14Q14)),
  figure=figure('f14q14', fig_one(F14Q14, (0, 7), (0, 7), (6.1, 1.4)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [8j] 2025s #9: (f o g)'(a) from a list of four values, here at a = 3 with g(3) = -1 and f'(3) the decoy (published: f'(-1) the decoy at a = -1,
# f(3) the decoy, g'(3) the decoy in g(f(x))); options = f' at g(3) = -1 or at 3 (the decoy) x the chain factor g'(3) kept or lost
Q('f14q15', U3[3], 'easy',
  r"إذا كان: $h(x)=(f\circ g)(x)$ ، وكان: $g(3)=-1$ ، $g'(3)=2$ ، $f'(-1)=-5$ ، $f'(3)=4$ ، فإنّ $h'(3)$ هي:",
  [O('-10', -10), O('8', 8), O('-5', -5), O('4', 4)],
  r"$h'(x)=f'(g(x))\cdot g'(x)$ ، إذن $h'(3)=f'(g(3))\cdot g'(3)=f'(-1)\cdot g'(3)$" "\n"
  r"$h'(3)=(-5)(2)=-10$",
  truth=lambda: diff(integrate(FP14Q15, x).subs(x, G14Q15), x).subs(x, 3), tag='قاعدة السلسلة من قيم معطاة'),
# [n29-17] NEW idea (not in papers 1-10; first form f29q17): the points of a horizontal tangent of an IMPLICIT curve; source: WB u3-l4 (as f29q17);
# template 2023 #7 (the points of a horizontal tangent) with 2026 #16 (implicit slope): another curve family, a CUBIC in y, x^2 + y^3 = 9y (published
# implicit curves: 2x^2 - xy + 2y^2 = 30 (f29q17); x^2 + xy + y^2 = 12 and x^2 + 4y^2 - 4x - 8y = 8 in the semester-1 mocks), dy/dx = 2x/(9 - 3y^2) = 0
# -> x = 0 -> y^3 - 9y = 0 -> three points; options = the 2x2 grid of the two root slips: y = 0 kept or lost (y^3 = 9y divided by y) x y = -3 kept
# or lost (the square root of 9 taken as 3 only)
Q('f14q16', U3[4], 'medium',
  F(r"النقاط التي يكون عندها لمنحنى العلاقة: $«0»=9y$ مماس أفقي هي:", (r'x^{2}+y^{3}', x**2+y**3)),
  [O(r'(0,\ 0),\ (0,\ 3),\ (0,\ -3)', S_(Tuple(0, 0), Tuple(0, 3), Tuple(0, -3)), 'tset'),
   O(r'(0,\ 3),\ (0,\ -3)', S_(Tuple(0, 3), Tuple(0, -3)), 'tset'),
   O(r'(0,\ 0),\ (0,\ 3)', S_(Tuple(0, 0), Tuple(0, 3)), 'tset'),
   O(r'(0,\ 3)', S_(Tuple(0, 3)), 'tset')],
  r"$2x+3y^2\dfrac{dy}{dx}=9\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=\dfrac{2x}{9-3y^2}$" "\n"
  r"المماس أفقي: $2x=0 \Rightarrow x=0$ ، وبالتعويض: $y^3=9y \Rightarrow y(y^2-9)=0 \Rightarrow y=0,\ 3,\ -3$ (والمقام $9-3y^2\ne0$ عندها)",
  truth=lambda: flat_points14(x**2+y**3-9*y), tag='نقاط المماس الأفقي'),
# [9c] 2026 #17 (sqrt x + sqrt y = 5): use 1, sqrt x + sqrt y = 4 at the lattice point (9, 1), the X-intercept (published c: 6, 7; and sqrt x - sqrt y = 1 for the
# x-intercept); options = values from slips (sign slip when solving for x: 6; stopped at x - 9 = 3: 3; the y-intercept: 4)
Q('f14q17', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=4$ عند النقطة $(9,\,1)$ ، فإنّ المقطع $x$ للمستقيم $l$ هو:", (r'\sqrt{x}+\sqrt{y}', sqrt(x)+sqrt(y))),
  [O('12', 12), O('6', 6), O('3', 3), O('4', 4)],
  r"$\dfrac{1}{2\sqrt x}+\dfrac{1}{2\sqrt y}\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{\sqrt y}{\sqrt x}=-\dfrac13$" "\n"
  r"$l$: $y-1=-\dfrac13(x-9)$ ، وعند $y=0$: $x-9=3 \Rightarrow x=12$",
  truth=tangent_x_intercept(sqrt(x)+sqrt(y)-4, (9, 1)), tag='مماس منحنى علاقة ضمنية'),
# [10d] 2025 #12: an observer at a height above a straight path watching an object at a constant speed, dtheta/dt when it is right below (figure); new context:
# a camera hanging on cables 20 m above a football pitch following a player running at 18 km/h (published: a photographer on a roof and a bus, a helicopter and
# a car, a bridge and a boat, a watchtower and a runner); options = sign x km/h not converted to m/h
Q('f14q18', U3[5], 'medium',
  r"كاميرا معلّقة بأسلاك فوق ملعب كرة قدم على ارتفاع ثابت $20\ \text{m}$ ، تتابع لاعبًا يركض في خط مستقيم نحو النقطة الواقعة أسفلها بسرعة ثابتة تبلغ $18\ \text{km/h}$ كما في الشكل الآتي، فإنّ معدّل تغيّر الزاوية $\theta$ عندما يكون اللاعب أسفل الكاميرا تمامًا هو:",
  [O('-900', -900, units='rad/h'), O('900', 900, units='rad/h'), D('-0.9', units='rad/h'), D('0.9', units='rad/h')],
  r"$18\ \text{km/h}=18000\ \text{m/h}$ ، و $\tan\theta=\dfrac{x}{20}$ ، فـ $\sec^2\theta\,\dfrac{d\theta}{dt}=\dfrac{1}{20}\dfrac{dx}{dt}$" "\n"
  r"أسفل الكاميرا تمامًا: $x=0$ ، $\theta=0$ ، $\sec0=1$ ، و $\dfrac{dx}{dt}=-18000$ ، إذن $\dfrac{d\theta}{dt}=-\dfrac{18000}{20}=-900\ \text{rad/h}$",
  truth=lambda: (diff(atan(X/20), X)*(-18000)).subs(X, 0),
  figure=figure('f14q18', fig_cam14(), 3.6, 2.6), tag='معدلات مرتبطة: معدل تغير زاوية'),
# ---------------- unit 4
# [11b] 2023 #19: x and y on both sides of the equality (WB u4-l1 #25-26 form), a simple system: x - y = 1 and x + 2y = 7 -> y = 2 (published: x at once from
# the real parts; 2x + y = 8, x + 2y = 7 -> x + y; a system solved by adding -> x); options = list (-y moved to the left without changing its sign: x = 7,
# y = 6; the two equations subtracted in opposite orders: -2; the -y of the right side dropped, x + y = 7: 3)
Q('f14q19', U4[1], 'medium',
  r"إذا كان: $(3x-y)+(x+y)\,i=(2x+1)+(7-y)\,i$ ، حيث $x$ و $y$ عددان حقيقيان، فإنّ قيمة $y$ هي:",
  [O('2', 2), O('6', 6), O('-2', -2), O('3', 3)],
  r"الحقيقيان: $3x-y=2x+1 \Rightarrow x-y=1$ ، والتخيليان: $x+y=7-y \Rightarrow x+2y=7$" "\n"
  r"بالطرح: $3y=6 \Rightarrow y=2$ (و $x=3$)",
  truth=lambda: solve([3*X-Y-(2*X+1), X+Y-(7-Y)], [X, Y])[Y], tag='تساوي عددين مركبين', lead=NOTE_I(19, 25)),
# [n29-21] NEW idea (not in papers 1-10; first form f29q21): a number written like a trig form but with a NEGATIVE modulus is not a trig form; source:
# 2008 book u4-l1 (the trig form needs r > 0; as f29q21); template 2025s #20 / 2026 #19 (the argument of a given number): another quadrant,
# -4(cos 5pi/6 + i sin 5pi/6) = 2 sqrt3 - 2i lies in the 4th quadrant (f29q21: the angle pi/3 of the 1st quadrant sent to the 3rd), Arg = -pi/6;
# options = the slips of f29q21: the minus dropped (5pi/6), the minus put into the angle as -theta (-5pi/6), pi added without the principal value (11pi/6)
Q('f14q20', U4[1], 'medium',
  r"إذا كان: $z=-4\left(\cos\frac{5\pi}{6}+i\sin\frac{5\pi}{6}\right)$ ، فإنّ $\text{Arg}(z)$ هي:",
  [O(r'-\frac{\pi}{6}', -P/6), O(r'\frac{5\pi}{6}', 5*P/6), O(r'-\frac{5\pi}{6}', -5*P/6), O(r'\frac{11\pi}{6}', 11*P/6)],
  r"$z=-4\left(-\frac{\sqrt3}{2}+\frac12i\right)=2\sqrt3-2i$ (الربع الرابع)" "\n"
  r"زاوية الإسناد: $\tan\theta=\dfrac{2}{2\sqrt3}=\dfrac{1}{\sqrt3} \Rightarrow \theta=\dfrac{\pi}{6}$ ، إذن $\text{Arg}(z)=-\dfrac{\pi}{6}$",
  truth=lambda: arg(expand(-4*(cos(5*pi/6)+I*sin(5*pi/6)))), tag='السعة الرئيسة'),
# [12F] 2026 #20 (z + iw + k): first item of the shared stem, 2iz + w (form 9 of the ten pairs of the second set); options = real part (i^2 = -1 vs +1 in 2iz:
# 1 vs 9) x imaginary part (the product 2i(-1) = -2i kept or taken as +2i: -5 vs -1)
Q('f14q21', U4[2], 'easy',
  r"ناتج $2iz+w$ هو:",
  [O('1-5i', 1-5*I), O('9-5i', 9-5*I), O('1-i', 1-I), O('9-i', 9-I)],
  r"$2iz=2i(-1+2i)=-2i+4i^2=-4-2i$" "\n" r"$2iz+w=-4-2i+5-3i=1-5i$",
  truth=expand(2*I*(-1+2*I)+(5-3*I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=-1+2i$ ، $w=5-3i$", 21, 22)),
# [12F] 2024 #21 (z^2 - w^2: the square of a complex number): second item of the shared stem, z^2 - 2w (form 9); options = real part (i^2 = -1 vs +1 in z^2:
# -13 vs -5) x imaginary part (the minus distributed on the -6i of 2w or not: 2 vs -10), as the models
Q('f14q22', U4[2], 'medium',
  r"ناتج $z^{2}-2w$ هو:",
  [O('-13+2i', -13+2*I), O('-5+2i', -5+2*I), O('-13-10i', -13-10*I), O('-5-10i', -5-10*I)],
  r"$z^2=(-1+2i)^2=1-4i+4i^2=-3-4i$ ، $2w=10-6i$" "\n" r"$z^2-2w=-3-4i-10+6i=-13+2i$",
  truth=expand((-1+2*I)**2-2*(5-3*I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [l2c] E (expected; WB u4-l2 #17: omega = 1/2 + (sqrt3/2) i), template 2026 #19 (trig form, then a power as 2024 #23, which squares a number of modulus r):
# omega = -1 - sqrt3 i -> omega^3 = 8 (published: sqrt3/2 + i/2 -> i with the set 1, -1, i, -i; modulus 2 here, so the set differs and the modulus counts);
# options = modulus cubed or kept (8 vs 2: the power applied to the argument only) x the 3rd quadrant applied or ignored (Arg -2 pi/3 -> 8; the reference angle pi/3 as Arg -> -8)
Q('f14q23', U4[2], 'medium',
  F(r"إذا كان: $\omega=«0»$ ، فإنّ قيمة $\omega^{3}$ هي:", (r'-1-\sqrt{3}i', -1-sqrt(3)*I)),
  [O('8', 8), O('-8', -8), O('2', 2), O('-2', -2)],
  r"$|\omega|=\sqrt{1+3}=2$ ، و $\omega$ في الربع الثالث وزاوية إسناده $\frac{\pi}{3}$ ، فـ $\text{Arg}(\omega)=-\pi+\frac{\pi}{3}=-\frac{2\pi}{3}$" "\n"
  r"$\omega^3=2^3\left(\cos(-2\pi)+i\sin(-2\pi)\right)=8$",
  truth=expand((-1-sqrt(3)*I)**3), tag='قوى العدد المركب'),
# [l2e] E (expected; WB u4-l2 #7-8), template 2025 #24 with the numbers read from a figure as 2024s #19: Arg(wz) for two drawn numbers z = 2 + 2i, w = -3 + 3i
# (the published use asks |w/z|); options = Arg w + Arg z (pi), Arg w - Arg z (pi/2, the division rule), Arg z - Arg w (-pi/2), Arg w taken as -pi/4 from
# tan^-1(-1) without the quadrant (0)
Q('f14q24', U4[2], 'medium',
  r"معتمدًا المستوى المركّب الآتي الذي يُبيّن العددين المركّبين $z$ و $w$ ، فإنّ قيمة $\text{Arg}(wz)$ هي:",
  [O(r'\pi', P), O(r'\frac{\pi}{2}', P/2), O(r'-\frac{\pi}{2}', -P/2), O('0', 0)],
  r"من الشكل: $z=2+2i$ ، $w=-3+3i$ ، و $\text{Arg}(z)=\frac{\pi}{4}$ ، $\text{Arg}(w)=\pi-\frac{\pi}{4}=\frac{3\pi}{4}$" "\n"
  r"$\text{Arg}(wz)=\frac{3\pi}{4}+\frac{\pi}{4}=\pi$ (ضمن الفترة $(-\pi,\,\pi]$)",
  truth=arg(expand((2+2*I)*(-3+3*I))), figure=figure('f14q24', fig_zw14(), 3.2, 3.2), tag='الضرب والقسمة بالصورة المثلثية'),
# [l3c] E (expected; WB u4-l3 #5: |z + 3i|/|z - 6i| = 1), template 2023 #25 (line as a locus): |z + 1|/|z - 5| = 1 is the VERTICAL line x = 2 (published:
# |z + 2i|/|z - 8i| = 1, a horizontal line); options = lines (the points' signs reversed, y instead of x, half the length of the segment)
Q('f14q25', U4[3], 'easy',
  r"المحل الهندسي للنقاط التي تُمثّل العدد المركّب $z$ الذي يُحقّق المعادلة: $\dfrac{|z+1|}{|z-5|}=1$ هو المستقيم:",
  [O('x=2', x-2, 'rel'), O('x=-2', x+2, 'rel'), O('y=2', y-2, 'rel'), O('x=3', x-3, 'rel')],
  r"$|z+1|=|z-5|$: العمود المنصّف للقطعة بين $(-1,0)$ و $(5,0)$" "\n" r"منتصف القطعة $(2,0)$ ، والعمود المنصّف رأسي: $x=2$",
  truth=lambda: x-solve(expand((x+1)**2+Y**2-(x-5)**2-Y**2), x)[0], tag='المعادلة الديكارتية لمحل هندسي'),
]
