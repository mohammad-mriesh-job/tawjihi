"""Full-year mock paper 33, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2023-2025 = paper 1 (s = supplementary); E = expected (a
2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask (BOOK_GAPS.md),
written with a ministry template and no harder than the ministry items of its lesson."""
import cmath
import math
import numpy as np
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 33, part a1)
F33Q1 = x**3 - 5*x**2 + a*x + b                   # f33q1: x = 2 and x = -1 are roots, a and b unknown
F33Q2 = 2*x**3 - 15*x**2 + 13*x + 60              # f33q2: the zero -3/2 is given
N33Q3 = 2*x**2 + x + 5                            # f33q3: numerator over (x + 1)(x^2 - 4)
SA33, SB33, SC33 = symbols('A B C')               # f33q3: the constants of the prescribed decomposition
Z33, W33 = 1 + 3*I, 2 - I                         # f33q21-22: the shared z, w
Z33_24 = {1: 1 + I, 2: 4 + 2*I}                   # f33q24: the two given adjacent vertices of the square


def nosol33():
    """f33q7: the real k for which 3 tan x + k cot x = 6 has no solution. With t = tan x (any real but 0) the equation is
    3t^2 - 6t + k = 0; it has no admissible root exactly when it has no real root (k = 0 gives t = 0 and t = 2, and t = 2 is admissible)."""
    kk = symbols('kk', real=True)
    return solve_univariate_inequality(discriminant(3*t**2 - 6*t + kk, t) < 0, kk, relational=False)


# independent check of nosol33 by solving the trigonometric equation itself for sample k (solutions in (0, pi) or none)
assert all((len(sols(3*tan(x) + kv*cot(x) - 6, 0, pi, closed_lo=False)) == 0) == (kv in nosol33()) for kv in (-4, 0, 2, 5, 12))


def square33():
    """the vertices of f33q24's square, labelled counterclockwise: the side z2 -> z3 is the side z1 -> z2 turned through pi/2 (times i),
    and z4 = z1 + (z3 - z2)."""
    s_ = expand(I*(Z33_24[2] - Z33_24[1]))
    return {1: Z33_24[1], 2: Z33_24[2], 3: expand(Z33_24[2] + s_), 4: expand(Z33_24[1] + s_)}


def fig_square33():
    """the square z1 z2 z3 z4 in the complex plane, labelled counterclockwise (f33q24); no ticks, so the vertices are not read off."""
    def draw(fig, ax):
        zs = {k_: complex(v_) for k_, v_ in square33().items()}
        axes_style(ax, (-1.4, 5.6), (-0.9, 6.0), xlabel=r'\mathrm{Re}', ylabel=r'\mathrm{Im}', grid=False)
        ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect('equal')
        pts = [zs[k_] for k_ in (1, 2, 3, 4, 1)]
        ax.plot([p_.real for p_ in pts], [p_.imag for p_ in pts], color=LINE, lw=1.8)
        for k_, off in ((1, (0.05, -0.55)), (2, (0.18, -0.2)), (3, (0.15, 0.12)), (4, (-0.75, 0.1))):
            ax.plot(zs[k_].real, zs[k_].imag, 'o', color=LINE, ms=4)
            ax.text(zs[k_].real + off[0], zs[k_].imag + off[1], rf'$z_{k_}$', fontsize=11)
        ax.text(-0.5, -0.55, r'$O$', fontsize=10)
    return draw


def fig_sin2x_sin33():
    """f33q8 (WB u2-l3 #15 style): y = sin 2x and y = sin x on a window a little wider than [0, 2 pi): they meet at 0, pi/3, pi and
    5 pi/3, and again at 2 pi, which is outside the interval."""
    def draw(fig, ax):
        axes_style(ax, (-0.45, 7.25), (-1.55, 1.75), grid=True)
        xs_ = np.linspace(-0.45, 7.1, 900)
        ax.plot(xs_, np.sin(2*xs_), color='#1f5fbf', lw=2)
        ax.plot(xs_, np.sin(xs_), color='#d04a1a', lw=2)
        ax.set_yticks([-1, 1]); ax.tick_params(labelsize=9)
        ax.set_xticks([j_*np.pi/2 for j_ in (1, 2, 3, 4)])
        ax.set_xticklabels([r'$\frac{\pi}{2}$', r'$\pi$', r'$\frac{3\pi}{2}$', r'$2\pi$'], fontsize=15)
        ax.tick_params(axis='x', pad=7)
        for lab_ in ax.get_xticklabels():                # a white box keeps the labels readable where the curves cross the axis
            lab_.set_bbox(dict(facecolor='white', edgecolor='none', pad=0.4, alpha=0.9))
        ax.text(0.3, 1.3, r'$y=\sin 2x$', color='#1f5fbf', fontsize=11)
        ax.text(2.2, 1.3, r'$y=\sin x$', color='#d04a1a', fontsize=11)
    return draw


