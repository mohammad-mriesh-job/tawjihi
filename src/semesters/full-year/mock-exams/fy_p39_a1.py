"""Full-year mock paper 39, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with
its [code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that
papers 1-30 do not ask (BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 39, part a1)
F39Q1 = 2*x**3 - 5*x**2 - 4*x + 7                    # f39q1: divided by (x - 3) in the book's grid: quotient 2x^2 + x - 1, remainder 4
F39Q2 = x**3 + 2*x**2 - 5*x + k                      # f39q2: f(-2) = 10 + k, f(1) = k - 2
FR39Q3 = (2*x**3 + 2*x**2 + 10*x + 12)/(x**3 + 4*x)  # f39q3: = 2 + 3/x + (2 - x)/(x^2 + 4)
Z39, W39 = -3 - I, -1 - I                            # f39q21-22: the shared z, w (z^2 = 8 + 6i, z^2/w = -7 + i)
V39 = -2j                                            # f39q25: vertex of the wedge (open), on the imaginary axis
R39_25 = sector(V39, math.pi/4, 3*math.pi/4, lo_open=True)    # pi/4 < Arg(z + 2i) <= 3pi/4: the ray at pi/4 dashed
PR39_25 = [('seg', V39, V39 + 9*cmath.exp(1j*math.pi/4), True), ('seg', V39, V39 + 9*cmath.exp(3j*math.pi/4), False), ('open', V39)]


def fig_circles39(fig, ax):
    """f39q4: the book's figure (S1 p. 48): the angle alpha through P(a, 2) on x^2 + y^2 = 13 (2nd quadrant) and the angle beta
    through Q(4/5, b) on the unit circle (4th quadrant), two sketches side by side (not to scale)."""
    from matplotlib.patches import Arc
    ax.set_aspect('equal'); ax.axis('off')
    r_ = 1.55
    for cx, th, lab, name, eq, lpos, epos in ((0.0, math.pi - math.atan2(2, 3), r'$(a,\,2)$', r'\alpha', r'$x^2+y^2=13$', (-1.75, 1.45), (0.45, 1.85)),
                                              (5.0, -math.atan2(3, 4), r'$\left(\frac{4}{5},\,b\right)$', r'\beta', r'$x^2+y^2=1$', (6.0, -1.55), (5.45, 1.85))):
        ax.annotate('', xy=(cx + 2.3, 0), xytext=(cx - 2.3, 0), arrowprops=dict(arrowstyle='->', lw=0.9, color='black'))
        ax.annotate('', xy=(cx, 2.3), xytext=(cx, -2.3), arrowprops=dict(arrowstyle='->', lw=0.9, color='black'))
        ax.text(cx + 2.15, -0.35, '$x$', fontsize=11); ax.text(cx - 0.35, 2.15, '$y$', fontsize=11)
        ts = [i*2*math.pi/300 for i in range(301)]
        ax.plot([cx + r_*math.cos(t_) for t_ in ts], [r_*math.sin(t_) for t_ in ts], color='#1f8fd0', lw=1.6)
        px, py = cx + r_*math.cos(th), r_*math.sin(th)
        ax.plot([cx, px], [0, py], color='#1f8fd0', lw=1.8)
        ax.plot(px, py, 'o', color='black', ms=4.5, zorder=5)
        ax.text(*lpos, lab, fontsize=13)
        ax.text(*epos, eq, fontsize=10, color='#1f5fbf', bbox=dict(boxstyle='round,pad=0.25', fc='white', ec='#1f8fd0', lw=0.8))
        t2 = math.degrees(th) % 360
        ax.add_patch(Arc((cx, 0), 0.8, 0.8, theta1=0, theta2=t2, color='#d04a1a', lw=1.3))
        mid = math.radians(t2/2)
        ax.text(cx + 0.62*math.cos(mid) - 0.1, 0.62*math.sin(mid) - 0.08, f'${name}$', fontsize=12, color='#d04a1a')
    ax.set_xlim(-2.5, 7.5); ax.set_ylim(-2.4, 2.6)


def zeros_match39(gen):
    """f39q8: the times t = gen(n), n = 0, 1, 2, ... below 20 are exactly the zeros of s(t) on [0, 20)."""
    real = sorted(float(r_) for r_ in sols(12*exp(-x/10)*cos(pi*x/2), 0, 20))
    mine = sorted(float(gen(n_)) for n_ in range(0, 41) if gen(n_) < 20)
    return len(real) == len(mine) and all(abs(p_ - q_) < 1e-6 for p_, q_ in zip(real, mine))


A39_1 = [
# ---------------- unit 1
# [bg1.1-6] BOOK gap (not in papers 1-30): the book's grid (box) table of a division printed with blanks, the remainder asked; book S1 pp. 9-11
# Ex 1 (steps 1-6, the remainder written in the cell after the grid); template 2026 #3 (a remainder item with integer options) and the table
# items f1q1, f28q2 (synthetic arrays): (2x^3 - 5x^2 - 4x + 7) / (x - 3) with the quotient's first two terms 2x^2, x and four products given;
# the blank cell of the x row is -4x - (-3x) = -x, so the last quotient term is -1, its product with -3 is 3 and the remainder 7 - 3 = 4;
# options = the x cell found by subtracting -3x or by adding it (-7x: the last term -7) x the remainder 7 - (last product) or 7 + (last product)
Q('f39q1', U1[1], 'medium',
  F(r"يُمثِّل الجدول الآتي جزءًا من قسمة كثير الحدود: $f(x)=«0»$ على $(x-3)$ بطريقة الجدول: "
    r"$$\begin{array}{|c|c|c|c|}\hline \times & 2x^{2} & x & \square\\ \hline x & 2x^{3} & x^{2} & \square\\ \hline -3 & -6x^{2} & -3x & \square\\ \hline\end{array}$$"
    r" فإنّ باقي القسمة هو:", (r'2x^{3}-5x^{2}-4x+7', F39Q1)),
  [O('4', 4), O('10', 10), O('-14', -14), O('28', 28)],
  r"حدود $x$: $-4x=\square+(-3x) \Rightarrow \square=-x$ ، فالحدّ الأخير في ناتج القسمة $-1$ ، وحاصل ضربه في $-3$ هو $3$" "\n"
  r"الحدّ الثابت: الباقي مع $3$ يساوي $7$ ، فالباقي $7-3=4$ (وللتحقق: $f(3)=54-45-12+7=4$)",
  truth=lambda: rem(F39Q1, 3), tag='القسمة بطريقة الجدول'),
# [c4] 2026 #3 (remainders -> the constant), ANALYSIS c4: a relation between the remainders, here THREE TIMES, the remainder on (x + 2) is three times
# the remainder on (x - 1), a cubic with the unknown k as the CONSTANT TERM (f8q2: twice, (x - 2), (x + 2), the unknown the x^2 coefficient; f22q2:
# 3 more, a quartic with k in the x term, (x - 2), (x + 1)): f(-2) = 10 + k, f(1) = k - 2, 10 + k = 3k - 6 -> k = 8; options = sign x magnitude,
# as the model (16 = 2k not divided by 2)
Q('f39q2', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x+2)$ يساوي ثلاثة أمثال باقي قسمته على $(x-1)$ ، فإنّ قيمة الثابت $k$ هي:",
    (r'x^{3}+2x^{2}-5x+k', F39Q2)),
  [O('8', 8), O('-8', -8), O('16', 16), O('-16', -16)],
  r"$f(-2)=-8+8+10+k=10+k$ ، $f(1)=1+2-5+k=k-2$" "\n"
  r"$10+k=3(k-2) \Rightarrow 10+k=3k-6 \Rightarrow 16=2k \Rightarrow k=8$",
  truth=lambda: solve(rem(F39Q2, -2) - 3*rem(F39Q2, 1), k)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [bg1.2-6] BOOK gap (not in papers 1-30): an IMPROPER fraction whose denominator has an irreducible quadratic factor: divide first, then a linear
# and a quadratic fraction; book S1 p. 33 ex 16, 18; template 2026 #2 «أيُّ الآتية يُمثِّل تجزئة»: (2x^3 + 2x^2 + 10x + 12)/(x^3 + 4x) = 2 + (2x^2 + 2x + 12)/
# (x(x^2 + 4)), A = 12/4 = 3 from x = 0, then B = 2 - 3 = -1, C = 2 (published improper items have linear factors only: f7q3, f23q3, f13q2);
# options = the quotient 2 kept or dropped x the sign of B (2 - x vs x + 2)
Q('f39q3', U1[2], 'hard',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{2x^{3}+2x^{2}+10x+12}{x^{3}+4x}', FR39Q3)),
  [O(r'2+\frac{3}{x}+\frac{2-x}{x^{2}+4}', 2+3/x+(2-x)/(x**2+4)), O(r'\frac{3}{x}+\frac{2-x}{x^{2}+4}', 3/x+(2-x)/(x**2+4)),
   O(r'2+\frac{3}{x}+\frac{x+2}{x^{2}+4}', 2+3/x+(x+2)/(x**2+4)), O(r'\frac{3}{x}+\frac{x+2}{x^{2}+4}', 3/x+(x+2)/(x**2+4))],
  r"الكسر غير فعلي: $\dfrac{2x^3+2x^2+10x+12}{x^3+4x}=2+\dfrac{2x^2+2x+12}{x(x^2+4)}$" "\n"
  r"$2x^2+2x+12=A(x^2+4)+(Bx+C)x$: عند $x=0$: $A=3$ ، ثم $2=A+B \Rightarrow B=-1$ ، و $C=2$",
  truth=FR39Q3, tag='تجزئة: كسر غير فعلي'),
# ---------------- unit 2
# [bg2.1-3] BOOK gap (not in papers 1-30): angles defined by points on circles (figure): P(a, 2) on x^2 + y^2 = 13 in the 2nd quadrant -> a = -3,
# Q(4/5, b) on the unit circle in the 4th quadrant -> b = -3/5; book S1 p. 48 ex 25-27 (the same figure); template 2026 #4 (ratios from the
# quadrant) and f5q4 (the difference formula from ratios in two quadrants): cos(alpha - beta) = -12/(5 sqrt13) - 6/(5 sqrt13) = -18 sqrt13/65 (surds
# as the book's figure); options = the sign of each found coordinate (the quadrant slip: a = 3, b = 3/5), as f5q4's grid
Q('f39q4', U2[1], 'medium',
  r"في الشكل الآتي: $\alpha$ زاوية في الوضع القياسي يمرّ ضلع انتهائها بالنقطة $(a,\,2)$ الواقعة على الدائرة $x^2+y^2=13$ ، و $\beta$ زاوية في الوضع القياسي يمرّ ضلع انتهائها بالنقطة $\left(\frac{4}{5},\,b\right)$ الواقعة على دائرة الوحدة، فإنّ قيمة $\cos(\alpha-\beta)$ هي:",
  [O(r'-\frac{18\sqrt{13}}{65}', -18*sqrt(13)/65), O(r'\frac{6\sqrt{13}}{65}', 6*sqrt(13)/65), O(r'-\frac{6\sqrt{13}}{65}', -6*sqrt(13)/65),
   O(r'\frac{18\sqrt{13}}{65}', 18*sqrt(13)/65)],
  r"النقطة في الربع الثاني: $a=-\sqrt{13-4}=-3$ ، والنقطة في الربع الرابع: $b=-\sqrt{1-\frac{16}{25}}=-\frac35$" "\n"
  r"$\cos(\alpha-\beta)=\cos\alpha\cos\beta+\sin\alpha\sin\beta=-\frac{3}{\sqrt{13}}\cdot\frac45+\frac{2}{\sqrt{13}}\cdot\left(-\frac35\right)=-\frac{18}{5\sqrt{13}}=-\frac{18\sqrt{13}}{65}$",
  truth=lambda: cos(atan2(2, -sqrt(13 - 4)) - atan2(-sqrt(1 - R(16, 25)), R(4, 5))),
  figure=figure('f39q4', fig_circles39, 5.0, 2.6), tag='المجموع والفرق بمعلومية نسب في أرباع مختلفة'),
# [bg2.1-7] BOOK gap (not in papers 1-30): the sum formula on INVERSE-TRIG values, sin(cos^-1(sqrt3/2) + sin^-1(sqrt2/2)) = sin(pi/6 + pi/4);
# book S1 p. 49 ex 39 (تبرير; the book adds cos^-1(1/2) and sin^-1(1/sqrt2)); template 2026 #5 (exact values with the sum and difference formulas,
# options of one kind): (sqrt6 + sqrt2)/4 = sin(5pi/12), a value no item of the lesson asks (the same four values in m7q8 sin(pi/12), f4q4 cos 285,
# u2e7q1 cos 165, u2e9q3 sin 345; m2q5 cos(7pi/12)), and the sine (f39q4 asks cos(alpha - beta)); options = 2x2 grid of the values
# +-(sqrt6 +- sqrt2)/4: the sum or the difference formula x sin^-1(sqrt2/2) taken pi/4 or 3pi/4 outside its range ((sqrt2 - sqrt6)/4 the difference,
# (sqrt6 - sqrt2)/4 = sin(11pi/12) the range, -(sqrt6 + sqrt2)/4 both)
Q('f39q5', U2[1], 'medium',
  F(r"قيمة المقدار: $«0»$ هي:", (r'\sin\left(\cos^{-1}\frac{\sqrt{3}}{2}+\sin^{-1}\frac{\sqrt{2}}{2}\right)', sin(acos(sqrt(3)/2) + asin(sqrt(2)/2)))),
  [O(r'\frac{\sqrt{6}+\sqrt{2}}{4}', (sqrt(6)+sqrt(2))/4), O(r'\frac{\sqrt{2}-\sqrt{6}}{4}', (sqrt(2)-sqrt(6))/4),
   O(r'\frac{\sqrt{6}-\sqrt{2}}{4}', (sqrt(6)-sqrt(2))/4), O(r'-\frac{\sqrt{6}+\sqrt{2}}{4}', -(sqrt(6)+sqrt(2))/4)],
  r"$\cos^{-1}\frac{\sqrt3}{2}=\frac{\pi}{6}$ ، $\sin^{-1}\frac{\sqrt2}{2}=\frac{\pi}{4}$" "\n"
  r"$\sin\left(\frac{\pi}{6}+\frac{\pi}{4}\right)=\sin\frac{\pi}{6}\cos\frac{\pi}{4}+\cos\frac{\pi}{6}\sin\frac{\pi}{4}=\frac{\sqrt2}{4}+\frac{\sqrt6}{4}=\frac{\sqrt6+\sqrt2}{4}$",
  truth=sin(acos(sqrt(3)/2) + asin(sqrt(2)/2)), tag='قيم دقيقة بمتطابقات المجموع والفرق'),
# [bg2.2-10] BOOK gap (not in papers 1-30): the double angle in reciprocal form, sec 2x = sec^2 x/(2 - sec^2 x), here read backwards (the expression in
# the stem, the simple function in the options, as the model); book S1 p. 75 (unit test q18); template 2026 #6 «أيُّ الآتية مكافئ» (a sec x-type
# answer): times cos^2 x / cos^2 x -> 1/(2cos^2 x - 1) = 1/cos 2x; options = sec 2x vs cos 2x (the reciprocal not taken) x the sign (2cos^2 x - 1
# taken as -cos 2x, the formula 1 - 2cos^2 x)
Q('f39q6', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\sec^{2}x}{2-\sec^{2}x}', sec(x)**2/(2-sec(x)**2))),
  [O(r'\sec 2x', sec(2*x)), O(r'\cos 2x', cos(2*x)), O(r'-\sec 2x', -sec(2*x)), O(r'-\cos 2x', -cos(2*x))],
  r"نضرب البسط والمقام في $\cos^2x$: $\dfrac{\sec^2x}{2-\sec^2x}=\dfrac{1}{2\cos^2x-1}$" "\n"
  r"$2\cos^2x-1=\cos2x$ ، فالمقدار $\dfrac{1}{\cos2x}=\sec2x$",
  truth=sec(x)**2/(2-sec(x)**2), tag='التبسيط بمتطابقات ضعف الزاوية'),
# [e1] 2026 #7: a quadratic in cos x with a rejected root and a single answer in [0, 2pi); earlier uses: f3q7, f4q7, f6q7, f12q7, f22q8; here the
# quadratic is written with terms on both sides, 2cos^2 x - cos x = 3, the rejected root is a FRACTION above 1 (cos x = 3/2) and the answer is pi
# (cos x = -1; published: cos x = 1 -> 0 in f3q7, sin x = 1 in f4q7 and f12q7, [0, pi] in f6q7, f22q8); options = the four quadrantal angles, as
# the model: the root's sign (the factors (2cos x + 3)(cos x - 1): 0) x cos vs sin (3pi/2, pi/2)
Q('f39q7', U2[3], 'easy',
  F(r"حلّ المعادلة: $«0»=3$ في الفترة $[0,\,2\pi)$ هو:", (r'2\cos^{2}x-\cos x', 2*cos(x)**2-cos(x))),
  [O(st(r'\pi'), S_(P), 'set'), O(st('0'), S_(0), 'set'), O(st(r'\frac{3\pi}{2}'), S_(3*P/2), 'set'), O(st(r'\frac{\pi}{2}'), S_(P/2), 'set')],
  r"$2\cos^2x-\cos x-3=0 \Rightarrow (2\cos x-3)(\cos x+1)=0$" "\n"
  r"$\cos x=\frac32$ مرفوض لأنّ $-1\le\cos x\le1$ ، و $\cos x=-1 \Rightarrow x=\pi$",
  truth=lambda: sols(2*cos(x)**2-cos(x)-3, 0, 2*pi), tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
# [bg2.3-5] BOOK gap (not in papers 1-30): a zero product with a factor that is never zero, s = 12e^(-0.1t) cos(pi t/2) = 0 -> cos(pi t/2) = 0 only
# (e^(-0.1t) > 0); book S1 p. 73 ex 24 (a spring, y = 4e^(-3t) sin 2 pi t); template 2026 #8 (a trig equation, options of one kind) with a context
# as 2026 #12: a damped pendulum, pi t/2 = pi/2 + n pi -> t = 2n + 1; options = cos zeros vs sin zeros (t = 2n) x every n pi or only 2n pi
# (t = 4n + 1, 4n)
IndexQ('f39q8', U2[3], 'medium',
  r"تُعطى إزاحة ثقل بندول عن موضع اتزانه بالسنتيمترات بعد $t$ ثانية بالعلاقة: $s=12e^{-0.1t}\cos\frac{\pi t}{2}$ ، فإنّ جميع قيم $t$ التي يكون عندها الثقل في موضع اتزانه $(s=0)$ هي (حيث $n=0,\,1,\,2,\,\ldots$):",
  [T(r'$t=2n+1$', lambda n_: 2*n_ + 1), T(r'$t=2n$', lambda n_: 2*n_), T(r'$t=4n+1$', lambda n_: 4*n_ + 1), T(r'$t=4n$', lambda n_: 4*n_)],
  r"$e^{-0.1t}>0$ دائمًا، فلا يساوي الصفر، إذن $\cos\frac{\pi t}{2}=0$" "\n"
  r"$\frac{\pi t}{2}=\frac{\pi}{2}+n\pi \Rightarrow t=1+2n$ ، أي $t=1,\ 3,\ 5,\ \ldots$ ثانية",
  truth=lambda vals: only(vals, zeros_match39), tag='تطبيق حياتي على المعادلات المثلثية'),
# ---------------- unit 4
# [bg4.1-7] BOOK gap (not in papers 1-30): geometry of points given as complex numbers, the AREA of the triangle O, z, conj(z) (isosceles, OA = OB = |z|,
# but not right-angled); book S1 p. 166 ex 60, p. 193 test 15-17; template 2026 #24 (the angle between two given numbers, the points in the plane):
# z = 4 + 3i, AB = 6 vertical at x = 4, height 4 -> 12; options = a list of areas, each a real slip: the half forgotten (24), AB taken as 3 = Im z (6),
# the triangle taken as right-angled at O with legs |z| = 5 (25/2)
Q('f39q19', U4[1], 'easy',
  r"إذا كان: $z=4+3i$ ، وكانت النقطتان $A$ و $B$ تُمثِّلان العددين $z$ و $\bar{z}$ في المستوى المركب، و $O$ نقطة الأصل، فإنّ مساحة المثلث $OAB$ بالوحدات المربعة هي:",
  [O('12', 12), O('24', 24), O('6', 6), O(r'\frac{25}{2}', R(25, 2))],
  r"$A(4,\,3)$ ، $B(4,\,-3)$ ، فالضلع $AB$ رأسي طوله $3-(-3)=6$ ، وبُعده عن $O$ (الارتفاع) يساوي $4$" "\n"
  r"المساحة $=\frac12\times6\times4=12$",
  truth=lambda: R(1, 2)*Abs(re(4+3*I)*im(4-3*I) - re(4-3*I)*im(4+3*I)), tag='تمثيل العمليات في المستوى المركب', lead=NOTE_I(19, 25)),
# [11b] 2023 #19: x and y on both sides of the equality, a simple system; here the product xy is asked and y is negative: (x + 2y) + (x + 3y)i =
# (2 - x) + (y - 2)i -> x + y = 1, x + 2y = -2 -> y = -3, x = 4 (f4q19: x at once, y asked; f8q19: x + y; f14q19: y); options = a 2 x 2 of the
# sign slip when moving a term: -x moved to the left as -x (2y = 2: -4) x y moved as +y (x + 4y = -2: -2), both (-6)
Q('f39q20', U4[1], 'medium',
  r"إذا كان: $(x+2y)+(x+3y)\,i=(2-x)+(y-2)\,i$ ، حيث $x$ و $y$ عددان حقيقيان، فإنّ قيمة $xy$ هي:",
  [O('-12', -12), O('-4', -4), O('-2', -2), O('-6', -6)],
  r"الحقيقيان: $x+2y=2-x \Rightarrow 2x+2y=2 \Rightarrow x+y=1$ ، والتخيليان: $x+3y=y-2 \Rightarrow x+2y=-2$" "\n"
  r"بالطرح: $y=-3$ ، و $x=4$ ، فقيمة $xy=-12$",
  truth=lambda: (lambda s_: s_[X]*s_[Y])(solve([X+2*Y-(2-X), X+3*Y-(Y-2)], [X, Y])), tag='تساوي عددين مركبين'),
# [12F] 2026 #20 (z + iw + k): shared stem z = -3 - i, w = -1 - i; this item asks 2z - conj(z) + iw, a number and its OWN conjugate in one combination,
# then iw (published conjugate forms: conj(z) + iw, i conj(z) - w, z conj(z) + iw, (z - conj(z))w, 2 conj(z) - iw); options = real part (i^2 = -1 vs +1
# in iw) x imaginary part (conj(z) taken as z: 2z - z = z), as the model's grid
Q('f39q21', U4[2], 'easy',
  r"ناتج $2z-\bar{z}+iw$ هو:",
  [O('-2-4i', -2-4*I), O('-4-4i', -4-4*I), O('-2-2i', -2-2*I), O('-4-2i', -4-2*I)],
  r"$2z-\bar z=(-6-2i)-(-3+i)=-3-3i$ ، $iw=i(-1-i)=-i-i^2=1-i$" "\n" r"$2z-\bar z+iw=-3-3i+1-i=-2-4i$",
  truth=expand(2*Z39 - conjugate(Z39) + I*W39), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=-3-i$ ، $w=-1-i$", 21, 22)),
# [12F] 2026r #21 (z/w) / 2024 #21 (a square): second item of the shared stem, z^2/w, a SQUARE OVER THE OTHER NUMBER (published: z^2 w, z^2 + w, z^2 - 2w,
# z^2 - iw, z/w, w/z, iw/z); options = i^2 = -1 vs +1 in z^2 (10 + 6i) x multiplied by conj(w) or by w itself (the denominator 2 kept)
Q('f39q22', U4[2], 'medium',
  r"ناتج $\dfrac{z^{2}}{w}$ بالصورة القياسية هو:",
  [O('-7+i', -7+I), O('-8+2i', -8+2*I), O('-1-7i', -1-7*I), O('-2-8i', -2-8*I)],
  r"$z^2=(-3-i)^2=9+6i+i^2=8+6i$" "\n"
  r"$\dfrac{8+6i}{-1-i}\cdot\dfrac{-1+i}{-1+i}=\dfrac{-8+8i-6i+6i^2}{(-1)^2-i^2}=\dfrac{-14+2i}{2}=-7+i$",
  truth=lambda: simplify(expand(Z39**2) / W39), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12k] 2026 #22: the two values of b that make a quotient real; earlier uses: f3q23, f7q23, f9q23, f18q23, f29q24; here the unknown has a COEFFICIENT
# in the denominator, (b + 6i)/(3 + 2bi) (published: 1 + bi, 1 - bi, 2 + ai, b + i, b - 7i, and the products (b + 18i)(2 - bi), (-25 + bi)(1 - bi)):
# the imaginary part of (b + 6i)(3 - 2bi) is 18 - 2b^2 -> b = +-3; options = a +- list as the model: the root forgotten (+-9), the 2 of 2bi dropped
# (18 - b^2: +-3 sqrt2), 2b^2 = 18 solved as b^2 = 36 (+-6)
Q('f39q23', U4[2], 'medium',
  r"إذا كان العدد: $z=\dfrac{b+6i}{3+2bi}$ عددًا حقيقيًا، حيث $b$ عدد حقيقي، فإنّ قيم $b$ الممكنة هي:",
  [O(r'\pm 3', S_(3, -3), 'set'), O(r'\pm 9', S_(9, -9), 'set'), O(r'\pm 3\sqrt{2}', S_(3*sqrt(2), -3*sqrt(2)), 'set'), O(r'\pm 6', S_(6, -6), 'set')],
  r"$\dfrac{b+6i}{3+2bi}\cdot\dfrac{3-2bi}{3-2bi}=\dfrac{3b-2b^2i+18i-12bi^2}{9+4b^2}=\dfrac{15b+(18-2b^2)i}{9+4b^2}$" "\n"
  r"العدد حقيقي إذا كان الجزء التخيلي صفرًا: $18-2b^2=0 \Rightarrow b^2=9 \Rightarrow b=\pm3$",
  truth=lambda: FiniteSet(*solve(im(expand((X + 6*I)*(3 - 2*X*I))), X)), tag='قيمة ثابت تجعل العدد حقيقيًا أو تخيليًا'),
# [bg4.2-1] BOOK gap (not in papers 1-30): a complex root of a REAL cubic is given, so its conjugate is a root too; the quadratic factor of the pair,
# then the real root; book S1 p. 174, p. 179 ex 44-45; template 2026 #23 (a quadratic from the root and its conjugate): the root 2 + 2i of
# z^3 - z^2 - 4z + 24 = 0 -> (z^2 - 4z + 8)(z + 3) -> -3 (the pair 2 +- 2i is a root of no published item; u4e2q8 asks a coefficient of a cubic
# from its complex root, f35q23 the complex pair from the real root); options = the sign of the linear factor (z - r with -8r = 24) x the
# constant 24 divided by the pair's product |2 + 2i|^2 = 8 or not (+-24)
Q('f39q24', U4[2], 'medium',
  F(r"إذا كان العدد $2+2i$ أحد جذور المعادلة: $«0»=0$ ، فإنّ جذرها الحقيقي هو:", (r'z^{3}-z^{2}-4z+24', z**3 - z**2 - 4*z + 24)),
  [O('-3', -3), O('3', 3), O('-24', -24), O('24', 24)],
  r"المعاملات حقيقية، فالمرافق $2-2i$ جذر أيضًا: المجموع $4$ والضرب $4+4=8$ ، والعامل التربيعي $z^2-4z+8$" "\n"
  r"$z^3-z^2-4z+24=(z^2-4z+8)(z-r)$ ، والحدّ الثابت: $-8r=24 \Rightarrow r=-3$",
  truth=lambda: [r_ for r_ in solve(z**3 - z**2 - 4*z + 24, z) if r_.is_real][0], tag='حل معادلة تكعيبية في الأعداد المركبة'),
# [13e] 2025s #23: a wedge from a point, one ray dashed; here the vertex -2i ON THE IMAGINARY AXIS (published vertices off the axes: 2 - i, 1 + 2i,
# -2 - i, -1 + 2i; f5q25: 1 + i with pi/4, pi; f27q25: -1 - 2i with -pi/4, pi/2) and a right-angled wedge opening upwards, the ray at pi/4 dashed and
# the ray at 3pi/4 solid; options = vertex sign x which ray is strict
IndexQ('f39q25', U4[3], 'medium',
  r"متباينة المحل الهندسي (بدلالة $z$) التي تُمثِّل المنطقة المُظلَّلة في الشكل الآتي هي:",
  [T(r'$\frac{\pi}{4}<\text{Arg}(z+2i)\le\frac{3\pi}{4}$', R39_25),
   T(r'$\frac{\pi}{4}\le\text{Arg}(z+2i)<\frac{3\pi}{4}$', sector(V39, math.pi/4, 3*math.pi/4, hi_open=True)),
   T(r'$\frac{\pi}{4}<\text{Arg}(z-2i)\le\frac{3\pi}{4}$', sector(-V39, math.pi/4, 3*math.pi/4, lo_open=True)),
   T(r'$\frac{\pi}{4}\le\text{Arg}(z-2i)<\frac{3\pi}{4}$', sector(-V39, math.pi/4, 3*math.pi/4, hi_open=True))],
  r"رأس المنطقة $(0,-2)$ أي العدد $-2i$ ، فنكتب $\text{Arg}\big(z-(-2i)\big)=\text{Arg}(z+2i)$" "\n"
  r"الشعاع $\frac{\pi}{4}$ متقطّع فلا يُشمل: $\frac{\pi}{4}<$ ، والشعاع $\frac{3\pi}{4}$ متصل فيُشمل: $\le\frac{3\pi}{4}$",
  truth=region_truth(R39_25, PR39_25, 5), figure=figure('f39q25', fig_region2(R39_25, PR39_25, 5), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
