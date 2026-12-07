"""Full-year mock paper 19, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

y19 = Symbol('y')
a19 = Symbol('a')
E38_19, F38_19 = V(1, -4, 5), V(7, 8, -1)                    # items 38-39 (shared stem), G(a, -2, 4)
L41_19, M41_19, N41_19 = V(2, -5, 3), V(-1, 4, 6), V(5, 1, -2)
BX42_19 = (4, 6, 4)                                          # item 42: the box drawn (the answer is in a, b, c)
DEG19 = {'circ': 1}
MU48_19, VR48_19 = {'A': 70, 'B': 62}, {'A': 36, 'B': 144}   # item 48: the two sections' N(mu, sigma^2)
PAN48_19 = [((1, 0.6), (-1, 1.2)), ((1, 1.2), (-1, 0.6)),    # item 48: (mu, sigma) of A and of B as drawn in panels (1)-(4)
            ((-1, 0.6), (1, 1.2)), ((-1, 1.2), (1, 0.6))]
ZS19 = (R(12, 10), R(125, 100), R(128, 100), R(129, 100), R(13, 10))  # the table in the stem of item 49 (the only table item)


def pan19(i_):
    """item 48: (sign of mu_A - mu_B, sign of sigma_A - sigma_B) as drawn in panel i_ + 1"""
    (ma_, sa_), (mb_, sb_) = PAN48_19[i_]
    return (sign(ma_ - mb_), sign(sa_ - sb_))


def fig_panels19(fig, ax):
    """item 48: four panels (1)-(4), each with the curves of the sections A (blue, solid) and B (red, dashed) on one axis,
    no numbers; panel (1) is the right one (A on the right, narrower and taller)"""
    ax.remove()
    axs = fig.subplots(2, 2)
    xs = np.linspace(-4.2, 4.2, 400)
    for i_, axp in enumerate(axs.flat):
        for nm, (m_, s_), col, ls in zip('AB', PAN48_19[i_], ('#1f5fbf', '#d04a1a'), ('-', '--')):
            top = 1/(s_*np.sqrt(2*np.pi))
            axp.plot(xs, top*np.exp(-(xs - m_)**2/(2*s_**2)), color=col, lw=1.6, ls=ls)
            axp.text(m_, top + 0.04, f'${nm}$', color=col, fontsize=11, ha='center', va='bottom')
        axp.axhline(0, color='black', lw=0.8)
        axp.set_xticks([]); axp.set_yticks([])
        for side in ('top', 'right', 'left', 'bottom'):
            axp.spines[side].set_visible(False)
        axp.set_xlim(-4.2, 4.2); axp.set_ylim(-0.22, 0.86)
        axp.text(0, -0.05, f'$({i_ + 1})$', fontsize=11, ha='center', va='top')

B19 = [
# ---------------- unit 5
# [x2] 2026r #1: integral of 2e^(4x) + 2^(4x) (one chain factor m = 4); here the base term written first, 6^(5x) + 15e^(5x)
# (published: 8e^(4x) + 5^(4x), 3e^(2x) + 3^(2x), 9e^(3x) + 7^(3x), 6e^(3x) + 5^(2x)); options = the model's grid: the
# chain factor 5 divided under 6^(5x) or not x the coefficient 15/5 = 3 kept or the 15 lost (e^(5x)/5)
Q('f19q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'6^{5x}+15e^{5x}', 6**(5*x) + 15*exp(5*x))),
  [A(r'\frac{6^{5x}}{5\ln 6}+3e^{5x}+C', 6**(5*x)/(5*log(6)) + 3*exp(5*x)), A(r'\frac{6^{5x}}{\ln 6}+3e^{5x}+C', 6**(5*x)/log(6) + 3*exp(5*x)),
   A(r'\frac{6^{5x}}{5\ln 6}+\frac{e^{5x}}{5}+C', 6**(5*x)/(5*log(6)) + exp(5*x)/5), A(r'\frac{6^{5x}}{\ln 6}+\frac{e^{5x}}{5}+C', 6**(5*x)/log(6) + exp(5*x)/5)],
  r"$\displaystyle\int6^{5x}dx=\frac{6^{5x}}{5\ln6}$ ، و $\displaystyle\int15e^{5x}dx=\frac{15}{5}e^{5x}=3e^{5x}$" "\n"
  r"الناتج: $\dfrac{6^{5x}}{5\ln6}+3e^{5x}+C$",
  truth=6**(5*x) + 15*exp(5*x), tag='تكامل الاقتران الأسي'),
# [i3] 2024 #2: the integral of cot^2 3x + 2 through 1 + cot^2 = csc^2; here tan^2 with a constant subtracted, tan^2 4x - 3
# = sec^2 4x - 4 (published: cot^2 5x + 4, cot^2 x + 3, tan^2 2x + 3); options = 2x2 grid: the -1 of the identity used (-4x)
# or dropped (-3x) x the chain factor 4 divided (1/4 tan 4x) or forgotten (tan 4x)
Q('f19q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\tan^{2}4x-3', tan(4*x)**2 - 3)),
  [A(r'\frac{1}{4}\tan 4x-4x+C', tan(4*x)/4 - 4*x), A(r'\frac{1}{4}\tan 4x-3x+C', tan(4*x)/4 - 3*x),
   A(r'\tan 4x-4x+C', tan(4*x) - 4*x), A(r'\tan 4x-3x+C', tan(4*x) - 3*x)],
  r"$\tan^2 4x=\sec^2 4x-1$ ، إذن $\tan^2 4x-3=\sec^2 4x-4$" "\n"
  r"$\displaystyle\int\left(\sec^2 4x-4\right)dx=\frac14\tan4x-4x+C$",
  truth=tan(4*x)**2 - 3, tag='تكامل باستعمال متطابقات فيثاغورس'),
# [p1] 2024s #6: P' = -0.42 e^(-0.06t), P(0) = 548 -> P(t); use 2 (growth; paper 17 has the decay) in a new context: the
# trees planted in a reforestation project (thousands), the rate written dT/dt = 0.3e^(0.05t), T(0) = 10 (published growth:
# electric cars, a town's population, a water plant, fish); options = the model's grid: decimal slip in 0.3/0.05 (6 vs 0.6)
# x the constant adjusted with e^0 = 1 or taken as the initial value
IndexQ('f19q28', U5[1], 'medium',
  F(r"في دراسة لمشروع تشجير في إحدى المحافظات، تبيّن أنّ عدد الأشجار المزروعة $T(t)$ (بالآلاف) يتغيّر بمعدّل $\dfrac{dT}{dt}=«0»$ ، حيث $t$ الزمن بالأشهر منذ بدء الدراسة. إذا كان عدد الأشجار المزروعة عند بدء الدراسة $10$ آلاف شجرة، فإنّ قاعدة الاقتران $T(t)$ هي:", (r'0.3e^{0.05t}', R(3, 10)*exp(R(5, 100)*t))),
  [O(r'T(t)=6e^{0.05t}+4', 6*exp(R(5, 100)*t) + 4, 'eq'), O(r'T(t)=6e^{0.05t}+10', 6*exp(R(5, 100)*t) + 10, 'eq'),
   O(r'T(t)=0.6e^{0.05t}+9.4', R(6, 10)*exp(R(5, 100)*t) + R(94, 10), 'eq'), O(r'T(t)=0.6e^{0.05t}+10', R(6, 10)*exp(R(5, 100)*t) + 10, 'eq')],
  r"$T(t)=\displaystyle\int0.3e^{0.05t}dt=\frac{0.3}{0.05}e^{0.05t}+C=6e^{0.05t}+C$" "\n"
  r"$T(0)=6+C=10 \Rightarrow C=4$ ، إذن $T(t)=6e^{0.05t}+4$",
  truth=lambda vals: only(vals, lambda N_: ode_t_ok(N_, R(3, 10)*exp(R(5, 100)*t), 0, 10)),
  tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [m3] 2023s #6: displacement for v = 12t - 3t^2 on [0, 6] (the particle returns to its start); here a three-term
# velocity, v = t^2 - 6t + 8 on [0, 6] (it changes sign twice and the particle does not return; published: 10t - 3t^2,
# 9 - t^2); options as the model: the right displacement 12, v(6) = 8, -v(6) = -8, v'(6) = 6 (the acceleration)
Q('f19q29', U5[1], 'easy',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته المتجهة بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ السرعة المتجهة بالمتر لكل ثانية. فإنّ إزاحة الجُسيم بالأمتار في الفترة $[0,\,6]$ تساوي:", (r't^{2}-6t+8', t**2 - 6*t + 8)),
  [O('12', 12), O('8', 8), O('-8', -8), O('6', 6)],
  r"الإزاحة $=\displaystyle\int_0^6\left(t^2-6t+8\right)dt=\left[\frac{t^3}{3}-3t^2+8t\right]_0^6=72-108+48=12$",
  truth=ig(t**2 - 6*t + 8, (t, 0, 6)), tag='الحركة: الإزاحة من السرعة'),
# [n25-30] NEW idea (not in papers 1-10; first form f25q30): a hidden power, e^(k ln x) = e^(ln x^k) = x^k, before a definite
# integral; source: as f25q30 (2008 book u5-l1 exercises: simplify with the laws of exponents and logarithms before
# integrating); template 2023 #1 (a definite integral of an exponential on a short interval): here a NEGATIVE hidden power,
# e^(-2 ln x) = x^(-2) on [1, 3] -> [-1/x] = 2/3 (f25q30 has the positive e^(3 ln x) = x^3 on [1, 2]); options = 2x2 grid,
# all positive so the sign gives nothing away: the hidden power x^(-2) or its sign lost (-2 ln x read as ln x^2: x^2, 26/3)
# x the power rule divided by the new exponent or by the old one (x^(-1)/(-2) = -1/(2x): 1/3; x^3/2: 13)
Q('f19q30', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{1}^{3}«0»\,dx$ هي:", (r'e^{-2\ln x}', exp(-2*log(x)))),
  [O(r'\frac{2}{3}', R(2, 3)), O(r'\frac{26}{3}', R(26, 3)), O(r'\frac{1}{3}', R(1, 3)), O('13', 13)],
  r"$e^{-2\ln x}=e^{\ln x^{-2}}=x^{-2}=\dfrac{1}{x^2}$ لكلّ $x>0$" "\n"
  r"$\displaystyle\int_1^3x^{-2}\,dx=\left[-\frac{1}{x}\right]_1^3=-\frac13+1=\frac23$",
  truth=ig(exp(-2*log(x)), (x, 1, 3)), tag='التكامل بعد التبسيط'),
# [n23-32] NEW idea (not in papers 1-10; first form f23q32): f'(x) e^(f(x)) with a trig inner, definite; source: as f23q32
# (2008 book u5-l2, substitution with f' e^f); template 2025s #6 (a definite integral with a trig inner -> a value): here
# the SINE inner with a factor in the exponent, e^(2 sin x) cos x on [0, pi/6]: u = 2 sin x, du = 2 cos x dx (the 1/2), the
# limits 0 -> 2 sin(pi/6) = 1 -> (e - 1)/2 (f23q32 has the minus of a cos inner, e^(cos x) sin x on [0, pi/2]; f29q32 the
# other idea e^(tan x) sec^2 x); options = 2x2 grid: the 1/2 of du kept or lost x the lower value e^0 = 1 subtracted or
# forgotten
Q('f19q31', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{6}}«0»\,dx$ هي:", (r'e^{2\sin x}\cos x', exp(2*sin(x))*cos(x))),
  [O(r'\frac{e-1}{2}', (E - 1)/2), O(r'e-1', E - 1), O(r'\frac{e}{2}', E/2), O('e', E)],
  r"$u=2\sin x \Rightarrow du=2\cos x\,dx$ ، أي $\cos x\,dx=\dfrac12\,du$ ، والحدود: $x=0\to u=0$ ، $x=\frac{\pi}{6}\to u=2\sin\frac{\pi}{6}=1$" "\n"
  r"$\displaystyle\int_0^{\frac{\pi}{6}}e^{2\sin x}\cos x\,dx=\frac12\int_0^1e^u\,du=\frac12\big[e^u\big]_0^1=\frac{e-1}{2}$",
  truth=num(Integral(exp(2*sin(x))*cos(x), (x, 0, pi/6))), tag='التكامل المحدود بالتعويض'),
# [r5] 2025 #9: tan x sec^3 x on [0, pi/4] (u = sec x); the sec form is published with the powers 3, 4 and 5 (n10q7,
# u5e17q6, f10q31), so here the directive's other form, tan^3 x sec^2 x on [0, pi/3] (u = tan x, tan(pi/3) = sqrt 3)
# -> (sqrt 3)^4/4 = 9/4; options = 2x2 grid: the new power 4 divided or forgotten (9) x tan(pi/3) = sqrt 3 or 1/sqrt 3
# (the value at pi/6: 1/36, 1/9)
Q('f19q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{3}}«0»\,dx$ هي:", (r'\tan^{3}x\sec^{2}x', tan(x)**3*sec(x)**2)),
  [O(r'\frac{9}{4}', R(9, 4)), O('9', 9), O(r'\frac{1}{36}', R(1, 36)), O(r'\frac{1}{9}', R(1, 9))],
  r"$u=\tan x \Rightarrow du=\sec^2x\,dx$ ، والحدود: $x=0\to u=0$ ، $x=\frac{\pi}{3}\to u=\sqrt3$" "\n"
  r"$\displaystyle\int_0^{\sqrt3}u^3\,du=\left[\frac{u^4}{4}\right]_0^{\sqrt3}=\frac{9}{4}$",
  truth=num(Integral(tan(x)**3*sec(x)**2, (x, 0, pi/3))), tag='التكامل المحدود بالتعويض'),
# [f2] 2025s #10: (2x + 3)/(x^2 - 3x), two distinct linear factors x(x - c); third use, the 2025s #10 form (paper 12 has
# 1 - x, paper 13 the factors x - 4 and x + 4): (3x + 14)/(x^2 - 7x) = -2/x + 5/(x - 7); options = the model's grid: B from
# a sign slip at x = 7 (21 + 14 taken as 21 - 14: B = 1) x the sign of A (14/(0 - 7) taken as +2)
Q('f19q33', U5[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3x+14}{x^{2}-7x}', (3*x + 14)/(x**2 - 7*x))),
  [A(r'5\ln\left|x-7\right|-2\ln\left|x\right|+C', 5*log(x - 7) - 2*log(x)), A(r'5\ln\left|x-7\right|+2\ln\left|x\right|+C', 5*log(x - 7) + 2*log(x)),
   A(r'\ln\left|x-7\right|-2\ln\left|x\right|+C', log(x - 7) - 2*log(x)), A(r'\ln\left|x-7\right|+2\ln\left|x\right|+C', log(x - 7) + 2*log(x))],
  r"$x^2-7x=x(x-7)$ ، و $\dfrac{3x+14}{x(x-7)}=\dfrac{A}{x}+\dfrac{B}{x-7}$" "\n"
  r"عند $x=0$: $14=-7A \Rightarrow A=-2$ ، وعند $x=7$: $35=7B \Rightarrow B=5$" "\n"
  r"$\displaystyle\int\left(\frac{5}{x-7}-\frac{2}{x}\right)dx=5\ln|x-7|-2\ln|x|+C$",
  truth=(3*x + 14)/(x**2 - 7*x), tag='التكامل بالكسور الجزئية: عوامل خطية'),
# [n22-34] NEW idea (not in papers 1-10; first form f22q34): by parts TWICE because of a polynomial factor of degree 2;
# source: as f22q34 (2008 book u5-l4, repeated integration by parts); template 2026 #34 (an indefinite integral by parts
# whose options differ in the signs of the terms): here a trig factor and a polynomial with a constant term, (x^2 + 1) sin x,
# indefinite (f22q34 has the definite x^2 e^(-x), the unit bank x^2 e^x and x^2 cos x): u = x^2 + 1, v = -cos x, then
# u = 2x, v = sin x, and the constant term merges with the second round: -(x^2 + 1) cos x + 2 cos x = (1 - x^2) cos x;
# options = 2x2 grid: the minus of -(the integral of v du) with v = -cos x turned into + or lost (-(x^2 + 3) cos x - 2x sin x)
# x the integral of sin x in the second round -cos x or slipped to +cos x (-(x^2 + 3) cos x + 2x sin x)
Q('f19q34', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'(x^{2}+1)\sin x', (x**2 + 1)*sin(x))),
  [A(r'(1-x^{2})\cos x+2x\sin x+C', (1 - x**2)*cos(x) + 2*x*sin(x)),
   A(r'-(x^{2}+3)\cos x-2x\sin x+C', -(x**2 + 3)*cos(x) - 2*x*sin(x)),
   A(r'-(x^{2}+3)\cos x+2x\sin x+C', -(x**2 + 3)*cos(x) + 2*x*sin(x)),
   A(r'(1-x^{2})\cos x-2x\sin x+C', (1 - x**2)*cos(x) - 2*x*sin(x))],
  r"بالأجزاء: $u=x^2+1$ ، $dv=\sin x\,dx \Rightarrow v=-\cos x$: $\displaystyle\int(x^2+1)\sin x\,dx=-(x^2+1)\cos x+\int2x\cos x\,dx$" "\n"
  r"ثم $u=2x$ ، $dv=\cos x\,dx$: $\displaystyle\int2x\cos x\,dx=2x\sin x-\int2\sin x\,dx=2x\sin x+2\cos x$" "\n"
  r"الناتج: $-(x^2+1)\cos x+2x\sin x+2\cos x+C=(1-x^2)\cos x+2x\sin x+C$",
  truth=(x**2 + 1)*sin(x), tag='التكامل بالأجزاء: تكرار التكامل'),
# [n22-36] NEW idea (not in papers 1-10; first form f22q36): the volume of a SPHERE as a solid of revolution; source: as
# f22q36 (2008 book u5-l5: the volume of a sphere found by revolution); template 2026 #36 (a figure, the limits are the
# zeros of f, not printed): here a semicircle that is not centred at the origin, f(x) = sqrt(4x - x^2) = sqrt(4 - (x - 2)^2)
# (centre (2, 0), radius 2; f22q36 has sqrt(9 - x^2) centred at the origin, no figure): the zeros 0 and 4, pi times the
# integral of 4x - x^2 = 32 pi/3 (= (4/3) pi 2^3); options = 2x2 grid: the integral of 4x is 2x^2 or 4x^2 (the 1/2 of x^2/2
# lost: 128 pi/3) x pi kept or forgotten
Q('f19q35', U5[5], 'medium',
  F(r"اعتمادًا على التمثيل البياني الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'\sqrt{4x-x^{2}}', sqrt(4*x - x**2))),
  [O(r'\frac{32\pi}{3}', 32*pi/3), O(r'\frac{128\pi}{3}', 128*pi/3), O(r'\frac{32}{3}', R(32, 3)), O(r'\frac{128}{3}', R(128, 3))],
  r"$\sqrt{4x-x^2}=0 \Rightarrow x(4-x)=0$ ، فالمنطقة على $[0,\,4]$ ، ودورانها يُعطي كرة نصف قطرها $2$" "\n"
  r"$V=\pi\displaystyle\int_0^4\left(4x-x^2\right)dx=\pi\left[2x^2-\frac{x^3}{3}\right]_0^4=\pi\left(32-\frac{64}{3}\right)=\frac{32\pi}{3}$",
  truth=(lambda r_: pi*ig(sqrt(4*x - x**2)**2, (x, min(r_), max(r_))))(solve(4*x - x**2, x)),
  figure=figure('f19q35', bare_fill([(sqrt(4*x - x**2), '#1f5fbf')], (sqrt(4*x - x**2), 0*x, 0, 4), (-0.9, 5.3), (-0.6, 2.9),
                                    [(3.55, 1.85, r'$f(x)$', '#1f5fbf')]), 3.8, 2.4),
  tag='الحجوم الدورانية: حجم الكرة'),
# [a8] E (expected: the area between two curves from their formulas, essays 2023s Q2b and 2025s Q2b), template 2026 #35;
# use 2 (paper 15 has x^3 and 2x^2): a root and a line, 2 sqrt x and x, meeting at x = 0 and x = 4 (published pairs: a
# line and 3/x, a parabola and a line, two parabolas, 3x^2 and 4 - x^4); options = list: the right area 8/3, the curves in
# the wrong order (-8/3), the area under 2 sqrt x alone (the line not subtracted: 32/3), the power-rule slip (the integral
# of x^(1/2) multiplied by 3/2 instead of divided: 24 - 8 = 16)
Q('f19q36', U5[5], 'medium',
  F(r"مساحة المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ (بالوحدات المربعة) هي:", (r'2\sqrt{x}', 2*sqrt(x)), (r'x', x)),
  [O(r'\frac{8}{3}', R(8, 3)), O(r'-\frac{8}{3}', -R(8, 3)), O(r'\frac{32}{3}', R(32, 3)), O('16', 16)],
  r"التقاطع: $2\sqrt x=x \Rightarrow 4x=x^2 \Rightarrow x(x-4)=0$ ، أي عند $x=0$ و $x=4$ ، و $f\ge g$ بينهما" "\n"
  r"$\displaystyle\int_0^4\left(2\sqrt x-x\right)dx=\left[\frac43x^{\frac32}-\frac{x^2}{2}\right]_0^4=\frac{32}{3}-8=\frac83$",
  truth=(lambda r_: Abs(ig(2*sqrt(x) - x, (x, r_[0], r_[1]))))(sorted(solve(Eq(2*sqrt(x), x), x))), tag='المساحة بين منحنيين'),
# [e4] 2026r #12: dy/dx = y + 2xy through (1, 1) -> ln|y| = x + x^2 - 2; here a quadratic factor, dy/dx = 3x^2 y - y
# through (2, 1) -> ln|y| = x^3 - x - 6 (published: y - 6xy, 2y - 2xy, 4xy - y, xy + 3y, all with linear factors);
# options = the model's grid as f9q37: the minus of -y kept or lost (x^3 + x, its constant -10) x the sign of the constant
IndexQ('f19q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(2,\,1)$ هو:", (r'3x^{2}y-y', 3*x**2*y19 - y19)),
  [O(r'\ln|y|=x^{3}-x-6', log(y19) - (x**3 - x - 6), 'rel'), O(r'\ln|y|=x^{3}-x+6', log(y19) - (x**3 - x + 6), 'rel'),
   O(r'\ln|y|=x^{3}+x-10', log(y19) - (x**3 + x - 10), 'rel'), O(r'\ln|y|=x^{3}+x+10', log(y19) - (x**3 + x + 10), 'rel')],
  r"$\dfrac{dy}{dx}=y(3x^2-1) \Rightarrow \dfrac{dy}{y}=(3x^2-1)\,dx \Rightarrow \ln|y|=x^3-x+C$" "\n"
  r"عند $(2,\,1)$: $0=8-2+C \Rightarrow C=-6$ ، إذن $\ln|y|=x^3-x-6$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, 3*x**2*y19 - y19, 2, 1)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [VP] 2026 #39-40 (two items under one shared stem), form 2 of this set: E, F given and G(a, ., .) -> the position
# vector of the point K with EK : KF = 1 : 2 ; a < 0 from |EG| = sqrt 14. Item 1: options = list of the ratio slips:
# E + EF/3 (right), E + EF/2 (1 : 2 read as half of EF: the midpoint), E + 2EF/3 (measured from F: the ratio 2 : 1),
# EF/3 (E not added)
Q('f19q38', U6[1], 'easy',
  r"إذا كانت النقطة $K$ تقع على $\overline{EF}$ بحيث $EK:KF=1:2$ ، فإنّ متجه الموقع للنقطة $K$ هو:",
  [vec_opt(3, 0, 3), vec_opt(4, 2, 2), vec_opt(5, 4, 1), vec_opt(2, 4, -2)],
  r"$EK:KF=1:2$ ، إذن $EK$ ثلث $EF$: $\overrightarrow{EK}=\dfrac13\overrightarrow{EF}=\dfrac13\langle 6,\,12,\,-6\rangle=\langle 2,\,4,\,-2\rangle$" "\n"
  r"$K=E+\overrightarrow{EK}=\langle 1+2,\ -4+4,\ 5-2\rangle=\langle 3,\,0,\,3\rangle$",
  truth=lambda: (lambda k_: T3(k_.subs(solve(list(2*(k_ - E38_19) - (F38_19 - k_)), list(k_), dict=True)[0])))(Matrix(symbols('k1:4'))),
  tag='المتجهات: نقطة ومتجه موقع (نص مشترك)',
  lead=shared(r"إذا كانت: $E(1,\,-4,\,5)$ ، $F(7,\,8,\,-1)$ ، $G(a,\,-2,\,4)$ ثلاث نقاط في الفضاء، حيث $a$ ثابت", 38, 39)),
# [VP] 2026 #40, item 2: |EG| = sqrt 14 with a < 0 -> a; options = negative values (as f6q39): the right root (-2), the
# (a + 1) sign slip (-4), the root before adding 1 (a - 1 = -3 read as a), no square root taken (a - 1 = -9: -8)
Q('f19q39', U6[1], 'medium',
  r"إذا كان: $|\overrightarrow{EG}|=\sqrt{14}$ ، فإنّ قيمة الثابت $a$ ، حيث $a<0$ ، هي:",
  [O('-2', -2), O('-4', -4), O('-3', -3), O('-8', -8)],
  r"$\overrightarrow{EG}=\langle a-1,\ -2+4,\ 4-5\rangle=\langle a-1,\,2,\,-1\rangle$ ، و $(a-1)^2+4+1=14$" "\n"
  r"$(a-1)^2=9 \Rightarrow a-1=\pm3$ ، أي $a=4$ أو $a=-2$ ، وبما أنّ $a<0$ فإنّ $a=-2$",
  truth=lambda: [s_ for s_ in solve(((V(a19, -2, 4) - E38_19).T*(V(a19, -2, 4) - E38_19))[0] - 14, a19) if s_ < 0][0],
  tag='المتجهات: المقدار وإيجاد ثابت (نص مشترك)'),
# [v4a] 2023 #16: 2u - v for u = <3, -5, -2>, v = <1, 3, 1>; use 1 (two vectors; paper 13 has three with 1/2): u - 3v with a
# zero component in u (published: 3u - 2v, 2u - 3v, 2u - v + w/2); options = component variants from real slips: all
# reversed (3v - u), the second component's 0 - 3(-3) taken as -9, the third component's -5 - 3(-1) taken as -5 - 3 = -8
Q('f19q40', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 4,\,0,\,-5\rangle$ ، و $\vec{\mathbf{v}}=\langle 2,\,-3,\,-1\rangle$ ، فإنّ $\vec{\mathbf{u}}-3\vec{\mathbf{v}}$ تساوي:",
  [vec_opt(-2, 9, -2), vec_opt(2, -9, 2), vec_opt(-2, -9, -2), vec_opt(-2, 9, -8)],
  r"$3\vec{\mathbf{v}}=\langle 6,\,-9,\,-3\rangle$" "\n"
  r"$\vec{\mathbf{u}}-3\vec{\mathbf{v}}=\langle 4-6,\ 0-(-9),\ -5-(-3)\rangle=\langle -2,\,9,\,-2\rangle$",
  truth=T3(V(4, 0, -5) - 3*V(2, -3, -1)), tag='العمليات على المتجهات'),
# [v7a] 2026r #16: A, B, D given and C with AD = BC -> C = B + D - A (four points; the published siblings f4q40 and u6e8q2
# are the three-point form GH = HD of 2025s #16); here L, M, N given and S with LN = MS -> S = M + N - L; options = list of
# nameable slips: S right, one of the two vectors reversed (NL = MS: S = L + M - N), the vector LN itself taken as the
# position vector (M not added), the wrong pair of opposite vertices (L + N = M + S: S = L + N - M)
Q('f19q41', U6[1], 'medium',
  r"إذا كانت: $L(2,\,-5,\,3)$ ، $M(-1,\,4,\,6)$ ، $N(5,\,1,\,-2)$ ، وكانت $S$ نقطة في الفضاء بحيث $\overrightarrow{LN}=\overrightarrow{MS}$ ، فإنّ متجه الموقع للنقطة $S$ هو:",
  [vec_opt(2, 10, 1), vec_opt(-4, -2, 11), vec_opt(3, 6, -5), vec_opt(8, -8, -5)],
  r"$\overrightarrow{LN}=N-L=\langle 3,\,6,\,-5\rangle$ ، و $\overrightarrow{MS}=S-M$" "\n"
  r"$S=M+\overrightarrow{LN}=\langle -1+3,\ 4+6,\ 6-5\rangle=\langle 2,\,10,\,1\rangle$",
  truth=lambda: (lambda s_: T3(s_.subs(solve(list((N41_19 - L41_19) - (s_ - M41_19)), list(s_), dict=True)[0])))(Matrix(symbols('s1:4'))),
  tag='المتجهات: نقطة ومتجه موقع'),
# [n28-41] NEW idea (not in papers 1-10; first form f28q41): a vector between two points of the box drawing written in
# terms of the three edge vectors a, b, c (no coordinates); source: as f28q41 (the 2008 book, vectors in space: a cuboid
# with OE = a, OG = b, OD = c); template 2026 #41 (the box in the ministry's drawing and a MIDPOINT, there of a face
# diagonal): here the midpoint M of the top edge BC and the vector EM = EF + FB + BM = b + c - a/2 (f28q41 has the space
# diagonal FD = -a - b + c, vertices only); options = 2x2 grid: BM walked as -a/2 (BC runs against OE) or taken as +a/2 x
# half the edge BC or the whole edge (EC = -a + b + c; both slips: a + b + c)
Q('f19q42', U6[1], 'medium',
  r"في الشكل الآتي متوازي مستطيلات، أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. إذا كان: $\overrightarrow{OE}=\vec{\mathbf{a}}$ ، $\overrightarrow{OG}=\vec{\mathbf{b}}$ ، $\overrightarrow{OD}=\vec{\mathbf{c}}$ ، وكانت $M$ نقطة منتصف الحرف $\overline{BC}$ ، فإنّ $\overrightarrow{EM}$ يساوي:",
  [vopt(vb + vc - va/2), vopt(va/2 + vb + vc), vopt(vb + vc - va), vopt(va + vb + vc)],
  r"$\overrightarrow{EM}=\overrightarrow{EF}+\overrightarrow{FB}+\overrightarrow{BM}$ ، و $\overrightarrow{EF}=\overrightarrow{OG}=\vec{\mathbf{b}}$ ، $\overrightarrow{FB}=\overrightarrow{OD}=\vec{\mathbf{c}}$" "\n"
  r"$\overrightarrow{BM}=\dfrac12\overrightarrow{BC}=-\dfrac12\overrightarrow{OE}=-\dfrac12\vec{\mathbf{a}}$ ، إذن $\overrightarrow{EM}=-\dfrac12\vec{\mathbf{a}}+\vec{\mathbf{b}}+\vec{\mathbf{c}}$",
  truth=lambda: (lambda d_: d_[0]/BX42_19[0]*va + d_[1]/BX42_19[1]*vb + d_[2]/BX42_19[2]*vc)(
      Matrix([R(BX42_19[0], 2), BX42_19[1], BX42_19[2]]) - Matrix([BX42_19[0], 0, 0])),
  figure=figure('f19q42', iso_box(*BX42_19, marks=[('M', (R(BX42_19[0], 2), BX42_19[1], BX42_19[2]), (0.0, 0.075))]), 3.4, 3.4),
  tag='المتجهات من شكل ثلاثي الأبعاد'),
# [L7] E (expected: the relation between two lines, the book's lesson and the essays of 2023-2025), template 2024 #19; this
# set: a pair that does not intersect, here parallel and distinct (published: intersecting f2q43, n5q21, skew n2q22,
# coincident n3q22): the directions are multiples (<-3, 6, -6> = -3<1, -2, 2>) and the point (4, -5, 5) of the second line
# satisfies the x and y equations of the first with t = 2 but not the z equation (the trap: coincident); options = the
# four words
Q('f19q43', U6[2], 'medium',
  r"العلاقة بين المستقيمين: $\vec{\mathbf{r}}_1=\langle 2,\,-1,\,3\rangle+t\langle 1,\,-2,\,2\rangle$ و $\vec{\mathbf{r}}_2=\langle 4,\,-5,\,5\rangle+s\langle -3,\,6,\,-6\rangle$ هي أنّهما:",
  rel_opts('parallel'),
  r"$\langle -3,\,6,\,-6\rangle=-3\langle 1,\,-2,\,2\rangle$ ، فالمستقيمان متوازيان أو منطبقان." "\n"
  r"هل النقطة $(4,\,-5,\,5)$ على المستقيم الأول؟ $2+t=4 \Rightarrow t=2$ ، و $-1-2(2)=-5$ ✔ ، لكن $3+2(2)=7\ne5$ ، فليست عليه، والمستقيمان متوازيان",
  truth=classify((2, -1, 3), (1, -2, 2), (4, -5, 5), (-3, 6, -6)), tag='العلاقة بين مستقيمين'),
# [D5] 2026 #45: the triangle from BA and BC with a zero dot product (the right angle not stated); use 2: the right angle
# at C with CA and CB given (both out of C); legs 10 and 13 (published: 6 & 12, 6 & 9, 6 & 15, 7 & 14, 9 & 18, 9 & 12,
# 3 & 12); options = the model's list: (1/2)|CA||CB| = 65, without the 1/2 (130), the two lengths added (23), |CB| taken as
# the sum of its components (3 - 4 + 12 = 11: 55)
Q('f19q44', U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{CA}=\langle 8,\,6,\,0\rangle$ ، $\overrightarrow{CB}=\langle 3,\,-4,\,12\rangle$ ، فإنّ مساحته بالوحدات المربعة تساوي:",
  [O('65', 65), O('130', 130), O('23', 23), O('55', 55)],
  r"$\overrightarrow{CA}\cdot\overrightarrow{CB}=24-24+0=0$ ، فالزاوية $C$ قائمة، و $CA$ و $CB$ ضلعا القائمة" "\n"
  r"$|\overrightarrow{CA}|=\sqrt{64+36}=10$ ، $|\overrightarrow{CB}|=\sqrt{9+16+144}=13$ ، والمساحة $\dfrac12\times10\times13=65$",
  truth=V(8, 6, 0).cross(V(3, -4, 12)).norm()/2, tag='مساحة مثلث باستعمال الضرب القياسي'),
# [n25-45] NEW idea (not in papers 1-10; first form f25q45): the angle between two face diagonals of a cube, the vertices
# read from the figure; source: as f25q45 (the 2008 book, dot product, with the cube of 2026 #41); template 2025 #20 (the
# angle, options in degrees) + 2026 #41 (the ministry's box drawing): here the diagonals placed HEAD TO TAIL, AC on the top
# face and CF on the face y = 3 of a cube of edge 3: AC = <-3, 3, 0>, CF = <3, 0, -3>, AC . CF = -9, |AC| = |CF| = 3 sqrt 2
# -> cos = -1/2, 120 degrees (f25q45 has OA and OF, both out of O: 60 degrees); options = 120, 60 (the angle ACF of the
# triangle: CA taken for AC), 90 (diagonals of perpendicular faces taken as perpendicular), 150 (cos = -1/2 with the
# reference angle of sin = 1/2)
Q('f19q45', U6[3], 'medium',
  r"في الشكل الآتي مكعّب طول حرفه $3$ وحدات، أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. قياس الزاوية بين المتجهين $\overrightarrow{AC}$ و $\overrightarrow{CF}$ هو:",
  [O(r'120^{\circ}', 120, sym=DEG19), O(r'60^{\circ}', 60, sym=DEG19), O(r'90^{\circ}', 90, sym=DEG19), O(r'150^{\circ}', 150, sym=DEG19)],
  r"من الشكل: $A(3,\,0,\,3)$ ، $C(0,\,3,\,3)$ ، $F(3,\,3,\,0)$ ، و $\overrightarrow{AC}=\langle -3,\,3,\,0\rangle$ ، $\overrightarrow{CF}=\langle 3,\,0,\,-3\rangle$" "\n"
  r"$\cos\theta=\dfrac{-9+0+0}{3\sqrt2\times3\sqrt2}=\dfrac{-9}{18}=-\dfrac12 \Rightarrow \theta=120^{\circ}$",
  truth=ang(V(0, 3, 3) - V(3, 0, 3), V(3, 3, 0) - V(0, 3, 3))*180/pi,
  figure=figure('f19q45', iso_box(3, 3, 3, segs=[((3, 0, 3), (0, 3, 3)), ((0, 3, 3), (3, 3, 0))]), 3.4, 3.4),
  tag='الزاوية بين متجهين من شكل ثلاثي الأبعاد'),
# ---------------- unit 7
# [G5] 2025 #21: which experiment is geometric; options = geometric (two dice thrown until the first double), binomial (two
# dice thrown 8 times, the number of doubles counted), balls drawn without replacement until the first white one (the
# probability of success changes), students asked until the second one who studies engineering (published contexts: blood
# group O, cards, a coin, 3 balls together, heights)
IndexQ('f19q46', U7[1], 'easy',
  r"إحدى التجارب الآتية تُمثّل تجربة احتمالية هندسية:",
  [T('إلقاء حجري نرد منتظمين معًا بشكل متكرّر، ثم التوقّف عند ظهور العدد نفسه على الحجرين أوّل مرّة', 'geo'),
   T('إلقاء حجري نرد منتظمين معًا $8$ مرّات، ثم تسجيل عدد مرّات ظهور العدد نفسه على الحجرين', 'bin'),
   T('سحب كرات واحدة تلو الأخرى دون إرجاع من كيس فيه $3$ كرات بيضاء و $5$ كرات سوداء، ثم التوقّف عند سحب أوّل كرة بيضاء', 'norep'),
   T('سؤال طلبة إحدى الجامعات واحدًا تلو الآخر عن تخصّصهم، ثم التوقّف عند ثاني طالب يدرس الهندسة', 'second')],
  r"التجربة الهندسية: محاولات مستقلّة متكرّرة باحتمال نجاح ثابت، **وتتوقّف عند أوّل نجاح** (عدد المحاولات غير محدّد مسبقًا)." "\n"
  r"إلقاء الحجرين $8$ مرّات تجربة ذات حدّين (عدد ثابت من المحاولات)، والسحب دون إرجاع يغيّر احتمال النجاح من سحبة إلى أخرى، والتوقّف عند ثاني طالب ليس توقّفًا عند أوّل نجاح.",
  truth=lambda vals: only(vals, lambda v_: v_ == 'geo'), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B2] 2023s #22 / 2024 #21: P(X = k) of a binomial variable in a short context; use 2 (decimals; paper 16 has fractions):
# a tennis player's serve succeeds with probability 0.8, 4 serves, exactly 3 -> 4(0.8)^3(0.2) = 0.4096; options = 2x2
# grid: the coefficient C(4, 3) kept or forgotten x the exponents right or swapped (= p and q swapped)
Q('f19q47', U7[1], 'easy',
  r"احتمال أن ينجح لاعب تنس في إرساله هو $0.8$. إذا أرسل اللاعب $4$ إرسالات، فإنّ احتمال أن ينجح في $3$ منها بالضبط هو:",
  [D('0.4096'), D('0.1024'), D('0.0256'), D('0.0064')],
  r"$X\sim B(4,\,0.8)$: $P(X=3)=\binom43(0.8)^3(0.2)=4\times0.512\times0.2=0.4096$",
  truth=binom(4, R(8, 10), 3), tag='توزيع ذي الحدين: حساب احتمال'),
# [n21-48] NEW idea (not in papers 1-10; first form f21q48): two normal curves on one axis and their means and standard
# deviations (the mean is where the curve peaks, the standard deviation its spread: the wider curve is the lower one);
# source: as f21q48 (the 2008 book, the effect of mu and sigma on the normal curve); template 2024s #24 / 2026r #23 (an item
# read from drawn normal curves) with the ministry's four figures as options (2023s #20): here the REVERSE ask, the two
# distributions given, A ~ N(70, 36) and B ~ N(62, 144) (marks of two class sections), and the four panels (1)-(4) drawn
# (f21q48 gives the curves and asks the inequalities; f13q49 has one mean, f27q48 three curves); options = 2x2 grid: A to
# the right of B (70 > 62) or to its left x A the narrower, taller curve (sigma 6 < 12) or the wider one (36 and 144 read
# the other way round: the larger number taken for the taller curve)
IndexQ('f19q48', U7[2], 'easy',
  r"تتبع علامات طلبة الشعبة $A$ في اختبار للرياضيات التوزيع الطبيعي: $X_A\sim N(70,\,36)$ ، وتتبع علامات طلبة الشعبة $B$ في الاختبار نفسه التوزيع الطبيعي: $X_B\sim N(62,\,144)$. أيُّ الأشكال الآتية يُمثّل منحنيي التوزيعين مرسومين على المحور نفسه؟",
  [T('الشكل (1)', pan19(0)), T('الشكل (2)', pan19(1)), T('الشكل (3)', pan19(2)), T('الشكل (4)', pan19(3))],
  r"قمّة المنحنى فوق الوسط: $\mu_A=70>\mu_B=62$ ، فقمّة $A$ على يمين قمّة $B$" "\n"
  r"$\sigma_A=\sqrt{36}=6<\sigma_B=\sqrt{144}=12$ ، فالمنحنى $A$ أقلّ انتشارًا وأعلى (المساحة تحت كلّ منحنى $1$)، وهذا الشكل (1)",
  truth=lambda vals: only(vals, lambda v_: v_ == (sign(MU48_19['A'] - MU48_19['B']), sign(sqrt(VR48_19['A']) - sqrt(VR48_19['B'])))),
  figure=figure('f19q48', fig_panels19, 4.4, 3.0), tag='التوزيع الطبيعي: مقارنة منحنيين'),
# [N1] 2025s #23: a probability in a context given in words (the mean and the SD), with the table in its stem (the paper's only table item);
# use 5 (P(X > a) with a below the mean; paper 15 has it with N(30, 25) in symbols): the time shoppers spend in a shopping
# centre, mu = 32 min, sigma = 8 min, P(X > 22) = P(Z > -1.25) = 0.8944; options = the grid of f6q49: P(Z < 1.25) (right),
# its complement 0.1056, the area between 22 and the mean only (0.3944), 0.5 + the tail beyond 1.25 (0.6056)
Q('f19q49', U7[2], 'medium',
  r"تتوزّع الأزمنة التي يقضيها المتسوّقون في أحد المراكز التجارية توزيعًا طبيعيًّا وسطه الحسابي $32\ \text{min}$ وانحرافه المعياري $8\ \text{min}$. إذا اختير متسوّق عشوائيًّا، فإنّ احتمال أن يزيد الزمن الذي يقضيه في المركز على $22\ \text{min}$ هو:" + ztable(*ZS19),
  [D('0.8944'), D('0.1056'), D('0.3944'), D('0.6056')],
  r"$z=\dfrac{22-32}{8}=-1.25$ ، و $P(X>22)=P(Z>-1.25)=P(Z<1.25)=0.8944$",
  truth=lambda: 1 - Ph(R(22 - 32, 8)), tag='التوزيع الطبيعي: حساب احتمال'),
# [n29-48] NEW idea (not in papers 1-10; first form f29q48): the mean from the symmetry of the normal curve, two equal tail
# probabilities P(X < a) = P(X > b) -> mu = (a + b)/2, no table; source: as f29q48 (the book, u7-l2: the curve is symmetric
# about mu); template 2025 #24 (the symmetry of the normal curve, a context given in words): here both tails given as
# PERCENTAGES IN WORDS and a NEGATIVE value, a bus early by more than 3 min (X < -3) and late by more than 7 min (X > 7), 8 %
# each -> mu = (-3 + 7)/2 = 2 (f29q48 has two tails in symbols, f23q49 the complement form P(X < a) = 1 - P(X < b));
# options = 2x2 grid: the early value taken as -3 or as 3 (the sign of "early" dropped) x the midpoint halved or not
Q('f19q50', U7[2], 'medium',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(\mu,\,\sigma^2)$ على الفرق بالدقائق بين موعد وصول حافلة إلى إحدى المحطّات وموعد وصولها المُحدَّد، حيث تدلّ القيمة السالبة على وصولها مبكّرة. إذا كانت الحافلة تصل مبكّرة بأكثر من $3\ \text{min}$ في $8\%$ من الأيام، ومتأخّرة بأكثر من $7\ \text{min}$ في $8\%$ من الأيام، فإنّ قيمة $\mu$ هي:",
  [O('2', 2, units='min'), O('4', 4, units='min'), O('5', 5, units='min'), O('10', 10, units='min')],
  r"مبكّرة بأكثر من $3\ \text{min}$ تعني $X<-3$ ، ومتأخّرة بأكثر من $7\ \text{min}$ تعني $X>7$ ، و $P(X<-3)=P(X>7)=0.08$" "\n"
  r"تساوي الاحتمالين في الطرفين يعني أنّ $-3$ و $7$ متماثلتان حول الوسط: $\mu=\dfrac{-3+7}{2}=2\ \text{min}$",
  truth=lambda: (lambda m_: solve((-3 - m_) - (m_ - 7), m_)[0])(Symbol('m')), tag='التوزيع الطبيعي: إيجاد الوسط الحسابي'),
]
