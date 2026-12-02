"""Full-year mock paper 2, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap2 = Symbol('a', positive=True)
nn2 = Symbol('n', positive=True)
E42_2, N42_2 = (6, 0, 0), (3, 3, 6)                      # item 42: the vertex E and N, the centre of the top face ABCD
ZS2 = (R(1, 4), R(1, 2), R(3, 4), R(4, 5), R(5, 4), R(3, 2))  # the one table of items 49-50


def tri_fig2(fig, ax):
    """item 39: triangle OPQ, the vectors a = OP and b = OQ drawn with their heads at P and Q (as the ministry draws
    2024 #14), N the midpoint of OQ and the asked segment PN dashed"""
    ax.axis('off'); ax.set_aspect('equal')
    O_, P_, Q_ = np.array([0.0, 0.0]), np.array([1.3, 2.6]), np.array([4.6, 0.0])
    N_ = (O_ + Q_)/2
    ax.plot([P_[0], Q_[0]], [P_[1], Q_[1]], color='#1f5fbf', lw=1.6)
    for end in (P_, Q_):
        ax.annotate('', xy=end, xytext=O_, arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.8, mutation_scale=16,
                                                           shrinkA=0, shrinkB=0))
    ax.plot([P_[0], N_[0]], [P_[1], N_[1]], color='#d04a1a', lw=1.4, ls='--')
    ax.text(0.1, 1.45, r'$\vec{\mathbf{a}}$', fontsize=15, color='#1f5fbf')
    ax.text(3.35, -0.55, r'$\vec{\mathbf{b}}$', fontsize=15, color='#1f5fbf')
    for nm, p_, off in (('O', O_, (-0.35, -0.12)), ('P', P_, (-0.12, 0.2)), ('Q', Q_, (0.14, -0.1)), ('N', N_, (-0.12, -0.5))):
        ax.plot(*p_, 'o', color='#222', ms=3.5)
        ax.text(p_[0] + off[0], p_[1] + off[1], f'${nm}$', fontsize=14)
    ax.set_xlim(-0.6, 5.1); ax.set_ylim(-0.75, 3.05)


B2 = [
# ---------------- unit 5
# [x4] 2023 #1: the definite integral of 3^x on [-1, 1]; here (sqrt 5)^x on [0, 1], i.e. (a^c)^x with a = 5 and c = 1/2
# (u5e9q2's (3^pi)^x form, another base and another exponent): ln(sqrt 5) = (1/2) ln 5; options = the grid of u5e9q2: the
# lower limit a^0 = 1 subtracted or forgotten x the factor c = 1/2 handled (2/ln 5) or dropped (ln sqrt 5 taken as ln 5)
Q('f2q26', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'\left(\sqrt{5}\right)^{x}', sqrt(5)**x)),
  [O(r'\frac{2\left(\sqrt{5}-1\right)}{\ln 5}', 2*(sqrt(5) - 1)/log(5)), O(r'\frac{\sqrt{5}-1}{\ln 5}', (sqrt(5) - 1)/log(5)),
   O(r'\frac{2\sqrt{5}}{\ln 5}', 2*sqrt(5)/log(5)), O(r'\frac{\sqrt{5}}{\ln 5}', sqrt(5)/log(5))],
  r"$\displaystyle\int_0^1\left(\sqrt5\right)^xdx=\left[\frac{\left(\sqrt5\right)^x}{\ln\sqrt5}\right]_0^1=\frac{\sqrt5-1}{\ln\sqrt5}$ ، و $\ln\sqrt5=\dfrac12\ln5$" "\n"
  r"الناتج: $\dfrac{\sqrt5-1}{\frac12\ln5}=\dfrac{2\left(\sqrt5-1\right)}{\ln5}$",
  truth=ig(sqrt(5)**x, (x, 0, 1)), tag='التكامل المحدود للاقتران الأسي'),
# [i5] 2024s #2: 1/(sin^2 x cos^2 x) = 4 csc^2 2x (the double angle); here the directive's other form sec^2 2x csc^2 2x
# (= 1/(sin 2x cos 2x)^2 = 4 csc^2 4x -> -cot 4x; published: x/2 in u5e7q1, 3/(sin x cos x)^2 in u5e20q2, 3x in n10q1);
# options = the model's grid: the sign of the integral of csc^2 x cot vs tan
Q('f2q27', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sec^{2}2x\csc^{2}2x', sec(2*x)**2*csc(2*x)**2)),
  [A(r'-\cot 4x+C', -cot(4*x)), A(r'\cot 4x+C', cot(4*x)), A(r'-\tan 4x+C', -tan(4*x)), A(r'\tan 4x+C', tan(4*x))],
  r"$\sec^22x\csc^22x=\dfrac{1}{(\sin2x\cos2x)^2}=\dfrac{1}{\frac14\sin^24x}=4\csc^24x$" "\n"
  r"$\displaystyle\int4\csc^24x\,dx=4\times\left(-\frac{\cot4x}{4}\right)=-\cot4x+C$",
  truth=sec(2*x)**2*csc(2*x)**2, tag='تكامل باستعمال متطابقات ضعف الزاوية'),
