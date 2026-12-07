"""Full-year mock paper 28, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20
uses, written with a ministry template and no harder than the ministry items of its lesson."""
from s2_helpers import *
from fy_helpers import *

k28 = Symbol('k', positive=True)
u28 = Symbol('u')

B28_1 = [
# ---------------- unit 5
# [i3] 2024 #2: the integral of cot^2 3x + 2 through 1 + cot^2 = csc^2; published: cot^2 5x + 4, cot^2 x + 3, tan^2 2x + 3,
# tan^2 4x - 3 (always the coefficient 1 on the square); here a coefficient 2, 2cot^2 4x + 5 = 2csc^2 4x + 3: the -1 of the
# identity is doubled too; options = 2x2 grid: the -1 multiplied by 2 (3x) or subtracted once (4x) x the sign of the
# integral of csc^2 (-cot right, +cot)
Q('f28q26', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'2\cot^{2}4x+5', 2*cot(4*x)**2 + 5)),
  [A(r'-\frac{1}{2}\cot 4x+3x+C', -cot(4*x)/2 + 3*x), A(r'-\frac{1}{2}\cot 4x+4x+C', -cot(4*x)/2 + 4*x),
   A(r'\frac{1}{2}\cot 4x+3x+C', cot(4*x)/2 + 3*x), A(r'\frac{1}{2}\cot 4x+4x+C', cot(4*x)/2 + 4*x)],
  r"$\cot^24x=\csc^24x-1$ ، إذن $2\cot^24x+5=2\csc^24x-2+5=2\csc^24x+3$" "\n"
  r"$\displaystyle\int\left(2\csc^24x+3\right)dx=-\frac{2}{4}\cot4x+3x+C=-\frac12\cot4x+3x+C$",
  truth=2*cot(4*x)**2 + 5, tag='تكامل باستعمال متطابقات فيثاغورس'),
# [x3] 2025s #1: integral of 3 sqrt(x) - 2^(-x); published: 5 times the fourth root of x plus 7^(-x), 5 times the cube root
# of x^2 minus 8^(-x) (roots in the numerator, bases 2, 3, 4, 7, 8); here the root in the DENOMINATOR, 4 divided by the cube
# root of x = 4x^(-1/3) (a negative power that rises to 2/3), with 6^(-x); options = the model's grid: 4 divided by the new
# exponent 2/3 (6) or multiplied by it (8/3) x the sign of the exponential term (the chain factor -1 of -x used or dropped)
Q('f28q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\frac{4}{\sqrt[3]{x}}+6^{-x}', 4/x**R(1, 3) + 6**(-x))),
  [A(r'6\sqrt[3]{x^{2}}-\frac{6^{-x}}{\ln 6}+C', 6*x**R(2, 3) - 6**(-x)/log(6)),
   A(r'6\sqrt[3]{x^{2}}+\frac{6^{-x}}{\ln 6}+C', 6*x**R(2, 3) + 6**(-x)/log(6)),
   A(r'\frac{8}{3}\sqrt[3]{x^{2}}-\frac{6^{-x}}{\ln 6}+C', R(8, 3)*x**R(2, 3) - 6**(-x)/log(6)),
   A(r'\frac{8}{3}\sqrt[3]{x^{2}}+\frac{6^{-x}}{\ln 6}+C', R(8, 3)*x**R(2, 3) + 6**(-x)/log(6))],
  r"$\dfrac{4}{\sqrt[3]{x}}=4x^{-\frac13}$ ، و $\displaystyle\int4x^{-\frac13}dx=\frac{4x^{\frac23}}{\frac23}=6x^{\frac23}=6\sqrt[3]{x^2}$" "\n"
  r"$\displaystyle\int6^{-x}dx=\frac{6^{-x}}{-\ln6}=-\frac{6^{-x}}{\ln6}$ ، والناتج $6\sqrt[3]{x^2}-\dfrac{6^{-x}}{\ln6}+C$",
  truth=4/x**R(1, 3) + 6**(-x), tag='تكامل الاقتران الأسي'),
