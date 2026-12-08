"""Full-year mock paper 13, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

al13 = Symbol('alpha')
k13 = Symbol('k13', positive=True)                                  # item 36: the unknown limit k
kk13 = Symbol('kk13')                                               # item 37: the rate constant k
mq13 = Symbol('mq13', real=True)                                    # item 44: the constant m
aq13 = Symbol('aq13')                                               # item 45: the constant a
# item 40: parallelogram CDEF (C bottom left, D bottom right, E top right, F top left), CD = 6a, CF = 4b, Y the midpoint of
# the diagonal DF, Z on FE produced beyond E with FE:EZ = 3:1 (EZ = 2a)
pg40_13 = plane_pts((0.0, 0.0), (0.6, 0.0), (0.2, 0.5),
                    {'C': 0, 'D': 6*va, 'E': 6*va + 4*vb, 'F': 4*vb, 'Y': 3*va + 2*vb, 'Z': 8*va + 4*vb})
MU49_13, SG49_13 = {'A': 30, 'B': 30}, {'A': 0.6, 'B': 1.4}        # item 49: the two curves drawn (one centre; A narrow and tall, B wide)
ZS13 = (R(147, 100), R(148, 100), R(149, 100))                      # the table of item 50, the only normal item that reads a table
# the ❖ table note, now over item 50 alone (item 49 became a two-curves item): ztable_note's wording for one item
ZNOTE13 = ztable_note([50], *ZS13).replace('الفقرات (50) الآتية', 'الفقرة (50) الآتية')


def fig_vol13(fig, ax):
    """item 36: the region under e^(x/4) between the y-axis and the line x = k, shaded (2026 #36 style); no numbers but 0, so k is not read off."""
    xlim, ylim = (-5.4, 6.5), (-0.45, 4.6)
    axes_style(ax, xlim, ylim, ticks=False)
    xs = np.linspace(-5.2, 5.6, 300)
    ax.plot(xs, np.exp(xs/4), color='#1f5fbf', lw=1.8)
    ax.annotate('', xy=(xs[-1], np.exp(xs[-1]/4)), xytext=(xs[-12], np.exp(xs[-12]/4)),
                arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.6))
    k_ = float(2*log(7))
    xr = np.linspace(0, k_, 200)
    ax.fill_between(xr, np.exp(xr/4), 0*xr, color='#9cc3ef', alpha=0.85, lw=0)
    ax.annotate('', xy=(k_, ylim[1] - 0.1*(ylim[1] - ylim[0])), xytext=(k_, ylim[0] + 0.03*(ylim[1] - ylim[0])),
                arrowprops=dict(arrowstyle='<->', color='#444', lw=1))
    ax.text(k_, ylim[1] - 0.07*(ylim[1] - ylim[0]), r'$x=k$', fontsize=11, ha='center', color='#444')
    ax.text(-4.9, 0.55, r'$f(x)$', color='#1f5fbf', fontsize=11)
    ax.text(-0.02*(xlim[1] - xlim[0]), -0.025*(ylim[1] - ylim[0]), '$0$', ha='right', va='top', fontsize=11)


def fig_curves13(fig, ax):
    """item 49: two normal curves on one axis with ONE centre (equal means), no numbers: A narrow and tall, B wide and low."""
    c_, w_ = MU49_13['A'], 3.57*SG49_13['B']
    xs = np.linspace(c_ - w_, c_ + w_, 500)
    hA = 1/(SG49_13['A']*np.sqrt(2*np.pi))                          # the top of the taller curve A
    for nm, col, lx, ly in (('A', '#1f5fbf', 0.75, 0.88), ('B', '#d04a1a', 1.25, 0.6)):
        m_, s_ = MU49_13[nm], SG49_13[nm]
        ys = np.exp(-(xs - m_)**2/(2*s_**2))/(s_*np.sqrt(2*np.pi))
        ax.plot(xs, ys, color=col, lw=1.8)
        top = 1/(s_*np.sqrt(2*np.pi))
        ax.text(m_ + lx*s_, ly*top, f'${nm}$', fontsize=13, color=col)
    ax.plot([c_, c_], [0, hA], color='#555555', lw=0.9, ls='--')
    ax.axhline(0, color='black', lw=0.8)
    ax.set_xticks([]); ax.set_yticks([])
    for side in ('top', 'right', 'left', 'bottom'):
        ax.spines[side].set_visible(False)
    ax.text(c_ + 0.94*w_, -0.053*hA, '$x$', fontsize=12)
    ax.set_xlim(c_ - w_, c_ + w_); ax.set_ylim(-0.018*hA, 1.083*hA)

B13 = [
# ---------------- unit 5
# [t1] 2026 #26: integral of cot(x/2); here cot(2x/3), an inner whose coefficient is not a unit fraction or an integer (the
# inners x/2 ... x/6 and 2x, 3x, 4x are the model's or published, each with the same option set): the antiderivative is
# divided by 2/3, i.e. multiplied by 3/2; options = the model's grid: ln|sin| (cot) vs -ln|cos| (the antiderivative of tan)
# x 3/2 (divided by the chain factor 2/3) vs 2/3 (multiplied by it)
Q('f13q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cot\frac{2x}{3}', cot(2*x/3))),
  [A(r'\frac{3}{2}\ln\left|\sin\frac{2x}{3}\right|+C', R(3, 2)*log(sin(2*x/3))),
   A(r'-\frac{3}{2}\ln\left|\cos\frac{2x}{3}\right|+C', -R(3, 2)*log(cos(2*x/3))),
   A(r'\frac{2}{3}\ln\left|\sin\frac{2x}{3}\right|+C', R(2, 3)*log(sin(2*x/3))),
   A(r'-\frac{2}{3}\ln\left|\cos\frac{2x}{3}\right|+C', -R(2, 3)*log(cos(2*x/3)))],
  r"$\displaystyle\int\cot u\,du=\ln|\sin u|$ ، والزاوية $\frac{2x}{3}$ معامل $x$ فيها $\frac23$ ، فنقسم عليه (أي نضرب في $\frac32$)" "\n"
  r"الناتج: $\dfrac32\ln\left|\sin\dfrac{2x}{3}\right|+C$",
  truth=cot(2*x/3), tag='تكامل الاقترانات المثلثية'),
