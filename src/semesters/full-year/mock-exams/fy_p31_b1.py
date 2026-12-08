"""Full-year mock paper 31, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask (BOOK_GAPS.md, [bg<lesson>-<n>]),
written with a ministry template and no harder than the ministry items of its lesson."""
from s2_helpers import *
from fy_helpers import *

k31b = Symbol('k', positive=True)
a31b = Symbol('a', positive=True)

B31_1 = [
# ---------------- unit 5
# [c1] 2026 #29: dy/dx = e^(3x) - e^(-x) is the slope of a curve through (0, c) -> the curve; earlier uses: f7q28 (e^(5x) - e^(-x)),
# f11q29 (4x - e^(-x)), f26q30 (e^(x/2) + e^(-2x)), always one growing term; here BOTH terms decay, 4e^(-2x) - e^(-x) through (0, 4):
# both antiderivatives change sign (4 divided by -2, and -1 divided by -1), y = -2e^(-2x) + e^(-x) + 5; options = 2x2 grid of the two sign
# traps (the grid of 2026 #34, one sign per term): the sign of the e^(-2x) term x the sign of the e^(-x) term, each row with the constant
# its own working gives (5, 1, 7, 3)
IndexQ('f31q26', U5[1], 'medium',
  F(r"يُمثّل الاقتران: $\dfrac{dy}{dx}=«0»$ ميل المماس لمنحنى الاقتران $y$. إذا كان منحنى $y$ يمرّ بالنقطة $(0,\,4)$ ، فإنّ قاعدة الاقتران $y$ هي:", (r'4e^{-2x}-e^{-x}', 4*exp(-2*x) - exp(-x))),
  [O(r'y=-2e^{-2x}+e^{-x}+5', -2*exp(-2*x) + exp(-x) + 5, 'eq'), O(r'y=2e^{-2x}+e^{-x}+1', 2*exp(-2*x) + exp(-x) + 1, 'eq'),
   O(r'y=-2e^{-2x}-e^{-x}+7', -2*exp(-2*x) - exp(-x) + 7, 'eq'), O(r'y=2e^{-2x}-e^{-x}+3', 2*exp(-2*x) - exp(-x) + 3, 'eq')],
  r"$y=\displaystyle\int\left(4e^{-2x}-e^{-x}\right)dx=\frac{4e^{-2x}}{-2}-\frac{e^{-x}}{-1}+C=-2e^{-2x}+e^{-x}+C$" "\n"
  r"$y(0)=-2+1+C=4 \Rightarrow C=5$ ، إذن $y=-2e^{-2x}+e^{-x}+5$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, 4*exp(-2*x) - exp(-x), 0, 4)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [bg5.1-7] BOOK gap (not in papers 1-30): read the angle-sum formula backwards before integrating, cos 4x cos x - sin 4x sin x =
# cos(4x + x) = cos 5x; book S2 p. 25 ex 55 (the integral of cos x cos 3x minus the integral of sin x sin 3x on [0, pi/4]); template 2026 #28
# (an identity first, then the integral) with the grid of 2026 #26 (the identity x the coefficient divided or multiplied); the u2 item
# f22q5 collapses sin(A - B) without an integral, f14q30 and f21q29 integrate after product-to-sum; options = 2x2 grid: cos(A + B) = cos 5x
# or the minus read as cos(A - B) = cos 3x x the chain factor divided (1/5, 1/3) or multiplied (5, 3)
Q('f31q27', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\cos 4x\cos x-\sin 4x\sin x', cos(4*x)*cos(x) - sin(4*x)*sin(x))),
  [A(r'\frac{1}{5}\sin 5x+C', sin(5*x)/5), A(r'5\sin 5x+C', 5*sin(5*x)),
   A(r'\frac{1}{3}\sin 3x+C', sin(3*x)/3), A(r'3\sin 3x+C', 3*sin(3*x))],
  r"$\cos A\cos B-\sin A\sin B=\cos(A+B)$ ، إذن $\cos4x\cos x-\sin4x\sin x=\cos(4x+x)=\cos5x$" "\n"
  r"$\displaystyle\int\cos5x\,dx=\frac15\sin5x+C$",
  truth=cos(4*x)*cos(x) - sin(4*x)*sin(x), tag='تكامل باستعمال متطابقات المجموع والفرق'),
# [bg5.1-9] BOOK gap (not in papers 1-30): divide the numerator and the denominator by a trig function to reveal f'/f; here by sin x:
# csc x/(cos x + 2 sin x) = csc^2 x/(cot x + 2) -> -ln|cot x + 2|; book S2 p. 25 ex 51 (sec x/(sin x - cos x), divided by cos x); the
# papers give the tan-inner f'/f ready-made (f15q31: sec^2 x/(3 + tan x)); template 2025s #6 (an integral whose numerator is the derivative
# of the denominator, after one rewriting step); options = 2x2 grid: the sign of (cot x)' = -csc^2 x kept or lost x the log of the new
# denominator cot x + 2 or of the printed one cos x + 2 sin x (the fake log)
Q('f31q28', U5[1], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\csc x}{\cos x+2\sin x}', csc(x)/(cos(x) + 2*sin(x)))),
  [A(r'-\ln\left|\cot x+2\right|+C', -log(cot(x) + 2)), A(r'\ln\left|\cot x+2\right|+C', log(cot(x) + 2)),
   A(r'-\ln\left|\cos x+2\sin x\right|+C', -log(cos(x) + 2*sin(x))), A(r'\ln\left|\cos x+2\sin x\right|+C', log(cos(x) + 2*sin(x)))],
  r"نقسم البسط والمقام على $\sin x$: $\dfrac{\csc x}{\cos x+2\sin x}=\dfrac{\csc x\cdot\csc x}{\cot x+2}=\dfrac{\csc^2x}{\cot x+2}$" "\n"
  r"$(\cot x+2)'=-\csc^2x$ ، إذن $\displaystyle\int\frac{\csc^2x}{\cot x+2}\,dx=-\ln\left|\cot x+2\right|+C$",
  truth=csc(x)/(cos(x) + 2*sin(x)), tag='تكامل لوغاريتمي بعد قسمة البسط والمقام'),
# [bg5.1-11] BOOK gap (not in papers 1-30): a parameter k inside the trig integrand and in its limits, the integral from 0 to pi/k of
# sin kx = 1/3 -> 2/k = 1/3 -> k = 6; book S2 p. 25 ex 56 (the integral from pi/(4k) to pi/(3k) of (1 - pi sin kx) = pi(7 - 6 sqrt2), here
# simpler); the papers find a parameter only with polynomial integrands (f9q30, f24q29) or log limits; template 2025 #4 (a parameter from a
# definite integral equal to a given number); options = 2x2 grid: the chain factor 1/k divided (2/k) or multiplied (2k) x the lower limit
# -cos 0 = -1 subtracted (2) or dropped as if it gave 0 (1)
Q('f31q29', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{\frac{\pi}{k}}«0»\,dx=\frac{1}{3}$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:", (r'\sin kx', sin(k31b*x), {'k': k31b})),
  [O('6', 6), O(r'\frac{1}{6}', R(1, 6)), O('3', 3), O(r'\frac{1}{3}', R(1, 3))],
  r"$\displaystyle\int_0^{\frac{\pi}{k}}\sin kx\,dx=\left[-\frac{\cos kx}{k}\right]_0^{\frac{\pi}{k}}=\frac{-\cos\pi+\cos0}{k}=\frac{1+1}{k}=\frac{2}{k}$" "\n"
  r"$\dfrac{2}{k}=\dfrac13 \Rightarrow k=6$",
  truth=lambda: solve(ig(sin(k31b*x), (x, 0, pi/k31b)) - R(1, 3), k31b)[0], tag='التكامل المحدود: إيجاد ثابت'),
# [t3] 2023s #2: the integral of a trig function of (c - kx), a negative chain factor; published: sin(1 - 6x), sin(3 - 2x), cos(4 - 5x),
# cos(5 - 2x), sin(4 - x/2) (f20q26), cos(2 - pi x) (f24q28), always the antiderivative asked; here another question on the object: the
# integral of 9 sin(7 - 3x) printed as a cos(7 - 3x) + C and the constant a asked (the stem of 2025s #5) -> a = 3 (the minus of the integral
# of sin and the minus of the chain factor -3 cancel); options = 2x2 grid: the sign of the chain factor kept or lost x the 9 divided by 3 (3)
# or multiplied by it (27)
Q('f31q30', U5[1], 'easy',
  F(r"إذا كان: $\displaystyle\int «0»\,dx=a\cos(7-3x)+C$ ، فإنّ قيمة الثابت $a$ هي:", (r'9\sin(7-3x)', 9*sin(7 - 3*x))),
  [O('3', 3), O('-3', -3), O('27', 27), O('-27', -27)],
  r"$\displaystyle\int9\sin(7-3x)\,dx=\frac{-9\cos(7-3x)}{-3}+C=3\cos(7-3x)+C$ ، إذن $a=3$",
  truth=lambda: simplify(integrate(9*sin(7 - 3*x), x)/cos(7 - 3*x)), tag='تكامل الاقترانات المثلثية'),
# [q1] 2026 #31: x^5 (1 + 1/x)^5 = (x + 1)^5, then the power rule; earlier uses: f1q31 (x^7 (1 - 3/x)^7), f11q31 (x^4 (2 - 1/x)^4 =
# (2x - 1)^4), f28q31 (sqrt(x) sqrt(4 + 1/x) = sqrt(4x + 1)), all in the numerator with a positive power, and the unit-5 exams with 1 + c/x,
# c = 1, 2, 3 (u5e18-u5e20: (1 + 3/x)^5); here the product in the DENOMINATOR (the power -2) with a minus inside: 1/(x^2 (1 - 4/x)^2) =
# (x - 4)^(-2) -> -1/(x - 4) + C; options = 2x2 grid: the new power -1 (right) or -3 (the power lowered instead of raised) x the sign of the
# division by that negative power kept or lost
Q('f31q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{1}{x^{2}\left(1-\frac{4}{x}\right)^{2}}', 1/(x**2*(1 - 4/x)**2))),
  [A(r'-\frac{1}{x-4}+C', -1/(x - 4)), A(r'\frac{1}{x-4}+C', 1/(x - 4)),
   A(r'-\frac{1}{3(x-4)^{3}}+C', -1/(3*(x - 4)**3)), A(r'\frac{1}{3(x-4)^{3}}+C', 1/(3*(x - 4)**3))],
  r"$x^2\left(1-\dfrac4x\right)^2=\left(x\left(1-\dfrac4x\right)\right)^2=(x-4)^2$ ، إذن المقدار المكامَل يساوي $(x-4)^{-2}$" "\n"
  r"$\displaystyle\int(x-4)^{-2}\,dx=\frac{(x-4)^{-1}}{-1}+C=-\frac{1}{x-4}+C$",
  truth=1/(x**2*(1 - 4/x)**2), tag='التكامل بالتعويض بعد التبسيط'),
