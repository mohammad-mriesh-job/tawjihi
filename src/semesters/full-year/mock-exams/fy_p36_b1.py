"""Full-year mock paper 36, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template."""
from s2_helpers import *
from u5_helpers import ode_gen_ok
from fy_helpers import *


def f36_area_split(f_, a_, b_):
    """f36q34: the area between f and the x-axis on [a, b], split at the zeros of f inside (each part taken positive)"""
    cuts = [a_] + sorted(z_ for z_ in solve(f_, x) if z_.is_real and a_ < z_ < b_) + [b_]
    return sum(Abs(ig(f_, (x, lo, hi))) for lo, hi in zip(cuts, cuts[1:]))


B36_1 = [
# ---------------- unit 5
# [bg5.1-2] BOOK gap (not in papers 1-30): the laws of exponents on e first, a root or a reciprocal of e^(ax + b) becomes one
# exponential; book S2 p. 9 Ex 1.3, p. 10 check c (sqrt(e^(1 - x))), p. 22 ex 2, 5, 11; template 2024s #1 (a definite integral of an
# exponential, the chain factor divided): here the root in the DENOMINATOR, 2/sqrt(e^x) = 2e^(-x/2) on [0, ln 16] = 3 (f21q30's
# velocity e^(t/2) is written as a power; papers 1-35 never ask the root or the reciprocal of e^(...)); options = 2x2 grid: the
# half of the exponent kept or lost at the upper limit (e^(-ln16/2) = 1/4, or e^(-ln16) = 1/16) x the chain factor -1/2 divided
# (x(-2)) or multiplied (x(-1/2))
Q('f36q26', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{0}^{\ln 16}«0»\,dx$ هي:", (r'\frac{2}{\sqrt{e^{x}}}', 2/sqrt(exp(x)))),
  [O('3', 3), O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{15}{4}', R(15, 4)), O(r'\frac{15}{16}', R(15, 16))],
  r"$\dfrac{2}{\sqrt{e^x}}=\dfrac{2}{e^{\frac x2}}=2e^{-\frac x2}$" "\n"
  r"$\displaystyle\int_0^{\ln16}2e^{-\frac x2}dx=\left[-4e^{-\frac x2}\right]_0^{\ln16}=-4\left(\frac14-1\right)=3$",
  truth=ig(2/sqrt(exp(x)), (x, 0, log(16))), tag='التكامل المحدود للاقتران الأسي'),
# [bg5.1-17] BOOK gap (not in papers 1-30): the position from a piecewise velocity formula, continuous at the break, and the start;
# book S2 p. 25 ex 57-58 (v = 2t + 4 on [0, 6], 20 - (t - 8)^2 on (6, 10]); template 2025s #7 (position at time T from v(t) and
# s(0) != 0) with the break of 2023s #4 (a definite integral across the break of a piecewise function): here v = 3t^2 on [0, 2] and
# 4t + 4 on (2, 6] (both 12 at t = 2), s(0) = 3 m -> s(4) = 3 + 8 + 32 = 43 m (f1q29, f15q29, f21q30: one formula; f2q28: a
# piecewise integral without motion; f16q29: a v-t graph); options = the list of slips: the first formula used up to t = 4 (67),
# the second formula from t = 0 (51), the start forgotten (40)
Q('f36q27', U5[1], 'medium',
  r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=\begin{cases}3t^{2}, & 0\le t\le 2\\ 4t+4, & 2<t\le 6\end{cases}$ ، حيث $t$ الزمن بالثواني، و $v$ سرعته بالمتر لكلّ ثانية. إذا كان الموقع الابتدائي للجُسيم $s(0)=3$ m ، فإنّ موقعه بعد $4$ ثوانٍ من بدء الحركة هو:",
  [O('43', 43, units='m'), O('67', 67, units='m'), O('51', 51, units='m'), O('40', 40, units='m')],
  r"$s(4)=s(0)+\displaystyle\int_0^2 3t^2\,dt+\int_2^4(4t+4)\,dt=3+\Big[t^3\Big]_0^2+\Big[2t^2+4t\Big]_2^4$" "\n"
  r"$s(4)=3+8+(48-16)=43\ \text{m}$",
  truth=3 + ig(Piecewise((3*t**2, t <= 2), (4*t + 4, True)), (t, 0, 4)), tag='الحركة: الموقع بمعلومية الموقع الابتدائي'),
# [x2] 2026r #1: integral of k e^(mx) + a^(mx) with one chain factor m; published m = 2, 3, 4, 5 and 1/2 (8e^(4x) + 5^(4x),
# 6^(5x) + 15e^(5x), 3e^(x/2) + 5^(x/2), 3e^(2x) + 3^(2x), 9e^(3x) + 7^(3x), 6e^(3x) + 5^(2x)), always POSITIVE; here a NEGATIVE chain
# factor m = -3, 6e^(-3x) + 2^(-3x) -> -2e^(-3x) - 2^(-3x)/(3 ln 2) (the sign comes from dividing by -3); options = the model's grid:
# the coefficient 6/(-3) kept or the 6 lost (-e^(-3x)/3) x the chain factor -3 divided under 2^(-3x) or not (2^(-3x)/ln 2 alone)
Q('f36q28', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'6e^{-3x}+2^{-3x}', 6*exp(-3*x) + 2**(-3*x))),
  [A(r'-2e^{-3x}-\frac{2^{-3x}}{3\ln 2}+C', -2*exp(-3*x) - 2**(-3*x)/(3*log(2))),
   A(r'-2e^{-3x}+\frac{2^{-3x}}{\ln 2}+C', -2*exp(-3*x) + 2**(-3*x)/log(2)),
   A(r'-\frac{1}{3}e^{-3x}-\frac{2^{-3x}}{3\ln 2}+C', -exp(-3*x)/3 - 2**(-3*x)/(3*log(2))),
   A(r'-\frac{1}{3}e^{-3x}+\frac{2^{-3x}}{\ln 2}+C', -exp(-3*x)/3 + 2**(-3*x)/log(2))],
  r"$\displaystyle\int6e^{-3x}dx=\frac{6e^{-3x}}{-3}=-2e^{-3x}$ ، و $\displaystyle\int2^{-3x}dx=\frac{2^{-3x}}{-3\ln2}$" "\n"
  r"الناتج: $-2e^{-3x}-\dfrac{2^{-3x}}{3\ln2}+C$",
  truth=6*exp(-3*x) + 2**(-3*x), tag='تكامل الاقتران الأسي'),
