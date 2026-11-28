"""Unit-5 exams 14-17 (imported by u5.py). Every item names its model in the comment above it: 2026 = the 2008-generation
paper (items 26-37); 2026r = 2026 repeaters paper 2; 2023-2025 = paper 2 (s = supplementary); old = an old-curriculum paper;
E = expected (a 2008-book skill or a ministry essay part the multiple-choice items have not asked yet), written with a ministry
template and no harder than the ministry items of its lesson."""
from qb import *
from u5_helpers import *
from u5_exams_5_10 import num, ode_t_ok, shaded
import numpy as np

L = {i: f'u5-l{i}' for i in range(1, 7)}
wp = Symbol('w', positive=True)
kp = Symbol('k', positive=True)


def bare_area(curves, fills, xlim, ylim, labels=()):
    """area between curves drawn as the ministry draws it: no numbers on the axes except 0 at the origin (the limits
    come from the formulas). curves = [(f, colour)], fills = [(top, bottom, a, b)], labels = [(x, y, text, colour)]"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, ticks=False)
        xs = np.linspace(xlim[0], xlim[1], 800)
        for f_, col in curves:
            ys = lambdify(x, f_, 'numpy')(xs) + 0*xs
            ys = np.where((ys > ylim[1] + 2) | (ys < ylim[0] - 2), np.nan, ys)
            ax.plot(xs, ys, color=col, lw=1.8)
        for top, bot, a_, b_ in fills:
            xr = np.linspace(float(a_), float(b_), 400)
            ax.fill_between(xr, lambdify(x, top, 'numpy')(xr) + 0*xr, lambdify(x, bot, 'numpy')(xr) + 0*xr,
                            color='#9cc3ef', alpha=0.85, lw=0)
        for tx_, ty_, s_, col in labels:
            ax.text(tx_, ty_, s_, color=col, fontsize=11)
        ax.text(-0.02*(xlim[1] - xlim[0]), -0.025*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)
    return draw


def vol_fig(f_, lo, hi, xend, xlim, ylim, line_label, f_label):
    """2026 #36 style: a curve leaving the x-axis at x = lo (not labelled), the full line x = hi with its label, the
    region between them shaded; only 0, the line and f(x) are labelled"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, ticks=False)
        ff = lambdify(x, f_, 'numpy')
        xs = np.linspace(float(lo), xend, 300)
        ys = np.real(ff(xs + 0j))
        ax.plot(xs, ys, color='#1f5fbf', lw=1.8)
        ax.annotate('', xy=(xs[-1], ys[-1]), xytext=(xs[-12], ys[-12]),
                    arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.6))
        xr = np.linspace(float(lo), float(hi), 200)
        ax.fill_between(xr, np.real(ff(xr + 0j)), 0*xr, color='#9cc3ef', alpha=0.85, lw=0)
        h_ = float(hi)
        ax.annotate('', xy=(h_, ylim[1] - 0.1*(ylim[1] - ylim[0])), xytext=(h_, ylim[0] + 0.03*(ylim[1] - ylim[0])),
                    arrowprops=dict(arrowstyle='<->', color='#444', lw=1))
        ax.text(h_, ylim[1] - 0.07*(ylim[1] - ylim[0]), line_label, fontsize=11, ha='center', color='#444')
        ax.text(*f_label, r'$f(x)$', color='#1f5fbf', fontsize=11)
        ax.text(-0.02*(xlim[1] - xlim[0]), -0.025*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)
    return draw


