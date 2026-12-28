"""Full-year mock paper 43, items 25-45 (unit 5); imported by mock_fy.py. Papers 43 and 44 ask only what no question of the site asked before:
the ideas left open by papers 41 and 42, and combinations of two taught skills ([N..], NEW FORM).
The comment above each item starts with its [code]: GAP book = the 2008 student book (S2, with the page), GAP ministry = a past ministry paper
(2017-2026, essays included; m + number = a scanned 2017-2020 paper). Numbers and functions are never those of the source."""
import mpmath
import numpy as np
from sympy import symbols
from s2_helpers import *
from u5_helpers import ode_gen_ok
from fy_helpers import *

F43_41 = (2*x - 4)/(x**2 - 2*x - 3)                  # item 39: zero at x = 2, no asymptote on [0, 2]
k43_ = symbols('k_', positive=True)
m43_ = symbols('m_')


def line_fig43(fig, ax):
    """item 27: a line through the origin, nothing measured; the triangle over [0, 4] shaded"""
    axes_style(ax, (-2.2, 5.3), (-4.4, 9.6), ticks=False)
    xs = np.linspace(-1.9, 4.6, 50)
    ax.plot(xs, 2*xs, color='#1f5fbf', lw=1.9)
    xr = np.linspace(0, 4, 50); ax.fill_between(xr, 2*xr, 0*xr, color='#9cc3ef', alpha=0.85, lw=0)
    ax.plot([4, 4], [0, 8], color='#444444', lw=1, ls='--')
    ax.text(4, -1.0, '$4$', ha='center', fontsize=11); ax.text(-0.15, -1.0, '$0$', ha='right', fontsize=11)
    ax.text(2.45, 7.2, '$f(x)$', color='#1f5fbf', fontsize=12)


def meet_fig43(fig, ax):
    """item 28: the line f and the parabola h meet on the y-axis (no numbers)"""
    bare_area([(3 - x, '#1f5fbf'), (x**2 - 4*x + 3, '#d04a1a')], [], (-1.5, 5.2), (-2.4, 6.6),
              labels=[(-1.4, 3.0, '$f(x)$', '#1f5fbf'), (4.35, 3.2, '$h(x)$', '#d04a1a')])(fig, ax)
    ax.plot(0, 3, 'o', color='#333333', ms=5, zorder=6)


def rational_fig43(fig, ax):
    """item 39: the curve from the y-axis to its own zero, shaded; the zero is not labelled"""
    bare_area([(F43_41, '#1f5fbf')], [(F43_41, Integer(0), 0, 2)], (-0.62, 2.75), (-0.75, 2.3), labels=[(0.45, 1.25, '$f(x)$', '#1f5fbf')])(fig, ax)


def quad43(f_, a_, b_):
    return mpmath.quad(f_, mpmath.linspace(a_, b_, 9))


am43 = symbols('a', real=True)                          # item 31: the constant of the antiderivative