# [c4] 2024 #5: f'(x) = (p e^x + q)^2 and f(0) -> f, all four options pass the point; published: (2e^x + 3)^2, (e^x + 3)^2,
# (2e^x - 1)^2, (e^x - 3)^2, (3e^x - 2)^2 (a constant q); here the second term is an exponential too, (e^x - 2e^(-x))^2 =
# e^(2x) - 4 + 4e^(-2x): the middle term 2ab is the CONSTANT -4 (e^x e^(-x) = 1), so it integrates to -4x, and e^(-2x)
# brings a negative chain factor; f(0) = 1; options = the middle term dropped ((a + b)^2 = a^2 + b^2), the chain factor -2
# of e^(-2x) taken as +2, (2e^(-x))^2 taken as 2e^(-2x) (the 2 not squared), each with the constant that fits f(0) = 1
Q('f28q28', U5[1], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، وكان: $f(0)=1$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'\left(e^{x}-2e^{-x}\right)^{2}', (exp(x) - 2*exp(-x))**2)),
  [O(r'f(x)=\frac{1}{2}e^{2x}-4x-2e^{-2x}+\frac{5}{2}', exp(2*x)/2 - 4*x - 2*exp(-2*x) + R(5, 2), 'eq'),
   O(r'f(x)=\frac{1}{2}e^{2x}-2e^{-2x}+\frac{5}{2}', exp(2*x)/2 - 2*exp(-2*x) + R(5, 2), 'eq'),
   O(r'f(x)=\frac{1}{2}e^{2x}-4x+2e^{-2x}-\frac{3}{2}', exp(2*x)/2 - 4*x + 2*exp(-2*x) - R(3, 2), 'eq'),
   O(r'f(x)=\frac{1}{2}e^{2x}-4x-e^{-2x}+\frac{3}{2}', exp(2*x)/2 - 4*x - exp(-2*x) + R(3, 2), 'eq')],
  r"$f'(x)=e^{2x}-2(e^{x})(2e^{-x})+4e^{-2x}=e^{2x}-4+4e^{-2x}$ ، إذن $f(x)=\dfrac12e^{2x}-4x-2e^{-2x}+C$" "\n"
  r"$f(0)=\dfrac12-0-2+C=1 \Rightarrow C=\dfrac52$",
  truth=(lambda F_: F_ - F_.subs(x, 0) + 1)(ig((exp(x) - 2*exp(-x))**2, x)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [g4] 2025s #4: the integral from -3 to a of -1/(x - 2) = ln(5/3) with a < 2 -> a = -1; published: -1/(x - 5) from -1 to a
# = ln 3 with a < 5 (f7q27), 1/(6 - x) from 0 to a = ln 2 with a < 6 (f13q29), both with the condition a < c; here the other
# condition the table names, a > c: 1/(x - 3) from 5 to a = ln 4 with a > 3 (|a - 3| = 8 gives 11 or -5); options = list:
# the right a, the lower-limit value ln 2 forgotten (a - 3 = 4: 7), the root -5 the condition excludes, ln 4 + ln 2 read
# as ln 6 (a - 3 = 6: 9)
Q('f28q29', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{5}^{a}«0»\,dx=\ln 4$ ، حيث $a>3$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{1}{x-3}', 1/(x - 3))),
  [O('11', 11), O('7', 7), O('-5', -5), O('9', 9)],
  r"$\displaystyle\int_5^a\frac{dx}{x-3}=\big[\ln|x-3|\big]_5^a=\ln|a-3|-\ln2=\ln4$" "\n"
  r"$\ln|a-3|=\ln8 \Rightarrow |a-3|=8$ ، والشرط $a>3$ يعطي $a-3=8$ ، إذن $a=11$",
  truth=lambda: solve(ig(1/(x - 3), (x, 5, k28)) - log(4), k28)[0], tag='التكامل المحدود: ناتج لوغاريتمي'),
# [n28-30] NEW (not in papers 1-10; another form in f18q30): the fundamental theorem alone with given values of f, the integral of f'(x) from a to b
# is f(b) - f(a), inside a combination k f'(x) + m (o5 and h7 use it only inside a substitution or by parts); source: the
# 2008 book (the definite integral, the fundamental theorem) and the old-curriculum items with given values; template
# 2023s #11 (an integral from given values of f): here the integral from 1 to 4 of (2f'(x) - 3) with f(1) = 5, f(4) = -1;
# options = 2x2 grid: f(4) - f(1) or the reversed f(1) - f(4) x the constant -3 integrated (-9) or left as -3
Q('f28q30', U5[1], 'easy',
  r"إذا كان: $f(1)=5$ ، $f(4)=-1$ ، حيث $f'$ اقتران متصل، فإنّ قيمة: $\displaystyle\int_{1}^{4}\big(2f'(x)-3\big)\,dx$ هي:",
  [O('-21', -21), O('3', 3), O('-15', -15), O('9', 9)],
  r"$\displaystyle\int_1^4\big(2f'(x)-3\big)\,dx=2\big[f(x)\big]_1^4-3\big[x\big]_1^4=2\big(f(4)-f(1)\big)-3(4-1)$" "\n"
  r"$=2(-1-5)-9=-12-9=-21$",
  truth=(lambda g_: ig(2*diff(g_, x) - 3, (x, 1, 4)))(5 - R(2, 3)*(x - 1)**2), tag='خصائص التكامل المحدود'),
# [q1] 2026 #31: x^5 (1 + 1/x)^5 = (x + 1)^5, then the power rule; published: (x + c)^n with c = 1, 2, 3, -1, -2, -3 and
# x^4 (2 - 1/x)^4 = (2x - 1)^4, all with a whole power; here the power 1/2: sqrt(x) sqrt(4 + 1/x) = sqrt(4x + 1) for x > 0
# (the same x (c + 1/x) = cx + 1 step under a root); options = 2x2 grid: divided by the new power 3/2 (2/3) or multiplied
# by it (3/2) x the inner factor 4 divided out (1/6, 3/8) or forgotten (2/3, 3/2)
Q('f28q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx\ ,\ x>0$ هو:", (r'\sqrt{x}\,\sqrt{4+\frac{1}{x}}', sqrt(x)*sqrt(4 + 1/x))),
  [A(r'\frac{1}{6}(4x+1)^{\frac{3}{2}}+C', (4*x + 1)**R(3, 2)/6), A(r'\frac{2}{3}(4x+1)^{\frac{3}{2}}+C', R(2, 3)*(4*x + 1)**R(3, 2)),
   A(r'\frac{3}{8}(4x+1)^{\frac{3}{2}}+C', R(3, 8)*(4*x + 1)**R(3, 2)), A(r'\frac{3}{2}(4x+1)^{\frac{3}{2}}+C', R(3, 2)*(4*x + 1)**R(3, 2))],
  r"$\sqrt x\,\sqrt{4+\dfrac1x}=\sqrt{x\left(4+\dfrac1x\right)}=\sqrt{4x+1}=(4x+1)^{\frac12}$" "\n"
  r"$\displaystyle\int(4x+1)^{\frac12}dx=\frac{(4x+1)^{\frac32}}{\frac32\times4}+C=\frac16(4x+1)^{\frac32}+C$",
  truth=sqrt(x)*sqrt(4 + 1/x), tag='التكامل بالتعويض بعد التبسيط'),
# [n28-32] NEW (not in papers 1-10; another form in f12q32): which integral in u equals a given definite integral after a substitution (the new
# limits and the factor from du), asked before any value is computed; source: the 2008 book (definite integrals by
# substitution: changing the limits) and the old-curriculum items "using u = ..., the integral becomes"; template 2024 #8
# (a definite integral by substitution): here x^2 sqrt(x^3 + 1) on [0, 2] with u = x^3 + 1 (du = 3x^2 dx, u from 1 to 9);
# options = 2x2 grid: the factor 1/3 of du or its reciprocal 3 x the limits changed to 1, 9 or kept 0, 2
Q('f28q32', U5[2], 'medium',
  F(r"باستخدام التعويض: $u=«0»$ ، فإنّ $\displaystyle\int_{0}^{2}«1»\,dx$ يساوي:", (r'x^{3}+1', x**3 + 1), (r'x^{2}\sqrt{x^{3}+1}', x**2*sqrt(x**3 + 1))),
  [O(r'\frac{1}{3}\int_{1}^{9}\sqrt{u}\,du', R(1, 3)*ig(sqrt(u28), (u28, 1, 9))), O(r'3\int_{1}^{9}\sqrt{u}\,du', 3*ig(sqrt(u28), (u28, 1, 9))),
   O(r'\frac{1}{3}\int_{0}^{2}\sqrt{u}\,du', R(1, 3)*ig(sqrt(u28), (u28, 0, 2))), O(r'3\int_{0}^{2}\sqrt{u}\,du', 3*ig(sqrt(u28), (u28, 0, 2)))],
  r"$u=x^3+1 \Rightarrow du=3x^2\,dx \Rightarrow x^2\,dx=\dfrac13\,du$ ، والحدود: $x=0\to u=1$ ، $x=2\to u=9$" "\n"
  r"$\displaystyle\int_0^2x^2\sqrt{x^3+1}\,dx=\frac13\int_1^9\sqrt u\,du$",
  truth=num(Integral(x**2*sqrt(x**3 + 1), (x, 0, 2))), tag='التكامل المحدود بالتعويض'),
# [f2] 2026r #7 / 2024s #11 / 2025s #10: two distinct linear factors; published forms in papers 1-20 are all indefinite (a
# factor c - x, the fake ln of the denominator, a monic trinomial, a difference of squares, x(x - c)); here the DEFINITE form
# (the semester-2 mock item n2q10 is 5/((x - 2)(x + 3)) on [3, 4]): 2/((x + 1)(x + 3)) = 1/(x + 1) - 1/(x + 3) on [0, 1],
# the logarithms combined into ln((x + 1)/(x + 3)) -> ln(3/2); options = 2x2 grid: the lower-limit value ln(1/3) subtracted
# or forgotten x the constants A, B with the right signs or swapped
Q('f28q33', U5[3], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'\frac{2}{(x+1)(x+3)}', 2/((x + 1)*(x + 3)))),
  [O(r'\ln\frac{3}{2}', log(R(3, 2))), O(r'\ln\frac{1}{2}', log(R(1, 2))), O(r'\ln\frac{2}{3}', log(R(2, 3))), O(r'\ln 2', log(2))],
  r"$\dfrac{2}{(x+1)(x+3)}=\dfrac{1}{x+1}-\dfrac{1}{x+3}$ (عند $x=-1$: $A=1$ ، وعند $x=-3$: $B=-1$)" "\n"
  r"$\big[\ln|x+1|-\ln|x+3|\big]_0^1=\Big[\ln\dfrac{x+1}{x+3}\Big]_0^1=\ln\dfrac24-\ln\dfrac13=\ln\dfrac12+\ln3=\ln\dfrac32$",
  truth=num(Integral(2/((x + 1)*(x + 3)), (x, 0, 1))), tag='التكامل المحدود بالكسور الجزئية'),
