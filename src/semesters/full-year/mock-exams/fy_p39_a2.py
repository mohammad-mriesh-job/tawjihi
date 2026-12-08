"""Full-year mock paper 39, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that papers 1-30 do not
ask (BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
S39Q9 = 12 - 5*cos(t)                           # f39q9: position of the particle (m); a = 5 cos t = 0 at the centre 12
F39Q13 = [(0, 1), (2, 7), (6, 3)]               # f39q13: graph of f; ln e = 1 on the rising piece (slope 3), e on the falling one (slope -1)
X39Q15, Y39Q15 = 2*t, 4/t                       # f39q15: the parametric curve (t > 0); at t = 1 the point (2, 4), slope -2
C39Q16 = sqrt(x) + cbrt(y)                      # f39q16: the left side of the relation (= 5), lattice point (9, 8)
C39Q17 = x**2 + y**2 - 2*x - 2*y                # f39q17: the relation x^2 + y^2 = 2x + 2y (a circle through the origin), point (2, 2)


def tri39(xt, yt, t0):
    """area of the triangle that the tangent to x = xt(t), y = yt(t) at t0 makes with the coordinate axes (f39q15)."""
    m_ = (diff(yt, t)/diff(xt, t)).subs(t, t0)
    x0, y0 = xt.subs(t, t0), yt.subs(t, t0)
    b_ = y0 - m_*x0                              # y-intercept
    return Abs(b_*(-b_/m_))/2


def fig_track39():
    """a runner A on a circular track (centre O, radius 60 m) and a friend B standing 80 m from O outside the track (f39q18, book S1
    p. 147 ex. 23); the angle theta at O between OA and OB, the distance D = AB dashed, an arrow for the runner's direction (theta
    increasing); a generic angle (the moment's value pi/2 is in the stem only)."""
    def draw(fig, ax):
        from matplotlib.patches import Circle, Arc
        ax.set_aspect('equal'); ax.axis('off')
        r_, d_, th = 3.0, 4.0, math.radians(58)
        ax.add_patch(Circle((0, 0), r_, fill=False, color='#d9b48f', lw=10, zorder=1))
        ax.add_patch(Circle((0, 0), r_, fill=False, color='#8a6a4a', lw=0.7, ls=(0, (4, 3)), zorder=2))
        A_ = (r_*math.cos(th), r_*math.sin(th))
        ax.plot([0, A_[0]], [0, A_[1]], color='#333333', lw=1.3, zorder=3)
        ax.plot([0, d_], [0, 0], color='#333333', lw=1.3, zorder=3)
        ax.plot([A_[0], d_], [A_[1], 0], color='#1f5fbf', lw=1.5, ls='--', zorder=3)
        ax.plot(*A_, 'o', color='#d04a1a', ms=7, zorder=5)
        ax.plot(d_, 0, 'o', color='#1f5fbf', ms=7, zorder=5)
        ax.plot(0, 0, 'o', color='#333333', ms=4, zorder=5)
        ax.add_patch(Arc((0, 0), 1.3, 1.3, theta1=0, theta2=58, color='#333333', lw=1, zorder=4))
        ax.text(0.78*math.cos(th/2), 0.78*math.sin(th/2) - 0.1, r'$\theta$', fontsize=12)
        a1, a2, ra = math.radians(66), math.radians(88), r_ + 0.5
        ax.annotate('', (ra*math.cos(a2), ra*math.sin(a2)), (ra*math.cos(a1), ra*math.sin(a1)),
                    arrowprops=dict(arrowstyle='-|>', color='#d04a1a', lw=1.5, connectionstyle='arc3,rad=0.12'))
        ax.text(A_[0] + 0.3, A_[1] + 0.2, r'$A$', fontsize=12, color='#d04a1a')
        ax.text(d_ + 0.2, -0.15, r'$B$', fontsize=12, color='#1f5fbf')
        ax.text(-0.5, -0.45, r'$O$', fontsize=12)
        ax.text(A_[0]/2 - 1.05, A_[1]/2 + 0.1, r'$60\ \mathrm{m}$', fontsize=10)
        ax.text(d_/2 - 0.75, -0.55, r'$80\ \mathrm{m}$', fontsize=10)
        ax.text(3.3, 1.25, r'$D$', fontsize=12, color='#1f5fbf')
        ax.set_xlim(-3.7, 4.8); ax.set_ylim(-3.7, 3.9)
    return draw


A39_2 = [
# ---------------- unit 3
# [bg3.1-2] BOOK gap (not in papers 1-30): a TRIGONOMETRIC position function, the position when the acceleration is zero is the centre c of
# s = c + k cos t (the equilibrium position; papers 1-30 ask s at a = 0 only for a cubic, f16q10, and the first rest of c + k sin t, f11q10); book S1
# p. 89 Ex 6 (2) «تكون قيمة التسارع صفرًا فقط عند موقع الاتزان» and p. 92 ex 31; template 2026r #4 (position of a particle when its acceleration
# is zero, units in the options): the model's particle, no story (a weight on a spring is f5q10's, a pendulum f39q8's), s = 12 - 5 cos t m
# (a = 5 cos t = 0); options = list of positions as 6l2 (s(0) = 7 where v = 0 instead of a = 0, the other rest s(pi) = 17, the coefficient 5 alone)
Q('f39q9', U3[1], 'easy',
  F(r"إذا كان الاقتران: $s(t)=«0»$ ، $t\ge0$ يُمثّل موقع جُسيم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، فإنّ موقع الجُسيم عندما يكون تسارعه صفرًا هو:", (r'12-5\cos t', S39Q9)),
  [O('12', 12, units='m'), O('7', 7, units='m'), O('17', 17, units='m'), O('5', 5, units='m')],
  r"$v(t)=5\sin t$ ، $a(t)=5\cos t$" "\n" r"$a(t)=0 \Rightarrow \cos t=0$ ، فيكون $s=12-5(0)=12\ \text{m}$",
  truth=lambda: S39Q9.subs(t, solve(diff(S39Q9, t, 2), t)[0]), tag='الحركة: السرعة والتسارع'),
# [6a1] 2025 #2: f'(a) of a sin x - b cos x at a negative special angle; here a THIRD-quadrant angle, -2pi/3, where cos and sin are both negative,
# 8 sin x - 6 cos x (published: 6 sin x - 4 cos x at -pi/6, 2 tan x - 4 cos x at pi/3; f15q9: 4 sin x - 2 cos x at -pi/3, a fourth-quadrant angle;
# neither coefficient of f15q9 kept); options = sign of the sin term ((cos x)' taken as sin x, or sin(-2pi/3) taken positive) x the values of cos
# and sin swapped, as f15q9
Q('f39q10', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(-\frac{2\pi}{3}\right)$ هي:", (r'8\sin x-6\cos x', 8*sin(x)-6*cos(x))),
  [O(r'-4-3\sqrt{3}', -4-3*sqrt(3)), O(r'3\sqrt{3}-4', 3*sqrt(3)-4), O(r'-3-4\sqrt{3}', -3-4*sqrt(3)), O(r'3-4\sqrt{3}', 3-4*sqrt(3))],
  r"$f'(x)=8\cos x+6\sin x$" "\n"
  r"$f'\left(-\frac{2\pi}{3}\right)=8\left(-\frac12\right)+6\left(-\frac{\sqrt3}{2}\right)=-4-3\sqrt3$",
  truth=Dx(8*sin(x)-6*cos(x)).subs(x, -2*pi/3), tag='مشتقات الاقترانات المثلثية'),
# [7b1] 2023 #5: f'''(x) when f'(x) is a rational expression to split first; new form: a LINEAR over LINEAR quotient, split by writing the numerator
# through the denominator, (2x + 5)/(x + 2) = 2 + 1/(x + 2), so the powers are of (x + 2) (published: 3(x^3 - 2)/x^3, (x^2 - 4)/x^2; f10q12:
# (x^3 + 6)/x^2; f17q12: (x^2 + 6)/(2x); f24q11: (x - 2)^2/x, all split term by term over a power of x); options = sign x one derivative too many
# (f^(4) = -6/(x + 2)^4), as the model
Q('f39q11', U3[2], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، $x\ne-2$ ، فإنّ $f'''(x)$ هي:", (r'\frac{2x+5}{x+2}', (2*x+5)/(x+2))),
  [O(r'\frac{2}{(x+2)^{3}}', 2/(x+2)**3), O(r'-\frac{2}{(x+2)^{3}}', -2/(x+2)**3), O(r'-\frac{6}{(x+2)^{4}}', -6/(x+2)**4),
   O(r'\frac{6}{(x+2)^{4}}', 6/(x+2)**4)],
  r"$f'(x)=\dfrac{2(x+2)+1}{x+2}=2+(x+2)^{-1}$ ، $f''(x)=-(x+2)^{-2}$" "\n" r"$f'''(x)=2(x+2)^{-3}=\dfrac{2}{(x+2)^{3}}$",
  truth=diff((2*x+5)/(x+2), x, 2), tag='المشتقات العليا'),
# [l2d] E (expected; WB u3-l2 #11), template 2026 #17 (y-intercept of a tangent): the quotient with SIN in the denominator, (3 - 2 cos x)/sin x at
# (pi/2, 3), where sin = 1 and cos = 0 (published: (1 + 2 sin x)/cos x at (pi, -1); f12q11: (2 - sin x)/cos x at (pi, -2), both over cos x at pi);
# slope 2, tangent y = 2x + 3 - pi; options = sign of the slope (the quotient rule's numerator reversed) x the coefficient 2 of (2 cos x)' kept or lost
Q('f39q12', U3[2], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى الاقتران: $f(x)=«0»$ عند النقطة $\left(\frac{\pi}{2},\,3\right)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:",
    (r'\frac{3-2\cos x}{\sin x}', (3-2*cos(x))/sin(x))),
  [O(r'3-\pi', 3-pi), O(r'3+\pi', 3+pi), O(r'3-\frac{\pi}{2}', 3-pi/2), O(r'3+\frac{\pi}{2}', 3+pi/2)],
  r"$f'(x)=\dfrac{2\sin x\cdot\sin x-(3-2\cos x)\cos x}{\sin^2x}$ ، و $f'\left(\frac{\pi}{2}\right)=\dfrac{2(1)(1)-3(0)}{1}=2$" "\n"
  r"$l$: $y-3=2\left(x-\frac{\pi}{2}\right)$ ، وعند $x=0$: $y=3-\pi$",
  truth=lambda: (lambda f_: f_.subs(x, pi/2) - pi/2*Dx(f_).subs(x, pi/2))((3-2*cos(x))/sin(x)), tag='معادلة المماس ومقاطعه'),
# [8k3] E (expected: chain rule from one graph), template 2026 #14: h = f(ln x), a LOGARITHM inside f, h'(e) = f'(ln e)/e = f'(1)/e (published: sqrt(f(x)),
# f(2x), f(x^2); f1q14: sqrt(f(x)); f14q14: f(2x); f23q15: e^(f(x)); in papers 21-30: ln f(x) outside, f(sqrt x) from a formula); f'(1) = 3 on the
# rising piece, e = 2.7... lies on the falling piece of slope -1; options = the chain factor 1/x = 1/e kept or lost x f' read at ln e = 1 or at e
Q('f39q13', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$. إذا كان: $h(x)=f(\ln x)$ ، فإنّ $h'(e)$ هي:",
  [O(r'\frac{3}{e}', 3/E), O('3', 3), O(r'-\frac{1}{e}', -1/E), O('-1', -1)],
  r"$h'(x)=f'(\ln x)\cdot\dfrac1x$ ، إذن $h'(e)=f'(\ln e)\cdot\dfrac1e=f'(1)\cdot\dfrac1e$" "\n"
  r"$x=1$ على القطعة من $(0,1)$ إلى $(2,7)$ وميلها $\dfrac{7-1}{2-0}=3$ ، فـ $h'(e)=\dfrac{3}{e}$",
  truth=lambda: (lambda fv, fs: fs(1)/E)(*pw(F39Q13)),
  figure=figure('f39q13', fig_one(F39Q13, (0, 6), (0, 7), (4.3, 5.6)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [bg3.3-2] BOOK gap (not in papers 1-30): higher derivatives of a chain-rule trigonometric function, (cos kx)''' = k^3 times a member of the 4-cycle
# (the cycle is asked only with k = 1, f20q12, f24q12; the factor k^n only for exponentials, 7h); book S1 p. 121 ex. 27-29 (f''' of sin pi x,
# f^(5) of cos(2x + 1)); template 2024 #5 (a higher derivative at a point): f'''(pi/6) of cos 2x = 8 sin(pi/3) = 4 sqrt3; options = the chain
# factor raised to the third power or kept once (2 sin 2x -> sqrt3) x the sign of the member of the cycle
Q('f39q14', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'''\left(\frac{\pi}{6}\right)$ هي:", (r'\cos 2x', cos(2*x))),
  [O(r'4\sqrt{3}', 4*sqrt(3)), O(r'-4\sqrt{3}', -4*sqrt(3)), O(r'\sqrt{3}', sqrt(3)), O(r'-\sqrt{3}', -sqrt(3))],
  r"$f'(x)=-2\sin 2x$ ، $f''(x)=-4\cos 2x$ ، $f'''(x)=8\sin 2x$" "\n"
  r"$f'''\left(\frac{\pi}{6}\right)=8\sin\frac{\pi}{3}=8\times\frac{\sqrt3}{2}=4\sqrt3$",
  truth=diff(cos(2*x), x, 3).subs(x, pi/6), tag='المشتقات العليا: النمط الدوري'),
# [bg3.3-8] BOOK gap (not in papers 1-30): the AREA of the triangle formed by a tangent and the coordinate axes (papers 1-30 ask one intercept of a
# tangent or a normal, l3c, 9c, f22q10, never the triangle); book S1 p. 122 ex. 47 (the normal to x = t^2, y = 2t); template 2026 #17 (the
# intercept of a tangent at a point) with a parametric curve as f3q14: x = 2t, y = 4/t at t = 1, the point (2, 4), slope -2, tangent y = -2x + 8,
# intercepts 4 and 8; options = the tangent's triangle or the normal's (y = x/2 + 3: intercepts -6 and 3, area 9) x the 1/2 kept or dropped
Q('f39q15', U3[3], 'medium',
  F(r"مساحة المثلث المحصور بين المحورين الإحداثيين والمماس لمنحنى المعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، $t>0$ عندما $t=1$ هي:",
    (r'2t', X39Q15), (r'\frac{4}{t}', Y39Q15)),
  [O('16', 16), O('32', 32), O('9', 9), O('18', 18)],
  r"$\dfrac{dy}{dx}=\dfrac{-4/t^{2}}{2}=-\dfrac{2}{t^{2}}$ ، وعند $t=1$: النقطة $(2,\,4)$ والميل $-2$" "\n"
  r"المماس: $y-4=-2(x-2) \Rightarrow y=-2x+8$ ، ومقطعاه: $8$ و $4$" "\n" r"المساحة: $A=\dfrac12\times4\times8=16$",
  truth=lambda: tri39(X39Q15, Y39Q15, 1), tag='المثلث بين مماس منحنى وسيطي والمحورين'),
# [9c] 2026 #17: the y-intercept of the tangent to a radical relation at a lattice point; earlier uses: f3q17, f7q16, f8q16, f14q17, f26q17;
# here MIXED roots, a square root of x and a CUBE root of y, sqrt x + cbrt y = 5 at (9, 8) (published and used: sqrt x + sqrt y = 6, 7, 4;
# sqrt x - sqrt y = 1; cube roots of squares; x sqrt y = 12; x^2 + xy = 15; 1/x + 1/y; x^3 + y^3); slope -3 cbrt(y^2)/(2 sqrt x) = -2, tangent
# y = -2x + 26; options = values from slips as the model (the x-intercept 13, -m x1 without y1 = 18, the slope's sign 8 - 18 = -10)
Q('f39q16', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=5$ عند النقطة $(9,\,8)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'\sqrt{x}+\sqrt[3]{y}', C39Q16)),
  [O('26', 26), O('13', 13), O('18', 18), O('-10', -10)],
  r"$\dfrac{1}{2\sqrt x}+\dfrac{1}{3\sqrt[3]{y^{2}}}\cdot\dfrac{dy}{dx}=0$ ، وعند $(9,\,8)$: $\dfrac16+\dfrac{1}{12}\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-2$" "\n"
  r"$l$: $y-8=-2(x-9)$ ، وعند $x=0$: $y=8+18=26$",
  truth=lambda: 8 - 9*imp(C39Q16 - 5, (9, 8)), tag='مماس منحنى علاقة ضمنية'),
# [l4i] E (expected; WB u3-l4 #12), template 2026 #16: d2y/dx2 of a circle written with LINEAR terms, x^2 + y^2 = 2x + 2y at (2, 2) (a circle through the
# origin, centre (1, 1); published and used: the circles x^2 + y^2 = 10, 5, the ellipses x^2 + 4y^2 = 8, 2x^2 + y^2 = 3, the hyperbola x^2 - y^2 = 3,
# the parabola y^2 = 4x, all with no first-degree term); y' = (1 - x)/(y - 1) = -1, then 1 + (y')^2 + y y'' = y''; options = list as f10q17
# (the term (y')^2 dropped -> -1, its sign -> 0, the overall sign -> 2)
Q('f39q17', U3[4], 'hard',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عند النقطة $(2,\,2)$ تساوي:", (r'x^{2}+y^{2}', x**2+y**2), (r'2x+2y', 2*x+2*y)),
  [O('-2', -2), O('-1', -1), O('0', 0), O('2', 2)],
  r"$2x+2y\,y'=2+2y'$ ، أي $x+y\,y'=1+y'$ ، وعند $(2,\,2)$: $2+2y'=1+y' \Rightarrow y'=-1$" "\n"
  r"باشتقاق $x+y\,y'=1+y'$ مرة أخرى: $1+(y')^2+y\,y''=y''$ ، أي $1+1+2y''=y'' \Rightarrow y''=-2$",
  truth=imp(C39Q17, (2, 2), order=2), tag='المشتقة الثانية بالاشتقاق الضمني'),
# [bg3.5-11] BOOK gap (not in papers 1-30): a runner on a CIRCULAR track and a friend outside it, the law of cosines with d theta/dt = v/r (the
# speed along the circle turned into an angular rate); book S1 p. 147 ex. 23 (r = 100 m, 7 m/s, friend 200 m from the centre); template 2023 #11
# (the rate of a distance between two objects, units in the options), applied figure as 2026 #18: r = 60 m, 5 m/s (d theta/dt = 1/12 rad/s), friend
# 80 m from the centre, theta = pi/2 (D = 100 m), dD/dt = 60(80)(1/12)/100 = 4 m/s; options = d theta/dt = v/r or the speed 5 itself (240) x the 2 of
# the law of cosines kept or dropped (2, 120)
Q('f39q18', U3[5], 'hard',
  r"يركض عدّاء بسرعة ثابتة مقدارها $5\ \text{m/s}$ على مضمار دائري مركزه $O$ وطول نصف قطره $60\ \text{m}$ ، ويقف صديقه عند النقطة $B$ على بُعد $80\ \text{m}$ من المركز $O$ كما في الشكل الآتي. إذا كانت $A$ موقع العدّاء، و $\theta$ الزاوية بين $OA$ و $OB$ وهي تتزايد، فإنّ معدّل تغيّر المسافة $D$ بين العدّاء وصديقه لحظة كانت $\theta=\frac{\pi}{2}$ هو:",
  [O('4', 4, units='m/s'), O('2', 2, units='m/s'), O('240', 240, units='m/s'), O('120', 120, units='m/s')],
  r"$D^2=60^2+80^2-2(60)(80)\cos\theta$ ، و $\dfrac{d\theta}{dt}=\dfrac{v}{r}=\dfrac{5}{60}=\dfrac{1}{12}\ \text{rad/s}$ ، وعند $\theta=\frac{\pi}{2}$: $D=100$" "\n"
  r"$2D\dfrac{dD}{dt}=2(60)(80)\sin\theta\,\dfrac{d\theta}{dt} \Rightarrow 200\dfrac{dD}{dt}=9600(1)\left(\dfrac{1}{12}\right)=800 \Rightarrow \dfrac{dD}{dt}=4\ \text{m/s}$",
  truth=lambda: (lambda r_, d_, v_, th: r_*d_*sin(th)*(v_/r_)/sqrt(r_**2 + d_**2 - 2*r_*d_*cos(th)))(60, 80, 5, pi/2),
  figure=figure('f39q18', fig_track39(), 3.3, 3.0), tag='معدلات مرتبطة: الحركة الدائرية'),
]
