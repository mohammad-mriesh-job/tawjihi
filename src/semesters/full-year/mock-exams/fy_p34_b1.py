"""Full-year mock paper 34, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
(or [bg<lesson>-<n>] for an idea of the 2008 student book that papers 1-30 do not ask, BOOK_GAPS.md) and names its model:
2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2 (s = supplementary); E = expected
(a 2008-book skill the ministry has not asked yet), written with a ministry template and no harder than the ministry items of its
lesson."""
from s2_helpers import *
from fy_helpers import *


def fig_chord34(f_, a_, b_, xlim, ylim, f_label):
    """f34q35: the parabola f, the chord AB between x = a_ and x = b_ (a segment, its end points marked A and B), the region
    between the chord and the curve shaded; no numbers on the axes except 0 (the coordinates are in the stem)"""
    def draw(fig, ax):
        import numpy as np
        axes_style(ax, xlim, ylim, ticks=False)
        ff = lambdify(x, f_, 'numpy')
        xs = np.linspace(xlim[0] + 0.1, xlim[1] - 0.2, 400)
        ys = ff(xs)
        keep = ys < ylim[1] - 0.3
        ax.plot(xs[keep], ys[keep], color='#1f5fbf', lw=1.8)
        fa, fb = float(f_.subs(x, a_)), float(f_.subs(x, b_))
        xr = np.linspace(float(a_), float(b_), 300)
        chord = fa + (fb - fa)/(float(b_) - float(a_))*(xr - float(a_))
        ax.fill_between(xr, chord, ff(xr), color='#9cc3ef', alpha=0.85, lw=0)
        ax.plot([float(a_), float(b_)], [fa, fb], color='#d04a1a', lw=1.8)
        ax.plot([float(a_), float(b_)], [fa, fb], 'o', color='#d04a1a', ms=4)
        ax.text(float(a_) - 0.32, fa + 0.15, '$A$', fontsize=12, color='#d04a1a', ha='right')
        ax.text(float(b_) + 0.18, fb - 0.2, '$B$', fontsize=12, color='#d04a1a', ha='left')
        ax.text(*f_label, r'$f(x)$', color='#1f5fbf', fontsize=11)
        ax.text(-0.02*(xlim[1] - xlim[0]), -0.025*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)
    return draw


def fig_cap34(r2, line_x, xlim, ylim, line_label, f_label):
    """f34q36: the semicircle y = sqrt(r2 - x^2) over [-r, r], the full line x = line_x with its label, the region between the
    line and the right end of the arch (its zero, not printed) shaded; only 0, the line and f(x) are labelled"""
    def draw(fig, ax):
        import numpy as np
        axes_style(ax, xlim, ylim, ticks=False)
        r_ = float(sqrt(r2))
        xs = np.linspace(-r_, r_, 500)
        ys = np.sqrt(np.maximum(float(r2) - xs**2, 0))
        ax.plot(xs, ys, color='#1f5fbf', lw=1.8)
        xr = np.linspace(float(line_x), r_, 300)
        ax.fill_between(xr, np.sqrt(np.maximum(float(r2) - xr**2, 0)), 0*xr, color='#9cc3ef', alpha=0.85, lw=0)
        h_ = float(line_x)
        ax.annotate('', xy=(h_, ylim[1] - 0.1*(ylim[1] - ylim[0])), xytext=(h_, ylim[0] + 0.03*(ylim[1] - ylim[0])),
                    arrowprops=dict(arrowstyle='<->', color='#444', lw=1))
        ax.text(h_ + 0.12, ylim[1] - 0.09*(ylim[1] - ylim[0]), line_label, fontsize=11, ha='left', color='#444')
        ax.text(*f_label, r'$f(x)$', color='#1f5fbf', fontsize=11)
        ax.text(-0.02*(xlim[1] - xlim[0]), -0.025*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)
    return draw


c30_34 = Symbol('c')   # f34q30: a sample f, constant on each piece, its value c from each given integral

