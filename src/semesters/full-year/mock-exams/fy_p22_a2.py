"""Full-year mock paper 22, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and
names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20 uses, written with a ministry
template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F22Q10 = exp(x) + sin(x)                         # f22q10: the curve; the point (0, 1), slope 2
F22Q15 = [(0, 7), (3, 1), (7, 5)]                # f22q15: graph of f; f(1) = 5 on the falling piece of slope -2
G22Q15 = [(0, 1), (2, 7), (7, 2)]                # f22q15: graph of g; slope 3 on [0, 2] (the decoy g'(1)), -1 on [2, 7] (g'(5))
XT22, YT22 = t**2 - 4*t, t**3 - 3*t              # f22q14: the parametric curve, t > 0


def htan_param22(xt_, yt_):
    """f22q14: the single point with t > 0 where dy/dt = 0 and dx/dt != 0 (horizontal tangent of a parametric curve)."""
    ts_ = [r_ for r_ in solve(diff(yt_, t), t) if r_.is_real and r_ > 0 and diff(xt_, t).subs(t, r_) != 0]
    assert len(ts_) == 1, ts_
    return Tuple(xt_.subs(t, ts_[0]), yt_.subs(t, ts_[0]))


A22_2 = [
# ---------------- unit 3
# [6a2] 2025s #2 (sin x + pi cos x at 3 pi/2: the pi coefficient survives): another function family, 3 sec x + pi tan x at x = pi, where tan pi = 0 kills
# the sec term and sec^2 pi = 1 keeps the pi term (published: 5 sin x + 3 pi cos x at pi/2, 3 sin x + 2 pi cos x at 3 pi/2, 2 cos x + pi sin x at pi, all
# sin/cos); options = the derivatives of sec and tan swapped (3) x sec^2 pi taken as sec pi = -1 (the square forgotten: -pi, -3)
Q('f22q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(\pi)$ هي:", (r'3\sec x+\pi\tan x', 3*sec(x)+pi*tan(x))),
  [O(r'\pi', pi), O(r'-\pi', -pi), O('3', 3), O('-3', -3)],
  r"$f'(x)=3\sec x\tan x+\pi\sec^2x$" "\n" r"$\tan\pi=0$ ، $\sec\pi=-1$ ، $\sec^2\pi=1$ ، إذن $f'(\pi)=3(-1)(0)+\pi(1)=\pi$",
  truth=Dx(3*sec(x)+pi*tan(x)).subs(x, pi), tag='مشتقات الاقترانات المثلثية'),
# [n22-10] NEW (not in papers 1-20): the x-intercept of the NORMAL line at a point (papers 1-20 ask only the slope of the normal, 6f, or the tangent
# line, aE2/9c); source: the book's u3-l1 «معادلة العمودي على المماس»; template 2026 #17 (the intercept of a line through a point of a curve):
# f(x) = e^x + sin x at (0, 1), slope 2; options = normal vs tangent x the sign of the slope (x0 + m y0 = 2; tangent -1/2; +1/2 used: -2; -2 used: 1/2)
Q('f22q10', U3[1], 'medium',
  F(r"إذا مثّل المستقيم $l$ العمودي على المماس لمنحنى الاقتران: $f(x)=«0»$ عند النقطة $(0,\,1)$ ، فإنّ المقطع $x$ للمستقيم $l$ هو:", (r'e^{x}+\sin x', F22Q10)),
  [O('2', 2), O(r'-\frac{1}{2}', -R(1, 2)), O('-2', -2), O(r'\frac{1}{2}', R(1, 2))],
  r"$f'(x)=e^x+\cos x \Rightarrow f'(0)=1+1=2$ ، فميل العمودي $-\frac12$" "\n"
  r"$y-1=-\frac12(x-0)$ ، وعند $y=0$: $x=2$",
  truth=lambda: solve((x - 0)/Dx(F22Q10).subs(x, 0) - F22Q10.subs(x, 0), x)[0], tag='معادلة العمودي على المماس'),
# [7b2] 2024s #7 (f''' of ax - 1/x): the reciprocal of a SQUARE, 5x - 2/x^2, so each derivative brings the next power down (published: 3x^2 - 2/x,
# 4x - 3/x; f13q11: 2x^3 + 1/x, all with 1/x); options = sign (one minus of the power rule lost) x one derivative too few (f'' = -12/x^4)
Q('f22q11', U3[2], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x\ne0$ ، فإنّ $f'''(x)$ هي:", (r'5x-\frac{2}{x^{2}}', 5*x-2/x**2)),
  [O(r'\frac{48}{x^{5}}', 48/x**5), O(r'-\frac{48}{x^{5}}', -48/x**5), O(r'-\frac{12}{x^{4}}', -12/x**4), O(r'\frac{12}{x^{4}}', 12/x**4)],
  r"$f(x)=5x-2x^{-2} \Rightarrow f'(x)=5+4x^{-3}$ ، $f''(x)=-12x^{-4}$" "\n" r"$f'''(x)=48x^{-5}=\dfrac{48}{x^5}$",
  truth=diff(5*x-2/x**2, x, 3), tag='المشتقات العليا'),
# [l2a] E (expected; WB u3-l2 #19-20: v(t) = 10/(2t + 15)), template 2026 #12 (rate of a rational model, units in the options): another function
# family, t in the NUMERATOR, so the quotient rule proper: a train starting from rest, v(t) = 12t/(t + 3), acceleration 36/(t + 3)^2 at t = 3
# (published: a constant over a linear denominator, 45/(3t + 2) of a motorcycle, 20/(2t + 3) of a cart); options = 2x2 grid: the sign in the
# numerator of the quotient rule (u'v + uv': 3) x the denominator squared or not (6)
Q('f22q12', U3[2], 'medium',
  F(r"ينطلق قطار من السكون في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»\ ,\ t\ge 0$ ، حيث $t$ الزمن بالثواني، و $v$ السرعة بالأمتار لكل ثانية. تسارع القطار عندما $t=3$ هو:",
    (r'\frac{12t}{t+3}', 12*t/(t+3))),
  [O('1', 1, units='m/s^2'), O('3', 3, units='m/s^2'), O('6', 6, units='m/s^2'), O('18', 18, units='m/s^2')],
  r"$a(t)=v'(t)=\dfrac{12(t+3)-12t(1)}{(t+3)^2}=\dfrac{36}{(t+3)^2}$" "\n"
  r"$a(3)=\dfrac{36}{6^2}=1\ \text{m/s}^2$",
  truth=diff(12*t/(t+3), t).subs(t, 3), tag='الحركة: السرعة والتسارع'),
# [8f5] 2024 #8 (dy/dx of log10(tan x), rewritten): another base and another ratio, log_3(csc x) on (0, pi): (csc x)' = -csc x cot x, then csc x cancels
# (published: log10(cot x), log2(cos x) at pi/4; f15q13: log10(sec x)); options = the sign of (csc x)' x ln 3 below vs ln 3 multiplied (the ministry's
# «ln a inverted» switch of 2024s #11)
Q('f22q13', U3[3], 'medium',
  F(r"إذا كان: $y=«0»\ ,\ 0<x<\pi$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'\log_{3}(\csc x)', log(csc(x), 3))),
  [O(r'-\frac{\cot x}{\ln 3}', -cot(x)/log(3)), O(r'\frac{\cot x}{\ln 3}', cot(x)/log(3)), O(r'-(\ln 3)\cot x', -log(3)*cot(x)), O(r'(\ln 3)\cot x', log(3)*cot(x))],
  r"$\dfrac{dy}{dx}=\dfrac{(\csc x)'}{\csc x\ln3}=\dfrac{-\csc x\cot x}{\csc x\ln3}$" "\n" r"نختصر $\csc x$: $\dfrac{dy}{dx}=-\dfrac{\cot x}{\ln3}$",
  truth=diff(log(csc(x), 3), x), tag='مشتقة اللوغاريتم لأساس غير e'),
# [n22-14] NEW (not in papers 1-10; another form in f11q13): the point of a HORIZONTAL tangent of a parametric curve (dy/dt = 0 with dx/dt != 0; papers 1-20 ask only dy/dx
# of a parametric curve, 8d/l3a/l3h); source: the book's parametric lesson (WB u3-l3 #24-26: where the tangent is vertical / horizontal); template 2026 #15
# (the parametric stem) with the question of 2023 #7 (the point of a horizontal tangent): x = t^2 - 4t, y = t^3 - 3t, t > 0 -> t = 1 -> (-3, -2);
# options = dy/dt = 0 vs dx/dt = 0 (the vertical tangent at t = 2: (-4, 2)) x the point written (x, y) vs (t, y) ((1, -2), (2, 2))
Q('f22q14', U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، حيث: $t>0$ ، فإنّ النقطة التي يكون عندها للمنحنى مماس أفقي هي:",
    (r't^{2}-4t', XT22), (r't^{3}-3t', YT22)),
  [O(r'(-3,\ -2)', Tuple(-3, -2), 'tuple'), O(r'(1,\ -2)', Tuple(1, -2), 'tuple'), O(r'(-4,\ 2)', Tuple(-4, 2), 'tuple'), O(r'(2,\ 2)', Tuple(2, 2), 'tuple')],
  r"$\dfrac{dy}{dx}=\dfrac{3t^2-3}{2t-4}$ ، والمماس أفقي عندما $3t^2-3=0$ (والمقام لا يساوي صفرًا) $\Rightarrow t=1$ لأنّ $t>0$" "\n"
  r"$x=1-4=-3$ ، $y=1-3=-2$ ، فالنقطة $(-3,\,-2)$",
  truth=lambda: htan_param22(XT22, YT22), tag='مماس أفقي لمنحنى وسيطي'),
# [8k2] E (expected: chain rule from two graphs), template 2026 #14: the composition in the OTHER order, h = g(f(x)), h'(1) = g'(f(1)) f'(1) with f(1) = 5
# on the falling piece of f (slope -2) and g'(5) = -1 on the falling piece of g (published: f(g(x)) at 1 with g(1) = 4, g'(1) = 2; f8q14: f(g(x)) at 3;
# f20q15: f(g(x)) at 5); options = g' read at f(1) = 5 vs at 1 (the decoy slope 3) x sign
Q('f22q15', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=g\big(f(x)\big)$ ، فإنّ $h'(1)$ هي:",
  [O('2', 2), O('-2', -2), O('-6', -6), O('6', 6)],
  r"من الشكل: $f(1)=5$ ، $f'(1)=-2$ (ميل القطعة من $(0,7)$ إلى $(3,1)$) ، و $g'(5)=-1$ (ميل القطعة من $(2,7)$ إلى $(7,2)$)" "\n"
  r"$h'(1)=g'\big(f(1)\big)\cdot f'(1)=g'(5)\cdot f'(1)=(-1)(-2)=2$",
  truth=lambda: (lambda fv, fs, gv, gs: gs(fv(1))*fs(1))(*pw(F22Q15), *pw(G22Q15)),
  figure=figure('f22q15', draw_two(F22Q15, G22Q15, 7, 7, (0.25, 7.2), (4.3, 5.75)), 3.6, 3.6), tag='المشتقة من التمثيل البياني'),
# [9a3] 2024 #9 (y^2 = ln(xy) at a point): log laws first on another right side, y^2 = 1 + ln(x^2 y), at the point (1, 1) (published: y^3 and y^4 = ln(xy)
# at (e, 1); f1q16: y^2 = ln(x/y); f20q16: y^2 = ln(x y^3), all at (e, 1)); options = list as 2026 #16 (ln y differentiated without dy/dx: 3/2;
# y'/y collected with the wrong sign: 2/3; the 2 of ln x^2 lost: 1)
Q('f22q16', U3[4], 'medium',
  F(r"إذا كانت: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(1,\,1)$ هي:", (r'y^{2}', y**2), (r'1+\ln\left(x^{2}y\right)', 1+log(x**2*y))),
  [O('2', 2), O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{2}{3}', R(2, 3)), O('1', 1)],
  r"$\ln\left(x^2y\right)=2\ln x+\ln y$ ، فباشتقاق الطرفين: $2y\dfrac{dy}{dx}=\dfrac2x+\dfrac1y\dfrac{dy}{dx}$" "\n"
  r"عند $(1,\,1)$: $2y'=2+y' \Rightarrow y'=2$",
  truth=imp(y**2-1-log(x**2*y), (1, 1)), tag='الاشتقاق الضمني عند نقطة'),
# [l4j] E (expected; WB u3-l4 #11: y^2 = x^3 type), template 2026 #16: d2y/dx2 of the parabola y^2 = 6x as an expression in y (another question on the
# object: published and f7q17, f17q17 ask a value at a point, of y^2 = 2x^3, x^2 y + x = 6, x y^2 = 4); options = the chain factor dy/dx of (1/y)' kept
# or lost (-3/y^2) x sign
Q('f22q17', U3[4], 'medium',
  F(r"إذا كانت: $«0»=6x$ ، حيث $y\ne0$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ بدلالة $y$ هي:", (r'y^{2}', y**2)),
  [O(r'-\frac{9}{y^{3}}', -9/y**3), O(r'\frac{9}{y^{3}}', 9/y**3), O(r'-\frac{3}{y^{2}}', -3/y**2), O(r'\frac{3}{y^{2}}', 3/y**2)],
  r"$2y\dfrac{dy}{dx}=6 \Rightarrow \dfrac{dy}{dx}=\dfrac3y=3y^{-1}$" "\n"
  r"$\dfrac{d^2y}{dx^2}=-3y^{-2}\dfrac{dy}{dx}=-\dfrac{3}{y^2}\cdot\dfrac3y=-\dfrac{9}{y^3}$",
  truth=idiff(y**2-6*x, y, x, 2), tag='المشتقة الثانية بالاشتقاق الضمني'),
# [10c] 2024s #12: circle, dA/dt given -> dC/dt at a radius; here the other question on the same object, the REVERSE (dC/dt given -> dA/dt) on a
# SHRINKING circle, the pupil of an eye narrowing in bright light: dC/dt = -2 mm/s at r = 3 mm -> dr/dt = -1/pi, dA/dt = 2 pi r dr/dt = -6 mm^2/s
# (published: an ink stain, an oil spill, a bacteria colony, all growing and dC/dt asked); options = 2x2 grid: the sign (the area decreases) x
# dC/dt used as dr/dt (2 pi (3)(-2) = -12 pi)
Q('f22q18', U3[5], 'easy',
  r"يتقلّص بؤبؤ العين محافظًا على شكله الدائري عند تعرّضه لضوء ساطع، فيتناقص محيطه بمعدّل $2\ \text{mm/s}$ ، فإنّ معدّل تغيّر مساحة البؤبؤ عندما يكون طول نصف قطره $3\ \text{mm}$ هو:",
  [O('-6', -6, units='mm^2/s'), O('6', 6, units='mm^2/s'), O(r'-12\pi', -12*pi, units='mm^2/s'), O(r'12\pi', 12*pi, units='mm^2/s')],
  r"$C=2\pi r \Rightarrow \dfrac{dC}{dt}=2\pi\dfrac{dr}{dt}$: $-2=2\pi\dfrac{dr}{dt} \Rightarrow \dfrac{dr}{dt}=-\dfrac{1}{\pi}$" "\n"
  r"$A=\pi r^2 \Rightarrow \dfrac{dA}{dt}=2\pi r\dfrac{dr}{dt}=2\pi(3)\left(-\dfrac{1}{\pi}\right)=-6\ \text{mm}^2\text{/s}$ (المساحة تتناقص)",
  truth=(lambda drdt: 2*pi*3*drdt)(R(-2, 1)/(2*pi)), tag='معدلات مرتبطة: دائرة'),
]
