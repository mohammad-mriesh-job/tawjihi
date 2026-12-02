"""Full-year mock paper 9, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

kp9 = Symbol('k', positive=True)
pp9 = Symbol('p', positive=True)
y9 = Symbol('y')

B9 = [
# ---------------- unit 5
# [t3] 2023s #2: integral of a trig function of (c - kx), a negative chain factor; here sin(1 - 6x) (k = 6, used nowhere
# else); options = the model's: right, the sign lost when dividing by -6, the 6 dropped (only the sign of -6 used), the
# inner function integrated inside the sine (1 - 6x -> x - 3x^2)
Q('f9q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sin(1-6x)', sin(1 - 6*x))),
  [A(r'\frac{1}{6}\cos(1-6x)+C', cos(1 - 6*x)/6), A(r'-\frac{1}{6}\cos(1-6x)+C', -cos(1 - 6*x)/6),
   A(r'\cos(1-6x)+C', cos(1 - 6*x)), A(r'-\cos\left(x-3x^{2}\right)+C', -cos(x - 3*x**2))],
  r"$\displaystyle\int\sin(1-6x)\,dx=\frac{-\cos(1-6x)}{-6}+C=\frac16\cos(1-6x)+C$",
  truth=sin(1 - 6*x), tag='تكامل الاقترانات المثلثية'),
# [x3] 2025s #1: integral of 3 sqrt(x) - 2^(-x); here 5 times the fourth root of x plus 7^(-x) (root index 4 and base 7
# used nowhere else); options = the model's grid: 5 divided by the new exponent 5/4 (4) or multiplied by it (25/4) x the
# sign of the exponential term (the chain factor -1 of -x used or dropped)
Q('f9q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'5\sqrt[4]{x}+7^{-x}', 5*x**R(1, 4) + 7**(-x))),
  [A(r'4\sqrt[4]{x^{5}}-\frac{7^{-x}}{\ln 7}+C', 4*(x**5)**R(1, 4) - 7**(-x)/log(7)),
   A(r'4\sqrt[4]{x^{5}}+\frac{7^{-x}}{\ln 7}+C', 4*(x**5)**R(1, 4) + 7**(-x)/log(7)),
   A(r'\frac{25}{4}\sqrt[4]{x^{5}}-\frac{7^{-x}}{\ln 7}+C', R(25, 4)*(x**5)**R(1, 4) - 7**(-x)/log(7)),
   A(r'\frac{25}{4}\sqrt[4]{x^{5}}+\frac{7^{-x}}{\ln 7}+C', R(25, 4)*(x**5)**R(1, 4) + 7**(-x)/log(7))],
  r"$5\sqrt[4]{x}=5x^{\frac14}$ ، وتكامله $5\cdot\dfrac{x^{\frac54}}{\frac54}=4x^{\frac54}=4\sqrt[4]{x^5}$" "\n"
  r"$\displaystyle\int7^{-x}dx=\frac{7^{-x}}{-\ln7}$ ، إذن الناتج: $4\sqrt[4]{x^5}-\dfrac{7^{-x}}{\ln7}+C$",
  truth=5*x**R(1, 4) + 7**(-x), tag='تكامل الاقتران الأسي'),
# [i1] 2026 #28: integral of sin^2 x on [0, pi] = a pi (power reduction); here cos^2(x/2) on [0, 3pi] (sin x vanishes at
# both limits; sin^2 x, sin^2 2x, sin^2 3x, sin^2(x/3), cos^2 x, cos^2 2x are published); options = +-k pairs: the right a,
# the limits subtracted in reverse order (-3/2), the 1/2 of the identity dropped (3) and both (-3)
Q('f9q28', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{3\pi}«0»\,dx=a\pi$ ، فإنّ قيمة الثابت $a$ هي:", (r'\cos^{2}\frac{x}{2}', cos(x/2)**2)),
  [O(r'\frac{3}{2}', R(3, 2)), O(r'-\frac{3}{2}', -R(3, 2)), O('3', 3), O('-3', -3)],
  r"$\cos^2\dfrac x2=\dfrac{1+\cos x}{2}$ ، و $\displaystyle\int_0^{3\pi}\frac{1+\cos x}{2}\,dx=\left[\frac x2+\frac{\sin x}{2}\right]_0^{3\pi}=\frac{3\pi}{2}+0-0=\frac{3\pi}{2}$" "\n"
  r"إذن $a\pi=\dfrac{3\pi}{2}$ ، و $a=\dfrac32$",
  truth=ig(cos(x/2)**2, (x, 0, 3*pi))/pi, tag='تكامل باستعمال تقليص القوة'),
# [m1] 2026 #30: total distance for v = 4 sin t on [0, 2pi] (two equal parts, displacement 0); second use (two equal
# parts; f2q29 is the unequal one-zero use with sin 2t): a cosine with a chain factor, 4 cos(t/3) on [0, 3pi] (v = 0 at
# t = 3pi/2; cos(t/3) is used nowhere else); options = list of nameable slips: the distance 24, the displacement 0 (v
# integrated without splitting), one part only 12, the chain factor 3 forgotten (4 sin(t/3): 4 + 4 = 8)
Q('f9q29', U5[1], 'medium',
  F(r"إذا تحرّك جُسيم في مسار مستقيم، وكانت سرعته تُعطى بالاقتران: $v(t)=«0»$ ، حيث $v$ سرعته بالمتر لكل ثانية، و $t$ الزمن بالثواني، فإنّ المسافة الكلية بالأمتار التي قطعها الجُسيم في الفترة $[0,\,3\pi]$ هي:",
    (r'4\cos\frac{t}{3}', 4*cos(t/3))),
  [O('24', 24), O('0', 0), O('12', 12), O('8', 8)],
  r"$v=0$ عندما $\dfrac t3=\dfrac\pi2$ ، أي $t=\dfrac{3\pi}{2}$ ، و $\displaystyle\int4\cos\frac t3\,dt=12\sin\frac t3$" "\n"
  r"$\displaystyle\int_0^{\frac{3\pi}{2}}v\,dt=12(1-0)=12$ ، و $\displaystyle\int_{\frac{3\pi}{2}}^{3\pi}v\,dt=12(0-1)=-12$ ، والمسافة $12+|-12|=24$",
  truth=lambda: (lambda z_: sum(Abs(ig(4*cos(t/3), (t, p_, q_))) for p_, q_ in zip(z_, z_[1:])))(
      [0] + sorted(s_ for s_ in solve(cos(t/3), t) if 0 < s_ < 3*pi) + [3*pi]),
  tag='الحركة: المسافة الكلية من السرعة'),
# [o3] E (old curriculum: 2021s #8: the integral from 0 to k of x(2 - x) = 0 -> k = 3, the zero 2 of the integrand a
# trap; 2022s #6, 2021 #14), template 2025 #4: here 3x^2 - 8x (k^3 - 4k^2 = 0, k = 4; x^2 - 5x is u5e16q5); options =
# the right k, the zero 8/3 of the integrand, 8x integrated as 8x^2 (the 1/2 forgotten: k^3 - 8k^2 = 0, k = 8), 3x^2
# integrated as 3x^3 (the 1/3 forgotten: 3k^3 - 4k^2 = 0, k = 4/3)
Q('f9q30', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{k}\left(«0»\right)dx=0$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:", (r'3x^{2}-8x', 3*x**2 - 8*x)),
  [O('4', 4), O(r'\frac{8}{3}', R(8, 3)), O('8', 8), O(r'\frac{4}{3}', R(4, 3))],
  r"$\displaystyle\int_0^k\left(3x^2-8x\right)dx=\Big[x^3-4x^2\Big]_0^k=k^3-4k^2$" "\n"
  r"$k^3-4k^2=0 \Rightarrow k^2(k-4)=0$ ، و $k>0$ ، إذن $k=4$",
  truth=lambda: solve(ig(3*x**2 - 8*x, (x, 0, kp9)), kp9)[0], tag='التكامل المحدود: إيجاد ثابت'),
# [r3] 2023 #8: the integral of sin^3 x (sin^2 x = 1 - cos^2 x, then u = cos x); here 6 sin^3 2x (sin^3 x is n4q7, cos^3 2x
# is u5e16q7): the factor 6 cancels the 1/2 of du = -2 sin 2x dx and the 1/3 of u^3, so the answer has whole coefficients
# as the model's; options = the model's grid: sign x sin vs cos (the cos^3 result: u = sin 2x used)
Q('f9q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'6\sin^{3}2x', 6*sin(2*x)**3)),
  [A(r'\cos^{3}2x-3\cos 2x+C', cos(2*x)**3 - 3*cos(2*x)), A(r'3\cos 2x-\cos^{3}2x+C', 3*cos(2*x) - cos(2*x)**3),
   A(r'3\sin 2x-\sin^{3}2x+C', 3*sin(2*x) - sin(2*x)**3), A(r'\sin^{3}2x-3\sin 2x+C', sin(2*x)**3 - 3*sin(2*x))],
  r"$6\sin^32x=6\left(1-\cos^22x\right)\sin2x$ ، ونفرض $u=\cos2x \Rightarrow du=-2\sin2x\,dx$" "\n"
  r"$\displaystyle\int6\left(1-u^2\right)\cdot\frac{du}{-2}=-3\int\left(1-u^2\right)du=-3u+u^3+C=\cos^32x-3\cos2x+C$",
  truth=6*sin(2*x)**3, tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [k1] 2025 #8: price from P'(x) = -6x/sqrt(8 + x^2) (x in hundreds) and one value; here a new context (price and cost are
# published): the time a worker needs to assemble one piece falls as the pieces he has assembled grow, T'(x) =
# -2x/sqrt(x^2 + 11), x in hundreds, 14 min at 500 pieces (x = 5); options = coefficient -2 (u^(-1/2) integrated as
# 2u^(1/2)) vs -1/2 (multiplied by 1/2 instead) x sign of the constant (each constant fits its coefficient)
Q('f9q32', U5[2], 'medium',
  F(r"يُمثّل الاقتران $T(x)$ الزمن (بالدقائق) الذي يحتاج إليه عامل لتجميع القطعة الواحدة من مُنتَج معيّن، حيث $x$ عدد القطع التي جمّعها العامل بالمئات. إذا كان: $T'(x)=«0»$ هو معدّل التغيّر في زمن تجميع القطعة الواحدة، وكان زمن تجميع القطعة الواحدة $14\ \text{min}$ عندما يكون عدد القطع التي جمّعها العامل $500$ قطعة، فإنّ قاعدة الاقتران $T(x)$ هي:",
    (r'\frac{-2x}{\sqrt{x^{2}+11}}', -2*x/sqrt(x**2 + 11))),
  [O(r'T(x)=-2\sqrt{x^{2}+11}+26', -2*sqrt(x**2 + 11) + 26, 'eq'), O(r'T(x)=-2\sqrt{x^{2}+11}-26', -2*sqrt(x**2 + 11) - 26, 'eq'),
   O(r'T(x)=-\frac{1}{2}\sqrt{x^{2}+11}+17', -sqrt(x**2 + 11)/2 + 17, 'eq'), O(r'T(x)=-\frac{1}{2}\sqrt{x^{2}+11}-17', -sqrt(x**2 + 11)/2 - 17, 'eq')],
  r"$u=x^2+11 \Rightarrow du=2x\,dx$: $\displaystyle\int\frac{-2x}{\sqrt{x^2+11}}dx=-\int u^{-\frac12}du=-2u^{\frac12}=-2\sqrt{x^2+11}+C$" "\n"
  r"$500$ قطعة تعني $x=5$: $T(5)=-2\sqrt{36}+C=-12+C=14 \Rightarrow C=26$",
  truth=lambda: (lambda F_: F_ - F_.subs(x, 5) + 14)(integrate(-2*x/sqrt(x**2 + 11), x)),
  tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [f2] 2026r #7 / 2025s #10: two distinct linear factors; third use: the plain form of 2026r #7 (a quadratic denominator that
# factors, both constants positive; 1 - x is f5q33, the fake ln is f7q33): (4x + 13)/(x^2 + 3x - 10) = 3/(x - 2) + 1/(x + 5);
# options = the model's grid: constants swapped x sign of the second (B from a sign slip at x = -5)
Q('f9q33', U5[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4x+13}{x^{2}+3x-10}', (4*x + 13)/(x**2 + 3*x - 10))),
  [A(r'3\ln|x-2|+\ln|x+5|+C', 3*log(x - 2) + log(x + 5)), A(r'\ln|x-2|+3\ln|x+5|+C', log(x - 2) + 3*log(x + 5)),
   A(r'3\ln|x-2|-\ln|x+5|+C', 3*log(x - 2) - log(x + 5)), A(r'\ln|x-2|-3\ln|x+5|+C', log(x - 2) - 3*log(x + 5))],
  r"$x^2+3x-10=(x-2)(x+5)$ ، و $\dfrac{4x+13}{(x-2)(x+5)}=\dfrac{A}{x-2}+\dfrac{B}{x+5}$" "\n"
  r"عند $x=2$: $21=7A \Rightarrow A=3$ ، وعند $x=-5$: $-7=-7B \Rightarrow B=1$ ، إذن الناتج $3\ln|x-2|+\ln|x+5|+C$",
  truth=(4*x + 13)/(x**2 + 3*x - 10), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h3] 2023s #9: the integral from 1 to 2 of ln x^2 by parts (2024 #10: ln of a root); here the root ln sqrt(x^5) =
# (5/2) ln x on [1, 2] (ln x^4 on [1, 2] is u5e11q9, ln x^3 on [1, e] is n9q13, ln sqrt(x^3) and ln cbrt(x) are indefinite
# siblings); options = u5e11q9's design: the factor 5/2 on the first term only (5 ln 2 - 1), the lower-limit value -5/2
# forgotten (5 ln 2 - 5) or added (5 ln 2 - 15/2)
Q('f9q34', U5[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{1}^{2}«0»\,dx$ هي:", (r'\ln\sqrt{x^{5}}', log(sqrt(x**5)))),
  [O(r'5\ln 2-\frac{5}{2}', 5*log(2) - R(5, 2)), O(r'5\ln 2-1', 5*log(2) - 1), O(r'5\ln 2-5', 5*log(2) - 5),
   O(r'5\ln 2-\frac{15}{2}', 5*log(2) - R(15, 2))],
  r"$\ln\sqrt{x^5}=\dfrac52\ln x$ ، وبالأجزاء: $\displaystyle\int\ln x\,dx=x\ln x-x$" "\n"
  r"$\displaystyle\frac52\Big[x\ln x-x\Big]_1^2=\frac52\Big[(2\ln2-2)-(0-1)\Big]=\frac52(2\ln2-1)=5\ln2-\frac52$",
  truth=ig(expand_log(log(sqrt(x**5)), force=True), (x, 1, 2)), tag='التكامل المحدود بالأجزاء'),
# [a3] 2025 #3: first-quadrant area under c - a^x read from a figure without numbers (the limits 0 and the zero of f come
# from the formula); here 16 - 4^x (zero at x = 2; the bases 2, 3, 5 are published); options = the model's grid: divided
# vs multiplied by ln 4 x the lower-limit value 4^0 = 1 kept or forgotten
Q('f9q35', U5[5], 'medium',
  F(r"إذا كان الاقتران المُبيّن مُنحناه في الشكل الآتي هو: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة بالوحدات المربعة هي:", (r'16-4^{x}', 16 - 4**x)),
  [O(r'32-\frac{15}{\ln 4}', 32 - 15/log(4)), O(r'32-\frac{16}{\ln 4}', 32 - 16/log(4)), O(r'32-15\ln 4', 32 - 15*log(4)),
   O(r'32-16\ln 4', 32 - 16*log(4))],
  r"المنحنى يقطع المحور $x$ عندما $4^x=16$ ، أي $x=2$ ، والمنطقة من $x=0$ إلى $x=2$" "\n"
  r"$\displaystyle\int_0^2\left(16-4^x\right)dx=\left[16x-\frac{4^x}{\ln4}\right]_0^2=\left(32-\frac{16}{\ln4}\right)-\left(0-\frac{1}{\ln4}\right)=32-\frac{15}{\ln4}$",
  truth=ig(16 - 4**x, (x, 0, [s_ for s_ in solve(16 - 4**x, x) if s_.is_real][0])),
  figure=figure('f9q35', bare_area([(16 - 4**x, '#1f5fbf')], [(16 - 4**x, 0*x, 0, 2)], (-0.7, 2.75), (-2.5, 18.5),
                                   [(1.35, 12.2, r'$f(x)$', '#1f5fbf')]), 3.4, 2.9),
  tag='المساحة تحت منحنى من الشكل'),
# [a6] 2026 #36: volume of sqrt(ln x) up to x = e^2, the lower limit 1 (ln x = 0) not printed; second use, a direct
# integral (the clean by-parts integrands x^n ln x, n = 0..4, and linear x e^x are all used): f(x) = sqrt(e^(2x) - 1) up to
# x = ln 2, the lower limit 0 from e^(2x) - 1 = 0; options = 2x2 (f4q35's direct form): the value 1/2 of e^(2x)/2 at the
# lower limit subtracted or dropped (e^0 taken as 0) x the 1/2 of e^(2x)/2 kept or forgotten
Q('f9q36', U5[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=\ln 2$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{e^{2x}-1}', sqrt(exp(2*x) - 1))),
  [O(r'\pi\left(\frac{3}{2}-\ln 2\right)', pi*(R(3, 2) - log(2))), O(r'\pi(2-\ln 2)', pi*(2 - log(2))),
   O(r'\pi(3-\ln 2)', pi*(3 - log(2))), O(r'\pi(4-\ln 2)', pi*(4 - log(2)))],
  r"حدّ التكامل السفلي: $e^{2x}-1=0 \Rightarrow e^{2x}=1 \Rightarrow x=0$" "\n"
  r"$V=\pi\displaystyle\int_0^{\ln2}\left(e^{2x}-1\right)dx=\pi\left[\frac{e^{2x}}{2}-x\right]_0^{\ln2}=\pi\left[(2-\ln2)-\frac12\right]=\pi\left(\frac32-\ln2\right)$",
  truth=pi*ig(exp(2*x) - 1, (x, [s_ for s_ in solve(exp(2*x) - 1, x) if s_.is_real][0], log(2))),
  figure=figure('f9q36', vol_fig(sqrt(exp(2*x) - 1), 0, log(2), 0.98, (-0.2, 1.25), (-0.3, 2.8), r'$x=\ln 2$', (1.0, 1.75)), 3.6, 2.8),
  tag='الحجوم الدورانية من الشكل'),
# [e4] 2026r #12: dy/dx = y + 2xy through (1, 1) -> ln|y| = x + x^2 - 2; here dy/dx = y - 6xy through (-1, 1) (the model's
# form with a negative x term; 4xy - y at (-1, 1) is u5e14q12); options = sign of the x^2 term (the minus of -6x lost:
# x + 3x^2, its constant recomputed through the point) x sign of the constant
IndexQ('f9q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(-1,\,1)$ هو:", (r'y-6xy', y9 - 6*x*y9)),
  [O(r'\ln|y|=x-3x^{2}+4', log(y9) - (x - 3*x**2 + 4), 'rel'), O(r'\ln|y|=x-3x^{2}-4', log(y9) - (x - 3*x**2 - 4), 'rel'),
   O(r'\ln|y|=x+3x^{2}-2', log(y9) - (x + 3*x**2 - 2), 'rel'), O(r'\ln|y|=x+3x^{2}+2', log(y9) - (x + 3*x**2 + 2), 'rel')],
  r"$\dfrac{dy}{dx}=y(1-6x) \Rightarrow \displaystyle\int\frac{dy}{y}=\int(1-6x)\,dx \Rightarrow \ln|y|=x-3x^2+C$" "\n"
  r"عند $(-1,\,1)$: $\ln1=-1-3+C \Rightarrow 0=-4+C \Rightarrow C=4$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, y9 - 6*x*y9, -1, 1)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v1d] 2024s #14: magnitude of the position vector of a midpoint (options 3 root 2, 2 root 3, 2 root 6, 6 root 2); here
# |OM| = 3 root 5; options = the model's: |OM|, |OC + OD| (not halved), and the coefficient and the radicand swapped in both
Q('f9q38', U6[1], 'medium',
  r"إذا كانت: $C(7,\,-3,\,1)$ ، $D(-3,\,-5,\,9)$ ، وكانت $M$ نقطة منتصف $\overline{CD}$ ، فإنّ مقدار متجه الموقع للنقطة $M$ هو:",
  [O(r'3\sqrt{5}', 3*sqrt(5)), O(r'6\sqrt{5}', 6*sqrt(5)), O(r'5\sqrt{3}', 5*sqrt(3)), O(r'5\sqrt{6}', 5*sqrt(6))],
  r"$M=\left(\dfrac{7-3}{2},\ \dfrac{-3-5}{2},\ \dfrac{1+9}{2}\right)=(2,\,-4,\,5)$ ، و $|\overrightarrow{OM}|=\sqrt{4+16+25}=\sqrt{45}=3\sqrt5$",
  truth=((V(7, -3, 1) + V(-3, -5, 9))/2).norm(), tag='المتجهات: منتصف قطعة مستقيمة'),
# [v2b] 2024 #20: two parallel vectors with an unknown in each -> a + b; here u = <a - 1, 4, -2>, v = <6, -8, b - 5>
# (v = -2u); options = a + b, the sign of the ratio slipped (k = 2: 4 + 1 = 5), a - b (-11), one unknown only (b = 9)
Q('f9q39', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle a-1,\,4,\,-2\rangle$ ، $\vec{\mathbf{v}}=\langle 6,\,-8,\,b-5\rangle$ ، وكان: $\vec{\mathbf{u}}\parallel\vec{\mathbf{v}}$ ، فإنّ قيمة $(a+b)$ هي:",
  [O('7', 7), O('5', 5), O('-11', -11), O('9', 9)],
  r"$\vec{\mathbf{v}}=k\vec{\mathbf{u}}$: من المركبة الثانية $-8=4k \Rightarrow k=-2$" "\n"
  r"$6=-2(a-1) \Rightarrow a-1=-3 \Rightarrow a=-2$ ، و $b-5=-2(-2)=4 \Rightarrow b=9$ ، إذن $a+b=7$",
  truth=lambda: (lambda s_: s_[a] + s_[b])(solve(list(V(a - 1, 4, -2).cross(V(6, -8, b - 5))), [a, b], dict=True)[0]),
  tag='توازي المتجهات وإيجاد ثابت'),
# [v8] 2023 #17: F on PQ with PF = (3/4) PQ; first use (f1q41 is the AC = (1/3) CB use): AD = (3/4) AB with coordinates;
# options = the model's grid (as u6e7q6): 3/4 or 1/4 of AB (the 3/4 measured from B: B - (3/4)AB = A + (1/4)AB) x A added
# or not
Q('f9q40', U6[1], 'medium',
  r"إذا كانت: $A(-3,\,2,\,5)$ ، $B(5,\,-6,\,1)$ ، وكانت $D$ نقطة على $\overline{AB}$ بحيث $\overrightarrow{AD}=\frac{3}{4}\overrightarrow{AB}$ ، فإنّ إحداثيات النقطة $D$ هي:",
  [pt_opt(3, -4, 2), pt_opt(6, -6, -3), pt_opt(-1, 0, 4), pt_opt(2, -2, -1)],
  r"$\overrightarrow{AB}=\langle 8,\,-8,\,-4\rangle$ ، و $\overrightarrow{AD}=\dfrac34\langle 8,\,-8,\,-4\rangle=\langle 6,\,-6,\,-3\rangle$" "\n"
  r"$D=A+\overrightarrow{AD}=(-3+6,\ 2-6,\ 5-3)=(3,\,-4,\,2)$",
  truth=T3(V(-3, 2, 5) + R(3, 4)*(V(5, -6, 1) - V(-3, 2, 5))), tag='تقسيم قطعة مستقيمة بنسبة'),
# [v14a] 2026 #41: cuboid in the ministry's drawing, vertex B given; first use: the midpoint of a segment joining two
# vertices, here the top-face diagonal AC (GA is u6e4q4, CF is n6q20); options = one vertex misread each time (A read as E
# on the floor, C read as D, A read as D)
Q('f9q41', U6[1], 'medium',
  r"في متوازي المستطيلات الآتي، إذا كانت إحداثيات الرأس $B$ هي: $(8,\,4,\,6)$ ، فإنّ إحداثيات نقطة منتصف $\overline{AC}$ هي:",
  [pt_opt(4, 2, 6), pt_opt(4, 2, 3), pt_opt(4, 0, 6), pt_opt(0, 2, 6)],
  r"من الشكل: $A(8,\,0,\,6)$ (فوق $E$ على ارتفاع $6$) ، و $C(0,\,4,\,6)$ (فوق $G$ على ارتفاع $6$)" "\n"
  r"منتصف $\overline{AC}$: $\left(\dfrac{8+0}{2},\ \dfrac{0+4}{2},\ \dfrac{6+6}{2}\right)=(4,\,2,\,6)$",
  truth=T3((V(8, 0, 6) + V(0, 4, 6))/2), figure=figure('f9q41', iso_box(8, 4, 6), 3.6, 3.2), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [L1] 2026 #38 / 2024s #18: line parallel to v through a point whose position vector has a missing component, each option
# naming its own line; second use: the j component missing, and v with a zero component too (its i); options = point and
# direction swapped x the missing component of A put in the wrong slot
Q('f9q42', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المتجه: $\vec{\mathbf{v}}=-4\hat{j}+3\hat{k}$ ، ويمرّ بالنقطة $A$ التي متجه موقعها: $2\hat{i}-5\hat{k}$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [named_line('m', (2, 0, -5), (0, -4, 3)), named_line('p', (0, -4, 3), (2, 0, -5)),
   named_line('r', (2, -5, 0), (0, -4, 3)), named_line('n', (0, -4, 3), (2, -5, 0))],
  r"النقطة: $\langle 2,\,0,\,-5\rangle$ (مركبة $\hat{j}$ صفر)، والاتجاه: $\langle 0,\,-4,\,3\rangle$ (مركبة $\hat{i}$ صفر)" "\n"
  r"$\vec{\mathbf{m}}=\langle 2,\,0,\,-5\rangle+t\langle 0,\,-4,\,3\rangle$",
  truth=Tuple(Tuple(2, 0, -5), Tuple(0, -4, 3)), tag='معادلة المستقيم في الفضاء'),
# [L6] 2026r #20: distance from P to a line, the foot F given; first use: a surd answer; options = |PF| or |PF|^2 x the
# sign slip with the negative coordinate (2 - (-1) taken as 2 - 1)
Q('f9q43', U6[2], 'medium',
  r"إذا كانت $P(5,\,-1,\,3)$ نقطة غير واقعة على المستقيم $l$ ، وكانت $F(3,\,2,\,7)$ مسقط العمود من النقطة $P$ على المستقيم $l$ ، فإنّ البُعد بين النقطة $P$ والمستقيم $l$ (بوحدات الطول) هو:",
  [O(r'\sqrt{29}', sqrt(29)), O('29', 29), O(r'\sqrt{21}', sqrt(21)), O('21', 21)],
  r"$\overrightarrow{PF}=\langle 3-5,\ 2-(-1),\ 7-3\rangle=\langle -2,\,3,\,4\rangle$" "\n" r"البُعد $=|\overrightarrow{PF}|=\sqrt{4+9+16}=\sqrt{29}$",
  truth=(V(3, 2, 7) - V(5, -1, 3)).norm(), tag='بعد نقطة عن مستقيم'),
# [D4] 2026 #43: three points, two side vectors given (one pointing into the common vertex) -> a dot product; second use
# with AB and CB given (both into B). The blueprint's BA . BC equals AB . CB, the direct product, so a student who
# multiplies the given vectors directly would be right and the model's +-(direct product) distractors would coincide with
# the answer: here the angle at C, CB . CA with CA = CB + BA = CB - AB (the model's arrangement read from the second
# vector); options = the model's: +-(right value), +-(AB . CB used directly)
Q('f9q44', U6[3], 'medium',
  r"إذا كانت $A,\ B,\ C$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{AB}=\langle 1,\,4,\,-1\rangle$ ، $\overrightarrow{CB}=\langle 2,\,-1,\,2\rangle$ ، فإنّ $\overrightarrow{CB}\cdot\overrightarrow{CA}$ يساوي:",
  [O('13', 13), O('-13', -13), O('-4', -4), O('4', 4)],
  r"$\overrightarrow{CA}=\overrightarrow{CB}+\overrightarrow{BA}=\overrightarrow{CB}-\overrightarrow{AB}=\langle 2-1,\ -1-4,\ 2+1\rangle=\langle 1,\,-5,\,3\rangle$" "\n"
  r"$\overrightarrow{CB}\cdot\overrightarrow{CA}=2(1)+(-1)(-5)+2(3)=2+5+6=13$",
  truth=lambda: (lambda A_, C_: (-C_).dot(A_ - C_))(-V(1, 4, -1), -V(2, -1, 2)), tag='الضرب القياسي ومتجهات بين نقاط'),
# [D7] 2025 #20: the angle from the magnitudes and the dot product; second use (f6q45 is the acute one): a negative dot
# product, an obtuse angle, in radians: cos = -1/2; options = special angles: the minus sign dropped (pi/3), the root 2 of
# |p| dropped from the product of the magnitudes (cos = -root2/2: 3pi/4), both (pi/4)
Q('f9q45', U6[3], 'medium',
  r"إذا كان: $|\vec{\mathbf{p}}|=2\sqrt{2}$ ، $|\vec{\mathbf{q}}|=3$ ، $\vec{\mathbf{p}}\cdot\vec{\mathbf{q}}=-3\sqrt{2}$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{p}}$ و $\vec{\mathbf{q}}$ هو:",
  [O(r'\frac{2\pi}{3}', 2*pi/3), O(r'\frac{\pi}{3}', pi/3), O(r'\frac{3\pi}{4}', 3*pi/4), O(r'\frac{\pi}{4}', pi/4)],
  r"$\cos\theta=\dfrac{\vec{\mathbf{p}}\cdot\vec{\mathbf{q}}}{|\vec{\mathbf{p}}||\vec{\mathbf{q}}|}=\dfrac{-3\sqrt2}{2\sqrt2\times3}=\dfrac{-3\sqrt2}{6\sqrt2}=-\dfrac12$" "\n"
  r"و $0\le\theta\le\pi$ ، إذن $\theta=\pi-\dfrac{\pi}{3}=\dfrac{2\pi}{3}$",
  truth=acos(-3*sqrt(2)/(2*sqrt(2)*3)), tag='الزاوية بين متجهين'),
# ---------------- unit 7
# [G2] 2023 #21: P(X > k) for a given geometric variable; first use (f5q46 is the E(X) use): Geo(0.6), P(X > 3) = 0.4^3;
# options = q^3, q^2 p (P(X = 3)), 1 - q^3 (the complement P(X <= 3)), q^4 (one failure too many)
Q('f9q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(0.6)$ ، فإنّ $P(X>3)$ يساوي:",
  [D('0.064'), D('0.096'), D('0.936'), D('0.0256')],
  r"$X>3$ يعني أن المحاولات الثلاث الأولى كلها فشل: $P(X>3)=(1-0.6)^3=(0.4)^3=0.064$",
  truth=1 - sum(geo(R(3, 5), k_) for k_ in range(1, 4)), tag='التوزيع الهندسي: احتمال «أكبر من»'),
# [G4] 2026 #46: X ~ Geo(p) and P(X = a)/P(X = b) given as a power of 1/(1 - p) -> E(X); second use (f4q46 is 4 and 7,
# three apart): P(X = 5)/P(X = 7) = 25/16 (two apart, q^2 = 16/25, q = 4/5, p = 1/5); options = 1/p, p, 1 - p, 1/(1 - p)
Q('f9q47', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $\dfrac{P(X=5)}{P(X=7)}=\dfrac{25}{16}$ ، فإنّ التوقّع للمتغيّر العشوائي $X$ هو:",
  [O('5', 5), O(r'\frac{1}{5}', R(1, 5)), O(r'\frac{4}{5}', R(4, 5)), O(r'\frac{5}{4}', R(5, 4))],
  r"$\dfrac{P(X=5)}{P(X=7)}=\dfrac{(1-p)^4p}{(1-p)^6p}=\dfrac{1}{(1-p)^2}=\dfrac{25}{16} \Rightarrow 1-p=\dfrac45 \Rightarrow p=\dfrac15$" "\n"
  r"$E(X)=\dfrac1p=5$",
  truth=lambda: 1/[s_ for s_ in solve(Eq(geo(pp9, 5)/geo(pp9, 7), R(25, 16)), pp9) if s_ < 1][0],
  tag='التوزيع الهندسي: نسبة احتمالين والتوقع'),
# [B3] 2023 #22: at least n - 1 successes in n trials, the options written as expressions; here a weather forecast that
# is right with probability 4/5, followed for 5 days (n(1 - p) = 1, so the binomial coefficient 5 cancels the 1/5); options
# = the right sum, X = 5 only, one ordering of the 4 successes, the second term written with (1/5)^5
Q('f9q48', U7[1], 'medium',
  r"إذا كان احتمال أن يكون توقّع نشرة الطقس صحيحًا في اليوم الواحد يساوي $\dfrac{4}{5}$ ، وتوبعت النشرة مدّة $5$ أيام، فإنّ احتمال أن يكون التوقّع صحيحًا في $4$ أيام منها على الأقل هو:",
  [O(r'\left(\frac{4}{5}\right)^{4}+\left(\frac{4}{5}\right)^{5}', R(4, 5)**4 + R(4, 5)**5), O(r'\left(\frac{4}{5}\right)^{5}', R(4, 5)**5),
   O(r'\left(\frac{4}{5}\right)^{4}\cdot\frac{1}{5}', R(4, 5)**4*R(1, 5)), O(r'\left(\frac{4}{5}\right)^{4}+\left(\frac{1}{5}\right)^{5}', R(4, 5)**4 + R(1, 5)**5)],
  r"$X\sim B\left(5,\frac45\right)$: $P(X=4)=\binom54\left(\frac45\right)^4\frac15=5\cdot\frac15\left(\frac45\right)^4=\left(\frac45\right)^4$ ، و $P(X=5)=\left(\frac45\right)^5$" "\n"
  r"$P(X\ge4)=\left(\frac45\right)^4+\left(\frac45\right)^5$",
  truth=binom(5, R(4, 5), 4) + binom(5, R(4, 5), 5), tag='توزيع ذي الحدين: احتمال «على الأقل»'),
# [N2] 2023 #24 family (2025s #25): the empirical rule with the curve and the note; third use (form 3): sigma from the
# interval that holds 95 % (corn-cob lengths, 19 cm to 25 cm; egg masses are f4q50's context); options = sigma, sigma^2
# (the variance), 2 sigma (the half-width taken as sigma), 4 sigma (the whole width taken as sigma)
Q('f9q49', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(22,\,\sigma^2)$ على أطوال كيزان الذرة (بالسنتيمتر) في إحدى المزارع. إذا كانت أطوال $95\%$ منها تتراوح بين $19\ \text{cm}$ و $25\ \text{cm}$ ، فإنّ قيمة الانحراف المعياري $\sigma$ لأطوال الكيزان هي:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [D('1.5', 'cm'), D('2.25', 'cm'), D('3', 'cm'), D('6', 'cm')],
  r"من الشكل: $95\%$ من القيم بين $\mu-2\sigma$ و $\mu+2\sigma$ ، إذن $22+2\sigma=25 \Rightarrow 2\sigma=3 \Rightarrow \sigma=1.5\ \text{cm}$",
  truth=lambda: R(25 - 22)/[k_ for k_ in (1, 2, 3) if emp(-k_, k_) == R(95, 100)][0],
  figure=figure('f9q49', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N5] 2023 #25 / 2026r #25: x from a given probability with the table; first use: P(X < x) above 0.5 (the only table item
# of the paper, so the table is in the stem, as 2023 #25); options = mu + z sigma, the z itself, z sigma (mu forgotten),
# mu + z sigma^2 (the variance used)
Q('f9q50', U7[2], 'medium',
  r"إذا كان: $X\sim N(65,\,25)$ ، فإنّ قيمة $x$ التي تُحقّق $P(X<x)=0.9192$ هي:" + ztable(1.3, 1.4, 1.5),
  [D('72'), D('1.4'), D('7'), D('100')],
  r"من الجدول: $P(Z<1.4)=0.9192$ ، إذن $z=1.4$ ، و $\sigma=\sqrt{25}=5$" "\n"
  r"$\dfrac{x-65}{5}=1.4 \Rightarrow x=65+5(1.4)=72$",
  truth=lambda: 65 + 5*[z_ for z_ in (R(13, 10), R(14, 10), R(15, 10)) if Ph(z_) == R('0.9192')][0],
  tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
]
