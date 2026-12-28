"""Full-year mock paper 42, items 9-18 (unit 3); imported by mock_fy.py. Papers 41 and 42 ask only ideas that no item of the site asked
before them. The comment above each item starts with its [code]: GAP book = the 2008 student book (S1, with the page), GAP ministry = a past
ministry paper (2017-2026, essays included; m + number = a scanned 2017-2020 paper). Numbers and functions are never those of the source."""
import math
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
S42_9 = t**3 + 4                                     # f42q9: position
F42_12, H42_12 = x**3 - 4*x, x**2 + x                # f42q12: f and h
Y42_13 = sin(2*log(x))                               # f42q13
s42_ = symbols('s_', positive=True)                  # f42q15: the position as a variable
hx42 = symbols('h_')                                 # f42q11: stands for h(x)


def tangents42(c2, x0):
    """area of the triangle of the point (x0, 0) and the two contact points of its tangents to x^2 + y^2 = c2 (f42q14)"""
    X_, Y_ = symbols('X_ Y_', real=True)
    pts = solve([X_**2 + Y_**2 - c2, X_*(X_ - x0) + Y_**2], [X_, Y_], dict=True)       # (-X/Y) = (Y - 0)/(X - x0)
    assert len(pts) == 2
    (xa, ya), (xb, yb) = [(p_[X_], p_[Y_]) for p_ in pts]
    return simplify(Abs((xa - x0)*yb - (xb - x0)*ya)/2)


def ring42(R0, vR, r0, vr, ratio):
    """rate of the ring's area when (area of the large circle) = ratio x (area of the small one) (f42q18)"""
    Rt, rt = R0 + vR*t, r0 + vr*t
    ts = [q_ for q_ in solve(Rt**2 - ratio*rt**2, t) if q_ > 0]
    assert len(ts) == 1
    return diff(pi*(Rt**2 - rt**2), t).subs(t, ts[0])