# [i6] 2025 #1: a quotient that sum-to-product turns into a constant; published: a difference of cosines below (f3q28) or on top
# (f13q28), a difference of sines below (f23q28), a sum of cosines on top (n9q3), a sum of sines below (u5e19q2); here a DIFFERENCE
# OF SINES ON TOP, sin 5x - sin x = 2 cos 3x sin 2x, over 4 cos 3x sin 2x -> 1/2, the integral x/2 + C; options = 2x2 grid: the
# sign ((A - B)/2 reversed: sin(-2x)) x the factor 2 of the identity kept (1/2) or lost (1/4)
Q('f36q29', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin 5x-\sin x}{4\cos 3x\,\sin 2x}', (sin(5*x) - sin(x))/(4*cos(3*x)*sin(2*x)))),
  [A(r'\frac{1}{2}x+C', x/2), A(r'-\frac{1}{2}x+C', -x/2), A(r'\frac{1}{4}x+C', x/4), A(r'-\frac{1}{4}x+C', -x/4)],
  r"$\sin5x-\sin x=2\cos\frac{5x+x}{2}\sin\frac{5x-x}{2}=2\cos3x\sin2x$" "\n"
  r"المقدار $\dfrac{2\cos3x\sin2x}{4\cos3x\sin2x}=\dfrac12$ ، إذن التكامل $\dfrac12x+C$",
  truth=(sin(5*x) - sin(x))/(4*cos(3*x)*sin(2*x)), tag='تكامل باستعمال تحويل المجموع إلى ضرب'),