# [b5] 2023s #4: a piecewise function integrated across its break; here the polynomial piece 6x^2 - 2x first and the power
# (7 - 3x)^2 second, the break at x = 2 and the interval [0, 4]; options = a list: the right total, the first piece only
# (12), the second piece only (14), the chain-factor sign slip in the power piece (dividing by +3 gives -14: 12 - 14 = -2)
Q('f2q28', U5[1], 'medium',
  r"إذا كان: $f(x)=\begin{cases}6x^{2}-2x, & x<2\\ (7-3x)^{2}, & x\ge2\end{cases}$ ، فإنّ قيمة $\displaystyle\int_{0}^{4}f(x)\,dx$ تساوي:",
  [O('26', 26), O('12', 12), O('14', 14), O('-2', -2)],
  r"$\displaystyle\int_0^2(6x^2-2x)\,dx=\Big[2x^3-x^2\Big]_0^2=16-4=12$" "\n"
  r"$\displaystyle\int_2^4(7-3x)^2dx=\left[-\frac{(7-3x)^3}{9}\right]_2^4=\frac{125}{9}+\frac19=14$ ، والمجموع $12+14=26$",
  truth=ig(6*x**2 - 2*x, (x, 0, 2)) + ig((7 - 3*x)**2, (x, 2, 4)), tag='التكامل المحدود: اقتران متعدد القاعدة'),
# [m1] 2026r #5: total distance for v = 2 cos t on [0, 3pi/2] (one interior zero, unequal stretches; use 1); here
# 4 sin 2t on [0, 3pi/4] (zero at pi/2: stretches of 4 m and 2 m); options = a list of nameable slips: the displacement
# (4 - 2 = 2), the first stretch only (4), the chain factor 2 not divided (-4 cos 2t: 8 + 4 = 12)
Q('f2q29', U5[1], 'medium',
  F(r"إذا تحرّك جُسيم في مسار مستقيم، وكانت سرعته تُعطى بالاقتران: $v(t)=«0»$ ، حيث $v$ سرعته بالمتر لكل ثانية، و $t$ الزمن بالثواني، فإنّ المسافة الكلية بالأمتار التي قطعها الجُسيم في الفترة $\left[0,\,\frac{3\pi}{4}\right]$ هي:", (r'4\sin 2t', 4*sin(2*t))),
  [O('6', 6), O('2', 2), O('4', 4), O('12', 12)],
  r"$v=0$ عندما $2t=\pi$ ، أي $t=\dfrac\pi2$ ، و $\displaystyle\int4\sin2t\,dt=-2\cos2t$" "\n"
  r"$\Big[-2\cos2t\Big]_0^{\frac\pi2}=2+2=4$ ، $\Big[-2\cos2t\Big]_{\frac\pi2}^{\frac{3\pi}{4}}=0-2=-2$ ، والمسافة $4+|-2|=6\ \text{m}$",
  truth=ig(4*sin(2*t), (t, 0, pi/2)) - ig(4*sin(2*t), (t, pi/2, 3*pi/4)), tag='الحركة: المسافة الكلية من السرعة'),
# [o2] E (old curriculum: 2022 #13 difference of cubes, 2021 #4, 2022s #7), template 2026 #31: factor and cancel before
# integrating; here the sum of cubes (x^3 + 27)/(x + 3) = x^2 - 3x + 9; options = the quotient right or with the sign slip
# x^2 + 3x + 9 x the power rule applied (divided by the new power) or not (power raised only)
Q('f2q30', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x^{3}+27}{x+3}', (x**3 + 27)/(x + 3))),
  [A(r'\frac{x^{3}}{3}-\frac{3}{2}x^{2}+9x+C', x**3/3 - R(3, 2)*x**2 + 9*x), A(r'\frac{x^{3}}{3}+\frac{3}{2}x^{2}+9x+C', x**3/3 + R(3, 2)*x**2 + 9*x),
   A(r'x^{3}-3x^{2}+9x+C', x**3 - 3*x**2 + 9*x), A(r'x^{3}+3x^{2}+9x+C', x**3 + 3*x**2 + 9*x)],
  r"$x^3+27=(x+3)(x^2-3x+9)$ ، إذن $\dfrac{x^3+27}{x+3}=x^2-3x+9$ عندما $x\ne-3$" "\n"
  r"$\displaystyle\int(x^2-3x+9)\,dx=\frac{x^3}{3}-\frac32x^2+9x+C$",
  truth=(x**3 + 27)/(x + 3), tag='التكامل بعد التبسيط'),
