"""Full-year mock paper 29, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its
[code] (or [n29-<item>] for an idea no item of papers 1-20 uses) and names its model: 2026 = the 2008-generation paper
(items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2 (s = supplementary); E = expected (a 2008-book skill the
ministry has not asked yet), written with a ministry template and no harder than the ministry items of its lesson."""
from s2_helpers import *
from fy_helpers import *

PW27_29 = [(0, 2), (2, 2), (3, 0), (4, -2), (6, -2)]   # item 27: above the x-axis on [0, 3), below it on (3, 6]

B29_1 = [
# ---------------- unit 5
# [x4] 2023 #1 / 2023s #1: the definite integral of a^x on [-1, 1] or [0, 1]; published: 3^x on [-1, 1], (sqrt 5)^x on
# [0, 1], 7^x on [-2, 0] (bases 2-7, 10, sqrt 5, 3^pi); here a square base, 9^x, on the half-integer limits [-1/2, 1/2]
# (9^(1/2) = 3, 9^(-1/2) = 1/3) with ln 9 = 2 ln 3 in the answer; options = 2x2 grid: the lower limit subtracted or
# forgotten x ln 9 written as 2 ln 3 or taken as ln 3
Q('f29q26', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{-\frac{1}{2}}^{\frac{1}{2}}«0»\,dx$ هي:", (r'9^{x}', 9**x)),
  [O(r'\frac{4}{3\ln 3}', 4/(3*log(3))), O(r'\frac{8}{3\ln 3}', 8/(3*log(3))),
   O(r'\frac{3}{2\ln 3}', 3/(2*log(3))), O(r'\frac{3}{\ln 3}', 3/log(3))],
  r"$\displaystyle\int_{-\frac12}^{\frac12}9^x\,dx=\left[\frac{9^x}{\ln9}\right]_{-\frac12}^{\frac12}=\frac{3-\frac13}{2\ln3}=\frac{\frac83}{2\ln3}=\frac{4}{3\ln3}$",
  truth=num(Integral(9**x, (x, -R(1, 2), R(1, 2)))), tag='التكامل المحدود للاقتران الأسي'),
# [o4] E (old curriculum: 2022s #3, 2021s #16, 2023o #8: the integral of f and of |f| from a piecewise-linear graph),
# template 2024 #4: published f5q30 (the signed integral on [1, 7]) and f18q30 (the area on [0, 7]), both over the whole
# drawn interval in the usual order; here another question on a new graph (a step down from y = 2 to y = -2): the
# integral from 6 to 2, the limits REVERSED on a part of the interval (the triangle above the axis 1, the parts below 1 + 4);
# options = 2x2 grid: the reversed limits change the sign or not x the signed integral or the area
Q('f29q27', U5[1], 'medium',
  r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى الاقتران $f$ في الفترة $[0,\,6]$ ، فإنّ قيمة $\displaystyle\int_{6}^{2}f(x)\,dx$ هي:",
  [O('4', 4), O('-4', -4), O('6', 6), O('-6', -6)],
  r"على $[2,\,6]$: فوق المحور $x$ مثلث مساحته $1$ (من $2$ إلى $3$)، وتحته مثلث مساحته $1$ ومستطيل مساحته $4$" "\n"
  r"$\displaystyle\int_{2}^{6}f(x)\,dx=1-1-4=-4$ ، إذن $\displaystyle\int_{6}^{2}f(x)\,dx=-\int_{2}^{6}f(x)\,dx=4$",
  truth=-pw_integral(PW27_29, 2, 6),
  figure=figure('f29q27', pw_graph(PW27_29, (-0.6, 6.8), (-2.8, 2.9), range(0, 7), (-2, -1, 1, 2), (0.55, 2.3)), 3.6, 2.9),
  tag='التكامل المحدود: اقتران متعدد القاعدة'),
# [m1] 2026 #30 / 2026r #5: total distance on an interval where v changes sign; the first POLYNOMIAL velocity of the
# full-year papers (every earlier use is trig: 4 sin 2t, 4 cos(t/3), 3 cos 3t, pi sin(pi t); semester-2 mocks: 3t^2 - 12 and
# 6t - 3t^2 on [0, 3]): v = 3t^2 - 12t + 9 = 3(t - 1)(t - 3) on [0, 2], one interior zero t = 1 (t = 3 lies outside):
# stretches of 4 m and 2 m, distance 6, displacement 2; options = list of nameable slips: the distance, the displacement
# (no split), the first stretch only (4), the second part taken up to the outside zero t = 3 (4 + 4 = 8)
Q('f29q28', U5[1], 'medium',
  F(r"إذا تحرّك جُسيم في مسار مستقيم، وكانت سرعته تُعطى بالاقتران: $v(t)=«0»$ ، حيث $v$ سرعته بالمتر لكل ثانية، و $t$ الزمن بالثواني، فإنّ المسافة الكلية بالأمتار التي قطعها الجُسيم في الفترة $[0,\,2]$ هي:", (r'3t^{2}-12t+9', 3*t**2 - 12*t + 9)),
  [O('6', 6), O('2', 2), O('4', 4), O('8', 8)],
  r"$v=3(t-1)(t-3)=0$ عند $t=1$ داخل الفترة، و $\displaystyle\int(3t^2-12t+9)\,dt=t^3-6t^2+9t$" "\n"
  r"المسافة: $\displaystyle\left|\int_0^1v\,dt\right|+\left|\int_1^2v\,dt\right|=|4-0|+|2-4|=4+2=6$",
  truth=num(Integral(Abs(3*t**2 - 12*t + 9), (t, 0, 2))), tag='الحركة: المسافة الكلية من السرعة'),
# [c2] 2023 #5: f'(x) = (3x^3 + 1)/x split term by term, and f(1) -> f; published: (6x^2 + 5)/x, (6x^3 + 2)/x,
# (4x^4 - 2)/x^2, (8x^4 - 3)/x, (3x^2 + 4)/x^3 (all over x^n); here a coefficient in the DENOMINATOR, (4x^2 + 1)/(2x) =
# 2x + 1/(2x), so the logarithm carries 1/2; f(1) = 3 -> x^2 + (1/2) ln x + 2; options = 2x2 grid: the 1/2 of 1/(2x) kept or
# lost (the 2 of the denominator ignored: ln x) x the constant from ln 1 = 0 or with ln 1 taken as 1 (each option's
# constant computed from its own slip)
Q('f29q29', U5[1], 'easy',
  F(r"إذا كان: $f'(x)=«0»\ ,\ x>0$ ، وكان: $f(1)=3$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'\frac{4x^{2}+1}{2x}', (4*x**2 + 1)/(2*x))),
  [O(r'f(x)=x^{2}+\frac{1}{2}\ln x+2', x**2 + log(x)/2 + 2, 'eq'), O(r'f(x)=x^{2}+\ln x+2', x**2 + log(x) + 2, 'eq'),
   O(r'f(x)=x^{2}+\frac{1}{2}\ln x+\frac{3}{2}', x**2 + log(x)/2 + R(3, 2), 'eq'), O(r'f(x)=x^{2}+\ln x+1', x**2 + log(x) + 1, 'eq')],
  r"$f'(x)=\dfrac{4x^2}{2x}+\dfrac{1}{2x}=2x+\dfrac12\cdot\dfrac1x$ ، إذن $f(x)=x^2+\dfrac12\ln x+C$" "\n"
  r"$f(1)=1+0+C=3 \Rightarrow C=2$ ، فتكون $f(x)=x^2+\dfrac12\ln x+2$",
  truth=(lambda F_: F_ + 3 - F_.subs(x, 1))(integrate((4*x**2 + 1)/(2*x), x)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [n29-30] NEW (not in papers 1-10; another form in f15q30): a double-angle denominator, 1 - cos 2kx = 2 sin^2 kx, turns the integrand into a
# multiple of csc^2 kx; source: the 2008 book (u5-l1, integrals with the double-angle identities) and the old-curriculum
# list of other trig identities (semester-2 ANALYSIS section 10, sources 3); template 2026 #28 (an identity first, then
# integrate) with the options of 2023 #2 (the integral of csc^2 kx): here 4/(1 - cos 6x) = 2 csc^2 3x -> -(2/3) cot 3x;
# options = 2x2 grid: the angle halved in the identity (3x) or kept (6x: 2 sin^2 6x) x the sign of the integral of csc^2
Q('f29q30', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4}{1-\cos 6x}', 4/(1 - cos(6*x)))),
  [A(r'-\frac{2}{3}\cot 3x+C', -R(2, 3)*cot(3*x)), A(r'\frac{2}{3}\cot 3x+C', R(2, 3)*cot(3*x)),
   A(r'-\frac{1}{3}\cot 6x+C', -R(1, 3)*cot(6*x)), A(r'\frac{1}{3}\cot 6x+C', R(1, 3)*cot(6*x))],
  r"$1-\cos6x=2\sin^23x$ ، إذن $\dfrac{4}{1-\cos6x}=\dfrac{4}{2\sin^23x}=2\csc^23x$" "\n"
  r"$\displaystyle\int2\csc^23x\,dx=2\cdot\frac{-\cot3x}{3}+C=-\frac23\cot3x+C$",
  truth=4/(1 - cos(6*x)), tag='تكامل باستعمال متطابقات ضعف الزاوية'),
# [q2] 2025 #7: e^(6x)(2 - 2/e^x)^5 = 32 e^x (e^x - 1)^5 on [-2, 0] (only one limit contributes); published: the minus
# bracket (2 - 2/e^x, 1 - 2/e^x) that vanishes at a limit; here the PLUS bracket, e^(3x)(1 + 1/e^x)^2 = e^x (e^x + 1)^2 on
# [0, ln 2]: u = e^x + 1 runs from 2 to 3 and both limits contribute (27 - 8)/3 = 19/3; options = 2x2 grid: the lower
# value u(0) = e^0 + 1 = 2 right or e^0 taken as 0 (u = 1) x the new power 3 divided or not
Q('f29q31', U5[2], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{\ln 2}«0»\,dx$ هي:", (r'e^{3x}\left(1+\frac{1}{e^{x}}\right)^{2}', exp(3*x)*(1 + 1/exp(x))**2)),
  [O(r'\frac{19}{3}', R(19, 3)), O(r'\frac{26}{3}', R(26, 3)), O('19', 19), O('26', 26)],
  r"$e^{3x}\left(1+\dfrac{1}{e^x}\right)^2=e^{3x}\cdot\dfrac{(e^x+1)^2}{e^{2x}}=e^x(e^x+1)^2$ ، و $u=e^x+1 \Rightarrow du=e^x\,dx$ ، والحدود: $x=0\to u=2$ ، $x=\ln2\to u=3$" "\n"
  r"$\displaystyle\int_2^3u^2\,du=\left[\frac{u^3}{3}\right]_2^3=\frac{27-8}{3}=\frac{19}{3}$",
  truth=num(Integral(exp(3*x)*(1 + exp(-x))**2, (x, 0, log(2)))), tag='التكامل المحدود بالتعويض'),
# [n29-32] NEW (not in papers 1-10; another form in f14q32): an exponential of a trig function times the derivative of the inner, e^(tan x) sec^2 x,
# definite (u = tan x, the u-limits from tan 0 = 0 and tan(pi/4) = 1); source: the 2008 book (u5-l2, substitution with
# e^(g(x)) g'(x)); template 2025 #9 (a definite integral on [0, pi/4] with sec^2 x and tan x, the u-limits from the tan
# values): options = 2x2 grid: the u-limits converted (0, 1) or the x-limits kept (pi/4) x the lower value e^0 = 1
# subtracted or forgotten
Q('f29q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{4}}«0»\,dx$ هي:", (r'e^{\tan x}\sec^{2}x', exp(tan(x))*sec(x)**2)),
  [O(r'e-1', E - 1), O(r'e^{\frac{\pi}{4}}-1', exp(pi/4) - 1), O('e', E), O(r'e^{\frac{\pi}{4}}', exp(pi/4))],
  r"$u=\tan x \Rightarrow du=\sec^2x\,dx$ ، والحدود: $x=0\to u=\tan0=0$ ، $x=\dfrac{\pi}{4}\to u=\tan\dfrac{\pi}{4}=1$" "\n"
  r"$\displaystyle\int_0^1e^u\,du=\big[e^u\big]_0^1=e-1$",
  truth=num(Integral(exp(tan(x))*sec(x)**2, (x, 0, pi/4))), tag='التكامل بالتعويض: اقترانات مثلثية'),
# [n29-33] NEW (not in papers 1-10; another form in f11q33): THREE distinct linear factors, the cubic denominator x^3 - 4x = x(x - 2)(x + 2)
# (a common factor, then a difference of squares); source: the 2008 book (u5-l3, distinct linear factors, any number of
# them); template 2026 #33 (a cubic denominator factored by its common factor x, three constants, the grid sign x two
# coefficients swapped): here (2x^2 + 6x - 4)/(x^3 - 4x) = 1/x + 2/(x - 2) - 1/(x + 2); options = the model's grid: the
# constants of x - 2 and x + 2 right or swapped (the covers x = 2 and x = -2 exchanged) x the sign of the 1/x constant
# (-4A = -4 solved as A = -1)
Q('f29q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2x^{2}+6x-4}{x^{3}-4x}', (2*x**2 + 6*x - 4)/(x**3 - 4*x))),
  [A(r'\ln|x|+2\ln|x-2|-\ln|x+2|+C', log(x) + 2*log(x - 2) - log(x + 2)),
   A(r'\ln|x|-\ln|x-2|+2\ln|x+2|+C', log(x) - log(x - 2) + 2*log(x + 2)),
   A(r'-\ln|x|+2\ln|x-2|-\ln|x+2|+C', -log(x) + 2*log(x - 2) - log(x + 2)),
   A(r'-\ln|x|-\ln|x-2|+2\ln|x+2|+C', -log(x) - log(x - 2) + 2*log(x + 2))],
  r"$x^3-4x=x(x-2)(x+2)$ ، و $\dfrac{2x^2+6x-4}{x(x-2)(x+2)}=\dfrac{A}{x}+\dfrac{B}{x-2}+\dfrac{C}{x+2}$" "\n"
  r"$x=0$: $-4=-4A \Rightarrow A=1$ ، $x=2$: $16=8B \Rightarrow B=2$ ، $x=-2$: $-8=8C \Rightarrow C=-1$" "\n"
  r"الناتج: $\ln|x|+2\ln|x-2|-\ln|x+2|+C$",
  truth=(2*x**2 + 6*x - 4)/(x**3 - 4*x), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h1] 2026 #34: sec^2(sqrt x) by the substitution u = sqrt x, then parts; published: e^(sqrt x), e^(-sqrt x),
# e^(-2 sqrt x), e^(sqrt(x)/2), cos sqrt x, sin sqrt x, cos 2 sqrt x, sin 2 sqrt x, cos(sqrt(x)/2), cos sqrt(2x); here another
# base, 2^(sqrt x): t = sqrt x, dx = 2t dt, then parts on 2t 2^t (h6's x a^x: v = 2^t/ln 2, and the second integral divides by ln 2
# again); options = 2x2 grid: the sign of the second term x the second term over (ln 2)^2 or over ln 2 (the second
# division forgotten)
Q('f29q34', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'2^{\sqrt{x}}', 2**sqrt(x))),
  [A(r'\frac{2^{\sqrt{x}+1}\sqrt{x}}{\ln 2}-\frac{2^{\sqrt{x}+1}}{(\ln 2)^{2}}+C', 2**(sqrt(x) + 1)*sqrt(x)/log(2) - 2**(sqrt(x) + 1)/log(2)**2),
   A(r'\frac{2^{\sqrt{x}+1}\sqrt{x}}{\ln 2}+\frac{2^{\sqrt{x}+1}}{(\ln 2)^{2}}+C', 2**(sqrt(x) + 1)*sqrt(x)/log(2) + 2**(sqrt(x) + 1)/log(2)**2),
   A(r'\frac{2^{\sqrt{x}+1}\sqrt{x}}{\ln 2}-\frac{2^{\sqrt{x}+1}}{\ln 2}+C', 2**(sqrt(x) + 1)*sqrt(x)/log(2) - 2**(sqrt(x) + 1)/log(2)),
   A(r'\frac{2^{\sqrt{x}+1}\sqrt{x}}{\ln 2}+\frac{2^{\sqrt{x}+1}}{\ln 2}+C', 2**(sqrt(x) + 1)*sqrt(x)/log(2) + 2**(sqrt(x) + 1)/log(2))],
  r"$t=\sqrt x \Rightarrow x=t^2 \Rightarrow dx=2t\,dt$ ، فيصبح التكامل $\displaystyle\int2t\cdot2^t\,dt$" "\n"
  r"بالأجزاء: $\displaystyle\int2t\cdot2^t\,dt=\frac{2t\cdot2^t}{\ln2}-\int\frac{2\cdot2^t}{\ln2}\,dt=\frac{2t\cdot2^t}{\ln2}-\frac{2\cdot2^t}{(\ln2)^2}+C$" "\n"
  r"وبالرجوع إلى $x$: $\dfrac{2^{\sqrt x+1}\sqrt x}{\ln2}-\dfrac{2^{\sqrt x+1}}{(\ln2)^2}+C$",
  truth=2**sqrt(x), tag='التكامل بالتعويض ثم بالأجزاء'),
