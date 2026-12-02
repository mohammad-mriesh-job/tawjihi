"""Full-year mock paper 3, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

mu3 = Symbol('mu', positive=True)
vt3 = [(0, -2), (2, 2), (4, 2), (6, 0)]                    # item 30: below the axis on [0, 1], above it on [1, 6]
A38_3, B38_3, C38_3 = V(5, -3, 2), V(1, 1, -4), V(-2, 4, 0)  # items 38-39 (shared stem)
d39_3 = Matrix(symbols('d1:4'))
pg41_3 = plane_pts((0.0, 0.0), (0.12, 0.38), (0.6, 0.0),
                   {'M': 0, 'N': 4*vb, 'P': 6*va + 4*vb, 'Q': 6*va, 'Y': 3*va + 2*vb, 'Z': 6*vb})
c43_3 = Symbol('c')
ZS3 = (R(18, 100), R(4, 5), R(6, 5), R(5, 4), R(9, 5))     # the one table of items 49-50

B3 = [
# ---------------- unit 5
# [t1] 2026 #26: integral of cot(x/2); first use: tan(x/k), here tan(x/6) (x/2, x/3, x/4 and x/5 are the model's or a
# published sibling's inner, with the same option set); options = -ln|cos| (tan) vs ln|sin| (the cot antiderivative) x
# coefficient 6 (divided by the inner's 1/6) vs 1/6 (the chain factor multiplied)
Q('f3q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\tan\frac{x}{6}', tan(x/6))),
  [A(r'-6\ln\left|\cos\frac{x}{6}\right|+C', -6*log(cos(x/6))), A(r'6\ln\left|\sin\frac{x}{6}\right|+C', 6*log(sin(x/6))),
   A(r'-\frac{1}{6}\ln\left|\cos\frac{x}{6}\right|+C', -log(cos(x/6))/6), A(r'\frac{1}{6}\ln\left|\sin\frac{x}{6}\right|+C', log(sin(x/6))/6)],
  r"$\tan\frac x6=\dfrac{\sin\frac x6}{\cos\frac x6}$ ، والبسط يساوي $-6$ مرّة مشتقة المقام، إذن: $\displaystyle\int\tan\frac x6\,dx=-6\ln\left|\cos\frac x6\right|+C$",
  truth=tan(x/6), tag='تكامل الاقترانات المثلثية'),
# [x2] 2026r #1: k e^(mx) + a^(mx) with one chain factor m; here 8e^(4x) + 5^(4x) (not 3e^(2x) + 3^(2x), 6e^(3x) + 5^(2x),
# 9e^(3x) + 7^(3x)); options = the model's grid: coefficient 8/4 kept or the 8 lost (e^(4x)/4) x the chain factor 4
# divided under 5^(4x) or not (ln 5 in all four)
Q('f3q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'8e^{4x}+5^{4x}', 8*exp(4*x) + 5**(4*x))),
  [A(r'2e^{4x}+\frac{5^{4x}}{4\ln 5}+C', 2*exp(4*x) + 5**(4*x)/(4*log(5))), A(r'2e^{4x}+\frac{5^{4x}}{\ln 5}+C', 2*exp(4*x) + 5**(4*x)/log(5)),
   A(r'\frac{e^{4x}}{4}+\frac{5^{4x}}{4\ln 5}+C', exp(4*x)/4 + 5**(4*x)/(4*log(5))), A(r'\frac{e^{4x}}{4}+\frac{5^{4x}}{\ln 5}+C', exp(4*x)/4 + 5**(4*x)/log(5))],
  r"$\displaystyle\int8e^{4x}dx=\frac{8e^{4x}}{4}=2e^{4x}$ ، و $\displaystyle\int5^{4x}dx=\frac{5^{4x}}{4\ln5}$" "\n" r"الناتج: $2e^{4x}+\dfrac{5^{4x}}{4\ln5}+C$",
  truth=8*exp(4*x) + 5**(4*x), tag='تكامل الاقتران الأسي'),
# [i6] 2025 #1: a quotient that sum-to-product turns into a constant (the product on top, so the constant is a half);
# here the difference of two cosines below, cos 5x - cos 3x = -2 sin 4x sin x, and a 3 on top -> -3/2 (new angles; not
# u5e8q1, n9q3, u5e19q2, whose sets are +-x/2, +-x and +-2x, +-x); options = sign (the minus of the cos A - cos B
# identity lost) x 3/2 vs 3 (the factor 2 of the identity dropped)
Q('f3q28', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3\sin 4x\,\sin x}{\cos 5x-\cos 3x}', 3*sin(4*x)*sin(x)/(cos(5*x) - cos(3*x)))),
  [A(r'-\frac{3}{2}x+C', -R(3, 2)*x), A(r'\frac{3}{2}x+C', R(3, 2)*x), A(r'-3x+C', -3*x), A(r'3x+C', 3*x)],
  r"$\cos5x-\cos3x=-2\sin\frac{5x+3x}{2}\sin\frac{5x-3x}{2}=-2\sin4x\sin x$" "\n"
  r"المقدار $\dfrac{3\sin4x\sin x}{-2\sin4x\sin x}=-\dfrac32$ ، إذن التكامل $-\dfrac32x+C$",
  truth=3*sin(4*x)*sin(x)/(cos(5*x) - cos(3*x)), tag='تكامل باستعمال تحويل المجموع إلى ضرب'),
# [g1] 2026r #4: 6/(2x + 2) on [0, 1] -> 3 ln 2 (the lower limit gives ln 2, not ln 1 = 0); here 6/(2x + 5) on [0, 10]
# -> 3 ln 5 (lower value ln 5, upper ln 25 = its square, as in the model); options = k ln m: the lower limit dropped
# (3 ln 25, which is also what the chain factor forgotten gives: 6 ln 5), ln 25 - ln 5 taken as ln 20, the chain factor
# multiplied (12 ln 5)
Q('f3q29', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{0}^{10}«0»\,dx$ هي:", (r'\frac{6}{2x+5}', 6/(2*x + 5))),
  [O(r'3\ln 5', 3*log(5)), O(r'3\ln 25', 3*log(25)), O(r'3\ln 20', 3*log(20)), O(r'12\ln 5', 12*log(5))],
  r"$\displaystyle\int\frac{6}{2x+5}\,dx=\frac62\ln|2x+5|=3\ln|2x+5|$" "\n" r"$\Big[3\ln(2x+5)\Big]_0^{10}=3\ln25-3\ln5=3\ln\dfrac{25}{5}=3\ln5$",
  truth=ig(6/(2*x + 5), (x, 0, 10)), tag='التكامل المحدود: ناتج لوغاريتمي'),
# [v2] 2024s #12 / 2023s #12: v-t graph, the start x = 3 given -> the total distance; a new shape: starting below the
# axis (v = -2), rising through it at t = 1, a plateau v = 2, falling to 0 at t = 6; options = distance (8),
# displacement (6), final position (3 + 6 = 9), the area above the axis only (7)
Q('f3q30', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة المتجهة – الزمن لجُسيم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,6]$. إذا كان موقع الجُسيم الابتدائي $x=3\ \text{m}$ ، فإنّ المسافة الكلية التي قطعها الجُسيم في هذه الفترة هي:",
  [O('8', 8, units='m'), O('6', 6, units='m'), O('9', 9, units='m'), O('7', 7, units='m')],
  r"تحت محور $t$: $[0,1]$: $\frac12(1)(2)=1$ ؛ وفوقه: $[1,2]$: $\frac12(1)(2)=1$ ، $[2,4]$: $2\times2=4$ ، $[4,6]$: $\frac12(2)(2)=2$ ، والمجموع $7$" "\n"
  r"المسافة $7+1=8\ \text{m}$ (الموقع الابتدائي لا يدخل في المسافة)",
  truth=pw_integral(vt3, 0, 6, absolute=True), figure=figure('f3q30', vt5(vt3, 6, -2, 2), 4.2, 3.2),
  tag='الحركة من منحنى السرعة–الزمن'),
# [q2] 2025 #7: e^(6x)(2 - 2/e^x)^5 = 32 e^x (e^x - 1)^5 on [-2, 0] (only the lower limit contributes); simpler here:
# e^(5x)(2 - 2/e^x)^4 = 16 e^x (e^x - 1)^4 on [-1, 0] (k = 4: k = 2 and k = 3 are published, and with them any other a is
# a multiple of a published integrand); options = sign x power raised or not (the not-raised pair written with the
# bracket 1 - 1/e, as the published siblings)
Q('f3q31', U5[2], 'hard',
  F(r"قيمة: $\displaystyle\int_{-1}^{0}«0»\,dx$ هي:", (r'e^{5x}\left(2-\frac{2}{e^{x}}\right)^{4}', exp(5*x)*(2 - 2/exp(x))**4)),
  [O(r'-\frac{16}{5}\left(\frac{1}{e}-1\right)^{5}', -R(16, 5)*(1/E - 1)**5), O(r'\frac{16}{5}\left(\frac{1}{e}-1\right)^{5}', R(16, 5)*(1/E - 1)**5),
   O(r'-\frac{16}{5}\left(1-\frac{1}{e}\right)^{4}', -R(16, 5)*(1 - 1/E)**4), O(r'\frac{16}{5}\left(1-\frac{1}{e}\right)^{4}', R(16, 5)*(1 - 1/E)**4)],
  r"$e^{5x}\left(2-\frac{2}{e^x}\right)^4=16e^{5x}\left(\frac{e^x-1}{e^x}\right)^4=16e^x(e^x-1)^4$ ، و $u=e^x-1 \Rightarrow du=e^x\,dx$ ، والحدود: $x=-1\to u=\frac1e-1$ ، $x=0\to u=0$" "\n"
  r"$\displaystyle\int_{\frac1e-1}^{0}16u^4\,du=\left[\frac{16u^5}{5}\right]_{\frac1e-1}^{0}=0-\frac{16}{5}\left(\frac1e-1\right)^5=-\frac{16}{5}\left(\frac1e-1\right)^5$",
  truth=ig(exp(5*x)*(2 - 2/exp(x))**4, (x, -1, 0)), tag='التكامل المحدود بالتعويض'),
# [l5] 2025s #6: definite f'/f, cos 2x/(sin x cos x + 1) on [0, pi/4] -> ln(3/2); here an exponential inner (the
# directive's e^x/(e^x + c) family): e^(2x)/(e^(2x) + 1) on [0, ln 3] -> (1/2) ln 5; options = logs of simple numbers:
# the 1/2 dropped (ln 5), the lower limit forgotten ((1/2) ln 10), ln 10 - ln 2 taken as ln(10 - 2) ((1/2) ln 8)
Q('f3q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\ln 3}«0»\,dx$ هي:", (r'\frac{e^{2x}}{e^{2x}+1}', exp(2*x)/(exp(2*x) + 1))),
  [O(r'\frac{1}{2}\ln 5', log(5)/2), O(r'\ln 5', log(5)), O(r'\frac{1}{2}\ln 10', log(10)/2), O(r'\frac{1}{2}\ln 8', log(8)/2)],
  r"$u=e^{2x}+1 \Rightarrow du=2e^{2x}\,dx$ ، والحدود: $x=0\to u=2$ ، $x=\ln3\to u=e^{2\ln3}+1=10$" "\n"
  r"$\displaystyle\frac12\int_2^{10}\frac{du}{u}=\frac12\left(\ln10-\ln2\right)=\frac12\ln5$",
  truth=ig(exp(2*x)/(exp(2*x) + 1), (x, 0, log(3))), tag='التكامل بالتعويض: لوغاريتمات'),
# [f4] 2025s #5: (x^2 + 3x + 9)/(x + 3) = x + 9/(x + 3), the antiderivative given as ax^2 + 9 ln|x + 3| -> a = 1/2;
# second use, here (7x^2 + 14x - 3)/(x + 2) = 7x - 3/(x + 2) -> a = 7/2 (a negative remainder); options as the model:
# 7/2, 14 (multiplied by the new power 2), 7 (not divided), 1/2 (the quotient's 7 dropped)
Q('f3q33', U5[3], 'medium',
  F(r"إذا كان: $\displaystyle\int «0»\,dx=ax^{2}-3\ln|x+2|+C$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{7x^{2}+14x-3}{x+2}', (7*x**2 + 14*x - 3)/(x + 2))),
  [O(r'\frac{7}{2}', R(7, 2)), O('14', 14), O('7', 7), O(r'\frac{1}{2}', R(1, 2))],
  r"$7x^2+14x=7x(x+2)$ ، إذن $\dfrac{7x^2+14x-3}{x+2}=7x-\dfrac{3}{x+2}$" "\n"
  r"$\displaystyle\int\left(7x-\frac{3}{x+2}\right)dx=\frac72x^2-3\ln|x+2|+C$ ، إذن $a=\dfrac72$",
  truth=lambda: integrate(apart((7*x**2 + 14*x - 3)/(x + 2), x), x).coeff(x, 2), tag='التكامل بالكسور الجزئية: كسر غير فعلي'),
# [h5] 2023s #10: x csc^2 x by parts (the second integral is the integral of cot); here 4x sec^2 2x (u = 4x,
# v = (1/2) tan 2x; the second integral is the integral of tan 2x); options = the model's grid: ln|cos| vs ln|sin| (the
# tan and cot rules swapped) x sign of v (v = -(1/2) tan 2x carried through)
Q('f3q34', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'4x\sec^{2}2x', 4*x*sec(2*x)**2)),
  [A(r'2x\tan 2x+\ln\left|\cos 2x\right|+C', 2*x*tan(2*x) + log(cos(2*x))), A(r'2x\tan 2x-\ln\left|\sin 2x\right|+C', 2*x*tan(2*x) - log(sin(2*x))),
   A(r'-2x\tan 2x-\ln\left|\cos 2x\right|+C', -2*x*tan(2*x) - log(cos(2*x))), A(r'-2x\tan 2x+\ln\left|\sin 2x\right|+C', -2*x*tan(2*x) + log(sin(2*x)))],
  r"بالأجزاء: $u=4x \Rightarrow du=4\,dx$ ، $dv=\sec^22x\,dx \Rightarrow v=\frac12\tan2x$" "\n"
  r"$\displaystyle\int4x\sec^22x\,dx=2x\tan2x-\int2\tan2x\,dx=2x\tan2x-2\left(-\frac12\ln|\cos2x|\right)=2x\tan2x+\ln|\cos2x|+C$",
  truth=4*x*sec(2*x)**2, tag='التكامل بالأجزاء'),
# [a4] 2025s #3: area under x(2 - x)^2 between its zeros (figure without numbers); here x(3 - 2x)^2 (zeros 0 and 3/2:
# every x(c - x)^2 or x^2(c - x) with c = 1, 2, 3, 4 is published or the mirror image of one); options = the reciprocal
# of the answer and two expansion slips ((3 - 2x)^2 taken as 9 - 4x^2, or as 9 + 4x^2)
Q('f3q35', U5[5], 'medium',
  F(r"إذا كان الاقتران المُبيّن مُنحناه في الشكل الآتي هو: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'x(3-2x)^{2}', x*(3 - 2*x)**2)),
  [O(r'\frac{27}{16}', R(27, 16)), O(r'\frac{16}{27}', R(16, 27)), O(r'\frac{81}{16}', R(81, 16)), O(r'\frac{243}{16}', R(243, 16))],
  r"المنحنى يقطع المحور $x$ عند $x=0$ ويمسّه عند $x=\frac32$ ، و $x(3-2x)^2=9x-12x^2+4x^3$" "\n"
  r"$\displaystyle\int_0^{\frac32}\left(9x-12x^2+4x^3\right)dx=\left[\frac{9x^2}{2}-4x^3+x^4\right]_0^{\frac32}=\frac{81}{8}-\frac{27}{2}+\frac{81}{16}=\frac{27}{16}$",
  truth=ig(x*(3 - 2*x)**2, (x, 0, R(3, 2))),
  figure=figure('f3q35', bare(region5(x*(3 - 2*x)**2, 0*x, 0, R(3, 2), (-0.35, 2.0), (-0.45, 2.6), [(0.86, 1.95, r'$f(x)$', '#1f5fbf')])), 3.6, 3.0),
  tag='المساحة تحت منحنى من الشكل'),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36: washers from a figure; here a
# parabola below a horizontal line (x^2 and y = 1: inner radius x^2, outer radius 1; the published pairs are a root and a
# line, a line and a parabola, a line and a cubic, two parabolas, 9 - x^2 above y = 5); options = pi times the integral
# of (f - g)^2, pi forgotten, the subtraction in the wrong order
Q('f3q36', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ والمستقيم $y=1$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'x^{2}', x**2)),
  [O(r'\frac{8\pi}{5}', 8*pi/5), O(r'\frac{16\pi}{15}', 16*pi/15), O(r'\frac{8}{5}', R(8, 5)), O(r'-\frac{8\pi}{5}', -8*pi/5)],
  r"التقاطع: $x^2=1 \Rightarrow x=\pm1$ ، وبينهما المستقيم $y=1$ فوق المنحنى: نصف القطر الخارجي $1$ والداخلي $x^2$" "\n"
  r"$\displaystyle V=\pi\int_{-1}^{1}\left(1^2-(x^2)^2\right)dx=\pi\left[x-\frac{x^5}{5}\right]_{-1}^{1}=\pi\left(2-\frac25\right)=\frac{8\pi}{5}$",
  truth=(lambda r_: pi*ig(1 - (x**2)**2, (x, r_[0], r_[1])))(sorted(solve(x**2 - 1, x))),
  figure=figure('f3q36', bare_fill([(x**2, '#1f5fbf'), (1 + 0*x, '#d04a1a')], (1 + 0*x, x**2, -1, 1), (-1.7, 1.7), (-0.35, 2.0),
                                   [(0.98, 0.3, r'$f(x)$', '#1f5fbf'), (-1.68, 1.1, r'$y=1$', '#d04a1a')]), 3.4, 3.0),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [e3] 2023s #13: dy/dx = tan x - x e^(-x^2) through (0, 0) (trig + an f' e^f term); second use: here
# cos x + 6x e^(3x^2) through (0, 4) (cos instead of tan or cot; 6x is the whole derivative of 3x^2); options = the
# model's grid: sign of the trig antiderivative (sin vs -sin) x sign of the constant (e^0 = 1 moved: 3 vs -3)
Q('f3q37', U5[6], 'easy',
  F(r"إذا كانت: $\dfrac{dy}{dx}=«0»$ ، فإنّ الحلّ الخاص الذي يُحقّق النقطة $(0,\,4)$ هو:", (r'\cos x+6xe^{3x^{2}}', cos(x) + 6*x*exp(3*x**2))),
  [O(r'y=\sin x+e^{3x^{2}}+3', sin(x) + exp(3*x**2) + 3, 'eq'), O(r'y=-\sin x+e^{3x^{2}}+3', -sin(x) + exp(3*x**2) + 3, 'eq'),
   O(r'y=\sin x+e^{3x^{2}}-3', sin(x) + exp(3*x**2) - 3, 'eq'), O(r'y=-\sin x+e^{3x^{2}}-3', -sin(x) + exp(3*x**2) - 3, 'eq')],
  r"$y=\displaystyle\int\left(\cos x+6xe^{3x^2}\right)dx=\sin x+e^{3x^2}+C$ (مشتقة $3x^2$ هي $6x$)" "\n"
  r"عند $(0,\,4)$: $4=\sin0+e^0+C=1+C \Rightarrow C=3$ ، إذن $y=\sin x+e^{3x^2}+3$",
  truth=lambda: (lambda F_: F_ + 4 - F_.subs(x, 0))(integrate(cos(x) + 6*x*exp(3*x**2), x)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [VP] 2026 #39-40 (two items under one shared stem), form 4: A, B, C given -> the position vector of the midpoint of AB ;
# the vertex D that makes ABCD a parallelogram. Item 1: options = the 2026 #39 kind: (A + B)/2, (B - A)/2 (half of the
# vector AB), A + B (not halved), B - A (the vector AB itself)
Q('f3q38', U6[1], 'easy',
  r"متجه الموقع لنقطة منتصف $\overline{AB}$ هو:",
  [vec_opt(3, -1, -1), vec_opt(-2, 2, -3), vec_opt(6, -2, -2), vec_opt(-4, 4, -6)],
  r"منتصف $\overline{AB}$: $\left(\dfrac{5+1}{2},\ \dfrac{-3+1}{2},\ \dfrac{2-4}{2}\right)=(3,\,-1,\,-1)$ ، ومتجه موقعه $\langle 3,\,-1,\,-1\rangle$",
  truth=T3((A38_3 + B38_3)/2), tag='المتجهات: منتصف قطعة مستقيمة',
  lead=shared(r"إذا كانت: $A(5,\,-3,\,2)$ ، $B(1,\,1,\,-4)$ ، $C(-2,\,4,\,0)$ ثلاث نقاط في الفضاء", 38, 39)),
# [VP] form 4, item 2: ABCD a parallelogram -> D (AD = BC); options = the slips of 2026 #40's kind: A + C - B, C - B (the
# vector BC itself, A not added), B + C - A and A + B - C (the vertices taken in another order)
Q('f3q39', U6[1], 'medium',
  r"إذا كان $ABCD$ متوازي أضلاع، فإنّ إحداثيات الرأس $D$ هي:",
  [pt_opt(2, 0, 6), pt_opt(-3, 3, 4), pt_opt(-6, 8, -6), pt_opt(8, -6, -2)],
  r"في متوازي الأضلاع $ABCD$: $\overrightarrow{AD}=\overrightarrow{BC}=C-B=\langle -3,\,3,\,4\rangle$" "\n"
  r"$D=A+\overrightarrow{AD}=(5-3,\ -3+3,\ 2+4)=(2,\,0,\,6)$",
  truth=lambda: (lambda s_: T3(d39_3.subs(s_)))(solve(list((A38_3 + C38_3)/2 - (B38_3 + d39_3)/2), list(d39_3), dict=True)[0]),
  tag='متوازي الأضلاع في الفضاء'),
# [v2a] 2026 #42: collinear points, AB (with the unknown) and AC given; second use: the unknown inside AC, here
# AB = <-1, 2, 3>, AC = <-3, a + 1, 9> (AC = 3 AB); options as the model: the right value (5), the constant moved with the
# wrong sign (7), a + 1 matched with the first component of AC (-4), the ratio forgotten (AC = AB: 1)
Q('f3q40', U6[1], 'medium',
  r"إذا كانت $A,\ B,\ C$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{AB}=\langle -1,\,2,\,3\rangle$ ، و $\overrightarrow{AC}=\langle -3,\,a+1,\,9\rangle$ ، فإنّ قيمة $a$ التي تجعل النقاط $A,\ B,\ C$ تقع على استقامة واحدة هي:",
  [O('5', 5), O('7', 7), O('-4', -4), O('1', 1)],
  r"$\overrightarrow{AC}=k\overrightarrow{AB}$: من المركبة الأولى $-3=-k \Rightarrow k=3$ (ومن الثالثة $9=3(3)$ ✔)" "\n" r"$a+1=3(2)=6 \Rightarrow a=5$",
  truth=lambda: solve(list(V(-1, 2, 3).cross(V(-3, a + 1, 9))), a)[a], tag='النقاط على استقامة واحدة'),
# [v3a] 2026 #44 asked the other way (second use): parallelogram MNPQ, MN = 4b, MQ = 6a, Y the midpoint of the other
# diagonal NQ, Z on MN produced beyond N with MN:NZ = 2:1 -> YZ (the published ones take the diagonal from the first
# vertex and produce the side through the third vertex); options = NZ right or the ratio read the other way
# (NZ = 2 MN), x YZ or ZY
Q('f3q41', U6[1], 'hard',
  r"في الشكل الآتي $MNPQ$ متوازي أضلاع، فيه: $\overrightarrow{MN}=4\vec{\mathbf{b}}$ ، $\overrightarrow{MQ}=6\vec{\mathbf{a}}$ ، والنقطة $Y$ منتصف القطر $\overline{NQ}$. إذا كانت النقطة $Z$ تقع على امتداد $\overline{MN}$ بحيث $MN:NZ=2:1$ ، فإنّ $\overrightarrow{YZ}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو:",
  [vopt(-3*va + 4*vb), vopt(-3*va + 10*vb), vopt(3*va - 4*vb), vopt(3*va - 10*vb)],
  r"$\overrightarrow{QN}=\overrightarrow{QM}+\overrightarrow{MN}=-6\vec{\mathbf{a}}+4\vec{\mathbf{b}}$ ، فيكون $\overrightarrow{YN}=\frac12\overrightarrow{QN}=-3\vec{\mathbf{a}}+2\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{NZ}=\frac12\overrightarrow{MN}=2\vec{\mathbf{b}}$ ، إذن $\overrightarrow{YZ}=\overrightarrow{YN}+\overrightarrow{NZ}=-3\vec{\mathbf{a}}+4\vec{\mathbf{b}}$",
  truth=(4*vb + (4*vb)/2) - (4*vb + 6*va)/2,
  figure=figure('f3q41', poly_fig(pg41_3, [('N', 'P'), ('Q', 'P'), ('N', 'Q'), ('N', 'Z')],
                                  [('M', 'N', r'$4\vec{\mathbf{b}}$', (-0.2, -0.34)), ('M', 'Q', r'$6\vec{\mathbf{a}}$', (-0.62, 0.0))],
                                  {'M': (-0.22, -0.24), 'N': (-0.06, -0.32), 'P': (0.08, 0.05), 'Q': (-0.12, 0.1), 'Y': (-0.35, -0.12), 'Z': (0.02, -0.32)},
                                  dashed=[('Y', 'Z')]), 3.8, 2.8),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v6b] 2024s #15: |PQ| = |QR| with an unknown coordinate -> its two values; here |LM| = |MN| with the unknown in the
# middle component of N (M's y = -4, so the bracket is k + 4); options = mirrored pairs as the model: right (-6, -2),
# the k - (-4) sign slip (2, 6), the x and z parts of MN forgotten (-7, -1), both slips (1, 7)
Q('f3q42', U6[1], 'medium',
  r"إذا كانت: $L(1,\,-3,\,2)\ ,\ M(3,\,-4,\,0)\ ,\ N(4,\,k,\,2)$ نقاطًا في الفضاء، وكان: $|\overrightarrow{LM}|=|\overrightarrow{MN}|$ ، فإنّ قِيَم الثابت $k$ هي:",
  [pair_opt(r'-6,\ -2', -6, -2), pair_opt(r'2,\ 6', 2, 6), pair_opt(r'-7,\ -1', -7, -1), pair_opt(r'1,\ 7', 1, 7)],
  r"$|\overrightarrow{LM}|^2=2^2+(-1)^2+(-2)^2=9$ ، و $|\overrightarrow{MN}|^2=1^2+(k+4)^2+2^2=5+(k+4)^2$" "\n"
  r"$5+(k+4)^2=9 \Rightarrow (k+4)^2=4 \Rightarrow k+4=\pm2 \Rightarrow k=-2$ أو $k=-6$",
  truth=lambda: (lambda w_, u_: FiniteSet(*solve(w_.dot(w_) - u_.dot(u_), k)))(V(4, k, 2) - V(3, -4, 0), V(3, -4, 0) - V(1, -3, 2)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [L2] 2023 #18: a point with one unknown coordinate lies on a line (first use); here the unknown is the z-coordinate and
# t comes from x: 5 - t = 2; options = the 2x2 grid of the published siblings: t right (3) or sign-slipped (-3) x the
# line's point added or forgotten (c = 1 + 3t or 3t)
Q('f3q43', U6[2], 'medium',
  r"إذا كانت النقطة $(2,\,4,\,c)$ تقع على المستقيم: $\vec{\mathbf{r}}=\langle 5,\,-2,\,1\rangle+t\langle -1,\,2,\,3\rangle$ ، فإنّ قيمة الثابت $c$ هي:",
  [O('10', 10), O('-8', -8), O('9', 9), O('-9', -9)],
  r"$\langle 2,\,4,\,c\rangle=\langle 5-t,\ -2+2t,\ 1+3t\rangle$: من المركبة الأولى $5-t=2 \Rightarrow t=3$ (والثانية: $-2+6=4$ ✔)" "\n" r"$c=1+3(3)=10$",
  truth=lambda: solve(list(V(2, 4, c43_3) - V(5, -2, 1) - t*V(-1, 2, 3)), [c43_3, t], dict=True)[0][c43_3],
  tag='نقطة على مستقيم وإيجاد ثابت'),
# [D4] 2026 #43: three points, two side vectors given (one pointing into the common vertex) -> a dot product; third use:
# QP and RP given -> QP . QR (QR = QP + PR = QP - RP); options = +-(right value) (QR vs RQ), +-(QP . RP used directly)
Q('f3q44', U6[3], 'medium',
  r"إذا كانت $P,\ Q,\ R$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{QP}=\langle 2,\,1,\,-3\rangle$ ، و $\overrightarrow{RP}=\langle 1,\,-2,\,2\rangle$ ، فإنّ $\overrightarrow{QP}\cdot\overrightarrow{QR}$ يساوي:",
  [O('20', 20), O('-20', -20), O('-6', -6), O('6', 6)],
  r"$\overrightarrow{QR}=\overrightarrow{QP}+\overrightarrow{PR}=\overrightarrow{QP}-\overrightarrow{RP}=\langle 1,\,3,\,-5\rangle$" "\n"
  r"$\overrightarrow{QP}\cdot\overrightarrow{QR}=2(1)+1(3)+(-3)(-5)=20$",
  truth=lambda: (lambda P_: P_.dot((P_ - V(1, -2, 2)) - V(0, 0, 0)))(V(2, 1, -3)),
  tag='الضرب القياسي ومتجهات بين نقاط'),
# [D5] 2026 #45: triangle area from two side vectors whose dot product is zero (the right angle not stated); third use:
# the right angle at C with the vectors given the other way round (AC and BC, both into C); legs 6 and 12 (paper 4 has 6
# and 9); options = the model's list: (1/2)|AC||BC| = 36, without the 1/2 (72), the two lengths added (18), |AC| taken
# as the sum of its components 4 - 4 + 2 = 2 ((1/2)(2)(12) = 12)
Q('f3q45', U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{AC}=\langle 4,\,-4,\,2\rangle$ ، $\overrightarrow{BC}=\langle 8,\,4,\,-8\rangle$ ، فإنّ مساحته بالوحدات المربعة تساوي:",
  [O('36', 36), O('72', 72), O('18', 18), O('12', 12)],
  r"$\overrightarrow{CA}\cdot\overrightarrow{CB}=\overrightarrow{AC}\cdot\overrightarrow{BC}=32-16-16=0$ ، فالزاوية عند $C$ قائمة" "\n"
  r"$|\overrightarrow{AC}|=\sqrt{16+16+4}=6$ ، $|\overrightarrow{BC}|=\sqrt{64+16+64}=12$ ، والمساحة $\frac12(6)(12)=36$",
  truth=lambda: V(4, -4, 2).cross(V(8, 4, -8)).norm()/2, tag='مساحة مثلث باستعمال الضرب القياسي'),
# ---------------- unit 7
# [G5] 2025 #21: which experiment is geometric; options = geometric (passers-by asked until the first with blood group O),
# binomial (a fixed number of people asked), cards drawn without replacement until the first red one (the probability of
# success changes), a coin tossed until the second head (not the first success)
IndexQ('f3q46', U7[1], 'easy',
  r"إحدى التجارب الآتية تُمثّل تجربة احتمالية هندسية:",
  [T('سؤال المارّين في أحد الشوارع واحدًا تلو الآخر عن فصيلة دمهم، ثم التوقّف عند أوّل شخص فصيلة دمه $O$', 'geo'),
   T('سؤال $10$ أشخاص من المارّين في أحد الشوارع عن فصيلة دمهم، ثم تسجيل عدد الذين فصيلة دمهم $O$', 'bin'),
   T('سحب بطاقات واحدة تلو الأخرى دون إرجاع من صندوق فيه $4$ بطاقات حمراء و $6$ بطاقات زرقاء، ثم التوقّف عند سحب أوّل بطاقة حمراء', 'norep'),
   T('إلقاء قطعة نقد منتظمة بشكل متكرّر، ثم التوقّف عند ظهور الصورة للمرّة الثانية', 'second')],
  r"التجربة الهندسية: محاولات مستقلّة متكرّرة باحتمال نجاح ثابت، **وتتوقّف عند أوّل نجاح** (عدد المحاولات غير محدّد مسبقًا)." "\n"
  r"سؤال $10$ أشخاص تجربة ذات حدّين (عدد ثابت من المحاولات)، والسحب دون إرجاع يغيّر احتمال النجاح من سحبة إلى أخرى، والتوقّف عند الصورة الثانية ليس توقّفًا عند أوّل نجاح.",
  truth=lambda vals: only(vals, lambda v_: v_ == 'geo'), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B2] 2023s #22 / 2024 #21: P(X = k) of a binomial variable in a short context; second use (decimals): a seed germinates
# with probability 0.9, 3 seeds planted, exactly 2 germinate -> 3(0.9)^2(0.1) = 0.243; options = 2x2 grid: the
# coefficient C(3, 2) kept or forgotten x the exponents right or swapped (= p and q swapped)
Q('f3q47', U7[1], 'easy',
  r"احتمال أن تنبت بذرة من نوع معيّن من بذور القمح هو $0.9$. إذا زُرعت $3$ بذور من هذا النوع، فإنّ احتمال أن تنبت بذرتان منها بالضبط هو:",
  [D('0.243'), D('0.081'), D('0.027'), D('0.009')],
  r"$X\sim B(3,\,0.9)$: $P(X=2)=\binom32(0.9)^2(0.1)^1=3\times0.81\times0.1=0.243$",
  truth=binom(3, R(9, 10), 2), tag='توزيع ذي الحدين: حساب احتمال'),
# [N3] 2025 #24 / 2025s #24 / 2026r #24: symmetry without a table; second use (the interval): P(X > mu + c) = a given in a
# context -> P(mu - c < X < mu + c) = 1 - 2a; options = 1 - 2a, 1 - a, a, 2a
Q('f3q48', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(\mu,\,\sigma^2)$ على كتل حبّات البطّيخ (بالكيلوغرام) في إحدى المزارع. إذا كان: $P(X>\mu+1.5)=0.17$ ، فإنّ $P(\mu-1.5<X<\mu+1.5)$ هو:",
  [D('0.66'), D('0.83'), D('0.17'), D('0.34')],
  r"بالتماثل: $P(X<\mu-1.5)=P(X>\mu+1.5)=0.17$" "\n" r"$P(\mu-1.5<X<\mu+1.5)=1-0.17-0.17=0.66$",
  truth=1 - 2*R(17, 100), tag='التوزيع الطبيعي: التماثل'),
# [N1] 2026 #48: P(X < a) with a below the mean for N(mu, sigma^2) (first use), the table shared by items 49-50;
# options = complement or not x z right (-1.8) or the variance used in z (-18/100 = -0.18)
Q('f3q49', U7[2], 'medium',
  r"إذا كان: $X\sim N(65,\,100)$ ، فإنّ $P(X<47)$ هو:",
  [D('0.0359'), D('0.9641'), D('0.4286'), D('0.5714')],
  r"$\sigma=\sqrt{100}=10$ ، $z=\dfrac{47-65}{10}=-1.8$ ، $P(Z<-1.8)=1-P(Z<1.8)=1-0.9641=0.0359$",
  truth=Ph(R(47 - 65, 10)), tag='التوزيع الطبيعي: حساب احتمال',
  lead=ztable_note([49, 50], *ZS3), group=2),
# [N8] 2023s #25: X ~ N(mu, mu^2/4) -> P(X > 2 mu) from the table; first use (P(X > 2 mu)), here the variance 16 mu^2/25
# (sigma = 4 mu/5, z = 1.25); options = the model's grid: z right (1.25) or the factor of sigma inverted (0.8) x the
# complement or the table value
Q('f3q50', U7[2], 'hard',
  r"إذا كان: $X\sim N\left(\mu,\,\dfrac{16\mu^{2}}{25}\right)$ ، حيث $\mu>0$ ، فإنّ قيمة $P(X>2\mu)$ تساوي:",
  [D('0.1056'), D('0.8944'), D('0.2119'), D('0.7881')],
  r"$\sigma=\dfrac{4\mu}{5}$ ، و $z=\dfrac{2\mu-\mu}{\frac{4\mu}{5}}=\dfrac54=1.25$ ، إذن $P(X>2\mu)=1-P(Z<1.25)=1-0.8944=0.1056$",
  truth=lambda: 1 - Ph(simplify((2*mu3 - mu3)/sqrt(16*mu3**2/25))), tag='التوزيع الطبيعي: حساب احتمال'),
]
