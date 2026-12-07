"""Full-year mock paper 23, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from fy_helpers import *
import numpy as np

a23 = Symbol('a', positive=True)
u31_23 = x**2 - 4*x + 7                     # item 31: the inner (x - 2)^2 + 3 > 0 for every x
F37_23 = 3*sqrt(x)/(2*y)                    # item 37: dy/dx = 3 sqrt(x)/(2y), x > 0, y > 0


def _ok23(F_):
    """item 37: True when the relation F(x, y, C) = 0 solves dy/dx = F37_23 (implicit derivative -F_x/F_y)."""
    return same(-diff(F_, x)/diff(F_, y) - F37_23, 0)


B23_1 = [
# ---------------- unit 5
# [g3] 2025 #4: integral from a to 2a of (x + 1)/x = ln 6 -> a; published numerators all x + c with a leading 1 ((x + 1),
# (x + 2), (x - 2), (x + 3), (x - 1) on [a, 3a]); here a leading coefficient 2, (2x + 3)/x = 2 + 3/x on [a, 2a] = ln 72, so
# the log term carries a coefficient that must go into the logarithm (3 ln 2 = ln 8): 2a = ln 9 -> a = ln 3; options = the
# model's grid: [2x] from a to 2a right (2a) or with the lower limit added (6a) x ln 72 - ln 8 right (ln 9) or taken as
# ln(72 - 8) = ln 64 (the log of a difference)
Q('f23q26', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{a}^{2a}«0»\,dx=\ln 72$ ، حيث $a>0$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{2x+3}{x}', (2*x + 3)/x)),
  [O(r'\ln 3', log(3)), O(r'\frac{\ln 3}{3}', log(3)/3), O(r'\ln 8', log(8)), O(r'\ln 2', log(2))],
  r"$\displaystyle\int_a^{2a}\left(2+\frac3x\right)dx=\Big[2x+3\ln x\Big]_a^{2a}=2(2a-a)+3(\ln2a-\ln a)=2a+3\ln2=2a+\ln8$" "\n"
  r"$2a+\ln8=\ln72 \Rightarrow 2a=\ln\dfrac{72}{8}=\ln9 \Rightarrow a=\dfrac12\ln9=\ln3$",
  truth=solve(Eq(expand_log(ig((2*x + 3)/x, (x, a23, 2*a23)), force=True), log(72)), a23)[0],
  tag='التكامل المحدود: إيجاد ثابت'),
# [t4] 2024 #1: integral of 3^(-x) + sin(-x); published: 6^(-x) + sin(-x), 10^(-x) - sin(-x), 2^(-x) + cos(-x),
# 5^(-x) - cos(-x) (always sin or cos of -x); here another trig function of -x, sec^2(-x), beside 7^(-x): the integral of
# sec^2(-x) is tan(-x)/(-1) = tan x; options = the model's grid: the inner -1 used or forgotten in both terms x ln 7 in the
# denominator or missing
Q('f23q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'7^{-x}+\sec^{2}(-x)', 7**(-x) + sec(-x)**2)),
  [A(r'-\frac{7^{-x}}{\ln 7}+\tan x+C', -7**(-x)/log(7) + tan(x)), A(r'\frac{7^{-x}}{\ln 7}-\tan x+C', 7**(-x)/log(7) - tan(x)),
   A(r'-7^{-x}+\tan x+C', -7**(-x) + tan(x)), A(r'7^{-x}-\tan x+C', 7**(-x) - tan(x))],
  r"$\displaystyle\int7^{-x}dx=\frac{7^{-x}}{-\ln7}$ ، و $\displaystyle\int\sec^2(-x)\,dx=\frac{\tan(-x)}{-1}=\tan x$" "\n"
  r"الناتج: $-\dfrac{7^{-x}}{\ln7}+\tan x+C$",
  truth=7**(-x) + sec(-x)**2, tag='تكامل الاقتران الأسي'),
# [i6] 2025 #1: a quotient that sum-to-product turns into a constant; here a DIFFERENCE OF SINES in the denominator with the smaller angle
# first, sin 2x - sin 6x = 2 cos 4x sin(-2x) = -2 cos 4x sin 2x, under 4 cos 4x sin 2x -> -2 (published: a product over cos 5x - cos 3x,
# f3q28; cos x - cos 5x over a product, f13q28; sin 3x - sin x over a product; sums of cosines in the unit exams); options = sign
# (sin(-2x) = -sin 2x not used) x the factor 2 of the identity kept or dropped (-4x)
Q('f23q28', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4\cos 4x\,\sin 2x}{\sin 2x-\sin 6x}', 4*cos(4*x)*sin(2*x)/(sin(2*x) - sin(6*x)))),
  [A(r'-2x+C', -2*x), A(r'2x+C', 2*x), A(r'-4x+C', -4*x), A(r'4x+C', 4*x)],
  r"$\sin2x-\sin6x=2\cos\frac{2x+6x}{2}\sin\frac{2x-6x}{2}=2\cos4x\sin(-2x)=-2\cos4x\sin2x$" "\n"
  r"المقدار $\dfrac{4\cos4x\sin2x}{-2\cos4x\sin2x}=-2$ ، إذن التكامل $-2x+C$",
  truth=4*cos(4*x)*sin(2*x)/(sin(2*x) - sin(6*x)), tag='تكامل باستعمال تحويل المجموع إلى ضرب'),
# [m2] 2024 #6: displacement for v = 2cos(t/3) on [0, 2pi] (the interval ends at a special angle); published: cosines
# 3cos(t/4), 3cos(t/6), 4cos(2t/3), 4cos(t/5) (sin 0 = 0 at the lower limit) and the ln forms kt/(t^2 + c); here a SINE
# velocity, 6 sin(t/3) on [0, pi]: the antiderivative -18cos(t/3) gives cos 0 = 1 at the lower limit (it does not vanish);
# options = the model's grid: sign (the integral of sin taken as +cos) x the special value (cos(pi/3) = 1/2, or the sine
# value sqrt3/2 read instead)
Q('f23q29', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»$ ، حيث $v$ السرعة بالمتر لكل ثانية، و $t$ الزمن بالثواني. إنّ إزاحة الجُسيم بالأمتار في الفترة $\left[0,\,\pi\right]$ هي:", (r'6\sin\frac{t}{3}', 6*sin(t/3))),
  [O('9', 9), O('-9', -9), O(r'18-9\sqrt{3}', 18 - 9*sqrt(3)), O(r'9\sqrt{3}-18', 9*sqrt(3) - 18)],
  r"الإزاحة: $\displaystyle\int_0^{\pi}6\sin\frac t3\,dt=\left[-18\cos\frac t3\right]_0^{\pi}=-18\cos\frac{\pi}{3}+18\cos0=-9+18=9$",
  truth=ig(6*sin(t/3), (t, 0, pi)), tag='الحركة: الإزاحة من السرعة'),
# [n23-30] NEW (not in papers 1-10; another form in f20q29): the laws of exponents first, 5^x 2^x = 10^x, then the integral of a^x; source: 2008
# book u5-l1 (integrals of exponential functions: simplify first); template 2026 #27: the integral of 2^(2x+2)/ln 2 (an
# exponential whose answer carries ln a in the denominator); options = 2x2 grid: the two factors combined into 10^x (right) or
# integrated one by one and multiplied (the product of the integrals: (ln 2)(ln 5) below) x divided by the logarithm or
# multiplied by it
Q('f23q30', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'5^{x}\cdot 2^{x}', 5**x*2**x)),
  [A(r'\frac{10^{x}}{\ln 10}+C', 10**x/log(10)), A(r'\frac{10^{x}}{(\ln 2)(\ln 5)}+C', 10**x/(log(2)*log(5))),
   A(r'10^{x}\ln 10+C', 10**x*log(10)), A(r'10^{x}(\ln 2)(\ln 5)+C', 10**x*log(2)*log(5))],
  r"$5^x\cdot2^x=(5\times2)^x=10^x$" "\n"
  r"$\displaystyle\int10^x\,dx=\frac{10^x}{\ln10}+C$",
  truth=5**x*2**x, tag='تكامل الاقتران الأسي'),
# [l2] 2023s #7: (1 - 2x) times the cube root of (x^2 - x) (the given factor is -f'); published: (3 - 2x) times a fourth root,
# (6 - 2x) times the cube root of a square, square and cube roots of u, the factor always exactly -f'; here the factor is
# HALF of -f', (2 - x) sqrt(x^2 - 4x + 7) (du = -2(2 - x) dx, so (2 - x) dx = -du/2; the inner (x - 2)^2 + 3 > 0); options =
# 2x2 grid: sign (the factor taken as +du) x the 1/2 of du kept or lost
Q('f23q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'(2-x)\sqrt{x^{2}-4x+7}', (2 - x)*sqrt(u31_23))),
  [A(r'-\frac{1}{3}\sqrt{(x^{2}-4x+7)^{3}}+C', -sqrt(u31_23**3)/3), A(r'\frac{1}{3}\sqrt{(x^{2}-4x+7)^{3}}+C', sqrt(u31_23**3)/3),
   A(r'-\frac{2}{3}\sqrt{(x^{2}-4x+7)^{3}}+C', -2*sqrt(u31_23**3)/3), A(r'\frac{2}{3}\sqrt{(x^{2}-4x+7)^{3}}+C', 2*sqrt(u31_23**3)/3)],
  r"$u=x^2-4x+7 \Rightarrow du=(2x-4)\,dx=-2(2-x)\,dx$ ، أي $(2-x)\,dx=-\dfrac12\,du$" "\n"
  r"$\displaystyle-\frac12\int u^{\frac12}du=-\frac12\cdot\frac23u^{\frac32}+C=-\frac13\sqrt{(x^2-4x+7)^3}+C$",
  truth=(2 - x)*sqrt(u31_23), tag='التكامل بالتعويض: جذور'),
# [n23-32] NEW (not in papers 1-10; another form in f19q31): f'(x) e^(f(x)) with a trig inner, the definite integral of sin x e^(cos x) on [0, pi/2]
# (u = cos x: the minus of du and the limits 1 -> 0); source: 2008 book u5-l2 (substitution, f' e^f); template 2025s #6: a
# definite f'/f with a trig inner -> a value; options = 2x2 grid: sign (the minus of du = -sin x dx forgotten, or the
# limits not reversed) x the lower value e^0 = 1 kept or forgotten
Q('f23q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{2}}«0»\,dx$ هي:", (r'e^{\cos x}\sin x', exp(cos(x))*sin(x))),
  [O(r'e-1', E - 1), O(r'1-e', 1 - E), O('e', E), O('-e', -E)],
  r"$u=\cos x \Rightarrow du=-\sin x\,dx$ ، والحدود: $x=0\to u=1$ ، $x=\frac{\pi}{2}\to u=0$" "\n"
  r"$\displaystyle\int_0^{\frac{\pi}{2}}\sin x\,e^{\cos x}\,dx=-\int_1^0e^u\,du=\int_0^1e^u\,du=e-1$",
  truth=ig(sin(x)*exp(cos(x)), (x, 0, pi/2)), tag='التكامل المحدود بالتعويض'),
# [f3] 2025 #10: 1/(x^2 (x - 1)), a repeated linear factor; published: x^2 (x - c) and x (x - c)^2 forms, the repeated or
# the single factor always x ((x + 2)/(x^2 (x - 2)), (5x + 3)/(x (x + 1)^2), (4x + 3)/(x^2 (x + 3)), (x + 8)/(x (x + 2)^2),
# 4/(x (x - 2)^2), ...); here NEITHER factor is x: 4x/((x - 1)^2 (x + 1)) = 1/(x - 1) + 2/(x - 1)^2 - 1/(x + 1); options =
# the model's grid: which log carries the minus x sign of the 2/(x - 1) term (the integral of 2/(x - 1)^2 is -2/(x - 1))
Q('f23q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4x}{(x-1)^{2}(x+1)}', 4*x/((x - 1)**2*(x + 1)))),
  [A(r'\ln\left|x-1\right|-\ln\left|x+1\right|-\frac{2}{x-1}+C', log(x - 1) - log(x + 1) - 2/(x - 1)),
   A(r'\ln\left|x-1\right|-\ln\left|x+1\right|+\frac{2}{x-1}+C', log(x - 1) - log(x + 1) + 2/(x - 1)),
   A(r'\ln\left|x+1\right|-\ln\left|x-1\right|-\frac{2}{x-1}+C', log(x + 1) - log(x - 1) - 2/(x - 1)),
   A(r'\ln\left|x+1\right|-\ln\left|x-1\right|+\frac{2}{x-1}+C', log(x + 1) - log(x - 1) + 2/(x - 1))],
  r"$\dfrac{4x}{(x-1)^2(x+1)}=\dfrac{A}{x-1}+\dfrac{B}{(x-1)^2}+\dfrac{D}{x+1} \Rightarrow 4x=A(x-1)(x+1)+B(x+1)+D(x-1)^2$" "\n"
  r"عند $x=1$: $4=2B \Rightarrow B=2$ ، وعند $x=-1$: $-4=4D \Rightarrow D=-1$ ، ومعامل $x^2$: $0=A+D \Rightarrow A=1$" "\n"
  r"$\displaystyle\int\left(\frac{1}{x-1}+\frac{2}{(x-1)^2}-\frac{1}{x+1}\right)dx=\ln|x-1|-\frac{2}{x-1}-\ln|x+1|+C$",
  truth=4*x/((x - 1)**2*(x + 1)), tag='التكامل بالكسور الجزئية: عامل مكرر'),
# [h4] 2023 #10: 5x cos 5x by parts; published: indefinite k x trig(kx) with k = 5, 6, 4, 3, 1/2 and 4x sin 2x; here another
# question on the same object, a DEFINITE integral, 2x cos 2x on [0, pi/4] (u = x, dv = 2cos 2x dx, v = sin 2x; the second
# integral gives (1/2)cos 2x, whose value at the lower limit does not vanish); options = 2x2 grid: sign of the second term x
# the 1/2 of the integral of sin 2x kept or lost
Q('f23q34', U5[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{4}}«0»\,dx$ هي:", (r'2x\cos 2x', 2*x*cos(2*x))),
  [O(r'\frac{\pi}{4}-\frac{1}{2}', pi/4 - R(1, 2)), O(r'\frac{\pi}{4}+\frac{1}{2}', pi/4 + R(1, 2)),
   O(r'\frac{\pi}{4}-1', pi/4 - 1), O(r'\frac{\pi}{4}+1', pi/4 + 1)],
  r"بالأجزاء: $u=x$ ، $dv=2\cos2x\,dx \Rightarrow du=dx$ ، $v=\sin2x$" "\n"
  r"$\displaystyle\int_0^{\frac{\pi}{4}}2x\cos2x\,dx=\Big[x\sin2x\Big]_0^{\frac{\pi}{4}}-\int_0^{\frac{\pi}{4}}\sin2x\,dx=\frac{\pi}{4}+\Big[\frac12\cos2x\Big]_0^{\frac{\pi}{4}}=\frac{\pi}{4}+0-\frac12=\frac{\pi}{4}-\frac12$",
  truth=ig(2*x*cos(2*x), (x, 0, pi/4)), tag='التكامل المحدود بالأجزاء'),
# [a3] 2025 #3: first-quadrant area under c - a^x read from a figure without numbers (the limits 0 and the zero of f come
# from the formula; the model is 5 - 5^x); published: a^2 - a^x with a = 2, 3, 4, 5, 6 (zero at x = 2, a division by ln a);
# here the base e with a chain factor, 9 - e^(2x): the zero is a logarithm, x = ln 3, and the chain factor 2 plays the
# model's ln a; options = the model's grid: divided vs multiplied by the chain factor 2 x the lower-limit value e^0 = 1 kept
# or forgotten
Q('f23q35', U5[5], 'medium',
  F(r"إذا كان الاقتران المُبيّن مُنحناه في الشكل الآتي هو: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة بالوحدات المربعة هي:", (r'9-e^{2x}', 9 - exp(2*x))),
  [O(r'9\ln 3-4', 9*log(3) - 4), O(r'9\ln 3-16', 9*log(3) - 16), O(r'9\ln 3-\frac{9}{2}', 9*log(3) - R(9, 2)),
   O(r'9\ln 3-18', 9*log(3) - 18)],
  r"المنحنى يقطع المحور $x$ عندما $e^{2x}=9$ ، أي $2x=\ln9$ ، $x=\ln3$ ، والمنطقة من $x=0$ إلى $x=\ln3$" "\n"
  r"$\displaystyle\int_0^{\ln3}\left(9-e^{2x}\right)dx=\left[9x-\frac{e^{2x}}{2}\right]_0^{\ln3}=\left(9\ln3-\frac92\right)-\left(0-\frac12\right)=9\ln3-4$",
  truth=ig(9 - exp(2*x), (x, 0, [s_ for s_ in solve(9 - exp(2*x), x) if s_.is_real][0])),
  figure=figure('f23q35', bare_area([(9 - exp(2*x), '#1f5fbf')], [(9 - exp(2*x), 0*x, 0, log(3))], (-0.45, 1.45), (-3.2, 10.5),
                                    [(0.95, 6.2, r'$f(x)$', '#1f5fbf')]), 3.4, 2.9),
  tag='المساحة تحت منحنى من الشكل'),
# [n23-36] NEW (not in papers 1-10; another form in f17q36): the area between a curve that CROSSES the x-axis inside the interval and the axis
# (split at the zero x = 2; the signed integral is the trap): x^2 - x - 2 = (x - 2)(x + 1) between x = 1 and x = 3 (the
# other zero, -1, is outside the interval); source: 2008 book u5-l5 (area when the function changes sign; old-curriculum
# signed integral vs area); template 2026 #35 (the area between a curve, the x-axis and two lines, stem only); options =
# list: the area (7/6 + 11/6 = 3), the signed integral (11/6 - 7/6), the part above the axis only, the part below only
Q('f23q36', U5[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيمين: $x=1\ ,\ x=3$ بالوحدات المربعة هي:", (r'x^{2}-x-2', x**2 - x - 2)),
  [O('3', 3), O(r'\frac{2}{3}', R(2, 3)), O(r'\frac{11}{6}', R(11, 6)), O(r'\frac{7}{6}', R(7, 6))],
  r"$f(x)=(x-2)(x+1)=0$ عند $x=2$ (داخل الفترة $[1,\,3]$) و $x=-1$ (خارجها): $f(x)<0$ على $[1,2)$ و $f(x)>0$ على $(2,3]$" "\n"
  r"$\displaystyle A=-\int_1^2(x^2-x-2)\,dx+\int_2^3(x^2-x-2)\,dx=\frac76+\frac{11}{6}=3$",
  truth=num(Integral(Abs(x**2 - x - 2), (x, 1, 3))), tag='المساحة بين منحنى والمحور x'),
# [e2] 2024 #11: the general solution of dy/dx = 1/(xy) (variables separated); here a ROOT of x on top, 3 sqrt(x)/(2y): the integral
# of x^(1/2) gives a power 3/2 (published: 2x/y^3, 1/(x^2 y), x/y^2, 1/(x y^2), all integer powers); options = the grid of 2024 #11:
# the variables in place or exchanged (2x dx = 3 sqrt(y) dy) x the y factor moved or ignored (y = the integral of 3 sqrt(x)/2)
IndexQ('f23q37', U5[6], 'medium',
  F(r"الحلّ العامّ للمعادلة التفاضلية: $\dfrac{dy}{dx}=«0»\ ,\ x>0\ ,\ y>0$ ، هو:", (r'\frac{3\sqrt{x}}{2y}', F37_23)),
  [O(r'y^{2}=2\sqrt{x^{3}}+C', y**2 - 2*sqrt(x**3) - Cc, 'rel'), O(r'x^{2}=2\sqrt{y^{3}}+C', x**2 - 2*sqrt(y**3) - Cc, 'rel'),
   O(r'y=\sqrt{x^{3}}+C', y - sqrt(x**3) - Cc, 'rel'), O(r'x=\sqrt{y^{3}}+C', x - sqrt(y**3) - Cc, 'rel')],
  r"نفصل المتغيّرات: $2y\,dy=3\sqrt{x}\,dx=3x^{\frac12}\,dx$" "\n"
  r"$y^2=3\cdot\dfrac{x^{\frac32}}{\frac32}+C=2x^{\frac32}+C$ ، أي: $y^2=2\sqrt{x^3}+C$",
  truth=lambda vals: only(vals, _ok23), tag='المعادلات التفاضلية: الحل العام'),
]
