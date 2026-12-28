"""Full-year mock paper 42, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. Papers 41 and 42 ask only ideas that no
item of the site asked before them (3622 items searched). The comment above each item starts with its [code]: GAP book = the 2008
student book (S1, with the page), GAP ministry = a past ministry paper (2017-2026, essays included; m + number = a scanned 2017-2020
paper). Numbers and functions are never those of the source."""
import math
import numpy as np
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 42, part a1)
F42Q1 = (x**3 - 3*x + 4)/2                           # f42q1: passes through (-2, 1), (0, 2), (2, 3)
F42Q2 = x**3 - 2*x**2 + x - 3                        # f42q2: one real zero, not rational
p42_ = symbols('p')                                  # f42q3
QU42 = z**4 - 8*z**3 + 27*z**2 - 50*z + 50           # f42q21-22: (z^2 - 2z + 5)(z^2 - 6z + 10)
C42_25 = -1 - 1j                                     # f42q25: centre of the circle and start of the ray


def zeros42(f_):
    """(number of real zeros, has a rational zero?, is 3 a zero?) (f42q2)"""
    return len(real_roots(Poly(f_, x))), any(f_.subs(x, c_) == 0 for c_ in (1, -1, 3, -3)), f_.subs(x, 3) == 0


def quad_area42(rts):
    """area of the convex quadrilateral whose vertices are the four roots (f42q22)"""
    c_ = sum(rts)/4
    pts = sorted(rts, key=lambda r_: math.atan2(float(im(r_ - c_)), float(re(r_ - c_))))
    return Abs(sum(re(a_)*im(b_) - re(b_)*im(a_) for a_, b_ in zip(pts, pts[1:] + pts[:1])))/2


def graph42(fig, ax):
    axes_style(ax, (-3.2, 3.3), (-1.6, 6.4), grid=True)
    ax.set_xticks([-3, -2, -1, 1, 2, 3]); ax.set_yticks(range(-1, 7)); ax.tick_params(labelsize=8)
    xs = np.linspace(-2.45, 2.62, 300)
    ax.plot(xs, (xs**3 - 3*xs + 4)/2, color='#1f5fbf', lw=1.9)
    for q_ in ((-2, 1), (0, 2), (2, 3)):
        ax.plot(*q_, 'o', color='#1f5fbf', ms=5)
    ax.text(2.55, 4.6, '$f(x)$', color='#1f5fbf', fontsize=12)


R42_25 = both(disk(C42_25, 3, strict=True), sector(C42_25, -math.pi, math.pi/4), nearer(1 + 1j, C42_25))
PR42_25 = [('arc', C42_25, 3, True, (0, 2*math.pi)), ('seg', -3.4 + 3.4j, 3.4 - 3.4j, False), ('seg', C42_25, 3.2 + 3.2j, False)]


def third42(pred):
    """the shaded region written with the third inequality pred"""
    return both(disk(C42_25, 3, strict=True), sector(C42_25, -math.pi, math.pi/4), pred)


def region_fig42(fig, ax):
    fig_region2(R42_25, PR42_25, 5)(fig, ax)
    ax.plot(-1, -1, 'o', color='#d04a1a', ms=5, zorder=6); ax.text(-1.95, -1.75, '$C$', color='#d04a1a', fontsize=12)
    ax.plot([0.3, 0.6, 0.3], [0.3, 0.0, -0.3], color='#333333', lw=1.1)