# [r4] 2023s #8: a power of a trig function times sin 2x (sin 2x = 2 sin x cos x, then u = sin x); here sin^3 x sin 2x
# = 2 sin^4 x cos x -> (2/5) sin^5 x; options = sign (du taken as -cos x dx), sin <-> cos (u = cos x), the 2 of sin 2x
# forgotten ((1/5) sin^5 x)
Q('f2q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\sin^{3}x\sin 2x', sin(x)**3*sin(2*x))),
  [A(r'\frac{2}{5}\sin^{5}x+C', R(2, 5)*sin(x)**5), A(r'-\frac{2}{5}\sin^{5}x+C', -R(2, 5)*sin(x)**5),
   A(r'\frac{2}{5}\cos^{5}x+C', R(2, 5)*cos(x)**5), A(r'\frac{1}{5}\sin^{5}x+C', R(1, 5)*sin(x)**5)],
  r"$\sin2x=2\sin x\cos x$ ، إذن $\sin^3x\sin2x=2\sin^4x\cos x$" "\n"
  r"$u=\sin x \Rightarrow du=\cos x\,dx$: $\displaystyle\int2u^4\,du=\frac25u^5+C=\frac25\sin^5x+C$",
  truth=sin(x)**3*sin(2*x), tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [l1] 2023 #7: (ln x)^4 / x -> (1/5)(ln x)^5 by u = ln x; the powers 3, 5 and 6 are published (u5e4q4, u5e17q7, n6q8), so
# here n = 2 with the coefficient 3 that the new power cancels: 3(ln x)^2 / x -> (ln x)^3; options = the model's grid:
# power n + 1 = 3 vs n + 2 = 4 x (ln x)^k vs ln x^k (the power moved inside the log)
Q('f2q32', U5[2], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{3(\ln x)^{2}}{x}', 3*log(x)**2/x)),
  [A(r'(\ln x)^{3}+C', log(x)**3), A(r'\frac{3}{4}(\ln x)^{4}+C', R(3, 4)*log(x)**4),
   A(r'\ln x^{3}+C', log(x**3)), A(r'\frac{3}{4}\ln x^{4}+C', R(3, 4)*log(x**4))],
  r"$u=\ln x \Rightarrow du=\dfrac1x\,dx$: $\displaystyle\int3u^2\,du=u^3+C=(\ln x)^3+C$",
  truth=3*log(x)**2/x, tag='التكامل بالتعويض: لوغاريتمات'),
# [f4] 2025 #2 / 2026r #3: an improper fraction over a linear factor whose leading numerator terms are a multiple of it
# (one-step division; use 1, the plain antiderivative; paper 3 has the 2025s #5 form with a quadratic, so here a cubic as
# 2026r #3): (2x^3 - 6x^2 - 7)/(x - 3) = 2x^2 - 7/(x - 3); options = the models' grid: the power rule divided ((2/3)x^3)
# or not (2x^3) x the sign of the ln term (remainder -7)
Q('f2q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{2x^{3}-6x^{2}-7}{x-3}', (2*x**3 - 6*x**2 - 7)/(x - 3))),
  [A(r'\frac{2}{3}x^{3}-7\ln|x-3|+C', R(2, 3)*x**3 - 7*log(x - 3)), A(r'\frac{2}{3}x^{3}+7\ln|x-3|+C', R(2, 3)*x**3 + 7*log(x - 3)),
   A(r'2x^{3}-7\ln|x-3|+C', 2*x**3 - 7*log(x - 3)), A(r'2x^{3}+7\ln|x-3|+C', 2*x**3 + 7*log(x - 3))],
  r"$2x^3-6x^2-7=2x^2(x-3)-7$ ، إذن $\dfrac{2x^3-6x^2-7}{x-3}=2x^2-\dfrac{7}{x-3}$" "\n"
  r"$\displaystyle\int\left(2x^2-\frac{7}{x-3}\right)dx=\frac23x^3-7\ln|x-3|+C$",
  truth=(2*x**3 - 6*x**2 - 7)/(x - 3), tag='التكامل بالكسور الجزئية: كسر غير فعلي'),