A33_1 = [
# ---------------- unit 1
# [bg1.1-4] BOOK gap (not in papers 1-30): two roots given and two unknown coefficients -> the third root (x = 2 and x = -1 are roots of
# x^3 - 5x^2 + ax + b = 0: (x^2 - x - 2)(x + c), the x^2 coefficients give c - 1 = -5, the third root 4); book S1 p. 22 ex 17; template 2026 #1:
# the other root of a cubic from given roots, integer options; options = sign of the root of (x + c) (c = -4 read as the root) x the x^2
# coefficient matched with the wrong sign (c - 1 = 5: c = 6, root -6) (review: the first numbers, -4x^2 with the root 3, gave the option set
# 3, -3, -5, 5 of u1e5q4 and u1e10q7 in the same lesson)
Q('f33q1', U1[1], 'medium',
  F(r"إذا كان $x=2$ و $x=-1$ حلَّين للمعادلة: $«0»=0$ ، حيث $a$ و $b$ ثابتان، فإنّ حلّها الثالث هو:", (r'x^{3}-5x^{2}+ax+b', F33Q1)),
  [O('4', 4), O('-4', -4), O('-6', -6), O('6', 6)],
  r"$(x-2)(x+1)=x^2-x-2$ عامل، فنكتب: $x^3-5x^2+ax+b=(x^2-x-2)(x+c)$" "\n"
  r"بمقارنة معاملَي $x^2$: $c-1=-5 \Rightarrow c=-4$ ، فالعامل الثالث $(x-4)$ والحلّ الثالث $x=4$",
  truth=lambda: (lambda s_: [r_ for r_ in solve(F33Q1.subs(s_), x) if r_ not in (2, -1)][0])(
      solve([F33Q1.subs(x, 2), F33Q1.subs(x, -1)], [a, b])),
  tag='الجذر الثالث بمعلومية جذرين'),
# [a2] 2026 #1: the other two zeros from a given FRACTIONAL zero with the leading coefficient 2; here a NEGATIVE fraction with numerator 3,
# x = -3/2 (the zero of 2x + 3), given as a zero of the polynomial f(x) = 2x^3 - 15x^2 + 13x + 60 (f6q1: the root 1/2 of 2x - 1, equation not set to
# zero, roots 3 and -5; f22q1: the root 2/3 of 3x - 2, roots 4 and -1; published: -1/3 with roots 1, -5); both other zeros positive, 4 and 5;
# options = the sign of each zero, as the model
Q('f33q2', U1[1], 'medium',
  F(r"إذا كان $x=-\frac{3}{2}$ صفرًا لكثير الحدود: $f(x)=«0»$ ، فإنّ صفرَي $f(x)$ الآخرين هما:", (r'2x^{3}-15x^{2}+13x+60', F33Q2)),
  [O(st('4', '5'), S_(4, 5), 'set'), O(st('-4', '-5'), S_(-4, -5), 'set'), O(st('-4', '5'), S_(-4, 5), 'set'), O(st('4', '-5'), S_(4, -5), 'set')],
  r"القسمة التركيبية على $\left(x+\frac32\right)$: المعاملات $2,\ -15,\ 13,\ 60$ تعطي $2,\ -18,\ 40$ والباقي $0$" "\n"
  r"$2x^2-18x+40=2(x^2-9x+20)=2(x-4)(x-5)$ ، إذن الصفران الآخران $x=4$ و $x=5$",
  truth=lambda: other_roots(F33Q2, -R(3, 2)), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [bg1.2-9] BOOK gap (not in papers 1-30): decomposition into PRESCRIBED denominators, A/(x + 1) + (Bx + C)/(x^2 - 4), the reducible quadratic
# x^2 - 4 kept whole; book S1 p. 23 «مسألة اليوم» and p. 34 ex 24; template 2026 #2 (the constants of a decomposition, integer options): A from
# x = -1 (A = 6/(-3) = -2), then B from the x^2 coefficients, A + B = 2; options = A divided by (-1)^2 - 4 = -3 or not (A = 6: B = -4) x the
# sign of that value (A = 2: B = 0)
Q('f33q3', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x+1}+\dfrac{Bx+C}{x^{2}-4}$ ، حيث $A$ و $B$ و $C$ ثوابت، فإنّ قيمة الثابت $B$ هي:",
    (r'\frac{2x^{2}+x+5}{(x+1)(x^{2}-4)}', N33Q3/((x + 1)*(x**2 - 4)))),
  [O('4', 4), O('-4', -4), O('0', 0), O('8', 8)],
  r"$2x^2+x+5=A(x^2-4)+(Bx+C)(x+1)$ ، وعند $x=-1$: $6=-3A \Rightarrow A=-2$" "\n"
  r"معاملا $x^2$: $A+B=2 \Rightarrow B=2-(-2)=4$",
  truth=lambda: solve(Poly(N33Q3 - SA33*(x**2 - 4) - (SB33*x + SC33)*(x + 1), x).all_coeffs(), [SA33, SB33, SC33])[SB33],
  tag='إيجاد ثوابت في التجزئة'),