B43_1 = [
# ---------------- lesson 1
# [gap u5-l1-d] GAP book: a definite integral equal to a pi + b: the pi part and the rational part are separated; S2 p. 24 ex 40. Site before: one constant, a pi (f34q26, f37q26). Options = sign
# of the integral of sin 2x x the factor 2 multiplied
Q('f43q25', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{\frac{\pi}{4}}^{\pi}(«0»)\,dx=a\pi+b$ ، حيث $a$ و $b$ عددان نسبيان، فإنّ قيمة: $a\cdot b$ هي:", (r'8+\sin 2x', 8+sin(2*x))),
  [O('-3', -3), O('3', 3), O('-12', -12), O('12', 12)],
  r"$\Big[8x-\frac12\cos2x\Big]_{\frac{\pi}{4}}^{\pi}=\left(8\pi-\frac12\right)-(2\pi-0)=6\pi-\frac12$" "\n"
  r"$a=6\ ,\ b=-\frac12 \Rightarrow a\cdot b=-3$",
  truth=lambda: (lambda v_: v_.coeff(P)*v_.subs(P, 0))(expand(ig(8+sin(2*x), (x, P/4, P)))), tag='التكامل المحدود: فصل ثابتين نسبيين'),
# [gap o4] GAP ministry: the integrand is the CONSTANT k that also stands in the limits; 2022 #8, m4245 Q1b2. Site before: k in the limits or in the function, never a constant integrand. Options =
# the limits subtracted with a wrong sign x the factor k forgotten
Q('f43q26', U5[1], 'medium',
  r"إذا كان: $\displaystyle\int_{k-5}^{3k-5}k\,dx=72$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('6', 6), O('9', 9), O('36', 36), O('41', 41)],
  r"$k$ ثابت بالنسبة إلى $x$: $\displaystyle\int_{k-5}^{3k-5}k\,dx=k\big[(3k-5)-(k-5)\big]=2k^2$" "\n"
  r"$2k^2=72 \Rightarrow k^2=36 \Rightarrow k=6$ لأنّ $k>0$",
  truth=lambda: solve(ig(k43_, (x, k43_-5, 3*k43_-5))-72, k43_)[0], tag='التكامل المحدود: ثابت في الاقتران وفي الحدود'),
# [gap o14] GAP ministry: a line through the origin in the figure, one integral given: its slope, then another integral with a part below the axis; 2022s #11. Site before: the rule given, or areas
# written on the figure. Options = the lower part added x the half of the triangle forgotten
Q('f43q27', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران الخطي $f$ المارّ بنقطة الأصل. إذا كان: $\displaystyle\int_{0}^{4}f(x)\,dx=24$ ، فإنّ قيمة $\displaystyle\int_{-1}^{3}f(x)\,dx$ هي:",
  [O('12', 12), O('15', 15), O('6', 6), O(r'\frac{15}{2}', R(15, 2))],
  r"$f(x)=mx$: $\displaystyle\int_0^4mx\,dx=8m=24 \Rightarrow m=3$" "\n"
  r"$\displaystyle\int_{-1}^{3}3x\,dx=\frac32\Big[x^2\Big]_{-1}^{3}=\frac32(9-1)=12$",
  truth=lambda: ig(solve(ig(m43_*x, (x, 0, 4))-24, m43_)[0]*x, (x, -1, 3)), figure=figure('f43q27', line_fig43, 3.8, 3.0), tag='التكامل المحدود: اقتران خطي من الشكل'),
# [gap o27] GAP ministry: a line and a parabola meet on the y-axis: h' is given and its constant is READ from the shared intercept of f; 2023so #2. Site before: the point given in words or on
# the axes (f12q28, f27q29). Options = the constant forgotten x h(2) in place of h(-2)
Q('f43q28', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين: $f(x)=3-x$ و $h(x)$ ، اللذين يلتقيان في نقطة على المحور $y$. إذا كان: $h'(x)=2x-4$ ، فإنّ $h(-2)$ تساوي:",
  [O('15', 15), O('12', 12), O('-1', -1), O('-4', -4)],
  r"$h(x)=\displaystyle\int(2x-4)\,dx=x^2-4x+C$ ، ونقطة الالتقاء على المحور $y$: $h(0)=f(0)=3 \Rightarrow C=3$" "\n"
  r"$h(-2)=4+8+3=15$",
  truth=lambda: (ig(2*x-4, x)+(3-x).subs(x, 0)).subs(x, -2), figure=figure('f43q28', meet_fig43, 3.9, 3.1), tag='إيجاد الاقتران من مشتقته وتقاطع من الشكل'),
# [gap m3609-2b3] GAP ministry: the definite integral of f'' is a difference of two values of f' (f itself is given); m3609 Q2b3, m3665 Q1a1. Site before: the integral of f'' only by parts
# (f26q34). Options = the values of f in place of f' x the order of the difference
Q('f43q29', U5[1], 'easy',
  r"إذا كان: $f(x)=\dfrac{8}{x}$ ، فإنّ قيمة $\displaystyle\int_{1}^{2}f''(x)\,dx$ هي:",
  [O('6', 6), O('-6', -6), O('-4', -4), O('4', 4)],
  r"$\displaystyle\int_1^2f''(x)\,dx=\Big[f'(x)\Big]_1^2=f'(2)-f'(1)$ ، و $f'(x)=-\dfrac{8}{x^2}$" "\n"
  r"$f'(2)-f'(1)=-2-(-8)=6$",
  truth=lambda: ig(diff(8/x, x, 2), (x, 1, 2)), tag='التكامل المحدود للمشتقة الثانية'),
# [gap m5989-43] GAP ministry: one point with a HORIZONTAL tangent gives both conditions, f'(1) = 0 and f(1) = 4, and f'' is integrated twice; m5989 #43. Site before: f'(0) and f(0) given as numbers
# (n5q4). Options = f' (1) = 4, sign of the constant, the first constant forgotten; all four pass through the point
Q('f43q30', U5[1], 'hard',
  r"إذا كان لمنحنى الاقتران $f$ مماس أفقي عند النقطة $(1,\,4)$ ، وكان: $f''(x)=6x+4$ ، فإنّ قاعدة الاقتران $f$ هي:",
  [O('f(x)=x^{3}+2x^{2}-7x+8', x**3+2*x**2-7*x+8, 'eq'), O('f(x)=x^{3}+2x^{2}-3x+4', x**3+2*x**2-3*x+4, 'eq'), O('f(x)=x^{3}+2x^{2}+7x-6', x**3+2*x**2+7*x-6, 'eq'), O('f(x)=x^{3}+2x^{2}+1', x**3+2*x**2+1, 'eq')],
  r"$f'(x)=3x^2+4x+C_1$ ، والمماس أفقي: $f'(1)=0 \Rightarrow C_1=-7$" "\n"
  r"$f(x)=x^3+2x^2-7x+C_2$ ، و $f(1)=4 \Rightarrow -4+C_2=4 \Rightarrow C_2=8$",
  truth=lambda: (lambda g_: (lambda h_: h_+4-h_.subs(x, 1))(ig(g_-g_.subs(x, 1), x)))(ig(6*x+4, x)), tag='إيجاد الاقتران من مشتقته الثانية ومماس أفقي'),
# [gap N8] NEW FORM: an ANTIDERIVATIVE M of f is given with an unknown constant: the definite integral is M(2) - M(1), with no differentiation and no integration; skills S2
# pp. 8-25 (antiderivative, definite integral). Site before: M under an integral (f41q27), two antiderivatives (f41q28), f from its integral (f1q30, u5e16q4). Options = the
# sign of a/2 - a x the limits reversed
Q('f43q31', U5[1], 'medium',
  F(r"إذا كان: $M(x)=«0»$ ، حيث $x>0$ و $a$ ثابت، اقترانًا أصليًّا للاقتران $f(x)$ ، وكان: $\displaystyle\int_{1}^{2}f(x)\,dx=5$ ، فإنّ قيمة الثابت $a$ هي:", (r'x^{3}+\frac{a}{x}', x**3+am43/x, {'a': am43})),
  [O('4', 4), O('-4', -4), O('24', 24), O('-24', -24)],
  r"$M'(x)=f(x)$ ، إذن $\displaystyle\int_1^2f(x)\,dx=M(2)-M(1)=\left(8+\dfrac a2\right)-(1+a)=7-\dfrac a2$" "\n"
  r"$7-\dfrac a2=5 \Rightarrow a=4$",
  truth=lambda: solve((x**3+am43/x).subs(x, 2)-(x**3+am43/x).subs(x, 1)-5, am43)[0], tag='التكامل المحدود من اقتران أصلي فيه ثابت'),
# ---------------- lesson 2
# [gap u5-l2-b] GAP book: the leftover factor is SQUARED: x^2 = (u - 1)^2 is expanded into three terms; S2 p. 42 ex 2, p. 104 test 26. Site before: a linear leftover (f36q31, f25q31). Options = x written
# u + 1 x the middle term -u for -2u
Q('f43q32', U5[2], 'hard',
  F(r"قيمة: $\displaystyle\int_{-1}^{0}«0»\,dx$ هي:", (r'x^{2}\sqrt{x+1}', x**2*sqrt(x+1))),
  [O(r'\frac{16}{105}', R(16, 105)), O(r'\frac{184}{105}', R(184, 105)), O(r'\frac{58}{105}', R(58, 105)), O(r'\frac{142}{105}', R(142, 105))],
  r"$u=x+1$ ، $x=u-1$ ، والحدود من $0$ إلى $1$: $\displaystyle\int_0^1(u-1)^2u^{\frac12}\,du=\int_0^1\left(u^{\frac52}-2u^{\frac32}+u^{\frac12}\right)du$" "\n"
  r"$\frac27-\frac45+\frac23=\frac{30-84+70}{105}=\frac{16}{105}$",
  truth=lambda: ig(expand((x-1)**2*sqrt(x)), (x, 0, 1)), tag='التكامل بالتعويض: عامل متبقٍّ تربيعي'),
# [gap u5-l2-e] GAP book: u = 1 - x EXCHANGES the two factors and reverses the limits, and the minus of du absorbs the reversal; S2 p. 44 ex 44. Site before: an equal integral after a
# substitution that only shifts or rescales (f12q32, f28q32), or its value (f25q31, f15q32); the exchange of the factors is new. Options = the minus kept x (x written 1 + u)
IndexQ('f43q33', U5[2], 'medium',
  r"أيُّ التكاملات الآتية يساوي $\displaystyle\int_{0}^{1}x^{7}(1-x)^{2}\,dx$ ؟",
  [T(r'$\displaystyle\int_{0}^{1}x^{2}(1-x)^{7}\,dx$', x**2*(1-x)**7), T(r'$-\displaystyle\int_{0}^{1}x^{2}(1-x)^{7}\,dx$', -x**2*(1-x)**7),
   T(r'$\displaystyle\int_{0}^{1}x^{2}(1+x)^{7}\,dx$', x**2*(1+x)**7), T(r'$-\displaystyle\int_{0}^{1}x^{2}(1+x)^{7}\,dx$', -x**2*(1+x)**7)],
  r"$u=1-x$ ، $dx=-du$ ، $x=1-u$ ، والحدود: $x=0 \Rightarrow u=1$ ، $x=1 \Rightarrow u=0$" "\n"
  r"$\displaystyle\int_1^0(1-u)^7u^2(-du)=\int_0^1u^2(1-u)^7\,du$ ، واسم المتغيّر لا يغيّر القيمة",
  truth=lambda vals: only(vals, lambda f_: ig(expand(f_), (x, 0, 1)) == ig(expand(x**7*(1-x)**2), (x, 0, 1))), tag='التكامل بالتعويض: تكامل مساوٍ بحدود معكوسة'),
# [gap u5-l2-g] GAP book: a sum over ONE trigonometric factor: split first; one part is a special integral, the other a substitution; S2 p. 42 ex 15. Site before: each part alone (f23q32, f29q32).
# Options = sign of the integral of csc^2 x sign of the derivative of cos
Q('f43q34', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\csc^{3}x+e^{\cos x}}{\csc x}', (csc(x)**3+exp(cos(x)))/csc(x))),
  [A(r'-\cot x-e^{\cos x}+C', -cot(x)-exp(cos(x))), A(r'\cot x-e^{\cos x}+C', cot(x)-exp(cos(x))), A(r'-\cot x+e^{\cos x}+C', -cot(x)+exp(cos(x))), A(r'\cot x+e^{\cos x}+C', cot(x)+exp(cos(x)))],
  r"$\dfrac{\csc^3x+e^{\cos x}}{\csc x}=\csc^2x+e^{\cos x}\sin x$" "\n"
  r"$\displaystyle\int\csc^2x\,dx=-\cot x$ ، و $\displaystyle\int e^{\cos x}\sin x\,dx=-e^{\cos x}$ لأنّ $(\cos x)'=-\sin x$",
  truth=(csc(x)**3+exp(cos(x)))/csc(x), tag='التكامل بالتعويض بعد توزيع المقام'),