# [h9] E (expected; 2025s essay Q2a-2: x sec^2 x tan x by parts with v found by a substitution), template 2023s #10 (x csc^2 x
# by parts); published: x sec^2 x tan x, x csc^2 x cot x (trig v), x^3 e^(x^2) = x^2 . x e^(x^2) (an exponential v); here the
# trig twin of the last form, x^3 cos(x^2) = x^2 . x cos(x^2): u = x^2, dv = x cos(x^2) dx, v = (1/2) sin(x^2) by a simple
# substitution, and the second integral is x sin(x^2) again by substitution; options = 2x2 grid: v with the 1/2 (the chain
# factor 2x divided) or with 2 (multiplied), carried through x the sign of the cos term
Q('f28q34', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x^{3}\cos\left(x^{2}\right)', x**3*cos(x**2))),
  [A(r'\frac{x^{2}}{2}\sin\left(x^{2}\right)+\frac{1}{2}\cos\left(x^{2}\right)+C', x**2*sin(x**2)/2 + cos(x**2)/2),
   A(r'\frac{x^{2}}{2}\sin\left(x^{2}\right)-\frac{1}{2}\cos\left(x^{2}\right)+C', x**2*sin(x**2)/2 - cos(x**2)/2),
   A(r'2x^{2}\sin\left(x^{2}\right)+2\cos\left(x^{2}\right)+C', 2*x**2*sin(x**2) + 2*cos(x**2)),
   A(r'2x^{2}\sin\left(x^{2}\right)-2\cos\left(x^{2}\right)+C', 2*x**2*sin(x**2) - 2*cos(x**2))],
  r"بالأجزاء: $u=x^2$ ، $dv=x\cos(x^2)\,dx \Rightarrow du=2x\,dx$ ، $v=\dfrac12\sin(x^2)$" "\n"
  r"$\displaystyle\int x^3\cos(x^2)\,dx=\frac{x^2}{2}\sin(x^2)-\int x\sin(x^2)\,dx=\frac{x^2}{2}\sin(x^2)+\frac12\cos(x^2)+C$",
  truth=x**3*cos(x**2), tag='التكامل بالأجزاء'),