# ---------------- unit 2
# [bg2.1-2] BOOK gap (not in papers 1-30): ONE fraction rewritten without a fraction by multiplying by the conjugate, 1/(1 + cos x) =
# (1 - cos x)/sin^2 x = csc^2 x - csc x cot x (published conjugates only as the two denominators of a sum: f6q4, f16q5, f29q4); book S1 p. 41 Ex 3
# (1/(1 + sin x)) and p. 47 ex 14; template 2026 #6 «أيُّ الآتية مكافئ»; options = sign of the second term (the conjugate 1 + cos x) x csc x cot x vs
# cot x (the factor 1/sin x lost when splitting cos x/sin^2 x)
Q('f33q4', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{1}{1+\cos x}', 1/(1 + cos(x)))),
  [O(r'\csc^{2}x-\csc x\cot x', csc(x)**2 - csc(x)*cot(x)), O(r'\csc^{2}x+\csc x\cot x', csc(x)**2 + csc(x)*cot(x)),
   O(r'\csc^{2}x-\cot x', csc(x)**2 - cot(x)), O(r'\csc^{2}x+\cot x', csc(x)**2 + cot(x))],
  r"$\dfrac{1}{1+\cos x}\cdot\dfrac{1-\cos x}{1-\cos x}=\dfrac{1-\cos x}{1-\cos^2x}=\dfrac{1-\cos x}{\sin^2x}$" "\n"
  r"$\dfrac{1}{\sin^2x}-\dfrac{\cos x}{\sin x}\cdot\dfrac{1}{\sin x}=\csc^2x-\csc x\cot x$",
  truth=1/(1 + cos(x)), tag='المتطابقات الأساسية'),
# [bg2.1-6] BOOK gap (not in papers 1-30): the angle between two lines from their slopes, tan(theta2 - theta1) = (m2 - m1)/(1 + m1 m2), the slope
# being the tangent of the inclination (slopes 1/3 and 7 -> 2; review: slopes 1/2 and 3 at first, u2e5q3's tan A = 3, tan B = 1/2 with its
# options 1 and -5); book S1 p. 49 ex 35-36; template 2026 #4 (an exact
# value from given ratios, integer options) in the form of the expected pattern i9 (tan of a sum from tan A and tan B); options = the order of the
# difference (m1 - m2: -2) x the denominator 1 - m1 m2 of the sum formula (-5)
Q('f33q5', U2[1], 'easy',
  r"إذا كانت $\theta_1$ و $\theta_2$ زاويتي ميل المستقيمين: $y=\frac{1}{3}x+2$ و $y=7x-5$ على الترتيب، فإنّ قيمة $\tan(\theta_2-\theta_1)$ هي:",
  [O('2', 2), O('-2', -2), O('-5', -5), O('5', 5)],
  r"ميل المستقيم هو ظل زاوية ميله: $\tan\theta_1=\frac13$ ، $\tan\theta_2=7$" "\n"
  r"$\tan(\theta_2-\theta_1)=\dfrac{7-\frac13}{1+7\cdot\frac13}=\dfrac{\frac{20}{3}}{\frac{10}{3}}=2$",
  truth=lambda: simplify(expand_trig(tan(atan(7) - atan(R(1, 3))))), tag='زاوية الميل وظل الفرق بين زاويتين'),
