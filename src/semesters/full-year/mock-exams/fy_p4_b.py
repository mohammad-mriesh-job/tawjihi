"""Full-year mock paper 4, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
from sympy import interpolate, erf, erfinv
import numpy as np

xr4 = Symbol('x', real=True)
pp4 = Symbol('p', positive=True)
m4 = Symbol('m')
P30_4 = [(0, 3), (1, 3), (3, 0), (4, -3), (7, -3), (8, 0)]          # item 30: 6 m above the axis, 12 m below
f32_4 = interpolate([(2, 5), (3, 11), (7, 13)], x)                  # item 32: any f with these values (only f(2), f(7) matter)
ZS4 = (R(133, 100), R(134, 100), R(135, 100))                       # item 50: the one table of the paper (in its stem)

B4 = [
# ---------------- unit 5
# [x6] 2025 #5: (e/2)^(2 - x) on [0, 2], ln(e/2) = 1 - ln 2; here the reciprocal kind of base, (5/e)^(2 - x) on [1, 2]
# (ln(5/e) = ln 5 - 1; the base 5 is used nowhere else); options = the model's grid: the sign (chain factor -1 of 2 - x
# dropped) x the lower-limit value subtracted or added (F(2) + F(1))
Q('f4q26', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{1}^{2}«0»\,dx$ هي:", (r'\left(\frac{5}{e}\right)^{2-x}', (5/E)**(2 - x))),
  [O(r'\frac{5-e}{e\ln 5-e}', (5 - E)/(E*log(5) - E)), O(r'\frac{e-5}{e\ln 5-e}', (E - 5)/(E*log(5) - E)),
   O(r'\frac{5+e}{e-e\ln 5}', (5 + E)/(E - E*log(5))), O(r'\frac{5+e}{e\ln 5-e}', (5 + E)/(E*log(5) - E))],
  r"$\displaystyle\int a^{2-x}\,dx=-\frac{a^{2-x}}{\ln a}$ ، و $\ln\dfrac5e=\ln5-1$" "\n"
  r"$\left[-\dfrac{(5/e)^{2-x}}{\ln5-1}\right]_1^2=\dfrac{-1+\frac5e}{\ln5-1}=\dfrac{5-e}{e\ln5-e}$",
  truth=ig((5/E)**(2 - x), (x, 1, 2)), tag='التكامل المحدود للاقتران الأسي'),
# [i2] 2026r #2: (sec^2 x + tan^2 x)/(sec^2 x - tan^2 x), the denominator equal to 1; here the csc/cot pair with a
# difference above: (4csc^2 x - cot^2 x)/(csc^2 x - cot^2 x) = 3csc^2 x + 1 (not u5e6q1's 2csc^2 x - 1); options = -cot vs -csc (the antiderivative
# of csc^2 confused with the function whose derivative has csc) x sign of the x term (cot^2 = csc^2 + 1 used)
Q('f4q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4\csc^{2}x-\cot^{2}x}{\csc^{2}x-\cot^{2}x}', (4*csc(x)**2 - cot(x)**2)/(csc(x)**2 - cot(x)**2))),
  [A(r'-3\cot x+x+C', -3*cot(x) + x), A(r'-3\csc x+x+C', -3*csc(x) + x),
   A(r'-3\cot x-x+C', -3*cot(x) - x), A(r'-3\csc x-x+C', -3*csc(x) - x)],
  r"المقام $\csc^2x-\cot^2x=1$ ، و $\cot^2x=\csc^2x-1$ ، فالبسط يساوي $4\csc^2x-\csc^2x+1=3\csc^2x+1$" "\n"
  r"$\displaystyle\int\left(3\csc^2x+1\right)dx=-3\cot x+x+C$",
  truth=(4*csc(x)**2 - cot(x)**2)/(csc(x)**2 - cot(x)**2), tag='تكامل باستعمال متطابقات فيثاغورس'),
# [b4] 2025s #2: |2x - 3|/(3 - 2x) on [2, 4] (a constant integrand -1); here |4x - 7|/(7 - 4x) on [-4, 1], where
# 4x - 7 < 0, so the integrand is the constant +1 (the published ones give -1); options = sign (|4x - 7| opened as
# 4x - 7) x the integrand's value vs the integral (times the length 5)
Q('f4q28', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{-4}^{1}«0»\,dx$ هي:", (r'\frac{|4x-7|}{7-4x}', Abs(4*x - 7)/(7 - 4*x))),
  [O('5', 5), O('-5', -5), O('1', 1), O('-1', -1)],
  r"على الفترة $[-4,\,1]$: $4x-7\le-3<0$ ، إذن $|4x-7|=7-4x$ ، والمقدار المكامَل يساوي $1$" "\n"
  r"$\displaystyle\int_{-4}^{1}1\,dx=1-(-4)=5$",
  truth=ig(Abs(4*xr4 - 7)/(7 - 4*xr4), (xr4, -4, 1)), tag='التكامل المحدود: القيمة المطلقة'),
# [c4] 2024 #5: f'(x) = (p e^x + q)^2 and f(0) -> f, all four options pass the point; here (2e^x + 3)^2, f(0) = 10 (both
# coefficients above 1, a plus sign); options = the 1/2 of e^(2x) not applied, (2e^x)^2 taken as 2e^(2x) (the 2 not
# squared), the middle term 2ab dropped ((a + b)^2 = a^2 + b^2), each with the constant that fits f(0) = 10
Q('f4q29', U5[1], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، وكان: $f(0)=10$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'(2e^{x}+3)^{2}', (2*exp(x) + 3)**2)),
  [O(r'f(x)=2e^{2x}+12e^{x}+9x-4', 2*exp(2*x) + 12*exp(x) + 9*x - 4, 'eq'),
   O(r'f(x)=4e^{2x}+12e^{x}+9x-6', 4*exp(2*x) + 12*exp(x) + 9*x - 6, 'eq'),
   O(r'f(x)=e^{2x}+12e^{x}+9x-3', exp(2*x) + 12*exp(x) + 9*x - 3, 'eq'),
   O(r'f(x)=2e^{2x}+9x+8', 2*exp(2*x) + 9*x + 8, 'eq')],
  r"$f'(x)=4e^{2x}+12e^{x}+9$ ، إذن $f(x)=2e^{2x}+12e^{x}+9x+C$" "\n" r"$f(0)=2+12+C=10 \Rightarrow C=-4$",
  truth=(lambda F_: F_ - F_.subs(x, 0) + 10)(ig((2*exp(x) + 3)**2, x)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [v3] 2025s #11: displacement from a v-t graph, answered as a signed number (start x = 0); second use: the signed number,
# a graph that starts at v = 3 and ends at v = 0 on [0, 8], 6 m above the axis and 12 m below; options = displacement
# vs distance x sign
Q('f4q30', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة $[0,\,8]$ ، إذا بدأ الجسم الحركة من $x=0$ عندما $t=0$ ، فإنّ إزاحة الجسم في الفترة الزمنية المعطاة هي:",
  [O('-6', -6, units='m'), O('6', 6, units='m'), O('18', 18, units='m'), O('-18', -18, units='m')],
  r"المساحة فوق المحور: $3\times1+\frac12\times2\times3=6$ ، وتحته: $\frac12\times1\times3+3\times3+\frac12\times1\times3=12$" "\n"
  r"الإزاحة: $6-12=-6\ \text{m}$",
  truth=pw_integral(P30_4, 0, 8), figure=figure('f4q30', vt5(P30_4, 8, -3, 3), 3.8, 3.0), tag='الحركة من منحنى السرعة–الزمن'),
# [l4] 2024s #9: e^x/(1 - e^x)^3, the inner derivative with a minus (du = -e^x dx); here the trig kind sin x/(4 + cos x)^3
# (du = -sin x dx; the published trig one is cos x/(2 - sin x)^4); options = sign of du x divided vs multiplied by the
# new power -2
Q('f4q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin x}{(4+\cos x)^{3}}', sin(x)/(4 + cos(x))**3)),
  [A(r'\frac{1}{2(4+\cos x)^{2}}+C', 1/(2*(4 + cos(x))**2)), A(r'\frac{-1}{2(4+\cos x)^{2}}+C', -1/(2*(4 + cos(x))**2)),
   A(r'\frac{2}{(4+\cos x)^{2}}+C', 2/(4 + cos(x))**2), A(r'\frac{-2}{(4+\cos x)^{2}}+C', -2/(4 + cos(x))**2)],
  r"$u=4+\cos x \Rightarrow du=-\sin x\,dx$: $\displaystyle-\int u^{-3}\,du=-\frac{u^{-2}}{-2}=\frac{1}{2(4+\cos x)^{2}}+C$",
  truth=sin(x)/(4 + cos(x))**3, tag='التكامل بالتعويض: اقترانات مثلثية'),
# [o5] E (old curriculum: 2023o #14), template 2023s #11: x f'(x^2 - 1) on [1, 2] from given values of f; here
# x f'(x^2 - 2) on [2, 3] (u runs from 2 to 7) from f(2), f(3), f(7); options = the 1/2 of du = 2x dx kept or lost x f
# taken at the new limits 2, 7 or at the original limits 2, 3
Q('f4q32', U5[2], 'medium',
  r"إذا كان: $f(2)=5$ ، $f(3)=11$ ، $f(7)=13$ ، فإنّ قيمة $\displaystyle\int_{2}^{3}x\,f'(x^{2}-2)\,dx$ هي:",
  [O('4', 4), O('8', 8), O('3', 3), O('6', 6)],
  r"$u=x^2-2 \Rightarrow du=2x\,dx$ ، والحدود: $x=2\to u=2$ ، $x=3\to u=7$" "\n"
  r"$\displaystyle\int_2^3x\,f'(x^2-2)\,dx=\frac12\int_2^7f'(u)\,du=\frac12\big(f(7)-f(2)\big)=\frac12(13-5)=4$",
  truth=ig(x*diff(f32_4, x).subs(x, x**2 - 2), (x, 2, 3)), tag='التكامل المحدود بالتعويض'),
# [f3] 2025 #10: 1/(x^2 (x - 1)), a repeated linear factor; first use: x^2 (x - c), here with a linear numerator:
# (x + 2)/(x^2 (x - 2)) = -1/x - 1/x^2 + 1/(x - 2) (the published ones have constant numerators); options = which log
# carries the minus x sign of the 1/x term (the integral of -1/x^2)
Q('f4q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x+2}{x^{2}(x-2)}', (x + 2)/(x**2*(x - 2)))),
  [A(r'\ln\left|x-2\right|-\ln\left|x\right|+\frac{1}{x}+C', log(x - 2) - log(x) + 1/x),
   A(r'\ln\left|x-2\right|-\ln\left|x\right|-\frac{1}{x}+C', log(x - 2) - log(x) - 1/x),
   A(r'\ln\left|x\right|-\ln\left|x-2\right|+\frac{1}{x}+C', log(x) - log(x - 2) + 1/x),
   A(r'\ln\left|x\right|-\ln\left|x-2\right|-\frac{1}{x}+C', log(x) - log(x - 2) - 1/x)],
  r"$\dfrac{x+2}{x^2(x-2)}=\dfrac{A}{x}+\dfrac{B}{x^2}+\dfrac{D}{x-2}$: عند $x=2$: $4=4D \Rightarrow D=1$ ، وعند $x=0$: $2=-2B \Rightarrow B=-1$ ، ومعامل $x^2$: $0=A+D \Rightarrow A=-1$" "\n"
  r"$\displaystyle\int\left(-\frac1x-\frac{1}{x^2}+\frac{1}{x-2}\right)dx=\ln|x-2|-\ln|x|+\frac1x+C$",
  truth=(x + 2)/(x**2*(x - 2)), tag='التكامل بالكسور الجزئية: عامل مكرر'),
# [h8] E (expected; 2024s essay Q2a-2: e^(3x) cos 5x by parts twice), template 2023 #9: here e^(3x) cos 2x (the published
# ones are e^(2x) cos x and e^(3x) sin x); options = the denominator a^2 + b^2 = 13 vs a^2 - b^2 = 5 (the sign slip when
# I is moved to the left) x sign of the sin 2x term (the derivative of cos 2x taken as +2 sin 2x); one slip alone gives
# 5 with the minus, the two slips together 13 with the minus
Q('f4q34', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'e^{3x}\cos 2x', exp(3*x)*cos(2*x))),
  [A(r'\frac{e^{3x}}{13}\left(3\cos 2x+2\sin 2x\right)+C', exp(3*x)*(3*cos(2*x) + 2*sin(2*x))/13),
   A(r'\frac{e^{3x}}{13}\left(3\cos 2x-2\sin 2x\right)+C', exp(3*x)*(3*cos(2*x) - 2*sin(2*x))/13),
   A(r'\frac{e^{3x}}{5}\left(3\cos 2x+2\sin 2x\right)+C', exp(3*x)*(3*cos(2*x) + 2*sin(2*x))/5),
   A(r'\frac{e^{3x}}{5}\left(3\cos 2x-2\sin 2x\right)+C', exp(3*x)*(3*cos(2*x) - 2*sin(2*x))/5)],
  r"بالأجزاء مرّتين ($u$ الاقتران المثلثي، و $dv=e^{3x}dx$):" "\n"
  r"$I=\dfrac13e^{3x}\cos2x+\dfrac23\displaystyle\int e^{3x}\sin2x\,dx=\dfrac13e^{3x}\cos2x+\dfrac29e^{3x}\sin2x-\dfrac49I$" "\n"
  r"$\dfrac{13}{9}I=\dfrac19e^{3x}(3\cos2x+2\sin2x) \Rightarrow I=\dfrac{e^{3x}}{13}(3\cos2x+2\sin2x)+C$",
  truth=exp(3*x)*cos(2*x), tag='التكامل بالأجزاء: تكرار التكامل'),
# [a6] 2026 #36: volume of sqrt(ln x) up to x = e^2, the lower limit 1 (ln x = 0) not printed; here a direct integral (as
# u5e17q10's second form) with a new function: sqrt(x - 1/x) up to x = e, the lower limit 1 from x - 1/x = 0
# (f^2 = x - 1/x); options = 2x2: the value 1/2 at the lower limit subtracted or dropped (ln 1 = 0 taken to make the whole
# lower term zero) x the 1/2 of x^2/2 kept or forgotten
Q('f4q35', U5[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=e$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{x-\frac{1}{x}}', sqrt(x - 1/x))),
  [O(r'\frac{\pi(e^{2}-3)}{2}', pi*(E**2 - 3)/2), O(r'\frac{\pi(e^{2}-2)}{2}', pi*(E**2 - 2)/2),
   O(r'\pi(e^{2}-2)', pi*(E**2 - 2)), O(r'\pi(e^{2}-1)', pi*(E**2 - 1))],
  r"حدّ التكامل السفلي: $x-\dfrac1x=0 \Rightarrow x^2=1 \Rightarrow x=1$" "\n"
  r"$V=\pi\displaystyle\int_1^e\left(x-\frac1x\right)dx=\pi\left[\frac{x^2}{2}-\ln x\right]_1^e=\pi\left(\frac{e^2}{2}-1-\frac12\right)=\frac{\pi(e^2-3)}{2}$",
  truth=pi*ig(x - 1/x, (x, [s_ for s_ in solve(x - 1/x, x) if s_ > 0][0], E)),
  figure=figure('f4q35', vol_fig(sqrt(x - 1/x), 1, E, 3.45, (-0.45, 3.85), (-0.35, 2.3), r'$x=e$', (3.05, 1.2)), 3.6, 2.8),
  tag='الحجوم الدورانية من الشكل'),
# [a7] E (expected; essays 2023 Q2b, 2024 Q2b, 2024s Q2b), template 2025 #3: figure without numbers; third use: a
# downward parabola and an oblique line, 2 - x^2 and y = x (meeting at x = -2, 1); options = curves in the wrong order
# (-9/2), a wrong intersection (the sign slip when moving x: x^2 - x - 2 = 0, x = -1, 2: 3/2), g not subtracted (the
# integral of f alone between the right limits: 3)
Q('f4q36', U5[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:",
    (r'2-x^{2}', 2 - x**2), (r'x', x)),
  [O(r'\frac{9}{2}', R(9, 2)), O(r'-\frac{9}{2}', -R(9, 2)), O(r'\frac{3}{2}', R(3, 2)), O('3', 3)],
  r"التقاطع: $2-x^2=x \Rightarrow x^2+x-2=0 \Rightarrow (x+2)(x-1)=0$ ، أي عند $x=-2$ و $x=1$ ، و $f\ge g$ بينهما" "\n"
  r"$\displaystyle\int_{-2}^{1}\left(2-x-x^2\right)dx=\left[2x-\frac{x^2}{2}-\frac{x^3}{3}\right]_{-2}^{1}=\frac76-\left(-\frac{10}{3}\right)=\frac92$",
  truth=(lambda r_: Abs(ig(2 - x**2 - x, (x, r_[0], r_[1]))))(sorted(solve(Eq(2 - x**2, x), x))),
  figure=figure('f4q36', bare_fill([(2 - x**2, '#1f5fbf'), (x, '#c0392b')], (2 - x**2, x, -2, 1), (-2.9, 2.5), (-3.0, 2.7),
                                   labels=[(0.15, 2.12, r'$f(x)$', '#1f5fbf'), (1.75, 1.15, r'$g(x)$', '#c0392b')]), 3.6, 3.4),
  tag='المساحة بين منحنيين'),
# [e3] 2023 #13: dy = sec x tan x dx through (pi, -4), sec(pi) = -1; first use: a trig derivative, here dy = sec^2 x dx
# through (pi/4, -3), tan(pi/4) = 1 (the published ones: csc^2 x, csc x cot x); options = sign of the antiderivative
# (tan x or -tan x, each with the constant that fits the point) x sign of the constant
Q('f4q37', U5[6], 'easy',
  r"الحلّ الخاص للمعادلة التفاضلية: $dy=\sec^{2}x\,dx$ ، الذي يُحقّق النقطة $\left(\frac{\pi}{4},\,-3\right)$ هو:",
  [O(r'y=\tan x-4', tan(x) - 4, 'eq'), O(r'y=\tan x+4', tan(x) + 4, 'eq'),
   O(r'y=-\tan x-2', -tan(x) - 2, 'eq'), O(r'y=-\tan x+2', -tan(x) + 2, 'eq')],
  r"$y=\displaystyle\int\sec^2x\,dx=\tan x+C$ ، و $-3=\tan\dfrac\pi4+C=1+C \Rightarrow C=-4$" "\n" r"$y=\tan x-4$",
  truth=(lambda Y_: Y_ - Y_.subs(x, pi/4) - 3)(ig(sec(x)**2, x)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v2a] 2026 #42: collinear points, AB (with the unknown) and AC given; first use: the unknown inside AB, here AB = 3 AC
# (the published ones: AC = 2 AB, AC = -3 AB); options = right value, the constant moved with the wrong sign (8), the
# middle component matched with AC's first (a - 1 = 3 x 2: 7), the ratio forgotten (AB = AC: 4)
Q('f4q38', U6[1], 'medium',
  r"إذا كانت $A,\ B,\ C$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{AB}=\langle 6,\,a-1,\,-9\rangle$ ، $\overrightarrow{AC}=\langle 2,\,3,\,-3\rangle$ ، فإنّ قيمة $a$ التي تجعل النقاط $A,\ B,\ C$ تقع على استقامة واحدة هي:",
  [O('10', 10), O('8', 8), O('7', 7), O('4', 4)],
  r"$\overrightarrow{AB}=k\,\overrightarrow{AC}$: من المركبة الأولى $6=2k \Rightarrow k=3$ (ومن الثالثة $-9=3(-3)$ ✔)" "\n"
  r"$a-1=3\times3=9 \Rightarrow a=10$",
  truth=lambda: solve(list(V(6, a - 1, -9).cross(V(2, 3, -3))), a)[a], tag='النقاط على استقامة واحدة'),
# [v6a] 2023s #15: |AB| = 13 with an unknown coordinate -> its two values; here the unknown is the middle coordinate:
# A(1, m, 4), B(-3, 2, 5), |AB| = 9, (2 - m)^2 = 64; options = right roots, the bracket written as (2 + m) (sign slip),
# the other components forgotten ((2 - m)^2 = 81), and both
Q('f4q39', U6[1], 'medium',
  r"إذا كانت: $A(1,\,m,\,4)$ ، $B(-3,\,2,\,5)$ ، وكان: $|\overrightarrow{AB}|=9$ ، فإنّ قيمتي الثابت $m$ هما:",
  [pair_opt(r'-6,\ 10', -6, 10), pair_opt(r'6,\ -10', 6, -10), pair_opt(r'-7,\ 11', -7, 11), pair_opt(r'7,\ -11', 7, -11)],
  r"$\overrightarrow{AB}=\langle -4,\ 2-m,\ 1\rangle$ ، و $16+(2-m)^2+1=81 \Rightarrow (2-m)^2=64$" "\n"
  r"$2-m=\pm8 \Rightarrow m=-6$ أو $m=10$",
  truth=lambda: FiniteSet(*solve(Eq((V(-3, 2, 5) - V(1, m4, 4)).dot(V(-3, 2, 5) - V(1, m4, 4)), 81), m4)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [v7a] 2025s #16: GH = HD -> D; here the letters K, L, M (KL = LM -> M); options = 2L - K, 2K - L and their negatives
# (the model's list: L taken as the shared point or K, and the vector MO written for the position vector OM)
Q('f4q40', U6[1], 'medium',
  r"إذا كانت: $K(3,\,-2,\,5)$ ، $L(1,\,4,\,-1)$ ، وكانت $M$ نقطة في الفضاء بحيث $\overrightarrow{KL}=\overrightarrow{LM}$ ، فإنّ متجه الموقع للنقطة $M$ هو:",
  [vec_opt(-1, 10, -7), vec_opt(5, -8, 11), vec_opt(1, -10, 7), vec_opt(-5, 8, -11)],
  r"$\overrightarrow{KL}=\overrightarrow{LM} \Rightarrow L-K=M-L \Rightarrow M=2L-K$" "\n"
  r"$M=\langle 2-3,\ 8+2,\ -2-5\rangle=\langle -1,\,10,\,-7\rangle$",
  truth=lambda: T3(2*V(1, 4, -1) - V(3, -2, 5)), tag='المتجهات: نقطة ومتجه موقع'),
# [v14a] 2026 #41: cuboid in the ministry's drawing, vertex B given, the midpoint of GA; third use: the length of a space
# diagonal, |FD| (F on the floor, D on the z-axis); options = one vertex misread each time (F read as E: |ED|, F read as
# G: |GD|, D read as O: |FO|; three face diagonals)
Q('f4q41', U6[1], 'medium',
  r"في متوازي المستطيلات الآتي، إذا كانت إحداثيات الرأس $B$ هي: $(2,\,5,\,3)$ ، فإنّ طول $\overline{FD}$ بالوحدات هو:",
  [O(r'\sqrt{38}', sqrt(38)), O(r'\sqrt{13}', sqrt(13)), O(r'\sqrt{34}', sqrt(34)), O(r'\sqrt{29}', sqrt(29))],
  r"من الشكل: $F(2,\,5,\,0)$ (على أرضية متوازي المستطيلات)، و $D(0,\,0,\,3)$ (على المحور $z$)" "\n"
  r"$|\overrightarrow{FD}|=\sqrt{(0-2)^2+(0-5)^2+(3-0)^2}=\sqrt{4+25+9}=\sqrt{38}$",
  truth=(V(0, 0, 3) - V(2, 5, 0)).norm(), figure=figure('f4q41', iso_box(2, 5, 3), 3.6, 3.2), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [L1] 2026 #38: line parallel to v through a position vector with a missing component; third use: the missing k (the
# only published one with a missing k is 6i - j), here -5i + 3j and v = 4i + j - 2k, the four lines named r, m, n, p as
# the model; options = point and direction swapped x the missing component put in the wrong slot
Q('f4q42', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المتجه: $\vec{\mathbf{v}}=4\hat{i}+\hat{j}-2\hat{k}$ ، ويمرّ بالنقطة $A$ التي متجه موقعها: $-5\hat{i}+3\hat{j}$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [named_line('p', (-5, 3, 0), (4, 1, -2)), named_line('n', (4, 1, -2), (-5, 3, 0)),
   named_line('r', (0, -5, 3), (4, 1, -2)), named_line('m', (4, 1, -2), (0, -5, 3))],
  r"النقطة: $\langle -5,\,3,\,0\rangle$ (مركبة $\hat{k}$ صفر)، والاتجاه: $\langle 4,\,1,\,-2\rangle$" "\n"
  r"$\vec{\mathbf{p}}=\langle -5,\,3,\,0\rangle+t\langle 4,\,1,\,-2\rangle$",
  truth=Tuple(Tuple(-5, 3, 0), Tuple(4, 1, -2)), tag='معادلة المستقيم في الفضاء'),
# [L9] E (expected; the book: the line through two points), template 2026 #38: here A(-2, 1, 4), B(1, 3, -2), the
# direction B - A = <3, 2, -6>; options = B - A with A as the point, A + B taken as the direction, the point B used as
# the direction, B - A with the sign slip 1 - (-2) = -1 in the first component
Q('f4q43', U6[2], 'easy',
  r"معادلة متجهة للمستقيم المارّ بالنقطتين: $A(-2,\,1,\,4)$ و $B(1,\,3,\,-2)$ هي:",
  [line_opt((-2, 1, 4), (3, 2, -6)), line_opt((-2, 1, 4), (-1, 4, 2)), line_opt((-2, 1, 4), (1, 3, -2)), line_opt((-2, 1, 4), (-1, 2, -6))],
  r"الاتجاه: $\overrightarrow{AB}=\langle 1+2,\ 3-1,\ -2-4\rangle=\langle 3,\,2,\,-6\rangle$ ، والنقطة $A$" "\n"
  r"$\vec{\mathbf{r}}=\langle -2,\,1,\,4\rangle+t\langle 3,\,2,\,-6\rangle$",
  truth=Tuple(Tuple(-2, 1, 4), Tuple(3, 2, -6)), tag='معادلة المستقيم في الفضاء'),
# [D2] 2023s #20: which figure shows u . v = 0 (non-zero vectors); second use: u . v = 0, the four panels obtuse 135,
# right, acute 30, straight 180 (the right angle in panel (2)); options = the four panels
IndexQ('f4q44', U6[3], 'easy',
  r"إذا كان: $\vec{\mathbf{u}},\ \vec{\mathbf{v}}$ متجهين غير صفريين، فأيُّ الأشكال الآتية يكون فيه $\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=0$؟",
  [T('الشكل (2)', pi/2), T('الشكل (1)', 3*pi/4), T('الشكل (3)', pi/6), T('الشكل (4)', pi)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=|\vec{\mathbf{u}}||\vec{\mathbf{v}}|\cos\theta$ ، ولمتجهين غير صفريين يكون صفرًا فقط عندما $\cos\theta=0$ ، أي $\theta=90^\circ$: الشكل (2)." "\n"
  r"أمّا $135^\circ$ و $180^\circ$ فجيب تمامهما سالب، و $30^\circ$ جيب تمامها موجب.",
  truth=lambda vals: only(vals, lambda th: bool(cos(th) == 0)),
  figure=figure('f4q44', sign_panels([135, 90, 30, 180]), 4.4, 3.0), tag='إشارة الضرب القياسي من الشكل'),
# [D5] 2026 #45: triangle from BA and BC with a zero dot product (the right angle not stated); second use: the right
# angle at A, AB = <2, 4, -4> (length 6) and AC = <6, 3, 6> (length 9); options = (1/2)|AB||AC|, without the 1/2, the
# two lengths added, |AC| taken as the sum of its components (the model's list, as n10q24)
Q('f4q45', U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{AB}=\langle 2,\,4,\,-4\rangle$ ، و $\overrightarrow{AC}=\langle 6,\,3,\,6\rangle$ ، فإنّ مساحته بالوحدات المربعة تساوي:",
  [O('27', 27), O('54', 54), O('15', 15), O('45', 45)],
  r"$\overrightarrow{AB}\cdot\overrightarrow{AC}=12+12-24=0$ ، فالزاوية $A$ قائمة" "\n"
  r"$|\overrightarrow{AB}|=\sqrt{4+16+16}=6$ ، $|\overrightarrow{AC}|=\sqrt{36+9+36}=9$ ، والمساحة $\frac12\times6\times9=27$",
  truth=V(2, 4, -4).cross(V(6, 3, 6)).norm()/2, tag='مساحة مثلث باستعمال الضرب القياسي'),
# ---------------- unit 7
# [G4] 2026 #46: ratio of two geometric probabilities -> E(X); first use: P(X = 4)/P(X = 7) = 216/125 (three apart:
# (1 - p)^3 = 125/216, 1 - p = 5/6, p = 1/6); options = 1/p, p, 1 - p, 1/(1 - p)
Q('f4q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $\dfrac{P(X=4)}{P(X=7)}=\dfrac{216}{125}$ ، فإنّ التوقّع للمتغيّر العشوائي $X$ هو:",
  [O('6', 6), O(r'\frac{1}{6}', R(1, 6)), O(r'\frac{5}{6}', R(5, 6)), O(r'\frac{6}{5}', R(6, 5))],
  r"$\dfrac{P(X=4)}{P(X=7)}=\dfrac{(1-p)^3p}{(1-p)^6p}=\dfrac{1}{(1-p)^3}=\dfrac{216}{125} \Rightarrow 1-p=\dfrac56$" "\n"
  r"$p=\dfrac16$ ، و $E(X)=\dfrac1p=6$",
  truth=lambda: 1/[s_ for s_ in solve(Eq(geo(pp4, 4)/geo(pp4, 7), R(216, 125)), pp4) if s_.is_real and 0 < s_ < 1][0],
  tag='التوزيع الهندسي: نسبة احتمالين والتوقع'),
# [B4] 2024s #22: Var of a given binomial; first use: X ~ B(36, 0.2) (the variance 5.76 = 2.4^2, so the standard deviation
# is a clean decoy); options = npq, np, nq, sqrt(npq)
Q('f4q47', U7[1], 'medium',
  r"إذا كان: $X\sim B(36,\,0.2)$ ، فإنّ التباين للمتغيّر العشوائي $X$ هو:",
  [D('5.76'), D('7.2'), D('28.8'), D('2.4')],
  r"$\text{Var}(X)=np(1-p)=36\times0.2\times0.8=5.76$",
  truth=36*R(2, 10)*R(8, 10), tag='توزيع ذي الحدين: التوقع والتباين'),
# [N2] 2023 #24 family: the empirical rule with the curve figure and the note; sixth use: the value below which 97.5 % of
# the data lie (mu + 2 sigma), cycling-race times N(40, 5^2); options = neighbouring band values: mu + 2 sigma (97.5 %),
# mu + sigma (84 %), mu + 3 sigma (99.85 %), mu - 2 sigma (2.5 %: below and above swapped)
Q('f4q48', U7[2], 'easy',
  r"تتوزّع الأزمنة التي يستغرقها المتسابقون لإنهاء سباق للدرّاجات الهوائية توزيعًا طبيعيًّا وسطه الحسابي $40\ \text{min}$ وانحرافه المعياري $5\ \text{min}$. الزمن الذي تقلّ عنه أزمنة $97.5\%$ من المتسابقين هو:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O('50', 50, units='min'), O('45', 45, units='min'), O('55', 55, units='min'), O('30', 30, units='min')],
  r"$97.5\%=50\%+34\%+13.5\%$ ، أي المساحة من أقصى اليسار حتى $\mu+2\sigma$" "\n" r"$\mu+2\sigma=40+2(5)=50\ \text{min}$",
  truth=lambda: 40 + 5*[k_ for k_ in range(-3, 4) if R(1, 2) + (emp(0, k_) if k_ >= 0 else -emp(k_, 0)) == R(975, 1000)][0],
  figure=figure('f4q48', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N3] 2025s #24: symmetry, P(X > mu + c) given -> P(X < mu - c); first use, with a numeric mean: X ~ N(25, sigma^2), the
# times to prepare orders in a restaurant, P(X > 31) = 0.21 -> P(X < 19); options = a, 1 - a, 1 - 2a, 2a
Q('f4q49', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(25,\,\sigma^2)$ على الزمن (بالدقائق) الذي يستغرقه تحضير الطلبات في أحد المطاعم. إذا كان: $P(X>31)=0.21$ ، فإنّ $P(X<19)$ هو:",
  [D('0.21'), D('0.79'), D('0.58'), D('0.42')],
  r"$31=25+6$ و $19=25-6$ متماثلتان حول الوسط $25$ ، والمنحنى متماثل حول الوسط، إذن $P(X<19)=P(X>31)=0.21$",
  truth=lambda: R(str(round(float((1 + erf(-erfinv(2*R(79, 100) - 1)))/2), 4))), tag='التوزيع الطبيعي: التماثل'),
# [N7] 2026 #50: sigma from the percentage above a value (closest table entry, two decimals); second use: a percentage
# BELOW a value under the mean: egg masses N(60, sigma^2), 9 % below 54 g, P(Z < z) = 0.91 -> z = 1.34 (the closest
# entry); the only table item of the paper, so the table is in its stem; options = sigma, the z itself, d z, z/d
Q('f4q50', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(60,\,\sigma^2)$ على كتل البيض (بالغرام) الذي تُنتجه إحدى المزارع. إذا كانت كتل $9\%$ منه تقلّ عن $54\ \text{g}$ ، فإنّ قيمة الانحراف المعياري لكتل البيض (مُقرَّبًا إلى أقرب منزلتين عشريتين) هي:" + ztable(*ZS4),
  [D('4.48', 'g'), D('1.34', 'g'), D('8.04', 'g'), D('0.22', 'g')],
  r"$P(X<54)=0.09$ ، و $54$ أقل من الوسط، فقيمة $z$ سالبة: $P(Z<-z)=0.91$ ، وأقرب قيمة في الجدول $P(Z<1.34)=0.9099$" "\n"
  r"$\dfrac{54-60}{\sigma}=-1.34 \Rightarrow \sigma=\dfrac{6}{1.34}\approx4.48\ \text{g}$",
  truth=lambda: R(str(round(float(6/zclosest(R(91, 100), ZS4)), 2))), tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
]
