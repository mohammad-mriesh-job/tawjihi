"""Full-year mock paper 10, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F10_1 = x**3-13*x-12                             # f10q1: (x + 1)(x + 3)(x - 4)
F10Q14 = [(0, 4), (2, 4), (4, 6), (6, 3)]        # f10q14: graph of f; x = 3 lies on the rising piece of slope 1, f(3) = 5
G10Q14 = [(0, 1), (2, 2), (4, 0), (6, 2)]        # f10q14: graph of g; x = 3 lies on the falling piece of slope -1, g(3) = 1
REL10_16 = 2*x**2+3*x*y+2*y**2-8                 # f10q16: the relation (meets the x-axis at x = -2, 2)
Z10_19 = -3 + 2*I                                # f10q19: the drawn vector
AL10_20 = atan(R(7, 3))                          # f10q20: alpha = Arg(3 + 7i)
A10_25, B10_25 = -3 + 2j, 1 - 2j                 # f10q25: the bisected segment
L10_25 = [('seg', complex(-5, -4), complex(4, 5), False)]     # f10q25: l is y = x + 1


def slope_x_int10():
    """the common slope of the tangents where 2x^2 + 3xy + 2y^2 = 8 meets the x-axis (f10q16)."""
    slopes = {imp(REL10_16, (r_, 0)) for r_ in solve(REL10_16.subs(y, 0), x)}
    assert len(slopes) == 1, slopes
    return slopes.pop()


def fig_vec10(p_, nm, off, lim):
    """one complex number drawn as a vector from the origin on a numbered grid (2024s #19 style, f10q19)."""
    def draw(fig, ax):
        complex_axes(ax, lim)
        ax.annotate('', (p_.real, p_.imag), (0, 0),
                    arrowprops=dict(arrowstyle='-|>', color=LINE, lw=1.8, shrinkA=0, shrinkB=0, mutation_scale=12))
        ax.text(p_.real + off[0], p_.imag + off[1], f'${nm}$', fontsize=13, color=LINE)
    return draw


def fig_bisector10():
    """line l = perpendicular bisector of AB, A(-3, 2) and B(1, -2) marked, equal halves and the right angle marked
    (2023 #25 style, f10q25); l is y = x + 1 and does not pass through O."""
    def draw(fig, ax):
        complex_axes(ax, 5)
        ax.plot([-5, 4], [-4, 5], color=LINE, lw=1.8); ax.text(3.3, 4.55, r'$l$', fontsize=13, color=LINE)
        ax.plot([-3, 1], [2, -2], color='#d04a1a', lw=1.1, ls=':')
        for (px, py), nm, off in [((-3, 2), 'A', (-0.3, 0.35)), ((1, -2), 'B', (0.25, -0.5))]:
            ax.plot(px, py, 'x', color='#d04a1a', ms=8, mew=1.6); ax.text(px + off[0], py + off[1], f'${nm}$', fontsize=11, color='#d04a1a')
        for mx, my in [(-2.2, 1.2), (0.2, -1.2)]:    # equal-length ticks on the two halves (kept off the axis labels)
            ax.plot([mx - 0.15, mx + 0.15], [my - 0.15, my + 0.15], color='#d04a1a', lw=1.2)
        d1, d2 = np.array([-1, 1])/math.sqrt(2)*0.32, np.array([1, 1])/math.sqrt(2)*0.32      # right-angle mark at (-1, 0), above the real axis
        m0 = np.array([-1, 0])
        corner = np.array([m0 + d1, m0 + d1 + d2, m0 + d2])
        ax.plot(corner[:, 0], corner[:, 1], color='#d04a1a', lw=1.0)
    return draw


A10 = [
# ---------------- unit 1
# [a10] E (expected: which linear expression is a factor), template 2026 #2 «أيُّ الآتية»: the cubic x^3 - 13x - 12 = (x + 1)(x + 3)(x - 4) with no x^2 term
# (published: x^3 - 4x^2 + x + 6 and 2x^3 + 9x^2 + 7x - 6); options = the true factor (x + 3) and the zero-sign flips (x - 3), (x - 1), (x + 4) of the three true factors
Q('f10q1', U1[1], 'easy',
  F(r"أيُّ الآتية يُعدّ عاملًا للاقتران: $f(x)=«0»$ ؟", (r'x^{3}-13x-12', F10_1)),
  [O('(x+3)', x+3), O('(x-3)', x-3), O('(x-1)', x-1), O('(x+4)', x+4)],
  r"نعوّض صفر كل مقدار في $f(x)$: $f(-3)=-27+39-12=0$" "\n" r"إذن $(x+3)$ عامل، أمّا $f(3)=f(1)=f(-4)=-24\ne0$",
  truth=lambda: x - [r_ for r_ in solve(F10_1, x) if r_ in (-3, 3, 1, -4)][0], tag='نظرية العوامل: تحديد عامل'),
# [d1] E (expected: factor theorem -> a constant), template 2026 #3: (x - 3) is a factor of x^3 - x^2 + kx - 6 -> k, the coefficient of x
# (published: (x + 2) with the coefficient of x^2, u1e9q6); options = zero sign (f(3) vs f(-3): -4 vs -14) x sign slip when moving the constant
Q('f10q2', U1[1], 'easy',
  F(r"إذا كان $(x-3)$ أحد عوامل الاقتران: $f(x)=«0»$ ، فإنّ قيمة الثابت $k$ هي:", (r'x^{3}-x^{2}+kx-6', x**3-x**2+k*x-6)),
  [O('-4', -4), O('4', 4), O('-14', -14), O('14', 14)],
  r"$(x-3)$ عامل، إذن $f(3)=0$: $27-9+3k-6=0$" "\n" r"$3k+12=0 \Rightarrow k=-4$",
  truth=lambda: solve(rem(x**3-x**2+k*x-6, 3), k)[0], tag='نظرية العوامل وإيجاد ثابت'),
# [p2] E (expected: two distinct linear factors), template 2026 #2 «أيُّ الآتية»: (x - 16)/((x - 1)(x + 4)), the negative constant on the first factor
# (published: (x + 11)/((x - 4)(x + 1))); options = the constants swapped between the fractions (each found with the other zero) x the sign of -3 lost
Q('f10q3', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{x-16}{(x-1)(x+4)}', (x-16)/((x-1)*(x+4)))),
  [O(r'\frac{4}{x+4}-\frac{3}{x-1}', 4/(x+4)-3/(x-1)), O(r'\frac{4}{x-1}-\frac{3}{x+4}', 4/(x-1)-3/(x+4)),
   O(r'\frac{4}{x+4}+\frac{3}{x-1}', 4/(x+4)+3/(x-1)), O(r'\frac{4}{x-1}+\frac{3}{x+4}', 4/(x-1)+3/(x+4))],
  r"$\dfrac{x-16}{(x-1)(x+4)}=\dfrac{A}{x-1}+\dfrac{B}{x+4} \Rightarrow x-16=A(x+4)+B(x-1)$" "\n"
  r"$x=1$: $-15=5A \Rightarrow A=-3$ ، و $x=-4$: $-20=-5B \Rightarrow B=4$",
  truth=(x-16)/((x-1)*(x+4)), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i1] 2026 #5: simplest form of 4cos(x - pi/3) - 2sqrt3 sin x (difference formula + exact values, the sin x terms cancel and cos x survives; the second of
# the three shapes; published: cos(x - pi/3) - (1/2) cos x keeps sin x, u2e1q2; the factor 4 gives an option set of its own); options = coefficient
# (4 cos pi/3 vs 4 sin pi/3) x surviving function (cos vs sin)
Q('f10q4', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'4\cos\left(x-\frac{\pi}{3}\right)-2\sqrt{3}\sin x', 4*cos(x-pi/3)-2*sqrt(3)*sin(x))),
  [O(r'2\cos x', 2*cos(x)), O(r'2\sqrt{3}\cos x', 2*sqrt(3)*cos(x)), O(r'2\sin x', 2*sin(x)), O(r'2\sqrt{3}\sin x', 2*sqrt(3)*sin(x))],
  r"$4\cos\left(x-\frac{\pi}{3}\right)=4\left(\cos x\cos\frac{\pi}{3}+\sin x\sin\frac{\pi}{3}\right)=2\cos x+2\sqrt3\sin x$" "\n"
  r"$2\cos x+2\sqrt3\sin x-2\sqrt3\sin x=2\cos x$",
  truth=4*cos(x-pi/3)-2*sqrt(3)*sin(x), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [d2] 2026 #4: sin(theta/2) from cos theta = 23/25, theta in the 4th quadrant (theta/2 in the 2nd: positive; first of the two uses; published: cos theta = 7/8);
# options = sign (quadrant of theta/2) x the 1 - cos vs 1 + cos formula
Q('f10q5', U2[2], 'medium',
  r"إذا كان: $\frac{3\pi}{2}<\theta<2\pi$ ، $\cos\theta=\frac{23}{25}$ ، فإنّ قيمة $\sin\frac{\theta}{2}$ تساوي:",
  [O(r'\frac{1}{5}', R(1, 5)), O(r'-\frac{1}{5}', -R(1, 5)), O(r'\frac{2\sqrt{6}}{5}', 2*sqrt(6)/5), O(r'-\frac{2\sqrt{6}}{5}', -2*sqrt(6)/5)],
  r"$\frac{3\pi}{4}<\frac{\theta}{2}<\pi$ (الربع الثاني) فالجيب موجب" "\n"
  r"$\sin\frac{\theta}{2}=\sqrt{\dfrac{1-\cos\theta}{2}}=\sqrt{\dfrac{1-\frac{23}{25}}{2}}=\sqrt{\dfrac{1}{25}}=\dfrac{1}{5}$",
  truth=sin((2*pi-acos(R(23, 25)))/2), tag='نصف الزاوية مع تحديد الربع'),
# [d13] E (expected; WB u2-l2 #19), template 2026 #6: sin 10x/(cos 7x + cos 3x) -> sin 5x/cos 2x (sum to product with the cosine-sum formula, then the
# double angle; published: the sine sum sin 8x/(sin 5x + sin 3x), and cos 195 - cos 75); options = fraction inverted x sin/cos swapped in the formula
Q('f10q6', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\sin 10x}{\cos 7x+\cos 3x}', sin(10*x)/(cos(7*x)+cos(3*x)))),
  [O(r'\frac{\sin 5x}{\cos 2x}', sin(5*x)/cos(2*x)), O(r'\frac{\cos 2x}{\sin 5x}', cos(2*x)/sin(5*x)),
   O(r'\frac{\cos 5x}{\sin 2x}', cos(5*x)/sin(2*x)), O(r'\frac{\sin 2x}{\cos 5x}', sin(2*x)/cos(5*x))],
  r"$\cos7x+\cos3x=2\cos5x\cos2x$ ، و $\sin10x=2\sin5x\cos5x$" "\n"
  r"$\dfrac{2\sin5x\cos5x}{2\cos5x\cos2x}=\dfrac{\sin5x}{\cos2x}$",
  truth=sin(10*x)/(cos(7*x)+cos(3*x)), tag='تحويل المجموع إلى ضرب'),
