"""Unit-1 exams 8-10 (imported by u1.py). Every item names its model in the comment above it: 2026 = the 2008-generation
paper; 2026r = 2026 repeaters; 2025/2024/2023 = summer paper 1; 2025s/2024s = supplementary; E = expected (a 2008-book skill the
ministry has not asked yet; WB = exercise-book exercise), written with a ministry template, no harder than the ministry items of its lesson."""
from s1_helpers import *
from s1_helpers import _sketch

A_, B_, C_ = symbols('A B C')      # unknown constants of a decomposition form (u1e8q12, u1e9q11)


def _can_form(form, frac):
    """True when constants A, B, C exist that make the form identically equal to the fraction."""
    eqs = Poly(expand(numer(together(form - frac))), x).all_coeffs()
    return linsolve(eqs, [A_, B_, C_]) != EmptySet


# ================================================================== EXAM 8
FRAC8_12 = (x + 5)/((x - 2)*(x**2 - 9))

E8 = [
# [a1] 2026 #1: cubic written x^3 + ax^2 = bx + c, the given root positive and the other two both negative (x^2 + 7x + 6);
# options = sign of each root
Q('u1e8q1', U1[1], 'easy',
  F(r"إذا كان $x=2$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ لها حلَّين آخرين هما:", (r'x^{3}+5x^{2}', x**3+5*x**2), (r'8x+12', 8*x+12)),
  [O(r'x=-1,\ x=-6', S_(-1, -6), 'set'), O(r'x=1,\ x=6', S_(1, 6), 'set'),
   O(r'x=-1,\ x=6', S_(-1, 6), 'set'), O(r'x=1,\ x=-6', S_(1, -6), 'set')],
  r"نكتب المعادلة: $x^3+5x^2-8x-12=0$ ، وبالقسمة التركيبية على $(x-2)$: $1,\ 5,\ -8,\ -12 \to 1,\ 7,\ 6,\ 0$" "\n"
  r"$x^2+7x+6=(x+1)(x+6)=0 \Rightarrow x=-1$ أو $x=-6$",
  truth=lambda: other_roots(x**3+5*x**2-8*x-12, 2)),
# [a6] E (expected; WB u1-l1 #7), template 2026 #1: complete factorisation, leading coefficient 3, no root given; x = 1 by trial and the
# quotient 3x^2 + x - 4 has (x - 1) again, so the factor is repeated; options = sign of the squared factor x sign of (3x + 4)
Q('u1e8q2', U1[1], 'medium',
  F(r"التحليل الكامل لكثير الحدود: $«0»$ هو:", (r'3x^{3}-2x^{2}-5x+4', 3*x**3-2*x**2-5*x+4)),
  [O('(x-1)^{2}(3x+4)', (x-1)**2*(3*x+4)), O('(x+1)^{2}(3x+4)', (x+1)**2*(3*x+4)),
   O('(x-1)^{2}(3x-4)', (x-1)**2*(3*x-4)), O('(x+1)^{2}(3x-4)', (x+1)**2*(3*x-4))],
  r"$f(1)=3-2-5+4=0$ ، وبالقسمة التركيبية على $(x-1)$: $3,\ -2,\ -5,\ 4 \to 3,\ 1,\ -4,\ 0$" "\n"
  r"$3x^2+x-4=(3x+4)(x-1)$ ، إذن $f(x)=(x-1)^2(3x+4)$",
  truth=3*x**3-2*x**2-5*x+4),
# [b1] E (expected; WB u1-l1 #2), template 2026 #3: table division of a quartic by (x - 2): quotient and remainder;
# options = quotient from the zero 2 or -2 x remainder f(2) = 2 or f(-2) = -2
Q('u1e8q3', U1[1], 'easy',
  F(r"عند قسمة $f(x)=«0»$ على $(x-2)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r$ هما:", (r'2x^{4}+x^{3}-9x^{2}-3x+4', 2*x**4+x**3-9*x**2-3*x+4)),
  [O(r'q(x)=2x^{3}+5x^{2}+x-1,\ r=2', Tuple(2*x**3+5*x**2+x-1, 2), 'pairs'), O(r'q(x)=2x^{3}-3x^{2}-3x+3,\ r=-2', Tuple(2*x**3-3*x**2-3*x+3, -2), 'pairs'),
   O(r'q(x)=2x^{3}+5x^{2}+x-1,\ r=-2', Tuple(2*x**3+5*x**2+x-1, -2), 'pairs'), O(r'q(x)=2x^{3}-3x^{2}-3x+3,\ r=2', Tuple(2*x**3-3*x**2-3*x+3, 2), 'pairs')],
  r"صفر المقسوم عليه $2$ ، وبالقسمة التركيبية: $2,\ 1,\ -9,\ -3,\ 4 \to 2,\ 5,\ 1,\ -1,\ 2$" "\n"
  r"إذن $q(x)=2x^3+5x^2+x-1$ ، و $r=2$",
  truth=lambda: Tuple(*div(2*x**4+x**3-9*x**2-3*x+4, x-2, x))),
# [b5] E (expected; WB p.6 #1-2 example), template 2026 #3: long division by a quadratic, two quotient terms; the x^2 term of the dividend is missing,
# so a sign slip in the first subtraction flips the second quotient term (as in the book's example); options = sign of that term x sign of the remainder
Q('u1e8q4', U1[1], 'medium',
  F(r"عند قسمة $f(x)=«0»$ على $(x^{2}-2x+3)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r(x)$ هما:", (r'x^{3}+2x-1', x**3+2*x-1)),
  [O(r'q(x)=x+2,\ r(x)=3x-7', Tuple(x+2, 3*x-7), 'pairs'), O(r'q(x)=x-2,\ r(x)=3x-7', Tuple(x-2, 3*x-7), 'pairs'),
   O(r'q(x)=x+2,\ r(x)=-3x+7', Tuple(x+2, -3*x+7), 'pairs'), O(r'q(x)=x-2,\ r(x)=-3x+7', Tuple(x-2, -3*x+7), 'pairs')],
  r"$x\,(x^2-2x+3)=x^3-2x^2+3x$ ، والفرق: $2x^2-x-1$" "\n"
  r"$2\,(x^2-2x+3)=2x^2-4x+6$ ، والفرق: $3x-7$ ، إذن $q(x)=x+2$ ، $r(x)=3x-7$",
  truth=lambda: Tuple(*div(x**3+2*x-1, x**2-2*x+3, x))),
# [c2] E (expected), template 2026 #3: remainder on (3x + 1): substitute the fractional zero -1/3;
# options = zero sign x the coefficient 3 ignored (zero 1/3, -1, 1)
Q('u1e8q5', U1[1], 'medium',
  F(r"باقي قسمة الاقتران: $f(x)=«0»$ على $(3x+1)$ هو:", (r'9x^{3}-3x^{2}-7x+3', 9*x**3-3*x**2-7*x+3)),
  [O(r'\frac{14}{3}', R(14, 3)), O(r'\frac{2}{3}', R(2, 3)), O('-2', -2), O('2', 2)],
  r"صفر المقسوم عليه $x=-\frac13$" "\n"
  r"$f\left(-\frac13\right)=-\frac13-\frac13+\frac73+3=\frac{14}{3}$",
  truth=lambda: rem(9*x**3-3*x**2-7*x+3, -R(1, 3))),
# [d2] E (expected), template 2026 #3: (2x - 3) is a factor -> k (fractional zero 3/2); options = sign of the zero x sign slip when moving
Q('u1e8q6', U1[1], 'medium',
  F(r"إذا كان $(2x-3)$ أحد عوامل الاقتران: $f(x)=«0»$ ، فإنّ قيمة الثابت $k$ هي:", (r'2x^{3}+x^{2}+kx-3', 2*x**3+x**2+k*x-3)),
  [O('-4', -4), O('4', 4), O('-5', -5), O('5', 5)],
  r"صفر العامل $x=\frac32$: $f\left(\frac32\right)=\frac{27}{4}+\frac94+\frac32k-3=6+\frac32k$" "\n"
  r"$6+\frac32k=0 \Rightarrow k=-4$",
  truth=lambda: solve(rem(2*x**3+x**2+k*x-3, R(3, 2)), k)[0]),
# [d4] E (expected), template 2026 #3: divisible by x^2 - 2x - 3 with one unknown; the zero -1 gives k at once;
# options = sign slip x the wrong factorisation (x - 1)(x + 3)
Q('u1e8q7', U1[1], 'medium',
  F(r"إذا كان الاقتران: $f(x)=«0»$ يقبل القسمة على $(x^{2}-2x-3)$ ، فإنّ قيمة الثابت $k$ هي:", (r'x^{3}+x^{2}+kx-9', x**3+x**2+k*x-9)),
  [O('-9', -9), O('9', 9), O('7', 7), O('-7', -7)],
  r"$x^2-2x-3=(x-3)(x+1)$ ، فكلٌّ منهما عامل للاقتران" "\n"
  r"$f(-1)=-1+1-k-9=0 \Rightarrow k=-9$",
  truth=lambda: solve(div(x**3+x**2+k*x-9, x**2-2*x-3, x)[1].coeff(x, 1), k)[0]),
# [p2] E (expected), template 2026 #2: two distinct linear factors, factored denominator, one negative constant; options = constants swapped x sign
Q('u1e8q8', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{x+11}{(x-4)(x+1)}', (x+11)/((x-4)*(x+1)))),
  [O(r'\frac{3}{x-4}-\frac{2}{x+1}', 3/(x-4)-2/(x+1)), O(r'\frac{2}{x-4}-\frac{3}{x+1}', 2/(x-4)-3/(x+1)),
   O(r'\frac{3}{x-4}+\frac{2}{x+1}', 3/(x-4)+2/(x+1)), O(r'\frac{2}{x-4}+\frac{3}{x+1}', 2/(x-4)+3/(x+1))],
  r"$x+11=A(x+1)+B(x-4)$" "\n"
  r"عند $x=4$: $15=5A \Rightarrow A=3$ ، وعند $x=-1$: $10=-5B \Rightarrow B=-2$",
  truth=(x+11)/((x-4)*(x+1))),
# [p8] E (expected; WB u1-l2 #2), template 2026 #2: x(x + 1)^2 type, the constant of the squared term (second use; the first use, exam 9, asks the decomposition);
# options = sign of C, and the other two constants A = 5, B = -5
Q('u1e8q9', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x}+\dfrac{B}{x+1}+\dfrac{C}{(x+1)^{2}}$ ، فإنّ قيمة الثابت $C$ هي:", (r'\frac{2x+5}{x(x+1)^{2}}', (2*x+5)/(x*(x+1)**2))),
  [O('-3', -3), O('3', 3), O('5', 5), O('-5', -5)],
  r"$2x+5=A(x+1)^2+Bx(x+1)+Cx$" "\n"
  r"عند $x=-1$: $3=-C \Rightarrow C=-3$",
  truth=lambda: solve(Poly(2*x+5-a*(x+1)**2-b*x*(x+1)-c*x, x).all_coeffs(), [a, b, c])[c]),
