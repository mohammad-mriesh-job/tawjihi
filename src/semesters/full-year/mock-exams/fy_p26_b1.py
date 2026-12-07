"""Full-year mock paper 26, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from fy_helpers import *

ap26 = Symbol('a', positive=True)                        # item 36: the unknown lower limit
kk26 = Symbol('k', real=True)                            # item 37: the growth constant
vt29_26 = [(0, 3), (1, 3), (2, 0), (3, -3), (5, -3), (7, 3)]   # item 29: above, below, above again (two crossings)
f34_26 = 1 + 4*x - R(5, 2)*x**2 + R(3, 4)*x**3           # item 34: f(0) = 1, f(2) = 5, f'(0) = 4, f'(2) = 3

B26_1 = [
# ---------------- unit 5
# [t1] 2026 #26: integral of cot(x/2) -> 2 ln|sin(x/2)| + C; used: the bare tan or cot of an inner kx (x/2 ... x/6, 2x, 3x, 4x, 2x/3, and the
# banks' cot 2x, cot 3x), every one with the coefficient 1; here a COEFFICIENT that the chain factor divides, 6 tan 3x -> 6 (-1/3) ln|cos 3x|
# = -2 ln|cos 3x| + C; options = the model's grid: -ln|cos| (tan) vs ln|sin| (the cot antiderivative) x 6 divided by the chain factor 3 (2) or
# multiplied by it (18)
Q('f26q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'6\tan 3x', 6*tan(3*x))),
  [A(r'-2\ln\left|\cos 3x\right|+C', -2*log(cos(3*x))), A(r'2\ln\left|\sin 3x\right|+C', 2*log(sin(3*x))),
   A(r'-18\ln\left|\cos 3x\right|+C', -18*log(cos(3*x))), A(r'18\ln\left|\sin 3x\right|+C', 18*log(sin(3*x)))],
  r"$\displaystyle\int\tan u\,du=-\ln|\cos u|+C$ ، ومع $u=3x$ نقسم على $3$:" "\n"
  r"$\displaystyle\int6\tan3x\,dx=6\left(-\frac13\ln|\cos3x|\right)+C=-2\ln|\cos3x|+C$",
  truth=6*tan(3*x), tag='تكامل الاقترانات المثلثية'),
# [o1] E (old curriculum: 2023o #5, 2022 #7, 2021s #9), template 2023s #11: properties of the definite integral from given
# values; published: two adjacent intervals ADDED (f6q30, u5e14q5) and f, g on one interval (f12q30), both with reversed limits;
# here the asked interval is a PART of the given one, found by subtraction: the integral of f on [1, 6] and on [4, 6] -> the
# integral of 2f - 3 on [1, 4] (no reversed limit); options = 2x2 grid: the two given integrals subtracted (6) or added (14) x
# the constant -3 integrated over the length 3 (-9) or left as -3
Q('f26q27', U5[1], 'easy',
  r"إذا كان: $\displaystyle\int_{1}^{6}f(x)\,dx=10$ ، $\displaystyle\int_{4}^{6}f(x)\,dx=4$ ، فإنّ قيمة $\displaystyle\int_{1}^{4}\big(2f(x)-3\big)\,dx$ هي:",
  [O('3', 3), O('9', 9), O('19', 19), O('25', 25)],
  r"$\displaystyle\int_{1}^{4}f(x)\,dx=\int_{1}^{6}f(x)\,dx-\int_{4}^{6}f(x)\,dx=10-4=6$" "\n"
  r"$\displaystyle\int_{1}^{4}\big(2f(x)-3\big)\,dx=2(6)-3(4-1)=12-9=3$",
  truth=integrate(2*R(6, 3) - 3, (x, 1, 4)), tag='خصائص التكامل المحدود'),
# [b5] 2023s #4: a piecewise function integrated across its break (a power of a linear piece and a polynomial piece);
# published: 6x^2 - 2x with (7 - 3x)^2 (break 2), (1 - 2x)^3 with 6x - 3x^2 (break 0); here the second piece a reciprocal,
# (2 - x)^3 for x < 1 and 1/x for x >= 1 on [0, e] (a logarithm piece, e as the upper limit; f continuous at 1); options =
# list as the published ones: the right total, the first piece only (15/4), the second piece only (1), the chain-factor sign
# slip in the cube piece (divided by +1: -15/4 + 1)
Q('f26q28', U5[1], 'easy',
  r"إذا كان: $f(x)=\begin{cases}(2-x)^{3}, & x<1\\ \dfrac{1}{x}, & x\ge1\end{cases}$ ، فإنّ قيمة $\displaystyle\int_{0}^{e}f(x)\,dx$ تساوي:",
  [O(r'\frac{19}{4}', R(19, 4)), O(r'\frac{15}{4}', R(15, 4)), O('1', 1), O(r'-\frac{11}{4}', -R(11, 4))],
  r"$\displaystyle\int_{0}^{1}(2-x)^3dx=\left[-\frac{(2-x)^4}{4}\right]_{0}^{1}=-\frac14+\frac{16}{4}=\frac{15}{4}$" "\n"
  r"$\displaystyle\int_1^e\frac1x\,dx=\big[\ln x\big]_1^e=1-0=1$ ، والمجموع $\dfrac{15}{4}+1=\dfrac{19}{4}$",
  truth=ig((2 - x)**3, (x, 0, 1)) + ig(1/x, (x, 1, E)), tag='التكامل المحدود: اقتران متعدد القاعدة'),
# [v2] 2024s #12 / 2023s #12: v-t graph, the start given -> the total distance; published shapes cross the axis ONCE (f3q30,
# f10q30, f11q30, f12q29, n8q14, u5e11q5, u5e12q5); here a new shape that crosses it TWICE: a plateau v = 3, a fall through the
# axis at t = 2 to a plateau v = -3, then a rise back through the axis at t = 6 to v = 3 at t = 7 (above, below, above); start
# x = 4; options as the model: distance (4.5 + 9 + 1.5 = 15), the areas subtracted (|4.5 - 9 + 1.5| = 3), the final position
# (4 - 3 = 1), the areas above the axis only (6)
Q('f26q29', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,7]$. إذا بدأ الجسم الحركة من $x=4$ عندما $t=0$ ، فإنّ المسافة التي قطعها الجسم في الفترة الزمنية المُعطاة هي:",
  [O('15', 15, units='m'), O('3', 3, units='m'), O('1', 1, units='m'), O('6', 6, units='m')],
  r"فوق محور $t$: شبه منحرف على $[0,2]$ مساحته $\frac{2+1}{2}\times3=4.5$ ، ومثلث على $[6,7]$ مساحته $\frac12\times1\times3=1.5$" "\n"
  r"تحت محور $t$: شبه منحرف على $[2,6]$ مساحته $\frac{4+2}{2}\times3=9$ ، والمسافة $4.5+9+1.5=15\ \text{m}$ (الموقع الابتدائي لا يدخل في المسافة)",
  truth=pw_integral(vt29_26, 0, 7, absolute=True), figure=figure('f26q29', vt5(vt29_26, 7, -3, 3), 4.0, 3.0),
  tag='الحركة من منحنى السرعة–الزمن'),
# [c1] 2026 #29: dy/dx = e^(3x) - e^(-x) is the slope of a curve through (0, c) -> the curve; used: e^(kx) - e^(-x) with k = 3, 5, 4, 2, 1/2,
# 2^x - e^(-x), 4x - e^(-x) and e^x + 4e^(-2x); here a SUM whose decaying term carries the chain factor -2 and whose growing term the factor
# 1/2, e^(x/2) + e^(-2x) through (0, 1): y = 2e^(x/2) - (1/2) e^(-2x) - 1/2; options = the model's grid: the sign of the e^(-2x) term (the
# minus of the chain factor -2 kept, or +(1/2) e^(-2x) with it lost) x the sign of the constant (each row with the constant its own working
# gives: -1/2 or -3/2)
IndexQ('f26q30', U5[1], 'medium',
  F(r"يُمثّل الاقتران: $\dfrac{dy}{dx}=«0»$ ميل المماس لمنحنى الاقتران $y$. إذا كان منحنى $y$ يمرّ بالنقطة $(0,\,1)$ ، فإنّ قاعدة الاقتران $y$ هي:", (r'e^{\frac{x}{2}}+e^{-2x}', exp(x/2) + exp(-2*x))),
  [O(r'y=2e^{\frac{x}{2}}-\frac{1}{2}e^{-2x}-\frac{1}{2}', 2*exp(x/2) - exp(-2*x)/2 - R(1, 2), 'eq'), O(r'y=2e^{\frac{x}{2}}-\frac{1}{2}e^{-2x}+\frac{1}{2}', 2*exp(x/2) - exp(-2*x)/2 + R(1, 2), 'eq'),
   O(r'y=2e^{\frac{x}{2}}+\frac{1}{2}e^{-2x}-\frac{3}{2}', 2*exp(x/2) + exp(-2*x)/2 - R(3, 2), 'eq'), O(r'y=2e^{\frac{x}{2}}+\frac{1}{2}e^{-2x}+\frac{3}{2}', 2*exp(x/2) + exp(-2*x)/2 + R(3, 2), 'eq')],
  r"$y=\displaystyle\int\left(e^{\frac x2}+e^{-2x}\right)dx=2e^{\frac x2}-\frac12e^{-2x}+C$ ، و $y(0)=2-\frac12+C=1 \Rightarrow C=-\frac12$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, exp(x/2) + exp(-2*x), 0, 1)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [l5] 2025s #6: definite f'/f, cos 2x/(sin x cos x + 1) on [0, pi/4] -> ln(3/2); published: e^(2x)/(e^(2x) + 1) (f3q32),
# sec^2 x/(3 + tan x) (f15q31), sin 2x/(4 + sin^2 x); here a cosine inner with a coefficient, sin x/(1 + 2 cos x) on
# [0, pi/3]: du = -2 sin x dx brings both a minus sign and a 1/2 (u from 3 down to 2); options = 2x2 grid: the minus of du
# kept or lost (ln(3/2) or ln(2/3)) x the chain factor 2 divided (1/2) or multiplied (2)
Q('f26q31', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{3}}«0»\,dx$ هي:", (r'\frac{\sin x}{1+2\cos x}', sin(x)/(1 + 2*cos(x)))),
  [O(r'\frac{1}{2}\ln\frac{3}{2}', log(R(3, 2))/2), O(r'\frac{1}{2}\ln\frac{2}{3}', log(R(2, 3))/2),
   O(r'2\ln\frac{3}{2}', 2*log(R(3, 2))), O(r'2\ln\frac{2}{3}', 2*log(R(2, 3)))],
  r"$u=1+2\cos x \Rightarrow du=-2\sin x\,dx$ ، والحدود: $x=0\to u=3$ ، $x=\frac\pi3\to u=2$" "\n"
  r"$\displaystyle-\frac12\int_3^2\frac{du}{u}=-\frac12\big(\ln2-\ln3\big)=\frac12\ln\frac32$",
  truth=num(Integral(sin(x)/(1 + 2*cos(x)), (x, 0, pi/3))), tag='التكامل المحدود بالتعويض'),
# [n26-32] NEW (not in papers 1-10; another form in f13q32): 1/(x ln x), the power -1 case of (ln x)^n / x, whose integral is ln|ln x| (not the power
# rule); source: 2008 book, lesson 2 (substitution u = ln x); template 2023 #7 ((ln x)^n / x by u = ln x): here definite,
# 1/(x ln(x^2)) on [e, e^2] (u = ln(x^2), du = 2 dx/x, u from 2 to 4) -> (1/2) ln 2; options = 2x2 grid: the 2 of du divided
# (1/2) or multiplied (2) x the new limits 2, 4 of u used or the old limits e, e^2 kept (the 2024 #8 trap)
Q('f26q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{e}^{e^{2}}«0»\,dx$ هي:", (r'\frac{1}{x\ln\left(x^{2}\right)}', 1/(x*log(x**2)))),
  [O(r'\frac{1}{2}\ln 2', log(2)/2), O(r'2\ln 2', 2*log(2)), O(r'\frac{1}{2}', R(1, 2)), O('2', 2)],
  r"$u=\ln\left(x^2\right) \Rightarrow du=\dfrac{2x}{x^2}\,dx=\dfrac2x\,dx$ ، والحدود: $x=e\to u=2$ ، $x=e^2\to u=4$" "\n"
  r"$\displaystyle\frac12\int_2^4\frac{du}{u}=\frac12\big(\ln4-\ln2\big)=\frac12\ln2$",
  truth=num(Integral(1/(2*x*log(x)), (x, E, E**2))), tag='التكامل بالتعويض: لوغاريتمات'),
# [f5] E (expected; 2025s essay Q2a-1: u = e^x, then partial fractions), template 2026r #7: used 4e^x/(e^(2x) + 2e^x - 3) -> (u - 1)(u + 3),
# e^x/(e^(2x) + 3e^x + 2) -> (u + 1)(u + 2), 3e^x/(e^(2x) - e^x - 2) -> (u - 2)(u + 1), at most one factor with a minus; here BOTH factors with a
# minus, 2e^x/(e^(2x) - 4e^x + 3) -> 2/((u - 1)(u - 3)) = 1/(u - 3) - 1/(u - 1), both logarithms with the absolute value; options = the grid of
# f20q33: the factors right or with the signs of their constants swapped ((u + 1)(u + 3)) x which logarithm carries the plus sign
Q('f26q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2e^{x}}{e^{2x}-4e^{x}+3}', 2*exp(x)/(exp(2*x) - 4*exp(x) + 3))),
  [A(r'\ln\left|e^{x}-3\right|-\ln\left|e^{x}-1\right|+C', log(exp(x) - 3) - log(exp(x) - 1)),
   A(r'\ln\left|e^{x}-1\right|-\ln\left|e^{x}-3\right|+C', log(exp(x) - 1) - log(exp(x) - 3)),
   A(r'\ln(e^{x}+3)-\ln(e^{x}+1)+C', log(exp(x) + 3) - log(exp(x) + 1)),
   A(r'\ln(e^{x}+1)-\ln(e^{x}+3)+C', log(exp(x) + 1) - log(exp(x) + 3))],
  r"$u=e^x \Rightarrow du=e^x\,dx$: $\displaystyle\int\frac{2\,du}{u^2-4u+3}=\int\frac{2\,du}{(u-1)(u-3)}$" "\n"
  r"$\dfrac{2}{(u-1)(u-3)}=\dfrac{1}{u-3}-\dfrac{1}{u-1}$ ، إذن الناتج $\ln\left|e^x-3\right|-\ln\left|e^x-1\right|+C$",
  truth=2*exp(x)/(exp(2*x) - 4*exp(x) + 3), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h7] 2023s #11: the integral of x f'(x) from given values (by parts: [x f] minus the integral of f); published: x f'(x) on
# [0, 1] twice, [0, 2], [0, 3], [0, 4], [1, 4], always with the integral of f given; here another question on the same object,
# the integral of x f''(x) on [0, 2] from values of f and f' (by parts: [x f'] minus the integral of f', which is f(2) - f(0)
# by the fundamental theorem; f'(0) is a decoy that the boundary term kills); options as the model: right, the boundary term
# [x f'] only (6), the x forgotten (the integral of f'' alone: f'(2) - f'(0) = -1), the second part added (10)
Q('f26q34', U5[4], 'medium',
  r"إذا كان: $f(0)=1$ ، $f(2)=5$ ، $f'(0)=4$ ، $f'(2)=3$ ، فإنّ قيمة $\displaystyle\int_{0}^{2}x\,f''(x)\,dx$ تساوي:",
  [O('2', 2), O('6', 6), O('-1', -1), O('10', 10)],
  r"بالأجزاء: $u=x$ ، $dv=f''(x)\,dx \Rightarrow du=dx$ ، $v=f'(x)$" "\n"
  r"$\displaystyle\int_0^2x\,f''(x)\,dx=\big[x\,f'(x)\big]_0^2-\int_0^2f'(x)\,dx=(2\times3-0)-\big(f(2)-f(0)\big)=6-4=2$",
  truth=integrate(x*diff(f34_26, x, 2), (x, 0, 2)), tag='التكامل بالأجزاء: من قيم معطاة'),
# [a8] E (expected: the area between two curves from their formulas, essays 2023s Q2b and 2025s Q2b), template 2026 #35;
# published pairs: a line and 3/x, a parabola and a line, x^3 and 2x^2, 2 sqrt x and x, 3x^2 and 4 - x^4 (all algebraic);
# here a trig pair, sin x and cos x between their consecutive meeting points pi/4 and 5pi/4 (sin x above cos x there);
# options = 2x2 grid: the curves in the right or the wrong order (negative) x cos(5pi/4) read with its sign (-root2/2) or
# as +root2/2 (the quadrant slip: root 2 instead of 2 root 2)
Q('f26q35', U5[5], 'medium',
  r"مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=\sin x$ ، $g(x)=\cos x$ ، والمستقيمين: $x=\frac{\pi}{4}$ ، $x=\frac{5\pi}{4}$ (بالوحدات المربعة) هي:",
  [O(r'2\sqrt{2}', 2*sqrt(2)), O(r'-2\sqrt{2}', -2*sqrt(2)), O(r'\sqrt{2}', sqrt(2)), O(r'-\sqrt{2}', -sqrt(2))],
  r"على الفترة $\left[\frac\pi4,\frac{5\pi}4\right]$: $\sin x\ge\cos x$" "\n"
  r"$\displaystyle\int_{\frac\pi4}^{\frac{5\pi}4}(\sin x-\cos x)\,dx=\big[-\cos x-\sin x\big]_{\frac\pi4}^{\frac{5\pi}4}=\sqrt2-(-\sqrt2)=2\sqrt2$",
  truth=num(Integral(Abs(sin(x) - cos(x)), (x, pi/4, 5*pi/4))), tag='المساحة بين منحنيين'),
# [a1] 2026 #35: the area under 4/x from x = 1 to x = a equals 12 -> a = e^3; published: always the UPPER limit unknown, from
# x = 1 (coefficients 2-12 and 1/2) or from x = h + 1 (k/(x - h)); here the LOWER limit unknown: the area under 14/x from
# x = a to x = e^7 equals 56 -> 7 - ln a = 4 -> a = e^3; options = powers of e: the right one, the limits subtracted in the
# wrong order (ln a - 7 = 4: e^11), the ratio 56/14 taken as the exponent (e^4), ln(e^7) dropped (-ln a = 4: e^-4)
Q('f26q36', U5[5], 'easy',
  F(r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»\ ,\ x>0$ والمحور $x$ والمستقيمين: $x=a\ ,\ x=e^{7}$ تساوي $56$ وحدة مربعة، فإنّ قيمة الثابت $a$ ، حيث $0<a<e^{7}$ هي:", (r'\frac{14}{x}', 14/x)),
  [O(r'e^{3}', E**3), O(r'e^{11}', E**11), O(r'e^{4}', E**4), O(r'e^{-4}', E**(-4))],
  r"$\displaystyle\int_a^{e^7}\frac{14}{x}\,dx=14\big[\ln x\big]_a^{e^7}=14(7-\ln a)$ ، و $14(7-\ln a)=56 \Rightarrow 7-\ln a=4 \Rightarrow \ln a=3 \Rightarrow a=e^3$",
  truth=lambda: solve(ig(14/x, (x, ap26, E**7)) - 56, ap26)[0], tag='المساحة: إيجاد ثابت'),
# [n26-37] NEW (not in papers 1-10; another form in f13q37): exponential growth dN/dt = kN with the rate constant k unknown, found from two values
# N(0) and N(T); source: 2008 book, lesson 6 (separable equations, growth applications); template 2026r #12 (dy/dx = y times a
# function of x through a point): here insects in a farm, t in weeks, N(0) = 400, N(2) = 2000 -> e^(2k) = 5 -> k = (1/2) ln 5 (a ratio
# that is not a power, so k stays a fraction of a logarithm; u5e2q12: bacteria 200 -> 1600 in 3 h, P(5) asked; f13q37: a medicine
# 90 -> 10 mg in 4 h, k = -(1/2) ln 3); options = 2x2 grid: the ratio N(2)/N(0) = 5 or inverted (1/5, a negative k) x ln 5 divided by
# the time 2 or not (ln 5)
Q('f26q37', U5[6], 'medium',
  r"يتغيّر عدد الحشرات $N$ في إحدى المزارع وَفق المعادلة التفاضلية: $\dfrac{dN}{dt}=kN$ ، حيث $t$ الزمن بالأسابيع، و $k$ ثابت. إذا كان عدد الحشرات عند بدء الدراسة $400$ حشرة، وأصبح بعد أسبوعين $2000$ حشرة، فإنّ قيمة الثابت $k$ هي:",
  [O(r'\frac{1}{2}\ln 5', log(5)/2), O(r'-\frac{1}{2}\ln 5', -log(5)/2), O(r'\ln 5', log(5)), O(r'-\ln 5', -log(5))],
  r"بفصل المتغيّرات: $\dfrac{dN}{N}=k\,dt \Rightarrow \ln N=kt+C \Rightarrow N=Ae^{kt}$ ، ومن $N(0)=400$: $A=400$" "\n"
  r"$400e^{2k}=2000 \Rightarrow e^{2k}=5 \Rightarrow 2k=\ln5 \Rightarrow k=\frac12\ln5$",
  truth=lambda: [s_ for s_ in solve(400*exp(2*kk26) - 2000, kk26) if s_.is_real][0], tag='المعادلات التفاضلية: الحل الخاص'),
]
