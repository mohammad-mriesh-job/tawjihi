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
kp14 = Symbol('k', positive=True)                                   # item 35: the coefficient of the line y = kx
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
# [n22-30] NEW idea (not in papers 1-10; first form f22q30): the velocity from the ACCELERATION and the initial velocity; source: 2008 book
# u5-l1 (v is an antiderivative of a, as s is of v; as f22q30); template 2024s #7 (the position from v and a start): another function family and
# another start, a RATIONAL acceleration a(t) = 9/(t + 3)^2 with the initial velocity 3 m/s (f22q30: 12 sin 2t from rest), where v(0) = 3 does NOT
# give C = 3 (the antiderivative -9/(t + 3) is -3 at t = 0, so C = 6) -> v(6) = 5; options = 2x2 grid: the constant found from v(0) = 3 or taken
# as 3 x the sign of the antiderivative of (t + 3)^(-2) kept or lost
Q('f14q28', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، ويُعطى تسارعه بالاقتران: $a(t)=«0»\ ,\ t\ge0$ ، حيث $a$ تسارعه بالمتر لكل ثانية تربيع، و $t$ الزمن بالثواني. إذا كانت سرعته المتجهة الابتدائية $3\ \text{m/s}$ ، فإنّ سرعته المتجهة بالمتر لكل ثانية عندما $t=6$ هي:",
    (r'\frac{9}{(t+3)^{2}}', 9/(t+3)**2)),
  [O('5', 5), O('2', 2), O('1', 1), O('4', 4)],
  r"$v(t)=\displaystyle\int\frac{9}{(t+3)^2}\,dt=\int9(t+3)^{-2}\,dt=-\frac{9}{t+3}+C$" "\n"
  r"$v(0)=3 \Rightarrow -3+C=3 \Rightarrow C=6$ ، إذن $v(t)=6-\dfrac{9}{t+3}$ ، و $v(6)=6-1=5$",
  truth=(lambda V_: (V_ - V_.subs(t, 0) + 3).subs(t, 6))(ig(9/(t+3)**2, t)), tag='الحركة: السرعة المتجهة من التسارع'),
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
# [n21-29] NEW idea (not in papers 1-10; first form f21q29): product-to-sum before integrating; source: old-curriculum candidates (semester-2
# ANALYSIS section 10, product-to-sum) and the 2008 book u2-l2 (as f21q29); template 2026 #28 (an identity first, then the integral): another
# product and form, two SINES in an indefinite integral, 2 sin 4x sin 2x = cos 2x - cos 6x (2 sin A sin B = cos(A - B) - cos(A + B); f21q29:
# sin 3x cos x on [0, pi/2]) -> (1/2) sin 2x - (1/6) sin 6x + C; options = 2x2 grid: the identity's order right (cos 2x - cos 6x) or reversed
# (cos 6x - cos 2x) x the chain factors 2 and 6 divided or multiplied
Q('f14q30', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'2\sin 4x\sin 2x', 2*sin(4*x)*sin(2*x))),
  [A(r'\frac{1}{2}\sin 2x-\frac{1}{6}\sin 6x+C', sin(2*x)/2 - sin(6*x)/6), A(r'\frac{1}{6}\sin 6x-\frac{1}{2}\sin 2x+C', sin(6*x)/6 - sin(2*x)/2),
   A(r'2\sin 2x-6\sin 6x+C', 2*sin(2*x) - 6*sin(6*x)), A(r'6\sin 6x-2\sin 2x+C', 6*sin(6*x) - 2*sin(2*x))],
  r"$2\sin A\sin B=\cos(A-B)-\cos(A+B)$ ، إذن $2\sin4x\sin2x=\cos2x-\cos6x$" "\n"
  r"$\displaystyle\int(\cos2x-\cos6x)\,dx=\frac12\sin2x-\frac16\sin6x+C$",
  truth=2*sin(4*x)*sin(2*x), tag='تكامل باستعمال تحويل الضرب إلى مجموع'),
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
# [n29-32] NEW idea (not in papers 1-10; first form f29q32): an exponential of a trig function times the derivative of the inner, definite; source:
# the 2008 book (u5-l2, substitution with e^(g(x)) g'(x); as f29q32); template 2025 #9 (a definite integral with sec x and tan x on [0, pi/3], the
# u-limits from the trig values): another inner, SEC x: e^(sec x) sec x tan x on [0, pi/3], u = sec x runs from sec 0 = 1 (not 0) to sec(pi/3) = 2
# -> e^2 - e (f29q32: e^(tan x) sec^2 x, where tan 0 = 0; e^(cos x) sin x and e^(2 sin x) cos x are other ideas' items); options = 2x2 grid: the
# lower u-limit sec 0 = 1 or taken as 0 (e^0 = 1 subtracted) x the upper u-limit sec(pi/3) = 2 or read as cos(pi/3) = 1/2
Q('f14q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{3}}«0»\,dx$ هي:", (r'e^{\sec x}\sec x\tan x', exp(sec(x))*sec(x)*tan(x))),
  [O(r'e^{2}-e', E**2 - E), O(r'e^{2}-1', E**2 - 1), O(r'\sqrt{e}-e', sqrt(E) - E), O(r'\sqrt{e}-1', sqrt(E) - 1)],
  r"$u=\sec x \Rightarrow du=\sec x\tan x\,dx$ ، والحدود: $x=0\to u=\sec0=1$ ، $x=\dfrac{\pi}{3}\to u=\sec\dfrac{\pi}{3}=2$" "\n"
  r"$\displaystyle\int_1^2e^u\,du=\big[e^u\big]_1^2=e^2-e$",
  truth=num(Integral(exp(sec(x))*sec(x)*tan(x), (x, 0, pi/3))), tag='التكامل بالتعويض: اقترانات مثلثية'),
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
# [n30-35] NEW idea (not in papers 1-10; first form f30q35): the coefficient of a curve found from the area between two curves; source: 2008 book
# u5-l5 (the area between two curves) with the stem of 2026 #35 (a constant from a given area, the limits given, as in the model; as f30q35):
# another pair of curves and the unknown in the UPPER curve, the region named as f30q35 does (under the line y = kx, above the cubic y = x^3,
# between x = 0 and x = 2), area 2k - 4 = 12 -> k = 8 (f30q35: under y = x, above y = kx^2 on [0, 1/2]); for 0 < k < 4 the region ends at
# x = sqrt k and its area is k^2/4 < 4, so k = 8 is the only k > 0;
# options = 2x2 grid: the 1/2 of the power rule in the integral of kx kept or lost (4k - 4 = 12: k = 4) x the 1/4 in the integral of x^3 kept or
# lost (2k - 16 = 12: k = 14; both: 4k - 16 = 12, k = 7); a medium item as f30q35 (the volume item it replaces was hard)
Q('f14q35', U5[5], 'medium',
  r"إذا كانت مساحة المنطقة الواقعة تحت المستقيم $y=kx$ وفوق منحنى الاقتران $y=x^{3}$ بين المستقيمين: $x=0\ ,\ x=2$ تساوي $12$ وحدة مربعة، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('8', 8), O('4', 4), O('14', 14), O('7', 7)],
  r"المنطقة تحت المستقيم وفوق المنحنى، فالمستقيم أعلى: $\displaystyle\int_0^2\left(kx-x^3\right)dx=\left[\frac{kx^2}{2}-\frac{x^4}{4}\right]_0^2=2k-4$" "\n"
  r"$2k-4=12 \Rightarrow 2k=16 \Rightarrow k=8$",
  truth=lambda: [r_ for r_ in solve(ig(kp14*x - x**3, (x, 0, 2)) - 12, kp14) if r_ >= 4][0], tag='المساحة بين منحنيين'),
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
# [v1a] 2024 #17: the position vector of the midpoint of a segment whose ends are given; published: OC, OD with i, j, k
# (f2q38), A, B, C under one stem (f3q38), the ends as points P, Q (f18q38), OA and AB (f22q41), ends with a missing
# component (f25q38); here in a CONTEXT (no earlier use has one): a straight cable stretched between A(-4, 6, 9) and
# B(2, -8, 5), a lamp hung at its midpoint M; options = the model's grid: sum or difference (B - A) x halved or not
Q('f14q42', U6[1], 'medium',
  r"يمتدّ سلك مستقيم في الفضاء بين النقطتين $A(-4,\,6,\,9)$ و $B(2,\,-8,\,5)$. إذا عُلِّق مصباح عند النقطة $M$ منتصف السلك، فإنّ متجه الموقع للنقطة $M$ هو:",
  [ijk_opt(-1, -1, 7), ijk_opt(3, -7, -2), ijk_opt(-2, -2, 14), ijk_opt(6, -14, -4)],
  r"المصباح عند منتصف $\overline{AB}$: $M\left(\dfrac{-4+2}{2},\ \dfrac{6+(-8)}{2},\ \dfrac{9+5}{2}\right)=(-1,\,-1,\,7)$" "\n"
  r"إذن $\overrightarrow{OM}=-\hat{i}-\hat{j}+7\hat{k}$",
  truth=T3((V(-4, 6, 9) + V(2, -8, 5))/2), tag='المتجهات: منتصف قطعة مستقيمة'),
