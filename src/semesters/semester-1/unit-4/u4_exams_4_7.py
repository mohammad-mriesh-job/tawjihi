"""Unit-4 exams 4-7 (imported by u4.py). Every item names its model in the comment above it: 2026 = the 2008-generation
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


# ================================================================== EXAM 4
V4_11 = 2 - 1j                               # u4e4q11: vertex of the wedge
R4_11 = sector(V4_11, PI_/2, 3*PI_/4, hi_open=True)
PR4_11 = [('seg', V4_11, V4_11 + 6j, False), ('seg', V4_11, _end(V4_11, 3*PI_/4, 8.4), True), ('open', V4_11)]
C4_12, V4_12 = 1 + 1j, 1 - 1j                # u4e4q12: centre of the disc, vertex of the wedge
R4_12 = both(disk(C4_12, 3), sector(V4_12, PI_/4, PI_, hi_open=True))
PR4_12 = [('arc', C4_12, 3, False, (0.0, 2*PI_)), ('seg', V4_12, _end(V4_12, PI_/4, 4.8), False),
          ('seg', V4_12, V4_12 - 3, True), ('open', V4_12)]

E4 = [
# [11e] 2024s #21: z = a + ik with |z| and an Arg interval -> k (here the third quadrant); options = sign (quadrant from the interval) x magnitude (sqrt(100 - 25) vs sqrt(10 - 5), the moduli subtracted without squaring)
Q('u4e4q1', U4[1], 'medium',
  F(r"إذا كان: $z=«0»$ ، وكان: $|z|=10$ ، و $-\pi<\text{Arg}(z)<-\frac{\pi}{2}$ ، فإنّ قيمة الثابت $k$ هي: (حيث $i=\sqrt{-1}$)", (r'-5+ik', -5+I*k)),
  [O(r'-5\sqrt{3}', -5*sqrt(3)), O(r'5\sqrt{3}', 5*sqrt(3)), O(r'-\sqrt{5}', -sqrt(5)), O(r'\sqrt{5}', sqrt(5))],
  r"$25+k^2=100 \Rightarrow k^2=75 \Rightarrow k=\pm5\sqrt3$" "\n"
  r"السعة بين $-\pi$ و $-\frac{\pi}{2}$ تعني الربع الثالث، فالجزء التخيلي سالب: $k=-5\sqrt3$",
  truth=lambda: [r_ for r_ in solve(25+X**2-100, X) if -pi < arg(-5+I*r_) < -pi/2][0]),
# [11n] 2026 #19: z = a + ib with a sign condition and |z| given -> trig form (here the second quadrant, b > 0); options = quadrant (II vs IV, the same negative tangent) x reference angle (pi/3 vs pi/6 from the inverted ratio)
Q('u4e4q2', U4[1], 'medium',
  F(r"إذا كان: $z=«0»$ ، حيث $b>0$ ، وكان: $|z|=8$ ، فإنّ الصورة المثلثية للعدد المركّب $z$ هي:", (r'-4+ib', -4+I*b)),
  [O(trig('8', r'\frac{2\pi}{3}'), pol(8, 2*P/3)), O(trig('8', r'-\frac{\pi}{3}'), pol(8, -P/3)),
   O(trig('8', r'\frac{5\pi}{6}'), pol(8, 5*P/6)), O(trig('8', r'-\frac{\pi}{6}'), pol(8, -P/6))],
  r"$16+b^2=64 \Rightarrow b=4\sqrt3$ (لأنّ $b>0$) ، فـ $z=-4+4\sqrt3\,i$ في الربع الثاني" "\n"
  r"زاوية الإسناد: $\tan\theta=\dfrac{4\sqrt3}{4}=\sqrt3 \Rightarrow \theta=\frac{\pi}{3}$ ، و $\text{Arg}(z)=\pi-\frac{\pi}{3}=\frac{2\pi}{3}$",
  truth=lambda: -4+I*[r_ for r_ in solve(16+X**2-64, X) if r_ > 0][0]),
# [11o] 2026 #24: smaller angle between two numbers in the lower half-plane (4th and 3rd quadrants), difference of the arguments below pi; options = |Arg z2| alone, |Arg z1| alone, the reference angles subtracted
Q('u4e4q3', U4[1], 'medium',
  r"إذا كان: $z_1=2-2i$ ، $z_2=-\sqrt{3}-i$ ، فإنّ قياس الزاوية الصغرى المحصورة بين $z_1$ و $z_2$ هو:",
  [O(r'\frac{7\pi}{12}', 7*P/12), O(r'\frac{5\pi}{6}', 5*P/6), O(r'\frac{\pi}{4}', P/4), O(r'\frac{\pi}{12}', P/12)],
  r"$\text{Arg}(z_1)=-\frac{\pi}{4}$ (الربع الرابع) ، $\text{Arg}(z_2)=-\pi+\frac{\pi}{6}=-\frac{5\pi}{6}$ (الربع الثالث)" "\n"
  r"الزاوية الصغرى: $\left|-\frac{\pi}{4}+\frac{5\pi}{6}\right|=\frac{7\pi}{12}$ (وهي أقل من $\pi$)",
  truth=smaller_angle(2-2*I, -sqrt(3)-I)),
# [11p] 2026r #20: the real a from Arg(a + bi) = special angle (a + sqrt3 i at pi/3 is in m5q25); options = list as the model (tan inverted, |z| from sin, its negative)
IndexQ('u4e4q4', U4[1], 'easy',
  r"إذا كان: $z=a+3i$ ، وكان: $\text{Arg}(z)=\frac{\pi}{6}$ ، فإنّ قيمة الثابت $a$ هي:",
  [O(r'3\sqrt{3}', 3*sqrt(3)), O(r'\sqrt{3}', sqrt(3)), O('6', 6), O('-6', -6)],
  r"$\tan\frac{\pi}{6}=\dfrac{3}{a} \Rightarrow \dfrac{1}{\sqrt3}=\dfrac{3}{a} \Rightarrow a=3\sqrt3$ (موجب لأنّ السعة في الربع الأول)",
  truth=lambda vals: only(vals, lambda v_: simplify(arg(v_+3*I)-pi/6) == 0)),
# [12a1] 2023 #21: (a^2 + b^2)/(a + bi) = p + qi -> a x b (the quotient is the conjugate a - bi); options = product vs sum x sign of b (the quotient read as a + bi)
Q('u4e4q5', U4[2], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، حيث $a$ و $b$ عددان حقيقيان لا يساوي أيٌّ منهما الصفر، فإنّ قيمة $a\times b$ هي:", (r'\dfrac{a^{2}+b^{2}}{a+bi}', (a**2+b**2)/(a+b*I)), (r'5-2i', 5-2*I)),
  [O('10', 10), O('-10', -10), O('7', 7), O('3', 3)],
  r"$a^2+b^2=(a+bi)(a-bi)$ ، إذن $\dfrac{a^2+b^2}{a+bi}=a-bi=5-2i$" "\n" r"$a=5$ ، $-b=-2 \Rightarrow b=2$ ، و $a\times b=10$",
  truth=lambda: [s_[X]*s_[Y] for s_ in solve([re(expand((5-2*I)*(X+Y*I)))-(X**2+Y**2), im(expand((5-2*I)*(X+Y*I)))], [X, Y], dict=True) if s_[X] != 0][0]),
# [12b1] 2023 #22: two numbers in trig form with unlike arguments, here the product; options = moduli multiplied vs added x arguments added vs subtracted
Q('u4e4q6', U4[2], 'easy',
  F(r"إذا كان: $z_1=«0»$ ، $z_2=«1»$ ، فإنّ $z_1z_2$ هو:",
    (r'4\left(\cos\frac{\pi}{9}+i\sin\frac{\pi}{9}\right)', pol(4, P/9)), (r'5\left(\cos\frac{2\pi}{9}+i\sin\frac{2\pi}{9}\right)', pol(5, 2*P/9))),
  [O(trig('20', r'\frac{\pi}{3}'), pol(20, P/3)), O(trig('20', r'\frac{\pi}{9}'), pol(20, P/9)),
   O(trig('9', r'\frac{\pi}{3}'), pol(9, P/3)), O(trig('9', r'\frac{\pi}{9}'), pol(9, P/9))],
  r"عند الضرب نضرب المقياسين: $4\times5=20$ ، ونجمع السعتين: $\frac{\pi}{9}+\frac{2\pi}{9}=\frac{\pi}{3}$",
  truth=pol(4, P/9)*pol(5, 2*P/9)),
# [12c] 2024 #24: a - i sqrt3 (a > 0) is a square root of 2 - 2i sqrt15 -> a; options = same-kind surds (sqrt3 dropped from 2a sqrt3 = 2 sqrt15; multiplied by sqrt3 instead of divided; the given sqrt3 itself)
Q('u4e4q7', U4[2], 'medium',
  F(r"إذا كان: $«0»$ ، $a>0$ هو أحد الجذرين التربيعيين للعدد المركّب $«1»$ ، فإنّ قيمة الثابت الحقيقي $a$ هي:", (r'a-i\sqrt{3}', a-I*sqrt(3)), (r'2-2i\sqrt{15}', 2-2*sqrt(15)*I)),
  [O(r'\sqrt{5}', sqrt(5)), O(r'\sqrt{15}', sqrt(15)), O(r'3\sqrt{5}', 3*sqrt(5)), O(r'\sqrt{3}', sqrt(3))],
  r"$(a-i\sqrt3)^2=a^2-3-2a\sqrt3\,i=2-2\sqrt{15}\,i$" "\n" r"$a^2-3=2 \Rightarrow a^2=5 \Rightarrow a=\sqrt5$ (لأنّ $a>0$) ، وتحقّق: $2\sqrt5\cdot\sqrt3=2\sqrt{15}$",
  truth=lambda: [d_[X] for d_ in solve(expand((X-I*sqrt(3))**2-(2-2*sqrt(15)*I)), X, dict=True) if d_[X] > 0][0]),
# [12h] 2025 #24: z1 = a + pi, z2 given, |z1/z2| = k -> +-p; options = +- pairs from the numbers in play (the ratio 4, the real part 12, |z1| = 20, the answer 16)
Q('u4e4q8', U4[2], 'medium',
  r"إذا كان: $z_1=12+pi$ ، و $z_2=3-4i$ ، وكان: $\left|\dfrac{z_1}{z_2}\right|=4$ ، فإنّ القيمتين المُمكنتين للثابت $p$ هما:",
  [O(r'\pm 16', S_(16, -16), 'set'), O(r'\pm 4', S_(4, -4), 'set'), O(r'\pm 12', S_(12, -12), 'set'), O(r'\pm 20', S_(20, -20), 'set')],
  r"$|z_2|=\sqrt{9+16}=5$ ، و $\dfrac{|z_1|}{|z_2|}=4 \Rightarrow |z_1|=20$" "\n" r"$144+p^2=400 \Rightarrow p^2=256 \Rightarrow p=\pm16$",
  truth=lambda: FiniteSet(*solve(sqrt(144+X**2)/Abs(3-4*I)-4, X))),
# [l2d] E (expected; WB u4-l2 #20), template 2023 #22: z^3 for z given in trig form; options = modulus cubed vs tripled (8 vs 6) x angle tripled or not
Q('u4e4q9', U4[2], 'easy',
  F(r"إذا كان: $z=«0»$ ، فإنّ الصورة المثلثية للعدد $z^{3}$ هي:", (r'2\left(\cos\frac{\pi}{12}+i\sin\frac{\pi}{12}\right)', pol(2, P/12))),
  [O(trig('8', r'\frac{\pi}{4}'), pol(8, P/4)), O(trig('8', r'\frac{\pi}{12}'), pol(8, P/12)),
   O(trig('6', r'\frac{\pi}{4}'), pol(6, P/4)), O(trig('6', r'\frac{\pi}{12}'), pol(6, P/12))],
  r"نضرب المقاييس: $2\times2\times2=8$ ، ونجمع السعات: $3\times\frac{\pi}{12}=\frac{\pi}{4}$" "\n" r"$z^3=8\left(\cos\frac{\pi}{4}+i\sin\frac{\pi}{4}\right)$",
  truth=expand(pol(2, P/12)**3)),
# [13a] 2023 #24: greatest Arg on |z - c| = r with |c| = 2r (the centre in the second quadrant, its signs flipped as the model); options = multiples of pi/6 (the least value, Arg of the centre, the half-angle alone)
Q('u4e4q10', U4[3], 'hard',
  r"ما القيمة العظمى لسعة الأعداد المركّبة $z$ التي تحقّق المعادلة: $|z+\sqrt{3}-i|=1$ ؟ (حيث $-\pi<\text{Arg}(z)\le\pi$)",
  [O(r'\pi', P), O(r'\frac{2\pi}{3}', 2*P/3), O(r'\frac{5\pi}{6}', 5*P/6), O(r'\frac{\pi}{6}', P/6)],
  r"دائرة مركزها $(-\sqrt3,1)$ ونصف قطرها $1$ ، وبُعد المركز عن الأصل $2$ وسعته $\frac{5\pi}{6}$" "\n"
  r"المماس من الأصل يصنع مع الخط الواصل إلى المركز زاوية $\alpha$: $\sin\alpha=\frac12 \Rightarrow \alpha=\frac{\pi}{6}$ ، فالعظمى $\frac{5\pi}{6}+\frac{\pi}{6}=\pi$",
  truth=atan2(1, -sqrt(3))+asin(R(1, 2))),
# [13e] 2025s #23: a wedge from a point (open vertex), one ray dashed; options = vertex sign x which ray is strict
IndexQ('u4e4q11', U4[3], 'medium',
  r"متباينة المحل الهندسي (بدلالة $z$) التي تُمثِّل المنطقة المُظلَّلة في الشكل الآتي هي:",
  [T(r'$\frac{\pi}{2}\le\text{Arg}(z-2+i)<\frac{3\pi}{4}$', R4_11),
   T(r'$\frac{\pi}{2}<\text{Arg}(z-2+i)\le\frac{3\pi}{4}$', sector(V4_11, PI_/2, 3*PI_/4, lo_open=True)),
   T(r'$\frac{\pi}{2}\le\text{Arg}(z+2-i)<\frac{3\pi}{4}$', sector(-V4_11, PI_/2, 3*PI_/4, hi_open=True)),
   T(r'$\frac{\pi}{2}<\text{Arg}(z+2-i)\le\frac{3\pi}{4}$', sector(-V4_11, PI_/2, 3*PI_/4, lo_open=True))],
  r"رأس المنطقة $(2,-1)$ أي العدد $2-i$ ، فنكتب $\text{Arg}\big(z-(2-i)\big)=\text{Arg}(z-2+i)$" "\n"
  r"الشعاع الرأسي ($\frac{\pi}{2}$) متصل فيُشمل: $\frac{\pi}{2}\le$ ، والشعاع المائل ($\frac{3\pi}{4}$) متقطّع فلا يُشمل: $<\frac{3\pi}{4}$",
  truth=region_truth(R4_11, PR4_11, 5), figure=figure('u4e4q11', fig_region2(R4_11, PR4_11, 5), 3.4, 3.4)),
# [13f] 2026 #25: disc (solid) cut by a wedge whose vertex is not the centre, one ray dashed; options = vertex sign x which ray is strict (the disc common to all, as the model)
IndexQ('u4e4q12', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z-1-i|\le3$ ، $\frac{\pi}{4}\le\text{Arg}(z-1+i)<\pi$', R4_12),
   T(r'$|z-1-i|\le3$ ، $\frac{\pi}{4}<\text{Arg}(z-1+i)\le\pi$', both(disk(C4_12, 3), sector(V4_12, PI_/4, PI_, lo_open=True))),
   T(r'$|z-1-i|\le3$ ، $\frac{\pi}{4}\le\text{Arg}(z+1-i)<\pi$', both(disk(C4_12, 3), sector(-V4_12, PI_/4, PI_, hi_open=True))),
   T(r'$|z-1-i|\le3$ ، $\frac{\pi}{4}<\text{Arg}(z+1-i)\le\pi$', both(disk(C4_12, 3), sector(-V4_12, PI_/4, PI_, lo_open=True)))],
  r"الدائرة متصلة، مركزها $(1,1)$ أي العدد $1+i$ ، ونصف قطرها $3$: $|z-1-i|\le3$" "\n"
  r"الشعاعان يبدآن من $(1,-1)$ أي العدد $1-i$: $\text{Arg}(z-1+i)$ ؛ المائل ($\frac{\pi}{4}$) متصل: $\frac{\pi}{4}\le$ ، والأفقي إلى اليسار ($\pi$) متقطّع: $<\pi$",
  truth=region_truth(R4_12, PR4_12, 5), figure=figure('u4e4q12', fig_region2(R4_12, PR4_12, 5), 3.4, 3.4)),
]


# ================================================================== EXAM 5
A5_10, B5_10 = -2 + 3j, 2 + 1j               # u4e5q10: the bisected segment
L5_10 = [('seg', complex(-3.5, -5), complex(1.5, 5), False)]     # y = 2x + 2
V5_11 = 1 + 0j                               # u4e5q11: vertex of the wedge (the disc is centred at O)
R5_11 = both(disk(0j, 3), sector(V5_11, -PI_/2, 3*PI_/4, lo_open=True))
PR5_11 = [('arc', 0j, 3, False, (0.0, 2*PI_)), ('seg', V5_11, V5_11 - 3.6j, True),
          ('seg', V5_11, _end(V5_11, 3*PI_/4, 4.4), False), ('open', V5_11)]


def fig_bisector5():
    """line l = perpendicular bisector of AB, A and B marked, equal halves and the right angle marked (2023 #25 style)."""
    def draw(fig, ax):
        complex_axes(ax, 5)
        ax.plot([-3.5, 1.5], [-5, 5], color=LINE, lw=1.8); ax.text(1.65, 4.3, r'$l$', fontsize=13, color=LINE)
        ax.plot([-2, 2], [3, 1], color='#d04a1a', lw=1.1, ls=':')
        for (px, py), nm, off in [((-2, 3), 'A', (-0.2, 0.32)), ((2, 1), 'B', (0.15, 0.2))]:
            ax.plot(px, py, 'x', color='#d04a1a', ms=8, mew=1.6); ax.text(px + off[0], py + off[1], f'${nm}$', fontsize=11, color='#d04a1a')
        for mx, my in [(-1, 2.5), (1, 1.5)]:            # equal-length ticks on the two halves
            ax.plot([mx - 0.1, mx + 0.1], [my - 0.2, my + 0.2], color='#d04a1a', lw=1.2)
        d1, d2 = np.array([2, -1])/math.sqrt(5)*0.32, np.array([1, 2])/math.sqrt(5)*0.32      # right-angle mark at (0, 2)
        m0 = np.array([0, 2])
        corner = np.array([m0 + d1, m0 + d1 + d2, m0 + d2])
        ax.plot(corner[:, 0], corner[:, 1], color='#d04a1a', lw=1.0)
    return draw


E5 = [
# [11a] 2023 #18: i^n x sqrt(-k^2) with a year as the power and a perfect square (here n = 3 mod 4); options = sign x real vs imaginary (sqrt(-49) = 7i vs 7)
Q('u4e5q1', U4[1], 'easy',
  F(r"إذا كان: $\sqrt{-1}=i$ ، فإنّ قيمة المقدار $«0»$ هي:", (r'i^{2023}\times\sqrt{-49}', I**2023*sqrt(-49))),
  [O('7', 7), O('-7', -7), O('7i', 7*I), O('-7i', -7*I)],
  r"$2023=4(505)+3$ ، فـ $i^{2023}=i^3=-i$ ، و $\sqrt{-49}=7i$" "\n" r"$(-i)(7i)=-7i^2=7$",
  truth=I**2023*sqrt(-49)),
# [11j] 2025s #21: Arg(z - w) where z - w comes out purely imaginary (in one full stem); options = sign (z - w vs w - z) x pi/2 vs pi/4 (z + w = 6 - 6i, Arg w = pi/4)
Q('u4e5q2', U4[1], 'easy',
  r"إذا كان: $z=3-9i$ ، و $w=3+3i$ ، فإنّ قيمة $\text{Arg}(z-w)$ هي:",
  [O(r'-\frac{\pi}{2}', -P/2), O(r'\frac{\pi}{2}', P/2), O(r'-\frac{\pi}{4}', -P/4), O(r'\frac{\pi}{4}', P/4)],
  r"$z-w=(3-3)+(-9-3)i=-12i$ ، وهو على الجزء السالب من المحور التخيلي، إذن $\text{Arg}(z-w)=-\frac{\pi}{2}$",
  truth=arg((3-9*I)-(3+3*I))),
# [11q] 2025s #25: |z1 z2| given -> the two values of p in z1 = a + pi (other numbers in m5q23, m7q26; |z2| = 3 from 1 + i sqrt8); options = +-k pairs (no squaring, |z2|, |z1|)
Q('u4e5q3', U4[1], 'medium',
  r"إذا كان: $z_1=15+pi$ ، و $z_2=1+i\sqrt{8}$ ، وكان: $|z_1z_2|=51$ ، فإنّ القيمتين المُمكنتين للثابت $p$ هما:",
  [O(r'\pm 8', S_(8, -8), 'set'), O(r'\pm 2', S_(2, -2), 'set'), O(r'\pm 3', S_(3, -3), 'set'), O(r'\pm 17', S_(17, -17), 'set')],
  r"$|z_2|=\sqrt{1+8}=3$ ، و $|z_1z_2|=|z_1||z_2|=51 \Rightarrow |z_1|=17$" "\n" r"$225+p^2=289 \Rightarrow p^2=64 \Rightarrow p=\pm8$",
  truth=lambda: FiniteSet(*solve(3*sqrt(225+X**2)-51, X))),
# [11o] 2026 #24: smaller angle between two numbers (here in the 2nd and 4th quadrants, the difference of the arguments below pi); options = the sizes subtracted, |Arg z1| alone, |Arg z2| alone
Q('u4e5q4', U4[1], 'medium',
  r"إذا كان: $z_1=-1+i$ ، $z_2=2\sqrt{3}-2i$ ، فإنّ قياس الزاوية الصغرى المحصورة بين $z_1$ و $z_2$ هو:",
  [O(r'\frac{11\pi}{12}', 11*P/12), O(r'\frac{7\pi}{12}', 7*P/12), O(r'\frac{3\pi}{4}', 3*P/4), O(r'\frac{\pi}{6}', P/6)],
  r"$\text{Arg}(z_1)=\pi-\frac{\pi}{4}=\frac{3\pi}{4}$ (الربع الثاني) ، $\text{Arg}(z_2)=-\frac{\pi}{6}$ (الربع الرابع)" "\n"
  r"الزاوية الصغرى: $\left|\frac{3\pi}{4}+\frac{\pi}{6}\right|=\frac{11\pi}{12}$ (وهي أقل من $\pi$)",
  truth=smaller_angle(-1+I, 2*sqrt(3)-2*I)),
# [12b1] 2023 #22: quotient of two numbers given in trig form, unlike denominators; options = moduli divided vs subtracted x arguments subtracted vs added
Q('u4e5q5', U4[2], 'easy',
  F(r"إذا كان: $z_1=«0»$ ، $z_2=«1»$ ، فإنّ $\dfrac{z_1}{z_2}$ هي:",
    (r'15\left(\cos\frac{3\pi}{4}+i\sin\frac{3\pi}{4}\right)', pol(15, 3*P/4)), (r'5\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right)', pol(5, P/6))),
  [O(trig('3', r'\frac{7\pi}{12}'), pol(3, 7*P/12)), O(trig('3', r'\frac{11\pi}{12}'), pol(3, 11*P/12)),
   O(trig('10', r'\frac{7\pi}{12}'), pol(10, 7*P/12)), O(trig('10', r'\frac{11\pi}{12}'), pol(10, 11*P/12))],
  r"عند القسمة نقسم المقياسين: $\frac{15}{5}=3$ ، ونطرح السعتين: $\frac{3\pi}{4}-\frac{\pi}{6}=\frac{9\pi-2\pi}{12}=\frac{7\pi}{12}$",
  truth=pol(15, 3*P/4)/pol(5, P/6)),
# [12c] 2023 #23: a + 5i is a square root of -21 - 20i -> a; options = sign (a^2 = 4 alone gives +-2) x 2 vs 5 (a confused with the given imaginary part)
Q('u4e5q6', U4[2], 'medium',
  F(r"إذا كان: $«0»$ هو أحد الجذور التربيعية للعدد المركّب $«1»$ ، فإنّ قيمة الثابت $a$ هي:", (r'a+5i', a+5*I), (r'-21-20i', -21-20*I)),
  [O('-2', -2), O('2', 2), O('-5', -5), O('5', 5)],
  r"$(a+5i)^2=a^2-25+10ai=-21-20i$" "\n" r"$10a=-20 \Rightarrow a=-2$ (وتحقّق: $4-25=-21$)",
  truth=lambda: [r_ for r_ in solve(re(expand((X+5*I)**2))+21, X) if im(expand((r_+5*I)**2)) == -20][0]),
# [12i] 2025s #19: (a + bi)/(ki), division by a pure imaginary number; options = sign of the real part x sign of the imaginary part (i^2 slips in the numerator and in the denominator)
Q('u4e5q7', U4[2], 'easy',
  F(r"ناتج $«0»$ بالصورة القياسية هو:", (r'\dfrac{10-4i}{-2i}', (10-4*I)/(-2*I))),
  [O('2+5i', 2+5*I), O('2-5i', 2-5*I), O('-2+5i', -2+5*I), O('-2-5i', -2-5*I)],
  r"$\dfrac{10-4i}{-2i}\cdot\dfrac{i}{i}=\dfrac{10i-4i^2}{-2i^2}=\dfrac{10i+4}{2}=2+5i$",
  truth=(10-4*I)/(-2*I)),
# [12j1] 2026 #23: quadratic with a given complex root; options = sign of the sum x sum and product swapped
Q('u4e5q8', U4[2], 'easy',
  r"المعادلة التربيعية التي أحد جذريها العدد المركّب $(1+3i)$ هي:",
  [O(r'x^{2}-2x+10=0', x**2-2*x+10, 'rel'), O(r'x^{2}+2x+10=0', x**2+2*x+10, 'rel'),
   O(r'x^{2}-10x+2=0', x**2-10*x+2, 'rel'), O(r'x^{2}+10x+2=0', x**2+10*x+2, 'rel')],
  r"الجذر الآخر هو المرافق $1-3i$ ، المجموع $2$ ، والضرب $(1+3i)(1-3i)=1+9=10$" "\n" r"$x^2-Sx+P=0 \Rightarrow x^2-2x+10=0$",
  truth=expand((x-(1+3*I))*(x-(1-3*I)))),
# [l2c] E (expected; WB u4-l2 #17), template 2026 #19 (trig form, then a power as 2024 #23): omega = sqrt3/2 + i/2 -> omega^3; options = axis x sign (Arg -pi/6 gives -i; reference angle pi/3 gives -1; the modulus only gives 1)
Q('u4e5q9', U4[2], 'medium',
  F(r"إذا كان: $\omega=«0»$ ، فإنّ قيمة $\omega^{3}$ هي:", (r'\frac{\sqrt{3}}{2}+\frac{1}{2}i', sqrt(3)/2+I/2)),
  [O('i', I), O('-i', -I), O('-1', -1), O('1', 1)],
  r"$|\omega|=1$ ، وفي الربع الأول $\tan\theta=\dfrac{1}{\sqrt3} \Rightarrow \theta=\frac{\pi}{6}$ ، فـ $\omega=\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}$" "\n"
  r"$\omega^3=\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}=i$",
  truth=expand((sqrt(3)/2+I/2)**3)),
# [13b] 2023 #25: perpendicular bisector drawn on a grid with its two points (the line does not pass through O); options = sign of each point's term
IndexQ('u4e5q10', U4[3], 'medium',
  r"معتمدًا الشكل الآتي، ما معادلة المستقيم $l$ (بدلالة $z$) المُمثَّل بيانيًّا؟",
  [T(r'$|z+2-3i|=|z-2-i|$', bisector(A5_10, B5_10)), T(r'$|z-2+3i|=|z+2+i|$', bisector(-A5_10, -B5_10)),
   T(r'$|z+2-3i|=|z+2+i|$', bisector(A5_10, -B5_10)), T(r'$|z-2+3i|=|z-2-i|$', bisector(-A5_10, B5_10))],
  r"$l$ عمود منصّف للقطعة $AB$ ، حيث $A(-2,3)$ أي $-2+3i$ ، و $B(2,1)$ أي $2+i$" "\n" r"$|z-(-2+3i)|=|z-(2+i)| \Rightarrow |z+2-3i|=|z-2-i|$",
  truth=region_truth(bisector(A5_10, B5_10), L5_10, 5), figure=figure('u4e5q10', fig_bisector5(), 3.4, 3.4)),
# [13f] 2026 #25: disc |z| <= r (solid, centred at O as the model) cut by a wedge from a point on the real axis, one ray dashed; options = vertex sign x which ray is strict
IndexQ('u4e5q11', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z|\le3$ ، $-\frac{\pi}{2}<\text{Arg}(z-1)\le\frac{3\pi}{4}$', R5_11),
   T(r'$|z|\le3$ ، $-\frac{\pi}{2}\le\text{Arg}(z-1)<\frac{3\pi}{4}$', both(disk(0j, 3), sector(V5_11, -PI_/2, 3*PI_/4, hi_open=True))),
   T(r'$|z|\le3$ ، $-\frac{\pi}{2}<\text{Arg}(z+1)\le\frac{3\pi}{4}$', both(disk(0j, 3), sector(-V5_11, -PI_/2, 3*PI_/4, lo_open=True))),
   T(r'$|z|\le3$ ، $-\frac{\pi}{2}\le\text{Arg}(z+1)<\frac{3\pi}{4}$', both(disk(0j, 3), sector(-V5_11, -PI_/2, 3*PI_/4, hi_open=True)))],
  r"الدائرة متصلة، مركزها الأصل ونصف قطرها $3$: $|z|\le3$" "\n"
  r"الشعاعان يبدآن من $(1,0)$ أي العدد $1$: $\text{Arg}(z-1)$ ؛ الرأسي إلى الأسفل ($-\frac{\pi}{2}$) متقطّع: $-\frac{\pi}{2}<$ ، والمائل ($\frac{3\pi}{4}$) متصل: $\le\frac{3\pi}{4}$",
  truth=region_truth(R5_11, PR5_11, 4), figure=figure('u4e5q11', fig_region2(R5_11, PR5_11, 4), 3.4, 3.4)),
# [l3f] E (expected; WB u4-l3 #18), template 2023 #25 (loci in z): the number on both the circle |z - 2i| = 5 and the ray Arg(z - 3) = pi/4; options = the other root (on the backward extension of the ray), centre sign slip, vertex sign slip
IndexQ('u4e5q12', U4[3], 'medium',
  r"العدد المركّب $z$ الذي يُحقّق المعادلتين: $|z-2i|=5$ و $\text{Arg}(z-3)=\frac{\pi}{4}$ معًا هو:",
  [O('5+2i', 5+2*I), O('-3i', -3*I), O('4+i', 4+I), O('3+6i', 3+6*I)],
  r"الشعاع: $y=x-3$ ، حيث $x>3$ ، والدائرة: $x^2+(y-2)^2=25$" "\n"
  r"$x^2+(x-5)^2=25 \Rightarrow 2x^2-10x=0 \Rightarrow x=0$ أو $x=5$ ، والشرط $x>3$ يعطي $x=5$ ، $y=2$ ، إذن $z=5+2i$",
  truth=lambda vals: only(vals, lambda v_: same(Abs(v_-2*I), 5) and same(arg(v_-3), pi/4))),
]


