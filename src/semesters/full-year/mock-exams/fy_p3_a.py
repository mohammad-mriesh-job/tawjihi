"""Full-year mock paper 3, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F3Q11 = [(0, 4), (2, 0), (4, 6), (6, 6)]         # f3q11: graph of f; x = 3 lies on the rising piece of slope 3, f(3) = 3
G3Q11 = [(0, 5), (2, 2), (5, 2), (6, 5)]         # f3q11: graph of g; horizontal on (2, 5): g(3) = 2, g'(3) = 0
V3_25, TH3_25 = 2j, -3*math.pi/4                 # f3q25: vertex (0, 2) and direction of the ray
PR3_25 = [('seg', V3_25, V3_25 + 9.0*cmath.exp(1j*TH3_25), False), ('open', V3_25)]
LNA3 = Symbol('lna3')                            # f3q13: ln a


def _pz3(c_, lead_):
    """possible rational zeros +-p/q (p | constant term, q | leading coefficient) (f3q1)."""
    ps = [d for d in range(1, abs(c_) + 1) if abs(c_) % d == 0]
    qs = [d for d in range(1, abs(lead_) + 1) if abs(lead_) % d == 0]
    return {s_*R(p_, q_) for p_ in ps for q_ in qs for s_ in (1, -1)}


def fig_milk3():
    """upright cylindrical milk vessel (2026 #18 style): the height on the right, the base diameter below, milk up to a
    level h (f3q18)."""
    def draw(fig, ax):
        from matplotlib.patches import Ellipse
        ax.set_aspect('equal'); ax.axis('off')
        W, H, e_ = 4.0, 3.0, 0.9
        wl = 0.55*H
        ax.plot([-W/2, -W/2], [0, H], color='#333333', lw=1.6); ax.plot([W/2, W/2], [0, H], color='#333333', lw=1.6)
        ax.add_patch(Ellipse((0, H), W, e_, fill=False, color='#333333', lw=1.4))
        ax.fill_between([-W/2, W/2], [0, 0], [wl, wl], color='#e9dfc2', alpha=0.95, lw=0)
        ax.add_patch(Ellipse((0, wl), W, e_, color='#f6f0dd', ec='#b8a97f', lw=0.8))
        ax.add_patch(Ellipse((0, 0), W, e_, color='#e9dfc2', ec='#333333', lw=1.4))
        ax.annotate('', (W/2 + 0.45, 0), (W/2 + 0.45, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(W/2 + 0.6, H/2 - 0.1, r'$3\ \mathrm{m}$', fontsize=10)
        ax.annotate('', (-W/2, -0.85), (W/2, -0.85), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(0, -1.38, r'$4\ \mathrm{m}$', fontsize=10, ha='center')
        ax.annotate('', (-W/2 - 0.42, 0), (-W/2 - 0.42, wl), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(-W/2 - 0.58, wl/2 - 0.12, r'$h$', fontsize=12, color='#1f5fbf', ha='right')
        ax.set_xlim(-W/2 - 1.2, W/2 + 1.7); ax.set_ylim(-1.65, H + 0.7)
    return draw


def fig_ray3():
    """the ray Arg(z - 2i) = -3pi/4: open vertex on the imaginary axis, dashed reference line to the right, arrowhead
    (2026r #23 style; f3q25)."""
    def draw(fig, ax):
        complex_axes(ax, 4)
        tip_ = V3_25 + 5.6*cmath.exp(1j*TH3_25)
        ax.plot([V3_25.real, 3.7], [V3_25.imag, V3_25.imag], color='#777777', lw=1.1, ls='--')
        ax.annotate('', (tip_.real, tip_.imag), (V3_25.real, V3_25.imag),
                    arrowprops=dict(arrowstyle='-|>', color=LINE, lw=1.8, shrinkA=0, shrinkB=0, mutation_scale=12))
        ax.plot(V3_25.real, V3_25.imag, 'o', mfc='white', mec=LINE, ms=6, zorder=5)
        ax.set_xlim(-4, 4); ax.set_ylim(-4, 4)
    return draw


A3 = [
# ---------------- unit 1
# [a9] E (expected), template 2026 #2 «أيُّ الآتية»: which value is NOT a possible rational zero (first use: p/q swapped), leading coefficient 4 and
# constant -7 (published: leading 5 «not», leading 2 «is»); options = p/q swapped (the answer), its swap 7/4, a negative zero (the +- forgotten), a unit fraction
IndexQ('f3q1', U1[1], 'easy',
  F(r"أيُّ الآتية ليس من الأصفار النسبية المُحتملة للاقتران: $f(x)=«0»$ ؟", (r'4x^{3}+3x^{2}-x-7', 4*x**3+3*x**2-x-7)),
  [O(r'\frac{4}{7}', R(4, 7)), O(r'\frac{7}{4}', R(7, 4)), O(r'-\frac{7}{2}', -R(7, 2)), O(r'-\frac{1}{4}', -R(1, 4))],
  r"$p$ من عوامل الحدّ الثابت $-7$: $1,\ 7$ ، و $q$ من عوامل المعامل الرئيس $4$: $1,\ 2,\ 4$" "\n"
  r"الأصفار النسبية المحتملة: $\pm1,\ \pm7,\ \pm\frac12,\ \pm\frac72,\ \pm\frac14,\ \pm\frac74$ ، و $\frac47$ ليس منها.",
  truth=lambda vals: only(vals, lambda v_: sympify(v_) not in _pz3(-7, 4)), tag='الأصفار النسبية المحتملة'),
# [c5] E (expected; WB u1-l1 #4), template 2026 #3: the remainder on (x + 3) is 4 -> the constant a of the x-term (published: (x + 2), remainder -1);
# options = zero sign (x = 3 used: a = -10) x sign of a (-3a = 24 divided as +3), as the published use
Q('f3q2', U1[1], 'easy',
  F(r"إذا كان باقي قسمة الاقتران: $f(x)=«0»$ على $(x+3)$ يساوي $4$ ، فإنّ قيمة الثابت $a$ هي:", (r'x^{3}+x^{2}+ax-2', x**3+x**2+a*x-2)),
  [O('-8', -8), O('8', 8), O('-10', -10), O('10', 10)],
  r"بنظرية الباقي: الباقي هو $f(-3)=-27+9-3a-2=-20-3a$" "\n"
  r"$-20-3a=4 \Rightarrow -3a=24 \Rightarrow a=-8$",
  truth=lambda: solve(rem(x**3+x**2+a*x-2, -3)-4, a)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [p8] E (expected; WB u1-l2 #2), template 2026 #2: x(x - 3)^2 type, which decomposition (first use; published: x(x - 2)^2 decomposition, x(x + 1)^2 constant C),
# here A negative; options = sign of the pair A, B ((0 - 3)^2 taken as -9) x not dividing by x = 3 at the squared term (C = 6)
Q('f3q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{5x-9}{x(x-3)^{2}}', (5*x-9)/(x*(x-3)**2))),
  [O(r'-\frac{1}{x}+\frac{1}{x-3}+\frac{2}{(x-3)^{2}}', -1/x+1/(x-3)+2/(x-3)**2), O(r'\frac{1}{x}-\frac{1}{x-3}+\frac{2}{(x-3)^{2}}', 1/x-1/(x-3)+2/(x-3)**2),
   O(r'-\frac{1}{x}+\frac{1}{x-3}+\frac{6}{(x-3)^{2}}', -1/x+1/(x-3)+6/(x-3)**2), O(r'\frac{1}{x}-\frac{1}{x-3}+\frac{6}{(x-3)^{2}}', 1/x-1/(x-3)+6/(x-3)**2)],
  r"$\dfrac{5x-9}{x(x-3)^2}=\dfrac{A}{x}+\dfrac{B}{x-3}+\dfrac{C}{(x-3)^2}$ ، عند $x=0$: $A=\dfrac{-9}{9}=-1$ ، وعند $x=3$: $C=\dfrac{6}{3}=2$" "\n"
  r"معامل $x^2$ في البسط صفر: $A+B=0 \Rightarrow B=1$",
  truth=(5*x-9)/(x*(x-3)**2), tag='تجزئة: عامل خطي مكرر'),
# ---------------- unit 2
# [i1] 2026 #5: simplest form, shape 1 of the three uses: sin(x + angle) + k cos x, the cos x terms cancel; here the angle 2pi/3 (pi/6 and pi/3 are
# published in both signs: u2e4q1, m1q6, m9q6); options = sign of cos(2pi/3) (2nd quadrant) x its value (reference angle pi/3 vs pi/6)
Q('f3q4', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\sin\left(x+\frac{2\pi}{3}\right)-\frac{\sqrt{3}}{2}\cos x', sin(x+2*P/3)-sqrt(3)/2*cos(x))),
  [O(r'-\frac{1}{2}\sin x', -sin(x)/2), O(r'\frac{1}{2}\sin x', sin(x)/2), O(r'-\frac{\sqrt{3}}{2}\sin x', -sqrt(3)/2*sin(x)), O(r'\frac{\sqrt{3}}{2}\sin x', sqrt(3)/2*sin(x))],
  r"$\sin\left(x+\frac{2\pi}{3}\right)=\sin x\cos\frac{2\pi}{3}+\cos x\sin\frac{2\pi}{3}=-\frac12\sin x+\frac{\sqrt3}{2}\cos x$" "\n"
  r"بطرح $\frac{\sqrt3}{2}\cos x$ يُحذف حدّا $\cos x$ ويبقى: $-\frac12\sin x$",
  truth=sin(x+2*P/3)-sqrt(3)/2*cos(x), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [i5] E (expected; WB u2-l1 #3), template 2026 #5: a Pythagorean identity in the numerator over a square -> one squared function; here (1 + tan^2 x)/tan^2 x
# -> csc^2 x (the book's (sec^2 x - 1)/sec^2 x would repeat the option set of the published csc form u2e5q2; published also (1 + sin x)/(1 + csc x));
# options = list: the «+ 1» lost after splitting (cot^2 x), fraction inverted (sin^2 x), csc and sec mixed up at the last step (sec^2 x)
Q('f3q5', U2[1], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{1+\tan^{2}x}{\tan^{2}x}', (1+tan(x)**2)/tan(x)**2)),
  [O(r'\csc^{2}x', csc(x)**2), O(r'\cot^{2}x', cot(x)**2), O(r'\sin^{2}x', sin(x)**2), O(r'\sec^{2}x', sec(x)**2)],
  r"$1+\tan^2x=\sec^2x$ ، إذن: $\dfrac{1+\tan^2x}{\tan^2x}=\dfrac{\sec^2x}{\tan^2x}=\dfrac{1}{\cos^2x}\cdot\dfrac{\cos^2x}{\sin^2x}=\dfrac{1}{\sin^2x}=\csc^2x$",
  truth=(1+tan(x)**2)/tan(x)**2, tag='المتطابقات الأساسية'),
# [d7] E (expected; WB u2-l2 #4), template 2026 #5: exact value of 2 tan a/(1 - tan^2 a) = tan 2a with a = 3pi/8, 2a = 3pi/4 (published: 105 deg in this form,
# 5pi/12 with sin a cos a, 165 deg with cos^2 a - sin^2 a; the pi/12 family would repeat the option set of u2e10q7);
# options = sign (quadrant of 2a) x tan 2a vs the expression taken for sin 2a or cos 2a (sqrt2/2, -sqrt2/2)
Q('f3q6', U2[2], 'easy',
  F(r"قيمة المقدار: $«0»$ هي:", (r'\dfrac{2\tan\frac{3\pi}{8}}{1-\tan^{2}\frac{3\pi}{8}}', 2*tan(3*P/8)/(1-tan(3*P/8)**2))),
  [O('-1', -1), O('1', 1), O(r'\frac{\sqrt{2}}{2}', sqrt(2)/2), O(r'-\frac{\sqrt{2}}{2}', -sqrt(2)/2)],
  r"المقدار هو $\tan2a$ حيث $a=\frac{3\pi}{8}$ ، أي $\tan\frac{3\pi}{4}$" "\n"
  r"$\frac{3\pi}{4}$ في الربع الثاني (الظل سالب) وزاوية إسنادها $\frac{\pi}{4}$: $\tan\frac{3\pi}{4}=-1$",
  truth=2*tan(3*P/8)/(1-tan(3*P/8)**2), tag='قيم دقيقة بمتطابقات ضعف الزاوية'),
# [e1] 2026 #7: quadratic in cos x (use 1 of 3), (cos x - 4)(cos x - 1) = 0, cos x = 4 rejected, single answer x = 0 (published cos uses:
# cos^2 x + 4 cos x + 3, cos^2 x + 2 cos x - 3); options = the four quadrantal angles (pi = sign slip in the factors, pi/2 and 3pi/2 = sin x = +-1)
Q('f3q7', U2[3], 'easy',
  F(r"حلّ المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هو:", (r'\cos^{2}x-5\cos x+4', cos(x)**2-5*cos(x)+4)),
  [O(st('0'), S_(0), 'set'), O(st(r'\pi'), S_(P), 'set'), O(st(r'\frac{\pi}{2}'), S_(P/2), 'set'), O(st(r'\frac{3\pi}{2}'), S_(3*P/2), 'set')],
  r"$(\cos x-4)(\cos x-1)=0$ ، و $\cos x=4$ مرفوض لأنّ $-1\le\cos x\le1$" "\n"
  r"$\cos x=1 \Rightarrow x=0$ (ولا يدخل $2\pi$ في الفترة)",
  truth=lambda: sols(cos(x)**2-5*cos(x)+4, 0, 2*pi), tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
# [e22] E (expected), template 2026 #7: use 2, cos 2x with cos x: cos 2x - 3 cos x = 1 -> (2 cos x + 1)(cos x - 2) = 0, cos x = 2 rejected (published use 1:
# cos 2x - 5 sin x = 3); options = list: sign of cos x (pi/3, 5pi/3), quadrants of sin instead of cos (III, IV), reference angle pi/6 instead of pi/3 (5pi/6, 7pi/6)
Q('f3q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=1$ في الفترة $[0,\,2\pi)$ هي:", (r'\cos 2x-3\cos x', cos(2*x)-3*cos(x))),
  [O(st(r'\frac{2\pi}{3}', r'\frac{4\pi}{3}'), S_(2*P/3, 4*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 5*P/3), 'set'),
   O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set'), O(st(r'\frac{5\pi}{6}', r'\frac{7\pi}{6}'), S_(5*P/6, 7*P/6), 'set')],
  r"$\cos2x=2\cos^2x-1$ ، فتصبح المعادلة: $2\cos^2x-3\cos x-2=0$ ، أي $(2\cos x+1)(\cos x-2)=0$" "\n"
  r"$\cos x=2$ مرفوض، و $\cos x=-\frac12 \Rightarrow x=\frac{2\pi}{3},\ \frac{4\pi}{3}$",
  truth=lambda: sols(cos(2*x)-3*cos(x)-1, 0, 2*pi), tag='معادلة باستعمال متطابقة ضعف الزاوية'),
# ---------------- unit 3
# [6f3] 2026r #2: slope of the normal for a ln x + b/x at x = 1, here b negative (7 ln x - 3/x; published: 5 ln x + 12/x at 1, 3 ln x - 6/x at 2);
# options = tangent vs normal x sign, as the model
Q('f3q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، فإنّ ميل العمودي على المماس لمنحنى الاقتران $f(x)$ عندما $x=1$ هو:", (r'7\ln x-\frac{3}{x}', 7*log(x)-3/x)),
  [O(r'-\frac{1}{10}', -R(1, 10)), O(r'\frac{1}{10}', R(1, 10)), O('10', 10), O('-10', -10)],
  r"$f'(x)=\dfrac{7}{x}+\dfrac{3}{x^2}$ ، $f'(1)=7+3=10$ (ميل المماس)" "\n" r"ميل العمودي هو $-\dfrac{1}{10}$",
  truth=-1/Dx(7*log(x)-3/x).subs(x, 1), tag='معادلة العمودي على المماس'),
# [7e2] 2025s #4 (plant height t^2/(4 + t^2) at t = 1): new context, the mass of a salt crystal growing in a salt solution, 8t^2/(t^2 + 3) at t = 1,
# units in the options; options = list (plus instead of minus in the quotient rule 5, second term of the numerator dropped 4, denominator not squared 12)
Q('f3q10', U3[2], 'medium',
  F(r"إذا أمكن التعبير عن كتلة بلورة ملح تنمو في محلول ملحي بالاقتران: $M(t)=«0»$ ، حيث $M$ الكتلة بالغرامات، و $t$ الزمن بالساعات بعد بدء التجربة، فإنّ معدّل تغيّر كتلة البلورة بالنسبة إلى الزمن عندما $t=1$ هو:",
    (r'\frac{8t^{2}}{t^{2}+3}', 8*t**2/(t**2+3))),
  [O('3', 3, units='g/h'), O('5', 5, units='g/h'), O('4', 4, units='g/h'), O('12', 12, units='g/h')],
  r"$M'(t)=\dfrac{16t(t^2+3)-8t^2(2t)}{(t^2+3)^2}=\dfrac{48t}{(t^2+3)^2}$" "\n" r"$M'(1)=\dfrac{48}{16}=3\ \text{g/h}$",
  truth=diff(8*t**2/(t**2+3), t).subs(t, 1), tag='معدل التغير في سياق حياتي'),
# [7c5] 2026r #3: h = f/(g + 3) from two piecewise-linear graphs, g horizontal at x = 3 (published: f/(g + 2) at 2, f/g twice); here a positive answer;
# options = sign (numerator order) x magnitude (the 3 forgotten in the denominator: f'(3)/g(3) = 3/2)
Q('f3q11', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=\dfrac{f(x)}{g(x)+3}$ ، فإنّ $h'(3)$ هي:",
  [O(r'\frac{3}{5}', R(3, 5)), O(r'-\frac{3}{5}', -R(3, 5)), O(r'\frac{3}{2}', R(3, 2)), O(r'-\frac{3}{2}', -R(3, 2))],
  r"من الشكل: $f(3)=3$ ، $f'(3)=3$ ، $g(3)=2$ ، $g'(3)=0$" "\n"
  r"$h'(3)=\dfrac{f'(3)\big(g(3)+3\big)-f(3)g'(3)}{\big(g(3)+3\big)^2}=\dfrac{3(5)-3(0)}{25}=\dfrac35$",
  truth=lambda: (lambda fv, fs, gv, gs: (fs(3)*(gv(3)+3)-fv(3)*gs(3))/(gv(3)+3)**2)(*pw(F3Q11), *pw(G3Q11)),
  figure=figure('f3q11', draw_two(F3Q11, G3Q11, 6, 6, (4.3, 6.25), (0.2, 5.3)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [7a] 2023 #2: f'(x) of a linear factor times cos x, here (a - x) cos x = (2 - x) cos x (published: (x - 3) cos x, e^x(cos x - sin x)), the answer written
# -cos x + (x - 2) sin x; options = (cos x)' = +sin x x (2 - x)' = +1, both sign slips of the product rule
Q('f3q12', U3[2], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'(2-x)\cos x', (2-x)*cos(x))),
  [O(r'-\cos x+(x-2)\sin x', -cos(x)+(x-2)*sin(x)), O(r'-\cos x+(2-x)\sin x', -cos(x)+(2-x)*sin(x)),
   O(r'\cos x+(x-2)\sin x', cos(x)+(x-2)*sin(x)), O(r'\cos x+(2-x)\sin x', cos(x)+(2-x)*sin(x))],
  r"$f'(x)=(2-x)'\cos x+(2-x)(\cos x)'=(-1)\cos x+(2-x)(-\sin x)$" "\n" r"$=-\cos x+(x-2)\sin x$",
  truth=Dx((2-x)*cos(x)), tag='مشتقة الضرب'),
# [8c2] 2024 #7: a^(quadratic) whose exponent vanishes at x0 = 4, f'(4) given -> a = e^2; here the exponent 4x - x^2 has u'(4) = -4 and f'(4) = -8 is negative
# (published: x^2 - 2x, x^2 - 3x with positive values); options = chain factor kept/dropped x sign of the exponent, as the model
Q('f3q13', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ قيمة الثابت $a$ التي تجعل $f'(4)=-8$ هي:", (r'a^{(4x-x^{2})}', a**(4*x-x**2))),
  [O(r'e^{2}', exp(2)), O(r'e^{-2}', exp(-2)), O(r'e^{-8}', exp(-8)), O(r'e^{8}', exp(8))],
  r"$f'(x)=a^{4x-x^2}\cdot\ln a\cdot(4-2x)$ ، وعند $x=4$: $a^{0}=1$ و $4-2(4)=-4$" "\n"
  r"$-4\ln a=-8 \Rightarrow \ln a=2 \Rightarrow a=e^{2}$",
  truth=lambda: exp(solve(diff(exp(LNA3*(4*x-x**2)), x).subs(x, 4)+8, LNA3)[0]), tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [l3c] E (expected; WB u3-l3 #18), template 2026 #17: ellipse with numbers, y-intercept of the tangent at t = pi/4, here x = 2 sin t, y = 5 cos t
# (published: x = 3 cos t, y = 4 sin t); options = values from the tangent line (the x-intercept 2 sqrt2, the y of the point, 0 = the slope's sign)
Q('f3q14', U3[3], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى المعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، $0\le t\le2\pi$ عندما $t=\frac{\pi}{4}$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:",
    (r'2\sin t', 2*sin(t)), (r'5\cos t', 5*cos(t))),
  [O(r'5\sqrt{2}', 5*sqrt(2)), O(r'2\sqrt{2}', 2*sqrt(2)), O(r'\frac{5\sqrt{2}}{2}', 5*sqrt(2)/2), O('0', 0)],
  r"عند $t=\frac{\pi}{4}$: النقطة $\left(\sqrt2,\ \frac{5\sqrt2}{2}\right)$ ، والميل $\dfrac{dy}{dx}=\dfrac{-5\sin t}{2\cos t}=-\dfrac52$" "\n"
  r"المقطع $y$: $\frac{5\sqrt2}{2}-\left(-\frac52\right)\sqrt2=\frac{5\sqrt2}{2}+\frac{5\sqrt2}{2}=5\sqrt2$",
  truth=lambda: (lambda m_: 5*cos(P/4)-m_*2*sin(P/4))((diff(5*cos(t), t)/diff(2*sin(t), t)).subs(t, P/4)), tag='مماس منحنى وسيطي'),
# [l3f] E (expected; WB u3-l3 #16-17), template 2026 #9 (trig derivative + identity): the cos form cos^3 x - 3 cos x, f' simplifies to 3 sin^3 x
# (published: 6 sin x - 2 sin^3 x -> 6 cos^3 x); options = power (the factor sin x lost when factoring) x sign ((cos x)' = +sin x)
Q('f3q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'\cos^{3}x-3\cos x', cos(x)**3-3*cos(x))),
  [O(r'3\sin^{3}x', 3*sin(x)**3), O(r'-3\sin^{3}x', -3*sin(x)**3), O(r'3\sin^{2}x', 3*sin(x)**2), O(r'-3\sin^{2}x', -3*sin(x)**2)],
  r"$f'(x)=3\cos^2x\,(-\sin x)+3\sin x=3\sin x\,(1-\cos^2x)$" "\n" r"$=3\sin x\cdot\sin^2x=3\sin^3x$",
  truth=Dx(cos(x)**3-3*cos(x)), tag='قاعدة السلسلة مع الاقترانات المثلثية'),
# [9a2] 2023 #9: y^2 = k sin(c e^(ln x)) at a point, simplify e^(ln x) first; here sin and the point (1, 2) (published: 2 cos(pi/6 e^(ln x)) at (2, 1));
# options = sign ((sin)' taken as -cos) x cos vs sin value at pi/6
Q('f3q16', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ ميل المماس لمنحنى العلاقة عند النقطة $(1,\,2)$ هو:", (r'y^{2}', y**2), (r'8\sin\left(\frac{\pi}{6}e^{\ln x}\right)', 8*sin(P/6*exp(log(x))))),
  [O(r'\frac{\pi\sqrt{3}}{6}', P*sqrt(3)/6), O(r'-\frac{\pi\sqrt{3}}{6}', -P*sqrt(3)/6), O(r'\frac{\pi}{6}', P/6), O(r'-\frac{\pi}{6}', -P/6)],
  r"$e^{\ln x}=x$ ، فالعلاقة: $y^2=8\sin\frac{\pi x}{6}$ ، وباشتقاق الطرفين: $2y\dfrac{dy}{dx}=\frac{8\pi}{6}\cos\frac{\pi x}{6}$" "\n"
  r"عند $(1,\,2)$: $4\dfrac{dy}{dx}=\frac{4\pi}{3}\cdot\frac{\sqrt3}{2}=\frac{2\pi\sqrt3}{3} \Rightarrow \dfrac{dy}{dx}=\frac{\pi\sqrt3}{6}$",
  truth=imp(y**2-8*sin(P*x/6), (1, 2)), tag='الاشتقاق الضمني عند نقطة'),
# [9c] 2026 #17: use 3 of 3, y-intercept of the tangent to a simple relation without radicals, x^2 + xy = 15 at the lattice point (3, 2)
# (published: sqrt x + sqrt y, 1/x + 1/y, cube roots, x^2 - xy + y^2, x^3 + y^3); options = values from slips (the x-intercept 15/4, -m x1 without y1 = 8, the slope's sign -6)
Q('f3q17', U3[4], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى العلاقة: $«0»=15$ عند النقطة $(3,\,2)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'x^{2}+xy', x**2+x*y)),
  [O('10', 10), O(r'\frac{15}{4}', R(15, 4)), O('8', 8), O('-6', -6)],
  r"$2x+y+x\dfrac{dy}{dx}=0$ ، وعند $(3,\,2)$: $6+2+3\dfrac{dy}{dx}=0 \Rightarrow m=-\dfrac83$" "\n"
  r"المقطع $y$: $2-\left(-\dfrac83\right)(3)=2+8=10$",
  truth=lambda: (lambda m_: 2-m_*3)(imp(x**2+x*y-15, (3, 2))), tag='مماس منحنى علاقة ضمنية'),
# [10h] 2026 #18: use 1 (filled, answer in m/min), a new vessel: a cylindrical milk vessel in a dairy factory (figure with height 3 m and diameter 4 m)
# filled at 400 L/min; options = L -> m^3 conversion done or not x base area pi r^2 vs the height used instead of r^2, as the model
Q('f3q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي وعاءً أسطوانيًّا لتخزين الحليب في مصنع ألبان، ارتفاعه $3\ \text{m}$ ، وطول قُطر قاعدته $4\ \text{m}$. مُلئ الوعاء بالحليب بمعدّل $400\ \text{L/min}$ ، فإنّ معدّل تغيّر ارتفاع الحليب في الوعاء عند أيّ لحظة هو:",
  [O(r'\frac{1}{10\pi}', 1/(10*pi), units='m/min'), O(r'\frac{2}{15\pi}', 2/(15*pi), units='m/min'), O(r'\frac{100}{\pi}', 100/pi, units='m/min'), O(r'\frac{400}{3\pi}', 400/(3*pi), units='m/min')],
  r"$400\ \text{L/min}=0.4\ \text{m}^3\text{/min}$ ، و $r=2\ \text{m}$" "\n"
  r"$V=\pi r^2h=4\pi h \Rightarrow 0.4=4\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=\dfrac{1}{10\pi}\ \text{m/min}$",
  truth=R(400, 1000)/(pi*R(4, 2)**2),
  figure=figure('f3q18', fig_milk3(), 3.2, 2.8), tag='معدلات مرتبطة مع تحويل الوحدات'),
# ---------------- unit 4
# [11f] 2024s #22: r(cos t + i sin t) with a quadrantal t -> standard form, here the negative angle -pi/2 (published: pi, 3pi/2, -pi/3);
# options = imaginary vs real axis (cos and sin values swapped) x sign (sin(-pi/2) taken as +1)
Q('f3q19', U4[1], 'easy',
  r"الصورة القياسية للعدد المركّب: $z=12\left(\cos\left(-\frac{\pi}{2}\right)+i\sin\left(-\frac{\pi}{2}\right)\right)$ هي:",
  [O('-12i', -12*I), O('12i', 12*I), O('-12', -12), O('12', 12)],
  r"$\cos\left(-\frac{\pi}{2}\right)=0$ ، $\sin\left(-\frac{\pi}{2}\right)=-1$" "\n" r"$z=12\big(0+i(-1)\big)=-12i$",
  truth=expand(12*(cos(-P/2)+I*sin(-P/2))), tag='من الصورة المثلثية إلى الصورة القياسية', lead=NOTE_I(19, 25)),
# [11g] 2024s #23 (use 1: Arg = pi/4): z given, Arg(c + ia + z) = pi/4 -> a, here a negative answer (published: z = -3 - 7i, c = 8 -> 12);
# options = list as the model: imaginary = -real (-13), the real part 5 + 1 taken (-3), a = the real part, the 9i of z forgotten (4)
Q('f3q20', U4[1], 'medium',
  r"إذا كان: $z=-1+9i$ ، وكان: $\text{Arg}(5+ia+z)=\frac{\pi}{4}$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('-5', -5), O('-13', -13), O('-3', -3), O('4', 4)],
  r"$5+ia+z=5+ia-1+9i=4+(a+9)i$" "\n"
  r"السعة $\frac{\pi}{4}$ تعني أنّ الجزء التخيلي يساوي الجزء الحقيقي وكلاهما موجب: $a+9=4 \Rightarrow a=-5$",
  truth=lambda: (lambda e_: [r_ for r_ in solve(im(e_)-re(e_), X) if re(e_.subs(X, r_)) > 0][0])(expand(5+I*X+(-1+9*I))), tag='السعة الرئيسة'),
# [12F] 2026r #25 (|z1 z2| as a surd): first item of the shared stem, form 8 of the ten pairs; options = list as the published use m8q25
# (|z|^2 + |w|^2 under one root, moduli added, the root forgotten)
Q('f3q21', U4[2], 'easy',
  r"قيمة $|zw|$ هي:",
  [O(r'10\sqrt{2}', 10*sqrt(2)), O(r'\sqrt{30}', sqrt(30)), O(r'2\sqrt{5}+\sqrt{10}', 2*sqrt(5)+sqrt(10)), O('200', 200)],
  r"$|z|=\sqrt{16+4}=\sqrt{20}$ ، $|w|=\sqrt{1+9}=\sqrt{10}$" "\n" r"$|zw|=|z|\,|w|=\sqrt{200}=10\sqrt2$",
  truth=Abs(expand((4+2*I)*(-1+3*I))), tag='المقياس والعمليات (نص مشترك)', lead=shared(r"إذا كان: $z=4+2i$ ، $w=-1+3i$", 21, 22)),
# [12F] 2026 #20 (z + iw + k): second item of the shared stem, 3z - 2iw (form 8); options = real part (i^2 = -1 vs +1) x imaginary part
# (the sign of -2i x (-1)), as the model
Q('f3q22', U4[2], 'medium',
  r"ناتج $3z-2iw$ هو:",
  [O('18+8i', 18+8*I), O('6+8i', 6+8*I), O('18+4i', 18+4*I), O('6+4i', 6+4*I)],
  r"$3z=12+6i$ ، $2iw=2i(-1+3i)=-2i+6i^2=-6-2i$" "\n" r"$3z-2iw=12+6i-(-6-2i)=18+8i$",
  truth=expand(3*(4+2*I)-2*I*(-1+3*I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12k] 2026 #22: use 3 of 3, a product made real: (b + 18i)(2 - bi) is real for b = +-6 (the constant 36 = 18 x 2 comes from the product;
# published: the quotients (b + 16i)/(1 + bi), (b - 25i)/(1 - bi), (a + 8i)/(2 + ai)); options = +- list (root forgotten, 36 halved, the factor 2 forgotten: b^2 = 18)
Q('f3q23', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ القيمتين المُمكنتين للثابت $b$ اللتين تجعلان $z$ عددًا حقيقيًّا هما:", (r'(b+18i)(2-bi)', (b+18*I)*(2-b*I))),
  [O(r'\pm 6', S_(6, -6), 'set'), O(r'\pm 36', S_(36, -36), 'set'), O(r'\pm 18', S_(18, -18), 'set'), O(r'\pm 3\sqrt{2}', S_(3*sqrt(2), -3*sqrt(2)), 'set')],
  r"$z=2b-b^2i+36i-18bi^2=20b+(36-b^2)i$" "\n" r"حقيقي: $36-b^2=0 \Rightarrow b=\pm6$",
  truth=lambda: FiniteSet(*solve(im(expand((X+18*I)*(2-X*I))), X)), tag='قيمة ثابت تجعل العدد حقيقيًا أو تخيليًا'),
# [12b2] 2024 #23: z = r cos(-t) - r i sin(-t), trig form of z^2 (published: 5, -pi/5; z^4 of 2 cos(pi/8) - 2i sin(pi/8)); here 3, -2pi/7;
# options = modulus squared vs doubled (9 vs 6) x sign of the angle (the printed minus read as the angle -2pi/7)
Q('f3q24', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ صورة $z^{2}$ المثلثية هي:", (r'3\cos\left(-\frac{2\pi}{7}\right)-3i\sin\left(-\frac{2\pi}{7}\right)', 3*cos(-2*P/7)-3*I*sin(-2*P/7))),
  [O(r'9\left(\cos\frac{4\pi}{7}+i\sin\frac{4\pi}{7}\right)', pol(9, 4*P/7)), O(r'9\left(\cos\left(-\frac{4\pi}{7}\right)+i\sin\left(-\frac{4\pi}{7}\right)\right)', pol(9, -4*P/7)),
   O(r'6\left(\cos\frac{4\pi}{7}+i\sin\frac{4\pi}{7}\right)', pol(6, 4*P/7)), O(r'6\left(\cos\left(-\frac{4\pi}{7}\right)+i\sin\left(-\frac{4\pi}{7}\right)\right)', pol(6, -4*P/7))],
  r"$\cos(-\theta)=\cos\theta$ ، $\sin(-\theta)=-\sin\theta$ ، إذن $z=3\left(\cos\frac{2\pi}{7}+i\sin\frac{2\pi}{7}\right)$" "\n"
  r"$z^2=3^2\left(\cos\frac{4\pi}{7}+i\sin\frac{4\pi}{7}\right)=9\left(\cos\frac{4\pi}{7}+i\sin\frac{4\pi}{7}\right)$",
  truth=expand((3*cos(-2*P/7)-3*I*sin(-2*P/7))**2), tag='قوى العدد المركب'),
# [13g] 2026r #23: equation of a single ray read from a figure (open vertex, dashed reference line), here the vertex on the imaginary axis (2i) and
# the angle -3pi/4 (published: vertex 1 - 2i at 3pi/4, vertex 1 + 2i at -3pi/4); options = vertex sign x the angle vs its reference angle
IndexQ('f3q25', U4[3], 'medium',
  r"معادلة المحل الهندسي (بدلالة $z$) المُمثَّلة في الشكل الآتي هي:",
  [T(r'$\text{Arg}(z-2i)=-\frac{3\pi}{4}$', sector(V3_25, TH3_25, TH3_25)), T(r'$\text{Arg}(z-2i)=-\frac{\pi}{4}$', sector(V3_25, -math.pi/4, -math.pi/4)),
   T(r'$\text{Arg}(z+2i)=-\frac{3\pi}{4}$', sector(-V3_25, TH3_25, TH3_25)), T(r'$\text{Arg}(z+2i)=-\frac{\pi}{4}$', sector(-V3_25, -math.pi/4, -math.pi/4))],
  r"الشعاع يبدأ بالنقطة $(0,\,2)$ (دائرة مفرغة، لا يشملها) أي العدد $2i$ ، فنكتب $\text{Arg}(z-2i)$" "\n"
  r"ويتّجه إلى الأسفل واليسار مارًّا بالنقطتين $(-1,\,1)$ و $(-2,\,0)$ ، فزاويته مع الاتجاه الموجب (الخط المتقطّع) $-\frac{3\pi}{4}$",
  truth=region_truth(sector(V3_25, TH3_25, TH3_25), PR3_25, 4), figure=figure('f3q25', fig_ray3(), 3.2, 3.2), tag='المحل الهندسي: الشعاع'),
]
