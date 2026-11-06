"""Unit-1 exams 4-7 (imported by u1.py). Every item names its model in the comment above it: 2026 = the 2008-generation
paper; 2026r = 2026 repeaters; 2025/2024/2023 = summer paper 1; 2025s/2024s = supplementary; E = expected (a 2008-book skill the
ministry has not asked yet; WB = exercise-book exercise), written with a ministry template, no harder than the ministry items of its lesson."""
from s1_helpers import *
from s1_helpers import _sketch

# ================================================================== EXAM 4
E4 = [
# [a1] 2026 #1: cubic written x^3 + ax^2 = bx + c, integer root given -> the other two roots; options = sign of each root
Q('u1e4q1', U1[1], 'easy',
  F(r"إذا كان $x=-2$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ لها حلَّين آخرين هما:", (r'x^{3}+x^{2}', x**3+x**2), (r'14x+24', 14*x+24)),
  [O(r'x=4,\ x=-3', S_(4, -3), 'set'), O(r'x=-4,\ x=3', S_(-4, 3), 'set'),
   O(r'x=-4,\ x=-3', S_(-4, -3), 'set'), O(r'x=4,\ x=3', S_(4, 3), 'set')],
  r"نكتب المعادلة: $x^3+x^2-14x-24=0$ ، وبالقسمة التركيبية على $(x+2)$: $1,\ 1,\ -14,\ -24 \to 1,\ -1,\ -12,\ 0$" "\n"
  r"$x^2-x-12=(x-4)(x+3)=0 \Rightarrow x=4$ أو $x=-3$",
  truth=lambda: other_roots(x**3+x**2-14*x-24, -2)),
# [a7] E (expected; WB u1-l1 #8), template 2026 #1: quartic with the common factor x -> complete factorisation;
# options = signs of (x + 1)(x - 3) x sign of (2x + 1)
Q('u1e4q2', U1[1], 'medium',
  F(r"التحليل الكامل لكثير الحدود: $«0»$ هو:", (r'2x^{4}-3x^{3}-8x^{2}-3x', 2*x**4-3*x**3-8*x**2-3*x)),
  [O('x(x+1)(x-3)(2x+1)', x*(x+1)*(x-3)*(2*x+1)), O('x(x-1)(x+3)(2x+1)', x*(x-1)*(x+3)*(2*x+1)),
   O('x(x+1)(x-3)(2x-1)', x*(x+1)*(x-3)*(2*x-1)), O('x(x-1)(x+3)(2x-1)', x*(x-1)*(x+3)*(2*x-1))],
  r"$f(x)=x(2x^3-3x^2-8x-3)$ ، ومن الأصفار النسبية المحتملة: $2(-1)^3-3(-1)^2-8(-1)-3=0$" "\n"
  r"بالقسمة التركيبية على $(x+1)$: $2,\ -3,\ -8,\ -3 \to 2,\ -5,\ -3,\ 0$" "\n"
  r"$2x^2-5x-3=(2x+1)(x-3)$ ، إذن $f(x)=x(x+1)(x-3)(2x+1)$",
  truth=2*x**4-3*x**3-8*x**2-3*x),
# [a10] E (expected), template 2026 #2 «أيُّ الآتية»: which linear expression is a factor (evaluate f at each zero);
# options = the true factor (x - 2) and the sign flips of the true factors (x - 2), (x + 1), (x - 3)
IndexQ('u1e4q3', U1[1], 'easy',
  F(r"أيُّ الآتية يُعدّ عاملًا للاقتران: $f(x)=«0»$ ؟", (r'x^{3}-4x^{2}+x+6', x**3-4*x**2+x+6)),
  [O('(x-2)', x-2), O('(x+2)', x+2), O('(x-1)', x-1), O('(x+3)', x+3)],
  r"نعوّض صفر كل بديل: $f(2)=8-16+2+6=0$ ، إذن $(x-2)$ عامل" "\n"
  r"أمّا $f(-2)=-20$ ، $f(1)=4$ ، $f(-3)=-60$",
  truth=lambda vals: only(vals, lambda v_: rem(x**3-4*x**2+x+6, solve(v_, x)[0]) == 0)),
# [b3] E (expected; book «طريقة الجدول»), template 2026 #3: synthetic-division table printed in the stem with two blanks -> the constant k;
# options = sign of the blank x slip when moving 3 across
Q('u1e4q4', U1[1], 'medium',
  F(r"إذا كان الجدول الآتي يُمثِّل القسمة التركيبية لكثير الحدود: $f(x)=«0»$ على $(x+3)$: $$\begin{array}{r|rrrr}-3 & 2 & 5 & k & -4\\ & \downarrow & -6 & 3 & 6\\ \hline & 2 & -1 & \square & 2\end{array}$$ فإنّ قيمة الثابت $k$ هي:",
    (r'2x^{3}+5x^{2}+kx-4', 2*x**3+5*x**2+k*x-4)),
  [O('-5', -5), O('1', 1), O('-1', -1), O('5', 5)],
  r"العدد $6$ ناتج ضرب الصفر $-3$ في العدد الناقص: $-3\times\square=6 \Rightarrow \square=-2$" "\n"
  r"والعدد الناقص مجموع العددين فوقه: $k+3=-2 \Rightarrow k=-5$",
  truth=lambda: solve(rem(2*x**3+5*x**2+k*x-4, -3)-2, k)[0]),
# [c3] 2026 #3: quartic with one unknown p, equal remainders on (x - 1) and (x + 2) -> p; options = sign x magnitude
Q('u1e4q5', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-1)$ مساويًا لباقي قسمته على $(x+2)$ ، فإنّ قيمة الثابت $p$ هي:", (r'x^{4}-x^{3}+px-30', x**4-x**3+p*x-30)),
  [O('8', 8), O('-8', -8), O('24', 24), O('-24', -24)],
  r"$f(1)=1-1+p-30=p-30$ ، $f(-2)=16+8-2p-30=-6-2p$" "\n"
  r"$p-30=-6-2p \Rightarrow 3p=24 \Rightarrow p=8$",
  truth=lambda: solve(rem(x**4-x**3+p*x-30, 1)-rem(x**4-x**3+p*x-30, -2), p)[0]),
# [d3] E (expected; WB u1-l1 #6), template 2026 #3: a factor and a remainder, built so that the factor gives a at once
# (f(1) = a - 4, the terms in b cancel); options = sum, b alone, sign slip of a, slip when moving -8
Q('u1e4q6', U1[1], 'medium',
  F(r"إذا كان $(x-1)$ أحد عوامل الاقتران: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x+1)$ يساوي $-2$ ، فإنّ قيمة $a+b$ هي:", (r'ax^{3}+bx^{2}-bx-4', a*x**3+b*x**2-b*x-4)),
  [O('7', 7), O('3', 3), O('-1', -1), O('-5', -5)],
  r"$f(1)=a+b-b-4=0 \Rightarrow a=4$" "\n"
  r"$f(-1)=-a+b+b-4=2b-8=-2 \Rightarrow b=3$ ، إذن $a+b=7$",
  truth=lambda: (lambda s_: s_[a]+s_[b])(solve([rem(a*x**3+b*x**2-b*x-4, 1), rem(a*x**3+b*x**2-b*x-4, -1)+2], [a, b]))),