def pw_graph(pts, xlim, ylim, xt, yt, label):
    """graph of a piecewise-linear f on a grid (old-curriculum style), axes x and y"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=True)
        ax.set_xticks(xt); ax.set_yticks(yt)
        tx_, vy_ = zip(*pts)
        ax.plot(tx_, vy_, color='#1f5fbf', lw=2)
        ax.text(*label, r'$f(x)$', color='#1f5fbf', fontsize=11)
    return draw


# ============================================================== Exam 14
vt14 = [(0, 0), (1, 4), (3, 0), (5, -2), (6, -2)]
E14 = [
# [i2] 2026r #2: (sec^2 x + tan^2 x)/(sec^2 x - tan^2 x), the denominator equal to 1; here 2tan^2 x + sec^2 x over
# sec^2 x - tan^2 x = 3sec^2 x - 2; options = tan vs sec (the antiderivative of sec^2) x sign of the x term
Q('u5e14q1', L[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2\tan^{2}x+\sec^{2}x}{\sec^{2}x-\tan^{2}x}', (2*tan(x)**2+sec(x)**2)/(sec(x)**2-tan(x)**2))),
  [A(r'3\tan x-2x+C', 3*tan(x)-2*x), A(r'3\sec x-2x+C', 3*sec(x)-2*x),
   A(r'3\tan x+2x+C', 3*tan(x)+2*x), A(r'3\sec x+2x+C', 3*sec(x)+2*x)],
  r"المقام $\sec^2x-\tan^2x=1$ ، والبسط $2(\sec^2x-1)+\sec^2x=3\sec^2x-2$ ، إذن $\displaystyle\int(3\sec^2x-2)\,dx=3\tan x-2x+C$",
  truth=(2*tan(x)**2+sec(x)**2)/(sec(x)**2-tan(x)**2)),
# [b5] 2023s #4: (2 - 3x)^2 for x < 1 and 3x^2 - 2x for x >= 1 on [0, 3]; here the polynomial piece first and the power
# (5 - 2x)^3 second, on [-1, 2]; options = first piece only, second piece only, the chain-factor sign slip in the power
# piece (dividing by +2 gives -10)
Q('u5e14q2', L[1], 'medium',
  r"إذا كان: $f(x)=\begin{cases}3x^{2}+2x, & x<1\\ (5-2x)^{3}, & x\ge1\end{cases}$ ، فإنّ قيمة $\displaystyle\int_{-1}^{2}f(x)\,dx$ تساوي:",
  [O('12', 12), O('2', 2), O('10', 10), O('-8', -8)],
  r"$\displaystyle\int_{-1}^1(3x^2+2x)dx=\big[x^3+x^2\big]_{-1}^1=2-0=2$ ، و $\displaystyle\int_1^2(5-2x)^3dx=\left[\frac{(5-2x)^4}{-8}\right]_1^2=\frac{1-81}{-8}=10$" "\n"
  r"المجموع $2+10=12$",
  truth=ig(3*x**2+2*x, (x, -1, 1))+ig((5-2*x)**3, (x, 1, 2))),
# [c3] 2023s #5: f'(x) = e^x + e^(-x) through (0, -1) -> f; here 2e^x + 3e^(-x) through (0, 2); options = sign of the
# e^(-x) term (integrated as +3e^(-x)) x sign of the constant (e^0 = 1; each row with the constant its own working gives)
IndexQ('u5e14q3', L[1], 'easy',
  F(r"إذا كان: $f'(x)=«0»$ يُمثّل ميل المماس لمنحنى الاقتران $f$ ، وكان منحنى الاقتران يمرّ بالنقطة $(0,\,2)$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'2e^{x}+3e^{-x}', 2*exp(x)+3*exp(-x))),
  [O(r'f(x)=2e^{x}-3e^{-x}+3', 2*exp(x)-3*exp(-x)+3, 'eq'), O(r'f(x)=2e^{x}-3e^{-x}-3', 2*exp(x)-3*exp(-x)-3, 'eq'),
   O(r'f(x)=2e^{x}+3e^{-x}-3', 2*exp(x)+3*exp(-x)-3, 'eq'), O(r'f(x)=2e^{x}+3e^{-x}+3', 2*exp(x)+3*exp(-x)+3, 'eq')],
  r"$f(x)=\displaystyle\int(2e^x+3e^{-x})dx=2e^x-3e^{-x}+C$ ، و $f(0)=2-3+C=2 \Rightarrow C=3$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, 2*exp(x)+3*exp(-x), 0, 2))),
# [v1] 2023 #12: v-t graph and the start x = 3 -> the final position; here a new shape (a sharp rise to 4 m/s, a fall
# through the axis at t = 3, then backward motion at 2 m/s) with the start x = 4; options = displacement or distance x
# start added or not
Q('u5e14q4', L[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة المتجهة – الزمن لجُسيم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,6]$. إذا بدأ الجُسيم حركته من $x=4$ عندما $t=0$ ، فإنّ الموقع النهائي للجُسيم هو:",
  [O('6', 6, units='m'), O('14', 14, units='m'), O('2', 2, units='m'), O('10', 10, units='m')],
  r"المساحة فوق محور $t$: مثلث $\frac12(3)(4)=6$ ، وتحته: $\frac12(2)(2)+1(2)=4$" "\n"
  r"الإزاحة $6-4=2$ ، والموقع النهائي $4+2=6\ \text{m}$",
  truth=4+pw_integral(vt14, 0, 6), figure=figure('u5e14q4', vt_graph(vt14, 6, -2, 4), 4.0, 3.0)),
# [o1] E (old curriculum: 2023o #5, 2022 #7, 2021s #9), template 2023s #11: properties of the definite integral from
# given values; here the integral of f on [0, 2] and on [5, 2] (reversed) -> the integral of 2f - 1 on [0, 5];
# options = the reversed limit flipped or not x the constant -1 integrated over the length 5 or taken as -1
Q('u5e14q5', L[1], 'medium',
  r"إذا كان: $\displaystyle\int_{0}^{2}f(x)\,dx=6$ ، $\displaystyle\int_{5}^{2}f(x)\,dx=2$ ، فإنّ قيمة $\displaystyle\int_{0}^{5}\big(2f(x)-1\big)\,dx$ هي:",
  [O('3', 3), O('11', 11), O('7', 7), O('15', 15)],
  r"$\displaystyle\int_2^5f(x)\,dx=-\int_5^2f(x)\,dx=-2$ ، إذن $\displaystyle\int_0^5f(x)\,dx=6+(-2)=4$" "\n"
  r"$\displaystyle\int_0^5\big(2f(x)-1\big)dx=2(4)-\int_0^5 1\,dx=8-5=3$",
  truth=ig(2*3-1, (x, 0, 2))+ig(2*R(-2, 3)-1, (x, 2, 5))),
# [l3] 2024s #3: 3x/(1 - 2x^2) -> -(3/4) ln|1 - 2x^2|; here 5x/(2 - 3x^2); options = sign of du = -6x dx x divided by 6
# or by 3 (the coefficient of x^2 only)
Q('u5e14q6', L[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{5x}{2-3x^{2}}', 5*x/(2-3*x**2))),
  [A(r'-\frac{5}{6}\ln|2-3x^{2}|+C', -R(5, 6)*log(2-3*x**2)), A(r'\frac{5}{6}\ln|2-3x^{2}|+C', R(5, 6)*log(2-3*x**2)),
   A(r'-\frac{5}{3}\ln|2-3x^{2}|+C', -R(5, 3)*log(2-3*x**2)), A(r'\frac{5}{3}\ln|2-3x^{2}|+C', R(5, 3)*log(2-3*x**2))],
  r"$u=2-3x^2 \Rightarrow du=-6x\,dx \Rightarrow 5x\,dx=-\frac56\,du$" "\n"
  r"$\displaystyle\int\frac{5x}{2-3x^2}dx=-\frac56\int\frac{du}{u}=-\frac56\ln|2-3x^2|+C$",
  truth=5*x/(2-3*x**2)),
# [o5] E (old curriculum: 2023o #14), template 2023s #11: x f'(x^2 - 1) on [1, 2] from f(0), f(3); here x f'(x^2 + 1)
# on [1, 2] from f(1), f(2), f(5) (u runs from 2 to 5); options = the 1/2 of du = 2x dx kept or lost x f at the new
# limits 2, 5 or at the original limits 1, 2
Q('u5e14q7', L[2], 'medium',
  r"إذا كان: $f(1)=4$ ، $f(2)=6$ ، $f(5)=16$ ، فإنّ قيمة $\displaystyle\int_{1}^{2}x\,f'(x^{2}+1)\,dx$ هي:",
  [O('5', 5), O('10', 10), O('1', 1), O('2', 2)],
  r"$u=x^2+1 \Rightarrow du=2x\,dx$ ، والحدود: $x=1\to u=2$ ، $x=2\to u=5$" "\n"
  r"$\displaystyle\int_1^2xf'(x^2+1)dx=\frac12\int_2^5f'(u)\,du=\frac12\big(f(5)-f(2)\big)=\frac12(16-6)=5$",
  truth=(lambda f_: ig(x*diff(f_, u).subs(u, x**2+1), (x, 1, 2)))(u**2/3+u+R(8, 3))),
# [f5] E (expected; 2025s essay Q2a-1: u = e^x, then an improper fraction and two linear factors), template 2026r #7:
# here u = e^x then 3/((u - 2)(u + 1)) only; options = the constants of the two factors swapped, (u - 1)(u + 2), x sign
# (which log is positive)
Q('u5e14q8', L[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3e^{x}}{e^{2x}-e^{x}-2}', 3*exp(x)/(exp(2*x)-exp(x)-2))),
  [A(r'\ln|e^{x}-2|-\ln(e^{x}+1)+C', log(exp(x)-2)-log(exp(x)+1)), A(r'\ln(e^{x}+1)-\ln|e^{x}-2|+C', log(exp(x)+1)-log(exp(x)-2)),
   A(r'\ln|e^{x}-1|-\ln(e^{x}+2)+C', log(exp(x)-1)-log(exp(x)+2)), A(r'\ln(e^{x}+2)-\ln|e^{x}-1|+C', log(exp(x)+2)-log(exp(x)-1))],
  r"$u=e^x \Rightarrow du=e^xdx$: $\displaystyle\int\frac{3\,du}{u^2-u-2}=\int\frac{3\,du}{(u-2)(u+1)}$" "\n"
  r"$\dfrac{3}{(u-2)(u+1)}=\dfrac{1}{u-2}-\dfrac{1}{u+1}$ ، إذن الناتج $\ln|e^x-2|-\ln(e^x+1)+C$",
  truth=3*exp(x)/(exp(2*x)-exp(x)-2)),
# [h8] E (expected; 2024s essay Q2a-2: e^(3x) cos 5x by parts twice), template 2023 #9: here e^(3x) sin x; options = the
# denominator a^2 + b^2 = 10 vs a^2 - b^2 = 8 (the sign slip when I is moved to the left) x sign of the cos x term
Q('u5e14q9', L[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'e^{3x}\sin x', exp(3*x)*sin(x))),
  [A(r'\frac{e^{3x}}{10}(3\sin x-\cos x)+C', exp(3*x)*(3*sin(x)-cos(x))/10), A(r'\frac{e^{3x}}{10}(3\sin x+\cos x)+C', exp(3*x)*(3*sin(x)+cos(x))/10),
   A(r'\frac{e^{3x}}{8}(3\sin x-\cos x)+C', exp(3*x)*(3*sin(x)-cos(x))/8), A(r'\frac{e^{3x}}{8}(3\sin x+\cos x)+C', exp(3*x)*(3*sin(x)+cos(x))/8)],
  r"بالأجزاء مرتين ($u$ هو الاقتران المثلثي في المرتين): $I=\frac13e^{3x}\sin x-\frac19e^{3x}\cos x-\frac19I$" "\n"
  r"$\frac{10}{9}I=\frac{e^{3x}}{9}(3\sin x-\cos x) \Rightarrow I=\frac{e^{3x}}{10}(3\sin x-\cos x)+C$",
  truth=exp(3*x)*sin(x)),
# [a2] 2024s #8: the area under k/(x + 3) on [0, 9] equals ln 16 -> k (the rule printed on the figure only); second use:
# k/(x + 9) on [0, 18] and ln 81 -> k = 4 (ln 27 - ln 9 = ln 3); options = k and its reciprocal x the lower limit k ln 9
# subtracted or forgotten (k ln 27 = ln 81 gives 4/3)
Q('u5e14q10', L[5], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كانت مساحة المنطقة المُظلَّلة تساوي $«0»$ وحدة مربعة، فإنّ قيمة الثابت $k$ هي:", (r'\ln 81', log(81))),
  [O('4', 4), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{4}{3}', R(4, 3)), O(r'\frac{3}{4}', R(3, 4))],
  r"$\displaystyle\int_0^{18}\frac{k}{x+9}dx=k\big[\ln(x+9)\big]_0^{18}=k(\ln27-\ln9)=k\ln3$" "\n"
  r"$k\ln3=\ln81=4\ln3 \Rightarrow k=4$",
  truth=lambda: solve(ig(k/(x+9), (x, 0, 18)) - log(81), k)[0],
  figure=figure('u5e14q10', shaded(4/(x+9), 0, 18, (-2.2, 21.5), (-0.07, 0.6), {0: '$0$', 18: '$18$'}, (6.0, 0.36, r'$f(x)=\frac{k}{x+9}$')), 3.8, 2.8)),
# [a7] E (expected; essays 2023 Q2b: x^3 - 3x and y = x with two shaded loops; 2024 Q2b), template 2025 #3: figure
# without numbers; here x^3 - 5x and 4x (meeting at x = -3, 0, 3); options = curves in the wrong order (-81/2), a wrong
# intersection (the zeros +-sqrt 5 of f, where it crosses the x-axis, taken as the limits: 65/2), one loop only (81/4)
Q('u5e14q11', L[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'x^{3}-5x', x**3-5*x), (r'4x', 4*x)),
  [O(r'\frac{81}{2}', R(81, 2)), O(r'\frac{65}{2}', R(65, 2)), O(r'\frac{81}{4}', R(81, 4)), O(r'-\frac{81}{2}', -R(81, 2))],
  r"التقاطع: $x^3-5x=4x \Rightarrow x^3-9x=0 \Rightarrow x(x-3)(x+3)=0 \Rightarrow x=-3,\ 0,\ 3$" "\n"
  r"$\displaystyle A=\int_{-3}^{0}(x^3-9x)\,dx+\int_0^3(9x-x^3)\,dx=\frac{81}{4}+\frac{81}{4}=\frac{81}{2}$",
  truth=num(Integral(Abs((x**3-5*x)-4*x), (x, -3, 3))),
  figure=figure('u5e14q11', bare_area([(x**3-5*x, '#1f5fbf'), (4*x, '#d04a1a')], [(x**3-5*x, 4*x, -3, 3)], (-4.1, 4.1), (-17, 17),
                                      [(-2.6, 5.4, r'$f(x)$', '#1f5fbf'), (3.25, 9.0, r'$g(x)$', '#d04a1a')]), 3.6, 3.3)),
# [e4] 2026r #12: dy/dx = y + 2xy through (1, 1) -> ln|y| = x + x^2 - 2; here dy/dx = 4xy - y = y(4x - 1) through
# (-1, 1); options = sign of the x^2 term x sign of the constant
IndexQ('u5e14q12', L[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(-1,\,1)$ هو:", (r'4xy-y', 4*x*y-y)),
  [O(r'\ln|y|=2x^{2}-x-3', log(y)-(2*x**2-x-3), 'rel'), O(r'\ln|y|=2x^{2}-x+3', log(y)-(2*x**2-x+3), 'rel'),
   O(r'\ln|y|=-2x^{2}-x+3', log(y)-(-2*x**2-x+3), 'rel'), O(r'\ln|y|=-2x^{2}-x-3', log(y)-(-2*x**2-x-3), 'rel')],
  r"$\dfrac{dy}{dx}=y(4x-1) \Rightarrow \displaystyle\int\frac{dy}{y}=\int(4x-1)\,dx \Rightarrow \ln|y|=2x^2-x+C$" "\n"
  r"عند $(-1,1)$: $0=2+1+C \Rightarrow C=-3$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, 4*x*y-y, -1, 1))),
]

# ============================================================== Exam 15
vt15 = [(0, 3), (1, 3), (2, 1), (4, 1), (8, -1)]
E15 = [
# [t1] 2026 #26: the integral of cot(x/2); second use: cot(kx) with an integer k, here cot 2x; options = ln|sin| vs
# -ln|cos| (tan's antiderivative) x 1/2 (divided by the chain factor 2) vs 2 (multiplied)
Q('u5e15q1', L[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cot 2x', cot(2*x))),
  [A(r'\frac{1}{2}\ln|\sin 2x|+C', log(sin(2*x))/2), A(r'-\frac{1}{2}\ln|\cos 2x|+C', -log(cos(2*x))/2),
   A(r'2\ln|\sin 2x|+C', 2*log(sin(2*x))), A(r'-2\ln|\cos 2x|+C', -2*log(cos(2*x)))],
  r"$\displaystyle\int\cot2x\,dx=\int\frac{\cos2x}{\sin2x}dx=\frac12\ln|\sin2x|+C$ (نقسم على معامل $x$ وهو $2$)",
  truth=cot(2*x)),
# [x6] 2025 #5: (e/2)^(2 - x) on [0, 2], ln(e/2) = 1 - ln 2; here (e/3)^(1 - x) on [0, 1], ln(e/3) = 1 - ln 3; options =
# right, the sign (chain factor -1 of 1 - x dropped), the lower-limit value e/3 added instead of subtracted, both
Q('u5e15q2', L[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'\left(\frac{e}{3}\right)^{1-x}', (E/3)**(1-x))),
  [O(r'\frac{3-e}{3\ln 3-3}', (3-E)/(3*log(3)-3)), O(r'\frac{e-3}{3\ln 3-3}', (E-3)/(3*log(3)-3)),
   O(r'\frac{3+e}{3\ln 3-3}', (3+E)/(3*log(3)-3)), O(r'\frac{3+e}{3-3\ln 3}', (3+E)/(3-3*log(3)))],
  r"$\ln\frac e3=1-\ln3$ ، و $\displaystyle\int\left(\frac e3\right)^{1-x}dx=-\frac{(e/3)^{1-x}}{1-\ln3}$" "\n"
  r"$\left[-\dfrac{(e/3)^{1-x}}{1-\ln3}\right]_0^1=\dfrac{\frac e3-1}{1-\ln3}=\dfrac{e-3}{3-3\ln3}=\dfrac{3-e}{3\ln3-3}$",
  truth=ig((E/3)**(1-x), (x, 0, 1))),
# [g1] 2026r #4: 6/(2x + 2) on [0, 1] -> 3 ln 2 (with ln(2x + 2) the lower limit gives ln 2, not 0); here 12/(3x + 3) on
# [0, 3] -> 4 ln 4; options = k ln m: the lower limit 4 ln 3 forgotten (4 ln 12), ln 12 - ln 3 taken as ln 9, the chain
# factor 3 multiplied (36 ln 4)
Q('u5e15q3', L[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{0}^{3}«0»\,dx$ هي:", (r'\frac{12}{3x+3}', 12/(3*x+3))),
  [O(r'4\ln 4', 4*log(4)), O(r'4\ln 12', 4*log(12)), O(r'4\ln 9', 4*log(9)), O(r'36\ln 4', 36*log(4))],
  r"$\displaystyle\int_0^3\frac{12}{3x+3}dx=4\big[\ln(3x+3)\big]_0^3=4(\ln12-\ln3)=4\ln\frac{12}{3}=4\ln4$",
  truth=ig(12/(3*x+3), (x, 0, 3))),
# [v1] 2026r #11: v-t graph and the start x = 2 -> the final position, options consecutive integers; here a staircase
# graph that crosses the axis at t = 6, with the start x = 1; options = consecutive integers (displacement 7,
# distance 9, start + distance 10)
Q('u5e15q4', L[1], 'medium',
  r"يُبيّن الشكل الآتي مُنحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة $[0,\,8]$. إذا بدأ الجسم الحركة من $x=1$ عندما $t=0$ ، فإنّ الموقع النهائي للجسم هو:",
  [O('8', 8, units='m'), O('7', 7, units='m'), O('9', 9, units='m'), O('10', 10, units='m')],
  r"فوق محور $t$: $3+2+2+1=8$ (مستطيل، شبه منحرف، مستطيل، مثلث)، وتحته مثلث $\frac12(2)(1)=1$" "\n"
  r"الإزاحة $8-1=7$ ، والموقع النهائي $1+7=8\ \text{m}$",
  truth=1+pw_integral(vt15, 0, 8), figure=figure('u5e15q4', vt_graph(vt15, 8, -1, 3), 4.2, 2.9)),
# [o2] E (old curriculum: 2022 #13 difference of cubes, 2021 #4, 2022s #7), template 2026 #31: simplify before
# integrating; here (x^3 - 8)/(x - 2) = x^2 + 2x + 4; options = the quotient right or with the sign slip x^2 - 2x + 4
# x the power rule (divided by the new power) applied or not
Q('u5e15q5', L[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x^{3}-8}{x-2}', (x**3-8)/(x-2))),
  [A(r'\frac{x^{3}}{3}+x^{2}+4x+C', x**3/3+x**2+4*x), A(r'\frac{x^{3}}{3}-x^{2}+4x+C', x**3/3-x**2+4*x),
   A(r'x^{3}+2x^{2}+4x+C', x**3+2*x**2+4*x), A(r'x^{3}-2x^{2}+4x+C', x**3-2*x**2+4*x)],
  r"$x^3-8=(x-2)(x^2+2x+4)$ ، إذن $\dfrac{x^3-8}{x-2}=x^2+2x+4$" "\n"
  r"$\displaystyle\int(x^2+2x+4)\,dx=\frac{x^3}{3}+x^2+4x+C$",
  truth=(x**3-8)/(x-2)),
# [r2] 2026r #10 / 2024 #7: cos^3 x sin^2 x with u = sin x; here cos^3 x sin^6 x; options = 1/7, 1/9 matched to sin^7,
# sin^9 or swapped x sign of the second term (cos^2 = 1 + sin^2 slip)
Q('u5e15q6', L[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cos^{3}x\,\sin^{6}x', cos(x)**3*sin(x)**6)),
  [A(r'\frac{1}{7}\sin^{7}x-\frac{1}{9}\sin^{9}x+C', sin(x)**7/7-sin(x)**9/9), A(r'\frac{1}{9}\sin^{7}x-\frac{1}{7}\sin^{9}x+C', sin(x)**7/9-sin(x)**9/7),
   A(r'\frac{1}{7}\sin^{7}x+\frac{1}{9}\sin^{9}x+C', sin(x)**7/7+sin(x)**9/9), A(r'\frac{1}{9}\sin^{7}x+\frac{1}{7}\sin^{9}x+C', sin(x)**7/9+sin(x)**9/7)],
  r"$\cos^3x\sin^6x=(1-\sin^2x)\sin^6x\cos x$ ، و $u=\sin x \Rightarrow du=\cos x\,dx$:" "\n"
  r"$\displaystyle\int(u^6-u^8)\,du=\frac{u^7}{7}-\frac{u^9}{9}+C=\frac17\sin^7x-\frac19\sin^9x+C$",
  truth=cos(x)**3*sin(x)**6),
# [k1] 2025 #8: price from P'(x) = -6x/sqrt(8 + x^2) (x in hundreds) and one value; here the cost of producing one
# device (it falls as production grows), C'(x) = -10x/sqrt(x^2 + 16), x in thousands, 70 JD at 3000 devices (x = 3);
# options = coefficient -10 vs -5/2 (u^(-1/2) integrated as 2u^(1/2) or as u^(1/2)/2) x sign of the constant (each
# constant fits its coefficient at x = 3)
IndexQ('u5e15q7', L[2], 'medium',
  F(r"يُمثّل الاقتران $C(x)$ تكلفة إنتاج الجهاز الواحد (بالدينار) من نوع معيّن من الأجهزة الكهربائية، حيث $x$ عدد الأجهزة المُنتَجة بالآلاف. إذا كان: $C'(x)=«0»$ هو معدّل التغيّر في تكلفة إنتاج الجهاز الواحد، وكانت تكلفة إنتاج الجهاز الواحد $70$ JD عندما يكون عدد الأجهزة المُنتَجة $3000$ جهاز، فإنّ قاعدة الاقتران $C(x)$ هي:", (r'\frac{-10x}{\sqrt{x^{2}+16}}', -10*x/sqrt(x**2+16))),
  [O(r'C(x)=-10\sqrt{x^{2}+16}+120', -10*sqrt(x**2+16)+120, 'eq'), O(r'C(x)=-10\sqrt{x^{2}+16}-120', -10*sqrt(x**2+16)-120, 'eq'),
   O(r'C(x)=-\frac{5}{2}\sqrt{x^{2}+16}+\frac{165}{2}', -R(5, 2)*sqrt(x**2+16)+R(165, 2), 'eq'), O(r'C(x)=-\frac{5}{2}\sqrt{x^{2}+16}-\frac{165}{2}', -R(5, 2)*sqrt(x**2+16)-R(165, 2), 'eq')],
  r"$u=x^2+16 \Rightarrow du=2x\,dx$: $\displaystyle\int\frac{-10x}{\sqrt{x^2+16}}dx=-5\int u^{-\frac12}du=-10\sqrt{x^2+16}+k$" "\n"
  r"$3000$ جهاز تعني $x=3$: $-10\sqrt{25}+k=70 \Rightarrow -50+k=70 \Rightarrow k=120$",
  truth=lambda vals: only(vals, lambda C_: ode_ok(C_, -10*x/sqrt(x**2+16), 3, 70))),
# [f1] 2026 #33: (x^2 + 3)/(x^3 + x) = 3/x - 2x/(x^2 + 1); second use: a denominator that factors by grouping (the 2025
# essay's form): x^3 + 2x^2 + x + 2 = (x + 2)(x^2 + 1), A = 3, B = -2 (a multiple of 2x); options = which ln carries
# which coefficient x sign of the second term
Q('u5e15q8', L[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x^{2}-4x+3}{x^{3}+2x^{2}+x+2}', (x**2-4*x+3)/(x**3+2*x**2+x+2))),
  [A(r'3\ln|x+2|-\ln(x^{2}+1)+C', 3*log(x+2)-log(x**2+1)), A(r'3\ln|x+2|+\ln(x^{2}+1)+C', 3*log(x+2)+log(x**2+1)),
   A(r'\ln|x+2|-3\ln(x^{2}+1)+C', log(x+2)-3*log(x**2+1)), A(r'\ln|x+2|+3\ln(x^{2}+1)+C', log(x+2)+3*log(x**2+1))],
  r"$x^3+2x^2+x+2=x^2(x+2)+(x+2)=(x+2)(x^2+1)$" "\n"
  r"$\dfrac{x^2-4x+3}{(x+2)(x^2+1)}=\dfrac{3}{x+2}-\dfrac{2x}{x^2+1}$ ، إذن الناتج $3\ln|x+2|-\ln(x^2+1)+C$",
  truth=(x**2-4*x+3)/(x**3+2*x**2+x+2)),
# [h4] 2023 #10: 5x cos 5x by parts; here 3x cos 3x (u = x, v = sin 3x; 3x sin 3x would be the mock item n1q12, x sin 3x,
# times 3); options = the model's grid: sin and cos swapped in both terms (v taken as cos 3x, carried through) x sign
# of the second term (the double minus)
Q('u5e15q9', L[4], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'3x\cos 3x', 3*x*cos(3*x))),
  [A(r'x\sin 3x+\frac{1}{3}\cos 3x+C', x*sin(3*x)+cos(3*x)/3), A(r'x\sin 3x-\frac{1}{3}\cos 3x+C', x*sin(3*x)-cos(3*x)/3),
   A(r'x\cos 3x-\frac{1}{3}\sin 3x+C', x*cos(3*x)-sin(3*x)/3), A(r'x\cos 3x+\frac{1}{3}\sin 3x+C', x*cos(3*x)+sin(3*x)/3)],
  r"$u=x$ ، $dv=3\cos3x\,dx \Rightarrow v=\sin3x$: $\displaystyle\int3x\cos3x\,dx=x\sin3x-\int\sin3x\,dx=x\sin3x+\frac13\cos3x+C$",
  truth=3*x*cos(3*x)),
# [a6] 2026 #36: volume of sqrt(ln x) up to x = e^2, the lower limit 1 (ln x = 0) not printed; first use: sqrt(x^2 ln x)
# up to x = e, lower limit 1 from ln x = 0, one round of parts (v = x^3/3); options = 2e^3 vs 3e^3 (at the upper limit
# e^3/3 taken without subtracting e^3/9) x the lower-limit value -1/9 subtracted or its sign lost
Q('u5e15q10', L[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=e$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:", (r'\sqrt{x^{2}\ln x}', sqrt(x**2*log(x)))),
  [O(r'\frac{\pi(2e^{3}+1)}{9}', pi*(2*E**3+1)/9), O(r'\frac{\pi(2e^{3}-1)}{9}', pi*(2*E**3-1)/9),
   O(r'\frac{\pi(3e^{3}+1)}{9}', pi*(3*E**3+1)/9), O(r'\frac{\pi(3e^{3}-1)}{9}', pi*(3*E**3-1)/9)],
  r"المنحنى يقطع المحور $x$ عند $x=1$ ، و $V=\pi\displaystyle\int_1^ex^2\ln x\,dx=\pi\left[\frac{x^3}{3}\ln x-\frac{x^3}{9}\right]_1^e$" "\n"
  r"$\pi\left[\left(\dfrac{e^3}{3}-\dfrac{e^3}{9}\right)-\left(0-\dfrac19\right)\right]=\pi\left(\dfrac{2e^3}{9}+\dfrac19\right)=\dfrac{\pi(2e^3+1)}{9}$",
  truth=pi*ig(x**2*log(x), (x, 1, E)),
  figure=figure('u5e15q10', vol_fig(sqrt(x**2*log(x)), 1, E, 3.2, (-0.45, 3.75), (-0.45, 4.1), r'$x=e$', (3.25, 3.0)), 3.5, 2.9)),
# [a8] E (expected; essays 2023s Q2b, 2025s Q2b: x^2 + 11 and x^4 - 1, the intersections from a biquadratic), template
# 2026 #35: here 3x^2 and 4 - x^4, x^4 + 3x^2 - 4 = (x^2 + 4)(x^2 - 1); options = curves in the wrong order (negative),
# one side [0, 1] only, f not subtracted (38/5)
Q('u5e15q11', L[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ (بالوحدات المربعة) هي:", (r'3x^{2}', 3*x**2), (r'4-x^{4}', 4-x**4)),
  [O(r'\frac{28}{5}', R(28, 5)), O(r'-\frac{28}{5}', -R(28, 5)), O(r'\frac{14}{5}', R(14, 5)), O(r'\frac{38}{5}', R(38, 5))],
  r"التقاطع: $3x^2=4-x^4 \Rightarrow x^4+3x^2-4=0 \Rightarrow (x^2+4)(x^2-1)=0 \Rightarrow x=\pm1$" "\n"
  r"$\displaystyle A=\int_{-1}^{1}(4-x^4-3x^2)\,dx=\left[4x-\frac{x^5}{5}-x^3\right]_{-1}^{1}=\frac{14}{5}-\left(-\frac{14}{5}\right)=\frac{28}{5}$",
  truth=(lambda r_: num(Integral(Abs((4-x**4)-3*x**2), (x, r_[0], r_[-1]))))(sorted(s_ for s_ in solve(3*x**2-(4-x**4), x) if s_.is_real))),
# [e5] 2024 #13: dy/dx = e^(x + y) through (0, 0) -> e^(-y) = 2 - e^x; here e^(x + 2y) (the chain factor on the y side);
# options = the integral of e^(-2y) with the 2 divided (-e^(-2y)/2) or multiplied (-2e^(-2y)) x sign of the constant
IndexQ('u5e15q12', L[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ ، الذي يُحقّق النقطة $(0,\,0)$ ، هو:", (r'e^{x+2y}', exp(x+2*y))),
  [O(r'e^{-2y}=3-2e^{x}', exp(-2*y)-3+2*exp(x), 'rel'), O(r'e^{-2y}=2e^{x}-3', exp(-2*y)-2*exp(x)+3, 'rel'),
   O(r'2e^{-2y}=3-e^{x}', 2*exp(-2*y)-3+exp(x), 'rel'), O(r'2e^{-2y}=e^{x}-3', 2*exp(-2*y)-exp(x)+3, 'rel')],
  r"$\dfrac{dy}{dx}=e^xe^{2y} \Rightarrow e^{-2y}dy=e^xdx \Rightarrow -\dfrac12e^{-2y}=e^x+C$" "\n"
  r"عند $(0,0)$: $-\dfrac12=1+C \Rightarrow C=-\dfrac32$ ، ونضرب في $-2$: $e^{-2y}=3-2e^x$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, exp(x+2*y), 0, 0))),
]

# ============================================================== Exam 16
E16 = [
# [i4] 2023s #3: tan^2 2x - sec^2 2x collapses to -1; here tan^2(x/2) - sec^2(x/2); options = -x, x (identity with the
# wrong sign), x - 4tan(x/2) (tan^2 = 1 - sec^2, the sec^2 terms add), 4tan(x/2) - x (the minus before sec^2 ignored)
Q('u5e16q1', L[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\tan^{2}\frac{x}{2}-\sec^{2}\frac{x}{2}', tan(x/2)**2-sec(x/2)**2)),
  [A(r'-x+C', -x), A(r'x+C', x), A(r'x-4\tan\frac{x}{2}+C', x-4*tan(x/2)), A(r'4\tan\frac{x}{2}-x+C', 4*tan(x/2)-x)],
  r"$\tan^2\frac x2=\sec^2\frac x2-1$ ، إذن المقدار يساوي $\sec^2\frac x2-1-\sec^2\frac x2=-1$ ، و $\displaystyle\int(-1)\,dx=-x+C$",
  truth=tan(x/2)**2-sec(x/2)**2),
# [g4] 2025s #4: the integral from -3 to a of -1/(x - 2) = ln(5/3) with a < 2 -> a = -1; here the integral from 4 to a
# of 1/(x - 2) = ln 3 with a > 2; options = the two roots 8, -4 of |a - 2| = 6 and their negatives (the roots of
# |a + 2| = 6)
Q('u5e16q2', L[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{4}^{a}«0»\,dx=\ln 3$ ، حيث $a>2$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{1}{x-2}', 1/(x-2))),
  [O('8', 8), O('-4', -4), O('-8', -8), O('4', 4)],
  r"$\big[\ln|x-2|\big]_4^a=\ln|a-2|-\ln2=\ln\dfrac{|a-2|}{2}=\ln3 \Rightarrow |a-2|=6$" "\n"
  r"$a=8$ أو $a=-4$ ، والشرط $a>2$ يعطي $a=8$",
  truth=lambda: 2+solve(ig(1/(x-2), (x, 4, 2+wp)) - log(3), wp)[0]),
# [c1] 2026 #29: dy/dx = e^(3x) - e^(-x) through (0, 2); here e^(x/2) - e^(-x) through (0, 2); options = sign of the
# e^(-x) term (-e^(-x) integrated as -e^(-x)) x sign of the constant (each row with the constant its own working gives)
IndexQ('u5e16q3', L[1], 'medium',
  F(r"يُمثّل الاقتران: $\dfrac{dy}{dx}=«0»$ ميل المماس لمنحنى الاقتران $y$. إذا كان منحنى $y$ يمرّ بالنقطة $(0,\,2)$ ، فإنّ قاعدة الاقتران $y$ هي:", (r'e^{\frac{x}{2}}-e^{-x}', exp(x/2)-exp(-x))),
  [O(r'y=2e^{\frac{x}{2}}+e^{-x}-1', 2*exp(x/2)+exp(-x)-1, 'eq'), O(r'y=2e^{\frac{x}{2}}+e^{-x}+1', 2*exp(x/2)+exp(-x)+1, 'eq'),
   O(r'y=2e^{\frac{x}{2}}-e^{-x}+1', 2*exp(x/2)-exp(-x)+1, 'eq'), O(r'y=2e^{\frac{x}{2}}-e^{-x}-1', 2*exp(x/2)-exp(-x)-1, 'eq')],
  r"$y=\displaystyle\int\left(e^{\frac x2}-e^{-x}\right)dx=2e^{\frac x2}+e^{-x}+C$ ، و $y(0)=2+1+C=2 \Rightarrow C=-1$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, exp(x/2)-exp(-x), 0, 2))),
# [o6] E (old curriculum: 2023o #2, 2022 #1, 2021s #1: differentiate a given indefinite integral), template 2026 #29:
# here the integral of f = x e^(2x) + C -> f(1); options = the product rule (3e^2), each factor differentiated (2e^2),
# F itself evaluated (e^2), a sign slip in the product rule (e^2 - 2e^2 = -e^2)
Q('u5e16q4', L[1], 'easy',
  F(r"إذا كان: $\displaystyle\int f(x)\,dx=«0»+C$ ، فإنّ قيمة $f(1)$ هي:", (r'xe^{2x}', x*exp(2*x))),
  [O(r'3e^{2}', 3*E**2), O(r'2e^{2}', 2*E**2), O(r'e^{2}', E**2), O(r'-e^{2}', -E**2)],
  r"$f(x)=\big(xe^{2x}\big)'=e^{2x}+2xe^{2x}$ (قاعدة الضرب)، إذن $f(1)=e^2+2e^2=3e^2$",
  truth=diff(x*exp(2*x), x).subs(x, 1)),
# [o3] E (old curriculum: 2021s #8: the integral from 0 to k of x(2 - x) = 0 -> k = 3, the zero 2 of the integrand a
# trap), template 2025 #4: here x^2 - 5x (a polynomial used nowhere else) -> k = 15/2; options = 15/2, the zero 5 of
# the integrand, x^2 integrated as x^3 (k = 5/2), 5x integrated as 5x^2 (k = 15)
Q('u5e16q5', L[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{k}«0»\,dx=0$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:", (r'\left(x^{2}-5x\right)', x**2-5*x)),
  [O(r'\frac{15}{2}', R(15, 2)), O('5', 5), O(r'\frac{5}{2}', R(5, 2)), O('15', 15)],
  r"$\displaystyle\int_0^k(x^2-5x)\,dx=\left[\frac{x^3}{3}-\frac{5x^2}{2}\right]_0^k=\frac{k^3}{3}-\frac{5k^2}{2}=k^2\left(\frac k3-\frac52\right)=0$" "\n"
  r"$k>0$ ، إذن $\dfrac k3=\dfrac52 \Rightarrow k=\dfrac{15}{2}$",
  truth=lambda: solve(ig(x**2-5*x, (x, 0, kp)), kp)[0]),
# [q4] 2024s #4: ((x + 1)^4 - 21)/(x^2 + 2x + 1)^2 = 1 - 21(x + 1)^(-4); here ((x - 2)^4 - 6)/(x^2 - 4x + 4)^2
# = 1 - 6(x - 2)^(-4); options = sign (the two minus signs give +2) x the power rule on (x - 2)^(-4) or on the quadratic
# as a block (its derivative ignored)
Q('u5e16q6', L[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{(x-2)^{4}-6}{(x^{2}-4x+4)^{2}}', ((x-2)**4-6)/(x**2-4*x+4)**2)),
  [A(r'x+\frac{2}{(x-2)^{3}}+C', x+2/(x-2)**3), A(r'x-\frac{2}{(x-2)^{3}}+C', x-2/(x-2)**3),
   A(r'x+\frac{6}{x^{2}-4x+4}+C', x+6/(x**2-4*x+4)), A(r'x-\frac{6}{x^{2}-4x+4}+C', x-6/(x**2-4*x+4))],
  r"$(x^2-4x+4)^2=\big((x-2)^2\big)^2=(x-2)^4$ ، إذن المقدار يساوي $1-6(x-2)^{-4}$" "\n"
  r"$\displaystyle\int\left(1-6(x-2)^{-4}\right)dx=x-6\cdot\frac{(x-2)^{-3}}{-3}=x+\frac{2}{(x-2)^3}+C$",
  truth=((x-2)**4-6)/(x**2-4*x+4)**2),
# [r3] 2023 #8: the integral of sin^3 x (identity, then u = cos x); here cos^3 2x (u = sin 2x, du = 2cos 2x dx), with the
# chain factor of the same family's 2026 #32 (sin^3 x is n4q7, and cos^3 x would give n4q7's four options), so medium;
# options = sign x sin vs cos (the antiderivative of sin^3 2x and its negative)
Q('u5e16q7', L[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cos^{3}2x', cos(2*x)**3)),
  [A(r'\frac{1}{2}\sin 2x-\frac{1}{6}\sin^{3}2x+C', sin(2*x)/2-sin(2*x)**3/6), A(r'\frac{1}{6}\sin^{3}2x-\frac{1}{2}\sin 2x+C', sin(2*x)**3/6-sin(2*x)/2),
   A(r'\frac{1}{6}\cos^{3}2x-\frac{1}{2}\cos 2x+C', cos(2*x)**3/6-cos(2*x)/2), A(r'\frac{1}{2}\cos 2x-\frac{1}{6}\cos^{3}2x+C', cos(2*x)/2-cos(2*x)**3/6)],
  r"$\cos^32x=(1-\sin^22x)\cos2x$ ، و $u=\sin2x \Rightarrow du=2\cos2x\,dx$:" "\n"
  r"$\displaystyle\frac12\int(1-u^2)\,du=\frac12u-\frac16u^3+C=\frac12\sin2x-\frac16\sin^32x+C$",
  truth=cos(2*x)**3),
# [f4] 2025 #2 / 2026r #3: improper fraction, one-step division; first use: (x^3 + 3x^2 - 2)/(x + 3) = x^2 - 2/(x + 3)
# (x^3 + 3x^2 = x^2(x + 3)); options = x^3/3 vs x^3 (power raised but not divided) x sign of the ln term (remainder -2)
Q('u5e16q8', L[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x^{3}+3x^{2}-2}{x+3}', (x**3+3*x**2-2)/(x+3))),
  [A(r'\frac{x^{3}}{3}-2\ln|x+3|+C', x**3/3-2*log(x+3)), A(r'\frac{x^{3}}{3}+2\ln|x+3|+C', x**3/3+2*log(x+3)),
   A(r'x^{3}-2\ln|x+3|+C', x**3-2*log(x+3)), A(r'x^{3}+2\ln|x+3|+C', x**3+2*log(x+3))],
  r"$x^3+3x^2=x^2(x+3)$ ، إذن $\dfrac{x^3+3x^2-2}{x+3}=x^2-\dfrac{2}{x+3}$" "\n"
  r"$\displaystyle\int\left(x^2-\frac{2}{x+3}\right)dx=\frac{x^3}{3}-2\ln|x+3|+C$",
  truth=(x**3+3*x**2-2)/(x+3)),
# [h2] 2023 #9: 6x ln x -> 3x^2 ln x - 3x^2/2; here 5x^4 ln x (v = x^5); options = the power of x in the first term
# (v = x^5, or the power not raised: x^4) x sign of the second term
Q('u5e16q9', L[4], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'5x^{4}\ln x', 5*x**4*log(x))),
  [A(r'x^{5}\ln x-\frac{1}{5}x^{5}+C', x**5*log(x)-x**5/5), A(r'x^{5}\ln x+\frac{1}{5}x^{5}+C', x**5*log(x)+x**5/5),
   A(r'x^{4}\ln x-\frac{1}{5}x^{5}+C', x**4*log(x)-x**5/5), A(r'x^{4}\ln x+\frac{1}{5}x^{5}+C', x**4*log(x)+x**5/5)],
  r"$u=\ln x$ ، $dv=5x^4dx \Rightarrow v=x^5$: $\displaystyle\int5x^4\ln x\,dx=x^5\ln x-\int x^5\cdot\frac1x\,dx=x^5\ln x-\frac{x^5}{5}+C$",
  truth=5*x**4*log(x)),
# [a2] 2024s #8: the area under k/(x + 3) on [0, 9] equals ln 16 -> k = 2 (the rule printed on the figure only); first
# use: k/(x + 4) on [0, 12] and ln 32 -> k = 5/2; options = k and its reciprocal x the lower limit k ln 4 subtracted or
# forgotten (k ln 16 = ln 32 gives 5/4)
Q('u5e16q10', L[5], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كانت مساحة المنطقة المُظلَّلة تساوي $«0»$ وحدة مربعة، فإنّ قيمة الثابت $k$ هي:", (r'\ln 32', log(32))),
  [O(r'\frac{5}{2}', R(5, 2)), O(r'\frac{2}{5}', R(2, 5)), O(r'\frac{5}{4}', R(5, 4)), O(r'\frac{4}{5}', R(4, 5))],
  r"$\displaystyle\int_0^{12}\frac{k}{x+4}dx=k\big[\ln(x+4)\big]_0^{12}=k(\ln16-\ln4)=k\ln4=2k\ln2$" "\n"
  r"$2k\ln2=\ln32=5\ln2 \Rightarrow k=\dfrac52$",
  truth=lambda: solve(ig(k/(x+4), (x, 0, 12)) - log(32), k)[0],
  figure=figure('u5e16q10', shaded(R(5, 2)/(x+4), 0, 12, (-1.5, 14.3), (-0.07, 0.85), {0: '$0$', 12: '$12$'}, (4.2, 0.48, r'$f(x)=\frac{k}{x+4}$')), 3.8, 2.8)),
# [a10] E (expected; essay 2025 Q3a: 2 + sin x and y = 2 on [0, pi], washers), template 2026 #36: here 1 + cos x and
# y = 1, the hump over [-pi/2, pi/2] (limits from cos x = 0, not printed); options = (f - g)^2 instead of f^2 - g^2
# (pi^2/2), pi forgotten, the inner disc not subtracted (pi f^2: 4pi + 3pi^2/2)
Q('u5e16q11', L[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'1+\cos x', 1+cos(x)), (r'1', Integer(1))),
  [O(r'4\pi+\frac{\pi^{2}}{2}', 4*pi+pi**2/2), O(r'\frac{\pi^{2}}{2}', pi**2/2), O(r'4+\frac{\pi}{2}', 4+pi/2), O(r'4\pi+\frac{3\pi^{2}}{2}', 4*pi+3*pi**2/2)],
  r"$1+\cos x=1 \Rightarrow \cos x=0 \Rightarrow x=\pm\frac{\pi}{2}$ ، و $V=\pi\displaystyle\int_{-\pi/2}^{\pi/2}\left((1+\cos x)^2-1^2\right)dx=\pi\int_{-\pi/2}^{\pi/2}(2\cos x+\cos^2x)\,dx$" "\n"
  r"إذن $V=\pi\left(4+\frac{\pi}{2}\right)=4\pi+\frac{\pi^2}{2}$",
  truth=pi*ig((1+cos(x))**2-1, (x, -pi/2, pi/2)),
  figure=figure('u5e16q11', bare_area([(1+cos(x), '#1f5fbf'), (Integer(1)+0*x, '#d04a1a')], [(1+cos(x), Integer(1)+0*x, -pi/2, pi/2)], (-3.7, 3.7), (-0.45, 2.6),
                                      [(0.35, 2.15, r'$f(x)$', '#1f5fbf'), (2.6, 1.12, r'$g(x)$', '#d04a1a')]), 3.8, 2.6)),
# [e1] 2026 #37: dy/dx = 1/(sin^2 x cos^2 y), power reduction on the y side; first use: sin x/cos^2 y (another pair than
# u5e5q12, n6q16 and exam 13's sec x tan x/sin^2 y); options = 1/4 vs 1/2 sin 2y (the 1/2 of the integral of cos 2y
# forgotten) x sign of the x side (the integral of sin x is -cos x)
IndexQ('u5e16q12', L[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ هو:", (r'\frac{\sin x}{\cos^{2}y}', sin(x)/cos(y)**2)),
  [O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=-\cos x+C', y/2+sin(2*y)/4+cos(x)-Cc, 'rel'), O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=\cos x+C', y/2+sin(2*y)/4-cos(x)-Cc, 'rel'),
   O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=-\cos x+C', y/2+sin(2*y)/2+cos(x)-Cc, 'rel'), O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=\cos x+C', y/2+sin(2*y)/2-cos(x)-Cc, 'rel')],
  r"$\cos^2y\,dy=\sin x\,dx$ ، و $\cos^2y=\dfrac{1+\cos2y}{2}$ ، إذن $\dfrac12y+\dfrac14\sin2y=-\cos x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, sin(x)/cos(y)**2))),
]

# ============================================================== Exam 17
f17 = [(0, -2), (2, -2), (3, 0), (4, 2), (5, 0)]
E17 = [
# [t5] 2023 #3: the integral of cot(-x) = ln|csc x| + C (the factor -1 of the inner, the answer written through csc);
# here tan(-x) = -ln|sec x| + C; options = sign (the -1 of the inner ignored) x the argument sec x or the product
# sec x tan x (the model's filler)
Q('u5e17q1', L[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\tan(-x)', tan(-x))),
  [A(r'-\ln|\sec x|+C', -log(sec(x))), A(r'\ln|\sec x|+C', log(sec(x))),
   A(r'\ln|\sec x\tan x|+C', log(sec(x)*tan(x))), A(r'-\ln|\sec x\tan x|+C', -log(sec(x)*tan(x)))],
  r"$\tan(-x)=-\tan x$ ، و $\displaystyle\int-\tan x\,dx=\ln|\cos x|+C=-\ln|\sec x|+C$",
  truth=tan(-x)),
# [x3] 2025s #1: 3 sqrt(x) - 2^(-x); here 5 sqrt(x^3) - 4^(-x); options = 5 divided by the new exponent 5/2 (2) or
# multiplied by it (25/2) x sign of the exponential term (the chain factor -1 of -x dropped)
Q('u5e17q2', L[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'5\sqrt{x^{3}}-4^{-x}', 5*sqrt(x**3)-4**(-x))),
  [A(r'2\sqrt{x^{5}}+\frac{4^{-x}}{\ln 4}+C', 2*sqrt(x**5)+4**(-x)/log(4)), A(r'2\sqrt{x^{5}}-\frac{4^{-x}}{\ln 4}+C', 2*sqrt(x**5)-4**(-x)/log(4)),
   A(r'\frac{25}{2}\sqrt{x^{5}}+\frac{4^{-x}}{\ln 4}+C', R(25, 2)*sqrt(x**5)+4**(-x)/log(4)), A(r'\frac{25}{2}\sqrt{x^{5}}-\frac{4^{-x}}{\ln 4}+C', R(25, 2)*sqrt(x**5)-4**(-x)/log(4))],
  r"$\displaystyle\int5x^{\frac32}dx=5\cdot\frac{x^{\frac52}}{\frac52}=2x^{\frac52}=2\sqrt{x^5}$ ، و $\displaystyle\int-4^{-x}dx=-\frac{4^{-x}}{-\ln4}=\frac{4^{-x}}{\ln4}$",
  truth=5*sqrt(x**3)-4**(-x)),
# [b4] 2025s #2: |2x - 3|/(3 - 2x) on [2, 4] (a constant integrand -1); here |5 - 2x|/(2x - 5) on [-2, 2], where
# 5 - 2x > 0; options = sign (|5 - 2x| opened as 2x - 5) x the integrand's value vs the integral (times the length 4)
Q('u5e17q3', L[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{-2}^{2}«0»\,dx$ هي:", (r'\frac{|5-2x|}{2x-5}', Abs(5-2*x)/(2*x-5))),
  [O('-4', -4), O('4', 4), O('-1', -1), O('1', 1)],
  r"على $[-2,2]$: $5-2x>0$ ، إذن $|5-2x|=5-2x$ ، والمقدار داخل التكامل يساوي $\dfrac{5-2x}{2x-5}=-1$" "\n"
  r"$\displaystyle\int_{-2}^{2}(-1)\,dx=-1\times4=-4$",
  truth=num(ig(Abs(5-2*x)/(2*x-5), (x, -2, 2)))),
# [m2] 2023 #6: v = -3t/(t^2 + 2) on [0, 4] -> -(3/2) ln 9; second use: v = -5t/(t^2 + 12) on [0, 6] -> -(5/2) ln 4;
# options = sign (the distance is the positive twin) x ln 4 vs ln 2 (the 1/2 of du = 2t dt applied twice)
Q('u5e17q4', L[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته المتجهة بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ سرعته المتجهة بالمتر لكل ثانية. إزاحة الجُسيم بالأمتار في الفترة $[0,\,6]$ تساوي:", (r'\frac{-5t}{t^{2}+12}', -5*t/(t**2+12))),
  [O(r'-\frac{5}{2}\ln 4', -R(5, 2)*log(4)), O(r'\frac{5}{2}\ln 4', R(5, 2)*log(4)), O(r'-\frac{5}{2}\ln 2', -R(5, 2)*log(2)), O(r'\frac{5}{2}\ln 2', R(5, 2)*log(2))],
  r"$u=t^2+12 \Rightarrow du=2t\,dt$: $\displaystyle\int_0^6\frac{-5t}{t^2+12}dt=-\frac52\big[\ln(t^2+12)\big]_0^6=-\frac52(\ln48-\ln12)=-\frac52\ln4$",
  truth=ig(-5*t/(t**2+12), (t, 0, 6))),
# [o4] E (old curriculum: 2022s #3, 2021s #16: the integral of f and of |f| from a piecewise-linear graph; 2023o #8),
# template 2024 #4: here f on [0, 5], below the axis on [0, 3] and above it on [3, 5]; options = the signed integral (-3),
# the total area (7), |integral| (3), the area above the axis only (2)
Q('u5e17q5', L[1], 'medium',
  r"معتمدًا الشكل الآتي الذي يُمثّل منحنى الاقتران $f$ في الفترة $[0,\,5]$ ، فإنّ قيمة $\displaystyle\int_{0}^{5}f(x)\,dx$ هي:",
  [O('-3', -3), O('7', 7), O('3', 3), O('2', 2)],
  r"تحت المحور $x$: مستطيل $2\times2=4$ ومثلث $\frac12(1)(2)=1$ ، المجموع $5$؛ وفوقه مثلث $\frac12(2)(2)=2$" "\n"
  r"$\displaystyle\int_0^5f(x)\,dx=2-5=-3$",
  truth=pw_integral(f17, 0, 5),
  figure=figure('u5e17q5', pw_graph(f17, (-0.6, 5.8), (-2.8, 2.9), range(0, 6), range(-2, 3), (4.15, 1.7)), 3.8, 2.9)),
# [r5] 2025 #9: tan x sec^3 x on [0, pi/4] -> ((sqrt 2)^3 - 1)/3; here tan x sec^4 x on [0, pi/4] -> ((sqrt 2)^4 - 1)/4
# = 3/4; options = the power of sec(pi/4) = sqrt 2 computed or left as sqrt 2 x the lower-limit term sec^4 0 = 1
# subtracted or added
Q('u5e17q6', L[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{4}}«0»\,dx$ هي:", (r'\tan x\sec^{4}x', tan(x)*sec(x)**4)),
  [O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{5}{4}', R(5, 4)), O(r'\frac{\sqrt{2}-1}{4}', (sqrt(2)-1)/4), O(r'\frac{\sqrt{2}+1}{4}', (sqrt(2)+1)/4)],
  r"$\tan x\sec^4x=\sec^3x\,(\sec x\tan x)$ ، و $u=\sec x \Rightarrow du=\sec x\tan x\,dx$:" "\n"
  r"$\left[\dfrac{\sec^4x}{4}\right]_0^{\pi/4}=\dfrac{(\sqrt2)^4-1}{4}=\dfrac{4-1}{4}=\dfrac34$",
  truth=ig(tan(x)*sec(x)**4, (x, 0, pi/4))),
# [l1] 2023 #7: (ln x)^4/x -> (1/5)(ln x)^5; here (ln x)^5/x; options = power n + 1 = 6 vs n + 2 = 7 x (ln x)^k vs
# ln x^k (the power moved inside the log)
Q('u5e17q7', L[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{(\ln x)^{5}}{x}', log(x)**5/x)),
  [A(r'\frac{1}{6}(\ln x)^{6}+C', log(x)**6/6), A(r'\frac{1}{7}(\ln x)^{7}+C', log(x)**7/7),
   A(r'\frac{1}{6}\ln x^{6}+C', log(x**6)/6), A(r'\frac{1}{7}\ln x^{7}+C', log(x**7)/7)],
  r"$u=\ln x \Rightarrow du=\dfrac{dx}{x}$: $\displaystyle\int u^5\,du=\frac{u^6}{6}+C=\frac16(\ln x)^6+C$",
  truth=log(x)**5/x),
# [f4] 2025s #5: (x^2 + 3x + 9)/(x + 3) = x + 9/(x + 3) integrated into ax^2 + 9 ln|x + 3| -> a = 1/2; second use:
# (5x^2 - 10x + 3)/(x - 2) = 5x + 3/(x - 2) -> a = 5/2; options = 5/2, 10 (multiplied by the new power 2), 5 (not
# divided), 1/2 (the quotient's 5 dropped)
Q('u5e17q8', L[3], 'medium',
  F(r"إذا كان: $\displaystyle\int «0»\,dx=ax^{2}+3\ln|x-2|+C$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{5x^{2}-10x+3}{x-2}', (5*x**2-10*x+3)/(x-2))),
  [O(r'\frac{5}{2}', R(5, 2)), O('10', 10), O('5', 5), O(r'\frac{1}{2}', R(1, 2))],
  r"$5x^2-10x=5x(x-2)$ ، إذن $\dfrac{5x^2-10x+3}{x-2}=5x+\dfrac{3}{x-2}$" "\n"
  r"$\displaystyle\int\left(5x+\frac{3}{x-2}\right)dx=\frac52x^2+3\ln|x-2|+C$ ، و $a=\frac52$",
  truth=lambda: solve((diff(a*x**2+3*log(x-2), x)-(5*x**2-10*x+3)/(x-2)).subs(x, 5), a)[0]),
# [h6] 2023 #11: the integral from 0 to 1 of x 4^x -> (4 ln 4 - 3)/(ln 4)^2; here x 5^x; options = sign of the second
# part x the lower-limit term 5^0 = 1 kept (4) or forgotten (5)
Q('u5e17q9', L[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'x\,5^{x}', x*5**x)),
  [O(r'\frac{5\ln 5-4}{(\ln 5)^{2}}', (5*log(5)-4)/log(5)**2), O(r'\frac{5\ln 5+4}{(\ln 5)^{2}}', (5*log(5)+4)/log(5)**2),
   O(r'\frac{5\ln 5-5}{(\ln 5)^{2}}', (5*log(5)-5)/log(5)**2), O(r'\frac{5\ln 5+5}{(\ln 5)^{2}}', (5*log(5)+5)/log(5)**2)],
  r"$u=x$ ، $dv=5^xdx \Rightarrow v=\dfrac{5^x}{\ln5}$: $\displaystyle\int_0^1x5^xdx=\left[\frac{x5^x}{\ln5}\right]_0^1-\left[\frac{5^x}{(\ln5)^2}\right]_0^1=\frac{5}{\ln5}-\frac{5-1}{(\ln5)^2}=\frac{5\ln5-4}{(\ln5)^2}$",
  truth=ig(x*5**x, (x, 0, 1))),
# [a6] 2026 #36: volume of sqrt(ln x) up to x = e^2, the lower limit 1 not printed; second use: f(x) = sqrt(x - 1)/x up
# to x = e, lower limit 1 from x - 1 = 0, a direct integral (f^2 = 1/x - 1/x^2); options = the integral of -1/x^2
# taken as +1/x or as -1/x (sign lost) x the lower-limit value 1 subtracted or forgotten
Q('u5e17q10', L[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=e$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:", (r'\frac{\sqrt{x-1}}{x}', sqrt(x-1)/x)),
  [O(r'\frac{\pi}{e}', pi/E), O(r'\pi\left(2-\frac{1}{e}\right)', pi*(2-1/E)), O(r'\pi\left(1+\frac{1}{e}\right)', pi*(1+1/E)), O(r'\pi\left(1-\frac{1}{e}\right)', pi*(1-1/E))],
  r"المنحنى يقطع المحور $x$ عند $x=1$ ، و $\big(f(x)\big)^2=\dfrac{x-1}{x^2}=\dfrac1x-\dfrac{1}{x^2}$" "\n"
  r"$V=\pi\displaystyle\int_1^e\left(\frac1x-\frac{1}{x^2}\right)dx=\pi\left[\ln x+\frac1x\right]_1^e=\pi\left[\left(1+\frac1e\right)-(0+1)\right]=\frac{\pi}{e}$",
  truth=pi*ig((x-1)/x**2, (x, 1, E)),
  figure=figure('u5e17q10', vol_fig(sqrt(x-1)/x, 1, E, 3.35, (-0.45, 3.8), (-0.12, 0.72), r'$x=e$', (3.05, 0.53)), 3.6, 2.6)),
# [a7] E (expected; essays 2023 Q2b, 2024 Q2b, 2024s Q2b), template 2025 #3: figure without numbers; second use: the
# hump of 6x - x^2 cut by the horizontal line y = 5 (meeting at x = 1, 5); options = curves in the wrong order (-32/3),
# the parabola's own zeros 0, 6 taken as the limits (6), the line not subtracted (92/3)
Q('u5e17q11', L[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'6x-x^{2}', 6*x-x**2), (r'5', Integer(5))),
  [O(r'\frac{32}{3}', R(32, 3)), O(r'-\frac{32}{3}', -R(32, 3)), O('6', 6), O(r'\frac{92}{3}', R(92, 3))],
  r"التقاطع: $6x-x^2=5 \Rightarrow x^2-6x+5=0 \Rightarrow (x-1)(x-5)=0 \Rightarrow x=1,\ x=5$" "\n"
  r"$\displaystyle A=\int_1^5(6x-x^2-5)\,dx=\left[3x^2-\frac{x^3}{3}-5x\right]_1^5=\frac{25}{3}-\left(-\frac73\right)=\frac{32}{3}$",
  truth=(lambda r_: num(Integral(Abs(6*x-x**2-5), (x, r_[0], r_[-1]))))(sorted(solve(6*x-x**2-5, x))),
  figure=figure('u5e17q11', bare_area([(6*x-x**2, '#1f5fbf'), (Integer(5)+0*x, '#d04a1a')], [(6*x-x**2, Integer(5)+0*x, 1, 5)], (-0.9, 7.0), (-1.6, 10.6),
                                      [(3.35, 9.4, r'$f(x)$', '#1f5fbf'), (6.0, 5.4, r'$g(x)$', '#d04a1a')]), 3.6, 3.0)),
# [e8] E (expected; essays 2023s Q3b: x^2 - x^2 e^(-y) + e^(-y) - 1 = (x^2 - 1)(1 - e^(-y)); 2024s Q3b), template
# 2026r #12: here x^2 y - 4y + x^2 - 4 = (x^2 - 4)(y + 1) factored by grouping, through (3, 0); options = the factor
# y + 1 or the slip y - 1 x sign of the constant
IndexQ('u5e17q12', L[6], 'hard',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(3,\,0)$ هو:", (r'x^{2}y-4y+x^{2}-4', x**2*y-4*y+x**2-4)),
  [O(r'\ln|y+1|=\frac{x^{3}}{3}-4x+3', log(y+1)-(x**3/3-4*x+3), 'rel'), O(r'\ln|y+1|=\frac{x^{3}}{3}-4x-3', log(y+1)-(x**3/3-4*x-3), 'rel'),
   O(r'\ln|y-1|=\frac{x^{3}}{3}-4x+3', log(y-1)-(x**3/3-4*x+3), 'rel'), O(r'\ln|y-1|=\frac{x^{3}}{3}-4x-3', log(y-1)-(x**3/3-4*x-3), 'rel')],
  r"$x^2y-4y+x^2-4=y(x^2-4)+(x^2-4)=(x^2-4)(y+1)$" "\n"
  r"$\displaystyle\int\frac{dy}{y+1}=\int(x^2-4)\,dx \Rightarrow \ln|y+1|=\frac{x^3}{3}-4x+C$ ، وعند $(3,0)$: $0=9-12+C \Rightarrow C=3$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, x**2*y-4*y+x**2-4, 3, 0))),
]

EXAMS_14_17 = [('الاختبار الرابع عشر', E14), ('الاختبار الخامس عشر', E15), ('الاختبار السادس عشر', E16),
               ('الاختبار السابع عشر', E17)]