# [a10] E (expected; essay 2025 Q3a: 2 + sin x and y = 2 on [0, pi], washers), template 2026 #36 (one limit not printed): published
# 1 + 2 sin x on [0, pi] (f10q36), 3 - 2 sin x on [0, pi] (f12q36), 3 + sin 2x on [0, pi/2] (f22q35), 1 + cos x on [-pi/2, pi/2]
# (u5e16q11), each region between two consecutive meeting points; here HALF a hump cut off by the y-axis: 5 + 2 cos x and y = 5
# from x = 0 (the y-axis) to pi/2 (cos x = 0, not printed): V = pi times the integral of 20 cos x + 4 cos^2 x = 20 pi + pi^2;
# options = 2x2 grid: the inner disc of radius 5 subtracted or not (20 pi + 27 pi^2/2) x the region from the y-axis or the whole
# hump from -pi/2 (both meeting points taken as the limits: everything doubled)
Q('f28q35', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'5+2\cos x', 5 + 2*cos(x)), (r'5', Integer(5))),
  [O(r'20\pi+\pi^{2}', 20*pi + pi**2), O(r'40\pi+2\pi^{2}', 40*pi + 2*pi**2), O(r'20\pi+\frac{27\pi^{2}}{2}', 20*pi + 27*pi**2/2), O(r'40\pi+27\pi^{2}', 40*pi + 27*pi**2)],
  r"$5+2\cos x=5 \Rightarrow \cos x=0$ ، والمنطقة تبدأ من المحور $y$ ، فهي على $\left[0,\frac\pi2\right]$ ، و $V=\pi\displaystyle\int_0^{\pi/2}\left((5+2\cos x)^2-5^2\right)dx=\pi\int_0^{\pi/2}(20\cos x+4\cos^2x)\,dx$" "\n"
  r"$V=\pi\left(20+\pi\right)=20\pi+\pi^2$",
  truth=pi*ig((5 + 2*cos(x))**2 - 25, (x, 0, pi/2)),
  figure=figure('f28q35', bare_area([(5 + 2*cos(x), '#1f5fbf'), (Integer(5) + 0*x, '#d04a1a')], [(5 + 2*cos(x), Integer(5) + 0*x, 0, pi/2)],
                                    (-2.4, 4.4), (-0.8, 8.6), [(0.25, 7.55, r'$f(x)$', '#1f5fbf'), (3.3, 5.25, r'$g(x)$', '#d04a1a')]), 3.8, 2.8),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [n28-36] NEW (not in papers 1-10; another form in f20q36): the vertical line x = k that divides the area under a curve into two equal areas -> k;
