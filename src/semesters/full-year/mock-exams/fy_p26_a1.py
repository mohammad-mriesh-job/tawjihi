"""Full-year mock paper 26, items 1-8 and 19-25 (units 1, 2, 4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
import math
from sympy import symbols
from s1_helpers import *

# ------------------------------------------------------------------ constants and helpers of this part
K26 = symbols('k')                               # f26q1: the unknown coefficient
A26, B26 = symbols('a b')                        # f26q2: leading coefficient; f26q3: the numerator constants
F26Q1 = x**51 + K26*x**24 - 3                    # f26q1: high powers, remainder 4 on (x + 1)
Z26, W26 = 5 - 5*I, 2 + I                        # f26q21-22: the shared stem
R26_25 = both(disk(0j, 3), outside(2 + 0j, 2, strict=True))      # f26q25: inside |z| = 3 (solid), outside |z - 2| = 2 (dashed)
PR26_25 = [('arc', 0j, 3, False, (0.0, 2*math.pi)), ('arc', 2 + 0j, 2, True, (0.0, 2*math.pi))]


A26_1 = [
# ---------------- unit 1
# [c6] 2026 #3 (remainder given -> the constant), with high powers (E): x^51 + kx^24 - 3 has the remainder 4 on (x + 1) -> k; the unknown sits on the
# EVEN power (published: the remainder asked of 2x^25 - x^12 + 6 and of x^17 + 3x^16 - 5, no unknown); options = sign x magnitude, as the model: the
# odd power taken as +1 (k = 6), the even power taken as -1 (k = -8), both (k = -6)
Q('f26q1', U1[1], 'medium',
  F(r"إذا كان باقي قسمة الاقتران: $f(x)=«0»$ على $(x+1)$ يساوي $4$ ، فإنّ قيمة الثابت $k$ هي:", (r'x^{51}+kx^{24}-3', F26Q1)),
  [O('8', 8), O('6', 6), O('-8', -8), O('-6', -6)],
  r"صفر المقسوم عليه $x=-1$ ، و $(-1)^{51}=-1$ (أس فردي) ، و $(-1)^{24}=1$ (أس زوجي)" "\n"
  r"$f(-1)=-1+k-3=k-4=4 \Rightarrow k=8$",
  truth=lambda: solve(rem(F26Q1, -1) - 4, K26)[0], tag='نظرية الباقي: قوى عالية'),
# [n26-2] NEW (not in papers 1-20): the factor theorem read backwards, a cubic from its three zeros (-1, 2, 4) and the value f(0) = 16 -> the leading
# coefficient; source: 2008 book u1-l1 (factor theorem: c is a zero <=> (x - c) is a factor); template 2026 #3 (a condition on f -> one constant):
# f(x) = a(x + 1)(x - 2)(x - 4); options = sign of the factors (x - c written as x + c: a = -2) x 8a = 16 solved upside down (a = 1/2)
Q('f26q2', U1[1], 'easy',
  r"إذا كان $f(x)$ كثير حدود من الدرجة الثالثة، أصفاره: $-1,\ 2,\ 4$ ، وكان: $f(0)=16$ ، فإنّ المعامل الرئيس لـ $f(x)$ هو:",
  [O('2', 2), O('-2', -2), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{2}', -R(1, 2))],
  r"بنظرية العوامل: $f(x)=a(x+1)(x-2)(x-4)$ ، حيث $a$ المعامل الرئيس" "\n"
  r"$f(0)=a(1)(-2)(-4)=8a=16 \Rightarrow a=2$",
  truth=lambda: solve(A26*(0 + 1)*(0 - 2)*(0 - 4) - 16, A26)[0], tag='نظرية العوامل وإيجاد ثابت'),
# [p15] E (expected), template 2026 #2 (the repeated linear factor of the model): unknowns in the numerator, (ax + b)/(x + 2)^2 = 3/(x + 2) - 4/(x + 2)^2
# -> b (published: (ax + b)/((x - 2)(x + 1)) = 3/(x - 2) + 4/(x + 1) -> a + b in f1q3; b asked with distinct factors, all plus; a + b with a
# subtracted fraction); options = sign of -4 lost (b = 10) x the second numerator also multiplied by (x + 2) (b = -2), both (b = 14)
Q('f26q3', U1[2], 'medium',
  r"إذا كان: $\dfrac{ax+b}{(x+2)^{2}}=\dfrac{3}{x+2}-\dfrac{4}{(x+2)^{2}}$ ، حيث $a$ و $b$ ثابتان، فإنّ قيمة $b$ هي:",
  [O('2', 2), O('10', 10), O('-2', -2), O('14', 14)],
  r"بتوحيد المقامات في الطرف الأيمن: $\dfrac{3(x+2)-4}{(x+2)^2}=\dfrac{3x+2}{(x+2)^2}$" "\n"
  r"بمقارنة البسطين: $ax+b=3x+2$ ، إذن $a=3$ ، $b=2$",
  truth=lambda: solve(Poly(A26*x + B26 - (3*(x + 2) - 4), x).all_coeffs(), [A26, B26])[B26], tag='إيجاد ثوابت في التجزئة'),
# ---------------- unit 2
# [i8] E (expected; WB u2-l1 #13), template 2026 #5: the compressed TANGENT form (tan A + tan B)/(1 - tan A tan B) = tan(A + B), 82.5 deg and 37.5 deg
# -> tan 120 deg (published: the cosine forms cos 135 cos 15 + sin 135 sin 15, cos 52.5 cos 7.5 - sin 52.5 sin 7.5; the sine forms, also in radians);
# options = sum vs difference of the angles (tan 45 deg = 1) x sign of tan 120 deg (2nd quadrant) kept or lost
Q('f26q4', U2[1], 'easy',
  r"قيمة المقدار: $\dfrac{\tan82.5^\circ+\tan37.5^\circ}{1-\tan82.5^\circ\tan37.5^\circ}$ هي:",
  [O(r'-\sqrt{3}', -sqrt(3)), O(r'\sqrt{3}', sqrt(3)), O('1', 1), O('-1', -1)],
  r"$\dfrac{\tan A+\tan B}{1-\tan A\tan B}=\tan(A+B)$" "\n"
  r"$\tan(82.5^\circ+37.5^\circ)=\tan120^\circ=-\tan60^\circ=-\sqrt3$ (الزاوية في الربع الثاني)",
  truth=(tan(11*pi/24) + tan(5*pi/24))/(1 - tan(11*pi/24)*tan(5*pi/24)), tag='قيم دقيقة بمتطابقات المجموع والفرق'),
# [i15] E (expected), template 2026 #6: which is NOT an identity; used: the false one a Pythagorean form with sec and csc mixed up (u2e7q4), an
# odd function treated as even (f4q5); here the third kind, a COFUNCTION slip: sec(pi/2 - x) = sec x (the ratio not switched to its
# cofunction), beside the true cofunction csc(pi/2 - x) = sec x; options = the false relation, the true cofunction, a true Pythagorean form
# written with a minus (tan^2 x - sec^2 x = -1), a true odd function (cot(-x) = -cot x)
IndexQ('f26q5', U2[1], 'easy',
  r"أيُّ الآتية **ليست** متطابقة؟",
  [O(r'\sec\left(\frac{\pi}{2}-x\right)=\sec x', sec(pi/2-x)-sec(x), 'rel'), O(r'\csc\left(\frac{\pi}{2}-x\right)=\sec x', csc(pi/2-x)-sec(x), 'rel'),
   O(r'\tan^{2}x-\sec^{2}x=-1', tan(x)**2-sec(x)**2+1, 'rel'), O(r'\cot(-x)=-\cot x', cot(-x)+cot(x), 'rel')],
  r"الاقترانان $\sec$ و $\csc$ متتامّان: $\sec\left(\frac{\pi}{2}-x\right)=\csc x$ ، فالعلاقة $\sec\left(\frac{\pi}{2}-x\right)=\sec x$ ليست متطابقة." "\n"
  r"أما البقية فمتطابقات: $\csc\left(\frac{\pi}{2}-x\right)=\sec x$ ، و $1+\tan^2x=\sec^2x$ ، و $\cot$ اقتران فردي.",
  truth=lambda vals: only(vals, lambda d_: not same(d_, 0)), tag='المتطابقات: الزوايا المنتسبة والزوجية والفردية'),
# [d6] E (expected; WB u2-l2 #3), template 2026 #5 (simplest form): the half-angle fraction with sin on TOP and a plus below, sin 12x/(1 + cos 12x)
# -> tan 6x (published: (1 + cos 10x)/sin 10x -> cot 5x, (1 - cos 6x)/sin 6x, sin 8x/(1 - cos 8x)); options = angle halved or not x tan/cot
# (1 + cos 2A taken as 2 sin^2 A)
Q('f26q6', U2[2], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{\sin 12x}{1+\cos 12x}', sin(12*x)/(1 + cos(12*x)))),
  [O(r'\tan 6x', tan(6*x)), O(r'\cot 6x', cot(6*x)), O(r'\tan 12x', tan(12*x)), O(r'\cot 12x', cot(12*x))],
  r"$\sin12x=2\sin6x\cos6x$ ، و $1+\cos12x=2\cos^26x$" "\n"
  r"$\dfrac{2\sin6x\cos6x}{2\cos^26x}=\dfrac{\sin6x}{\cos6x}=\tan6x$",
  truth=sin(12*x)/(1 + cos(12*x)), tag='تقليص القوة ونصف الزاوية'),
# [n26-7] NEW (not in papers 1-10; another form in f18q8): a trig equation solved by sum-to-product, cos 3x + cos x = 0 -> 2 cos 2x cos x = 0 on [0, pi]; source: 2008 book
# u2-l3 (equations solved with the identities of u2-l2; papers 1-20 use sum-to-product only to simplify, f10q6, f14q6); template 2026 #8 (an identity
# first, solutions in an interval, the plural stem); options = the cosine-sum formula vs the cosine-difference one (2 sin 2x sin x = 0: 0, pi/2, pi)
# x both factors kept vs one factor divided out (cos x: pi/4, 3pi/4; sin 2x: 0, pi)
Q('f26q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $[0,\,\pi]$ هي:", (r'\cos 3x+\cos x', cos(3*x) + cos(x))),
  [O(st(r'\frac{\pi}{4}', r'\frac{\pi}{2}', r'\frac{3\pi}{4}'), S_(P/4, P/2, 3*P/4), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{3\pi}{4}'), S_(P/4, 3*P/4), 'set'),
   O(st('0', r'\frac{\pi}{2}', r'\pi'), S_(0, P/2, P), 'set'), O(st('0', r'\pi'), S_(0, P), 'set')],
  r"$\cos3x+\cos x=2\cos\dfrac{3x+x}{2}\cos\dfrac{3x-x}{2}=2\cos2x\cos x=0$" "\n"
  r"$\cos2x=0 \Rightarrow 2x=\frac{\pi}{2},\ \frac{3\pi}{2} \Rightarrow x=\frac{\pi}{4},\ \frac{3\pi}{4}$ ، أو $\cos x=0 \Rightarrow x=\frac{\pi}{2}$",
  truth=lambda: sols(cos(3*x) + cos(x), 0, pi, closed_hi=True), tag='معادلة باستعمال تحويل المجموع إلى ضرب'),
# [e24] E (expected), template 2026 #8: a ratio equal to a multiple of its reciprocal in an interval; used: 2 sin x = csc x on (0, pi) (m4q9),
# sec x = 4 cos x on [0, 2pi) (u2e8q12), 3 tan x = cot x on [0, 2pi) (f9q8), 4 cos x = 3 sec x on (0, pi) (f13q8); here csc x = 4 sin x on
# (pi, 2pi), where sin x < 0 keeps only the root sin x = -1/2 -> 7pi/6, 11pi/6; options = 2x2 grid: the interval respected (two values) or
# ignored (all four of sin x = +-1/2) x the reference angle pi/6 or pi/3 (sin = 1/2 read as cos = 1/2)
Q('f26q8', U2[3], 'easy',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $(\pi,\,2\pi)$ هي:", (r'\csc x', csc(x)), (r'4\sin x', 4*sin(x))),
  [O(st(r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(7*P/6, 11*P/6), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}', r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 5*P/6, 7*P/6, 11*P/6), 'set'),
   O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}', r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 2*P/3, 4*P/3, 5*P/3), 'set')],
  r"نضرب في $\sin x\ne0$: $1=4\sin^2x \Rightarrow \sin^2x=\frac14 \Rightarrow \sin x=\pm\frac12$" "\n"
  r"في $(\pi,\,2\pi)$ الجيب سالب، فيبقى $\sin x=-\frac12$: $x=\pi+\frac{\pi}{6}=\frac{7\pi}{6}$ ، و $x=2\pi-\frac{\pi}{6}=\frac{11\pi}{6}$",
  truth=lambda: sols(csc(x) - 4*sin(x), pi, 2*pi, closed_lo=False), tag='معادلة فيها مقلوب نسبة'),
# ---------------- unit 4
# [11c] 2024 #19: the modulus fixes the positive constant; here the modulus of a SHIFTED number, z = 2 + ki with k > 0 and |z + 1| = 5 (add 1 to the real
# part first: 3 + ki, the distance of z from -1; published: |z| itself for c + ai with c = -2, 2, -sqrt5, -2 sqrt5, and 2023 #20's k in a fraction);
# options = 2 x 2 value grid as the published uses: the shift done the wrong way, z - 1 = 1 + ki (k^2 = 24) x root taken or forgotten (16, 24)
Q('f26q19', U4[1], 'easy',
  r"إذا كان: $z=2+ki$ ، حيث $k>0$ ، وكان: $|z+1|=5$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('4', 4), O(r'2\sqrt{6}', 2*sqrt(6)), O('16', 16), O('24', 24)],
  r"$z+1=(2+1)+ki=3+ki$" "\n"
  r"$|z+1|=\sqrt{3^2+k^2}=5 \Rightarrow 9+k^2=25 \Rightarrow k^2=16 \Rightarrow k=4$ (لأنّ $k>0$)",
  truth=lambda: [r_ for r_ in solve((2 + 1)**2 + X**2 - 25, X) if r_ > 0][0], tag='المقياس والعمليات', lead=NOTE_I(19, 25)),
# [11e] 2024s #21: |z| and an Arg interval fix a constant; here the unknown is the REAL part, z = k - 8i with |z| = 17 and -pi < Arg(z) < -pi/2 (3rd
# quadrant, so k < 0; published: z = a + ik with the unknown imaginary part in the 2nd, 3rd and 4th quadrants and the lower half-plane, 6-8-10 and
# 5-12-13); options = sign (quadrant from the interval) x magnitude (sqrt(17 - 8) = 3, the moduli subtracted without squaring)
Q('f26q20', U4[1], 'medium',
  r"إذا كان: $z=k-8i$ ، وكان: $|z|=17$ ، و $-\pi<\text{Arg}(z)<-\frac{\pi}{2}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('-15', -15), O('15', 15), O('-3', -3), O('3', 3)],
  r"$|z|=\sqrt{k^2+(-8)^2}=17 \Rightarrow k^2+64=289 \Rightarrow k^2=225 \Rightarrow k=\pm15$" "\n"
  r"$-\pi<\text{Arg}(z)<-\frac{\pi}{2}$: الربع الثالث، فالجزء الحقيقي سالب: $k=-15$",
  truth=lambda: [r_ for r_ in solve(X**2 + 64 - 289, X) if r_ < 0][0], tag='إيجاد ثابت بمعلومية المقياس'),
# [12F] 2026 #20 (z + iw + k): first item of the shared stem, z + i^3 w (a new form: a power of i in the operation, 2023 #18's skill inside the shared stem;
# papers 1-20 used i and 2i only); options = real part x imaginary part from the two slips: i^3 taken as i (z + iw: 4 - 3i) x i^2 = +1 in the product
# (4 - 7i), both (6 - 3i)
Q('f26q21', U4[2], 'easy',
  r"ناتج $z+i^{3}w$ هو:",
  [O('6-7i', 6 - 7*I), O('4-3i', 4 - 3*I), O('4-7i', 4 - 7*I), O('6-3i', 6 - 3*I)],
  r"$i^3=i^2\cdot i=-i$ ، إذن $z+i^3w=z-iw$" "\n" r"$(5-5i)-i(2+i)=5-5i-2i-i^2=5+1-7i=6-7i$",
  truth=expand(Z26 + I**3*W26), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=5-5i$ ، $w=2+i$", 21, 22)),
# [12F] 2026r #21 (z/w in standard form): second item of the shared stem, z / conj(w) (a new form: the denominator is a conjugate, so the factor is w
# itself; published quotients: z/w, w/z, z/(1 + i), (z + w)/(2i), (z - w)/i, 1/z + w/|z|^2); options = the bar ignored (z/w: 1 - 3i) x i^2 = +1 in the
# numerator (1 - i), both (3 - 3i)
Q('f26q22', U4[2], 'medium',
  r"ناتج $\dfrac{z}{\bar{w}}$ بالصورة القياسية هو:",
  [O('3-i', 3 - I), O('1-3i', 1 - 3*I), O('1-i', 1 - I), O('3-3i', 3 - 3*I)],
  r"$\bar w=2-i$ ، ونضرب البسط والمقام في مرافق المقام $2+i$" "\n"
  r"$\dfrac{(5-5i)(2+i)}{(2-i)(2+i)}=\dfrac{10+5i-10i-5i^2}{5}=\dfrac{15-5i}{5}=3-i$",
  truth=Z26/conjugate(W26), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12j3] 2026r #24: a complex root of a real quadratic -> a + b, here with leading coefficient 2: 2x^2 + ax + b = 0 with the root 1 + 2i (published: monic
# x^2 + ax + b with -3 + i, 4 - 2i; -2 + ai with one unknown part); options = sign of a (sum of the roots 2 = -a/2) x the leading coefficient 2 used or
# forgotten (a = -2, b = 5: 3), both (7)
Q('f26q23', U4[2], 'medium',
  r"إذا كان: $1+2i$ أحد جذري المعادلة: $2x^{2}+ax+b=0$ ، حيث $a$ و $b$ عددان حقيقيان، فإنّ قيمة $a+b$ هي:",
  [O('6', 6), O('14', 14), O('3', 3), O('7', 7)],
  r"الجذر الآخر هو المرافق $1-2i$ ، مجموع الجذرين $2=-\dfrac{a}{2} \Rightarrow a=-4$" "\n"
  r"ناتج ضربهما $(1+2i)(1-2i)=1+4=5=\dfrac{b}{2} \Rightarrow b=10$ ، إذن $a+b=6$",
  truth=lambda: (lambda e_: (lambda s_: s_[X] + s_[Y])(solve([re(e_), im(e_)], [X, Y])))(expand(2*(1 + 2*I)**2 + X*(1 + 2*I) + Y)),
  tag='معادلة تربيعية بمعلومية جذر مركب'),
# [12c] 2023 #23: a square root of the given form; here the unknown is the REAL PART OF THE NUMBER: a + 3i is a square root of b - 24i -> b (the imaginary
# part gives a = -4 at once, then b = a^2 - 9; published: a + 6i of -35 - 12i, a - 3i of 16 - 30i, a + i sqrt5, 3 + bi of 5 - 12i, all asking the root's
# part); options = i^2 = +1 when squaring (b = a^2 + 9 = 25) x the 2 of the middle term forgotten (3a = -24: a = -8, b = 55), both (73)
Q('f26q24', U4[2], 'medium',
  r"إذا كان: $a+3i$ أحد الجذرين التربيعيين للعدد المركّب $b-24i$ ، حيث $a$ و $b$ عددان حقيقيان، فإنّ قيمة $b$ هي:",
  [O('7', 7), O('25', 25), O('55', 55), O('73', 73)],
  r"$(a+3i)^2=a^2+6ai+9i^2=(a^2-9)+6ai=b-24i$" "\n"
  r"الجزء التخيلي: $6a=-24 \Rightarrow a=-4$ ، والجزء الحقيقي: $b=16-9=7$",
  truth=lambda: (lambda a_: re(expand((a_ + 3*I)**2)))(solve(im(expand((X + 3*I)**2)) + 24, X)[0]), tag='الجذور التربيعية للعدد المركب'),
# [n26-25] NEW (not in papers 1-20): a drawn region INSIDE one circle and OUTSIDE another, not concentric (a crescent): |z| <= 3 (solid) and |z - 2| > 2
# (dashed, through O); source: 2008 book u4-l3 (|z - z0| > r is the outside of a circle) with the annulus of 2025 #25 (concentric) as the template;
# papers 1-20: discs, annuli, wedges, a disc cut by a wedge or by a bisector; options = centre sign of the second circle x which circle is strict
IndexQ('f26q25', U4[3], 'medium',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z|\le3$ ، $|z-2|>2$', R26_25),
   T(r'$|z|<3$ ، $|z-2|\ge2$', both(disk(0j, 3, strict=True), outside(2 + 0j, 2))),
   T(r'$|z|\le3$ ، $|z+2|>2$', both(disk(0j, 3), outside(-2 + 0j, 2, strict=True))),
   T(r'$|z|<3$ ، $|z+2|\ge2$', both(disk(0j, 3, strict=True), outside(-2 + 0j, 2)))],
  r"الدائرة الكبيرة متصلة، مركزها الأصل ونصف قطرها $3$ ، والمنطقة داخلها: $|z|\le3$" "\n"
  r"الدائرة الصغيرة متقطّعة، مركزها $(2,0)$ أي العدد $2$ ونصف قطرها $2$ ، والمنطقة خارجها: $|z-2|>2$",
  truth=region_truth(R26_25, PR26_25, 5), figure=figure('f26q25', fig_region2(R26_25, PR26_25, 5), 3.4, 3.4),
  tag='منطقة في المستوى المركب من الشكل'),
]
