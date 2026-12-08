"""Full-year mock paper 37, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that
papers 1-30 do not ask (BOOK_GAPS.md). Every item is written with a ministry template and no harder than the ministry items of its lesson."""
import cmath
import math
import numpy as np
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part (paper 37, part a1)
F37Q1 = 4*x**3 + 4*x**2 - 5*x - 3               # f37q1: the cubic of the graph, zeros -3/2, -1/2 and 1 (1 read off the grid)
F37Q2 = x**4 + x**3 - 11*x**2 - 9*x + 18        # f37q2: quartic, x = 1 by trial, the quotient x^3 + 2x^2 - 9x - 18 by grouping
N37Q3 = 6*x**2 - 9*x + 5                        # f37q3: numerator
D37Q3 = 2*x**3 - 3*x**2 - 2*x + 3               # f37q3: denominator x^2(2x - 3) - (2x - 3) = (2x - 3)(x - 1)(x + 1)
Z37, W37 = -5 + 5*I, 1 + 3*I                    # f37q21-22: the numbers of the shared stem
U37, V37 = symbols('u v')                       # f37q23: the two complex unknowns of the system
C37_25, V37_25 = -2 + 0j, -2 - 2j               # f37q25: centre of the disc |z + 2| <= 3, vertex of the wedge
R37_25 = both(disk(C37_25, 3), sector(V37_25, math.pi/4, 3*math.pi/4, hi_open=True))
PR37_25 = [('arc', C37_25, 3, False, (0.0, 2*math.pi)), ('seg', V37_25, ray_end(V37_25, math.pi/4, 7.5), False),
           ('seg', V37_25, ray_end(V37_25, 3*math.pi/4, 7.5), True), ('open', V37_25)]


def fig_poly37(f_, xr, yr, label_pos):
    """f37q1: the graph of a polynomial on a square grid (book p. 14 / pp. 15-16 «الدعم البياني»): integer marks on both axes,
    the curve clipped to the window; one zero sits on a grid line, the other two between grid lines."""
    def draw(fig, ax):
        axes_style(ax, (xr[0] - 0.4, xr[1] + 0.4), (yr[0] - 0.4, yr[1] + 0.6), grid=True)
        ax.set_xticks(range(math.ceil(xr[0]), math.floor(xr[1]) + 1)); ax.set_yticks(range(yr[0], yr[1] + 1))
        ax.tick_params(labelsize=7)
        xs = np.linspace(xr[0], xr[1], 800)
        ys = lambdify(x, f_, 'numpy')(xs)
        ys = np.where((ys < yr[0] - 0.4) | (ys > yr[1] + 0.6), np.nan, ys)
        ax.plot(xs, ys, color='#1f5fbf', lw=2)
        ax.text(*label_pos, r'$f(x)$', color='#1f5fbf', fontsize=12)
    return draw


def same37(expr_a, expr_b):
    """expr_a = expr_b at points of (0, pi/2), where every ratio is positive (f37q6: the parser reads ln|u| as ln u)."""
    return all(abs(N((expr_a - expr_b).subs(x, R(j_, 9)))) < 1e-12 for j_ in range(1, 14))


def least_degree37(rts):
    """f37q24: the least degree of a real-coefficient polynomial equation with the given roots (each non-real root brings its
    conjugate: the conjugate-pairs theorem; the fundamental theorem gives one root per degree)."""
    full = set(nsimplify(r_) for r_ in rts) | set(nsimplify(conjugate(r_)) for r_ in rts)
    return len(full)