# [a7] E (expected; essays 2023 Q2b, 2024 Q2b, 2024s Q2b), template 2025 #3: the area between two curves read from a figure
# without numbers; published: a parabola and a line (x^2 - 4 and a falling line, 2 - x^2 and y = x, x^2 - 2x and y = 8,
# 6 - x^2 and x + 4, ...) or a cubic and a line; here TWO parabolas, 7 - x^2 above x^2 - 1 (meeting at x = -2, 2: the
# limits from 7 - x^2 = x^2 - 1); options = list: the area (64/3), half of it (only [0, 2]), the integral of the upper
# curve alone (68/3), the integral of f + g instead of f - g (24)
Q('f29q35', U5[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'7-x^{2}', 7 - x**2), (r'x^{2}-1', x**2 - 1)),
  [O(r'\frac{64}{3}', R(64, 3)), O(r'\frac{32}{3}', R(32, 3)), O(r'\frac{68}{3}', R(68, 3)), O('24', 24)],
  r"التقاطع: $7-x^2=x^2-1 \Rightarrow x^2=4 \Rightarrow x=\pm2$ ، و $f(x)\ge g(x)$ بينهما" "\n"
  r"$\displaystyle\int_{-2}^{2}\big((7-x^2)-(x^2-1)\big)dx=\int_{-2}^{2}(8-2x^2)\,dx=\left[8x-\frac{2x^3}{3}\right]_{-2}^{2}=\frac{32}{3}-\left(-\frac{32}{3}\right)=\frac{64}{3}$",
  truth=(lambda r_: integrate((7 - x**2) - (x**2 - 1), (x, min(r_), max(r_))))(solve((7 - x**2) - (x**2 - 1), x)),
  figure=figure('f29q35', bare_fill([(7 - x**2, '#1f5fbf'), (x**2 - 1, '#d04a1a')], (7 - x**2, x**2 - 1, -2, 2), (-3.2, 3.2), (-1.9, 8.2),
                                    [(0.3, 7.35, r'$f(x)$', '#1f5fbf'), (2.62, 3.1, r'$g(x)$', '#d04a1a')]), 3.4, 3.2),
  tag='المساحة بين منحنيين'),
