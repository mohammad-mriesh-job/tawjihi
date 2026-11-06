"""Unit-3 exams 5-8 (imported by u3.py). Every item names its model in the comment above it: 2026 = the 2008-generation
paper; 2026r = 2026 repeaters; 2025/2024/2023 = summer paper 1; 2025s/2024s = supplementary; E = expected (a 2008-book skill the
ministry has not asked yet; WB = exercise-book exercise), written with a ministry template, no harder than the ministry items of its lesson."""
from s1_helpers import *
from s1_helpers import _sketch

# ------------------------------------------------------------------ exam 5: figures and curves
S5 = t**3/8 - 3*t**2/2 + 9*t/2 + 1     # u3e5q3: s(t) on [0, 8], turning points (2, 5) and (6, 1)


def fig_st5():
    """graph of s(t) on a grid (2024s #15 style): a smooth curve with one maximum and one minimum (u3e5q3)."""
    s_num = lambdify(t, S5, 'numpy')

    def draw(fig, ax):
        axes_style(ax, (-0.5, 8.7), (-0.5, 6.7), xlabel='t', ylabel='s(t)', grid=True)
        ax.set_xticks(range(0, 9)); ax.set_yticks(range(1, 7)); ax.tick_params(labelsize=8)
        ts = np.linspace(0, 8, 240)
        ax.plot(ts, s_num(ts), color='#1f5fbf', lw=2)
    return draw