# [x4] 2023s #1: the integral from -1 to 1 of 3^x (options 8/(3 ln 3), 2/(3 ln 3), 8/3, 2/3); here 7^x on a new pair of limits [-2, 0]
# (the model's [-1, 1] with another base is the same item, as n6q2's 5^x; u5e20q1 takes 2^x on [-1, 2]; bases 2, 3, 4, 5, 6, 10,
# sqrt 5 and 3^pi are the model's, published or used by another pattern): the upper value 7^0 = 1, the lower 7^(-2) = 1/49; options =
# 2x2 grid: divided by ln 7 or not x the lower value subtracted (48/49) or read as -1/49 (50/49, the negative exponent taken as a sign)
Q('f13q27', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{-2}^{0}«0»\,dx$ هي:", (r'7^{x}', 7**x)),
  [O(r'\frac{48}{49\ln 7}', R(48, 49)/log(7)), O(r'\frac{50}{49\ln 7}', R(50, 49)/log(7)), O(r'\frac{48}{49}', R(48, 49)), O(r'\frac{50}{49}', R(50, 49))],
  r"$\displaystyle\int_{-2}^{0}7^x\,dx=\left[\frac{7^x}{\ln7}\right]_{-2}^{0}=\frac{7^0-7^{-2}}{\ln7}=\frac{1-\frac{1}{49}}{\ln7}=\frac{48}{49\ln7}$",
  truth=ig(7**x, (x, -2, 0)), tag='التكامل المحدود للاقتران الأسي'),
# [i6] 2025 #1: a quotient that sum-to-product turns into a constant; here the difference cos x - cos 5x on top (the smaller
# angle first: cos x - cos 5x = -2 sin 3x sin(-2x) = 2 sin 3x sin 2x) over 3 sin 3x sin 2x -> 2/3 (the published ones: a
# product over cos 5x - cos 3x, sums of cosines or sines; option sets +-3x/2, +-3x | +-2x, +-x | +-x/2, +-x); options = the
# grid of f3q28: sign (sin(-2x) = -sin 2x not used) x 2/3 vs 1/3 (the factor 2 of the identity dropped)
Q('f13q28', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\cos x-\cos 5x}{3\sin 3x\,\sin 2x}', (cos(x) - cos(5*x))/(3*sin(3*x)*sin(2*x)))),
  [A(r'\frac{2}{3}x+C', R(2, 3)*x), A(r'-\frac{2}{3}x+C', -R(2, 3)*x), A(r'\frac{1}{3}x+C', R(1, 3)*x), A(r'-\frac{1}{3}x+C', -R(1, 3)*x)],
  r"$\cos x-\cos5x=-2\sin\frac{x+5x}{2}\sin\frac{x-5x}{2}=-2\sin3x\sin(-2x)=2\sin3x\sin2x$" "\n"
  r"المقدار $\dfrac{2\sin3x\sin2x}{3\sin3x\sin2x}=\dfrac23$ ، إذن التكامل $\dfrac23x+C$",
  truth=(cos(x) - cos(5*x))/(3*sin(3*x)*sin(2*x)), tag='تكامل باستعمال تحويل المجموع إلى ضرب'),
# [g4] 2025s #4: the integral from -3 to a of -1/(x - 2) = ln(5/3) with a < 2 -> a = -1; here 1/(6 - x) from 0 to a equals
# ln 2 with a < 6 (the minus of the model's numerator is now the inner derivative of 6 - x: |6 - a| = 3); options = 2x2 grid:
# the antiderivative -ln|6 - x| right or with the inner -1 forgotten (+ln|6 - x|: |6 - a| = 12) x the root kept by the
# condition or the other root: 3, 9 | -6, 18
IndexQ('f13q29', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{a}«0»\,dx=\ln 2$ ، حيث $a<6$ ، فإنّ قيمة الثابت $a$ هي:", (r'\frac{1}{6-x}', 1/(6 - x))),
  [O('3', 3), O('9', 9), O('-6', -6), O('18', 18)],
  r"$\displaystyle\int_{0}^{a}\frac{1}{6-x}dx=\Big[-\ln|6-x|\Big]_0^a=-\ln|6-a|+\ln6=\ln\frac{6}{|6-a|}=\ln2 \Rightarrow |6-a|=3$" "\n"
  r"$a=3$ أو $a=9$ ، والشرط $a<6$ يعطي $a=3$",
  truth=lambda vals: only(vals, lambda v_: bool(v_ < 6) and same(integrate(1/(6 - x), (x, 0, v_)), log(2))),
  tag='التكامل المحدود: إيجاد ثابت'),
# [n26-30] NEW idea (not in papers 1-10; first form f26q30): the square of a trigonometric sum or difference expanded first (sin^2 + cos^2 = 1, and
# 2 sin cos = the sine of the double angle), then integrated; source: as f26q30 (2008 book, lesson 1 exercises, integrals after an identity); template
# 2024s #2 (an integrand turned into a double angle first): here a DIFFERENCE of TRIPLE angles, indefinite: (cos 3x - sin 3x)^2 = 1 - sin 6x, so the
# chain divisor is 6 (u5e4q2: (sin x + cos x)^2 indefinite; f25q26: (sin 2x + cos 2x)^2 on [0, pi/8]; the first form: (cos x - sin x)^2 on
# [0, pi/4]); options = 2x2 grid: the antiderivative of -sin 6x right (+cos 6x / 6) or with the sign slipped x the 2 of the middle term 2ab kept
# (sin 6x) or lost ((1/2) sin 6x: 1/12)
Q('f13q30', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\left(\cos 3x-\sin 3x\right)^{2}', (cos(3*x) - sin(3*x))**2)),
  [A(r'x+\frac{1}{6}\cos 6x+C', x + cos(6*x)/6), A(r'x-\frac{1}{6}\cos 6x+C', x - cos(6*x)/6),
   A(r'x+\frac{1}{12}\cos 6x+C', x + cos(6*x)/12), A(r'x-\frac{1}{12}\cos 6x+C', x - cos(6*x)/12)],
  r"$(\cos3x-\sin3x)^2=\cos^23x+\sin^23x-2\sin3x\cos3x=1-\sin6x$" "\n"
  r"$\displaystyle\int(1-\sin6x)\,dx=x+\frac16\cos6x+C$",
  truth=(cos(3*x) - sin(3*x))**2, tag='تكامل باستعمال متطابقات ضعف الزاوية'),
