"""Full-year mock paper 37, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md)."""
from s2_helpers import *
from fy_helpers import *

T37f = Function('T')


B37_1 = [
# ---------------- unit 5
# [bg5.1-8] BOOK gap (not in papers 1-30): an even power 4 by power reduction twice, sin^4 x = ((1 - cos 2x)/2)^2 =
# 3/8 - (1/2)cos 2x + (1/8)cos 4x; book S2 p. 14 check a, p. 37; template 2026 #28: the integral of sin^2 x on [0, pi] = a pi
# -> a (papers 1-30 reduce a square once: f9q28, f15q27, f22q26); here sin^4 x on [0, pi] (sin 2x and sin 4x vanish at both
# limits) = 3pi/8; options = list of values of one kind: 3/8, the cos^2 2x term dropped (1/4), cos^2 2x taken as 1 instead
# of reduced a second time (1/2), the (1/2)^2 of the square taken as 1/2 (3/4)
Q('f37q26', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{\pi}«0»\,dx=a\pi$ ، فإنّ قيمة الثابت $a$ هي:", (r'\sin^{4}x', sin(x)**4)),
  [O(r'\frac{3}{8}', R(3, 8)), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{2}', R(1, 2)), O(r'\frac{3}{4}', R(3, 4))],
  r"$\sin^4x=\left(\dfrac{1-\cos2x}{2}\right)^2=\dfrac{1-2\cos2x+\cos^22x}{4}$ ، و $\cos^22x=\dfrac{1+\cos4x}{2}$" "\n"
  r"$\sin^4x=\dfrac38-\dfrac12\cos2x+\dfrac18\cos4x$ ، و $\displaystyle\int_0^{\pi}\sin^4x\,dx=\left[\frac38x-\frac14\sin2x+\frac{1}{32}\sin4x\right]_0^{\pi}=\frac{3\pi}{8}$ ، إذن $a=\dfrac{3}{8}$",
  truth=ig(sin(x)**4, (x, 0, pi))/pi, tag='تكامل باستعمال تقليص القوة'),
# [t4] 2024 #1: integral of 3^(-x) + sin(-x); earlier uses: f1q26 (6^(-x) + sin(-x)), f16q26 (10^(-x) - sin(-x)), f23q27
# (7^(-x) + sec^2(-x)), unit exams 2^(-x) + cos(-x), 5^(-x) - cos(-x) (the trig part always ONE function of -x: sin, cos or
# sec^2); here a PRODUCT of two trig functions of -x, sec(-x) tan(-x) = -sec x tan x (an even times an odd function), beside
# 4^(-x) (a base this pattern has not used); options = the model's grid: the inner -1 used or forgotten in both terms x ln 4
# in the denominator or missing
Q('f37q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'4^{-x}+\sec(-x)\tan(-x)', 4**(-x) + sec(-x)*tan(-x))),
  [A(r'-\frac{4^{-x}}{\ln 4}-\sec x+C', -4**(-x)/log(4) - sec(x)), A(r'\frac{4^{-x}}{\ln 4}+\sec x+C', 4**(-x)/log(4) + sec(x)),
   A(r'-4^{-x}-\sec x+C', -4**(-x) - sec(x)), A(r'4^{-x}+\sec x+C', 4**(-x) + sec(x))],
  r"$\displaystyle\int4^{-x}dx=\frac{4^{-x}}{-\ln4}$ ، و $\displaystyle\int\sec(-x)\tan(-x)\,dx=\frac{\sec(-x)}{-1}=-\sec x$" "\n"
  r"الناتج: $-\dfrac{4^{-x}}{\ln4}-\sec x+C$",
  truth=4**(-x) + sec(-x)*tan(-x), tag='تكامل الاقتران الأسي'),
# [x3] 2025s #1: integral of 3 sqrt(x) - 2^(-x); earlier uses: f9q27 (5 x^(1/4) + 7^(-x)), f18q26 (5 x^(2/3) - 8^(-x)), f28q27
# (4 x^(-1/3) + 6^(-x)) (a root alone, in the numerator or in the denominator); here the root MULTIPLIED by x, 7x cbrt(x) =
# 7x^(4/3) (the exponents add before the power rule), minus 5^(-x) (a base this pattern has not used); options = the model's
# grid: 7 divided by the new exponent 7/3 (3) or multiplied by it (49/3) x the sign of the exponential term (the chain factor
# -1 of -x used or dropped)
Q('f37q28', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'7x\sqrt[3]{x}-5^{-x}', 7*x*x**R(1, 3) - 5**(-x))),
  [A(r'3\sqrt[3]{x^{7}}+\frac{5^{-x}}{\ln 5}+C', 3*(x**7)**R(1, 3) + 5**(-x)/log(5)),
   A(r'3\sqrt[3]{x^{7}}-\frac{5^{-x}}{\ln 5}+C', 3*(x**7)**R(1, 3) - 5**(-x)/log(5)),
   A(r'\frac{49}{3}\sqrt[3]{x^{7}}+\frac{5^{-x}}{\ln 5}+C', R(49, 3)*(x**7)**R(1, 3) + 5**(-x)/log(5)),
   A(r'\frac{49}{3}\sqrt[3]{x^{7}}-\frac{5^{-x}}{\ln 5}+C', R(49, 3)*(x**7)**R(1, 3) - 5**(-x)/log(5))],
  r"$7x\sqrt[3]{x}=7x^{1+\frac13}=7x^{\frac43}$ ، و $\displaystyle\int7x^{\frac43}dx=7\cdot\frac{x^{\frac73}}{\frac73}=3x^{\frac73}=3\sqrt[3]{x^7}$" "\n"
  r"$\displaystyle\int-5^{-x}dx=-\frac{5^{-x}}{-\ln5}=\frac{5^{-x}}{\ln5}$ ، الناتج: $3\sqrt[3]{x^7}+\dfrac{5^{-x}}{\ln5}+C$",
  truth=7*x*x**R(1, 3) - 5**(-x), tag='تكامل الاقتران الأسي'),