# [i5] 2024s #2: 1/(sin^2 x cos^2 x) = 4 csc^2 2x (the double angle); published: angles x/2 (u5e7q1), x (model, 3/(sin x cos x)^2),
# 2x (f2q27, sec^2 2x csc^2 2x), 3x (n10q1), 4x (f17q26), all INDEFINITE; here another question on the object, a DEFINITE integral,
# with a new angle x/4: 1/(sin^2(x/4) cos^2(x/4)) = 4 csc^2(x/2) on [pi/3, pi] -> [-8 cot(x/2)] = 8 sqrt3; options = 2x2 grid: the
# 4 of the double angle kept or lost (csc^2(x/2) alone: 2 sqrt3, the same value as multiplying by the chain factor 1/2) x the sign
# of the antiderivative of csc^2 (-cot)
Q('f36q30', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{\frac{\pi}{3}}^{\pi}«0»\,dx$ هي:", (r'\frac{1}{\sin^{2}\frac{x}{4}\cos^{2}\frac{x}{4}}', 1/(sin(x/4)**2*cos(x/4)**2))),
  [O(r'8\sqrt{3}', 8*sqrt(3)), O(r'-8\sqrt{3}', -8*sqrt(3)), O(r'2\sqrt{3}', 2*sqrt(3)), O(r'-2\sqrt{3}', -2*sqrt(3))],
  r"$\sin\frac x4\cos\frac x4=\dfrac12\sin\frac x2$ ، إذن $\dfrac{1}{\sin^2\frac x4\cos^2\frac x4}=\dfrac{1}{\frac14\sin^2\frac x2}=4\csc^2\frac x2$" "\n"
  r"$\displaystyle\int_{\frac\pi3}^{\pi}4\csc^2\frac x2\,dx=\left[-8\cot\frac x2\right]_{\frac\pi3}^{\pi}=-8\left(\cot\frac\pi2-\cot\frac\pi6\right)=-8\left(0-\sqrt3\right)=8\sqrt3$",
  truth=num(Integral(1/(sin(x/4)**2*cos(x/4)**2), (x, pi/3, pi))), tag='تكامل باستعمال متطابقات ضعف الزاوية'),
# [bg5.2-10] BOOK gap (not in papers 1-30): the leftover x written in u when the root of the linear inner is in the DENOMINATOR and
# the inner's coefficient is not +-1; book S2 pp. 30-31 Ex 2.1, p. 32 check a, p. 42 ex 2, 4, 12; template 2026r #9 / 2024s #10
# (definite integral of x sqrt(x + c), the leftover x written as u - c): here x/sqrt(3x + 1) on [0, 5], u = 3x + 1 (1 to 16),
# x = (u - 1)/3, dx = du/3 -> (1/9)[(2/3)u^(3/2) - 2u^(1/2)] = 4 (f33q32: x/sqrt(x + 1), coefficient 1; n5q8: x/sqrt(2x - 1));
# options = 2x2 grid: both thirds kept (1/9) or one lost (1/3) x x = (u - 1)/3 or (u + 1)/3
Q('f36q31', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{5}«0»\,dx$ هي:", (r'\frac{x}{\sqrt{3x+1}}', x/sqrt(3*x + 1))),
  [O('4', 4), O('12', 12), O(r'\frac{16}{3}', R(16, 3)), O('16', 16)],
  r"$u=3x+1 \Rightarrow x=\dfrac{u-1}{3}$ ، $dx=\dfrac13\,du$ ، والحدود: $x=0 \Rightarrow u=1$ ، $x=5 \Rightarrow u=16$" "\n"
  r"$\displaystyle\int_1^{16}\frac{\frac{u-1}{3}}{\sqrt u}\cdot\frac13\,du=\frac19\int_1^{16}\left(u^{\frac12}-u^{-\frac12}\right)du=\frac19\left[\frac23u^{\frac32}-2u^{\frac12}\right]_1^{16}=\frac19\left(42-6\right)=4$",
  truth=ig(x/sqrt(3*x + 1), (x, 0, 5)), tag='التكامل المحدود بالتعويض'),