# [l4] 2024s #9: e^x/(1 - e^x)^3, the inner derivative with a minus (du = -e^x dx); here sin x/(5 - cos x)^3, where the
# minus of the bracket makes du = +sin x dx (published: sin x/(4 + cos x)^3 with du = -sin x dx, cos x/(2 - sin x)^4,
# e^x/(2 + e^x)^4, e^(-x)/(2 + e^(-x))^3); options = the model's grid: the sign of du right or slipped (du taken as
# -sin x dx) x divided vs multiplied by the new power -2
Q('f13q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin x}{(5-\cos x)^{3}}', sin(x)/(5 - cos(x))**3)),
  [A(r'\frac{-1}{2(5-\cos x)^{2}}+C', -1/(2*(5 - cos(x))**2)), A(r'\frac{1}{2(5-\cos x)^{2}}+C', 1/(2*(5 - cos(x))**2)),
   A(r'\frac{-2}{(5-\cos x)^{2}}+C', -2/(5 - cos(x))**2), A(r'\frac{2}{(5-\cos x)^{2}}+C', 2/(5 - cos(x))**2)],
  r"$u=5-\cos x \Rightarrow du=\sin x\,dx$ (مشتقة $-\cos x$ هي $+\sin x$)" "\n"
  r"$\displaystyle\int u^{-3}du=\frac{u^{-2}}{-2}+C=\frac{-1}{2(5-\cos x)^2}+C$",
  truth=sin(x)/(5 - cos(x))**3, tag='التكامل بالتعويض: اقترانات مثلثية'),
# [n26-32] NEW idea (not in papers 1-10; first form f26q32): 1/(x ln x), the power -1 case of (ln x)^n / x, integrates to a logarithm of the logarithm
# (not by the power rule); source: as f26q32 (2008 book, lesson 2, substitution u = ln x); template 2023 #7 ((ln x)^n / x by u = ln x): here a SHIFTED and
# scaled logarithm, indefinite: 1/(x(1 + 2 ln x)), u = 1 + 2 ln x, du = 2 dx/x -> (1/2) ln|1 + 2 ln x| + C (f26q32: 1/(x ln(x^2)) definite on [e, e^2]; the
# semester-2 mocks have the bare 1/(x ln x)); options = 2x2 grid: the 2 of du divided (1/2) or multiplied (2) x the logarithm of u or of the whole
# denominator x(1 + 2 ln x) (the fake ln of the denominator, as 2024 #9)
Q('f13q32', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{1}{x(1+2\ln x)}', 1/(x*(1 + 2*log(x))))),
  [A(r'\frac{1}{2}\ln\left|1+2\ln x\right|+C', log(1 + 2*log(x))/2), A(r'2\ln\left|1+2\ln x\right|+C', 2*log(1 + 2*log(x))),
   A(r'\frac{1}{2}\ln\left|x(1+2\ln x)\right|+C', log(x*(1 + 2*log(x)))/2), A(r'2\ln\left|x(1+2\ln x)\right|+C', 2*log(x*(1 + 2*log(x))))],
  r"$u=1+2\ln x \Rightarrow du=\dfrac{2}{x}\,dx \Rightarrow \dfrac{dx}{x}=\dfrac{du}{2}$" "\n"
  r"$\displaystyle\int\frac{dx}{x(1+2\ln x)}=\frac12\int\frac{du}{u}=\frac12\ln|u|+C=\frac12\ln\left|1+2\ln x\right|+C$",
  truth=1/(x*(1 + 2*log(x))), tag='التكامل بالتعويض: لوغاريتمات'),
# [f1] 2026 #33: (x^2 + 3)/(x^3 + x) = 3/x - 2x/(x^2 + 1); here A NEGATIVE: (5x^2 - 8)/(x^3 + 8x) = -1/x + 6x/(x^2 + 8) -> -ln|x| + 3 ln(x^2 + 8)
# (the full-year uses all have A > 0: x^3 + bx with b = 1, 4, 5, 7, 9 and the grouping forms; b = 8 is used nowhere, and the one negative A in the
# banks, u5e5q8, is (x^2 - 4)/(x^3 + 2x)); B a multiple of 2x, no constant, as in the model; options = 2x2 grid: the 1/2 of the integral of
# 6x/(x^2 + 8) kept or lost (6 ln(x^2 + 8)) x the sign of A right or lost (A = 1, then B = 5 - 1 = 4)
Q('f13q33', U5[3], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{5x^{2}-8}{x^{3}+8x}', (5*x**2 - 8)/(x**3 + 8*x))),
  [A(r'-\ln|x|+3\ln\left(x^{2}+8\right)+C', -log(x) + 3*log(x**2 + 8)), A(r'-\ln|x|+6\ln\left(x^{2}+8\right)+C', -log(x) + 6*log(x**2 + 8)),
   A(r'\ln|x|+2\ln\left(x^{2}+8\right)+C', log(x) + 2*log(x**2 + 8)), A(r'\ln|x|+4\ln\left(x^{2}+8\right)+C', log(x) + 4*log(x**2 + 8))],
  r"$x^3+8x=x(x^2+8)$ ، و $\dfrac{5x^2-8}{x(x^2+8)}=\dfrac{A}{x}+\dfrac{Bx}{x^2+8} \Rightarrow 5x^2-8=A(x^2+8)+Bx^2$" "\n"
  r"عند $x=0$: $-8=8A \Rightarrow A=-1$ ، ومعامل $x^2$: $5=A+B \Rightarrow B=6$" "\n"
  r"$\displaystyle\int\left(-\frac1x+\frac{6x}{x^2+8}\right)dx=-\ln|x|+3\ln\left(x^2+8\right)+C$",
  truth=(5*x**2 - 8)/(x**3 + 8*x), tag='التكامل بالكسور الجزئية: عامل تربيعي'),
