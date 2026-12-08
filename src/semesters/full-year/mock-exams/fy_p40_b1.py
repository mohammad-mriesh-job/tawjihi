"""Full-year mock paper 40, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template."""
from s2_helpers import *
from u5_helpers import ode_gen_ok
from fy_helpers import *

a40 = Symbol('a', positive=True)
k40 = Symbol('k', positive=True)


B40_1 = [
# ---------------- unit 5
# [x1] 2026 #27: integral of 2^(2x+2)/ln 2 (the chain factor 2 = 2^1 absorbed in the exponent: 2^(2x+1)/(ln 2)^2); earlier uses:
# f7q26 (4^(4x-1)/ln 4), f20q28 (3^(x/3-1)/ln 3, the reciprocal chain factor), f22q27 (2^(8x+1)/ln 2, the cube of the base), all
# with ln a DIVIDING; here the constant ln a MULTIPLIES and the chain factor is the square of the base, 3^(9x-1) ln 3: dividing by
# 9 ln 3 lowers the exponent by two and cancels the ln 3 -> 3^(9x-3); options = the model's grid: the chain factor absorbed
# (9x - 3) or forgotten (9x - 1) x ln 3 cancelled (the antiderivative's 1/ln 3 used) or kept
Q('f40q26', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'3^{9x-1}\ln 3', 3**(9*x - 1)*log(3))),
  [A(r'3^{9x-3}+C', 3**(9*x - 3)), A(r'3^{9x-1}+C', 3**(9*x - 1)),
   A(r'3^{9x-3}\ln 3+C', 3**(9*x - 3)*log(3)), A(r'3^{9x-1}\ln 3+C', 3**(9*x - 1)*log(3))],
  r"$\displaystyle\int3^{9x-1}dx=\frac{3^{9x-1}}{9\ln3}=\frac{3^{9x-1}}{3^{2}\ln3}=\frac{3^{9x-3}}{\ln3}$" "\n"
  r"وبالضرب في الثابت $\ln3$: $\displaystyle\int3^{9x-1}\ln3\,dx=\ln3\cdot\frac{3^{9x-3}}{\ln3}=3^{9x-3}+C$",
  truth=3**(9*x - 1)*log(3), tag='تكامل الاقتران الأسي'),
# [bg5.1-6] BOOK gap (not in papers 1-30): cos^4 kx - sin^4 kx = cos 2kx (difference of squares, then sin^2 + cos^2 = 1, then the
# double angle) before integrating; book S2 p. 22 ex 26; template 2026 #26 (a trig integral with a chain factor; the grid of
# 2023s #2): here cos^4 4x - sin^4 4x = cos 8x -> (1/8) sin 8x (f18q6 asks the identity for 2x, f13q30 integrates (cos 3x - sin 3x)^2);
# options = 2x2 grid: the chain factor 8 divided (1/8) or multiplied (8) x the sign (cos^2 - sin^2 read as -cos 8x, or the
# antiderivative of cos taken as -sin)
Q('f40q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\left(\cos^{4}4x-\sin^{4}4x\right)', cos(4*x)**4 - sin(4*x)**4)),
  [A(r'\frac{1}{8}\sin 8x+C', sin(8*x)/8), A(r'8\sin 8x+C', 8*sin(8*x)),
   A(r'-\frac{1}{8}\sin 8x+C', -sin(8*x)/8), A(r'-8\sin 8x+C', -8*sin(8*x))],
  r"$\cos^44x-\sin^44x=\left(\cos^24x-\sin^24x\right)\left(\cos^24x+\sin^24x\right)=\cos8x\cdot1=\cos8x$" "\n"
  r"$\displaystyle\int\cos8x\,dx=\frac18\sin8x+C$",
  truth=cos(4*x)**4 - sin(4*x)**4, tag='تكامل باستعمال متطابقات ضعف الزاوية'),