# source: the 2008 book (areas, the exercise of a line dividing a region) and the old-curriculum area items; template
# 2026 #35 (the area under 4/x from 1 to a equals 12 -> a): here 5/x between x = 3 and x = 27 (6/x is u5e3q11's a1 item),
# 5 ln(k/3) = 5 ln(27/k) -> k^2 = 81, k = 9; options = list: the right k, the midpoint 15 of [3, 27] (halving the interval,
# not the area), the lower limit 3 taken as 1 (ln k = ln 27 - ln k: 3 sqrt 3), half the logarithm taken as the logarithm of
# half (ln(k/3) = (1/2) ln 9 read as ln(9/2): 27/2)
Q('f28q36', U5[5], 'medium',
  F(r"إذا كان المستقيم $x=k$ يقسم المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيمين: $x=3\ ,\ x=27$ إلى منطقتين متساويتين في المساحة، فإنّ قيمة الثابت $k$ هي:", (r'\frac{5}{x}', 5/x)),
  [O('9', 9), O('15', 15), O(r'3\sqrt{3}', 3*sqrt(3)), O(r'\frac{27}{2}', R(27, 2))],
  r"$\displaystyle\int_3^k\frac5x\,dx=\int_k^{27}\frac5x\,dx \Rightarrow 5\ln\frac k3=5\ln\frac{27}{k}$" "\n"
  r"$\dfrac k3=\dfrac{27}{k} \Rightarrow k^2=81 \Rightarrow k=9$",
  truth=lambda: solve(ig(5/x, (x, 3, k28)) - ig(5/x, (x, k28, 27)), k28)[0], tag='المساحة: إيجاد ثابت'),
