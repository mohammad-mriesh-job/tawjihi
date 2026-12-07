"""Full-year mock paper 18, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from sympy import Symbol
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F18Q11 = [(0, 4), (3, 1), (5, 5), (6, 3)]        # f18q11: graph of f; x = 4 lies on the rising piece of slope 2, f(4) = 3
G18Q11 = [(0, 2), (2, 4), (5, 4), (6, 6)]        # f18q11: graph of g; horizontal at y = 4 on [2, 5], so g(4) = 4 and g'(4) = 0
H18_ = Symbol('h', positive=True)                # f18q18: height of the load
C18_25, R18_25 = -8 + 6j, 3                      # f18q25: centre and radius of the circle |z + 8 - 6i| = 3


def fig_tank18():
    """water tank (a cuboid in oblique projection): the length x + 7 along the front, the height x - 1 on the left, the depth x on
    the right (f18q1)."""
    def draw(fig, ax):
        ax.set_aspect('equal'); ax.axis('off')
        L, H, dx, dy = 4.4, 1.5, 1.4, 0.9
        ax.fill([0, L, L, 0], [0, 0, H, H], color='#cfe3f7', lw=0)
        ax.fill([0, dx, L + dx, L], [H, H + dy, H + dy, H], color='#e6f0fb', lw=0)
        ax.fill([L, L + dx, L + dx, L], [0, dy, H + dy, H], color='#b3d0ef', lw=0)
        for xs, ys in [([0, L, L, 0, 0], [0, 0, H, H, 0]), ([0, dx, L + dx, L], [H, H + dy, H + dy, H]),
                       ([L, L + dx, L + dx], [0, dy, H + dy])]:
            ax.plot(xs, ys, color='#333333', lw=1.5)
        for xs, ys in [([0, dx], [0, dy]), ([dx, L + dx], [dy, dy]), ([dx, dx], [dy, H + dy])]:
            ax.plot(xs, ys, color='#888888', lw=1, ls='--')
        ax.text(L/2, -0.3, r'$x+7$', ha='center', va='top', fontsize=12)
        ax.text(-0.15, H/2, r'$x-1$', ha='right', va='center', fontsize=12)
        ax.text(L + dx/2 + 0.2, dy/2 - 0.12, r'$x$', ha='left', va='center', fontsize=12)
        ax.set_xlim(-1.4, L + dx + 0.8); ax.set_ylim(-0.95, H + dy + 0.25)
    return draw


def fig_crane18():
    """a crane lifts a load vertically above B; the observer stands at A on the ground, theta = angle of elevation (f18q18).
    Not to scale."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Rectangle
        ax.set_aspect('equal'); ax.axis('off')
        Bx, ly, top = 3.0, 3.6, 4.9
        ax.plot([-0.4, 4.7], [0, 0], color='#333333', lw=1.4)
        ax.plot([4.0, 4.0], [0, top], color='#c98a12', lw=3.2)
        ax.plot([2.5, 4.55], [top, top], color='#c98a12', lw=3.2)
        ax.plot([4.0, 4.55], [top - 0.55, top], color='#c98a12', lw=1.6)
        ax.plot([Bx, Bx], [top, ly + 0.25], color='#555555', lw=1)
        ax.plot([0, Bx], [0, ly], color='#1f5fbf', lw=1.2, zorder=1)
        ax.add_patch(Rectangle((Bx - 0.32, ly - 0.25), 0.64, 0.5, color='#8d6e63', zorder=3))
        ax.plot([Bx, Bx], [0, ly - 0.25], color='#555555', lw=1, ls='--')
        ax.annotate('', (Bx + 0.55, ly + 0.45), (Bx + 0.55, ly - 0.35), arrowprops=dict(arrowstyle='->', color='#1f5fbf', lw=1.2))
        ax.add_patch(Arc((0, 0), 1.4, 1.4, theta1=0, theta2=math.degrees(math.atan2(ly, Bx)), color='#333333', lw=1))
        ax.text(0.8, 0.28, r'$\theta$', fontsize=12)
        ax.text(0, -0.12, r'$A$', ha='center', va='top', fontsize=12)
        ax.text(Bx, -0.12, r'$B$', ha='center', va='top', fontsize=12)
        ax.text(Bx/2, -0.12, r'$15\ \mathrm{m}$', ha='center', va='top', fontsize=10)
        ax.text(Bx + 0.12, ly/2 - 0.2, r'$h$', fontsize=12, color='#555555')
        ax.set_xlim(-0.6, 4.9); ax.set_ylim(-0.7, 5.2)
    return draw


