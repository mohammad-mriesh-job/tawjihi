"""Full-year mock paper 33, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its [code]
and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; [n<k>-<item>] = an idea first written for paper k; BOOK gap = an idea of the 2008
student book that papers 1-30 do not ask (BOOK_GAPS.md), written with a ministry template."""
from s2_helpers import *
from fy_helpers import *
from qb import axes_style
import numpy as np

K33Q36 = Symbol('k', positive=True)   # item 36: the unknown right end x = k of the region (the length of the solid)


def m33_zero(f_, lo, hi):
    """item 26: the zeros of the velocity strictly inside (lo, hi)"""
    return sorted(s_ for s_ in solve(f_, t) if s_.is_real and lo < s_ < hi)


B33_1 = [
# ---------------- unit 5
# [m1] 2026 #30: total distance for v = 4 sin t on [0, 2pi] (16; the displacement 0 is the trap); earlier uses: f2q29
# (4 sin 2t on [0, 3pi/4]), f9q29 (4 cos(t/3) on [0, 3pi]), f18q29 (pi sin(pi t) on [0, 2]), f29q28 (3t^2 - 12t + 9 on [0, 2]);
# the unit banks and the semester-2 mocks use sin or cos of t, 2t, 3t, 4t, 5t, t/2, t/3, t/4, t/6, 2t/3 and pi t; here a
# NON-UNIT FRACTION inside the sine, 6 sin(3t/2) on the natural interval [0, pi]: v = 0 at t = 2pi/3 inside (the next zero
# 4pi/3 is outside), stretches of 8 m and 4 m (unequal, displacement 4); options = list of nameable slips: the distance 12,
# the displacement 4 (v integrated without splitting), the first stretch only 8 (counted up to the stop), the chain factor
# 3/2 not divided (-6 cos(3t/2): 12 + 6 = 18)
Q('f33q26', U5[1], 'medium',
  F(r"إذا تحرّك جُسيم في مسار مستقيم، وكانت سرعته تُعطى بالاقتران: $v(t)=«0»$ ، حيث $v$ سرعته بالمتر لكل ثانية، و $t$ الزمن بالثواني، فإنّ المسافة الكلية بالأمتار التي قطعها الجُسيم في الفترة $[0,\,\pi]$ هي:", (r'6\sin\frac{3t}{2}', 6*sin(3*t/2))),
  [O('12', 12), O('4', 4), O('8', 8), O('18', 18)],
  r"$v=0$ عندما $\dfrac{3t}{2}=\pi$ ، أي $t=\dfrac{2\pi}{3}$ داخل الفترة، و $\displaystyle\int6\sin\frac{3t}{2}\,dt=-4\cos\frac{3t}{2}$" "\n"
  r"$\Big[-4\cos\frac{3t}{2}\Big]_0^{\frac{2\pi}{3}}=4+4=8$ ، $\Big[-4\cos\frac{3t}{2}\Big]_{\frac{2\pi}{3}}^{\pi}=0-4=-4$ ، والمسافة $8+|-4|=12\ \text{m}$",
  truth=lambda: (lambda z_: sum(Abs(ig(6*sin(3*t/2), (t, p_, q_))) for p_, q_ in zip(z_, z_[1:])))([0] + m33_zero(6*sin(3*t/2), 0, pi) + [pi]),
  tag='الحركة: المسافة الكلية من السرعة'),
# [bg5.1-4] BOOK gap (not in papers 1-30): a quantity from a rate whose antiderivative is a LOGARITHM, kt/(t^2 + c), and its
# initial value, so the constant carries a logarithm (C = N(0) - 300 ln 9, not N(0)); book S2 p. 17-18 Ex 6
# (N' = -2000t/(1 + t^2), N(0) = 5000) and the check on p. 18 (R' = 21/(0.07t + 5)); template 2024s #6 / 2025 #8 (a quantity
# from its rate of change and its initial value, in context; the papers' rates are exponential, f19q28, or a root; f30q29
# asks the net change of an exponential rate; f10q29 has the logarithmic antiderivative only as a displacement): here the
# copies sold of a new book, N'(t) = 600t/(t^2 + 9) copies a week, 2000 copies sold at its launch -> N(3) = 2000 + 300 ln 2;
# options = 2x2 grid: the 1/2 of du = 2t dt kept (300) or lost (600) x the constant fitted with ln 9 (ln 2) or taken as 2000
# (ln 18)
Q('f33q27', U5[1], 'medium',
  F(r"يتغيّر عدد النسخ المبيعة $N(t)$ من كتاب جديد بمعدّل $N'(t)=«0»$ نسخة لكل أسبوع، حيث $t$ الزمن بالأسابيع منذ طرحه في الأسواق. إذا بيعت $2000$ نسخة منه عند طرحه في الأسواق ($t=0$)، فإنّ عدد النسخ المبيعة منه بعد $3$ أسابيع هو:", (r'\frac{600t}{t^{2}+9}', 600*t/(t**2 + 9))),
  [O(r'2000+300\ln 2', 2000 + 300*log(2)), O(r'2000+300\ln 18', 2000 + 300*log(18)),
   O(r'2000+600\ln 2', 2000 + 600*log(2)), O(r'2000+600\ln 18', 2000 + 600*log(18))],
  r"$u=t^2+9 \Rightarrow du=2t\,dt$: $N(t)=\displaystyle\int\frac{600t}{t^2+9}\,dt=300\ln\left(t^2+9\right)+C$" "\n"
  r"$N(0)=300\ln9+C=2000 \Rightarrow C=2000-300\ln9$ ، إذن $N(3)=300\ln18+2000-300\ln9=2000+300\ln2$",
  truth=(lambda F_: F_.subs(t, 3) - F_.subs(t, 0) + 2000)(ig(600*t/(t**2 + 9), t)),
  tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [b5] 2023s #4: definite integral of a piecewise function across its break (a power of a linear piece and a polynomial
# piece); earlier uses: f2q28 (6x^2 - 2x with (7 - 3x)^2), f16q27 ((1 - 2x)^3 with 6x - 3x^2), f26q28 ((2 - x)^3 with 1/x),
# all with whole powers (2, 3, -1) of the linear piece; here a ROOT, the power 1/2: 3x^2 - 2x for x < 0 and sqrt(3x + 1) for
# x >= 0 on [-1, 5] (3x + 1 runs from 1 to 16, both perfect squares); options = list as the earlier uses: the right total
# 16, the first piece only (2), the second piece only (14), the chain factor 3 of the root piece not divided
# ((2/3)(64 - 1) = 42: 2 + 42 = 44)
Q('f33q28', U5[1], 'medium',
  r"إذا كان: $f(x)=\begin{cases}3x^{2}-2x, & x<0\\ \sqrt{3x+1}, & x\ge0\end{cases}$ ، فإنّ قيمة $\displaystyle\int_{-1}^{5}f(x)\,dx$ تساوي:",
  [O('16', 16), O('2', 2), O('14', 14), O('44', 44)],
  r"$\displaystyle\int_{-1}^{0}\left(3x^2-2x\right)dx=\Big[x^3-x^2\Big]_{-1}^{0}=0-(-1-1)=2$" "\n"
  r"$\displaystyle\int_0^5\sqrt{3x+1}\,dx=\left[\frac{2}{9}(3x+1)^{\frac32}\right]_0^5=\frac29(64-1)=14$ ، والمجموع $2+14=16$",
  truth=ig(3*x**2 - 2*x, (x, -1, 0)) + ig(sqrt(3*x + 1), (x, 0, 5)), tag='التكامل المحدود: اقتران متعدد القاعدة'),
# [i3] 2024 #2: the integral of cot^2 3x + 2 through 1 + cot^2 = csc^2; earlier uses: f6q27 (cot^2 5x + 4), f19q27
# (tan^2 4x - 3), f28q26 (2cot^2 4x + 5), published cot^2 x + 3, tan^2 2x + 3: all INDEFINITE with an integer inside; here
# another question on the object, a DEFINITE value, with a fraction inside: the integral of tan^2(x/2) + 3 = sec^2(x/2) + 2
# from 0 to pi/2 = 2 + pi (tan(pi/4) = 1); options = the 2x2 grid of f19q27: the -1 of the identity used (2x -> pi) or dropped
# (3x -> 3pi/2) x the chain factor 1/2 divided (2 tan(x/2) -> 2) or multiplied (1/2 tan(x/2) -> 1/2)
Q('f33q29', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{2}}\left(«0»\right)dx$ هي:", (r'\tan^{2}\frac{x}{2}+3', tan(x/2)**2 + 3)),
  [O(r'2+\pi', 2 + pi), O(r'2+\frac{3\pi}{2}', 2 + 3*pi/2), O(r'\frac{1}{2}+\pi', R(1, 2) + pi), O(r'\frac{1}{2}+\frac{3\pi}{2}', R(1, 2) + 3*pi/2)],
  r"$\tan^2\dfrac x2=\sec^2\dfrac x2-1$ ، إذن $\tan^2\dfrac x2+3=\sec^2\dfrac x2+2$" "\n"
  r"$\displaystyle\int_0^{\frac\pi2}\left(\sec^2\frac x2+2\right)dx=\left[2\tan\frac x2+2x\right]_0^{\frac\pi2}=2\tan\frac\pi4+\pi-0=2+\pi$",
  truth=ig(tan(x/2)**2 + 3, (x, 0, pi/2)), tag='تكامل باستعمال متطابقات فيثاغورس'),
# [t2] 2023 #2: the integral of 1/sin^2(3x) + pi; earlier uses: f6q26 (1/cos^2(x/2) - pi), f14q26 (1/cos^2 5x + pi), f21q27
# (1/cos^2(3x/2) + e^2); published also 1/sin^2 2x + e, 1/cos^2 4x - e, 1/sin^2(x/4) + pi: always the trig part ADDED; here it is
# SUBTRACTED from the constant, pi - 1/sin^2 4x, so the minus of the integral of csc^2 turns into a plus: pi x + (1/4) cot 4x;
# options = 2x2 grid: the sign of the cot term (the two minuses combined or one of them lost) x the constant integrated to
# pi x or left as pi (the trap of the model)
Q('f33q30', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\pi-\frac{1}{\sin^{2}4x}', pi - 1/sin(4*x)**2)),
  [A(r'\pi x+\frac{1}{4}\cot 4x+C', pi*x + cot(4*x)/4), A(r'\pi+\frac{1}{4}\cot 4x+C', pi + cot(4*x)/4),
   A(r'\pi x-\frac{1}{4}\cot 4x+C', pi*x - cot(4*x)/4), A(r'\pi-\frac{1}{4}\cot 4x+C', pi - cot(4*x)/4)],
  r"$\dfrac{1}{\sin^2 4x}=\csc^2 4x$ ، و $\displaystyle\int\csc^2 4x\,dx=-\frac14\cot4x$ ، إذن $\displaystyle\int\left(-\csc^2 4x\right)dx=\frac14\cot4x$ ، و $\displaystyle\int\pi\,dx=\pi x$" "\n"
  r"الناتج: $\pi x+\dfrac14\cot4x+C$",
  truth=pi - 1/sin(4*x)**2, tag='تكامل الاقترانات المثلثية'),
# [bg5.2-15] BOOK gap (not in papers 1-30): a nested logarithm, 1/(x ln x ln(ln x)) -> ln|ln(ln x)| (1/(x ln x) is the
# derivative of ln(ln x)); book S2 p. 44 ex 45 (تحدٍّ); template 2023 #7 ((ln x)^n / x by u = ln x; the papers ask only
# 1/(x ln x) -> ln|ln x|, f13q32 shifted and f26q32 definite): u = ln(ln x), du = dx/(x ln x); options = list of nameable
# slips: the right ln|ln(ln x)|, the fake logarithm of the whole denominator (the 2024 #9 trap), u put in the numerator
# (the integral of u du: (1/2)(ln(ln x))^2), one level too few (the familiar ln|ln x| of 1/(x ln x))
Q('f33q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{1}{x\ln x\,\ln(\ln x)}', 1/(x*log(x)*log(log(x))))),
  [A(r'\ln\left|\ln(\ln x)\right|+C', log(log(log(x)))), A(r'\ln\left|x\ln x\,\ln(\ln x)\right|+C', log(x*log(x)*log(log(x)))),
   A(r'\frac{1}{2}\left(\ln(\ln x)\right)^{2}+C', log(log(x))**2/2), A(r'\ln\left|\ln x\right|+C', log(log(x)))],
  r"$u=\ln(\ln x) \Rightarrow du=\dfrac{1}{\ln x}\cdot\dfrac1x\,dx=\dfrac{dx}{x\ln x}$" "\n"
  r"$\displaystyle\int\frac{1}{\ln(\ln x)}\cdot\frac{dx}{x\ln x}=\int\frac{du}{u}=\ln|u|+C=\ln\left|\ln(\ln x)\right|+C$",
  truth=1/(x*log(x)*log(log(x))), tag='التكامل بالتعويض: لوغاريتمات'),
