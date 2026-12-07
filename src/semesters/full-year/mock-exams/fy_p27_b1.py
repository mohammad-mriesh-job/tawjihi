"""Full-year mock paper 27, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from fy_helpers import *
import numpy as np

f31_27 = interpolate([(1, 2), (2, 5), (8, 14)], x)      # item 31: any f with these values (only f(1), f(8) matter)
RHS37_27 = y*cos(x) + y - cos(x) - 1                    # item 37: = (cos x + 1)(y - 1)


def ok27_37(F_):
    """item 37: F(x, y) = 0 solves y' = RHS37_27 and passes (pi, 0); ln|u| is read as ln u, so |.| is put back for the point (ln|0 - 1| = 0)."""
    if not same(simplify(-diff(F_, x)/diff(F_, y) - RHS37_27), 0):
        return False
    return same(F_.replace(log, lambda u_: log(Abs(u_))).subs({x: pi, y: 0}), 0)


def fig_ic27():
    """item 29: the curve y = -e^(-x) + x^2 + 3 on a grid, its y-intercept (0, 2) marked (the initial condition is read here)"""
    def draw(fig, ax):
        axes_style(ax, (-2.5, 2.1), (-1.5, 5.7), grid=True)
        xs = np.linspace(-1.84, 1.45, 400)
        ax.plot(xs, -np.exp(-xs) + xs**2 + 3, color='#1f5fbf', lw=2)
        ax.plot([0], [2], 'o', color='#d04a1a', ms=5, zorder=5)
        ax.set_xticks([-2, -1, 1, 2]); ax.set_yticks([-1, 1, 2, 3, 4, 5])
        ax.tick_params(axis='y', pad=7)
    return draw


