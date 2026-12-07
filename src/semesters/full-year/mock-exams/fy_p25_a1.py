"""Full-year mock paper 25, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
import cmath
import math
import numpy as np
from sympy import S, Interval, cancel, solveset, symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
A25 = symbols('a')                                  # f25q1: the unknown coefficient of x^2
F25Q1 = 2*x**3 + A25*x**2 - 7*x + 1                 # f25q1: remainder 11 on (x - 2)
F25Q2 = x**3 + 24 - 5*x**2 - 2*x                    # f25q2: x^3 + 24 = 5x^2 + 2x, root -2 given
ZB25_19 = -5 - 2*I                                  # f25q19: the number drawn (the conjugate of z)
AL25_20 = arg(2 + 5*I)                              # f25q20: a sample first-quadrant z = 2 + 5i for the check (alpha = Arg z)
R25_25 = both(nearer(2 + 0j, 0j), closer(0j, 4j))   # f25q25: |z - 2| <= |z| (x >= 1, solid) and |z| < |z - 4i| (y < 2, dashed)
PR25_25 = [('seg', complex(1, -5), complex(1, 5), False), ('seg', complex(-5, 2), complex(5, 2), True)]


def fig_vec25(p_, nm, off, lim):
    """one complex number drawn as a vector from the origin on a numbered grid (2024s #19 style, f25q19: the drawn number is conj z)."""
    def draw(fig, ax):
        complex_axes(ax, lim)
        ax.annotate('', (p_.real, p_.imag), (0, 0),
                    arrowprops=dict(arrowstyle='-|>', color=LINE, lw=1.8, shrinkA=0, shrinkB=0, mutation_scale=12))
        ax.text(p_.real + off[0], p_.imag + off[1], f'${nm}$', fontsize=13, color=LINE)
    return draw


A25_1 = [
# ---------------- unit 1
# [c5] E (expected; WB u1-l1 #4), template 2026 #3: the remainder on (x - 2) is 11 -> the unknown coefficient a of the x^2 TERM (previous use f3q2: the
# x-term with (x + 3) and remainder 4; published: (x + 2), remainder -1); options = sign x magnitude, as the model: the zero taken -2 (a = 3) x the
# subtraction reversed when isolating 4a (4a = 3 - 11: a = -2; both: a = -3)
Q('f25q1', U1[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-2)$ يساوي $11$ ، فإنّ قيمة الثابت $a$ هي:", (r'2x^{3}+ax^{2}-7x+1', F25Q1)),
  [O('2', 2), O('3', 3), O('-2', -2), O('-3', -3)],
  r"صفر المقسوم عليه $x=2$ ، والباقي $f(2)=16+4a-14+1=3+4a$" "\n"
  r"$3+4a=11 \Rightarrow 4a=8 \Rightarrow a=2$",
  truth=lambda: solve(rem(F25Q1, 2)-11, A25)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [a1] 2026 #1: cubic written x^3 + c = ax^2 + bx (the constant on the left, both x^2 and x terms on the right), a NEGATIVE given root (-2) and the other
# two BOTH POSITIVE (published given roots: -5, -4, -3, -2 with roots of opposite signs; 4 with both negative); quotient x^2 - 7x + 12;
# options = sign of each root, as the model
Q('f25q2', U1[1], 'medium',
  F(r"إذا كان $x=-2$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ لها حلَّين آخرين هما:", (r'x^{3}+24', x**3+24), (r'5x^{2}+2x', 5*x**2+2*x)),
  [O(st('3', '4'), S_(3, 4), 'set'), O(st('-3', '-4'), S_(-3, -4), 'set'), O(st('3', '-4'), S_(3, -4), 'set'), O(st('-3', '4'), S_(-3, 4), 'set')],
  r"نكتب المعادلة بالصورة العامة: $x^3-5x^2-2x+24=0$ ، ونقسم قسمة تركيبية على الصفر $-2$: $1,\ -5,\ -2,\ 24 \to 1,\ -7,\ 12$ والباقي $0$" "\n"
  r"$x^2-7x+12=0 \Rightarrow (x-3)(x-4)=0 \Rightarrow x=3,\ x=4$",
  truth=lambda: other_roots(F25Q2, -2), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [p3] E (expected; WB u1-l2 #4), template 2026 #2: quadratic denominator to factor first; here a DIFFERENCE OF SQUARES with no middle term,
# 4x^2 - 9 = (2x - 3)(2x + 3), both factors with the coefficient 2 and the test values +-3/2 (published: the trinomials 2x^2 + 3x - 2, 2x^2 + 5x - 3,
# 2x^2 - x - 6, 3x^2 - 5x - 2, each with a monic factor); options = constants swapped x sign of the second fraction (as f6q3)
Q('f25q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{2x+9}{4x^{2}-9}', (2*x+9)/(4*x**2-9))),
  [O(r'\frac{2}{2x-3}-\frac{1}{2x+3}', 2/(2*x-3)-1/(2*x+3)), O(r'\frac{1}{2x-3}-\frac{2}{2x+3}', 1/(2*x-3)-2/(2*x+3)),
   O(r'\frac{2}{2x-3}+\frac{1}{2x+3}', 2/(2*x-3)+1/(2*x+3)), O(r'\frac{1}{2x-3}+\frac{2}{2x+3}', 1/(2*x-3)+2/(2*x+3))],
  r"$4x^2-9=(2x-3)(2x+3)$ ، و $2x+9=A(2x+3)+B(2x-3)$" "\n"
  r"$x=\frac32$: $12=6A \Rightarrow A=2$ ، و $x=-\frac32$: $6=-6B \Rightarrow B=-1$",
  truth=apart((2*x+9)/(4*x**2-9)), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i17] E (expected), template 2026 #4: sin theta from cot theta = -12/35 in the 4th quadrant (1 + cot^2 = csc^2, then the reciprocal; previous uses: sec from
# sin and cot from csc, both in the 3rd quadrant; published: sec from tan in the 2nd, csc from cos in the 4th); options = sign x sin vs cos (the sides
# 35 and 12 swapped)
Q('f25q4', U2[1], 'easy',
  r"إذا كان: $\cot\theta=-\frac{12}{35}$ ، حيث $\frac{3\pi}{2}<\theta<2\pi$ ، فإنّ قيمة $\sin\theta$ هي:",
  [O(r'-\frac{35}{37}', -R(35, 37)), O(r'\frac{35}{37}', R(35, 37)), O(r'-\frac{12}{37}', -R(12, 37)), O(r'\frac{12}{37}', R(12, 37))],
  r"$\csc^2\theta=1+\cot^2\theta=1+\frac{144}{1225}=\frac{1369}{1225} \Rightarrow \csc\theta=\pm\frac{37}{35}$" "\n"
  r"في الربع الرابع الجيب سالب: $\csc\theta=-\frac{37}{35}$ ، إذن $\sin\theta=-\frac{35}{37}$",
  truth=sin(2*pi-atan(R(35, 12))), tag='المتطابقات الأساسية'),
# [d5] E (expected; WB u2-l2 #1-2), template 2026 #5: simplest form of sin x cos x cos 2x, the double-angle formula used TWICE (previous use f7q6:
# cos^2 4x - sin^2 4x; published: 2 sin 5x cos 5x, 2 tan 5x/(1 - tan^2 5x), one step each); options = coefficient 1/4 vs 1/2 (the second halving
# forgotten) x angle 4x vs 2x (the angle not doubled at the second step)
Q('f25q5', U2[2], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\sin x\cos x\cos 2x', sin(x)*cos(x)*cos(2*x))),
  [O(r'\frac{1}{4}\sin 4x', sin(4*x)/4), O(r'\frac{1}{2}\sin 4x', sin(4*x)/2), O(r'\frac{1}{4}\sin 2x', sin(2*x)/4), O(r'\frac{1}{2}\sin 2x', sin(2*x)/2)],
  r"$\sin x\cos x=\frac12\sin2x$ ، فالمقدار $\frac12\sin2x\cos2x$" "\n"
  r"$\sin2x\cos2x=\frac12\sin4x$ ، إذن المقدار $\frac14\sin4x$",
  truth=sin(x)*cos(x)*cos(2*x), tag='التبسيط بمتطابقات ضعف الزاوية'),
# [n25-6] NEW (not in papers 1-10; another form in f20q6): which is equivalent to 2 tan x/(1 + tan^2 x) -> sin 2x (1 + tan^2 x = sec^2 x, then 2 sin x cos x), the PLUS sign
# that separates it from the tan 2x formula; source: 2008 book u2-l2 (double-angle identities proved with the Pythagorean identities, WB u2-l2 #17-18 style);
# template 2026 #6 (which is equivalent); options = sine vs tangent (the plus read as the minus of the tan 2x formula) x the factor 2 kept or dropped
# ((1/2) sin 2x = sin x cos x)
Q('f25q6', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{2\tan x}{1+\tan^{2}x}', 2*tan(x)/(1+tan(x)**2))),
  [O(r'\sin 2x', sin(2*x)), O(r'\tan 2x', tan(2*x)), O(r'\frac{1}{2}\sin 2x', sin(2*x)/2), O(r'\frac{1}{2}\tan 2x', tan(2*x)/2)],
  r"$1+\tan^2x=\sec^2x$ ، فالمقدار $\dfrac{2\tan x}{\sec^2x}=2\cdot\dfrac{\sin x}{\cos x}\cdot\cos^2x$" "\n"
  r"$=2\sin x\cos x=\sin2x$",
  truth=2*tan(x)/(1+tan(x)**2), tag='متطابقة ضعف الزاوية بدلالة الظل'),
# [e21] E (expected: shifted angle), template 2026 #8: tan(x + pi/6) = -1 in [0, 2pi), the TANGENT (previous use f10q8: cos(x + pi/3) = -1/2; published:
# sin(x - pi/3) = 1/2); u = x + pi/6 in [pi/6, 13pi/6) gives 3pi/4, 7pi/4; options = direction of the shift (subtract vs add pi/6) x the quadrants of
# tan u = -1 vs +1 (pi/4, 5pi/4)
Q('f25q7', U2[3], 'medium',
  r"حلول المعادلة: $\tan\left(x+\frac{\pi}{6}\right)=-1$ في الفترة $[0,\,2\pi)$ هي:",
  [O(st(r'\frac{7\pi}{12}', r'\frac{19\pi}{12}'), S_(7*pi/12, 19*pi/12), 'set'), O(st(r'\frac{11\pi}{12}', r'\frac{23\pi}{12}'), S_(11*pi/12, 23*pi/12), 'set'),
   O(st(r'\frac{\pi}{12}', r'\frac{13\pi}{12}'), S_(pi/12, 13*pi/12), 'set'), O(st(r'\frac{5\pi}{12}', r'\frac{17\pi}{12}'), S_(5*pi/12, 17*pi/12), 'set')],
  r"نفرض $u=x+\frac{\pi}{6}$ ، فإنّ $\frac{\pi}{6}\le u<\frac{13\pi}{6}$ ، و $\tan u=-1$ في الربعين الثاني والرابع: $u=\frac{3\pi}{4},\ \frac{7\pi}{4}$" "\n"
  r"$x=u-\frac{\pi}{6}$: $x=\frac{9\pi-2\pi}{12}=\frac{7\pi}{12}$ ، $x=\frac{21\pi-2\pi}{12}=\frac{19\pi}{12}$",
  truth=lambda: solveset(tan(x+pi/6)+1, x, Interval.Ropen(0, 2*pi)), tag='معادلة بزاوية مزاحة في فترة'),
# [e22] E (expected), template 2026 #8 (a double angle on an interval, options shifted out of it): cos^2 x - sin^2 x = -sqrt3/2 on [0, pi), the double-angle
# identity RECOGNISED (compressed into cos 2x) and then a multiple-angle equation (previous uses expand cos 2x into a quadratic, f3q8 f6q8 f11q7 f17q8;
# m8q10 factors sin 2x = cos x; published multiple angle: cos 2x = -1/2); 2x runs over [0, 2pi); options = halved or not (5pi/6, 7pi/6) x the identity's
# sign reversed (cos 2x = +sqrt3/2: pi/12, 11pi/12; both: pi/6, 11pi/6)
Q('f25q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-\frac{\sqrt{3}}{2}$ في الفترة $[0,\,\pi)$ هي:", (r'\cos^{2}x-\sin^{2}x', cos(x)**2-sin(x)**2)),
  [O(st(r'\frac{5\pi}{12}', r'\frac{7\pi}{12}'), S_(5*pi/12, 7*pi/12), 'set'), O(st(r'\frac{5\pi}{6}', r'\frac{7\pi}{6}'), S_(5*pi/6, 7*pi/6), 'set'),
   O(st(r'\frac{\pi}{12}', r'\frac{11\pi}{12}'), S_(pi/12, 11*pi/12), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{11\pi}{6}'), S_(pi/6, 11*pi/6), 'set')],
  r"$\cos^2x-\sin^2x=\cos2x$ ، فالمعادلة $\cos2x=-\frac{\sqrt3}{2}$ ، و $0\le x<\pi \Rightarrow 0\le 2x<2\pi$" "\n"
  r"$2x=\frac{5\pi}{6},\ \frac{7\pi}{6} \Rightarrow x=\frac{5\pi}{12},\ \frac{7\pi}{12}$",
  truth=lambda: solveset(cos(x)**2-sin(x)**2+sqrt(3)/2, x, Interval.Ropen(0, pi)), tag='معادلة باستعمال متطابقة ضعف الزاوية'),
# ---------------- unit 4
# [11d] 2024s #19: a vector in the Argand plane, asked the other way: the figure shows conj z (-5 - 2i, 3rd quadrant) and z is asked (previous uses: z drawn,
# conj z asked, in the 2nd and 1st quadrants; published: 4th and 3rd); options = coordinates read correctly vs swapped (-2 - 5i) x the right sign change
# (imaginary part) vs the wrong one (real part)
Q('f25q19', U4[1], 'easy',
  r"معتمدًا المستوى المركّب الآتي الذي يُبيّن مرافق العدد المركّب $z$ ، فإنّ العدد $z$ هو:",
  [O(r'z=-5+2i', -5+2*I, 'eq'), O(r'z=5-2i', 5-2*I, 'eq'), O(r'z=-2+5i', -2+5*I, 'eq'), O(r'z=2-5i', 2-5*I, 'eq')],
  r"من الشكل: $\bar z=-5-2i$" "\n" r"مرافق المرافق هو العدد نفسه: $z=\overline{\bar z}=-5+2i$",
  truth=conjugate(ZB25_19), figure=figure('f25q19', fig_vec25(complex(-5, -2), r'\bar{z}', (-1.0, -0.85), 6), 3.0, 3.0),
  tag='المرافق من التمثيل البياني', lead=NOTE_I(19, 25)),
# [n25-20] NEW (not in papers 1-10; another form in f16q19): Arg(iz) in terms of alpha = Arg(z) for z in the 1st quadrant (multiplying by i adds pi/2: iz = -b + ai);
# source: 2008 book u4-l2 (the argument of a product, i = cos(pi/2) + i sin(pi/2)); template 2024 #20 (Arg of a related number in terms of alpha);
# options = i vs -i (the rotation's direction: alpha - pi/2) x z vs conj z (the parts read b + ai: pi/2 - alpha; both: -alpha - pi/2)
Q('f25q20', U4[1], 'medium',
  r"إذا كان $z=a+bi$ ، حيث $a>0$ ، $b>0$ ، وكان: $\text{Arg}(z)=\alpha$ ، فإنّ $\text{Arg}(iz)$ هي:",
  [O(r'\alpha+\frac{\pi}{2}', AL25_20+P/2, sym={'alpha': AL25_20}), O(r'\alpha-\frac{\pi}{2}', AL25_20-P/2, sym={'alpha': AL25_20}),
   O(r'\frac{\pi}{2}-\alpha', P/2-AL25_20, sym={'alpha': AL25_20}), O(r'-\alpha-\frac{\pi}{2}', -AL25_20-P/2, sym={'alpha': AL25_20})],
  r"$iz=i(a+bi)=ai+bi^2=-b+ai$ ، وهو في الربع الثاني" "\n"
  r"$\text{Arg}(iz)=\text{Arg}(i)+\text{Arg}(z)=\frac{\pi}{2}+\alpha$ ، وهي بين $\frac{\pi}{2}$ و $\pi$",
  truth=arg(I*(2 + 5*I)), tag='السعة الرئيسة'),
# [12F] 2026 #20 (z + iw + k) / 2026r #22 (az + bw): first item of the shared stem, (1 + i)z - w, a COMPLEX coefficient (a new form: papers 1-20 used
# real or pure imaginary coefficients); options = real part (i^2 = -1 vs +1 in (1 + i)z: -1 vs 3) x imaginary part (the minus distributed on the i of w
# or not: 4 vs 6)
Q('f25q21', U4[2], 'easy',
  r"ناتج $(1+i)z-w$ هو:",
  [O('-1+4i', -1+4*I), O('3+4i', 3+4*I), O('-1+6i', -1+6*I), O('3+6i', 3+6*I)],
  r"$(1+i)(3+2i)=3+2i+3i+2i^2=1+5i$" "\n" r"$(1+5i)-(2+i)=-1+4i$",
  truth=expand((1+I)*(3+2*I)-(2+I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=3+2i$ ، $w=2+i$", 21, 22)),
# [12F] 2026 #21 (the product zw): second item of the shared stem, (z - w) conj(w), a difference times a conjugate (new form); options = real part x
# imaginary part from the two slips (i^2 = +1: 1 + i; w not conjugated: 1 + 3i; both: 3 + 3i)
Q('f25q22', U4[2], 'medium',
  r"ناتج $(z-w)\,\bar{w}$ هو:",
  [O('3+i', 3+I), O('1+i', 1+I), O('1+3i', 1+3*I), O('3+3i', 3+3*I)],
  r"$z-w=(3+2i)-(2+i)=1+i$ ، و $\bar w=2-i$" "\n" r"$(1+i)(2-i)=2-i+2i-i^2=3+i$",
  truth=expand((3+2*I-(2+I))*conjugate(2+I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12j2] 2025s #24 (a - ki is a root of x^2 - cx + b -> b), asked the other way: a + 2i (a > 0) is a root of x^2 + cx + 13 = 0 -> the MIDDLE coefficient c
# (the product a^2 + 4 = 13 gives a = 3 first, then the sum; previous use f16q23 and the published ones ask b); options = sign (the sum of the roots is -c)
# x the sum of the roots 2a vs a
Q('f25q23', U4[2], 'medium',
  r"إذا كان العدد $a+2i$ ، حيث $a>0$ ، جذرًا للمعادلة: $x^{2}+cx+13=0$ ، حيث $c$ عدد حقيقي، فإنّ قيمة $c$ هي:",
  [O('-6', -6), O('6', 6), O('-3', -3), O('3', 3)],
  r"الجذر الآخر هو المرافق $a-2i$ ، وحاصل ضرب الجذرين: $a^2+4=13 \Rightarrow a=3$" "\n"
  r"مجموع الجذرين $2a=6=-c \Rightarrow c=-6$",
  truth=lambda: -2*[a_ for a_ in solve(A25**2+4-13, A25) if a_ > 0][0], tag='معادلة تربيعية بمعلومية جذر مركب'),
# [n25-24] NEW (not in papers 1-20, which use the parallelogram only for vectors in unit 6): the fourth vertex of the parallelogram ABCD in the complex
# plane, z_D = z_A + z_C - z_B (AD = BC as complex numbers); source: 2008 book u4-l2 (addition and subtraction drawn as vectors); template 2025 #23
# (a polygon in the complex plane from given vertices), no figure; options = list (AB taken as the diagonal: A + B - C; BC taken as the diagonal:
# B + C - A; the centre (A + C)/2 taken as the vertex D)
Q('f25q24', U4[2], 'medium',
  r"إذا كانت النقاط $A$ ، $B$ ، $C$ التي تُمثِّل الأعداد المركّبة: $-1+2i$ ، $2+3i$ ، $4-i$ على الترتيب ثلاثة رؤوس متتالية لمتوازي الأضلاع $ABCD$ ، فإنّ العدد المركّب الذي تُمثِّله النقطة $D$ هو:",
  [O('1-2i', 1-2*I), O('-3+6i', -3+6*I), O('7', 7), O(r'\frac{3}{2}+\frac{1}{2}i', R(3, 2)+I/2)],
  r"في متوازي الأضلاع $\overrightarrow{AD}=\overrightarrow{BC}$ ، أي $z_D-z_A=z_C-z_B$" "\n"
  r"$z_D=z_A+z_C-z_B=(-1+2i)+(4-i)-(2+3i)=1-2i$",
  truth=expand((-1+2*I)+(4-I)-(2+3*I)), tag='تمثيل العمليات في المستوى المركب'),
# [n25-25] NEW (not in papers 1-20): a region bounded by TWO perpendicular bisectors, |z - 2| <= |z| (the line x = 1, solid) and |z| < |z - 4i| (the line
# y = 2, dashed): a quarter-plane (papers 1-20: one bisector as a line, or one half-plane cutting a disc); source: 2008 book u4-l3 (|z - z1| <= |z - z2| is a
# half-plane); template 2026 #25 (a system read from the shaded region); options = the side of each line (nearer to the first or the second point) x
# which line is strict
IndexQ('f25q25', U4[3], 'medium',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z-2|\le|z|$ ، $|z|<|z-4i|$', R25_25),
   T(r'$|z-2|<|z|$ ، $|z|\le|z-4i|$', both(closer(2 + 0j, 0j), nearer(0j, 4j))),
   T(r'$|z-2|\ge|z|$ ، $|z|>|z-4i|$', both(nearer(0j, 2 + 0j), closer(4j, 0j))),
   T(r'$|z-2|>|z|$ ، $|z|\ge|z-4i|$', both(closer(0j, 2 + 0j), nearer(4j, 0j)))],
  r"المستقيم الرأسي $x=1$ هو العمود المنصِّف للقطعة بين $0$ و $2$ ، والمنطقة عن يمينه (أقرب إلى $2$) ، وهو متصل: $|z-2|\le|z|$" "\n"
  r"المستقيم الأفقي $y=2$ هو العمود المنصِّف للقطعة بين $0$ و $4i$ ، والمنطقة تحته (أقرب إلى $0$) ، وهو متقطّع: $|z|<|z-4i|$",
  truth=region_truth(R25_25, PR25_25, 5), figure=figure('f25q25', fig_region2(R25_25, PR25_25, 5), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
