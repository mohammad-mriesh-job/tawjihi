"""Full-year mock paper 17, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F17Q13 = [(0, 3), (3, 6), (6, 3)]               # f17q13: graph of f; x = 4 lies on the falling piece of slope -1
G17Q13 = [(0, 4), (3, 1), (5, 5), (6, 4)]       # f17q13: graph of g; x = 4 lies on the rising piece of slope 2, g(4) = 3


A17 = [
# ---------------- unit 1
# [a7] E (expected; WB u1-l1 #8), template 2026 #1: quartic with the common factor x -> complete factorisation, here the cubic factor has the
# zeros -2, 3 and 1/3 (published: 2x^4 - 3x^3 - 8x^2 - 3x with the zeros -1, 3, -1/2); options = signs of (x + 2)(x - 3) x sign of (3x - 1)
Q('f17q1', U1[1], 'medium',
  F(r"التحليل الكامل لكثير الحدود: $«0»$ هو:", (r'3x^{4}-4x^{3}-17x^{2}+6x', 3*x**4-4*x**3-17*x**2+6*x)),
  [O(r'x(x+2)(x-3)(3x-1)', x*(x+2)*(x-3)*(3*x-1)), O(r'x(x-2)(x+3)(3x-1)', x*(x-2)*(x+3)*(3*x-1)),
   O(r'x(x+2)(x-3)(3x+1)', x*(x+2)*(x-3)*(3*x+1)), O(r'x(x-2)(x+3)(3x+1)', x*(x-2)*(x+3)*(3*x+1))],
  r"$f(x)=x(3x^3-4x^2-17x+6)$ ، و $f_1(-2)=-24-16+34+6=0$ ، فالعامل $(x+2)$" "\n"
  r"بالقسمة: $3x^3-4x^2-17x+6=(x+2)(3x^2-10x+3)=(x+2)(x-3)(3x-1)$",
  truth=3*x**4-4*x**3-17*x**2+6*x, tag='التحليل الكامل لكثير حدود'),
# [b2] E (expected; WB u1-l1 #1), template 2026 #3: division by (3x + 2) (published divisors 2x + 3 and 2x - 3): quotient and remainder;
# options = quotient divided by 3 or not x remainder divided by 3 or not
Q('f17q2', U1[1], 'medium',
  F(r"عند قسمة $f(x)=«0»$ على $(3x+2)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r$ هما:", (r'6x^{3}+x^{2}+7x+2', 6*x**3+x**2+7*x+2)),
  [O(r'q(x)=2x^{2}-x+3,\ r=-4', Tuple(2*x**2-x+3, -4), 'pairs'), O(r'q(x)=6x^{2}-3x+9,\ r=-4', Tuple(6*x**2-3*x+9, -4), 'pairs'),
   O(r'q(x)=2x^{2}-x+3,\ r=-\frac{4}{3}', Tuple(2*x**2-x+3, -R(4, 3)), 'pairs'), O(r'q(x)=6x^{2}-3x+9,\ r=-\frac{4}{3}', Tuple(6*x**2-3*x+9, -R(4, 3)), 'pairs')],
  r"صفر المقسوم عليه $-\frac23$ ، وبالقسمة التركيبية: $6,\ 1,\ 7,\ 2 \to 6,\ -3,\ 9,\ -4$" "\n"
  r"$f(x)=\left(x+\frac23\right)(6x^2-3x+9)-4=(3x+2)(2x^2-x+3)-4$",
  truth=lambda: Tuple(*div(6*x**3+x**2+7*x+2, 3*x+2, x)), tag='ناتج القسمة والباقي بالقسمة التركيبية'),
# [p1] 2026 #2: (ax + b)/(x + c)^2, which is the decomposition; use 2 of 2: the denominator written (1 - x)^2 = (x - 1)^2 (published denominators
# (x + 2)^2, (x - 2)^2, (x - 3)^2, (x - 5)^2, all written (x - c)^2 or (x + c)^2); options = A's sign lost when (1 - x) is turned into (x - 1)
# x A and B swapped
Q('f17q3', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{3x+2}{(1-x)^{2}}', (3*x+2)/(1-x)**2)),
  [O(r'\frac{3}{x-1}+\frac{5}{(x-1)^{2}}', 3/(x-1)+5/(x-1)**2), O(r'-\frac{3}{x-1}+\frac{5}{(x-1)^{2}}', -3/(x-1)+5/(x-1)**2),
   O(r'\frac{5}{x-1}+\frac{3}{(x-1)^{2}}', 5/(x-1)+3/(x-1)**2), O(r'\frac{5}{x-1}-\frac{3}{(x-1)^{2}}', 5/(x-1)-3/(x-1)**2)],
  r"$(1-x)^2=(x-1)^2$ ، و $3x+2=A(x-1)+B$" "\n"
  r"$x=1 \Rightarrow B=5$ ، ومعامل $x$: $A=3$ ، إذن: $\dfrac{3}{x-1}+\dfrac{5}{(x-1)^2}$",
  truth=(3*x+2)/(1-x)**2, tag='تجزئة: عامل خطي مكرر'),
# ---------------- unit 2
# [i12] E (expected; WB u2-l1 #10), template 2026 #6: tan x + tan y = sin(x + y)/(cos x cos y) (the book's sum; published: tan A - tan B);
# options = sum vs difference in the numerator x denominator cos x cos y vs sin x sin y (tan read as cos/sin: the cot identity)
Q('f17q4', U2[1], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\tan x+\tan y', tan(x)+tan(y))),
  [O(r'\frac{\sin(x+y)}{\cos x\cos y}', sin(x+y)/(cos(x)*cos(y))), O(r'\frac{\sin(x-y)}{\cos x\cos y}', sin(x-y)/(cos(x)*cos(y))),
   O(r'\frac{\sin(x+y)}{\sin x\sin y}', sin(x+y)/(sin(x)*sin(y))), O(r'\frac{\sin(x-y)}{\sin x\sin y}', sin(x-y)/(sin(x)*sin(y)))],
  r"$\tan x+\tan y=\dfrac{\sin x}{\cos x}+\dfrac{\sin y}{\cos y}=\dfrac{\sin x\cos y+\cos x\sin y}{\cos x\cos y}$" "\n"
  r"والبسط هو $\sin(x+y)$ ، إذن: $\dfrac{\sin(x+y)}{\cos x\cos y}$",
  truth=tan(x)+tan(y), tag='تبسيط باستعمال متطابقات المجموع والفرق'),
# [d12] E (expected; WB u2-l2 #17-18), template 2026 #6: 2/(cot 2x + tan 2x) -> sin 4x (published: (cot 3x - tan 3x)/(cot 3x + tan 3x) -> cos 6x);
# options = angle doubled or not x numerator cos^2 + sin^2 = 1 vs cos^2 - sin^2 (tan instead of sin)
Q('f17q5', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{2}{\cot 2x+\tan 2x}', 2/(cot(2*x)+tan(2*x)))),
  [O(r'\sin 4x', sin(4*x)), O(r'\sin 2x', sin(2*x)), O(r'\tan 4x', tan(4*x)), O(r'\tan 2x', tan(2*x))],
  r"$\cot2x+\tan2x=\dfrac{\cos^22x+\sin^22x}{\sin2x\cos2x}=\dfrac{1}{\sin2x\cos2x}$" "\n"
  r"$\dfrac{2}{\cot2x+\tan2x}=2\sin2x\cos2x=\sin4x$",
  truth=2/(cot(2*x)+tan(2*x)), tag='التبسيط بمتطابقات ضعف الزاوية'),
# [d9] E (expected; WB u2-l2 #10-12), template 2026 #5: product to sum with cos cos (published: sin cos, sin sin, cos sin, 2 sin sin),
# cos 127.5 cos 7.5 = (1/2)(cos 120 + cos 135); options = sign (the sin sin formula with the minus, or cos 135 taken positive) x factor 1/2
Q('f17q6', U2[2], 'medium',
  r"قيمة المقدار: $\cos127.5^\circ\cos7.5^\circ$ هي:",
  [O(r'-\frac{1+\sqrt{2}}{4}', -(1+sqrt(2))/4), O(r'\frac{\sqrt{2}-1}{4}', (sqrt(2)-1)/4),
   O(r'-\frac{1+\sqrt{2}}{2}', -(1+sqrt(2))/2), O(r'\frac{\sqrt{2}-1}{2}', (sqrt(2)-1)/2)],
  r"$\cos A\cos B=\frac12\left[\cos(A-B)+\cos(A+B)\right]=\frac12\left[\cos120^\circ+\cos135^\circ\right]$" "\n"
  r"$\frac12\left(-\frac12-\frac{\sqrt2}{2}\right)=-\dfrac{1+\sqrt2}{4}$",
  truth=cos(deg(R(255, 2)))*cos(deg(R(15, 2))), tag='تحويل الضرب إلى مجموع'),
# [e1] 2026 #7: quadratic in a trig ratio with one root rejected, single answer; use 1 of 2: a quadratic in tan x, tan x (tan x + 1) = 0 on the
# OPEN interval (0, pi), where tan x = 0 has no solution (x = 0, pi excluded) and tan x = -1 gives 3 pi/4 (published: cos x, sin x quadratics);
# options = sign slip in the factor (tan x = 1: pi/4) x the excluded endpoints 0, pi taken
IndexQ('f17q7', U2[3], 'easy',
  F(r"حلّ المعادلة: $«0»=0$ في الفترة $(0,\,\pi)$ هو:", (r'\tan^{2}x+\tan x', tan(x)**2+tan(x))),
  [O(st(r'\frac{3\pi}{4}'), S_(3*P/4), 'set'), O(st(r'\frac{\pi}{4}'), S_(P/4), 'set'),
   O(st('0', r'\frac{3\pi}{4}', r'\pi'), S_(0, 3*P/4, P), 'set'), O(st('0', r'\frac{\pi}{4}', r'\pi'), S_(0, P/4, P), 'set')],
  r"$\tan x(\tan x+1)=0$: $\tan x=0$ مرفوض (حلوله $0,\ \pi$ خارج الفترة المفتوحة)" "\n"
  r"$\tan x=-1 \Rightarrow x=\pi-\frac{\pi}{4}=\frac{3\pi}{4}$",
  truth=lambda vals: only(vals, lambda v_: v_ == sols(tan(x)**2+tan(x), 0, pi, closed_lo=False)), tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
# [e22] E (expected), template 2026 #7: use 2 of 2, cos 2x with sin x on [0, pi]: cos 2x - 3 sin x = -1 -> (2 sin x - 1)(sin x + 2) = 0,
# sin x = -2 rejected (published: cos 2x - 5 sin x = 3, cos 2x + 7 sin x = 4, cos 2x - 3 cos x = 1; f11q7: cos 2x + 5 cos x = 2);
# options = list: cos 2x written 2 sin^2 x - 1 (s(2s - 3) = 0: 0, pi), the reference angle of cos 1/2 (pi/3, 2pi/3), the second solution in [0, pi] forgotten
Q('f17q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=-1$ في الفترة $[0,\,\pi]$ هي:", (r'\cos 2x-3\sin x', cos(2*x)-3*sin(x))),
  [O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'), O(st('0', r'\pi'), S_(0, P), 'set'),
   O(st(r'\frac{\pi}{3}', r'\frac{2\pi}{3}'), S_(P/3, 2*P/3), 'set'), O(st(r'\frac{\pi}{6}'), S_(P/6), 'set')],
  r"$1-2\sin^2x-3\sin x=-1 \Rightarrow 2\sin^2x+3\sin x-2=0 \Rightarrow (2\sin x-1)(\sin x+2)=0$" "\n"
  r"$\sin x=-2$ مرفوض، و $\sin x=\frac12 \Rightarrow x=\frac{\pi}{6},\ \frac{5\pi}{6}$",
  truth=lambda: sols(cos(2*x)-3*sin(x)+1, 0, pi, closed_hi=True), tag='معادلة باستعمال متطابقة ضعف الزاوية'),
# ---------------- unit 3
# [6a4] 2024s #3: f'(0) of k sin(x/a) + a trig value that is a constant, here 3 sin(x/4) + tan(pi/4) (the model's sin(x/2) + cos(pi/2) gives 1/2; published: sin(x/3) + cos(pi/3));
# options = chain factor 1/4 kept or dropped x the constant tan(pi/4) differentiated (sec^2(pi/4) = 2) or not
Q('f17q9', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(0)$ هي:", (r'3\sin\frac{x}{4}+\tan\frac{\pi}{4}', 3*sin(x/4)+tan(pi/4))),
  [O(r'\frac{3}{4}', R(3, 4)), O('3', 3), O(r'\frac{11}{4}', R(11, 4)), O('5', 5)],
  r"$\tan\frac{\pi}{4}=1$ ثابت مشتقته صفر، و $f'(x)=3\cdot\frac14\cos\frac{x}{4}=\frac34\cos\frac{x}{4}$" "\n"
  r"$f'(0)=\frac34\cos0=\frac34$",
  truth=Dx(3*sin(x/4)+tan(pi/4)).subs(x, 0), tag='مشتقات الاقترانات المثلثية'),
# [6f2] 2025s #5: slope of the normal to b^(linear) at the point where the exponent is 0, here an INCREASING exponent 3x - 6 (published:
# 7^(3 - x), 3^(1 - 2x)); options = tangent vs normal slope x sign
Q('f17q10', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ ميل العمودي على المماس لمنحنى الاقتران $f(x)$ عندما $x=2$ هو:", (r'2^{3x-6}', 2**(3*x-6))),
  [O(r'-\frac{1}{3\ln 2}', -1/(3*log(2))), O(r'\frac{1}{3\ln 2}', 1/(3*log(2))), O(r'3\ln 2', 3*log(2)), O(r'-3\ln 2', -3*log(2))],
  r"$f'(x)=2^{3x-6}\cdot\ln2\cdot3$ ، و $f'(2)=2^0\cdot3\ln2=3\ln2$ (ميل المماس)" "\n"
  r"ميل العمودي $=-\dfrac{1}{3\ln2}$",
  truth=-1/Dx(2**(3*x-6)).subs(x, 2), tag='مشتقة الاقتران الأسي'),
# [7g] 2026 #10: root times a polynomial with the constant b, f'(a) given -> b; use 1 of 2: the FIFTH root times a quadratic, at 1 (published:
# cube roots at -1, square roots at 4 and 9, the fourth root at 1; f14q11: cube root at -8); options = small integers (the 1/5 of the root
# dropped: 2; the second term of the product rule dropped: -4; the 2 not multiplied by 5 when clearing the fraction: -2)
Q('f17q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان: $f'(1)=1$ ، فإنّ قيمة الثابت $b$ هي:", (r'\sqrt[5]{x}\,(x^{2}-b)', x**R(1, 5)*(x**2-b))),
  [O('6', 6), O('2', 2), O('-4', -4), O('-2', -2)],
  r"$f'(x)=\dfrac{1}{5\sqrt[5]{x^4}}(x^2-b)+\sqrt[5]{x}\cdot2x$" "\n"
  r"$f'(1)=\dfrac{1-b}{5}+2=1 \Rightarrow 1-b=-5 \Rightarrow b=6$",
  truth=lambda: solve(Dx(x**R(1, 5)*(x**2-b)).subs(x, 1)-1, b)[0], tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [7b1] 2023 #5: f'''(x) when f'(x) is a rational expression to split first, here a quotient by 2x (published: by x^2 and x^3);
# options = sign x one derivative too many (f^(4) = -18/x^4)
Q('f17q12', U3[2], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، $x\ne0$ ، فإنّ $f'''(x)$ هي:", (r'\frac{x^{2}+6}{2x}', (x**2+6)/(2*x))),
  [O(r'\frac{6}{x^{3}}', 6/x**3), O(r'-\frac{6}{x^{3}}', -6/x**3), O(r'-\frac{18}{x^{4}}', -18/x**4), O(r'\frac{18}{x^{4}}', 18/x**4)],
  r"$f'(x)=\dfrac{x}{2}+3x^{-1}$ ، $f''(x)=\dfrac12-3x^{-2}$" "\n"
  r"$f'''(x)=6x^{-3}=\dfrac{6}{x^3}$",
  truth=diff((x**2+6)/(2*x), x, 2), tag='المشتقات العليا'),
# [8k1] 2026 #14: two piecewise-linear graphs (figure), h = 2f - g^2 (use 1 of 3; f11q14: (f - g)^2; published: f^2 - g, g^2 + 3f, f^2 + g^2);
# x = 4 lies inside a piece of both graphs, f'(4) = -1, g(4) = 3, g'(4) = 2; options = sign of f'(4) x sign of g'(4)
Q('f17q13', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=2f(x)-g^{2}(x)$ ، فإنّ $h'(4)$ هي:",
  [O('-14', -14), O('-10', -10), O('10', 10), O('14', 14)],
  r"$h'(x)=2f'(x)-2g(x)g'(x)$ ، ومن الشكل: $f'(4)=-1$ ، $g(4)=3$ ، $g'(4)=2$" "\n"
  r"$h'(4)=2(-1)-2(3)(2)=-2-12=-14$",
  truth=lambda: (lambda F_, G_: 2*F_[1](4)-2*G_[0](4)*G_[1](4))(pw(F17Q13), pw(G17Q13)),
  figure=figure('f17q13', draw_two(F17Q13, G17Q13, 6, 6, (1.5, 6.2), (3.25, 0.3)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [8c1] 2026r #8: x of the horizontal tangent of a^(quadratic), here a full trinomial opening downwards, 2^(5 - 4x - x^2) (published:
# 2^(4 - x^2), 4^(2x - x^2), 3^(x^2 + 4x)); options = list (the zeros 1 and -5 of the exponent, the sign slip 4 - 2x = 0 -> x = 2)
Q('f17q14', U3[3], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ قيمة $x$ التي يكون عندها لمنحنى الاقتران $f(x)$ مماس أفقيّ هي:", (r'2^{5-4x-x^{2}}', 2**(5-4*x-x**2))),
  [O('-2', -2), O('1', 1), O('-5', -5), O('2', 2)],
  r"$f'(x)=2^{5-4x-x^2}\cdot\ln2\cdot(-4-2x)$" "\n"
  r"$2^{5-4x-x^2}\ln2\ne0$ ، إذن: $-4-2x=0 \Rightarrow x=-2$",
  truth=lambda: solve(Dx(2**(5-4*x-x**2)), x)[0], tag='نقاط المماس الأفقي'),
# [8h1] 2025 #9 in the book's form WB u3-l3 #21 (sqrt(4 + 3f), m = 1): h = sqrt(1 + 3f) from f(2), f'(2) (published, all with f^2 or f^3:
# sqrt(1 + 3f^2), cbrt(9 + 2f^2), sqrt(5 + f^3)); options = the inner factor 3 kept or lost x the 1/2 of the root's derivative kept or lost
Q('f17q15', U3[3], 'medium',
  r"إذا كان: $h(x)=\sqrt{1+3f(x)}$ ، وكان: $f(2)=5$ ، $f'(2)=4$ ، فإنّ $h'(2)$ هي:",
  [O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{1}{2}', R(1, 2)), O('3', 3), O('1', 1)],
  r"$h'(x)=\dfrac{3f'(x)}{2\sqrt{1+3f(x)}}$ ، و $1+3f(2)=1+15=16$" "\n"
  r"$h'(2)=\dfrac{3(4)}{2\sqrt{16}}=\dfrac{12}{8}=\dfrac32$",
  truth=diff(sqrt(1+3*X), X).subs(X, 5)*4, tag='قاعدة السلسلة من قيم معطاة'),
# [l4c] E (expected; WB u3-l4 #4), template 2026 #16: 2y cos x = x cos y at (3pi/2, 5pi/2), where cos x and cos y vanish (published:
# x sin y - y cos x = 0 at (pi/2, pi), x cos y + y sin x = 0 at (pi, 3pi/2)); options = sign (the derivative of cos y taken +sin y y', or sin 3pi/2 = 1) x reciprocal
Q('f17q16', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $\left(\frac{3\pi}{2},\,\frac{5\pi}{2}\right)$ هي:", (r'2y\cos x', 2*y*cos(x)), (r'x\cos y', x*cos(y))),
  [O(r'-\frac{10}{3}', -R(10, 3)), O(r'\frac{10}{3}', R(10, 3)), O(r'-\frac{3}{10}', -R(3, 10)), O(r'\frac{3}{10}', R(3, 10))],
  r"$2y'\cos x-2y\sin x=\cos y-x\sin y\,y'$" "\n"
  r"عند النقطة: $\cos x=0$ ، $\sin x=-1$ ، $\cos y=0$ ، $\sin y=1$ ، فيكون: $5\pi=-\frac{3\pi}{2}y' \Rightarrow y'=-\frac{10}{3}$",
  truth=imp(2*y*cos(x)-x*cos(y), (3*pi/2, 5*pi/2)), tag='الاشتقاق الضمني عند نقطة'),
# [l4j] E (expected; WB u3-l4 #11), template 2026 #16: second derivative of x y^2 = 4 at (1, 2) (published: x^2 y + x = 6, y^2 = 2x^3);
# options = list (the term 2x(y')^2 dropped: 2; the 2yy' of the product rule on 2xyy' dropped: 1/2; quotient rule on y' = -y/(2x) reversed: -3/2)
Q('f17q17', U3[4], 'hard',
  F(r"إذا كان: $«0»=4$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عند النقطة $(1,\,2)$ تساوي:", (r'xy^{2}', x*y**2)),
  [O(r'\frac{3}{2}', R(3, 2)), O('2', 2), O(r'\frac{1}{2}', R(1, 2)), O(r'-\frac{3}{2}', -R(3, 2))],
  r"$y^2+2xyy'=0 \Rightarrow y'=-\dfrac{y}{2x}$ ، وعند $(1,\,2)$: $y'=-1$" "\n"
  r"$2yy'+2yy'+2x(y')^2+2xyy''=0 \Rightarrow -8+2+4y''=0 \Rightarrow y''=\dfrac32$",
  truth=imp(x*y**2-4, (1, 2), 2), tag='المشتقة الثانية بالاشتقاق الضمني'),
# [10h] 2026 #18: use 1 of 2, a cylindrical water heater (figure with height and diameter) drained in L/min, constant dh/dt in cm/min
# (published contexts: pool, milk vessel, tanks, a well, an oil barrel); options = L -> cm^3 conversion done or not x radius vs diameter
Q('f17q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي سخّان ماء أسطوانيَّ الشكل، ارتفاعه $100\ \text{cm}$ ، وطول قُطر قاعدته $40\ \text{cm}$. فُرِّغ الماء من السخّان بمعدّل $8\ \text{L/min}$ ، فإنّ معدّل تغيّر ارتفاع الماء في السخّان عند أيّ لحظة هو:",
  [O(r'-\frac{20}{\pi}', -20/pi, units='cm/min'), O(r'-\frac{5}{\pi}', -5/pi, units='cm/min'),
   O(r'-\frac{1}{50\pi}', -1/(50*pi), units='cm/min'), O(r'-\frac{1}{200\pi}', -1/(200*pi), units='cm/min')],
  r"$8\ \text{L/min}=8000\ \text{cm}^3\text{/min}$ ، و $r=20\ \text{cm}$" "\n"
  r"$V=\pi r^2h=400\pi h \Rightarrow -8000=400\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=-\dfrac{20}{\pi}\ \text{cm/min}$",
  truth=-R(8000)/(pi*20**2),
  figure=figure('f17q18', fig_tank(r'$40\ \mathrm{cm}$', r'$100\ \mathrm{cm}$'), 3.0, 3.2), tag='معدلات مرتبطة مع تحويل الوحدات'),
# ---------------- unit 4
# [l1a] E (expected; WB u4-l1 #1-6), template 2024s #18: a coefficient times the root of a negative integer, 2 sqrt(-45) (published: sqrt(-50/9));
# options = the root of 9 taken or not (6 vs 18) x the factor i kept or lost
Q('f17q19', U4[1], 'easy',
  F(r"قيمة $«0»$ في أبسط صورة هي:", (r'2\sqrt{-45}', 2*sqrt(-45))),
  [O(r'6\sqrt{5}i', 6*sqrt(5)*I), O(r'18\sqrt{5}i', 18*sqrt(5)*I), O(r'6\sqrt{5}', 6*sqrt(5)), O(r'18\sqrt{5}', 18*sqrt(5))],
  r"$\sqrt{-45}=\sqrt{45}\,\sqrt{-1}=\sqrt{9\times5}\,i=3\sqrt5\,i$" "\n"
  r"$2\sqrt{-45}=2\times3\sqrt5\,i=6\sqrt5\,i$",
  truth=2*sqrt(-45), tag='قوى i', lead=NOTE_I(19, 25)),
# [11j] 2025s #21: Arg(z - w) where z - w = -2 sqrt3 - 2i lands in the THIRD quadrant with reference angle pi/6 (published: purely imaginary twice,
# second quadrant with pi/4 and pi/3); options = the four angles with reference angle pi/6 (w - z or the quadrant ignored: pi/6; second-quadrant
# rule: 5pi/6; fourth quadrant: -pi/6)
Q('f17q20', U4[1], 'easy',
  r"إذا كان: $z=\sqrt{3}+2i$ ، و $w=3\sqrt{3}+4i$ ، فإنّ قيمة $\text{Arg}(z-w)$ هي:",
  [O(r'-\frac{5\pi}{6}', -5*P/6), O(r'\frac{5\pi}{6}', 5*P/6), O(r'\frac{\pi}{6}', P/6), O(r'-\frac{\pi}{6}', -P/6)],
  r"$z-w=-2\sqrt3-2i$ (الربع الثالث) ، وزاوية الإسناد: $\tan\alpha=\dfrac{2}{2\sqrt3}=\dfrac{1}{\sqrt3} \Rightarrow \alpha=\frac{\pi}{6}$" "\n"
  r"$\text{Arg}(z-w)=-\pi+\frac{\pi}{6}=-\frac{5\pi}{6}$",
  truth=arg(sqrt(3)+2*I-(3*sqrt(3)+4*I)), tag='السعة الرئيسة'),
# [12F] 2026 #20 (z + iw + k): first item of the shared stem, iz - w (form 3 of the ten pairs); options = real part (i^2 = -1 vs +1 in iz: 7 vs -1)
# x imaginary part (the minus distributed on 2i or not: -i vs 3i), as the model
Q('f17q21', U4[2], 'easy',
  r"ناتج $iz-w$ هو:",
  [O('7-i', 7-I), O('-1-i', -1-I), O('7+3i', 7+3*I), O('-1+3i', -1+3*I)],
  r"$iz=i(1-4i)=i-4i^2=4+i$" "\n" r"$iz-w=4+i-(-3+2i)=4+i+3-2i=7-i$",
  truth=expand(I*(1-4*I)-(-3+2*I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=1-4i$ ، $w=-3+2i$", 21, 22)),
# [12F] 2025s #22 (the modulus of an operation on the shared z, w): second item of the shared stem, |z - w| as a surd (form 3); options = the
# real part added instead of subtracted (2 sqrt10) x the imaginary part added (2 sqrt5); both = |z + w| = 2 sqrt2
Q('f17q22', U4[2], 'medium',
  r"قيمة $|z-w|$ هي:",
  [O(r'2\sqrt{13}', 2*sqrt(13)), O(r'2\sqrt{10}', 2*sqrt(10)), O(r'2\sqrt{5}', 2*sqrt(5)), O(r'2\sqrt{2}', 2*sqrt(2))],
  r"$z-w=(1-4i)-(-3+2i)=4-6i$" "\n" r"$|z-w|=\sqrt{4^2+(-6)^2}=\sqrt{52}=2\sqrt{13}$",
  truth=Abs((1-4*I)-(-3+2*I)), tag='المقياس والعمليات (نص مشترك)'),
# [12j1] 2026 #23: quadratic with a given complex root, use 2 of 2: a root with fractions, 3/2 + i/2, so the equation is written 2x^2 + ... = 0
# (published roots 1 + 3i, -2 + i, 3 - i, -1 + 2i, 3 - 2i, -5 + 2i, 2 - 5i; f11q24: -4 + i); options = sign of the sum x sum and product swapped
Q('f17q23', U4[2], 'easy',
  r"المعادلة التربيعية ذات المعاملات الحقيقية التي أحد جذريها العدد المركّب $\left(\frac{3}{2}+\frac{1}{2}i\right)$ هي:",
  [O(r'2x^{2}-6x+5=0', 2*x**2-6*x+5, 'rel'), O(r'2x^{2}+6x+5=0', 2*x**2+6*x+5, 'rel'),
   O(r'2x^{2}-5x+6=0', 2*x**2-5*x+6, 'rel'), O(r'2x^{2}+5x+6=0', 2*x**2+5*x+6, 'rel')],
  r"الجذر الآخر المرافق $\frac32-\frac12i$: المجموع $3$ ، والضرب $\frac94+\frac14=\frac52$" "\n"
  r"$x^2-3x+\frac52=0$ ، وبالضرب في $2$: $2x^2-6x+5=0$",
  truth=lambda: expand(2*(x-(R(3, 2)+I/2))*(x-(R(3, 2)-I/2))), tag='معادلة تربيعية بمعلومية جذر مركب'),
# [12b1] 2023 #22: the quotient of two numbers in trig form whose argument comes out NEGATIVE (pi/3 - 3pi/4 = -5pi/12; published quotients
# give pi/3, 5pi/12, 7pi/12); options = moduli divided vs subtracted x arguments subtracted vs added (13pi/12)
Q('f17q24', U4[2], 'easy',
  F(r"إذا كان: $z_1=«0»$ ، $z_2=«1»$ ، فإنّ $\dfrac{z_1}{z_2}$ هو:",
    (r'12\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right)', pol(12, P/3)), (r'4\left(\cos\frac{3\pi}{4}+i\sin\frac{3\pi}{4}\right)', pol(4, 3*P/4))),
  [O(trig('3', r'-\frac{5\pi}{12}'), pol(3, -5*P/12)), O(trig('3', r'\frac{13\pi}{12}'), pol(3, 13*P/12)),
   O(trig('8', r'-\frac{5\pi}{12}'), pol(8, -5*P/12)), O(trig('8', r'\frac{13\pi}{12}'), pol(8, 13*P/12))],
  r"عند القسمة نقسم المقياسين: $\frac{12}{4}=3$ ، ونطرح السعتين: $\frac{\pi}{3}-\frac{3\pi}{4}=\frac{4\pi}{12}-\frac{9\pi}{12}=-\frac{5\pi}{12}$",
  truth=pol(12, P/3)/pol(4, 3*P/4), tag='الضرب والقسمة بالصورة المثلثية'),
# [l3f] E (expected; WB u4-l3 #18), template 2023 #25 (loci in z): the number on both the circle |z + 3i| = 5 and the ray Arg(z - 2) = 3pi/4
# (published: |z - 2i| = 5 with Arg(z - 3) = pi/4); options = the other root (t = -3, on the backward extension: 5 - 3i), centre sign slip
# (|z - 3i| = 5: -4 + 6i), vertex sign slip (Arg(z + 2): -3 + i)
Q('f17q25', U4[3], 'medium',
  r"العدد المركّب $z$ الذي يُحقّق المعادلتين: $|z+3i|=5$ و $\text{Arg}(z-2)=\frac{3\pi}{4}$ معًا هو:",
  [O('2i', 2*I), O('5-3i', 5-3*I), O('-4+6i', -4+6*I), O('-3+i', -3+I)],
  r"على الشعاع: $z=(2-t)+ti$ ، $t>0$ ، فإنّ: $(2-t)^2+(t+3)^2=25$" "\n"
  r"$2t^2+2t-12=0 \Rightarrow t^2+t-6=0 \Rightarrow t=2$ (و $t=-3$ مرفوض) ، إذن $z=0+2i=2i$",
  truth=lambda: [2-t_+t_*I for t_ in solve((2-X)**2+(X+3)**2-25, X) if t_ > 0][0], tag='تقاطع محلين هندسيين'),
]
