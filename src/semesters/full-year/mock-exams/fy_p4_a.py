"""Full-year mock paper 4, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F4Q14 = [(0, 4), (4, 0), (6, 2)]                 # f4q14: graph of f; x = 2 lies on the falling piece of slope -1, f(2) = 2
G4Q14 = [(1, 0), (3, 6), (6, 3)]                 # f4q14: graph of g; x = 2 lies on the rising piece of slope 3


def pol4(r_, th_):
    """r(cos th + i sin th) as a number (options of f4q20)."""
    return r_*(cos(th_) + I*sin(th_))


def fig_container4():
    """storage container drawn as a cuboid (oblique view); only the height (x - 4) is labelled (f4q1)."""
    def draw(fig, ax):
        ax.set_aspect('equal'); ax.axis('off')
        W, H, dx, dy = 5.0, 2.0, 1.5, 0.9
        k_ = '#333333'
        ax.fill([0, W, W, 0], [0, 0, H, H], color='#d9e6f5', lw=0)
        ax.fill([0, dx, W + dx, W], [H, H + dy, H + dy, H], color='#eef3fa', lw=0)
        ax.fill([W, W + dx, W + dx, W], [0, dy, H + dy, H], color='#bcd0ea', lw=0)
        ax.plot([0, W, W, 0, 0], [0, 0, H, H, 0], color=k_, lw=1.5)
        ax.plot([0, dx, W + dx, W], [H, H + dy, H + dy, H], color=k_, lw=1.5)
        ax.plot([W, W + dx, W + dx], [0, dy, H + dy], color=k_, lw=1.5)
        ax.plot([0.25, W - 0.25], [H - 0.3, H - 0.3], color='#8aa6c8', lw=0.8)
        ax.annotate('', (-0.35, 0), (-0.35, H), arrowprops=dict(arrowstyle='<->', color=k_, lw=1))
        ax.text(-0.5, H/2, r'$(x-4)\ \mathrm{cm}$', fontsize=10, ha='right', va='center')
        ax.set_xlim(-2.7, W + dx + 0.3); ax.set_ylim(-0.4, H + dy + 0.3)
    return draw


A4 = [
# ---------------- unit 1
# [e1] E (expected; WB u1-l1 #3), template 2026 #18 (figure, units in the stem and the options): V(x) is the volume of a storage container,
# its height (x - 4) given -> the other two dimensions (published: a fish tank with (x - 5), a box with (x - 1)); options = sign of each dimension
Q('f4q1', U1[1], 'medium',
  F(r"يُبيّن الشكل الآتي حاوية تخزين على شكل متوازي مستطيلات، يُمثِّل الاقتران: $V(x)=«0»$ حجمها بالسنتيمتر المكعب. إذا كان ارتفاع الحاوية $(x-4)\ \text{cm}$ ، فإنّ بُعديها الآخرين هما:",
    (r'x^{3}+4x^{2}-17x-60', x**3+4*x**2-17*x-60)),
  [O(r'(x+3)\ \text{cm},\ (x+5)\ \text{cm}', S_(x+3, x+5), 'set'), O(r'(x-3)\ \text{cm},\ (x-5)\ \text{cm}', S_(x-3, x-5), 'set'),
   O(r'(x+3)\ \text{cm},\ (x-5)\ \text{cm}', S_(x+3, x-5), 'set'), O(r'(x-3)\ \text{cm},\ (x+5)\ \text{cm}', S_(x-3, x+5), 'set')],
  r"بالقسمة التركيبية على $(x-4)$: $1,\ 4,\ -17,\ -60 \to 1,\ 8,\ 15,\ 0$" "\n"
  r"$x^2+8x+15=(x+3)(x+5)$",
  truth=lambda: S_(*[g_ for g_, _ in factor_list(cancel((x**3+4*x**2-17*x-60)/(x-4)))[1]]),
  figure=figure('f4q1', fig_container4(), 3.4, 1.9), tag='تطبيق حياتي على نظرية العوامل'),
# [b6] E (expected), template 2026 #3: f(x) = (x + 2)(quadratic) + 7 written in that form -> the remainder on (x - 3), i.e. f(3), a negative value
# (published: (x - 2)(quadratic) + 5 on (x + 1)); options = correct, +7 forgotten (-10), zero sign f(-3) (-15), the remainder on (x + 2) instead (7)
Q('f4q2', U1[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ باقي قسمة $f(x)$ على $(x-3)$ هو:", (r'(x+2)(x^{2}-4x+1)+7', (x+2)*(x**2-4*x+1)+7)),
  [O('-3', -3), O('-10', -10), O('-15', -15), O('7', 7)],
  r"نظرية الباقي: الباقي يساوي $f(3)$" "\n"
  r"$f(3)=(3+2)(9-12+1)+7=5(-2)+7=-3$",
  truth=rem((x+2)*(x**2-4*x+1)+7, 3), tag='الباقي من صورة خوارزمية القسمة'),
# [p1] 2026 #2: (ax + b)/(x + c)^2, which is the decomposition; second use: the numerator written the other way round, (11 - 2x)/(x - 3)^2, so A is
# negative (published numerators ax + b, all A > 0); options = numerators swapped x sign of A (the -2x read as +2x), as m6q2
Q('f4q3', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{11-2x}{(x-3)^{2}}', (11-2*x)/(x-3)**2)),
  [O(r'-\frac{2}{x-3}+\frac{5}{(x-3)^{2}}', -2/(x-3)+5/(x-3)**2), O(r'\frac{5}{x-3}-\frac{2}{(x-3)^{2}}', 5/(x-3)-2/(x-3)**2),
   O(r'\frac{2}{x-3}+\frac{5}{(x-3)^{2}}', 2/(x-3)+5/(x-3)**2), O(r'\frac{5}{x-3}+\frac{2}{(x-3)^{2}}', 5/(x-3)+2/(x-3)**2)],
  r"$11-2x=A(x-3)+B$ ، بالتعويض $x=3$: $B=11-6=5$" "\n"
  r"ومقارنة معاملَي $x$: $A=-2$ ، إذن $\dfrac{11-2x}{(x-3)^2}=-\dfrac{2}{x-3}+\dfrac{5}{(x-3)^2}$",
  truth=(11-2*x)/(x-3)**2, tag='تجزئة: عامل خطي مكرر'),
# ---------------- unit 2
# [i7] E (expected; WB u2-l1 #11), template 2026 #5: exact value of cos 285 deg = cos(240 + 45) by the sum formula (first use: an angle in degrees;
# published: cos 165, sin 345, tan(11 pi/12), paper 1: tan(7 pi/12)); options = the actual results of the three sign slips:
# both signs of 240 deg dropped (cos 105 = (sqrt2 - sqrt6)/4), cos 240 taken positive ((sqrt6 + sqrt2)/4), the minus of cos(A + B) written as plus
Q('f4q4', U2[1], 'easy',
  r"القيمة الدقيقة لـ $\cos285^\circ$ هي:",
  [O(r'\frac{\sqrt{6}-\sqrt{2}}{4}', (sqrt(6)-sqrt(2))/4), O(r'\frac{\sqrt{2}-\sqrt{6}}{4}', (sqrt(2)-sqrt(6))/4),
   O(r'\frac{\sqrt{6}+\sqrt{2}}{4}', (sqrt(6)+sqrt(2))/4), O(r'-\frac{\sqrt{6}+\sqrt{2}}{4}', -(sqrt(6)+sqrt(2))/4)],
  r"$\cos285^\circ=\cos(240^\circ+45^\circ)=\cos240^\circ\cos45^\circ-\sin240^\circ\sin45^\circ$" "\n"
  r"$\left(-\dfrac12\right)\dfrac{\sqrt2}{2}-\left(-\dfrac{\sqrt3}{2}\right)\dfrac{\sqrt2}{2}=\dfrac{\sqrt6-\sqrt2}{4}$",
  truth=cos(285*pi/180), tag='قيم دقيقة بمتطابقات المجموع والفرق'),
# [i15] E (expected), template 2026 #6: which is NOT an identity; here the false one treats an odd function as even (csc(-x) = csc x; the published use
# has a Pythagorean form with sec and csc mixed up); options = the false relation, a true Pythagorean form (csc^2 - cot^2 = 1), a true cofunction
# (sin(pi/2 - x) = cos x), a true odd function (tan(-x) = -tan x)
IndexQ('f4q5', U2[1], 'easy',
  r"أيُّ الآتية **ليست** متطابقة؟",
  [O(r'\csc(-x)=\csc x', csc(-x)-csc(x), 'rel'), O(r'\csc^{2}x-\cot^{2}x=1', csc(x)**2-cot(x)**2-1, 'rel'),
   O(r'\sin\left(\frac{\pi}{2}-x\right)=\cos x', sin(pi/2-x)-cos(x), 'rel'), O(r'\tan(-x)=-\tan x', tan(-x)+tan(x), 'rel')],
  r"$\sin$ اقتران فردي فمقلوبه $\csc$ فردي أيضًا: $\csc(-x)=-\csc x$ ، فالعلاقة $\csc(-x)=\csc x$ ليست متطابقة." "\n"
  r"أما البقية فمتطابقات: $1+\cot^2x=\csc^2x$ ، و $\sin\left(\frac{\pi}{2}-x\right)=\cos x$ ، و $\tan$ اقتران فردي.",
  truth=lambda vals: only(vals, lambda d_: not same(d_, 0)), tag='المتطابقات: الزوايا المنتسبة والزوجية والفردية'),
# [d6] E (expected; WB u2-l2 #3), template 2026 #5: the half-angle fraction with a plus, (1 + cos 10x)/sin 10x -> cot 5x (published: (1 - cos 6x)/sin 6x
# and sin 8x/(1 - cos 8x)); options = angle halved or not x cot/tan (1 + cos 2A taken as 2 sin^2 A)
Q('f4q6', U2[2], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{1+\cos 10x}{\sin 10x}', (1+cos(10*x))/sin(10*x))),
  [O(r'\cot 5x', cot(5*x)), O(r'\tan 5x', tan(5*x)), O(r'\cot 10x', cot(10*x)), O(r'\tan 10x', tan(10*x))],
  r"$1+\cos10x=2\cos^25x$ ، و $\sin10x=2\sin5x\cos5x$" "\n"
  r"$\dfrac{2\cos^25x}{2\sin5x\cos5x}=\dfrac{\cos5x}{\sin5x}=\cot5x$",
  truth=(1+cos(10*x))/sin(10*x), tag='تقليص القوة ونصف الزاوية'),
# [e1] 2026 #7: quadratic in sin x (second use), (2 sin x + 3)(sin x - 1) = 0, the root sin x = -3/2 rejected, single answer pi/2 (published monic
# factors (sin x + 4)(sin x - 1), (sin x - 3)(sin x + 1), (sin x - 2)(sin x + 1); leading coefficient 2 as m1q9); options = the four quadrantal angles
# (sign slip in the factors -> 3 pi/2, sin read as cos -> 0 and pi)
Q('f4q7', U2[3], 'easy',
  F(r"حلّ المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هو:", (r'2\sin^{2}x+\sin x-3', 2*sin(x)**2+sin(x)-3)),
  [O(st(r'\frac{\pi}{2}'), S_(P/2), 'set'), O(st(r'\frac{3\pi}{2}'), S_(3*P/2), 'set'), O(st('0'), S_(0), 'set'), O(st(r'\pi'), S_(P), 'set')],
  r"$(2\sin x+3)(\sin x-1)=0$" "\n"
  r"$\sin x=-\frac32$ مرفوض (أصغر من $-1$) ، أو $\sin x=1 \Rightarrow x=\frac{\pi}{2}$",
  truth=lambda: sols(2*sin(x)**2+sin(x)-3, 0, 2*pi), tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
# [e20] E (expected), template 2026 #8: multiple angle, cos 2x = -1/2 in [0, pi) (published: tan 2x = -1; paper 1: sqrt3 sin 2x + cos 2x = 0);
# options = halved or not x sign of cos 2x, as the published use
Q('f4q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-\frac{1}{2}$ في الفترة $[0,\,\pi)$ هي:", (r'\cos 2x', cos(2*x))),
  [O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set'), O(st(r'\frac{2\pi}{3}', r'\frac{4\pi}{3}'), S_(2*P/3, 4*P/3), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 5*P/3), 'set')],
  r"$0\le x<\pi \Rightarrow 0\le2x<2\pi$ ، و $\cos2x=-\frac12 \Rightarrow 2x=\frac{2\pi}{3},\ \frac{4\pi}{3}$" "\n"
  r"$x=\frac{\pi}{3},\ \frac{2\pi}{3}$",
  truth=lambda: sols(cos(2*x)+R(1, 2), 0, pi), tag='معادلة بزاوية مضاعفة في فترة'),
# ---------------- unit 3
# [6o] 2026 #9: f(x) x f'(x) collapses to a double angle (second use: the sin x - cos x combination; the family is one function up to a factor, so the
# factor is new: sqrt2, published 1 and 3, the square of the factor 2 instead of 1 or 9); options = sign x sin/cos, as the model
Q('f4q9', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f(x)\times f'(x)$ هو:", (r'\sqrt{2}\sin x-\sqrt{2}\cos x', sqrt(2)*sin(x)-sqrt(2)*cos(x))),
  [O(r'-2\cos 2x', -2*cos(2*x)), O(r'2\cos 2x', 2*cos(2*x)), O(r'-2\sin 2x', -2*sin(2*x)), O(r'2\sin 2x', 2*sin(2*x))],
  r"$f'(x)=\sqrt2\cos x+\sqrt2\sin x$" "\n"
  r"$f(x)f'(x)=2(\sin x-\cos x)(\sin x+\cos x)=2(\sin^2x-\cos^2x)=-2\cos2x$",
  truth=(sqrt(2)*sin(x)-sqrt(2)*cos(x))*diff(sqrt(2)*sin(x)-sqrt(2)*cos(x), x), tag='مشتقات الاقترانات المثلثية'),
# [6e] 2024s #10: b^(kx) with the value f'(a) given -> a; here 2^(4x) with f'(a) = 64 ln 2 (published: 5^(-2x), 3^(2x - 1)); options = 2 x 2 grid of
# the chain factor 4 dropped (2^(4a) = 64 -> 3/2) x the exponent 4a taken as a (4; both -> 6)
Q('f4q10', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(a)=64\ln 2$ ، فإنّ قيمة الثابت $a$ هي:", (r'2^{4x}', 2**(4*x))),
  [O('1', 1), O(r'\frac{3}{2}', R(3, 2)), O('4', 4), O('6', 6)],
  r"$f'(x)=4\cdot2^{4x}\ln2$ ، إذن $4\cdot2^{4a}\ln2=64\ln2 \Rightarrow 2^{4a}=16=2^4$" "\n"
  r"$4a=4 \Rightarrow a=1$",
  truth=lambda: [s_ for s_ in solve(diff(2**(4*x), x).subs(x, a)-64*log(2), a) if s_.is_real][0], tag='نقطة بمعلومية قيمة المشتقة'),
# [7h] 2026 #11: f'' + k f' (first use) for a sum of two exponentials, one term cancels: e^(3x) + e^(-2x) with f'' + 2f' (published: e^(3x) + e^(-3x)
# with f'' - 3f', e^x + e^(-3x) with f'' + 3f', e^(2x) + e^(-x) with f'' - 4f); options = sign x surviving exponential, as the model
Q('f4q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''(x)+2f'(x)$ هي:", (r'e^{3x}+e^{-2x}', exp(3*x)+exp(-2*x))),
  [O(r'15e^{3x}', 15*exp(3*x)), O(r'-15e^{3x}', -15*exp(3*x)), O(r'15e^{-2x}', 15*exp(-2*x)), O(r'-15e^{-2x}', -15*exp(-2*x))],
  r"$f'(x)=3e^{3x}-2e^{-2x}$ ، $f''(x)=9e^{3x}+4e^{-2x}$" "\n"
  r"$f''+2f'=9e^{3x}+4e^{-2x}+6e^{3x}-4e^{-2x}=15e^{3x}$",
  truth=diff(exp(3*x)+exp(-2*x), x, 2)+2*diff(exp(3*x)+exp(-2*x), x), tag='المشتقات العليا وتراكيبها'),
# [l2a] E (expected; WB u3-l2 #19), template 2026 #12 (rate of a rational model, units in the options): v(t) = 45/(3t + 2) of a motorcycle, acceleration
# at t = 1 (published: a cart, 20/(2t + 3)); options = list of the three likely mistakes (sign of (1/u)', chain factor 3 dropped, denominator not squared)
Q('f4q12', U3[2], 'easy',
  F(r"يُمثّل الاقتران: $v(t)=«0»\ ,\ t\ge 0$ سرعة دراجة نارية (بالمتر لكل ثانية) تتحرّك في مسار مستقيم، حيث $t$ الزمن بالثواني. تسارع الدراجة عندما $t=1$ هو:",
    (r'\frac{45}{3t+2}', 45/(3*t+2))),
  [O(r'-\frac{27}{5}', -R(27, 5), units='m/s^2'), O(r'\frac{27}{5}', R(27, 5), units='m/s^2'), O(r'-\frac{9}{5}', -R(9, 5), units='m/s^2'),
   O('-27', -27, units='m/s^2')],
  r"$a(t)=v'(t)=-\dfrac{45\times3}{(3t+2)^2}=-\dfrac{135}{(3t+2)^2}$" "\n"
  r"$a(1)=-\dfrac{135}{25}=-\dfrac{27}{5}\ \text{m/s}^2$",
  truth=diff(45/(3*t+2), t).subs(t, 1), tag='الحركة: السرعة والتسارع'),
# [8f4] 2025s #11: f'(a) of (log_2(x - 3))^3 at x = 7 where the log is 2 (published: (log_2(x + 1))^4 at 3, (log_3(x + 1))^2 at 8); options = list c/ln 2
# as the model (the power not lowered: 6/ln 2; the factor 1/(x - 3) dropped: 12/ln 2; the square of the log dropped: 3/(4 ln 2))
Q('f4q13', U3[3], 'medium',
  r"إذا كان: $f(x)=(\log_{2}(x-3))^{3}$ ، فإنّ $f'(7)$ هي:",
  [O(r'\frac{3}{\ln 2}', 3/log(2)), O(r'\frac{6}{\ln 2}', 6/log(2)), O(r'\frac{12}{\ln 2}', 12/log(2)), O(r'\frac{3}{4\ln 2}', 3/(4*log(2)))],
  r"$f'(x)=3(\log_2(x-3))^2\cdot\dfrac{1}{(x-3)\ln2}$" "\n"
  r"$\log_24=2$ ، إذن $f'(7)=3(2)^2\cdot\dfrac{1}{4\ln2}=\dfrac{3}{\ln2}$",
  truth=diff((log(x-3)/log(2))**3, x).subs(x, 7), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8k1] 2026 #14: two piecewise-linear graphs (figure), h = f^2 - g (first use), h'(2) with f(2) = 2, f'(2) = -1, g'(2) = 3 (published: f^2 - g at 1,
# f^2 - 2g at 4, g^2 + 2f at 3); options = sign of f'(2) x sign of g'(2) (-7, -1, 1, 7), as u3e10q8
Q('f4q14', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f^{2}(x)-g(x)$ ، فإنّ $h'(2)$ هي:",
  [O('-7', -7), O('-1', -1), O('1', 1), O('7', 7)],
  r"من الشكل: $f(2)=2$ ، $f'(2)=-1$ ، $g'(2)=3$" "\n"
  r"$h'(2)=2f(2)f'(2)-g'(2)=2(2)(-1)-3=-7$",
  truth=lambda: (lambda fv, fs, gv, gs: 2*fv(2)*fs(2)-gs(2))(*pw(F4Q14), *pw(G4Q14)),
  figure=figure('f4q14', draw_two(F4Q14, G4Q14, 6, 6, (0.15, 4.3), (3.25, 6.2)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [8e] 2024s #8: ln of a squared trig ratio at a special angle; here ln(cot^2 x) at pi/4 (model sec^2; published cos^2 and csc^2, which are the
# mirrors of sec^2 and sin^2); options = sign of (cot x)' x the factor 2 of the square kept or lost (-4, 4, -2, 2)
Q('f4q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، $0<x<\frac{\pi}{2}$ ، فإنّ $f'\left(\frac{\pi}{4}\right)$ هي:", (r'\ln(\cot^{2}x)', log(cot(x)**2))),
  [O('-4', -4), O('4', 4), O('-2', -2), O('2', 2)],
  r"$f'(x)=\dfrac{2\cot x\cdot(-\csc^2x)}{\cot^2x}=-\dfrac{2\csc^2x}{\cot x}$" "\n"
  r"$\csc^2\frac{\pi}{4}=2$ ، $\cot\frac{\pi}{4}=1$ ، إذن $f'\left(\frac{\pi}{4}\right)=-\dfrac{2(2)}{1}=-4$",
  truth=diff(log(cot(x)**2), x).subs(x, pi/4), tag='قاعدة السلسلة مع اللوغاريتم'),
# [9a1] 2026 #16: another arrangement of a^x ln y = ... (second use): 3^x ln y = y - x, y = 1 gives x = 1 at once (published right sides: x/y - 1,
# xy - 1, x - y^2, x/y - y + 1); options = unit fractions (the sign of (-x)' lost: 1/2; the y' on the right dropped: -1/3; y' moved without its sign: -1/4)
Q('f4q16', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عندما $y=1$ هو:", (r'3^{x}\ln y', 3**x*log(y)), (r'y-x', y-x)),
  [O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{3}', -R(1, 3)), O(r'-\frac{1}{4}', -R(1, 4))],
  r"$y=1 \Rightarrow 3^x\ln1=1-x \Rightarrow 0=1-x \Rightarrow x=1$" "\n"
  r"$3^x\ln3\cdot\ln y+3^x\cdot\dfrac{y'}{y}=y'-1$ ، وعند $(1,\,1)$: $3y'=y'-1 \Rightarrow y'=-\frac12$",
  truth=imp(3**x*log(y)-(y-x), (1, 1)), tag='الاشتقاق الضمني عند نقطة'),
# [l4d] E (expected; WB u3-l4 #8: x e^y + y ln x = 2 at (1, ln 2)), template 2026 #16: slope of the tangent to y e^x - x ln y = 3 at (0, 3), where x = 0
# kills one term as x = 1 does in the book (published: x e^y + y ln x = e at (1, 1)); options = list (sign; the term y e^x of the product rule dropped:
# ln 3; the term ln y of the product rule dropped: -3), as the published use
Q('f4q17', U3[4], 'medium',
  F(r"ميل المماس لمنحنى العلاقة: $«0»=3$ عند النقطة $(0,\,3)$ هو:", (r'ye^{x}-x\ln y', y*exp(x)-x*log(y))),
  [O(r'\ln 3-3', log(3)-3), O(r'3-\ln 3', 3-log(3)), O(r'\ln 3', log(3)), O('-3', -3)],
  r"$y'e^x+ye^x-\ln y-x\cdot\dfrac{y'}{y}=0$" "\n"
  r"عند $(0,\,3)$: $y'+3-\ln3-0=0 \Rightarrow y'=\ln3-3$",
  truth=imp(y*exp(x)-x*log(y)-3, (0, 3)), tag='مماس منحنى علاقة ضمنية'),
# [10j] 2023 written Q3c: gravel from a conveyor belt forms a cone whose base diameter is always four times its height (r = 2h), dV/dt given -> dh/dt
# at a height, V formula given (published: sand from a truck, h = 2r); options = list of values (the diameter taken as the radius, r = 4h: 1/(4 pi);
# r treated as a constant: 3/pi; the 2 of r = 2h not squared: 2/pi)
Q('f4q18', U3[5], 'medium',
  r"يسقط حصى من سير ناقل بمعدّل $16\ \text{m}^3\text{/min}$ ، فيتجمّع على شكل مخروط دائري قائم، طول قُطر قاعدته يساوي أربعة أمثال ارتفاعه دائمًا. إذا كان حجم المخروط: $V=\frac{1}{3}\pi r^{2}h$ ، فإنّ معدّل تغيّر ارتفاع المخروط عندما يكون ارتفاعه $2\ \text{m}$ هو:",
  [O(r'\frac{1}{\pi}', 1/pi, units='m/min'), O(r'\frac{1}{4\pi}', 1/(4*pi), units='m/min'), O(r'\frac{3}{\pi}', 3/pi, units='m/min'),
   O(r'\frac{2}{\pi}', 2/pi, units='m/min')],
  r"$2r=4h \Rightarrow r=2h$ ، إذن $V=\frac13\pi(2h)^2h=\frac43\pi h^3$" "\n"
  r"$\dfrac{dV}{dt}=4\pi h^2\dfrac{dh}{dt} \Rightarrow 16=4\pi(2)^2\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=\dfrac{1}{\pi}\ \text{m/min}$",
  truth=lambda: 16/diff(pi*(2*X)**2*X/3, X).subs(X, 2), tag='معدلات مرتبطة: مخروط'),
# ---------------- unit 4
# [11b] 2023 #19: equality of two complex numbers with x, y on both sides (first use: one unknown at once): the real parts give x = 4 at once, then the
# imaginary parts give y (published: a 2 x 2 system; x from x^2 - 2 = 7); options = list (x moved without its sign: 2; y moved without its sign: -2;
# x given instead of y: 4)
Q('f4q19', U4[1], 'medium',
  r"إذا كان: $(3x-1)+(2y+x)\,i=11+(y-2)\,i$ ، حيث $x$ و $y$ عددان حقيقيان، فإنّ قيمة $y$ هي:",
  [O('-6', -6), O('2', 2), O('-2', -2), O('4', 4)],
  r"الجزآن الحقيقيان: $3x-1=11 \Rightarrow x=4$" "\n"
  r"الجزآن التخيليان: $2y+x=y-2 \Rightarrow y=-2-x=-6$",
  truth=lambda: solve([3*x-1-11, 2*y+x-(y-2)], [x, y])[y], tag='تساوي عددين مركبين', lead=NOTE_I(19, 25)),
# [11i] 2025 #18: trig form of a point drawn as a vector (figure); here (-3, 3 sqrt3) in the 2nd quadrant with reference angle pi/3 (model (a sqrt3, -a),
# published quadrants IV and III with pi/6); options = sign of the argument (II vs III) x reference angle pi/3 vs pi/6 (Re and Im swapped)
Q('f4q20', U4[1], 'medium',
  r"الصورة المثلثية للعدد المركّب $w$ المُمثَّل في المستوى المركّب الآتي هي:",
  [O(trig('6', r'\frac{2\pi}{3}'), pol4(6, 2*P/3)), O(trig('6', r'-\frac{2\pi}{3}'), pol4(6, -2*P/3)),
   O(trig('6', r'\frac{5\pi}{6}'), pol4(6, 5*P/6)), O(trig('6', r'-\frac{5\pi}{6}'), pol4(6, -5*P/6))],
  r"$w=-3+3\sqrt3\,i$ ، $|w|=\sqrt{9+27}=6$ ، وهو في الربع الثاني" "\n"
  r"زاوية الإسناد: $\tan\theta=\dfrac{3\sqrt3}{3}=\sqrt3 \Rightarrow \theta=\frac{\pi}{3}$ ، و $\text{Arg}(w)=\pi-\frac{\pi}{3}=\frac{2\pi}{3}$",
  truth=-3+3*sqrt(3)*I, figure=figure('f4q20', fig_point(-2, 2*math.sqrt(3), r'$-3$', r'$3\sqrt{3}$', 'w', 5), 3.0, 3.0),
  tag='الصورة المثلثية من الشكل'),
# [11p] 2026r #20: the real a from Arg(a + bi) = special angle; here a + 6i with Arg = 2 pi/3 (published: a + 3i at pi/6, a + sqrt3 i at pi/3; the
# formula a = b / tan(theta) gives the sign by itself); options = list as the model (the quadrant ignored: 2 sqrt3; tan inverted: -6 sqrt3; |z| from sin: -4 sqrt3)
Q('f4q21', U4[1], 'easy',
  r"إذا كان: $z=a+6i$ ، وكان: $\text{Arg}(z)=\frac{2\pi}{3}$ ، فإنّ قيمة الثابت $a$ هي:",
  [O(r'-2\sqrt{3}', -2*sqrt(3)), O(r'2\sqrt{3}', 2*sqrt(3)), O(r'-6\sqrt{3}', -6*sqrt(3)), O(r'-4\sqrt{3}', -4*sqrt(3))],
  r"$\tan\frac{2\pi}{3}=\dfrac{6}{a} \Rightarrow -\sqrt3=\dfrac{6}{a}$" "\n"
  r"$a=-\dfrac{6}{\sqrt3}=-2\sqrt3$ (سالب لأنّ الزاوية في الربع الثاني)",
  truth=lambda: [s_ for s_ in solve(6/X-tan(2*pi/3), X) if simplify(arg(s_+6*I)-2*pi/3) == 0][0], tag='السعة الرئيسة'),
# [12F] 2024 #21 (form 4 of the ten pairs: z^2 - w^2 ; iz + conj(w)): first item of the shared stem; the easier operation iz + conj(w) is put first
# so the labels (easy, medium) follow the work; options = real part (i^2 = -1 vs +1) x imaginary part (w used instead of its conjugate)
Q('f4q22', U4[2], 'easy',
  r"ناتج $iz+\overline{w}$ هو:",
  [O('-2+6i', -2+6*I), O('4+6i', 4+6*I), O('-2-2i', -2-2*I), O('4-2i', 4-2*I)],
  r"$iz=i(2+3i)=2i+3i^2=-3+2i$ ، و $\overline{w}=1+4i$" "\n"
  r"$iz+\overline{w}=(-3+1)+(2+4)i=-2+6i$",
  truth=expand(I*(2+3*I)+conjugate(1-4*I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=2+3i$ ، $w=1-4i$", 22, 23)),
# [12F] 2024 #21 (form 4): second item of the shared stem, z^2 - w^2; options = real part (i^2 = -1 vs +1 in both squares) x imaginary part (the minus
# distributed on -8i or not), as the model
Q('f4q23', U4[2], 'medium',
  r"ناتج $z^{2}-w^{2}$ هو:",
  [O('10+20i', 10+20*I), O('-4+20i', -4+20*I), O('10+4i', 10+4*I), O('-4+4i', -4+4*I)],
  r"$z^2=4+12i+9i^2=-5+12i$ ، $w^2=1-8i+16i^2=-15-8i$" "\n"
  r"$z^2-w^2=(-5+15)+(12+8)i=10+20i$",
  truth=expand((2+3*I)**2-(1-4*I)**2), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12a2] 2024 #22: (a - ki)/(1 + mi) = b + ni with real a, b -> a (cross-multiply, equate the parts); options = list of actual mistakes
# (i^2 = +1: -5; b given instead of a: -1; -2 moved without its sign in the imaginary equation, b = -3: 1)
Q('f4q24', U4[2], 'medium',
  r"إذا كان: $\dfrac{a-4i}{1+2i}=b-2i$ ، حيث $a$ و $b$ ثابتان حقيقيان، فإنّ قيمة الثابت $a$ هي:",
  [O('3', 3), O('-5', -5), O('-1', -1), O('1', 1)],
  r"$a-4i=(b-2i)(1+2i)=b+2bi-2i-4i^2=(b+4)+(2b-2)i$" "\n"
  r"التخيلي: $2b-2=-4 \Rightarrow b=-1$ ، والحقيقي: $a=b+4=3$",
  truth=lambda: (lambda e_: solve([e_.subs(I, 0), e_.coeff(I)], [a, b])[a])(expand(a-4*I-(b-2*I)*(1+2*I))), tag='تساوي عددين مركبين'),
# [13a] 2023 #24: greatest Arg on |z - c| = r with |c| = 2r; here the centre (-3, 3 sqrt3) in the 2nd quadrant with r = 3 (published centres (-sqrt3, 1),
# (2, 2 sqrt3), (sqrt3, 1)); options = multiples of pi/6 (Arg of the centre, the least value, the half-angle pi/3 taken from cos)
Q('f4q25', U4[3], 'hard',
  r"ما القيمة العظمى لسعة الأعداد المركّبة $z$ التي تحقّق المعادلة: $|z+3-3i\sqrt{3}|=3$ ؟ (حيث $-\pi<\text{Arg}(z)\le\pi$)",
  [O(r'\frac{5\pi}{6}', 5*P/6), O(r'\frac{2\pi}{3}', 2*P/3), O(r'\frac{\pi}{2}', P/2), O(r'\pi', P)],
  r"دائرة مركزها $(-3,\,3\sqrt3)$ ونصف قطرها $3$ ، وبُعد المركز عن الأصل $6$ وسعته $\frac{2\pi}{3}$" "\n"
  r"المماس من الأصل يصنع مع الخط الواصل إلى المركز زاوية $\alpha$: $\sin\alpha=\frac36=\frac12 \Rightarrow \alpha=\frac{\pi}{6}$ ، فالعظمى $\frac{2\pi}{3}+\frac{\pi}{6}=\frac{5\pi}{6}$",
  truth=atan2(3*sqrt(3), -3)+asin(R(3, 6)), tag='القيمة العظمى للسعة على محل هندسي'),
]