# [d1] 2026r #9 / 2024s #10: definite integral of x times a root of (x + c) with the leftover x written in u; earlier uses:
# f8q32 (x sqrt(x - 3) on [3, 4]), f16q32 (x cbrt((x + 4)^2) on [-4, -3]), published x sqrt(x + 2), cbrt((x - 2)^2),
# cbrt((x + 3)^2): the root always MULTIPLIES x; here the root in the DENOMINATOR, x / sqrt(x + 1) on [0, 3]: u = x + 1 from 1
# to 4, x = u - 1, (u - 1) u^(-1/2) = u^(1/2) - u^(-1/2) -> 8/3; options = the grid of the earlier uses: the sign (the
# limits subtracted the wrong way) x the leftover x written as u - 1 or as u + 1 (20/3)
Q('f33q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{3}«0»\,dx$ هي:", (r'\frac{x}{\sqrt{x+1}}', x/sqrt(x + 1))),
  [O(r'\frac{8}{3}', R(8, 3)), O(r'-\frac{8}{3}', -R(8, 3)), O(r'\frac{20}{3}', R(20, 3)), O(r'-\frac{20}{3}', -R(20, 3))],
  r"$u=x+1 \Rightarrow du=dx$ ، و $x=u-1$ ، والحدود: $x=0\to u=1$ ، $x=3\to u=4$" "\n"
  r"$\displaystyle\int_1^4\frac{u-1}{\sqrt u}\,du=\int_1^4\left(u^{\frac12}-u^{-\frac12}\right)du=\left[\frac23u^{\frac32}-2u^{\frac12}\right]_1^4=\left(\frac{16}{3}-4\right)-\left(\frac23-2\right)=\frac83$",
  truth=ig(x/sqrt(x + 1), (x, 0, 3)), tag='التكامل المحدود بالتعويض'),
