"""Full-year mock paper 5, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F5Q12F = [(0, 3), (1, 5), (5, 1), (6, 2)]        # f5q12: graph of f; x = 2 lies on the falling piece of slope -1, f(2) = 4
F5Q12G = [(0, 2), (1, 1), (3, 5), (6, 5)]        # f5q12: graph of g; x = 2 lies on the rising piece of slope 2, g(2) = 3
V5_25 = 1 + 1j                                   # f5q25: vertex of the wedge
R5_25 = sector(V5_25, math.pi/4, math.pi, hi_open=True)
PR5_25 = [('seg', V5_25, V5_25 + 5.6*cmath.exp(1j*math.pi/4), False), ('seg', V5_25, V5_25 + 5.95*cmath.exp(1j*math.pi), True),
          ('open', V5_25)]
ar5, br5 = symbols('ar5 br5', real=True)          # f5q24: the real unknowns a, b


A5 = [
# ---------------- unit 1
# [a1] 2026 #1: cubic written x^3 + ax^2 = bx + c, the given root positive (x = 4) and the other two both negative, quotient x^2 + 7x + 10
# (published: a negative given root in u1e4q1, m1q1, f2q1; x^2 + 7x + 6 in u1e8q1); options = sign of each root
Q('f5q1', U1[1], 'easy',
  F(r"إذا كان $x=4$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ لها حلَّين آخرين هما:", (r'x^{3}+3x^{2}', x**3+3*x**2), (r'18x+40', 18*x+40)),
  [O(st('-2', '-5'), S_(-2, -5), 'set'), O(st('2', '5'), S_(2, 5), 'set'), O(st('-2', '5'), S_(-2, 5), 'set'), O(st('2', '-5'), S_(2, -5), 'set')],
  r"$x^3+3x^2-18x-40=0$ ، وبالقسمة التركيبية على $(x-4)$: الناتج $x^2+7x+10$ والباقي $0$" "\n"
  r"$x^2+7x+10=(x+2)(x+5)=0 \Rightarrow x=-2,\ x=-5$",
  truth=lambda: other_roots(x**3+3*x**2-18*x-40, 4), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [c7] E (expected), template 2026 #3: remainder on x(x + 4) from the remainders on x (2) and on x + 4 (-10): the divisor x gives b at once
# (published: x(x - 3) in u1e7q6, x(x + 3) with 5 and -4 in m8q4); options = zero sign (r(4) used) x a and b swapped
Q('f5q2', U1[1], 'medium',
  r"إذا كان باقي قسمة كثير الحدود $f(x)$ على $x$ هو $2$ ، وباقي قسمته على $(x+4)$ هو $-10$ ، فإنّ باقي قسمة $f(x)$ على $x(x+4)$ هو:",
  [O('3x+2', 3*x+2), O('-3x+2', -3*x+2), O('2x+3', 2*x+3), O('2x-3', 2*x-3)],
  r"الباقي على $x(x+4)$ من الدرجة الأولى: $r(x)=ax+b$ ، و $r(0)=f(0)=2 \Rightarrow b=2$" "\n"
  r"$r(-4)=f(-4)=-10 \Rightarrow -4a+2=-10 \Rightarrow a=3$ ، فالباقي $3x+2$",
  truth=lambda: (lambda s_: s_[a]*x+s_[b])(solve([b-2, -4*a+b+10], [a, b])), tag='باقي القسمة على مقدار تربيعي'),
# [p10] E (expected; WB u1-l2 #3), template 2026 #2: (x - 1)(x^2 + 3), linear times an irreducible quadratic with no x term (published:
# (x - 1)(x^2 + 4), (2x + 1)(x^2 + 2), (x + 2)(x^2 + x + 1)); options = sign of C in (x + C) x A divided by q(1) = 4 or not (8)
Q('f5q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{3x^{2}+3x+2}{(x-1)(x^{2}+3)}', (3*x**2+3*x+2)/((x-1)*(x**2+3)))),
  [O(r'\frac{2}{x-1}+\frac{x+4}{x^{2}+3}', 2/(x-1)+(x+4)/(x**2+3)), O(r'\frac{2}{x-1}+\frac{x-4}{x^{2}+3}', 2/(x-1)+(x-4)/(x**2+3)),
   O(r'\frac{8}{x-1}+\frac{x+4}{x^{2}+3}', 8/(x-1)+(x+4)/(x**2+3)), O(r'\frac{8}{x-1}+\frac{x-4}{x^{2}+3}', 8/(x-1)+(x-4)/(x**2+3))],
  r"$A=\dfrac{3(1)^2+3(1)+2}{1^2+3}=\dfrac{8}{4}=2$" "\n"
  r"$3x^2+3x+2=2(x^2+3)+(Bx+C)(x-1)$: معامل $x^2$: $2+B=3 \Rightarrow B=1$ ، والثابت: $6-C=2 \Rightarrow C=4$",
  truth=apart((3*x**2+3*x+2)/((x-1)*(x**2+3)), x), tag='تجزئة: عامل تربيعي غير قابل للتحليل'),
# ---------------- unit 2
# [i10] E (expected), template 2026 #4: cos(A - B) from cos A = 3/5 (4th quadrant) and sin B = -12/13 (3rd quadrant) (published: sin(A - B) with 4th/2nd,
# cos(A + B) with 2nd/4th); options = sign x magnitude: -33 = both quadrant signs lost; 63 = cos B taken positive; -63 = sin A taken positive,
# or the minus of cos(A + B)
Q('f5q4', U2[1], 'medium',
  r"إذا كان: $\cos A=\frac{3}{5}$ ، $\frac{3\pi}{2}<A<2\pi$ ، و $\sin B=-\frac{12}{13}$ ، $\pi<B<\frac{3\pi}{2}$ ، فإنّ قيمة $\cos(A-B)$ تساوي:",
  [O(r'\frac{33}{65}', R(33, 65)), O(r'-\frac{33}{65}', -R(33, 65)), O(r'\frac{63}{65}', R(63, 65)), O(r'-\frac{63}{65}', -R(63, 65))],
  r"$\sin A=-\frac{4}{5}$ (الربع الرابع) ، $\cos B=-\frac{5}{13}$ (الربع الثالث)" "\n"
  r"$\cos(A-B)=\cos A\cos B+\sin A\sin B=\frac{3}{5}\cdot\left(-\frac{5}{13}\right)+\left(-\frac{4}{5}\right)\left(-\frac{12}{13}\right)=-\frac{15}{65}+\frac{48}{65}=\frac{33}{65}$",
  truth=expand_trig(cos((2*pi-acos(R(3, 5)))-(pi+asin(R(12, 13))))), tag='المجموع والفرق بمعلومية نسب في أرباع مختلفة'),
# [d1] 2026 #4: tan(theta/2) from cos theta = -15/17, theta in the 3rd quadrant (theta/2 in the 2nd: negative; published: -5/7, 7/25, -8/17, -12/13);
# options = sign (quadrant of theta/2) x reciprocal
Q('f5q5', U2[2], 'medium',
  r"إذا كان: $\pi<\theta<\frac{3\pi}{2}$ ، $\cos\theta=-\frac{15}{17}$ ، فإنّ قيمة $\tan\frac{\theta}{2}$ تساوي:",
  [O('-4', -4), O('4', 4), O(r'-\frac{1}{4}', -R(1, 4)), O(r'\frac{1}{4}', R(1, 4))],
  r"$\pi<\theta<\frac{3\pi}{2} \Rightarrow \frac{\pi}{2}<\frac{\theta}{2}<\frac{3\pi}{4}$ (الربع الثاني) فالظل سالب" "\n"
  r"$\tan\frac{\theta}{2}=-\sqrt{\dfrac{1-\cos\theta}{1+\cos\theta}}=-\sqrt{\dfrac{32/17}{2/17}}=-\sqrt{16}=-4$",
  truth=tan((2*pi-acos(-R(15, 17)))/2), tag='نصف الزاوية مع تحديد الربع'),
# [d9] E (expected; WB u2-l2 #10-12), template 2026 #5: product to sum, sin 165 cos 75 = (1/2)(sin 240 + sin 90) (published: sin sin, cos sin, 2 sin sin);
# options = sign (sin 240 negative) x factor 1/2
Q('f5q6', U2[2], 'medium',
  r"قيمة المقدار: $\sin165^\circ\cos75^\circ$ هي:",
  [O(r'\frac{2-\sqrt{3}}{4}', (2-sqrt(3))/4), O(r'\frac{2+\sqrt{3}}{4}', (2+sqrt(3))/4),
   O(r'\frac{2-\sqrt{3}}{2}', (2-sqrt(3))/2), O(r'\frac{2+\sqrt{3}}{2}', (2+sqrt(3))/2)],
  r"$\sin A\cos B=\frac12\left[\sin(A+B)+\sin(A-B)\right]$" "\n"
  r"$\sin165^\circ\cos75^\circ=\frac12\left(\sin240^\circ+\sin90^\circ\right)=\frac12\left(-\frac{\sqrt3}{2}+1\right)=\frac{2-\sqrt3}{4}$",
  truth=sin(11*pi/12)*cos(5*pi/12), tag='تحويل الضرب إلى مجموع'),
# [e6] E (expected; WB u2-l3 #6), template 2026 #8: half angle with a negative cosine, 2 cos(x/2) + sqrt2 = 0 in [0, 2 pi) (published: 2 cos(x/2) - sqrt3,
# sqrt3 tan(x/2) + 1); options = doubled or not x the second angle 5 pi/4 of x/2 kept (it gives x = 5 pi/2, outside the interval)
Q('f5q7', U2[3], 'easy',
  F(r"مجموعة حلّ المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هي:", (r'2\cos\frac{x}{2}+\sqrt{2}', 2*cos(x/2)+sqrt(2))),
  [O(st(r'\frac{3\pi}{2}'), S_(3*P/2), 'set'), O(st(r'\frac{3\pi}{4}'), S_(3*P/4), 'set'),
   O(st(r'\frac{3\pi}{2}', r'\frac{5\pi}{2}'), S_(3*P/2, 5*P/2), 'set'), O(st(r'\frac{3\pi}{4}', r'\frac{5\pi}{4}'), S_(3*P/4, 5*P/4), 'set')],
  r"$\cos\frac{x}{2}=-\frac{\sqrt2}{2}$ ، و $0\le x<2\pi \Rightarrow 0\le\frac{x}{2}<\pi$" "\n"
  r"$\frac{x}{2}=\frac{3\pi}{4} \Rightarrow x=\frac{3\pi}{2}$",
  truth=lambda: sols(2*cos(x/2)+sqrt(2), 0, 2*pi), tag='معادلة بنصف الزاوية'),
# [e10] E (expected; WB u2-l3 #10), template 2026 #8: sin 2x + 2 sin 2x cos 2x = 0, factor sin 2x (do not divide) in (0, pi) (published: the factor
# cos 2x with sqrt3 in (0, pi/2)); options = root of sin 2x = 0 kept or lost x halved or not
Q('f5q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $(0,\,\pi)$ هي:", (r'\sin 2x+2\sin 2x\cos 2x', sin(2*x)+2*sin(2*x)*cos(2*x))),
  [O(st(r'\frac{\pi}{3}', r'\frac{\pi}{2}', r'\frac{2\pi}{3}'), S_(P/3, P/2, 2*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set'),
   O(st(r'\frac{2\pi}{3}', r'\pi', r'\frac{4\pi}{3}'), S_(2*P/3, P, 4*P/3), 'set'), O(st(r'\frac{2\pi}{3}', r'\frac{4\pi}{3}'), S_(2*P/3, 4*P/3), 'set')],
  r"$\sin2x(1+2\cos2x)=0$ ، و $0<x<\pi \Rightarrow 0<2x<2\pi$" "\n"
  r"$\sin2x=0 \Rightarrow 2x=\pi$ ، أو $\cos2x=-\frac12 \Rightarrow 2x=\frac{2\pi}{3},\ \frac{4\pi}{3}$ ؛ إذن $x=\frac{\pi}{3},\ \frac{\pi}{2},\ \frac{2\pi}{3}$",
  truth=lambda: sols(sin(2*x)+2*sin(2*x)*cos(2*x), 0, pi, closed_lo=False), tag='معادلة بزاوية مضاعفة في فترة'),
# ---------------- unit 3
# [6b2] 2025s #1: ln of a product e^3 x^2, log laws first (published: x^3/e, 5x, sqrt(x)/e^3); options = u'/u vs the derivative of x^2 alone x constant 3 kept/dropped
Q('f5q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، فإنّ $f'(x)$ هي:", (r'\ln\left(e^{3}x^{2}\right)', log(exp(3)*x**2))),
  [O(r'\frac{2}{x}', 2/x), O('2x', 2*x), O(r'\frac{2}{x}+3', 2/x+3), O('2x+3', 2*x+3)],
  r"$f(x)=\ln e^3+\ln x^2=3+2\ln x$" "\n" r"$f'(x)=0+\dfrac{2}{x}=\dfrac{2}{x}$",
  truth=Dx(log(exp(3)*x**2)), tag='مشتقة الاقتران اللوغاريتمي'),
# [6l1] 2025 #4: s(t) = A sin kt in a new context (a weight on a spring; published: a pendulum weight, a fishing float), position when the velocity is zero;
# options = +-A, +-k, 0 (s = 0 solved instead of v = 0), +-Ak (the greatest speed)
Q('f5q10', U3[1], 'easy',
  F(r"يتحرّك ثقل مُعلَّق بنابض رأسيًّا إلى الأعلى وإلى الأسفل حول موضع اتزانه، ويُحدِّد الاقتران: $s(t)=«0»$ موقعه عند أيّ زمن لاحق، حيث $t$ الزمن بالثواني، و $s$ الموقع بالسنتيمترات، فإنّ موقع الثقل عندما تكون سرعته صفرًا هو:", (r'2.5\sin 4t', R(5, 2)*sin(4*t))),
  [O(r'\pm 2.5', S_(R(5, 2), -R(5, 2)), 'set', units='cm'), O(r'\pm 4', S_(4, -4), 'set', units='cm'),
   O('0', S_(0), 'set', units='cm'), O(r'\pm 10', S_(10, -10), 'set', units='cm')],
  r"$v(t)=s'(t)=2.5\times4\cos4t=10\cos4t=0 \Rightarrow \cos4t=0$" "\n"
  r"عندها $\sin4t=\pm1$ ، فالموقع $s=2.5(\pm1)=\pm2.5\ \text{cm}$",
  truth=lambda: FiniteSet(*[(R(5, 2)*sin(4*t)).subs(t, t0) for t0 in solve(diff(R(5, 2)*sin(4*t), t), t)]), tag='الحركة: اتجاه الحركة والسكون'),
# [7h] 2026 #11 and WB u3-l3 #22 (f'' = k^2 f): f'' - 16 f for e^(2x) + e^(-4x), the term e^(-4x) cancels (use 2 of 3; published: e^(2x) + e^(-x) with
# f'' - 4f; f4q11 has e^(3x) + e^(-2x) with f'' + 2f'); options = sign x surviving exponential
Q('f5q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''(x)-16f(x)$ هي:", (r'e^{2x}+e^{-4x}', exp(2*x)+exp(-4*x))),
  [O(r'-12e^{2x}', -12*exp(2*x)), O(r'12e^{2x}', 12*exp(2*x)), O(r'-12e^{-4x}', -12*exp(-4*x)), O(r'12e^{-4x}', 12*exp(-4*x))],
  r"$f'(x)=2e^{2x}-4e^{-4x}$ ، $f''(x)=4e^{2x}+16e^{-4x}$" "\n"
  r"$f''(x)-16f(x)=4e^{2x}+16e^{-4x}-16e^{2x}-16e^{-4x}=-12e^{2x}$",
  truth=diff(exp(2*x)+exp(-4*x), x, 2)-16*(exp(2*x)+exp(-4*x)), tag='المشتقات العليا وتراكيبها'),
# [7c1] 2024s #5: two piecewise-linear graphs on a grid, h = f g at x = 2 (published points: 3, 1, 1, 1); options = list from the readings:
# f'g' (-2), the minus of the quotient numerator f'g - fg' (-11), the term f g' alone (8)
Q('f5q12', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f(x)\,g(x)$ ، فإنّ $h'(2)$ هي:",
  [O('5', 5), O('-2', -2), O('-11', -11), O('8', 8)],
  r"$h'(x)=f'(x)g(x)+f(x)g'(x)$ ، ومن الشكل: $f(2)=4$ ، $f'(2)=-1$ ، $g(2)=3$ ، $g'(2)=2$" "\n"
  r"$h'(2)=(-1)(3)+(4)(2)=-3+8=5$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(2)*gv(2)+fv(2)*gs(2))(*pw(F5Q12F), *pw(F5Q12G)),
  figure=figure('f5q12', draw_two(F5Q12F, F5Q12G, 6, 5, (3.4, 3.1), (4.6, 5.2))), tag='المشتقة من التمثيل البياني'),
# [8f1] 2026 #13: log base a of (c + ln x), use 2 asked at x = 1 (ln 1 = 0); here log_5(6 + ln x) (published: log_5(1 + ln x) at e, log_2(3 + ln x)
# at e, log_2(4 + ln x) at e^2; f2q13 has log_2(5 + ln x) at e); options = ln 1 taken as 0 or as 1 x the factor ln a kept or dropped
Q('f5q13', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(1)$ هي:", (r'\log_{5}(6+\ln x)', log(6+log(x), 5))),
  [O(r'\frac{1}{6\ln 5}', 1/(6*log(5))), O(r'\frac{1}{7\ln 5}', 1/(7*log(5))), O(r'\frac{1}{6}', R(1, 6)), O(r'\frac{1}{7}', R(1, 7))],
  r"$f'(x)=\dfrac{1}{(6+\ln x)\ln5}\cdot\dfrac{1}{x}$" "\n" r"$f'(1)=\dfrac{1}{(6+0)\ln5}\cdot1=\dfrac{1}{6\ln5}$",
  truth=Dx(log(6+log(x), 5)).subs(x, 1), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8c1] 2026r #8: x of the horizontal tangent of a^(quadratic), here 3^(x^2 + 4x) opening upwards with a negative vertex (published: 2^(4 - x^2), 4^(2x - x^2));
# options = list (the zeros 0 and -4 of the exponent, the sign slip 2x + 4 = 0 -> x = 2)
Q('f5q14', U3[3], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ قيمة $x$ التي يكون عندها لمنحنى الاقتران $f(x)$ مماس أفقيّ هي:", (r'3^{x^{2}+4x}', 3**(x**2+4*x))),
  [O('-2', -2), O('0', 0), O('-4', -4), O('2', 2)],
  r"$f'(x)=3^{x^2+4x}\cdot\ln3\cdot(2x+4)$" "\n" r"$3^{x^2+4x}\ln3\ne0$ ، إذن $2x+4=0 \Rightarrow x=-2$",
  truth=lambda: solve(Dx(3**(x**2+4*x)), x)[0], tag='مشتقة الاقتران الأسي'),
# [8m] 2026r #11: k a^(1/(t+1)) with a fractional base in a new context (gazelles in a reserve; published: bees 1/16, fish 1/8 with t + 2), base 1/27 at t = 2
# (the cube root 1/3), the unit in the stem only; options = sign x magnitude (the square of (t + 1) missing: 60 ln 27)
Q('f5q15', U3[3], 'hard',
  F(r"إذا كان الاقتران: $N(t)=«0»\ ,\ t\ge 0$ يُمثّل عدد الغزلان في محمية طبيعية بعد $t$ شهر من إطلاقها فيها، فإنّ معدّل نموّ عدد الغزلان بعد شهرين (بالغزال لكلّ شهر) هو:",
    (r'540\left(\frac{1}{27}\right)^{\frac{1}{t+1}}', 540*R(1, 27)**(1/(t+1)))),
  [O(r'20\ln 27', 20*log(27)), O(r'-20\ln 27', -20*log(27)), O(r'60\ln 27', 60*log(27)), O(r'-60\ln 27', -60*log(27))],
  r"$N'(t)=540\left(\frac{1}{27}\right)^{\frac{1}{t+1}}\cdot\ln\frac{1}{27}\cdot\dfrac{-1}{(t+1)^2}$" "\n"
  r"$N'(2)=540\cdot\frac13\cdot(-\ln27)\cdot\left(-\frac19\right)=20\ln27$",
  truth=diff(540*R(1, 27)**(1/(t+1)), t).subs(t, 2), tag='معدل التغير في سياق حياتي'),
# [l4f] E (expected; WB u3-l4 #15), template 2025s #7: the first-quadrant point of x^2 + 3y^2 = 28 with slope -2/3 (published: x^2 + 4y^2 = 52 with -3/4);
# options = points: the coordinates swapped, y^2 = 4 read as y = 4 (x = 2y = 8), the other lattice point (5, 1) of the curve (slope -5/3 there)
Q('f5q16', U3[4], 'medium',
  F(r"إحداثيا النقطة الواقعة في الربع الأول على منحنى العلاقة: $«0»=28$ ، التي يكون عندها ميل المماس $-\frac{2}{3}$ ، هما:", (r'x^{2}+3y^{2}', x**2+3*y**2)),
  [O(r'(4,\ 2)', Tuple(4, 2), 'tuple'), O(r'(2,\ 4)', Tuple(2, 4), 'tuple'), O(r'(5,\ 1)', Tuple(5, 1), 'tuple'), O(r'(8,\ 4)', Tuple(8, 4), 'tuple')],
  r"$2x+6y\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{x}{3y}=-\dfrac{2}{3} \Rightarrow x=2y$" "\n"
  r"$(2y)^2+3y^2=28 \Rightarrow 7y^2=28 \Rightarrow y^2=4 \Rightarrow y=2$ (الربع الأول) ، و $x=4$",
  truth=lambda: [Tuple(s_[x], s_[y]) for s_ in solve([x**2+3*y**2-28, numer(together(idiff(x**2+3*y**2-28, y, x)+R(2, 3)))], [x, y], dict=True)
                 if s_[x] > 0 and s_[y] > 0][0], tag='مماس منحنى علاقة ضمنية'),
# [l4g] E (expected; WB u3-l4 #14: (x + y)^3 = x^2 + y at (1, 0)), template 2025s #5: slope of the normal to (x + y)^2 = 5x^2 - y at (1, 1), a power of
# x + y with x^2 on the right as the book (published: (x + y)^3 = x + 8y at (1, 0); at (1, 0) every such curve gives an integer normal slope, whose
# option sets are taken, and -3/2 is f2q17's set); options = tangent vs normal slope x sign
Q('f5q17', U3[4], 'medium',
  F(r"ميل العمودي على المماس لمنحنى العلاقة: $«0»=«1»$ عند النقطة $(1,\,1)$ هو:", (r'(x+y)^{2}', (x+y)**2), (r'5x^{2}-y', 5*x**2-y)),
  [O(r'-\frac{5}{6}', -R(5, 6)), O(r'\frac{5}{6}', R(5, 6)), O(r'\frac{6}{5}', R(6, 5)), O(r'-\frac{6}{5}', -R(6, 5))],
  r"$2(x+y)\left(1+\dfrac{dy}{dx}\right)=10x-\dfrac{dy}{dx}$ ، وعند $(1,1)$: $4+4y'=10-y' \Rightarrow y'=\frac65$" "\n"
  r"ميل العمودي: $m=-\dfrac{1}{6/5}=-\dfrac56$",
  truth=-1/imp((x+y)**2-5*x**2+y, (1, 1)), tag='العمودي على المماس لمنحنى علاقة ضمنية'),
# [10i] 2026r #13: sphere, dr/dt -> dV/dt at r (units in the options), new context: a hailstone growing (published: a soap bubble, a beach ball, a snowball);
# options = dr/dt forgotten (144 pi), (r^3)' written r^2 (12 pi), V itself times dr/dt (72 pi)
Q('f5q18', U3[5], 'easy',
  r"حبّة بَرَد كروية الشكل، يزداد طول نصف قطرها بمعدّل $\frac{1}{4}\ \text{mm/min}$ ، فإنّ معدّل تغيّر حجمها عندما يكون طول نصف قطرها $6\ \text{mm}$ هو:",
  [O(r'36\pi', 36*pi, units='mm^3/min'), O(r'144\pi', 144*pi, units='mm^3/min'), O(r'12\pi', 12*pi, units='mm^3/min'), O(r'72\pi', 72*pi, units='mm^3/min')],
  r"$V=\frac43\pi r^3 \Rightarrow \dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt}$" "\n"
  r"$\dfrac{dV}{dt}=4\pi(6)^2\cdot\frac14=36\pi\ \text{mm}^3\text{/min}$",
  truth=(diff(R(4, 3)*pi*x**3, x)*R(1, 4)).subs(x, 6), tag='معدلات مرتبطة: كرة'),
# ---------------- unit 4
# [11e] 2024s #21: z = a + ik with |z| and an Arg interval -> k, here the 2nd quadrant (published: 3rd, 4th); options = sign (quadrant from the interval)
# x magnitude (sqrt(10 - 6) = 2, the moduli subtracted without squaring)
Q('f5q19', U4[1], 'medium',
  r"إذا كان: $z=-6+ik$ ، وكان: $|z|=10$ ، و $\frac{\pi}{2}<\text{Arg}(z)<\pi$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('8', 8), O('-8', -8), O('2', 2), O('-2', -2)],
  r"$|z|=\sqrt{(-6)^2+k^2}=10 \Rightarrow 36+k^2=100 \Rightarrow k^2=64 \Rightarrow k=\pm8$" "\n"
  r"$\frac{\pi}{2}<\text{Arg}(z)<\pi$: الربع الثاني، فالجزء التخيلي موجب: $k=8$",
  truth=lambda: [r_ for r_ in solve(36+X**2-100, X) if im(-6+r_*I) > 0][0], tag='إيجاد ثابت بمعلومية المقياس', lead=NOTE_I(19, 25)),
# [11l] 2025s #20: |z| = 4 and Arg(conj z) = -2 pi/3 -> z in the 2nd quadrant (published: 5 pi/6 -> 3rd quadrant, -pi/6 -> 1st);
# options = z vs conj z x the values of cos and sin of the reference angle swapped
Q('f5q20', U4[1], 'medium',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $|z|=4$ ، $\text{Arg}(\bar{z})=-\frac{2\pi}{3}$ ، فإنّ الصورة القياسية للعدد المركّب $z$ هي:",
  [O(r'-2+2\sqrt{3}i', -2+2*sqrt(3)*I), O(r'-2-2\sqrt{3}i', -2-2*sqrt(3)*I), O(r'-2\sqrt{3}+2i', -2*sqrt(3)+2*I), O(r'-2\sqrt{3}-2i', -2*sqrt(3)-2*I)],
  r"$\text{Arg}(z)=-\text{Arg}(\bar z)=\frac{2\pi}{3}$" "\n"
  r"$z=4\left(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3}\right)=4\left(-\frac12+\frac{\sqrt3}{2}i\right)=-2+2\sqrt3\,i$",
  truth=conjugate(expand(4*(cos(-2*pi/3)+I*sin(-2*pi/3)))), tag='من الصورة المثلثية إلى الصورة القياسية'),
# [12F] 2026r #21 (z/w): first item of the shared stem (form 2 of the ten pairs: z/w ; 2z - 3w); options = real part (i^2 = -1 vs +1)
# x imaginary part (the numerator multiplied by w instead of its conjugate: 3 vs 2)
Q('f5q21', U4[2], 'easy',
  r"ناتج $\dfrac{z}{w}$ بالصورة القياسية هو:",
  [O('-2+3i', -2+3*I), O('3+3i', 3+3*I), O('-2+2i', -2+2*I), O('3+2i', 3+2*I)],
  r"$\dfrac{1+5i}{1-i}\cdot\dfrac{1+i}{1+i}=\dfrac{1+i+5i+5i^2}{1-i^2}=\dfrac{-4+6i}{2}=-2+3i$",
  truth=expand(simplify((1+5*I)/(1-I))), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=1+5i$ ، $w=1-i$", 21, 22)),
# [12F] 2026r #22 (2z - 3w): second item of the shared stem (form 2); options = overall sign (3w - 2z) x imaginary part 13 vs 7 (-3(-i) taken as -3i), as the model
Q('f5q22', U4[2], 'medium',
  r"ناتج $2z-3w$ هو:",
  [O('-1+13i', -1+13*I), O('1-13i', 1-13*I), O('-1+7i', -1+7*I), O('1-7i', 1-7*I)],
  r"$2z=2+10i$ ، $3w=3-3i$" "\n" r"$2z-3w=2+10i-3+3i=-1+13i$",
  truth=expand(2*(1+5*I)-3*(1-I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12j1] 2026 #23: quadratic with a given complex root, use 2: a negative real part, -5 + 2i (published roots: 1 + 3i, -2 + i, 3 - i, -1 + 2i, 3 - 2i);
# options = sign of the sum x sum and product swapped
IndexQ('f5q23', U4[2], 'easy',
  r"المعادلة التربيعية ذات المعاملات الحقيقية التي أحد جذريها العدد المركّب $(-5+2i)$ هي:",
  [T(r'$x^{2}+10x+29=0$', x**2+10*x+29), T(r'$x^{2}-10x+29=0$', x**2-10*x+29), T(r'$x^{2}+29x+10=0$', x**2+29*x+10), T(r'$x^{2}-29x+10=0$', x**2-29*x+10)],
  r"الجذر الآخر هو المرافق $-5-2i$ ، ومجموع الجذرين $-10$ ، وحاصل ضربهما $(-5)^2+2^2=29$" "\n"
  r"المعادلة: $x^2-(-10)x+29=0$ ، أي $x^2+10x+29=0$",
  truth=lambda vals: only(vals, lambda v: simplify(expand(v.subs(x, -5+2*I))) == 0), tag='معادلة تربيعية بمعلومية جذر مركب'),
# [12a1] 2023 #21: (a^2 + b^2)/(a + bi) = -3 + 5i -> a x b (the quotient is the conjugate a - bi; published right sides: 5 - 2i, 4 + 2i);
# options = product vs sum x sign of b (the quotient read as a + bi)
Q('f5q24', U4[2], 'medium',
  r"إذا كان: $\dfrac{a^{2}+b^{2}}{a+bi}=-3+5i$ ، حيث $a$ و $b$ عددان حقيقيان لا يساوي أيٌّ منهما الصفر، فإنّ قيمة $a\times b$ هي:",
  [O('15', 15), O('-15', -15), O('-8', -8), O('2', 2)],
  r"$\dfrac{a^2+b^2}{a+bi}=\dfrac{(a+bi)(a-bi)}{a+bi}=a-bi$" "\n"
  r"$a-bi=-3+5i \Rightarrow a=-3$ ، $-b=5 \Rightarrow b=-5$ ، و $a\times b=(-3)(-5)=15$",
  truth=lambda: [s_[ar5]*s_[br5] for s_ in solve([re(expand(ar5**2+br5**2-(ar5+br5*I)*(-3+5*I))), im(expand(ar5**2+br5**2-(ar5+br5*I)*(-3+5*I)))],
                                                [ar5, br5], dict=True) if s_[ar5] != 0][0], tag='تساوي عددين مركبين'),
# [13e] 2025s #23: a wedge from the point 1 + i (open vertex), the ray at pi/4 solid and the ray at pi dashed (published vertices: 2 - i, 1 + 2i, -2 - i,
# -1 + 2i); options = vertex sign x which ray is strict
IndexQ('f5q25', U4[3], 'medium',
  r"متباينة المحل الهندسي (بدلالة $z$) التي تُمثِّل المنطقة المُظلَّلة في الشكل الآتي هي:",
  [T(r'$\frac{\pi}{4}\le\text{Arg}(z-1-i)<\pi$', R5_25),
   T(r'$\frac{\pi}{4}<\text{Arg}(z-1-i)\le\pi$', sector(V5_25, math.pi/4, math.pi, lo_open=True)),
   T(r'$\frac{\pi}{4}\le\text{Arg}(z+1+i)<\pi$', sector(-V5_25, math.pi/4, math.pi, hi_open=True)),
   T(r'$\frac{\pi}{4}<\text{Arg}(z+1+i)\le\pi$', sector(-V5_25, math.pi/4, math.pi, lo_open=True))],
  r"رأس المنطقة النقطة $(1,1)$ أي العدد $1+i$ ، فالسعة للعدد $z-(1+i)=z-1-i$" "\n"
  r"الشعاع عند $\frac{\pi}{4}$ متصل: $\frac{\pi}{4}\le$ ، والشعاع عند $\pi$ متقطّع: $<\pi$",
  truth=region_truth(R5_25, PR5_25, 5), figure=figure('f5q25', fig_region2(R5_25, PR5_25, 5), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