# [gap u5-l2-h] GAP book: a definite integral is not allowed when a ZERO of the denominator lies inside the interval; S2 p. 41 box. Site before: never asked. Options = the zero outside the interval, no
# real zero, a zero of the numerator only
IndexQ('f43q35', U5[2], 'easy',
  r"أيُّ التكاملات المحدودة الآتية لا يُمكِن إيجاد قيمته؛ لاحتواء فترة التكامل على صفر من أصفار المقام؟",
  [T(r'$\displaystyle\int_{0}^{3}\frac{x}{x^{2}-4}\,dx$', Tuple(x**2-4, 0, 3)), T(r'$\displaystyle\int_{3}^{5}\frac{x}{x^{2}-4}\,dx$', Tuple(x**2-4, 3, 5)),
   T(r'$\displaystyle\int_{0}^{3}\frac{x}{x^{2}+4}\,dx$', Tuple(x**2+4, 0, 3)), T(r'$\displaystyle\int_{-1}^{1}\frac{x}{x^{2}-4}\,dx$', Tuple(x**2-4, -1, 1))],
  r"أصفار المقام $x^2-4$ هي $x=\pm2$ ، والعدد $2$ يقع في الفترة $[0,\,3]$" "\n"
  r"الفترتان $[3,\,5]$ و $[-1,\,1]$ لا تحويان $\pm2$ ، والمقام $x^2+4$ ليس له أصفار حقيقية",
  truth=lambda vals: only(vals, lambda q_: bool(solveset(q_[0], x, Interval(q_[1], q_[2])))), tag='التكامل المحدود: متى لا يمكن إيجاده'),
