"""Full-year mock paper 2, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
A2_, B2_, C2_ = symbols('A B C')                 # f2q3: unknown constants of a decomposition form
FRAC2_3 = (2*x - 3)/(x**3 + 2*x**2 + x)          # f2q3: the denominator is x(x + 1)^2 once factored
N2_ = symbols('N')                               # f2q10: the constant of A(t)
H2_ = symbols('h', positive=True)                # f2q18: height of the flag
F2Q12 = [(0, 2), (1, 5), (5, 3), (7, 3)]         # f2q12: graph of f; x = 3 lies on the piece of slope -1/2
G2Q12 = [(0, 4), (2, 0), (4, 4), (7, 4)]         # f2q12: graph of g; x = 3 lies on the piece of slope 2, g(3) = 2
C2_25 = 1j                                       # f2q25: centre of the disc (radius 2); the dashed line y = -x bisects 2 and -2i
Q2_1 = complex((-1 + math.sqrt(7))/2, (1 - math.sqrt(7))/2)    # f2q25: the line y = -x meets the circle here ...
Q2_2 = complex((-1 - math.sqrt(7))/2, (1 + math.sqrt(7))/2)    # ... and here
R2_25 = both(disk(C2_25, 2), closer(2 + 0j, -2j))
PR2_25 = [('arc', C2_25, 2, False, (cmath.phase(Q2_1 - C2_25), cmath.phase(Q2_2 - C2_25))), ('seg', Q2_1, Q2_2, True)]


def can_form2(form, frac):
    """True when constants A, B, C exist that make the form identically equal to the fraction (f2q3)."""
    eqs = Poly(expand(numer(together(form - frac))), x).all_coeffs()
    return linsolve(eqs, [A2_, B2_, C2_]) != EmptySet


def fig_flag2():
    """a flag raised on a vertical pole from B, watched from A on the ground (2024 #11 style): right angle at B, AB labelled,
    the height h, the sight line dashed, theta at A (f2q18)."""
    def draw(fig, ax):
        from matplotlib.patches import Arc, Polygon
        ax.set_aspect('equal'); ax.axis('off')
        ax.plot([-2.0, 9.3], [0, 0], color='#333333', lw=1.4)
        ax.plot([0, 0], [0, 9.0], color='#555555', lw=2.6, solid_capstyle='round')
        ax.plot(0, 9.15, 'o', color='#555555', ms=5)
        ax.add_patch(Polygon([(0.07, 6.0), (2.1, 6.55), (0.07, 7.1)], closed=True, fc='#d04a1a', ec='#333333', lw=1))
        ax.annotate('', (2.55, 8.0), (2.55, 6.4), arrowprops=dict(arrowstyle='->', color='#333333', lw=1))
        ax.annotate('', (-0.75, 0), (-0.75, 6.0), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(-1.45, 2.8, r'$h$', fontsize=12, color='#1f5fbf')
        ax.plot([8.0, 0.0], [0, 6.0], color='#555555', lw=1.2, ls='--')
        ax.plot([0.45, 0.45, 0.0], [0, 0.45, 0.45], color='#333333', lw=1)
        ax.add_patch(Arc((8.0, 0), 3.0, 3.0, theta1=143.13, theta2=180, color='#d04a1a', lw=1.2))
        ax.text(5.85, 0.35, r'$\theta$', fontsize=12, color='#d04a1a')
        ax.text(4.0, -1.0, r'$12\ \mathrm{m}$', fontsize=10, ha='center')
        ax.plot(8.0, 0, 'o', color='#333333', ms=5); ax.text(7.9, -1.0, r'$A$', fontsize=11)
        ax.plot(0, 0, 'o', color='#333333', ms=4); ax.text(0.15, -1.0, r'$B$', fontsize=11)
        ax.set_xlim(-2.2, 9.5); ax.set_ylim(-1.5, 9.6)
    return draw


A2 = [
# ---------------- unit 1
# [a1] 2026 #1: cubic written x^3 + ax^2 = bx + c, a NEGATIVE integer root given (-5), the other two of opposite signs (quotient x^2 + x - 6;
# second use); options = sign of each root, as the model
Q('f2q1', U1[1], 'easy',
  r"إذا كان $x=-5$ حلًّا للمعادلة: $x^{3}+6x^{2}=x+30$ ، فإنّ لها حلَّين آخرين هما:",
  [O(st('2', '-3'), S_(2, -3), 'set'), O(st('-2', '3'), S_(-2, 3), 'set'), O(st('2', '3'), S_(2, 3), 'set'), O(st('-2', '-3'), S_(-2, -3), 'set')],
  r"$x^3+6x^2-x-30=0$ ، والقسمة التركيبية على $(x+5)$ تعطي: $x^2+x-6$" "\n"
  r"$x^2+x-6=(x+3)(x-2)=0 \Rightarrow x=2,\ x=-3$",
  truth=lambda: other_roots(x**3+6*x**2-x-30, -5), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [d3] E (expected; WB u1-l1 #6), template 2026 #3: a remainder and a factor, built so the REMAINDER on (x - 2) gives a at once (bx^2 - 2bx
# vanishes at x = 2; published: the terms in b cancel at x = 1 and at x = -1), then the factor (x + 1) gives b;
# options = zero of (x + 1) taken as 1 (f(1) = 4 - b) x sign slip when moving the constant
Q('f2q2', U1[1], 'medium',
  F(r"إذا كان باقي قسمة الاقتران: $f(x)=«0»$ على $(x-2)$ يساوي $-3$ ، وكان $(x+1)$ أحد عوامل $f(x)$ ، فإنّ قيمة الثابت $b$ هي:",
    (r'ax^{3}+bx^{2}-2bx+5', a*x**3+b*x**2-2*b*x+5)),
  [O('-2', -2), O('2', 2), O('4', 4), O('-4', -4)],
  r"$f(2)=8a+4b-4b+5=8a+5=-3 \Rightarrow a=-1$" "\n"
  r"$f(-1)=-a+b+2b+5=1+3b+5=0 \Rightarrow 3b=-6 \Rightarrow b=-2$",
  truth=lambda: solve([rem(a*x**3+b*x**2-2*b*x+5, 2)+3, rem(a*x**3+b*x**2-2*b*x+5, -1)], [a, b])[b], tag='نظرية الباقي والعوامل معًا'),
# [p16] E (expected), template 2026 #2: the correct FORM for x^3 + 2x^2 + x = x(x + 1)^2, a repeated factor hidden behind a common factor and a
# perfect square (published: a difference of squares, an irreducible quadratic, the repeated factor written factored in m5q4);
# options = correct, the lower power dropped, the repetition lost, the repetition put on the other factor
IndexQ('f2q3', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل الصورة الصحيحة لتجزئة المقدار النسبي $«0»$ إلى كسور جزئية، حيث $A$ و $B$ و $C$ ثوابت؟", (r'\frac{2x-3}{x^{3}+2x^{2}+x}', FRAC2_3)),
  [O(r'\frac{A}{x}+\frac{B}{x+1}+\frac{C}{(x+1)^{2}}', A2_/x+B2_/(x+1)+C2_/(x+1)**2), O(r'\frac{A}{x}+\frac{B}{(x+1)^{2}}', A2_/x+B2_/(x+1)**2),
   O(r'\frac{A}{x}+\frac{B}{x+1}', A2_/x+B2_/(x+1)), O(r'\frac{A}{x}+\frac{B}{x^{2}}+\frac{C}{x+1}', A2_/x+B2_/x**2+C2_/(x+1))],
  r"$x^3+2x^2+x=x(x^2+2x+1)=x(x+1)^2$ ، فالعامل $(x+1)$ مكرّر مرتين:" "\n"
  r"$\dfrac{A}{x}+\dfrac{B}{x+1}+\dfrac{C}{(x+1)^2}$",
  truth=lambda vals: only(vals, lambda v_: can_form2(v_, FRAC2_3)), tag='تجزئة: الصورة الصحيحة للتجزئة'),
# ---------------- unit 2
# [i1] 2026 #5: simplest form of 2 sin(pi/6 - x) + sqrt3 sin x (the third shape: sin(angle - x) + k sin x, here doubled so the answer is cos x and the
# option set is not the published one; the sin x terms cancel, cos x survives); options = coefficient (2 sin pi/6 vs 2 cos pi/6) x surviving function
Q('f2q4', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'2\sin\left(\frac{\pi}{6}-x\right)+\sqrt{3}\sin x', 2*sin(pi/6-x)+sqrt(3)*sin(x))),
  [O(r'\cos x', cos(x)), O(r'\sqrt{3}\cos x', sqrt(3)*cos(x)), O(r'\sin x', sin(x)), O(r'\sqrt{3}\sin x', sqrt(3)*sin(x))],
  r"$\sin\left(\frac{\pi}{6}-x\right)=\sin\frac{\pi}{6}\cos x-\cos\frac{\pi}{6}\sin x=\frac12\cos x-\frac{\sqrt3}{2}\sin x$" "\n"
  r"$2\left(\frac12\cos x-\frac{\sqrt3}{2}\sin x\right)+\sqrt3\sin x=\cos x-\sqrt3\sin x+\sqrt3\sin x=\cos x$",
  truth=2*sin(pi/6-x)+sqrt(3)*sin(x), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [d2] 2026 #4: cos(theta/2) from cos theta = -17/25, theta in the 3rd quadrant (second use: a negative answer; published -1/8 in u2e6q5, -1/9 in
# the 2nd quadrant in m10q5); options = sign (quadrant of theta/2) x cos/sin formula (1 + cos vs 1 - cos), as the model
Q('f2q5', U2[2], 'medium',
  r"إذا كان: $\pi<\theta<\frac{3\pi}{2}$ ، $\cos\theta=-\frac{17}{25}$ ، فإنّ قيمة $\cos\frac{\theta}{2}$ تساوي:",
  [O(r'-\frac{2}{5}', -R(2, 5)), O(r'\frac{2}{5}', R(2, 5)), O(r'-\frac{\sqrt{21}}{5}', -sqrt(21)/5), O(r'\frac{\sqrt{21}}{5}', sqrt(21)/5)],
  r"$\frac{\pi}{2}<\frac{\theta}{2}<\frac{3\pi}{4}$ (الربع الثاني) فجيب التمام سالب" "\n"
  r"$\cos\frac{\theta}{2}=-\sqrt{\dfrac{1+\cos\theta}{2}}=-\sqrt{\dfrac{8/25}{2}}=-\sqrt{\dfrac{4}{25}}=-\dfrac25$",
  truth=cos((2*pi-acos(-R(17, 25)))/2), tag='نصف الزاوية مع تحديد الربع'),
# [d14] E (expected), template 2026 #4: sin 2x by squaring sin x - cos x = 2/5 (the difference; published: sin x + cos x = 3/4 and the values 1/2, 2/3);
# options = sign ((sin x - cos x)^2 = 1 - sin 2x vs 1 + sin 2x) x sin 2x vs sin x cos x (factor 2)
Q('f2q6', U2[2], 'medium',
  F(r"إذا كان: $«0»=\frac{2}{5}$ ، فإنّ قيمة $\sin 2x$ هي:", (r'\sin x-\cos x', sin(x)-cos(x))),
  [O(r'\frac{21}{25}', R(21, 25)), O(r'-\frac{21}{25}', -R(21, 25)), O(r'\frac{21}{50}', R(21, 50)), O(r'-\frac{21}{50}', -R(21, 50))],
  r"بتربيع الطرفين: $\sin^2x-2\sin x\cos x+\cos^2x=\frac{4}{25}$" "\n"
  r"$1-\sin2x=\frac{4}{25} \Rightarrow \sin2x=\frac{21}{25}$",
  truth=lambda: (lambda sl: 2*sl[0][0]*sl[0][1])(solve([X-Y-R(2, 5), X**2+Y**2-1], [X, Y])), tag='ضعف الزاوية بالتربيع'),
# [e2] 2026 #8: 2 sqrt2 cos x + csc x = 0 -> sin 2x = -sqrt2/2 (second use: cos with csc, on the half-period interval (0, pi); the published
# items are all on (pi, 2 pi)); options = halved or not x sign of sin 2x
Q('f2q7', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $(0,\,\pi)$ هي:", (r'2\sqrt{2}\cos x+\csc x', 2*sqrt(2)*cos(x)+csc(x))),
  [O(st(r'\frac{5\pi}{8}', r'\frac{7\pi}{8}'), S_(5*P/8, 7*P/8), 'set'), O(st(r'\frac{5\pi}{4}', r'\frac{7\pi}{4}'), S_(5*P/4, 7*P/4), 'set'),
   O(st(r'\frac{\pi}{8}', r'\frac{3\pi}{8}'), S_(P/8, 3*P/8), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{3\pi}{4}'), S_(P/4, 3*P/4), 'set')],
  r"نضرب في $\sin x\ne0$: $2\sqrt2\sin x\cos x+1=0 \Rightarrow \sqrt2\sin2x=-1 \Rightarrow \sin2x=-\dfrac{1}{\sqrt2}$" "\n"
  r"$x\in(0,\pi) \Rightarrow 2x\in(0,2\pi)$: $2x=\frac{5\pi}{4},\ \frac{7\pi}{4} \Rightarrow x=\frac{5\pi}{8},\ \frac{7\pi}{8}$",
  truth=lambda: sols(2*sqrt(2)*cos(x)+csc(x), 0, pi, closed_lo=False), tag='معادلة فيها مقلوب نسبة وزاوية مضاعفة'),
# [e17] E (expected), template 2026 #8: the SUM of the solutions (second use) of tan x + sqrt3 = 0 in [0, 2 pi) (tan negative: quadrants 2 and 4;
# published: sqrt3 tan x = 1, 2 sin x = sqrt3, sin^2 x = sin x); options = which pair of quadrants is added (Q1 + Q3 sign slip; Q3 + Q4 as for
# sin; Q2 + Q3 as for cos)
Q('f2q8', U2[3], 'easy',
  F(r"مجموع حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هو:", (r'\tan x+\sqrt{3}', tan(x)+sqrt(3))),
  [O(r'\frac{7\pi}{3}', 7*P/3), O(r'\frac{5\pi}{3}', 5*P/3), O(r'3\pi', 3*P), O(r'2\pi', 2*P)],
  r"$\tan x=-\sqrt3$ ، وزاوية الإسناد $\frac{\pi}{3}$ ، والظل سالب في الربعين الثاني والرابع: $x=\frac{2\pi}{3}$ أو $x=\frac{5\pi}{3}$" "\n"
  r"المجموع: $\frac{2\pi}{3}+\frac{5\pi}{3}=\frac{7\pi}{3}$",
  truth=lambda: Add(*sols(sin(x)+sqrt(3)*cos(x), 0, 2*pi)), tag='مجموع الحلول في فترة'),
# ---------------- unit 3
# [6p] 2026r #10: an expression that collapses by an identity to one reciprocal function, here by the quotient identity (2 cot x sec x = 2 csc x;
# published: 3(1 + cot^2 x) sin x and (sec^2 x - tan^2 x)/sin x, both Pythagorean), then f'(x); options = csc/sec x sign, as the model
Q('f2q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'2\cot x\sec x', 2*cot(x)*sec(x))),
  [O(r'-2\csc x\cot x', -2*csc(x)*cot(x)), O(r'2\csc x\cot x', 2*csc(x)*cot(x)), O(r'2\sec x\tan x', 2*sec(x)*tan(x)), O(r'-2\sec x\tan x', -2*sec(x)*tan(x))],
  r"$2\cot x\sec x=2\cdot\dfrac{\cos x}{\sin x}\cdot\dfrac{1}{\cos x}=\dfrac{2}{\sin x}=2\csc x$" "\n"
  r"$f'(x)=-2\csc x\cot x$",
  truth=Dx(2*cot(x)*sec(x)), tag='مشتقات الاقترانات المثلثية'),
# [6h] 2025s #8: A(t) = N e^(0.1 t), the rate at t = 1/k = 10 given as (5e) -> N; new context: the area of algae on a pond (published: app users,
# bacteria); options = list like the model's (the factor 0.1 forgotten, multiplied by 0.1 instead of dividing, decimal slip: divided by 0.01)
Q('f2q10', U3[1], 'medium',
  F(r"إذا كان الاقتران: $A(t)=«0»$ يُمثّل مساحة الطحالب على سطح بركة بالمتر المربع بعد $t$ يومًا، وكان معدّل نموّ مساحة الطحالب بعد $10$ أيام هو $(5e)\ \text{m}^2$ لكلّ يوم، فإنّ قيمة الثابت $N$ هي:",
    (r'Ne^{0.1\,t}', N2_*exp(t/10))),
  [O('50', 50, units='m^2'), O('5', 5, units='m^2'), O('0.5', R(1, 2), units='m^2'), O('500', 500, units='m^2')],
  r"$A'(t)=0.1Ne^{0.1t}$ ، و $A'(10)=0.1Ne^{1}=0.1Ne$" "\n" r"$0.1Ne=5e \Rightarrow N=\dfrac{5}{0.1}=50\ \text{m}^2$",
  truth=lambda: solve(diff(N2_*exp(t/10), t).subs(t, 10)-5*E, N2_)[0], tag='مشتقة الاقتران الأسي'),
# [7h] 2026 #11: f'' - k f' for e^(4x) + e^(-2x) (third use; the e^(4x) terms cancel); options = sign slip in f'' ((-2)^2 kept negative) x
# sign slip when distributing -4 over f'
Q('f2q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''(x)-4f'(x)$ هي:", (r'e^{4x}+e^{-2x}', exp(4*x)+exp(-2*x))),
  [O(r'12e^{-2x}', 12*exp(-2*x)), O(r'4e^{-2x}', 4*exp(-2*x)), O(r'-4e^{-2x}', -4*exp(-2*x)), O(r'-12e^{-2x}', -12*exp(-2*x))],
  r"$f'(x)=4e^{4x}-2e^{-2x}$ ، $f''(x)=16e^{4x}+4e^{-2x}$" "\n"
  r"$f''(x)-4f'(x)=16e^{4x}+4e^{-2x}-16e^{4x}+8e^{-2x}=12e^{-2x}$",
  truth=(lambda f_: diff(f_, x, 2)-4*diff(f_, x))(exp(4*x)+exp(-2*x)), tag='المشتقات العليا وتراكيبها'),
# [7c2] 2025 #3: two piecewise-linear graphs, u = f + 2/g at 3 (f falling with slope -1/2, g rising with slope 2, g(3) = 2);
# options = sign of the quotient term x the square of g(3) kept or forgotten (m10q16's grid)
Q('f2q12', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $u(x)=f(x)+\dfrac{2}{g(x)}$ ، فإنّ $u'(3)$ هي:",
  [O(r'-\frac{3}{2}', -R(3, 2)), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{5}{2}', -R(5, 2)), O(r'\frac{3}{2}', R(3, 2))],
  r"من الشكل: $f'(3)=-\dfrac12$ ، $g(3)=2$ ، $g'(3)=2$" "\n" r"$u'(3)=f'(3)-\dfrac{2g'(3)}{(g(3))^2}=-\dfrac12-\dfrac{4}{4}=-\dfrac32$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(3)-2*gs(3)/gv(3)**2)(*pw(F2Q12), *pw(G2Q12)),
  figure=figure('f2q12', draw_two(F2Q12, G2Q12, 7, 6, (6.0, 2.3), (5.3, 4.35))), tag='المشتقة من التمثيل البياني'),
# [8f1] 2026 #13: f'(e) of log_3(2 + ln x); here log_2(5 + ln x) at x = e (use 1: a new base and constant; published: log_5(1 + ln x),
# log_2(3 + ln x), log_2(4 + ln x) at e^2; f5q13 has log_5(6 + ln x) at 1); options = e vs 1/e x ln(2^6) vs ln(2^5) (ln e forgotten), as the model
Q('f2q13', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(e)$ هي:", (r'\log_{2}(5+\ln x)', log(5+log(x), 2))),
  [O(r'\frac{1}{e\ln 64}', 1/(E*log(64))), O(r'\frac{1}{e\ln 32}', 1/(E*log(32))), O(r'\frac{e}{\ln 64}', E/log(64)), O(r'\frac{e}{\ln 32}', E/log(32))],
  r"$f'(x)=\dfrac{1}{(5+\ln x)\ln2}\cdot\dfrac1x$" "\n" r"$f'(e)=\dfrac{1}{(5+1)\ln2\cdot e}=\dfrac{1}{e\cdot6\ln2}=\dfrac{1}{e\ln64}$",
  truth=Dx(log(5+log(x), 2)).subs(x, E), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8i] 2025 #10: k^(cot x), f'(5pi/4) = 2 ln(1/27) -> k = 3; here f'(pi/4) = 4 ln(1/2) -> k = 2 (published: k^(cot x) with 8 ln(1/4),
# k^(tan x) with ln 16); options = the factor k^(cot(pi/4)) = k kept or forgotten (2 ln k = 4 ln 2 gives 4) x the minus of (cot x)' kept or
# lost (the model's grid 3, 1/3 with the forgotten factor: 4, 1/4; 1/2 by comparing the form)
IndexQ('f2q14', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ k>0$ ، وكان: $f'\left(\frac{\pi}{4}\right)=4\ln\left(\frac{1}{2}\right)$ ، فإنّ قيمة الثابت $k$ هي:", (r'k^{\cot x}', k**cot(x))),
  [O('2', 2), O('4', 4), O(r'\frac{1}{2}', R(1, 2)), O(r'\frac{1}{4}', R(1, 4))],
  r"$f'(x)=k^{\cot x}\ln k\cdot(-\csc^2x)$ ، و $f'\left(\frac{\pi}{4}\right)=k^{1}\ln k\cdot(-2)=-2k\ln k$" "\n"
  r"$4\ln\frac12=-4\ln2$ ، إذن $-2k\ln k=-4\ln2 \Rightarrow k\ln k=2\ln2 \Rightarrow k=2$",
  truth=lambda vals: only(vals, lambda v_: sympify(v_).is_positive and simplify(Dx(v_**cot(x)).subs(x, pi/4)-4*log(R(1, 2))) == 0),
  tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [8l] 2026r #7: f'(x) of 4x + 2 cos((3x)^2) (published: 2x - 3 cos((2x)^2), 3x + sin(pi x^2)); options = sign of (cos)' x inner derivative 18x vs 6x
# (the chain factor 3 of (3x) lost)
Q('f2q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'4x+2\cos\left((3x)^{2}\right)', 4*x+2*cos((3*x)**2))),
  [O(r'4-36x\sin\left((3x)^{2}\right)', 4-36*x*sin(9*x**2)), O(r'4+36x\sin\left((3x)^{2}\right)', 4+36*x*sin(9*x**2)),
   O(r'4-12x\sin\left((3x)^{2}\right)', 4-12*x*sin(9*x**2)), O(r'4+12x\sin\left((3x)^{2}\right)', 4+12*x*sin(9*x**2))],
  r"$\dfrac{d}{dx}(3x)^2=2(3x)\cdot3=18x$" "\n" r"$f'(x)=4+2\left(-\sin\left((3x)^2\right)\right)(18x)=4-36x\sin\left((3x)^2\right)$",
  truth=Dx(4*x+2*cos((3*x)**2)), tag='قاعدة السلسلة مع الاقترانات المثلثية'),
# [9b1] 2023 #10: d/dx(ln y) for y = x^(cos x) (first use: a trigonometric exponent; paper 1 has x^(e^x); published: x^(x^n), x^(3x), (sin x)^x,
# and dy/dx of x^(sin x)); options = sign of (cos x)' x sign of the product rule
Q('f2q16', U3[4], 'easy',
  F(r"إذا كان: $y=«0»\ ,\ x>0$ ، فإنّ $\dfrac{d}{dx}(\ln y)$ هي:", (r'x^{\cos x}', x**cos(x))),
  [O(r'-\sin x\ln x+\frac{\cos x}{x}', -sin(x)*log(x)+cos(x)/x), O(r'\sin x\ln x+\frac{\cos x}{x}', sin(x)*log(x)+cos(x)/x),
   O(r'-\sin x\ln x-\frac{\cos x}{x}', -sin(x)*log(x)-cos(x)/x), O(r'\sin x\ln x-\frac{\cos x}{x}', sin(x)*log(x)-cos(x)/x)],
  r"$\ln y=\cos x\ln x$" "\n" r"$\dfrac{d}{dx}(\ln y)=-\sin x\ln x+\cos x\cdot\dfrac1x=-\sin x\ln x+\dfrac{\cos x}{x}$",
  truth=Dx(expand_log(log(x**cos(x)), force=True)), tag='الاشتقاق اللوغاريتمي'),
# [l4c] E (expected; WB u3-l4 #4), template 2026 #16: x cos y + y sin x = 0 at (pi, 3pi/2), where cos y and sin x vanish (published: x sin y - y cos x = 0
# at (pi/2, pi)); options = sign (sin 3pi/2 = -1) x reciprocal (the division inverted)
Q('f2q17', U3[4], 'medium',
  F(r"إذا كان: $«0»=0$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $\left(\pi,\,\frac{3\pi}{2}\right)$ هي:", (r'x\cos y+y\sin x', x*cos(y)+y*sin(x))),
  [O(r'\frac{3}{2}', R(3, 2)), O(r'-\frac{3}{2}', -R(3, 2)), O(r'\frac{2}{3}', R(2, 3)), O(r'-\frac{2}{3}', -R(2, 3))],
  r"$\cos y-x\sin y\dfrac{dy}{dx}+\sin x\dfrac{dy}{dx}+y\cos x=0$" "\n"
  r"عند $\left(\pi,\frac{3\pi}{2}\right)$: $0+\pi\dfrac{dy}{dx}+0-\dfrac{3\pi}{2}=0 \Rightarrow \dfrac{dy}{dx}=\dfrac32$",
  truth=imp(x*cos(y)+y*sin(x), (pi, 3*pi/2)), tag='الاشتقاق الضمني عند نقطة'),
# [10f] 2024 #11: a flag raised at a constant speed on a pole, watched from a fixed point (figure), dtheta/dt at a given height, decimals in rad/min;
# new context (published: hot-air balloon, outside lift, rocket, drone); options = list (sec^2 theta forgotten, cos theta instead of cos^2 theta,
# sin^2 theta instead of cos^2 theta)
Q('f2q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي علمًا يُرفع رأسيًّا على سارية من النقطة $B$ بسرعة ثابتة مقدارها $6\ \text{m/min}$ ، ويرصده شخص عند النقطة $A$ التي تبعد $12\ \text{m}$ عن $B$ ، فإنّ معدّل تغيّر زاوية الارتفاع $\theta$ عندما يكون العلم على ارتفاع $9\ \text{m}$ هو:",
  [D('0.32', units='rad/min'), D('0.5', units='rad/min'), D('0.4', units='rad/min'), D('0.18', units='rad/min')],
  r"$\tan\theta=\dfrac{h}{12} \Rightarrow \sec^2\theta\,\dfrac{d\theta}{dt}=\dfrac{1}{12}\cdot\dfrac{dh}{dt}$" "\n"
  r"عند $h=9$: الوتر $15$ ، $\cos\theta=\dfrac{12}{15}=0.8$" "\n" r"$\dfrac{d\theta}{dt}=\dfrac{6}{12}(0.8)^2=0.32\ \text{rad/min}$",
  truth=diff(atan(H2_/12), H2_).subs(H2_, 9)*6,
  figure=figure('f2q18', fig_flag2(), 3.2, 3.0), tag='معدلات مرتبطة: معدل تغير زاوية'),
# ---------------- unit 4
# [11c] 2023 #20: z = 15/k - sqrt11 i, k > 0, |z| = 6 -> the constant k in the fraction (second use; published: 6/k - sqrt7 i, 4/k + sqrt5 i, both k = 2);
# options = list (5 = the value of 15/k, 9 = k^2 not rooted, 1/3 = 15/k = 5 solved upside down)
Q('f2q19', U4[1], 'easy',
  r"إذا كان: $z=\frac{15}{k}-\sqrt{11}\,i\ ,\ k>0$ ، وكان: $|z|=6$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('3', 3), O('5', 5), O('9', 9), O(r'\frac{1}{3}', R(1, 3))],
  r"$|z|^2=\left(\dfrac{15}{k}\right)^2+11=36 \Rightarrow \left(\dfrac{15}{k}\right)^2=25$" "\n" r"$\dfrac{15}{k}=5 \Rightarrow k=3$",
  truth=lambda: [r_ for r_ in solve((15/k)**2+11-36, k) if r_ > 0][0], tag='إيجاد ثابت بمعلومية المقياس', lead=NOTE_I(19, 25)),
# [11q] 2025s #25: |z1 z2| = 116 -> the two values of p in z1 = 20 + pi (|z2| = 4 from sqrt7 - 3i; published: 15 + pi, 9 + pi, 8 + pi, and |z1/z2| with 12 + pi);
# options = +-k pairs (no squaring: 29 - 20; |z2|; |z1|), as the model
Q('f2q20', U4[1], 'medium',
  r"إذا كان: $z_1=20+pi$ ، و $z_2=\sqrt{7}-3i$ ، وكان: $|z_1z_2|=116$ ، فإنّ القيمتين المُمكنتين للثابت $p$ هما:",
  [O(r'\pm 21', S_(21, -21), 'set'), O(r'\pm 9', S_(9, -9), 'set'), O(r'\pm 4', S_(4, -4), 'set'), O(r'\pm 29', S_(29, -29), 'set')],
  r"$|z_2|=\sqrt{7+9}=4$ ، و $|z_1z_2|=|z_1||z_2|=116 \Rightarrow |z_1|=29$" "\n" r"$400+p^2=841 \Rightarrow p^2=441 \Rightarrow p=\pm21$",
  truth=lambda: FiniteSet(*solve(4*sqrt(400+X**2)-116, X)), tag='إيجاد ثابت بمعلومية المقياس'),
# [12F] 2026 #21 (the product zw): first item of the shared stem, z conj(w) (form 5 of the ten pairs); options = real part (i^2 = -1 vs +1) x sign of the
# imaginary part (the conjugate taken of z instead of w gives conj(z) w, the conjugate of the answer)
Q('f2q21', U4[2], 'easy',
  r"ناتج $z\overline{w}$ هو:",
  [O('5-14i', 5-14*I), O('5+14i', 5+14*I), O('11-14i', 11-14*I), O('11+14i', 11+14*I)],
  r"$\overline{w}=4-i$" "\n" r"$z\overline{w}=(2-3i)(4-i)=8-2i-12i+3i^2=8-14i-3=5-14i$",
  truth=expand((2-3*I)*conjugate(4+I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=2-3i$ ، $w=4+i$", 21, 22)),
# [12F] 2026 #20 (z + iw + k): second item of the shared stem, z - iw + 2 (form 5); options = real part (i^2 = -1 vs +1 in iw) x imaginary part
# (the minus distributed on 4i or not), as the model
Q('f2q22', U4[2], 'medium',
  r"ناتج $z-iw+2$ هو:",
  [O('5-7i', 5-7*I), O('3-7i', 3-7*I), O('5+i', 5+I), O('3+i', 3+I)],
  r"$iw=i(4+i)=4i+i^2=-1+4i$" "\n" r"$z-iw+2=2-3i+1-4i+2=5-7i$",
  truth=expand(2-3*I-I*(4+I)+2), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12b1] 2023 #22: the product of two numbers in trig form with unlike denominators (pi/8 and 3 pi/4; published products pi/9 + 2 pi/9, quotients);
# options = moduli multiplied vs added x arguments added vs subtracted (pi/8 - 3 pi/4 = -5 pi/8)
Q('f2q23', U4[2], 'easy',
  F(r"إذا كان: $z_1=«0»$ ، $z_2=«1»$ ، فإنّ $z_1z_2$ هو:",
    (r'5\left(\cos\frac{\pi}{8}+i\sin\frac{\pi}{8}\right)', pol(5, P/8)), (r'2\left(\cos\frac{3\pi}{4}+i\sin\frac{3\pi}{4}\right)', pol(2, 3*P/4))),
  [O(trig('10', r'\frac{7\pi}{8}'), pol(10, 7*P/8)), O(trig('10', r'-\frac{5\pi}{8}'), pol(10, -5*P/8)),
   O(trig('7', r'\frac{7\pi}{8}'), pol(7, 7*P/8)), O(trig('7', r'-\frac{5\pi}{8}'), pol(7, -5*P/8))],
  r"عند الضرب نضرب المقياسين: $5\times2=10$ ، ونجمع السعتين: $\frac{\pi}{8}+\frac{3\pi}{4}=\frac{\pi}{8}+\frac{6\pi}{8}=\frac{7\pi}{8}$",
  truth=pol(5, P/8)*pol(2, 3*P/4), tag='الضرب والقسمة بالصورة المثلثية'),
# [12c] 2024 #24: a + i sqrt5 (a > 0) is a square root of 1 + 2i sqrt30 -> a = sqrt6 (second use; published: a - i sqrt3 of 2 - 2i sqrt15, a - i sqrt2 of
# 1 - 2i sqrt6); options = same-kind surds (sqrt5 dropped from 2a sqrt5 = 2 sqrt30; multiplied by sqrt5 instead of divided; the given sqrt5 itself)
Q('f2q24', U4[2], 'medium',
  r"إذا كان: $a+i\sqrt{5}$ ، $a>0$ هو أحد الجذرين التربيعيين للعدد المركّب $1+2i\sqrt{30}$ ، فإنّ قيمة الثابت الحقيقي $a$ هي:",
  [O(r'\sqrt{6}', sqrt(6)), O(r'\sqrt{30}', sqrt(30)), O(r'5\sqrt{6}', 5*sqrt(6)), O(r'\sqrt{5}', sqrt(5))],
  r"$(a+i\sqrt5)^2=a^2-5+2a\sqrt5\,i=1+2\sqrt{30}\,i$" "\n"
  r"الجزء التخيلي: $2a\sqrt5=2\sqrt{30} \Rightarrow a=\dfrac{\sqrt{30}}{\sqrt5}=\sqrt6$ (ويتحقّق الحقيقي: $6-5=1$)",
  truth=lambda: [r_ for r_ in solve(im(expand((X+I*sqrt(5))**2))-2*sqrt(30), X) if expand((r_+I*sqrt(5))**2) == expand(1+2*sqrt(30)*I)][0],
  tag='الجذور التربيعية للعدد المركب'),
# [l3d] E (expected; WB u4-l3 #17), template 2026 #25: disc |z - i| <= 2 (solid, centred on the imaginary axis) cut by the dashed perpendicular bisector
# of 2 and -2i (the line y = -x; published: centre 1 on the real axis, bisector of 0 and 2 + 2i); options = centre sign x which boundary is strict
IndexQ('f2q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z-i|\le2$ ، $|z-2|<|z+2i|$', R2_25),
   T(r'$|z-i|<2$ ، $|z-2|\le|z+2i|$', both(disk(C2_25, 2, strict=True), nearer(2 + 0j, -2j))),
   T(r'$|z+i|\le2$ ، $|z-2|<|z+2i|$', both(disk(-C2_25, 2), closer(2 + 0j, -2j))),
   T(r'$|z+i|<2$ ، $|z-2|\le|z+2i|$', both(disk(-C2_25, 2, strict=True), nearer(2 + 0j, -2j)))],
  r"الدائرة متصلة، مركزها $(0,1)$ ونصف قطرها $2$: $|z-i|\le2$" "\n"
  r"المستقيم المتقطّع $y=-x$ هو العمود المنصّف للقطعة بين $2$ و $-2i$ ، والمنطقة في جهة العدد $2$: $|z-2|<|z+2i|$",
  truth=region_truth(R2_25, PR2_25, 4), figure=figure('f2q25', fig_region2(R2_25, PR2_25, 4, marks=((C2_25, ''),)), 3.4, 3.4),
  tag='منطقة في المستوى المركب من الشكل'),
]