# [x6] 2025 #5: (e/2)^(2 - x) on [0, 2], ln(e/2) = 1 - ln 2; earlier uses: f4q26 ((5/e)^(2 - x)), f11q26 ((6/e)^x), f21q28
# ((e/4)^x), unit exams (e/3)^(1 - x) (all four combinations of e/k or k/e with c - x or x, the logarithm always 1 - ln k or
# ln k - 1); here e SQUARED over k, (e^2/5)^(1 - x) on [0, 1]: ln(e^2/5) = 2 - ln 5; options = 2x2 grid: the logarithm of the
# base 2 - ln 5 or the model's habit 1 - ln 5 (ln e^2 read as 1) x the sign (the chain factor -1 of 1 - x kept or dropped)
Q('f37q29', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'\left(\frac{e^{2}}{5}\right)^{1-x}', (E**2/5)**(1 - x))),
  [O(r'\frac{e^{2}-5}{10-5\ln 5}', (E**2 - 5)/(10 - 5*log(5))), O(r'\frac{e^{2}-5}{5-5\ln 5}', (E**2 - 5)/(5 - 5*log(5))),
   O(r'\frac{5-e^{2}}{10-5\ln 5}', (5 - E**2)/(10 - 5*log(5))), O(r'\frac{5-e^{2}}{5-5\ln 5}', (5 - E**2)/(5 - 5*log(5)))],
  r"$\ln\dfrac{e^2}{5}=\ln e^2-\ln5=2-\ln5$ ، و $\displaystyle\int\left(\frac{e^2}{5}\right)^{1-x}dx=\frac{\left(\frac{e^2}{5}\right)^{1-x}}{-(2-\ln5)}+C$" "\n"
  r"$\left[\dfrac{-\left(\frac{e^2}{5}\right)^{1-x}}{2-\ln5}\right]_0^1=\dfrac{-1+\frac{e^2}{5}}{2-\ln5}=\dfrac{e^2-5}{10-5\ln5}$",
  truth=ig((E**2/5)**(1 - x), (x, 0, 1)), tag='التكامل المحدود للاقتران الأسي'),
