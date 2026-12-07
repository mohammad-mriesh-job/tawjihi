"""Full-year mock paper 13, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
S13_10 = [(0, 3), (4, -3), (8, 3), (10, 1)]      # f13q10: knots of s(t); the curve is flat at each knot (turning points), zeros at t = 2, 6
Z13_23 = {2: 6 + 3*I, 3: 2 + 2*I}                # f13q23: the two given adjacent vertices of the square (labelled clockwise)
LNA13 = Symbol('lna13')                          # f13q15: ln a
C13_25 = -1 + 0j                                 # f13q25: centre of the disc (the wedge starts at O)
R13_25 = both(disk(C13_25, 3), sector(0j, -3*math.pi/4, -math.pi/4, hi_open=True))
PR13_25 = [('arc', C13_25, 3, False, (0.0, 2*math.pi)), ('seg', 0j, 7*cmath.exp(-3j*math.pi/4), False),
           ('seg', 0j, 7*cmath.exp(-1j*math.pi/4), True), ('open', 0j)]


class OptC13(O):
    """option with the product c(x - c) (f13q3): c( is read as c times (, not as a function named c."""
    def parsed(self):
        return parse_tex(self.tex.replace('c(', r'c\cdot('))


def s13(ts):
    """s(t) of f13q10: smooth steps s0 + (s1 - s0)(3u^2 - 2u^3) between the knots of S13_10."""
    ts = np.asarray(ts, dtype=float)
    out = np.zeros_like(ts)
    for (t0, v0), (t1, v1) in zip(S13_10, S13_10[1:]):
        m_ = (ts >= t0) & (ts <= t1)
        u_ = (ts[m_] - t0)/(t1 - t0)
        out[m_] = v0 + (v1 - v0)*(3*u_**2 - 2*u_**3)
    return out


def falling13():
    """the intervals of [0, 10] where the plotted curve falls (motion in the negative direction), read numerically from the curve (f13q10)."""
    ts = np.linspace(0, 10, 2001)
    down = np.diff(s13(ts)) < 0
    edges = [0] + [i + 1 for i in range(len(down) - 1) if down[i] != down[i + 1]] + [len(down)]
    return FiniteSet(*[Tuple(int(round(ts[p_])), int(round(ts[q_]))) for p_, q_ in zip(edges, edges[1:]) if down[p_]])


def fig_st13():
    """graph of s(t) on a grid (2024s #16 style): falls, rises, falls, below the t-axis between t = 2 and t = 6 (f13q10)."""
    def draw(fig, ax):
        axes_style(ax, (-0.5, 10.7), (-3.7, 3.9), xlabel='t', ylabel='s(t)', grid=True)
        # no 0 ticks (the axes cross there: one 0 at the corner), and the t labels lower, clear of the steep crossings at 2 and 6
        ax.set_xticks(range(1, 11)); ax.set_yticks([-3, -2, -1, 1, 2, 3]); ax.tick_params(labelsize=8)
        ax.tick_params(axis='x', pad=9)
        ax.text(-0.12, -0.12, '0', fontsize=8, ha='right', va='top')
        ts = np.linspace(0, 10, 500)
        ax.plot(ts, s13(ts), color='#1f5fbf', lw=2)
    return draw


def square13():
    """the vertices of f13q23's square, labelled clockwise: the side z3 -> z4 is the side z2 -> z3 turned through -pi/2, z1 = z2 + (z4 - z3)."""
    s_ = expand(-I*(Z13_23[3] - Z13_23[2]))
    return {1: expand(Z13_23[2] + s_), 2: Z13_23[2], 3: Z13_23[3], 4: expand(Z13_23[3] + s_)}


def fig_square13():
    """the square z1 z2 z3 z4 in the complex plane, labelled clockwise (f13q23); no ticks, so the vertices are not read off."""
    def draw(fig, ax):
        zs = {k_: complex(v_) for k_, v_ in square13().items()}
        axes_style(ax, (-0.9, 7.6), (-0.9, 8.3), xlabel=r'\mathrm{Re}', ylabel=r'\mathrm{Im}', grid=False)
        ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect('equal')
        pts = [zs[k_] for k_ in (1, 2, 3, 4, 1)]
        ax.plot([p_.real for p_ in pts], [p_.imag for p_ in pts], color=LINE, lw=1.8)
        for k_, off in ((1, (0.1, 0.25)), (2, (0.22, -0.2)), (3, (-0.15, -0.62)), (4, (-0.78, 0.05))):
            ax.plot(zs[k_].real, zs[k_].imag, 'o', color=LINE, ms=4)
            ax.text(zs[k_].real + off[0], zs[k_].imag + off[1], rf'$z_{k_}$', fontsize=11)
        ax.text(-0.5, -0.5, r'$O$', fontsize=10)
    return draw


A13 = [
# ---------------- unit 1
# [c10] E (expected: the remainder theorem in a context), template 2026 #12 (context, units in the stem and the options; JD as in 2024 #17): a bakery's
# daily profit P(x) = -x^3 + 8x^2 + 10x - 25 and «باستعمال نظرية الباقي» its value at x = 5 (published: a cost polynomial at 5, u1e5q7);
# options = constant term kept/forgotten x sign of the leading coefficient kept/lost (synthetic division started with 1 instead of -1)
Q('f13q1', U1[1], 'easy',
  F(r"يُمثِّل الاقتران: $P(x)=«0»$ الربح اليومي لمخبز بالدينار الأردني $(\text{JD})$ ، حيث $x$ عدد صناديق الكعك المَبيعة في اليوم. باستعمال نظرية الباقي، فإنّ ربح المخبز في يوم يبيع فيه $5$ صناديق هو:",
    (r'-x^{3}+8x^{2}+10x-25', -x**3+8*x**2+10*x-25)),
  [O('100', 100, units='JD'), O('125', 125, units='JD'), O('350', 350, units='JD'), O('375', 375, units='JD')],
  r"الربح عند بيع $5$ صناديق هو $P(5)$ ، وهو باقي قسمة $P(x)$ على $(x-5)$" "\n"
  r"بالقسمة التركيبية على $5$: $-1,\ 3,\ 25$ والباقي $-25+125=100$ ، إذن $P(5)=100\ \text{JD}$",
  truth=lambda: rem(-x**3+8*x**2+10*x-25, 5), tag='تطبيق حياتي على نظرية الباقي'),
# [p13] E (expected; WB u1-l2 #15), template 2026 #2: improper cubic over a factorable quadratic (x - 3)(x + 2), one division step with the quotient 3x
# (published: 2x over x^2 - 4, x over x^2 - 4x + 3); options = quotient kept/dropped x sign of both fractions (remainder -x - 7 instead of x + 7)
Q('f13q2', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{3x^{3}-3x^{2}-17x+7}{x^{2}-x-6}', (3*x**3-3*x**2-17*x+7)/(x**2-x-6))),
  [O(r'3x+\frac{2}{x-3}-\frac{1}{x+2}', 3*x+2/(x-3)-1/(x+2)), O(r'\frac{2}{x-3}-\frac{1}{x+2}', 2/(x-3)-1/(x+2)),
   O(r'3x-\frac{2}{x-3}+\frac{1}{x+2}', 3*x-2/(x-3)+1/(x+2)), O(r'-\frac{2}{x-3}+\frac{1}{x+2}', -2/(x-3)+1/(x+2))],
  r"درجة البسط أكبر من درجة المقام، فنقسم أولًا: $3x^3-3x^2-17x+7=3x(x^2-x-6)+(x+7)$" "\n"
  r"$\dfrac{x+7}{(x-3)(x+2)}=\dfrac{A}{x-3}+\dfrac{B}{x+2}$: عند $x=3$: $A=\dfrac{10}{5}=2$ ، وعند $x=-2$: $B=\dfrac{5}{-5}=-1$",
  truth=(3*x**3-3*x**2-17*x+7)/(x**2-x-6), tag='تجزئة: كسر غير فعلي'),
# [p17] E (expected; WB u1-l2 #19), template 2026 #2: symbolic 1/(x^2 - c^2), which decomposition in terms of c (the other form of the code; published:
# (ax + b)/(x - c)^2, u1e6q12); options = sign of B (x - c = -2c at x = -c taken as 2c) x the factor 2 of 2c kept or lost
Q('f13q3', U1[2], 'medium',
  F(r"إذا كان $c$ ثابتًا لا يساوي صفرًا، فأيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{1}{x^{2}-c^{2}}', 1/(x**2-c**2))),
  [OptC13(r'\frac{1}{2c(x-c)}-\frac{1}{2c(x+c)}', 1/(2*c*(x-c))-1/(2*c*(x+c))), OptC13(r'\frac{1}{2c(x-c)}+\frac{1}{2c(x+c)}', 1/(2*c*(x-c))+1/(2*c*(x+c))),
   OptC13(r'\frac{1}{c(x-c)}-\frac{1}{c(x+c)}', 1/(c*(x-c))-1/(c*(x+c))), OptC13(r'\frac{1}{c(x-c)}+\frac{1}{c(x+c)}', 1/(c*(x-c))+1/(c*(x+c)))],
  r"$x^2-c^2=(x-c)(x+c)$ ، و $1=A(x+c)+B(x-c)$" "\n"
  r"عند $x=c$: $1=2cA \Rightarrow A=\dfrac{1}{2c}$ ، وعند $x=-c$: $1=-2cB \Rightarrow B=-\dfrac{1}{2c}$",
  truth=1/(x**2-c**2), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i6] E (expected; WB u2-l1 #6), template 2026 #5: factor a quadratic in cos x in the numerator and a difference of squares in the denominator,
# (3cos^2 x + 5cos x - 2)/(cos^2 x - 4) -> (3cos x - 1)/(cos x - 2) (published: sin x over a perfect square, u2e9q2); options = numerator factored with
# the signs swapped ((3cos x + 1)(cos x - 2), then cos x - 2 cancelled) x fraction inverted
Q('f13q4', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{3\cos^{2}x+5\cos x-2}{\cos^{2}x-4}', (3*cos(x)**2+5*cos(x)-2)/(cos(x)**2-4))),
  [O(r'\frac{3\cos x-1}{\cos x-2}', (3*cos(x)-1)/(cos(x)-2)), O(r'\frac{3\cos x+1}{\cos x+2}', (3*cos(x)+1)/(cos(x)+2)),
   O(r'\frac{\cos x-2}{3\cos x-1}', (cos(x)-2)/(3*cos(x)-1)), O(r'\frac{\cos x+2}{3\cos x+1}', (cos(x)+2)/(3*cos(x)+1))],
  r"البسط: $3\cos^2x+5\cos x-2=(3\cos x-1)(\cos x+2)$ ، والمقام: $\cos^2x-4=(\cos x-2)(\cos x+2)$" "\n"
  r"باختصار العامل المشترك $(\cos x+2)$: $\dfrac{3\cos x-1}{\cos x-2}$",
  truth=(3*cos(x)**2+5*cos(x)-2)/(cos(x)**2-4), tag='المتطابقات الأساسية'),
# [i9] E (expected), template 2026 #4: tan(A + B) from tan A = 2/3, tan B = 3/4 (first use: the two values given; published: 2 and 3 -> -1, 3 and 1/2 -> -7,
# tan(pi/4 - x)); options = sign in the numerator x sign in the denominator (17/18: denominator 1 + tan A tan B; -1/6: numerator tan A - tan B;
# -1/18: both, = tan(A - B))
Q('f13q5', U2[1], 'medium',
  r"إذا كان: $\tan A=\frac{2}{3}$ ، $\tan B=\frac{3}{4}$ ، فإنّ قيمة $\tan(A+B)$ هي:",
  [O(r'\frac{17}{6}', R(17, 6)), O(r'\frac{17}{18}', R(17, 18)), O(r'-\frac{1}{6}', -R(1, 6)), O(r'-\frac{1}{18}', -R(1, 18))],
  r"$\tan(A+B)=\dfrac{\tan A+\tan B}{1-\tan A\tan B}=\dfrac{\frac23+\frac34}{1-\frac23\cdot\frac34}$" "\n"
  r"$\tan(A+B)=\dfrac{17/12}{1/2}=\dfrac{17}{6}$",
  truth=lambda: simplify(expand_trig(tan(atan(R(2, 3))+atan(R(3, 4))))), tag='ظل المجموع بمعلومية قيمتي الظل'),
# [n28-6] NEW idea (not in papers 1-10; first form f28q6): sin^4 x + cos^4 x from a given double-angle ratio, (sin^2 x + cos^2 x)^2 - 2 sin^2 x cos^2 x
# = 1 - (1/2) sin^2 2x; source: as f28q6 (WB u2-l2, double angle and power reduction); template 2026 #4 (a given ratio -> a value, a fraction answer):
# here COS 2x = 3/5 is given (f28q6 gives sin 2x), so sin^2 2x = 1 - cos^2 2x = 16/25 comes first -> 17/25; options = 2x2 grid: sin^2 2x or the given
# cos^2 2x put in its place (41/50) x the 1/2 of (1/2) sin^2 2x kept or lost (9/25; both slips: 16/25)
Q('f13q6', U2[2], 'medium',
  r"إذا كان: $\cos2x=\frac{3}{5}$ ، فإنّ قيمة $\sin^{4}x+\cos^{4}x$ هي:",
  [O(r'\frac{17}{25}', R(17, 25)), O(r'\frac{41}{50}', R(41, 50)), O(r'\frac{9}{25}', R(9, 25)), O(r'\frac{16}{25}', R(16, 25))],
  r"$\sin^4x+\cos^4x=\left(\sin^2x+\cos^2x\right)^2-2\sin^2x\cos^2x=1-\frac12\sin^22x$" "\n"
  r"$\sin^22x=1-\cos^22x=1-\frac{9}{25}=\frac{16}{25}$ ، إذن $\sin^4x+\cos^4x=1-\frac12\times\frac{16}{25}=\frac{17}{25}$",
  truth=lambda: nsimplify(N(sin(acos(R(3, 5))/2)**4 + cos(acos(R(3, 5))/2)**4, 40), tolerance=1e-25),
  tag='مجموع القوى الرابعة بمعلومية ضعف الزاوية'),
# [n27-8] NEW idea (not in papers 1-10; first form f27q8): the equation tan x + cot x = k, where tan x + cot x = 1/(sin x cos x) = 2/sin 2x gives sin 2x = 2/k;
# source: as f27q8 (book u2-l1 quotient identities + u2-l2 double angle); template 2026 #8 (a reciprocal ratio and a double angle on a half-period interval,
# options shifted out of the interval): here k = 2 sqrt2 (sin 2x = sqrt2/2) on (-pi, 0), so 2x in (-2pi, 0) needs the first-turn angles moved back by 2pi
# and both solutions lie in the third quadrant (f27q8: k = 4 on (0, pi), no shift; k = -4 on (pi, 2pi) would repeat m7q10's answers, and every other
# standard k on (pi, 2pi) or (-pi, 0) is the model's, u2e9q9's, u2e7q9's, f8q7's or the replaced item's set); options = the model's design: halved or not
# x moved back by 2pi or not
Q('f13q7', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=2\sqrt{2}$ في الفترة $(-\pi,\,0)$ هي:", (r'\tan x+\cot x', tan(x)+cot(x))),
  [O(st(r'-\frac{7\pi}{8}', r'-\frac{5\pi}{8}'), S_(-7*P/8, -5*P/8), 'set'), O(st(r'\frac{\pi}{8}', r'\frac{3\pi}{8}'), S_(P/8, 3*P/8), 'set'),
   O(st(r'-\frac{7\pi}{4}', r'-\frac{5\pi}{4}'), S_(-7*P/4, -5*P/4), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{3\pi}{4}'), S_(P/4, 3*P/4), 'set')],
  r"$\tan x+\cot x=\dfrac{\sin^2x+\cos^2x}{\sin x\cos x}=\dfrac{1}{\sin x\cos x}=\dfrac{2}{\sin2x}$ ، إذن $\dfrac{2}{\sin2x}=2\sqrt2 \Rightarrow \sin2x=\dfrac{1}{\sqrt2}=\dfrac{\sqrt2}{2}$" "\n"
  r"$-\pi<x<0 \Rightarrow -2\pi<2x<0$: $2x=\frac{\pi}{4}-2\pi=-\frac{7\pi}{4}$ أو $2x=\frac{3\pi}{4}-2\pi=-\frac{5\pi}{4}$ ، إذن $x=-\frac{7\pi}{8}$ أو $x=-\frac{5\pi}{8}$",
  truth=lambda: sols(sin(x)**2+cos(x)**2-2*sqrt(2)*sin(x)*cos(x), -pi, 0, closed_lo=False), tag='معادلة فيها مقلوب نسبة وزاوية مضاعفة'),
# [e24] E (expected), template 2026 #8: 4 cos x = 3 sec x -> cos^2 x = 3/4 -> cos x = +-sqrt3/2 on the half-period interval (0, pi), where each sign gives one
# solution (published on [0, 2pi): 3 tan x = cot x, sec x = 4 cos x; m4q9 2 sin x = csc x); options = both signs kept or not x reference angle (pi/6 for
# cos = sqrt3/2, pi/3 as for sin = sqrt3/2)
Q('f13q8', U2[3], 'easy',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $(0,\,\pi)$ هي:", (r'4\cos x', 4*cos(x)), (r'3\sec x', 3*sec(x))),
  [O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'), O(st(r'\frac{\pi}{6}'), S_(P/6), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set'), O(st(r'\frac{\pi}{3}'), S_(P/3), 'set')],
  r"نضرب في $\cos x\ne0$: $4\cos^2x=3 \Rightarrow \cos^2x=\frac34 \Rightarrow \cos x=\pm\frac{\sqrt3}{2}$" "\n"
  r"في $(0,\pi)$: $\cos x=\frac{\sqrt3}{2}$ عند $x=\frac{\pi}{6}$ ، و $\cos x=-\frac{\sqrt3}{2}$ عند $x=\frac{5\pi}{6}$",
  truth=lambda: sols(4*cos(x)-3*sec(x), 0, pi, closed_lo=False), tag='معادلة فيها مقلوب نسبة'),
# ---------------- unit 3
# [6a3] 2024 #2: f'(pi/2) of a trig function of a shifted angle minus a polynomial over pi, here 5 cos(x + pi) - 2x^2/pi (published: 4 sin(x + pi) - 3x^2/pi,
# 3 cos(x - pi) + x^2/(2pi)); options = sign of the trig term (sin(3pi/2) taken as 1) x sign of the polynomial term
Q('f13q9', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{\pi}{2}\right)$ هي:", (r'5\cos(x+\pi)-\frac{2x^{2}}{\pi}', 5*cos(x+pi)-2*x**2/pi)),
  [O('3', 3), O('-7', -7), O('7', 7), O('-3', -3)],
  r"$f'(x)=-5\sin(x+\pi)-\dfrac{4x}{\pi}$" "\n"
  r"$f'\left(\frac{\pi}{2}\right)=-5\sin\frac{3\pi}{2}-\dfrac{4}{\pi}\cdot\dfrac{\pi}{2}=-5(-1)-2=3$",
  truth=Dx(5*cos(x+pi)-2*x**2/pi).subs(x, pi/2), tag='مشتقات الاقترانات المثلثية'),
# [6n2] 2024s #16: graph of s(t) on a grid (figure), the intervals of motion in a given direction; here the NEGATIVE direction (the other question on the same
# graph, asked for a cubic in 2023 #15), on the model's shape: the curve falls, rises, falls, and is below the t-axis between t = 2 and t = 6 (published: falls,
# rises, falls, all above the axis, asked the positive direction); options = the falling parts (right), the rising part (the positive direction), the part
# below the t-axis (negative position taken for negative direction), the part both below the axis and falling
Q('f13q10', U3[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $s(t)$ الذي يُمثّل موقع جسم يتحرّك في مسار مستقيم في الفترة الزمنية $[0,\,10]$ ، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. الفترات الزمنية التي يتحرّك فيها الجسم في الاتجاه السالب هي:",
  [O(r'(0,\ 4),\ (8,\ 10)', S_(Tuple(0, 4), Tuple(8, 10)), 'tset'), O(r'(4,\ 8)', S_(Tuple(4, 8)), 'tset'),
   O(r'(2,\ 6)', S_(Tuple(2, 6)), 'tset'), O(r'(2,\ 4)', S_(Tuple(2, 4)), 'tset')],
  r"الاتجاه السالب يعني $v(t)=s'(t)<0$ ، أي أنّ منحنى $s(t)$ نازل" "\n"
  r"المنحنى نازل في $(0,\,4)$ ، صاعد في $(4,\,8)$ ، نازل في $(8,\,10)$ ؛ إذن الفترتان $(0,\,4)$ و $(8,\,10)$",
  truth=falling13, figure=figure('f13q10', fig_st13(), 4.0, 3.0), tag='الحركة: اتجاه الحركة والسكون'),
# [7b2] 2024s #7: f'''(x) of a cubic plus a reciprocal, 2x^3 + 1/x (the constant 12 of the cubic stays in f'''; published: 3x^2 - 2/x, 4x - 3/x, where the
# polynomial vanishes); options = sign of the reciprocal's third derivative x the constant 12 kept or dropped
Q('f13q11', U3[2], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x\ne0$ ، فإنّ $f'''(x)$ هي:", (r'2x^{3}+\frac{1}{x}', 2*x**3+1/x)),
  [O(r'12-\frac{6}{x^{4}}', 12-6/x**4), O(r'12+\frac{6}{x^{4}}', 12+6/x**4), O(r'-\frac{6}{x^{4}}', -6/x**4), O(r'\frac{6}{x^{4}}', 6/x**4)],
  r"$f'(x)=6x^2-x^{-2}$ ، $f''(x)=12x+2x^{-3}$" "\n" r"$f'''(x)=12-6x^{-4}=12-\dfrac{6}{x^4}$",
  truth=diff(2*x**3+1/x, x, 3), tag='المشتقات العليا'),
# [7a] 2023 #2: f'(x) of a linear factor times cos x, the answer written cos x + (a - x) sin x; here a coefficient on x with the model's positive slope,
# (2x - 5) cos x -> 2cos x + (5 - 2x) sin x (published: (x - 3) cos x, e^x(cos x - sin x); f3q12 (2 - x) cos x and f21q11 (4 - x) sin x have the slope
# -1); options = 2x2 grid: (cos x)' taken as +sin x x the derivative 2 of (2x - 5) kept or taken as 1
Q('f13q12', U3[2], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'(2x-5)\cos x', (2*x-5)*cos(x))),
  [O(r'2\cos x+(5-2x)\sin x', 2*cos(x)+(5-2*x)*sin(x)), O(r'2\cos x+(2x-5)\sin x', 2*cos(x)+(2*x-5)*sin(x)),
   O(r'\cos x+(5-2x)\sin x', cos(x)+(5-2*x)*sin(x)), O(r'\cos x+(2x-5)\sin x', cos(x)+(2*x-5)*sin(x))],
  r"$f'(x)=(2x-5)'\cos x+(2x-5)(\cos x)'=2\cos x+(2x-5)(-\sin x)$" "\n" r"$f'(x)=2\cos x+(5-2x)\sin x$",
  truth=Dx((2*x-5)*cos(x)), tag='مشتقة الضرب'),
# [l3d] E (expected; WB u3-l3 #19-20), template 2025s #7 (a point where f' has a given value): the normal x + y = k to y = e^(x/3) -> the tangent slope is 1 at
# the point -> k = x0 + y0 (the other form of the code; published: the point of y = e^(2x) with slope 1, u3e7q7); options = 2 x 2: e^(x/3) = 3 vs 1/3 (the 1/3
# moved to the wrong side) x x0 = 3 ln 3 vs ln 3 (x/3 = ln 3 not multiplied by 3)
Q('f13q13', U3[3], 'medium',
  F(r"إذا كان المستقيم: $x+y=k$ هو العمودي على المماس لمنحنى الاقتران: $y=«0»$ عند إحدى نقاطه، فإنّ قيمة الثابت $k$ هي:", (r'e^{\frac{x}{3}}', exp(x/3))),
  [O(r'3+3\ln 3', 3+3*log(3)), O(r'3+\ln 3', 3+log(3)), O(r'\frac{1}{3}-3\ln 3', R(1, 3)-3*log(3)), O(r'\frac{1}{3}-\ln 3', R(1, 3)-log(3))],
  r"ميل العمودي $-1$ ، فميل المماس عند النقطة $1$: $y'=\dfrac13e^{\frac{x}{3}}=1 \Rightarrow e^{\frac{x}{3}}=3$" "\n"
  r"$x_0=3\ln3$ ، $y_0=3$ ، والنقطة على العمودي: $k=x_0+y_0=3+3\ln3$",
  truth=lambda: (lambda x0: x0+exp(x0/3))(solve(Dx(exp(x/3))-1, x)[0]), tag='معادلة العمودي على المماس'),
# [8f4] 2025s #11: f'(a) of (log_2(x - 1))^3 with an integer log value; here (log_3(x + 2))^3 at x = 7 where the log is 2 (published:
# (log_2(x - 3))^3 at 7, (log_2(x + 1))^4 at 3, (log_3(x + 1))^2 at 8); options = list c/ln 3 as the model (the power 3 kept: 8/(3 ln 3);
# the factor 1/(x + 2) dropped: 12/ln 3; the square of the log dropped: 1/(3 ln 3))
Q('f13q14', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(7)$ هي:", (r'(\log_{3}(x+2))^{3}', log(x+2, 3)**3)),
  [O(r'\frac{4}{3\ln 3}', 4/(3*log(3))), O(r'\frac{8}{3\ln 3}', 8/(3*log(3))), O(r'\frac{12}{\ln 3}', 12/log(3)), O(r'\frac{1}{3\ln 3}', 1/(3*log(3)))],
  r"$f'(x)=3(\log_3(x+2))^2\cdot\dfrac{1}{(x+2)\ln3}$" "\n"
  r"$\log_3 9=2$ ، إذن $f'(7)=3(2)^2\cdot\dfrac{1}{9\ln3}=\dfrac{12}{9\ln3}=\dfrac{4}{3\ln3}$",
  truth=Dx(log(x+2, 3)**3).subs(x, 7), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8c2] 2024 #7: a^(quadratic) whose exponent vanishes at x0 = 1, f'(1) given -> a = e^4; here the exponent 1 - x^2 with no linear term (published: 4x - x^2 at 4,
# x^2 - 3x at 3, x^2 - 2x at 2); options = chain factor kept/dropped x sign of the exponent (f3q13's grid)
Q('f13q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ قيمة الثابت $a$ التي تجعل $f'(1)=-8$ هي:", (r'a^{(1-x^{2})}', a**(1-x**2))),
  [O(r'e^{4}', exp(4)), O(r'e^{-4}', exp(-4)), O(r'e^{-8}', exp(-8)), O(r'e^{8}', exp(8))],
  r"$f'(x)=a^{1-x^2}\cdot\ln a\cdot(-2x)$ ، وعند $x=1$: $a^{0}=1$ و $-2(1)=-2$" "\n"
  r"$-2\ln a=-8 \Rightarrow \ln a=4 \Rightarrow a=e^{4}$",
  truth=lambda: exp(solve(diff(exp(LNA13*(1-x**2)), x).subs(x, 1)+8, LNA13)[0]), tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [l4a] E (expected; WB u3-l4 #1), template 2026 #16: x^4 y^4 = 16, dy/dx as an expression (the other form of the code; published: at a point, x^3 y^3 = 125
# at (1, 5), x^2 y^2 = 225 at (-5, 3)); options = sign x ratio y/x vs x/y
Q('f13q16', U3[4], 'easy',
  F(r"إذا كان: $«0»=16$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'x^{4}y^{4}', x**4*y**4)),
  [O(r'-\frac{y}{x}', -y/x), O(r'\frac{y}{x}', y/x), O(r'-\frac{x}{y}', -x/y), O(r'\frac{x}{y}', x/y)],
  r"باشتقاق الطرفين بقاعدة الضرب: $4x^3y^4+x^4\cdot4y^3\dfrac{dy}{dx}=0$" "\n"
  r"$\dfrac{dy}{dx}=-\dfrac{4x^3y^4}{4x^4y^3}=-\dfrac{y}{x}$",
  truth=idiff(x**4*y**4-16, y, x), tag='المشتقة بالاشتقاق الضمني'),
# [l4f] E (expected; WB u3-l4 #15), template 2025s #7: the first-quadrant point of x^2 + 9y^2 = 45 with slope -1/6 (published: x^2 + 3y^2 = 28 with -2/3,
# x^2 + 4y^2 = 52 with -3/4); options = points: the other lattice point (6, 1) (slope taken as -y/x), the coordinates swapped, x^2 = 9 read as x = 9 (y = 6)
Q('f13q17', U3[4], 'medium',
  F(r"إحداثيا النقطة الواقعة في الربع الأول على منحنى العلاقة: $«0»=45$ ، التي يكون عندها ميل المماس $-\frac{1}{6}$ ، هما:", (r'x^{2}+9y^{2}', x**2+9*y**2)),
  [O(r'(3,\ 2)', Tuple(3, 2), 'tuple'), O(r'(6,\ 1)', Tuple(6, 1), 'tuple'), O(r'(2,\ 3)', Tuple(2, 3), 'tuple'), O(r'(9,\ 6)', Tuple(9, 6), 'tuple')],
  r"$2x+18y\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{x}{9y}=-\dfrac16 \Rightarrow 6x=9y \Rightarrow y=\dfrac{2x}{3}$" "\n"
  r"بالتعويض: $x^2+9\cdot\dfrac{4x^2}{9}=5x^2=45 \Rightarrow x=3$ (الربع الأول) ، $y=2$",
  truth=lambda: [Tuple(*s_) for s_ in solve([x**2+9*y**2-45, idiff(x**2+9*y**2-45, y, x)+R(1, 6)], [x, y]) if s_[0] > 0 and s_[1] > 0][0],
  tag='مماس منحنى علاقة ضمنية'),
# [l5a] E (expected; WB u3-l5 #3), template 2024 #12 (update the dimension after a given time, then the rate): a spherical weather balloon filled with gas at
# 4 pi m^3/min from empty, dr/dt after 9 min (r = 3 m; published: a helium balloon at 12 pi cm^3/s after 24 s); options = 2 x 2: the factor 4 of 4 pi r^2
# kept/lost x r^2 vs r
Q('f13q18', U3[5], 'medium',
  r"يُضَخّ الغاز في بالون أرصاد جوية كروي الشكل بمعدّل ثابت $4\pi\ \text{m}^3\text{/min}$ ، وكان البالون فارغًا عند بدء الضخّ. معدّل تغيّر طول نصف قطر البالون بعد $9\ \text{min}$ من بدء الضخّ هو:",
  [O(r'\frac{1}{9}', R(1, 9), units='m/min'), O(r'\frac{4}{9}', R(4, 9), units='m/min'), O(r'\frac{1}{3}', R(1, 3), units='m/min'), O(r'\frac{4}{3}', R(4, 3), units='m/min')],
  r"بعد $9\ \text{min}$: $V=4\pi\times9=36\pi$ ، و $\frac43\pi r^3=36\pi \Rightarrow r^3=27 \Rightarrow r=3\ \text{m}$" "\n"
  r"$\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt} \Rightarrow 4\pi=4\pi(9)\dfrac{dr}{dt} \Rightarrow \dfrac{dr}{dt}=\dfrac19\ \text{m/min}$",
  truth=lambda: (lambda r0: 4*pi/diff(R(4, 3)*pi*X**3, X).subs(X, r0))([r_ for r_ in solve(R(4, 3)*pi*X**3-4*pi*9, X) if r_.is_real][0]),
  tag='معدلات مرتبطة: كرة'),
# ---------------- unit 4
# [11n] 2026 #19: use 2, the third quadrant: z = a - 3i with a < 0 and |z| = 2 sqrt3 -> trig form (the imaginary part given; the published third-quadrant uses
# give the real part: -3 + bi, -4 sqrt3 + ib); options = sign of the angle (b < 0 ignored: 2pi/3) x reference angle (pi/6 from tan^-1(|a|/|b|))
Q('f13q19', U4[1], 'medium',
  r"إذا كان: $z=a-3i$ ، حيث $a<0$ ، وكان: $|z|=2\sqrt{3}$ ، فإنّ الصورة المثلثية للعدد المركّب $z$ هي:",
  [O(trig(r'2\sqrt{3}', r'-\frac{2\pi}{3}'), pol(2*sqrt(3), -2*P/3)), O(trig(r'2\sqrt{3}', r'\frac{2\pi}{3}'), pol(2*sqrt(3), 2*P/3)),
   O(trig(r'2\sqrt{3}', r'-\frac{5\pi}{6}'), pol(2*sqrt(3), -5*P/6)), O(trig(r'2\sqrt{3}', r'\frac{5\pi}{6}'), pol(2*sqrt(3), 5*P/6))],
  r"$|z|^2=a^2+9=12 \Rightarrow a^2=3 \Rightarrow a=-\sqrt3$ (لأن $a<0$)، فـ $z=-\sqrt3-3i$ في الربع الثالث" "\n"
  r"$\tan\alpha=\dfrac{3}{\sqrt3}=\sqrt3 \Rightarrow \alpha=\frac{\pi}{3}$ ، و $\text{Arg}(z)=-\pi+\frac{\pi}{3}=-\frac{2\pi}{3}$",
  truth=lambda: [r_ for r_ in solve(X**2+9-12, X) if r_ < 0][0]-3*I, tag='الصورة المثلثية بشروط', lead=NOTE_I(19, 25)),
# [11o] 2026 #24: use 2, two numbers in the first and second quadrants: z1 = 2 + 2 sqrt3 i (pi/3), z2 = -3 + 3i (3pi/4) -> 5pi/12 (the published 2nd/1st pair:
# -2 + 2i and 3 + sqrt3 i -> 7pi/12); options = the reference angles added (7pi/12), the reference angles subtracted (pi/12), Arg z2 alone (3pi/4, as the
# model's |Arg z| alone)
Q('f13q20', U4[1], 'medium',
  r"إذا كان: $z_1=2+2\sqrt{3}\,i$ ، $z_2=-3+3i$ ، فإنّ قياس الزاوية الصغرى المحصورة بين $z_1$ و $z_2$ هو:",
  [O(r'\frac{5\pi}{12}', 5*P/12), O(r'\frac{7\pi}{12}', 7*P/12), O(r'\frac{\pi}{12}', P/12), O(r'\frac{3\pi}{4}', 3*P/4)],
  r"$\text{Arg}(z_1)=\frac{\pi}{3}$ (الربع الأول) ، $\text{Arg}(z_2)=\pi-\frac{\pi}{4}=\frac{3\pi}{4}$ (الربع الثاني)" "\n"
  r"الزاوية الصغرى: $\frac{3\pi}{4}-\frac{\pi}{3}=\frac{9\pi-4\pi}{12}=\frac{5\pi}{12}$ (وهي أقل من $\pi$)",
  truth=smaller_angle(2+2*sqrt(3)*I, -3+3*I), tag='الزاوية بين عددين مركبين'),
# [12F] 2024 #21 (z^2 - w^2: the square of a complex number): first item of the shared stem, w^2 (form 2 of the second set's ten pairs); options = real part
# (i^2 = -1 vs +1: -5 vs 13) x sign of the imaginary part (the middle term 2(2)(-3i) taken as +12i)
Q('f13q21', U4[2], 'easy',
  r"ناتج $w^{2}$ هو:",
  [O('-5-12i', -5-12*I), O('13-12i', 13-12*I), O('-5+12i', -5+12*I), O('13+12i', 13+12*I)],
  r"$w^2=(2-3i)^2=4-12i+9i^2=4-12i-9=-5-12i$",
  truth=expand((2-3*I)**2), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=5+i$ ، $w=2-3i$", 21, 22)),
# [12F] 2026 #21 (an operation on the shared z, w; 2025s #19 for a quotient): second item of the shared stem, z/(1 + i) (form 2); options = real part
# (i^2 = -1 vs +1 in the numerator: 3 vs 2) x the denominator 2 divided out or forgotten (3 - 2i vs 6 - 4i)
Q('f13q22', U4[2], 'medium',
  r"ناتج $\dfrac{z}{1+i}$ بالصورة القياسية هو:",
  [O('3-2i', 3-2*I), O('2-2i', 2-2*I), O('6-4i', 6-4*I), O('4-4i', 4-4*I)],
  r"نضرب البسط والمقام في مرافق المقام $(1-i)$: $\dfrac{(5+i)(1-i)}{(1+i)(1-i)}=\dfrac{5-5i+i-i^2}{1-i^2}$" "\n"
  r"$\dfrac{5-4i+1}{2}=\dfrac{6-4i}{2}=3-2i$",
  truth=simplify((5+I)/(1+I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12g] 2025 #23: square in the plane from two adjacent vertices (figure) -> a value of the other two vertices; here the vertices are labelled CLOCKWISE,
# so the side z3 -> z4 is the side z2 -> z3 turned through -pi/2 (times -i; the model and the published uses are labelled counterclockwise, times i), both
# given vertices off the axes (published: z3 on the real or the imaginary axis), and the value asked is z1 + z4 (published: z1 z4, z4 alone); options =
# 2x2 grid: the turn -i (as drawn) or +i (the counterclockwise habit) x i^2 = -1 or +1 inside the turn (u4e1q5 has z = 3 + 2i, w = -1 + 4i ->
# 7 + 3i, so neither given vertex is one of its numbers)
Q('f13q23', U4[2], 'medium',
  r"يظهر في المستوى المركّب الآتي مربّع رؤوسه الأعداد المركّبة $z_1,\ z_2,\ z_3,\ z_4$. إذا علمت أنّ: $z_2=6+3i$ ، و $z_3=2+2i$ ، فإنّ ناتج $z_1+z_4$ هو:",
  [O('6+13i', 6+13*I), O('10+13i', 10+13*I), O('10-3i', 10-3*I), O('6-3i', 6-3*I)],
  r"$z_3-z_2=-4-i$ ، والضلع التالي عمودي عليه وبطوله، والرؤوس مرتّبة مع عقارب الساعة (دوران بزاوية $-\frac{\pi}{2}$): $z_4-z_3=-i(-4-i)=4i+i^2=-1+4i$" "\n"
  r"$z_4=(2+2i)+(-1+4i)=1+6i$ ، $z_1=z_2+(z_4-z_3)=(6+3i)+(-1+4i)=5+7i$ ، إذن $z_1+z_4=6+13i$",
  truth=lambda: (lambda zs: expand(zs[1] + zs[4]))(square13()),
  figure=figure('f13q23', fig_square13(), 3.2, 3.2), tag='تمثيل العمليات في المستوى المركب'),
# [12a2] 2024 #22: (a - i)/(1 - 2i) = b + 3i with real a, b -> a (cross-multiply, equate the parts; published: (a - 4i)/(1 + 2i) = b - 2i, (a + 5i)/(2 + i) = b + 3i,
# (a - 8i)/(1 - 3i) = b + i); options = list of actual mistakes (i^2 = +1: -4; b given instead of a: 2; the factor (1 - 2i) multiplied as (1 + 2i): -8)
Q('f13q24', U4[2], 'medium',
  r"إذا كان: $\dfrac{a-i}{1-2i}=b+3i$ ، حيث $a$ و $b$ ثابتان حقيقيان، فإنّ قيمة الثابت $a$ هي:",
  [O('8', 8), O('-4', -4), O('2', 2), O('-8', -8)],
  r"بالضرب التبادلي: $a-i=(b+3i)(1-2i)=b-2bi+3i-6i^2=(b+6)+(3-2b)i$" "\n"
  r"الجزء التخيلي: $3-2b=-1 \Rightarrow b=2$ ، والجزء الحقيقي: $a=b+6=8$",
  truth=lambda: solve([re(expand(X-I-(Y+3*I)*(1-2*I))), im(expand(X-I-(Y+3*I)*(1-2*I)))], [X, Y])[X], tag='تساوي عددين مركبين'),
# [13f] 2026 #25: use 1, a disc centred at a real point (|z + 1| <= 3, solid) cut by a wedge from the origin: the lower wedge from -3pi/4 to -pi/4, the ray at -pi/4
# dashed (published wedge vertices: -2 with the disc at O, -i, -1 + i, 1 - i; none from O); options = centre sign of the disc x which ray is strict
IndexQ('f13q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z+1|\le3$ ، $-\frac{3\pi}{4}\le\text{Arg}(z)<-\frac{\pi}{4}$', R13_25),
   T(r'$|z+1|\le3$ ، $-\frac{3\pi}{4}<\text{Arg}(z)\le-\frac{\pi}{4}$', both(disk(C13_25, 3), sector(0j, -3*math.pi/4, -math.pi/4, lo_open=True))),
   T(r'$|z-1|\le3$ ، $-\frac{3\pi}{4}\le\text{Arg}(z)<-\frac{\pi}{4}$', both(disk(-C13_25, 3), sector(0j, -3*math.pi/4, -math.pi/4, hi_open=True))),
   T(r'$|z-1|\le3$ ، $-\frac{3\pi}{4}<\text{Arg}(z)\le-\frac{\pi}{4}$', both(disk(-C13_25, 3), sector(0j, -3*math.pi/4, -math.pi/4, lo_open=True)))],
  r"الدائرة متصلة، مركزها $(-1,0)$ أي العدد $-1$ ونصف قطرها $3$: $|z+1|\le3$" "\n"
  r"الشعاعان يبدآن من نقطة الأصل: $\text{Arg}(z)$ ؛ الأيسر ($-\frac{3\pi}{4}$) متصل: $-\frac{3\pi}{4}\le$ ، والأيمن ($-\frac{\pi}{4}$) متقطّع: $<-\frac{\pi}{4}$",
  truth=region_truth(R13_25, PR13_25, 5), figure=figure('f13q25', fig_region2(R13_25, PR13_25, 5), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