# [bg5.2-14] BOOK gap (not in papers 1-30): motion with a substitution and a constant omega: v = sin(wt) cos^2(wt) from the origin ->
# s = (1 - cos^3(wt))/(3w); book S2 p. 43 ex 36; template 2024s #7 (position at time T from a trig velocity, from the origin) with the
# substitution of 2026r #10 (a power of cos times sin, u = cos): here w = 1/2, v = sin(t/2) cos^2(t/2), s(0) = 0 -> s(t) =
# (2/3)(1 - cos^3(t/2)), s(pi) = 2/3 m (f15q29, f21q30: direct antiderivatives; f6q31: sin cos^n without motion); options = the list
# of slips: the constant from s(0) = 0 forgotten (0), the chain factor 1/2 multiplied (1/6), the 1/3 of u^3 lost (2)
Q('f36q32', U5[2], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ سرعته بالمتر لكلّ ثانية. إذا بدأ الجُسيم حركته من نقطة الأصل، فإنّ موقعه عندما $t=\pi$ هو:",
    (r'\sin\frac{t}{2}\cos^{2}\frac{t}{2}', sin(t/2)*cos(t/2)**2)),
  [O(r'\frac{2}{3}', R(2, 3), units='m'), O('0', 0, units='m'), O(r'\frac{1}{6}', R(1, 6), units='m'), O('2', 2, units='m')],
  r"$u=\cos\frac t2 \Rightarrow du=-\dfrac12\sin\frac t2\,dt$ ، إذن $s(t)=\displaystyle\int-2u^2\,du=-\frac23\cos^3\frac t2+C$" "\n"
  r"$s(0)=0 \Rightarrow -\dfrac23+C=0 \Rightarrow C=\dfrac23$ ، و $s(\pi)=-\dfrac23\cos^3\dfrac\pi2+\dfrac23=\dfrac23\ \text{m}$",
  truth=ig(sin(t/2)*cos(t/2)**2, (t, 0, pi)), tag='الحركة: الموقع بمعلومية الموقع الابتدائي'),
# [bg5.3-1] BOOK gap (not in papers 1-30): an improper fraction over a factorable QUADRATIC: long division, then partial fractions of
# the remainder; book S2 pp. 50-51 Ex 4 ((3x^4 - 1)/(x^2 - 1)), check p. 51, ex 11-13; templates 2025 #2 / 2026r #3 (an improper
# fraction, divide first) with 2026r #7 (two linear factors): here (x^2 + 4)/(x^2 - 4) = 1 + 8/(x^2 - 4) = 1 + 2/(x - 2) - 2/(x + 2)
# -> x + 2 ln|(x - 2)/(x + 2)| + C (f2q33, f18q33, f24q33: linear divisors only); options = 2x2 grid: the quotient x kept or lost
# (decomposing without dividing gives exactly the log part) x the ratio (x - 2)/(x + 2) right or inverted
Q('f36q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x^{2}+4}{x^{2}-4}', (x**2 + 4)/(x**2 - 4))),
  [A(r'x+2\ln\left|\frac{x-2}{x+2}\right|+C', x + 2*log((x - 2)/(x + 2))), A(r'x+2\ln\left|\frac{x+2}{x-2}\right|+C', x + 2*log((x + 2)/(x - 2))),
   A(r'2\ln\left|\frac{x-2}{x+2}\right|+C', 2*log((x - 2)/(x + 2))), A(r'2\ln\left|\frac{x+2}{x-2}\right|+C', 2*log((x + 2)/(x - 2)))],
  r"بالقسمة: $\dfrac{x^2+4}{x^2-4}=1+\dfrac{8}{x^2-4}$ ، و $\dfrac{8}{(x-2)(x+2)}=\dfrac{2}{x-2}-\dfrac{2}{x+2}$" "\n"
  r"$\displaystyle\int\left(1+\frac{2}{x-2}-\frac{2}{x+2}\right)dx=x+2\ln|x-2|-2\ln|x+2|+C=x+2\ln\left|\frac{x-2}{x+2}\right|+C$",
  truth=(x**2 + 4)/(x**2 - 4), tag='التكامل بالكسور الجزئية: كسر غير فعلي'),
