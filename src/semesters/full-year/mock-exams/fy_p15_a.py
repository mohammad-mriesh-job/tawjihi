"""Full-year mock paper 15, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
S15_10 = 4*cos(pi*(t - 1)/4)                     # f15q10: s(t) on [0, 7]; maximum (1, 4), minimum (5, -4), s = 0 at t = 3 and t = 7
AL15_20 = arg(-1 + 4*I)                          # f15q20: alpha = Arg(-1 + 4i), a number of the 2nd quadrant


def _same15(expr_a, expr_b):
    """expr_a = expr_b at points of (0, pi/2), where every ratio is positive (f15q4: the parser reads ln|u| as ln u)."""
    return all(abs(N((expr_a - expr_b).subs(x, R(j_, 9)))) < 1e-12 for j_ in range(1, 14))


def fig_st15():
    """graph of s(t) on a grid (2024s #15 style, f15q10): a smooth curve on [0, 7] with a maximum at t = 1 and a minimum at
    t = 5; it crosses the t-axis at t = 3 and t = 7."""
    s_num = lambdify(t, S15_10, 'numpy')

    def draw(fig, ax):
        axes_style(ax, (-0.5, 7.7), (-4.8, 5.1), xlabel='t', ylabel='s(t)', grid=True)
        ax.set_xticks(range(1, 8)); ax.set_yticks([-4, -3, -2, -1, 1, 2, 3, 4]); ax.tick_params(labelsize=8)
        ts = np.linspace(0, 7, 300)
        ax.plot(ts, s_num(ts), color='#1f5fbf', lw=2)
    return draw


A15 = [
# ---------------- unit 1
# [a4] E (expected; WB u1-l1 #9), template 2026 #1: one root given -> the number of real solutions, the quotient has a negative discriminant
# (the first form; published: x = 2 with the quotient x^2 + x + 3, x = 3 with a repeated root); here a negative given root and the equation = 0,
# quotient x^2 - x + 3; options 0, 1, 2, 3 (a cubic taken to have three, the negative discriminant read as a repeated root, the given root forgotten)
Q('f15q1', U1[1], 'medium',
  F(r"إذا كان $x=-2$ حلًّا للمعادلة: $«0»=0$ ، فإنّ عدد الحلول الحقيقية لهذه المعادلة هو:", (r'x^{3}+x^{2}+x+6', x**3+x**2+x+6)),
  [O('1', 1), O('3', 3), O('2', 2), O('0', 0)],
  r"بالقسمة التركيبية على $(x+2)$: $1,\ 1,\ 1,\ 6 \to 1,\ -1,\ 3,\ 0$ ، فالناتج $x^2-x+3$" "\n"
  r"مميّزه $1-12=-11<0$ ، فلا حلول حقيقية أخرى، وللمعادلة حلّ حقيقي واحد هو $x=-2$",
  truth=lambda: len(set(real_roots(Poly(x**3+x**2+x+6, x)))), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [d4] E (expected), template 2026 #3: divisible by x^2 - 3x - 4 = (x - 4)(x + 1) with ONE unknown, here the constant term (published: the
# coefficient of x with x^2 - 2x - 3; m4q2: x^3 + kx + 6 by x^2 + x - 6), so either zero gives k at once (-1 is the easiest);
# options = sign slip when solving 16 + k = 0 x the wrong factorisation (x + 4)(x - 1), whose zero 1 gives k = 14
Q('f15q2', U1[1], 'medium',
  F(r"إذا كان الاقتران: $f(x)=«0»$ يقبل القسمة على $(«1»)$ ، فإنّ قيمة الثابت $k$ هي:", (r'x^{3}+x^{2}-16x+k', x**3+x**2-16*x+k), (r'x^{2}-3x-4', x**2-3*x-4)),
  [O('-16', -16), O('16', 16), O('14', 14), O('-14', -14)],
  r"$x^2-3x-4=(x-4)(x+1)$ ، فالعدد $-1$ صفر للاقتران: $f(-1)=-1+1+16+k=0$" "\n"
  r"$16+k=0 \Rightarrow k=-16$ (ويتحقّق: $f(4)=64+16-64-16=0$)",
  truth=lambda: solve([rem(x**3+x**2-16*x+k, -1), rem(x**3+x**2-16*x+k, 4)], k)[k], tag='قابلية القسمة على مقدار تربيعي'),
# [p9] E (expected; WB u1-l2 #8), template 2026 #2: x^2(x - 3) type, A/x + B/x^2 + C/(x - 3) -> A (published: B with x^2(x + 2), A with x^2(x + 3));
# here the factor x - 3 with a minus; options = sign (-3A = -6 divided as if +3) x not dividing by -3 (A = -6, also C = 9 not divided by 9)
Q('f15q3', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x}+\dfrac{B}{x^{2}}+\dfrac{C}{x-3}$ ، فإنّ قيمة الثابت $A$ هي:", (r'\frac{3x^{2}-7x+3}{x^{3}-3x^{2}}', (3*x**2-7*x+3)/(x**3-3*x**2))),
  [O('2', 2), O('-2', -2), O('-6', -6), O('6', 6)],
  r"$x^3-3x^2=x^2(x-3)$ ، و $3x^2-7x+3=Ax(x-3)+B(x-3)+Cx^2$ ، عند $x=0$: $3=-3B \Rightarrow B=-1$" "\n"
  r"معامل $x$: $-7=-3A+B=-3A-1 \Rightarrow -3A=-6 \Rightarrow A=2$",
  truth=lambda: solve(Poly(3*x**2-7*x+3-a*x*(x-3)-b*(x-3)-c*x**2, x).all_coeffs(), [a, b, c])[a], tag='تجزئة: عامل خطي مكرر'),
# ---------------- unit 2
# [i13] E (expected; WB u2-l1 #8), template 2026 #6: ln|1 + cos x| + ln|1 - cos x| -> 2 ln|sin x| (the book's cos form; published: the sin form
# with the answer 2 ln|cos x|, options factor 2 x cos/sin); options = power law (2 ln|u| vs (ln|u|)^2, ln of a square read as a squared ln)
# x 1 - cos^2 = sin^2 vs cos^2
IndexQ('f15q4', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\ln|1+\cos x|+\ln|1-\cos x|', log(1+cos(x))+log(1-cos(x)))),
  [O(r'2\ln|\sin x|', 2*log(sin(x))), O(r'\left(\ln|\sin x|\right)^{2}', log(sin(x))**2), O(r'2\ln|\cos x|', 2*log(cos(x))),
   O(r'\left(\ln|\cos x|\right)^{2}', log(cos(x))**2)],
  r"مجموع لوغاريتمين: $\ln\left|(1+\cos x)(1-\cos x)\right|=\ln\left|1-\cos^2x\right|=\ln\left|\sin^2x\right|$" "\n"
  r"قانون القوة: $\ln\left|\sin^2x\right|=2\ln|\sin x|$",
  truth=lambda vals: only(vals, lambda v_: _same15(log(1+cos(x))+log(1-cos(x)), v_)), tag='المتطابقات الأساسية'),
# [i1] 2026 #5 (use 2 of the new set: sin(x - angle) with a cos x term, the cos x terms cancel): 2 sin(x - 5pi/6) + cos x -> -sqrt3 sin x
# (angle 5pi/6 new; published: sin(x +- pi/6), sin(x + pi/3), sin(x + 2pi/3) - (sqrt3/2) cos x, 2 sin(pi/6 - x), cos(x +- pi/3), 2cos(x + 2pi/3));
# the factor 2 keeps the option set new; options = sign of cos(5pi/6) (2nd quadrant) x its value (cos and sin of 5pi/6 swapped: -1 vs -sqrt3)
Q('f15q5', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'2\sin\left(x-\frac{5\pi}{6}\right)+\cos x', 2*sin(x-5*P/6)+cos(x))),
  [O(r'-\sqrt{3}\sin x', -sqrt(3)*sin(x)), O(r'\sqrt{3}\sin x', sqrt(3)*sin(x)), O(r'-\sin x', -sin(x)), O(r'\sin x', sin(x))],
  r"$2\sin\left(x-\frac{5\pi}{6}\right)=2\left(\sin x\cos\frac{5\pi}{6}-\cos x\sin\frac{5\pi}{6}\right)=-\sqrt3\sin x-\cos x$" "\n"
  r"$-\sqrt3\sin x-\cos x+\cos x=-\sqrt3\sin x$",
  truth=2*sin(x-5*P/6)+cos(x), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [n27-6] NEW idea (not in papers 1-10; first form f27q6): sin x +- cos x from a given sin 2x and an interval, squaring backwards; source: as
# f27q6 (book u2-l2, the double angle with the Pythagorean identity); template 2026 #4 (a ratio and an interval -> another value, the sign from
# the interval): here the DIFFERENCE, (sin x - cos x)^2 = 1 - sin 2x, from a positive sin 2x = 24/25 with 0 < x < pi/4, where cos x > sin x, so
# sin x - cos x = -1/5 (f27q6: the sum from sin 2x = -8/9 in (3pi/4, pi); the d14 items go the other way, sin x - cos x = 1/2, 2/3, 2/5 -> sin 2x);
# options = sign (cos x > sin x below pi/4) x 1 - sin 2x or 1 + sin 2x under the root (the square of the sum: 7/5)
Q('f15q6', U2[2], 'medium',
  r"إذا كان: $\sin2x=\frac{24}{25}$ ، حيث $0<x<\frac{\pi}{4}$ ، فإنّ قيمة $\sin x-\cos x$ هي:",
  [O(r'-\frac{1}{5}', -R(1, 5)), O(r'\frac{1}{5}', R(1, 5)), O(r'-\frac{7}{5}', -R(7, 5)), O(r'\frac{7}{5}', R(7, 5))],
  r"$(\sin x-\cos x)^2=\sin^2x+\cos^2x-2\sin x\cos x=1-\sin2x=1-\frac{24}{25}=\frac{1}{25}$" "\n"
  r"في الفترة $\left(0,\,\frac{\pi}{4}\right)$: $\cos x>\sin x$ ، فالفرق سالب: $\sin x-\cos x=-\frac15$",
  truth=lambda: (lambda x0: sin(x0)-cos(x0))(asin(R(24, 25))/2), tag='ضعف الزاوية بالتربيع'),
# [e12] E (expected; WB u2-l3 #12: sin(x + pi/4) + sin(x - pi/4) = 1), template 2026 #5: here the cos form cos(x + pi/4) + cos(x - pi/4) = -1
# -> sqrt2 cos x = -1 (published: the sin form with pi/6 and sqrt3/2); options = surviving function (cos vs sin) x quadrants of a negative vs a positive value
Q('f15q7', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-1$ في الفترة $[0,\,2\pi)$ هي:", (r'\cos\left(x+\frac{\pi}{4}\right)+\cos\left(x-\frac{\pi}{4}\right)', cos(x+P/4)+cos(x-P/4))),
  [O(st(r'\frac{3\pi}{4}', r'\frac{5\pi}{4}'), S_(3*P/4, 5*P/4), 'set'), O(st(r'\frac{5\pi}{4}', r'\frac{7\pi}{4}'), S_(5*P/4, 7*P/4), 'set'),
   O(st(r'\frac{\pi}{4}', r'\frac{7\pi}{4}'), S_(P/4, 7*P/4), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{3\pi}{4}'), S_(P/4, 3*P/4), 'set')],
  r"$\cos\left(x+\frac{\pi}{4}\right)+\cos\left(x-\frac{\pi}{4}\right)=2\cos x\cos\frac{\pi}{4}=\sqrt2\cos x$" "\n"
  r"$\sqrt2\cos x=-1 \Rightarrow \cos x=-\frac{1}{\sqrt2}$ ، في الربعين الثاني والثالث: $x=\frac{3\pi}{4},\ \frac{5\pi}{4}$",
  truth=lambda: sols(cos(x+pi/4)+cos(x-pi/4)+1, 0, 2*pi), tag='معادلة بزاوية مزاحة في فترة'),
# [e8] E (expected; WB u2-l3 #8: 4 sec^2 x - 9 sec x + 2 = 0), template 2026 #7: a quadratic in a reciprocal function, one root rejected
# (|csc x| >= 1); here csc: 3 csc^2 x + 2 = -7 csc x -> csc x = -1/3 rejected, csc x = -2 (published: sec x = 2 and sec x = -2);
# options = sign of the accepted root (csc x = 2) x reference angle pi/6 vs pi/3 (the value 1/2 read as cos pi/3)
Q('f15q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $[0,\,2\pi)$ هي:", (r'3\csc^{2}x+2', 3*csc(x)**2+2), (r'-7\csc x', -7*csc(x))),
  [O(st(r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(7*P/6, 11*P/6), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'),
   O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set')],
  r"$3\csc^2x+7\csc x+2=0 \Rightarrow (3\csc x+1)(\csc x+2)=0$" "\n"
  r"$\csc x=-\frac13$ مرفوض ($|\csc x|\ge1$) ، $\csc x=-2 \Rightarrow \sin x=-\frac12 \Rightarrow x=\frac{7\pi}{6},\ \frac{11\pi}{6}$",
  truth=lambda: sols(2*sin(x)**2+7*sin(x)+3, 0, 2*pi), tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
# ---------------- unit 3
# [6a1] 2025 #2: f'(a) of a sin x - b cos x at a negative special angle, here 4 sin x - 2 cos x at -pi/3 (published: 6 sin x - 4 cos x at -pi/6,
# 2 tan x - 4 cos x at pi/3); options = sign ((cos x)' taken as sin x, or sin(-pi/3) taken positive) x the values of cos and sin swapped
Q('f15q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(-\frac{\pi}{3}\right)$ هي:", (r'4\sin x-2\cos x', 4*sin(x)-2*cos(x))),
  [O(r'2-\sqrt{3}', 2-sqrt(3)), O(r'2+\sqrt{3}', 2+sqrt(3)), O(r'2\sqrt{3}-1', 2*sqrt(3)-1), O(r'2\sqrt{3}+1', 2*sqrt(3)+1)],
  r"$f'(x)=4\cos x+2\sin x$" "\n"
  r"$f'\left(-\frac{\pi}{3}\right)=4\cdot\frac12+2\cdot\left(-\frac{\sqrt3}{2}\right)=2-\sqrt3$",
  truth=Dx(4*sin(x)-2*cos(x)).subs(x, -pi/3), tag='مشتقات الاقترانات المثلثية'),
# [6j2] 2024s #15: graph of s(t) on a grid, smooth, a maximum at t = 1 and a minimum at t = 5 on [0, 7] -> instants of rest (published: the
# turning points 2 and 6 on [0, 8]); here the curve also crosses the t-axis at 3 and 7; options = list of readings (where s = 0, i.e. at the
# origin, not at rest; the ends of the interval; the top of the curve alone)
Q('f15q10', U3[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $s(t)$ الذي يُمثّل موقع جُسيم يتحرّك في مسار مستقيم في الفترة $[0,\,7]$ ، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. ما قيم $t$ التي يكون عندها الجُسيم في حالة سكون لحظي؟",
  [O(r'1,\ 5', S_(1, 5), 'set'), O(r'3,\ 7', S_(3, 7), 'set'), O(r'0,\ 7', S_(0, 7), 'set'), O('1', S_(1), 'set')],
  r"السكون اللحظي يعني $v=s'(t)=0$ ، أي أنّ المماس لمنحنى $s(t)$ أفقي" "\n"
  r"المماس أفقي عند القمة $(1,\,4)$ وعند القاع $(5,\,-4)$ ، إذن: $t=1$ و $t=5$",
  truth=lambda: solveset(diff(S15_10, t), t, Interval(0, 7)),
  figure=figure('f15q10', fig_st15(), 3.8, 3.2), tag='الحركة: اتجاه الحركة والسكون'),
# [7e2] 2025s #4 (plant height t^2/(4 + t^2) at t = 1): another function family and another sign, a DECREASING model with a non-zero start
# and limit, a pollutant's concentration in a water-treatment basin after the treatment begins, (3t^2 + 9)/(t^2 + 1) = 3 + 6/(t^2 + 1) mg/L,
# falling from 9 to 3, asked at t = 1 day (published: a plant's height t^2/(4 + t^2) and 30t^2/(t^2 + 9), a salt crystal 8t^2/(t^2 + 3) (f3q10), snow depth
# t^2/(6 + t^2), drug concentrations 20t/(t^2 + 4) and 5t/(t^2 + 4): all a t^2/(t^2 + c) or a t/(t^2 + c), all c != 1); units in the stem and
# the options; options = sign (numerator order of the quotient rule) x the denominator not squared (-12/2 = -6)
Q('f15q11', U3[2], 'medium',
  F(r"إذا أمكن التعبير عن تركيز مادة ملوِّثة في مياه أحد أحواض المعالجة بعد بدء معالجتها بالاقتران: $C(t)=«0»$ ، حيث $C$ التركيز بالملّيغرام لكل لتر، و $t$ الزمن بالأيام بعد بدء المعالجة، فإنّ معدّل تغيّر تركيز المادة الملوِّثة بالنسبة إلى الزمن عندما $t=1$ هو:",
    (r'\frac{3t^{2}+9}{t^{2}+1}', (3*t**2+9)/(t**2+1))),
  [O('-3', -3, units='mg/L/day'), O('3', 3, units='mg/L/day'), O('-6', -6, units='mg/L/day'), O('6', 6, units='mg/L/day')],
  r"$C'(t)=\dfrac{6t(t^2+1)-(3t^2+9)(2t)}{(t^2+1)^2}=\dfrac{6t^3+6t-6t^3-18t}{(t^2+1)^2}=\dfrac{-12t}{(t^2+1)^2}$" "\n"
  r"$C'(1)=\dfrac{-12}{(1+1)^2}=-3\ \text{mg/L/day}$",
  truth=diff((3*t**2+9)/(t**2+1), t).subs(t, 1), tag='معدل التغير في سياق حياتي'),
# [7b3] 2024 #5: f''(pi/4) of sqrt2 sec x + e^2 (published: 3 csc x + e^2 at pi/4, sec x - pi^2 at pi/3, sqrt3 csc x + pi^2 at pi/3); the
# coefficient sqrt2 clears the root (answer 6); options = a product-rule term dropped (2) x the constant e^2 differentiated as a power (e^2 -> 2e -> 2)
Q('f15q12', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''\left(\frac{\pi}{4}\right)$ هي:", (r'\sqrt{2}\sec x+e^{2}', sqrt(2)*sec(x)+exp(2))),
  [O('6', 6), O('2', 2), O('8', 8), O('4', 4)],
  r"$f'(x)=\sqrt2\sec x\tan x$ ، $f''(x)=\sqrt2\left(\sec x\tan^2x+\sec^3x\right)$ ، والثابت $e^2$ مشتقته صفر" "\n"
  r"$f''\left(\frac{\pi}{4}\right)=\sqrt2\left(\sqrt2\cdot1+2\sqrt2\right)=\sqrt2\cdot3\sqrt2=6$",
  truth=diff(sqrt(2)*sec(x)+exp(2), x, 2).subs(x, pi/4), tag='المشتقات العليا'),
# [8f5] 2024 #8 (log10 of tan x): dy/dx of log10(sec x), simplified by cancelling sec x (published: log10(cot x), log2(cos x) at pi/4);
# options = look-alike list, all over ln 10 (sign of (sec x)' as for csc, the chain factor sec x tan x lost, the division by sec x forgotten)
Q('f15q13', U3[3], 'medium',
  r"إذا كان: $y=\log(\sec x)\ ,\ 0<x<\frac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ هي:",
  [O(r'\frac{\tan x}{\ln 10}', tan(x)/log(10)), O(r'-\frac{\tan x}{\ln 10}', -tan(x)/log(10)), O(r'\frac{\cos x}{\ln 10}', cos(x)/log(10)),
   O(r'\frac{\sec x\tan x}{\ln 10}', sec(x)*tan(x)/log(10))],
  r"$\dfrac{dy}{dx}=\dfrac{\sec x\tan x}{\sec x\ln10}$" "\n" r"نختصر $\sec x$: $\dfrac{dy}{dx}=\dfrac{\tan x}{\ln10}$",
  truth=diff(log(sec(x), 10), x), tag='مشتقة اللوغاريتم لأساس غير e'),
# [l3e] E (expected; WB u3-l3 #27: a car with 15 t e^(-0.05 t^2)), template 2024s #4 (velocity when the acceleration is zero): an elevator
# with v(t) = 4 t e^(-0.08 t^2), a = 0 at t = 2.5 (published: a car with 12 t e^(-0.02 t^2)); options = sign of the exponent x chain factor 2
# of t^2 lost (t^2 = 12.5)
Q('f15q14', U3[3], 'hard',
  F(r"يُمثّل الاقتران: $v(t)=«0»$ ، $0\le t\le6$ سرعة مصعد (بالمتر لكل ثانية) يتحرّك رأسيًّا في مسار مستقيم، حيث $t$ الزمن بالثواني. سرعة المصعد عندما يكون تسارعه صفرًا هي:", (r'4t\,e^{-0.08t^{2}}', 4*t*exp(-R(8, 100)*t**2))),
  [O(r'\frac{10}{\sqrt{e}}', 10/sqrt(E), units='m/s'), O(r'10\sqrt{e}', 10*sqrt(E), units='m/s'), O(r'\frac{10\sqrt{2}}{e}', 10*sqrt(2)/E, units='m/s'),
   O(r'10\sqrt{2}\,e', 10*sqrt(2)*E, units='m/s')],
  r"$a(t)=4e^{-0.08t^2}+4t(-0.16t)e^{-0.08t^2}=4e^{-0.08t^2}(1-0.16t^2)$" "\n"
  r"$a(t)=0 \Rightarrow t^2=6.25 \Rightarrow t=2.5$ ، و $v(2.5)=10e^{-0.5}=\dfrac{10}{\sqrt e}\ \text{m/s}$",
  truth=lambda: (lambda v_: v_.subs(t, [r_ for r_ in solve(diff(v_, t), t) if r_ > 0][0]))(4*t*exp(-2*t**2/25)), tag='الحركة: السرعة والتسارع'),
# [l3g] E (expected; WB u3-l3 #28-29: f(u) = u^5 + 1, u = sqrt x), template 2025s #9 ((f o g)'(a)): f(u) = 4u^2 + u, u = g(x) = 1/x at x = 2
# (published: u^3 + 2 with u = sqrt x at 4; the first version, 2u^3 + 1 with sqrt x at 9, was that item doubled); options = list (f'(g(2))
# alone: 5, g'(2) alone: -1/4, f' taken at 2 instead of g(2) = 1/2: -17/4)
Q('f15q15', U3[3], 'easy',
  F(r"إذا كان: $f(u)=«0»$ ، $u=g(x)=«1»$ ، فإنّ $(f\circ g)'(2)$ هي:", (r'4u^{2}+u', 4*u**2+u), (r'\frac{1}{x}', 1/x)),
  [O(r'-\frac{5}{4}', -R(5, 4)), O('5', 5), O(r'-\frac{1}{4}', -R(1, 4)), O(r'-\frac{17}{4}', -R(17, 4))],
  r"$g(2)=\frac12$ ، $f'(u)=8u+1 \Rightarrow f'\left(\frac12\right)=5$ ، $g'(x)=-\dfrac{1}{x^2} \Rightarrow g'(2)=-\dfrac14$" "\n"
  r"$(f\circ g)'(2)=f'\big(g(2)\big)\cdot g'(2)=5\cdot\left(-\dfrac14\right)=-\dfrac54$",
  truth=diff((4*u**2+u).subs(u, 1/x), x).subs(x, 2), tag='قاعدة السلسلة من قيم معطاة'),
# [9a2] 2023 #9: y^2 = k cos(c e^(ln x)) at a point, simplify e^(ln x) first; here 2 sqrt3 cos(pi/12 e^(ln x)) at (2, sqrt3), the angle pi/6 at
# the point (the model is 2 cos(pi/3 e^(ln x)) at (1, 1), and every k cos(c x) taken at the angle pi/3 is the model rescaled; published:
# 2 cos(pi/6 e^(ln x)) at (2, 1), 8 sin(pi/6 e^(ln x)) at (1, 2)); options = the model's grid: sign ((cos)' taken as +sin) x sin vs cos value at pi/6 (u3e10q9 has the set +-pi/12, +-pi sqrt3/12)
Q('f15q16', U3[4], 'medium',
  F(r"إذا كان: $y^{2}=«0»$ ، فإنّ ميل المماس لمنحنى العلاقة عند النقطة $(2,\,\sqrt{3})$ هو:", (r'2\sqrt{3}\cos\left(\frac{\pi}{12}e^{\ln x}\right)', 2*sqrt(3)*cos(pi/12*exp(log(x))))),
  [O(r'-\frac{\pi}{24}', -pi/24), O(r'\frac{\pi}{24}', pi/24), O(r'-\frac{\pi\sqrt{3}}{24}', -pi*sqrt(3)/24), O(r'\frac{\pi\sqrt{3}}{24}', pi*sqrt(3)/24)],
  r"$e^{\ln x}=x$ ، فالعلاقة: $y^2=2\sqrt3\cos\left(\frac{\pi}{12}x\right)$ ، وباشتقاق الطرفين: $2y\dfrac{dy}{dx}=-\dfrac{\sqrt3\,\pi}{6}\sin\left(\frac{\pi}{12}x\right)$" "\n"
  r"عند $(2,\,\sqrt3)$: $2\sqrt3\,\dfrac{dy}{dx}=-\dfrac{\sqrt3\,\pi}{6}\cdot\frac12 \Rightarrow \dfrac{dy}{dx}=-\dfrac{\pi}{24}$",
  truth=imp(y**2-2*sqrt(3)*cos(pi*x/12), (2, sqrt(3))), tag='الاشتقاق الضمني عند نقطة'),
# [9b1] 2023 #10 (use 1 of 2): d/dx(ln y) for a variable base and exponent, here y = x^(4 - x), ln y = (4 - x) ln x (the blueprint's
# x^(ln x) is published as m7q21 and x^(1/x) is the function of 2024 #10; published: x^(x^n), x^(3x), (sin x)^x, x^(e^x), x^(cos x),
# (x^2 + 1)^x in paper 12); options = sign of (4 - x)' x the factor (4 - x) of the second term kept or lost
Q('f15q17', U3[4], 'easy',
  F(r"إذا كان: $y=«0»\ ,\ x>0$ ، فإنّ $\dfrac{d}{dx}(\ln y)$ هي:", (r'x^{4-x}', x**(4-x))),
  [O(r'-\ln x+\frac{4-x}{x}', -log(x)+(4-x)/x), O(r'\ln x+\frac{4-x}{x}', log(x)+(4-x)/x), O(r'-\ln x+\frac{1}{x}', -log(x)+1/x),
   O(r'\ln x+\frac{1}{x}', log(x)+1/x)],
  r"$\ln y=(4-x)\ln x$" "\n"
  r"$\dfrac{d}{dx}(\ln y)=(-1)\ln x+(4-x)\cdot\dfrac1x=-\ln x+\dfrac{4-x}{x}$",
  truth=Dx(expand_log(log(x**(4-x)), force=True)), tag='الاشتقاق اللوغاريتمي'),
# [10e] 2025s #12: particle on y = k/(c + sqrt x) (the model's form; published: 12/(1 + sqrt x), 36/(3 + sqrt x), 20/(1 + x^2), 16/(x^2 + 4)):
# 8/(2 + sqrt x), dx/dt = 2 cm/s at x = 4 cm; options = sign x the factor 2 of (sqrt x)' lost
Q('f15q18', U3[5], 'medium',
  F(r"يتحرّك جُسيم على منحنى الاقتران: $f(x)=«0»\ ,\ x\ge0$. إذا كان معدّل تغيّر الإحداثي $x$ هو $2\ \text{cm/s}$ ، فإنّ معدّل تغيّر الإحداثي $y$ عندما $x=4\ \text{cm}$ هو:", (r'\frac{8}{2+\sqrt{x}}', 8/(2+sqrt(x)))),
  [O(r'-\frac{1}{4}', -R(1, 4), units='cm/s'), O(r'\frac{1}{4}', R(1, 4), units='cm/s'), O(r'-\frac{1}{2}', -R(1, 2), units='cm/s'), O(r'\frac{1}{2}', R(1, 2), units='cm/s')],
  r"$\dfrac{dy}{dx}=-\dfrac{8\cdot\frac{1}{2\sqrt x}}{(2+\sqrt x)^2}$ ، عند $x=4$: $-\dfrac{8\cdot\frac14}{16}=-\dfrac18$" "\n"
  r"$\dfrac{dy}{dt}=\dfrac{dy}{dx}\cdot\dfrac{dx}{dt}=-\dfrac18\times2=-\dfrac14\ \text{cm/s}$",
  truth=Dx(8/(2+sqrt(x))).subs(x, 4)*2, tag='معدلات مرتبطة: جسيم على منحنى'),
# ---------------- unit 4
# [11a] 2024 #18: i^n x sqrt(-k), here n = 50 = 2 (mod 4) with k not a perfect square, so the answer is imaginary and negative (published: n = 2 (mod 4)
# only with sqrt(-64); n = 0, 1, 3 (mod 4) with surds); options = sign (i^50 taken as 1) x real vs imaginary (sqrt(-12) = 2 sqrt3 i vs 2 sqrt3)
Q('f15q19', U4[1], 'easy',
  r"قيمة $\left(i^{50}\times\sqrt{-12}\right)$ في أبسط صورة هي:",
  [O(r'-2\sqrt{3}\,i', -2*sqrt(3)*I), O(r'2\sqrt{3}\,i', 2*sqrt(3)*I), O(r'-2\sqrt{3}', -2*sqrt(3)), O(r'2\sqrt{3}', 2*sqrt(3))],
  r"$50=4\times12+2$ ، إذن $i^{50}=i^2=-1$ ، و $\sqrt{-12}=\sqrt{12}\,i=2\sqrt3\,i$" "\n"
  r"$i^{50}\times\sqrt{-12}=-1\times2\sqrt3\,i=-2\sqrt3\,i$",
  truth=I**50*sqrt(-12), tag='قوى i', lead=NOTE_I(19, 25)),
# [11h] 2024 #20: Arg(a + bi) = alpha -> Arg(b + ai), here a number of the 2nd quadrant: Arg(-1 + 4i) = alpha -> Arg(4 - i) = pi/2 - alpha, a
# negative angle (published: three uses with both numbers in the 1st quadrant); options = the Arg of the numbers taken for the swap:
# 4 + i (alpha - pi/2, the sign of -1 lost), 1 + 4i (pi - alpha), the conjugate -1 - 4i (-alpha)
Q('f15q20', U4[1], 'medium',
  r"إذا كان: $\text{Arg}(-1+4i)=\alpha$ ، فإنّ $\text{Arg}(4-i)$ هي:",
  [O(r'\frac{\pi}{2}-\alpha', P/2-AL15_20, sym={'alpha': AL15_20}), O(r'\alpha-\frac{\pi}{2}', AL15_20-P/2, sym={'alpha': AL15_20}),
   O(r'\pi-\alpha', P-AL15_20, sym={'alpha': AL15_20}), O(r'-\alpha', -AL15_20, sym={'alpha': AL15_20})],
  r"$i\left(-1-4i\right)=-i-4i^2=4-i$ ، أي $4-i=i\,\overline{(-1+4i)}$ ، فسعته $\frac{\pi}{2}+(-\alpha)=\frac{\pi}{2}-\alpha$" "\n"
  r"$\frac{\pi}{2}<\alpha<\pi \Rightarrow -\frac{\pi}{2}<\frac{\pi}{2}-\alpha<0$ ، وهذا يوافق موقع $4-i$ في الربع الرابع",
  truth=arg(4-I), tag='السعة الرئيسة'),
# [12F] 2026 #20 (z + iw + k): first item of the shared stem, z - 2w + 3i (form 1 of the ten pairs of the second set); options = real part
# (-2(-3) = 6 taken as -6) x imaginary part (-2(4i) = -8i taken as +8i), the two distribution slips of -2w
Q('f15q21', U4[2], 'easy',
  r"ناتج $z-2w+3i$ هو:",
  [O('8-4i', 8-4*I), O('-4-4i', -4-4*I), O('8+12i', 8+12*I), O('-4+12i', -4+12*I)],
  r"$-2w=-2(-3+4i)=6-8i$" "\n" r"$z-2w+3i=2+i+6-8i+3i=8-4i$",
  truth=expand((2+I)-2*(-3+4*I)+3*I), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=2+i$ ، $w=-3+4i$", 21, 22)),
# [12F] 2026 #21 (the product zw): second item of the shared stem, z conj(w) (form 1); options = real part (i^2 = -1 vs +1: -2 vs -10) x sign of
# the imaginary part (the conjugate taken of z instead of w gives conj(z) w, the conjugate of the answer)
Q('f15q22', U4[2], 'medium',
  r"ناتج $z\overline{w}$ هو:",
  [O('-2-11i', -2-11*I), O('-10-11i', -10-11*I), O('-2+11i', -2+11*I), O('-10+11i', -10+11*I)],
  r"$\overline{w}=-3-4i$" "\n" r"$z\overline{w}=(2+i)(-3-4i)=-6-8i-3i-4i^2=-6-11i+4=-2-11i$",
  truth=expand((2+I)*conjugate(-3+4*I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12h] 2025 #24: z1 = a + pi, z2 given, |z1/z2| = k -> +-p; here z1 = 10 + pi, z2 = 12 - 5i, ratio 2 (published: 12 + pi, 3 - 4i, ratio 4);
# options = +- pairs: |z1| = 26 itself, the root of a sum taken as a sum (10 + p = 26 -> 16), the real part 10 put for p
Q('f15q23', U4[2], 'medium',
  r"إذا كان: $z_1=10+pi$ ، و $z_2=12-5i$ ، وكان: $\left|\dfrac{z_1}{z_2}\right|=2$ ، فإنّ القيمتين المُمكنتين للثابت $p$ هما:",
  [O(r'\pm 24', S_(24, -24), 'set'), O(r'\pm 26', S_(26, -26), 'set'), O(r'\pm 16', S_(16, -16), 'set'), O(r'\pm 10', S_(10, -10), 'set')],
  r"$|z_2|=\sqrt{144+25}=13$ ، و $\dfrac{|z_1|}{|z_2|}=2 \Rightarrow |z_1|=26$" "\n" r"$100+p^2=676 \Rightarrow p^2=576 \Rightarrow p=\pm24$",
  truth=lambda: FiniteSet(*solve(sqrt(100+X**2)/Abs(12-5*I)-2, X)), tag='إيجاد ثابت بمعلومية المقياس'),
# [12b2] 2024 #23: z = r cos(-t) - r i sin(-t), trig form of z^2; here sqrt2 and -pi/12 (published: 5, -pi/5; 3, -2pi/7; z^4 of 2cos(pi/8) - 2i sin(pi/8));
# options = modulus squared vs doubled (2 vs 2 sqrt2) x sign of the angle (the printed minus read as the angle -pi/12)
Q('f15q24', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ صورة $z^{2}$ المثلثية هي:", (r'\sqrt{2}\cos\left(-\frac{\pi}{12}\right)-\sqrt{2}\,i\sin\left(-\frac{\pi}{12}\right)', sqrt(2)*cos(-P/12)-sqrt(2)*I*sin(-P/12))),
  [O(r'2\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right)', pol(2, P/6)), O(r'2\left(\cos\left(-\frac{\pi}{6}\right)+i\sin\left(-\frac{\pi}{6}\right)\right)', pol(2, -P/6)),
   O(r'2\sqrt{2}\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right)', pol(2*sqrt(2), P/6)),
   O(r'2\sqrt{2}\left(\cos\left(-\frac{\pi}{6}\right)+i\sin\left(-\frac{\pi}{6}\right)\right)', pol(2*sqrt(2), -P/6))],
  r"$\cos(-\theta)=\cos\theta$ ، $\sin(-\theta)=-\sin\theta$ ، إذن $z=\sqrt2\left(\cos\frac{\pi}{12}+i\sin\frac{\pi}{12}\right)$" "\n"
  r"$z^2=(\sqrt2)^2\left(\cos\frac{2\pi}{12}+i\sin\frac{2\pi}{12}\right)=2\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right)$",
  truth=expand((sqrt(2)*cos(-P/12)-sqrt(2)*I*sin(-P/12))**2), tag='قوى العدد المركب'),
# [l3h] E (expected), template 2023 #25 (a locus in z): which number lies on the circle |z - 3 + 2i| = 5 (published: the ray Arg(z + 1 - i) = pi/4,
# the circle |z + 1 - 2i| = sqrt5 with scattered points, the bisector |z - 1| = |z - 5|); options = centre + (4 + 3i) for the centre 3 - 2i and
# for the centres with a sign slip: -3 + 2i (both signs), 3 + 2i (imaginary sign), -3 - 2i (real sign)
IndexQ('f15q25', U4[3], 'easy',
  r"أيُّ الأعداد المركّبة الآتية يقع على المحل الهندسي: $|z-3+2i|=5$ ؟",
  [O('7+i', 7+I), O('1+5i', 1+5*I), O('7+5i', 7+5*I), O('1+i', 1+I)],
  r"المحل دائرة مركزها $(3,\,-2)$ ونصف قطرها $5$ ، نعوّض كل عدد في $|z-3+2i|$:" "\n"
  r"$|7+i-3+2i|=|4+3i|=5$ ✔ ، $|1+5i-3+2i|=|-2+7i|=\sqrt{53}$ ، $|7+5i-3+2i|=|4+7i|=\sqrt{65}$ ، $|1+i-3+2i|=|-2+3i|=\sqrt{13}$",
  truth=lambda vals: only(vals, lambda w_: same(Abs(w_-3+2*I), 5)), tag='المحل الهندسي: الدائرة'),
]