# [bg5.3-6] BOOK gap (not in papers 1-30): another irreducible quadratic factor, from a SUM OF CUBES: x^3 + 1 =
# (x + 1)(x^2 - x + 1) (the papers' quadratic factors come only from x^3 + bx or from grouping: f10q33, f1q33, f22q33); book S2
# p. 50 check ((7x^2 - x + 1)/(x^3 + 1)); template 2026 #33 ((x^2 + 3)/(x^3 + x) -> 3 ln|x| - ln(x^2 + 1)): here
# (5x^2 - 2x + 2)/(x^3 + 1) = 3/(x + 1) + (2x - 1)/(x^2 - x + 1), the second numerator exactly the derivative of its
# denominator -> 3 ln|x + 1| + ln(x^2 - x + 1); options = the model's grid: which logarithm carries which coefficient x the
# sign of the second term
Q('f33q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{5x^{2}-2x+2}{x^{3}+1}', (5*x**2 - 2*x + 2)/(x**3 + 1))),
  [A(r'3\ln|x+1|+\ln\left(x^{2}-x+1\right)+C', 3*log(x + 1) + log(x**2 - x + 1)),
   A(r'3\ln|x+1|-\ln\left(x^{2}-x+1\right)+C', 3*log(x + 1) - log(x**2 - x + 1)),
   A(r'\ln|x+1|+3\ln\left(x^{2}-x+1\right)+C', log(x + 1) + 3*log(x**2 - x + 1)),
   A(r'\ln|x+1|-3\ln\left(x^{2}-x+1\right)+C', log(x + 1) - 3*log(x**2 - x + 1))],
  r"$x^3+1=(x+1)(x^2-x+1)$ ، و $\dfrac{5x^2-2x+2}{(x+1)(x^2-x+1)}=\dfrac{A}{x+1}+\dfrac{Bx+D}{x^2-x+1}$" "\n"
  r"عند $x=-1$: $9=3A \Rightarrow A=3$ ، ومعامل $x^2$: $5=A+B \Rightarrow B=2$ ، والحدّ الثابت: $2=A+D \Rightarrow D=-1$" "\n"
  r"$\displaystyle\int\left(\frac{3}{x+1}+\frac{2x-1}{x^2-x+1}\right)dx=3\ln|x+1|+\ln\left(x^2-x+1\right)+C$",
  truth=(5*x**2 - 2*x + 2)/(x**3 + 1), tag='التكامل بالكسور الجزئية: عامل تربيعي'),