# [gap o22] GAP ministry: sqrt(cos x - cos^3 x) = sqrt(cos x) |sin x|: the absolute value splits the interval; essay 2023 (old curriculum). Site before: sqrt(1 - cos) type or a root with an odd power
# (f32q32), without an absolute value. Options = one half only, the absolute value forgotten, 3/2 in place of 2/3
IndexQ('f43q36', U5[2], 'hard',
  F(r"قيمة: $\displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}«0»\,dx$ هي:", (r'\sqrt{\cos x-\cos^{3}x}', sqrt(cos(x)-cos(x)**3))),
  [O(r'\frac{4}{3}', R(4, 3)), O(r'\frac{2}{3}', R(2, 3)), O('0', 0), O('3', 3)],
  r"$\sqrt{\cos x(1-\cos^2x)}=\sqrt{\cos x}\,|\sin x|$ ، و $\sin x$ سالب في $\left[-\frac{\pi}{2},\,0\right]$ وموجب في $\left[0,\,\frac{\pi}{2}\right]$ ، والجزءان متساويان" "\n"
  r"$2\displaystyle\int_0^{\frac{\pi}{2}}\sqrt{\cos x}\,\sin x\,dx=2\Big[-\frac23(\cos x)^{\frac32}\Big]_0^{\frac{\pi}{2}}=\frac43$",
  truth=lambda vals: only(vals, lambda v_: abs(quad43(lambda q_: mpmath.sqrt(abs(mpmath.cos(q_)-mpmath.cos(q_)**3)), -mpmath.pi/2, mpmath.pi/2)-float(v_)) < 1e-6), tag='التكامل بالتعويض: جذر يعطي قيمة مطلقة'),
