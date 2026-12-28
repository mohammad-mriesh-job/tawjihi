"""Full-year mock paper 41, items 1-8 and 19-25 (units 1, 2 and 4); imported by mock_fy.py. Papers 41 and 42 ask only ideas that no
item of the site asked before them (3622 items searched). The comment above each item starts with its [code]: GAP book = the 2008
student book (S1 = semester 1, S2 = semester 2, with the page), GAP ministry = a past ministry paper (2017-2026, essays included),
NEW FORM = a new combination of known steps, with no single source. Numbers and functions are never those of the source."""
import math
import numpy as np
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 41, part a1)
F41Q1 = -2*(x-2)*(x+1)**2                            # f41q1: crosses at 2, touches at -1, f(0) = 4
A41_, B41_ = symbols('a b', real=True)               # f41q3, f41q19: unknown constants
STEPS41_5 = [sin(x+P/6) - cos(x+P/3),                # f41q5: the expression, then the lines (1), (2), (3) as the student wrote them
             (sin(x)*cos(P/6)+cos(x)*sin(P/6)) - (cos(x)*cos(P/3)-sin(x)*sin(P/3)),
             sqrt(3)/2*sin(x)+cos(x)/2-cos(x)/2-sqrt(3)/2*sin(x),
             Integer(0)]
M41, N41 = 3 + 4*I, -5 + 12*I                        # f41q20-21: the two points of the shared stem
Z41_24 = 4 + I                                       # f41q24


def cubic41(cross, touch, y0):
    """the cubic that crosses the x-axis at `cross`, touches it at `touch` and meets the y-axis at y0 (f41q1)"""
    a_ = symbols('a_')
    f_ = a_*(x-cross)*(x-touch)**2
    return f_.subs(a_, solve(f_.subs(x, 0) - y0, a_)[0])


def _rem41(r1, c1, r2, c2):
    """remainder of f on (x - r1)(x - r2) when f = (x - r1) q + c1 and q leaves c2 on (x - r2); q = (x - r2) p + c2 for two trial p (f41q2)"""
    out = []
    for p_ in (x**2 + 3, 5*x - 1):
        f_ = expand((x-r1)*((x-r2)*p_ + c2) + c1)
        out.append(div(f_, expand((x-r1)*(x-r2)), x)[1])
    assert same(*out)
    return out[0]


def first_wrong41(steps):
    """number of the first written line that is not equal to the line before it (0 = no mistake) (f41q5)"""
    for k_ in range(1, len(steps)):
        if not same(steps[k_-1], steps[k_]):
            return k_
    return 0


def fam41(fam):
    """the solutions a general form (values, period) gives in [0, 2 pi) (f41q8)"""
    starts, per = fam
    return {nsimplify(simplify(s_ + n_*per)) for s_ in starts for n_ in range(-4, 5) if 0 <= s_ + n_*per < 2*P}


def cubic_fig41(fig, ax):
    axes_style(ax, (-3, 3.3), (-4.6, 9.6))
    xs = np.linspace(-2.15, 2.55, 300)
    ax.plot(xs, -2*(xs-2)*(xs+1)**2, color='#1f5fbf', lw=1.9)
    ax.set_xticks([-1]); ax.set_yticks([4]); ax.text(2.14, 0.35, '$2$', fontsize=11)
    for q_ in ((-1, 0), (2, 0), (0, 4)):
        ax.plot(*q_, 'o', color='#1f5fbf', ms=5)
    ax.text(1.35, 7.6, '$f(x)$', color='#1f5fbf', fontsize=12)