# [e3] E (expected; WB u1-l1 #11), template 2026 #17 (list of small integers): cone with h = r + 1, V = 12 pi -> r;
# options = r, forgetting 1/3, the height h, the diameter 2r
Q('u1e4q7', U1[1], 'medium',
  r"يزيد ارتفاع مخروط دائري قائم $h$ بمقدار $1\ \text{cm}$ على طول نصف قُطر قاعدته $r$. إذا كان حجم المخروط $12\pi\ \text{cm}^3$ ، وكان $V=\frac{1}{3}\pi r^{2}h$ ، فإنّ طول نصف قُطر قاعدته هو:",
  [O('3', 3, units='cm'), O('2', 2, units='cm'), O('4', 4, units='cm'), O('6', 6, units='cm')],
  r"$\frac13\pi r^2(r+1)=12\pi \Rightarrow r^3+r^2-36=0$" "\n"
  r"$r=3$ صفر: $27+9-36=0$ ، والناتج $r^2+4r+12$ مميّزه سالب، إذن $r=3\ \text{cm}$",
  truth=lambda: [r_ for r_ in solve(R(1, 3)*x**2*(x+1)-12, x) if r_.is_real and r_ > 0][0]),
# [p1] 2026 #2: (ax + b)/(x + c)^2, which is the decomposition; options as the model
# (correct, A and B swapped, two wrong forms with a linear numerator)
Q('u1e4q8', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{5x+13}{(x+2)^{2}}', (5*x+13)/(x+2)**2)),
  [O(r'\frac{5}{x+2}+\frac{3}{(x+2)^{2}}', 5/(x+2)+3/(x+2)**2), O(r'\frac{3}{x+2}+\frac{5}{(x+2)^{2}}', 3/(x+2)+5/(x+2)**2),
   O(r'\frac{3}{x+2}+\frac{x+5}{(x+2)^{2}}', 3/(x+2)+(x+5)/(x+2)**2), O(r'\frac{3}{x+2}-\frac{x+5}{(x+2)^{2}}', 3/(x+2)-(x+5)/(x+2)**2)],
  r"$5x+13=A(x+2)+B$ ، ومعامل $x$ يعطي $A=5$ ، وعند $x=-2$: $B=3$" "\n"
  r"(أو: $5x+13=5(x+2)+3$)",
  truth=(5*x+13)/(x+2)**2),
# [p6] E (expected; WB u1-l2 #5), template 2026 #2: three linear factors after taking x out -> the value of B;
# options = sign of (2 - 3) x forgetting the factor x
Q('u1e4q9', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x}+\dfrac{B}{x-2}+\dfrac{C}{x-3}$ ، فإنّ قيمة الثابت $B$ هي:", (r'\frac{18-4x}{x^{3}-5x^{2}+6x}', (18-4*x)/(x**3-5*x**2+6*x))),
  [O('-5', -5), O('5', 5), O('-10', -10), O('10', 10)],
  r"$x^3-5x^2+6x=x(x-2)(x-3)$ ، و $18-4x=A(x-2)(x-3)+Bx(x-3)+Cx(x-2)$" "\n"
  r"عند $x=2$: $10=B(2)(-1) \Rightarrow B=-5$",
  truth=lambda: cancel((18-4*x)/(x*(x-3))).subs(x, 2)),
# [p11] E (expected; WB u1-l2 #12), template 2026 #2: given the form A/(x - 2) + (Bx + C)/(x^2 + 3) -> B;
# options = slip when moving A x forgetting to divide by 7 (A = 7)
Q('u1e4q10', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x-2}+\dfrac{Bx+C}{x^{2}+3}$ ، فإنّ قيمة الثابت $B$ هي:", (r'\frac{3x^{2}-3x+1}{(x-2)(x^{2}+3)}', (3*x**2-3*x+1)/((x-2)*(x**2+3)))),
  [O('2', 2), O('-2', -2), O('-4', -4), O('4', 4)],
  r"$3x^2-3x+1=A(x^2+3)+(Bx+C)(x-2)$ ، عند $x=2$: $7=7A \Rightarrow A=1$" "\n"
  r"معامل $x^2$: $3=A+B \Rightarrow B=2$",
  truth=lambda: solve(Poly(3*x**2-3*x+1-a*(x**2+3)-(b*x+c)*(x-2), x).all_coeffs(), [a, b, c])[b]),
# [p12] E (expected; WB u1-l2 #14), template 2026 #2: improper, equal degrees -> constant + two fractions;
# options = constant kept/dropped x sign of both fractions (remainder -3x instead of 3x)
Q('u1e4q11', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{3x^{2}-6}{x^{2}-x-2}', (3*x**2-6)/(x**2-x-2))),
  [O(r'3+\frac{2}{x-2}+\frac{1}{x+1}', 3+2/(x-2)+1/(x+1)), O(r'\frac{2}{x-2}+\frac{1}{x+1}', 2/(x-2)+1/(x+1)),
   O(r'3-\frac{2}{x-2}-\frac{1}{x+1}', 3-2/(x-2)-1/(x+1)), O(r'-\frac{2}{x-2}-\frac{1}{x+1}', -2/(x-2)-1/(x+1))],
  r"$3x^2-6=3(x^2-x-2)+3x$ ، إذن: $\dfrac{3x^2-6}{x^2-x-2}=3+\dfrac{3x}{(x-2)(x+1)}$" "\n"
  r"$3x=A(x+1)+B(x-2)$: عند $x=2$: $A=2$ ، وعند $x=-1$: $B=1$",
  truth=(3*x**2-6)/(x**2-x-2)),
# [p18] E (expected; WB u1-l2 #20), template 2026 #2: the decomposition of 3/(x(x + 3)) is given -> the telescoping sum;
# options = last fraction 1/16 vs 1/13 (a term dropped) x divided by 3 or not
Q('u1e4q12', U1[2], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ قيمة المجموع الآتي هي: $$\frac{3}{1\times4}+\frac{3}{4\times7}+\frac{3}{7\times10}+\dots+\frac{3}{13\times16}$$",
    (r'\frac{3}{x(x+3)}', 3/(x*(x+3))), (r'\frac{1}{x}-\frac{1}{x+3}', 1/x-1/(x+3))),
  [O(r'\frac{15}{16}', R(15, 16)), O(r'\frac{12}{13}', R(12, 13)), O(r'\frac{5}{16}', R(5, 16)), O(r'\frac{4}{13}', R(4, 13))],
  r"كل حدّ فرق كسرين: $\left(1-\frac14\right)+\left(\frac14-\frac17\right)+\dots+\left(\frac1{13}-\frac1{16}\right)$" "\n"
  r"تُختصر الكسور الوسطى، ويبقى $1-\frac1{16}=\frac{15}{16}$",
  truth=lambda: sum(R(3, r_*(r_+3)) for r_ in range(1, 14, 3))),
]

