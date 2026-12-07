"""Full-year mock paper 23, items 1-8 and 19-25 (units 1, 2, 4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
import math
import numpy as np
from sympy import Abs, FiniteSet, atan2, asin
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F23Q1 = x**3 - 5*x**2 - 12*x + 36               # f23q1: x^3 - 12x = 5x^2 - 36 in general form, the root 2 given
F23Q3 = (2*x**2 + x - 5)/(x**2 - 1)             # f23q3: improper fraction, equal degrees
C23_25, V23_25 = -1 + 1j, -1 - 1j                # f23q25: centre of the disc |z + 1 - i| <= 3, vertex of the wedge
R23_25 = both(disk(C23_25, 3), sector(V23_25, math.pi/4, math.pi/2, hi_open=True))
PR23_25 = [('arc', C23_25, 3, False, (0.0, 2*math.pi)), ('seg', V23_25, V23_25 + 5.5*complex(math.cos(math.pi/4), math.sin(math.pi/4)), False),
           ('seg', V23_25, V23_25 + 5.5j, True), ('open', V23_25)]


def eqrem23(f_):
    """f23q2: True when the remainders of f on (x - 2) and on (x + 2) are equal, i.e. f(2) = f(-2)."""
    return simplify(rem(f_, 2) - rem(f_, -2)) == 0


A23_1 = [
# ---------------- unit 1
# [a3] E (expected; WB u1-l1 #9), template 2026 #1: one root given -> the PRODUCT of the other two roots (use 2; use 1, f9q1, asked the sum with
# x^3 - 6x^2 = x - 30; published: the product with x^3 + 6 = 2x^2 + 5x); here a positive given root and the arrangement x^3 - 12x = 5x^2 - 36 (the cube
# and the x term on the left), quotient x^2 - 3x - 18 = (x - 6)(x + 3), roots of opposite signs; options = sign of the product (the quotient's constant
# -18 read as +18) x the given root multiplied in (-36 = the product of all three roots)
Q('f23q1', U1[1], 'medium',
  F(r"إذا كان $x=2$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ حاصل ضرب الحلَّين الآخرين لها هو:", (r'x^{3}-12x', x**3-12*x), (r'5x^{2}-36', 5*x**2-36)),
  [O('-18', -18), O('18', 18), O('-36', -36), O('36', 36)],
  r"نكتب المعادلة بالصورة العامة: $x^3-5x^2-12x+36=0$ ، ونقسم قسمة تركيبية على الصفر $2$: $1,\ -5,\ -12,\ 36 \to 1,\ -3,\ -18$ والباقي $0$" "\n"
  r"$x^2-3x-18=0 \Rightarrow (x-6)(x+3)=0 \Rightarrow x=6,\ x=-3$ ، وحاصل ضربهما $6\times(-3)=-18$",
  truth=lambda: Mul(*other_roots(F23Q1, 2)), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [n23-2] NEW (not in papers 1-20): which polynomial has equal remainders on (x - 2) and (x + 2); source: the remainder theorem with the even/odd powers
# (f(2) - f(-2) = twice the odd-power part at 2); template 2026 #3 (equal remainders on (x - a) and (x + b)) as «أيُّ الآتية»; options = 2 x 2 grid of the
# parity of the two powers: x^4 - 3x^2 + 5 (both even: equal), x^4 - 3x^3 + 5, x^3 - 3x^2 + 5, x^3 - 3x + 5 (an odd power: the remainders differ)
IndexQ('f23q2', U1[1], 'medium',
  r"أيُّ الاقترانات الآتية يكون باقي قسمته على $(x-2)$ مساويًا لباقي قسمته على $(x+2)$ ؟",
  [O(r'f(x)=x^{4}-3x^{2}+5', x**4-3*x**2+5, 'eq'), O(r'f(x)=x^{4}-3x^{3}+5', x**4-3*x**3+5, 'eq'),
   O(r'f(x)=x^{3}-3x^{2}+5', x**3-3*x**2+5, 'eq'), O(r'f(x)=x^{3}-3x+5', x**3-3*x+5, 'eq')],
  r"الباقيان $f(2)$ و $f(-2)$" "\n"
  r"$f(x)=x^4-3x^2+5$: $f(2)=16-12+5=9$ ، $f(-2)=16-12+5=9$ ، فالباقيان متساويان (القوى كلها زوجية)",
  truth=lambda vals: only(vals, eqrem23), tag='نظرية الباقي: تساوي باقيين'),
# [p12] E (expected; WB u1-l2 #14), template 2026 #2: improper, equal degrees -> constant + two fractions, here over the difference of squares x^2 - 1
# (published: (3x^2 - 6)/(x^2 - x - 2), (4x^2 + x + 1)/((2x + 1)(x - 1)), f7q3); options = the remainder after the division (x - 3, or x - 7 when
# -2(-1) is subtracted) x the two constants put over their own factors or swapped
Q('f23q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي: $«0»$ إلى كسور جزئية؟", (r'\frac{2x^{2}+x-5}{x^{2}-1}', F23Q3)),
  [O(r'2-\frac{1}{x-1}+\frac{2}{x+1}', 2-1/(x-1)+2/(x+1)), O(r'2+\frac{2}{x-1}-\frac{1}{x+1}', 2+2/(x-1)-1/(x+1)),
   O(r'2-\frac{3}{x-1}+\frac{4}{x+1}', 2-3/(x-1)+4/(x+1)), O(r'2+\frac{4}{x-1}-\frac{3}{x+1}', 2+4/(x-1)-3/(x+1))],
  r"درجة البسط تساوي درجة المقام، فنقسم أولًا: $2x^2+x-5=2(x^2-1)+(x-3)$" "\n"
  r"$\dfrac{x-3}{(x-1)(x+1)}=\dfrac{A}{x-1}+\dfrac{B}{x+1}$: عند $x=1$: $-2=2A \Rightarrow A=-1$ ، وعند $x=-1$: $-4=-2B \Rightarrow B=2$",
  truth=F23Q3, tag='تجزئة: كسر غير فعلي'),
# ---------------- unit 2
# [i14] E (expected), template 2026 #5: related angles in sin, sin(2 pi - x) - 3 sin(pi + x) -> 2 sin x (published: tan(pi - x) + 3 tan(-x), f7q4;
# cos(pi - x) + 3 cos(-x)); a subtracted term, so a sign slip is doubled; options = the two sign decisions (sin(2 pi - x) taken +sin x x sin(pi + x) taken +sin x)
Q('f23q4', U2[1], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\sin(2\pi-x)-3\sin(\pi+x)', sin(2*pi-x)-3*sin(pi+x))),
  [O(r'2\sin x', 2*sin(x)), O(r'-4\sin x', -4*sin(x)), O(r'4\sin x', 4*sin(x)), O(r'-2\sin x', -2*sin(x))],
  r"$\sin(2\pi-x)=-\sin x$ (الربع الرابع) ، $\sin(\pi+x)=-\sin x$ (الربع الثالث)" "\n"
  r"$-\sin x-3(-\sin x)=-\sin x+3\sin x=2\sin x$",
  truth=sin(2*pi-x)-3*sin(pi+x), tag='المتطابقات: الزوايا المنتسبة والزوجية والفردية'),
# [n23-5] NEW (not in papers 1-10; another form in f20q4): the product sin(x + pi/6) sin(x - pi/6) = sin^2 x - sin^2(pi/6); source: book u2-l1, sum and difference identities
# (sin(A + B) sin(A - B) = sin^2 A - sin^2 B); template 2026 #5 (simplest form with the sum and difference identities); options = sin^2(pi/6) = 1/4 vs
# cos^2(pi/6) = 3/4 subtracted x the difference of squares taken in the right or the reversed order (cos^2 x - 3/4 = -(sin^2 x - 1/4))
Q('f23q5', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\sin\left(x+\frac{\pi}{6}\right)\sin\left(x-\frac{\pi}{6}\right)', sin(x+pi/6)*sin(x-pi/6))),
  [O(r'\sin^{2}x-\frac{1}{4}', sin(x)**2-R(1, 4)), O(r'\sin^{2}x-\frac{3}{4}', sin(x)**2-R(3, 4)),
   O(r'\cos^{2}x-\frac{3}{4}', cos(x)**2-R(3, 4)), O(r'\cos^{2}x-\frac{1}{4}', cos(x)**2-R(1, 4))],
  r"$\left(\frac{\sqrt3}{2}\sin x+\frac12\cos x\right)\left(\frac{\sqrt3}{2}\sin x-\frac12\cos x\right)=\frac34\sin^2x-\frac14\cos^2x$" "\n"
  r"$\frac34\sin^2x-\frac14\left(1-\sin^2x\right)=\sin^2x-\frac14$",
  truth=sin(x+pi/6)*sin(x-pi/6), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [d8] E (expected; WB u2-l2 #7-9: tan 202.5 deg), template 2026 #4: half-angle exact value of a sin in the THIRD quadrant, in degrees, sin 247.5 deg =
# sin(495 deg / 2), whose double angle 495 deg = 135 deg lies in the 2nd quadrant, so the two quadrants give opposite signs (published: sin(7 pi/8),
# cos(5 pi/8), sin 195 deg, tan 112.5 deg); options = list as f9q6: the sign taken from the quadrant of 135 deg, cos 135 deg taken positive (the nested
# surd 2 - sqrt2), the square root forgotten (sin^2 = (2 + sqrt2)/4)
Q('f23q6', U2[2], 'medium',
  r"القيمة الدقيقة لـ $\sin 247.5^\circ$ هي:",
  [O(r'-\frac{\sqrt{2+\sqrt{2}}}{2}', -sqrt(2+sqrt(2))/2), O(r'\frac{\sqrt{2+\sqrt{2}}}{2}', sqrt(2+sqrt(2))/2),
   O(r'-\frac{\sqrt{2-\sqrt{2}}}{2}', -sqrt(2-sqrt(2))/2), O(r'-\frac{2+\sqrt{2}}{4}', -(2+sqrt(2))/4)],
  r"$247.5^\circ=\frac12\times495^\circ$ في الربع الثالث فجيبها سالب، و $\cos495^\circ=\cos135^\circ=-\frac{\sqrt2}{2}$" "\n"
  r"$\sin247.5^\circ=-\sqrt{\dfrac{1-\left(-\frac{\sqrt2}{2}\right)}{2}}=-\sqrt{\dfrac{2+\sqrt2}{4}}=-\dfrac{\sqrt{2+\sqrt2}}{2}$",
  truth=sin(11*pi/8), tag='نصف الزاوية مع تحديد الربع'),
# [e18] E (expected), template 2026 #6: which value is NOT a solution, here of a TANGENT equation, tan x + 1 = 0, whose period is pi (general solution
# x = 3 pi/4 + n pi; use 1, f8q8: 2 cos x - 1 = 0 with period 2 pi; published: sqrt2 sin x + 1 = 0, sqrt3 sec x + 2 = 0; tan x + sqrt3 = 0 is f2q8's);
# options = three angles that ARE solutions, each one a slip would drop (7 pi/4 = 3 pi/4 + pi, out of a period-2pi solution; 11 pi/4 beyond 2 pi;
# -5 pi/4 negative), and the answer 9 pi/4 = pi/4 + 2 pi, the reference angle kept positive (tan = +1)
IndexQ('f23q7', U2[3], 'easy',
  F(r"أيُّ الآتية **ليس** حلًّا للمعادلة: $«0»=0$ ؟", (r'\tan x+1', tan(x)+1)),
  [O(r'\frac{9\pi}{4}', 9*P/4), O(r'\frac{7\pi}{4}', 7*P/4), O(r'\frac{11\pi}{4}', 11*P/4), O(r'-\frac{5\pi}{4}', -5*P/4)],
  r"$\tan x=-1$ ، وزاوية الإسناد $\frac{\pi}{4}$ ، ودورة الظل $\pi$ ، فالحل العام: $x=\frac{3\pi}{4}+n\pi$" "\n"
  r"$\frac{7\pi}{4}=\frac{3\pi}{4}+\pi$ ✔ ، $\frac{11\pi}{4}=\frac{3\pi}{4}+2\pi$ ✔ ، $-\frac{5\pi}{4}=\frac{3\pi}{4}-2\pi$ ✔" "\n"
  r"أما $\frac{9\pi}{4}=\frac{\pi}{4}+2\pi$ فظلّها $1$ ، إذن ليست حلًّا.",
  truth=lambda vals: only(vals, lambda v_: not same(tan(v_)+1, 0)), tag='الحل العام: أيّ القيم ليست حلًّا'),
# [e5] E (expected; WB u2-l3 #5), template 2026 #8: a sin + b cos = 0 with a HALF angle, sin(x/2) + cos(x/2) = 0 -> tan(x/2) = -1 in [0, 4 pi)
# (published multiple angles: 2x, 3x, 4x in short intervals, f1q7, f11q8; the half angle makes the interval longer, not shorter); options = doubled or not
# x sign of tan(x/2) (the angles of tan = +1)
Q('f23q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $[0,\,4\pi)$ هي:", (r'\sin\frac{x}{2}+\cos\frac{x}{2}', sin(x/2)+cos(x/2))),
  [O(st(r'\frac{3\pi}{2}', r'\frac{7\pi}{2}'), S_(3*P/2, 7*P/2), 'set'), O(st(r'\frac{3\pi}{4}', r'\frac{7\pi}{4}'), S_(3*P/4, 7*P/4), 'set'),
   O(st(r'\frac{\pi}{2}', r'\frac{5\pi}{2}'), S_(P/2, 5*P/2), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{5\pi}{4}'), S_(P/4, 5*P/4), 'set')],
  r"نقسم على $\cos\frac{x}{2}\ne0$: $\tan\frac{x}{2}=-1$ ، و $x\in[0,4\pi) \Rightarrow \frac{x}{2}\in[0,2\pi)$" "\n"
  r"$\frac{x}{2}=\frac{3\pi}{4},\ \frac{7\pi}{4} \Rightarrow x=\frac{3\pi}{2},\ \frac{7\pi}{2}$",
  truth=lambda: sols(sin(x/2)+cos(x/2), 0, 4*pi), tag='معادلة بنصف الزاوية'),
# ---------------- unit 4
# [n23-19] NEW (not in papers 1-10; another form in f18q19): the solutions of a real quadratic with a negative discriminant, x^2 + 34 = 6x -> 3 +- 5i; source: book u4-l1 (solving
# quadratics in the complex numbers); template 2026 #23 (the reverse: the equation from a complex root) with the equation not set to zero as 2026 #1;
# options = sign of the real part (6x moved without its sign: x^2 + 6x + 34) x the imaginary part halved or not (10i / 2)
Q('f23q19', U4[1], 'easy',
  r"حلول المعادلة: $x^{2}+34=6x$ هي:",
  [O(st('3+5i', '3-5i'), S_(3+5*I, 3-5*I), 'set'), O(st('-3+5i', '-3-5i'), S_(-3+5*I, -3-5*I), 'set'),
   O(st('3+10i', '3-10i'), S_(3+10*I, 3-10*I), 'set'), O(st('-3+10i', '-3-10i'), S_(-3+10*I, -3-10*I), 'set')],
  r"$x^2-6x+34=0$ ، والمميّز $36-136=-100$ ، و $\sqrt{-100}=10i$" "\n"
  r"$x=\dfrac{6\pm10i}{2}=3\pm5i$",
  truth=lambda: FiniteSet(*solve(x**2+34-6*x, x)), tag='حل معادلة تربيعية في الأعداد المركبة', lead=NOTE_I(19, 25)),
# [11n2] 2026r #18: trig form of k i (a + bi), expand first: 2i(-1 - sqrt3 i) = 2 sqrt3 - 2i, the 4th quadrant (published: 2i(-sqrt3 + i) 3rd, f10q21;
# 3i(1 + sqrt3 i) 2nd, f14q20; 5i(-1 + i), -2i(sqrt3 + i)); options = the i^2 = +1 slip (-2 sqrt3 - 2i, 3rd quadrant) x the reference angle pi/6 vs pi/3
# (tan inverted)
Q('f23q20', U4[1], 'medium',
  r"الصورة المثلثية للعدد المركّب $z=2i(-1-\sqrt{3}\,i)$ هي:",
  [O(trig('4', r'-\frac{\pi}{6}'), 4*(cos(-P/6)+I*sin(-P/6))), O(trig('4', r'-\frac{\pi}{3}'), 4*(cos(-P/3)+I*sin(-P/3))),
   O(trig('4', r'-\frac{5\pi}{6}'), 4*(cos(-5*P/6)+I*sin(-5*P/6))), O(trig('4', r'-\frac{2\pi}{3}'), 4*(cos(-2*P/3)+I*sin(-2*P/3)))],
  r"$z=-2i-2\sqrt3\,i^2=2\sqrt3-2i$ (الربع الرابع) ، و $|z|=\sqrt{12+4}=4$" "\n"
  r"زاوية الإسناد: $\tan\theta=\dfrac{2}{2\sqrt3}=\dfrac{1}{\sqrt3} \Rightarrow \theta=\dfrac{\pi}{6}$ ، $\text{Arg}(z)=-\dfrac{\pi}{6}$",
  truth=expand(2*I*(-1-sqrt(3)*I)), tag='كتابة العدد بالصورة المثلثية'),
# [12F] 2026 #21 (the product zw): first item of the shared stem, (z - i)(w + i), a product of two shifted numbers (a form not used in papers 1-20);
# options = real part (i^2 = -1 vs +1) x the shift i subtracted from z or added (3 + i vs 3 + 3i)
Q('f23q21', U4[2], 'easy',
  r"ناتج $(z-i)(w+i)$ هو:",
  [O('1+7i', 1+7*I), O('5+7i', 5+7*I), O('-3+9i', -3+9*I), O('9+9i', 9+9*I)],
  r"$z-i=3+i$ ، $w+i=1+2i$" "\n" r"$(3+i)(1+2i)=3+6i+i+2i^2=1+7i$",
  truth=expand((3+2*I-I)*(1+I+I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=3+2i$ ، $w=1+i$", 21, 22)),
# [12F] 2026 #21 / 2025s #22 (products with a conjugate): second item of the shared stem, z conj(w) + conj(z) w, a number plus its conjugate, so a real
# number (form not used in papers 1-20); options = real part (i^2 = -1 vs +1: 10 vs 2) x the bar of the second product put on w instead of z (z conj(w)
# counted twice: -2i left over)
Q('f23q22', U4[2], 'medium',
  r"ناتج $z\bar{w}+\bar{z}w$ هو:",
  [O('10', 10), O('2', 2), O('10-2i', 10-2*I), O('2-2i', 2-2*I)],
  r"$z\bar w=(3+2i)(1-i)=3-3i+2i-2i^2=5-i$" "\n" r"$\bar zw=\overline{z\bar w}=5+i$ ، والمجموع $(5-i)+(5+i)=10$",
  truth=expand((3+2*I)*conjugate(1+I)+conjugate(3+2*I)*(1+I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12h] 2025 #24: |z1/z2| = k -> +-p, here the unknown in the REAL part with a minus imaginary part, z1 = p - 6i, and a surd in z2 = 1 + sqrt3 i
# (published: z1 = 10 + pi with 12 - 5i, f15q23; 12 + pi with 3 - 4i); options = +- pairs as the model (|z1| = 10 itself, the root of a sum taken as a sum
# p + 6 = 10, the imaginary part 6 put for p)
Q('f23q23', U4[2], 'medium',
  r"إذا كان: $z_1=p-6i$ ، و $z_2=1+\sqrt{3}\,i$ ، وكان: $\left|\dfrac{z_1}{z_2}\right|=5$ ، فإنّ القيمتين المُمكنتين للثابت $p$ هما:",
  [O(r'\pm 8', S_(8, -8), 'set'), O(r'\pm 10', S_(10, -10), 'set'), O(r'\pm 4', S_(4, -4), 'set'), O(r'\pm 6', S_(6, -6), 'set')],
  r"$|z_2|=\sqrt{1+3}=2$ ، و $\dfrac{|z_1|}{|z_2|}=5 \Rightarrow |z_1|=10$" "\n" r"$p^2+36=100 \Rightarrow p^2=64 \Rightarrow p=\pm8$",
  truth=lambda: FiniteSet(*solve(sqrt(X**2+36)/Abs(1+sqrt(3)*I)-5, X)), tag='إيجاد ثابت بمعلومية المقياس'),
# [n23-24] NEW (not in papers 1-10; another form in f18q24): the multiplicative inverse 1/z of a number given in trig form, 4(cos 2pi/7 + i sin 2pi/7) -> (1/4)(cos(-2pi/7) + i sin(-2pi/7));
# source: book u4-l2 (division in trig form, 1 = cos 0 + i sin 0); template 2023 #22 (a quotient in trig form); options = modulus 1/4 vs 1/16 (1/z = conj(z)/|z|^2
# with the modulus of conj(z) dropped) x the angle negated or kept
Q('f23q24', U4[2], 'easy',
  r"إذا كان: $z=4\left(\cos\frac{2\pi}{7}+i\sin\frac{2\pi}{7}\right)$ ، فإنّ الصورة المثلثية للعدد $\dfrac{1}{z}$ هي:",
  [O(trig(r'\frac{1}{4}', r'-\frac{2\pi}{7}'), R(1, 4)*(cos(-2*P/7)+I*sin(-2*P/7))), O(trig(r'\frac{1}{4}', r'\frac{2\pi}{7}'), R(1, 4)*(cos(2*P/7)+I*sin(2*P/7))),
   O(trig(r'\frac{1}{16}', r'-\frac{2\pi}{7}'), R(1, 16)*(cos(-2*P/7)+I*sin(-2*P/7))), O(trig(r'\frac{1}{16}', r'\frac{2\pi}{7}'), R(1, 16)*(cos(2*P/7)+I*sin(2*P/7)))],
  r"$1=\cos0+i\sin0$ ، وعند القسمة نقسم المقياسين ونطرح السعتين" "\n"
  r"$\dfrac{1}{z}=\dfrac14\left(\cos\left(0-\frac{2\pi}{7}\right)+i\sin\left(0-\frac{2\pi}{7}\right)\right)=\dfrac14\left(\cos\left(-\frac{2\pi}{7}\right)+i\sin\left(-\frac{2\pi}{7}\right)\right)$",
  truth=1/(4*(cos(2*P/7)+I*sin(2*P/7))), tag='الضرب والقسمة بالصورة المثلثية'),
# [13f] 2026 #25: a disc centred off both axes, |z + 1 - i| <= 3 (solid; published centres O, 1, -1, i, -i, 1 + i, 1 - i, 3), cut by a 45-degree wedge from the
# third-quadrant point -1 - i (published vertices -2, -i, 0, 2i, 1 - i, 1, i, -1 + i): the ray at pi/4 (through O) solid, the vertical ray dashed;
# options = vertex sign x which ray is strict (the disc common to all, as the model)
IndexQ('f23q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z+1-i|\le3$ ، $\frac{\pi}{4}\le\text{Arg}(z+1+i)<\frac{\pi}{2}$', R23_25),
   T(r'$|z+1-i|\le3$ ، $\frac{\pi}{4}<\text{Arg}(z+1+i)\le\frac{\pi}{2}$', both(disk(C23_25, 3), sector(V23_25, math.pi/4, math.pi/2, lo_open=True))),
   T(r'$|z+1-i|\le3$ ، $\frac{\pi}{4}\le\text{Arg}(z-1-i)<\frac{\pi}{2}$', both(disk(C23_25, 3), sector(-V23_25, math.pi/4, math.pi/2, hi_open=True))),
   T(r'$|z+1-i|\le3$ ، $\frac{\pi}{4}<\text{Arg}(z-1-i)\le\frac{\pi}{2}$', both(disk(C23_25, 3), sector(-V23_25, math.pi/4, math.pi/2, lo_open=True)))],
  r"الدائرة متصلة، مركزها $(-1,1)$ ونصف قطرها $3$: $|z+1-i|\le3$" "\n"
  r"الشعاعان يبدآن من $(-1,-1)$ أي العدد $-1-i$: $\text{Arg}(z+1+i)$ ؛ المائل ($\frac{\pi}{4}$) متصل: $\frac{\pi}{4}\le$ ، والرأسي ($\frac{\pi}{2}$) متقطّع: $<\frac{\pi}{2}$",
  truth=region_truth(R23_25, PR23_25, 5), figure=figure('f23q25', fig_region2(R23_25, PR23_25, 5), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