B34_1 = [
# ---------------- unit 5
# [i1] 2026 #28: integral of sin^2 x on [0, pi] = a pi (power reduction) -> a; earlier uses: f9q28 (cos^2(x/2) on [0, 3pi]),
# f15q27 (sin^2(x/4) on [0, 2pi]), f22q26 (cos^2 4x on [pi/8, 3pi/8], a nonzero lower limit); the unit banks and semester-2 mocks
# have sin^2 x, sin^2 2x, sin^2 3x, sin^2(x/2), sin^2(x/3), cos^2 x, cos^2 2x, cos^2 3x, all with limits >= 0; here a new angle 3x/2
# on an interval with a NEGATIVE lower limit, sin^2(3x/2) on [-pi/3, pi] (sin 3x vanishes at both limits; the lower limit gives
# -pi/6, and subtracting it ADDS pi/6: pi/2 + pi/6 = 2pi/3) -> a = 2/3; options = 2x2 grid: the 1/2 of the identity kept or dropped
# (4/3) x the lower limit's value subtracted or dropped (taken as 0, as for a lower limit 0: 1/2; both: 1)
Q('f34q26', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{-\frac{\pi}{3}}^{\pi}«0»\,dx=a\pi$ ، فإنّ قيمة الثابت $a$ هي:", (r'\sin^{2}\frac{3x}{2}', sin(3*x/2)**2)),
  [O(r'\frac{2}{3}', R(2, 3)), O(r'\frac{1}{2}', R(1, 2)), O(r'\frac{4}{3}', R(4, 3)), O('1', 1)],
  r"$\sin^2\dfrac{3x}{2}=\dfrac{1-\cos3x}{2}$ ، إذن $\displaystyle\int_{-\frac{\pi}{3}}^{\pi}\sin^2\frac{3x}{2}\,dx=\left[\frac{x}{2}-\frac{\sin3x}{6}\right]_{-\frac{\pi}{3}}^{\pi}$" "\n"
  r"$\left(\dfrac{\pi}{2}-0\right)-\left(-\dfrac{\pi}{6}-0\right)=\dfrac{\pi}{2}+\dfrac{\pi}{6}=\dfrac{2\pi}{3}$ ، إذن $a=\dfrac23$",
  truth=ig(sin(3*x/2)**2, (x, -pi/3, pi))/pi, tag='تكامل باستعمال تقليص القوة'),
# [bg5.1-1] BOOK gap (not in papers 1-30): the integral of sec x = ln|sec x + tan x| + C and of csc x = -ln|csc x + cot x| + C, here
# csc with a linear inner; book S2 p. 16 Ex 8 (the integral of sec x) and its check (h) (the integral of csc x); template 2026 #26
# (the integral of cot(x/2): a trig function of x/2, the coefficient 2 from the chain factor 1/2): the integral of csc(x/2) =
# -2 ln|csc(x/2) + cot(x/2)| + C (the nearest items f3q26, f17q28 ask tan and cot); options = 2x2 grid: the sign of the csc
# antiderivative kept or lost (ln|csc + cot| is the antiderivative of -csc) x dividing by the chain factor 1/2 (2) or multiplying
# by it (1/2)
Q('f34q27', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\csc\frac{x}{2}', csc(x/2))),
  [A(r'-2\ln\left|\csc\frac{x}{2}+\cot\frac{x}{2}\right|+C', -2*log(csc(x/2) + cot(x/2))),
   A(r'2\ln\left|\csc\frac{x}{2}+\cot\frac{x}{2}\right|+C', 2*log(csc(x/2) + cot(x/2))),
   A(r'-\frac{1}{2}\ln\left|\csc\frac{x}{2}+\cot\frac{x}{2}\right|+C', -log(csc(x/2) + cot(x/2))/2),
   A(r'\frac{1}{2}\ln\left|\csc\frac{x}{2}+\cot\frac{x}{2}\right|+C', log(csc(x/2) + cot(x/2))/2)],
  r"$\displaystyle\int\csc u\,du=-\ln|\csc u+\cot u|+C$ ، ومع $u=\dfrac{x}{2}$ نقسم على معامل $x$ وهو $\dfrac12$ (أي نضرب في $2$)" "\n"
  r"$\displaystyle\int\csc\frac{x}{2}\,dx=-2\ln\left|\csc\frac{x}{2}+\cot\frac{x}{2}\right|+C$",
  truth=csc(x/2), tag='تكامل الاقترانات المثلثية'),
# [bg5.1-10] BOOK gap (not in papers 1-30): a trig quotient that becomes f'/f terms after the substitution u = sin x and a split
# into partial fractions (cot x/(2 + sin x) = cos x/(sin x (2 + sin x))); book S2 p. 25 ex 52 (a challenge of lesson 1); template
# 2026 #33 (a denominator factored by its common factor, then partial fractions and logarithms; the papers split after a substitution
# only with u = e^x: f6q33, f20q33, f26q33); the book's cot form is written here as cos x over sin x times a linear in sin x, so the
# item has no extra rewriting step: cos x/(sin^2 x + 3 sin x) = cos x/(sin x (sin x + 3)), u = sin x, 1/(u(u + 3)) =
# (1/3)(1/u - 1/(u + 3)) -> (1/3) ln|sin x/(sin x + 3)| + C; options = 2x2 grid: the constant 1/3 of the split right or inverted (3)
# x the two constants in place or with their signs swapped (the ratio inverted)
Q('f34q28', U5[1], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\cos x}{\sin^{2}x+3\sin x}', cos(x)/(sin(x)**2 + 3*sin(x)))),
  [A(r'\frac{1}{3}\ln\left|\frac{\sin x}{\sin x+3}\right|+C', log(sin(x)/(sin(x) + 3))/3),
   A(r'\frac{1}{3}\ln\left|\frac{\sin x+3}{\sin x}\right|+C', log((sin(x) + 3)/sin(x))/3),
   A(r'3\ln\left|\frac{\sin x}{\sin x+3}\right|+C', 3*log(sin(x)/(sin(x) + 3))),
   A(r'3\ln\left|\frac{\sin x+3}{\sin x}\right|+C', 3*log((sin(x) + 3)/sin(x)))],
  r"$\dfrac{\cos x}{\sin^2x+3\sin x}=\dfrac{\cos x}{\sin x\,(\sin x+3)}$ ، و $u=\sin x \Rightarrow du=\cos x\,dx$ ، و $\dfrac{1}{u(u+3)}=\dfrac{\frac13}{u}-\dfrac{\frac13}{u+3}$" "\n"
  r"$\displaystyle\int\left(\frac{\frac13}{u}-\frac{\frac13}{u+3}\right)du=\frac13\ln|u|-\frac13\ln|u+3|+C=\frac13\ln\left|\frac{\sin x}{\sin x+3}\right|+C$",
  truth=cos(x)/(sin(x)**2 + 3*sin(x)), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [b3] 2024s #5: integral of |linear| across its zero, split at the zero; earlier uses: f10q28 (|2x - 4| on [1, 5], the zero found by
# dividing), f12q27 (|9 - 3x| on [-1, 5], a negative x coefficient, integer zero), f24q27 (|3x + 2| on [-2, 2], a fractional zero);
# unit banks: |x + 2|, |2x - 2|, |x + 1|, |6 - x| (x coefficients +-1, 2, 3, -3); here BOTH at once, a negative x coefficient and a
# fractional zero, with a new coefficient -4: |5 - 4x| on [0, 2], the zero 5/4 (the inside is positive BEFORE the zero: triangles 25/8
# and 9/8) -> 17/4; options = list as the published uses: the right value, the absolute value dropped (2), the part before the zero only
# (25/8), the two triangles without the 1/2 (17/2)
Q('f34q29', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{0}^{2}«0»\,dx$ هي:", (r'|5-4x|', Abs(5 - 4*x))),
  [O(r'\frac{17}{4}', R(17, 4)), O('2', 2), O(r'\frac{25}{8}', R(25, 8)), O(r'\frac{17}{2}', R(17, 2))],
  r"$5-4x=0$ عند $x=\dfrac54$ ، فنجزّئ: على $\left[0,\,\frac54\right]$ يكون $|5-4x|=5-4x$ ، وعلى $\left[\frac54,\,2\right]$ يكون $|5-4x|=4x-5$" "\n"
  r"$\displaystyle\int_0^{\frac54}(5-4x)\,dx+\int_{\frac54}^{2}(4x-5)\,dx=\big[5x-2x^2\big]_0^{\frac54}+\big[2x^2-5x\big]_{\frac54}^{2}=\frac{25}{8}+\frac98=\frac{17}{4}$",
  truth=num(Integral(Abs(5 - 4*x), (x, 0, 2))), tag='التكامل المحدود: القيمة المطلقة'),
# [o1] E (old curriculum: 2023o #5, 2022 #7, 2021s #9), template 2023s #11: properties of the definite integral from given
# values; published: two adjacent intervals added (f6q30, u5e14q5), f and g on one interval (f12q30), a part found by
# subtraction (f26q27), each time the integral of a COMBINATION asked from plain integrals of f; here the direction of the
# old-curriculum items themselves (2022 #7, 2021s #9): the integral of the combination 5 - 2f on [-1, 2] given, with the
# integral of f on the adjacent [2, 6] written with reversed limits, and the plain integral of f on [-1, 6] asked ->
# 15 - 2I = 7, I = 4; the reversed piece -3; 4 - 3 = 1 (plain f on the reversed piece: one coefficient fewer than the model);
# options = 2x2 grid: the reversed limits flipped (-3) or read as written (+3) x the constant 5 integrated over the length 3
# (15) or left as 5 (I = -1)
Q('f34q30', U5[1], 'medium',
  r"إذا كان: $\displaystyle\int_{-1}^{2}\big(5-2f(x)\big)\,dx=7$ ، $\displaystyle\int_{6}^{2}f(x)\,dx=3$ ، فإنّ قيمة $\displaystyle\int_{-1}^{6}f(x)\,dx$ هي:",
  [O('1', 1), O('7', 7), O('-4', -4), O('2', 2)],
  r"$\displaystyle\int_{-1}^{2}\big(5-2f(x)\big)\,dx=5\big(2-(-1)\big)-2\int_{-1}^{2}f(x)\,dx=15-2\int_{-1}^{2}f(x)\,dx=7$ ، إذن $\displaystyle\int_{-1}^{2}f(x)\,dx=4$" "\n"
  r"$\displaystyle\int_{2}^{6}f(x)\,dx=-\int_{6}^{2}f(x)\,dx=-3$ ، و $\displaystyle\int_{-1}^{6}f(x)\,dx=\int_{-1}^{2}f(x)\,dx+\int_{2}^{6}f(x)\,dx=4+(-3)=1$",
  truth=lambda: (lambda c1_, c2_: ig(c1_, (x, -1, 2)) + ig(c2_, (x, 2, 6)))(
      solve(ig(5 - 2*c30_34, (x, -1, 2)) - 7, c30_34)[0], solve(ig(c30_34, (x, 6, 2)) - 3, c30_34)[0]),
  tag='خصائص التكامل المحدود'),
# [bg5.2-5] BOOK gap (not in papers 1-30): substitution with a back-substitution of the exponential, e^(2x)/(e^x + 1) with
# u = e^x + 1 and e^x = u - 1 (the leftover e^x written through u); book S2 p. 32 Ex 2 check c, p. 42 ex 6, p. 44 ex 38; template
# 2024 #8 (a definite substitution where the leftover factor is written through u, x = 1 - u; options = sign x 1 - u vs 1 + u) with
# the u-limits of 2025 #6: here the integral from 0 to ln 3 of e^(2x)/(e^x + 3), u = e^x + 3 from 4 to 6, e^x = u - 3, the integral of
# (u - 3)/u = 1 - 3/u -> 2 - 3 ln(3/2) (the constant 3 of the bracket comes back as the coefficient of the log; the nearest items
# f27q32, f12q31, f29q31 have nothing left over, f29q31 runs u = e^x + 1 from 2 to 3); options = 2x2 grid: e^x = u - 3 or u + 3 x the
# u-limits 4, 6 or 1, 3 (the +3 forgotten when converting the limits: the values of e^x)
Q('f34q31', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\ln 3}«0»\,dx$ هي:", (r'\frac{e^{2x}}{e^{x}+3}', exp(2*x)/(exp(x) + 3))),
  [O(r'2-3\ln\frac{3}{2}', 2 - 3*log(R(3, 2))), O(r'2+3\ln\frac{3}{2}', 2 + 3*log(R(3, 2))), O(r'2-3\ln 3', 2 - 3*log(3)), O(r'2+3\ln 3', 2 + 3*log(3))],
  r"$u=e^x+3 \Rightarrow du=e^x\,dx$ ، و $e^x=u-3$ ، والحدود: $x=0\to u=4$ ، $x=\ln3\to u=6$" "\n"
  r"$\displaystyle\int_4^6\frac{u-3}{u}\,du=\int_4^6\left(1-\frac3u\right)du=\big[u-3\ln u\big]_4^6=2-3(\ln6-\ln4)=2-3\ln\frac32$",
  truth=num(Integral(exp(2*x)/(exp(x) + 3), (x, 0, log(3)))), tag='التكامل المحدود بالتعويض'),
