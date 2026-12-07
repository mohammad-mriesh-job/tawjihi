"""Full-year mock paper 29, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20 uses. Every
item is written with a ministry template and no harder than the ministry items of its lesson."""
import cmath
import math
import numpy as np
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F29Q1 = 6*x**3 - 5*x**2 - 8*x + 3              # f29q1: the cubic to factorise completely (zero -1 by trial)
F29Q2 = k**2*x**3 - 5*k*x**2 + 6                # f29q2: (x - 1) is a factor -> k^2 - 5k + 6 = 0
SA29, SB29 = symbols('A B')                     # f29q3: the constants of the decomposition
Z29, W29 = 2 + 3*I, 1 - 2*I                     # f29q22-23: the numbers of the shared stem
R29_25 = both(outside(2j, 1, strict=True), sector(0j, math.pi/4, 3*math.pi/4))
PR29_25 = [('arc', 2j, 1, True, (0.0, 2*math.pi)), ('seg', 0j, 7.2*cmath.exp(1j*math.pi/4), False),
           ('seg', 0j, 7.2*cmath.exp(3j*math.pi/4), False), ('open', 0j)]


def fig_point29(px, py, xtxt, ytxt, name, lim):
    """fig_point of s1_helpers with the label of the imaginary part moved left of the axis (a long label, f29q19)."""
    def draw(fig, ax):
        complex_axes(ax, lim)
        ax.set_xticks([]); ax.set_yticks([])
        ax.plot([0, px], [0, py], color=LINE, lw=1.8)
        ax.plot([px, px], [0, py], color='#555555', lw=1, ls='--'); ax.plot([0, px], [py, py], color='#555555', lw=1, ls='--')
        ax.plot(px, py, 'o', color=LINE, ms=5, zorder=5)
        ax.text(px - 0.2, 0.35, xtxt, fontsize=10)
        ax.text(-0.2, py, ytxt, fontsize=10, ha='right', va='center')
        ax.text(px + 0.25, py + 0.2, f'${name}$', fontsize=12, color=LINE)
    return draw


def pol29(r_, th_):
    """the value r (cos th + i sin th) of a trigonometric-form option (f29q19)"""
    return r_*(cos(th_) + I*sin(th_))