# [p10] E (expected; WB u1-l2 #3), template 2026 #2: (2x + 1)(x^2 + 2), the linear factor with a coefficient as in WB #3, which decomposition;
# options = sign of C in (x + C) x A divided by the coefficient 2 or not
Q('u1e8q10', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{4x^{2}-5x+1}{(2x+1)(x^{2}+2)}', (4*x**2-5*x+1)/((2*x+1)*(x**2+2)))),
  [O(r'\frac{2}{2x+1}+\frac{x-3}{x^{2}+2}', 2/(2*x+1)+(x-3)/(x**2+2)), O(r'\frac{2}{2x+1}+\frac{x+3}{x^{2}+2}', 2/(2*x+1)+(x+3)/(x**2+2)),
   O(r'\frac{1}{2x+1}+\frac{x-3}{x^{2}+2}', 1/(2*x+1)+(x-3)/(x**2+2)), O(r'\frac{1}{2x+1}+\frac{x+3}{x^{2}+2}', 1/(2*x+1)+(x+3)/(x**2+2))],
  r"$4x^2-5x+1=A(x^2+2)+(Bx+C)(2x+1)$ ، عند $x=-\frac12$: $\frac92=\frac94A \Rightarrow A=2$" "\n"
  r"معامل $x^2$: $4=A+2B \Rightarrow B=1$ ، والحدّ الثابت: $1=2A+C \Rightarrow C=-3$",
  truth=(4*x**2-5*x+1)/((2*x+1)*(x**2+2))),