# [bg5.4-3] BOOK gap (not in papers 1-30): the tabular method (طريقة الجدول) for a polynomial factor of degree 3; book S2
# p. 65 Ex 4 (x^3 sin x) and its checks (x^4 cos 4x, x^5 e^x), p. 62 check b (x^3 e^(4x)); the papers repeat the parts only
# for degree 2 (f19q34: (x^2 + 1) sin x; f22q34: x^2 e^(-x) definite, the signs trap of e^(-x)); template 2026 #34 (an
# indefinite integral by parts whose options differ in the signs of the terms): here x^3 e^x, four rows of the table ->
# e^x (x^3 - 3x^2 + 6x - 6); options = 2x2 grid: the signs alternated (+ - + -) or all plus x the last row (the constant
# 6 against e^x) kept or the table stopped one row early
Q('f33q34', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x^{3}e^{x}', x**3*exp(x))),
  [A(r'e^{x}\left(x^{3}-3x^{2}+6x-6\right)+C', exp(x)*(x**3 - 3*x**2 + 6*x - 6)),
   A(r'e^{x}\left(x^{3}+3x^{2}+6x+6\right)+C', exp(x)*(x**3 + 3*x**2 + 6*x + 6)),
   A(r'e^{x}\left(x^{3}-3x^{2}+6x\right)+C', exp(x)*(x**3 - 3*x**2 + 6*x)),
   A(r'e^{x}\left(x^{3}+3x^{2}+6x\right)+C', exp(x)*(x**3 + 3*x**2 + 6*x))],
  r"طريقة الجدول: مشتقات $x^3$: $x^3,\ 3x^2,\ 6x,\ 6,\ 0$ ، وتكاملات $e^x$: $e^x$ في كل صف، والإشارات بالتناوب $+,\,-,\,+,\,-$" "\n"
  r"$\displaystyle\int x^3e^x\,dx=x^3e^x-3x^2e^x+6xe^x-6e^x+C=e^x\left(x^3-3x^2+6x-6\right)+C$",
  truth=x**3*exp(x), tag='التكامل بالأجزاء: تكرار التكامل'),