# [h3] 2024 #10: ln of a root -> k ln x, then the integral of ln x by parts; definite on [1, e] here: ln cbrt(x^2) = (2/3) ln x
# (published: ln sqrt(x^5) on [1, 2], ln x^3 on [1, e], ln x^4 on [1, 2], ln sqrt(x^3) and ln cbrt(x) indefinite); options =
# n9q13's design: the lower-limit value 1 ln 1 - 1 = -1 dropped (taken as 0 because ln 1 = 0) or added, the factor 2/3 lost
Q('f13q34', U5[4], 'medium',
  F(r"قيمة: $\displaystyle\int_{1}^{e}«0»\,dx$ هي:", (r'\ln\sqrt[3]{x^{2}}', log((x**2)**R(1, 3)))),
  [O(r'\frac{2}{3}', R(2, 3)), O('0', 0), O(r'-\frac{2}{3}', -R(2, 3)), O('1', 1)],
  r"$\ln\sqrt[3]{x^2}=\ln x^{\frac23}=\dfrac23\ln x$ ، وبالأجزاء: $\displaystyle\int\ln x\,dx=x\ln x-x$" "\n"
  r"$\displaystyle\frac23\Big[x\ln x-x\Big]_1^e=\frac23\Big[(e-e)-(0-1)\Big]=\frac23$",
  truth=ig(expand_log(log((x**2)**R(1, 3)), force=True), (x, 1, E)), tag='التكامل المحدود بالأجزاء'),
# [a4] 2025s #3: area under x(2 - x)^2 between its zeros (figure without numbers); here x(4 - 3x)^2 (zeros 0 and 4/3; every
# x(c - x)^2 or x^2(c - x) with c = 1 ... 4 and x(3 - 2x)^2 are published or a mirror image of one); options = f3q35's design:
# the reciprocal of the answer and two expansion slips ((4 - 3x)^2 taken as 16 - 9x^2, or as 16 + 9x^2)
Q('f13q35', U5[5], 'medium',
  F(r"إذا كان الاقتران المُبيّن مُنحناه في الشكل الآتي هو: $f(x)=«0»$ ، فإنّ مساحة المنطقة المُظلَّلة (بالوحدات المربعة) هي:", (r'x(4-3x)^{2}', x*(4 - 3*x)**2)),
  [O(r'\frac{64}{27}', R(64, 27)), O(r'\frac{27}{64}', R(27, 64)), O(r'\frac{64}{9}', R(64, 9)), O(r'\frac{64}{3}', R(64, 3))],
  r"المنحنى يقطع المحور $x$ عند $x=0$ ويمسّه عند $x=\frac43$ ، و $x(4-3x)^2=16x-24x^2+9x^3$" "\n"
  r"$\displaystyle\int_0^{\frac43}\left(16x-24x^2+9x^3\right)dx=\left[8x^2-8x^3+\frac{9x^4}{4}\right]_0^{\frac43}=\frac{128}{9}-\frac{512}{27}+\frac{64}{9}=\frac{64}{27}$",
  truth=ig(x*(4 - 3*x)**2, (x, 0, R(4, 3))),
  figure=figure('f13q35', bare(region5(x*(4 - 3*x)**2, 0*x, 0, R(4, 3), (-0.3, 1.75), (-0.8, 4.2), [(0.62, 3.45, r'$f(x)$', '#1f5fbf')])), 3.6, 3.0),
  tag='المساحة تحت منحنى من الشكل'),
# [n24-36] NEW idea (not in papers 1-10; first form f24q36): an unknown limit from a given VOLUME of revolution; source: as f24q36 (2008 book, volumes about
# the x-axis; old-curriculum "a limit from an area"); template 2026 #35 (the area under 4/x from 1 to a equals 12 -> a = e^3) with the volume and the figure of
# 2026 #36: here the QUARTER exponent e^(x/4), whose square is e^(x/2), from the y-axis to x = k: pi int_0^k e^(x/2) dx = 2 pi(e^(k/2) - 1) = 12 pi ->
# e^(k/2) = 7 -> k = 2 ln 7 (f24q36: the power 3 sqrt x from 0, no figure; f21q36: the AREA under e^(2x) equal to 4 -> ln 3; u5e6q11: the volume of e^x on
# [0, ln 3], 4 pi; n1q14: the AREA under e^(x/2) from 0 to ln a equal to 4 -> a = 9); options = 2x2 grid: f squared or not (pi int e^(x/4) dx =
# 4 pi(e^(k/4) - 1) = 12 pi: k = 4 ln 4 = 8 ln 2) x the lower value e^0 = 1 subtracted or forgotten (e^(k/2) = 6: k = 2 ln 6; both: e^(k/4) = 3, k = 4 ln 3)
Q('f13q36', U5[5], 'medium',
  F(r"إذا كان حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة في الشكل الآتي، المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحورين الإحداثيين والمستقيم $x=k$ ، حول المحور $x$ يساوي $12\pi$ وحدة مكعبة، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:", (r'e^{\frac{x}{4}}', exp(x/4))),
  [O(r'2\ln 7', 2*log(7)), O(r'8\ln 2', 8*log(2)), O(r'2\ln 6', 2*log(6)), O(r'4\ln 3', 4*log(3))],
  r"$V=\pi\displaystyle\int_0^k\left(e^{\frac x4}\right)^2dx=\pi\int_0^ke^{\frac x2}dx=\pi\Big[2e^{\frac x2}\Big]_0^k=2\pi\left(e^{\frac k2}-1\right)$" "\n"
  r"$2\pi\left(e^{\frac k2}-1\right)=12\pi \Rightarrow e^{\frac k2}=7 \Rightarrow \frac k2=\ln7 \Rightarrow k=2\ln7$",
  truth=lambda: solve(pi*ig(exp(x/4)**2, (x, 0, k13)) - 12*pi, k13)[0],
  figure=figure('f13q36', fig_vol13, 3.6, 3.2), tag='الحجوم الدورانية: إيجاد ثابت'),