# [r5] 2025 #9: definite integral of tan x sec^3 x on [0, pi/4] (u = sec x); earlier uses: f10q31 (tan x sec^5 x on [0, pi/3]),
# f19q32 (tan^3 x sec^2 x on [0, pi/3]); unit banks sec^4 on [0, pi/4], sec^3 on [0, pi/3]: always tan and sec from 0; here the other
# function family, cot x csc^3 x on [pi/6, pi/2] (u = csc x, du = -csc x cot x dx: a minus the tan-sec form does not have; csc(pi/6) = 2,
# csc(pi/2) = 1) -> -(1 - 8)/3 = 7/3; options = 2x2 grid: the sign of du kept or lost (-7/3) x csc(pi/6) = 2 or taken as sin(pi/6) = 1/2
# (u from 1/2 to 1: 7/24)
Q('f34q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{\frac{\pi}{6}}^{\frac{\pi}{2}}«0»\,dx$ هي:", (r'\cot x\csc^{3}x', cot(x)*csc(x)**3)),
  [O(r'\frac{7}{3}', R(7, 3)), O(r'-\frac{7}{3}', -R(7, 3)), O(r'-\frac{7}{24}', -R(7, 24)), O(r'\frac{7}{24}', R(7, 24))],
  r"$\cot x\csc^3x=\csc^2x\cdot\csc x\cot x$ ، و $u=\csc x \Rightarrow du=-\csc x\cot x\,dx$ ، والحدود: $x=\dfrac{\pi}{6}\to u=2$ ، $x=\dfrac{\pi}{2}\to u=1$" "\n"
  r"$\displaystyle\int_2^1-u^2\,du=\left[-\frac{u^3}{3}\right]_2^1=-\frac13+\frac83=\frac73$",
  truth=num(Integral(cot(x)*csc(x)**3, (x, pi/6, pi/2))), tag='التكامل المحدود بالتعويض'),
