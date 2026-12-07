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
EQ17_7 = [3*sin(x) - 4, 3*csc(x) - 4, 4*sin(x) - 3, 4*cot(x) - 3]   # f17q7: the four equations (= 0)
G17, H17 = Function('g'), Function('h')         # f17q11: the two factors known only by their values at x = 3


def no_sol17(e_):
    """f17q7: True when the equation e_ = 0 has no solution in [0, 2 pi) (csc, sec, cot written through sin, cos for sampling)."""
    return len(sols(e_.subs({csc(x): 1/sin(x), sec(x): 1/cos(x), cot(x): cos(x)/sin(x)}), 0, 2*pi)) == 0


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
# [n30-6] NEW idea (not in papers 1-10; first form f30q6): the double angle read as a difference of squares, cos 2x = (cos x - sin x)(cos x + sin x),
# then a factor cancels; here the common factor is hidden in the denominator, cos^2 x + sin x cos x = cos x (cos x + sin x), so the quotient
# leaves (cos x - sin x)/cos x = 1 - tan x (f30q6: cos 2x/(cos x - sin x) = cos x + sin x); source: as f30q6 (2008 book u2-l2, simplifying with
# the double-angle identities); template 2026 #6 «أيُّ الآتية مكافئ» ((cot 3x - tan 3x)/(cot 3x + tan 3x), several steps to one ratio): options =
# the cos 2x formula the right way round or reversed (sin^2 x - cos^2 x: overall sign) x the factor left (cos x - sin x) or the one cancelled
# (cos x + sin x: 1 + tan x)
Q('f17q6', U2[2], 'medium',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\cos 2x}{\cos^{2}x+\sin x\cos x}', cos(2*x)/(cos(x)**2+sin(x)*cos(x)))),
  [O(r'1-\tan x', 1-tan(x)), O(r'\tan x-1', tan(x)-1), O(r'1+\tan x', 1+tan(x)), O(r'-1-\tan x', -1-tan(x))],
  r"$\cos^2x+\sin x\cos x=\cos x(\cos x+\sin x)$ ، و $\cos2x=\cos^2x-\sin^2x=(\cos x-\sin x)(\cos x+\sin x)$" "\n"
  r"$\dfrac{(\cos x-\sin x)(\cos x+\sin x)}{\cos x(\cos x+\sin x)}=\dfrac{\cos x-\sin x}{\cos x}=1-\tan x$",
  truth=cos(2*x)/(cos(x)**2+sin(x)*cos(x)), tag='التبسيط بمتطابقات ضعف الزاوية'),
# [n21-8] NEW idea (not in papers 1-10; first form f21q8): «أيُّ المعادلات الآتية ليس لها حلّ» from the RANGES of the ratios (-1 <= sin x <= 1,
# |csc x| >= 1, cot x any value); here the equation without a solution is a BASIC ratio pushed outside [-1, 1], sin x = 4/3 (f21q8: a reciprocal
# ratio pushed inside, sec x = 2/3); source: as f21q8 (the range facts the book uses when a root is rejected, WB u2-l3 #7-8); template 2026 #7
# (cos x = 4 rejected) with the «أيُّ الآتية» stem of 2026 #6: options = the basic ratio or its reciprocal x the value 4/3 or 3/4 (3 sin x = 4:
# no solution; csc x = 4/3 and sin x = 3/4 have solutions; csc x = 3/4 would have none too, so the fourth is cot x = 3/4, a ratio with every value)
IndexQ('f17q7', U2[3], 'easy',
  r"أيُّ المعادلات الآتية ليس لها حلّ؟",
  [O(r'3\sin x-4=0', EQ17_7[0], 'rel'), O(r'3\csc x-4=0', EQ17_7[1], 'rel'), O(r'4\sin x-3=0', EQ17_7[2], 'rel'), O(r'4\cot x-3=0', EQ17_7[3], 'rel')],
  r"$3\sin x-4=0 \Rightarrow \sin x=\frac{4}{3}$ ، لكنّ $-1\le\sin x\le1$ دائمًا، فلا حلّ لها" "\n"
  r"أمّا $\csc x=\frac43$ (و $|\csc x|\ge1$) ، $\sin x=\frac34$ ، $\cot x=\frac34$ فلكلٍّ منها حلول",
  truth=lambda vals: only(vals, no_sol17), tag='معادلة مثلثية ليس لها حلّ'),
