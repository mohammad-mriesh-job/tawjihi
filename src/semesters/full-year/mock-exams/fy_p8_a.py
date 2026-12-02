"""Full-year mock paper 8, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F8Q14 = [(0, 1), (4, 3), (6, 0)]                 # f8q14: graph of f; x = 5 lies on the falling piece of slope -3/2
G8Q14 = [(0, 4), (2, 6), (6, 2)]                 # f8q14: graph of g; g(3) = 5 on the piece of slope -1


def pol8(r_, th_):
    """r(cos th + i sin th) as an exact complex number (f8q21 options)."""
    return r_*(cos(th_) + I*sin(th_))


A8 = [
# ---------------- unit 1
# [a6] E (expected; WB u1-l1 #7), template 2026 #1: complete factorisation, leading coefficient 4, no root given; x = 1 by trial and the
# quotient 4x^2 + 13x + 3 = (x + 3)(4x + 1), three different factors (published: 3x^3 - 2x^2 - 5x + 4 with a repeated factor,
# 5x^3 - 2x^2 - 13x - 6 with the first zero -1); options = signs of (x - 1)(x + 3) x sign of (4x + 1)
Q('f8q1', U1[1], 'medium',
  F(r"التحليل الكامل لكثير الحدود: $«0»$ هو:", (r'4x^{3}+9x^{2}-10x-3', 4*x**3+9*x**2-10*x-3)),
  [O(r'(x-1)(x+3)(4x+1)', (x-1)*(x+3)*(4*x+1)), O(r'(x+1)(x-3)(4x+1)', (x+1)*(x-3)*(4*x+1)),
   O(r'(x-1)(x+3)(4x-1)', (x-1)*(x+3)*(4*x-1)), O(r'(x+1)(x-3)(4x-1)', (x+1)*(x-3)*(4*x-1))],
  r"$x=1$ صفر: $4+9-10-3=0$ ، والقسمة التركيبية على $(x-1)$ تعطي $4x^2+13x+3$" "\n"
  r"$4x^2+13x+3=(x+3)(4x+1)$ ، إذن $f(x)=(x-1)(x+3)(4x+1)$",
  truth=factor(4*x**3+9*x**2-10*x-3), tag='التحليل الكامل لكثير حدود'),
# [c4] 2026 #3: relation between the remainders, the remainder on (x - 2) is TWICE the remainder on (x + 2) -> k, the unknown is the
# coefficient of x^2 (published: 3 more than with (x - 2), (x + 1); twice with (x - 3), (x + 1) and with (x - 1), (x + 1));
# options = the actual results of the slips: the relation reversed (-5), (-2)^3 taken as +8 (-4), both (-1)
Q('f8q2', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-2)$ يساوي مثلَي باقي قسمته على $(x+2)$ ، فإنّ قيمة الثابت $k$ هي:",
    (r'x^{3}+kx^{2}-x+2', x**3+k*x**2-x+2)),
  [O('4', 4), O('-5', -5), O('-4', -4), O('-1', -1)],
  r"$f(2)=8+4k-2+2=4k+8$ ، $f(-2)=-8+4k+2+2=4k-4$" "\n"
  r"$4k+8=2(4k-4) \Rightarrow 4k+8=8k-8 \Rightarrow 4k=16 \Rightarrow k=4$",
  truth=lambda: solve(rem(x**3+k*x**2-x+2, 2)-2*rem(x**3+k*x**2-x+2, -2), k)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [p1] 2026 #2: (ax + b)/(x - c)^2 with a negative constant, (2x - 13)/(x - 5)^2, here B comes out NEGATIVE (use 1; published: B > 0 with
# (x + 2)^2, (x + 4)^2, (x - 4)^2, (x - 2)^2; paper 4: (11 - 2x)/(x - 3)^2); options = sign of B, A and B swapped, the constant term -13
# taken as B (the product A x 5 forgotten)
Q('f8q3', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{2x-13}{(x-5)^{2}}', (2*x-13)/(x-5)**2)),
  [O(r'\frac{2}{x-5}-\frac{3}{(x-5)^{2}}', 2/(x-5)-3/(x-5)**2), O(r'\frac{2}{x-5}+\frac{3}{(x-5)^{2}}', 2/(x-5)+3/(x-5)**2),
   O(r'-\frac{3}{x-5}+\frac{2}{(x-5)^{2}}', -3/(x-5)+2/(x-5)**2), O(r'\frac{2}{x-5}-\frac{13}{(x-5)^{2}}', 2/(x-5)-13/(x-5)**2)],
  r"$\dfrac{2x-13}{(x-5)^2}=\dfrac{A}{x-5}+\dfrac{B}{(x-5)^2} \Rightarrow 2x-13=A(x-5)+B$" "\n"
  r"معامل $x$: $A=2$ ، وعند $x=5$: $B=10-13=-3$",
  truth=(2*x-13)/(x-5)**2, tag='تجزئة: عامل خطي مكرر'),
# ---------------- unit 2
# [i2] 2026 #6 (cos x + sin x tan x = sec x): which is equivalent to sec^2 x / tan x - tan x (common denominator -> Pythagorean
# sec^2 x - tan^2 x = 1 -> one reciprocal: cot x, use 3); options = 1 - sin^2 x replaced by sin^2 x on the sin/cos route (tan x),
# the identity with the wrong sign (-cot x), tan x cancelled inside a sum (1)
Q('f8q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\sec^{2}x}{\tan x}-\tan x', sec(x)**2/tan(x)-tan(x))),
  [O(r'\cot x', cot(x)), O(r'\tan x', tan(x)), O(r'-\cot x', -cot(x)), O('1', 1)],
  r"$\dfrac{\sec^2x}{\tan x}-\tan x=\dfrac{\sec^2x-\tan^2x}{\tan x}$" "\n"
  r"$\sec^2x-\tan^2x=1$ ، إذن المقدار يساوي $\dfrac{1}{\tan x}=\cot x$",
  truth=sec(x)**2/tan(x)-tan(x), tag='المتطابقات الأساسية'),
# [i9] E (expected), template 2026 #4: tan(A + B) from tan A = 2, tan B = 3 (first use: the two values given; published: 3 and 1/2 -> -7,
# and tan(pi/4 - x)); options = sign in the numerator x sign in the denominator (5/7: denominator 1 + tan tan; 1/5: numerator tan - tan;
# -1/7 = tan(A - B))
Q('f8q5', U2[1], 'medium',
  r"إذا كان: $\tan A=2$ ، $\tan B=3$ ، فإنّ قيمة $\tan(A+B)$ هي:",
  [O('-1', -1), O(r'\frac{5}{7}', R(5, 7)), O(r'\frac{1}{5}', R(1, 5)), O(r'-\frac{1}{7}', -R(1, 7))],
  r"$\tan(A+B)=\dfrac{\tan A+\tan B}{1-\tan A\tan B}=\dfrac{2+3}{1-6}=\dfrac{5}{-5}=-1$",
  truth=expand_trig(tan(atan(2)+atan(3))), tag='ظل المجموع بمعلومية قيمتي الظل'),
# [d3] E (expected), template 2026 #4: sin 2 theta from cos theta = -2/3 in the 3rd quadrant, a surd sine (use 1; paper 7: cos 2 theta from
# sin theta = -8/17; published: sin theta = 5/13, tan theta = -1/4; the 3-4-5 option set is m1q7's, cos theta = -1/3 is m6q5's); both
# ratios negative, so sin 2 theta > 0; options = sign (sin theta taken positive) x sin 2 theta vs cos 2 theta
Q('f8q6', U2[2], 'medium',
  r"إذا كان: $\cos\theta=-\frac{2}{3}$ ، $\pi<\theta<\frac{3\pi}{2}$ ، فإنّ قيمة $\sin2\theta$ هي:",
  [O(r'\frac{4\sqrt{5}}{9}', 4*sqrt(5)/9), O(r'-\frac{4\sqrt{5}}{9}', -4*sqrt(5)/9), O(r'-\frac{1}{9}', -R(1, 9)), O(r'\frac{1}{9}', R(1, 9))],
  r"$\theta$ في الربع الثالث: $\sin\theta=-\sqrt{1-\frac49}=-\sqrt{\frac59}=-\frac{\sqrt5}{3}$" "\n"
  r"$\sin2\theta=2\sin\theta\cos\theta=2\left(-\frac{\sqrt5}{3}\right)\left(-\frac23\right)=\frac{4\sqrt5}{9}$",
  truth=expand_trig(sin(2*(pi+acos(R(2, 3))))), tag='ضعف الزاوية بمعلومية نسبة'),
# [e2] 2026 #8 (4 sin x + sqrt2 sec x = 0 on (pi, 2 pi)): another pair, sec x with csc x: sec x csc x + 4 = 0, multiplied by sin x cos x (one
# step, as the model's cos x) -> sin 2x = -1/2 on another half-period interval, (-pi/2, pi/2) (use 1; paper 2: cos with csc on (0, pi);
# paper 7: tan with sec^2 on (pi/2, 3 pi/2); published: sin-sec and cos-csc on (pi, 2 pi)); options = halved or not x 2x solved in (-pi, pi)
# or in the first turn [0, 2 pi) (shifted out of the interval), the model's grid
Q('f8q7', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $\left(-\frac{\pi}{2},\,\frac{\pi}{2}\right)$ هي:", (r'\sec x\csc x+4', sec(x)*csc(x)+4)),
  [O(st(r'-\frac{5\pi}{12}', r'-\frac{\pi}{12}'), S_(-5*P/12, -P/12), 'set'), O(st(r'-\frac{5\pi}{6}', r'-\frac{\pi}{6}'), S_(-5*P/6, -P/6), 'set'),
   O(st(r'\frac{7\pi}{12}', r'\frac{11\pi}{12}'), S_(7*P/12, 11*P/12), 'set'), O(st(r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(7*P/6, 11*P/6), 'set')],
  r"نضرب في $\sin x\cos x\ne0$: $1+4\sin x\cos x=0 \Rightarrow 1+2\sin2x=0 \Rightarrow \sin2x=-\frac12$" "\n"
  r"$x\in\left(-\frac{\pi}{2},\frac{\pi}{2}\right) \Rightarrow 2x\in(-\pi,\pi)$: $2x=-\frac{5\pi}{6},\ -\frac{\pi}{6} \Rightarrow x=-\frac{5\pi}{12},\ -\frac{\pi}{12}$",
  truth=lambda: sols(sec(x)*csc(x)+4, -pi/2, pi/2, closed_lo=False), tag='معادلة فيها مقلوب نسبة وزاوية مضاعفة'),
# [e18] E (expected), template 2026 #6: which value is NOT a solution of 2 cos x - 1 = 0 (general solution x = +-pi/3 + 2n pi; published:
# sqrt2 sin x + 1 = 0); options = two angles beyond 2 pi and one negative angle that ARE solutions; the answer 8 pi/3 = 2 pi/3 + 2 pi is
# the reference angle put in the wrong quadrant
IndexQ('f8q8', U2[3], 'easy',
  F(r"أيُّ الآتية **ليس** حلًّا للمعادلة: $«0»=0$ ؟", (r'2\cos x-1', 2*cos(x)-1)),
  [O(r'\frac{8\pi}{3}', 8*P/3), O(r'\frac{7\pi}{3}', 7*P/3), O(r'\frac{11\pi}{3}', 11*P/3), O(r'-\frac{\pi}{3}', -P/3)],
  r"$\cos x=\frac12$ ، فالحل العام: $x=\frac{\pi}{3}+2n\pi$ أو $x=-\frac{\pi}{3}+2n\pi$" "\n"
  r"$\frac{7\pi}{3}=\frac{\pi}{3}+2\pi$ ✔ ، $\frac{11\pi}{3}=-\frac{\pi}{3}+4\pi$ ✔ ، $-\frac{\pi}{3}$ ✔" "\n"
  r"أما $\frac{8\pi}{3}=\frac{2\pi}{3}+2\pi$ فجيب تمامها $-\frac12$ ، إذن ليست حلًّا.",
  truth=lambda vals: only(vals, lambda v_: not same(2*cos(v_)-1, 0)), tag='الحل العام: أيّ القيم ليست حلًّا'),
# ---------------- unit 3
# [6a2] 2025s #2: f'(pi/2) of 5 sin x + 3 pi cos x, the pi coefficient survives (published: 3 sin x + 2 pi cos x at 3 pi/2, 2 cos x + pi sin x
# at pi); options = sign x which term, as the model (5 is also f(pi/2))
Q('f8q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{\pi}{2}\right)$ هي:", (r'5\sin x+3\pi\cos x', 5*sin(x)+3*pi*cos(x))),
  [O(r'-3\pi', -3*pi), O(r'3\pi', 3*pi), O('5', 5), O('-5', -5)],
  r"$f'(x)=5\cos x-3\pi\sin x$" "\n" r"$f'\left(\frac{\pi}{2}\right)=5(0)-3\pi(1)=-3\pi$",
  truth=Dx(5*sin(x)+3*pi*cos(x)).subs(x, pi/2), tag='مشتقات الاقترانات المثلثية'),
# [6i] 2024 #6: x where the tangent to 2e^x - 5x is parallel to x - y + 4 = 0 (WB u3-l1 #9 type e^x - kx; published: ln x^4, 3x - 4 ln x,
# e^{2x} - 5x); options = slope sign (-a/b vs a/b) x the factor 2 of 2e^x divided out or not (ln 2, ln 6, ln 4)
Q('f8q10', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ الإحداثي $x$ للنقطة التي يكون عندها المماس موازيًا للمستقيم الذي معادلته: $x-y+4=0$ هو:",
    (r'2e^{x}-5x', 2*exp(x)-5*x)),
  [O(r'\ln 3', log(3)), O(r'\ln 2', log(2)), O(r'\ln 6', log(6)), O(r'\ln 4', log(4))],
  r"ميل المستقيم $x-y+4=0$ هو $-\dfrac{1}{-1}=1$" "\n" r"$f'(x)=2e^x-5=1 \Rightarrow 2e^x=6 \Rightarrow e^x=3 \Rightarrow x=\ln3$",
  truth=lambda: solve(diff(2*exp(x)-5*x, x)-1, x)[0], tag='مماس يوازي مستقيمًا معلومًا'),
# [7e1] 2026 #12: a decreasing quantity k/(t + c)^2 in a new context, the thickness of the ice on a lake 54/(t + 1)^2 cm at t = 2 days (use 1;
# published: the speed of a ball, a patient's temperature; paper 6: a baby's mass a - k/(t + c)); units in the stem and the options;
# options = sign x the factor 2 of the power dropped (2026 #12 grid)
Q('f8q11', U3[2], 'medium',
  F(r"إذا أمكن التعبير عن سُمك طبقة الجليد على سطح بحيرة في فصل الربيع بالاقتران: $L(t)=«0»$ ، حيث $t$ الزمن بالأيام، و $L$ السُّمك بالسنتيمترات، فإنّ معدّل تغيّر سُمك طبقة الجليد عندما $t=1$ هو:",
    (r'\frac{54}{(t+2)^{2}}', 54/(t+2)**2)),
  [O('-4', -4, units='cm/day'), O('4', 4, units='cm/day'), O('-2', -2, units='cm/day'), O('2', 2, units='cm/day')],
  r"$L(t)=54(t+2)^{-2} \Rightarrow L'(t)=-108(t+2)^{-3}=-\dfrac{108}{(t+2)^3}$" "\n" r"$L'(1)=-\dfrac{108}{27}=-4\ \text{cm/day}$",
  truth=diff(54/(t+2)**2, t).subs(t, 1), tag='معدل التغير في سياق حياتي'),
# [l2e] E (expected; WB u3-l2 #18), template 2024 #5 (second derivative at a point): f = ln x / x^2, f''(1) (another quotient with ln than
# the book's ln x / x and the published 4 ln x / x); options = sign (numerator order of the quotient rule) x slip (derivative of 1 - 2 ln x
# taken +2/x)
Q('f8q12', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، $x>0$ ، فإنّ $f''(1)$ هي:", (r'\frac{\ln x}{x^{2}}', log(x)/x**2)),
  [O('-5', -5), O('5', 5), O('-1', -1), O('1', 1)],
  r"$f'(x)=\dfrac{\frac1x\cdot x^2-2x\ln x}{x^4}=\dfrac{1-2\ln x}{x^3}$" "\n"
  r"$f''(x)=\dfrac{-\frac2x\cdot x^3-3x^2(1-2\ln x)}{x^6}=\dfrac{6\ln x-5}{x^4}$ ، و $f''(1)=-5$",
  truth=diff(log(x)/x**2, x, 2).subs(x, 1), tag='المشتقات العليا'),
# [8f6] 2026r #9: dy/dx of log(3x^2 + 2x), base 10 unwritten, domain x > 0 given (published: log(4x - x^3), log(x^3 + 3x)); options = list
# (ln 10 in the denominator, in the numerator, missing; the fraction upside down)
Q('f8q13', U3[3], 'easy',
  r"إذا كان: $y=\log(3x^{2}+2x)\ ,\ x>0$ ، فإنّ $\dfrac{dy}{dx}$ هي:",
  [O(r'\frac{6x+2}{(3x^{2}+2x)\ln 10}', (6*x+2)/((3*x**2+2*x)*log(10))), O(r'\frac{(6x+2)\ln 10}{3x^{2}+2x}', (6*x+2)*log(10)/(3*x**2+2*x)),
   O(r'\frac{6x+2}{3x^{2}+2x}', (6*x+2)/(3*x**2+2*x)), O(r'\frac{3x^{2}+2x}{6x+2}', (3*x**2+2*x)/(6*x+2))],
  r"$y=\dfrac{\ln(3x^2+2x)}{\ln10}$ ، إذن $\dfrac{dy}{dx}=\dfrac{1}{\ln10}\cdot\dfrac{6x+2}{3x^2+2x}=\dfrac{6x+2}{(3x^2+2x)\ln10}$",
  truth=diff(log(3*x**2+2*x)/log(10), x), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8k2] E (expected: chain rule from two graphs), template 2026 #14: h = f(g(x)) from two piecewise-linear graphs, h'(3) with g(3) = 5 on the
# falling piece of f (published: h'(1) with g(1) = 4, g'(1) = 2); options = f' evaluated at g(a) vs at a x sign
Q('f8q14', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f\big(g(x)\big)$ ، فإنّ $h'(3)$ هي:",
  [O(r'\frac{3}{2}', R(3, 2)), O(r'-\frac{3}{2}', -R(3, 2)), O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{2}', R(1, 2))],
  r"من الشكل: $g(3)=5$ ، $g'(3)=-1$ ، و $f'(5)=-\frac32$ (ميل القطعة من $(4,3)$ إلى $(6,0)$)" "\n"
  r"$h'(3)=f'\big(g(3)\big)\cdot g'(3)=f'(5)\cdot g'(3)=\left(-\frac32\right)(-1)=\frac32$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(gv(3))*gs(3))(*pw(F8Q14), *pw(G8Q14)),
  figure=figure('f8q14', draw_two(F8Q14, G8Q14, 6, 6, (0.95, 2.2), (3.75, 5.1)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [l3h] E (expected; essays 2023-2025: the second derivative of a parametric curve), template 2026 #15: x = t^2 + 1, y = 2t^3 at t = 1, one
# division (published m4q20: x = ln t, y = t^2); options = the value, d/dt(dy/dx) not divided by dx/dt, y''(t)/x''(t), (dy/dx)^2
Q('f8q15', U3[3], 'medium',
  F(r"إذا كان: $x=«0»$ ، $y=«1»$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عندما $t=1$ تساوي:", (r't^{2}+1', t**2+1), (r'2t^{3}', 2*t**3)),
  [O(r'\frac{3}{2}', R(3, 2)), O('3', 3), O('6', 6), O('9', 9)],
  r"$\dfrac{dy}{dx}=\dfrac{6t^2}{2t}=3t$ ، و $\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)=3$" "\n"
  r"$\dfrac{d^2y}{dx^2}=\dfrac{3}{2t}$ ، وعند $t=1$: $\dfrac32$",
  truth=(diff(diff(2*t**3, t)/diff(t**2+1, t), t)/diff(t**2+1, t)).subs(t, 1), tag='المشتقة الثانية للمعادلات الوسيطية'),
# [9c] 2026 #17: tangent at a lattice point of another radical relation, sqrt x - sqrt y = 1 at (9, 4), the X-intercept (use 2; published:
# y-intercepts of sqrt x + sqrt y = 7, 1/x + 1/y, cube roots, x^2 - xy + y^2, x^3 + y^3; paper 3: x^2 + xy; paper 7: sqrt x + sqrt y = 6);
# options = values from slips as the model (the y-intercept, the slope's sign, -y1/m without x1)
Q('f8q16', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=1$ عند النقطة $(9,\,4)$ ، فإنّ المقطع $x$ للمستقيم $l$ هو:", (r'\sqrt{x}-\sqrt{y}', sqrt(x)-sqrt(y))),
  [O('3', 3), O('15', 15), O('-6', -6), O('-2', -2)],
  r"$\dfrac{1}{2\sqrt x}-\dfrac{1}{2\sqrt y}\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=\dfrac{\sqrt y}{\sqrt x}=\dfrac23$" "\n"
  r"$l$: $y-4=\dfrac23(x-9)$ ، وعند $y=0$: $x-9=-6 \Rightarrow x=3$",
  truth=tangent_x_intercept(sqrt(x)-sqrt(y)-1, (9, 4)), tag='مماس منحنى علاقة ضمنية'),
# [l4b] E (expected; WB u3-l4 #2), template 2026 #16: xy = sin(y - x) at (0, pi) (published: xy = sin(x + 2y) at (pi, 0)); options = cos(pi)
# = -1 vs +1 x inner derivative (y' - 1) vs (y' + 1)
Q('f8q17', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(0,\,\pi)$ هي:", (r'xy', x*y), (r'\sin(y-x)', sin(y-x))),
  [O(r'1-\pi', 1-pi), O(r'\pi+1', pi+1), O(r'-\pi-1', -pi-1), O(r'\pi-1', pi-1)],
  r"$y+x\dfrac{dy}{dx}=\cos(y-x)\left(\dfrac{dy}{dx}-1\right)$" "\n"
  r"عند $(0,\pi)$: $\pi+0=\cos\pi\left(\dfrac{dy}{dx}-1\right)=1-\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=1-\pi$",
  truth=imp(x*y-sin(y-x), (0, pi)), tag='الاشتقاق الضمني عند نقطة'),
# [10c] 2024s #12: circle, dA/dt given -> dC/dt at a radius; new context: a circular bacteria colony in a lab dish, mm^2/h (published: an ink
# stain, an oil spill); options = dr/dt vs dC/dt (the 2 of C = 2 pi r) x pi slip, as the model
Q('f8q18', U3[5], 'easy',
  r"تنمو مستعمرة بكتيريا على شكل دائرة في طبق مختبر، وتزداد مساحتها بمعدّل $15\ \text{mm}^2/\text{h}$ ، فإنّ معدّل تغيّر محيط المستعمرة عندما يكون طول نصف قطرها $5\ \text{mm}$ هو:",
  [O('3', 3, units='mm/h'), O(r'\frac{3}{2\pi}', 3/(2*pi), units='mm/h'), O(r'\frac{3}{2}', R(3, 2), units='mm/h'), O(r'\frac{3}{\pi}', 3/pi, units='mm/h')],
  r"$A=\pi r^2 \Rightarrow \dfrac{dA}{dt}=2\pi r\dfrac{dr}{dt}$: $15=10\pi\dfrac{dr}{dt} \Rightarrow \dfrac{dr}{dt}=\dfrac{3}{2\pi}$" "\n"
  r"$C=2\pi r \Rightarrow \dfrac{dC}{dt}=2\pi\cdot\dfrac{3}{2\pi}=3\ \text{mm/h}$",
  truth=(lambda drdt: 2*pi*drdt)(R(15, 1)/(2*pi*5)), tag='معدلات مرتبطة: دائرة'),
# ---------------- unit 4
# [11b] 2023 #19: x and y on both sides of the equality (use 2; paper 4: one unknown at once), the parts give 2x + y = 8 and x + 2y = 7,
# added -> 3(x + y) = 15; options = sign slip when x and y are moved across (5x + 5y = 15 -> 3) x the last division inverted (1/5, 1/3),
# the model's sign x reciprocal grid
Q('f8q19', U4[1], 'medium',
  r"إذا كان: $(3x+y)+(x+3y)i=(x+8)+(y+7)i$ ، حيث $x$ و $y$ عددان حقيقيان، فإنّ قيمة $x+y$ هي:",
  [O('5', 5), O('3', 3), O(r'\frac{1}{5}', R(1, 5)), O(r'\frac{1}{3}', R(1, 3))],
  r"الجزآن الحقيقيان: $3x+y=x+8 \Rightarrow 2x+y=8$ ، والتخيليان: $x+3y=y+7 \Rightarrow x+2y=7$" "\n"
  r"بالجمع: $3x+3y=15 \Rightarrow x+y=5$ (ومنهما $x=3$ ، $y=2$)",
  truth=lambda: (lambda e_: (lambda s_: s_[X]+s_[Y])(solve([re(e_), im(e_)], [X, Y])))(expand(3*X+Y+(X+3*Y)*I-(X+8)-(Y+7)*I)),
  tag='تساوي عددين مركبين', lead=NOTE_I(19, 25)),
# [11k] 2025s #18: |z^2| for z = 5 - 2i (published: 4 - i; |z^2| = 40 in a shared stem); options = |z| (sqrt 29), Re(z^2) (21), the square
# root of |z^2| forgotten (841)
Q('f8q20', U4[1], 'easy',
  F(r"إذا كان: $z=«0»$ ، فإنّ $|z^{2}|$ هو:", (r'5-2i', 5-2*I)),
  [O('29', 29), O(r'\sqrt{29}', sqrt(29)), O('21', 21), O('841', 841)],
  r"$z^2=25-20i+4i^2=21-20i$" "\n" r"$|z^2|=\sqrt{21^2+(-20)^2}=\sqrt{841}=29$ (أو $|z|^2=25+4=29$)",
  truth=Abs(expand((5-2*I)**2)), tag='مقياس قوة عدد مركب'),
# [11n] 2026 #19: z = a + 4i with a < 0 and |z| = 4 sqrt2 -> trig form, the 2nd quadrant with reference angle pi/4 (use 2; paper 9: b < 0;
# published 2nd-quadrant angles: 2 pi/3, 5 pi/6); options = the four quadrant angles: tan^-1(b/a) = -pi/4 taken as it is, a taken
# positive (pi/4), the conjugate's angle (-3 pi/4)
Q('f8q21', U4[1], 'medium',
  F(r"إذا كان: $z=«0»$ ، حيث $a<0$ ، وكان: $|z|=4\sqrt{2}$ ، فإنّ الصورة المثلثية للعدد المركّب $z$ هي:", (r'a+4i', a+4*I)),
  [O(trig(r'4\sqrt{2}', r'\frac{3\pi}{4}'), pol8(4*sqrt(2), 3*P/4)), O(trig(r'4\sqrt{2}', r'-\frac{\pi}{4}'), pol8(4*sqrt(2), -P/4)),
   O(trig(r'4\sqrt{2}', r'\frac{\pi}{4}'), pol8(4*sqrt(2), P/4)), O(trig(r'4\sqrt{2}', r'-\frac{3\pi}{4}'), pol8(4*sqrt(2), -3*P/4))],
  r"$a^2+16=32 \Rightarrow a^2=16 \Rightarrow a=-4$ (لأنّ $a<0$) ، فـ $z=-4+4i$ في الربع الثاني" "\n"
  r"زاوية الإسناد: $\tan\alpha=\dfrac44=1 \Rightarrow \alpha=\frac{\pi}{4}$ ، و $\text{Arg}(z)=\pi-\frac{\pi}{4}=\frac{3\pi}{4}$",
  truth=lambda: [r_ for r_ in solve(X**2+16-32, X) if r_ < 0][0]+4*I, tag='الصورة المثلثية بشروط'),
# [12F] 2025s #22 (z + k conj(w)): first item of the shared stem, z + 2 conj(w) (form 3; the easier operation first, as the labels easy ->
# medium); options = real part x imaginary part from which sign the conjugate changes (conj forgotten, real part negated, -w)
Q('f8q22', U4[2], 'easy',
  r"ناتج $z+2\bar{w}$ هو:",
  [O('9+i', 9+I), O('9+5i', 9+5*I), O('-11+5i', -11+5*I), O('-11+i', -11+I)],
  r"$\bar w=5-i$ ، و $2\bar w=10-2i$" "\n" r"$z+2\bar w=(-1+10)+(3-2)i=9+i$",
  truth=expand(-1+3*I+2*conjugate(5+I)), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=-1+3i$ ، $w=5+i$", 22, 23)),
# [12F] 2025 #22 (1/z + w/|z|^2): second item of the shared stem, 1/z + w/10 with |z|^2 = 10 (form 3; m9q25 has 1/z + w/5, u4e8q7 w/13);
# options = sign of the imaginary part x conjugate used in 1/z or forgotten (-1/5 vs 2/5); the real part is the same in all four, as the model
Q('f8q23', U4[2], 'medium',
  r"ناتج $\dfrac{1}{z}+\dfrac{w}{10}$ هو:",
  [O(r'\frac{2}{5}-\frac{1}{5}i', R(2, 5)-R(1, 5)*I), O(r'\frac{2}{5}+\frac{1}{5}i', R(2, 5)+R(1, 5)*I),
   O(r'\frac{2}{5}+\frac{2}{5}i', R(2, 5)+R(2, 5)*I), O(r'\frac{2}{5}-\frac{2}{5}i', R(2, 5)-R(2, 5)*I)],
  r"$\dfrac1z=\dfrac{1}{-1+3i}\cdot\dfrac{-1-3i}{-1-3i}=\dfrac{-1-3i}{10}$" "\n"
  r"$\dfrac1z+\dfrac{w}{10}=\dfrac{(-1-3i)+(5+i)}{10}=\dfrac{4-2i}{10}=\frac25-\frac15i$",
  truth=expand(1/(-1+3*I)+(5+I)/10), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12e] 2025 #19: z - 4 conj(z) = -15 + 30i -> z (use 1; published: k = 5, 2, 3 and z + 3 conj z); options = the actual results of the
# three conjugate slips: conj z taken as z (5 - 10i), as -z (-3 + 6i), as -x + yi (-3 - 10i)
Q('f8q24', U4[2], 'medium',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $z-4\bar{z}=-15+30i$ ، فإنّ $z$ هو:",
  [O('5+6i', 5+6*I), O('5-10i', 5-10*I), O('-3+6i', -3+6*I), O('-3-10i', -3-10*I)],
  r"نفرض $z=x+yi$: $(x+yi)-4(x-yi)=-3x+5yi=-15+30i$" "\n" r"$-3x=-15 \Rightarrow x=5$ ، $5y=30 \Rightarrow y=6$ ، إذن $z=5+6i$",
  truth=lambda: (lambda e_: (lambda s_: s_[X]+s_[Y]*I)(solve([re(e_), im(e_)], [X, Y])))(expand(X+Y*I-4*(X-Y*I)+15-30*I)),
  tag='معادلة فيها العدد ومرافقه'),
# [l3a] E (expected; WB u4-l3 #4, #6), template 2023 #25: Cartesian equation of the perpendicular bisector |z + 2 - 3i| = |z - 2 + i|
# (published: |4 - 3i - z| = |z + i|); options = the bisector or the line through the two points x the points read with the right or
# the wrong signs
Q('f8q25', U4[3], 'medium',
  r"المعادلة الديكارتية للمحل الهندسي: $|z+2-3i|=|z-2+i|$ هي:",
  [O('y=x+1', x+1, 'eq'), O('y=x-1', x-1, 'eq'), O('y=-x+1', -x+1, 'eq'), O('y=-x-1', -x-1, 'eq')],
  r"بوضع $z=x+iy$: $(x+2)^2+(y-3)^2=(x-2)^2+(y+1)^2$" "\n"
  r"$4x+4-6y+9=-4x+4+2y+1 \Rightarrow 8x-8y+8=0 \Rightarrow y=x+1$",
  truth=lambda: solve(expand((X+I*Y+2-3*I)*conjugate(X+I*Y+2-3*I)-(X+I*Y-2+I)*conjugate(X+I*Y-2+I)), Y)[0].subs(X, x),
  tag='المعادلة الديكارتية لمحل هندسي'),
]
