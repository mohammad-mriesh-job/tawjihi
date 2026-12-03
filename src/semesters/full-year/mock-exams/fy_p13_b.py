"""Full-year mock paper 13, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

al13 = Symbol('alpha')
pq13 = Symbol('p')
Nf13 = Function('N')
N37_13 = dsolve(Eq(Nf13(t).diff(t), Nf13(t)*(3 - t)), Nf13(t), ics={Nf13(0): 50}).rhs
f32_13 = interpolate([(1, 7), (2, 1), (4, 12), (7, 2)], x)         # item 32: any f with these values (only f(4), f(7) matter)
# item 40: parallelogram CDEF (C bottom left, D bottom right, E top right, F top left), CD = 6a, CF = 4b, Y the midpoint of
# the diagonal DF, Z on FE produced beyond E with FE:EZ = 3:1 (EZ = 2a)
pg40_13 = plane_pts((0.0, 0.0), (0.6, 0.0), (0.2, 0.5),
                    {'C': 0, 'D': 6*va, 'E': 6*va + 4*vb, 'F': 4*vb, 'Y': 3*va + 2*vb, 'Z': 8*va + 4*vb})
ZS13 = (R(4, 10), R(12, 10), R(147, 100), R(148, 100), R(149, 100))  # the one table of items 49-50

B13 = [
# ---------------- unit 5
# [t1] 2026 #26: integral of cot(x/2); here cot(2x/3), an inner whose coefficient is not a unit fraction or an integer (the
# inners x/2 ... x/6 and 2x, 3x, 4x are the model's or published, each with the same option set): the antiderivative is
# divided by 2/3, i.e. multiplied by 3/2; options = the model's grid: ln|sin| (cot) vs -ln|cos| (the antiderivative of tan)
# x 3/2 (divided by the chain factor 2/3) vs 2/3 (multiplied by it)
Q('f13q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cot\frac{2x}{3}', cot(2*x/3))),
  [A(r'\frac{3}{2}\ln\left|\sin\frac{2x}{3}\right|+C', R(3, 2)*log(sin(2*x/3))),
   A(r'-\frac{3}{2}\ln\left|\cos\frac{2x}{3}\right|+C', -R(3, 2)*log(cos(2*x/3))),
   A(r'\frac{2}{3}\ln\left|\sin\frac{2x}{3}\right|+C', R(2, 3)*log(sin(2*x/3))),
   A(r'-\frac{2}{3}\ln\left|\cos\frac{2x}{3}\right|+C', -R(2, 3)*log(cos(2*x/3)))],
  r"$\displaystyle\int\cot u\,du=\ln|\sin u|$ ، والزاوية $\frac{2x}{3}$ معامل $x$ فيها $\frac23$ ، فنقسم عليه (أي نضرب في $\frac32$)" "\n"
  r"الناتج: $\dfrac32\ln\left|\sin\dfrac{2x}{3}\right|+C$",
  truth=cot(2*x/3), tag='تكامل الاقترانات المثلثية'),
# [x4] 2023s #1: the integral from -1 to 1 of 3^x (options 8/(3 ln 3), 2/(3 ln 3), 8/3, 2/3); here 7^x on a new pair of limits [-2, 0]
# (the model's [-1, 1] with another base is the same item, as n6q2's 5^x; u5e20q1 takes 2^x on [-1, 2]; bases 2, 3, 4, 5, 6, 10,
# sqrt 5 and 3^pi are the model's, published or used by another pattern): the upper value 7^0 = 1, the lower 7^(-2) = 1/49; options =
# 2x2 grid: divided by ln 7 or not x the lower value subtracted (48/49) or read as -1/49 (50/49, the negative exponent taken as a sign)
Q('f13q27', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{-2}^{0}«0»\,dx$ هي:", (r'7^{x}', 7**x)),
  [O(r'\frac{48}{49\ln 7}', R(48, 49)/log(7)), O(r'\frac{50}{49\ln 7}', R(50, 49)/log(7)), O(r'\frac{48}{49}', R(48, 49)), O(r'\frac{50}{49}', R(50, 49))],
  r"$\displaystyle\int_{-2}^{0}7^x\,dx=\left[\frac{7^x}{\ln7}\right]_{-2}^{0}=\frac{7^0-7^{-2}}{\ln7}=\frac{1-\frac{1}{49}}{\ln7}=\frac{48}{49\ln7}$",
  truth=ig(7**x, (x, -2, 0)), tag='التكامل المحدود للاقتران الأسي'),
# [i6] 2025 #1: a quotient that sum-to-product turns into a constant; here the difference cos x - cos 5x on top (the smaller
# angle first: cos x - cos 5x = -2 sin 3x sin(-2x) = 2 sin 3x sin 2x) over 3 sin 3x sin 2x -> 2/3 (the published ones: a
# product over cos 5x - cos 3x, sums of cosines or sines; option sets +-3x/2, +-3x | +-2x, +-x | +-x/2, +-x); options = the
# grid of f3q28: sign (sin(-2x) = -sin 2x not used) x 2/3 vs 1/3 (the factor 2 of the identity dropped)
Q('f13q28', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\cos x-\cos 5x}{3\sin 3x\,\sin 2x}', (cos(x) - cos(5*x))/(3*sin(3*x)*sin(2*x)))),
  [A(r'\frac{2}{3}x+C', R(2, 3)*x), A(r'-\frac{2}{3}x+C', -R(2, 3)*x), A(r'\frac{1}{3}x+C', R(1, 3)*x), A(r'-\frac{1}{3}x+C', -R(1, 3)*x)],
  r"$\cos x-\cos5x=-2\sin\frac{x+5x}{2}\sin\frac{x-5x}{2}=-2\sin3x\sin(-2x)=2\sin3x\sin2x$" "\n"
  r"المقدار $\dfrac{2\sin3x\sin2x}{3\sin3x\sin2x}=\dfrac23$ ، إذن التكامل $\dfrac23x+C$",
  truth=(cos(x) - cos(5*x))/(3*sin(3*x)*sin(2*x)), tag='تكامل باستعمال تحويل المجموع إلى ضرب'),
# [g4] 2025s #4: the integral from -3 to a of -1/(x - 2) = ln(5/3) with a < 2 -> a = -1; here 1/(6 - x) from 0 to a equals
# ln 2 with a < 6 (the minus of the model's numerator is now the inner derivative of 6 - x: |6 - a| = 3); options = 2x2 grid:
# the antiderivative -ln|6 - x| right or with the inner -1 forgotten (+ln|6 - x|: |6 - a| = 12) x the root kept by the
# condition or the other root: 3, 9 | -6, 18
IndexQ('f13q29', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{a}«0»\,dx=\ln 2$ ، حيث $a<6$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{1}{6-x}', 1/(6 - x))),
  [O('3', 3), O('9', 9), O('-6', -6), O('18', 18)],
  r"$\displaystyle\int_{0}^{a}\frac{1}{6-x}dx=\Big[-\ln|6-x|\Big]_0^a=-\ln|6-a|+\ln6=\ln\frac{6}{|6-a|}=\ln2 \Rightarrow |6-a|=3$" "\n"
  r"$a=3$ أو $a=9$ ، والشرط $a<6$ يعطي $a=3$",
  truth=lambda vals: only(vals, lambda v_: bool(v_ < 6) and same(integrate(1/(6 - x), (x, 0, v_)), log(2))),
  tag='التكامل المحدود: إيجاد ثابت'),
# [o6] E (expected: the antiderivative definition, old curriculum 2023o #2, 2022 #1, 2021s #1: differentiate a given
# indefinite integral), template 2026 #29: here the integral of f = x^2 sin x + C -> f(pi) (published: x ln x - x -> f(x),
# x e^(2x) -> f(1)); options = the product rule (-pi^2), the product rule with a minus as in the quotient rule (pi^2), each
# factor differentiated (2x cos x: -2 pi), F itself evaluated (pi^2 sin pi = 0)
Q('f13q30', U5[1], 'easy',
  F(r"إذا كان: $\displaystyle\int f(x)\,dx=«0»+C$ ، فإنّ قيمة $f(\pi)$ هي:", (r'x^{2}\sin x', x**2*sin(x))),
  [O(r'-\pi^{2}', -pi**2), O(r'\pi^{2}', pi**2), O(r'-2\pi', -2*pi), O('0', 0)],
  r"$f(x)=\big(x^2\sin x\big)'=2x\sin x+x^2\cos x$" "\n"
  r"$f(\pi)=2\pi\sin\pi+\pi^2\cos\pi=0+\pi^2(-1)=-\pi^2$",
  truth=diff(x**2*sin(x), x).subs(x, pi), tag='الاقتران من تكامله غير المحدود'),
# [l4] 2024s #9: e^x/(1 - e^x)^3, the inner derivative with a minus (du = -e^x dx); here sin x/(5 - cos x)^3, where the
# minus of the bracket makes du = +sin x dx (published: sin x/(4 + cos x)^3 with du = -sin x dx, cos x/(2 - sin x)^4,
# e^x/(2 + e^x)^4, e^(-x)/(2 + e^(-x))^3); options = the model's grid: the sign of du right or slipped (du taken as
# -sin x dx) x divided vs multiplied by the new power -2
Q('f13q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin x}{(5-\cos x)^{3}}', sin(x)/(5 - cos(x))**3)),
  [A(r'\frac{-1}{2(5-\cos x)^{2}}+C', -1/(2*(5 - cos(x))**2)), A(r'\frac{1}{2(5-\cos x)^{2}}+C', 1/(2*(5 - cos(x))**2)),
   A(r'\frac{-2}{(5-\cos x)^{2}}+C', -2/(5 - cos(x))**2), A(r'\frac{2}{(5-\cos x)^{2}}+C', 2/(5 - cos(x))**2)],
  r"$u=5-\cos x \Rightarrow du=\sin x\,dx$ (مشتقة $-\cos x$ هي $+\sin x$)" "\n"
  r"$\displaystyle\int u^{-3}du=\frac{u^{-2}}{-2}+C=\frac{-1}{2(5-\cos x)^2}+C$",
  truth=sin(x)/(5 - cos(x))**3, tag='التكامل بالتعويض: اقترانات مثلثية'),
# [o5] E (old curriculum: 2023o #14), template 2023s #11: x f'(x^2 - 1) on [1, 2] from given values of f; here x f'(x^2 + 3)
# on [1, 2] (u runs from 4 to 7) from f(1), f(2), f(4), f(7), a negative answer (published: x f'(x^2 - 2) on [2, 3] and
# x f'(x^2 + 1) on [1, 2], options 4, 8, 3, 6 and 5, 10, 1, 2); options = the 1/2 of du = 2x dx kept or lost x f taken at
# the new limits 4, 7 or at the original limits 1, 2
Q('f13q32', U5[2], 'medium',
  r"إذا كان: $f(1)=7$ ، $f(2)=1$ ، $f(4)=12$ ، $f(7)=2$ ، فإنّ قيمة $\displaystyle\int_{1}^{2}x\,f'(x^{2}+3)\,dx$ هي:",
  [O('-5', -5), O('-10', -10), O('-3', -3), O('-6', -6)],
  r"$u=x^2+3 \Rightarrow du=2x\,dx$ ، والحدود: $x=1\to u=4$ ، $x=2\to u=7$" "\n"
  r"$\displaystyle\int_1^2x\,f'(x^2+3)\,dx=\frac12\int_4^7f'(u)\,du=\frac12\big(f(7)-f(4)\big)=\frac12(2-12)=-5$",
  truth=ig(x*diff(f32_13, x).subs(x, x**2 + 3), (x, 1, 2)), tag='التكامل المحدود بالتعويض'),
# [f2] 2026r #7: two distinct linear factors, the plain form (use 1; the 1 - x form and the fake ln of the denominator are the
# other uses); here a difference of squares below, (x + 20)/(x^2 - 16) = 3/(x - 4) - 2/(x + 4) (published: x^2 + cx,
# x - x^2, a trinomial x^2 + 3x - 10 and (x - 1)(x + 5)); options = the model's grid: which ln carries which coefficient
# (the cover-up values swapped) x the sign of the second (x - 4 at x = -4 taken as +8)
Q('f13q33', U5[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x+20}{x^{2}-16}', (x + 20)/(x**2 - 16))),
  [A(r'3\ln\left|x-4\right|-2\ln\left|x+4\right|+C', 3*log(x - 4) - 2*log(x + 4)),
   A(r'2\ln\left|x-4\right|-3\ln\left|x+4\right|+C', 2*log(x - 4) - 3*log(x + 4)),
   A(r'3\ln\left|x-4\right|+2\ln\left|x+4\right|+C', 3*log(x - 4) + 2*log(x + 4)),
   A(r'2\ln\left|x-4\right|+3\ln\left|x+4\right|+C', 2*log(x - 4) + 3*log(x + 4))],
  r"$x^2-16=(x-4)(x+4)$ ، و $\dfrac{x+20}{(x-4)(x+4)}=\dfrac{A}{x-4}+\dfrac{B}{x+4}$" "\n"
  r"عند $x=4$: $24=8A \Rightarrow A=3$ ، وعند $x=-4$: $16=-8B \Rightarrow B=-2$" "\n"
  r"$\displaystyle\int\left(\frac{3}{x-4}-\frac{2}{x+4}\right)dx=3\ln|x-4|-2\ln|x+4|+C$",
  truth=(x + 20)/(x**2 - 16), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h3] 2024 #10: ln of a root -> k ln x, then the integral of ln x by parts; definite on [1, e] here: ln cbrt(x^2) = (2/3) ln x
# (published: ln sqrt(x^5) on [1, 2], ln x^3 on [1, e], ln x^4 on [1, 2], ln sqrt(x^3) and ln cbrt(x) indefinite); options =
# n9q13's design: the lower-limit value 1 ln 1 - 1 = -1 dropped (taken as 0 because ln 1 = 0) or added, the factor 2/3 lost
Q('f13q34', U5[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{1}^{e}«0»\,dx$ هي:", (r'\ln\sqrt[3]{x^{2}}', log((x**2)**R(1, 3)))),
  [O(r'\frac{2}{3}', R(2, 3)), O('0', 0), O(r'-\frac{2}{3}', -R(2, 3)), O('1', 1)],
  r"$\ln\sqrt[3]{x^2}=\ln x^{\frac23}=\dfrac23\ln x$ ، وبالأجزاء: $\displaystyle\int\ln x\,dx=x\ln x-x$" "\n"
  r"$\displaystyle\frac23\Big[x\ln x-x\Big]_1^e=\frac23\Big[(e-e)-(0-1)\Big]=\frac23$",
  truth=ig(expand_log(log((x**2)**R(1, 3)), force=True), (x, 1, E)), tag='التكامل المحدود بالأجزاء'),
# [a4] 2025s #3: area under x(2 - x)^2 between its zeros (figure without numbers); here x(4 - 3x)^2 (zeros 0 and 4/3; every
# x(c - x)^2 or x^2(c - x) with c = 1 ... 4 and x(3 - 2x)^2 are published or a mirror image of one); options = f3q35's design:
# the reciprocal of the answer and two expansion slips ((4 - 3x)^2 taken as 16 - 9x^2, or as 16 + 9x^2)
Q('f13q35', U5[5], 'medium',
  F(r"إذا كان الاقتران المُبيّن مُنحناه في الشكل الآتي هو: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'x(4-3x)^{2}', x*(4 - 3*x)**2)),
  [O(r'\frac{64}{27}', R(64, 27)), O(r'\frac{27}{64}', R(27, 64)), O(r'\frac{64}{9}', R(64, 9)), O(r'\frac{64}{3}', R(64, 3))],
  r"المنحنى يقطع المحور $x$ عند $x=0$ ويمسّه عند $x=\frac43$ ، و $x(4-3x)^2=16x-24x^2+9x^3$" "\n"
  r"$\displaystyle\int_0^{\frac43}\left(16x-24x^2+9x^3\right)dx=\left[8x^2-8x^3+\frac{9x^4}{4}\right]_0^{\frac43}=\frac{128}{9}-\frac{512}{27}+\frac{64}{9}=\frac{64}{27}$",
  truth=ig(x*(4 - 3*x)**2, (x, 0, R(4, 3))),
  figure=figure('f13q35', bare(region5(x*(4 - 3*x)**2, 0*x, 0, R(4, 3), (-0.3, 1.75), (-0.8, 4.2), [(0.62, 3.45, r'$f(x)$', '#1f5fbf')])), 3.6, 3.0),
  tag='المساحة تحت منحنى من الشكل'),
# [a7] E (expected; essays 2023 Q2b, 2024 Q2b, 2024s Q2b), template 2025 #3: figure without numbers; use 2: an upward parabola
# cut by a horizontal line above its vertex, x^2 - 2x and y = 8 (meeting at x = -2, 4; published: x^2 - 4 and 2 - x, 2 - x^2
# and x, the hump 6x - x^2 and y = 5, 2x^2 - 4x and 2x, two cubics with lines); options = the published design: curves in
# the wrong order (-36), a wrong intersection (x^2 - 2x - 8 factored as (x + 4)(x - 2): limits -4, 2 -> 12), the parabola's
# own zeros 0, 2 taken as the limits (52/3)
Q('f13q36', U5[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'x^{2}-2x', x**2 - 2*x), (r'8', Integer(8))),
  [O('36', 36), O('-36', -36), O('12', 12), O(r'\frac{52}{3}', R(52, 3))],
  r"التقاطع: $x^2-2x=8 \Rightarrow x^2-2x-8=0 \Rightarrow (x-4)(x+2)=0$ ، أي $x=-2$ و $x=4$ ، والمستقيم فوق القطع بينهما" "\n"
  r"$\displaystyle\int_{-2}^{4}\left(8+2x-x^2\right)dx=\left[8x+x^2-\frac{x^3}{3}\right]_{-2}^{4}=\frac{80}{3}-\left(-\frac{28}{3}\right)=36$",
  truth=(lambda r_: Abs(ig(8 - (x**2 - 2*x), (x, r_[0], r_[1]))))(sorted(solve(Eq(x**2 - 2*x, 8), x))),
  figure=figure('f13q36', bare_fill([(x**2 - 2*x, '#1f5fbf'), (Integer(8) + 0*x, '#d04a1a')], (Integer(8) + 0*x, x**2 - 2*x, -2, 4),
                                    (-3.2, 5.4), (-2.6, 11.5), labels=[(-2.75, 3.6, r'$f(x)$', '#1f5fbf'), (4.45, 8.5, r'$g(x)$', '#d04a1a')]), 3.8, 3.4),
  tag='المساحة بين منحنيين'),
# [e7] E (expected: a population model, 2025 essay Q3b: dN/dt = N(1 - t/2), N(0) = 202 -> N(2)), template 2026r #12
# (separable, through a point): here birds on an island, N(3 - t), N(0) = 50 -> N(2) = 50e^4 (published: butterflies
# N(2 - t/2), rabbits 3N - 2tN); options = 2x2 grid: the exponent right or with the power-rule slip (the integral of t taken
# as t^2: 6 - 4 = 2) x the constant used as a factor (50 e^...) or written outside the exponential (N = e^(...) + C, C = 49)
Q('f13q37', U5[6], 'medium',
  F(r"يُمكن نمذجة مُعدّل تغيّر عدد الطيور في إحدى الجزر بالمعادلة التفاضلية: $\dfrac{dN}{dt}=N\left(«0»\right)$ ، حيث $N$ عدد الطيور في الجزيرة بعد $t$ سنة من بدء دراسة عليها. إذا كان عدد الطيور عند بدء الدراسة $50$ طائرًا، فإنّ عددها بعد سنتين من بدء الدراسة هو:", (r'3-t', 3 - t)),
  [O(r'50e^{4}', 50*E**4), O(r'50e^{2}', 50*E**2), O(r'e^{4}+49', E**4 + 49), O(r'e^{2}+49', E**2 + 49)],
  r"$\dfrac{dN}{N}=(3-t)\,dt \Rightarrow \ln N=3t-\dfrac{t^2}{2}+C$ ، و $N(0)=50 \Rightarrow C=\ln50$ ، إذن $N=50e^{3t-\frac{t^2}{2}}$" "\n"
  r"$N(2)=50e^{6-2}=50e^4$",
  truth=N37_13.subs(t, 2), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v1c] 2025s #13: midpoint with unknowns in both ends (one coordinate gives the first unknown at once, then the second);
# here A(2a, 5, b), B(-2, -1, a), M(3, 2, 3): a = 4 from x, then b = 2 from z (published: a + b with A(-3, 4, 2a),
# B(a, -8, b); b with a in two coordinates; the midpoint's own k); options = 2x2 grid: the midpoint value doubled or not
# (b + a = 3: -1) x the sign slip when moving a (b = 6 + a: 10; both: 7)
Q('f13q38', U6[1], 'medium',
  r"إذا كانت النقطة $M(3,\,2,\,3)$ منتصف القطعة المستقيمة $\overline{AB}$ ، حيث: $A(2a,\,5,\,b)$ ، $B(-2,\,-1,\,a)$ ، فإنّ قيمة الثابت $b$ هي:",
  [O('2', 2), O('-1', -1), O('10', 10), O('7', 7)],
  r"من الإحداثي $x$: $\dfrac{2a-2}{2}=3 \Rightarrow 2a-2=6 \Rightarrow a=4$" "\n"
  r"من الإحداثي $z$: $\dfrac{b+a}{2}=3 \Rightarrow b+4=6 \Rightarrow b=2$",
  truth=lambda: solve([(2*a - 2)/2 - 3, (b + a)/2 - 3], [a, b], dict=True)[0][b], tag='المتجهات: منتصف قطعة مستقيمة'),
# [v2c] 2025s #18: a = <4, -1, 3>, b = <alpha, 2, -6>, parallel -> alpha (an integer ratio, b = -2a); use 2: the vectors written
# with i, j, k and a negative ratio, the unknown in the k component of the longer vector: v = -2u (f1q40 has the unknown in j
# and u = -v/2); options = the model's grid: sign x the ratio -2 or its reciprocal -1/2 (u = k v solved the other way)
Q('f13q39', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=3\hat{i}-\hat{j}+2\hat{k}$ ، $\vec{\mathbf{v}}=-6\hat{i}+2\hat{j}+\alpha\hat{k}$ ، وكان: $\vec{\mathbf{u}}\parallel\vec{\mathbf{v}}$ ، فإنّ قيمة الثابت $\alpha$ هي:",
  [O('-4', -4), O('4', 4), O('-1', -1), O('1', 1)],
  r"$\vec{\mathbf{v}}=k\vec{\mathbf{u}}$: من $\hat{i}$: $-6=3k \Rightarrow k=-2$ (ومن $\hat{j}$: $2=-1\times(-2)$ ✔)" "\n" r"$\alpha=2k=2\times(-2)=-4$",
  truth=lambda: solve(list(V(3, -1, 2).cross(V(-6, 2, al13))), al13)[al13], tag='توازي المتجهات وإيجاد ثابت'),
# [v3a] 2026 #44: parallelogram, Y the midpoint of a diagonal, Z on a produced side with a ratio k:1, k from the given YZ
# (use 1); new letters CDEF, and the other diagonal DF with the side FE produced beyond E (the published use-1 items take the
# diagonal from the first vertex; f3q41 takes the other diagonal but asks YZ): YE = 3a + 2b, EZ = 2a -> FE:EZ = 6:2 = 3:1;
# options = k, the coefficient of EZ (stopped early: 2), the coefficient of FE (6), the ratio read the other way (1/3)
Q('f13q40', U6[1], 'hard',
  r"في الشكل الآتي $CDEF$ متوازي أضلاع. إذا كان: $\overrightarrow{CD}=6\vec{\mathbf{a}}$ ، $\overrightarrow{CF}=4\vec{\mathbf{b}}$ ، وكانت $Y$ نقطة منتصف القطر $\overline{DF}$ ، وكانت النقطة $Z$ على امتداد $\overline{FE}$ بحيث $FE:EZ=k:1$ ، وكان: $\overrightarrow{YZ}=5\vec{\mathbf{a}}+2\vec{\mathbf{b}}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('3', 3), O('2', 2), O('6', 6), O(r'\frac{1}{3}', R(1, 3))],
  r"$\overrightarrow{DF}=-6\vec{\mathbf{a}}+4\vec{\mathbf{b}}$ ، و $\overrightarrow{YE}=\overrightarrow{YD}+\overrightarrow{DE}=3\vec{\mathbf{a}}-2\vec{\mathbf{b}}+4\vec{\mathbf{b}}=3\vec{\mathbf{a}}+2\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{EZ}=\overrightarrow{YZ}-\overrightarrow{YE}=2\vec{\mathbf{a}}$ ، و $\overrightarrow{FE}=\overrightarrow{CD}=6\vec{\mathbf{a}}$ ، إذن $FE:EZ=6:2=3:1$ و $k=3$",
  truth=lambda: solve_k((6*va + 4*vb)/2 + 6*va/k, 5*va + 2*vb),
  figure=figure('f13q40', poly_fig(pg40_13, [('D', 'E'), ('F', 'E'), ('E', 'Z'), ('D', 'F')],
                                     [('C', 'D', r'$6\vec{\mathbf{a}}$', (-0.3, -0.4)), ('C', 'F', r'$4\vec{\mathbf{b}}$', (-0.75, 0.0))],
                                     {'C': (-0.3, -0.22), 'D': (0.08, -0.28), 'E': (-0.05, 0.12), 'F': (-0.32, 0.1), 'Y': (-0.06, -0.38), 'Z': (0.08, 0.1)},
                                     dashed=[('Y', 'Z')]), 4.0, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v4a] 2024 #16: 2u - 3v with u = -2i + 3k, v = 3j - 2k (missing components; options -13i + 12k, -4i - 9j + 12k, -4i + 9j,
# -4i - 9j - 12k); use 2: three vectors, one multiplied by 1/2, written with i, j, k and one missing component each (f10q40
# has three vectors in brackets): u/2 - v + w; options = the model's kinds: all reversed (v - u/2 - w, subtracted the other
# way), the k component reversed (-(-2k) taken as -2k: only v has a k, so the slip flips its sign), a missing component
# put in the wrong slot (3j - 2k read as <3, -2, 0>: -7i + 3j)
Q('f13q41', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=4\hat{i}-6\hat{j}$ ، $\vec{\mathbf{v}}=3\hat{j}-2\hat{k}$ ، $\vec{\mathbf{w}}=-6\hat{i}+4\hat{j}$ ، فإنّ $\frac{1}{2}\vec{\mathbf{u}}-\vec{\mathbf{v}}+\vec{\mathbf{w}}$ يساوي:",
  [ijk_opt(-4, -2, 2), ijk_opt(4, 2, -2), ijk_opt(-4, -2, -2), ijk_opt(-7, 3, 0)],
  r"$\frac12\vec{\mathbf{u}}=\langle 2,\,-3,\,0\rangle$ ، $-\vec{\mathbf{v}}=\langle 0,\,-3,\,2\rangle$ ، $\vec{\mathbf{w}}=\langle -6,\,4,\,0\rangle$" "\n"
  r"المجموع: $\langle 2+0-6,\ -3-3+4,\ 0+2+0\rangle=\langle -4,\,-2,\,2\rangle=-4\hat{i}-2\hat{j}+2\hat{k}$",
  truth=T3(V(4, -6, 0)/2 - V(0, 3, -2) + V(-6, 4, 0)), tag='العمليات على المتجهات'),
# [v6a] 2024 #15: v = <a, a - 1, a + 1>, |v| = sqrt 5 -> a = +-1 (the unknown in several components, the cross terms cancel;
# options +-4, +-3, +-2, +-1); here v = <a + 4, -1, a - 4>, |v| = sqrt 51: 2a^2 + 33 = 51 -> a = +-3 (published: |AB| with one
# unknown coordinate); options = the model's list of +-k values as a 2x2 grid of the two likely slips: (a - 4)^2 expanded as
# a^2 - 16 (the constants cancel: 2a^2 + 1 = 51, a^2 = 25) x the square root forgotten (a^2 = 9 read as a = +-9)
Q('f13q42', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{v}}=\langle a+4,\,-1,\,a-4\rangle$ ، وكان: $|\vec{\mathbf{v}}|=\sqrt{51}$ ، فإنّ القيمتين المُمكنتين للثابت $a$ هما:",
  [pair_opt(r'\pm 3', -3, 3), pair_opt(r'\pm 9', -9, 9), pair_opt(r'\pm 5', -5, 5), pair_opt(r'\pm 25', -25, 25)],
  r"$|\vec{\mathbf{v}}|^2=(a+4)^2+(-1)^2+(a-4)^2=\left(a^2+8a+16\right)+1+\left(a^2-8a+16\right)=2a^2+33$" "\n"
  r"$2a^2+33=51 \Rightarrow a^2=9 \Rightarrow a=\pm3$",
  truth=lambda: FiniteSet(*solve(Eq(V(a + 4, -1, a - 4).dot(V(a + 4, -1, a - 4)), 51), a)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [L1] 2026 #38: line parallel to v through a position vector with a missing component; use 1: the missing j (-3i + 2k),
# v = 4i - j + 5k with no zero component (n6q22 is 5i - 4k with -3i + 2j + 6k; f9q42 has v with a zero i), the four lines
# named r, m, n, p as the model; options = point and direction swapped x the missing component put in the wrong slot
# (-3i + 2k read as <-3, 2, 0>)
Q('f13q43', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المتجه: $\vec{\mathbf{v}}=4\hat{i}-\hat{j}+5\hat{k}$ ، ويمرّ بالنقطة $A$ التي متجه موقعها: $-3\hat{i}+2\hat{k}$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [named_line('m', (-3, 0, 2), (4, -1, 5)), named_line('r', (4, -1, 5), (-3, 0, 2)),
   named_line('n', (-3, 2, 0), (4, -1, 5)), named_line('p', (4, -1, 5), (-3, 2, 0))],
  r"النقطة: $\langle -3,\,0,\,2\rangle$ (مركبة $\hat{j}$ صفر)، والاتجاه: $\langle 4,\,-1,\,5\rangle$" "\n"
  r"$\vec{\mathbf{m}}=\langle -3,\,0,\,2\rangle+t\langle 4,\,-1,\,5\rangle$",
  truth=Tuple(Tuple(-3, 0, 2), Tuple(4, -1, 5)), tag='معادلة المستقيم في الفضاء'),
# [D2] 2023 #20: which figure shows u . v > 0 (the sign of the dot product from the angle); use 1: u . v > 0, the only acute
# angle (60) in panel (4) among an obtuse 120, a straight 180 and a right angle (published: < 0 with 90, 50, 150, 70 and
# = 0 with 135, 90, 30, 180); options = the four panels
IndexQ('f13q44', U6[3], 'easy',
  r"إذا كان: $\vec{\mathbf{u}},\ \vec{\mathbf{v}}$ متجهين غير صفريين، فأيُّ الأشكال الآتية يكون فيه $\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}>0$؟",
  [T('الشكل (4)', pi/3), T('الشكل (1)', 2*pi/3), T('الشكل (2)', pi), T('الشكل (3)', pi/2)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=|\vec{\mathbf{u}}||\vec{\mathbf{v}}|\cos\theta$ ، فإشارته إشارة $\cos\theta$: موجبة للزاوية الحادّة فقط." "\n"
  r"في الشكل (4) الزاوية $60^\circ$ حادّة، أمّا $120^\circ$ و $180^\circ$ فجيب تمامهما سالب، و $90^\circ$ تعطي صفرًا.",
  truth=lambda vals: only(vals, lambda th: bool(cos(th) > 0)),
  figure=figure('f13q44', sign_panels([120, 180, 90, 60]), 4.4, 3.0), tag='إشارة الضرب القياسي من الشكل'),
# [D4] 2026 #43: three points, two side vectors given (one pointing into the common vertex) -> a dot product; use 1 (the
# directive's RS and TS -> RS . RT arrangement) with new letters, because u6e8q12 already has R, S, T in exactly this form:
# LM and NM given -> LM . LN, where LN = LM + MN = LM - NM; options = the model's: +-(right value) (LN vs NL), +-(LM . NM
# used directly)
Q('f13q45', U6[3], 'medium',
  r"إذا كانت $L,\ M,\ N$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{LM}=\langle 4,\,1,\,-2\rangle$ ، $\overrightarrow{NM}=\langle 1,\,3,\,1\rangle$ ، فإنّ $\overrightarrow{LM}\cdot\overrightarrow{LN}$ يساوي:",
  [O('16', 16), O('-16', -16), O('5', 5), O('-5', -5)],
  r"$\overrightarrow{LN}=\overrightarrow{LM}+\overrightarrow{MN}=\overrightarrow{LM}-\overrightarrow{NM}=\langle 4-1,\ 1-3,\ -2-1\rangle=\langle 3,\,-2,\,-3\rangle$" "\n"
  r"$\overrightarrow{LM}\cdot\overrightarrow{LN}=4(3)+1(-2)+(-2)(-3)=12-2+6=16$",
  truth=lambda: (lambda LM_, NM_: LM_.dot(LM_ - NM_))(V(4, 1, -2), V(1, 3, 1)), tag='الضرب القياسي ومتجهات بين نقاط'),
# ---------------- unit 7
# [G2] 2025 #22: P(X > k) = q^k; use 2: P(X > 3) given as a cube, here 0.512 = 0.8^3 (published: 0.729, 0.216, 0.343) -> E(X);
# options = 1/p, 1/q (p and q swapped), q/p, p itself (as f5q46)
Q('f13q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $P(X>3)=0.512$ ، فإنّ توقّع المتغيّر العشوائي $X$ هو:",
  [O('5', 5), O(r'\frac{5}{4}', R(5, 4)), O('4', 4), D('0.2')],
  r"$P(X>3)=(1-p)^3=0.512=(0.8)^3 \Rightarrow 1-p=0.8 \Rightarrow p=0.2$" "\n"
  r"$E(X)=\dfrac1p=\dfrac{1}{0.2}=5$",
  truth=1/(1 - R(512, 1000)**R(1, 3)), tag='التوزيع الهندسي: احتمال «أكبر من»'),
# [B4] 2023 #23: Var(X) given -> p; use 4: p known to be below 1/2 (f6q47 has p > 0.5): B(150, p), Var = 36,
# p(1 - p) = 0.24 -> p = 0.4; options = 0.4, 0.6 (the other root: the condition ignored), 0.24 (Var/n taken as p: Var = np,
# the 1 - p forgotten), 0.76 (Var/n taken as 1 - p)
Q('f13q47', U7[1], 'medium',
  r"إذا كان: $X\sim B(150,\,p)$ ، حيث $p<0.5$ ، وكان التباين للمتغيّر العشوائي $X$ يساوي $36$ ، فإنّ قيمة $p$ هي:",
  [D('0.4'), D('0.6'), D('0.24'), D('0.76')],
  r"$\text{Var}(X)=np(1-p) \Rightarrow 150p(1-p)=36 \Rightarrow p(1-p)=0.24 \Rightarrow p^2-p+0.24=0$" "\n"
  r"$(p-0.4)(p-0.6)=0$ ، أي $p=0.4$ أو $p=0.6$ ، وبما أنّ $p<0.5$ فإنّ $p=0.4$",
  truth=lambda: [s_ for s_ in solve(150*pq13*(1 - pq13) - 36, pq13) if s_ < R(1, 2)][0], tag='توزيع ذي الحدين: التوقع والتباين'),
# [N4] 2024s #24: the shaded area between two negative z values (-2.25 and -1, P(Z < 2.25) and P(Z < 1) given; figure); use 1
# as the model (full-year papers 2 and 8 shade between a negative and a positive value and the two tails): between -1.62 and
# -0.45; options = 2x2 grid: symmetry used for both bounds or for one only (P(Z < -0.45) read as 0.6736) x the shaded area or
# its complement
Q('f13q48', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P(Z<0.45)=0.6736$ ، و $P(Z<1.62)=0.9474$ ، فإنّ مساحة المنطقة المُظلَّلة أسفل منحنى التوزيع الطبيعي المعياري المُبيَّنة في الشكل الآتي هي:",
  [D('0.2738'), D('0.7262'), D('0.6210'), D('0.3790')],
  r"$P(-1.62<Z<-0.45)=P(Z<-0.45)-P(Z<-1.62)=(1-0.6736)-(1-0.9474)=0.3264-0.0526=0.2738$" "\n"
  r"(وبالتماثل هي نفسها $P(0.45<Z<1.62)=0.9474-0.6736=0.2738$)",
  truth=Ph(-R(45, 100)) - Ph(-R(162, 100)),
  figure=figure('f13q48', bell([(-1.62, -0.45)], [-1.62, -0.45]), 4.0, 2.4), tag='التوزيع الطبيعي: مساحة من الشكل'),
# [N1] 2024 #25: P(-a < Z < b) with the table (the model for this use); P(-0.4 < Z < 1.2) (f10q49 is P(-0.6 < Z < 1.4)), the
# table shared by items 49-50; options = the model's grid: the sign of -0.4 kept or ignored (0.8849 - 0.6554) x the value or
# its complement
Q('f13q49', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، فإنّ $P(-0.4<Z<1.2)$ يساوي:",
  [D('0.5403'), D('0.2295'), D('0.4597'), D('0.7705')],
  r"$P(-0.4<Z<1.2)=P(Z<1.2)-P(Z<-0.4)=0.8849-(1-0.6554)=0.8849-0.3446=0.5403$",
  truth=Ph(R(12, 10)) - Ph(-R(4, 10)),
  lead=ztable_note([49, 50], *ZS13), group=2, tag='التوزيع الطبيعي: حساب احتمال'),
# [N7] 2026 #50: sigma from the percentage above a value (closest table entry, two decimals); use 2: a percentage BELOW a
# value under the mean, in a new context: juice cans N(330, sigma^2) mL, 7 % below 321 mL, P(Z < z) = 0.93 -> the closest
# entry 1.48 (0.9306; 1.47 gives 0.9292); options = sigma, the z itself, d z, z/d
Q('f13q50', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(330,\,\sigma^2)$ على كمية العصير (بالمللتر) في العبوات التي تملؤها آلة في أحد المصانع. إذا كانت $7\%$ من العبوات تحوي أقلّ من $321\ \text{mL}$ ، فإنّ قيمة الانحراف المعياري لكمية العصير في العبوات (مُقرَّبًا إلى أقرب منزلتين عشريتين) هي:",
  [D('6.08', 'mL'), D('1.48', 'mL'), D('13.32', 'mL'), D('0.16', 'mL')],
  r"$P(X<321)=0.07$ ، و $321$ أقل من الوسط، فقيمة $z$ سالبة: $P(Z<-z)=0.07 \Rightarrow P(Z<z)=0.93$ ، وأقرب قيمة في الجدول $P(Z<1.48)=0.9306$" "\n"
  r"$\dfrac{321-330}{\sigma}=-1.48 \Rightarrow \sigma=\dfrac{9}{1.48}\approx6.08\ \text{mL}$",
  truth=lambda: R(str(round(float(9/zclosest(R(93, 100), ZS13)), 2))), tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
]