A41_1 = [
# ---------------- unit 1
# [gap B1] GAP book: the rule of a cubic from its graph: it crosses the axis at one zero and only touches it at another (squared factor), and
# the y-intercept gives the leading coefficient; S1 p. 16 example (a graph that meets the axis at one zero and touches it at another), p. 35 test 17.
# Site before: three distinct zeros in words (f26q2), the rule given with its graph (f37q1). Options = sign of the leading coefficient x which zero is squared
Q('f41q1', U1[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى كثير الحدود $f(x)$ من الدرجة الثالثة، فإنّ قاعدة الاقتران $f(x)$ هي:",
  [O(r'f(x)=-2(x-2)(x+1)^{2}', F41Q1, 'eq'), O(r'f(x)=2(x-2)(x+1)^{2}', -F41Q1, 'eq'),
   O(r'f(x)=(x+1)(x-2)^{2}', (x+1)*(x-2)**2, 'eq'), O(r'f(x)=-(x+1)(x-2)^{2}', -(x+1)*(x-2)**2, 'eq')],
  r"المنحنى يقطع المحور $x$ عند $x=2$ (عامل بسيط)، ويمسّه عند $x=-1$ (عامل مكرّر): $f(x)=a(x-2)(x+1)^2$" "\n"
  r"من الشكل $f(0)=4$: $a(-2)(1)=4 \Rightarrow a=-2$ ، إذن $f(x)=-2(x-2)(x+1)^2$",
  truth=lambda: cubic41(2, -1, 4), figure=figure('f41q1', cubic_fig41, 3.8, 3.4), tag='قاعدة كثير الحدود من تمثيله البياني'),
# [gap C1] NEW FORM: two divisions one after the other: f = (x - 3) q + 4 and q leaves -1 on (x + 2), so f = (x - 3)(x + 2) p - (x - 3) + 4.
# Site before: q given in full (u1e7q4, f4q2) or the two remainders of f itself (f5q2, f35q2). Options = the minus distributed or not x the sign of -1
Q('f41q2', U1[1], 'medium',
  r"عند قسمة كثير الحدود $f(x)$ على $(x-3)$ كان ناتج القسمة $q(x)$ والباقي $4$. إذا كان باقي قسمة $q(x)$ على $(x+2)$ هو $-1$ ، فإنّ باقي قسمة $f(x)$ على $(x-3)(x+2)$ هو:",
  [O('-x+7', 7-x), O('-x+1', 1-x), O('x+1', x+1), O('x+7', x+7)],
  r"$f(x)=(x-3)\,q(x)+4$ ، و $q(x)=(x+2)\,p(x)-1$" "\n"
  r"$f(x)=(x-3)\big((x+2)p(x)-1\big)+4=(x-3)(x+2)\,p(x)-(x-3)+4$ ، والباقي $-x+7$",
  truth=lambda: _rem41(3, 4, -2, -1), tag='باقي القسمة على حاصل ضرب عاملين من قسمتين متتاليتين'),
# [gap B4] GAP book: two unknowns of different kinds, a inside a factor of the denominator and b a numerator; S1 p. 35 unit test 15.
# Site before: both unknown in the numerator (f1q3, f26q3) or one unknown in the denominator (f36q3). Options = sign of a x sign of b
Q('f41q3', U1[2], 'medium',
  F(r"إذا كان: $«0»=\frac{8}{x-a}-\frac{b}{x+2}$ ، حيث $a$ و $b$ ثابتان، فإنّ قيمتَي $a$ و $b$ هما:", (r'\frac{5x+1}{(x-a)(x+2)}', (5*x+1)/((x-A41_)*(x+2)), {'a': A41_})),
  [O(r'a=-5,\ b=3', Tuple(-5, 3), 'pairs'), O(r'a=5,\ b=3', Tuple(5, 3), 'pairs'),
   O(r'a=-5,\ b=-3', Tuple(-5, -3), 'pairs'), O(r'a=5,\ b=-3', Tuple(5, -3), 'pairs')],
  r"بضرب الطرفين في $(x-a)(x+2)$: $5x+1=8(x+2)-b(x-a)$" "\n"
  r"معامل $x$: $8-b=5 \Rightarrow b=3$ ؛ والحدّ الثابت: $16+ab=1 \Rightarrow 3a=-15 \Rightarrow a=-5$",
  truth=lambda: (lambda s_: Tuple(s_[A41_], s_[B41_]))(
      solve(Poly(expand(5*x+1 - 8*(x+2) + B41_*(x-A41_)), x).all_coeffs(), [A41_, B41_], dict=True)[0]),
  tag='تجزئة: ثابتان أحدهما في المقام'),
# ---------------- unit 2
# [gap B6] GAP book: sum and difference formulas with TWO letters in numerator and denominator, one ratio of one letter is left; S1 p. 75 unit
# test 15, p. 48 ex 31. Site before: products of cosines (f20q4), one fraction split into tangents (f17q4). Options = sign x quotient turned over
Q('f41q4', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\sin(x+y)+\sin(x-y)}{\cos(x-y)-\cos(x+y)}', (sin(x+y)+sin(x-y))/(cos(x-y)-cos(x+y)))),
  [O(r'\cot y', cot(y)), O(r'-\cot y', -cot(y)), O(r'\tan y', tan(y)), O(r'-\tan y', -tan(y))],
  r"البسط: $\sin(x+y)+\sin(x-y)=2\sin x\cos y$ ، والمقام: $\cos(x-y)-\cos(x+y)=2\sin x\sin y$" "\n"
  r"المقدار $\dfrac{2\sin x\cos y}{2\sin x\sin y}=\cot y$",
  truth=lambda: (sin(x+y)+sin(x-y))/(cos(x-y)-cos(x+y)), tag='التبسيط بمتطابقات المجموع والفرق'),
# [gap B7] GAP book: find the first wrong line of a written solution («أكتشف الخطأ», S1 p. 49 ex 40): a minus that is not distributed over the
# expanded cosine. Site before: no item of any lesson asks to locate a mistake
IndexQ('f41q5', U2[1], 'medium',
  F(r"بسّطت طالبة المقدار: $«0»$ على النحو الآتي:" "\n"
    r"(1) $«1»$" "\n" r"(2) $«2»$" "\n" r"(3) $0$" "\n"
    r"أوّل خطوة وقع فيها خطأ هي:",
    (r'\sin\left(x+\frac{\pi}{6}\right)-\cos\left(x+\frac{\pi}{3}\right)', STEPS41_5[0]),
    (r'\left(\sin x\cos\frac{\pi}{6}+\cos x\sin\frac{\pi}{6}\right)-\left(\cos x\cos\frac{\pi}{3}-\sin x\sin\frac{\pi}{3}\right)', STEPS41_5[1]),
    (r'\frac{\sqrt{3}}{2}\sin x+\frac{1}{2}\cos x-\frac{1}{2}\cos x-\frac{\sqrt{3}}{2}\sin x', STEPS41_5[2])),
  [T('الخطوة (2)', 2), T('الخطوة (1)', 1), T('الخطوة (3)', 3), T('لا يوجد خطأ في الحلّ', 0)],
  r"الخطوة (1) صحيحة: $\cos(a+b)=\cos a\cos b-\sin a\sin b$" "\n"
  r"في الخطوة (2) يجب أن تتوزّع إشارة الطرح على القوس كاملًا، فالحدّ الأخير $+\frac{\sqrt3}{2}\sin x$ ، والناتج الصحيح $\sqrt3\sin x$",
  truth=lambda vals: only(vals, lambda n_: n_ == first_wrong41(STEPS41_5)), tag='اكتشاف الخطأ في تبسيط مقدار مثلثي'),
# [gap B10] GAP book: power reduction of tan^2 at a SHIFTED half angle, then cos(pi/2 - x) = sin x; S1 p. 60 ex 34 (tan^2(x/2 + pi/4)).
# Site before: tan^2 or cot^2 of kx with no shift (f31q6). Options = reduced upside down x the shift ignored
Q('f41q6', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\tan^{2}\left(\frac{\pi}{4}-\frac{x}{2}\right)', tan(P/4-x/2)**2)),
  [O(r'\frac{1-\sin x}{1+\sin x}', (1-sin(x))/(1+sin(x))), O(r'\frac{1+\sin x}{1-\sin x}', (1+sin(x))/(1-sin(x))),
   O(r'\frac{1-\cos x}{1+\cos x}', (1-cos(x))/(1+cos(x))), O(r'\frac{1+\cos x}{1-\cos x}', (1+cos(x))/(1-cos(x)))],
  r"$\tan^2\theta=\dfrac{1-\cos2\theta}{1+\cos2\theta}$ ، و $2\theta=\frac{\pi}{2}-x$" "\n"
  r"$\cos\left(\frac{\pi}{2}-x\right)=\sin x$ ، إذن المقدار $\dfrac{1-\sin x}{1+\sin x}$",
  truth=tan(P/4-x/2)**2, tag='تقليص القوة ثم الزاويتان المتتامتان'),
# [gap B12] GAP book: an equation in tan and sec of a double angle: square, tan 2x = 0 on the widened interval, then reject the extraneous
# half; S1 p. 75 unit test 40 (tan 3x + 1 = sec 3x). Site before: squaring only for sin x + cos x (f40q7).
# Options = both families kept x the rejected family chosen x the interval of 2x not widened
Q('f41q7', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $[0,\,2\pi)$ هي:", (r'\tan 2x-1', tan(2*x)-1), (r'\sec 2x', sec(2*x))),
  [O(st(r'\frac{\pi}{2}', r'\frac{3\pi}{2}'), S_(P/2, 3*P/2), 'set'),
   O(st('0', r'\frac{\pi}{2}', r'\pi', r'\frac{3\pi}{2}'), S_(0, P/2, P, 3*P/2), 'set'),
   O(st('0', r'\pi'), S_(0, P), 'set'), O(st(r'\frac{\pi}{2}'), S_(P/2), 'set')],
  r"بتربيع الطرفين: $\tan^22x-2\tan2x+1=\sec^22x=1+\tan^22x \Rightarrow \tan2x=0 \Rightarrow 2x=0,\ \pi,\ 2\pi,\ 3\pi$" "\n"
  r"التحقّق: عند $2x=0$ و $2\pi$ يكون $-1\neq1$ (دخيلان)، وعند $2x=\pi$ و $3\pi$ يكون $-1=-1$ ✔ ، إذن $x=\frac{\pi}{2},\ \frac{3\pi}{2}$",
  truth=lambda: sols(tan(2*x)-1-sec(2*x), 0, 2*pi), tag='معادلة مثلثية بتربيع الطرفين'),
# [gap B14] GAP book: ALL solutions of a multiple-angle equation: write the +- and the period first, then divide the period too; S1 pp. 65-66
# example 3, pp. 70-72 examples 7 and 8. Site before: the general solution for the angle x (f36q7) or cos = 0 in a context (f39q8).
# Options = period divided or not x the minus sign ignored (reference angle)
IndexQ('f41q8', U2[3], 'medium',
  F(r"جميع حلول المعادلة: $«0»=0$ هي (حيث $k$ عدد صحيح):", (r'\sqrt{2}\cos 2x+1', sqrt(2)*cos(2*x)+1)),
  [T(r'$x=\pm\frac{3\pi}{8}+k\pi$', ((3*P/8, -3*P/8), P)), T(r'$x=\pm\frac{3\pi}{8}+2k\pi$', ((3*P/8, -3*P/8), 2*P)),
   T(r'$x=\pm\frac{\pi}{8}+k\pi$', ((P/8, -P/8), P)), T(r'$x=\pm\frac{\pi}{8}+2k\pi$', ((P/8, -P/8), 2*P))],
  r"$\cos2x=-\frac{1}{\sqrt2}$ ، وزاوية الإسناد $\frac{\pi}{4}$ ، وجيب التمام سالب في الربعين الثاني والثالث: $2x=\pm\frac{3\pi}{4}+2k\pi$" "\n"
  r"بالقسمة على $2$ (الزاوية والدورة معًا): $x=\pm\frac{3\pi}{8}+k\pi$",
  truth=lambda vals: only(vals, lambda fam: fam41(fam) == {nsimplify(simplify(s_)) for s_ in sols(sqrt(2)*cos(2*x)+1, 0, 2*pi)}),
  tag='الحل العام للمعادلة المثلثية'),
# ---------------- unit 4
# [gap B24] GAP book: the modulus of a SUM with one unknown part: add first, then a squared binomial with two values, one removed by the sign
# condition; S1 p. 192 unit test 9. Site before: |z - w| with everything known (f36q21). Options = (a + 3)^2 for (a - 3)^2 x the condition ignored
Q('f41q19', U4[1], 'medium',
  r"إذا كان: $z=-3+9i$ ، $w=a+3i$ ، حيث $a$ عدد حقيقي سالب، وكان: $|z+w|=13$ ، فإنّ قيمة $a$ هي:",
  [O('-2', -2), O('-8', -8), O('8', 8), O('2', 2)],
  r"$z+w=(a-3)+12i$ ، إذن $(a-3)^2+144=169 \Rightarrow (a-3)^2=25$" "\n"
  r"$a-3=\pm5 \Rightarrow a=8$ أو $a=-2$ ، و $a<0$ ، إذن $a=-2$",
  truth=lambda: [s_ for s_ in solve((A41_-3)**2+144-169, A41_) if s_ < 0][0], tag='إيجاد ثابت بمعلومية المقياس', lead=NOTE_I(19, 25)),
# [gap B18] GAP book: the cosine of the angle at O between two numbers whose arguments are NOT special: three moduli and the law of cosines;
# S1 p. 193 unit test 15-16. Site before: every angle item subtracts two special arguments. Options = sign of -5 lost x sign of the cosine
Q('f41q20', U4[1], 'medium',
  r"جيب تمام الزاوية $MON$ يساوي:",
  [O(r'\frac{33}{65}', R(33, 65)), O(r'\frac{63}{65}', R(63, 65)), O(r'-\frac{33}{65}', -R(33, 65)), O(r'-\frac{63}{65}', -R(63, 65))],
  r"$OM=|3+4i|=5$ ، $ON=|-5+12i|=13$ ، $MN=|(3+5)+(4-12)i|=\sqrt{64+64}=\sqrt{128}$" "\n"
  r"قانون جيوب التمام: $\cos(MON)=\dfrac{25+169-128}{2\times5\times13}=\dfrac{66}{130}=\dfrac{33}{65}$",
  truth=lambda: (Abs(M41)**2+Abs(N41)**2-Abs(M41-N41)**2)/(2*Abs(M41)*Abs(N41)), tag='الزاوية بين عددين مركبين بقانون جيوب التمام',
  lead=shared(r"إذا مثّلت النقطة $M$ العدد المركّب $z_1=3+4i$ ، ومثّلت النقطة $N$ العدد المركّب $z_2=-5+12i$ في المستوى المركّب، وكانت $O$ نقطة الأصل", 20, 21)),
# [gap B19] GAP book: the area of the triangle of two general complex numbers and the origin; S1 p. 193 unit test 17 (the same pair of questions
# on one stem, as in the book). Site before: only z and its conjugate (f39q19). Options = the half forgotten x sign of -5 lost
Q('f41q21', U4[1], 'medium',
  r"مساحة المثلث $OMN$ بالوحدات المربّعة تساوي:",
  [O('28', 28), O('56', 56), O('8', 8), O('16', 16)],
  r"$\sin(MON)=\sqrt{1-\left(\frac{33}{65}\right)^2}=\frac{56}{65}$" "\n"
  r"المساحة $\frac12\times OM\times ON\times\sin(MON)=\frac12\times5\times13\times\frac{56}{65}=28$",
  truth=lambda: Abs(re(M41)*im(N41)-im(M41)*re(N41))/2, tag='مساحة مثلث رؤوسه أعداد مركبة'),
# [gap ES-4.2-b] GAP ministry: a cubic with NO root given: the integer root is searched among the divisors of the constant, then the non-real
# pair; essays 2023 Q5b, 2024s Q5b, 2026r Q5b. Site before: a root is always handed over (f35q23, f39q24). Options = w times its conjugate
# without the root x the constant 10 not divided by the real root 2
Q('f41q22', U4[2], 'medium',
  F(r"إذا كان $w$ أحد الجذرين غير الحقيقيين للمعادلة: $«0»=0$ ، فإنّ $|w|$ يساوي:", (r'z^{3}-4z^{2}+9z-10', z**3-4*z**2+9*z-10)),
  [O(r'\sqrt{5}', sqrt(5)), O('5', 5), O(r'\sqrt{10}', sqrt(10)), O('10', 10)],
  r"نجرّب قواسم $10$: عند $z=2$: $8-16+18-10=0$ ، إذن $z^3-4z^2+9z-10=(z-2)(z^2-2z+5)$" "\n"
  r"$z^2-2z+5=0 \Rightarrow z=1\pm2i$ ، و $|w|=\sqrt{1+4}=\sqrt5$",
  truth=lambda: [sqrt(expand(r_*conjugate(r_))) for r_ in solve(z**3-4*z**2+9*z-10, z) if not r_.is_real][0],
  tag='معادلة تكعيبية دون جذر معلوم'),
# [gap ES-4.2-c] GAP ministry: the unknown z in a DENOMINATOR: isolate 1/z, then invert; essay 2025s Q5b. Site before: z multiplied by a
# number (f27q24). Options = stopped at 1/z x the conjugate not taken when inverting
Q('f41q23', U4[2], 'medium',
  F(r"إذا كان: $«0»=1$ ، فإنّ العدد المركّب $z$ هو:", (r'\frac{1}{z}+\frac{1}{1+2i}', 1/z+1/(1+2*I))),
  [O(r'1-\frac{1}{2}i', 1-I/2), O(r'1+\frac{1}{2}i', 1+I/2), O(r'\frac{4}{5}+\frac{2}{5}i', R(4, 5)+2*I/5), O(r'\frac{4}{5}-\frac{2}{5}i', R(4, 5)-2*I/5)],
  r"$\dfrac{1}{1+2i}=\dfrac{1-2i}{5}$ ، إذن $\dfrac1z=1-\dfrac{1-2i}{5}=\dfrac{4+2i}{5}$" "\n"
  r"$z=\dfrac{5}{4+2i}\times\dfrac{4-2i}{4-2i}=\dfrac{5(4-2i)}{20}=1-\dfrac12i$",
  truth=lambda: expand(solve(1/z+1/(1+2*I)-1, z)[0], complex=True), tag='معادلة فيها العدد المركب في المقام'),
# [gap B22] GAP book: Arg(z / conjugate of z) = 2 Arg z, so the quotient in standard form gives 2 arctan as one arctan; S1 p. 193 unit test
# 19-20. Site before: the quotient alone, in standard form (f27q22). Options = ratio turned over, ratio doubled for the angle, modulus as denominator
Q('f41q24', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ $\text{Arg}\left(\frac{z}{\bar{z}}\right)$ تساوي:", (r'4+i', Z41_24)),
  [O(r'\tan^{-1}\left(\frac{8}{15}\right)', atan(R(8, 15))), O(r'\tan^{-1}\left(\frac{15}{8}\right)', atan(R(15, 8))),
   O(r'\tan^{-1}\left(\frac{1}{2}\right)', atan(R(1, 2))), O(r'\tan^{-1}\left(\frac{8}{17}\right)', atan(R(8, 17)))],
  r"$\dfrac{z}{\bar z}=\dfrac{4+i}{4-i}\times\dfrac{4+i}{4+i}=\dfrac{16+8i+i^2}{17}=\dfrac{15}{17}+\dfrac{8}{17}i$" "\n"
  r"العدد في الربع الأول، إذن السعة $\tan^{-1}\left(\frac{8/17}{15/17}\right)=\tan^{-1}\left(\frac{8}{15}\right)$",
  truth=lambda: (lambda q_: atan(im(q_)/re(q_)))(expand(Z41_24/conjugate(Z41_24), complex=True)), tag='سعة ناتج قسمة العدد على مرافقه'),
# [gap ES-4.3-a] GAP ministry: the point common to a perpendicular bisector and a RAY, with the side of the ray checked; essay 2025s Q5c.
# Site before: circle and ray (f17q25), bisector and circle (f33q25), two bisectors (f40q25). Options = the midpoint, a point of the ray only, the ray of angle pi/4
IndexQ('f41q25', U4[3], 'hard',
  r"العدد المركّب $z$ الذي يُحقّق المعادلتين: $|z-4|=|z-2i|$ و $\text{Arg}(z-5-i)=\frac{3\pi}{4}$ معًا هو:",
  [O('3+3i', 3+3*I), O('2+i', 2+I), O('4+2i', 4+2*I), O('-1-5i', -1-5*I)],
  r"المنصّف العمودي: $(x-4)^2+y^2=x^2+(y-2)^2 \Rightarrow y=2x-3$" "\n"
  r"الشعاع: $\dfrac{y-1}{x-5}=\tan\frac{3\pi}{4}=-1 \Rightarrow y=6-x\ ,\ x<5$ ؛ وبالمساواة $2x-3=6-x \Rightarrow x=3\ ,\ y=3$",
  truth=lambda vals: only(vals, lambda v_: bisector(4+0j, 2j)(complex(v_)) and abs((arg_of(complex(v_)-(5+1j)) or 0) - 3*math.pi/4) < 1e-9),
  tag='تقاطع محلين هندسيين'),
]
