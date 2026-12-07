"""Full-year mock paper 21, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names its model:
2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary); NEW = an idea no item of papers
1-20 uses, written with a ministry template and no harder than the ministry items of its lesson."""
import numpy as np
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
CA21Q10, CB21Q10 = symbols('a b')                # f21q10: the constants of f(x) = a e^(2x) + b
CB21Q14 = symbols('b')                           # f21q14: the coefficient b in the exponent of 2^(x^2 + bx)
F21Q15 = [(0, 1), (4, 3), (6, 0)]                # f21q15: graph of f; slope 1/2 on [0, 4] (f(2) = 2), -3/2 on [4, 6]
G21Q15 = [(0, 5), (4, 1), (6, 3)]                # f21q15: graph of g; slope -1 on [0, 4] (g(2) = 3), 1 on [4, 6]


def fig_ice21():
    """f21q18: a melting cylindrical block of ice; the radius r of the top and the height h are marked (letters only: the values are in the stem)."""
    def draw(fig, ax):
        from matplotlib.patches import Ellipse
        ax.set_aspect('equal'); ax.axis('off')
        W, H, e_ = 3.2, 4.2, 0.8
        ax.fill_between([-W/2, W/2], [0, 0], [H, H], color='#d6ecfa', lw=0)
        ax.add_patch(Ellipse((0, 0), W, e_, color='#d6ecfa', ec='#333333', lw=1.4))
        ax.add_patch(Ellipse((0, H), W, e_, color='#eaf6fd', ec='#333333', lw=1.4))
        ax.plot([-W/2, -W/2], [0, H], color='#333333', lw=1.6); ax.plot([W/2, W/2], [0, H], color='#333333', lw=1.6)
        ax.plot([0, W/2], [H, H], color='#1f5fbf', lw=1.3)
        ax.plot(0, H, 'o', color='#1f5fbf', ms=3.5, zorder=5)
        ax.text(W/4, H + 0.12, r'$r$', fontsize=13, color='#1f5fbf', ha='center')
        ax.annotate('', (W/2 + 0.45, 0), (W/2 + 0.45, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(W/2 + 0.62, H/2 - 0.12, r'$h$', fontsize=13, color='#d04a1a')
        ax.set_xlim(-W/2 - 0.3, W/2 + 1.2); ax.set_ylim(-0.6, H + 0.75)
    return draw


A21_2 = [
# ---------------- unit 3
# [6i] 2024 #6: x where the tangent to e^(-x) + 3x is parallel to 3x + 3y - 1 = 0 (slope -1), a NEGATIVE exponent whose chain factor -1 enters
# f'(x) = 3 - e^(-x) (published and used: ln x^4, 3x - 4 ln x, e^(2x) - 5x, 2e^x - 5x); options = slope sign (-a/b = -1 vs a/b = 1: e^(-x) = 4 or 2)
# x the minus of e^(-x) = c kept or lost when taking ln (x = -ln c vs ln c)
Q('f21q9', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ الإحداثي $x$ للنقطة التي يكون عندها المماس موازيًا للمستقيم الذي معادلته: $3x+3y-1=0$ هو:", (r'e^{-x}+3x', exp(-x)+3*x)),
  [O(r'-\ln 4', -log(4)), O(r'\ln 4', log(4)), O(r'-\ln 2', -log(2)), O(r'\ln 2', log(2))],
  r"ميل المستقيم $-\frac33=-1$ ، و $f'(x)=-e^{-x}+3$" "\n"
  r"$-e^{-x}+3=-1 \Rightarrow e^{-x}=4 \Rightarrow -x=\ln4 \Rightarrow x=-\ln4$",
  truth=lambda: [r_ for r_ in solve(Dx(exp(-x)+3*x)+1, x) if r_.is_real][0], tag='مماس يوازي مستقيمًا معلومًا'),
# [n21-10] NEW (not in papers 1-20): the unknown constants of a curve from its given tangent line, y = 4x + 1 tangent to f(x) = a e^(2x) + b at x = 0:
# a from the slope f'(0) = 2a = 4, then b from f(0) = a + b = 1; source: the tangent exercises of the 2008 book (u3-l1, a curve with unknown constants and a
# given tangent); template 2024 #6 (a condition on the tangent of e^x - kx gives the unknown); options = the chain factor 2 of e^(2x) kept or lost (a = 2 vs 4)
# x f(0) matched with the y-value 1 of the line at x = 0 or with its slope 4
Q('f21q10', U3[1], 'medium',
  F(r"إذا كان المستقيم: $y=4x+1$ مماسًّا لمنحنى الاقتران: $f(x)=«0»$ عند $x=0$ ، حيث $a$ و $b$ ثابتان، فإنّ قيمة الثابت $b$ هي:",
    (r'ae^{2x}+b', CA21Q10*exp(2*x)+CB21Q10)),
  [O('-1', -1), O('-3', -3), O('2', 2), O('0', 0)],
  r"الميل: $f'(x)=2ae^{2x} \Rightarrow f'(0)=2a=4 \Rightarrow a=2$" "\n"
  r"نقطة التماس على المستقيم: $y(0)=4(0)+1=1$ ، إذن $f(0)=a+b=1 \Rightarrow b=1-2=-1$",
  truth=lambda: solve([Dx(CA21Q10*exp(2*x)+CB21Q10).subs(x, 0)-4, (CA21Q10*exp(2*x)+CB21Q10).subs(x, 0)-1], [CA21Q10, CB21Q10])[CB21Q10],
  tag='ثابتان من مماس معلوم'),
# [7a] 2023 #2 (f'(x) of (x - a) cos x, the answer written in the product-rule form): a factor (a - x) times SIN x, (4 - x) sin x (published: (x - 3) cos x,
# e^x(cos x - sin x); f3q12: (2 - x) cos x); options = (sin x)' taken as -cos x x (4 - x)' taken as +1, as the model
Q('f21q11', U3[2], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'(4-x)\sin x', (4-x)*sin(x))),
  [O(r'-\sin x+(4-x)\cos x', -sin(x)+(4-x)*cos(x)), O(r'-\sin x+(x-4)\cos x', -sin(x)+(x-4)*cos(x)),
   O(r'\sin x+(4-x)\cos x', sin(x)+(4-x)*cos(x)), O(r'\sin x+(x-4)\cos x', sin(x)+(x-4)*cos(x))],
  r"قاعدة الضرب: $f'(x)=(4-x)'\sin x+(4-x)(\sin x)'$" "\n" r"$(4-x)'=-1$ ، $(\sin x)'=\cos x$ ، إذن $f'(x)=-\sin x+(4-x)\cos x$",
  truth=Dx((4-x)*sin(x)), tag='مشتقة الضرب'),
# [7d] 2025 #6 (dy/dx of (a + sin 2x)/(b + cos 2x), the numerator simplified by sin^2 + cos^2 = 1): the roles swapped, cos 2x over 1 + sin 2x (published:
# (3 + sin 2x)/(2 + cos 2x), (2 + sin 2x)/(4 + cos 2x); f7q12, f18q12: (1 +- sin 2x)/(c - cos 2x)); here the numerator -2 sin 2x - 2 = -2(1 + sin 2x) cancels one
# factor of the denominator; options = sign of the constant (the quotient rule taken as u v' - u' v) x the factor cancelled or the numerator taken as -2 alone
# (the term -2 sin 2x lost, the denominator kept squared)
Q('f21q12', U3[2], 'hard',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'\frac{\cos 2x}{1+\sin 2x}', cos(2*x)/(1+sin(2*x)))),
  [O(r'\frac{-2}{1+\sin 2x}', -2/(1+sin(2*x))), O(r'\frac{2}{1+\sin 2x}', 2/(1+sin(2*x))),
   O(r'\frac{-2}{(1+\sin 2x)^{2}}', -2/(1+sin(2*x))**2), O(r'\frac{2}{(1+\sin 2x)^{2}}', 2/(1+sin(2*x))**2)],
  r"$f'(x)=\dfrac{-2\sin 2x\,(1+\sin 2x)-\cos 2x\cdot 2\cos 2x}{(1+\sin 2x)^2}=\dfrac{-2\sin 2x-2(\sin^2 2x+\cos^2 2x)}{(1+\sin 2x)^2}$" "\n"
  r"$=\dfrac{-2(1+\sin 2x)}{(1+\sin 2x)^2}=\dfrac{-2}{1+\sin 2x}$",
  truth=Dx(cos(2*x)/(1+sin(2*x))), tag='مشتقة القسمة'),