B27_1 = [
# ---------------- unit 5
# [o2] E (old curriculum: 2022 #13, 2021 #4, 2022s #7, 2022 #4: factor and cancel first), template 2026 #31 (simplify, then
# the power rule): the directive's third form, the root of a perfect square, sqrt(x^2 - 8x + 16) = |x - 4| on [0, 2] where
# x - 4 < 0 (published: the sum of cubes (x^3 + 27)/(x + 3), the difference of squares (4x^2 - 25)/(2x + 5), (x^3 - 8)/(x - 2));
# options = 2x2 grid: the root opened as x - 4 (no absolute value: the sign) x the 1/2 of x^2/2 kept or forgotten
Q('f27q26', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{0}^{2}«0»\,dx$ هي:", (r'\sqrt{x^{2}-8x+16}', sqrt(x**2 - 8*x + 16))),
  [O('6', 6), O('-6', -6), O('4', 4), O('-4', -4)],
  r"$\sqrt{x^2-8x+16}=\sqrt{(x-4)^2}=|x-4|$ ، وعلى الفترة $[0,\,2]$: $x-4<0$ ، إذن $|x-4|=4-x$" "\n"
  r"$\displaystyle\int_0^2(4-x)\,dx=\left[4x-\frac{x^2}{2}\right]_0^2=8-2=6$",
  truth=num(Integral(sqrt(x**2 - 8*x + 16), (x, 0, 2))), tag='التكامل بعد التبسيط'),
# [x2] 2026r #1: k e^(mx) + a^(mx) with one chain factor m; published m = 2, 3, 4, 5 (8e^(4x) + 5^(4x), 6^(5x) + 15e^(5x),
# 3e^(2x) + 3^(2x), 9e^(3x) + 7^(3x), 6e^(3x) + 5^(2x)), always an integer; here a fractional chain factor m = 1/2,
# 3e^(x/2) + 5^(x/2): dividing by 1/2 multiplies by 2 in both terms; options = the model's grid: the coefficient of the e term
# divided by 1/2 (6) or multiplied by it (3/2) x the chain factor divided under 5^(x/2) (2/ln 5) or forgotten (1/ln 5)
Q('f27q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'3e^{\frac{x}{2}}+5^{\frac{x}{2}}', 3*exp(x/2) + 5**(x/2))),
  [A(r'6e^{\frac{x}{2}}+\frac{2\cdot 5^{\frac{x}{2}}}{\ln 5}+C', 6*exp(x/2) + 2*5**(x/2)/log(5)),
   A(r'6e^{\frac{x}{2}}+\frac{5^{\frac{x}{2}}}{\ln 5}+C', 6*exp(x/2) + 5**(x/2)/log(5)),
   A(r'\frac{3}{2}e^{\frac{x}{2}}+\frac{2\cdot 5^{\frac{x}{2}}}{\ln 5}+C', R(3, 2)*exp(x/2) + 2*5**(x/2)/log(5)),
   A(r'\frac{3}{2}e^{\frac{x}{2}}+\frac{5^{\frac{x}{2}}}{\ln 5}+C', R(3, 2)*exp(x/2) + 5**(x/2)/log(5))],
  r"$\displaystyle\int e^{\frac x2}dx=\frac{e^{\frac x2}}{\frac12}=2e^{\frac x2}$ ، و $\displaystyle\int5^{\frac x2}dx=\frac{5^{\frac x2}}{\frac12\ln5}=\frac{2\cdot5^{\frac x2}}{\ln5}$" "\n"
  r"الناتج: $6e^{\frac x2}+\dfrac{2\cdot5^{\frac x2}}{\ln5}+C$",
  truth=3*exp(x/2) + 5**(x/2), tag='تكامل الاقتران الأسي'),
# [n27-28] NEW (not in papers 1-10; another form in f15q26): sin 3x / sin x simplified before integrating; source: old curriculum (other trig
# identities: sin 3x / sin x), semester-2 ANALYSIS section 10, source 3; template 2025 #1 (a trig quotient that an identity
# collapses; here to 1 + 2cos 2x, not to a constant): sin 3x - sin x = 2cos 2x sin x (or sin(2x + x) expanded), so
# sin 3x / sin x = 1 + 2cos 2x -> x + sin 2x + C (the published quotients i6 are sums over products, never sin 3x / sin x);
# options = 2x2 grid: the sign of the antiderivative of cos 2x (sin vs -sin) x the chain factor 2 divided or forgotten
Q('f27q28', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin 3x}{\sin x}', sin(3*x)/sin(x))),
  [A(r'x+\sin 2x+C', x + sin(2*x)), A(r'x-\sin 2x+C', x - sin(2*x)),
   A(r'x+2\sin 2x+C', x + 2*sin(2*x)), A(r'x-2\sin 2x+C', x - 2*sin(2*x))],
  r"$\sin3x-\sin x=2\cos\dfrac{3x+x}{2}\sin\dfrac{3x-x}{2}=2\cos2x\sin x$ ، إذن $\sin3x=\sin x+2\cos2x\sin x$" "\n"
  r"$\dfrac{\sin3x}{\sin x}=1+2\cos2x$ ، و $\displaystyle\int(1+2\cos2x)\,dx=x+\sin2x+C$",
  truth=sin(3*x)/sin(x), tag='تكامل باستعمال تحويل المجموع إلى ضرب'),