# [gap o30] GAP ministry: the slope must be REWRITTEN by an identity (1 - cos 2x = 2 sin^2 x) before it can be integrated by substitution, then the point; essay 2021. Site before: the slope ready to
# integrate. Options = sign of the integral of csc^2 x the 1/3 forgotten; all four pass through the point
IndexQ('f43q37', U5[2], 'hard',
  r"ميل المماس لمنحنى الاقتران $y$ عند أيّ نقطة عليه، حيث $0<x<\pi$ ، هو: $\dfrac{dy}{dx}=\dfrac{4\cos^{2}x}{(1-\cos 2x)^{2}}$. إذا كان المنحنى يمرّ بالنقطة $\left(\dfrac{\pi}{4},\,1\right)$ ، فإنّ قاعدة الاقتران $y$ هي:",
  [O(r'y=\frac{4}{3}-\frac{1}{3}\cot^{3}x', R(4, 3)-cot(x)**3/3, 'eq'), O(r'y=\frac{2}{3}+\frac{1}{3}\cot^{3}x', R(2, 3)+cot(x)**3/3, 'eq'), O(r'y=2-\cot^{3}x', 2-cot(x)**3, 'eq'), O(r'y=\cot^{3}x', cot(x)**3, 'eq')],
  r"$1-\cos2x=2\sin^2x \Rightarrow \dfrac{4\cos^2x}{4\sin^4x}=\cot^2x\csc^2x$ ، وبالتعويض $u=\cot x$: $y=-\dfrac13\cot^3x+C$" "\n"
  r"$1=-\dfrac13+C \Rightarrow C=\dfrac43$",
  truth=lambda vals: only(vals, lambda e_: e_.subs(x, P/4) == 1 and all(abs(N(diff(e_, x).subs(x, q_)-(4*cos(x)**2/(1-cos(2*x))**2).subs(x, q_))) < 1e-9 for q_ in (R(1, 2), 1, 2))), tag='إيجاد الاقتران من ميل يحتاج متطابقة وتعويضًا'),