# [bg5.1-16] BOOK gap (not in papers 1-30): an unknown limit from an integral of two log terms that combine into one log, giving a
# quadratic in a whose condition rejects one root; book S2 p. 25 ex 54; template 2025s #4 (the integral from -3 to a of
# -1/(x - 2) = ln(5/3) with a < 2 -> a): here the integral from 1 to a of (1/x - 1/(2x + 35)) = (1/2) ln 37, a > 0:
# ln a - (1/2) ln(2a + 35) + (1/2) ln 37 = (1/2) ln 37 -> a^2 = 2a + 35 -> a = 7 (a = -5 rejected); options = list as f7q27: the
# roots of the right equation (7, the rejected -5) and of the sign slip a^2 + 2a - 35 = 0 (5, -7) (the c = 8 set 4, -2, 2, -4
# would repeat the option set of n8q3, the same lesson)
Q('f40q28', U5[1], 'hard',
  F(r"إذا كان: $\displaystyle\int_{1}^{a}«0»\,dx=\frac{1}{2}\ln 37$ ، حيث $a>0$ ، فإنّ قيمة الثابت $a$ هي:", (r'\left(\frac{1}{x}-\frac{1}{2x+35}\right)', 1/x - 1/(2*x + 35))),
  [O('7', 7), O('-5', -5), O('5', 5), O('-7', -7)],
  r"$\displaystyle\int_1^a\left(\frac1x-\frac{1}{2x+35}\right)dx=\left[\ln x-\frac12\ln(2x+35)\right]_1^a=\ln a-\frac12\ln(2a+35)+\frac12\ln37$" "\n"
  r"$\ln a-\dfrac12\ln(2a+35)=0 \Rightarrow a^2=2a+35 \Rightarrow (a-7)(a+5)=0$ ، وبما أنّ $a>0$ فإنّ $a=7$",
  truth=lambda: [s_ for s_ in solve(ig(1/x - 1/(2*x + 35), (x, 1, a40)) - log(37)/2, a40) if s_ > 0][0],
  tag='التكامل المحدود: إيجاد ثابت'),
# [i2] 2026r #2: (sec^2 x + tan^2 x)/(sec^2 x - tan^2 x), the denominator equal to 1; earlier uses: f4q27 (4csc^2 x - cot^2 x
# over csc/cot), f11q27 (3tan^2 x + 2sec^2 x over sec/tan), f27q30 (4tan^2 x - 1 over sec/tan), all asking the antiderivative;
# here another question on the object, the DEFINITE value: (3cot^2 x + csc^2 x)/(csc^2 x - cot^2 x) = 4csc^2 x - 3 on
# [pi/4, pi/2] -> 4 - 3pi/4; options = 2x2 grid: the x term (cot^2 = csc^2 - 1 right, or csc^2 + 1: +3pi/4) x the antiderivative
# of csc^2 (-cot right, or +cot: -4)
Q('f40q29', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{\frac{\pi}{4}}^{\frac{\pi}{2}}«0»\,dx$ هي:", (r'\frac{3\cot^{2}x+\csc^{2}x}{\csc^{2}x-\cot^{2}x}', (3*cot(x)**2 + csc(x)**2)/(csc(x)**2 - cot(x)**2))),
  [O(r'4-\frac{3\pi}{4}', 4 - 3*pi/4), O(r'4+\frac{3\pi}{4}', 4 + 3*pi/4), O(r'-4-\frac{3\pi}{4}', -4 - 3*pi/4), O(r'-4+\frac{3\pi}{4}', -4 + 3*pi/4)],
  r"المقام $\csc^2x-\cot^2x=1$ ، والبسط $3\cot^2x+\csc^2x=3(\csc^2x-1)+\csc^2x=4\csc^2x-3$" "\n"
  r"$\displaystyle\int_{\frac\pi4}^{\frac\pi2}\left(4\csc^2x-3\right)dx=\big[-4\cot x-3x\big]_{\frac\pi4}^{\frac\pi2}=\left(0-\frac{3\pi}{2}\right)-\left(-4-\frac{3\pi}{4}\right)=4-\frac{3\pi}{4}$",
  truth=num(Integral((3*cot(x)**2 + csc(x)**2)/(csc(x)**2 - cot(x)**2), (x, pi/4, pi/2))), tag='تكامل باستعمال متطابقات فيثاغورس'),