# [n27-29] NEW (not in papers 1-10; another form in f12q28): the curve from its slope, the point read from a figure (the y-intercept on a grid);
# source: old curriculum (an initial condition read from a figure), semester-2 ANALYSIS section 10, source 3; template
# 2026 #29 (the curve from dy/dx = e^(3x) - e^(-x) through (0, 2)): here dy/dx = e^(-x) + 2x (an exponential and a power,
# not the e^(kx) - e^(-x) pairs of c1 nor the c2-c4 forms), the curve drawn and meeting the y-axis at (0, 2); this item
# also stands for the c-codes of the lesson; options = the model's grid: the sign of the e^(-x) term (the integral of e^(-x)
# taken as +e^(-x)) x the constant (-1 moved to the other side with its sign kept: 2 - 1 instead of 2 + 1)
Q('f27q29', U5[1], 'medium',
  F(r"يُمثّل الاقتران: $\dfrac{dy}{dx}=«0»$ ميل المماس لمنحنى الاقتران $y$ المُبيَّن في الشكل الآتي. معتمدًا على الشكل، فإنّ قاعدة الاقتران $y$ هي:", (r'e^{-x}+2x', exp(-x) + 2*x)),
  [O(r'y=-e^{-x}+x^{2}+3', -exp(-x) + x**2 + 3, 'eq'), O(r'y=e^{-x}+x^{2}+1', exp(-x) + x**2 + 1, 'eq'),
   O(r'y=-e^{-x}+x^{2}+1', -exp(-x) + x**2 + 1, 'eq'), O(r'y=e^{-x}+x^{2}+3', exp(-x) + x**2 + 3, 'eq')],
  r"من الشكل: المنحنى يقطع المحور $y$ عند النقطة $(0,\,2)$" "\n"
  r"$y=\displaystyle\int\left(e^{-x}+2x\right)dx=-e^{-x}+x^2+C$ ، و $2=-e^{0}+0+C=-1+C \Rightarrow C=3$ ، إذن $y=-e^{-x}+x^2+3$",
  truth=(lambda F_: F_ + 2 - F_.subs(x, 0))(ig(exp(-x) + 2*x, x)),
  figure=figure('f27q29', fig_ic27(), 3.6, 3.6), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [i2] 2026r #2: (sec^2 x + tan^2 x)/(sec^2 x - tan^2 x), the denominator equal to 1; published: the model,
# (4csc^2 x - cot^2 x)/(csc^2 x - cot^2 x) (f4q27), 2csc^2 x - 1 (u5e6q1), all with two squared functions above; here one squared
# function with a coefficient and a constant above, (4tan^2 x - 1)/(sec^2 x - tan^2 x) = 4sec^2 x - 5 -> 4tan x - 5x (not u5e15's
# 3sec^2 x - 2, f11q27's 5sec^2 x - 3, f4q27's 3csc^2 x + 1, u5e6q1's 2csc^2 x - 1); options = the grid of f4q27: tan vs sec (the
# antiderivative of sec^2 confused with sec) x the x term (tan^2 = sec^2 - 1 right: -5x, or taken as sec^2 + 1: +3x)
Q('f27q30', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4\tan^{2}x-1}{\sec^{2}x-\tan^{2}x}', (4*tan(x)**2 - 1)/(sec(x)**2 - tan(x)**2))),
  [A(r'4\tan x-5x+C', 4*tan(x) - 5*x), A(r'4\tan x+3x+C', 4*tan(x) + 3*x),
   A(r'4\sec x-5x+C', 4*sec(x) - 5*x), A(r'4\sec x+3x+C', 4*sec(x) + 3*x)],
  r"$\sec^2x-\tan^2x=1$ ، والبسط $4\tan^2x-1=4(\sec^2x-1)-1=4\sec^2x-5$" "\n"
  r"$\displaystyle\int(4\sec^2x-5)\,dx=4\tan x-5x+C$",
  truth=(4*tan(x)**2 - 1)/(sec(x)**2 - tan(x)**2), tag='تكامل باستعمال متطابقات فيثاغورس'),
# [o5] E (old curriculum: 2023o #14), template 2023s #11: x f'(x^2 - 1) on [1, 2] from given values of f; published: x f'(x^2 - 2)
# on [2, 3], x f'(x^2 + 3) on [1, 2], x f'(x^2 + 1) on [1, 2], always x and a quadratic inside (the 1/2); here another family,
# x^2 f'(x^3) on [1, 2] (u = x^3 from 1 to 8, the 1/3); options = the model's grid: the 1/3 of du = 3x^2 dx kept or lost x f
# taken at the new limits 1, 8 or at the original limits 1, 2
Q('f27q31', U5[2], 'medium',
  r"إذا كان: $f(1)=2$ ، $f(2)=5$ ، $f(8)=14$ ، فإنّ قيمة $\displaystyle\int_{1}^{2}x^{2}\,f'(x^{3})\,dx$ هي:",
  [O('4', 4), O('12', 12), O('1', 1), O('3', 3)],
  r"$u=x^3 \Rightarrow du=3x^2\,dx$ ، والحدود: $x=1\to u=1$ ، $x=2\to u=8$" "\n"
  r"$\displaystyle\int_1^2x^2f'(x^3)\,dx=\frac13\int_1^8f'(u)\,du=\frac13\big(f(8)-f(1)\big)=\frac13(14-2)=4$",
  truth=ig(x**2*diff(f31_27, x).subs(x, x**3), (x, 1, 2)), tag='التكامل المحدود بالتعويض'),
