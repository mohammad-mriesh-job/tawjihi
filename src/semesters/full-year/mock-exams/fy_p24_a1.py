"""Full-year mock paper 24, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with
its [code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20 uses,
written with a ministry template and no harder than the ministry items of its lesson."""
import cmath
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 24, part a1)
F24Q1 = 3*x**4 - 2*x**3 - 5*x**2 + 4*x + 2              # f24q1: on (x + 1) the quotient is 3x^3 - 5x^2 + 4 (no x term), r = -2
F24Q2 = 3*x**3 - 5*x**2 + 4*x + 8                        # f24q2: its possible rational zeros are +-(1, 2, 4, 8)/(1, 3)


def fig_cos2x_sin24():
    """f24q8 (WB u2-l3 #15 style): y = cos 2x and y = sin x on a window a little wider than [0, 2 pi): they cross at pi/6 and
    5 pi/6, TOUCH at 3 pi/2 (both equal -1 there, both at a minimum) and cross again at 2 pi + pi/6, outside the interval."""
    def draw(fig, ax):
        axes_style(ax, (-0.45, 7.25), (-1.55, 1.75), grid=True)
        xs_ = np.linspace(-0.45, 7.1, 900)
        ax.plot(xs_, np.cos(2*xs_), color='#1f5fbf', lw=2)
        ax.plot(xs_, np.sin(xs_), color='#d04a1a', lw=2)
        ax.set_yticks([-1, 1]); ax.tick_params(labelsize=9)
        ax.set_xticks([j_*np.pi/2 for j_ in (1, 2, 3, 4)])
        ax.set_xticklabels([r'$\frac{\pi}{2}$', r'$\pi$', r'$\frac{3\pi}{2}$', r'$2\pi$'], fontsize=15)
        ax.text(3.45, 1.28, r'$y=\cos 2x$', color='#1f5fbf', fontsize=11)
        ax.text(0.55, 1.28, r'$y=\sin x$', color='#d04a1a', fontsize=11)
    return draw


def possible24(v_):
    """f24q2: True when v_ = p/q in lowest terms has p a factor of the constant term 8 and q a factor of the leading coefficient 3."""
    p_, q_ = fraction(nsimplify(v_))
    return 8 % abs(int(p_)) == 0 and 3 % abs(int(q_)) == 0


Z24, W24 = -sqrt(3) + I, 1 + I                          # f24q21-22: the shared stem (Arg z = 5 pi/6, Arg w = pi/4)
V24_25 = -2 + 0j                                         # f24q25: vertex of the wedge (a real point)
R24_25 = both(closer(4j, 0j), sector(V24_25, math.pi/4, 3*math.pi/4))
PR24_25 = [('seg', -5 + 2j, 5 + 2j, True),
           ('seg', V24_25, V24_25 + 7.5*cmath.exp(1j*math.pi/4), False),
           ('seg', V24_25, V24_25 + 7.5*cmath.exp(3j*math.pi/4), False), ('open', V24_25)]

