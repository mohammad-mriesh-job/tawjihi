"""Full-year mock paper 38, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template."""
from s2_helpers import *
from fy_helpers import *


def fig_v38(a_, c_, d_, xr, xlim, ylim, xt, yt, label):
    """f38q29: the 2024 #4 drawing for a V of slope a_ (a_|x - c_| + d_) on a grid, arrowheads on both arms, nothing shaded"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=True)
        ax.set_xticks(xt); ax.set_yticks(yt)
        xs = np.linspace(xr[0], xr[1], 401)
        ys = a_*np.abs(xs - c_) + d_
        ax.plot(xs, ys, color='#1f5fbf', lw=2)
        for i_, j_ in ((6, 0), (-7, -1)):
            ax.annotate('', xy=(xs[j_], ys[j_]), xytext=(xs[i_], ys[i_]),
                        arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.4, mutation_scale=12))
        ax.text(*label, r'$f(x)$', color='#1f5fbf', fontsize=12)
    return draw


def fig_yaxis38(xmax, c_, xlim, ylim):
    """f38q35: the region between y = cbrt(x), the line y = c_ and the y-axis (left of the curve), shaded; no numbers on the
    axes except 0 (the corner x = xmax comes from the formulas)"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, ticks=False)
        xs = np.linspace(xlim[0], xlim[1] - 0.3, 600)
        ax.plot(xs, np.cbrt(xs), color='#1f5fbf', lw=1.8)
        ax.plot([xlim[0], xlim[1] - 0.3], [c_, c_], color='#d04a1a', lw=1.6)
        xr = np.linspace(0, xmax, 400)
        ax.fill_between(xr, np.cbrt(xr), c_ + 0*xr, color='#9cc3ef', alpha=0.85, lw=0)
        ax.text(xlim[1] - 2.6, np.cbrt(xlim[1] - 2.6) - 0.55, r'$y=\sqrt[3]{x}$', color='#1f5fbf', fontsize=11)
        ax.text(1.2, c_ + 0.15, r'$y=2$', color='#d04a1a', fontsize=11)
        ax.text(-0.15, -0.08, '$0$', ha='right', va='top', fontsize=11)
    return draw


