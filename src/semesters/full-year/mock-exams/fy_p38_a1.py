"""Full-year mock paper 38, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with
its [code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that
papers 1-30 do not ask (BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 38, part a1)
F38Q1 = x**3 + 3*x**2 - 25*x + 21                    # f38q1: x^3 + 3x^2 = 25x - 21 with the root 3
F38Q2 = p*x**3 + 5*x**2 + 4*x - 3                    # f38q2: the unknown p is the leading coefficient
Z38, W38 = -1 - I, -5 + I                            # f38q21-22: the shared z, w (|z|^2 = 2)


def fig_circle38():
    """f38q6: the angle alpha in standard position, its terminal side through P(a, -4 sqrt3) on the circle x^2 + y^2 = 49 (3rd quadrant);
    no ticks, so the coordinate a is not read off the figure."""
    def draw(fig, ax):
        axes_style(ax, (-9.0, 9.0), (-9.0, 9.0), ticks=False)
        ax.set_aspect('equal')
        ts_ = np.linspace(0, 2*np.pi, 400)
        ax.plot(7*np.cos(ts_), 7*np.sin(ts_), color=LINE, lw=1.8)
        py_ = -4*np.sqrt(3)
        ax.plot([0, -1], [0, py_], color='k', lw=1.6)
        ax.plot(-1, py_, 'o', color='k', ms=4.5, zorder=5)
        ax.text(-7.4, -8.4, r'$P(a,\,-4\sqrt{3})$', fontsize=11)
        th_ = np.linspace(0, 2*np.pi + np.arctan2(py_, -1), 200)
        ax.plot(1.3*np.cos(th_), 1.3*np.sin(th_), color='#c0392b', lw=1.3)
        ax.annotate('', xy=(1.3*np.cos(th_[-1]), 1.3*np.sin(th_[-1])), xytext=(1.3*np.cos(th_[-8]), 1.3*np.sin(th_[-8])),
                    arrowprops=dict(arrowstyle='->', color='#c0392b', lw=1.3))
        ax.text(-2.1, 1.2, r'$\alpha$', fontsize=13, color='#c0392b')
        ax.text(1.6, 7.5, r'$x^{2}+y^{2}=49$', fontsize=11, color=LINE)
        ax.text(0.3, -1.1, r'$O$', fontsize=10)
    return draw


A38_1 = [
# ---------------- unit 1
# [a1] 2026 #1: cubic written x^3 + ax^2 = bx + c, one integer root given -> the other two roots; earlier uses: f2q1, f5q1, f12q1, f25q2 (given roots
# -5, 4, -4, -2; quotients x^2 + x - 6, x^2 + 7x + 10, x^2 - 2x - 3 and a pair of positive roots); here the given root 3 with the quotient x^2 + 6x - 7,
# the other two 1 and -7 of opposite signs, the larger in size negative (a new pair: published pairs 2/-3, 2/-4, 4/-3, 3/-5, 3/-1, -1/-6 and their
# mirrors), x^3 + 3x^2 = 25x - 21; options = sign of each root, as the model
Q('f38q1', U1[1], 'medium',
  F(r"إذا كان $x=3$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ لها حلَّين آخرين هما:", (r'x^{3}+3x^{2}', x**3+3*x**2), (r'25x-21', 25*x-21)),
  [O(r'x=1,\ x=-7', S_(1, -7), 'set'), O(r'x=-1,\ x=7', S_(-1, 7), 'set'), O(r'x=1,\ x=7', S_(1, 7), 'set'), O(r'x=-1,\ x=-7', S_(-1, -7), 'set')],
  r"نكتب المعادلة: $x^3+3x^2-25x+21=0$ ، وبالقسمة التركيبية على $(x-3)$: $1,\ 3,\ -25,\ 21 \to 1,\ 6,\ -7$ والباقي $0$" "\n"
  r"$x^2+6x-7=0 \Rightarrow (x+7)(x-1)=0 \Rightarrow x=1,\ x=-7$",
  truth=lambda: other_roots(F38Q1, 3), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [c3] 2026 #3: equal remainders on (x - a) and (x + b) -> p; earlier uses: f1q2 (quartic, px), f7q2 (cubic, px^2), f20q1 (quartic, px^3), f30q1 (cubic,
# px); here the unknown is the LEADING coefficient of a cubic, px^3 + 5x^2 + 4x - 3, on the new divisors (x - 3) and (x + 1) (published divisors: (x - 1,
# x + 2), (x - 2, x + 1), (x - 3, x + 2), (x - 1, x + 3), (x - 2, x + 3), (x + 2, x - 2), (x - 1, x + 4)): 27p + 54 = -p - 2; options = sign x magnitude
# (28p = -56 not divided), as the model
Q('f38q2', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-3)$ مساويًا لباقي قسمته على $(x+1)$ ، فإنّ قيمة الثابت $p$ هي:", (r'px^{3}+5x^{2}+4x-3', F38Q2)),
  [O('-2', -2), O('2', 2), O('-56', -56), O('56', 56)],
  r"$f(3)=27p+45+12-3=27p+54$ ، $f(-1)=-p+5-4-3=-p-2$" "\n"
  r"$27p+54=-p-2 \Rightarrow 28p=-56 \Rightarrow p=-2$",
  truth=lambda: solve(rem(F38Q2, 3)-rem(F38Q2, -1), p)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [bg1.2-3] BOOK gap (not in papers 1-30): a repeated factor of multiplicity 3, A/(x + 2) + B/(x + 2)^2 + C/(x + 2)^3 (the numerator in powers of x + 2);
# book S1 p. 26 concept box, p. 34 ex 26; template 2026 #2 (which is the decomposition): (2x^2 + 7x + 2)/(x + 2)^3, C = -4 from x = -2, A = 2 from the x^2
# terms, B = -1 from the x terms (every repeated factor of papers 1-30 is squared: f4q3, f8q3, f17q3, f22q3, f24q3); options = sign of B x A and C swapped
# (the value found at the zero x = -2 put over the first power)
Q('f38q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{2x^{2}+7x+2}{(x+2)^{3}}', (2*x**2+7*x+2)/(x+2)**3)),
  [O(r'\frac{2}{x+2}-\frac{1}{(x+2)^{2}}-\frac{4}{(x+2)^{3}}', 2/(x+2)-1/(x+2)**2-4/(x+2)**3),
   O(r'\frac{2}{x+2}+\frac{1}{(x+2)^{2}}-\frac{4}{(x+2)^{3}}', 2/(x+2)+1/(x+2)**2-4/(x+2)**3),
   O(r'-\frac{4}{x+2}-\frac{1}{(x+2)^{2}}+\frac{2}{(x+2)^{3}}', -4/(x+2)-1/(x+2)**2+2/(x+2)**3),
   O(r'-\frac{4}{x+2}+\frac{1}{(x+2)^{2}}+\frac{2}{(x+2)^{3}}', -4/(x+2)+1/(x+2)**2+2/(x+2)**3)],
  r"$\dfrac{2x^2+7x+2}{(x+2)^3}=\dfrac{A}{x+2}+\dfrac{B}{(x+2)^2}+\dfrac{C}{(x+2)^3} \Rightarrow 2x^2+7x+2=A(x+2)^2+B(x+2)+C$" "\n"
  r"$x=-2$: $C=8-14+2=-4$ ، ومعاملا $x^2$: $A=2$ ، ومعاملا $x$: $4A+B=7 \Rightarrow B=-1$",
  truth=(2*x**2+7*x+2)/(x+2)**3, tag='تجزئة: عامل خطي مكرر'),
# ---------------- unit 2
# [bg2.1-10] BOOK gap (not in papers 1-30): the sum formula inside a quotient, divided into a cot (the book's prism n = sin(theta/2 + alpha/2)/sin(theta/2));
# book S1 p. 48 ex 28; template 2026 #6 (which expression is equivalent): sin(x + pi/3)/sin x = 1/2 + (sqrt3/2) cot x (f3q4, f15q5, f30q4 expand sin(x + a)
# only to cancel a term); options = the values of cos(pi/3) and sin(pi/3) in their places or swapped x cot vs tan (cos x/sin x inverted)
Q('f38q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\sin\left(x+\frac{\pi}{3}\right)}{\sin x}', sin(x+pi/3)/sin(x))),
  [O(r'\frac{1}{2}+\frac{\sqrt{3}}{2}\cot x', R(1, 2)+sqrt(3)/2*cot(x)), O(r'\frac{\sqrt{3}}{2}+\frac{1}{2}\cot x', sqrt(3)/2+cot(x)/2),
   O(r'\frac{1}{2}+\frac{\sqrt{3}}{2}\tan x', R(1, 2)+sqrt(3)/2*tan(x)), O(r'\frac{\sqrt{3}}{2}+\frac{1}{2}\tan x', sqrt(3)/2+tan(x)/2)],
  r"$\sin\left(x+\frac{\pi}{3}\right)=\sin x\cos\frac{\pi}{3}+\cos x\sin\frac{\pi}{3}=\frac12\sin x+\frac{\sqrt3}{2}\cos x$" "\n"
  r"$\dfrac{\frac12\sin x+\frac{\sqrt3}{2}\cos x}{\sin x}=\frac12+\frac{\sqrt3}{2}\cot x$",
  truth=sin(x+pi/3)/sin(x), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [bg2.2-1] BOOK gap (not in papers 1-30): power reduction applied twice, here the book's check after Ex 3, sin^4 x cos^2 x = sin^2 x (sin x cos x)^2
# = (1/4) sin^2 x sin^2 2x = (1 - cos 2x)(1 - cos 4x)/16 (sin^2 x and sin^2 2x each reduced once); book S1 p. 53 Ex 3 + check, p. 58 ex 7-9; template
# 2026 #6 (which expression is equivalent); published: m4q8 sin^2 x cos^2 x (so not sin^2 kx cos^2 kx), u2e2q7 cos^4 x, f37q26 integrates sin^4 x,
# f14q5 reduces one power, f13q6 and f28q6 ask a value of sin^4 x + cos^4 x; options = 1/16 vs 1/8 (one halving lost) x the leftover sin^2 x
# reduced to 1 - cos 2x vs 1 + cos 2x (the cosine formula: that is cos^4 x sin^2 x)
Q('f38q5', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\sin^{4}x\cos^{2}x', sin(x)**4*cos(x)**2)),
  [O(r'\frac{(1-\cos 2x)(1-\cos 4x)}{16}', (1-cos(2*x))*(1-cos(4*x))/16), O(r'\frac{(1-\cos 2x)(1-\cos 4x)}{8}', (1-cos(2*x))*(1-cos(4*x))/8),
   O(r'\frac{(1+\cos 2x)(1-\cos 4x)}{16}', (1+cos(2*x))*(1-cos(4*x))/16), O(r'\frac{(1+\cos 2x)(1-\cos 4x)}{8}', (1+cos(2*x))*(1-cos(4*x))/8)],
  r"$\sin^4x\cos^2x=\sin^2x\left(\sin x\cos x\right)^2=\sin^2x\cdot\frac14\sin^22x$" "\n"
  r"$\dfrac{1-\cos2x}{2}\cdot\frac14\cdot\dfrac{1-\cos4x}{2}=\dfrac{(1-\cos2x)(1-\cos4x)}{16}$",
  truth=sin(x)**4*cos(x)**2, tag='تقليص القوة ونصف الزاوية'),
# [bg2.2-5] BOOK gap (not in papers 1-30): the half angle of an angle given by a point on a circle (figure): P(a, -4 sqrt3) on x^2 + y^2 = 49 in the 3rd
# quadrant, a = -1 from the circle, so cos alpha = -1/7 and tan(alpha/2) = -sqrt((1 - cos)/(1 + cos)) = -2/sqrt3, a surd as the model's 1/sqrt5 (m6q5: cos -1/3); book S1 p. 59
# ex 13-16 (the book's figures: (a, 2) on x^2 + y^2 = 5, (-1/4, b) on x^2 + y^2 = 1); template 2026 #4 (tan(theta/2) from cos theta and the quadrant: sign x
# reciprocal; f11q6, f24q6 give the point in full and ask the double angle; f1q6, f5q5, f19q6, f21q5, f35q6 give a ratio); options = sign (the quadrant of
# alpha/2, the 2nd) x reciprocal, as the model
Q('f38q6', U2[2], 'medium',
  r"يُبيّن الشكل الآتي الزاوية $\alpha$ المرسومة في الوضع القياسي، ويقطع ضلع انتهائها الدائرة $x^{2}+y^{2}=49$ في النقطة $P(a,\,-4\sqrt{3})$ ، فإنّ قيمة $\tan\frac{\alpha}{2}$ هي:",
  [O(r'-\frac{2}{\sqrt{3}}', -2/sqrt(3)), O(r'\frac{2}{\sqrt{3}}', 2/sqrt(3)), O(r'-\frac{\sqrt{3}}{2}', -sqrt(3)/2), O(r'\frac{\sqrt{3}}{2}', sqrt(3)/2)],
  r"$a^2+48=49 \Rightarrow a=-1$ (النقطة في الربع الثالث) ، و $r=7$ ، فـ $\cos\alpha=-\frac17$" "\n"
  r"$\pi<\alpha<\frac{3\pi}{2} \Rightarrow \frac{\pi}{2}<\frac{\alpha}{2}<\frac{3\pi}{4}$ ، و $\tan\frac{\alpha}{2}=-\sqrt{\dfrac{1-\cos\alpha}{1+\cos\alpha}}=-\sqrt{\dfrac{8/7}{6/7}}=-\dfrac{2}{\sqrt3}$",
  truth=lambda: (lambda a_: tan((2*pi+atan2(-4*sqrt(3), a_))/2))(-sqrt(49-48)), figure=figure('f38q6', fig_circle38(), 3.2, 3.2),
  tag='نصف الزاوية مع تحديد الربع'),
# [e2] 2026 #8: reciprocal ratios + the double angle on a half-period interval; earlier uses: f2q7 (cos - csc), f7q7 (tan - sec^2), f8q7 (sec csc), f16q7
# (cot - csc^2), f28q8 (cot - tan -> cot 2x), all leading to sin 2x or cot 2x (tan + cot in f13q7, f27q8); here the COSINE of the double angle from tan^2 and
# sec^2: 2 - 2 tan^2 x = sqrt3 sec^2 x, multiplied by cos^2 x (one step, as the model's cos x) -> 2 cos^2 x - 2 sin^2 x = sqrt3 -> cos 2x = sqrt3/2 on the
# model's interval (pi, 2pi), 2x in (2pi, 4pi): 13pi/12, 23pi/12; options = the interval of 2x moved to (2pi, 4pi) or left at (0, 2pi) x sign of cos 2x
# (cos^2 x - sin^2 x written the other way round)
Q('f38q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $(\pi,\,2\pi)$ هي:", (r'2-2\tan^{2}x', 2-2*tan(x)**2), (r'\sqrt{3}\sec^{2}x', sqrt(3)*sec(x)**2)),
  [O(st(r'\frac{13\pi}{12}', r'\frac{23\pi}{12}'), S_(13*P/12, 23*P/12), 'set'), O(st(r'\frac{\pi}{12}', r'\frac{11\pi}{12}'), S_(P/12, 11*P/12), 'set'),
   O(st(r'\frac{17\pi}{12}', r'\frac{19\pi}{12}'), S_(17*P/12, 19*P/12), 'set'), O(st(r'\frac{5\pi}{12}', r'\frac{7\pi}{12}'), S_(5*P/12, 7*P/12), 'set')],
  r"نضرب في $\cos^2x\ne0$: $2\cos^2x-2\sin^2x=\sqrt3 \Rightarrow 2\cos2x=\sqrt3 \Rightarrow \cos2x=\frac{\sqrt3}{2}$" "\n"
  r"$x\in(\pi,2\pi) \Rightarrow 2x\in(2\pi,4\pi)$: $2x=\frac{13\pi}{6},\ \frac{23\pi}{6} \Rightarrow x=\frac{13\pi}{12},\ \frac{23\pi}{12}$",
  truth=lambda: sols(2-2*tan(x)**2-sqrt(3)*sec(x)**2, pi, 2*pi, closed_lo=False), tag='معادلة فيها مقلوب نسبة وزاوية مضاعفة'),
# [bg2.3-1] BOOK gap (not in papers 1-30): sin 2x expanded, then the common factor cos x taken out (not divided): sin 2x = sqrt3 cos x -> cos x (2 sin x - sqrt3)
# = 0 in [0, 2pi): pi/3, pi/2, 2pi/3, 3pi/2; book S1 p. 68 Ex 5.2, p. 72 ex 14; template 2026 #7 (solutions in an interval; f5q8, f12q8, f29q7 have the
# factor already visible); options = the roots of cos x = 0 kept or lost (divided out) x sign of sin x (4pi/3, 5pi/3)
Q('f38q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $[0,\,2\pi)$ هي:", (r'\sin 2x', sin(2*x)), (r'\sqrt{3}\cos x', sqrt(3)*cos(x))),
  [O(st(r'\frac{\pi}{3}', r'\frac{\pi}{2}', r'\frac{2\pi}{3}', r'\frac{3\pi}{2}'), S_(P/3, P/2, 2*P/3, 3*P/2), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set'),
   O(st(r'\frac{\pi}{2}', r'\frac{4\pi}{3}', r'\frac{3\pi}{2}', r'\frac{5\pi}{3}'), S_(P/2, 4*P/3, 3*P/2, 5*P/3), 'set'),
   O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set')],
  r"$2\sin x\cos x-\sqrt3\cos x=0 \Rightarrow \cos x\,(2\sin x-\sqrt3)=0$" "\n"
  r"$\cos x=0 \Rightarrow x=\frac{\pi}{2},\ \frac{3\pi}{2}$ ، و $\sin x=\frac{\sqrt3}{2} \Rightarrow x=\frac{\pi}{3},\ \frac{2\pi}{3}$",
  truth=lambda: sols(sin(2*x)-sqrt(3)*cos(x), 0, 2*pi), tag='معادلة مثلثية بإخراج عامل مشترك'),
# ---------------- unit 4
# [bg4.1-9] BOOK gap (not in papers 1-30): the modulus of a number written with the root of a negative number, z = 1 + sqrt(-24) = 1 + 2 sqrt6 i -> |z| = 5
# (the standard form first); book S1 p. 158 (check c: |4 + sqrt(-20)| = 6); template 2024 #18 (sqrt(-k)) with 2026r #25 (a modulus); options = list: the
# root forgotten (25), the parts added (1 + 2 sqrt6), sqrt(-24) read as the real number -2 sqrt6 (|1 - 2 sqrt6| = 2 sqrt6 - 1)
Q('f38q19', U4[1], 'easy',
  r"إذا كان: $z=1+\sqrt{-24}$ ، فإنّ $|z|$ يساوي:",
  [O('5', 5), O('25', 25), O(r'1+2\sqrt{6}', 1+2*sqrt(6)), O(r'2\sqrt{6}-1', 2*sqrt(6)-1)],
  r"$\sqrt{-24}=\sqrt{24}\,\sqrt{-1}=2\sqrt6\,i$ ، فالصورة القياسية $z=1+2\sqrt6\,i$" "\n"
  r"$|z|=\sqrt{1^2+\left(2\sqrt6\right)^2}=\sqrt{1+24}=5$",
  truth=Abs(1+sqrt(-24)), tag='المقياس والعمليات', lead=NOTE_I(19, 25)),
# [11a] 2024 #18: i^n x sqrt(-k), here the power written 4n + 1 with n a positive integer (earlier uses: f6q19 i^2022 sqrt(-64), f9q19 i^44 sqrt(-20),
# f15q19 i^50 sqrt(-k); published: the years 2023, 2025, m10q26 i^35 sqrt(-18), m1q27 sqrt(-50), u4e7q1 i^29 sqrt(-27)): i^(4n + 1) = i, sqrt(-28) = 2 sqrt7 i -> -2 sqrt7, a REAL negative answer;
# options = sign (i^(4n + 1) taken as -i) x real vs imaginary (sqrt(-28) taken as 2 sqrt7), as the model
Q('f38q20', U4[1], 'easy',
  r"إذا كان $n$ عددًا صحيحًا موجبًا، فإنّ ناتج $i^{4n+1}\times\sqrt{-28}$ هو:",
  [O(r'-2\sqrt{7}', -2*sqrt(7)), O(r'2\sqrt{7}', 2*sqrt(7)), O(r'2\sqrt{7}i', 2*sqrt(7)*I), O(r'-2\sqrt{7}i', -2*sqrt(7)*I)],
  r"$i^{4n+1}=\left(i^4\right)^n\cdot i=1\cdot i=i$ ، و $\sqrt{-28}=\sqrt{28}\,i=2\sqrt7\,i$" "\n"
  r"$i\left(2\sqrt7\,i\right)=2\sqrt7\,i^2=-2\sqrt7$",
  truth=lambda: (lambda v_: v_[0] if len(set(v_)) == 1 else None)([expand(I**(4*k_+1)*sqrt(-28)) for k_ in range(1, 6)]), tag='قوى i'),
# [12F] 2026 #20-21: shared stem z = -1 - i, w = -5 + i; this item asks z^2 + w^2, the SUM of two squares (2024 #21 z^2 - w^2; published squares: w^2,
# z^2 - w^2, (z - w)^2, (z + w)^2, (z + conj(w))^2, (conj z)^2, z^2 + w, z^2 - 2w, z^2 - iw, z^2 + conj(w)); options = real part (i^2 = -1 vs +1: 24 vs 28)
# x imaginary part (the middle terms 2abi kept or forgotten, the slip (a + b)^2 = a^2 + b^2: -8i vs 0)
Q('f38q21', U4[2], 'medium',
  r"ناتج $z^{2}+w^{2}$ بالصورة القياسية هو:",
  [O('24-8i', 24-8*I), O('28-8i', 28-8*I), O('24', 24), O('28', 28)],
  r"$z^2=(-1-i)^2=1+2i+i^2=2i$ ، $w^2=(-5+i)^2=25-10i+i^2=24-10i$" "\n" r"$z^2+w^2=2i+24-10i=24-8i$",
  truth=expand(Z38**2+W38**2), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=-1-i$ ، $w=-5+i$", 21, 22)),
# [12F] 2026 #20-21: shared stem z = -1 - i, w = -5 + i; this item asks iw/z, i times w, then divided by z (2026r #21 z/w; published quotients z/w, w/z,
# z/conj(w), z/conj(z), conj(z)/w, z/(1 + i), (z - w)/i, (z + w)/(2i), (z - w)/(z + w), never with i in the numerator); options = i^2 = -1 vs +1 in iw x
# multiplied by the conjugate of z (-1 + i) or by z itself (the denominator 2 kept), as f30q22
Q('f38q22', U4[2], 'medium',
  r"ناتج $\dfrac{iw}{z}$ بالصورة القياسية هو:",
  [O('3+2i', 3+2*I), O('2+3i', 2+3*I), O('-2+3i', -2+3*I), O('-3+2i', -3+2*I)],
  r"$iw=i(-5+i)=-5i+i^2=-1-5i$" "\n"
  r"$\dfrac{-1-5i}{-1-i}\cdot\dfrac{-1+i}{-1+i}=\dfrac{1-i+5i-5i^2}{1-i^2}=\dfrac{6+4i}{2}=3+2i$",
  truth=expand(simplify(I*W38/Z38)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12l] 2026r #25: |z1 z2| for two given numbers as a surd, here one factor PURELY IMAGINARY, z1 = -3i (|z1| = 3 read without a root), z2 = 2 - 4i:
# 3 x 2 sqrt5 = 6 sqrt5 (earlier uses: f19q23 |-1 + 2i| |3 + i| = 5 sqrt2, f27q23 |z1^2 z2|; published 10 sqrt2, 13 sqrt2, 4 sqrt5); options = list as the
# published use m8q25 (|z1|^2 + |z2|^2 under one root: sqrt29; the moduli added: 3 + 2 sqrt5; the root forgotten: 180)
Q('f38q23', U4[2], 'easy',
  r"إذا كان: $z_{1}=-3i$ ، $z_{2}=2-4i$ ، فإنّ $|z_{1}z_{2}|$ يساوي:",
  [O(r'6\sqrt{5}', 6*sqrt(5)), O(r'\sqrt{29}', sqrt(29)), O(r'3+2\sqrt{5}', 3+2*sqrt(5)), O('180', 180)],
  r"$|z_1|=|-3i|=3$ ، $|z_2|=\sqrt{2^2+(-4)^2}=\sqrt{20}=2\sqrt5$" "\n"
  r"$|z_1z_2|=|z_1|\,|z_2|=3\times2\sqrt5=6\sqrt5$",
  truth=Abs(expand((-3*I)*(2-4*I))), tag='المقياس والعمليات'),
# [12a1] 2023 #21 ((a^2 + b^2)/(a + bi) = p + qi -> ab): here a FACTOR 3 in the numerator, 3(a^2 + b^2)/(a + bi) = 6 + 9i, so the quotient is 3(a - bi)
# (earlier uses: f5q24 the denominator a + bi with -3 + 5i, f30q24 the denominator a - bi with -4 + 3i; published right sides 5 - 2i, 4 + 2i); options = sign
# (the quotient read as a + bi: 6) x the factor 3 kept or forgotten (a - bi = 6 + 9i: -54)
Q('f38q24', U4[2], 'medium',
  r"إذا كان: $\dfrac{3\left(a^{2}+b^{2}\right)}{a+bi}=6+9i$ ، حيث $a$ و $b$ عددان حقيقيان لا يساوي أيٌّ منهما الصفر، فإنّ قيمة $a\times b$ هي:",
  [O('-6', -6), O('6', 6), O('-54', -54), O('54', 54)],
  r"$\dfrac{3(a^2+b^2)}{a+bi}\cdot\dfrac{a-bi}{a-bi}=\dfrac{3(a^2+b^2)(a-bi)}{a^2+b^2}=3(a-bi)$" "\n"
  r"$3(a-bi)=6+9i \Rightarrow a-bi=2+3i \Rightarrow a=2$ ، $b=-3$ ، و $a\times b=-6$",
  truth=lambda: [s_[X]*s_[Y] for s_ in solve([re(expand((6+9*I)*(X+Y*I)-3*(X**2+Y**2))), im(expand((6+9*I)*(X+Y*I)-3*(X**2+Y**2)))], [X, Y], dict=True)
                 if s_[X] != 0][0], tag='تساوي عددين مركبين'),
# [bg4.3-4] BOOK gap (not in papers 1-30): the Cartesian equation of the circle |z - z0| = r, |z - 2 + 5i| = 3 -> (x - 2)^2 + (y + 5)^2 = 9; book S1 p. 181
# Ex 1, p. 189 ex 1-6; template 2026 #25 (a locus written from its centre and radius; f12q25 asks the centre and radius, f15q25 a point on the circle, f8q25
# the Cartesian form of a bisector); options = centre signs (2 - 5i read as -2 + 5i) x r^2 vs r on the right
Q('f38q25', U4[3], 'easy',
  r"المعادلة الديكارتية للمحل الهندسي: $|z-2+5i|=3$ هي:",
  [O(r'(x-2)^{2}+(y+5)^{2}=9', (x-2)**2+(y+5)**2-9, 'rel'), O(r'(x+2)^{2}+(y-5)^{2}=9', (x+2)**2+(y-5)**2-9, 'rel'),
   O(r'(x-2)^{2}+(y+5)^{2}=3', (x-2)**2+(y+5)**2-3, 'rel'), O(r'(x+2)^{2}+(y-5)^{2}=3', (x+2)**2+(y-5)**2-3, 'rel')],
  r"بوضع $z=x+iy$: $|(x-2)+(y+5)i|=3$" "\n"
  r"$\sqrt{(x-2)^2+(y+5)^2}=3 \Rightarrow (x-2)^2+(y+5)^2=9$",
  truth=lambda: expand((x+I*y-2+5*I)*(x-I*y-2-5*I))-9, tag='المعادلة الديكارتية لمحل هندسي'),
]
