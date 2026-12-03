"""Full-year mock paper 13, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F13Q12 = [(0, 2), (4, 6), (7, 0)]                # f13q12: graph of f; x = 5 lies on the falling piece of slope -2
G13Q12 = [(0, 5), (4, 1), (7, 4)]                # f13q12: graph of g; x = 5 lies on the rising piece of slope 1, g(5) = 2
LNA13 = Symbol('lna13')                          # f13q15: ln a
C13_25 = -1 + 0j                                 # f13q25: centre of the disc (the wedge starts at O)
R13_25 = both(disk(C13_25, 3), sector(0j, -3*math.pi/4, -math.pi/4, hi_open=True))
PR13_25 = [('arc', C13_25, 3, False, (0.0, 2*math.pi)), ('seg', 0j, 7*cmath.exp(-3j*math.pi/4), False),
           ('seg', 0j, 7*cmath.exp(-1j*math.pi/4), True), ('open', 0j)]


class OptC13(O):
    """option with the product c(x - c) (f13q3): c( is read as c times (, not as a function named c."""
    def parsed(self):
        return parse_tex(self.tex.replace('c(', r'c\cdot('))


A13 = [
# ---------------- unit 1
# [c10] E (expected: the remainder theorem in a context), template 2026 #12 (context, units in the stem and the options; JD as in 2024 #17): a bakery's
# daily profit P(x) = -x^3 + 8x^2 + 10x - 25 and «باستعمال نظرية الباقي» its value at x = 5 (published: a cost polynomial at 5, u1e5q7);
# options = constant term kept/forgotten x sign of the leading coefficient kept/lost (synthetic division started with 1 instead of -1)
Q('f13q1', U1[1], 'easy',
  F(r"يُمثِّل الاقتران: $P(x)=«0»$ الربح اليومي لمخبز بالدينار الأردني $(\text{JD})$ ، حيث $x$ عدد صناديق الكعك المَبيعة في اليوم. باستعمال نظرية الباقي، فإنّ ربح المخبز في يوم يبيع فيه $5$ صناديق هو:",
    (r'-x^{3}+8x^{2}+10x-25', -x**3+8*x**2+10*x-25)),
  [O('100', 100, units='JD'), O('125', 125, units='JD'), O('350', 350, units='JD'), O('375', 375, units='JD')],
  r"الربح عند بيع $5$ صناديق هو $P(5)$ ، وهو باقي قسمة $P(x)$ على $(x-5)$" "\n"
  r"بالقسمة التركيبية على $5$: $-1,\ 3,\ 25$ والباقي $-25+125=100$ ، إذن $P(5)=100\ \text{JD}$",
  truth=lambda: rem(-x**3+8*x**2+10*x-25, 5), tag='تطبيق حياتي على نظرية الباقي'),
# [p13] E (expected; WB u1-l2 #15), template 2026 #2: improper cubic over a factorable quadratic (x - 3)(x + 2), one division step with the quotient 3x
# (published: 2x over x^2 - 4, x over x^2 - 4x + 3); options = quotient kept/dropped x sign of both fractions (remainder -x - 7 instead of x + 7)
Q('f13q2', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{3x^{3}-3x^{2}-17x+7}{x^{2}-x-6}', (3*x**3-3*x**2-17*x+7)/(x**2-x-6))),
  [O(r'3x+\frac{2}{x-3}-\frac{1}{x+2}', 3*x+2/(x-3)-1/(x+2)), O(r'\frac{2}{x-3}-\frac{1}{x+2}', 2/(x-3)-1/(x+2)),
   O(r'3x-\frac{2}{x-3}+\frac{1}{x+2}', 3*x-2/(x-3)+1/(x+2)), O(r'-\frac{2}{x-3}+\frac{1}{x+2}', -2/(x-3)+1/(x+2))],
  r"درجة البسط أكبر من درجة المقام، فنقسم أولًا: $3x^3-3x^2-17x+7=3x(x^2-x-6)+(x+7)$" "\n"
  r"$\dfrac{x+7}{(x-3)(x+2)}=\dfrac{A}{x-3}+\dfrac{B}{x+2}$: عند $x=3$: $A=\dfrac{10}{5}=2$ ، وعند $x=-2$: $B=\dfrac{5}{-5}=-1$",
  truth=(3*x**3-3*x**2-17*x+7)/(x**2-x-6), tag='تجزئة: كسر غير فعلي'),
# [p17] E (expected; WB u1-l2 #19), template 2026 #2: symbolic 1/(x^2 - c^2), which decomposition in terms of c (the other form of the code; published:
# (ax + b)/(x - c)^2, u1e6q12); options = sign of B (x - c = -2c at x = -c taken as 2c) x the factor 2 of 2c kept or lost
Q('f13q3', U1[2], 'medium',
  F(r"إذا كان $c$ ثابتًا لا يساوي صفرًا، فأيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{1}{x^{2}-c^{2}}', 1/(x**2-c**2))),
  [OptC13(r'\frac{1}{2c(x-c)}-\frac{1}{2c(x+c)}', 1/(2*c*(x-c))-1/(2*c*(x+c))), OptC13(r'\frac{1}{2c(x-c)}+\frac{1}{2c(x+c)}', 1/(2*c*(x-c))+1/(2*c*(x+c))),
   OptC13(r'\frac{1}{c(x-c)}-\frac{1}{c(x+c)}', 1/(c*(x-c))-1/(c*(x+c))), OptC13(r'\frac{1}{c(x-c)}+\frac{1}{c(x+c)}', 1/(c*(x-c))+1/(c*(x+c)))],
  r"$x^2-c^2=(x-c)(x+c)$ ، و $1=A(x+c)+B(x-c)$" "\n"
  r"عند $x=c$: $1=2cA \Rightarrow A=\dfrac{1}{2c}$ ، وعند $x=-c$: $1=-2cB \Rightarrow B=-\dfrac{1}{2c}$",
  truth=1/(x**2-c**2), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i6] E (expected; WB u2-l1 #6), template 2026 #5: factor a quadratic in cos x in the numerator and a difference of squares in the denominator,
# (3cos^2 x + 5cos x - 2)/(cos^2 x - 4) -> (3cos x - 1)/(cos x - 2) (published: sin x over a perfect square, u2e9q2); options = numerator factored with
# the signs swapped ((3cos x + 1)(cos x - 2), then cos x - 2 cancelled) x fraction inverted
Q('f13q4', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{3\cos^{2}x+5\cos x-2}{\cos^{2}x-4}', (3*cos(x)**2+5*cos(x)-2)/(cos(x)**2-4))),
  [O(r'\frac{3\cos x-1}{\cos x-2}', (3*cos(x)-1)/(cos(x)-2)), O(r'\frac{3\cos x+1}{\cos x+2}', (3*cos(x)+1)/(cos(x)+2)),
   O(r'\frac{\cos x-2}{3\cos x-1}', (cos(x)-2)/(3*cos(x)-1)), O(r'\frac{\cos x+2}{3\cos x+1}', (cos(x)+2)/(3*cos(x)+1))],
  r"البسط: $3\cos^2x+5\cos x-2=(3\cos x-1)(\cos x+2)$ ، والمقام: $\cos^2x-4=(\cos x-2)(\cos x+2)$" "\n"
  r"باختصار العامل المشترك $(\cos x+2)$: $\dfrac{3\cos x-1}{\cos x-2}$",
  truth=(3*cos(x)**2+5*cos(x)-2)/(cos(x)**2-4), tag='المتطابقات الأساسية'),
# [i9] E (expected), template 2026 #4: tan(A + B) from tan A = 2/3, tan B = 3/4 (first use: the two values given; published: 2 and 3 -> -1, 3 and 1/2 -> -7,
# tan(pi/4 - x)); options = sign in the numerator x sign in the denominator (17/18: denominator 1 + tan A tan B; -1/6: numerator tan A - tan B;
# -1/18: both, = tan(A - B))
Q('f13q5', U2[1], 'medium',
  r"إذا كان: $\tan A=\frac{2}{3}$ ، $\tan B=\frac{3}{4}$ ، فإنّ قيمة $\tan(A+B)$ هي:",
  [O(r'\frac{17}{6}', R(17, 6)), O(r'\frac{17}{18}', R(17, 18)), O(r'-\frac{1}{6}', -R(1, 6)), O(r'-\frac{1}{18}', -R(1, 18))],
  r"$\tan(A+B)=\dfrac{\tan A+\tan B}{1-\tan A\tan B}=\dfrac{\frac23+\frac34}{1-\frac23\cdot\frac34}$" "\n"
  r"$\tan(A+B)=\dfrac{17/12}{1/2}=\dfrac{17}{6}$",
  truth=lambda: simplify(expand_trig(tan(atan(R(2, 3))+atan(R(3, 4))))), tag='ظل المجموع بمعلومية قيمتي الظل'),
# [d14] E (expected), template 2026 #4: sin 2x by squaring sin x + cos x = 4/3 (a value above 1, the answer positive; published: the sum 3/4 -> -7/16,
# the difference 2/5 -> 21/25); options = sign ((sin x + cos x)^2 = 1 + sin 2x vs 1 - sin 2x) x sin 2x vs sin x cos x (factor 2)
Q('f13q6', U2[2], 'medium',
  r"إذا كان: $\sin x+\cos x=\frac{4}{3}$ ، فإنّ قيمة $\sin 2x$ هي:",
  [O(r'\frac{7}{9}', R(7, 9)), O(r'-\frac{7}{9}', -R(7, 9)), O(r'\frac{7}{18}', R(7, 18)), O(r'-\frac{7}{18}', -R(7, 18))],
  r"بتربيع الطرفين: $\sin^2x+2\sin x\cos x+\cos^2x=\frac{16}{9}$" "\n"
  r"$1+\sin2x=\frac{16}{9} \Rightarrow \sin2x=\frac{7}{9}$",
  truth=lambda: simplify(sin(2*(pi/4-acos(R(4, 3)/sqrt(2))))), tag='ضعف الزاوية بالتربيع'),
# [e2] 2026 #8 (4 sin x + sqrt2 sec x = 0 on (pi, 2pi)): use 1, cos with csc on a new half-period interval (-pi, 0): 4 sqrt3 cos x - 3 csc x = 0, multiplied
# by sin x (one step, as the model's cos x) -> sin 2x = sqrt3/2 with 2x in (-2pi, 0) (published cos-csc: 2 sqrt2 cos x + csc x on (0, pi), 4 cos x + csc x and
# 4 cos x + sqrt3 csc x on (pi, 2pi)); options = halved or not x sign of sin 2x (f2q7's grid)
Q('f13q7', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $(-\pi,\,0)$ هي:", (r'4\sqrt{3}\cos x-3\csc x', 4*sqrt(3)*cos(x)-3*csc(x))),
  [O(st(r'-\frac{5\pi}{6}', r'-\frac{2\pi}{3}'), S_(-5*P/6, -2*P/3), 'set'), O(st(r'-\frac{\pi}{3}', r'-\frac{\pi}{6}'), S_(-P/3, -P/6), 'set'),
   O(st(r'-\frac{5\pi}{3}', r'-\frac{4\pi}{3}'), S_(-5*P/3, -4*P/3), 'set'), O(st(r'-\frac{2\pi}{3}', r'-\frac{\pi}{3}'), S_(-2*P/3, -P/3), 'set')],
  r"نضرب في $\sin x\ne0$: $4\sqrt3\sin x\cos x-3=0 \Rightarrow 2\sqrt3\sin2x=3 \Rightarrow \sin2x=\dfrac{\sqrt3}{2}$" "\n"
  r"$x\in(-\pi,0) \Rightarrow 2x\in(-2\pi,0)$: $2x=-\frac{5\pi}{3},\ -\frac{4\pi}{3} \Rightarrow x=-\frac{5\pi}{6},\ -\frac{2\pi}{3}$",
  truth=lambda: sols(4*sqrt(3)*cos(x)-3*csc(x), -pi, 0, closed_lo=False), tag='معادلة فيها مقلوب نسبة وزاوية مضاعفة'),
# [e24] E (expected), template 2026 #8: 4 cos x = 3 sec x -> cos^2 x = 3/4 -> cos x = +-sqrt3/2 on the half-period interval (0, pi), where each sign gives one
# solution (published on [0, 2pi): 3 tan x = cot x, sec x = 4 cos x; m4q9 2 sin x = csc x); options = both signs kept or not x reference angle (pi/6 for
# cos = sqrt3/2, pi/3 as for sin = sqrt3/2)
Q('f13q8', U2[3], 'easy',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $(0,\,\pi)$ هي:", (r'4\cos x', 4*cos(x)), (r'3\sec x', 3*sec(x))),
  [O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'), O(st(r'\frac{\pi}{6}'), S_(P/6), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set'), O(st(r'\frac{\pi}{3}'), S_(P/3), 'set')],
  r"نضرب في $\cos x\ne0$: $4\cos^2x=3 \Rightarrow \cos^2x=\frac34 \Rightarrow \cos x=\pm\frac{\sqrt3}{2}$" "\n"
  r"في $(0,\pi)$: $\cos x=\frac{\sqrt3}{2}$ عند $x=\frac{\pi}{6}$ ، و $\cos x=-\frac{\sqrt3}{2}$ عند $x=\frac{5\pi}{6}$",
  truth=lambda: sols(4*cos(x)-3*sec(x), 0, pi, closed_lo=False), tag='معادلة فيها مقلوب نسبة'),
# ---------------- unit 3
# [6a3] 2024 #2: f'(pi/2) of a trig function of a shifted angle minus a polynomial over pi, here 5 cos(x + pi) - 2x^2/pi (published: 4 sin(x + pi) - 3x^2/pi,
# 3 cos(x - pi) + x^2/(2pi)); options = sign of the trig term (sin(3pi/2) taken as 1) x sign of the polynomial term
Q('f13q9', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{\pi}{2}\right)$ هي:", (r'5\cos(x+\pi)-\frac{2x^{2}}{\pi}', 5*cos(x+pi)-2*x**2/pi)),
  [O('3', 3), O('-7', -7), O('7', 7), O('-3', -3)],
  r"$f'(x)=-5\sin(x+\pi)-\dfrac{4x}{\pi}$" "\n"
  r"$f'\left(\frac{\pi}{2}\right)=-5\sin\frac{3\pi}{2}-\dfrac{4}{\pi}\cdot\dfrac{\pi}{2}=-5(-1)-2=3$",
  truth=Dx(5*cos(x+pi)-2*x**2/pi).subs(x, pi/2), tag='مشتقات الاقترانات المثلثية'),
# [6m] 2024 #3: velocity when the particle returns to its starting position, s = 5t^2 - t^3 + 36 (published: t^3 - 6t^2 + 5, 3t^2 - t^3 + 7); options = list of
# the same kind (s(t) = 0 solved instead of s(t) = s(0): v(6) = -48; the acceleration at t = 5; the sign lost)
Q('f13q10', U3[1], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»\ ,\ t\ge0$ موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، فإنّ سرعة الجسم المتجهة في اللحظة التي يعود فيها إلى موقعه الابتدائي هي:",
    (r'5t^{2}-t^{3}+36', 5*t**2-t**3+36)),
  [O('-25', -25, units='m/s'), O('-48', -48, units='m/s'), O('-20', -20, units='m/s'), O('25', 25, units='m/s')],
  r"الموقع الابتدائي $s(0)=36$ ؛ $s(t)=36 \Rightarrow 5t^2-t^3=0 \Rightarrow t^2(5-t)=0 \Rightarrow t=5$" "\n"
  r"$v(t)=10t-3t^2 \Rightarrow v(5)=50-75=-25\ \text{m/s}$",
  truth=lambda: diff(5*t**2-t**3+36, t).subs(t, [r_ for r_ in solve(5*t**2-t**3, t) if r_ > 0][0]), tag='الحركة: السرعة والتسارع'),
# [7b2] 2024s #7: f'''(x) of a cubic plus a reciprocal, 2x^3 + 1/x (the constant 12 of the cubic stays in f'''; published: 3x^2 - 2/x, 4x - 3/x, where the
# polynomial vanishes); options = sign of the reciprocal's third derivative x the constant 12 kept or dropped
Q('f13q11', U3[2], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x\ne0$ ، فإنّ $f'''(x)$ هي:", (r'2x^{3}+\frac{1}{x}', 2*x**3+1/x)),
  [O(r'12-\frac{6}{x^{4}}', 12-6/x**4), O(r'12+\frac{6}{x^{4}}', 12+6/x**4), O(r'-\frac{6}{x^{4}}', -6/x**4), O(r'\frac{6}{x^{4}}', 6/x**4)],
  r"$f'(x)=6x^2-x^{-2}$ ، $f''(x)=12x+2x^{-3}$" "\n" r"$f'''(x)=12-6x^{-4}=12-\dfrac{6}{x^4}$",
  truth=diff(2*x**3+1/x, x, 3), tag='المشتقات العليا'),
# [7c2] 2025 #3: two piecewise-linear graphs, u = f + 8/g at 5 (f falling with slope -2, g rising with slope 1, g(5) = 2; published: f + 2/g at 3, f + 4/g at 2,
# f + 3/g at 3); options = sign of the quotient term x the square of g(5) kept or forgotten (m10q16's grid)
Q('f13q12', U3[2], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $u(x)=f(x)+\dfrac{8}{g(x)}$ ، فإنّ $u'(5)$ هي:",
  [O('-4', -4), O('0', 0), O('-6', -6), O('2', 2)],
  r"من الشكل: $f'(5)=-2$ (ميل القطعة من $(4,6)$ إلى $(7,0)$) ، $g(5)=2$ ، $g'(5)=1$" "\n"
  r"$u'(5)=f'(5)-\dfrac{8g'(5)}{(g(5))^2}=-2-\dfrac{8}{4}=-4$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(5)-8*gs(5)/gv(5)**2)(*pw(F13Q12), *pw(G13Q12)),
  figure=figure('f13q12', draw_two(F13Q12, G13Q12, 7, 6, (2.3, 5.2), (6.1, 4.3))), tag='المشتقة من التمثيل البياني'),
# [l3d] E (expected; WB u3-l3 #19-20), template 2025s #7 (a point where f' has a given value): the normal x + y = k to y = e^(x/3) -> the tangent slope is 1 at
# the point -> k = x0 + y0 (the other form of the code; published: the point of y = e^(2x) with slope 1, u3e7q7); options = 2 x 2: e^(x/3) = 3 vs 1/3 (the 1/3
# moved to the wrong side) x x0 = 3 ln 3 vs ln 3 (x/3 = ln 3 not multiplied by 3)
Q('f13q13', U3[3], 'medium',
  F(r"إذا كان المستقيم: $x+y=k$ هو العمودي على المماس لمنحنى الاقتران: $y=«0»$ عند إحدى نقاطه، فإنّ قيمة الثابت $k$ هي:", (r'e^{\frac{x}{3}}', exp(x/3))),
  [O(r'3+3\ln 3', 3+3*log(3)), O(r'3+\ln 3', 3+log(3)), O(r'\frac{1}{3}-3\ln 3', R(1, 3)-3*log(3)), O(r'\frac{1}{3}-\ln 3', R(1, 3)-log(3))],
  r"ميل العمودي $-1$ ، فميل المماس عند النقطة $1$: $y'=\dfrac13e^{\frac{x}{3}}=1 \Rightarrow e^{\frac{x}{3}}=3$" "\n"
  r"$x_0=3\ln3$ ، $y_0=3$ ، والنقطة على العمودي: $k=x_0+y_0=3+3\ln3$",
  truth=lambda: (lambda x0: x0+exp(x0/3))(solve(Dx(exp(x/3))-1, x)[0]), tag='معادلة العمودي على المماس'),
# [8f4] 2025s #11: f'(a) of (log_2(x - 1))^3 with an integer log value; here (log_3(x + 2))^3 at x = 7 where the log is 2 (published:
# (log_2(x - 3))^3 at 7, (log_2(x + 1))^4 at 3, (log_3(x + 1))^2 at 8); options = list c/ln 3 as the model (the power 3 kept: 8/(3 ln 3);
# the factor 1/(x + 2) dropped: 12/ln 3; the square of the log dropped: 1/(3 ln 3))
Q('f13q14', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(7)$ هي:", (r'(\log_{3}(x+2))^{3}', log(x+2, 3)**3)),
  [O(r'\frac{4}{3\ln 3}', 4/(3*log(3))), O(r'\frac{8}{3\ln 3}', 8/(3*log(3))), O(r'\frac{12}{\ln 3}', 12/log(3)), O(r'\frac{1}{3\ln 3}', 1/(3*log(3)))],
  r"$f'(x)=3(\log_3(x+2))^2\cdot\dfrac{1}{(x+2)\ln3}$" "\n"
  r"$\log_3 9=2$ ، إذن $f'(7)=3(2)^2\cdot\dfrac{1}{9\ln3}=\dfrac{12}{9\ln3}=\dfrac{4}{3\ln3}$",
  truth=Dx(log(x+2, 3)**3).subs(x, 7), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8c2] 2024 #7: a^(quadratic) whose exponent vanishes at x0 = 1, f'(1) given -> a = e^4; here the exponent 1 - x^2 with no linear term (published: 4x - x^2 at 4,
# x^2 - 3x at 3, x^2 - 2x at 2); options = chain factor kept/dropped x sign of the exponent (f3q13's grid)
Q('f13q15', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ قيمة الثابت $a$ التي تجعل $f'(1)=-8$ هي:", (r'a^{(1-x^{2})}', a**(1-x**2))),
  [O(r'e^{4}', exp(4)), O(r'e^{-4}', exp(-4)), O(r'e^{-8}', exp(-8)), O(r'e^{8}', exp(8))],
  r"$f'(x)=a^{1-x^2}\cdot\ln a\cdot(-2x)$ ، وعند $x=1$: $a^{0}=1$ و $-2(1)=-2$" "\n"
  r"$-2\ln a=-8 \Rightarrow \ln a=4 \Rightarrow a=e^{4}$",
  truth=lambda: exp(solve(diff(exp(LNA13*(1-x**2)), x).subs(x, 1)+8, LNA13)[0]), tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [l4a] E (expected; WB u3-l4 #1), template 2026 #16: x^4 y^4 = 16, dy/dx as an expression (the other form of the code; published: at a point, x^3 y^3 = 125
# at (1, 5), x^2 y^2 = 225 at (-5, 3)); options = sign x ratio y/x vs x/y
Q('f13q16', U3[4], 'easy',
  F(r"إذا كان: $«0»=16$ ، فإنّ $\dfrac{dy}{dx}$ هي:", (r'x^{4}y^{4}', x**4*y**4)),
  [O(r'-\frac{y}{x}', -y/x), O(r'\frac{y}{x}', y/x), O(r'-\frac{x}{y}', -x/y), O(r'\frac{x}{y}', x/y)],
  r"باشتقاق الطرفين بقاعدة الضرب: $4x^3y^4+x^4\cdot4y^3\dfrac{dy}{dx}=0$" "\n"
  r"$\dfrac{dy}{dx}=-\dfrac{4x^3y^4}{4x^4y^3}=-\dfrac{y}{x}$",
  truth=idiff(x**4*y**4-16, y, x), tag='المشتقة بالاشتقاق الضمني'),
# [l4f] E (expected; WB u3-l4 #15), template 2025s #7: the first-quadrant point of x^2 + 9y^2 = 45 with slope -1/6 (published: x^2 + 3y^2 = 28 with -2/3,
# x^2 + 4y^2 = 52 with -3/4); options = points: the other lattice point (6, 1) (slope taken as -y/x), the coordinates swapped, x^2 = 9 read as x = 9 (y = 6)
Q('f13q17', U3[4], 'medium',
  F(r"إحداثيا النقطة الواقعة في الربع الأول على منحنى العلاقة: $«0»=45$ ، التي يكون عندها ميل المماس $-\frac{1}{6}$ ، هما:", (r'x^{2}+9y^{2}', x**2+9*y**2)),
  [O(r'(3,\ 2)', Tuple(3, 2), 'tuple'), O(r'(6,\ 1)', Tuple(6, 1), 'tuple'), O(r'(2,\ 3)', Tuple(2, 3), 'tuple'), O(r'(9,\ 6)', Tuple(9, 6), 'tuple')],
  r"$2x+18y\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{x}{9y}=-\dfrac16 \Rightarrow 6x=9y \Rightarrow y=\dfrac{2x}{3}$" "\n"
  r"بالتعويض: $x^2+9\cdot\dfrac{4x^2}{9}=5x^2=45 \Rightarrow x=3$ (الربع الأول) ، $y=2$",
  truth=lambda: [Tuple(*s_) for s_ in solve([x**2+9*y**2-45, idiff(x**2+9*y**2-45, y, x)+R(1, 6)], [x, y]) if s_[0] > 0 and s_[1] > 0][0],
  tag='مماس منحنى علاقة ضمنية'),
# [l5a] E (expected; WB u3-l5 #3), template 2024 #12 (update the dimension after a given time, then the rate): a spherical weather balloon filled with gas at
# 4 pi m^3/min from empty, dr/dt after 9 min (r = 3 m; published: a helium balloon at 12 pi cm^3/s after 24 s); options = 2 x 2: the factor 4 of 4 pi r^2
# kept/lost x r^2 vs r
Q('f13q18', U3[5], 'medium',
  r"يُضَخّ الغاز في بالون أرصاد جوية كروي الشكل بمعدّل ثابت $4\pi\ \text{m}^3\text{/min}$ ، وكان البالون فارغًا عند بدء الضخّ. معدّل تغيّر طول نصف قطر البالون بعد $9\ \text{min}$ من بدء الضخّ هو:",
  [O(r'\frac{1}{9}', R(1, 9), units='m/min'), O(r'\frac{4}{9}', R(4, 9), units='m/min'), O(r'\frac{1}{3}', R(1, 3), units='m/min'), O(r'\frac{4}{3}', R(4, 3), units='m/min')],
  r"بعد $9\ \text{min}$: $V=4\pi\times9=36\pi$ ، و $\frac43\pi r^3=36\pi \Rightarrow r^3=27 \Rightarrow r=3\ \text{m}$" "\n"
  r"$\dfrac{dV}{dt}=4\pi r^2\dfrac{dr}{dt} \Rightarrow 4\pi=4\pi(9)\dfrac{dr}{dt} \Rightarrow \dfrac{dr}{dt}=\dfrac19\ \text{m/min}$",
  truth=lambda: (lambda r0: 4*pi/diff(R(4, 3)*pi*X**3, X).subs(X, r0))([r_ for r_ in solve(R(4, 3)*pi*X**3-4*pi*9, X) if r_.is_real][0]),
  tag='معدلات مرتبطة: كرة'),
# ---------------- unit 4
# [11n] 2026 #19: use 2, the third quadrant: z = a - 3i with a < 0 and |z| = 2 sqrt3 -> trig form (the imaginary part given; the published third-quadrant uses
# give the real part: -3 + bi, -4 sqrt3 + ib); options = sign of the angle (b < 0 ignored: 2pi/3) x reference angle (pi/6 from tan^-1(|a|/|b|))
Q('f13q19', U4[1], 'medium',
  r"إذا كان: $z=a-3i$ ، حيث $a<0$ ، وكان: $|z|=2\sqrt{3}$ ، فإنّ الصورة المثلثية للعدد المركّب $z$ هي:",
  [O(trig(r'2\sqrt{3}', r'-\frac{2\pi}{3}'), pol(2*sqrt(3), -2*P/3)), O(trig(r'2\sqrt{3}', r'\frac{2\pi}{3}'), pol(2*sqrt(3), 2*P/3)),
   O(trig(r'2\sqrt{3}', r'-\frac{5\pi}{6}'), pol(2*sqrt(3), -5*P/6)), O(trig(r'2\sqrt{3}', r'\frac{5\pi}{6}'), pol(2*sqrt(3), 5*P/6))],
  r"$|z|^2=a^2+9=12 \Rightarrow a^2=3 \Rightarrow a=-\sqrt3$ (لأن $a<0$)، فـ $z=-\sqrt3-3i$ في الربع الثالث" "\n"
  r"$\tan\alpha=\dfrac{3}{\sqrt3}=\sqrt3 \Rightarrow \alpha=\frac{\pi}{3}$ ، و $\text{Arg}(z)=-\pi+\frac{\pi}{3}=-\frac{2\pi}{3}$",
  truth=lambda: [r_ for r_ in solve(X**2+9-12, X) if r_ < 0][0]-3*I, tag='الصورة المثلثية بشروط', lead=NOTE_I(19, 25)),
# [11o] 2026 #24: use 2, two numbers in the first and second quadrants: z1 = 2 + 2 sqrt3 i (pi/3), z2 = -3 + 3i (3pi/4) -> 5pi/12 (the published 2nd/1st pair:
# -2 + 2i and 3 + sqrt3 i -> 7pi/12); options = the reference angles added (7pi/12), the reference angles subtracted (pi/12), Arg z2 alone (3pi/4, as the
# model's |Arg z| alone)
Q('f13q20', U4[1], 'medium',
  r"إذا كان: $z_1=2+2\sqrt{3}\,i$ ، $z_2=-3+3i$ ، فإنّ قياس الزاوية الصغرى المحصورة بين $z_1$ و $z_2$ هو:",
  [O(r'\frac{5\pi}{12}', 5*P/12), O(r'\frac{7\pi}{12}', 7*P/12), O(r'\frac{\pi}{12}', P/12), O(r'\frac{3\pi}{4}', 3*P/4)],
  r"$\text{Arg}(z_1)=\frac{\pi}{3}$ (الربع الأول) ، $\text{Arg}(z_2)=\pi-\frac{\pi}{4}=\frac{3\pi}{4}$ (الربع الثاني)" "\n"
  r"الزاوية الصغرى: $\frac{3\pi}{4}-\frac{\pi}{3}=\frac{9\pi-4\pi}{12}=\frac{5\pi}{12}$ (وهي أقل من $\pi$)",
  truth=smaller_angle(2+2*sqrt(3)*I, -3+3*I), tag='الزاوية بين عددين مركبين'),
# [12F] 2024 #21 (z^2 - w^2: the square of a complex number): first item of the shared stem, w^2 (form 2 of the second set's ten pairs); options = real part
# (i^2 = -1 vs +1: -5 vs 13) x sign of the imaginary part (the middle term 2(2)(-3i) taken as +12i)
Q('f13q21', U4[2], 'easy',
  r"ناتج $w^{2}$ هو:",
  [O('-5-12i', -5-12*I), O('13-12i', 13-12*I), O('-5+12i', -5+12*I), O('13+12i', 13+12*I)],
  r"$w^2=(2-3i)^2=4-12i+9i^2=4-12i-9=-5-12i$",
  truth=expand((2-3*I)**2), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=5+i$ ، $w=2-3i$", 21, 22)),
# [12F] 2026 #21 (an operation on the shared z, w; 2025s #19 for a quotient): second item of the shared stem, z/(1 + i) (form 2); options = real part
# (i^2 = -1 vs +1 in the numerator: 3 vs 2) x the denominator 2 divided out or forgotten (3 - 2i vs 6 - 4i)
Q('f13q22', U4[2], 'medium',
  r"ناتج $\dfrac{z}{1+i}$ بالصورة القياسية هو:",
  [O('3-2i', 3-2*I), O('2-2i', 2-2*I), O('6-4i', 6-4*I), O('4-4i', 4-4*I)],
  r"نضرب البسط والمقام في مرافق المقام $(1-i)$: $\dfrac{(5+i)(1-i)}{(1+i)(1-i)}=\dfrac{5-5i+i-i^2}{1-i^2}$" "\n"
  r"$\dfrac{5-4i+1}{2}=\dfrac{6-4i}{2}=3-2i$",
  truth=simplify((5+I)/(1+I)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12k] 2026 #22: use 1, a quotient with b in both parts made real, (b - 50i)/(2 - bi) (the minus in both parts; published: (b + 16i)/(1 + bi), (64 + bi)/(b + i),
# (a + 8i)/(2 + ai), (-9 + bi)/(1 + bi) imaginary, (b + 18i)(2 - bi)); options = +- list (the root forgotten: 100; the 2 of 2(-50i) dropped: b^2 = 50;
# the root taken twice: sqrt10)
Q('f13q23', U4[2], 'medium',
  F(r"إذا كان: $z=«0»$ ، فإنّ القيمتين المُمكنتين للثابت $b$ اللتين تجعلان $z$ عددًا حقيقيًّا هما:", (r'\dfrac{b-50i}{2-bi}', (b-50*I)/(2-b*I))),
  [O(r'\pm 10', S_(10, -10), 'set'), O(r'\pm 100', S_(100, -100), 'set'), O(r'\pm 5\sqrt{2}', S_(5*sqrt(2), -5*sqrt(2)), 'set'),
   O(r'\pm\sqrt{10}', S_(sqrt(10), -sqrt(10)), 'set')],
  r"نضرب في مرافق المقام: $(b-50i)(2+bi)=2b+b^2i-100i-50bi^2=52b+(b^2-100)i$" "\n" r"حقيقي: $b^2-100=0 \Rightarrow b=\pm10$",
  truth=lambda: FiniteSet(*solve(im(expand((X-50*I)*(2+X*I))), X)), tag='قيمة ثابت تجعل العدد حقيقيًا أو تخيليًا'),
# [12a2] 2024 #22: (a - i)/(1 - 2i) = b + 3i with real a, b -> a (cross-multiply, equate the parts; published: (a - 4i)/(1 + 2i) = b - 2i, (a + 5i)/(2 + i) = b + 3i,
# (a - 8i)/(1 - 3i) = b + i); options = list of actual mistakes (i^2 = +1: -4; b given instead of a: 2; the factor (1 - 2i) multiplied as (1 + 2i): -8)
Q('f13q24', U4[2], 'medium',
  r"إذا كان: $\dfrac{a-i}{1-2i}=b+3i$ ، حيث $a$ و $b$ ثابتان حقيقيان، فإنّ قيمة الثابت $a$ هي:",
  [O('8', 8), O('-4', -4), O('2', 2), O('-8', -8)],
  r"بالضرب التبادلي: $a-i=(b+3i)(1-2i)=b-2bi+3i-6i^2=(b+6)+(3-2b)i$" "\n"
  r"الجزء التخيلي: $3-2b=-1 \Rightarrow b=2$ ، والجزء الحقيقي: $a=b+6=8$",
  truth=lambda: solve([re(expand(X-I-(Y+3*I)*(1-2*I))), im(expand(X-I-(Y+3*I)*(1-2*I)))], [X, Y])[X], tag='تساوي عددين مركبين'),
# [13f] 2026 #25: use 1, a disc centred at a real point (|z + 1| <= 3, solid) cut by a wedge from the origin: the lower wedge from -3pi/4 to -pi/4, the ray at -pi/4
# dashed (published wedge vertices: -2 with the disc at O, -i, -1 + i, 1 - i; none from O); options = centre sign of the disc x which ray is strict
IndexQ('f13q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z+1|\le3$ ، $-\frac{3\pi}{4}\le\text{Arg}(z)<-\frac{\pi}{4}$', R13_25),
   T(r'$|z+1|\le3$ ، $-\frac{3\pi}{4}<\text{Arg}(z)\le-\frac{\pi}{4}$', both(disk(C13_25, 3), sector(0j, -3*math.pi/4, -math.pi/4, lo_open=True))),
   T(r'$|z-1|\le3$ ، $-\frac{3\pi}{4}\le\text{Arg}(z)<-\frac{\pi}{4}$', both(disk(-C13_25, 3), sector(0j, -3*math.pi/4, -math.pi/4, hi_open=True))),
   T(r'$|z-1|\le3$ ، $-\frac{3\pi}{4}<\text{Arg}(z)\le-\frac{\pi}{4}$', both(disk(-C13_25, 3), sector(0j, -3*math.pi/4, -math.pi/4, lo_open=True)))],
  r"الدائرة متصلة، مركزها $(-1,0)$ أي العدد $-1$ ونصف قطرها $3$: $|z+1|\le3$" "\n"
  r"الشعاعان يبدآن من نقطة الأصل: $\text{Arg}(z)$ ؛ الأيسر ($-\frac{3\pi}{4}$) متصل: $-\frac{3\pi}{4}\le$ ، والأيمن ($-\frac{\pi}{4}$) متقطّع: $<-\frac{\pi}{4}$",
  truth=region_truth(R13_25, PR13_25, 5), figure=figure('f13q25', fig_region2(R13_25, PR13_25, 5), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