# ================================================================== EXAM 5
E5 = [
# [a3] E (expected; WB u1-l1 #9), template 2026 #1: one root given -> the PRODUCT of the other two roots (the quotient x^2 - 4x + 3
# factors over the integers); options = product vs sum x sign
Q('u1e5q1', U1[1], 'medium',
  F(r"إذا كان $x=-2$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ حاصل ضرب الحلَّين الآخرين لها هو:", (r'x^{3}+6', x**3+6), (r'2x^{2}+5x', 2*x**2+5*x)),
  [O('3', 3), O('-3', -3), O('4', 4), O('-4', -4)],
  r"نكتب المعادلة: $x^3-2x^2-5x+6=0$ ، وبالقسمة التركيبية على $(x+2)$: $1,\ -2,\ -5,\ 6 \to 1,\ -4,\ 3,\ 0$" "\n"
  r"$x^2-4x+3=(x-1)(x-3)=0 \Rightarrow x=1$ أو $x=3$ ، وحاصل ضربهما $3$",
  truth=lambda: Mul(*other_roots(x**3-2*x**2-5*x+6, -2))),
# [a8] E (expected), template 2026 #1: set of zeros of a cubic, no root given (rational zero by trial); options = sets with sign slips
Q('u1e5q2', U1[1], 'medium',
  F(r"مجموعة أصفار الاقتران: $f(x)=«0»$ هي:", (r'x^{3}-4x^{2}-7x+10', x**3-4*x**2-7*x+10)),
  [O(r'\{1,\ -2,\ 5\}', S_(1, -2, 5), 'set'), O(r'\{-1,\ 2,\ -5\}', S_(-1, 2, -5), 'set'),
   O(r'\{1,\ 2,\ 5\}', S_(1, 2, 5), 'set'), O(r'\{-1,\ -2,\ 5\}', S_(-1, -2, 5), 'set')],
  r"$f(1)=1-4-7+10=0$ ، وبالقسمة التركيبية على $(x-1)$: $1,\ -4,\ -7,\ 10 \to 1,\ -3,\ -10,\ 0$" "\n"
  r"$x^2-3x-10=(x-5)(x+2)=0$ ، فالأصفار: $1,\ -2,\ 5$",
  truth=lambda: roots(x**3-4*x**2-7*x+10)),
# [b2] E (expected; WB u1-l1 #1), template 2026 #3: division by (2x + 3): quotient and remainder; options = quotient halved or not x remainder halved or not
Q('u1e5q3', U1[1], 'medium',
  F(r"عند قسمة $f(x)=«0»$ على $(2x+3)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r$ هما:", (r'4x^{3}+8x^{2}-5x-5', 4*x**3+8*x**2-5*x-5)),
  [O(r'q(x)=2x^{2}+x-4,\ r=7', Tuple(2*x**2+x-4, 7), 'pairs'), O(r'q(x)=4x^{2}+2x-8,\ r=7', Tuple(4*x**2+2*x-8, 7), 'pairs'),
   O(r'q(x)=2x^{2}+x-4,\ r=\frac{7}{2}', Tuple(2*x**2+x-4, R(7, 2)), 'pairs'), O(r'q(x)=4x^{2}+2x-8,\ r=\frac{7}{2}', Tuple(4*x**2+2*x-8, R(7, 2)), 'pairs')],
  r"صفر المقسوم عليه $-\frac32$ ، وبالقسمة التركيبية: $4,\ 8,\ -5,\ -5 \to 4,\ 2,\ -8,\ 7$" "\n"
  r"$f(x)=\left(x+\frac32\right)(4x^2+2x-8)+7=(2x+3)(2x^2+x-4)+7$",
  truth=lambda: Tuple(*div(4*x**3+8*x**2-5*x-5, 2*x+3, x))),
# [c4] 2026 #3: relation between the remainders: the remainder on (x - 2) is 3 more than the remainder on (x + 1) -> p;
# options = relation read the right way or reversed x sign
Q('u1e5q4', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-2)$ يزيد بمقدار $3$ على باقي قسمته على $(x+1)$ ، فإنّ قيمة الثابت $p$ هي:", (r'x^{3}+x^{2}+px-4', x**3+x**2+p*x-4)),
  [O('-3', -3), O('3', 3), O('-5', -5), O('5', 5)],
  r"$f(2)=8+4+2p-4=8+2p$ ، $f(-1)=-1+1-p-4=-4-p$" "\n"
  r"$8+2p=(-4-p)+3 \Rightarrow 3p=-9 \Rightarrow p=-3$",
  truth=lambda: solve(rem(x**3+x**2+p*x-4, 2)-rem(x**3+x**2+p*x-4, -1)-3, p)[0]),
# [c8] E (expected), template 2026 #3: the remainder of f on (x + 2) is 5 -> the remainder of x f(x) on (x + 2);
# options = wrong substitutions (zero sign, factor x forgotten, added instead of multiplied)
Q('u1e5q5', U1[1], 'medium',
  r"إذا كان باقي قسمة كثير الحدود $f(x)$ على $(x+2)$ هو $5$ ، فإنّ باقي قسمة $x\,f(x)$ على $(x+2)$ هو:",
  [O('-10', -10), O('10', 10), O('5', 5), O('3', 3)],
  r"المعطى: $f(-2)=5$ ، وإذا كان $g(x)=x\,f(x)$ فالباقي المطلوب $g(-2)=(-2)f(-2)=-10$",
  truth=lambda: div(x*((x+2)*(x**2-3*x+1)+5), x+2, x)[1]),
# [c9] E (expected), template 2026 #3: remainders of f and g on (x - 1) given -> the remainder of 2f(x) - g(x);
# options = coefficient 2 kept/dropped x sign of the negative remainder
Q('u1e5q6', U1[1], 'easy',
  r"إذا كان باقي قسمة $f(x)$ على $(x-1)$ هو $3$ ، وباقي قسمة $g(x)$ على $(x-1)$ هو $-2$ ، فإنّ باقي قسمة $2f(x)-g(x)$ على $(x-1)$ هو:",
  [O('8', 8), O('4', 4), O('5', 5), O('1', 1)],
  r"الباقي هو قيمة $2f(x)-g(x)$ عند $x=1$: $2f(1)-g(1)=2(3)-(-2)=8$",
  truth=lambda: div(2*((x-1)*(x**2+2)+3)-((x-1)*(x+4)-2), x-1, x)[1]),
