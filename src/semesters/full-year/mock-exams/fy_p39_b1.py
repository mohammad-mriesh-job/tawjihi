"""Full-year mock paper 39, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template."""
from s2_helpers import *
from u5_helpers import ode_gen_ok
from fy_helpers import *

kp39 = Symbol('k', real=True)


def fig_zone39(r2, a_, b_, xlim, ylim, f_label):
    """f39q36: the semicircle y = sqrt(r2 - x^2) drawn over [-r, r] down to the x-axis, the full lines x = a_ and x = b_ with their
    labels, the region under the arch between them shaded; only 0, the two lines and f(x) are labelled (bare axes, as the ministry
    draws volumes)"""
    def draw(fig, ax):
        import numpy as np
        axes_style(ax, xlim, ylim, grid=False)
        r_ = float(sqrt(r2))
        xs = np.linspace(-r_, r_, 600)
        ax.plot(xs, np.sqrt(np.maximum(float(r2) - xs**2, 0)), color='#1f5fbf', lw=1.8)
        xr = np.linspace(float(a_), float(b_), 300)
        ax.fill_between(xr, np.sqrt(np.maximum(float(r2) - xr**2, 0)), 0*xr, color='#9cc3ef', alpha=0.85, lw=0)
        for x0 in (a_, b_):
            ax.annotate('', xy=(x0, ylim[1] - 0.04*(ylim[1] - ylim[0])), xytext=(x0, ylim[0] + 0.04*(ylim[1] - ylim[0])),
                        arrowprops=dict(arrowstyle='<->', color='#444', lw=1))
            ax.text(x0 + 0.03*(xlim[1] - xlim[0]), ylim[1] - 0.12*(ylim[1] - ylim[0]), f'$x={x0}$', color='#444', fontsize=11)
        ax.text(*f_label, r'$f(x)$', color='#1f5fbf', fontsize=11)
        ax.set_xticks([]); ax.set_yticks([])
        ax.text(-0.02*(xlim[1] - xlim[0]), -0.03*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)
    return draw


B39_1 = [
# ---------------- unit 5
# [t1] 2026 #26: integral of cot(x/2) -> 2 ln|sin(x/2)| + C; earlier uses: f3q26 (tan(x/6)), f8q26 (cot 4x), f13q26 (cot(2x/3)),
# f26q26 (6 tan 3x), and the banks' cot 2x, cot 3x: every inner a bare kx; here a linear inner WITH a constant term, tan(5x + 1) ->
# -(1/5) ln|cos(5x + 1)| + C (the chain factor is the coefficient of x alone, the constant 1 changes nothing); options = the model's
# grid: -ln|cos| (tan) vs ln|sin| (the cot antiderivative) x 1/5 (divided by the chain factor 5) vs 5 (multiplied)
Q('f39q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\tan(5x+1)', tan(5*x + 1))),
  [A(r'-\frac{1}{5}\ln\left|\cos(5x+1)\right|+C', -log(cos(5*x + 1))/5), A(r'\frac{1}{5}\ln\left|\sin(5x+1)\right|+C', log(sin(5*x + 1))/5),
   A(r'-5\ln\left|\cos(5x+1)\right|+C', -5*log(cos(5*x + 1))), A(r'5\ln\left|\sin(5x+1)\right|+C', 5*log(sin(5*x + 1)))],
  r"$\displaystyle\int\tan(ax+b)\,dx=-\frac1a\ln\left|\cos(ax+b)\right|+C$ ، وهنا $a=5$" "\n"
  r"$\displaystyle\int\tan(5x+1)\,dx=-\frac15\ln\left|\cos(5x+1)\right|+C$",
  truth=tan(5*x + 1), tag='تكامل الاقترانات المثلثية'),
