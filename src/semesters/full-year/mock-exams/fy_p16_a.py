"""Full-year mock paper 16, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F16Q13 = [(0, 2), (2, 0), (4, 4), (6, 3)]         # f16q13: graph of f; x = 3 lies on the rising piece of slope 2, f(3) = 2
G16Q13 = [(0, 5), (1, 6), (5, 2), (6, 4)]         # f16q13: graph of g; x = 3 lies on the falling piece of slope -1
F16Q15 = sqrt(2 + 3*log(x))                       # f16q15: f(x)
B16 = symbols('B')                                # f16q4: the angle B of the options
U16_25, V16_25 = 3 - 3*I, -3 - 3*I                # f16q25: the points u, v (the angle uOv is pi/2)


def pol16(r_, th_):
    """r(cos th + i sin th) as a number (f16q19)"""
    return r_*(cos(th_) + I*sin(th_))


def slope16():
    """f16q17: the common slope of the tangents at the x-intercepts of 4x^2 + 3xy + 2y^2 = 16 (None if the slopes differ)"""
    eq_ = 4*x**2 + 3*x*y + 2*y**2 - 16
    vals_ = {imp(eq_, (r_, 0)) for r_ in solve(eq_.subs(y, 0), x)}
    return vals_.pop() if len(vals_) == 1 else None


def fig_boat16():
    """top view (f16q18): a boat on a straight course and a lighthouse 5 km from the course; the perpendicular 5 km, the distance
    x along the course from its nearest point and the distance D from the lighthouse to the boat."""
    def draw(fig, ax):
        from matplotlib.patches import Polygon
        ax.set_aspect('equal'); ax.axis('off')
        H, X_ = 2.2, 4.6
        ax.plot([-1.1, X_ + 1.5], [H, H], color='#888888', lw=1.2, ls='--')
        ax.plot([0, 0], [0, H], color='#333333', lw=1.0, ls=':')
        ax.plot([0, 0.2, 0.2], [H - 0.2, H - 0.2, H], color='#333333', lw=0.9)
        ax.plot([0, X_], [0, H], color='#1f5fbf', lw=1.7)
        ax.add_patch(Polygon([(-0.17, -0.62), (0.17, -0.62), (0.09, -0.08), (-0.09, -0.08)], closed=True, fc='#d04a1a', ec='#333333', lw=0.8))
        ax.add_patch(Polygon([(-0.13, -0.08), (0.13, -0.08), (0, 0.12)], closed=True, fc='#333333'))
        ax.add_patch(Polygon([(X_ - 0.42, H + 0.13), (X_ + 0.42, H + 0.13), (X_ + 0.26, H - 0.13), (X_ - 0.26, H - 0.13)], closed=True, fc='#555555'))
        ax.annotate('', (X_ + 1.15, H), (X_ + 0.55, H), arrowprops=dict(arrowstyle='->', color='#333333', lw=1.2))
        ax.text(-0.18, H/2, r'$5\ \mathrm{km}$', ha='right', va='center', fontsize=10)
        ax.text(X_/2 + 0.2, H/2 - 0.15, r'$D$', color='#1f5fbf', fontsize=12, ha='left', va='top')
        ax.annotate('', (0, H + 0.5), (X_, H + 0.5), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(X_/2, H + 0.6, r'$x$', ha='center', va='bottom', fontsize=12)
        ax.set_xlim(-1.6, X_ + 1.7); ax.set_ylim(-0.8, H + 1.2)
    return draw


A16 = [
# ---------------- unit 1
# [b7] E (expected: f from the division algorithm), template 2026 #3: the quotient x^2 - 2x + 3 and the remainder -4 on dividing f by (x + 1) are
# given -> the value f(2) (the published use asks which is f(x)); options = sign of the divisor x sign of the remainder
Q('f16q1', U1[1], 'easy',
  F(r"إذا كان ناتج قسمة كثير الحدود $f(x)$ على $(x+1)$ هو $«0»$ والباقي $-4$ ، فإنّ قيمة $f(2)$ هي:", (r'x^{2}-2x+3', x**2-2*x+3)),
  [O('5', 5), O('-1', -1), O('13', 13), O('7', 7)],
  r"$f(x)=(x+1)(x^2-2x+3)-4$" "\n" r"$f(2)=(3)(4-4+3)-4=9-4=5$",
  truth=rem((x+1)*(x**2-2*x+3)-4, 2), tag='الباقي من صورة خوارزمية القسمة'),
# [c9] E (expected: the remainder of a product), template 2026 #3: the remainders 5 and -3 of f and g on (x + 1) are given -> the remainder of
# f(x) g(x) (the published use asks 2f(x) - g(x)); options = product vs sum of the remainders x sign of the negative remainder kept or lost
Q('f16q2', U1[1], 'easy',
  r"إذا كان باقي قسمة $f(x)$ على $(x+1)$ هو $5$ ، وباقي قسمة $g(x)$ على $(x+1)$ هو $-3$ ، فإنّ باقي قسمة $f(x)\,g(x)$ على $(x+1)$ هو:",
  [O('-15', -15), O('15', 15), O('2', 2), O('8', 8)],
  r"بنظرية الباقي: $f(-1)=5$ ، $g(-1)=-3$" "\n" r"باقي قسمة $f(x)\,g(x)$ هو $f(-1)\,g(-1)=5\times(-3)=-15$",
  truth=rem((2*x**2+3)*(x**3-2), -1), tag='نظرية الباقي: عمليات على اقترانين'),
# [p5] E (expected; WB u1-l2 #7: (8x + 3)/(x^2 - 3x)), template 2026 #2: common factor x in the denominator, x^2 + 5x = x(x + 5), with a negative
# constant term (published: (3x + 8)/(x^2 - 4x)); options = constants swapped x sign of the constant over x
Q('f16q3', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{2x-15}{x^{2}+5x}', (2*x-15)/(x**2+5*x))),
  [O(r'-\frac{3}{x}+\frac{5}{x+5}', -3/x+5/(x+5)), O(r'\frac{5}{x}-\frac{3}{x+5}', 5/x-3/(x+5)),
   O(r'\frac{3}{x}+\frac{5}{x+5}', 3/x+5/(x+5)), O(r'\frac{5}{x}+\frac{3}{x+5}', 5/x+3/(x+5))],
  r"$2x-15=A(x+5)+Bx$ ، عند $x=0$: $5A=-15 \Rightarrow A=-3$" "\n" r"عند $x=-5$: $-25=-5B \Rightarrow B=5$",
  truth=(2*x-15)/(x**2+5*x), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i11] E (expected; WB u2-l1 #15: A + B = pi/4), template 2026 #5: here A - B = pi/3, so A = pi/3 + B and the SUM formula with tan(pi/3) = sqrt3
# (published: A + B = pi/4 with the difference formula); options = sign in the numerator x sign in the denominator (both flipped = the difference
# formula, the condition read as A + B = pi/3)
Q('f16q4', U2[1], 'medium',
  r"إذا كان: $A-B=\frac{\pi}{3}$ ، فإنّ $\tan A$ بدلالة $\tan B$ هو:",
  [O(r'\frac{\sqrt{3}+\tan B}{1-\sqrt{3}\tan B}', (sqrt(3)+tan(B16))/(1-sqrt(3)*tan(B16))),
   O(r'\frac{\sqrt{3}-\tan B}{1+\sqrt{3}\tan B}', (sqrt(3)-tan(B16))/(1+sqrt(3)*tan(B16))),
   O(r'\frac{\sqrt{3}+\tan B}{1+\sqrt{3}\tan B}', (sqrt(3)+tan(B16))/(1+sqrt(3)*tan(B16))),
   O(r'\frac{\sqrt{3}-\tan B}{1-\sqrt{3}\tan B}', (sqrt(3)-tan(B16))/(1-sqrt(3)*tan(B16)))],
  r"$A=\frac{\pi}{3}+B$ ، إذن $\tan A=\dfrac{\tan\frac{\pi}{3}+\tan B}{1-\tan\frac{\pi}{3}\tan B}=\dfrac{\sqrt3+\tan B}{1-\sqrt3\tan B}$",
  truth=tan(pi/3+B16), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [i3] E (expected; WB u2-l1 #2: 1/(1 - cos x) + 1/(1 + cos x)), template 2026 #6: conjugate denominators 1 -+ sin x with sin x on top, their
# DIFFERENCE -> 2 tan^2 x (published: the sums over 1 -+ cos 3x, 1 -+ sin x and cos x/(1 -+ sin x); the difference sin x/(1 -+ cos x) -> 2 cot x);
# options = order of the subtraction (sign) x the factor sin x of the numerator kept or lost (tan^2 x vs tan x sec x)
Q('f16q5', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\sin x}{1-\sin x}-\frac{\sin x}{1+\sin x}', sin(x)/(1-sin(x))-sin(x)/(1+sin(x)))),
  [O(r'2\tan^{2}x', 2*tan(x)**2), O(r'-2\tan^{2}x', -2*tan(x)**2), O(r'2\tan x\sec x', 2*tan(x)*sec(x)), O(r'-2\tan x\sec x', -2*tan(x)*sec(x))],
  r"$\dfrac{\sin x(1+\sin x)-\sin x(1-\sin x)}{1-\sin^2x}=\dfrac{2\sin^2x}{\cos^2x}$" "\n" r"$\dfrac{2\sin^2x}{\cos^2x}=2\tan^2x$",
  truth=sin(x)/(1-sin(x))-sin(x)/(1+sin(x)), tag='المتطابقات الأساسية'),
# [d2] 2026 #4: sin(theta/2) from cos theta = -7/18, theta in the 3rd quadrant (use 2 of the second set; theta/2 in the 2nd quadrant: positive;
# published: -7/9 in m1q5, 23/25 in f10q5, 7/25 in u2e3q1; paper 12: cos(theta/2) in the 2nd quadrant); options = sign (quadrant of theta/2) x the
# 1 - cos vs 1 + cos formula
Q('f16q6', U2[2], 'medium',
  r"إذا كان: $\pi<\theta<\frac{3\pi}{2}$ ، $\cos\theta=-\frac{7}{18}$ ، فإنّ قيمة $\sin\frac{\theta}{2}$ تساوي:",
  [O(r'\frac{5}{6}', R(5, 6)), O(r'-\frac{5}{6}', -R(5, 6)), O(r'\frac{\sqrt{11}}{6}', sqrt(11)/6), O(r'-\frac{\sqrt{11}}{6}', -sqrt(11)/6)],
  r"$\frac{\pi}{2}<\frac{\theta}{2}<\frac{3\pi}{4}$ (الربع الثاني) فالجيب موجب" "\n"
  r"$\sin\frac{\theta}{2}=\sqrt{\dfrac{1-\cos\theta}{2}}=\sqrt{\dfrac{25/18}{2}}=\sqrt{\dfrac{25}{36}}=\dfrac56$",
  truth=sin((2*pi-acos(-R(7, 18)))/2), tag='نصف الزاوية مع تحديد الربع'),
# [e2] 2026 #8 (4 sin x + sqrt2 sec x = 0 on (pi, 2 pi)): use 2 of the second set, the cot - csc^2 pair 2 sqrt2 cot x + csc^2 x = 0, multiplied by
# sin^2 x (one step, as the model's cos x) -> sin 2x = -sqrt2/2 on the half-period interval (-pi/2, pi/2) (published pairs: sin-sec, cos-csc,
# tan-sec^2, sec csc; the directive's tan x + cot x is the identity item m2q6, = sec x csc x of f8q7, so it was not used; sqrt2/2 on (pi, 2 pi)
# would repeat the solutions of u2e9q9); options = halved or not x shifted by 2 pi or not, as the model
Q('f16q7', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $\left(-\frac{\pi}{2},\,\frac{\pi}{2}\right)$ هي:", (r'2\sqrt{2}\cot x+\csc^{2}x', 2*sqrt(2)*cot(x)+csc(x)**2)),
  [O(st(r'-\frac{3\pi}{8}', r'-\frac{\pi}{8}'), S_(-3*P/8, -P/8), 'set'), O(st(r'\frac{5\pi}{8}', r'\frac{7\pi}{8}'), S_(5*P/8, 7*P/8), 'set'),
   O(st(r'-\frac{3\pi}{4}', r'-\frac{\pi}{4}'), S_(-3*P/4, -P/4), 'set'), O(st(r'\frac{5\pi}{4}', r'\frac{7\pi}{4}'), S_(5*P/4, 7*P/4), 'set')],
  r"نضرب في $\sin^2x\ne0$: $2\sqrt2\sin x\cos x+1=0 \Rightarrow \sqrt2\sin2x=-1 \Rightarrow \sin2x=-\dfrac{\sqrt2}{2}$" "\n"
  r"$x\in\left(-\frac{\pi}{2},\frac{\pi}{2}\right) \Rightarrow 2x\in(-\pi,\pi)$: $2x=-\frac{3\pi}{4},\ -\frac{\pi}{4} \Rightarrow x=-\frac{3\pi}{8},\ -\frac{\pi}{8}$",
  truth=lambda: sols(2*sqrt(2)*cot(x)+csc(x)**2, -pi/2, pi/2, closed_lo=False), tag='معادلة فيها مقلوب نسبة وزاوية مضاعفة'),
# [e7] E (expected; WB u2-l3 #7: cot^2 x + a csc x = b), template 2026 #7: the tan^2 - sec pair 2 tan^2 x + 3 sec x = 0 -> (2 sec x - 1)(sec x + 2) = 0,
# sec x = 1/2 rejected (|sec x| >= 1), sec x = -2 accepted (published: the cot^2 - csc pair with csc x = -2 and 2); options = sign of the accepted
# root (mis-factored), sec read as csc, cos x = -1/2 placed in the 2nd and 4th quadrants
Q('f16q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هي:", (r'2\tan^{2}x+3\sec x', 2*tan(x)**2+3*sec(x))),
  [O(st(r'\frac{2\pi}{3}', r'\frac{4\pi}{3}'), S_(2*P/3, 4*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 5*P/3), 'set'),
   O(st(r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(7*P/6, 11*P/6), 'set'), O(st(r'\frac{2\pi}{3}', r'\frac{5\pi}{3}'), S_(2*P/3, 5*P/3), 'set')],
  r"$2(\sec^2x-1)+3\sec x=0 \Rightarrow 2\sec^2x+3\sec x-2=0 \Rightarrow (2\sec x-1)(\sec x+2)=0$" "\n"
  r"$\sec x=\frac12$ مرفوض ($|\sec x|\ge1$) ، و $\sec x=-2 \Rightarrow \cos x=-\frac12 \Rightarrow x=\frac{2\pi}{3},\ \frac{4\pi}{3}$",
  truth=lambda: sols(2*tan(x)**2+3*sec(x), 0, 2*pi), tag='معادلة تربيعية بعد استعمال متطابقة فيثاغورس'),
# ---------------- unit 3
# [6a7] 2026r #1: f'(0) of 2 sin x - 7e^(-x) (published: 4 sin x - e^(-x)); options = the chain factor -1 of (e^-x)' kept or lost x (sin x)' taken as -cos x
Q('f16q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(0)$ هي:", (r'2\sin x-7e^{-x}', 2*sin(x)-7*exp(-x))),
  [O('9', 9), O('-5', -5), O('5', 5), O('-9', -9)],
  r"$f'(x)=2\cos x+7e^{-x}$" "\n" r"$f'(0)=2(1)+7(1)=9$",
  truth=Dx(2*sin(x)-7*exp(-x)).subs(x, 0), tag='مشتقات الاقترانات المثلثية'),
# [6k2] 2026r #4 (6t^2 - t^3 -> 16 m): position of a particle when its acceleration is zero, the cubic t^3 - 15t^2 + 63t (published: 12t^2 - 2t^3
# -> 32, 9t^2 - t^3 -> 54); options = positions with units, as the model (the velocity at that instant, the position at the first instant of rest,
# the instant itself)
Q('f16q10', U3[1], 'medium',
  F(r"إذا كان الاقتران: $s(t)=«0»\ ,\ t\ge 0$ يُمثّل موقع جُسيم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، فإنّ موقع الجُسيم عندما يكون تسارعه صفرًا هو:", (r't^{3}-15t^{2}+63t', t**3-15*t**2+63*t)),
  [O('65', 65, units='m'), O('-12', -12, units='m'), O('81', 81, units='m'), O('5', 5, units='m')],
  r"$v(t)=3t^2-30t+63$ ، $a(t)=6t-30=0 \Rightarrow t=5$" "\n" r"$s(5)=125-375+315=65\ \text{m}$",
  truth=lambda: (lambda T0: (t**3-15*t**2+63*t).subs(t, T0))(solve(diff(t**3-15*t**2+63*t, t, 2), t)[0]), tag='الحركة: السرعة والتسارع'),
# [7f] 2025s #7: point on y = 20/(x + 3), x > -3, where f'(x) = -5 (k > 0 on the right branch; published: 12/(x + 2), x < -2; 8/(x - 1), x < 1;
# -27/(x + 2), x > -2); options = which root of (x + 3)^2 = 4 x sign of the y-coordinate
Q('f16q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>-3$ ، فإنّ إحداثيَّي النقطة التي يكون عندها $f'(x)=-5$ هما:", (r'\frac{20}{x+3}', 20/(x+3))),
  [O(r'(-1,\ 10)', Tuple(-1, 10), 'tuple'), O(r'(-1,\ -10)', Tuple(-1, -10), 'tuple'), O(r'(-5,\ -10)', Tuple(-5, -10), 'tuple'), O(r'(-5,\ 10)', Tuple(-5, 10), 'tuple')],
  r"$f'(x)=-\dfrac{20}{(x+3)^2}=-5 \Rightarrow (x+3)^2=4 \Rightarrow x=-1$ أو $x=-5$" "\n" r"$x>-3$ يعطي $x=-1$ ، و $f(-1)=\dfrac{20}{2}=10$",
  truth=lambda: [Tuple(r_, R(20)/(r_+3)) for r_ in solve(Dx(20/(x+3))+5, x) if r_ > -3][0], tag='نقطة بمعلومية قيمة المشتقة'),
# [l2b] E (expected; WB u3-l2 #21: a rectangle with length 6t + 5 and width sqrt t), template 2026 #12 (rate of change in context, units in the options):
# a triangle with base 4t + 8 and height sqrt t at t = 4 (published: a rectangle, a parallelogram); options = list (the 1/2 of the triangle's area
# forgotten, the 1/2 of the root's derivative lost, one term of the product rule only)
Q('f16q12', U3[2], 'medium',
  F(r"يُعطى طول قاعدة مثلث بالمقدار $«0»$ ، ويُعطى ارتفاعه بالمقدار $«1»$ ، حيث $t$ الزمن بالثواني، والأبعاد بالسنتيمترات، فإنّ معدّل تغيّر مساحة المثلث بالنسبة إلى الزمن عندما $t=4$ هو:", (r'4t+8', 4*t+8), (r'\sqrt{t}', sqrt(t))),
  [O('7', 7, units='cm^2/s'), O('14', 14, units='cm^2/s'), O('10', 10, units='cm^2/s'), O('4', 4, units='cm^2/s')],
  r"$A=\dfrac12(4t+8)\sqrt t=(2t+4)\sqrt t \Rightarrow A'(t)=2\sqrt t+(2t+4)\cdot\dfrac{1}{2\sqrt t}$" "\n"
  r"$A'(4)=2(2)+\dfrac{12}{4}=4+3=7\ \text{cm}^2\text{/s}$",
  truth=diff(R(1, 2)*(4*t+8)*sqrt(t), t).subs(t, 4), tag='معدل التغير في سياق حياتي'),
# [8k1] 2026 #14: two piecewise-linear graphs (figure), h = f^2 + 3g (use 3 of the second set; paper 11: (f - g)^2; published: f^2 - g, g^2 + 3f,
# f^2 + g^2, g^2 + 2f); x = 3 lies inside a piece of both graphs; options = sign of f'(3) x sign of g'(3)
Q('f16q13', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f^{2}(x)+3g(x)$ ، فإنّ $h'(3)$ هي:",
  [O('5', 5), O('11', 11), O('-11', -11), O('-5', -5)],
  r"من الشكل: $f(3)=2$ ، $f'(3)=2$ ، $g'(3)=-1$" "\n" r"$h'(3)=2f(3)f'(3)+3g'(3)=2(2)(2)+3(-1)=5$",
  truth=lambda: (lambda fv, fs, gv, gs: 2*fv(3)*fs(3)+3*gs(3))(*pw(F16Q13), *pw(G16Q13)),
  figure=figure('f16q13', draw_two(F16Q13, G16Q13, 6, 6, (4.3, 4.25), (1.4, 6.15)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [8i] 2025 #10 (k^(cot x), f'(5 pi/4) = 2 ln(1/27) -> k = 3): another exponent, k^(cos 2x): at pi/4 the factor k^0 = 1 and the chain factor
# -2 sin 2x = -2 (published: k^(cot x) at pi/4 twice, k^(tan x) at pi/4); options = the chain factor 2 kept or lost x the minus of (cos 2x)'
Q('f16q14', U3[3], 'medium',
  r"إذا كان: $f(x)=k^{\cos 2x}\ ,\ k>0$ ، وكان: $f'\left(\frac{\pi}{4}\right)=2\ln\left(\frac{1}{4}\right)$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('4', 4), O('16', 16), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{16}', R(1, 16))],
  r"$f'(x)=k^{\cos2x}\ln k\cdot(-2\sin2x)$ ، و $f'\left(\frac{\pi}{4}\right)=k^{0}\ln k\cdot(-2)=-2\ln k$" "\n"
  r"$-2\ln k=2\ln\frac14=-2\ln4 \Rightarrow k=4$",
  truth=lambda: [r_ for r_ in solve(diff(X**cos(2*x), x).subs(x, pi/4)-2*log(R(1, 4)), X) if r_ > 0][0], tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [8b] 2023 #6: f'(x) of sqrt(2 + 3 ln x) written through f(x) (published: sqrt(1 - ln x), sqrt(6 + ln x), sqrt(2 ln x)); options = the factor 3 of
# (3 ln x)' kept or lost x the derivative of ln x inverted
Q('f16q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>1$ ، فإنّ $f'(x)$ هي:", (r'\sqrt{2+3\ln x}', F16Q15)),
  [OptF(r'\frac{3}{2x\,f(x)}', 3/(2*x*F16Q15), F16Q15), OptF(r'\frac{1}{2x\,f(x)}', 1/(2*x*F16Q15), F16Q15),
   OptF(r'\frac{3x}{2f(x)}', 3*x/(2*F16Q15), F16Q15), OptF(r'\frac{x}{2f(x)}', x/(2*F16Q15), F16Q15)],
  r"$f'(x)=\dfrac{1}{2\sqrt{2+3\ln x}}\cdot\dfrac{3}{x}=\dfrac{3}{2x\sqrt{2+3\ln x}}=\dfrac{3}{2x\,f(x)}$",
  truth=Dx(F16Q15), tag='قاعدة السلسلة مع اللوغاريتم'),
# [9c] 2026 #17 (sqrt x + sqrt y = 5 at a lattice point: the y-intercept of the tangent): use 2 of the second set, the quadratic relation
# x^2 - xy + 2y^2 = 4 at (2, 1) (published: x^2 - xy + y^2 = 7, x^2 + xy = 15, x^3 + y^3, roots); options = values from slips (the x-intercept 8/3,
# the sign of the slope, the product rule forgotten in xy: slope -2)
Q('f16q16', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=4$ عند النقطة $(2,\,1)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'x^{2}-xy+2y^{2}', x**2-x*y+2*y**2)),
  [O('4', 4), O(r'\frac{8}{3}', R(8, 3)), O('-2', -2), O('5', 5)],
  r"$2x-y-x\dfrac{dy}{dx}+4y\dfrac{dy}{dx}=0$ ، وعند $(2,\,1)$: $3+2\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac32$" "\n"
  r"$y-1=-\dfrac32(x-2)$ ، وعند $x=0$: $y=1+3=4$",
  truth=lambda: (lambda m_: 1-2*m_)(imp(x**2-x*y+2*y**2-4, (2, 1))), tag='مماس منحنى علاقة ضمنية'),
# [l4h] E (expected; WB u3-l4 #16: x^2 + xy + y^2 = 7), template 2026 #17: the x-intercepts of 4x^2 + 3xy + 2y^2 = 16 (x = -2, 2), the common slope -8/3
# of the tangents there (published: 2x^2 + 3xy + 2y^2 = 8 -> -4/3; 3x^2 + xy + y^2 = 12 -> -6); options = sign x reciprocal
Q('f16q17', U3[4], 'medium',
  F(r"إذا قطع منحنى العلاقة: $«0»=16$ المحور $x$ في نقطتين، فإنّ ميل المماس لمنحنى العلاقة عند كلٍّ من هاتين النقطتين هو:", (r'4x^{2}+3xy+2y^{2}', 4*x**2+3*x*y+2*y**2)),
  [O(r'-\frac{8}{3}', -R(8, 3)), O(r'\frac{8}{3}', R(8, 3)), O(r'-\frac{3}{8}', -R(3, 8)), O(r'\frac{3}{8}', R(3, 8))],
  r"عند $y=0$: $4x^2=16 \Rightarrow x=\pm2$" "\n"
  r"$8x+3y+3x\dfrac{dy}{dx}+4y\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{8x+3y}{3x+4y}$ ، وعند $(\pm2,\,0)$: $\dfrac{dy}{dx}=-\dfrac{8x}{3x}=-\dfrac83$",
  truth=slope16, tag='مماس منحنى علاقة ضمنية'),
# [l5b] E (expected; WB u3-l5 #7: a plane at a constant height passes over a radar), template 2023 #11: the same right triangle in a new context (the
# published use u3e7q12 is the plane and the radar): a boat on a straight course 5 km from a lighthouse, the distance 13 km growing at 60 km/h -> the
# speed of the boat (figure, top view); options = list (the distance rate itself, the fixed 5 km used instead of x, (D^2)' taken as 2 dD/dt)
Q('f16q18', U3[5], 'medium',
  r"يسير زورق في خطّ مستقيم، وأقرب مسافة بين مساره ومنارة على الشاطئ $5\ \text{km}$ كما في الشكل الآتي. عندما أصبح البُعد بين الزورق والمنارة $13\ \text{km}$ ، كان معدّل تغيّر هذا البُعد $60\ \text{km/h}$ ، فإنّ سرعة الزورق في هذه اللحظة هي:",
  [O('65', 65, units='km/h'), O('60', 60, units='km/h'), O('156', 156, units='km/h'), O('5', 5, units='km/h')],
  r"$D^2=x^2+25$ ، وعند $D=13$: $x=12$" "\n" r"$D\dfrac{dD}{dt}=x\dfrac{dx}{dt} \Rightarrow 13(60)=12\dfrac{dx}{dt} \Rightarrow \dfrac{dx}{dt}=65\ \text{km/h}$",
  truth=lambda: (lambda D0, h0, rate: D0*rate/sqrt(D0**2-h0**2))(13, 5, 60),
  figure=figure('f16q18', fig_boat16(), 3.6, 2.5), tag='معدلات مرتبطة: نظرية فيثاغورس'),
# ---------------- unit 4
# [11n] 2026 #19 (z = 2 + ib, b < 0, |z| = 4 -> -pi/3): z = 6 + ib with b < 0 and |z| = 4 sqrt3 -> trig form (use 1 of the second set: the 4th
# quadrant with the real part given, as the model, but the reference angle pi/6, so not a rescaled model; 2024s #21 is 3 + ik with |z| = 6;
# published 4th quadrant: a - 6i -> -pi/6; paper 13: a - 3i, |z| = 2 sqrt3, the 3rd quadrant); options = sign of the angle (b < 0 ignored) x
# reference angle (pi/6 vs pi/3 from the tangent ratio flipped)
Q('f16q19', U4[1], 'medium',
  F(r"إذا كان: $z=«0»$ ، حيث $b<0$ ، وكان: $|z|=4\sqrt{3}$ ، فإنّ الصورة المثلثية للعدد المركّب $z$ هي:", (r'6+ib', 6+I*b)),
  [O(trig(r'4\sqrt{3}', r'-\frac{\pi}{6}'), pol16(4*sqrt(3), -P/6)), O(trig(r'4\sqrt{3}', r'\frac{\pi}{6}'), pol16(4*sqrt(3), P/6)),
   O(trig(r'4\sqrt{3}', r'-\frac{\pi}{3}'), pol16(4*sqrt(3), -P/3)), O(trig(r'4\sqrt{3}', r'\frac{\pi}{3}'), pol16(4*sqrt(3), P/3))],
  r"$36+b^2=48 \Rightarrow b^2=12 \Rightarrow b=-2\sqrt3$ (لأنّ $b<0$) ، فـ $z=6-2\sqrt3\,i$ في الربع الرابع" "\n"
  r"زاوية الإسناد: $\tan\alpha=\dfrac{2\sqrt3}{6}=\dfrac{1}{\sqrt3} \Rightarrow \alpha=\frac{\pi}{6}$ ، و $\text{Arg}(z)=-\frac{\pi}{6}$",
  truth=lambda: 6+I*[r_ for r_ in solve(36+X**2-48, X) if r_ < 0][0], tag='الصورة المثلثية بشروط', lead=NOTE_I(19, 25)),
# [11g] 2024s #23: z = 6 - 2i, Arg(-1 + ia + z) = pi/4 -> a (published: z = -3 - 7i, c = 8 -> 12; z = -1 + 9i, c = 5 -> -5); options = list as the
# model: imaginary = -real (-3), the real part -1 + 6 taken as 7 (9), a = the real part with the -2i of z forgotten (5)
Q('f16q20', U4[1], 'medium',
  r"إذا كان: $z=6-2i$ ، وكان: $\text{Arg}(-1+ia+z)=\frac{\pi}{4}$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('7', 7), O('-3', -3), O('9', 9), O('5', 5)],
  r"$-1+ia+6-2i=5+(a-2)i$" "\n" r"السعة $\frac{\pi}{4}$: الجزء التخيلي يساوي الحقيقي الموجب: $a-2=5 \Rightarrow a=7$",
  truth=lambda: (lambda e_: [r_ for r_ in solve(im(e_)-re(e_), X) if re(e_).subs(X, r_) > 0][0])(expand(-1+I*X+6-2*I)), tag='السعة الرئيسة'),
# [12F] 2025s #22 (z + k conj(w)): first item of the shared stem, conj(z) + 2w (form 4 of the ten pairs); options = real part x imaginary part from
# the conjugate: not taken (7 + 9i), the real part negated instead (-3 + 9i), both parts negated, i.e. -z (-3 - i)
Q('f16q21', U4[2], 'easy',
  r"ناتج $\bar{z}+2w$ هو:",
  [O('7-i', 7-I), O('7+9i', 7+9*I), O('-3+9i', -3+9*I), O('-3-i', -3-I)],
  r"$\bar z=5-5i$ ، $2w=2+4i$" "\n" r"$\bar z+2w=(5+2)+(-5+4)i=7-i$",
  truth=expand(conjugate(5+5*I)+2*(1+2*I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=5+5i$ ، $w=1+2i$", 21, 22)),
# [12F] 2026 #20-21 (one operation on the shared z, w): second item of the shared stem, z/w (form 4); options = real part (i^2 = -1 vs +1 in the
# numerator: 3 vs -1) x sign of the imaginary part (the conjugate taken of z instead of w gives conj(z) w/|w|^2, the conjugate of the answer)
Q('f16q22', U4[2], 'medium',
  r"ناتج $\dfrac{z}{w}$ بالصورة القياسية هو:",
  [O('3-i', 3-I), O('3+i', 3+I), O('-1-i', -1-I), O('-1+i', -1+I)],
  r"$\dfrac{5+5i}{1+2i}\cdot\dfrac{1-2i}{1-2i}=\dfrac{5-10i+5i-10i^2}{1-4i^2}=\dfrac{15-5i}{5}=3-i$",
  truth=simplify((5+5*I)/(1+2*I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12j2] 2025s #24 (a - 3i of x^2 - 8x + b -> 25): a - 4i is a root of x^2 - 4x + b = 0 -> b (the sum gives a = 2, the product gives b = 20;
# published: a - 2i of x^2 - 10x + b -> 29); options = list (-12 = (4i)^2 taken as +16, 2 = a, 4 = a^2 alone)
Q('f16q23', U4[2], 'medium',
  r"إذا كان: $a-4i$ هو أحد جذور المعادلة: $x^{2}-4x+b=0$ ، حيث $a$ و $b$ عددان حقيقيان، فإنّ قيمة $b$ هي:",
  [O('20', 20), O('-12', -12), O('2', 2), O('4', 4)],
  r"الجذر الآخر $a+4i$ ، والمجموع $2a=4 \Rightarrow a=2$" "\n" r"الضرب: $b=(2-4i)(2+4i)=4+16=20$",
  truth=lambda: (lambda e_: solve([re(e_), im(e_)], [X, Y], dict=True)[0][Y])(expand((X-4*I)**2-4*(X-4*I)+Y)), tag='معادلة تربيعية بمعلومية جذر مركب'),
# [l2a] E (expected; WB u4-l2 #22: |(u - 9i)/(3 + i)| = 5), template 2025 #24: |(u - 24i)/(3 - 4i)| = 5 with u negative -> u (the 7-24-25 triple;
# published: |(u - 8i)/(3 + 4i)| = 2); options = list as the published use (7 = the condition ignored; -25 = the imaginary part ignored;
# -1 = |u - 24i| read as |u - 24|)
Q('f16q24', U4[2], 'medium',
  r"إذا كان: $\left|\dfrac{u-24i}{3-4i}\right|=5$ ، حيث $u$ عدد حقيقي سالب، فإنّ قيمة $u$ هي:",
  [O('-7', -7), O('7', 7), O('-25', -25), O('-1', -1)],
  r"$|3-4i|=5$ ، إذن $|u-24i|=5\times5=25$" "\n" r"$u^2+576=625 \Rightarrow u^2=49 \Rightarrow u=-7$ (لأنّ $u$ سالب)",
  truth=lambda: [r_ for r_ in solve(sqrt(X**2+576)/Abs(3-4*I)-5, X) if r_ < 0][0], tag='إيجاد ثابت بمعلومية المقياس'),
# [l3g] E (expected; WB u4-l3 #15-16: u = -7 + 7i, v = 7 + 7i), template 2023 #25 (a locus in z): circle through O, u = 3 - 3i and v = -3 - 3i (the angle
# uOv is pi/2, so uv is a diameter; the centre -3i lies below the real axis; published: 5 + 5i, 5 - 5i -> |z - 5| = 5); options = centre sign x radius
# vs the diameter
IndexQ('f16q25', U4[3], 'medium',
  r"إذا كانت: $u=3-3i$ ، و $v=-3-3i$ ، فإنّ معادلة الدائرة (بدلالة $z$) التي تمرّ بنقطة الأصل والنقطتين اللتين تُمثّلان العددين $u$ و $v$ هي:",
  [T(r'$|z+3i|=3$', (-3*I, 3)), T(r'$|z-3i|=3$', (3*I, 3)), T(r'$|z+3i|=6$', (-3*I, 6)), T(r'$|z-3i|=6$', (3*I, 6))],
  r"$\text{Arg}(u)=-\frac{\pi}{4}$ ، $\text{Arg}(v)=-\frac{3\pi}{4}$ ، والفرق $\frac{\pi}{2}$ ، فالقطعة بين $u$ و $v$ قطر" "\n"
  r"المركز منتصفها $-3i$ ، ونصف القطر $\frac{|u-v|}{2}=\frac{6}{2}=3$ ، إذن $|z+3i|=3$",
  truth=lambda vals: only(vals, lambda v_: all(same(Abs(p_-v_[0]), v_[1]) for p_ in (0, U16_25, V16_25))), tag='كتابة معادلة محل هندسي'),
]