# [b4] 2025s #2: |2x - 3|/(3 - 2x) on [2, 4] (a constant integrand -1); earlier uses: f4q28 (|4x - 7|/(7 - 4x), +1), f20q30
# ((x - 6)/|6 - x|, the absolute value below), f30q28 (|2x - 10|/(5 - x), the constant 2), all LINEAR; here another function
# family, a QUADRATIC, |x^2 - 4|/(4 - x^2) on [-9, -3], where x^2 - 4 > 0 although x is negative, so the integrand is the
# constant -1 -> -6 (published sets: +-2, +-3 (u5e8q3), +-4, +-5, +-7 with +-1); options = 2x2 grid: the sign (|x^2 - 4| opened as
# 4 - x^2 because x < 0) x the integrand's value vs the integral (times the length 6)
Q('f40q30', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{-9}^{-3}«0»\,dx$ هي:", (r'\frac{|x^{2}-4|}{4-x^{2}}', Abs(x**2 - 4)/(4 - x**2))),
  [O('-6', -6), O('6', 6), O('-1', -1), O('1', 1)],
  r"على الفترة $[-9,\,-3]$: $x^2\ge9$ ، إذن $x^2-4\ge5>0$ و $|x^2-4|=x^2-4$ ، والمقدار المكامَل $\dfrac{x^2-4}{4-x^2}=-1$" "\n"
  r"$\displaystyle\int_{-9}^{-3}(-1)\,dx=-\big(-3-(-9)\big)=-6$",
  truth=num(Integral(Abs(x**2 - 4)/(4 - x**2), (x, -9, -3))), tag='التكامل المحدود: القيمة المطلقة'),
# [bg5.2-6] BOOK gap (not in papers 1-30): a rational function of a root cleared by u = the root (1/(x - sqrt x), 1/(x + cbrt x));
# book S2 p. 32-33 Ex 3.1, p. 33 check a, p. 44 ex 42; template 2026 #31 (a rewrite that leaves the integral of a power or 1/u):
# here the CUBE root, 1/(x + cbrt(x^2)): u = cbrt x, x = u^3, dx = 3u^2 du, 3u^2/(u^3 + u^2) = 3/(u + 1) -> 3 ln|cbrt x + 1|
# (f35q31 has 1/(sqrt x (1 + sqrt x)) on [1, 9]); options = 2x2 grid: dx = 3u^2 du (3) or the 1/3 of du = (1/3) x^(-2/3) dx
# multiplied instead of divided (1/3) x the u^2 cancelled (ln|cbrt x + 1|) or the fake logarithm of the denominator (ln|x + cbrt(x^2)|)
Q('f40q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{1}{x+\sqrt[3]{x^{2}}}', 1/(x + x**R(2, 3)))),
  [A(r'3\ln\left|\sqrt[3]{x}+1\right|+C', 3*log(x**R(1, 3) + 1)), A(r'\frac{1}{3}\ln\left|\sqrt[3]{x}+1\right|+C', log(x**R(1, 3) + 1)/3),
   A(r'3\ln\left|x+\sqrt[3]{x^{2}}\right|+C', 3*log(x + x**R(2, 3))), A(r'\frac{1}{3}\ln\left|x+\sqrt[3]{x^{2}}\right|+C', log(x + x**R(2, 3))/3)],
  r"$u=\sqrt[3]{x} \Rightarrow x=u^3$ ، $dx=3u^2\,du$ ، و $\sqrt[3]{x^2}=u^2$" "\n"
  r"$\displaystyle\int\frac{3u^2}{u^3+u^2}\,du=\int\frac{3u^2}{u^2(u+1)}\,du=\int\frac{3}{u+1}\,du=3\ln|u+1|+C=3\ln\left|\sqrt[3]{x}+1\right|+C$",
  truth=1/(x + x**R(2, 3)), tag='التكامل بالتعويض: جذور'),
