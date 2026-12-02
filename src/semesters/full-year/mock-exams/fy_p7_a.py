"""Full-year mock paper 7, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F7Q13 = [(0, 2), (2, 6), (6, 2)]                 # f7q13: graph of f; x = 4 lies on the falling piece of slope -1
G7Q13 = [(0, 5), (3, 2), (6, 5)]                 # f7q13: graph of g; x = 4 lies on the rising piece of slope 1, g(4) = 3
C7_25 = 4 - 2j                                   # f7q25: centre of the closed disc (it touches the real axis)
R7_25 = disk(C7_25, 2)
PR7_25 = [('arc', C7_25, 2, False, (0.0, 2*math.pi))]


def fig_drone7():
    """f7q9: a drone P above the centre O of a hemispherical dome of radius r; PT touches the dome at T, theta = angle OPT at P,
    h = height of P above the top of the dome (drawn at a general angle, not at pi/6)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc
        ax.set_aspect('equal'); ax.axis('off')
        r_, th_ = 2.0, 0.55
        OP = r_/math.sin(th_)
        ts = np.linspace(0, math.pi, 200)
        ax.fill_between(r_*np.cos(ts), 0, r_*np.sin(ts), color='#dfe9f5', lw=0)
        ax.plot(r_*np.cos(ts), r_*np.sin(ts), color='#333333', lw=1.6)
        ax.plot([-2.9, 2.9], [0, 0], color='#333333', lw=1.4)
        T = (r_*math.cos(th_), r_*math.sin(th_))
        P = (0.0, OP)
        ax.plot([0, 0], [0, OP], color='#333333', lw=1, ls='--')
        ax.plot([0, T[0]], [0, T[1]], color='#333333', lw=1)
        ax.plot([P[0], T[0]], [P[1], T[1]], color='#1f5fbf', lw=1.5)
        u_ = np.array([-T[0], -T[1]])/r_
        v_ = np.array([P[0] - T[0], P[1] - T[1]]); v_ = v_/np.linalg.norm(v_)
        q_ = 0.2
        ax.plot([T[0] + q_*u_[0], T[0] + q_*u_[0] + q_*v_[0], T[0] + q_*v_[0]],
                [T[1] + q_*u_[1], T[1] + q_*u_[1] + q_*v_[1], T[1] + q_*v_[1]], color='#333333', lw=0.9)
        ang = math.degrees(math.atan2(T[1] - P[1], T[0] - P[0]))
        ax.add_patch(Arc(P, 1.1, 1.1, theta1=-90, theta2=ang, color='#d04a1a', lw=1.2))
        ax.text(P[0] + 0.14, P[1] - 0.95, r'$\theta$', fontsize=11, color='#d04a1a')
        ax.plot([P[0] - 0.38, P[0] + 0.38], [P[1] + 0.13, P[1] + 0.13], color='#333333', lw=2.2)
        ax.plot([P[0] - 0.38, P[0] - 0.38], [P[1] + 0.13, P[1] + 0.24], color='#333333', lw=1.2)
        ax.plot([P[0] + 0.38, P[0] + 0.38], [P[1] + 0.13, P[1] + 0.24], color='#333333', lw=1.2)
        ax.plot(*P, 'o', color='#333333', ms=5)
        ax.text(P[0] + 0.5, P[1] + 0.02, r'$P$', fontsize=11)
        ax.text(T[0] + 0.12, T[1] + 0.06, r'$T$', fontsize=11)
        ax.plot(0, 0, 'o', color='#333333', ms=3); ax.text(0.08, -0.42, r'$O$', fontsize=11)
        ax.annotate('', (-0.32, r_), (-0.32, OP), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(-0.46, (r_ + OP)/2 - 0.1, r'$h$', fontsize=12, color='#1f5fbf', ha='right')
        ax.text(T[0]/2 + 0.12, T[1]/2 - 0.32, r'$r$', fontsize=11)
        ax.set_xlim(-3.0, 3.0); ax.set_ylim(-0.6, OP + 0.55)
    return draw


def fig_lift7():
    """f7q18: a scissor lift: two crossed arms of equal length, A fixed and B sliding on the ground, the platform at height h; x = AB."""
    def draw(fig, ax):
        from matplotlib.patches import Rectangle, Circle, Polygon
        ax.set_aspect('equal'); ax.axis('off')
        xw, hh = 1.5, 2.0
        ax.plot([-0.8, xw + 1.0], [0, 0], color='#333333', lw=1.4)
        ax.add_patch(Rectangle((-0.35, hh), xw + 0.7, 0.16, color='#7a7a7a'))
        ax.plot([0, xw], [0, hh], color='#d04a1a', lw=3, solid_capstyle='round')
        ax.plot([xw, 0], [0, hh], color='#d04a1a', lw=3, solid_capstyle='round')
        ax.plot(xw/2, hh/2, 'o', color='#333333', ms=4)
        ax.add_patch(Polygon([(0, 0), (-0.14, -0.2), (0.14, -0.2)], closed=True, color='#333333'))
        ax.add_patch(Circle((xw, -0.1), 0.1, color='#333333'))
        ax.text(-0.3, -0.5, r'$A$', fontsize=11); ax.text(xw + 0.08, -0.5, r'$B$', fontsize=11)
        ax.annotate('', (0, -0.78), (xw, -0.78), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(xw/2, -1.1, r'$x$', fontsize=12, color='#1f5fbf', ha='center')
        ax.plot([xw, xw], [0, hh], color='#888888', lw=0.8, ls=':')
        ax.annotate('', (xw + 0.55, 0), (xw + 0.55, hh), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(xw + 0.68, hh/2 - 0.1, r'$h$', fontsize=12, color='#1f5fbf')
        ax.text(-0.62, 0.62, r'$2.5\ \mathrm{m}$', fontsize=9, rotation=53, color='#d04a1a')
        ax.set_xlim(-0.95, xw + 1.15); ax.set_ylim(-1.3, hh + 0.45)
    return draw


A7 = [
# ---------------- unit 1
# [b1] E (expected; WB u1-l1 #2), template 2026 #3: table division of a cubic with leading coefficient 2 by (x - 3) (published: a quartic by
# (x - 2), a cubic by (x + 2)); options = quotient from the zero 3 or -3 x remainder f(3) = 6 or f(-3) = -6
Q('f7q1', U1[1], 'easy',
  F(r"عند قسمة $f(x)=«0»$ على $(x-3)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r$ هما:", (r'2x^{3}-x^{2}-16x+9', 2*x**3-x**2-16*x+9)),
  [O(r'q(x)=2x^{2}+5x-1,\ r=6', Tuple(2*x**2+5*x-1, 6), 'pairs'), O(r'q(x)=2x^{2}-7x+5,\ r=-6', Tuple(2*x**2-7*x+5, -6), 'pairs'),
   O(r'q(x)=2x^{2}+5x-1,\ r=-6', Tuple(2*x**2+5*x-1, -6), 'pairs'), O(r'q(x)=2x^{2}-7x+5,\ r=6', Tuple(2*x**2-7*x+5, 6), 'pairs')],
  r"صفر المقسوم عليه $3$ ، وبالقسمة التركيبية: $2,\ -1,\ -16,\ 9 \to 2,\ 5,\ -1,\ 6$" "\n"
  r"إذن $q(x)=2x^2+5x-1$ ، و $r=6$",
  truth=lambda: Tuple(*div(2*x**3-x**2-16*x+9, x-3, x)), tag='ناتج القسمة والباقي بالقسمة التركيبية'),
# [c3] 2026 #3: equal remainders on (x - 2) and (x + 3) -> p, the unknown is the coefficient of x^2 in a cubic (second use; published:
# x^3 + px^2 - 4x + 6 on (x - 3), (x + 2); paper 1: a quartic with px); options = sign x magnitude (5p = 10 not divided), as the model
Q('f7q2', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-2)$ مساويًا لباقي قسمته على $(x+3)$ ، فإنّ قيمة الثابت $p$ هي:", (r'x^{3}+px^{2}-5x+1', x**3+p*x**2-5*x+1)),
  [O('2', 2), O('-2', -2), O('10', 10), O('-10', -10)],
  r"$f(2)=8+4p-10+1=4p-1$ ، $f(-3)=-27+9p+15+1=9p-11$" "\n"
  r"$4p-1=9p-11 \Rightarrow 5p=10 \Rightarrow p=2$",
  truth=lambda: solve(rem(x**3+p*x**2-5*x+1, 2)-rem(x**3+p*x**2-5*x+1, -3), p)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [p12] E (expected; WB u1-l2 #14), template 2026 #2: improper, equal degrees -> constant + two fractions of opposite signs, the denominator given
# unfactored (published: (3x^2 - 6)/(x^2 - x - 2), (4x^2 + x + 1)/((2x + 1)(x - 1))); options = constant kept/dropped x sign of both fractions
# (remainder -x - 5 instead of x + 5)
Q('f7q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{2x^{2}-3x-1}{x^{2}-2x-3}', (2*x**2-3*x-1)/(x**2-2*x-3))),
  [O(r'2+\frac{2}{x-3}-\frac{1}{x+1}', 2+2/(x-3)-1/(x+1)), O(r'\frac{2}{x-3}-\frac{1}{x+1}', 2/(x-3)-1/(x+1)),
   O(r'2-\frac{2}{x-3}+\frac{1}{x+1}', 2-2/(x-3)+1/(x+1)), O(r'-\frac{2}{x-3}+\frac{1}{x+1}', -2/(x-3)+1/(x+1))],
  r"بالقسمة: $\dfrac{2x^2-3x-1}{x^2-2x-3}=2+\dfrac{x+5}{(x-3)(x+1)}$" "\n"
  r"$\dfrac{x+5}{(x-3)(x+1)}=\dfrac{A}{x-3}+\dfrac{B}{x+1}$: $A=\dfrac{8}{4}=2$ ، $B=\dfrac{4}{-4}=-1$",
  truth=(2*x**2-3*x-1)/(x**2-2*x-3), tag='تجزئة: كسر غير فعلي'),
# ---------------- unit 2
# [i14] E (expected), template 2026 #5: related angle and odd function, tan(pi - x) + 3 tan(-x) -> -4 tan x (published: cos(pi - x) + 3 cos(-x);
# not m6q7, m8q6); options = the two sign decisions (-2 tan x = tan(pi - x) taken +tan x; 2 tan x = tan(-x) taken +tan x; 4 tan x = both)
Q('f7q4', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\tan(\pi-x)+3\tan(-x)', tan(pi-x)+3*tan(-x))),
  [O(r'-4\tan x', -4*tan(x)), O(r'-2\tan x', -2*tan(x)), O(r'2\tan x', 2*tan(x)), O(r'4\tan x', 4*tan(x))],
  r"$\tan(\pi-x)=-\tan x$ (الظل سالب في الربع الثاني) ، و $\tan(-x)=-\tan x$ (اقتران فردي)" "\n" r"المقدار: $-\tan x-3\tan x=-4\tan x$",
  truth=tan(pi-x)+3*tan(-x), tag='المتطابقات: الزوايا المنتسبة والزوجية والفردية'),
# [d3] E (expected), template 2026 #4: cos 2theta from sin theta = -8/17 in the 4th quadrant (second use; published: sin 2theta from
# sin theta = 5/13, cos 2theta from tan theta = -1/4); options = sign x cos 2theta vs sin 2theta, as the published uses
Q('f7q5', U2[2], 'medium',
  r"إذا كان: $\sin\theta=-\frac{8}{17}$ ، $\frac{3\pi}{2}<\theta<2\pi$ ، فإنّ قيمة $\cos2\theta$ هي:",
  [O(r'\frac{161}{289}', R(161, 289)), O(r'-\frac{161}{289}', -R(161, 289)), O(r'-\frac{240}{289}', -R(240, 289)), O(r'\frac{240}{289}', R(240, 289))],
  r"$\cos2\theta=1-2\sin^2\theta=1-2\left(\dfrac{64}{289}\right)=1-\dfrac{128}{289}=\dfrac{161}{289}$",
  truth=cos(2*(2*pi-asin(R(8, 17)))), tag='ضعف الزاوية بمعلومية نسبة'),
# [d5] E (expected; WB u2-l2 #1-2), template 2026 #5: simplest form cos^2 4x - sin^2 4x -> cos 8x (the cosine form; published: 2 sin 5x cos 5x,
# 2 tan 5x/(1 - tan^2 5x)); options = angle doubled or not x function (sin = mixed with 2 sin A cos A)
Q('f7q6', U2[2], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\cos^{2}4x-\sin^{2}4x', cos(4*x)**2-sin(4*x)**2)),
  [O(r'\cos 8x', cos(8*x)), O(r'\cos 4x', cos(4*x)), O(r'\sin 8x', sin(8*x)), O(r'\sin 4x', sin(4*x))],
  r"$\cos^2A-\sin^2A=\cos2A$ ، ومع $A=4x$: $\cos^24x-\sin^24x=\cos8x$",
  truth=cos(4*x)**2-sin(4*x)**2, tag='التبسيط بمتطابقات ضعف الزاوية'),
# [e2] 2026 #8: a tan-sec^2 pair (third use; paper 2: cos with csc on (0, pi); published: sin-sec and cos-csc on (pi, 2pi)): 4 tan x + sqrt3 sec^2 x = 0,
# multiplied by cos^2 x (one step, as the model's cos x) -> sin 2x = -sqrt3/2 on the half-period interval (pi/2, 3pi/2), 2x in (pi, 3pi);
# options = halved or not x sign of sin 2x (the sign slip lands on the other quarter of the interval, 7pi/6 and 4pi/3)
Q('f7q7', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $\left(\frac{\pi}{2},\,\frac{3\pi}{2}\right)$ هي:", (r'4\tan x+\sqrt{3}\sec^{2}x', 4*tan(x)+sqrt(3)*sec(x)**2)),
  [O(st(r'\frac{2\pi}{3}', r'\frac{5\pi}{6}'), S_(2*P/3, 5*P/6), 'set'), O(st(r'\frac{7\pi}{6}', r'\frac{4\pi}{3}'), S_(7*P/6, 4*P/3), 'set'),
   O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set'), O(st(r'\frac{7\pi}{3}', r'\frac{8\pi}{3}'), S_(7*P/3, 8*P/3), 'set')],
  r"نضرب في $\cos^2x\ne0$: $4\sin x\cos x+\sqrt3=0 \Rightarrow 2\sin2x=-\sqrt3 \Rightarrow \sin2x=-\dfrac{\sqrt3}{2}$" "\n"
  r"$x\in\left(\frac{\pi}{2},\frac{3\pi}{2}\right) \Rightarrow 2x\in(\pi,3\pi)$ ، والجيب سالب في $(\pi,2\pi)$: $2x=\frac{4\pi}{3},\ \frac{5\pi}{3} \Rightarrow x=\frac{2\pi}{3},\ \frac{5\pi}{6}$",
  truth=lambda: sols(4*sin(x)*cos(x)+sqrt(3), pi/2, 3*pi/2, closed_lo=False), tag='معادلة فيها مقلوب نسبة وزاوية مضاعفة'),
# [e4] E (expected; WB u2-l3 #4), template 2026 #8: tan x = 3 cot x -> tan^2 x = 3 in (pi, 2pi) (the book has 3cos^2 x = sin^2 x in [0, 2pi);
# published: cos^2 x = 3 sin^2 x in (0, pi)); options = ratio inverted or not x negative root kept or lost (the lost root leaves the angles
# with positive tan, the first one outside the interval), as the published use
Q('f7q8', U2[3], 'easy',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $(\pi,\,2\pi)$ هي:", (r'\tan x', tan(x)), (r'3\cot x', 3*cot(x))),
  [O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set'), O(st(r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(7*P/6, 11*P/6), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{4\pi}{3}'), S_(P/3, 4*P/3), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{7\pi}{6}'), S_(P/6, 7*P/6), 'set')],
  r"$\cot x=\dfrac{1}{\tan x}$ ، فبالضرب في $\tan x$: $\tan^2x=3$ ، أي $\tan x=\pm\sqrt3$" "\n"
  r"في الفترة $(\pi,2\pi)$: $x=\frac{4\pi}{3}$ (الظل موجب) ، و $x=\frac{5\pi}{3}$ (الظل سالب)",
  truth=lambda: sols(sin(x)**2-3*cos(x)**2, pi, 2*pi, closed_lo=False), tag='معادلة فيها مقلوب نسبة'),
# ---------------- unit 3
# [6g] 2025 #7: applied right-triangle figure, form h = r csc(theta) - r with theta at the outer point: a drone above the centre of a hemispherical
# dome, r = 20 m (published: a mast on a round hill, sec at pi/4; a boat and a round island, csc at pi/4), dh/dtheta at pi/6;
# options = sign x csc vs sin of pi/6
Q('f7q9', U3[1], 'medium',
  r"يُبيّن الشكل الآتي طائرة مسيّرة عند النقطة $P$ تحلّق فوق مركز قبّة نصف كروية مركزها $O$ ، وتلتقط كاميرتها حافة القبّة عند النقطة $T$ التي يمسّ عندها الخطّ $PT$ سطح القبّة. إذا علمت أنّ $h$ يُمثّل ارتفاع الطائرة عن قمّة القبّة بالمتر، و $r$ يُمثّل نصف قطر القبّة ويساوي $20\ \text{m}$ ، و $\theta$ قياس الزاوية $OPT$ بالراديان، فإنّ معدّل تغيّر $h$ بالنسبة إلى $\theta$ عندما $\theta=\frac{\pi}{6}$ هو:",
  [O(r'-40\sqrt{3}', -40*sqrt(3)), O(r'40\sqrt{3}', 40*sqrt(3)), O(r'-10\sqrt{3}', -10*sqrt(3)), O(r'10\sqrt{3}', 10*sqrt(3))],
  r"المثلث $OTP$ قائم في $T$: $\sin\theta=\dfrac{r}{r+h}$ ، إذن $h=r\csc\theta-r=20\csc\theta-20$" "\n"
  r"$\dfrac{dh}{d\theta}=-20\csc\theta\cot\theta$ ، وعند $\theta=\frac{\pi}{6}$: $-20(2)(\sqrt3)=-40\sqrt3$",
  truth=diff(20/sin(th)-20, th).subs(th, pi/6),
  figure=figure('f7q9', fig_drone7(), 3.0, 3.2), tag='تطبيق هندسي على مشتقات الاقترانات المثلثية'),
# [6k1] 2024s #4: cubic s(t) with leading coefficient 2, velocity at the instant the acceleration is zero (t = 2); options = sign (the speed)
# x other quantities at that instant (the position s(2), the initial velocity v(0)), as m8q13
Q('f7q10', U3[1], 'medium',
  F(r"إذا كان الاقتران: $s(t)=«0»\ ,\ t\ge 0$ يُمثّل موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، فإنّ سرعة الجسم المتجهة عندما يكون تسارعه صفرًا هي:", (r'2t^{3}-12t^{2}+13t', 2*t**3-12*t**2+13*t)),
  [O('-11', -11, units='m/s'), O('11', 11, units='m/s'), O('-6', -6, units='m/s'), O('13', 13, units='m/s')],
  r"$v(t)=6t^2-24t+13$ ، $a(t)=12t-24=0 \Rightarrow t=2$" "\n" r"$v(2)=24-48+13=-11\ \text{m/s}$",
  truth=lambda: diff(2*t**3-12*t**2+13*t, t).subs(t, solve(diff(2*t**3-12*t**2+13*t, t, 2), t)[0]), tag='الحركة: السرعة والتسارع'),
# [7b3] 2024 #5: f''(pi/3) of sqrt3 csc x + pi^2 (published: 3 csc x + e^2 at pi/4, sec x - pi^2 at pi/3; csc at pi/3 is new, the coefficient
# sqrt3 clears the root); options = product-rule term dropped x the constant pi^2 differentiated as a power (pi^2 -> 2pi -> 2), as u3e15q4
Q('f7q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''\left(\frac{\pi}{3}\right)$ هي:", (r'\sqrt{3}\csc x+\pi^{2}', sqrt(3)*csc(x)+pi**2)),
  [O(r'\frac{10}{3}', R(10, 3)), O(r'\frac{2}{3}', R(2, 3)), O(r'\frac{16}{3}', R(16, 3)), O(r'\frac{8}{3}', R(8, 3))],
  r"$f'(x)=-\sqrt3\csc x\cot x$ ، $f''(x)=\sqrt3\left(\csc x\cot^2x+\csc^3x\right)$" "\n"
  r"$\csc\frac{\pi}{3}=\frac{2}{\sqrt3}$ ، $\cot\frac{\pi}{3}=\frac{1}{\sqrt3}$: $f''\left(\frac{\pi}{3}\right)=\sqrt3\left(\dfrac{2}{3\sqrt3}+\dfrac{8}{3\sqrt3}\right)=\dfrac{10}{3}$",
  truth=diff(sqrt(3)*csc(x)+pi**2, x, 2).subs(x, pi/3), tag='المشتقات العليا'),
# [7d] 2025 #6: dy/dx of (1 + sin 2x)/(2 - cos 2x) (published: (3 + sin 2x)/(2 + cos 2x), (2 + sin 2x)/(4 + cos 2x)): the numerator simplified by
# sin^2 + cos^2 = 1, the denominator rewritten with cos 2x = 1 - 2 sin^2 x as (1 + 2 sin^2 x)^2; options = constant -2 vs -1 x denominator form
# (right, wrong identity cos 2x = 2 sin^2 x - 1, not rewritten), as the model
Q('f7q12', U3[2], 'hard',
  F(r"إذا كان: $y=«0»$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'\frac{1+\sin 2x}{2-\cos 2x}', (1+sin(2*x))/(2-cos(2*x)))),
  [O(r'\frac{4\cos 2x-2\sin 2x-2}{(1+2\sin^{2}x)^{2}}', (4*cos(2*x)-2*sin(2*x)-2)/(1+2*sin(x)**2)**2),
   O(r'\frac{4\cos 2x-2\sin 2x-1}{(1+2\sin^{2}x)^{2}}', (4*cos(2*x)-2*sin(2*x)-1)/(1+2*sin(x)**2)**2),
   O(r'\frac{4\cos 2x-2\sin 2x-2}{(3-2\sin^{2}x)^{2}}', (4*cos(2*x)-2*sin(2*x)-2)/(3-2*sin(x)**2)**2),
   O(r'\frac{4\cos 2x-2\sin 2x-1}{(2-\cos 2x)^{2}}', (4*cos(2*x)-2*sin(2*x)-1)/(2-cos(2*x))**2)],
  r"البسط: $2\cos2x(2-\cos2x)-(1+\sin2x)(2\sin2x)=4\cos2x-2\sin2x-2(\cos^22x+\sin^22x)=4\cos2x-2\sin2x-2$" "\n"
  r"المقام: $2-\cos2x=2-(1-2\sin^2x)=1+2\sin^2x$ ، إذن $\dfrac{dy}{dx}=\dfrac{4\cos2x-2\sin2x-2}{(1+2\sin^2x)^2}$",
  truth=Dx((1+sin(2*x))/(2-cos(2*x))), tag='مشتقة القسمة'),
# [8k1] 2026 #14: two piecewise-linear graphs (figure), form h = g^2 + 3f (second use; paper 4: f^2 - g; published u3e13q8: g^2 + 2f at x = 3);
# options = sign of g'(4) x sign of f'(4) (+-6 +-3)
Q('f7q13', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=g^{2}(x)+3f(x)$ ، فإنّ $h'(4)$ هي:",
  [O('3', 3), O('-9', -9), O('9', 9), O('-3', -3)],
  r"من الشكل: $g(4)=3$ ، $g'(4)=1$ ، $f'(4)=-1$" "\n" r"$h'(4)=2g(4)g'(4)+3f'(4)=2(3)(1)+3(-1)=3$",
  truth=lambda: (lambda fv, fs, gv, gs: 2*gv(4)*gs(4)+3*fs(4))(*pw(F7Q13), *pw(G7Q13)),
  figure=figure('f7q13', draw_two(F7Q13, G7Q13, 6, 6, (2.15, 6.15), (0.2, 5.3))), tag='المشتقة من التمثيل البياني'),
# [8h2] 2026r #6: h = (c - k f)^n from f(a), f'(a), here (4 - 3f)^5 at x = 2 (published: (3 - 2f)^4, (5 - 2f)^3); options = the inner factor -3
# kept or lost x sign, as the model
Q('f7q14', U3[3], 'easy',
  r"إذا كان: $h(x)=\big(4-3f(x)\big)^{5}$ ، وكان: $f(2)=1$ ، $f'(2)=2$ ، فإنّ $h'(2)$ هي:",
  [O('-30', -30), O('30', 30), O('10', 10), O('-10', -10)],
  r"$h'(x)=5\big(4-3f(x)\big)^4\cdot\big(-3f'(x)\big)$" "\n" r"$h'(2)=5(4-3)^4(-3)(2)=5(1)(-6)=-30$",
  truth=diff((4-3*s)**5, s).subs(s, 1)*2, tag='قاعدة السلسلة من قيم معطاة'),
# [l3a] E (expected; WB u3-l3 #24), template 2026 #15: x = tan^2 t, y = 6 sec t -> dy/dx in terms of t (the published use has x = sin^2 t, y = 4 cos t;
# the same structure: the square of one ratio, the other ratio's derivative cancels); options = sign of (sec t)' x dy/dx vs dx/dy
Q('f7q15', U3[3], 'medium',
  F(r"إذا كان: $x=«0»\ ,\ y=«1»\ ,\ 0<t<\frac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'\tan^{2}t', tan(t)**2), (r'6\sec t', 6*sec(t))),
  [O(r'3\cos t', 3*cos(t)), O(r'-3\cos t', -3*cos(t)), O(r'\frac{1}{3}\sec t', sec(t)/3), O(r'-\frac{1}{3}\sec t', -sec(t)/3)],
  r"$\dfrac{dx}{dt}=2\tan t\sec^2t$ ، $\dfrac{dy}{dt}=6\sec t\tan t$" "\n"
  r"$\dfrac{dy}{dx}=\dfrac{6\sec t\tan t}{2\tan t\sec^2t}=\dfrac{3}{\sec t}=3\cos t$",
  truth=diff(6*sec(t), t)/diff(tan(t)**2, t), tag='مشتقة المعادلات الوسيطية'),
# [9c] 2026 #17: tangent to sqrt x + sqrt y = 6 at the lattice point (16, 4), y-intercept (first use; the model has sqrt x + sqrt y = 5, the
# published use sqrt x + sqrt y = 7 at (9, 16)); options = values from slips as the model (the x-intercept 24, -m x1 without y1 = 8,
# the slope's sign 4 - 8 = -4)
Q('f7q16', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=6$ عند النقطة $(16,\,4)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'\sqrt{x}+\sqrt{y}', sqrt(x)+sqrt(y))),
  [O('12', 12), O('24', 24), O('8', 8), O('-4', -4)],
  r"$\dfrac{1}{2\sqrt x}+\dfrac{1}{2\sqrt y}\cdot\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{\sqrt y}{\sqrt x}=-\dfrac{2}{4}=-\dfrac{1}{2}$" "\n"
  r"$y-4=-\dfrac12(x-16) \Rightarrow y=-\dfrac12x+12$ ، فالمقطع $y$ هو $12$",
  truth=lambda: 4-imp(sqrt(x)+sqrt(y)-6, (16, 4))*16, tag='مماس منحنى علاقة ضمنية'),
# [l4j] E (expected; WB u3-l4 #11), template 2026 #16: second derivative of x^2 y + x = 6 at (2, 1) (the book's form x^2 y - 4x = 5 with new numbers;
# published: y^2 = 2x^3); options = list (x^2 y' differentiated without 2x y', 2xy differentiated without 2y, the sign of y')
Q('f7q17', U3[4], 'hard',
  F(r"إذا كان: $«0»=6$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عند النقطة $(2,\,1)$ تساوي:", (r'x^{2}y+x', x**2*y+x)),
  [O('2', 2), O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{5}{2}', R(5, 2)), O('-3', -3)],
  r"$2xy+x^2y'+1=0$ ، وعند $(2,1)$: $4+4y'+1=0 \Rightarrow y'=-\dfrac54$" "\n"
  r"بالاشتقاق مرة أخرى: $2y+4xy'+x^2y''=0 \Rightarrow 2+8\left(-\dfrac54\right)+4y''=0 \Rightarrow y''=2$",
  truth=imp(x**2*y+x-6, (2, 1), 2), tag='المشتقة الثانية بالاشتقاق الضمني'),
# [l5c] E (expected; WB u3-l5 #8), template 2023 #11 (sign in a distance rate): the relation x^2 + h^2 = L^2 in a new shape (published: a ladder,
# a board pulled up a wall): a scissor lift whose arms are 2.5 m long (figure); the platform rises at 0.12 m/s, rate of the distance x between the
# lower ends when h = 2 m; options = sign x ratio h/x vs x/h
Q('f7q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي منصّة رفع مقصّية، طول كلٍّ من ذراعيها المتقاطعين $2.5\ \text{m}$ ، يُثبَّت الطرف السفلي $A$ لأحد الذراعين، وينزلق الطرف السفلي $B$ للذراع الآخر على الأرض نحو $A$ ، فترتفع المنصّة بمعدّل $0.12\ \text{m/s}$. معدّل تغيّر المسافة $x$ بين $A$ و $B$ عندما يكون ارتفاع المنصّة $h=2\ \text{m}$ هو:",
  [D('-0.16', units='m/s'), D('0.16', units='m/s'), D('-0.09', units='m/s'), D('0.09', units='m/s')],
  r"$x^2+h^2=(2.5)^2$ ، وعند $h=2$: $x=1.5$" "\n" r"$x\dfrac{dx}{dt}+h\dfrac{dh}{dt}=0 \Rightarrow 1.5\dfrac{dx}{dt}+2(0.12)=0 \Rightarrow \dfrac{dx}{dt}=-0.16\ \text{m/s}$",
  truth=lambda: (lambda h0, L0, rate: -h0*rate/sqrt(L0**2-h0**2))(2, R(5, 2), R(12, 100)),
  figure=figure('f7q18', fig_lift7(), 3.0, 3.0), tag='معدلات مرتبطة: نظرية فيثاغورس'),
# ---------------- unit 4
# [11j] 2025s #21: Arg(z - w) where z - w = -2 + 2sqrt3 i lands in the second quadrant with reference angle pi/3 (published: purely imaginary
# twice, y = -x in the second quadrant; the reference pi/4 set is used three times); options = the four angles with reference angle pi/3
# (w - z gives -pi/3; the quadrant ignored gives pi/3; the angle put in the third quadrant gives -2pi/3)
Q('f7q19', U4[1], 'easy',
  r"إذا كان: $z=3+\sqrt{3}\,i$ ، و $w=5-\sqrt{3}\,i$ ، فإنّ قيمة $\text{Arg}(z-w)$ هي:",
  [O(r'\frac{2\pi}{3}', 2*P/3), O(r'-\frac{\pi}{3}', -P/3), O(r'\frac{\pi}{3}', P/3), O(r'-\frac{2\pi}{3}', -2*P/3)],
  r"$z-w=(3-5)+(\sqrt3+\sqrt3)i=-2+2\sqrt3\,i$ ، في الربع الثاني، و $\tan\theta=\dfrac{2\sqrt3}{2}=\sqrt3$ فزاوية الإسناد $\frac{\pi}{3}$" "\n"
  r"$\text{Arg}(z-w)=\pi-\frac{\pi}{3}=\frac{2\pi}{3}$",
  truth=arg(3+sqrt(3)*I-(5-sqrt(3)*I)), tag='السعة الرئيسة', lead=NOTE_I(19, 25)),
# [11o] 2026 #24: smaller angle between two numbers in the fourth and first quadrants (second of three new quadrant pairs; the difference of the
# arguments pi/6 - (-pi/4) is below pi); options = the sizes subtracted, |Arg z1| alone, |Arg z2| alone, as the model
Q('f7q20', U4[1], 'medium',
  r"إذا كان: $z_1=3-3i$ ، $z_2=\sqrt{3}+i$ ، فإنّ قياس الزاوية الصغرى المحصورة بين $z_1$ و $z_2$ هو:",
  [O(r'\frac{5\pi}{12}', 5*P/12), O(r'\frac{\pi}{12}', P/12), O(r'\frac{\pi}{4}', P/4), O(r'\frac{\pi}{6}', P/6)],
  r"$\text{Arg}(z_1)=-\frac{\pi}{4}$ (الربع الرابع) ، $\text{Arg}(z_2)=\frac{\pi}{6}$ (الربع الأول)" "\n"
  r"الزاوية الصغرى: $\frac{\pi}{6}-\left(-\frac{\pi}{4}\right)=\frac{5\pi}{12}$ (وهي أقل من $\pi$)",
  truth=smaller_angle(3-3*I, sqrt(3)+I), tag='الزاوية بين عددين مركبين'),
# [12F] 2026 #21 (zw): first item of the shared stem, izw (form 9 of the ten pairs); options = real part (i^2 = -1 vs +1 when multiplying by i)
# x imaginary part (i^2 = -1 vs +1 in zw)
Q('f7q21', U4[2], 'easy',
  r"ناتج $izw$ بالصورة القياسية هو:",
  [O('-7+6i', -7+6*I), O('7+6i', 7+6*I), O('-7+2i', -7+2*I), O('7+2i', 7+2*I)],
  r"$zw=(4-i)(1+2i)=4+8i-i-2i^2=6+7i$" "\n" r"$izw=i(6+7i)=6i+7i^2=-7+6i$",
  truth=expand(I*(4-I)*(1+2*I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=4-i$ ، $w=1+2i$", 21, 22)),
# [12F] 2025 #22 / 2025s #22 (z + k conj(w)): second item of the shared stem, conj(z) - 2w (form 9); options = conjugate taken or not x the minus
# distributed on 4i or not (the real part 2 is the same in all four, as u4e8q7)
Q('f7q22', U4[2], 'medium',
  r"ناتج $\bar{z}-2w$ هو:",
  [O('2-3i', 2-3*I), O('2-5i', 2-5*I), O('2+5i', 2+5*I), O('2+3i', 2+3*I)],
  r"$\bar{z}=4+i$ ، $2w=2+4i$" "\n" r"$\bar{z}-2w=(4+i)-(2+4i)=2-3i$",
  truth=expand(conjugate(4-I)-2*(1+2*I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12k] 2026 #22: a quotient with the unknown in both parts made real, (64 + bi)/(b + i) (first use; published: (b + 16i)/(1 + bi), (b - 25i)/(1 - bi),
# (a + 8i)/(2 + ai); here the constant sits in the real part of the numerator); options = +- list (the root forgotten, 64 halved, the root taken twice)
Q('f7q23', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ القيمتين المُمكنتين للثابت $b$ اللتين تجعلان $z$ عددًا حقيقيًّا هما:", (r'\dfrac{64+bi}{b+i}', (64+b*I)/(b+I))),
  [O(r'\pm 8', S_(8, -8), 'set'), O(r'\pm 64', S_(64, -64), 'set'), O(r'\pm 32', S_(32, -32), 'set'), O(r'\pm 2\sqrt{2}', S_(2*sqrt(2), -2*sqrt(2)), 'set')],
  r"نضرب في مرافق المقام: $(64+bi)(b-i)=64b-64i+b^2i+b=65b+(b^2-64)i$" "\n" r"حقيقي: $b^2-64=0 \Rightarrow b=\pm8$",
  truth=lambda: FiniteSet(*solve(im(expand((64+X*I)*(X-I))), X)), tag='قيمة ثابت تجعل العدد حقيقيًا أو تخيليًا'),
# [12j3] 2026r #24: complex root -3 + i of a real quadratic -> a + b (published: 4 - 2i; -2 + ai with one unknown part); options = sign of a
# (sum of the roots -6 = -a) x product 9 + 1 vs 9 - 1 (i^2 slip), as the model
Q('f7q24', U4[2], 'medium',
  r"إذا كان: $z=-3+i$ هو أحد جذور المعادلة: $x^{2}+ax+b=0$ ، حيث $a$ و $b$ عددان حقيقيان، فإنّ قيمة $a+b$ هي:",
  [O('16', 16), O('4', 4), O('14', 14), O('2', 2)],
  r"الجذر الآخر $-3-i$ ، المجموع $-6=-a \Rightarrow a=6$" "\n" r"الضرب $b=(-3+i)(-3-i)=9+1=10$ ، إذن $a+b=16$",
  truth=lambda: (lambda e_: (lambda s_: s_[X]+s_[Y])(solve([re(e_), im(e_)], [X, Y])))(expand((-3+I)**2+X*(-3+I)+Y)), tag='معادلة تربيعية بمعلومية جذر مركب'),
# [13c] 2024s #25: closed disc read from the figure, touching the real axis as the model, centre in the fourth quadrant (published: centres -2 - 3i,
# -2 + i); options = centre coordinates swapped x sign of the imaginary part of the centre (strictness and radius common, as the model)
IndexQ('f7q25', U4[3], 'easy',
  r"المتباينة (بدلالة $z$) التي تُمثِّل المحل الهندسي المُمثَّل بيانيًّا في الشكل الآتي هي:",
  [T(r'$|z-4+2i|\le2$', R7_25), T(r'$|z-2+4i|\le2$', disk(2 - 4j, 2)), T(r'$|z-4-2i|\le2$', disk(4 + 2j, 2)), T(r'$|z-2-4i|\le2$', disk(2 + 4j, 2))],
  r"المركز $(4,-2)$ أي $4-2i$ ، ونصف القطر $2$ ، والدائرة متصلة والداخل مظلّل" "\n" r"$|z-(4-2i)|\le2 \Rightarrow |z-4+2i|\le2$",
  truth=region_truth(R7_25, PR7_25, 7), figure=figure('f7q25', fig_region2(R7_25, PR7_25, 7), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