# [l4] 2024s #9: e^x/(1 - e^x)^3, u = the bracket and du = -e^x dx; published and used: e^x, e^(-x), sin x and cos x over a power
# of (c +- the function) (sin x/(4 + cos x)^3, cos x/(2 - sin x)^4, ...), never tan; here the tan family, sec^2 x/(2 - tan x)^3
# (u = 2 - tan x, du = -sec^2 x dx) -> 1/(2(2 - tan x)^2) + C; options = the model's grid: the sign of du kept or lost x
# divided by the new power -2 or multiplied by it
Q('f27q32', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sec^{2}x}{(2-\tan x)^{3}}', sec(x)**2/(2 - tan(x))**3)),
  [A(r'\frac{1}{2(2-\tan x)^{2}}+C', 1/(2*(2 - tan(x))**2)), A(r'-\frac{1}{2(2-\tan x)^{2}}+C', -1/(2*(2 - tan(x))**2)),
   A(r'\frac{2}{(2-\tan x)^{2}}+C', 2/(2 - tan(x))**2), A(r'-\frac{2}{(2-\tan x)^{2}}+C', -2/(2 - tan(x))**2)],
  r"$u=2-\tan x \Rightarrow du=-\sec^2x\,dx$" "\n"
  r"$\displaystyle\int\frac{\sec^2x}{(2-\tan x)^3}\,dx=-\int u^{-3}\,du=-\frac{u^{-2}}{-2}=\frac{1}{2(2-\tan x)^2}+C$",
  truth=sec(x)**2/(2 - tan(x))**3, tag='التكامل بالتعويض: اقترانات مثلثية'),