# [bg5.2-12] BOOK gap (not in papers 1-30): the area of a region on both sides of the x-axis where the antiderivative needs a
# substitution; book S2 p. 43 ex 28, 30; template 2026 #35 (an area from the formula, no figure): here y = 6x(x^2 - 1)^2 on [-1, 2],
# below the axis on [-1, 0] and above it on [0, 2] (touching it at x = 1): u = x^2 - 1, the antiderivative (x^2 - 1)^3, the
# parts 1 and 28 -> 29 (f17q36 sin 2x and f23q36 a quadratic cross without substitution); options = 2x2 grid: the part below
# the axis added (29) or the signed integral (27) x the 1/2 of du = 2x dx kept or lost (doubled: 58, 54)
Q('f40q32', U5[2], 'medium',
  F(r"مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيمين: $x=-1\ ,\ x=2$ (بالوحدات المربعة) هي:", (r'6x\left(x^{2}-1\right)^{2}', 6*x*(x**2 - 1)**2)),
  [O('29', 29), O('27', 27), O('58', 58), O('54', 54)],
  r"$f(x)\le0$ على $[-1,\,0]$ و $f(x)\ge0$ على $[0,\,2]$ ، و $u=x^2-1 \Rightarrow du=2x\,dx$: $\displaystyle\int6x(x^2-1)^2dx=\int3u^2\,du=(x^2-1)^3+C$" "\n"
  r"$\displaystyle\int_{-1}^{0}f(x)\,dx=(-1)^3-0=-1$ ، $\displaystyle\int_{0}^{2}f(x)\,dx=27-(-1)=28$ ، والمساحة $|-1|+28=29$",
  truth=num(Integral(Abs(6*x*(x**2 - 1)**2), (x, -1, 2))), tag='المساحة بين منحنى والمحور x'),
# [f1] 2026 #33: (x^2 + 3)/(x^3 + x) = 3/x - 2x/(x^2 + 1) -> 3 ln|x| - ln(x^2 + 1); earlier uses: f1q33 (grouping, (x - 1)(x^2 + 4)),
# f10q33 ((8x^2 + 14)/(x^3 + 7x)), f13q33 (A negative, b = 8), f17q33 ((16 - 2x^2)/(x^3 + 4x)), f27q33 (a constant numerator over
# x^3 + 9x), f22q33 (a + b of the given form); published b = 1 to 6 (u5e5q8 b = 2, u5e2q7 and n6q10 b = 3, n1q11 b = 4, n8q10 b = 5,
# u5e18q8 b = 6); here the model's own stem and grid with b = 10, used nowhere: (5x^2 + 10)/(x^3 + 10x) = 1/x + 4x/(x^2 + 10) ->
# ln|x| + 2 ln(x^2 + 10) (A = 1, so the first log carries no coefficient; B = 4 a multiple of 2x, no constant, as in the model);
# options = the model's grid: the sign of the second term (B = 5 - A or A - 5) x the two coefficients swapped
Q('f40q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{5x^{2}+10}{x^{3}+10x}', (5*x**2 + 10)/(x**3 + 10*x))),
  [A(r'\ln|x|+2\ln\left(x^{2}+10\right)+C', log(x) + 2*log(x**2 + 10)), A(r'\ln|x|-2\ln\left(x^{2}+10\right)+C', log(x) - 2*log(x**2 + 10)),
   A(r'2\ln|x|+\ln\left(x^{2}+10\right)+C', 2*log(x) + log(x**2 + 10)), A(r'2\ln|x|-\ln\left(x^{2}+10\right)+C', 2*log(x) - log(x**2 + 10))],
  r"$x^3+10x=x(x^2+10)$ ، و $\dfrac{5x^2+10}{x(x^2+10)}=\dfrac{A}{x}+\dfrac{Bx}{x^2+10} \Rightarrow 5x^2+10=A(x^2+10)+Bx^2$" "\n"
  r"عند $x=0$: $10=10A \Rightarrow A=1$ ، ومعامل $x^2$: $A+B=5 \Rightarrow B=4$" "\n"
  r"$\displaystyle\int\left(\frac1x+\frac{4x}{x^2+10}\right)dx=\ln|x|+2\ln\left(x^2+10\right)+C$",
  truth=(5*x**2 + 10)/(x**3 + 10*x), tag='التكامل بالكسور الجزئية: عامل تربيعي'),