A42_1 = [
# ---------------- unit 1
# [gap B2] GAP book: the two remainders are read as HEIGHTS on a graph, then the remainder on the product x^2 - 4; S1 pp. 14-16 graphs with p. 35
# unit test 5. Site before: both remainders given as numbers (f5q2, f35q2). Options = f(2) and f(-2) exchanged x sign of the constant
Q('f42q1', U1[1], 'medium',
  r"معتمدًا الشكل الآتي الذي يُبيّن منحنى كثير الحدود $f(x)$ من الدرجة الثالثة، فإنّ باقي قسمة $f(x)$ على $(x^{2}-4)$ هو:",
  [O(r'\frac{1}{2}x+2', x/2+2), O(r'-\frac{1}{2}x+2', 2-x/2), O(r'\frac{1}{2}x-2', x/2-2), O(r'-\frac{1}{2}x-2', -x/2-2)],
  r"الباقي على الصورة $ax+b$ ، ومن الشكل: $f(2)=3$ و $f(-2)=1$" "\n"
  r"$2a+b=3$ و $-2a+b=1$ ، إذن $b=2$ و $a=\frac12$ ، والباقي $\frac12x+2$",
  truth=lambda: div(F42Q1, x**2 - 4, x)[1], figure=figure('f42q1', graph42, 3.7, 3.6), tag='باقي القسمة من التمثيل البياني'),
# [gap B3] GAP book: which STATEMENT about the zeros is true: no rational zero is not "no real zero", at most three is not three, a divisor of the constant is
# only a possible zero; S1 p. 15 box, p. 17 box. Site before: which value is a possible zero (u1e2q4). Options = the three confusions
IndexQ('f42q2', U1[1], 'medium',
  F(r"أيُّ العبارات الآتية صحيحة عن الاقتران: $f(x)=«0»$ ؟", (r'x^{3}-2x^{2}+x-3', F42Q2)),
  [T('ليس له أصفار نسبية', lambda n_, rat, z3: not rat), T('ليس له أصفار حقيقية', lambda n_, rat, z3: n_ == 0),
   T('له ثلاثة أصفار حقيقية مختلفة', lambda n_, rat, z3: n_ == 3), T(r'العدد $3$ أحد أصفاره', lambda n_, rat, z3: z3)],
  r"الأصفار النسبية الممكنة $\pm1\ ,\ \pm3$: $f(1)=-3\ ,\ f(-1)=-7\ ,\ f(3)=9\ ,\ f(-3)=-51$ ، فلا أصفار نسبية" "\n"
  r"له صفر حقيقي واحد غير نسبي بين $2$ و $3$ لأن $f(2)=-1<0$ و $f(3)=9>0$",
  truth=lambda vals: only(vals, lambda s_: s_(*zeros42(F42Q2))), tag='أصفار كثير الحدود: عبارة صحيحة'),
# [gap B5] GAP book: one constant p repeated in several numerators; one good substitution finds it, no full decomposition; S1 p. 33 ex 20-21.
# Site before: every unknown appears once. Options = the minus of -2p x the factor x^2 + 1 = 2 at x = -1
Q('f42q3', U1[2], 'medium',
  F(r"إذا كان: $«0»=\frac{p}{x+1}-\frac{2p}{(x+1)^{2}}+\frac{5-px}{x^{2}+1}$ ، فإنّ قيمة الثابت $p$ هي:", (r'\frac{-x^{2}+10x+3}{(x+1)^{2}(x^{2}+1)}', (-x**2+10*x+3)/((x+1)**2*(x**2+1)))),
  [O('2', 2), O('-2', -2), O('4', 4), O('-4', -4)],
  r"بضرب الطرفين في $(x+1)^2(x^2+1)$ ثم تعويض $x=-1$ تختفي كل الحدود التي فيها $(x+1)$" "\n"
  r"$-1-10+3=-2p(1+1) \Rightarrow -8=-4p \Rightarrow p=2$",
  truth=lambda: solve(Poly(numer(together((-x**2+10*x+3)/((x+1)**2*(x**2+1)) - (p42_/(x+1) - 2*p42_/(x+1)**2 + (5-p42_*x)/(x**2+1)))), x).all_coeffs(), p42_, dict=True)[0][p42_],
  tag='تجزئة: ثابت واحد في أكثر من بسط'),
# ---------------- unit 2
# [gap B8] GAP book: multiply by the conjugate, then recognise a perfect square of a SUM of two ratios; S1 p. 47 ex 14. Site before: the conjugate
# without the square (f33q4). Options = the wrong conjugate x the middle term dropped
Q('f42q4', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{1+\sin x}{1-\sin x}', (1+sin(x))/(1-sin(x)))),
  [O(r'(\sec x+\tan x)^{2}', (sec(x)+tan(x))**2), O(r'(\sec x-\tan x)^{2}', (sec(x)-tan(x))**2),
   O(r'\sec^{2}x+\tan^{2}x', sec(x)**2+tan(x)**2), O(r'\sec^{2}x-\tan^{2}x', sec(x)**2-tan(x)**2)],
  r"$\dfrac{1+\sin x}{1-\sin x}\times\dfrac{1+\sin x}{1+\sin x}=\dfrac{(1+\sin x)^2}{\cos^2x}$" "\n"
  r"$\left(\dfrac{1}{\cos x}+\dfrac{\sin x}{\cos x}\right)^2=(\sec x+\tan x)^2$",
  truth=(1+sin(x))/(1-sin(x)), tag='الضرب في المرافق ثم مربع كامل'),
# [gap m4615] GAP ministry: a numerator with 1, sin 2x and cos 2x together: choose the form of cos 2x that cancels the 1, then factor (m4615 Q1a2:
# (sin 2x - cos 2x - 1)/(sin x - cos x)); a 2019 paper has it too. Site before: one double angle over another (u2e2q5). Options = the wrong form of cos 2x x the 2 lost
Q('f42q5', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{1-\cos 2x+\sin 2x}{\sin x+\cos x}', (1-cos(2*x)+sin(2*x))/(sin(x)+cos(x)))),
  [O(r'2\sin x', 2*sin(x)), O(r'2\cos x', 2*cos(x)), O(r'\sin x', sin(x)), O(r'\cos x', cos(x))],
  r"$1-\cos2x=2\sin^2x$ ، و $\sin2x=2\sin x\cos x$" "\n"
  r"$\dfrac{2\sin^2x+2\sin x\cos x}{\sin x+\cos x}=\dfrac{2\sin x(\sin x+\cos x)}{\sin x+\cos x}=2\sin x$",
  truth=(1-cos(2*x)+sin(2*x))/(sin(x)+cos(x)), tag='تبسيط بضعف الزاوية ثم التحليل'),
# [gap B13] GAP book: sin, cos and cot mixed and not ready to factor: multiply by the denominator, then group into two factors; S1 p. 75 unit test
# 38. Site before: four terms already in place (f21q7, f35q8). Options = the factor 1 + sin x divided out, sin x = 1, tan x = -1
Q('f42q6', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=1$ في الفترة $[0,\,2\pi)$ هي:", (r'\cos x-\sin x+\cot x', cos(x)-sin(x)+cot(x))),
  [O(st(r'\frac{\pi}{4}', r'\frac{5\pi}{4}', r'\frac{3\pi}{2}'), S_(P/4, 5*P/4, 3*P/2), 'set'),
   O(st(r'\frac{\pi}{4}', r'\frac{5\pi}{4}'), S_(P/4, 5*P/4), 'set'),
   O(st(r'\frac{\pi}{4}', r'\frac{\pi}{2}', r'\frac{5\pi}{4}'), S_(P/4, P/2, 5*P/4), 'set'),
   O(st(r'\frac{3\pi}{4}', r'\frac{3\pi}{2}', r'\frac{7\pi}{4}'), S_(3*P/4, 3*P/2, 7*P/4), 'set')],
  r"بالضرب في $\sin x\neq0$: $\sin x\cos x-\sin^2x+\cos x-\sin x=0 \Rightarrow \sin x(\cos x-\sin x)+(\cos x-\sin x)=0$" "\n"
  r"$(\cos x-\sin x)(1+\sin x)=0$: $\tan x=1 \Rightarrow x=\frac{\pi}{4},\ \frac{5\pi}{4}$ ، أو $\sin x=-1 \Rightarrow x=\frac{3\pi}{2}$",
  truth=lambda: sols(sin(x)*cos(x)-sin(x)**2+cos(x)-sin(x), P/100, 2*P-P/100), tag='معادلة مثلثية: ضرب في المقام ثم تجميع'),
# [gap B15] GAP book: a quadratic in cos x with one special and one NON-special root, the second pair written with cos^-1; S1 p. 72 ex 11 and 17, pp.
# 63-64 example 2. Site before: a non-special value only in a linear equation (f34q7). Options = symmetry of the sine used x cos x = 1 for -1
IndexQ('f42q7', U2[3], 'medium',
  F(r"إذا كانت: $\alpha=\cos^{-1}\frac{1}{3}$ ، فإنّ حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هي:", (r'3\cos^{2}x+2\cos x-1', 3*cos(x)**2+2*cos(x)-1)),
  [T(r'$x=\alpha,\ x=\pi,\ x=2\pi-\alpha$', (acos(R(1, 3)), P, 2*P-acos(R(1, 3)))), T(r'$x=\alpha,\ x=\pi-\alpha,\ x=\pi$', (acos(R(1, 3)), P-acos(R(1, 3)), P)),
   T(r'$x=0,\ x=\alpha,\ x=2\pi-\alpha$', (Integer(0), acos(R(1, 3)), 2*P-acos(R(1, 3)))), T(r'$x=0,\ x=\alpha,\ x=\pi-\alpha$', (Integer(0), acos(R(1, 3)), P-acos(R(1, 3))))],
  r"$(3\cos x-1)(\cos x+1)=0 \Rightarrow \cos x=\frac13$ أو $\cos x=-1$" "\n"
  r"$\cos x=\frac13$ في الربعين الأول والرابع: $x=\alpha$ أو $x=2\pi-\alpha$ ؛ و $\cos x=-1 \Rightarrow x=\pi$",
  truth=lambda vals: only(vals, lambda s_: all(abs(float(3*cos(v_)**2+2*cos(v_)-1)) < 1e-12 for v_ in s_)), tag='معادلة مثلثية بقيمة غير خاصة'),
# [gap B16] GAP book: sin x mixed with cot (x/2): bring both to the half angle and factor WITHOUT dividing; S1 p. 73 ex 26 (tan (x/2) - sin x = 0). Site
# before: x/2 alone in the equation (m1q10, u2e10q10, f31q7). Options = cos(x/2) divided out, only cos(x/2) = 0, the angle 3 pi/4 of the second quadrant lost
Q('f42q8', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $(0,\,2\pi)$ هي:", (r'\sin x', sin(x)), (r'\cot\frac{x}{2}', cot(x/2))),
  [O(st(r'\frac{\pi}{2}', r'\pi', r'\frac{3\pi}{2}'), S_(P/2, P, 3*P/2), 'set'), O(st(r'\frac{\pi}{2}', r'\frac{3\pi}{2}'), S_(P/2, 3*P/2), 'set'),
   O(st(r'\pi'), S_(P), 'set'), O(st(r'\frac{\pi}{2}', r'\pi'), S_(P/2, P), 'set')],
  r"$2\sin\frac x2\cos\frac x2=\dfrac{\cos\frac x2}{\sin\frac x2} \Rightarrow \cos\frac x2\left(2\sin^2\frac x2-1\right)=0$" "\n"
  r"$\cos\frac x2=0 \Rightarrow x=\pi$ ، أو $\sin\frac x2=\frac{1}{\sqrt2} \Rightarrow \frac x2=\frac{\pi}{4},\ \frac{3\pi}{4} \Rightarrow x=\frac{\pi}{2},\ \frac{3\pi}{2}$",
  truth=lambda: sols(sin(x)*sin(x/2)-cos(x/2), P/100, 2*P-P/100), tag='معادلة تجمع الزاوية ونصفها'),
# ---------------- unit 4
# [gap B25] GAP book: the square roots of a number given as r(cos - i sin), a form that is NOT the trigonometric form: convert with the minus first; S1 p.
# 179 ex 40. Site before: the standard form given. Options = the minus ignored x real and imaginary parts exchanged
IndexQ('f42q19', U4[2], 'medium',
  F(r"الجذران التربيعيان للعدد المركّب: $z=«0»$ هما:", (r'12\left(\cos\frac{\pi}{3}-i\sin\frac{\pi}{3}\right)', 12*(cos(P/3)-I*sin(P/3)))),
  [O(r'\pm\left(3-\sqrt{3}i\right)', FiniteSet(3-sqrt(3)*I, -3+sqrt(3)*I), 'set'), O(r'\pm\left(3+\sqrt{3}i\right)', FiniteSet(3+sqrt(3)*I, -3-sqrt(3)*I), 'set'),
   O(r'\pm\left(\sqrt{3}-3i\right)', FiniteSet(sqrt(3)-3*I, -sqrt(3)+3*I), 'set'), O(r'\pm\left(\sqrt{3}+3i\right)', FiniteSet(sqrt(3)+3*I, -sqrt(3)-3*I), 'set')],
  r"$z=12\left(\frac12-\frac{\sqrt3}{2}i\right)=6-6\sqrt3\,i$ ، و $(x+iy)^2=z$: $x^2-y^2=6\ ,\ 2xy=-6\sqrt3$" "\n"
  r"$x^2+y^2=|z|=12 \Rightarrow x^2=9\ ,\ y^2=3$ ، و $x$ و $y$ مختلفا الإشارة: الجذران $\pm\left(3-\sqrt3\,i\right)$",
  truth=lambda vals: only(vals, lambda s_: all(simplify(expand(w_**2) - expand(12*(cos(P/3)-I*sin(P/3)))) == 0 for w_ in s_)), tag='الجذران التربيعيان لعدد بصورة غير قياسية', lead=NOTE_I(19, 25)),
# [gap B23] GAP book: solve a quadratic with a negative discriminant, then the principal argument of one ROOT; S1 p. 193 unit test 24-25.
# Site before: from the root to the coefficients (f7q24, f16q23). Options = sign of the real part x tangent ratio turned over
Q('f42q20', U4[2], 'medium',
  F(r"إذا كان $w$ جذر المعادلة: $«0»=0$ الذي جزؤه التخيّلي موجب، فإنّ $\text{Arg}(w)$ هي:", (r'z^{2}+2\sqrt{3}z+12', z**2+2*sqrt(3)*z+12)),
  [O(r'\frac{2\pi}{3}', 2*P/3), O(r'\frac{\pi}{3}', P/3), O(r'\frac{5\pi}{6}', 5*P/6), O(r'\frac{\pi}{6}', P/6)],
  r"$z=\dfrac{-2\sqrt3\pm\sqrt{12-48}}{2}=-\sqrt3\pm3i$ ، إذن $w=-\sqrt3+3i$" "\n"
  r"$w$ في الربع الثاني، و $\tan^{-1}\frac{3}{\sqrt3}=\frac{\pi}{3}$ ، إذن $\text{Arg}(w)=\pi-\frac{\pi}{3}=\frac{2\pi}{3}$",
  truth=lambda: [arg(r_) for r_ in solve(z**2+2*sqrt(3)*z+12, z) if im(r_) > 0][0], tag='سعة جذر معادلة تربيعية'),
# [gap B20] GAP book: a QUARTIC with real coefficients and one complex root: the conjugate, a quadratic factor, division, then a second pair; S1 p. 193 unit
# test 21. Site before: cubics only (f35q23, f39q24). Options = sign of b in the formula, opposite for conjugate, formula not divided by 2
Q('f42q21', U4[2], 'hard',
  r"الجذور الأخرى للمعادلة هي:",
  [O(r'1-2i,\ 3+i,\ 3-i', FiniteSet(1-2*I, 3+I, 3-I), 'set'), O(r'1-2i,\ -3+i,\ -3-i', FiniteSet(1-2*I, -3+I, -3-I), 'set'),
   O(r'-1-2i,\ 3+i,\ 3-i', FiniteSet(-1-2*I, 3+I, 3-I), 'set'), O(r'1-2i,\ 6+2i,\ 6-2i', FiniteSet(1-2*I, 6+2*I, 6-2*I), 'set')],
  r"المعاملات حقيقية، فالمرافق $1-2i$ جذر أيضًا، والعامل التربيعي $z^2-2z+5$" "\n"
  r"بالقسمة: $z^4-8z^3+27z^2-50z+50=(z^2-2z+5)(z^2-6z+10)$ ، و $z^2-6z+10=0 \Rightarrow z=3\pm i$",
  truth=lambda: FiniteSet(*[r_ for r_ in croots(QU42) if r_ != 1+2*I]), tag='معادلة من الدرجة الرابعة بمعلومية جذر مركب',
  lead=shared(r"إذا كان العدد المركّب $1+2i$ أحد جذور المعادلة: $" + M(r'z^{4}-8z^{3}+27z^{2}-50z+50', QU42) + r"=0$", 21, 22)),
# [gap B21] GAP book: the four roots are two conjugate pairs, so they are the vertices of an isosceles trapezium; its area; S1 p. 193 unit test 22 (the
# same pair of questions, as in the book). Site before: only squares with a missing vertex. Options = the half forgotten, imaginary parts taken as sides, a rectangle
Q('f42q22', U4[2], 'medium',
  r"إذا مثّلت النقاط $A$ و $B$ و $C$ و $D$ جذور المعادلة الأربعة في المستوى المركّب، فإنّ مساحة الشكل الرباعي $ABCD$ بالوحدات المربّعة هي:",
  [O('6', 6), O('12', 12), O('3', 3), O('8', 8)],
  r"الجذور $1\pm2i$ و $3\pm i$: كل جذرين مترافقين على مستقيم رأسي، فالشكل شبه منحرف قاعدتاه $4$ و $2$" "\n"
  r"البعد بين القاعدتين $3-1=2$ ، والمساحة $\frac12(4+2)(2)=6$",
  truth=lambda: quad_area42(list(croots(QU42))), tag='مساحة شكل رباعي رؤوسه جذور معادلة'),
# [gap ES-4.2-d] GAP ministry: two REAL unknowns multiplying the squares of two complex numbers; 2026r Q5a. Site before: x and y without squares (f4q19, f8q19,
# f39q20). Options = (1 - i)^2 taken as 2i x (2 + i)^2 written 3 + 2i
Q('f42q23', U4[2], 'medium',
  r"إذا كان: $x(2+i)^{2}+y(1-i)^{2}=9+2i$ ، حيث $x$ و $y$ عددان حقيقيان، فإنّ قيمتَي $x$ و $y$ هما:",
  [O(r'x=3,\ y=5', Tuple(3, 5), 'pairs'), O(r'x=3,\ y=-5', Tuple(3, -5), 'pairs'), O(r'x=3,\ y=2', Tuple(3, 2), 'pairs'), O(r'x=3,\ y=-2', Tuple(3, -2), 'pairs')],
  r"$(2+i)^2=3+4i$ ، $(1-i)^2=-2i$ ، إذن $3x+(4x-2y)i=9+2i$" "\n"
  r"$3x=9 \Rightarrow x=3$ ، و $12-2y=2 \Rightarrow y=5$",
  truth=lambda: (lambda X_, Y_: (lambda e_: (lambda s_: Tuple(s_[X_], s_[Y_]))(solve([re(e_), im(e_)], [X_, Y_], dict=True)[0]))(expand(X_*(2+I)**2+Y_*(1-I)**2-9-2*I)))(
      Symbol('X_', real=True), Symbol('Y_', real=True)), tag='تساوي عددين مركبين فيه مربعات'),
# [gap ES-4.3-c] GAP ministry: a circle hidden in |z - a| = k|z - b| met with a RAY; essay 2025s Q5b. Site before: the centre and radius only (f34q25), or the
# circle in standard form with a ray (f17q25). Options = cos and sin exchanged x r^2 = 4 taken as r
IndexQ('f42q24', U4[3], 'hard',
  r"العدد المركّب $z$ الذي يُحقّق المعادلتين: $|z-4|=2|z-1|$ و $\text{Arg}(z)=\frac{\pi}{3}$ معًا هو:",
  [O(r'1+\sqrt{3}i', 1+sqrt(3)*I), O(r'\sqrt{3}+i', sqrt(3)+I), O(r'2+2\sqrt{3}i', 2+2*sqrt(3)*I), O(r'2\sqrt{3}+2i', 2*sqrt(3)+2*I)],
  r"$(x-4)^2+y^2=4\big((x-1)^2+y^2\big) \Rightarrow 3x^2+3y^2=12 \Rightarrow x^2+y^2=4$ ، دائرة مركزها نقطة الأصل ونصف قطرها $2$" "\n"
  r"على الشعاع $\text{Arg}(z)=\frac{\pi}{3}$: $z=2\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right)=1+\sqrt3\,i$",
  truth=lambda vals: only(vals, lambda v_: abs(abs(complex(v_)-4) - 2*abs(complex(v_)-1)) < 1e-9 and abs(arg_of(complex(v_)) - math.pi/3) < 1e-9), tag='تقاطع محلين هندسيين'),
# [gap ES-4.3-b] GAP ministry: THREE conditions in one figure (disk, ray, half-plane) and the second point of the bisector is not marked: it is the reflection
# of the centre in the line; essay 2024s Q5c. Site before: two of the three at most. Options = the foot of the perpendicular used as the point x wrong side
IndexQ('f42q25', U4[3], 'hard',
  r"تُمثّل المنطقة المُظلَّلة في الشكل الآتي نظام المتباينات: $|z+1+i|<3$ ، $\text{Arg}(z+1+i)\le\frac{\pi}{4}$ ، ومتباينة ثالثة، حيث $C$ النقطة التي تمثّل العدد $-1-i$. المتباينة الثالثة هي:",
  [T(r'$|z-1-i|\le|z+1+i|$', third42(nearer(1 + 1j, C42_25))), T(r'$|z|\le|z+1+i|$', third42(nearer(0j, C42_25))),
   T(r'$|z-1-i|\ge|z+1+i|$', third42(nearer(C42_25, 1 + 1j))), T(r'$|z|\ge|z+1+i|$', third42(nearer(C42_25, 0j)))],
  r"المستقيم $y=-x$ منصّف عمودي للقطعة التي أحد طرفيها $C(-1,\,-1)$ ومنتصفها نقطة الأصل، فطرفها الآخر $(1,\,1)$" "\n"
  r"المنطقة المُظلَّلة في جهة $(1,\,1)$ والمستقيم متّصل: $|z-(1+i)|\le|z-(-1-i)|$ ، أي $|z-1-i|\le|z+1+i|$",
  truth=region_truth(R42_25, PR42_25, 5), figure=figure('f42q25', region_fig42, 3.6, 3.6), tag='المنطقة المظللة بثلاثة شروط'),
]
