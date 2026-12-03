"""Full-year mock paper 14, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

P29_14 = [(0, 0), (2, 4), (4, 4), (6, 0), (7, -2), (10, -2)]       # item 29: 16 m above the t-axis, 7 m below
K14, L14 = V(1, -3, 2), V(5, 4, -2)                                 # items 38-39 (shared stem), M(-3, m, 6)
m14 = Symbol('m')
P41_14 = (6, -3, 0)                                                 # item 41: z = 0
P45_14, R45_14, D45_14 = V(3, -3, 6), V(4, -1, 3), V(2, 2, -1)      # item 45: P, the point of l, its direction


def in_set14(p_, s_):
    """item 41: s_ = (1, i) is the coordinate plane where coordinate i is zero, (2, i) the axis of coordinate i"""
    kind, i_ = s_
    if kind == 1:
        return p_[i_] == 0
    return all(p_[j_] == 0 for j_ in range(3) if j_ != i_)


B14 = [
# ---------------- unit 5
# [t2] 2023 #2: the integral of 1/sin^2(3x) + pi; here the cos form with +pi and the argument 5x (published: cos^2(x/2) - pi,
# sin^2(x/4) + pi, sin^2 2x + e, cos^2 4x - e; cos^2 3x would mirror the model, sin^2(x/3) is n1q1 in disguise); options =
# the grid of 2023 #2: tan vs -cot (the two basic integrals confused) x the constant integrated to pi x or left as pi
Q('f14q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\frac{1}{\cos^{2}5x}+\pi', 1/cos(5*x)**2 + pi)),
  [A(r'\frac{1}{5}\tan 5x+\pi x+C', tan(5*x)/5 + pi*x), A(r'\frac{1}{5}\tan 5x+\pi+C', tan(5*x)/5 + pi),
   A(r'-\frac{1}{5}\cot 5x+\pi x+C', -cot(5*x)/5 + pi*x), A(r'-\frac{1}{5}\cot 5x+\pi+C', -cot(5*x)/5 + pi)],
  r"$\dfrac{1}{\cos^2 5x}=\sec^2 5x$ ، و $\displaystyle\int\sec^2 5x\,dx=\frac15\tan5x$ ، و $\displaystyle\int\pi\,dx=\pi x$" "\n"
  r"الناتج: $\dfrac15\tan5x+\pi x+C$",
  truth=1/cos(5*x)**2 + pi, tag='تكامل الاقترانات المثلثية'),
# [b1] 2023 #4: the integral of |linear| on an interval where the inside keeps one sign (no split needed); here |4x - 1|
# on [-2, 0] (4x - 1 < 0 there, so |4x - 1| = 1 - 4x; published: |x - 5|, |2 - x|, |2x + 1|); options = +-k pairs: the
# absolute value dropped (the negative) x the 1/2 of 4x^2/2 forgotten ([x - 4x^2] gives 18)
Q('f14q27', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{-2}^{0}«0»\,dx$ هي:", (r'\left|4x-1\right|', Abs(4*x - 1))),
  [O('10', 10), O('-10', -10), O('18', 18), O('-18', -18)],
  r"على الفترة $[-2,\,0]$ يكون $4x-1<0$ ، إذن $|4x-1|=1-4x$" "\n"
  r"$\displaystyle\int_{-2}^{0}(1-4x)\,dx=\left[x-2x^2\right]_{-2}^{0}=0-(-2-8)=10$",
  truth=num(Integral(Abs(4*x - 1), (x, -2, 0))), tag='التكامل المحدود: القيمة المطلقة'),
# [m2] 2024 #6: displacement for v = 2cos(t/3) on [0, 2pi] (the interval ends at a special angle, sin 0 = 0 at the lower
# limit); use 1, here 4cos(t/5) on [0, 5pi/3] (t/5 = pi/3 at the end; published: 3cos(t/4), 3cos(t/6), 4cos(2t/3), and
# 5cos(t/2) in a distance item); options = sign (the integral of cos taken as -sin) x the special value (sin(pi/3) taken
# as 1/2)
Q('f14q28', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»$ ، حيث $v$ السرعة بالمتر لكل ثانية، و $t$ الزمن بالثواني. إنّ إزاحة الجُسيم بالأمتار في الفترة $\left[0,\,\frac{5\pi}{3}\right]$ هي:", (r'4\cos\frac{t}{5}', 4*cos(t/5))),
  [O(r'10\sqrt{3}', 10*sqrt(3)), O(r'-10\sqrt{3}', -10*sqrt(3)), O('10', 10), O('-10', -10)],
  r"الإزاحة: $\displaystyle\int_0^{\frac{5\pi}{3}}4\cos\frac t5\,dt=\left[20\sin\frac t5\right]_0^{\frac{5\pi}{3}}=20\sin\frac{\pi}{3}-20\sin0=20\times\frac{\sqrt3}{2}=10\sqrt3$",
  truth=ig(4*cos(t/5), (t, 0, 5*pi/3)), tag='الحركة: الإزاحة من السرعة'),
# [v3] 2025s #11: displacement from a v-t graph, answered as a signed number (start x = 0); use 2 (paper 19 has the
# direction form): a graph from rest that rises to 4 m/s, comes back through zero at t = 6 and ends at -2 m/s on [0, 10],
# 16 m above the t-axis and 7 m below, so the displacement is positive here (published: -6, -7); options = displacement vs
# distance x sign
Q('f14q29', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة $[0,\,10]$ ، إذا بدأ الجسم الحركة من $x=0$ عندما $t=0$ ، فإنّ إزاحة الجسم في الفترة الزمنية المعطاة هي:",
  [O('9', 9, units='m'), O('-9', -9, units='m'), O('23', 23, units='m'), O('-23', -23, units='m')],
  r"المساحة فوق محور $t$ (من $0$ إلى $6$): شبه منحرف قاعدتاه $6$ و $2$ وارتفاعه $4$: $\frac12(6+2)(4)=16$" "\n"
  r"المساحة تحت المحور (من $6$ إلى $10$): شبه منحرف قاعدتاه $4$ و $3$ وارتفاعه $2$: $\frac12(4+3)(2)=7$" "\n"
  r"الإزاحة: $16-7=9\ \text{m}$",
  truth=pw_integral(P29_14, 0, 10), figure=figure('f14q29', vt5(P29_14, 10, -2, 4), 4.2, 3.0), tag='الحركة من منحنى السرعة–الزمن'),
# [o2] E (old curriculum: 2022 #13 difference of cubes, 2021 #4, 2022s #7, 2022 #4), template 2026 #31: factor and cancel
# before integrating; here the difference of squares with a coefficient: (4x^2 - 25)/(2x + 5) = 2x - 5 (published: the
# cubes (x^3 + 27)/(x + 3), (x^3 - 8)/(x - 2)); options = the quotient right or with the sign slip 2x + 5 x the power
# rule right (x^2) or with the division by the new power forgotten (2x^2)
Q('f14q30', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4x^{2}-25}{2x+5}', (4*x**2 - 25)/(2*x + 5))),
  [A(r'x^{2}-5x+C', x**2 - 5*x), A(r'x^{2}+5x+C', x**2 + 5*x), A(r'2x^{2}-5x+C', 2*x**2 - 5*x), A(r'2x^{2}+5x+C', 2*x**2 + 5*x)],
  r"$4x^2-25=(2x-5)(2x+5)$ ، إذن $\dfrac{4x^2-25}{2x+5}=2x-5$ (حيث $x\neq-\frac52$)" "\n"
  r"$\displaystyle\int(2x-5)\,dx=x^2-5x+C$",
  truth=(4*x**2 - 25)/(2*x + 5), tag='التكامل بعد التبسيط'),
# [r2] 2026r #10 / 2024 #7: cos^3 x sin^2 x with u = sin x; here the odd power on the sine: sin^3 x cos^7 x with u = cos x
# (sin^3 cos^2, sin^3 cos^5, sin^3 cos^6 would mirror the model, f6q31 and u5e15q6; sin^3 cos^4 is u5e6q7); options =
# 2x2 grid: the minus of du = -sin x dx kept or forgotten x sin^2 = 1 - cos^2 right or slipped to 1 + cos^2
Q('f14q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sin^{3}x\,\cos^{7}x', sin(x)**3*cos(x)**7)),
  [A(r'\frac{1}{10}\cos^{10}x-\frac{1}{8}\cos^{8}x+C', cos(x)**10/10 - cos(x)**8/8),
   A(r'\frac{1}{8}\cos^{8}x-\frac{1}{10}\cos^{10}x+C', cos(x)**8/8 - cos(x)**10/10),
   A(r'-\frac{1}{10}\cos^{10}x-\frac{1}{8}\cos^{8}x+C', -cos(x)**10/10 - cos(x)**8/8),
   A(r'\frac{1}{10}\cos^{10}x+\frac{1}{8}\cos^{8}x+C', cos(x)**10/10 + cos(x)**8/8)],
  r"$\sin^3x\cos^7x=(1-\cos^2x)\cos^7x\sin x$ ، و $u=\cos x \Rightarrow du=-\sin x\,dx$" "\n"
  r"$\displaystyle-\int(1-u^2)u^7\,du=-\frac{u^8}{8}+\frac{u^{10}}{10}+C=\frac{1}{10}\cos^{10}x-\frac18\cos^8x+C$",
  truth=sin(x)**3*cos(x)**7, tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [r4] 2023s #8: sin^2 x sin 2x (sin 2x = 2 sin x cos x, then a substitution); here cos^5 x sin 2x = 2 cos^6 x sin x with
# u = cos x (published: sin^3, sin^4, cos^2, cos^3; cos^4 would mirror u5e11q6); options = the grid of u5e9q7: sign
# (du = -sin x dx forgotten) x the 2 of sin 2x kept or forgotten
Q('f14q32', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cos^{5}x\sin 2x', cos(x)**5*sin(2*x))),
  [A(r'-\frac{2}{7}\cos^{7}x+C', -R(2, 7)*cos(x)**7), A(r'\frac{2}{7}\cos^{7}x+C', R(2, 7)*cos(x)**7),
   A(r'-\frac{1}{7}\cos^{7}x+C', -R(1, 7)*cos(x)**7), A(r'\frac{1}{7}\cos^{7}x+C', R(1, 7)*cos(x)**7)],
  r"$\cos^5x\sin2x=\cos^5x\,(2\sin x\cos x)=2\cos^6x\sin x$ ، و $u=\cos x \Rightarrow du=-\sin x\,dx$" "\n"
  r"$\displaystyle-2\int u^6\,du=-\frac{2u^7}{7}+C=-\frac27\cos^7x+C$",
  truth=cos(x)**5*sin(2*x), tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [f3] 2025 #10: 1/(x^2 (x - 1)), a repeated linear factor; use 1: x^2 (x - c), here x^2 (x + 3) with a linear numerator:
# (4x + 3)/(x^2 (x + 3)) = 1/x + 1/x^2 - 1/(x + 3) (published x^2 (x - c) forms: (x + 2)/(x^2 (x - 2)), 1/(x^2 (x + 1)),
# 9/(x^2 (x - 3)), 2/(x^2 (x + 2)); the positive log is ln|x| here, not ln|x - c|); options = which log carries the minus
# x sign of the 1/x term (the integral of 1/x^2 taken as +1/x)
Q('f14q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4x+3}{x^{2}(x+3)}', (4*x + 3)/(x**2*(x + 3)))),
  [A(r'\ln\left|x\right|-\ln\left|x+3\right|-\frac{1}{x}+C', log(x) - log(x + 3) - 1/x),
   A(r'\ln\left|x\right|-\ln\left|x+3\right|+\frac{1}{x}+C', log(x) - log(x + 3) + 1/x),
   A(r'\ln\left|x+3\right|-\ln\left|x\right|-\frac{1}{x}+C', log(x + 3) - log(x) - 1/x),
   A(r'\ln\left|x+3\right|-\ln\left|x\right|+\frac{1}{x}+C', log(x + 3) - log(x) + 1/x)],
  r"$\dfrac{4x+3}{x^2(x+3)}=\dfrac Ax+\dfrac B{x^2}+\dfrac D{x+3} \Rightarrow 4x+3=Ax(x+3)+B(x+3)+Dx^2$" "\n"
  r"عند $x=0$: $3=3B \Rightarrow B=1$ ، وعند $x=-3$: $-9=9D \Rightarrow D=-1$ ، ومعامل $x^2$: $0=A+D \Rightarrow A=1$" "\n"
  r"$\displaystyle\int\left(\frac1x+\frac1{x^2}-\frac1{x+3}\right)dx=\ln|x|-\frac1x-\ln|x+3|+C$",
  truth=(4*x + 3)/(x**2*(x + 3)), tag='التكامل بالكسور الجزئية: عامل مكرر'),
# [h1] 2026 #34: sec^2(sqrt x) by the substitution u = sqrt x, then parts; use 2: an exponential of sqrt x (published:
# e^(sqrt x), e^(-sqrt x), e^(-2 sqrt x)), here e^(sqrt(x)/2): dx = 2u du, then parts on 2u e^(u/2) (v = 2e^(u/2));
# options = 2x2 grid: dx = 2u du used or slipped to u du (the halves 2 sqrt x e^(...) and 4e^(...)) x the sign of the second term
Q('f14q34', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'e^{\frac{\sqrt{x}}{2}}', exp(sqrt(x)/2))),
  [A(r'4\sqrt{x}\,e^{\frac{\sqrt{x}}{2}}-8e^{\frac{\sqrt{x}}{2}}+C', 4*sqrt(x)*exp(sqrt(x)/2) - 8*exp(sqrt(x)/2)),
   A(r'4\sqrt{x}\,e^{\frac{\sqrt{x}}{2}}+8e^{\frac{\sqrt{x}}{2}}+C', 4*sqrt(x)*exp(sqrt(x)/2) + 8*exp(sqrt(x)/2)),
   A(r'2\sqrt{x}\,e^{\frac{\sqrt{x}}{2}}-4e^{\frac{\sqrt{x}}{2}}+C', 2*sqrt(x)*exp(sqrt(x)/2) - 4*exp(sqrt(x)/2)),
   A(r'2\sqrt{x}\,e^{\frac{\sqrt{x}}{2}}+4e^{\frac{\sqrt{x}}{2}}+C', 2*sqrt(x)*exp(sqrt(x)/2) + 4*exp(sqrt(x)/2))],
  r"$u=\sqrt x \Rightarrow x=u^2$ ، $dx=2u\,du$: $\displaystyle\int e^{\frac{\sqrt x}{2}}dx=\int2u\,e^{\frac u2}\,du$" "\n"
  r"بالأجزاء ($2u$ للاشتقاق، و $dv=e^{\frac u2}du \Rightarrow v=2e^{\frac u2}$): $\displaystyle4u\,e^{\frac u2}-\int4e^{\frac u2}du=4u\,e^{\frac u2}-8e^{\frac u2}+C$" "\n"
  r"الناتج: $4\sqrt x\,e^{\frac{\sqrt x}{2}}-8e^{\frac{\sqrt x}{2}}+C$",
  truth=exp(sqrt(x)/2), tag='التكامل بالتعويض ثم بالأجزاء'),
# [a6] 2026 #36: volume of sqrt(ln x) up to x = e^2, the lower limit 1 (ln x = 0) not printed, one round of parts; use 3:
# sqrt((x + 1) ln x) up to x = e, the lower limit 1 from (x + 1) ln x = 0 (x + 1 > 0); u = ln x, dv = (x + 1) dx
# (published: ln x, x ln x, x^2 ln x, x ln x - 2x, ln x / x, x sin x, (x - 1)e^x, x - 1/x, e^(2x) - 1); options = list of
# results of nameable slips: the value at the lower limit (-5/4) added instead of subtracted, taken as 0 (because
# ln 1 = 0), v = x^2 + x (the 1/2 of x^2/2 forgotten)
Q('f14q35', U5[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=e$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{(x+1)\ln x}', sqrt((x + 1)*log(x)))),
  [O(r'\frac{\pi(e^{2}+5)}{4}', pi*(E**2 + 5)/4), O(r'\frac{\pi(e^{2}-5)}{4}', pi*(E**2 - 5)/4),
   O(r'\frac{\pi e^{2}}{4}', pi*E**2/4), O(r'\frac{\pi(e^{2}+3)}{2}', pi*(E**2 + 3)/2)],
  r"الحدّ السفلي من $(x+1)\ln x=0 \Rightarrow x=1$ ، و $V=\pi\displaystyle\int_1^e(x+1)\ln x\,dx$" "\n"
  r"بالأجزاء: $u=\ln x$ ، $dv=(x+1)\,dx \Rightarrow v=\frac{x^2}{2}+x$: $\displaystyle\int(x+1)\ln x\,dx=\left(\frac{x^2}{2}+x\right)\ln x-\frac{x^2}{4}-x$" "\n"
  r"عند $x=e$: $\frac{e^2}{2}+e-\frac{e^2}{4}-e=\frac{e^2}{4}$ ، وعند $x=1$: $0-\frac14-1=-\frac54$ ، إذن $V=\pi\left(\dfrac{e^2}{4}+\dfrac54\right)=\dfrac{\pi(e^2+5)}{4}$",
  truth=pi*ig((x + 1)*log(x), (x, [s_ for s_ in solve((x + 1)*log(x), x) if s_ > 0][0], E)),
  figure=figure('f14q35', vol_fig(sqrt((x + 1)*log(x)), 1, E, 3.3, (-0.45, 3.75), (-0.35, 2.75), r'$x=e$', (2.95, 1.3)), 3.6, 2.8),
  tag='الحجوم الدورانية من الشكل'),
# [a7] E (expected; essays 2023 Q2b, 2024 Q2b, 2024s Q2b), template 2025 #3: the area between a parabola and a line read
# from a figure without numbers; use 3: a steep upward parabola and a rising line through the origin, 3x^2 and 6x (meeting at
# x = 0, 2; published: x^2 - 4 & 2 - x, 2 - x^2 & x, 6x - x^2 & 5, 2x^2 - 4x & 2x; f12q35: 2x^2 - 6x + 4 & 2x + 4, f13q36: x^2 - 2x & 8;
# the first version, x^2/2 & x + 4, was exactly half of f13q36's region); options = curves in the wrong order (-4), the parabola not
# subtracted (the area under the line: 12), a wrong intersection from a sign slip in 3x^2 - 6x = 0 (x = -2, 0: 20)
Q('f14q36', U5[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'3x^{2}', 3*x**2), (r'6x', 6*x)),
  [O('4', 4), O('-4', -4), O('12', 12), O('20', 20)],
  r"التقاطع: $3x^2=6x \Rightarrow 3x(x-2)=0$ ، أي $x=0$ و $x=2$ ، والمستقيم فوق المنحنى بينهما" "\n"
  r"$\displaystyle\int_{0}^{2}\left(6x-3x^2\right)dx=\left[3x^2-x^3\right]_{0}^{2}=(12-8)-0=4$",
  truth=(lambda r_: Abs(ig(6*x - 3*x**2, (x, r_[0], r_[1]))))(sorted(solve(Eq(3*x**2, 6*x), x))),
  figure=figure('f14q36', bare_fill([(3*x**2, '#1f5fbf'), (6*x, '#d04a1a')], (6*x, 3*x**2, 0, 2), (-1.4, 3.0), (-1.6, 14.5),
                                    [(-1.05, 5.2, r'$f(x)$', '#1f5fbf'), (0.55, 8.2, r'$g(x)$', '#d04a1a')]), 3.8, 3.4),
  tag='المساحة بين منحنيين'),
# [e2] 2024 #11: the general solution of dy/dx = 1/(xy) (variables separated); here 1/(x^2 y) (a negative power of x: the
# integral of x^-2 is -1/x; published: 2x/y^3, 1/(x y^2), x/y^2); options = the grid of 2024 #11: the variables in place
# or exchanged (x dx = y^-2 dy) x the y factor moved or ignored (y = the integral of x^-2)
IndexQ('f14q37', U5[6], 'medium',
  F(r"الحلّ العامّ للمعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ ، هو:", (r'\frac{1}{x^{2}y}', 1/(x**2*y))),
  [O(r'y^{2}=-\frac{2}{x}+C', y**2 + 2/x - Cc, 'rel'), O(r'x^{2}=-\frac{2}{y}+C', x**2 + 2/y - Cc, 'rel'),
   O(r'y=-\frac{1}{x}+C', y + 1/x - Cc, 'rel'), O(r'x=-\frac{1}{y}+C', x + 1/y - Cc, 'rel')],
  r"نفصل المتغيّرات: $y\,dy=\dfrac{1}{x^2}\,dx=x^{-2}\,dx$" "\n"
  r"$\dfrac{y^2}{2}=-\dfrac1x+C_1 \Rightarrow y^2=-\dfrac2x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, 1/(x**2*y))), tag='المعادلات التفاضلية: الحل العام'),
# ---------------- unit 6
# [VP] 2026 #39-40 (two items under one shared stem), form 4 of this set: K, L given and M(., m, .) -> the unit vector in
# the direction of KL (as 2025 #14) ; m when K, L, M are collinear (as 2026 #42 / 2024 #20). Item 1: options = the grid of
# 2025 #14: normalised or not x KL or LK (|KL| = 9)
Q('f14q38', U6[1], 'easy',
  r"متجه الوحدة في اتجاه $\overrightarrow{KL}$ هو:",
  [vec_opt(R(4, 9), R(7, 9), -R(4, 9)), vec_opt(-R(4, 9), -R(7, 9), R(4, 9)), vec_opt(4, 7, -4), vec_opt(-4, -7, 4)],
  r"$\overrightarrow{KL}=\langle 5-1,\ 4+3,\ -2-2\rangle=\langle 4,\,7,\,-4\rangle$ ، و $|\overrightarrow{KL}|=\sqrt{16+49+16}=9$" "\n"
  r"متجه الوحدة: $\dfrac19\langle 4,\,7,\,-4\rangle=\left\langle \dfrac49,\,\dfrac79,\,-\dfrac49\right\rangle$",
  truth=T3((L14 - K14)/(L14 - K14).norm()), tag='متجه الوحدة (نص مشترك)',
  lead=shared(r"إذا كانت: $K(1,\,-3,\,2),\ L(5,\,4,\,-2),\ M(-3,\,m,\,6)$ ثلاث نقاط في الفضاء", 38, 39)),
# [VP] 2026 #39-40, form 4, item 2: K, L, M collinear -> m (KM = -KL, M on the other side of K); options = list of values
# from nameable slips: the right m, m - (-3) written as m - 3 (-4), K not added back (the component of KM itself: -7),
# the sign of the ratio lost (k = 1: 4)
Q('f14q39', U6[1], 'medium',
  r"إذا كانت النقاط $K,\ L,\ M$ تقع على استقامة واحدة، فإنّ قيمة $m$ هي:",
  [O('-10', -10), O('-4', -4), O('-7', -7), O('4', 4)],
  r"$\overrightarrow{KL}=\langle 4,\,7,\,-4\rangle$ ، $\overrightarrow{KM}=\langle -4,\,m+3,\,4\rangle$ ، و $\overrightarrow{KM}=k\,\overrightarrow{KL}$: من المركبة الأولى $-4=4k \Rightarrow k=-1$ (ومن الثالثة $4=-4k$ ✔)" "\n"
  r"$m+3=7k=-7 \Rightarrow m=-10$",
  truth=lambda: solve(list((V(-3, m14, 6) - K14).cross(L14 - K14)), m14, dict=True)[0][m14],
  tag='النقاط على استقامة واحدة'),
# [v5] 2026r #17: the displacement from A to B in context; use 1 (a short context; published: a submarine, a drone): a
# balloon moving from A(-3, 4, 7) to B(2, -6, 10); options = the order (B - A or A - B) x the double-negative slip of
# that order (2 - (-3) read as 2 - 3 in B - A, 4 - (-6) read as 4 - 6 in A - B)
Q('f14q40', U6[1], 'easy',
  r"تحرّك منطاد في خطّ مستقيم من النقطة $A(-3,\,4,\,7)$ إلى النقطة $B(2,\,-6,\,10)$ ، فإنّ متجه إزاحته هو:",
  [vec_opt(5, -10, 3), vec_opt(-5, 10, -3), vec_opt(-1, -10, 3), vec_opt(-5, -2, -3)],
  r"متجه الإزاحة من $A$ إلى $B$: $\overrightarrow{AB}=B-A=\langle 2-(-3),\ -6-4,\ 10-7\rangle=\langle 5,\,-10,\,3\rangle$",
  truth=T3(V(2, -6, 10) - V(-3, 4, 7)), tag='المتجهات: متجه الإزاحة'),
# [v12] 2023s #14: a point with one zero coordinate lies in a coordinate plane; here z = 0, so the plane xy (published: the
# planes yz and xz, in both forms); options = two planes x two axes as n8q21: the xy plane, the z axis (the axis of the
# zero coordinate: the trap), the yz plane, the x axis
IndexQ('f14q41', U6[1], 'easy',
  r"عند تعيين النقطة $P(6,\,-3,\,0)$ في نظام الإحداثيات ثلاثي الأبعاد، فإنّها تقع على:",
  [T(r'المستوى $xy$', Tuple(1, 2)), T(r'المحور $z$', Tuple(2, 2)), T(r'المستوى $yz$', Tuple(1, 0)), T(r'المحور $x$', Tuple(2, 0))],
  r"الإحداثي الصفري للنقطة هو $z$ ، والنقاط التي فيها $z=0$ تقع في المستوى $xy$" "\n"
  r"ولا تقع على أيّ محور، لأن نقطة المحور فيها إحداثيان صفريان (نقاط المحور $z$ مثلًا على الصورة $(0,\,0,\,c)$).",
  truth=lambda vals: only(vals, lambda s_: in_set14(P41_14, s_)), tag='نقطة في مستوى إحداثي'),
# [v14a] 2026 #41: cuboid in the ministry's drawing, vertex B given; use 3: the length of a diagonal, here a face diagonal
# |DE| on the face y = 0 (f4q41 is the space diagonal |FD|); options = one vertex misread each time (D read as C: |CE|,
# E read as G: |DG|, D read as O: |OE|)
Q('f14q42', U6[1], 'medium',
  r"في متوازي المستطيلات الآتي، إذا كانت إحداثيات الرأس $B$ هي: $(3,\,5,\,4)$ ، فإنّ طول $\overline{DE}$ بالوحدات هو:",
  [O('5', 5), O(r'5\sqrt{2}', 5*sqrt(2)), O(r'\sqrt{41}', sqrt(41)), O('3', 3)],
  r"من الشكل: $D(0,\,0,\,4)$ (على المحور $z$) ، و $E(3,\,0,\,0)$ (على المحور $x$)" "\n"
  r"$\overrightarrow{DE}=\langle 3,\,0,\,-4\rangle$ ، و $|\overrightarrow{DE}|=\sqrt{9+0+16}=5$",
  truth=(V(3, 0, 0) - V(0, 0, 4)).norm(), figure=figure('f14q42', iso_box(3, 5, 4), 3.6, 3.2), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [L1] 2026 #38 / 2024s #18: a line parallel to v through a position vector with a missing component, each option naming
# its own line (r, m, n, p) as the model; use 3: the missing k (published: 6i - j, -5i + 3j), here 2i - 7j and
# v = -3i + 5j + 2k; options = point and direction swapped x the missing component put in the wrong slot (<0, 2, -7>)
Q('f14q43', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المتجه: $\vec{\mathbf{v}}=-3\hat{i}+5\hat{j}+2\hat{k}$ ، ويمرّ بالنقطة $A$ التي متجه موقعها: $2\hat{i}-7\hat{j}$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [named_line('n', (2, -7, 0), (-3, 5, 2)), named_line('p', (-3, 5, 2), (2, -7, 0)),
   named_line('r', (0, 2, -7), (-3, 5, 2)), named_line('m', (-3, 5, 2), (0, 2, -7))],
  r"متجه موقع النقطة: $2\hat{i}-7\hat{j}=\langle 2,\,-7,\,0\rangle$ (المركبة $\hat{k}$ غائبة فهي صفر)، ومتجه الاتجاه $\langle -3,\,5,\,2\rangle$" "\n"
  r"المعادلة: $\vec{\mathbf{n}}=\langle 2,\,-7,\,0\rangle+t\langle -3,\,5,\,2\rangle$",
  truth=Tuple(Tuple(2, -7, 0), Tuple(-3, 5, 2)), tag='معادلة المستقيم في الفضاء'),
# [D2] 2023s #20 (its wording: the figure that best shows u, v when u . v has a given sign); use 2: u . v < 0, the obtuse
# angle 145 in panel (2) among 55, 90 and 35 (paper 1: 150 in panel (3)); options = the four panels
IndexQ('f14q44', U6[3], 'easy',
  r"إذا كان: $\vec{\mathbf{u}},\ \vec{\mathbf{v}}$ متجهين غير صفريين، وكان $\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}<0$ ، فإنّ الشكل الأنسب للتعبير عن المتجهين $\vec{\mathbf{u}},\ \vec{\mathbf{v}}$ هندسيًّا من الأشكال الآتية، هو:",
  [T('الشكل (2)', 145*pi/180), T('الشكل (1)', 55*pi/180), T('الشكل (3)', pi/2), T('الشكل (4)', 35*pi/180)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=|\vec{\mathbf{u}}||\vec{\mathbf{v}}|\cos\theta$ ، فإشارته إشارة $\cos\theta$: سالبة للزاوية المنفرجة فقط." "\n"
  r"في الشكل (2) الزاوية $145^\circ$ منفرجة، أمّا $55^\circ$ و $35^\circ$ فجيب تمامهما موجب، و $90^\circ$ تعطي صفرًا.",
  truth=lambda vals: only(vals, lambda th: bool(cos(th) < 0)),
  figure=figure('f14q44', sign_panels([55, 145, 90, 35]), 4.4, 3.0), tag='إشارة الضرب القياسي من الشكل'),
# [D11] E (expected: the foot of the perpendicular from a point to a line, essays 2023-2025), template 2026r #20 (P not on
# l and F the foot of the perpendicular) with the general point handed over as in 2023s #18; here the foot F itself
# (t = -1 from PF . d = 9t + 9 = 0; paper 1 asks t); options = F at the t of each slip: the right t, its sign slipped
# (t = 1), the t-terms not multiplied by the direction components (3t + 9 = 0, t = -3), both (t = 3)
Q('f14q45', U6[3], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 4,\,-1,\,3\rangle+t\langle 2,\,2,\,-1\rangle$ معادلة متجهة للمستقيم $l$ ، وكانت النقطة $F(4+2t,\ -1+2t,\ 3-t)$ مسقط العمود من النقطة $P(3,\,-3,\,6)$ على المستقيم $l$ ، فإنّ إحداثيات النقطة $F$ هي:",
  [pt_opt(2, -3, 4), pt_opt(6, 1, 2), pt_opt(-2, -7, 6), pt_opt(10, 5, 0)],
  r"$\overrightarrow{PF}=\langle 1+2t,\ 2+2t,\ -3-t\rangle$ ، وهو عمودي على متجه الاتجاه $\langle 2,\,2,\,-1\rangle$:" "\n"
  r"$2(1+2t)+2(2+2t)-(-3-t)=0 \Rightarrow 9t+9=0 \Rightarrow t=-1$" "\n"
  r"$F=(4-2,\ -1-2,\ 3+1)=(2,\,-3,\,4)$",
  truth=lambda: (lambda t0: T3(R45_14 + t0*D45_14))(solve((R45_14 + t*D45_14 - P45_14).dot(D45_14), t)[0]),
  tag='مسقط العمود من نقطة على مستقيم'),
# ---------------- unit 7
# [G3] 2023s #23: E(X) of a geometric variable; here in a short context (an angler casts until the first fish, p = 1/5 read
# from the context; published: parking spaces p = 1/4, Geo(0.125)); options = 1/p, p, q/p, 1/q
Q('f14q46', U7[1], 'easy',
  r"يرمي صيّاد صنّارته في بحيرة مرّة تلو الأخرى حتى يصطاد أوّل سمكة. إذا كان احتمال أن يصطاد سمكة في الرمية الواحدة $\frac{1}{5}$ ، ودلّ المتغيّر العشوائي $X$ على عدد الرميات حتى يصطاد أوّل سمكة، فإنّ توقّع المتغيّر العشوائي $X$ هو:",
  [O('5', 5), O(r'\frac{1}{5}', R(1, 5)), O('4', 4), O(r'\frac{5}{4}', R(5, 4))],
  r"$X\sim Geo\left(\frac15\right)$ ، لأن $X$ رقم المحاولة التي يحدث فيها أوّل نجاح" "\n" r"$E(X)=\dfrac1p=\dfrac{1}{\frac15}=5$",
  truth=1/R(1, 5), tag='التوزيع الهندسي: التوقع والاحتمال'),
# [B3] 2023 #22: at least n - 1 successes in n trials, the options written as expressions; here an online shop whose
# orders arrive on time with probability 7/8, 8 orders (n(1 - p) = 1, so the binomial coefficient 8 cancels the 1/8;
# published: n = 3, 4, 5, 6, 10); options = the right sum, X = n only, one ordering of the n - 1 successes, the second
# term written with (1 - p)^n
Q('f14q47', U7[1], 'medium',
  r"إذا كان احتمال أن يصل الطلب الذي يُرسله متجر إلكتروني إلى الزبون في موعده يساوي $\dfrac{7}{8}$ ، وأرسل المتجر $8$ طلبات مستقلّة، فإنّ احتمال أن يصل $7$ منها على الأقل في موعدها هو:",
  [O(r'\left(\frac{7}{8}\right)^{7}+\left(\frac{7}{8}\right)^{8}', R(7, 8)**7 + R(7, 8)**8), O(r'\left(\frac{7}{8}\right)^{8}', R(7, 8)**8),
   O(r'\left(\frac{7}{8}\right)^{7}\cdot\frac{1}{8}', R(7, 8)**7*R(1, 8)), O(r'\left(\frac{7}{8}\right)^{7}+\left(\frac{1}{8}\right)^{8}', R(7, 8)**7 + R(1, 8)**8)],
  r"$X\sim B\left(8,\,\frac78\right)$: $P(X\ge7)=P(X=7)+P(X=8)$" "\n"
  r"$P(X=7)=\binom87\left(\frac78\right)^7\left(\frac18\right)^1=8\times\frac18\left(\frac78\right)^7=\left(\frac78\right)^7$ ، و $P(X=8)=\left(\frac78\right)^8$",
  truth=binom(8, R(7, 8), 7) + binom(8, R(7, 8), 8), tag='توزيع ذي الحدين: احتمال «على الأقل»'),
# [B4] 2024s #22: Var(X) of a given binomial (form 1); here X ~ B(48, 0.25) (Var = 9 = 3^2, so the standard deviation is a
# clean decoy; paper 4: B(36, 0.2)); options = npq, np, nq, sqrt(npq)
Q('f14q48', U7[1], 'medium',
  r"إذا كان: $X\sim B(48,\,0.25)$ ، فإنّ التباين للمتغيّر العشوائي $X$ هو:",
  [D('9'), D('12'), D('36'), D('3')],
  r"$\text{Var}(X)=np(1-p)=48\times0.25\times0.75=12\times0.75=9$",
  truth=48*R(1, 4)*R(3, 4), tag='توزيع ذي الحدين: التوقع والتباين'),
# [N2] 2023 #24 family (2025s #25): the empirical rule with the curve figure and the note; use 3 (form 3): sigma from the
# interval that holds 68 % (long-jump distances in a competition, 6.2 m to 6.8 m around 6.5 m; paper 9 has the 95 %
# interval of corn cobs; newborns, watermelons, oranges and apples are used in other normal items); options = the
# half-width read as 1, 2 or 3 sigma (the 68 %, 95 %, 99.7 % bands confused) and the whole width taken as sigma
Q('f14q49', U7[2], 'easy',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(6.5,\,\sigma^2)$ على المسافات (بالمتر) التي يقفزها المتسابقون في إحدى مسابقات الوثب الطويل. إذا كانت $68\%$ من هذه المسافات تتراوح بين $6.2\ \text{m}$ و $6.8\ \text{m}$ ، فإنّ قيمة الانحراف المعياري $\sigma$ لهذه المسافات هي:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [D('0.3', 'm'), D('0.15', 'm'), D('0.1', 'm'), D('0.6', 'm')],
  r"$68\%$ من القيم بين $\mu-\sigma$ و $\mu+\sigma$ ، و $6.5$ منتصف الفترة: $\mu+\sigma=6.8 \Rightarrow \sigma=6.8-6.5=0.3\ \text{m}$",
  truth=lambda: (R(68, 10) - R(65, 10))/[k_ for k_ in (1, 2, 3) if emp(-k_, k_) == R(68, 100)][0],
  figure=figure('f14q49', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N1] 2025s #23: a probability above a value in a context given in words; use 2: P(X > a) with a above the mean (the
# distances car tyres last, mu = 60000 km, sigma = 5000 km, P(X > 64000), z = 0.8; published contexts: clinic waiting
# times, sheep masses; bread loaves and flour bags are used in other normal items); the only table item of this half, so
# the table is in its stem (as 2023 #25); options = the grid of u7e6q7: 1 - P(Z < z), P(Z < z), P(0 < Z < z),
# 1 - P(0 < Z < z)
Q('f14q50', U7[2], 'medium',
  r"تتوزّع المسافات التي تقطعها إطارات نوع من السيارات قبل استبدالها توزيعًا طبيعيًّا وسطه الحسابي $60000\ \text{km}$ وانحرافه المعياري $5000\ \text{km}$. إذا اختير إطار من هذا النوع عشوائيًّا، فإنّ احتمال أن يقطع مسافة تزيد على $64000\ \text{km}$ قبل استبداله هو:"
  + ztable(R(3, 5), R(4, 5), 1, R(6, 5)),
  [D('0.2119'), D('0.7881'), D('0.2881'), D('0.7119')],
  r"$z=\dfrac{64000-60000}{5000}=\dfrac{4000}{5000}=0.8$" "\n" r"$P(X>64000)=P(Z>0.8)=1-P(Z<0.8)=1-0.7881=0.2119$",
  truth=lambda: 1 - Ph(R(64000 - 60000, 5000)), tag='التوزيع الطبيعي: حساب احتمال'),
]