# [d12] E (expected; WB u2-l2 #17-18), template 2026 #6: (cot x - tan x) TIMES sin 2x -> 2 cos 2x, the difference cot - tan over one denominator
# sin x cos x = (1/2) sin 2x cancels against sin 2x (f17q5: 2/(cot 2x + tan 2x) -> sin 4x; published: (cot 3x - tan 3x)/(cot 3x + tan 3x) -> cos 6x;
# f12q6 has 2 cot 2x from another expression); options = the factor 2 (sin x cos x read as sin 2x: cos 2x) x the order cos^2 - sin^2 reversed
# (sign)
Q('f33q6', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'(\cot x-\tan x)\sin 2x', (cot(x) - tan(x))*sin(2*x))),
  [O(r'2\cos 2x', 2*cos(2*x)), O(r'\cos 2x', cos(2*x)), O(r'-2\cos 2x', -2*cos(2*x)), O(r'-\cos 2x', -cos(2*x))],
  r"$\cot x-\tan x=\dfrac{\cos x}{\sin x}-\dfrac{\sin x}{\cos x}=\dfrac{\cos^2x-\sin^2x}{\sin x\cos x}=\dfrac{\cos2x}{\sin x\cos x}$" "\n"
  r"$\dfrac{\cos2x}{\sin x\cos x}\cdot2\sin x\cos x=2\cos2x$",
  truth=(cot(x) - tan(x))*sin(2*x), tag='التبسيط بمتطابقات ضعف الزاوية'),
# [bg2.3-6] BOOK gap (not in papers 1-30): the values of a parameter for which an equation has NO solution, from the discriminant: 3 tan x + k cot x = 6
# -> 3 tan^2 x - 6 tan x + k = 0, no real tan x when 36 - 12k < 0 (published «ليس لها حلّ» only from the ranges of the ratios: f17q7, f21q8);
# book S1 p. 73 ex 31-32; template 2026 #7 (a quadratic in one ratio); options = the inequality sign (the division by -12 not reversed: k < 3)
# x the discriminant 36 - 4k with a = 3 forgotten (k > 9)
IndexQ('f33q7', U2[3], 'medium',
  r"قيم الثابت $k$ التي تجعل المعادلة: $3\tan x+k\cot x=6$ ليس لها حلّ هي:",
  [T(r'$k>3$', Interval.open(3, oo)), T(r'$k<3$', Interval.open(-oo, 3)), T(r'$k>9$', Interval.open(9, oo)), T(r'$k<9$', Interval.open(-oo, 9))],
  r"بالضرب في $\tan x$: $3\tan^2x-6\tan x+k=0$ ، معادلة تربيعية في $\tan x$" "\n"
  r"ليس لها حلّ إذا كان المميِّز سالبًا: $36-12k<0 \Rightarrow k>3$",
  truth=lambda vals: only(vals, lambda I_: I_ == nosol33()), tag='معادلة مثلثية ليس لها حلّ'),
