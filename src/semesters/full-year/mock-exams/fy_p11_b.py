"""Full-year mock paper 11, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap11 = Symbol('a', positive=True)                        # item 28: the parameter of the limits
cc11 = Symbol('c')                                       # item 44: the unknown component
pp11 = Symbol('pp', positive=True)                       # item 46: the success probability
nn11 = Symbol('nn', positive=True)                       # item 47: the number of trials
vt30_11 = [(0, 0), (1, 3), (2, 0), (3, -3), (5, -3), (6, 0)]   # item 30: a triangle above the axis, a longer trapezoid below it
q41_11 = {'P': (0, 0), 'Q': (5, 1), 'R': (2, 4)}         # item 41: a = PQ and b = PR leave the same corner, c = QR
a41_11, b41_11, c41_11 = (Matrix(q41_11['Q']) - Matrix(q41_11['P']), Matrix(q41_11['R']) - Matrix(q41_11['P']),
                          Matrix(q41_11['R']) - Matrix(q41_11['Q']))
ZS11 = (R(28, 100), R(12, 10), R(13, 10), R(14, 10), R(15, 10))  # the one table of items 49-50

B11 = [
# ---------------- unit 5
# [x6] 2025 #5: (e/2)^(2 - x) on [0, 2], ln(e/2) = 1 - ln 2; here the other form the directive names, (k/e)^x with no
# inner -1 (published: (e/2)^(2 - x), (e/3)^(1 - x), (5/e)^(2 - x)): (6/e)^x on [0, 2], ln(6/e) = ln 6 - 1 (the base 6
# is used nowhere else); options = the model's grid: the sign (ln(6/e) taken as 1 - ln 6) x the lower-limit value
# (6/e)^0 = 1 subtracted or added
Q('f11q26', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{2}«0»\,dx$ هي:", (r'\left(\frac{6}{e}\right)^{x}', (6/E)**x)),
  [O(r'\frac{36-e^{2}}{e^{2}\ln 6-e^{2}}', (36 - E**2)/(E**2*log(6) - E**2)), O(r'\frac{e^{2}-36}{e^{2}\ln 6-e^{2}}', (E**2 - 36)/(E**2*log(6) - E**2)),
   O(r'\frac{36+e^{2}}{e^{2}\ln 6-e^{2}}', (36 + E**2)/(E**2*log(6) - E**2)), O(r'\frac{36+e^{2}}{e^{2}-e^{2}\ln 6}', (36 + E**2)/(E**2 - E**2*log(6)))],
  r"$\ln\dfrac6e=\ln6-\ln e=\ln6-1$ ، و $\displaystyle\int_0^2\left(\frac6e\right)^xdx=\left[\frac{(6/e)^x}{\ln6-1}\right]_0^2=\frac{\frac{36}{e^2}-1}{\ln6-1}=\frac{36-e^2}{e^2\ln6-e^2}$",
  truth=ig((6/E)**x, (x, 0, 2)), tag='التكامل المحدود للاقتران الأسي'),
# [i2] 2026r #2: (sec^2 x + tan^2 x)/(sec^2 x - tan^2 x), the denominator equal to 1; here the sec/tan pair with larger
# coefficients above (published: sec^2 + tan^2 and 2tan^2 + sec^2 over sec/tan -> 3 tan x - 2x, csc^2 + cot^2 and 4csc^2 - cot^2
# over csc/cot; the first version, 4tan^2 - sec^2 -> 3 tan x - 4x, was too close to u5e14q1): (3tan^2 x + 2sec^2 x)/(sec^2 x - tan^2 x)
# = 5sec^2 x - 3; options = the model's grid: tan vs sec (the antiderivative of sec^2) x the sign of the x term (tan^2 x taken as sec^2 x + 1)
Q('f11q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3\tan^{2}x+2\sec^{2}x}{\sec^{2}x-\tan^{2}x}', (3*tan(x)**2 + 2*sec(x)**2)/(sec(x)**2 - tan(x)**2))),
  [A(r'5\tan x-3x+C', 5*tan(x) - 3*x), A(r'5\sec x-3x+C', 5*sec(x) - 3*x),
   A(r'5\tan x+3x+C', 5*tan(x) + 3*x), A(r'5\sec x+3x+C', 5*sec(x) + 3*x)],
  r"المقام $\sec^2x-\tan^2x=1$ ، والبسط: $3\tan^2x+2\sec^2x=3(\sec^2x-1)+2\sec^2x=5\sec^2x-3$" "\n"
  r"$\displaystyle\int\left(5\sec^2x-3\right)dx=5\tan x-3x+C$",
  truth=(3*tan(x)**2 + 2*sec(x)**2)/(sec(x)**2 - tan(x)**2), tag='تكامل باستعمال متطابقات فيثاغورس'),
# [g2] 2024 #3: integral from 0 to a of 1/(a + x/2), the parameter cancels; here the other form the directive names,
# k/(ka + x), with k = 5 (published: 1/(a + x/k) for k = 2, 3, 4 and 1/(a + 2x); 5/(5a + x) is none of them times a
# constant) on [0, 10a] (ratio 15a : 5a, answer 5 ln 3); options as the model = two constants (right, the numerator 5
# forgotten) and two expressions in a (the value at the lower limit alone, the value at the upper limit alone)
Q('f11q28', U5[1], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{10a}«0»\,dx\ ,\ a>0$ ، هي:", (r'\frac{5}{5a+x}', 5/(5*a + x))),
  [O(r'5\ln 3', 5*log(3)), O(r'\ln 3', log(3)), O(r'5\ln(5a)', 5*log(5*a)), O(r'5\ln(15a)', 5*log(15*a))],
  r"$\displaystyle\int\frac{5}{5a+x}dx=5\ln(5a+x)$ ، و $\left[5\ln(5a+x)\right]_0^{10a}=5\ln(15a)-5\ln(5a)=5\ln\dfrac{15a}{5a}=5\ln3$",
  truth=simplify(ig(5/(5*ap11 + x), (x, 0, 10*ap11))), tag='التكامل المحدود: ناتج لوغاريتمي'),
# [m2] 2023 #6: displacement from v = kt/(t^2 + c) (the ln form); second use (paper 14 takes the cosine form):
# v = -6t/(t^2 + 8) on [0, 4] (u = t^2 + 8, the ratio 24/8 = 3; published: -3t/(t^2 + 2), -10t/(t^2 + 9), 4t/(t^2 + 3),
# -4t/(t^2 + 1)) -> -3 ln 3; options = the grid of u5e10q5: sign (the distance, the positive twin, or the limits
# subtracted the wrong way) x the 1/2 from du = 2t dt kept or forgotten
Q('f11q29', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته المتجهة بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ سرعته المتجهة بالمتر لكل ثانية. إزاحة الجُسيم بالأمتار في الفترة $[0,\,4]$ تساوي:", (r'\frac{-6t}{t^{2}+8}', -6*t/(t**2 + 8))),
  [O(r'-3\ln 3', -3*log(3)), O(r'3\ln 3', 3*log(3)), O(r'-6\ln 3', -6*log(3)), O(r'6\ln 3', 6*log(3))],
  r"$u=t^2+8 \Rightarrow du=2t\,dt$ ، و $\displaystyle\int_0^4\frac{-6t}{t^2+8}\,dt=-3\Big[\ln(t^2+8)\Big]_0^4=-3(\ln24-\ln8)=-3\ln3$",
  truth=ig(-6*t/(t**2 + 8), (t, 0, 4)), tag='الحركة: الإزاحة من السرعة'),
# [v2] 2023s #12: v-t graph, the start given -> the total distance; second use (paper 12 takes the 2024s #12 form), a
# new shape: a triangle above the axis on [0, 2] (peak 3) and a longer trapezoid below it on [2, 6] (v = -3 on [3, 5]),
# so the displacement is negative (f10q30, f3q30, n8q14, u5e11q5, u5e12q5 all end with a positive displacement);
# start x = 8; options = distance (12), the areas subtracted (6), the final position (8 - 6 = 2), the area above the
# axis only (3)
Q('f11q30', U5[1], 'medium',
  r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى السرعة المتجهة – الزمن لجسم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,6]$. إذا بدأ الجسم الحركة من $x=8$ عندما $t=0$ ، فإنّ المسافة الكلية التي قطعها الجسم في هذه الفترة هي:",
  [O('12', 12, units='m'), O('6', 6, units='m'), O('2', 2, units='m'), O('3', 3, units='m')],
  r"فوق محور $t$: مثلث على $[0,2]$ مساحته $\frac12\times2\times3=3$ ، وتحته شبه منحرف على $[2,6]$ مساحته $\frac{4+2}{2}\times3=9$" "\n"
  r"المسافة: $3+9=12\ \text{m}$ (الموقع الابتدائي لا يدخل في المسافة)",
  truth=pw_integral(vt30_11, 0, 6, absolute=True), figure=figure('f11q30', vt5(vt30_11, 6, -3, 3), 4.0, 3.0),
  tag='الحركة من منحنى السرعة–الزمن'),
# [q1] 2026 #31: x^5 (1 + 1/x)^5 = (x + 1)^5, then the power rule; here the other form the directive names,
# x^n (c - 1/x)^n = (cx - 1)^n: x^4 (2 - 1/x)^4 = (2x - 1)^4 (published: (x + c)^n only, c = 1, 2, 3, -1, -2, -3);
# options = 2x2 grid: the inner factor 2 divided out or forgotten x the power raised (5) or not (4)
Q('f11q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x^{4}\left(2-\frac{1}{x}\right)^{4}', x**4*(2 - 1/x)**4)),
  [A(r'\frac{1}{10}(2x-1)^{5}+C', (2*x - 1)**5/10), A(r'\frac{1}{5}(2x-1)^{5}+C', (2*x - 1)**5/5),
   A(r'\frac{1}{8}(2x-1)^{4}+C', (2*x - 1)**4/8), A(r'\frac{1}{4}(2x-1)^{4}+C', (2*x - 1)**4/4)],
  r"$x^4\left(2-\frac1x\right)^4=\left(x\left(2-\frac1x\right)\right)^4=(2x-1)^4$ ، إذن التكامل: $\dfrac{(2x-1)^5}{5\times2}+C=\dfrac1{10}(2x-1)^5+C$",
  truth=x**4*(2 - 1/x)**4, tag='التكامل بالتعويض بعد التبسيط'),
# [q3] 2025s #8: (x^2 - 2x + 1)^3/x^8 = (1 - 1/x)^6/x^2, u = 1 - 1/x; here the square of 3x + 1 with k = 2 (published:
# (x - 1)^2 with k = 3, (x + 1)^2 with k = 2 and 4, (2x - 1)^2 with k = 3): (9x^2 + 6x + 1)^2/x^6 = (3 + 1/x)^4/x^2,
# u = 3 + 1/x (du = -dx/x^2, no constant factor, as in the model); options = sign (du) x power raised (5) or not (4)
Q('f11q32', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{(9x^{2}+6x+1)^{2}}{x^{6}}', (9*x**2 + 6*x + 1)**2/x**6)),
  [A(r'-\frac{1}{5}\left(3+\frac{1}{x}\right)^{5}+C', -(3 + 1/x)**5/5), A(r'\frac{1}{5}\left(3+\frac{1}{x}\right)^{5}+C', (3 + 1/x)**5/5),
   A(r'-\frac{1}{4}\left(3+\frac{1}{x}\right)^{4}+C', -(3 + 1/x)**4/4), A(r'\frac{1}{4}\left(3+\frac{1}{x}\right)^{4}+C', (3 + 1/x)**4/4)],
  r"$9x^2+6x+1=(3x+1)^2$ ، إذن $\dfrac{(3x+1)^4}{x^6}=\dfrac{(3x+1)^4}{x^4}\cdot\dfrac1{x^2}=\left(3+\dfrac1x\right)^4\dfrac1{x^2}$" "\n"
  r"$u=3+\dfrac1x \Rightarrow du=-\dfrac{1}{x^2}\,dx$: $\displaystyle-\int u^4\,du=-\frac{u^5}{5}+C=-\frac15\left(3+\frac1x\right)^5+C$",
  truth=(9*x**2 + 6*x + 1)**2/x**6, tag='التكامل بالتعويض'),
# [f1] 2026 #33: (x^2 + 3)/(x^3 + x) = 3/x - 2x/(x^2 + 1); second use (paper 17 takes the x^3 + bx form): a denominator
# that factors by grouping, as the 2025 essay (published: (x - 1)(x^2 + 4), (x + 2)(x^2 + 1)): x^3 - 2x^2 + 3x - 6 =
# (x - 2)(x^2 + 3), A = 3, B = 4 (a multiple of 2x, no constant, as in the model; the second term positive here);
# options = the model's grid: which ln carries which coefficient x sign of the second term
Q('f11q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{7x^{2}-8x+9}{x^{3}-2x^{2}+3x-6}', (7*x**2 - 8*x + 9)/(x**3 - 2*x**2 + 3*x - 6))),
  [A(r'3\ln|x-2|+2\ln(x^{2}+3)+C', 3*log(x - 2) + 2*log(x**2 + 3)), A(r'3\ln|x-2|-2\ln(x^{2}+3)+C', 3*log(x - 2) - 2*log(x**2 + 3)),
   A(r'2\ln|x-2|+3\ln(x^{2}+3)+C', 2*log(x - 2) + 3*log(x**2 + 3)), A(r'2\ln|x-2|-3\ln(x^{2}+3)+C', 2*log(x - 2) - 3*log(x**2 + 3))],
  r"$x^3-2x^2+3x-6=x^2(x-2)+3(x-2)=(x-2)(x^2+3)$ ، و $\dfrac{7x^2-8x+9}{(x-2)(x^2+3)}=\dfrac{A}{x-2}+\dfrac{Bx+D}{x^2+3}$" "\n"
  r"عند $x=2$: $21=7A \Rightarrow A=3$ ، ومعامل $x^2$: $7=A+B \Rightarrow B=4$ ، والحدّ الثابت: $9=3A-2D \Rightarrow D=0$" "\n"
  r"$\displaystyle\int\left(\frac{3}{x-2}+\frac{4x}{x^2+3}\right)dx=3\ln|x-2|+2\ln(x^2+3)+C$",
  truth=(7*x**2 - 8*x + 9)/(x**3 - 2*x**2 + 3*x - 6), tag='التكامل بالكسور الجزئية: عامل تربيعي'),
# [h4] 2023 #10: 5x cos 5x by parts; here k = 1/2: (x/2) cos(x/2) (u = x, v = sin(x/2); published: k = 5, 6, 4, 3 and
# 4x sin 2x, all with a whole k); options = the model's grid: sin and cos swapped in both terms (v taken as cos(x/2),
# carried through) x sign of the second term
Q('f11q34', U5[4], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x}{2}\cos\frac{x}{2}', x/2*cos(x/2))),
  [A(r'x\sin\frac{x}{2}+2\cos\frac{x}{2}+C', x*sin(x/2) + 2*cos(x/2)), A(r'x\sin\frac{x}{2}-2\cos\frac{x}{2}+C', x*sin(x/2) - 2*cos(x/2)),
   A(r'x\cos\frac{x}{2}-2\sin\frac{x}{2}+C', x*cos(x/2) - 2*sin(x/2)), A(r'x\cos\frac{x}{2}+2\sin\frac{x}{2}+C', x*cos(x/2) + 2*sin(x/2))],
  r"بالأجزاء: $u=x$ ، $dv=\frac12\cos\frac x2\,dx \Rightarrow v=\sin\frac x2$" "\n"
  r"$\displaystyle\int\frac x2\cos\frac x2\,dx=x\sin\frac x2-\int\sin\frac x2\,dx=x\sin\frac x2+2\cos\frac x2+C$",
  truth=x/2*cos(x/2), tag='التكامل بالأجزاء'),
# [a5] 2026r #8: area under x e^(x^2) between x = 0 and x = 2 (substitution, the 1/2); here the third form the directive
# names, x sqrt(x^2 + c) (published: x e^(x^2), x e^(2x^2), x e^(x^2 - 1), x/(x^2 + 2)): x sqrt(x^2 + 9) between x = 0
# and x = 4 (u = x^2 + 9 from 9 to 25); options = the model's grid: the 1/2 present or not (1/3 vs 2/3 before the
# bracket) x the lower value 27 subtracted or added
Q('f11q35', U5[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين مُنحنى الاقتران: $y=«0»$ والمحور $x$ والمستقيمين: $x=0\ ,\ x=4$ هي:", (r'x\sqrt{x^{2}+9}', x*sqrt(x**2 + 9))),
  [O(r'\frac{98}{3}', R(98, 3)), O(r'\frac{196}{3}', R(196, 3)), O(r'\frac{152}{3}', R(152, 3)), O(r'\frac{304}{3}', R(304, 3))],
  r"$u=x^2+9 \Rightarrow du=2x\,dx$ ، والحدود: $x=0\to u=9$ ، $x=4\to u=25$" "\n"
  r"$\displaystyle\int_0^4x\sqrt{x^2+9}\,dx=\frac12\int_9^{25}u^{\frac12}\,du=\frac12\cdot\frac23\Big[u^{\frac32}\Big]_9^{25}=\frac13(125-27)=\frac{98}{3}$",
  truth=ig(x*sqrt(x**2 + 9), (x, 0, 4)), tag='المساحة بين منحنى والمحور x'),
# [a6] 2026 #36: volume of sqrt(ln x) up to x = e^2, the lower limit 1 (ln x = 0) not printed; second use (papers 14 and
# 15 take the others), a direct integral by substitution with the model's line x = e^2 (published: ln x, x^n ln x,
# x e^x, (x - 1)e^x, x sin x, x - 1/x, 1/x - 1/x^2, x ln x - 2x, e^(2x) - 1): f(x) = sqrt(ln x / x), the lower limit 1
# from ln x = 0, u = ln x from 0 to 2; options = 2x2: the limits changed to u or kept as 1 and e^2 x the 1/2 of u^2/2
# present or forgotten
Q('f11q36', U5[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=e^{2}$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{\frac{\ln x}{x}}', sqrt(log(x)/x))),
  [O(r'2\pi', 2*pi), O(r'4\pi', 4*pi), O(r'\frac{\pi(e^{4}-1)}{2}', pi*(E**4 - 1)/2), O(r'\pi(e^{4}-1)', pi*(E**4 - 1))],
  r"حدّ التكامل السفلي: $\dfrac{\ln x}{x}=0 \Rightarrow \ln x=0 \Rightarrow x=1$" "\n"
  r"$V=\pi\displaystyle\int_1^{e^2}\frac{\ln x}{x}\,dx$ ، و $u=\ln x \Rightarrow du=\dfrac{dx}{x}$ ، والحدود: $x=1\to u=0$ ، $x=e^2\to u=2$" "\n"
  r"$V=\pi\displaystyle\int_0^2u\,du=\pi\left[\frac{u^2}{2}\right]_0^2=2\pi$",
  truth=pi*ig(log(x)/x, (x, solve(log(x)/x, x)[0], E**2)),
  figure=figure('f11q36', vol_fig(sqrt(log(x)/x), 1, E**2, 8.7, (-0.7, 9.4), (-0.12, 0.95), r'$x=e^{2}$', (8.05, 0.6)), 3.6, 2.8),
  tag='الحجوم الدورانية من الشكل'),
# [e1] 2026 #37: dy/dx = 1/(sin^2 x cos^2 y), separable, power reduction on the y side; second use (paper 12 takes the
# first): the pair cos x and sin^2 y (published pairs: csc^2 x and cos^2 y (model), csc x cot x and cos^2 y, sec^2 x and
# cos^2 y, csc^2 x and sin^2 y, sec x tan x and sin^2 y, sin x and cos^2 y, sec^2 x and sin^2 y); options = the model's
# grid: 1/4 vs 1/2 on sin 2y (the chain factor 1/2 of the integral of cos 2y forgotten) x the sign of the x side (the
# integral of cos x taken as -sin x)
IndexQ('f11q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ هو:", (r'\frac{\cos x}{\sin^{2}y}', cos(x)/sin(y)**2)),
  [O(r'\frac{1}{2}y-\frac{1}{4}\sin 2y=\sin x+C', y/2 - sin(2*y)/4 - sin(x) - Cc, 'rel'), O(r'\frac{1}{2}y-\frac{1}{4}\sin 2y=-\sin x+C', y/2 - sin(2*y)/4 + sin(x) - Cc, 'rel'),
   O(r'\frac{1}{2}y-\frac{1}{2}\sin 2y=\sin x+C', y/2 - sin(2*y)/2 - sin(x) - Cc, 'rel'), O(r'\frac{1}{2}y-\frac{1}{2}\sin 2y=-\sin x+C', y/2 - sin(2*y)/2 + sin(x) - Cc, 'rel')],
  r"$\sin^2y\,dy=\cos x\,dx$ ، و $\sin^2y=\dfrac{1-\cos2y}{2}$ ، إذن $\dfrac12y-\dfrac14\sin2y=\sin x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, cos(x)/sin(y)**2)), tag='المعادلات التفاضلية: الحل العام'),
# ---------------- unit 6
# [v4b] 2025s #14: a combination in i, j, k with a vanishing component; here a - 3b with the i component vanishing
# (-6 - 3(-2) = 0; published: 2u - v with k, 3f - g with j, 2f - g; 3u - 2v and 2u - 3v are asked without a vanishing
# component in f7q39 and n7q20); options = the vanishing component kept (0) or slipped (-6 - 6 = -12, the double
# negative) x sign of the rest (3b - a)
Q('f11q38', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{a}}=-6\hat{i}+2\hat{j}+5\hat{k}$ ، $\vec{\mathbf{b}}=-2\hat{i}+3\hat{j}+\hat{k}$ ، فإنّ $\vec{\mathbf{a}}-3\vec{\mathbf{b}}$ هو:",
  [ijk_opt(0, -7, 2), ijk_opt(0, 7, -2), ijk_opt(-12, -7, 2), ijk_opt(12, 7, -2)],
  r"$3\vec{\mathbf{b}}=-6\hat{i}+9\hat{j}+3\hat{k}$" "\n"
  r"$\vec{\mathbf{a}}-3\vec{\mathbf{b}}=\big(-6-(-6)\big)\hat{i}+(2-9)\hat{j}+(5-3)\hat{k}=-7\hat{j}+2\hat{k}$",
  truth=T3(V(-6, 2, 5) - 3*V(-2, 3, 1)), tag='العمليات على المتجهات'),
# [v5] 2025s #15: the displacement vector between two points with a double negative in one component; use 2, no context
# (paper 14 takes the context), from M to N (z: -1 - (-6) = 5); options = N - M, M - N (order reversed), the double
# negative slipped in z (-1 - 6 = -7), and M - N with its own double negative slipped in x (4 - 2 = 2)
Q('f11q39', U6[1], 'easy',
  r"إذا كانت: $M(4,\,1,\,-6)\ ,\ N(-2,\,3,\,-1)$ ، فإنّ متجه الإزاحة من النقطة $M$ إلى النقطة $N$ هو:",
  [vec_opt(-6, 2, 5), vec_opt(6, -2, -5), vec_opt(-6, 2, -7), vec_opt(2, -2, -5)],
  r"$\overrightarrow{MN}=N-M=\langle -2-4,\ 3-1,\ -1-(-6)\rangle=\langle -6,\,2,\,5\rangle$",
  truth=T3(V(-2, 3, -1) - V(4, 1, -6)), tag='المتجهات: متجه الإزاحة'),
# [v10] 2025 #14: the unit vector in the direction of GH from two points; here S, T with |ST| = 11 (<2, -6, 9>;
# published: 13 and 9); options = the grid of n7q21: normalised or not x ST or TS
Q('f11q40', U6[1], 'easy',
  r"إذا كانت: $S(-1,\,5,\,-3)$ ، $T(1,\,-1,\,6)$ ، فإنّ متجه الوحدة في اتجاه $\overrightarrow{ST}$ هو:",
  [vec_opt(R(2, 11), -R(6, 11), R(9, 11)), vec_opt(-R(2, 11), R(6, 11), -R(9, 11)), vec_opt(2, -6, 9), vec_opt(-2, 6, -9)],
  r"$\overrightarrow{ST}=\langle 1+1,\ -1-5,\ 6+3\rangle=\langle 2,\,-6,\,9\rangle$ ، و $|\overrightarrow{ST}|=\sqrt{4+36+81}=11$" "\n"
  r"متجه الوحدة: $\dfrac1{11}\langle 2,\,-6,\,9\rangle=\left\langle \dfrac2{11},\,-\dfrac6{11},\,\dfrac9{11}\right\rangle$",
  truth=T3((V(1, -1, 6) - V(-1, 5, -3))/(V(1, -1, 6) - V(-1, 5, -3)).norm()), tag='متجه الوحدة'),
# [v13] 2023s #16: arrows around a figure -> which relation is right; here three arrows around a triangle, two of them
# leaving the same corner (a and b from one vertex, c joining their heads: a + c = b; published: a closed loop (n6q21),
# two paths around a quadrilateral (f10q41)); options = the right relation c = b - a and three with a sign flipped:
# c = a - b (the subtraction in the wrong order), c = a + b (a and b read as head to tail), c = -a - b (the three
# arrows read as a closed loop)
IndexQ('f11q41', U6[1], 'medium',
  r"معتمدًا على الشكل الآتي الذي يُمثّل كلًّا من المتجهات $\vec{\mathbf{a}},\ \vec{\mathbf{b}},\ \vec{\mathbf{c}}$ ، أيّ من الآتية يُمثّل علاقة صحيحة بين المتجهات؟",
  [T(r"$\vec{\mathbf{c}}=\vec{\mathbf{b}}-\vec{\mathbf{a}}$", T3(c41_11 - b41_11 + a41_11)),
   T(r"$\vec{\mathbf{c}}=\vec{\mathbf{a}}-\vec{\mathbf{b}}$", T3(c41_11 - a41_11 + b41_11)),
   T(r"$\vec{\mathbf{c}}=\vec{\mathbf{a}}+\vec{\mathbf{b}}$", T3(c41_11 - a41_11 - b41_11)),
   T(r"$\vec{\mathbf{c}}=-\vec{\mathbf{a}}-\vec{\mathbf{b}}$", T3(c41_11 + a41_11 + b41_11))],
  r"السهمان $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ يبدآن من الرأس نفسه، والسهم $\vec{\mathbf{c}}$ يبدأ من رأس $\vec{\mathbf{a}}$ وينتهي عند رأس $\vec{\mathbf{b}}$" "\n"
  r"قاعدة المثلث: $\vec{\mathbf{a}}+\vec{\mathbf{c}}=\vec{\mathbf{b}}$ ، إذن $\vec{\mathbf{c}}=\vec{\mathbf{b}}-\vec{\mathbf{a}}$",
  truth=lambda vals: only(vals, lambda r_: all(c_ == 0 for c_ in r_)),
  figure=figure('f11q41', loop_fig(q41_11, [('P', 'Q', r'$\vec{\mathbf{a}}$', (0.15, -0.45)), ('P', 'R', r'$\vec{\mathbf{b}}$', (-0.45, 0.15)),
                                            ('Q', 'R', r'$\vec{\mathbf{c}}$', (0.45, 0.2))]), 3.4, 2.4),
  tag='المتجهات: الجمع الهندسي من الشكل'),
# [L3] 2025s #17 / 2024 #19: the point where a line meets a coordinate plane; use 1: the yz plane (x = 6 - 3t = 0, t = 2;
# published yz: <2, -5, 1> + t<-1, 4, 2>; paper 16 takes the xy plane); options as f1q43, all four in the asked plane =
# 2x2 grid: the sign of t right or slipped x the sign of the product (-2)(t) in y kept or lost
Q('f11q42', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 6,\,5,\,-2\rangle+t\langle -3,\,-2,\,4\rangle$ معادلة متجهة للمستقيم $l$ ، فإنّ إحداثيات نقطة تقاطع المستقيم $l$ مع المستوى $yz$ هي:",
  [pt_opt(0, 1, 6), pt_opt(0, 9, -10), pt_opt(0, 9, 6), pt_opt(0, 1, -10)],
  r"على المستوى $yz$ يكون $x=0$: $6-3t=0 \Rightarrow t=2$" "\n" r"النقطة: $(0,\ 5-2(2),\ -2+4(2))=(0,\,1,\,6)$",
  truth=lambda: (lambda p_: T3(p_.subs(t, solve(p_[0], t)[0])))(V(6, 5, -2) + t*V(-3, -2, 4)), tag='تقاطع مستقيم مع مستوى إحداثي'),
# [L9] E (expected; the book: the line through two points), template 2026 #38: here P(-1, 2, 3), Q(3, -1, 5), the
# direction Q - P = <4, -3, 2> (published: A(-2, 1, 4), B(1, 3, -2); A(2, -3, 1), B(-1, 0, 4)); options = Q - P with P as
# the point, P + Q taken as the direction, the point Q used as the direction, Q - P with the double negative slipped in
# x (3 - 1 = 2)
Q('f11q43', U6[2], 'easy',
  r"معادلة متجهة للمستقيم المارّ بالنقطتين: $P(-1,\,2,\,3)$ و $Q(3,\,-1,\,5)$ هي:",
  [line_opt((-1, 2, 3), (4, -3, 2)), line_opt((-1, 2, 3), (2, 1, 8)), line_opt((-1, 2, 3), (3, -1, 5)), line_opt((-1, 2, 3), (2, -3, 2))],
  r"الاتجاه: $\overrightarrow{PQ}=\langle 3+1,\ -1-2,\ 5-3\rangle=\langle 4,\,-3,\,2\rangle$ ، والنقطة $P$" "\n"
  r"$\vec{\mathbf{r}}=\langle -1,\,2,\,3\rangle+t\langle 4,\,-3,\,2\rangle$",
  truth=Tuple(Tuple(-1, 2, 3), T3(V(3, -1, 5) - V(-1, 2, 3))), tag='معادلة المستقيم في الفضاء'),
# [D1a] 2023 #19: perpendicular vectors, linear in the unknown; second use: the vectors with i, j, k (paper 18 takes the
# first), the unknown in the j component (published: in the first and the third); options = right, the sign lost when
# moving 10 (-2c = 10), a sign slip in one product ((-2)(1) taken as +2: c = 7), the j components equated (c = -2)
Q('f11q44', U6[3], 'easy',
  r"إذا كان المتجهان: $\vec{\mathbf{u}}=3\hat{i}+c\hat{j}-2\hat{k}$ ، $\vec{\mathbf{v}}=4\hat{i}-2\hat{j}+\hat{k}$ متعامدين، فإنّ قيمة الثابت $c$ هي:",
  [O('5', 5), O('-5', -5), O('7', 7), O('-2', -2)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=0$: $(3)(4)+(c)(-2)+(-2)(1)=12-2c-2=10-2c=0 \Rightarrow c=5$",
  truth=solve(V(3, cc11, -2).dot(V(4, -2, 1)), cc11)[0], tag='التعامد وإيجاد ثوابت'),
# [D6] 2024s #20: |b| from the angle, the dot product and |a|; here 60 degrees (published: 30 degrees twice, 45 degrees;
# u6e2q11 has 60 degrees with |a| = 6, a . b = 12), |a| = 4, a . b = 10 -> |b| = 5; options = right, cos ignored (5/2),
# multiplied by cos instead of divided (5/4), |a| ignored (20)
Q('f11q45', U6[3], 'medium',
  r"إذا كان قياس الزاوية بين المتجهين $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو $60^\circ$ ، وكان: $|\vec{\mathbf{a}}|=4$ ، $\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=10$ ، فإنّ مقدار المتجه $\vec{\mathbf{b}}$ هو:",
  [O('5', 5), O(r'\frac{5}{2}', R(5, 2)), O(r'\frac{5}{4}', R(5, 4)), O('20', 20)],
  r"$\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=|\vec{\mathbf{a}}||\vec{\mathbf{b}}|\cos60^\circ$: $10=4\times|\vec{\mathbf{b}}|\times\dfrac12=2|\vec{\mathbf{b}}| \Rightarrow |\vec{\mathbf{b}}|=5$",
  truth=10/(4*cos(pi/3)), tag='الضرب القياسي: إيجاد مقدار متجه'),
# ---------------- unit 7
# [G4] 2026 #46: a ratio of two geometric probabilities -> E(X); first use: P(X = 2)/P(X = 4) = 49/36 (two apart,
# (1 - p)^2 = 36/49, 1 - p = 6/7, p = 1/7; published 1 - p: 5/6, 4/5, 5/7, 3/7, 9/10, 3/4, 3/5, and n1q26 has the
# option set of 1 - p = 2/3); options = 1/p, p, 1 - p, 1/(1 - p)
Q('f11q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $\dfrac{P(X=2)}{P(X=4)}=\dfrac{49}{36}$ ، فإنّ التوقّع للمتغيّر العشوائي $X$ هو:",
  [O('7', 7), O(r'\frac{1}{7}', R(1, 7)), O(r'\frac{6}{7}', R(6, 7)), O(r'\frac{7}{6}', R(7, 6))],
  r"$\dfrac{P(X=2)}{P(X=4)}=\dfrac{(1-p)p}{(1-p)^3p}=\dfrac{1}{(1-p)^2}=\dfrac{49}{36} \Rightarrow (1-p)^2=\dfrac{36}{49} \Rightarrow 1-p=\dfrac67 \Rightarrow p=\dfrac17$" "\n"
  r"$E(X)=\dfrac1p=7$",
  truth=lambda: 1/[s_ for s_ in solve(Eq(geo(pp11, 2)/geo(pp11, 4), R(49, 36)), pp11) if s_ < 1][0],
  tag='التوزيع الهندسي: نسبة احتمالين والتوقع'),
# [B4] 2025s #22: E(X) and p given -> Var(X) (form 3, use 3 of 5); here B(n, 0.2) with E(X) = 8 (n = 40; published:
# B(n, 0.4) with E = 10, B(n, 0.1) with E = 3); options = the grid of u7e5q2: E(1 - p) (right), E p (p used for 1 - p),
# p(1 - p) (n forgotten), n(1 - p) (p forgotten)
Q('f11q47', U7[1], 'medium',
  r"إذا كان: $X\sim B(n,\,0.2)$ ، وكان: $E(X)=8$ ، فإنّ التباين للمتغيّر العشوائي $X$ هو:",
  [D('6.4'), D('1.6'), D('0.16'), O('32', 32)],
  r"$E(X)=np=0.2n=8 \Rightarrow n=40$" "\n" r"$\text{Var}(X)=np(1-p)=40\times0.2\times0.8=6.4$",
  truth=lambda: (lambda n_: n_*R(2, 10)*R(8, 10))(solve(Eq(nn11*R(2, 10), 8), nn11)[0]), tag='توزيع ذي الحدين: التوقع والتباين'),
# [N4] 2026r #23: a shaded area under the standard normal curve, the two P(Z < z) values given in the stem; use 2: the
# two tails shaded (Z < -0.82 and Z > 1.28; f8q48: Z < -1.15 and Z > 0.64; paper 13 takes the region between); options
# = the 2x2 grid of u7e4q10: the negative bound handled by symmetry or taken as positive x the value or its complement
Q('f11q48', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P(Z<0.82)=0.7939$ ، و $P(Z<1.28)=0.8997$ ، فإنّ مساحة المنطقة المُظلَّلة أسفل منحنى التوزيع الطبيعي المعياري المُبيَّنة في الشكل الآتي هي:",
  [D('0.3064'), D('0.6936'), D('0.8942'), D('0.1058')],
  r"المنطقة المُظلَّلة طرفان: $P(Z<-0.82)+P(Z>1.28)=\big(1-0.7939\big)+\big(1-0.8997\big)=0.2061+0.1003=0.3064$",
  truth=(1 - Ph(R(82, 100))) + (1 - Ph(R(128, 100))),
  figure=figure('f11q48', bell([(-3.6, -0.82), (1.28, 3.6)], [-0.82, 1.28]), 4.0, 2.4), tag='التوزيع الطبيعي: مساحة من الشكل'),
# [N1] 2026 #48: P(X < a) with a below the mean (use 1 of 6), with the table shared by items 49-50: X ~ N(55, 25),
# P(X < 48) = P(Z < -1.4) = 0.0808 (f3q49: N(65, 100), z = -1.8); options = complement or not x z right (-1.4) or the
# variance used as sigma (-7/25 = -0.28)
Q('f11q49', U7[2], 'medium',
  r"إذا كان: $X\sim N(55,\,25)$ ، فإنّ $P(X<48)$ هو:",
  [D('0.0808'), D('0.9192'), D('0.3897'), D('0.6103')],
  r"$\sigma=\sqrt{25}=5$ ، $z=\dfrac{48-55}{5}=-1.4$ ، $P(Z<-1.4)=1-P(Z<1.4)=1-0.9192=0.0808$",
  truth=Ph(R(48 - 55, 5)),
  lead=ztable_note([49, 50], *ZS11), group=2, tag='التوزيع الطبيعي: حساب احتمال'),
# [N5] 2025 #25: x from P(mu < X < x) with the table; use 3 (f7q49: P(48 < X < x) = 0.4332 for N(48, 25)): N(60, 16),
# P(60 < X < x) = 0.3849 -> P(Z < z) = 0.8849, z = 1.2 -> x = 64.8; options = mu + z sigma, the z itself, z sigma (mu
# forgotten), mu + z sigma^2 (the variance used)
Q('f11q50', U7[2], 'medium',
  r"إذا كان: $X\sim N(60,\,16)$ ، وكان: $P(60<X<x)=0.3849$ ، فإنّ قيمة $x$ هي:",
  [D('64.8'), D('1.2'), D('4.8'), D('79.2')],
  r"$P(60<X<x)=P(0<Z<z)=P(Z<z)-0.5=0.3849 \Rightarrow P(Z<z)=0.8849$ ، ومن الجدول $z=1.2$" "\n"
  r"$\sigma=\sqrt{16}=4$ ، إذن $x=\mu+z\sigma=60+1.2(4)=64.8$",
  truth=lambda: 60 + 4*zclosest(R(3849, 10000) + R(1, 2), ZS11), tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
]
