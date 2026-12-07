"""Full-year mock paper 27, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with its
[code] (or [n27-k] for an idea no item of papers 1-20 uses) and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026
repeaters paper 1; 2023-2025 = paper 1 (s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a
ministry template and no harder than the ministry items of its lesson."""
import cmath
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F27Q2 = 2*x**3 + X*x**2 + Y*x - 6                 # f27q2: f(x) with the two unknown coefficients a = X, b = Y
Z27, W27 = 3 + I, 1 - 2*I                         # f27q21-22: the shared stem
V27_25 = -1 - 2j                                  # f27q25: vertex of the wedge (open), third quadrant
R27_25 = sector(V27_25, -math.pi/4, math.pi/2, hi_open=True)     # -pi/4 <= Arg(z + 1 + 2i) < pi/2: the ray at pi/2 dashed
PR27_25 = [('seg', V27_25, V27_25 + 7.5*cmath.exp(-1j*math.pi/4), False), ('seg', V27_25, V27_25 + 7.5j, True), ('open', V27_25)]


A27_, B27_, C27_ = symbols('A B C')               # f27q3: unknown constants of a decomposition form
FRAC27_3 = (3*x**2 - x - 2)/(x**3 + 8)             # f27q3: x^3 + 8 = (x + 2)(x^2 - 2x + 4); = 1/(x + 2) + (2x - 3)/(x^2 - 2x + 4)


def can_form27(form, frac):
    """True when constants A, B, C exist that make the form identically equal to the fraction (f27q3)."""
    eqs = Poly(expand(numer(together(form - frac))), x).all_coeffs()
    return linsolve(eqs, [A27_, B27_, C27_]) != EmptySet