# [m3] 2023s #6: displacement for v = 12t - 3t^2 on [0, 6] (the particle returns to its start); earlier uses: f8q29 (10t - 3t^2, 0),
# f19q29 (t^2 - 6t + 8, 12), f24q26 (the TIME of the return for 4t - t^3); here the displacement for a CUBIC velocity, v = t^3 - 10t
# on [0, 2] (negative on the whole interval: the particle moves backwards and does not return) -> 4 - 20 = -16; options as the
# model: the right displacement, v(2) = -12, -v(2) = 12, v'(2) = 2 (the acceleration)
Q('f39q27', U5[1], 'easy',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته المتجهة بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ السرعة المتجهة بالمتر لكل ثانية. فإنّ إزاحة الجُسيم بالأمتار في الفترة $[0,\,2]$ تساوي:", (r't^{3}-10t', t**3 - 10*t)),
  [O('-16', -16), O('-12', -12), O('12', 12), O('2', 2)],
  r"الإزاحة $\displaystyle\int_0^{2}v(t)\,dt=\int_0^{2}\left(t^3-10t\right)dt=\left[\frac{t^4}{4}-5t^2\right]_0^{2}=(4-20)-0=-16$",
  truth=ig(t**3 - 10*t, (t, 0, 2)), tag='الحركة: الإزاحة من السرعة'),