# [i4] 2023s #3: tan^2 2x - sec^2 2x collapses to -1; earlier uses: f10q27 (cot^2(x/3) - csc^2(x/3)), f18q27 (2x + tan^2 5x -
# sec^2 5x), u5e16q1 (tan^2(x/2) - sec^2(x/2)), n7q3 (cot^2 4x - csc^2 4x) (always written as a difference of squares that gives
# -1); here the difference FACTORED, (csc 3x - cot 3x)(csc 3x + cot 3x) = csc^2 3x - cot^2 3x = +1 (the row's order csc^2 - cot^2,
# unused so far); options = 2x2 grid: the product read as the difference of squares or as the sum csc^2 3x + cot^2 3x
# (= 2csc^2 3x - 1) x the identity 1 + cot^2 = csc^2 with the right or the wrong sign
Q('f37q30', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int«0»\,dx$ هو:", (r'(\csc 3x-\cot 3x)(\csc 3x+\cot 3x)', (csc(3*x) - cot(3*x))*(csc(3*x) + cot(3*x)))),
  [A(r'x+C', x), A(r'-x+C', -x), A(r'-\frac{2}{3}\cot 3x-x+C', -R(2, 3)*cot(3*x) - x), A(r'-\frac{2}{3}\cot 3x+x+C', -R(2, 3)*cot(3*x) + x)],
  r"$(\csc3x-\cot3x)(\csc3x+\cot3x)=\csc^23x-\cot^23x$ ، ومن $1+\cot^2\theta=\csc^2\theta$: $\csc^23x-\cot^23x=1$" "\n"
  r"$\displaystyle\int1\,dx=x+C$",
  truth=(csc(3*x) - cot(3*x))*(csc(3*x) + cot(3*x)), tag='تكامل باستعمال متطابقات فيثاغورس'),
# [bg5.2-4] BOOK gap (not in papers 1-30): a leftover even power with a quadratic inner, x^3 = x^2 . x with x^2 = u - 4;
# book S2 p. 31 Ex 2.2, p. 32 check b, p. 42 ex 21; template 2026r #9 (d1: x sqrt(x + c), the leftover x written as u - c):
# here x^3/sqrt(x^2 + 4) on [0, sqrt 5] (u = x^2 + 4 from 4 to 9) -> 7/3 (f11q35, f21q35 have x alone over the root, nothing
# left over); options = 2x2 grid: the 1/2 of du = 2x dx kept or lost x x^2 = u - 4 or u + 4
Q('f37q31', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\sqrt{5}}«0»\,dx$ هي:", (r'\frac{x^{3}}{\sqrt{x^{2}+4}}', x**3/sqrt(x**2 + 4))),
  [O(r'\frac{7}{3}', R(7, 3)), O(r'\frac{14}{3}', R(14, 3)), O(r'\frac{31}{3}', R(31, 3)), O(r'\frac{62}{3}', R(62, 3))],
  r"$u=x^2+4 \Rightarrow du=2x\,dx$ ، و $x^2=u-4$ ، والحدود: $x=0\to u=4$ ، $x=\sqrt5\to u=9$" "\n"
  r"$\displaystyle\int_0^{\sqrt5}\frac{x^2\cdot x}{\sqrt{x^2+4}}\,dx=\frac12\int_4^9\frac{u-4}{\sqrt u}\,du=\frac12\left[\frac23u^{\frac32}-8u^{\frac12}\right]_4^9=\frac12\left((18-24)-\left(\frac{16}{3}-16\right)\right)=\frac73$",
  truth=ig(x**3/sqrt(x**2 + 4), (x, 0, sqrt(5))), tag='التكامل المحدود بالتعويض'),