def fig_kite42():
    """f42q17: a child holds the string of a kite that flies at a constant height; theta is the angle between the string and the horizontal"""
    def draw(fig, ax):
        from matplotlib.patches import Polygon, Arc, Circle
        ax.set_aspect('equal'); ax.axis('off')
        hx, hy, kx, ky = 0.35, 0.95, 5.2, 4.2
        ax.plot([-1.0, 6.6], [0, 0], color='#6b8e23', lw=2.4)
        ax.add_patch(Circle((0, 1.25), 0.2, fc='#f2c9a1', ec='#333333', lw=1))
        ax.plot([0, 0], [1.05, 0.45], color='#333333', lw=1.8); ax.plot([0, -0.17], [0.45, 0], color='#333333', lw=1.8); ax.plot([0, 0.17], [0.45, 0], color='#333333', lw=1.8)
        ax.plot([0, hx], [0.85, hy], color='#333333', lw=1.8)
        ax.plot([hx, kx], [hy, ky], color='#1f5fbf', lw=1.3)
        ax.plot([hx, 6.3], [hy, hy], color='#777777', lw=1, ls='--')
        ax.add_patch(Polygon([(kx - 0.3, ky - 0.3), (kx + 0.1, ky + 0.42), (kx + 0.62, ky + 0.35), (kx + 0.35, ky - 0.15)], closed=True, fc='#d04a1a', ec='#8a2f0c'))
        ph = math.degrees(math.atan2(ky - hy, kx - hx))
        ax.add_patch(Arc((hx, hy), 2.0, 2.0, theta1=0, theta2=ph, color='#333333', lw=1.1))
        ax.text(hx + 1.15, hy + 0.2, r'$\theta$', fontsize=13)
        ax.annotate('', (kx, 0.03), (kx, ky - 0.25), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(kx + 0.15, 2.35, r'$31.5\ \mathrm{m}$', fontsize=10)
        ax.annotate('', (-0.55, 0.0), (-0.55, hy), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(-0.68, 0.45, r'$1.5\ \mathrm{m}$', fontsize=10, ha='right', va='center')
        ax.annotate('', (kx + 1.75, ky + 0.1), (kx + 0.75, ky + 0.1), arrowprops=dict(arrowstyle='-|>', color='#d04a1a', lw=1.4))
        ax.set_xlim(-2.2, 7.3); ax.set_ylim(-0.35, 5.0)
    return draw


A42_2 = [
# ---------------- unit 3
# [gap p13] GAP ministry: the TIME at which the acceleration is a multiple of the velocity: an equation between the two derivatives; m3664 Q5b2 (s = 20t - 5t^2,
# a = 2v), 2021 #30, 2023o #23. Site before: no item compares a with v. Options = the factor on the wrong side, forgotten, the answer turned over
Q('f42q9', U3[1], 'easy',
  F(r"يُمثّل الاقتران: $s(t)=«0»\ ,\ t>0$ موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. الزمن الذي يكون عنده تسارع الجسم مساويًا $3$ أمثال سرعته المتجهة هو:", (r't^{3}+4', S42_9)),
  [O(r'\frac{2}{3}', R(2, 3), units='s'), O('6', 6, units='s'), O('2', 2, units='s'), O(r'\frac{3}{2}', R(3, 2), units='s')],
  r"$v(t)=3t^2$ ، $a(t)=6t$" "\n"
  r"$6t=3(3t^2) \Rightarrow 9t^2-6t=0 \Rightarrow 3t(3t-2)=0$ ، و $t>0$ ، إذن $t=\frac23\ \text{s}$",
  truth=lambda: [q_ for q_ in solve(diff(S42_9, t, 2) - 3*diff(S42_9, t), t) if q_ > 0][0], tag='الحركة: التسارع من مضاعفات السرعة'),
# [gap p6] GAP ministry: x^n with n unknown and the THIRD derivative given as c times a power: first n from the power, then c; 2021 #22, 2022 #14.
# Site before: third derivatives of known functions only. Options = n read one less, one derivative missing, one too many
Q('f42q10', U3[2], 'medium',
  r"إذا كان: $f(x)=x^{n}$ ، حيث $n$ عدد صحيح موجب، وكان: $f'''(x)=c\,x^{2}$ ، حيث $c$ ثابت لا يساوي صفرًا، فإنّ قيمة $c$ هي:",
  [O('60', 60), O('24', 24), O('20', 20), O('120', 120)],
  r"$f'''(x)=n(n-1)(n-2)x^{n-3}$ ، وبمقارنة القوتين: $n-3=2 \Rightarrow n=5$" "\n"
  r"$c=5\times4\times3=60$",
  truth=lambda: diff(x**5, x, 3)/x**2, tag='المشتقات العليا: إيجاد ثابت من مشتقة ثالثة'),
# [gap m1413] GAP ministry: f(h(x)) = x and f' given through f itself: differentiate, then replace f(h(x)) by x (m1413 Q2b: f' = 1 + f^2). Site before: no
# hit. Options = reciprocal x f(h(x)) replaced by h(x)
Q('f42q11', U3[3], 'hard',
  r"إذا كان الاقترانان $f$ و $h$ قابلين للاشتقاق، وكان: $f\big(h(x)\big)=x$ ، و $f'(x)=4+\big(f(x)\big)^{2}$ ، فإنّ $h'(x)$ هي:",
  [T(r'$\frac{1}{4+x^{2}}$', 1/(4+x**2)), T(r'$4+x^{2}$', 4+x**2), T(r'$\frac{1}{4+(h(x))^{2}}$', 1/(4+hx42**2)), T(r'$4+(h(x))^{2}$', 4+hx42**2)],
  r"باشتقاق الطرفين: $f'\big(h(x)\big)\cdot h'(x)=1$ ، و $f'\big(h(x)\big)=4+\Big(f\big(h(x)\big)\Big)^2=4+x^2$" "\n"
  r"$h'(x)=\dfrac{1}{4+x^2}$",
  truth=lambda: (lambda f_, h_: simplify(Dx(h_)) if simplify(f_.subs(x, h_) - x) == 0 and simplify(Dx(f_) - 4 - f_**2) == 0 else None)(2*tan(2*x), atan(x/2)/2),
  tag='قاعدة السلسلة: تركيب يساوي المتغير'),
# [gap p2] GAP ministry: f' as the OUTER function, so f'' is needed; 2020 #17, 2022s #18. Site before: f, never f', outside. Options = f'(h) for f''(h) x the
# chain factor h' forgotten
Q('f42q12', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ h(x)=«1»$ ، فإنّ $(f'\circ h)'(1)$ تساوي:", (r'x^{3}-4x', F42_12), (r'x^{2}+x', H42_12)),
  [O('36', 36), O('24', 24), O('12', 12), O('8', 8)],
  r"$(f'\circ h)'(x)=f''\big(h(x)\big)\cdot h'(x)$ ، و $f''(x)=6x$ ، $h'(x)=2x+1$" "\n"
  r"$h(1)=2$ ، $h'(1)=3$ ، إذن $f''(2)\times3=12\times3=36$",
  truth=lambda: Dx(Dx(F42_12).subs(x, H42_12)).subs(x, 1), tag='قاعدة السلسلة: المشتقة اقترانًا خارجيًّا'),
# [gap ES-3.2-a] GAP ministry: a trigonometric function of ln x differentiated twice; the combination is a multiple of y itself; 2026r Q2a, 2025s Q2a,
# 2025 supplementary Q2a. Site before: numbers or answers in x (f32q11, f25q12). Options = sign x the chain factor 2 used once
Q('f42q13', U3[3], 'hard',
  F(r"إذا كان: $y=«0»\ ,\ x>0$ ، فإنّ المقدار: $x^{2}\dfrac{d^{2}y}{dx^{2}}+x\dfrac{dy}{dx}$ يساوي:", (r'\sin(2\ln x)', Y42_13)),
  [T(r'$-4y$', -4*Y42_13), T(r'$4y$', 4*Y42_13), T(r'$-2y$', -2*Y42_13), T(r'$2y$', 2*Y42_13)],
  r"$\dfrac{dy}{dx}=\cos(2\ln x)\cdot\dfrac2x \Rightarrow x\dfrac{dy}{dx}=2\cos(2\ln x)$" "\n"
  r"باشتقاق الطرفين: $x\dfrac{d^2y}{dx^2}+\dfrac{dy}{dx}=-2\sin(2\ln x)\cdot\dfrac2x$ ، وبالضرب في $x$: $x^2\dfrac{d^2y}{dx^2}+x\dfrac{dy}{dx}=-4y$",
  truth=lambda: simplify(x**2*diff(Y42_13, x, 2) + x*Dx(Y42_13)), tag='المشتقة الثانية لاقتران مثلثي في اللوغاريتم'),
# [gap ES-3.4-b] GAP ministry: tangents from a point OUTSIDE the curve: the contact points come from slope of the tangent = slope of the join; essay
# 2024s Q3a, m1413 Q3b, 2022 #18, 2022s #20. Site before: the slope always known. Options = the half x OC taken as the height
Q('f42q14', U3[4], 'hard',
  r"رُسم من النقطة $C(10,\,0)$ مماسّان لمنحنى العلاقة: $x^{2}+y^{2}=20$ ، فمسّاه عند النقطتين $A$ و $B$. مساحة المثلث $ABC$ بالوحدات المربّعة هي:",
  [O('32', 32), O('64', 64), O('40', 40), O('80', 80)],
  r"ميل المماس عند $(x,\,y)$: $-\dfrac xy=\dfrac{y-0}{x-10} \Rightarrow x^2+y^2=10x \Rightarrow 20=10x \Rightarrow x=2\ ,\ y=\pm4$" "\n"
  r"القاعدة $AB=8$ ، والارتفاع $10-2=8$ ، والمساحة $\frac12\times8\times8=32$",
  truth=lambda: tangents42(20, 10), tag='مماسان من نقطة خارج المنحنى'),
# [gap p5] GAP ministry: the velocity is given as a function of the POSITION, so the acceleration needs the chain through s; m4233 Q5c3 (v = k sqrt(s)), m5989
# #24, 2022 #17 (y' = a sqrt(y)). Site before: v always in t. Options = the 1/2 of the root lost x the derivative taken with respect to s
Q('f42q15', U3[4], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم بسرعة متجهة تُعطى بالعلاقة: $v=«0»$ ، حيث $s$ موقعه بالأمتار، و $v$ سرعته المتجهة بالمتر لكل ثانية. تسارع الجُسيم بوحدة $\text{m/s}^2$ هو:", (r'\sqrt{6s+1}', sqrt(6*symbols('s')+1))),
  [T(r'$3$', Integer(3)), T(r'$6$', Integer(6)), T(r'$\frac{3}{\sqrt{6s+1}}$', 3/sqrt(6*s42_+1)), T(r'$\frac{6}{\sqrt{6s+1}}$', 6/sqrt(6*s42_+1))],
  r"$a=\dfrac{dv}{dt}=\dfrac{dv}{ds}\cdot\dfrac{ds}{dt}=\dfrac{6}{2\sqrt{6s+1}}\cdot v$" "\n"
  r"و $v=\sqrt{6s+1}$ ، إذن $a=\dfrac{3}{\sqrt{6s+1}}\cdot\sqrt{6s+1}=3$",
  truth=lambda: simplify(diff(sqrt(6*s42_+1), s42_)*sqrt(6*s42_+1)), tag='الحركة: السرعة بدلالة الموقع'),
# [gap ES-3.4-a] GAP ministry: dy/dx of an implicit trigonometric relation written in x ALONE: sec^2 y = 1 + tan^2 y, and tan y from the relation; essay
# 2025s Q3a. Site before: answers in x and y, or numbers. Options = (1 + 9 tan^2 x) cos^2 x written 1 + 9 sin^2 x x the 3 of the right side lost
Q('f42q16', U3[4], 'hard',
  r"إذا كانت: $\tan y=3\tan x$ ، فإنّ $\dfrac{dy}{dx}$ بدلالة $x$ هي:",
  [O(r'\frac{3}{1+8\sin^{2}x}', 3/(1+8*sin(x)**2)), O(r'\frac{3}{1+9\sin^{2}x}', 3/(1+9*sin(x)**2)), O(r'\frac{1}{1+8\sin^{2}x}', 1/(1+8*sin(x)**2)), O(r'\frac{1}{1+9\sin^{2}x}', 1/(1+9*sin(x)**2))],
  r"$\sec^2y\cdot\dfrac{dy}{dx}=3\sec^2x$ ، و $\sec^2y=1+\tan^2y=1+9\tan^2x$" "\n"
  r"$\dfrac{dy}{dx}=\dfrac{3\sec^2x}{1+9\tan^2x}=\dfrac{3}{\cos^2x+9\sin^2x}=\dfrac{3}{1+8\sin^2x}$",
  truth=lambda: simplify(Dx(atan(3*tan(x)))), tag='الاشتقاق الضمني: المشتقة بدلالة x وحده'),
# ---------------- related rates
# [gap b3.5-1] GAP book: an object moves HORIZONTALLY at a constant height and its elevation angle DEcreases; the hand's height is subtracted and the string is
# the hypotenuse; S1 p. 141 check after example 3. Site before: the angle from the vertical (f40q17) or vertical rises. Options = sign x the leg 40 for the height 30
Q('f42q17', U3[5], 'hard',
  r"يُبيّن الشكل الآتي طفلًا يمسك خيط طائرة ورقية تحلّق على ارتفاع ثابت $31.5\ \text{m}$ فوق سطح الأرض، وتتحرّك أفقيًّا مبتعدةً عنه بسرعة $4\ \text{m/s}$ ، وارتفاع يد الطفل عن الأرض $1.5\ \text{m}$. إذا كانت $\theta$ الزاوية بين الخيط والمستوى الأفقي، فإنّ معدّل تغيّر $\theta$ عندما يكون طول الخيط $50\ \text{m}$ هو:",
  [D('-0.048', 'rad/s'), D('0.048', 'rad/s'), D('-0.064', 'rad/s'), D('0.064', 'rad/s')],
  r"ارتفاع الطائرة عن اليد $30\ \text{m}$: $\tan\theta=\dfrac{30}{x}$ ، وعندما يكون طول الخيط $50$: $x=40$ و $\cos\theta=\frac{40}{50}$" "\n"
  r"$\sec^2\theta\cdot\dfrac{d\theta}{dt}=-\dfrac{30}{x^2}\cdot\dfrac{dx}{dt} \Rightarrow \dfrac{d\theta}{dt}=-\dfrac{30}{1600}\times4\times\left(\dfrac45\right)^2=-0.048\ \text{rad/s}$",
  truth=lambda: (Dx(atan(30/x))*4).subs(x, sqrt(50**2-30**2)), figure=figure('f42q17', fig_kite42(), 4.4, 2.9), tag='معدلات مرتبطة: زاوية الارتفاع لجسم يتحرك أفقيًّا'),
# [gap m4231-5a] GAP ministry: the area of the RING between two growing circles; the instant is found from the ratio of the two areas (m4231 Q5a, m4233 Q5a).
# Site before: one circle only. Options = the two rates added, the starting radii used, the 2 of (r^2)' lost
Q('f42q18', U3[5], 'hard',
  r"دائرتان متّحدتا المركز، طول نصف قطر الكبرى $26\ \text{cm}$ وطول نصف قطر الصغرى $4\ \text{cm}$. إذا أخذ نصفا قطريهما يتزايدان بمعدّل $2\ \text{cm/s}$ و $3\ \text{cm/s}$ على الترتيب، فإنّ معدّل تغيّر مساحة المنطقة المحصورة بين الدائرتين عندما تصبح مساحة الكبرى $9$ أمثال مساحة الصغرى هو:",
  [O(r'60\pi', 60*pi, units='cm^2/s'), O(r'180\pi', 180*pi, units='cm^2/s'), O(r'80\pi', 80*pi, units='cm^2/s'), O(r'30\pi', 30*pi, units='cm^2/s')],
  r"$R=26+2t$ ، $r=4+3t$ ، و $\pi R^2=9\pi r^2 \Rightarrow R=3r \Rightarrow 26+2t=12+9t \Rightarrow t=2$: $R=30\ ,\ r=10$" "\n"
  r"$A=\pi(R^2-r^2) \Rightarrow \dfrac{dA}{dt}=2\pi\left(R\dfrac{dR}{dt}-r\dfrac{dr}{dt}\right)=2\pi(60-30)=60\pi\ \text{cm}^2/\text{s}$",
  truth=lambda: ring42(26, 2, 4, 3, 9), tag='معدلات مرتبطة: المساحة بين دائرتين'),
]
