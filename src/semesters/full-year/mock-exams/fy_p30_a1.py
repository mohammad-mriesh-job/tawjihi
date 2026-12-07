"""Full-year mock paper 30, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with
its [code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20 uses,
written with a ministry template and no harder than the ministry items of its lesson."""
import math
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 30, part a1)
F30Q1 = x**3 + 2*x**2 + p*x - 3                  # f30q1: the unknown p in the x term of a cubic
K30 = symbols('k')                               # f30q2: the unknown in the divisor (x - k) and in f
F30Q2 = x**3 - K30*x**2 - 2*x + 4                # f30q2: f(k) = 4 - 2k (the x^3 and k x^2 terms cancel)
Z30, W30 = 2 - I, 1 + 4*I                        # f30q21-22: the shared z, w
C30A, C30B = 1 + 0j, 2j                          # f30q25: centres of the two discs (solid circle at 1, dashed at 2i)
R30_25 = both(disk(C30A, 2), disk(C30B, 2, strict=True))
PR30_25 = [('arc', C30A, 2, False, (0.0, 2*math.pi)), ('arc', C30B, 2, True, (0.0, 2*math.pi))]


A30_1 = [
# ---------------- unit 1
# [c3] 2026 #3: equal remainders -> p, here a CUBIC with the unknown in the x term, x^3 + 2x^2 + px - 3 on (x - 1) and (x + 4) (published: a quartic
# with px on (x - 1, x + 3), a cubic with px^2 on (x - 2, x + 3), a quartic with px^3 on (x + 2, x - 2); the divisors (x - 1, x + 4) are new and f(1) = p
# alone); options = sign x magnitude, as the model (-35 = 5p not divided by 5)
Q('f30q1', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-1)$ مساويًا لباقي قسمته على $(x+4)$ ، فإنّ قيمة الثابت $p$ هي:", (r'x^{3}+2x^{2}+px-3', F30Q1)),
  [O('-7', -7), O('7', 7), O('-35', -35), O('35', 35)],
  r"$f(1)=1+2+p-3=p$ ، $f(-4)=-64+32-4p-3=-35-4p$" "\n"
  r"$p=-35-4p \Rightarrow 5p=-35 \Rightarrow p=-7$",
  truth=lambda: solve(rem(F30Q1, 1)-rem(F30Q1, -4), p)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [n30-2] NEW (not in papers 1-20): the unknown k sits in the divisor (x - k) AND in f, x^3 - kx^2 - 2x + 4, remainder 10 -> k (f(k) = 4 - 2k, the
# x^3 and kx^2 terms cancel); source: 2008 book u1-l1 (remainder theorem with a literal zero); template 2026 #3 (remainder -> constant, integer options);
# options = sign (-2k = 6 divided as +2) x magnitude (the constant 4 left out: -2k = 10)
Q('f30q2', U1[1], 'medium',
  F(r"إذا كان باقي قسمة الاقتران: $f(x)=«0»$ على $(x-k)$ يساوي $10$ ، فإنّ قيمة الثابت $k$ هي:", (r'x^{3}-kx^{2}-2x+4', F30Q2)),
  [O('-3', -3), O('3', 3), O('-5', -5), O('5', 5)],
  r"الباقي $f(k)=k^3-k\cdot k^2-2k+4=4-2k$" "\n"
  r"$4-2k=10 \Rightarrow -2k=6 \Rightarrow k=-3$",
  truth=lambda: solve(rem(F30Q2, K30)-10, K30)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [p2] E (expected: two distinct linear factors, the denominator already factored), template 2026 #2 «أيُّ الآتية»: a NON-MONIC factor (2x - 1)(x + 3) and
# the numerator written constant first, (11 - x) (published: (x - 16)/((x - 1)(x + 4)), monic factors); A comes from the fractional zero x = 1/2;
# options = sign of B x the constants attached to the wrong factors, as f10q3
Q('f30q3', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{11-x}{(2x-1)(x+3)}', (11-x)/((2*x-1)*(x+3)))),
  [O(r'\frac{3}{2x-1}-\frac{2}{x+3}', 3/(2*x-1)-2/(x+3)), O(r'\frac{3}{2x-1}+\frac{2}{x+3}', 3/(2*x-1)+2/(x+3)),
   O(r'\frac{3}{x+3}-\frac{2}{2x-1}', 3/(x+3)-2/(2*x-1)), O(r'\frac{3}{x+3}+\frac{2}{2x-1}', 3/(x+3)+2/(2*x-1))],
  r"$\dfrac{11-x}{(2x-1)(x+3)}=\dfrac{A}{2x-1}+\dfrac{B}{x+3} \Rightarrow 11-x=A(x+3)+B(2x-1)$" "\n"
  r"$x=\frac12$: $\frac{21}{2}=\frac72A \Rightarrow A=3$ ، و $x=-3$: $14=-7B \Rightarrow B=-2$",
  truth=(11-x)/((2*x-1)*(x+3)), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i1] 2026 #5: simplest form, a cos sum with a THIRD-quadrant angle, 2cos(x + 7pi/6) + sqrt3 cos x -> sin x (the cos x terms cancel; published angles:
# pi/6, pi/3, 2pi/3, 5pi/6, and the shapes sin(angle - x), cos(x - pi/3)); options = sign of sin(7pi/6) x the coefficient (the values of cos and sin
# of 7pi/6 swapped: sqrt3), as the model's coefficient switch
Q('f30q4', U2[1], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'2\cos\left(x+\frac{7\pi}{6}\right)+\sqrt{3}\cos x', 2*cos(x+7*pi/6)+sqrt(3)*cos(x))),
  [O(r'\sin x', sin(x)), O(r'-\sin x', -sin(x)), O(r'\sqrt{3}\sin x', sqrt(3)*sin(x)), O(r'-\sqrt{3}\sin x', -sqrt(3)*sin(x))],
  r"$\cos\frac{7\pi}{6}=-\frac{\sqrt3}{2}$ ، $\sin\frac{7\pi}{6}=-\frac12$" "\n"
  r"$2\left(-\frac{\sqrt3}{2}\cos x+\frac12\sin x\right)+\sqrt3\cos x=-\sqrt3\cos x+\sin x+\sqrt3\cos x=\sin x$",
  truth=2*cos(x+7*pi/6)+sqrt(3)*cos(x), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [d4] E (expected: tan 2theta), template 2026 #4: here tan theta is not given, it is found first from cos theta = -4/5 in the 3rd quadrant (published:
# tan theta = -3/2 given, tan theta = 4 given); options = sign (tan theta taken negative, as cos) x the denominator 1 + tan^2 (which gives sin 2theta, 24/25)
Q('f30q5', U2[2], 'medium',
  r"إذا كان: $\cos\theta=-\frac{4}{5}$ ، $\pi<\theta<\frac{3\pi}{2}$ ، فإنّ قيمة $\tan2\theta$ هي:",
  [O(r'\frac{24}{7}', R(24, 7)), O(r'-\frac{24}{7}', -R(24, 7)), O(r'\frac{24}{25}', R(24, 25)), O(r'-\frac{24}{25}', -R(24, 25))],
  r"في الربع الثالث: $\sin\theta=-\frac35$ ، $\tan\theta=\dfrac{-3/5}{-4/5}=\frac34$" "\n"
  r"$\tan2\theta=\dfrac{2\cdot\frac34}{1-\frac{9}{16}}=\dfrac{3/2}{7/16}=\dfrac{24}{7}$",
  truth=tan(2*(pi+acos(R(4, 5)))), tag='ضعف الزاوية بمعلومية نسبة'),
# [n30-6] NEW (not in papers 1-10; another form in f17q6): the double angle read as a difference of squares, cos 2x = (cos x - sin x)(cos x + sin x), then a factor
# cancels: cos 2x/(cos x - sin x) = cos x + sin x; source: 2008 book u2-l2 (simplifying with the double-angle identities; the published items cancel
# with 1 -+ cos 2x or with the sine form only); template 2026 #6 «أيُّ الآتية مكافئ»; options = the cos 2x formula written the right way round or
# reversed (sin^2 x - cos^2 x: overall sign) x the factor that is left (cos x + sin x) or the one that was cancelled (cos x - sin x)
Q('f30q6', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\cos 2x}{\cos x-\sin x}', cos(2*x)/(cos(x)-sin(x)))),
  [O(r'\cos x+\sin x', cos(x)+sin(x)), O(r'-\cos x-\sin x', -cos(x)-sin(x)), O(r'\cos x-\sin x', cos(x)-sin(x)), O(r'\sin x-\cos x', sin(x)-cos(x))],
  r"$\cos2x=\cos^2x-\sin^2x=(\cos x-\sin x)(\cos x+\sin x)$" "\n"
  r"$\dfrac{(\cos x-\sin x)(\cos x+\sin x)}{\cos x-\sin x}=\cos x+\sin x$",
  truth=cos(2*x)/(cos(x)-sin(x)), tag='التبسيط بمتطابقات ضعف الزاوية'),
# [e20] E (expected: multiple angle in an interval), template 2026 #8 (two angles in an interval): a SINE of 3x with a positive value, 2 sin 3x = sqrt2
# in (0, pi/2), so 3x runs over (0, 3pi/2) (published: cos 2x = -1/2 in [0, pi), tan 3x = -1 in [0, pi), tan 2x = -1); options = divided by 3 or
# not x the second angle pi - pi/4 vs pi + pi/4 (quadrant slip: 5pi/4)
Q('f30q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=\sqrt{2}$ في الفترة $\left(0,\,\frac{\pi}{2}\right)$ هي:", (r'2\sin 3x', 2*sin(3*x))),
  [O(st(r'\frac{\pi}{12}', r'\frac{\pi}{4}'), S_(P/12, P/4), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{3\pi}{4}'), S_(P/4, 3*P/4), 'set'),
   O(st(r'\frac{\pi}{12}', r'\frac{5\pi}{12}'), S_(P/12, 5*P/12), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{5\pi}{4}'), S_(P/4, 5*P/4), 'set')],
  r"$0<x<\frac{\pi}{2} \Rightarrow 0<3x<\frac{3\pi}{2}$ ، و $\sin3x=\frac{\sqrt2}{2} \Rightarrow 3x=\frac{\pi}{4},\ \frac{3\pi}{4}$" "\n"
  r"$x=\frac{\pi}{12},\ \frac{\pi}{4}$",
  truth=lambda: sols(2*sin(3*x)-sqrt(2), 0, pi/2, closed_lo=False), tag='معادلة بزاوية مضاعفة في فترة'),
# [e15] E (expected; WB u2-l3 #13-14: a periodic quantity, the first time it reaches a level), template 2026 #18 (context, units in the options): a NEW
# context and a SINE model, the depth of water in a harbour d = 10 + 4 sin(pi t/6) m, first time at 12 m (published: Ferris wheels with a - b cos);
# options = sin = 1/2 vs -1/2 x first vs second angle (pi/6 -> 1 h, 5pi/6 -> 5 h, 7pi/6 -> 7 h, 11pi/6 -> 11 h)
Q('f30q8', U2[3], 'medium',
  r"يتغيّر عمق الماء في أحد الموانئ بسبب المدّ والجزر، ويُعطى عمقه بالأمتار بعد $t$ ساعة من منتصف الليل بالعلاقة: $d=10+4\sin\frac{\pi t}{6}$ ، فإنّ أقلّ زمن بعد منتصف الليل يصبح عنده عمق الماء $12\ \text{m}$ هو:",
  [O('1', 1, units='h'), O('5', 5, units='h'), O('7', 7, units='h'), O('11', 11, units='h')],
  r"$10+4\sin\frac{\pi t}{6}=12 \Rightarrow \sin\frac{\pi t}{6}=\frac12$ ، وأصغر زاوية موجبة $\frac{\pi t}{6}=\frac{\pi}{6}$" "\n"
  r"$t=1\ \text{h}$",
  truth=lambda: min(sols(4*sin(pi*x/6)-2, 0, 12)), tag='تطبيق حياتي على المعادلات المثلثية'),
# ---------------- unit 4
# [11j] 2025s #21: Arg(z - w) for two given numbers, here z - w = -2 - 2i in the THIRD quadrant with the reference angle pi/4 (published: purely
# imaginary twice; f7q19: 2nd quadrant, pi/3; f17q20: 3rd quadrant, pi/6; m7q24: 4th quadrant, pi/4; u4e9q4: 2nd quadrant, pi/4); options = the
# 3rd-quadrant rule -(pi - alpha) vs the 2nd-quadrant rule pi - alpha x the order (Arg(w - z) = pi/4)
Q('f30q19', U4[1], 'easy',
  r"إذا كان: $z=-1+3i$ ، $w=1+5i$ ، فإنّ $\text{Arg}(z-w)$ هي:",
  [O(r'-\frac{3\pi}{4}', -3*P/4), O(r'\frac{3\pi}{4}', 3*P/4), O(r'\frac{\pi}{4}', P/4), O(r'-\frac{\pi}{4}', -P/4)],
  r"$z-w=(-1-1)+(3-5)i=-2-2i$ ، في الربع الثالث، وزاوية الإسناد $\frac{\pi}{4}$" "\n"
  r"$\text{Arg}(z-w)=-\left(\pi-\frac{\pi}{4}\right)=-\frac{3\pi}{4}$",
  truth=arg(-1+3*I-(1+5*I)), tag='السعة الرئيسة', lead=NOTE_I(19, 25)),
# [11p] 2026r #20: the real a from Arg(a + bi) = special angle, here a NEGATIVE argument in the THIRD quadrant, Arg(a - 3i) = -5pi/6 (published: a + 3i at
# pi/6, a + sqrt3 i at pi/3; f4q21: a + 6i at 2pi/3); options = sign of a (quadrant) x tan vs cot (a = -3 tan(pi/6) = -sqrt3)
Q('f30q20', U4[1], 'medium',
  r"إذا كان: $z=a-3i$ ، حيث $a$ عدد حقيقي، وكان: $\text{Arg}(z)=-\frac{5\pi}{6}$ ، فإنّ قيمة $a$ هي:",
  [O(r'-3\sqrt{3}', -3*sqrt(3)), O(r'3\sqrt{3}', 3*sqrt(3)), O(r'-\sqrt{3}', -sqrt(3)), O(r'\sqrt{3}', sqrt(3))],
  r"$\tan\left(-\frac{5\pi}{6}\right)=\frac{1}{\sqrt3}=\dfrac{-3}{a}$" "\n"
  r"$a=-3\sqrt3$ (سالب لأنّ الزاوية في الربع الثالث)",
  truth=lambda: [s_ for s_ in solve(-3/X-tan(-5*pi/6), X) if simplify(arg(s_-3*I)+5*pi/6) == 0][0], tag='السعة الرئيسة'),
# [12F] 2026 #20 (z + iw + k): first item of the shared stem, z conj(z) + iw (a new form: the product of a number and its conjugate is |z|^2, a real number;
# papers 1-20 never ask z conj(z) in the shared stem); options = real part: z conj(z) = a^2 + b^2 vs a^2 - b^2 x iw with i^2 = -1 vs +1 (both slips in the
# real part, the imaginary part 1 is common), as the model's real-part switch
Q('f30q21', U4[2], 'easy',
  r"ناتج $z\bar{z}+iw$ هو:",
  [O('1+i', 1+I), O('-1+i', -1+I), O('9+i', 9+I), O('7+i', 7+I)],
  r"$z\bar z=(2-i)(2+i)=4-i^2=5$ ، $iw=i(1+4i)=i+4i^2=-4+i$" "\n" r"$z\bar z+iw=5-4+i=1+i$",
  truth=expand(Z30*conjugate(Z30)+I*W30), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=2-i$ ، $w=1+4i$", 21, 22)),
# [12F] 2026r #21 (z/w): second item of the shared stem, (conj(z) + w)/(1 + i) (a new form: a conjugate inside the numerator of a quotient by 1 + i);
# options = i^2 = -1 vs +1 in the numerator x multiplied by the conjugate (1 - i) or by (1 + i) itself (the denominator 2 kept)
Q('f30q22', U4[2], 'medium',
  r"ناتج $\dfrac{\bar{z}+w}{1+i}$ بالصورة القياسية هو:",
  [O('4+i', 4+I), O('-1+i', -1+I), O('-1+4i', -1+4*I), O('4+4i', 4+4*I)],
  r"$\bar z+w=(2+i)+(1+4i)=3+5i$" "\n"
  r"$\dfrac{3+5i}{1+i}\cdot\dfrac{1-i}{1-i}=\dfrac{3-3i+5i-5i^2}{1-i^2}=\dfrac{8+2i}{2}=4+i$",
  truth=expand((conjugate(Z30)+W30)/(1+I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [n30-23] NEW (not in papers 1-20): a power of (1 - i) by squaring first, (1 - i)^2 = -2i, so (1 - i)^10 = (-2i)^5 = -32i; source: 2008 book u4-l2
# (powers of a complex number; the unit bank asks (1 + i)^8, never in papers 1-20); template 2024s #24 ((a - bi)^3 in standard form); options = sign
# ((1 - i)^2 taken as 2i) x real vs imaginary (i^5 taken as 1)
Q('f30q23', U4[2], 'medium',
  r"ناتج $(1-i)^{10}$ بالصورة القياسية هو:",
  [O('-32i', -32*I), O('32i', 32*I), O('-32', -32), O('32', 32)],
  r"$(1-i)^2=1-2i+i^2=-2i$" "\n" r"$(1-i)^{10}=\left((1-i)^2\right)^5=(-2i)^5=-32i^5=-32i$",
  truth=expand((1-I)**10), tag='قوى العدد المركب'),
# [12a1] 2023 #21 ((a^2 + b^2)/(a + bi) = p + qi -> ab): the other denominator, (a^2 + b^2)/(a - bi) = -4 + 3i, whose quotient is a + bi itself (published:
# the denominator a + bi with right sides 5 - 2i, 4 + 2i, -3 + 5i, -2 - 5i); options = product vs sum x sign of b (the quotient read as the conjugate a - bi)
Q('f30q24', U4[2], 'medium',
  r"إذا كان: $\dfrac{a^{2}+b^{2}}{a-bi}=-4+3i$ ، حيث $a$ و $b$ عددان حقيقيان لا يساوي أيٌّ منهما الصفر، فإنّ قيمة $a\times b$ هي:",
  [O('-12', -12), O('12', 12), O('-1', -1), O('-7', -7)],
  r"$\dfrac{a^2+b^2}{a-bi}\cdot\dfrac{a+bi}{a+bi}=\dfrac{(a^2+b^2)(a+bi)}{a^2+b^2}=a+bi$" "\n"
  r"$a+bi=-4+3i \Rightarrow a=-4$ ، $b=3$ ، و $a\times b=-12$",
  truth=lambda: [s_[X]*s_[Y] for s_ in solve([re(expand((-4+3*I)*(X-Y*I)-(X**2+Y**2))), im(expand((-4+3*I)*(X-Y*I)-(X**2+Y**2)))], [X, Y], dict=True)
                 if s_[X] != 0][0], tag='تساوي عددين مركبين'),
# [n30-25] NEW (not in papers 1-20): the INTERSECTION of two discs (a lens), |z - 1| <= 2 with its circle solid and |z - 2i| < 2 with its circle dashed;
# source: 2008 book u4-l3 (a system of two loci shaded together); template 2025 #25 (two circles, one dashed: centre sign x strictness);
# options = centre signs x which circle is strict
IndexQ('f30q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z-1|\le2$ ، $|z-2i|<2$', R30_25),
   T(r'$|z-1|<2$ ، $|z-2i|\le2$', both(disk(C30A, 2, strict=True), disk(C30B, 2))),
   T(r'$|z+1|\le2$ ، $|z+2i|<2$', both(disk(-C30A, 2), disk(-C30B, 2, strict=True))),
   T(r'$|z+1|<2$ ، $|z+2i|\le2$', both(disk(-C30A, 2, strict=True), disk(-C30B, 2)))],
  r"الدائرة المتصلة مركزها $(1,0)$ ونصف قطرها $2$: $|z-1|\le2$" "\n"
  r"الدائرة المتقطّعة مركزها $(0,2)$ ونصف قطرها $2$: $|z-2i|<2$ ، والمنطقة المظلّلة هي الجزء المشترك بين القرصين",
  truth=region_truth(R30_25, PR30_25, 5), figure=figure('f30q25', fig_region2(R30_25, PR30_25, 5), 3.4, 3.4),
  tag='منطقة في المستوى المركب من الشكل'),
]
