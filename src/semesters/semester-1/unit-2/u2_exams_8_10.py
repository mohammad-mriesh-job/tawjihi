"""Unit-2 exams 8-10 (imported by u2.py). Every item names its model in the comment above it: 2026 = the 2008-generation
paper; 2026r = 2026 repeaters; 2025/2024/2023 = summer paper 1; 2025s/2024s = supplementary; E = expected (a 2008-book skill the
ministry has not asked yet; WB = exercise-book exercise), written with a ministry template, no harder than the ministry items of its lesson."""
from s1_helpers import *
from s1_helpers import _sketch


def _same_in_first_quadrant(expr_a, expr_b):
    """expr_a = expr_b at points of (0, pi/2), where every ratio is positive (the parser reads ln|u| as ln u, so the check stays where u > 0)."""
    return all(abs(N((expr_a - expr_b).subs(x, R(j_, 9)))) < 1e-12 for j_ in range(1, 14))


# ============================================================== Exam 8
E8 = [
# [i3] E (expected; WB u2-l1 #2), template 2026 #6: 1/(1 - cos 3x) + 1/(1 + cos 3x) -> 2 csc^2 3x (the book has x; not the sin version m8q7);
# options = factor 2 (numerators added) x csc vs sec (1 - cos^2 = sin^2, not cos^2)
Q('u2e8q1', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{1}{1-\cos 3x}+\frac{1}{1+\cos 3x}', 1/(1-cos(3*x))+1/(1+cos(3*x)))),
  [O(r'2\csc^{2}3x', 2*csc(3*x)**2), O(r'\csc^{2}3x', csc(3*x)**2), O(r'2\sec^{2}3x', 2*sec(3*x)**2), O(r'\sec^{2}3x', sec(3*x)**2)],
  r"بتوحيد المقامين: $\dfrac{(1+\cos3x)+(1-\cos3x)}{(1-\cos3x)(1+\cos3x)}=\dfrac{2}{1-\cos^23x}$" "\n"
  r"$1-\cos^23x=\sin^23x$ ، إذن المقدار $\dfrac{2}{\sin^23x}=2\csc^23x$",
  truth=1/(1-cos(3*x))+1/(1+cos(3*x))),
# [i4] E (expected; WB u2-l1 #1), template 2026 #6: common factor, sin^3 x + sin x cos^2 x -> sin x (the book has cos^3 x + sin^2 x cos x);
# options = double or not x function (2 sin x = sin^2 x and cos^2 x each taken as 1; cos x = wrong common factor; 2 cos x completes the grid, as in the model)
Q('u2e8q2', U2[1], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\sin^{3}x+\sin x\cos^{2}x', sin(x)**3+sin(x)*cos(x)**2)),
  [O(r'\sin x', sin(x)), O(r'\cos x', cos(x)), O(r'2\sin x', 2*sin(x)), O(r'2\cos x', 2*cos(x))],
  r"بإخراج العامل المشترك: $\sin x\left(\sin^2x+\cos^2x\right)$" "\n"
  r"$\sin^2x+\cos^2x=1$ ، فيبقى $\sin x$",
  truth=sin(x)**3+sin(x)*cos(x)**2),
# [i10] E (expected), template 2026 #4: cos(A + B) from sin A = 40/41 (2nd quadrant) and cos B = 3/5 (4th quadrant);
# options = sign x one sign slip (-133 = both quadrant signs lost; 187 = cos A taken positive; -187 = plus between the terms, as in cos(A - B))
Q('u2e8q3', U2[1], 'medium',
  r"إذا كان: $\sin A=\frac{40}{41}$ ، $\frac{\pi}{2}<A<\pi$ ، و $\cos B=\frac{3}{5}$ ، $\frac{3\pi}{2}<B<2\pi$ ، فإنّ قيمة $\cos(A+B)$ تساوي:",
  [O(r'\frac{133}{205}', R(133, 205)), O(r'-\frac{133}{205}', -R(133, 205)), O(r'\frac{187}{205}', R(187, 205)), O(r'-\frac{187}{205}', -R(187, 205))],
  r"$\cos A=-\frac{9}{41}$ (الربع الثاني: جيب التمام سالب) ، و $\sin B=-\frac{4}{5}$ (الربع الرابع: الجيب سالب)" "\n"
  r"$\cos(A+B)=\cos A\cos B-\sin A\sin B=-\frac{27}{205}+\frac{160}{205}=\frac{133}{205}$",
  truth=cos((pi-asin(R(40, 41)))+(2*pi-acos(R(3, 5))))),
# [i13] E (expected; WB u2-l1 #8), template 2026 #6: ln|1 + sin x| + ln|1 - sin x| -> 2 ln|cos x| (the book has cos, here sin);
# options = factor 2 (power law) x cos vs sin (1 - sin^2 = cos^2)
IndexQ('u2e8q4', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\ln|1+\sin x|+\ln|1-\sin x|', log(1+sin(x))+log(1-sin(x)))),
  [O(r'2\ln|\cos x|', 2*log(cos(x))), O(r'\ln|\cos x|', log(cos(x))), O(r'2\ln|\sin x|', 2*log(sin(x))), O(r'\ln|\sin x|', log(sin(x)))],
  r"مجموع لوغاريتمين: $\ln\left|(1+\sin x)(1-\sin x)\right|=\ln\left|1-\sin^2x\right|=\ln\left|\cos^2x\right|$" "\n"
  r"قانون القوة: $\ln\left|\cos^2x\right|=2\ln|\cos x|$",
  truth=lambda vals: only(vals, lambda v_: _same_in_first_quadrant(log(1+sin(x))+log(1-sin(x)), v_))),
# [d1] 2026 #4: tan(theta/2) from cos theta = -8/17, theta in the 3rd quadrant; options = sign (quadrant of theta/2) x reciprocal
Q('u2e8q5', U2[2], 'medium',
  r"إذا كان: $\pi<\theta<\frac{3\pi}{2}$ ، $\cos\theta=-\frac{8}{17}$ ، فإنّ قيمة $\tan\frac{\theta}{2}$ تساوي:",
  [O(r'-\frac{5}{3}', -R(5, 3)), O(r'\frac{5}{3}', R(5, 3)), O(r'-\frac{3}{5}', -R(3, 5)), O(r'\frac{3}{5}', R(3, 5))],
  r"$\frac{\pi}{2}<\frac{\theta}{2}<\frac{3\pi}{4}$ (الربع الثاني) فالظل سالب" "\n"
  r"$\tan\frac{\theta}{2}=-\sqrt{\dfrac{1-\cos\theta}{1+\cos\theta}}=-\sqrt{\dfrac{25/17}{9/17}}=-\sqrt{\dfrac{25}{9}}=-\dfrac53$",
  truth=tan((pi+acos(R(8, 17)))/2)),
# [d6] E (expected; WB u2-l2 #3), template 2026 #5: the inverted half-angle fraction, sin 8x/(1 - cos 8x) -> cot 4x (the other use of the code has (1 - cos)/sin);
# options = angle halved or not x tan/cot (fraction inverted)
Q('u2e8q6', U2[2], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{\sin 8x}{1-\cos 8x}', sin(8*x)/(1-cos(8*x)))),
  [O(r'\cot 4x', cot(4*x)), O(r'\tan 4x', tan(4*x)), O(r'\cot 8x', cot(8*x)), O(r'\tan 8x', tan(8*x))],
  r"$\sin8x=2\sin4x\cos4x$ ، و $1-\cos8x=2\sin^24x$" "\n"
  r"$\dfrac{2\sin4x\cos4x}{2\sin^24x}=\dfrac{\cos4x}{\sin4x}=\cot4x$",
  truth=sin(8*x)/(1-cos(8*x))),
# [d8] E (expected; WB u2-l2 #7-9), template 2026 #4: half-angle exact value, sin 195 deg is the sin of half of 390 deg (an angle beyond one turn, as tan 202.5 deg in the book);
# options = sign (3rd quadrant) x nested surd (1 - cos vs 1 + cos)
Q('u2e8q7', U2[2], 'medium',
  r"القيمة الدقيقة لـ $\sin195^\circ$ هي:",
  [O(r'-\frac{\sqrt{2-\sqrt{3}}}{2}', -sqrt(2-sqrt(3))/2), O(r'\frac{\sqrt{2-\sqrt{3}}}{2}', sqrt(2-sqrt(3))/2),
   O(r'-\frac{\sqrt{2+\sqrt{3}}}{2}', -sqrt(2+sqrt(3))/2), O(r'\frac{\sqrt{2+\sqrt{3}}}{2}', sqrt(2+sqrt(3))/2)],
  r"$195^\circ$ نصف الزاوية $390^\circ$ ، وهي في الربع الثالث فجيبها سالب، و $\cos390^\circ=\cos30^\circ=\frac{\sqrt3}{2}$" "\n"
  r"$\sin195^\circ=-\sqrt{\dfrac{1-\cos390^\circ}{2}}=-\sqrt{\dfrac{2-\sqrt3}{4}}=-\dfrac{\sqrt{2-\sqrt3}}{2}$",
  truth=sin(deg(195))),
# [d9] E (expected; WB u2-l2 #10), template 2026 #5: product to sum with the factor 2, 2 sin 105 sin 45 = cos 60 - cos 150;
# options = sign (cos 150 negative) x factor 1/2 kept or cancelled by the 2
Q('u2e8q8', U2[2], 'medium',
  r"قيمة المقدار: $2\sin105^\circ\sin45^\circ$ هي:",
  [O(r'\frac{1+\sqrt{3}}{2}', (1+sqrt(3))/2), O(r'\frac{1-\sqrt{3}}{2}', (1-sqrt(3))/2), O(r'\frac{1+\sqrt{3}}{4}', (1+sqrt(3))/4), O(r'\frac{1-\sqrt{3}}{4}', (1-sqrt(3))/4)],
  r"$2\sin A\sin B=\cos(A-B)-\cos(A+B)$" "\n"
  r"$\cos60^\circ-\cos150^\circ=\frac12+\frac{\sqrt3}{2}=\frac{1+\sqrt3}{2}$",
  truth=2*sin(deg(105))*sin(deg(45))),
# [e4] E (expected; WB u2-l3 #4), template 2026 #8: cos^2 x = 3 sin^2 x -> tan^2 x = 1/3 in (0, pi) (the book has 3 cos^2 x = sin^2 x in [0, 2 pi));
# options = ratio inverted or not x negative root kept or lost (the lost root leaves the angles with positive tan, the second one outside the interval)
Q('u2e8q9', U2[3], 'easy',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $(0,\,\pi)$ هي:", (r'\cos^{2}x', cos(x)**2), (r'3\sin^{2}x', 3*sin(x)**2)),
  [O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{7\pi}{6}'), S_(P/6, 7*P/6), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{4\pi}{3}'), S_(P/3, 4*P/3), 'set')],
  r"بالقسمة على $\cos^2x$: $1=3\tan^2x$ ، أي $\tan^2x=\frac13$ ، و $\tan x=\pm\frac{1}{\sqrt3}$" "\n"
  r"في الفترة $(0,\pi)$: $x=\frac{\pi}{6}$ (الظل موجب) ، و $x=\frac{5\pi}{6}$ (الظل سالب)",
  truth=lambda: sols(cos(x)**2-3*sin(x)**2, 0, pi, closed_lo=False)),