# [n24-43] NEW idea (not in papers 1-10; first form f24q43): the line through a point parallel to a given LINE (the direction
# read from the line's equation, not its point); source: the 2008 book (lines in space: parallel lines have parallel
# direction vectors; the parametric equations x = x0 + at, ... are the book's other form of the line); template 2026 #38
# (a line through a point parallel to a given vector); here the given line in PARAMETRIC form (f24q43: a vector equation):
# x = 6 + 3s, y = -1 - s, z = 2 - 2s and P(2, 7, -1); options = f24q43's grid: through P or through the point of the given
# line x the direction (the coefficients of s) or the constants read as the direction
IndexQ('f14q43', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يمرّ بالنقطة $P(2,\,7,\,-1)$ ، ويوازي المستقيم الذي معادلاته الوسيطية: $x=6+3s\ ,\ y=-1-s\ ,\ z=2-2s$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [line_opt((2, 7, -1), (3, -1, -2)), line_opt((2, 7, -1), (6, -1, 2)), line_opt((6, -1, 2), (3, -1, -2)), line_opt((6, -1, 2), (2, 7, -1))],
  r"معاملات $s$ في المعادلات الوسيطية تعطي متجه اتجاه المستقيم المعطى: $\langle 3,\,-1,\,-2\rangle$ (والثوابت $(6,\,-1,\,2)$ نقطة عليه)" "\n"
  r"المستقيمان متوازيان، فهذا المتجه متجه اتجاه للمستقيم $l$ أيضًا، والنقطة $P$ عليه:" "\n"
  r"$\vec{\mathbf{r}}=\langle 2,\,7,\,-1\rangle+t\langle 3,\,-1,\,-2\rangle$",
  truth=lambda vals: only(vals, lambda ln: on_line((2, 7, -1), ln) and par(ln[1], (3, -1, -2))),
  tag='معادلة مستقيم يوازي مستقيمًا معلومًا'),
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
# [n28-47] NEW idea (not in papers 1-10; first form f28q47): binomial, the probability of an extreme count given -> p (an
# n-th root) -> the other extreme; source: the 2008 book, binomial distribution (P(X = n) = p^n, P(X = 0) = q^n); template
# 2026 #46 (a given probability hands over p, then a second quantity) in the context form of 2024 #21; here REVERSED
# (f28q47: P(all) given -> P(none)): a chess player against a computer program, 4 independent games, P(wins none) = 0.0256
# -> 1 - p = 0.4 -> P(wins all four) = 0.6^4; options = f28q47's list of named slips: right, "all" taken as the complement
# of "none" (0.9744), the power forgotten (p = 0.6), C(4, 1) = 4 put in front (0.5184)
Q('f14q48', U7[1], 'medium',
  r"يفوز لاعب شطرنج على برنامج حاسوبي في المباراة الواحدة باحتمال ثابت. إذا لعب أمامه $4$ مباريات مستقلّة، وكان احتمال ألّا يفوز في أيٍّ منها هو $0.0256$ ، فإنّ احتمال أن يفوز في المباريات الأربع جميعها هو:",
  [D('0.1296'), D('0.9744'), D('0.6'), D('0.5184')],
  r"$X$ عدد المباريات التي يفوز فيها: $X\sim B(4,\,p)$" "\n"
  r"$P(X=0)=\binom40p^0(1-p)^4=(1-p)^4=0.0256 \Rightarrow 1-p=0.4 \Rightarrow p=0.6$" "\n"
  r"$P(X=4)=\binom44(0.6)^4(0.4)^0=0.1296$",
  truth=lambda: (lambda q_: binom(4, 1 - q_, 4))([s_ for s_ in solve(Symbol('q')**4 - R('0.0256'), Symbol('q')) if s_.is_real and 0 < s_ < 1][0]),
  tag='توزيع ذي الحدين: p من احتمال معلوم'),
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
# [n30-49] NEW idea (not in papers 1-10; first form f30q49): standardising an interval, P(a < X < b) and P(c < Z < d) as the
# same probability (the step every table item starts with, asked on its own); source: the 2008 book (u7-l2, the standard
# normal variable Z = (X - mu)/sigma); template 2024 #25 (P(-a < Z < b), options in the model's grid); here REVERSED (f30q49:
# X -> Z): the Z interval given, the X interval asked (x = mu + z sigma), N(60, 9), P(-2 < Z < 1) = P(54 < X < 63); no table
# is needed, and no other item of this paper uses one, so the paper has no normal table; options = f30q49's grid: times
# sigma = 3 or times the variance 9 x mu + z sigma or mu - z sigma (the sign of z reversed)
Q('f14q50', U7[2], 'medium',
  r"إذا كان: $X\sim N(60,\,9)$ ، وكان $Z$ المتغيّر العشوائي الطبيعي المعياري المقابل للمتغيّر $X$ ، فإنّ $P(-2<Z<1)$ تساوي:",
  [T(r'$P(54<X<63)$', '(54, 63)'), T(r'$P(42<X<69)$', '(42, 69)'), T(r'$P(57<X<66)$', '(57, 66)'), T(r'$P(51<X<78)$', '(51, 78)')],
  r"$\sigma=\sqrt{9}=3$ ، و $z=\dfrac{x-60}{3} \Rightarrow x=60+3z$" "\n"
  r"$z=-2$: $x=60-6=54$ ، و $z=1$: $x=60+3=63$ ، إذن $P(-2<Z<1)=P(54<X<63)$",
  truth=lambda: '(%s, %s)' % (60 + (-2)*sqrt(9), 60 + 1*sqrt(9)), tag='التوزيع الطبيعي: حساب احتمال'),
]