# ---------------- lesson 3
# [gap u5-l3-g] GAP book: a root INSIDE a root over x: u is the whole outer root, x is written through u twice, and the improper fraction is divided before the partial fractions; S2 p. 57 ex 38. Site before:
# a nested root only as f'/f (n5q6), one root with partial fractions (f39q33). Options = the fraction of the logarithm inverted x the 4 of dx lost
IndexQ('f43q38', U5[3], 'hard',
  F(r"باستخدام التعويض: $u=«0»$ ، فإنّ قيمة: $\displaystyle\int_{49}^{256}«1»\,dx$ هي:", (r'\sqrt{9+\sqrt{x}}', sqrt(9+sqrt(x))), (r'\frac{\sqrt{9+\sqrt{x}}}{x}', sqrt(9+sqrt(x))/x)),
  [O(r'4+6\ln\left(\frac{7}{4}\right)', 4+6*log(R(7, 4))), O(r'4-6\ln\left(\frac{7}{4}\right)', 4-6*log(R(7, 4))), O(r'1+\frac{3}{2}\ln\left(\frac{7}{4}\right)', 1+3*log(R(7, 4))/2), O(r'1-\frac{3}{2}\ln\left(\frac{7}{4}\right)', 1-3*log(R(7, 4))/2)],
  r"$u^2=9+\sqrt x \Rightarrow x=(u^2-9)^2\ ,\ dx=4u(u^2-9)\,du$ ، والحدود من $4$ إلى $5$: $\displaystyle\int_4^5\frac{u}{(u^2-9)^2}\cdot4u(u^2-9)\,du=\int_4^5\frac{4u^2}{u^2-9}\,du$" "\n"
  r"$\dfrac{4u^2}{u^2-9}=4+\dfrac{6}{u-3}-\dfrac{6}{u+3}$ ، فالقيمة $\Big[4u+6\ln\dfrac{u-3}{u+3}\Big]_4^5=4+6\left(\ln\dfrac14-\ln\dfrac17\right)=4+6\ln\dfrac74$",
  truth=lambda vals: only(vals, lambda v_: abs(quad43(lambda q_: mpmath.sqrt(9+mpmath.sqrt(q_))/q_, 49, 256)-float(v_)) < 1e-9), tag='الكسور الجزئية بعد التعويض: جذر داخل جذر'),
# [gap u5-l3-d] GAP book: the area under a rational curve up to its OWN zero: numerator = 0 gives the limit, then partial fractions with negative brackets; S2 p. 56 ex 27-28. Site before: both limits
# printed (f35q33). Options = the values added in place of subtracted, the value at 0 taken as zero, one term only
IndexQ('f43q39', U5[3], 'hard',
  F(r"يُبيّن الشكل الآتي جزءًا من منحنى الاقتران: $f(x)=«0»$. مساحة المنطقة المُظلَّلة المحصورة بين منحنى الاقتران والمحورين الإحداثيين بالوحدات المربّعة هي:", (r'\frac{2x-4}{x^{2}-2x-3}', F43_41)),
  [O(r'\ln 3', log(3)), O(r'2\ln 3', 2*log(3)), O(r'\frac{3}{2}\ln 3', 3*log(3)/2), O(r'\frac{1}{2}\ln 3', log(3)/2)],
  r"$f(x)=0 \Rightarrow 2x-4=0 \Rightarrow x=2$ ، و $\dfrac{2x-4}{(x-3)(x+1)}=\dfrac{\frac12}{x-3}+\dfrac{\frac32}{x+1}$" "\n"
  r"$\Big[\frac12\ln|x-3|+\frac32\ln|x+1|\Big]_0^2=\left(0+\frac32\ln3\right)-\left(\frac12\ln3+0\right)=\ln3$",
  truth=lambda vals: only(vals, lambda v_: abs(quad43(lambdify(x, F43_41, 'mpmath'), 0, 2)-float(v_)) < 1e-9), figure=figure('f43q39', rational_fig43, 3.8, 3.0), tag='مساحة تحت منحنى نسبي حتى صفره'),