# [p14] E (expected; WB u1-l2 #16), template 2026 #2: reverse with the squared factor x^2 and a subtracted fraction (first use, exam 6: (x + 1)^2 and all plus);
# options = numerators: sign of the last term x second fraction multiplied by (x + 2) or not
Q('u1e8q11', U1[2], 'medium',
  F(r"أيُّ الآتية يُمكِن كتابته في صورة الكسور الجزئية: $«0»$ ؟", (r'\frac{2}{x}+\frac{1}{x^{2}}-\frac{1}{x+2}', 2/x+1/x**2-1/(x+2))),
  [O(r'\frac{x^{2}+5x+2}{x^{2}(x+2)}', (x**2+5*x+2)/(x**2*(x+2))), O(r'\frac{3x^{2}+5x+2}{x^{2}(x+2)}', (3*x**2+5*x+2)/(x**2*(x+2))),
   O(r'\frac{x^{2}+4x+1}{x^{2}(x+2)}', (x**2+4*x+1)/(x**2*(x+2))), O(r'\frac{3x^{2}+4x+1}{x^{2}(x+2)}', (3*x**2+4*x+1)/(x**2*(x+2)))],
  r"المقام المشترك $x^2(x+2)$ ، والبسط: $2x(x+2)+(x+2)-x^2$" "\n"
  r"$2x^2+4x+x+2-x^2=x^2+5x+2$",
  truth=2/x+1/x**2-1/(x+2)),
# [p16] E (expected), template 2026 #2: the correct FORM for (x - 2)(x^2 - 9): the quadratic is a difference of squares and factors first (not m5q4's denominator);
# options = correct, quadratic left unfactored, a factor dropped, x^2 - 9 taken as (x - 3)^2
IndexQ('u1e8q12', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل الصورة الصحيحة لتجزئة المقدار النسبي $«0»$ إلى كسور جزئية، حيث $A$ و $B$ و $C$ ثوابت؟", (r'\frac{x+5}{(x-2)(x^{2}-9)}', FRAC8_12)),
  [O(r'\frac{A}{x-2}+\frac{B}{x-3}+\frac{C}{x+3}', A_/(x-2)+B_/(x-3)+C_/(x+3)), O(r'\frac{A}{x-2}+\frac{B}{x^{2}-9}', A_/(x-2)+B_/(x**2-9)),
   O(r'\frac{A}{x-2}+\frac{B}{x-3}', A_/(x-2)+B_/(x-3)), O(r'\frac{A}{x-2}+\frac{B}{x-3}+\frac{C}{(x-3)^{2}}', A_/(x-2)+B_/(x-3)+C_/(x-3)**2)],
  r"$x^2-9=(x-3)(x+3)$ ، فالمقام ثلاثة عوامل خطية مختلفة، ولكلٍّ منها كسر بسطه ثابت:" "\n"
  r"$\dfrac{A}{x-2}+\dfrac{B}{x-3}+\dfrac{C}{x+3}$",
  truth=lambda vals: only(vals, lambda v_: _can_form(v_, FRAC8_12))),
]


# ================================================================== EXAM 9
FRAC9_11 = (2*x**2 + x + 1)/((x + 2)*(x**2 + 3))


def fig_fish_tank():
    """fish tank with the length labelled x - 5 and the other two edges marked ? (u1e9q7, as the book's figure): the figure does not give the answer away."""
    def draw(fig, ax):
        _sketch(fig, ax)
        W, H, dx, dy, wl = 4.4, 2.1, 1.3, 0.8, 1.45
        ax.fill([0, W, W, 0], [0, 0, H, H], color='#eef4fb')
        ax.fill([0, W, W + dx, dx], [H, H, H + dy, H + dy], color='#f6f9fd')
        ax.fill([W, W + dx, W + dx, W], [0, dy, H + dy, H], color='#dde9f7')
        ax.fill([0, W, W, 0], [0, 0, wl, wl], color='#9cc3ef')
        ax.fill([W, W + dx, W + dx, W], [0, dy, wl + dy, wl], color='#7fb0e6')
        ax.fill([0, W, W + dx, dx], [wl, wl, wl + dy, wl + dy], color='#c4dbf5')
        for p_, q_ in [((0, 0), (W, 0)), ((W, 0), (W, H)), ((W, H), (0, H)), ((0, H), (0, 0)), ((0, H), (dx, H + dy)),
                       ((dx, H + dy), (W + dx, H + dy)), ((W + dx, H + dy), (W, H)), ((W + dx, H + dy), (W + dx, dy)), ((W + dx, dy), (W, 0))]:
            ax.plot([p_[0], q_[0]], [p_[1], q_[1]], color='#333333', lw=1.5)
        for p_, q_ in [((0, 0), (dx, dy)), ((dx, dy), (W + dx, dy)), ((dx, dy), (dx, H + dy))]:
            ax.plot([p_[0], q_[0]], [p_[1], q_[1]], color='#666666', lw=1, ls='--')
        ax.text(W/2, -0.5, r'$x-5$', ha='center', fontsize=12)
        ax.text(W + dx/2 + 0.2, dy/2 - 0.3, r'$?$', fontsize=12)
        ax.text(W + dx + 0.15, dy + H/2 - 0.1, r'$?$', fontsize=12)
        ax.set_xlim(-0.2, W + dx + 0.7); ax.set_ylim(-0.8, H + dy + 0.2)
    return draw


