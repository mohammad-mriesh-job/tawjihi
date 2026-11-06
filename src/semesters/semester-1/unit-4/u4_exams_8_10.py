"""Unit-4 exams 8-10 (imported by u4.py). Every item names its model in the comment above it: 2026 = the 2008-generation
paper; 2026r = 2026 repeaters; 2025/2024/2023 = summer paper 1; 2025s/2024s = supplementary; E = expected (a 2008-book skill the
ministry has not asked yet; WB = exercise-book exercise), written with a ministry template, no harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from s1_helpers import _sketch

PI_ = math.pi


def _end(v_, th_, len_):
    """end point of a drawn ray: from the vertex v_ at the angle th_, of length len_."""
    return v_ + len_*cmath.exp(1j*th_)


def _fig_points(pts, lim):
    """labelled points marked x on a numbered grid (WB u4-l1 #24 style); pts: {name: value}."""
    def draw(fig, ax):
        complex_axes(ax, lim)
        for nm, p_ in pts.items():
            p_ = complex(p_)
            ax.plot(p_.real, p_.imag, 'x', color='#d04a1a', ms=8, mew=1.6, zorder=5)
            ax.text(p_.real + 0.2, p_.imag + 0.22, f'${nm}$', fontsize=12, color='#d04a1a')
    return draw


def _fig_vectors(vecs, lim):
    """numbers drawn as vectors from the origin on a numbered grid (2024s #19, WB u4-l2 #7 style); vecs: (name, value, label offset)."""
    def draw(fig, ax):
        complex_axes(ax, lim)
        for nm, p_, off in vecs:
            p_ = complex(p_)
            ax.annotate('', (p_.real, p_.imag), (0, 0),
                        arrowprops=dict(arrowstyle='-|>', color=LINE, lw=1.8, shrinkA=0, shrinkB=0, mutation_scale=12))
            ax.text(p_.real + off[0], p_.imag + off[1], f'${nm}$', fontsize=13, color=LINE)
    return draw


def _fig_bisector(a_, b_, ends, lim, l_off):
    """line l = perpendicular bisector of AB, A and B marked, equal halves and the right angle marked (2023 #25 style)."""
    def draw(fig, ax):
        complex_axes(ax, lim)
        ax.plot([ends[0].real, ends[1].real], [ends[0].imag, ends[1].imag], color=LINE, lw=1.8)
        ax.text(ends[0].real + l_off[0], ends[0].imag + l_off[1], r'$l$', fontsize=13, color=LINE)
        ax.plot([a_.real, b_.real], [a_.imag, b_.imag], color='#d04a1a', lw=1.1, ls=':')
        for p_, nm, off in ((a_, 'A', (-0.55, 0.15)), (b_, 'B', (0.2, 0.1))):
            ax.plot(p_.real, p_.imag, 'x', color='#d04a1a', ms=8, mew=1.6)
            ax.text(p_.real + off[0], p_.imag + off[1], f'${nm}$', fontsize=11, color='#d04a1a')
        mid = (a_ + b_)/2
        d1 = (b_ - a_)/abs(b_ - a_)
        d2 = d1*1j
        for m_ in ((a_ + mid)/2, (mid + b_)/2):            # equal-length ticks on the two halves
            ax.plot([(m_ - 0.2*d2).real, (m_ + 0.2*d2).real], [(m_ - 0.2*d2).imag, (m_ + 0.2*d2).imag], color='#d04a1a', lw=1.2)
        corner = [mid + 0.32*d1, mid + 0.32*d1 + 0.32*d2, mid + 0.32*d2]    # right-angle mark at the midpoint
        ax.plot([c_.real for c_ in corner], [c_.imag for c_ in corner], color='#d04a1a', lw=1.0)
    return draw


def _circ(c_, r_):
    """descriptive option: a circle given by its centre and radius; the value is (centre, radius)."""
    return T(rf'دائرة مركزها $({latex(re(c_))},\,{latex(im(c_))})$ ونصف قطرها ${latex(r_)}$', (c_, r_))


# ================================================================== EXAM 8
AL8_2 = atan(R(2, 5))                        # u4e8q2: alpha = Arg(5 + 2i)
PT8_4 = {'A': 4 + 3*I, 'B': -2 + 3*I, 'C': -3 + 4*I, 'D': -4 - 3*I}     # u4e8q4: the labelled points
Z8_8, W8_8 = -1 + 2*I, 4 - 3*I               # u4e8q8: the two vectors
A8_10, B8_10 = -3 - 2j, 1 + 2j               # u4e8q10: the bisected segment
L8_10 = [('seg', complex(-5, 4), complex(4, -5), False)]     # y = -x - 1
C8_11 = -1 + 1j                              # u4e8q11: centre of the annulus
R8_11 = both(outside(C8_11, 2, strict=True), disk(C8_11, 4))
PR8_11 = [('arc', C8_11, 4, False, (0.0, 2*PI_)), ('arc', C8_11, 2, True, (0.0, 2*PI_))]

E8 = [
# [11b] 2024s #20: x + y + (x^2 - c) i = a + b i with x > 0 -> y (here x - y); the imaginary parts give x at once, then the real parts give y; options = list as the model (-4 = x = -3 kept, the condition ignored; 8 = x^2 put for x; -2 = sign slip when y is moved)
Q('u4e8q1', U4[1], 'medium',
  F(r"قيمة $y$ الحقيقية التي تحقّق المعادلة: $«0»=«1»$ ، حيث $x>0$ هي: (حيث $i=\sqrt{-1}$)", (r'x-y+(x^{2}-2)\,i', x-y+(x**2-2)*I), (r'1+7\,i', 1+7*I)),
  [O('2', 2), O('-2', -2), O('-4', -4), O('8', 8)],
  r"الجزء التخيلي: $x^2-2=7 \Rightarrow x^2=9 \Rightarrow x=3$ (لأنّ $x>0$)" "\n" r"الجزء الحقيقي: $x-y=1 \Rightarrow 3-y=1 \Rightarrow y=2$",
  truth=lambda: [r_ for r_ in solve(X**2-2-7, X) if r_ > 0][0]-1),
# [11h] 2024 #20: Arg(a + bi) = alpha -> Arg(b + ai) in terms of alpha; options = pi/2 vs pi (the swap taken for a reflection in the imaginary axis) x order (each option is the Arg of a related number)
Q('u4e8q2', U4[1], 'medium',
  r"إذا كان: $\text{Arg}(5+2i)=\alpha$ ، فإنّ $\text{Arg}(2+5i)$ هي:",
  [O(r'\frac{\pi}{2}-\alpha', P/2-AL8_2, sym={'alpha': AL8_2}), O(r'\alpha-\frac{\pi}{2}', AL8_2-P/2, sym={'alpha': AL8_2}),
   O(r'\pi-\alpha', P-AL8_2, sym={'alpha': AL8_2}), O(r'\alpha-\pi', AL8_2-P, sym={'alpha': AL8_2})],
  r"العددان في الربع الأول: $\tan\alpha=\frac25$ ، وسعة $2+5i$ ظلّها $\frac52=\cot\alpha$" "\n" r"إذن $\text{Arg}(2+5i)=\frac{\pi}{2}-\alpha$",
  truth=arg(2+5*I)),
# [l1c] E (expected; WB u4-l1 #27-28), template 2026 #19: trig form of a pure imaginary number; options = axis (imaginary vs real: +-pi/2 vs pi, 0) x sign
Q('u4e8q3', U4[1], 'easy',
  r"الصورة المثلثية للعدد المركّب $z=-7i$ هي:",
  [O(trig('7', r'-\frac{\pi}{2}'), pol(7, -P/2)), O(trig('7', r'\frac{\pi}{2}'), pol(7, P/2)), O(trig('7', r'\pi'), pol(7, P)), O(trig('7', '0'), pol(7, 0))],
  r"$|z|=7$ ، والنقطة $(0,-7)$ على الجزء السالب من المحور التخيلي، إذن $\text{Arg}(z)=-\frac{\pi}{2}$",
  truth=expand(pol(Abs(-7*I), arg(-7*I)))),
# [l1d] E (expected; WB u4-l1 #24), template 2024s #21 (|z| and an Arg interval) with labelled points on a grid as 2024s #19: which point is the number; options = the points (modulus 5 in the wrong quadrant twice; right quadrant with |x| + |y| = 5, the parts added instead of their squares)
IndexQ('u4e8q4', U4[1], 'medium',
  r"يُبيّن المستوى المركّب الآتي النقاط $A,\ B,\ C,\ D$. النقطة التي تُمثِّل العدد المركّب $z$ الذي فيه: $|z|=5$ ، و $\frac{\pi}{2}<\text{Arg}(z)<\pi$ هي:",
  [T(r'النقطة $C$', PT8_4['C']), T(r'النقطة $A$', PT8_4['A']), T(r'النقطة $B$', PT8_4['B']), T(r'النقطة $D$', PT8_4['D'])],
  r"السعة بين $\frac{\pi}{2}$ و $\pi$ تعني الربع الثاني، وفيه النقطتان $B=-2+3i$ و $C=-3+4i$" "\n" r"$|B|=\sqrt{13}$ ، $|C|=\sqrt{9+16}=5$ ، إذن النقطة $C$",
  truth=lambda vals: only(vals, lambda v_: Abs(v_) == 5 and P/2 < arg(v_) < P),
  figure=figure('u4e8q4', _fig_points(PT8_4, 5), 3.2, 3.2)),
# [12d] 2024s #24: (a - bi)^3 in standard form; options = 2 x 2 of i^2 = +1 slips: in the squaring (24 - 28i) x in the second product (30 - 26i), both (36 - 28i)
Q('u4e8q5', U4[2], 'easy',
  F(r"ناتج: $«0»$ هو:", (r'(3-i)^{3}', (3-I)**3)),
  [O('18-26i', 18-26*I), O('30-26i', 30-26*I), O('24-28i', 24-28*I), O('36-28i', 36-28*I)],
  r"$(3-i)^2=9-6i+i^2=8-6i$" "\n" r"$(8-6i)(3-i)=24-8i-18i+6i^2=18-26i$",
  truth=expand((3-I)**3)),
# [12e] 2025 #19: z - k conj(z) = a + bi -> z; options = sign of the imaginary part (z vs conj z) x real and imaginary parts swapped
Q('u4e8q6', U4[2], 'medium',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $z-5\bar{z}=-16+18i$ ، فإنّ $z$ هو:",
  [O('4+3i', 4+3*I), O('4-3i', 4-3*I), O('3+4i', 3+4*I), O('3-4i', 3-4*I)],
  r"نفرض $z=x+yi$: $(x+yi)-5(x-yi)=-4x+6yi=-16+18i$" "\n" r"$-4x=-16 \Rightarrow x=4$ ، $6y=18 \Rightarrow y=3$ ، إذن $z=4+3i$",
  truth=lambda: (lambda e_: (lambda s_: s_[X]+s_[Y]*I)(solve([re(e_), im(e_)], [X, Y])))(expand(X+Y*I-5*(X-Y*I)+16-18*I))),
# [12f5] 2025 #22: 1/z + w/|z|^2 (in one full stem); options = sign of the imaginary part x conjugate used in 1/z or forgotten (5 vs 9); the real part is the same in all four, as the model
Q('u4e8q7', U4[2], 'medium',
  r"إذا كان: $z=3-2i$ ، و $w=4-7i$ ، فإنّ ناتج $\dfrac{1}{z}+\dfrac{w}{13}$ هو:",
  [O(r'\frac{7}{13}-\frac{5}{13}i', R(7, 13)-R(5, 13)*I), O(r'\frac{7}{13}+\frac{5}{13}i', R(7, 13)+R(5, 13)*I),
   O(r'\frac{7}{13}-\frac{9}{13}i', R(7, 13)-R(9, 13)*I), O(r'\frac{7}{13}+\frac{9}{13}i', R(7, 13)+R(9, 13)*I)],
  r"$\dfrac1z=\dfrac{3+2i}{(3-2i)(3+2i)}=\dfrac{3+2i}{13}$" "\n" r"$\dfrac{3+2i}{13}+\dfrac{4-7i}{13}=\dfrac{7-5i}{13}$",
  truth=1/(3-2*I)+(4-7*I)/13),
# [l2e] E (expected; WB u4-l2 #7-8), template 2025 #24 (|z1/z2|) with the numbers read from a figure as 2024s #19: |w/z| for two drawn vectors; options = w/z vs z/w (reciprocal) x root taken or forgotten
Q('u4e8q8', U4[2], 'medium',
  r"معتمدًا المستوى المركّب الآتي الذي يُبيّن العددين المركّبين $z$ و $w$ ، فإنّ قيمة $\left|\dfrac{w}{z}\right|$ هي:",
  [O(r'\sqrt{5}', sqrt(5)), O(r'\frac{1}{\sqrt{5}}', 1/sqrt(5)), O('5', 5), O(r'\frac{1}{5}', R(1, 5))],
  r"من الشكل: $w=4-3i$ ، $z=-1+2i$" "\n" r"$|w|=5$ ، $|z|=\sqrt5$ ، إذن $\left|\dfrac wz\right|=\dfrac{5}{\sqrt5}=\sqrt5$",
  truth=Abs(W8_8/Z8_8), figure=figure('u4e8q8', _fig_vectors((('z', Z8_8, (-0.55, 0.15)), ('w', W8_8, (0.15, -0.5))), 5), 3.2, 3.2)),
# [l2g] E (expected; WB u4-l2 #14-16), template 2023 #23: both square roots of a number with a negative real part (the imaginary part of the root is the larger); options = same vs opposite signs x which part is the larger
Q('u4e8q9', U4[2], 'medium',
  r"الجذران التربيعيان للعدد المركّب $-24+10i$ هما:",
  [O(r'\pm(1+5i)', S_(1+5*I, -1-5*I), 'set'), O(r'\pm(1-5i)', S_(1-5*I, -1+5*I), 'set'), O(r'\pm(5+i)', S_(5+I, -5-I), 'set'), O(r'\pm(5-i)', S_(5-I, -5+I), 'set')],
  r"نفرض $(a+bi)^2=-24+10i$: $a^2-b^2=-24$ ، $2ab=10 \Rightarrow ab=5$" "\n" r"$|a|=1$ ، $|b|=5$ ، والإشارة نفسها لأنّ $ab>0$ ، إذن $\pm(1+5i)$",
  truth=croots(z**2-(-24+10*I))),
# [13b] 2023 #25: perpendicular bisector drawn on a grid with its two points (the line does not pass through O; here a falling line, one point in each of the 1st and 3rd quadrants); options = sign of each point's term
IndexQ('u4e8q10', U4[3], 'medium',
  r"معتمدًا الشكل الآتي، ما معادلة المستقيم $l$ (بدلالة $z$) المُمثَّل بيانيًّا؟",
  [T(r'$|z+3+2i|=|z-1-2i|$', bisector(A8_10, B8_10)), T(r'$|z-3-2i|=|z+1+2i|$', bisector(-A8_10, -B8_10)),
   T(r'$|z+3+2i|=|z+1+2i|$', bisector(A8_10, -B8_10)), T(r'$|z-3-2i|=|z-1-2i|$', bisector(-A8_10, B8_10))],
  r"$l$ عمود منصّف للقطعة $AB$ ، حيث $A(-3,-2)$ أي $-3-2i$ ، و $B(1,2)$ أي $1+2i$" "\n" r"$|z-(-3-2i)|=|z-(1+2i)| \Rightarrow |z+3+2i|=|z-1-2i|$",
  truth=region_truth(bisector(A8_10, B8_10), L8_10, 5),
  figure=figure('u4e8q10', _fig_bisector(A8_10, B8_10, (complex(-5, 4), complex(4, -5)), 5, (0.15, 0.1)), 3.4, 3.4)),
# [13d] 2025 #25: annulus with one circle dashed (here the inner circle dashed and the outer solid); options = centre sign x which circle is strict
IndexQ('u4e8q11', U4[3], 'medium',
  r"متباينة المحل الهندسي (بدلالة $z$) التي تُمثِّل المنطقة المُظلَّلة في الشكل الآتي هي:",
  [T(r'$2<|z+1-i|\le4$', R8_11),
   T(r'$2\le|z+1-i|<4$', both(outside(C8_11, 2), disk(C8_11, 4, strict=True))),
   T(r'$2<|z-1+i|\le4$', both(outside(-C8_11, 2, strict=True), disk(-C8_11, 4))),
   T(r'$2\le|z-1+i|<4$', both(outside(-C8_11, 2), disk(-C8_11, 4, strict=True)))],
  r"المركز $(-1,1)$ أي $-1+i$ ، فنكتب $|z-(-1+i)|=|z+1-i|$" "\n" r"الدائرة الداخلية (نصف القطر $2$) متقطّعة: $2<$ ، والخارجية (نصف القطر $4$) متصلة: $\le4$",
  truth=region_truth(R8_11, PR8_11, 6), figure=figure('u4e8q11', fig_region2(R8_11, PR8_11, 6, marks=((C8_11, ''),)), 3.4, 3.4)),
# [l3b] E (expected; WB u4-l3 #1), template 2023 #25 (locus): |z + 4i| - 2 = 5 is a circle of radius 7 once the 2 is moved; options = centre sign x radius 7 vs the printed 5
IndexQ('u4e8q12', U4[3], 'easy',
  r"المحل الهندسي للنقاط التي تُمثّل العدد المركّب $z$ الذي يُحقّق المعادلة: $|z+4i|-2=5$ هو:",
  [_circ(-4*I, 7), _circ(4*I, 7), _circ(-4*I, 5), _circ(4*I, 5)],
  r"$|z+4i|-2=5 \Rightarrow |z+4i|=7$" "\n" r"$|z-(-4i)|=7$: دائرة مركزها $(0,-4)$ ونصف قطرها $7$",
  truth=lambda vals: only(vals, lambda v_: all(same(Abs(v_[0]+v_[1]*exp(I*t_)+4*I)-2, 5) for t_ in (0, 1, 2, P/2)))),
]


# ================================================================== EXAM 9
Z9_1 = 4 - 2*I                               # u4e9q1: the drawn vector
C9_10 = -2 - 3j                              # u4e9q10: centre of the disc (it touches the imaginary axis)
R9_10 = disk(C9_10, 2)
PR9_10 = [('arc', C9_10, 2, False, (0.0, 2*PI_))]
C9_11 = 2 + 0j                               # u4e9q11: centre of the disc; the two dashed rays start at O, on the circle
R9_11 = both(disk(C9_11, 2), sector(0j, -PI_/4, PI_/4, lo_open=True, hi_open=True))
PR9_11 = [('arc', C9_11, 2, False, (0.0, 2*PI_)), ('seg', 0j, _end(0j, -PI_/4, 6.6), True), ('seg', 0j, _end(0j, PI_/4, 6.6), True), ('open', 0j)]
C9_12, R9_12 = 5 - 12j, 4                    # u4e9q12: the circle

E9 = [
# [11d] 2024s #19: a vector in the Argand plane -> conj z (here in the fourth quadrant); options = coordinates read correctly vs swapped (the point read as -2 + 4i) x the right sign change vs a wrong one (-z = -4 + 2i; the swapped number itself)
Q('u4e9q1', U4[1], 'easy',
  r"معتمدًا المستوى المركّب الآتي الذي يُبيّن العدد المركّب $z$ ، فإنّ مرافق $z$ هو:",
  [O(r'\bar{z}=4+2i', 4+2*I, 'eq'), O(r'\bar{z}=-4+2i', -4+2*I, 'eq'), O(r'\bar{z}=-2-4i', -2-4*I, 'eq'), O(r'\bar{z}=-2+4i', -2+4*I, 'eq')],
  r"من الشكل: $z=4-2i$" "\n" r"المرافق يغيّر إشارة الجزء التخيلي فقط: $\bar z=4+2i$",
  truth=conjugate(Z9_1), figure=figure('u4e9q1', _fig_vectors((('z', Z9_1, (0.15, -0.55)),), 5), 3.0, 3.0)),
# [11f] 2024s #22: r(cos t + i sin t) with a quadrantal t -> standard form (here t = pi); options = real vs imaginary axis (cos and sin values swapped) x sign
Q('u4e9q2', U4[1], 'easy',
  F(r"الصورة القياسية للعدد المركّب: $z=«0»$ هي: (حيث $i=\sqrt{-1}$)", (r'9\left(\cos\pi+i\sin\pi\right)', 9*(cos(P)+I*sin(P)))),
  [O('-9', -9), O('9', 9), O('9i', 9*I), O('-9i', -9*I)],
  r"$\cos\pi=-1$ ، $\sin\pi=0$" "\n" r"$z=9(-1+0\cdot i)=-9$",
  truth=expand(9*cos(pi)+9*I*sin(pi))),
# [11g] 2025 #20: z = alpha + bi, Arg(c + di + kz) = -pi/2 -> alpha (the real part is zero); options = sign x the factor k not divided out
IndexQ('u4e9q3', U4[1], 'medium',
  r"إذا كان: $z=\alpha-2i$ ، وكان: $\text{Arg}(-12+5i+3z)=-\frac{\pi}{2}$ ، فإنّ قيمة الثابت $\alpha$ هي:",
  [O('4', 4), O('-4', -4), O('12', 12), O('-12', -12)],
  r"$-12+5i+3(\alpha-2i)=(3\alpha-12)-i$" "\n" r"السعة $-\frac{\pi}{2}$ تعني أنّ الجزء الحقيقي صفر (والتخيلي $-1<0$): $3\alpha-12=0 \Rightarrow \alpha=4$",
  truth=lambda vals: only(vals, lambda v_: simplify(arg(expand(-12+5*I+3*(v_-2*I)))+pi/2) == 0)),
# [11j] 2025 #21: Arg(z - w) where z - w lands on y = -x (in the second quadrant, as the model; in one full stem); options = the four angles with reference angle pi/4 (w - z, the order reversed, gives -pi/4; the quadrant ignored gives pi/4)
Q('u4e9q4', U4[1], 'easy',
  r"إذا كان: $z=2+3i$ ، و $w=7-2i$ ، فإنّ قيمة $\text{Arg}(z-w)$ هي:",
  [O(r'\frac{3\pi}{4}', 3*P/4), O(r'-\frac{\pi}{4}', -P/4), O(r'\frac{\pi}{4}', P/4), O(r'-\frac{3\pi}{4}', -3*P/4)],
  r"$z-w=(2-7)+(3+2)i=-5+5i$ ، في الربع الثاني، وزاوية الإسناد $\frac{\pi}{4}$" "\n" r"إذن $\text{Arg}(z-w)=\pi-\frac{\pi}{4}=\frac{3\pi}{4}$",
  truth=arg((2+3*I)-(7-2*I))),
# [12f3] 2026r #21: z/w in standard form (in one full stem; w = 2 - 2i, a multiple of the model's 1 - i); options = the same two numbers in four arrangements (conjugate of the answer, conj(z)/w and its negative)
Q('u4e9q5', U4[2], 'medium',
  r"إذا كان: $z=1+7i$ ، $w=2-2i$ ، فإنّ ناتج $\dfrac{z}{w}$ هو:",
  [O(r'-\frac{3}{2}+2i', -R(3, 2)+2*I), O(r'-\frac{3}{2}-2i', -R(3, 2)-2*I), O(r'2-\frac{3}{2}i', 2-R(3, 2)*I), O(r'-2+\frac{3}{2}i', -2+R(3, 2)*I)],
  r"$\dfrac{(1+7i)(2+2i)}{(2-2i)(2+2i)}=\dfrac{2+2i+14i+14i^2}{8}=\dfrac{-12+16i}{8}=-\dfrac32+2i$",
  truth=(1+7*I)/(2-2*I)),
# [12f7] 2024 #21: z^2 - w^2 for two given numbers; options = list of the same form (i^2 = +1 in the squaring: 5 + 10i; the squares added: 5 + 2i; the minus not distributed on -4i: 11 + 2i)
Q('u4e9q6', U4[2], 'medium',
  r"إذا كان: $z=3+i$ ، $w=1-2i$ ، فإنّ قيمة المقدار $z^{2}-w^{2}$ هي:",
  [O('11+10i', 11+10*I), O('5+10i', 5+10*I), O('5+2i', 5+2*I), O('11+2i', 11+2*I)],
  r"$z^2=9+6i-1=8+6i$ ، $w^2=1-4i-4=-3-4i$" "\n" r"$z^2-w^2=(8+3)+(6+4)i=11+10i$",
  truth=expand((3+I)**2-(1-2*I)**2)),
# [12j1] 2026 #23: quadratic with a given complex root (here a negative real part, so the middle term is positive); options = sign of the sum x sum and product swapped
Q('u4e9q7', U4[2], 'easy',
  r"المعادلة التربيعية التي أحد جذريها العدد المركّب $(-2+i)$ هي:",
  [O(r'x^{2}+4x+5=0', x**2+4*x+5, 'rel'), O(r'x^{2}-4x+5=0', x**2-4*x+5, 'rel'),
   O(r'x^{2}+5x+4=0', x**2+5*x+4, 'rel'), O(r'x^{2}-5x+4=0', x**2-5*x+4, 'rel')],
  r"الجذر الآخر هو المرافق $-2-i$ ، المجموع $-4$ ، والضرب $(-2+i)(-2-i)=4+1=5$" "\n" r"$x^2-(-4)x+5=0 \Rightarrow x^2+4x+5=0$",
  truth=expand((x-(-2+I))*(x-(-2-I)))),
# [12k] 2026 #22: (b + ki)/(1 + bi), the two values of b making z real (k = 25, the signs reversed: (b - 25i)/(1 - bi)); options = +- list as the model (the root forgotten; the neighbours of 5 are fillers, checked by substitution)
Q('u4e9q8', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ القيمتين المُمكنتين للثابت $b$ اللتين تجعلان $z$ عددًا حقيقيًّا هما:", (r'\dfrac{b-25i}{1-bi}', (b-25*I)/(1-b*I))),
  [O(r'\pm 5', S_(5, -5), 'set'), O(r'\pm 25', S_(25, -25), 'set'), O(r'\pm 4', S_(4, -4), 'set'), O(r'\pm 6', S_(6, -6), 'set')],
  r"نضرب في مرافق المقام: $(b-25i)(1+bi)=b+b^2i-25i+25b=26b+(b^2-25)i$" "\n" r"حقيقي: $b^2-25=0 \Rightarrow b=\pm5$",
  truth=lambda: FiniteSet(*solve(im(expand((X-25*I)*(1+X*I))), X))),
# [l2a] E (expected; WB u4-l2 #22), template 2025 #24: |(u - ki)/(a + bi)| = m with u negative -> u; options = list (6 = the condition ignored; -10 = the imaginary part ignored, |u - 8i| taken as |u|; -2 = u - 8 = -10, the modulus taken as a difference of the parts)
Q('u4e9q9', U4[2], 'medium',
  r"إذا كان: $\left|\dfrac{u-8i}{3+4i}\right|=2$ ، حيث $u$ عدد حقيقي سالب، فإنّ قيمة $u$ هي:",
  [O('-6', -6), O('6', 6), O('-10', -10), O('-2', -2)],
  r"$|3+4i|=5$ ، إذن $|u-8i|=2\times5=10$" "\n" r"$u^2+64=100 \Rightarrow u^2=36 \Rightarrow u=-6$ (لأنّ $u$ سالب)",
  truth=lambda: [r_ for r_ in solve(sqrt(X**2+64)/Abs(3+4*I)-2, X) if r_ < 0][0]),
# [13c] 2024s #25: closed disc read from the figure, touching an axis as the model; options = centre coordinates swapped x sign of the imaginary part of the centre (strictness and radius common, as the model)
IndexQ('u4e9q10', U4[3], 'easy',
  r"المتباينة (بدلالة $z$) التي تُمثِّل المحل الهندسي المُمثَّل بيانيًّا في الشكل الآتي هي:",
  [T(r'$|z+2+3i|\le2$', R9_10), T(r'$|z+3+2i|\le2$', disk(-3 - 2j, 2)), T(r'$|z+2-3i|\le2$', disk(-2 + 3j, 2)), T(r'$|z+3-2i|\le2$', disk(-3 + 2j, 2))],
  r"المركز $(-2,-3)$ أي $-2-3i$ ، ونصف القطر $2$ ، والدائرة متصلة والداخل مظلّل" "\n" r"$|z-(-2-3i)|\le2 \Rightarrow |z+2+3i|\le2$",
  truth=region_truth(R9_10, PR9_10, 6), figure=figure('u4e9q10', fig_region2(R9_10, PR9_10, 6, marks=((C9_10, ''),)), 3.4, 3.4)),
# [l3e] E (expected; WB u4-l3 #13), template 2026 #25: disc (solid) cut by a wedge whose vertex is the origin, both rays dashed: -pi/4 < Arg(z) < pi/4; options = wedge from O (Arg z) vs from the centre of the disc (Arg(z - 2)) x which boundary is strict
IndexQ('u4e9q11', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z-2|\le2$ ، $-\frac{\pi}{4}<\text{Arg}(z)<\frac{\pi}{4}$', R9_11),
   T(r'$|z-2|<2$ ، $-\frac{\pi}{4}\le\text{Arg}(z)\le\frac{\pi}{4}$', both(disk(C9_11, 2, strict=True), sector(0j, -PI_/4, PI_/4))),
   T(r'$|z-2|\le2$ ، $-\frac{\pi}{4}<\text{Arg}(z-2)<\frac{\pi}{4}$', both(disk(C9_11, 2), sector(C9_11, -PI_/4, PI_/4, lo_open=True, hi_open=True))),
   T(r'$|z-2|<2$ ، $-\frac{\pi}{4}\le\text{Arg}(z-2)\le\frac{\pi}{4}$', both(disk(C9_11, 2, strict=True), sector(C9_11, -PI_/4, PI_/4)))],
  r"الدائرة متصلة، مركزها $(2,0)$ ونصف قطرها $2$: $|z-2|\le2$" "\n"
  r"الشعاعان يبدآن من نقطة الأصل: $\text{Arg}(z)$ ، ويمرّان بالنقطتين $(2,-2)$ و $(2,2)$ ، وهما متقطّعان: $-\frac{\pi}{4}<\text{Arg}(z)<\frac{\pi}{4}$",
  truth=region_truth(R9_11, PR9_11, 5), figure=figure('u4e9q11', fig_region2(R9_11, PR9_11, 5, marks=((C9_11, ''),)), 3.4, 3.4)),
# [l3i] E (expected), template 2023 #24 (greatest Arg on a circle): least |z| on |z - c| = r, the origin outside the circle; options = |c| + r (the greatest), |c| alone, r alone
IndexQ('u4e9q12', U4[3], 'medium',
  r"ما القيمة الصغرى لمقياس الأعداد المركّبة $z$ التي تحقّق المعادلة: $|z-5+12i|=4$ ؟",
  [O('9', 9), O('17', 17), O('13', 13), O('4', 4)],
  r"دائرة مركزها $(5,-12)$ ونصف قطرها $4$ ، وبُعد مركزها عن الأصل $\sqrt{25+144}=13$" "\n" r"أقرب نقطة فيها إلى الأصل على بُعد $13-4=9$",
  truth=lambda vals: only(vals, lambda v_: abs(float(v_)-min(abs(C9_12+R9_12*cmath.exp(1j*t_)) for t_ in np.linspace(0, 2*PI_, 7201))) < 1e-3)),
]