# ================================================================== Exam 5
E5 = [
# [6a1] 2025 #2: f'(-pi/6) of a sin x - b cos x; options = exact values vs cos/sin values swapped x sign
Q('u3e5q1', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(-\frac{\pi}{6}\right)$ هي:", (r'6\sin x-4\cos x', 6*sin(x)-4*cos(x))),
  [O(r'3\sqrt{3}-2', 3*sqrt(3)-2), O(r'-3\sqrt{3}+2', -3*sqrt(3)+2), O(r'3-2\sqrt{3}', 3-2*sqrt(3)), O(r'3+2\sqrt{3}', 3+2*sqrt(3))],
  r"$f'(x)=6\cos x+4\sin x$" "\n" r"$f'\left(-\frac{\pi}{6}\right)=6\cdot\frac{\sqrt3}{2}+4\cdot\left(-\frac12\right)=3\sqrt3-2$",
  truth=Dx(6*sin(x)-4*cos(x)).subs(x, -pi/6)),
# [6f2] 2025s #5: slope of the normal to b^(c - x) at the point where the exponent is 0; options = tangent vs normal slope x sign
Q('u3e5q2', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ ميل العمودي على المماس لمنحنى الاقتران $f(x)$ عندما $x=3$ هو:", (r'7^{3-x}', 7**(3-x))),
  [O(r'\frac{1}{\ln 7}', 1/log(7)), O(r'-\frac{1}{\ln 7}', -1/log(7)), O(r'\ln 7', log(7)), O(r'-\ln 7', -log(7))],
  r"$f'(x)=-7^{3-x}\ln7$ ، $f'(3)=-\ln7$ (ميل المماس)" "\n" r"ميل العمودي: $-\dfrac{1}{f'(3)}=\dfrac{1}{\ln7}$",
  truth=-1/Dx(7**(3-x)).subs(x, 3)),
# [6j2] 2024s #15: graph of s(t) on a grid, smooth with a maximum and a minimum -> instants of rest; options = list of readings
# (the turning points, the ends of the interval, the maximum value read as a time, the steepest instant)
Q('u3e5q3', U3[1], 'medium',
  r"يُمثّل الاقتران $s(t)$ المبيَّن منحناه في الشكل الآتي موقع جسم يتحرّك في مسار مستقيم في الفترة $[0,\,8]$ ، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. قيم $t$ التي يكون عندها الجسم في حالة سكون لحظي هي:",
  [O(r'2,\ 6', S_(2, 6), 'set'), O(r'0,\ 8', S_(0, 8), 'set'), O('5', S_(5), 'set'), O('4', S_(4), 'set')],
  r"السكون اللحظي يعني $v=s'(t)=0$ ، أي أنّ المماس لمنحنى $s(t)$ أفقي" "\n" r"المماس أفقي عند القمة $(2,\,5)$ وعند القاع $(6,\,1)$ ، إذن: $t=2$ و $t=6$",
  truth=lambda: FiniteSet(*solve(diff(S5, t), t)),
  figure=figure('u3e5q3', fig_st5(), 3.8, 3.0)),
# [7b1] 2023 #5: f'''(x) when f'(x) is a rational expression to split first; options = list: order of the derivative x negative exponent written as x^n
Q('u3e5q4', U3[2], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، $x\ne0$ ، فإنّ $f^{(3)}(x)$ هي:", (r'\frac{3(x^{3}-2)}{x^{3}}', 3*(x**3-2)/x**3)),
  [O(r'-\frac{72}{x^{5}}', -72/x**5), O(r'\frac{18}{x^{4}}', 18/x**4), O(r'-72x^{5}', -72*x**5), O(r'-360x^{6}', -360*x**6)],
  r"$f'(x)=3-6x^{-3}$ ، $f''(x)=18x^{-4}$" "\n" r"$f^{(3)}(x)=-72x^{-5}=-\dfrac{72}{x^5}$",
  truth=diff(3*(x**3-2)/x**3, x, 2)),
# [l2c] E (expected; WB u3-l2 #13), template m2q20 / 2023 #7: points of a horizontal tangent of a quotient; options = points
# (signs of y paired wrongly, y taken from f' = 0, x^2 = 9 read as x = +-9)
Q('u3e5q5', U3[2], 'medium',
  F(r"النقطتان اللتان يكون عندهما لمنحنى الاقتران: $f(x)=«0»$ مماس أفقي هما:", (r'\frac{x}{x^{2}+9}', x/(x**2+9))),
  [O(r'(3,\ \frac{1}{6}),\ (-3,\ -\frac{1}{6})', S_(Tuple(3, R(1, 6)), Tuple(-3, -R(1, 6))), 'tset'),
   O(r'(3,\ -\frac{1}{6}),\ (-3,\ \frac{1}{6})', S_(Tuple(3, -R(1, 6)), Tuple(-3, R(1, 6))), 'tset'),
   O(r'(3,\ 0),\ (-3,\ 0)', S_(Tuple(3, 0), Tuple(-3, 0)), 'tset'),
   O(r'(9,\ \frac{1}{10}),\ (-9,\ -\frac{1}{10})', S_(Tuple(9, R(1, 10)), Tuple(-9, -R(1, 10))), 'tset')],
  r"$f'(x)=\dfrac{(x^2+9)-x(2x)}{(x^2+9)^2}=\dfrac{9-x^2}{(x^2+9)^2}$" "\n" r"$f'(x)=0 \Rightarrow x=\pm3$ ، و $f(3)=\dfrac16$ ، $f(-3)=-\dfrac16$",
  truth=lambda: FiniteSet(*[Tuple(r_, (x/(x**2+9)).subs(x, r_)) for r_ in solve(Dx(x/(x**2+9)), x)])),
# [8e] 2024s #8: ln of a squared trig ratio at a special angle (cos^2 x at pi/6); options = factor 2 kept/lost x extra factor cos x (u' divided by cos x only)
Q('u3e5q6', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، $0<x<\frac{\pi}{2}$ ، فإنّ $f'\left(\frac{\pi}{6}\right)$ هي:", (r'\ln(\cos^{2}x)', log(cos(x)**2))),
  [O(r'-\frac{2\sqrt{3}}{3}', -2*sqrt(3)/3), O(r'-\frac{\sqrt{3}}{3}', -sqrt(3)/3), O('-1', -1), O(r'-\frac{1}{2}', -R(1, 2))],
  r"$f'(x)=\dfrac{2\cos x(-\sin x)}{\cos^2x}=-2\tan x$" "\n" r"$f'\left(\frac{\pi}{6}\right)=-2\cdot\dfrac{\sqrt3}{3}=-\dfrac{2\sqrt3}{3}$",
  truth=Dx(log(cos(x)**2)).subs(x, pi/6)),
# [8g] 2025 #8: f'(0) of c e^(x^n) sqrt(kx + b), the first term vanishes at 0; options = small values (inner factor lost, 1/2 of the root lost, 0)
Q('u3e5q7', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(0)$ هو:", (r'2e^{x^{4}}\sqrt{5x+1}', 2*exp(x**4)*sqrt(5*x+1))),
  [O('5', 5), O('1', 1), O('10', 10), O('0', 0)],
  r"$f'(x)=2\left(4x^3e^{x^4}\sqrt{5x+1}+e^{x^4}\cdot\dfrac{5}{2\sqrt{5x+1}}\right)$" "\n" r"$f'(0)=2\left(0+1\cdot\dfrac{5}{2}\right)=5$",
  truth=Dx(2*exp(x**4)*sqrt(5*x+1)).subs(x, 0)),
# [8h1] 2025 #9: h = root of (c + k f^m) from f(a), f'(a); options = sign (f(a) negative) x missing inner factor 2
Q('u3e5q8', U3[3], 'medium',
  r"إذا كان: $h(x)=\sqrt[3]{9+2(f(x))^{2}}$ ، وكان: $f(4)=-3$ ، $f'(4)=3$ ، فإنّ $h'(4)$ هي:",
  [O(r'-\frac{4}{3}', -R(4, 3)), O(r'\frac{4}{3}', R(4, 3)), O(r'-\frac{2}{3}', -R(2, 3)), O(r'\frac{2}{3}', R(2, 3))],
  r"$h'(x)=\dfrac13\big(9+2f^2\big)^{-\frac23}\cdot4f(x)f'(x)$" "\n" r"$h'(4)=\dfrac13\cdot27^{-\frac23}\cdot4(-3)(3)=\dfrac13\cdot\dfrac19\cdot(-36)=-\dfrac43$",
  truth=(diff((9+2*s**2)**R(1, 3), s)*3).subs(s, -3)),
# [l4b] E (expected; WB u3-l4 #2), template 2026 #16: xy = sin(x + 2y) at a simple point; options = cos(pi) = -1 vs +1 x chain factor 2 kept/lost
Q('u3e5q9', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(\pi,\,0)$ هي:", (r'xy', x*y), (r'\sin(x+2y)', sin(x+2*y))),
  [O(r'-\frac{1}{\pi+2}', -1/(pi+2)), O(r'-\frac{1}{\pi+1}', -1/(pi+1)), O(r'\frac{1}{\pi-2}', 1/(pi-2)), O(r'\frac{1}{\pi-1}', 1/(pi-1))],
  r"$y+x\dfrac{dy}{dx}=\cos(x+2y)\left(1+2\dfrac{dy}{dx}\right)$" "\n" r"عند $(\pi,\,0)$: $\pi\dfrac{dy}{dx}=-1-2\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=-\dfrac{1}{\pi+2}$",
  truth=imp(x*y-sin(x+2*y), (pi, 0))),
# [l4j] E (expected; WB u3-l4 #13), template 2026 #16: second derivative of y^2 = c x^3 at a point; options = list (the term 2(y')^2 dropped, its sign, its factor 2)
Q('u3e5q10', U3[4], 'hard',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عند النقطة $(2,\,4)$ تساوي:", (r'y^{2}', y**2), (r'2x^{3}', 2*x**3)),
  [O(r'\frac{3}{4}', R(3, 4)), O('3', 3), O(r'\frac{21}{4}', R(21, 4)), O(r'\frac{15}{8}', R(15, 8))],
  r"$2y\,y'=6x^2$ ، وعند $(2,\,4)$: $8y'=24 \Rightarrow y'=3$" "\n" r"$2(y')^2+2y\,y''=12x$ ، وعند $(2,\,4)$: $18+8y''=24 \Rightarrow y''=\dfrac34$",
  truth=imp(y**2-2*x**3, (2, 4), order=2)),
# [10g] 2024 #12: cube whose side grows at a constant rate from a given length, dV/dt after a given time (update the side first);
# options = side 10 vs 6 (time added instead of rate x time) x factor dx/dt kept/dropped. New context: a growing salt crystal
Q('u3e5q11', U3[5], 'easy',
  r"بلّورة ملح على شكل مكعب طول ضلعها $4\ \text{mm}$. إذا نمت البلّورة فزاد طول ضلعها بمعدّل $3\ \text{mm/h}$ ، وظلّت محافظة على شكلها، فإنّ معدّل تغيّر حجمها بعد $2\ \text{h}$ من بدء نموّها هو:",
  [O('900', 900, units='mm^3/h'), O('300', 300, units='mm^3/h'), O('324', 324, units='mm^3/h'), O('108', 108, units='mm^3/h')],
  r"طول الضلع بعد $2\ \text{h}$: $x=4+3(2)=10\ \text{mm}$" "\n" r"$V=x^3 \Rightarrow \dfrac{dV}{dt}=3x^2\dfrac{dx}{dt}=3(100)(3)=900\ \text{mm}^3\text{/h}$",
  truth=diff(s**3, s).subs(s, 4+3*2)*3),
# [10h] 2026 #18: rooftop cylinder (figure with height and diameter) filled in L/min, constant dh/dt in m/min;
# options = L -> m^3 conversion done or not x base area pi r^2 vs the height used instead of r^2
Q('u3e5q12', U3[5], 'medium',
  r"يُبيّن الشكل الآتي خزّان ماء أسطوانيًّا على سطح بناية، ارتفاعه $3\ \text{m}$ ، وطول قُطر قاعدته $2\ \text{m}$. مُلئ الخزّان بالماء بمعدّل $150\ \text{L/min}$ ، فإنّ معدّل تغيّر ارتفاع الماء في الخزّان عند أيّ لحظة هو:",
  [O(r'\frac{3}{20\pi}', 3/(20*pi), units='m/min'), O(r'\frac{1}{20\pi}', 1/(20*pi), units='m/min'), O(r'\frac{150}{\pi}', 150/pi, units='m/min'), O(r'\frac{50}{\pi}', 50/pi, units='m/min')],
  r"$150\ \text{L/min}=0.15\ \text{m}^3\text{/min}$ ، و $r=1\ \text{m}$" "\n" r"$V=\pi r^2h=\pi h \Rightarrow 0.15=\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=\dfrac{3}{20\pi}\ \text{m/min}$",
  truth=R(150, 1000)/(pi*R(2, 2)**2),
  figure=figure('u3e5q12', fig_tank(r'$2\ \mathrm{m}$', r'$3\ \mathrm{m}$'), 2.8, 3.0)),
]

# ------------------------------------------------------------------ exam 6: figures and graphs
F6Q7, G6Q7 = [(0, 3), (3, 0), (5, 6)], [(0, 2), (2, 6), (6, 2)]     # u3e6q7: g(1) = 4 lies on the second piece of f


