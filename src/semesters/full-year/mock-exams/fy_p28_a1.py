"""Full-year mock paper 28, items 1-8 and 19-25 (units 1, 2, 4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
import cmath
import math
import numpy as np
from sympy import asin, div, expand_trig, nsimplify, symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F28Q1 = 2*x**3 - x**2 - 7*x + 6                     # f28q1: (x - 1)(x + 2)(2x - 3); (x - 2) is not a factor
K28 = symbols('k')                                   # f28q2: the unknown coefficient
F28Q2 = K28*x**3 - 7*x**2 + 5*x - 2                  # f28q2: the table on (x - 3), the leading coefficient k brought down
N28Q3 = 4*x**2 + 9*x - 3                             # f28q3: numerator; the denominator x^3 - 7x - 6 = (x + 1)(x + 2)(x - 3)
D28Q3 = x**3 - 7*x - 6
AL28 = arg(-2 - 5*I)                                 # f28q19: alpha = Arg(-2 - 5i), a number of the 3rd quadrant
Z28, W28 = 4 + 3*I, -2 + I                           # f28q21-22: the shared stem
V28_25, TH28_25 = -2 + 1j, -math.pi/4               # f28q25: open vertex (-2, 1) in the 2nd quadrant, the ray going down to the right
PR28_25 = [('seg', V28_25, V28_25 + 9.0*cmath.exp(1j*TH28_25), False), ('open', V28_25)]


def pol28(r_, th_):
    """r(cos th + i sin th) in standard form (the value of a trig-form option)."""
    return expand(r_*(cos(th_) + I*sin(th_)))


def fig_ray28():
    """the ray Arg(z + 2 - i) = -pi/4 (f28q25, 2026r #23 style): open vertex at -2 + i, dashed reference line to the right, arrowhead;
    no angle printed (it is the answer)."""
    def draw(fig, ax):
        complex_axes(ax, 4)
        tip_ = V28_25 + 5.6*cmath.exp(1j*TH28_25)
        ax.plot([V28_25.real, 3.7], [V28_25.imag, V28_25.imag], color='#777777', lw=1.1, ls='--')
        ax.annotate('', (tip_.real, tip_.imag), (V28_25.real, V28_25.imag),
                    arrowprops=dict(arrowstyle='-|>', color=LINE, lw=1.8, shrinkA=0, shrinkB=0, mutation_scale=12))
        ax.plot(V28_25.real, V28_25.imag, 'o', mfc='white', mec=LINE, ms=6, zorder=5)
        ax.set_xlim(-4, 4); ax.set_ylim(-4, 4)
    return draw


A28_1 = [
# ---------------- unit 1
# [a10] E (expected: which linear expression is a factor), template 2026 #2 «أيُّ الآتية»: asked the other way, which is NOT a factor (published: which IS
# a factor of x^3 - 13x - 12, x^3 - 4x^2 + x + 6 and 2x^3 + 9x^2 + 7x - 6); here 2x^3 - x^2 - 7x + 6 = (x - 1)(x + 2)(2x - 3), a leading 2 and the zero 3/2;
# options = list: the three true factors and the key (x - 2), the zero-sign flip of the factor (x + 2)
IndexQ('f28q1', U1[1], 'easy',
  F(r"أيُّ الآتية **ليس** عاملًا للاقتران: $f(x)=«0»$ ؟", (r'2x^{3}-x^{2}-7x+6', F28Q1)),
  [O('(x-2)', x-2), O('(x-1)', x-1), O('(x+2)', x+2), O('(2x-3)', 2*x-3)],
  r"نعوّض صفر كل بديل: $f(1)=2-1-7+6=0$ ، $f(-2)=-16-4+14+6=0$ ، $f\left(\frac32\right)=\frac{27}{4}-\frac94-\frac{21}{2}+6=0$" "\n"
  r"أمّا $f(2)=16-4-14+6=4\ne0$ ، إذن $(x-2)$ ليس عاملًا",
  truth=lambda vals: only(vals, lambda v_: div(F28Q1, v_, x)[1] != 0), tag='نظرية العوامل: تحديد عامل'),
# [b3] E (expected; book «طريقة الجدول»), template 2026 #3: synthetic-division table printed in the stem; the unknown is the LEADING coefficient k, the
# number brought down under it is blank and the product 6 under -7 is given (published uses: the constant term, f1q1; a middle coefficient, u1e4q4; the
# remainder with the zero unknown, u1e9q4); options = divide vs multiply (3k = 6 vs k = 3 x 6) x the zero's sign (3 vs -3)
Q('f28q2', U1[1], 'medium',
  F(r"إذا كان الجدول الآتي يُمثِّل القسمة التركيبية لكثير الحدود: $f(x)=«0»$ على $(x-3)$: $$\begin{array}{r|rrrr}3 & k & -7 & 5 & -2\\ & \downarrow & 6 & -3 & 6\\ \hline & \square & -1 & 2 & 4\end{array}$$ فإنّ قيمة الثابت $k$ هي:",
    (r'kx^{3}-7x^{2}+5x-2', F28Q2)),
  [O('2', 2), O('18', 18), O('-2', -2), O('-18', -18)],
  r"المعامل الأول يُنزَل كما هو، إذن العدد الناقص $\square=k$" "\n"
  r"والعدد $6$ ناتج ضرب الصفر $3$ فيه: $3k=6 \Rightarrow k=2$ (وللتحقق: $-7+6=-1$)",
  truth=lambda: solve(rem(F28Q2, 3) - 4, K28)[0], tag='إكمال جدول القسمة التركيبية'),
# [n28-3] NEW (not in papers 1-10; another form in f18q2): partial fractions whose CUBIC denominator must first be factored by the factor theorem, x^3 - 7x - 6 =
# (x + 1)(x + 2)(x - 3) (the published three-factor items take out a common x: p6); source: WB u1-l2 with u1-l1 (a rational zero by trial, one
# synthetic division); template 2026 #2 «أيُّ الآتية»: options = the zeros' signs in the factors (written (x - 1)(x - 2)(x + 3)) x the sign of the
# constant over (x + 2) (the cover-up denominator (-1)(-5) taken negative)
Q('f28q3', U1[2], 'hard',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{4x^{2}+9x-3}{x^{3}-7x-6}', N28Q3/D28Q3)),
  [O(r'\frac{2}{x+1}-\frac{1}{x+2}+\frac{3}{x-3}', 2/(x+1)-1/(x+2)+3/(x-3)), O(r'\frac{2}{x+1}+\frac{1}{x+2}+\frac{3}{x-3}', 2/(x+1)+1/(x+2)+3/(x-3)),
   O(r'\frac{2}{x-1}-\frac{1}{x-2}+\frac{3}{x+3}', 2/(x-1)-1/(x-2)+3/(x+3)), O(r'\frac{2}{x-1}+\frac{1}{x-2}+\frac{3}{x+3}', 2/(x-1)+1/(x-2)+3/(x+3))],
  r"$x=-1$ صفر للمقام: $-1+7-6=0$ ، وبالقسمة التركيبية: $x^3-7x-6=(x+1)(x^2-x-6)=(x+1)(x+2)(x-3)$" "\n"
  r"$A=\dfrac{4-9-3}{(1)(-4)}=2$ ، $B=\dfrac{16-18-3}{(-1)(-5)}=-1$ ، $C=\dfrac{36+27-3}{(4)(5)}=3$",
  truth=N28Q3/D28Q3, tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i7] E (expected; WB u2-l1 #11-12), template 2026 #5: the exact value of a RECIPROCAL ratio, sec(pi/12) = 1/cos(pi/4 - pi/6) by the difference formula
# (published: cos 165 deg, sin 345 deg, tan(11 pi/12), tan(7 pi/12), cos 285 deg, sin(13 pi/12); none asks sec or csc); options = reciprocal taken or not
# ((sqrt6 + sqrt2)/4 = cos(pi/12)) x the sign of the cos difference formula (written with a minus it gives cos(5 pi/12), whose reciprocal is sqrt6 + sqrt2)
Q('f28q4', U2[1], 'easy',
  F(r"القيمة الدقيقة لـ $«0»$ هي:", (r'\sec\frac{\pi}{12}', sec(pi/12))),
  [O(r'\sqrt{6}-\sqrt{2}', sqrt(6)-sqrt(2)), O(r'\sqrt{6}+\sqrt{2}', sqrt(6)+sqrt(2)),
   O(r'\frac{\sqrt{6}+\sqrt{2}}{4}', (sqrt(6)+sqrt(2))/4), O(r'\frac{\sqrt{6}-\sqrt{2}}{4}', (sqrt(6)-sqrt(2))/4)],
  r"$\cos\dfrac{\pi}{12}=\cos\left(\dfrac{\pi}{4}-\dfrac{\pi}{6}\right)=\dfrac{\sqrt2}{2}\cdot\dfrac{\sqrt3}{2}+\dfrac{\sqrt2}{2}\cdot\dfrac12=\dfrac{\sqrt6+\sqrt2}{4}$" "\n"
  r"$\sec\dfrac{\pi}{12}=\dfrac{4}{\sqrt6+\sqrt2}=\dfrac{4(\sqrt6-\sqrt2)}{6-2}=\sqrt6-\sqrt2$",
  truth=sec(pi/12), tag='قيم دقيقة بمتطابقات المجموع والفرق'),
# [n28-5] NEW (not in papers 1-10; another form in f12q5): the value of sin 3theta from sin theta, through sin(2theta + theta) = sin 2theta cos theta + cos 2theta sin theta
# = 3 sin theta - 4 sin^3 theta (cos theta appears squared, so the quadrant does not matter); source: unit bank u2e3q7 (cos 3x = 4cos^3 x - 3cos x as an
# identity) and WB u2-l2; template 2026 #4 (one ratio given -> the ratio of a multiple angle, a fraction answer): options = sign (4 sin^3 - 3 sin, the
# shape of the cos 3theta formula) x power (sin^2 theta instead of sin^3 theta: 1 - 4/9)
Q('f28q5', U2[2], 'medium',
  r"إذا كان: $\sin\theta=\frac{1}{3}$ ، $0<\theta<\frac{\pi}{2}$ ، فإنّ قيمة $\sin3\theta$ هي:",
  [O(r'\frac{23}{27}', R(23, 27)), O(r'-\frac{23}{27}', -R(23, 27)), O(r'\frac{5}{9}', R(5, 9)), O(r'-\frac{5}{9}', -R(5, 9))],
  r"$\sin3\theta=\sin(2\theta+\theta)=2\sin\theta\cos^2\theta+(1-2\sin^2\theta)\sin\theta=3\sin\theta-4\sin^3\theta$" "\n"
  r"$\sin3\theta=3\times\frac13-4\times\frac{1}{27}=1-\frac{4}{27}=\frac{23}{27}$",
  truth=lambda: nsimplify(expand_trig(sin(3*asin(R(1, 3))))), tag='ثلاثة أمثال الزاوية بمعلومية نسبة'),
# [n28-6] NEW (not in papers 1-10; another form in f13q6): sin^4 x + cos^4 x from a given sin 2x: (sin^2 x + cos^2 x)^2 - 2 sin^2 x cos^2 x = 1 - (1/2) sin^2 2x (the published
# fourth powers are only the difference cos^4 2x - sin^4 2x, d11); source: WB u2-l2 (double angle, power reduction); template 2026 #4 (a given ratio ->
# a value, a fraction answer): options = sin x cos x = 1/3 vs sin 2x = 2/3 put in its place x the 2 of 2 sin^2 x cos^2 x kept or lost
Q('f28q6', U2[2], 'medium',
  r"إذا كان: $\sin2x=\frac{2}{3}$ ، فإنّ قيمة $\sin^{4}x+\cos^{4}x$ هي:",
  [O(r'\frac{7}{9}', R(7, 9)), O(r'\frac{8}{9}', R(8, 9)), O(r'\frac{1}{9}', R(1, 9)), O(r'\frac{5}{9}', R(5, 9))],
  r"$\sin^4x+\cos^4x=\left(\sin^2x+\cos^2x\right)^2-2\sin^2x\cos^2x=1-2\left(\sin x\cos x\right)^2$" "\n"
  r"$\sin x\cos x=\frac12\sin2x=\frac13$ ، إذن $\sin^4x+\cos^4x=1-2\times\frac19=\frac79$",
  truth=lambda: nsimplify(N(sin(asin(R(2, 3))/2)**4 + cos(asin(R(2, 3))/2)**4, 40), tolerance=1e-25),
  tag='مجموع القوى الرابعة بمعلومية ضعف الزاوية'),
# [e9] E (expected; WB u2-l3 #9), template 2026 #7 (solutions in [0, 2 pi)): a sum of two fractions that becomes ONE reciprocal ratio,
# sin x/(1 - cos x) + sin x/(1 + cos x) = -4 -> 2 csc x = -4 -> sin x = -1/2 (published: numerators 1 or 3 give sec^2 x = 2 or 6/sin^2 x = 8, squares with
# +- roots; here a first power and the numerators sin x); options = sign of sin x x reference angle pi/6 vs pi/3
Q('f28q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-4$ في الفترة $[0,\,2\pi)$ هي:", (r'\frac{\sin x}{1-\cos x}+\frac{\sin x}{1+\cos x}', sin(x)/(1-cos(x))+sin(x)/(1+cos(x)))),
  [O(st(r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(7*P/6, 11*P/6), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'),
   O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set')],
  r"$\dfrac{\sin x(1+\cos x)+\sin x(1-\cos x)}{1-\cos^2x}=\dfrac{2\sin x}{\sin^2x}=\dfrac{2}{\sin x}=2\csc x$" "\n"
  r"$2\csc x=-4 \Rightarrow \sin x=-\frac12 \Rightarrow x=\frac{7\pi}{6},\ \frac{11\pi}{6}$",
  truth=lambda: FiniteSet(*sols(sin(x)/(1-cos(x))+sin(x)/(1+cos(x))+4, 0, 2*pi)), tag='معادلة فيها مقلوب نسبة'),
# [e2] 2026 #8 (reciprocal ratio + double angle in an interval): cot x - tan x = 2 sqrt3 -> (cos^2 x - sin^2 x)/(sin x cos x) = 2 cot 2x -> cot 2x = sqrt3
# on (0, pi) (published: a sin x + b sec x = 0, a cos x + b csc x = 0, 2 sqrt2 cot x + csc^2 x = 0; cot - tan appears only inside the identity
# (cot t - tan t)/(cot t + tan t), d12); options = 2x halved or not (7 pi/6 falls outside the interval, as the model) x cot 2x = sqrt3 read as tan 2x = sqrt3
Q('f28q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=2\sqrt{3}$ في الفترة $(0,\,\pi)$ هي:", (r'\cot x-\tan x', cot(x)-tan(x))),
  [O(st(r'\frac{\pi}{12}', r'\frac{7\pi}{12}'), S_(P/12, 7*P/12), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{7\pi}{6}'), S_(P/6, 7*P/6), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{2\pi}{3}'), S_(P/6, 2*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{4\pi}{3}'), S_(P/3, 4*P/3), 'set')],
  r"$\cot x-\tan x=\dfrac{\cos^2x-\sin^2x}{\sin x\cos x}=\dfrac{\cos2x}{\frac12\sin2x}=2\cot2x$" "\n"
  r"$2\cot2x=2\sqrt3 \Rightarrow \cot2x=\sqrt3$ ، و $0<2x<2\pi$: $2x=\frac{\pi}{6},\ \frac{7\pi}{6} \Rightarrow x=\frac{\pi}{12},\ \frac{7\pi}{12}$",
  truth=lambda: FiniteSet(*sols(cot(x)-tan(x)-2*sqrt(3), 0, pi, closed_lo=False, closed_hi=False)), tag='معادلة فيها مقلوب نسبة وزاوية مضاعفة'),
# ---------------- unit 4
# [11h] 2024 #20: Arg(a + bi) = alpha -> Arg(b + ai), here a number of the THIRD quadrant: Arg(-2 - 5i) = alpha -> Arg(-5 - 2i) = -3pi/2 - alpha (published:
# both numbers in the 1st quadrant, and a 2nd-quadrant alpha with the swap in the 4th); options = the Arg of the numbers taken for the swap with a sign lost:
# 5 + 2i (-pi/2 - alpha), -5 + 2i (alpha + 3pi/2), 5 - 2i (alpha + pi/2), i.e. the real part's sign x the imaginary part's sign
Q('f28q19', U4[1], 'medium',
  r"إذا كان: $\text{Arg}(-2-5i)=\alpha$ ، فإنّ $\text{Arg}(-5-2i)$ هي:",
  [O(r'-\frac{3\pi}{2}-\alpha', -3*P/2-AL28, sym={'alpha': AL28}), O(r'-\frac{\pi}{2}-\alpha', -P/2-AL28, sym={'alpha': AL28}),
   O(r'\alpha+\frac{3\pi}{2}', AL28+3*P/2, sym={'alpha': AL28}), O(r'\alpha+\frac{\pi}{2}', AL28+P/2, sym={'alpha': AL28})],
  r"$\alpha=-\pi+\theta$ حيث $\tan\theta=\frac52$ ، و $\text{Arg}(-5-2i)=-\pi+\beta$ حيث $\tan\beta=\frac25$ ، أي $\beta=\frac{\pi}{2}-\theta$" "\n"
  r"$\text{Arg}(-5-2i)=-\pi+\frac{\pi}{2}-(\alpha+\pi)=-\frac{3\pi}{2}-\alpha$",
  truth=arg(-5-2*I), tag='السعة الرئيسة', lead=NOTE_I(19, 25)),
# [11n] 2026 #19 (z = 2 + ib, b < 0, |z| = 4): a use in the FIRST quadrant, z = a + 5i with a > 0 and |z| = 10 (published: the 2nd quadrant a + 4i, the 3rd
# -4 sqrt3 + ib and a - 3i, the 4th 6 + ib and a - 6i); options = reference angle pi/6 vs pi/3 (tan^-1(a/b) inverted) x the condition a > 0 kept or ignored
Q('f28q20', U4[1], 'easy',
  r"إذا كان: $z=a+5i$ ، حيث $a>0$ ، وكان: $|z|=10$ ، فإنّ الصورة المثلثية للعدد المركّب $z$ هي:",
  [O(trig('10', r'\frac{\pi}{6}'), pol28(10, P/6)), O(trig('10', r'\frac{\pi}{3}'), pol28(10, P/3)),
   O(trig('10', r'\frac{5\pi}{6}'), pol28(10, 5*P/6)), O(trig('10', r'\frac{2\pi}{3}'), pol28(10, 2*P/3))],
  r"$a^2+25=100 \Rightarrow a=5\sqrt3$ (لأنّ $a>0$) ، فـ $z=5\sqrt3+5i$ في الربع الأول" "\n"
  r"$\tan\theta=\dfrac{5}{5\sqrt3}=\dfrac{1}{\sqrt3} \Rightarrow \theta=\frac{\pi}{6}$ ، إذن $z=10\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right)$",
  truth=lambda: [s_ for s_ in solve(X**2 + 25 - 100, X) if s_ > 0][0] + 5*I, tag='الصورة المثلثية بشروط'),
# [12F] 2026 #20 (z + iw + 12): first item of the shared stem, z - i conj(w) (i times a conjugate, subtracted; published: iz + conj(w), conj(z) + iw,
# z - iw + 2, iz - w, 2iz + w, z + conj(w) - 2i); options = real part (i^2 = -1 vs +1 in i conj(w); the conjugate forgotten gives the same 5) x imaginary
# part (the minus distributed on -2i or not), as the model
Q('f28q21', U4[2], 'easy',
  r"ناتج $z-i\bar{w}$ هو:",
  [O('3+5i', 3+5*I), O('5+5i', 5+5*I), O('3+i', 3+I), O('5+i', 5+I)],
  r"$\bar w=-2-i$ ، $i\bar w=-2i-i^2=1-2i$" "\n" r"$z-i\bar w=(4+3i)-(1-2i)=3+5i$",
  truth=expand(Z28 - I*conjugate(W28)), tag='العمليات على الأعداد المركبة (نص مشترك)',
  lead=shared(r"إذا كان: $z=4+3i$ ، $w=-2+i$", 21, 22)),
# [12F] 2026 #21 (zw) / 2026r #21 (z/w): second item of the shared stem, (z - w)/(z + w): the difference and the sum first, then one division (published
# quotients: z/w, w/z, (z + w)/(2i), (z - w)/i, z/(1 + i), 1/z + w/|z|^2); options = the fraction inverted ((z + w)/(z - w)) x i^2 = +1 in the numerator
Q('f28q22', U4[2], 'medium',
  r"ناتج $\dfrac{z-w}{z+w}$ بالصورة القياسية هو:",
  [O('1-i', 1-I), O(r'\frac{1}{5}-i', R(1, 5)-I), O(r'\frac{1}{2}+\frac{1}{2}i', R(1, 2)+R(1, 2)*I), O(r'\frac{1}{10}+\frac{1}{2}i', R(1, 10)+R(1, 2)*I)],
  r"$z-w=6+2i$ ، $z+w=2+4i$" "\n"
  r"$\dfrac{6+2i}{2+4i}\cdot\dfrac{2-4i}{2-4i}=\dfrac{12-24i+4i-8i^2}{4+16}=\dfrac{20-20i}{20}=1-i$",
  truth=expand(simplify((Z28 - W28)/(Z28 + W28))), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [n28-23] NEW (not in papers 1-20): a quotient that simplifies to i, (1 + i)/(1 - i) = i, then a power with the year 2027 (2027 = 3 mod 4); source: WB
# u4-l2 (division) with u4-l1 (powers of i); template 2023 #18 (i^n with a year as the power; options = quadrantal values): options = -i, i (the quotient
# taken as -i, or 2027 read as 1 mod 4), -1 (2027 read as 2 mod 4), 1 (the quotient taken as 1, or 2027 read as 0 mod 4)
Q('f28q23', U4[2], 'easy',
  r"ناتج $\left(\dfrac{1+i}{1-i}\right)^{2027}$ هو:",
  [O('-i', -I), O('i', I), O('-1', -1), O('1', 1)],
  r"$\dfrac{1+i}{1-i}\cdot\dfrac{1+i}{1+i}=\dfrac{1+2i+i^2}{1-i^2}=\dfrac{2i}{2}=i$" "\n"
  r"$2027=4\times506+3$ ، إذن $i^{2027}=i^3=-i$",
  truth=lambda: expand(simplify((1+I)/(1-I))**2027), tag='قوى العدد المركب'),
# [l2f] E (expected; WB u4-l2 #10-13), template 2023 #22 (a quotient in trig form): z = -3 - 3i in standard form (3rd quadrant), w given by |w| = 6 and
# Arg(w) = pi/6 -> z/w in trig form (published: Arg(zw) with z = sqrt3 - i, and with z = -2 + 2 sqrt3 i and Arg(w) = -pi/4); options = the moduli divided
# the right way or inverted (sqrt2) x the arguments subtracted or added (-7 pi/12)
Q('f28q24', U4[2], 'medium',
  r"إذا كان: $z=-3-3i$ ، وكان: $|w|=6$ ، $\text{Arg}(w)=\frac{\pi}{6}$ ، فإنّ الصورة المثلثية للعدد $\dfrac{z}{w}$ هي:",
  [O(trig(r'\frac{\sqrt{2}}{2}', r'-\frac{11\pi}{12}'), pol28(sqrt(2)/2, -11*P/12)), O(trig(r'\sqrt{2}', r'-\frac{11\pi}{12}'), pol28(sqrt(2), -11*P/12)),
   O(trig(r'\frac{\sqrt{2}}{2}', r'-\frac{7\pi}{12}'), pol28(sqrt(2)/2, -7*P/12)), O(trig(r'\sqrt{2}', r'-\frac{7\pi}{12}'), pol28(sqrt(2), -7*P/12))],
  r"$|z|=\sqrt{9+9}=3\sqrt2$ ، و $z$ في الربع الثالث بزاوية إسناد $\frac{\pi}{4}$: $\text{Arg}(z)=-\frac{3\pi}{4}$" "\n"
  r"$\left|\dfrac zw\right|=\dfrac{3\sqrt2}{6}=\dfrac{\sqrt2}{2}$ ، $\text{Arg}\left(\dfrac zw\right)=-\dfrac{3\pi}{4}-\dfrac{\pi}{6}=-\dfrac{11\pi}{12}$",
  truth=expand(simplify((-3 - 3*I)/(6*(cos(P/6) + I*sin(P/6))))), tag='الضرب والقسمة بالصورة المثلثية'),
# [13g] 2026r #23: equation of a single ray read from a figure (open vertex, dashed reference line), here the vertex -2 + i in the SECOND quadrant and
# the ray going down to the RIGHT, Arg(z + 2 - i) = -pi/4 (published: vertex 1 - 2i at 3pi/4, vertex 1 + 2i at -3pi/4; paper 3: vertex 2i at -3pi/4; none
# goes down to the right); options = the sign of z0 (z - z0 vs z + z0) x the angle -pi/4 vs the switched -3pi/4 (measured toward the negative real axis)
IndexQ('f28q25', U4[3], 'medium',
  r"معادلة المحل الهندسي (بدلالة $z$) المُمثَّلة في الشكل الآتي هي:",
  [T(r'$\text{Arg}(z+2-i)=-\frac{\pi}{4}$', sector(V28_25, TH28_25, TH28_25)), T(r'$\text{Arg}(z+2-i)=-\frac{3\pi}{4}$', sector(V28_25, -3*math.pi/4, -3*math.pi/4)),
   T(r'$\text{Arg}(z-2+i)=-\frac{\pi}{4}$', sector(-V28_25, TH28_25, TH28_25)), T(r'$\text{Arg}(z-2+i)=-\frac{3\pi}{4}$', sector(-V28_25, -3*math.pi/4, -3*math.pi/4))],
  r"الشعاع يبدأ بالنقطة $(-2,\,1)$ (دائرة مفرغة، لا يشملها) أي العدد $-2+i$ ، فنكتب $\text{Arg}\big(z-(-2+i)\big)=\text{Arg}(z+2-i)$" "\n"
  r"ويتّجه إلى الأسفل واليمين مارًّا بالنقطتين $(-1,\,0)$ و $(0,\,-1)$ ، فزاويته مع الاتجاه الموجب (الخط المتقطّع) $-\frac{\pi}{4}$",
  truth=region_truth(sector(V28_25, TH28_25, TH28_25), PR28_25, 4), figure=figure('f28q25', fig_ray28(), 3.2, 3.2), tag='المحل الهندسي: الشعاع'),
]