E9 = [
# [a1] 2026 #1: cubic written x^3 + ax^2 = bx + c with a negative x^2 term on the left, given root -3, quotient x^2 - 4x - 5; options = sign of each root
Q('u1e9q1', U1[1], 'easy',
  F(r"إذا كان $x=-3$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ لها حلَّين آخرين هما:", (r'x^{3}-x^{2}', x**3-x**2), (r'17x+15', 17*x+15)),
  [O(r'x=5,\ x=-1', S_(5, -1), 'set'), O(r'x=-5,\ x=1', S_(-5, 1), 'set'),
   O(r'x=5,\ x=1', S_(5, 1), 'set'), O(r'x=-5,\ x=-1', S_(-5, -1), 'set')],
  r"نكتب المعادلة: $x^3-x^2-17x-15=0$ ، وبالقسمة التركيبية على $(x+3)$: $1,\ -1,\ -17,\ -15 \to 1,\ -4,\ -5,\ 0$" "\n"
  r"$x^2-4x-5=(x-5)(x+1)=0 \Rightarrow x=5$ أو $x=-1$",
  truth=lambda: other_roots(x**3-x**2-17*x-15, -3)),
# [a3] E (expected; WB u1-l1 #9), template 2026 #1: one root given -> the SUM of the other two roots (first wave, e5q1: the product);
# the equation is arranged x^3 + c = ax^2 + bx and the quotient x^2 + 2x - 3 factors over the integers; options = sum vs product x sign
Q('u1e9q2', U1[1], 'medium',
  F(r"إذا كان $x=4$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ مجموع الحلَّين الآخرين لها هو:", (r'x^{3}+12', x**3+12), (r'2x^{2}+11x', 2*x**2+11*x)),
  [O('-2', -2), O('2', 2), O('-3', -3), O('3', 3)],
  r"نكتب المعادلة: $x^3-2x^2-11x+12=0$ ، وبالقسمة التركيبية على $(x-4)$: $1,\ -2,\ -11,\ 12 \to 1,\ 2,\ -3,\ 0$" "\n"
  r"$x^2+2x-3=(x+3)(x-1)=0 \Rightarrow x=-3$ أو $x=1$ ، ومجموعهما $-2$",
  truth=lambda: Add(*other_roots(x**3-2*x**2-11*x+12, 4))),
# [a10] E (expected), template 2026 #2 «أيُّ الآتية»: which linear expression is a factor; this time the factor has a coefficient (first wave, e4q3: integer zeros only);
# options = coefficient 2 kept or dropped x sign
IndexQ('u1e9q3', U1[1], 'easy',
  F(r"أيُّ الآتية يُعدّ عاملًا للاقتران: $f(x)=«0»$ ؟", (r'2x^{3}+9x^{2}+7x-6', 2*x**3+9*x**2+7*x-6)),
  [O('(2x-1)', 2*x-1), O('(2x+1)', 2*x+1), O('(x-1)', x-1), O('(x+1)', x+1)],
  r"نعوّض صفر كل بديل: $f\left(\frac12\right)=\frac14+\frac94+\frac72-6=0$ ، إذن $(2x-1)$ عامل" "\n"
  r"أمّا $f\left(-\frac12\right)=-\frac{15}{2}$ ، $f(1)=12$ ، $f(-1)=-6$",
  truth=lambda vals: only(vals, lambda v_: rem(2*x**3+9*x**2+7*x-6, solve(v_, x)[0]) == 0)),
# [b3] E (expected; book «طريقة الجدول»), template 2026 #3: synthetic-division table printed in the stem, the zero a in the corner and the last column blank -> the remainder
# (first wave, e4q4: a coefficient k); options = sign of the product 2 x (-3) x sign of the sum
Q('u1e9q4', U1[1], 'medium',
  F(r"إذا كان الجدول الآتي يُمثِّل القسمة التركيبية لكثير الحدود: $f(x)=«0»$ على $(x-a)$: $$\begin{array}{r|rrrr}a & 2 & -3 & -5 & 9\\ & \downarrow & 4 & 2 & \square\\ \hline & 2 & 1 & -3 & r\end{array}$$ فإنّ قيمة الباقي $r$ هي:",
    (r'2x^{3}-3x^{2}-5x+9', 2*x**3-3*x**2-5*x+9)),
  [O('3', 3), O('-3', -3), O('15', 15), O('-15', -15)],
  r"العدد $4$ ناتج ضرب الصفر في $2$: $2a=4 \Rightarrow a=2$" "\n"
  r"$\square=2\times(-3)=-6$ ، و $r=9+(-6)=3$",
  truth=lambda: rem(2*x**3-3*x**2-5*x+9, solve(2*a-4, a)[0])),
# [b5] E (expected; WB p.6 #1-2 example), template 2026 #3: long division by a quadratic, leading coefficient 2 and no missing term (first use, q4 of exam 8: monic with a missing term);
# options = sign of the second quotient term x sign of the remainder
Q('u1e9q5', U1[1], 'medium',
  F(r"عند قسمة $f(x)=«0»$ على $(x^{2}+x-1)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r(x)$ هما:", (r'2x^{3}-x^{2}-x+2', 2*x**3-x**2-x+2)),
  [O(r'q(x)=2x-3,\ r(x)=4x-1', Tuple(2*x-3, 4*x-1), 'pairs'), O(r'q(x)=2x+3,\ r(x)=4x-1', Tuple(2*x+3, 4*x-1), 'pairs'),
   O(r'q(x)=2x-3,\ r(x)=-4x+1', Tuple(2*x-3, -4*x+1), 'pairs'), O(r'q(x)=2x+3,\ r(x)=-4x+1', Tuple(2*x+3, -4*x+1), 'pairs')],
  r"$2x\,(x^2+x-1)=2x^3+2x^2-2x$ ، والفرق: $-3x^2+x+2$" "\n"
  r"$-3\,(x^2+x-1)=-3x^2-3x+3$ ، والفرق: $4x-1$ ، إذن $q(x)=2x-3$ ، $r(x)=4x-1$",
  truth=lambda: Tuple(*div(2*x**3-x**2-x+2, x**2+x-1, x))),
# [d1] E (expected), template 2026 #3: (x + 2) is a factor -> the constant k, here the coefficient of x^2 (m6q1, u1e1q4: the coefficient of x);
# options = zero sign x sign slip when moving
Q('u1e9q6', U1[1], 'easy',
  F(r"إذا كان $(x+2)$ أحد عوامل الاقتران: $f(x)=«0»$ ، فإنّ قيمة الثابت $k$ هي:", (r'x^{3}+kx^{2}-10x-24', x**3+k*x**2-10*x-24)),
  [O('3', 3), O('-3', -3), O('9', 9), O('-9', -9)],
  r"$f(-2)=-8+4k+20-24=4k-12$" "\n"
  r"$4k-12=0 \Rightarrow k=3$",
  truth=lambda: solve(rem(x**3+k*x**2-10*x-24, -2), k)[0]),
# [e1] E (expected; WB u1-l1 #3), template 2026 #18 (figure, units in the stem and the options): V(x) is the volume of a fish tank, one dimension (x - 5) given -> the other two;
# options = sign of each dimension
Q('u1e9q7', U1[1], 'medium',
  F(r"يُبيّن الشكل الآتي حوض سمك على شكل متوازي مستطيلات، يُمثِّل الاقتران: $V(x)=«0»$ حجمه بالسنتيمتر المكعب. إذا كان طول الحوض $(x-5)\ \text{cm}$ ، فإنّ بُعديه الآخرين هما:", (r'x^{3}+x^{2}-22x-40', x**3+x**2-22*x-40)),
  [O(r'(x+2)\ \text{cm},\ (x+4)\ \text{cm}', S_(x+2, x+4), 'set'), O(r'(x-2)\ \text{cm},\ (x-4)\ \text{cm}', S_(x-2, x-4), 'set'),
   O(r'(x+2)\ \text{cm},\ (x-4)\ \text{cm}', S_(x+2, x-4), 'set'), O(r'(x-2)\ \text{cm},\ (x+4)\ \text{cm}', S_(x-2, x+4), 'set')],
  r"بالقسمة التركيبية على $(x-5)$: $1,\ 1,\ -22,\ -40 \to 1,\ 6,\ 8,\ 0$" "\n"
  r"$x^2+6x+8=(x+2)(x+4)$",
  truth=lambda: S_(*[g_ for g_, _ in factor_list(cancel((x**3+x**2-22*x-40)/(x-5)))[1]]),
  figure=figure('u1e9q7', fig_fish_tank(), 3.4, 2.4)),
# [p6] E (expected; WB u1-l2 #5), template 2026 #2: three linear factors after taking x out, factors of both signs and a quadratic numerator (first use, e4q9: x(x - 2)(x - 3), linear numerator) -> C;
# options = sign x forgetting the factor x
Q('u1e9q8', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x}+\dfrac{B}{x-1}+\dfrac{C}{x+3}$ ، فإنّ قيمة الثابت $C$ هي:", (r'\frac{3x^{2}-2x+3}{x^{3}+2x^{2}-3x}', (3*x**2-2*x+3)/(x**3+2*x**2-3*x))),
  [O('3', 3), O('-3', -3), O('-9', -9), O('9', 9)],
  r"$x^3+2x^2-3x=x(x-1)(x+3)$ ، و $3x^2-2x+3=A(x-1)(x+3)+Bx(x+3)+Cx(x-1)$" "\n"
  r"عند $x=-3$: $36=C(-3)(-4) \Rightarrow C=3$",
  truth=lambda: cancel((3*x**2-2*x+3)/(x*(x-1))).subs(x, -3)),