def fig_balloon6():
    """hot-air balloon rising from B, watched from A (2024 #11 style): right angle at B, BA labelled, the height s and the sight line dashed (u3e6q11)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Circle, Polygon
        _sketch(fig, ax)
        ax.plot([-0.8, 9.0], [0, 0], color='#333333', lw=1.4)
        ax.plot([0, 0], [0, 5.7], color='#1f5fbf', lw=1.3, ls='--')
        ax.plot([8, 0.3], [0, 5.78], color='#555555', lw=1.2, ls='--')
        ax.plot([0.4, 0.4, 0], [0, 0.4, 0.4], color='#333333', lw=1)
        ax.add_patch(Polygon([[-0.3, 5.7], [0.3, 5.7], [0.3, 6.2], [-0.3, 6.2]], closed=True, color='#8a5a2b'))
        ax.plot([-0.3, -0.95], [6.2, 7.1], color='#8a5a2b', lw=0.9); ax.plot([0.3, 0.95], [6.2, 7.1], color='#8a5a2b', lw=0.9)
        ax.add_patch(Circle((0, 7.8), 1.25, color='#d04a1a'))
        ax.annotate('', (1.9, 8.2), (1.9, 6.8), arrowprops=dict(arrowstyle='->', color='#333333', lw=1))
        ax.add_patch(Arc((8, 0), 3.2, 3.2, theta1=143.13, theta2=180, color='#d04a1a', lw=1.2))
        ax.text(5.75, 0.3, r'$\theta$', fontsize=12, color='#d04a1a')
        ax.text(3.2, -0.85, r'$200\ \mathrm{m}$', fontsize=10); ax.text(-0.75, 2.7, r'$s$', fontsize=12, color='#1f5fbf')
        ax.plot(8, 0, 'o', color='#333333', ms=5); ax.text(8.0, -0.85, r'$A$', fontsize=11)
        ax.plot(0, 0, 'o', color='#333333', ms=4); ax.text(-0.25, -0.85, r'$B$', fontsize=11)
        ax.set_xlim(-1.4, 9.2); ax.set_ylim(-1.2, 9.3)
    return draw


# ================================================================== Exam 6
E6 = [
# [6a2] 2025s #2: f'(3pi/2) of sin x + pi cos x type, the pi coefficient survives; options = sign x which term (-3 is also f(3pi/2), as -1 in the model)
Q('u3e6q1', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{3\pi}{2}\right)$ هي:", (r'3\sin x+2\pi\cos x', 3*sin(x)+2*pi*cos(x))),
  [O(r'2\pi', 2*pi), O(r'-2\pi', -2*pi), O('3', 3), O('-3', -3)],
  r"$f'(x)=3\cos x-2\pi\sin x$" "\n" r"$f'\left(\frac{3\pi}{2}\right)=3(0)-2\pi(-1)=2\pi$",
  truth=Dx(3*sin(x)+2*pi*cos(x)).subs(x, 3*pi/2)),
# [6i] 2024 #6: x where the tangent is parallel to ax + by + c = 0, with ln of a power (WB u3-l1 #9); options = values from slips
# (slope sign -a/b, the x-coefficient taken as the slope, the power 4 lost)
Q('u3e6q2', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، $x\ne0$ ، فإنّ الإحداثي $x$ للنقطة التي يكون عندها المماس موازيًا للمستقيم الذي معادلته: $8x-2y+1=0$ ، هو:", (r'\ln x^{4}', log(x**4))),
  [O('1', 1), O('-1', -1), O(r'\frac{1}{2}', R(1, 2)), O(r'\frac{1}{4}', R(1, 4))],
  r"ميل المستقيم: $-\dfrac{8}{-2}=4$" "\n" r"$f'(x)=\dfrac{4x^3}{x^4}=\dfrac4x$ ، و $\dfrac4x=4 \Rightarrow x=1$",
  truth=lambda: solve(Dx(log(x**4))-(-R(8, -2)), x)[0]),
# [6k2] 2026r #4: position when the acceleration is zero (cubic s(t)); options = positions with units (v at that instant, the value 0, the instant itself)
Q('u3e6q3', U3[1], 'medium',
  F(r"إذا كان الاقتران: $s(t)=«0»\ ,\ t\ge 0$ يُمثّل موقع جُسيم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، فإنّ موقع الجُسيم عندما يكون تسارعه صفرًا هو:", (r'9t^{2}-t^{3}', 9*t**2-t**3)),
  [O('54', 54, units='m'), O('27', 27, units='m'), O('0', 0, units='m'), O('3', 3, units='m')],
  r"$v(t)=18t-3t^2$ ، $a(t)=18-6t=0 \Rightarrow t=3$" "\n" r"$s(3)=9(9)-27=54\ \text{m}$",
  truth=lambda: (9*t**2-t**3).subs(t, solve(diff(9*t**2-t**3, t, 2), t)[0])),
# [l2b] E (expected; WB u3-l2 #21), template 2026 #12 (rate of change in context, units in the options): rectangle with length 3t + 4 and width sqrt t;
# options = list (the 1/2 of the root lost, one term only, the derivatives multiplied)
Q('u3e6q4', U3[2], 'medium',
  F(r"يُعطى طول مستطيل بالمقدار $«0»$ ، ويُعطى عرضه بالمقدار $«1»$ ، حيث $t$ الزمن بالثواني، والأبعاد بالسنتيمترات، فإنّ معدّل تغيّر مساحة المستطيل بالنسبة إلى الزمن عندما $t=4$ هو:", (r'3t+4', 3*t+4), (r'\sqrt{t}', sqrt(t))),
  [O('10', 10, units='cm^2/s'), O('14', 14, units='cm^2/s'), O('6', 6, units='cm^2/s'), O(r'\frac{3}{4}', R(3, 4), units='cm^2/s')],
  r"$A=(3t+4)\sqrt t \Rightarrow A'(t)=3\sqrt t+(3t+4)\cdot\dfrac{1}{2\sqrt t}$" "\n" r"$A'(4)=3(2)+\dfrac{16}{4}=10\ \text{cm}^2\text{/s}$",
  truth=diff((3*t+4)*sqrt(t), t).subs(t, 4)),
# [l2e] E (expected; WB u3-l2 #18), template 2024 #5 (second derivative at a point): f = 4 ln x / x, f''(1);
# options = sign (numerator order of the quotient rule) x slip (derivative of 1 - ln x taken +1/x)
Q('u3e6q5', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، $x>0$ ، فإنّ $f''(1)$ هي:", (r'\frac{4\ln x}{x}', 4*log(x)/x)),
  [O('-12', -12), O('12', 12), O('-4', -4), O('4', 4)],
  r"$f'(x)=\dfrac{4(1-\ln x)}{x^2}$" "\n" r"$f''(x)=\dfrac{4\left(-\frac1x\cdot x^2-(1-\ln x)(2x)\right)}{x^4}=\dfrac{4(2\ln x-3)}{x^3}$ ، و $f''(1)=4(-3)=-12$",
  truth=diff(4*log(x)/x, x, 2).subs(x, 1)),
# [8f6] 2026r #9: dy/dx of log(polynomial), base 10 unwritten, domain given; options = list (ln 10 in the denominator, in the numerator, missing; the fraction upside down)
Q('u3e6q6', U3[3], 'easy',
  r"إذا كان: $y=\log(4x-x^{3})\ ,\ 0<x<2$ ، فإنّ $\dfrac{dy}{dx}$ هي:",
  [O(r'\frac{4-3x^{2}}{(4x-x^{3})\ln 10}', (4-3*x**2)/((4*x-x**3)*log(10))), O(r'\frac{(4-3x^{2})\ln 10}{4x-x^{3}}', (4-3*x**2)*log(10)/(4*x-x**3)),
   O(r'\frac{4-3x^{2}}{4x-x^{3}}', (4-3*x**2)/(4*x-x**3)), O(r'\frac{4x-x^{3}}{4-3x^{2}}', (4*x-x**3)/(4-3*x**2))],
  r"$\dfrac{d}{dx}\log u=\dfrac{u'}{u\ln10}$ ، و $u=4x-x^3$ ، $u'=4-3x^2$" "\n" r"$\dfrac{dy}{dx}=\dfrac{4-3x^2}{(4x-x^3)\ln10}$",
  truth=diff(log(4*x-x**3, 10), x)),
# [8k2] E (expected: chain rule from two graphs), template 2026 #14: h = f(g(x)) from two piecewise-linear graphs; options = f' evaluated at g(a) vs at a x sign
Q('u3e6q7', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f\big(g(x)\big)$ ، فإنّ $h'(1)$ هي:",
  [O('6', 6), O('-6', -6), O('-2', -2), O('2', 2)],
  r"من الشكل: $g(1)=4$ ، $g'(1)=2$ ، و $f'(4)=3$ (ميل القطعة من $(3,0)$ إلى $(5,6)$)" "\n" r"$h'(1)=f'\big(g(1)\big)\cdot g'(1)=f'(4)\cdot g'(1)=3(2)=6$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(gv(1))*gs(1))(*pw(F6Q7), *pw(G6Q7)),
  figure=figure('u3e6q7', draw_two(F6Q7, G6Q7, 6, 6, (4.9, 3.6), (0.75, 4.9)))),
# [l3c] E (expected; WB u3-l3 #18), template 2026 #17: ellipse x = a cos t, y = b sin t with numbers, y-intercept of the tangent at t = pi/4;
# options = values from the tangent line (the x-intercept, the y of the point, the slope's sign)
Q('u3e6q8', U3[3], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى المعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، $0\le t\le2\pi$ عندما $t=\frac{\pi}{4}$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'3\cos t', 3*cos(t)), (r'4\sin t', 4*sin(t))),
  [O(r'4\sqrt{2}', 4*sqrt(2)), O(r'3\sqrt{2}', 3*sqrt(2)), O(r'2\sqrt{2}', 2*sqrt(2)), O('0', 0)],
  r"$\dfrac{dy}{dx}=\dfrac{4\cos t}{-3\sin t}=-\dfrac43$ عند $t=\frac{\pi}{4}$ ، ونقطة التماس $\left(\dfrac{3\sqrt2}{2},\ 2\sqrt2\right)$" "\n" r"$l$: $y-2\sqrt2=-\dfrac43\left(x-\dfrac{3\sqrt2}{2}\right)$ ، وعند $x=0$: $y=2\sqrt2+2\sqrt2=4\sqrt2$",
  truth=lambda: (lambda xt, yt: (yt-diff(yt, t)/diff(xt, t)*xt).subs(t, pi/4))(3*cos(t), 4*sin(t))),
# [9a1] 2026 #16: a^x ln y = x/y - 1, dy/dx at the point where y = 1 (find x first); options = unit fractions
# (the -x y' term dropped, sign slip in the quotient rule, 1/4 a filler as 1/2 in the model)
Q('u3e6q9', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عندما $y=1$ هو:", (r'2^{x}\ln y', 2**x*log(y)), (r'\frac{x}{y}-1', x/y-1)),
  [O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{1}{2}', R(1, 2)), O('1', 1), O(r'\frac{1}{4}', R(1, 4))],
  r"عندما $y=1$: $0=x-1 \Rightarrow x=1$" "\n" r"$2^x\ln2\ln y+\dfrac{2^x}{y}\dfrac{dy}{dx}=\dfrac{y-x\frac{dy}{dx}}{y^2}$ ، وعند $(1,\,1)$: $2\dfrac{dy}{dx}=1-\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=\dfrac13$",
  truth=lambda: imp(2**x*log(y)-x/y+1, (solve((x/y-1).subs(y, 1), x)[0], 1))),
# [l4g] E (expected; WB u3-l4 #14), template 2025s #5: slope of the normal to (x + y)^3 = x + 8y at (1, 0); options = tangent vs normal slope x sign
Q('u3e6q10', U3[4], 'medium',
  F(r"ميل العمودي على المماس لمنحنى العلاقة: $«0»=«1»$ عند النقطة $(1,\,0)$ هو:", (r'(x+y)^{3}', (x+y)**3), (r'x+8y', x+8*y)),
  [O(r'-\frac{5}{2}', -R(5, 2)), O(r'\frac{5}{2}', R(5, 2)), O(r'\frac{2}{5}', R(2, 5)), O(r'-\frac{2}{5}', -R(2, 5))],
  r"$3(x+y)^2\left(1+\dfrac{dy}{dx}\right)=1+8\dfrac{dy}{dx}$ ، وعند $(1,\,0)$: $3+3\dfrac{dy}{dx}=1+8\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=\dfrac25$" "\n" r"ميل العمودي: $-\dfrac{1}{2/5}=-\dfrac52$",
  truth=lambda: -1/imp((x+y)**3-x-8*y, (1, 0))),
# [10f] 2024 #11: object rising with s = k t^2 watched from a fixed point (figure), dtheta/dt after a given time, decimals in rad/min; new context: a hot-air balloon
# options = the value, sec^2 theta forgotten, cos^2 theta alone, cos theta alone (the model's c, d)
Q('u3e6q11', U3[5], 'medium',
  r"يُبيّن الشكل الآتي راصدًا عند النقطة $A$ يتابع بالون هواء ساخن يرتفع رأسيًّا إلى أعلى من النقطة $B$. إذا أُعطي ارتفاع البالون بالاقتران: $s(t)=6t^{2}$ ، حيث $s$ الارتفاع بالأمتار، و $t$ الزمن بالدقائق، فإنّ معدّل تغيّر زاوية الارتفاع $\theta$ بعد $5$ دقائق من بدء ارتفاعه هو:",
  [D('0.192', units='rad/min'), D('0.3', units='rad/min'), D('0.64', units='rad/min'), D('0.8', units='rad/min')],
  r"$\tan\theta=\dfrac{s}{200} \Rightarrow \sec^2\theta\,\dfrac{d\theta}{dt}=\dfrac{1}{200}\cdot\dfrac{ds}{dt}$" "\n" r"عند $t=5$: $s=150$ ، $\dfrac{ds}{dt}=12t=60$ ، $\cos\theta=\dfrac{200}{250}=0.8$" "\n" r"$\dfrac{d\theta}{dt}=\dfrac{60}{200}(0.8)^2=0.192\ \text{rad/min}$",
  truth=diff(atan(6*t**2/200), t).subs(t, 5),
  figure=figure('u3e6q11', fig_balloon6(), 3.4, 3.2)),
# [10i] 2026r #13: sphere, dr/dt -> dV/dt at r (units in the options), multiples of pi; new context: a soap bubble
# options = dr/dt forgotten, (r^3)' written r^2 (the 3 lost), V itself times dr/dt (not differentiated)
Q('u3e6q12', U3[5], 'easy',
  r"فقاعة صابون كروية الشكل يزداد نصف قطرها بمعدّل $\frac{1}{2}\ \text{cm/s}$ ، فإنّ معدّل تغيّر حجمها عندما يكون نصف قطرها $4\ \text{cm}$ هو:",
  [O(r'32\pi', 32*pi, units='cm^3/s'), O(r'64\pi', 64*pi, units='cm^3/s'), O(r'\frac{32\pi}{3}', 32*pi/3, units='cm^3/s'), O(r'\frac{128\pi}{3}', 128*pi/3, units='cm^3/s')],
  r"$V=\dfrac43\pi r^3 \Rightarrow \dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt}$" "\n" r"$\dfrac{dV}{dt}=4\pi(16)\left(\dfrac12\right)=32\pi\ \text{cm}^3\text{/s}$",
  truth=diff(R(4, 3)*pi*s**3, s).subs(s, 4)*R(1, 2)),
]

# ------------------------------------------------------------------ exam 7: figures and graphs
F7Q5, G7Q5 = [(0, 6), (3, 0), (6, 3)], [(0, 3), (4, 3), (6, 1)]     # u3e7q5: g horizontal at x = 2


def fig_lift7():
    """outside lift rising on a tower from B, watched from A (2024 #11 style): right angle at B, BA labelled, the height h, the sight line dashed (u3e7q11)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Rectangle
        _sketch(fig, ax)
        ax.plot([-3.0, 7.4], [0, 0], color='#333333', lw=1.4)
        ax.add_patch(Rectangle((-2.4, 0), 2.4, 10.0, fc='#eef1f5', ec='#333333', lw=1.2))
        for x0 in (-2.0, -1.2, -0.5):
            for y0 in np.arange(0.8, 9.5, 1.3):
                ax.add_patch(Rectangle((x0, y0), 0.35, 0.65, fc='#c9d6e8', ec='none'))
        ax.add_patch(Rectangle((0, 8.0), 0.8, 1.15, fc='#d04a1a', ec='#333333', lw=1))
        ax.annotate('', (1.35, 9.6), (1.35, 8.2), arrowprops=dict(arrowstyle='->', color='#333333', lw=1))
        ax.plot([0.4, 0.4], [0, 8.0], color='#1f5fbf', lw=1.3, ls='--')
        ax.plot([6.4, 0.55], [0, 7.8], color='#555555', lw=1.2, ls='--')
        ax.plot([0.8, 0.8, 0.4], [0, 0.4, 0.4], color='#333333', lw=1)
        ax.add_patch(Arc((6.4, 0), 2.8, 2.8, theta1=126.87, theta2=180, color='#d04a1a', lw=1.2))
        ax.text(4.45, 0.45, r'$\theta$', fontsize=12, color='#d04a1a')
        ax.text(2.6, -0.95, r'$30\ \mathrm{m}$', fontsize=10); ax.text(0.6, 3.8, r'$h$', fontsize=12, color='#1f5fbf')
        ax.plot(6.4, 0, 'o', color='#333333', ms=5); ax.text(6.3, -0.95, r'$A$', fontsize=11)
        ax.plot(0.4, 0, 'o', color='#333333', ms=4); ax.text(0.15, -0.95, r'$B$', fontsize=11)
        ax.set_xlim(-3.1, 7.6); ax.set_ylim(-1.3, 10.3)
    return draw


def fig_plane7():
    """plane at a constant height passing over a radar (WB u3-l5 #7): the height labelled, the flight path and the sight line dashed (u3e7q12)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Polygon
        _sketch(fig, ax)
        ax.annotate('', (6.0, 0), (-1.5, 0), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1.1))
        ax.annotate('', (0, 4.1), (0, -0.7), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1.1))
        ax.text(6.05, -0.3, r'$x$', fontsize=11); ax.text(0.1, 4.0, r'$y$', fontsize=11)
        for r_ in (0.25, 0.42, 0.6, 0.78):
            ax.add_patch(Arc((0, 0), 2*r_, 2*r_, theta1=0, theta2=90, color='#888888', lw=0.8))
        ax.plot(0, 0, 'o', color='#555555', ms=5)
        ax.annotate('', (-0.35, 3), (-0.35, 0), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(-1.45, 1.4, r'$3\ \mathrm{km}$', fontsize=10)
        ax.plot([0, 3.85], [3, 3], color='#555555', lw=1.1, ls='--')
        ax.plot([0, 3.9], [0, 2.93], color='#555555', lw=1.1, ls='--')
        ax.add_patch(Polygon([[3.8, 2.93], [4.0, 3.12], [5.0, 3.12], [5.45, 3.0], [5.0, 2.9], [4.0, 2.88]], closed=True, color='#6b7280'))
        ax.add_patch(Polygon([[4.35, 3.0], [4.15, 2.45], [4.45, 2.45], [4.85, 3.0]], closed=True, color='#6b7280'))
        ax.add_patch(Polygon([[3.8, 3.05], [3.65, 3.42], [3.92, 3.42], [4.15, 3.1]], closed=True, color='#6b7280'))
        ax.set_xlim(-1.7, 6.5); ax.set_ylim(-0.9, 4.4)
    return draw


# ================================================================== Exam 7
E7 = [
# [6a4] 2024s #3: f'(0) of sin(x/a) + a trig value that is a constant; options = chain factor kept/dropped x sign
Q('u3e7q1', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(0)$ هي:", (r'\sin\frac{x}{3}+\cos\frac{\pi}{3}', sin(x/3)+cos(pi/3))),
  [O(r'\frac{1}{3}', R(1, 3)), O(r'-\frac{1}{3}', -R(1, 3)), O('1', 1), O('-1', -1)],
  r"$\cos\frac{\pi}{3}$ عدد ثابت مشتقته صفر" "\n" r"$f'(x)=\dfrac13\cos\dfrac x3$ ، و $f'(0)=\dfrac13$",
  truth=Dx(sin(x/3)+cos(pi/3)).subs(x, 0)),
# [6c] 2024s #2: y'(a) of a quotient by x that simplifies, e^2 a constant coefficient; options = sign of the e^x term x stray constant (the coefficient e^2 lost: 1 instead of e^2)
Q('u3e7q2', U3[1], 'medium',
  F(r"إذا كان: $y=«0»$ ، $x\ne0$ ، فإنّ $\dfrac{dy}{dx}$ عندما $x=2$ هي:", (r'\dfrac{(e\,x)^{2}-3x\,e^{x}}{x}', ((E*x)**2-3*x*exp(x))/x)),
  [O(r'-2e^{2}', -2*E**2), O(r'4e^{2}', 4*E**2), O(r'1-3e^{2}', 1-3*E**2), O(r'1+3e^{2}', 1+3*E**2)],
  r"بعد القسمة على $x$: $y=e^2x-3e^x$ ، و $e^2$ عدد ثابت" "\n" r"$\dfrac{dy}{dx}=e^2-3e^x$ ، وعند $x=2$: $e^2-3e^2=-2e^2$",
  truth=Dx(((E*x)**2-3*x*exp(x))/x).subs(x, 2)),
# [6l1] 2025 #4: s(t) = A sin kt (a pendulum weight), position when the velocity is zero; options = +-A, +-k, 0 (s = 0 solved instead of v = 0), +-Ak
Q('u3e7q3', U3[1], 'easy',
  F(r"إذا تأرجح ثقل بندول حول موضع اتزانه، وحدّد الاقتران: $s(t)=«0»$ موقع الثقل عند أيّ زمن لاحق، حيث $t$ الزمن بالثواني، و $s$ الموقع بالسنتيمترات، فإنّ موقع الثقل عندما تكون سرعته صفرًا هو:", (r'3\sin 2t', 3*sin(2*t))),
  [O(r'\pm 3', S_(3, -3), 'set', units='cm'), O(r'\pm 2', S_(2, -2), 'set', units='cm'), O('0', S_(0), 'set', units='cm'), O(r'\pm 6', S_(6, -6), 'set', units='cm')],
  r"$v(t)=6\cos2t=0 \Rightarrow \cos2t=0 \Rightarrow \sin2t=\pm1$" "\n" r"$s=3(\pm1)=\pm3\ \text{cm}$",
  truth=lambda: FiniteSet(*[(3*sin(2*t)).subs(t, t0) for t0 in sols(diff(3*sin(2*t), t), 0, 5)])),
# [7h] 2026 #11: combination f'' - k f' for e^(kx) + e^(-kx), one term cancels (here e^(3x)); options = sign x surviving exponential
Q('u3e7q4', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''(x)-3f'(x)$ هي:", (r'e^{3x}+e^{-3x}', exp(3*x)+exp(-3*x))),
  [O(r'18e^{-3x}', 18*exp(-3*x)), O(r'-18e^{-3x}', -18*exp(-3*x)), O(r'18e^{3x}', 18*exp(3*x)), O(r'-18e^{3x}', -18*exp(3*x))],
  r"$f'(x)=3e^{3x}-3e^{-3x}$ ، $f''(x)=9e^{3x}+9e^{-3x}$" "\n" r"$f''-3f'=9e^{3x}+9e^{-3x}-9e^{3x}+9e^{-3x}=18e^{-3x}$",
  truth=diff(exp(3*x)+exp(-3*x), x, 2)-3*Dx(exp(3*x)+exp(-3*x))),
# [7c5] 2026r #3: h = f/(g + c) from two piecewise-linear graphs, g horizontal at a; options = sign (numerator order) x magnitude (c forgotten in the denominator)
Q('u3e7q5', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=\dfrac{f(x)}{g(x)+2}$ ، فإنّ $h'(2)$ هي:",
  [O(r'-\frac{2}{5}', -R(2, 5)), O(r'\frac{2}{5}', R(2, 5)), O(r'-\frac{2}{3}', -R(2, 3)), O(r'\frac{2}{3}', R(2, 3))],
  r"من الشكل: $f(2)=2$ ، $f'(2)=-2$ ، $g(2)=3$ ، $g'(2)=0$" "\n" r"$h'(2)=\dfrac{f'(2)\big(g(2)+2\big)-f(2)g'(2)}{\big(g(2)+2\big)^2}=\dfrac{(-2)(5)-0}{25}=-\dfrac25$",
  truth=lambda: (lambda fv, fs, gv, gs: (fs(2)*(gv(2)+2)-fv(2)*gs(2))/(gv(2)+2)**2)(*pw(F7Q5), *pw(G7Q5)),
  figure=figure('u3e7q5', draw_two(F7Q5, G7Q5, 6, 6, (0.85, 1.75), (4.75, 2.9)))),
# [8f3] 2025 #11: f'(x) of log10 of a product (1 - bx)(1 + bx), the denominator printed 9x^2 - 1; options = ln 10 position x sign
Q('u3e7q6', U3[3], 'medium',
  r"إذا كان: $f(x)=\log\big((1-3x)(1+3x)\big)$ ، $-\frac{1}{3}<x<\frac{1}{3}$ ، فإنّ $f'(x)$ هي:",
  [O(r'\frac{18x}{(9x^{2}-1)\ln 10}', 18*x/((9*x**2-1)*log(10))), O(r'\frac{-18x}{(9x^{2}-1)\ln 10}', -18*x/((9*x**2-1)*log(10))),
   O(r'\frac{18x\cdot\ln 10}{9x^{2}-1}', 18*x*log(10)/(9*x**2-1)), O(r'\frac{-18x\cdot\ln 10}{9x^{2}-1}', -18*x*log(10)/(9*x**2-1))],
  r"$f(x)=\log(1-9x^2)$ ، و $f'(x)=\dfrac{-18x}{(1-9x^2)\ln10}$" "\n" r"بضرب البسط والمقام في $-1$: $f'(x)=\dfrac{18x}{(9x^2-1)\ln10}$",
  truth=diff(log((1-3*x)*(1+3*x), 10), x)),
# [l3d] E (expected; WB u3-l3 #19), template 2025s #7 (a point where f' has a given value): y = e^(2x), the point where the tangent slope is 1;
# options = points (e^(2x) = 2 instead of 1/2, chain factor 2 lost, 2x not divided by 2)
Q('u3e7q7', U3[3], 'medium',
  r"إحداثيا النقطة $P$ الواقعة على منحنى الاقتران: $y=e^{2x}$ ، التي يكون عندها ميل المماس $1$ ، هما:",
  [O(r'\left(-\frac{1}{2}\ln 2,\ \frac{1}{2}\right)', Tuple(-log(2)/2, R(1, 2)), 'tuple'), O(r'\left(\frac{1}{2}\ln 2,\ 2\right)', Tuple(log(2)/2, 2), 'tuple'),
   O(r'(0,\ 1)', Tuple(0, 1), 'tuple'), O(r'\left(-\ln 2,\ \frac{1}{2}\right)', Tuple(-log(2), R(1, 2)), 'tuple')],
  r"$y'=2e^{2x}=1 \Rightarrow e^{2x}=\dfrac12$" "\n" r"$2x=\ln\dfrac12=-\ln2 \Rightarrow x=-\dfrac12\ln2$ ، و $y=e^{2x}=\dfrac12$",
  truth=lambda: (lambda x0: Tuple(x0, exp(2*x0)))([r_ for r_ in solve(Dx(exp(2*x))-1, x) if r_.is_real][0])),
# [l3g] E (expected; WB u3-l3 #28), template 2025s #9 ((f o g)'(a)): f(u) = u^3 + 2, u = g(x) = sqrt x at x = 4;
# options = list (f'(u) alone, the 1/2 of the root lost, g' alone)
Q('u3e7q8', U3[3], 'easy',
  F(r"إذا كان: $f(u)=«0»$ ، $u=g(x)=«1»$ ، فإنّ $(f\circ g)'(4)$ هي:", (r'u^{3}+2', u**3+2), (r'\sqrt{x}', sqrt(x))),
  [O('3', 3), O('12', 12), O('6', 6), O(r'\frac{1}{4}', R(1, 4))],
  r"$g(4)=2$ ، $f'(u)=3u^2 \Rightarrow f'(2)=12$ ، $g'(x)=\dfrac{1}{2\sqrt x} \Rightarrow g'(4)=\dfrac14$" "\n" r"$(f\circ g)'(4)=f'\big(g(4)\big)\cdot g'(4)=12\cdot\dfrac14=3$",
  truth=diff((u**3+2).subs(u, sqrt(x)), x).subs(x, 4)),
# [9a1] 2026 #16: a^x ln y = xy - 1, dy/dx at the point where y = 1 (find x first); options = unit fractions
# (the x y' term dropped, sign slip in the product rule, 1/3 a filler as 1/2 in the model)
Q('u3e7q9', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عندما $y=1$ هو:", (r'5^{x}\ln y', 5**x*log(y)), (r'xy-1', x*y-1)),
  [O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{5}', R(1, 5)), O(r'\frac{1}{6}', R(1, 6)), O(r'\frac{1}{3}', R(1, 3))],
  r"عندما $y=1$: $0=x-1 \Rightarrow x=1$" "\n" r"$5^x\ln5\ln y+\dfrac{5^x}{y}\dfrac{dy}{dx}=y+x\dfrac{dy}{dx}$ ، وعند $(1,\,1)$: $5\dfrac{dy}{dx}=1+\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=\dfrac14$",
  truth=lambda: imp(5**x*log(y)-x*y+1, (solve((x*y-1).subs(y, 1), x)[0], 1))),
# [9c] 2026 #17: tangent to sqrt x + sqrt y = c at a lattice point, y-intercept; options = values from slips (the x-intercept, -m x1 without y1, sign of the slope)
Q('u3e7q10', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=7$ عند النقطة $(9,\,16)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'\sqrt{x}+\sqrt{y}', sqrt(x)+sqrt(y))),
  [O('28', 28), O('21', 21), O('12', 12), O('4', 4)],
  r"$\dfrac{1}{2\sqrt x}+\dfrac{1}{2\sqrt y}\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{\sqrt y}{\sqrt x}=-\dfrac43$" "\n" r"$l$: $y-16=-\dfrac43(x-9)$ ، وعند $x=0$: $y=16+12=28$",
  truth=lambda: 16-9*imp(sqrt(x)+sqrt(y)-7, (9, 16))),
# [10f] 2024 #11: object rising at a constant speed watched from a fixed point (figure), dtheta/dt at a given height, decimals in rad/min; new context: an outside lift on a tower
# options = the value, sec^2 theta forgotten, cos^2 theta alone, cos theta alone (the model's c, d)
Q('u3e7q11', U3[5], 'medium',
  r"يُبيّن الشكل الآتي مصعدًا خارجيًّا يرتفع رأسيًّا على واجهة برج من النقطة $B$ بسرعة ثابتة مقدارها $60\ \text{m/min}$ ، ويرصده شخص عند النقطة $A$ ، فإنّ معدّل تغيّر زاوية الارتفاع $\theta$ عندما يكون المصعد على ارتفاع $40\ \text{m}$ هو:",
  [D('0.72', units='rad/min'), D('2', units='rad/min'), D('0.36', units='rad/min'), D('0.6', units='rad/min')],
  r"$\tan\theta=\dfrac{h}{30} \Rightarrow \sec^2\theta\,\dfrac{d\theta}{dt}=\dfrac{1}{30}\cdot\dfrac{dh}{dt}$" "\n" r"عند $h=40$: الوتر $50$ ، $\cos\theta=\dfrac{30}{50}=0.6$" "\n" r"$\dfrac{d\theta}{dt}=\dfrac{60}{30}(0.6)^2=0.72\ \text{rad/min}$",
  truth=diff(atan(s/30), s).subs(s, 40)*60,
  figure=figure('u3e7q11', fig_lift7(), 3.2, 3.3)),
# [l5b] E (expected; WB u3-l5 #7), template 2023 #11: plane at a constant height passes over a radar, the distance rate given -> the speed of the plane (figure);
# options = list (ratio x/D instead of D/x, the height used instead of x, the distance rate itself)
Q('u3e7q12', U3[5], 'medium',
  r"حلّقت طائرة على ارتفاع ثابت $3\ \text{km}$ ، ومرّت أثناء تحليقها مباشرة فوق رادار كما في الشكل الآتي. عندما أصبح البُعد بينها وبين الرادار $5\ \text{km}$ ، كان معدّل تغيّر هذا البُعد $480\ \text{km/h}$ ، فإنّ سرعة الطائرة في هذه اللحظة هي:",
  [O('600', 600, units='km/h'), O('384', 384, units='km/h'), O('800', 800, units='km/h'), O('480', 480, units='km/h')],
  r"$D^2=x^2+9$ ، وعند $D=5$: $x=4$" "\n" r"$D\dfrac{dD}{dt}=x\dfrac{dx}{dt} \Rightarrow 5(480)=4\dfrac{dx}{dt} \Rightarrow \dfrac{dx}{dt}=600\ \text{km/h}$",
  truth=lambda: (lambda D0, h0, rate: D0*rate/sqrt(D0**2-h0**2))(5, 3, 480),
  figure=figure('u3e7q12', fig_plane7(), 3.6, 2.5)),
]

# ------------------------------------------------------------------ exam 8: figures and graphs
F8Q5, G8Q5 = [(0, 1), (2, 3), (4, 3), (6, 1)], [(0, 6), (1, 6), (4, 0), (6, 2)]     # u3e8q5: f horizontal at x = 3 (the model's vertex)


def fig_bump8():
    """the speed bump of WB u3-l3 #30-31 on a grid: x = 12 sin t, y = 3 + 3 cos 2t, lengths in cm (u3e8q7)."""
    def draw(fig, ax):
        axes_style(ax, (-13.6, 13.6), (-0.9, 7.6), grid=True)
        ax.set_xticks([v_ for v_ in range(-12, 13, 2) if v_ != 0]); ax.set_yticks(range(1, 7)); ax.tick_params(labelsize=7)
        ts = np.linspace(-np.pi/2, np.pi/2, 240)
        ax.plot(12*np.sin(ts), 3+3*np.cos(2*ts), color='#1f5fbf', lw=2)
    return draw


def slope_at_x_intercepts8():
    """the common slope of the tangents where 3x^2 + xy + y^2 = 12 meets the x-axis (u3e8q10)."""
    rel = 3*x**2+x*y+y**2-12
    slopes = {imp(rel, (r_, 0)) for r_ in solve(rel.subs(y, 0), x)}
    assert len(slopes) == 1, slopes
    return slopes.pop()


# ================================================================== Exam 8
E8 = [
# [6a7] 2026r #1: f'(0) of k sin x - e^(-x); options = small integers (sign of (e^-x)', the trig part only, the exponential part only)
Q('u3e8q1', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(0)$ هي:", (r'4\sin x-e^{-x}', 4*sin(x)-exp(-x))),
  [O('5', 5), O('3', 3), O('4', 4), O('1', 1)],
  r"$f'(x)=4\cos x+e^{-x}$" "\n" r"$f'(0)=4(1)+1=5$",
  truth=Dx(4*sin(x)-exp(-x)).subs(x, 0)),
# [6o] 2026 #9: f'(x) x f(x) for a sin/cos sum collapses to a double angle (with a common coefficient); options = sign x sin/cos
Q('u3e8q2', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)\times f(x)$ هو:", (r'2\sin x+2\cos x', 2*sin(x)+2*cos(x))),
  [O(r'4\cos 2x', 4*cos(2*x)), O(r'-4\cos 2x', -4*cos(2*x)), O(r'4\sin 2x', 4*sin(2*x)), O(r'-4\sin 2x', -4*sin(2*x))],
  r"$f'(x)=2\cos x-2\sin x$" "\n" r"$f'(x)f(x)=4(\cos x-\sin x)(\cos x+\sin x)=4(\cos^2x-\sin^2x)=4\cos2x$",
  truth=Dx(2*sin(x)+2*cos(x))*(2*sin(x)+2*cos(x))),
# [6l2] 2025s #10: s(t) = c - k sin t, position at the first instant of rest; options = integers with units (s(0), the second instant of rest, the coefficient k)
Q('u3e8q3', U3[1], 'medium',
  F(r"إذا كان الاقتران: $s(t)=«0»\ ,\ t\ge 0$ يُمثّل موقع جُسيم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، فإنّ موقع الجُسيم عندما كان في حالة سكون لحظي أوّل مرة بعد انطلاقه هو:", (r'6-2\sin t', 6-2*sin(t))),
  [O('4', 4, units='m'), O('6', 6, units='m'), O('8', 8, units='m'), O('2', 2, units='m')],
  r"$v(t)=-2\cos t=0$ ، وأوّل مرة عند $t=\frac{\pi}{2}$" "\n" r"$s\left(\frac{\pi}{2}\right)=6-2(1)=4\ \text{m}$",
  truth=lambda: (6-2*sin(t)).subs(t, min(solve(diff(6-2*sin(t), t), t)))),
# [7a] 2023 #2: f'(x) of (x - a) cos x, the answer written cos x + (a - x) sin x; options = pairing of the linear factor x sign
Q('u3e8q4', U3[2], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'(x-3)\cos x', (x-3)*cos(x))),
  [O(r'\cos x+(3-x)\sin x', cos(x)+(3-x)*sin(x)), O(r'(x-3)\cos x+\sin x', (x-3)*cos(x)+sin(x)), O(r'(3-x)\cos x+\sin x', (3-x)*cos(x)+sin(x)), O(r'\cos x+(x-3)\sin x', cos(x)+(x-3)*sin(x))],
  r"$f'(x)=(1)\cos x+(x-3)(-\sin x)$" "\n" r"$f'(x)=\cos x+(3-x)\sin x$",
  truth=Dx((x-3)*cos(x))),
