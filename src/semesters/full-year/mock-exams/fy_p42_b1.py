"""Full-year mock paper 42, items 26-37 (unit 5); imported by mock_fy.py. Papers 41 and 42 ask only ideas that no item of the site asked
before them. The comment above each item starts with its [code]: GAP book = the 2008 student book (S2, with the page), GAP ministry = a past
ministry paper (2017-2026, essays included; m + number = a scanned 2017-2020 paper). Numbers and functions are never those of the source."""
import numpy as np
from s2_helpers import *
from u5_helpers import ode_gen_ok
from fy_helpers import *

F42Q29 = (1 - sin(x))**2                              # f42q29: touches the x-axis at pi/2
c42_ = Symbol('c', positive=True)                     # f42q36
I42_ = symbols('I_')                                  # f42q30: the unknown integral
G42_28 = R(94, 45)*(x - 2) + (x - 2)**2/15            # f42q28: h - f; areas 4 on [0, 2] and 10 on [2, 5]
M42_28 = 4 + R(1, 4)*((x - R(5, 2))**2 - R(25, 12))   # f42q28: (f + h)/2, its integral over [0, 5] is 20


def tan_area42(f_, a_):
    """area between the curve of f, its tangent at x = a_ and the y-axis (f42q35)"""
    ln_ = f_.subs(x, a_) + diff(f_, x).subs(x, a_)*(x - a_)
    return Abs(ig(ln_ - f_, (x, 0, a_)))


def cross_fig42(fig, ax):
    f_, h_ = M42_28 - G42_28/2, M42_28 + G42_28/2
    bare_area([(f_, '#1f5fbf'), (h_, '#d04a1a')], [(f_, h_, 0, 2), (h_, f_, 2, 5)], (-0.6, 6.2), (-0.9, 9.4),
              labels=[(0.45, 6.6, '$f(x)$', '#1f5fbf'), (3.55, 7.6, '$h(x)$', '#d04a1a')])(fig, ax)
    ax.plot([5, 5], [0, 8.9], color='#444444', lw=1.2, ls='--'); ax.text(5, -0.65, '$5$', ha='center', fontsize=11)
    ax.text(0.68, 3.85, '$4$', ha='center', fontsize=12); ax.text(3.95, 3.9, '$10$', ha='center', fontsize=12)


assert ig(G42_28, (x, 0, 2)) == -4 and ig(G42_28, (x, 2, 5)) == 10 and ig(2*M42_28, (x, 0, 5)) == 40


def square_fig42(fig, ax):
    bare_area([(F42Q29, '#1f5fbf')], [(F42Q29, Integer(0), 0, P/2)], (-0.7, 3.4), (-0.35, 1.9), labels=[(2.5, 0.75, '$f(x)$', '#1f5fbf')])(fig, ax)
    ax.plot(float(P/2), 0, 'o', color='#1f5fbf', ms=4); ax.text(float(P/2), -0.2, '$A$', ha='center', fontsize=12); ax.text(0.27, 0.16, '$R$', fontsize=12)


def tangent_fig42(fig, ax):
    bare_area([(x/4 + 1, '#d04a1a')], [(x/4 + 1, sqrt(x), 0, 4)], (-1.4, 6.4), (-0.4, 3.1),
              labels=[(5.1, 1.75, '$f(x)$', '#1f5fbf'), (3.4, 2.22, '$(4,\\,2)$', '#222222')])(fig, ax)
    ys = np.linspace(0, 2.52, 200)
    ax.plot(ys**2, ys, color='#1f5fbf', lw=1.8); ax.plot(4, 2, 'o', color='#222222', ms=4.5, zorder=5)