# [a3] 2025 #3: first-quadrant area under c - a^x read from a figure without numbers (the limits 0 and the zero of f come
# from the formula; the model is 5 - 5^x); earlier uses: f9q35 (16 - 4^x), f17q35 (36 - 6^x), f23q35 (9 - e^(2x)); published
# a^2 - a^x with a = 2, 3, 4, 5, 6 (review: the first form here, 9 - 3^(x/2), was n9q14's 9 - 3^x stretched by 2, its area
# exactly doubled; a new constant on a published base would be that item shifted): here the base 7, 49 - 7^x, zero at x = 2,
# a base no item uses -> 98 - 48/ln 7; options = the model's grid: divided vs multiplied by ln 7 x the lower-limit value
# 7^0 = 1 subtracted or forgotten
Q('f33q35', U5[5], 'medium',
  F(r"إذا كان الاقتران المُبيّن مُنحناه في الشكل الآتي هو: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة بالوحدات المربعة هي:", (r'49-7^{x}', 49 - 7**x)),
  [O(r'98-\frac{48}{\ln 7}', 98 - 48/log(7)), O(r'98-\frac{49}{\ln 7}', 98 - 49/log(7)),
   O(r'98-48\ln 7', 98 - 48*log(7)), O(r'98-49\ln 7', 98 - 49*log(7))],
  r"المنحنى يقطع المحور $x$ عندما $7^{x}=49=7^2$ ، أي $x=2$ ، والمنطقة من $x=0$ إلى $x=2$" "\n"
  r"$\displaystyle\int_0^2\left(49-7^{x}\right)dx=\left[49x-\frac{7^{x}}{\ln7}\right]_0^2=\left(98-\frac{49}{\ln7}\right)-\left(0-\frac{1}{\ln7}\right)=98-\frac{48}{\ln7}$",
  truth=ig(49 - 7**x, (x, 0, [s_ for s_ in solve(49 - 7**x, x) if s_.is_real][0])),
  figure=figure('f33q35', bare_area([(49 - 7**x, '#1f5fbf')], [(49 - 7**x, 0*x, 0, 2)], (-0.45, 2.45), (-11, 58),
                                    [(1.55, 40, r'$f(x)$', '#1f5fbf')]), 3.4, 2.9),
  tag='المساحة تحت منحنى من الشكل'),