# [h2] 2023 #9: k x^n ln x by parts; here 12x^5 ln x (published: x ln x, 9x^2 ln x, 8x^3 ln x, 5x^4 ln x); options = the model's grid:
# the power of x in the first term (x^6 right, or x^5 = the power not raised) x the sign of the second term
Q('f2q34', U5[4], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'12x^{5}\ln x', 12*x**5*log(x))),
  [A(r'2x^{6}\ln x-\frac{1}{3}x^{6}+C', 2*x**6*log(x) - R(1, 3)*x**6), A(r'2x^{6}\ln x+\frac{1}{3}x^{6}+C', 2*x**6*log(x) + R(1, 3)*x**6),
   A(r'2x^{5}\ln x-\frac{1}{3}x^{6}+C', 2*x**5*log(x) - R(1, 3)*x**6), A(r'2x^{5}\ln x+\frac{1}{3}x^{6}+C', 2*x**5*log(x) + R(1, 3)*x**6)],
  r"$u=\ln x$ ، $dv=12x^5\,dx \Rightarrow du=\dfrac1x\,dx$ ، $v=2x^6$" "\n"
  r"$\displaystyle\int12x^5\ln x\,dx=2x^6\ln x-\int2x^5\,dx=2x^6\ln x-\frac13x^6+C$",
  truth=12*x**5*log(x), tag='التكامل بالأجزاء'),
# [a1] 2026 #35: the area under 4/x from x = 1 to x = a equals 12 -> a = e^3 (use 1: stem only); here 8/x and the area 16
# -> a = e^2 (the coefficients 2-7 are published); options = powers of e: ln 1 taken as 1 (8(ln a - 1) = 16: e^3), the
# coefficient as the exponent (e^8), the area as the exponent (e^16)
Q('f2q35', U5[5], 'easy',
  r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=\frac{8}{x}\ ,\ x>0$ والمحور $x$ والمستقيمين: $x=1\ ,\ x=a$ تساوي $16$ وحدة مربعة، فإنّ قيمة الثابت $a$ ، حيث $a>1$ هي:",
  [O('e^{2}', E**2), O('e^{3}', E**3), O('e^{8}', E**8), O('e^{16}', E**16)],
  r"$\displaystyle\int_1^a\frac8x\,dx=8\ln a-8\ln1=8\ln a$ ، و $8\ln a=16 \Rightarrow \ln a=2 \Rightarrow a=e^2$",
  truth=lambda: solve(Eq(ig(8/x, (x, 1, ap2)), 16), ap2)[0], tag='المساحة: إيجاد ثابت'),
# [a7] E (expected; essays 2023 Q2b, 2024 Q2b, 2024s Q2b), template 2025 #3: the area between a parabola and a line read from
# a figure without numbers (use 1); here the upward parabola x^2 - 4 and the falling line 2 - x, meeting at x = -3 and 2;
# options = the curves in the wrong order (-125/6), a wrong intersection (the sign of x not changed when moving 2 - x:
# x^2 - x - 6 = 0 -> -2, 3: 95/6), the parabola's own zeros -2, 2 taken as the limits (56/3)
Q('f2q36', U5[5], 'medium',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'x^{2}-4', x**2 - 4), (r'2-x', 2 - x)),
  [O(r'\frac{125}{6}', R(125, 6)), O(r'-\frac{125}{6}', -R(125, 6)), O(r'\frac{95}{6}', R(95, 6)), O(r'\frac{56}{3}', R(56, 3))],
  r"التقاطع: $x^2-4=2-x \Rightarrow x^2+x-6=0 \Rightarrow (x+3)(x-2)=0$ ، أي $x=-3$ و $x=2$ ، والمستقيم فوق القطع بينهما" "\n"
  r"$\displaystyle\int_{-3}^{2}\left(6-x-x^2\right)dx=\left[6x-\frac{x^2}{2}-\frac{x^3}{3}\right]_{-3}^{2}=\frac{22}{3}+\frac{27}{2}=\frac{125}{6}$",
  truth=(lambda r_: Abs(ig((2 - x) - (x**2 - 4), (x, r_[0], r_[1]))))(sorted(solve(Eq(x**2 - 4, 2 - x), x))),
  figure=figure('f2q36', bare_fill([(x**2 - 4, '#1f5fbf'), (2 - x, '#d04a1a')], (2 - x, x**2 - 4, -3, 2), (-4.8, 4.0), (-5.4, 8.6),
                                   labels=[(3.05, 3.6, r'$f(x)$', '#1f5fbf'), (2.6, -2.9, r'$g(x)$', '#d04a1a')]), 3.8, 3.4),
  tag='المساحة بين منحنيين'),