# [8d2] 2023 #8 (parametric with a constant dy/dx: x = tan^2 t, y = sec^2 t): a double angle, x = cos 2t, y = 3 sin^2 t, where dy/dt = 6 sin t cos t = 3 sin 2t
# (published: tan^2/sec^2, cot^2/csc^2; f1q13: 3 sin^2 t, 2 cos^2 t); options = sign of (cos 2t)' x the chain factor 2 of cos 2t kept or lost
Q('f21q13', U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، حيث: $0<t<\frac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ تساوي:",
    (r'\cos 2t', cos(2*t)), (r'3\sin^{2}t', 3*sin(t)**2)),
  [O(r'-\frac{3}{2}', -R(3, 2)), O(r'\frac{3}{2}', R(3, 2)), O('-3', -3), O('3', 3)],
  r"$\dfrac{dx}{dt}=-2\sin 2t$ ، $\dfrac{dy}{dt}=6\sin t\cos t=3\sin 2t$" "\n" r"$\dfrac{dy}{dx}=\dfrac{3\sin 2t}{-2\sin 2t}=-\dfrac32$",
  truth=simplify(diff(3*sin(t)**2, t)/diff(cos(2*t), t)), tag='مشتقة المعادلات الوسيطية'),
# [8c1] 2026r #8 (x of the horizontal tangent of a^(quadratic)): the reverse question on the same object, the horizontal tangent at x = 3 is given and the
# coefficient b of 2^(x^2 + bx) is asked (published: x asked for 2^(4 - x^2), 4^(2x - x^2), 3^(x^2 + 4x), 2^(5 - 4x - x^2)); options = sign x the factor 2 of
# (x^2)' kept or lost (x + b = 0 -> b = -3)
Q('f21q14', U3[3], 'easy',
  F(r"إذا كان لمنحنى الاقتران: $f(x)=«0»$ مماس أفقي عند $x=3$ ، حيث $b$ ثابت، فإنّ قيمة الثابت $b$ هي:", (r'2^{x^{2}+bx}', 2**(x**2+CB21Q14*x))),
  [O('-6', -6), O('6', 6), O('-3', -3), O('3', 3)],
  r"$f'(x)=(2x+b)\,2^{x^2+bx}\ln2$ ، والمقدار $2^{x^2+bx}\ln2$ لا يساوي صفرًا" "\n" r"$f'(3)=0 \Rightarrow 6+b=0 \Rightarrow b=-6$",
  truth=lambda: solve(Dx(2**(x**2+CB21Q14*x)).subs(x, 3), CB21Q14)[0], tag='نقاط المماس الأفقي'),