A18 = [
# ---------------- unit 1
# [e2] E (expected; WB u1-l1 #5), template 2026 #17 (list of small integers): a water tank with edges x, x + 7, x - 1 and volume 60 m^3 -> x
# (published: a gift box x, x + 2, x + 5 with 120 cm^3); here the cubic factors completely, (x - 3)(x + 4)(x + 5) = 0, and two negative roots
# are rejected; options = x, the rejected roots -4 and -5 taken without their signs, the height x - 1 = 2 given instead of x
Q('f18q1', U1[1], 'medium',
  r"يُبيّن الشكل الآتي خزان ماء على شكل متوازي مستطيلات، أبعاده بالأمتار، وحجمه $60\ \text{m}^3$ ، فإنّ قيمة $x$ هي:",
  [O('3', 3, units='m'), O('4', 4, units='m'), O('5', 5, units='m'), O('2', 2, units='m')],
  r"$x(x+7)(x-1)=60 \Rightarrow x^3+6x^2-7x-60=0$" "\n"
  r"$x=3$ صفر: $27+54-21-60=0$ ، والناتج $x^2+9x+20=(x+4)(x+5)$ ، فالجذران $-4$ و $-5$ مرفوضان (الطول لا يكون سالبًا)، إذن $x=3\ \text{m}$",
  truth=lambda: [r_ for r_ in solve(x*(x+7)*(x-1)-60, x) if r_.is_real and r_ > 1][0],
  figure=figure('f18q1', fig_tank18(), 3.4, 2.4), tag='تطبيق حياتي على نظرية العوامل'),
# [n28-3] NEW idea (not in papers 1-10; first form f28q3): partial fractions whose CUBIC denominator must first be factored by the factor
# theorem; source: WB u1-l2 with u1-l1 (a rational zero by trial, one synthetic division), as f28q3; template 2026 #2 «أيُّ الآتية»: here a cubic
# with all four terms, x^3 + x^2 - 10x + 8 = (x - 1)(x - 2)(x + 4) (x = 1 is a zero at the first trial), over a LINEAR numerator 7x - 2
# (f28q3: x^3 - 7x - 6 with the zero -1 and a quadratic numerator); options = the quotient x^2 + 2x - 8 factored right or with its signs
# swapped ((x + 2)(x - 4)) x the sign of the constant over (x - 1) (the cover-up product (1 - 2)(1 + 4) = -5 taken positive)
Q('f18q2', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{7x-2}{x^{3}+x^{2}-10x+8}', (7*x-2)/(x**3+x**2-10*x+8))),
  [O(r'-\frac{1}{x-1}+\frac{2}{x-2}-\frac{1}{x+4}', -1/(x-1)+2/(x-2)-1/(x+4)), O(r'\frac{1}{x-1}+\frac{2}{x-2}-\frac{1}{x+4}', 1/(x-1)+2/(x-2)-1/(x+4)),
   O(r'-\frac{1}{x-1}+\frac{2}{x+2}-\frac{1}{x-4}', -1/(x-1)+2/(x+2)-1/(x-4)), O(r'\frac{1}{x-1}+\frac{2}{x+2}-\frac{1}{x-4}', 1/(x-1)+2/(x+2)-1/(x-4))],
  r"$x=1$ صفر للمقام: $1+1-10+8=0$ ، وبالقسمة التركيبية: $x^3+x^2-10x+8=(x-1)(x^2+2x-8)=(x-1)(x-2)(x+4)$" "\n"
  r"$A=\dfrac{7-2}{(1-2)(1+4)}=-1$ ، $B=\dfrac{14-2}{(2-1)(2+4)}=2$ ، $C=\dfrac{-28-2}{(-4-1)(-4-2)}=-1$",
  truth=(7*x-2)/(x**3+x**2-10*x+8), tag='تجزئة: عوامل خطية مختلفة'),
# [p14] E (expected; WB u1-l2 #16), template 2026 #2: reverse, which rational expression has the decomposition 2/(x - 2) - 1/(x - 2)^2 + 1/(x + 3)
# (published: all plus with (x + 1)^2; a subtracted LAST fraction with x^2); here the MIDDLE fraction is subtracted;
# options = numerators: the minus distributed on (x + 3) or not x (x - 2)^2 expanded correctly or as x^2 - 4
Q('f18q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمكِن كتابته في صورة الكسور الجزئية: $«0»$ ؟", (r'\frac{2}{x-2}-\frac{1}{(x-2)^{2}}+\frac{1}{x+3}', 2/(x-2)-1/(x-2)**2+1/(x+3))),
  [O(r'\frac{3x^{2}-3x-11}{(x-2)^{2}(x+3)}', (3*x**2-3*x-11)/((x-2)**2*(x+3))), O(r'\frac{3x^{2}-3x-5}{(x-2)^{2}(x+3)}', (3*x**2-3*x-5)/((x-2)**2*(x+3))),
   O(r'\frac{3x^{2}+x-19}{(x-2)^{2}(x+3)}', (3*x**2+x-19)/((x-2)**2*(x+3))), O(r'\frac{3x^{2}+x-13}{(x-2)^{2}(x+3)}', (3*x**2+x-13)/((x-2)**2*(x+3)))],
  r"المقام المشترك $(x-2)^2(x+3)$ ، والبسط: $2(x-2)(x+3)-(x+3)+(x-2)^2$" "\n"
  r"$2x^2+2x-12-x-3+x^2-4x+4=3x^2-3x-11$",
  truth=2/(x-2)-1/(x-2)**2+1/(x+3), tag='تجزئة: عامل خطي مكرر'),
# ---------------- unit 2
# [i4] E (expected; WB u2-l1 #1), template 2026 #6: common factor, sec^3 x - sec x tan^2 x = sec x (sec^2 x - tan^2 x) = sec x (published: sin^3 x + sin x cos^2 x;
# the book has cos^3 x + sin^2 x cos x; here the identity 1 + tan^2 x = sec^2 x); options = sign of sec^2 x - tan^2 x (1 or -1) x sec x or its
# reciprocal cos x (the fraction inverted when cancelling cos^2 x / cos^3 x)
Q('f18q4', U2[1], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\sec^{3}x-\sec x\tan^{2}x', sec(x)**3-sec(x)*tan(x)**2)),
  [O(r'\sec x', sec(x)), O(r'-\sec x', -sec(x)), O(r'\cos x', cos(x)), O(r'-\cos x', -cos(x))],
  r"عامل مشترك: $\sec^3x-\sec x\tan^2x=\sec x\left(\sec^2x-\tan^2x\right)$" "\n"
  r"من $1+\tan^2x=\sec^2x$ نجد $\sec^2x-\tan^2x=1$ ، فالمقدار يساوي $\sec x$",
  truth=sec(x)**3-sec(x)*tan(x)**2, tag='المتطابقات الأساسية'),
# [i8] E (expected; WB u2-l1 #13), template 2026 #5: sin(11 pi/12) cos(5 pi/12) + cos(11 pi/12) sin(5 pi/12) compressed into sin(4 pi/3) (the sine SUM
# form, in radians, the compressed angle in the third quadrant; published: the sine difference and the cosine forms, in degrees);
# options = sum vs difference of the angles x sign
Q('f18q5', U2[1], 'easy',
  r"قيمة المقدار: $\sin\frac{11\pi}{12}\cos\frac{5\pi}{12}+\cos\frac{11\pi}{12}\sin\frac{5\pi}{12}$ هي:",
  [O(r'-\frac{\sqrt{3}}{2}', -sqrt(3)/2), O(r'\frac{\sqrt{3}}{2}', sqrt(3)/2), O('1', 1), O('-1', -1)],
  r"$\sin A\cos B+\cos A\sin B=\sin(A+B)$" "\n"
  r"$\sin\left(\frac{11\pi}{12}+\frac{5\pi}{12}\right)=\sin\frac{4\pi}{3}=-\frac{\sqrt3}{2}$ (الزاوية في الربع الثالث)",
  truth=sin(11*pi/12)*cos(5*pi/12)+cos(11*pi/12)*sin(5*pi/12), tag='قيم دقيقة بمتطابقات المجموع والفرق'),
# [d11] E (expected; WB u2-l2 #15), template 2026 #6: cos^4 2x - sin^4 2x written as ONE double angle: difference of squares, sin^2 + cos^2 = 1, then
# cos^2 2x - sin^2 2x = cos 4x (published: cos^4 3x - sin^4 3x = 1 - 2 sin^2 3x, no double angle); options = sign (the order of the difference)
# x the angle doubled (4x) or kept (2x)
Q('f18q6', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\cos^{4}2x-\sin^{4}2x', cos(2*x)**4-sin(2*x)**4)),
  [O(r'\cos 4x', cos(4*x)), O(r'-\cos 4x', -cos(4*x)), O(r'\cos 2x', cos(2*x)), O(r'-\cos 2x', -cos(2*x))],
  r"$\cos^4 2x-\sin^4 2x=(\cos^2 2x-\sin^2 2x)(\cos^2 2x+\sin^2 2x)=\cos^2 2x-\sin^2 2x$" "\n"
  r"وبمتطابقة ضعف الزاوية $\cos^2\theta-\sin^2\theta=\cos 2\theta$ مع $\theta=2x$ يكون الناتج $\cos 4x$",
  truth=cos(2*x)**4-sin(2*x)**4, tag='التبسيط بمتطابقات ضعف الزاوية'),
# [e11] E (expected; WB u2-l3 #11), template 2026 #8: grouping, 2 sin x cos x + 2 sin x - sqrt3 cos x - sqrt3 = 0 -> (cos x + 1)(2 sin x - sqrt3) = 0
# (published: 4 sin x cos x + 2 sqrt3 sin x - 2 cos x - sqrt3; the book has - 2 sqrt3 sin x and + sqrt3); here one factor gives the quadrantal angle pi;
# options = solution sets: sign of the root of cos x + 1 (pi or 0) x sign of the root of 2 sin x - sqrt3 (quadrants 1, 2 or 3, 4)
Q('f18q7', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هي:", (r'2\sin x\cos x+2\sin x-\sqrt{3}\cos x-\sqrt{3}', 2*sin(x)*cos(x)+2*sin(x)-sqrt(3)*cos(x)-sqrt(3))),
  [O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}', r'\pi'), S_(P/3, 2*P/3, P), 'set'), O(st(r'\pi', r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(P, 4*P/3, 5*P/3), 'set'),
   O(st('0', r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(0, P/3, 2*P/3), 'set'), O(st('0', r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(0, 4*P/3, 5*P/3), 'set')],
  r"بالتجميع: $2\sin x(\cos x+1)-\sqrt3(\cos x+1)=0$ ، أي $(\cos x+1)(2\sin x-\sqrt3)=0$" "\n"
  r"$\cos x=-1$ تعطي $x=\pi$ ، و $\sin x=\frac{\sqrt3}{2}$ تعطي $x=\frac{\pi}{3},\ \frac{2\pi}{3}$",
  truth=lambda: sols(2*sin(x)*cos(x)+2*sin(x)-sqrt(3)*cos(x)-sqrt(3), 0, 2*pi), tag='معادلة مثلثية بالتجميع'),
# [n26-7] NEW idea (not in papers 1-10; first form f26q7): a trig equation solved by sum-to-product; source: 2008 book u2-l3 (equations solved
# with the identities of u2-l2), as f26q7; template 2026 #8 (an identity first, solutions in an interval, the plural stem): here a DIFFERENCE of
# SINES written as an equation not set to zero, sin 5x = sin 3x on [0, pi/2] -> 2 cos 4x sin x = 0 (f26q7: the sum of cosines cos 3x + cos x = 0
# on [0, pi]); cos 4x = 0 with 4x in [0, 2 pi] gives pi/8, 3pi/8, sin x = 0 gives 0; options = the sine-difference formula (2 cos 4x sin x) or the
# sine-sum one (2 sin 4x cos x: 0, pi/4, pi/2) x the solution x = 0 of the factor sin x kept or lost
Q('f18q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $\left[0,\,\frac{\pi}{2}\right]$ هي:", (r'\sin 5x', sin(5*x)), (r'\sin 3x', sin(3*x))),
  [O(st('0', r'\frac{\pi}{8}', r'\frac{3\pi}{8}'), S_(0, P/8, 3*P/8), 'set'), O(st(r'\frac{\pi}{8}', r'\frac{3\pi}{8}'), S_(P/8, 3*P/8), 'set'),
   O(st('0', r'\frac{\pi}{4}', r'\frac{\pi}{2}'), S_(0, P/4, P/2), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{\pi}{2}'), S_(P/4, P/2), 'set')],
  r"$\sin5x-\sin3x=2\cos\dfrac{5x+3x}{2}\sin\dfrac{5x-3x}{2}=2\cos4x\sin x=0$" "\n"
  r"$\cos4x=0$ و $4x\in[0,\,2\pi]$: $4x=\frac{\pi}{2},\ \frac{3\pi}{2} \Rightarrow x=\frac{\pi}{8},\ \frac{3\pi}{8}$ ، أو $\sin x=0 \Rightarrow x=0$",
  truth=lambda: sols(sin(5*x)-sin(3*x), 0, pi/2, closed_hi=True), tag='معادلة باستعمال تحويل المجموع إلى ضرب'),
# ---------------- unit 3
# [6a6] 2023 #4 (k/sin x at pi/4: the derivative of a reciprocal function at a special angle): the twin with cosine, y = 3/cos x at x = pi/6
# (published: 3 sqrt2/sin x at pi/4); options = sign (the derivative of 1/cos x taken as -sin x/cos^2 x) x cos^2 x in the denominator or cos x
Q('f18q9', U3[1], 'easy',
  F(r"إذا كان: $y=«0»$ ، فإنّ $\left.\dfrac{dy}{dx}\right|_{x=\frac{\pi}{6}}$ هي:", (r'\frac{3}{\cos x}', 3/cos(x))),
  [O('2', 2), O('-2', -2), O(r'\sqrt{3}', sqrt(3)), O(r'-\sqrt{3}', -sqrt(3))],
  r"$y=3\sec x$ ، إذن $\dfrac{dy}{dx}=3\sec x\tan x=\dfrac{3\sin x}{\cos^2x}$" "\n"
  r"عند $x=\frac{\pi}{6}$: $\dfrac{3\left(\frac12\right)}{\frac34}=2$",
  truth=Dx(3/cos(x)).subs(x, pi/6), tag='مشتقات الاقترانات المثلثية'),
# [aE2] E (expected; WB u3-l1 #4, #8), template 2026 #17 (tangent line at a point): equation of the tangent to e^x - 3 ln x at x = 1 (the book has 2e^x + x
# and ln x^2; published: ln x^2 at e^3); options = slope sign slip ((-3 ln x)' taken as +3/x) x the value f(1) = e taken as the y-intercept
Q('f18q10', U3[1], 'medium',
  F(r"معادلة المماس لمنحنى الاقتران: $f(x)=«0»$ ، $x>0$ عندما $x=1$ هي:", (r'e^{x}-3\ln x', exp(x)-3*log(x))),
  [O(r'y=(e-3)x+3', (E-3)*x+3, 'eq'), O(r'y=(e+3)x-3', (E+3)*x-3, 'eq'), O(r'y=(e-3)x+e', (E-3)*x+E, 'eq'), O(r'y=(e+3)x+e', (E+3)*x+E, 'eq')],
  r"$f'(x)=e^x-\dfrac3x$ ، فالميل $f'(1)=e-3$ ، و $f(1)=e-3\ln1=e$" "\n"
  r"$y-e=(e-3)(x-1)$ ، إذن $y=(e-3)x-(e-3)+e=(e-3)x+3$",
  truth=lambda: Dx(exp(x)-3*log(x)).subs(x, 1)*(x-1)+(exp(x)-3*log(x)).subs(x, 1), tag='معادلة المماس ومقاطعه'),
# [7c5] 2026r #3: h = f/(g - 1) from two piecewise-linear graphs, g horizontal at x = 4 (published: f/(g + 3) at 3, f/(g + 2) at 2; here the constant
# is SUBTRACTED); options = sign (numerator order) x magnitude (the 1 forgotten in the denominator: f'(4)/g(4) = 2/4 = 1/2)
Q('f18q11', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=\dfrac{f(x)}{g(x)-1}$ ، فإنّ $h'(4)$ هي:",
  [O(r'\frac{2}{3}', R(2, 3)), O(r'-\frac{2}{3}', -R(2, 3)), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{2}', -R(1, 2))],
  r"من الشكل: $f(4)=3$ ، $f'(4)=2$ ، $g(4)=4$ ، $g'(4)=0$" "\n"
  r"$h'(4)=\dfrac{f'(4)\big(g(4)-1\big)-f(4)g'(4)}{\big(g(4)-1\big)^2}=\dfrac{2(3)-3(0)}{9}=\dfrac23$",
  truth=lambda: (lambda fv, fs, gv, gs: (fs(4)*(gv(4)-1)-fv(4)*gs(4))/(gv(4)-1)**2)(*pw(F18Q11), *pw(G18Q11)),
  figure=figure('f18q11', draw_two(F18Q11, G18Q11, 6, 6, (0.05, 4.4), (0.5, 1.45)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [7d] 2025 #6: dy/dx of (1 - sin 2x)/(4 - cos 2x) (published: (1 + sin 2x)/(2 - cos 2x), (2 + sin 2x)/(4 + cos 2x), (3 + sin 2x)/(2 + cos 2x); here a MINUS
# in the numerator, so the constant of the simplified numerator is +2), the numerator simplified by sin^2 + cos^2 = 1, the denominator rewritten with
# cos 2x = 1 - 2 sin^2 x as (3 + 2 sin^2 x)^2; options = numerator order (u'v - uv' or reversed) x denominator identity (right, or cos 2x = 2 sin^2 x - 1);
# four different functions (the published grid had two equal ones)
Q('f18q12', U3[2], 'hard',
  F(r"إذا كان: $y=«0»$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'\frac{1-\sin 2x}{4-\cos 2x}', (1-sin(2*x))/(4-cos(2*x)))),
  [O(r'\frac{2-2\sin 2x-8\cos 2x}{(3+2\sin^{2}x)^{2}}', (2-2*sin(2*x)-8*cos(2*x))/(3+2*sin(x)**2)**2),
   O(r'\frac{2-2\sin 2x-8\cos 2x}{(5-2\sin^{2}x)^{2}}', (2-2*sin(2*x)-8*cos(2*x))/(5-2*sin(x)**2)**2),
   O(r'\frac{2\sin 2x+8\cos 2x-2}{(3+2\sin^{2}x)^{2}}', (2*sin(2*x)+8*cos(2*x)-2)/(3+2*sin(x)**2)**2),
   O(r'\frac{2\sin 2x+8\cos 2x-2}{(5-2\sin^{2}x)^{2}}', (2*sin(2*x)+8*cos(2*x)-2)/(5-2*sin(x)**2)**2)],
  r"$u=1-\sin2x$ ، $u'=-2\cos2x$ ، $v=4-\cos2x$ ، $v'=2\sin2x$" "\n"
  r"البسط: $-2\cos2x(4-\cos2x)-(1-\sin2x)(2\sin2x)=-8\cos2x+2\cos^22x-2\sin2x+2\sin^22x=2-2\sin2x-8\cos2x$" "\n"
  r"المقام: $4-\cos2x=4-(1-2\sin^2x)=3+2\sin^2x$",
  truth=Dx((1-sin(2*x))/(4-cos(2*x))), tag='مشتقة القسمة'),
# [8f3] 2025 #11: f'(x) of log10 of a product, here (2x - 5)(2x + 5) with x > 5/2 (published: (a - bx)(a + bx) inside |x| < a/b, the denominator printed
# b^2 x^2 - a^2); the mirror case: the product is 4x^2 - 25 and the denominator is printed 25 - 4x^2; options = ln 10 position x sign
Q('f18q13', U3[3], 'medium',
  r"إذا كان: $f(x)=\log\big((2x-5)(2x+5)\big)$ ، $x>\frac{5}{2}$ ، فإنّ $f'(x)$ هي:",
  [O(r'\frac{-8x}{(25-4x^{2})\ln 10}', -8*x/((25-4*x**2)*log(10))), O(r'\frac{8x}{(25-4x^{2})\ln 10}', 8*x/((25-4*x**2)*log(10))),
   O(r'\frac{-8x\cdot\ln 10}{25-4x^{2}}', -8*x*log(10)/(25-4*x**2)), O(r'\frac{8x\cdot\ln 10}{25-4x^{2}}', 8*x*log(10)/(25-4*x**2))],
  r"$f(x)=\log(4x^2-25)$ ، $f'(x)=\dfrac{8x}{(4x^2-25)\ln10}$" "\n"
  r"نضرب البسط والمقام في $-1$: $f'(x)=\dfrac{-8x}{(25-4x^2)\ln10}$",
  truth=diff(log((2*x-5)*(2*x+5))/log(10), x), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8l] 2026r #7: f'(x) of 5x - 6 cos((x/2)^2) (published: 4x + 2 cos((3x)^2), 2x - 3 cos((2x)^2), 3x + sin(pi x^2); here a FRACTION inside the square,
# so the inner chain factor is 1/2); options = sign of (cos)' x inner derivative x/2 (right) or x (the factor 1/2 of x/2 lost)
Q('f18q14', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'5x-6\cos\left(\left(\frac{x}{2}\right)^{2}\right)', 5*x-6*cos((x/2)**2))),
  [O(r'5+3x\sin\left(\left(\frac{x}{2}\right)^{2}\right)', 5+3*x*sin((x/2)**2)), O(r'5-3x\sin\left(\left(\frac{x}{2}\right)^{2}\right)', 5-3*x*sin((x/2)**2)),
   O(r'5+6x\sin\left(\left(\frac{x}{2}\right)^{2}\right)', 5+6*x*sin((x/2)**2)), O(r'5-6x\sin\left(\left(\frac{x}{2}\right)^{2}\right)', 5-6*x*sin((x/2)**2))],
  r"مشتقة الزاوية: $2\left(\dfrac{x}{2}\right)\cdot\dfrac12=\dfrac{x}{2}$" "\n"
  r"$f'(x)=5-6\cdot\left(-\sin\left(\left(\frac{x}{2}\right)^2\right)\right)\cdot\dfrac{x}{2}=5+3x\sin\left(\left(\frac{x}{2}\right)^2\right)$",
  truth=Dx(5*x-6*cos((x/2)**2)), tag='قاعدة السلسلة مع الاقترانات المثلثية'),
# [n23-14] NEW idea (not in papers 1-10; first form f23q14): the derivative of a logarithm with a VARIABLE base (change of base first, then the
# chain rule on (ln u)^-1); source: 2008 book u3-l3 (the chain rule) with the change of base of logarithms, as f23q14; template 2026 #13 (f'(e),
# one logarithm, ln in the options): here the base is 2x, not x itself: log_2x 3 = ln 3 (ln 2x)^-1 at x = e/2, where ln 2x = 1 and the inner
# derivative (ln 2x)' = 2/(2x) = 1/x = 2/e -> -2 ln 3/e (f23q14: log_x 8 at x = 2); options = sign of the derivative of 1/u x the inner
# derivative 1/x (right) or 1/(2x) (the factor 2 of 2x lost: -ln 3/e)
Q('f18q15', U3[3], 'medium',
  r"إذا كان: $f(x)=\log_{2x}3\ ,\ x>\frac{1}{2}$ ، فإنّ $f'\left(\frac{e}{2}\right)$ هي:",
  [O(r'-\frac{2\ln 3}{e}', -2*log(3)/E), O(r'\frac{2\ln 3}{e}', 2*log(3)/E), O(r'-\frac{\ln 3}{e}', -log(3)/E), O(r'\frac{\ln 3}{e}', log(3)/E)],
  r"بتغيير الأساس: $f(x)=\dfrac{\ln3}{\ln2x}=\ln3\,(\ln2x)^{-1}$" "\n"
  r"$f'(x)=-\ln3\,(\ln2x)^{-2}\cdot\dfrac{2}{2x}=-\dfrac{\ln3}{x(\ln2x)^2}$ ، و $\ln\left(2\cdot\frac e2\right)=\ln e=1$ ، إذن $f'\left(\frac e2\right)=-\dfrac{\ln3}{\frac e2}=-\dfrac{2\ln3}{e}$",
  truth=diff(log(3)/log(2*x), x).subs(x, E/2), tag='مشتقة اللوغاريتم لأساس غير e'),
# [n21-17] NEW idea (not in papers 1-10; first form f21q17): x given explicitly as a function of y, dy/dx at a point by differentiating both sides
# with respect to x, i.e. the reciprocal of dx/dy; source: the implicit-differentiation lesson of the 2008 book (a relation solved for x), as f21q17;
# template 2026 #16 (implicit slope at a point, unit-fraction options): here a LOGARITHMIC relation x = 3y + ln y at (3, 1): 1 = (3 + 1/y) dy/dx
# -> 1/4 (f21q17: the cubic x = y^3 + 2y - 1 at (2, 1)); options = dy/dx vs its reciprocal dx/dy x y = 1 (right) or the x-coordinate 3 put
# for y (3 + 1/3 = 10/3)
Q('f18q16', U3[4], 'medium',
  F(r"إذا كانت: $x=«0»\ ,\ y>0$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(3,\,1)$ هي:", (r'3y+\ln y', 3*y+log(y))),
  [O(r'\frac{1}{4}', R(1, 4)), O('4', 4), O(r'\frac{3}{10}', R(3, 10)), O(r'\frac{10}{3}', R(10, 3))],
  r"باشتقاق الطرفين بالنسبة إلى $x$: $1=3\dfrac{dy}{dx}+\dfrac1y\dfrac{dy}{dx}=\left(3+\dfrac1y\right)\dfrac{dy}{dx}$" "\n"
  r"عند $(3,\,1)$ (أي $y=1$): $1=4\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=\dfrac14$",
  truth=imp(x-(3*y+log(y)), (3, 1)), tag='مشتقة علاقة x فيها بدلالة y'),
# [l4i] E (expected; WB u3-l4 #12), template 2026 #16: d2y/dx2 of the hyperbola x^2 - y^2 = 3 at (2, 1) (published: the circles x^2 + y^2 = 5, 10; here a
# MINUS, so y' = x/y and (y')^2 enters with a minus); options = list (the term (y')^2 dropped, its sign, the overall sign)
Q('f18q17', U3[4], 'hard',
  F(r"إذا كان: $«0»=3$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عند النقطة $(2,\,1)$ تساوي:", (r'x^{2}-y^{2}', x**2-y**2)),
  [O('-3', -3), O('3', 3), O('1', 1), O('5', 5)],
  r"$2x-2y\,y'=0$ ، أي $y'=\dfrac{x}{y}$ ، وعند $(2,\,1)$: $y'=2$" "\n"
  r"باشتقاق $x-y\,y'=0$ مرة أخرى: $1-(y')^2-y\,y''=0$ ، أي $1-4-y''=0$ ، إذن $y''=-3$",
  truth=imp(x**2-y**2-3, (2, 1), order=2), tag='المشتقة الثانية بالاشتقاق الضمني'),
# [10f] 2024 #11: a crane lifting a load vertically at a constant speed, watched from a fixed point (figure); dtheta/dt at a given height, decimals in
# rad/min; new context (published: flag, outside lift, hot-air balloon, rocket, drone); options = list (sec^2 theta forgotten, cos theta instead of
# cos^2 theta, cos^2 of the other acute angle: the two legs swapped)
Q('f18q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي رافعة ترفع حمولة رأسيًّا من النقطة $B$ بسرعة ثابتة مقدارها $12\ \text{m/min}$ ، ويرصدها شخص عند النقطة $A$ التي تبعد $15\ \text{m}$ عن $B$ ، فإنّ معدّل تغيّر زاوية الارتفاع $\theta$ عندما تكون الحمولة على ارتفاع $20\ \text{m}$ هو:",
  [D('0.288', units='rad/min'), D('0.8', units='rad/min'), D('0.48', units='rad/min'), D('0.512', units='rad/min')],
  r"$\tan\theta=\dfrac{h}{15}$ ، إذن $\sec^2\theta\,\dfrac{d\theta}{dt}=\dfrac{1}{15}\cdot\dfrac{dh}{dt}$" "\n"
  r"عند $h=20$: الوتر $25$ ، $\cos\theta=\dfrac{15}{25}=0.6$" "\n" r"$\dfrac{d\theta}{dt}=\dfrac{12}{15}(0.6)^2=0.288\ \text{rad/min}$",
  truth=diff(atan(H18_/15), H18_).subs(H18_, 20)*12,
  figure=figure('f18q18', fig_crane18(), 3.2, 3.0), tag='معدلات مرتبطة: معدل تغير زاوية'),
# ---------------- unit 4
# [n23-19] NEW idea (not in papers 1-10; first form f23q19): the solutions of a real quadratic with a negative discriminant; source: book u4-l1
# (solving quadratics in the complex numbers), as f23q19; template 2026 #23 (the reverse: the equation from a complex root): here a leading
# coefficient 4 and the equation set to zero, 4x^2 - 4x + 5 = 0 -> (4 +- 8i)/8 = 1/2 +- i, a fractional real part (f23q19: x^2 + 34 = 6x ->
# 3 +- 5i with a = 1); options = sign of the real part (b used for -b) x the denominator 2a = 8 (right) or 2 (a forgotten: 2 +- 4i)
Q('f18q19', U4[1], 'easy',
  F(r"حلول المعادلة: $«0»=0$ هي:", (r'4x^{2}-4x+5', 4*x**2-4*x+5)),
  [O(st(r'\frac{1}{2}+i', r'\frac{1}{2}-i'), S_(R(1, 2)+I, R(1, 2)-I), 'set'), O(st(r'-\frac{1}{2}+i', r'-\frac{1}{2}-i'), S_(-R(1, 2)+I, -R(1, 2)-I), 'set'),
   O(st('2+4i', '2-4i'), S_(2+4*I, 2-4*I), 'set'), O(st('-2+4i', '-2-4i'), S_(-2+4*I, -2-4*I), 'set')],
  r"المميّز: $(-4)^2-4(4)(5)=16-80=-64$ ، و $\sqrt{-64}=8i$" "\n"
  r"$x=\dfrac{4\pm8i}{2(4)}=\dfrac{4\pm8i}{8}=\dfrac12\pm i$",
  truth=lambda: FiniteSet(*solve(4*x**2-4*x+5, x)), tag='حل معادلة تربيعية في الأعداد المركبة', lead=NOTE_I(19, 25)),
# [11f] 2024s #22: r(cos t + i sin t) with a quadrantal t -> standard form, here the negative angle -3 pi/2 (sin(-3 pi/2) = +1; published: pi, 3 pi/2,
# -pi/2); options = imaginary vs real axis (cos and sin values swapped) x sign (sin(-3 pi/2) taken as -1, as sin(3 pi/2))
Q('f18q20', U4[1], 'easy',
  r"الصورة القياسية للعدد المركّب: $z=11\left(\cos\left(-\frac{3\pi}{2}\right)+i\sin\left(-\frac{3\pi}{2}\right)\right)$ هي:",
  [O('11i', 11*I), O('-11i', -11*I), O('11', 11), O('-11', -11)],
  r"$\cos\left(-\frac{3\pi}{2}\right)=\cos\frac{3\pi}{2}=0$ ، $\sin\left(-\frac{3\pi}{2}\right)=-\sin\frac{3\pi}{2}=-(-1)=1$" "\n" r"$z=11(0+i\cdot1)=11i$",
  truth=11*(cos(-3*pi/2)+I*sin(-3*pi/2)), tag='من الصورة المثلثية إلى الصورة القياسية'),
# [12F] 2026 #21 (a product with i after a sum): first item of the shared stem, (z + w) i (form 5 of the ten pairs of the second set); options =
# real part (i^2 = -1 vs +1) x imaginary part (the minus of Re w dropped in z + w: 5 + 3i instead of 1 + 3i)
Q('f18q21', U4[2], 'easy',
  r"ناتج $(z+w)\,i$ هو:",
  [O('-3+i', -3+I), O('3+i', 3+I), O('-3+5i', -3+5*I), O('3+5i', 3+5*I)],
  r"$z+w=(3-2)+(-1+4)i=1+3i$" "\n" r"$(1+3i)\,i=i+3i^2=-3+i$",
  truth=expand((3-I+(-2+4*I))*I), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=3-i$ ، $w=-2+4i$", 21, 22)),
# [12F] 2024 #21 (the square of a complex number) / 2026 #20 (a sum with a second operation): second item of the shared stem, z^2 + conj(w) (form 5);
# options = real part (i^2 = -1 vs +1 in z^2: 6 vs 8) x imaginary part (conj(w) used or w kept: -10 vs -2)
Q('f18q22', U4[2], 'medium',
  r"ناتج $z^{2}+\overline{w}$ هو:",
  [O('6-10i', 6-10*I), O('8-10i', 8-10*I), O('6-2i', 6-2*I), O('8-2i', 8-2*I)],
  r"$z^2=(3-i)^2=9-6i+i^2=8-6i$ ، $\overline{w}=-2-4i$" "\n" r"$z^2+\overline{w}=8-6i-2-4i=6-10i$",
  truth=expand((3-I)**2+conjugate(-2+4*I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12k] 2026 #22: use 2 of 2, a product made PURELY IMAGINARY: (-25 + bi)(1 - bi) = (b^2 - 25) + 26bi -> b = +-5 (the imaginary part 26b is not zero;
# published: (b + 18i)(2 - bi) real, (-9 + bi)/(1 + bi) purely imaginary, (64 + bi)/(b + i) real); options = +- list (root forgotten, b^2 = 25 read
# as 2b = 25, the root taken twice)
Q('f18q23', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ القيمتين المُمكنتين للثابت $b$ اللتين تجعلان $z$ عددًا تخيليًّا بحتًا هما:", (r'(-25+bi)(1-bi)', (-25+b*I)*(1-b*I))),
  [O(r'\pm 5', S_(5, -5), 'set'), O(r'\pm 25', S_(25, -25), 'set'), O(r'\pm\frac{25}{2}', S_(R(25, 2), -R(25, 2)), 'set'), O(r'\pm\sqrt{5}', S_(sqrt(5), -sqrt(5)), 'set')],
  r"$z=-25+25bi+bi-b^2i^2=(b^2-25)+26bi$" "\n" r"تخيلي بحت: $b^2-25=0$ ، إذن $b=\pm5$ (والجزء التخيلي $26b\ne0$)",
  truth=lambda: FiniteSet(*[r_ for r_ in solve(re(expand((-25+X*I)*(1-X*I))), X) if im(expand((-25+X*I)*(1-X*I))).subs(X, r_) != 0]),
  tag='قيمة ثابت تجعل العدد حقيقيًا أو تخيليًا'),
# [n23-24] NEW idea (not in papers 1-10; first form f23q24): the multiplicative inverse 1/z of a number in trig form (1 = cos 0 + i sin 0: divide
# the moduli, subtract the arguments); source: book u4-l2 (division in trig form), as f23q24; template 2023 #22 (a quotient in trig form) with the
# "minus" form of 2024 #23: here z = 3(cos 3pi/10 - i sin 3pi/10) = 3(cos(-3pi/10) + i sin(-3pi/10)), so 1/z = (1/3)(cos 3pi/10 + i sin 3pi/10) has
# a POSITIVE angle (f23q24: 4(cos 2pi/7 + i sin 2pi/7) -> the angle -2pi/7); options = modulus 1/3 or 3 (1/z confused with conj z) x the angle
# 3pi/10 (right) or -3pi/10 (the printed angle negated, the minus of the form ignored)
Q('f18q24', U4[2], 'medium',
  r"إذا كان: $z=3\left(\cos\frac{3\pi}{10}-i\sin\frac{3\pi}{10}\right)$ ، فإنّ الصورة المثلثية للعدد $\dfrac{1}{z}$ هي:",
  [O(trig(r'\frac{1}{3}', r'\frac{3\pi}{10}'), R(1, 3)*(cos(3*P/10)+I*sin(3*P/10))), O(trig(r'\frac{1}{3}', r'-\frac{3\pi}{10}'), R(1, 3)*(cos(-3*P/10)+I*sin(-3*P/10))),
   O(trig('3', r'\frac{3\pi}{10}'), 3*(cos(3*P/10)+I*sin(3*P/10))), O(trig('3', r'-\frac{3\pi}{10}'), 3*(cos(-3*P/10)+I*sin(-3*P/10)))],
  r"$\cos\theta-i\sin\theta=\cos(-\theta)+i\sin(-\theta)$ ، إذن $z=3\left(\cos\left(-\frac{3\pi}{10}\right)+i\sin\left(-\frac{3\pi}{10}\right)\right)$" "\n"
  r"$\dfrac1z=\dfrac{\cos0+i\sin0}{z}=\dfrac13\left(\cos\left(0+\frac{3\pi}{10}\right)+i\sin\left(0+\frac{3\pi}{10}\right)\right)=\dfrac13\left(\cos\frac{3\pi}{10}+i\sin\frac{3\pi}{10}\right)$",
  truth=1/(3*(cos(3*P/10)-I*sin(3*P/10))), tag='الضرب والقسمة بالصورة المثلثية'),
# [l3i] E (expected), template 2023 #24 (an extreme on a circle): the GREATEST |z| on |z + 8 - 6i| = 3 (published: the least |z| on |z - 5 + 12i| = 4);
# options = |c| - r (the least), |c| alone (the distance to the centre), |c| + 2r (the diameter added instead of the radius)
IndexQ('f18q25', U4[3], 'medium',
  r"ما القيمة العظمى لمقياس الأعداد المركّبة $z$ التي تحقّق المعادلة: $|z+8-6i|=3$ ؟",
  [O('13', 13), O('7', 7), O('10', 10), O('16', 16)],
  r"دائرة مركزها $(-8,\,6)$ ونصف قطرها $3$ ، وبُعد مركزها عن الأصل $\sqrt{64+36}=10$" "\n" r"أبعد نقطة فيها عن الأصل على بُعد $10+3=13$",
  truth=lambda vals: only(vals, lambda v_: abs(float(v_)-max(abs(C18_25+R18_25*cmath.exp(2j*math.pi*k_/7200)) for k_ in range(7200))) < 1e-3),
  tag='القيمة العظمى والصغرى للمقياس على محل هندسي'),
]