# [c10] E (expected), template 2026 #12 (context, units in the stem and the options; JD as in 2024 #17): a cost polynomial and «باستعمال نظرية الباقي» its value at x = 5;
# options = correct, constant term forgotten, (2x)^2 instead of 2x^2, sign of -2x^2
Q('u1e5q7', U1[1], 'easy',
  F(r"يُمثِّل الاقتران: $C(x)=«0»$ تكلفة إنتاج $x$ قطعة من مُنتَج بالدينار الأردني $(\text{JD})$. باستعمال نظرية الباقي، فإنّ تكلفة إنتاج $5$ قطع هي:", (r'x^{3}-2x^{2}+5x+100', x**3-2*x**2+5*x+100)),
  [O('200', 200, units='JD'), O('100', 100, units='JD'), O('150', 150, units='JD'), O('300', 300, units='JD')],
  r"التكلفة هي باقي قسمة $C(x)$ على $(x-5)$: $1,\ -2,\ 5,\ 100 \to 1,\ 3,\ 20,\ 200$" "\n"
  r"أو: $C(5)=125-50+25+100=200\ \text{JD}$",
  truth=lambda: rem(x**3-2*x**2+5*x+100, 5)),
# [p1] 2026 #2: (ax + b)/(x + c)^2, which is the decomposition; options as the model
# (correct, A and B swapped, two wrong forms with a linear numerator)
Q('u1e5q8', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{3x+14}{(x+4)^{2}}', (3*x+14)/(x+4)**2)),
  [O(r'\frac{3}{x+4}+\frac{2}{(x+4)^{2}}', 3/(x+4)+2/(x+4)**2), O(r'\frac{2}{x+4}+\frac{3}{(x+4)^{2}}', 2/(x+4)+3/(x+4)**2),
   O(r'\frac{2}{x+4}+\frac{x+3}{(x+4)^{2}}', 2/(x+4)+(x+3)/(x+4)**2), O(r'\frac{2}{x+4}-\frac{x+3}{(x+4)^{2}}', 2/(x+4)-(x+3)/(x+4)**2)],
  r"$3x+14=A(x+4)+B$ ، ومعامل $x$ يعطي $A=3$ ، وعند $x=-4$: $B=2$" "\n"
  r"(أو: $3x+14=3(x+4)+2$)",
  truth=(3*x+14)/(x+4)**2),
# [p3] E (expected; WB u1-l2 #4), template 2026 #2: quadratic denominator to factor first; options = constants swapped x sign
Q('u1e5q9', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{4x+5}{2x^{2}+5x-3}', (4*x+5)/(2*x**2+5*x-3))),
  [O(r'\frac{2}{2x-1}+\frac{1}{x+3}', 2/(2*x-1)+1/(x+3)), O(r'\frac{1}{2x-1}+\frac{2}{x+3}', 1/(2*x-1)+2/(x+3)),
   O(r'\frac{2}{2x-1}-\frac{1}{x+3}', 2/(2*x-1)-1/(x+3)), O(r'\frac{1}{2x-1}-\frac{2}{x+3}', 1/(2*x-1)-2/(x+3))],
  r"$2x^2+5x-3=(2x-1)(x+3)$ ، و $4x+5=A(x+3)+B(2x-1)$" "\n"
  r"عند $x=-3$: $-7=-7B \Rightarrow B=1$ ، وعند $x=\frac12$: $7=\frac72A \Rightarrow A=2$",
  truth=(4*x+5)/(2*x**2+5*x-3)),
# [p9] E (expected; WB u1-l2 #8), template 2026 #2: x^2(x + 2) type, A/x + B/x^2 + C/(x + 2) -> B; options = sign x not dividing by 2
Q('u1e5q10', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x}+\dfrac{B}{x^{2}}+\dfrac{C}{x+2}$ ، فإنّ قيمة الثابت $B$ هي:", (r'\frac{3x^{2}-x-6}{x^{3}+2x^{2}}', (3*x**2-x-6)/(x**3+2*x**2))),
  [O('-3', -3), O('3', 3), O('-6', -6), O('6', 6)],
  r"$x^3+2x^2=x^2(x+2)$ ، و $3x^2-x-6=Ax(x+2)+B(x+2)+Cx^2$" "\n"
  r"عند $x=0$: $-6=2B \Rightarrow B=-3$",
  truth=lambda: cancel((3*x**2-x-6)/(x+2)).subs(x, 0)),
# [p12] E (expected; WB u1-l2 #14), template 2026 #2: improper, equal degrees -> constant + two fractions;
# options = constant kept/dropped x sign of both fractions (remainder -3x - 3 instead of 3x + 3)
Q('u1e5q11', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{4x^{2}+x+1}{(2x+1)(x-1)}', (4*x**2+x+1)/((2*x+1)*(x-1)))),
  [O(r'2-\frac{1}{2x+1}+\frac{2}{x-1}', 2-1/(2*x+1)+2/(x-1)), O(r'-\frac{1}{2x+1}+\frac{2}{x-1}', -1/(2*x+1)+2/(x-1)),
   O(r'2+\frac{1}{2x+1}-\frac{2}{x-1}', 2+1/(2*x+1)-2/(x-1)), O(r'\frac{1}{2x+1}-\frac{2}{x-1}', 1/(2*x+1)-2/(x-1))],
  r"المقام $2x^2-x-1$ ، و $4x^2+x+1=2(2x^2-x-1)+3x+3$" "\n"
  r"$3x+3=A(x-1)+B(2x+1)$: عند $x=1$: $B=2$ ، وعند $x=-\frac12$: $A=-1$",
  truth=(4*x**2+x+1)/((2*x+1)*(x-1))),
# [p19] E (expected), template 2026 #2: distinct factors, the constants asked: A x B; options = sign of A, A + B, A - B instead of the product
Q('u1e5q12', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x+1}+\dfrac{B}{x-3}$ ، فإنّ قيمة $A\times B$ هي:", (r'\frac{3x+11}{(x+1)(x-3)}', (3*x+11)/((x+1)*(x-3)))),
  [O('-10', -10), O('10', 10), O('3', 3), O('-7', -7)],
  r"$3x+11=A(x-3)+B(x+1)$" "\n"
  r"عند $x=-1$: $8=-4A \Rightarrow A=-2$ ، وعند $x=3$: $20=4B \Rightarrow B=5$ ، إذن $A\times B=-10$",
  truth=lambda: (lambda s_: s_[a]*s_[b])(solve(Poly(3*x+11-a*(x-3)-b*(x+1), x).all_coeffs(), [a, b]))),
]


# ================================================================== EXAM 6
def _possible_zeros(c0, lead):
    """the possible rational zeros +-p/q: p divides the constant term, q divides the leading coefficient."""
    return {sg*R(p_, q_) for p_ in divisors(c0) for q_ in divisors(lead) for sg in (1, -1)}