# [e8] E (expected; essays 2023s Q3b, 2024s Q3b), template 2026r #12: a right side that factors by grouping before
# separating; here 2xy + 2x - y - 1 = 2x(y + 1) - (y + 1) = (2x - 1)(y + 1) (grouped by x first, a linear x-factor), through
# (2, 0); options = the factor y + 1 or the slip y - 1 x the sign of the constant (0 = 4 - 2 + C: C = -2)
IndexQ('f2q37', U5[6], 'hard',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $(2,\,0)$ هو:", (r'2xy+2x-y-1', 2*x*y + 2*x - y - 1)),
  [O(r'\ln|y+1|=x^{2}-x-2', log(y + 1) - (x**2 - x - 2), 'rel'), O(r'\ln|y+1|=x^{2}-x+2', log(y + 1) - (x**2 - x + 2), 'rel'),
   O(r'\ln|y-1|=x^{2}-x-2', log(y - 1) - (x**2 - x - 2), 'rel'), O(r'\ln|y-1|=x^{2}-x+2', log(y - 1) - (x**2 - x + 2), 'rel')],
  r"$2xy+2x-y-1=2x(y+1)-(y+1)=(2x-1)(y+1)$" "\n"
  r"$\displaystyle\int\frac{dy}{y+1}=\int(2x-1)\,dx \Rightarrow \ln|y+1|=x^2-x+C$ ، وعند $(2,0)$: $0=4-2+C \Rightarrow C=-2$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, 2*x*y + 2*x - y - 1, 2, 0)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v1a] 2024 #17: the position vector of the midpoint of a segment whose ends are given with i, j, k; here OC, OD and the
# midpoint N; options = the model's grid: sum or difference (OD - OC) x halved or not
Q('f2q38', U6[1], 'easy',
  r"إذا كان: $\overrightarrow{OC}=2\hat{i}-5\hat{j}+6\hat{k}$ ، $\overrightarrow{OD}=8\hat{i}+\hat{j}-2\hat{k}$ ، وكانت $N$ نقطة منتصف $\overline{CD}$ ، فإنّ متجه الموقع للنقطة $N$ هو:",
  [ijk_opt(5, -2, 2), ijk_opt(10, -4, 4), ijk_opt(3, 3, -4), ijk_opt(6, 6, -8)],
  r"$\overrightarrow{ON}=\dfrac12\left(\overrightarrow{OC}+\overrightarrow{OD}\right)=\dfrac12\left(10\hat{i}-4\hat{j}+4\hat{k}\right)=5\hat{i}-2\hat{j}+2\hat{k}$",
  truth=T3((V(2, -5, 6) + V(8, 1, -2))/2), tag='المتجهات: منتصف قطعة مستقيمة'),
# [v3e] 2024 #14: triangle OAB with OA = a, OB = b on the sides and D the midpoint of AB -> OD = (1/2)(a + b); here the
# directive's sibling, the median from another vertex: triangle OPQ with OP = a, OQ = b, N the midpoint of OQ ->
# PN = (1/2)b - a; options = PN, the reversed NP, PQ = b - a (the half forgotten) and the median from O, (1/2)(a + b)
Q('f2q39', U6[1], 'easy',
  r"في الشكل الآتي $OPQ$ مثلث فيه: $\overrightarrow{OP}=\vec{\mathbf{a}}$ ، $\overrightarrow{OQ}=\vec{\mathbf{b}}$. إذا كانت $N$ نقطة منتصف $\overline{OQ}$ ، فإنّ $\overrightarrow{PN}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو:",
  [vopt(vb/2 - va), vopt(va - vb/2), vopt(vb - va), vopt((va + vb)/2)],
  r"$\overrightarrow{PN}=\overrightarrow{PO}+\overrightarrow{ON}=-\vec{\mathbf{a}}+\dfrac12\vec{\mathbf{b}}$ (لأن $N$ منتصف $\overline{OQ}$)",
  truth=vb/2 - va, figure=figure('f2q39', tri_fig2, 3.6, 2.6), tag='المتجهات: الجمع الهندسي من الشكل'),
# [v9] 2024 #18 / 2026r #14: the vector of a given magnitude; use 1: in the direction of v with |v| = 11 an integer (the
# published ones have 7 and 9), written with i, j, k; options = scaled (2v) vs the unit vector (stopped early) x same vs
# opposite direction
Q('f2q40', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{v}}=2\hat{i}-9\hat{j}+6\hat{k}$ ، فإنّ المتجه الذي له اتجاه $\vec{\mathbf{v}}$ نفسه، ومقداره $22$ وحدة، هو:",
  [ijk_opt(4, -18, 12), ijk_opt(-4, 18, -12), ijk_opt(R(2, 11), -R(9, 11), R(6, 11)), ijk_opt(-R(2, 11), R(9, 11), -R(6, 11))],
  r"$|\vec{\mathbf{v}}|=\sqrt{4+81+36}=\sqrt{121}=11$" "\n"
  r"المتجه المطلوب: $22\cdot\dfrac{\vec{\mathbf{v}}}{11}=2\vec{\mathbf{v}}=4\hat{i}-18\hat{j}+12\hat{k}$",
  truth=T3(22*V(2, -9, 6)/V(2, -9, 6).norm()), tag='متجه بمقدار معلوم في اتجاه معلوم'),