B38_1 = [
# ---------------- unit 5
# [bg5.1-3] BOOK gap (not in papers 1-30): an integrand 1/(1 +- sin x) or 1/(1 +- cos x) multiplied by the conjugate, so that
# 1 - sin^2 x = cos^2 x appears below and the fraction splits into sec^2 x and sec x tan x; book S2 p. 13 Ex 3.4 (1/(1 - cos x)),
# p. 14 check c, p. 22 ex 15 (1/(1 - sin x)); template 2026 #28 (an identity first, then integrate) with the options of 2023 #2:
# here 1/(1 + sin x) (no book example has it) = (1 - sin x)/cos^2 x = sec^2 x - sec x tan x -> tan x - sec x (f15q30 and
# f29q30 reach sec^2 or csc^2 only through 1 +- cos 2kx); options = 2x2 grid: the sign of the sec term (the antiderivative of
# sec x tan x taken as -sec x) x the denominator after the conjugate cos^2 x (tan, sec) or the cos-form answer (-cot, csc)
Q('f38q26', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{1}{1+\sin x}', 1/(1 + sin(x)))),
  [A(r'\tan x-\sec x+C', tan(x) - sec(x)), A(r'\tan x+\sec x+C', tan(x) + sec(x)),
   A(r'-\cot x+\csc x+C', -cot(x) + csc(x)), A(r'-\cot x-\csc x+C', -cot(x) - csc(x))],
  r"نضرب البسط والمقام في مرافق المقام $1-\sin x$: $\dfrac{1-\sin x}{1-\sin^2x}=\dfrac{1-\sin x}{\cos^2x}=\sec^2x-\sec x\tan x$" "\n"
  r"$\displaystyle\int\left(\sec^2x-\sec x\tan x\right)dx=\tan x-\sec x+C$",
  truth=1/(1 + sin(x)), tag='تكامل باستعمال متطابقات فيثاغورس'),
# [bg5.1-5] BOOK gap (not in papers 1-30): an integrand rewritten in reciprocal functions so that sec x tan x appears, then
# integrated to sec x; book S2 p. 22 ex 22 ((sec x + tan x)^2, indefinite), p. 10 box; template 2026 #28 (an identity first,
# then a definite integral): here the square expanded and tan^2 x = sec^2 x - 1, so the integrand is 2sec^2 x + 2sec x tan x - 1
# on [0, pi/4] -> 2 sqrt2 - pi/4 (f13q30, f25q26 square a sum of sin and cos; f12q37, f10q37 meet sec x tan x only on the x
# side of a separable equation); options = 2x2 grid: the middle term 2 sec x tan x kept or lost ((a + b)^2 read as a^2 + b^2)
# x tan^2 x = sec^2 x - 1 (-x) or sec^2 x + 1 (+x)
Q('f38q27', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{4}}«0»\,dx$ هي:", (r'(\sec x+\tan x)^{2}', (sec(x) + tan(x))**2)),
  [O(r'2\sqrt{2}-\frac{\pi}{4}', 2*sqrt(2) - pi/4), O(r'2\sqrt{2}+\frac{\pi}{4}', 2*sqrt(2) + pi/4),
   O(r'2-\frac{\pi}{4}', 2 - pi/4), O(r'2+\frac{\pi}{4}', 2 + pi/4)],
  r"$(\sec x+\tan x)^2=\sec^2x+2\sec x\tan x+\tan^2x=2\sec^2x+2\sec x\tan x-1$ (لأنّ $\tan^2x=\sec^2x-1$)" "\n"
  r"$\displaystyle\int_0^{\frac{\pi}{4}}\left(2\sec^2x+2\sec x\tan x-1\right)dx=\Big[2\tan x+2\sec x-x\Big]_0^{\frac{\pi}{4}}=\left(2+2\sqrt2-\frac{\pi}{4}\right)-(0+2-0)=2\sqrt2-\frac{\pi}{4}$",
  truth=num(Integral((sec(x) + tan(x))**2, (x, 0, pi/4))), tag='التكامل المحدود لاقترانات مثلثية'),
# [bg5.1-12] BOOK gap (not in papers 1-30): an improper fraction over a QUADRATIC divisor whose remainder is a multiple of the
# divisor's derivative; book S2 p. 22 ex 20 ((x^2 + x + 1)/(x^2 + 1)); template 2025 #2 / 2026r #3 (an improper fraction, one-step
# division, then ln): here (x^2 + 6x + 4)/(x^2 + 4) = 1 + 6x/(x^2 + 4) = 1 + 3(2x)/(x^2 + 4) -> x + 3 ln(x^2 + 4) (f18q33, f24q33
# divide by linear divisors; f10q33 meets kx/(x^2 + a) only inside partial fractions); options = 2x2 grid: the quotient 1
# integrated (x) or dropped x the coefficient of the log 3 (6x = 3 times 2x) or 6 (the derivative 2x not matched)
Q('f38q28', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x^{2}+6x+4}{x^{2}+4}', (x**2 + 6*x + 4)/(x**2 + 4))),
  [A(r'x+3\ln\left(x^{2}+4\right)+C', x + 3*log(x**2 + 4)), A(r'x+6\ln\left(x^{2}+4\right)+C', x + 6*log(x**2 + 4)),
   A(r'3\ln\left(x^{2}+4\right)+C', 3*log(x**2 + 4)), A(r'6\ln\left(x^{2}+4\right)+C', 6*log(x**2 + 4))],
  r"$\dfrac{x^2+6x+4}{x^2+4}=\dfrac{(x^2+4)+6x}{x^2+4}=1+\dfrac{6x}{x^2+4}=1+3\cdot\dfrac{2x}{x^2+4}$" "\n"
  r"$\displaystyle\int\left(1+3\cdot\frac{2x}{x^2+4}\right)dx=x+3\ln\left(x^2+4\right)+C$ (البسط $2x$ مشتقة المقام، و $x^2+4>0$)",
  truth=(x**2 + 6*x + 4)/(x**2 + 4), tag='تكامل لوغاريتمي بعد قسمة البسط والمقام'),