B42_1 = [
# ---------------- unit 5
# [gap o1] GAP ministry: two integrals over one denominator with OPPOSITE limits: reverse one, join them, and the denominator cancels; 2021 #8.
# Site before: each integral alone. Options = the reversal forgotten in the sign x x^2 cancelled to x
Q('f42q26', U5[1], 'medium',
  F(r"إذا كان: $L=\displaystyle\int_{0}^{2}«0»\,dx\ ,\ K=\int_{2}^{0}«1»\,dx$ ، فإنّ قيمة $L-K$ هي:", (r'\frac{x^{3}}{x+1}', x**3/(x+1)), (r'\frac{x^{2}}{x+1}', x**2/(x+1))),
  [O(r'\frac{8}{3}', R(8, 3)), O(r'-\frac{8}{3}', -R(8, 3)), O('2', 2), O('-2', -2)],
  r"$-K=\displaystyle\int_0^2\frac{x^2}{x+1}\,dx$ ، إذن $L-K=\displaystyle\int_0^2\frac{x^3+x^2}{x+1}\,dx$" "\n"
  r"$\displaystyle\int_0^2\frac{x^2(x+1)}{x+1}\,dx=\int_0^2x^2\,dx=\frac83$",
  truth=lambda: simplify(ig(x**3/(x+1), (x, 0, 2)) - ig(x**2/(x+1), (x, 2, 0))), tag='خصائص التكامل المحدود: تكاملان بحدود معكوسة'),
# [gap m5989-35] GAP ministry: |x - a| + |x + a| on an interval between -a and a is a constant (a 2017-2020 paper). Site before: one absolute value.
# Options = each absolute value opened with the wrong sign, the length of the interval forgotten
Q('f42q27', U5[1], 'medium',
  r"قيمة: $\displaystyle\int_{-1}^{3}\big(|x-5|+|x+5|\big)\,dx$ هي:",
  [O('40', 40), O('8', 8), O('-8', -8), O('10', 10)],
  r"في الفترة $[-1,\,3]$: $x-5<0$ و $x+5>0$ ، إذن $|x-5|+|x+5|=(5-x)+(x+5)=10$" "\n"
  r"$\displaystyle\int_{-1}^{3}10\,dx=10\times4=40$",
  truth=lambda: ig(Abs(x-5)+Abs(x+5), (x, -1, 3)), tag='التكامل المحدود لمجموع قيمتين مطلقتين'),
# [gap o8] GAP ministry: two curves that CROSS in the figure, the areas between them and the integral of the sum given: the areas give the integral of
# the difference, then a system; 2022 #9, m4245 / m4244 Q2c2, m4616 Q2c1. Site before: no item with f + h. Options = the other function, the areas added
Q('f42q28', U5[1], 'hard',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $h(x)$ ومساحتي المنطقتين المحصورتين بينهما في الفترة $[0,\,5]$ بالوحدات المربّعة. إذا كان: $\displaystyle\int_{0}^{5}\big(f(x)+h(x)\big)\,dx=40$ ، فإنّ قيمة $\displaystyle\int_{0}^{5}f(x)\,dx$ هي:",
  [O('17', 17), O('23', 23), O('27', 27), O('13', 13)],
  r"$\displaystyle\int_0^5\big(f(x)-h(x)\big)dx=4-10=-6$ لأنّ منحنى $f$ هو الأعلى في المنطقة الأولى، ومنحنى $h$ هو الأعلى في الثانية" "\n"
  r"بجمع المعادلتين: $2\displaystyle\int_0^5f(x)\,dx=40-6=34 \Rightarrow \int_0^5f(x)\,dx=17$",
  truth=lambda: ig(M42_28 - G42_28/2, (x, 0, 5)), figure=figure('f42q28', cross_fig42, 4.0, 3.3), tag='التكامل المحدود من مساحات بين منحنيين'),
# [gap u5-l1-a] GAP book: the area under a squared trigonometric curve up to its OWN zero: solve for the zero, expand, power-reduce; S2 p. 104 unit
# test 45-46. Site before: squares that collapse to 1. Options = the half of the power reduction x -sin x for -2 sin x
Q('f42q29', U5[1], 'hard',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران: $f(x)=«0»$ ، والنقطة $A$ أوّل نقطة يمسّ عندها المنحنى المحور $x$ في الجزء الموجب منه. مساحة المنطقة المُظلَّلة $R$ بالوحدات المربّعة هي:", (r'(1-\sin x)^{2}', F42Q29)),
  [O(r'\frac{3\pi}{4}-2', 3*P/4-2), O(r'\pi-2', P-2), O(r'\frac{3\pi}{4}-1', 3*P/4-1), O(r'\pi-1', P-1)],
  r"عند $A$: $\sin x=1 \Rightarrow x=\frac{\pi}{2}$ ؛ و $(1-\sin x)^2=1-2\sin x+\frac{1-\cos2x}{2}=\frac32-2\sin x-\frac12\cos2x$" "\n"
  r"$\displaystyle\Big[\frac32x+2\cos x-\frac14\sin2x\Big]_0^{\frac{\pi}{2}}=\frac{3\pi}{4}-2$",
  truth=lambda: ig(expand(F42Q29), (x, 0, P/2)), figure=figure('f42q29', square_fig42, 3.8, 3.0), tag='مساحة تحت مربع اقتران مثلثي'),
# [gap m3609-3b1] GAP ministry: the SAME unknown integral on both sides, once with reversed limits: an equation in one unknown (a 2017-2020 paper).
# Site before: the integral given. Options = the reversal ignored x sign of the 21 moved to the other side
Q('f42q30', U5[1], 'medium',
  r"إذا كان: $\displaystyle\int_{2}^{5}\big(3f(x)-2x\big)\,dx=7+\int_{5}^{2}f(x)\,dx$ ، فإنّ قيمة $\displaystyle\int_{2}^{5}f(x)\,dx$ هي:",
  [O('7', 7), O('14', 14), O(r'-\frac{7}{2}', -R(7, 2)), O('-7', -7)],
  r"نفرض $I=\displaystyle\int_2^5f(x)\,dx$ ، فيكون $\displaystyle\int_5^2f(x)\,dx=-I$ ، و $\displaystyle\int_2^52x\,dx=25-4=21$" "\n"
  r"$3I-21=7-I \Rightarrow 4I=28 \Rightarrow I=7$",
  truth=lambda: solve(3*I42_ - ig(2*x, (x, 2, 5)) - 7 + I42_, I42_)[0], tag='خصائص التكامل المحدود: معادلة في تكامل مجهول'),
# [gap u5-l2-d] GAP book: substitution inside a definite integral of an UNKNOWN f: new limits, the factor of du, then the given integral; S2 p. 40 box, p. 44
# ex 43; also 2022 #14, m5989 #39, m3665 Q2a2. Site before: values of f used, never an integral of f. Options = factor 4 multiplied, 2 only, ignored
Q('f42q31', U5[2], 'medium',
  r"إذا كان: $\displaystyle\int_{1}^{9}f(x)\,dx=10$ ، حيث $f$ اقتران متصل، فإنّ قيمة $\displaystyle\int_{0}^{2}x\,f\left(2x^{2}+1\right)dx$ هي:",
  [O(r'\frac{5}{2}', R(5, 2)), O('40', 40), O('5', 5), O('10', 10)],
  r"$u=2x^2+1$ ، $du=4x\,dx$ ، والحدود: $x=0 \Rightarrow u=1$ ، $x=2 \Rightarrow u=9$" "\n"
  r"$\displaystyle\int_0^2x\,f(2x^2+1)\,dx=\frac14\int_1^9f(u)\,du=\frac{10}{4}=\frac52$",
  truth=lambda: ig(x*R(10, 8)*(2*x**2+1)**0, (x, 0, 2)), tag='تكامل بالتعويض لاقتران مجهول'),
# [gap ES-5.2-a] GAP ministry: a sum times cot^3 x: two integrals of different kinds whose logarithms cancel; essay 2024s Q2a1. Site before: each half alone
# (n5q9, f37q32). Options = sign of each term
Q('f42q32', U5[2], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\left(1+\sin^{2}x\right)\cot^{3}x', (1+sin(x)**2)*cot(x)**3)),
  [A(r'-\frac{1}{2}\cot^{2}x-\frac{1}{2}\sin^{2}x+C', -cot(x)**2/2-sin(x)**2/2), A(r'-\frac{1}{2}\cot^{2}x+\frac{1}{2}\sin^{2}x+C', -cot(x)**2/2+sin(x)**2/2),
   A(r'\frac{1}{2}\cot^{2}x-\frac{1}{2}\sin^{2}x+C', cot(x)**2/2-sin(x)**2/2), A(r'\frac{1}{2}\cot^{2}x+\frac{1}{2}\sin^{2}x+C', cot(x)**2/2+sin(x)**2/2)],
  r"$\displaystyle\int\cot^3x\,dx=\int\cot x(\csc^2x-1)\,dx=-\frac12\cot^2x-\ln|\sin x|+C_1$" "\n"
  r"$\displaystyle\int\sin^2x\cot^3x\,dx=\int\frac{(1-\sin^2x)\cos x}{\sin x}\,dx=\ln|\sin x|-\frac12\sin^2x+C_2$ ، وبالجمع يختصر اللوغاريتمان",
  truth=(1+sin(x)**2)*cot(x)**3, tag='تكامل ضرب مقدار في قوة فردية للظل أو مقلوبه'),
# [gap ES-5.3-b] GAP ministry: denominator x^4 + k x^2 = x^2 (x^2 + k): a repeated linear factor AND an irreducible quadratic, integrated to the end; essay
# 2023 supplementary Q2a2; S2 p. 56 ex 17. Site before: only the form of the decomposition (f40q3). Options = sign of the integral of x^-2 x the half of x/(x^2 + 4)
Q('f42q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2x^{2}+4x+8}{x^{4}+4x^{2}}', (2*x**2+4*x+8)/(x**4+4*x**2))),
  [A(r'\ln|x|-\frac{2}{x}-\frac{1}{2}\ln\left(x^{2}+4\right)+C', log(x)-2/x-log(x**2+4)/2), A(r'\ln|x|+\frac{2}{x}-\frac{1}{2}\ln\left(x^{2}+4\right)+C', log(x)+2/x-log(x**2+4)/2),
   A(r'\ln|x|-\frac{2}{x}-\ln\left(x^{2}+4\right)+C', log(x)-2/x-log(x**2+4)), A(r'\ln|x|+\frac{2}{x}-\ln\left(x^{2}+4\right)+C', log(x)+2/x-log(x**2+4))],
  r"$\dfrac{2x^2+4x+8}{x^2(x^2+4)}=\dfrac Ax+\dfrac B{x^2}+\dfrac{Cx+D}{x^2+4}$ ، ومنه $A=1\ ,\ B=2\ ,\ C=-1\ ,\ D=0$" "\n"
  r"$\displaystyle\int\left(\frac1x+\frac2{x^2}-\frac{x}{x^2+4}\right)dx=\ln|x|-\frac2x-\frac12\ln(x^2+4)+C$",
  truth=(2*x**2+4*x+8)/(x**4+4*x**2), tag='كسور جزئية: عامل مكرر وعامل تربيعي معًا'),