# [bg5.3-3] BOOK gap (not in papers 1-30): a trig substitution (u = tan x, sin x or cos x) before partial fractions; book S2 p. 55
# check (sec^2 x/(tan^2 x - 1)), p. 57 ex 29 (sin x/(cos x + cos^2 x)) and T21; template 2026r #7 (two distinct linear factors) with the
# substitution first as in the papers' u = e^x items (f20q33, f26q33): here sin x/(cos^2 x - 4), u = cos x, du = -sin x dx, then
# 1/(u^2 - 4) = (1/4)(1/(u - 2) - 1/(u + 2)) -> (1/4) ln|(cos x + 2)/(cos x - 2)| + C (u = sin x is item 28's substitution);
# options = 2x2 grid: the sign of du kept or lost (the ratio inverted) x the constant 1/4 = 1/(2a) or read as 1/2 (1/a)
Q('f34q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin x}{\cos^{2}x-4}', sin(x)/(cos(x)**2 - 4))),
  [A(r'\frac{1}{4}\ln\left|\frac{\cos x+2}{\cos x-2}\right|+C', log((cos(x) + 2)/(cos(x) - 2))/4),
   A(r'\frac{1}{4}\ln\left|\frac{\cos x-2}{\cos x+2}\right|+C', log((cos(x) - 2)/(cos(x) + 2))/4),
   A(r'\frac{1}{2}\ln\left|\frac{\cos x+2}{\cos x-2}\right|+C', log((cos(x) + 2)/(cos(x) - 2))/2),
   A(r'\frac{1}{2}\ln\left|\frac{\cos x-2}{\cos x+2}\right|+C', log((cos(x) - 2)/(cos(x) + 2))/2)],
  r"$u=\cos x \Rightarrow du=-\sin x\,dx$ ، فيصبح التكامل $\displaystyle-\int\frac{du}{u^2-4}$ ، و $\dfrac{1}{(u-2)(u+2)}=\dfrac{\frac14}{u-2}-\dfrac{\frac14}{u+2}$" "\n"
  r"$\displaystyle-\frac14\Big(\ln|u-2|-\ln|u+2|\Big)+C=\frac14\ln\left|\frac{\cos x+2}{\cos x-2}\right|+C$",
  truth=sin(x)/(cos(x)**2 - 4), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h1] 2026 #34: the integral of sec^2(sqrt x) by the substitution u = sqrt x, then parts (the second integral is tan's: a log);