E6 = [
# [a9] E (expected), template 2026 #2 «أيُّ الآتية»: which value is NOT a possible rational zero, leading coefficient 5; options = p/q swapped (the answer) and three possible zeros
IndexQ('u1e6q1', U1[1], 'easy',
  F(r"أيُّ الآتية ليس من الأصفار النسبية المُحتملة للاقتران: $f(x)=«0»$ ؟", (r'5x^{3}-2x^{2}+x+3', 5*x**3-2*x**2+x+3)),
  [O(r'\frac{5}{3}', R(5, 3)), O(r'\frac{3}{5}', R(3, 5)), O(r'-\frac{1}{5}', -R(1, 5)), O('3', 3)],
  r"$p$ من عوامل $3$ ، و $q$ من عوامل $5$ ، فالأصفار النسبية المحتملة: $\pm1,\ \pm3,\ \pm\frac15,\ \pm\frac35$" "\n"
  r"و $\frac53$ ليس منها.",
  truth=lambda vals: only(vals, lambda v_: sympify(v_) not in _possible_zeros(3, 5))),
# [b2] E (expected; WB u1-l1 #1), template 2026 #3: division by (2x - 3): quotient and remainder; options = quotient halved or not x remainder halved or not
Q('u1e6q2', U1[1], 'medium',
  F(r"عند قسمة $f(x)=«0»$ على $(2x-3)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r$ هما:", (r'6x^{3}-7x^{2}-7x+9', 6*x**3-7*x**2-7*x+9)),
  [O(r'q(x)=3x^{2}+x-2,\ r=3', Tuple(3*x**2+x-2, 3), 'pairs'), O(r'q(x)=6x^{2}+2x-4,\ r=3', Tuple(6*x**2+2*x-4, 3), 'pairs'),
   O(r'q(x)=3x^{2}+x-2,\ r=\frac{3}{2}', Tuple(3*x**2+x-2, R(3, 2)), 'pairs'), O(r'q(x)=6x^{2}+2x-4,\ r=\frac{3}{2}', Tuple(6*x**2+2*x-4, R(3, 2)), 'pairs')],
  r"صفر المقسوم عليه $\frac32$ ، وبالقسمة التركيبية: $6,\ -7,\ -7,\ 9 \to 6,\ 2,\ -4,\ 3$" "\n"
  r"$f(x)=\left(x-\frac32\right)(6x^2+2x-4)+3=(2x-3)(3x^2+x-2)+3$",
  truth=lambda: Tuple(*div(6*x**3-7*x**2-7*x+9, 2*x-3, x))),
# [b4] E (expected; WB p.6), template 2026 #3: missing power, (2x^3 - 7x + 4) divided by (x - 2): the zero coefficient must be written;
# options = placeholder written or not x sign of the zero
Q('u1e6q3', U1[1], 'easy',
  F(r"عند قسمة $f(x)=«0»$ على $(x-2)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r$ هما:", (r'2x^{3}-7x+4', 2*x**3-7*x+4)),
  [O(r'q(x)=2x^{2}+4x+1,\ r=6', Tuple(2*x**2+4*x+1, 6), 'pairs'), O(r'q(x)=2x^{2}-4x+1,\ r=2', Tuple(2*x**2-4*x+1, 2), 'pairs'),
   O(r'q(x)=2x-3,\ r=-2', Tuple(2*x-3, -2), 'pairs'), O(r'q(x)=2x-11,\ r=26', Tuple(2*x-11, 26), 'pairs')],
  r"نكتب معامل $x^2$ صفرًا: $2,\ 0,\ -7,\ 4$ ، وبالقسمة التركيبية على $(x-2)$: $2,\ 4,\ 1,\ 6$" "\n"
  r"إذن $q(x)=2x^2+4x+1$ ، و $r=6$",
  truth=lambda: Tuple(*div(2*x**3-7*x+4, x-2, x))),
# [c3] 2026 #3: quartic with one unknown p, equal remainders on (x - 2) and (x + 1) -> p; options = sign x magnitude
Q('u1e6q4', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-2)$ مساويًا لباقي قسمته على $(x+1)$ ، فإنّ قيمة الثابت $p$ هي:", (r'x^{4}-4x^{3}+px+9', x**4-4*x**3+p*x+9)),
  [O('7', 7), O('-7', -7), O('21', 21), O('-21', -21)],
  r"$f(2)=16-32+2p+9=2p-7$ ، $f(-1)=1+4-p+9=14-p$" "\n"
  r"$2p-7=14-p \Rightarrow 3p=21 \Rightarrow p=7$",
  truth=lambda: solve(rem(x**4-4*x**3+p*x+9, 2)-rem(x**4-4*x**3+p*x+9, -1), p)[0]),
# [c5] E (expected; WB u1-l1 #4), template 2026 #3: the remainder on (x + 2) is a given number -> the constant a; options = zero sign x sign of a
Q('u1e6q5', U1[1], 'easy',
  F(r"إذا كان باقي قسمة الاقتران: $f(x)=«0»$ على $(x+2)$ يساوي $-1$ ، فإنّ قيمة الثابت $a$ هي:", (r'x^{3}-2x^{2}+ax+3', x**3-2*x**2+a*x+3)),
  [O('-6', -6), O('6', 6), O('-2', -2), O('2', 2)],
  r"$f(-2)=-8-8-2a+3=-13-2a$" "\n"
  r"$-13-2a=-1 \Rightarrow -2a=12 \Rightarrow a=-6$",
  truth=lambda: solve(rem(x**3-2*x**2+a*x+3, -2)+1, a)[0]),
# [c6] E (expected), template 2026 #3: high powers, x^17 + 3x^16 - 5 on (x + 1): parity trap; options = parity slip of each power
Q('u1e6q6', U1[1], 'medium',
  F(r"باقي قسمة الاقتران: $f(x)=«0»$ على $(x+1)$ هو:", (r'x^{17}+3x^{16}-5', x**17+3*x**16-5)),
  [O('-3', -3), O('-1', -1), O('-9', -9), O('-7', -7)],
  r"الباقي $f(-1)$ ، و $(-1)^{17}=-1$ ، $(-1)^{16}=1$" "\n"
  r"$f(-1)=-1+3-5=-3$",
  truth=lambda: rem(x**17+3*x**16-5, -1)),
# [e5] E (expected), template 2026 #12 (context, units in the stem and the options): area A(x) of a rectangular plot with one side given -> the other side; options = sign grid
Q('u1e6q7', U1[1], 'medium',
  F(r"يُمثِّل الاقتران: $A(x)=«0»$ مساحة قطعة أرض مستطيلة الشكل بالمتر المربع. إذا كان طول قطعة الأرض $(x+3)\ \text{m}$ ، فإنّ عرضها هو:", (r'2x^{3}+3x^{2}-8x+3', 2*x**3+3*x**2-8*x+3)),
  [O('(2x^{2}-3x+1)', 2*x**2-3*x+1, units='m'), O('(2x^{2}+3x+1)', 2*x**2+3*x+1, units='m'),
   O('(2x^{2}-3x-1)', 2*x**2-3*x-1, units='m'), O('(2x^{2}+3x-1)', 2*x**2+3*x-1, units='m')],
  r"العرض $A(x)\div(x+3)$ ، وبالقسمة التركيبية على $(x+3)$: $2,\ 3,\ -8,\ 3 \to 2,\ -3,\ 1,\ 0$" "\n"
  r"إذن العرض $(2x^2-3x+1)\ \text{m}$",
  truth=lambda: cancel((2*x**3+3*x**2-8*x+3)/(x+3))),