# [p8] E (expected; WB u1-l2 #2), template 2026 #2: x(x - 2)^2 type, which decomposition (first use; the second use, q9 of exam 8, asks the constant of the squared term);
# options = sign of the pair A, B x not dividing by x = 2 at the squared term
Q('u1e9q9', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{x+4}{x(x-2)^{2}}', (x+4)/(x*(x-2)**2))),
  [O(r'\frac{1}{x}-\frac{1}{x-2}+\frac{3}{(x-2)^{2}}', 1/x-1/(x-2)+3/(x-2)**2), O(r'-\frac{1}{x}+\frac{1}{x-2}+\frac{3}{(x-2)^{2}}', -1/x+1/(x-2)+3/(x-2)**2),
   O(r'\frac{1}{x}-\frac{1}{x-2}+\frac{6}{(x-2)^{2}}', 1/x-1/(x-2)+6/(x-2)**2), O(r'-\frac{1}{x}+\frac{1}{x-2}+\frac{6}{(x-2)^{2}}', -1/x+1/(x-2)+6/(x-2)**2)],
  r"$x+4=A(x-2)^2+Bx(x-2)+Cx$ ، عند $x=0$: $4=4A \Rightarrow A=1$ ، وعند $x=2$: $6=2C \Rightarrow C=3$" "\n"
  r"معامل $x^2$: $0=A+B \Rightarrow B=-1$",
  truth=(x+4)/(x*(x-2)**2)),
# [p13] E (expected; WB u1-l2 #15), template 2026 #2: improper cubic over a factorable quadratic, one division step (quotient x);
# options = quotient kept/dropped x sign of both fractions (remainder -2x + 8 instead of 2x - 8)
Q('u1e9q10', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{x^{3}-4x^{2}+5x-8}{x^{2}-4x+3}', (x**3-4*x**2+5*x-8)/(x**2-4*x+3))),
  [O(r'x+\frac{3}{x-1}-\frac{1}{x-3}', x+3/(x-1)-1/(x-3)), O(r'\frac{3}{x-1}-\frac{1}{x-3}', 3/(x-1)-1/(x-3)),
   O(r'x-\frac{3}{x-1}+\frac{1}{x-3}', x-3/(x-1)+1/(x-3)), O(r'-\frac{3}{x-1}+\frac{1}{x-3}', -3/(x-1)+1/(x-3))],
  r"$x\,(x^2-4x+3)=x^3-4x^2+3x$ ، والباقي $2x-8$ ، و $x^2-4x+3=(x-1)(x-3)$" "\n"
  r"$2x-8=A(x-3)+B(x-1)$: عند $x=1$: $A=3$ ، وعند $x=3$: $B=-1$",
  truth=(x**3-4*x**2+5*x-8)/(x**2-4*x+3)),
