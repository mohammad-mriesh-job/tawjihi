"""Full-year mock paper 25, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names its
model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary); E = expected
(a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20 uses, written with a ministry template and no harder
than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
N25_ = symbols('N')                               # f25q10: the initial mass N of the sample
F25Q11 = [(0, 1), (4, 5), (6, 1)]                # f25q11: graph of f; slope 1 on [0, 4], -2 on [4, 6] (f(5) = 3)
G25Q11 = [(0, 3), (2, 1), (6, 5)]                # f25q11: graph of g; slope -1 on [0, 2], 1 on [2, 6] (g(5) = 4)
X25_, S25_ = symbols('X S', positive=True)       # f25q18: distance of the boy from the post, length of his shadow


def fig_shadow25():
    """lamp post 4.8 m, a boy 1.6 m tall walking toward it (f25q18): the ray from the lamp through his head ends at the tip of the shadow;
    x = his distance from the post, s = the length of his shadow (drawn at a generic place, no numbers on x or s)."""
    def draw(fig, ax):
        ax.set_aspect('equal'); ax.axis('off')
        H, h, X = 4.8, 1.6, 4.2
        tip = X*H/(H - h)
        ax.plot([-0.6, tip + 1.0], [0, 0], color='#555555', lw=1.2)
        ax.plot([0, 0], [0, H], color='#333333', lw=3)
        ax.plot(0, H, 'o', color='#f2b705', ms=10, zorder=5)
        ax.plot([0, tip], [H, 0], color='#d9a400', lw=1, ls='--')
        ax.plot([X, X], [0, h - 0.32], color='#1f5fbf', lw=2.6)
        ax.plot(X, h - 0.16, 'o', color='#1f5fbf', ms=7)
        ax.plot([X, tip], [0, 0], color='#222222', lw=4, alpha=0.55)
        ax.annotate('', (-0.45, 0), (-0.45, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(-0.6, H/2, r'$4.8\ \mathrm{m}$', fontsize=10, ha='right', va='center')
        ax.annotate('', (X - 0.35, 0), (X - 0.35, h), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(X - 0.5, h/2, r'$1.6\ \mathrm{m}$', fontsize=9, ha='right', va='center')
        ax.annotate('', (0, -0.45), (X, -0.45), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(X/2, -0.95, r'$x$', fontsize=12, color='#1f5fbf', ha='center')
        ax.annotate('', (X, -0.45), (tip, -0.45), arrowprops=dict(arrowstyle='<->', color='#d04a1a', lw=1))
        ax.text((X + tip)/2, -0.95, r'$s$', fontsize=12, color='#d04a1a', ha='center')
        ax.annotate('', (X - 1.6, h + 0.25), (X - 0.75, h + 0.25), arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.2))
        ax.set_xlim(-2.0, tip + 1.1); ax.set_ylim(-1.3, H + 0.5)
    return draw


A25_2 = [
# ---------------- unit 3
# [6o] 2026 #9: f(x) x f'(x) collapses to a double angle; here a ONE-TERM f = 2 cos x, whose product -4 sin x cos x is the SINE of the double angle
# (the model and every use are multiples of sin x + cos x or sin x - cos x, whose product gives the cosine of the double angle, and a new multiple
# would only rescale them); options = the model's grid: sign ((cos x)' = -sin x) x sin 2x vs cos 2x
Q('f25q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f(x)\times f'(x)$ هو:", (r'2\cos x', 2*cos(x))),
  [O(r'-2\sin 2x', -2*sin(2*x)), O(r'2\sin 2x', 2*sin(2*x)), O(r'-2\cos 2x', -2*cos(2*x)), O(r'2\cos 2x', 2*cos(2*x))],
  r"$f'(x)=-2\sin x$" "\n"
  r"$f(x)\times f'(x)=(2\cos x)(-2\sin x)=-4\sin x\cos x=-2(2\sin x\cos x)=-2\sin2x$",
  truth=2*cos(x)*diff(2*cos(x), x), tag='مشتقات الاقترانات المثلثية'),
# [6h] 2025s #8 (N e^(kt), the rate at t = 1/k given -> N): another sign, a DECAY model N e^(-0.2t) (a radioactive sample in grams), the rate at
# t = 5 given as -4/e (published: app users, bacteria; paper 2: the algae on a pond, all growing); options = list like the model's (the chain
# factor -0.2 forgotten: 4; multiplied by 0.2 instead of dividing: 0.8; decimal slip, divided by 0.02: 200)
Q('f25q10', U3[1], 'medium',
  F(r"إذا كان الاقتران: $M(t)=«0»$ يُمثّل كتلة عيّنة من مادة مشعّة بالغرام بعد $t$ سنة، وكان معدّل تغيّر كتلة العيّنة بعد $5$ سنوات هو $\left(-\frac{4}{e}\right)\ \text{g}$ لكلّ سنة، فإنّ قيمة الثابت $N$ هي:",
    (r'Ne^{-0.2\,t}', N25_*exp(-t/5))),
  [O('20', 20, units='g'), O('4', 4, units='g'), O('0.8', R(4, 5), units='g'), O('200', 200, units='g')],
  r"$M'(t)=-0.2Ne^{-0.2t}$ ، و $M'(5)=-0.2Ne^{-1}=-\dfrac{0.2N}{e}$" "\n" r"$-\dfrac{0.2N}{e}=-\dfrac4e \Rightarrow N=\dfrac{4}{0.2}=20\ \text{g}$",
  truth=lambda: solve(diff(N25_*exp(-t/5), t).subs(t, 5) + 4/E, N25_)[0], tag='مشتقة الاقتران الأسي'),
# [7c1] 2024s #5: two piecewise-linear graphs, h = f g at x = 5, f on its FALLING piece of slope -2 and g on its rising piece (published points
# 3, 1, 1, 1; paper 5 at 2 and paper 19 at 3 used option lists from the readings); options = grid: sign of f'(5) x plus vs minus between the two
# terms of the product rule (-5, 11, -11, 5)
Q('f25q11', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f(x)\,g(x)$ ، فإنّ $h'(5)$ هي:",
  [O('-5', -5), O('11', 11), O('-11', -11), O('5', 5)],
  r"$h'(x)=f'(x)g(x)+f(x)g'(x)$ ، ومن الشكل: $f(5)=3$ ، $f'(5)=-2$ ، $g(5)=4$ ، $g'(5)=1$" "\n"
  r"$h'(5)=(-2)(4)+(3)(1)=-8+3=-5$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(5)*gv(5)+fv(5)*gs(5))(*pw(F25Q11), *pw(G25Q11)),
  figure=figure('f25q11', draw_two(F25Q11, G25Q11, 6, 6, (2.2, 4.1), (5.05, 5.15)), 3.6, 3.6), tag='المشتقة من التمثيل البياني'),
# [n25-12] NEW (not in papers 1-10; another form in f14q12): a combination of derivatives of a PRODUCT, f'' + 2f' for e^(-x) sin x (= -2f, the product rule twice);
# source: the 2008 book's higher derivatives (the papers only combine sums of exponentials, code 7h); template 2026 #11 (f'' + 2f' of
# e^(2x) + e^(-2x) type, the same combination f'' + 2f'); options = sign (the chain factor -1 of e^(-x) dropped in f') x the combination vs
# f'' alone (2f' forgotten: -2e^(-x) cos x), as the model's sign x surviving-term grid
Q('f25q12', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''(x)+2f'(x)$ هي:", (r'e^{-x}\sin x', exp(-x)*sin(x))),
  [O(r'-2e^{-x}\sin x', -2*exp(-x)*sin(x)), O(r'2e^{-x}\sin x', 2*exp(-x)*sin(x)), O(r'-2e^{-x}\cos x', -2*exp(-x)*cos(x)),
   O(r'2e^{-x}\cos x', 2*exp(-x)*cos(x))],
  r"$f'(x)=-e^{-x}\sin x+e^{-x}\cos x=e^{-x}(\cos x-\sin x)$" "\n"
  r"$f''(x)=-e^{-x}(\cos x-\sin x)+e^{-x}(-\sin x-\cos x)=-2e^{-x}\cos x$" "\n"
  r"$f''(x)+2f'(x)=-2e^{-x}\cos x+2e^{-x}\cos x-2e^{-x}\sin x=-2e^{-x}\sin x$",
  truth=Dx(Dx(exp(-x)*sin(x))) + 2*Dx(exp(-x)*sin(x)), tag='المشتقات العليا وتراكيبها'),
# [8f3] 2025 #11 (log10 of a product (a - bx)(a + bx)): a product of two DIFFERENT linear factors, log((2 - x)(x + 3)) on -3 < x < 2, so the
# expanded quadratic has a linear term (published: (1 - 3x)(1 + 3x), (2 - x)(2 + x); papers 9, 18: (3 - 2x)(3 + 2x), (2x - 5)(2x + 5), all
# differences of squares); options = ln 10 position x sign (the minus of 6 - x - x^2 lost when the denominator is written x^2 + x - 6), as the model
Q('f25q13', U3[3], 'medium',
  r"إذا كان: $f(x)=\log\big((2-x)(x+3)\big)$ ، $-3<x<2$ ، فإنّ $f'(x)$ هي:",
  [O(r'\frac{2x+1}{(x^{2}+x-6)\ln 10}', (2*x+1)/((x**2+x-6)*log(10))), O(r'\frac{-2x-1}{(x^{2}+x-6)\ln 10}', (-2*x-1)/((x**2+x-6)*log(10))),
   O(r'\frac{(2x+1)\cdot\ln 10}{x^{2}+x-6}', (2*x+1)*log(10)/(x**2+x-6)), O(r'\frac{(-2x-1)\cdot\ln 10}{x^{2}+x-6}', (-2*x-1)*log(10)/(x**2+x-6))],
  r"$f(x)=\log(6-x-x^2)$ ، $f'(x)=\dfrac{-1-2x}{(6-x-x^2)\ln10}$" "\n"
  r"نضرب البسط والمقام في $-1$: $f'(x)=\dfrac{2x+1}{(x^2+x-6)\ln10}$",
  truth=diff(log((2-x)*(x+3))/log(10), x), tag='مشتقة اللوغاريتم لأساس غير e'),
# [l3a] E (expected; WB u3-l3 #24-26: x = sin^2 t, y = 2 cos t), template 2026 #15: dy/dx in terms of t for x = sec^2 t, y = 4 tan t, where dy/dt
# = 4 sec^2 t cancels (published: sin^2 t with 4 cos t; paper 7: tan^2 t with 6 sec t; their mirrors cos^2/sin, cot^2/csc are the same items);
# options = dy/dx vs dx/dy x the 2 of (sec^2 t)' kept or lost (4 cot t)
Q('f25q14', U3[3], 'medium',
  F(r"إذا كان: $x=«0»\ ,\ y=«1»\ ,\ 0<t<\frac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'\sec^{2}t', sec(t)**2), (r'4\tan t', 4*tan(t))),
  [O(r'2\cot t', 2*cot(t)), O(r'\frac{1}{2}\tan t', tan(t)/2), O(r'4\cot t', 4*cot(t)), O(r'\frac{1}{4}\tan t', tan(t)/4)],
  r"$\dfrac{dx}{dt}=2\sec t\cdot\sec t\tan t=2\sec^2t\tan t$ ، $\dfrac{dy}{dt}=4\sec^2t$" "\n"
  r"$\dfrac{dy}{dx}=\dfrac{4\sec^2t}{2\sec^2t\tan t}=\dfrac{2}{\tan t}=2\cot t$",
  truth=diff(4*tan(t), t)/diff(sec(t)**2, t), tag='مشتقة المعادلات الوسيطية'),
# [l3f] E (expected; WB u3-l3 #16-17), template 2026 #9 (trig derivative + identity): the cot form cot^3 x + 3 cot x, where -csc^2 x factors
# out and 1 + cot^2 x = csc^2 x leaves -3 csc^4 x (published: 6 sin x - 2 sin^3 x -> 6 cos^3 x, cos^3 x - 3 cos x -> 3 sin^3 x, both with
# 1 - sin^2 = cos^2); options = the grid of f3q15: power (the factor csc^2 x lost when factoring) x sign ((cot x)' taken as +csc^2 x)
Q('f25q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'\cot^{3}x+3\cot x', cot(x)**3+3*cot(x))),
  [O(r'-3\csc^{4}x', -3*csc(x)**4), O(r'3\csc^{4}x', 3*csc(x)**4), O(r'-3\csc^{2}x', -3*csc(x)**2), O(r'3\csc^{2}x', 3*csc(x)**2)],
  r"$f'(x)=3\cot^2x\,(-\csc^2x)+3(-\csc^2x)=-3\csc^2x\,(\cot^2x+1)$" "\n"
  r"$=-3\csc^2x\cdot\csc^2x=-3\csc^4x$",
  truth=Dx(cot(x)**3+3*cot(x)), tag='قاعدة السلسلة مع الاقترانات المثلثية'),
# [l4c] E (expected; WB u3-l4 #4: x sin y - y cos x = 1 type), template 2026 #16: 2x sin y + y sin x = 0 at (pi, pi), a sin-sin relation where
# both sines vanish and both cosines are -1 (published: x sin y - y cos x = 0 at (pi/2, pi); paper 2: x cos y + y sin x = 0 at (pi, 3pi/2);
# paper 17: 2y cos x = x cos y at (3pi/2, 5pi/2)); options = sign (cos pi taken as 1 in one term) x reciprocal (the division inverted)
Q('f25q16', U3[4], 'medium',
  F(r"إذا كان: $«0»=0$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(\pi,\,\pi)$ هي:", (r'2x\sin y+y\sin x', 2*x*sin(y)+y*sin(x))),
  [O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{2}', R(1, 2)), O('-2', -2), O('2', 2)],
  r"$2\sin y+2x\cos y\dfrac{dy}{dx}+\sin x\dfrac{dy}{dx}+y\cos x=0$" "\n"
  r"عند $(\pi,\,\pi)$: $0-2\pi\dfrac{dy}{dx}+0-\pi=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac12$",
  truth=imp(2*x*sin(y)+y*sin(x), (pi, pi)), tag='الاشتقاق الضمني عند نقطة'),
# [n25-17] NEW (not in papers 1-10; another form in f12q16): logarithmic differentiation of a QUOTIENT with fixed exponents, y = (2x - 1)^3 / sqrt(x^2 + 3): log laws
# first (3 ln(2x - 1) - 1/2 ln(x^2 + 3)), then d/dx(ln y); source: the 2008 book's logarithmic differentiation of products and quotients (the
# papers only use variable exponents, codes 9b1, 9b2); template 2023 #10 (d/dx(ln y) asked); options = the chain factor 2 of (2x - 1) kept or
# lost x the minus of the quotient's log kept or turned into a plus
Q('f25q17', U3[4], 'medium',
  F(r"إذا كان: $y=«0»\ ,\ x>\frac{1}{2}$ ، فإنّ $\dfrac{d}{dx}(\ln y)$ هي:", (r'\frac{(2x-1)^{3}}{\sqrt{x^{2}+3}}', (2*x-1)**3/sqrt(x**2+3))),
  [O(r'\frac{6}{2x-1}-\frac{x}{x^{2}+3}', 6/(2*x-1)-x/(x**2+3)), O(r'\frac{6}{2x-1}+\frac{x}{x^{2}+3}', 6/(2*x-1)+x/(x**2+3)),
   O(r'\frac{3}{2x-1}-\frac{x}{x^{2}+3}', 3/(2*x-1)-x/(x**2+3)), O(r'\frac{3}{2x-1}+\frac{x}{x^{2}+3}', 3/(2*x-1)+x/(x**2+3))],
  r"$\ln y=3\ln(2x-1)-\frac12\ln\left(x^2+3\right)$" "\n"
  r"$\dfrac{d}{dx}(\ln y)=3\cdot\dfrac{2}{2x-1}-\dfrac12\cdot\dfrac{2x}{x^2+3}=\dfrac{6}{2x-1}-\dfrac{x}{x^2+3}$",
  truth=Dx(log((2*x-1)**3/sqrt(x**2+3))), tag='الاشتقاق اللوغاريتمي'),
# [n25-18] NEW (not in papers 1-20): related rates with similar triangles, a boy 1.6 m tall walking TOWARD a lamp post 4.8 m high at 1.5 m/s
# (figure): the rate of change of the length of his shadow, negative; source: unit bank u3 (a man walking AWAY from a lamp post; here the other
# direction and other numbers) and the 2008 book's related rates; template 2023 #11 (a distance rate with its sign) with the applied figure of
# 2026 #18; options = sign (dx/dt = -1.5 while approaching) x the similar triangles s/1.6 = (x + s)/4.8 vs s/1.6 = x/4.8 (the whole base taken as x)
Q('f25q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي عمود إنارة ارتفاعه $4.8\ \text{m}$ ، وولدًا طوله $1.6\ \text{m}$ يسير مقتربًا منه في خطّ مستقيم بسرعة $1.5\ \text{m/s}$. معدّل تغيّر طول ظلّ الولد عند أيّ لحظة هو:",
  [O('-0.75', -R(3, 4), units='m/s'), O('0.75', R(3, 4), units='m/s'), O('-0.5', -R(1, 2), units='m/s'), O('0.5', R(1, 2), units='m/s')],
  r"من تشابه المثلثين: $\dfrac{s}{1.6}=\dfrac{x+s}{4.8} \Rightarrow 4.8s=1.6x+1.6s \Rightarrow 3.2s=1.6x \Rightarrow s=\dfrac{x}{2}$" "\n"
  r"الولد يقترب، إذن $\dfrac{dx}{dt}=-1.5\ \text{m/s}$ ، و $\dfrac{ds}{dt}=\dfrac12\cdot\dfrac{dx}{dt}=\dfrac12\times(-1.5)=-0.75\ \text{m/s}$",
  truth=lambda: diff(solve(R(24, 5)*S25_ - R(8, 5)*(X25_ + S25_), S25_)[0], X25_)*(-R(3, 2)),
  figure=figure('f25q18', fig_shadow25(), 3.6, 2.9), tag='معدلات مرتبطة: الظل وتشابه المثلثات'),
]
