"""Full-year mock paper 7, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap7 = Symbol('a', real=True)
nn7, pp7 = symbols('n p', positive=True)
cc7 = Symbol('c')
bx7, bz7, k7 = symbols('b_x b_z k')
vt7 = [(0, -2), (1, -2), (2, 0), (3, 0), (5, 4), (6, 0)]          # item 30: backward, at rest, then forward
ZS7 = (R(112, 100), R(113, 100), R(114, 100), R(14, 10), R(15, 10))  # the one table of items 49-50

B7 = [
# ---------------- unit 5
# [x1] 2026 #27: integral of 2^(2x+2)/ln 2; here base 4 with the chain factor 4 = 4^1 and a negative constant term:
# 4^(4x-1)/ln 4 -> 4^(4x-2)/(ln 4)^2; options = the model's grid: exponent with the chain factor absorbed (4x - 2) or
# forgotten (4x - 1) x (ln 4)^2 or ln 4 once
Q('f7q26', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4^{4x-1}}{\ln 4}', 4**(4*x - 1)/log(4))),
  [A(r'\frac{4^{4x-2}}{(\ln 4)^{2}}+C', 4**(4*x - 2)/log(4)**2), A(r'\frac{4^{4x-1}}{(\ln 4)^{2}}+C', 4**(4*x - 1)/log(4)**2),
   A(r'\frac{4^{4x-2}}{\ln 4}+C', 4**(4*x - 2)/log(4)), A(r'\frac{4^{4x-1}}{\ln 4}+C', 4**(4*x - 1)/log(4))],
  r"$\displaystyle\int4^{4x-1}dx=\frac{4^{4x-1}}{4\ln4}$ ، وبالقسمة على $\ln4$ أيضًا: $\dfrac{4^{4x-1}}{4(\ln4)^2}=\dfrac{4^{4x-2}}{(\ln4)^2}+C$",
  truth=4**(4*x - 1)/log(4), tag='تكامل الاقتران الأسي'),
# [g4] 2025s #4: the integral from -3 to a of -1/(x - 2) = ln(5/3) with a < 2 -> a = -1; here -1/(x - 5) from -1 to a
# equals ln 3 with a < 5 (|a - 5| = 2); options = the two roots 3, 7 of |a - 5| = 2 and their negatives (the roots of
# |a + 5| = 2, the sign of 5 slipped)
IndexQ('f7q27', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{-1}^{a}«0»\,dx=\ln 3$ ، حيث $a<5$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{-1}{x-5}', -1/(x - 5))),
  [O('3', 3), O('7', 7), O('-3', -3), O('-7', -7)],
  r"$\displaystyle\int_{-1}^{a}\frac{-1}{x-5}dx=-\ln|a-5|+\ln6=\ln\frac{6}{|a-5|}=\ln3 \Rightarrow |a-5|=2$" "\n"
  r"$a=3$ أو $a=7$ ، والشرط $a<5$ يعطي $a=3$",
  truth=lambda vals: only(vals, lambda v_: bool(v_ < 5) and same(integrate(-1/(x - 5), (x, -1, v_)), log(3))),
  tag='التكامل المحدود: إيجاد ثابت'),
# [c1] 2026 #29: dy/dx = e^(3x) - e^(-x) through (0, c); here e^(5x) - e^(-x) through (0, 2); options = the model's grid:
# sign of the e^(-x) term (its antiderivative +e^(-x), or -e^(-x) with the minus kept) x sign of the constant (each row
# with the constant its own working gives: 4/5 or 14/5)
IndexQ('f7q28', U5[1], 'medium',
  F(r"يُمثّل الاقتران: $\dfrac{dy}{dx}=«0»$ ميل المماس لمنحنى الاقتران $y$. إذا كان منحنى $y$ يمرّ بالنقطة $(0,\,2)$ ، فإنّ قاعدة الاقتران $y$ هي:", (r'e^{5x}-e^{-x}', exp(5*x) - exp(-x))),
  [O(r'y=\frac{1}{5}e^{5x}+e^{-x}+\frac{4}{5}', exp(5*x)/5 + exp(-x) + R(4, 5), 'eq'), O(r'y=\frac{1}{5}e^{5x}+e^{-x}-\frac{4}{5}', exp(5*x)/5 + exp(-x) - R(4, 5), 'eq'),
   O(r'y=\frac{1}{5}e^{5x}-e^{-x}+\frac{14}{5}', exp(5*x)/5 - exp(-x) + R(14, 5), 'eq'), O(r'y=\frac{1}{5}e^{5x}-e^{-x}-\frac{14}{5}', exp(5*x)/5 - exp(-x) - R(14, 5), 'eq')],
  r"$y=\displaystyle\int(e^{5x}-e^{-x})dx=\frac15e^{5x}+e^{-x}+C$ ، و $y(0)=\frac15+1+C=2 \Rightarrow C=\frac45$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, exp(5*x) - exp(-x), 0, 2)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [p1] 2024s #6: P' = -0.42 e^(-0.06t), P(0) = 548 -> P(t); use 1: decay, a new context (the water stored in a dam in
# summer): W' = -0.8 e^(-0.04t), W(0) = 50; options = decimal slip in 0.8/0.04 (20 vs 2) x constant adjusted with
# e^0 = 1 or taken as the initial value
IndexQ('f7q29', U5[1], 'medium',
  F(r"في دراسة لتغيّر كمية الماء المخزّنة في أحد السدود خلال فصل الصيف، تبيّن أنّ كمية الماء $W(t)$ (بملايين الأمتار المكعبة) تتغيّر بمعدّل $W'(t)=«0»$ ، حيث $t$ الزمن بالأيام منذ بدء الدراسة. إذا كانت كمية الماء في السدّ عند بدء الدراسة $50$ مليون متر مكعب، فإنّ قاعدة الاقتران $W(t)$ هي:", (r'-0.8e^{-0.04t}', -R(4, 5)*exp(-R(4, 100)*t))),
  [O(r'W(t)=20e^{-0.04t}+30', 20*exp(-R(4, 100)*t) + 30, 'eq'), O(r'W(t)=20e^{-0.04t}+50', 20*exp(-R(4, 100)*t) + 50, 'eq'),
   O(r'W(t)=2e^{-0.04t}+48', 2*exp(-R(4, 100)*t) + 48, 'eq'), O(r'W(t)=2e^{-0.04t}+50', 2*exp(-R(4, 100)*t) + 50, 'eq')],
  r"$W(t)=\displaystyle\int-0.8e^{-0.04t}dt=\frac{-0.8}{-0.04}e^{-0.04t}+C=20e^{-0.04t}+C$ ، و $W(0)=20+C=50 \Rightarrow C=30$",
  truth=lambda vals: only(vals, lambda N_: ode_t_ok(N_, -R(4, 5)*exp(-R(4, 100)*t), 0, 50)),
  tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [v1] 2023 #12: v-t graph and the start x = 3 -> the final position; use 1, a new shape: backward motion at 2 m/s, slowing
# to rest at t = 2, at rest for one second, then a forward triangle up to 4 m/s (area -3 below, +6 above), start x = 5;
# options = displacement or distance x start added or not (8, 14, 3, 9)
Q('f7q30', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة المتجهة – الزمن لجُسيم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,6]$. إذا بدأ الجُسيم حركته من $x=5$ عندما $t=0$ ، فإنّ الموقع النهائي للجُسيم هو:",
  [O('8', 8, units='m'), O('14', 14, units='m'), O('3', 3, units='m'), O('9', 9, units='m')],
  r"الإزاحة: $(4+2)-(2+1)=3\ \text{m}$ (المساحة فوق المحور ناقص المساحة تحته)، والموقع النهائي: $5+3=8\ \text{m}$",
  truth=5 + pw_integral(vt7, 0, 6), figure=figure('f7q30', vt5(vt7, 6, -2, 4), 4.0, 3.0), tag='الحركة من منحنى السرعة–الزمن'),
# [r1] 2026 #32: sin^2(kx)/cos^4(kx) = tan^2 sec^2; here a higher power, sin^4 3x/cos^6 3x = tan^4 3x sec^2 3x (u = tan 3x);
# options = the model's grid: coefficient 1/15 (divided by the chain factor 3 and the power 5) or 3/5 (multiplied by the
# chain factor) x tan vs sec
Q('f7q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin^{4}3x}{\cos^{6}3x}', sin(3*x)**4/cos(3*x)**6)),
  [A(r'\frac{1}{15}\tan^{5}3x+C', tan(3*x)**5/15), A(r'\frac{3}{5}\tan^{5}3x+C', R(3, 5)*tan(3*x)**5),
   A(r'\frac{1}{15}\sec^{5}3x+C', sec(3*x)**5/15), A(r'\frac{3}{5}\sec^{5}3x+C', R(3, 5)*sec(3*x)**5)],
  r"$\dfrac{\sin^43x}{\cos^63x}=\tan^43x\sec^23x$ ، و $u=\tan3x \Rightarrow du=3\sec^23x\,dx$: $\displaystyle\frac13\int u^4du=\frac{u^5}{15}=\frac{1}{15}\tan^53x+C$",
  truth=sin(3*x)**4/cos(3*x)**6, tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [d2] 2024 #8: the integral from 0 to 1 of 20x(1 - x)^3 by u = 1 - x; here 10x(1 - x)^4 (fourth power); options = the
# model's grid: sign (dx = -du with the limits not handled) x x = 1 - u or 1 + u
Q('f7q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'10x(1-x)^{4}', 10*x*(1 - x)**4)),
  [O(r'\frac{1}{3}', R(1, 3)), O(r'-\frac{1}{3}', -R(1, 3)), O(r'\frac{11}{3}', R(11, 3)), O(r'-\frac{11}{3}', -R(11, 3))],
  r"$u=1-x$ ، $du=-dx$ ، $x=1-u$ ، والحدود: $x=0\to u=1$ ، $x=1\to u=0$" "\n"
  r"$\displaystyle\int_0^1 10(1-u)u^4\,du=10\left(\frac15-\frac16\right)=\frac13$",
  truth=integrate(10*x*(1 - x)**4, (x, 0, 1)), tag='التكامل المحدود بالتعويض'),
# [f2] 2024 #9: 4/((x - 2)(x + 2)); use 2: the fake ln of the denominator among the options, here 12/((x - 1)(x + 5)) ->
# 2 ln|x - 1| - 2 ln|x + 5|; options = the model's: B's sign slip (the sum of the logs), ln of the expanded denominator
# times 12 or times 6 (as if the numerator were its derivative)
Q('f7q33', U5[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{12}{(x-1)(x+5)}', 12/((x - 1)*(x + 5)))),
  [A(r'2\ln\left|x-1\right|-2\ln\left|x+5\right|+C', 2*log(x - 1) - 2*log(x + 5)), A(r'2\ln\left|x-1\right|+2\ln\left|x+5\right|+C', 2*log(x - 1) + 2*log(x + 5)),
   A(r'12\ln\left|x^{2}+4x-5\right|+C', 12*log(x**2 + 4*x - 5)), A(r'6\ln\left|x^{2}+4x-5\right|+C', 6*log(x**2 + 4*x - 5))],
  r"$\dfrac{12}{(x-1)(x+5)}=\dfrac{A}{x-1}+\dfrac{B}{x+5}$: عند $x=1$: $12=6A \Rightarrow A=2$ ، وعند $x=-5$: $12=-6B \Rightarrow B=-2$" "\n"
  r"الناتج: $2\ln|x-1|-2\ln|x+5|+C$",
  truth=12/((x - 1)*(x + 5)), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h6] 2023 #11: the integral from 0 to 1 of x 4^x by parts; here base 10 (bases 2-5 are published); options = the model's
# grid: sign of the second part x the lower-limit term 10^0 = 1 kept (9) or forgotten (10)
Q('f7q34', U5[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'x\,10^{x}', x*10**x)),
  [O(r'\frac{10\ln 10-9}{(\ln 10)^{2}}', (10*log(10) - 9)/log(10)**2), O(r'\frac{10\ln 10+9}{(\ln 10)^{2}}', (10*log(10) + 9)/log(10)**2),
   O(r'\frac{10\ln 10-10}{(\ln 10)^{2}}', (10*log(10) - 10)/log(10)**2), O(r'\frac{10\ln 10+10}{(\ln 10)^{2}}', (10*log(10) + 10)/log(10)**2)],
  r"بالأجزاء: $u=x$ ، $dv=10^x\,dx \Rightarrow v=\dfrac{10^x}{\ln10}$" "\n"
  r"$\displaystyle\int_0^1x\,10^xdx=\left[\frac{x\,10^x}{\ln10}\right]_0^1-\left[\frac{10^x}{(\ln10)^2}\right]_0^1=\frac{10}{\ln10}-\frac{10-1}{(\ln10)^2}=\frac{10\ln10-9}{(\ln10)^2}$",
  truth=integrate(x*10**x, (x, 0, 1)), tag='التكامل المحدود بالأجزاء'),
# [a1] 2026 #35: area under 4/x from x = 1 to x = a equals 12 -> a = e^3; use 3: k/(x - h) from x = h + 1, here 2/(x + 3)
# from x = -2 (a shift to the left), area 8 -> a = e^4 - 3; options = powers of e: the shift not subtracted, ln 1 taken
# as 1 (e^5), the coefficient not divided (e^8)
Q('f7q35', U5[5], 'easy',
  F(r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»\ ,\ x>-3$ والمحور $x$ والمستقيمين: $x=-2\ ,\ x=a$ تساوي $8$ وحدات مربعة، فإنّ قيمة الثابت $a$ ، حيث $a>-2$ هي:", (r'\frac{2}{x+3}', 2/(x + 3))),
  [O(r'e^{4}-3', E**4 - 3), O(r'e^{4}', E**4), O(r'e^{5}-3', E**5 - 3), O(r'e^{8}-3', E**8 - 3)],
  r"$\displaystyle\int_{-2}^{a}\frac{2}{x+3}dx=2\ln(a+3)-2\ln1=2\ln(a+3)=8 \Rightarrow \ln(a+3)=4 \Rightarrow a=e^4-3$",
  truth=lambda: (lambda F_: solve(F_.subs(x, ap7) - F_.subs(x, -2) - 8, ap7)[0])(integrate(2/(x + 3), x)),
  tag='المساحة: إيجاد ثابت'),
# [a7] E (expected; essays 2023 Q2b: x^3 - 3x and y = x with two shaded loops; 2024 Q2b, 2024s Q2b), template 2025 #3:
# figure without numbers; use 2: a cubic and a line with two loops, here 2x^3 - 5x and 3x (meeting at x = -2, 0, 2, each
# loop 8); options = curves in the wrong order (-16), one loop only (8), a wrong intersection (-5x - 3x taken as -2x:
# x = 0, +-1, giving 7)
Q('f7q36', U5[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'2x^{3}-5x', 2*x**3 - 5*x), (r'3x', 3*x)),
  [O('16', 16), O('-16', -16), O('8', 8), O('7', 7)],
  r"التقاطع: $2x^3-5x=3x \Rightarrow 2x(x^2-4)=0 \Rightarrow x=-2,\ 0,\ 2$ ، والمنطقتان متطابقتان (الشكل متماثل حول نقطة الأصل)" "\n"
  r"$\displaystyle\int_0^2\big(3x-(2x^3-5x)\big)dx=\int_0^2(8x-2x^3)\,dx=16-8=8$ ، والمساحة الكلية $2\times8=16$",
  truth=lambda: (lambda rs: sum(Abs(integrate(2*x**3 - 8*x, (x, rs[i_], rs[i_ + 1]))) for i_ in range(len(rs) - 1)))(sorted(solve(Eq(2*x**3 - 5*x, 3*x), x))),
  figure=figure('f7q36', bare_area([(2*x**3 - 5*x, '#1f5fbf'), (3*x, '#c0392b')], [(2*x**3 - 5*x, 3*x, -2, 0), (3*x, 2*x**3 - 5*x, 0, 2)],
                                   (-2.7, 2.7), (-8.5, 8.5), labels=[(-1.45, 3.8, r'$f(x)$', '#1f5fbf'), (0.95, 4.2, r'$g(x)$', '#c0392b')]), 3.6, 3.6),
  tag='المساحة بين منحنيين متقاطعين'),
# [e6] 2025 #12: dy/dx = ((linear) trig y)^2/(linear) through a point (a product with a cancelling factor); here
# ((x - 2) sin y)^2/(x - 2) = (x - 2) sin^2 y through (4, pi/4) -> -cot y; options = the model's grid: -cot y vs tan y
# (csc^2 integrated as sec^2) x sign of the constant (each row with the constant its own working gives)
IndexQ('f7q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $\left(4,\,\frac{\pi}{4}\right)$ هو:", (r'\frac{\left((x-2)\sin y\right)^{2}}{x-2}', ((x - 2)*sin(y))**2/(x - 2))),
  [O(r'-\cot y=\frac{x^{2}}{2}-2x-1', -cot(y) - x**2/2 + 2*x + 1, 'rel'), O(r'-\cot y=\frac{x^{2}}{2}-2x+1', -cot(y) - x**2/2 + 2*x - 1, 'rel'),
   O(r'\tan y=\frac{x^{2}}{2}-2x+1', tan(y) - x**2/2 + 2*x - 1, 'rel'), O(r'\tan y=\frac{x^{2}}{2}-2x-1', tan(y) - x**2/2 + 2*x + 1, 'rel')],
  r"$\dfrac{dy}{dx}=(x-2)\sin^2y \Rightarrow \csc^2y\,dy=(x-2)\,dx \Rightarrow -\cot y=\dfrac{x^2}{2}-2x+C$" "\n"
  r"عند $\left(4,\frac{\pi}{4}\right)$: $-1=8-8+C \Rightarrow C=-1$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, ((x - 2)*sin(y))**2/(x - 2), 4, pi/4)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v1b] 2026r #13: the midpoint N and one end A -> the other end B = 2N - A; second use: N has an unknown coordinate and B
# lies in the xz plane (y_B = 0 at once, k = -2 found on the way; one step per coordinate); options = 2N - A, A - 2N,
# 2A - N, and A - 2N in one component (z)
Q('f7q38', U6[1], 'easy',
  r"إذا كانت $N(2,\,k,\,-1)$ نقطة منتصف $\overline{AB}$ ، حيث $A(5,\,-4,\,3)$ ، وكانت النقطة $B$ تقع في المستوى $xz$ ، فإنّ إحداثيات النقطة $B$ هي:",
  [pt_opt(-1, 0, -5), pt_opt(1, 0, 5), pt_opt(8, 0, 7), pt_opt(-1, 0, 5)],
  r"$B=2N-A$: $x_B=2(2)-5=-1$ ، و $z_B=2(-1)-3=-5$ ، و $y_B=0$ لأنّ $B$ في المستوى $xz$ (ومنه $k=\dfrac{-4+0}{2}=-2$)",
  truth=lambda: (lambda s_: T3(V(s_[bx7], 0, s_[bz7])))(solve([(5 + bx7)/2 - 2, (-4 + 0)/2 - k7, (3 + bz7)/2 + 1], [bx7, k7, bz7], dict=True)[0]),
  tag='المتجهات: منتصف قطعة مستقيمة'),
# [v4a] 2026r #15: 2u - 3v in components; use 1: two vectors, here 3u - 2v with a zero component in u; options = the
# model's component sign variants: all reversed (2v - 3u), the third component reversed (0 - 2(-5) taken as -10), the
# first component reversed (8 - 6 for 6 - 8)
Q('f7q39', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 2,\,-1,\,0\rangle$ ، و $\vec{\mathbf{v}}=\langle 4,\,3,\,-5\rangle$ ، فإنّ $3\vec{\mathbf{u}}-2\vec{\mathbf{v}}$ تساوي:",
  [vec_opt(-2, -9, 10), vec_opt(2, 9, -10), vec_opt(-2, -9, -10), vec_opt(2, -9, 10)],
  r"$3\vec{\mathbf{u}}-2\vec{\mathbf{v}}=\langle 6-8,\ -3-6,\ 0+10\rangle=\langle -2,\,-9,\,10\rangle$",
  truth=T3(3*V(2, -1, 0) - 2*V(4, 3, -5)), tag='العمليات على المتجهات'),
# [v5] 2025s #15: the displacement vector from C to A with a double negative in one component; use 2: no context, from D
# to E (4 - (-5) in y); options = E - D, D - E (order reversed), the double negative slipped in y (4 - 5 = -1), and D - E
# with its own double negative slipped (x: 3 - (-1) taken as 2)
Q('f7q40', U6[1], 'easy',
  r"إذا كانت: $D(3,\,-5,\,2)\ ,\ E(-1,\,4,\,7)$ ، فإنّ متجه الإزاحة من النقطة $D$ إلى النقطة $E$ هو:",
  [vec_opt(-4, 9, 5), vec_opt(4, -9, -5), vec_opt(-4, -1, 5), vec_opt(2, -9, -5)],
  r"$\overrightarrow{DE}=E-D=\langle -1-3,\ 4-(-5),\ 7-2\rangle=\langle -4,\,9,\,5\rangle$",
  truth=T3(V(-1, 4, 7) - V(3, -5, 2)), tag='المتجهات: متجه الإزاحة'),
# [v12] 2023s #14: a point with one zero coordinate in a coordinate plane; here which of four points lies in the yz plane;
# options = the same numbers placed in the three planes (the zero as x, y or z)
IndexQ('f7q41', U6[1], 'easy',
  r"أيُّ النقاط الآتية تقع في المستوى $yz$؟",
  [pt_opt(0, 4, -7), pt_opt(4, 0, -7), pt_opt(4, -7, 0), pt_opt(-7, 0, 4)],
  r"النقاط الواقعة في المستوى $yz$ يكون الإحداثي $x$ لها صفرًا، وهذا متحقّق في النقطة $(0,\,4,\,-7)$ فقط.",
  truth=lambda vals: only(vals, lambda p_: p_[0] == 0), tag='نقطة في مستوى إحداثي'),
# [L2] 2024s #19: a point whose coordinates all contain the unknown lies on a line; use 2: here (2a - 1, a + 3, -3a) on
# <-5, -2, 3> + t<1, 1, -1> (a = 1, t = 6); options = a, the parameter t, t = a + 1 (the -2 moved without its sign
# change: a = -3), t taken equal to a (a = -4)
Q('f7q42', U6[2], 'medium',
  r"إذا كانت النقطة $(2a-1,\,a+3,\,-3a)$ تقع على المستقيم: $\vec{\mathbf{r}}=\langle -5,\,-2,\,3\rangle+t\langle 1,\,1,\,-1\rangle$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('1', 1), O('6', 6), O('-3', -3), O('-4', -4)],
  r"من المركبة $y$: $a+3=-2+t \Rightarrow t=a+5$ ، ومن المركبة $x$: $2a-1=-5+(a+5)=a \Rightarrow a=1$ (ومنه $t=6$)" "\n"
  r"تحقّق من المركبة $z$: $-3(1)=-3$ و $3-6=-3$ ✔",
  truth=lambda: solve(list(V(2*a - 1, a + 3, -3*a) - V(-5, -2, 3) - t*V(1, 1, -1)), [a, t], dict=True)[0][a],
  tag='نقطة على مستقيم وإيجاد ثابت'),
# [L6] 2026r #20: the distance from P to a line when the foot F is given; use 2: an integer answer, worded as the shortest
# distance, PF = <6, -2, 3> -> 7; options = |PF| or |PF|^2 x the double negative 4 - (-2) right or slipped (4 - 2: sqrt 17)
Q('f7q43', U6[2], 'medium',
  r"إذا كانت $P(-2,\,5,\,1)$ نقطة غير واقعة على المستقيم $l$ ، وكانت $F(4,\,3,\,4)$ مسقط العمود من النقطة $P$ على المستقيم $l$ ، فإنّ أقصر مسافة بين النقطة $P$ والمستقيم $l$ (بوحدات الطول) هي:",
  [O('7', 7), O('49', 49), O(r'\sqrt{17}', sqrt(17)), O('17', 17)],
  r"$\overrightarrow{PF}=\langle 4+2,\ 3-5,\ 4-1\rangle=\langle 6,\,-2,\,3\rangle$ ، و $|\overrightarrow{PF}|=\sqrt{36+4+9}=\sqrt{49}=7$",
  truth=(V(4, 3, 4) - V(-2, 5, 1)).norm(), tag='بعد نقطة عن مستقيم'),
# [D1a] 2023 #19: perpendicular vectors, linear in the unknown; second use: the vectors with i, j, k; options = right, the
# sign lost when moving -18, a sign slip in one product ((-1)(6) taken as +6: c = 1), first components equated (2c = 3)
Q('f7q44', U6[3], 'easy',
  r"إذا كان المتجهان: $\vec{\mathbf{u}}=2c\hat{i}+3\hat{j}-\hat{k}$ ، $\vec{\mathbf{v}}=3\hat{i}-4\hat{j}+6\hat{k}$ متعامدين، فإنّ قيمة الثابت $c$ هي:",
  [O('3', 3), O('-3', -3), O('1', 1), O(r'\frac{3}{2}', R(3, 2))],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=0$: $(2c)(3)+(3)(-4)+(-1)(6)=6c-12-6=0 \Rightarrow 6c=18 \Rightarrow c=3$",
  truth=solve(V(2*cc7, 3, -1).dot(V(3, -4, 6)), cc7)[0], tag='التعامد وإيجاد ثوابت'),
# [D10] E (expected; the book: properties of the dot product, a . a = |a|^2), template 2026 #43 (a dot product built from
# given vectors): |a - b| from |a| = 4, |b| = 1, a . b = -2; options = the cross term with its sign (sqrt 21), forgotten
# (sqrt 17), with the wrong sign (sqrt 13), not doubled (sqrt 19)
Q('f7q45', U6[3], 'medium',
  r"إذا كان: $|\vec{\mathbf{a}}|=4$ ، $|\vec{\mathbf{b}}|=1$ ، $\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=-2$ ، فإنّ $|\vec{\mathbf{a}}-\vec{\mathbf{b}}|$ يساوي:",
  [O(r'\sqrt{21}', sqrt(21)), O(r'\sqrt{17}', sqrt(17)), O(r'\sqrt{13}', sqrt(13)), O(r'\sqrt{19}', sqrt(19))],
  r"$|\vec{\mathbf{a}}-\vec{\mathbf{b}}|^2=(\vec{\mathbf{a}}-\vec{\mathbf{b}})\cdot(\vec{\mathbf{a}}-\vec{\mathbf{b}})=|\vec{\mathbf{a}}|^2-2\,\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}+|\vec{\mathbf{b}}|^2=16-2(-2)+1=21$ ، إذن $|\vec{\mathbf{a}}-\vec{\mathbf{b}}|=\sqrt{21}$",
  truth=(V(4, 0, 0) - V(-R(1, 2), sqrt(3)/2, 0)).norm(), tag='خصائص الضرب القياسي'),
# ---------------- unit 7
# [G1] 2026r #21: trials until the first success in a context; use 4: P(X = 2) with a fraction (an old generator started
# until it runs, p = 2/5); options = q p, p (X = 1), q^2 p (X = 3), q (p forgotten)
Q('f7q46', U7[1], 'easy',
  r"يحاول مزارع تشغيل مولّد كهربائي قديم مرّة تلو الأخرى، على أن يتوقّف عند أوّل محاولة يعمل فيها المولّد. إذا كان احتمال أن يعمل المولّد في المحاولة الواحدة هو $\frac{2}{5}$ ، فإنّ احتمال أن يتوقّف المزارع بعد محاولتين بالضبط هو:",
  [O(r'\frac{6}{25}', R(6, 25)), O(r'\frac{2}{5}', R(2, 5)), O(r'\frac{18}{125}', R(18, 125)), O(r'\frac{3}{5}', R(3, 5))],
  r"$X\sim Geo\left(\frac25\right)$: يتوقّف بعد محاولتين إذا فشلت الأولى ونجحت الثانية: $P(X=2)=\left(\frac35\right)\left(\frac25\right)=\frac{6}{25}$",
  truth=geo(R(2, 5), 2), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B4] 2026r #22: n from E(X) and Var(X) (form 2); here E = 4, Var = 3.2 (p = 0.2, n = 20); options = n, E/(1 - p) (p and
# 1 - p swapped: 5), Var/p (16), E/(p(1 - p)) (25)
Q('f7q47', U7[1], 'medium',
  r"إذا كان: $X\sim B(n,\,p)$ ، وكان: $E(X)=4$ ، $\text{Var}(X)=3.2$ ، فإنّ قيمة $n$ هي:",
  [O('20', 20), O('5', 5), O('16', 16), O('25', 25)],
  r"$\dfrac{\text{Var}(X)}{E(X)}=1-p=\dfrac{3.2}{4}=0.8 \Rightarrow p=0.2$ ، و $np=4 \Rightarrow n=\dfrac{4}{0.2}=20$",
  truth=lambda: solve([nn7*pp7 - 4, nn7*pp7*(1 - pp7) - R(16, 5)], [nn7, pp7], dict=True)[0][nn7], tag='توزيع ذي الحدين: التوقع والتباين'),
# [N2] 2023 #24: P between mu - 2 sigma and mu + sigma by the empirical rule (figure); form 1: between mu - sigma and
# mu + 2 sigma, in a context (spring maximum temperatures, 18 C and 2.5 C); options = neighbouring band sums: the right three bands,
# mu +- 2 sigma, the right side only (mu to mu + 2 sigma), the upper limit ignored (P(X > mu - sigma) = 0.84)
Q('f7q48', U7[2], 'easy',
  r"تتوزّع درجات الحرارة العظمى في إحدى المدن خلال فصل الربيع توزيعًا طبيعيًّا وسطه الحسابي $18^\circ\text{C}$ وانحرافه المعياري $2.5^\circ\text{C}$. إذا اختير أحد أيام هذا الفصل عشوائيًّا، فإنّ احتمال أن تتراوح درجة الحرارة العظمى فيه بين $15.5^\circ\text{C}$ و $23^\circ\text{C}$ هو:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [D('0.815'), D('0.95'), D('0.475'), D('0.84')],
  r"$15.5=18-2.5=\mu-\sigma$ ، و $23=18+2(2.5)=\mu+2\sigma$ ، ومن الشكل: $0.34+0.34+0.135=0.815$",
  truth=emp(-1, 2), figure=figure('f7q48', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N5] 2025 #25: x from P(mu < X < x) with the table; use 3: P(48 < X < x) = 0.4332 for N(48, 25) (an exact table entry,
# z = 1.5); options = mu + z sigma, the z itself, z sigma (mu forgotten), mu + z sigma^2 (the variance used)
Q('f7q49', U7[2], 'medium',
  r"إذا كان: $X\sim N(48,\,25)$ ، وكان: $P(48<X<x)=0.4332$ ، فإنّ قيمة $x$ هي:",
  [D('55.5'), D('1.5'), D('7.5'), D('85.5')],
  r"$P(X<x)=0.5+0.4332=0.9332$ ، ومن الجدول $z=1.5$ ، إذن $x=\mu+z\sigma=48+1.5\times5=55.5$",
  truth=lambda: 48 + 5*zclosest(R(1, 2) + R(4332, 10000), ZS7),
  lead=ztable_note([49, 50], *ZS7), group=2, tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
# [N7] 2026 #50: sigma from the percentage above a value (the closest table entry below, two decimals); use 3: mu, from the percentage
# below a value with the variance in N(mu, 0.16) (iron rods: 13 % shorter than 50 cm, P(Z < z) = 0.87 -> the book's entry,
# the closest below: 1.12 (2026-12-08; the nearest, 1.13, gave the same rounded options)); options = 2x2 grid: x + z sigma
# or x - z sigma (the sign slip) x sigma or the variance 0.16 used
Q('f7q50', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(\mu,\,0.16)$ على أطوال القضبان الحديدية (بالسنتيمتر) التي تقطعها آلة في أحد المصانع. إذا كانت أطوال $13\%$ من القضبان تقلّ عن $50\ \text{cm}$ ، فإنّ قيمة $\mu$ (مُقرَّبًا إلى أقرب منزلتين عشريتين) هي:",
  [D('50.45', 'cm'), D('49.55', 'cm'), D('50.18', 'cm'), D('49.82', 'cm')],
  r"$P(X<50)=0.13$ ، فالقيمة $50$ أقلّ من الوسط، و $P(Z<z)=0.87$ أقرب قيمة أقلّ منها في الجدول $0.8686$ عند $z=1.12$" "\n"
  r"$\dfrac{50-\mu}{0.4}=-1.12 \Rightarrow \mu=50+1.12\times0.4=50.448\approx50.45\ \text{cm}$",
  truth=lambda: R(str(round(float(50 + R(4, 10)*zclosest(R(87, 100), ZS7)), 2))), tag='التوزيع الطبيعي: إيجاد الوسط الحسابي'),
]