# ---------------- lesson 4
# [gap o21] GAP ministry: x times sin^2 x: the power is reduced first, then one part goes by parts; essay 2021. Site before: x sin x or x cos kx, no square. Options = the sign in the power
# reduction x the sign of the integral of sin 2x
Q('f43q40', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'4x\sin^{2}x', 4*x*sin(x)**2)),
  [A(r'x^{2}-x\sin 2x-\frac{1}{2}\cos 2x+C', x**2-x*sin(2*x)-cos(2*x)/2), A(r'x^{2}+x\sin 2x+\frac{1}{2}\cos 2x+C', x**2+x*sin(2*x)+cos(2*x)/2),
   A(r'x^{2}-x\sin 2x+\frac{1}{2}\cos 2x+C', x**2-x*sin(2*x)+cos(2*x)/2), A(r'x^{2}+x\sin 2x-\frac{1}{2}\cos 2x+C', x**2+x*sin(2*x)-cos(2*x)/2)],
  r"$4x\sin^2x=2x(1-\cos2x)=2x-2x\cos2x$" "\n"
  r"$\displaystyle\int2x\cos2x\,dx=x\sin2x-\int\sin2x\,dx=x\sin2x+\frac12\cos2x$ ، فالناتج: $x^2-x\sin2x-\frac12\cos2x+C$",
  truth=4*x*sin(x)**2, tag='التكامل بالأجزاء بعد تقليص القوة'),
# [gap m3665-1b2] GAP ministry: the logarithm of a QUADRATIC by parts: the remaining integral needs a division, then partial fractions; m3665 Q1b2, S2 p. 70 ex 31. Site before: ln of a linear
# expression (f35q34). Options = the last fraction inverted x sign of 2x
Q('f43q41', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ ، حيث $x>2$ ، هو:", (r'\ln(x^{2}-4)', log(x**2-4))),
  [A(r'x\ln(x^{2}-4)-2x+2\ln\left(\frac{x+2}{x-2}\right)+C', x*log(x**2-4)-2*x+2*log((x+2)/(x-2))), A(r'x\ln(x^{2}-4)-2x+2\ln\left(\frac{x-2}{x+2}\right)+C', x*log(x**2-4)-2*x+2*log((x-2)/(x+2))),
   A(r'x\ln(x^{2}-4)+2x+2\ln\left(\frac{x+2}{x-2}\right)+C', x*log(x**2-4)+2*x+2*log((x+2)/(x-2))), A(r'x\ln(x^{2}-4)+2x+2\ln\left(\frac{x-2}{x+2}\right)+C', x*log(x**2-4)+2*x+2*log((x-2)/(x+2)))],
  r"$\displaystyle\int\ln(x^2-4)\,dx=x\ln(x^2-4)-\int\frac{2x^2}{x^2-4}\,dx$ ، و $\dfrac{2x^2}{x^2-4}=2+\dfrac{8}{x^2-4}=2+\dfrac{2}{x-2}-\dfrac{2}{x+2}$" "\n"
  r"الناتج: $x\ln(x^2-4)-2x-2\ln(x-2)+2\ln(x+2)+C$",
  truth=log(x**2-4), tag='التكامل بالأجزاء ثم الكسور الجزئية: لوغاريتم'),
# [gap N9] NEW FORM: neither part can be integrated alone, but by parts on one of them the remaining integral CANCELS the other: e^x ln x is the product whose derivative is
# given; skills S2 pp. 58-71 (by parts). Site before: every by-parts integral is finished by itself. Options = the derivative of ln x kept instead, the bracket kept, the
# second integral ignored
Q('f43q42', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ ، حيث $x>0$ ، هو:", (r'e^{x}\left(\ln x+\frac{1}{x}\right)', exp(x)*(log(x)+1/x))),
  [A(r'e^{x}\ln x+C', exp(x)*log(x)), A(r'\frac{e^{x}}{x}+C', exp(x)/x), A(r'e^{x}\ln x+\frac{e^{x}}{x}+C', exp(x)*log(x)+exp(x)/x), A(r'e^{x}\ln x-\frac{e^{x}}{x}+C', exp(x)*log(x)-exp(x)/x)],
  r"$\displaystyle\int e^x\ln x\,dx=e^x\ln x-\int\dfrac{e^x}{x}\,dx$ (بالأجزاء: $u=\ln x\ ,\ dv=e^x\,dx$)" "\n"
  r"نجمع $\displaystyle\int\dfrac{e^x}{x}\,dx$ فيختصر التكاملان: الناتج $e^x\ln x+C$",
  truth=exp(x)*(log(x)+1/x), tag='التكامل بالأجزاء: تكاملان يختصر أحدهما الآخر'),