# ================================================================== EXAM 6
C6_10 = -1 - 2j                              # u4e6q10: centre of the annulus
R6_10 = both(outside(C6_10, 2), disk(C6_10, 3, strict=True))
PR6_10 = [('arc', C6_10, 3, True, (0.0, 2*PI_)), ('arc', C6_10, 2, False, (0.0, 2*PI_))]
C6_11, V6_11 = -1 + 0j, 1j                   # u4e6q11: centre of the disc, vertex of the wedge
R6_11 = both(disk(C6_11, 3), sector(V6_11, -3*PI_/4, 0, hi_open=True))
PR6_11 = [('arc', C6_11, 3, False, (0.0, 2*PI_)), ('seg', V6_11, _end(V6_11, -3*PI_/4, 5.2), False),
          ('seg', V6_11, V6_11 + 2.8, True), ('open', V6_11)]

E6 = [
# [11f] E (expected; WB u4-l1 #33-36), template 2024s #22: r(cos t + i sin t) with a special negative t -> standard form; options = cos and sin values swapped (axis) x sign of the imaginary part
Q('u4e6q1', U4[1], 'easy',
  F(r"الصورة القياسية للعدد المركّب: $z=«0»$ هي: (حيث $i=\sqrt{-1}$)", (r'8\left(\cos\left(-\frac{\pi}{3}\right)+i\sin\left(-\frac{\pi}{3}\right)\right)', pol(8, -P/3))),
  [O(r'4-4\sqrt{3}i', 4-4*sqrt(3)*I), O(r'4+4\sqrt{3}i', 4+4*sqrt(3)*I), O(r'4\sqrt{3}-4i', 4*sqrt(3)-4*I), O(r'4\sqrt{3}+4i', 4*sqrt(3)+4*I)],
  r"$\cos\left(-\frac{\pi}{3}\right)=\frac12$ ، $\sin\left(-\frac{\pi}{3}\right)=-\frac{\sqrt3}{2}$" "\n" r"$z=8\left(\frac12-\frac{\sqrt3}{2}i\right)=4-4\sqrt3\,i$",
  truth=expand(8*cos(-pi/3)+8*I*sin(-pi/3))),
# [11g] 2024s #23: Arg(c + ia + z) = pi/4 with z given -> a; options = list as the model: imaginary = -real (wrong quadrant), the real part 8 + 3 taken, a = the real part (the -7 of z forgotten)
IndexQ('u4e6q2', U4[1], 'medium',
  r"إذا كان: $z=-3-7i$ ، وكان: $\text{Arg}(8+ia+z)=\frac{\pi}{4}$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('12', 12), O('2', 2), O('18', 18), O('5', 5)],
  r"$8+ia+z=5+(a-7)i$ ، والسعة $\frac{\pi}{4}$ تعني الربع الأول مع تساوي الجزأين" "\n" r"$a-7=5 \Rightarrow a=12$",
  truth=lambda vals: only(vals, lambda v_: simplify(arg(8+v_*I+(-3-7*I))-pi/4) == 0)),
# [11i] 2025 #18: trig form of a point (a sqrt3, -a) drawn as a vector; options = sign of the argument (quadrant IV vs I) x reference angle pi/6 vs pi/3 (Re and Im swapped)
Q('u4e6q3', U4[1], 'medium',
  r"الصورة المثلثية للعدد المركّب $w$ المُمثَّل في المستوى المركّب الآتي هي:",
  [O(trig('10', r'-\frac{\pi}{6}'), pol(10, -P/6)), O(trig('10', r'\frac{\pi}{6}'), pol(10, P/6)),
   O(trig('10', r'-\frac{\pi}{3}'), pol(10, -P/3)), O(trig('10', r'\frac{\pi}{3}'), pol(10, P/3))],
  r"$w=5\sqrt3-5i$ ، $|w|=\sqrt{75+25}=10$ ، وهو في الربع الرابع" "\n" r"زاوية الإسناد $\tan\theta=\dfrac{5}{5\sqrt3}=\dfrac{1}{\sqrt3} \Rightarrow \theta=\frac{\pi}{6}$ ، و $\text{Arg}(w)=-\frac{\pi}{6}$",
  truth=5*sqrt(3)-5*I, figure=figure('u4e6q3', fig_point(2*math.sqrt(3), -2, r'$5\sqrt{3}$', r'$-5$', 'w', 5), 3.0, 3.0)),
# [11k] 2025s #18: |z^2| for z = a - bi; options = consecutive integers (15 = Re(z^2), 16 = a^2, 18 a filler as the model)
Q('u4e6q4', U4[1], 'easy',
  r"إذا كان: $z=4-i$ ، فإنّ $|z^{2}|$ هو:",
  [O('17', 17), O('15', 15), O('16', 16), O('18', 18)],
  r"$|z^2|=|z|^2=4^2+(-1)^2=17$ (أو $z^2=15-8i$ ، و $\sqrt{225+64}=17$)",
  truth=Abs(expand((4-I)**2))),
# [12b2] 2024 #23: z = r cos(-t) - r i sin(-t), trig form of z^2; options = angle doubled or not x sign before i sin (the printed minus kept)
Q('u4e6q5', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ صورة $z^{2}$ المثلثية هي:", (r'5\cos\left(-\frac{\pi}{5}\right)-5i\sin\left(-\frac{\pi}{5}\right)', 5*cos(-P/5)-5*I*sin(-P/5))),
  [O(r'25\left(\cos\frac{2\pi}{5}+i\sin\frac{2\pi}{5}\right)', pol(25, 2*P/5)), O(r'25\left(\cos\frac{\pi}{5}+i\sin\frac{\pi}{5}\right)', pol(25, P/5)),
   O(r'25\left(\cos\frac{2\pi}{5}-i\sin\frac{2\pi}{5}\right)', pol(25, -2*P/5)), O(r'25\left(\cos\frac{\pi}{5}-i\sin\frac{\pi}{5}\right)', pol(25, -P/5))],
  r"$\cos(-\theta)=\cos\theta$ ، $\sin(-\theta)=-\sin\theta$ ، إذن $z=5\left(\cos\frac{\pi}{5}+i\sin\frac{\pi}{5}\right)$" "\n" r"$z^2=25\left(\cos\frac{2\pi}{5}+i\sin\frac{2\pi}{5}\right)$",
  truth=expand((5*cos(-P/5)-5*I*sin(-P/5))**2)),
# [12f1] 2026 #20: z + iw + k for two given numbers (in one full stem); options = real part (i^2 = -1 vs +1) x imaginary part (sign of i x (-1))
Q('u4e6q6', U4[2], 'easy',
  r"إذا كان: $z=3+4i$ ، $w=-1+6i$ ، فإنّ ناتج $z+iw+8$ هو: (حيث $i=\sqrt{-1}$)",
  [O('5+3i', 5+3*I), O('17+3i', 17+3*I), O('5+5i', 5+5*I), O('17+5i', 17+5*I)],
  r"$iw=i(-1+6i)=-i+6i^2=-6-i$" "\n" r"$z+iw+8=(3+4i)+(-6-i)+8=5+3i$",
  truth=expand((3+4*I)+I*(-1+6*I)+8)),
# [12f3] 2026r #21: z/w in standard form; options = the same two numbers in four arrangements (conjugate of the answer, conj(z)/w and its negative)
Q('u4e6q7', U4[2], 'medium',
  r"إذا كان: $z=2+7i$ ، $w=1+i$ ، فإنّ ناتج $\dfrac{z}{w}$ هو:",
  [O(r'\frac{9}{2}+\frac{5}{2}i', R(9, 2)+R(5, 2)*I), O(r'\frac{9}{2}-\frac{5}{2}i', R(9, 2)-R(5, 2)*I),
   O(r'-\frac{5}{2}-\frac{9}{2}i', -R(5, 2)-R(9, 2)*I), O(r'\frac{5}{2}+\frac{9}{2}i', R(5, 2)+R(9, 2)*I)],
  r"$\dfrac{(2+7i)(1-i)}{(1+i)(1-i)}=\dfrac{2-2i+7i-7i^2}{2}=\dfrac{9+5i}{2}$",
  truth=(2+7*I)/(1+I)),
# [12j3] 2026r #24: complex root of a real quadratic -> a + b; options = sign of a x product 16 + 4 vs 16 - 4 (i^2 slip)
Q('u4e6q8', U4[2], 'medium',
  r"إذا كان: $z=4-2i$ هو أحد جذور المعادلة: $x^{2}+ax+b=0$ ، حيث $a$ و $b$ عددان حقيقيان، فإنّ قيمة $a+b$ هي:",
  [O('12', 12), O('28', 28), O('4', 4), O('20', 20)],
  r"الجذر الآخر $4+2i$ ، المجموع $8=-a \Rightarrow a=-8$" "\n" r"الضرب $b=(4-2i)(4+2i)=16+4=20$ ، إذن $a+b=12$",
  truth=lambda: (lambda e_: (lambda s_: s_[X]+s_[Y])(solve([re(e_), im(e_)], [X, Y])))(expand((4-2*I)**2+X*(4-2*I)+Y))),
# [12k] 2026 #22: (b + ki)/(1 + bi), the two values of b making z real (k = 16); options = +- list (the root forgotten, 16 halved, the root taken twice)
Q('u4e6q9', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ القيمتين المُمكنتين للثابت $b$ اللتين تجعلان $z$ عددًا حقيقيًّا هما:", (r'\dfrac{b+16i}{1+bi}', (b+16*I)/(1+b*I))),
  [O(r'\pm 4', S_(4, -4), 'set'), O(r'\pm 16', S_(16, -16), 'set'), O(r'\pm 8', S_(8, -8), 'set'), O(r'\pm 2', S_(2, -2), 'set')],
  r"نضرب في مرافق المقام: $(b+16i)(1-bi)=b-b^2i+16i+16b=17b+(16-b^2)i$" "\n" r"حقيقي: $16-b^2=0 \Rightarrow b=\pm4$",
  truth=lambda: FiniteSet(*solve(im(expand((X+16*I)*(1-X*I))), X))),
# [13d] 2025 #25: annulus, inner circle solid and outer circle dashed; options = centre sign x which circle is strict
IndexQ('u4e6q10', U4[3], 'medium',
  r"متباينة المحل الهندسي (بدلالة $z$) التي تُمثِّل المنطقة المُظلَّلة في الشكل الآتي هي:",
  [T(r'$2\le|z+1+2i|<3$', R6_10),
   T(r'$2<|z+1+2i|\le3$', both(outside(C6_10, 2, strict=True), disk(C6_10, 3))),
   T(r'$2\le|z-1-2i|<3$', both(outside(-C6_10, 2), disk(-C6_10, 3, strict=True))),
   T(r'$2<|z-1-2i|\le3$', both(outside(-C6_10, 2, strict=True), disk(-C6_10, 3)))],
  r"المركز $(-1,-2)$ أي $-1-2i$ ، فنكتب $|z-(-1-2i)|=|z+1+2i|$" "\n" r"الدائرة الداخلية (نصف القطر $2$) متصلة: $2\le$ ، والخارجية (نصف القطر $3$) متقطّعة: $<3$",
  truth=region_truth(R6_10, PR6_10, 6), figure=figure('u4e6q10', fig_region2(R6_10, PR6_10, 6, marks=((C6_10, ''),)), 3.4, 3.4)),
# [13f] 2026 #25: disc (solid) cut by a wedge whose vertex is not the centre, one ray dashed; options = vertex sign x which ray is strict (the disc common to all, as the model)
IndexQ('u4e6q11', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z+1|\le3$ ، $-\frac{3\pi}{4}\le\text{Arg}(z-i)<0$', R6_11),
   T(r'$|z+1|\le3$ ، $-\frac{3\pi}{4}<\text{Arg}(z-i)\le0$', both(disk(C6_11, 3), sector(V6_11, -3*PI_/4, 0, lo_open=True))),
   T(r'$|z+1|\le3$ ، $-\frac{3\pi}{4}\le\text{Arg}(z+i)<0$', both(disk(C6_11, 3), sector(-V6_11, -3*PI_/4, 0, hi_open=True))),
   T(r'$|z+1|\le3$ ، $-\frac{3\pi}{4}<\text{Arg}(z+i)\le0$', both(disk(C6_11, 3), sector(-V6_11, -3*PI_/4, 0, lo_open=True)))],
  r"الدائرة متصلة، مركزها $(-1,0)$ ونصف قطرها $3$: $|z+1|\le3$" "\n"
  r"الشعاعان يبدآن من $(0,1)$ أي العدد $i$: $\text{Arg}(z-i)$ ؛ المائل إلى الأسفل ($-\frac{3\pi}{4}$) متصل: $-\frac{3\pi}{4}\le$ ، والأفقي ($0$) متقطّع: $<0$",
  truth=region_truth(R6_11, PR6_11, 5), figure=figure('u4e6q11', fig_region2(R6_11, PR6_11, 5), 3.4, 3.4)),