A29_1 = [
# ---------------- unit 1
# [a6] E (expected; WB u1-l1 #7: 3x^3 + 14x^2 - 7x - 10), template 2026 #1: complete factorisation of a cubic with a leading coefficient not 1, no root
# given; here the leading coefficient 6 and TWO non-monic factors, 6x^3 - 5x^2 - 8x + 3 = (x + 1)(2x - 3)(3x - 1): the zero -1 by trial, the quotient
# 6x^2 - 11x + 3 (published: f8q1 4x^3 + 9x^2 - 10x - 3 with the zero 1 and one non-monic factor; 3x^3 - 2x^2 - 5x + 4 and 5x^3 - 2x^2 - 13x - 6 in the
# unit exams); options = 2x2 grid: the factor of the zero -1 written (x + 1) or (x - 1) x the signs of the two factors of the quadratic
Q('f29q1', U1[1], 'medium',
  F(r"التحليل الكامل لكثير الحدود: $«0»$ هو:", (r'6x^{3}-5x^{2}-8x+3', F29Q1)),
  [O(r'(x+1)(2x-3)(3x-1)', (x+1)*(2*x-3)*(3*x-1)), O(r'(x-1)(2x-3)(3x-1)', (x-1)*(2*x-3)*(3*x-1)),
   O(r'(x+1)(2x+3)(3x+1)', (x+1)*(2*x+3)*(3*x+1)), O(r'(x-1)(2x+3)(3x+1)', (x-1)*(2*x+3)*(3*x+1))],
  r"$x=-1$ صفر: $-6-5+8+3=0$ ، والقسمة التركيبية على $(x+1)$ تعطي $6x^2-11x+3$" "\n"
  r"$6x^2-11x+3=(2x-3)(3x-1)$ ، إذن $f(x)=(x+1)(2x-3)(3x-1)$",
  truth=factor(F29Q1), tag='التحليل الكامل لكثير حدود'),
# [n29-2] NEW (not in papers 1-20): the factor condition is a QUADRATIC in the constant (a k^2 coefficient) -> the two values of k; source: factor-theorem
# exercises with a parameter (2008 book u1-l1), the two-values answer as 2025s #25; template 2026 #3 (a constant from the remainder theorem): (x - 1) a
# factor of k^2 x^3 - 5k x^2 + 6 -> k^2 - 5k + 6 = 0; options = the zero 1 vs -1 (f(-1) = 0 gives k^2 + 5k - 6 = 0: 1, -6) x the roots of
# (k - 2)(k - 3) = 0 read with the wrong sign
Q('f29q2', U1[1], 'medium',
  F(r"إذا كان $(x-1)$ أحد عوامل كثير الحدود: $f(x)=«0»$ ، حيث $k$ ثابت، فإنّ قيم $k$ الممكنة هي:", (r'k^{2}x^{3}-5kx^{2}+6', F29Q2)),
  [O(r'k=2,\ k=3', S_(2, 3), 'set'), O(r'k=1,\ k=-6', S_(1, -6), 'set'), O(r'k=-2,\ k=-3', S_(-2, -3), 'set'), O(r'k=-1,\ k=6', S_(-1, 6), 'set')],
  r"$(x-1)$ عامل، إذن $f(1)=0$: $k^2-5k+6=0$" "\n" r"$(k-2)(k-3)=0 \Rightarrow k=2$ أو $k=3$",
  truth=lambda: FiniteSet(*solve(F29Q2.subs(x, 1), k)), tag='نظرية العوامل وإيجاد ثابت'),
# [p19] E (expected), template 2026 #2: two distinct linear factors, one of them NON-MONIC, (7x - 1)/((x - 1)(2x + 1)) -> A x B (the fractional zero -1/2;
# published uses: monic factors with A + B (f9q3), A x B, A - B); options = the zero of (2x + 1) taken as +1/2 (B = -5) x the sign of (x - 1) at x = -1/2
# lost (B = -3)
Q('f29q3', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x-1}+\dfrac{B}{2x+1}$ ، فإنّ قيمة $A\times B$ هي:", (r'\frac{7x-1}{(x-1)(2x+1)}', (7*x-1)/((x-1)*(2*x+1)))),
  [O('6', 6), O('-10', -10), O('-6', -6), O('10', 10)],
  r"$7x-1=A(2x+1)+B(x-1)$ ، وعند $x=1$: $6=3A \Rightarrow A=2$" "\n"
  r"وعند $x=-\frac12$: $-\frac92=B\left(-\frac32\right) \Rightarrow B=3$ ، إذن $A\times B=6$",
  truth=lambda: (lambda s_: s_[SA29]*s_[SB29])(solve(Poly(7*x-1-SA29*(2*x+1)-SB29*(x-1), x).all_coeffs(), [SA29, SB29])),
  tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i3] E (expected; WB u2-l1 #2: 1/(1 - cos x) + 1/(1 + cos x)), template 2026 #6: two fractions over the conjugate denominators sec x -+ tan x (a new pair:
# their product is sec^2 x - tan^2 x = 1; published pairs: 1 -+ cos 3x, 1 -+ sin x, sin x over 1 -+ cos x (f6q4), sin x over 1 -+ sin x (f16q5));
# options = the identity's sign (sec^2 x - tan^2 x = -1) x the surviving term of the numerator (2 tan x, as for a difference)
Q('f29q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{1}{\sec x-\tan x}+\frac{1}{\sec x+\tan x}', 1/(sec(x)-tan(x))+1/(sec(x)+tan(x)))),
  [O(r'2\sec x', 2*sec(x)), O(r'-2\sec x', -2*sec(x)), O(r'2\tan x', 2*tan(x)), O(r'-2\tan x', -2*tan(x))],
  r"المقام المشترك: $(\sec x-\tan x)(\sec x+\tan x)=\sec^2x-\tan^2x=1$" "\n"
  r"البسط: $(\sec x+\tan x)+(\sec x-\tan x)=2\sec x$ ، إذن المقدار يساوي $2\sec x$",
  truth=1/(sec(x)-tan(x))+1/(sec(x)+tan(x)), tag='المتطابقات الأساسية'),
