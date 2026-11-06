"""Unit-2 exams 4-7 (imported by u2.py). Every item names its model in the comment above it: 2026 = the 2008-generation
paper; 2026r = 2026 repeaters; 2025/2024/2023 = summer paper 1; 2025s/2024s = supplementary; E = expected (a 2008-book skill the
ministry has not asked yet; WB = exercise-book exercise), written with a ministry template, no harder than the ministry items of its lesson."""
from s1_helpers import *
from s1_helpers import _sketch

# ============================================================== Exam 4
E4 = [
# [i1] 2026 #5: simplest form of sin(x + pi/6) - (1/2) cos x (sum formula + exact values, the cos x terms cancel);
# options = coefficient (cos pi/6 vs sin pi/6) x surviving function (sin vs cos)
Q('u2e4q1', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\sin\left(x+\frac{\pi}{6}\right)-\frac{1}{2}\cos x', sin(x+pi/6)-cos(x)/2)),
  [O(r'\frac{\sqrt{3}}{2}\sin x', sqrt(3)/2*sin(x)), O(r'\frac{1}{2}\sin x', sin(x)/2),
   O(r'\frac{\sqrt{3}}{2}\cos x', sqrt(3)/2*cos(x)), O(r'\frac{1}{2}\cos x', cos(x)/2)],
  r"$\sin\left(x+\frac{\pi}{6}\right)=\sin x\cos\frac{\pi}{6}+\cos x\sin\frac{\pi}{6}=\frac{\sqrt3}{2}\sin x+\frac12\cos x$" "\n"
  r"بطرح $\frac12\cos x$ يبقى $\frac{\sqrt3}{2}\sin x$",
  truth=sin(x+pi/6)-cos(x)/2),
# [i2] 2026 #6: which is equivalent to cos x/tan x + sin x (quotient identity -> common denominator -> Pythagorean -> reciprocal);
# options = reciprocal vs double x function (2 sin x = tan x inverted; 2 cos x completes the grid, as in the model)
Q('u2e4q2', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\cos x}{\tan x}+\sin x', cos(x)/tan(x)+sin(x))),
  [O(r'\csc x', csc(x)), O(r'\sec x', sec(x)), O(r'2\sin x', 2*sin(x)), O(r'2\cos x', 2*cos(x))],
  r"$\dfrac{\cos x}{\tan x}=\cos x\cdot\dfrac{\cos x}{\sin x}=\dfrac{\cos^2x}{\sin x}$" "\n"
  r"$\dfrac{\cos^2x}{\sin x}+\sin x=\dfrac{\cos^2x+\sin^2x}{\sin x}=\dfrac{1}{\sin x}=\csc x$",
  truth=cos(x)/tan(x)+sin(x)),
# [i8] E (expected; WB u2-l1 #13), template 2026 #5: sin 97.5 cos 37.5 - cos 97.5 sin 37.5 compressed into sin 60 deg;
# options = difference vs sum of the angles x sign
Q('u2e4q3', U2[1], 'easy',
  r"قيمة المقدار: $\sin97.5^\circ\cos37.5^\circ-\cos97.5^\circ\sin37.5^\circ$ هي:",
  [O(r'\frac{\sqrt{3}}{2}', sqrt(3)/2), O(r'-\frac{\sqrt{3}}{2}', -sqrt(3)/2), O(r'\frac{\sqrt{2}}{2}', sqrt(2)/2), O(r'-\frac{\sqrt{2}}{2}', -sqrt(2)/2)],
  r"المقدار على صورة $\sin(A-B)$ ، حيث $A=97.5^\circ$ و $B=37.5^\circ$" "\n"
  r"$\sin(97.5^\circ-37.5^\circ)=\sin60^\circ=\frac{\sqrt3}{2}$",
  truth=sin(deg(R(195, 2)))*cos(deg(R(75, 2)))-cos(deg(R(195, 2)))*sin(deg(R(75, 2)))),
# [i10] E (expected), template 2026 #4: sin(A - B) from cos A = 5/13 (4th quadrant) and sin B = 7/25 (2nd quadrant);
# options = sign x one sign slip (253 = sin(A - B); 323 = plus between the two terms, or one ratio with the wrong sign)
Q('u2e4q4', U2[1], 'medium',
  r"إذا كان: $\cos A=\frac{5}{13}$ ، $\frac{3\pi}{2}<A<2\pi$ ، و $\sin B=\frac{7}{25}$ ، $\frac{\pi}{2}<B<\pi$ ، فإنّ قيمة $\sin(A-B)$ تساوي:",
  [O(r'\frac{253}{325}', R(253, 325)), O(r'-\frac{253}{325}', -R(253, 325)), O(r'\frac{323}{325}', R(323, 325)), O(r'-\frac{323}{325}', -R(323, 325))],
  r"$\sin A=-\frac{12}{13}$ (الربع الرابع: الجيب سالب) ، و $\cos B=-\frac{24}{25}$ (الربع الثاني: جيب التمام سالب)" "\n"
  r"$\sin(A-B)=\sin A\cos B-\cos A\sin B=\frac{288}{325}-\frac{35}{325}=\frac{253}{325}$",
  truth=sin((2*pi-acos(R(5, 13)))-(pi-asin(R(7, 25))))),
# [d1] 2026 #4: tan(theta/2) from cos theta = -5/7, theta in the 2nd quadrant; options = sign (quadrant of theta/2) x reciprocal
Q('u2e4q5', U2[2], 'medium',
  r"إذا كان: $\frac{\pi}{2}<\theta<\pi$ ، $\cos\theta=-\frac{5}{7}$ ، فإنّ قيمة $\tan\frac{\theta}{2}$ تساوي:",
  [O(r'\sqrt{6}', sqrt(6)), O(r'-\sqrt{6}', -sqrt(6)), O(r'\frac{1}{\sqrt{6}}', 1/sqrt(6)), O(r'-\frac{1}{\sqrt{6}}', -1/sqrt(6))],
  r"$\frac{\pi}{4}<\frac{\theta}{2}<\frac{\pi}{2}$ (الربع الأول) فالظل موجب" "\n"
  r"$\tan\frac{\theta}{2}=\sqrt{\dfrac{1-\cos\theta}{1+\cos\theta}}=\sqrt{\dfrac{12/7}{2/7}}=\sqrt6$",
  truth=tan((pi-acos(R(5, 7)))/2)),
# [d8] E (expected; WB u2-l2 #7-9), template 2026 #4: half-angle exact value, cos(5 pi/8) is the cos of half of 5 pi/4;
# options = sign (2nd quadrant) x nested surd (sign of cos 5 pi/4)
Q('u2e4q6', U2[2], 'medium',
  F(r"القيمة الدقيقة لـ $«0»$ هي:", (r'\cos\frac{5\pi}{8}', cos(5*pi/8))),
  [O(r'-\frac{\sqrt{2-\sqrt{2}}}{2}', -sqrt(2-sqrt(2))/2), O(r'\frac{\sqrt{2-\sqrt{2}}}{2}', sqrt(2-sqrt(2))/2),
   O(r'-\frac{\sqrt{2+\sqrt{2}}}{2}', -sqrt(2+sqrt(2))/2), O(r'\frac{\sqrt{2+\sqrt{2}}}{2}', sqrt(2+sqrt(2))/2)],
  r"$\frac{5\pi}{8}$ نصف الزاوية $\frac{5\pi}{4}$ ، وهي في الربع الثاني فجيب تمامها سالب، و $\cos\frac{5\pi}{4}=-\frac{\sqrt2}{2}$" "\n"
  r"$\cos\frac{5\pi}{8}=-\sqrt{\dfrac{1+\cos\frac{5\pi}{4}}{2}}=-\sqrt{\dfrac{2-\sqrt2}{4}}=-\dfrac{\sqrt{2-\sqrt2}}{2}$",
  truth=cos(5*pi/8)),
