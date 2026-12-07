"""Full-year mock paper 27, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); NEW = an idea no item of papers 1-20 uses, written with a ministry
template and no harder than the ministry items of its lesson."""
import math
from sympy import Interval, solveset
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F27Q11 = [(0, 1), (3, 1), (5, 7), (6, 4)]        # f27q11: graph of f; f'(4) = 3 on the piece from (3, 1) to (5, 7)
G27Q11 = [(0, 2), (2, 4), (6, 0)]                # f27q11: graph of g; g(4) = 2 on the falling piece of slope -1


def fig_ladder27():
    """f27q18: a ladder of 10 m leaning on a vertical wall, theta between the ladder and the ground at its foot, the foot at a
    distance x from the wall and sliding away (arrow); drawn at a generic moment (x = 7.2), not at the asked x = 6."""
    def draw(fig, ax):
        from matplotlib.patches import Arc
        ax.set_aspect('equal'); ax.axis('off')
        L_, xf_ = 10.0, 7.2
        yt_ = math.sqrt(L_**2 - xf_**2)
        th_ = math.degrees(math.acos(xf_/L_))
        ax.plot([0, 0], [0, 8.6], color='#333333', lw=2)
        for yy_ in [0.6*j_ for j_ in range(15)]:
            ax.plot([-0.45, 0], [yy_ - 0.35, yy_], color='#999999', lw=0.8)
        ax.plot([-0.5, 10.2], [0, 0], color='#333333', lw=2)
        for xx_ in [0.7*j_ for j_ in range(1, 15)]:
            ax.plot([xx_ - 0.35, xx_], [-0.45, 0], color='#999999', lw=0.8)
        ax.plot([xf_, 0], [0, yt_], color='#8a5a2b', lw=3, solid_capstyle='round')
        ax.add_patch(Arc((xf_, 0), 2.6, 2.6, theta1=180 - th_, theta2=180, color='#d04a1a', lw=1.3))
        ax.text(xf_ - 1.95, 0.32, r'$\theta$', fontsize=13, color='#d04a1a')
        ax.text(xf_/2 + 0.55, yt_/2 + 0.35, r'$10\ \mathrm{m}$', fontsize=11, rotation=-math.degrees(math.atan(yt_/xf_)))
        ax.annotate('', (0, -1.05), (xf_, -1.05), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(xf_/2, -1.75, r'$x$', fontsize=13, color='#1f5fbf', ha='center')
        ax.annotate('', (xf_ + 1.7, 0.45), (xf_ + 0.25, 0.45), arrowprops=dict(arrowstyle='-|>', color='#333333', lw=1.3))
        ax.set_xlim(-0.8, 10.4); ax.set_ylim(-2.1, 8.8)
    return draw


A27_2 = [
# ---------------- unit 3
# [n27-9] NEW (not in papers 1-20): x^e, e^x and the constant e^e in one sum: the power rule for x^e, the exponential rule for e^x and a zero
# derivative for e^e; source: 2008 book u3-l1 (power rule with a real exponent, derivative of e^x); template 2024s #3 (f'(0) of a sum with a
# constant term cos(pi/2) that vanishes); options = (x^e)' by the power rule vs taken as x^e ln x (0 at x = 1) x (e^e)' = 0 vs e^e
Q('f27q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(1)$ هي:", (r'x^{e}+e^{x}+e^{e}', x**E+exp(x)+exp(E))),
  [O('2e', 2*E), O('e', E), O(r'2e+e^{e}', 2*E+exp(E)), O(r'e+e^{e}', E+exp(E))],
  r"$x^e$ اقتران قوة (الأساس متغيّر والأس ثابت) ، و $e^x$ اقتران أسّي ، و $e^e$ عدد ثابت" "\n"
  r"$f'(x)=e\,x^{e-1}+e^x+0 \Rightarrow f'(1)=e+e=2e$",
  truth=diff(x**E+exp(x)+exp(E), x).subs(x, 1), tag='مشتقة الاقتران الأسي'),
# [n27-10] NEW (not in papers 1-20): the x-values in [0, 2 pi] of the horizontal tangents of a trig curve x + 2 cos x, f'(x) = 0 is the trig
# equation sin x = 1/2 (papers 1-20 ask which curve has NO horizontal tangent, or horizontal tangents of quotients and a^(quadratic));
# source: 2008 book u3-l1 (WB u3-l1 #5 asks about horizontal tangents of 3x + sin x + 2); template 2026r #8 (x of the horizontal tangent)
# with two angles in an interval as 2026 #8; options = sign ((cos x)' taken as +sin x: sin x = -1/2) x the reference angle pi/6 vs pi/3
Q('f27q10', U3[1], 'medium',
  F(r"قيم $x$ في الفترة $[0,\,2\pi]$ التي يكون عندها لمنحنى الاقتران: $f(x)=«0»$ مماس أفقي هي:", (r'x+2\cos x', x+2*cos(x))),
  [O(r'\frac{\pi}{6},\ \frac{5\pi}{6}', S_(pi/6, 5*pi/6), 'set'), O(r'\frac{7\pi}{6},\ \frac{11\pi}{6}', S_(7*pi/6, 11*pi/6), 'set'),
   O(r'\frac{\pi}{3},\ \frac{2\pi}{3}', S_(pi/3, 2*pi/3), 'set'), O(r'\frac{4\pi}{3},\ \frac{5\pi}{3}', S_(4*pi/3, 5*pi/3), 'set')],
  r"المماس أفقي حيث $f'(x)=0$: $f'(x)=1-2\sin x=0 \Rightarrow \sin x=\frac12$" "\n"
  r"الجيب موجب في الربعين الأول والثاني: $x=\frac{\pi}{6}$ ، $x=\pi-\frac{\pi}{6}=\frac{5\pi}{6}$",
  truth=lambda: solveset(diff(x+2*cos(x), x), x, Interval(0, 2*pi)), tag='نقاط المماس الأفقي'),
# [7c2] 2025 #3: two piecewise-linear graphs, u = f - 4/g at 4: the quotient term SUBTRACTED and g on a FALLING piece (g(4) = 2, g'(4) = -1),
# f rising with slope 3 (published: f + 2/g at 3, f + 4/g at 2, f + 3/g at 3; papers 2 and 13: f + 2/g at 3, f + 8/g at 5, all added);
# options = sign of the quotient term ((-4/g)' = +4g'/g^2) x the square of g(4) kept or forgotten (m10q16's grid)
Q('f27q11', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $u(x)=f(x)-\dfrac{4}{g(x)}$ ، فإنّ $u'(4)$ هي:",
  [O('2', 2), O('4', 4), O('1', 1), O('5', 5)],
  r"من الشكل: $f'(4)=3$ (ميل القطعة من $(3,1)$ إلى $(5,7)$) ، $g(4)=2$ ، $g'(4)=-1$ (ميل القطعة من $(2,4)$ إلى $(6,0)$)" "\n"
  r"$u'(x)=f'(x)+\dfrac{4g'(x)}{\big(g(x)\big)^2} \Rightarrow u'(4)=3+\dfrac{4(-1)}{2^2}=3-1=2$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(4)+4*gs(4)/gv(4)**2)(*pw(F27Q11), *pw(G27Q11)),
  figure=figure('f27q11', draw_two(F27Q11, G27Q11, 6, 7, (3.35, 6.1), (0.25, 3.3)), 3.6, 3.6), tag='المشتقة من التمثيل البياني'),
# [7e1] 2026 #12: a decreasing quantity in context with a ROOT in the denominator, the speed of a skater after she stops pushing, 32/sqrt(t + 7)
# m/s at t = 9 (published: a ball's speed 48/(t + 3)^2, a patient's temperature 37 + 3/(t + 1)^2; papers 6, 8, 11, 20: a baby's mass, the ice
# on a lake, a rain puddle, an oil slick, all with (t + c) or (t + c)^2); units in the stem and the options; options = sign x the 1/2 of the
# root's power dropped (32/64), the model's set +-1/4, +-1/2
Q('f27q12', U3[2], 'medium',
  F(r"تتزلّج لاعبة على الجليد بعد أن توقّفت عن الدفع، وأمكن التعبير عن سرعتها بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ السرعة بالأمتار لكل ثانية، فإنّ معدّل تغيّر سرعة اللاعبة عندما $t=9$ هو:",
    (r'\frac{32}{\sqrt{t+7}}', 32/sqrt(t+7))),
  [O(r'-\frac{1}{4}', -R(1, 4), units='m/s^2'), O(r'\frac{1}{4}', R(1, 4), units='m/s^2'), O(r'-\frac{1}{2}', -R(1, 2), units='m/s^2'),
   O(r'\frac{1}{2}', R(1, 2), units='m/s^2')],
  r"$v(t)=32(t+7)^{-\frac12} \Rightarrow v'(t)=32\cdot\left(-\frac12\right)(t+7)^{-\frac32}=-\dfrac{16}{(t+7)^{3/2}}$" "\n"
  r"$v'(9)=-\dfrac{16}{16^{3/2}}=-\dfrac{16}{64}=-\dfrac14\ \text{m/s}^2$",
  truth=diff(32/sqrt(t+7), t).subs(t, 9), tag='معدل التغير في سياق حياتي'),
# [l3e] E (expected; WB u3-l3 #27: a car with 15 t e^(-0.05 t^2)), template 2024s #4 (velocity when the acceleration is zero): another family,
# a LINEAR exponent, a toy car with v(t) = 6t e^(-t/2), a = 0 at t = 2 (published: 12 t e^(-0.02 t^2); paper 15: 4 t e^(-0.08 t^2), the time
# asked); options = e^(-1) vs e^(+1) when substituting x the chain factor -1/2 dropped (a = 6e^(-t/2)(1 - t), t = 1, v = 6/sqrt e)
Q('f27q13', U3[3], 'medium',
  F(r"تتحرّك سيارة لعبة في مسار مستقيم، وتُعطى سرعتها المتجهة بالاقتران: $v(t)=«0»$ ، حيث $t\ge0$ الزمن بالثواني، و $v$ السرعة بالأمتار لكل ثانية. سرعة السيارة عندما يكون تسارعها صفرًا هي:",
    (r'6t\,e^{-\frac{t}{2}}', 6*t*exp(-t/2))),
  [O(r'\frac{12}{e}', 12/E, units='m/s'), O('12e', 12*E, units='m/s'), O(r'\frac{6}{\sqrt{e}}', 6/sqrt(E), units='m/s'),
   O(r'6\sqrt{e}', 6*sqrt(E), units='m/s')],
  r"$a(t)=v'(t)=6e^{-\frac t2}+6t\cdot\left(-\frac12\right)e^{-\frac t2}=6e^{-\frac t2}\left(1-\frac t2\right)$" "\n"
  r"$a(t)=0 \Rightarrow t=2$ ، إذن $v(2)=12e^{-1}=\dfrac{12}{e}\ \text{m/s}$",
  truth=lambda: [6*T_*exp(-T_/2) for T_ in solve(diff(6*t*exp(-t/2), t), t)][0], tag='الحركة: السرعة والتسارع'),
# [8f6] 2026r #9: log(polynomial), base 10 unwritten, here the slope of the tangent to y = log(x^2 + 9x) at the point (1, 1), where the
# polynomial is 10 (published: the derivative expressions of log(4x - x^3), log(x^3 + 3x); papers 8, 12: log(3x^2 + 2x), log(x^2 - 6x));
# options = the model's list (ln 10 in the denominator, in the numerator, missing; the fraction upside down)
Q('f27q14', U3[3], 'easy',
  r"إذا كان: $y=\log\left(x^{2}+9x\right)$ ، حيث $x>0$ ، فإنّ ميل المماس لمنحنى الاقتران عند النقطة $(1,\,1)$ هو:",
  [O(r'\frac{11}{10\ln 10}', 11/(10*log(10))), O(r'\frac{11\ln 10}{10}', 11*log(10)/10), O(r'\frac{11}{10}', R(11, 10)),
   O(r'\frac{10}{11\ln 10}', 10/(11*log(10)))],
  r"الأساس غير المكتوب هو $10$: $\dfrac{dy}{dx}=\dfrac{2x+9}{(x^2+9x)\ln10}$" "\n"
  r"عند $x=1$: $\dfrac{dy}{dx}=\dfrac{11}{10\ln10}$",
  truth=diff(log(x**2+9*x, 10), x).subs(x, 1), tag='مشتقة اللوغاريتم لأساس غير e'),
# [l3h] E (expected; essays 2023-2025: the second derivative of a parametric curve), template 2026 #15: an EXPONENTIAL pair, x = e^(2t), y = 2e^t at
# t = 0, one division: dy/dx = e^(-t), its t-derivative -e^(-t) divided by dx/dt = 2e^(2t) (published: x = t^2 + 1, y = 2t^3 at t = 1; x = ln t, y = t^2
# in m4q20); options = the value, d/dt(dy/dx) not divided by dx/dt (-1), y''(t)/x''(t) (1/2), y''(t)/x'(t) (1: dy/dt differentiated instead of dy/dx)
Q('f27q15', U3[3], 'medium',
  F(r"إذا كان: $x=«0»$ ، $y=«1»$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عندما $t=0$ تساوي:", (r'e^{2t}', exp(2*t)), (r'2e^{t}', 2*exp(t))),
  [O(r'-\frac{1}{2}', -R(1, 2)), O('-1', -1), O(r'\frac{1}{2}', R(1, 2)), O('1', 1)],
  r"$\dfrac{dy}{dx}=\dfrac{2e^{t}}{2e^{2t}}=e^{-t}$ ، و $\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)=-e^{-t}$" "\n"
  r"$\dfrac{d^2y}{dx^2}=\dfrac{-e^{-t}}{2e^{2t}}=-\dfrac12e^{-3t}$ ، وعند $t=0$: $-\dfrac12$",
  truth=(diff(diff(2*exp(t), t)/diff(exp(2*t), t), t)/diff(exp(2*t), t)).subs(t, 0), tag='المشتقة الثانية للمعادلات الوسيطية'),
# [l4e] E (expected; WB u3-l4 #10), template 2025s #5 (slope of the normal) on 2026 #16's implicit step: the NORMAL (not the tangent) to the
# ellipse 4x^2 + y^2 = 20 at (-2, -2) in the 3rd quadrant (published: x^2/2 + y^2/18 = 1 at (1, 3); papers 6, 19: x^2/32 + y^2/50 = 1 at (4, 5),
# 2x^2 + 9y^2 = 17 at (-2, 1), both the tangent slope); options = tangent vs normal x sign
Q('f27q16', U3[4], 'easy',
  F(r"ميل العمودي على المماس لمنحنى العلاقة: $«0»=20$ عند النقطة $(-2,\,-2)$ هو:", (r'4x^{2}+y^{2}', 4*x**2+y**2)),
  [O(r'\frac{1}{4}', R(1, 4)), O(r'-\frac{1}{4}', -R(1, 4)), O('-4', -4), O('4', 4)],
  r"$8x+2y\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{4x}{y}$ ، وعند $(-2,\,-2)$: ميل المماس $-\dfrac{4(-2)}{-2}=-4$" "\n"
  r"ميل العمودي $=-\dfrac{1}{-4}=\dfrac14$",
  truth=-1/imp(4*x**2+y**2-20, (-2, -2)), tag='العمودي على المماس لمنحنى علاقة ضمنية'),
# [9a2] 2023 #9: simplify e^(ln x) first, here y CUBED and a sine at an angle in the 2nd quadrant: y^3 = 16 sin(pi/12 e^(ln x)) at (10, 2), the angle
# 5 pi/6 where the cosine is negative (published: y^2 = 2 cos(pi/3 e^(ln x)) at (1, 1), 2 cos(pi/6 e^(ln x)) at (2, 1), 8 sin(pi/6 e^(ln x)) at
# (1, 2); papers 3, 15: k sin(c e^(ln x)) at (1, 2), 2 sqrt3 cos(pi/12 e^(ln x)) at (2, sqrt3), all y^2 and 1st-quadrant angles); options = sign
# (cos 5pi/6 taken positive) x the value sqrt3/2 vs 1/2 (cos 5pi/6 confused with cos 2pi/3)
Q('f27q17', U3[4], 'medium',
  F(r"إذا كانت: $y^{3}=«0»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(10,\,2)$ هي:", (r'16\sin\left(\frac{\pi}{12}e^{\ln x}\right)', 16*sin(pi/12*exp(log(x))))),
  [O(r'-\frac{\sqrt{3}\pi}{18}', -sqrt(3)*pi/18), O(r'\frac{\sqrt{3}\pi}{18}', sqrt(3)*pi/18), O(r'-\frac{\pi}{18}', -pi/18), O(r'\frac{\pi}{18}', pi/18)],
  r"$e^{\ln x}=x$ ، فالعلاقة: $y^3=16\sin\left(\frac{\pi}{12}x\right)$ ، وباشتقاق الطرفين: $3y^2\dfrac{dy}{dx}=\dfrac{4\pi}{3}\cos\left(\frac{\pi}{12}x\right)$" "\n"
  r"عند $(10,\,2)$: $12\dfrac{dy}{dx}=\dfrac{4\pi}{3}\cos\frac{5\pi}{6}=\dfrac{4\pi}{3}\cdot\left(-\frac{\sqrt3}{2}\right) \Rightarrow \dfrac{dy}{dx}=-\dfrac{\sqrt3\,\pi}{18}$",
  truth=imp(y**3-16*sin(pi*x/12), (10, 2)), tag='الاشتقاق الضمني عند نقطة'),
# [n27-18] NEW (not in papers 1-20): the rate of the ANGLE between a sliding ladder and the ground, x = 10 cos theta (papers 1-20 ask the rates of
# the ends of a ladder, a board or a scissor lift, and angle rates only with tan in elevation/camera figures); source: 2008 book u3-l5 (WB u3-l5 #8,
# the board on a wall); template 2024 #11 (dtheta/dt in rad, decimals, figure); options = sign (the angle decreases) x sin theta = 0.8 vs the
# other ratio 0.6 (x = 10 sin theta written: both slips give +0.08)
Q('f27q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي سُلّمًا طوله $10\ \text{m}$ ، يستند طرفه العلوي إلى جدار رأسي وطرفه السفلي على أرض أفقية، و $\theta$ قياس الزاوية بين السلّم والأرض. إذا انزلق الطرف السفلي للسلّم مبتعدًا عن الجدار بمعدّل $0.48\ \text{m/s}$ ، فإنّ معدّل تغيّر $\theta$ عندما يكون الطرف السفلي على بُعد $6\ \text{m}$ من الجدار هو:",
  [D('-0.06', 'rad/s'), D('0.06', 'rad/s'), D('-0.08', 'rad/s'), D('0.08', 'rad/s')],
  r"$x=10\cos\theta \Rightarrow \dfrac{dx}{dt}=-10\sin\theta\,\dfrac{d\theta}{dt}$" "\n"
  r"عندما $x=6$: $\cos\theta=\frac{6}{10}$ ، والارتفاع $8\ \text{m}$ فـ $\sin\theta=\frac{8}{10}=0.8$ ، إذن $0.48=-8\dfrac{d\theta}{dt} \Rightarrow \dfrac{d\theta}{dt}=-0.06\ \text{rad/s}$",
  truth=lambda: R(48, 100)/(-10*sin(acos(R(3, 5)))), figure=figure('f27q18', fig_ladder27(), 3.0, 3.0),
  tag='معدلات مرتبطة: معدل تغير زاوية'),
]