# [l3c] E (expected; WB u4-l3 #5), template 2023 #25 (line as a locus): |z + 2i|/|z - 8i| = 1 is a horizontal line; options = lines (the points' signs reversed, x instead of y, half the length of the segment)
Q('u4e6q12', U4[3], 'easy',
  r"المحل الهندسي للنقاط التي تُمثّل العدد المركّب $z$ الذي يُحقّق المعادلة: $\dfrac{|z+2i|}{|z-8i|}=1$ هو المستقيم:",
  [O('y=3', y-3, 'rel'), O('y=-3', y+3, 'rel'), O('x=3', x-3, 'rel'), O('y=5', y-5, 'rel')],
  r"$|z+2i|=|z-8i|$: العمود المنصّف للقطعة بين $(0,-2)$ و $(0,8)$" "\n" r"منتصف القطعة $(0,3)$ ، والعمود المنصّف أفقي: $y=3$",
  truth=lambda: y-solve(expand(X**2+(y+2)**2-X**2-(y-8)**2), y)[0]),
]


# ================================================================== EXAM 7
V7_10, TH7_10 = 1 - 2j, 3*PI_/4              # u4e7q10: vertex and direction of the ray
PR7_10 = [('seg', V7_10, _end(V7_10, TH7_10, 9.0), False), ('open', V7_10)]
C7_12 = 1 + 0j                               # u4e7q12: centre of the disc (the dashed line is the bisector of 0 and 2 + 2i: x + y = 2)
Q7_1, Q7_2 = complex((3 + math.sqrt(17))/2, (1 - math.sqrt(17))/2), complex((3 - math.sqrt(17))/2, (1 + math.sqrt(17))/2)   # where it meets the circle
R7_12 = both(disk(C7_12, 3), closer(0j, 2 + 2j))
PR7_12 = [('arc', C7_12, 3, False, (cmath.phase(Q7_2 - C7_12), cmath.phase(Q7_1 - C7_12) + 2*PI_)), ('seg', Q7_1, Q7_2, True)]