# [n29-5] NEW (not in papers 1-10; another form in f11q4): the value of a ratio of sin x and cos x from tan x alone, (sin x + cos x)/(sin x - cos x) with tan x = 3: divide the
# numerator and the denominator by cos x (no quadrant and no triangle needed); source: 2008 book u2-l1 (quotient identity); template 2026 #4 (a value from
# one given ratio); options = the fraction inverted ((tan x - 1)/(tan x + 1) = 1/2) x the order of the difference (cos x - sin x: -2)
Q('f29q5', U2[1], 'easy',
  r"إذا كان: $\tan x=3$ ، فإنّ قيمة المقدار $\dfrac{\sin x+\cos x}{\sin x-\cos x}$ هي:",
  [O('2', 2), O(r'\frac{1}{2}', R(1, 2)), O('-2', -2), O(r'-\frac{1}{2}', -R(1, 2))],
  r"نقسم البسط والمقام على $\cos x$: $\dfrac{\tan x+1}{\tan x-1}$" "\n" r"$\dfrac{3+1}{3-1}=\dfrac42=2$",
  truth=lambda: simplify(((sin(x)+cos(x))/(sin(x)-cos(x))).subs(x, atan(3))), tag='قيمة مقدار مثلثي بمعلومية الظل'),
# [d14] E (expected), template 2026 #4: squaring sin x + cos x = sqrt6/2 (a surd value; published: 3/4, 4/3 (f13q6), the difference 2/5 (f2q6), the values
# 1/2, 2/3, 1/3) and asking sin x cos x itself, not sin 2x (another question on the same object); options = sign ((sin x + cos x)^2 = 1 + 2 sin x cos x vs
# 1 - 2 sin x cos x) x the product vs sin 2x (factor 2)
Q('f29q6', U2[2], 'medium',
  r"إذا كان: $\sin x+\cos x=\frac{\sqrt{6}}{2}$ ، فإنّ قيمة $\sin x\cos x$ هي:",
  [O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{4}', -R(1, 4)), O(r'-\frac{1}{2}', -R(1, 2))],
  r"بتربيع الطرفين: $\sin^2x+2\sin x\cos x+\cos^2x=\frac{6}{4}$" "\n" r"$1+2\sin x\cos x=\frac32 \Rightarrow \sin x\cos x=\frac14$",
  truth=sin(pi/12)*cos(pi/12), tag='ضعف الزاوية بالتربيع'),
# [e10] E (expected; WB u2-l3 #10: factor, do not divide), template 2026 #8: tan x sin x = sqrt3 sin x in [0, pi) -> sin x (tan x - sqrt3) = 0 (a new
# family, tan x times sin x; published: the common factors sin 2x and cos 2x of double-angle equations (f5q8, f12q8)); options = the root of sin x = 0
# kept or lost (dividing by sin x) x the reference angle of tan x = sqrt3 (pi/3 vs pi/6)
Q('f29q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $[0,\,\pi)$ هي:", (r'\tan x\sin x', tan(x)*sin(x)), (r'\sqrt{3}\sin x', sqrt(3)*sin(x))),
  [O(r'x=0,\ x=\frac{\pi}{3}', S_(0, pi/3), 'set'), O(r'x=\frac{\pi}{3}', S_(pi/3), 'set'),
   O(r'x=0,\ x=\frac{\pi}{6}', S_(0, pi/6), 'set'), O(r'x=\frac{\pi}{6}', S_(pi/6), 'set')],
  r"$\tan x\sin x-\sqrt3\sin x=0 \Rightarrow \sin x(\tan x-\sqrt3)=0$" "\n"
  r"$\sin x=0 \Rightarrow x=0$ ($x=\pi$ خارج الفترة) ، أو $\tan x=\sqrt3 \Rightarrow x=\frac{\pi}{3}$",
  truth=lambda: FiniteSet(*sols(tan(x)*sin(x)-sqrt(3)*sin(x), 0, pi)), tag='معادلة مثلثية بإخراج عامل مشترك'),
# [e12] E (expected; WB u2-l3 #12: sin(x + pi/4) + sin(x - pi/4) = 1), template 2026 #5 (sum and difference formulas): the DIFFERENCE of two sines with
# pi/3 and a negative right side, sin(x + pi/3) - sin(x - pi/3) = -sqrt3/2 -> 2 cos x sin(pi/3) = sqrt3 cos x, so cos x = -1/2 in [0, 2 pi) (published:
# the SUM of sines with pi/4 and with pi/6 (u2e9q12: sqrt3/2), the sum of cosines with pi/4 (f15q7)); options = the surviving function (cos x vs sin x)
# x the coefficient 2 sin(pi/3) = sqrt3 vs 2 cos(pi/3) = 1
Q('f29q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-\frac{\sqrt{3}}{2}$ في الفترة $[0,\,2\pi)$ هي:", (r'\sin\left(x+\frac{\pi}{3}\right)-\sin\left(x-\frac{\pi}{3}\right)', sin(x+pi/3)-sin(x-pi/3))),
  [O(r'x=\frac{2\pi}{3},\ x=\frac{4\pi}{3}', S_(2*pi/3, 4*pi/3), 'set'), O(r'x=\frac{7\pi}{6},\ x=\frac{11\pi}{6}', S_(7*pi/6, 11*pi/6), 'set'),
   O(r'x=\frac{5\pi}{6},\ x=\frac{7\pi}{6}', S_(5*pi/6, 7*pi/6), 'set'), O(r'x=\frac{4\pi}{3},\ x=\frac{5\pi}{3}', S_(4*pi/3, 5*pi/3), 'set')],
  r"$\sin(A+B)-\sin(A-B)=2\cos A\sin B$ ، فالطرف الأيسر $2\cos x\sin\frac{\pi}{3}=\sqrt3\cos x$" "\n"
  r"$\sqrt3\cos x=-\frac{\sqrt3}{2} \Rightarrow \cos x=-\frac12 \Rightarrow x=\pi-\frac{\pi}{3}=\frac{2\pi}{3}$ أو $x=\pi+\frac{\pi}{3}=\frac{4\pi}{3}$",
  truth=lambda: FiniteSet(*sols(sin(x+pi/3)-sin(x-pi/3)+sqrt(3)/2, 0, 2*pi)), tag='معادلة بزاوية مزاحة في فترة'),
# ---------------- unit 4
# [11i] 2025 #18: trig form of a point drawn as a vector (figure); here (2, -2 sqrt3) in the 4th quadrant with reference angle pi/3 (published: (a sqrt3, -a)
# in IV with pi/6, III with pi/6, II with pi/3 (f4q20), III with pi/3 (f19q20)); options = sign of the argument (IV vs I) x reference angle pi/3 vs pi/6
# (Re and Im swapped)
Q('f29q19', U4[1], 'medium',
  r"الصورة المثلثية للعدد المركّب $z$ المُمثَّل في المستوى المركّب الآتي هي:",
  [O(trig('4', r'-\frac{\pi}{3}'), pol29(4, -P/3)), O(trig('4', r'\frac{\pi}{3}'), pol29(4, P/3)),
   O(trig('4', r'-\frac{\pi}{6}'), pol29(4, -P/6)), O(trig('4', r'\frac{\pi}{6}'), pol29(4, P/6))],
  r"$z=2-2\sqrt3\,i$ ، $|z|=\sqrt{4+12}=4$ ، وهو في الربع الرابع" "\n"
  r"زاوية الإسناد: $\tan\theta=\dfrac{2\sqrt3}{2}=\sqrt3 \Rightarrow \theta=\frac{\pi}{3}$ ، و $\text{Arg}(z)=-\frac{\pi}{3}$",
  truth=2-2*sqrt(3)*I, figure=figure('f29q19', fig_point29(2, -2*math.sqrt(3), r'$2$', r'$-2\sqrt{3}$', 'z', 5), 3.0, 3.0),
  tag='الصورة المثلثية من الشكل', lead=NOTE_I(19, 25)),
# [11o] 2026 #24: smaller angle between two numbers, a new quadrant pair III and IV: z1 = -1 - sqrt3 i (Arg -2 pi/3), z2 = 2 - 2i (Arg -pi/4) -> 5 pi/12
# (published pairs: I-III, II-I, IV-I, I-II, IV-II); options = the arguments added (11 pi/12), the reference angles subtracted (pi/12) and added (7 pi/12)
Q('f29q20', U4[1], 'medium',
  r"إذا كان: $z_1=-1-\sqrt{3}i$ ، $z_2=2-2i$ ، فإنّ قياس الزاوية الصغرى المحصورة بين $z_1$ و $z_2$ هو:",
  [O(r'\frac{5\pi}{12}', 5*P/12), O(r'\frac{11\pi}{12}', 11*P/12), O(r'\frac{\pi}{12}', P/12), O(r'\frac{7\pi}{12}', 7*P/12)],
  r"$\text{Arg}(z_1)=-\pi+\frac{\pi}{3}=-\frac{2\pi}{3}$ (الربع الثالث) ، $\text{Arg}(z_2)=-\frac{\pi}{4}$ (الربع الرابع)" "\n"
  r"الزاوية الصغرى: $-\frac{\pi}{4}-\left(-\frac{2\pi}{3}\right)=\frac{5\pi}{12}$",
  truth=smaller_angle(-1-sqrt(3)*I, 2-2*I), tag='الزاوية بين عددين مركبين'),
# [n29-21] NEW (not in papers 1-10; another form in f14q20): a number written like a trig form but with a NEGATIVE modulus, -2(cos pi/3 + i sin pi/3), is not a trig form: its
# standard form -1 - sqrt3 i lies in the 3rd quadrant, so Arg = -2 pi/3; source: 2008 book u4-l1 (the trig form needs r > 0); template 2025s #20 / 2026 #19
# (the argument of a given number); options = the minus dropped (pi/3), the minus put into the angle as -theta (-pi/3), pi added without the principal
# value (4 pi/3)
Q('f29q21', U4[1], 'medium',
  r"إذا كان: $z=-2\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right)$ ، فإنّ $\text{Arg}(z)$ هي:",
  [O(r'-\frac{2\pi}{3}', -2*P/3), O(r'\frac{\pi}{3}', P/3), O(r'-\frac{\pi}{3}', -P/3), O(r'\frac{4\pi}{3}', 4*P/3)],
  r"$z=-2\left(\frac12+\frac{\sqrt3}{2}i\right)=-1-\sqrt3\,i$ (الربع الثالث)" "\n"
  r"زاوية الإسناد $\frac{\pi}{3}$ ، إذن $\text{Arg}(z)=-\pi+\frac{\pi}{3}=-\frac{2\pi}{3}$",
  truth=lambda: arg(expand(-2*(cos(pi/3)+I*sin(pi/3)))), tag='السعة الرئيسة'),
# [12F] 2026 #20 (one operation on the shared z, w): first item of the shared stem, conj(z) - conj(w) (a new form: both numbers conjugated; published forms
# with one conjugate: z + conj(w) - 2i, z + 2 conj(w), conj(z) - 2w, conj(z) + 2w, z conj(w), conj(z) w); options = the conjugate taken of z or not x of w
# or not (the real part 1 is the same in all four)
Q('f29q22', U4[2], 'easy',
  r"ناتج $\bar{z}-\bar{w}$ هو:",
  [O('1-5i', 1-5*I), O('1-i', 1-I), O('1+i', 1+I), O('1+5i', 1+5*I)],
  r"$\bar z=2-3i$ ، $\bar w=1+2i$" "\n" r"$\bar z-\bar w=(2-3i)-(1+2i)=1-5i$",
  truth=expand(conjugate(Z29)-conjugate(W29)), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=2+3i$ ، $w=1-2i$", 22, 23)),
# [12F] 2026 #21 (the product zw) / 2024 #21 (a square): second item of the shared stem, z^2 w (a new form: a square times the other number; published:
# zw, z^2 - w^2, z^2 + w, z^2 - 2w, z^2 + conj(w), (z - w)^2, w^2); options = 2 x 2 of i^2 = +1 slips: in the square (z^2 = 13 + 12i) x in the product
Q('f29q23', U4[2], 'medium',
  r"ناتج $z^{2}w$ بالصورة القياسية هو:",
  [O('19+22i', 19+22*I), O('37-14i', 37-14*I), O('-29+22i', -29+22*I), O('-11-14i', -11-14*I)],
  r"$z^2=(2+3i)^2=4+12i+9i^2=-5+12i$" "\n" r"$z^2w=(-5+12i)(1-2i)=-5+10i+12i-24i^2=19+22i$",
  truth=expand(Z29**2*W29), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12k] 2026 #22: the two values of b that make a quotient real; here the number over its CONJUGATE, (b + 7i)/(b - 7i), made PURELY IMAGINARY: times the
# conjugate b + 7i of the denominator the numerator is (b + 7i)^2 = (b^2 - 49) + 14bi, so b^2 = 49 (the imaginary part 14b is not zero at b = +-7;
# published: (b + 16i)/(1 + bi) the model, (b - 25i)/(1 - bi), (a + 8i)/(2 + ai), (64 + bi)/(b + i), (-9 + bi)/(1 + bi), and the products (b + 18i)(2 - bi),
# (-25 + bi)(1 - bi)); options = +- list as the model (the root forgotten, b^2 = 49 read as 2b = 49, the root taken twice)
Q('f29q24', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ القيمتين المُمكنتين للثابت $b$ اللتين تجعلان $z$ عددًا تخيليًّا بحتًا هما:", (r'\dfrac{b+7i}{b-7i}', (b+7*I)/(b-7*I))),
  [O(r'\pm 7', S_(7, -7), 'set'), O(r'\pm 49', S_(49, -49), 'set'), O(r'\pm\frac{49}{2}', S_(R(49, 2), -R(49, 2)), 'set'), O(r'\pm\sqrt{7}', S_(sqrt(7), -sqrt(7)), 'set')],
  r"نضرب في مرافق المقام $b+7i$: $z=\dfrac{(b+7i)^2}{b^2+49}=\dfrac{b^2+14bi+49i^2}{b^2+49}=\dfrac{(b^2-49)+14bi}{b^2+49}$" "\n"
  r"تخيلي بحت: الجزء الحقيقي صفر: $b^2-49=0 \Rightarrow b=\pm7$ (والجزء التخيلي $14b=\pm98\ne0$)",
  truth=lambda: FiniteSet(*[r_ for r_ in solve(re(expand_complex((X+7*I)/(X-7*I))), X) if im(expand_complex((X+7*I)/(X-7*I))).subs(X, r_) != 0]),
  tag='قيمة ثابت تجعل العدد حقيقيًا أو تخيليًا'),
# [n29-25] NEW (not in papers 1-20): a region with a HOLE: the wedge pi/4 <= Arg(z) <= 3 pi/4 from O (both rays solid) outside the dashed circle
# |z - 2i| = 1, which lies inside the wedge (published regions: discs, annuli, discs cut by wedges or a bisector, wedges, rays; never the outside of a circle
# inside a wedge); source: 2008 book u4-l3 (regions by systems of inequalities); template 2026 #25; options = centre sign (a circle at -2i lies outside the
# wedge, so no hole) x which boundary is strict (the circle or the rays)
IndexQ('f29q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z-2i|>1$ ، $\frac{\pi}{4}\le\text{Arg}(z)\le\frac{3\pi}{4}$', R29_25),
   T(r'$|z-2i|\ge1$ ، $\frac{\pi}{4}<\text{Arg}(z)<\frac{3\pi}{4}$', both(outside(2j, 1), sector(0j, math.pi/4, 3*math.pi/4, lo_open=True, hi_open=True))),
   T(r'$|z+2i|>1$ ، $\frac{\pi}{4}\le\text{Arg}(z)\le\frac{3\pi}{4}$', both(outside(-2j, 1, strict=True), sector(0j, math.pi/4, 3*math.pi/4))),
   T(r'$|z+2i|\ge1$ ، $\frac{\pi}{4}<\text{Arg}(z)<\frac{3\pi}{4}$', both(outside(-2j, 1), sector(0j, math.pi/4, 3*math.pi/4, lo_open=True, hi_open=True)))],
  r"الدائرة متقطّعة، مركزها $(0,2)$ أي العدد $2i$ ونصف قطرها $1$ ، والمنطقة خارجها: $|z-2i|>1$" "\n"
  r"الشعاعان يبدآن من نقطة الأصل وكلاهما متصل: $\frac{\pi}{4}\le\text{Arg}(z)\le\frac{3\pi}{4}$",
  truth=region_truth(R29_25, PR29_25, 5), figure=figure('f29q25', fig_region2(R29_25, PR29_25, 5), 3.4, 3.4),
  tag='منطقة في المستوى المركب من الشكل'),
]