# [f1] 2026 #33: (x^2 + 3)/(x^3 + x) = 3/x - 2x/(x^2 + 1); published: x^3 + bx with b = 1, 3, 4, 5, 6, 7 and the grouping forms
# (x - 1)(x^2 + 4), (x - 2)(x^2 + 3), (x + 2)(x^2 + 1), every numerator with an x^2 term; here a CONSTANT numerator, 18/(x^3 + 9x)
# = 2/x - 2x/(x^2 + 9) (A + B = 0: the x^2 terms cancel; B a multiple of 2x, no constant, as in the model); options = the
# model's grid: which ln carries which coefficient x the sign of the second term
Q('f27q33', U5[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{18}{x^{3}+9x}', 18/(x**3 + 9*x))),
  [A(r'2\ln|x|-\ln\left(x^{2}+9\right)+C', 2*log(x) - log(x**2 + 9)), A(r'\ln|x|-2\ln\left(x^{2}+9\right)+C', log(x) - 2*log(x**2 + 9)),
   A(r'2\ln|x|+\ln\left(x^{2}+9\right)+C', 2*log(x) + log(x**2 + 9)), A(r'\ln|x|+2\ln\left(x^{2}+9\right)+C', log(x) + 2*log(x**2 + 9))],
  r"$\dfrac{18}{x(x^2+9)}=\dfrac{A}{x}+\dfrac{Bx}{x^2+9} \Rightarrow 18=A(x^2+9)+Bx^2$: عند $x=0$: $A=2$ ، ومعامل $x^2$: $A+B=0 \Rightarrow B=-2$" "\n"
  r"$\displaystyle\int\left(\frac2x-\frac{2x}{x^2+9}\right)dx=2\ln|x|-\ln\left(x^2+9\right)+C$",
  truth=18/(x**3 + 9*x), tag='التكامل بالكسور الجزئية: عامل تربيعي'),
# [h8] E (expected; 2024s essay Q2a-2: e^(3x) cos 5x by parts twice), template 2023 #9: published e^(2x) cos x, e^(3x) sin x,
# e^(3x) cos 2x, e^(4x) sin 3x, always a positive exponent; here a NEGATIVE one, e^(-x) sin 2x (v = -e^(-x) in both rounds):
# I = -(1/5) e^(-x)(sin 2x + 2cos 2x) + C; options = 2x2 grid: v = -e^(-x) right or v = e^(-x) (the sign of the integral of
# e^(-x)) x the denominator a^2 + b^2 = 5 or -3 (the sign slip when -4I is moved to the left: I - 4I = -3I)
Q('f27q34', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'e^{-x}\sin 2x', exp(-x)*sin(2*x))),
  [A(r'-\frac{1}{5}e^{-x}\left(\sin 2x+2\cos 2x\right)+C', -exp(-x)*(sin(2*x) + 2*cos(2*x))/5),
   A(r'\frac{1}{3}e^{-x}\left(\sin 2x+2\cos 2x\right)+C', exp(-x)*(sin(2*x) + 2*cos(2*x))/3),
   A(r'\frac{1}{5}e^{-x}\left(\sin 2x-2\cos 2x\right)+C', exp(-x)*(sin(2*x) - 2*cos(2*x))/5),
   A(r'-\frac{1}{3}e^{-x}\left(\sin 2x-2\cos 2x\right)+C', -exp(-x)*(sin(2*x) - 2*cos(2*x))/3)],
  r"$I=\displaystyle\int e^{-x}\sin2x\,dx$: $u=\sin2x$ ، $dv=e^{-x}dx$ ، $v=-e^{-x}$: $I=-e^{-x}\sin2x+2\int e^{-x}\cos2x\,dx$" "\n"
  r"$\displaystyle\int e^{-x}\cos2x\,dx=-e^{-x}\cos2x-2I$ ، إذن $I=-e^{-x}\sin2x-2e^{-x}\cos2x-4I \Rightarrow 5I=-e^{-x}(\sin2x+2\cos2x)$",
  truth=exp(-x)*sin(2*x), tag='التكامل بالأجزاء: تكرار التكامل'),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36 (a curve and a vertical line on the
# figure): washers from a figure; published pairs: roots, lines, parabolas, a cubic, 1/x, 1 + 2 sin x, 3 - 2 sin x, never an
# exponential; here two exponentials meeting on the y-axis, e^x above e^(-x) from x = 0 (not printed) to the line x = 1:
# pi times the integral of e^(2x) - e^(-2x) = (pi/2)(e^2 + e^(-2) - 2); options = list: the right value, the integral of e^(-2x)
# taken as +e^(-2x)/2 (the lower limit then cancels), the radii not squared (pi times the area), (f - g)^2 instead of f^2 - g^2
Q('f27q35', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'e^{x}', exp(x)), (r'e^{-x}', exp(-x))),
  [O(r'\frac{\pi}{2}\left(e^{2}+e^{-2}-2\right)', pi*(E**2 + E**-2 - 2)/2), O(r'\frac{\pi}{2}\left(e^{2}-e^{-2}\right)', pi*(E**2 - E**-2)/2),
   O(r'\pi\left(e+e^{-1}-2\right)', pi*(E + 1/E - 2)), O(r'\frac{\pi}{2}\left(e^{2}-e^{-2}-4\right)', pi*(E**2 - E**-2 - 4)/2)],
  r"التقاطع: $e^x=e^{-x} \Rightarrow e^{2x}=1 \Rightarrow x=0$ ، و $e^x\ge e^{-x}$ على $[0,\,1]$" "\n"
  r"$V=\pi\displaystyle\int_0^1\left(e^{2x}-e^{-2x}\right)dx=\pi\left[\frac{e^{2x}}{2}+\frac{e^{-2x}}{2}\right]_0^1=\frac{\pi}{2}\left(e^2+e^{-2}-2\right)$",
  truth=pi*ig(exp(x)**2 - exp(-x)**2, (x, [s_ for s_ in solve(exp(x) - exp(-x), x) if s_.is_real][0], 1)),
  figure=figure('f27q35', bare_fill([(exp(x), '#1f5fbf'), (exp(-x), '#d04a1a')], (exp(x), exp(-x), 0, 1), (-1.1, 1.75), (-0.45, 3.4),
                                    [(1.12, 2.95, r'$f(x)$', '#1f5fbf'), (-0.78, 2.75, r'$g(x)$', '#d04a1a')], [(1, r'$x=1$', 1.6)]), 3.6, 3.2),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [a6] 2026 #36: the volume about the x-axis, pi times the integral of f^2; published a6 uses: f = sqrt(g) from a figure (ln x,