# [bg5.4-8] BOOK gap (not in papers 1-30): x sec x tan x by parts: v = sec x, and the second integral is the integral of sec x =
# ln|sec x + tan x|; book S2 p. 69 ex 6; template 2023 #9 (one application of parts; f3q34, f16q34 end with the integral of tan or
# cot): here the DEFINITE value on [0, pi/3], x sec x - ln|sec x + tan x| from 0 to pi/3 = 2pi/3 - ln(2 + sqrt3); options = 2x2
# grid: the sign of the logarithm x ln|sec x + tan x| or ln|sec x| (the integral of sec confused with the integral of tan: ln 2)
Q('f40q34', U5[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{3}}«0»\,dx$ هي:", (r'x\sec x\tan x', x*sec(x)*tan(x))),
  [O(r'\frac{2\pi}{3}-\ln\left(2+\sqrt{3}\right)', 2*pi/3 - log(2 + sqrt(3))), O(r'\frac{2\pi}{3}+\ln\left(2+\sqrt{3}\right)', 2*pi/3 + log(2 + sqrt(3))),
   O(r'\frac{2\pi}{3}-\ln 2', 2*pi/3 - log(2)), O(r'\frac{2\pi}{3}+\ln 2', 2*pi/3 + log(2))],
  r"بالأجزاء: $u=x$ ، $dv=\sec x\tan x\,dx \Rightarrow du=dx$ ، $v=\sec x$" "\n"
  r"$\displaystyle\int_0^{\frac\pi3}x\sec x\tan x\,dx=\Big[x\sec x\Big]_0^{\frac\pi3}-\int_0^{\frac\pi3}\sec x\,dx=\frac{2\pi}{3}-\Big[\ln|\sec x+\tan x|\Big]_0^{\frac\pi3}=\frac{2\pi}{3}-\ln\left(2+\sqrt3\right)$",
  truth=num(Integral(x*sec(x)*tan(x), (x, 0, pi/3))), tag='التكامل المحدود بالأجزاء'),
# [n28-36] NEW (another form of f28q36 and f20q36): the vertical line x = k that divides the area under a curve into two equal
# areas -> k; source: the 2008 book (areas, a line dividing a region); template 2026 #35 (the area under 4/x from 1 to a equals 12
# -> a); earlier forms: 5/x on [3, 27] (f28q36, k^2 = 81), e^x on [0, ln 5] (f20q36, e^k = 3); here a POWER with a negative
# fractional exponent, 1/sqrt x between x = 1 and x = 9 (whole area 4): 2 sqrt k - 2 = 2 -> k = 4; options = list: the right k,
# the midpoint 5 of [1, 9] (halving the interval, not the area), 3 = sqrt(1 x 9) (the answer of a k/x curve), the lower-limit
# term 2 sqrt 1 dropped in the whole area (2 sqrt k - 2 = 3: 25/4)
Q('f40q35', U5[5], 'medium',
  F(r"إذا كان المستقيم $x=k$ يقسم المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيمين: $x=1\ ,\ x=9$ إلى منطقتين متساويتين في المساحة، فإنّ قيمة الثابت $k$ هي:", (r'\frac{1}{\sqrt{x}}', 1/sqrt(x))),
  [O('4', 4), O('5', 5), O('3', 3), O(r'\frac{25}{4}', R(25, 4))],
  r"المساحة كلها: $\displaystyle\int_1^9x^{-\frac12}dx=\Big[2\sqrt x\Big]_1^9=6-2=4$ ، فمساحة كل جزء $2$" "\n"
  r"$\displaystyle\int_1^k x^{-\frac12}dx=2\sqrt k-2=2 \Rightarrow \sqrt k=2 \Rightarrow k=4$",
  truth=lambda: solve(ig(1/sqrt(x), (x, 1, k40)) - ig(1/sqrt(x), (x, k40, 9)), k40)[0], tag='المساحة: إيجاد ثابت'),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36: washers from a figure (review: this slot
# was the a8 area item |x| and 12 - x^2; changed to a9 at the coordinator's request so that u5-l5 has one area item, f40q35, and
# one volume item, as 2026 #35-36); earlier uses: f3q36 (x^2 and y = 1), f5q36 (x and 1/x, x = 2), f6q36 (2x - x^2 and x^2),
# f16q36 (sqrt x and y = 1, x = 4), f27q35 (e^x and e^(-x), x = 1), f37q36 (cos x and sin x from the y-axis to pi/4); published
# pairs: sqrt x and x, sqrt x and x^2, 2x and x^2, x + 1 and (x - 1)^2, x and x^3, 3 - x^2 and x^2 + 1, 5 - x^2 and x + 3,
# 9 - x^2 and y = 5 (the a10 items revolve c + sin x or c + cos x about the line y = c); here a curve and its own MULTIPLE, 2 sin x
# above sin x between their meeting points x = 0 and x = pi (not printed; 2 sin x = sin x -> sin x = 0), so f^2 - g^2 = 3 sin^2 x
# and the volume is pi times the integral of 3 sin^2 x on [0, pi] = 3 pi^2/2 (power reduction, no harder than the model's one round
# of parts); options = 2x2 grid: f^2 - g^2 or (f - g)^2 (= sin^2 x: pi^2/2) x the pi of the formula kept or lost (3 pi/2, pi/2)
Q('f40q36', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'2\sin x', 2*sin(x)), (r'\sin x', sin(x))),
  [O(r'\frac{3\pi^{2}}{2}', 3*pi**2/2), O(r'\frac{\pi^{2}}{2}', pi**2/2), O(r'\frac{3\pi}{2}', 3*pi/2), O(r'\frac{\pi}{2}', pi/2)],
  r"التقاطع: $2\sin x=\sin x \Rightarrow \sin x=0 \Rightarrow x=0$ أو $x=\pi$ ، وعلى $[0,\,\pi]$: $2\sin x\ge\sin x\ge0$" "\n"
  r"$V=\pi\displaystyle\int_0^{\pi}\left(4\sin^2x-\sin^2x\right)dx=3\pi\int_0^{\pi}\frac{1-\cos2x}{2}\,dx=3\pi\left[\frac{x}{2}-\frac{\sin2x}{4}\right]_0^{\pi}=\frac{3\pi^{2}}{2}$",
  truth=pi*ig((2*sin(x))**2 - sin(x)**2, (x, 0, [s_ for s_ in solve(2*sin(x) - sin(x), x) if s_ > 0][0])),
  figure=figure('f40q36', bare_fill([(2*sin(x), '#1f5fbf'), (sin(x), '#d04a1a')], (2*sin(x), sin(x), 0, pi), (-0.5, 3.75), (-0.45, 2.45),
                                    [(2.35, 1.72, r'$f(x)$', '#1f5fbf'), (1.3, 0.5, r'$g(x)$', '#d04a1a')]), 3.8, 2.6),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [bg5.6-3] BOOK gap (not in papers 1-30): the logistic model dP/dt = kP(M - P), solved by partial fractions; book S2 pp. 97-98