# [d13] E (expected; WB u2-l2 #19), template 2026 #6: sin 8x/(sin 5x + sin 3x) -> cos 4x/cos x (sum to product, then double angle);
# options = fraction inverted x sin/cos swapped in the sum-to-product formula
Q('u2e4q7', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\sin 8x}{\sin 5x+\sin 3x}', sin(8*x)/(sin(5*x)+sin(3*x)))),
  [O(r'\frac{\cos 4x}{\cos x}', cos(4*x)/cos(x)), O(r'\frac{\cos x}{\cos 4x}', cos(x)/cos(4*x)),
   O(r'\frac{\sin 4x}{\sin x}', sin(4*x)/sin(x)), O(r'\frac{\sin x}{\sin 4x}', sin(x)/sin(4*x))],
  r"المقام: $\sin5x+\sin3x=2\sin4x\cos x$ ، والبسط: $\sin8x=2\sin4x\cos4x$" "\n"
  r"بالاختصار: $\dfrac{2\sin4x\cos4x}{2\sin4x\cos x}=\dfrac{\cos4x}{\cos x}$",
  truth=sin(8*x)/(sin(5*x)+sin(3*x))),
# [d15] E (expected), template 2026 #6: power reduction, sin^2 5x in terms of cos 10x; options = sign (sin vs cos formula) x angle coefficient (doubled or not)
Q('u2e4q8', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\sin^{2}5x', sin(5*x)**2)),
  [O(r'\frac{1-\cos 10x}{2}', (1-cos(10*x))/2), O(r'\frac{1+\cos 10x}{2}', (1+cos(10*x))/2),
   O(r'\frac{1-\cos 5x}{2}', (1-cos(5*x))/2), O(r'\frac{1+\cos 5x}{2}', (1+cos(5*x))/2)],
  r"$\sin^2A=\dfrac{1-\cos2A}{2}$ ، ومع $A=5x$: $\sin^25x=\dfrac{1-\cos10x}{2}$",
  truth=sin(5*x)**2),
# [e1] 2026 #7: quadratic in sin x, (sin x + 4)(sin x - 1) = 0, sin x = -4 rejected; options = the four quadrantal angles
Q('u2e4q9', U2[3], 'easy',
  F(r"حلّ المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هو:", (r'\sin^{2}x+3\sin x-4', sin(x)**2+3*sin(x)-4)),
  [O(st(r'\frac{\pi}{2}'), S_(P/2), 'set'), O(st(r'\frac{3\pi}{2}'), S_(3*P/2), 'set'), O(st('0'), S_(0), 'set'), O(st(r'\pi'), S_(P), 'set')],
  r"$(\sin x+4)(\sin x-1)=0$ ، و $\sin x=-4$ مرفوض لأنّ $-1\le\sin x\le1$" "\n"
  r"$\sin x=1 \Rightarrow x=\frac{\pi}{2}$",
  truth=lambda: sols(sin(x)**2+3*sin(x)-4, 0, 2*pi)),
