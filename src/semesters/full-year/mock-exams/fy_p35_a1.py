"""Full-year mock paper 35, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with
its [code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that
papers 1-30 do not ask (BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 35, part a1)
H35 = symbols('h')                                   # f35q5: the increment h of the difference quotient
Z35, W35 = 1 + 2*I, 4 - 3*I                          # f35q21-22: the shared z, w (w is a root of x^2 - 8x + 25)
C35 = 3 + 1j                                         # f35q25: centre of the closed disc (it touches the imaginary axis at i)
R35_25 = disk(C35, 3)
PR35_25 = [('arc', C35, 3, False, (0.0, 2*math.pi))]


A35_1 = [
# ---------------- unit 1
# [bg1.1-1] BOOK gap (not in papers 1-30): irrational roots: one root given, the quotient's roots come from the quadratic formula; book S1 p. 21
# ex 13, 15 and p. 35 test 16; template 2026 #1 (one root given -> the other two roots): x^3 + 4 = 6x with x = 2, the quotient x^2 + 2x - 2
# (the x^2 term is missing, a 0 in the synthetic division as book ex 15) -> -1 +- sqrt3 (published: integer roots only, f2q1, f5q1, f25q2);
# options = sign of the real part (-b taken as b: 1 +- sqrt3) x the root of 12 halved or not (only -2 divided by 2: -1 +- 2 sqrt3)
Q('f35q1', U1[1], 'medium',
  F(r"إذا كان $x=2$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ لها حلَّين آخرين هما:", (r'x^{3}+4', x**3+4), (r'6x', 6*x)),
  [O(st(r'-1+\sqrt{3}', r'-1-\sqrt{3}'), S_(-1+sqrt(3), -1-sqrt(3)), 'set'), O(st(r'1+\sqrt{3}', r'1-\sqrt{3}'), S_(1+sqrt(3), 1-sqrt(3)), 'set'),
   O(st(r'-1+2\sqrt{3}', r'-1-2\sqrt{3}'), S_(-1+2*sqrt(3), -1-2*sqrt(3)), 'set'),
   O(st(r'1+2\sqrt{3}', r'1-2\sqrt{3}'), S_(1+2*sqrt(3), 1-2*sqrt(3)), 'set')],
  r"$x^3-6x+4=0$ ، والقسمة التركيبية على $(x-2)$: $1,\ 0,\ -6,\ 4 \to 1,\ 2,\ -2$ والباقي $0$" "\n"
  r"$x^2+2x-2=0 \Rightarrow x=\dfrac{-2\pm\sqrt{4+8}}{2}=\dfrac{-2\pm2\sqrt3}{2}=-1\pm\sqrt3$",
  truth=lambda: other_roots(x**3-6*x+4, 2), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [bg1.1-5] BOOK gap (not in papers 1-30): the remainder on a general quadratic divisor (x - a)(x - b) from two remainders, r = px + q from a
# 2 x 2 system; book S1 p. 35 test MCQ 5, p. 22 ex 26; template 2026 #3 (remainders -> unknowns, options a 2 x 2 grid): -3 on (x - 4) and 7 on
# (x + 1) -> -2x + 5 (published: only the divisors x(x + 4), x(x - 3), where the divisor x gives q at once); options = the zeros 4 and -1 or
# their negatives (p negated: 2x + 5) x p and q in their places or swapped (5x - 2)
Q('f35q2', U1[1], 'medium',
  r"إذا كان باقي قسمة كثير الحدود $f(x)$ على $(x-4)$ هو $-3$ ، وباقي قسمته على $(x+1)$ هو $7$ ، فإنّ باقي قسمة $f(x)$ على $(x-4)(x+1)$ هو:",
  [O('-2x+5', -2*x+5), O('2x+5', 2*x+5), O('5x-2', 5*x-2), O('5x+2', 5*x+2)],
  r"الباقي على مقدار من الدرجة الثانية من الدرجة الأولى: $r(x)=ax+b$ ، و $f(4)=r(4)$ ، $f(-1)=r(-1)$" "\n"
  r"$4a+b=-3$ ، $-a+b=7 \Rightarrow 5a=-10 \Rightarrow a=-2$ ، $b=5$ ، فالباقي $-2x+5$",
  truth=lambda: (lambda s_: s_[X]*x+s_[Y])(solve([4*X+Y+3, -X+Y-7], [X, Y], dict=True)[0]), tag='باقي القسمة على مقدار تربيعي'),
# [p1] 2026 #2: (ax + b)/(cx + d)^2, which is the decomposition; earlier uses: f4q3, f8q3, f17q3, f24q3 (all with a MONIC square: (x - 3)^2,
# (x - 5)^2, (1 - x)^2, x^2 - 6x + 9); here a NON-MONIC repeated factor, (6x + 1)/(2x - 1)^2 = 3/(2x - 1) + 4/(2x - 1)^2: A is the x coefficient
# divided by 2 (the model: (6x + 7)/(x + 1)^2); options = A halved or not (6) x the two numerators in their places or swapped, as the model
Q('f35q3', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{6x+1}{(2x-1)^{2}}', (6*x+1)/(2*x-1)**2)),
  [O(r'\frac{3}{2x-1}+\frac{4}{(2x-1)^{2}}', 3/(2*x-1)+4/(2*x-1)**2), O(r'\frac{6}{2x-1}+\frac{4}{(2x-1)^{2}}', 6/(2*x-1)+4/(2*x-1)**2),
   O(r'\frac{4}{2x-1}+\frac{3}{(2x-1)^{2}}', 4/(2*x-1)+3/(2*x-1)**2), O(r'\frac{4}{2x-1}+\frac{6}{(2x-1)^{2}}', 4/(2*x-1)+6/(2*x-1)**2)],
  r"$\dfrac{6x+1}{(2x-1)^2}=\dfrac{A}{2x-1}+\dfrac{B}{(2x-1)^2} \Rightarrow 6x+1=A(2x-1)+B$" "\n"
  r"$x=\frac12$: $B=4$ ، ومعاملا $x$: $2A=6 \Rightarrow A=3$",
  truth=(6*x+1)/(2*x-1)**2, tag='تجزئة: عامل خطي مكرر'),
# ---------------- unit 2
# [bg2.1-1] BOOK gap (not in papers 1-30): a cofunction identity APPLIED in a simplification; book S1 p. 40 Ex 2.3, p. 47 ex 7; template 2026 #6
# («أيُّ الآتية مكافئ», a one-function answer): cos(pi/2 - x) sec(-x) = sin x sec x = tan x (published: cofunctions only as true/false relations
# in «ليست متطابقة», f4q5, f26q5); options = cofunction used or not (cos x sec x = 1) x sec even or taken as odd (-tan x)
Q('f35q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\cos\left(\frac{\pi}{2}-x\right)\sec(-x)', cos(pi/2-x)*sec(-x))),
  [O(r'\tan x', tan(x)), O(r'-\tan x', -tan(x)), O('1', 1), O('-1', -1)],
  r"$\cos\left(\frac{\pi}{2}-x\right)=\sin x$ (الزاويتان متتامتان) ، و $\sec(-x)=\sec x$ (اقتران زوجي)" "\n"
  r"$\sin x\sec x=\dfrac{\sin x}{\cos x}=\tan x$",
  truth=cos(pi/2-x)*sec(-x), tag='المتطابقات: الزوايا المنتسبة والزوجية والفردية'),
# [bg2.1-4] BOOK gap (not in papers 1-30): the difference quotient by the sum formula; book S1 p. 48 ex 29 (there for cos x); template 2026 #6
# (which expression is equal): f(x) = sin x, (f(x + h) - f(x))/h = sin x (cos h - 1)/h + cos x (sin h)/h; options = the sign of the (cos h - 1)
# term (1 - cos h, the book's form for cos) x sin x and cos x in their places or swapped
Q('f35q5', U2[1], 'medium',
  r"إذا كان: $f(x)=\sin x$ ، فإنّ المقدار $\dfrac{f(x+h)-f(x)}{h}$ ، حيث $h\ne0$ ، يساوي:",
  [O(r'\frac{\cos h-1}{h}\sin x+\frac{\sin h}{h}\cos x', (cos(H35)-1)/H35*sin(x)+sin(H35)/H35*cos(x)),
   O(r'\frac{1-\cos h}{h}\sin x+\frac{\sin h}{h}\cos x', (1-cos(H35))/H35*sin(x)+sin(H35)/H35*cos(x)),
   O(r'\frac{\cos h-1}{h}\cos x+\frac{\sin h}{h}\sin x', (cos(H35)-1)/H35*cos(x)+sin(H35)/H35*sin(x)),
   O(r'\frac{1-\cos h}{h}\cos x+\frac{\sin h}{h}\sin x', (1-cos(H35))/H35*cos(x)+sin(H35)/H35*sin(x))],
  r"$\sin(x+h)=\sin x\cos h+\cos x\sin h$" "\n"
  r"$\dfrac{\sin x\cos h+\cos x\sin h-\sin x}{h}=\dfrac{\cos h-1}{h}\sin x+\dfrac{\sin h}{h}\cos x$",
  truth=(sin(x+H35)-sin(x))/H35, tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [d1] 2026 #4: tan(theta/2) from cos theta and an interval; earlier uses: f1q6, f5q5, f19q6, f21q5 (all RATIONAL values: 5, -4, -3/7, -4/5);
# here an IRRATIONAL value as the model's own +-1/sqrt5 type, with cos theta = -3/4 NEGATIVE and theta in the 3rd quadrant (the model: 2/3 in the
# 4th), theta/2 in the 2nd quadrant: -sqrt7; options = sign (quadrant of theta/2) x reciprocal, as the model
Q('f35q6', U2[2], 'medium',
  r"إذا كان: $\cos\theta=-\frac{3}{4}$ ، $\pi<\theta<\frac{3\pi}{2}$ ، فإنّ قيمة $\tan\frac{\theta}{2}$ تساوي:",
  [O(r'-\sqrt{7}', -sqrt(7)), O(r'\sqrt{7}', sqrt(7)), O(r'-\frac{1}{\sqrt{7}}', -1/sqrt(7)), O(r'\frac{1}{\sqrt{7}}', 1/sqrt(7))],
  r"$\pi<\theta<\frac{3\pi}{2} \Rightarrow \frac{\pi}{2}<\frac{\theta}{2}<\frac{3\pi}{4}$ (الربع الثاني) فالظل سالب" "\n"
  r"$\tan\frac{\theta}{2}=-\sqrt{\dfrac{1-\cos\theta}{1+\cos\theta}}=-\sqrt{\dfrac{7/4}{1/4}}=-\sqrt7$",
  truth=tan((pi+acos(R(3, 4)))/2), tag='نصف الزاوية مع تحديد الربع'),
# [e7] E (expected; WB u2-l3 #7: cot^2 x + a csc x = b), template 2026 #7 (a quadratic with a rejected root, ONE quadrantal angle):
# 2 cot^2 x + csc x + 1 = 0 -> (2 csc x - 1)(csc x + 1) = 0, csc x = 1/2 rejected, csc x = -1 -> x = 3pi/2 only (published: f10q7 csc x = -2,
# f16q8 sec x = -2, the unit bank csc x = 2, each with two angles); options = quadrantal angles as the model: csc vs sec (cos x = -1: pi) x
# sign of the accepted root (pi/2, 0)
Q('f35q7', U2[3], 'medium',
  F(r"حلّ المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هو:", (r'2\cot^{2}x+\csc x+1', 2*cot(x)**2+csc(x)+1)),
  [O(r'x=\frac{3\pi}{2}', S_(3*P/2), 'set'), O(r'x=\frac{\pi}{2}', S_(P/2), 'set'), O(r'x=\pi', S_(P), 'set'), O('x=0', S_(0), 'set')],
  r"$\cot^2x=\csc^2x-1$: $2\csc^2x-2+\csc x+1=0 \Rightarrow 2\csc^2x+\csc x-1=0 \Rightarrow (2\csc x-1)(\csc x+1)=0$" "\n"
  r"$\csc x=\frac12$ مرفوض لأنّ $|\csc x|\ge1$ ، و $\csc x=-1 \Rightarrow \sin x=-1 \Rightarrow x=\frac{3\pi}{2}$",
  truth=lambda: sols(2*cot(x)**2+csc(x)+1, 0, 2*pi), tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
# [e11] E (expected; WB u2-l3 #11: grouping), template 2026 #8 (two solutions on the half interval (pi, 2pi)): another function family, cos and
# cot, 2 cos x cot x + cot x - 2 cos x - 1 = 0 -> (2 cos x + 1)(cot x - 1) = 0 on (pi, 2pi): 4pi/3 and 5pi/4 (published: sin cos with sqrt3,
# f18q7; tan sec on (0, pi), f21q7); options = sign of the cos root (cos x = 1/2: 5pi/3) x sign of the cot root (cot x = -1: 7pi/4)
Q('f35q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $(\pi,\,2\pi)$ هي:", (r'2\cos x\cot x+\cot x-2\cos x-1', 2*cos(x)*cot(x)+cot(x)-2*cos(x)-1)),
  [O(st(r'\frac{5\pi}{4}', r'\frac{4\pi}{3}'), S_(5*P/4, 4*P/3), 'set'), O(st(r'\frac{5\pi}{4}', r'\frac{5\pi}{3}'), S_(5*P/4, 5*P/3), 'set'),
   O(st(r'\frac{7\pi}{4}', r'\frac{4\pi}{3}'), S_(7*P/4, 4*P/3), 'set'), O(st(r'\frac{7\pi}{4}', r'\frac{5\pi}{3}'), S_(7*P/4, 5*P/3), 'set')],
  r"بالتجميع: $\cot x(2\cos x+1)-(2\cos x+1)=0 \Rightarrow (2\cos x+1)(\cot x-1)=0$" "\n"
  r"في $(\pi,2\pi)$: $\cos x=-\frac12 \Rightarrow x=\frac{4\pi}{3}$ ، و $\cot x=1 \Rightarrow x=\frac{5\pi}{4}$",
  truth=lambda: sols(2*cos(x)*cot(x)+cot(x)-2*cos(x)-1, pi, 2*pi, closed_lo=False), tag='معادلة مثلثية بالتجميع'),
# ---------------- unit 4
# [bg4.1-3] BOOK gap (not in papers 1-30): z from |z| and a NON-special argument given as tan^-1(k): cos theta = 1/sqrt(1 + k^2), sin theta =
# k/sqrt(1 + k^2); book S1 p. 166 ex 59, p. 179 ex 52; template 2025s #20 (|z| and an argument -> standard form): |z| = 2 sqrt13, Arg z =
# tan^-1(3/2) -> 4 + 6i (published: special angles only, f5q20, f20q20, f3q19, f18q20); options = cos and sin in their places or swapped
# (6 + 4i) x the 1st-quadrant angle or the 3rd-quadrant angle with the same tangent (-4 - 6i)
Q('f35q19', U4[1], 'medium',
  r"إذا كان: $|z|=2\sqrt{13}$ ، و $\text{Arg}(z)=\tan^{-1}\frac{3}{2}$ ، فإنّ الصورة القياسية للعدد $z$ هي:",
  [O('4+6i', 4+6*I), O('6+4i', 6+4*I), O('-4-6i', -4-6*I), O('-6-4i', -6-4*I)],
  r"$\tan\theta=\frac32$ و $\theta$ في الربع الأول: المثلث $2,\ 3,\ \sqrt{13}$ ، $\cos\theta=\frac{2}{\sqrt{13}}$ ، $\sin\theta=\frac{3}{\sqrt{13}}$" "\n"
  r"$z=2\sqrt{13}\left(\frac{2}{\sqrt{13}}+\frac{3}{\sqrt{13}}i\right)=4+6i$",
  truth=expand(2*sqrt(13)*(cos(atan(R(3, 2)))+I*sin(atan(R(3, 2))))), tag='من الصورة المثلثية إلى الصورة القياسية',
  lead=NOTE_I(19, 25)),
# [11q] 2025s #25: |z1 z2| given -> the two values of p; here z2 is given in TRIG form, 4(cos 2pi/3 + i sin 2pi/3), so |z2| = 4 is read off
# without a root (published: z2 in standard form: 3 + 4i with z1 = 8 + pi (m7q26), 2 + i sqrt5 (m5q23), 1 + i sqrt8 (u4e5q3), sqrt7 - 3i in
# f2q20, 1 - sqrt3 i in f21q20); z1 = 7 + pi with |z1| = 25 (the 7-24-25 triangle, not used in this pattern); options = +-k pairs as the model
# (no squaring: 25 - 7 = 18; |z2| = 4; |z1| = 25)
Q('f35q20', U4[1], 'medium',
  r"إذا كان: $z_{1}=7+pi$ ، $z_{2}=4\left(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3}\right)$ ، حيث $p$ عدد حقيقي، وكان: $|z_{1}z_{2}|=100$ ، فإنّ قيمتي $p$ هما:",
  [O(r'\pm24', S_(24, -24), 'set'), O(r'\pm18', S_(18, -18), 'set'), O(r'\pm4', S_(4, -4), 'set'), O(r'\pm25', S_(25, -25), 'set')],
  r"$|z_2|=4$ (من الصورة المثلثية) ، و $|z_1z_2|=|z_1|\,|z_2|=100 \Rightarrow |z_1|=25$" "\n"
  r"$49+p^2=625 \Rightarrow p^2=576 \Rightarrow p=\pm24$",
  truth=lambda: FiniteSet(*solve(49+p**2-(100/Abs(pol(4, 2*P/3)))**2, p)), tag='إيجاد ثابت بمعلومية المقياس'),
# [12F] 2026 #20-21: shared stem z = 1 + 2i, w = 4 - 3i (first item, the 2026 #20 type z + iw + k); this item asks i conj(z) - w, i times the
# conjugate of z, then minus w (published: i times conj(w) only in f28q21, z - i conj(w)); options = real part (i^2 = -1 vs +1 in i conj(z): -2 vs
# -6) x imaginary part (the minus distributed on -3i or not: 4 vs -2)
Q('f35q21', U4[2], 'easy',
  r"ناتج $i\bar{z}-w$ هو:",
  [O('-2+4i', -2+4*I), O('-6+4i', -6+4*I), O('-2-2i', -2-2*I), O('-6-2i', -6-2*I)],
  r"$\bar z=1-2i$ ، $i\bar z=i-2i^2=2+i$" "\n" r"$i\bar z-w=(2+i)-(4-3i)=-2+4i$",
  truth=expand(I*conjugate(Z35)-W35), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=1+2i$ ، $w=4-3i$", 21, 22)),
# [12F] 2026 #20-21: shared stem z = 1 + 2i, w = 4 - 3i (second item, a square as 2024 #21 z^2 - w^2); this item asks w^2 - 8w, the value of a
# quadratic expression at w (a new form: the result is REAL, -25, because w = 4 - 3i is a root of x^2 - 8x + 25 = 0; published squares:
# z^2 - 2w, z^2 + w, w^2, z^2 - w^2, (z - w)^2); options = real part (i^2 = -1 vs +1 in w^2: -25 vs -7) x imaginary part (-8(-3i) = +24i or
# taken as -24i: 0 vs -48)
Q('f35q22', U4[2], 'medium',
  r"ناتج $w^{2}-8w$ هو:",
  [O('-25', -25), O('-7', -7), O('-25-48i', -25-48*I), O('-7-48i', -7-48*I)],
  r"$w^2=(4-3i)^2=16-24i+9i^2=7-24i$ ، $8w=32-24i$" "\n" r"$w^2-8w=7-24i-32+24i=-25$",
  truth=expand(W35**2-8*W35), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [bg4.2-4] BOOK gap (not in papers 1-30): a real cubic with one real root: divide, then the quadratic factor gives a conjugate pair; book S1
# p. 176 Ex 6, p. 178 ex 29-31; template 2026 #1 (one root given -> the other two) with 2026 #23's complex roots: z^3 + 9z + 13 = 3z^2 with the
# root -1, the quotient z^2 - 4z + 13 -> 2 +- 3i (published: one quadratic with a negative discriminant, f18q19, f23q19; f15q1 only counts the
# real roots); options = sign of the real part (-b taken as b: -2 +- 3i) x imaginary part 3 or 6 (only the 4 divided by 2)
Q('f35q23', U4[2], 'medium',
  F(r"إذا كان العدد $-1$ أحد جذور المعادلة: $«0»=«1»$ ، فإنّ الجذرين الآخرين هما:", (r'z^{3}+9z+13', z**3+9*z+13), (r'3z^{2}', 3*z**2)),
  [O(st('2+3i', '2-3i', var='z'), S_(2+3*I, 2-3*I), 'set'), O(st('-2+3i', '-2-3i', var='z'), S_(-2+3*I, -2-3*I), 'set'),
   O(st('2+6i', '2-6i', var='z'), S_(2+6*I, 2-6*I), 'set'), O(st('-2+6i', '-2-6i', var='z'), S_(-2+6*I, -2-6*I), 'set')],
  r"$z^3-3z^2+9z+13=0$ ، والقسمة التركيبية على $(z+1)$: $1,\ -3,\ 9,\ 13 \to 1,\ -4,\ 13$ والباقي $0$" "\n"
  r"$z^2-4z+13=0 \Rightarrow z=\dfrac{4\pm\sqrt{16-52}}{2}=\dfrac{4\pm6i}{2}=2\pm3i$",
  truth=lambda: FiniteSet(*[r_ for r_ in solve(z**3-3*z**2+9*z+13, z) if r_ != -1]), tag='حل معادلة تكعيبية في الأعداد المركبة'),
# [12b1] 2023 #22: the product of two numbers in trig form, one written with a NEGATIVE argument, 2(cos(-pi/6) + i sin(-pi/6)) (published:
# products pi/8 + 3pi/4 in f2q23, the quotient pi/3 - 3pi/4 in f17q24; every given argument positive); options = moduli multiplied vs added
# (10 vs 7) x the minus of -pi/6 kept or lost (3pi/4 + pi/6 = 11pi/12)
Q('f35q24', U4[2], 'easy',
  F(r"إذا كان: $z_1=«0»$ ، $z_2=«1»$ ، فإنّ $z_1z_2$ هو:",
    (r'5\left(\cos\frac{3\pi}{4}+i\sin\frac{3\pi}{4}\right)', pol(5, 3*P/4)),
    (r'2\left(\cos\left(-\frac{\pi}{6}\right)+i\sin\left(-\frac{\pi}{6}\right)\right)', pol(2, -P/6))),
  [O(trig('10', r'\frac{7\pi}{12}'), pol(10, 7*P/12)), O(trig('10', r'\frac{11\pi}{12}'), pol(10, 11*P/12)),
   O(trig('7', r'\frac{7\pi}{12}'), pol(7, 7*P/12)), O(trig('7', r'\frac{11\pi}{12}'), pol(7, 11*P/12))],
  r"المقياس: $5\times2=10$ ، والسعة: $\frac{3\pi}{4}+\left(-\frac{\pi}{6}\right)=\frac{9\pi-2\pi}{12}=\frac{7\pi}{12}$" "\n"
  r"$z_1z_2=10\left(\cos\frac{7\pi}{12}+i\sin\frac{7\pi}{12}\right)$",
  truth=expand(pol(5, 3*P/4)*pol(2, -P/6)), tag='الضرب والقسمة بالصورة المثلثية'),
# [13c] 2024s #25: a closed disc read from the figure; here it touches the IMAGINARY axis (at i), so the radius 3 is the real part of the
# centre 3 + i (f7q25 and the model touch the real axis; published discs: centres -2 - 3i (u4e9q10), -2 + i (m10q30), 4 - 2i (f7q25), all of
# radius 2); options = the centre's sign (|z + 3 + i|) x the centre's coordinates swapped (|z - 1 - 3i|), as the model's coordinates switch
# (strictness and radius common)
IndexQ('f35q25', U4[3], 'easy',
  r"المتباينة (بدلالة $z$) التي تُمثِّل المحل الهندسي المُمثَّل بيانيًّا في الشكل الآتي هي:",
  [T(r'$|z-3-i|\le3$', R35_25), T(r'$|z+3+i|\le3$', disk(-3 - 1j, 3)), T(r'$|z-1-3i|\le3$', disk(1 + 3j, 3)), T(r'$|z+1+3i|\le3$', disk(-1 - 3j, 3))],
  r"المركز $(3,1)$ أي العدد $3+i$ ، والدائرة تمسّ المحور التخيلي عند النقطة $(0,1)$ فنصف قطرها $3$ ، وهي متصلة والداخل مظلّل" "\n"
  r"$|z-(3+i)|\le3 \Rightarrow |z-3-i|\le3$",
  truth=region_truth(R35_25, PR35_25, 7), figure=figure('f35q25', fig_region2(R35_25, PR35_25, 7), 3.4, 3.4),
  tag='منطقة في المستوى المركب من الشكل'),
]
