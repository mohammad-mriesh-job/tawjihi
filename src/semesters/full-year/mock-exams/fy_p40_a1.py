"""Full-year mock paper 40, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with
its [code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that
papers 1-30 do not ask (BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 40, part a1)
F40Q2 = x**4 - 5*x**2 + 2*x + 1                     # f40q2: a quartic with the x^3 term missing, divided by (x - 2)
A40_, B40_, C40_, D40_ = symbols('A B C D')          # f40q3: unknown constants of a decomposition form
FRAC40_3 = (3*x**2 + 5*x + 10)/(x**4 + 5*x**2)       # f40q3: x^2(x^2 + 5); = 1/x + 2/x^2 + (1 - x)/(x^2 + 5)
K40 = symbols('k', real=True)                        # f40q21: the real constant k of z + iw + k
A40Q23 = symbols('a')                                # f40q23: the unknown leading coefficient
Z40, W40 = 4 - 3*I, 2 + I                            # f40q21-22: the shared z, w


def can_form40(form, frac):
    """True when constants A, B, C, D exist that make the form identically equal to the fraction (f40q3)."""
    eqs = Poly(expand(numer(together(form - frac))), x).all_coeffs()
    return linsolve(eqs, [A40_, B40_, C40_, D40_]) != EmptySet


def same40_on(expr_a, expr_b, lo, hi):
    """expr_a = expr_b at 12 points inside (lo, hi) (f40q4, f40q5: identities that hold on an interval only)."""
    return all(abs(N((expr_a - expr_b).subs(x, lo + (hi - lo)*R(j_, 13)), 30)) < 1e-12 for j_ in range(1, 13))


def area40_q1():
    """f40q1: the root w > 1 of w(w + 2)(w - 1) = 140, then the six faces of the closed box (w + 2) x w x (w - 1)."""
    w_ = [r_ for r_ in solve(x*(x + 2)*(x - 1) - 140, x) if r_.is_real and r_ > 1][0]
    l_, b_, h_ = w_ + 2, w_, w_ - 1
    return 2*(l_*b_ + l_*h_ + b_*h_)


A40_1 = [
# ---------------- unit 1
# [bg1.1-11] BOOK gap (not in papers 1-30): volume -> dimensions -> surface area, the asked quantity is the area of the material; book S1 p. 35
# test 18 (a closed iron tank, V = 30 m^3 -> 62 m^2); template 2026 #18 (a context, units in the stem and the options; the cubic solved by the
# factor theorem as in f4q1, f18q1): a closed cardboard box (x + 2) x x x (x - 1) cm with V = 140 cm^3 -> x = 5 (x^3 + x^2 - 2x - 140 = (x - 5)(x^2 + 6x + 28)),
# so 7 x 5 x 4 cm and 166 cm^2 of cardboard (published: the papers stop at the dimension, f4q1, f14q2, f18q1; not the 72 cm^3 box 3 x 4 x 6 of u1e3q6);
# options = the lid left out (131) x each pair of equal faces counted once (83; both 48)
Q('f40q1', U1[1], 'medium',
  r"عُلبة مغلقة من الكرتون على شكل متوازي مستطيلات، طولها $(x+2)\ \text{cm}$ ، وعرضها $x\ \text{cm}$ ، وارتفاعها $(x-1)\ \text{cm}$ ، وحجمها $140\ \text{cm}^3$ ، فإنّ مساحة الكرتون اللازم لصنعها (بإهمال أجزاء اللصق) هي:",
  [O('166', 166, units='cm^2'), O('131', 131, units='cm^2'), O('83', 83, units='cm^2'), O('48', 48, units='cm^2')],
  r"$x(x+2)(x-1)=140 \Rightarrow x^3+x^2-2x-140=0$ ، و $x=5$ صفر له: $125+25-10-140=0$ ، والناتج $x^2+6x+28$ ليس له أصفار حقيقية" "\n"
  r"الأبعاد $7,\ 5,\ 4$ ، والمساحة الكلية $2(7\times5+7\times4+5\times4)=2(35+28+20)=166\ \text{cm}^2$",
  truth=lambda: area40_q1(), tag='تطبيق حياتي على نظرية العوامل'),
# [b4] E (expected; WB p.6), template 2026 #3: missing power in synthetic division, here a QUARTIC with the x^3 term missing, x^4 - 5x^2 + 2x + 1
# divided by (x - 2), and only the quotient asked (its constant term is 0); f11q1 asked the quotient and the remainder of the cubic
# 2x^3 + 3x^2 - 4 on (x + 2) (published: 2x^3 - 7x + 4 on (x - 2)); options = placeholder written or not x the zero 2 or -2
Q('f40q2', U1[1], 'easy',
  F(r"عند قسمة $f(x)=«0»$ على $(x-2)$ باستعمال القسمة التركيبية، فإنّ ناتج القسمة $q(x)$ هو:", (r'x^{4}-5x^{2}+2x+1', F40Q2)),
  [O(r'x^{3}+2x^{2}-x', x**3+2*x**2-x), O(r'x^{2}-3x-4', x**2-3*x-4), O(r'x^{3}-2x^{2}-x+4', x**3-2*x**2-x+4), O(r'x^{2}-7x+16', x**2-7*x+16)],
  r"نكتب معامل $x^3$ صفرًا: $1,\ 0,\ -5,\ 2,\ 1$ ، وصفر المقسوم عليه $2$ ، وبالقسمة التركيبية: $1,\ 2,\ -1,\ 0$ والباقي $1$" "\n"
  r"إذن $q(x)=x^3+2x^2-x$",
  truth=lambda: div(F40Q2, x-2, x)[0], tag='ناتج القسمة والباقي بالقسمة التركيبية'),
# [bg1.2-2] BOOK gap (not in papers 1-30): a MIXED denominator, a repeated linear factor x^2 together with an irreducible quadratic x^2 + 5, so
# A/x + B/x^2 + (Cx + D)/(x^2 + 5); book S1 p. 35 test 14 ((4x^2 - x - 2)/(x^4 + 2x^2)), p. 33 ex 21; template 2026 #2 «أيُّ الآتية» (the correct
# FORM, as f2q3, f27q3; published forms: each factor type on its own); options = the first power A/x dropped x a constant over the quadratic
IndexQ('f40q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل الصورة الصحيحة لتجزئة المقدار النسبي $«0»$ إلى كسور جزئية، حيث $A$ و $B$ و $C$ و $D$ ثوابت؟", (r'\frac{3x^{2}+5x+10}{x^{4}+5x^{2}}', FRAC40_3)),
  [O(r'\frac{A}{x}+\frac{B}{x^{2}}+\frac{Cx+D}{x^{2}+5}', A40_/x+B40_/x**2+(C40_*x+D40_)/(x**2+5)),
   O(r'\frac{A}{x^{2}}+\frac{Bx+C}{x^{2}+5}', A40_/x**2+(B40_*x+C40_)/(x**2+5)),
   O(r'\frac{A}{x}+\frac{B}{x^{2}}+\frac{C}{x^{2}+5}', A40_/x+B40_/x**2+C40_/(x**2+5)),
   O(r'\frac{A}{x^{2}}+\frac{B}{x^{2}+5}', A40_/x**2+B40_/(x**2+5))],
  r"$x^4+5x^2=x^2(x^2+5)$: العامل $x$ مكرّر مرتين، فله كسران $\dfrac{A}{x}+\dfrac{B}{x^2}$" "\n"
  r"والعامل $x^2+5$ لا يتحلّل، فبسطه خطي: $\dfrac{A}{x}+\dfrac{B}{x^2}+\dfrac{Cx+D}{x^2+5}$",
  truth=lambda vals: only(vals, lambda v_: can_form40(v_, FRAC40_3)), tag='تجزئة: الصورة الصحيحة للتجزئة'),
# ---------------- unit 2
# [i13] E (expected; WB u2-l1 #8), template 2026 #6 «أيُّ الآتية مكافئ»: a sum of two logarithms whose product is a Pythagorean identity, here the
# SECANT family ln|sec x - 1| + ln|sec x + 1| = ln|sec^2 x - 1| = 2 ln|tan x| (f15q4: the cos form -> 2 ln|sin x|; published: the sin form
# -> 2 ln|cos x|); options = tan vs cot (1 + tan^2 = sec^2 mixed up with 1 + cot^2 = csc^2) x power law (2 ln|u| vs (ln|u|)^2)
IndexQ('f40q4', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\ln|\sec x-1|+\ln|\sec x+1|', log(sec(x)-1)+log(sec(x)+1))),
  [O(r'2\ln|\tan x|', 2*log(tan(x))), O(r'\left(\ln|\tan x|\right)^{2}', log(tan(x))**2), O(r'2\ln|\cot x|', 2*log(cot(x))),
   O(r'\left(\ln|\cot x|\right)^{2}', log(cot(x))**2)],
  r"مجموع لوغاريتمين: $\ln\left|(\sec x-1)(\sec x+1)\right|=\ln\left|\sec^2x-1\right|=\ln\left|\tan^2x\right|$" "\n"
  r"قانون القوة: $\ln\left|\tan^2x\right|=2\ln|\tan x|$",
  truth=lambda vals: only(vals, lambda v_: same40_on(log(sec(x)-1)+log(sec(x)+1), v_, 0, pi/2)), tag='المتطابقات الأساسية'),
# [bg2.2-3] BOOK gap (not in papers 1-30): power reduction read backwards UNDER A ROOT, sqrt((1 - cos 4x)/2) = |sin 2x|, and the interval
# pi/2 < x < pi puts 2x in (pi, 2pi), where sin 2x < 0, so the root is -sin 2x; book S1 p. 75 test q33 (sqrt((1 - cos 8x)/2) = |sin 4x|); the unit
# bank (u2e3q5: sqrt((1 + cos 6x)/2) on (0, pi/6) = cos 3x) never needs the minus sign; template 2026 #4 (a half-angle value whose sign comes
# from the quadrant); options = sign (the absolute value dropped: sin 2x) x the formula of 1 - cos 2u (2 sin^2 u) mixed up with that of
# 1 + cos 2u (2 cos^2 u)
IndexQ('f40q5', U2[2], 'medium',
  F(r"إذا كان: $\frac{\pi}{2}<x<\pi$ ، فإنّ المقدار $«0»$ يساوي:", (r'\sqrt{\frac{1-\cos 4x}{2}}', sqrt((1-cos(4*x))/2))),
  [O(r'-\sin 2x', -sin(2*x)), O(r'\sin 2x', sin(2*x)), O(r'-\cos 2x', -cos(2*x)), O(r'\cos 2x', cos(2*x))],
  r"$\cos4x=1-2\sin^2 2x \Rightarrow \dfrac{1-\cos4x}{2}=\sin^2 2x$ ، و $\sqrt{\sin^2 2x}=|\sin2x|$" "\n"
  r"$\pi<2x<2\pi$ فيكون $\sin2x<0$ ، إذن المقدار يساوي $-\sin2x$",
  truth=lambda vals: only(vals, lambda v_: same40_on(sqrt((1-cos(4*x))/2), v_, pi/2, pi)), tag='تقليص القوة ونصف الزاوية'),
# [bg2.2-8] BOOK gap (not in papers 1-30): SIXTH powers, sin^6 x + cos^6 x = 1 - 3 sin^2 x cos^2 x = 1 - (3/4) sin^2 2x (a sum of cubes of sin^2 x
# and cos^2 x); book S1 p. 75 test q16; template 2026 #4 (a given ratio -> a value, fractions in the options), as the fourth powers of f13q6, f28q6;
# here sin 2x = 1/3 -> 11/12; options = 3/4 vs 1/2 (the fourth-power formula 1 - (1/2) sin^2 2x: 17/18) x sin 2x squared or not (3/4; both 5/6)
Q('f40q6', U2[2], 'hard',
  F(r"إذا كان: $\sin 2x=\frac{1}{3}$ ، فإنّ قيمة $«0»$ هي:", (r'\sin^{6}x+\cos^{6}x', sin(x)**6+cos(x)**6)),
  [O(r'\frac{11}{12}', R(11, 12)), O(r'\frac{17}{18}', R(17, 18)), O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{5}{6}', R(5, 6))],
  r"$\sin^6x+\cos^6x=(\sin^2x+\cos^2x)^3-3\sin^2x\cos^2x(\sin^2x+\cos^2x)=1-3\sin^2x\cos^2x=1-\frac34\sin^2 2x$" "\n"
  r"$1-\frac34\cdot\frac19=1-\frac{1}{12}=\frac{11}{12}$",
  truth=(sin(x)**6+cos(x)**6).subs(x, asin(R(1, 3))/2), tag='مجموع القوى السادسة بمعلومية ضعف الزاوية'),
# [bg2.3-3] BOOK gap (not in papers 1-30): squaring both sides, then rejecting the extraneous roots («الحل الدخيل»): sin x + cos x = -1 ->
# 1 + sin 2x = 1 -> x = 0, pi/2, pi, 3pi/2, and the check keeps pi, 3pi/2; book S1 pp. 69-70 Ex 6 (cos x - sin x = 1), p. 75 test q39-40;
# template 2026 #8 (the solutions in an interval, a list of angle sets); options = no check (all four), the rejected pair (0, pi/2: the
# solutions of sin x + cos x = 1), one factor of sin x cos x = 0 lost (pi only)
Q('f40q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-1$ في الفترة $[0,\,2\pi)$ هي:", (r'\sin x+\cos x', sin(x)+cos(x))),
  [O(st(r'\pi', r'\frac{3\pi}{2}'), S_(P, 3*P/2), 'set'), O(st('0', r'\frac{\pi}{2}', r'\pi', r'\frac{3\pi}{2}'), S_(0, P/2, P, 3*P/2), 'set'),
   O(st('0', r'\frac{\pi}{2}'), S_(0, P/2), 'set'), O(st(r'\pi'), S_(P), 'set')],
  r"بتربيع الطرفين: $\sin^2x+2\sin x\cos x+\cos^2x=1 \Rightarrow \sin2x=0 \Rightarrow x=0,\ \frac{\pi}{2},\ \pi,\ \frac{3\pi}{2}$" "\n"
  r"التحقّق في المعادلة الأصلية: $x=0$ و $x=\frac{\pi}{2}$ تعطيان $1$ (حلّان دخيلان)، و $x=\pi$ و $x=\frac{3\pi}{2}$ تعطيان $-1$ ✔",
  truth=lambda: sols(sin(x)+cos(x)+1, 0, 2*pi), tag='معادلة مثلثية بتربيع الطرفين'),
# [bg2.3-7] BOOK gap (not in papers 1-30): a COMPOSITE equation settled by a range, cos(sin x) = 1 -> sin x = 2 pi n, and |sin x| <= 1 < 2 pi
# leaves sin x = 0 -> 0, pi; book S1 p. 73 ex 33 (تبرير, there sin(cos x) = 0); template 2026 #8 (the solutions in an interval, a list of angle
# sets); options = the outer function solved alone (cos x = 1: 0), the value 1 carried inside (sin x = 1: pi/2), the composition reversed
# (cos x = 0: pi/2, 3pi/2)
Q('f40q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=1$ في الفترة $[0,\,2\pi)$ هي:", (r'\cos(\sin x)', cos(sin(x)))),
  [O(st('0', r'\pi'), S_(0, P), 'set'), O(st('0'), S_(0), 'set'), O(st(r'\frac{\pi}{2}'), S_(P/2), 'set'),
   O(st(r'\frac{\pi}{2}', r'\frac{3\pi}{2}'), S_(P/2, 3*P/2), 'set')],
  r"$\cos u=1 \Rightarrow u=2\pi n$ ، و $-1\le\sin x\le1$ ، والمضاعف الوحيد لـ $2\pi$ في $[-1,1]$ هو $0$" "\n"
  r"$\sin x=0 \Rightarrow x=0,\ \pi$",
  truth=lambda: sols(cos(sin(x))-1, 0, 2*pi), tag='معادلة مركّبة تُحسم بمدى النسبة'),
# ---------------- unit 4
# [bg4.1-1] BOOK gap (not in papers 1-30): the product of two roots of NEGATIVE numbers, sqrt(-5) x sqrt(-20) = (i sqrt5)(i sqrt20) = i^2 sqrt100
# = -10: the rule sqrt(a) sqrt(b) = sqrt(ab) holds for non-negative numbers only; book S1 p. 153 (the «صحيح / خطأ» box), p. 154 Ex 2.1; template
# 2023 #18 (a value with i, options +-k and +-ki); options = sign (10 = sqrt((-5)(-20)), the rule for positive numbers) x real vs imaginary
# (one factor i lost: +-10i)
Q('f40q19', U4[1], 'easy',
  F(r"ناتج $«0»$ هو:", (r'\sqrt{-5}\times\sqrt{-20}', sqrt(-5)*sqrt(-20))),
  [O('-10', -10), O('10', 10), O('-10i', -10*I), O('10i', 10*I)],
  r"$\sqrt{-5}=i\sqrt5$ ، $\sqrt{-20}=i\sqrt{20}$" "\n"
  r"$\sqrt{-5}\times\sqrt{-20}=i^2\sqrt{5\times20}=-\sqrt{100}=-10$",
  truth=sqrt(-5)*sqrt(-20), tag='ضرب جذرين لعددين سالبين', lead=NOTE_I(19, 25)),
# [11l] 2025s #20: |z| and Arg(conj z) -> standard form, here Arg(conj z) = 2pi/3, so Arg z = -2pi/3 and z in the 3rd quadrant with the
# reference angle pi/3, |z| = 16 (f5q20: -2pi/3 -> 2nd quadrant, |z| = 4; f20q20: pi/3 -> 4th quadrant, |z| = 12; published: 5pi/6 -> 3rd quadrant
# with pi/6 and |z| = 10 (u4e10q2: -5 sqrt3 - 5i), -pi/6 -> 1st with |z| = 6; |z| = 10 here would share three options with u4e10q2);
# options = z vs conj z (the argument not negated) x the values of cos and sin of pi/3 swapped
Q('f40q20', U4[1], 'medium',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $|z|=16$ ، $\text{Arg}(\bar{z})=\frac{2\pi}{3}$ ، فإنّ الصورة القياسية للعدد المركّب $z$ هي:",
  [O(r'-8-8\sqrt{3}i', -8-8*sqrt(3)*I), O(r'-8+8\sqrt{3}i', -8+8*sqrt(3)*I), O(r'-8\sqrt{3}-8i', -8*sqrt(3)-8*I), O(r'-8\sqrt{3}+8i', -8*sqrt(3)+8*I)],
  r"$\text{Arg}(z)=-\text{Arg}(\bar z)=-\frac{2\pi}{3}$" "\n"
  r"$z=16\left(\cos\left(-\frac{2\pi}{3}\right)+i\sin\left(-\frac{2\pi}{3}\right)\right)=16\left(-\frac12-\frac{\sqrt3}{2}i\right)=-8-8\sqrt3i$",
  truth=expand(conjugate(16*(cos(2*pi/3)+I*sin(2*pi/3)))), tag='من الصورة المثلثية إلى الصورة القياسية'),
# [12F] 2026 #20-21: shared stem z = 4 - 3i, w = 2 + i; this item asks the real k that makes z + iw + k PURELY IMAGINARY (a new form: the model's
# own constant k as the unknown; published: z + iw + k computed, f21q22 the real k making z + k w real); options = sign (k = Re instead of -Re)
# x i^2 = -1 vs +1 in iw (5 - i: k = -5), as the model's real-part switch
Q('f40q21', U4[2], 'easy',
  r"إذا كان العدد $z+iw+k$ تخيليًّا بحتًا، حيث $k$ عدد حقيقي، فإنّ قيمة $k$ هي:",
  [O('-3', -3), O('3', 3), O('-5', -5), O('5', 5)],
  r"$iw=i(2+i)=2i+i^2=-1+2i$ ، و $z+iw=(4-1)+(-3+2)i=3-i$" "\n"
  r"$z+iw+k=(3+k)-i$ تخيلي بحت عندما $3+k=0 \Rightarrow k=-3$",
  truth=lambda: solve(re(expand(Z40+I*W40+K40)), K40)[0], tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=4-3i$ ، $w=2+i$", 21, 22)),
# [12F] 2026 #20-21: shared stem z = 4 - 3i, w = 2 + i; this item asks i z conj(w), a product with a conjugate, then times i (a new form: published
# products zw, z conj(w), conj(z) w, izw, conj(z) conj(w); f37q22 asks w^3); options = i^2 = -1 vs +1 in z conj(w) (the imaginary part 11)
# x w conjugated or not (zw = 11 - 2i: the real part 2)
Q('f40q22', U4[2], 'medium',
  r"ناتج $iz\bar{w}$ هو:",
  [O('10+5i', 10+5*I), O('10+11i', 10+11*I), O('2+11i', 2+11*I), O('2+5i', 2+5*I)],
  r"$\bar w=2-i$ ، $z\bar w=(4-3i)(2-i)=8-4i-6i+3i^2=5-10i$" "\n"
  r"$iz\bar w=i(5-10i)=5i-10i^2=10+5i$",
  truth=expand(I*Z40*conjugate(W40)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [bg4.2-3] BOOK gap (not in papers 1-30): substitute a pure imaginary root into a cubic to find an unknown coefficient: 3i is a root of
# az^3 + z^2 + 45z + 9 = 0 -> (-27a + 135) i = 0 (the real part -9 + 9 vanishes too) -> a = 5; book S1 p. 192 unit test 3 (2i, az^3 + 5z^2 + 8z
# + 20 -> a = 2); template 2025s #24 (a complex root given -> an unknown coefficient, integer options); options = i^3 = -i vs +i x (3i)^3 = -27i vs -9i (15)
Q('f40q23', U4[2], 'medium',
  r"إذا كان العدد $3i$ أحد جذور المعادلة: $az^{3}+z^{2}+45z+9=0$ ، حيث $a$ عدد حقيقي، فإنّ قيمة $a$ هي:",
  [O('5', 5), O('-5', -5), O('15', 15), O('-15', -15)],
  r"$(3i)^2=-9$ ، $(3i)^3=27i^3=-27i$" "\n"
  r"$a(-27i)-9+135i+9=0 \Rightarrow (135-27a)i=0 \Rightarrow a=5$",
  truth=lambda: solve(expand(A40Q23*(3*I)**3+(3*I)**2+45*(3*I)+9), A40Q23)[0], tag='التعويض بجذر تخيلي لإيجاد معامل'),
# [12i] 2025s #19: (a + bi)/(ki), division by a pure imaginary number, here a NEGATIVE denominator -5i and a numerator in the 2nd quadrant,
# (-15 + 20i)/(-5i) = -4 - 3i (f12q23: (6 + 9i)/(3i); f24q23: (-8 - 12i)/(4i); published denominators 3i, -2i, i, 2i); options = sign of the real
# part x sign of the imaginary part (20i^2 = +20 in the numerator; -5i^2 = -5 in the denominator; both)
Q('f40q24', U4[2], 'easy',
  F(r"ناتج $«0»$ بالصورة القياسية هو:", (r'\frac{-15+20i}{-5i}', (-15+20*I)/(-5*I))),
  [O('-4-3i', -4-3*I), O('4-3i', 4-3*I), O('4+3i', 4+3*I), O('-4+3i', -4+3*I)],
  r"نضرب البسط والمقام في $i$: $\dfrac{(-15+20i)\,i}{-5i\cdot i}=\dfrac{-15i+20i^2}{-5i^2}=\dfrac{-20-15i}{5}$" "\n"
  r"$-4-3i$",
  truth=expand((-15+20*I)/(-5*I)), tag='قسمة عدد مركب على عدد تخيلي'),
# [bg4.3-2] BOOK gap (not in papers 1-30): the intersection of two perpendicular bisectors, the number at equal distances from 0, -6 and 4i:
# |z + 6| = |z| (the line x = -3) and |z - 4i| = |z| (the line y = 2) -> -3 + 2i; book S1 p. 190 ex. 23; template 2023 #25 (a locus written
# with |z - z1| = |z - z2|; published: f25q25 two bisectors bound a region, the corner not asked); options = centre sign (|z + 6| read as the
# point 6: 3 + 2i) x halved or not (the points themselves: -6 + 4i)
Q('f40q25', U4[3], 'medium',
  r"العدد المركّب $z$ الذي يُحقّق المعادلتين: $|z+6|=|z|$ و $|z-4i|=|z|$ معًا هو:",
  [O('-3+2i', -3+2*I), O('3+2i', 3+2*I), O('-6+4i', -6+4*I), O('6+4i', 6+4*I)],
  r"$|z+6|=|z|$: المنصّف العمودي للقطعة الواصلة بين $-6$ و $0$ ، أي المستقيم $x=-3$" "\n"
  r"$|z-4i|=|z|$: المنصّف العمودي للقطعة الواصلة بين $4i$ و $0$ ، أي المستقيم $y=2$ ، فيتقاطعان عند $z=-3+2i$",
  truth=lambda: (lambda s_: s_[X]+I*s_[Y])(solve([(X+6)**2-X**2, (Y-4)**2-Y**2], [X, Y], dict=True)[0]), tag='تقاطع محلين هندسيين'),
]