# [gap ES-5.4-b] GAP ministry: substitution first, which leaves (u - 1) ln u, then parts; essay 2025s Q2a2, m3665 Q1b2. Site before: ln u alone (f32q34).
# Options = the 2 of sin 2x lost x sin x written u
Q('f42q34', U5[4], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{2}}«0»\,dx$ هي:", (r'\sin 2x\ln(1+\sin x)', sin(2*x)*log(1+sin(x)))),
  [O(r'\frac{1}{2}', R(1, 2)), O(r'\frac{1}{4}', R(1, 4)), O(r'4\ln 2-\frac{3}{2}', 4*log(2)-R(3, 2)), O(r'2\ln 2-\frac{3}{4}', 2*log(2)-R(3, 4))],
  r"$u=1+\sin x$ ، $\sin2x\,dx=2\sin x\cos x\,dx=2(u-1)\,du$: $\displaystyle\int_1^22(u-1)\ln u\,du$" "\n"
  r"بالأجزاء: $\displaystyle\Big[(u^2-2u)\ln u\Big]_1^2-\int_1^2(u-2)\,du=0-\Big[\frac{u^2}{2}-2u\Big]_1^2=\frac12$",
  truth=lambda: (lambda u_: ig(expand(2*(u_-1)*log(u_)), (u_, 1, 2)))(Symbol('u_', positive=True)), tag='تكامل بالأجزاء بعد التعويض'),
