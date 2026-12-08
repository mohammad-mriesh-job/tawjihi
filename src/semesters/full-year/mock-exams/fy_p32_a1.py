"""Full-year mock paper 32, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. The comment above each item starts with
its [code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that
papers 1-30 do not ask (BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 32, part a1)
F32Q1 = 2*x**7 - x**5 + 3*x**4 + x**2 - 5*x + 1  # f32q1: a dividend of degree 7 (the truth divides it by H32Q1)
H32Q1 = x**3 + 2*x - 1                           # f32q1: a divisor of degree 3
F32Q2 = 4*x**4 - x**3 + 7*x**2 - 9*x             # f32q2: the constant term is 0, so x is taken out first
SA32, SB32 = symbols('A B')                      # f32q3: the constants of the decomposition
Z32, W32 = -3 + 2*I, 3 - 4*I                     # f32q21-22: the shared z, w (|w| = 5)
A32_25, B32_25 = -4 + 1j, 2 + 1j                 # f32q25: the bisected segment AB (horizontal), l is the line x = -1
L32_25 = [('seg', complex(-1, -5), complex(-1, 5), False)]


def degs32():
    """f32q1: the degree of the quotient and of the remainder when a degree-7 polynomial is divided by a degree-3 one"""
    q_, r_ = div(F32Q1, H32Q1, x)
    return Tuple(degree(q_, x), degree(r_, x))


def pz32(f_):
    """f32q2: the possible rational zeros of f when its constant term is 0: the zero 0, and +-p/q of f/x^m (p a factor of the
    constant term of f/x^m, q a factor of its leading coefficient)"""
    pl_ = Poly(f_, x)
    m_ = min(e_[0] for e_ in pl_.monoms())
    g_ = Poly(expand(f_/x**m_), x)
    c0_, an_ = abs(g_.all_coeffs()[-1]), abs(g_.LC())
    return {S(0)} | {s_*Rational(p_, q_) for p_ in divisors(c0_) for q_ in divisors(an_) for s_ in (1, -1)}


def swap32(z_):
    """f32q25: the point (a, b) read as (b, a), i.e. a + bi taken as b + ai"""
    return complex(z_.imag, z_.real)


def fig_bisector32():
    """f32q25 (2023 #25 style): the line l = perpendicular bisector of AB, A(-4, 1) and B(2, 1) marked on a grid, the segment
    dotted, equal halves and the right angle marked; l is the VERTICAL line x = -1 (it does not pass through O)."""
    def draw(fig, ax):
        from matplotlib.ticker import FuncFormatter
        complex_axes(ax, 5)
        # l crosses the tick label -1: that label is written just left of the line instead
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v_, _: '' if abs(v_ + 1) < 1e-9 else f'{int(round(v_))}'.replace('-', '\u2212')))
        ax.annotate('\u22121', xy=(-1, 0), xytext=(-2, -7), textcoords='offset points', ha='right', va='top', fontsize=8)
        ax.plot([-1, -1], [-4.9, 4.9], color=LINE, lw=1.8); ax.text(-0.75, 4.2, r'$l$', fontsize=13, color=LINE)
        ax.plot([-4, 2], [1, 1], color='#d04a1a', lw=1.1, ls=':')
        for (px, py), nm, off in [((-4, 1), 'A', (-0.25, 0.35)), ((2, 1), 'B', (-0.1, 0.35))]:
            ax.plot(px, py, 'x', color='#d04a1a', ms=8, mew=1.6); ax.text(px + off[0], py + off[1], f'${nm}$', fontsize=11, color='#d04a1a')
        for mx in (-2.5, 0.5):                       # equal-length ticks across the two halves
            ax.plot([mx, mx], [0.8, 1.2], color='#d04a1a', lw=1.2)
        ax.plot([-1, -0.7, -0.7], [1.3, 1.3, 1.0], color='#d04a1a', lw=1.0)      # right-angle mark at the midpoint (-1, 1)
    return draw


A32_1 = [
# ---------------- unit 1
# [bg1.1-7] BOOK gap (not in papers 1-30): degree facts of the division algorithm f = h q + r: deg q = deg f - deg h and deg r < deg h;
# book S1 p. 11 (margin: f(x) = h(x) q(x) + r(x)) and pp. 8-9; template 2026 #3 (division of polynomials, short stem): a degree-7 polynomial
# divided by a degree-3 one -> (deg q, the largest possible deg r) (papers 1-30 always give the polynomials: f19q1, f5q2); options = degrees
# subtracted or added (4 vs 10) x the remainder's degree below the divisor's or equal to it (2 vs 3)
Q('f32q1', U1[1], 'easy',
  r"إذا قُسِم كثير حدود $f(x)$ من الدرجة السابعة على كثير حدود $h(x)$ من الدرجة الثالثة، فإنّ درجة ناتج القسمة وأكبر درجة ممكنة لباقي القسمة هما على الترتيب:",
  [O(r'4,\ 2', Tuple(4, 2), 'pairs'), O(r'4,\ 3', Tuple(4, 3), 'pairs'), O(r'10,\ 2', Tuple(10, 2), 'pairs'), O(r'10,\ 3', Tuple(10, 3), 'pairs')],
  r"$f(x)=h(x)\cdot q(x)+r(x)$ ، ودرجة ناتج القسمة $q(x)$: $7-3=4$" "\n"
  r"درجة الباقي أقل من درجة المقسوم عليه $3$ ، فأكبر درجة ممكنة له $2$",
  truth=degs32, tag='درجتا ناتج القسمة والباقي'),
# [bg1.1-13] BOOK gap (not in papers 1-30): possible rational zeros when the constant term is 0: x is taken out first (0 is a zero), then p/q of
# the remaining cubic; book S1 p. 22 ex 25 (أكتشف الخطأ: a polynomial with no constant term); template 2026 #2 «أيُّ الآتية» (f3q1: which is NOT a possible
# rational zero, constant -7; f24q2: which IS; neither has a zero constant term): 4x^4 - x^3 + 7x^2 - 9x; options = 0 (an actual zero, the trap
# of the missing constant term), 9/4 and -3/2 (possible), 4/9 = p/q swapped (the answer)
IndexQ('f32q2', U1[1], 'easy',
  F(r"أيُّ الآتية ليس صفرًا نسبيًّا مُحتمَلًا للاقتران: $f(x)=«0»$ ؟", (r'4x^{4}-x^{3}+7x^{2}-9x', F32Q2)),
  [O(r'\frac{4}{9}', R(4, 9)), O('0', 0), O(r'\frac{9}{4}', R(9, 4)), O(r'-\frac{3}{2}', -R(3, 2))],
  r"الحدّ الثابت صفر، فنُخرج $x$ عاملًا مشتركًا: $f(x)=x\,(4x^3-x^2+7x-9)$ ، إذن $0$ صفر للاقتران" "\n"
  r"أصفار $4x^3-x^2+7x-9$ النسبية المحتملة $\dfrac{p}{q}$: $p$ من عوامل $9$: $1,\ 3,\ 9$ ، و $q$ من عوامل $4$: $1,\ 2,\ 4$ ؛ و $\frac49$ ليس منها",
  truth=lambda vals: only(vals, lambda v_: sympify(v_) not in pz32(F32Q2)), tag='الأصفار النسبية المحتملة'),
# [bg1.2-7] BOOK gap (not in papers 1-30): a LITERAL numerator, (ax + b)/(x^2 - 16) = A/(x - 4) + B/(x + 4) -> B in terms of a and b; book S1 p. 34
# ex 29 (تبرير: A = (a + b)/2, B = (a - b)/2 for x^2 - 1); template 2026 #2 (distinct linear factors; f13q3 is symbolic only in the denominator, f1q3
# and f26q3 give A, B and ask a, b; the denominator x^2 - 16, not f31q3's x^2 - 9); options = the zero -4 (B) or 4 (A, the other constant) x the
# division by -8 kept or taken as 8
Q('f32q3', U1[2], 'hard',
  F(r"إذا كان: $«0»=\dfrac{A}{x-4}+\dfrac{B}{x+4}$ ، حيث $a$ و $b$ ثابتان، فإنّ قيمة الثابت $B$ هي:", (r'\frac{ax+b}{x^{2}-16}', (a*x+b)/(x**2-16))),
  [O(r'\frac{4a-b}{8}', (4*a-b)/8), O(r'\frac{b-4a}{8}', (b-4*a)/8), O(r'\frac{4a+b}{8}', (4*a+b)/8), O(r'-\frac{4a+b}{8}', -(4*a+b)/8)],
  r"$ax+b=A(x+4)+B(x-4)$" "\n"
  r"عند $x=-4$: $-4a+b=B(-8) \Rightarrow B=\dfrac{-4a+b}{-8}=\dfrac{4a-b}{8}$",
  truth=lambda: solve(Poly(a*x+b-SA32*(x+4)-SB32*(x-4), x).all_coeffs(), [SA32, SB32])[SB32], tag='إيجاد ثوابت في التجزئة'),
# ---------------- unit 2
# [bg2.1-8] BOOK gap (not in papers 1-30): the sum formula for cot, cot(x + y) = (cot x cot y - 1)/(cot x + cot y); book S1 p. 75 (unit test q23);
# template 2026 #6 «أيُّ الآتية» (an identity among four look-alike expressions; f17q4 tan x + tan y, f16q4 tan A from A - B are tan forms);
# options = the fraction of cot(x + y) or its reciprocal (tan(x + y): the tan formula copied with cot) x the numerator cot x cot y - 1 or 1 - cot x cot y
Q('f32q4', U2[1], 'medium',
  F(r"أيُّ الآتية يساوي $«0»$ ؟", (r'\cot(x+y)', cot(x+y))),
  [O(r'\frac{\cot x\cot y-1}{\cot x+\cot y}', (cot(x)*cot(y)-1)/(cot(x)+cot(y))), O(r'\frac{1-\cot x\cot y}{\cot x+\cot y}', (1-cot(x)*cot(y))/(cot(x)+cot(y))),
   O(r'\frac{\cot x+\cot y}{\cot x\cot y-1}', (cot(x)+cot(y))/(cot(x)*cot(y)-1)), O(r'\frac{\cot x+\cot y}{1-\cot x\cot y}', (cot(x)+cot(y))/(1-cot(x)*cot(y)))],
  r"$\cot(x+y)=\dfrac{\cos(x+y)}{\sin(x+y)}=\dfrac{\cos x\cos y-\sin x\sin y}{\sin x\cos y+\cos x\sin y}$" "\n"
  r"بقسمة البسط والمقام على $\sin x\sin y$: $\dfrac{\cot x\cot y-1}{\cot y+\cot x}$",
  truth=cot(x+y), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [bg2.2-2] BOOK gap (not in papers 1-30): sum to product for an EXACT VALUE, sin 105 + sin 15 = 2 sin 60 cos 45 = sqrt6/2 (papers 1-30 use sum to
# product only symbolically; exact values only product -> sum: f5q6, f24q5; bank: sin 75 - sin 15, cos 195 - cos 75); book S1 p. 74 (unit test q12-13);
# template 2026 #5 (an exact value, options of one kind); options = the sine-sum formula (2 sin cos) or the difference formula (2 cos 60 sin 45:
# sqrt2/2) x the factor 2 kept or lost
Q('f32q5', U2[2], 'medium',
  r"قيمة المقدار: $\sin105^\circ+\sin15^\circ$ هي:",
  [O(r'\frac{\sqrt{6}}{2}', sqrt(6)/2), O(r'\frac{\sqrt{2}}{2}', sqrt(2)/2), O(r'\frac{\sqrt{6}}{4}', sqrt(6)/4), O(r'\frac{\sqrt{2}}{4}', sqrt(2)/4)],
  r"$\sin A+\sin B=2\sin\dfrac{A+B}{2}\cos\dfrac{A-B}{2}$" "\n"
  r"$\sin105^\circ+\sin15^\circ=2\sin60^\circ\cos45^\circ=2\cdot\frac{\sqrt3}{2}\cdot\frac{\sqrt2}{2}=\frac{\sqrt6}{2}$",
  truth=sin(deg(105))+sin(deg(15)), tag='تحويل المجموع إلى ضرب'),
# [d2] 2026 #4: cos(theta/2) from cos theta = 1/5 with theta in the 4TH quadrant, so theta/2 is in the 2nd quadrant and the answer is NEGATIVE (earlier
# uses: f2q5 cos(theta/2) in the 3rd quadrant, f10q5 sin(theta/2) in the 4th (positive), f16q6 sin(theta/2) in the 3rd; published: 7/25, -7/9, -1/8,
# -1/9, 1/4 with sin(theta/2) in the 4th, sec theta = -3); options = sign (quadrant of theta/2) x the 1 + cos vs 1 - cos formula (sqrt10/5), as the model
Q('f32q6', U2[2], 'medium',
  r"إذا كان: $\frac{3\pi}{2}<\theta<2\pi$ ، $\cos\theta=\frac{1}{5}$ ، فإنّ قيمة $\cos\frac{\theta}{2}$ تساوي:",
  [O(r'-\frac{\sqrt{15}}{5}', -sqrt(15)/5), O(r'\frac{\sqrt{15}}{5}', sqrt(15)/5), O(r'-\frac{\sqrt{10}}{5}', -sqrt(10)/5), O(r'\frac{\sqrt{10}}{5}', sqrt(10)/5)],
  r"$\frac{3\pi}{4}<\frac{\theta}{2}<\pi$ (الربع الثاني) فجيب التمام سالب" "\n"
  r"$\cos\frac{\theta}{2}=-\sqrt{\dfrac{1+\cos\theta}{2}}=-\sqrt{\dfrac{6/5}{2}}=-\sqrt{\dfrac35}=-\dfrac{\sqrt{15}}{5}$",
  truth=cos((2*pi-acos(R(1, 5)))/2), tag='نصف الزاوية مع تحديد الربع'),
# [e17] E (expected), template 2026 #7 (a quadratic in one ratio): the NUMBER of solutions of 2sin^2 x + 3sin x + 1 = 0 in [0, 2 pi]: sin x = -1/2
# (7pi/6, 11pi/6) and sin x = -1 (3pi/2 only) (earlier uses: f1q8 the number for the zero product sin x cos x = 0, f2q8 the sum for tan x + sqrt3 = 0,
# f19q8 the sum for a quadratic in cos; here a quadratic in sin whose root -1 gives ONE quadrantal angle); options = small counts from real slips
# (4 = the quadrantal value sin x = -1 given two angles like the other value; 2 = the root -1 lost; 1 = the root -1/2 lost)
Q('f32q7', U2[3], 'medium',
  F(r"عدد حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi]$ هو:", (r'2\sin^{2}x+3\sin x+1', 2*sin(x)**2+3*sin(x)+1)),
  [O('3', 3), O('4', 4), O('2', 2), O('1', 1)],
  r"$(2\sin x+1)(\sin x+1)=0$ ، إذن $\sin x=-\frac12$ أو $\sin x=-1$" "\n"
  r"$\sin x=-\frac12 \Rightarrow x=\frac{7\pi}{6},\ \frac{11\pi}{6}$ ، و $\sin x=-1 \Rightarrow x=\frac{3\pi}{2}$ ، فعدد الحلول $3$",
  truth=lambda: len(sols(2*sin(x)**2+3*sin(x)+1, 0, 2*pi, closed_hi=True)), tag='عدد الحلول في فترة مغلقة'),
# [e15] E (expected; WB u2-l3 #13-14: a periodic quantity, the first time it reaches a level), template 2026 #18 (context, units in the stem and the
# options): a NEW context, the temperature of a city T = 18 - 6 cos(pi t/12) degrees C, the first time it is 21 C (earlier uses: Ferris wheels with
# a - b cos (f20q7, u2e7q11), the depth of a harbour 10 + 4 sin (f30q8)); here cos = -1/2, so the angle is in the 2nd quadrant; options = cos = -1/2
# vs +1/2 x the first vs the second angle (2pi/3 -> 8 h, pi/3 -> 4 h, 4pi/3 -> 16 h, 5pi/3 -> 20 h)
Q('f32q8', U2[3], 'medium',
  r"تتغيّر درجة الحرارة في إحدى المدن خلال اليوم، وتُعطى بدرجات سلسيوس بعد $t$ ساعة من منتصف الليل بالعلاقة: $T=18-6\cos\frac{\pi t}{12}$ ، فإنّ أقلّ زمن بعد منتصف الليل تصبح عنده درجة الحرارة $21^\circ\text{C}$ هو:",
  [O('8', 8, units='h'), O('4', 4, units='h'), O('16', 16, units='h'), O('20', 20, units='h')],
  r"$18-6\cos\frac{\pi t}{12}=21 \Rightarrow \cos\frac{\pi t}{12}=-\frac12$ ، وأصغر زاوية موجبة $\frac{\pi t}{12}=\frac{2\pi}{3}$" "\n"
  r"$t=8\ \text{h}$",
  truth=lambda: min(sols(-6*cos(pi*x/12)-3, 0, 24)), tag='تطبيق حياتي على المعادلات المثلثية'),
# ---------------- unit 4
# [bg4.1-2] BOOK gap (not in papers 1-30): Arg with a NON-special reference angle, written by the quadrant rule as a tan^-1 expression,
# Arg(-5 + 3i) = pi - tan^-1(3/5) (papers 1-30: always a special reference angle, or the symbol alpha in 11h); book S1 pp. 159-162 (rules, Ex 6:
# Arg(-3 + 8i)); template 2025s #21 / 2026 #24 (Arg of a given number, options of one kind); options = the 2nd-quadrant rule pi - alpha or the
# 3rd-quadrant rule alpha - pi x the ratio b/a or a/b inside tan^-1
Q('f32q19', U4[1], 'easy',
  r"السعة الرئيسة للعدد: $z=-5+3i$ هي:",
  [O(r'\pi-\tan^{-1}\frac{3}{5}', pi-atan(R(3, 5))), O(r'\tan^{-1}\frac{3}{5}-\pi', atan(R(3, 5))-pi),
   O(r'\pi-\tan^{-1}\frac{5}{3}', pi-atan(R(5, 3))), O(r'\tan^{-1}\frac{5}{3}-\pi', atan(R(5, 3))-pi)],
  r"الجزء الحقيقي سالب والتخيلي موجب، فالعدد في الربع الثاني، وزاوية الإسناد $\alpha=\tan^{-1}\frac{3}{5}$" "\n"
  r"$\text{Arg}(z)=\pi-\alpha=\pi-\tan^{-1}\frac{3}{5}$",
  truth=arg(-5+3*I), tag='السعة الرئيسة', lead=NOTE_I(19, 25)),
# [11c] 2024 #19: z = c + ai with |z| given -> the positive a; here the unknown has a COEFFICIENT, z = 1 + 2ai with |z| = 5, so (2a)^2 = 4a^2,
# and the answer is a surd as in the model (earlier uses: f1q19 a surd real part -sqrt5; f2q19 the constant k in 15/k; f26q19 the modulus of the
# shifted z + 1 = 3 + ki, i.e. |3 + 4i| = 5, avoided here; published c = -2, 2, -2 sqrt5); options = (2a)^2 = 4a^2 or 2a^2 (2 sqrt3) x the root
# taken or forgotten (6, 12)
Q('f32q20', U4[1], 'easy',
  F(r"إذا كان: $z=«0»$ ، حيث $|z|=5$ ، فإنّ القيمة الموجبة للثابت $a$ هي:", (r'1+2ai', 1+2*a*I)),
  [O(r'\sqrt{6}', sqrt(6)), O(r'2\sqrt{3}', 2*sqrt(3)), O('6', 6), O('12', 12)],
  r"$|z|=\sqrt{1^2+(2a)^2}=5 \Rightarrow 1+4a^2=25$" "\n" r"$4a^2=24 \Rightarrow a^2=6 \Rightarrow a=\sqrt6$ (القيمة الموجبة)",
  truth=lambda: [r_ for r_ in solve(Abs(1+2*X*I)-5, X) if r_ > 0][0], tag='إيجاد ثابت بمعلومية المقياس'),
# [12F] 2026 #20 (z + iw + k): shared stem z = -3 + 2i, w = 3 - 4i; this item asks iz + |w|, the modulus of w as the real constant k (a new form:
# |w| inside the operation; published: |z|^2 + w, z conj(z) + iw); options = real part: i^2 = -1 vs +1 in iz (3 vs 7) x |w| = 5 or the root
# forgotten, |w|^2 = 25 (both slips in the real part, the imaginary part -3 is common)
Q('f32q21', U4[2], 'easy',
  r"ناتج $iz+|w|$ هو:",
  [O('3-3i', 3-3*I), O('7-3i', 7-3*I), O('23-3i', 23-3*I), O('27-3i', 27-3*I)],
  r"$iz=i(-3+2i)=-3i+2i^2=-2-3i$ ، $|w|=\sqrt{3^2+(-4)^2}=5$" "\n" r"$iz+|w|=-2-3i+5=3-3i$",
  truth=expand(I*Z32+Abs(W32)), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=-3+2i$ ، $w=3-4i$", 21, 22)),
# [12F] 2024 #21 (the square of a complex number): shared stem z = -3 + 2i, w = 3 - 4i; this item asks (conj z)^2, the square of the CONJUGATE (a new
# form; published squares: w^2, z^2 - w^2, (z - w)^2, (z + conj(w))^2, z^2 w); options = real part (i^2 = -1 vs +1: 5 vs 13) x sign of the
# imaginary part (the conjugate taken or forgotten: z^2 = 5 - 12i)
Q('f32q22', U4[2], 'medium',
  r"ناتج $(\bar{z})^{2}$ بالصورة القياسية هو:",
  [O('5+12i', 5+12*I), O('13+12i', 13+12*I), O('5-12i', 5-12*I), O('13-12i', 13-12*I)],
  r"$\bar z=-3-2i$" "\n" r"$(\bar z)^2=(-3-2i)^2=9+12i+4i^2=5+12i$",
  truth=expand(conjugate(Z32)**2), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [bg4.2-7] BOOK gap (not in papers 1-30): the square roots of a PURE IMAGINARY number, -18i: x^2 - y^2 = 0 and 2xy = -18 (papers 1-30: both parts
# non-zero, 12c f1q24, f2q24, f26q24; l2g f20q23); book S1 p. 173 أتحقق b (the roots of -9i); template 2024 #24 (12c: the square roots of a complex number; options +-(..));
# options = the parts of opposite or of the same sign (+-(3 + 3i), whose square is +18i) x 2xy = -18 solved as xy = -9 or as xy = -18 (3 sqrt2)
Q('f32q23', U4[2], 'medium',
  r"الجذران التربيعيان للعدد $-18i$ هما:",
  [O(r'\pm(3-3i)', FiniteSet(3-3*I, -3+3*I), 'set'), O(r'\pm(3+3i)', FiniteSet(3+3*I, -3-3*I), 'set'),
   O(r'\pm(3\sqrt{2}-3\sqrt{2}i)', FiniteSet(3*sqrt(2)-3*sqrt(2)*I, -3*sqrt(2)+3*sqrt(2)*I), 'set'),
   O(r'\pm(3\sqrt{2}+3\sqrt{2}i)', FiniteSet(3*sqrt(2)+3*sqrt(2)*I, -3*sqrt(2)-3*sqrt(2)*I), 'set')],
  r"$(x+yi)^2=-18i \Rightarrow x^2-y^2=0$ ، $2xy=-18$" "\n"
  r"$xy=-9$ و $y=-x \Rightarrow x^2=9 \Rightarrow x=\pm3$ ، فالجذران $\pm(3-3i)$",
  truth=croots(z**2+18*I), tag='الجذور التربيعية للعدد المركب'),
# [12a2] 2024 #22: an equality with a quotient -> a, here the unknown b sits in the DENOMINATOR and the right side is known,
# (a - 3i)/(b + i) = 2 - i (earlier uses: f4q24 (a - ki)/(1 + mi) = b + ni, f13q24 (a - i)/(1 - 2i) = b + 3i; published: (a - 4i)/(1 + 2i) = b - 2i,
# (a + 5i)/(2 + i) = b + 3i, (a - 8i)/(1 - 3i) = b + i); options = list of actual mistakes (i^2 = +1: 9; b given instead of a: 5; the imaginary
# equation 2 - b = 3 with the sign of -3 lost: -1)
Q('f32q24', U4[2], 'medium',
  r"إذا كان: $\dfrac{a-3i}{b+i}=2-i$ ، حيث $a$ و $b$ عددان حقيقيان، فإنّ قيمة $a$ هي:",
  [O('11', 11), O('9', 9), O('5', 5), O('-1', -1)],
  r"بالضرب التبادلي: $a-3i=(2-i)(b+i)=2b+2i-bi-i^2=(2b+1)+(2-b)i$" "\n"
  r"الجزء التخيلي: $2-b=-3 \Rightarrow b=5$ ، والجزء الحقيقي: $a=2b+1=11$",
  truth=lambda: solve([re(expand(X-3*I-(2-I)*(Y+I))), im(expand(X-3*I-(2-I)*(Y+I)))], [X, Y])[X], tag='تساوي عددين مركبين'),
# [13b] 2023 #25: perpendicular bisector drawn on a grid with its two points, here A(-4, 1) and B(2, 1) on a HORIZONTAL segment, so l is the
# vertical line x = -1 (earlier uses: f10q25 A(-3, 2)/B(1, -2) and f20q25 A(-2, 0)/B(-3, 3), slanted lines; published points: (-2, 3)/(2, 1),
# (-3, -2)/(1, 2), (3, 3)/(1, -1), (0, 3)/(4, 1)); options = each point read as a + bi or with its coordinates swapped (b + ai) x the sign of
# the terms (z - z0 or z + z0)
IndexQ('f32q25', U4[3], 'medium',
  r"معتمدًا الشكل الآتي، ما معادلة المستقيم $l$ (بدلالة $z$) المُمثَّل بيانيًّا؟",
  [T(r'$|z+4-i|=|z-2-i|$', bisector(A32_25, B32_25)), T(r'$|z-1+4i|=|z-1-2i|$', bisector(swap32(A32_25), swap32(B32_25))),
   T(r'$|z-4+i|=|z+2+i|$', bisector(-A32_25, -B32_25)), T(r'$|z+1-4i|=|z+1+2i|$', bisector(-swap32(A32_25), -swap32(B32_25)))],
  r"$l$ عمود منصّف للقطعة $AB$ ، حيث $A(-4,1)$ أي $-4+i$ ، و $B(2,1)$ أي $2+i$" "\n"
  r"$|z-(-4+i)|=|z-(2+i)| \Rightarrow |z+4-i|=|z-2-i|$",
  truth=region_truth(bisector(A32_25, B32_25), L32_25, 5), figure=figure('f32q25', fig_bisector32(), 3.4, 3.4),
  tag='كتابة معادلة محل هندسي'),
]