# [p5] E (expected; WB u1-l2 #7), template 2026 #2: common factor in the denominator, x^2 - 4x = x(x - 4), which is the decomposition;
# options = constants swapped x sign of the constant over x
Q('u1e6q8', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{3x+8}{x^{2}-4x}', (3*x+8)/(x**2-4*x))),
  [O(r'-\frac{2}{x}+\frac{5}{x-4}', -2/x+5/(x-4)), O(r'\frac{5}{x}-\frac{2}{x-4}', 5/x-2/(x-4)),
   O(r'\frac{2}{x}+\frac{5}{x-4}', 2/x+5/(x-4)), O(r'\frac{5}{x}+\frac{2}{x-4}', 5/x+2/(x-4))],
  r"$x^2-4x=x(x-4)$ ، و $3x+8=A(x-4)+Bx$" "\n"
  r"عند $x=0$: $8=-4A \Rightarrow A=-2$ ، وعند $x=4$: $20=4B \Rightarrow B=5$",
  truth=(3*x+8)/(x**2-4*x)),
# [p3] E (expected; WB u1-l2 #4), template 2026 #2: quadratic denominator to factor first; options = constants swapped x sign
Q('u1e6q9', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{5x+11}{2x^{2}-x-6}', (5*x+11)/(2*x**2-x-6))),
  [O(r'-\frac{1}{2x+3}+\frac{3}{x-2}', -1/(2*x+3)+3/(x-2)), O(r'\frac{3}{2x+3}-\frac{1}{x-2}', 3/(2*x+3)-1/(x-2)),
   O(r'\frac{1}{2x+3}+\frac{3}{x-2}', 1/(2*x+3)+3/(x-2)), O(r'\frac{3}{2x+3}+\frac{1}{x-2}', 3/(2*x+3)+1/(x-2))],
  r"$2x^2-x-6=(2x+3)(x-2)$ ، و $5x+11=A(x-2)+B(2x+3)$" "\n"
  r"عند $x=2$: $21=7B \Rightarrow B=3$ ، وعند $x=-\frac32$: $\frac72=-\frac72A \Rightarrow A=-1$",
  truth=(5*x+11)/(2*x**2-x-6)),
# [p14] E (expected; WB u1-l2 #16), template 2026 #2: reverse, which rational expression has the given decomposition;
# options = numerators from (x + 1)^2 expanded correctly or as x^2 + 1 x second fraction multiplied by (x - 2) or not
Q('u1e6q10', U1[2], 'medium',
  F(r"أيُّ الآتية يُمكِن كتابته في صورة الكسور الجزئية: $«0»$ ؟", (r'\frac{1}{x+1}+\frac{2}{(x+1)^{2}}+\frac{2}{x-2}', 1/(x+1)+2/(x+1)**2+2/(x-2))),
  [O(r'\frac{3x^{2}+5x-4}{(x+1)^{2}(x-2)}', (3*x**2+5*x-4)/((x+1)**2*(x-2))), O(r'\frac{3x^{2}+x-4}{(x+1)^{2}(x-2)}', (3*x**2+x-4)/((x+1)**2*(x-2))),
   O(r'\frac{3x^{2}+3x+2}{(x+1)^{2}(x-2)}', (3*x**2+3*x+2)/((x+1)**2*(x-2))), O(r'\frac{3x^{2}-x+2}{(x+1)^{2}(x-2)}', (3*x**2-x+2)/((x+1)**2*(x-2)))],
  r"المقام المشترك $(x+1)^2(x-2)$ ، والبسط: $(x+1)(x-2)+2(x-2)+2(x+1)^2$" "\n"
  r"$x^2-x-2+2x-4+2x^2+4x+2=3x^2+5x-4$",
  truth=1/(x+1)+2/(x+1)**2+2/(x-2)),
# [p15] E (expected), template 2026 #2: unknowns in the numerator, (ax + b)/((x - 3)(x + 1)) = 2/(x - 3) + 5/(x + 1) -> b;
# options = sign x each numerator multiplied by its own denominator (cross-multiplication slip)
Q('u1e6q11', U1[2], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، حيث $a,\ b$ ثابتان، فإنّ قيمة $b$ هي:", (r'\frac{ax+b}{(x-3)(x+1)}', (a*x+b)/((x-3)*(x+1))), (r'\frac{2}{x-3}+\frac{5}{x+1}', 2/(x-3)+5/(x+1))),
  [O('-13', -13), O('13', 13), O('-1', -1), O('1', 1)],
  r"بتوحيد المقامين: $2(x+1)+5(x-3)=7x-13$" "\n"
  r"إذن $ax+b=7x-13$ ، أي $a=7$ و $b=-13$",
  truth=lambda: solve(Poly(a*x+b-2*(x+1)-5*(x-3), x).all_coeffs(), [a, b])[b]),
# [p17] E (expected; WB u1-l2 #17 and #19), template 2026 #2: symbolic (ax + b)/(x - c)^2, which decomposition in terms of a, b, c;
# options = constants swapped x sign of ac
Q('u1e6q12', U1[2], 'medium',
  F(r"إذا كانت $a,\ b,\ c$ ثوابت، فأيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{ax+b}{(x-c)^{2}}', (a*x+b)/(x-c)**2)),
  [O(r'\frac{a}{x-c}+\frac{ac+b}{(x-c)^{2}}', a/(x-c)+(a*c+b)/(x-c)**2), O(r'\frac{ac+b}{x-c}+\frac{a}{(x-c)^{2}}', (a*c+b)/(x-c)+a/(x-c)**2),
   O(r'\frac{a}{x-c}+\frac{b-ac}{(x-c)^{2}}', a/(x-c)+(b-a*c)/(x-c)**2), O(r'\frac{b-ac}{x-c}+\frac{a}{(x-c)^{2}}', (b-a*c)/(x-c)+a/(x-c)**2)],
  r"$ax+b=A(x-c)+B$ ، ومعامل $x$ يعطي $A=a$ ، وعند $x=c$: $B=ac+b$",
  truth=(a*x+b)/(x-c)**2),
]


# ================================================================== EXAM 7
def fig_box():
    """gift box with edges x, x + 2, x + 5 (u1e7q7): letters only, so the figure does not give the answer away."""
    def draw(fig, ax):
        _sketch(fig, ax)
        W, H, dx, dy = 4.4, 1.9, 1.4, 0.9
        ax.fill([0, W, W, 0], [0, 0, H, H], color='#cfe0f5')
        ax.fill([0, W, W + dx, dx], [H, H, H + dy, H + dy], color='#e6eff9')
        ax.fill([W, W + dx, W + dx, W], [0, dy, H + dy, H], color='#9cc3ef')
        for p_, q_ in [((0, 0), (W, 0)), ((W, 0), (W, H)), ((W, H), (0, H)), ((0, H), (0, 0)), ((0, H), (dx, H + dy)),
                       ((dx, H + dy), (W + dx, H + dy)), ((W + dx, H + dy), (W, H)), ((W + dx, H + dy), (W + dx, dy)), ((W + dx, dy), (W, 0))]:
            ax.plot([p_[0], q_[0]], [p_[1], q_[1]], color='#333333', lw=1.5)
        for p_, q_ in [((0, 0), (dx, dy)), ((dx, dy), (W + dx, dy)), ((dx, dy), (dx, H + dy))]:
            ax.plot([p_[0], q_[0]], [p_[1], q_[1]], color='#666666', lw=1, ls='--')
        ax.text(W/2, -0.5, r'$x+5$', ha='center', fontsize=12)
        ax.text(W + dx/2 + 0.2, dy/2 - 0.3, r'$x+2$', fontsize=12)
        ax.text(W + dx + 0.15, dy + H/2 - 0.1, r'$x$', fontsize=12)
        ax.set_xlim(-0.2, W + dx + 1.1); ax.set_ylim(-0.8, H + dy + 0.2)
    return draw