# x^n ln x, x e^x, (x - 1)e^x, e^(2x) - 1, ...) and the disc of sec x on [0, pi/3] (u5e8q11); here a stem-only form (as 2026 #35)
# with the curve family of 2026 #35, y = 3/x between x = 1 and x = 3 (k/x appears only in areas so far): f^2 = 9/x^2 ->
# 9pi(1 - 1/3) = 6pi; options = 2x2 grid: f squared or not (pi times the integral of 3/x = 3pi ln 3, the area times pi) x pi kept
# or forgotten
Q('f27q36', U5[5], 'easy',
  F(r"حجم المُجسَّم الناتج من دوران المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيمين: $x=1$ ، $x=3$ حول المحور $x$ (بالوحدات المكعبة) هو:", (r'\frac{3}{x}', 3/x)),
  [O(r'6\pi', 6*pi), O(r'3\pi\ln 3', 3*pi*log(3)), O('6', 6), O(r'3\ln 3', 3*log(3))],
  r"$V=\pi\displaystyle\int_1^3\left(\frac3x\right)^2dx=9\pi\int_1^3x^{-2}\,dx=9\pi\left[-\frac1x\right]_1^3=9\pi\left(-\frac13+1\right)=6\pi$",
  truth=pi*ig((3/x)**2, (x, 1, 3)), tag='الحجوم الدورانية حول المحور x'),
# [e8] E (expected; essays 2023s Q3b, 2024s Q3b), template 2026r #12: a right side that factors by grouping before separating; here a TRIG
# x-factor and the factor (y - 1): y cos x + y - cos x - 1 = y(cos x + 1) - (cos x + 1) = (cos x + 1)(y - 1), through (pi, 0), where
# ln|0 - 1| = 0 (published: 2xy + 2x - y - 1 = (2x - 1)(y + 1) through (2, 0), x^2 y - 4y + x^2 - 4 = (x^2 - 4)(y + 1) through (3, 0), both
# with y + 1 and a polynomial x-factor); options = the factor y - 1 or the slip y + 1 x the sign of the constant (0 = pi + C: C = -pi)
IndexQ('f27q37', U5[6], 'hard',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(\pi,\,0)$ هو:", (r'y\cos x+y-\cos x-1', RHS37_27)),
  [O(r'\ln|y-1|=x+\sin x-\pi', log(y - 1) - (x + sin(x) - pi), 'rel'), O(r'\ln|y-1|=x+\sin x+\pi', log(y - 1) - (x + sin(x) + pi), 'rel'),
   O(r'\ln|y+1|=x+\sin x-\pi', log(y + 1) - (x + sin(x) - pi), 'rel'), O(r'\ln|y+1|=x+\sin x+\pi', log(y + 1) - (x + sin(x) + pi), 'rel')],
  r"$y\cos x+y-\cos x-1=y(\cos x+1)-(\cos x+1)=(\cos x+1)(y-1)$" "\n"
  r"$\displaystyle\int\frac{dy}{y-1}=\int(\cos x+1)\,dx \Rightarrow \ln|y-1|=x+\sin x+C$ ، وعند $(\pi,0)$: $\ln1=0=\pi+0+C \Rightarrow C=-\pi$",
  truth=lambda vals: only(vals, ok27_37), tag='المعادلات التفاضلية: الحل الخاص'),
]