# [n24-36] NEW idea (not in papers 1-10; first form f24q36, other form f13q36): an unknown limit from a given VOLUME of revolution;
# source: 2008 book S2 p. 86 ex. 18 (the volume of sqrt(sin x) on [0, pi]) and the book's constant from a given area (p. 87 ex. 29);
# template 2026 #36 (the volume about the x-axis of the region under sqrt(g(x)), the square removing the root) read backwards: here
# the TRIG family, sqrt(sin 2x) from the origin to x = k, 0 < k <= pi/2: pi int_0^k sin 2x dx = (pi/2)(1 - cos 2k) = pi/2 ->
# cos 2k = 0 -> 2k = pi/2 -> k = pi/4, k from a trig equation (f13q36: e^(x/4) and an exponential equation; f24q36: 3 sqrt x and
# k^2 = 16; trig volumes forwards only: sqrt(cos x) u5e1q11, sec x u5e8q11, sqrt(tan x) u5e9q11); no figure, as f24q36: on the arch
# the line x = k would stand at the top and give k away; options = 2x2 grid: the chain factor 1/2 of the integral of sin 2x kept or
# lost (cos 2k = 1/2: pi/6) x the lower value cos 0 = 1 subtracted or forgotten (cos 2k = -1: pi/2; both: cos 2k = -1/2, pi/3)
Q('f33q36', U5[5], 'medium',
  F(r"إذا كان حجم المُجسَّم الناتج من دوران المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيم $x=k$ حول المحور $x$ يساوي $\frac{\pi}{2}$ وحدة مكعبة، حيث $0<k\le\frac{\pi}{2}$ ، فإنّ قيمة الثابت $k$ هي:", (r'\sqrt{\sin 2x}', sqrt(sin(2*x)))),
  [O(r'\frac{\pi}{4}', pi/4), O(r'\frac{\pi}{6}', pi/6), O(r'\frac{\pi}{2}', pi/2), O(r'\frac{\pi}{3}', pi/3)],
  r"$V=\pi\displaystyle\int_0^k\left(\sqrt{\sin 2x}\right)^2dx=\pi\int_0^k\sin 2x\,dx=\pi\left[-\frac{\cos 2x}{2}\right]_0^k=\frac{\pi}{2}\left(1-\cos 2k\right)$" "\n"
  r"$\dfrac{\pi}{2}\left(1-\cos 2k\right)=\dfrac{\pi}{2} \Rightarrow \cos 2k=0$ ، و $0<2k\le\pi$ ، إذن $2k=\dfrac{\pi}{2} \Rightarrow k=\dfrac{\pi}{4}$",
  truth=lambda: [s_ for s_ in solve(pi*ig(sin(2*x), (x, 0, K33Q36)) - pi/2, K33Q36) if 0 < s_ <= pi/2][0],
  tag='الحجوم الدورانية: إيجاد ثابت'),
