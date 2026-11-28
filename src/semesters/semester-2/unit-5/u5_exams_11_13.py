"""Unit-5 exams 11-13 (imported by u5.py). Every item names its model in the comment above it: 2026 = the 2008-generation
paper (items 26-37); 2026r = 2026 repeaters paper 2; 2023-2025 = paper 2 (s = supplementary); old = an old-curriculum paper;
E = expected (a 2008-book skill or a ministry essay part the multiple-choice items have not asked yet), written with a ministry
template and no harder than the ministry items of its lesson."""
from qb import *
from u5_helpers import *
from u5_exams_5_10 import num, ode_t_ok, shaded
import numpy as np

L = {i: f'u5-l{i}' for i in range(1, 7)}
ap = Symbol('a', positive=True)


def bare(draw):
    """the same drawing with no numbers on the axes (only 0 at the origin), as the ministry draws areas and volumes:
    the limits come from the formulas"""
    def d(fig, ax):
        draw(fig, ax)
        ax.set_xticks([]); ax.set_yticks([])
        ax.annotate('$0$', xy=(0, 0), xytext=(-10, -12), textcoords='offset points', fontsize=10)
    return d


def abs_fig(c_, d_, xr, xlim, ylim, xt, yt, label):
    """2024 #4 drawing: the V-shaped graph of |x - c| + d on a grid (arrowheads on both arms), nothing shaded;
    the limits of the integral are only in the stem"""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=True)
        ax.set_xticks(xt); ax.set_yticks(yt)
        xs = np.linspace(xr[0], xr[1], 401)
        ys = np.abs(xs - c_) + d_
        ax.plot(xs, ys, color='#1f5fbf', lw=2)
        for i_, j_ in ((6, 0), (-7, -1)):
            ax.annotate('', xy=(xs[j_], ys[j_]), xytext=(xs[i_], ys[i_]),
                        arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.4, mutation_scale=12))
        ax.text(*label, r'$f(x)$', color='#1f5fbf', fontsize=12)
    return draw


def kx_fig(f_, lo, hi, xlim, ylim, ticks, label):
    """2026r #6 drawing: a decreasing curve in the first quadrant (arrowheads at both ends), the region under it from
    x = lo to x = hi shaded, only the x marks in ticks ({value: label}) shown. hi is drawn schematically (labelled a),
    so the figure does not give the answer away."""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=False)
        ff = lambdify(x, f_, 'numpy')
        x_top = float(solve(f_ - (ylim[1] - 0.4), x)[0])
        xs = np.linspace(x_top, xlim[1] - 0.25, 400)
        ax.plot(xs, ff(xs), color='#1f5fbf', lw=1.8)
        for i_, j_ in ((5, 0), (-6, -1)):
            ax.annotate('', xy=(xs[j_], ff(xs[j_])), xytext=(xs[i_], ff(xs[i_])),
                        arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.4, mutation_scale=12))
        xr = np.linspace(lo, hi, 200)
        ax.fill_between(xr, ff(xr), 0*xr, color='#9cc3ef', alpha=0.85)
        for x_ in (lo, hi):
            ax.plot([x_, x_], [0, float(ff(x_))], color='#444', lw=1)
        ax.set_xticks(list(ticks)); ax.set_xticklabels(list(ticks.values()))
        ax.set_yticks([])
        ax.text(*label, color='#1f5fbf', fontsize=12)
    return draw