# [n26-37] NEW idea (not in papers 1-10; first form f26q37): exponential change dN/dt = kN with the rate constant k unknown, found from two values; source:
# as f26q37 (2008 book, lesson 6, separable equations, growth applications); template 2026r #12 (dy/dx = y times a function of x through a point): here
# DECAY (k < 0) of a medicine in the blood, A(0) = 90 mg, A(4) = 10 mg -> e^(4k) = 1/9 -> k = -(1/2) ln 3 (f26q37: bacteria growing, k = ln 2); options =
# the 2x2 grid of f26q37: the ratio A(4)/A(0) = 1/9 or inverted (9: a positive k) x ln(1/9) = -2 ln 3 divided by 4 or not
Q('f13q37', U5[6], 'medium',
  r"يتناقص مقدار دواء في دم مريض وَفق المعادلة التفاضلية: $\dfrac{dA}{dt}=kA$ ، حيث $A$ مقدار الدواء في الدم (بالملّيغرام) بعد $t$ ساعة من تناوله، و $k$ ثابت. إذا تناول المريض $90\ \text{mg}$ من الدواء، وبقي منه في دمه $10\ \text{mg}$ بعد $4$ ساعات، فإنّ قيمة الثابت $k$ هي:",
  [O(r'-\frac{1}{2}\ln 3', -log(3)/2), O(r'\frac{1}{2}\ln 3', log(3)/2), O(r'-2\ln 3', -2*log(3)), O(r'2\ln 3', 2*log(3))],
  r"بفصل المتغيّرات: $\dfrac{dA}{A}=k\,dt \Rightarrow \ln A=kt+C \Rightarrow A=A_0e^{kt}$ ، ومن $A(0)=90$: $A=90e^{kt}$" "\n"
  r"$90e^{4k}=10 \Rightarrow e^{4k}=\frac19 \Rightarrow 4k=\ln\frac19=-2\ln3 \Rightarrow k=-\frac12\ln3$",
  truth=lambda: [s_ for s_ in solve(90*exp(4*kk13) - 10, kk13) if s_.is_real][0], tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v1c] 2025s #13: midpoint with unknowns in both ends (one coordinate gives the first unknown at once, then the second);
# here A(2a, 5, b), B(-2, -1, a), M(3, 2, 3): a = 4 from x, then b = 2 from z (published: a + b with A(-3, 4, 2a),
# B(a, -8, b); b with a in two coordinates; the midpoint's own k); options = 2x2 grid: the midpoint value doubled or not
# (b + a = 3: -1) x the sign slip when moving a (b = 6 + a: 10; both: 7)
Q('f13q38', U6[1], 'medium',
  r"إذا كانت النقطة $M(3,\,2,\,3)$ منتصف القطعة المستقيمة $\overline{AB}$ ، حيث: $A(2a,\,5,\,b)$ ، $B(-2,\,-1,\,a)$ ، فإنّ قيمة الثابت $b$ هي:",
  [O('2', 2), O('-1', -1), O('10', 10), O('7', 7)],
  r"من الإحداثي $x$: $\dfrac{2a-2}{2}=3 \Rightarrow 2a-2=6 \Rightarrow a=4$" "\n"
  r"من الإحداثي $z$: $\dfrac{b+a}{2}=3 \Rightarrow b+4=6 \Rightarrow b=2$",
  truth=lambda: solve([(2*a - 2)/2 - 3, (b + a)/2 - 3], [a, b], dict=True)[0][b], tag='المتجهات: منتصف قطعة مستقيمة'),
# [v2c] 2025s #18: a = <4, -1, 3>, b = <alpha, 2, -6>, parallel -> alpha (an integer ratio, b = -2a); use 2: the vectors written
# with i, j, k and a negative ratio, the unknown in the k component of the longer vector: v = -2u (f1q40 has the unknown in j
# and u = -v/2); options = the model's grid: sign x the ratio -2 or its reciprocal -1/2 (u = k v solved the other way)
Q('f13q39', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=3\hat{i}-\hat{j}+2\hat{k}$ ، $\vec{\mathbf{v}}=-6\hat{i}+2\hat{j}+\alpha\hat{k}$ ، وكان: $\vec{\mathbf{u}}\parallel\vec{\mathbf{v}}$ ، فإنّ قيمة الثابت $\alpha$ هي:",
  [O('-4', -4), O('4', 4), O('-1', -1), O('1', 1)],
  r"$\vec{\mathbf{v}}=k\vec{\mathbf{u}}$: من $\hat{i}$: $-6=3k \Rightarrow k=-2$ (ومن $\hat{j}$: $2=-1\times(-2)$ ✔)" "\n" r"$\alpha=2k=2\times(-2)=-4$",
  truth=lambda: solve(list(V(3, -1, 2).cross(V(-6, 2, al13))), al13)[al13], tag='توازي المتجهات وإيجاد ثابت'),
# [v3a] 2026 #44: parallelogram, Y the midpoint of a diagonal, Z on a produced side with a ratio k:1, k from the given YZ
# (use 1); new letters CDEF, and the other diagonal DF with the side FE produced beyond E (the published use-1 items take the
# diagonal from the first vertex; f3q41 takes the other diagonal but asks YZ): YE = 3a + 2b, EZ = 2a -> FE:EZ = 6:2 = 3:1;
# options = k, the coefficient of EZ (stopped early: 2), the coefficient of FE (6), the ratio read the other way (1/3)
Q('f13q40', U6[1], 'hard',
  r"في الشكل الآتي $CDEF$ متوازي أضلاع. إذا كان: $\overrightarrow{CD}=6\vec{\mathbf{a}}$ ، $\overrightarrow{CF}=4\vec{\mathbf{b}}$ ، وكانت $Y$ نقطة منتصف القطر $\overline{DF}$ ، وكانت النقطة $Z$ على امتداد $\overline{FE}$ بحيث $FE:EZ=k:1$ ، وكان: $\overrightarrow{YZ}=5\vec{\mathbf{a}}+2\vec{\mathbf{b}}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('3', 3), O('2', 2), O('6', 6), O(r'\frac{1}{3}', R(1, 3))],
  r"$\overrightarrow{DF}=-6\vec{\mathbf{a}}+4\vec{\mathbf{b}}$ ، و $\overrightarrow{YE}=\overrightarrow{YD}+\overrightarrow{DE}=3\vec{\mathbf{a}}-2\vec{\mathbf{b}}+4\vec{\mathbf{b}}=3\vec{\mathbf{a}}+2\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{EZ}=\overrightarrow{YZ}-\overrightarrow{YE}=2\vec{\mathbf{a}}$ ، و $\overrightarrow{FE}=\overrightarrow{CD}=6\vec{\mathbf{a}}$ ، إذن $FE:EZ=6:2=3:1$ و $k=3$",
  truth=lambda: solve_k((6*va + 4*vb)/2 + 6*va/k, 5*va + 2*vb),
  figure=figure('f13q40', poly_fig(pg40_13, [('D', 'E'), ('F', 'E'), ('E', 'Z'), ('D', 'F')],
                                     [('C', 'D', r'$6\vec{\mathbf{a}}$', (-0.3, -0.4)), ('C', 'F', r'$4\vec{\mathbf{b}}$', (-0.75, 0.0))],
                                     {'C': (-0.3, -0.22), 'D': (0.08, -0.28), 'E': (-0.05, 0.12), 'F': (-0.32, 0.1), 'Y': (-0.06, -0.38), 'Z': (0.08, 0.1)},
                                     dashed=[('Y', 'Z')]), 4.0, 2.4),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v4a] 2024 #16: 2u - 3v with u = -2i + 3k, v = 3j - 2k (missing components; options -13i + 12k, -4i - 9j + 12k, -4i + 9j,