A37_1 = [
# ---------------- unit 1
# [bg1.1-3] BOOK gap (not in papers 1-30): the graph of the polynomial: a zero read off the graph (an x-intercept on a grid line), then one division and
# the complete factorisation; book S1 p. 14 (graph of Q(x)), pp. 15-16 Ex 4 «الدعم البياني», p. 21 ex 15-16; template 2026 #1 (one zero known, divide, the
# quotient factors over the integers): here the graph of 4x^3 + 4x^2 - 5x - 3 crosses at 1 on a grid line and at -3/2, -1/2 between grid lines;
# options = the zero read with the wrong sign in its factor ((x + 1)) x the signs of the quotient's factors (4x^2 + 8x + 3 as (2x - 1)(2x - 3))
Q('f37q1', U1[1], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران: $f(x)=«0»$ ، فإنّ التحليل الكامل لـ $f(x)$ هو:", (r'4x^{3}+4x^{2}-5x-3', F37Q1)),
  [O('(x-1)(2x+1)(2x+3)', (x-1)*(2*x+1)*(2*x+3)), O('(x+1)(2x+1)(2x+3)', (x+1)*(2*x+1)*(2*x+3)),
   O('(x-1)(2x-1)(2x-3)', (x-1)*(2*x-1)*(2*x-3)), O('(x+1)(2x-1)(2x-3)', (x+1)*(2*x-1)*(2*x-3))],
  r"المنحنى يقطع المحور $x$ عند $x=1$ (على خط الشبكة)، و $f(1)=4+4-5-3=0$ ، فالعامل $(x-1)$" "\n"
  r"$4x^3+4x^2-5x-3=(x-1)(4x^2+8x+3)=(x-1)(2x+1)(2x+3)$",
  truth=factor(F37Q1), figure=figure('f37q1', fig_poly37(F37Q1, (-2, 1.4), (-5, 6), (0.55, 4.3)), 3.6, 3.4),
  tag='التحليل الكامل لكثير حدود'),
# [bg1.1-9] BOOK gap (not in papers 1-30): a quartic with no common factor: one rational zero by trial (x = 1, the coefficients add up to 0), then the cubic
# quotient by grouping, x^2(x + 2) - 9(x + 2); book S1 p. 17 (check of Ex 4 b), p. 21 ex 8, p. 35 test 7-8; template 2026 #1 (the zeros of a polynomial
# equation; options = sets of zeros); options = the signs of the two zeros from the linear factors (x - 1)(x + 2) read as -1, 2 x the root x = -3 of
# x^2 = 9 kept or lost
Q('f37q2', U1[1], 'medium',
  F(r"مجموعة حلّ المعادلة: $«0»=0$ هي:", (r'x^{4}+x^{3}-11x^{2}-9x+18', F37Q2)),
  [O(r'\{-3,\ -2,\ 1,\ 3\}', S_(-3, -2, 1, 3), 'set'), O(r'\{-3,\ -1,\ 2,\ 3\}', S_(-3, -1, 2, 3), 'set'),
   O(r'\{-2,\ 1,\ 3\}', S_(-2, 1, 3), 'set'), O(r'\{-1,\ 2,\ 3\}', S_(-1, 2, 3), 'set')],
  r"مجموع المعاملات $1+1-11-9+18=0$ ، فـ $x=1$ صفر، وناتج القسمة على $(x-1)$ هو $x^3+2x^2-9x-18$" "\n"
  r"$x^3+2x^2-9x-18=x^2(x+2)-9(x+2)=(x+2)(x-3)(x+3)$ ، فالحلول $1,\ -2,\ 3,\ -3$",
  truth=roots(F37Q2), tag='الأصفار النسبية وحل المعادلة'),
# [bg1.2-8] BOOK gap (not in papers 1-30): a NON-MONIC cubic denominator to factor first by grouping into three linear factors, 2x^3 - 3x^2 - 2x + 3 =
# x^2(2x - 3) - (2x - 3) = (2x - 3)(x - 1)(x + 1); book S1 p. 32 ex 7-8; template 2026 #2 «أيُّ الآتية يُمثِّل تجزئة» (published cubic denominators are
# monic, or grouping leaves a quadratic: f18q2, f21q3, f28q3, f29q3); options = the constants over (x - 1) and (x + 1) swapped x the sign of A
Q('f37q3', U1[2], 'hard',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{6x^{2}-9x+5}{2x^{3}-3x^{2}-2x+3}', N37Q3/D37Q3)),
  [O(r'\frac{4}{2x-3}-\frac{1}{x-1}+\frac{2}{x+1}', 4/(2*x-3)-1/(x-1)+2/(x+1)),
   O(r'\frac{4}{2x-3}+\frac{2}{x-1}-\frac{1}{x+1}', 4/(2*x-3)+2/(x-1)-1/(x+1)),
   O(r'-\frac{4}{2x-3}-\frac{1}{x-1}+\frac{2}{x+1}', -4/(2*x-3)-1/(x-1)+2/(x+1)),
   O(r'-\frac{4}{2x-3}+\frac{2}{x-1}-\frac{1}{x+1}', -4/(2*x-3)+2/(x-1)-1/(x+1))],
  r"$2x^3-3x^2-2x+3=x^2(2x-3)-(2x-3)=(2x-3)(x-1)(x+1)$" "\n"
  r"$6x^2-9x+5=A(x-1)(x+1)+B(2x-3)(x+1)+C(2x-3)(x-1)$: عند $x=\frac32$: $5=\frac54A$ ، $A=4$ ؛ عند $x=1$: $2=-2B$ ، $B=-1$ ؛ عند $x=-1$: $20=10C$ ، $C=2$",
  truth=N37Q3/D37Q3, tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i1] 2026 #5: simplest form, a cos SUM with a sin x term, cos(x + 4pi/3) - (sqrt3/2) sin x -> -(1/2) cos x (the sin x terms cancel); earlier uses: f2q4,
# f3q4, f10q4, f15q5, f30q4 (angles pi/6, 2pi/3, pi/3, 5pi/6, 7pi/6; shapes sin(angle - x) + k sin x, sin sum + k cos x, cos difference + k sin x, sin
# difference + k cos x, cos sum + k cos x); here the angle 4pi/3 (never used) and the shape cos sum + k sin x; options = coefficient (1/2 vs sqrt3/2) x
# the surviving function (cos x vs sin x), as the model
Q('f37q4', U2[1], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\cos\left(x+\frac{4\pi}{3}\right)-\frac{\sqrt{3}}{2}\sin x', cos(x+4*pi/3)-sqrt(3)/2*sin(x))),
  [O(r'-\frac{1}{2}\cos x', -cos(x)/2), O(r'-\frac{\sqrt{3}}{2}\cos x', -sqrt(3)/2*cos(x)),
   O(r'-\frac{1}{2}\sin x', -sin(x)/2), O(r'-\frac{\sqrt{3}}{2}\sin x', -sqrt(3)/2*sin(x))],
  r"$\cos\frac{4\pi}{3}=-\frac12$ ، $\sin\frac{4\pi}{3}=-\frac{\sqrt3}{2}$" "\n"
  r"$\cos x\left(-\frac12\right)-\sin x\left(-\frac{\sqrt3}{2}\right)-\frac{\sqrt3}{2}\sin x=-\frac12\cos x$",
  truth=cos(x+4*pi/3)-sqrt(3)/2*sin(x), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [bg2.1-12] BOOK gap (not in papers 1-30): tan(alpha - beta) with ALGEBRAIC tangents, tan alpha = 2x + 1, tan beta = 2x - 1 -> cot(alpha - beta) = 2x^2
# (the difference of the tangents is a number, 1 + their product a square); book S1 p. 49 ex 38; template 2026 #4 (a ratio from given ratios; options =
# reciprocal x a second switch); options = cot vs tan (the reciprocal: 1/(2x^2)) x the denominator 1 + tan alpha tan beta vs 1 - tan alpha tan beta
Q('f37q5', U2[1], 'medium',
  r"إذا كان: $\tan\alpha=2x+1$ ، $\tan\beta=2x-1$ ، فإنّ $\cot(\alpha-\beta)$ يساوي:",
  [O('2x^{2}', 2*x**2), O(r'\frac{1}{2x^{2}}', 1/(2*x**2)), O('1-2x^{2}', 1-2*x**2), O(r'\frac{1}{1-2x^{2}}', 1/(1-2*x**2))],
  r"$\tan(\alpha-\beta)=\dfrac{(2x+1)-(2x-1)}{1+(2x+1)(2x-1)}=\dfrac{2}{1+4x^2-1}=\dfrac{1}{2x^2}$" "\n"
  r"$\cot(\alpha-\beta)=\dfrac{1}{\tan(\alpha-\beta)}=2x^2$",
  truth=lambda: simplify(1/expand_trig(tan(atan(2*x+1)-atan(2*x-1)))), tag='المجموع والفرق بمعلومية نسب في أرباع مختلفة'),
# [bg2.2-9] BOOK gap (not in papers 1-30): logarithms with power reduction, ln(1 + cos 2x) - ln 2 = ln(cos^2 x) = 2 ln|cos x| (the book's
# ln|cos x| = (1/2)(ln|1 + cos 2x| - ln 2) read the other way; the published log item f15q4 uses the Pythagorean identity); book S1 p. 60 ex 36, p. 75
# test q17; template 2026 #6 «أيُّ الآتية مكافئ للمقدار»; options = cos vs sin (1 + cos 2x = 2cos^2 x vs 1 - cos 2x = 2 sin^2 x) x the factor 2 of the
# identity kept or lost (1 + cos 2x written cos^2 x, so -ln 2 is left over); the option set of u2e8q4 (ln|1 + sin x| + ln|1 - sin x|) is avoided
IndexQ('f37q6', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\ln(1+\cos 2x)-\ln 2', log(1+cos(2*x))-log(2))),
  [O(r'2\ln|\cos x|', 2*log(cos(x))), O(r'2\ln|\cos x|-\ln 2', 2*log(cos(x))-log(2)),
   O(r'2\ln|\sin x|', 2*log(sin(x))), O(r'2\ln|\sin x|-\ln 2', 2*log(sin(x))-log(2))],
  r"تقليص القوة: $1+\cos2x=2\cos^2x$" "\n"
  r"$\ln\left(2\cos^2x\right)-\ln2=\ln\dfrac{2\cos^2x}{2}=\ln\left(\cos^2x\right)=2\ln|\cos x|$",
  truth=lambda vals: only(vals, lambda v_: same37(log(1+cos(2*x))-log(2), v_)), tag='تقليص القوة ونصف الزاوية'),
# [e8] E (expected; WB u2-l3 #8: 4 sec^2 x - 9 sec x + 2 = 0), template 2026 #7 (a quadratic in one ratio, one root rejected, a SINGLE solution):
# 2 sec^2 x + sec x = 1 -> (2 sec x - 1)(sec x + 1) = 0, sec x = 1/2 rejected (|sec x| >= 1), sec x = -1 -> x = pi only (earlier uses f9q7: sec x = 2
# -> pi/3, 5pi/3; f15q8: csc x = -2 -> 7pi/6, 11pi/6; published: sec x = -2); options = the rejected root kept as cos x = 1/2 (pi/3, 5pi/3 added) x the
# factoring sign slip (2 sec x + 1)(sec x - 1): sec x = 1 -> 0 (with the root -1/2 kept as cos x = -1/2: 2pi/3, 4pi/3)
Q('f37q7', U2[3], 'medium',
  F(r"مجموعة حلّ المعادلة: $«0»=1$ في الفترة $[0,\,2\pi)$ هي:", (r'2\sec^{2}x+\sec x', 2*sec(x)**2+sec(x))),
  [O(r'\{\pi\}', S_(pi), 'set'), O(r'\{0\}', S_(0), 'set'),
   O(r'\left\{\frac{\pi}{3},\ \pi,\ \frac{5\pi}{3}\right\}', S_(pi/3, pi, 5*pi/3), 'set'),
   O(r'\left\{0,\ \frac{2\pi}{3},\ \frac{4\pi}{3}\right\}', S_(0, 2*pi/3, 4*pi/3), 'set')],
  r"$2\sec^2x+\sec x-1=0 \Rightarrow (2\sec x-1)(\sec x+1)=0$" "\n"
  r"$\sec x=\frac12$ مرفوض لأنّ $|\sec x|\ge1$ ، و $\sec x=-1 \Rightarrow \cos x=-1 \Rightarrow x=\pi$",
  truth=lambda: sols(2*sec(x)**2+sec(x)-1, 0, 2*pi), tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
# [e3] E (expected; WB u2-l3 #3: (1 + cot^2 x)/cot^2 x = 2), template 2026 #8: a Pythagorean identity that collapses to one reciprocal function, here inside
# a PRODUCT, (1 + tan^2 x) cos x = sec^2 x cos x = sec x = -sqrt2 -> cos x = -1/sqrt2, in the interval (-pi, pi) (as f11q7), so the answers are the pair
# -3pi/4 and 3pi/4 (earlier uses: quotients, f14q7 csc^2 x = 4, f22q7 sec x = -2, both in [0, 2pi); published (1 + tan^2 x)/tan^2 x = 4/3; the product
# 3(1 + cot^2 x) sin x is the derivative item u3e9q1, so this one takes tan and cos); options = sec vs csc (cos x or sin x = -1/sqrt2) x the sign kept or lost
Q('f37q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-\sqrt{2}$ في الفترة $(-\pi,\,\pi)$ هي:", (r'\left(1+\tan^{2}x\right)\cos x', (1+tan(x)**2)*cos(x))),
  [O(st(r'-\frac{3\pi}{4}', r'\frac{3\pi}{4}'), S_(-3*pi/4, 3*pi/4), 'set'), O(st(r'-\frac{3\pi}{4}', r'-\frac{\pi}{4}'), S_(-3*pi/4, -pi/4), 'set'),
   O(st(r'-\frac{\pi}{4}', r'\frac{\pi}{4}'), S_(-pi/4, pi/4), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{3\pi}{4}'), S_(pi/4, 3*pi/4), 'set')],
  r"$1+\tan^2x=\sec^2x$ ، و $\sec^2x\cos x=\dfrac{1}{\cos^2x}\cdot\cos x=\sec x$" "\n"
  r"$\sec x=-\sqrt2 \Rightarrow \cos x=-\frac{1}{\sqrt2}$ ، في الربعين الثاني والثالث: $x=\frac{3\pi}{4},\ -\frac{3\pi}{4}$",
  truth=lambda: sols((1+tan(x)**2)*cos(x)+sqrt(2), -pi, pi, closed_lo=False), tag='معادلة فيها مقلوب نسبة'),
# ---------------- unit 4
# [bg4.1-4] BOOK gap (not in papers 1-30): the smaller angle between two numbers when the difference of the principal arguments is ABOVE pi (the angle is
# 2pi - |Arg z1 - Arg z2|), here z1 = -sqrt3 + 3i (2pi/3, 2nd quadrant), z2 = -2 - 2i (-3pi/4, 3rd quadrant): 17pi/12 -> 7pi/12 (published pairs of 11o:
# I-III, II-I, IV-I, I-II, IV-II, III-IV, every difference below pi; unit bank u4e2q7: 13pi/12 -> 11pi/12); book S1 p. 166 ex 47; template 2026 #24;
# options = list: the difference not reduced (17pi/12), the sizes of the arguments subtracted (pi/12), Arg z2 taken in the 4th quadrant (-pi/4: 11pi/12)
Q('f37q19', U4[1], 'medium',
  r"إذا كان: $z_1=-\sqrt{3}+3i$ ، $z_2=-2-2i$ ، فإنّ قياس الزاوية الصغرى المحصورة بين $z_1$ و $z_2$ هو:",
  [O(r'\frac{7\pi}{12}', 7*P/12), O(r'\frac{17\pi}{12}', 17*P/12), O(r'\frac{\pi}{12}', P/12), O(r'\frac{11\pi}{12}', 11*P/12)],
  r"$\text{Arg}(z_1)=\pi-\frac{\pi}{3}=\frac{2\pi}{3}$ ، $\text{Arg}(z_2)=-\left(\pi-\frac{\pi}{4}\right)=-\frac{3\pi}{4}$ ، والفرق $\frac{2\pi}{3}+\frac{3\pi}{4}=\frac{17\pi}{12}>\pi$" "\n"
  r"الزاوية الصغرى: $2\pi-\frac{17\pi}{12}=\frac{7\pi}{12}$",
  truth=smaller_angle(-sqrt(3)+3*I, -2-2*I), tag='الزاوية بين عددين مركبين', lead=NOTE_I(19, 25)),
# [bg4.1-6] BOOK gap (not in papers 1-30): number sets, real and imaginary numbers inside C (book diagram); which of four numbers written with roots of
# negatives and powers of i is REAL: the product sqrt(-2) x sqrt(-8) = (i sqrt2)(2i sqrt2) = -4; book S1 p. 155 (diagram of W, Z, Q, irrationals,
# imaginaries, C); template 2023 #18 (the value of a power of i) with «أيُّ الآتية»; options = list: the SUM of the same two roots (3 sqrt2 i), a perfect
# square under the root (sqrt(-49) = 7i, not 7) and an odd power of i (i^7 = -i)
IndexQ('f37q20', U4[1], 'easy',
  r"أيُّ الأعداد الآتية عدد حقيقي؟",
  [O(r'\sqrt{-2}\times\sqrt{-8}', sqrt(-2)*sqrt(-8)), O(r'\sqrt{-2}+\sqrt{-8}', sqrt(-2)+sqrt(-8)), O(r'\sqrt{-49}', sqrt(-49)), O('i^{7}', I**7)],
  r"$\sqrt{-2}\times\sqrt{-8}=\left(\sqrt2\,i\right)\left(2\sqrt2\,i\right)=4i^2=-4$ عدد حقيقي" "\n"
  r"$\sqrt{-2}+\sqrt{-8}=3\sqrt2\,i$ ، $\sqrt{-49}=7i$ ، $i^7=i^4\cdot i^3=-i$: أعداد تخيلية",
  truth=lambda vals: only(vals, lambda v_: im(expand(v_)) == 0), tag='مجموعات الأعداد: حقيقي أم تخيلي'),
# [12F] 2026 #20-21: shared stem z = -5 + 5i, w = 1 + 3i; this item asks conj(z)/w, a CONJUGATE over w (2026r #21 z/w; published quotients z/w, w/z,
# z/conj(w), z/conj(z), z/(1 + i), (z + w)/(2i), (z - w)/i, (z - w)/(z + w), (conj(z) + w)/(1 + i), 1/z + 1/w, conj(z) + w/i); options = conj(z) used
# or z (1 + 2i = z/w) x multiplied by the conjugate of w or by w itself with the denominator 10 kept (1 - 2i)
Q('f37q21', U4[2], 'medium',
  r"ناتج $\dfrac{\bar{z}}{w}$ بالصورة القياسية هو:",
  [O('-2+i', -2+I), O('1-2i', 1-2*I), O('1+2i', 1+2*I), O('-2-i', -2-I)],
  r"$\bar z=-5-5i$" "\n"
  r"$\dfrac{-5-5i}{1+3i}\cdot\dfrac{1-3i}{1-3i}=\dfrac{-5+15i-5i+15i^2}{1-9i^2}=\dfrac{-20+10i}{10}=-2+i$",
  truth=expand(simplify(conjugate(Z37)/W37)), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=-5+5i$ ، $w=1+3i$", 21, 22)),
# [12F] 2026 #20-21: shared stem z = -5 + 5i, w = 1 + 3i; this item asks w^3, the CUBE of a shared number (2024s #24, (a - bi)^3 in standard form; never
# asked on a shared stem: published z^2 - w^2, w^2, z^2 w, (z + conj(w))^2, (conj z)^2, (z + w)^2, w^2 - 8w; published cubes (3 - i)^3, (1 + 2i)^3,
# (2 - i)^3, (3 - 2i)^3, (-2 + i)^3); options = real part (i^2 = -1 vs +1: -26 vs 28) x imaginary part (i^3 = -i vs +i: -18i vs 36i), as m10q27
Q('f37q22', U4[2], 'medium',
  r"ناتج $w^{3}$ بالصورة القياسية هو:",
  [O('-26-18i', -26-18*I), O('28-18i', 28-18*I), O('-26+36i', -26+36*I), O('28+36i', 28+36*I)],
  r"$w^2=(1+3i)^2=1+6i+9i^2=-8+6i$" "\n"
  r"$w^3=(-8+6i)(1+3i)=-8-24i+6i+18i^2=-26-18i$",
  truth=expand(W37**3), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [bg4.2-5] BOOK gap (not in papers 1-30): a LINEAR SYSTEM of two equations in two complex unknowns, u + iv = 6, u - iv = 2i: adding gives u = 3 + i,
# subtracting gives 2iv = 6 - 2i, v = (3 - i)/i = -1 - 3i (one linear equation only in f27q24; 12e solves z -+ k conj(z) = a + bi); book S1 p. 193 unit
# test 26; template 2025 #19 (a linear equation in a complex number, options in standard form); options = 1/i = -i vs i (-1 + 3i) x the subtraction
# 6 - 2i written 2i - 6 (1 + 3i)
Q('f37q23', U4[2], 'medium',
  r"إذا كان: $u+iv=6$ ، $u-iv=2i$ ، حيث $u$ و $v$ عددان مركبان، فإنّ $v$ يساوي:",
  [O('-1-3i', -1-3*I), O('-1+3i', -1+3*I), O('1+3i', 1+3*I), O('1-3i', 1-3*I)],
  r"بطرح المعادلة الثانية من الأولى: $2iv=6-2i \Rightarrow v=\dfrac{3-i}{i}$" "\n"
  r"$v=\dfrac{3-i}{i}\cdot\dfrac{-i}{-i}=\dfrac{-3i+i^2}{-i^2}=-1-3i$",
  truth=lambda: solve([U37+I*V37-6, U37-I*V37-2*I], [U37, V37], dict=True)[0][V37], tag='نظام معادلتين خطيتين في عددين مركبين'),
# [bg4.2-8] BOOK gap (not in papers 1-30): the fundamental theorem of algebra (a degree-n equation has n roots) with the conjugate pairs of a real
# polynomial: the roots 3, 2 - i, 4i force 2 + i and -4i too, so the least degree is 5; book S1 pp. 174-175 (theorem, table of root types); template
# 2026 #23 (a complex root brings its conjugate) with the small-integer list of 2026 #17; options = list: the given roots only (3), the conjugate of the
# pure imaginary 4i forgotten (4), a «conjugate» added for the real root 3 too (6)
Q('f37q24', U4[2], 'easy',
  r"معادلة كثير حدود معاملاتها أعداد حقيقية، من جذورها الأعداد: $3$ ، $2-i$ ، $4i$ ، فإنّ أقلّ درجة ممكنة لهذه المعادلة هي:",
  [O('5', 5), O('3', 3), O('4', 4), O('6', 6)],
  r"الجذور غير الحقيقية تأتي أزواجًا مترافقة: مع $2-i$ الجذر $2+i$ ، ومع $4i$ الجذر $-4i$" "\n"
  r"الجذور على الأقل: $3,\ 2-i,\ 2+i,\ 4i,\ -4i$ ، فأقلّ درجة $5$",
  truth=lambda: least_degree37([3, 2-I, 4*I]), tag='النظرية الأساسية في الجبر والجذور المترافقة'),
# [13f] 2026 #25: a disc cut by a wedge from a point that is not its centre; earlier uses: f1q25 (|z| <= 4, vertex -2), f9q25 (|z - 1| <= 3, vertex -i),
# f13q25 (|z + 1| <= 3, lower wedge from O), f23q25 (|z + 1 - i| <= 3, vertex -1 - i, rays pi/4 and pi/2); here a disc centred at the real point -2,
# |z + 2| <= 3 (centre never used), cut by the UPWARD right-angled wedge from -2 - 2i, below the centre (vertex never used), between the rays pi/4
# (solid, through O) and 3pi/4 (dashed); options = vertex sign x which ray is strict, as the model
IndexQ('f37q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z+2|\le3$ ، $\frac{\pi}{4}\le\text{Arg}(z+2+2i)<\frac{3\pi}{4}$', R37_25),
   T(r'$|z+2|\le3$ ، $\frac{\pi}{4}<\text{Arg}(z+2+2i)\le\frac{3\pi}{4}$', both(disk(C37_25, 3), sector(V37_25, math.pi/4, 3*math.pi/4, lo_open=True))),
   T(r'$|z+2|\le3$ ، $\frac{\pi}{4}\le\text{Arg}(z-2-2i)<\frac{3\pi}{4}$', both(disk(C37_25, 3), sector(-V37_25, math.pi/4, 3*math.pi/4, hi_open=True))),
   T(r'$|z+2|\le3$ ، $\frac{\pi}{4}<\text{Arg}(z-2-2i)\le\frac{3\pi}{4}$', both(disk(C37_25, 3), sector(-V37_25, math.pi/4, 3*math.pi/4, lo_open=True)))],
  r"الدائرة متصلة، مركزها $(-2,0)$ ونصف قطرها $3$: $|z+2|\le3$" "\n"
  r"الشعاعان يبدآن من $(-2,-2)$ أي العدد $-2-2i$: $\text{Arg}(z+2+2i)$ ؛ الشعاع المتصل ($\frac{\pi}{4}$): $\frac{\pi}{4}\le$ ، والمتقطّع ($\frac{3\pi}{4}$): $<\frac{3\pi}{4}$",
  truth=region_truth(R37_25, PR37_25, 6), figure=figure('f37q25', fig_region2(R37_25, PR37_25, 6), 3.4, 3.4),
  tag='منطقة في المستوى المركب من الشكل'),
]