# [e5] E (expected; WB u2-l3 #5), template 2026 #8: sin 3x + sqrt3 cos 3x = 0 -> tan 3x = -sqrt3 in (0, 2 pi/3);
# options = divided by 3 or not x sign of tan 3x
Q('u2e4q10', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $\left(0,\,\frac{2\pi}{3}\right)$ هي:", (r'\sin 3x+\sqrt{3}\cos 3x', sin(3*x)+sqrt(3)*cos(3*x))),
  [O(st(r'\frac{2\pi}{9}', r'\frac{5\pi}{9}'), S_(2*P/9, 5*P/9), 'set'), O(st(r'\frac{2\pi}{3}', r'\frac{5\pi}{3}'), S_(2*P/3, 5*P/3), 'set'),
   O(st(r'\frac{\pi}{9}', r'\frac{4\pi}{9}'), S_(P/9, 4*P/9), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{4\pi}{3}'), S_(P/3, 4*P/3), 'set')],
  r"بالقسمة على $\cos3x$: $\tan3x=-\sqrt3$ ، و $0<3x<2\pi$" "\n"
  r"$3x=\frac{2\pi}{3},\ \frac{5\pi}{3} \Rightarrow x=\frac{2\pi}{9},\ \frac{5\pi}{9}$",
  truth=lambda: sols(sin(3*x)+sqrt(3)*cos(3*x), 0, 2*pi/3, closed_lo=False)),
# [e17] E (expected), template 2026 #8: sum of the solutions of sqrt3 tan x - 1 = 0 in [0, 2 pi);
# options = which pair of quadrants is added (Q1 + Q3 correct; Q1 + Q2 as for sin; Q1 + Q4 as for cos; Q2 + Q4 sign slip)
Q('u2e4q11', U2[3], 'easy',
  F(r"مجموع حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هو:", (r'\sqrt{3}\tan x-1', sqrt(3)*tan(x)-1)),
  [O(r'\frac{4\pi}{3}', 4*P/3), O(r'\pi', P), O(r'2\pi', 2*P), O(r'\frac{8\pi}{3}', 8*P/3)],
  r"$\tan x=\frac{1}{\sqrt3} \Rightarrow x=\frac{\pi}{6}$ أو $x=\frac{7\pi}{6}$" "\n"
  r"المجموع: $\frac{\pi}{6}+\frac{7\pi}{6}=\frac{8\pi}{6}=\frac{4\pi}{3}$",
  truth=lambda: sum(sols(sqrt(3)*tan(x)-1, 0, 2*pi))),
# [e22] E (expected), template 2026 #7: cos 2x - 5 sin x = 3, (2 sin x + 1)(sin x + 2) = 0, sin x = -2 rejected;
# options = sign of sin x x quadrants of sin vs quadrants of cos
Q('u2e4q12', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=3$ في الفترة $[0,\,2\pi)$ هي:", (r'\cos 2x-5\sin x', cos(2*x)-5*sin(x))),
  [O(st(r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(7*P/6, 11*P/6), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'),
   O(st(r'\frac{5\pi}{6}', r'\frac{7\pi}{6}'), S_(5*P/6, 7*P/6), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 11*P/6), 'set')],
  r"$\cos2x=1-2\sin^2x$ ، فتصبح المعادلة: $2\sin^2x+5\sin x+2=0$ ، أي $(2\sin x+1)(\sin x+2)=0$" "\n"
  r"$\sin x=-2$ مرفوض، و $\sin x=-\frac12 \Rightarrow x=\frac{7\pi}{6},\ \frac{11\pi}{6}$",
  truth=lambda: sols(cos(2*x)-5*sin(x)-3, 0, 2*pi)),
]


# ============================================================== Exam 5
def fig_iso75():
    """isosceles triangle, equal sides 10 cm, base angles 75 deg, altitude h and half base b (u2e5q7; WB u2-l2 #13-14)."""
    def draw(fig, ax):
        Arc_ = __import__('matplotlib.patches', fromlist=['Arc']).Arc
        _sketch(fig, ax)
        a_, th_ = 10, math.radians(75)
        b_, h_ = a_*math.cos(th_), a_*math.sin(th_)
        ax.fill([-b_, b_, 0], [0, 0, h_], color='#dbe9f8')
        ax.plot([-b_, b_, 0, -b_], [0, 0, h_, 0], color='#333333', lw=1.6)
        ax.plot([0, 0], [0, h_], color='#555555', lw=1, ls='--')
        ax.plot([0.45, 0.45, 0], [0, 0.45, 0.45], color='#555555', lw=0.9)
        ax.add_patch(Arc_((b_, 0), 2.0, 2.0, theta1=105, theta2=180, color='#d04a1a', lw=1.2))
        ax.text(b_ - 1.75, 0.3, r'$75^\circ$', fontsize=10, color='#d04a1a')
        ax.text(-b_/2 - 2.75, h_/2 - 0.1, r'$10\ \mathrm{cm}$', fontsize=10)
        ax.text(b_/2 + 0.45, h_/2 - 0.1, r'$10\ \mathrm{cm}$', fontsize=10)
        ax.text(0.2, h_*0.55, r'$h$', fontsize=12, color='#1f5fbf')
        ax.text(-b_/2 - 0.2, -0.95, r'$b$', fontsize=12, color='#1f5fbf')
        ax.set_xlim(-5.6, 5.6); ax.set_ylim(-1.3, h_ + 0.4)
    return draw


E5 = [
# [i2] 2026 #6: which is equivalent to sec x - sin x tan x (quotient identity -> common denominator -> Pythagorean -> one function, here cos x);
# options = tan x inverted or not (sec x - cos x = sin x tan x) x result inverted or not (the reciprocal: sec x, csc x cot x)
Q('u2e5q1', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\sec x-\sin x\tan x', sec(x)-sin(x)*tan(x))),
  [O(r'\cos x', cos(x)), O(r'\sec x', sec(x)), O(r'\sin x\tan x', sin(x)*tan(x)), O(r'\csc x\cot x', csc(x)*cot(x))],
  r"$\sin x\tan x=\sin x\cdot\dfrac{\sin x}{\cos x}=\dfrac{\sin^2x}{\cos x}$" "\n"
  r"$\dfrac{1}{\cos x}-\dfrac{\sin^2x}{\cos x}=\dfrac{1-\sin^2x}{\cos x}=\dfrac{\cos^2x}{\cos x}=\cos x$",
  truth=sec(x)-sin(x)*tan(x)),
# [i5] E (expected; WB u2-l1 #3), template 2026 #5: (csc^2 x - 1)/csc^2 x -> cos^2 x (the book has sec, here csc);
# options = function (cos vs sin) x reciprocal or not (sin^2 x = the "1 -" forgotten, sec^2 x = fraction inverted, csc^2 x completes the grid)
Q('u2e5q2', U2[1], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{\csc^{2}x-1}{\csc^{2}x}', (csc(x)**2-1)/csc(x)**2)),
  [O(r'\cos^{2}x', cos(x)**2), O(r'\sin^{2}x', sin(x)**2), O(r'\sec^{2}x', sec(x)**2), O(r'\csc^{2}x', csc(x)**2)],
  r"$\dfrac{\csc^2x-1}{\csc^2x}=1-\dfrac{1}{\csc^2x}=1-\sin^2x=\cos^2x$",
  truth=(csc(x)**2-1)/csc(x)**2),
# [i9] E (expected), template 2026 #4: tan(A + B) from tan A = 3, tan B = 1/2 (first use: the two values given);
# options = sign in the numerator x sign in the denominator (-7 correct, 7/5 denominator 1 + tan tan, -5 numerator tan - tan, 1 = tan(A - B))
Q('u2e5q3', U2[1], 'medium',
  r"إذا كان: $\tan A=3$ ، $\tan B=\frac{1}{2}$ ، فإنّ قيمة $\tan(A+B)$ هي:",
  [O('-7', -7), O(r'\frac{7}{5}', R(7, 5)), O('-5', -5), O('1', 1)],
  r"$\tan(A+B)=\dfrac{\tan A+\tan B}{1-\tan A\tan B}=\dfrac{3+\frac12}{1-\frac32}=\dfrac{\frac72}{-\frac12}=-7$",
  truth=tan(atan(3)+atan(R(1, 2)))),
# [i17] E (expected), template 2026 #4: sec theta from tan theta = -12/5, 2nd quadrant (Pythagorean 1 + tan^2 = sec^2);
# options = sign x reciprocal
Q('u2e5q4', U2[1], 'easy',
  r"إذا كان: $\tan\theta=-\frac{12}{5}$ ، $\frac{\pi}{2}<\theta<\pi$ ، فإنّ قيمة $\sec\theta$ هي:",
  [O(r'-\frac{13}{5}', -R(13, 5)), O(r'\frac{13}{5}', R(13, 5)), O(r'-\frac{5}{13}', -R(5, 13)), O(r'\frac{5}{13}', R(5, 13))],
  r"$\sec^2\theta=1+\tan^2\theta=1+\frac{144}{25}=\frac{169}{25}$ ، و $\theta$ في الربع الثاني فالقاطع سالب" "\n"
  r"$\sec\theta=-\frac{13}{5}$",
  truth=sec(pi-atan(R(12, 5)))),
# [d5] E (expected; WB u2-l2 #1), template 2026 #5: simplest form 2 sin 5x cos 5x -> sin 10x; options = angle doubled or not x function
Q('u2e5q5', U2[2], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'2\sin 5x\cos 5x', 2*sin(5*x)*cos(5*x))),
  [O(r'\sin 10x', sin(10*x)), O(r'\sin 5x', sin(5*x)), O(r'\cos 10x', cos(10*x)), O(r'\cos 5x', cos(5*x))],
  r"$2\sin A\cos A=\sin2A$ ، ومع $A=5x$: $2\sin5x\cos5x=\sin10x$",
  truth=2*sin(5*x)*cos(5*x)),
# [d9] E (expected; WB u2-l2 #10-12), template 2026 #5: product to sum, sin 82.5 sin 37.5 = (1/2)(cos 45 - cos 120);
# options = sign (cos 120 negative) x factor 1/2
Q('u2e5q6', U2[2], 'medium',
  r"قيمة المقدار: $\sin82.5^\circ\sin37.5^\circ$ هي:",
  [O(r'\frac{\sqrt{2}+1}{4}', (sqrt(2)+1)/4), O(r'\frac{\sqrt{2}-1}{4}', (sqrt(2)-1)/4), O(r'\frac{\sqrt{2}+1}{2}', (sqrt(2)+1)/2), O(r'\frac{\sqrt{2}-1}{2}', (sqrt(2)-1)/2)],
  r"$\sin A\sin B=\frac12\left[\cos(A-B)-\cos(A+B)\right]$" "\n"
  r"$\frac12\left[\cos45^\circ-\cos120^\circ\right]=\frac12\left[\frac{\sqrt2}{2}+\frac12\right]=\frac{\sqrt2+1}{4}$",
  truth=sin(deg(R(165, 2)))*sin(deg(R(75, 2)))),
# [d10] E (expected; WB u2-l2 #13-14), template 2026 #18 (figure, units in the options): isosceles triangle, equal sides 10 cm, base angles 75 deg,
# area = b h = 100 sin 75 cos 75 = 50 sin 150; options = factor 1/2 of the double angle x value of sin 150 (1/2 vs sqrt3/2)
Q('u2e5q7', U2[2], 'medium',
  r"يُبيّن الشكل الآتي مثلثًا متطابق الضلعين. إذا كان طول كلٍّ من ضلعيه المتطابقين $10\ \text{cm}$ ، وقياس كلٍّ من زاويتي قاعدته $75^\circ$ ، فإنّ مساحة المثلث هي:",
  [O('25', 25, units='cm^2'), O('50', 50, units='cm^2'), O(r'25\sqrt{3}', 25*sqrt(3), units='cm^2'), O(r'50\sqrt{3}', 50*sqrt(3), units='cm^2')],
  r"$b=10\cos75^\circ$ و $h=10\sin75^\circ$ ، والقاعدة $2b$ ، فالمساحة $\frac12(2b)h=bh=100\sin75^\circ\cos75^\circ$" "\n"
  r"$100\cdot\frac12\sin150^\circ=50\cdot\frac12=25\ \text{cm}^2$",
  truth=10*cos(deg(75))*10*sin(deg(75)), figure=figure('u2e5q7', fig_iso75(), 3.0, 3.0)),
# [d11] E (expected; WB u2-l2 #15), template 2026 #6: cos^4 3x - sin^4 3x = 1 - 2 sin^2 3x (difference of squares, Pythagorean);
# options = sign x sin/cos
Q('u2e5q8', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\cos^{4}3x-\sin^{4}3x', cos(3*x)**4-sin(3*x)**4)),
  [O(r'1-2\sin^{2}3x', 1-2*sin(3*x)**2), O(r'1+2\sin^{2}3x', 1+2*sin(3*x)**2), O(r'1-2\cos^{2}3x', 1-2*cos(3*x)**2), O(r'1+2\cos^{2}3x', 1+2*cos(3*x)**2)],
  r"$(\cos^23x-\sin^23x)(\cos^23x+\sin^23x)=\cos^23x-\sin^23x$" "\n"
  r"$(1-\sin^23x)-\sin^23x=1-2\sin^23x$",
  truth=cos(3*x)**4-sin(3*x)**4),
# [e1] 2026 #7: quadratic in cos x, (cos x + 3)(cos x + 1) = 0, cos x = -3 rejected; options = the four quadrantal angles
Q('u2e5q9', U2[3], 'easy',
  F(r"حلّ المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هو:", (r'\cos^{2}x+4\cos x+3', cos(x)**2+4*cos(x)+3)),
  [O(st(r'\pi'), S_(P), 'set'), O(st('0'), S_(0), 'set'), O(st(r'\frac{\pi}{2}'), S_(P/2), 'set'), O(st(r'\frac{3\pi}{2}'), S_(3*P/2), 'set')],
  r"$(\cos x+3)(\cos x+1)=0$ ، و $\cos x=-3$ مرفوض لأنّ $-1\le\cos x\le1$" "\n"
  r"$\cos x=-1 \Rightarrow x=\pi$",
  truth=lambda: sols(cos(x)**2+4*cos(x)+3, 0, 2*pi)),
# [e2] 2026 #8: 4 cos x + sqrt3 csc x = 0 -> sin 2x = -sqrt3/2 on (pi, 2 pi); options = halved or not x interval doubled or not
Q('u2e5q10', U2[3], 'hard',
  F(r"حُلول المعادلة: $«0»=0$ في الفترة $(\pi,\,2\pi)$ هي:", (r'4\cos x+\sqrt{3}\csc x', 4*cos(x)+sqrt(3)*csc(x))),
  [O(st(r'\frac{5\pi}{3}', r'\frac{11\pi}{6}'), S_(5*P/3, 11*P/6), 'set'), O(st(r'\frac{2\pi}{3}', r'\frac{5\pi}{6}'), S_(2*P/3, 5*P/6), 'set'),
   O(st(r'\frac{10\pi}{3}', r'\frac{11\pi}{3}'), S_(10*P/3, 11*P/3), 'set'), O(st(r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(4*P/3, 5*P/3), 'set')],
  r"نضرب في $\sin x\ne0$: $4\sin x\cos x=-\sqrt3 \Rightarrow 2\sin2x=-\sqrt3 \Rightarrow \sin2x=-\frac{\sqrt3}{2}$" "\n"
  r"$x\in(\pi,2\pi) \Rightarrow 2x\in(2\pi,4\pi)$: $2x=\frac{10\pi}{3},\ \frac{11\pi}{3} \Rightarrow x=\frac{5\pi}{3},\ \frac{11\pi}{6}$",
  truth=lambda: sols(4*cos(x)+sqrt(3)*csc(x), pi, 2*pi, closed_lo=False)),
# [e10] E (expected; WB u2-l3 #10), template 2026 #8: sqrt3 cos 2x - 2 sin 2x cos 2x = 0, factor cos 2x (do not divide), in (0, pi/2);
# options = root of cos 2x = 0 kept or lost x halved or not
Q('u2e5q11', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $\left(0,\,\frac{\pi}{2}\right)$ هي:", (r'\sqrt{3}\cos 2x-2\sin 2x\cos 2x', sqrt(3)*cos(2*x)-2*sin(2*x)*cos(2*x))),
  [O(st(r'\frac{\pi}{6}', r'\frac{\pi}{4}', r'\frac{\pi}{3}'), S_(P/6, P/4, P/3), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{\pi}{3}'), S_(P/6, P/3), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{\pi}{2}', r'\frac{2\pi}{3}'), S_(P/3, P/2, 2*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set')],
  r"بإخراج العامل المشترك: $\cos2x(\sqrt3-2\sin2x)=0$ ، و $0<2x<\pi$" "\n"
  r"$\cos2x=0 \Rightarrow 2x=\frac{\pi}{2} \Rightarrow x=\frac{\pi}{4}$ ، و $\sin2x=\frac{\sqrt3}{2} \Rightarrow 2x=\frac{\pi}{3},\ \frac{2\pi}{3} \Rightarrow x=\frac{\pi}{6},\ \frac{\pi}{3}$",
  truth=lambda: sols(sqrt(3)*cos(2*x)-2*sin(2*x)*cos(2*x), 0, pi/2, closed_lo=False)),
# [e21] E (expected), template 2026 #8: shifted angle, sin(x - pi/3) = 1/2 in [0, 2 pi), two solutions;
# options = direction of the shift (add vs subtract pi/3) x reference angle (pi/6 vs pi/3)
Q('u2e5q12', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=\frac{1}{2}$ في الفترة $[0,\,2\pi)$ هي:", (r'\sin\left(x-\frac{\pi}{3}\right)', sin(x-pi/3))),
  [O(st(r'\frac{\pi}{2}', r'\frac{7\pi}{6}'), S_(P/2, 7*P/6), 'set'), O(st(r'\frac{\pi}{2}', r'\frac{11\pi}{6}'), S_(P/2, 11*P/6), 'set'),
   O(st(r'\frac{2\pi}{3}', r'\pi'), S_(2*P/3, P), 'set'), O(st('0', r'\frac{\pi}{3}'), S_(0, P/3), 'set')],
  r"$-\frac{\pi}{3}\le x-\frac{\pi}{3}<\frac{5\pi}{3}$ ، و $x-\frac{\pi}{3}=\frac{\pi}{6}$ أو $\frac{5\pi}{6}$" "\n"
  r"بإضافة $\frac{\pi}{3}$: $x=\frac{\pi}{2}$ أو $x=\frac{7\pi}{6}$",
  truth=lambda: sols(sin(x-pi/3)-R(1, 2), 0, 2*pi)),
]


# ============================================================== Exam 6
def fig_sin_line():
    """y = sin x and the line y = -1/2 on a window wider than [0, 2 pi), as in WB u2-l3 #15 (u2e6q11)."""
    def draw(fig, ax):
        axes_style(ax, (-1.95, 7.5), (-1.4, 1.5), grid=True)
        xs_ = np.linspace(-np.pi/2, 9*np.pi/4, 400)
        ax.plot(xs_, np.sin(xs_), color='#1f5fbf', lw=2)
        ax.plot([-np.pi/2, 9*np.pi/4], [-0.5, -0.5], color='#d04a1a', lw=1.8)
        ax.set_xticks([j_*np.pi/2 for j_ in (-1, 1, 2, 3, 4)])
        ax.set_xticklabels([r'$-\frac{\pi}{2}$', r'$\frac{\pi}{2}$', r'$\pi$', r'$\frac{3\pi}{2}$', r'$2\pi$'])
        ax.set_yticks([-1, -0.5, 0.5, 1])
        ax.set_yticklabels([r'$-1$', '', r'$\frac{1}{2}$', r'$1$'])      # the line is labelled -1/2; its tick label would sit on the line
        ax.tick_params(labelsize=9)
        ax.text(2.25, 0.85, r'$y=\sin x$', color='#1f5fbf', fontsize=11)
        ax.text(5.9, -0.92, r'$y=-\frac{1}{2}$', color='#d04a1a', fontsize=11)
    return draw


E6 = [
# [i1] 2026 #5: simplest form of cos(x - pi/6) - (sqrt3/2) cos x (difference formula + exact values, the cos x terms cancel);
# options = coefficient (sin pi/6 vs cos pi/6) x surviving function (sin vs cos)
Q('u2e6q1', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\cos\left(x-\frac{\pi}{6}\right)-\frac{\sqrt{3}}{2}\cos x', cos(x-pi/6)-sqrt(3)/2*cos(x))),
  [O(r'\frac{1}{2}\sin x', sin(x)/2), O(r'\frac{\sqrt{3}}{2}\sin x', sqrt(3)/2*sin(x)), O(r'\frac{1}{2}\cos x', cos(x)/2), O(r'\frac{\sqrt{3}}{2}\cos x', sqrt(3)/2*cos(x))],
  r"$\cos\left(x-\frac{\pi}{6}\right)=\cos x\cos\frac{\pi}{6}+\sin x\sin\frac{\pi}{6}=\frac{\sqrt3}{2}\cos x+\frac12\sin x$" "\n"
  r"بطرح $\frac{\sqrt3}{2}\cos x$ يبقى $\frac12\sin x$",
  truth=cos(x-pi/6)-sqrt(3)/2*cos(x)),
# [i5] E (expected; WB u2-l1 #5), template 2026 #5: (1 + sin x)/(1 + csc x) -> sin x (the book has cos and sec);
# options = function (sin vs cos, the csc/sec mix-up) x reciprocal or not (csc x = fraction inverted)
Q('u2e6q2', U2[1], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{1+\sin x}{1+\csc x}', (1+sin(x))/(1+csc(x)))),
  [O(r'\sin x', sin(x)), O(r'\csc x', csc(x)), O(r'\cos x', cos(x)), O(r'\sec x', sec(x))],
  r"$1+\csc x=1+\dfrac{1}{\sin x}=\dfrac{\sin x+1}{\sin x}$" "\n"
  r"$\dfrac{1+\sin x}{1+\csc x}=(1+\sin x)\cdot\dfrac{\sin x}{1+\sin x}=\sin x$",
  truth=(1+sin(x))/(1+csc(x))),
# [i8] E (expected; WB u2-l1 #13), template 2026 #5: cos 52.5 cos 7.5 - sin 52.5 sin 7.5 compressed into cos 60 deg;
# options = sum vs difference of the angles x sign
Q('u2e6q3', U2[1], 'easy',
  r"قيمة المقدار: $\cos52.5^\circ\cos7.5^\circ-\sin52.5^\circ\sin7.5^\circ$ هي:",
  [O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{1}{2}', -R(1, 2)), O(r'\frac{\sqrt{2}}{2}', sqrt(2)/2), O(r'-\frac{\sqrt{2}}{2}', -sqrt(2)/2)],
  r"المقدار على صورة $\cos(A+B)$ ، حيث $A=52.5^\circ$ و $B=7.5^\circ$" "\n"
  r"$\cos(52.5^\circ+7.5^\circ)=\cos60^\circ=\frac12$",
  truth=cos(deg(R(105, 2)))*cos(deg(R(15, 2)))-sin(deg(R(105, 2)))*sin(deg(R(15, 2)))),
# [i17] E (expected), template 2026 #4: csc theta from cos theta = 20/29, 4th quadrant (Pythagorean, then reciprocal); options = sign x reciprocal
Q('u2e6q4', U2[1], 'easy',
  r"إذا كان: $\cos\theta=\frac{20}{29}$ ، $\frac{3\pi}{2}<\theta<2\pi$ ، فإنّ قيمة $\csc\theta$ هي:",
  [O(r'-\frac{29}{21}', -R(29, 21)), O(r'\frac{29}{21}', R(29, 21)), O(r'-\frac{21}{29}', -R(21, 29)), O(r'\frac{21}{29}', R(21, 29))],
  r"$\sin^2\theta=1-\frac{400}{841}=\frac{441}{841}$ ، و $\theta$ في الربع الرابع فالجيب سالب: $\sin\theta=-\frac{21}{29}$" "\n"
  r"$\csc\theta=\dfrac{1}{\sin\theta}=-\frac{29}{21}$",
  truth=csc(2*pi-acos(R(20, 29)))),
# [d2] 2026 #4: cos(theta/2) from cos theta = -1/8, theta in the 3rd quadrant; options = sign (quadrant of theta/2) x sin/cos formula (1 + cos vs 1 - cos)
Q('u2e6q5', U2[2], 'medium',
  r"إذا كان: $\pi<\theta<\frac{3\pi}{2}$ ، $\cos\theta=-\frac{1}{8}$ ، فإنّ قيمة $\cos\frac{\theta}{2}$ تساوي:",
  [O(r'-\frac{\sqrt{7}}{4}', -sqrt(7)/4), O(r'\frac{\sqrt{7}}{4}', sqrt(7)/4), O(r'-\frac{3}{4}', -R(3, 4)), O(r'\frac{3}{4}', R(3, 4))],
  r"$\frac{\pi}{2}<\frac{\theta}{2}<\frac{3\pi}{4}$ (الربع الثاني) فجيب التمام سالب" "\n"
  r"$\cos\frac{\theta}{2}=-\sqrt{\dfrac{1+\cos\theta}{2}}=-\sqrt{\dfrac{7/8}{2}}=-\sqrt{\dfrac{7}{16}}=-\dfrac{\sqrt7}{4}$",
  truth=cos((pi+acos(R(1, 8)))/2)),
# [d4] E (expected), template 2026 #4: tan 2 theta from tan theta = 4; options = sign x (1 - t^2 vs 1 + t^2 in the denominator)
Q('u2e6q6', U2[2], 'medium',
  r"إذا كان: $\tan\theta=4$ ، فإنّ قيمة $\tan2\theta$ هي:",
  [O(r'-\frac{8}{15}', -R(8, 15)), O(r'\frac{8}{15}', R(8, 15)), O(r'\frac{8}{17}', R(8, 17)), O(r'-\frac{8}{17}', -R(8, 17))],
  r"$\tan2\theta=\dfrac{2\tan\theta}{1-\tan^2\theta}=\dfrac{8}{1-16}=-\dfrac{8}{15}$",
  truth=tan(2*atan(4))),
# [d9] E (expected; WB u2-l2 #10-12), template 2026 #5: product to sum, cos 97.5 sin 52.5 = (1/2)(sin 150 - sin 45);
# options = sign between the two terms x factor 1/2
Q('u2e6q7', U2[2], 'medium',
  r"قيمة المقدار: $\cos97.5^\circ\sin52.5^\circ$ هي:",
  [O(r'\frac{1-\sqrt{2}}{4}', (1-sqrt(2))/4), O(r'\frac{1+\sqrt{2}}{4}', (1+sqrt(2))/4), O(r'\frac{1-\sqrt{2}}{2}', (1-sqrt(2))/2), O(r'\frac{1+\sqrt{2}}{2}', (1+sqrt(2))/2)],
  r"$\cos A\sin B=\frac12\left[\sin(A+B)-\sin(A-B)\right]$" "\n"
  r"$\frac12\left[\sin150^\circ-\sin45^\circ\right]=\frac12\left[\frac12-\frac{\sqrt2}{2}\right]=\frac{1-\sqrt2}{4}$",
  truth=cos(deg(R(195, 2)))*sin(deg(R(105, 2)))),
# [d11] E (expected; WB u2-l2 #16), template 2026 #6: csc 4x in terms of csc 2x sec 2x (the book has csc 2x);
# options = factor 1/2 vs 2 x reciprocal functions vs sin and cos (2 sin 2x cos 2x = sin 4x itself)
Q('u2e6q8', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\csc 4x', csc(4*x))),
  [O(r'\frac{1}{2}\csc 2x\sec 2x', csc(2*x)*sec(2*x)/2), O(r'2\csc 2x\sec 2x', 2*csc(2*x)*sec(2*x)),
   O(r'\frac{1}{2}\sin 2x\cos 2x', sin(2*x)*cos(2*x)/2), O(r'2\sin 2x\cos 2x', 2*sin(2*x)*cos(2*x))],
  r"$\csc4x=\dfrac{1}{\sin4x}=\dfrac{1}{2\sin2x\cos2x}=\frac12\cdot\dfrac{1}{\sin2x}\cdot\dfrac{1}{\cos2x}=\frac12\csc2x\sec2x$",
  truth=csc(4*x)),
# [e3] E (expected; WB u2-l3 #3, the book has cot, here tan), template 2026 #8: (1 + tan^2 x)/tan^2 x = 4/3 -> csc^2 x = 4/3 -> sin x = +-sqrt3/2 in [0, 2 pi);
# options = csc vs sec x both signs kept or not
Q('u2e6q9', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=\frac{4}{3}$ في الفترة $[0,\,2\pi)$ هي:", (r'\frac{1+\tan^{2}x}{\tan^{2}x}', (1+tan(x)**2)/tan(x)**2)),
  [O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}', r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 2*P/3, 4*P/3, 5*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}', r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 5*P/6, 7*P/6, 11*P/6), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{11\pi}{6}'), S_(P/6, 11*P/6), 'set')],
  r"$\dfrac{1+\tan^2x}{\tan^2x}=\dfrac{\sec^2x}{\tan^2x}=\dfrac{1}{\sin^2x}=\csc^2x$ ، فالمعادلة: $\csc^2x=\frac43$ ، أي $\sin x=\pm\frac{\sqrt3}{2}$" "\n"
  r"$x=\frac{\pi}{3},\ \frac{2\pi}{3},\ \frac{4\pi}{3},\ \frac{5\pi}{3}$",
  truth=lambda: sols((1+tan(x)**2)/tan(x)**2-R(4, 3), 0, 2*pi)),
# [e9] E (expected; WB u2-l3 #9), template 2026 #8: 1/(1 - sin x) + 1/(1 + sin x) = 4 -> sec^2 x = 2 -> cos x = +-sqrt2/2;
# options = numerator 2 kept or forgotten x both signs kept or not
Q('u2e6q10', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=4$ في الفترة $[0,\,2\pi)$ هي:", (r'\frac{1}{1-\sin x}+\frac{1}{1+\sin x}', 1/(1-sin(x))+1/(1+sin(x)))),
  [O(st(r'\frac{\pi}{4}', r'\frac{3\pi}{4}', r'\frac{5\pi}{4}', r'\frac{7\pi}{4}'), S_(P/4, 3*P/4, 5*P/4, 7*P/4), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{7\pi}{4}'), S_(P/4, 7*P/4), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}', r'\frac{4\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 2*P/3, 4*P/3, 5*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 5*P/3), 'set')],
  r"بتوحيد المقامين: $\dfrac{2}{1-\sin^2x}=\dfrac{2}{\cos^2x}=4$ ، أي $\cos^2x=\frac12$ ، و $\cos x=\pm\frac{\sqrt2}{2}$" "\n"
  r"$x=\frac{\pi}{4},\ \frac{3\pi}{4},\ \frac{5\pi}{4},\ \frac{7\pi}{4}$",
  truth=lambda: sols(1/(1-sin(x))+1/(1+sin(x))-4, 0, 2*pi)),
# [e16] E (expected; WB u2-l3 #15), template 2026 #14 (figure): y = sin x and the line y = -1/2, the window also shows an intersection outside [0, 2 pi);
# options = small integers (3 = the point outside the interval counted)
Q('u2e6q11', U2[3], 'easy',
  r"يُبيّن الشكل الآتي منحنى الاقتران $y=\sin x$ والمستقيم $y=-\frac{1}{2}$ . عدد حلول المعادلة: $\sin x=-\frac{1}{2}$ في الفترة $[0,\,2\pi)$ هو:",
  [O('2', 2), O('1', 1), O('3', 3), O('4', 4)],
  r"الحلول هي الإحداثيات $x$ لنقاط تقاطع المنحنى والمستقيم، وفي الفترة $[0,2\pi)$ نقطتان: $x=\frac{7\pi}{6}$ و $x=\frac{11\pi}{6}$" "\n"
  r"أما نقطة التقاطع الثالثة في الشكل $\left(x=-\frac{\pi}{6}\right)$ فخارج الفترة.",
  truth=lambda: len(sols(sin(x)+R(1, 2), 0, 2*pi)), figure=figure('u2e6q11', fig_sin_line(), 4.2, 2.6)),
# [e20] E (expected), template 2026 #8: multiple angle, tan 2x = -1 in [0, pi); options = halved or not x sign of tan 2x
Q('u2e6q12', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-1$ في الفترة $[0,\,\pi)$ هي:", (r'\tan 2x', tan(2*x))),
  [O(st(r'\frac{3\pi}{8}', r'\frac{7\pi}{8}'), S_(3*P/8, 7*P/8), 'set'), O(st(r'\frac{3\pi}{4}', r'\frac{7\pi}{4}'), S_(3*P/4, 7*P/4), 'set'),
   O(st(r'\frac{\pi}{8}', r'\frac{5\pi}{8}'), S_(P/8, 5*P/8), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{5\pi}{4}'), S_(P/4, 5*P/4), 'set')],
  r"$0\le x<\pi \Rightarrow 0\le2x<2\pi$ ، و $\tan2x=-1 \Rightarrow 2x=\frac{3\pi}{4},\ \frac{7\pi}{4}$" "\n"
  r"$x=\frac{3\pi}{8},\ \frac{7\pi}{8}$",
  truth=lambda: sols(tan(2*x)+1, 0, pi)),
]


# ============================================================== Exam 7
A_, B_ = symbols('A B')


def fig_wheel():
    """Ferris wheel (u2e7q11; WB u2-l3 #13-14): centre O, boarding point S, rider A after turning through theta, height h above the ground."""
    def draw(fig, ax):
        Arc_ = __import__('matplotlib.patches', fromlist=['Arc']).Arc
        _sketch(fig, ax)
        r_, th_ = 2.0, math.radians(58)
        ts_ = np.linspace(0, 2*np.pi, 240)
        ax.plot(r_*np.cos(ts_), r_ + r_*np.sin(ts_), color='#333333', lw=1.6)
        px_, py_ = r_*math.sin(th_), r_ - r_*math.cos(th_)
        ax.plot([0, 0], [r_, 0], color='#333333', lw=1.2)
        ax.plot([0, px_], [r_, py_], color='#333333', lw=1.2)
        ax.plot([-2.7, 3.2], [0, 0], color='#555555', lw=1, ls='--')
        for pt_ in ((0, r_), (0, 0), (px_, py_)):
            ax.plot(*pt_, 'o', color='#1f5fbf', ms=4, zorder=5)
        ax.add_patch(Arc_((0, r_), 1.0, 1.0, theta1=270, theta2=328, color='#d04a1a', lw=1.2))
        ax.text(0.14, r_ - 0.82, r'$\theta$', fontsize=11, color='#d04a1a')
        ax.annotate('', (px_ + 0.5, 0), (px_ + 0.5, py_), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.plot([px_, px_ + 0.6], [py_, py_], color='#555555', lw=0.8, ls=':')
        ax.text(px_ + 0.6, py_/2 - 0.08, r'$h$', fontsize=12, color='#1f5fbf')
        ax.text(-0.32, r_ + 0.06, r'$O$', fontsize=11)
        ax.text(-0.08, -0.36, r'$S$', fontsize=11)
        ax.text(px_ - 0.34, py_ + 0.14, r'$A$', fontsize=11)
        ax.set_xlim(-2.8, 3.4); ax.set_ylim(-0.55, 2*r_ + 0.2)
    return draw


E7 = [
# [i7] E (expected; WB u2-l1 #11), template 2026 #5: exact value of cos 165 deg = cos(120 + 45) by the sum formula;
# options = order of the surds x sign (sqrt6 - sqrt2 = plus between the terms; sqrt2 - sqrt6 = cos 120 taken positive; sqrt6 + sqrt2 = final sign lost)
Q('u2e7q1', U2[1], 'easy',
  r"القيمة الدقيقة لـ $\cos165^\circ$ هي:",
  [O(r'-\frac{\sqrt{6}+\sqrt{2}}{4}', -(sqrt(6)+sqrt(2))/4), O(r'\frac{\sqrt{6}+\sqrt{2}}{4}', (sqrt(6)+sqrt(2))/4),
   O(r'\frac{\sqrt{6}-\sqrt{2}}{4}', (sqrt(6)-sqrt(2))/4), O(r'\frac{\sqrt{2}-\sqrt{6}}{4}', (sqrt(2)-sqrt(6))/4)],
  r"$\cos165^\circ=\cos(120^\circ+45^\circ)=\cos120^\circ\cos45^\circ-\sin120^\circ\sin45^\circ$" "\n"
  r"$\left(-\frac12\right)\frac{\sqrt2}{2}-\frac{\sqrt3}{2}\cdot\frac{\sqrt2}{2}=-\frac{\sqrt2}{4}-\frac{\sqrt6}{4}=-\frac{\sqrt6+\sqrt2}{4}$",
  truth=cos(deg(165))),
# [i11] E (expected; WB u2-l1 #15), template 2026 #5: A + B = pi/4 -> tan A in terms of tan B; options = numerator/denominator swapped x sign
Q('u2e7q2', U2[1], 'medium',
  r"إذا كان: $A+B=\frac{\pi}{4}$ ، فإنّ $\tan A$ بدلالة $\tan B$ هو:",
  [O(r'\frac{1-\tan B}{1+\tan B}', (1-tan(B_))/(1+tan(B_))), O(r'\frac{1+\tan B}{1-\tan B}', (1+tan(B_))/(1-tan(B_))),
   O(r'\frac{\tan B-1}{1+\tan B}', (tan(B_)-1)/(1+tan(B_))), O(r'\frac{1+\tan B}{\tan B-1}', (1+tan(B_))/(tan(B_)-1))],
  r"$A=\frac{\pi}{4}-B$ ، إذن $\tan A=\dfrac{\tan\frac{\pi}{4}-\tan B}{1+\tan\frac{\pi}{4}\tan B}=\dfrac{1-\tan B}{1+\tan B}$",
  truth=tan(pi/4-B_)),
# [i12] E (expected; WB u2-l1 #10), template 2026 #6: tan A - tan B = sin(A - B)/(cos A cos B) (the book has the sum);
# options = sum vs difference x numerator/denominator swapped
Q('u2e7q3', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\tan A-\tan B', tan(A_)-tan(B_))),
  [O(r'\frac{\sin(A-B)}{\cos A\cos B}', sin(A_-B_)/(cos(A_)*cos(B_))), O(r'\frac{\sin(A+B)}{\cos A\cos B}', sin(A_+B_)/(cos(A_)*cos(B_))),
   O(r'\frac{\cos A\cos B}{\sin(A-B)}', cos(A_)*cos(B_)/sin(A_-B_)), O(r'\frac{\cos A\cos B}{\sin(A+B)}', cos(A_)*cos(B_)/sin(A_+B_))],
  r"$\dfrac{\sin A}{\cos A}-\dfrac{\sin B}{\cos B}=\dfrac{\sin A\cos B-\cos A\sin B}{\cos A\cos B}=\dfrac{\sin(A-B)}{\cos A\cos B}$",
  truth=tan(A_)-tan(B_)),
# [i15] E (expected), template 2026 #6: which is not an identity; options = a Pythagorean form with sec and csc mixed up, a true Pythagorean form, a cofunction, an even function
IndexQ('u2e7q4', U2[1], 'easy',
  r"أيُّ الآتية **ليست** متطابقة؟",
  [O(r'1+\cot^{2}x=\sec^{2}x', 1+cot(x)**2-sec(x)**2, 'rel'), O(r'\sec^{2}x-\tan^{2}x=1', sec(x)**2-tan(x)**2-1, 'rel'),
   O(r'\cot\left(\frac{\pi}{2}-x\right)=\tan x', cot(pi/2-x)-tan(x), 'rel'), O(r'\sec(-x)=\sec x', sec(-x)-sec(x), 'rel')],
  r"متطابقة فيثاغورس الصحيحة: $1+\cot^2x=\csc^2x$ ، فالعلاقة $1+\cot^2x=\sec^2x$ ليست متطابقة." "\n"
  r"أما البقية فمتطابقات: $1+\tan^2x=\sec^2x$ ، و $\cot\left(\frac{\pi}{2}-x\right)=\tan x$ ، و $\sec$ اقتران زوجي.",
  truth=lambda vals: only(vals, lambda d_: not same(d_, 0))),
# [d1] 2026 #4: tan(theta/2) from cos theta = 7/25, theta in the 4th quadrant; options = sign (quadrant of theta/2) x reciprocal
Q('u2e7q5', U2[2], 'medium',
  r"إذا كان: $\frac{3\pi}{2}<\theta<2\pi$ ، $\cos\theta=\frac{7}{25}$ ، فإنّ قيمة $\tan\frac{\theta}{2}$ تساوي:",
  [O(r'-\frac{3}{4}', -R(3, 4)), O(r'\frac{3}{4}', R(3, 4)), O(r'-\frac{4}{3}', -R(4, 3)), O(r'\frac{4}{3}', R(4, 3))],
  r"$\frac{3\pi}{4}<\frac{\theta}{2}<\pi$ (الربع الثاني) فالظل سالب" "\n"
  r"$\tan\frac{\theta}{2}=-\sqrt{\dfrac{1-\cos\theta}{1+\cos\theta}}=-\sqrt{\dfrac{18/25}{32/25}}=-\sqrt{\dfrac{9}{16}}=-\dfrac34$",
  truth=tan((2*pi-acos(R(7, 25)))/2)),
# [d3] E (expected), template 2026 #4: sin 2 theta from sin theta = 5/13, 2nd quadrant; options = sign x sin 2 theta vs cos 2 theta
Q('u2e7q6', U2[2], 'medium',
  r"إذا كان: $\sin\theta=\frac{5}{13}$ ، $\frac{\pi}{2}<\theta<\pi$ ، فإنّ قيمة $\sin2\theta$ هي:",
  [O(r'-\frac{120}{169}', -R(120, 169)), O(r'\frac{120}{169}', R(120, 169)), O(r'\frac{119}{169}', R(119, 169)), O(r'-\frac{119}{169}', -R(119, 169))],
  r"$\cos\theta=-\frac{12}{13}$ (الربع الثاني)" "\n"
  r"$\sin2\theta=2\sin\theta\cos\theta=2\cdot\frac{5}{13}\cdot\left(-\frac{12}{13}\right)=-\frac{120}{169}$",
  truth=sin(2*(pi-asin(R(5, 13))))),
# [d7] E (expected; WB u2-l2 #5), template 2026 #5: sin a cos a with a = 5 pi/12, half of sin(5 pi/6);
# options = factor 1/2 x sin 2a vs cos 2a
Q('u2e7q7', U2[2], 'easy',
  F(r"قيمة المقدار: $«0»$ هي:", (r'\sin\frac{5\pi}{12}\cos\frac{5\pi}{12}', sin(5*pi/12)*cos(5*pi/12))),
  [O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{\sqrt{3}}{4}', -sqrt(3)/4), O(r'-\frac{\sqrt{3}}{2}', -sqrt(3)/2)],
  r"$\sin A\cos A=\frac12\sin2A$ ، ومع $A=\frac{5\pi}{12}$: $\frac12\sin\frac{5\pi}{6}=\frac12\cdot\frac12=\frac14$",
  truth=sin(5*pi/12)*cos(5*pi/12)),
# [d14] E (expected), template 2026 #4: sin 2x by squaring sin x + cos x = 3/4; options = sign x sin 2x vs sin x cos x (factor 2)
Q('u2e7q8', U2[2], 'medium',
  F(r"إذا كان: $«0»=\frac{3}{4}$ ، فإنّ قيمة $\sin 2x$ هي:", (r'\sin x+\cos x', sin(x)+cos(x))),
  [O(r'-\frac{7}{16}', -R(7, 16)), O(r'\frac{7}{16}', R(7, 16)), O(r'-\frac{7}{32}', -R(7, 32)), O(r'\frac{7}{32}', R(7, 32))],
  r"بتربيع الطرفين: $\sin^2x+2\sin x\cos x+\cos^2x=\frac{9}{16}$" "\n"
  r"$1+\sin2x=\frac{9}{16} \Rightarrow \sin2x=-\frac{7}{16}$",
  truth=(lambda xs: sin(2*xs))(nsolve(sin(x)+cos(x)-R(3, 4), x, 2))),
# [e2] 2026 #8: 4 sin x - sqrt3 sec x = 0 -> sin 2x = sqrt3/2 on (pi, 2 pi); options = halved or not x interval doubled or not
Q('u2e7q9', U2[3], 'hard',
  F(r"حُلول المعادلة: $«0»=0$ في الفترة $(\pi,\,2\pi)$ هي:", (r'4\sin x-\sqrt{3}\sec x', 4*sin(x)-sqrt(3)*sec(x))),
  [O(st(r'\frac{7\pi}{6}', r'\frac{4\pi}{3}'), S_(7*P/6, 4*P/3), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{\pi}{3}'), S_(P/6, P/3), 'set'),
   O(st(r'\frac{7\pi}{3}', r'\frac{8\pi}{3}'), S_(7*P/3, 8*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set')],
  r"نضرب في $\cos x\ne0$: $4\sin x\cos x=\sqrt3 \Rightarrow 2\sin2x=\sqrt3 \Rightarrow \sin2x=\frac{\sqrt3}{2}$" "\n"
  r"$x\in(\pi,2\pi) \Rightarrow 2x\in(2\pi,4\pi)$: $2x=\frac{7\pi}{3},\ \frac{8\pi}{3} \Rightarrow x=\frac{7\pi}{6},\ \frac{4\pi}{3}$",
  truth=lambda: sols(4*sin(x)-sqrt(3)*sec(x), pi, 2*pi, closed_lo=False)),
# [e7] E (expected; WB u2-l3 #7), template 2026 #7: 2 cot^2 x - 5 csc x = -4 -> (2 csc x - 1)(csc x - 2) = 0, csc x = 1/2 rejected (|csc x| >= 1);
# options = csc vs sec x sign of the accepted root
Q('u2e7q10', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-4$ في الفترة $[0,\,2\pi)$ هي:", (r'2\cot^{2}x-5\csc x', 2*cot(x)**2-5*csc(x))),
  [O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'), O(st(r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(7*P/6, 11*P/6), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{5\pi}{3}'), S_(P/3, 5*P/3), 'set'), O(st(r'\frac{2\pi}{3}', r'\frac{4\pi}{3}'), S_(2*P/3, 4*P/3), 'set')],
  r"$\cot^2x=\csc^2x-1$ ، فتصبح المعادلة: $2\csc^2x-5\csc x+2=0$ ، أي $(2\csc x-1)(\csc x-2)=0$" "\n"
  r"$\csc x=\frac12$ مرفوض لأنّ $|\csc x|\ge1$ ، و $\csc x=2 \Rightarrow \sin x=\frac12 \Rightarrow x=\frac{\pi}{6},\ \frac{5\pi}{6}$",
  truth=lambda: sols(2*cot(x)**2-5*csc(x)+4, 0, 2*pi)),
# [e15] E (expected; WB u2-l3 #13-14), template 2026 #18 (figure, units in the options): Ferris wheel h = 40 - 40 cos theta, full turn in 24 min, first time at 60 m;
# options = cos theta = -1/2 vs +1/2 x first vs second angle
Q('u2e7q11', U2[3], 'medium',
  r"يُبيّن الشكل الآتي دولابًا دوّارًا يدور بسرعة ثابتة، ويُكمل دورة واحدة في $24$ دقيقة. إذا أمكن التعبير عن ارتفاع الراكب $A$ عن الأرض بالأمتار بالعلاقة: $h=40-40\cos\theta$ ، حيث $\theta$ زاوية الدوران بالراديان، فإنّ الزمن اللازم ليصل الراكب إلى ارتفاع $60\ \text{m}$ أوّل مرة هو:",
  [O('8', 8, units='min'), O('4', 4, units='min'), O('16', 16, units='min'), O('20', 20, units='min')],
  r"$40-40\cos\theta=60 \Rightarrow \cos\theta=-\frac12$ ، وأصغر زاوية موجبة $\theta=\frac{2\pi}{3}$" "\n"
  r"الزمن: $\dfrac{2\pi/3}{2\pi}\times24=\dfrac13\times24=8\ \text{min}$",
  truth=lambda: min(sols(40-40*cos(x)-60, 0, 2*pi))/(2*pi)*24, figure=figure('u2e7q11', fig_wheel(), 3.2, 3.0)),
# [e18] E (expected), template 2026 #6: which value is not a solution of sqrt2 sin x + 1 = 0 (general solution); options = angles beyond [0, 2 pi) and one negative angle
IndexQ('u2e7q12', U2[3], 'easy',
  F(r"أيُّ الآتية **ليس** حلًّا للمعادلة: $«0»=0$ ؟", (r'\sqrt{2}\sin x+1', sqrt(2)*sin(x)+1)),
  [O(r'\frac{11\pi}{4}', 11*P/4), O(r'\frac{13\pi}{4}', 13*P/4), O(r'\frac{15\pi}{4}', 15*P/4), O(r'-\frac{\pi}{4}', -P/4)],
  r"$\sin x=-\frac{\sqrt2}{2}$ ، فالحل العام: $x=\frac{5\pi}{4}+2n\pi$ أو $x=\frac{7\pi}{4}+2n\pi$" "\n"
  r"$\frac{13\pi}{4}=\frac{5\pi}{4}+2\pi$ ✔ ، $\frac{15\pi}{4}=\frac{7\pi}{4}+2\pi$ ✔ ، $-\frac{\pi}{4}=\frac{7\pi}{4}-2\pi$ ✔" "\n"
  r"أما $\frac{11\pi}{4}=\frac{3\pi}{4}+2\pi$ فجيبها $+\frac{\sqrt2}{2}$ ، إذن ليست حلًّا.",
  truth=lambda vals: only(vals, lambda v_: not same(sqrt(2)*sin(v_)+1, 0))),
]

EXAMS_4_7 = [('الاختبار الرابع', E4), ('الاختبار الخامس', E5), ('الاختبار السادس', E6), ('الاختبار السابع', E7)]