# [7c1] 2024s #5: h = f g from two graphs, f horizontal at the point (the model's vertex, f'(a) = 0); options = list built from the readings (f'g', f(a) alone, g'(a) alone)
Q('u3e8q5', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f(x)\,g(x)$ ، فإنّ $h'(3)$ هي:",
  [O('-6', -6), O('0', 0), O('3', 3), O('-2', -2)],
  r"من الشكل: $f(3)=3$ ، $f'(3)=0$ ، $g(3)=2$ ، $g'(3)=-2$" "\n" r"$h'(3)=f'(3)g(3)+f(3)g'(3)=0(2)+3(-2)=-6$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(3)*gv(3)+fv(3)*gs(3))(*pw(F8Q5), *pw(G8Q5)),
  figure=figure('u3e8q5', draw_two(F8Q5, G8Q5, 6, 6, (0.55, 2.35), (1.75, 5.3)))),
# [8f1] 2026 #13: f'(e) of log_a(c + ln x); options = e vs 1/e x ln(a^(c+1)) vs ln(a^c)
Q('u3e8q6', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(e)$ هي:", (r'\log_{5}(1+\ln x)', log(1+log(x), 5))),
  [O(r'\frac{1}{e\ln 25}', 1/(E*log(25))), O(r'\frac{1}{e\ln 5}', 1/(E*log(5))), O(r'\frac{e}{\ln 25}', E/log(25)), O(r'\frac{e}{\ln 5}', E/log(5))],
  r"$f'(x)=\dfrac{1}{(1+\ln x)\ln5}\cdot\dfrac1x$" "\n" r"$f'(e)=\dfrac{1}{(1+1)\ln5\cdot e}=\dfrac{1}{e\cdot2\ln5}=\dfrac{1}{e\ln25}$",
  truth=Dx(log(1+log(x), 5)).subs(x, E)),