# [bg5.2-7] BOOK gap (not in papers 1-30): an odd power of cot alone, cot^3 x = cot x csc^2 x - cot x -> -(1/2)cot^2 x - ln|sin x|;
# book S2 pp. 37-38 Ex 6.1, p. 39 check b, p. 104 test 31; template 2025 #9 (r5: tan^n x sec^2 x on [0, pi/3], definite): here
# cot^3 x on [pi/6, pi/2] = 3/2 - ln 2 (r1 and r5 items always carry sec^2 x or csc^2 x; n5q9 is the indefinite tan^3 x);
# options = list: the right value, the sign of the integral of cot x (3/2 + ln 2), the -cot x term dropped (3/2), the power
# rule on cot as if csc^2 x were there (9/4)
Q('f37q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{\frac{\pi}{6}}^{\frac{\pi}{2}}«0»\,dx$ هي:", (r'\cot^{3}x', cot(x)**3)),
  [O(r'\frac{3}{2}-\ln 2', R(3, 2) - log(2)), O(r'\frac{3}{2}+\ln 2', R(3, 2) + log(2)), O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{9}{4}', R(9, 4))],
  r"$\cot^3x=\cot x\left(\csc^2x-1\right)=\cot x\csc^2x-\cot x$ ، و $\displaystyle\int\cot x\csc^2x\,dx=-\frac{\cot^2x}{2}$ (بالتعويض $u=\cot x$)" "\n"
  r"$\displaystyle\int_{\frac{\pi}{6}}^{\frac{\pi}{2}}\cot^3x\,dx=\left[-\frac{\cot^2x}{2}-\ln|\sin x|\right]_{\frac{\pi}{6}}^{\frac{\pi}{2}}=0-\left(-\frac32-\ln\frac12\right)=\frac32-\ln2$",
  truth=ig(cot(x)**3, (x, pi/6, pi/2)), tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [bg5.3-5] BOOK gap (not in papers 1-30): the substitution u = x^2, then partial fractions; book S2 p. 57 challenge 39
# (x/(16x^4 - 1)); template 2026r #7 (f2: two distinct linear factors): here x/(x^4 - 9) -> (1/2) integral of du/((u - 3)(u + 3))
# = (1/12) ln|(x^2 - 3)/(x^2 + 3)| + C (f15q34, f28q34 use u = x^2 only before integration by parts); options = 2x2 grid: the 1/2
# of du = 2x dx kept (1/12) or lost (1/6) x the ratio in place or inverted
Q('f37q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x}{x^{4}-9}', x/(x**4 - 9))),
  [A(r'\frac{1}{12}\ln\left|\frac{x^{2}-3}{x^{2}+3}\right|+C', log((x**2 - 3)/(x**2 + 3))/12),
   A(r'\frac{1}{12}\ln\left|\frac{x^{2}+3}{x^{2}-3}\right|+C', log((x**2 + 3)/(x**2 - 3))/12),
   A(r'\frac{1}{6}\ln\left|\frac{x^{2}-3}{x^{2}+3}\right|+C', log((x**2 - 3)/(x**2 + 3))/6),
   A(r'\frac{1}{6}\ln\left|\frac{x^{2}+3}{x^{2}-3}\right|+C', log((x**2 + 3)/(x**2 - 3))/6)],
  r"$u=x^2 \Rightarrow du=2x\,dx$: $\displaystyle\int\frac{x}{x^4-9}\,dx=\frac12\int\frac{du}{u^2-9}=\frac12\int\frac{du}{(u-3)(u+3)}$" "\n"
  r"$\dfrac{1}{(u-3)(u+3)}=\dfrac{\frac16}{u-3}-\dfrac{\frac16}{u+3}$ ، إذن الناتج $\dfrac{1}{12}\ln\left|\dfrac{u-3}{u+3}\right|+C=\dfrac{1}{12}\ln\left|\dfrac{x^2-3}{x^2+3}\right|+C$",
  truth=x/(x**4 - 9), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [bg5.4-4] BOOK gap (not in papers 1-30): (ln x)^2 by parts twice; book S2 p. 71 HOTS 42; template 2023 #9 (h2: by parts with
# u = ln x, indefinite): here the integral of (ln x)^2 (u = (ln x)^2, dv = dx; then the integral of ln x by parts again) ->
# x(ln x)^2 - 2x ln x + 2x + C (f9q34, f13q34 take one round on ln x); options = 2x2 grid of signs: the minus before the first
# integral kept or lost x the minus of the second round kept or lost
Q('f37q34', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'(\ln x)^{2}', log(x)**2)),
  [A(r'x(\ln x)^{2}-2x\ln x+2x+C', x*log(x)**2 - 2*x*log(x) + 2*x), A(r'x(\ln x)^{2}+2x\ln x-2x+C', x*log(x)**2 + 2*x*log(x) - 2*x),
   A(r'x(\ln x)^{2}-2x\ln x-2x+C', x*log(x)**2 - 2*x*log(x) - 2*x), A(r'x(\ln x)^{2}+2x\ln x+2x+C', x*log(x)**2 + 2*x*log(x) + 2*x)],
  r"بالأجزاء: $u=(\ln x)^2$ ، $dv=dx \Rightarrow du=\dfrac{2\ln x}{x}\,dx$ ، $v=x$: $\displaystyle\int(\ln x)^2dx=x(\ln x)^2-2\int\ln x\,dx$" "\n"
  r"ومرة ثانية: $\displaystyle\int\ln x\,dx=x\ln x-x$ ، إذن الناتج $x(\ln x)^2-2x\ln x+2x+C$",
  truth=log(x)**2, tag='التكامل بالأجزاء: تكرار التكامل'),