# -4i - 9j - 12k); use 2: three vectors, one multiplied by 1/2, written with i, j, k and one missing component each (f10q40
# has three vectors in brackets): u/2 - v + w; options = the model's kinds: all reversed (v - u/2 - w, subtracted the other
# way), the k component reversed (-(-2k) taken as -2k: only v has a k, so the slip flips its sign), a missing component
# put in the wrong slot (3j - 2k read as <3, -2, 0>: -7i + 3j)
Q('f13q41', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=4\hat{i}-6\hat{j}$ ، $\vec{\mathbf{v}}=3\hat{j}-2\hat{k}$ ، $\vec{\mathbf{w}}=-6\hat{i}+4\hat{j}$ ، فإنّ $\frac{1}{2}\vec{\mathbf{u}}-\vec{\mathbf{v}}+\vec{\mathbf{w}}$ يساوي:",
  [ijk_opt(-4, -2, 2), ijk_opt(4, 2, -2), ijk_opt(-4, -2, -2), ijk_opt(-7, 3, 0)],
  r"$\frac12\vec{\mathbf{u}}=\langle 2,\,-3,\,0\rangle$ ، $-\vec{\mathbf{v}}=\langle 0,\,-3,\,2\rangle$ ، $\vec{\mathbf{w}}=\langle -6,\,4,\,0\rangle$" "\n"
  r"المجموع: $\langle 2+0-6,\ -3-3+4,\ 0+2+0\rangle=\langle -4,\,-2,\,2\rangle=-4\hat{i}-2\hat{j}+2\hat{k}$",
  truth=T3(V(4, -6, 0)/2 - V(0, 3, -2) + V(-6, 4, 0)), tag='العمليات على المتجهات'),
# [v6a] 2024 #15: v = <a, a - 1, a + 1>, |v| = sqrt 5 -> a = +-1 (the unknown in several components, the cross terms cancel;
# options +-4, +-3, +-2, +-1); here v = <a + 4, -1, a - 4>, |v| = sqrt 51: 2a^2 + 33 = 51 -> a = +-3 (published: |AB| with one
# unknown coordinate); options = the model's list of +-k values as a 2x2 grid of the two likely slips: (a - 4)^2 expanded as
# a^2 - 16 (the constants cancel: 2a^2 + 1 = 51, a^2 = 25) x the square root forgotten (a^2 = 9 read as a = +-9)
Q('f13q42', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{v}}=\langle a+4,\,-1,\,a-4\rangle$ ، وكان: $|\vec{\mathbf{v}}|=\sqrt{51}$ ، فإنّ القيمتين المُمكنتين للثابت $a$ هما:",
  [pair_opt(r'\pm 3', -3, 3), pair_opt(r'\pm 9', -9, 9), pair_opt(r'\pm 5', -5, 5), pair_opt(r'\pm 25', -25, 25)],
  r"$|\vec{\mathbf{v}}|^2=(a+4)^2+(-1)^2+(a-4)^2=\left(a^2+8a+16\right)+1+\left(a^2-8a+16\right)=2a^2+33$" "\n"
  r"$2a^2+33=51 \Rightarrow a^2=9 \Rightarrow a=\pm3$",
  truth=lambda: FiniteSet(*solve(Eq(V(a + 4, -1, a - 4).dot(V(a + 4, -1, a - 4)), 51), a)),
  tag='المتجهات: المقدار وإيجاد ثابت'),
# [n22-43] NEW idea (not in papers 1-10; first form f22q43): the line through a point parallel to a coordinate axis (its direction is the unit vector of the
# axis); source: as f22q43 (the 2008 book, lines in space, lines parallel to the axes); template 2026 #38 (a line through a point given by a position vector
# with a missing component, the four options naming their own lines r, m, n, p): here the x-axis (direction i) and the point 5j - 2k with the MISSING i
# component (f22q43: the y-axis through A(4, -3, 2) in coordinates); options = the model's grid: point and direction swapped x the missing component put in
# the wrong slot (5j - 2k read as <5, -2, 0>)
Q('f13q43', U6[2], 'easy',
  r"إذا كان المستقيم $l$ يوازي المحور $x$ ، ويمرّ بالنقطة $B$ التي متجه موقعها: $5\hat{j}-2\hat{k}$ ، فإنّ للمستقيم $l$ معادلة متجهة هي:",
  [named_line('n', (0, 5, -2), (1, 0, 0)), named_line('p', (1, 0, 0), (0, 5, -2)),
   named_line('m', (5, -2, 0), (1, 0, 0)), named_line('r', (1, 0, 0), (5, -2, 0))],
  r"المحور $x$ يوازي متجه الوحدة $\hat{i}=\langle 1,\,0,\,0\rangle$ ، فهو متجه اتجاه للمستقيم، والنقطة $B(0,\,5,\,-2)$ (مركبة $\hat{i}$ صفر)" "\n"
  r"المعادلة: $\vec{\mathbf{n}}=\langle 0,\,5,\,-2\rangle+t\langle 1,\,0,\,0\rangle$",
  truth=Tuple(Tuple(0, 5, -2), Tuple(1, 0, 0)), tag='معادلة المستقيم في الفضاء'),
