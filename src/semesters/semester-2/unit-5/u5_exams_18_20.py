"""Unit-5 exams 18-20 (imported by u5.py). Every item names its model in the comment above it: 2026 = the 2008-generation
paper (items 26-37); 2026r = 2026 repeaters paper 2; 2023-2025 = paper 2 (s = supplementary); old = an old-curriculum paper;
E = expected (a 2008-book skill or a ministry essay part the multiple-choice items have not asked yet), written with a ministry
template and no harder than the ministry items of its lesson."""
from qb import *
from u5_helpers import *
from u5_exams_5_10 import num, ode_t_ok, shaded
import numpy as np

L = {i: f'u5-l{i}' for i in range(1, 7)}


def bare(curves, fill, xlim, ylim, labels=(), vlines=()):
    """area/volume figure drawn as the ministry draws it: no numbers on the axes except 0 at the origin, so the limits
    come from the formulas. curves = [(f, colour)], fill = (top, bottom, a, b) shaded between two expressions in x,
    labels = [(x, y, text, colour)], vlines = [(x0, label, label height)] full-height lines such as x = 3."""
    def draw(fig, ax):
        axes_style(ax, xlim, ylim, grid=False)
        xs = np.linspace(xlim[0], xlim[1], 800)
        with np.errstate(all='ignore'):
            for f_, col in curves:
                ys = np.asarray(lambdify(x, f_, 'numpy')(xs) + 0*xs, dtype=complex)
                ys = np.where(np.abs(ys.imag) < 1e-12, ys.real, np.nan)
                ys[(ys > ylim[1] + 2) | (ys < ylim[0] - 2)] = np.nan
                ax.plot(xs, ys, color=col, lw=1.8)
            top, bot, a_, b_ = fill
            xr = np.linspace(float(a_), float(b_), 400)
            yt = np.real(lambdify(x, top, 'numpy')(xr + 0j) + 0*xr)
            yb = np.real(lambdify(x, bot, 'numpy')(xr + 0j) + 0*xr)
            ax.fill_between(xr, yt, yb, color='#9cc3ef', alpha=0.85, lw=0)
        for x0, lab, ly in vlines:
            ax.annotate('', xy=(x0, ylim[1] - 0.04*(ylim[1] - ylim[0])), xytext=(x0, ylim[0] + 0.04*(ylim[1] - ylim[0])),
                        arrowprops=dict(arrowstyle='<->', color='#444', lw=1))
            ax.text(x0 + 0.03*(xlim[1] - xlim[0]), ly, lab, color='#444', fontsize=11)
        for (tx_, ty_, s_, col) in labels:
            ax.text(tx_, ty_, s_, color=col, fontsize=11)
        ax.set_xticks([]); ax.set_yticks([])
        ax.text(-0.02*(xlim[1] - xlim[0]), -0.03*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)
    return draw


# ============================================================== Exam 18
vt18 = [(0, 0), (1, 3), (2, 0), (3, -3), (6, -3), (7, 0), (8, 2), (9, 0)]
f18 = 4 - R(2, 3)*x + x*(x - 3)*(2*x - 3)     # f(0) = 4, f(3) = 2 and the integral 9 on [0, 3]
assert f18.subs(x, 0) == 4 and f18.subs(x, 3) == 2 and ig(f18, (x, 0, 3)) == 9

