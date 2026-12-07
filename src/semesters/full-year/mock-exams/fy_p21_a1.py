"""Full-year mock paper 21, items 1-8 and 19-25 (units 1, 2, 4); imported by mock_fy.py. The comment above each item starts with
its [code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
import cmath
import math
from sympy import Function, Interval, apart, symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
Q21 = Function('q')                                        # f21q1: the unknown quotient q(x)
K21 = symbols('k')                                         # f21q2, f21q22: the unknown constant k
F21Q2 = x**3 - K21*x + 6                                   # f21q2: the first polynomial
G21Q2 = K21*x**2 + 3*x - 4                                 # f21q2: the second polynomial, the same divisor (x - 2)
N21Q3 = 5*x**2 + 7*x + 4                                   # f21q3: numerator; denominator (x + 3)(x^2 + 5) written expanded
D21Q3 = x**3 + 3*x**2 + 5*x + 15
EQ21_8 = [3*sec(x) - 2, 2*csc(x) + 3, 4*cos(x) + 3, 2*tan(x) - 5]   # f21q8: the four equations (= 0)
P21 = symbols('p', real=True)                              # f21q20: the real unknown p
Z21, W21 = 3 - 2*I, -1 + 4*I                               # f21q21-22: the shared stem
C21_25 = -1 + 1j                                           # f21q25: centre of the annular sector
R21_25 = both(outside(C21_25, 1, strict=True), disk(C21_25, 3), sector(C21_25, -math.pi/4, math.pi/2))
PR21_25 = [('arc', C21_25, 1, True, (-math.pi/4, math.pi/2)), ('arc', C21_25, 3, False, (-math.pi/4, math.pi/2)),
           ('seg', C21_25 + cmath.exp(-1j*math.pi/4), C21_25 + 3*cmath.exp(-1j*math.pi/4), False),
           ('seg', C21_25 + 1j, C21_25 + 3j, False)]


def no_sol21(e_):
    """f21q8: True when the equation e_ = 0 has no solution in [0, 2 pi) (sec, csc written through cos, sin for sampling)."""
    return len(sols(e_.rewrite(cos).rewrite(sin) if e_.has(csc) else e_.rewrite(cos), 0, 2*pi)) == 0


def ann21(c_, inner_strict, outer_strict):
    """f21q25: the annulus about c_ cut by the wedge -pi/4 <= Arg(z - c_) <= pi/2 from the same centre."""
    return both(outside(c_, 1, strict=inner_strict), disk(c_, 3, strict=outer_strict), sector(c_, -math.pi/4, math.pi/2))


def fig_ann21():
    """f21q25: the shaded annular sector (inner arc dashed, outer arc and both radial edges solid), centre marked by a dot."""
    base_ = fig_region2(R21_25, PR21_25, 5)

    def draw(fig, ax):
        base_(fig, ax)
        ax.plot(C21_25.real, C21_25.imag, 'o', color='#333333', ms=3.5, zorder=6)
    return draw


PT21_19 = {'A': -2 + 2*I, 'B': 2 + 2*I, 'C': -2 - 2*I, 'D': 2 - 2*I}    # f21q19: the labelled points (C is the answer)


def fig_pts21(pts, lim):
    """f21q19: labelled points marked x on a numbered grid (WB u4-l1 #24 style); pts: {name: value}."""
    def draw(fig, ax):
        complex_axes(ax, lim)
        for nm, p_ in pts.items():
            p_ = complex(p_)
            ax.plot(p_.real, p_.imag, 'x', color='#d04a1a', ms=8, mew=1.6, zorder=5)
            ax.text(p_.real + 0.2, p_.imag + 0.22, f'${nm}$', fontsize=12, color='#d04a1a')
    return draw


A21_1 = [
# ---------------- unit 1
# [b6] E (expected: the remainder from the division-algorithm form), template 2026 #3: f(x) = (x^2 - 16) q(x) + 5x - 3 with q(x) NOT given, a QUADRATIC divisor
# and a linear remainder -> the remainder on (x + 4): the zero -4 of the factor kills the unknown term (published use f4q2: (x + 2)(a given quadratic) + 7 -> f(3));
# options = sign x magnitude, as the model (x = 4 substituted: 17; the constant's sign lost: -17; both: 23)
Q('f21q1', U1[1], 'easy',
  r"إذا كان: $f(x)=(x^{2}-16)\,q(x)+5x-3$ ، حيث $q(x)$ اقتران كثير حدود، فإنّ باقي قسمة $f(x)$ على $(x+4)$ هو:",
  [O('-23', -23), O('17', 17), O('-17', -17), O('23', 23)],
  r"الباقي $=f(-4)$ ، و $(-4)^2-16=0$ فيختفي الحدّ $(x^2-16)\,q(x)$ مهما كان $q(x)$" "\n"
  r"$f(-4)=0+5(-4)-3=-23$",
  truth=((x**2-16)*Q21(x)+5*x-3).subs(x, -4), tag='الباقي من صورة خوارزمية القسمة'),
# [n21-2] NEW (not in papers 1-20): equal remainders of TWO different polynomials on the SAME divisor -> k (papers 1-20: one polynomial on two divisors,
# f1q2, f7q2, f20q1; a relation, f8q2); source: the book's remainder-theorem exercises; template 2026 #3 (equal remainders -> the constant p):
# f = x^3 - kx + 6 and g = kx^2 + 3x - 4 on (x - 2); options = sign x magnitude, as the model (one k term collected: 2k = 12 -> 6; the numbers moved
# with the wrong sign: 6k = -12 -> -2; both: -6)
Q('f21q2', U1[1], 'medium',
  F(r"إذا كان باقي قسمة الاقتران $f(x)=«0»$ على $(x-2)$ يساوي باقي قسمة الاقتران $g(x)=«1»$ على $(x-2)$ ، فإنّ قيمة الثابت $k$ هي:",
    (r'x^{3}-kx+6', F21Q2), (r'kx^{2}+3x-4', G21Q2)),
  [O('2', 2), O('6', 6), O('-2', -2), O('-6', -6)],
  r"$f(2)=8-2k+6=14-2k$ ، $g(2)=4k+6-4=4k+2$" "\n"
  r"$14-2k=4k+2 \Rightarrow 12=6k \Rightarrow k=2$",
  truth=lambda: solve(F21Q2.subs(x, 2)-G21Q2.subs(x, 2), K21)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [p10] E (expected; WB u1-l2 #3), template 2026 #2: linear times an irreducible quadratic, here the denominator given EXPANDED, x^3 + 3x^2 + 5x + 15, to be factored
# by grouping first into (x + 3)(x^2 + 5) (published use f5q3: (x - 1)(x^2 + 3) given factored; the book and banks: (x - 1)(x^2 + 4), (2x + 1)(x^2 + 2),
# (x + 2)(x^2 + x + 1)); options = A from the right zero -3 or from +3 (70/14 = 5) x the sign of C (the constant 10 moved with the wrong sign)
Q('f21q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{5x^{2}+7x+4}{x^{3}+3x^{2}+5x+15}', N21Q3/D21Q3)),
  [O(r'\frac{2}{x+3}+\frac{3x-2}{x^{2}+5}', 2/(x+3)+(3*x-2)/(x**2+5)), O(r'\frac{2}{x+3}+\frac{3x+2}{x^{2}+5}', 2/(x+3)+(3*x+2)/(x**2+5)),
   O(r'\frac{5}{x+3}+\frac{3x-2}{x^{2}+5}', 5/(x+3)+(3*x-2)/(x**2+5)), O(r'\frac{5}{x+3}+\frac{3x+2}{x^{2}+5}', 5/(x+3)+(3*x+2)/(x**2+5))],
  r"بالتجميع: $x^3+3x^2+5x+15=x^2(x+3)+5(x+3)=(x+3)(x^2+5)$" "\n"
  r"$A=\dfrac{5(9)-21+4}{9+5}=\dfrac{28}{14}=2$ ، معامل $x^2$: $2+B=5 \Rightarrow B=3$ ، والثابت: $10+3C=4 \Rightarrow C=-2$",
  truth=apart(N21Q3/D21Q3, x), tag='تجزئة: عامل تربيعي غير قابل للتحليل'),
# ---------------- unit 2
# [i11] E (expected; WB u2-l1 #15: A + B = pi/4 -> tan A in terms of tan B), template 2026 #5: another question on the same object, the VALUE of tan B from
# A + B = 3 pi/4 (2nd quadrant, tan = -1) and tan A = 1/2: tan B = tan(3 pi/4 - A) by the difference formula (published: tan A in terms of tan B for A + B = pi/4,
# u2e7q2; f16q4: A - B = pi/3); options = tan(3 pi/4) = -1 vs +1 x difference vs sum formula (1/3 = tan(pi/4 - A); -1/3 = tan(3 pi/4 + A); 3 = tan(pi/4 + A))
Q('f21q4', U2[1], 'medium',
  r"إذا كان: $A+B=\frac{3\pi}{4}$ ، $\tan A=\frac{1}{2}$ ، فإنّ قيمة $\tan B$ هي:",
  [O('-3', -3), O(r'\frac{1}{3}', R(1, 3)), O(r'-\frac{1}{3}', -R(1, 3)), O('3', 3)],
  r"$B=\frac{3\pi}{4}-A$ ، و $\tan\frac{3\pi}{4}=-1$" "\n"
  r"$\tan B=\dfrac{\tan\frac{3\pi}{4}-\tan A}{1+\tan\frac{3\pi}{4}\tan A}=\dfrac{-1-\frac12}{1-\frac12}=\dfrac{-\frac32}{\frac12}=-3$",
  truth=tan(3*pi/4-atan(R(1, 2))), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [d1] 2026 #4: tan(theta/2) from a ratio and an interval, here the ratio given is sec theta = 41/9, the 9-40-41 triangle (published d1 uses give cos theta:
# -12/13, -15/17; sin theta: 12/13; tan theta: -21/20), theta in the 4th quadrant so theta/2 lies in the 2nd quadrant (negative); options = sign (quadrant of theta/2) x
# reciprocal, as the model
Q('f21q5', U2[2], 'medium',
  r"إذا كان: $\sec\theta=\frac{41}{9}$ ، $\frac{3\pi}{2}<\theta<2\pi$ ، فإنّ قيمة $\tan\frac{\theta}{2}$ هي:",
  [O(r'-\frac{4}{5}', -R(4, 5)), O(r'\frac{4}{5}', R(4, 5)), O(r'-\frac{5}{4}', -R(5, 4)), O(r'\frac{5}{4}', R(5, 4))],
  r"$\cos\theta=\frac{9}{41}$ ، و $\frac{3\pi}{4}<\frac{\theta}{2}<\pi$ (الربع الثاني: الظل سالب)" "\n"
  r"$\tan\frac{\theta}{2}=-\sqrt{\dfrac{1-\frac{9}{41}}{1+\frac{9}{41}}}=-\sqrt{\dfrac{32}{50}}=-\dfrac{4}{5}$",
  truth=tan((2*pi-acos(R(9, 41)))/2), tag='نصف الزاوية مع تحديد الربع'),
# [d3] E (expected), template 2026 #4: sin 2theta from a RECIPROCAL ratio, csc theta = 4 in the 2nd quadrant, so sin theta = 1/4 and a surd
# cosine -sqrt15/4 (published and used: sin theta = 5/13, tan theta = -1/4, sin theta = -8/17, cos theta = -2/3, sin theta = -1/3,
# tan theta = -2/3, always a basic ratio); options = sign (cos theta taken positive) x sin 2theta vs cos 2theta, as the published uses
Q('f21q6', U2[2], 'medium',
  r"إذا كان: $\csc\theta=4$ ، $\frac{\pi}{2}<\theta<\pi$ ، فإنّ قيمة $\sin2\theta$ هي:",
  [O(r'-\frac{\sqrt{15}}{8}', -sqrt(15)/8), O(r'\frac{\sqrt{15}}{8}', sqrt(15)/8), O(r'\frac{7}{8}', R(7, 8)), O(r'-\frac{7}{8}', -R(7, 8))],
  r"$\sin\theta=\dfrac{1}{\csc\theta}=\dfrac14$ ، وفي الربع الثاني: $\cos\theta=-\sqrt{1-\dfrac{1}{16}}=-\dfrac{\sqrt{15}}{4}$" "\n"
  r"$\sin2\theta=2\sin\theta\cos\theta=2\left(\dfrac14\right)\left(-\dfrac{\sqrt{15}}{4}\right)=-\dfrac{\sqrt{15}}{8}$",
  truth=expand_trig(sin(2*(pi-asin(R(1, 4))))), tag='ضعف الزاوية بمعلومية نسبة'),
# [e11] E (expected; WB u2-l3 #11), template 2026 #8 (a reciprocal ratio, solutions on a half-period interval): grouping with tan and sec, another function family,
# tan x sec x + sec x - 2 tan x - 2 = 0 -> (tan x + 1)(sec x - 2) = 0 on (0, pi) (published f18q7 and the book: sin and cos with sqrt3); options = the root of
# tan x + 1 (3 pi/4, or pi/4 from tan x = 1) x sec x = 2 solved as cos x = 1/2 (pi/3) or confused with csc x = 2 (pi/6)
Q('f21q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $(0,\,\pi)$ هي:", (r'\tan x\sec x+\sec x-2\tan x-2', tan(x)*sec(x)+sec(x)-2*tan(x)-2)),
  [O(r'x=\frac{\pi}{3},\ x=\frac{3\pi}{4}', S_(pi/3, 3*pi/4), 'set'), O(r'x=\frac{\pi}{4},\ x=\frac{\pi}{3}', S_(pi/4, pi/3), 'set'),
   O(r'x=\frac{\pi}{6},\ x=\frac{3\pi}{4}', S_(pi/6, 3*pi/4), 'set'), O(r'x=\frac{\pi}{6},\ x=\frac{\pi}{4}', S_(pi/6, pi/4), 'set')],
  r"بالتجميع: $\sec x(\tan x+1)-2(\tan x+1)=(\tan x+1)(\sec x-2)=0$" "\n"
  r"$\tan x=-1 \Rightarrow x=\frac{3\pi}{4}$ ، أو $\sec x=2 \Rightarrow \cos x=\frac12 \Rightarrow x=\frac{\pi}{3}$",
  truth=lambda: sols(sin(x)/cos(x)**2+1/cos(x)-2*sin(x)/cos(x)-2, 0, pi, closed_lo=False), tag='معادلة مثلثية بالتجميع'),
# [n21-8] NEW (not in papers 1-10; another form in f17q7): «أيُّ المعادلات الآتية ليس لها حلّ» from the RANGES of the ratios (|sec x| >= 1, |csc x| >= 1, -1 <= cos x <= 1, tan any value)
# (papers 1-20 meet the range only inside a quadratic, as a rejected root); source: the range facts used by the book when a root is rejected (WB u2-l3 #7-8);
# template 2026 #7 (cos x = 4 rejected) with the «أيُّ الآتية» stem of 2026 #6; options = reciprocal vs basic ratio x a value inside vs outside [-1, 1]
# (sec x = 2/3: no solution; csc x = -3/2, cos x = -3/4 and tan x = 5/2 all have solutions)
IndexQ('f21q8', U2[3], 'easy',
  r"أيُّ المعادلات الآتية ليس لها حلّ؟",
  [O(r'3\sec x-2=0', EQ21_8[0], 'rel'), O(r'2\csc x+3=0', EQ21_8[1], 'rel'), O(r'4\cos x+3=0', EQ21_8[2], 'rel'), O(r'2\tan x-5=0', EQ21_8[3], 'rel')],
  r"$3\sec x-2=0 \Rightarrow \sec x=\frac{2}{3}$ ، لكنّ $|\sec x|\ge1$ دائمًا، فلا حلّ لها" "\n"
  r"أمّا $\csc x=-\frac32$ (و $|\csc x|\ge1$) ، $\cos x=-\frac34$ ، $\tan x=\frac52$ فلكلٍّ منها حلول",
  truth=lambda vals: only(vals, no_sol21), tag='معادلة مثلثية ليس لها حلّ'),
# ---------------- unit 4
# [l1d] E (expected; WB u4-l1 #24), template 2024s #21 with labelled points on a grid as 2024s #19: which point is the number; here the number is
# given in TRIGONOMETRIC form with a negative angle, 2sqrt2(cos(-3pi/4) + i sin(-3pi/4)) = -2 - 2i (published and used: |z| = 5 with an Arg
# interval, 2nd and 3rd quadrants); the four points share the modulus 2sqrt2, so only the angle decides; options = the points: sign of the
# imaginary part (the minus of the angle lost: 3pi/4) x sign of the real part (cos(-3pi/4) taken as cos(pi/4))
IndexQ('f21q19', U4[1], 'easy',
  r"يُبيّن الشكل الآتي النقاط $A,\ B,\ C,\ D$ في المستوى المركّب. أيُّ النقاط الآتية تُمثِّل العدد المركّب: $z=2\sqrt{2}\left(\cos\left(-\frac{3\pi}{4}\right)+i\sin\left(-\frac{3\pi}{4}\right)\right)$ ؟",
  [T(r'النقطة $C$', PT21_19['C']), T(r'النقطة $A$', PT21_19['A']), T(r'النقطة $D$', PT21_19['D']), T(r'النقطة $B$', PT21_19['B'])],
  r"$\cos\left(-\frac{3\pi}{4}\right)=-\frac{\sqrt2}{2}$ ، $\sin\left(-\frac{3\pi}{4}\right)=-\frac{\sqrt2}{2}$" "\n"
  r"$z=2\sqrt2\left(-\frac{\sqrt2}{2}-\frac{\sqrt2}{2}i\right)=-2-2i$ ، وهي النقطة $C$ في الربع الثالث",
  truth=lambda vals: only(vals, lambda v_: simplify(v_ - 2*sqrt(2)*(cos(-3*P/4) + I*sin(-3*P/4))) == 0),
  figure=figure('f21q19', fig_pts21(PT21_19, 3), 3.2, 3.2), tag='تحديد نقطة بمعلومية المقياس والسعة', lead=NOTE_I(19, 25)),
# [11q] 2025s #25: |z1 z2| given -> the two values of p; here the unknown is the REAL part, z1 = p + 6i, with z2 = 1 - sqrt3 i (|z2| = 2) and |z1 z2| = 20
# (published: the unknown imaginary part 20 + pi, 15 + pi, 9 + pi, 8 + pi; f2q20: 20 + pi with sqrt7 - 3i); options = +-k pairs as the model (no squaring:
# 10 - 6 = 4; |z1| = 10 taken as p; |z2| = 2 taken as p)
Q('f21q20', U4[1], 'medium',
  r"إذا كان: $z_{1}=p+6i$ ، $z_{2}=1-\sqrt{3}\,i$ ، حيث $p$ عدد حقيقي، وكان: $|z_{1}z_{2}|=20$ ، فإنّ قيمتي $p$ هما:",
  [O(r'\pm8', S_(8, -8), 'set'), O(r'\pm4', S_(4, -4), 'set'), O(r'\pm10', S_(10, -10), 'set'), O(r'\pm2', S_(2, -2), 'set')],
  r"$|z_1z_2|=|z_1|\,|z_2|$ ، و $|z_2|=\sqrt{1+3}=2$ ، إذن $|z_1|=10$" "\n"
  r"$\sqrt{p^2+36}=10 \Rightarrow p^2=64 \Rightarrow p=\pm8$",
  truth=lambda: FiniteSet(*solve(Abs((P21+6*I)*(1-sqrt(3)*I))-20, P21)), tag='إيجاد ثابت بمعلومية المقياس'),
# [12F] 2026 #21 (the product zw): first item of the shared stem, a form not used in papers 1-20: conj(z) conj(w), the product of the two conjugates
# (= the conjugate of zw); options = real part (i^2 = -1 vs +1: 5 vs -11) x sign of the imaginary part (the bars dropped: zw = 5 + 14i)
Q('f21q21', U4[2], 'easy',
  r"ناتج $\bar{z}\,\bar{w}$ هو:",
  [O('5-14i', 5-14*I), O('5+14i', 5+14*I), O('-11-14i', -11-14*I), O('-11+14i', -11+14*I)],
  r"$\bar z=3+2i$ ، $\bar w=-1-4i$" "\n" r"$\bar z\,\bar w=-3-12i-2i-8i^2=-3-14i+8=5-14i$",
  truth=expand(conjugate(Z21)*conjugate(W21)), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=3-2i$ ، $w=-1+4i$", 21, 22)),
# [12F] 2026 #22 (the value of b making a number real): second item of the shared stem (form: the real k making z + k w real, a linear condition on the
# shared numbers; published 12k uses are quotients with +-k); options = which part is set to zero (imaginary for a real number: 1/2; real: 3) x the sign
# of w's part taken (-1/2, -3)
Q('f21q22', U4[2], 'medium',
  r"قيمة الثابت الحقيقي $k$ التي تجعل العدد $z+kw$ عددًا حقيقيًّا هي:",
  [O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{2}', -R(1, 2)), O('3', 3), O('-3', -3)],
  r"$z+kw=(3-k)+(-2+4k)i$" "\n" r"يكون العدد حقيقيًّا عندما يكون جزؤه التخيلي صفرًا: $-2+4k=0 \Rightarrow k=\frac12$",
  truth=lambda: solve(im(expand(Z21+symbols('k', real=True)*W21)), symbols('k', real=True))[0], tag='قيمة ثابت تجعل العدد حقيقيًا أو تخيليًا'),
# [12d] 2024s #24: the cube of a complex number in standard form, here (-2 + i)^3, a base with a NEGATIVE real part in the 2nd quadrant (published: (3 - i)^3,
# (1 + 2i)^3, (2 - i)^3; f6q24: (3 - 2i)^3 squared first); options = the binomial route's two slips: i^2 = +1 in 3ab^2 (-14) x i^3 = +i (13i)
Q('f21q23', U4[2], 'medium',
  r"ناتج $(-2+i)^{3}$ بالصورة القياسية هو:",
  [O('-2+11i', -2+11*I), O('-2+13i', -2+13*I), O('-14+11i', -14+11*I), O('-14+13i', -14+13*I)],
  r"$(-2+i)^3=(-2)^3+3(-2)^2(i)+3(-2)(i)^2+i^3$" "\n" r"$-8+12i+6-i=-2+11i$",
  truth=expand((-2+I)**3), tag='قوى العدد المركب'),
# [n21-24] NEW (not in papers 1-10; another form in f17q23): an equation with the modulus, z + |z| = 8 + 4i -> z: the modulus is real, so it joins the real part only
# (papers 1-20: z -+ k conj z and equalities with x, y); source: the old-curriculum equation z + |z| = 2 + 8i (another right side, a positive real part,
# the 3-4-5 triangle); template 2025 #19 (an equation in z -> z); options = sign of the real part (16a = -48 slip) x sign of the imaginary part (z vs conj z)
Q('f21q24', U4[2], 'medium',
  r"إذا كان $z$ عددًا مركّبًا يحقّق المعادلة: $z+|z|=8+4i$ ، فإنّ $z$ هو:",
  [O('3+4i', 3+4*I), O('3-4i', 3-4*I), O('-3+4i', -3+4*I), O('-3-4i', -3-4*I)],
  r"نفرض $z=a+bi$: $a+\sqrt{a^2+b^2}+bi=8+4i \Rightarrow b=4$ ، و $\sqrt{a^2+16}=8-a$" "\n"
  r"$a^2+16=64-16a+a^2 \Rightarrow 16a=48 \Rightarrow a=3$ ، إذن $z=3+4i$",
  truth=lambda: [s_[X]+s_[Y]*I for s_ in solve([X+sqrt(X**2+Y**2)-8, Y-4], [X, Y], dict=True)][0], tag='تساوي عددين مركبين'),
# [n21-25] NEW (not in papers 1-20): an ANNULUS cut by a WEDGE from its own centre (an annular sector; papers 1-20: annuli alone, f6q25, f11q25, and discs cut
# by wedges); source: WB u4-l3 regions combining |z - z0| and Arg(z - z0) about one centre; template 2025 #25 (annulus, one circle dashed) and 2026 #25 (region
# cut by rays): centre -1 + i, inner circle dashed, outer arc and both radial edges solid, -pi/4 <= Arg(z + 1 - i) <= pi/2 (the ray at -pi/4 passes
# through O); options = centre sign x which circle is strict
IndexQ('f21q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$1<|z+1-i|\le3$ ، $-\frac{\pi}{4}\le\text{Arg}(z+1-i)\le\frac{\pi}{2}$', R21_25),
   T(r'$1\le|z+1-i|<3$ ، $-\frac{\pi}{4}\le\text{Arg}(z+1-i)\le\frac{\pi}{2}$', ann21(C21_25, False, True)),
   T(r'$1<|z-1+i|\le3$ ، $-\frac{\pi}{4}\le\text{Arg}(z-1+i)\le\frac{\pi}{2}$', ann21(-C21_25, True, False)),
   T(r'$1\le|z-1+i|<3$ ، $-\frac{\pi}{4}\le\text{Arg}(z-1+i)\le\frac{\pi}{2}$', ann21(-C21_25, False, True))],
  r"الدائرتان متّحدتا المركز $(-1,1)$ أي العدد $-1+i$: $|z-(-1+i)|=|z+1-i|$ ، الداخلية (نصف قطرها $1$) متقطّعة والخارجية (نصف قطرها $3$) متصلة: $1<|z+1-i|\le3$" "\n"
  r"الضلعان المستقيمان يبدآن من المركز نفسه بالزاويتين $-\frac{\pi}{4}$ و $\frac{\pi}{2}$ وهما متصلان: $-\frac{\pi}{4}\le\text{Arg}(z+1-i)\le\frac{\pi}{2}$",
  truth=region_truth(R21_25, PR21_25, 5), figure=figure('f21q25', fig_ann21(), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