# [c4] 2024 #5: f'(x) = (p e^x + q)^2 and f(0) -> f, all four options pass the point; earlier uses: f4q29 (2e^x + 3)^2, f15q28
# (3e^x - 2)^2, f28q28 (e^x - 2e^(-x))^2, published (e^x + 3)^2, (2e^x - 1)^2, (e^x - 3)^2: every one with e^x inside, so the square
# brings e^(2x) and its 1/2; here a HALF exponent, (e^(x/2) + 2)^2 = e^x + 4e^(x/2) + 4: the square is plain e^x and the chain factor
# 1/2 sits in the middle term (4e^(x/2) -> 8e^(x/2)); f(0) = 6; options = 2x2 grid: the middle term 2ab (4) or ab (2) x the chain
# factor 1/2 divided (x2) or multiplied (x1/2), each with the constant that fits f(0) = 6
Q('f39q28', U5[1], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، وكان: $f(0)=6$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'\left(e^{\frac{x}{2}}+2\right)^{2}', (exp(x/2) + 2)**2)),
  [O(r'f(x)=e^{x}+8e^{\frac{x}{2}}+4x-3', exp(x) + 8*exp(x/2) + 4*x - 3, 'eq'),
   O(r'f(x)=e^{x}+2e^{\frac{x}{2}}+4x+3', exp(x) + 2*exp(x/2) + 4*x + 3, 'eq'),
   O(r'f(x)=e^{x}+4e^{\frac{x}{2}}+4x+1', exp(x) + 4*exp(x/2) + 4*x + 1, 'eq'),
   O(r'f(x)=e^{x}+e^{\frac{x}{2}}+4x+4', exp(x) + exp(x/2) + 4*x + 4, 'eq')],
  r"$f'(x)=\left(e^{\frac x2}\right)^2+2\cdot2e^{\frac x2}+4=e^{x}+4e^{\frac x2}+4$ ، إذن $f(x)=e^{x}+8e^{\frac x2}+4x+C$" "\n"
  r"$f(0)=1+8+0+C=6 \Rightarrow C=-3$",
  truth=(lambda F_: F_ - F_.subs(x, 0) + 6)(ig((exp(x/2) + 2)**2, x)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [x5] 2024s #1: definite integral of (1/a)^(kx + b) (a base below 1); earlier uses: f5q26 (1/4)^(x - 1) on [-1, 1], f12q26
# (1/3)^(x - 1) on [0, 2], f30q27 (2/3)^(x + 1) on [-1, 0], published (1/2)^(3x - 3), (1/3)^(2x - 2) on [0, 1], effective bases 1/4,
# 1/9, 1/8 (all written as fractions); here the base written as a DECIMAL, (0.2)^x on [-1, 0] (0.2 = 1/5, ln 0.2 = -ln 5, and
# (0.2)^(-1) = 5): (1 - 5)/ln 0.2 = 4/ln 5; options = the model's grid: the sign of ln 0.2 kept or lost x the lower limit
# subtracted or forgotten
Q('f39q29', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{-1}^{0}«0»\,dx$ هي:", (r'(0.2)^{x}', R(1, 5)**x)),
  [O(r'\frac{4}{\ln 5}', 4/log(5)), O(r'-\frac{4}{\ln 5}', -4/log(5)), O(r'-\frac{1}{\ln 5}', -1/log(5)), O(r'\frac{1}{\ln 5}', 1/log(5))],
  r"$\displaystyle\int_{-1}^{0}(0.2)^{x}dx=\left[\frac{(0.2)^{x}}{\ln0.2}\right]_{-1}^{0}=\frac{1-5}{\ln0.2}=\frac{-4}{-\ln5}=\frac{4}{\ln5}$",
  truth=ig(R(1, 5)**x, (x, -1, 0)), tag='التكامل المحدود للاقتران الأسي'),
# [c3] 2023s #5: f'(x) = e^x + e^(-x) through (0, -1) -> f; earlier uses: f8q28 (4e^x - 3e^(-x) through (0, 4)), f16q28 (e^x + 4e^(-x)
# through (0, 1)), published 2e^x + 3e^(-x) through (0, 2), e^x - e^(-x) through (0, 3): every point on the y-axis (e^0 = 1 twice);
# here the point at x = ln 2, f'(x) = 3e^x - 12e^(-x) through (ln 2, 10): e^(ln 2) = 2 and e^(-ln 2) = 1/2, so 6 + 6 + C = 10;
# options = the model's grid: the sign of the e^(-x) term (+12e^(-x) right, -12e^(-x) when the division by the inner -1 is
# forgotten) x the sign of the constant (each row with the constant its own working gives: -2, 10)
Q('f39q30', U5[1], 'easy',
  F(r"إذا كان: $f'(x)=«0»$ يُمثّل ميل المماس لمنحنى الاقتران $f$ ، وكان منحنى الاقتران يمرّ بالنقطة $(\ln 2,\,10)$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'3e^{x}-12e^{-x}', 3*exp(x) - 12*exp(-x))),
  [O(r'f(x)=3e^{x}+12e^{-x}-2', 3*exp(x) + 12*exp(-x) - 2, 'eq'), O(r'f(x)=3e^{x}+12e^{-x}+2', 3*exp(x) + 12*exp(-x) + 2, 'eq'),
   O(r'f(x)=3e^{x}-12e^{-x}+10', 3*exp(x) - 12*exp(-x) + 10, 'eq'), O(r'f(x)=3e^{x}-12e^{-x}-10', 3*exp(x) - 12*exp(-x) - 10, 'eq')],
  r"$f(x)=\displaystyle\int\left(3e^x-12e^{-x}\right)dx=3e^x+12e^{-x}+C$" "\n"
  r"$f(\ln2)=3(2)+12\left(\frac12\right)+C=12+C=10 \Rightarrow C=-2$",
  truth=(lambda F_: F_ + 10 - F_.subs(x, log(2)))(ig(3*exp(x) - 12*exp(-x), x)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [bg5.2-1] BOOK gap (not in papers 1-30): a trig function of a polynomial inner times a multiple of the inner's derivative (in
# papers 1-30 only as the v-step of a by-parts item, f28q34); book S2 p. 29 Ex 1.4 (x^3 cos(x^4 - 5)), p. 42 ex 20; template 2023s #2 /
# 2026 #26 (an antiderivative with the grid sign x chain factor); here x^3 sin(x^4 + 3) -> -(1/4) cos(x^4 + 3) + C (u = x^4 + 3,
# du = 4x^3 dx); options = the sign of the integral of sin (-cos right, +cos) x the chain factor 4 divided (1/4) or multiplied (4)
Q('f39q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x^{3}\sin\left(x^{4}+3\right)', x**3*sin(x**4 + 3))),
  [A(r'-\frac{1}{4}\cos\left(x^{4}+3\right)+C', -cos(x**4 + 3)/4), A(r'\frac{1}{4}\cos\left(x^{4}+3\right)+C', cos(x**4 + 3)/4),
   A(r'-4\cos\left(x^{4}+3\right)+C', -4*cos(x**4 + 3)), A(r'4\cos\left(x^{4}+3\right)+C', 4*cos(x**4 + 3))],
  r"$u=x^4+3 \Rightarrow du=4x^3\,dx \Rightarrow x^3\,dx=\dfrac14\,du$" "\n"
  r"$\displaystyle\int x^3\sin\left(x^4+3\right)dx=\frac14\int\sin u\,du=-\frac14\cos u+C=-\frac14\cos\left(x^4+3\right)+C$",
  truth=x**3*sin(x**4 + 3), tag='التكامل بالتعويض: اقترانات مثلثية'),
# [bg5.2-3] BOOK gap (not in papers 1-30): a^(1/x) over x^2 by u = 1/x (du = -dx/x^2); book S2 p. 30 Ex 1.6 (5^(1/x)/x^2); template
# 2026 #27 (the integral of a^(mx + n): divided by the constant ln a) with the substitution of the published e^(1/x)/x^2; here
# 2^(1/x)/x^2 -> -2^(1/x)/ln 2 + C; options = 2x2 grid: the minus of du kept or lost x ln 2 divided or multiplied
Q('f39q32', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2^{\frac{1}{x}}}{x^{2}}', 2**(1/x)/x**2)),
  [A(r'-\frac{2^{\frac{1}{x}}}{\ln 2}+C', -2**(1/x)/log(2)), A(r'\frac{2^{\frac{1}{x}}}{\ln 2}+C', 2**(1/x)/log(2)),
   A(r'-2^{\frac{1}{x}}\ln 2+C', -2**(1/x)*log(2)), A(r'2^{\frac{1}{x}}\ln 2+C', 2**(1/x)*log(2))],
  r"$u=\dfrac1x=x^{-1} \Rightarrow du=-\dfrac{1}{x^2}\,dx \Rightarrow \dfrac{dx}{x^2}=-du$" "\n"
  r"$\displaystyle\int\frac{2^{\frac1x}}{x^2}\,dx=-\int2^{u}\,du=-\frac{2^{u}}{\ln2}+C=-\frac{2^{\frac1x}}{\ln2}+C$",
  truth=2**(1/x)/x**2, tag='التكامل بالتعويض'),
# [bg5.3-2] BOOK gap (not in papers 1-30): the substitution u = sqrt x (dx = 2u du), then division and partial fractions (the papers
# use u = sqrt x only before integration by parts); book S2 pp. 54-55 Ex 6.2 (sqrt x/(x - 16)), T22 (sqrt x/(x - 4)); template 2026r #3
# (an improper fraction: one division first) with the two linear factors of 2026r #7; here sqrt x/(x - 25): 2u^2/(u^2 - 25) =
# 2 + 50/(u^2 - 25) = 2 + 5/(u - 5) - 5/(u + 5) -> 2 sqrt x + 5 ln|(sqrt x - 5)/(sqrt x + 5)| + C; options = 2x2 grid: the 2 of
# dx = 2u du kept or lost (sqrt x + (5/2) ln|...|) x the ratio in the logarithm right or inverted (A and B swapped)
Q('f39q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sqrt{x}}{x-25}', sqrt(x)/(x - 25))),
  [A(r'2\sqrt{x}+5\ln\left|\frac{\sqrt{x}-5}{\sqrt{x}+5}\right|+C', 2*sqrt(x) + 5*log((sqrt(x) - 5)/(sqrt(x) + 5))),
   A(r'2\sqrt{x}+5\ln\left|\frac{\sqrt{x}+5}{\sqrt{x}-5}\right|+C', 2*sqrt(x) + 5*log((sqrt(x) + 5)/(sqrt(x) - 5))),
   A(r'\sqrt{x}+\frac{5}{2}\ln\left|\frac{\sqrt{x}-5}{\sqrt{x}+5}\right|+C', sqrt(x) + R(5, 2)*log((sqrt(x) - 5)/(sqrt(x) + 5))),
   A(r'\sqrt{x}+\frac{5}{2}\ln\left|\frac{\sqrt{x}+5}{\sqrt{x}-5}\right|+C', sqrt(x) + R(5, 2)*log((sqrt(x) + 5)/(sqrt(x) - 5)))],
  r"$u=\sqrt x \Rightarrow x=u^2 ,\ dx=2u\,du$: $\displaystyle\int\frac{u}{u^2-25}\cdot2u\,du=\int\frac{2u^2}{u^2-25}\,du=\int\left(2+\frac{50}{u^2-25}\right)du$" "\n"
  r"$\dfrac{50}{(u-5)(u+5)}=\dfrac{5}{u-5}-\dfrac{5}{u+5}$ ، إذن الناتج $2u+5\ln|u-5|-5\ln|u+5|+C=2\sqrt x+5\ln\left|\dfrac{\sqrt x-5}{\sqrt x+5}\right|+C$",
  truth=sqrt(x)/(x - 25), tag='التكامل بالكسور الجزئية: كسر غير فعلي'),