# [e5] E (expected; WB u2-l3 #5), template 2026 #8: the number of solutions of sqrt3 sin 3x - cos 3x = 0 in (0, pi) -> tan 3x = 1/sqrt3 with 0 < 3x < 3 pi;
# options = small integers (1 = interval not tripled; 2 = one full turn only; 6 = two solutions per turn times 3)
Q('u2e8q10', U2[3], 'medium',
  F(r"عدد حلول المعادلة: $«0»=0$ في الفترة $(0,\,\pi)$ هو:", (r'\sqrt{3}\sin 3x-\cos 3x', sqrt(3)*sin(3*x)-cos(3*x))),
  [O('3', 3), O('1', 1), O('2', 2), O('6', 6)],
  r"بالقسمة على $\cos3x$: $\tan3x=\frac{1}{\sqrt3}$ ، و $0<3x<3\pi$" "\n"
  r"$3x=\frac{\pi}{6},\ \frac{7\pi}{6},\ \frac{13\pi}{6}$ ، إذن للمعادلة $3$ حلول",
  truth=lambda: len(sols(sqrt(3)*sin(3*x)-cos(3*x), 0, pi, closed_lo=False))),
# [e17] E (expected), template 2026 #7: the number of solutions of sin x tan x = sin x in [0, 2 pi), factor (do not divide);
# options = small integers (2 = divided by sin x; 3 = one angle of tan x = 1 only; 5 = x = 2 pi counted)
Q('u2e8q11', U2[3], 'easy',
  F(r"عدد حلول المعادلة: $«0»=«1»$ في الفترة $[0,\,2\pi)$ هو:", (r'\sin x\tan x', sin(x)*tan(x)), (r'\sin x', sin(x))),
  [O('4', 4), O('2', 2), O('3', 3), O('5', 5)],
  r"$\sin x\tan x-\sin x=0$ ، أي $\sin x(\tan x-1)=0$" "\n"
  r"$\sin x=0 \Rightarrow x=0,\ \pi$ ، و $\tan x=1 \Rightarrow x=\frac{\pi}{4},\ \frac{5\pi}{4}$ ، فللمعادلة $4$ حلول",
  truth=lambda: len(sols(sin(x)*tan(x)-sin(x), 0, 2*pi))),
