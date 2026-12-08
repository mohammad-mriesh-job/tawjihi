"""Full-year mock paper 34, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with
its [code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that
papers 1-30 do not ask (BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 34, part a1)
F34Q1 = 2*x**3 - 5*x**2 + 4*x + 3                # f34q1: divided by (2 - x)
F34Q2 = 2*x**(2*n + 1) + 5*x**(2*n) - 1           # f34q2: general exponents 2n + 1 and 2n


def rem34_q2():
    """f34q2: the remainder f(-1) is the same for every positive integer n (checked for n = 1..7)."""
    vals = {F34Q2.subs({n: k_, x: -1}) for k_ in range(1, 8)}
    assert len(vals) == 1, vals
    return vals.pop()


R34Q3 = 3000*(2 - x)/((5 - 2*x)*(9 - 4*x))      # f34q3: high-temperature function - low-temperature function


def low34_q3():
    """f34q3: the subtracted partial fraction (negative at x = 0), with its sign removed."""
    neg = [t_ for t_ in Add.make_args(apart(R34Q3, x)) if t_.subs(x, 0) < 0]
    assert len(neg) == 1, neg
    return -neg[0]


def one34(sols_):
    """f34q8: the single solution in the interval."""
    assert len(sols_) == 1, sols_
    return list(sols_)[0]


A34 = acos(R(3, 4))                              # f34q7: alpha = cos^-1(3/4)
SYM34 = {'alpha': A34}
Z34, W34 = 1 - 3*I, -3 - I                       # f34q21-22: the shared z, w (|z| = |w| = sqrt10)
L34Q25 = (x + 3)**2 + y**2 - 4*(x**2 + y**2)     # f34q25: |z + 3|^2 - 4|z|^2 with z = x + iy


A34_1 = [
# ---------------- unit 1
# [bg1.1-8] BOOK gap (not in papers 1-30): the divisor written (b - ax), here (2 - x): the quotient changes sign, the remainder does not;
# book S1 p. 21 ex 2 ((2x^5 - 5x^4 + 9x^2 - 10x + 15) ÷ (1 - 2x)); template 2026 #3 (a cubic on a linear divisor), asked in the quotient-and-
# remainder form of f17q2 (÷ (3x + 2), a divisor in standard form); options = the quotient of (x - 2) kept or negated x the remainder kept or negated
Q('f34q1', U1[1], 'medium',
  F(r"عند قسمة $f(x)=«0»$ على $(2-x)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r$ هما:", (r'2x^{3}-5x^{2}+4x+3', F34Q1)),
  [O(r'q(x)=-2x^{2}+x-2,\ r=7', Tuple(-2*x**2+x-2, 7), 'pairs'), O(r'q(x)=2x^{2}-x+2,\ r=7', Tuple(2*x**2-x+2, 7), 'pairs'),
   O(r'q(x)=-2x^{2}+x-2,\ r=-7', Tuple(-2*x**2+x-2, -7), 'pairs'), O(r'q(x)=2x^{2}-x+2,\ r=-7', Tuple(2*x**2-x+2, -7), 'pairs')],
  r"بالقسمة التركيبية على $(x-2)$: $2,\ -5,\ 4,\ 3 \to 2,\ -1,\ 2,\ 7$ ، فـ $f(x)=(x-2)(2x^2-x+2)+7$" "\n"
  r"$x-2=-(2-x)$ ، إذن $f(x)=(2-x)(-2x^2+x-2)+7$",
  truth=lambda: Tuple(*div(F34Q1, 2 - x, x)), tag='ناتج القسمة والباقي بالقسمة التركيبية'),
# [c6] E (expected), template 2026 #3: high powers with GENERAL exponents, 2x^(2n+1) + 5x^(2n) - 1 on (x + 1) for every positive integer n: the parity is
# read from the forms 2n + 1 and 2n, not from a number (published: the remainders of 2x^25 - x^12 + 6 and x^17 + 3x^16 - 5; f26q1: x^51 + kx^24 - 3 -> k);
# options = parity slip of each power (2n + 1 taken even: 6; 2n taken odd: -8; both: -4)
Q('f34q2', U1[1], 'medium',
  F(r"إذا كان $n$ عددًا صحيحًا موجبًا، فإنّ باقي قسمة الاقتران: $f(x)=«0»$ على $(x+1)$ هو:", (r'2x^{2n+1}+5x^{2n}-1', F34Q2)),
  [O('2', 2), O('6', 6), O('-8', -8), O('-4', -4)],
  r"صفر المقسوم عليه $x=-1$ ، و $2n+1$ عدد فردي: $(-1)^{2n+1}=-1$ ، و $2n$ عدد زوجي: $(-1)^{2n}=1$" "\n"
  r"$f(-1)=2(-1)+5(1)-1=2$",
  truth=rem34_q2, tag='نظرية الباقي: قوى عالية'),
# [bg1.2-4] BOOK gap (not in papers 1-30): a decomposition read in context, R(x) = (high-temperature function) - (low-temperature function), so the
# subtracted fraction is the low one; book S1 p. 33 ex 22-23 (diesel exhaust, 2000(4 - 3x)/((11 - 7x)(7 - 4x))); here an industrial oven,
# 3000(2 - x)/((5 - 2x)(9 - 4x)) = 1500/(5 - 2x) - 1500/(9 - 4x); template 2026 #2 (distinct linear factors, as f30q3 and f14q3, four fractions as
# options); options = which fraction (the two swapped) x the minus of the decomposition kept or not
Q('f34q3', U1[2], 'medium',
  F(r"إذا كان الاقتران: $R(x)=«0»$ ، $0\le x\le1$ يُمثِّل الفرق بين اقتران أعلى درجة حرارة داخل فرن صناعي واقتران أقلّ درجة حرارة داخله "
    r"بالسلسيوس، حيث $x$ مقدار القدرة التي يعمل بها الفرن، فإنّ اقتران أقلّ درجة حرارة هو:",
    (r'\frac{3000(2-x)}{(5-2x)(9-4x)}', R34Q3)),
  [O(r'\frac{1500}{9-4x}', 1500/(9-4*x)), O(r'\frac{1500}{5-2x}', 1500/(5-2*x)),
   O(r'-\frac{1500}{9-4x}', -1500/(9-4*x)), O(r'-\frac{1500}{5-2x}', -1500/(5-2*x))],
  r"$\dfrac{3000(2-x)}{(5-2x)(9-4x)}=\dfrac{A}{5-2x}+\dfrac{B}{9-4x} \Rightarrow 3000(2-x)=A(9-4x)+B(5-2x)$" "\n"
  r"$x=\frac52$: $-1500=-A \Rightarrow A=1500$ ، و $x=\frac94$: $-750=\frac12B \Rightarrow B=-1500$ ، إذن $R(x)=\dfrac{1500}{5-2x}-\dfrac{1500}{9-4x}$"
  "\n" r"اقتران أقلّ درجة حرارة هو الكسر المطروح: $\dfrac{1500}{9-4x}$",
  truth=low34_q3, tag='الكسور الجزئية في سياق حياتي'),
# ---------------- unit 2
# [bg2.1-9] BOOK gap (not in papers 1-30): a Pythagorean identity, then a difference of squares cancels, cot^2 x/(csc x - 1) = csc x + 1; book S1
# p. 44 Ex 5 (tan^2 x/(sec x - 1) = sec x + 1); template 2026 #6 («أيُّ الآتية مكافئ»; f11q5: (sec^2 x - 1)/sec^2 x, f13q4: a quadratic in cos x);
# options = the identity cot^2 x = csc^2 x - 1 kept or reversed (1 - csc^2 x: overall sign) x the factor left (csc x + 1) or the one cancelled
Q('f34q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\cot^{2}x}{\csc x-1}', cot(x)**2/(csc(x)-1))),
  [O(r'\csc x+1', csc(x)+1), O(r'-\csc x-1', -csc(x)-1), O(r'\csc x-1', csc(x)-1), O(r'1-\csc x', 1-csc(x))],
  r"$\cot^2x=\csc^2x-1=(\csc x-1)(\csc x+1)$" "\n"
  r"$\dfrac{(\csc x-1)(\csc x+1)}{\csc x-1}=\csc x+1$",
  truth=cot(x)**2/(csc(x)-1), tag='المتطابقات الأساسية'),
# [bg2.2-7] BOOK gap (not in papers 1-30): the triple angle of tan, tan 3x = (3tan x - tan^3 x)/(1 - 3tan^2 x); book S1 p. 60 ex 29; template
# 2026 #4 (one ratio given -> the ratio of a multiple angle, a fraction; f12q5: cos 3theta, f28q5: sin 3theta); here tan theta = 1/3, no quadrant needed
# (tan 3theta does not change when pi is added to theta); options = sign of tan^3 in the numerator (28/27) x sign of 3tan^2 in the denominator (4/3)
Q('f34q5', U2[2], 'medium',
  r"إذا كان: $\tan\theta=\frac{1}{3}$ ، فإنّ قيمة $\tan3\theta$ هي:",
  [O(r'\frac{13}{9}', R(13, 9)), O(r'\frac{14}{9}', R(14, 9)), O(r'\frac{13}{18}', R(13, 18)), O(r'\frac{7}{9}', R(7, 9))],
  r"$\tan3\theta=\tan(2\theta+\theta)=\dfrac{3\tan\theta-\tan^3\theta}{1-3\tan^2\theta}$" "\n"
  r"$\tan3\theta=\dfrac{1-\frac{1}{27}}{1-\frac{1}{3}}=\dfrac{26/27}{2/3}=\dfrac{13}{9}$",
  truth=tan(3*atan(R(1, 3))), tag='ثلاثة أمثال الزاوية بمعلومية نسبة'),
# [d15] E (expected), template 2026 #6 («أيُّ الآتية مكافئ»): power reduction of sin^2 at a HALF angle with a coefficient, 6 sin^2(x/2) = 3 - 3cos x
# (f14q5: cos^2 6x -> (1 + cos 12x)/2, no coefficient; published: sin^2 5x); options = sign (the cos^2 formula 1 + cos) x the 1/2 of the formula
# kept or forgotten (6 - 6cos x)
Q('f34q6', U2[2], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'6\sin^{2}\frac{x}{2}', 6*sin(x/2)**2)),
  [O(r'3-3\cos x', 3-3*cos(x)), O(r'3+3\cos x', 3+3*cos(x)), O(r'6-6\cos x', 6-6*cos(x)), O(r'6+6\cos x', 6+6*cos(x))],
  r"$\sin^2\theta=\dfrac{1-\cos2\theta}{2}$ ، ومع $\theta=\frac{x}{2}$ تكون $2\theta=x$" "\n"
  r"$6\sin^2\frac{x}{2}=6\cdot\dfrac{1-\cos x}{2}=3-3\cos x$",
  truth=6*sin(x/2)**2, tag='تقليص القوة ونصف الزاوية'),
# [bg2.3-2] BOOK gap (not in papers 1-30): an equation with a NON-SPECIAL value, solved through the inverse function: cos x = 3/4 -> x = alpha,
# 2pi - alpha with alpha = cos^-1(3/4) (every published equation has special values); book S1 pp. 63-64 Ex 2 (cos x = 0.65) and p. 72 ex 3-5;
# template 2026 #8 (two angles in an interval); options = list of quadrant pairs: the sine's (alpha, pi - alpha), the negative value's
# (pi - alpha, pi + alpha), the tangent's period (alpha, pi + alpha)
Q('f34q7', U2[3], 'medium',
  F(r"إذا كانت $\alpha=\cos^{-1}\frac{3}{4}$ ، فإنّ حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هي:", (r'4\cos x-3', 4*cos(x)-3)),
  [O(st(r'\alpha', r'2\pi-\alpha'), S_(A34, 2*pi-A34), 'set', SYM34), O(st(r'\alpha', r'\pi-\alpha'), S_(A34, pi-A34), 'set', SYM34),
   O(st(r'\pi-\alpha', r'\pi+\alpha'), S_(pi-A34, pi+A34), 'set', SYM34), O(st(r'\alpha', r'\pi+\alpha'), S_(A34, pi+A34), 'set', SYM34)],
  r"$4\cos x=3 \Rightarrow \cos x=\frac34$ ، وهي قيمة موجبة: الحلّ في الربعين الأول والرابع، وزاوية الإسناد $\alpha=\cos^{-1}\frac34$" "\n"
  r"$x=\alpha$ ، $x=2\pi-\alpha$",
  truth=lambda: solveset(4*cos(x)-3, x, Interval.Ropen(0, 2*pi)), tag='معادلة مثلثية بقيمة غير خاصة'),
# [bg2.3-10] BOOK gap (not in papers 1-30): ONE fraction in cos x set equal to a number, (2 - cos x)/(1 + cos x) = 5 -> cos x = -1/2 by cross-multiplying
# (f19q7, f28q7: sums of two fractions); book S1 p. 75 test q35 ((1 - cos x)/(1 + cos x) = 3); template 2026 #7 (a single solution in an interval; here
# (pi, 2pi), the interval of 2026 #8); options = sign of cos x (6cos x = 3: 5pi/3) x reference angle pi/3 vs pi/6 (7pi/6; both: 11pi/6)
Q('f34q8', U2[3], 'medium',
  F(r"حلّ المعادلة: $«0»=5$ في الفترة $(\pi,\,2\pi)$ هو:", (r'\frac{2-\cos x}{1+\cos x}', (2-cos(x))/(1+cos(x)))),
  [O(r'\frac{4\pi}{3}', 4*P/3), O(r'\frac{5\pi}{3}', 5*P/3), O(r'\frac{7\pi}{6}', 7*P/6), O(r'\frac{11\pi}{6}', 11*P/6)],
  r"$2-\cos x=5(1+\cos x)=5+5\cos x \Rightarrow -6\cos x=3 \Rightarrow \cos x=-\frac12$" "\n"
  r"في الفترة $(\pi,\,2\pi)$ جيب التمام سالب في الربع الثالث فقط، وزاوية الإسناد $\frac{\pi}{3}$: $x=\pi+\frac{\pi}{3}=\frac{4\pi}{3}$",
  truth=lambda: one34(sols((2-cos(x))/(1+cos(x))-5, pi, 2*pi, closed_lo=False)), tag='معادلة فيها كسر واحد في نسبة مثلثية'),
# ---------------- unit 4
# [bg4.1-8] BOOK gap (not in papers 1-30): the principal argument from an angle outside (-pi, pi]: arg z = Arg z + 2pi n, so
# 2(cos(-4pi/3) + i sin(-4pi/3)) is not yet in principal form and Arg z = -4pi/3 + 2pi = 2pi/3; book S1 p. 159 (arg and Arg) and p. 163 «أتعلّم» (add or
# subtract 2pi n); template 2026 #19 / 2025s #20 (the argument of a given number); options = the minus of the angle kept or dropped x reduced by 2pi or
# not (-4pi/3; 4pi/3; 4pi/3 - 2pi = -2pi/3)
Q('f34q19', U4[1], 'easy',
  r"إذا كان: $z=2\left(\cos\left(-\frac{4\pi}{3}\right)+i\sin\left(-\frac{4\pi}{3}\right)\right)$ ، فإنّ $\text{Arg}(z)$ هي:",
  [O(r'\frac{2\pi}{3}', 2*P/3), O(r'-\frac{4\pi}{3}', -4*P/3), O(r'\frac{4\pi}{3}', 4*P/3), O(r'-\frac{2\pi}{3}', -2*P/3)],
  r"$-\frac{4\pi}{3}$ ليست في الفترة $(-\pi,\,\pi]$ ، فنضيف $2\pi$: $-\frac{4\pi}{3}+2\pi=\frac{2\pi}{3}$" "\n"
  r"$\text{Arg}(z)=\frac{2\pi}{3}$ (تحقّق: $z=2\left(-\frac12+\frac{\sqrt3}{2}i\right)=-1+\sqrt3\,i$ في الربع الثاني)",
  truth=lambda: arg(expand(2*(cos(-4*pi/3)+I*sin(-4*pi/3)))), tag='السعة الرئيسة', lead=NOTE_I(19, 25)),
# [11p] 2026r #20: the real constant from Arg(z) = special angle, here the unknown in the IMAGINARY part, z = 4 + ai with Arg = -pi/3 (4th quadrant)
# (published: a + 3i at pi/6, a + sqrt3 i at pi/3; f4q21: a + 6i at 2pi/3; f30q20: a - 3i at -5pi/6, the unknown always the real part); options = sign
# of a (quadrant) x tan vs cot (a = 4 cot(pi/3) = 4 sqrt3/3)
Q('f34q20', U4[1], 'easy',
  r"إذا كان: $z=4+ai$ ، حيث $a$ عدد حقيقي، وكان: $\text{Arg}(z)=-\frac{\pi}{3}$ ، فإنّ قيمة $a$ هي:",
  [O(r'-4\sqrt{3}', -4*sqrt(3)), O(r'4\sqrt{3}', 4*sqrt(3)), O(r'-\frac{4\sqrt{3}}{3}', -4*sqrt(3)/3), O(r'\frac{4\sqrt{3}}{3}', 4*sqrt(3)/3)],
  r"$\tan\left(-\frac{\pi}{3}\right)=-\sqrt3=\dfrac{a}{4}$" "\n"
  r"$a=-4\sqrt3$ (سالب لأنّ الزاوية في الربع الرابع)",
  truth=lambda: [s_ for s_ in solve(X/4-tan(-pi/3), X) if simplify(arg(4+s_*I)+pi/3) == 0][0], tag='السعة الرئيسة'),
# [12F] 2026 #20-21: shared stem z = 1 - 3i, w = -3 - i; this item asks zw - conj(z), a product minus a conjugate (a new form: published products zw,
# z conj(w), conj(z) w, conj(z) conj(w), izw, and the sum z conj(z) + iw); options = real part (i^2 = -1 vs +1 in zw: -7 vs -1) x imaginary part
# (z subtracted instead of conj(z): 5 vs 11), as the model's real x imaginary grid
Q('f34q21', U4[2], 'easy',
  r"ناتج $zw-\bar{z}$ هو:",
  [O('-7+5i', -7+5*I), O('-1+5i', -1+5*I), O('-7+11i', -7+11*I), O('-1+11i', -1+11*I)],
  r"$zw=(1-3i)(-3-i)=-3-i+9i+3i^2=-6+8i$ ، و $\bar z=1+3i$" "\n" r"$zw-\bar z=-6+8i-1-3i=-7+5i$",
  truth=expand(Z34*W34-conjugate(Z34)), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=1-3i$ ، $w=-3-i$", 21, 22)),
# [12F] 2026 #20-21: shared stem z = 1 - 3i, w = -3 - i; this item asks 1/z + 1/w, the sum of two reciprocals (a new form, sibling of 2025 #22
# 1/z + w/|z|^2; published: 1/z + w/10, 1/w + z/|w|^2, 1/(z + w)); |z| = |w| = sqrt10, so the sum is (conj z + conj w)/10; options = the conjugate
# taken or not (1/z read as z/|z|^2) x the reciprocals added as 1/(z + w)
Q('f34q22', U4[2], 'medium',
  r"ناتج $\dfrac{1}{z}+\dfrac{1}{w}$ بالصورة القياسية هو:",
  [O(r'-\frac{1}{5}+\frac{2}{5}i', -R(1, 5)+R(2, 5)*I), O(r'-\frac{1}{5}-\frac{2}{5}i', -R(1, 5)-R(2, 5)*I),
   O(r'-\frac{1}{10}+\frac{1}{5}i', -R(1, 10)+R(1, 5)*I), O(r'-\frac{1}{10}-\frac{1}{5}i', -R(1, 10)-R(1, 5)*I)],
  r"$|z|^2=1+9=10$ ، $|w|^2=9+1=10$ ، و $\dfrac1z=\dfrac{\bar z}{|z|^2}=\dfrac{1+3i}{10}$ ، $\dfrac1w=\dfrac{\bar w}{|w|^2}=\dfrac{-3+i}{10}$" "\n"
  r"$\dfrac1z+\dfrac1w=\dfrac{-2+4i}{10}=-\dfrac15+\dfrac25i$",
  truth=expand(1/Z34+1/W34), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12j1] 2026 #23: the quadratic with real coefficients and a given complex root; earlier uses: f5q23 (-5 + 2i), f6q23 (2 - 5i), f11q24 (-4 + i), f24q24
# (-1 - sqrt5 i, a surd imaginary part); here a SURD REAL part, sqrt2 + 3i, so the sum 2 sqrt2 is irrational and the product 2 + 9 = 11 an integer (every
# published root has a rational real part); options = sign of the sum x sum and product swapped, as the model
Q('f34q23', U4[2], 'easy',
  r"المعادلة التربيعية ذات المعاملات الحقيقية التي أحد جذريها العدد المركّب $(\sqrt{2}+3i)$ هي:",
  [O(r'x^{2}-2\sqrt{2}x+11=0', x**2-2*sqrt(2)*x+11, 'rel'), O(r'x^{2}+2\sqrt{2}x+11=0', x**2+2*sqrt(2)*x+11, 'rel'),
   O(r'x^{2}-11x+2\sqrt{2}=0', x**2-11*x+2*sqrt(2), 'rel'), O(r'x^{2}+11x+2\sqrt{2}=0', x**2+11*x+2*sqrt(2), 'rel')],
  r"الجذر الآخر هو المرافق $\sqrt2-3i$ ، المجموع $2\sqrt2$ والضرب $(\sqrt2)^2+3^2=2+9=11$" "\n" r"$x^2-2\sqrt2\,x+11=0$",
  truth=expand((x-(sqrt(2)+3*I))*(x-(sqrt(2)-3*I))), tag='معادلة تربيعية بمعلومية جذر مركب'),
# [bg4.2-6] BOOK gap (not in papers 1-30): an equation in x^2 solved through a cubic in t = x^2: x^6 + 4x^4 = 9x^2 + 36 -> t^3 + 4t^2 - 9t - 36
# = (t + 4)(t - 3)(t + 3) = 0, so only x^2 = 3 gives real solutions and x^2 = -4, -3 give four non-real ones; book S1 p. 179 ex 53 (x^6 + 164x^2 =
# 20(x^4 + 20)); template 2026 #1 (a polynomial equation not set to zero) in the count form of f15q1; options = list: the six solutions counted,
# the three values of t counted, the negative root -sqrt3 forgotten
Q('f34q24', U4[2], 'medium',
  F(r"عدد الحلول الحقيقية للمعادلة: $«0»=«1»$ هو:", (r'x^{6}+4x^{4}', x**6+4*x**4), (r'9x^{2}+36', 9*x**2+36)),
  [O('2', 2), O('6', 6), O('3', 3), O('1', 1)],
  r"بالتعويض $t=x^2$: $t^3+4t^2-9t-36=0 \Rightarrow t^2(t+4)-9(t+4)=0 \Rightarrow (t+4)(t-3)(t+3)=0$" "\n"
  r"$x^2=3 \Rightarrow x=\pm\sqrt3$ (حلّان حقيقيان) ، أمّا $x^2=-4$ و $x^2=-3$ فتعطي $\pm2i$ و $\pm\sqrt3\,i$ (غير حقيقية)",
  truth=lambda: len(set(real_roots(Poly(x**6+4*x**4-9*x**2-36, x)))), tag='معادلة في مربع المتغير تُحلّ بالتعويض'),
# [bg4.3-3] BOOK gap (not in papers 1-30): the Apollonius circle |z - a| = k|z - b| with k != 1 (a ratio of distances 2, not 1: a circle, not a line);
# book S1 p. 191 ex 35 (|z - 6| = 2|z + 6 - 9i|: centre (-10, 12), r = 10); template 2023 #25 / l3c f14q25 (a locus from a ratio of distances; there the
# ratio 1 gives a line); here |z + 3| = 2|z| -> (x - 1)^2 + y^2 = 4; options = centre sign (completing the square) x radius vs radius squared
IndexQ('f34q25', U4[3], 'hard',
  r"المحل الهندسي للنقاط التي تُمثّل العدد المركّب $z$ الذي يُحقّق المعادلة: $|z+3|=2|z|$ هو دائرة:",
  [T(r'مركزها $(1,\,0)$ ، ونصف قطرها $2$', Tuple(1, 0, 2)), T(r'مركزها $(-1,\,0)$ ، ونصف قطرها $2$', Tuple(-1, 0, 2)),
   T(r'مركزها $(1,\,0)$ ، ونصف قطرها $4$', Tuple(1, 0, 4)), T(r'مركزها $(-1,\,0)$ ، ونصف قطرها $4$', Tuple(-1, 0, 4))],
  r"$z=x+iy$: $(x+3)^2+y^2=4(x^2+y^2) \Rightarrow 3x^2-6x+3y^2-9=0 \Rightarrow x^2-2x+y^2=3$" "\n"
  r"$(x-1)^2+y^2=4$: دائرة مركزها $(1,0)$ ونصف قطرها $2$",
  truth=lambda vals: only(vals, lambda v_: expand(L34Q25 + 3*((x-v_[0])**2 + (y-v_[1])**2 - v_[2]**2)) == 0),
  tag='المحل الهندسي: الدائرة'),
]
