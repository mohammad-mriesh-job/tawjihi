"""Full-year mock paper 31, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with
its [code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that
papers 1-30 do not ask (BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
from sympy import symbols, Add
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 31, part a1)
F31Q1 = x**3 - 3*x**2 - 9*x - 5                  # f31q1: = (x - 5)(x + 1)^2, the zero 5 given, the quotient a perfect square
F31Q2 = 3*x**3 - 6*x**2 + 4*x - 8                # f31q2: = 3x^2(x - 2) + 4(x - 2) = (x - 2)(3x^2 + 4), by grouping
A31_, B31_, C31_, D31_ = symbols('A B C D')       # f31q3: unknown constants of a decomposition form
FRAC31_3 = (2*x**2 + 5)/(x**2 - 9)**2            # f31q3: (x^2 - 9)^2 = (x - 3)^2 (x + 3)^2, two different repeated factors
STD31_3 = {x - 3, (x - 3)**2, x + 3, (x + 3)**2}  # f31q3: the denominators of the standard form


def std_form31(form):
    """f31q3: True when the form is the standard decomposition of FRAC31_3: a constant over each power of each linear factor
    (both powers of both factors), and constants exist that make it equal to the fraction."""
    ts = Add.make_args(form)
    if any(numer(t_).has(x) for t_ in ts) or {factor(denom(t_)) for t_ in ts} != {factor(d_) for d_ in STD31_3}:
        return False
    eqs = Poly(expand(numer(together(form - FRAC31_3))), x).all_coeffs()
    return linsolve(eqs, [A31_, B31_, C31_, D31_]) != EmptySet


def fig_tri31(fig, ax):
    """f31q5: two right triangles standing on one line (the layout of book S1 p. 49 ex 37): the left one with legs 4 (next to alpha)
    and 3, the right one with legs 6 (next to beta) and 3; their hypotenuse lines meet below the line at the angle gamma."""
    import numpy as np
    from matplotlib.patches import Arc
    ax.set_aspect('equal'); ax.axis('off')
    A_, P_, Q_ = np.array([0.0, 0.0]), np.array([5.0, 0.0]), np.array([9.0, 0.0])
    T1 = np.array([3.2, 2.4])                                  # A T1 = 4, T1 P = 3, right angle at T1
    B_ = Q_ + np.array([3*np.sqrt(5), 0.0])                     # Q B = sqrt(45)
    T2 = B_ + 6*np.array([-2/np.sqrt(5), 1/np.sqrt(5)])        # B T2 = 6, T2 Q = 3, right angle at T2
    G_ = np.array([7.4, -3.2])                                 # where the lines T1 P and T2 Q meet
    col = '#c0392b'
    for p1, p2 in ((A_, B_), (A_, T1), (T1, G_), (B_, T2), (T2, G_)):
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=col, lw=1.6)
    for T_, u1, u2 in ((T1, A_ - T1, P_ - T1), (T2, B_ - T2, Q_ - T2)):
        e1, e2 = 0.45*u1/np.linalg.norm(u1), 0.45*u2/np.linalg.norm(u2)
        sq = [T_ + e1, T_ + e1 + e2, T_ + e2]
        ax.plot([p_[0] for p_ in sq], [p_[1] for p_ in sq], color='#333333', lw=1)

    def lab(p1, p2, s_, side):
        m_ = (p1 + p2)/2
        d_ = (p2 - p1)/np.linalg.norm(p2 - p1)
        n_ = np.array([-d_[1], d_[0]])*side
        ax.text(*(m_ + 0.55*n_), s_, fontsize=13, ha='center', va='center')
    lab(A_, T1, '$4$', 1)
    lab(T1, P_, '$3$', 1)
    lab(Q_, T2, '$3$', 1)
    lab(T2, B_, '$6$', 1)
    al, be = math.degrees(math.atan(3/4)), math.degrees(math.atan(1/2))
    ax.add_patch(Arc(A_, 2.0, 2.0, theta1=0, theta2=al, color='#333333', lw=1))
    ax.text(1.45, 0.42, r'$\alpha$', fontsize=13, ha='center', va='center')
    ax.add_patch(Arc(B_, 2.6, 2.6, theta1=180 - be, theta2=180, color='#333333', lw=1))
    ax.text(B_[0] - 1.85, 0.38, r'$\beta$', fontsize=13, ha='center', va='center')
    g1, g2 = math.degrees(math.atan2(2/math.sqrt(5), 1/math.sqrt(5))), math.degrees(math.atan2(0.8, -0.6))
    ax.add_patch(Arc(G_, 1.6, 1.6, theta1=g1, theta2=g2, color='#333333', lw=1))
    ax.text(G_[0], G_[1] + 1.25, r'$\gamma$', fontsize=13, ha='center', va='center')
    ax.set_xlim(-0.8, B_[0] + 0.8); ax.set_ylim(-3.8, 3.4)


Z31, W31 = 2 - 5*I, 3 + I                        # f31q21-22: the shared z, w
C31_25 = 2 + 1j                                  # f31q25: centre of the ring (the number 2 + i)
R31_25 = both(outside(C31_25, 2, strict=True), disk(C31_25, 3))
PR31_25 = [('arc', C31_25, 3, False, (0.0, 2*math.pi)), ('arc', C31_25, 2, True, (0.0, 2*math.pi))]


A31_1 = [
# ---------------- unit 1
# [bg1.1-2] BOOK gap (not in papers 1-30): a REPEATED zero, the complete factorisation has a squared factor; book S1 p. 16 Ex 4.2, p. 19 (check of
# Ex 5 b), p. 21 ex 8, p. 35 test 8; template 2026 #1 (one zero given -> the others): x = 5 is a zero of x^3 - 3x^2 - 9x - 5, the quotient
# x^2 + 2x + 1 = (x + 1)^2 (the papers' zeros are always distinct: f8q1, f14q1, f29q1); options = which factor is squared (the given one or the
# repeated one) x the sign of the repeated zero ((x + 1)^2 read as (x - 1)^2)
Q('f31q1', U1[1], 'medium',
  F(r"إذا كان $x=5$ أحد أصفار كثير الحدود: $f(x)=«0»$ ، فإنّ التحليل الكامل لـ $f(x)$ هو:", (r'x^{3}-3x^{2}-9x-5', F31Q1)),
  [O(r'(x-5)(x+1)^{2}', (x-5)*(x+1)**2), O(r'(x-5)(x-1)^{2}', (x-5)*(x-1)**2),
   O(r'(x-5)^{2}(x+1)', (x-5)**2*(x+1)), O(r'(x-5)^{2}(x-1)', (x-5)**2*(x-1))],
  r"القسمة التركيبية على $(x-5)$: $1,\ -3,\ -9,\ -5 \to 1,\ 2,\ 1,\ 0$ ، فناتج القسمة $x^2+2x+1$" "\n"
  r"$x^2+2x+1=(x+1)^2$ ، إذن $f(x)=(x-5)(x+1)^2$ ، والصفر $-1$ مكرّر",
  truth=factor(F31Q1), tag='التحليل الكامل لكثير حدود'),
# [bg1.1-10] BOOK gap (not in papers 1-30): factorisation by GROUPING, an irreducible quadratic is left in the complete factorisation; book S1 p. 19
# (check of Ex 5 a), p. 21 ex 10, p. 35 test 17; template 2026 #1 (complete factorisation, options a sign grid): 3x^3 - 6x^2 + 4x - 8 =
# 3x^2(x - 2) + 4(x - 2) = (x - 2)(3x^2 + 4), no zero given (f15q1 only counts the real solutions, f21q3 groups a partial-fraction denominator);
# options = sign of the common factor (x - 2 vs x + 2) x sign slip in the second group (+4 vs -4)
Q('f31q2', U1[1], 'medium',
  F(r"التحليل الكامل لكثير الحدود: $«0»$ هو:", (r'3x^{3}-6x^{2}+4x-8', F31Q2)),
  [O(r'(x-2)(3x^{2}+4)', (x-2)*(3*x**2+4)), O(r'(x+2)(3x^{2}+4)', (x+2)*(3*x**2+4)),
   O(r'(x-2)(3x^{2}-4)', (x-2)*(3*x**2-4)), O(r'(x+2)(3x^{2}-4)', (x+2)*(3*x**2-4))],
  r"بالتجميع: $(3x^3-6x^2)+(4x-8)=3x^2(x-2)+4(x-2)=(x-2)(3x^2+4)$" "\n"
  r"العامل $3x^2+4$ لا يتحلّل (لا أصفار حقيقية له لأنّ $3x^2+4>0$) ، فالتحليل كامل",
  truth=factor(F31Q2), tag='التحليل الكامل لكثير حدود'),
# [bg1.2-5] BOOK gap (not in papers 1-30): TWO DIFFERENT repeated factors, (x^2 - 9)^2 = (x - 3)^2 (x + 3)^2, four constants; book S1 p. 34 ex 27;
# template 2026 #2 «أيُّ الآتية» (the correct form, as f2q3 and f27q3 with one repeated factor); options = list of the three slips: x^2 - 9 kept whole as
# an irreducible quadratic ((Ax + B)/(x^2 - 9) + (Cx + D)/(x^2 - 9)^2), only one factor repeated, the lower powers dropped
IndexQ('f31q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل الصورة الصحيحة لتجزئة المقدار النسبي $«0»$ إلى كسور جزئية، حيث $A$ و $B$ و $C$ و $D$ ثوابت؟", (r'\frac{2x^{2}+5}{(x^{2}-9)^{2}}', FRAC31_3)),
  [O(r'\frac{A}{x-3}+\frac{B}{(x-3)^{2}}+\frac{C}{x+3}+\frac{D}{(x+3)^{2}}', A31_/(x-3)+B31_/(x-3)**2+C31_/(x+3)+D31_/(x+3)**2),
   O(r'\frac{Ax+B}{x^{2}-9}+\frac{Cx+D}{(x^{2}-9)^{2}}', (A31_*x+B31_)/(x**2-9)+(C31_*x+D31_)/(x**2-9)**2),
   O(r'\frac{A}{x-3}+\frac{B}{(x-3)^{2}}+\frac{C}{x+3}', A31_/(x-3)+B31_/(x-3)**2+C31_/(x+3)),
   O(r'\frac{A}{(x-3)^{2}}+\frac{B}{(x+3)^{2}}', A31_/(x-3)**2+B31_/(x+3)**2)],
  r"$(x^2-9)^2=\left((x-3)(x+3)\right)^2=(x-3)^2(x+3)^2$ ، فكلّ من العاملين $(x-3)$ و $(x+3)$ مكرّر مرتين:" "\n"
  r"$\dfrac{A}{x-3}+\dfrac{B}{(x-3)^2}+\dfrac{C}{x+3}+\dfrac{D}{(x+3)^2}$",
  truth=lambda vals: only(vals, std_form31), tag='تجزئة: الصورة الصحيحة للتجزئة'),
# ---------------- unit 2
# [bg2.1-5] BOOK gap (not in papers 1-30): a sine plus a cosine of the same angle written as ONE sine, sin A + cos A = sqrt2 sin(A + pi/4), here with
# A = 3x: sin 3x + cos 3x = sqrt2 sin(3x + pi/4); book S1 p. 48 ex 32; template 2026 #5 (simplest form by a sum/difference formula, read backwards:
# expand each option); options = the coefficient sqrt2 vs sqrt2/2 (the factor sin(pi/4) multiplied instead of divided) x the angle 3x + pi/4 vs
# 3x - pi/4 (= sin 3x - cos 3x)
Q('f31q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\sin 3x+\cos 3x', sin(3*x)+cos(3*x))),
  [O(r'\sqrt{2}\sin\left(3x+\frac{\pi}{4}\right)', sqrt(2)*sin(3*x+P/4)), O(r'\sqrt{2}\sin\left(3x-\frac{\pi}{4}\right)', sqrt(2)*sin(3*x-P/4)),
   O(r'\frac{\sqrt{2}}{2}\sin\left(3x+\frac{\pi}{4}\right)', sqrt(2)/2*sin(3*x+P/4)), O(r'\frac{\sqrt{2}}{2}\sin\left(3x-\frac{\pi}{4}\right)', sqrt(2)/2*sin(3*x-P/4))],
  r"$\sqrt2\sin\left(3x+\frac{\pi}{4}\right)=\sqrt2\left(\sin3x\cos\frac{\pi}{4}+\cos3x\sin\frac{\pi}{4}\right)$" "\n"
  r"و $\cos\frac{\pi}{4}=\sin\frac{\pi}{4}=\frac{\sqrt2}{2}$ ، فالناتج: $\sqrt2\cdot\frac{\sqrt2}{2}\left(\sin3x+\cos3x\right)=\sin3x+\cos3x$",
  truth=sin(3*x)+cos(3*x), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [bg2.1-11] BOOK gap (not in papers 1-30): tan of an angle of a FIGURE of two right triangles, gamma = alpha + beta (handed over in the stem),
# tan alpha = 3/4 and tan beta = 1/2 read from the legs (4, 3 and 6, 3) -> tan gamma = 2; book S1 p. 49 ex 37 (legs 6, 4 and 3, 4 -> 17/6);
# template 2026 #4 (a ratio of a sum from two ratios; f13q5 and f8q5 give the tangents as numbers); options = the denominator 1 - vs 1 +
# tan alpha tan beta (10/11) x tan alpha read inverted, adjacent over opposite (4/3: 11/2, 11/10)
Q('f31q5', U2[1], 'medium',
  r"في الشكل الآتي مثلثان قائمان، إذا كان: $\gamma=\alpha+\beta$ ، فإنّ قيمة $\tan\gamma$ هي:",
  [O('2', 2), O(r'\frac{10}{11}', R(10, 11)), O(r'\frac{11}{2}', R(11, 2)), O(r'\frac{11}{10}', R(11, 10))],
  r"من الشكل: $\tan\alpha=\frac{3}{4}$ (المقابل $3$ والمجاور $4$) ، $\tan\beta=\frac{3}{6}=\frac12$" "\n"
  r"$\tan\gamma=\dfrac{\frac34+\frac12}{1-\frac34\cdot\frac12}=\dfrac{\frac54}{\frac58}=2$",
  truth=lambda: simplify(tan(atan(R(3, 4))+atan(R(1, 2)))), figure=figure('f31q5', fig_tri31, 4.6, 2.3),
  tag='ظل المجموع بمعلومية قيمتي الظل'),
# [bg2.2-4] BOOK gap (not in papers 1-30): power reduction of tan^2 read backwards, (1 + cos 8x)/(1 - cos 8x) = cot^2 4x; book S1 p. 52 (concept box:
# tan^2 = (1 - cos 2theta)/(1 + cos 2theta)), p. 60 ex 34-35; template 2026 #6 «أيُّ الآتية مكافئ» (f14q5: cos^2 only; f4q6, f26q6: first powers);
# options = cot^2 vs tan^2 (the fraction read upside down) x the angle halved or not (4x vs 8x)
Q('f31q6', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{1+\cos 8x}{1-\cos 8x}', (1+cos(8*x))/(1-cos(8*x)))),
  [O(r'\cot^{2}4x', cot(4*x)**2), O(r'\tan^{2}4x', tan(4*x)**2), O(r'\cot^{2}8x', cot(8*x)**2), O(r'\tan^{2}8x', tan(8*x)**2)],
  r"$1+\cos8x=2\cos^2 4x$ ، $1-\cos8x=2\sin^2 4x$" "\n"
  r"$\dfrac{2\cos^2 4x}{2\sin^2 4x}=\cot^2 4x$",
  truth=(1+cos(8*x))/(1-cos(8*x)), tag='تقليص القوة ونصف الزاوية'),
# [bg2.3-9] BOOK gap (not in papers 1-30): a HALF angle and the FULL angle in one equation, the half-angle (power-reduction) identity first:
# 2sin^2(x/2) + sqrt3 sin x = 1 -> 1 - cos x + sqrt3 sin x = 1 -> sqrt3 sin x = cos x -> tan x = 1/sqrt3 in [0, 2pi); book S1 p. 73 ex 26
# (tan(x/2) - sin x = 0), ex 28; template 2026 #8 (the solutions in an interval; f5q7, f24q7, f23q8 have x/2 only); options = the identity
# 2sin^2(x/2) = 1 - cos x vs 1 + cos x (tan x = -1/sqrt3: 5pi/6, 11pi/6) x tan read inverted (cos x/sin x: tan x = sqrt3, -sqrt3)
Q('f31q7', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=1$ في الفترة $[0,\,2\pi)$ هي:", (r'2\sin^{2}\frac{x}{2}+\sqrt{3}\sin x', 2*sin(x/2)**2+sqrt(3)*sin(x))),
  [O(st(r'\frac{\pi}{6}', r'\frac{7\pi}{6}'), S_(P/6, 7*P/6), 'set'), O(st(r'\frac{5\pi}{6}', r'\frac{11\pi}{6}'), S_(5*P/6, 11*P/6), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{4\pi}{3}'), S_(P/3, 4*P/3), 'set'), O(st(r'\frac{2\pi}{3}', r'\frac{5\pi}{3}'), S_(2*P/3, 5*P/3), 'set')],
  r"$2\sin^2\frac{x}{2}=1-\cos x$ ، فالمعادلة: $1-\cos x+\sqrt3\sin x=1 \Rightarrow \sqrt3\sin x=\cos x \Rightarrow \tan x=\frac{1}{\sqrt3}$" "\n"
  r"الظل موجب في الربعين الأول والثالث: $x=\frac{\pi}{6},\ \frac{7\pi}{6}$",
  truth=lambda: sols(2*sin(x/2)**2+sqrt(3)*sin(x)-1, 0, 2*pi), tag='معادلة بنصف الزاوية'),
# [bg2.3-11] BOOK gap (not in papers 1-30): «أيُّ الآتية ليس حلًّا» for an equation that is FACTORED first, cos x tan^2 x - 3 cos x = 0 ->
# cos x (tan^2 x - 3) = 0, and cos x = 0 makes tan undefined (rejected); book S1 p. 74 test q7 (sin x + cos x tan^2 x = 0, 5pi/2); template 2026 #6
# (which value is not a solution; f8q8, f17q8, f23q7 ask it for basic equations); options = three solutions of tan x = +-sqrt3 written beyond
# [0, 2pi) or negative and the rejected 3pi/2 (cos x = 0)
IndexQ('f31q8', U2[3], 'medium',
  F(r"أيُّ الآتية **ليس** حلًّا للمعادلة: $«0»=0$ ؟", (r'\cos x\tan^{2}x-3\cos x', cos(x)*tan(x)**2-3*cos(x))),
  [O(r'\frac{3\pi}{2}', 3*P/2), O(r'\frac{2\pi}{3}', 2*P/3), O(r'-\frac{\pi}{3}', -P/3), O(r'\frac{7\pi}{3}', 7*P/3)],
  r"$\cos x\tan^2x-3\cos x=0 \Rightarrow \cos x\left(\tan^2x-3\right)=0$ ، و $\tan x$ معرّف فقط إذا كان $\cos x\ne0$" "\n"
  r"إذن $\cos x=0$ مرفوض، والحلول من $\tan x=\pm\sqrt3$: $\frac{2\pi}{3}$ ✔ ، $-\frac{\pi}{3}$ ✔ ، $\frac{7\pi}{3}=\frac{\pi}{3}+2\pi$ ✔ ، أما $\frac{3\pi}{2}$ فيجعل $\tan x$ غير معرّف",
  truth=lambda vals: only(vals, lambda v_: not (cos(v_) != 0 and same(tan(v_)**2, 3))), tag='الحل العام: أيّ القيم ليست حلًّا'),
# ---------------- unit 4
# [bg4.1-5] BOOK gap (not in papers 1-30): equality of complex numbers with a SQUARED unknown -> two values; book S1 p. 165 ex 26 (x^2 - 1 + i(2y - 5)
# = 8 + 9i -> x = +-3); template 2024s #20 (equality with x^2 in one part; 11b f4q19, f8q19, f14q19 have linear unknowns only): here the square
# in the IMAGINARY part, (2x - 1) + (y^2 - 4)i = 5 + 21i -> y^2 = 25; options = y^2 = 25 or 17 (-4 moved without its sign) x both roots or the
# positive one only
Q('f31q19', U4[1], 'easy',
  r"إذا كان: $(2x-1)+(y^{2}-4)i=5+21i$ ، حيث $x$ و $y$ عددان حقيقيان، فإنّ قيم $y$ التي تحقّق ذلك هي:",
  [O(r'y=-5,\ y=5', S_(-5, 5), 'set'), O(r'y=5', S_(5), 'set'),
   O(r'y=-\sqrt{17},\ y=\sqrt{17}', S_(-sqrt(17), sqrt(17)), 'set'), O(r'y=\sqrt{17}', S_(sqrt(17)), 'set')],
  r"بمساواة الجزأين التخيليين: $y^2-4=21 \Rightarrow y^2=25$" "\n"
  r"$y=5$ أو $y=-5$ (كلاهما عدد حقيقي يحقّق المساواة)",
  truth=lambda: FiniteSet(*solve(Y**2-4-21, Y)), tag='تساوي عددين مركبين', lead=NOTE_I(19, 25)),
# [11g] 2024s #23 (Arg(c + ia + z) = pi/4 with z given -> a): here the SECOND quadrant, Arg(z + 1 + ai) = 3pi/4 with z = -5 + 2i, so the imaginary
# part equals MINUS the real part (published: pi/4 in f3q20 and f16q20, -pi/2, pi/2 in f1q20, pi in f27q20); options = imaginary part = -real vs
# = real (tan 3pi/4 taken as 1: a = -6) x the 2i of z forgotten (a = 4, -4)
Q('f31q20', U4[1], 'medium',
  r"إذا كان: $z=-5+2i$ ، وكان: $\text{Arg}(z+1+ai)=\frac{3\pi}{4}$ ، حيث $a$ عدد حقيقي، فإنّ قيمة $a$ هي:",
  [O('2', 2), O('-6', -6), O('4', 4), O('-4', -4)],
  r"$z+1+ai=-4+(2+a)i$ ، والسعة $\frac{3\pi}{4}$ في الربع الثاني: الجزء التخيلي موجب ويساوي سالب الجزء الحقيقي" "\n"
  r"$2+a=4 \Rightarrow a=2$",
  truth=lambda: [s_ for s_ in solve(im(expand(-4+(2+X)*I))+re(expand(-4+(2+X)*I)), X) if simplify(arg(-4+(2+s_)*I)-3*pi/4) == 0][0],
  tag='السعة الرئيسة'),
# [12F] 2026 #20-21: shared stem z = 2 - 5i, w = 3 + i; this item asks conj(z) + w/i (a new form: a quotient by i inside the sum, 2025s #19's
# division by i; published: (z - w)/i and (z + w)/(2i) as whole quotients); options = w/i computed as wi (1/i taken as i: real part 1) x the
# conjugate of z taken or forgotten
Q('f31q21', U4[2], 'easy',
  r"ناتج $\bar{z}+\dfrac{w}{i}$ بالصورة القياسية هو:",
  [O('3+2i', 3+2*I), O('1+8i', 1+8*I), O('3-8i', 3-8*I), O('1-2i', 1-2*I)],
  r"$\bar z=2+5i$ ، $\dfrac{w}{i}=\dfrac{3+i}{i}\cdot\dfrac{-i}{-i}=\dfrac{-3i-i^2}{1}=1-3i$" "\n"
  r"$\bar z+\dfrac{w}{i}=(2+5i)+(1-3i)=3+2i$",
  truth=expand(conjugate(Z31)+W31/I), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=2-5i$ ، $w=3+i$", 21, 22)),
# [12F] 2026 #20-21: shared stem z = 2 - 5i, w = 3 + i; this item asks (z - conj(z)) w (a new form: a number minus its own conjugate is purely
# imaginary, 2bi, then the product of 2026 #21); options = real part (i^2 = -1 vs +1: 10 vs -10) x imaginary part (conj(z) - z = +10i taken)
Q('f31q22', U4[2], 'medium',
  r"ناتج $(z-\bar{z})\,w$ بالصورة القياسية هو:",
  [O('10-30i', 10-30*I), O('-10-30i', -10-30*I), O('-10+30i', -10+30*I), O('10+30i', 10+30*I)],
  r"$z-\bar z=(2-5i)-(2+5i)=-10i$" "\n"
  r"$(-10i)(3+i)=-30i-10i^2=10-30i$",
  truth=expand((Z31-conjugate(Z31))*W31), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12e] 2025 #19 (z - k conj z = a + bi -> z): here the CONJUGATE written first with coefficient 1 and z with the coefficient, conj(z) - 3z = 12 - 16i
# -> -2x - 4yi -> z = -6 + 4i (published: z - k conj z with k = 2, 3, 4, 5, 7 and z + k conj z with k = 2, 3, 4); options = the results of three
# conjugate slips: the bar put on 3z instead (z - 3 conj z: -6 - 4i), the bar ignored (-2z: -6 + 8i), conj z read as -z (-4z: -3 + 4i)
Q('f31q23', U4[2], 'medium',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $\bar{z}-3z=12-16i$ ، فإنّ $z$ هو:",
  [O('-6+4i', -6+4*I), O('-6-4i', -6-4*I), O('-6+8i', -6+8*I), O('-3+4i', -3+4*I)],
  r"نفرض $z=x+yi$ ، فيكون $\bar z=x-yi$: $x-yi-3x-3yi=-2x-4yi=12-16i$" "\n"
  r"$-2x=12 \Rightarrow x=-6$ ، $-4y=-16 \Rightarrow y=4$ ، إذن $z=-6+4i$",
  truth=lambda: (lambda s_: s_[X]+I*s_[Y])(solve([re(expand(X-I*Y-3*(X+I*Y)))-12, im(expand(X-I*Y-3*(X+I*Y)))+16], [X, Y])),
  tag='معادلة فيها العدد ومرافقه'),
# [12b2] 2024 #23 (z = r cos(-t) - r i sin(-t), trig form of z^2): here the CUBE, z = 2cos(-pi/9) - 2i sin(-pi/9) -> z^3 = 8(cos(pi/3) + i sin(pi/3))
# (published: z^2 with 5, -pi/5; 3, -2pi/7; sqrt2, -pi/12; z^4 of 2cos(pi/8) - 2i sin(pi/8)); options = modulus cubed vs tripled (8 vs 6) x sign of
# the angle (the printed minus read as the angle -pi/9)
Q('f31q24', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ صورة $z^{3}$ المثلثية هي:", (r'2\cos\left(-\frac{\pi}{9}\right)-2i\sin\left(-\frac{\pi}{9}\right)', 2*cos(-P/9)-2*I*sin(-P/9))),
  [O(r'8\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right)', pol(8, P/3)), O(r'8\left(\cos\left(-\frac{\pi}{3}\right)+i\sin\left(-\frac{\pi}{3}\right)\right)', pol(8, -P/3)),
   O(r'6\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right)', pol(6, P/3)), O(r'6\left(\cos\left(-\frac{\pi}{3}\right)+i\sin\left(-\frac{\pi}{3}\right)\right)', pol(6, -P/3))],
  r"$\cos(-\theta)=\cos\theta$ ، $\sin(-\theta)=-\sin\theta$ ، إذن $z=2\left(\cos\frac{\pi}{9}+i\sin\frac{\pi}{9}\right)$" "\n"
  r"$z^3=2^3\left(\cos\frac{3\pi}{9}+i\sin\frac{3\pi}{9}\right)=8\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right)$",
  truth=expand((2*cos(-P/9)-2*I*sin(-P/9))**3), tag='قوى العدد المركب'),
# [13d] 2025 #25 (annulus, one circle dashed): here the centre in the FIRST quadrant, the number 2 + i, the inner circle (radius 2) dashed and
# the outer (radius 3) solid (published rings: 1 + i with radii 1, 2 in m4; -2 + i with 1, 3 in m7, whose options carry 2 - i; -1 - 2i with 2, 3
# and the inner circle solid in u4e6q10; -1 + i with 2, 4 in u4e8q11; 2i and -2 with 1, 3 in f6q25, f11q25; 1 - 2i half ring m3); options =
# centre sign (|z + 2 + i|) x which circle is strict
IndexQ('f31q25', U4[3], 'medium',
  r"متباينة المحل الهندسي (بدلالة $z$) التي تُمثِّل المنطقة المُظلَّلة في الشكل الآتي هي:",
  [T(r'$2<|z-2-i|\le3$', R31_25),
   T(r'$2\le|z-2-i|<3$', both(outside(C31_25, 2), disk(C31_25, 3, strict=True))),
   T(r'$2<|z+2+i|\le3$', both(outside(-C31_25, 2, strict=True), disk(-C31_25, 3))),
   T(r'$2\le|z+2+i|<3$', both(outside(-C31_25, 2), disk(-C31_25, 3, strict=True)))],
  r"المركز $(2,\,1)$ أي العدد $2+i$: $|z-(2+i)|=|z-2-i|$" "\n"
  r"الدائرة الداخلية (نصف قطرها $2$) متقطّعة: $2<$ ، والخارجية (نصف قطرها $3$) متصلة: $\le3$ ، إذن $2<|z-2-i|\le3$",
  truth=region_truth(R31_25, PR31_25, 6), figure=figure('f31q25', fig_region2(R31_25, PR31_25, 6), 3.4, 3.4),
  tag='منطقة في المستوى المركب من الشكل'),
]