E18 = [
# [t3] 2023s #2: integral of sin(5 - 3x); options = right, sign lost when dividing by -k, chain factor dropped (its sign kept),
# the inner function integrated inside the trig function
Q('u5e18q1', L[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cos(5-2x)', cos(5-2*x))),
  [A(r'-\frac{1}{2}\sin(5-2x)+C', -sin(5-2*x)/2), A(r'\frac{1}{2}\sin(5-2x)+C', sin(5-2*x)/2),
   A(r'-\sin(5-2x)+C', -sin(5-2*x)), A(r'\sin\left(5x-x^{2}\right)+C', sin(5*x-x**2))],
  r"$\displaystyle\int\cos(5-2x)\,dx=\frac{\sin(5-2x)}{-2}+C=-\frac12\sin(5-2x)+C$",
  truth=cos(5-2*x)),
# [x5] 2024s #1: definite integral of (1/2)^(2x-4) on [1, 2]; options = sign of ln(1/2) = -ln 2 x lower limit forgotten
Q('u5e18q2', L[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'\left(\frac{1}{2}\right)^{3x-3}', R(1, 2)**(3*x-3))),
  [O(r'\frac{7}{3\ln 2}', 7/(3*log(2))), O(r'-\frac{7}{3\ln 2}', -7/(3*log(2))),
   O(r'-\frac{1}{3\ln 2}', -1/(3*log(2))), O(r'\frac{1}{3\ln 2}', 1/(3*log(2)))],
  r"$\displaystyle\int\left(\frac12\right)^{3x-3}dx=\frac{\left(\frac12\right)^{3x-3}}{3\ln\frac12}=-\frac{\left(\frac12\right)^{3x-3}}{3\ln2}$" "\n"
  r"$\left[-\dfrac{\left(\frac12\right)^{3x-3}}{3\ln2}\right]_0^1=-\dfrac{1}{3\ln2}+\dfrac{8}{3\ln2}=\dfrac{7}{3\ln2}$",
  truth=ig(R(1, 2)**(3*x-3), (x, 0, 1))),
# [i3] 2024 #2: cot^2 3x + 2 via the Pythagorean identity; here tan^2 2x + 3; options = the -1 of the identity dropped
# (3x vs 2x) x the chain factor 2 multiplied instead of divided (2 tan 2x vs (1/2) tan 2x)
Q('u5e18q3', L[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\tan^{2}2x+3', tan(2*x)**2+3)),
  [A(r'\frac{1}{2}\tan 2x+2x+C', tan(2*x)/2+2*x), A(r'\frac{1}{2}\tan 2x+3x+C', tan(2*x)/2+3*x),
   A(r'2\tan 2x+2x+C', 2*tan(2*x)+2*x), A(r'2\tan 2x+3x+C', 2*tan(2*x)+3*x)],
  r"$\tan^22x+3=\sec^22x-1+3=\sec^22x+2$ ، إذن التكامل $=\dfrac12\tan2x+2x+C$",
  truth=tan(2*x)**2+3),
# [m1] 2026 #30: total distance for v = 4 sin t on [0, 2pi] (two equal arches); here A sin(kt) over two arches;
# options = list of nameable slips: the displacement 0, one arch only, the chain factor 3 not divided
Q('u5e18q4', L[1], 'medium',
  F(r"إذا تحرّك جُسيم في مسار مستقيم، وكانت سرعته تُعطى بالاقتران: $v(t)=«0»$ ، حيث $v$ سرعته بالمتر لكلّ ثانية، و $t$ الزمن بالثواني، فإنّ المسافة الكلّية بالأمتار التي قطعها الجُسيم في الفترة $\left[0,\,\frac{2\pi}{3}\right]$ هي:", (r'6\sin 3t', 6*sin(3*t))),
  [O('8', 8), O('0', 0), O('4', 4), O('24', 24)],
  r"$v=0$ عند $t=\frac{\pi}{3}$ ، و $\displaystyle\int_0^{\pi/3}6\sin3t\,dt=\big[-2\cos3t\big]_0^{\pi/3}=4$ ، $\displaystyle\int_{\pi/3}^{2\pi/3}6\sin3t\,dt=-4$" "\n"
  r"المسافة $=4+|-4|=8\ \text{m}$",
  truth=sum(Abs(ig(6*sin(3*t), (t, j*pi/3, (j+1)*pi/3))) for j in range(2))),
# [v3] 2025s #11: displacement from a v-t graph, answered as a signed number (start x = 0);
# options = displacement vs distance x sign
Q('u5e18q5', L[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة $[0,\,9]$ ، إذا بدأ الجسم الحركة من $x=0$ عندما $t=0$ ، فإنّ إزاحة الجسم في الفترة الزمنية المعطاة هي:",
  [O('-7', -7, units='m'), O('7', 7, units='m'), O('17', 17, units='m'), O('-17', -17, units='m')],
  r"فوق محور $t$: $\frac12(2)(3)=3$ و $\frac12(2)(2)=2$ ، وتحته: $\frac12(5+3)(3)=12$" "\n"
  r"الإزاحة $=3-12+2=-7\ \text{m}$",
  truth=pw_integral(vt18, 0, 9), figure=figure('u5e18q5', vt_graph(vt18, 9, -3, 3), 4.4, 3.0)),
# [q2] 2025 #7: e^(6x)(2 - 2/e^x)^5 = 32 e^x (e^x - 1)^5 on [-2, 0] (only the lower limit contributes); here k = 2, a = 3:
# e^(3x)(3 - 3/e^x)^2 = 9 e^x (e^x - 1)^2; options = sign x power raised or not (the not-raised pair written with the
# bracket 1 - 1/e^2, as the model)
Q('u5e18q6', L[2], 'hard',
  F(r"قيمة: $\displaystyle\int_{-2}^{0}«0»\,dx$ هي:", (r'e^{3x}\left(3-\frac{3}{e^{x}}\right)^{2}', exp(3*x)*(3-3/exp(x))**2)),
  [O(r'-3\left(\frac{1}{e^{2}}-1\right)^{3}', -3*(exp(-2)-1)**3), O(r'3\left(\frac{1}{e^{2}}-1\right)^{3}', 3*(exp(-2)-1)**3),
   O(r'3\left(1-\frac{1}{e^{2}}\right)^{2}', 3*(1-exp(-2))**2), O(r'-3\left(1-\frac{1}{e^{2}}\right)^{2}', -3*(1-exp(-2))**2)],
  r"$e^{3x}\left(3-\dfrac{3}{e^x}\right)^2=e^{3x}\times\dfrac{9(e^x-1)^2}{e^{2x}}=9e^x(e^x-1)^2$ ، و $u=e^x-1$:" "\n"
  r"$3\big[(e^x-1)^3\big]_{-2}^{0}=0-3\left(\dfrac{1}{e^2}-1\right)^3=-3\left(\dfrac{1}{e^2}-1\right)^3$",
  truth=ig(exp(3*x)*(3-3/exp(x))**2, (x, -2, 0))),
# [k2] 2025s #9: a quantity from its rate -k e^(-kt)/(1 + e^(-kt))^2 and its initial value (u = 1 + e^(-kt));
# options = sign of the fraction x sign of the constant (water in a tank, k = 0.2)
IndexQ('u5e18q7', L[2], 'hard',
  F(r"يُمثّل الاقتران $W(t)$ كمية الماء (بالمتر المكعب) في خزّان بعد $t$ ساعة من فتح صنبور لتصريف الماء منه. إذا كانت كمية الماء في الخزّان لحظة فتح الصنبور $3.5\ \text{m}^3$ ، وأخذت تتغيّر بمعدّل $W'(t)=«0»$ ، فإنّ قاعدة الاقتران $W(t)$ هي:", (r'\frac{-0.2\,e^{-0.2t}}{(1+e^{-0.2t})^{2}}', -R(1, 5)*exp(-t/5)/(1+exp(-t/5))**2)),
  [O(r'W(t)=\frac{-1}{1+e^{-0.2t}}+4', -1/(1+exp(-t/5))+4, 'eq'), O(r'W(t)=\frac{-1}{1+e^{-0.2t}}-4', -1/(1+exp(-t/5))-4, 'eq'),
   O(r'W(t)=\frac{1}{1+e^{-0.2t}}+3', 1/(1+exp(-t/5))+3, 'eq'), O(r'W(t)=\frac{1}{1+e^{-0.2t}}-3', 1/(1+exp(-t/5))-3, 'eq')],
  r"$u=1+e^{-0.2t}$ ، $du=-0.2e^{-0.2t}dt$: $\displaystyle\int\frac{du}{u^2}=-\frac1u+K$ ، إذن $W(t)=\dfrac{-1}{1+e^{-0.2t}}+K$" "\n"
  r"$W(0)=-\dfrac12+K=3.5 \Rightarrow K=4$",
  truth=lambda vals: only(vals, lambda W_: ode_t_ok(W_, -R(1, 5)*exp(-t/5)/(1+exp(-t/5))**2, 0, R(7, 2)))),
# [f1] 2026 #33: (x^2 + 3)/(x^3 + x) = 3/x - 2x/(x^2 + 1); here (x^2 + a)/(x^3 + bx) with B = -6 a multiple of 2;
# options = which ln carries which coefficient x sign of the second term
Q('u5e18q8', L[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x^{2}+42}{x^{3}+6x}', (x**2+42)/(x**3+6*x))),
  [A(r'7\ln|x|-3\ln(x^{2}+6)+C', 7*log(x)-3*log(x**2+6)), A(r'7\ln|x|+3\ln(x^{2}+6)+C', 7*log(x)+3*log(x**2+6)),
   A(r'3\ln|x|-7\ln(x^{2}+6)+C', 3*log(x)-7*log(x**2+6)), A(r'3\ln|x|+7\ln(x^{2}+6)+C', 3*log(x)+7*log(x**2+6))],
  r"$\dfrac{x^2+42}{x(x^2+6)}=\dfrac{A}{x}+\dfrac{Bx+D}{x^2+6}$: عند $x=0$: $42=6A \Rightarrow A=7$ ، ومعامل $x^2$: $1=A+B \Rightarrow B=-6$ ، و $D=0$" "\n"
  r"$\displaystyle\int\left(\frac7x-\frac{6x}{x^2+6}\right)dx=7\ln|x|-3\ln(x^2+6)+C$",
  truth=(x**2+42)/(x**3+6*x)),
# [h7] 2023s #11: integral of x f'(x) on [0, 1] from f(0), f(1) and the integral of f; here on [0, 3] (f(0) a decoy);
# options as the model: [x f] only, f(b) - f(0), [f] - integral
Q('u5e18q9', L[4], 'medium',
  r"إذا كان: $f(0)=4$ ، $f(3)=2$ ، $\displaystyle\int_{0}^{3}f(x)\,dx=9$ ، فإنّ قيمة $\displaystyle\int_{0}^{3}x\,f'(x)\,dx$ تساوي:",
  [O('-3', -3), O('6', 6), O('-2', -2), O('-11', -11)],
  r"بالأجزاء: $u=x$ ، $dv=f'(x)dx \Rightarrow v=f(x)$: $\displaystyle\int_0^3xf'(x)dx=\big[xf(x)\big]_0^3-\int_0^3f(x)dx=(3\times2-0)-9=-3$",
  # an explicit f with f(0) = 4, f(3) = 2 and the integral 9 on [0, 3]
  truth=ig(x*diff(f18, x), (x, 0, 3))),
# [a5] 2026r #8: area under x e^(x^2) between x = 0 and x = 2 (substitution); here x e^(x^2 - 1) on [1, 2];
# options = the 1/2 present or not x e^0 = 1 subtracted or added
Q('u5e18q10', L[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين مُنحنى الاقتران: $y=«0»$ والمحور $x$ والمستقيمين: $x=1\ ,\ x=2$ هي:", (r'xe^{x^{2}-1}', x*exp(x**2-1))),
  [O(r'\frac{1}{2}\left(e^{3}-1\right)', (E**3-1)/2), O(r'e^{3}-1', E**3-1), O(r'\frac{1}{2}\left(e^{3}+1\right)', (E**3+1)/2), O(r'e^{3}+1', E**3+1)],
  r"$y>0$ في $[1,2]$ ، و $u=x^2-1$ ، $du=2x\,dx$: $\displaystyle\int_1^2xe^{x^2-1}dx=\frac12\big[e^{u}\big]_0^3=\frac12\left(e^3-1\right)$",
  truth=ig(x*exp(x**2-1), (x, 1, 2))),
# [a7] E (expected; essays 2023 Q2b, 2024 Q2b, 2024s Q2b), template 2025 #3: the area between a parabola and a line read
# from a figure without numbers; options = curves in the wrong order (negative), a wrong intersection (sign slip when
# moving 2x), the parabola's own zero taken as the upper limit
Q('u5e18q11', L[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'2x^{2}-4x', 2*x**2-4*x), (r'2x', 2*x)),
  [O('9', 9), O('-9', -9), O(r'\frac{7}{3}', R(7, 3)), O(r'\frac{20}{3}', R(20, 3))],
  r"التقاطع: $2x^2-4x=2x \Rightarrow 2x(x-3)=0 \Rightarrow x=0,\ x=3$ ، والمستقيم هو الأعلى بينهما" "\n"
  r"$\displaystyle A=\int_0^3\left(2x-(2x^2-4x)\right)dx=\int_0^3\left(6x-2x^2\right)dx=\big[3x^2-\tfrac23x^3\big]_0^3=27-18=9$",
  truth=ig(2*x-(2*x**2-4*x), (x, 0, 3)),
  figure=figure('u5e18q11', bare([(2*x**2-4*x, '#1f5fbf'), (2*x, '#d04a1a')], (2*x, 2*x**2-4*x, 0, 3), (-0.9, 3.9), (-3.7, 8.4),
                                 [(1.25, -3.2, r'$f(x)$', '#1f5fbf'), (1.9, 5.0, r'$g(x)$', '#d04a1a')]), 3.4, 3.2)),
# [e3] 2023 #13: dy = sec x tan x dx through (pi, -4), sec(pi) = -1; here csc^2 x through (3pi/4, 2), cot(3pi/4) = -1;
# options = sign of the antiderivative x sign of the constant
IndexQ('u5e18q12', L[6], 'easy',
  F(r"الحلّ الخاص للمعادلة التفاضلية: $dy=«0»\,dx$ ، الذي يُحقّق النقطة $\left(\frac{3\pi}{4},\,2\right)$ هو:", (r'\csc^{2}x', csc(x)**2)),
  [O(r'y=-\cot x+1', -cot(x)+1, 'eq'), O(r'y=-\cot x-1', -cot(x)-1, 'eq'), O(r'y=\cot x+3', cot(x)+3, 'eq'), O(r'y=\cot x-3', cot(x)-3, 'eq')],
  r"$y=\displaystyle\int\csc^2x\,dx=-\cot x+C$ ، و $\cot\frac{3\pi}{4}=-1$: $2=1+C \Rightarrow C=1$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, csc(x)**2, 3*pi/4, 2))),
]

# ============================================================== Exam 19
Nf = Function('N')
N19 = dsolve(Eq(Nf(t).diff(t), Nf(t)*(3-2*t)), Nf(t), ics={Nf(0): 40}).rhs

E19 = [
# [t4] 2024 #1: integral of 3^(-x) + sin(-x); options = the inner -1 used or forgotten in both terms x ln a in the
# denominator or missing (here 2^(-x) + cos(-x))
Q('u5e19q1', L[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'2^{-x}+\cos(-x)', 2**(-x)+cos(-x))),
  [A(r'-\frac{2^{-x}}{\ln 2}+\sin x+C', -2**(-x)/log(2)+sin(x)), A(r'\frac{2^{-x}}{\ln 2}-\sin x+C', 2**(-x)/log(2)-sin(x)),
   A(r'-2^{-x}+\sin x+C', -2**(-x)+sin(x)), A(r'2^{-x}-\sin x+C', 2**(-x)-sin(x))],
  r"$\displaystyle\int2^{-x}dx=\frac{2^{-x}}{-\ln2}$ ، و $\displaystyle\int\cos(-x)\,dx=\frac{\sin(-x)}{-1}=\sin x$" "\n"
  r"الناتج: $-\dfrac{2^{-x}}{\ln2}+\sin x+C$",
  truth=2**(-x)+cos(-x)),
# [i6] 2025 #1: cos x cos 3x/(cos 2x + cos 4x) = 1/2 by sum-to-product; options = sign x 1/2 vs 1 (the factor 2 of the identity)
Q('u5e19q2', L[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin 3x\,\cos 2x}{\sin 5x+\sin x}', sin(3*x)*cos(2*x)/(sin(5*x)+sin(x)))),
  [A(r'\frac{1}{2}x+C', x/2), A(r'-\frac{1}{2}x+C', -x/2), A(r'x+C', x), A(r'-x+C', -x)],
  r"$\sin5x+\sin x=2\sin\dfrac{5x+x}{2}\cos\dfrac{5x-x}{2}=2\sin3x\cos2x$ ، فالمقدار $=\dfrac12$ ، وتكامله $\dfrac12x+C$",
  truth=sin(3*x)*cos(2*x)/(sin(5*x)+sin(x))),
# [b1] 2023 #4: integral of |4 - 2x| on [3, 4] where the inside keeps one sign; options = +-k pairs (abs dropped -> negative)
Q('u5e19q3', L[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{-3}^{-1}«0»\,dx$ هي:", (r'|2x+1|', Abs(2*x+1))),
  [O('6', 6), O('-6', -6), O('5', 5), O('-5', -5)],
  r"في $[-3,-1]$: $2x+1<0$ ، فـ $|2x+1|=-2x-1$ ، و $\displaystyle\int_{-3}^{-1}(-2x-1)dx=\big[-x^2-x\big]_{-3}^{-1}=0-(-6)=6$",
  truth=num(Integral(Abs(2*x+1), (x, -3, -1)))),
# [c4] 2024 #5: f'(x) = (2e^x + 1)^2 and f(0) = 6; all four options pass the point and differ in the expansion or the
# integration: here (2e^x - 1)^2, f(0) = 3; options = 1/2 of e^(2x) not applied, constant term of the square as -1,
# middle term dropped ((a - b)^2 taken as a^2 + b^2)
IndexQ('u5e19q4', L[1], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، وكان: $f(0)=3$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'(2e^{x}-1)^{2}', (2*exp(x)-1)**2)),
  [O(r'f(x)=2e^{2x}-4e^{x}+x+5', 2*exp(2*x)-4*exp(x)+x+5, 'eq'), O(r'f(x)=4e^{2x}-4e^{x}+x+3', 4*exp(2*x)-4*exp(x)+x+3, 'eq'),
   O(r'f(x)=2e^{2x}-4e^{x}-x+5', 2*exp(2*x)-4*exp(x)-x+5, 'eq'), O(r'f(x)=2e^{2x}+x+1', 2*exp(2*x)+x+1, 'eq')],
  r"$f'(x)=4e^{2x}-4e^x+1$ ، إذن $f(x)=2e^{2x}-4e^x+x+C$ ، و $f(0)=2-4+0+C=3 \Rightarrow C=5$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, (2*exp(x)-1)**2, 0, 3))),
# [m4] 2024s #7: position at 2pi from v = sin(t/2), starting at the origin (s = 4 m); options = the constant from s(0) = 0
# kept or forgotten x the chain factor divided or multiplied
Q('u5e19q5', L[1], 'medium',
  F(r"يتحرّك جسم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ سرعته بالمتر لكلّ ثانية. إذا بدأ الجسم حركته من نقطة الأصل، فإنّ موقعه بعد $3\pi$ ثانية من بدء الحركة هو:", (r'3\sin\frac{t}{3}', 3*sin(t/3))),
  [O('18', 18, units='m'), O('9', 9, units='m'), O('2', 2, units='m'), O('1', 1, units='m')],
  r"$s(t)=\displaystyle\int3\sin\frac t3\,dt=-9\cos\frac t3+C$ ، و $s(0)=-9+C=0 \Rightarrow C=9$" "\n"
  r"$s(3\pi)=-9\cos\pi+9=9+9=18\ \text{m}$",
  truth=ig(3*sin(t/3), (t, 0, 3*pi))),
# [q1] 2026 #31: x^5 (1 + 1/x)^5 = (x + 1)^5, then the power rule; options = right, power not raised, the bracket's power
# ignored with either sign
Q('u5e19q6', L[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x^{5}\left(1+\frac{3}{x}\right)^{5}', x**5*(1+3/x)**5)),
  [A(r'\frac{1}{6}(x+3)^{6}+C', (x+3)**6/6), A(r'\frac{1}{5}(x+3)^{5}+C', (x+3)**5/5),
   A(r'\frac{1}{6}x^{6}+\frac{3}{5}x^{5}+C', x**6/6+R(3, 5)*x**5), A(r'\frac{1}{6}x^{6}-\frac{3}{5}x^{5}+C', x**6/6-R(3, 5)*x**5)],
  r"$x^5\left(1+\dfrac3x\right)^5=\left(x\left(1+\dfrac3x\right)\right)^5=(x+3)^5$ ، إذن التكامل $=\dfrac16(x+3)^6+C$",
  truth=x**5*(1+3/x)**5),
# [d1] 2024s #10 / 2026r #9: definite integral of x times a cube root of (x -+ 1)^2 with the leftover x written in u;
# options = sign x (x = u + c vs u - c)
Q('u5e19q7', L[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{2}^{3}«0»\,dx$ هي:", (r'x\sqrt[3]{(x-2)^{2}}', x*((x-2)**2)**R(1, 3))),
  [O(r'\frac{63}{40}', R(63, 40)), O(r'-\frac{63}{40}', -R(63, 40)), O(r'-\frac{33}{40}', -R(33, 40)), O(r'\frac{33}{40}', R(33, 40))],
  r"$u=x-2$ ، $x=u+2$ ، والحدود: $x=2\to u=0$ ، $x=3\to u=1$" "\n"
  r"$\displaystyle\int_0^1(u+2)u^{\frac23}du=\left[\frac38u^{\frac83}+\frac65u^{\frac53}\right]_0^1=\frac38+\frac65=\frac{63}{40}$",
  truth=num(Integral(x*(x-2)**R(2, 3), (x, 2, 3)))),
# [f3] 2025 #10: 1/(x^2 (x - 1)), a repeated linear factor; here the repeated factor is (x - 2)^2;
# options = which log carries the minus x sign of the 1/(x - 2) term
Q('u5e19q8', L[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4}{x(x-2)^{2}}', 4/(x*(x-2)**2))),
  [A(r'\ln|x|-\ln|x-2|-\frac{2}{x-2}+C', log(x)-log(x-2)-2/(x-2)), A(r'\ln|x|-\ln|x-2|+\frac{2}{x-2}+C', log(x)-log(x-2)+2/(x-2)),
   A(r'\ln|x-2|-\ln|x|-\frac{2}{x-2}+C', log(x-2)-log(x)-2/(x-2)), A(r'\ln|x-2|-\ln|x|+\frac{2}{x-2}+C', log(x-2)-log(x)+2/(x-2))],
  r"$\dfrac{4}{x(x-2)^2}=\dfrac Ax+\dfrac{B}{x-2}+\dfrac{D}{(x-2)^2}$: عند $x=0$: $4=4A \Rightarrow A=1$ ، عند $x=2$: $4=2D \Rightarrow D=2$ ، ومعامل $x^2$: $0=A+B \Rightarrow B=-1$" "\n"
  r"$\displaystyle\int\left(\frac1x-\frac{1}{x-2}+\frac{2}{(x-2)^2}\right)dx=\ln|x|-\ln|x-2|-\frac{2}{x-2}+C$",
  truth=4/(x*(x-2)**2)),
# [h9] E (expected; 2025s essay Q2a-2: x sec^2 x tan x), template 2023s #10 (x csc^2 x by parts): v found by a simple
# substitution (v = 1/2 sec^2 x); options = sign of the second term x the 1/2 kept on one term only
Q('u5e19q9', L[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x\sec^{2}x\tan x', x*sec(x)**2*tan(x))),
  [A(r'\frac{x}{2}\sec^{2}x-\frac{1}{2}\tan x+C', x*sec(x)**2/2-tan(x)/2), A(r'\frac{x}{2}\sec^{2}x+\frac{1}{2}\tan x+C', x*sec(x)**2/2+tan(x)/2),
   A(r'\frac{x}{2}\sec^{2}x-\tan x+C', x*sec(x)**2/2-tan(x)), A(r'\frac{x}{2}\sec^{2}x+\tan x+C', x*sec(x)**2/2+tan(x))],
  r"بالأجزاء: $u=x$ ، $dv=\sec^2x\tan x\,dx \Rightarrow v=\dfrac12\sec^2x$ (بالتعويض $w=\sec x$)" "\n"
  r"$\displaystyle\int x\sec^2x\tan x\,dx=\frac x2\sec^2x-\frac12\int\sec^2x\,dx=\frac x2\sec^2x-\frac12\tan x+C$",
  truth=x*sec(x)**2*tan(x)),
# [a3] 2025 #3: first-quadrant area under 5 - 5^x read from a figure without numbers; options = divided vs multiplied by
# ln a x the lower-limit value kept or forgotten (here c = a^2, the zero at x = 2)
Q('u5e19q10', L[5], 'medium',
  F(r"إذا كان الاقتران المُبيّن مُنحناه في الشكل الآتي هو: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة بالوحدات المربعة هي:", (r'25-5^{x}', 25-5**x)),
  [O(r'50-\frac{24}{\ln 5}', 50-24/log(5)), O(r'50-\frac{25}{\ln 5}', 50-25/log(5)), O(r'50-24\ln 5', 50-24*log(5)), O(r'50-25\ln 5', 50-25*log(5))],
  r"المنحنى يقطع المحور $x$ عندما $5^x=25$ ، أي $x=2$" "\n"
  r"$\displaystyle\int_0^2\left(25-5^x\right)dx=\left[25x-\frac{5^x}{\ln5}\right]_0^2=\left(50-\frac{25}{\ln5}\right)-\left(0-\frac{1}{\ln5}\right)=50-\frac{24}{\ln5}$",
  truth=ig(25-5**x, (x, 0, 2)),
  figure=figure('u5e19q10', bare([(25-5**x, '#1f5fbf')], (25-5**x, 0*x, 0, 2), (-0.7, 2.75), (-7, 29),
                                 [(0.75, 24.5, r'$f(x)$', '#1f5fbf')]), 3.2, 3.0)),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36: washers - the volume about the
# x-axis of the region between two parabolas (as 2023 Q3a); options = pi times the integral of (f - g)^2, pi forgotten,
# the order of subtraction
Q('u5e19q11', L[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'3-x^{2}', 3-x**2), (r'x^{2}+1', x**2+1)),
  [O(r'\frac{32\pi}{3}', 32*pi/3), O(r'\frac{64\pi}{15}', 64*pi/15), O(r'\frac{32}{3}', R(32, 3)), O(r'-\frac{32\pi}{3}', -32*pi/3)],
  r"التقاطع: $3-x^2=x^2+1 \Rightarrow x^2=1 \Rightarrow x=\pm1$ ، و $f\ge g\ge0$ بينهما" "\n"
  r"$\displaystyle V=\pi\int_{-1}^{1}\left((3-x^2)^2-(x^2+1)^2\right)dx=\pi\int_{-1}^{1}\left(8-8x^2\right)dx=\pi\left(16-\frac{16}{3}\right)=\frac{32\pi}{3}$",
  truth=pi*ig((3-x**2)**2-(x**2+1)**2, (x, -1, 1)),
  figure=figure('u5e19q11', bare([(3-x**2, '#1f5fbf'), (x**2+1, '#d04a1a')], (3-x**2, x**2+1, -1, 1), (-2.1, 2.3), (-0.9, 4.6),
                                 [(-2.05, 1.5, r'$f(x)$', '#1f5fbf'), (1.72, 3.1, r'$g(x)$', '#d04a1a')]), 3.4, 3.0)),
# [e7] E (expected; 2025 essay Q3b: dN/dt = N(1 - t/2), N(0) = 202 -> N(2)), template 2026r #12 (separable, through a point;
# its y + 2xy is factored first, as 3N - 2tN here); options = the exponent right or with the power-rule slip (integral of
# 2t taken as 2t^2) x the initial value as a factor or added (e^(a + b) taken as e^a + e^b)
Q('u5e19q12', L[6], 'medium',
  F(r"يُمكن نمذجة مُعدّل تغيّر عدد الأرانب في إحدى المزارع بالمعادلة التفاضلية: $\dfrac{dN}{dt}=«0»$ ، حيث $N$ عدد الأرانب في المزرعة بعد $t$ سنة من بدء دراسة عليها. إذا كان عدد الأرانب عند بدء الدراسة $40$ أرنبًا، فإنّ عددها بعد سنة واحدة من بدء الدراسة هو:", (r'3N-2tN', 3*Symbol('N')-2*t*Symbol('N'))),
  [O(r'40e^{2}', 40*E**2), O(r'40e', 40*E), O(r'e^{2}+40', E**2+40), O(r'e+40', E+40)],
  r"$3N-2tN=N(3-2t)$ ، و $\dfrac{dN}{N}=(3-2t)\,dt \Rightarrow \ln N=3t-t^2+C$ ، و $N(0)=40 \Rightarrow C=\ln40$ ، إذن $N=40e^{3t-t^2}$" "\n"
  r"$N(1)=40e^{3-1}=40e^2$",
  truth=N19.subs(t, 1)),
]

# ============================================================== Exam 20
vt20 = [(0, 0), (1, 3), (3, 3), (4, 0), (6, -4), (7, 0)]
D20 = pw_integral(vt20, 0, 7)
a20 = Symbol('a', positive=True)

E20 = [
# [x4] 2023 #1: definite integral of 3^x on [-1, 1]; options = ln a in the denominator or missing x the bracket right
# or with a limit slip (here 2^x on [-1, 2], 2^(-1) read as -1/2)
Q('u5e20q1', L[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{-1}^{2}«0»\,dx$ هي:", (r'2^{x}', 2**x)),
  [O(r'\frac{7}{2\ln 2}', 7/(2*log(2))), O(r'\frac{9}{2\ln 2}', 9/(2*log(2))), O(r'\frac{7}{2}', R(7, 2)), O(r'\frac{9}{2}', R(9, 2))],
  r"$\displaystyle\int_{-1}^{2}2^x\,dx=\left[\frac{2^x}{\ln2}\right]_{-1}^{2}=\frac{4-\frac12}{\ln2}=\frac{7}{2\ln2}$",
  truth=ig(2**x, (x, -1, 2))),
# [i5] 2024s #2: 1/(sin^2 x cos^2 x) = 4 csc^2 2x (double angle); here 3/(sin x cos x)^2;
# options = sign of the integral of csc^2 x cot vs tan
Q('u5e20q2', L[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3}{(\sin x\cos x)^{2}}', 3/(sin(x)*cos(x))**2)),
  [A(r'-6\cot 2x+C', -6*cot(2*x)), A(r'6\cot 2x+C', 6*cot(2*x)), A(r'-6\tan 2x+C', -6*tan(2*x)), A(r'6\tan 2x+C', 6*tan(2*x))],
  r"$\sin x\cos x=\dfrac12\sin2x \Rightarrow (\sin x\cos x)^2=\dfrac14\sin^22x$ ، فالمقدار $=12\csc^22x$" "\n"
  r"$\displaystyle\int12\csc^22x\,dx=12\times\frac{-\cot2x}{2}=-6\cot2x+C$",
  truth=3/(sin(x)*cos(x))**2),
# [b3] 2024s #5: integral of |x + 1| on [-2, 2], split at the zero; options = list (absolute value dropped, the split at
# the wrong point x = 2 instead of -2, one triangle only)
Q('u5e20q3', L[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{-4}^{4}«0»\,dx$ هي:", (r'|x+2|', Abs(x+2))),
  [O('20', 20), O('16', 16), O('4', 4), O('18', 18)],
  r"$x+2=0$ عند $x=-2$: $\displaystyle\int_{-4}^{-2}-(x+2)\,dx+\int_{-2}^{4}(x+2)\,dx=2+18=20$",
  truth=num(Integral(Abs(x+2), (x, -4, 4)))),
# [c2] 2023 #5: f'(x) = (3x^3 + 1)/x split term by term and f(1) = 6; options = one slip each: a term left
# un-integrated, sign of the constant, sign of the ln term (this one still passes the point)
IndexQ('u5e20q4', L[1], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، وكان: $f(1)=7$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'\frac{6x^{2}+5}{x}', (6*x**2+5)/x)),
  [O(r'f(x)=3x^{2}+5\ln|x|+4', 3*x**2+5*log(x)+4, 'eq'), O(r'f(x)=6x+5\ln|x|+4', 6*x+5*log(x)+4, 'eq'),
   O(r'f(x)=3x^{2}+5\ln|x|-4', 3*x**2+5*log(x)-4, 'eq'), O(r'f(x)=3x^{2}-5\ln|x|+4', 3*x**2-5*log(x)+4, 'eq')],
  r"$f'(x)=6x+\dfrac5x$ ، إذن $f(x)=3x^2+5\ln|x|+C$ ، و $f(1)=3+0+C=7 \Rightarrow C=4$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, (6*x**2+5)/x, 1, 7))),
# [v3] 2025 #11: displacement from a v-t graph answered with its direction, the start x0 given but not needed;
# options = displacement 3 vs distance 15 x right/left
IndexQ('u5e20q5', L[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة $[0,\,7]$ ، إذا بدأ الجسم الحركة من $x=4$ عندما $t=0$ ، فإنّ إزاحة الجسم في الفترة الزمنية المعطاة هي:",
  [T(r"$3\ \text{m}$ إلى اليمين", (3, 1)), T(r"$3\ \text{m}$ إلى اليسار", (3, -1)),
   T(r"$15\ \text{m}$ إلى اليمين", (15, 1)), T(r"$15\ \text{m}$ إلى اليسار", (15, -1))],
  r"فوق محور $t$ في $[0,4]$: $\frac12(4+2)(3)=9$ ، وتحته في $[4,7]$: $\frac12(3)(4)=6$" "\n"
  r"الإزاحة $=9-6=3$ ، موجبة، إذن $3\ \text{m}$ إلى اليمين",
  truth=lambda vals: only(vals, lambda v_: v_ == (abs(D20), sign(D20))),
  figure=figure('u5e20q5', vt_graph(vt20, 7, -4, 3), 4.0, 3.0)),
# [r1] 2026 #32: sin^2 3x/cos^4 3x = tan^2 3x sec^2 3x; here sin^3 2x/cos^5 2x = tan^3 2x sec^2 2x;
# options = coefficient divided vs multiplied by the chain factor x tan vs sec
Q('u5e20q6', L[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin^{3}2x}{\cos^{5}2x}', sin(2*x)**3/cos(2*x)**5)),
  [A(r'\frac{1}{8}\tan^{4}2x+C', tan(2*x)**4/8), A(r'\frac{1}{2}\tan^{4}2x+C', tan(2*x)**4/2),
   A(r'\frac{1}{8}\sec^{4}2x+C', sec(2*x)**4/8), A(r'\frac{1}{2}\sec^{4}2x+C', sec(2*x)**4/2)],
  r"$\dfrac{\sin^32x}{\cos^52x}=\tan^32x\sec^22x$ ، و $u=\tan2x \Rightarrow du=2\sec^22x\,dx$:" "\n"
  r"$\displaystyle\frac12\int u^3du=\frac{u^4}{8}+C=\frac18\tan^42x+C$",
  truth=sin(2*x)**3/cos(2*x)**5),
# [l5] 2025s #6: definite cos 2x/(sin x cos x + 1) on [0, pi/4] = ln(3/2); here + 2;
# options = logs of simple numbers (the 1/2 of sin x cos x dropped, lower limit forgotten, the filler ln 1 = 0)
Q('u5e20q7', L[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{4}}«0»\,dx$ هي:", (r'\frac{\cos 2x}{\sin x\cos x+2}', cos(2*x)/(sin(x)*cos(x)+2))),
  [O(r'\ln\frac{5}{4}', log(R(5, 4))), O(r'\ln\frac{3}{2}', log(R(3, 2))), O(r'\ln\frac{5}{2}', log(R(5, 2))), O('0', 0)],
  r"$u=\sin x\cos x+2 \Rightarrow du=(\cos^2x-\sin^2x)\,dx=\cos2x\,dx$ ، والحدود: $u(0)=2$ ، $u\left(\frac{\pi}{4}\right)=\frac12+2=\frac52$" "\n"
  r"$\displaystyle\int_2^{5/2}\frac{du}{u}=\ln\frac52-\ln2=\ln\frac54$",
  truth=num(Integral(cos(2*x)/(sin(x)*cos(x)+2), (x, 0, pi/4)))),
# [f2] 2026r #7: (2x + 4)/(x^2 + x), two distinct linear factors; options = constants swapped x sign of the second
Q('u5e20q8', L[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x+7}{x^{2}-x-6}', (x+7)/(x**2-x-6))),
  [A(r'2\ln|x-3|-\ln|x+2|+C', 2*log(x-3)-log(x+2)), A(r'2\ln|x-3|+\ln|x+2|+C', 2*log(x-3)+log(x+2)),
   A(r'\ln|x-3|-2\ln|x+2|+C', log(x-3)-2*log(x+2)), A(r'\ln|x-3|+2\ln|x+2|+C', log(x-3)+2*log(x+2))],
  r"$x^2-x-6=(x-3)(x+2)$ ، و $\dfrac{x+7}{(x-3)(x+2)}=\dfrac{A}{x-3}+\dfrac{B}{x+2}$: عند $x=3$: $10=5A \Rightarrow A=2$ ، عند $x=-2$: $5=-5B \Rightarrow B=-1$",
  truth=(x+7)/(x**2-x-6)),
# [h1] 2026 #34: sec^2(sqrt x) by the substitution u = sqrt x, then parts; here a trig function of sqrt x (sin 2 sqrt x;
# cos sqrt x and sin sqrt x are already n1q13 and n6q12); options = signs of the two terms
Q('u5e20q9', L[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sin\left(2\sqrt{x}\right)', sin(2*sqrt(x)))),
  [A(r'-\sqrt{x}\cos\left(2\sqrt{x}\right)+\frac{1}{2}\sin\left(2\sqrt{x}\right)+C', -sqrt(x)*cos(2*sqrt(x))+sin(2*sqrt(x))/2),
   A(r'\sqrt{x}\cos\left(2\sqrt{x}\right)+\frac{1}{2}\sin\left(2\sqrt{x}\right)+C', sqrt(x)*cos(2*sqrt(x))+sin(2*sqrt(x))/2),
   A(r'-\sqrt{x}\cos\left(2\sqrt{x}\right)-\frac{1}{2}\sin\left(2\sqrt{x}\right)+C', -sqrt(x)*cos(2*sqrt(x))-sin(2*sqrt(x))/2),
   A(r'\sqrt{x}\cos\left(2\sqrt{x}\right)-\frac{1}{2}\sin\left(2\sqrt{x}\right)+C', sqrt(x)*cos(2*sqrt(x))-sin(2*sqrt(x))/2)],
  r"$u=\sqrt x \Rightarrow x=u^2$ ، $dx=2u\,du$: $\displaystyle\int2u\sin2u\,du$ ، وبالأجزاء: $2\left(-\frac u2\cos2u+\frac12\int\cos2u\,du\right)=-u\cos2u+\frac12\sin2u$" "\n"
  r"الناتج: $-\sqrt x\cos\left(2\sqrt x\right)+\dfrac12\sin\left(2\sqrt x\right)+C$",
  truth=sin(2*sqrt(x))),
# [a1] 2026 #35: area under 4/x from x = 1 to x = a equals 12 -> a = e^3; here k/(x - h) from x = h + 1 (stem only);
# options = powers of e (the shift h not added, ln 1 taken as 1 = the coefficient as the exponent, the coefficient not divided)
Q('u5e20q10', L[5], 'easy',
  F(r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»\ ,\ x>4$ والمحور $x$ والمستقيمين: $x=5\ ,\ x=a$ تساوي $6$ وحدات مربعة، فإنّ قيمة الثابت $a$ ، حيث $a>5$ هي:", (r'\frac{3}{x-4}', 3/(x-4))),
  [O(r'e^{2}+4', E**2+4), O(r'e^{2}', E**2), O(r'e^{3}+4', E**3+4), O(r'e^{6}+4', E**6+4)],
  r"$\displaystyle\int_5^a\frac{3}{x-4}\,dx=3\big[\ln(x-4)\big]_5^a=3\ln(a-4)-3\ln1=3\ln(a-4)$" "\n"
  r"$3\ln(a-4)=6 \Rightarrow \ln(a-4)=2 \Rightarrow a-4=e^2 \Rightarrow a=e^2+4$",
  truth=lambda: solve(Eq(ig(3/(x-4), (x, 5, a20)), 6), a20)[0]),
# [a6] 2026 #36: volume about the x-axis of the region under sqrt(ln x) from its x-intercept (not printed) to x = e^2,
# by parts; here sqrt((x - 1) e^x) up to x = 3; options = 2x2 as the model: the lower-limit value subtracted or its sign
# lost x the parts sign slip ((x - 1)e^x + e^x = x e^x)
Q('u5e20q11', L[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=3$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:", (r'\sqrt{(x-1)e^{x}}', sqrt((x-1)*exp(x)))),
  [O(r'\pi\left(e^{3}+e\right)', pi*(E**3+E)), O(r'\pi\left(e^{3}-e\right)', pi*(E**3-E)),
   O(r'\pi\left(3e^{3}-e\right)', pi*(3*E**3-E)), O(r'\pi\left(3e^{3}+e\right)', pi*(3*E**3+E))],
  r"المنحنى يقطع المحور $x$ عند $x=1$ ، و $V=\pi\displaystyle\int_1^3(x-1)e^x\,dx$ ، وبالأجزاء: $\displaystyle\int(x-1)e^xdx=(x-1)e^x-e^x=(x-2)e^x$" "\n"
  r"$V=\pi\big[(x-2)e^x\big]_1^3=\pi\left(e^3-(-e)\right)=\pi\left(e^3+e\right)$",
  truth=pi*ig((x-1)*exp(x), (x, 1, 3)),
  figure=figure('u5e20q11', bare([(sqrt((x-1)*exp(x)), '#1f5fbf')], (sqrt((x-1)*exp(x)), 0*x, 1, 3), (-0.5, 3.9), (-0.9, 7.6),
                                 [(1.85, 4.6, r'$f(x)$', '#1f5fbf')], [(3, r'$x=3$', 4.2)]), 3.4, 3.0)),
# [e2] 2024 #11: general solution of dy/dx = 1/(xy); here x/y^2; options = variables exchanged x the y factor not moved
IndexQ('u5e20q12', L[6], 'medium',
  F(r"الحلّ العامّ للمعادلة التفاضلية: $\dfrac{dy}{dx}=«0»\ ,\ y>0$ ، هو:", (r'\frac{x}{y^{2}}', x/y**2)),
  [O(r'2y^{3}=3x^{2}+C', 2*y**3-3*x**2-Cc, 'rel'), O(r'2x^{3}=3y^{2}+C', 2*x**3-3*y**2-Cc, 'rel'),
   O(r'2y=x^{2}+C', 2*y-x**2-Cc, 'rel'), O(r'2x=y^{2}+C', 2*x-y**2-Cc, 'rel')],
  r"$y^2\,dy=x\,dx \Rightarrow \dfrac{y^3}{3}=\dfrac{x^2}{2}+C$ ، وبالضرب في $6$: $2y^3=3x^2+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, x/y**2))),
]

EXAMS_18_20 = [('الاختبار الثامن عشر', E18), ('الاختبار التاسع عشر', E19), ('الاختبار العشرون', E20)]