# [p16] E (expected), template 2026 #2: the correct FORM for (x + 2)(x^2 + 3), an irreducible quadratic (exam 8: a difference of squares; m5q4: a repeated factor);
# options = correct, constant over the quadratic, numerators exchanged, a square of the linear factor invented
IndexQ('u1e9q11', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل الصورة الصحيحة لتجزئة المقدار النسبي $«0»$ إلى كسور جزئية، حيث $A$ و $B$ و $C$ ثوابت؟", (r'\frac{2x^{2}+x+1}{(x+2)(x^{2}+3)}', FRAC9_11)),
  [O(r'\frac{A}{x+2}+\frac{Bx+C}{x^{2}+3}', A_/(x+2)+(B_*x+C_)/(x**2+3)), O(r'\frac{A}{x+2}+\frac{B}{x^{2}+3}', A_/(x+2)+B_/(x**2+3)),
   O(r'\frac{Ax+B}{x+2}+\frac{C}{x^{2}+3}', (A_*x+B_)/(x+2)+C_/(x**2+3)), O(r'\frac{A}{x+2}+\frac{B}{(x+2)^{2}}+\frac{C}{x^{2}+3}', A_/(x+2)+B_/(x+2)**2+C_/(x**2+3))],
  r"$(x+2)$ عامل خطي فوقه ثابت، و $x^2+3$ لا يتحلّل فوقه بسط خطي:" "\n"
  r"$\dfrac{A}{x+2}+\dfrac{Bx+C}{x^2+3}$",
  truth=lambda vals: only(vals, lambda v_: _can_form(v_, FRAC9_11))),
# [p18] E (expected; WB u1-l2 #20), template 2026 #2: the decomposition of 2/(x(x + 2)) is given and the terms of the sum have numerator 1 (first wave, e4q12: the numerators match), so the result is halved;
# options = halved or not x last fraction 1/15 vs 1/13 (a term dropped)
Q('u1e9q12', U1[2], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ قيمة المجموع الآتي هي: $$\frac{1}{1\times3}+\frac{1}{3\times5}+\frac{1}{5\times7}+\dots+\frac{1}{13\times15}$$",
    (r'\frac{2}{x(x+2)}', 2/(x*(x+2))), (r'\frac{1}{x}-\frac{1}{x+2}', 1/x-1/(x+2))),
  [O(r'\frac{7}{15}', R(7, 15)), O(r'\frac{14}{15}', R(14, 15)), O(r'\frac{6}{13}', R(6, 13)), O(r'\frac{12}{13}', R(12, 13))],
  r"كل حدّ نصف الكسر المعطى: $\frac{1}{x(x+2)}=\frac12\left(\frac1x-\frac1{x+2}\right)$" "\n"
  r"تُختصر الكسور الوسطى: $\frac12\left(1-\frac1{15}\right)=\frac{7}{15}$",
  truth=lambda: sum(R(1, r_*(r_+2)) for r_ in range(1, 14, 2))),
]


