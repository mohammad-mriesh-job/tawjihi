"""Full-year mock paper 22, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its
[code] (or [n22-<item>] for an idea no item of papers 1-20 uses) and names its model: 2026 = the 2008-generation paper
(items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2 (s = supplementary); E = expected (a 2008-book skill the
ministry has not asked yet), written with a ministry template and no harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import ode_gen_ok
from fy_helpers import *

a22 = Symbol('a', positive=True)

B22_1 = [
# ---------------- unit 5
# [i1] 2026 #28: integral of sin^2 x on [0, pi] = a pi (power reduction); here cos^2 4x on [pi/8, 3pi/8], a NONZERO lower limit (sin 8x
# vanishes at both limits; published: sin^2 x, sin^2 2x, sin^2 3x, sin^2(x/3), sin^2(x/4), cos^2 x, cos^2 2x, cos^2(x/2), cos^2 3x, all
# from 0); options = 2x2 grid: the 1/2 of the identity kept or dropped (1/4) x the lower limit subtracted or dropped (3/16, 3/8)
Q('f22q26', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{\frac{\pi}{8}}^{\frac{3\pi}{8}}«0»\,dx=a\pi$ ، فإنّ قيمة الثابت $a$ هي:", (r'\cos^{2}4x', cos(4*x)**2)),
  [O(r'\frac{1}{8}', R(1, 8)), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{3}{16}', R(3, 16)), O(r'\frac{3}{8}', R(3, 8))],
  r"$\cos^24x=\dfrac{1+\cos8x}{2}$ ، و $\displaystyle\int_{\frac{\pi}{8}}^{\frac{3\pi}{8}}\frac{1+\cos8x}{2}\,dx=\left[\frac x2+\frac{\sin8x}{16}\right]_{\frac{\pi}{8}}^{\frac{3\pi}{8}}=\left(\frac{3\pi}{16}+0\right)-\left(\frac{\pi}{16}+0\right)=\frac{\pi}{8}$" "\n"
  r"إذن $a\pi=\dfrac{\pi}{8}$ ، و $a=\dfrac18$",
  truth=ig(cos(4*x)**2, (x, pi/8, 3*pi/8))/pi, tag='تكامل باستعمال تقليص القوة'),
# [x1] 2026 #27: integral of 2^(2x+2)/ln 2 (the chain factor 2 = 2^1 absorbed in the exponent: 2^(2x+1)/(ln 2)^2);
# published: chain factors equal to the base or to its square (4^(4x-1), 2^(4x+3), 3^(3x+2), 5^(5x+2), 2^(2x+3)/ln 4) and
# the reciprocal 1/3 = 3^(-1) (f20q28); here the CUBE of the base, 2^(8x+1)/ln 2 with 8 = 2^3: dividing by 8 lowers the
# exponent by three, 2^(8x-2)/(ln 2)^2; options = the model's grid: the chain factor absorbed (8x - 2) or forgotten
# (8x + 1) x (ln 2)^2 or ln 2
Q('f22q27', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2^{8x+1}}{\ln 2}', 2**(8*x + 1)/log(2))),
  [A(r'\frac{2^{8x-2}}{(\ln 2)^{2}}+C', 2**(8*x - 2)/log(2)**2), A(r'\frac{2^{8x+1}}{(\ln 2)^{2}}+C', 2**(8*x + 1)/log(2)**2),
   A(r'\frac{2^{8x-2}}{\ln 2}+C', 2**(8*x - 2)/log(2)), A(r'\frac{2^{8x+1}}{\ln 2}+C', 2**(8*x + 1)/log(2))],
  r"$\displaystyle\int2^{8x+1}dx=\frac{2^{8x+1}}{8\ln2}=\frac{2^{8x+1}}{2^{3}\ln2}=\frac{2^{8x-2}}{\ln2}$" "\n"
  r"وبالقسمة على الثابت $\ln2$: الناتج $\dfrac{2^{8x-2}}{(\ln2)^2}+C$",
  truth=2**(8*x + 1)/log(2), tag='تكامل الاقتران الأسي'),
# [g2] 2024 #3: integral from 0 to a of 1/(a + x/2), the parameter cancels; published: 1/(a + x/k) for k = 2, 3, 4,
# 1/(a + 2x) on [0, 4a] (f1q28) and 5/(5a + x) on [0, 10a] (f11q28), all with +x; here the other sign, 4/(3a - x) on
# [0, 2a] (chain factor -1, ratio 3a : a, answer 4 ln 3); options as the model = two constants (right, the -1 of the chain
# factor lost: -4 ln 3) and two expressions in a (the value at the upper limit alone, -4 ln a; the lower-limit term alone,
# 4 ln 3a)
Q('f22q28', U5[1], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{2a}«0»\,dx\ ,\ a>0$ ، هي:", (r'\frac{4}{3a-x}', 4/(3*a - x))),
  [O(r'4\ln 3', 4*log(3)), O(r'-4\ln 3', -4*log(3)), O(r'-4\ln a', -4*log(a)), O(r'4\ln(3a)', 4*log(3*a))],
  r"$\displaystyle\int\frac{4}{3a-x}dx=-4\ln(3a-x)$ ، لأنّ عامل السلسلة $-1$" "\n"
  r"$\big[-4\ln(3a-x)\big]_0^{2a}=-4\ln a+4\ln(3a)=4\ln\dfrac{3a}{a}=4\ln3$",
  truth=lambda: simplify(expand_log(ig(4/(3*a22 - x), (x, 0, 2*a22)), force=True)), tag='التكامل المحدود: ناتج لوغاريتمي'),
# [b1] 2023 #4: integral of |linear| on an interval where the inside keeps one sign (no split needed); published: |x - 5|
# on [1, 3] (f5q27), |4x - 1| on [-2, 0] (f14q27), |2 - x|, |2x + 1|, all with an integer coefficient of x; here a
# fractional one, |x/2 - 3| on [0, 4] (x/2 - 3 < 0 there, so |x/2 - 3| = 3 - x/2); options = +-k pairs: the absolute value
# dropped (the negative) x the antiderivative of x/2 taken as x^2/2 (the 1/2 of the power rule lost: 12 - 8 = 4)
Q('f22q29', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{0}^{4}«0»\,dx$ هي:", (r'\left|\frac{x}{2}-3\right|', Abs(x/2 - 3))),
  [O('8', 8), O('-8', -8), O('4', 4), O('-4', -4)],
  r"على الفترة $[0,\,4]$ يكون $\dfrac x2-3\le-1<0$ ، إذن $\left|\dfrac x2-3\right|=3-\dfrac x2$" "\n"
  r"$\displaystyle\int_0^4\left(3-\frac x2\right)dx=\left[3x-\frac{x^2}{4}\right]_0^4=12-4=8$",
  truth=num(Integral(Abs(x/2 - 3), (x, 0, 4))), tag='التكامل المحدود: القيمة المطلقة'),
# [n22-30] NEW (not in papers 1-10; another form in f14q28): the velocity from the ACCELERATION and the initial velocity (every motion item of
# papers 1-20 starts from v(t) or from a v-t graph); source: 2008 book u5-l1 (motion in a straight line: v is an
# antiderivative of a, as s is of v) and the old-curriculum motion items; template 2024s #7 (the position from v and a
# start, here 'from rest' as the start): a(t) = 12 sin 2t from rest -> v(pi/3) = 9, where 'from rest' does NOT give C = 0
# (cos 0 = 1, so C = 6); options = 2x2 grid: the constant found from v(0) = 0 or taken as 0 x the sign of the
# antiderivative of sin kept or lost
Q('f22q30', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم بدءًا من السكون، ويُعطى تسارعه بالاقتران: $a(t)=«0»$ ، حيث $a$ تسارعه بالمتر لكل ثانية تربيع، و $t$ الزمن بالثواني، فإنّ سرعته المتجهة بالمتر لكل ثانية عندما $t=\frac{\pi}{3}$ هي:", (r'12\sin 2t', 12*sin(2*t))),
  [O('9', 9), O('3', 3), O('-9', -9), O('-3', -3)],
  r"$v(t)=\displaystyle\int12\sin2t\,dt=-6\cos2t+C$ ، والجسيم يبدأ من السكون: $v(0)=0 \Rightarrow -6+C=0 \Rightarrow C=6$" "\n"
  r"$v(t)=6-6\cos2t$ ، و $v\left(\dfrac\pi3\right)=6-6\cos\dfrac{2\pi}{3}=6+3=9$",
  truth=(lambda V_: (V_ - V_.subs(t, 0)).subs(t, pi/3))(ig(12*sin(2*t), t)), tag='الحركة: السرعة المتجهة من التسارع'),
# [l1] 2023 #7: (ln x)^4 / x -> (1/5)(ln x)^5 by u = ln x; published: the powers 2-6 of ln x and (ln 5x)^3 (f18q31), all
# positive powers in the numerator; here the power in the DENOMINATOR, 1/(x (ln x)^3) = u^(-3) du -> -1/(2 (ln x)^2);
# options = 2x2 grid: the sign of the new power -2 kept or lost x the power raised (-3 + 1 = -2) or moved the wrong way
# (-4)
Q('f22q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{1}{x(\ln x)^{3}}', 1/(x*log(x)**3))),
  [A(r'-\frac{1}{2(\ln x)^{2}}+C', -1/(2*log(x)**2)), A(r'\frac{1}{2(\ln x)^{2}}+C', 1/(2*log(x)**2)),
   A(r'-\frac{1}{4(\ln x)^{4}}+C', -1/(4*log(x)**4)), A(r'\frac{1}{4(\ln x)^{4}}+C', 1/(4*log(x)**4))],
  r"$u=\ln x \Rightarrow du=\dfrac1x\,dx$" "\n"
  r"$\displaystyle\int\frac{dx}{x(\ln x)^3}=\int u^{-3}\,du=\frac{u^{-2}}{-2}+C=-\frac{1}{2(\ln x)^2}+C$",
  truth=1/(x*log(x)**3), tag='التكامل بالتعويض: لوغاريتمات'),
# [r1] 2026 #32: sin^2 3x/cos^4 3x = tan^2 3x sec^2 3x; published (power, k): tan (2, 3) the model, (4, 3) f7q31, (3, 1/3)
# f16q31, (2, 1/2), (2, 4), (3, 2) and the cot form (2, 2); here the cot form with the power 3 and k = 1/4:
# cos^3(x/4)/sin^5(x/4) = cot^3(x/4) csc^2(x/4), u = cot(x/4), du = -(1/4) csc^2(x/4) dx, so -4 times u^4/4 = -cot^4(x/4)
# (a coefficient 1); options = 2x2 grid: the minus of the derivative of cot kept or lost x divided by the chain factor 1/4
# (times 4) or multiplied by it (1/16)
Q('f22q32', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\cos^{3}\frac{x}{4}}{\sin^{5}\frac{x}{4}}', cos(x/4)**3/sin(x/4)**5)),
  [A(r'-\cot^{4}\frac{x}{4}+C', -cot(x/4)**4), A(r'\cot^{4}\frac{x}{4}+C', cot(x/4)**4),
   A(r'-\frac{1}{16}\cot^{4}\frac{x}{4}+C', -cot(x/4)**4/16), A(r'\frac{1}{16}\cot^{4}\frac{x}{4}+C', cot(x/4)**4/16)],
  r"$\dfrac{\cos^3\frac x4}{\sin^5\frac x4}=\cot^3\dfrac x4\csc^2\dfrac x4$ ، و $u=\cot\dfrac x4 \Rightarrow du=-\dfrac14\csc^2\dfrac x4\,dx$" "\n"
  r"$\displaystyle-4\int u^3\,du=-u^4+C=-\cot^4\frac x4+C$",
  truth=cos(x/4)**3/sin(x/4)**5, tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [f1] 2026 #33: (x^2 + 3)/(x^3 + x) = 3/x - 2x/(x^2 + 1); published: (8x^2 + 14)/(x^3 + 7x) (f10q33), (16 - 2x^2)/(x^3 + 4x)
# (f17q33) and two denominators that factor by grouping (f1q33, f11q33), all asking the antiderivative; here another
# question on the same object, with the ministry's 'the antiderivative in a given form' stem (2025s #5):
# (3x^2 + 10)/(x^3 + 5x) = 2/x + x/(x^2 + 5) -> a ln|x| + b ln(x^2 + 5) + C, a + b = 5/2; options = 2x2 grid: b = B/2 (the
# 1/2 of the logarithm of x^2 + 5) or b = B x the sign of B right or reversed (B = A - 3)
Q('f22q33', U5[3], 'medium',
  F(r"إذا كان: $\displaystyle\int «0»\,dx=a\ln|x|+b\ln\left(x^{2}+5\right)+C$ ، فإنّ قيمة: $a+b$ هي:", (r'\frac{3x^{2}+10}{x^{3}+5x}', (3*x**2 + 10)/(x**3 + 5*x))),
  [O(r'\frac{5}{2}', R(5, 2)), O('3', 3), O(r'\frac{3}{2}', R(3, 2)), O('1', 1)],
  r"$\dfrac{3x^2+10}{x(x^2+5)}=\dfrac Ax+\dfrac{Bx}{x^2+5} \Rightarrow 3x^2+10=A(x^2+5)+Bx^2$ ، ومنها $5A=10 \Rightarrow A=2$ ، و $A+B=3 \Rightarrow B=1$" "\n"
  r"$\displaystyle\int\left(\frac2x+\frac{x}{x^2+5}\right)dx=2\ln|x|+\frac12\ln(x^2+5)+C$ ، إذن $a=2$ ، $b=\dfrac12$ ، و $a+b=\dfrac52$",
  truth=lambda: (lambda I_: I_.coeff(log(x)) + I_.coeff(log(x**2 + 5)))(expand(ig((3*x**2 + 10)/(x**3 + 5*x), x))),
  tag='التكامل بالكسور الجزئية: عامل تربيعي'),
# [n22-34] NEW (not in papers 1-10; another form in f19q34): by parts TWICE because of a polynomial factor of degree 2 (papers 1-20 repeat the
# parts only in the cyclic e^(ax) sin bx and use x^n only beside ln x); source: 2008 book u5-l4 (repeated integration by
# parts; the unit bank has x^2 e^x and x^2 cos x, indefinite); template 2023 #11 (a definite integral by parts with a
# numeric answer): the integral from 0 to 1 of x^2 e^(-x) = 2 - 5/e; options = 2x2 grid: the signs of the second round
# right (-e^(-x)(x^2 + 2x + 2)) or alternating as for e^x (-e^(-x)(x^2 - 2x + 2)) x the lower limit's value (-2 at x = 0)
# subtracted or dropped (taken as 0)
Q('f22q34', U5[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'x^{2}e^{-x}', x**2*exp(-x))),
  [O(r'2-\frac{5}{e}', 2 - 5/E), O(r'-\frac{5}{e}', -5/E), O(r'2-\frac{1}{e}', 2 - 1/E), O(r'-\frac{1}{e}', -1/E)],
  r"بالأجزاء: $u=x^2$ ، $dv=e^{-x}dx \Rightarrow v=-e^{-x}$: $\displaystyle\int x^2e^{-x}dx=-x^2e^{-x}+\int2xe^{-x}dx$" "\n"
  r"ثم $u=2x$ ، $dv=e^{-x}dx$: $\displaystyle\int2xe^{-x}dx=-2xe^{-x}+\int2e^{-x}dx=-2xe^{-x}-2e^{-x}$" "\n"
  r"$\Big[-e^{-x}\left(x^2+2x+2\right)\Big]_0^1=-\dfrac5e-(-2)=2-\dfrac5e$",
  truth=num(Integral(x**2*exp(-x), (x, 0, 1))), tag='التكامل بالأجزاء: تكرار التكامل'),
# [a10] E (expected; essay 2025 Q3a: 2 + sin x and y = 2 on [0, pi], washers), template 2026 #36: published 1 + 2 sin x on
# [0, pi] (f10q36), 3 - 2 sin x on [0, pi] (f12q36), 1 + cos x on [-pi/2, pi/2] (u5e16q11), all with the inner x; here a
# chain factor inside, 3 + sin 2x and y = 3 over [0, pi/2] (the first hump; limits from sin 2x = 0, not printed):
# V = pi times the integral of 6 sin 2x + sin^2 2x = 6pi + pi^2/4; options as a9/a10: (f - g)^2 instead of f^2 - g^2
# (pi^2/4), pi forgotten (6 + pi/4), the inner disc not subtracted (6pi + 19pi^2/4)
Q('f22q35', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'3+\sin 2x', 3 + sin(2*x)), (r'3', Integer(3))),
  [O(r'6\pi+\frac{\pi^{2}}{4}', 6*pi + pi**2/4), O(r'\frac{\pi^{2}}{4}', pi**2/4), O(r'6+\frac{\pi}{4}', 6 + pi/4),
   O(r'6\pi+\frac{19\pi^{2}}{4}', 6*pi + 19*pi**2/4)],
  r"$3+\sin2x=3 \Rightarrow \sin2x=0$ ، فالمنطقة على $\left[0,\frac\pi2\right]$ ، و $V=\pi\displaystyle\int_0^{\pi/2}\left((3+\sin2x)^2-3^2\right)dx=\pi\int_0^{\pi/2}(6\sin2x+\sin^22x)\,dx$" "\n"
  r"$V=\pi\left(6+\dfrac\pi4\right)=6\pi+\dfrac{\pi^2}{4}$",
  truth=pi*ig((3 + sin(2*x))**2 - 9, (x, 0, pi/2)),
  figure=figure('f22q35', bare_area([(3 + sin(2*x), '#1f5fbf'), (Integer(3) + 0*x, '#d04a1a')], [(3 + sin(2*x), Integer(3) + 0*x, 0, pi/2)],
                                    (-0.9, 3.7), (-0.7, 4.9), [(0.35, 4.25, r'$f(x)$', '#1f5fbf'), (1.95, 3.15, r'$g(x)$', '#d04a1a')]), 3.8, 2.8),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [n22-36] NEW (not in papers 1-10; another form in f19q35): the volume of a SPHERE as a solid of revolution, the region between the semicircle
# y = sqrt(9 - x^2) and the x-axis about the x-axis (the volume items of papers 1-20 revolve sqrt(g) with a log, exp or
# polynomial g from a figure, or washers); source: 2008 book u5-l5 (the volume of a sphere or a cone found by revolution);
# template 2026 #36 (the limits are the zeros of f, not printed): -3 and 3 -> 36 pi (= (4/3) pi 3^3); options = 2x2 grid:
# the whole interval [-3, 3] or only [0, 3] (a hemisphere, 18 pi, as if the region started at the y-axis) x pi kept or
# forgotten
Q('f22q36', U5[5], 'easy',
  F(r"حجم المُجسَّم الناتج من دوران المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ حول المحور $x$ (بالوحدات المكعبة) هو:", (r'\sqrt{9-x^{2}}', sqrt(9 - x**2))),
  [O(r'36\pi', 36*pi), O(r'18\pi', 18*pi), O('36', 36), O('18', 18)],
  r"$\sqrt{9-x^2}=0 \Rightarrow x=\pm3$ ، فالمنطقة على $[-3,\,3]$ ، ودورانها يُعطي كرة نصف قطرها $3$" "\n"
  r"$V=\pi\displaystyle\int_{-3}^{3}\left(9-x^2\right)dx=\pi\left[9x-\frac{x^3}{3}\right]_{-3}^{3}=\pi(18+18)=36\pi$",
  truth=(lambda r_: pi*ig(sqrt(9 - x**2)**2, (x, min(r_), max(r_))))(solve(9 - x**2, x)),
  tag='الحجوم الدورانية: حجم الكرة'),
# [e1] 2026 #37: dy/dx = 1/(sin^2 x cos^2 y), separable, the power reduction on one side; published: always on the y side (cos^2 y or sin^2 y
# with csc^2 x, sec^2 x, sec x tan x, csc x cot x, sin x, cos x; on both sides sin^2 x/cos^2 y in n5q16); here the power reduction on the X side
# only and a basic integral on the y side: dy/dx = cos^2 x/cos y -> cos y dy = cos^2 x dx -> sin y = x/2 + (1/4) sin 2x + C; options = the model's
# grid: 1/4 vs 1/2 on sin 2x (the 1/2 of the integral of cos 2x forgotten) x the sign of the sin 2x term (cos^2 x taken as (1 - cos 2x)/2)
IndexQ('f22q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ هو:", (r'\frac{\cos^{2}x}{\cos y}', cos(x)**2/cos(y))),
  [O(r'\sin y=\frac{1}{2}x+\frac{1}{4}\sin 2x+C', sin(y) - x/2 - sin(2*x)/4 - Cc, 'rel'), O(r'\sin y=\frac{1}{2}x-\frac{1}{4}\sin 2x+C', sin(y) - x/2 + sin(2*x)/4 - Cc, 'rel'),
   O(r'\sin y=\frac{1}{2}x+\frac{1}{2}\sin 2x+C', sin(y) - x/2 - sin(2*x)/2 - Cc, 'rel'), O(r'\sin y=\frac{1}{2}x-\frac{1}{2}\sin 2x+C', sin(y) - x/2 + sin(2*x)/2 - Cc, 'rel')],
  r"$\cos y\,dy=\cos^2x\,dx$ ، و $\cos^2x=\dfrac{1+\cos2x}{2}$" "\n"
  r"$\displaystyle\int\cos y\,dy=\int\frac{1+\cos2x}{2}\,dx \Rightarrow \sin y=\frac12x+\frac14\sin2x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, cos(x)**2/cos(y))), tag='المعادلات التفاضلية: الحل العام'),
]