# [v10] 2025 #14: the unit vector in the direction of GH from two points; here P, Q with |PQ| = 13; options = the grid of
# n7q21: normalised or not x PQ or QP
Q('f2q41', U6[1], 'easy',
  r"إذا كانت: $P(5,\,-7,\,1)$ ، $Q(1,\,5,\,4)$ ، فإنّ متجه الوحدة في اتجاه $\overrightarrow{PQ}$ هو:",
  [vec_opt(-R(4, 13), R(12, 13), R(3, 13)), vec_opt(R(4, 13), -R(12, 13), -R(3, 13)), vec_opt(-4, 12, 3), vec_opt(4, -12, -3)],
  r"$\overrightarrow{PQ}=\langle 1-5,\ 5+7,\ 4-1\rangle=\langle -4,\,12,\,3\rangle$ ، و $|\overrightarrow{PQ}|=\sqrt{16+144+9}=13$" "\n"
  r"متجه الوحدة: $\dfrac{1}{13}\langle -4,\,12,\,3\rangle=\left\langle -\dfrac{4}{13},\,\dfrac{12}{13},\,\dfrac{3}{13}\right\rangle$",
  truth=T3((V(1, 5, 4) - V(5, -7, 1))/(V(1, 5, 4) - V(5, -7, 1)).norm()), tag='متجه الوحدة'),
# [L4] 2025 #19: a cube in the ministry's drawing, the line through a vertex and the centre of the cube; here the
# directive's other form, the centre of a face: the line through the vertex E and N, the centre of the top face ABCD (edge
# 6); options = the grid of u6e5q8: direction N - E or the position vector of N x through E or through E misread as
# (0, 6, 0) (x and y swapped)
IndexQ('f2q42', U6[2], 'medium',
  r"في الشكل الآتي مكعّب طول حرفه $6$ وحدات، أحد رؤوسه نقطة الأصل $O$ ، وأحرفه $\overline{OE}$ و $\overline{OG}$ و $\overline{OD}$ تقع على المحاور $x$ و $y$ و $z$ الموجبة على الترتيب. إذا كانت $N$ مركز الوجه $ABCD$ ، فإنّ معادلة متجهة للمستقيم المارّ بالرأس $E$ والنقطة $N$ هي:",
  [line_opt((6, 0, 0), (-1, 1, 2)), line_opt((6, 0, 0), (1, 1, 2)), line_opt((0, 6, 0), (1, -1, 2)), line_opt((0, 6, 0), (1, 1, 2))],
  r"من الشكل: $E(6,\,0,\,0)$ ، والوجه $ABCD$ هو الوجه العلوي، ومركزه منتصف $\overline{DB}$ حيث $D(0,0,6)$ و $B(6,6,6)$: $N(3,\,3,\,6)$" "\n"
  r"$\overrightarrow{EN}=\langle -3,\,3,\,6\rangle=3\langle -1,\,1,\,2\rangle$ ، فمعادلة المستقيم: $\vec{\mathbf{r}}=\langle 6,0,0\rangle+t\langle -1,1,2\rangle$",
  truth=lambda vals: only(vals, lambda ln: on_line(E42_2, ln) and on_line(N42_2, ln)),
  figure=figure('f2q42', iso_box(6, 6, 6, marks=[('N', N42_2, (0.0, 0.075))]), 3.4, 3.4),
  tag='المستقيم المار بنقطتين من شكل ثلاثي الأبعاد'),
# [L7] E (expected: the relation between two lines, the book's lesson and the essays of 2023-2025), template 2024 #19: the
# directions are visibly not parallel; the x equation gives s and the y equation t at once (one substitution each), the z
# equation checks: they meet at (1, 2, -3); options = the four words (rel_opts)
Q('f2q43', U6[2], 'medium',
  r"العلاقة بين المستقيمين: $\vec{\mathbf{r}}_1=\langle 1,\,4,\,-2\rangle+t\langle 0,\,2,\,1\rangle$ و $\vec{\mathbf{r}}_2=\langle 3,\,2,\,1\rangle+s\langle 1,\,0,\,2\rangle$ هي أنّهما:",
  rel_opts('intersect'),
  r"متجها الاتجاه غير متوازيين. نساوي الإحداثيات: $1=3+s$ ، $4+2t=2$ ، $-2+t=1+2s$" "\n"
  r"من الأولى $s=-2$ ، ومن الثانية $t=-1$ ، والثالثة: $-3=-3$ متحققة، إذن المستقيمان متقاطعان في $(1,\,2,\,-3)$",
  truth=classify((1, 4, -2), (0, 2, 1), (3, 2, 1), (1, 0, 2)), tag='العلاقة بين مستقيمين'),
