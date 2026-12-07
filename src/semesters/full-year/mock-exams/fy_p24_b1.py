"""Full-year mock paper 24, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from u5_helpers import region as region24
from fy_helpers import *
import numpy as np

T24 = Symbol('T', positive=True)
k24 = Symbol('k', positive=True)


def fig_semi24():
    """the graph of sqrt(6x - x^2) on a grid: the upper half of the circle with centre (3, 0) and radius 3"""
    def draw(fig, ax):
        axes_style(ax, (-0.7, 7.0), (-0.7, 4.3), grid=True)
        ax.set_xticks(range(0, 7)); ax.set_yticks(range(1, 4))
        xs = np.linspace(0, 6, 601)
        ax.plot(xs, np.sqrt(np.maximum(6*xs - xs**2, 0)), color='#1f5fbf', lw=2)
        ax.text(5.15, 2.55, r'$f(x)$', color='#1f5fbf', fontsize=12)
    return draw


B24_1 = [
# ---------------- unit 5
# [m3] 2023s #6: displacement for v = 12t - 3t^2 on [0, 6] (the particle returns to its start); published: 10t - 3t^2 and
# t^2 - 6t + 8 (the displacement asked), 9 - t^2; here another question on the same object, the TIME of the return
# (displacement from 0 to T equal to 0), with a cubic velocity 4t - t^3 (a family no use has): 2T^2 - T^4/4 = 0 -> T = 2 sqrt 2;
# options = list of times: the right one, the instant of rest t = 2 (v = 0, the model's trap of rest vs return), the 1/2
# of 4t lost (T = 4), the 1/4 of t^3 lost (T = sqrt 2)
Q('f24q26', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته المتجهة بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ السرعة المتجهة بالمتر لكل ثانية. إذا بدأ الجُسيم حركته عندما $t=0$ ، فإنّ الزمن (بالثواني) الذي يعود فيه الجُسيم إلى موقعه الابتدائي هو:", (r'4t-t^{3}', 4*t - t**3)),
  [O(r'2\sqrt{2}', 2*sqrt(2)), O('2', 2), O('4', 4), O(r'\sqrt{2}', sqrt(2))],
  r"يعود الجُسيم إلى موقعه الابتدائي عندما تكون إزاحته صفرًا: $\displaystyle\int_0^T\left(4t-t^3\right)dt=2T^2-\frac{T^4}{4}=0$" "\n"
  r"$T^2\left(2-\dfrac{T^2}{4}\right)=0 \Rightarrow T^2=8 \Rightarrow T=2\sqrt2$",
  truth=lambda: solve(ig(4*t - t**3, (t, 0, T24)), T24)[0], tag='الحركة: الإزاحة من السرعة'),
# [b3] 2024s #5: integral of |linear| across its zero, split at the zero; published: |2x - 4| on [1, 5], |x + 2|, |2x - 2|,
# |9 - 3x| on [-1, 5], all with an INTEGER zero; here |3x + 2| on [-2, 2], a fractional zero x = -2/3 (triangles with bases
# 4/3 and 8/3); options = list as the published uses: the right value, the absolute value dropped (8), the zero taken
# as -3/2 (the division inverted: 45/4), the part after the zero only (32/3)
Q('f24q27', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{-2}^{2}«0»\,dx$ هي:", (r'\left|3x+2\right|', Abs(3*x + 2))),
  [O(r'\frac{40}{3}', R(40, 3)), O('8', 8), O(r'\frac{45}{4}', R(45, 4)), O(r'\frac{32}{3}', R(32, 3))],
  r"$3x+2=0 \Rightarrow x=-\dfrac23$ ، فنجزّئ الفترة عند $-\dfrac23$" "\n"
  r"$\displaystyle\int_{-2}^{-\frac23}-(3x+2)\,dx+\int_{-\frac23}^{2}(3x+2)\,dx=\frac83+\frac{32}{3}=\frac{40}{3}$",
  truth=num(Integral(Abs(3*x + 2), (x, -2, 2))), tag='التكامل المحدود: القيمة المطلقة'),
# [t3] 2023s #2: integral of a trig function of (c - kx), a negative chain factor (published: sin(1 - 6x), sin(3 - 2x), cos(4 - 5x), cos(5 - 2x),
# sin(4 - x/2), all with a rational k); here the chain factor is the irrational pi, cos(2 - pi x): divide by -pi; options = 2x2 grid: the sign of
# the chain factor kept or lost x divided by pi or multiplied by it
Q('f24q28', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cos(2-\pi x)', cos(2 - pi*x))),
  [A(r'-\frac{1}{\pi}\sin(2-\pi x)+C', -sin(2 - pi*x)/pi), A(r'\frac{1}{\pi}\sin(2-\pi x)+C', sin(2 - pi*x)/pi),
   A(r'-\pi\sin(2-\pi x)+C', -pi*sin(2 - pi*x)), A(r'\pi\sin(2-\pi x)+C', pi*sin(2 - pi*x))],
  r"$\displaystyle\int\cos(ax+b)\,dx=\frac{\sin(ax+b)}{a}+C$ ، وهنا $a=-\pi$" "\n"
  r"$\displaystyle\int\cos(2-\pi x)\,dx=\frac{\sin(2-\pi x)}{-\pi}+C=-\frac{1}{\pi}\sin(2-\pi x)+C$",
  truth=cos(2 - pi*x), tag='تكامل الاقترانات المثلثية'),
# [o3] E (old curriculum: 2021s #8: the integral from 0 to k of x(2 - x) = 0 -> k, the zero of the integrand a trap; 2022s #6,
# 2021 #14), template 2025 #4: published 3x^2 - 8x and x^2 - 5x from 0, x^2 = 6x on [0, k], all with the lower limit 0;
# here a NON-ZERO lower limit, the integral from 2 to k of (2x - 5) = 0, k > 2: k^2 - 5k + 6 = 0 has the root k = 2 (the
# lower limit itself) and k = 3; options = list: the right k, the zero 5/2 of the integrand, F(2) forgotten (k = 5), F(2)
# added instead of subtracted (k^2 - 5k - 6 = 0: k = 6)
Q('f24q29', U5[1], 'medium',
  r"إذا كان: $\displaystyle\int_{2}^{k}(2x-5)\,dx=0$ ، حيث $k>2$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('3', 3), O(r'\frac{5}{2}', R(5, 2)), O('5', 5), O('6', 6)],
  r"$\displaystyle\int_2^k(2x-5)\,dx=\Big[x^2-5x\Big]_2^k=\left(k^2-5k\right)-(4-10)=k^2-5k+6$" "\n"
  r"$k^2-5k+6=0 \Rightarrow (k-2)(k-3)=0$ ، و $k>2$ ، إذن $k=3$",
  truth=lambda: [s_ for s_ in solve(ig(2*x - 5, (x, 2, k24)), k24) if s_ > 2][0], tag='التكامل المحدود: إيجاد ثابت'),
# [n24-30] NEW (not in papers 1-10; another form in f17q30): a definite integral read as the area of part of a circle (sqrt(6x - x^2) is the upper
# half of the circle with centre (3, 0) and radius 3; it has no antiderivative in the course, so the figure is the method);
# source: old curriculum (definite integral as a geometric area) and the 2008 book (area under a curve); template 2024 #4
# (the integral of |x - 2| + 1 read from its graph as triangles and a rectangle); options = 2x2 grid: a quarter (0 to 3)
# or a half of the circle x the radius 3 or the diameter 6 taken as the radius
Q('f24q30', U5[1], 'medium',
  F(r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى الاقتران: $f(x)=«0»$ ، فإنّ قيمة $\displaystyle\int_{0}^{3}f(x)\,dx$ هي:", (r'\sqrt{6x-x^{2}}', sqrt(6*x - x**2))),
  [O(r'\frac{9\pi}{4}', 9*pi/4), O(r'\frac{9\pi}{2}', 9*pi/2), O(r'9\pi', 9*pi), O(r'18\pi', 18*pi)],
  r"المنحنى نصف دائرة مركزها $(3,\,0)$ ونصف قطرها $3$ ، والتكامل من $0$ إلى $3$ هو مساحة ربعها" "\n"
  r"$\displaystyle\int_0^3f(x)\,dx=\frac14\pi(3)^2=\frac{9\pi}{4}$",
  truth=num(Integral(sqrt(6*x - x**2), (x, 0, 3))),
  figure=figure('f24q30', fig_semi24(), 3.8, 2.9),
  tag='التكامل المحدود: مساحة جزء من دائرة'),
# [l3] 2024s #3: 3x/(1 - 2x^2) -> -(3/4) ln|1 - 2x^2| (u = the denominator, the numerator a multiple of its derivative);
# published: 4x/(5 - 2x^2), 2x/(1 - 4x^2), 5x/(2 - 3x^2), 4x/(7 - x^2), all an x over a quadratic; here one degree up,
# 2x^3/(5 - x^4) (du = -4x^3 dx, so 2x^3 dx = -du/2); options = the model's grid: sign of du x divided by the 4 of the
# derivative or the derivative of x^4 taken as x^3 (the factor 2 kept)
Q('f24q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2x^{3}}{5-x^{4}}', 2*x**3/(5 - x**4))),
  [A(r'-\frac{1}{2}\ln\left|5-x^{4}\right|+C', -log(5 - x**4)/2), A(r'\frac{1}{2}\ln\left|5-x^{4}\right|+C', log(5 - x**4)/2),
   A(r'-2\ln\left|5-x^{4}\right|+C', -2*log(5 - x**4)), A(r'2\ln\left|5-x^{4}\right|+C', 2*log(5 - x**4))],
  r"$u=5-x^4 \Rightarrow du=-4x^3\,dx$ ، أي $2x^3\,dx=-\dfrac12\,du$" "\n"
  r"$\displaystyle\int\frac{2x^3}{5-x^4}\,dx=-\frac12\int\frac{du}{u}=-\frac12\ln\left|5-x^4\right|+C$",
  truth=2*x**3/(5 - x**4), tag='التكامل بالتعويض: لوغاريتمات'),
# [r3] 2023 #8: an odd power alone, the integral of sin^3 x (sin^2 = 1 - cos^2, then u = cos x); published: sin^3 x,
# 6 sin^3 2x, cos^3 2x, sin^3(x/2), all indefinite; here a definite integral, cos^3 x on [0, pi/2] (u = sin x from 0 to 1);
# options = 2x2 grid: the identity right (1 - sin^2 x) or with the wrong sign (1 + sin^2 x) x du = cos x dx or -cos x dx
Q('f24q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{2}}«0»\,dx$ هي:", (r'\cos^{3}x', cos(x)**3)),
  [O(r'\frac{2}{3}', R(2, 3)), O(r'\frac{4}{3}', R(4, 3)), O(r'-\frac{2}{3}', -R(2, 3)), O(r'-\frac{4}{3}', -R(4, 3))],
  r"$\cos^3x=\left(1-\sin^2x\right)\cos x$ ، و $u=\sin x \Rightarrow du=\cos x\,dx$ ، والحدود: $x=0\to u=0$ ، $x=\frac{\pi}{2}\to u=1$" "\n"
  r"$\displaystyle\int_0^1\left(1-u^2\right)du=\left[u-\frac{u^3}{3}\right]_0^1=\frac23$",
  truth=ig(cos(x)**3, (x, 0, pi/2)), tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [f4] 2026r #3 / 2025 #2 / 2025s #5: an improper fraction, one-step division (quotient + a constant over the linear
# divisor); published: cubics and quadratics over a monic divisor ((2x^3 - 6x^2 - 7)/(x - 3), (x^2 + 3x + 9)/(x + 3),
# (x^3 - 2x^2 - 3x + 4)/(x + 1), (2x^2 - 10x + 3)/(x - 5), (x^3 - 4x + 1)/(x + 2)); here a linear over a NON-monic linear,
# (4x + 5)/(2x + 1) = 2 + 3/(2x + 1); options = 2x2 grid: the remainder 3 or 4 (2(2x + 1) taken as 4x + 1) x the 1/2 of
# the divisor's chain factor kept or lost
Q('f24q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4x+5}{2x+1}', (4*x + 5)/(2*x + 1))),
  [A(r'2x+\frac{3}{2}\ln\left|2x+1\right|+C', 2*x + R(3, 2)*log(2*x + 1)), A(r'2x+3\ln\left|2x+1\right|+C', 2*x + 3*log(2*x + 1)),
   A(r'2x+2\ln\left|2x+1\right|+C', 2*x + 2*log(2*x + 1)), A(r'2x+4\ln\left|2x+1\right|+C', 2*x + 4*log(2*x + 1))],
  r"$4x+5=2(2x+1)+3$ ، إذن $\dfrac{4x+5}{2x+1}=2+\dfrac{3}{2x+1}$" "\n"
  r"$\displaystyle\int\left(2+\frac{3}{2x+1}\right)dx=2x+\frac32\ln\left|2x+1\right|+C$",
  truth=(4*x + 5)/(2*x + 1), tag='التكامل بالكسور الجزئية: كسر غير فعلي'),
# [h5] 2023s #10: x csc^2 x by parts (the second integral is the integral of cot); published: x csc^2 x, 3x csc^2 x,
# x csc^2 2x, x sec^2 x, 4x sec^2 2x, x csc^2(x/2), all indefinite; here a definite integral with a half angle under sec^2,
# x sec^2(x/2) on [0, pi/2] (v = 2 tan(x/2), the second integral 4 ln|cos(x/2)|): pi - 2 ln 2; options = 2x2 grid: the
# sign of the second term x the chain factor 1/2 divided (v = 2 tan(x/2)) or multiplied (v = (1/2) tan(x/2) and
# (1/4) ln|cos(x/2)|: pi/4 - (1/8) ln 2)
Q('f24q34', U5[4], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{2}}«0»\,dx$ هي:", (r'x\sec^{2}\frac{x}{2}', x*sec(x/2)**2)),
  [O(r'\pi-2\ln 2', pi - 2*log(2)), O(r'\pi+2\ln 2', pi + 2*log(2)),
   O(r'\frac{\pi}{4}-\frac{1}{8}\ln 2', pi/4 - log(2)/8), O(r'\frac{\pi}{4}+\frac{1}{8}\ln 2', pi/4 + log(2)/8)],
  r"بالأجزاء: $u=x$ ، $dv=\sec^2\dfrac x2\,dx \Rightarrow du=dx$ ، $v=2\tan\dfrac x2$" "\n"
  r"$\displaystyle\Big[2x\tan\frac x2+4\ln\left|\cos\frac x2\right|\Big]_0^{\frac{\pi}{2}}=\pi+4\ln\frac{\sqrt2}{2}=\pi-2\ln2$",
  truth=ig(x*sec(x/2)**2, (x, 0, pi/2)), tag='التكامل المحدود بالأجزاء'),
# [a4] 2025s #3: area under x(2 - x)^2 between its zeros (figure without numbers); published: every x(c - x)^2 or
# x^2(c - x) with c = 1 ... 4, x(3 - 2x)^2, x(4 - 3x)^2, all ABOVE the x-axis; here another sign: 2x^3 - 3x^2 = x^2(2x - 3)
# lies BELOW the axis between its zeros 0 (double) and 3/2, so the area is minus the integral; options = 2x2 grid: the
# area or the signed integral (negative) x the zero 3/2 right or inverted (2/3: 16/81)
Q('f24q35', U5[5], 'medium',
  F(r"إذا كان الاقتران المُبيّن مُنحناه في الشكل الآتي هو: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'2x^{3}-3x^{2}', 2*x**3 - 3*x**2)),
  [O(r'\frac{27}{32}', R(27, 32)), O(r'-\frac{27}{32}', -R(27, 32)), O(r'\frac{16}{81}', R(16, 81)), O(r'-\frac{16}{81}', -R(16, 81))],
  r"$2x^3-3x^2=x^2(2x-3)=0 \Rightarrow x=0$ أو $x=\frac32$ ، والمنطقة تحت المحور $x$" "\n"
  r"$\displaystyle A=-\int_0^{\frac32}\left(2x^3-3x^2\right)dx=-\left[\frac{x^4}{2}-x^3\right]_0^{\frac32}=-\left(\frac{81}{32}-\frac{27}{8}\right)=\frac{27}{32}$",
  truth=(lambda r_: Abs(ig(2*x**3 - 3*x**2, (x, min(r_), max(r_)))))(solve(2*x**3 - 3*x**2, x)),
  figure=figure('f24q35', bare(region24(2*x**3 - 3*x**2, 0*x, 0, R(3, 2), (-0.55, 1.95), (-1.45, 1.55), [(1.40, 1.22, r'$f(x)$', '#1f5fbf')])), 3.6, 3.0),
  tag='المساحة تحت منحنى من الشكل'),
# [n24-36] NEW (not in papers 1-10; another form in f13q36): an unknown limit from a given VOLUME of revolution (V = 72 pi -> k); source: 2008 book
# (volumes about the x-axis) and old-curriculum items "a limit from an area"; template 2026 #35 (the area under 4/x from 1
# to a equals 12 -> a) with the volume of 2026 #36: f(x) = 3 sqrt x from 0 to k, pi times the integral of 9x = 9 pi k^2/2;
# options = 2x2 grid: the radius 3 sqrt x squared fully (9x) or only its root (3x) x the 1/2 of x^2/2 kept or lost
Q('f24q36', U5[5], 'easy',
  F(r"إذا كان حجم المُجسَّم الناتج من دوران المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيم $x=k$ حول المحور $x$ يساوي $72\pi$ وحدة مكعبة، فإنّ قيمة الثابت $k$ ، حيث $k>0$ هي:", (r'3\sqrt{x}', 3*sqrt(x))),
  [O('4', 4), O(r'4\sqrt{3}', 4*sqrt(3)), O(r'2\sqrt{2}', 2*sqrt(2)), O(r'2\sqrt{6}', 2*sqrt(6))],
  r"$V=\pi\displaystyle\int_0^k\left(3\sqrt x\right)^2dx=\pi\int_0^k9x\,dx=\frac{9\pi k^2}{2}$" "\n"
  r"$\dfrac{9\pi k^2}{2}=72\pi \Rightarrow k^2=16 \Rightarrow k=4$",
  truth=lambda: solve(pi*ig((3*sqrt(x))**2, (x, 0, k24)) - 72*pi, k24)[0], tag='الحجوم الدورانية: إيجاد ثابت'),
# [n24-37] NEW (not in papers 1-10; another form in f17q37): which function satisfies a differential equation (check by substitution, or solve:
# x dy/dx = 3y gives y = A x^3); source: 2008 book (the meaning of a solution of a differential equation); template 2024 #11
# (general solution of a separated equation, four solutions as options); options = 2x2 grid: the constant multiplies
# (ln|y| = 3 ln|x| + c -> y = A x^3) or is added (y = x^3 + 2) x the power 3 or 1/3 (3 dy/y = dx/x, the 3 on the wrong side)
IndexQ('f24q37', U5[6], 'easy',
  r"أيُّ الاقترانات الآتية يُحقّق المعادلة التفاضلية: $x\dfrac{dy}{dx}=3y$ ؟",
  [O(r'y=2x^{3}', 2*x**3, 'eq'), O(r'y=x^{3}+2', x**3 + 2, 'eq'),
   O(r'y=2\sqrt[3]{x}', 2*x**R(1, 3), 'eq'), O(r'y=\sqrt[3]{x}+2', x**R(1, 3) + 2, 'eq')],
  r"$y=2x^3 \Rightarrow \dfrac{dy}{dx}=6x^2$ ، و $x\dfrac{dy}{dx}=6x^3=3\left(2x^3\right)=3y$ ✔" "\n"
  r"أو بالحل: $\dfrac{dy}{y}=\dfrac{3\,dx}{x} \Rightarrow \ln|y|=3\ln|x|+c \Rightarrow y=Ax^3$",
  truth=lambda vals: only(vals, lambda Y_: same(x*diff(Y_, x) - 3*Y_, 0)), tag='المعادلات التفاضلية: التحقق من الحل'),
]