# ================================================================== EXAM 10
E10 = [
# [a4] E (expected; WB u1-l1 #9), template 2026 #1: one root given -> the number of distinct real solutions; second use: the quotient x^2 + 2x + 1 is a perfect square
# (a repeated root, first wave e7q2: negative discriminant); options 0, 1, 2, 3
Q('u1e10q1', U1[1], 'medium',
  F(r"إذا كان $x=3$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ عدد الحلول الحقيقية المختلفة لهذه المعادلة هو:", (r'x^{3}-x^{2}', x**3-x**2), (r'5x+3', 5*x+3)),
  [O('2', 2), O('3', 3), O('1', 1), O('0', 0)],
  r"نكتب المعادلة: $x^3-x^2-5x-3=0$ ، وبالقسمة التركيبية على $(x-3)$: $1,\ -1,\ -5,\ -3 \to 1,\ 2,\ 1,\ 0$" "\n"
  r"$x^2+2x+1=(x+1)^2=0 \Rightarrow x=-1$ (مكرّر)، فالحلول المختلفة: $3,\ -1$ ، وعددها $2$",
  truth=lambda: len(set(real_roots(Poly(x**3-x**2-5*x-3, x))))),
# [a6] E (expected; WB u1-l1 #7), template 2026 #1: complete factorisation, leading coefficient 5, no root given, three different factors (the other use, q2 of exam 8: a repeated factor);
# the first zero is x = -1, not x = 1; options = signs of (x + 1)(x - 2) x sign of (5x + 3)
Q('u1e10q2', U1[1], 'medium',
  F(r"التحليل الكامل لكثير الحدود: $«0»$ هو:", (r'5x^{3}-2x^{2}-13x-6', 5*x**3-2*x**2-13*x-6)),
  [O('(x+1)(x-2)(5x+3)', (x+1)*(x-2)*(5*x+3)), O('(x-1)(x+2)(5x+3)', (x-1)*(x+2)*(5*x+3)),
   O('(x+1)(x-2)(5x-3)', (x+1)*(x-2)*(5*x-3)), O('(x-1)(x+2)(5x-3)', (x-1)*(x+2)*(5*x-3))],
  r"$f(-1)=-5-2+13-6=0$ ، وبالقسمة التركيبية على $(x+1)$: $5,\ -2,\ -13,\ -6 \to 5,\ -7,\ -6,\ 0$" "\n"
  r"$5x^2-7x-6=(5x+3)(x-2)$ ، إذن $f(x)=(x+1)(x-2)(5x+3)$",
  truth=5*x**3-2*x**2-13*x-6),
# [b1] E (expected; WB u1-l1 #2), template 2026 #3: table division of a cubic by (x + 2), a negative zero (the other use, q3 of exam 8: a quartic by (x - 2));
# options = quotient from the zero -2 or 2 x remainder f(-2) = 2 or f(2) = -2
Q('u1e10q3', U1[1], 'easy',
  F(r"عند قسمة $f(x)=«0»$ على $(x+2)$ ، فإنّ ناتج القسمة $q(x)$ والباقي $r$ هما:", (r'x^{3}+3x^{2}-5x-12', x**3+3*x**2-5*x-12)),
  [O(r'q(x)=x^{2}+x-7,\ r=2', Tuple(x**2+x-7, 2), 'pairs'), O(r'q(x)=x^{2}+5x+5,\ r=-2', Tuple(x**2+5*x+5, -2), 'pairs'),
   O(r'q(x)=x^{2}+x-7,\ r=-2', Tuple(x**2+x-7, -2), 'pairs'), O(r'q(x)=x^{2}+5x+5,\ r=2', Tuple(x**2+5*x+5, 2), 'pairs')],
  r"صفر المقسوم عليه $-2$ ، وبالقسمة التركيبية: $1,\ 3,\ -5,\ -12 \to 1,\ 1,\ -7,\ 2$" "\n"
  r"إذن $q(x)=x^2+x-7$ ، و $r=2$",
  truth=lambda: Tuple(*div(x**3+3*x**2-5*x-12, x+2, x))),
# [c1] E (expected), template 2026 #3: the remainder of a quartic on (x - 2) by substitution; options = zero sign slip x the constant term forgotten
Q('u1e10q4', U1[1], 'easy',
  F(r"باقي قسمة الاقتران: $f(x)=«0»$ على $(x-2)$ هو:", (r'x^{4}-x^{3}-4x^{2}+3x+5', x**4-x**3-4*x**2+3*x+5)),
  [O('3', 3), O('7', 7), O('-2', -2), O('2', 2)],
  r"الباقي $f(2)=16-8-16+6+5=3$",
  truth=lambda: div(x**4-x**3-4*x**2+3*x+5, x-2, x)[1]),
# [c3] 2026 #3: EQUAL remainders on (x - 3) and (x + 2) -> p; the unknown is the coefficient of x^2 in a cubic (first wave e4q5, e6q4: quartics with px and the divisors (x - 1, x + 2), (x - 2, x + 1));
# options = sign x magnitude (5p = -15 not divided)
Q('u1e10q5', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x-3)$ مساويًا لباقي قسمته على $(x+2)$ ، فإنّ قيمة الثابت $p$ هي:", (r'x^{3}+px^{2}-4x+6', x**3+p*x**2-4*x+6)),
  [O('-3', -3), O('3', 3), O('-15', -15), O('15', 15)],
  r"$f(3)=27+9p-12+6=21+9p$ ، $f(-2)=-8+4p+8+6=6+4p$" "\n"
  r"$21+9p=6+4p \Rightarrow 5p=-15 \Rightarrow p=-3$",
  truth=lambda: solve(rem(x**3+p*x**2-4*x+6, 3)-rem(x**3+p*x**2-4*x+6, -2), p)[0]),
# [c8] E (expected), template 2026 #3: composition: the remainder of f on (x - 5) is -2 -> the remainder of f(2x - 1) on (x - 3), first use of this form (first wave e5q5: x f(x));
# options from wrong substitutions: sign, the inner value 2(3) - 1 = 5, the inner expression applied to the remainder 2(-2) - 1 = -5
Q('u1e10q6', U1[1], 'medium',
  r"إذا كان باقي قسمة كثير الحدود $f(x)$ على $(x-5)$ هو $-2$ ، فإنّ باقي قسمة $f(2x-1)$ على $(x-3)$ هو:",
  [O('-2', -2), O('2', 2), O('5', 5), O('-5', -5)],
  r"المعطى: $f(5)=-2$ ، وإذا كان $g(x)=f(2x-1)$ فالباقي المطلوب $g(3)=f(2\times3-1)=f(5)=-2$",
  truth=lambda: div(((x-5)*(x**2+1)-2).subs(x, 2*x-1), x-3, x)[1]),
# [d3] E (expected; WB u1-l1 #6), template 2026 #3: a remainder and a factor; here the REMAINDER gives a at once (f(-1) = 6 - a, the terms in b cancel) and the factor (x - 2) gives b
# (first wave e4q6: the factor gave a at once, a + b asked); options = sign of a x sign slip when moving
Q('u1e10q7', U1[1], 'medium',
  F(r"إذا كان باقي قسمة الاقتران: $f(x)=«0»$ على $(x+1)$ يساوي $3$ ، وكان $(x-2)$ أحد عوامل $f(x)$ ، فإنّ قيمة الثابت $b$ هي:", (r'ax^{3}+bx^{2}+bx+6', a*x**3+b*x**2+b*x+6)),
  [O('-5', -5), O('5', 5), O('3', 3), O('-3', -3)],
  r"$f(-1)=-a+b-b+6=6-a=3 \Rightarrow a=3$" "\n"
  r"$f(2)=8a+6b+6=24+6b+6=0 \Rightarrow b=-5$",
  truth=lambda: solve([rem(a*x**3+b*x**2+b*x+6, -1)-3, rem(a*x**3+b*x**2+b*x+6, 2)], [a, b])[b]),