E7 = [
# [a2] 2026 #1: the same, but the given root is a fraction (zero of 3x + 1) and the leading coefficient 3, the other two roots integers;
# options = sign of each root
Q('u1e7q1', U1[1], 'medium',
  F(r"إذا كان $x=-\frac{1}{3}$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ لها حلَّين آخرين هما:", (r'3x^{3}+13x^{2}', 3*x**3+13*x**2), (r'11x+5', 11*x+5)),
  [O(r'x=1,\ x=-5', S_(1, -5), 'set'), O(r'x=-1,\ x=5', S_(-1, 5), 'set'),
   O(r'x=1,\ x=5', S_(1, 5), 'set'), O(r'x=-1,\ x=-5', S_(-1, -5), 'set')],
  r"نكتب المعادلة: $3x^3+13x^2-11x-5=0$ ، وبالقسمة التركيبية على $x=-\frac13$: $3,\ 13,\ -11,\ -5 \to 3,\ 12,\ -15,\ 0$" "\n"
  r"$3x^2+12x-15=3(x+5)(x-1)=0 \Rightarrow x=1$ أو $x=-5$",
  truth=lambda: other_roots(3*x**3+13*x**2-11*x-5, -R(1, 3))),
# [a4] E (expected; WB u1-l1 #9), template 2026 #1: one root given -> the number of real solutions
# (first use: the quotient x^2 + x + 3 has a negative discriminant); options 0, 1, 2, 3
Q('u1e7q2', U1[1], 'medium',
  F(r"إذا كان $x=2$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ عدد الحلول الحقيقية لهذه المعادلة هو:", (r'x^{3}+x', x**3+x), (r'x^{2}+6', x**2+6)),
  [O('1', 1), O('2', 2), O('3', 3), O('0', 0)],
  r"نكتب المعادلة: $x^3-x^2+x-6=0$ ، وبالقسمة التركيبية على $(x-2)$: $1,\ -1,\ 1,\ -6 \to 1,\ 1,\ 3,\ 0$" "\n"
  r"مميّز $x^2+x+3$ هو $1-12=-11<0$ ، فلا حلول حقيقية أخرى، وللمعادلة حلّ حقيقي واحد.",
  truth=lambda: len(set(real_roots(Poly(x**3-x**2+x-6, x))))),
# [a9] E (expected), template 2026 #2 «أيُّ الآتية»: which value IS a possible rational zero, leading coefficient 2;
# options = the answer, p/q swapped, a factor of the leading coefficient as a numerator, a factor of the constant as a denominator
IndexQ('u1e7q3', U1[1], 'easy',
  F(r"أيُّ الآتية من الأصفار النسبية المُحتملة للاقتران: $f(x)=«0»$ ؟", (r'2x^{3}-3x^{2}+x+5', 2*x**3-3*x**2+x+5)),
  [O(r'\frac{5}{2}', R(5, 2)), O(r'\frac{2}{5}', R(2, 5)), O('2', 2), O(r'-\frac{1}{5}', -R(1, 5))],
  r"$p$ من عوامل $5$ ، و $q$ من عوامل $2$ ، فالأصفار النسبية المحتملة: $\pm1,\ \pm5,\ \pm\frac12,\ \pm\frac52$" "\n"
  r"ومنها $\frac52$.",
  truth=lambda vals: only(vals, lambda v_: sympify(v_) in _possible_zeros(5, 2))),
# [b6] E (expected), template 2026 #3: f(x) = (x - 2)(quadratic) + 5 written in that form -> the remainder on (x + 1), i.e. the value f(-1);
# options = correct, +5 forgotten, zero sign, the remainder on (x - 2) instead
Q('u1e7q4', U1[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ باقي قسمة $f(x)$ على $(x+1)$ هو:", (r'(x-2)(x^{2}+x-3)+5', (x-2)*(x**2+x-3)+5)),
  [O('14', 14), O('9', 9), O('6', 6), O('5', 5)],
  r"الباقي $f(-1)=(-1-2)(1-1-3)+5=(-3)(-3)+5=14$",
  truth=lambda: rem((x-2)*(x**2+x-3)+5, -1)),
# [b7] E (expected), template 2026 #3: quotient and remainder on dividing f by (x + 2) are given -> which is f(x);
# options = sign of the divisor x sign of the remainder
Q('u1e7q5', U1[1], 'easy',
  r"إذا كان ناتج قسمة كثير الحدود $f(x)$ على $(x+2)$ هو $x^{2}-3x+1$ والباقي $4$ ، فإنّ $f(x)$ يساوي:",
  [O('x^{3}-x^{2}-5x+6', x**3-x**2-5*x+6), O('x^{3}-x^{2}-5x-2', x**3-x**2-5*x-2),
   O('x^{3}-5x^{2}+7x+2', x**3-5*x**2+7*x+2), O('x^{3}-5x^{2}+7x-6', x**3-5*x**2+7*x-6)],
  r"$f(x)=(x+2)(x^2-3x+1)+4=x^3-x^2-5x+2+4=x^3-x^2-5x+6$",
  truth=lambda: expand((x+2)*(x**2-3*x+1)+4)),
# [c7] E (expected), template 2026 #3: remainder on x(x - 3) from the two remainders: the divisor x gives b at once (r = ax + b);
# options = zero sign x a and b swapped
Q('u1e7q6', U1[1], 'medium',
  r"إذا كان باقي قسمة كثير الحدود $f(x)$ على $x$ هو $-2$ ، وباقي قسمته على $(x-3)$ هو $7$ ، فإنّ باقي قسمة $f(x)$ على $x(x-3)$ هو:",
  [O('3x-2', 3*x-2), O('-3x-2', -3*x-2), O('-2x+3', -2*x+3), O('-2x-3', -2*x-3)],
  r"الباقي على الصورة $ax+b$ ، و $f(0)=b=-2$" "\n"
  r"$f(3)=3a+b=7 \Rightarrow 3a=9 \Rightarrow a=3$ ، إذن الباقي $3x-2$",
  truth=lambda: (lambda s_: s_[a]*x+s_[b])(solve([b+2, 3*a+b-7], [a, b]))),
# [e2] E (expected; WB u1-l1 #5), template 2026 #17 (list of small integers): box with edges x, x + 2, x + 5 and a numeric volume -> x;
# options = x, the other two edges, x from the wrong factorisation 120 = 4 x 5 x 6
Q('u1e7q7', U1[1], 'medium',
  r"يُبيّن الشكل الآتي علبة هدايا على شكل متوازي مستطيلات، أبعادها بالسنتيمتر، وحجمها $120\ \text{cm}^3$ ، فإنّ قيمة $x$ هي:",
  [O('3', 3, units='cm'), O('4', 4, units='cm'), O('5', 5, units='cm'), O('8', 8, units='cm')],
  r"$x(x+2)(x+5)=120 \Rightarrow x^3+7x^2+10x-120=0$" "\n"
  r"$x=3$ صفر: $27+63+30-120=0$ ، والناتج $x^2+10x+40$ مميّزه سالب، إذن $x=3\ \text{cm}$",
  truth=lambda: [r_ for r_ in solve(x*(x+2)*(x+5)-120, x) if r_.is_real and r_ > 0][0],
  figure=figure('u1e7q7', fig_box(), 3.4, 2.3)),
# [p4] E (expected; WB u1-l2 #6), template 2026 #2: reversed difference of squares (15 + x)/(9 - x^2): sign trap of the factor (3 - x);
# options = factors (3 - x)(3 + x) kept or read as (x - 3)(x + 3) x sign of the second constant
Q('u1e7q8', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{15+x}{9-x^{2}}', (15+x)/(9-x**2))),
  [O(r'\frac{3}{3-x}+\frac{2}{3+x}', 3/(3-x)+2/(3+x)), O(r'\frac{3}{x-3}-\frac{2}{x+3}', 3/(x-3)-2/(x+3)),
   O(r'\frac{3}{x-3}+\frac{2}{x+3}', 3/(x-3)+2/(x+3)), O(r'\frac{3}{3-x}-\frac{2}{3+x}', 3/(3-x)-2/(3+x))],
  r"$9-x^2=(3-x)(3+x)$ ، و $15+x=A(3+x)+B(3-x)$" "\n"
  r"عند $x=3$: $18=6A \Rightarrow A=3$ ، وعند $x=-3$: $12=6B \Rightarrow B=2$",
  truth=(15+x)/(9-x**2)),
# [p7] E (expected; WB u1-l2 #1), template 2026 #2: the numerator cancels a factor first: simplify, then decompose;
# options = with or without the term of the cancelled factor (not simplifying) x sign of the first constant
Q('u1e7q9', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{x^{2}+x-6}{(x-2)(x+1)(x-1)}', (x**2+x-6)/((x-2)*(x+1)*(x-1)))),
  [O(r'-\frac{1}{x+1}+\frac{2}{x-1}', -1/(x+1)+2/(x-1)), O(r'\frac{1}{x+1}+\frac{2}{x-1}', 1/(x+1)+2/(x-1)),
   O(r'\frac{1}{x-2}-\frac{1}{x+1}+\frac{2}{x-1}', 1/(x-2)-1/(x+1)+2/(x-1)), O(r'\frac{1}{x-2}+\frac{1}{x+1}+\frac{2}{x-1}', 1/(x-2)+1/(x+1)+2/(x-1))],
  r"$x^2+x-6=(x+3)(x-2)$ ، فالمقدار بعد الاختصار $\dfrac{x+3}{(x+1)(x-1)}$" "\n"
  r"$x+3=A(x-1)+B(x+1)$: عند $x=-1$: $A=-1$ ، وعند $x=1$: $B=2$",
  truth=(x**2+x-6)/((x-2)*(x+1)*(x-1))),
# [p9] E (expected; WB u1-l2 #8), template 2026 #2: x^2(x + 3) type, A/x + B/x^2 + C/(x + 3) -> A; options = sign x not dividing by 3
Q('u1e7q10', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x}+\dfrac{B}{x^{2}}+\dfrac{C}{x+3}$ ، فإنّ قيمة الثابت $A$ هي:", (r'\frac{2x^{2}-x+6}{x^{3}+3x^{2}}', (2*x**2-x+6)/(x**3+3*x**2))),
  [O('-1', -1), O('1', 1), O('-3', -3), O('3', 3)],
  r"$x^3+3x^2=x^2(x+3)$ ، و $2x^2-x+6=Ax(x+3)+B(x+3)+Cx^2$ ، عند $x=0$: $B=2$" "\n"
  r"معامل $x$: $-1=3A+B \Rightarrow 3A=-3 \Rightarrow A=-1$",
  truth=lambda: solve(Poly(2*x**2-x+6-a*x*(x+3)-b*(x+3)-c*x**2, x).all_coeffs(), [a, b, c])[a]),
# [p10] E (expected; WB u1-l2 #3), template 2026 #2: linear times irreducible quadratic, which decomposition;
# options = sign of C in (3x + C) x A divided by 5 or not
Q('u1e7q11', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{4x^{2}-x+2}{(x-1)(x^{2}+4)}', (4*x**2-x+2)/((x-1)*(x**2+4)))),
  [O(r'\frac{1}{x-1}+\frac{3x+2}{x^{2}+4}', 1/(x-1)+(3*x+2)/(x**2+4)), O(r'\frac{1}{x-1}+\frac{3x-2}{x^{2}+4}', 1/(x-1)+(3*x-2)/(x**2+4)),
   O(r'\frac{5}{x-1}+\frac{3x+2}{x^{2}+4}', 5/(x-1)+(3*x+2)/(x**2+4)), O(r'\frac{5}{x-1}+\frac{3x-2}{x^{2}+4}', 5/(x-1)+(3*x-2)/(x**2+4))],
  r"$4x^2-x+2=A(x^2+4)+(Bx+C)(x-1)$ ، عند $x=1$: $5=5A \Rightarrow A=1$" "\n"
  r"معامل $x^2$: $4=A+B \Rightarrow B=3$ ، والحدّ الثابت: $2=4A-C \Rightarrow C=2$",
  truth=(4*x**2-x+2)/((x-1)*(x**2+4))),
# [p19] E (expected), template 2026 #2: distinct factors, the constants asked: A - B; options = sign of A x sign of B
Q('u1e7q12', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x+1}+\dfrac{B}{x-2}$ ، فإنّ قيمة $A-B$ هي:", (r'\frac{7x-8}{(x+1)(x-2)}', (7*x-8)/((x+1)*(x-2)))),
  [O('3', 3), O('-7', -7), O('7', 7), O('-3', -3)],
  r"$7x-8=A(x-2)+B(x+1)$" "\n"
  r"عند $x=-1$: $-15=-3A \Rightarrow A=5$ ، وعند $x=2$: $6=3B \Rightarrow B=2$ ، إذن $A-B=3$",
  truth=lambda: (lambda s_: s_[a]-s_[b])(solve(Poly(7*x-8-a*(x-2)-b*(x+1), x).all_coeffs(), [a, b]))),
]

EXAMS_4_7 = [('الاختبار الرابع', E4), ('الاختبار الخامس', E5), ('الاختبار السادس', E6), ('الاختبار السابع', E7)]
