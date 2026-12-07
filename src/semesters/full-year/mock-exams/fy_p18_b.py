"""Full-year mock paper 18, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap18 = Symbol('a', positive=True)
k18 = Symbol('k', positive=True)
mu18 = Symbol('mu', positive=True)
pp18 = Symbol('p', positive=True)
n18, c18, s18 = Symbol('n'), Symbol('c'), Symbol('s')
c30_18 = Symbol('c')                                                    # item 30: a sample f(x) = 3 + c x^2 (f(0) = 3), c from the given integral
rate32_18 = -R(2, 5)*exp(-R(2, 5)*t)/(1 + exp(-R(2, 5)*t))**2
TZ42_18 = plane_pts((0, 0), (3.6, 0), (0.9, 1.9), {'A': 0, 'B': va, 'C': vb + va/2, 'D': vb, 'N': vb + va/4})   # item 42: AB = 2 DC, N the midpoint of DC


def fig_pow35_18(fig, ax):
    """item 35: the increasing curve f(x) = 2^x crossing the y-axis (arrowheads at both ends), the region under it from x = 0 to x = a
    shaded; a is drawn schematically and only 0 and a are marked, so the figure does not give the answer away"""
    axes_style(ax, (-1.9, 2.7), (-0.45, 6.6), grid=False)
    xs = np.linspace(-1.75, 2.55, 400)
    ys = 2.0**xs
    ax.plot(xs, ys, color='#1f5fbf', lw=1.8)
    for i_, j_ in ((5, 0), (-6, -1)):
        ax.annotate('', xy=(xs[j_], ys[j_]), xytext=(xs[i_], ys[i_]),
                    arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.4, mutation_scale=12))
    a_ = 1.7
    xr = np.linspace(0, a_, 200)
    ax.fill_between(xr, 2.0**xr, 0*xr, color='#9cc3ef', alpha=0.85)
    ax.plot([a_, a_], [0, 2.0**a_], color='#444', lw=1)
    ax.set_xticks([a_]); ax.set_xticklabels(['$a$'])
    ax.set_yticks([])
    ax.text(-0.08, -0.12, '$0$', ha='right', va='top', fontsize=11)
    ax.text(-1.75, 2.3, r'$f(x)=2^{x}$', color='#1f5fbf', fontsize=12)

B18 = [
# ---------------- unit 5
# [x3] 2025s #1: integral of 3 sqrt(x) - 2^(-x); here 5 times the cube root of x^2 minus 8^(-x) (published roots: sqrt x,
# the fourth root of x, sqrt(x^3), the cube root of x; bases 2, 3, 4, 7); options = the model's grid: 5 divided by the
# new exponent 5/3 (3) or multiplied by it (25/3) x the sign of the exponential term (the chain factor -1 of -x dropped)
Q('f18q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'5\sqrt[3]{x^{2}}-8^{-x}', 5*(x**2)**R(1, 3) - 8**(-x))),
  [A(r'3\sqrt[3]{x^{5}}+\frac{8^{-x}}{\ln 8}+C', 3*(x**5)**R(1, 3) + 8**(-x)/log(8)),
   A(r'3\sqrt[3]{x^{5}}-\frac{8^{-x}}{\ln 8}+C', 3*(x**5)**R(1, 3) - 8**(-x)/log(8)),
   A(r'\frac{25}{3}\sqrt[3]{x^{5}}+\frac{8^{-x}}{\ln 8}+C', R(25, 3)*(x**5)**R(1, 3) + 8**(-x)/log(8)),
   A(r'\frac{25}{3}\sqrt[3]{x^{5}}-\frac{8^{-x}}{\ln 8}+C', R(25, 3)*(x**5)**R(1, 3) - 8**(-x)/log(8))],
  r"$\displaystyle\int5x^{\frac23}dx=5\cdot\frac{x^{\frac53}}{\frac53}=3x^{\frac53}=3\sqrt[3]{x^5}$ ، و $\displaystyle\int-8^{-x}dx=-\frac{8^{-x}}{-\ln8}=\frac{8^{-x}}{\ln8}$" "\n"
  r"الناتج: $3\sqrt[3]{x^5}+\dfrac{8^{-x}}{\ln8}+C$",
  truth=5*(x**2)**R(1, 3) - 8**(-x), tag='تكامل الاقتران الأسي'),
# [i4] 2023s #3: tan^2 2x - sec^2 2x collapses to -1; here the same pair with one more term, 2x + tan^2 5x - sec^2 5x
# (published: tan^2 2x, tan^2(x/2), cot^2(x/3), cot^2 4x, all without another term); options = the model's: x^2 - x,
# x^2 + x (identity with the wrong sign), x^2 + x - (2/5)tan 5x (tan^2 = 1 - sec^2), x^2 - x + (2/5)tan 5x (the minus
# before sec^2 ignored)
Q('f18q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'2x+\tan^{2}5x-\sec^{2}5x', 2*x + tan(5*x)**2 - sec(5*x)**2)),
  [A(r'x^{2}-x+C', x**2 - x), A(r'x^{2}+x+C', x**2 + x),
   A(r'x^{2}+x-\frac{2}{5}\tan 5x+C', x**2 + x - R(2, 5)*tan(5*x)), A(r'x^{2}-x+\frac{2}{5}\tan 5x+C', x**2 - x + R(2, 5)*tan(5*x))],
  r"$\tan^2 5x=\sec^2 5x-1$ ، إذن $\tan^2 5x-\sec^2 5x=-1$ ، والمكامَل $2x-1$" "\n"
  r"$\displaystyle\int(2x-1)\,dx=x^2-x+C$",
  truth=2*x + tan(5*x)**2 - sec(5*x)**2, tag='تكامل باستعمال متطابقات فيثاغورس'),
# [g1] 2026r #4: 6/(2x + 2) on [0, 1] -> 3 ln 2 (the lower limit gives ln 2, not ln 1 = 0); here 10/(5x + 3) on [0, 3]
# -> 2(ln 18 - ln 3) = 2 ln 6 (published: 6/(2x + 5), 8/(2x - 1), 12/(3x + 3)); options = k ln m: the lower limit
# dropped (2 ln 18), ln 18 - ln 3 taken as ln 15, the chain factor 5 multiplied (50 ln 6)
Q('f18q28', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{0}^{3}«0»\,dx$ هي:", (r'\frac{10}{5x+3}', 10/(5*x + 3))),
  [O(r'2\ln 6', 2*log(6)), O(r'2\ln 18', 2*log(18)), O(r'2\ln 15', 2*log(15)), O(r'50\ln 6', 50*log(6))],
  r"$\displaystyle\int\frac{10}{5x+3}dx=\frac{10}{5}\ln|5x+3|=2\ln|5x+3|$" "\n"
  r"$\big[2\ln(5x+3)\big]_0^3=2\ln18-2\ln3=2\ln\dfrac{18}{3}=2\ln6$",
  truth=ig(10/(5*x + 3), (x, 0, 3)), tag='التكامل المحدود: ناتج لوغاريتمي'),
# [m1] 2026 #30: total distance for v = 4 sin t on [0, 2pi] (two equal arches, displacement 0); use 1 (two arches; f12q28
# is the one-zero use): v = pi sin(pi t) on [0, 2] (the factor pi inside the sine; published: sin t, cos t, sin 2t, sin 3t,
# sin(t/2), cos(t/2), cos(t/3), cos 3t); options = a list of nameable slips: the displacement (0), one arch only (2),
# the chain factor pi not divided (-pi cos(pi t): 4 pi)
Q('f18q29', U5[1], 'medium',
  F(r"إذا تحرّك جُسيم في مسار مستقيم، وكانت سرعته تُعطى بالاقتران: $v(t)=«0»$ ، حيث $v$ سرعته بالمتر لكل ثانية، و $t$ الزمن بالثواني، فإنّ المسافة الكلية بالأمتار التي قطعها الجُسيم في الفترة $[0,\,2]$ هي:", (r'\pi\sin(\pi t)', pi*sin(pi*t))),
  [O('4', 4), O('0', 0), O('2', 2), O(r'4\pi', 4*pi)],
  r"$v=0$ عندما $\sin(\pi t)=0$ ، أي عند $t=1$ داخل الفترة، و $\displaystyle\int\pi\sin(\pi t)\,dt=-\cos(\pi t)$" "\n"
  r"المسافة: $\displaystyle\left|\int_0^1v\,dt\right|+\left|\int_1^2v\,dt\right|=|1+1|+|-1-1|=2+2=4$",
  truth=num(Integral(Abs(pi*sin(pi*t)), (t, 0, 2))), tag='الحركة: المسافة الكلية من السرعة'),
# [n28-30] NEW idea (not in papers 1-10; first form f28q30): the fundamental theorem alone with given values of f, the integral of f'(x)
# from a to b is f(b) - f(a), inside a combination f'(x) + m; source: the 2008 book (the definite integral, the fundamental theorem) and the
# old-curriculum items with given values, as f28q30; template 2023s #11 (an integral from given values of f): here the REVERSE question, the
# integral and f(0) = 3 given and f(4) asked: (f(4) - 3) + 4 = 9 -> f(4) = 8 (f28q30: the value of the integral of 2f'(x) - 3 from f(1), f(4));
# options = 2x2 grid: f(4) - f(0) or the reversed f(0) - f(4) (-2) x the constant 1 integrated (4) or left as 1 (11)
Q('f18q30', U5[1], 'easy',
  r"إذا كان: $f(0)=3$ ، و $\displaystyle\int_{0}^{4}\big(f'(x)+1\big)\,dx=9$ ، حيث $f'$ اقتران متصل، فإنّ قيمة $f(4)$ هي:",
  [O('8', 8), O('-2', -2), O('11', 11), O('-5', -5)],
  r"$\displaystyle\int_0^4\big(f'(x)+1\big)\,dx=\big[f(x)\big]_0^4+\big[x\big]_0^4=\big(f(4)-f(0)\big)+4$" "\n"
  r"$f(4)-3+4=9 \Rightarrow f(4)=8$",
  truth=lambda: (lambda c_: (3 + c_*x**2).subs(x, 4))(solve(ig(diff(3 + c30_18*x**2, x) + 1, (x, 0, 4)) - 9, c30_18)[0]),
  tag='خصائص التكامل المحدود'),
# [l1] 2023 #7: (ln x)^4 / x -> (1/5)(ln x)^5 by u = ln x; every power 2-6 is published with ln x, so here ln 5x:
# (ln 5x)^3 / x (u = ln 5x, du = dx/x: the 5 cancels in the derivative); options = 2x2 grid: divided by the new power 4
# or by the old one 3 x the 5 kept out of du or divided (du taken as 5 dx/x)
Q('f18q31', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{(\ln 5x)^{3}}{x}', log(5*x)**3/x)),
  [A(r'\frac{1}{4}(\ln 5x)^{4}+C', log(5*x)**4/4), A(r'\frac{1}{3}(\ln 5x)^{4}+C', log(5*x)**4/3),
   A(r'\frac{1}{20}(\ln 5x)^{4}+C', log(5*x)**4/20), A(r'\frac{1}{15}(\ln 5x)^{4}+C', log(5*x)**4/15)],
  r"$u=\ln5x \Rightarrow du=\dfrac{5}{5x}\,dx=\dfrac1x\,dx$" "\n"
  r"$\displaystyle\int u^3\,du=\frac{u^4}{4}+C=\frac14(\ln5x)^4+C$",
  truth=log(5*x)**3/x, tag='التكامل بالتعويض: لوغاريتمات'),
# [k2] 2025s #9: a quantity from its rate -k e^(-kt)/(1 + e^(-kt))^2 and its initial value (drug concentration); here
# the length of a metal rod cooling after it leaves a furnace, k = 0.4, L(0) = 100.5 cm (published: a river level,
# water in a tank, newspaper subscribers); options = the grid of f6q32: the sign of the fraction x the constant found
# from L(0) (with 1/(1 + e^0) = 1/2) or taken as the initial value
IndexQ('f18q32', U5[2], 'hard',
  F(r"يُمثّل الاقتران $L(t)$ طول قضيب فلزّي (بالسنتيمتر) بعد $t$ دقيقة من إخراجه من فرن. إذا كان طول القضيب لحظة إخراجه من الفرن $100.5\ \text{cm}$ ، وأخذ يتغيّر بمعدّل $L'(t)=«0»$ ، فإنّ قاعدة الاقتران $L(t)$ هي:", (r'\frac{-0.4\,e^{-0.4t}}{(1+e^{-0.4t})^{2}}', rate32_18)),
  [O(r'L(t)=\frac{-1}{1+e^{-0.4t}}+101', -1/(1 + exp(-R(2, 5)*t)) + 101, 'eq'), O(r'L(t)=\frac{1}{1+e^{-0.4t}}+100', 1/(1 + exp(-R(2, 5)*t)) + 100, 'eq'),
   O(r'L(t)=\frac{-1}{1+e^{-0.4t}}+100.5', -1/(1 + exp(-R(2, 5)*t)) + R(201, 2), 'eq'), O(r'L(t)=\frac{1}{1+e^{-0.4t}}+100.5', 1/(1 + exp(-R(2, 5)*t)) + R(201, 2), 'eq')],
  r"$u=1+e^{-0.4t} \Rightarrow du=-0.4e^{-0.4t}\,dt$ ، إذن $\displaystyle\int\frac{du}{u^2}=-\frac1u+C$ ، أي $L(t)=\dfrac{-1}{1+e^{-0.4t}}+C$" "\n"
  r"$L(0)=-\dfrac12+C=100.5 \Rightarrow C=101$",
  truth=lambda vals: only(vals, lambda L_: ode_t_ok(L_, rate32_18, 0, R(201, 2))), tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [f4] 2025 #2: improper rational function, one-step division x + c/(x - a); second use (f15q33 is the cubic of 2026r #3):
# a quadratic whose first two terms are 2x(x - 5): (2x^2 - 10x + 3)/(x - 5) = 2x + 3/(x - 5) (published divisors: x - 4,
# x - 3, x + 1, x + 2, x + 3); options = the model's grid: x^2 vs 2x^2 (the power rule not divided) x sign of the ln term
Q('f18q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2x^{2}-10x+3}{x-5}', (2*x**2 - 10*x + 3)/(x - 5))),
  [A(r'x^{2}+3\ln|x-5|+C', x**2 + 3*log(x - 5)), A(r'x^{2}-3\ln|x-5|+C', x**2 - 3*log(x - 5)),
   A(r'2x^{2}+3\ln|x-5|+C', 2*x**2 + 3*log(x - 5)), A(r'2x^{2}-3\ln|x-5|+C', 2*x**2 - 3*log(x - 5))],
  r"$2x^2-10x+3=2x(x-5)+3$ ، إذن $\dfrac{2x^2-10x+3}{x-5}=2x+\dfrac{3}{x-5}$" "\n"
  r"$\displaystyle\int\left(2x+\frac{3}{x-5}\right)dx=x^2+3\ln|x-5|+C$",
  truth=(2*x**2 - 10*x + 3)/(x - 5), tag='التكامل بالكسور الجزئية: كسر غير فعلي'),
# [h6] 2023 #11: the integral from 0 to 1 of x 4^x by parts; bases 2, 3, 4, 5 and 10 are published, so here the base e
# with a chain factor: x e^(4x) on [0, 1] (v = e^(4x)/4, the second part e^(4x)/16; x e^(2x) and x e^(3x) are used by
# other patterns); options = the model's grid: sign of the second part x the lower-limit term e^0/16 = 1/16 kept or forgotten
Q('f18q34', U5[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'x\,e^{4x}', x*exp(4*x))),
  [O(r'\frac{3e^{4}+1}{16}', (3*E**4 + 1)/16), O(r'\frac{5e^{4}-1}{16}', (5*E**4 - 1)/16),
   O(r'\frac{3e^{4}}{16}', 3*E**4/16), O(r'\frac{5e^{4}}{16}', 5*E**4/16)],
  r"بالأجزاء: $u=x$ ، $dv=e^{4x}dx \Rightarrow v=\dfrac{e^{4x}}{4}$: $\displaystyle\int xe^{4x}dx=\frac{xe^{4x}}{4}-\frac{e^{4x}}{16}$" "\n"
  r"$\left[\dfrac{xe^{4x}}{4}-\dfrac{e^{4x}}{16}\right]_0^1=\left(\dfrac{e^4}{4}-\dfrac{e^4}{16}\right)-\left(0-\dfrac{1}{16}\right)=\dfrac{3e^4+1}{16}$",
  truth=ig(x*exp(4*x), (x, 0, 1)), tag='التكامل المحدود بالأجزاء'),
# [n21-36] NEW idea (not in papers 1-10; first form f21q36): an unknown limit from an area under an exponential curve (papers 1-20 ask
# it only for k/x and k/(x + c)); source: old-curriculum candidates (semester-2 ANALYSIS section 10, sources 3: an unknown limit from an
# area), as f21q36; template 2026 #35 / 2026r #6 (the shaded area under 4/x from 1 to a equals 12 -> a = e^3; the figure): here a base
# OTHER than e, the shaded area under 2^x from 0 to a equals 7/ln 2 -> (2^a - 1)/ln 2 = 7/ln 2 -> 2^a = 8 -> a = 3 (f21q36: e^(2x), area 4,
# stem only; 3/ln 2 avoided: it is the integral of 2^x on [0, 2] inside u5e6q10); options = 2x2 grid: the lower value 2^0 = 1 subtracted or
# forgotten (2^a = 7: ln 7/ln 2) x 2^a = 8 solved in base 2 or with ln as if the base were e (ln 8; both: ln 7)
Q('f18q35', U5[5], 'medium',
  F(r"يُبيّن الشكل الآتي مُنحنى الاقتران: $f(x)=«0»$ . إذا كانت مساحة المنطقة المُظلَّلة تساوي $\frac{7}{\ln 2}$ وحدة مربعة، حيث $a>0$ ، فإنّ قيمة الثابت $a$ هي:", (r'2^{x}', 2**x)),
  [O('3', 3), O(r'\ln 8', log(8)), O(r'\frac{\ln 7}{\ln 2}', log(7)/log(2)), O(r'\ln 7', log(7))],
  r"$\displaystyle\int_0^a2^x\,dx=\left[\frac{2^x}{\ln2}\right]_0^a=\frac{2^a}{\ln2}-\frac{2^0}{\ln2}=\frac{2^a-1}{\ln2}$" "\n"
  r"$\dfrac{2^a-1}{\ln2}=\dfrac{7}{\ln2} \Rightarrow 2^a-1=7 \Rightarrow 2^a=8=2^3 \Rightarrow a=3$",
  truth=lambda: solve(ig(2**x, (x, 0, ap18)) - 7/log(2), ap18)[0],
  figure=figure('f18q35', fig_pow35_18, 3.8, 2.8),
  tag='المساحة: إيجاد ثابت'),
# [a2] 2024s #8: the area under k/(x + 3) on [0, 9] equals ln 16 -> k = 2 (the rule printed on the figure only); use 1:
# k/(x + 16) on [0, 16] and ln 8 -> k ln 2 = 3 ln 2 (the ratio 32 : 16 = 2; published ratios 3, 4, 5, 9 and divisors
# x + 1, 2, 3, 4, 5, 8, 9); options = k and its reciprocal (the ratio of logarithms inverted) x the lower limit k ln 16
# subtracted or forgotten (k ln 32 = ln 8: 3/5)
Q('f18q36', U5[5], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كانت مساحة المنطقة المُظلَّلة تساوي $«0»$ وحدة مربعة، فإنّ قيمة الثابت $k$ هي:", (r'\ln 8', log(8))),
  [O('3', 3), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{3}{5}', R(3, 5)), O(r'\frac{5}{3}', R(5, 3))],
  r"$\displaystyle\int_0^{16}\frac{k}{x+16}\,dx=k\big[\ln(x+16)\big]_0^{16}=k(\ln32-\ln16)=k\ln2$" "\n"
  r"$k\ln2=\ln8=3\ln2 \Rightarrow k=3$",
  truth=lambda: solve(ig(k18/(x + 16), (x, 0, 16)) - log(8), k18)[0],
  figure=figure('f18q36', shaded(3/(x + 16), 0, 16, (-1.8, 19.6), (-0.02, 0.235), {0: '$0$', 16: '$16$'}, (5.6, 0.19, r'$f(x)=\frac{k}{x+16}$')), 3.8, 2.8),
  tag='المساحة: إيجاد ثابت'),
# [e5] 2024 #13: dy/dx = e^(x + y) through (0, 0) -> e^(-y) = 2 - e^x; here e^(x/2 + y) (a fractional chain factor on the
# x side: the integral of e^(x/2) is 2e^(x/2); published: x + 2y, 2x + y, 2x - y, x - 3y); options = 2x2 grid: the factor
# 2 multiplied or 1/2 (divided the wrong way) x the minus of the integral of e^(-y) kept or lost; all four pass through
# (0, 0), so only the equation decides (the model's trap)
IndexQ('f18q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ ، الذي يُحقّق النقطة $(0,\,0)$ ، هو:", (r'e^{\frac{x}{2}+y}', exp(x/2 + y))),
  [O(r'e^{-y}=3-2e^{\frac{x}{2}}', exp(-y) - 3 + 2*exp(x/2), 'rel'), O(r'e^{-y}=2e^{\frac{x}{2}}-1', exp(-y) - 2*exp(x/2) + 1, 'rel'),
   O(r'2e^{-y}=3-e^{\frac{x}{2}}', 2*exp(-y) - 3 + exp(x/2), 'rel'), O(r'2e^{-y}=e^{\frac{x}{2}}+1', 2*exp(-y) - exp(x/2) - 1, 'rel')],
  r"$\dfrac{dy}{dx}=e^{\frac x2}e^{y} \Rightarrow e^{-y}dy=e^{\frac x2}dx \Rightarrow -e^{-y}=2e^{\frac x2}+C$" "\n"
  r"عند $(0,\,0)$: $-1=2+C \Rightarrow C=-3$ ، إذن $-e^{-y}=2e^{\frac x2}-3$ ، أي $e^{-y}=3-2e^{\frac x2}$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, exp(x/2 + y), 0, 0)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v1a] 2024 #17: the position vector of the midpoint of a segment whose ends are given with i, j, k; here the ends are
# given as points P and Q (published: OC, OD and OA, OB with i, j, k); options = the model's grid: sum or difference
# (Q - P) x halved or not
Q('f18q38', U6[1], 'easy',
  r"إذا كانت: $P(-3,\,7,\,2)$ ، $Q(5,\,-1,\,4)$ ، وكانت $M$ نقطة منتصف $\overline{PQ}$ ، فإنّ متجه الموقع للنقطة $M$ هو:",
  [ijk_opt(1, 3, 3), ijk_opt(2, 6, 6), ijk_opt(4, -4, 1), ijk_opt(8, -8, 2)],
  r"$M\left(\dfrac{-3+5}{2},\ \dfrac{7-1}{2},\ \dfrac{2+4}{2}\right)=(1,\,3,\,3)$ ، إذن $\overrightarrow{OM}=\hat{i}+3\hat{j}+3\hat{k}$",
  truth=T3((V(-3, 7, 2) + V(5, -1, 4))/2), tag='المتجهات: منتصف قطعة مستقيمة'),
# [v2a] 2026 #42: collinear points, AB (with the unknown) and AC given; use 2: the unknown inside AC, in its last component
# (published inside AC: the first and the middle component; f15q39 has it in the last component of PQ), AC = 4 AB;
# options as the model: the right value (7), the constant moved with the wrong sign (17), a + 5 matched with AC's
# first component (3), the ratio forgotten (AC = AB: -2)
Q('f18q39', U6[1], 'medium',
  r"إذا كانت $A,\ B,\ C$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{AB}=\langle 2,\,-1,\,3\rangle$ ، و $\overrightarrow{AC}=\langle 8,\,-4,\,a+5\rangle$ ، فإنّ قيمة $a$ التي تجعل النقاط $A,\ B,\ C$ تقع على استقامة واحدة هي:",
  [O('7', 7), O('17', 17), O('3', 3), O('-2', -2)],
  r"$\overrightarrow{AC}=k\,\overrightarrow{AB}$: من المركبة الأولى $8=2k \Rightarrow k=4$ (ومن الثانية $-4=-1\times4$ ✔)" "\n"
  r"المركبة الثالثة: $a+5=3k=12 \Rightarrow a=7$",
  truth=lambda: solve(list(V(8, -4, a + 5).cross(V(2, -1, 3))), a)[a], tag='النقاط على استقامة واحدة'),
# [v9] 2024 #18 / 2026r #14: the vector of a given magnitude; use 2: opposite to v, given with i, j, k, here |v| = 3 and
# the magnitude 15 (published opposite: |v| = 7 and 13, scale 2; same direction: |v| = 7, 9, 11); options = the grid of
# f6q42: scaled (-5v) vs the unit vector (stopped early) x opposite vs same direction
Q('f18q40', U6[1], 'medium',
  r"المتجه الذي مقداره $15$ وحدة، وفي عكس اتجاه المتجه $\vec{\mathbf{v}}=2\hat{i}+\hat{j}-2\hat{k}$ ، هو:",
  [ijk_opt(-10, -5, 10), ijk_opt(10, 5, -10), ijk_opt(-R(2, 3), -R(1, 3), R(2, 3)), ijk_opt(R(2, 3), R(1, 3), -R(2, 3))],
  r"$|\vec{\mathbf{v}}|=\sqrt{4+1+4}=3$ ، ومتجه الوحدة في عكس اتجاهه $-\dfrac{\vec{\mathbf{v}}}{3}$" "\n"
  r"المتجه المطلوب: $15\cdot\left(-\dfrac{\vec{\mathbf{v}}}{3}\right)=-5\vec{\mathbf{v}}=-10\hat{i}-5\hat{j}+10\hat{k}$",
  truth=T3(-15*V(2, 1, -2)/V(2, 1, -2).norm()), tag='متجه بمقدار معلوم في اتجاه معلوم'),
# [v14a] 2026 #41: cuboid in the ministry's drawing, vertex B given; use 1: the midpoint of a segment joining two vertices,
# here the diagonal BE of the front face x = 6 (published midpoints: GA, AC, CF; f12q42 is the vector AF); options = one
# vertex misread each time (E read as O: the centre (3, 1, 2); E read as A: (6, 1, 4); E read as F: (6, 2, 2))
Q('f18q41', U6[1], 'medium',
  r"في متوازي المستطيلات الآتي، إذا كانت إحداثيات الرأس $B$ هي: $(6,\,2,\,4)$ ، فإنّ إحداثيات نقطة منتصف $\overline{BE}$ هي:",
  [pt_opt(6, 1, 2), pt_opt(3, 1, 2), pt_opt(6, 1, 4), pt_opt(6, 2, 2)],
  r"من الشكل: $E(6,\,0,\,0)$ (على المحور $x$ تحت $A$)" "\n"
  r"منتصف $\overline{BE}$: $\left(\dfrac{6+6}{2},\ \dfrac{2+0}{2},\ \dfrac{4+0}{2}\right)=(6,\,1,\,2)$",
  truth=T3((V(6, 2, 4) + V(6, 0, 0))/2), figure=figure('f18q41', iso_box(6, 2, 4), 3.6, 3.2), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [n21-39] NEW idea (not in papers 1-10; first form f21q39): vectors in a TRAPEZIUM, the parallel sides in a given ratio (parallel vectors
# in the same direction are multiples of each other); source: the 2008 book (vectors in geometric figures, parallel vectors) and its
# exercises on trapezia, as f21q39; template 2024 #14 (triangle OAB, D the midpoint of AB -> OD = (1/2)(a + b)): here the LONGER side is
# AB = 2 DC, so DC = (1/2)a, and N is the midpoint of the parallel side DC (not of a leg): AN = AD + DN = b + (1/2)(1/2)a = (1/4)a + b
# (f21q39: DC = 3 AB, M the midpoint of the leg BC); options = 2x2 grid: DC = (1/2)a or the ratio inverted (DC = 2a) x DN halved or
# DN taken as the whole DC ((1/2)a + b; both: 2a + b; inverted and halved: a + b)
Q('f18q42', U6[1], 'medium',
  r"في الشكل الآتي $ABCD$ شبه منحرف، فيه: $\overline{AB}\parallel\overline{DC}$ ، و $AB=2DC$. إذا كان: $\overrightarrow{AB}=\vec{\mathbf{a}}$ ، $\overrightarrow{AD}=\vec{\mathbf{b}}$ ، وكانت $N$ نقطة منتصف $\overline{DC}$ ، فإنّ $\overrightarrow{AN}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو:",
  [vopt(va/4 + vb), vopt(va + vb), vopt(va/2 + vb), vopt(2*va + vb)],
  r"$\overrightarrow{DC}$ يوازي $\overrightarrow{AB}$ وفي اتجاهه وطوله نصف طوله، فإنّ $\overrightarrow{DC}=\dfrac12\vec{\mathbf{a}}$" "\n"
  r"$N$ منتصف $\overline{DC}$: $\overrightarrow{DN}=\dfrac12\overrightarrow{DC}=\dfrac14\vec{\mathbf{a}}$ ، و $\overrightarrow{AN}=\overrightarrow{AD}+\overrightarrow{DN}=\vec{\mathbf{b}}+\dfrac14\vec{\mathbf{a}}$",
  truth=(lambda D_, C_: (D_ + C_)/2)(vb, vb + va/2),
  figure=figure('f18q42', poly_fig(TZ42_18, [('B', 'C'), ('D', 'C')],
                                   [('A', 'B', r'$\vec{\mathbf{a}}$', (-0.1, -0.36)), ('A', 'D', r'$\vec{\mathbf{b}}$', (-0.44, 0.0))],
                                   {'A': (-0.26, -0.12), 'B': (0.06, -0.12), 'C': (0.06, 0.06), 'D': (-0.26, 0.06), 'N': (-0.08, 0.1)},
                                   dashed=[('A', 'N')]), 3.6, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [L8] E (expected; essays: the point of intersection of two lines), template 2024 #19 (one coordinate equation gives the
# parameter at once): here l1 has a zero x-component (f10q43: l2 with a zero z-component), so x = 3 on it and 1 + s = 3
# gives s = 2 at once; options = 2x2 grid: s = 2 or the sign slip s = 4 (1 moved without its sign changed) x put in l2
# (right) or in l1 as t
Q('f18q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 3,\,-2,\,-2\rangle+t\langle 0,\,2,\,1\rangle$ معادلة متجهة للمستقيم $l_1$ ، وكانت: $\vec{\mathbf{r}}=\langle 1,\,6,\,-3\rangle+s\langle 1,\,-1,\,2\rangle$ معادلة متجهة للمستقيم $l_2$ ، وكان المستقيمان متقاطعين، فإنّ إحداثيات نقطة تقاطعهما هي:",
  [pt_opt(3, 4, 1), pt_opt(5, 2, 5), pt_opt(3, 2, 0), pt_opt(3, 6, 2)],
  r"على $l_1$ يكون $x=3$ دائمًا، فعند التقاطع: $1+s=3 \Rightarrow s=2$" "\n"
  r"النقطة على $l_2$: $(1+2,\ 6-2,\ -3+4)=(3,\,4,\,1)$ ، وهي على $l_1$ عند $t=3$: $(3,\ -2+6,\ -2+3)$ ✔",
  truth=lambda: (lambda s_: T3(V(3, -2, -2) + s_[t]*V(0, 2, 1)))(solve(list(V(3, -2, -2) + t*V(0, 2, 1) - V(1, 6, -3) - s18*V(1, -1, 2)), [t, s18], dict=True)[0]),
  tag='نقطة تقاطع مستقيمين'),
# [D1a] 2023 #19: perpendicular vectors, linear in the unknown; first use (<> notation; f11q44 has i, j, k with the unknown
# in the j component): the unknown alone in the last component of the second vector; options = right, the sign lost
# when moving -2 (2c = -2), a sign slip in one product ((-1)(6) taken as +6: c = -5), the third components equated (c = 2)
Q('f18q44', U6[3], 'easy',
  r"إذا كان المتجهان: $\vec{\mathbf{u}}=\langle 4,\,-1,\,2\rangle$ ، $\vec{\mathbf{v}}=\langle 1,\,6,\,c\rangle$ متعامدين، فإنّ قيمة الثابت $c$ هي:",
  [O('1', 1), O('-1', -1), O('-5', -5), O('2', 2)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=0$: $(4)(1)+(-1)(6)+(2)(c)=4-6+2c=2c-2=0 \Rightarrow c=1$",
  truth=lambda: solve(V(4, -1, 2).dot(V(1, 6, c18)), c18)[0], tag='التعامد وإيجاد ثوابت'),
# [D9] E (expected: the angle of a triangle from its vertices, essays 2023-2025), template 2025 #20 (the angle between two
# vectors): the angle KLM needs LK and LM (both starting at L); a 30-60-90 triangle with the right angle at K and the
# asked angle the 60-degree one (f2q45 asked the 30-degree one, n4q25 a 120-degree one); options = the right angle, the
# supplement (one vector reversed: KL with LM), the angle at K (pi/2) and the angle at M (pi/6): the vertex misread
Q('f18q45', U6[3], 'medium',
  r"إذا كانت: $K(1,\,0,\,2)$ ، $L(2,\,1,\,2)$ ، $M(2,\,-1,\,4)$ رؤوس المثلث $KLM$ ، فإنّ قياس الزاوية $KLM$ هو:",
  [O(r'\frac{\pi}{3}', pi/3), O(r'\frac{2\pi}{3}', 2*pi/3), O(r'\frac{\pi}{2}', pi/2), O(r'\frac{\pi}{6}', pi/6)],
  r"$\overrightarrow{LK}=\langle -1,\,-1,\,0\rangle$ ، $\overrightarrow{LM}=\langle 0,\,-2,\,2\rangle$ ، $\overrightarrow{LK}\cdot\overrightarrow{LM}=0+2+0=2$" "\n"
  r"$\cos\theta=\dfrac{2}{\sqrt2\times\sqrt8}=\dfrac24=\dfrac12 \Rightarrow \theta=\dfrac{\pi}{3}$",
  truth=ang(V(1, 0, 2) - V(2, 1, 2), V(2, -1, 4) - V(2, 1, 2)), tag='الزاوية بين متجهين: زاوية في مثلث'),
# ---------------- unit 7
# [G1] 2025s #21 / 2024s #21: repeated independent trials until the first success; use 2: a spinner (figure) with a named
# event, here 6 congruent sectors numbered 1-6 and a number greater than 4 (p = 1/3), P(X = 3) (published spinners ask
# E(X): 10 and 5 sectors; the die of f6q46 has p = 1/4); options = q^2 p, q p (X = 2), q^3 p (X = 4), q^2 (p forgotten)
Q('f18q46', U7[1], 'easy',
  r"يُمثّل الشكل الآتي قرصًا مُقسّمًا إلى $6$ قطاعات دائرية متطابقة. إذا أُدير مؤشّر القرص مرّة تلو الأخرى حتى يقف عند قطاع يحمل عددًا أكبر من $4$ أوّل مرّة، فإنّ احتمال أن يُدار المؤشّر $3$ مرّات بالضبط هو:",
  [O(r'\frac{4}{27}', R(4, 27)), O(r'\frac{2}{9}', R(2, 9)), O(r'\frac{8}{81}', R(8, 81)), O(r'\frac{4}{9}', R(4, 9))],
  r"العددان الأكبر من $4$ هما $5$ و $6$ ، إذن $p=\dfrac26=\dfrac13$ و $X\sim Geo\left(\frac13\right)$" "\n"
  r"$P(X=3)=\left(\dfrac23\right)^2\left(\dfrac13\right)=\dfrac{4}{27}$",
  truth=geo(R(1, 3), 3),
  figure=figure('f18q46', spinner_fig([str(i_) for i_ in range(1, 7)], pointer_deg=200), 2.6, 2.6),
  tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [n22-47] NEW idea (not in papers 1-10; first form f22q47): the number of trials n of a binomial variable from a given P(X = 0) = (1 - p)^n,
# then E(X); source: the 2008 book (binomial distribution, exercises) and the unit bank's idea (u7e3q4), as f22q47; template 2024 #22 (a
# parameter from a condition on the probabilities, then the mean): here in a context with decimals, parcels delivered the same day with
# p = 0.7 and P(none of the n) = 0.3^n = 0.027 -> n = 3 -> E(X) = 2.1 (f22q47: B(n, 1/4) and 81/256, no context); options = the list
# of f22q47: np (right), n(1 - p) (p and 1 - p swapped: 0.9), n itself (3), np(1 - p) (the variance: 0.63)
Q('f18q47', U7[1], 'medium',
  r"تُوصِل شركةٌ طرودًا، واحتمال أن يُسلَّم الطرد في اليوم نفسه $0.7$ بشكل مستقل عن غيره. إذا أرسلت الشركة $n$ من الطرود، وكان احتمال ألّا يُسلَّم أيٌّ منها في اليوم نفسه $0.027$ ، فإنّ العدد المتوقَّع للطرود التي تُسلَّم في اليوم نفسه هو:",
  [D('2.1'), D('0.9'), O('3', 3), D('0.63')],
  r"$X$: عدد الطرود التي تُسلَّم في اليوم نفسه، و $X\sim B(n,\,0.7)$" "\n"
  r"$P(X=0)=\binom n0(0.7)^0(0.3)^n=(0.3)^n=0.027=(0.3)^3 \Rightarrow n=3$" "\n"
  r"$E(X)=np=3\times0.7=2.1$",
  truth=(lambda n_: n_*R(7, 10))(next(k_ for k_ in range(1, 40) if R(3, 10)**k_ == R(27, 1000))),
  tag='توزيع ذي الحدين: التوقع والتباين'),
# [B4] 2024 #22: X ~ B(4, p), P(X = 1) = P(X = 2) -> p = 0.4, then the VARIANCE (0.96; options 0.4, 1.6, 0.96, 2.4); use 5
# (form 5), asked as the model asks it (f5q48 asked E(X)); the pair (1, 2) is in u7e4q5 and n5q27 and (0, 1) in f5q48,
# so here P(X = 2) = P(X = 3) with B(8, p): 28 q = 56 p -> p = 1/3; options = the model's list: npq, p, np, nq
Q('f18q48', U7[1], 'medium',
  r"إذا كان: $X\sim B(8,\,p)$ ، وكان: $P(X=2)=P(X=3)$ ، فإنّ التباين للمتغيّر العشوائي $X$ هو:",
  [O(r'\frac{16}{9}', R(16, 9)), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{8}{3}', R(8, 3)), O(r'\frac{16}{3}', R(16, 3))],
  r"$\binom82p^2(1-p)^6=\binom83p^3(1-p)^5 \Rightarrow 28(1-p)=56p \Rightarrow 1-p=2p \Rightarrow p=\dfrac13$" "\n"
  r"$\text{Var}(X)=np(1-p)=8\times\dfrac13\times\dfrac23=\dfrac{16}{9}$",
  truth=lambda: (lambda p_: 8*p_*(1 - p_))([s_ for s_ in solve(binom(8, pp18, 2) - binom(8, pp18, 3), pp18) if 0 < s_ < 1][0]),
  tag='توزيع ذي الحدين: معادلة احتمالين والتباين'),
# [N2] 2023s #24 / 2024 #23: the empirical rule with the curve figure and the note; use 4 (form 4): the number of items
# out of N expected OUTSIDE mu +- sigma (the daily sleep hours of 800 university students, 7 h and 0.5 h; f1q48 counted a
# band between mu + sigma and mu + 2 sigma); options = neighbouring band sums times 800: 32 % (right), 68 % (inside), 16 % (one side only), 5 %
# (outside mu +- 2 sigma)
Q('f18q49', U7[2], 'easy',
  r"تتوزّع ساعات النوم اليومية لـ $800$ طالب في إحدى الجامعات توزيعًا طبيعيًّا وسطه الحسابي $7\ \text{h}$ وانحرافه المعياري $0.5\ \text{h}$. العدد المتوقَّع للطلبة الذين تقلّ ساعات نومهم اليومية عن $6.5\ \text{h}$ أو تزيد على $7.5\ \text{h}$ هو:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O('256', 256), O('544', 544), O('128', 128), O('40', 40)],
  r"$6.5=7-0.5=\mu-\sigma$ ، و $7.5=7+0.5=\mu+\sigma$ ، والنسبة بينهما $68\%$ ، فالنسبة خارجهما $100\%-68\%=32\%$" "\n"
  r"العدد المتوقَّع: $0.32\times800=256$ طالبًا",
  truth=800*(1 - emp(-1, 1)), figure=figure('f18q49', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N8] 2024 #24: X ~ N(mu, mu^2), mu > 0, the z-score of x = 1 is 2 -> sigma = 1/3 (options 1/3, 1/2, 3, 2); use 2 (model
# for this use 2024 #24; the 2023s #25 table form is paper 20's): the standard deviation half the mean, N(mu, mu^2/4), and
# the z-score of x = 12 is 2 -> mu = 6, sigma = 3 (u7e7q11 is N(mu, mu^2) with x = 15); options = sigma, the mean (6),
# the variance (9), the variance mu^2/4 put for sigma in the z formula (mu = 4, sigma = 2, also the z itself)
Q('f18q50', U7[2], 'hard',
  r"إذا كان: $X\sim N\left(\mu,\,\dfrac{\mu^{2}}{4}\right)$ ، حيث $\mu>0$ ، وكانت قيمة $z$ المعيارية المقابلة لقيمة $x=12$ هي $2$ ، فإنّ قيمة الانحراف المعياري لهذا التوزيع هي:",
  [O('3', 3), O('6', 6), O('9', 9), O('2', 2)],
  r"$\sigma=\sqrt{\dfrac{\mu^2}{4}}=\dfrac{\mu}{2}$ ، و $z=\dfrac{12-\mu}{\frac{\mu}{2}}=2 \Rightarrow 12-\mu=\mu \Rightarrow \mu=6$" "\n"
  r"$\sigma=\dfrac{6}{2}=3$",
  truth=lambda: solve(Eq((12 - mu18)/(mu18/2), 2), mu18)[0]/2, tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
]