# [bg5.4-5] BOOK gap (not in papers 1-30): a heavy by-parts integral, sec^3 x (by parts, the identity tan^2 x = sec^2 x - 1, then the
# cyclic step 2I = ...); book S2 p. 64 check b (after the cyclic e^x cos x example); template 2023 #9 (by parts) with the cyclic
# solve of the book (h8); -> (1/2)(sec x tan x + ln|sec x + tan x|) + C; options = 2x2 grid: the 1/2 of 2I = ... kept or lost x the
# sign between the two terms (+ right, - when the integral of sec x is subtracted as the second term of uv - integral v du)
Q('f39q34', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sec^{3}x', sec(x)**3)),
  [A(r'\frac{1}{2}\sec x\tan x+\frac{1}{2}\ln\left|\sec x+\tan x\right|+C', sec(x)*tan(x)/2 + log(sec(x) + tan(x))/2),
   A(r'\frac{1}{2}\sec x\tan x-\frac{1}{2}\ln\left|\sec x+\tan x\right|+C', sec(x)*tan(x)/2 - log(sec(x) + tan(x))/2),
   A(r'\sec x\tan x+\ln\left|\sec x+\tan x\right|+C', sec(x)*tan(x) + log(sec(x) + tan(x))),
   A(r'\sec x\tan x-\ln\left|\sec x+\tan x\right|+C', sec(x)*tan(x) - log(sec(x) + tan(x)))],
  r"بالأجزاء: $u=\sec x$ ، $dv=\sec^2x\,dx$ ، $I=\sec x\tan x-\displaystyle\int\sec x\tan^2x\,dx=\sec x\tan x-\int\left(\sec^3x-\sec x\right)dx$" "\n"
  r"$I=\sec x\tan x-I+\ln|\sec x+\tan x| \Rightarrow 2I=\sec x\tan x+\ln|\sec x+\tan x| \Rightarrow I=\dfrac12\sec x\tan x+\dfrac12\ln|\sec x+\tan x|+C$",
  truth=sec(x)**3, tag='التكامل بالأجزاء: تكرار التكامل'),
