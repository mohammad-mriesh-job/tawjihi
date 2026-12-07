"""Full-year mock paper 22, items 1-8 and 19-25 (units 1, 2, 4); imported by mock_fy.py. The comment above each item starts with
its [code] (or [n22-<item>] for an idea no item of papers 1-20 uses) and names its model: 2026 = the 2008-generation paper
(items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary); E = expected (a 2008-book skill the
ministry has not asked yet), written with a ministry template and no harder than the ministry items of its lesson."""
import cmath
import math
import numpy as np
from sympy import FiniteSet, symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F22Q2 = x**4 - 3*x**3 + k*x + 5                  # f22q2: f(x), the unknown k in the x term
SA22, SB22, SC22 = symbols('A B C')              # f22q3: the constants of the decomposition
N22Q3 = x**2 + 12*x + 18                        # f22q3: numerator over x(x + 3)^2
Z22, W22 = 5 + 2*I, -2 + 2*I                     # f22q22-q23: the shared stem
C22_25, R22_25 = 4j, 2.0                         # f22q25: the circle |z - 4i| = 2 (drawn, not written)


def one_sol22(expr, lo, hi):
    """the single solution of expr = 0 on the closed interval [lo, hi] (f22q8)."""
    s_ = sols(expr, lo, hi, closed_hi=True)
    assert len(s_) == 1, s_
    return list(s_)[0]


def max_arg22():
    """f22q25: the greatest principal argument on the circle |z - 4i| = 2, found by sampling the circle, checked against
    Arg(centre) + asin(r/|c|)."""
    v_ = max(cmath.phase(C22_25 + R22_25*cmath.exp(2j*math.pi*j_/40000)) for j_ in range(40000))
    tr_ = atan2(4, 0) + asin(R(2, 4))
    assert abs(v_ - float(tr_)) < 1e-6
    return tr_


def z_conj22():
    """f22q24: z = X + iY solved from z + conj z = 8 and z - conj z = -6i (real and imaginary parts of both equations)."""
    zz_ = X + Y*I
    e1_, e2_ = expand(zz_ + conjugate(zz_) - 8), expand(zz_ - conjugate(zz_) + 6*I)
    s_ = solve([re(e1_), im(e1_), re(e2_), im(e2_)], [X, Y], dict=True)
    assert len(s_) == 1
    return s_[0][X] + s_[0][Y]*I


def fig_circle22():
    """the circle |z - 4i| = 2 on a numbered grid, its centre dotted (f22q25); no tangent line is drawn."""
    def draw(fig, ax):
        axes_style(ax, (-4.5, 4.5), (-1.5, 7.5), xlabel=r'\mathrm{Re}', ylabel=r'\mathrm{Im}', grid=True)
        ax.set_aspect('equal')
        ax.set_xticks([-4, -3, -2, -1, 1, 2, 3, 4]); ax.set_yticks([-1, 1, 2, 3, 4, 5, 6, 7])
        ax.tick_params(labelsize=8)
        ts_ = np.linspace(0, 2*np.pi, 300)
        ax.plot(C22_25.real + R22_25*np.cos(ts_), C22_25.imag + R22_25*np.sin(ts_), color=LINE, lw=2)
        ax.plot(0, 4, 'o', color=LINE, ms=4)
    return draw