# [e3] 2023 #13 / 2023s #13: dy = sec x tan x dx through (pi, -4), sec(pi) = -1; published single trig derivatives: sec^2 x,
# csc x cot x, csc^2 x, cos x through (3pi/2, 4) (and sin x, cos x only beside an exponential term); here sin of a linear
# inner, dy/dx = sin(x/2) through (2pi, 1): the chain factor 1/2 gives -2cos(x/2), and cos(pi) = -1 plays the model's
# sec(pi) = -1; options = 2x2 grid: divided by the chain factor 1/2 (-2cos) or multiplied by it (-(1/2)cos) x cos(pi) read
# right (-1) or as 1 (each option's constant computed from its own slip)
Q('f28q37', U5[6], 'easy',
  F(r"الحلّ الخاص للمعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ ، الذي يُحقّق النقطة $(2\pi,\,1)$ هو:", (r'\sin\left(\frac{x}{2}\right)', sin(x/2))),
  [O(r'y=-2\cos\left(\frac{x}{2}\right)-1', -2*cos(x/2) - 1, 'eq'), O(r'y=-2\cos\left(\frac{x}{2}\right)+3', -2*cos(x/2) + 3, 'eq'),
   O(r'y=-\frac{1}{2}\cos\left(\frac{x}{2}\right)+\frac{1}{2}', -cos(x/2)/2 + R(1, 2), 'eq'),
   O(r'y=-\frac{1}{2}\cos\left(\frac{x}{2}\right)+\frac{3}{2}', -cos(x/2)/2 + R(3, 2), 'eq')],
  r"$y=\displaystyle\int\sin\frac x2\,dx=\frac{-\cos\frac x2}{\frac12}+C=-2\cos\frac x2+C$" "\n"
  r"$1=-2\cos\pi+C=2+C \Rightarrow C=-1$ ، إذن $y=-2\cos\dfrac x2-1$",
  truth=(lambda Y_: Y_ - Y_.subs(x, 2*pi) + 1)(ig(sin(x/2), x)), tag='المعادلات التفاضلية: الحل الخاص'),
]