# [bg5.2-8] BOOK gap (not in papers 1-30): an even power of tan alone, by the Pythagorean identity twice: tan^4 x = tan^2 x sec^2 x - tan^2 x,
# then tan^2 x = sec^2 x - 1 again -> (1/3) tan^3 x - tan x + x; book S2 p. 38 Ex 6.2 (cot^4 x) and its «أخطاء شائعة» box (the minus before
# the integral of (csc^2 x - 1) distributed to both terms); the papers use one identity step (f6q27, f28q26) or tan^n sec^2 ready-made
# (f22q32); template 2026 #32 (a power of tan times sec^2 by u = tan x) with 2024 #2 (the integral of tan^2 by the identity); options = 2x2
# grid: the sign before the second integral (- the integral of tan^2 x) kept or lost x the integral of tan^2 x as tan x - x or as tan x + x
# (tan^2 x = sec^2 x + 1, the same result as the book's undistributed minus)
Q('f31q32', U5[2], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\tan^{4}x', tan(x)**4)),
  [A(r'\frac{1}{3}\tan^{3}x-\tan x+x+C', tan(x)**3/3 - tan(x) + x), A(r'\frac{1}{3}\tan^{3}x-\tan x-x+C', tan(x)**3/3 - tan(x) - x),
   A(r'\frac{1}{3}\tan^{3}x+\tan x-x+C', tan(x)**3/3 + tan(x) - x), A(r'\frac{1}{3}\tan^{3}x+\tan x+x+C', tan(x)**3/3 + tan(x) + x)],
  r"$\tan^4x=\tan^2x\left(\sec^2x-1\right)=\tan^2x\sec^2x-\tan^2x$" "\n"
  r"$\displaystyle\int\tan^2x\sec^2x\,dx=\frac13\tan^3x$ (بالتعويض $u=\tan x$)، و $\displaystyle\int\tan^2x\,dx=\int\left(\sec^2x-1\right)dx=\tan x-x$" "\n"
  r"إذن $\displaystyle\int\tan^4x\,dx=\frac13\tan^3x-(\tan x-x)+C=\frac13\tan^3x-\tan x+x+C$",
  truth=tan(x)**4, tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [f4] 2026r #3 / 2025 #2: an improper fraction, one-step division (quotient + a constant over the linear divisor); published divisors
# x - a, x + a or 2x + 1 (f2q33, f3q33, f15q33, f18q33, f21q33, f24q33 and the unit exams); here a REVERSED divisor 2 - x:
# (3x^2 - 6x + 4)/(2 - x) = -3x + 4/(2 - x), since 3x^2 - 6x = -3x(2 - x) -> -(3/2)x^2 - 4 ln|2 - x|; options = 2x2 grid of the two signs
# the reversed divisor brings: the quotient -3x (right) or 3x (divided as if by x - 2) x the log -4 ln|2 - x| (the chain factor -1 of 2 - x)
# or +4 ln|2 - x| (the chain factor ignored)
Q('f31q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3x^{2}-6x+4}{2-x}', (3*x**2 - 6*x + 4)/(2 - x))),
  [A(r'-\frac{3}{2}x^{2}-4\ln\left|2-x\right|+C', -R(3, 2)*x**2 - 4*log(2 - x)), A(r'-\frac{3}{2}x^{2}+4\ln\left|2-x\right|+C', -R(3, 2)*x**2 + 4*log(2 - x)),
   A(r'\frac{3}{2}x^{2}-4\ln\left|2-x\right|+C', R(3, 2)*x**2 - 4*log(2 - x)), A(r'\frac{3}{2}x^{2}+4\ln\left|2-x\right|+C', R(3, 2)*x**2 + 4*log(2 - x))],
  r"$3x^2-6x=3x(x-2)=-3x(2-x)$ ، إذن $\dfrac{3x^2-6x+4}{2-x}=\dfrac{-3x(2-x)+4}{2-x}=-3x+\dfrac{4}{2-x}$" "\n"
  r"$\displaystyle\int\left(-3x+\frac{4}{2-x}\right)dx=-\frac32x^2+\frac{4\ln|2-x|}{-1}+C=-\frac32x^2-4\ln|2-x|+C$",
  truth=(3*x**2 - 6*x + 4)/(2 - x), tag='التكامل بالكسور الجزئية: كسر غير فعلي'),