# [bg5.4-7] BOOK gap (not in papers 1-30): the area of a region that needs integration by parts, where the curve crosses the
# x-axis (split at the zero); book S2 p. 70 ex 33-34, p. 71 HOTS 43-44 (x e^(2x) on [-1/2, 1/2]); template 2026r #8 (the area
# between a curve, the x-axis and two given lines, the antiderivative by a technique of the lesson): here (1 + ln x)/x^2 on
# [1/e^2, 1] (the ministry's x^n ln x form with n = -2, one round of parts), the zero x = 1/e inside, F = -(2 + ln x)/x: below the
# axis e, above it e - 2 -> 2e - 2 (by parts only in volumes so far: f8q35, f17q36, f23q36 cross the axis with polynomial or trig
# curves; the published by-parts integrands x e^x, x e^(2x), (x - 1)e^x of u5e20q11, x sin x of n8q15, x cos x, ln x of n5q14,
# x ln x and their rescalings are avoided); options = the list of slips: the signed integral taken positive (2), the part below
# the axis only (e), the part above only (e - 2)
Q('f36q34', U5[4], 'hard',
  F(r"مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيمين: $x=\frac{1}{e^{2}}\ ,\ x=1$ (بالوحدات المربعة) هي:", (r'\frac{1+\ln x}{x^{2}}', (1 + log(x))/x**2)),
  [O(r'2e-2', 2*E - 2), O('2', 2), O('e', E), O(r'e-2', E - 2)],
  r"بالأجزاء: $\displaystyle\int\frac{1+\ln x}{x^2}\,dx=-\frac{1+\ln x}{x}+\int\frac{dx}{x^2}=-\frac{2+\ln x}{x}$ ، والمنحنى يقطع المحور $x$ عند $x=\frac1e$" "\n"
  r"$\displaystyle\int_{1/e^2}^{1/e}=-e-0=-e<0$ ، و $\displaystyle\int_{1/e}^{1}=-2-(-e)=e-2$ ، إذن المساحة $e+(e-2)=2e-2$",
  truth=f36_area_split((1 + log(x))/x**2, 1/E**2, 1), tag='المساحة بين منحنى والمحور x'),
# [a10] E (expected; essay 2025 Q3a: 2 + sin x and y = 2 on [0, pi], washers), template 2026 #36 (limits not printed): published
# 1 + 2 sin x on [0, pi] (f10q36, a hump), 3 - 2 sin x on [0, pi] (f12q36, a dip), 3 + sin 2x on [0, pi/2] (f22q35), 5 + 2 cos x on
# [0, pi/2] from the y-axis (f28q35), 1 + cos x on [-pi/2, pi/2] (u5e16q11, a hump); here the DIP of a cosine around the y-axis,
# 3 - cos x below y = 3 over [-pi/2, pi/2] (limits from cos x = 0): the outer radius is the line, pi int (6 cos x - cos^2 x) =
# 12pi - pi^2/2; options = f12q36's design: the sign of cos^2 x lost when the bracket is subtracted, (g - f)^2 instead of g^2 - f^2,
# pi forgotten
Q('f36q35', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'3-\cos x', 3 - cos(x)), (r'3', Integer(3))),
  [O(r'12\pi-\frac{\pi^{2}}{2}', 12*pi - pi**2/2), O(r'12\pi+\frac{\pi^{2}}{2}', 12*pi + pi**2/2), O(r'\frac{\pi^{2}}{2}', pi**2/2), O(r'12-\frac{\pi}{2}', 12 - pi/2)],
  r"$3-\cos x=3 \Rightarrow \cos x=0$ ، فالمنطقة على $\left[-\frac\pi2,\frac\pi2\right]$ ، والمستقيم $y=3$ هو الأبعد عن المحور: $V=\pi\displaystyle\int_{-\pi/2}^{\pi/2}\left(3^2-(3-\cos x)^2\right)dx=\pi\int_{-\pi/2}^{\pi/2}(6\cos x-\cos^2x)\,dx$" "\n"
  r"$V=\pi\left(12-\dfrac\pi2\right)=12\pi-\dfrac{\pi^2}{2}$",
  truth=pi*ig(9 - (3 - cos(x))**2, (x, -pi/2, pi/2)),
  figure=figure('f36q35', bare_area([(3 - cos(x), '#1f5fbf'), (Integer(3) + 0*x, '#d04a1a')], [(Integer(3) + 0*x, 3 - cos(x), -pi/2, pi/2)],
                                    (-3.9, 3.9), (-0.8, 4.9), [(2.15, 4.25, r'$f(x)$', '#1f5fbf'), (-3.75, 2.45, r'$g(x)$', '#d04a1a')]), 3.8, 2.8),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [a4] 2025s #3: area under a cubic with a double zero between its zeros (figure without numbers); published: every x(c - x)^2 or
