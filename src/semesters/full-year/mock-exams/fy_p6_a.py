"""Full-year mock paper 6, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F6Q12 = [(0, 3), (2, -1), (4, 5), (6, 3)]        # f6q12: graph of f; x = 3 lies on the rising piece of slope 3, f(3) = 2
C6_25 = 2j                                       # f6q25: centre of the ring (the number 2i)
R6_25 = both(outside(C6_25, 1, strict=True), disk(C6_25, 3))
PR6_25 = [('arc', C6_25, 3, False, (0.0, 2*math.pi)), ('arc', C6_25, 1, True, (0.0, 2*math.pi))]


A6 = [
# ---------------- unit 1
# [a2] 2026 #1: the given root is a fraction (zero of 2x - 1) and the leading coefficient 2, equation not set to zero, the other two roots
# integers 3 and -5 (published: zero of 3x + 1 with roots 1, -5; integer roots given); options = sign of each root
Q('f6q1', U1[1], 'medium',
  F(r"إذا كان $x=\frac{1}{2}$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ لها حلَّين آخرين هما:", (r'2x^{3}+3x^{2}', 2*x**3+3*x**2), (r'32x-15', 32*x-15)),
  [O(r'x=3,\ x=-5', S_(3, -5), 'set'), O(r'x=-3,\ x=5', S_(-3, 5), 'set'),
   O(r'x=3,\ x=5', S_(3, 5), 'set'), O(r'x=-3,\ x=-5', S_(-3, -5), 'set')],
  r"نكتب المعادلة: $2x^3+3x^2-32x+15=0$ ، وبالقسمة التركيبية على $x=\frac12$: $2,\ 3,\ -32,\ 15 \to 2,\ 4,\ -30,\ 0$" "\n"
  r"$2x^2+4x-30=0 \Rightarrow x^2+2x-15=0 \Rightarrow (x+5)(x-3)=0 \Rightarrow x=3,\ x=-5$",
  truth=lambda: other_roots(2*x**3+3*x**2-32*x+15, R(1, 2)), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [c6] E (expected), template 2026 #3: high powers, 2x^25 - x^12 + 6 on (x + 1) (published: x^17 + 3x^16 - 5): parity trap;
# options = parity slip of each power (odd power taken as +1: 7; even power taken as -1: 5; both: 9)
Q('f6q2', U1[1], 'medium',
  F(r"باقي قسمة الاقتران: $f(x)=«0»$ على $(x+1)$ هو:", (r'2x^{25}-x^{12}+6', 2*x**25-x**12+6)),
  [O('3', 3), O('7', 7), O('5', 5), O('9', 9)],
  r"صفر المقسوم عليه $x=-1$ ، و $(-1)^{25}=-1$ (أس فردي) ، و $(-1)^{12}=1$ (أس زوجي)" "\n"
  r"$f(-1)=2(-1)-1+6=3$",
  truth=rem(2*x**25-x**12+6, -1), tag='نظرية الباقي: قوى عالية'),
# [p3] E (expected; WB u1-l2 #4), template 2026 #2: quadratic denominator to factor first, 2x^2 + 3x - 2 = (2x - 1)(x + 2), one constant negative
# (published: 2x^2 + 5x - 3, 2x^2 - x - 6, 3x^2 - 5x - 2); options = constants swapped x sign of the second fraction
Q('f6q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{x+7}{2x^{2}+3x-2}', (x+7)/(2*x**2+3*x-2))),
  [O(r'\frac{3}{2x-1}-\frac{1}{x+2}', 3/(2*x-1)-1/(x+2)), O(r'\frac{1}{2x-1}-\frac{3}{x+2}', 1/(2*x-1)-3/(x+2)),
   O(r'\frac{3}{2x-1}+\frac{1}{x+2}', 3/(2*x-1)+1/(x+2)), O(r'\frac{1}{2x-1}+\frac{3}{x+2}', 1/(2*x-1)+3/(x+2))],
  r"$2x^2+3x-2=(2x-1)(x+2)$ ، و $x+7=A(x+2)+B(2x-1)$" "\n"
  r"$x=\frac12$: $\frac{15}{2}=\frac52A \Rightarrow A=3$ ، و $x=-2$: $5=-5B \Rightarrow B=-1$",
  truth=apart((x+7)/(2*x**2+3*x-2)), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i3] E (expected; WB u2-l1 #2), template 2026 #6: two fractions over conjugate denominators, here their DIFFERENCE with sin x on top,
# sin x/(1 - cos x) - sin x/(1 + cos x) -> 2 cot x (published: the sums 1/(1 - cos 3x) + 1/(1 + cos 3x), cos x/(1 - sin x) + cos x/(1 + sin x));
# options = sign (each numerator multiplied by its own denominator) x cot vs tan (1 - cos^2 x taken as cos^2 x)
Q('f6q4', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\sin x}{1-\cos x}-\frac{\sin x}{1+\cos x}', sin(x)/(1-cos(x))-sin(x)/(1+cos(x)))),
  [O(r'2\cot x', 2*cot(x)), O(r'-2\cot x', -2*cot(x)), O(r'2\tan x', 2*tan(x)), O(r'-2\tan x', -2*tan(x))],
  r"$\dfrac{\sin x(1+\cos x)-\sin x(1-\cos x)}{(1-\cos x)(1+\cos x)}=\dfrac{2\sin x\cos x}{1-\cos^2x}=\dfrac{2\sin x\cos x}{\sin^2x}$" "\n"
  r"$\dfrac{2\cos x}{\sin x}=2\cot x$",
  truth=sin(x)/(1-cos(x))-sin(x)/(1+cos(x)), tag='المتطابقات الأساسية'),
# [i17] E (expected), template 2026 #4: sec theta from sin theta = -7/25 in the 3rd quadrant (Pythagorean identity for cos, then the reciprocal;
# published: sec from tan in the 2nd quadrant, csc from cos in the 4th); options = sign x reciprocal (cos theta itself)
Q('f6q5', U2[1], 'easy',
  r"إذا كان: $\sin\theta=-\frac{7}{25}$ ، $\pi<\theta<\frac{3\pi}{2}$ ، فإنّ قيمة $\sec\theta$ هي:",
  [O(r'-\frac{25}{24}', -R(25, 24)), O(r'\frac{25}{24}', R(25, 24)), O(r'-\frac{24}{25}', -R(24, 25)), O(r'\frac{24}{25}', R(24, 25))],
  r"$\cos^2\theta=1-\frac{49}{625}=\frac{576}{625}$ ، وفي الربع الثالث $\cos\theta<0$: $\cos\theta=-\frac{24}{25}$" "\n"
  r"$\sec\theta=\dfrac{1}{\cos\theta}=-\frac{25}{24}$",
  truth=sec(pi+asin(R(7, 25))), tag='المتطابقات الأساسية'),
# [d4] E (expected), template 2026 #4: tan 2 theta from tan theta = -3/2 (a negative tan with a positive result; published: tan theta = 4);
# options = sign (1 - 9/4 taken as positive) x (1 - t^2 vs 1 + t^2 in the denominator)
Q('f6q6', U2[2], 'medium',
  r"إذا كان: $\tan\theta=-\frac{3}{2}$ ، فإنّ قيمة $\tan2\theta$ هي:",
  [O(r'\frac{12}{5}', R(12, 5)), O(r'-\frac{12}{5}', -R(12, 5)), O(r'-\frac{12}{13}', -R(12, 13)), O(r'\frac{12}{13}', R(12, 13))],
  r"$\tan2\theta=\dfrac{2\tan\theta}{1-\tan^2\theta}=\dfrac{2\left(-\frac32\right)}{1-\frac94}=\dfrac{-3}{-\frac54}=\frac{12}{5}$",
  truth=tan(2*atan(-R(3, 2))), tag='ضعف الزاوية بمعلومية نسبة'),
# [e1] 2026 #7: quadratic in cos x on another interval (use 3 of 3: [0, pi], where cos x takes each value once), (2 cos x - 1)(cos x - 2) = 0,
# cos x = 2 rejected, single answer pi/3 (paper 3: cos x on [0, 2 pi) -> 0; paper 4: sin x); options = sign slip in the factors (cos x = -1/2 -> 2 pi/3)
# x the special values of sin and cos confused (pi/6; both slips 5 pi/6)
Q('f6q7', U2[3], 'easy',
  F(r"حلّ المعادلة: $«0»=0$ في الفترة $[0,\,\pi]$ هو:", (r'2\cos^{2}x-5\cos x+2', 2*cos(x)**2-5*cos(x)+2)),
  [O(st(r'\frac{\pi}{3}'), S_(P/3), 'set'), O(st(r'\frac{2\pi}{3}'), S_(2*P/3), 'set'), O(st(r'\frac{\pi}{6}'), S_(P/6), 'set'), O(st(r'\frac{5\pi}{6}'), S_(5*P/6), 'set')],
  r"$(2\cos x-1)(\cos x-2)=0$ ، و $\cos x=2$ مرفوض لأنّ $-1\le\cos x\le1$" "\n"
  r"$\cos x=\frac12$ ، وفي الفترة $[0,\,\pi]$ حلّ واحد فقط: $x=\frac{\pi}{3}$",
  truth=lambda: sols(2*cos(x)**2-5*cos(x)+2, 0, pi, closed_hi=True), tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
# [e22] E (expected), template 2026 #7: use 1, cos 2x with sin x: cos 2x + 7 sin x = 4 -> (2 sin x - 1)(sin x - 3) = 0, sin x = 3 rejected
# (published: cos 2x - 5 sin x = 3 with sin x = -1/2; paper 3: cos 2x with cos x); options = solution pairs as the template 2026 #7: sign of sin x
# (7 pi/6, 11 pi/6), the second angle written pi + pi/6 as for tan (pi/6, 7 pi/6), reference angle pi/3 (pi/3, 2 pi/3)
Q('f6q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=4$ في الفترة $[0,\,2\pi)$ هي:", (r'\cos 2x+7\sin x', cos(2*x)+7*sin(x))),
  [O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'), O(st(r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(7*P/6, 11*P/6), 'set'),
   O(st(r'\frac{\pi}{6}', r'\frac{7\pi}{6}'), S_(P/6, 7*P/6), 'set'), O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set')],
  r"$\cos2x=1-2\sin^2x$ ، فتصبح المعادلة: $2\sin^2x-7\sin x+3=0$ ، أي $(2\sin x-1)(\sin x-3)=0$" "\n"
  r"$\sin x=3$ مرفوض، و $\sin x=\frac12 \Rightarrow x=\frac{\pi}{6},\ \frac{5\pi}{6}$",
  truth=lambda: sols(cos(2*x)+7*sin(x)-4, 0, 2*pi), tag='معادلة باستعمال متطابقة ضعف الزاوية'),
# ---------------- unit 3
# [6a8] 2026r #5: f'(a) of a trig function minus a bracket (constant + another trig function), here cot x - (1 + csc x) at pi/3
# (published: tan x - (3 + cot x), sec x - (4 + cot x)); options = list as the model (sign slip on the bracket term, the cot part alone, the csc part alone)
Q('f6q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{\pi}{3}\right)$ هي:", (r'\cot x-(1+\csc x)', cot(x)-(1+csc(x)))),
  [O(r'-\frac{2}{3}', -R(2, 3)), O('-2', -2), O(r'-\frac{4}{3}', -R(4, 3)), O(r'\frac{2}{3}', R(2, 3))],
  r"$f'(x)=-\csc^2x-(-\csc x\cot x)=-\csc^2x+\csc x\cot x$" "\n"
  r"$\csc\frac{\pi}{3}=\frac{2}{\sqrt3}$ ، $\cot\frac{\pi}{3}=\frac{1}{\sqrt3}$: $f'\left(\frac{\pi}{3}\right)=-\frac43+\frac23=-\frac23$",
  truth=Dx(cot(x)-(1+csc(x))).subs(x, pi/3), tag='مشتقات الاقترانات المثلثية'),
# [7g] 2026 #10: cube root times a polynomial with the constant b, f'(-1) given (use 1: cube root and a negative a, as the model; published:
# cbrt(x)(b - x), cbrt(x)(x^2 + b), sqrt(x)(x + b)); options = small integers (1/3 dropped: 5; cbrt(-1) taken as 1: -1; the 2 of (2x)' lost: 8)
Q('f6q10', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(-1)=1$ ، فإنّ قيمة الثابت $b$ هي:", (r'\sqrt[3]{x}\,(2x+b)', x**R(1, 3)*(2*x+b))),
  [O('11', 11), O('5', 5), O('-1', -1), O('8', 8)],
  r"$f'(x)=\frac13x^{-\frac23}(2x+b)+\sqrt[3]{x}\cdot2$" "\n"
  r"$f'(-1)=\dfrac{b-2}{3}+2(-1)=\dfrac{b-2}{3}-2=1 \Rightarrow b-2=9 \Rightarrow b=11$",
  truth=lambda: solve(diff(-(-x)**R(1, 3)*(2*x+b), x).subs(x, -1)-1, b)[0], tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [7e1] 2026 #12: use 2, a quantity a - k/(t + c) in a new context (a baby's mass in its first months; published: a ball's speed 48/(t + 3)^2,
# a patient's temperature 37 + 3/(t + 1)^2), units in the stem and the options; options = sign x the denominator not squared (12/4 = 3)
Q('f6q11', U3[2], 'medium',
  F(r"إذا أمكن التعبير عن كتلة طفل رضيع في أشهره الأولى بالاقتران: $M(t)=«0»$ ، حيث $t$ الزمن بالأشهر، و $M$ الكتلة بالكيلوغرامات، فإنّ معدّل تغيّر كتلة الطفل عندما $t=2$ هو:",
    (r'9-\frac{12}{t+2}', 9-12/(t+2))),
  [O(r'\frac{3}{4}', R(3, 4), units='kg/month'), O(r'-\frac{3}{4}', -R(3, 4), units='kg/month'), O('3', 3, units='kg/month'), O('-3', -3, units='kg/month')],
  r"$M'(t)=0-12\cdot\dfrac{-1}{(t+2)^2}=\dfrac{12}{(t+2)^2}$" "\n"
  r"$M'(2)=\dfrac{12}{(2+2)^2}=\dfrac{12}{16}=\frac34\ \text{kg/month}$",
  truth=diff(9-12/(t+2), t).subs(t, 2), tag='معدل التغير في سياق حياتي'),
# [7c4] 2024 #4: g = -1/f with f(3), f'(3) read from ONE piecewise-linear graph (x = 3 on the rising piece of slope 3, f(3) = 2; published: g'(2), g'(1));
# options = sign x f^2 vs f in the denominator
Q('f6q12', U3[2], 'medium',
  r"يُمثّل الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كان: $g(x)=\dfrac{-1}{f(x)}$ ، فإنّ $g'(3)$ هي:",
  [O(r'\frac{3}{4}', R(3, 4)), O(r'-\frac{3}{4}', -R(3, 4)), O(r'\frac{3}{2}', R(3, 2)), O(r'-\frac{3}{2}', -R(3, 2))],
  r"$g'(x)=\dfrac{f'(x)}{(f(x))^2}$ ، ومن الشكل: $f(3)=2$ ، و $f'(3)=3$ (ميل القطعة من $(2,-1)$ إلى $(4,5)$)" "\n"
  r"$g'(3)=\dfrac{3}{2^2}=\frac34$",
  truth=lambda: (lambda fv, fs: fs(3)/fv(3)**2)(*pw(F6Q12)),
  figure=figure('f6q12', fig_one(F6Q12, (0, 6), (-2, 5), (0.2, 3.6)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [8d1] 2026 #15: use 2, x = a csc t, y = b cot t + c at a special t: x = 4 csc t, y = 2 cot t + 1 at pi/4 (published: 2 csc t, cot t + 3 at pi/6;
# 3 csc t, cot t - 2 at pi/3); options = dy/dx vs dx/dy x (csc t)' taken as -csc^2 t
Q('f6q13', U3[3], 'medium',
  r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=4\csc t$ ، $y=2\cot t+1$ ، حيث: $0<t<\pi$ ، فإنّ $\dfrac{dy}{dx}$ عندما $t=\frac{\pi}{4}$ هو:",
  [O(r'\frac{\sqrt{2}}{2}', sqrt(2)/2), O(r'\sqrt{2}', sqrt(2)), O(r'\frac{1}{2}', R(1, 2)), O('2', 2)],
  r"$\dfrac{dx}{dt}=-4\csc t\cot t$ ، $\dfrac{dy}{dt}=-2\csc^2t$" "\n"
  r"عند $t=\frac{\pi}{4}$: $\csc t=\sqrt2$ ، $\cot t=1$: $\dfrac{dy}{dx}=\dfrac{-2(2)}{-4\sqrt2}=\dfrac{1}{\sqrt2}=\dfrac{\sqrt2}{2}$",
  truth=(diff(2*cot(t)+1, t)/diff(4*csc(t), t)).subs(t, pi/4), tag='مشتقة المعادلات الوسيطية'),
# [8a] 2023 #1: f'(x) of e^(root), here e^(sqrt(x^3)) = e^(x^(3/2)) (the model has the cube root; published: the fourth root, cbrt(x^2));
# options = coefficient 3/2 vs 2/3 x the root in the numerator vs the denominator (exponent 1/2 written -1/2)
Q('f6q14', U3[3], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، فإنّ $f'(x)$ هي:", (r'e^{\sqrt{x^{3}}}', exp(sqrt(x**3)))),
  [O(r'\frac{3\sqrt{x}}{2}e^{\sqrt{x^{3}}}', 3*sqrt(x)/2*exp(sqrt(x**3))), O(r'\frac{2\sqrt{x}}{3}e^{\sqrt{x^{3}}}', 2*sqrt(x)/3*exp(sqrt(x**3))),
   O(r'\frac{3}{2\sqrt{x}}e^{\sqrt{x^{3}}}', 3/(2*sqrt(x))*exp(sqrt(x**3))), O(r'\frac{2}{3\sqrt{x}}e^{\sqrt{x^{3}}}', 2/(3*sqrt(x))*exp(sqrt(x**3)))],
  r"$\sqrt{x^3}=x^{\frac32}$ ، ومشتقته: $\frac32x^{\frac12}=\frac32\sqrt x$" "\n"
  r"$f'(x)=e^{\sqrt{x^{3}}}\cdot\frac{3\sqrt{x}}{2}=\frac{3\sqrt{x}}{2}e^{\sqrt{x^{3}}}$",
  truth=Dx(exp(sqrt(x**3))), tag='مشتقة الاقتران الأسي'),
# [8h1] 2025 #9: h = root of (c + k f^m) from f(a), f'(a): sqrt(1 + 3 f^2) with f(5) = -1, f'(5) = 2 (published: cbrt(9 + 2f^2), sqrt(5 + f^3));
# options = sign (f(5) negative) x the factor 2 of (f^2)' lost
Q('f6q15', U3[3], 'medium',
  r"إذا كان: $h(x)=\sqrt{1+3(f(x))^{2}}$ ، وكان: $f(5)=-1$ ، $f'(5)=2$ ، فإنّ $h'(5)$ هي:",
  [O('-3', -3), O('3', 3), O(r'-\frac{3}{2}', -R(3, 2)), O(r'\frac{3}{2}', R(3, 2))],
  r"$h'(x)=\dfrac{1}{2\sqrt{1+3(f(x))^2}}\cdot6f(x)f'(x)$" "\n"
  r"$h'(5)=\dfrac{6(-1)(2)}{2\sqrt{1+3(-1)^2}}=\dfrac{-12}{4}=-3$",
  truth=(diff(sqrt(1+3*X**2), X)*2).subs(X, -1), tag='قاعدة السلسلة من قيم معطاة'),
# [9a1] 2026 #16: use 1, a^x ln y = x/y - c with a new base and constant: 6^x ln y = x/y - 2, y = 1 gives x = 2 at once (published bases 2, 5, 7, 5;
# paper 4: 3^x ln y = y - x); options = unit fractions (the -x y' term dropped: 1/36; sign slip in the quotient rule: 1/34; the x of x y' lost: 1/37)
Q('f6q16', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عندما $y=1$ هو:", (r'6^{x}\ln y', 6**x*log(y)), (r'\frac{x}{y}-2', x/y-2)),
  [O(r'\frac{1}{38}', R(1, 38)), O(r'\frac{1}{36}', R(1, 36)), O(r'\frac{1}{34}', R(1, 34)), O(r'\frac{1}{37}', R(1, 37))],
  r"$y=1 \Rightarrow 6^x\ln1=x-2 \Rightarrow 0=x-2 \Rightarrow x=2$" "\n"
  r"$6^x\ln6\cdot\ln y+6^x\cdot\dfrac{y'}{y}=\dfrac{y-xy'}{y^2}$ ، وعند $(2,\,1)$: $36y'=1-2y' \Rightarrow 38y'=1 \Rightarrow y'=\frac{1}{38}$",
  truth=imp(6**x*log(y)-x/y+2, (2, 1)), tag='الاشتقاق الضمني عند نقطة'),
# [l4e] E (expected; WB u3-l4 #10), template 2026 #16: slope of an ellipse x^2/32 + y^2/50 = 1 at (4, 5) (each term 1/2 at the point), a fractional slope
# (published: x^2/2 + y^2/18 = 1 at (1, 3) -> -3); options = sign x reciprocal
Q('f6q17', U3[4], 'easy',
  F(r"ميل المماس لمنحنى العلاقة: $«0»=1$ عند النقطة $(4,\,5)$ هو:", (r'\frac{x^{2}}{32}+\frac{y^{2}}{50}', x**2/32+y**2/50)),
  [O(r'-\frac{5}{4}', -R(5, 4)), O(r'\frac{5}{4}', R(5, 4)), O(r'-\frac{4}{5}', -R(4, 5)), O(r'\frac{4}{5}', R(4, 5))],
  r"$\dfrac{2x}{32}+\dfrac{2y}{50}\cdot\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-\dfrac{2x}{32}\cdot\dfrac{50}{2y}=-\dfrac{25x}{16y}$" "\n"
  r"عند $(4,\,5)$: $\dfrac{dy}{dx}=-\dfrac{25(4)}{16(5)}=-\frac54$",
  truth=imp(x**2/32+y**2/50-1, (4, 5)), tag='الاشتقاق الضمني عند نقطة'),
# [10e] 2025s #12: particle on y = k/(c + x^2) (the WB u3-l5 #6 form; published: 20/(1 + x^2), 36/(3 + sqrt x), 12/(1 + sqrt x)): 16/(x^2 + 4),
# dx/dt = 3 cm/s at x = 2 cm; options = sign x the factor 2 of (x^2)' lost
Q('f6q18', U3[5], 'medium',
  F(r"يتحرّك جُسيم على منحنى الاقتران: $f(x)=«0»$ . إذا كان معدّل تغيّر الإحداثي $x$ هو $3\ \text{cm/s}$ ، فإنّ معدّل تغيّر الإحداثي $y$ عندما $x=2\ \text{cm}$ هو:",
    (r'\frac{16}{x^{2}+4}', 16/(x**2+4))),
  [O('-3', -3, units='cm/s'), O('3', 3, units='cm/s'), O(r'-\frac{3}{2}', -R(3, 2), units='cm/s'), O(r'\frac{3}{2}', R(3, 2), units='cm/s')],
  r"$y=\dfrac{16}{x^2+4} \Rightarrow \dfrac{dy}{dt}=\dfrac{-16\cdot2x}{(x^2+4)^2}\cdot\dfrac{dx}{dt}$" "\n"
  r"عند $x=2$: $\dfrac{dy}{dt}=\dfrac{-64}{64}\times3=-3\ \text{cm/s}$",
  truth=diff(16/(x**2+4), x).subs(x, 2)*3, tag='معدلات مرتبطة: جسيم على منحنى'),
# ---------------- unit 4
# [11a] 2023 #18 (use 2): i^n x sqrt(-k^2) with a year as the power, here n = 2 (mod 4) so the answer is imaginary (published: 2023 -> 3 mod 4,
# 2025 -> 1 mod 4, both real answers); options = sign (i^2022 = -1 vs 1) x real vs imaginary (sqrt(-64) = 8i vs 8)
Q('f6q19', U4[1], 'easy',
  F(r"قيمة المقدار: $«0»$ هي:", (r'i^{2022}\times\sqrt{-64}', I**2022*sqrt(-64))),
  [O('-8i', -8*I), O('8i', 8*I), O('-8', -8), O('8', 8)],
  r"$2022=4\times505+2$ ، فـ $i^{2022}=i^2=-1$ ، و $\sqrt{-64}=8i$" "\n" r"$(-1)\times8i=-8i$",
  truth=I**2022*sqrt(-64), tag='قوى i', lead=NOTE_I(19, 25)),
# [11o] 2026 #24: smaller angle between two numbers in the 2nd and 1st quadrants (use 3 of 3; paper 1: 1st and 3rd), the difference of the
# arguments below pi; options = the arguments added, the reference angles subtracted, Arg z1 alone (as the model's |Arg z| alone)
Q('f6q20', U4[1], 'medium',
  r"إذا كان: $z_1=-2+2i$ ، $z_2=3+\sqrt{3}\,i$ ، فإنّ قياس الزاوية الصغرى المحصورة بين $z_1$ و $z_2$ هو:",
  [O(r'\frac{7\pi}{12}', 7*P/12), O(r'\frac{11\pi}{12}', 11*P/12), O(r'\frac{\pi}{12}', P/12), O(r'\frac{3\pi}{4}', 3*P/4)],
  r"$\text{Arg}(z_1)=\pi-\frac{\pi}{4}=\frac{3\pi}{4}$ (الربع الثاني) ، $\text{Arg}(z_2)=\frac{\pi}{6}$ (الربع الأول)" "\n"
  r"الزاوية الصغرى: $\frac{3\pi}{4}-\frac{\pi}{6}=\frac{9\pi-2\pi}{12}=\frac{7\pi}{12}$ (وهي أقل من $\pi$)",
  truth=smaller_angle(-2+2*I, 3+sqrt(3)*I), tag='الزاوية بين عددين مركبين'),
# [12F] 2026r #21 (z/w): first item of the shared stem, w/z (form 6 of the ten pairs); options = the 2 x 2 grid of two slips:
# i^2 = +1 in the numerator (4 + 4i) and the numerator multiplied by z instead of its conjugate (4 + i), both (-1 + i)
Q('f6q21', U4[2], 'easy',
  r"ناتج $\dfrac{w}{z}$ بالصورة القياسية هو:",
  [O('-1+4i', -1+4*I), O('4+4i', 4+4*I), O('4+i', 4+I), O('-1+i', -1+I)],
  r"$\dfrac{w}{z}=\dfrac{3+5i}{1-i}\cdot\dfrac{1+i}{1+i}=\dfrac{3+3i+5i+5i^2}{1+1}$" "\n" r"$\dfrac{-2+8i}{2}=-1+4i$",
  truth=simplify((3+5*I)/(1-I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=1-i$ ، $w=3+5i$", 21, 22)),
# [12F] 2026 #21 (zw): second item of the shared stem, z^2 + w (form 6); options = real part (i^2 = +1 in the square: 5) x imaginary part
# (the middle term -2i taken as +2i: 7), as the model
Q('f6q22', U4[2], 'medium',
  r"ناتج $z^{2}+w$ هو:",
  [O('3+3i', 3+3*I), O('5+3i', 5+3*I), O('3+7i', 3+7*I), O('5+7i', 5+7*I)],
  r"$z^2=(1-i)^2=1-2i+i^2=-2i$" "\n" r"$z^2+w=-2i+3+5i=3+3i$",
  truth=expand((1-I)**2+3+5*I), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12j1] 2026 #23 (use 1): quadratic with the complex root 2 - 5i (a > 0, as the model; published roots 1 + 3i, -2 + i, 3 - i, -1 + 2i, 3 - 2i;
# paper 5: x^2 + 8x + 25); options = sign of the sum x sum and product swapped, as the model
Q('f6q23', U4[2], 'easy',
  r"المعادلة التربيعية التي أحد جذريها العدد المركّب $(2-5i)$ هي:",
  [O(r'x^{2}-4x+29=0', x**2-4*x+29, 'rel'), O(r'x^{2}+4x+29=0', x**2+4*x+29, 'rel'),
   O(r'x^{2}-29x+4=0', x**2-29*x+4, 'rel'), O(r'x^{2}+29x+4=0', x**2+29*x+4, 'rel')],
  r"الجذر الآخر هو المرافق $2+5i$ ، المجموع $4$ والضرب $(2-5i)(2+5i)=4+25=29$" "\n" r"$x^2-4x+29=0$",
  truth=expand((x-(2-5*I))*(x-(2+5*I))), tag='معادلة تربيعية بمعلومية جذر مركب'),
# [12d] 2024s #24: (a - bi)^3 in standard form, (3 - 2i)^3 (published: (3 - i)^3, (1 + 2i)^3, (2 - i)^3); options = 2 x 2 of i^2 = +1 slips:
# in the squaring (15 - 62i) x in the second product (39 - 46i), both (63 - 62i)
Q('f6q24', U4[2], 'easy',
  F(r"ناتج: $«0»$ هو:", (r'(3-2i)^{3}', (3-2*I)**3)),
  [O('-9-46i', -9-46*I), O('15-62i', 15-62*I), O('39-46i', 39-46*I), O('63-62i', 63-62*I)],
  r"$(3-2i)^2=9-12i+4i^2=5-12i$" "\n" r"$(5-12i)(3-2i)=15-10i-36i+24i^2=15-24-46i=-9-46i$",
  truth=expand((3-2*I)**3), tag='قوى العدد المركب'),
# [13d] 2025 #25: annulus centred on the imaginary axis (the number 2i), inner circle dashed and outer circle solid (published centres
# -1 - 2i, -1 + i, 1 - 2i, 1 + i, -2 + i); options = centre sign x which circle is strict
IndexQ('f6q25', U4[3], 'medium',
  r"متباينة المحل الهندسي (بدلالة $z$) التي تُمثِّل المنطقة المُظلَّلة في الشكل الآتي هي:",
  [T(r'$1<|z-2i|\le3$', R6_25),
   T(r'$1\le|z-2i|<3$', both(outside(C6_25, 1), disk(C6_25, 3, strict=True))),
   T(r'$1<|z+2i|\le3$', both(outside(-C6_25, 1, strict=True), disk(-C6_25, 3))),
   T(r'$1\le|z+2i|<3$', both(outside(-C6_25, 1), disk(-C6_25, 3, strict=True)))],
  r"المركز $(0,2)$ أي العدد $2i$ ، فنكتب $|z-2i|$" "\n"
  r"الدائرة الداخلية (نصف القطر $1$) متقطّعة: $1<$ ، والخارجية (نصف القطر $3$) متصلة: $\le3$",
  truth=region_truth(R6_25, PR6_25, 6), figure=figure('f6q25', fig_region2(R6_25, PR6_25, 6), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