A27_1 = [
# ---------------- unit 1
# [c7] E (expected), template 2026 #3: remainder on a quadratic divisor written EXPANDED, x^2 - 3x = x(x - 3), so it is factored first, from the
# remainders on x (4) and on (x - 3) (-2): the divisor x gives b at once, the slope is negative (published: x(x + 4) with 2 and -10 in f5q2, x(x - 3)
# in u1e7q6, x(x + 3) in m8q4, all given factored); options = zero sign (r(-3) used) x a and b swapped
Q('f27q1', U1[1], 'medium',
  r"إذا كان باقي قسمة كثير الحدود $f(x)$ على $x$ يساوي $4$ ، وباقي قسمته على $(x-3)$ يساوي $-2$ ، فإنّ باقي قسمة $f(x)$ على $(x^{2}-3x)$ هو:",
  [O('-2x+4', -2*x+4), O('2x+4', 2*x+4), O('4x-2', 4*x-2), O('4x+2', 4*x+2)],
  r"$x^2-3x=x(x-3)$ ، والباقي من الدرجة الأولى: $r(x)=ax+b$ ، أي $f(x)=x(x-3)q(x)+ax+b$" "\n"
  r"$f(0)=b=4$ ، و $f(3)=3a+b=-2 \Rightarrow 3a=-6 \Rightarrow a=-2$ ، فالباقي $-2x+4$",
  truth=lambda: (lambda s_: s_[X]*x + s_[Y])(solve([Y - 4, 3*X + Y + 2], [X, Y])), tag='باقي القسمة على مقدار تربيعي'),
# [n27-2] NEW (not in papers 1-20): (x - 1) is a factor of 2x^3 + ax^2 + bx - 6, so f(1) = 0 gives the SUM a + b at once (the sum of the coefficients
# is zero) and no system is needed; source: book u1-l1 factor theorem (WB u1-l1 #6 has two constants); template 2026 #3 (a constant from the remainder
# theorem); options = sign x magnitude as the model: x = -1 substituted (gives a - b = 8, read as the answer) x the numbers moved without changing sign
Q('f27q2', U1[1], 'easy',
  F(r"إذا كان $(x-1)$ عاملًا من عوامل الاقتران: $f(x)=«0»$ ، حيث $a$ و $b$ ثابتان، فإنّ قيمة $a+b$ هي:", (r'2x^{3}+ax^{2}+bx-6', 2*x**3+a*x**2+b*x-6)),
  [O('4', 4), O('-4', -4), O('8', 8), O('-8', -8)],
  r"بما أنّ $(x-1)$ عامل، فإنّ $f(1)=0$ (نظرية العوامل)" "\n"
  r"$f(1)=2+a+b-6=0 \Rightarrow a+b=6-2=4$",
  truth=lambda: (lambda s_: s_ + Y)(solve(rem(F27Q2, 1), X)[0]), tag='نظرية العوامل وإيجاد ثابت'),
# [p16] E (expected), template 2026 #2: the correct FORM for a SUM OF CUBES given expanded, x^3 + 8 = (x + 2)(x^2 - 2x + 4): the zero -2 (or the
# identity a^3 + b^3) leaves a quadratic with no real zeros (discriminant 4 - 16 < 0) that takes a linear numerator Bx + C (published: x(x + 1)^2 in
# f2q3, (x - 2)(x^2 - 9) and (x + 2)(x^2 + 3) in the unit-1 exams, a repeated factor in m5q4); options = 2x2 grid: the numerator over the quadratic
# Bx + C or a constant B x the quadratic factor x^2 - 2x + 4 or x^2 + 2x + 4 (the sign of the difference-of-cubes pattern)
IndexQ('f27q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل الصورة الصحيحة لتجزئة المقدار النسبي $«0»$ إلى كسور جزئية، حيث $A$ و $B$ و $C$ ثوابت؟", (r'\frac{3x^{2}-x-2}{x^{3}+8}', FRAC27_3)),
  [O(r'\frac{A}{x+2}+\frac{Bx+C}{x^{2}-2x+4}', A27_/(x+2)+(B27_*x+C27_)/(x**2-2*x+4)), O(r'\frac{A}{x+2}+\frac{B}{x^{2}-2x+4}', A27_/(x+2)+B27_/(x**2-2*x+4)),
   O(r'\frac{A}{x+2}+\frac{Bx+C}{x^{2}+2x+4}', A27_/(x+2)+(B27_*x+C27_)/(x**2+2*x+4)), O(r'\frac{A}{x+2}+\frac{B}{x^{2}+2x+4}', A27_/(x+2)+B27_/(x**2+2*x+4))],
  r"$x^3+8=x^3+2^3=(x+2)(x^2-2x+4)$ ، والعامل $x^2-2x+4$ لا يتحلّل (مميّزه $4-16<0$) ، فبسطه خطي:" "\n"
  r"$\dfrac{A}{x+2}+\dfrac{Bx+C}{x^2-2x+4}$",
  truth=lambda vals: only(vals, lambda v_: can_form27(v_, FRAC27_3)), tag='تجزئة: الصورة الصحيحة للتجزئة'),
# ---------------- unit 2
# [i2] 2026 #6 (cos x + sin x tan x = sec x): which is equivalent, here cos x/(1 + sin x) + tan x: quotient identity, common denominator
# (1 + sin x) cos x, Pythagorean (cos^2 x + sin^2 x = 1) leaves 1 + sin x, which cancels -> sec x (published starts: cos x/(1 - sin^2 x),
# sec^2 x/tan x - tan x, (csc x - sin x)/cos^2 x, sin x + cos x cot x, tan x + cot x, (1 + tan^2 x)/tan^2 x, (1 + cot^2 x) sin x cos x,
# (csc^2 x - cot^2 x)/(cos x tan x)); options = the reciprocal named wrongly (csc x), the fraction inverted at the end (cos x), the cos x of the
# common denominator dropped ((1 + sin x)/(1 + sin x) = 1)
Q('f27q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\cos x}{1+\sin x}+\tan x', cos(x)/(1+sin(x))+tan(x))),
  [O(r'\sec x', sec(x)), O(r'\csc x', csc(x)), O(r'\cos x', cos(x)), O('1', 1)],
  r"$\dfrac{\cos x}{1+\sin x}+\dfrac{\sin x}{\cos x}=\dfrac{\cos^2x+\sin x(1+\sin x)}{(1+\sin x)\cos x}=\dfrac{\cos^2x+\sin^2x+\sin x}{(1+\sin x)\cos x}$" "\n"
  r"$\dfrac{1+\sin x}{(1+\sin x)\cos x}=\dfrac{1}{\cos x}=\sec x$",
  truth=cos(x)/(1+sin(x))+tan(x), tag='المتطابقات الأساسية'),
