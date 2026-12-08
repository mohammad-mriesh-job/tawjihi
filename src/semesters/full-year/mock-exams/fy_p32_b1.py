"""Full-year mock paper 32, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, ode_gen_ok
from fy_helpers import *
import numpy as np

ap32 = Symbol('a', positive=True)                                    # item 29: the parameter a > 0
VT30_32 = [(0, 0), (1, 3), (2, 0), (3, 3), (4, 0), (5, -2), (7, -2)]   # item 30: two forward triangles (+3, +3), then backward (-1, -4)


def fig_cap32(fig, ax):
    """f32q35: the decreasing curve of sqrt(e^3 - e^x) from the left of the y-axis down to its x-intercept (x = 3, not
    labelled); the first-quadrant region under it shaded; only 0 and f(x) labelled, as the ministry draws 2026 #36"""
    axes_style(ax, (-1.3, 4.1), (-0.7, 5.6), ticks=False)
    xs = np.concatenate([np.linspace(-1.15, 2.9, 600), 3 - np.geomspace(0.1, 1e-6, 300), [3.0]])
    ys = np.sqrt(np.maximum(np.exp(3) - np.exp(xs), 0))
    ax.plot(xs, ys, color='#1f5fbf', lw=1.8)
    ax.annotate('', xy=(xs[0], ys[0]), xytext=(xs[12], ys[12]),
                arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.4, mutation_scale=12))
    xr = xs[xs >= 0]
    ax.fill_between(xr, np.sqrt(np.maximum(np.exp(3) - np.exp(xr), 0)), 0*xr, color='#9cc3ef', alpha=0.85, lw=0)
    ax.text(1.75, 4.25, r'$f(x)$', color='#1f5fbf', fontsize=11)
    ax.text(-0.1, -0.16, '$0$', ha='right', va='top', fontsize=11)


def fig_cyl32(fig, ax):
    """f32q36: the region bounded by the two axes, the curve y = sqrt(x - 3) (from its x-intercept) and the line y = 2,
    shaded; no numbers on the axes except 0 (the limits come from the formulas)"""
    axes_style(ax, (-0.9, 9.8), (-0.55, 3.25), ticks=False)
    xs = np.concatenate([3 + np.geomspace(1e-6, 0.2, 200), np.linspace(3.2, 9.3, 400)])
    ax.plot(xs, np.sqrt(xs - 3), color='#1f5fbf', lw=1.8)
    ax.plot([-0.7, 9.3], [2, 2], color='#d04a1a', lw=1.6)
    xr = np.linspace(0, 7, 500)
    ax.fill_between(xr, 2 + 0*xr, np.sqrt(np.maximum(xr - 3, 0)), color='#9cc3ef', alpha=0.85, lw=0)
    ax.text(7.75, 2.62, r'$y=\sqrt{x-3}$', color='#1f5fbf', fontsize=11)
    ax.text(0.35, 2.17, r'$y=2$', color='#d04a1a', fontsize=11)
    ax.text(-0.12, -0.1, '$0$', ha='right', va='top', fontsize=11)


