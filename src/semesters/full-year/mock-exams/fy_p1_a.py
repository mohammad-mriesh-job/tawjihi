"""Full-year mock paper 1, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F1Q14 = [(0, 4), (2, 6), (5, 0), (6, 2)]         # f1q14: graph of f; x = 3 lies on the falling piece of slope -2, f(3) = 4
F1Q15 = sqrt(1 - log(x))                         # f1q15: f(x)
V1_25 = -2 + 0j                                  # f1q25: vertex of the wedge (the disc is centred at O)
R1_25 = both(disk(0j, 4), sector(V1_25, -math.pi/4, math.pi/4, hi_open=True))
PR1_25 = [('arc', 0j, 4, False, (0.0, 2*math.pi)), ('seg', V1_25, V1_25 + 6.3*cmath.exp(-1j*math.pi/4), False),
          ('seg', V1_25, V1_25 + 6.3*cmath.exp(1j*math.pi/4), True), ('open', V1_25)]


class OptF1(O):
    """option written with f(x) (f1q15): f(x) stands for the function of the stem."""
    def parsed(self):
        return parse_tex(self.tex.replace('f(x)', r'\Phi '), {'Phi': F1Q15})


def fig_pool1():
    """round swimming pool (2026 #18 style, a wide cylinder): the depth on the right, the base diameter below, water up to
    a level h (f1q18)."""
    def draw(fig, ax):
        from matplotlib.patches import Ellipse
        ax.set_aspect('equal'); ax.axis('off')
        W, H, e_ = 6.4, 2.3, 1.1
        wl = 0.5*H
        ax.plot([-W/2, -W/2], [0, H], color='#333333', lw=1.6); ax.plot([W/2, W/2], [0, H], color='#333333', lw=1.6)
        ax.add_patch(Ellipse((0, H), W, e_, fill=False, color='#333333', lw=1.4))
        ax.fill_between([-W/2, W/2], [0, 0], [wl, wl], color='#9cc3ef', alpha=0.8, lw=0)
        ax.add_patch(Ellipse((0, wl), W, e_, color='#7fb0e6'))
        ax.add_patch(Ellipse((0, 0), W, e_, color='#9cc3ef', ec='#333333', lw=1.4))
        ax.annotate('', (W/2 + 0.55, 0), (W/2 + 0.55, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(W/2 + 0.7, H/2 - 0.12, r'$2\ \mathrm{m}$', fontsize=10)
        ax.annotate('', (-W/2, -1.05), (W/2, -1.05), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(0, -1.62, r'$10\ \mathrm{m}$', fontsize=10, ha='center')
        ax.annotate('', (-W/2 - 0.5, 0), (-W/2 - 0.5, wl), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(-W/2 - 0.68, wl/2 - 0.12, r'$h$', fontsize=12, color='#1f5fbf', ha='right')
        ax.set_xlim(-W/2 - 1.3, W/2 + 1.9); ax.set_ylim(-1.9, H + 0.8)
    return draw


A1 = [
# ---------------- unit 1
# [b3] E (expected; book «طريقة الجدول»), template 2026 #3: synthetic-division table printed in the stem; the unknown is the CONSTANT TERM k,
# the product under it is blank and the remainder is given (published uses: a middle coefficient, u1e4q4; the remainder with the zero unknown, u1e9q4);
# options = sign of the product (-2)(-2) x subtraction reversed (k = 4 - 9)
Q('f1q1', U1[1], 'medium',
  F(r"إذا كان الجدول الآتي يُمثِّل القسمة التركيبية لكثير الحدود: $f(x)=«0»$ على $(x+2)$: $$\begin{array}{r|rrrr}-2 & 3 & 5 & -4 & k\\ & \downarrow & -6 & 2 & \square\\ \hline & 3 & -1 & -2 & 9\end{array}$$ فإنّ قيمة الثابت $k$ هي:",
    (r'3x^{3}+5x^{2}-4x+k', 3*x**3+5*x**2-4*x+k)),
  [O('5', 5), O('13', 13), O('-5', -5), O('-13', -13)],
  r"العدد الناقص ناتج ضرب الصفر $-2$ في العدد $-2$ من السطر الأخير: $\square=(-2)(-2)=4$" "\n"
  r"والباقي $9$ مجموع العددين فوقه: $k+4=9 \Rightarrow k=5$",
  truth=lambda: solve(rem(3*x**3+5*x**2-4*x+k, -2)-9, k)[0], tag='إكمال جدول القسمة التركيبية'),
# [c3] 2026 #3: quartic with one unknown p, equal remainders on (x - 1) and (x + 3) -> p (published divisors: (x - 1, x + 2), (x - 2, x + 1), (x - 3, x + 2));
# options = sign x magnitude (4p = -32 not divided), as the model
Q('f1q2', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-1)$ مساويًا لباقي قسمته على $(x+3)$ ، فإنّ قيمة الثابت $p$ هي:", (r'x^{4}+4x^{3}+px+5', x**4+4*x**3+p*x+5)),
  [O('-8', -8), O('8', 8), O('-32', -32), O('32', 32)],
  r"$f(1)=1+4+p+5=p+10$ ، $f(-3)=81-108-3p+5=-22-3p$" "\n"
  r"$p+10=-22-3p \Rightarrow 4p=-32 \Rightarrow p=-8$",
  truth=lambda: solve(rem(x**4+4*x**3+p*x+5, 1)-rem(x**4+4*x**3+p*x+5, -3), p)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [p15] E (expected), template 2026 #2: unknowns in the numerator, (ax + b)/((x - 2)(x + 1)) = 3/(x - 2) + 4/(x + 1) -> a + b
# (published uses: b asked, all plus; a + b with a subtracted fraction); options = each numerator multiplied by its own denominator (7x - 2) x b read without its sign
Q('f1q3', U1[2], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، حيث $a,\ b$ ثابتان، فإنّ قيمة $a+b$ هي:", (r'\frac{ax+b}{(x-2)(x+1)}', (a*x+b)/((x-2)*(x+1))), (r'\frac{3}{x-2}+\frac{4}{x+1}', 3/(x-2)+4/(x+1))),
  [O('2', 2), O('12', 12), O('5', 5), O('9', 9)],
  r"بتوحيد المقامين: $3(x+1)+4(x-2)=3x+3+4x-8=7x-5$" "\n"
  r"إذن $a=7$ و $b=-5$ ، و $a+b=2$",
  truth=lambda: (lambda s_: s_[a]+s_[b])(solve(Poly(a*x+b-3*(x+1)-4*(x-2), x).all_coeffs(), [a, b])), tag='إيجاد ثوابت في التجزئة'),
# ---------------- unit 2
# [i2] 2026 #6: which is equivalent, here cos x/(1 - sin^2 x) (Pythagorean identity -> cancel -> one reciprocal function, sec x: use 1 of the
# three new uses sec, csc, cot); options = the reciprocal named wrongly (csc x), the fraction inverted when cancelling (cos x), the square of
# the identity dropped (cos x / cos x = 1)
Q('f1q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\cos x}{1-\sin^{2}x}', cos(x)/(1-sin(x)**2))),
  [O(r'\sec x', sec(x)), O(r'\csc x', csc(x)), O(r'\cos x', cos(x)), O('1', 1)],
  r"$1-\sin^2x=\cos^2x$ ، إذن: $\dfrac{\cos x}{1-\sin^2x}=\dfrac{\cos x}{\cos^2x}=\dfrac{1}{\cos x}=\sec x$",
  truth=cos(x)/(1-sin(x)**2), tag='المتطابقات الأساسية'),
# [i7] E (expected; WB u2-l1 #12), template 2026 #5: exact value of tan(7 pi/12) = tan(pi/3 + pi/4) by the sum formula (second use: the tan form in radians;
# published: cos 165 deg, sin 345 deg, tan(11 pi/12)); options = sign (the denominator 1 - 3 = -2) x sum vs difference formula (2 - sqrt3 = tan(pi/12))
Q('f1q5', U2[1], 'easy',
  F(r"القيمة الدقيقة لـ $«0»$ هي:", (r'\tan\frac{7\pi}{12}', tan(7*pi/12))),
  [O(r'-2-\sqrt{3}', -2-sqrt(3)), O(r'2+\sqrt{3}', 2+sqrt(3)), O(r'2-\sqrt{3}', 2-sqrt(3)), O(r'\sqrt{3}-2', sqrt(3)-2)],
  r"$\tan\dfrac{7\pi}{12}=\tan\left(\dfrac{\pi}{3}+\dfrac{\pi}{4}\right)=\dfrac{\sqrt3+1}{1-\sqrt3}$" "\n"
  r"$\dfrac{(\sqrt3+1)(1+\sqrt3)}{(1-\sqrt3)(1+\sqrt3)}=\dfrac{4+2\sqrt3}{-2}=-2-\sqrt3$",
  truth=tan(7*pi/12), tag='قيم دقيقة بمتطابقات المجموع والفرق'),
# [d1] 2026 #4: tan(theta/2) from cos theta = -12/13, theta in the 2nd quadrant (theta/2 in the 1st: positive); options = sign (quadrant of theta/2) x reciprocal
Q('f1q6', U2[2], 'medium',
  r"إذا كان: $\frac{\pi}{2}<\theta<\pi$ ، $\cos\theta=-\frac{12}{13}$ ، فإنّ قيمة $\tan\frac{\theta}{2}$ تساوي:",
  [O('5', 5), O('-5', -5), O(r'\frac{1}{5}', R(1, 5)), O(r'-\frac{1}{5}', -R(1, 5))],
  r"$\frac{\pi}{4}<\frac{\theta}{2}<\frac{\pi}{2}$ (الربع الأول) فالظل موجب" "\n"
  r"$\tan\frac{\theta}{2}=\sqrt{\dfrac{1-\cos\theta}{1+\cos\theta}}=\sqrt{\dfrac{25/13}{1/13}}=\sqrt{25}=5$",
  truth=tan(acos(-R(12, 13))/2), tag='نصف الزاوية مع تحديد الربع'),
# [e5] E (expected; WB u2-l3 #5), template 2026 #8: sqrt3 sin 2x + cos 2x = 0 -> tan 2x = -1/sqrt3 in (0, pi) (published: 3x with tan 3x = -sqrt3 and the
# number of solutions of tan 3x = 1/sqrt3); options = halved or not x sign of tan 2x
Q('f1q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $(0,\,\pi)$ هي:", (r'\sqrt{3}\sin 2x+\cos 2x', sqrt(3)*sin(2*x)+cos(2*x))),
  [O(st(r'\frac{5\pi}{12}', r'\frac{11\pi}{12}'), S_(5*P/12, 11*P/12), 'set'), O(st(r'\frac{5\pi}{6}', r'\frac{11\pi}{6}'), S_(5*P/6, 11*P/6), 'set'),
   O(st(r'\frac{\pi}{12}', r'\frac{7\pi}{12}'), S_(P/12, 7*P/12), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{7\pi}{6}'), S_(P/6, 7*P/6), 'set')],
  r"نقسم على $\cos2x\ne0$: $\sqrt3\tan2x=-1 \Rightarrow \tan2x=-\dfrac{1}{\sqrt3}$" "\n"
  r"$x\in(0,\pi) \Rightarrow 2x\in(0,2\pi)$: $2x=\frac{5\pi}{6},\ \frac{11\pi}{6} \Rightarrow x=\frac{5\pi}{12},\ \frac{11\pi}{12}$",
  truth=lambda: sols(sqrt(3)*sin(2*x)+cos(2*x), 0, pi, closed_lo=False), tag='معادلة بزاوية مضاعفة في فترة'),
# [e17] E (expected), template 2026 #7: the number of solutions (first use) of sin x cos x = 0 in the CLOSED interval [0, 2 pi] (zero product, quadrantal angles);
# options = small integers (4 = x = 2 pi not counted; 3 = sin x = 0 only; 2 = cos x = 0 only)
Q('f1q8', U2[3], 'easy',
  F(r"عدد حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi]$ هو:", (r'\sin x\cos x', sin(x)*cos(x))),
  [O('5', 5), O('4', 4), O('3', 3), O('2', 2)],
  r"$\sin x=0 \Rightarrow x=0,\ \pi,\ 2\pi$ ، أو $\cos x=0 \Rightarrow x=\frac{\pi}{2},\ \frac{3\pi}{2}$" "\n"
  r"عدد الحلول في الفترة المغلقة $[0,\,2\pi]$ هو $3+2=5$",
  truth=lambda: len(sols(sin(x)*cos(x), 0, 2*pi, closed_hi=True)), tag='عدد الحلول في فترة مغلقة'),
# ---------------- unit 3
# [6a5] 2025s #6 (cot pi x at 1/4) / 2024s #6 (3 cot 2x at pi/6): k cot(pi x) at 1/6; options = sign of (cot)' x chain factor pi kept or dropped, as 2025s #6
Q('f1q9', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{1}{6}\right)$ هي:", (r'3\cot(\pi x)', 3*cot(pi*x))),
  [O(r'-12\pi', -12*pi), O(r'12\pi', 12*pi), O('-12', -12), O('12', 12)],
  r"$f'(x)=-3\pi\csc^2(\pi x)$" "\n"
  r"$\csc\frac{\pi}{6}=2$ ، إذن $f'\left(\frac16\right)=-3\pi(4)=-12\pi$",
  truth=Dx(3*cot(pi*x)).subs(x, R(1, 6)), tag='مشتقات الاقترانات المثلثية'),
# [6j1] 2023 #3: instants of rest of a cubic s(t), v = 0 has integer roots (1 and 6); options = pairs of times (the zero t = 7/2 of a(t) mixed in,
# as the model; 2, 3 = factors of 6 with the wrong sum when factoring t^2 - 7t + 6)
Q('f1q10', U3[1], 'easy',
  F(r"يُمثّل الاقتران: $s(t)=«0»$ ، $t\ge0$ موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. ما قيم $t$ بالثواني التي يكون عندها الجسم في حالة سكون لحظي؟", (r'2t^{3}-21t^{2}+36t', 2*t**3-21*t**2+36*t)),
  [O(r'1,\ 6', S_(1, 6), 'set'), O(r'1,\ \frac{7}{2}', S_(1, R(7, 2)), 'set'), O(r'\frac{7}{2},\ 6', S_(R(7, 2), 6), 'set'), O(r'2,\ 3', S_(2, 3), 'set')],
  r"$v(t)=6t^2-42t+36=6(t-1)(t-6)$" "\n" r"$v(t)=0 \Rightarrow t=1,\ t=6$",
  truth=lambda: FiniteSet(*solve(diff(2*t**3-21*t**2+36*t, t), t)), tag='الحركة: اتجاه الحركة والسكون'),
# [l2c] E (expected; WB u3-l2 #13), template 2023 #7: the point of a horizontal tangent of a quotient (x^2 - 4)/(x^2 + 2), one point as the book's x^2/(x^2 + 1)
# (published: two points of x/(x^2 + 9)); options = points (sign of y, a zero of f instead of f', y taken from f' = 0)
Q('f1q11', U3[2], 'medium',
  F(r"النقطة التي يكون عندها لمنحنى الاقتران: $f(x)=«0»$ مماس أفقي هي:", (r'\frac{x^{2}-4}{x^{2}+2}', (x**2-4)/(x**2+2))),
  [O(r'(0,\,-2)', Tuple(0, -2), 'tuple'), O(r'(0,\,2)', Tuple(0, 2), 'tuple'), O(r'(2,\,0)', Tuple(2, 0), 'tuple'), O(r'(0,\,0)', Tuple(0, 0), 'tuple')],
  r"$f'(x)=\dfrac{2x(x^2+2)-(x^2-4)(2x)}{(x^2+2)^2}=\dfrac{12x}{(x^2+2)^2}$" "\n"
  r"$f'(x)=0 \Rightarrow x=0$ ، و $f(0)=\dfrac{-4}{2}=-2$ ، فالنقطة $(0,\,-2)$",
  truth=lambda: (lambda r_: Tuple(r_, ((x**2-4)/(x**2+2)).subs(x, r_)))(*solve(Dx((x**2-4)/(x**2+2)), x)), tag='نقاط المماس الأفقي'),
# [l2b] E (expected; WB u3-l2 #21: a rectangle with length 6t + 5 and width sqrt t), template 2026 #12 (rate of change in context, units in the options):
# a parallelogram with base 4t + 6 and height sqrt t at t = 9 (the published use is a rectangle at t = 4); options = list (the 1/2 of the root lost, each term of the product rule alone)
Q('f1q12', U3[2], 'medium',
  F(r"يُعطى طول قاعدة متوازي أضلاع بالمقدار $«0»$ ، ويُعطى ارتفاعه بالمقدار $«1»$ ، حيث $t$ الزمن بالثواني، والأبعاد بالسنتيمترات، فإنّ معدّل تغيّر مساحة متوازي الأضلاع بالنسبة إلى الزمن عندما $t=9$ هو:", (r'4t+6', 4*t+6), (r'\sqrt{t}', sqrt(t))),
  [O('19', 19, units='cm^2/s'), O('26', 26, units='cm^2/s'), O('12', 12, units='cm^2/s'), O('7', 7, units='cm^2/s')],
  r"$A=(4t+6)\sqrt t \Rightarrow A'(t)=4\sqrt t+(4t+6)\cdot\dfrac{1}{2\sqrt t}$" "\n"
  r"$A'(9)=4(3)+\dfrac{42}{6}=12+7=19\ \text{cm}^2\text{/s}$",
  truth=diff((4*t+6)*sqrt(t), t).subs(t, 9), tag='معدل التغير في سياق حياتي'),
# [8d2] 2023 #8: parametric x = 3 sin^2 t, y = 2 cos^2 t, dy/dx constant (sin^2 + cos^2 = 1; the model and the published use have tan^2/sec^2 and cot^2/csc^2);
# options = list (sign of (cos^2 t)', the inner derivative dropped in dx/dt, in both derivatives), two constants and two functions of t as the model
Q('f1q13', U3[3], 'medium',
  F(r"إذا كان: $x=«0»\ ,\ y=«1»\ ,\ 0<t<\frac{\pi}{2}$ ، فإنّ مشتقة المعادلة الوسيطية $\dfrac{dy}{dx}$ هي:", (r'3\sin^{2}t', 3*sin(t)**2), (r'2\cos^{2}t', 2*cos(t)**2)),
  [O(r'-\frac{2}{3}', -R(2, 3)), O(r'\frac{2}{3}', R(2, 3)), O(r'-\frac{2}{3}\cos t', -2*cos(t)/3), O(r'\frac{2}{3}\cot t', 2*cot(t)/3)],
  r"$\dfrac{dx}{dt}=6\sin t\cos t$ ، و $\dfrac{dy}{dt}=-4\cos t\sin t$" "\n"
  r"$\dfrac{dy}{dx}=\dfrac{-4\sin t\cos t}{6\sin t\cos t}=-\dfrac23$",
  truth=diff(2*cos(t)**2, t)/diff(3*sin(t)**2, t), tag='مشتقة المعادلات الوسيطية'),
# [8k3] E (expected: chain rule from one graph), template 2026 #14: h = sqrt(f(x)) from a piecewise-linear graph (figure; the published use has f(x^2));
# options = sign of the slope x the 2 of the root's derivative kept or lost
Q('f1q14', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$. إذا كان: $h(x)=\sqrt{f(x)}$ ، فإنّ $h'(3)$ هي:",
  [O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{2}', R(1, 2)), O('-1', -1), O('1', 1)],
  r"$h'(x)=\dfrac{f'(x)}{2\sqrt{f(x)}}$ ، ومن الشكل: $f(3)=4$ ، $f'(3)=-2$ (ميل القطعة من $(2,6)$ إلى $(5,0)$)" "\n"
  r"$h'(3)=\dfrac{-2}{2\sqrt4}=-\dfrac12$",
  truth=lambda: (lambda fv, fs: fs(3)/(2*sqrt(fv(3))))(*pw(F1Q14)),
  figure=figure('f1q14', fig_one(F1Q14, (0, 6), (0, 6), (3.9, 4.4)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [8b] 2023 #6: f'(x) of sqrt(1 - ln x) written through f(x) (published: sqrt(6 + ln x), sqrt(2 ln x)); options = sign of the inner derivative x the derivative of ln x inverted
Q('f1q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ 0<x<e$ ، فإنّ $f'(x)$ هي:", (r'\sqrt{1-\ln x}', F1Q15)),
  [OptF1(r'-\frac{1}{2x\,f(x)}', -1/(2*x*F1Q15)), OptF1(r'\frac{1}{2x\,f(x)}', 1/(2*x*F1Q15)), OptF1(r'-\frac{x}{2f(x)}', -x/(2*F1Q15)), OptF1(r'\frac{x}{2f(x)}', x/(2*F1Q15))],
  r"$f'(x)=\dfrac{1}{2\sqrt{1-\ln x}}\cdot\left(-\dfrac1x\right)=-\dfrac{1}{2x\sqrt{1-\ln x}}=-\dfrac{1}{2x\,f(x)}$",
  truth=Dx(F1Q15), tag='قاعدة السلسلة مع اللوغاريتم'),
# [9a3] 2024 #9: y^2 = ln(xy) at a point; here the quotient y^2 = ln(x/y) at (e, 1) (the published uses are y^3 and y^4 = ln(xy)): the same steps
# with ln(x/y) = ln x - ln y; options = y'/y kept (collected with the right or the wrong sign) x ln y differentiated without dy/dx (1/y = 1, either sign)
Q('f1q16', U3[4], 'medium',
  F(r"إذا كانت: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(e,\,1)$ هي:", (r'y^{2}', y**2), (r'\ln\left(\frac{x}{y}\right)', log(x/y))),
  [O(r'\frac{1}{3e}', 1/(3*E)), O(r'\frac{1}{e}', 1/E), O(r'\frac{1-e}{2e}', (1-E)/(2*E)), O(r'\frac{1+e}{2e}', (1+E)/(2*E))],
  r"$\ln\left(\dfrac{x}{y}\right)=\ln x-\ln y$ ، فباشتقاق الطرفين: $2y\dfrac{dy}{dx}=\dfrac1x-\dfrac1y\dfrac{dy}{dx}$" "\n"
  r"عند $(e,\,1)$: $2y'=\dfrac1e-y' \Rightarrow 3y'=\dfrac1e \Rightarrow y'=\dfrac{1}{3e}$",
  truth=imp(y**2-log(x/y), (E, 1)), tag='الاشتقاق الضمني عند نقطة'),
# [9b1] 2023 #10: d/dx(ln y) for a variable base and exponent, here y = x^(e^x) (published: x^(x^n), x^(3x), (sin x)^x); options = sign of the product rule x the factor e^x of the second term kept or lost
Q('f1q17', U3[4], 'easy',
  F(r"إذا كان: $y=«0»\ ,\ x>0$ ، فإنّ $\dfrac{d}{dx}(\ln y)$ هي:", (r'x^{e^{x}}', x**exp(x))),
  [O(r'e^{x}\left(\ln x+\frac{1}{x}\right)', exp(x)*(log(x)+1/x)), O(r'e^{x}\left(\ln x-\frac{1}{x}\right)', exp(x)*(log(x)-1/x)),
   O(r'e^{x}\ln x+\frac{1}{x}', exp(x)*log(x)+1/x), O(r'e^{x}\ln x-\frac{1}{x}', exp(x)*log(x)-1/x)],
  r"$\ln y=e^x\ln x$" "\n" r"$\dfrac{d}{dx}(\ln y)=e^x\ln x+e^x\cdot\dfrac1x=e^x\left(\ln x+\dfrac1x\right)$",
  truth=Dx(exp(x)*log(x)), tag='الاشتقاق اللوغاريتمي'),
# [10h] 2026 #18: a round swimming pool (figure with depth and diameter) filled in L/min, constant dh/dt in m/min;
# options = L -> m^3 conversion done or not x base area pi r^2 vs the depth used instead of r^2, as the model
Q('f1q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي مسبحًا أسطوانيَّ الشكل، عمقه $2\ \text{m}$ ، وطول قُطر قاعدته $10\ \text{m}$. مُلئ المسبح بالماء بمعدّل $250\ \text{L/min}$ ، فإنّ معدّل تغيّر ارتفاع الماء في المسبح عند أيّ لحظة هو:",
  [O(r'\frac{1}{100\pi}', 1/(100*pi), units='m/min'), O(r'\frac{1}{8\pi}', 1/(8*pi), units='m/min'), O(r'\frac{10}{\pi}', 10/pi, units='m/min'), O(r'\frac{125}{\pi}', 125/pi, units='m/min')],
  r"$250\ \text{L/min}=0.25\ \text{m}^3\text{/min}$ ، و $r=5\ \text{m}$" "\n"
  r"$V=\pi r^2h=25\pi h \Rightarrow 0.25=25\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=\dfrac{1}{100\pi}\ \text{m/min}$",
  truth=R(250, 1000)/(pi*R(10, 2)**2),
  figure=figure('f1q18', fig_pool1(), 3.4, 2.5), tag='معدلات مرتبطة مع تحويل الوحدات'),
# ---------------- unit 4
# [11c] 2024 #19: z = c + ai with |z| given -> the positive a, here with a surd real part (-sqrt5, the answer an integer; published: c = -2, c = 2);
# options = 2 x 2 value grid: (-sqrt5)^2 = 5 vs -5 under the root (4 vs 14) x root taken or forgotten
Q('f1q19', U4[1], 'easy',
  F(r"إذا كان: $z=«0»$ ، حيث $|z|=3$ ، فإنّ القيمة الموجبة للثابت $a$ هي:", (r'-\sqrt{5}+ai', -sqrt(5)+a*I)),
  [O('2', 2), O('4', 4), O(r'\sqrt{14}', sqrt(14)), O('14', 14)],
  r"$|z|=\sqrt{(-\sqrt5)^2+a^2}=3 \Rightarrow 5+a^2=9$" "\n" r"$a^2=4 \Rightarrow a=2$ (القيمة الموجبة)",
  truth=lambda: [r_ for r_ in solve(5+X**2-9, X) if r_ > 0][0], tag='إيجاد ثابت بمعلومية المقياس', lead=NOTE_I(19, 25)),
# [11g] 2025 #20 (second use; the first use is 2024s #23): z = alpha + bi, Arg(c + di + kz) = pi/2 -> alpha (the real part is zero, the imaginary part positive;
# the model and the published use have -pi/2); options = sign x the factor k not divided out, as the model
Q('f1q20', U4[1], 'medium',
  r"إذا كان: $z=\alpha+5i$ ، وكان: $\text{Arg}(12-3i+2z)=\frac{\pi}{2}$ ، فإنّ قيمة الثابت $\alpha$ هي:",
  [O('-6', -6), O('6', 6), O('-12', -12), O('12', 12)],
  r"$12-3i+2(\alpha+5i)=(12+2\alpha)+7i$" "\n"
  r"السعة $\frac{\pi}{2}$ تعني أنّ الجزء الحقيقي صفر (والتخيلي $7$ موجب): $12+2\alpha=0 \Rightarrow \alpha=-6$",
  truth=lambda: [r_ for r_ in solve(re(expand(12-3*I+2*(X+5*I))), X) if im(expand(12-3*I+2*(r_+5*I))) > 0][0], tag='السعة الرئيسة'),
# [11o] 2026 #24: smaller angle between two numbers in the 1st and 3rd quadrants (difference of the arguments below pi; first of three new quadrant pairs);
# options = the sizes subtracted, Arg z2 taken in the 4th quadrant, |Arg z2| alone (as the model's 3 pi/4)
Q('f1q21', U4[1], 'medium',
  r"إذا كان: $z_1=2+2i$ ، $z_2=-\sqrt{3}-3i$ ، فإنّ قياس الزاوية الصغرى المحصورة بين $z_1$ و $z_2$ هو:",
  [O(r'\frac{11\pi}{12}', 11*P/12), O(r'\frac{5\pi}{12}', 5*P/12), O(r'\frac{7\pi}{12}', 7*P/12), O(r'\frac{2\pi}{3}', 2*P/3)],
  r"$\text{Arg}(z_1)=\frac{\pi}{4}$ (الربع الأول) ، $\text{Arg}(z_2)=-\pi+\frac{\pi}{3}=-\frac{2\pi}{3}$ (الربع الثالث)" "\n"
  r"الزاوية الصغرى: $\frac{\pi}{4}-\left(-\frac{2\pi}{3}\right)=\frac{11\pi}{12}$ (وهي أقل من $\pi$)",
  truth=smaller_angle(2+2*I, -sqrt(3)-3*I), tag='الزاوية بين عددين مركبين'),
# [12F] 2025s #19 ((a + bi)/(ki)): first item of the shared stem, (z + w)/(2i) (form 10 of the ten pairs); options = sign of the real part x sign of the imaginary part,
# as the model (the denominator 2i^2 = -2 taken as 2; i^2 = +1 in the numerator; both)
Q('f1q22', U4[2], 'easy',
  r"ناتج $\dfrac{z+w}{2i}$ بالصورة القياسية هو:",
  [O('-2-3i', -2-3*I), O('2+3i', 2+3*I), O('2-3i', 2-3*I), O('-2+3i', -2+3*I)],
  r"$z+w=6-4i$" "\n" r"$\dfrac{6-4i}{2i}\cdot\dfrac{i}{i}=\dfrac{6i-4i^2}{2i^2}=\dfrac{4+6i}{-2}=-2-3i$",
  truth=expand((4+I+2-5*I)/(2*I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=4+i$ ، $w=2-5i$", 22, 23)),
# [12F] 2026 #20 (z + iw + k): second item of the shared stem, z^2 - iw (form 10); options = real part (i^2 = -1 vs +1 in iw) x imaginary part (the minus distributed on 2i or not), as the model
Q('f1q23', U4[2], 'medium',
  r"ناتج $z^{2}-iw$ هو:",
  [O('10+6i', 10+6*I), O('20+6i', 20+6*I), O('10+10i', 10+10*I), O('20+10i', 20+10*I)],
  r"$z^2=16+8i+i^2=15+8i$ ، $iw=2i-5i^2=5+2i$" "\n" r"$z^2-iw=15+8i-5-2i=10+6i$",
  truth=expand((4+I)**2-I*(2-5*I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12c] 2023 #23: a + 6i is a square root of -35 - 12i -> a (first use; the other use is 2024 #24); options = sign (a^2 = 1 alone gives +-1) x 1 vs 6 (a confused with the given imaginary part), as the model
Q('f1q24', U4[2], 'medium',
  r"إذا كان: $a+6i$ هو أحد الجذرين التربيعيين للعدد المركّب $-35-12i$ ، فإنّ قيمة الثابت الحقيقي $a$ هي:",
  [O('-1', -1), O('1', 1), O('-6', -6), O('6', 6)],
  r"$(a+6i)^2=a^2-36+12ai=-35-12i$" "\n" r"الجزء التخيلي: $12a=-12 \Rightarrow a=-1$ (ويتحقّق الجزء الحقيقي: $1-36=-35$)",
  truth=lambda: [r_ for r_ in solve(im(expand((X+6*I)**2))+12, X) if expand((r_+6*I)**2) == -35-12*I][0], tag='الجذور التربيعية للعدد المركب'),
# [13f] 2026 #25: disc |z| <= 4 (solid, centred at O as the model) cut by a wedge from the real point -2, the ray at pi/4 dashed (first use; two slanted rays,
# the model and the published use have a vertical ray); options = vertex sign x which ray is strict
IndexQ('f1q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z|\le4$ ، $-\frac{\pi}{4}\le\text{Arg}(z+2)<\frac{\pi}{4}$', R1_25),
   T(r'$|z|\le4$ ، $-\frac{\pi}{4}<\text{Arg}(z+2)\le\frac{\pi}{4}$', both(disk(0j, 4), sector(V1_25, -math.pi/4, math.pi/4, lo_open=True))),
   T(r'$|z|\le4$ ، $-\frac{\pi}{4}\le\text{Arg}(z-2)<\frac{\pi}{4}$', both(disk(0j, 4), sector(-V1_25, -math.pi/4, math.pi/4, hi_open=True))),
   T(r'$|z|\le4$ ، $-\frac{\pi}{4}<\text{Arg}(z-2)\le\frac{\pi}{4}$', both(disk(0j, 4), sector(-V1_25, -math.pi/4, math.pi/4, lo_open=True)))],
  r"الدائرة متصلة، مركزها الأصل ونصف قطرها $4$: $|z|\le4$" "\n"
  r"الشعاعان يبدآن من $(-2,0)$ أي العدد $-2$: $\text{Arg}(z+2)$ ؛ السفلي ($-\frac{\pi}{4}$) متصل: $-\frac{\pi}{4}\le$ ، والعلوي ($\frac{\pi}{4}$) متقطّع: $<\frac{\pi}{4}$",
  truth=region_truth(R1_25, PR1_25, 5), figure=figure('f1q25', fig_region2(R1_25, PR1_25, 5), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