A22_1 = [
# ---------------- unit 1
# [a2] 2026 #1: the given root is a fraction and the equation is not set to zero; here the root 2/3 (the zero of 3x - 2, a numerator 2, so the
# synthetic division multiplies by 2/3) with the leading coefficient 3, 3x^3 + 8 = 11x^2 + 6x, the other roots 4 and -1 (published: the model's zero
# of 3x + 1 with the roots 1, -5; f6q1 the zero of 2x - 1 with 3, -5); options = sign of each root (the model's grid)
Q('f22q1', U1[1], 'medium',
  F(r"إذا كان $x=\frac{2}{3}$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ لها حلَّين آخرين هما:", (r'3x^{3}+8', 3*x**3+8), (r'11x^{2}+6x', 11*x**2+6*x)),
  [O(r'x=4,\ x=-1', S_(4, -1), 'set'), O(r'x=-4,\ x=1', S_(-4, 1), 'set'),
   O(r'x=4,\ x=1', S_(4, 1), 'set'), O(r'x=-4,\ x=-1', S_(-4, -1), 'set')],
  r"نكتب المعادلة: $3x^3-11x^2-6x+8=0$ ، وبالقسمة التركيبية على $x=\frac23$: $3,\ -11,\ -6,\ 8 \to 3,\ -9,\ -12,\ 0$" "\n"
  r"$3x^2-9x-12=0 \Rightarrow x^2-3x-4=0 \Rightarrow (x-4)(x+1)=0 \Rightarrow x=4,\ x=-1$",
  truth=lambda: other_roots(3*x**3-11*x**2-6*x+8, R(2, 3)), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [c4] 2026 #3: a relation between the remainders, the remainder on (x - 2) is 3 MORE than the remainder on (x + 1) (the published use f8q2:
# TWICE the remainder), a quartic with the unknown k in the x term; options = list of small integers, each a real slip: the relation reversed
# (the 3 added to the other remainder: 3), the zero of (x + 1) taken as 1 (9), the 3 ignored as if the remainders were equal (4)
Q('f22q2', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-2)$ يزيد بمقدار $3$ على باقي قسمته على $(x+1)$ ، فإنّ قيمة الثابت $k$ هي:",
    (r'x^{4}-3x^{3}+kx+5', F22Q2)),
  [O('5', 5), O('3', 3), O('9', 9), O('4', 4)],
  r"$f(2)=16-24+2k+5=2k-3$ ، $f(-1)=1+3-k+5=9-k$" "\n"
  r"$f(2)=f(-1)+3 \Rightarrow 2k-3=12-k \Rightarrow 3k=15 \Rightarrow k=5$",
  truth=lambda: solve(rem(F22Q2, 2) - rem(F22Q2, -1) - 3, k)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [p8] E (expected; WB u1-l2 #2), template 2026 #2: the x(x - c)^2 type (published: the decompositions of x(x - 2)^2 and x(x - 3)^2 (f3q3), the
# constant C of the squared term over x(x + 1)^2); here the other question on the same object, the constant B of the middle term, over x(x + 3)^2:
# A from x = 0, then B from the x^2 terms (A + B = 1); options = 2x2 grid: (0 + 3)^2 = 9 or the square forgotten (A = 18/3 = 6) x the sign slip
# when moving A (B = 1 + A = 3, which is also C: the B-C swap)
Q('f22q3', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x}+\dfrac{B}{x+3}+\dfrac{C}{(x+3)^{2}}$ ، فإنّ قيمة الثابت $B$ هي:", (r'\frac{x^{2}+12x+18}{x(x+3)^{2}}', N22Q3/(x*(x+3)**2))),
  [O('-1', -1), O('3', 3), O('-5', -5), O('7', 7)],
  r"$x^2+12x+18=A(x+3)^2+Bx(x+3)+Cx$ ، وعند $x=0$: $18=9A \Rightarrow A=2$" "\n"
  r"معامل $x^2$: $1=A+B \Rightarrow B=1-2=-1$",
  truth=lambda: solve(Poly(N22Q3 - SA22*(x + 3)**2 - SB22*x*(x + 3) - SC22*x, x).all_coeffs(), [SA22, SB22, SC22])[SB22],
  tag='تجزئة: عامل خطي مكرر'),
# ---------------- unit 2
# [n22-4] NEW (not in papers 1-10; another form in f20q5): the third angle of a triangle, cos C = cos(pi - (A + B)) = -cos(A + B) from sin A = 7/25 and cos B = 5/13
# with A, B acute (an obtuse C: the answer is negative); source: 2008 book u2-l1 (the sum formula with the related angle pi - theta); template
# 2026 #4 (a ratio from given ratios, options a sign grid); options = the minus of cos(pi - theta) kept or lost x the sign inside cos(A + B)
# (cos A cos B + sin A sin B: 204/325)
Q('f22q4', U2[1], 'medium',
  r"إذا كانت $A$ و $B$ و $C$ قياسات زوايا مثلث، وكان: $\sin A=\frac{7}{25}$ ، $\cos B=\frac{5}{13}$ ، حيث $A$ و $B$ زاويتان حادّتان، فإنّ قيمة $\cos C$ هي:",
  [O(r'-\frac{36}{325}', -R(36, 325)), O(r'\frac{36}{325}', R(36, 325)), O(r'-\frac{204}{325}', -R(204, 325)), O(r'\frac{204}{325}', R(204, 325))],
  r"$\cos A=\frac{24}{25}$ ، $\sin B=\frac{12}{13}$ ، و $C=\pi-(A+B)$ ، فإنّ $\cos C=-\cos(A+B)$" "\n"
  r"$\cos C=-\left(\cos A\cos B-\sin A\sin B\right)=-\left(\frac{120}{325}-\frac{84}{325}\right)=-\frac{36}{325}$",
  truth=cos(pi - asin(R(7, 25)) - acos(R(5, 13))), tag='المجموع والفرق بمعلومية نسب في أرباع مختلفة'),
# [n22-5] NEW (not in papers 1-10; another form in f12q6): sin 3x/sin x - cos 3x/cos x = 2: one fraction, the numerator sin 3x cos x - cos 3x sin x = sin(3x - x) by the
# difference formula, then sin 2x = 2 sin x cos x cancels the denominator; source: old-curriculum identity exercise (sin 3x / sin x, semester-2
# ANALYSIS section 10 source 3, here as an identity before any integral); template 2026 #5 (simplest form); options = +-k: the sign of the
# difference (sin(x - 3x)) x the 2 of the double angle lost (sin 2x read as sin x cos x)
Q('f22q5', U2[2], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{\sin 3x}{\sin x}-\frac{\cos 3x}{\cos x}', sin(3*x)/sin(x) - cos(3*x)/cos(x))),
  [O('2', 2), O('-2', -2), O('1', 1), O('-1', -1)],
  r"$\dfrac{\sin3x\cos x-\cos3x\sin x}{\sin x\cos x}=\dfrac{\sin(3x-x)}{\sin x\cos x}=\dfrac{\sin2x}{\sin x\cos x}$" "\n"
  r"$\dfrac{2\sin x\cos x}{\sin x\cos x}=2$",
  truth=lambda: simplify(expand_trig(sin(3*x)/sin(x) - cos(3*x)/cos(x))), tag='التبسيط بمتطابقات ضعف الزاوية'),
# [d11] E (expected; WB u2-l2 #15-16), template 2026 #5: cos^4 theta - sin^4 theta = cos 2 theta asked as an EXACT VALUE at theta = 5 pi/12
# (published: cos^4 2x - sin^4 2x written as cos 4x, f18q6; cos^4 3x - sin^4 3x, u2e5); options = sign (cos^2 - sin^2 read as -cos 2 theta)
# x cos vs sin of 5 pi/6
Q('f22q6', U2[2], 'medium',
  r"قيمة المقدار: $\cos^{4}\frac{5\pi}{12}-\sin^{4}\frac{5\pi}{12}$ هي:",
  [O(r'-\frac{\sqrt{3}}{2}', -sqrt(3)/2), O(r'\frac{\sqrt{3}}{2}', sqrt(3)/2), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{2}', -R(1, 2))],
  r"$\cos^4\theta-\sin^4\theta=(\cos^2\theta-\sin^2\theta)(\cos^2\theta+\sin^2\theta)=\cos2\theta$" "\n"
  r"$\theta=\frac{5\pi}{12} \Rightarrow \cos\frac{5\pi}{6}=-\frac{\sqrt3}{2}$",
  truth=cos(5*pi/12)**4 - sin(5*pi/12)**4, tag='قيم دقيقة بمتطابقات ضعف الزاوية'),
# [e3] E (expected; WB u2-l3 #3: (1 + cot^2 x)/cot^2 x = 2), template 2026 #8: a Pythagorean identity inside a quotient that collapses to one
# reciprocal function (published: (1 + tan^2 x)/tan^2 x = 4/3 and (csc^2 x - 1)/cos^2 x = 4 (f14q7), both squares with four solutions); here the
# FIRST power, (sec^2 x - 1)/(sin x tan x) = tan x/sin x = sec x = -2, one sign and two solutions; options = sec vs csc (cos x or sin x = -1/2)
# x the sign (cos x = -1/2 or 1/2)
Q('f22q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-2$ في الفترة $[0,\,2\pi)$ هي:", (r'\frac{\sec^{2}x-1}{\sin x\tan x}', (sec(x)**2-1)/(sin(x)*tan(x)))),
  [O(r'\frac{2\pi}{3},\ \frac{4\pi}{3}', S_(2*pi/3, 4*pi/3), 'set'), O(r'\frac{\pi}{3},\ \frac{5\pi}{3}', S_(pi/3, 5*pi/3), 'set'),
   O(r'\frac{7\pi}{6},\ \frac{11\pi}{6}', S_(7*pi/6, 11*pi/6), 'set'), O(r'\frac{\pi}{6},\ \frac{5\pi}{6}', S_(pi/6, 5*pi/6), 'set')],
  r"$\sec^2x-1=\tan^2x$ ، و $\dfrac{\tan^2x}{\sin x\tan x}=\dfrac{\tan x}{\sin x}=\dfrac{\sin x}{\cos x}\cdot\dfrac{1}{\sin x}=\dfrac{1}{\cos x}=\sec x$" "\n"
  r"$\sec x=-2 \Rightarrow \cos x=-\frac12$ في الربعين الثاني والثالث: $x=\frac{2\pi}{3},\ \frac{4\pi}{3}$",
  truth=lambda: sols((sec(x)**2 - 1)/(sin(x)*tan(x)) + 2, 0, 2*pi), tag='معادلة فيها مقلوب نسبة'),
# [e1] 2026 #7: a quadratic in cos x with a rejected root and a single answer, here hidden behind sin^2 x (one Pythagorean substitution first:
# 2 sin^2 x + 3 cos x = 0 -> (2 cos x + 1)(cos x - 2) = 0, cos x = 2 rejected) on [0, pi] (published: factored or monic quadratics in cos, sin
# and tan; f6q7: (2 cos x - 1)(cos x - 2) = 0 on [0, pi] -> pi/3); options = sign of cos x (pi/3) x the other angle of the same cosine,
# outside [0, pi] (4 pi/3, 5 pi/3)
Q('f22q8', U2[3], 'medium',
  r"حلّ المعادلة: $2\sin^{2}x+3\cos x=0$ في الفترة $[0,\,\pi]$ هو:",
  [O(r'\frac{2\pi}{3}', 2*pi/3), O(r'\frac{\pi}{3}', pi/3), O(r'\frac{4\pi}{3}', 4*pi/3), O(r'\frac{5\pi}{3}', 5*pi/3)],
  r"$2(1-\cos^2x)+3\cos x=0 \Rightarrow 2\cos^2x-3\cos x-2=0 \Rightarrow (2\cos x+1)(\cos x-2)=0$" "\n"
  r"$\cos x=2$ مرفوض، و $\cos x=-\frac12$ في الفترة $[0,\,\pi]$ يعطي $x=\frac{2\pi}{3}$ فقط",
  truth=lambda: one_sol22(2*sin(x)**2 + 3*cos(x), 0, pi), tag='معادلة تربيعية بعد استعمال متطابقة فيثاغورس'),
# ---------------- unit 4
# [l1a] E (expected; WB u4-l1 #1-6), template 2023 #18 (the root of a negative number in terms of i): the DIFFERENCE of two roots of negatives,
# sqrt(-75) - sqrt(-27) = 5 sqrt3 i - 3 sqrt3 i (published: one root with a coefficient, 2 sqrt(-45) in f17q19, sqrt(-50/9); roots times i^n in
# 11a); options = each root simplified first vs the numbers subtracted under one root (sqrt(-48) = 4 sqrt3 i) x the factor i kept or lost
Q('f22q19', U4[1], 'easy',
  r"قيمة المقدار: $\sqrt{-75}-\sqrt{-27}$ في أبسط صورة هي:",
  [O(r'2\sqrt{3}i', 2*sqrt(3)*I), O(r'4\sqrt{3}i', 4*sqrt(3)*I), O(r'2\sqrt{3}', 2*sqrt(3)), O(r'4\sqrt{3}', 4*sqrt(3))],
  r"$\sqrt{-75}=\sqrt{75}\cdot\sqrt{-1}=5\sqrt3\,i$ ، $\sqrt{-27}=\sqrt{27}\cdot\sqrt{-1}=3\sqrt3\,i$" "\n"
  r"$5\sqrt3\,i-3\sqrt3\,i=2\sqrt3\,i$",
  truth=sqrt(-75) - sqrt(-27), tag='قوى i', lead=NOTE_I(19, 25)),
# [11k] 2025s #18: |z^2| for z = a - bi; here BOTH parts surds, z = sqrt7 - sqrt2 i (z^2 = 5 - 2 sqrt14 i; published: 5 - 2i, 4 - 3i, 4 - i, all
# integers, and 3 - sqrt7 i behind the unit bank's |z| item u4e7q3); options = the model's list: |z| (3), Re(z^2) (5), the square root of |z^2|
# forgotten (81)
Q('f22q20', U4[1], 'easy',
  F(r"إذا كان: $z=«0»$ ، فإنّ $|z^{2}|$ هو:", (r'\sqrt{7}-\sqrt{2}\,i', sqrt(7)-sqrt(2)*I)),
  [O('9', 9), O('3', 3), O('5', 5), O('81', 81)],
  r"$z^2=7-2\sqrt{14}\,i+2i^2=5-2\sqrt{14}\,i$" "\n" r"$|z^2|=\sqrt{5^2+(2\sqrt{14})^2}=\sqrt{25+56}=\sqrt{81}=9$ (أو $|z|^2=7+2=9$)",
  truth=Abs(expand((sqrt(7)-sqrt(2)*I)**2)), tag='مقياس قوة عدد مركب'),
# [n22-21] NEW (not in papers 1-10; another form in f11q19): Arg(-conj z) from Arg z = 2 pi/3: the conjugate reflects z in the real axis (-2 pi/3) and the minus turns
# it through pi (pi/3), together the reflection in the imaginary axis; source: 2008 book u4-l1 (conj z and -z in the Argand plane); template
# 2024 #20 (the Arg of a related number from Arg z = alpha; published: Arg(b + ai), f10q20, f15q20) and 2025s #20 (Arg(conj z));
# options = the conjugate applied or not x the minus applied or not
Q('f22q21', U4[1], 'medium',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $\text{Arg}(z)=\frac{2\pi}{3}$ ، فإنّ $\text{Arg}(-\bar{z})$ هي:",
  [O(r'\frac{\pi}{3}', P/3), O(r'-\frac{2\pi}{3}', -2*P/3), O(r'-\frac{\pi}{3}', -P/3), O(r'\frac{2\pi}{3}', 2*P/3)],
  r"$\text{Arg}(\bar z)=-\frac{2\pi}{3}$ (انعكاس في المحور الحقيقي)" "\n"
  r"$-\bar z$ يدور $\bar z$ بزاوية $\pi$: $-\frac{2\pi}{3}+\pi=\frac{\pi}{3}$ ، وهي في الفترة $(-\pi,\,\pi]$",
  truth=arg(-conjugate(pol(3, 2*pi/3))), tag='السعة الرئيسة'),
# [12F] 2026 #21 (the product zw): first item of the shared stem, the IMAGINARY PART of zw (a new form: one part of the product, a real number;
# papers 1-20 ask whole numbers in standard form); options = Im(zw) vs Im z x Im w (the parts multiplied separately) x a real number vs
# the part written with i
Q('f22q22', U4[2], 'easy',
  r"الجزء التخيلي للعدد $zw$ هو:",
  [O('6', 6), O('6i', 6*I), O('4', 4), O('4i', 4*I)],
  r"$zw=(5+2i)(-2+2i)=-10+10i-4i+4i^2=-14+6i$" "\n" r"الجزء التخيلي هو معامل $i$: $6$ (عدد حقيقي)",
  truth=im(expand(Z22*W22)), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=5+2i$ ، $w=-2+2i$", 22, 23)),
# [12F] 2025 #22 (1/z + w/|z|^2) / 2026r #21 (a quotient in standard form): second item of the shared stem, the multiplicative inverse
# 1/(z + w) = conj/|.|^2 with z + w = 3 + 4i (shared form Im(zw) ; 1/(z + w), new); options = multiplied by the conjugate vs by the number
# itself x |z + w|^2 = 25 vs |z + w| = 5
Q('f22q23', U4[2], 'medium',
  r"ناتج $\dfrac{1}{z+w}$ بالصورة القياسية هو:",
  [O(r'\frac{3}{25}-\frac{4}{25}i', R(3, 25) - R(4, 25)*I), O(r'\frac{3}{25}+\frac{4}{25}i', R(3, 25) + R(4, 25)*I),
   O(r'\frac{3}{5}-\frac{4}{5}i', R(3, 5) - R(4, 5)*I), O(r'\frac{3}{5}+\frac{4}{5}i', R(3, 5) + R(4, 5)*I)],
  r"$z+w=3+4i$" "\n" r"$\dfrac{1}{3+4i}\cdot\dfrac{3-4i}{3-4i}=\dfrac{3-4i}{9+16}=\dfrac{3}{25}-\dfrac{4}{25}i$",
  truth=expand(1/(Z22 + W22)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [n22-24] NEW (not in papers 1-10; another form in f20q24): z from the two values z + conj z = 2 Re z = 8 and z - conj z = 2i Im z = -6i (published equations mix z and
# conj z in ONE equation, z -+ k conj z = a + bi, 12e); source: 2008 book u4-l2 (properties of the conjugate); template 2025 #19 (an equation
# in z and conj z -> z); options = halved or not x the sign of b (z - conj z read as -2bi)
Q('f22q24', U4[2], 'easy',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $z+\bar{z}=8$ ، $z-\bar{z}=-6i$ ، فإنّ $z$ هو:",
  [O('4-3i', 4 - 3*I), O('4+3i', 4 + 3*I), O('8-6i', 8 - 6*I), O('8+6i', 8 + 6*I)],
  r"$z=a+bi \Rightarrow z+\bar z=2a=8 \Rightarrow a=4$" "\n" r"$z-\bar z=2bi=-6i \Rightarrow b=-3$ ، إذن $z=4-3i$",
  truth=z_conj22, tag='معادلة فيها العدد ومرافقه'),
# [13a] 2023 #24: greatest Arg on |z - c| = r with |c| = 2r, here DRAWN (the circle is read from the figure; the model writes the equation) and
# centred ON the imaginary axis, c = 4i, r = 2 (published centres (-sqrt3, 1), (2, 2 sqrt3), (sqrt3, 1); f4q25: (-3, 3 sqrt3)); options =
# multiples of pi/6 as f4q25 (the half-angle pi/3 taken from cos, the Arg of the centre, the least value)
Q('f22q25', U4[3], 'hard',
  r"يُبيّن الشكل الآتي المحل الهندسي للأعداد المركّبة $z$ في المستوى المركّب. ما القيمة العظمى لـ $\text{Arg}(z)$ للأعداد $z$ الواقعة على هذا المحل؟",
  [O(r'\frac{2\pi}{3}', 2*P/3), O(r'\frac{5\pi}{6}', 5*P/6), O(r'\frac{\pi}{2}', P/2), O(r'\frac{\pi}{3}', P/3)],
  r"المحل دائرة مركزها $(0,\,4)$ أي $4i$ ، ونصف قطرها $2$: $|z-4i|=2$ ، وسعة المركز $\frac{\pi}{2}$" "\n"
  r"المماس من الأصل يصنع مع الخط الواصل إلى المركز زاوية $\alpha$: $\sin\alpha=\frac24=\frac12 \Rightarrow \alpha=\frac{\pi}{6}$ ، فالعظمى $\frac{\pi}{2}+\frac{\pi}{6}=\frac{2\pi}{3}$",
  truth=max_arg22, figure=figure('f22q25', fig_circle22(), 3.0, 3.4), tag='القيمة العظمى للسعة على محل هندسي'),
]