def fig_square7():
    """square z1 z2 z3 z4 in the complex plane, drawn to scale; only z2 and z3 are given (2025 #23 style)."""
    def draw(fig, ax):
        complex_axes(ax, 9)
        ax.set_xticks([]); ax.set_yticks([])
        pts = {'z_1': (5, 6), 'z_2': (1, 4), 'z_3': (3, 0), 'z_4': (7, 2)}
        order = ['z_1', 'z_2', 'z_3', 'z_4', 'z_1']
        ax.plot([pts[k_][0] for k_ in order], [pts[k_][1] for k_ in order], color='#555555', lw=1.6)
        offs = {'z_1': (0.2, 0.25), 'z_2': (-0.72, 0.3), 'z_3': (0.15, -0.95), 'z_4': (0.3, 0.1)}
        for k_, (px, py) in pts.items():
            ax.plot(px, py, 'o', color=LINE, ms=5, zorder=5)
            ax.text(px + offs[k_][0], py + offs[k_][1], f'${k_}$', fontsize=12)
        ax.set_xlim(-1.5, 9); ax.set_ylim(-1.5, 7.5)
    return draw


def fig_ray7():
    """the ray Arg(z - 1 + 2i) = 3pi/4: open vertex, dashed reference line to the right, arrowhead (2026r #23 style)."""
    def draw(fig, ax):
        complex_axes(ax, 4)
        tip_ = _end(V7_10, TH7_10, 6.3)
        ax.plot([V7_10.real, 3.7], [V7_10.imag, V7_10.imag], color='#777777', lw=1.1, ls='--')
        ax.annotate('', (tip_.real, tip_.imag), (V7_10.real, V7_10.imag),
                    arrowprops=dict(arrowstyle='-|>', color=LINE, lw=1.8, shrinkA=0, shrinkB=0, mutation_scale=12))
        ax.plot(V7_10.real, V7_10.imag, 'o', mfc='white', mec=LINE, ms=6, zorder=5)
        ax.set_xlim(-4, 4); ax.set_ylim(-4, 4)
    return draw