# [e24] E (expected), template 2026 #8: sec x = 4 cos x -> cos^2 x = 1/4 -> cos x = +-1/2 in [0, 2 pi) (not m4q9);
# options = both signs kept or not x reference angle (pi/3 for cos 1/2, pi/6 as for sin 1/2)
Q('u2e8q12', U2[3], 'easy',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $[0,\,2\pi)$ هي:", (r'\sec x', sec(x)), (r'4\cos x', 4*cos(x))),
  [O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}', r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 2*P/3, 4*P/3, 5*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 5*P/3), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}', r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 5*P/6, 7*P/6, 11*P/6), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 11*P/6), 'set')],
  r"$\dfrac{1}{\cos x}=4\cos x$ ، أي $\cos^2x=\frac14$ ، و $\cos x=\pm\frac12$" "\n"
  r"$x=\frac{\pi}{3},\ \frac{2\pi}{3},\ \frac{4\pi}{3},\ \frac{5\pi}{3}$",
  truth=lambda: sols(sec(x)-4*cos(x), 0, 2*pi)),
]


# ============================================================== Exam 9
E9 = [
# [i2] 2026 #6: which is equivalent to cos x + cos x tan^2 x (quotient identity -> common denominator -> Pythagorean -> reciprocal);
# options = reciprocal vs double x function (2 cos x = tan^2 x taken as 1; 2 sin x completes the grid, as in the model)
Q('u2e9q1', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\cos x+\cos x\tan^{2}x', cos(x)+cos(x)*tan(x)**2)),
  [O(r'\sec x', sec(x)), O(r'\csc x', csc(x)), O(r'2\cos x', 2*cos(x)), O(r'2\sin x', 2*sin(x))],
  r"$\cos x\tan^2x=\cos x\cdot\dfrac{\sin^2x}{\cos^2x}=\dfrac{\sin^2x}{\cos x}$" "\n"
  r"$\cos x+\dfrac{\sin^2x}{\cos x}=\dfrac{\cos^2x+\sin^2x}{\cos x}=\dfrac{1}{\cos x}=\sec x$",
  truth=cos(x)+cos(x)*tan(x)**2),
# [i6] E (expected; WB u2-l1 #6), template 2026 #5: factor a quadratic in sin x in numerator and denominator, (3 sin^2 x + 2 sin x - 1)/(sin x + 1)^2 -> (3 sin x - 1)/(sin x + 1);
# options = sign inside the numerator's factor x fraction inverted
Q('u2e9q2', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{3\sin^{2}x+2\sin x-1}{\sin^{2}x+2\sin x+1}', (3*sin(x)**2+2*sin(x)-1)/(sin(x)**2+2*sin(x)+1))),
  [O(r'\frac{3\sin x-1}{\sin x+1}', (3*sin(x)-1)/(sin(x)+1)), O(r'\frac{3\sin x+1}{\sin x+1}', (3*sin(x)+1)/(sin(x)+1)),
   O(r'\frac{\sin x+1}{3\sin x-1}', (sin(x)+1)/(3*sin(x)-1)), O(r'\frac{\sin x+1}{3\sin x+1}', (sin(x)+1)/(3*sin(x)+1))],
  r"البسط: $(3\sin x-1)(\sin x+1)$ ، والمقام: $(\sin x+1)^2$" "\n"
  r"بالاختصار على $\sin x+1$: $\dfrac{3\sin x-1}{\sin x+1}$",
  truth=(3*sin(x)**2+2*sin(x)-1)/(sin(x)**2+2*sin(x)+1)),
# [i7] E (expected; WB u2-l1 #11), template 2026 #5: exact value of sin 345 deg = sin(300 + 45) by the sum formula (the book has sin 105 deg);
# options = order of the surds x sign (sqrt6 - sqrt2 = final sign lost; sqrt6 + sqrt2 = sin 300 taken positive; -(sqrt6 + sqrt2) = cos 300 taken negative)
Q('u2e9q3', U2[1], 'easy',
  r"القيمة الدقيقة لـ $\sin345^\circ$ هي:",
  [O(r'\frac{\sqrt{2}-\sqrt{6}}{4}', (sqrt(2)-sqrt(6))/4), O(r'\frac{\sqrt{6}-\sqrt{2}}{4}', (sqrt(6)-sqrt(2))/4),
   O(r'\frac{\sqrt{6}+\sqrt{2}}{4}', (sqrt(6)+sqrt(2))/4), O(r'-\frac{\sqrt{6}+\sqrt{2}}{4}', -(sqrt(6)+sqrt(2))/4)],
  r"$\sin345^\circ=\sin(300^\circ+45^\circ)=\sin300^\circ\cos45^\circ+\cos300^\circ\sin45^\circ$" "\n"
  r"$\left(-\frac{\sqrt3}{2}\right)\frac{\sqrt2}{2}+\frac12\cdot\frac{\sqrt2}{2}=-\frac{\sqrt6}{4}+\frac{\sqrt2}{4}=\frac{\sqrt2-\sqrt6}{4}$",
  truth=sin(deg(345))),
# [i9] E (expected), template 2026 #4: tan(pi/4 - x) from tan x = 2 (second use; the first use, u2e5q3, gives tan A and tan B);
# options = order of the subtraction (sign) x difference vs sum formula (reciprocal)
Q('u2e9q4', U2[1], 'medium',
  r"إذا كان: $\tan x=2$ ، فإنّ قيمة $\tan\left(\frac{\pi}{4}-x\right)$ هي:",
  [O(r'-\frac{1}{3}', -R(1, 3)), O(r'\frac{1}{3}', R(1, 3)), O('-3', -3), O('3', 3)],
  r"$\tan\left(\frac{\pi}{4}-x\right)=\dfrac{\tan\frac{\pi}{4}-\tan x}{1+\tan\frac{\pi}{4}\tan x}=\dfrac{1-2}{1+2}=-\dfrac13$",
  truth=tan(pi/4-atan(2))),
# [d5] E (expected; WB u2-l2 #2), template 2026 #5: simplest form 2 tan 5x/(1 - tan^2 5x) -> tan 10x (first wave: 2 sin cos);
# options = angle doubled or not x function (sin = mixed with 2 sin A cos A)
Q('u2e9q5', U2[2], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{2\tan 5x}{1-\tan^{2}5x}', 2*tan(5*x)/(1-tan(5*x)**2))),
  [O(r'\tan 10x', tan(10*x)), O(r'\tan 5x', tan(5*x)), O(r'\sin 10x', sin(10*x)), O(r'\sin 5x', sin(5*x))],
  r"$\dfrac{2\tan A}{1-\tan^2A}=\tan2A$ ، ومع $A=5x$: $\dfrac{2\tan5x}{1-\tan^25x}=\tan10x$",
  truth=2*tan(5*x)/(1-tan(5*x)**2)),
# [d6] E (expected; WB u2-l2 #3), template 2026 #5: (1 - cos 6x)/sin 6x -> tan 3x (the book's form; the other use, u2e8q6, has the inverted fraction);
# options = angle halved or not x tan/cot (fraction inverted)
Q('u2e9q6', U2[2], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{1-\cos 6x}{\sin 6x}', (1-cos(6*x))/sin(6*x))),
  [O(r'\tan 3x', tan(3*x)), O(r'\cot 3x', cot(3*x)), O(r'\tan 6x', tan(6*x)), O(r'\cot 6x', cot(6*x))],
  r"$1-\cos6x=2\sin^23x$ ، و $\sin6x=2\sin3x\cos3x$" "\n"
  r"$\dfrac{2\sin^23x}{2\sin3x\cos3x}=\dfrac{\sin3x}{\cos3x}=\tan3x$",
  truth=(1-cos(6*x))/sin(6*x)),
# [d7] E (expected; WB u2-l2 #6), template 2026 #5: cos^2 165 - sin^2 165 = cos 330 (first wave: sin a cos a); options = sign (quadrant of 2a) x cos 2a vs sin 2a
Q('u2e9q7', U2[2], 'easy',
  r"قيمة المقدار: $\cos^{2}165^\circ-\sin^{2}165^\circ$ هي:",
  [O(r'\frac{\sqrt{3}}{2}', sqrt(3)/2), O(r'-\frac{\sqrt{3}}{2}', -sqrt(3)/2), O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{1}{2}', R(1, 2))],
  r"$\cos^2A-\sin^2A=\cos2A$ ، ومع $A=165^\circ$: $\cos330^\circ$" "\n"
  r"$330^\circ$ في الربع الرابع وزاوية إسنادها $30^\circ$ ، إذن $\cos330^\circ=\frac{\sqrt3}{2}$",
  truth=cos(deg(165))**2-sin(deg(165))**2),
# [d13] E (expected; WB u2-l2 #19), template 2026 #5: exact value of cos 195 - cos 75 by sum to product = -2 sin 135 sin 60 (first wave: the quotient form; not m9q8);
# options = sign (the minus of the formula) x factor 2 of the formula
Q('u2e9q8', U2[2], 'medium',
  r"قيمة المقدار: $\cos195^\circ-\cos75^\circ$ هي:",
  [O(r'-\frac{\sqrt{6}}{2}', -sqrt(6)/2), O(r'\frac{\sqrt{6}}{2}', sqrt(6)/2), O(r'-\frac{\sqrt{6}}{4}', -sqrt(6)/4), O(r'\frac{\sqrt{6}}{4}', sqrt(6)/4)],
  r"$\cos A-\cos B=-2\sin\dfrac{A+B}{2}\sin\dfrac{A-B}{2}$" "\n"
  r"$-2\sin135^\circ\sin60^\circ=-2\cdot\frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2}=-\frac{\sqrt6}{2}$",
  truth=cos(deg(195))-cos(deg(75))),
# [e2] 2026 #8: 4 cos x - sqrt2 csc x = 0 -> sin 2x = +sqrt2/2 on (pi, 2 pi); options = halved or not x interval doubled or not
Q('u2e9q9', U2[3], 'hard',
  F(r"حُلول المعادلة: $«0»=0$ في الفترة $(\pi,\,2\pi)$ هي:", (r'4\cos x-\sqrt{2}\csc x', 4*cos(x)-sqrt(2)*csc(x))),
  [O(st(r'\frac{9\pi}{8}', r'\frac{11\pi}{8}'), S_(9*P/8, 11*P/8), 'set'), O(st(r'\frac{\pi}{8}', r'\frac{3\pi}{8}'), S_(P/8, 3*P/8), 'set'),
   O(st(r'\frac{9\pi}{4}', r'\frac{11\pi}{4}'), S_(9*P/4, 11*P/4), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{3\pi}{4}'), S_(P/4, 3*P/4), 'set')],
  r"نضرب في $\sin x\ne0$: $4\sin x\cos x=\sqrt2$ ، أي $2\sin2x=\sqrt2$ ، و $\sin2x=\frac{\sqrt2}{2}$" "\n"
  r"$x\in(\pi,2\pi)$ تعني $2x\in(2\pi,4\pi)$: $2x=\frac{9\pi}{4},\ \frac{11\pi}{4}$ ، إذن $x=\frac{9\pi}{8},\ \frac{11\pi}{8}$",
  truth=lambda: sols(4*cos(x)-sqrt(2)*csc(x), pi, 2*pi, closed_lo=False)),
# [e6] E (expected; WB u2-l3 #6), template 2026 #8: half angle with cos, 2 cos(x/2) - sqrt3 = 0 in [0, 2 pi) (the other use, u2e10q10, has tan; not m1q10, m3q10);
# options = doubled or not x extra solution outside the interval
Q('u2e9q10', U2[3], 'easy',
  F(r"مجموعة حلّ المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هي:", (r'2\cos\frac{x}{2}-\sqrt{3}', 2*cos(x/2)-sqrt(3))),
  [O(st(r'\frac{\pi}{3}'), S_(P/3), 'set'), O(st(r'\frac{\pi}{6}'), S_(P/6), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{11\pi}{3}'), S_(P/3, 11*P/3), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 11*P/6), 'set')],
  r"$\cos\frac{x}{2}=\frac{\sqrt3}{2}$ ، و $0\le\frac{x}{2}<\pi$" "\n"
  r"في هذه الفترة $\frac{x}{2}=\frac{\pi}{6}$ فقط، إذن $x=\frac{\pi}{3}$",
  truth=lambda: sols(2*cos(x/2)-sqrt(3), 0, 2*pi)),
# [e8] E (expected; WB u2-l3 #8), template 2026 #7: 3 sec^2 x + 5 sec x = 2 -> (3 sec x - 1)(sec x + 2) = 0, sec x = 1/3 rejected (|sec x| >= 1);
# options = sign of the accepted root x quadrants of cos vs quadrants of sin (sec read like csc)
Q('u2e9q11', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=2$ في الفترة $[0,\,2\pi)$ هي:", (r'3\sec^{2}x+5\sec x', 3*sec(x)**2+5*sec(x))),
  [O(st(r'\frac{2\pi}{3}', r'\frac{4\pi}{3}'), S_(2*P/3, 4*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 5*P/3), 'set'),
   O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set')],
  r"$3\sec^2x+5\sec x-2=0$ ، أي $(3\sec x-1)(\sec x+2)=0$" "\n"
  r"$\sec x=\frac13$ مرفوض لأنّ $|\sec x|\ge1$ ، و $\sec x=-2$ تعني $\cos x=-\frac12$ ، إذن $x=\frac{2\pi}{3},\ \frac{4\pi}{3}$",
  truth=lambda: sols(3*sec(x)**2+5*sec(x)-2, 0, 2*pi)),
# [e12] E (expected; WB u2-l3 #12), template 2026 #5: sin(x + pi/6) + sin(x - pi/6) = sqrt3/2 -> sqrt3 sin x = sqrt3/2 (the book has pi/4 and 1);
# options = surviving function (sin vs cos) x coefficient (2 cos pi/6 vs 2 sin pi/6)
Q('u2e9q12', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=\frac{\sqrt{3}}{2}$ في الفترة $[0,\,2\pi)$ هي:", (r'\sin\left(x+\frac{\pi}{6}\right)+\sin\left(x-\frac{\pi}{6}\right)', sin(x+pi/6)+sin(x-pi/6))),
  [O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 11*P/6), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 5*P/3), 'set')],
  r"بالفكّ: $\left(\frac{\sqrt3}{2}\sin x+\frac12\cos x\right)+\left(\frac{\sqrt3}{2}\sin x-\frac12\cos x\right)=\sqrt3\sin x$" "\n"
  r"$\sqrt3\sin x=\frac{\sqrt3}{2}$ ، أي $\sin x=\frac12$ ، إذن $x=\frac{\pi}{6},\ \frac{5\pi}{6}$",
  truth=lambda: sols(sin(x+pi/6)+sin(x-pi/6)-sqrt(3)/2, 0, 2*pi)),
]


# ============================================================== Exam 10
def fig_cos_tan():
    """y = cos x and y = tan x on a window wider than [0, 2 pi), as in WB u2-l3 #15 (u2e10q12): three intersections, the third after 2 pi."""
    def draw(fig, ax):
        axes_style(ax, (-1.95, 7.5), (-1.45, 1.6), grid=True)
        xs_ = np.linspace(-np.pi/2, 9*np.pi/4, 500)
        ax.plot(xs_, np.cos(xs_), color='#1f5fbf', lw=2)
        for lo_, hi_ in ((-np.pi/2, np.pi/2), (np.pi/2, 3*np.pi/2), (3*np.pi/2, 9*np.pi/4)):
            ts_ = np.linspace(lo_ + 1e-3, hi_ - 1e-3, 400)
            ys_ = np.tan(ts_)
            ax.plot(ts_[np.abs(ys_) <= 1.4], ys_[np.abs(ys_) <= 1.4], color='#d04a1a', lw=2)
        ax.set_xticks([j_*np.pi/2 for j_ in (-1, 1, 2, 3, 4)])
        ax.set_xticklabels([r'$-\frac{\pi}{2}$', r'$\frac{\pi}{2}$', r'$\pi$', r'$\frac{3\pi}{2}$', r'$2\pi$'])
        ax.set_yticks([-1, -0.5, 0.5, 1])
        ax.set_yticklabels([r'$-1$', '', '', r'$1$'])      # the labels of +-1/2 would sit on the tan curve; the grid lines stay
        ax.tick_params(labelsize=9)
        ax.text(3.2, -1.32, r'$y=\cos x$', color='#1f5fbf', fontsize=11)
        ax.text(5.15, 1.22, r'$y=\tan x$', color='#d04a1a', fontsize=11)
    return draw


E10 = [
# [i1] 2026 #5: simplest form of sin(x + pi/3) - (1/2) sin x (sum formula + exact values, the sin x terms cancel, cos x survives; not m1q6, m6q6, m9q6, m7q6);
# options = coefficient (sin pi/3 vs cos pi/3) x surviving function (cos vs sin)
Q('u2e10q1', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\sin\left(x+\frac{\pi}{3}\right)-\frac{1}{2}\sin x', sin(x+pi/3)-sin(x)/2)),
  [O(r'\frac{\sqrt{3}}{2}\cos x', sqrt(3)/2*cos(x)), O(r'\frac{1}{2}\cos x', cos(x)/2), O(r'\frac{\sqrt{3}}{2}\sin x', sqrt(3)/2*sin(x)), O(r'\frac{1}{2}\sin x', sin(x)/2)],
  r"$\sin\left(x+\frac{\pi}{3}\right)=\sin x\cos\frac{\pi}{3}+\cos x\sin\frac{\pi}{3}=\frac12\sin x+\frac{\sqrt3}{2}\cos x$" "\n"
  r"بطرح $\frac12\sin x$ يبقى $\frac{\sqrt3}{2}\cos x$",
  truth=sin(x+pi/3)-sin(x)/2),
# [i3] E (expected; WB u2-l1 #2), template 2026 #6: fractions with the same numerator, cos x/(1 - sin x) + cos x/(1 + sin x) -> 2 sec x (the other use, u2e8q1, has numerator 1 and a squared answer);
# options = factor 2 (numerators added) x sec vs csc
Q('u2e10q2', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\cos x}{1-\sin x}+\frac{\cos x}{1+\sin x}', cos(x)/(1-sin(x))+cos(x)/(1+sin(x)))),
  [O(r'2\sec x', 2*sec(x)), O(r'\sec x', sec(x)), O(r'2\csc x', 2*csc(x)), O(r'\csc x', csc(x))],
  r"بتوحيد المقامين: $\dfrac{\cos x(1+\sin x)+\cos x(1-\sin x)}{(1-\sin x)(1+\sin x)}=\dfrac{2\cos x}{1-\sin^2x}$" "\n"
  r"$1-\sin^2x=\cos^2x$ ، إذن المقدار $\dfrac{2\cos x}{\cos^2x}=\dfrac{2}{\cos x}=2\sec x$",
  truth=cos(x)/(1-sin(x))+cos(x)/(1+sin(x))),
# [i7] E (expected; WB u2-l1 #12), template 2026 #5: exact value of tan(11 pi/12) = tan(2 pi/3 + pi/4) by the sum formula (the book has tan(19 pi/12); the other uses are cos 165 deg and sin 345 deg);
# options = order of the surds x sign (2 - sqrt3 = final sign lost; -2 - sqrt3 = tan(2 pi/3) taken positive; 2 + sqrt3 = both)
Q('u2e10q3', U2[1], 'easy',
  F(r"القيمة الدقيقة لـ $«0»$ هي:", (r'\tan\frac{11\pi}{12}', tan(11*pi/12))),
  [O(r'\sqrt{3}-2', sqrt(3)-2), O(r'2-\sqrt{3}', 2-sqrt(3)), O(r'-2-\sqrt{3}', -2-sqrt(3)), O(r'2+\sqrt{3}', 2+sqrt(3))],
  r"$\frac{11\pi}{12}=\frac{2\pi}{3}+\frac{\pi}{4}$ ، إذن $\tan\frac{11\pi}{12}=\dfrac{\tan\frac{2\pi}{3}+\tan\frac{\pi}{4}}{1-\tan\frac{2\pi}{3}\tan\frac{\pi}{4}}=\dfrac{1-\sqrt3}{1+\sqrt3}$" "\n"
  r"بضرب البسط والمقام في $1-\sqrt3$: $\dfrac{4-2\sqrt3}{-2}=\sqrt3-2$",
  truth=tan(11*pi/12)),
# [i14] E (expected), template 2026 #5: related angle and even function, cos(pi - x) + 3 cos(-x) -> 2 cos x (not m6q7, m8q6);
# options = the two sign decisions (4 cos x = cos(pi - x) taken +cos x; -4 cos x = cos(-x) taken -cos x; -2 cos x = both)
Q('u2e10q4', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\cos(\pi-x)+3\cos(-x)', cos(pi-x)+3*cos(-x))),
  [O(r'2\cos x', 2*cos(x)), O(r'4\cos x', 4*cos(x)), O(r'-4\cos x', -4*cos(x)), O(r'-2\cos x', -2*cos(x))],
  r"$\cos(\pi-x)=-\cos x$ ، و $\cos(-x)=\cos x$ لأنّ جيب التمام اقتران زوجي" "\n"
  r"$-\cos x+3\cos x=2\cos x$",
  truth=cos(pi-x)+3*cos(-x)),
# [d2] 2026 #4: sin(theta/2) from cos theta = 7/8, theta in the 4th quadrant (first wave: cos(theta/2)); options = sign (quadrant of theta/2) x sin/cos formula (1 - cos vs 1 + cos)
Q('u2e10q5', U2[2], 'medium',
  r"إذا كان: $\frac{3\pi}{2}<\theta<2\pi$ ، $\cos\theta=\frac{7}{8}$ ، فإنّ قيمة $\sin\frac{\theta}{2}$ تساوي:",
  [O(r'\frac{1}{4}', R(1, 4)), O(r'-\frac{1}{4}', -R(1, 4)), O(r'\frac{\sqrt{15}}{4}', sqrt(15)/4), O(r'-\frac{\sqrt{15}}{4}', -sqrt(15)/4)],
  r"$\frac{3\pi}{4}<\frac{\theta}{2}<\pi$ (الربع الثاني) فالجيب موجب" "\n"
  r"$\sin\frac{\theta}{2}=\sqrt{\dfrac{1-\cos\theta}{2}}=\sqrt{\dfrac{1/8}{2}}=\sqrt{\dfrac{1}{16}}=\dfrac14$",
  truth=sin((2*pi-acos(R(7, 8)))/2)),
# [d3] E (expected), template 2026 #4: cos 2 theta from tan theta = -1/4, 4th quadrant (first wave: sin 2 theta from sin theta); options = sign x cos 2 theta vs sin 2 theta
Q('u2e10q6', U2[2], 'medium',
  r"إذا كان: $\tan\theta=-\frac{1}{4}$ ، $\frac{3\pi}{2}<\theta<2\pi$ ، فإنّ قيمة $\cos2\theta$ هي:",
  [O(r'\frac{15}{17}', R(15, 17)), O(r'-\frac{15}{17}', -R(15, 17)), O(r'-\frac{8}{17}', -R(8, 17)), O(r'\frac{8}{17}', R(8, 17))],
  r"$\sec^2\theta=1+\tan^2\theta=\frac{17}{16}$ ، إذن $\cos^2\theta=\frac{16}{17}$" "\n"
  r"$\cos2\theta=2\cos^2\theta-1=\frac{32}{17}-1=\frac{15}{17}$",
  truth=cos(2*(2*pi-atan(R(1, 4))))),
# [d7] E (expected; WB u2-l2 #4), template 2026 #5: exact value of 2 tan 105/(1 - tan^2 105) = tan 210 (first wave: sin a cos a; the other use, u2e9q7, has cos^2 a - sin^2 a);
# options = sign (quadrant of 2a) x reference angle (1/sqrt3 vs sqrt3)
Q('u2e10q7', U2[2], 'easy',
  r"قيمة المقدار: $\dfrac{2\tan105^\circ}{1-\tan^{2}105^\circ}$ هي:",
  [O(r'\frac{1}{\sqrt{3}}', 1/sqrt(3)), O(r'-\frac{1}{\sqrt{3}}', -1/sqrt(3)), O(r'\sqrt{3}', sqrt(3)), O(r'-\sqrt{3}', -sqrt(3))],
  r"$\dfrac{2\tan A}{1-\tan^2A}=\tan2A$ ، ومع $A=105^\circ$: $\tan210^\circ$" "\n"
  r"$210^\circ$ في الربع الثالث وزاوية إسنادها $30^\circ$ ، إذن $\tan210^\circ=\tan30^\circ=\frac{1}{\sqrt3}$",
  truth=2*tan(deg(105))/(1-tan(deg(105))**2)),
# [d12] E (expected; WB u2-l2 #18), template 2026 #6: (cot 3x - tan 3x)/(cot 3x + tan 3x) -> cos 6x (the book has theta); options = angle doubled or not x cos/sin
Q('u2e10q8', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\cot 3x-\tan 3x}{\cot 3x+\tan 3x}', (cot(3*x)-tan(3*x))/(cot(3*x)+tan(3*x)))),
  [O(r'\cos 6x', cos(6*x)), O(r'\sin 6x', sin(6*x)), O(r'\cos 3x', cos(3*x)), O(r'\sin 3x', sin(3*x))],
  r"نضرب البسط والمقام في $\sin3x\cos3x$: $\dfrac{\cos^23x-\sin^23x}{\cos^23x+\sin^23x}$" "\n"
  r"المقام $1$ ، والبسط $\cos6x$ ، إذن المقدار $\cos6x$",
  truth=(cot(3*x)-tan(3*x))/(cot(3*x)+tan(3*x))),
# [e1] 2026 #7: quadratic in sin x, (sin x - 3)(sin x + 1) = 0, sin x = 3 rejected; options = the four quadrantal angles
Q('u2e10q9', U2[3], 'easy',
  F(r"حلّ المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هو:", (r'\sin^{2}x-2\sin x-3', sin(x)**2-2*sin(x)-3)),
  [O(st(r'\frac{3\pi}{2}'), S_(3*P/2), 'set'), O(st(r'\frac{\pi}{2}'), S_(P/2), 'set'), O(st(r'\pi'), S_(P), 'set'), O(st('0'), S_(0), 'set')],
  r"$(\sin x-3)(\sin x+1)=0$ ، و $\sin x=3$ مرفوض لأنّ $-1\le\sin x\le1$" "\n"
  r"$\sin x=-1$ ، إذن $x=\frac{3\pi}{2}$",
  truth=lambda: sols(sin(x)**2-2*sin(x)-3, 0, 2*pi)),
# [e6] E (expected; WB u2-l3 #6), template 2026 #8: sqrt3 tan(x/2) + 1 = 0 in [0, 2 pi) (the book has - 1; the other use, u2e9q10, has cos; not m1q10, m3q10);
# options = doubled or not x extra solution outside the interval
Q('u2e10q10', U2[3], 'easy',
  F(r"مجموعة حلّ المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هي:", (r'\sqrt{3}\tan\frac{x}{2}+1', sqrt(3)*tan(x/2)+1)),
  [O(st(r'\frac{5\pi}{3}'), S_(5*P/3), 'set'), O(st(r'\frac{5\pi}{6}'), S_(5*P/6), 'set'),
   O(st(r'\frac{5\pi}{3}', r'\frac{11\pi}{3}'), S_(5*P/3, 11*P/3), 'set'), O(st(r'\frac{5\pi}{6}', r'\frac{11\pi}{6}'), S_(5*P/6, 11*P/6), 'set')],
  r"$\tan\frac{x}{2}=-\frac{1}{\sqrt3}$ ، و $0\le\frac{x}{2}<\pi$" "\n"
  r"في هذه الفترة $\frac{x}{2}=\frac{5\pi}{6}$ فقط، إذن $x=\frac{5\pi}{3}$",
  truth=lambda: sols(sqrt(3)*tan(x/2)+1, 0, 2*pi)),
# [e11] E (expected; WB u2-l3 #11), template 2026 #8: grouping, 4 sin x cos x + 2 sqrt3 sin x - 2 cos x - sqrt3 = 0 -> (2 sin x - 1)(2 cos x + sqrt3) = 0 (the book has - 2 sqrt3 and + sqrt3);
# options = solution sets: sign of the root of the first factor x sign of the root of the second factor
Q('u2e10q11', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هي:", (r'4\sin x\cos x+2\sqrt{3}\sin x-2\cos x-\sqrt{3}', 4*sin(x)*cos(x)+2*sqrt(3)*sin(x)-2*cos(x)-sqrt(3))),
  [O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}', r'\frac{7\pi}{6}'), S_(P/6, 5*P/6, 7*P/6), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 5*P/6, 11*P/6), 'set'),
   O(st(r'\frac{5\pi}{6}', r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(5*P/6, 7*P/6, 11*P/6), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 7*P/6, 11*P/6), 'set')],
  r"بالتجميع: $2\sin x(2\cos x+\sqrt3)-(2\cos x+\sqrt3)=0$ ، أي $(2\sin x-1)(2\cos x+\sqrt3)=0$" "\n"
  r"$\sin x=\frac12$ تعطي $x=\frac{\pi}{6},\ \frac{5\pi}{6}$ ، و $\cos x=-\frac{\sqrt3}{2}$ تعطي $x=\frac{5\pi}{6},\ \frac{7\pi}{6}$" "\n"
  r"الحلول: $x=\frac{\pi}{6},\ \frac{5\pi}{6},\ \frac{7\pi}{6}$",
  truth=lambda: sols(4*sin(x)*cos(x)+2*sqrt(3)*sin(x)-2*cos(x)-sqrt(3), 0, 2*pi)),
# [e16] E (expected; WB u2-l3 #15), template 2026 #14 (figure): the curves y = cos x and y = tan x (first use; the second use, u2e6q11, has y = sin x and a line), the window also shows an intersection after 2 pi;
# options = small integers (1 = first quadrant only; 3 = the point outside the interval counted; 4 = one per quadrant)
Q('u2e10q12', U2[3], 'easy',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $y=\cos x$ و $y=\tan x$ . عدد حلول المعادلة: $\cos x=\tan x$ في الفترة $[0,\,2\pi)$ هو:",
  [O('2', 2), O('1', 1), O('3', 3), O('4', 4)],
  r"الحلول هي الإحداثيات $x$ لنقاط تقاطع المنحنيين، وفي الفترة $[0,2\pi)$ نقطتان: واحدة في الربع الأول، وواحدة في الربع الثاني." "\n"
  r"أما نقطة التقاطع الثالثة في الشكل فبعد $2\pi$ ، أي خارج الفترة.",
  truth=lambda: len(sols(cos(x)-tan(x), 0, 2*pi)), figure=figure('u2e10q12', fig_cos_tan(), 4.2, 2.8)),
]

EXAMS_8_10 = [('الاختبار الثامن', E8), ('الاختبار التاسع', E9), ('الاختبار العاشر', E10)]
