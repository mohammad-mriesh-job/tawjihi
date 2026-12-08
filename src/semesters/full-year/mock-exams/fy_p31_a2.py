"""Full-year mock paper 31, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F31Q13 = [(0, 3), (3, 0), (6, 6)]               # f31q13: graph of f; x = 5 lies on the rising piece of slope 2, f(5) = 4
G31Q13 = [(0, 0), (4, 4), (6, 2)]               # f31q13: graph of g; x = 5 lies on the falling piece of slope -1, g(5) = 3


def fig_fueltank31():
    """f31q18 (2026 #18 style): an upright cylindrical fuel tank, the height 2.5 m on the right, the base diameter 1.2 m below, the fuel
    up to a level h (drawn at a generic level); the wall in contact with the fuel is the wetted lateral surface."""
    def draw(fig, ax):
        from matplotlib.patches import Ellipse
        ax.set_aspect('equal'); ax.axis('off')
        W, H, e_ = 2.4, 5.0, 0.6
        wl = 0.5*H
        ax.plot([-W/2, -W/2], [0, H], color='#333333', lw=1.6); ax.plot([W/2, W/2], [0, H], color='#333333', lw=1.6)
        ax.add_patch(Ellipse((0, H), W, e_, fill=False, color='#333333', lw=1.4))
        ax.fill_between([-W/2, W/2], [0, 0], [wl, wl], color='#e3a44a', alpha=0.95, lw=0)
        ax.add_patch(Ellipse((0, wl), W, e_, color='#f2cf8f', ec='#a8701e', lw=0.8))
        ax.add_patch(Ellipse((0, 0), W, e_, color='#e3a44a', ec='#333333', lw=1.4))
        ax.plot([-W/2, -W/2], [0, wl], color='#8a4f10', lw=2.6); ax.plot([W/2, W/2], [0, wl], color='#8a4f10', lw=2.6)
        ax.annotate('', (W/2 + 0.45, 0), (W/2 + 0.45, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(W/2 + 0.6, H/2 - 0.1, r'$2.5\ \mathrm{m}$', fontsize=10)
        ax.annotate('', (-W/2, -0.75), (W/2, -0.75), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(0, -1.3, r'$1.2\ \mathrm{m}$', fontsize=10, ha='center')
        ax.annotate('', (-W/2 - 0.42, 0), (-W/2 - 0.42, wl), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(-W/2 - 0.58, wl/2 - 0.12, r'$h$', fontsize=12, color='#1f5fbf', ha='right')
        ax.set_xlim(-W/2 - 1.3, W/2 + 1.9); ax.set_ylim(-1.6, H + 0.6)
    return draw


A31_2 = [
# ---------------- unit 3
# [6a3] 2024 #2: f'(a) of a trig function of a SHIFTED angle minus a polynomial over pi; here the shift is pi/2 (not pi) and the angle pi/3 (not pi/2),
# 6 cos(x + pi/2) - 3x^2/pi, so the trig term does not vanish: sin(5pi/6) = 1/2, and 6x/pi at pi/3 is 2 (published: 4 sin(x + pi) - 3x^2/pi,
# 3 cos(x - pi) + x^2/(2pi); f13q9: 5 cos(x + pi) - 2x^2/pi, all at pi/2); options = the minus of (cos u)' = -sin u kept or lost x the factor 2 of
# (x^2)' kept or lost (-5, 1, -4, 2)
Q('f31q9', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{\pi}{3}\right)$ هي:", (r'6\cos\left(x+\frac{\pi}{2}\right)-\frac{3x^{2}}{\pi}', 6*cos(x+pi/2)-3*x**2/pi)),
  [O('-5', -5), O('1', 1), O('-4', -4), O('2', 2)],
  r"$f'(x)=-6\sin\left(x+\frac{\pi}{2}\right)-\dfrac{6x}{\pi}$" "\n"
  r"$f'\left(\frac{\pi}{3}\right)=-6\sin\frac{5\pi}{6}-\dfrac{6}{\pi}\cdot\dfrac{\pi}{3}=-6\left(\frac12\right)-2=-5$",
  truth=Dx(6*cos(x+pi/2)-3*x**2/pi).subs(x, pi/3), tag='مشتقات الاقترانات المثلثية'),
# [6l2] 2025s #10 (s = c - k sin t, the position at the first instant of momentary rest): the pattern's other form, a COSINE with v(0) not 0, here a
# phase-shifted cosine 6 - 2 cos(t + pi/3): v = 2 sin(t + pi/3) = 0 first at t + pi/3 = pi, t = 2pi/3 (published: 8 - 3 sin t, 6 - 2 sin t; f11q10:
# 7 + 4 sin t, all with sin t and the first rest at pi/2); options = integers with units: the start s(0) = 5, the second rest t = 5pi/3 (4), the
# shift ignored (sin t = 0 at t = pi: 7)
Q('f31q10', U3[1], 'medium',
  F(r"إذا كان الاقتران: $s(t)=«0»\ ,\ t\ge 0$ يُمثّل موقع جُسيم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، فإنّ موقع الجُسيم عندما كان في حالة سكون لحظي أوّل مرة بعد انطلاقه هو:",
    (r'6-2\cos\left(t+\frac{\pi}{3}\right)', 6-2*cos(t+pi/3))),
  [O('8', 8, units='m'), O('4', 4, units='m'), O('5', 5, units='m'), O('7', 7, units='m')],
  r"$v(t)=2\sin\left(t+\frac{\pi}{3}\right)=0$ ، ولأنّ $t+\frac{\pi}{3}\ge\frac{\pi}{3}$ فأوّل سكون عند $t+\frac{\pi}{3}=\pi$ ، أي $t=\frac{2\pi}{3}$" "\n"
  r"$s\left(\frac{2\pi}{3}\right)=6-2\cos\pi=6+2=8\ \text{m}$",
  truth=lambda: (6-2*cos(t+pi/3)).subs(t, min(r_ for r_ in solve(diff(6-2*cos(t+pi/3), t), t) if r_ > 0)), tag='الحركة: اتجاه الحركة والسكون'),
# [7e1] 2026 #12: a quantity with (t + c)^2 in the denominator in a context, units in the stem and the options; earlier uses: f6q11 (a baby's mass
# 9 - 12/(t + 2)), f8q11 (ice 54/(t + 2)^2), f11q12 (a puddle 72/(t + 4)^2), f27q12 (a skater 32/sqrt(t + 7)); here an INCREASING quantity
# a - k/(t + c)^2, the height of bread dough rising in a bowl, 9 - 27/(t + 3)^2 cm at t = 3 h, so the rate is positive through a double minus
# (published: a ball's speed 48/(t + 3)^2, a patient's temperature 37 + 3/(t + 1)^2, both decreasing); options = sign x the factor 2 of the power
# dropped (27/216 = 1/8), the model's grid
Q('f31q11', U3[2], 'easy',
  F(r"إذا أمكن التعبير عن ارتفاع عجينة الخبز في وعاء في أثناء تخمّرها بالاقتران: $H(t)=«0»$ ، حيث $t$ الزمن بالساعات، و $H$ الارتفاع بالسنتيمترات، فإنّ معدّل تغيّر ارتفاع العجينة عندما $t=3$ هو:",
    (r'9-\frac{27}{(t+3)^{2}}', 9-27/(t+3)**2)),
  [O(r'\frac{1}{4}', R(1, 4), units='cm/h'), O(r'-\frac{1}{4}', -R(1, 4), units='cm/h'), O(r'\frac{1}{8}', R(1, 8), units='cm/h'),
   O(r'-\frac{1}{8}', -R(1, 8), units='cm/h')],
  r"$H(t)=9-27(t+3)^{-2} \Rightarrow H'(t)=-27\cdot(-2)(t+3)^{-3}=\dfrac{54}{(t+3)^3}$" "\n"
  r"$H'(3)=\dfrac{54}{6^3}=\dfrac{54}{216}=\dfrac14\ \text{cm/h}$",
  truth=diff(9-27/(t+3)**2, t).subs(t, 3), tag='معدل التغير في سياق حياتي'),
# [7b3] 2024 #5 (f'' at a special angle of a reciprocal trig function plus a constant): another function family, the COTANGENT, 3 cot x + ln 2 at pi/4;
# f' = -3 csc^2 x, so f'' comes from the power rule on csc^2 x with the chain factor (csc x)' = -csc x cot x (a double minus), not from the product rule
# (published: 3 csc x + e^2 at pi/4, sec x - pi^2 at pi/3; f7q11: sqrt3 csc x + pi^2 at pi/3; f15q12: sqrt2 sec x + e^2 at pi/4); options = sign (the
# minus of (csc x)' lost) x the factor 2 of (csc^2 x)' dropped (12, -12, 6, -6)
Q('f31q12', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''\left(\frac{\pi}{4}\right)$ هي:", (r'3\cot x+\ln 2', 3*cot(x)+log(2))),
  [O('12', 12), O('-12', -12), O('6', 6), O('-6', -6)],
  r"$f'(x)=-3\csc^2x$ ، و $f''(x)=-3\cdot2\csc x\cdot(-\csc x\cot x)=6\csc^2x\cot x$ ، والثابت $\ln2$ مشتقته صفر" "\n"
  r"$f''\left(\frac{\pi}{4}\right)=6\left(\sqrt2\right)^2(1)=12$",
  truth=diff(3*cot(x)+log(2), x, 2).subs(x, pi/4), tag='المشتقات العليا'),
# [8k1] 2026 #14: two piecewise-linear graphs (figure), h'(a) of a combination of their squares; earlier uses: f4q14 (f^2 - g), f7q13 (g^2 + 3f),
# f10q14 (f^2 + g^2), f17q13 (2f - g^2), f21q15 (f^3 + 2g); here a DIFFERENCE OF SQUARES, h = f^2 - g^2 at x = 5 (published and used forms: f^2 - g,
# g^2 + 2f, g^2 + 3f, f^2 + g^2, (f - g)^2, f^2 + 3g, 2f - g^2, f^2 - 2g, f(g(x)), f^3 + 2g; never f^2 - g^2); f(5) = 4 on a rising piece of slope 2,
# g(5) = 3 on a falling piece of slope -1; options = sign of f'(5) x sign of g'(5) (22, -10, 10, -22), sign x magnitude as the model
Q('f31q13', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=\big(f(x)\big)^{2}-\big(g(x)\big)^{2}$ ، فإنّ $h'(5)$ هي:",
  [O('22', 22), O('-10', -10), O('10', 10), O('-22', -22)],
  r"من الشكل: $f(5)=4$ ، $f'(5)=2$ (ميل القطعة من $(3,0)$ إلى $(6,6)$) ، $g(5)=3$ ، $g'(5)=-1$ (ميل القطعة من $(4,4)$ إلى $(6,2)$)" "\n"
  r"$h'(x)=2f(x)f'(x)-2g(x)g'(x) \Rightarrow h'(5)=2(4)(2)-2(3)(-1)=16+6=22$",
  truth=lambda: (lambda fv, fs, gv, gs: 2*fv(5)*fs(5)-2*gv(5)*gs(5))(*pw(F31Q13), *pw(G31Q13)),
  figure=figure('f31q13', draw_two(F31Q13, G31Q13, 6, 6, (5.0, 6.1), (3.5, 4.3)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [bg3.3-6] BOOK gap (not in papers 1-30): the power of a QUOTIENT, the tangent then the NORMAL slope by the power chain rule and the quotient rule; book S1
# p. 112 Ex 4.2 (((3x - 1)/(x^2 + 3))^2 at 0, normal 3/2); template 2025 #5 / 2026r #2 (the slope of the normal at a point): ((x + 1)/(2x - 1))^2 at x = 1,
# u(1) = 2, u'(1) = -3, f'(1) = -12 (papers 1-30: normals of a^(linear), a ln x + b/x, e^(x/3); power-chain items of a polynomial, a log or f, never
# of a rational function); options = normal vs tangent slope x sign (the quotient rule's numerator in the reversed order), the 2025 #5 grid
Q('f31q14', U3[3], 'hard',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ ميل العمودي على المماس لمنحنى الاقتران $f(x)$ عندما $x=1$ هو:", (r'\left(\frac{x+1}{2x-1}\right)^{2}', ((x+1)/(2*x-1))**2)),
  [O(r'\frac{1}{12}', R(1, 12)), O('-12', -12), O(r'-\frac{1}{12}', -R(1, 12)), O('12', 12)],
  r"$f'(x)=2\left(\dfrac{x+1}{2x-1}\right)\cdot\dfrac{(1)(2x-1)-(x+1)(2)}{(2x-1)^2}=2\left(\dfrac{x+1}{2x-1}\right)\cdot\dfrac{-3}{(2x-1)^2}$" "\n"
  r"$f'(1)=2(2)(-3)=-12$ (ميل المماس) ، فإنّ ميل العمودي $\dfrac{1}{12}$",
  truth=-1/Dx(((x+1)/(2*x-1))**2).subs(x, 1), tag='معادلة العمودي على المماس'),
# [8h1] 2025 #9 (h = root of (c + k f^m) from f(a), f'(a)): the root in the DENOMINATOR, h = 1/sqrt(3 + f^2), a power -1/2 (published: cbrt(9 + 2f^2),
# sqrt(5 + f^3); f6q15: sqrt(1 + 3f^2); f17q15: sqrt(1 + 3f); f29q14: cbrt(17 - f^2), all with a positive power); f(3) = 1, f'(3) = 6, inside = 4;
# options = sign (the minus of the power -1/2 lost) x the power of the derivative: 4^(-3/2) = 1/8 or 4^(-1/2) = 1/2 (-3/4, 3/4, -3, 3)
Q('f31q15', U3[3], 'medium',
  r"إذا كان: $h(x)=\dfrac{1}{\sqrt{3+f^{2}(x)}}$ ، وكان: $f(3)=1$ ، $f'(3)=6$ ، فإنّ $h'(3)$ هي:",
  [O(r'-\frac{3}{4}', -R(3, 4)), O(r'\frac{3}{4}', R(3, 4)), O('-3', -3), O('3', 3)],
  r"$h(x)=\left(3+f^2(x)\right)^{-\frac12} \Rightarrow h'(x)=-\frac12\left(3+f^2(x)\right)^{-\frac32}\cdot2f(x)f'(x)$" "\n"
  r"$3+f^2(3)=4$ ، و $4^{-\frac32}=\frac18$ ، إذن $h'(3)=-\frac12\cdot\frac18\cdot2(1)(6)=-\frac34$",
  truth=diff((3+X**2)**(-R(1, 2)), X).subs(X, 1)*6, tag='قاعدة السلسلة من قيم معطاة'),
# [l4c] E (expected; WB u3-l4 #4: x sin y - y cos x = 1 type at a simple point), template 2026 #16 (implicit slope at a point): another function family,
# a TANGENT of y, y cos x + 3x tan y = 0 at (3pi/2, pi), where cos x and tan y vanish, sec^2 y = 1 and sin x = -1 (published: x sin y - y cos x = 0 at
# (pi/2, pi); f2q17: x cos y + y sin x = 0; f17q16: 2y cos x = x cos y; f25q16: 2x sin y + y sin x = 0, all with sin and cos only); options = sign
# (sin(3pi/2) = -1 taken as 1) x reciprocal (the division inverted); the coefficient 3 avoids the pairs 1/2, 2/3, 3/4, 1/6, 4/5, 1/3, 4/9, 8/3, 2/5
# (with their reciprocals) of this lesson
Q('f31q16', U3[4], 'medium',
  F(r"إذا كان: $«0»=0$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $\left(\frac{3\pi}{2},\,\pi\right)$ هي:", (r'y\cos x+3x\tan y', y*cos(x)+3*x*tan(y))),
  [O(r'-\frac{2}{9}', -R(2, 9)), O(r'\frac{2}{9}', R(2, 9)), O(r'-\frac{9}{2}', -R(9, 2)), O(r'\frac{9}{2}', R(9, 2))],
  r"$\cos x\dfrac{dy}{dx}-y\sin x+3\tan y+3x\sec^2y\dfrac{dy}{dx}=0$" "\n"
  r"عند $\left(\frac{3\pi}{2},\,\pi\right)$: $0-\pi(-1)+0+3\cdot\dfrac{3\pi}{2}(1)\dfrac{dy}{dx}=0 \Rightarrow \pi+\dfrac{9\pi}{2}\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{2}{9}$",
  truth=imp(y*cos(x)+3*x*tan(y), (3*pi/2, pi)), tag='الاشتقاق الضمني عند نقطة'),
# [9b1] 2023 #10: d/dx(ln y) for a variable base and exponent; here a POLYNOMIAL base with a LOGARITHMIC exponent, y = (x + 1)^(ln x), so ln y is a
# product of two logarithms (published and used: x^(x^n), x^(3x), (sin x)^x, x^(e^x), x^(cos x), x^(4 - x), (x^2 + 1)^x, (ln x)^x, (sin x)^(sin x);
# x^(ln x) and x^(1/x) are the models' functions); options = each logarithm multiplied by the other one's derivative or by its own (pairing) x sign
# of the product rule
Q('f31q17', U3[4], 'medium',
  F(r"إذا كان: $y=«0»\ ,\ x>0$ ، فإنّ $\dfrac{d}{dx}(\ln y)$ هي:", (r'(x+1)^{\ln x}', (x+1)**log(x))),
  [O(r'\frac{\ln(x+1)}{x}+\frac{\ln x}{x+1}', log(x+1)/x+log(x)/(x+1)), O(r'\frac{\ln(x+1)}{x}-\frac{\ln x}{x+1}', log(x+1)/x-log(x)/(x+1)),
   O(r'\frac{\ln x}{x}+\frac{\ln(x+1)}{x+1}', log(x)/x+log(x+1)/(x+1)), O(r'\frac{\ln x}{x}-\frac{\ln(x+1)}{x+1}', log(x)/x-log(x+1)/(x+1))],
  r"$\ln y=\ln x\cdot\ln(x+1)$" "\n" r"$\dfrac{d}{dx}(\ln y)=\dfrac1x\ln(x+1)+\ln x\cdot\dfrac{1}{x+1}=\dfrac{\ln(x+1)}{x}+\dfrac{\ln x}{x+1}$",
  truth=Dx(log(x)*log(x+1)), tag='الاشتقاق اللوغاريتمي'),
# [bg3.5-12] BOOK gap (not in papers 1-30): a cylinder filled in L/min, the rate of the WETTED LATERAL AREA, dS/dt = 2 pi r dh/dt = 2(dV/dt)/r (papers 1-30
# ask dh/dt only, 10h); book S1 p. 145 ex. 8 (a fuel tank 15 m high, base diameter 2 m, 500 L/min); template 2026 #18 (a cylindrical tank in a figure,
# L/min, the base diameter given): the book's own vessel, an upright FUEL tank at a petrol station, base diameter 1.2 m, 600 L/min (published
# related-rates vessels: a pool, a milk vessel, rooftop water tanks and plain tanks, a well, an oil barrel (u3 exams), an oil slick, a heater, a
# silo, an aquarium; fuel appears only in f29q49, a normal-distribution item); options = L -> m^3 converted or not (x 1000) x the diameter used
# as the radius (half)
Q('f31q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي خزّان وقود أسطوانيًّا في إحدى محطات المحروقات، ارتفاعه $2.5\ \text{m}$ ، وطول قُطر قاعدته $1.2\ \text{m}$. إذا مُلئ الخزّان بالوقود بمعدّل $600\ \text{L/min}$ ، فإنّ معدّل تغيّر مساحة السطح الجانبي للخزّان الملامس للوقود عند أيّ لحظة هو:",
  [O('2', 2, units='m^2/min'), O('1', 1, units='m^2/min'), O('2000', 2000, units='m^2/min'), O('1000', 1000, units='m^2/min')],
  r"$600\ \text{L/min}=0.6\ \text{m}^3\text{/min}$ ، و $r=0.6\ \text{m}$ ، و $V=\pi r^2h=0.36\pi h \Rightarrow \dfrac{dh}{dt}=\dfrac{0.6}{0.36\pi}=\dfrac{5}{3\pi}\ \text{m/min}$" "\n"
  r"$S=2\pi rh=1.2\pi h \Rightarrow \dfrac{dS}{dt}=1.2\pi\cdot\dfrac{5}{3\pi}=2\ \text{m}^2\text{/min}$",
  truth=lambda: (lambda r_, dV: 2*pi*r_*dV/(pi*r_**2))(R(6, 10), R(600, 1000)),
  figure=figure('f31q18', fig_fueltank31(), 3.2, 3.2), tag='معدلات مرتبطة مع تحويل الوحدات'),
]