E7 = [
# [11a] 2024 #18: i^n x sqrt(-k), n = 1 mod 4 and k not a perfect square, answer real and negative; options = sign x real vs imaginary (sqrt(-27) with or without its factor i)
Q('u4e7q1', U4[1], 'easy',
  F(r"قيمة $\left(«0»\right)$ في أبسط صورة هي: (حيث $i=\sqrt{-1}$)", (r'i^{29}\times\sqrt{-27}', I**29*sqrt(-27))),
  [O(r'-3\sqrt{3}', -3*sqrt(3)), O(r'3\sqrt{3}', 3*sqrt(3)), O(r'-3\sqrt{3}i', -3*sqrt(3)*I), O(r'3\sqrt{3}i', 3*sqrt(3)*I)],
  r"$29=4(7)+1$ ، فـ $i^{29}=i$ ، و $\sqrt{-27}=3\sqrt3\,i$" "\n" r"$i\times3\sqrt3\,i=3\sqrt3\,i^2=-3\sqrt3$",
  truth=expand(I**29*sqrt(-27))),
# [11b] 2023 #19: equality of two complex numbers with x, y on both sides -> a 2 x 2 system solved by adding, ask x; options = sign x reciprocal
Q('u4e7q2', U4[1], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ قيمة $x$ الحقيقية التي تحقّق المعادلة هي:", (r'2(x+y)+3(2x-y)i', 2*(x+y)+3*(2*x-y)*I), (r'14+(18-y)i', 14+(18-y)*I)),
  [O('4', 4), O('-4', -4), O(r'\frac{1}{4}', R(1, 4)), O(r'-\frac{1}{4}', -R(1, 4))],
  r"الحقيقي: $2x+2y=14$ ، والتخيلي: $6x-3y=18-y \Rightarrow 6x-2y=18$" "\n" r"بالجمع: $8x=32 \Rightarrow x=4$",
  truth=lambda: (lambda e_: solve([re(e_), im(e_)], [X, Y])[X])(expand(2*(X+Y)+3*(2*X-Y)*I-14-(18-Y)*I))),
# [11c] 2023 #20: z = a/k - b i, k > 0, |z| given -> the constant k in the fraction; options = small integers 1-4 as the model (3 = the value of 6/k)
Q('u4e7q3', U4[1], 'medium',
  F(r"إذا كان: $z=«0»\ ,\ k>0$ ، وكان: $|z|=4$ ، فإنّ قيمة الثابت $k$ هي:", (r'\frac{6}{k}-\sqrt{7}\,i', 6/k-sqrt(7)*I)),
  [O('2', 2), O('3', 3), O('1', 1), O('4', 4)],
  r"$\left(\frac6k\right)^2+7=16 \Rightarrow \left(\frac6k\right)^2=9 \Rightarrow \frac6k=3$ (لأنّ $k>0$) ، إذن $k=2$",
  truth=lambda: [r_ for r_ in solve(36/X**2+7-16, X) if r_ > 0][0]),
# [11n2] 2026r #18: trig form of k i (a + bi), expand first; options = reference angle pi/4 vs 3pi/4 x sign of the angle (the four quadrants of +-5 +- 5i)
Q('u4e7q4', U4[1], 'medium',
  r"الصورة المثلثية للعدد المركّب $w=5i(-1+i)$ هي:",
  [O(trig(r'5\sqrt{2}', r'-\frac{3\pi}{4}'), pol(5*sqrt(2), -3*P/4)), O(trig(r'5\sqrt{2}', r'\frac{3\pi}{4}'), pol(5*sqrt(2), 3*P/4)),
   O(trig(r'5\sqrt{2}', r'-\frac{\pi}{4}'), pol(5*sqrt(2), -P/4)), O(trig(r'5\sqrt{2}', r'\frac{\pi}{4}'), pol(5*sqrt(2), P/4))],
  r"$w=-5i+5i^2=-5-5i$ ، $|w|=\sqrt{25+25}=5\sqrt2$ (الربع الثالث)" "\n" r"زاوية الإسناد $\frac{\pi}{4}$ ، و $\text{Arg}(w)=-\pi+\frac{\pi}{4}=-\frac{3\pi}{4}$",
  truth=expand(5*I*(-1+I))),
# [12e] 2026r #19: z + k conj(z) = a + bi -> z; options = overall sign (z vs -z) x real and imaginary values swapped
Q('u4e7q5', U4[2], 'medium',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $z+3\bar{z}=8+10i$ ، فإنّ $z$ هو:",
  [O('2-5i', 2-5*I), O('-2+5i', -2+5*I), O('5-2i', 5-2*I), O('-5+2i', -5+2*I)],
  r"نفرض $z=a+bi$: $a+bi+3(a-bi)=4a-2bi=8+10i$" "\n" r"$4a=8 \Rightarrow a=2$ ، $-2b=10 \Rightarrow b=-5$ ، إذن $z=2-5i$",
  truth=lambda: (lambda e_: (lambda s_: s_[X]+s_[Y]*I)(solve([re(e_), im(e_)], [X, Y])))(expand(X+Y*I+3*(X-Y*I)-8-10*I))),
# [12f2] 2026 #21: the product zw (in one full stem); options = real part (i^2 = -1 vs +1) x sign of the imaginary part
Q('u4e7q6', U4[2], 'easy',
  r"إذا كان: $z=4+5i$ ، $w=-3+2i$ ، فإنّ ناتج $zw$ هو:",
  [O('-22-7i', -22-7*I), O('-2-7i', -2-7*I), O('-22+7i', -22+7*I), O('-2+7i', -2+7*I)],
  r"$zw=(4+5i)(-3+2i)=-12+8i-15i+10i^2=-12-7i-10=-22-7i$",
  truth=expand((4+5*I)*(-3+2*I))),
# [12f4] 2026r #22: a linear combination a z + b w (in one full stem); options = overall sign (2z - 3w vs 3w - 2z) x imaginary part 16 vs 4 (-3(-2i) taken as -6i)
Q('u4e7q7', U4[2], 'easy',
  r"إذا كان: $z=2+5i$ ، $w=3-2i$ ، فإنّ ناتج $2z-3w$ هو:",
  [O('-5+16i', -5+16*I), O('5-16i', 5-16*I), O('-5+4i', -5+4*I), O('5-4i', 5-4*I)],
  r"$2z=4+10i$ ، $3w=9-6i$" "\n" r"$2z-3w=(4-9)+(10+6)i=-5+16i$",
  truth=expand(2*(2+5*I)-3*(3-2*I))),
# [12g] 2025 #23: square in the plane from two adjacent vertices (z3 on the real axis) -> z1 z4; options = i^2 = -1 vs +1 in the real part x vertex z1 correct or wrong (3 + 8i)
Q('u4e7q8', U4[2], 'hard',
  r"يظهر في المستوى المركّب الآتي مربّع رؤوسه الأعداد المركّبة $z_1,\ z_2,\ z_3,\ z_4$. إذا علمت أنّ: $z_2=1+4i$ ، و $z_3=3$ ، فإنّ ناتج $z_1z_4$ هو:",
  [O('23+52i', 23+52*I), O('47+52i', 47+52*I), O('5+62i', 5+62*I), O('37+62i', 37+62*I)],
  r"$z_2-z_3=-2+4i$ ، والضلع من $z_3$ إلى $z_4$ ناتج عن تدويره بزاوية $\frac{\pi}{2}$ مع عقارب الساعة: $(-2+4i)(-i)=4+2i$" "\n"
  r"$z_4=3+(4+2i)=7+2i$ ، $z_1=(1+4i)+(4+2i)=5+6i$" "\n"
  r"$z_1z_4=(5+6i)(7+2i)=35+52i+12i^2=23+52i$",
  truth=lambda: (lambda s_: expand(((1+4*I)+s_)*(3+s_)))(expand(((1+4*I)-3)*(-I))),
  figure=figure('u4e7q8', fig_square7(), 3.0, 2.6)),
# [l2f] E (expected; WB u4-l2 #10-13), template 2023 #22: z in standard form, |w| and Arg(w) given -> Arg(zw); options = Arg z (2pi/3 vs the reference angle pi/3) x arguments added vs subtracted
Q('u4e7q9', U4[2], 'medium',
  r"إذا كان: $z=-2+2\sqrt{3}\,i$ ، وكان: $|w|=5$ ، $\text{Arg}(w)=-\frac{\pi}{4}$ ، فإنّ $\text{Arg}(zw)$ هي: (حيث $-\pi<\text{Arg}(z)\le\pi$)",
  [O(r'\frac{5\pi}{12}', 5*P/12), O(r'\frac{11\pi}{12}', 11*P/12), O(r'\frac{\pi}{12}', P/12), O(r'\frac{7\pi}{12}', 7*P/12)],
  r"$z$ في الربع الثاني، وزاوية الإسناد $\tan\theta=\sqrt3 \Rightarrow \theta=\frac{\pi}{3}$ ، فـ $\text{Arg}(z)=\frac{2\pi}{3}$" "\n"
  r"$\text{Arg}(zw)=\frac{2\pi}{3}+\left(-\frac{\pi}{4}\right)=\frac{5\pi}{12}$",
  truth=arg(expand((-2+2*sqrt(3)*I)*pol(5, -P/4)))),
# [13g] 2026r #23: equation of a single ray Arg(z - z0) = t read from a figure (open vertex, dashed reference line); options = vertex sign x the angle vs its reference angle
IndexQ('u4e7q10', U4[3], 'medium',
  r"معادلة المحل الهندسي (بدلالة $z$) المُمثَّلة في الشكل الآتي هي:",
  [T(r'$\text{Arg}(z-1+2i)=\frac{3\pi}{4}$', sector(V7_10, TH7_10, TH7_10)), T(r'$\text{Arg}(z-1+2i)=\frac{\pi}{4}$', sector(V7_10, PI_/4, PI_/4)),
   T(r'$\text{Arg}(z+1-2i)=\frac{3\pi}{4}$', sector(-V7_10, TH7_10, TH7_10)), T(r'$\text{Arg}(z+1-2i)=\frac{\pi}{4}$', sector(-V7_10, PI_/4, PI_/4))],
  r"الشعاع يبدأ بالنقطة $(1,-2)$ (دائرة مفرغة، لا يشملها) أي $1-2i$ ، فنكتب $\text{Arg}\big(z-(1-2i)\big)=\text{Arg}(z-1+2i)$" "\n"
  r"ويتّجه إلى الأعلى واليسار مارًّا بالنقطتين $(0,-1)$ و $(-1,0)$ ، فزاويته مع الاتجاه الموجب (الخط المتقطّع) $\frac{3\pi}{4}$",
  truth=region_truth(sector(V7_10, TH7_10, TH7_10), PR7_10, 4), figure=figure('u4e7q10', fig_ray7(), 3.2, 3.2)),
# [l3a] E (expected; WB u4-l3 #4, #6), template 2023 #25: Cartesian equation of a bisector, written in the reversed form |4 - 3i - z| = |z + i|; options = line equations (the point's signs misread from the reversed form, the line through the two points, a sign slip when isolating y)
Q('u4e7q11', U4[3], 'medium',
  r"المعادلة الديكارتية للمحل الهندسي: $|4-3i-z|=|z+i|$ هي:",
  [O('y=2x-6', 2*x-6, 'eq'), O('y=x+3', x+3, 'eq'), O(r'y=-\frac{1}{2}x-1', -x/2-1, 'eq'), O('y=2x+6', 2*x+6, 'eq')],
  r"$|4-3i-z|=|z-4+3i|$ ، وبوضع $z=x+iy$: $(x-4)^2+(y+3)^2=x^2+(y+1)^2$" "\n"
  r"$-8x+25+6y=2y+1 \Rightarrow 4y=8x-24 \Rightarrow y=2x-6$",
  truth=lambda: solve(expand((4-3*I-X-I*Y)*conjugate(4-3*I-X-I*Y)-(X+I*Y+I)*conjugate(X+I*Y+I)), Y)[0].subs(X, x)),
# [l3d] E (expected; WB u4-l3 #17), template 2026 #25: disc (solid) cut by a dashed perpendicular bisector; options = centre sign x which boundary is strict
IndexQ('u4e7q12', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z-1|\le3$ ، $|z|<|z-2-2i|$', R7_12),
   T(r'$|z-1|<3$ ، $|z|\le|z-2-2i|$', both(disk(C7_12, 3, strict=True), nearer(0j, 2 + 2j))),
   T(r'$|z+1|\le3$ ، $|z|<|z-2-2i|$', both(disk(-C7_12, 3), closer(0j, 2 + 2j))),
   T(r'$|z+1|<3$ ، $|z|\le|z-2-2i|$', both(disk(-C7_12, 3, strict=True), nearer(0j, 2 + 2j)))],
  r"الدائرة متصلة، مركزها $(1,0)$ ونصف قطرها $3$: $|z-1|\le3$" "\n"
  r"المستقيم المتقطّع $x+y=2$ هو العمود المنصّف للقطعة بين $0$ و $2+2i$ ، والمنطقة في جهة الأصل: $|z|<|z-2-2i|$",
  truth=region_truth(R7_12, PR7_12, 5), figure=figure('u4e7q12', fig_region2(R7_12, PR7_12, 5, marks=((C7_12, ''),)), 3.4, 3.4)),
]

EXAMS_4_7 = [('الاختبار الرابع', E4), ('الاختبار الخامس', E5), ('الاختبار السادس', E6), ('الاختبار السابع', E7)]