# [a2] 2024s #8: the area under k/(x + 3) on [0, 9] equals ln 16 -> k (the rule printed on the figure only); earlier uses: f5q35
# (x + 5), f6q35 (x + 8), f18q36 (x + 16), f25q35 (2x + 1, a chain factor 2), published x + 1 ... x + 9: every denominator increasing
# (a falling curve); here a denominator with a NEGATIVE chain factor, k/(10 - x) on [0, 8] (a rising curve, its asymptote x = 10 off
# the figure; not f13q29's 1/(6 - x), u5-l1, nor the area ln 27 of u5e5q10): k[-ln(10 - x)] from 0 to 8 = k(ln 10 - ln 2) = k ln 5 =
# ln 125 -> k = 3; options = 2x2 grid: k and its reciprocal (the ratio of the logarithms inverted) x the chain factor -1 divided or
# forgotten (k ln 2 - k ln 10 = -k ln 5: -3)
Q('f39q35', U5[5], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كانت مساحة المنطقة المُظلَّلة تساوي $«0»$ وحدة مربعة، فإنّ قيمة الثابت $k$ هي:", (r'\ln 125', log(125))),
  [O('3', 3), O(r'\frac{1}{3}', R(1, 3)), O('-3', -3), O(r'-\frac{1}{3}', -R(1, 3))],
  r"$\displaystyle\int_0^{8}\frac{k}{10-x}\,dx=k\big[-\ln(10-x)\big]_0^{8}=k(-\ln2+\ln10)=k\ln5$" "\n"
  r"$k\ln5=\ln125=3\ln5 \Rightarrow k=3$",
  truth=lambda: solve(ig(kp39/(10 - x), (x, 0, 8)) - log(125), kp39)[0],
  figure=figure('f39q35', shaded(3/(10 - x), 0, 8, (-0.6, 9.6), (-0.2, 2.6), {0: '$0$', 8: '$8$'}, (0.5, 1.9, r'$f(x)=\frac{k}{10-x}$')), 3.8, 2.8),
  tag='المساحة: إيجاد ثابت'),