# [bg5.6-2] BOOK gap (not in papers 1-30): a separable equation whose x side needs PARTIAL FRACTIONS (every side in the papers
# is a direct integral: powers, trig, e^x, f'/f); book S2 p. 100 ex 18 ((2x + 1)(x + 2) y' = -3(y - 2)), p. 101 ex 23, p. 102
# ex 32 (x(x + 1) y' = y through (1, 3)); template 2026r #12 / 2024 #13 (a separable equation through a point): here
# dy/dx = 2y/(x^2 - 1), x > 1, through (3, 2): dy/y = (1/(x - 1) - 1/(x + 1)) dx, ln|y| = ln|(x - 1)/(x + 1)| + c, y = K(x - 1)/(x + 1),
# K = 4; options = 2x2 grid: (x - 1)/(x + 1) or its reciprocal (the constants A = 1, B = -1 swapped) x the constant K fitted
# through the point or taken as y = 2 of the point
IndexQ('f33q37', U5[6], 'hard',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»\ ,\ x>1$ الذي تُحقّقه النقطة $(3,\,2)$ هو:", (r'\frac{2y}{x^{2}-1}', 2*y/(x**2 - 1))),
  [O(r'y=\frac{4(x-1)}{x+1}', 4*(x - 1)/(x + 1), 'eq'), O(r'y=\frac{2(x-1)}{x+1}', 2*(x - 1)/(x + 1), 'eq'),
   O(r'y=\frac{x+1}{x-1}', (x + 1)/(x - 1), 'eq'), O(r'y=\frac{2(x+1)}{x-1}', 2*(x + 1)/(x - 1), 'eq')],
  r"$\dfrac{dy}{y}=\dfrac{2}{x^2-1}\,dx=\left(\dfrac{1}{x-1}-\dfrac{1}{x+1}\right)dx \Rightarrow \ln|y|=\ln|x-1|-\ln|x+1|+c$" "\n"
  r"$y=K\cdot\dfrac{x-1}{x+1}$ ، وعند $(3,\,2)$: $2=K\cdot\dfrac24 \Rightarrow K=4$ ، إذن $y=\dfrac{4(x-1)}{x+1}$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, 2*y/(x**2 - 1), 3, 2)), tag='المعادلات التفاضلية: الحل الخاص'),
]
