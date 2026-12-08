"""Full-year mock paper 40, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F40Q9 = 8*sin(x)                                # f40q9: f(x); f f' = 64 sin x cos x = 32 sin 2x
F40Q11 = [(0, 2), (2, 0), (6, 4)]               # f40q11: graph of f; f(1) = 1 on the falling piece of slope -1
G40Q11 = [(0, 3), (3, 3), (6, 6)]               # f40q11: graph of g; horizontal on [0, 3], so g(1) = 3 and g'(1) = 0
F40Q12 = 2**(6*x - x**2 - 5)                    # f40q12: f(x); the exponent is -(x - 1)(x - 5), its vertex (3, 4)
F40Q13 = cbrt(5 + log(x))                       # f40q13: f(x)
F40Q14 = (log(x**2 + 7)/log(2))**2              # f40q14: f(x) = (log_2(x^2 + 7))^2
C40Q15 = x**2 + 2*x*y + 3*y**2                  # f40q15: the left side of the relation (= 12)


def h40q11():
    """f40q11: h'(1) for h = f/(x + g) read from the two graphs (the denominator's derivative is 1 + g'(1) = 1, not 0)."""
    fv, fs = pw(F40Q11)
    gv, gs = pw(G40Q11)
    den, dden = 1 + gv(1), 1 + gs(1)
    return (fs(1)*den - fv(1)*dden)/den**2


def common_slope40(eq, pts):
    """f40q15: the slope dy/dx of the relation eq = 0 at every point of pts when it is one common value (else None)."""
    m_ = {simplify(imp(eq, p_)) for p_ in pts}
    return m_.pop() if len(m_) == 1 else None