A24_1 = [
# ---------------- unit 1
# [b1] E (expected; WB u1-l1 #2), template 2026 #3: table division of a QUARTIC by (x + 1), a negative zero and the leading coefficient 3, and a zero
# appears in the bottom row, so the quotient has no x term, 3x^3 - 5x^2 + 4 (published: a quartic with leading coefficient 2 by (x - 2) (u1e8q3), a monic
# cubic by (x + 2) (u1e10q3), a cubic with leading coefficient 2 by (x - 3) (f7q1)); options = quotient from the zero -1 or 1 x remainder f(-1) = -2
# or f(1) = 2, the published grid
Q('f24q1', U1[1], 'easy',
  F(r"عند قسمة $f(x)=«0»$ على $(x+1)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r$ هما:", (r'3x^{4}-2x^{3}-5x^{2}+4x+2', F24Q1)),
  [O(r'q(x)=3x^{3}-5x^{2}+4,\ r=-2', Tuple(3*x**3-5*x**2+4, -2), 'pairs'), O(r'q(x)=3x^{3}+x^{2}-4x,\ r=2', Tuple(3*x**3+x**2-4*x, 2), 'pairs'),
   O(r'q(x)=3x^{3}-5x^{2}+4,\ r=2', Tuple(3*x**3-5*x**2+4, 2), 'pairs'), O(r'q(x)=3x^{3}+x^{2}-4x,\ r=-2', Tuple(3*x**3+x**2-4*x, -2), 'pairs')],
  r"صفر المقسوم عليه $-1$ ، وبالقسمة التركيبية: $3,\ -2,\ -5,\ 4,\ 2 \to 3,\ -5,\ 0,\ 4,\ -2$" "\n"
  r"إذن $q(x)=3x^3-5x^2+0x+4=3x^3-5x^2+4$ ، و $r=-2$",
  truth=lambda: Tuple(*div(F24Q1, x+1, x)), tag='ناتج القسمة والباقي بالقسمة التركيبية'),
# [a9] E (expected: the rational zeros theorem), template 2026 #2 «أيُّ الآتية»: the second use, which value IS a possible rational zero of
# 3x^3 - 5x^2 + 4x + 8 (published: f3q1 asks which is NOT, leading coefficient 4, with p/q swapped; the unit bank has both forms with other polynomials;
# papers 21-30 do not use a9); options = p/q order (a factor of the constant term over a factor of the leading coefficient, or swapped) x the numerator
# taken from the constant term 8 or from the x^2 coefficient 5
IndexQ('f24q2', U1[1], 'easy',
  F(r"أيُّ الآتية يُعدّ صفرًا نسبيًّا مُحتمَلًا للاقتران: $f(x)=«0»$ ؟", (r'3x^{3}-5x^{2}+4x+8', F24Q2)),
  [O(r'\frac{4}{3}', R(4, 3)), O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{5}{3}', R(5, 3)), O(r'\frac{3}{5}', R(3, 5))],
  r"الأصفار النسبية المحتملة $\dfrac{p}{q}$ : $p$ من عوامل الحدّ الثابت $8$: $\pm1,\ \pm2,\ \pm4,\ \pm8$ ، و $q$ من عوامل المعامل الرئيس $3$: $\pm1,\ \pm3$" "\n"
  r"$\frac43$ بسطه $4$ من عوامل $8$ ومقامه $3$ من عوامل $3$ ، أمّا $\frac34$ و $\frac53$ و $\frac35$ فلا",
  truth=lambda vals: only(vals, possible24), tag='الأصفار النسبية المحتملة'),
# [p1] 2026 #2: (ax + b)/(x - c)^2, which is the decomposition; new form: the denominator is printed EXPANDED, x^2 - 6x + 9, and must be recognised as the
# perfect square (x - 3)^2 first (published denominators all factored: (x + 2)^2, (x - 2)^2, (x - 3)^2 with 11 - 2x, (x - 5)^2, (1 - x)^2, (x - 1)^2);
# options = A and B swapped x B taken from the wrong zero x = -3 (2(-3) - 1 = -7)
Q('f24q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي: $«0»$ إلى كسور جزئية؟", (r'\frac{2x-1}{x^{2}-6x+9}', (2*x - 1)/(x**2 - 6*x + 9))),
  [O(r'\frac{2}{x-3}+\frac{5}{(x-3)^{2}}', 2/(x - 3) + 5/(x - 3)**2), O(r'\frac{5}{x-3}+\frac{2}{(x-3)^{2}}', 5/(x - 3) + 2/(x - 3)**2),
   O(r'\frac{2}{x-3}-\frac{7}{(x-3)^{2}}', 2/(x - 3) - 7/(x - 3)**2), O(r'-\frac{7}{x-3}+\frac{2}{(x-3)^{2}}', -7/(x - 3) + 2/(x - 3)**2)],
  r"$x^2-6x+9=(x-3)^2$ ، فنكتب: $\dfrac{2x-1}{(x-3)^2}=\dfrac{A}{x-3}+\dfrac{B}{(x-3)^2}$ ، أي $2x-1=A(x-3)+B$" "\n"
  r"عند $x=3$: $B=5$ ، ومعامل $x$: $A=2$ ، إذن $\dfrac{2}{x-3}+\dfrac{5}{(x-3)^2}$",
  truth=(2*x - 1)/(x**2 - 6*x + 9), tag='تجزئة: عامل خطي مكرر'),
# ---------------- unit 2
# [i10] E (expected), template 2026 #4: sin(A + B) with BOTH angles in the 2nd quadrant, sin A = 15/17 and cos B = -12/13 (published pairs: cos(A - B) 4th/3rd,
# sin(A - B) 2nd/3rd and 4th/2nd, cos(A + B) 2nd/4th, sin(A + B) 3rd/4th, tan(A + B) 3rd/2nd; option sets 56/65-16/65, 77/85-13/85, 323/325 are used);
# options = sign x magnitude, each a real slip: 220/221 = both cosines taken positive, -140/221 = cos A taken positive, 140/221 = cos B taken positive
Q('f24q4', U2[1], 'medium',
  r"إذا كان: $\sin A=\frac{15}{17}$ ، $\frac{\pi}{2}<A<\pi$ ، وكان: $\cos B=-\frac{12}{13}$ ، $\frac{\pi}{2}<B<\pi$ ، فإنّ قيمة $\sin(A+B)$ هي:",
  [O(r'-\frac{220}{221}', -R(220, 221)), O(r'\frac{220}{221}', R(220, 221)), O(r'-\frac{140}{221}', -R(140, 221)), O(r'\frac{140}{221}', R(140, 221))],
  r"في الربع الثاني: $\cos A=-\frac{8}{17}$ ، $\sin B=\frac{5}{13}$" "\n"
  r"$\sin(A+B)=\sin A\cos B+\cos A\sin B=\frac{15}{17}\left(-\frac{12}{13}\right)+\left(-\frac{8}{17}\right)\frac{5}{13}=-\frac{180}{221}-\frac{40}{221}=-\frac{220}{221}$",
  truth=sin(pi - asin(R(15, 17)) + acos(R(-12, 13))), tag='المجموع والفرق بمعلومية نسب في أرباع مختلفة'),
# [d9] E (expected; WB u2-l2 #10-12), template 2026 #5: product to sum in RADIANS, cos A sin B with the smaller angle first, cos(pi/12) sin(3pi/4) =
# (1/2)[sin(5pi/6) - sin(-2pi/3)]: the difference angle A - B is negative (published: sin 165 cos 75, cos 127.5 cos 7.5, 2 sin 105 sin 45, sin 82.5 sin 37.5,
# cos 97.5 sin 52.5, sin 105 cos 15, cos(5pi/24) cos(pi/24)); options = sign of sin(A - B) (sin(-2pi/3) taken positive) x the factor 1/2 kept or dropped
Q('f24q5', U2[2], 'medium',
  r"قيمة المقدار: $\cos\frac{\pi}{12}\sin\frac{3\pi}{4}$ هي:",
  [O(r'\frac{1+\sqrt{3}}{4}', (1+sqrt(3))/4), O(r'\frac{1-\sqrt{3}}{4}', (1-sqrt(3))/4),
   O(r'\frac{1+\sqrt{3}}{2}', (1+sqrt(3))/2), O(r'\frac{1-\sqrt{3}}{2}', (1-sqrt(3))/2)],
  r"$\cos A\sin B=\frac12\left[\sin(A+B)-\sin(A-B)\right]$ ، و $A+B=\frac{\pi}{12}+\frac{9\pi}{12}=\frac{5\pi}{6}$ ، $A-B=-\frac{8\pi}{12}=-\frac{2\pi}{3}$" "\n"
  r"$\cos\frac{\pi}{12}\sin\frac{3\pi}{4}=\frac12\left[\frac12-\left(-\frac{\sqrt3}{2}\right)\right]=\frac{1+\sqrt3}{4}$",
  truth=cos(pi/12)*sin(3*pi/4), tag='تحويل الضرب إلى مجموع'),
# [n24-6] NEW (not in papers 1-10; another form in f11q6): theta in standard position given by a point on its terminal side with a SURD distance, (-1, -8) in the 3rd quadrant,
# r = sqrt65, then sin 2theta = 2 (y/r)(x/r) = 2xy/r^2 (the surd disappears; every published double-angle use gives one ratio and a quadrant: sin theta 5/13,
# -8/17, -1/3, tan theta -1/4, -2/3, cos theta -2/3); source: book (trig ratios of an angle in standard position) with the double angle of u2-l2; template
# 2026 #4 (a value of a multiple angle from one ratio and a quadrant); options = sign (the product of the two negative ratios taken negative) x sin 2theta vs
# cos 2theta (the published d3 grid; the 1-4-sqrt17 triangle is u2e10q6, 12-35-37 is f25)
Q('f24q6', U2[2], 'medium',
  r"إذا كانت $\theta$ زاوية في الوضع القياسي يمرّ ضلع انتهائها بالنقطة $(-1,\,-8)$ ، حيث $0<\theta<2\pi$ ، فإنّ قيمة $\sin2\theta$ هي:",
  [O(r'\frac{16}{65}', R(16, 65)), O(r'-\frac{16}{65}', -R(16, 65)), O(r'-\frac{63}{65}', -R(63, 65)), O(r'\frac{63}{65}', R(63, 65))],
  r"$r=\sqrt{(-1)^2+(-8)^2}=\sqrt{65}$ ، فـ $\sin\theta=-\frac{8}{\sqrt{65}}$ ، $\cos\theta=-\frac{1}{\sqrt{65}}$ ($\theta$ في الربع الثالث)" "\n"
  r"$\sin2\theta=2\sin\theta\cos\theta=2\left(-\frac{8}{\sqrt{65}}\right)\left(-\frac{1}{\sqrt{65}}\right)=\frac{16}{65}$",
  truth=sin(2*atan2(-8, -1)), tag='ضعف الزاوية بمعلومية نسبة'),
# [e6] E (expected; WB u2-l3 #6), template 2026 #8: half-angle equation with a SINE on the interval [0, 4 pi), where x/2 covers one whole turn, 2 sin(x/2) + sqrt3 = 0
# (published: 2 cos(x/2) + sqrt2 = 0 in f5q7, 2 cos(x/2) - sqrt3, sqrt3 tan(x/2) + 1, all on [0, 2 pi)); options = doubled or not x the quadrants of a
# negative sine (3rd and 4th) vs a positive one (1st and 2nd)
Q('f24q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $[0,\,4\pi)$ هي:", (r'2\sin\frac{x}{2}+\sqrt{3}', 2*sin(x/2) + sqrt(3))),
  [O(st(r'\frac{8\pi}{3}', r'\frac{10\pi}{3}'), S_(8*P/3, 10*P/3), 'set'), O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set'),
   O(st(r'\frac{2\pi}{3}', r'\frac{4\pi}{3}'), S_(2*P/3, 4*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set')],
  r"$\sin\frac{x}{2}=-\frac{\sqrt3}{2}$ ، و $x\in[0,4\pi) \Rightarrow \frac{x}{2}\in[0,2\pi)$" "\n"
  r"الجيب سالب في الربعين الثالث والرابع: $\frac{x}{2}=\frac{4\pi}{3},\ \frac{5\pi}{3} \Rightarrow x=\frac{8\pi}{3},\ \frac{10\pi}{3}$",
  truth=lambda: sols(2*sin(x/2) + sqrt(3), 0, 4*pi), tag='معادلة بنصف الزاوية'),
# [e16] E (expected; WB u2-l3 #15), template 2026 #14 (figure): the curves y = cos 2x and y = sin x (published: cos x and tan x; sin x and the line y = -1/2;
# 2 sin x and tan x in f20q8): two crossings at pi/6 and 5 pi/6 and a TOUCHING point at 3 pi/2, where both curves have their minimum -1, and the window
# shows the next crossing at 2 pi + pi/6, outside [0, 2 pi); options = small integers (4 = the crossing after 2 pi counted; 2 = the touching point
# missed; 1 = only the factor sin x = -1 of 2 sin^2 x + sin x - 1 = 0 kept)
Q('f24q8', U2[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $y=\cos 2x$ و $y=\sin x$ . عدد حلول المعادلة: $\cos 2x=\sin x$ في الفترة $[0,\,2\pi)$ هو:",
  [O('3', 3), O('4', 4), O('2', 2), O('1', 1)],
  r"الحلول هي الإحداثيات $x$ لنقاط التقاء المنحنيين في الفترة $[0,\,2\pi)$: يتقاطعان عند $x=\frac{\pi}{6},\ \frac{5\pi}{6}$ ، ويتماسّان عند $x=\frac{3\pi}{2}$ (كلاهما يساوي $-1$)" "\n"
  r"فعدد الحلول $3$ ، أمّا نقطة التقاطع بعد $2\pi$ فليست في الفترة.",
  truth=lambda: len(sols(cos(2*x) - sin(x), 0, 2*pi)), figure=figure('f24q8', fig_cos2x_sin24(), 4.2, 2.8),
  tag='عدد الحلول من التمثيل البياني'),
# ---------------- unit 4
# [l1c] E (expected; WB u4-l1 #27-28), template 2026 #19: trig form of a POSITIVE pure imaginary number, z = 3i (published: the negative real -6 in f12q19,
# the negative imaginary -7i); options = axis (imaginary: +-pi/2; real: 0 or pi) x sign
Q('f24q19', U4[1], 'easy',
  r"الصورة المثلثية للعدد المركّب $z=3i$ هي:",
  [O(trig('3', r'\frac{\pi}{2}'), 3*I), O(trig('3', r'-\frac{\pi}{2}'), -3*I), O(trig('3', '0'), 3), O(trig('3', r'\pi'), -3)],
  r"$|z|=3$ ، والنقطة $(0,3)$ على الجزء الموجب من المحور التخيلي، إذن $\text{Arg}(z)=\frac{\pi}{2}$" "\n"
  r"$z=3\left(\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}\right)$",
  truth=Abs(3*I)*(cos(arg(3*I)) + I*sin(arg(3*I))), tag='كتابة العدد بالصورة المثلثية', lead=NOTE_I(19, 25)),
# [n24-20] NEW (not in papers 1-10; another form in f16q20): the SUM of consecutive powers of i, i + i^2 + ... + i^50: every four consecutive powers add up to 0, so 48 terms
# vanish and i^49 + i^50 = i - 1 is left; source: book u4-l1 (powers of i); template 2024 #18 (i^n reduced by the remainder on 4); options = sign of the
# real part (i^50 = -1, or +1 when an even power is taken as 1) x sign of the imaginary part (i^49 = i, or -i)
Q('f24q20', U4[1], 'medium',
  r"ناتج: $i+i^{2}+i^{3}+\cdots+i^{50}$ هو:",
  [O('-1+i', -1 + I), O('1+i', 1 + I), O('-1-i', -1 - I), O('1-i', 1 - I)],
  r"كل أربع قوى متتالية مجموعها صفر: $i+i^2+i^3+i^4=i-1-i+1=0$ ، و $50=4\times12+2$" "\n"
  r"فتبقى القوتان الأخيرتان: $i^{49}+i^{50}=i^{1}+i^{2}=i-1=-1+i$",
  truth=lambda: expand(sum(I**k_ for k_ in range(1, 51))), tag='مجموع قوى متتالية للعدد i'),
# [12F] 2025 #24 (|z1/z2|) / 2026 #20-21 (the shared stem): first item of the shared stem, |z/w| (a new form: |z/w| ; Arg(z/w)); options = z/w vs w/z
# (sqrt2 vs sqrt2/2) x the moduli taken without the root (|z|^2/|w|^2 = 2, 1/2)
Q('f24q21', U4[2], 'easy',
  r"قيمة $\left|\dfrac{z}{w}\right|$ هي:",
  [O(r'\sqrt{2}', sqrt(2)), O(r'\frac{\sqrt{2}}{2}', sqrt(2)/2), O('2', 2), O(r'\frac{1}{2}', R(1, 2))],
  r"$|z|=\sqrt{3+1}=2$ ، $|w|=\sqrt{1+1}=\sqrt2$" "\n" r"$\left|\dfrac{z}{w}\right|=\dfrac{|z|}{|w|}=\dfrac{2}{\sqrt2}=\sqrt2$",
  truth=Abs(Z24/W24), tag='المقياس والعمليات (نص مشترك)', lead=shared(r"إذا كان: $z=-\sqrt{3}+i$ ، $w=1+i$", 21, 22)),
# [12F] 2026 #24 (the arguments of two given numbers): second item of the shared stem, Arg(z/w) = Arg z - Arg w = 5pi/6 - pi/4, the QUOTIENT (published:
# Arg(zw) in f12q24, f14q24, u4e7q9; form: |z/w| ; Arg(z/w)); options = difference vs sum of the arguments (7pi/12 vs 13pi/12, the product rule) x Arg z in the
# 2nd quadrant vs its reference angle pi/6 (-pi/12, 5pi/12)
Q('f24q22', U4[2], 'medium',
  r"قيمة $\text{Arg}\left(\dfrac{z}{w}\right)$ هي:",
  [O(r'\frac{7\pi}{12}', 7*P/12), O(r'\frac{13\pi}{12}', 13*P/12), O(r'-\frac{\pi}{12}', -P/12), O(r'\frac{5\pi}{12}', 5*P/12)],
  r"$z$ في الربع الثاني: $\text{Arg}(z)=\pi-\frac{\pi}{6}=\frac{5\pi}{6}$ ، و $\text{Arg}(w)=\frac{\pi}{4}$" "\n"
  r"$\text{Arg}\left(\dfrac{z}{w}\right)=\frac{5\pi}{6}-\frac{\pi}{4}=\frac{7\pi}{12}$ ، وهي في الفترة $(-\pi,\pi]$",
  truth=lambda: arg(expand(Z24/W24)), tag='المقياس والعمليات (نص مشترك)'),
# [12i] 2025s #19: (a + bi)/(ki), division by a pure imaginary number, a numerator in the 3rd quadrant, (-8 - 12i)/(4i) (published numerators: 6 + 9i in
# the 1st quadrant, 10 - 4i in the 4th, z - w = -5 + 6i in the 2nd, z + w; denominators 3i, -2i, i, 2i); options = sign of the real part x sign of the
# imaginary part (4i^2 = -4 taken as 4 in the denominator; 12i^2 = +12 in the numerator; both), as the model
Q('f24q23', U4[2], 'medium',
  r"ناتج $\dfrac{-8-12i}{4i}$ بالصورة القياسية هو:",
  [O('-3+2i', -3 + 2*I), O('3-2i', 3 - 2*I), O('3+2i', 3 + 2*I), O('-3-2i', -3 - 2*I)],
  r"$\dfrac{-8-12i}{4i}\cdot\dfrac{i}{i}=\dfrac{-8i-12i^2}{4i^2}=\dfrac{12-8i}{-4}=-3+2i$",
  truth=expand((-8 - 12*I)/(4*I)), tag='قسمة عدد مركب على عدد تخيلي'),
# [12j1] 2026 #23: the quadratic with a given complex root; new form: a SURD imaginary part, -1 - sqrt5 i, so the product is 1 + 5 = 6 (published roots:
# 1 + 3i, -2 + i, 3 - i, -1 + 2i, 3 - 2i, -5 + 2i, 2 - 5i, -4 + i, 3/2 + i/2, all with rational parts); options = sign of the sum x sum and product
# swapped, as the model
Q('f24q24', U4[2], 'easy',
  r"المعادلة التربيعية التي أحد جذريها العدد المركّب $(-1-\sqrt{5}\,i)$ هي:",
  [O(r'x^{2}+2x+6=0', x**2 + 2*x + 6, 'rel'), O(r'x^{2}-2x+6=0', x**2 - 2*x + 6, 'rel'),
   O(r'x^{2}+6x+2=0', x**2 + 6*x + 2, 'rel'), O(r'x^{2}-6x+2=0', x**2 - 6*x + 2, 'rel')],
  r"الجذر الآخر هو المرافق $-1+\sqrt5\,i$ ، المجموع $-2$ والضرب $(-1)^2+(\sqrt5)^2=1+5=6$" "\n" r"$x^2-(-2)x+6=0 \Rightarrow x^2+2x+6=0$",
  truth=expand((x - (-1 - sqrt(5)*I))*(x - (-1 + sqrt(5)*I))), tag='معادلة تربيعية بمعلومية جذر مركب'),
# [n24-25] NEW (not in papers 1-20): a HALF-PLANE |z - 4i| < |z| (the dashed bisector y = 2 drawn with its two points O and 4i) cut by a wedge from the real
# point -2, both rays solid; source: WB u4-l3 (regions |z - z1| < |z - z2| and Arg(z - z0)); template 2026 #25 (a system of two inequalities read from the
# shaded region; published regions: discs, annuli, wedges, a disc with a bisector, a disc with a wedge); options = vertex sign x which boundary is strict
IndexQ('f24q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z-4i|<|z|$ ، $\frac{\pi}{4}\le\text{Arg}(z+2)\le\frac{3\pi}{4}$', R24_25),
   T(r'$|z-4i|\le|z|$ ، $\frac{\pi}{4}<\text{Arg}(z+2)<\frac{3\pi}{4}$', both(nearer(4j, 0j), sector(V24_25, math.pi/4, 3*math.pi/4, lo_open=True, hi_open=True))),
   T(r'$|z-4i|<|z|$ ، $\frac{\pi}{4}\le\text{Arg}(z-2)\le\frac{3\pi}{4}$', both(closer(4j, 0j), sector(-V24_25, math.pi/4, 3*math.pi/4))),
   T(r'$|z-4i|\le|z|$ ، $\frac{\pi}{4}<\text{Arg}(z-2)<\frac{3\pi}{4}$', both(nearer(4j, 0j), sector(-V24_25, math.pi/4, 3*math.pi/4, lo_open=True, hi_open=True)))],
  r"المستقيم المتقطّع $y=2$ هو العمود المنصّف للقطعة الواصلة بين $O$ و $4i$ ، والمنطقة في جهة $4i$ ، والحدّ غير مشمول: $|z-4i|<|z|$" "\n"
  r"الشعاعان يبدآن من $(-2,0)$ أي العدد $-2$: $\text{Arg}(z+2)$ ، وكلاهما متصل: $\frac{\pi}{4}\le\text{Arg}(z+2)\le\frac{3\pi}{4}$",
  truth=region_truth(R24_25, PR24_25, 5),
  figure=figure('f24q25', fig_region2(R24_25, PR24_25, 5, marks=((0j, r'$O$'), (4j, r'$4i$'))), 3.4, 3.4),
  tag='منطقة في المستوى المركب من الشكل'),
]