# ================================================================== EXAM 10
V10_10 = 1 + 2j                              # u4e10q10: vertex of the wedge
R10_10 = sector(V10_10, -3*PI_/4, -PI_/4, lo_open=True)
PR10_10 = [('seg', V10_10, _end(V10_10, -3*PI_/4, 8.4), True), ('seg', V10_10, _end(V10_10, -PI_/4, 5.6), False), ('open', V10_10)]
U10_11, V10_11 = 5 + 5*I, 5 - 5*I            # u4e10q11: the two numbers on the circle through O

E10 = [
# [11c] 2024 #19: z = c + ai with |z| given -> the positive a; options = 2 x 2 value grid: (-2)^2 = 4 vs -4 under the root (21 vs 29) x root taken or forgotten
Q('u4e10q1', U4[1], 'easy',
  r"إذا كان: $z=-2+ai$ ، حيث $|z|=5$ ، فإنّ القيمة الموجبة للثابت $a$ هي: (حيث $i=\sqrt{-1}$)",
  [O(r'\sqrt{21}', sqrt(21)), O('21', 21), O(r'\sqrt{29}', sqrt(29)), O('29', 29)],
  r"$\sqrt{4+a^2}=5 \Rightarrow 4+a^2=25 \Rightarrow a^2=21$" "\n" r"القيمة الموجبة: $a=\sqrt{21}$",
  truth=lambda: [r_ for r_ in solve(4+X**2-25, X) if r_ > 0][0]),
# [11l] 2025s #20: |z| and Arg(conj z) given -> standard form of z; options = z vs conj z x cos and sin swapped (the sine of 5pi/6 on the real part: 5 - 5 sqrt3 i; the two values exchanged inside the quadrant of 5pi/6: -5 + 5 sqrt3 i)
Q('u4e10q2', U4[1], 'medium',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $|z|=10$ ، $\text{Arg}(\bar{z})=\frac{5\pi}{6}$ ، فإنّ الصورة القياسية للعدد المركّب $z$ هي:",
  [O(r'-5\sqrt{3}-5i', -5*sqrt(3)-5*I), O(r'-5\sqrt{3}+5i', -5*sqrt(3)+5*I), O(r'5-5\sqrt{3}i', 5-5*sqrt(3)*I), O(r'-5+5\sqrt{3}i', -5+5*sqrt(3)*I)],
  r"$\text{Arg}(z)=-\text{Arg}(\bar z)=-\frac{5\pi}{6}$" "\n" r"$z=10\left(\cos\left(-\frac{5\pi}{6}\right)+i\sin\left(-\frac{5\pi}{6}\right)\right)=10\left(-\frac{\sqrt3}{2}-\frac12i\right)=-5\sqrt3-5i$",
  truth=lambda: conjugate(expand(pol(10, 5*P/6)))),
# [11n] 2026 #19: z = a + ib with a sign condition and |z| given -> trig form (here a > 0, the imaginary part given, the fourth quadrant with reference angle pi/6); options = quadrant (IV vs II, the same negative tangent) x reference angle (pi/6 vs pi/3 from the inverted ratio)
Q('u4e10q3', U4[1], 'medium',
  F(r"إذا كان: $z=«0»$ ، حيث $a>0$ ، وكان: $|z|=12$ ، فإنّ الصورة المثلثية للعدد المركّب $z$ هي:", (r'a-6i', a-6*I)),
  [O(trig('12', r'-\frac{\pi}{6}'), pol(12, -P/6)), O(trig('12', r'\frac{5\pi}{6}'), pol(12, 5*P/6)),
   O(trig('12', r'-\frac{\pi}{3}'), pol(12, -P/3)), O(trig('12', r'\frac{2\pi}{3}'), pol(12, 2*P/3))],
  r"$a^2+36=144 \Rightarrow a=6\sqrt3$ (لأنّ $a>0$) ، فـ $z=6\sqrt3-6i$ في الربع الرابع" "\n"
  r"زاوية الإسناد: $\tan\theta=\dfrac{6}{6\sqrt3}=\dfrac{1}{\sqrt3} \Rightarrow \theta=\frac{\pi}{6}$ ، و $\text{Arg}(z)=-\frac{\pi}{6}$",
  truth=lambda: [r_ for r_ in solve(X**2+36-144, X) if r_ > 0][0]-6*I),
# [l1a] E (expected; WB u4-l1 #1-6), template 2024s #18 (root of a negative fraction in simplest form): the principal root in terms of i; options = root of the denominator taken or not (3 vs 9) x the factor i kept or lost
Q('u4e10q4', U4[1], 'easy',
  F(r"قيمة $«0»$ في أبسط صورة هي: (حيث $i=\sqrt{-1}$)", (r'\sqrt{-\frac{50}{9}}', sqrt(-R(50, 9)))),
  [O(r'\frac{5\sqrt{2}}{3}i', 5*sqrt(2)/3*I), O(r'\frac{5\sqrt{2}}{9}i', 5*sqrt(2)/9*I), O(r'\frac{5\sqrt{2}}{3}', 5*sqrt(2)/3), O(r'\frac{5\sqrt{2}}{9}', 5*sqrt(2)/9)],
  r"$\sqrt{-\frac{50}{9}}=\dfrac{\sqrt{50}}{\sqrt9}\cdot\sqrt{-1}=\dfrac{5\sqrt2}{3}i$",
  truth=sqrt(-R(50, 9))),
# [12a2] 2024 #22: (a - ki)/(1 - mi) = b + ni with real a, b -> a (cross-multiply, equate the parts); options = answering b (3) instead of a (6) x sign
Q('u4e10q5', U4[2], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، حيث $a$ و $b$ ثابتان حقيقيان، فإنّ قيمة الثابت $a$ هي:", (r'\dfrac{a-8i}{1-3i}', (a-8*I)/(1-3*I)), (r'b+i', b+I)),
  [O('6', 6), O('-6', -6), O('3', 3), O('-3', -3)],
  r"$a-8i=(b+i)(1-3i)=(b+3)+(1-3b)i$" "\n" r"التخيلي: $1-3b=-8 \Rightarrow b=3$ ، الحقيقي: $a=b+3=6$",
  truth=lambda: (lambda e_: solve([re(e_), im(e_)], [X, Y], dict=True)[0][X])(expand(X-8*I-(Y+I)*(1-3*I)))),
# [12f6] 2025s #22: z + k conj(w) (in one full stem); options = sign of the real part x sign of the imaginary part (11 + 7i = conj(z) + 3w, the wrong number conjugated; the negatives as the model)
Q('u4e10q6', U4[2], 'easy',
  r"إذا كان: $z=2-i$ ، $w=3+2i$ ، فإنّ ناتج $z+3\bar{w}$ هو:",
  [O('11-7i', 11-7*I), O('11+7i', 11+7*I), O('-11-7i', -11-7*I), O('-11+7i', -11+7*I)],
  r"$\bar w=3-2i$ ، $3\bar w=9-6i$" "\n" r"$z+3\bar w=(2+9)+(-1-6)i=11-7i$",
  truth=expand((2-I)+3*conjugate(3+2*I))),
# [12j2] 2025s #24: a - ki is a root of x^2 - cx + b = 0 -> b (the sum gives a, the product gives b); options = list (21 = (2i)^2 taken as +4; 5 = a; 25 = a^2 alone)
Q('u4e10q7', U4[2], 'medium',
  r"إذا كان: $a-2i$ هو أحد جذور المعادلة: $x^{2}-10x+b=0$ ، حيث $a$ و $b$ عددان حقيقيان، فإنّ قيمة $b$ هي:",
  [O('29', 29), O('21', 21), O('5', 5), O('25', 25)],
  r"الجذر الآخر $a+2i$ ، والمجموع $2a=10 \Rightarrow a=5$" "\n" r"الضرب: $b=(5-2i)(5+2i)=25+4=29$",
  truth=lambda: (lambda e_: solve([re(e_), im(e_)], [X, Y], dict=True)[0][Y])(expand((X-2*I)**2-10*(X-2*I)+Y))),
# [12l] 2026r #25: |z1 z2| for two given numbers (a surd); options = coefficient x radicand as the model (4 sqrt10 = |z1| taken as 2; 2 sqrt10 = |z2| alone; 2 sqrt5 = half the answer, a filler as in the model)
Q('u4e10q8', U4[2], 'easy',
  r"إذا كان: $z_1=1-i$ ، و $z_2=2+6i$ ، فإنّ $|z_1z_2|$ هو:",
  [O(r'4\sqrt{5}', 4*sqrt(5)), O(r'2\sqrt{5}', 2*sqrt(5)), O(r'4\sqrt{10}', 4*sqrt(10)), O(r'2\sqrt{10}', 2*sqrt(10))],
  r"$|z_1|=\sqrt2$ ، $|z_2|=\sqrt{40}$" "\n" r"$|z_1z_2|=\sqrt2\cdot\sqrt{40}=\sqrt{80}=4\sqrt5$",
  truth=Abs(expand((1-I)*(2+6*I)))),
# [l2g] E (expected; WB u4-l2 #14-16), template 2023 #23: both square roots, written as the equation z^2 = a - bi (a positive real part, the parts of the root of opposite signs); options = same vs opposite signs x which part is the larger
Q('u4e10q9', U4[2], 'medium',
  r"حلّا المعادلة: $z^{2}=16-30i$ هما:",
  [O(r'\pm(5-3i)', S_(5-3*I, -5+3*I), 'set'), O(r'\pm(5+3i)', S_(5+3*I, -5-3*I), 'set'), O(r'\pm(3-5i)', S_(3-5*I, -3+5*I), 'set'), O(r'\pm(3+5i)', S_(3+5*I, -3-5*I), 'set')],
  r"نفرض $z=a+bi$: $a^2-b^2=16$ ، $2ab=-30 \Rightarrow ab=-15$" "\n" r"$|a|=5$ ، $|b|=3$ ، والإشارتان مختلفتان لأنّ $ab<0$ ، إذن $z=\pm(5-3i)$",
  truth=croots(z**2-(16-30*I))),
# [13e] 2025s #23: a wedge from a point (open vertex), one ray dashed (here a wedge opening downwards, both angles negative); options = vertex sign x which ray is strict
IndexQ('u4e10q10', U4[3], 'medium',
  r"متباينة المحل الهندسي (بدلالة $z$) التي تُمثِّل المنطقة المُظلَّلة في الشكل الآتي هي:",
  [T(r'$-\frac{3\pi}{4}<\text{Arg}(z-1-2i)\le-\frac{\pi}{4}$', R10_10),
   T(r'$-\frac{3\pi}{4}\le\text{Arg}(z-1-2i)<-\frac{\pi}{4}$', sector(V10_10, -3*PI_/4, -PI_/4, hi_open=True)),
   T(r'$-\frac{3\pi}{4}<\text{Arg}(z+1+2i)\le-\frac{\pi}{4}$', sector(-V10_10, -3*PI_/4, -PI_/4, lo_open=True)),
   T(r'$-\frac{3\pi}{4}\le\text{Arg}(z+1+2i)<-\frac{\pi}{4}$', sector(-V10_10, -3*PI_/4, -PI_/4, hi_open=True))],
  r"رأس المنطقة $(1,2)$ أي العدد $1+2i$ ، فنكتب $\text{Arg}\big(z-(1+2i)\big)=\text{Arg}(z-1-2i)$" "\n"
  r"الشعاع الأيسر ($-\frac{3\pi}{4}$) متقطّع فلا يُشمل: $-\frac{3\pi}{4}<$ ، والأيمن ($-\frac{\pi}{4}$) متصل فيُشمل: $\le-\frac{\pi}{4}$",
  truth=region_truth(R10_10, PR10_10, 5), figure=figure('u4e10q10', fig_region2(R10_10, PR10_10, 5), 3.4, 3.4)),
# [l3g] E (expected; WB u4-l3 #15-16), template 2023 #25 (a locus in z): circle through O, u and v (the angle between u and v is pi/2, so uv is a diameter) -> |z - z1| = r; options = centre sign x radius vs the diameter
IndexQ('u4e10q11', U4[3], 'medium',
  r"إذا كانت: $u=5+5i$ ، و $v=5-5i$ ، فإنّ معادلة الدائرة (بدلالة $z$) التي تمرّ بنقطة الأصل والنقطتين اللتين تُمثّلان العددين $u$ و $v$ هي:",
  [T(r'$|z-5|=5$', (5, 5)), T(r'$|z+5|=5$', (-5, 5)), T(r'$|z-5|=10$', (5, 10)), T(r'$|z+5|=10$', (-5, 10))],
  r"الزاوية بين $u$ و $v$ هي $\frac{\pi}{4}-\left(-\frac{\pi}{4}\right)=\frac{\pi}{2}$ ، فالقطعة بينهما قطر" "\n" r"المركز منتصفها $5$ ، ونصف القطر $\frac{|u-v|}{2}=5$ ، إذن $|z-5|=5$",
  truth=lambda vals: only(vals, lambda v_: all(same(Abs(p_-v_[0]), v_[1]) for p_ in (0, U10_11, V10_11)))),
# [l3h] E (expected), template 2023 #25 (a locus in z): which number lies on the ray Arg(z + 1 - i) = pi/4 (the circle and bisector forms are in u4e2q12, u4e3q9); options = the point on the ray, its backward extension, a point of the ray with the opposite vertex, the vertex itself
IndexQ('u4e10q12', U4[3], 'easy',
  r"أيُّ الأعداد المركّبة الآتية يقع على المحل الهندسي: $\text{Arg}(z+1-i)=\frac{\pi}{4}$ ؟",
  [O('1+3i', 1+3*I), O('-3-i', -3-I), O('3+i', 3+I), O('-1+i', -1+I)],
  r"نعوّض في $z+1-i$: العدد $1+3i$ يعطي $2+2i$ ، وسعته $\frac{\pi}{4}$" "\n" r"$-3-i$ يعطي $-2-2i$ ، و $3+i$ يعطي $4$ ، و $-1+i$ يعطي $0$",
  truth=lambda vals: only(vals, lambda v_: expand(v_+1-I) != 0 and simplify(arg(expand(v_+1-I))-pi/4) == 0)),
]

EXAMS_8_10 = [('الاختبار الثامن', E8), ('الاختبار التاسع', E9), ('الاختبار العاشر', E10)]