# [b2] 2024 #4: integral from 0 to 4 of |x - 2| + 1 read from its graph (two triangles and a rectangle); used: upright V's of slope 1
# (|x - 3| + 2 on [0, 6], |x + 1| + 2 on [-3, 1], |x - 1| + 3 on [-1, 5]), the steep |2x - 8| + 1 (slope 2, f11q30) and the tent
# 7 - |x - 5| (f25q28); here a GENTLE V, f(x) = (1/2)|x - 1| + 2 (arms of slope 1/2) on [-3, 3], not symmetric about the vertex
# (1, 2): the rectangle 6 x 2 = 12 and two DIFFERENT triangles, 4 (base 4, height 2) and 1 (base 2, height 1) -> 17; options =
# list of the same kind: the right value, the triangles only (the +2 not integrated: 5), the absolute value dropped (9), the
# 1/2 ignored (slope 1: triangles 8 and 2 -> 22)
Q('f38q29', U5[1], 'easy',
  F(r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى الاقتران: $f(x)=«0»$ ، فإنّ قيمة $\displaystyle\int_{-3}^{3}f(x)\,dx$ هي:",
    (r'\frac{1}{2}\left|x-1\right|+2', Abs(x - 1)/2 + 2)),
  [O('17', 17), O('5', 5), O('9', 9), O('22', 22)],
  r"المنطقة تحت المنحنى من $-3$ إلى $3$: مستطيل مساحته $6\times2=12$ ، وفوقه مثلثان رأسهما المشترك $(1,\,2)$:" "\n"
  r"الأيسر قاعدته $4$ وارتفاعه $f(-3)-2=2$ ومساحته $4$ ، والأيمن قاعدته $2$ وارتفاعه $f(3)-2=1$ ومساحته $1$" "\n"
  r"$\displaystyle\int_{-3}^{3}f(x)\,dx=12+4+1=17$",
  truth=num(Integral(Abs(x - 1)/2 + 2, (x, -3, 3))),
  figure=figure('f38q29', fig_v38(0.5, 1, 2, (-4.2, 4.2), (-4.7, 4.9), (-0.7, 5.6), list(range(-4, 5)), list(range(1, 6)), (-4.4, 4.75)), 4.3, 3.0),
  tag='التكامل المحدود: القيمة المطلقة'),
# [m4] 2024s #7 / 2025s #7: the position at time T from v(t) and the start position; used: a polynomial 10 - (t/2 - 3)^2 from s(0) = 3
# (f1q29), a sine 2 sin(2t/3) from the origin (f15q29), an exponential e^(t/2) from s(0) = 5 (f21q30); here a ROOT velocity,
# v = 3 sqrt(2t + 1) from s(0) = 5 m, after 4 s (2t + 1 = 9: the power 3/2 gives 27): s(t) = (2t + 1)^(3/2) + 4 -> 31 m; options =
# a grid the earlier uses do not have, both on the constant: the start position added or not (the displacement 26 or 27 alone) x
# the value F(0) = 1 subtracted when fitting C or forgotten (C = 5)
Q('f38q30', U5[1], 'easy',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ سرعته بالمتر لكلّ ثانية. إذا كان الموقع الابتدائي للجُسيم $s(0)=5$ m ، فإنّ موقعه بعد $4$ ثوانٍ من بدء الحركة هو:",
    (r'3\sqrt{2t+1}', 3*sqrt(2*t + 1))),
  [O('31', 31, units='m'), O('32', 32, units='m'), O('26', 26, units='m'), O('27', 27, units='m')],
  r"$s(t)=\displaystyle\int3(2t+1)^{\frac12}\,dt=3\cdot\frac{(2t+1)^{\frac32}}{\frac32\cdot2}+C=(2t+1)^{\frac32}+C$ ، و $s(0)=1+C=5 \Rightarrow C=4$" "\n"
  r"$s(4)=9^{\frac32}+4=27+4=31\ \text{m}$",
  truth=5 + ig(3*sqrt(2*t + 1), (t, 0, 4)), tag='الحركة: الموقع بمعلومية الموقع الابتدائي'),