# earlier uses: f5q34 (cos(sqrt(x)/2)), f8q34 (e^(-2 sqrt x)), f14q34 (e^(sqrt(x)/2)), f29q34 (2^(sqrt x)); unit banks: e^(sqrt x),
# e^(-sqrt x), cos sqrt x, sin sqrt x, cos 2 sqrt x, sin 2 sqrt x, cos sqrt(2x), csc^2 sqrt x; here the model's own structure with
# the derivative of sec instead of the derivative of tan, sec(sqrt x) tan(sqrt x): t = sqrt x, dx = 2t dt, parts on 2t sec t tan t
# (v = sec t, the second integral 2 times the integral of sec t = 2 ln|sec t + tan t|, book S2 p. 16 Ex 8) ->
# 2 sqrt x sec sqrt x - 2 ln|sec sqrt x + tan sqrt x| + C; options = the model's grid: the sign of each of the two terms
Q('f34q34', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sec\sqrt{x}\,\tan\sqrt{x}', sec(sqrt(x))*tan(sqrt(x)))),
  [A(r'2\sqrt{x}\,\sec\sqrt{x}-2\ln\left|\sec\sqrt{x}+\tan\sqrt{x}\right|+C', 2*sqrt(x)*sec(sqrt(x)) - 2*log(sec(sqrt(x)) + tan(sqrt(x)))),
   A(r'-2\sqrt{x}\,\sec\sqrt{x}+2\ln\left|\sec\sqrt{x}+\tan\sqrt{x}\right|+C', -2*sqrt(x)*sec(sqrt(x)) + 2*log(sec(sqrt(x)) + tan(sqrt(x)))),
   A(r'2\sqrt{x}\,\sec\sqrt{x}+2\ln\left|\sec\sqrt{x}+\tan\sqrt{x}\right|+C', 2*sqrt(x)*sec(sqrt(x)) + 2*log(sec(sqrt(x)) + tan(sqrt(x)))),
   A(r'-2\sqrt{x}\,\sec\sqrt{x}-2\ln\left|\sec\sqrt{x}+\tan\sqrt{x}\right|+C', -2*sqrt(x)*sec(sqrt(x)) - 2*log(sec(sqrt(x)) + tan(sqrt(x))))],
  r"$t=\sqrt x \Rightarrow x=t^2 \Rightarrow dx=2t\,dt$ ، فيصبح التكامل $\displaystyle\int2t\sec t\tan t\,dt$" "\n"
  r"بالأجزاء: $u=2t$ ، $dv=\sec t\tan t\,dt \Rightarrow v=\sec t$: $\displaystyle2t\sec t-\int2\sec t\,dt=2t\sec t-2\ln|\sec t+\tan t|+C$" "\n"
  r"وبالرجوع إلى $x$: $2\sqrt x\sec\sqrt x-2\ln\left|\sec\sqrt x+\tan\sqrt x\right|+C$",
  truth=sec(sqrt(x))*tan(sqrt(x)), tag='التكامل بالتعويض ثم بالأجزاء'),