# [h3] 2024 #10 / 2023s #9: ln of a power or a root -> k ln x, then the integral of ln x by parts; published and used: ln x^2, ln x^4,
# ln sqrt(x^5) on [1, 2], ln x^3, ln cbrt(x^2) on [1, e] (f9q34, f13q34), ln(1/sqrt x) (f21q34), ln sqrt(x^3), ln cbrt(x) indefinite; here
# the plain root ln sqrt(x) = (1/2) ln x on the new interval [1, e^2] (x ln x - x is 2e^2 - e^2 = e^2 at e^2 and -1 at 1) -> (e^2 + 1)/2;
# options = 2x2 grid: the factor 1/2 of the root brought down or lost x the lower-limit value -1 subtracted or dropped (taken as 0
# because ln 1 = 0)
Q('f31q34', U5[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{1}^{e^{2}}«0»\,dx$ هي:", (r'\ln\sqrt{x}', log(sqrt(x)))),
  [O(r'\frac{e^{2}+1}{2}', (E**2 + 1)/2), O(r'\frac{e^{2}}{2}', E**2/2), O(r'e^{2}+1', E**2 + 1), O(r'e^{2}', E**2)],
  r"$\ln\sqrt x=\ln x^{\frac12}=\dfrac12\ln x$ ، وبالأجزاء: $\displaystyle\int\ln x\,dx=x\ln x-x+C$" "\n"
  r"$\displaystyle\frac12\Big[x\ln x-x\Big]_1^{e^2}=\frac12\Big[\left(2e^2-e^2\right)-(0-1)\Big]=\frac12\left(e^2+1\right)$",
  truth=ig(expand_log(log(sqrt(x)), force=True), (x, 1, E**2)), tag='التكامل المحدود بالأجزاء'),
# [a1] 2026 #35: the area under 4/x from x = 1 to x = a equals 12 -> a = e^3; earlier uses: f2q35, f10q35, f16q35, f20q35 (from x = 1),
# f7q35 (2/(x + 3) from x = -2, the shift giving ln 1), f26q36 (the lower limit unknown, up to e^7); f28q36 has 5/x (the line x = k that halves
# the area from 3 to 27); here 10/x with the known lower limit x = 2, so ln 2 does not vanish: 10(ln a - ln 2) = 20 -> ln(a/2) = 2 -> a = 2e^2;
# options = list of nameable slips: the right one, ln 2 ignored as if the region started at x = 1 (e^2), ln a - ln 2 = 2 exponentiated term by
# term (e^2 + 2), the area as the exponent (not divided by 10: 2e^20)
Q('f31q35', U5[5], 'medium',
  F(r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»\ ,\ x>0$ والمحور $x$ والمستقيمين: $x=2\ ,\ x=a$ تساوي $20$ وحدة مربعة، فإنّ قيمة الثابت $a$ ، حيث $a>2$ هي:", (r'\frac{10}{x}', 10/x)),
  [O(r'2e^{2}', 2*E**2), O(r'e^{2}', E**2), O(r'e^{2}+2', E**2 + 2), O(r'2e^{20}', 2*E**20)],
  r"$\displaystyle\int_2^a\frac{10}{x}\,dx=10\big[\ln x\big]_2^a=10(\ln a-\ln2)=10\ln\frac{a}{2}$" "\n"
  r"$10\ln\dfrac{a}{2}=20 \Rightarrow \ln\dfrac{a}{2}=2 \Rightarrow \dfrac{a}{2}=e^2 \Rightarrow a=2e^2$",
  truth=lambda: solve(ig(10/x, (x, 2, a31b)) - 20, a31b)[0], tag='المساحة: إيجاد ثابت'),
# [bg5.5-2] BOOK gap (not in papers 1-30): which definite integral gives the area between two curves (the integrand top - bottom and the
# limits), asked before any value; book S2 p. 103 T2 (x^3 - 3x^2 + 4 and x^2 - x - 2 on [-1, 2], from a figure); the "which integral" items
# f12q32, f28q32 are about substitution, the areas (f8q36: x^2 - x and x + 3) always asked as values; template 2026 #35 (an area from the
# formulas, no figure; the area between curves of the essays 2023-2025) with integral options as in the book's T2 and f28q32; here two
# parabolas, f = x^2 - 1 and g = 3 + 2x - x^2, meeting where x^2 - x - 2 = 0 (x = -1, 2), g on top -> the integral from -1 to 2 of
# (-2x^2 + 2x + 4); options = 2x2 grid: the order of the curves (g - f or f - g) x the limits -1, 2 or -2, 1 (a sign slip in the factors
# (x - 2)(x + 1))
Q('f31q36', U5[5], 'medium',
  F(r"التكامل المحدود الذي يُمكِن عن طريقه إيجاد مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ هو:", (r'x^{2}-1', x**2 - 1), (r'3+2x-x^{2}', 3 + 2*x - x**2)),
  [O(r'\int_{-1}^{2}\left(-2x^{2}+2x+4\right)dx', ig(-2*x**2 + 2*x + 4, (x, -1, 2))), O(r'\int_{-1}^{2}\left(2x^{2}-2x-4\right)dx', ig(2*x**2 - 2*x - 4, (x, -1, 2))),
   O(r'\int_{-2}^{1}\left(-2x^{2}+2x+4\right)dx', ig(-2*x**2 + 2*x + 4, (x, -2, 1))), O(r'\int_{-2}^{1}\left(2x^{2}-2x-4\right)dx', ig(2*x**2 - 2*x - 4, (x, -2, 1)))],
  r"التقاطع: $x^2-1=3+2x-x^2 \Rightarrow 2x^2-2x-4=0 \Rightarrow x^2-x-2=0 \Rightarrow (x-2)(x+1)=0$ ، أي $x=-1$ و $x=2$" "\n"
  r"عند $x=0$: $g(0)=3>f(0)=-1$ ، فمنحنى $g$ هو الأعلى: $\displaystyle\int_{-1}^{2}\big((3+2x-x^2)-(x^2-1)\big)dx=\int_{-1}^{2}\left(-2x^2+2x+4\right)dx$",
  truth=lambda: (lambda r_: Abs(ig((3 + 2*x - x**2) - (x**2 - 1), (x, r_[0], r_[1]))))(sorted(solve(Eq(x**2 - 1, 3 + 2*x - x**2), x))),
  tag='المساحة بين منحنيين'),
# [bg5.6-7] BOOK gap (not in papers 1-30): the 2025s #12 form x dy/dx = sqrt(y) (ax + b): divide by x sqrt(y), the y side gives 2 sqrt(y);
# book S2 p. 105 T52 (dy/dx = sqrt(y)/x), T55 (x dy/dx = 3x sqrt(y) + 4 sqrt(y)); the full-year e6 items use the 2025 #12 cancelling-factor
# form (f7q37, f16q37), f23q37 separates 3 sqrt(x)/(2y), the unit exam u5e12q12 asks the particular solution of sqrt(y)(4x - 1); template
# 2026 #37 (the general solution of a separable equation) with the equation of 2025s #12: here x dy/dx = sqrt(y)(x + 4) -> 2 sqrt(y) =
# x + 4 ln|x| + C; options = 2x2 grid: the integral of y^(-1/2) divided by 1/2 (2 sqrt y) or multiplied by it (1/2 sqrt y) x the x of the
# left side divided out (x + 4 ln|x|) or not (x^2/2 + 4x)
IndexQ('f31q37', U5[6], 'medium',
  F(r"الحلّ العامّ للمعادلة التفاضلية: $x\dfrac{dy}{dx}=«0»\ ,\ y>0$ ، هو:", (r'\sqrt{y}\,(x+4)', sqrt(y)*(x + 4))),
  [O(r'2\sqrt{y}=x+4\ln|x|+C', 2*sqrt(y) - x - 4*log(x) - Cc, 'rel'), O(r'\frac{1}{2}\sqrt{y}=x+4\ln|x|+C', sqrt(y)/2 - x - 4*log(x) - Cc, 'rel'),
   O(r'2\sqrt{y}=\frac{x^{2}}{2}+4x+C', 2*sqrt(y) - x**2/2 - 4*x - Cc, 'rel'), O(r'\frac{1}{2}\sqrt{y}=\frac{x^{2}}{2}+4x+C', sqrt(y)/2 - x**2/2 - 4*x - Cc, 'rel')],
  r"نقسم على $x\sqrt y$: $\dfrac{dy}{\sqrt y}=\dfrac{x+4}{x}\,dx=\left(1+\dfrac4x\right)dx$" "\n"
  r"$\displaystyle\int y^{-\frac12}\,dy=\int\left(1+\frac4x\right)dx \Rightarrow \frac{y^{\frac12}}{\frac12}=x+4\ln|x|+C \Rightarrow 2\sqrt y=x+4\ln|x|+C$",
  truth=lambda vals: only(vals, lambda F_: ode_rel_ok(F_, sqrt(y)*(x + 4)/x)), tag='المعادلات التفاضلية: الحل العام'),
]