# [D4] 2026 #43: three points, two side vectors given, one of them pointing into the common vertex -> a dot product; use 1
# (the model's arrangement) with the new letters E, F, G (M, N, P are published): EF and GF given -> EF . EG, where
# EG = EF + FG = EF - GF; options = +-(right value) (EG or GE), +-(EF . GF used directly, or EF . FG)
Q('f2q44', U6[3], 'medium',
  r"إذا كانت $E,\ F,\ G$ ثلاث نقاط في الفضاء، وكان: $\overrightarrow{EF}=\langle 3,\,-2,\,2\rangle$ ، $\overrightarrow{GF}=\langle -1,\,2,\,1\rangle$ ، فإنّ $\overrightarrow{EF}\cdot\overrightarrow{EG}$ يساوي:",
  [O('22', 22), O('-22', -22), O('-5', -5), O('5', 5)],
  r"$\overrightarrow{EG}=\overrightarrow{EF}+\overrightarrow{FG}=\overrightarrow{EF}-\overrightarrow{GF}=\langle 3+1,\ -2-2,\ 2-1\rangle=\langle 4,\,-4,\,1\rangle$" "\n"
  r"$\overrightarrow{EF}\cdot\overrightarrow{EG}=3(4)+(-2)(-4)+2(1)=12+8+2=22$",
  truth=V(3, -2, 2).dot(V(3, -2, 2) - V(-1, 2, 1)), tag='الضرب القياسي ومتجهات بين نقاط'),
# [D9] E (expected: the angle of a triangle from its vertices, essays 2023-2025), template 2025 #20 (the angle between two
# vectors): the angle ABC needs the two vectors that START at B (BA and BC); a 30-60-90 triangle with the right angle at A;
# options = the right angle pi/6, the supplement 5pi/6 (AB used instead of BA), the angle at A (pi/2: the vectors AB, AC
# of the first letter) and the angle at C (pi/3: the vectors of the last letter)
Q('f2q45', U6[3], 'medium',
  r"إذا كانت: $A(1,\,1,\,2)$ ، $B(2,\,3,\,1)$ ، $C(2,\,1,\,3)$ رؤوس المثلث $ABC$ ، فإنّ قياس الزاوية $ABC$ هو:",
  [O(r'\frac{\pi}{6}', pi/6), O(r'\frac{5\pi}{6}', 5*pi/6), O(r'\frac{\pi}{2}', pi/2), O(r'\frac{\pi}{3}', pi/3)],
  r"$\overrightarrow{BA}=\langle -1,\,-2,\,1\rangle$ ، $\overrightarrow{BC}=\langle 0,\,-2,\,2\rangle$ ، $\overrightarrow{BA}\cdot\overrightarrow{BC}=0+4+2=6$" "\n"
  r"$\cos\theta=\dfrac{6}{\sqrt6\times\sqrt8}=\dfrac{6}{4\sqrt3}=\dfrac{\sqrt3}{2}$ ، إذن $\theta=\dfrac{\pi}{6}$",
  truth=ang(V(1, 1, 2) - V(2, 3, 1), V(2, 1, 3) - V(2, 3, 1)), tag='الزاوية بين متجهين: زاوية في مثلث'),
# ---------------- unit 7
# [G1] 2025s #21: a spinner of congruent sectors (figure), X = the spins until a given outcome first -> E(X); use 3:
# 10 sectors numbered 1-10 and a multiple of 3 (p = 3/10); options = the grid of u7e8q6: 1/p, p, 1/(1 - p), 1 - p
Q('f2q46', U7[1], 'easy',
  r"يُمثّل الشكل الآتي قرصًا مُقسّمًا إلى $10$ قطاعات دائرية متطابقة. إذا دلّ المتغيّر العشوائي $X$ على عدد مرّات تدوير مؤشّر القرص حتى يقف عند قطاع يحمل عددًا من مضاعفات العدد $3$ أوّل مرّة، فإنّ قيمة $E(X)$ هي:",
  [O(r'\frac{10}{3}', R(10, 3)), O(r'\frac{3}{10}', R(3, 10)), O(r'\frac{10}{7}', R(10, 7)), O(r'\frac{7}{10}', R(7, 10))],
  r"القطاعات $3$ و $6$ و $9$ من $10$ قطاعات متطابقة: $p=\dfrac{3}{10}$ ، و $X\sim Geo\left(\frac{3}{10}\right)$" "\n"
  r"$E(X)=\dfrac1p=\dfrac{10}{3}$",
  truth=1/R(len([i_ for i_ in range(1, 11) if i_ % 3 == 0]), 10),
  figure=figure('f2q46', spinner_fig([str(i_) for i_ in range(1, 11)], pointer_deg=125), 2.6, 2.6),
  tag='التوزيع الهندسي: التوقع والاحتمال'),