# [bg5.5-6] BOOK gap (not in papers 1-30): the area between a curve and a chord whose equation must be found first (the papers always
# print the line's equation: f2q36, f8q36, f12q35); book S2 p. 85 ex 12 (the chord AB of 2/x^2 + x), p. 87 HOTS 27-28 (a normal);
# template 2025 #3 (the area of a shaded region from a figure without numbers) with the formulas of the essays' area between a
# parabola and a line: here f(x) = x^2 + 1 and the chord through A(-1, 2), B(4, 17) on it: slope 3, y = 3x + 5, the area of
# 3x + 5 - (x^2 + 1) = 4 + 3x - x^2 on [-1, 4] = 125/6 (the chord to B(3, 10) first written gave 3 + 2x - x^2 on [-1, 3], the
# integrand of f8q36 and u5e2q10, so it was moved); options = list: the area (125/6), the area under the chord alone (the
# trapezoid, 95/2), the area under the curve alone (80/3), the slope taken as 5 (the sign of x = -1 lost in the difference
# 4 - (-1), the line y = 5x + 7 through A: 275/6)
Q('f34q35', U5[5], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران: $f(x)=«0»$ ، والقطعة المستقيمة $AB$ الواصلة بين النقطتين $A(-1,\,2)$ و $B(4,\,17)$ الواقعتين عليه. مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'x^{2}+1', x**2 + 1)),
  [O(r'\frac{125}{6}', R(125, 6)), O(r'\frac{95}{2}', R(95, 2)), O(r'\frac{80}{3}', R(80, 3)), O(r'\frac{275}{6}', R(275, 6))],
  r"ميل $AB$: $\dfrac{17-2}{4-(-1)}=3$ ، ومعادلته $y-2=3(x+1)$ ، أي $y=3x+5$ ، والقطعة فوق المنحنى بين $x=-1$ و $x=4$" "\n"
  r"$\displaystyle\int_{-1}^{4}\Big((3x+5)-(x^2+1)\Big)dx=\int_{-1}^{4}\left(4+3x-x^2\right)dx=\left[4x+\frac{3x^2}{2}-\frac{x^3}{3}\right]_{-1}^{4}=\frac{56}{3}-\left(-\frac{13}{6}\right)=\frac{125}{6}$",
  truth=(lambda f_, a_, b_: ig(f_.subs(x, a_) + (f_.subs(x, b_) - f_.subs(x, a_))/(b_ - a_)*(x - a_) - f_, (x, a_, b_)))(x**2 + 1, -1, 4),
  figure=figure('f34q35', fig_chord34(x**2 + 1, -1, 4, (-2.6, 5.0), (-1.6, 20.0), (-2.5, 9.5)), 3.6, 3.2),
  tag='المساحة بين منحنيين'),