# [gap 5.5-tan] GAP book: the equation of the TANGENT is found first, then the area between it, the curve and an axis; S2 p. 87 ex 27-28. Site before: a chord
# (f34q35). Options = slope 1/2 (the 2 of 2 sqrt(x) lost), the x-axis for the y-axis, the area under the tangent only
Q('f42q35', U5[5], 'hard',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران: $f(x)=«0»$ والمماس له عند النقطة $(4,\,2)$. مساحة المنطقة المُظلَّلة المحصورة بين المنحنى والمماس والمحور $y$ بالوحدات المربّعة هي:", (r'\sqrt{x}', sqrt(x))),
  [O(r'\frac{2}{3}', R(2, 3)), O(r'\frac{4}{3}', R(4, 3)), O(r'\frac{8}{3}', R(8, 3)), O('6', 6)],
  r"$f'(x)=\frac{1}{2\sqrt x} \Rightarrow f'(4)=\frac14$ ، والمماس $y-2=\frac14(x-4) \Rightarrow y=\frac x4+1$" "\n"
  r"$\displaystyle A=\int_0^4\left(\frac x4+1-\sqrt x\right)dx=\Big[\frac{x^2}{8}+x-\frac23x^{\frac32}\Big]_0^4=2+4-\frac{16}{3}=\frac23$",
  truth=lambda: tan_area42(sqrt(x), 4),
  figure=figure('f42q35', tangent_fig42, 4.0, 2.9), tag='مساحة بين منحنى ومماسه'),