# [a5] 2026r #8: the area under x e^(x^2) between x = 0 and x = 2 (substitution, the 1/2); published: x e^(x^2), x e^(2x^2),
# x e^(x^2 - 1), x/(x^2 + 2), x sqrt(x^2 + c); here another base, x 3^(x^2) on [0, 1] (u = x^2, the 1/2 and ln 3:
# (3 - 1)/(2 ln 3) = 1/ln 3); options = the model's grid: the 1/2 of du = 2x dx kept or lost x the lower value 3^0 = 1
# subtracted or forgotten
Q('f29q36', U5[5], 'easy',
  F(r"مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيمين: $x=0\ ,\ x=1$ (بالوحدات المربعة) هي:", (r'x\cdot 3^{x^{2}}', x*3**(x**2))),
  [O(r'\frac{1}{\ln 3}', 1/log(3)), O(r'\frac{2}{\ln 3}', 2/log(3)), O(r'\frac{3}{2\ln 3}', 3/(2*log(3))), O(r'\frac{3}{\ln 3}', 3/log(3))],
  r"$f(x)\ge0$ على $[0,\,1]$ ، و $u=x^2 \Rightarrow du=2x\,dx$ ، والحدود: $x=0\to u=0$ ، $x=1\to u=1$" "\n"
  r"$\displaystyle\int_0^1x\cdot3^{x^2}dx=\frac12\int_0^13^u\,du=\frac12\left[\frac{3^u}{\ln3}\right]_0^1=\frac{3-1}{2\ln3}=\frac{1}{\ln3}$",
  truth=num(Integral(x*3**(x**2), (x, 0, 1))), tag='المساحة بين منحنى والمحور x'),