# [e18] E (expected), template 2026 #6: which value is NOT a solution; here through a reciprocal ratio, sqrt3 sec x + 2 = 0 -> sec x = -2/sqrt3
# -> cos x = -sqrt3/2, general solution x = +-5pi/6 + 2n pi (f8q8: 2 cos x - 1 = 0; published: sqrt2 sin x + 1 = 0; f23q7: tan x + sqrt3 = 0);
# options = two angles beyond 2 pi and one negative angle that ARE solutions (17pi/6, 19pi/6, -7pi/6); the answer 23pi/6 = -pi/6 + 4pi is the
# reference angle left in the fourth quadrant, where the cosine is positive
IndexQ('f17q8', U2[3], 'medium',
  F(r"أيُّ الآتية **ليس** حلًّا للمعادلة: $«0»=0$ ؟", (r'\sqrt{3}\sec x+2', sqrt(3)*sec(x)+2)),
  [O(r'\frac{23\pi}{6}', 23*P/6), O(r'\frac{17\pi}{6}', 17*P/6), O(r'\frac{19\pi}{6}', 19*P/6), O(r'-\frac{7\pi}{6}', -7*P/6)],
  r"$\sec x=-\frac{2}{\sqrt3} \Rightarrow \cos x=-\frac{\sqrt3}{2}$ ، فالحل العام: $x=\frac{5\pi}{6}+2n\pi$ أو $x=-\frac{5\pi}{6}+2n\pi$" "\n"
  r"$\frac{17\pi}{6}=\frac{5\pi}{6}+2\pi$ ✔ ، $\frac{19\pi}{6}=-\frac{5\pi}{6}+4\pi$ ✔ ، $-\frac{7\pi}{6}=\frac{5\pi}{6}-2\pi$ ✔" "\n"
  r"أما $\frac{23\pi}{6}=-\frac{\pi}{6}+4\pi$ فجيب تمامها $\frac{\sqrt3}{2}$ ، إذن ليست حلًّا.",
  truth=lambda vals: only(vals, lambda v_: not same(sqrt(3)*sec(v_)+2, 0)), tag='الحل العام: أيّ القيم ليست حلًّا'),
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
# [n30-12] NEW idea (not in papers 1-10; first form f30q12): the product rule for THREE factors (applied twice); here in the values form,
# f(x) = x g(x) h(x) with g(3), g'(3), h(3), h'(3) given -> f'(3) = g h + x g' h + x g h' = -2 - 3 + 24 = 19 (f30q12: x e^x cos x by its
# formula, at pi); source: as f30q12 (the 2008 book, product rule for a product of more than two functions); template 2024s #5 (the product
# rule at a point from the values of the factors and their derivatives; the values listed as 2025s #9): options = the term g h from (x)' = 1
# kept or dropped (21) x (g h)' right or written g' h' (10; both slips: 12)
Q('f17q11', U3[2], 'medium',
  r"إذا كان: $f(x)=x\,g(x)\,h(x)$ ، وكان: $g(3)=2$ ، $g'(3)=1$ ، $h(3)=-1$ ، $h'(3)=4$ ، فإنّ $f'(3)$ هي:",
  [O('19', 19), O('21', 21), O('10', 10), O('12', 12)],
  r"$f'(x)=1\cdot g(x)h(x)+x\,g'(x)h(x)+x\,g(x)h'(x)$" "\n"
  r"$f'(3)=(2)(-1)+3(1)(-1)+3(2)(4)=-2-3+24=19$",
  truth=lambda: diff(x*G17(x)*H17(x), x).subs({Derivative(G17(x), x): 1, Derivative(H17(x), x): 4}).subs({G17(x): 2, H17(x): -1}).subs(x, 3),
  tag='مشتقة الضرب'),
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
# [10a] 2023 #11: two perpendicular roads, an object moving toward the intersection, a fixed point on the other road; here the model asked
# BACKWARDS: the rate of change of the distance between them is given (decreasing at 60 km/h when the motorcycle is 20 km from C, the
# factory 15 km from C) and the motorcycle's SPEED is asked, dx/dt = (D/x) dD/dt (every earlier use asks dD/dt from the speed: f10q18 a bus
# and a school, u3e8q11, u3e12q11, m9q22); options = 2x2 grid: the ratio D/x right or inverted when dx/dt is isolated (x/D: 48) x the moving
# leg x = 20 or the fixed distance 15 used in its place (the model's trap: 100; both: 36)
Q('f17q18', U3[5], 'medium',
  r"$l$ و $m$ طريقان مستقيمان متعامدان في النقطة $C$. يقع مصنع على الطريق $m$ ويبعد $15\ \text{km}$ عن نقطة التقاطع $C$ ، وتتحرّك درّاجة نارية على الطريق $l$ في اتجاه نقطة التقاطع $C$. إذا كانت المسافة بين الدرّاجة النارية والمصنع تتناقص بمعدّل $60\ \text{km/h}$ لحظة كانت الدرّاجة النارية على بُعد $20\ \text{km}$ من نقطة التقاطع، فإنّ سرعة الدرّاجة النارية في تلك اللحظة هي:",
  [O('75', 75, units='km/h'), O('48', 48, units='km/h'), O('100', 100, units='km/h'), O('36', 36, units='km/h')],
  r"$D^2=x^2+15^2$ ، وعند $x=20$: $D=\sqrt{400+225}=25$" "\n"
  r"$2D\dfrac{dD}{dt}=2x\dfrac{dx}{dt} \Rightarrow 25(-60)=20\dfrac{dx}{dt} \Rightarrow \dfrac{dx}{dt}=-75$ ، فسرعة الدرّاجة النارية $75\ \text{km/h}$",
  truth=lambda: solve(diff(sqrt((20 - v*t)**2 + 225), t).subs(t, 0) + 60, v)[0], tag='معدلات مرتبطة: نظرية فيثاغورس'),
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
# [n21-24] NEW idea (not in papers 1-10; first form f21q24): an equation with the modulus, a real number; here a PRODUCT, conj(z)|z| =
# -20 - 15i: the modulus of both sides gives |z|^2 = |-20 - 15i| = 25, so |z| = 5, conj z = (-20 - 15i)/5 = -4 - 3i and z = -4 + 3i
# (f21q24: the sum z + |z| = 8 + 4i, the modulus joining the real part); source: as f21q24 (the old-curriculum equations with |z|);
# template 2025 #19 (an equation in z -> z): options = 2x2 grid: the conjugate taken at the end or forgotten (-4 - 3i) x divided by
# |z| = 5 or by |z|^2 = 25 (the square forgotten: -4/5 + 3/5 i)
Q('f17q23', U4[2], 'medium',
  r"إذا كان $z$ عددًا مركّبًا يحقّق المعادلة: $\bar{z}\,|z|=-20-15i$ ، فإنّ $z$ هو:",
  [O('-4+3i', -4+3*I), O('-4-3i', -4-3*I), O(r'-\frac{4}{5}+\frac{3}{5}i', -R(4, 5)+R(3, 5)*I), O(r'-\frac{4}{5}-\frac{3}{5}i', -R(4, 5)-R(3, 5)*I)],
  r"بأخذ مقياس الطرفين: $|\bar z|\,|z|=|z|^2=|-20-15i|=\sqrt{400+225}=25 \Rightarrow |z|=5$" "\n"
  r"$5\bar z=-20-15i \Rightarrow \bar z=-4-3i$ ، إذن $z=-4+3i$",
  truth=lambda: expand_complex(sqrt(Abs(-20-15*I))*exp(-I*arg(-20-15*I))), tag='تساوي عددين مركبين'),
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