# [l3b] E (expected; WB u3-l3 #30), template 2026 #15: speed bump x = 12 sin t, y = 3 + 3 cos 2t (figure), slope at a special t; options = sign x chain factor 2 kept/lost
Q('u3e8q7', U3[3], 'medium',
  F(r"يُبيّن الشكل الآتي مطبّ سرعة صُمّم للتخفيف من سرعة السيارات على أحد الطرق، حيث يُمثّل المحور $x$ سطح الطريق، وتُقاس جميع الأطوال بالسنتيمترات. إذا كانت المعادلتان الوسيطيتان لمنحنى المطبّ هما: $x=«0»$ ، $y=«1»$ ، حيث: $-\frac{\pi}{2}\le t\le\frac{\pi}{2}$ ، فإنّ ميل المماس لمنحنى المطبّ عندما $t=\frac{\pi}{6}$ هو:", (r'12\sin t', 12*sin(t)), (r'3+3\cos 2t', 3+3*cos(2*t))),
  [O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{4}', -R(1, 4)), O(r'\frac{1}{4}', R(1, 4))],
  r"$\dfrac{dy}{dx}=\dfrac{-6\sin2t}{12\cos t}$" "\n" r"عند $t=\frac{\pi}{6}$: $\dfrac{-6\cdot\frac{\sqrt3}{2}}{12\cdot\frac{\sqrt3}{2}}=-\dfrac12$",
  truth=lambda: (lambda xt, yt: (diff(yt, t)/diff(xt, t)).subs(t, pi/6))(12*sin(t), 3+3*cos(2*t)),
  figure=figure('u3e8q7', fig_bump8(), 4.2, 2.5)),
# [l3e] E (expected; WB u3-l3 #27), template 2024s #4 (velocity when the acceleration is zero): car with v(t) = 12 t e^(-0.02 t^2); values with sqrt e;
# options = sign of the exponent x chain factor 2 of t^2 lost (t^2 = 50)
Q('u3e8q8', U3[3], 'hard',
  F(r"يُمثّل الاقتران: $v(t)=«0»$ ، $0\le t\le10$ سرعة سيارة (بالمتر لكل ثانية) تتحرّك في مسار مستقيم، حيث $t$ الزمن بالثواني. سرعة السيارة عندما يكون تسارعها صفرًا هي:", (r'12t\,e^{-0.02t^{2}}', 12*t*exp(-R(2, 100)*t**2))),
  [O(r'\frac{60}{\sqrt{e}}', 60/sqrt(E), units='m/s'), O(r'60\sqrt{e}', 60*sqrt(E), units='m/s'), O(r'\frac{60\sqrt{2}}{e}', 60*sqrt(2)/E, units='m/s'), O(r'60\sqrt{2}\,e', 60*sqrt(2)*E, units='m/s')],
  r"$a(t)=12e^{-0.02t^2}+12t(-0.04t)e^{-0.02t^2}=12e^{-0.02t^2}(1-0.04t^2)$" "\n" r"$a(t)=0 \Rightarrow t^2=25 \Rightarrow t=5$ ، و $v(5)=60e^{-0.5}=\dfrac{60}{\sqrt e}\ \text{m/s}$",
  truth=lambda: (lambda v_: v_.subs(t, [r_ for r_ in solve(diff(v_, t), t) if r_ > 0][0]))(12*t*exp(-t**2/50))),
# [l4a] E (expected; WB u3-l4 #1), template 2026 #16: x^3 y^3 = c at a point; options = sign x ratio y/x vs x/y
Q('u3e8q9', U3[4], 'easy',
  F(r"إذا كان: $«0»=125$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(1,\,5)$ هي:", (r'x^{3}y^{3}', x**3*y**3)),
  [O('-5', -5), O('5', 5), O(r'-\frac{1}{5}', -R(1, 5)), O(r'\frac{1}{5}', R(1, 5))],
  r"$3x^2y^3+3x^3y^2\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac yx$" "\n" r"عند $(1,\,5)$: $\dfrac{dy}{dx}=-5$",
  truth=imp(x**3*y**3-125, (1, 5))),
# [l4h] E (expected; WB u3-l4 #16), template 2026 #17: the x-intercepts of 3x^2 + xy + y^2 = 12, the common slope of the tangents there; options = sign x reciprocal
Q('u3e8q10', U3[4], 'medium',
  F(r"إذا قطع منحنى العلاقة: $«0»=12$ المحور $x$ في نقطتين، فإنّ ميل المماس لمنحنى العلاقة عند كلٍّ من هاتين النقطتين هو:", (r'3x^{2}+xy+y^{2}', 3*x**2+x*y+y**2)),
  [O('-6', -6), O('6', 6), O(r'-\frac{1}{6}', -R(1, 6)), O(r'\frac{1}{6}', R(1, 6))],
  r"عند $y=0$: $3x^2=12 \Rightarrow x=\pm2$" "\n" r"$\dfrac{dy}{dx}=-\dfrac{6x+y}{x+2y}$ ، وعند $(2,\,0)$ و $(-2,\,0)$: $\dfrac{dy}{dx}=-6$",
  truth=slope_at_x_intercepts8),
# [10a] 2023 #11: two perpendicular roads, object moving toward the intersection, a fixed point on the other road (a cyclist and a tower);
# options = sign (approaching, dx/dt < 0) x magnitude (the fixed distance used instead of x)
Q('u3e8q11', U3[5], 'medium',
  r"$l$ و $m$ طريقان مستقيمان متعامدان في النقطة $C$. يقع برج اتصالات على الطريق $m$ ويبعد $6\ \text{km}$ عن نقطة التقاطع $C$. إذا تحرّك درّاج على الطريق $l$ بسرعة $15\ \text{km/h}$ في اتجاه نقطة التقاطع $C$ ، فما معدّل تغيّر المسافة بين الدرّاج والبرج عندما يكون الدرّاج على بُعد $8\ \text{km}$ من نقطة التقاطع؟",
  [O('-12', -12, units='km/h'), O('12', 12, units='km/h'), O('-9', -9, units='km/h'), O('9', 9, units='km/h')],
  r"$D^2=x^2+6^2$ ، وعند $x=8$: $D=10$" "\n" r"$D\dfrac{dD}{dt}=x\dfrac{dx}{dt} \Rightarrow \dfrac{dD}{dt}=\dfrac{8}{10}(-15)=-12\ \text{km/h}$",
  truth=lambda: (lambda x0, h0, rate: x0*rate/sqrt(x0**2+h0**2))(8, 6, -15)),
# [10e] 2025s #12: particle on y = k/(1 + x^2) (WB u3-l5 #6), dx/dt given -> dy/dt; options = sign x the factor 2 of (x^2)' lost
Q('u3e8q12', U3[5], 'medium',
  F(r"يتحرّك جُسيم على منحنى الاقتران: $f(x)=«0»$ . إذا كان معدّل تغيّر الإحداثي $x$ هو $5\ \text{cm/s}$ ، فإنّ معدّل تغيّر الإحداثي $y$ عندما $x=3\ \text{cm}$ هو:", (r'\frac{20}{1+x^{2}}', 20/(1+x**2))),
  [O('-6', -6, units='cm/s'), O('6', 6, units='cm/s'), O('-3', -3, units='cm/s'), O('3', 3, units='cm/s')],
  r"$\dfrac{dy}{dx}=-\dfrac{20(2x)}{(1+x^2)^2}=-\dfrac{120}{100}=-\dfrac65$ عند $x=3$" "\n" r"$\dfrac{dy}{dt}=\dfrac{dy}{dx}\cdot\dfrac{dx}{dt}=-\dfrac65(5)=-6\ \text{cm/s}$",
  truth=Dx(20/(1+x**2)).subs(x, 3)*5),
]

EXAMS_5_8 = [('الاختبار الخامس', E5), ('الاختبار السادس', E6), ('الاختبار السابع', E7), ('الاختبار الثامن', E8)]