# [n22-36] NEW idea (not in papers 1-10; first form f22q36; other forms in f19q35 and f34q36): the volume of a sphere as a solid of
# revolution; earlier uses: f22q36 (the semicircle sqrt(9 - x^2), the whole sphere 36 pi, no figure), f19q35 (sqrt(4x - x^2), a whole
# sphere centred at (2, 0), figure), f34q36 (a CAP: sqrt(16 - x^2) from the line x = 2 to the zero 4, figure); here a ZONE, the part of a
# sphere of radius 5 between TWO printed lines, the region under f(x) = sqrt(25 - x^2) between x = 1 and x = 4 -> pi times the integral of
# 25 - x^2 from 1 to 4 = pi(236/3 - 74/3) = 54 pi; source: 2008 book u5-l5 (volumes of revolution: the sphere); template 2026 #36 (a figure,
# the line printed; here both limits are lines, no zero to find, so not harder); options = 2x2 grid: the 1/3 of x^3/3 kept or lost
# (pi[25x - x^3] from 1 to 4 = 12 pi) x pi kept or forgotten (this paper's volume item: the 2026 paper has one area, #35, and one volume, #36)
Q('f39q36', U5[5], 'easy',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيمين: $x=1$ ، $x=4$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:",
    (r'\sqrt{25-x^{2}}', sqrt(25 - x**2))),
  [O(r'54\pi', 54*pi), O(r'12\pi', 12*pi), O('54', 54), O('12', 12)],
  r"المنطقة المُظلَّلة تحت نصف الدائرة $y=\sqrt{25-x^2}$ بين المستقيمين $x=1$ و $x=4$ ، ودورانها يُعطي جزءًا من كرة نصف قطرها $5$" "\n"
  r"$V=\pi\displaystyle\int_1^4\left(25-x^2\right)dx=\pi\left[25x-\frac{x^3}{3}\right]_1^4=\pi\left(\frac{236}{3}-\frac{74}{3}\right)=54\pi$",
  truth=pi*ig(sqrt(25 - x**2)**2, (x, 1, 4)),
  figure=figure('f39q36', fig_zone39(25, 1, 4, (-6.0, 6.6), (-0.8, 6.7), (-5.3, 3.7)), 4.0, 2.6),
  tag='الحجوم الدورانية: حجم الكرة'),
# [bg5.6-8] BOOK gap (not in papers 1-30): a separable equation with logarithms on both sides and a y side of cot y (the papers' trig
# y sides are only cos^2 y, sin^2 y, sec^2 y, csc^2 y); book S2 p. 94 Ex 3.4 ((1 + x^3) y' = x^2 tan y), p. 100 ex 7; template 2026 #37
# (separable, general solution with trig on the y side); here (x^2 + 9) dy/dx = x tan y -> cot y dy = x dx/(x^2 + 9) ->
# ln|sin y| = (1/2) ln(x^2 + 9) + C; options = 2x2 grid: ln|sin y| (cot y integrated) or -ln|cos y| (tan y integrated, the
# division by tan y not turned into cot y) x (1/2) ln(x^2 + 9) (divided by the chain factor 2) or 2 ln(x^2 + 9) (multiplied)
IndexQ('f39q37', U5[6], 'medium',
  F(r"الحلّ العام للمعادلة التفاضلية: $\left(x^{2}+9\right)\dfrac{dy}{dx}=«0»$ هو:", (r'x\tan y', x*tan(y))),
  [O(r'\ln\left|\sin y\right|=\frac{1}{2}\ln\left(x^{2}+9\right)+C', log(sin(y)) - log(x**2 + 9)/2 - Cc, 'rel'),
   O(r'-\ln\left|\cos y\right|=\frac{1}{2}\ln\left(x^{2}+9\right)+C', -log(cos(y)) - log(x**2 + 9)/2 - Cc, 'rel'),
   O(r'\ln\left|\sin y\right|=2\ln\left(x^{2}+9\right)+C', log(sin(y)) - 2*log(x**2 + 9) - Cc, 'rel'),
   O(r'-\ln\left|\cos y\right|=2\ln\left(x^{2}+9\right)+C', -log(cos(y)) - 2*log(x**2 + 9) - Cc, 'rel')],
  r"$\dfrac{dy}{\tan y}=\dfrac{x\,dx}{x^2+9} \Rightarrow \displaystyle\int\cot y\,dy=\int\frac{x}{x^2+9}\,dx$" "\n"
  r"$\ln|\sin y|=\dfrac12\ln\left(x^2+9\right)+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, x*tan(y)/(x**2 + 9))), tag='المعادلات التفاضلية: الحل العام'),
]
