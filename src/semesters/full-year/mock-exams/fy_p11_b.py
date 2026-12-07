"""Full-year mock paper 11, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap11 = Symbol('a', positive=True)                        # item 28: the parameter of the limits
nn11 = Symbol('nn', positive=True)                       # item 47: the number of trials
AB44_11, AC44_11 = V(3, 1, 2), V(1, 2, 2)                # item 44: two sides from A; BC = AC - AB = <-2, 1, 0>, the right angle at C
ZS50_11 = (R(1, 2), 1, R(3, 2), 2, R(5, 2))              # item 50: the table in its stem (z = -1.5 by symmetry, and z = 1)
mu11, sg11 = symbols('mu11 sg11', positive=True)         # item 50: the unknown mean and standard deviation


def fig_v11():
    """2024 #4 drawing for f11q30: the V-shaped graph of |2x - 8| + 1 (arms of slope 2, vertex (4, 1)) on a grid, arrowheads on
    both arms, nothing shaded; the limits of the integral are only in the stem (abs_fig draws arms of slope 1 only)."""
    def draw(fig, ax):
        axes_style(ax, (-0.7, 8.0), (-0.6, 7.6), grid=True)
        ax.set_xticks(range(1, 8)); ax.set_yticks(range(1, 8))
        xs = np.linspace(1.1, 6.9, 401)
        ys = np.abs(2*xs - 8) + 1
        ax.plot(xs, ys, color='#1f5fbf', lw=2)
        for i_, j_ in ((6, 0), (-7, -1)):
            ax.annotate('', xy=(xs[j_], ys[j_]), xytext=(xs[i_], ys[i_]),
                        arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.4, mutation_scale=12))
        ax.text(6.2, 3.6, r'$f(x)$', color='#1f5fbf', fontsize=12)
    return draw


def right_vertex11(ab_, ac_):
    """f11q44: the vertex of triangle ABC, given by the sides AB and AC, whose two side vectors (both starting at it) have a zero
    dot product, else 'none'"""
    P_ = {'A': V(0, 0, 0), 'B': ab_, 'C': ac_}
    hits = [v_ for v_ in 'ABC' if (lambda o1, o2: (P_[o1] - P_[v_]).dot(P_[o2] - P_[v_]))(*[w_ for w_ in 'ABC' if w_ != v_]) == 0]
    return hits[0] if len(hits) == 1 else 'none'


B11 = [
# ---------------- unit 5
# [x6] 2025 #5: (e/2)^(2 - x) on [0, 2], ln(e/2) = 1 - ln 2; here the other form the directive names, (k/e)^x with no
# inner -1 (published: (e/2)^(2 - x), (e/3)^(1 - x), (5/e)^(2 - x)): (6/e)^x on [0, 2], ln(6/e) = ln 6 - 1 (the base 6
# is used nowhere else); options = the model's grid: the sign (ln(6/e) taken as 1 - ln 6) x the lower-limit value
# (6/e)^0 = 1 subtracted or added
Q('f11q26', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{2}«0»\,dx$ هي:", (r'\left(\frac{6}{e}\right)^{x}', (6/E)**x)),
  [O(r'\frac{36-e^{2}}{e^{2}\ln 6-e^{2}}', (36 - E**2)/(E**2*log(6) - E**2)), O(r'\frac{e^{2}-36}{e^{2}\ln 6-e^{2}}', (E**2 - 36)/(E**2*log(6) - E**2)),
   O(r'\frac{36+e^{2}}{e^{2}\ln 6-e^{2}}', (36 + E**2)/(E**2*log(6) - E**2)), O(r'\frac{36+e^{2}}{e^{2}-e^{2}\ln 6}', (36 + E**2)/(E**2 - E**2*log(6)))],
  r"$\ln\dfrac6e=\ln6-\ln e=\ln6-1$ ، و $\displaystyle\int_0^2\left(\frac6e\right)^xdx=\left[\frac{(6/e)^x}{\ln6-1}\right]_0^2=\frac{\frac{36}{e^2}-1}{\ln6-1}=\frac{36-e^2}{e^2\ln6-e^2}$",
  truth=ig((6/E)**x, (x, 0, 2)), tag='التكامل المحدود للاقتران الأسي'),
# [i2] 2026r #2: (sec^2 x + tan^2 x)/(sec^2 x - tan^2 x), the denominator equal to 1; here the sec/tan pair with larger
# coefficients above (published: sec^2 + tan^2 and 2tan^2 + sec^2 over sec/tan -> 3 tan x - 2x, csc^2 + cot^2 and 4csc^2 - cot^2
# over csc/cot; the first version, 4tan^2 - sec^2 -> 3 tan x - 4x, was too close to u5e14q1): (3tan^2 x + 2sec^2 x)/(sec^2 x - tan^2 x)
# = 5sec^2 x - 3; options = the model's grid: tan vs sec (the antiderivative of sec^2) x the sign of the x term (tan^2 x taken as sec^2 x + 1)
Q('f11q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3\tan^{2}x+2\sec^{2}x}{\sec^{2}x-\tan^{2}x}', (3*tan(x)**2 + 2*sec(x)**2)/(sec(x)**2 - tan(x)**2))),
  [A(r'5\tan x-3x+C', 5*tan(x) - 3*x), A(r'5\sec x-3x+C', 5*sec(x) - 3*x),
   A(r'5\tan x+3x+C', 5*tan(x) + 3*x), A(r'5\sec x+3x+C', 5*sec(x) + 3*x)],
  r"المقام $\sec^2x-\tan^2x=1$ ، والبسط: $3\tan^2x+2\sec^2x=3(\sec^2x-1)+2\sec^2x=5\sec^2x-3$" "\n"
  r"$\displaystyle\int\left(5\sec^2x-3\right)dx=5\tan x-3x+C$",
  truth=(3*tan(x)**2 + 2*sec(x)**2)/(sec(x)**2 - tan(x)**2), tag='تكامل باستعمال متطابقات فيثاغورس'),
# [g2] 2024 #3: integral from 0 to a of 1/(a + x/2), the parameter cancels; here the other form the directive names,
# k/(ka + x), with k = 5 (published: 1/(a + x/k) for k = 2, 3, 4 and 1/(a + 2x); 5/(5a + x) is none of them times a
# constant) on [0, 10a] (ratio 15a : 5a, answer 5 ln 3); options as the model = two constants (right, the numerator 5
# forgotten) and two expressions in a (the value at the lower limit alone, the value at the upper limit alone)
Q('f11q28', U5[1], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{10a}«0»\,dx\ ,\ a>0$ ، هي:", (r'\frac{5}{5a+x}', 5/(5*a + x))),
  [O(r'5\ln 3', 5*log(3)), O(r'\ln 3', log(3)), O(r'5\ln(5a)', 5*log(5*a)), O(r'5\ln(15a)', 5*log(15*a))],
  r"$\displaystyle\int\frac{5}{5a+x}dx=5\ln(5a+x)$ ، و $\left[5\ln(5a+x)\right]_0^{10a}=5\ln(15a)-5\ln(5a)=5\ln\dfrac{15a}{5a}=5\ln3$",
  truth=simplify(ig(5/(5*ap11 + x), (x, 0, 10*ap11))), tag='التكامل المحدود: ناتج لوغاريتمي'),
# [c1] 2026 #29: dy/dx = e^(3x) - e^(-x) is the slope of a curve through (0, c) -> the curve; here a POLYNOMIAL term in place of e^(kx), 4x - e^(-x)
# through (0, 3) (published: e^(kx) - e^(-x) with k = 5, 4, 2, 1/2, 2^x - e^(-x), e^x + 4e^(-2x): two exponentials every time); options = the model's
# grid: the sign of the e^(-x) term (its antiderivative +e^(-x), or -e^(-x) with the minus kept) x the sign of the constant (each row with the
# constant its own working gives: 2 or 4)
IndexQ('f11q29', U5[1], 'medium',
  F(r"يُمثّل الاقتران: $\dfrac{dy}{dx}=«0»$ ميل المماس لمنحنى الاقتران $y$. إذا كان منحنى $y$ يمرّ بالنقطة $(0,\,3)$ ، فإنّ قاعدة الاقتران $y$ هي:", (r'4x-e^{-x}', 4*x - exp(-x))),
  [O(r'y=2x^{2}+e^{-x}+2', 2*x**2 + exp(-x) + 2, 'eq'), O(r'y=2x^{2}+e^{-x}-2', 2*x**2 + exp(-x) - 2, 'eq'),
   O(r'y=2x^{2}-e^{-x}+4', 2*x**2 - exp(-x) + 4, 'eq'), O(r'y=2x^{2}-e^{-x}-4', 2*x**2 - exp(-x) - 4, 'eq')],
  r"$y=\displaystyle\int(4x-e^{-x})dx=2x^{2}+e^{-x}+C$ ، و $y(0)=0+1+C=3 \Rightarrow C=2$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, 4*x - exp(-x), 0, 3)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [b2] 2024 #4: the integral of |x - c| + d read from its graph (two triangles and a rectangle); other uses: |x - 3| + 2 on [0, 6], |x + 1| + 2 on [-3, 1],
# |x - 1| + 3 on [-1, 5], an inverted V, all with arms of slope 1; here a STEEP V, f(x) = |2x - 8| + 1 on [2, 6] (arms of slope 2, vertex (4, 1): each
# triangle has base 2 and height 4) -> 4 + 4 + 4 = 12; options = the model's list: the right value, the +1 not integrated (the two triangles only: 8),
# the 1 added once (9), the absolute value dropped (= the rectangle only: 4)
Q('f11q30', U5[1], 'medium',
  F(r"معتمدًا على الشكل الآتي الذي يُمثّل منحنى الاقتران: $f(x)=«0»$ ، فإنّ قيمة $\displaystyle\int_{2}^{6}f(x)\,dx$ هي:", (r'\left|2x-8\right|+1', Abs(2*x - 8) + 1)),
  [O('12', 12), O('8', 8), O('9', 9), O('4', 4)],
  r"المنطقة تحت المنحنى من $2$ إلى $6$: مستطيل مساحته $4\times1=4$ ، وفوقه مثلثان متطابقان مساحة كل منهما $\frac12\times2\times4=4$" "\n"
  r"$\displaystyle\int_2^6f(x)\,dx=4+4+4=12$",
  truth=num(Integral(Abs(2*x - 8) + 1, (x, 2, 6))),
  figure=figure('f11q30', fig_v11(), 3.8, 3.4), tag='التكامل المحدود: القيمة المطلقة'),
# [q1] 2026 #31: x^5 (1 + 1/x)^5 = (x + 1)^5, then the power rule; here the other form the directive names,
# x^n (c - 1/x)^n = (cx - 1)^n: x^4 (2 - 1/x)^4 = (2x - 1)^4 (published: (x + c)^n only, c = 1, 2, 3, -1, -2, -3);
# options = 2x2 grid: the inner factor 2 divided out or forgotten x the power raised (5) or not (4)
Q('f11q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x^{4}\left(2-\frac{1}{x}\right)^{4}', x**4*(2 - 1/x)**4)),
  [A(r'\frac{1}{10}(2x-1)^{5}+C', (2*x - 1)**5/10), A(r'\frac{1}{5}(2x-1)^{5}+C', (2*x - 1)**5/5),
   A(r'\frac{1}{8}(2x-1)^{4}+C', (2*x - 1)**4/8), A(r'\frac{1}{4}(2x-1)^{4}+C', (2*x - 1)**4/4)],
  r"$x^4\left(2-\frac1x\right)^4=\left(x\left(2-\frac1x\right)\right)^4=(2x-1)^4$ ، إذن التكامل: $\dfrac{(2x-1)^5}{5\times2}+C=\dfrac1{10}(2x-1)^5+C$",
  truth=x**4*(2 - 1/x)**4, tag='التكامل بالتعويض بعد التبسيط'),
# [n30-32] NEW idea (not in papers 1-10; first form f30q32): a trig function of ln x over x by u = ln x (the inner is ln x, the outer a trig function, not
# a power); source: book u5-l2 (substitution, f(g(x)) g'(x)), as f30q32; template 2023 #7 ((ln x)^n / x, u = ln x) with the outer of 2026 #26 (the
# integral of tan or cot): here tan(ln x)/x -> -ln|cos(ln x)| + C (f30q32: cos(3 ln x)/x -> a sine); options = the 2026 #26 grid: the sign (ln|cos|
# without the minus) x the antiderivative of tan taken as that of cot (ln|sin|)
Q('f11q32', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\tan(\ln x)}{x}', tan(log(x))/x)),
  [A(r'-\ln|\cos(\ln x)|+C', -log(cos(log(x)))), A(r'\ln|\cos(\ln x)|+C', log(cos(log(x)))),
   A(r'\ln|\sin(\ln x)|+C', log(sin(log(x)))), A(r'-\ln|\sin(\ln x)|+C', -log(sin(log(x))))],
  r"$u=\ln x \Rightarrow du=\dfrac{1}{x}\,dx$" "\n"
  r"$\displaystyle\int\frac{\tan(\ln x)}{x}\,dx=\int\tan u\,du=-\ln|\cos u|+C=-\ln|\cos(\ln x)|+C$",
  truth=tan(log(x))/x, tag='التكامل بالتعويض: اقترانات مثلثية'),
# [n29-33] NEW idea (not in papers 1-10; first form f29q33): THREE distinct linear factors in a cubic denominator; source: the 2008 book (u5-l3, distinct
# linear factors, any number of them), as f29q33; template 2026 #33 (a cubic denominator factored first, three constants, the grid sign x two coefficients
# swapped): here the cubic factors by GROUPING, x^3 - 2x^2 - x + 2 = x^2(x - 2) - (x - 2) = (x - 2)(x - 1)(x + 1) (f29q33: a common factor x, then a
# difference of squares), (4x^2 - 8x + 6)/(...) = 2/(x - 2) - 1/(x - 1) + 3/(x + 1); options = the model's grid: the constants of x - 1 and x + 1 right
# or swapped (the covers x = 1 and x = -1 exchanged) x the sign of the x - 1 constant (2 = -2B solved as B = 1)
Q('f11q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{4x^{2}-8x+6}{x^{3}-2x^{2}-x+2}', (4*x**2 - 8*x + 6)/(x**3 - 2*x**2 - x + 2))),
  [A(r'2\ln|x-2|-\ln|x-1|+3\ln|x+1|+C', 2*log(x - 2) - log(x - 1) + 3*log(x + 1)),
   A(r'2\ln|x-2|+\ln|x-1|+3\ln|x+1|+C', 2*log(x - 2) + log(x - 1) + 3*log(x + 1)),
   A(r'2\ln|x-2|+3\ln|x-1|-\ln|x+1|+C', 2*log(x - 2) + 3*log(x - 1) - log(x + 1)),
   A(r'2\ln|x-2|+3\ln|x-1|+\ln|x+1|+C', 2*log(x - 2) + 3*log(x - 1) + log(x + 1))],
  r"$x^3-2x^2-x+2=x^2(x-2)-(x-2)=(x-2)(x^2-1)=(x-2)(x-1)(x+1)$" "\n"
  r"$\dfrac{4x^2-8x+6}{(x-2)(x-1)(x+1)}=\dfrac{A}{x-2}+\dfrac{B}{x-1}+\dfrac{C}{x+1}$" "\n"
  r"$x=2$: $6=3A \Rightarrow A=2$ ، $x=1$: $2=-2B \Rightarrow B=-1$ ، $x=-1$: $18=6C \Rightarrow C=3$" "\n"
  r"الناتج: $2\ln|x-2|-\ln|x-1|+3\ln|x+1|+C$",
  truth=(4*x**2 - 8*x + 6)/(x**3 - 2*x**2 - x + 2), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [h4] 2023 #10: 5x cos 5x by parts; here k = 1/2: (x/2) cos(x/2) (u = x, v = sin(x/2); published: k = 5, 6, 4, 3 and
# 4x sin 2x, all with a whole k); options = the model's grid: sin and cos swapped in both terms (v taken as cos(x/2),
# carried through) x sign of the second term
Q('f11q34', U5[4], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x}{2}\cos\frac{x}{2}', x/2*cos(x/2))),
  [A(r'x\sin\frac{x}{2}+2\cos\frac{x}{2}+C', x*sin(x/2) + 2*cos(x/2)), A(r'x\sin\frac{x}{2}-2\cos\frac{x}{2}+C', x*sin(x/2) - 2*cos(x/2)),
   A(r'x\cos\frac{x}{2}-2\sin\frac{x}{2}+C', x*cos(x/2) - 2*sin(x/2)), A(r'x\cos\frac{x}{2}+2\sin\frac{x}{2}+C', x*cos(x/2) + 2*sin(x/2))],
  r"بالأجزاء: $u=x$ ، $dv=\frac12\cos\frac x2\,dx \Rightarrow v=\sin\frac x2$" "\n"
  r"$\displaystyle\int\frac x2\cos\frac x2\,dx=x\sin\frac x2-\int\sin\frac x2\,dx=x\sin\frac x2+2\cos\frac x2+C$",
  truth=x/2*cos(x/2), tag='التكامل بالأجزاء'),
# [a5] 2026r #8: area under x e^(x^2) between x = 0 and x = 2 (substitution, the 1/2); here the third form the directive
# names, x sqrt(x^2 + c) (published: x e^(x^2), x e^(2x^2), x e^(x^2 - 1), x/(x^2 + 2)): x sqrt(x^2 + 9) between x = 0
# and x = 4 (u = x^2 + 9 from 9 to 25); options = the model's grid: the 1/2 present or not (1/3 vs 2/3 before the
# bracket) x the lower value 27 subtracted or added
Q('f11q35', U5[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين مُنحنى الاقتران: $y=«0»$ والمحور $x$ والمستقيمين: $x=0\ ,\ x=4$ هي:", (r'x\sqrt{x^{2}+9}', x*sqrt(x**2 + 9))),
  [O(r'\frac{98}{3}', R(98, 3)), O(r'\frac{196}{3}', R(196, 3)), O(r'\frac{152}{3}', R(152, 3)), O(r'\frac{304}{3}', R(304, 3))],
  r"$u=x^2+9 \Rightarrow du=2x\,dx$ ، والحدود: $x=0\to u=9$ ، $x=4\to u=25$" "\n"
  r"$\displaystyle\int_0^4x\sqrt{x^2+9}\,dx=\frac12\int_9^{25}u^{\frac12}\,du=\frac12\cdot\frac23\Big[u^{\frac32}\Big]_9^{25}=\frac13(125-27)=\frac{98}{3}$",
  truth=ig(x*sqrt(x**2 + 9), (x, 0, 4)), tag='المساحة بين منحنى والمحور x'),
# [a6] 2026 #36: volume of sqrt(ln x) up to x = e^2, the lower limit 1 (ln x = 0) not printed; second use (papers 14 and
# 15 take the others), a direct integral by substitution with the model's line x = e^2 (published: ln x, x^n ln x,
# x e^x, (x - 1)e^x, x sin x, x - 1/x, 1/x - 1/x^2, x ln x - 2x, e^(2x) - 1): f(x) = sqrt(ln x / x), the lower limit 1
# from ln x = 0, u = ln x from 0 to 2; options = 2x2: the limits changed to u or kept as 1 and e^2 x the 1/2 of u^2/2
# present or forgotten
Q('f11q36', U5[5], 'hard',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، والمستقيم $x=e^{2}$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ بالوحدات المكعبة هو:",
    (r'\sqrt{\frac{\ln x}{x}}', sqrt(log(x)/x))),
  [O(r'2\pi', 2*pi), O(r'4\pi', 4*pi), O(r'\frac{\pi(e^{4}-1)}{2}', pi*(E**4 - 1)/2), O(r'\pi(e^{4}-1)', pi*(E**4 - 1))],
  r"حدّ التكامل السفلي: $\dfrac{\ln x}{x}=0 \Rightarrow \ln x=0 \Rightarrow x=1$" "\n"
  r"$V=\pi\displaystyle\int_1^{e^2}\frac{\ln x}{x}\,dx$ ، و $u=\ln x \Rightarrow du=\dfrac{dx}{x}$ ، والحدود: $x=1\to u=0$ ، $x=e^2\to u=2$" "\n"
  r"$V=\pi\displaystyle\int_0^2u\,du=\pi\left[\frac{u^2}{2}\right]_0^2=2\pi$",
  truth=pi*ig(log(x)/x, (x, solve(log(x)/x, x)[0], E**2)),
  figure=figure('f11q36', vol_fig(sqrt(log(x)/x), 1, E**2, 8.7, (-0.7, 9.4), (-0.12, 0.95), r'$x=e^{2}$', (8.05, 0.6)), 3.6, 2.8),
  tag='الحجوم الدورانية من الشكل'),
# [n30-37] NEW idea (not in papers 1-10; first form f30q37): a particular solution written explicitly as a root, its sign chosen by the given point
# (y0 < 0); source: book u5-l6 (separable equations, the particular solution), as f30q37; template 2024 #11 (dy/dx = x^m/y^n, separated variables) with
# the point of 2026r #12: here a TRIG right side, dy/dx = cos x / y through (0, -2): y^2/2 = sin x + C, y^2 = 2 sin x + 4, y = -sqrt(2 sin x + 4)
# (f30q37: 4x/y); options = 2x2 grid: the sign of the root (the point's y = -2 ignored) x the 1/2 of the integral of y kept (2 sin x) or lost (sin x)
IndexQ('f11q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(0,\,-2)$ هو:", (r'\frac{\cos x}{y}', cos(x)/y)),
  [O(r'y=-\sqrt{2\sin x+4}', -sqrt(2*sin(x) + 4), 'eq'), O(r'y=\sqrt{2\sin x+4}', sqrt(2*sin(x) + 4), 'eq'),
   O(r'y=-\sqrt{\sin x+4}', -sqrt(sin(x) + 4), 'eq'), O(r'y=\sqrt{\sin x+4}', sqrt(sin(x) + 4), 'eq')],
  r"$y\,dy=\cos x\,dx \Rightarrow \dfrac{y^2}{2}=\sin x+C_1 \Rightarrow y^2=2\sin x+C$ ، وعند $(0,\,-2)$: $4=0+C \Rightarrow C=4$" "\n"
  r"$y^2=2\sin x+4$ ، والنقطة فيها $y=-2<0$ ، إذن $y=-\sqrt{2\sin x+4}$",
  truth=lambda vals: only(vals, lambda Y_: ode_ok(Y_, cos(x)/y, 0, -2)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v4b] 2025s #14: a combination in i, j, k with a vanishing component; here a - 3b with the i component vanishing
# (-6 - 3(-2) = 0; published: 2u - v with k, 3f - g with j, 2f - g; 3u - 2v and 2u - 3v are asked without a vanishing
# component in f7q39 and n7q20); options = the vanishing component kept (0) or slipped (-6 - 6 = -12, the double
# negative) x sign of the rest (3b - a)
Q('f11q38', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{a}}=-6\hat{i}+2\hat{j}+5\hat{k}$ ، $\vec{\mathbf{b}}=-2\hat{i}+3\hat{j}+\hat{k}$ ، فإنّ $\vec{\mathbf{a}}-3\vec{\mathbf{b}}$ هو:",
  [ijk_opt(0, -7, 2), ijk_opt(0, 7, -2), ijk_opt(-12, -7, 2), ijk_opt(12, 7, -2)],
  r"$3\vec{\mathbf{b}}=-6\hat{i}+9\hat{j}+3\hat{k}$" "\n"
  r"$\vec{\mathbf{a}}-3\vec{\mathbf{b}}=\big(-6-(-6)\big)\hat{i}+(2-9)\hat{j}+(5-3)\hat{k}=-7\hat{j}+2\hat{k}$",
  truth=T3(V(-6, 2, 5) - 3*V(-2, 3, 1)), tag='العمليات على المتجهات'),
# [v5] 2025s #15: the displacement vector between two points with a double negative in one component; use 2, no context
# (paper 14 takes the context), from M to N (z: -1 - (-6) = 5); options = N - M, M - N (order reversed), the double
# negative slipped in z (-1 - 6 = -7), and M - N with its own double negative slipped in x (4 - 2 = 2)
Q('f11q39', U6[1], 'easy',
  r"إذا كانت: $M(4,\,1,\,-6)\ ,\ N(-2,\,3,\,-1)$ ، فإنّ متجه الإزاحة من النقطة $M$ إلى النقطة $N$ هو:",
  [vec_opt(-6, 2, 5), vec_opt(6, -2, -5), vec_opt(-6, 2, -7), vec_opt(2, -2, -5)],
  r"$\overrightarrow{MN}=N-M=\langle -2-4,\ 3-1,\ -1-(-6)\rangle=\langle -6,\,2,\,5\rangle$",
  truth=T3(V(-2, 3, -1) - V(4, 1, -6)), tag='المتجهات: متجه الإزاحة'),
# [v10] 2025 #14: the unit vector in the direction of GH from two points; here S, T with |ST| = 11 (<2, -6, 9>;
# published: 13 and 9); options = the grid of n7q21: normalised or not x ST or TS
Q('f11q40', U6[1], 'easy',
  r"إذا كانت: $S(-1,\,5,\,-3)$ ، $T(1,\,-1,\,6)$ ، فإنّ متجه الوحدة في اتجاه $\overrightarrow{ST}$ هو:",
  [vec_opt(R(2, 11), -R(6, 11), R(9, 11)), vec_opt(-R(2, 11), R(6, 11), -R(9, 11)), vec_opt(2, -6, 9), vec_opt(-2, 6, -9)],
  r"$\overrightarrow{ST}=\langle 1+1,\ -1-5,\ 6+3\rangle=\langle 2,\,-6,\,9\rangle$ ، و $|\overrightarrow{ST}|=\sqrt{4+36+81}=11$" "\n"
  r"متجه الوحدة: $\dfrac1{11}\langle 2,\,-6,\,9\rangle=\left\langle \dfrac2{11},\,-\dfrac6{11},\,\dfrac9{11}\right\rangle$",
  truth=T3((V(1, -1, 6) - V(-1, 5, -3))/(V(1, -1, 6) - V(-1, 5, -3)).norm()), tag='متجه الوحدة'),
# [v1b] 2026r #13: one end and the midpoint -> the other end (other uses: M of PQ with a zero coordinate, N with an unknown, S of RT, all asking the
# other end; f28q39 gives A and the vector AM and asks B); here the reverse of f28q39: the end A(6, -1, 4) and the midpoint M(3, 2, -1) are given and
# the VECTOR AB is asked, AB = 2 AM = <-6, 6, -10> (B itself is not needed); options = 2x2 grid: AM doubled or not (<-3, 3, -5>) x the direction AB or BA
# (the subtraction reversed)
Q('f11q41', U6[1], 'easy',
  r"إذا كانت $M(3,\,2,\,-1)$ نقطة منتصف $\overline{AB}$ ، حيث $A(6,\,-1,\,4)$ ، فإنّ $\overrightarrow{AB}$ هو:",
  [vec_opt(-6, 6, -10), vec_opt(-3, 3, -5), vec_opt(6, -6, 10), vec_opt(3, -3, 5)],
  r"$\overrightarrow{AM}=M-A=\langle 3-6,\ 2+1,\ -1-4\rangle=\langle -3,\,3,\,-5\rangle$" "\n"
  r"$M$ منتصف $\overline{AB}$ ، إذن $\overrightarrow{AB}=2\overrightarrow{AM}=\langle -6,\,6,\,-10\rangle$",
  truth=lambda: (lambda B_: T3(B_ - V(6, -1, 4)))(2*V(3, 2, -1) - V(6, -1, 4)), tag='المتجهات: منتصف قطعة مستقيمة'),
# [L3] 2025s #17 / 2024 #19: the point where a line meets a coordinate plane; use 1: the yz plane (x = 6 - 3t = 0, t = 2;
# published yz: <2, -5, 1> + t<-1, 4, 2>; paper 16 takes the xy plane); options as f1q43, all four in the asked plane =
# 2x2 grid: the sign of t right or slipped x the sign of the product (-2)(t) in y kept or lost
Q('f11q42', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 6,\,5,\,-2\rangle+t\langle -3,\,-2,\,4\rangle$ معادلة متجهة للمستقيم $l$ ، فإنّ إحداثيات نقطة تقاطع المستقيم $l$ مع المستوى $yz$ هي:",
  [pt_opt(0, 1, 6), pt_opt(0, 9, -10), pt_opt(0, 9, 6), pt_opt(0, 1, -10)],
  r"على المستوى $yz$ يكون $x=0$: $6-3t=0 \Rightarrow t=2$" "\n" r"النقطة: $(0,\ 5-2(2),\ -2+4(2))=(0,\,1,\,6)$",
  truth=lambda: (lambda p_: T3(p_.subs(t, solve(p_[0], t)[0])))(V(6, 5, -2) + t*V(-3, -2, 4)), tag='تقاطع مستقيم مع مستوى إحداثي'),
# [n25-43] NEW idea (not in papers 1-10; first form f25q43): the PARAMETRIC equations of a line (the book's other form of the line, x = x0 + at, ...);
# source: the 2008 book, lines in space, as f25q43; template 2026 #38 (a vector equation with a missing component): here the REVERSE reading, the
# parametric equations x = 2 + 3t, y = -1, z = 5 - 2t are given (the y equation has no t: a zero direction component) -> a vector equation (f25q43:
# a point and a direction given -> the parametric equations); options = the model's grid: point and direction swapped x the missing component misplaced
# (the direction read as <3, -2, 0>)
Q('f11q43', U6[2], 'easy',
  r"إذا كانت: $x=2+3t\ ,\ y=-1\ ,\ z=5-2t$ المعادلات الوسيطية للمستقيم $l$ ، فإنّ معادلة متجهة للمستقيم $l$ هي:",
  [line_opt((2, -1, 5), (3, 0, -2)), line_opt((3, 0, -2), (2, -1, 5)), line_opt((2, -1, 5), (3, -2, 0)), line_opt((3, -2, 0), (2, -1, 5))],
  r"الحدود الثابتة تُعطي النقطة $(2,\,-1,\,5)$ ، ومعاملات $t$ تُعطي متجه الاتجاه، والمعادلة $y=-1$ لا تحوي $t$ فمركّبته الثانية صفر: $\langle 3,\,0,\,-2\rangle$" "\n"
  r"$\vec{\mathbf{r}}=\langle 2,\,-1,\,5\rangle+t\langle 3,\,0,\,-2\rangle$",
  truth=lambda: (lambda r_: Tuple(T3(r_.subs(t, 0)), T3(diff(r_, t))))(V(2 + 3*t, -1, 5 - 2*t)), tag='المعادلات الوسيطية للمستقيم'),
# [n23-45] NEW idea (not in papers 1-10; first form f23q45): which vertex of a triangle holds the right angle (the two side vectors that START at a vertex,
# one dot product per vertex); source: the 2008 book, the dot product (perpendicular vectors in a triangle) and the essays of 2023-2025, as f23q45;
# template 2026 #45 (the right angle not stated, found from a zero dot product): here the triangle is given by TWO SIDE VECTORS from A, AB = <3, 1, 2>
# and AC = <1, 2, 2> (f23q45: three vertices), so the third side BC = AC - AB = <-2, 1, 0> comes first; AB . AC = 9, BA . BC = 5, CA . CB = 0;
# options = the statements: at C (right), at A and at B (the zero product AC . BC read as the angle at the first letter of either vector), not
# right-angled (only the given pair checked, AB . AC = 9)
IndexQ('f11q44', U6[3], 'medium',
  r"إذا كان: $\overrightarrow{AB}=\langle 3,\,1,\,2\rangle$ ، $\overrightarrow{AC}=\langle 1,\,2,\,2\rangle$ ، حيث $A,\ B,\ C$ رؤوس المثلث $ABC$ ، فإنّ المثلث $ABC$:",
  [T('قائم الزاوية في الرأس $C$', 'C'), T('قائم الزاوية في الرأس $A$', 'A'), T('قائم الزاوية في الرأس $B$', 'B'),
   T('ليس قائم الزاوية', 'none')],
  r"$\overrightarrow{BC}=\overrightarrow{AC}-\overrightarrow{AB}=\langle -2,\,1,\,0\rangle$" "\n"
  r"عند $C$: $\overrightarrow{CA}\cdot\overrightarrow{CB}=\langle -1,\,-2,\,-2\rangle\cdot\langle 2,\,-1,\,0\rangle=-2+2+0=0$ ، وعند $A$: $\overrightarrow{AB}\cdot\overrightarrow{AC}=3+2+4=9\ne0$ ، وعند $B$: $\overrightarrow{BA}\cdot\overrightarrow{BC}=6-1+0=5\ne0$ ، إذن المثلث قائم الزاوية في $C$",
  truth=lambda vals: only(vals, lambda v_: v_ == right_vertex11(AB44_11, AC44_11)),
  tag='تحديد الزاوية القائمة في مثلث من رؤوسه'),
# [D6] 2024s #20: |b| from the angle, the dot product and |a|; here 60 degrees (published: 30 degrees twice, 45 degrees;
# u6e2q11 has 60 degrees with |a| = 6, a . b = 12), |a| = 4, a . b = 10 -> |b| = 5; options = right, cos ignored (5/2),
# multiplied by cos instead of divided (5/4), |a| ignored (20)
Q('f11q45', U6[3], 'medium',
  r"إذا كان قياس الزاوية بين المتجهين $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو $60^\circ$ ، وكان: $|\vec{\mathbf{a}}|=4$ ، $\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=10$ ، فإنّ مقدار المتجه $\vec{\mathbf{b}}$ هو:",
  [O('5', 5), O(r'\frac{5}{2}', R(5, 2)), O(r'\frac{5}{4}', R(5, 4)), O('20', 20)],
  r"$\vec{\mathbf{a}}\cdot\vec{\mathbf{b}}=|\vec{\mathbf{a}}||\vec{\mathbf{b}}|\cos60^\circ$: $10=4\times|\vec{\mathbf{b}}|\times\dfrac12=2|\vec{\mathbf{b}}| \Rightarrow |\vec{\mathbf{b}}|=5$",
  truth=10/(4*cos(pi/3)), tag='الضرب القياسي: إيجاد مقدار متجه'),
# ---------------- unit 7
# [G3] 2023s #23: E(X) of a geometric variable read from a context (other uses: parking spaces p = 1/4, an angler p = 1/5, Geo(0.125) given, electric cars
# 4 %, E(X) given -> P(X = 4)); here p is not given but counted from a SAMPLE SPACE: two fair dice rolled until the sum is 5 for the first time, p = 4/36
# = 1/9 -> E(X) = 9; options = the model's list: 1/p, p, q/p (the rolls before the first success, 8), 1/q (9/8)
Q('f11q46', U7[1], 'medium',
  r"يُلقي أحمد حجري نرد منتظمين معًا مرّة تلو الأخرى، ويتوقّف عندما يكون مجموع العددين الظاهرين $5$ أوّل مرّة. إذا دلّ المتغيّر العشوائي $X$ على عدد مرّات الإلقاء (بما فيها المرّة الأخيرة)، فإنّ التوقّع للمتغيّر العشوائي $X$ هو:",
  [O('9', 9), O(r'\frac{1}{9}', R(1, 9)), O('8', 8), O(r'\frac{9}{8}', R(9, 8))],
  r"النواتج التي مجموعها $5$: $(1,4),\ (2,3),\ (3,2),\ (4,1)$ من $36$ ناتجًا، فـ $p=\dfrac{4}{36}=\dfrac19$ ، و $X\sim Geo\left(\frac19\right)$" "\n"
  r"$E(X)=\dfrac1p=9$",
  truth=lambda: 1/R(sum(1 for i_ in range(1, 7) for j_ in range(1, 7) if i_ + j_ == 5), 36), tag='التوزيع الهندسي: التوقع والاحتمال'),
# [B4] 2025s #22: E(X) and p given -> Var(X) (form 3, use 3 of 5); here B(n, 0.2) with E(X) = 8 (n = 40; published:
# B(n, 0.4) with E = 10, B(n, 0.1) with E = 3); options = the grid of u7e5q2: E(1 - p) (right), E p (p used for 1 - p),
# p(1 - p) (n forgotten), n(1 - p) (p forgotten)
Q('f11q47', U7[1], 'medium',
  r"إذا كان: $X\sim B(n,\,0.2)$ ، وكان: $E(X)=8$ ، فإنّ التباين للمتغيّر العشوائي $X$ هو:",
  [D('6.4'), D('1.6'), D('0.16'), O('32', 32)],
  r"$E(X)=np=0.2n=8 \Rightarrow n=40$" "\n" r"$\text{Var}(X)=np(1-p)=40\times0.2\times0.8=6.4$",
  truth=lambda: (lambda n_: n_*R(2, 10)*R(8, 10))(solve(Eq(nn11*R(2, 10), 8), nn11)[0]), tag='توزيع ذي الحدين: التوقع والتباين'),
# [N4] 2026r #23: a shaded area under the standard normal curve, the two P(Z < z) values given in the stem; use 2: the
# two tails shaded (Z < -0.82 and Z > 1.28; f8q48: Z < -1.15 and Z > 0.64; paper 13 takes the region between); options
# = the 2x2 grid of u7e4q10: the negative bound handled by symmetry or taken as positive x the value or its complement
Q('f11q48', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P(Z<0.82)=0.7939$ ، و $P(Z<1.28)=0.8997$ ، فإنّ مساحة المنطقة المُظلَّلة أسفل منحنى التوزيع الطبيعي المعياري المُبيَّنة في الشكل الآتي هي:",
  [D('0.3064'), D('0.6936'), D('0.8942'), D('0.1058')],
  r"المنطقة المُظلَّلة طرفان: $P(Z<-0.82)+P(Z>1.28)=\big(1-0.7939\big)+\big(1-0.8997\big)=0.2061+0.1003=0.3064$",
  truth=(1 - Ph(R(82, 100))) + (1 - Ph(R(128, 100))),
  figure=figure('f11q48', bell([(-3.6, -0.82), (1.28, 3.6)], [-0.82, 1.28]), 4.0, 2.4), tag='التوزيع الطبيعي: مساحة من الشكل'),
# [n28-49] NEW idea (not in papers 1-10; first form f28q49): comparing two values from two different normal distributions by their standard (z) scores;
# source: the 2008 book, the standard normal distribution (z-scores compare values of different distributions; old-curriculum essays), as f28q49;
# template 2023s #25 / 2024 #24 (a z-score from N(mu, sigma^2) with the variance in the stem): here TIMES, where the lower value is the better one:
# assembling a chair in 30.4 min in N(34, 9) (z = -1.2) and a wardrobe in 78 min in N(85, 25) (z = -1.4) -> the wardrobe's worker, the smaller z
# (f28q49: two marks, the larger z is better); no table needed; options = 2x2 grid: the worker with the smaller z (right) or the larger z (the rule
# for marks carried over) x z computed with sigma or with the variance sigma^2 (-0.4, -0.28)
IndexQ('f11q49', U7[2], 'medium',
  r"يعمل أحمد وسامر في أحد مصانع الأثاث؛ ركّب أحمد كرسيًّا في $30.4$ دقيقة، وركّب سامر خزانة في $78$ دقيقة. إذا كانت أزمنة تركيب الكراسي لدى عمّال المصنع تتبع التوزيع الطبيعي $N(34,\,9)$ ، وأزمنة تركيب الخزائن تتبع التوزيع الطبيعي $N(85,\,25)$ ، فإنّ العامل الذي كان أداؤه أفضل مقارنةً بزملائه، والقيمة المعيارية لزمنه، هما:",
  [T(r'سامر ، $z=-1.4$', ('samer', -R(7, 5))), T(r'أحمد ، $z=-1.2$', ('ahmad', -R(6, 5))),
   T(r'أحمد ، $z=-0.4$', ('ahmad', -R(2, 5))), T(r'سامر ، $z=-0.28$', ('samer', -R(7, 25)))],
  r"أحمد: $\sigma=\sqrt9=3$ ، $z=\dfrac{30.4-34}{3}=-1.2$ ؛ سامر: $\sigma=\sqrt{25}=5$ ، $z=\dfrac{78-85}{5}=-1.4$" "\n"
  r"الزمن الأقل يعني أداءً أفضل، فالأفضل نسبيًّا صاحب القيمة المعيارية الأصغر: $-1.4<-1.2$ ، إذن سامر، و $z=-1.4$",
  truth=lambda vals: (lambda za_, zs_: only(vals, lambda v_: v_ == (('samer', zs_) if zs_ < za_ else ('ahmad', za_))))(
      (R(304, 10) - 34)/sqrt(9), R(78 - 85)/sqrt(25)),
  tag='التوزيع الطبيعي: المقارنة بالقيم المعيارية'),
# [n22-50] NEW idea (not in papers 1-10; first form f22q50): mu and sigma from two given tail percentages, two equations mu + z sigma = x; source: the
# essays of 2023-2025 ("mu and sigma from two tails", section 7 of the semester-2 analysis) and the unit bank's idea (u7e3q11), as f22q50; template 2026
# #50 (a percentage read with the table): here typing speeds, 6.68 % below 42 and 15.87 % above 52 words a minute -> z = -1.5 and 1 -> mu - 1.5 sigma =
# 42, mu + sigma = 52 -> sigma = 4, mu = 48, and the whole DISTRIBUTION is asked, N(48, 16) (f22q50: z = -0.5 and 1.5, mu asked); the only table item
# of this paper, so the table is in the stem; options = 2x2 grid: the two z values matched to the right tails or swapped (mu - sigma = 42, mu + 1.5 sigma
# = 52: mu = 46) x the second parameter sigma^2 or sigma
IndexQ('f11q50', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي $X$ على سرعة الطباعة (بعدد الكلمات في الدقيقة) لدى موظّفي إحدى الشركات. إذا كانت سرعة $6.68\%$ من الموظّفين تقلّ عن $42$ كلمة في الدقيقة، وسرعة $15.87\%$ منهم تزيد على $52$ كلمة في الدقيقة، فإنّ التوزيع الطبيعي الذي يتبعه $X$ هو:" + ztable(*ZS50_11),
  [T(r'$X\sim N(48,\,16)$', (48, 16)), T(r'$X\sim N(46,\,16)$', (46, 16)), T(r'$X\sim N(48,\,4)$', (48, 4)), T(r'$X\sim N(46,\,4)$', (46, 4))],
  r"$P(Z<z_1)=0.0668 \Rightarrow P(Z<-z_1)=0.9332 \Rightarrow z_1=-1.5$ ، و $P(Z<z_2)=1-0.1587=0.8413 \Rightarrow z_2=1$" "\n"
  r"$\mu-1.5\sigma=42$ ، $\mu+\sigma=52$ ، وبالطرح: $2.5\sigma=10 \Rightarrow \sigma=4$ ، إذن $\mu=52-4=48$ ، و $\sigma^2=16$",
  truth=lambda vals: (lambda z1_, z2_: (lambda s_: only(vals, lambda v_: v_ == (s_[mu11], s_[sg11]**2)))(
      solve([mu11 + z1_*sg11 - 42, mu11 + z2_*sg11 - 52], [mu11, sg11], dict=True)[0]))(
      -zclosest(1 - R(668, 10000), ZS50_11), zclosest(1 - R(1587, 10000), ZS50_11)),
  tag='التوزيع الطبيعي: إيجاد الوسط والانحراف'),
]