# [n27-44] NEW idea (not in papers 1-10; first form f27q44): the values of a constant that make the angle between two vectors of a given kind (the sign of
# u . v, an inequality); source: as f27q44 (the 2008 book, the sign of the dot product and the kind of the angle); template 2023 #19 (u . v linear in the
# unknown) with the sign of 2023 #20: here an ACUTE angle (u . v > 0; f27q44: obtuse), the vectors written with i, j, k: 3m - 6 > 0 -> m > 2 (u is never
# parallel to v); options = 2x2 grid: the inequality of the acute angle (> 0) or of the obtuse one (< 0) x strict or with the right angle (u . v = 0) let in
IndexQ('f13q44', U6[3], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=2\hat{i}+m\hat{j}-\hat{k}$ ، $\vec{\mathbf{v}}=-\hat{i}+3\hat{j}+4\hat{k}$ ، فإنّ قِيَم الثابت $m$ التي تجعل الزاوية بين المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ حادّة هي:",
  [T(r'$m>2$', Interval.open(2, oo)), T(r'$m\ge2$', Interval(2, oo)), T(r'$m<2$', Interval.open(-oo, 2)), T(r'$m\le2$', Interval(-oo, 2))],
  r"تكون الزاوية بين متجهين غير متوازيين حادّة إذا كان ضربهما القياسي موجبًا (والصفر يعني زاوية قائمة):" "\n"
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=2(-1)+m(3)+(-1)(4)=3m-6>0 \Rightarrow 3m>6 \Rightarrow m>2$",
  truth=lambda vals: only(vals, lambda S_: S_ == solveset(V(2, mq13, -1).dot(V(-1, 3, 4)) > 0, mq13, S.Reals)),
  tag='الزاوية بين متجهين: إيجاد ثابت'),
# [n30-45] NEW idea (not in papers 1-10; first form f30q45): two PERPENDICULAR LINES with an unknown in a direction -> the constant (the directions' dot product
# is 0); source: as f30q45 (the 2008 book, u6-l3, the angle between two lines: perpendicular lines); template 2023 #19 (perpendicular vectors, linear in the
# unknown): here l1 is given by TWO POINTS A(1, 0, -1), B(3, 1, 1), so its direction AB = <2, 1, 2> comes first, and the unknown is in l2 only, <3, a, -4>:
# 6 + a - 8 = 0 -> a = 2 (the lines then meet at B; f30q45: both lines in vector form with k in both directions); options = 2x2 grid: the direction AB or
# the position vector of B taken as the direction of l1 (9 + a - 4 = 0) x the sign when solving
Q('f13q45', U6[3], 'medium',
  r"إذا كان المستقيم $l_1$ يمرّ بالنقطتين $A(1,\,0,\,-1)$ و $B(3,\,1,\,1)$ ، وكان المستقيم $l_2$: $\vec{\mathbf{r}}=\langle 0,\,-1,\,5\rangle+t\langle 3,\,a,\,-4\rangle$ عموديًّا على $l_1$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('2', 2), O('-2', -2), O('-5', -5), O('5', 5)],
  r"متجه اتجاه $l_1$: $\overrightarrow{AB}=\langle 3-1,\ 1-0,\ 1+1\rangle=\langle 2,\,1,\,2\rangle$" "\n"
  r"المستقيمان متعامدان إذا تعامد متجها اتجاههما: $\langle 2,\,1,\,2\rangle\cdot\langle 3,\,a,\,-4\rangle=6+a-8=0 \Rightarrow a=2$",
  truth=lambda: solve((V(3, 1, 1) - V(1, 0, -1)).dot(V(3, aq13, -4)), aq13)[0], tag='التعامد وإيجاد ثوابت'),
# ---------------- unit 7
# [G2] 2025 #22: P(X > k) = q^k; use 2: P(X > 3) given as a cube, here 0.512 = 0.8^3 (published: 0.729, 0.216, 0.343) -> E(X);
# options = 1/p, 1/q (p and q swapped), q/p, p itself (as f5q46)
Q('f13q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $P(X>3)=0.512$ ، فإنّ توقّع المتغيّر العشوائي $X$ هو:",
  [O('5', 5), O(r'\frac{5}{4}', R(5, 4)), O('4', 4), D('0.2')],
  r"$P(X>3)=(1-p)^3=0.512=(0.8)^3 \Rightarrow 1-p=0.8 \Rightarrow p=0.2$" "\n"
  r"$E(X)=\dfrac1p=\dfrac{1}{0.2}=5$",
  truth=1/(1 - R(512, 1000)**R(1, 3)), tag='التوزيع الهندسي: احتمال «أكبر من»'),
# [n23-47] NEW idea (not in papers 1-10; first form f23q47): which experiment is binomial (a fixed number of independent
# trials, two outcomes, a constant probability of success, X counts the successes); source: as f23q47 (the 2008 book, the
# conditions of a binomial experiment); template 2025 #21 (which experiment is geometric): here the NEGATIVE ask, which is
# NOT binomial (f23q47: which is; u7e3q5 asks NOT binomial with the geometric draw as the answer, a die, lamps WITH
# replacement and a guessed quiz as the binomial ones): the answer draws WITHOUT replacement from a small box (the trials
# are dependent, p changes from 4/12 to 3/11), the three binomial experiments in new contexts (a printer, the lights on a
# car's route (f23's light is a geometric count of cars), the children of a family); options = one experiment per context, three binomial and one with dependent trials;
# each value = (fixed n, two outcomes, P(success) at the 1st trial, P(success) at the 2nd given a success at the 1st)
IndexQ('f13q47', U7[1], 'easy',
  r"أيُّ التجارب الآتية **لا** تُمثّل تجربة احتمالية ذات حدّين؟",
  [T('سحب $3$ قطع واحدة تلو الأخرى دون إرجاع من علبة فيها $12$ قطعة شوكولاتة، منها $4$ قطع بالبندق، ثم تسجيل عدد القطع التي بالبندق',
     (True, True, R(4, 12), R(3, 11))),
   T('طباعة $20$ صفحة بطابعة، احتمال أن تخرج كلّ صفحة غير واضحة $0.05$ باستقلال، ثم تسجيل عدد الصفحات غير الواضحة',
     (True, True, R(5, 100), R(5, 100))),
   T('مرور سيارة بـ $5$ إشارات ضوئية مستقلّة، احتمال أن تكون كلّ منها خضراء $0.4$ ، ثم تسجيل عدد الإشارات الخضراء',
     (True, True, R(4, 10), R(4, 10))),
   T('اختيار أسرة لديها $4$ أطفال، احتمال أن يكون كلّ مولود أنثى $0.5$ باستقلال، ثم تسجيل عدد الإناث بين أطفالها',
     (True, True, R(1, 2), R(1, 2)))],
  r"تجربة ذات الحدّين: عدد **ثابت** من المحاولات المستقلّة، لكلّ منها نتيجتان (نجاح أو فشل) واحتمال النجاح ثابت، والمتغيّر يعدّ مرّات النجاح." "\n"
  r"في السحب دون إرجاع تتغيّر العلبة بعد كلّ سحبة: احتمال البندق في السحبة الأولى $\dfrac{4}{12}$ ، وفي الثانية بعد سحب قطعة بالبندق $\dfrac{3}{11}$ ، فالمحاولات غير مستقلّة.",
  truth=lambda vals: only(vals, lambda v_: not (v_[0] and v_[1] and v_[2] == v_[3])), tag='تمييز تجربة ذات الحدين'),