# ============================================================== Exam 11
vt11 = [(0, 2), (1, 2), (3, -2), (6, 4)]
E11 = [
# [t2] 2023 #2: integral of 1/sin^2(3x) + pi; options = cot vs tan x {minus sign and the constant times x} vs {plus sign and the constant left alone}
Q('u5e11q1', L[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\frac{1}{\sin^{2}2x}+e', 1/sin(2*x)**2+E)),
  [A(r'-\frac{1}{2}\cot 2x+ex+C', -cot(2*x)/2+E*x), A(r'\frac{1}{2}\cot 2x+e+C', cot(2*x)/2+E),
   A(r'-\frac{1}{2}\tan 2x+ex+C', -tan(2*x)/2+E*x), A(r'\frac{1}{2}\tan 2x+e+C', tan(2*x)/2+E)],
  r"$\dfrac{1}{\sin^22x}=\csc^22x$ ، و $\displaystyle\int\csc^22x\,dx=-\frac12\cot2x$ ، و $e$ عدد ثابت تكامله $ex$ ، إذن الناتج $-\frac12\cot2x+ex+C$",
  truth=1/sin(2*x)**2+E),
# [i1] 2026 #28: integral of sin^2 x on [0, pi] = a pi; here sin^2(x/3) on [0, 3pi/2] (sin(2x/3) vanishes at both limits);
# options = +-k pairs: the identity's sign, the 1/2 of the identity dropped
Q('u5e11q2', L[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{\frac{3\pi}{2}}«0»\,dx=a\pi$ ، فإنّ قيمة الثابت $a$ هي:", (r'\sin^{2}\frac{x}{3}', sin(x/3)**2)),
  [O(r'\frac{3}{4}', R(3, 4)), O(r'-\frac{3}{4}', -R(3, 4)), O(r'\frac{3}{2}', R(3, 2)), O(r'-\frac{3}{2}', -R(3, 2))],
  r"$\sin^2\frac x3=\dfrac{1-\cos\frac{2x}{3}}{2}$ ، و $\displaystyle\int_0^{3\pi/2}\frac{1-\cos\frac{2x}{3}}{2}dx=\left[\frac x2-\frac34\sin\frac{2x}{3}\right]_0^{3\pi/2}=\frac{3\pi}{4}-\frac34\sin\pi=\frac{3\pi}{4}$ ، إذن $a=\frac34$",
  truth=ig(sin(x/3)**2, (x, 0, 3*pi/2))/pi),
# [p1] 2024s #6: P' = -0.42 e^(-0.06t), P(0) = 548 -> P(t); here growth (the area covered by a water plant, use 2: growth);
# options = decimal slip in 0.56/0.07 (8 vs 80) x constant adjusted with e^0 = 1 or taken as the initial value
IndexQ('u5e11q3', L[1], 'medium',
  F(r"في دراسة لنموّ نبتة مائية على سطح بِركة، تبيّن أنّ مساحة الجزء الذي تغطّيه النبتة $A(t)$ (بالمتر المربع) تتغيّر بمعدّل $A'(t)=«0»$ ، حيث $t$ الزمن بالأيام منذ بدء الدراسة. إذا كانت المساحة التي تغطّيها النبتة عند بدء الدراسة $100\ \text{m}^2$ ، فإنّ قاعدة الاقتران $A(t)$ هي:", (r'0.56e^{0.07t}', R(14, 25)*exp(R(7, 100)*t))),
  [O(r'A(t)=8e^{0.07t}+92', 8*exp(R(7, 100)*t)+92, 'eq'), O(r'A(t)=8e^{0.07t}+100', 8*exp(R(7, 100)*t)+100, 'eq'),
   O(r'A(t)=80e^{0.07t}+20', 80*exp(R(7, 100)*t)+20, 'eq'), O(r'A(t)=80e^{0.07t}+100', 80*exp(R(7, 100)*t)+100, 'eq')],
  r"$A(t)=\displaystyle\int0.56e^{0.07t}dt=\frac{0.56}{0.07}e^{0.07t}+C=8e^{0.07t}+C$ ، و $A(0)=8+C=100 \Rightarrow C=92$",
  truth=lambda vals: only(vals, lambda N_: ode_t_ok(N_, R(14, 25)*exp(R(7, 100)*t), 0, 100))),
# [m2] 2024 #6: displacement for v = 2cos(t/3) on [0, 2pi], the interval ending at a special angle (use 1); here 4cos(2t/3) on [0, pi]
# (the lower limit gives sin 0 = 0, as in the model); options = sign (the integral of cos taken as -sin) x special value (sin(2pi/3) taken as 1/2)
Q('u5e11q4', L[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»$ ، حيث $v$ السرعة بالمتر لكل ثانية، و $t$ الزمن بالثواني. إنّ إزاحة الجُسيم بالأمتار في الفترة $[0,\,\pi]$ هي:", (r'4\cos\frac{2t}{3}', 4*cos(2*t/3))),
  [O(r'3\sqrt{3}', 3*sqrt(3)), O(r'-3\sqrt{3}', -3*sqrt(3)), O('3', 3), O('-3', -3)],
  r"الإزاحة $=\displaystyle\int_0^{\pi}4\cos\frac{2t}{3}\,dt=\left[6\sin\frac{2t}{3}\right]_0^{\pi}=6\sin\frac{2\pi}{3}-6\sin0=6\times\frac{\sqrt3}{2}=3\sqrt3$",
  truth=ig(4*cos(2*t/3), (t, 0, pi))),
# [v2] 2024s #12: v-t graph, the start x = 3 given -> the total distance (a new shape: a plateau, a dip below the axis, a rise above it);
# options = distance, displacement, final position, the area above the axis only
Q('u5e11q5', L[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,6]$. إذا بدأ الجسم الحركة من $x=3$ عندما $t=0$ ، فإنّ المسافة التي قطعها الجسم في الفترة الزمنية المُعطاة هي:",
  [O('9', 9, units='m'), O('5', 5, units='m'), O('8', 8, units='m'), O('7', 7, units='m')],
  r"المساحة فوق محور $t$: $[0,2]$: $2+1=3$ ، و $[4,6]$: $\frac12(2)(4)=4$ ، المجموع $7$؛ وتحته: $[2,4]$: $\frac12(2)(2)=2$" "\n"
  r"المسافة $=7+2=9\ \text{m}$ (الموقع الابتدائي لا يدخل في المسافة)",
  truth=pw_integral(vt11, 0, 6, absolute=True), figure=figure('u5e11q5', vt_graph(vt11, 6, -2, 4), 4.2, 3.2)),
# [r4] 2023s #8: sin^2 x sin 2x; options = sign, sin <-> cos, a power-pattern filler (the integral of cos^4 x sin x)
Q('u5e11q6', L[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sin^{4}x\sin 2x', sin(x)**4*sin(2*x))),
  [A(r'\frac{\sin^{6}x}{3}+C', sin(x)**6/3), A(r'-\frac{\sin^{6}x}{3}+C', -sin(x)**6/3),
   A(r'\frac{\cos^{6}x}{3}+C', cos(x)**6/3), A(r'-\frac{\cos^{5}x}{5}+C', -cos(x)**5/5)],
  r"$\sin2x=2\sin x\cos x$ ، فالمقدار $=2\sin^5x\cos x$ ، و $u=\sin x \Rightarrow du=\cos x\,dx$: $\displaystyle\int2u^5du=\frac{u^6}{3}+C=\frac{\sin^6x}{3}+C$",
  truth=sin(x)**4*sin(2*x)),
# [d3] 2025 #6: sqrt(x^2 - x^4) on [-1, 0] (|x| = -x), then u = 1 - x^2; options = sign (|x| taken as x) x the 1/2 kept or lost
Q('u5e11q7', L[2], 'hard',
  F(r"قيمة: $\displaystyle\int_{-4}^{0}«0»\,dx$ هي:", (r'\sqrt{16x^{2}-x^{4}}', sqrt(16*x**2-x**4))),
  [O(r'\frac{64}{3}', R(64, 3)), O(r'-\frac{64}{3}', -R(64, 3)), O(r'\frac{128}{3}', R(128, 3)), O(r'-\frac{128}{3}', -R(128, 3))],
  r"$\sqrt{16x^2-x^4}=|x|\sqrt{16-x^2}=-x\sqrt{16-x^2}$ في $[-4,0]$ ، و $u=16-x^2$ ، $-x\,dx=\frac12du$ ، والحدود من $0$ إلى $16$" "\n"
  r"$\displaystyle\frac12\int_0^{16}u^{\frac12}du=\frac13\left[u^{\frac32}\right]_0^{16}=\frac{64}{3}$",
  truth=num(Integral(sqrt(16*x**2-x**4), (x, -4, 0)))),
# [f3] 2025 #10: 1/(x^2 (x - 1)) (use 1: x^2 (x - c)); options = which log carries the minus x sign of the 3/x term
Q('u5e11q8', L[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{9}{x^{2}(x-3)}', 9/(x**2*(x-3)))),
  [A(r'\ln\left|x-3\right|-\ln\left|x\right|+\frac{3}{x}+C', log(x-3)-log(x)+3/x), A(r'\ln\left|x-3\right|-\ln\left|x\right|-\frac{3}{x}+C', log(x-3)-log(x)-3/x),
   A(r'\ln\left|x\right|-\ln\left|x-3\right|+\frac{3}{x}+C', log(x)-log(x-3)+3/x), A(r'\ln\left|x\right|-\ln\left|x-3\right|-\frac{3}{x}+C', log(x)-log(x-3)-3/x)],
  r"$\dfrac{9}{x^2(x-3)}=\dfrac Ax+\dfrac{B}{x^2}+\dfrac{D}{x-3}$: عند $x=0$: $9=-3B \Rightarrow B=-3$ ، عند $x=3$: $9=9D \Rightarrow D=1$ ، ومعامل $x^2$: $A+D=0 \Rightarrow A=-1$" "\n"
  r"$\displaystyle\int\left(-\frac1x-\frac{3}{x^2}+\frac{1}{x-3}\right)dx=-\ln|x|+\frac3x+\ln|x-3|+C$",
  truth=9/(x**2*(x-3))),
# [h3] 2023s #9: integral from 1 to 2 of ln x^2 by parts; options = the factor 4 on the first term only, the lower-limit value forgotten, added
Q('u5e11q9', L[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{1}^{2}«0»\,dx$ هي:", (r'\ln x^{4}', log(x**4))),
  [O(r'8\ln 2-4', 8*log(2)-4), O(r'8\ln 2-1', 8*log(2)-1), O(r'8\ln 2-8', 8*log(2)-8), O(r'8\ln 2-12', 8*log(2)-12)],
  r"$\ln x^4=4\ln x$ ، وبالأجزاء $\displaystyle\int\ln x\,dx=x\ln x-x$ ، إذن القيمة $4\big[x\ln x-x\big]_1^2=4\big[(2\ln2-2)-(0-1)\big]=8\ln2-4$",
  truth=ig(log(x**4), (x, 1, 2))),
# [a1] 2026r #6: shaded area under 5/x from 1 to a equals 15 (figure, use 2) -> a;
# options = powers of e: the coefficient as the exponent, ln 1 taken as 1, the area as the exponent (not divided by 2)
Q('u5e11q10', L[5], 'easy',
  F(r"يُبيّن التمثيل البياني الآتي مُنحنى الاقتران: $f(x)=«0»\ ,\ x\neq 0$ . إذا كانت مساحة المنطقة المُظلَّلة هي $8$ وحدات مربعة، فإنّ قيمة الثابت $a$ هي:", (r'\frac{2}{x}', 2/x)),
  [O(r'e^{4}', E**4), O(r'e^{2}', E**2), O(r'e^{5}', E**5), O(r'e^{8}', E**8)],
  r"$\displaystyle\int_1^a\frac2x\,dx=2\big[\ln x\big]_1^a=2\ln a-2\ln1=2\ln a$ ، و $2\ln a=8 \Rightarrow \ln a=4 \Rightarrow a=e^4$",
  truth=lambda: solve(ig(2/x, (x, 1, ap)) - 8, ap)[0],
  figure=figure('u5e11q10', kx_fig(2/x, 1, 4.6, (-0.5, 6.4), (-0.5, 3.4), {0: '$0$', 1: '$1$', 4.6: '$a$'}, (1.55, 1.75, r'$f(x)=\frac{2}{x}$')), 3.8, 2.8)),
# [a8] E (expected; essays 2023s Q2b, 2025s Q2b), template 2026 #35: the area between two curves from their formulas, no figure
# (the intersections found first; use 1: two parabolas); options = the curves subtracted in the wrong order (negative),
# the intersection equation solved with the signs swapped (the integral on [-2, 1]), the lower curve not subtracted
Q('u5e11q11', L[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ (بالوحدات المربعة) هي:", (r'4-x^{2}', 4-x**2), (r'2x^{2}-3x-2', 2*x**2-3*x-2)),
  [O(r'\frac{27}{2}', R(27, 2)), O(r'-\frac{27}{2}', -R(27, 2)), O(r'\frac{9}{2}', R(9, 2)), O('9', 9)],
  r"التقاطع: $4-x^2=2x^2-3x-2 \Rightarrow 3x^2-3x-6=0 \Rightarrow x^2-x-2=0 \Rightarrow (x-2)(x+1)=0 \Rightarrow x=-1,\ x=2$ ، و $f\ge g$ بينهما" "\n"
  r"$\displaystyle\int_{-1}^{2}\left(6+3x-3x^2\right)dx=\left[6x+\frac{3x^2}{2}-x^3\right]_{-1}^{2}=10+\frac72=\frac{27}{2}$",
  truth=Abs(ig((4-x**2)-(2*x**2-3*x-2), (x, *sorted(solve(Eq(4-x**2, 2*x**2-3*x-2), x)))))),
# [e3] 2023s #13: dy/dx = tan x - x e^(-x^2) through (0, 0) (use 2: trig + an f' e^f term); here cot x - e^(cos x) sin x through (pi/2, 0);
# options = sign of the ln term x sign of the constant (one option also flips the exponential term, as the model)
IndexQ('u5e11q12', L[6], 'easy',
  F(r"إذا كانت: $\dfrac{dy}{dx}=«0»$ ، فإنّ الحلّ الخاص الذي يُحقّق النقطة $\left(\frac{\pi}{2},\,0\right)$ هو:", (r'\cot x-e^{\cos x}\sin x', cot(x)-exp(cos(x))*sin(x))),
  [O(r'y=\ln\left|\sin x\right|+e^{\cos x}-1', log(sin(x))+exp(cos(x))-1, 'eq'), O(r'y=-\ln\left|\sin x\right|+e^{\cos x}-1', -log(sin(x))+exp(cos(x))-1, 'eq'),
   O(r'y=\ln\left|\sin x\right|+e^{\cos x}+1', log(sin(x))+exp(cos(x))+1, 'eq'), O(r'y=-\ln\left|\sin x\right|-e^{\cos x}+1', -log(sin(x))-exp(cos(x))+1, 'eq')],
  r"$y=\displaystyle\int\left(\cot x-e^{\cos x}\sin x\right)dx=\ln|\sin x|+e^{\cos x}+C$ ، وعند $\left(\frac{\pi}{2},0\right)$: $0=0+e^0+C=1+C \Rightarrow C=-1$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, cot(x)-exp(cos(x))*sin(x), pi/2, 0))),
]

# ============================================================== Exam 12
vt12 = [(0, 2), (2, 4), (5, -2), (6, -2)]
E12 = [
# [x2] 2026r #1: integral of 2e^(4x) + 2^(4x) (one chain factor); options = coefficient 9/3 kept or the 9 lost x chain factor 3 divided
# under 7^(3x) or not (ln 7 in all four)
Q('u5e12q1', L[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'9e^{3x}+7^{3x}', 9*exp(3*x)+7**(3*x))),
  [A(r'3e^{3x}+\frac{7^{3x}}{3\ln 7}+C', 3*exp(3*x)+7**(3*x)/(3*log(7))), A(r'3e^{3x}+\frac{7^{3x}}{\ln 7}+C', 3*exp(3*x)+7**(3*x)/log(7)),
   A(r'\frac{e^{3x}}{3}+\frac{7^{3x}}{3\ln 7}+C', exp(3*x)/3+7**(3*x)/(3*log(7))), A(r'\frac{e^{3x}}{3}+\frac{7^{3x}}{\ln 7}+C', exp(3*x)/3+7**(3*x)/log(7))],
  r"$\displaystyle\int9e^{3x}dx=\frac93e^{3x}=3e^{3x}$ ، و $\displaystyle\int7^{3x}dx=\frac{7^{3x}}{3\ln7}$ ، إذن الناتج $3e^{3x}+\dfrac{7^{3x}}{3\ln7}+C$",
  truth=9*exp(3*x)+7**(3*x)),
# [g3] 2025 #4: integral from a to 2a of (x + 1)/x = ln 6 -> a; here (x - 2)/x = ln 3 (the log term subtracted);
# options = 2x2: a vs 3a (the lower limit added in [x]) x ln 3 + ln 4 taken as ln(3 + 4)
Q('u5e12q2', L[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{a}^{2a}«0»\,dx=\ln 3$ ، حيث $a>0$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{x-2}{x}', (x-2)/x)),
  [O(r'\ln 12', log(12)), O(r'\ln 7', log(7)), O(r'\frac{\ln 12}{3}', log(12)/3), O(r'\frac{\ln 7}{3}', log(7)/3)],
  r"$\displaystyle\int_a^{2a}\left(1-\frac2x\right)dx=\big[x-2\ln x\big]_a^{2a}=(2a-a)-2(\ln2a-\ln a)=a-2\ln2=a-\ln4$" "\n"
  r"$a-\ln4=\ln3 \Rightarrow a=\ln3+\ln4=\ln12$",
  truth=lambda: solve(expand_log(ig((x-2)/x, (x, ap, 2*ap)), force=True) - log(3), ap)[0]),
# [p1] 2024s #6: P' = -0.42 e^(-0.06t), P(0) = 548 -> P(t) (use 1: decay; the temperature of a cooling cup of tea);
# options = decimal slip in 4.5/0.09 (50 vs 5) x constant adjusted with e^0 = 1 or taken as the initial value
IndexQ('u5e12q3', L[1], 'medium',
  F(r"في دراسة لتبريد كوب من الشاي، تبيّن أنّ درجة حرارة الشاي $T(t)$ (بالسلسيوس) تتغيّر بمعدّل $T'(t)=«0»$ ، حيث $t$ الزمن بالدقائق منذ بدء الدراسة. إذا كانت درجة حرارة الشاي عند بدء الدراسة $75^{\circ}\text{C}$ ، فإنّ قاعدة الاقتران $T(t)$ هي:", (r'-4.5e^{-0.09t}', -R(9, 2)*exp(-R(9, 100)*t))),
  [O(r'T(t)=50e^{-0.09t}+25', 50*exp(-R(9, 100)*t)+25, 'eq'), O(r'T(t)=50e^{-0.09t}+75', 50*exp(-R(9, 100)*t)+75, 'eq'),
   O(r'T(t)=5e^{-0.09t}+70', 5*exp(-R(9, 100)*t)+70, 'eq'), O(r'T(t)=5e^{-0.09t}+75', 5*exp(-R(9, 100)*t)+75, 'eq')],
  r"$T(t)=\displaystyle\int-4.5e^{-0.09t}dt=\frac{-4.5}{-0.09}e^{-0.09t}+C=50e^{-0.09t}+C$ ، و $T(0)=50+C=75 \Rightarrow C=25$",
  truth=lambda vals: only(vals, lambda N_: ode_t_ok(N_, -R(9, 2)*exp(-R(9, 100)*t), 0, 75))),
# [m1] 2026r #5: total distance for v = 2cos t on [0, 3pi/2] (one interior zero, use 1); here A cos(t/k);
# options = a list: the displacement (also the first stretch), the stretch after the turn only, the coefficient 5 dropped
Q('u5e12q4', L[1], 'medium',
  F(r"إذا تحرّك جُسيم في مسار مستقيم، وكانت سرعته تُعطى بالاقتران: $v(t)=«0»$ ، حيث $v$ سرعته بالمتر لكل ثانية، و $t$ الزمن بالثواني، فإنّ المسافة الكلية بالأمتار التي قطعها الجُسيم في الفترة $[0,\,3\pi]$ هي:", (r'5\cos\frac{t}{2}', 5*cos(t/2))),
  [O('30', 30), O('10', 10), O('20', 20), O('6', 6)],
  r"$v=0$ عند $\frac t2=\frac{\pi}{2}$ أي $t=\pi$ ، و $\displaystyle\int_0^{\pi}5\cos\frac t2\,dt=\left[10\sin\frac t2\right]_0^{\pi}=10$ ، $\displaystyle\int_{\pi}^{3\pi}5\cos\frac t2\,dt=-10-10=-20$" "\n"
  r"المسافة $=10+20=30\ \text{m}$",
  truth=ig(5*cos(t/2), (t, 0, pi)) + Abs(ig(5*cos(t/2), (t, pi, 3*pi)))),
# [v2] 2024s #12: v-t graph, the start x = 2 given -> the total distance (a new shape: rising from v = 2, a long fall through the axis,
# a short stretch below it); options = distance, displacement, final position, the area above the axis only
Q('u5e12q5', L[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,6]$. إذا بدأ الجسم الحركة من $x=2$ عندما $t=0$ ، فإنّ المسافة التي قطعها الجسم في الفترة الزمنية المُعطاة هي:",
  [O('13', 13, units='m'), O('7', 7, units='m'), O('9', 9, units='m'), O('10', 10, units='m')],
  r"المساحة فوق محور $t$: $[0,2]$: $\frac{2+4}{2}\times2=6$ ، و $[2,4]$: $\frac12(2)(4)=4$ ، المجموع $10$؛ وتحته: $[4,5]$: $1$ ، و $[5,6]$: $2$ ، المجموع $3$" "\n"
  r"المسافة $=10+3=13\ \text{m}$ (الموقع الابتدائي لا يدخل في المسافة)",
  truth=pw_integral(vt12, 0, 6, absolute=True), figure=figure('u5e12q5', vt_graph(vt12, 6, -2, 4), 4.2, 3.2)),
# [l2] 2023s #7: (1 - 2x) times a cube root of (x^2 - x) (the given factor is -f'); here (2x - 4) times a square root of (4x - x^2);
# options = sign (the given factor taken as +du) x root index and power swapped
Q('u5e12q6', L[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'(2x-4)\sqrt{4x-x^{2}}', (2*x-4)*sqrt(4*x-x**2))),
  [A(r'-\frac{2\sqrt{(4x-x^{2})^{3}}}{3}+C', -R(2, 3)*sqrt((4*x-x**2)**3)), A(r'\frac{2\sqrt{(4x-x^{2})^{3}}}{3}+C', R(2, 3)*sqrt((4*x-x**2)**3)),
   A(r'-\frac{2\sqrt[3]{(4x-x^{2})^{2}}}{3}+C', -R(2, 3)*cbrt((4*x-x**2)**2)), A(r'\frac{2\sqrt[3]{(4x-x^{2})^{2}}}{3}+C', R(2, 3)*cbrt((4*x-x**2)**2))],
  r"$u=4x-x^2 \Rightarrow du=(4-2x)\,dx=-(2x-4)\,dx$: $\displaystyle-\int u^{\frac12}du=-\frac23u^{\frac32}+C=-\frac{2\sqrt{(4x-x^2)^3}}{3}+C$",
  truth=(2*x-4)*sqrt(4*x-x**2)),
# [d2] 2024 #8: integral from 0 to 1 of 20x(1 - x)^3 by u = 1 - x; here x(2 - x)^3 on [0, 2] by u = 2 - x;
# options = sign (dx = -du with the limits not handled) x x = 2 - u vs 2 + u
Q('u5e12q7', L[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{2}«0»\,dx$ هي:", (r'5x(2-x)^{3}', 5*x*(2-x)**3)),
  [O('8', 8), O('-8', -8), O('72', 72), O('-72', -72)],
  r"$u=2-x$ ، $x=2-u$ ، $dx=-du$ ، والحدود: $x=0\to u=2$ ، $x=2\to u=0$" "\n"
  r"$\displaystyle\int_2^0-5(2-u)u^3du=5\int_0^2\left(2u^3-u^4\right)du=5\left[\frac{u^4}{2}-\frac{u^5}{5}\right]_0^2=5\left(8-\frac{32}{5}\right)=8$",
  truth=ig(5*x*(2-x)**3, (x, 0, 2))),
# [f2] 2024 #9: 4/((x - 2)(x + 2)) (use 2: the fake ln of the denominator among the options); options = B's sign slip (the sum of the logs),
# ln of the expanded denominator times 3 or times 3/2 (as if the numerator were its derivative)
Q('u5e12q8', L[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3}{(x+1)(x+4)}', 3/((x+1)*(x+4)))),
  [A(r'\ln\left|x+1\right|-\ln\left|x+4\right|+C', log(x+1)-log(x+4)), A(r'\ln\left|x+1\right|+\ln\left|x+4\right|+C', log(x+1)+log(x+4)),
   A(r'3\ln\left|x^{2}+5x+4\right|+C', 3*log(x**2+5*x+4)), A(r'\frac{3}{2}\ln\left|x^{2}+5x+4\right|+C', R(3, 2)*log(x**2+5*x+4))],
  r"$\dfrac{3}{(x+1)(x+4)}=\dfrac{A}{x+1}+\dfrac{B}{x+4}$ ، عند $x=-1$: $3=3A \Rightarrow A=1$ ، عند $x=-4$: $3=-3B \Rightarrow B=-1$" "\n"
  r"$\displaystyle\int\left(\frac{1}{x+1}-\frac{1}{x+4}\right)dx=\ln|x+1|-\ln|x+4|+C$",
  truth=3/((x+1)*(x+4))),
# [h1] 2026 #34: sec^2(sqrt x) by u = sqrt x then parts (use 2: an exponential of sqrt x; e^(sqrt x) itself is n5q12, so e^(-sqrt x));
# options = the signs of the two terms
Q('u5e12q9', L[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'e^{-\sqrt{x}}', exp(-sqrt(x)))),
  [A(r'-2\sqrt{x}\,e^{-\sqrt{x}}-2e^{-\sqrt{x}}+C', -2*sqrt(x)*exp(-sqrt(x))-2*exp(-sqrt(x))), A(r'2\sqrt{x}\,e^{-\sqrt{x}}-2e^{-\sqrt{x}}+C', 2*sqrt(x)*exp(-sqrt(x))-2*exp(-sqrt(x))),
   A(r'-2\sqrt{x}\,e^{-\sqrt{x}}+2e^{-\sqrt{x}}+C', -2*sqrt(x)*exp(-sqrt(x))+2*exp(-sqrt(x))), A(r'2\sqrt{x}\,e^{-\sqrt{x}}+2e^{-\sqrt{x}}+C', 2*sqrt(x)*exp(-sqrt(x))+2*exp(-sqrt(x)))],
  r"$u=\sqrt x \Rightarrow x=u^2$ ، $dx=2u\,du$: $\displaystyle\int2ue^{-u}du$ ، وبالأجزاء: $-2ue^{-u}+\int2e^{-u}du=-2ue^{-u}-2e^{-u}+C$" "\n"
  r"$=-2\sqrt x\,e^{-\sqrt x}-2e^{-\sqrt x}+C$",
  truth=exp(-sqrt(x))),
# [a1] 2026 #35: area under 4/x from 1 to a equals 12 (stem only, use 1) -> a;
# options = powers of e: ln 1 taken as 1, the coefficient as the exponent, the area as the exponent (not divided by 7)
Q('u5e12q10', L[5], 'easy',
  F(r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»\ ,\ x\neq 0$ والمحور $x$ والمستقيمين: $x=1\ ,\ x=a$ تساوي $21$ وحدة مربعة، فإنّ قيمة الثابت $a$ ، حيث $a>1$ هي:", (r'\frac{7}{x}', 7/x)),
  [O(r'e^{3}', E**3), O(r'e^{4}', E**4), O(r'e^{7}', E**7), O(r'e^{21}', E**21)],
  r"$\displaystyle\int_1^a\frac7x\,dx=7\big[\ln x\big]_1^a=7\ln a-7\ln1=7\ln a$ ، و $7\ln a=21 \Rightarrow \ln a=3 \Rightarrow a=e^3$",
  truth=lambda: solve(ig(7/x, (x, 1, ap)) - 21, ap)[0]),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36: washers from a figure (use 1: a line and a parabola
# that touches the x-axis); options = pi times the integral of (f - g)^2, pi forgotten, the subtraction in the wrong order
Q('u5e12q11', L[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'x+1', x+1), (r'(x-1)^{2}', (x-1)**2)),
  [O(r'\frac{72\pi}{5}', 72*pi/5), O(r'\frac{81\pi}{10}', 81*pi/10), O(r'\frac{72}{5}', R(72, 5)), O(r'-\frac{72\pi}{5}', -72*pi/5)],
  r"التقاطع: $x+1=(x-1)^2 \Rightarrow x^2-3x=0 \Rightarrow x=0,\ x=3$ ، وفي $[0,3]$: $x+1\ge(x-1)^2\ge0$" "\n"
  r"$\displaystyle V=\pi\int_0^3\left((x+1)^2-(x-1)^4\right)dx=\pi\left[\frac{(x+1)^3}{3}-\frac{(x-1)^5}{5}\right]_0^3=\pi\left(21-\frac{33}{5}\right)=\frac{72\pi}{5}$",
  truth=pi*ig((x+1)**2-((x-1)**2)**2, (x, *sorted(solve(Eq(x+1, (x-1)**2), x)))),
  figure=figure('u5e12q11', bare(region(x+1, (x-1)**2, 0, 3, (-0.7, 3.7), (-0.7, 5.2), [(3.15, 3.55, r'$f(x)$', '#1f5fbf'), (2.45, 0.75, r'$g(x)$', '#d04a1a')])), 3.6, 3.2)),
# [e6] 2025s #12: x dy/dx = sqrt(y) (3x + 1) through (1, 1); here sqrt(y) (4x - 1) through (1, 9);
# options = 2 sqrt y vs sqrt y (each constant fitted to the point) x sign of the constant
IndexQ('u5e12q12', L[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $x\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(1,\,9)$ هو:", (r'\sqrt{y}\,(4x-1)', sqrt(y)*(4*x-1))),
  [O(r'2\sqrt{y}=4x-\ln|x|+2', 2*sqrt(y)-4*x+log(x)-2, 'rel'), O(r'2\sqrt{y}=4x-\ln|x|-2', 2*sqrt(y)-4*x+log(x)+2, 'rel'),
   O(r'\sqrt{y}=4x-\ln|x|-1', sqrt(y)-4*x+log(x)+1, 'rel'), O(r'\sqrt{y}=4x-\ln|x|+1', sqrt(y)-4*x+log(x)-1, 'rel')],
  r"$\dfrac{dy}{\sqrt y}=\dfrac{4x-1}{x}\,dx=\left(4-\dfrac1x\right)dx \Rightarrow 2\sqrt y=4x-\ln|x|+C$ ، وعند $(1,9)$: $6=4-0+C \Rightarrow C=2$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, sqrt(y)*(4*x-1)/x, 1, 9))),
]

# ============================================================== Exam 13
E13 = [
# [t1] 2026 #26: integral of cot(x/2) (use 1: tan(x/k)); options = ln|sin| vs -ln|cos| (the cot and tan antiderivatives swapped)
# x coefficient 5 (divided by the inner 1/5) vs 1/5 (chain factor multiplied)
Q('u5e13q1', L[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\tan\frac{x}{5}', tan(x/5))),
  [A(r'-5\ln\left|\cos\frac{x}{5}\right|+C', -5*log(cos(x/5))), A(r'5\ln\left|\sin\frac{x}{5}\right|+C', 5*log(sin(x/5))),
   A(r'-\frac{1}{5}\ln\left|\cos\frac{x}{5}\right|+C', -log(cos(x/5))/5), A(r'\frac{1}{5}\ln\left|\sin\frac{x}{5}\right|+C', log(sin(x/5))/5)],
  r"$\displaystyle\int\tan\frac x5\,dx=\int\frac{\sin\frac x5}{\cos\frac x5}dx=-5\ln\left|\cos\frac x5\right|+C$ (نقسم على معامل $x$ وهو $\frac15$)",
  truth=tan(x/5)),
# [x1] 2026 #27: integral of 2^(2x+2)/ln 2; options = exponent with the chain factor absorbed (5^(5x+2)/5 = 5^(5x+1)) or not
# x (ln 5)^2 vs ln 5
Q('u5e13q2', L[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{5^{5x+2}}{\ln 5}', 5**(5*x+2)/log(5))),
  [A(r'\frac{5^{5x+1}}{(\ln 5)^{2}}+C', 5**(5*x+1)/log(5)**2), A(r'\frac{5^{5x+2}}{(\ln 5)^{2}}+C', 5**(5*x+2)/log(5)**2),
   A(r'\frac{5^{5x+1}}{\ln 5}+C', 5**(5*x+1)/log(5)), A(r'\frac{5^{5x+2}}{\ln 5}+C', 5**(5*x+2)/log(5))],
  r"$\displaystyle\frac{1}{\ln5}\int5^{5x+2}dx=\frac{1}{\ln5}\times\frac{5^{5x+2}}{5\ln5}$ ، و $\dfrac{5^{5x+2}}{5}=5^{5x+1}$ ، إذن الناتج $\dfrac{5^{5x+1}}{(\ln5)^2}+C$",
  truth=5**(5*x+2)/log(5)),
# [b2] 2024 #4: integral from 0 to 4 of |x - 2| + 1 read from its graph; here |x + 1| + 2 on [-3, 1];
# options = list: the +2 not integrated, the 2 added once, the absolute value dropped
Q('u5e13q3', L[1], 'medium',
  F(r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى الاقتران: $f(x)=«0»$ ، فإنّ قيمة $\displaystyle\int_{-3}^{1}f(x)\,dx$ هي:", (r'\left|x+1\right|+2', Abs(x+1)+2)),
  [O('12', 12), O('4', 4), O('6', 6), O('8', 8)],
  r"المنطقة تحت المنحنى من $-3$ إلى $1$ شبها منحرف متطابقان (الرأس عند $x=-1$): كل منهما $\frac{4+2}{2}\times2=6$ ، والمجموع $12$" "\n"
  r"أو: $\displaystyle\int_{-3}^{1}|x+1|\,dx+\int_{-3}^{1}2\,dx=(2+2)+8=12$",
  truth=num(Integral(Abs(x+1)+2, (x, -3, 1))),
  figure=figure('u5e13q3', abs_fig(-1, 2, (-3.7, 1.7), (-4.6, 2.7), (-0.6, 5.6), [-4, -3, -2, -1, 1, 2], [1, 2, 3, 4, 5], (0.75, 2.6)), 3.8, 3.2)),
# [g2] 2024 #3: integral from 0 to a of 1/(a + x/2), the parameter cancels; here 1/(a + x/3) on [0, 3a];
# options = two constants (right, chain factor 3 forgotten) and two expressions in a (the lower-limit value alone, the upper-limit value alone)
Q('u5e13q4', L[1], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{3a}«0»\,dx\ ,\ a>0$ ، هي:", (r'\frac{1}{a+\frac{x}{3}}', 1/(a+x/3))),
  [O(r'\ln 8', log(8)), O(r'\ln 2', log(2)), O(r'\ln a^{3}', log(a**3)), O(r'\ln 8a^{3}', log(8*a**3))],
  r"$\displaystyle\int\frac{1}{a+\frac x3}dx=3\ln\left(a+\frac x3\right)$ ، و $\left[3\ln\left(a+\frac x3\right)\right]_0^{3a}=3\ln2a-3\ln a=3\ln2=\ln8$",
  truth=simplify(ig(1/(ap+x/3), (x, 0, 3*ap)))),
# [m3] 2023s #6: displacement for v = 12t - 3t^2 on [0, 6] (here the particle does not return to its start);
# options as the model: v(T) evaluated, -v(T), v'(T) (the acceleration), the right displacement
Q('u5e13q5', L[1], 'easy',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته المتجهة بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ السرعة المتجهة بالمتر لكل ثانية. فإنّ إزاحة الجُسيم بالأمتار في الفترة $[0,\,6]$ تساوي:", (r'9-t^{2}', 9-t**2)),
  [O('-18', -18), O('-27', -27), O('27', 27), O('-12', -12)],
  r"الإزاحة $=\displaystyle\int_0^6\left(9-t^2\right)dt=\left[9t-\frac{t^3}{3}\right]_0^6=54-72=-18\ \text{m}$",
  truth=ig(9-t**2, (t, 0, 6))),
# [q3] 2025s #8: (x^2 - 2x + 1)^3/x^8 = (1 - 1/x)^6/x^2, u = 1 - 1/x; here k = 4 with the plus sign (k = 2 is n10q6):
# (x^2 + 2x + 1)^4/x^10 = (1 + 1/x)^8/x^2, u = 1 + 1/x (du = -dx/x^2); options = sign (du) x power raised (9) or not (8)
Q('u5e13q6', L[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{(x^{2}+2x+1)^{4}}{x^{10}}', (x**2+2*x+1)**4/x**10)),
  [A(r'-\frac{1}{9}\left(1+\frac{1}{x}\right)^{9}+C', -(1+1/x)**9/9), A(r'\frac{1}{9}\left(1+\frac{1}{x}\right)^{9}+C', (1+1/x)**9/9),
   A(r'-\frac{1}{8}\left(1+\frac{1}{x}\right)^{8}+C', -(1+1/x)**8/8), A(r'\frac{1}{8}\left(1+\frac{1}{x}\right)^{8}+C', (1+1/x)**8/8)],
  r"$(x^2+2x+1)^4=(x+1)^8$ ، و $\dfrac{(x+1)^8}{x^{10}}=\left(\dfrac{x+1}{x}\right)^8\dfrac{1}{x^2}=\left(1+\dfrac1x\right)^8\dfrac{1}{x^2}$" "\n"
  r"$u=1+\frac1x \Rightarrow du=-\frac{1}{x^2}dx$: $\displaystyle-\int u^8du=-\frac{u^9}{9}+C=-\frac19\left(1+\frac1x\right)^9+C$",
  truth=(x**2+2*x+1)**4/x**10),
# [l4] 2024s #9: e^x/(1 - e^x)^3; here e^(-x)/(2 + e^(-x))^3 (du = -e^(-x) dx); options = sign of du x divided vs multiplied by the new power -2
Q('u5e13q7', L[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{e^{-x}}{(2+e^{-x})^{3}}', exp(-x)/(2+exp(-x))**3)),
  [A(r'\frac{1}{2(2+e^{-x})^{2}}+C', 1/(2*(2+exp(-x))**2)), A(r'\frac{-1}{2(2+e^{-x})^{2}}+C', -1/(2*(2+exp(-x))**2)),
   A(r'\frac{2}{(2+e^{-x})^{2}}+C', 2/(2+exp(-x))**2), A(r'\frac{-2}{(2+e^{-x})^{2}}+C', -2/(2+exp(-x))**2)],
  r"$u=2+e^{-x} \Rightarrow du=-e^{-x}dx$: $\displaystyle-\int u^{-3}du=-\frac{u^{-2}}{-2}+C=\frac{1}{2(2+e^{-x})^2}+C$",
  truth=exp(-x)/(2+exp(-x))**3),
# [f2] 2024s #11: (2x + 1)/(x - x^2), a factor 1 - x (use 1: here 3 - x); options = constants swapped x sign of the second
# (the chain factor -1 of the integral of 1/(3 - x) forgotten)
Q('u5e13q8', L[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x+6}{3x-x^{2}}', (x+6)/(3*x-x**2))),
  [A(r'2\ln\left|x\right|-3\ln\left|3-x\right|+C', 2*log(x)-3*log(3-x)), A(r'2\ln\left|x\right|+3\ln\left|3-x\right|+C', 2*log(x)+3*log(3-x)),
   A(r'3\ln\left|x\right|-2\ln\left|3-x\right|+C', 3*log(x)-2*log(3-x)), A(r'3\ln\left|x\right|+2\ln\left|3-x\right|+C', 3*log(x)+2*log(3-x))],
  r"$\dfrac{x+6}{x(3-x)}=\dfrac Ax+\dfrac{B}{3-x}$ ، عند $x=0$: $6=3A \Rightarrow A=2$ ، عند $x=3$: $9=3B \Rightarrow B=3$" "\n"
  r"$\displaystyle\int\frac{3}{3-x}dx=-3\ln|3-x|$ ، إذن الناتج $2\ln|x|-3\ln|3-x|+C$",
  truth=(x+6)/(3*x-x**2)),
# [h5] 2023s #10: x csc^2 x by parts (the second integral is the integral of cot); here 3x csc^2 x (x sec^2 x is u5e1q9,
# x csc^2 2x is n7q13); options = the model's grid: ln|sin| vs ln|cos| (the tan/cot rules swapped) x sign of v (v = +cot x:
# one option carries both slips through, one flips only the first term)
Q('u5e13q9', L[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'3x\csc^{2}x', 3*x*csc(x)**2)),
  [A(r'-3x\cot x+3\ln\left|\sin x\right|+C', -3*x*cot(x)+3*log(sin(x))), A(r'-3x\cot x+3\ln\left|\cos x\right|+C', -3*x*cot(x)+3*log(cos(x))),
   A(r'3x\cot x-3\ln\left|\cos x\right|+C', 3*x*cot(x)-3*log(cos(x))), A(r'3x\cot x+3\ln\left|\sin x\right|+C', 3*x*cot(x)+3*log(sin(x)))],
  r"بالأجزاء: $u=3x$ ، $dv=\csc^2x\,dx \Rightarrow v=-\cot x$: $\displaystyle-3x\cot x+\int3\cot x\,dx=-3x\cot x+3\ln|\sin x|+C$",
  truth=3*x*csc(x)**2),
# [a4] 2025s #3: area under x(2 - x)^2 between its zeros (figure without numbers); here x(1 - x)^2;
# options = the reciprocal of the answer and two expansion slips ((1 - x)^2 taken as 1 - x^2, or as 1 + x^2)
Q('u5e13q10', L[5], 'medium',
  F(r"إذا كان الاقتران المُبيّن مُنحناه في الشكل الآتي هو: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'x(1-x)^{2}', x*(1-x)**2)),
  [O(r'\frac{1}{12}', R(1, 12)), O('12', 12), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{3}{4}', R(3, 4))],
  r"المنحنى يقطع المحور $x$ عند $x=0$ ويمسّه عند $x=1$ ، و $x(1-x)^2=x-2x^2+x^3$" "\n"
  r"$\displaystyle\int_0^1\left(x-2x^2+x^3\right)dx=\left[\frac{x^2}{2}-\frac{2x^3}{3}+\frac{x^4}{4}\right]_0^1=\frac12-\frac23+\frac14=\frac{1}{12}$",
  truth=ig(x*(1-x)**2, (x, 0, 1)),
  figure=figure('u5e13q10', bare(region(x*(1-x)**2, 0*x, 0, 1, (-0.3, 1.42), (-0.09, 0.27), [(0.5, 0.19, r'$f(x)$', '#1f5fbf')])), 3.6, 3.0)),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36: washers from a figure (use 3: a line and a cubic,
# the region in the first quadrant); options = pi times the integral of (f - g)^2, pi forgotten, the subtraction in the wrong order
Q('u5e13q11', L[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'x', x), (r'x^{3}', x**3)),
  [O(r'\frac{4\pi}{21}', 4*pi/21), O(r'\frac{8\pi}{105}', 8*pi/105), O(r'\frac{4}{21}', R(4, 21)), O(r'-\frac{4\pi}{21}', -4*pi/21)],
  r"التقاطع: $x=x^3 \Rightarrow x(x-1)(x+1)=0$ ، والمنطقة المظلّلة في الربع الأول بين $x=0$ و $x=1$ ، وفيها $x\ge x^3\ge0$" "\n"
  r"$\displaystyle V=\pi\int_0^1\left(x^2-x^6\right)dx=\pi\left[\frac{x^3}{3}-\frac{x^7}{7}\right]_0^1=\pi\left(\frac13-\frac17\right)=\frac{4\pi}{21}$",
  truth=pi*ig(x**2-(x**3)**2, (x, 0, max(s_ for s_ in solve(Eq(x, x**3), x)))),
  figure=figure('u5e13q11', bare(region(x, x**3, 0, 1, (-0.4, 1.45), (-0.4, 1.5), [(1.1, 0.95, r'$f(x)$', '#1f5fbf'), (0.72, 0.12, r'$g(x)$', '#d04a1a')])), 3.4, 3.2)),
# [e1] 2026 #37: dy/dx = 1/(sin^2 x cos^2 y) (use 2: sin^2 y on the y side; 1/(cos^2 x sin^2 y) is u5e5q12 and 1/(sin^2 x sin^2 y) is n6q16,
# so the x side is sec x tan x); options = 1/4 vs 1/2 on sin 2y (the chain factor 1/2 of the integral of cos 2y forgotten)
# x the sign of the sin 2y term (the cos^2 power-reduction formula used for sin^2)
IndexQ('u5e13q12', L[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ هو:", (r'\frac{\sec x\tan x}{\sin^{2}y}', sec(x)*tan(x)/sin(y)**2)),
  [O(r'\frac{1}{2}y-\frac{1}{4}\sin 2y=\sec x+C', y/2-sin(2*y)/4-sec(x)-Cc, 'rel'), O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=\sec x+C', y/2+sin(2*y)/4-sec(x)-Cc, 'rel'),
   O(r'\frac{1}{2}y-\frac{1}{2}\sin 2y=\sec x+C', y/2-sin(2*y)/2-sec(x)-Cc, 'rel'), O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=\sec x+C', y/2+sin(2*y)/2-sec(x)-Cc, 'rel')],
  r"$\sin^2y\,dy=\sec x\tan x\,dx$ ، و $\sin^2y=\dfrac{1-\cos2y}{2}$: $\displaystyle\int\frac{1-\cos2y}{2}dy=\frac12y-\frac14\sin2y$ ، و $\displaystyle\int\sec x\tan x\,dx=\sec x$" "\n"
  r"الحل: $\frac12y-\frac14\sin2y=\sec x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, sec(x)*tan(x)/sin(y)**2))),
]

EXAMS_11_13 = [('الاختبار الحادي عشر', E11), ('الاختبار الثاني عشر', E12), ('الاختبار الثالث عشر', E13)]