# [B4] 2025s #22: E(X) and p given -> Var(X) (form 3); here B(n, 0.4) with E(X) = 10 (n = 25); options = the grid of
# u7e5q2: E(1 - p) (right), E p (p used for 1 - p), p(1 - p) (n forgotten), n(1 - p) (p forgotten)
Q('f2q47', U7[1], 'medium',
  r"إذا كان: $X\sim B(n,\,0.4)$ ، وكان: $E(X)=10$ ، فإنّ التباين للمتغيّر العشوائي $X$ هو:",
  [O('6', 6), O('4', 4), D('0.24'), O('15', 15)],
  r"$E(X)=np=0.4n=10 \Rightarrow n=25$" "\n" r"$\text{Var}(X)=np(1-p)=25\times0.4\times0.6=6$",
  truth=lambda: (lambda n_: n_*R(4, 10)*R(6, 10))(solve(Eq(nn2*R(4, 10), 10), nn2)[0]), tag='توزيع ذي الحدين: التوقع والتباين'),
# [N4] 2026r #23: the shaded area between a negative and a positive z (figure), the two P(Z < z) values given in the stem
# (use 1); here between -0.85 and 1.46; options = the 2x2 grid of u7e4q10: the negative bound handled by symmetry or taken
# as positive (0.9279 - 0.8023) x the shaded area or its complement (the unshaded tails)
Q('f2q48', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P(Z<0.85)=0.8023$ ، و $P(Z<1.46)=0.9279$ ، فإنّ مساحة المنطقة المُظلَّلة أسفل منحنى التوزيع الطبيعي المعياري المُبيَّنة في الشكل الآتي هي:",
  [D('0.7302'), D('0.1256'), D('0.2698'), D('0.8744')],
  r"$P(-0.85<Z<1.46)=P(Z<1.46)-P(Z<-0.85)=0.9279-(1-0.8023)=0.9279-0.1977=0.7302$",
  truth=Ph(R(146, 100)) - Ph(-R(85, 100)),
  figure=figure('f2q48', bell([(-0.85, 1.46)], [-0.85, 1.46]), 4.0, 2.4), tag='التوزيع الطبيعي: مساحة من الشكل'),
# [N1] 2024 #25 / 2026 #48: use 3, P(a < X < b) on both sides of the mean, with the table shared by items 49-50:
# X ~ N(12, 4) -> z = -0.5 and 1.5; options = the 2x2 grid: z right or with the variance used as sigma (-0.25, 0.75)
# x the negative z handled by symmetry or its sign ignored
Q('f2q49', U7[2], 'medium',
  r"إذا كان: $X\sim N(12,\,4)$ ، فإنّ $P(11<X<15)$ هو:",
  [D('0.6247'), D('0.2417'), D('0.3721'), D('0.1747')],
  r"$\sigma=2$ ، $z_1=\dfrac{11-12}{2}=-0.5$ ، $z_2=\dfrac{15-12}{2}=1.5$" "\n"
  r"$P(-0.5<Z<1.5)=P(Z<1.5)-\big(1-P(Z<0.5)\big)=0.9332-0.3085=0.6247$",
  truth=lambda: Ph(R(15 - 12)/sqrt(4)) - Ph(R(11 - 12)/sqrt(4)),
  lead=ztable_note([49, 50], *ZS2), group=2, tag='التوزيع الطبيعي: حساب احتمال'),
# [N6] 2026 #49: a symmetric interval with a given probability -> k; use 2, the directive's second form
# P(mu - k < X < mu + k): X ~ N(45, 16), 2P(Z < k/4) - 1 = 0.7888 -> P(Z < k/4) = 0.8944, k/4 = 1.25, k = 5; options =
# the 2x2 grid: z right or the probability looked up directly (closest entry 0.7881: z = 0.8) x times sigma = 4 or times
# the variance 16 (the X form's trap in place of the Z form's c/z)
Q('f2q50', U7[2], 'medium',
  r"إذا كان: $X\sim N(45,\,16)$ ، وكان: $P(45-k<X<45+k)=0.7888$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('5', 5), D('3.2'), O('20', 20), D('12.8')],
  r"$\sigma=4$: $P\left(-\frac k4<Z<\frac k4\right)=2P\left(Z<\frac k4\right)-1=0.7888 \Rightarrow P\left(Z<\frac k4\right)=0.8944$" "\n"
  r"من الجدول $\dfrac k4=1.25$ ، إذن $k=4\times1.25=5$",
  truth=lambda: sqrt(16)*zclosest((1 + R(7888, 10000))/2, ZS2), tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
]
