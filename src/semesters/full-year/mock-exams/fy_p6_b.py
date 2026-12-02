"""Full-year mock paper 6, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

fpw_6 = Piecewise((2, x < 3), (-R(1, 3), True))           # item 30: one f with the given integrals (2 on [1, 3], -1/3 on [3, 6])
cf_6 = symbols('c0:3')                                     # item 34: f = c0 + c1 x + c2 x^2 through the given data
f34_6 = cf_6[0] + cf_6[1]*x + cf_6[2]*x**2
f34s_6 = f34_6.subs(solve([f34_6.subs(x, 0) - 2, f34_6.subs(x, 4) - 3, integrate(f34_6, (x, 0, 4)) - 7], cf_6, dict=True)[0])
kp_6 = Symbol('k', positive=True)
kq_6 = Symbol('k')
rate32_6 = -R(3, 10)*exp(-R(3, 10)*t)/(1 + exp(-R(3, 10)*t))**2
A38_6, B38_6 = V(2, 5, -3), V(-1, 3, 1)                    # items 38-39 (shared stem), C(alpha, 1, -1)
al_6 = Symbol('alpha')
PG41_6 = {'A': (0.0, 0.0), 'B': (3.0, 0.0), 'C': (3.9, 1.5), 'D': (0.9, 1.5), 'M': (1.3, 0.5)}
DEG6 = {'circ': 1}
p_6 = Symbol('p')
ZS6 = (R(19, 100), R(8, 10), R(9, 10), R(12, 10), R(13, 10))  # the one table of items 49-50

B6 = [
# ---------------- unit 5
# [t2] 2023 #2: the integral of 1/sin^2(3x) + pi; here the cos form with another argument and constant, 1/cos^2(x/2) - pi
# (published: sin^2 2x + e, cos^2 4x - e, sin^2(x/4) + pi); options = the grid of 2023 #2: tan vs -cot (the two basic
# integrals confused) x the constant integrated to -pi x or left as -pi
Q('f6q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\frac{1}{\cos^{2}\frac{x}{2}}-\pi', 1/cos(x/2)**2 - pi)),
  [A(r'2\tan\frac{x}{2}-\pi x+C', 2*tan(x/2) - pi*x), A(r'2\tan\frac{x}{2}-\pi+C', 2*tan(x/2) - pi),
   A(r'-2\cot\frac{x}{2}-\pi x+C', -2*cot(x/2) - pi*x), A(r'-2\cot\frac{x}{2}-\pi+C', -2*cot(x/2) - pi)],
  r"$\displaystyle\int\frac{1}{\cos^2\frac x2}\,dx=\int\sec^2\frac x2\,dx=\frac{\tan\frac x2}{\frac12}=2\tan\frac x2$ ، و $\displaystyle\int(-\pi)\,dx=-\pi x$" "\n"
  r"الناتج: $2\tan\dfrac x2-\pi x+C$",
  truth=1/cos(x/2)**2 - pi, tag='تكامل الاقترانات المثلثية'),
# [i3] 2024 #2: the integral of cot^2 3x + 2 through 1 + cot^2 = csc^2; here cot^2 5x + 4 (published: cot^2 x + 3,
# tan^2 2x + 3); options = the sign of the integral of csc^2 (-cot) x the -1 of the identity used (3x) or dropped (4x)
Q('f6q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\cot^{2}5x+4', cot(5*x)**2 + 4)),
  [A(r'-\frac{1}{5}\cot 5x+3x+C', -cot(5*x)/5 + 3*x), A(r'-\frac{1}{5}\cot 5x+4x+C', -cot(5*x)/5 + 4*x),
   A(r'\frac{1}{5}\cot 5x+3x+C', cot(5*x)/5 + 3*x), A(r'\frac{1}{5}\cot 5x+4x+C', cot(5*x)/5 + 4*x)],
  r"$\cot^25x=\csc^25x-1$ ، إذن $\cot^25x+4=\csc^25x+3$" "\n"
  r"$\displaystyle\int\left(\csc^25x+3\right)dx=-\frac15\cot5x+3x+C$",
  truth=cot(5*x)**2 + 4, tag='تكامل باستعمال متطابقات فيثاغورس'),
# [c2] 2023 #5: f'(x) = (3x^3 + 1)/x split term by term, and f(1) -> f; here a fourth power over x, (8x^4 - 3)/x with
# f(1) = 5 (published: (6x^2 + 5)/x, (6x^3 + 2)/x, (4x^4 - 2)/x^2); options = one slip each, its constant recomputed from
# f(1) = 5: the 8x^3 term left un-integrated, the sign of the constant, the sign of the ln term (this one still passes the point)
Q('f6q28', U5[1], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، وكان: $f(1)=5$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'\frac{8x^{4}-3}{x}', (8*x**4 - 3)/x)),
  [O(r'f(x)=2x^{4}-3\ln\left|x\right|+3', 2*x**4 - 3*log(Abs(x)) + 3, 'eq'), O(r'f(x)=8x^{3}-3\ln\left|x\right|-3', 8*x**3 - 3*log(Abs(x)) - 3, 'eq'),
   O(r'f(x)=2x^{4}-3\ln\left|x\right|-3', 2*x**4 - 3*log(Abs(x)) - 3, 'eq'), O(r'f(x)=2x^{4}+3\ln\left|x\right|+3', 2*x**4 + 3*log(Abs(x)) + 3, 'eq')],
  r"$f'(x)=\dfrac{8x^4}{x}-\dfrac3x=8x^3-\dfrac3x$ ، إذن $f(x)=2x^4-3\ln|x|+C$" "\n"
  r"$f(1)=2-0+C=5 \Rightarrow C=3$ ، فتكون $f(x)=2x^4-3\ln|x|+3$",
  truth=(lambda F_: F_ + 5 - F_.subs(x, 1))(integrate((8*x**4 - 3)/x, x).subs(log(x), log(Abs(x)))),
  tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [m2] 2024 #6: displacement for v = 2cos(t/3) on [0, 2pi] (the interval ends at a special angle, sin 0 = 0 at the lower
# limit); first use, here 3cos(t/4) on [0, 2pi/3] (t/4 = pi/6 at the end); options = sign (the integral of cos taken as
# -sin) x the special value (sin(pi/6) = 1/2, or the cosine value sqrt3/2 read instead)
Q('f6q29', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»$ ، حيث $v$ السرعة بالمتر لكل ثانية، و $t$ الزمن بالثواني. إنّ إزاحة الجُسيم بالأمتار في الفترة $\left[0,\,\frac{2\pi}{3}\right]$ هي:", (r'3\cos\frac{t}{4}', 3*cos(t/4))),
  [O('6', 6), O('-6', -6), O(r'6\sqrt{3}', 6*sqrt(3)), O(r'-6\sqrt{3}', -6*sqrt(3))],
  r"$\displaystyle\int_0^{\frac{2\pi}{3}}3\cos\frac t4\,dt=\left[12\sin\frac t4\right]_0^{\frac{2\pi}{3}}=12\sin\frac{\pi}{6}-12\sin0=12\times\frac12=6$",
  truth=integrate(3*cos(t/4), (t, 0, 2*pi/3)), tag='الحركة: الإزاحة من السرعة'),
# [o1] E (old curriculum: 2023o #5, 2022 #7, 2021s #9), template 2023s #11: properties of the definite integral from given
# values; here two adjacent intervals [1, 3] and [3, 6], and the asked integral of 3f + 2 has its limits reversed
# (published: f on [0, 2] and [5, 2] -> 2f - 1 on [0, 5]); options = the sign from the reversed limits x the constant 2
# integrated over the length 5 or left as 2
Q('f6q30', U5[1], 'medium',
  r"إذا كان: $\displaystyle\int_{1}^{3}f(x)\,dx=4$ ، $\displaystyle\int_{3}^{6}f(x)\,dx=-1$ ، فإنّ قيمة $\displaystyle\int_{6}^{1}\big(3f(x)+2\big)\,dx$ هي:",
  [O('-19', -19), O('19', 19), O('-11', -11), O('11', 11)],
  r"$\displaystyle\int_1^6f(x)\,dx=4+(-1)=3$ ، و $\displaystyle\int_1^6\big(3f(x)+2\big)\,dx=3(3)+2(6-1)=19$" "\n"
  r"عكس الحدّين يعكس الإشارة: $\displaystyle\int_6^1\big(3f(x)+2\big)\,dx=-19$",
  truth=integrate(3*fpw_6 + 2, (x, 6, 1)), tag='خصائص التكامل المحدود'),
# [r2] 2026r #10 / 2024 #7: cos^3 x sin^2 x with u = sin x; here cos^3 x sin^5 x (published: cos^3 sin^4, cos^3 sin^6,
# sin^3 cos^4); options = 1/6 and 1/8 matched to sin^6, sin^8 or swapped x the sign of the second term (cos^2 = 1 + sin^2 slip)
Q('f6q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cos^{3}x\,\sin^{5}x', cos(x)**3*sin(x)**5)),
  [A(r'\frac{1}{6}\sin^{6}x-\frac{1}{8}\sin^{8}x+C', sin(x)**6/6 - sin(x)**8/8), A(r'\frac{1}{8}\sin^{6}x-\frac{1}{6}\sin^{8}x+C', sin(x)**6/8 - sin(x)**8/6),
   A(r'\frac{1}{6}\sin^{6}x+\frac{1}{8}\sin^{8}x+C', sin(x)**6/6 + sin(x)**8/8), A(r'\frac{1}{8}\sin^{6}x+\frac{1}{6}\sin^{8}x+C', sin(x)**6/8 + sin(x)**8/6)],
  r"$\cos^3x=\cos^2x\cos x=(1-\sin^2x)\cos x$ ، و $u=\sin x \Rightarrow du=\cos x\,dx$" "\n"
  r"$\displaystyle\int(1-u^2)u^5\,du=\int(u^5-u^7)\,du=\frac{u^6}{6}-\frac{u^8}{8}+C=\frac16\sin^6x-\frac18\sin^8x+C$",
  truth=cos(x)**3*sin(x)**5, tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [k2] 2025s #9: a quantity from its rate -k e^(-kt)/(1 + e^(-kt))^2 and its initial value (drug concentration); here the
# water level of a river in summer, k = 0.3, H(0) = 4.5 (published: water in a tank, newspaper subscribers); options =
# the sign of the fraction (the integral of du/u^2 taken as +1/u, its constant then 4.5 - 1/2 = 4) x the constant
# (from H(0) = -1/2 + C, or the initial value taken as C)
IndexQ('f6q32', U5[2], 'hard',
  r"يُمثّل الاقتران $H(t)$ منسوب المياه (بالمتر) في أحد الأنهار بعد $t$ أسبوعًا من بداية فصل الصيف. إذا كان منسوب المياه في بداية فصل الصيف $4.5\ \text{m}$ ، وأخذ يتغيّر بمعدّل $H'(t)=\frac{-0.3\,e^{-0.3t}}{(1+e^{-0.3t})^{2}}$ ، فإنّ قاعدة الاقتران $H(t)$ هي:",
  [O(r'H(t)=\frac{-1}{1+e^{-0.3t}}+5', -1/(1 + exp(-R(3, 10)*t)) + 5, 'eq'), O(r'H(t)=\frac{1}{1+e^{-0.3t}}+4', 1/(1 + exp(-R(3, 10)*t)) + 4, 'eq'),
   O(r'H(t)=\frac{-1}{1+e^{-0.3t}}+4.5', -1/(1 + exp(-R(3, 10)*t)) + R(9, 2), 'eq'), O(r'H(t)=\frac{1}{1+e^{-0.3t}}+4.5', 1/(1 + exp(-R(3, 10)*t)) + R(9, 2), 'eq')],
  r"$u=1+e^{-0.3t} \Rightarrow du=-0.3e^{-0.3t}\,dt$ ، إذن $\displaystyle H(t)=\int\frac{du}{u^2}=-\frac1u+C=\frac{-1}{1+e^{-0.3t}}+C$" "\n"
  r"$H(0)=-\dfrac12+C=4.5 \Rightarrow C=5$",
  truth=lambda vals: only(vals, lambda H_: ode_t_ok(H_, rate32_6, 0, R(9, 2))), tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [f5] E (expected; 2025s essay Q2a-1: u = e^x, then partial fractions), template 2026r #7: here 4e^x/(e^(2x) + 2e^x - 3)
# -> 4/((u - 1)(u + 3)) only (published: 3e^x/(e^(2x) - e^x - 2)); options = the factors right or with the signs of their
# constants swapped ((u - 3)(u + 1), a factorisation of u^2 - 2u - 3) x which logarithm is positive
Q('f6q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4e^{x}}{e^{2x}+2e^{x}-3}', 4*exp(x)/(exp(2*x) + 2*exp(x) - 3))),
  [A(r'\ln\left|e^{x}-1\right|-\ln(e^{x}+3)+C', log(exp(x) - 1) - log(exp(x) + 3)), A(r'\ln(e^{x}+3)-\ln\left|e^{x}-1\right|+C', log(exp(x) + 3) - log(exp(x) - 1)),
   A(r'\ln\left|e^{x}-3\right|-\ln(e^{x}+1)+C', log(exp(x) - 3) - log(exp(x) + 1)), A(r'\ln(e^{x}+1)-\ln\left|e^{x}-3\right|+C', log(exp(x) + 1) - log(exp(x) - 3))],
  r"$u=e^x \Rightarrow du=e^x\,dx$: $\displaystyle\int\frac{4\,du}{u^2+2u-3}=\int\frac{4\,du}{(u-1)(u+3)}$" "\n"
  r"$\dfrac{4}{(u-1)(u+3)}=\dfrac{1}{u-1}-\dfrac{1}{u+3}$ ، إذن الناتج $\ln|e^x-1|-\ln(e^x+3)+C$",
  truth=4*exp(x)/(exp(2*x) + 2*exp(x) - 3), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h7] 2023s #11: the integral of x f'(x) from given values (by parts: [x f] minus the integral of f); here on [0, 4] with
# f(0) given as a decoy (published: [0, 1] twice, [0, 2], [0, 3]); options as the model: right, the boundary term [x f]
# only, f(4) - f(0) (the x forgotten: the integral of f' alone), f(4) - f(0) minus the given integral
Q('f6q34', U5[4], 'medium',
  r"إذا كان: $f(0)=2$ ، $f(4)=3$ ، $\displaystyle\int_{0}^{4}f(x)\,dx=7$ ، فإنّ قيمة $\displaystyle\int_{0}^{4}x\,f'(x)\,dx$ تساوي:",
  [O('5', 5), O('12', 12), O('1', 1), O('-6', -6)],
  r"بالأجزاء: $u=x$ ، $dv=f'(x)\,dx \Rightarrow du=dx$ ، $v=f(x)$" "\n"
  r"$\displaystyle\int_0^4x\,f'(x)\,dx=\big[x\,f(x)\big]_0^4-\int_0^4f(x)\,dx=\big(4\times3-0\big)-7=5$",
  truth=integrate(x*diff(f34s_6, x), (x, 0, 4)), tag='التكامل بالأجزاء: من قيم معطاة'),
# [a2] 2024s #8: the area under k/(x + 3) on [0, 9] equals ln 16 -> k (the rule printed on the figure only); first use, here
# k/(x + 8) on [0, 24] and ln 64 -> k(ln 32 - ln 8) = 2k ln 2 = 6 ln 2 (published: x + 1, x + 2, x + 4, x + 9; the option
# set of x + 5 on [0, 20] is u5e5q10's); options = k and its reciprocal x the lower-limit term k ln 8 subtracted or
# forgotten (k ln 32 = ln 64 -> 6/5)
Q('f6q35', U5[5], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كانت مساحة المنطقة المُظلَّلة تساوي $\ln 64$ وحدة مربعة، فإنّ قيمة الثابت $k$ هي:",
  [O('3', 3), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{6}{5}', R(6, 5)), O(r'\frac{5}{6}', R(5, 6))],
  r"$\displaystyle\int_0^{24}\frac{k}{x+8}\,dx=k\big[\ln(x+8)\big]_0^{24}=k(\ln32-\ln8)=k\ln4=2k\ln2$" "\n"
  r"$2k\ln2=\ln64=6\ln2 \Rightarrow k=3$",
  truth=simplify(solve(integrate(kp_6/(x + 8), (x, 0, 24)) - log(64), kp_6)[0]),
  figure=figure('f6q35', shaded(3/(x + 8), 0, 24, (-2.0, 27.5), (-0.05, 0.56), {0: '$0$', 24: '$24$'}, (8.5, 0.3, r'$f(x)=\frac{k}{x+8}$')), 3.8, 2.8),
  tag='المساحة: إيجاد ثابت'),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36: washers from a figure; use 1: two
# parabolas through the origin, 2x - x^2 above x^2 on [0, 1] (published: sqrt x and x, sqrt x and x^2, 2x and x^2, x + 1
# and (x - 1)^2, x and x^3, 3 - x^2 and x^2 + 1, 5 - x^2 and x + 3, x^2 and y = 1, 9 - x^2 and y = 5); options = pi times
# the integral of (f - g)^2, pi forgotten, the subtraction in the wrong order
Q('f6q36', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'2x-x^{2}', 2*x - x**2), (r'x^{2}', x**2)),
  [O(r'\frac{\pi}{3}', pi/3), O(r'\frac{2\pi}{15}', 2*pi/15), O(r'\frac{1}{3}', R(1, 3)), O(r'-\frac{\pi}{3}', -pi/3)],
  r"التقاطع: $2x-x^2=x^2 \Rightarrow 2x(1-x)=0$ ، أي عند $x=0$ و $x=1$ ، و $f\ge g$ بينهما" "\n"
  r"$V=\pi\displaystyle\int_0^1\left((2x-x^2)^2-(x^2)^2\right)dx=\pi\int_0^1(4x^2-4x^3)\,dx=\pi\left(\frac43-1\right)=\frac{\pi}{3}$",
  truth=(lambda r_: pi*integrate((2*x - x**2)**2 - x**4, (x, r_[0], r_[1])))(sorted(solve(Eq(2*x - x**2, x**2), x))),
  figure=figure('f6q36', bare_fill([(2*x - x**2, '#1f5fbf'), (x**2, '#d04a1a')], (2*x - x**2, x**2, 0, 1), (-0.45, 1.9), (-0.3, 1.6),
                                   [(1.62, 0.78, r'$f(x)$', '#1f5fbf'), (1.3, 1.4, r'$g(x)$', '#d04a1a')]), 3.6, 2.8),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [e2] 2024 #11: the general solution of dy/dx = 1/(xy) (variables separated); here 2x/y^3 (published: x/y^2, 1/(x y^2));
# options = the variables in place or exchanged (x^3 dx = 2y dy) x the y factor moved or ignored (y = the integral of 2x)
IndexQ('f6q37', U5[6], 'medium',
  F(r"الحلّ العامّ للمعادلة التفاضلية: $\dfrac{dy}{dx}=«0»\ ,\ y>0$ ، هو:", (r'\frac{2x}{y^{3}}', 2*x/y**3)),
  [O(r'y^{4}=4x^{2}+C', y**4 - 4*x**2 - Cc, 'rel'), O(r'x^{4}=4y^{2}+C', x**4 - 4*y**2 - Cc, 'rel'),
   O(r'y=x^{2}+C', y - x**2 - Cc, 'rel'), O(r'x=y^{2}+C', x - y**2 - Cc, 'rel')],
  r"$y^3\,dy=2x\,dx \Rightarrow \dfrac{y^4}{4}=x^2+C$ ، وبالضرب في $4$: $y^4=4x^2+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, 2*x/y**3)), tag='المعادلات التفاضلية: الحل العام'),
# ---------------- unit 6
# [VP] 2026 #39-40 (two items under one shared stem), form 1 (the model's own): A, B, C(alpha, ., .) given; item 1: D with
# AB = BD -> the position vector of D; options = the grid of u6e4q2: 2B - A, 2A - B (A taken as the midpoint of BD),
# B - A (the vector AB itself), -(2B - A)
Q('f6q38', U6[1], 'easy',
  r"إذا كانت $D$ نقطة في الفضاء بحيث $\overrightarrow{AB}=\overrightarrow{BD}$ ، فإنّ متجه الموقع للنقطة $D$ هو:",
  [vec_opt(-4, 1, 5), vec_opt(5, 7, -7), vec_opt(-3, -2, 4), vec_opt(4, -1, -5)],
  r"$\overrightarrow{AB}=\overrightarrow{BD} \Rightarrow B-A=D-B \Rightarrow D=2B-A$" "\n"
  r"$D=2\langle -1,\,3,\,1\rangle-\langle 2,\,5,\,-3\rangle=\langle -4,\,1,\,5\rangle$",
  truth=lambda: (lambda d_: T3(d_.subs(solve(list((B38_6 - A38_6) - (d_ - B38_6)), list(d_), dict=True)[0])))(Matrix(symbols('d1:4'))),
  tag='المتجهات: نقطة ومتجه موقع (نص مشترك)',
  lead=shared(r"إذا كانت: $A(2,\,5,\,-3)$ ، $B(-1,\,3,\,1)$ ، $C(\alpha,\,1,\,-1)$ ثلاث نقاط في الفضاء، حيث $\alpha$ ثابت", 38, 39)),
# [VP] 2026 #40, item 2: |AC| = sqrt 29 with alpha < 0 -> alpha; options = negative values (as n6q19): the right root, the
# (alpha + 2) sign slip, the root before adding 2 (alpha - 2 = -3 read as alpha), no square root taken (alpha - 2 = -9)
Q('f6q39', U6[1], 'medium',
  r"إذا كان: $|\overrightarrow{AC}|=\sqrt{29}$ ، فإنّ قيمة الثابت $\alpha$ ، حيث $\alpha<0$ ، هي:",
  [O('-1', -1), O('-5', -5), O('-3', -3), O('-7', -7)],
  r"$\overrightarrow{AC}=\langle \alpha-2,\ 1-5,\ -1+3\rangle=\langle \alpha-2,\,-4,\,2\rangle$ ، و $(\alpha-2)^2+16+4=29$" "\n"
  r"$(\alpha-2)^2=9 \Rightarrow \alpha-2=\pm3$ ، أي $\alpha=5$ أو $\alpha=-1$ ، وبما أنّ $\alpha<0$ فإنّ $\alpha=-1$",
  truth=lambda: [s_ for s_ in solve(((V(al_6, 1, -1) - A38_6).T*(V(al_6, 1, -1) - A38_6))[0] - 29, al_6) if s_ < 0][0],
  tag='المتجهات: المقدار وإيجاد ثابت (نص مشترك)'),
# [v1b] 2026r #13: one end and the midpoint -> the other end; first use, with the letters P, Q, M and a zero coordinate in
# M (published: N(-1, 3, 2) with A(4, -2, -3); A(-1, 4, -5) with N(3, 0, -2)); options = 2M - P, 2P - M (the end and the
# midpoint exchanged), the z-coordinate's sign slip (2(0) - (-4) taken as -4), P - 2M (the subtraction reversed)
Q('f6q40', U6[1], 'easy',
  r"إذا كانت النقطة $M(2,\,-1,\,0)$ منتصف القطعة المستقيمة $\overline{PQ}$ ، وكانت $P(5,\,3,\,-4)$ ، فإنّ إحداثيات النقطة $Q$ هي:",
  [pt_opt(-1, -5, 4), pt_opt(8, 7, -8), pt_opt(-1, -5, -4), pt_opt(1, 5, -4)],
  r"$M=\dfrac{P+Q}{2} \Rightarrow Q=2M-P$" "\n"
  r"$Q=\big(2(2)-5,\ 2(-1)-3,\ 2(0)-(-4)\big)=(-1,\,-5,\,4)$",
  truth=lambda: (lambda q_: T3(q_.subs(solve(list((V(5, 3, -4) + q_)/2 - V(2, -1, 0)), list(q_), dict=True)[0])))(Matrix(symbols('q1:4'))),
  tag='المتجهات: منتصف قطعة مستقيمة'),
# [v3d] 2025s #19: parallelogram, a point on a diagonal in a given ratio, a vector from a vertex = k(...) -> k; here the
# diagonal AC from the vertex where 2a and b start, AM:MC = 1:2, DM = k(a - b) -> k = 2/3 (the published take the
# diagonal between the other two vertices and get a negative k); options = k, -k (MD), 1/k, -1/k
Q('f6q41', U6[1], 'medium',
  r"في الشكل الآتي $ABCD$ متوازي أضلاع، فيه: $\overrightarrow{AB}=2\vec{\mathbf{a}}$ ، $\overrightarrow{AD}=\vec{\mathbf{b}}$. إذا كانت النقطة $M$ تقع على القطر $\overline{AC}$ بحيث $AM:MC=1:2$ ، وكان: $\overrightarrow{DM}=k(\vec{\mathbf{a}}-\vec{\mathbf{b}})$ ، فإنّ قيمة الثابت $k$ هي:",
  [O(r'\frac{2}{3}', R(2, 3)), O(r'-\frac{2}{3}', -R(2, 3)), O(r'\frac{3}{2}', R(3, 2)), O(r'-\frac{3}{2}', -R(3, 2))],
  r"$\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{BC}=2\vec{\mathbf{a}}+\vec{\mathbf{b}}$ ، و $\overrightarrow{AM}=\dfrac13\overrightarrow{AC}=\dfrac23\vec{\mathbf{a}}+\dfrac13\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{DM}=\overrightarrow{DA}+\overrightarrow{AM}=-\vec{\mathbf{b}}+\dfrac23\vec{\mathbf{a}}+\dfrac13\vec{\mathbf{b}}=\dfrac23\vec{\mathbf{a}}-\dfrac23\vec{\mathbf{b}}=\dfrac23(\vec{\mathbf{a}}-\vec{\mathbf{b}})$",
  truth=lambda: (lambda am_: solve(list((am_ - Matrix([0, 1])) - kq_6*Matrix([1, -1])), kq_6, dict=True)[0][kq_6])(R(1, 3)*(Matrix([2, 0]) + Matrix([0, 1]))),
  figure=figure('f6q41', poly_fig(PG41_6, [('B', 'C'), ('D', 'C'), ('A', 'C')],
                                  [('A', 'B', r'$2\vec{\mathbf{a}}$', (-0.1, -0.32)), ('A', 'D', r'$\vec{\mathbf{b}}$', (-0.4, 0.0))],
                                  {'A': (-0.22, -0.22), 'B': (0.06, -0.22), 'C': (0.08, 0.04), 'D': (-0.2, 0.06), 'M': (0.04, -0.28)},
                                  dashed=[('D', 'M')]), 3.6, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v9] 2024 #18 / 2026r #14: the vector of a given magnitude; use 2: opposite to v, given with i, j, k, |v| = 13 (published:
# |v| = 7, 9, 11); options = scaled (-2v) vs the unit vector (stopped early) x opposite vs same direction
Q('f6q42', U6[1], 'medium',
  r"المتجه الذي مقداره $26$ وحدة، وفي عكس اتجاه المتجه $\vec{\mathbf{v}}=12\hat{i}-4\hat{j}+3\hat{k}$ ، هو:",
  [ijk_opt(-24, 8, -6), ijk_opt(24, -8, 6), ijk_opt(-R(12, 13), R(4, 13), -R(3, 13)), ijk_opt(R(12, 13), -R(4, 13), R(3, 13))],
  r"$|\vec{\mathbf{v}}|=\sqrt{144+16+9}=\sqrt{169}=13$ ، والمطلوب $-26\cdot\dfrac{\vec{\mathbf{v}}}{13}=-2\vec{\mathbf{v}}$" "\n"
  r"$-2\left(12\hat{i}-4\hat{j}+3\hat{k}\right)=-24\hat{i}+8\hat{j}-6\hat{k}$",
  truth=T3(-26*V(12, -4, 3)/V(12, -4, 3).norm()), tag='متجه بمقدار معلوم في اتجاه معلوم'),
# [L5] 2023s #18: F the foot of the perpendicular from P to the line -> PF in terms of t (the first step of finding F);
# here a direction with a negative first component and P below the xy-plane; options = F - P, F + P, the constant part
# reversed (P - r0 + t d), P + t d (P used as the line's point)
Q('f6q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 1,\,-3,\,4\rangle+t\langle -1,\,2,\,3\rangle$ معادلة متجهة للمستقيم $l$ ، و $P(2,\,1,\,-2)$ نقطة غير واقعة عليه، وكانت النقطة $F$ مسقط العمود من النقطة $P$ على المستقيم $l$ ، فإنّ $\overrightarrow{PF}$ هو:",
  [O(r'\langle -1-t,\,-4+2t,\,6+3t\rangle', Tuple(-1 - t, -4 + 2*t, 6 + 3*t), 'vec'), O(r'\langle 3-t,\,-2+2t,\,2+3t\rangle', Tuple(3 - t, -2 + 2*t, 2 + 3*t), 'vec'),
   O(r'\langle 1-t,\,4+2t,\,-6+3t\rangle', Tuple(1 - t, 4 + 2*t, -6 + 3*t), 'vec'), O(r'\langle 2-t,\,1+2t,\,-2+3t\rangle', Tuple(2 - t, 1 + 2*t, -2 + 3*t), 'vec')],
  r"النقطة $F$ على المستقيم، فإحداثياتها $F(1-t,\ -3+2t,\ 4+3t)$" "\n"
  r"$\overrightarrow{PF}=F-P=\langle 1-t-2,\ -3+2t-1,\ 4+3t+2\rangle=\langle -1-t,\,-4+2t,\,6+3t\rangle$",
  truth=T3(V(1, -3, 4) + t*V(-1, 2, 3) - V(2, 1, -2)), tag='مسقط العمود من نقطة على مستقيم'),
# [D3] 2023s #19: u . c with u = AB built from two points; options = AB or BA x a sign slip in one product ((-3)(-2) taken
# as -6), as n6q25
Q('f6q44', U6[3], 'easy',
  r"إذا كانت: $A(1,\,4,\,-2)$ ، $B(3,\,1,\,-1)$ ، وكان: $\vec{\mathbf{u}}=\overrightarrow{AB}$ ، $\vec{\mathbf{c}}=\langle 4,\,-2,\,-5\rangle$ ، فإنّ $\vec{\mathbf{u}}\cdot\vec{\mathbf{c}}$ يساوي:",
  [O('9', 9), O('-9', -9), O('-3', -3), O('3', 3)],
  r"$\vec{\mathbf{u}}=\overrightarrow{AB}=\langle 3-1,\ 1-4,\ -1+2\rangle=\langle 2,\,-3,\,1\rangle$" "\n"
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{c}}=2(4)+(-3)(-2)+1(-5)=8+6-5=9$",
  truth=(V(3, 1, -1) - V(1, 4, -2)).dot(V(4, -2, -5)), tag='الضرب القياسي ومتجهات بين نقاط'),
# [D7] 2025 #20: the angle between two vectors from their magnitudes and their dot product; use 1: a positive dot product
# (an acute angle), cos = 1/2 once sqrt3 cancels; options in degrees (as n8q25): 60, 30 (the sqrt3 left uncancelled:
# divided by |u| only, cos = sqrt3/2), and the obtuse angles of the same table values (the cosine taken negative)
Q('f6q45', U6[3], 'medium',
  r"إذا كان: $|\vec{\mathbf{u}}|=4$ ، $|\vec{\mathbf{v}}|=\sqrt{3}$ ، $\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=2\sqrt{3}$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ هو:",
  [O(r'60^{\circ}', 60, sym=DEG6), O(r'30^{\circ}', 30, sym=DEG6), O(r'120^{\circ}', 120, sym=DEG6), O(r'150^{\circ}', 150, sym=DEG6)],
  r"$\cos\theta=\dfrac{2\sqrt3}{4\sqrt3}=\dfrac12 \Rightarrow \theta=60^{\circ}$",
  truth=acos(2*sqrt(3)/(4*sqrt(3)))*180/pi, tag='الزاوية بين متجهين'),
# ---------------- unit 7
# [G1] 2024s #21 / 2026r #21: repeated independent trials until the first success, P(X = k); use 2: a fair die with more
# faces (8 faces, a number greater than 6, p = 1/4) thrown until the event first, P(X = 3); options = q^2 p, q p (X = 2),
# q^3 p (X = 4), q^2 (p forgotten)
Q('f6q46', U7[1], 'easy',
  r"أُلقي حجر نرد منتظم ذو $8$ أوجه مرقّمة بالأعداد من $1$ إلى $8$ بشكل متكرّر حتى ظهور عدد أكبر من $6$ أوّل مرّة، فإنّ احتمال إلقائه $3$ مرّات بالضبط هو:",
  [O(r'\frac{9}{64}', R(9, 64)), O(r'\frac{3}{16}', R(3, 16)), O(r'\frac{27}{256}', R(27, 256)), O(r'\frac{9}{16}', R(9, 16))],
  r"العددان الأكبر من $6$ هما $7$ و $8$ ، إذن $p=\dfrac28=\dfrac14$ و $1-p=\dfrac34$" "\n"
  r"$P(X=3)=\left(\dfrac34\right)^2\cdot\dfrac14=\dfrac{9}{64}$",
  truth=geo(R(1, 4), 3), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B4] 2023 #23: Var(X) given -> p; use 4: p known to be above 1/2, so one value: B(300, p), Var = 63, p(1 - p) = 0.21
# (published: B(100, p), Var 16 -> both values); options = 0.7, 0.3 (the other root: the condition ignored), 0.21
# (Var/n taken as p: Var = np, the 1 - p forgotten), 0.79 (Var/n taken as 1 - p)
Q('f6q47', U7[1], 'medium',
  r"إذا كان: $X\sim B(300,\,p)$ ، حيث $p>0.5$ ، وكان التباين للمتغيّر العشوائي $X$ يساوي $63$ ، فإنّ قيمة $p$ هي:",
  [D('0.7'), D('0.3'), D('0.21'), D('0.79')],
  r"$\text{Var}(X)=np(1-p) \Rightarrow 300p(1-p)=63 \Rightarrow p(1-p)=0.21 \Rightarrow p^2-p+0.21=0$" "\n"
  r"$(p-0.3)(p-0.7)=0$ ، أي $p=0.3$ أو $p=0.7$ ، وبما أنّ $p>0.5$ فإنّ $p=0.7$",
  truth=lambda: [s_ for s_ in solve(300*p_6*(1 - p_6) - 63, p_6) if s_ > R(1, 2)][0], tag='توزيع ذي الحدين: التوقع والتباين'),
# [N2] 2023s #24 / 2024 #23 family: the empirical rule with the curve figure and the note; fifth use: P(X > mu + 2 sigma)
# as a percentage (nails made by a machine, mu = 50 mm, sigma = 0.5 mm, longer than 51 mm); options = neighbouring
# band sums: 2.5 % (2.35 + 0.15), 2.35 % (the tail beyond mu + 3 sigma forgotten), 5 % (both tails), 47.5 % (from the
# mean to mu + 2 sigma)
Q('f6q48', U7[2], 'easy',
  r"تُنتج آلةٌ مسامير تتوزّع أطوالها توزيعًا طبيعيًّا وسطه الحسابي $50\ \text{mm}$ وانحرافه المعياري $0.5\ \text{mm}$. النسبة المئوية للمسامير التي يزيد طولها على $51\ \text{mm}$ هي:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O(r'2.5\%', R(25, 10)), O(r'2.35\%', R(235, 100)), O(r'5\%', 5), O(r'47.5\%', R(475, 10))],
  r"$51=50+2(0.5)=\mu+2\sigma$ ، والنسبة فوقها من الشكل: $2.35\%+0.15\%=2.5\%$",
  truth=100*(R(1, 2) - emp(0, 2)), figure=figure('f6q48', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N1] 2025s #23: a probability above a value in a context given in words, with the table shared by items 49-50; sixth
# use: waiting times at a clinic, mu = 18 min, sigma = 5 min, P(X > 24) (z = 1.2); options = the grid of u7e6q7:
# 1 - P(Z < z), P(Z < z), P(Z < z) - 0.5, 0.5 + (1 - P(Z < z))
Q('f6q49', U7[2], 'medium',
  r"تتوزّع أزمنة انتظار المراجعين في إحدى العيادات توزيعًا طبيعيًّا وسطه الحسابي $18\ \text{min}$ وانحرافه المعياري $5\ \text{min}$. إذا اختير مراجع عشوائيًّا، فإنّ احتمال أن يزيد زمن انتظاره على $24\ \text{min}$ هو:",
  [D('0.1151'), D('0.8849'), D('0.3849'), D('0.6151')],
  r"$z=\dfrac{24-18}{5}=1.2$ ، و $P(X>24)=P(Z>1.2)=1-P(Z<1.2)=1-0.8849=0.1151$",
  truth=lambda: 1 - Ph(R(24 - 18, 5)), lead=ztable_note([49, 50], *ZS6), group=2, tag='التوزيع الطبيعي: حساب احتمال'),
# [N6] 2026 #49: P(-k/c < Z < k/c) given -> k; first use, c = 15 and P = 0.5762 (z = 0.8; published: c = 12, 5, 8, 20,
# 10); options = c z (right), c times the neighbouring entry 0.9, the probability looked up directly (closest entry
# 0.5753: z = 0.19), c/z (the equation inverted)
Q('f6q50', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P\left(-\dfrac{k}{15}<Z<\dfrac{k}{15}\right)=0.5762$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('12', 12), D('13.5'), D('2.85'), D('18.75')],
  r"$2P\left(Z<\dfrac{k}{15}\right)-1=0.5762 \Rightarrow P\left(Z<\dfrac{k}{15}\right)=0.7881$ ، ومن الجدول $\dfrac{k}{15}=0.8$ ، إذن $k=12$",
  truth=lambda: 15*zclosest((1 + R(5762, 10000))/2, ZS6), tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
]