# [gap m5989-49] GAP ministry: a horizontal line y = c with c UNKNOWN: it gives the limits -sqrt(c) and sqrt(c), and the area is given (a 2017-2020 paper).
# Site before: the unknown in y = kx or in the curve (f14q35, f30q35), y = 1 or y = 2 fixed. Options = half the region x stopped at c^(3/2)
Q('f42q36', U5[5], 'medium',
  r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=x^{2}$ والمستقيم $y=c$ ، حيث $c>0$ ، تساوي $36$ وحدة مربّعة، فإنّ قيمة الثابت $c$ هي:",
  [O('9', 9), O('27', 27), O(r'9\sqrt[3]{4}', 9*4**R(1, 3)), O('54', 54)],
  r"$x^2=c \Rightarrow x=\pm\sqrt c$ ، و $A=\displaystyle\int_{-\sqrt c}^{\sqrt c}(c-x^2)\,dx=2\left(c\sqrt c-\frac{c\sqrt c}{3}\right)=\frac43c\sqrt c$" "\n"
  r"$\frac43c\sqrt c=36 \Rightarrow c\sqrt c=27 \Rightarrow c=9$",
  truth=lambda: solve(ig(c42_-x**2, (x, -sqrt(c42_), sqrt(c42_)))-36, c42_)[0], tag='المساحة: إيجاد ثابت'),
# [gap ES-5.6-a] GAP ministry: the right side is a DIFFERENCE of two fractions in y: a common denominator makes x and y factor out, and the y side needs a
# division; essay 2025 supplementary Q3b. Site before: no equation to be put over a common denominator. Options = (-2)(-1) = -2, sign of 3y, no division by y
IndexQ('f42q37', U5[6], 'hard',
  r"الحلّ العامّ للمعادلة التفاضلية: $\dfrac{dy}{dx}=\dfrac{2x}{y-2}-\dfrac{x}{y-1}$ هو:",
  [O(r'\frac{y^{2}}{2}-3y+2\ln|y|=\frac{x^{2}}{2}+C', y**2/2-3*y+2*log(y)-x**2/2-Cc, 'rel'), O(r'\frac{y^{2}}{2}-3y-2\ln|y|=\frac{x^{2}}{2}+C', y**2/2-3*y-2*log(y)-x**2/2-Cc, 'rel'),
   O(r'\frac{y^{2}}{2}+3y+2\ln|y|=\frac{x^{2}}{2}+C', y**2/2+3*y+2*log(y)-x**2/2-Cc, 'rel'), O(r'\frac{y^{3}}{3}-\frac{3y^{2}}{2}+2y=\frac{x^{2}}{2}+C', y**3/3-3*y**2/2+2*y-x**2/2-Cc, 'rel')],
  r"$\dfrac{dy}{dx}=\dfrac{2x(y-1)-x(y-2)}{(y-2)(y-1)}=\dfrac{xy}{y^2-3y+2} \Rightarrow \dfrac{y^2-3y+2}{y}\,dy=x\,dx$" "\n"
  r"$\displaystyle\int\left(y-3+\frac2y\right)dy=\int x\,dx \Rightarrow \frac{y^2}{2}-3y+2\ln|y|=\frac{x^2}{2}+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, 2*x/(y-2)-x/(y-1))), tag='المعادلات التفاضلية: توحيد مقامين ثم الفصل'),
]