# [p3] E (expected; WB u1-l2 #4), template 2026 #2: quadratic denominator to factor first, leading coefficient 3 (first wave e5q9, e6q9: leading coefficient 2); options = constants swapped x sign
Q('u1e10q8', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{x-9}{3x^{2}-5x-2}', (x-9)/(3*x**2-5*x-2))),
  [O(r'\frac{4}{3x+1}-\frac{1}{x-2}', 4/(3*x+1)-1/(x-2)), O(r'\frac{1}{3x+1}-\frac{4}{x-2}', 1/(3*x+1)-4/(x-2)),
   O(r'\frac{4}{3x+1}+\frac{1}{x-2}', 4/(3*x+1)+1/(x-2)), O(r'\frac{1}{3x+1}+\frac{4}{x-2}', 1/(3*x+1)+4/(x-2))],
  r"$3x^2-5x-2=(3x+1)(x-2)$ ، و $x-9=A(x-2)+B(3x+1)$" "\n"
  r"عند $x=2$: $-7=7B \Rightarrow B=-1$ ، وعند $x=-\frac13$: $-\frac{28}{3}=-\frac73A \Rightarrow A=4$",
  truth=(x-9)/(3*x**2-5*x-2)),
# [p1] 2026 #2: (ax + b)/(x - 4)^2, which is the decomposition (first wave: (x + 2)^2, (x + 4)^2); options as the model
# (correct, A and B swapped, two wrong forms with a linear numerator)
Q('u1e10q9', U1[2], 'easy',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{3x-7}{(x-4)^{2}}', (3*x-7)/(x-4)**2)),
  [O(r'\frac{3}{x-4}+\frac{5}{(x-4)^{2}}', 3/(x-4)+5/(x-4)**2), O(r'\frac{5}{x-4}+\frac{3}{(x-4)^{2}}', 5/(x-4)+3/(x-4)**2),
   O(r'\frac{5}{x-4}+\frac{x+3}{(x-4)^{2}}', 5/(x-4)+(x+3)/(x-4)**2), O(r'\frac{5}{x-4}-\frac{x+3}{(x-4)^{2}}', 5/(x-4)-(x+3)/(x-4)**2)],
  r"$3x-7=A(x-4)+B$ ، ومعامل $x$ يعطي $A=3$ ، وعند $x=4$: $B=5$" "\n"
  r"(أو: $3x-7=3(x-4)+5$)",
  truth=(3*x-7)/(x-4)**2),
# [p10] E (expected; WB u1-l2 #3 and #13), template 2026 #2: linear times an irreducible quadratic with an x term, x^2 + x + 1 (the other uses: x^2 + 4, and (2x + 1)(x^2 + 2) in exam 8);
# options = sign of C in (3x + C) x A divided by 3 or not
Q('u1e10q10', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{2x^{2}+7x+3}{(x+2)(x^{2}+x+1)}', (2*x**2+7*x+3)/((x+2)*(x**2+x+1)))),
  [O(r'-\frac{1}{x+2}+\frac{3x+2}{x^{2}+x+1}', -1/(x+2)+(3*x+2)/(x**2+x+1)), O(r'-\frac{1}{x+2}+\frac{3x-2}{x^{2}+x+1}', -1/(x+2)+(3*x-2)/(x**2+x+1)),
   O(r'-\frac{3}{x+2}+\frac{3x+2}{x^{2}+x+1}', -3/(x+2)+(3*x+2)/(x**2+x+1)), O(r'-\frac{3}{x+2}+\frac{3x-2}{x^{2}+x+1}', -3/(x+2)+(3*x-2)/(x**2+x+1))],
  r"$2x^2+7x+3=A(x^2+x+1)+(Bx+C)(x+2)$ ، عند $x=-2$: $-3=3A \Rightarrow A=-1$" "\n"
  r"معامل $x^2$: $2=A+B \Rightarrow B=3$ ، والحدّ الثابت: $3=A+2C \Rightarrow C=2$",
  truth=(2*x**2+7*x+3)/((x+2)*(x**2+x+1))),
# [p13] E (expected; WB u1-l2 #15), template 2026 #2: improper cubic over a difference of squares, one division step with the quotient 2x (the other use, q10 of exam 9: quotient x over x^2 - 4x + 3);
# options = quotient kept/dropped x sign of both fractions (remainder -4x + 4 instead of 4x - 4)
Q('u1e10q11', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{2x^{3}-4x-4}{x^{2}-4}', (2*x**3-4*x-4)/(x**2-4))),
  [O(r'2x+\frac{1}{x-2}+\frac{3}{x+2}', 2*x+1/(x-2)+3/(x+2)), O(r'\frac{1}{x-2}+\frac{3}{x+2}', 1/(x-2)+3/(x+2)),
   O(r'2x-\frac{1}{x-2}-\frac{3}{x+2}', 2*x-1/(x-2)-3/(x+2)), O(r'-\frac{1}{x-2}-\frac{3}{x+2}', -1/(x-2)-3/(x+2))],
  r"$2x\,(x^2-4)=2x^3-8x$ ، والباقي $4x-4$ ، و $x^2-4=(x-2)(x+2)$" "\n"
  r"$4x-4=A(x+2)+B(x-2)$: عند $x=2$: $A=1$ ، وعند $x=-2$: $B=3$",
  truth=(2*x**3-4*x-4)/(x**2-4)),
# [p15] E (expected), template 2026 #2: unknowns in the numerator, a subtracted fraction on the right, a + b asked (the other use, e6q11: all plus, b asked);
# options = each numerator multiplied by its own denominator x the minus not distributed
Q('u1e10q12', U1[2], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، حيث $a,\ b$ ثابتان، فإنّ قيمة $a+b$ هي:", (r'\frac{ax+b}{(x-2)(x+3)}', (a*x+b)/((x-2)*(x+3))), (r'\frac{3}{x-2}-\frac{1}{x+3}', 3/(x-2)-1/(x+3))),
  [O('13', 13), O('9', 9), O('-7', -7), O('-1', -1)],
  r"بتوحيد المقامين: $3(x+3)-(x-2)=3x+9-x+2=2x+11$" "\n"
  r"إذن $a=2$ و $b=11$ ، و $a+b=13$",
  truth=lambda: (lambda s_: s_[a]+s_[b])(solve(Poly(a*x+b-3*(x+3)+(x-2), x).all_coeffs(), [a, b]))),
]

EXAMS_8_10 = [('الاختبار الثامن', E8), ('الاختبار التاسع', E9), ('الاختبار العاشر', E10)]