# [r1] 2026 #32: sin^2 3x/cos^4 3x = tan^2 3x sec^2 3x -> (1/9) tan^3 3x; earlier uses: f7q31 (tan, power 4, k = 3), f16q31 (tan, 3, 1/3),
# f22q32 (cot, 3, 1/4; grid: the minus x the chain factor), and (2, 1/2), (2, 4), (3, 2), cot (2, 2) in the unit exams; here the cot form
# with a power and an angle no use pairs: cos^4(x/3)/sin^6(x/3) = cot^4(x/3) csc^2(x/3), u = cot(x/3), du = -(1/3) csc^2(x/3) dx ->
# -(3/5) cot^5(x/3); options = the model's grid: the coefficient 3/5 (divided by the chain factor 1/3 and the power 5) or 1/15
# (multiplied by the chain factor) x cot vs csc (the power of csc^2 raised instead of that of cot)
Q('f38q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\cos^{4}\frac{x}{3}}{\sin^{6}\frac{x}{3}}', cos(x/3)**4/sin(x/3)**6)),
  [A(r'-\frac{3}{5}\cot^{5}\frac{x}{3}+C', -R(3, 5)*cot(x/3)**5), A(r'-\frac{1}{15}\cot^{5}\frac{x}{3}+C', -cot(x/3)**5/15),
   A(r'-\frac{3}{5}\csc^{5}\frac{x}{3}+C', -R(3, 5)*csc(x/3)**5), A(r'-\frac{1}{15}\csc^{5}\frac{x}{3}+C', -csc(x/3)**5/15)],
  r"$\dfrac{\cos^4\frac x3}{\sin^6\frac x3}=\dfrac{\cos^4\frac x3}{\sin^4\frac x3}\cdot\dfrac{1}{\sin^2\frac x3}=\cot^4\dfrac x3\csc^2\dfrac x3$" "\n"
  r"$u=\cot\dfrac x3 \Rightarrow du=-\dfrac13\csc^2\dfrac x3\,dx$: $\displaystyle-3\int u^4\,du=-\frac{3u^5}{5}+C=-\frac35\cot^5\frac x3+C$",
  truth=cos(x/3)**4/sin(x/3)**6, tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [bg5.2-9] BOOK gap (not in papers 1-30): an even power of sec times a power of tan, split with sec^2 x = 1 + tan^2 x and