# [a7] E (expected; essays 2023 Q2b, 2024 Q2b, 2024s Q2b), template 2025 #3: the area between two curves read from a figure
# without numbers; earlier uses: f2q36, f4q36, f12q35, f14q36 (a parabola and a line), f7q36 (a cubic and a line), f29q35 (two
# parabolas); here the family of the 2023s essay Q2b, a parabola and k/x^2 (the essay's own integrand 10 - x^2 - 9/x^2 on [1, 3] is not
# reused): 17 - x^2 above 16/x^2, the limits from x^4 - 17x^2 + 16 = 0 (x = 1, 4; the mirror region on the left is drawn, not shaded) -> 18;
# options = list: the area (18), both regions counted (36), the upper curve alone (30), the integral of 16/x^2 with its sign lost (42)
Q('f37q35', U5[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'17-x^{2}', 17 - x**2), (r'\frac{16}{x^{2}}', 16/x**2)),
  [O('18', 18), O('36', 36), O('30', 30), O('42', 42)],
  r"التقاطع: $17-x^2=\dfrac{16}{x^2} \Rightarrow x^4-17x^2+16=0 \Rightarrow (x^2-1)(x^2-16)=0$ ، والمنطقة المُظلَّلة يمين المحور $y$: $x=1\ ,\ x=4$" "\n"
  r"$\displaystyle\int_1^4\left(17-x^2-\frac{16}{x^2}\right)dx=\left[17x-\frac{x^3}{3}+\frac{16}{x}\right]_1^4=\left(68-\frac{64}{3}+4\right)-\left(17-\frac13+16\right)=18$",
  truth=(lambda r_: integrate(17 - x**2 - 16/x**2, (x, min(r_), max(r_))))([s_ for s_ in solve(17 - x**2 - 16/x**2, x) if s_ > 0]),
  figure=figure('f37q35', bare_fill([(17 - x**2, '#1f5fbf'), (16/x**2, '#d04a1a')], (17 - x**2, 16/x**2, 1, 4), (-5.3, 5.3), (-2.3, 19.0),
                                    [(-4.9, 8.0, r'$f(x)$', '#1f5fbf'), (4.15, 1.9, r'$g(x)$', '#d04a1a')]), 3.6, 3.4),
  tag='المساحة بين منحنيين'),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36: washers from a figure; earlier uses:
# f3q36 (x^2 and y = 1), f5q36 (x and 1/x, x = 2), f6q36 (2x - x^2 and x^2), f16q36 (sqrt x and y = 1, x = 4), f27q35 (e^x and
# e^(-x), x = 1) (algebraic or exponential pairs; the trig washers of a10 revolve c + sin x about a line y = c); here two TRIG
# curves, cos x above sin x from the y-axis to their meeting point x = pi/4 (not printed): pi times the integral of
# cos^2 x - sin^2 x = cos 2x -> pi/2; options = list: pi/2, the 1/2 of the integral of cos 2x lost (pi), the radii not squared
# (pi(sqrt 2 - 1)), (f - g)^2 instead of f^2 - g^2 (pi^2/4 - pi/2)
Q('f37q36', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'\cos x', cos(x)), (r'\sin x', sin(x))),
  [O(r'\frac{\pi}{2}', pi/2), O(r'\pi', pi), O(r'\pi(\sqrt{2}-1)', pi*(sqrt(2) - 1)), O(r'\frac{\pi^{2}}{4}-\frac{\pi}{2}', pi**2/4 - pi/2)],
  r"التقاطع: $\cos x=\sin x \Rightarrow \tan x=1 \Rightarrow x=\dfrac{\pi}{4}$ ، والمنطقة من المحور $y$ ($x=0$) إلى $x=\dfrac{\pi}{4}$ ، وفيها $\cos x\ge\sin x$" "\n"
  r"$V=\pi\displaystyle\int_0^{\frac{\pi}{4}}\left(\cos^2x-\sin^2x\right)dx=\pi\int_0^{\frac{\pi}{4}}\cos2x\,dx=\pi\left[\frac{\sin2x}{2}\right]_0^{\frac{\pi}{4}}=\frac{\pi}{2}$",
  truth=pi*ig(cos(x)**2 - sin(x)**2, (x, 0, [s_ for s_ in solve(cos(x) - sin(x), x) if 0 < s_ < pi/2][0])),
  figure=figure('f37q36', bare_fill([(cos(x), '#1f5fbf'), (sin(x), '#d04a1a')], (cos(x), sin(x), 0, pi/4), (-0.9, 3.5), (-0.45, 1.42),
                                    [(-0.85, 1.08, r'$f(x)$', '#1f5fbf'), (1.75, 1.08, r'$g(x)$', '#d04a1a')]), 3.8, 2.6),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [bg5.6-1] BOOK gap (not in papers 1-30): a linear-relaxation model dT/dt = a - bT, T = a/b + Ce^(-bt) (the y side of the
# papers' separable items is y or a power of y alone); book S2 p. 89 PotD, p. 101 ex 25-26; template 2026r #12 (separable,
# through a point; a context and the value at a time as the 2025 essay Q3b): here an electric water heater, dT/dt = 30 - 0.5T,
# T(0) = 20 -> T = 60 - 40e^(-0.5t), T(2) = 60 - 40e^(-1) (contexts used: populations, medicine kA, a cooling cup with a given
# rate T'(t)); options = 2x2 grid: the chain factor -0.5 of 30 - 0.5T divided (e^(-0.5t)) or multiplied (e^(-2t): e^(-4)) x
# the constant fitted (60 + C = 20: C = -40) or taken as the initial value (+20)
Q('f37q37', U5[6], 'hard',
  r"يُسخَّن الماء في سخّان كهربائي، فتتغيّر درجة حرارة الماء $T$ (بالسلسيوس) بعد $t$ دقيقة من تشغيل السخّان وفق المعادلة التفاضلية: $\dfrac{dT}{dt}=30-0.5T$. إذا كانت درجة حرارة الماء لحظة تشغيل السخّان $20^{\circ}\text{C}$ ، فإنّ درجة حرارته (بالسلسيوس) بعد دقيقتين تساوي:",
  [O(r'60-40e^{-1}', 60 - 40*exp(-1)), O(r'60-40e^{-4}', 60 - 40*exp(-4)), O(r'60+20e^{-1}', 60 + 20*exp(-1)), O(r'60+20e^{-4}', 60 + 20*exp(-4))],
  r"$\dfrac{dT}{30-0.5T}=dt \Rightarrow \dfrac{\ln|30-0.5T|}{-0.5}=t+C_1 \Rightarrow 30-0.5T=Ae^{-0.5t} \Rightarrow T=60+Ce^{-0.5t}$" "\n"
  r"$T(0)=20 \Rightarrow 60+C=20 \Rightarrow C=-40$ ، إذن $T(t)=60-40e^{-0.5t}$ ، و $T(2)=60-40e^{-1}$",
  truth=dsolve(Eq(T37f(t).diff(t), 30 - T37f(t)/2), T37f(t), ics={T37f(0): 20}).rhs.subs(t, 2), tag='المعادلات التفاضلية: الحل الخاص'),
]