# [e7] E (expected; 2025 essay Q3b: dN/dt = N(1 - t/2), N(0) = 202 -> N(2)), template 2026r #12 (separable, through a
# point); published: butterflies N(2 - t/2), birds N(3 - t), rabbits 3N - 2tN (all growing first); here a new context
# and the other sign, fish in a polluted lake, dN/dt = N(t - 3) (the number falls first), N(0) = 5000 -> N(2) = 5000 e^(-4);
# options = 2x2 grid: the exponent right or with the power-rule slip (the integral of t taken as t^2: 4 - 6 = -2) x the
# initial value as a factor or added
Q('f29q37', U5[6], 'medium',
  r"يتغيّر عدد الأسماك $N$ في بحيرة بعد $t$ شهرًا من تلوّث مياهها وفق المعادلة التفاضلية: $\dfrac{dN}{dt}=N(t-3)$. إذا كان عدد الأسماك في البحيرة عند بدء التلوّث $5000$ سمكة، فإنّ عدد الأسماك فيها بعد شهرين يساوي:",
  [O(r'5000e^{-4}', 5000*exp(-4)), O(r'5000e^{-2}', 5000*exp(-2)), O(r'5000+e^{-4}', 5000 + exp(-4)), O(r'5000+e^{-2}', 5000 + exp(-2))],
  r"$\dfrac{dN}{N}=(t-3)\,dt \Rightarrow \ln N=\dfrac{t^2}{2}-3t+C$ ، و $N(0)=5000 \Rightarrow C=\ln5000$" "\n"
  r"$N(t)=5000e^{\frac{t^2}{2}-3t}$ ، و $N(2)=5000e^{2-6}=5000e^{-4}$",
  truth=5000*exp(ig(t - 3, (t, 0, 2))), tag='المعادلات التفاضلية: الحل الخاص'),
]