# [N4] 2024s #24: the shaded area between two negative z values (-2.25 and -1, P(Z < 2.25) and P(Z < 1) given; figure); use 1
# as the model (full-year papers 2 and 8 shade between a negative and a positive value and the two tails): between -1.62 and
# -0.45; options = 2x2 grid: symmetry used for both bounds or for one only (P(Z < -0.45) read as 0.6736) x the shaded area or
# its complement
Q('f13q48', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، وكان: $P(Z<0.45)=0.6736$ ، و $P(Z<1.62)=0.9474$ ، فإنّ مساحة المنطقة المُظلَّلة أسفل منحنى التوزيع الطبيعي المعياري المُبيَّنة في الشكل الآتي هي:",
  [D('0.2738'), D('0.7262'), D('0.6210'), D('0.3790')],
  r"$P(-1.62<Z<-0.45)=P(Z<-0.45)-P(Z<-1.62)=(1-0.6736)-(1-0.9474)=0.3264-0.0526=0.2738$" "\n"
  r"(وبالتماثل هي نفسها $P(0.45<Z<1.62)=0.9474-0.6736=0.2738$)",
  truth=Ph(-R(45, 100)) - Ph(-R(162, 100)),
  figure=figure('f13q48', bell([(-1.62, -0.45)], [-1.62, -0.45]), 4.0, 2.4), tag='التوزيع الطبيعي: مساحة من الشكل'),
# [n21-48] NEW idea (not in papers 1-10; first form f21q48): two normal curves drawn on one axis -> compare the means and the
# standard deviations (the mean is where the curve peaks, the standard deviation its spread); source: as f21q48 (the 2008
# book, the effect of mu and sigma on the normal curve); template 2024s #24 / 2026r #23 (an item read from a drawn normal
# curve) with the ministry's "which of the following is right" stem: here the two curves share ONE centre (equal means;
# f21q48: different centres, the taller on the left), the times of two swimmers, A narrow and tall (consistent), B wide
# and low; options = 2x2 grid: mu read from the position (equal) or from the height (the taller has the larger mean) x
# sigma read from the spread (A smaller) or from the height (the taller has the larger sigma)
IndexQ('f13q49', U7[2], 'easy',
  r"يُبيّن الشكل الآتي منحنيي التوزيع الطبيعي للأزمنة (بالثواني) التي يقطع فيها كلٌّ من السبّاحَين $A$ و $B$ مسافة $50\ \text{m}$ في التدريبات، حيث: $X_A\sim N(\mu_A,\,\sigma_A^2)$ ، $X_B\sim N(\mu_B,\,\sigma_B^2)$. أيُّ الآتية صحيحة؟",
  [T(r'$\mu_A=\mu_B$ ، $\sigma_A<\sigma_B$', (0, -1)), T(r'$\mu_A=\mu_B$ ، $\sigma_A>\sigma_B$', (0, 1)),
   T(r'$\mu_A>\mu_B$ ، $\sigma_A<\sigma_B$', (1, -1)), T(r'$\mu_A>\mu_B$ ، $\sigma_A>\sigma_B$', (1, 1))],
  r"الوسط هو موقع قمّة المنحنى على المحور الأفقي: للمنحنيين القمّة نفسها، إذن $\mu_A=\mu_B$" "\n"
  r"الانحراف المعياري يحدّد انتشار المنحنى: المنحنى $A$ أضيق (وأكثر ارتفاعًا لأن المساحة تحت كلّ منحنى $1$)، إذن $\sigma_A<\sigma_B$",
  truth=lambda vals: only(vals, lambda v_: v_ == (sign(MU49_13['A'] - MU49_13['B']), sign(SG49_13['A'] - SG49_13['B']))),
  figure=figure('f13q49', fig_curves13, 4.2, 2.4), tag='التوزيع الطبيعي: مقارنة منحنيين'),
# [N7] 2026 #50: sigma from the percentage above a value (the closest table entry below, two decimals); use 2: a percentage BELOW a
# value under the mean, in a new context: juice cans N(330, sigma^2) mL, 7 % below 321 mL, P(Z < z) = 0.93 -> the book's
# entry, the closest BELOW 0.93: 1.47 (0.9292; 1.48 gives 0.9306); options = sigma, the z itself, d z, z/d
# (2026-12-08: read by the book's rule; it took the nearest entry 1.48 before, sigma 6.08, which the book's rule never gives)
Q('f13q50', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(330,\,\sigma^2)$ على كمية العصير (بالمللتر) في العبوات التي تملؤها آلة في أحد المصانع. إذا كانت $7\%$ من العبوات تحوي أقلّ من $321\ \text{mL}$ ، فإنّ قيمة الانحراف المعياري لكمية العصير في العبوات (مُقرَّبًا إلى أقرب منزلتين عشريتين) هي:",
  [D('6.12', 'mL'), D('1.47', 'mL'), D('13.23', 'mL'), D('0.16', 'mL')],
  r"$P(X<321)=0.07$ ، و $321$ أقل من الوسط، فقيمة $z$ سالبة: $P(Z<-z)=0.07 \Rightarrow P(Z<z)=0.93$ ، وأقرب قيمة أقلّ منها في الجدول $P(Z<1.47)=0.9292$" "\n"
  r"$\dfrac{321-330}{\sigma}=-1.47 \Rightarrow \sigma=\dfrac{9}{1.47}\approx6.12\ \text{mL}$",
  truth=lambda: R(str(round(float(9/zclosest(R(93, 100), ZS13)), 2))), lead=ZNOTE13, group=1, tag='التوزيع الطبيعي: إيجاد الانحراف المعياري'),
]