def fig_camera40():
    """f40q17: a traffic camera on a gantry 24 m above a straight road, a car moving away from the point O right below it, the
    distance x along the road and the angle theta at the camera between the vertical and the line of sight (generic position)."""
    def draw(fig, ax):
        from matplotlib.patches import Rectangle, Arc, Circle
        ax.set_aspect('equal'); ax.axis('off')
        H, px = 3.2, 3.9
        ax.plot([-1.9, 6.4], [0, 0], color='#888888', lw=6, solid_capstyle='butt', zorder=1)
        ax.plot([-1.9, 6.4], [0, 0], color='white', lw=0.8, ls=(0, (4, 4)), zorder=2)
        ax.plot([-0.9, -0.9], [0.05, H + 0.35], color='#555555', lw=2.2, zorder=2)
        ax.plot([-0.9, 0.5], [H + 0.35, H + 0.35], color='#555555', lw=2.2, zorder=2)
        ax.add_patch(Rectangle((-0.22, H - 0.02), 0.44, 0.3, fc='#333333', ec='#333333', zorder=4))
        ax.plot([0, 0], [0, H], color='#555555', lw=1, ls='--', zorder=3)
        ax.add_patch(Rectangle((px - 0.45, 0.12), 0.9, 0.34, fc='#d04a1a', ec='#d04a1a', zorder=5))
        ax.add_patch(Rectangle((px - 0.25, 0.46), 0.5, 0.22, fc='#d04a1a', ec='#d04a1a', zorder=5))
        ax.add_patch(Circle((px - 0.26, 0.12), 0.11, color='#333333', zorder=6))
        ax.add_patch(Circle((px + 0.26, 0.12), 0.11, color='#333333', zorder=6))
        ax.plot([0, px], [H, 0.5], color='#1f5fbf', lw=1.3, zorder=4)
        phi = math.degrees(math.atan2(0.5 - H, px))
        ax.add_patch(Arc((0, H), 1.5, 1.5, theta1=-90, theta2=phi, color='#1f5fbf', lw=1.1, zorder=4))
        ax.text(0.22, H - 1.25, r'$\theta$', fontsize=12, color='#1f5fbf')
        ax.annotate('', (-1.45, 0), (-1.45, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(-1.6, H/2, r'$24\ \mathrm{m}$', fontsize=10, ha='right', va='center')
        ax.text(-0.12, -0.55, r'$O$', fontsize=12, ha='center')
        ax.annotate('', (0, -0.95), (px, -0.95), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(px/2, -1.4, r'$x$', fontsize=12, ha='center')
        ax.annotate('', (px + 1.6, 0.95), (px + 0.3, 0.95), arrowprops=dict(arrowstyle='-|>', color='#d04a1a', lw=1.4))
        ax.set_xlim(-3.2, 6.6); ax.set_ylim(-1.65, H + 0.7)
    return draw


A40_2 = [
# ---------------- unit 3
# [6o] 2026 #9: f(x) x f'(x) collapses to a double angle; earlier uses: f4q9, f10q9, f19q10, f25q9 (every combination of sin x and cos x with
# equal coefficients, and the one-term 2 cos x, always asked as an expression in x); here another question on the object: its VALUE at
# x = pi/12, where sin x and cos x are not table values, so only the double angle gives it: f = 8 sin x, f f' = 64 sin x cos x = 32 sin 2x,
# 32 sin(pi/6) = 16; options = sign ((sin x)' taken as -cos x) x the 1/2 of 2 sin x cos x = sin 2x kept or lost (64 sin x cos x read as 64 sin 2x: 32)
Q('f40q9', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ قيمة $f\left(\frac{\pi}{12}\right)\times f'\left(\frac{\pi}{12}\right)$ هي:", (r'8\sin x', F40Q9)),
  [O('16', 16), O('-16', -16), O('32', 32), O('-32', -32)],
  r"$f'(x)=8\cos x$ ، إذن $f(x)\times f'(x)=64\sin x\cos x=32(2\sin x\cos x)=32\sin2x$" "\n"
  r"$f\left(\frac{\pi}{12}\right)\times f'\left(\frac{\pi}{12}\right)=32\sin\frac{\pi}{6}=32\times\frac12=16$",
  truth=(F40Q9*Dx(F40Q9)).subs(x, pi/12), tag='مشتقات الاقترانات المثلثية'),
# [7g] 2026 #10: a cube root and a polynomial with the constant b, f'(-1) given -> b; earlier uses: f6q10, f9q10, f10q11, f14q11, f28q12 (b always
# in the polynomial factor: cbrt(x)(2x + b) at -1, the fourth root at 1, sqrt(x)(b - x) at 9, a cube root at -8, cbrt(x^2)(x + b) at 8;
# published: cbrt(x)(b - x), cbrt(x)(x^2 + b), sqrt(x)(x + b), sqrt(x)(x^2 + b)); here b ADDED TO THE ROOT, (cbrt(x) + b)(x + 10), at the
# model's a = -1, so b enters through the second term of the product rule; options = small integers, the model's grid: the 1/3 of the root
# kept or dropped (9 + (-1 + b) = 9: 1) x cbrt(-1) = -1 or taken as 1 (3 + (1 + b) = 9: 5)
Q('f40q10', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(-1)=9$ ، فإنّ قيمة الثابت $b$ هي:", (r'\left(\sqrt[3]{x}+b\right)(x+10)', (cbrt(x) + b)*(x + 10))),
  [O('7', 7), O('1', 1), O('5', 5), O('-1', -1)],
  r"$f'(x)=\dfrac{1}{3\sqrt[3]{x^2}}(x+10)+\left(\sqrt[3]{x}+b\right)(1)$" "\n"
  r"$f'(-1)=\dfrac{1}{3(1)}(9)+(-1+b)=2+b=9 \Rightarrow b=7$",
  truth=lambda: solve(diff((-(-x)**R(1, 3) + b)*(x + 10), x).subs(x, -1) - 9, b)[0], tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [7c5] 2026r #3 (h = f/(g + c) from two graphs, g horizontal at a, so one term of the quotient rule vanishes): another question on the object,
# the constant c replaced by x, h = f/(x + g) at x = 1 where g is horizontal; the denominator's derivative is 1 + g'(1) = 1, NOT 0, so no term
# vanishes and the pattern's shortcut is the trap (published: f/(g + 2) at 2, f/g twice; f3q11: f/(g + 3) at 3, f18q11: f/(g - 1) at 4,
# f30q11: (f - 1)/g at 2 with f horizontal); f falls from (0, 2) to (2, 0), so f(1) = 1, f'(1) = -1 (review: the first graph (0, 0), (2, 4),
# (6, 2) read at x = 1 was the published graph of m6q16 and u3e1q8, read at the same point); options = sign (the numerator of the quotient
# rule in the reversed order) x the 1 of (x)' kept or lost (-1/4 = f'(1)/(1 + g(1)), the denominator treated as a constant)
Q('f40q11', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=\dfrac{f(x)}{x+g(x)}$ ، فإنّ $h'(1)$ هي:",
  [O(r'-\frac{5}{16}', -R(5, 16)), O(r'\frac{5}{16}', R(5, 16)), O(r'-\frac{1}{4}', -R(1, 4)), O(r'\frac{1}{4}', R(1, 4))],
  r"من الشكل: $f(1)=1$ ، $f'(1)=-1$ ، $g(1)=3$ ، $g'(1)=0$ (قطعة أفقية)" "\n"
  r"$h'(1)=\dfrac{f'(1)\big(1+g(1)\big)-f(1)\big(1+g'(1)\big)}{\big(1+g(1)\big)^2}=\dfrac{(-1)(4)-(1)(1)}{16}=-\dfrac{5}{16}$",
  truth=h40q11,
  figure=figure('f40q11', draw_two(F40Q11, G40Q11, 6, 6, (5.0, 2.2), (4.5, 5.6)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [8c1] 2026r #8 (x of the horizontal tangent of a^(quadratic)): another question on the object, the EQUATION of the horizontal tangent, so the
# height f(3) = 2^4 = 16 is needed too; 2^(6x - x^2 - 5) = 2^(-(x - 1)(x - 5)) (published: 2^(4 - x^2), 4^(2x - x^2); f5q14: 3^(x^2 + 4x),
# f17q14: 2^(5 - 4x - x^2), f21q14: b of 2^(x^2 + bx) from the x of the tangent, all asking a number on the x-axis); options = list of lines:
# the exponent's value 4 not raised (y = 4), the x of the point written as the line (x = 3), the height 2^0 = 1 where the exponent vanishes
# (x = 1, 5: the zeros of the exponent, as the model's options)
Q('f40q12', U3[3], 'easy',
  F(r"معادلة المماس الأفقي لمنحنى الاقتران: $f(x)=«0»$ هي:", (r'2^{6x-x^{2}-5}', F40Q12)),
  [O(r'y=16', y - 16, 'rel'), O(r'y=4', y - 4, 'rel'), O(r'x=3', x - 3, 'rel'), O(r'y=1', y - 1, 'rel')],
  r"$f'(x)=2^{6x-x^2-5}\cdot\ln2\cdot(6-2x)$ ، و $2^{6x-x^2-5}\ln2\ne0$ ، إذن $6-2x=0 \Rightarrow x=3$" "\n"
  r"$f(3)=2^{18-9-5}=2^{4}=16$ ، فالمماس الأفقي هو المستقيم $y=16$",
  truth=lambda: (lambda x0: y - F40Q12.subs(x, x0))(solve(Dx(F40Q12), x)[0]), tag='مشتقة الاقتران الأسي'),
# [8b] 2023 #6 (f'(x) of sqrt(ln x) written through f(x)): a CUBE root, cbrt(5 + ln x), whose derivative 1/(3x (5 + ln x)^(2/3)) is written with
# the SQUARE of f(x) (published: sqrt(6 + ln x), sqrt(2 ln x); f1q15: sqrt(1 - ln x), f16q15: sqrt(2 + 3 ln x), f30q13: sqrt(e^(4x) + 1), all
# square roots, so f(x) appears to the first power); options = f(x)^2 vs f(x) (the square root's habit: u'/(3f)) x the derivative of ln x
# kept as 1/x or inverted to x
Q('f40q13', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>1$ ، فإنّ $f'(x)$ هي:", (r'\sqrt[3]{5+\ln x}', F40Q13)),
  [OptF(r'\frac{1}{3x\left(f(x)\right)^{2}}', 1/(3*x*F40Q13**2), F40Q13), OptF(r'\frac{1}{3x\,f(x)}', 1/(3*x*F40Q13), F40Q13),
   OptF(r'\frac{x}{3\left(f(x)\right)^{2}}', x/(3*F40Q13**2), F40Q13), OptF(r'\frac{x}{3f(x)}', x/(3*F40Q13), F40Q13)],
  r"$f(x)=(5+\ln x)^{\frac13} \Rightarrow f'(x)=\dfrac13(5+\ln x)^{-\frac23}\cdot\dfrac1x=\dfrac{1}{3x\left(\sqrt[3]{5+\ln x}\right)^2}=\dfrac{1}{3x\left(f(x)\right)^2}$",
  truth=Dx(F40Q13), tag='قاعدة السلسلة مع اللوغاريتم'),
# [8f4] 2025s #11 (f'(a) of (log_2(x - 1))^n with an integer log value): a QUADRATIC inner function, (log_2(x^2 + 7))^2 at x = 3 where the log
# is 4, so the chain factor is 2x = 6 (published: (log_2(x + 1))^4 at 3, (log_3(x + 1))^2 at 8; f4q13: (log_2(x - 3))^3 at 7, f13q14:
# (log_3(x + 2))^3 at 7, f26q14: (log_5(2x + 5))^2 at 10, all with a linear inner; review: not (log_2(x^2 + 4))^2 at 2, the square of u3e3q8's
# log_2(x^2 + 4) at 2); options = list c/ln 2 as the model: the chain factor 2x kept or dropped (1/(2 ln 2)) x the outer factor
# 2 log_2 16 = 8 kept or forgotten (3/(8 ln 2), 1/(16 ln 2))
Q('f40q14', U3[3], 'medium',
  r"إذا كان: $f(x)=\left(\log_{2}(x^{2}+7)\right)^{2}$ ، فإنّ $f'(3)$ هي:",
  [O(r'\frac{3}{\ln 2}', 3/log(2)), O(r'\frac{1}{2\ln 2}', 1/(2*log(2))), O(r'\frac{3}{8\ln 2}', 3/(8*log(2))), O(r'\frac{1}{16\ln 2}', 1/(16*log(2)))],
  r"$f'(x)=2\log_2(x^2+7)\cdot\dfrac{2x}{(x^2+7)\ln2}$" "\n"
  r"$3^2+7=16$ ، $\log_216=4$ ، إذن $f'(3)=2(4)\cdot\dfrac{6}{16\ln2}=\dfrac{3}{\ln2}$",
  truth=Dx(F40Q14).subs(x, 3), tag='مشتقة اللوغاريتم لأساس غير e'),
# [l4h] E (expected; WB u3-l4 #16: x^2 + xy + y^2 = 7, its x-intercepts and the tangents there), template 2026 #17: another question on the same
# object, the points where the curve meets the y-AXIS, x^2 + 2xy + 3y^2 = 12 at (0, 2) and (0, -2), and the common slope -1/3 of the tangents
# there (published: x-intercepts of 3x^2 + xy + y^2 = 12; f10q16, f16q17: the common slope at the x-intercepts, f30q16: the tangent at the
# positive x-intercept); options = list: sign, reciprocal (dx/dy), the common slope -1 at the x-intercepts (+-2 sqrt3, 0), the usual question
Q('f40q15', U3[4], 'medium',
  F(r"إذا قطع منحنى العلاقة: $«0»=12$ المحور $y$ في نقطتين، فإنّ ميل المماس لمنحنى العلاقة عند كلٍّ من هاتين النقطتين هو:", (r'x^{2}+2xy+3y^{2}', C40Q15)),
  [O(r'-\frac{1}{3}', -R(1, 3)), O(r'\frac{1}{3}', R(1, 3)), O('-3', -3), O('-1', -1)],
  r"عند $x=0$: $3y^2=12 \Rightarrow y=\pm2$ ، والنقطتان $(0,\,2)$ و $(0,\,-2)$" "\n"
  r"$2x+2y+2x\dfrac{dy}{dx}+6y\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{x+y}{x+3y}$ ، وعند $(0,\,\pm2)$: $\dfrac{dy}{dx}=-\dfrac{y}{3y}=-\dfrac13$",
  truth=lambda: common_slope40(C40Q15 - 12, [(0, 2), (0, -2)]), tag='مماس منحنى علاقة ضمنية'),
# [9a2] 2023 #9 (y^2 = k cos(c e^(ln x)) at a point, simplify e^(ln x) first): a TANGENT, y^2 = 4 tan(pi/8 e^(ln x)) at (2, 2), the angle pi/4
# where sec^2 = 2 (published: 2 cos(pi/3 e^(ln x)) at (1, 1), 2 cos(pi/6 e^(ln x)) at (2, 1); f3q16: k sin at (1, 2), f15q16: 2 sqrt3
# cos(pi/12 e^(ln x)) at (2, sqrt3), f27q17: y^3 = 16 sin(pi/12 e^(ln x)) at (10, 2), only sines and cosines); options = sec^2(pi/4) = 2 or
# taken as cos^2(pi/4) = 1/2 x the factor y of 2y dy/dx kept or lost
Q('f40q16', U3[4], 'medium',
  F(r"إذا كان: $y^{2}=«0»$ ، فإنّ ميل المماس لمنحنى العلاقة عند النقطة $(2,\,2)$ هو:", (r'4\tan\left(\frac{\pi}{8}e^{\ln x}\right)', 4*tan(pi/8*exp(log(x))))),
  [O(r'\frac{\pi}{4}', pi/4), O(r'\frac{\pi}{16}', pi/16), O(r'\frac{\pi}{2}', pi/2), O(r'\frac{\pi}{8}', pi/8)],
  r"$e^{\ln x}=x$ ، فالعلاقة: $y^2=4\tan\left(\frac{\pi}{8}x\right)$ ، وباشتقاق الطرفين: $2y\dfrac{dy}{dx}=\dfrac{\pi}{2}\sec^2\left(\frac{\pi}{8}x\right)$" "\n"
  r"عند $(2,\,2)$: $4\dfrac{dy}{dx}=\dfrac{\pi}{2}\sec^2\frac{\pi}{4}=\dfrac{\pi}{2}(2)=\pi \Rightarrow \dfrac{dy}{dx}=\dfrac{\pi}{4}$",
  truth=imp(y**2 - 4*tan(pi*x/8), (2, 2)), tag='الاشتقاق الضمني عند نقطة'),
# [bg3.5-5] BOOK gap (not in papers 1-30): the angle rate of an object moving horizontally at a GENERAL position, where cos^2 theta is not 1
# (10d asks only right below the observer: f9q18, f14q18; a general position only for vertical rises, 10f: f2q18, f18q18); book S1 p. 141
# check (kite at a constant height) and p. 146 ex. 17 (a camera above a road); template 2025 #12 (an observer above a straight road, figure):
# a traffic camera on a gantry 24 m above the road, a car moving away at 15 m/s, 18 m from O (line of sight 30 m, cos theta = 4/5); options =
# list of decimals in rad/s: cos^2 theta dropped (the right-below value 15/24 = 0.625), cos theta for cos^2 theta (0.5), sin^2 theta for cos^2
# theta (the two legs swapped: 0.225)
Q('f40q17', U3[5], 'hard',
  r"يُبيّن الشكل الآتي كاميرا مراقبة مثبّتة على ارتفاع $24\ \text{m}$ فوق طريق مستقيم، تتابع سيارة تتحرّك مبتعدةً عن النقطة $O$ الواقعة أسفل الكاميرا مباشرةً بسرعة ثابتة مقدارها $15\ \text{m/s}$. إذا كانت $\theta$ الزاوية بين خطّ النظر إلى السيارة والخطّ الرأسي، فإنّ معدّل تغيّر $\theta$ لحظة كانت السيارة على بُعد $18\ \text{m}$ من $O$ هو:",
  [D('0.4', units='rad/s'), D('0.625', units='rad/s'), D('0.5', units='rad/s'), D('0.225', units='rad/s')],
  r"$\tan\theta=\dfrac{x}{24} \Rightarrow \sec^2\theta\,\dfrac{d\theta}{dt}=\dfrac{1}{24}\cdot\dfrac{dx}{dt}$ ، وعند $x=18$: طول خطّ النظر $\sqrt{24^2+18^2}=30$ ، و $\cos\theta=\dfrac{24}{30}=\dfrac45$" "\n"
  r"$\dfrac{d\theta}{dt}=\cos^2\theta\cdot\dfrac{15}{24}=\dfrac{16}{25}\times\dfrac{15}{24}=0.4\ \text{rad/s}$",
  truth=diff(atan(x/24), x).subs(x, 18)*15,
  figure=figure('f40q17', fig_camera40(), 3.4, 2.5), tag='معدلات مرتبطة: معدل تغير زاوية'),
# [bg3.5-13] BOOK gap (not in papers 1-30): a sand-type cone whose height is tied to its base, asking the rate of the base RADIUS instead of the
# height (10j asks dh/dt only: f4q18 gravel r = 2h, f26q18 a tank r = h/2; published: sand from a truck, h = 2r); book S1 p. 145 ex. 10-11;
# template 2023 written Q3c (V formula given): fertilizer falling from a container, h = r, V = pi r^3/3, 16 pi m^3/h, the moment given by the
# base DIAMETER 8 m (review: not wheat from a silo with 18 and the diameter 6, the story and numbers of f20q18); options = list of m/h values:
# the diameter used as the radius (1/4), the 3 of r^3 lost (3), h treated as a constant (3/2)
Q('f40q18', U3[5], 'medium',
  r"يتساقط سماد من فتحة في أسفل حاوية بمعدّل $16\pi\ \text{m}^3\text{/h}$ ، فيتجمّع على الأرض على شكل مخروط دائري قائم، ارتفاعه يساوي نصف قطر قاعدته دائمًا. إذا كان حجم المخروط: $V=\frac{1}{3}\pi r^{2}h$ ، فإنّ معدّل تغيّر نصف قطر قاعدة المخروط لحظة كان طول قطر قاعدته $8\ \text{m}$ هو:",
  [O('1', 1, units='m/h'), O(r'\frac{1}{4}', R(1, 4), units='m/h'), O('3', 3, units='m/h'), O(r'\frac{3}{2}', R(3, 2), units='m/h')],
  r"$h=r \Rightarrow V=\dfrac13\pi r^3 \Rightarrow \dfrac{dV}{dt}=\pi r^2\dfrac{dr}{dt}$ ، والقطر $8\ \text{m}$ ، إذن $r=4\ \text{m}$" "\n"
  r"$16\pi=\pi(4)^2\dfrac{dr}{dt} \Rightarrow \dfrac{dr}{dt}=1\ \text{m/h}$",
  truth=16*pi/diff(pi*x**3/3, x).subs(x, R(8, 2)), tag='معدلات مرتبطة: مخروط'),
]
