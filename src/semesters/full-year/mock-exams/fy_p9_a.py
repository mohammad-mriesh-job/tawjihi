"""Full-year mock paper 9, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
G9 = (x**3 - 3*x)/2 + 2                          # f9q11: g(x); a smooth local maximum at (-1, 3), a local minimum at (1, 1)
Z9 = {1: 5+3j, 2: 3+6j, 3: 4j, 4: 2+1j}          # f9q24: the square z1 z2 z3 z4 (counterclockwise), z3 on the imaginary axis
V9_25 = -1j                                      # f9q25: vertex of the wedge (the disc is centred at 1)
R9_25 = both(disk(1+0j, 3), sector(V9_25, math.pi/4, 3*math.pi/4, hi_open=True))
PR9_25 = [('arc', 1+0j, 3, False, (0.0, 2*math.pi)), ('seg', V9_25, V9_25 + 5.5*cmath.exp(1j*math.pi/4), False),
          ('seg', V9_25, V9_25 + 5.5*cmath.exp(3j*math.pi/4), True), ('open', V9_25)]


def fig_curve9():
    """graph of the smooth g (f9q11) on a grid: a local maximum at (-1, 3) and a local minimum at (1, 1), both marked."""
    def draw(fig, ax):
        import numpy as np
        axes_style(ax, (-3.5, 3.5), (-2.5, 5.6), grid=True)
        ax.set_xticks(range(-3, 4)); ax.set_yticks(range(-2, 6)); ax.tick_params(labelsize=8)
        xs = np.linspace(-2.45, 2.35, 300)
        ax.plot(xs, (xs**3 - 3*xs)/2 + 2, color=LINE, lw=2)
        ax.plot([-1, 1], [3, 1], 'o', color=LINE, ms=4)
        ax.text(2.45, 4.1, r'$g(x)$', color=LINE, fontsize=12)
    return draw


def fig_roof9():
    """a photographer on the roof of a building films a bus moving toward the foot of the building (f9q18): the height 60 m, the
    distance x and the angle theta at the photographer between the wall and the line of sight."""
    def draw(fig, ax):
        from matplotlib.patches import Rectangle, Arc, Circle
        ax.set_aspect('equal'); ax.axis('off')
        H, bx = 3.0, 4.0
        ax.add_patch(Rectangle((-1.1, 0), 1.1, H, fc='#e6e6e6', ec='#333333', lw=1.4))
        ax.plot([-1.7, 6.2], [0, 0], color='#333333', lw=1.6)
        ax.add_patch(Rectangle((bx, 0.1), 1.3, 0.55, fc='#f2c14e', ec='#333333', lw=1.2))
        for cx in (bx + 0.3, bx + 1.0):
            ax.add_patch(Circle((cx, 0.1), 0.1, color='#333333'))
        ax.plot([0], [H], 'o', color='#1f5fbf', ms=5)
        ax.plot([0, bx], [H, 0.38], color='#1f5fbf', lw=1.3)
        ax.add_patch(Arc((0, H), 1.2, 1.2, theta1=-90, theta2=math.degrees(math.atan2(0.38 - H, bx)), color='#1f5fbf', lw=1))
        ax.text(0.22, H - 1.0, r'$\theta$', fontsize=12, color='#1f5fbf')
        ax.annotate('', (-1.4, 0), (-1.4, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(-1.55, H/2, r'$60\ \mathrm{m}$', fontsize=10, ha='right', va='center')
        ax.annotate('', (0, -0.38), (bx, -0.38), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(bx/2, -0.8, r'$x$', fontsize=12, ha='center')
        ax.annotate('', (bx - 0.15, 1.05), (bx + 1.05, 1.05), arrowprops=dict(arrowstyle='->', color='#333333', lw=1.2))
        ax.set_xlim(-3.0, 6.4); ax.set_ylim(-1.05, H + 0.45)
    return draw


def fig_square9():
    """the square z1 z2 z3 z4 in the complex plane (f9q24), z3 on the imaginary axis; no ticks, so the vertices are not read off."""
    def draw(fig, ax):
        axes_style(ax, (-1.2, 6.6), (-0.9, 7.3), xlabel=r'\mathrm{Re}', ylabel=r'\mathrm{Im}', grid=False)
        ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect('equal')
        pts = [Z9[k_] for k_ in (1, 2, 3, 4, 1)]
        ax.plot([p_.real for p_ in pts], [p_.imag for p_ in pts], color=LINE, lw=1.8)
        for k_, off in ((1, (0.22, -0.1)), (2, (0.12, 0.22)), (3, (-0.78, 0.12)), (4, (0.18, -0.45))):
            ax.plot(Z9[k_].real, Z9[k_].imag, 'o', color=LINE, ms=4)
            ax.text(Z9[k_].real + off[0], Z9[k_].imag + off[1], rf'$z_{k_}$', fontsize=11)
        ax.text(-0.5, -0.5, r'$O$', fontsize=10)
    return draw


A9 = [
# ---------------- unit 1
# [a3] E (expected; WB u1-l1 #9), template 2026 #1: one root given -> the SUM of the other two roots (use 1; published: the product with
# x^3 + 6 = 2x^2 + 5x, the sum with x^3 + 12 = 2x^2 + 11x); here a negative given root and the arrangement x^3 - 6x^2 = x - 30, quotient
# x^2 - 8x + 15 = (x - 3)(x - 5); options = the sum 8, the zeros read with the wrong sign (-8), the product (15), the given root added in (6)
Q('f9q1', U1[1], 'medium',
  F(r"إذا كان $x=-2$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ مجموع الحلَّين الآخرين لها هو:", (r'x^{3}-6x^{2}', x**3-6*x**2), (r'x-30', x-30)),
  [O('8', 8), O('-8', -8), O('15', 15), O('6', 6)],
  r"$x^3-6x^2-x+30=0$ ، والقسمة التركيبية على $(x+2)$ تعطي ناتج القسمة: $x^2-8x+15$" "\n"
  r"$x^2-8x+15=(x-3)(x-5)=0 \Rightarrow x=3,\ x=5$ ، ومجموعهما $3+5=8$",
  truth=lambda: sum(other_roots(x**3-6*x**2-x+30, -2)), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [d2] E (expected), template 2026 #3: (2x + 1) is a factor -> the constant k, here the coefficient of x^2 (fractional zero -1/2; published:
# (2x - 3) with k the coefficient of x); options = sign of the zero (x = 1/2 gives -11) x sign slip when moving the constant (5, 11)
Q('f9q2', U1[1], 'medium',
  F(r"إذا كان $(2x+1)$ أحد عوامل الاقتران: $f(x)=«0»$ ، فإنّ قيمة الثابت $k$ هي:", (r'2x^{3}+kx^{2}+x+2', 2*x**3+k*x**2+x+2)),
  [O('-5', -5), O('5', 5), O('-11', -11), O('11', 11)],
  r"صفر العامل $(2x+1)$ هو $x=-\frac12$ ، فـ $f\left(-\frac12\right)=0$" "\n"
  r"$2\left(-\frac18\right)+\frac{k}{4}-\frac12+2=0 \Rightarrow \frac{k}{4}+\frac54=0 \Rightarrow k=-5$",
  truth=lambda: solve(rem(2*x**3+k*x**2+x+2, -R(1, 2)), k)[0], tag='نظرية العوامل وإيجاد ثابت'),
# [p19] E (expected), template 2026 #2: distinct linear factors, the constants asked as A + B (published: A x B, A - B); A = 6 and B = -1 have
# opposite signs; options = sign of A x sign of B (the zero x = -2 substituted in (x - 1), or x = 1 in (x + 2), with the sign lost)
Q('f9q3', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x+2}+\dfrac{B}{x-1}$ ، فإنّ قيمة $A+B$ هي:", (r'\frac{5x-8}{(x+2)(x-1)}', (5*x-8)/((x+2)*(x-1)))),
  [O('5', 5), O('-7', -7), O('7', 7), O('-5', -5)],
  r"$5x-8=A(x-1)+B(x+2)$" "\n"
  r"عند $x=-2$: $-18=-3A \Rightarrow A=6$ ، وعند $x=1$: $-3=3B \Rightarrow B=-1$ ، إذن $A+B=6+(-1)=5$",
  truth=lambda: ((5*x-8)/(x-1)).subs(x, -2) + ((5*x-8)/(x+2)).subs(x, 1), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i2] 2026 #6: which is equivalent (use 2: the answer is csc x), (csc x - sin x)/cos^2 x: reciprocal identity -> common denominator ->
# Pythagorean (1 - sin^2 x = cos^2 x) -> cancel -> reciprocal; options = the reciprocal named wrongly (sec x), the fraction inverted at the
# end (sin x), the denominator sin x of the common denominator dropped (cos^2 x / cos^2 x = 1)
Q('f9q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\csc x-\sin x}{\cos^{2}x}', (csc(x)-sin(x))/cos(x)**2)),
  [O(r'\csc x', csc(x)), O(r'\sec x', sec(x)), O(r'\sin x', sin(x)), O('1', 1)],
  r"$\csc x-\sin x=\dfrac{1}{\sin x}-\sin x=\dfrac{1-\sin^2x}{\sin x}=\dfrac{\cos^2x}{\sin x}$" "\n"
  r"$\dfrac{\cos^2x}{\sin x}\div\cos^2x=\dfrac{1}{\sin x}=\csc x$",
  truth=(csc(x)-sin(x))/cos(x)**2, tag='المتطابقات الأساسية'),
# [i8] E (expected; WB u2-l1 #13), template 2026 #5: cos 135 cos 15 + sin 135 sin 15 compressed into cos(135 - 15) = cos 120 deg (the PLUS form
# of the cos formula, a negative answer; published: sin 97.5 cos 37.5 - cos 97.5 sin 37.5, cos 52.5 cos 7.5 - sin 52.5 sin 7.5); options =
# difference vs sum of the angles (cos 150 deg) x sign (cos 120 deg taken positive)
Q('f9q5', U2[1], 'easy',
  r"قيمة المقدار: $\cos135^\circ\cos15^\circ+\sin135^\circ\sin15^\circ$ هي:",
  [O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{\sqrt{3}}{2}', -sqrt(3)/2), O(r'\frac{\sqrt{3}}{2}', sqrt(3)/2)],
  r"$\cos A\cos B+\sin A\sin B=\cos(A-B)$" "\n"
  r"$\cos(135^\circ-15^\circ)=\cos120^\circ=-\cos60^\circ=-\frac12$",
  truth=cos(3*pi/4)*cos(pi/12)+sin(3*pi/4)*sin(pi/12), tag='قيم دقيقة بمتطابقات المجموع والفرق'),
# [d8] E (expected; WB u2-l2 #7-9), template 2026 #4: half-angle exact value, sin(7 pi/8) is the sin of half of 7 pi/4 (2nd quadrant, positive;
# published: cos(5 pi/8) negative, sin 195 deg negative); options = sign (quadrant of 7 pi/8 vs that of 7 pi/4), the nested surd with 1 + cos,
# the square root forgotten ((2 - sqrt2)/4 = sin^2); not the full sign x surd grid, which repeats the option set of u2e4q6
Q('f9q6', U2[2], 'medium',
  F(r"القيمة الدقيقة لـ $«0»$ هي:", (r'\sin\frac{7\pi}{8}', sin(7*pi/8))),
  [O(r'\frac{\sqrt{2-\sqrt{2}}}{2}', sqrt(2-sqrt(2))/2), O(r'-\frac{\sqrt{2-\sqrt{2}}}{2}', -sqrt(2-sqrt(2))/2),
   O(r'\frac{\sqrt{2+\sqrt{2}}}{2}', sqrt(2+sqrt(2))/2), O(r'\frac{2-\sqrt{2}}{4}', (2-sqrt(2))/4)],
  r"$\frac{7\pi}{8}=\frac12\times\frac{7\pi}{4}$ في الربع الثاني فجيبها موجب، و $\cos\frac{7\pi}{4}=\frac{\sqrt2}{2}$" "\n"
  r"$\sin\frac{7\pi}{8}=\sqrt{\dfrac{1-\frac{\sqrt2}{2}}{2}}=\sqrt{\dfrac{2-\sqrt2}{4}}=\dfrac{\sqrt{2-\sqrt2}}{2}$",
  truth=sin(7*pi/8), tag='نصف الزاوية مع تحديد الربع'),
# [e8] E (expected; WB u2-l3 #8), template 2026 #7: 2 sec^2 x + 2 = 5 sec x -> (2 sec x - 1)(sec x - 2) = 0, sec x = 1/2 rejected (|sec x| >= 1),
# sec x = 2 -> cos x = 1/2, the book's answer pi/3, 5 pi/3 (published: 3 sec^2 x + 5 sec x = 2 with sec x = -2 and the quadrant grid); options =
# three different slips: the sign of the accepted root (sec x = -2), the reference angle pi/6 (as for sin x = 1/2), the second solution taken as
# pi - pi/3 (the rule for sin); the 2 x 2 grids repeat the option sets of u2e9q11, m10q9 (sec) and u2e4q12, m5q10, m1q9 (csc)
Q('f9q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $[0,\,2\pi)$ هي:", (r'2\sec^{2}x+2', 2*sec(x)**2+2), (r'5\sec x', 5*sec(x))),
  [O(st(r'\frac{\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 5*P/3), 'set'), O(st(r'\frac{2\pi}{3}', r'\frac{4\pi}{3}'), S_(2*P/3, 4*P/3), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 11*P/6), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set')],
  r"$2\sec^2x-5\sec x+2=0 \Rightarrow (2\sec x-1)(\sec x-2)=0$" "\n"
  r"$\sec x=\frac12$ مرفوض لأن $|\sec x|\ge1$ ، و $\sec x=2 \Rightarrow \cos x=\frac12 \Rightarrow x=\frac{\pi}{3},\ \frac{5\pi}{3}$",
  truth=lambda: sols(2*cos(x)**2-5*cos(x)+2, 0, 2*pi), tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
# [e24] E (expected), template 2026 #8: 3 tan x = cot x -> tan^2 x = 1/3 -> tan x = +-1/sqrt3 in [0, 2 pi) (the reciprocal pair tan/cot; published:
# sec x = 4 cos x, m4q9 2 sin x = csc x); options = both signs kept or not x reference angle (pi/6, or pi/3 from tan^2 x = 3 when dividing the wrong way)
Q('f9q8', U2[3], 'easy',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $[0,\,2\pi)$ هي:", (r'3\tan x', 3*tan(x)), (r'\cot x', cot(x))),
  [O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}', r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 5*P/6, 7*P/6, 11*P/6), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{7\pi}{6}'), S_(P/6, 7*P/6), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}', r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 2*P/3, 4*P/3, 5*P/3), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{4\pi}{3}'), S_(P/3, 4*P/3), 'set')],
  r"$\cot x=\dfrac{1}{\tan x} \Rightarrow 3\tan^2x=1 \Rightarrow \tan x=\pm\dfrac{1}{\sqrt3}$" "\n"
  r"زاوية الإسناد $\frac{\pi}{6}$ ، والظل موجب في الربعين الأول والثالث وسالب في الثاني والرابع: $x=\frac{\pi}{6},\ \frac{5\pi}{6},\ \frac{7\pi}{6},\ \frac{11\pi}{6}$",
  truth=lambda: sols(3*sin(x)**2-cos(x)**2, 0, 2*pi), tag='معادلة فيها مقلوب نسبة'),
# ---------------- unit 3
# [6n1] 2023 #15: interval of motion in the negative direction for a cubic s(t), v = 3(t - 4)(t - 8) (published: t^3 - 15t^2 + 6, t^3 - 9t^2 + 24t);
# options = intervals built from t = 4, 8 (v = 0), t = 6 (a = 0) and infinity: the sign of v reversed (0, 4), (8, inf); a < 0 instead of v < 0 (0, 6)
IndexQ('f9q9', U3[1], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»\ ,\ t\ge 0$ موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. ما الفترة الزمنية التي يتحرّك فيها الجسم في الاتجاه السالب؟", (r't^{3}-18t^{2}+96t', t**3-18*t**2+96*t)),
  [T(r'$(4,\ 8)$', Interval.open(4, 8)), T(r'$(0,\ 4)$', Interval.open(0, 4)), T(r'$(0,\ 6)$', Interval.open(0, 6)), T(r'$(8,\ \infty)$', Interval.open(8, oo))],
  r"$v(t)=3t^2-36t+96=3(t^2-12t+32)=3(t-4)(t-8)$" "\n"
  r"إشارة $v$: موجبة على $(0,4)$ ، وسالبة على $(4,8)$ ، وموجبة على $(8,\infty)$ ، فالحركة في الاتجاه السالب في الفترة $(4,\ 8)$",
  truth=lambda vals: only(vals, lambda v_: v_ == solveset(diff(t**3-18*t**2+96*t, t) < 0, t, S.Reals)),
  tag='الحركة: اتجاه الحركة والسكون'),
# [7g] 2026 #10: use 3 of 3, the FOURTH root times a polynomial with the constant b, f'(1) given (published: cbrt(x)(b - x), cbrt(x)(x^2 + b),
# sqrt(x)(x + b); f6q10: cbrt(x)(2x + b)); options = small integers (the 1/4 of the root dropped: 4; the second term of the product rule
# dropped: -5; the 3 of (3x - b)' lost: -1)
Q('f9q10', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(1)=2$ ، فإنّ قيمة الثابت $b$ هي:", (r'\sqrt[4]{x}\,(3x-b)', x**R(1, 4)*(3*x-b))),
  [O('7', 7), O('4', 4), O('-5', -5), O('-1', -1)],
  r"$f'(x)=\frac14x^{-\frac34}(3x-b)+\sqrt[4]{x}\cdot3$" "\n"
  r"$f'(1)=\frac{3-b}{4}+3=2 \Rightarrow \frac{3-b}{4}=-1 \Rightarrow 3-b=-4 \Rightarrow b=7$",
  truth=lambda: solve(diff(x**R(1, 4)*(3*x-b), x).subs(x, 1)-2, b)[0], tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [7c3] 2025s #3: h = g(x) times an exponential, g from a graph (a smooth curve with a local maximum and a local minimum), h' at the smooth
# maximum (-1, 3) where g' = 0; here e^(2x) (published u3e9q4 has e^(-x) at its maximum x = 3: same steps, chain factor 2 instead of -1);
# options = the chain factor 2 of e^(2x) kept or lost x e^(2(-1)) = e^(-2) vs e^2
Q('f9q11', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $g(x)$. إذا كان: $h(x)=g(x)e^{2x}$ ، فإنّ $h'(-1)$ هي:",
  [O(r'6e^{-2}', 6*exp(-2)), O(r'3e^{-2}', 3*exp(-2)), O(r'6e^{2}', 6*exp(2)), O(r'3e^{2}', 3*exp(2))],
  r"$h'(x)=g'(x)e^{2x}+2g(x)e^{2x}$ ، ومن الشكل: $g(-1)=3$ و $g'(-1)=0$ (قمة ملساء، المماس عندها أفقي)" "\n"
  r"$h'(-1)=(0+2\times3)e^{-2}=6e^{-2}$",
  truth=diff(G9*exp(2*x), x).subs(x, -1), figure=figure('f9q11', fig_curve9(), 3.4, 3.4), tag='المشتقة من التمثيل البياني'),
# [7f] 2025s #7: point on y = k/(x + c) with a domain restriction where f' has a given value; here k < 0 and x > -2, so f' > 0
# (published: 12/(x + 2), x < -2; 8/(x - 1), x < 1); options = which root of (x + 2)^2 = 9 x sign of the y-coordinate
Q('f9q12', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>-2$ ، فإنّ إحداثيَّي النقطة التي يكون عندها $f'(x)=3$ هما:", (r'-\frac{27}{x+2}', -27/(x+2))),
  [O(r'(1,\ -9)', Tuple(1, -9), 'tuple'), O(r'(1,\ 9)', Tuple(1, 9), 'tuple'), O(r'(-5,\ 9)', Tuple(-5, 9), 'tuple'), O(r'(-5,\ -9)', Tuple(-5, -9), 'tuple')],
  r"$f'(x)=\dfrac{27}{(x+2)^2}=3 \Rightarrow (x+2)^2=9 \Rightarrow x+2=\pm3$" "\n"
  r"$x=1$ (يحقّق $x>-2$) أو $x=-5$ (مرفوض) ، و $f(1)=-\dfrac{27}{3}=-9$ ، فالنقطة $(1,\ -9)$",
  truth=lambda: [Tuple(r_, (-27/(x+2)).subs(x, r_)) for r_ in solve(diff(-27/(x+2), x)-3, x) if r_ > -2][0], tag='نقطة بمعلومية قيمة المشتقة'),
# [8d1] 2026 #15: use 1, x = a sec t, y = tan t + c at a special t: x = 5 sec t, y = tan t + 3 at pi/6 (published: 3 sec t, tan t - 1 at pi/3;
# f6q13: 4 csc t, 2 cot t + 1 at pi/4); options = dy/dx vs dx/dy x (sec t)' taken as sec^2 t
Q('f9q13', U3[3], 'medium',
  r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=5\sec t$ ، $y=\tan t+3$ ، حيث: $-\frac{\pi}{2}<t<\frac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ عندما $t=\frac{\pi}{6}$ هو:",
  [O(r'\frac{2}{5}', R(2, 5)), O(r'\frac{5}{2}', R(5, 2)), O(r'\frac{1}{5}', R(1, 5)), O('5', 5)],
  r"$\dfrac{dx}{dt}=5\sec t\tan t$ ، $\dfrac{dy}{dt}=\sec^2t$ ، وعند $t=\frac{\pi}{6}$: $\sec t=\frac{2}{\sqrt3}$ ، $\tan t=\frac{1}{\sqrt3}$" "\n"
  r"$\dfrac{dy}{dx}=\dfrac{\frac43}{5\cdot\frac{2}{\sqrt3}\cdot\frac{1}{\sqrt3}}=\dfrac{\frac43}{\frac{10}{3}}=\dfrac25$",
  truth=(diff(tan(t)+3, t)/diff(5*sec(t), t)).subs(t, pi/6), tag='مشتقة المعادلات الوسيطية'),
# [8f3] 2025 #11: f'(x) of log10 of a product (a - bx)(a + bx), here (3 - 2x)(3 + 2x) with the denominator printed 4x^2 - 9 (published: (1 - 3x)(1 + 3x),
# (2 - x)(2 + x)); options = ln 10 position x sign
Q('f9q14', U3[3], 'medium',
  r"إذا كان: $f(x)=\log\big((3-2x)(3+2x)\big)$ ، $-\frac{3}{2}<x<\frac{3}{2}$ ، فإنّ $f'(x)$ هي:",
  [O(r'\frac{8x}{(4x^{2}-9)\ln 10}', 8*x/((4*x**2-9)*log(10))), O(r'\frac{-8x}{(4x^{2}-9)\ln 10}', -8*x/((4*x**2-9)*log(10))),
   O(r'\frac{8x\cdot\ln 10}{4x^{2}-9}', 8*x*log(10)/(4*x**2-9)), O(r'\frac{-8x\cdot\ln 10}{4x^{2}-9}', -8*x*log(10)/(4*x**2-9))],
  r"$f(x)=\log(9-4x^2)$ ، $f'(x)=\dfrac{-8x}{(9-4x^2)\ln10}$" "\n"
  r"نضرب البسط والمقام في $-1$: $f'(x)=\dfrac{8x}{(4x^2-9)\ln10}$",
  truth=diff(log((3-2*x)*(3+2*x))/log(10), x), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8j] 2025s #9: (f o g)'(a) from a list of four values, f'(-1) the decoy (published: f(3) as the decoy at a = 1; m8q18: g(f(x)) with g'(3));
# options = f' at g(-1) = 2 or at -1 (the decoy) x the chain factor g'(-1) kept or lost
Q('f9q15', U3[3], 'easy',
  r"إذا كان: $h(x)=(f\circ g)(x)$ ، وكان: $g(-1)=2$ ، $g'(-1)=-3$ ، $f'(2)=4$ ، $f'(-1)=6$ ، فإنّ $h'(-1)$ هي:",
  [O('-12', -12), O('-18', -18), O('4', 4), O('6', 6)],
  r"$h'(x)=f'(g(x))\cdot g'(x)$" "\n" r"$h'(-1)=f'(g(-1))\cdot g'(-1)=f'(2)\cdot(-3)=4(-3)=-12$",
  truth=lambda: (lambda G_, GP_, FP_: FP_[G_[-1]]*GP_[-1])({-1: 2}, {-1: -3}, {2: 4, -1: 6}), tag='قاعدة السلسلة من قيم معطاة'),
# [9b2] 2024 #10: dy/dx of x^(1/x^2) by logarithmic differentiation (the quotient rule after ln, as x^(3/x) but with x^2 below), answer in x and y
# (published: x^(3/x), x^(sin x), x^(sqrt x), x^(ln x)); options = factor y kept/forgotten x quotient-rule numerator in the right or reversed order
Q('f9q16', U3[4], 'medium',
  F(r"إذا كانت: $y=«0»\ ,\ x>0$ ، فإنّ ميل المماس لمنحنى العلاقة $y$ عند أيّ نقطة تقع عليها، هو:", (r'x^{\frac{1}{x^{2}}}', x**(1/x**2))),
  [O(r'\frac{y(1-2\ln x)}{x^{3}}', y*(1-2*log(x))/x**3), O(r'\frac{1-2\ln x}{x^{3}}', (1-2*log(x))/x**3),
   O(r'\frac{y(2\ln x-1)}{x^{3}}', y*(2*log(x)-1)/x**3), O(r'\frac{2\ln x-1}{x^{3}}', (2*log(x)-1)/x**3)],
  r"$\ln y=\dfrac{\ln x}{x^2}$ ، فباشتقاق الطرفين: $\dfrac{1}{y}\dfrac{dy}{dx}=\dfrac{\frac1x\cdot x^2-\ln x\cdot2x}{x^4}=\dfrac{1-2\ln x}{x^3}$" "\n"
  r"$\dfrac{dy}{dx}=\dfrac{y(1-2\ln x)}{x^3}$",
  truth=y*diff(log(x)/x**2, x), tag='الاشتقاق اللوغاريتمي'),
# [l4a] E (expected; WB u3-l4 #1), template 2026 #16: x^2 y^2 = 225 at (-5, 3), a negative x-coordinate (published: x^3 y^3 = 125 at (1, 5));
# options = sign (x = -5 substituted without its sign) x ratio y/x vs x/y
Q('f9q17', U3[4], 'easy',
  F(r"إذا كان: $«0»=225$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(-5,\,3)$ هي:", (r'x^{2}y^{2}', x**2*y**2)),
  [O(r'\frac{3}{5}', R(3, 5)), O(r'-\frac{3}{5}', -R(3, 5)), O(r'\frac{5}{3}', R(5, 3)), O(r'-\frac{5}{3}', -R(5, 3))],
  r"$2xy^2+x^2\cdot2y\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{2xy^2}{2x^2y}=-\dfrac{y}{x}$" "\n"
  r"عند $(-5,\,3)$: $\dfrac{dy}{dx}=-\dfrac{3}{-5}=\dfrac35$",
  truth=imp(x**2*y**2-225, (-5, 3)), tag='الاشتقاق الضمني عند نقطة'),
# [10d] 2025 #12: an observer at a height above a straight road watching an object at a constant speed, dtheta/dt when it is right below (figure);
# new context: a photographer on the roof of a building (60 m) filming a bus at 42 km/h (published: bridge and boat, watchtower and runner,
# helicopter and car); options = sign x km/h not converted to m/h
Q('f9q18', U3[5], 'medium',
  r"يقف مصوّر على سطح بناية ارتفاعها $60\ \text{m}$ ، ويصوّر حافلة تتحرّك على طريق مستقيم نحو النقطة الواقعة أسفله بسرعة ثابتة تبلغ $42\ \text{km/h}$ كما في الشكل الآتي، فإنّ معدّل تغيّر الزاوية $\theta$ عندما تكون الحافلة أسفل المصوّر تمامًا هو:",
  [O('-700', -700, units='rad/h'), O('700', 700, units='rad/h'), O('-0.7', -R(7, 10), units='rad/h'), O('0.7', R(7, 10), units='rad/h')],
  r"$\tan\theta=\dfrac{x}{60}$ ، و $\dfrac{dx}{dt}=-42\ \text{km/h}=-42000\ \text{m/h}$ (المسافة تتناقص)" "\n"
  r"$\sec^2\theta\,\dfrac{d\theta}{dt}=\dfrac{1}{60}\cdot\dfrac{dx}{dt}$ ، وعندما تكون أسفله: $x=0$ ، $\theta=0$ ، $\sec^20=1$ ، إذن $\dfrac{d\theta}{dt}=\dfrac{-42000}{60}=-700\ \text{rad/h}$",
  truth=lambda: (diff(atan(X/60), X)*(-42000)).subs(X, 0),
  figure=figure('f9q18', fig_roof9(), 3.6, 2.6), tag='معدلات مرتبطة: معدل تغير زاوية'),
# ---------------- unit 4
# [11a] 2024 #18 (use 1): i^n x sqrt(-k), here n = 0 (mod 4) so i^44 = 1 and the answer is imaginary (published: n = 3, 1, 3 (mod 4);
# f6q19: n = 2 (mod 4)); options = sign (i^44 taken as -1) x real vs imaginary (sqrt(-20) = 2 sqrt5 i vs 2 sqrt5)
Q('f9q19', U4[1], 'easy',
  F(r"قيمة $\left(«0»\right)$ في أبسط صورة هي:", (r'i^{44}\times\sqrt{-20}', I**44*sqrt(-20))),
  [O(r'2\sqrt{5}\,i', 2*sqrt(5)*I), O(r'-2\sqrt{5}\,i', -2*sqrt(5)*I), O(r'2\sqrt{5}', 2*sqrt(5)), O(r'-2\sqrt{5}', -2*sqrt(5))],
  r"$44=4\times11$ (الباقي صفر)، فـ $i^{44}=(i^4)^{11}=1$" "\n" r"$\sqrt{-20}=\sqrt{4\times5}\times\sqrt{-1}=2\sqrt5\,i$ ، والناتج: $1\times2\sqrt5\,i=2\sqrt5\,i$",
  truth=I**44*sqrt(-20), tag='قوى i', lead=NOTE_I(19, 25)),
# [11n] 2026 #19: use 1, z = a + ib with b < 0 and |z| given -> trig form: z = -4 sqrt3 + ib, |z| = 8 (third quadrant, reference angle pi/6;
# published: m3q23 -3 + bi (third quadrant, pi/3), u4e10q3 a - 6i (fourth)); options = sign of the angle (b < 0 ignored: second quadrant)
# x reference angle (pi/6 vs pi/3 from the inverted ratio)
Q('f9q20', U4[1], 'medium',
  r"إذا كان: $z=-4\sqrt{3}+ib$ ، حيث $b<0$ ، وكان: $|z|=8$ ، فإنّ الصورة المثلثية للعدد المركّب $z$ هي:",
  [O(trig('8', r'-\frac{5\pi}{6}'), pol(8, -5*P/6)), O(trig('8', r'\frac{5\pi}{6}'), pol(8, 5*P/6)),
   O(trig('8', r'-\frac{2\pi}{3}'), pol(8, -2*P/3)), O(trig('8', r'\frac{2\pi}{3}'), pol(8, 2*P/3))],
  r"$|z|^2=48+b^2=64 \Rightarrow b^2=16 \Rightarrow b=-4$ (لأن $b<0$)، فـ $z=-4\sqrt3-4i$ في الربع الثالث" "\n"
  r"$\tan\alpha=\dfrac{4}{4\sqrt3}=\dfrac{1}{\sqrt3} \Rightarrow \alpha=\frac{\pi}{6}$ ، و $\text{Arg}(z)=-\pi+\frac{\pi}{6}=-\frac{5\pi}{6}$",
  truth=lambda: -4*sqrt(3) + [r_ for r_ in solve(48+X**2-64, X) if r_ < 0][0]*I, tag='الصورة المثلثية بشروط'),
# [12F] 2026 #20 (z + iw + k): first item of the shared stem, form 1 of the ten pairs (z + iw + k ; zw); options = real part (i^2 = -1 vs +1 in iw)
# x imaginary part (i times -3 written -3i or +3i), as the model
Q('f9q21', U4[2], 'easy',
  r"ناتج $z+iw+3$ هو:",
  [O('7-5i', 7-5*I), O('9-5i', 9-5*I), O('7+i', 7+I), O('9+i', 9+I)],
  r"$iw=i(-3+i)=-3i+i^2=-1-3i$" "\n" r"$z+iw+3=(5-2i)+(-1-3i)+3=7-5i$",
  truth=expand(5-2*I+I*(-3+I)+3), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=5-2i$ ، $w=-3+i$", 21, 22)),
# [12F] 2026 #21 (the product zw): second item of the shared stem (form 1); options = real part (i^2 = -1 vs +1) x imaginary part ((-2i)(-3) = +6i
# or -6i), as the model
Q('f9q22', U4[2], 'medium',
  r"ناتج $zw$ هو:",
  [O('-13+11i', -13+11*I), O('-17+11i', -17+11*I), O('-13-i', -13-I), O('-17-i', -17-I)],
  r"$zw=(5-2i)(-3+i)=-15+5i+6i-2i^2$" "\n" r"$zw=-15+11i+2=-13+11i$",
  truth=expand((5-2*I)*(-3+I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12k] 2026 #22: use 2 of 3, a quotient made PURELY IMAGINARY: (-9 + bi)/(1 + bi) (the model's denominator 1 + bi; the real part of the numerator
# times the conjugate is b^2 - 9, the imaginary part 10b is not zero at b = +-3; f7q23: (64 + bi)/(b + i) real; f3q23: a product made real);
# options = +- list as the model (the root forgotten, 9 halved, the root taken twice)
Q('f9q23', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ القيمتين المُمكنتين للثابت $b$ اللتين تجعلان $z$ عددًا تخيليًّا بحتًا هما:", (r'\dfrac{-9+bi}{1+bi}', (-9+b*I)/(1+b*I))),
  [O(r'\pm 3', S_(3, -3), 'set'), O(r'\pm 9', S_(9, -9), 'set'), O(r'\pm\frac{9}{2}', S_(R(9, 2), -R(9, 2)), 'set'), O(r'\pm\sqrt{3}', S_(sqrt(3), -sqrt(3)), 'set')],
  r"نضرب في مرافق المقام: $(-9+bi)(1-bi)=-9+9bi+bi-b^2i^2=(b^2-9)+10bi$" "\n"
  r"تخيلي بحت: الجزء الحقيقي صفر: $b^2-9=0 \Rightarrow b=\pm3$ (والجزء التخيلي $10b=\pm30\ne0$)",
  truth=lambda: FiniteSet(*[r_ for r_ in solve(re(expand((-9+X*I)*(1-X*I))), X) if im(expand((-9+r_*I)*(1-r_*I))) != 0]),
  tag='قيمة ثابت تجعل العدد حقيقيًا أو تخيليًا'),
# [12g] 2025 #23: square in the plane from two adjacent vertices (here z3 on the IMAGINARY axis, the published uses have it on the real axis)
# -> z1 z4; options = i^2 = -1 vs +1 in the real part x vertex z1 correct or wrong (1 + 9i: the side vector z4 - z3 subtracted from z2)
Q('f9q24', U4[2], 'hard',
  r"يظهر في المستوى المركّب الآتي مربّع رؤوسه الأعداد المركّبة $z_1,\ z_2,\ z_3,\ z_4$. إذا علمت أنّ: $z_2=3+6i$ ، و $z_3=4i$ ، فإنّ ناتج $z_1z_4$ هو:",
  [O('7+11i', 7+11*I), O('13+11i', 13+11*I), O('-7+19i', -7+19*I), O('11+19i', 11+19*I)],
  r"$z_3-z_2=-3-2i$ ، والضلع التالي عمودي عليه وبطوله (دوران بزاوية $\frac{\pi}{2}$ عكس عقارب الساعة): $z_4-z_3=i(-3-2i)=2-3i$" "\n"
  r"$z_4=2+i$ ، $z_1=z_2+(z_4-z_3)=5+3i$ ، و $z_1z_4=(5+3i)(2+i)=10+5i+6i+3i^2=7+11i$",
  truth=lambda: (lambda z2_, z3_: (lambda z4_: expand((z2_+z4_-z3_)*z4_))(z3_+I*(z3_-z2_)))(3+6*I, 4*I),
  figure=figure('f9q24', fig_square9(), 3.2, 3.4), tag='تمثيل العمليات في المستوى المركب'),
# [13f] 2026 #25: use 2, the disc centred off the origin (|z - 1| <= 3, solid) cut by a wedge from the imaginary point -i (rays at pi/4 solid and
# 3 pi/4 dashed; published vertices 1 - i, 1, i, -1 + i; f1q25: -2); options = vertex sign x which ray is strict (the disc common to all, as the model)
IndexQ('f9q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z-1|\le3$ ، $\frac{\pi}{4}\le\text{Arg}(z+i)<\frac{3\pi}{4}$', R9_25),
   T(r'$|z-1|\le3$ ، $\frac{\pi}{4}<\text{Arg}(z+i)\le\frac{3\pi}{4}$', both(disk(1+0j, 3), sector(V9_25, math.pi/4, 3*math.pi/4, lo_open=True))),
   T(r'$|z-1|\le3$ ، $\frac{\pi}{4}\le\text{Arg}(z-i)<\frac{3\pi}{4}$', both(disk(1+0j, 3), sector(-V9_25, math.pi/4, 3*math.pi/4, hi_open=True))),
   T(r'$|z-1|\le3$ ، $\frac{\pi}{4}<\text{Arg}(z-i)\le\frac{3\pi}{4}$', both(disk(1+0j, 3), sector(-V9_25, math.pi/4, 3*math.pi/4, lo_open=True)))],
  r"الدائرة متصلة، مركزها $(1,0)$ ونصف قطرها $3$: $|z-1|\le3$" "\n"
  r"الشعاعان يبدآن من $(0,-1)$ أي العدد $-i$: $\text{Arg}(z+i)$ ؛ الأيمن ($\frac{\pi}{4}$) متصل: $\frac{\pi}{4}\le$ ، والأيسر ($\frac{3\pi}{4}$) متقطّع: $<\frac{3\pi}{4}$",
  truth=region_truth(R9_25, PR9_25, 5), figure=figure('f9q25', fig_region2(R9_25, PR9_25, 5), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