B32_1 = [
# ---------------- unit 5
# [bg5.1-13] BOOK gap (not in papers 1-30): a quotient of Pythagorean forms that is NOT 1, cot^2 x/(1 + cot^2 x) = cot^2 x/csc^2 x
# = cos^2 x, then power reduction (the papers' i2 quotients all have a denominator equal to 1: f27q30, f11q27; f22q26 integrates
# cos^2 4x as given); book S2 p. 23 ex 31; template 2026 #28 (an identity first, then the definite integral by power reduction):
# here on [pi/4, 3pi/4], where cot is defined on the whole interval -> pi/4 - 1/2; options = 2x2 grid: the quotient read as
# cos^2 x (right) or as sin^2 x (as tan^2 x/(1 + tan^2 x)) x the 1/2 of the identity kept or dropped
Q('f32q26', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{\frac{\pi}{4}}^{\frac{3\pi}{4}}«0»\,dx$ هي:", (r'\frac{\cot^{2}x}{1+\cot^{2}x}', cot(x)**2/(1 + cot(x)**2))),
  [O(r'\frac{\pi}{4}-\frac{1}{2}', pi/4 - R(1, 2)), O(r'\frac{\pi}{4}+\frac{1}{2}', pi/4 + R(1, 2)),
   O(r'\frac{\pi}{2}-1', pi/2 - 1), O(r'\frac{\pi}{2}+1', pi/2 + 1)],
  r"$1+\cot^2x=\csc^2x$ ، إذن $\dfrac{\cot^2x}{\csc^2x}=\dfrac{\cos^2x}{\sin^2x}\cdot\sin^2x=\cos^2x=\dfrac{1+\cos2x}{2}$" "\n"
  r"$\displaystyle\int_{\frac{\pi}{4}}^{\frac{3\pi}{4}}\frac{1+\cos2x}{2}\,dx=\left[\frac x2+\frac{\sin2x}{4}\right]_{\frac{\pi}{4}}^{\frac{3\pi}{4}}=\left(\frac{3\pi}{8}-\frac14\right)-\left(\frac{\pi}{8}+\frac14\right)=\frac{\pi}{4}-\frac12$",
  truth=num(Integral(cot(x)**2/(1 + cot(x)**2), (x, pi/4, 3*pi/4))), tag='تكامل باستعمال متطابقات فيثاغورس'),
# [bg5.1-15] BOOK gap (not in papers 1-30): an initial-value problem whose antiderivative is a special integral no initial-value
# item uses: the slope tan x (integral -ln|cos x|), and the point's cos(pi/3) = 1/2 puts a logarithm into the constant
# (-ln(1/2) = ln 2, so C = 2 - ln 2); book S2 p. 24 ex 41, 42; template 2026 #29 (the curve from dy/dx through a point;
# published initial-value slopes: exponentials, polynomials, sin, cos, sec^2, sec x tan x: f12q28, f28q37, f5q37); options = the
# grid of 2026 #29: the sign of the antiderivative of tan x (-ln|cos x| or ln|cos x|, with its constant from the point) x the
# sign of ln 2 in the constant (ln(1/2) read as ln 2)
Q('f32q27', U5[1], 'medium',
  F(r"يُمثّل الاقتران: $\dfrac{dy}{dx}=«0»$ ميل المماس لمنحنى الاقتران $y$ . إذا كان منحنى $y$ يمرّ بالنقطة $\left(\frac{\pi}{3},\,2\right)$ ، فإنّ قاعدة الاقتران $y$ هي:", (r'\tan x', tan(x))),
  [O(r'y=-\ln|\cos x|+2-\ln 2', -log(cos(x)) + 2 - log(2), 'eq'), O(r'y=\ln|\cos x|+2+\ln 2', log(cos(x)) + 2 + log(2), 'eq'),
   O(r'y=-\ln|\cos x|+2+\ln 2', -log(cos(x)) + 2 + log(2), 'eq'), O(r'y=\ln|\cos x|+2-\ln 2', log(cos(x)) + 2 - log(2), 'eq')],
  r"$y=\displaystyle\int\tan x\,dx=-\ln|\cos x|+C$" "\n"
  r"عند $\left(\frac{\pi}{3},\,2\right)$: $-\ln\dfrac12+C=2 \Rightarrow \ln2+C=2 \Rightarrow C=2-\ln2$ ، إذن $y=-\ln|\cos x|+2-\ln2$",
  truth=(lambda F_: F_ + 2 - F_.subs(x, pi/3))(integrate(tan(x), x)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [o6] E (expected: the antiderivative definition, old curriculum 2023o #2, 2022 #1, 2021s #1: differentiate a given indefinite
# integral), template 2026 #29; earlier uses: f1q30 (x ln x - x -> the rule of f), u5e16q4 (x e^(2x) -> f(1)), f30q26 (the quotient
# e^x / x -> f(2)); here a power of x times a TRIGONOMETRIC factor with a chain, the integral of f = x^2 cos 2x + C -> the rule of f
# (product rule, then (cos 2x)' = -2 sin 2x); replaces c2 here, so the paper does not ask "f from f' and a point" twice (q27);
# options = 2x2 grid: the term (x^2)' cos 2x = 2x cos 2x kept or lost (x^2 treated as a constant) x the sign of (cos 2x)' right or slipped
Q('f32q28', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int f(x)\,dx=«0»+C$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'x^{2}\cos 2x', x**2*cos(2*x))),
  [O(r'f(x)=2x\cos 2x-2x^{2}\sin 2x', 2*x*cos(2*x) - 2*x**2*sin(2*x), 'eq'), O(r'f(x)=2x\cos 2x+2x^{2}\sin 2x', 2*x*cos(2*x) + 2*x**2*sin(2*x), 'eq'),
   O(r'f(x)=-2x^{2}\sin 2x', -2*x**2*sin(2*x), 'eq'), O(r'f(x)=2x^{2}\sin 2x', 2*x**2*sin(2*x), 'eq')],
  r"$f(x)=\big(x^2\cos 2x\big)'=2x\cos 2x+x^2\cdot(-2\sin 2x)$" "\n"
  r"$f(x)=2x\cos 2x-2x^2\sin 2x$",
  truth=diff(x**2*cos(2*x), x), tag='الاقتران من تكامله غير المحدود'),
# [g2] 2024 #3: integral from 0 to a of 1/(a + x/2), the parameter cancels; published: 1/(a + x/k) for k = 2, 3, 4, 1/(a + 2x) on
# [0, 4a] (f1q28), 5/(5a + x) on [0, 10a] (f11q28), 4/(3a - x) on [0, 2a] (f22q28), all from 0; here the parameter in BOTH limits,
# 1/(3x - a) on [a, 3a] (3x - a from 2a to 8a, ratio 4, chain factor 1/3) -> (1/3) ln 4; options as the model = two constants
# (right, the chain factor 3 multiplied instead of divided) and two expressions in a (the upper-limit value alone, the lower
# value (1/3) ln 2a dropped, with each factor)
Q('f32q29', U5[1], 'hard',
  F(r"قيمة: $\displaystyle\int_{a}^{3a}«0»\,dx$ ، حيث $a>0$ ، هي:", (r'\frac{1}{3x-a}', 1/(3*x - a))),
  [O(r'\frac{1}{3}\ln 4', log(4)/3), O(r'3\ln 4', 3*log(4)), O(r'\frac{1}{3}\ln(8a)', log(8*a)/3), O(r'3\ln(8a)', 3*log(8*a))],
  r"$\displaystyle\int_a^{3a}\frac{dx}{3x-a}=\left[\frac13\ln|3x-a|\right]_a^{3a}=\frac13\ln(8a)-\frac13\ln(2a)=\frac13\ln\frac{8a}{2a}=\frac13\ln4$",
  truth=ig(1/(3*x - ap32), (x, ap32, 3*ap32)), tag='التكامل المحدود: ناتج لوغاريتمي'),
# [v1] 2023 #12 / 2024 #12: v-t graph and the start -> the final position; published shapes (papers 1-30, the unit and semester-2
# banks) have ONE forward stretch; here a new shape, two forward triangles (the particle stops for an instant at t = 2 and goes
# on forward, no change of direction), then backward: areas +3 +3 -1 -4 (displacement 1, distance 11), and a NEGATIVE start
# x = -3 (published starts 1 to 6); options = displacement or distance x start added or not (-2, 1, 8, 11)
Q('f32q30', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة المتجهة – الزمن لجُسيم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,7]$. إذا بدأ الجُسيم حركته من $x=-3$ عندما $t=0$ ، فإنّ الموقع النهائي للجُسيم هو:",
  [O('-2', -2, units='m'), O('1', 1, units='m'), O('8', 8, units='m'), O('11', 11, units='m')],
  r"الإزاحة: $(3+3)-(1+4)=1\ \text{m}$ (المساحة فوق المحور ناقص المساحة تحته)، والموقع النهائي: $-3+1=-2\ \text{m}$",
  truth=-3 + pw_integral(VT30_32, 0, 7), figure=figure('f32q30', vt5(VT30_32, 7, -2, 3), 4.0, 3.0), tag='الحركة من منحنى السرعة–الزمن'),
# [bg5.2-11] BOOK gap (not in papers 1-30): an inner whose derivative is a double angle, (cos^2 x)' = -2 sin x cos x = -sin 2x,
# here under a POWER (the papers use such inners only in f'/f, 2025s #6, or expand sin 2x first: f15q31, f26q31, f2q31); book S2
# p. 42 ex 10, p. 22 ex 13; template 2023s #7 / 2024s #3 (f'(x) f(x)^n by u = the inner): (2 + cos^2 x)^3 sin 2x ->
# -(1/4)(2 + cos^2 x)^4; options = 2x2 grid: the minus of du = -sin 2x dx kept or lost x 1/4 or 1/2 (the 2 of
# (cos^2 x)' = -2 sin x cos x forgotten, so that sin 2x dx = -2 du)
Q('f32q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'(2+\cos^{2}x)^{3}\sin 2x', (2 + cos(x)**2)**3*sin(2*x))),
  [A(r'-\frac{1}{4}(2+\cos^{2}x)^{4}+C', -(2 + cos(x)**2)**4/4), A(r'\frac{1}{4}(2+\cos^{2}x)^{4}+C', (2 + cos(x)**2)**4/4),
   A(r'-\frac{1}{2}(2+\cos^{2}x)^{4}+C', -(2 + cos(x)**2)**4/2), A(r'\frac{1}{2}(2+\cos^{2}x)^{4}+C', (2 + cos(x)**2)**4/2)],
  r"$u=2+\cos^2x \Rightarrow du=2\cos x\cdot(-\sin x)\,dx=-\sin2x\,dx$ ، أي $\sin2x\,dx=-du$" "\n"
  r"$\displaystyle\int u^3(-du)=-\frac{u^4}{4}+C=-\frac14(2+\cos^2x)^4+C$",
  truth=(2 + cos(x)**2)**3*sin(2*x), tag='التكامل بالتعويض: اقترانات مثلثية'),
# [bg5.2-13] BOOK gap (not in papers 1-30): an odd power of cos with a FRACTIONAL power of sin (r2 uses integer powers, f6q31;
# the one root, f25q32, is sqrt(cos x) sin 2x): cos^3 x/sqrt(sin x) = (1 - sin^2 x) sin^(-1/2) x cos x, u = sin x ->
# 2 sin^(1/2) x - (2/5) sin^(5/2) x; book S2 p. 42 ex 16; template 2024 #7 / 2026r #10 (cos^3 x sin^2 x with u = sin x);
# options = 2x2 grid: the sign of the second term (cos^2 x = 1 - sin^2 x right, or taken as 1 + sin^2 x) x divided by the new
# powers 1/2 and 5/2 or multiplied by them
Q('f32q32', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\cos^{3}x}{\sqrt{\sin x}}', cos(x)**3/sqrt(sin(x)))),
  [A(r'2(\sin x)^{\frac{1}{2}}-\frac{2}{5}(\sin x)^{\frac{5}{2}}+C', 2*sqrt(sin(x)) - R(2, 5)*sin(x)**R(5, 2)),
   A(r'2(\sin x)^{\frac{1}{2}}+\frac{2}{5}(\sin x)^{\frac{5}{2}}+C', 2*sqrt(sin(x)) + R(2, 5)*sin(x)**R(5, 2)),
   A(r'\frac{1}{2}(\sin x)^{\frac{1}{2}}-\frac{5}{2}(\sin x)^{\frac{5}{2}}+C', sqrt(sin(x))/2 - R(5, 2)*sin(x)**R(5, 2)),
   A(r'\frac{1}{2}(\sin x)^{\frac{1}{2}}+\frac{5}{2}(\sin x)^{\frac{5}{2}}+C', sqrt(sin(x))/2 + R(5, 2)*sin(x)**R(5, 2))],
  r"$\dfrac{\cos^3x}{\sqrt{\sin x}}=\dfrac{(1-\sin^2x)\cos x}{(\sin x)^{\frac12}}$ ، و $u=\sin x \Rightarrow du=\cos x\,dx$" "\n"
  r"$\displaystyle\int\left(u^{-\frac12}-u^{\frac32}\right)du=\frac{u^{\frac12}}{\frac12}-\frac{u^{\frac52}}{\frac52}+C=2(\sin x)^{\frac12}-\frac25(\sin x)^{\frac52}+C$",
  truth=cos(x)**3/sqrt(sin(x)), tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [bg5.3-4] BOOK gap (not in papers 1-30): u = e^x when the numerator has NO e^x, so dx = du/u, then partial fractions (in f6q33,
# f20q33, f26q33 e^x dx is ready in the numerator); book S2 p. 57 ex 33, 34; template 2026r #7 (two linear factors) in the
# definite form of 2025s #6: 2/(e^x + 2) on [0, ln 4], u from 1 to 4, 2/(u(u + 2)) = 1/u - 1/(u + 2) -> ln 2; options =
# logarithms of simple numbers: right, du/u forgotten (dx taken as du: ln 4), the two fractions' signs swapped (ln(1/2)), the
# lower-limit value -ln 3 dropped as if ln 1 = 0 made it all zero (ln(2/3))
Q('f32q33', U5[3], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{\ln 4}«0»\,dx$ هي:", (r'\frac{2}{e^{x}+2}', 2/(exp(x) + 2))),
  [O(r'\ln 2', log(2)), O(r'\ln 4', log(4)), O(r'\ln\frac{1}{2}', log(R(1, 2))), O(r'\ln\frac{2}{3}', log(R(2, 3)))],
  r"$u=e^x \Rightarrow du=e^x\,dx=u\,dx \Rightarrow dx=\dfrac{du}{u}$ ، والحدود: $u$ من $1$ إلى $4$ ، و $\dfrac{2}{u(u+2)}=\dfrac1u-\dfrac{1}{u+2}$" "\n"
  r"$\displaystyle\int_1^4\left(\frac1u-\frac{1}{u+2}\right)du=\Big[\ln u-\ln(u+2)\Big]_1^4=(\ln4-\ln6)-(0-\ln3)=\ln\frac{4\times3}{6}=\ln2$",
  truth=num(Integral(2/(exp(x) + 2), (x, 0, log(4)))), tag='التكامل المحدود بالكسور الجزئية'),
# [bg5.4-6] BOOK gap (not in papers 1-30): a substitution with a trig inner, then the integral of ln u by parts (the papers
# substitute only u = sqrt x or u = x^2 before parts: f5q34, f15q34, f28q34): sec^2 x ln(tan x), u = tan x, du = sec^2 x dx ->
# u ln u - u = tan x ln(tan x) - tan x; book S2 p. 70 ex 14, 15; template 2026 #34 (a substitution, then parts) / 2023 #9
# (ln x by parts); options = 2x2 grid: the sign of the last term (the minus of uv - integral of v du) x the last term tan x or x
# (the last u not written back in x: the familiar x ln x - x copied)
Q('f32q34', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sec^{2}x\,\ln(\tan x)', sec(x)**2*log(tan(x)))),
  [A(r'\tan x\,\ln(\tan x)-\tan x+C', tan(x)*log(tan(x)) - tan(x)), A(r'\tan x\,\ln(\tan x)+\tan x+C', tan(x)*log(tan(x)) + tan(x)),
   A(r'\tan x\,\ln(\tan x)-x+C', tan(x)*log(tan(x)) - x), A(r'\tan x\,\ln(\tan x)+x+C', tan(x)*log(tan(x)) + x)],
  r"$u=\tan x \Rightarrow du=\sec^2x\,dx$ ، فيصبح التكامل $\displaystyle\int\ln u\,du$" "\n"
  r"بالأجزاء: $\displaystyle\int\ln u\,du=u\ln u-\int u\cdot\frac1u\,du=u\ln u-u+C=\tan x\,\ln(\tan x)-\tan x+C$",
  truth=sec(x)**2*log(tan(x)), tag='التكامل بالتعويض ثم بالأجزاء'),
# [a6] 2026 #36: volume of sqrt(ln x) up to x = e^2, the lower limit 1 (ln x = 0) not printed; earlier uses: f4q35, f8q35, f9q36,
# f11q36, f15q35, f27q36, f30q36 (the hidden zero always the LOWER limit, a printed line on the right; f^2 = ln x, x^n ln x,
# x e^x, (x - 1)e^x, x sin x, x - 1/x, 1/x - 1/x^2, (x - 1)/x^2, x ln x - 2x, e^(2x) - 1, ln x / x, (x + 1) ln x,
# e^x - e^(2 - x), 1 - 1/x, x^3 - x; 3/x stem only); here the mirror form, a DECREASING f = sqrt(e^3 - e^x) over the first
# quadrant: the region from the y-axis to the hidden zero x = 3 (e^x = e^3, not printed), a direct integral; options = the
# model's grid: the lower-limit value -e^0 = -1 subtracted or dropped x pi kept or forgotten
Q('f32q35', U5[5], 'medium',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{e^{3}-e^{x}}', sqrt(exp(3) - exp(x)))),
  [O(r'\pi(2e^{3}+1)', pi*(2*exp(3) + 1)), O(r'2\pi e^{3}', 2*pi*exp(3)), O(r'2e^{3}+1', 2*exp(3) + 1), O(r'2e^{3}', 2*exp(3))],
  r"الحدّان: المنطقة تبدأ من المحور $y$ ($x=0$) وتنتهي عند صفر الاقتران: $e^3-e^x=0 \Rightarrow x=3$" "\n"
  r"$V=\pi\displaystyle\int_0^3\left(e^3-e^x\right)dx=\pi\Big[e^3x-e^x\Big]_0^3=\pi\big((3e^3-e^3)-(0-1)\big)=\pi(2e^3+1)$",
  truth=pi*ig(exp(3) - exp(x), (x, 0, solve(exp(3) - exp(x), x)[0])),
  figure=figure('f32q35', fig_cap32, 4.0, 3.0), tag='الحجوم الدورانية من الشكل'),
# [bg5.5-5] BOOK gap (not in papers 1-30): the volume of a region under a horizontal line, bounded below partly by the x-axis and
# partly by a curve that starts inside the interval (a cylinder minus the curve's solid; the papers' washers with a horizontal
# line have the curve along the whole interval: f3q36, f12q36, f16q36); book S2 p. 87 ex 23; template 2026 #36 (a volume from a
# figure): the axes, y = sqrt(x - 3) and y = 2 (the curve from x = 3 to x = 7): 28 pi - pi times the integral from 3 to 7 of
# (x - 3) = 28 pi - 8 pi = 20 pi; options = list: right, the washers on [3, 7] only (the disc part over [0, 3] forgotten: 8 pi),
# the cylinder only (28 pi), the curve's solid added (36 pi)
Q('f32q36', U5[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المحصورة بين المحورين الإحداثيين ومنحنى $y=«0»$ والمستقيم $y=2$ حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{x-3}', sqrt(x - 3))),
  [O(r'20\pi', 20*pi), O(r'8\pi', 8*pi), O(r'28\pi', 28*pi), O(r'36\pi', 36*pi)],
  r"المنحنى يقطع المستقيم $y=2$ عندما $\sqrt{x-3}=2 \Rightarrow x=7$ ، ويبدأ من $x=3$" "\n"
  r"$V=\pi\displaystyle\int_0^7 2^2\,dx-\pi\int_3^7\left(\sqrt{x-3}\right)^2dx=28\pi-\pi\left[\frac{(x-3)^2}{2}\right]_3^7=28\pi-8\pi=20\pi$",
  truth=pi*ig(4, (x, 0, 3)) + pi*ig(4 - (x - 3), (x, 3, 7)),
  figure=figure('f32q36', fig_cyl32, 4.4, 2.6), tag='الحجوم الدورانية: طريقة الحلقات'),
# [bg5.6-4] BOOK gap (not in papers 1-30): a separable equation whose x side needs integration by parts; book S2 p. 99 Ex 6,
# p. 100 ex 9; template 2026 #37 (the general solution of a separable equation whose one side needs a technique: power reduction
# there, parts here) with the exponential of 2024 #13 (f8q37, f18q37: e^(x + ky)): dy/dx = x e^(-y) cos x -> e^y dy = x cos x dx
# -> e^y = x sin x + cos x + C; options = 2x2 grid: e^(-y) moved to the left as e^y or kept there (-e^(-y)) x the sign of cos x
# (the integral of sin x taken as cos x in the second part)
IndexQ('f32q37', U5[6], 'medium',
  F(r"الحلّ العامّ للمعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ ، هو:", (r'xe^{-y}\cos x', x*exp(-y)*cos(x))),
  [O(r'e^{y}=x\sin x+\cos x+C', exp(y) - x*sin(x) - cos(x) - Cc, 'rel'), O(r'e^{y}=x\sin x-\cos x+C', exp(y) - x*sin(x) + cos(x) - Cc, 'rel'),
   O(r'-e^{-y}=x\sin x+\cos x+C', -exp(-y) - x*sin(x) - cos(x) - Cc, 'rel'), O(r'-e^{-y}=x\sin x-\cos x+C', -exp(-y) - x*sin(x) + cos(x) - Cc, 'rel')],
  r"نفصل المتغيّرات: $e^{y}\,dy=x\cos x\,dx$ ، وبالأجزاء ($u=x$ ، $dv=\cos x\,dx$): $\displaystyle\int x\cos x\,dx=x\sin x-\int\sin x\,dx=x\sin x+\cos x$" "\n"
  r"إذن $e^{y}=x\sin x+\cos x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, x*exp(-y)*cos(x))), tag='المعادلات التفاضلية: الحل العام'),
]