# [8k1] 2026 #14 (h = f^2 - g from two piecewise-linear graphs): a CUBE, h = f^3 + 2g at x = 2 (f(2) = 2, f'(2) = 1/2, g'(2) = -1; published forms: f^2 - g,
# g^2 + 3f, f^2 + g^2, (f - g)^2, f^2 + 3g, 2f - g^2, f^2 - 2g, g^2 + 2f, f(g(x)); none with a cube); options = sign of f'(2) x sign of g'(2), as the model
Q('f21q15', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=\big(f(x)\big)^{3}+2g(x)$ ، فإنّ $h'(2)$ هي:",
  [O('4', 4), O('-8', -8), O('8', 8), O('-4', -4)],
  r"$h'(x)=3\big(f(x)\big)^2f'(x)+2g'(x)$" "\n"
  r"من الشكل: $f(2)=2$ ، $f'(2)=\frac12$ ، $g'(2)=-1$ ، إذن $h'(2)=3(4)\left(\frac12\right)+2(-1)=6-2=4$",
  truth=lambda: (lambda fv, fs, gv, gs: 3*fv(2)**2*fs(2) + 2*gs(2))(*pw(F21Q15), *pw(G21Q15)),
  figure=figure('f21q15', draw_two(F21Q15, G21Q15, 6, 5, (4.1, 3.3), (0.3, 5.2)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [9b1] 2023 #10: d/dx(ln y) for a variable base and exponent; here the SAME function in the base and the exponent, y = (sin x)^(sin x) on (0, pi)
# (the book's x^x with u = sin x; published and used: x^(x^n), x^(3x), (sin x)^x, x^(e^x), x^(cos x), x^(4 - x), (x^2 + 1)^x, (ln x)^x; x^(ln x) and
# x^(1/x) are the models' functions); options = sign of the product rule x the chain factor cos x of ln(sin x) kept or lost (sin x . 1/sin x = 1)
Q('f21q16', U3[4], 'easy',
  F(r"إذا كان: $y=«0»\ ,\ 0<x<\pi$ ، فإنّ $\dfrac{d}{dx}(\ln y)$ هي:", (r'(\sin x)^{\sin x}', sin(x)**sin(x))),
  [O(r'\cos x\ln(\sin x)+\cos x', cos(x)*log(sin(x))+cos(x)), O(r'\cos x\ln(\sin x)-\cos x', cos(x)*log(sin(x))-cos(x)),
   O(r'\cos x\ln(\sin x)+1', cos(x)*log(sin(x))+1), O(r'\cos x\ln(\sin x)-1', cos(x)*log(sin(x))-1)],
  r"$\ln y=\sin x\,\ln(\sin x)$" "\n"
  r"$\dfrac{d}{dx}(\ln y)=\cos x\ln(\sin x)+\sin x\cdot\dfrac{\cos x}{\sin x}=\cos x\ln(\sin x)+\cos x$",
  truth=Dx(expand_log(log(sin(x)**sin(x)), force=True)), tag='الاشتقاق اللوغاريتمي'),
# [n21-17] NEW (not in papers 1-10; another form in f18q16): x given explicitly as a function of y, x = y^3 + 2y - 1: dy/dx at (2, 1) by differentiating both sides with respect to x
# (1 = (3y^2 + 2) dy/dx), i.e. the reciprocal of dx/dy; source: the implicit-differentiation lesson of the 2008 book (a relation solved for x); template 2026 #16
# (implicit slope at a point, unit-fraction options); options = dy/dx vs its reciprocal dx/dy x the y-coordinate used (y = 1) or the x-coordinate (y = 2 put in)
Q('f21q17', U3[4], 'medium',
  F(r"إذا كانت: $x=«0»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(2,\,1)$ هي:", (r'y^{3}+2y-1', y**3+2*y-1)),
  [O(r'\frac{1}{5}', R(1, 5)), O('5', 5), O(r'\frac{1}{14}', R(1, 14)), O('14', 14)],
  r"باشتقاق الطرفين بالنسبة إلى $x$: $1=3y^2\dfrac{dy}{dx}+2\dfrac{dy}{dx}=(3y^2+2)\dfrac{dy}{dx}$" "\n"
  r"عند $(2,\,1)$ (أي $y=1$): $1=5\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=\dfrac15$",
  truth=imp(x-(y**3+2*y-1), (2, 1)), tag='مشتقة علاقة x فيها بدلالة y'),
# [n21-18] NEW (not in papers 1-20): a cylinder whose radius AND height change together (the product rule inside V = pi r^2 h): a melting cylindrical block of
# ice (figure), r falls at 0.5 cm/min and h at 1 cm/min, dV/dt when r = 3 cm, h = 8 cm; source: the related-rates exercises of the 2008 book (a volume with two
# changing dimensions); template 2026 #18 (cylinder figure, V = pi r^2 h, units in the stem and the options; there r is fixed); options = list of the three
# likely mistakes (h treated as a constant: -24 pi; r treated as a constant: -9 pi; the 2 of (r^2)' lost: -21 pi)
Q('f21q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي قطعة جليد على شكل أسطوانة دائرية قائمة، تذوب محافظةً على شكلها، فيتناقص طول نصف قطر قاعدتها $r$ بمعدّل $0.5\ \text{cm/min}$ ، ويتناقص ارتفاعها $h$ بمعدّل $1\ \text{cm/min}$ ، فإنّ معدّل تغيّر حجم قطعة الجليد عندما $r=3\ \text{cm}$ ، $h=8\ \text{cm}$ هو:",
  [O(r'-33\pi', -33*pi, units='cm^3/min'), O(r'-24\pi', -24*pi, units='cm^3/min'), O(r'-9\pi', -9*pi, units='cm^3/min'), O(r'-21\pi', -21*pi, units='cm^3/min')],
  r"$V=\pi r^2h \Rightarrow \dfrac{dV}{dt}=\pi\left(2r\dfrac{dr}{dt}\,h+r^2\dfrac{dh}{dt}\right)$" "\n"
  r"$\dfrac{dV}{dt}=\pi\big(2(3)(-0.5)(8)+9(-1)\big)=\pi(-24-9)=-33\pi\ \text{cm}^3\text{/min}$",
  truth=lambda: diff(pi*(3-t/2)**2*(8-t), t).subs(t, 0),
  figure=figure('f21q18', fig_ice21(), 2.6, 3.0), tag='معدلات مرتبطة: أسطوانة'),
]