# [e7] E (expected; WB u2-l3 #7), template 2026 #7: 3 cot^2 x + 4 csc x = 1 -> (3 csc x - 2)(csc x + 2) = 0, csc x = 2/3 rejected (|csc x| >= 1),
# csc x = -2 accepted (published: 2 cot^2 x - 5 csc x = -4 with csc x = 2 accepted); options = csc vs sec x sign of the accepted root
Q('f10q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=1$ في الفترة $[0,\,2\pi)$ هي:", (r'3\cot^{2}x+4\csc x', 3*cot(x)**2+4*csc(x))),
  [O(st(r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(7*P/6, 11*P/6), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'),
   O(st(r'\frac{2\pi}{3}', r'\frac{4\pi}{3}'), S_(2*P/3, 4*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 5*P/3), 'set')],
  r"$\cot^2x=\csc^2x-1$: $3\csc^2x-3+4\csc x-1=0 \Rightarrow 3\csc^2x+4\csc x-4=0$" "\n"
  r"$(3\csc x-2)(\csc x+2)=0$: $\csc x=\frac23$ مرفوض لأنّ $|\csc x|\ge1$ ، و $\csc x=-2 \Rightarrow \sin x=-\frac12 \Rightarrow x=\frac{7\pi}{6},\ \frac{11\pi}{6}$",
  truth=lambda: sols(3*cot(x)**2+4*csc(x)-1, 0, 2*pi), tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
# [e21] E (expected: shifted angle), template 2026 #8: cos(x + pi/3) = -1/2 in [0, 2 pi): u = x + pi/3 in [pi/3, 7pi/3) gives u = 2pi/3, 4pi/3 with no
# wrap-around (published: sin(x - pi/3) = 1/2); options = direction of the shift (subtract vs add pi/3) x reference angle (pi/3 vs pi/6)
Q('f10q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-\frac{1}{2}$ في الفترة $[0,\,2\pi)$ هي:", (r'\cos\left(x+\frac{\pi}{3}\right)', cos(x+pi/3))),
  [O(st(r'\frac{\pi}{3}', r'\pi'), S_(P/3, P), 'set'), O(st(r'\pi', r'\frac{5\pi}{3}'), S_(P, 5*P/3), 'set'),
   O(st(r'\frac{\pi}{2}', r'\frac{5\pi}{6}'), S_(P/2, 5*P/6), 'set'), O(st(r'\frac{7\pi}{6}', r'\frac{3\pi}{2}'), S_(7*P/6, 3*P/2), 'set')],
  r"نفرض $u=x+\frac{\pi}{3}$ ، فإنّ $\frac{\pi}{3}\le u<\frac{7\pi}{3}$ ، و $\cos u=-\frac12$ في الربعين الثاني والثالث" "\n"
  r"$u=\frac{2\pi}{3},\ \frac{4\pi}{3} \Rightarrow x=u-\frac{\pi}{3}=\frac{\pi}{3},\ \pi$",
  truth=lambda: sols(cos(x+pi/3)+R(1, 2), 0, 2*pi), tag='معادلة بزاوية مزاحة في فترة'),
# ---------------- unit 3
# [6o] 2026 #9: f'(x) x f(x) for f = (sin x + cos x)/2 collapses to a double angle (first of the two uses: the sum sin x + cos x with a coefficient, here
# the fraction 1/2; published: 2 sin x + 2 cos x, 3 cos x - 3 sin x, sin x - cos x; paper 4: sqrt2 sin x - sqrt2 cos x); options = sign x sin/cos
Q('f10q9', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)\times f(x)$ هو:", (r'\frac{\sin x+\cos x}{2}', (sin(x)+cos(x))/2)),
  [O(r'\frac{1}{4}\cos 2x', cos(2*x)/4), O(r'-\frac{1}{4}\cos 2x', -cos(2*x)/4), O(r'\frac{1}{4}\sin 2x', sin(2*x)/4), O(r'-\frac{1}{4}\sin 2x', -sin(2*x)/4)],
  r"$f'(x)=\dfrac{\cos x-\sin x}{2}$" "\n"
  r"$f'(x)\times f(x)=\dfrac{(\cos x-\sin x)(\cos x+\sin x)}{4}=\dfrac{\cos^2x-\sin^2x}{4}=\dfrac14\cos2x$",
  truth=Dx((sin(x)+cos(x))/2)*((sin(x)+cos(x))/2), tag='مشتقات الاقترانات المثلثية'),
# [6f1] 2025 #5: slope of the normal to 2^(-3x) at x = log_2 3, where 2^(-3x) = 3^(-3) = 1/27 (published: 3^(-2x) at log_3 5, 3^(1-2x) at 1);
# options = sign (negative reciprocal vs plain reciprocal) x value of 2^(-3x) there (1/27 vs 27)
Q('f10q10', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ ميل العمودي على المماس لمنحنى الاقتران $f(x)$ عندما $x=\log_{2}3$ هو:", (r'2^{-3x}', 2**(-3*x))),
  [O(r'\frac{9}{\ln 2}', 9/log(2)), O(r'-\frac{9}{\ln 2}', -9/log(2)), O(r'\frac{1}{81\ln 2}', 1/(81*log(2))), O(r'-\frac{1}{81\ln 2}', -1/(81*log(2)))],
  r"$f'(x)=-3\ln2\cdot2^{-3x}$ ، و $2^{-3\log_2 3}=3^{-3}=\frac{1}{27}$" "\n"
  r"ميل المماس $-\dfrac{3\ln2}{27}=-\dfrac{\ln2}{9}$ ، وميل العمودي $\dfrac{9}{\ln2}$",
  truth=-1/Dx(2**(-3*x)).subs(x, log(3, 2)), tag='معادلة العمودي على المماس'),
# [7g] 2026 #10: square root times a polynomial with the constant b, f'(9) given -> b (second of the three uses: the square root, at 9; published: sqrt x (x + b)
# at 4, cube roots at -1; paper 6: cube root times (2x + b)); options = small integers (the 1/2 of the root dropped, the term sqrt x (-1) dropped, its sign)
Q('f10q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(9)=-1$ ، فإنّ قيمة الثابت $b$ هي:", (r'\sqrt{x}\,(b-x)', sqrt(x)*(b-x))),
  [O('21', 21), O('15', 15), O('3', 3), O('-15', -15)],
  r"$f'(x)=\dfrac{1}{2\sqrt x}(b-x)+\sqrt x\cdot(-1)$" "\n"
  r"$f'(9)=\dfrac{b-9}{6}-3=-1 \Rightarrow \dfrac{b-9}{6}=2 \Rightarrow b=21$",
  truth=lambda: solve(Dx(sqrt(x)*(b-x)).subs(x, 9)+1, b)[0], tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [7b1] 2023 #5: f'''(x) when f'(x) = (x^3 + 6)/x^2 (split first: x + 6x^(-2); published: 3(x^3 - 2)/x^3 and (x^2 - 4)/x^2, a quotient by the same
# power); options = sign x one derivative too many (f^(4) = -144/x^5), as m8q14
Q('f10q12', U3[2], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، $x\ne0$ ، فإنّ $f'''(x)$ هي:", (r'\frac{x^{3}+6}{x^{2}}', (x**3+6)/x**2)),
  [O(r'\frac{36}{x^{4}}', 36/x**4), O(r'-\frac{36}{x^{4}}', -36/x**4), O(r'-\frac{144}{x^{5}}', -144/x**5), O(r'\frac{144}{x^{5}}', 144/x**5)],
  r"$f'(x)=x+6x^{-2}$ ، $f''(x)=1-12x^{-3}$" "\n" r"$f'''(x)=36x^{-4}=\dfrac{36}{x^{4}}$",
  truth=diff((x**3+6)/x**2, x, 2), tag='المشتقات العليا'),
# [8f2] 2024s #11: f'(4) of log_7(x^2 - 3x), u(4) = 4 and u'(4) = 5 (published: log_3(x^2 + 4x), log_5(x^2 + 1), log_2(x^2 + 4));
# options = ln 7 missing / not divided by u(4) / ln 7 in the numerator, as the model
Q('f10q13', U3[3], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(4)$ هي:", (r'\log_{7}(x^{2}-3x)', log(x**2-3*x, 7))),
  [O(r'\frac{5}{4\ln 7}', 5/(4*log(7))), O(r'\frac{5}{\ln 7}', 5/log(7)), O(r'\frac{5}{4}', R(5, 4)), O(r'\frac{5\ln 7}{4}', 5*log(7)/4)],
  r"$f'(x)=\dfrac{2x-3}{(x^2-3x)\ln7}$" "\n" r"$f'(4)=\dfrac{8-3}{(16-12)\ln7}=\dfrac{5}{4\ln7}$",
  truth=Dx(log(x**2-3*x, 7)).subs(x, 4), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8k1] 2026 #14: two piecewise-linear graphs, h = f^2 + g^2 (the third of the three combinations; paper 4: f^2 - g, paper 7: g^2 + 3f); x = 3 lies inside
# a piece of both graphs; options = sign of f'(3) x sign of g'(3)
Q('f10q14', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f^{2}(x)+g^{2}(x)$ ، فإنّ $h'(3)$ هي:",
  [O('8', 8), O('-12', -12), O('12', 12), O('-8', -8)],
  r"من الشكل: $f(3)=5$ ، $f'(3)=1$ ، $g(3)=1$ ، $g'(3)=-1$" "\n" r"$h'(3)=2f(3)f'(3)+2g(3)g'(3)=2(5)(1)+2(1)(-1)=8$",
  truth=lambda: (lambda fv, fs, gv, gs: 2*fv(3)*fs(3)+2*gv(3)*gs(3))(*pw(F10Q14), *pw(G10Q14)),
  figure=figure('f10q14', draw_two(F10Q14, G10Q14, 6, 6, (0.2, 4.3), (5.25, 0.45)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [8g] 2025 #8: f'(0) of 6e^(x^2) sqrt(3x + 4), the first term vanishes at 0 (published: 2e^(x^4) sqrt(5x + 1), 4e^(x^3) sqrt(2x + 9), 3e^(x^2) sqrt(2x + 1));
# options = small values (the inner factor 3 lost, the 1/2 of the root lost, 0)
Q('f10q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(0)$ هو:", (r'6e^{x^{2}}\sqrt{3x+4}', 6*exp(x**2)*sqrt(3*x+4))),
  [O(r'\frac{9}{2}', R(9, 2)), O(r'\frac{3}{2}', R(3, 2)), O('9', 9), O('0', 0)],
  r"$f'(x)=6\left(2xe^{x^2}\sqrt{3x+4}+e^{x^2}\cdot\dfrac{3}{2\sqrt{3x+4}}\right)$" "\n"
  r"$f'(0)=6\left(0+1\cdot\dfrac{3}{2\cdot2}\right)=\dfrac{9}{2}$",
  truth=Dx(6*exp(x**2)*sqrt(3*x+4)).subs(x, 0), tag='مشتقة الضرب'),
# [l4h] E (expected; WB u3-l4 #16), template 2026 #17: the x-intercepts of 2x^2 + 3xy + 2y^2 = 8 (x = -2, 2), the common slope of the tangents there
# (published: 3x^2 + xy + y^2 = 12 with slope -6); options = sign x reciprocal
Q('f10q16', U3[4], 'medium',
  F(r"إذا قطع منحنى العلاقة: $«0»=8$ المحور $x$ في نقطتين، فإنّ ميل المماس لمنحنى العلاقة عند كلٍّ من هاتين النقطتين هو:", (r'2x^{2}+3xy+2y^{2}', 2*x**2+3*x*y+2*y**2)),
  [O(r'-\frac{4}{3}', -R(4, 3)), O(r'\frac{4}{3}', R(4, 3)), O(r'-\frac{3}{4}', -R(3, 4)), O(r'\frac{3}{4}', R(3, 4))],
  r"عند $y=0$: $2x^2=8 \Rightarrow x=\pm2$" "\n"
  r"$4x+3y+3x\dfrac{dy}{dx}+4y\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{4x+3y}{3x+4y}$ ، وعند $(2,\,0)$ و $(-2,\,0)$: $\dfrac{dy}{dx}=-\dfrac{4x}{3x}=-\dfrac{4}{3}$",
  truth=slope_x_int10, tag='مماس منحنى علاقة ضمنية'),
# [l4i] E (expected; WB u3-l4 #12), template 2026 #16: d2y/dx2 of x^2 + y^2 = 5 at (2, -1), a point below the x-axis (published: x^2 + y^2 = 10 at (3, 1));
# options = list (the term (y')^2 dropped, its sign, the overall sign)
Q('f10q17', U3[4], 'hard',
  F(r"إذا كان: $«0»=5$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عند النقطة $(2,\,-1)$ تساوي:", (r'x^{2}+y^{2}', x**2+y**2)),
  [O('5', 5), O('-5', -5), O('1', 1), O('-3', -3)],
  r"$x+y\,y'=0$ ، وعند $(2,\,-1)$: $y'=-\dfrac{x}{y}=2$" "\n" r"$1+(y')^2+y\,y''=0 \Rightarrow 1+4-y''=0 \Rightarrow y''=5$",
  truth=imp(x**2+y**2-5, (2, -1), order=2), tag='المشتقة الثانية بالاشتقاق الضمني'),
# [10a] 2023 #11: two perpendicular roads, a bus moving toward the intersection, a fixed school on the other road (a 5-12-13 triangle; published: a cyclist and
# a tower, a train and a weather station, a car and a police station); options = sign (approaching, dx/dt < 0) x magnitude (the fixed distance used instead of x)
Q('f10q18', U3[5], 'medium',
  r"$l$ و $m$ طريقان مستقيمان متعامدان في النقطة $C$. تقع مدرسة على الطريق $m$ وتبعد $5\ \text{km}$ عن نقطة التقاطع $C$. إذا تحرّكت حافلة على الطريق $l$ بسرعة $39\ \text{km/h}$ في اتجاه نقطة التقاطع $C$ ، فما معدّل تغيّر المسافة بين الحافلة والمدرسة عندما تكون الحافلة على بُعد $12\ \text{km}$ من نقطة التقاطع؟",
  [O('-36', -36, units='km/h'), O('36', 36, units='km/h'), O('-15', -15, units='km/h'), O('15', 15, units='km/h')],
  r"$D^2=x^2+5^2$ ، وعند $x=12$: $D=\sqrt{144+25}=13$" "\n"
  r"$2D\dfrac{dD}{dt}=2x\dfrac{dx}{dt} \Rightarrow \dfrac{dD}{dt}=\dfrac{12(-39)}{13}=-36\ \text{km/h}$",
  truth=lambda: diff(sqrt((12-39*t)**2+25), t).subs(t, 0), tag='معدلات مرتبطة: نظرية فيثاغورس'),
# ---------------- unit 4
# [11d] 2024s #19: a vector in the Argand plane -> conj z (here in the 2nd quadrant; published: the 4th and the 3rd quadrants); options = coordinates read
# correctly vs swapped (the point read as 2 - 3i) x the right sign change vs a wrong one (-z = 3 - 2i; the swapped number itself)
Q('f10q19', U4[1], 'easy',
  r"معتمدًا المستوى المركّب الآتي الذي يُبيّن العدد المركّب $z$ ، فإنّ مرافق $z$ هو:",
  [O(r'\bar{z}=-3-2i', -3-2*I, 'eq'), O(r'\bar{z}=3-2i', 3-2*I, 'eq'), O(r'\bar{z}=2+3i', 2+3*I, 'eq'), O(r'\bar{z}=2-3i', 2-3*I, 'eq')],
  r"من الشكل: $z=-3+2i$" "\n" r"المرافق يغيّر إشارة الجزء التخيلي فقط: $\bar z=-3-2i$",
  truth=conjugate(Z10_19), figure=figure('f10q19', fig_vec10(complex(-3, 2), 'z', (-0.5, 0.2), 4), 3.0, 3.0),
  tag='المرافق من التمثيل البياني', lead=NOTE_I(19, 25)),
# [11h] 2024 #20: Arg(3 + 7i) = alpha -> Arg(7 + 3i) = pi/2 - alpha (the parts swapped, both numbers in the 1st quadrant; published: Arg(5 + 2i) -> Arg(2 + 5i),
# Arg(2 + 3i) -> Arg(-3 + 2i)); options = the Arg of the numbers taken for the swap: iz = -7 + 3i (alpha + pi/2), -conj z = -3 + 7i (pi - alpha), conj z (-alpha)
Q('f10q20', U4[1], 'medium',
  r"إذا كان: $\text{Arg}(3+7i)=\alpha$ ، فإنّ $\text{Arg}(7+3i)$ هي:",
  [O(r'\frac{\pi}{2}-\alpha', P/2-AL10_20, sym={'alpha': AL10_20}), O(r'\alpha+\frac{\pi}{2}', AL10_20+P/2, sym={'alpha': AL10_20}),
   O(r'\pi-\alpha', P-AL10_20, sym={'alpha': AL10_20}), O(r'-\alpha', -AL10_20, sym={'alpha': AL10_20})],
  r"العددان في الربع الأول: $\tan\alpha=\frac73$ ، وسعة $7+3i$ ظلّها $\frac37=\cot\alpha$" "\n" r"إذن $\text{Arg}(7+3i)=\frac{\pi}{2}-\alpha$",
  truth=arg(7+3*I), tag='السعة الرئيسة'),
# [11n2] 2026r #18: trig form of 2i(-sqrt3 + i): expand first to -2 - 2sqrt3 i (3rd quadrant, modulus 4; published: 5i(-1 + i) and -2i(sqrt3 + i));
# options = the i^2 = +1 slip (2 - 2sqrt3 i: -pi/3), the reference angle pi/6 (-5pi/6), the 2nd-quadrant rule pi - pi/3 used in the 3rd quadrant (2pi/3)
Q('f10q21', U4[1], 'medium',
  r"الصورة المثلثية للعدد المركّب $w=2i(-\sqrt{3}+i)$ هي:",
  [O(trig('4', r'-\frac{2\pi}{3}'), 4*(cos(-2*P/3)+I*sin(-2*P/3))), O(trig('4', r'-\frac{\pi}{3}'), 4*(cos(-P/3)+I*sin(-P/3))),
   O(trig('4', r'-\frac{5\pi}{6}'), 4*(cos(-5*P/6)+I*sin(-5*P/6))), O(trig('4', r'\frac{2\pi}{3}'), 4*(cos(2*P/3)+I*sin(2*P/3)))],
  r"$w=-2\sqrt3\,i+2i^2=-2-2\sqrt3\,i$ (الربع الثالث) ، و $|w|=\sqrt{4+12}=4$" "\n"
  r"زاوية الإسناد: $\tan\theta=\dfrac{2\sqrt3}{2}=\sqrt3 \Rightarrow \theta=\dfrac{\pi}{3}$ ، $\text{Arg}(w)=-\pi+\dfrac{\pi}{3}=-\dfrac{2\pi}{3}$",
  truth=expand(2*I*(-sqrt(3)+I)), tag='كتابة العدد بالصورة المثلثية'),
# [12F] 2024 #21 (z^2 - w^2: the square of a complex number): first item of the shared stem, (z - w)^2 (form 7 of the ten pairs); options = real part
# (i^2 = -1 vs +1: -8 vs 10) x sign of the imaginary part (the middle term 2(1)(-3i) taken as +6i)
Q('f10q22', U4[2], 'easy',
  r"ناتج $(z-w)^{2}$ هو:",
  [O('-8-6i', -8-6*I), O('10-6i', 10-6*I), O('-8+6i', -8+6*I), O('10+6i', 10+6*I)],
  r"$z-w=(5-4)+(-1-2)i=1-3i$" "\n" r"$(1-3i)^2=1-6i+9i^2=1-6i-9=-8-6i$",
  truth=expand((5-I-(4+2*I))**2), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=5-i$ ، $w=4+2i$", 22, 23)),
# [12F] 2026 #20 (z + iw + k): second item of the shared stem, conj(z) + iw (form 7); options = real part (i^2 = -1 vs +1 in iw: 3 vs 7) x imaginary
# part (conj z used or z kept: 5 vs 3), as the model
Q('f10q23', U4[2], 'medium',
  r"ناتج $\bar{z}+iw$ هو:",
  [O('3+5i', 3+5*I), O('7+5i', 7+5*I), O('3+3i', 3+3*I), O('7+3i', 7+3*I)],
  r"$\bar z=5+i$ ، و $iw=4i+2i^2=-2+4i$" "\n" r"$\bar z+iw=5+i-2+4i=3+5i$",
  truth=expand(conjugate(5-I)+I*(4+2*I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12e] 2026r #19: z + 4 conj(z) = 15 + 6i -> z = 3 - 2i (second of the two uses: the + form; published: z + 3 conj z = 8 + 10i, z + 2 conj z = 9 - 2i,
# and three - forms); options = sign of the imaginary part (-3y = 6 solved as y = 2) x real and imaginary parts swapped
Q('f10q24', U4[2], 'medium',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $z+4\bar{z}=15+6i$ ، فإنّ $z$ هو:",
  [O('3-2i', 3-2*I), O('3+2i', 3+2*I), O('-2+3i', -2+3*I), O('2+3i', 2+3*I)],
  r"نفرض $z=x+yi$: $x+yi+4(x-yi)=5x-3yi=15+6i$" "\n" r"$5x=15 \Rightarrow x=3$ ، و $-3y=6 \Rightarrow y=-2$ ، إذن $z=3-2i$",
  truth=lambda: (lambda e_: (lambda s_: s_[X]+s_[Y]*I)(solve([re(e_), im(e_)], [X, Y])))(expand(X+Y*I+4*(X-Y*I)-15-6*I)), tag='معادلة فيها العدد ومرافقه'),
# [13b] 2023 #25: perpendicular bisector drawn on a grid with its two points A(-3, 2) and B(1, -2) (the line y = x + 1 does not pass through O; published
# points: (-2, 3)/(2, 1), (-3, -2)/(1, 2), (3, 3)/(1, -1), (0, 3)/(4, 1)); options = sign of each point's term
IndexQ('f10q25', U4[3], 'medium',
  r"معتمدًا الشكل الآتي، ما معادلة المستقيم $l$ (بدلالة $z$) المُمثَّل بيانيًّا؟",
  [T(r'$|z+3-2i|=|z-1+2i|$', bisector(A10_25, B10_25)), T(r'$|z-3+2i|=|z+1-2i|$', bisector(-A10_25, -B10_25)),
   T(r'$|z+3-2i|=|z+1-2i|$', bisector(A10_25, -B10_25)), T(r'$|z-3+2i|=|z-1+2i|$', bisector(-A10_25, B10_25))],
  r"$l$ عمود منصّف للقطعة $AB$ ، حيث $A(-3,2)$ أي $-3+2i$ ، و $B(1,-2)$ أي $1-2i$" "\n" r"$|z-(-3+2i)|=|z-(1-2i)| \Rightarrow |z+3-2i|=|z-1+2i|$",
  truth=region_truth(bisector(A10_25, B10_25), L10_25, 5), figure=figure('f10q25', fig_bisector10(), 3.4, 3.4), tag='كتابة معادلة محل هندسي'),
]