# [n22-36] NEW idea (not in papers 1-10; first form f22q36; another form in f19q35): the volume of a sphere as a solid of revolution;
# earlier uses: f22q36 (the semicircle sqrt(9 - x^2), the whole sphere 36 pi, no figure), f19q35 (sqrt(4x - x^2), a sphere centred at
# (2, 0), figure); here another question on the same object, a CAP of a sphere: the region under the semicircle f(x) = sqrt(16 - x^2)
# between the line x = 2 and the right end of the arch (the zero x = 4, not printed, as 2026 #36) -> pi times the integral of 16 - x^2
# from 2 to 4 = 40 pi/3; source: 2008 book u5-l5 (volumes of revolution: the sphere); template 2026 #36 (a figure, the line printed,
# the other limit a zero of f); options = 2x2 grid: the shaded part [2, 4] or the part [0, 2] (0 taken as the lower limit and the line
# as the upper: 88 pi/3) x pi kept or forgotten
Q('f34q36', U5[5], 'medium',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=2$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{16-x^{2}}', sqrt(16 - x**2))),
  [O(r'\frac{40\pi}{3}', 40*pi/3), O(r'\frac{88\pi}{3}', 88*pi/3), O(r'\frac{40}{3}', R(40, 3)), O(r'\frac{88}{3}', R(88, 3))],
  r"حدّ التكامل العلوي صفر الاقتران على يمين المستقيم: $16-x^2=0 \Rightarrow x=4$ ، والسفلي المستقيم $x=2$" "\n"
  r"$V=\pi\displaystyle\int_2^4\left(16-x^2\right)dx=\pi\left[16x-\frac{x^3}{3}\right]_2^4=\pi\left(\frac{128}{3}-\frac{88}{3}\right)=\frac{40\pi}{3}$",
  truth=pi*ig(16 - x**2, (x, 2, [s_ for s_ in solve(16 - x**2, x) if s_ > 0][0])),
  figure=figure('f34q36', fig_cap34(16, 2, (-4.8, 5.0), (-0.6, 5.2), r'$x=2$', (-3.6, 3.3)), 4.0, 2.6),
  tag='الحجوم الدورانية: حجم الكرة'),