# [e16] E (expected; WB u2-l3 #15), template 2026 #14 (figure): the curves y = sin 2x and y = sin x (f20q8: 2 sin x and tan x; f24q8: cos 2x and sin x with
# a touching point; published: cos x and tan x, sin x and a line): four meetings 0, pi/3, pi, 5 pi/3 in [0, 2 pi), one of them at the ORIGIN (the
# left end of the interval, included) and a fifth at 2 pi (the right end, excluded); options = small integers: 5 (2 pi counted), 3 (the origin
# missed), 2 (only cos x = 1/2, the factor sin x lost)
Q('f33q8', U2[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $y=\sin 2x$ و $y=\sin x$ . عدد حلول المعادلة: $\sin 2x=\sin x$ في الفترة $[0,\,2\pi)$ هو:",
  [O('4', 4), O('5', 5), O('3', 3), O('2', 2)],
  r"الحلول هي الإحداثيات $x$ لنقاط التقاء المنحنيين في الفترة $[0,\,2\pi)$: $x=0,\ \frac{\pi}{3},\ \pi,\ \frac{5\pi}{3}$" "\n"
  r"فعدد الحلول $4$ ، أمّا نقطة الالتقاء عند $x=2\pi$ فليست في الفترة.",
  truth=lambda: len(sols(sin(2*x) - sin(x), 0, 2*pi)), figure=figure('f33q8', fig_sin2x_sin33(), 4.2, 2.8),
  tag='عدد الحلول من التمثيل البياني'),
# ---------------- unit 4
# [11n] 2026 #19: z = a + ib with a sign condition and |z| given -> trig form; earlier uses: f8q21 (2nd quadrant, the imaginary part given), f9q20
# and f13q19 (3rd quadrant), f28q20 (1st quadrant); here the 2nd quadrant with the REAL part given, z = -7 + bi, b > 0, |z| = 14 -> b = 7 sqrt3,
# reference angle pi/3, Arg = 2 pi/3 (review: z = -5 + bi, |z| = 10 at first, f28q20's numbers a + 5i, |z| = 10 and its computation
# 25 + u^2 = 100; now -7 + bi, |z| = 14, b = 7 sqrt3); options = sign of the angle (b > 0 ignored) x reference angle pi/3 vs pi/6 (Re and
# Im swapped), as the model
Q('f33q19', U4[1], 'medium',
  r"إذا كان: $z=-7+bi$ ، حيث $b>0$ ، وكان $|z|=14$ ، فإنّ الصورة المثلثية للعدد $z$ هي:",
  [O(trig('14', r'\frac{2\pi}{3}'), pol(14, 2*P/3)), O(trig('14', r'-\frac{2\pi}{3}'), pol(14, -2*P/3)),
   O(trig('14', r'\frac{5\pi}{6}'), pol(14, 5*P/6)), O(trig('14', r'-\frac{5\pi}{6}'), pol(14, -5*P/6))],
  r"$49+b^2=196 \Rightarrow b^2=147 \Rightarrow b=7\sqrt3$ (لأنّ $b>0$) ، فالعدد $-7+7\sqrt3\,i$ في الربع الثاني" "\n"
  r"زاوية الإسناد: $\tan\alpha=\dfrac{7\sqrt3}{7}=\sqrt3 \Rightarrow \alpha=\frac{\pi}{3}$ ، و $\text{Arg}(z)=\pi-\frac{\pi}{3}=\frac{2\pi}{3}$",
  truth=lambda: -7 + I*[b_ for b_ in solve(49 + Y**2 - 196, Y) if b_ > 0][0], tag='الصورة المثلثية بشروط', lead=NOTE_I(19, 25)),
# [11o] 2026 #24: smaller angle between two numbers; earlier uses: f1q21 (I-III), f6q20 (II-I), f7q20 (IV-I), f13q20 (I-II), f29q20 (III-IV); here ONE
# number on an axis, the purely imaginary z1 = 2i (Arg pi/2, read without a reference angle), with z2 = sqrt3 - 3i in the 4th quadrant
# (Arg -pi/3): pi/2 - (-pi/3) = 5 pi/6, below pi; options = the sizes subtracted (pi/6), the reference angle of z2 taken pi/6 (2 pi/3), |Arg z2|
# alone (pi/3)
Q('f33q20', U4[1], 'medium',
  r"إذا كان: $z_1=2i$ ، $z_2=\sqrt{3}-3i$ ، فإنّ قياس الزاوية الصغرى المحصورة بين $z_1$ و $z_2$ هو:",
  [O(r'\frac{5\pi}{6}', 5*P/6), O(r'\frac{\pi}{6}', P/6), O(r'\frac{2\pi}{3}', 2*P/3), O(r'\frac{\pi}{3}', P/3)],
  r"$\text{Arg}(z_1)=\frac{\pi}{2}$ (على الجزء الموجب من المحور التخيلي) ، و $z_2$ في الربع الرابع: $\text{Arg}(z_2)=-\frac{\pi}{3}$" "\n"
  r"الزاوية الصغرى: $\frac{\pi}{2}-\left(-\frac{\pi}{3}\right)=\frac{5\pi}{6}$ (أقلّ من $\pi$)",
  truth=smaller_angle(2*I, sqrt(3) - 3*I), tag='الزاوية بين عددين مركبين'),
# [12F] 2026 #20-21: shared stem z = 1 + 3i, w = 2 - i; this item asks 2 conj(z) - iw (a conjugate with a real coefficient minus i times w; published:
# conj(z) + iw, 3z - 2iw, z - i conj(w), conj(z) - 2w); options = real part (i^2 = -1 vs +1 in iw: 1 vs 3) x imaginary part (the conjugate taken or not:
# -8 vs 4), as the model 2026 #20
Q('f33q21', U4[2], 'easy',
  r"ناتج $2\bar{z}-iw$ هو:",
  [O('1-8i', 1 - 8*I), O('3-8i', 3 - 8*I), O('1+4i', 1 + 4*I), O('3+4i', 3 + 4*I)],
  r"$2\bar z=2(1-3i)=2-6i$ ، $iw=i(2-i)=2i-i^2=1+2i$" "\n" r"$2\bar z-iw=(2-6i)-(1+2i)=1-8i$",
  truth=expand(2*conjugate(Z33) - I*W33), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=1+3i$ ، $w=2-i$", 21, 22)),
# [12F] 2026 #20-21: shared stem z = 1 + 3i, w = 2 - i; this item asks (z + w)^2, the SQUARE OF THE SUM (published: (z - w)^2, (z + conj(w))^2, z^2 - w^2);
# options = i^2 = -1 vs +1 in the square (5 vs 13) x the square of the sum taken as the sum of the squares z^2 + w^2 (-5 + 2i)
Q('f33q22', U4[2], 'medium',
  r"ناتج $(z+w)^{2}$ بالصورة القياسية هو:",
  [O('5+12i', 5 + 12*I), O('13+12i', 13 + 12*I), O('-5+2i', -5 + 2*I), O('15+2i', 15 + 2*I)],
  r"$z+w=(1+3i)+(2-i)=3+2i$" "\n" r"$(z+w)^2=(3+2i)^2=9+12i+4i^2=9+12i-4=5+12i$",
  truth=expand((Z33 + W33)**2), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [bg4.2-2] BOOK gap (not in papers 1-30): a PRODUCT in trig form whose sum of arguments leaves (-pi, pi], 3 pi/4 + 2 pi/3 = 17 pi/12, so 2 pi is
# subtracted to get the principal argument -7 pi/12 (12b1 uses f2q23, f17q24, f24q22, f28q24 stay inside (-pi, pi]); book S1 p. 171 Ex 4 and p. 178
# ex 10; template 2023 #22 (z1 z2 given in trig form): Arg(zw); options = not reduced (17 pi/12), reduced the wrong way (2 pi - 17 pi/12 = 7 pi/12),
# the arguments subtracted as for a quotient (pi/12)
Q('f33q23', U4[2], 'medium',
  r"إذا كان: $z=4\left(\cos\frac{3\pi}{4}+i\sin\frac{3\pi}{4}\right)$ ، $w=2\left(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3}\right)$ ، فإنّ $\text{Arg}(zw)$ هي:",
  [O(r'-\frac{7\pi}{12}', -7*P/12), O(r'\frac{17\pi}{12}', 17*P/12), O(r'\frac{7\pi}{12}', 7*P/12), O(r'\frac{\pi}{12}', P/12)],
  r"عند الضرب تُجمع السعات: $\frac{3\pi}{4}+\frac{2\pi}{3}=\frac{9\pi+8\pi}{12}=\frac{17\pi}{12}$ ، وهي أكبر من $\pi$" "\n"
  r"نطرح $2\pi$: $\frac{17\pi}{12}-\frac{24\pi}{12}=-\frac{7\pi}{12}$ ، إذن $\text{Arg}(zw)=-\frac{7\pi}{12}$",
  truth=lambda: arg(expand(pol(4, 3*pi/4)*pol(2, 2*pi/3))), tag='الضرب والقسمة بالصورة المثلثية'),
# [12g] 2025 #23: square in the plane from two adjacent vertices (figure) -> a product of the other two vertices; here the given vertices are z1 and z2
# (the side z1 -> z2, the model and f9q24 give z2 and z3), both off the axes, and the unknown z4 lands on the imaginary axis; the value asked is z3 z4
# (f9q24: z1 z4, z3 given on the imaginary axis; f13q23: z1 + z4, labelled clockwise); options = the turn +i (as drawn, counterclockwise) or -i
# (the square on the other side of z1 z2: 8 - 12i) x i^2 = -1 or +1 in the product
Q('f33q24', U4[2], 'medium',
  r"يظهر في المستوى المركّب الآتي مربّع رؤوسه الأعداد المركّبة $z_1,\ z_2,\ z_3,\ z_4$. إذا علمت أنّ: $z_1=1+i$ ، و $z_2=4+2i$ ، فإنّ ناتج $z_3z_4$ هو:",
  [O('-20+12i', -20 + 12*I), O('20+12i', 20 + 12*I), O('8-12i', 8 - 12*I), O('12-12i', 12 - 12*I)],
  r"$z_2-z_1=3+i$ ، والضلع التالي عمودي عليه وبطوله (دوران بزاوية $\frac{\pi}{2}$ عكس عقارب الساعة): $z_3-z_2=i(3+i)=-1+3i$" "\n"
  r"$z_3=(4+2i)+(-1+3i)=3+5i$ ، $z_4=z_1+(z_3-z_2)=4i$ ، و $z_3z_4=(3+5i)(4i)=12i+20i^2=-20+12i$",
  truth=lambda: (lambda zs: expand(zs[3]*zs[4]))(square33()),
  figure=figure('f33q24', fig_square33(), 3.2, 3.2), tag='تمثيل العمليات في المستوى المركب'),
# [bg4.3-1] BOOK gap (not in papers 1-30): the numbers on BOTH a circle and a perpendicular bisector: |z - 4 + 2i| = |z - 2 + 4i| is the line y = -x,
# |z - 3| = 3 the circle (x - 3)^2 + y^2 = 9 -> 2x^2 - 6x = 0 -> z = 0, 3 - 3i (f17q25: circle and ray; the unit bank u4e1q12 another pair); book S1
# p. 190 ex 22; template 2025s #25 (two values from a locus condition, a list of pairs); options = the line through the two points (y = x - 6: 6 and
# 3 - 3i), the centre sign (|z + 3| = 3: 0 and -3 + 3i), the root x = 0 lost by dividing by x (3 - 3i alone)
Q('f33q25', U4[3], 'medium',
  r"الأعداد المركّبة التي تُحقّق المعادلتين: $|z-4+2i|=|z-2+4i|$ و $|z-3|=3$ معًا هي:",
  [O(st('0', '3-3i', var='z'), S_(0, 3 - 3*I), 'set'), O(st('6', '3-3i', var='z'), S_(6, 3 - 3*I), 'set'),
   O(st('0', '-3+3i', var='z'), S_(0, -3 + 3*I), 'set'), O(st('3-3i', var='z'), S_(3 - 3*I), 'set')],
  r"المحل الأول العمودي المنصِّف للقطعة الواصلة بين $(4,-2)$ و $(2,-4)$: بالتربيع والتبسيط $y=-x$" "\n"
  r"بالتعويض في $(x-3)^2+y^2=9$: $2x^2-6x=0 \Rightarrow x=0$ أو $x=3$ ، إذن $z=0$ و $z=3-3i$",
  truth=lambda: FiniteSet(*[s_[X] + I*s_[Y] for s_ in solve([(X - 4)**2 + (Y + 2)**2 - (X - 2)**2 - (Y + 4)**2, (X - 3)**2 + Y**2 - 9], [X, Y], dict=True)]),
  tag='تقاطع محلين هندسيين'),
]