# x^2(c - x) with c = 1 ... 4, x(3 - 2x)^2, x(4 - 3x)^2, 2x^3 - 3x^2 (below the axis), all with a zero AT THE ORIGIN; here both zeros
# off the origin, (x + 2)(x - 4)^2 = x^3 - 6x^2 + 32 (a crossing zero -2 left of the y-axis, the double zero 4 right of it, the region
# across the y-axis) -> [x^4/4 - 2x^3 + 32x] from -2 to 4 = 64 + 44 = 108; options = the list of slips: the region taken from the
# origin as in the published figures (64), the value -44 at the lower limit added with its sign (20), the square of (x - 4) dropped (36)
Q('f36q36', U5[5], 'medium',
  F(r"إذا كان الاقتران المُبيّن مُنحناه في الشكل الآتي هو: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'(x+2)(x-4)^{2}', (x + 2)*(x - 4)**2)),
  [O('108', 108), O('64', 64), O('20', 20), O('36', 36)],
  r"المنحنى يقطع المحور $x$ عند $x=-2$ ويمسّه عند $x=4$ ، و $(x+2)(x-4)^2=x^3-6x^2+32$" "\n"
  r"$\displaystyle\int_{-2}^{4}\left(x^3-6x^2+32\right)dx=\left[\frac{x^4}{4}-2x^3+32x\right]_{-2}^{4}=64-(-44)=108$",
  truth=(lambda r_: Abs(ig((x + 2)*(x - 4)**2, (x, min(r_), max(r_)))))(solve((x + 2)*(x - 4)**2, x)),
  figure=figure('f36q36', bare_area([((x + 2)*(x - 4)**2, '#1f5fbf')], [((x + 2)*(x - 4)**2, 0*x, -2, 4)], (-3.3, 5.9), (-7, 38),
                                    [(1.35, 31.0, r'$f(x)$', '#1f5fbf')]), 3.6, 3.0),
  tag='المساحة تحت منحنى من الشكل'),
# [e1] 2026 #37: dy/dx = 1/(sin^2 x cos^2 y), separable, the power reduction on the y side; earlier uses: f5q37 (sec^2 x / cos^2 y),
# f10q37 (csc x cot x / cos^2 y), f12q37 (sec x tan x / cos^2 y), f22q37 (cos^2 x / cos y, the reduction on the x side; published x
# sides: csc^2 x, sec^2 x, sec x tan x, csc x cot x, sin x, cos x, sin^2 x); here a new x side, tan x / cos^2 y: the x side is the
# logarithmic integral of tan x = -ln|cos x| (2023 #3's cot, the other ratio) -> y/2 + (1/4) sin 2y = -ln|cos x| + C; options = the
# model's grid: 1/4 vs 1/2 in front of sin 2y (the chain factor 2 divided or not) x the sign of the integral of tan x
IndexQ('f36q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ هو:", (r'\frac{\tan x}{\cos^{2}y}', tan(x)/cos(y)**2)),
  [O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=-\ln|\cos x|+C', y/2 + sin(2*y)/4 + log(cos(x)) - Cc, 'rel'),
   O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=\ln|\cos x|+C', y/2 + sin(2*y)/4 - log(cos(x)) - Cc, 'rel'),
   O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=-\ln|\cos x|+C', y/2 + sin(2*y)/2 + log(cos(x)) - Cc, 'rel'),
   O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=\ln|\cos x|+C', y/2 + sin(2*y)/2 - log(cos(x)) - Cc, 'rel')],
  r"$\cos^2y\,dy=\tan x\,dx$ ، و $\cos^2y=\dfrac{1+\cos2y}{2}$ ، و $\displaystyle\int\tan x\,dx=-\ln|\cos x|$" "\n"
  r"إذن $\dfrac12y+\dfrac14\sin2y=-\ln|\cos x|+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, tan(x)/cos(y)**2)), tag='المعادلات التفاضلية: الحل العام'),
]