# [bg5.6-5] BOOK gap (not in papers 1-30): the TIME at which the solution of a growth equation reaches a given value (t is the
# unknown; the papers ask k, f13q37 and f26q37, or the value at a given time, f1q37 and f29q37); book S2 p. 89 PotD (2), p. 98 Ex 5 (2)
# (t ~ 11) and check b, p. 101 ex 28; template 2026r #12 (dy/dx = y times a function of x through a point): here a context no item uses
# (subscribers are n10q9's and f21q32's, and 3000e^(0.2t) is u3e13q1's function), the jellyfish in an area of the Gulf of Aqaba,
# dN/dt = 0.25N (t in weeks), N(0) = 2000, N = 10000 when e^(0.25t) = 5 -> t = 4 ln 5; options = 2x2 grid: the ratio
# 10000/2000 = 5 or the difference 8000 inside ln (the initial value added, not multiplied) x divided by 0.25 (4) or multiplied by it (1/4)
Q('f34q37', U5[6], 'medium',
  r"يتزايد عدد قناديل البحر $N$ في منطقة من خليج العقبة وفق المعادلة التفاضلية: $\dfrac{dN}{dt}=0.25N$ ، حيث $t$ الزمن بالأسابيع منذ بدء رصدها. إذا كان عددها عند بدء الرصد $2000$ قنديل، فإنّ الزمن (بالأسابيع) الذي يصبح عنده عددها $10000$ قنديل هو:",
  [O(r'4\ln 5', 4*log(5)), O(r'\frac{1}{4}\ln 5', log(5)/4), O(r'4\ln 8000', 4*log(8000)), O(r'\frac{1}{4}\ln 8000', log(8000)/4)],
  r"$\dfrac{dN}{N}=0.25\,dt \Rightarrow \ln N=0.25t+C$ ، و $N(0)=2000$ ، إذن $N=2000e^{0.25t}$" "\n"
  r"$2000e^{0.25t}=10000 \Rightarrow e^{0.25t}=5 \Rightarrow 0.25t=\ln5 \Rightarrow t=\dfrac{\ln5}{0.25}=4\ln5$",
  truth=[s_ for s_ in solve(2000*exp(t/4) - 10000, t) if s_.is_real][0], tag='المعادلات التفاضلية: إيجاد الزمن'),
]
