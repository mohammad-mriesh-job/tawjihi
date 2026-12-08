"""Full-year mock paper 36, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with
its [code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that
papers 1-30 do not ask (BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 36, part a1)
A36, B36, K36, TH36 = symbols('a b k theta')
F36Q1 = A36*x**3 + B36*x**2 - 6*x - 8              # f36q1: (x - 2) a factor, remainder 10 on (x + 3) -> a = 1, b = 3
F36Q2 = x**4 + K36*x**3 - 2*x**2 - 6*x + 12        # f36q2: (x + 2) a factor -> k = 4
Z36, W36 = 2 + 4*I, 3 + I                          # f36q21-22: the shared z, w


def fam36(fam, lo=-4*math.pi, hi=4*math.pi):
    """f36q7: the angles of the families base + k*period (k integer) inside [lo, hi), as rounded floats."""
    bases, period = fam
    out = set()
    for b_ in bases:
        for k_ in range(-12, 13):
            v_ = float(b_ + k_*period)
            if lo - 1e-9 <= v_ < hi - 1e-9:
                out.add(round(v_, 6))
    return out


def sols36_7():
    return {round(float(r_), 6) for r_ in sols(2*sin(x) - sqrt(3), -4*pi, 4*pi)}


def fig36_5(fig, ax):
    """f36q5: a rectangular window inside a semicircular arch (diameter 6 m), theta at the centre O."""
    import numpy as np
    ax.set_aspect('equal'); ax.axis('off')
    r_, th = 3.0, math.radians(38)
    ts = np.linspace(0, math.pi, 200)
    cx, cy = r_*math.cos(th), r_*math.sin(th)
    ax.fill([-cx, cx, cx, -cx], [0, 0, cy, cy], color='#9cc3ef', alpha=0.8)
    ax.plot([-cx, cx, cx, -cx, -cx], [0, 0, cy, cy, 0], color='#1f5fbf', lw=1.6)
    ax.plot(r_*np.cos(ts), r_*np.sin(ts), color='#333333', lw=1.6)
    ax.plot([-r_, r_], [0, 0], color='#333333', lw=1.6)
    ax.plot([0, cx], [0, cy], color='#d04a1a', lw=1.4)
    arc = np.linspace(0, th, 40)
    ax.plot(0.75*np.cos(arc), 0.75*np.sin(arc), color='#d04a1a', lw=1.2)
    ax.text(0.9*math.cos(th/2), 0.9*math.sin(th/2) - 0.12, r'$\theta$', fontsize=12, color='#d04a1a')
    ax.plot(0, 0, 'o', color='#333333', ms=3)
    ax.text(-0.12, -0.42, '$O$', fontsize=11)
    ax.annotate('', xy=(-r_, -0.85), xytext=(r_, -0.85), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
    ax.plot([-r_, -r_], [-1.0, -0.1], color='#888888', lw=0.8); ax.plot([r_, r_], [-1.0, -0.1], color='#888888', lw=0.8)
    ax.text(-0.5, -1.4, r'$6\ \mathrm{m}$', fontsize=11)
    ax.set_xlim(-3.5, 3.5); ax.set_ylim(-1.6, 3.3)


A36_1 = [
# ---------------- unit 1
# [bg1.1-12] BOOK gap (not in papers 1-30): a factor and a remainder -> two constants by a GENUINE 2 x 2 system; book S1 p. 22 ex 20-22
# (f(x) = ax^3 + bx^2 - 9x - 9); template 2026 #3 (remainder -> constant, integer options): (x - 2) is a factor of ax^3 + bx^2 - 6x - 8 and the
# remainder on (x + 3) is 10 -> 2a + b = 5, b = 3a -> a + b = 4 (published: f2q2 and f27q2 are built so that one condition gives a constant or
# a + b at once; here neither divisor is x -+ 1); options = zero of the factor (f(-2) = 0: -4) x zero of the divisor (f(3) = 10: 6), both: 2
Q('f36q1', U1[1], 'medium',
  F(r"إذا كان $(x-2)$ عاملًا من عوامل الاقتران: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x+3)$ يساوي $10$ ، فإنّ قيمة $a+b$ هي:",
    (r'ax^{3}+bx^{2}-6x-8', F36Q1)),
  [O('4', 4), O('-4', -4), O('6', 6), O('2', 2)],
  r"$f(2)=8a+4b-12-8=0 \Rightarrow 2a+b=5$ ، و $f(-3)=-27a+9b+18-8=10 \Rightarrow -27a+9b=0 \Rightarrow b=3a$" "\n"
  r"$2a+3a=5 \Rightarrow a=1$ ، $b=3$ ، و $a+b=4$",
  truth=lambda: (lambda s_: s_[A36]+s_[B36])(solve([F36Q1.subs(x, 2), F36Q1.subs(x, -3)-10], [A36, B36], dict=True)[0]),
  tag='نظرية الباقي والعوامل معًا'),
# [d1] E (expected: factor theorem -> a constant), template 2026 #3: (x + 2) is a factor of a QUARTIC with the unknown in the x^3 term,
# x^4 + kx^3 - 2x^2 - 6x + 12 -> k = 4, the odd power (-2)^3 = -8 carries the sign (f10q2: a cubic with the unknown in the x term and the factor
# (x - 3); published: (x + 2) with the coefficient of x^2 of a cubic, u1e9q6); options = zero sign (f(2) = 8 + 8k: -1) x sign slip when moving
# the constant (8k = -32)
Q('f36q2', U1[1], 'easy',
  F(r"إذا كان $(x+2)$ أحد عوامل الاقتران: $f(x)=«0»$ ، فإنّ قيمة الثابت $k$ هي:", (r'x^{4}+kx^{3}-2x^{2}-6x+12', F36Q2)),
  [O('4', 4), O('-4', -4), O('-1', -1), O('1', 1)],
  r"$(x+2)$ عامل، إذن $f(-2)=0$: $16-8k-8+12+12=0$" "\n"
  r"$32-8k=0 \Rightarrow k=4$",
  truth=lambda: solve(rem(F36Q2, -2), K36)[0], tag='نظرية العوامل وإيجاد ثابت'),
# [bg1.2-1] BOOK gap (not in papers 1-30): the unknown sits in a DENOMINATOR factor of the identity, (x + 11)/(x^2 + x - 3k) = 2/(x - 3) - 1/(x + k)
# -> k; book S1 p. 35 test MCQ 3 (options small integers); template 2026 #2 (partial fractions): (x - 3)(x + k) = x^2 + (k - 3)x - 3k, so k - 3 = 1,
# and the numerator 2(x + k) - (x - 3) = x + 2k + 3 = x + 11 checks it (published unknowns: numerators only, f1q3, f26q3; f13q3 symbolic, nothing
# solved for); options = small integers: the middle coefficient taken as k + 3 (-2), the minus not distributed in the numerator (x + 2k - 3: 7),
# k read as the zero of the factor (x + k) (-4)
Q('f36q3', U1[2], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ قيمة الثابت $k$ هي:",
    (r'\frac{x+11}{x^{2}+x-3k}', (x+11)/(x**2+x-3*K36)), (r'\frac{2}{x-3}-\frac{1}{x+k}', 2/(x-3)-1/(x+K36))),
  [O('4', 4), O('-2', -2), O('7', 7), O('-4', -4)],
  r"$(x-3)(x+k)=x^2+(k-3)x-3k$ ، وبالمقارنة مع المقام $x^2+x-3k$: $k-3=1 \Rightarrow k=4$" "\n"
  r"تحقّق من البسط: $2(x+4)-(x-3)=x+11$ ✔",
  truth=lambda: [s_ for s_ in solve(Poly(expand((x+11)*(x-3)*(x+K36)-(2*(x+K36)-(x-3))*(x**2+x-3*K36)), x).all_coeffs(), K36, dict=True)][0][K36],
  tag='إيجاد ثوابت في التجزئة'),
# ---------------- unit 2
# [i2] 2026 #6: which is equivalent (cos x + sin x tan x = sec x); earlier uses: f1q4 (cos x/(1 - sin^2 x)), f8q4 (sec^2 x/tan x - tan x), f9q4
# ((csc x - sin x)/cos^2 x), f14q4 (sin x cos x (1 + cot^2 x)), f27q4 (cos x/(1 + sin x) + tan x); here a PRODUCT OF TWO RECIPROCALS minus a
# quotient, csc x sec x - cot x: reciprocal and quotient identities, the common denominator sin x cos x, Pythagorean 1 - cos^2 x = sin^2 x, cancel
# -> tan x (an answer no earlier use has: sec, cot, csc, cot, sec); options = sign (the subtraction reversed, cos^2 x - 1 read as sin^2 x: -tan x)
# x the fraction inverted when cancelling (cot x)
Q('f36q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\csc x\sec x-\cot x', csc(x)*sec(x)-cot(x))),
  [O(r'\tan x', tan(x)), O(r'-\tan x', -tan(x)), O(r'\cot x', cot(x)), O(r'-\cot x', -cot(x))],
  r"$\csc x\sec x-\cot x=\dfrac{1}{\sin x\cos x}-\dfrac{\cos x}{\sin x}=\dfrac{1-\cos^2x}{\sin x\cos x}$" "\n"
  r"$\dfrac{\sin^2x}{\sin x\cos x}=\dfrac{\sin x}{\cos x}=\tan x$",
  truth=csc(x)*sec(x)-cot(x), tag='المتطابقات الأساسية'),
# [bg2.2-6] BOOK gap (not in papers 1-30): an AREA AS A FUNCTION OF theta by the double angle, a rectangle in a semicircle, A = r^2 sin 2theta;
# book S1 p. 60 ex 37-38; template 2026 #18 (an applied figure, units in the options): a window in a semicircular arch whose DIAMETER 6 m is given,
# half width 3 cos theta, height 3 sin theta -> 18 sin theta cos theta = 9 sin 2theta m^2 (published: f19q5, a numeric area of an isosceles
# triangle only); options = the diameter taken as the radius (36) x the half width taken as the width (9/2), both: 18
Q('f36q5', U2[2], 'medium',
  r"نافذة زجاجية على شكل مستطيل رُكّبت داخل قوس على شكل نصف دائرة طول قطرها $6\ \text{m}$ ، كما في الشكل الآتي. إذا كانت $\theta$ هي الزاوية "
  r"بين قطر نصف الدائرة ونصف القطر الواصل إلى أحد رأسَي النافذة العلويَّين، فإنّ مساحة النافذة بدلالة $\theta$ هي:",
  [O(r'9\sin 2\theta', 9*sin(2*TH36), units='m^2'), O(r'36\sin 2\theta', 36*sin(2*TH36), units='m^2'),
   O(r'\frac{9}{2}\sin 2\theta', R(9, 2)*sin(2*TH36), units='m^2'), O(r'18\sin 2\theta', 18*sin(2*TH36), units='m^2')],
  r"نصف القطر $3\ \text{m}$ ، فنصف عرض النافذة $3\cos\theta$ وعرضها $6\cos\theta$ ، وارتفاعها $3\sin\theta$" "\n"
  r"المساحة: $(6\cos\theta)(3\sin\theta)=9(2\sin\theta\cos\theta)=9\sin2\theta\ \text{m}^2$",
  truth=(2*3*cos(TH36))*(3*sin(TH36)), figure=figure('f36q5', fig36_5, 3.6, 2.6),
  tag='مساحة بدلالة الزاوية بضعف الزاوية'),
# [bg2.2-11] BOOK gap (not in papers 1-30): a COMPRESSED double angle whose doubled angle is NOT special, then the difference formula:
# 4 sin 7.5 cos 7.5 = 2 sin 15 = (sqrt6 - sqrt2)/2; book S1 p. 74 test q11 (3 cos 37.5 sin 37.5); template 2026 #5 (an exact value, surd options):
# published compressed forms all have a special doubled angle (f3q6: tan 2a with 2a = 3pi/4; f27q5: 2cos^2 a - 1 with 2a = 11pi/6); options =
# 4 sin a cos a = 2 sin 2a or 4 sin 2a (the 2 of the identity not taken out: sqrt6 - sqrt2) x sin(45 - 30) with minus or plus (sqrt6 + sqrt2, the
# value of sin 75)
Q('f36q6', U2[2], 'medium',
  r"قيمة المقدار: $4\sin7.5^\circ\cos7.5^\circ$ هي:",
  [O(r'\frac{\sqrt{6}-\sqrt{2}}{2}', (sqrt(6)-sqrt(2))/2), O(r'\sqrt{6}-\sqrt{2}', sqrt(6)-sqrt(2)),
   O(r'\frac{\sqrt{6}+\sqrt{2}}{2}', (sqrt(6)+sqrt(2))/2), O(r'\sqrt{6}+\sqrt{2}', sqrt(6)+sqrt(2))],
  r"$4\sin7.5^\circ\cos7.5^\circ=2(2\sin7.5^\circ\cos7.5^\circ)=2\sin15^\circ$" "\n"
  r"$\sin15^\circ=\sin(45^\circ-30^\circ)=\frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2}-\frac{\sqrt2}{2}\cdot\frac12=\frac{\sqrt6-\sqrt2}{4}$ ، فالقيمة $\frac{\sqrt6-\sqrt2}{2}$",
  truth=4*sin(pi/24)*cos(pi/24), tag='قيم دقيقة بمتطابقات ضعف الزاوية'),
# [bg2.3-4] BOOK gap (not in papers 1-30): the GENERAL SOLUTION as the answer, «جميع حلول المعادلة»: 2 sin x - sqrt3 = 0 -> x = pi/3 + 2k pi or
# x = 2pi/3 + 2k pi; book S1 pp. 61-66 Ex 1-3, p. 72 ex 1-9; template 2026 #7 (the solutions of an equation, a 2 x 2 grid of the two likeliest
# slips; published: the general solution only behind «أيُّ الآتية ليس حلًّا», f8q8 2cos x - 1 = 0, f17q8 sqrt3 sec x + 2 = 0, f23q7 tan x + 1 = 0);
# options = the reference angle pi/3 or pi/6 (sin pi/6 = 1/2) x the second family in the 2nd quadrant (pi - alpha) or in the 4th (2pi - alpha, the
# cos rule)
IndexQ('f36q7', U2[3], 'easy',
  F(r"جميع حلول المعادلة: $«0»=0$ هي (حيث $k$ عدد صحيح):", (r'2\sin x-\sqrt{3}', 2*sin(x)-sqrt(3))),
  [T(r'$x=\frac{\pi}{3}+2k\pi$ أو $x=\frac{2\pi}{3}+2k\pi$', ((P/3, 2*P/3), 2*P)),
   T(r'$x=\frac{\pi}{6}+2k\pi$ أو $x=\frac{5\pi}{6}+2k\pi$', ((P/6, 5*P/6), 2*P)),
   T(r'$x=\frac{\pi}{3}+2k\pi$ أو $x=\frac{5\pi}{3}+2k\pi$', ((P/3, 5*P/3), 2*P)),
   T(r'$x=\frac{\pi}{6}+2k\pi$ أو $x=\frac{11\pi}{6}+2k\pi$', ((P/6, 11*P/6), 2*P))],
  r"$\sin x=\frac{\sqrt3}{2}$ ، وزاوية الإسناد $\frac{\pi}{3}$ ، والجيب موجب في الربعين الأول والثاني: $x=\frac{\pi}{3}$ أو $x=\pi-\frac{\pi}{3}=\frac{2\pi}{3}$" "\n"
  r"دورة الجيب $2\pi$: $x=\frac{\pi}{3}+2k\pi$ أو $x=\frac{2\pi}{3}+2k\pi$",
  truth=lambda vals: only(vals, lambda fam: fam36(fam) == sols36_7()), tag='الحل العام للمعادلة المثلثية'),
# [bg2.3-8] BOOK gap (not in papers 1-30): a quadratic in tan^2 x with FOUR roots, tan^4 x - 5tan^2 x + 4 = 0 -> tan x = +-1, +-2, each twice in
# [0, 2pi): 8 solutions; book S1 p. 72 ex 13 (tan^4 x - 13tan^2 x + 36 = 0); template 2026 #7 (a quadratic in one ratio) asked as the number of
# solutions (f1q8: sin x cos x = 0 in [0, 2pi]; published quadratics: two values of one ratio); options = small even numbers: the negative
# roots lost (4), the +- kept for one value only (6), one angle for each positive value (2)
Q('f36q8', U2[3], 'medium',
  F(r"عدد حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هو:", (r'\tan^{4}x-5\tan^{2}x+4', tan(x)**4-5*tan(x)**2+4)),
  [O('8', 8), O('4', 4), O('6', 6), O('2', 2)],
  r"$(\tan^2x-1)(\tan^2x-4)=0 \Rightarrow \tan x=\pm1$ أو $\tan x=\pm2$" "\n"
  r"لكل قيمة من القيم الأربع حلّان في $[0,2\pi)$ لأنّ دورة الظل $\pi$ ، فعدد الحلول $4\times2=8$",
  truth=lambda: len(sols(tan(x)**4-5*tan(x)**2+4, 0, 2*pi)), tag='عدد حلول معادلة تربيعية في نسبة مثلثية'),
# ---------------- unit 4
# [11n2] 2026r #18: trig form of k i (a + bi), expand first; here 2i(3 - sqrt3 i) = 2sqrt3 + 6i in the FIRST quadrant with the reference angle
# pi/3 and a surd modulus 4sqrt3 (published: 5i(-1 + i) 3rd quadrant, -2i(sqrt3 + i) 4th; f10q21: 2i(-sqrt3 + i) 3rd; f14q20: 3i(1 + sqrt3 i) 2nd;
# f23q20: 2i(-1 - sqrt3 i) 4th); options = the i^2 = +1 slip (-2sqrt3 + 6i, 2nd quadrant: 2pi/3) x the ratio inverted (tan theta = 2sqrt3/6:
# pi/6), both: 5pi/6
Q('f36q19', U4[1], 'medium',
  r"الصورة المثلثية للعدد المركّب $z=2i(3-\sqrt{3}\,i)$ هي:",
  [O(trig(r'4\sqrt{3}', r'\frac{\pi}{3}'), 4*sqrt(3)*(cos(P/3)+I*sin(P/3))), O(trig(r'4\sqrt{3}', r'\frac{2\pi}{3}'), 4*sqrt(3)*(cos(2*P/3)+I*sin(2*P/3))),
   O(trig(r'4\sqrt{3}', r'\frac{\pi}{6}'), 4*sqrt(3)*(cos(P/6)+I*sin(P/6))), O(trig(r'4\sqrt{3}', r'\frac{5\pi}{6}'), 4*sqrt(3)*(cos(5*P/6)+I*sin(5*P/6)))],
  r"$z=6i-2\sqrt3\,i^2=2\sqrt3+6i$ (الربع الأول) ، و $|z|=\sqrt{12+36}=\sqrt{48}=4\sqrt3$" "\n"
  r"$\tan\theta=\dfrac{6}{2\sqrt3}=\sqrt3 \Rightarrow \theta=\dfrac{\pi}{3}$",
  truth=expand(2*I*(3-sqrt(3)*I)), tag='كتابة العدد بالصورة المثلثية', lead=NOTE_I(19, 25)),
# [11e] 2024s #21: z with |z| and an Arg interval -> the constant; here the interval is the RIGHT half-plane, -pi/2 < Arg(z) < pi/2 (two
# quadrants), which fixes the sign of the REAL part: z = k - 7i, |z| = 25 -> k = 24 (published: one quadrant each, II, III, IV; f5q19: the 2nd
# quadrant; f19q19: the lower half-plane for the imaginary part; f26q20: the unknown real part in the 3rd quadrant); options = sign (the interval
# read as the left half-plane: -24) x magnitude (sqrt(25 - 7) = 3sqrt2, the moduli subtracted without squaring)
Q('f36q20', U4[1], 'easy',
  r"إذا كان: $z=k-7i$ ، حيث $k$ عدد حقيقي، وكان: $|z|=25$ ، و $-\frac{\pi}{2}<\text{Arg}(z)<\frac{\pi}{2}$ ، فإنّ قيمة $k$ هي:",
  [O('24', 24), O('-24', -24), O(r'3\sqrt{2}', 3*sqrt(2)), O(r'-3\sqrt{2}', -3*sqrt(2))],
  r"$|z|=\sqrt{k^2+49}=25 \Rightarrow k^2=625-49=576 \Rightarrow k=\pm24$" "\n"
  r"$-\frac{\pi}{2}<\text{Arg}(z)<\frac{\pi}{2}$: العدد يمين المحور التخيلي، فجزؤه الحقيقي موجب: $k=24$",
  truth=lambda: [r_ for r_ in solve(X**2+49-625, X) if -pi/2 < arg(r_-7*I) < pi/2][0], tag='إيجاد ثابت بمعلومية المقياس'),
# [12F] 2026 #20-21: shared stem z = 2 + 4i, w = 3 + i; this item asks |z - w|, the modulus of a DIFFERENCE (the distance between the two points;
# a new form: published moduli |z1 z2|, |z/w|, and |w| inside iz + |w|); options = the root kept or forgotten (10) x the minus distributed on i or
# not (-1 + 5i: sqrt26), both: 26
Q('f36q21', U4[2], 'easy',
  r"قيمة $|z-w|$ هي:",
  [O(r'\sqrt{10}', sqrt(10)), O('10', 10), O(r'\sqrt{26}', sqrt(26)), O('26', 26)],
  r"$z-w=(2-3)+(4-1)i=-1+3i$" "\n" r"$|z-w|=\sqrt{(-1)^2+3^2}=\sqrt{10}$",
  truth=Abs(Z36-W36), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=2+4i$ ، $w=3+i$", 21, 22)),
# [12F] 2026 #20-21: shared stem z = 2 + 4i, w = 3 + i (second item, the 2026r #21 type z/w); this item asks (z + w)/(z - w), the quotient of
# the SUM by the DIFFERENCE (a new form: published quotients z/w, w/z, (z - w)/i, (z + w)/(2i), (conj z + w)/(1 + i), 1/z + 1/w); options = real
# part (i^2 = -1 vs +1 in the numerator) x the numerator multiplied by z - w itself instead of its conjugate, as the model's grid
Q('f36q22', U4[2], 'medium',
  r"ناتج $\dfrac{z+w}{z-w}$ بالصورة القياسية هو:",
  [O('1-2i', 1-2*I), O('-2-2i', -2-2*I), O('-2+i', -2+I), O('1+i', 1+I)],
  r"$z+w=5+5i$ ، $z-w=-1+3i$" "\n"
  r"$\dfrac{5+5i}{-1+3i}\cdot\dfrac{-1-3i}{-1-3i}=\dfrac{-5-15i-5i-15i^2}{1+9}=\dfrac{10-20i}{10}=1-2i$",
  truth=expand((Z36+W36)*conjugate(Z36-W36))/expand((Z36-W36)*conjugate(Z36-W36)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12h] 2025 #24: |z1/z2| = k -> +-p; here the unknown number is in the DENOMINATOR, |z2/z1| = 2 with z1 = 5 + pi, z2 = 24 - 10i, so
# |z1| = |z2|/2 = 13 (published: 12 + pi over 3 - 4i, ratio 4; f15q23: 10 + pi over 12 - 5i, ratio 2; f23q23: p - 6i over 1 + sqrt3 i: the unknown
# always in the numerator); options = +- pairs as the model: |z1| = 13 itself, the root of a sum taken as a sum (5 + p = 13: 8), the real part 5
# put for p
Q('f36q23', U4[2], 'medium',
  r"إذا كان: $z_1=5+pi$ ، و $z_2=24-10i$ ، حيث $p$ عدد حقيقي، وكان: $\left|\dfrac{z_2}{z_1}\right|=2$ ، فإنّ القيمتين المُمكنتين للثابت $p$ هما:",
  [O(r'\pm12', S_(12, -12), 'set'), O(r'\pm13', S_(13, -13), 'set'), O(r'\pm8', S_(8, -8), 'set'), O(r'\pm5', S_(5, -5), 'set')],
  r"$|z_2|=\sqrt{576+100}=26$ ، و $\dfrac{|z_2|}{|z_1|}=2 \Rightarrow |z_1|=13$" "\n"
  r"$25+p^2=169 \Rightarrow p^2=144 \Rightarrow p=\pm12$",
  truth=lambda: FiniteSet(*solve(Abs(24-10*I)/sqrt(25+X**2)-2, X)), tag='إيجاد ثابت بمعلومية المقياس'),
# [12d] 2024s #24: (a - bi)^3 in standard form, here (4 - i)^3, a base of modulus sqrt17 squared first (published: (3 - i)^3, (1 + 2i)^3,
# (2 - i)^3; f6q24: (3 - 2i)^3; f21q23: (-2 + i)^3 by the binomial route: the moduli sqrt5, sqrt10, sqrt13 only); options = 2 x 2 of i^2 = +1
# slips: in the squaring (17 - 8i: 60 - 49i) x in the second product (68 - 47i), both (76 - 49i)
Q('f36q24', U4[2], 'medium',
  r"ناتج $(4-i)^{3}$ بالصورة القياسية هو:",
  [O('52-47i', 52-47*I), O('60-49i', 60-49*I), O('68-47i', 68-47*I), O('76-49i', 76-49*I)],
  r"$(4-i)^2=16-8i+i^2=15-8i$" "\n" r"$(4-i)^3=(15-8i)(4-i)=60-15i-32i+8i^2=52-47i$",
  truth=expand((4-I)**3), tag='قوى العدد المركب'),
# [bg4.3-5] BOOK gap (not in papers 1-30): the ray Arg(z - z0) = theta excludes its VERTEX and its BACKWARD extension: which number lies on
# Arg(z - 2 + 3i) = 3pi/4; book S1 p. 183 «أتعلّم» (theta0 +- pi), p. 184 (the open circle at the vertex), p. 191 ex 36 (vertex, open or closed,
# sign of the angle); template 2026r #23 (a single ray) with 2023 #25's «which number lies on the locus» (unit bank u4e10q12: Arg(z + 1 - i) = pi/4
# with a vertex-sign option; published 13g: the equation of a ray read from a figure, f3q25, f28q25); three options lie on the LINE through the
# vertex; options = the vertex 2 - 3i (Arg 0 undefined), the backward extension 3 - 4i (Arg -pi/4), the sign of the angle 1 - 4i (Arg -3pi/4)
IndexQ('f36q25', U4[3], 'easy',
  r"أيُّ الأعداد المركّبة الآتية يقع على المحل الهندسي: $\text{Arg}(z-2+3i)=\frac{3\pi}{4}$ ؟",
  [O('1-2i', 1-2*I), O('2-3i', 2-3*I), O('3-4i', 3-4*I), O('1-4i', 1-4*I)],
  r"المحل شعاع يبدأ من النقطة $(2,-3)$ ، دون رأسه، ويصنع الزاوية $\frac{3\pi}{4}$ مع الاتجاه الموجب للمحور الحقيقي" "\n"
  r"العدد $1-2i$: $z-2+3i=-1+i$ في الربع الثاني، وسعته $\frac{3\pi}{4}$",
  truth=lambda vals: only(vals, lambda v_: expand(v_-2+3*I) != 0 and simplify(arg(expand(v_-2+3*I))-3*pi/4) == 0),
  tag='المحل الهندسي: الشعاع'),
]