# u = tan x; book S2 p. 39 Ex 6.3 and check c, p. 42 ex 7 (sec^4 x tan^6 x); template 2025 #9 (a definite integral by
# substitution of a power of tan or sec on [0, pi/4]): here sec^4 x tan^2 x = tan^2 x (1 + tan^2 x) sec^2 x -> tan^3/3 + tan^5/5
# from 0 to pi/4 = 8/15 (f10q31 and r5 take u = sec x for tan x sec^n x; f19q32 and r1 have one sec^2 x only); options = list of
# the same kind, each a slip in the split: the right 1/3 + 1/5, the 1 of 1 + tan^2 lost (1/5), the second sec^2 taken as 1
# (1/3), sec^2 = 1 - tan^2 (1/3 - 1/5)
Q('f38q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{4}}«0»\,dx$ هي:", (r'\sec^{4}x\,\tan^{2}x', sec(x)**4*tan(x)**2)),
  [O(r'\frac{8}{15}', R(8, 15)), O(r'\frac{1}{5}', R(1, 5)), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{2}{15}', R(2, 15))],
  r"$\sec^4x\tan^2x=\tan^2x\,(1+\tan^2x)\sec^2x$ ، و $u=\tan x \Rightarrow du=\sec^2x\,dx$ ، والحدّان $u=0$ و $u=1$" "\n"
  r"$\displaystyle\int_0^1\left(u^2+u^4\right)du=\left[\frac{u^3}{3}+\frac{u^5}{5}\right]_0^1=\frac13+\frac15=\frac{8}{15}$",
  truth=num(Integral(sec(x)**4*tan(x)**2, (x, 0, pi/4))), tag='التكامل المحدود بالتعويض'),
# [f3] 2025 #10: 1/(x^2 (x - 1)), a repeated linear factor, INDEFINITE as the model (a definite form would add the evaluation step the model
# does not have); earlier uses: x^2 (x - c) and x (x - c)^2 with a LINEAR numerator ((x + 2)/(x^2 (x - 2)) f4q33, (4x + 3)/(x^2 (x + 3)) f14q33,
# (5x + 3)/(x (x + 1)^2) f8q33, (x + 8)/(x (x + 2)^2) f16q33), neither factor x (4x/((x - 1)^2 (x + 1)) f23q33), the repeated factor alone
# ((2x + 5)/(x + 2)^2 f30q33); banks: 1/(x^2 (x + 1)) n7q11, 2/(x^2 (x + 2)) u5e8q8, 9/(x^2 (x - 3)) u5e11q8, 4/(x (x - 2)^2) u5e19q8,
# (2x^2 - x + 1)/(x (x - 1)^2) n4q11; here x^2 (x - 4) with a QUADRATIC numerator, so the x^2 coefficients give A + D = 3:
# (3x^2 - 3x - 4)/(x^2 (x - 4)) = 1/x + 1/x^2 + 2/(x - 4) -> ln|x| - 1/x + 2 ln|x - 4| + C; options = the sign of the 1/x term (the integral
# of x^(-2), as the model) x the coefficient of ln|x|: 1 or 3 (A read off the leading 3, the share of D x^2 forgotten)
Q('f38q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3x^{2}-3x-4}{x^{2}(x-4)}', (3*x**2 - 3*x - 4)/(x**2*(x - 4)))),
  [A(r'\ln\left|x\right|-\frac{1}{x}+2\ln\left|x-4\right|+C', log(x) - 1/x + 2*log(x - 4)),
   A(r'\ln\left|x\right|+\frac{1}{x}+2\ln\left|x-4\right|+C', log(x) + 1/x + 2*log(x - 4)),
   A(r'3\ln\left|x\right|-\frac{1}{x}+2\ln\left|x-4\right|+C', 3*log(x) - 1/x + 2*log(x - 4)),
   A(r'3\ln\left|x\right|+\frac{1}{x}+2\ln\left|x-4\right|+C', 3*log(x) + 1/x + 2*log(x - 4))],
  r"$\dfrac{3x^2-3x-4}{x^2(x-4)}=\dfrac{A}{x}+\dfrac{B}{x^2}+\dfrac{D}{x-4}$: عند $x=0$: $-4=-4B \Rightarrow B=1$ ، وعند $x=4$: $32=16D \Rightarrow D=2$ ، ومعاملا $x^2$: $A+D=3 \Rightarrow A=1$" "\n"
  r"$\displaystyle\int\left(\frac1x+\frac{1}{x^2}+\frac{2}{x-4}\right)dx=\ln|x|-\frac1x+2\ln|x-4|+C$",
  truth=(3*x**2 - 3*x - 4)/(x**2*(x - 4)), tag='التكامل بالكسور الجزئية: عامل مكرر'),