# ---------------- lesson 5
# [gap m3609-3a] GAP ministry: the area between a curve and |x|: the absolute value splits the region at 0 and gives the intersections; m3609 Q3a. Site before: |x| only in definite integrals (f1q27).
# Options = half of the region x y = x in place of |x|
Q('f43q43', U5[5], 'medium',
  r"مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=6-x^{2}$ و $g(x)=|x|$ بالوحدات المربّعة هي:",
  [O(r'\frac{44}{3}', R(44, 3)), O(r'\frac{22}{3}', R(22, 3)), O(r'\frac{56}{3}', R(56, 3)), O(r'\frac{28}{3}', R(28, 3))],
  r"عندما $x\ge0$: $6-x^2=x \Rightarrow x^2+x-6=0 \Rightarrow x=2$ ، وبالتماثل حول المحور $y$ التقاطع الآخر $x=-2$" "\n"
  r"$A=2\displaystyle\int_0^2(6-x^2-x)\,dx=2\left(12-\frac83-2\right)=\frac{44}{3}$",
  truth=lambda: ig(6-x**2-x, (x, 0, 2))+ig(6-x**2+x, (x, -2, 0)), tag='المساحة بين منحنى واقتران القيمة المطلقة'),
# ---------------- lesson 6
# [gap ES-5.6-b] GAP ministry: four terms grouped with e^-y, and the y side becomes f'/f only after multiplying by e^y; essay 2023 supplementary Q3b. Site before: grouping with y + 1 only (f2q37, f27q37).
# Options = 1/(1 - e^-y) taken as f'/f x the sign inside the bracket of x
IndexQ('f43q44', U5[6], 'hard',
  r"الحلّ العامّ للمعادلة التفاضلية: $\dfrac{dy}{dx}=2x+1-2x\,e^{-y}-e^{-y}$ هو:",
  [O(r'\ln|e^{y}-1|=x^{2}+x+C', log(exp(y)-1)-x**2-x-Cc, 'rel'), O(r'\ln|1-e^{-y}|=x^{2}+x+C', log(1-exp(-y))-x**2-x-Cc, 'rel'),
   O(r'\ln|e^{y}-1|=x^{2}-x+C', log(exp(y)-1)-x**2+x-Cc, 'rel'), O(r'\ln|1-e^{-y}|=x^{2}-x+C', log(1-exp(-y))-x**2+x-Cc, 'rel')],
  r"$\dfrac{dy}{dx}=(2x+1)-e^{-y}(2x+1)=(2x+1)(1-e^{-y}) \Rightarrow \dfrac{dy}{1-e^{-y}}=(2x+1)\,dx$" "\n"
  r"بضرب البسط والمقام في $e^y$: $\displaystyle\int\frac{e^y}{e^y-1}\,dy=\int(2x+1)\,dx \Rightarrow \ln|e^y-1|=x^2+x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, (2*x+1)*(1-exp(-y)))), tag='المعادلات التفاضلية: تجميع مع مقدار أسي'),
# [gap o26] GAP ministry: a factor cancels between the two sides, then the variables are separated and the x side is divided term by term; essay 2022s. Site before: the variables separate at once.
# Options = the wrong factor cancelled (x + 3 left) x the exponent moved with its sign
IndexQ('f43q45', U5[6], 'hard',
  r"الحلّ العامّ للمعادلة التفاضلية: $(x^{2}+3x)\dfrac{dy}{dx}=e^{-3y}(x^{2}-9)$ ، حيث $x>0$ ، هو:",
  [O(r'e^{3y}=3x-9\ln x+C', exp(3*y)-3*x+9*log(x)-Cc, 'rel'), O(r'e^{3y}=3x+9\ln x+C', exp(3*y)-3*x-9*log(x)-Cc, 'rel'),
   O(r'e^{-3y}=-3x+9\ln x+C', exp(-3*y)+3*x-9*log(x)-Cc, 'rel'), O(r'e^{-3y}=-3x-9\ln x+C', exp(-3*y)+3*x+9*log(x)-Cc, 'rel')],
  r"$\dfrac{dy}{dx}=e^{-3y}\cdot\dfrac{(x-3)(x+3)}{x(x+3)}=e^{-3y}\cdot\dfrac{x-3}{x} \Rightarrow e^{3y}\,dy=\left(1-\dfrac3x\right)dx$" "\n"
  r"$\dfrac13e^{3y}=x-3\ln x+C_1 \Rightarrow e^{3y}=3x-9\ln x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, exp(-3*y)*(x-3)/x)), tag='المعادلات التفاضلية: اختصار عامل ثم الفصل'),
]