# Ex 5 (measles), check p. 98 (gazelles); template 2026 #37 (the general solution of a separable equation, an implicit answer):
# here the logistic right side in x and y, dy/dx = y(8 - y): dy/(y(8 - y)) = dx, 1/(y(8 - y)) = (1/8)(1/y + 1/(8 - y)) ->
# ln|y/(8 - y)| = 8x + C (f13q37, f26q37 ask kN only); options = 2x2 grid: the ratio y/(8 - y) (the -1 of the integral of
# 1/(8 - y) kept) or the product y(8 - y) x 8x (the 1/8 of the partial fractions cleared) or x
IndexQ('f40q37', U5[6], 'hard',
  F(r"الحلّ العامّ للمعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ ، هو:", (r'y(8-y)', y*(8 - y))),
  [O(r'\ln\left|\frac{y}{8-y}\right|=8x+C', log(y/(8 - y)) - 8*x - Cc, 'rel'), O(r'\ln\left|y(8-y)\right|=8x+C', log(y*(8 - y)) - 8*x - Cc, 'rel'),
   O(r'\ln\left|\frac{y}{8-y}\right|=x+C', log(y/(8 - y)) - x - Cc, 'rel'), O(r'\ln\left|y(8-y)\right|=x+C', log(y*(8 - y)) - x - Cc, 'rel')],
  r"نفصل المتغيّرات: $\dfrac{dy}{y(8-y)}=dx$ ، و $\dfrac{1}{y(8-y)}=\dfrac18\left(\dfrac1y+\dfrac{1}{8-y}\right)$" "\n"
  r"$\dfrac18\Big(\ln|y|-\ln|8-y|\Big)=x+C_1 \Rightarrow \ln\left|\dfrac{y}{8-y}\right|=8x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, y*(8 - y))), tag='المعادلات التفاضلية: الحل العام'),
]