# [bg5.4-1] BOOK gap (not in papers 1-30): the function from its derivative and a point when the integral needs integration by
# parts; book S2 p. 66 Ex 5 (P'(x) = 1000x^2 e^(-0.2x), P(0) = -2000), p. 67 check, p. 70 ex 35-38; template 2026 #29 (the curve
# from dy/dx through (0, 2)) with the by-parts integrand of 2023 #11: here f'(x) = 4x cos 2x, f(0) = 3: by parts 2x sin 2x +
# cos 2x + C, and cos 0 = 1 makes C = 2, not 3 (f11q29, f27q29 and f5q28 fit C without parts; f18q34 is a definite value by
# parts); options = 2x2 grid: the sign of cos 2x (the minus of the parts formula lost) x C fitted to f(0) = 3 or taken as 3
Q('f38q34', U5[4], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، وكان $f(0)=3$ ، فإنّ قاعدة الاقتران $f(x)$ هي:", (r'4x\cos 2x', 4*x*cos(2*x))),
  [O(r'2x\sin 2x+\cos 2x+2', 2*x*sin(2*x) + cos(2*x) + 2), O(r'2x\sin 2x-\cos 2x+4', 2*x*sin(2*x) - cos(2*x) + 4),
   O(r'2x\sin 2x+\cos 2x+3', 2*x*sin(2*x) + cos(2*x) + 3), O(r'2x\sin 2x-\cos 2x+3', 2*x*sin(2*x) - cos(2*x) + 3)],
  r"بالأجزاء: $u=4x$ ، $dv=\cos2x\,dx \Rightarrow du=4\,dx$ ، $v=\dfrac12\sin2x$" "\n"
  r"$f(x)=2x\sin2x-\displaystyle\int2\sin2x\,dx=2x\sin2x+\cos2x+C$ ، و $f(0)=0+1+C=3 \Rightarrow C=2$" "\n"
  r"$f(x)=2x\sin2x+\cos2x+2$",
  truth=ig(4*t*cos(2*t), (t, 0, x)) + 3, tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [bg5.5-4] BOOK gap (not in papers 1-30): the area between a curve and the y-axis (the rectangle minus the area under the curve);
# book S2 p. 86 ex 21 (sqrt(2x - 2), y = 4 and the axes); template 2025 #3 (an area read from a figure without numbers, the limits
# from the formulas): here the region left of y = cbrt x, below y = 2, right of the y-axis: the curve meets y = 2 at x = 8, so
# the integral from 0 to 8 of (2 - cbrt x) = 16 - 12 = 4 (f19q36 and f9q35 are areas between a curve and the x-axis or two
# curves over x); options = list of the same kind: the right area, the area under the curve over [0, 8] (12), the rectangle
# 8 x 2 (16), the rectangle plus the area under the curve (28)
Q('f38q35', U5[5], 'medium',
  F(r"معتمدًا على الشكل الآتي، فإنّ مساحة المنطقة المُظلَّلة المحصورة بين منحنى الاقتران: $y=«0»$ والمستقيم $y=2$ والمحور $y$ بالوحدات المربعة هي:",
    (r'\sqrt[3]{x}', x**R(1, 3))),
  [O('4', 4), O('12', 12), O('16', 16), O('28', 28)],
  r"يلتقي المنحنى بالمستقيم $y=2$ عندما $\sqrt[3]{x}=2$ ، أي $x=8$ ، والمستقيم أعلى المنحنى على $[0,\,8]$" "\n"
  r"$A=\displaystyle\int_0^8\left(2-x^{\frac13}\right)dx=\left[2x-\frac34x^{\frac43}\right]_0^8=16-\frac34\cdot16=16-12=4$",
  truth=ig(2 - x**R(1, 3), (x, 0, [s_ for s_ in solve(x**R(1, 3) - 2, x) if s_.is_real][0])),
  figure=figure('f38q35', fig_yaxis38(8, 2, (-1.6, 11.5), (-1.3, 3.0)), 4.3, 2.8),
  tag='المساحة بين منحنى والمحور y'),
# [a6] 2026 #36: the volume about the x-axis of the region under sqrt(g(x)) from its x-intercept (not printed) to a line (the model:
# sqrt(ln x) to x = e^2, the lower limit 1 from ln x = 0, one round of parts); earlier uses: f4q35 (x - 1/x), f8q35 (x ln x - 2x), f9q36
# (e^(2x) - 1), f11q36 (ln x / x), f15q35 (e^x - e^(2 - x)), f27q36 (3/x, stem only), f30q36 (x^3 - x), f32q35 (e^3 - e^x, the zero as the
# upper limit); banks ln x, x^n ln x, x e^x, (x - 1)e^x, x sin x, (x - 1)/x^2 (hidden limits 0, 1, e^2, 3 or a zero right of the origin);
# here g = e^(2x) - 4e^x, a quadratic in e^x whose hidden limit is a LOGARITHM: e^x (e^x - 4) = 0 and e^x > 0, so x = ln 4; the line
# x = ln 10; a direct integral: pi [e^(2x)/2 - 4e^x] from ln 4 to ln 10 = pi (10 - (-8)) = 18 pi; options = the model's grid: the sign of
# the negative lower-limit value (18 pi or 2 pi, as pi(e^2 + 1) vs pi(e^2 - 1)) x pi kept or forgotten
Q('f38q36', U5[5], 'medium',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=\ln 10$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{e^{2x}-4e^{x}}', sqrt(exp(2*x) - 4*exp(x)))),
  [O(r'18\pi', 18*pi), O(r'2\pi', 2*pi), O('18', 18), O('2', 2)],
  r"حدّ التكامل السفلي: $e^{2x}-4e^x=e^x\left(e^x-4\right)=0$ ، و $e^x>0$ ، إذن $e^x=4$ ، أي $x=\ln4$" "\n"
  r"$V=\pi\displaystyle\int_{\ln4}^{\ln10}\left(e^{2x}-4e^x\right)dx=\pi\left[\frac{e^{2x}}{2}-4e^x\right]_{\ln4}^{\ln10}=\pi\big((50-40)-(8-16)\big)=18\pi$",
  truth=pi*ig(exp(2*x) - 4*exp(x), (x, [s_ for s_ in solve(exp(2*x) - 4*exp(x), x) if s_.is_real][0], log(10))),
  figure=figure('f38q36', vol_fig(sqrt(exp(2*x) - 4*exp(x)), log(4), log(10), 2.45, (-0.3, 2.8), (-0.7, 10.6), r'$x=\ln 10$', (1.42, 5.2)), 3.6, 2.8),
  tag='الحجوم الدورانية من الشكل'),
# [bg5.6-6] BOOK gap (not in papers 1-30): find the PARAMETER that makes a relation a solution of a differential equation (the book's HOTS
# form; its other form, a second-order check on sums of e^(kx), would repeat this paper's f38q11 (f'' + f' of e^(4x) - 2e^(-x)), f29q12
# (e^(kx) in f'' - f' - 6f = 0) and u3e12q4 (e^(2x) + e^(-x))); here x^2 + n y^2 = 9 solves dy/dx = -3x/(4y): implicitly 2x + 2ny y' = 0,
# y' = -x/(ny) = -3x/(4y), so n = 4/3; book S2 p. 102 HOTS 38 (x^2 + n y^2 = a and dy/dx = -2x/(3y)), p. 90 check, p. 100 ex 2, 4;
# template 2024 #11 (a solution of a differential equation; f17q37, f24q37 check explicit first-order solutions); options = 2x2 grid:
# the 2 of d(n y^2)/dx = 2ny y' kept or lost (n = 8/3) x n or its reciprocal (3/4, 3/8)
Q('f38q37', U5[6], 'medium',
  r"إذا كانت العلاقة: $x^{2}+ny^{2}=9$ ، حيث $n$ ثابت، حلًّا للمعادلة التفاضلية: $\dfrac{dy}{dx}=-\dfrac{3x}{4y}$ ، فإنّ قيمة $n$ هي:",
  [O(r'\frac{4}{3}', R(4, 3)), O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{8}{3}', R(8, 3)), O(r'\frac{3}{8}', R(3, 8))],
  r"باشتقاق العلاقة ضمنيًّا: $2x+2ny\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{x}{ny}$" "\n"
  r"$-\dfrac{x}{ny}=-\dfrac{3x}{4y} \Rightarrow \dfrac1n=\dfrac34 \Rightarrow n=\dfrac43$",
  truth=lambda: (lambda n_: solve(-diff(x**2 + n_*y**2 - 9, x)/diff(x**2 + n_*y**2 - 9, y) + 3*x/(4*y), n_)[0])(Symbol('n38')),
  tag='المعادلات التفاضلية: التحقق من الحل'),
]