# [d7] E (expected; WB u2-l2 #4-6), template 2026 #5: exact value of 2 cos^2(11 pi/12) - 1 = cos(11 pi/6), the form 2 cos^2 a - 1 with 2a in the 4th quadrant
# (published: 2 tan a/(1 - tan^2 a) with 105 deg and 3 pi/8, sin a cos a with 5 pi/12, cos^2 a - sin^2 a with 165 deg, 1 - 2 sin^2 a with 7 pi/12 in m6q8);
# options = sign (quadrant of 2a, the 4th: positive) x the expression taken for sin 2a instead of cos 2a
Q('f27q5', U2[2], 'easy',
  F(r"القيمة الدقيقة للمقدار: $«0»$ هي:", (r'2\cos^{2}\frac{11\pi}{12}-1', 2*cos(11*pi/12)**2-1)),
  [O(r'\frac{\sqrt{3}}{2}', sqrt(3)/2), O(r'-\frac{\sqrt{3}}{2}', -sqrt(3)/2), O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{2}', R(1, 2))],
  r"$2\cos^2a-1=\cos2a$ ، و $2a=\dfrac{11\pi}{6}$ في الربع الرابع" "\n"
  r"$\cos\dfrac{11\pi}{6}=\cos\dfrac{\pi}{6}=\dfrac{\sqrt3}{2}$",
  truth=2*cos(11*pi/12)**2-1, tag='قيم دقيقة بمتطابقات ضعف الزاوية'),
# [n27-6] NEW (not in papers 1-10; another form in f15q6): sin x + cos x from a given sin 2x = -8/9 and the interval 3 pi/4 < x < pi, squaring backwards:
# (sin x + cos x)^2 = 1 + sin 2x (published d14 goes the other way: sin 2x from sin x +- cos x = k); source: book u2-l2 double angle with the
# Pythagorean identity; template 2026 #4 (a ratio and an interval -> another value, the sign from the quadrant); options = sign (|cos x| > sin x on
# the interval, so the sum is negative) x 1 + sin 2x vs 1 - sin 2x under the root
Q('f27q6', U2[2], 'medium',
  r"إذا كان: $\sin2x=-\frac{8}{9}$ ، حيث $\frac{3\pi}{4}<x<\pi$ ، فإنّ قيمة $\sin x+\cos x$ هي:",
  [O(r'-\frac{1}{3}', -R(1, 3)), O(r'\frac{1}{3}', R(1, 3)), O(r'-\frac{\sqrt{17}}{3}', -sqrt(17)/3), O(r'\frac{\sqrt{17}}{3}', sqrt(17)/3)],
  r"$(\sin x+\cos x)^2=\sin^2x+\cos^2x+2\sin x\cos x=1+\sin2x=1-\frac89=\frac19$" "\n"
  r"في الفترة $\left(\frac{3\pi}{4},\,\pi\right)$: $|\cos x|>\sin x$ ، فالمجموع سالب: $\sin x+\cos x=-\frac13$",
  truth=lambda: (lambda x0: sin(x0)+cos(x0))(pi-asin(R(8, 9))/2), tag='ضعف الزاوية بالتربيع'),
# [e4] E (expected; WB u2-l3 #4), template 2026 #8: sin x tan x = 3 cos x: the quotient identity tan x = sin x/cos x and a multiplication by
# cos x give sin^2 x = 3 cos^2 x -> tan^2 x = 3 on (pi/2, 3 pi/2), where cos x < 0 (the book has 3 cos^2 x = sin^2 x in [0, 2 pi); published:
# tan x = 3 cot x in (pi, 2 pi), cos^2 x = 3 sin^2 x in (0, pi)); options = ratio inverted or not (tan^2 x = 1/3) x the negative root kept or
# lost (inside the interval only the third-quadrant angle is then left)
Q('f27q7', U2[3], 'easy',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $\left(\frac{\pi}{2},\,\frac{3\pi}{2}\right)$ هي:", (r'\sin x\tan x', sin(x)*tan(x)), (r'3\cos x', 3*cos(x))),
  [O(st(r'\frac{2\pi}{3}', r'\frac{4\pi}{3}'), S_(2*P/3, 4*P/3), 'set'), O(st(r'\frac{5\pi}{6}', r'\frac{7\pi}{6}'), S_(5*P/6, 7*P/6), 'set'),
   O(st(r'\frac{4\pi}{3}'), S_(4*P/3), 'set'), O(st(r'\frac{7\pi}{6}'), S_(7*P/6), 'set')],
  r"$\sin x\cdot\dfrac{\sin x}{\cos x}=3\cos x \Rightarrow \sin^2x=3\cos^2x \Rightarrow \tan^2x=3$ ، أي $\tan x=\pm\sqrt3$" "\n"
  r"في الفترة $\left(\frac{\pi}{2},\,\frac{3\pi}{2}\right)$: $x=\frac{2\pi}{3}$ (الظل سالب) ، و $x=\frac{4\pi}{3}$ (الظل موجب)",
  truth=lambda: sols(sin(x)*tan(x) - 3*cos(x), pi/2, 3*pi/2, closed_lo=False), tag='معادلة فيها مقلوب نسبة'),
# [n27-8] NEW (not in papers 1-10; another form in f13q7): tan x + cot x = 4 -> 1/(sin x cos x) = 4 -> sin 2x = 1/2 on (0, pi) (tan x + cot x appears only as an identity
# start in papers 1-20, never as an equation); source: book u2-l1 quotient identities + u2-l2 double angle; template 2026 #8 (a reciprocal ratio and a
# double angle, solutions in an interval); options = halved or not x the second angle of 2x taken as pi - pi/6 or as 2 pi - pi/6 (the cosine rule)
Q('f27q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=4$ في الفترة $(0,\,\pi)$ هي:", (r'\tan x+\cot x', tan(x)+cot(x))),
  [O(st(r'\frac{\pi}{12}', r'\frac{5\pi}{12}'), S_(P/12, 5*P/12), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'),
   O(st(r'\frac{\pi}{12}', r'\frac{11\pi}{12}'), S_(P/12, 11*P/12), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 11*P/6), 'set')],
  r"$\tan x+\cot x=\dfrac{\sin^2x+\cos^2x}{\sin x\cos x}=\dfrac{1}{\sin x\cos x}=\dfrac{2}{\sin2x}$" "\n"
  r"$\dfrac{2}{\sin2x}=4 \Rightarrow \sin2x=\frac12$ ، و $0<2x<2\pi$: $2x=\frac{\pi}{6}$ أو $\frac{5\pi}{6}$ ، إذن $x=\frac{\pi}{12}$ أو $\frac{5\pi}{12}$",
  truth=lambda: sols(sin(x)**2+cos(x)**2-4*sin(x)*cos(x), 0, pi, closed_lo=False), tag='معادلة فيها مقلوب نسبة وزاوية مضاعفة'),
# ---------------- unit 4
# [11f] 2024s #22: r(cos t + i sin t) with quadrantal angles -> standard form, here TWO numbers (pi and pi/2) and their sum asked (published: one number
# with pi, 3 pi/2, -pi/3; f3q19: -pi/2, f18q20: -3 pi/2); options = sign (cos pi taken as +1) x real vs imaginary axis (cos and sin values swapped)
Q('f27q19', U4[1], 'easy',
  r"إذا كان: $z_{1}=5\left(\cos\pi+i\sin\pi\right)$ ، $z_{2}=2\left(\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}\right)$ ، فإنّ $z_{1}+z_{2}$ بالصورة القياسية هو:",
  [O('-5+2i', -5+2*I), O('5+2i', 5+2*I), O('2-5i', 2-5*I), O('2+5i', 2+5*I)],
  r"$\cos\pi=-1$ ، $\sin\pi=0$ ، فإنّ $z_1=-5$ ؛ و $\cos\frac{\pi}{2}=0$ ، $\sin\frac{\pi}{2}=1$ ، فإنّ $z_2=2i$" "\n"
  r"$z_1+z_2=-5+2i$",
  truth=expand(5*(cos(pi)+I*sin(pi))+2*(cos(pi/2)+I*sin(pi/2))), tag='من الصورة المثلثية إلى الصورة القياسية', lead=NOTE_I(19, 25)),
# [11g] 2024s #23 / 2025 #20: Arg of an expression in z -> the real a, here Arg(2z - 9 + ai) = pi with z = 3 - 4i: a NEGATIVE real number (imaginary part 0,
# real part < 0; published: pi/4 twice, -pi/2, pi/2 in f1q20, pi/4 in f16q20); options = sign x the factor 2 of 2z applied or not, as the model 2025 #20
Q('f27q20', U4[1], 'medium',
  r"إذا كان: $z=3-4i$ ، وكان: $\text{Arg}(2z-9+ai)=\pi$ ، حيث $a$ عدد حقيقي، فإنّ قيمة $a$ هي:",
  [O('8', 8), O('-8', -8), O('4', 4), O('-4', -4)],
  r"$2z-9+ai=6-8i-9+ai=-3+(a-8)i$" "\n"
  r"السعة $\pi$ تعني عددًا حقيقيًّا سالبًا: الجزء الحقيقي $-3<0$ ✔ ، والجزء التخيلي $a-8=0 \Rightarrow a=8$",
  truth=lambda: [s_ for s_ in solve(im(expand(2*(3-4*I)-9+X*I)), X) if re(expand(2*(3-4*I)-9+s_*I)) < 0][0], tag='السعة الرئيسة'),
# [12F] 2024 #21 (the square of a complex number) / 2026 #20 (a sum with a conjugate): first item of the shared stem, (z + conj(w))^2 (a new form: the
# conjugate inside the square); options = real part (i^2 = -1 vs +1 when squaring: 7 vs 25) x the conjugate of w taken or forgotten (4 + 3i vs 4 - i)
Q('f27q21', U4[2], 'easy',
  r"ناتج $\left(z+\bar{w}\right)^{2}$ بالصورة القياسية هو:",
  [O('7+24i', 7+24*I), O('25+24i', 25+24*I), O('15-8i', 15-8*I), O('17-8i', 17-8*I)],
  r"$\bar w=1+2i$ ، و $z+\bar w=(3+i)+(1+2i)=4+3i$" "\n"
  r"$(4+3i)^2=16+24i+9i^2=16+24i-9=7+24i$",
  truth=expand((Z27+conjugate(W27))**2), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=3+i$ ، $w=1-2i$", 21, 22)),
# [12F] 2025s #19 (a quotient in standard form): second item of the shared stem, z / conj(z) (a new form: a number over its own conjugate);
# options = i^2 = -1 vs +1 in the numerator (8 + 6i vs 10 + 6i) x in the denominator (10 vs 8), as the model
Q('f27q22', U4[2], 'medium',
  r"ناتج $\dfrac{z}{\bar{z}}$ بالصورة القياسية هو:",
  [O(r'\frac{4}{5}+\frac{3}{5}i', R(4, 5)+R(3, 5)*I), O(r'1+\frac{3}{5}i', 1+R(3, 5)*I), O(r'1+\frac{3}{4}i', 1+R(3, 4)*I), O(r'\frac{5}{4}+\frac{3}{4}i', R(5, 4)+R(3, 4)*I)],
  r"$\dfrac{3+i}{3-i}\cdot\dfrac{3+i}{3+i}=\dfrac{9+6i+i^2}{9-i^2}=\dfrac{8+6i}{10}$" "\n"
  r"$\dfrac{4}{5}+\dfrac{3}{5}i$",
  truth=lambda: nsimplify(expand_complex(Z27/conjugate(Z27))), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12l] 2026r #25: the modulus of a product of two given numbers as a surd, here with a SQUARE inside, |z1^2 z2| = |z1|^2 |z2| (published: |z1 z2| = 10 sqrt2,
# 13 sqrt2, 4 sqrt5; f19q23: 5 sqrt2; 2025s #18 has |z^2| alone); options = |z1| squared or not (5 vs sqrt5) x |z2| rooted or not (sqrt10 vs 10)
Q('f27q23', U4[2], 'medium',
  r"إذا كان: $z_{1}=1-2i$ ، $z_{2}=3+i$ ، فإنّ $\left|z_{1}^{2}\,z_{2}\right|$ يساوي:",
  [O(r'5\sqrt{10}', 5*sqrt(10)), O(r'5\sqrt{2}', 5*sqrt(2)), O('50', 50), O(r'10\sqrt{5}', 10*sqrt(5))],
  r"$|z_1|=\sqrt{1+4}=\sqrt5$ ، $|z_2|=\sqrt{9+1}=\sqrt{10}$" "\n"
  r"$\left|z_1^2z_2\right|=|z_1|^2\,|z_2|=5\sqrt{10}$",
  truth=Abs(expand((1-2*I)**2*(3+I))), tag='المقياس والعمليات'),
# [n27-24] NEW (not in papers 1-20): a linear equation (2 - i) z = 5i solved for z by dividing by the coefficient (multiply by its conjugate);
# source: book u4-l2 division of complex numbers (WB u4-l2 equations in z); template 2025s #19 (a quotient in standard form) and its grid;
# options = i^2 = -1 vs +1 in the numerator (-5 + 10i vs 5 + 10i) x in the denominator |2 - i|^2 = 5 vs 3
Q('f27q24', U4[2], 'medium',
  r"إذا كان $z$ عددًا مركّبًا يحقّق المعادلة: $(2-i)\,z=5i$ ، فإنّ $z$ بالصورة القياسية هو:",
  [O('-1+2i', -1+2*I), O('1+2i', 1+2*I), O(r'-\frac{5}{3}+\frac{10}{3}i', -R(5, 3)+R(10, 3)*I), O(r'\frac{5}{3}+\frac{10}{3}i', R(5, 3)+R(10, 3)*I)],
  r"$z=\dfrac{5i}{2-i}\cdot\dfrac{2+i}{2+i}=\dfrac{10i+5i^2}{4-i^2}=\dfrac{-5+10i}{5}$" "\n"
  r"$z=-1+2i$",
  truth=lambda: expand(solve((2-I)*z-5*I, z)[0]), tag='معادلة خطية في العدد المركب'),
# [13e] 2025s #23: a wedge from a point (open vertex), one ray dashed; here the vertex -1 - 2i in the THIRD quadrant and a wide wedge (135 deg) opening to
# the right, the ray at -pi/4 solid and the vertical ray at pi/2 dashed (published: 2 - i with pi/2, 3 pi/4 in u4e4q11; 1 + 2i with -3 pi/4, -pi/4 in u4e10q10;
# 1 + i with pi/4, pi in f5q25; the semester-1 mocks -2 - i and -1 + 2i); options = vertex sign x which ray is strict
IndexQ('f27q25', U4[3], 'medium',
  r"متباينة المحل الهندسي (بدلالة $z$) التي تُمثِّل المنطقة المُظلَّلة في الشكل الآتي هي:",
  [T(r'$-\frac{\pi}{4}\le\text{Arg}(z+1+2i)<\frac{\pi}{2}$', R27_25),
   T(r'$-\frac{\pi}{4}<\text{Arg}(z+1+2i)\le\frac{\pi}{2}$', sector(V27_25, -math.pi/4, math.pi/2, lo_open=True)),
   T(r'$-\frac{\pi}{4}\le\text{Arg}(z-1-2i)<\frac{\pi}{2}$', sector(-V27_25, -math.pi/4, math.pi/2, hi_open=True)),
   T(r'$-\frac{\pi}{4}<\text{Arg}(z-1-2i)\le\frac{\pi}{2}$', sector(-V27_25, -math.pi/4, math.pi/2, lo_open=True))],
  r"رأس المنطقة $(-1,-2)$ أي العدد $-1-2i$ ، فنكتب $\text{Arg}\big(z-(-1-2i)\big)=\text{Arg}(z+1+2i)$" "\n"
  r"الشعاع المائل ($-\frac{\pi}{4}$) متصل فيُشمل: $-\frac{\pi}{4}\le$ ، والشعاع الرأسي ($\frac{\pi}{2}$) متقطّع فلا يُشمل: $<\frac{\pi}{2}$",
  truth=region_truth(R27_25, PR27_25, 5), figure=figure('f27q25', fig_region2(R27_25, PR27_25, 5), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
