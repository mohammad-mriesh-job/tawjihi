"""Full-year mock paper 44, items 26-47 (unit 5); imported by mock_fy.py. Papers 43 and 44 ask only what no question of the site asked before:
the ideas left open by papers 41 and 42, and combinations of two taught skills ([N..], NEW FORM).
The comment above each item starts with its [code]: GAP book = the 2008 student book (S2, with the page), GAP ministry = a past ministry paper
(2017-2026, essays included; m + number = a scanned 2017-2020 paper). Numbers and functions are never those of the source."""
import mpmath
import numpy as np
from sympy import symbols
from s2_helpers import *
from u5_helpers import ode_gen_ok
from fy_helpers import *

F44_28 = x + 2 - R(15, 32)*(x-1)*(5-x)               # item 29: below its chord, area between them 5
F44_35 = cos(x)*sqrt(5 + 4*sin(x))                   # item 37
u44 = symbols('u', positive=True)
a44c, f44v = symbols('a_ f_', positive=True)


def chord_fig44(fig, ax):
    """item 29: the curve of f and the segment AB above it, the region between them shaded"""
    axes_style(ax, (-0.6, 6.2), (-1.0, 8.4), ticks=False)
    f_ = lambdify(x, F44_28, 'numpy'); xs = np.linspace(1, 5, 200)
    ax.fill_between(xs, f_(xs), xs + 2, color='#9cc3ef', alpha=0.85, lw=0)
    xr = np.linspace(0.62, 5.25, 300); ax.plot(xr, f_(xr), color='#1f5fbf', lw=1.9)
    ax.plot([1, 5], [3, 7], color='#d04a1a', lw=1.7)
    ax.plot([1, 5], [3, 7], 'o', color='#222222', ms=5, zorder=6)
    ax.text(0.95, 2.25, '$A(1,\\,3)$', fontsize=11, ha='center'); ax.text(3.35, 7.25, '$B(5,\\,7)$', fontsize=11); ax.text(4.35, 3.0, '$f(x)$', color='#1f5fbf', fontsize=12)


def twice_fig44(fig, ax):
    """item 37: cos x sqrt(5 + 4 sin x) from A to C with its two regions shaded"""
    axes_style(ax, (-2.3, 5.6), (-3.0, 3.1), ticks=False)
    f_ = lambdify(x, F44_35, 'numpy'); xs = np.linspace(-np.pi/2, 3*np.pi/2, 500)
    ax.fill_between(xs, f_(xs), 0*xs, color='#9cc3ef', alpha=0.85, lw=0); ax.plot(xs, f_(xs), color='#1f5fbf', lw=1.9)
    for nm, x0, dx, dy in (('A', -np.pi/2, -0.32, 0.28), ('B', np.pi/2, 0.14, 0.28), ('C', 3*np.pi/2, 0.12, 0.28)):
        ax.plot(x0, 0, 'o', color='#d04a1a', ms=5, zorder=6); ax.text(x0 + dx, dy, f'${nm}$', fontsize=12, color='#d04a1a')
    ax.text(1.35, 2.0, '$f(x)$', color='#1f5fbf', fontsize=12)


def vee_fig44(fig, ax):
    """item 45: |x - 3| from the y-axis to x = a, the two triangles shaded (a is not drawn to scale, so 7 cannot be measured)"""
    axes_style(ax, (-1.4, 8.6), (-0.9, 5.4), ticks=False)
    xs = np.linspace(0, 6.1, 141); ax.fill_between(xs, np.abs(xs - 3), 0*xs, color='#9cc3ef', alpha=0.85, lw=0)
    xr = np.linspace(-1.1, 7.7, 353); ax.plot(xr, np.abs(xr - 3), color='#1f5fbf', lw=1.9)
    ax.plot([6.1, 6.1], [0, 3.1], color='#444444', lw=1, ls='--')
    ax.text(3, -0.62, '$3$', ha='center', fontsize=11); ax.text(6.1, -0.62, '$a$', ha='center', fontsize=12); ax.text(-0.15, -0.62, '$0$', ha='right', fontsize=11); ax.text(4.35, 2.55, '$f(x)$', color='#1f5fbf', fontsize=12)


def pos44(a_, v0, s0, t0):
    """position at t0 from the acceleration, the initial velocity and the initial position (item 28)"""
    v_ = v0 + integrate(a_.subs(t, u44), (u44, 0, t)); return s0 + integrate(v_, (t, 0, t0))


def split_area44(f_, x_, pts):
    return sum(abs(mpmath.quad(f_, mpmath.linspace(a_, b_, 5))) for a_, b_ in zip(pts, pts[1:]))


T44p = symbols('T_p', positive=True)                    # item 35: the time of the meeting


B44_1 = [
# ---------------- lesson 1
# [gap u5-l1-c] GAP book: a cos^2 and a sin^2 with UNEQUAL coefficients and a sin x cos x term: three double-angle rewrites in one integrand; S2 p. 22 ex 25. Site before: equal coefficients, or one square
# (u5e4q2, f13q30). Options = sign of the integral of sin 2x x the minus before sin^2 x dropped
Q('f44q26', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int(«0»)\,dx$ هو:", (r'5\cos^{2}x-\sin^{2}x+4\sin x\cos x', 5*cos(x)**2-sin(x)**2+4*sin(x)*cos(x))),
  [A(r'2x+\frac{3}{2}\sin 2x-\cos 2x+C', 2*x+3*sin(2*x)/2-cos(2*x)), A(r'2x+\frac{3}{2}\sin 2x+\cos 2x+C', 2*x+3*sin(2*x)/2+cos(2*x)),
   A(r'3x+\sin 2x-\cos 2x+C', 3*x+sin(2*x)-cos(2*x)), A(r'3x+\sin 2x+\cos 2x+C', 3*x+sin(2*x)+cos(2*x))],
  r"$5\cos^2x-\sin^2x=\frac52(1+\cos2x)-\frac12(1-\cos2x)=2+3\cos2x$ ، و $4\sin x\cos x=2\sin2x$" "\n"
  r"$\displaystyle\int(2+3\cos2x+2\sin2x)\,dx=2x+\frac32\sin2x-\cos2x+C$",
  truth=5*cos(x)**2-sin(x)**2+4*sin(x)*cos(x), tag='تكامل غير محدود: ثلاث متطابقات ضعف الزاوية'),
# [gap u5-l1-e] GAP book: a reciprocal square times a bracket that holds its own reciprocal: distribute, then two special integrals; S2 p. 22 ex 16, p. 103 test 6. Site before: identities, no such
# cancellation (f2q27, f4q27). Options = sign of the integral of csc^2 x the chain factor multiplied
Q('f44q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\left(4-e^{2x}\sin^{2}x\right)\csc^{2}x', csc(x)**2*(4-exp(2*x)*sin(x)**2))),
  [A(r'-4\cot x-\frac{1}{2}e^{2x}+C', -4*cot(x)-exp(2*x)/2), A(r'4\cot x-\frac{1}{2}e^{2x}+C', 4*cot(x)-exp(2*x)/2), A(r'-4\cot x-2e^{2x}+C', -4*cot(x)-2*exp(2*x)), A(r'4\cot x-2e^{2x}+C', 4*cot(x)-2*exp(2*x))],
  r"$\left(4-e^{2x}\sin^2x\right)\csc^2x=4\csc^2x-e^{2x}$ ، لأنّ $\csc^2x\sin^2x=1$" "\n"
  r"$\displaystyle\int\left(4\csc^2x-e^{2x}\right)dx=-4\cot x-\frac12e^{2x}+C$",
  truth=csc(x)**2*(4-exp(2*x)*sin(x)**2), tag='تكامل غير محدود: توزيع يختصر القاطع'),
# [gap u5-l1-f] GAP book: from the acceleration to the POSITION: two integrations, one constant from the initial velocity and one from the initial position; S2 p. 19. Site before: stops at the velocity (f14q28,
# f22q30). Options = the initial position forgotten, the initial velocity forgotten, the velocity given in place of the position
Q('f44q28', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتسارعه بالمتر لكلّ ثانية تربيع بعد $t$ ثانية: $a(t)=«0»$. إذا كان موقعه الابتدائي $2\ \text{m}$ ، وسرعته المتجهة الابتدائية $5\ \text{m/s}$ ، فإنّ موقعه بعد ثانيتين من بدء الحركة هو:", (r'12t-6', 12*t-6)),
  [O('16', 16, units='m'), O('14', 14, units='m'), O('6', 6, units='m'), O('17', 17, units='m')],
  r"$v(t)=6t^2-6t+C_1$ ، و $v(0)=5 \Rightarrow C_1=5$" "\n"
  r"$s(t)=2t^3-3t^2+5t+C_2$ ، و $s(0)=2 \Rightarrow C_2=2$ ، إذن $s(2)=16-12+10+2=16\ \text{m}$",
  truth=lambda: pos44(12*t-6, 5, 2, 2), tag='الحركة بالتكامل: من التسارع إلى الموقع'),
# [gap o5] GAP ministry: the area between a curve and its CHORD is given: the integral of f is the trapezium under the chord minus that area; 2021 #30. Site before: areas between the curve and the axis. Options = the
# area added in place of subtracted x the triangle taken for the trapezium
Q('f44q29', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $f$ والقطعة المستقيمة $\overline{AB}$ الواصلة بين نقطتين عليه. إذا كانت مساحة المنطقة المُظلَّلة $5$ وحدات مربّعة، فإنّ قيمة $\displaystyle\int_{1}^{5}f(x)\,dx$ هي:",
  [O('15', 15), O('25', 25), O('3', 3), O('13', 13)],
  r"المساحة تحت القطعة $\overline{AB}$ مساحة شبه منحرف طولا قاعدتيه $3$ و $7$ وارتفاعه $4$: $\frac12(3+7)\times4=20$" "\n"
  r"المنحنى تحت القطعة، إذن $\displaystyle\int_1^5f(x)\,dx=20-5=15$",
  truth=lambda: ig(expand(F44_28), (x, 1, 5)), figure=figure('f44q29', chord_fig44, 3.6, 3.4), tag='التكامل المحدود: مساحة بين منحنى ووتر'),
# [gap o15] GAP ministry: the integrand is a CONSTANT in e: no variable, so constant x length, and a difference of cubes cancels the length; 2021s #12. Site before: never a constant integrand of this kind.
# Options = the factors of the difference of two cubes
Q('f44q30', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{2}^{e}«0»\,dx$ هي:", (r'\frac{3}{e^{3}-8}', 3/(E**3-8))),
  [O(r'\frac{3}{e^{2}+2e+4}', 3/(E**2+2*E+4)), O(r'\frac{3}{e^{2}-2e+4}', 3/(E**2-2*E+4)), O(r'\frac{3}{e^{2}+4e+4}', 3/(E**2+4*E+4)), O(r'\frac{3}{e^{2}-4e+4}', 3/(E**2-4*E+4))],
  r"$\dfrac{3}{e^3-8}$ عدد ثابت، إذن التكامل $\dfrac{3}{e^3-8}\times(e-2)$" "\n"
  r"$e^3-8=(e-2)(e^2+2e+4)$ ، فالناتج $\dfrac{3}{e^2+2e+4}$",
  truth=lambda: 3/(E**3-8)*(E-2), tag='التكامل المحدود لثابت فيه العدد e'),
# [gap o16] GAP ministry: the given integral is not written like the wanted one: x over the cube root of x^2 IS the cube root of x; 2021s #13. Site before: properties with the same f(x) (f3q26 type). Options = the 4 in
# front ignored x the constant not multiplied by the length
Q('f44q31', U5[1], 'medium',
  F(r"إذا كان: $4\displaystyle\int_{1}^{8}\sqrt[3]{x}\,dx=45$ ، فإنّ قيمة: $\displaystyle\int_{1}^{8}\left(«0»\right)dx$ هي:", (r'3-\frac{x}{\sqrt[3]{x^{2}}}', 3-x/cbrt(x**2))),
  [O(r'\frac{39}{4}', R(39, 4)), O('-24', -24), O(r'-\frac{33}{4}', -R(33, 4)), O('-42', -42)],
  r"$\dfrac{x}{\sqrt[3]{x^2}}=x^{1-\frac23}=x^{\frac13}=\sqrt[3]{x}$ ، و $\displaystyle\int_1^8\sqrt[3]{x}\,dx=\frac{45}{4}$" "\n"
  r"$\displaystyle\int_1^8\left(3-\sqrt[3]{x}\right)dx=3(8-1)-\frac{45}{4}=21-\frac{45}{4}=\frac{39}{4}$",
  truth=lambda: ig(3-x**R(1, 3), (x, 1, 8)), tag='خصائص التكامل المحدود: تبسيط المقدار أولًا'),
# [gap o29] GAP ministry: the values of ln a and ln b are given and the limits are powers of a and b; essay 2021 Q1a1. Site before: the limits are numbers. Options = the logarithms added x ln(a^2) as (ln a)^2
Q('f44q32', U5[1], 'easy',
  r"إذا كان: $\ln a=4\ ,\ \ln b=3$ ، فإنّ قيمة $\displaystyle\int_{b}^{a^{2}}\frac{1}{x}\,dx$ هي:",
  [O('5', 5), O('11', 11), O('13', 13), O('19', 19)],
  r"$\displaystyle\int_b^{a^2}\frac1x\,dx=\Big[\ln|x|\Big]_b^{a^2}=\ln a^2-\ln b$" "\n"
  r"$2\ln a-\ln b=2(4)-3=5$",
  truth=lambda: expand_log(ig(1/t, (t, E**3, E**8)), force=True), tag='التكامل المحدود: حدود معطى لوغاريتمها'),
# [gap m3665-3c] GAP ministry: cos^4 x over sin^2 x: cos^4 = (1 - sin^2)^2 is divided into three terms: csc^2 x - 2 + sin^2 x; m3665 Q3c. Site before: one identity at a time (f16q26 type). Options = sign of the
# integral of csc^2 x the sign in the power reduction
Q('f44q33', U5[1], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\cos^{4}x}{\sin^{2}x}', cos(x)**4/sin(x)**2)),
  [A(r'-\cot x-\frac{3}{2}x-\frac{1}{4}\sin 2x+C', -cot(x)-3*x/2-sin(2*x)/4), A(r'\cot x-\frac{3}{2}x-\frac{1}{4}\sin 2x+C', cot(x)-3*x/2-sin(2*x)/4),
   A(r'-\cot x-\frac{3}{2}x+\frac{1}{4}\sin 2x+C', -cot(x)-3*x/2+sin(2*x)/4), A(r'\cot x-\frac{3}{2}x+\frac{1}{4}\sin 2x+C', cot(x)-3*x/2+sin(2*x)/4)],
  r"$\dfrac{(1-\sin^2x)^2}{\sin^2x}=\dfrac{1-2\sin^2x+\sin^4x}{\sin^2x}=\csc^2x-2+\sin^2x$" "\n"
  r"$\displaystyle\int\left(\csc^2x-2+\frac12-\frac12\cos2x\right)dx=-\cot x-\frac32x-\frac14\sin2x+C$",
  truth=cos(x)**4/sin(x)**2, tag='تكامل غير محدود: متطابقة ثم توزيع المقام'),
# [gap m4248-1b4] GAP ministry: x - 9 is a difference of squares of ROOTS: it cancels with 3 - sqrt(x) and leaves -(sqrt(x) + 3); m4248 Q1b4. Site before: the difference of two squares in x (f5q26 type), or a substitution.
# Options = the sign of the cancellation x the factor sqrt(x) - 3 left
Q('f44q34', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{4}«0»\,dx$ هي:", (r'\frac{x-9}{3-\sqrt{x}}', (x-9)/(3-sqrt(x)))),
  [O(r'-\frac{52}{3}', -R(52, 3)), O(r'\frac{52}{3}', R(52, 3)), O(r'\frac{20}{3}', R(20, 3)), O(r'-\frac{20}{3}', -R(20, 3))],
  r"$x-9=(\sqrt x-3)(\sqrt x+3) \Rightarrow \dfrac{x-9}{3-\sqrt x}=-(\sqrt x+3)$" "\n"
  r"$-\displaystyle\int_0^4\left(x^{\frac12}+3\right)dx=-\left[\frac23x^{\frac32}+3x\right]_0^4=-\left(\frac{16}{3}+12\right)=-\frac{52}{3}$",
  truth=lambda: ig(-(sqrt(x)+3), (x, 0, 4)), tag='التكامل المحدود: تحليل فرق مربعين بالجذور'),
# [gap N16] NEW FORM: TWO bodies leave one point together: they meet when the two displacements are equal, not the two velocities; skills S2 pp. 8-25 (motion by integration).
# Site before: one body only. Options = the velocities equal, one velocity integrated without dividing, the constant velocity not multiplied by t
Q('f44q35', U5[1], 'medium',
  F(r"انطلق جُسيمان من النقطة نفسها وفي اللحظة نفسها، وتحرّكا في الاتجاه نفسه على خطّ مستقيم. إذا كانت السرعة المتجهة للأول: $v_1(t)=«0»$ ، وللثاني: $v_2(t)=«1»$ ، بالمتر لكل ثانية، حيث $t$ الزمن بالثواني، فإنّ الأول يلحق بالثاني بعد:", (r'4t', 4*t), (r'2t+6', 2*t+6)),
  [O('6', 6, units='s'), O('3', 3, units='s'), O('2', 2, units='s'), O(r'\sqrt{6}', sqrt(6), units='s')],
  r"$s_1(t)=\displaystyle\int4t\,dt=2t^2$ ، $s_2(t)=\displaystyle\int(2t+6)\,dt=t^2+6t$ ، والثابتان متساويان لأنّ الانطلاق من النقطة نفسها، فنأخذهما صفرًا" "\n"
  r"$2t^2=t^2+6t \Rightarrow t(t-6)=0 \Rightarrow t=6\ \text{s}$",
  truth=lambda: max(solve(ig(4*t-2*t-6, (t, 0, T44p)), T44p)), tag='الحركة بالتكامل: جسيمان يلتقيان'),
# ---------------- lesson 2
# [gap u5-l2-c] GAP book: sec^m x tan^n x with n odd and u = sec x: one sec x tan x goes into du and tan^2 x becomes u^2 - 1; S2 p. 39 box. Site before: u = tan x, or a single tan x (u5e17q6, f19q32). Options = the
# identity's sign x the sec x of du not removed
IndexQ('f44q36', U5[2], 'medium',
  r"باستخدام التعويض: $u=\sec x$ ، فإنّ $\displaystyle\int\sec^{5}x\tan^{3}x\,dx$ يساوي:",
  [T(r'$\displaystyle\int(u^{2}-1)u^{4}\,du$', (u44**2-1)*u44**4), T(r'$\displaystyle\int(u^{2}+1)u^{4}\,du$', (u44**2+1)*u44**4), T(r'$\displaystyle\int(u^{2}-1)u^{5}\,du$', (u44**2-1)*u44**5), T(r'$\displaystyle\int(u^{2}+1)u^{5}\,du$', (u44**2+1)*u44**5)],
  r"$du=\sec x\tan x\,dx$ ، و $\sec^5x\tan^3x\,dx=\sec^4x\tan^2x\cdot(\sec x\tan x\,dx)$" "\n"
  r"$\tan^2x=\sec^2x-1=u^2-1$ ، فالتكامل $\displaystyle\int(u^2-1)u^4\,du$",
  truth=lambda vals: only(vals, lambda g_: abs(N((g_.subs(u44, sec(x))*sec(x)*tan(x)-sec(x)**5*tan(x)**3).subs(x, R(4, 5)))) < 1e-9), tag='التكامل بالتعويض: قوى القاطع والظل'),
# [gap u5-l2-f] GAP book: the total area of two regions of cos x times a root: the zeros come from cos x = 0, each piece needs the substitution, the absolute values are added; S2 p. 44 ex 39-41. Site before: limits given
# and one sign (f11q35, f29q36), or no substitution (f17q36). Options = one region only x the 4 of du not divided out
IndexQ('f44q37', U5[2], 'hard',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران: $f(x)=«0»$ ، حيث: $-\dfrac{\pi}{2}\le x\le\dfrac{3\pi}{2}$ ، ويقطع المحور $x$ في النقاط $A$ و $B$ و $C$. مساحة المنطقة المُظلَّلة بالوحدات المربّعة هي:", (r'\cos x\sqrt{5+4\sin x}', F44_35)),
  [O(r'\frac{26}{3}', R(26, 3)), O(r'\frac{13}{3}', R(13, 3)), O(r'\frac{104}{3}', R(104, 3)), O(r'\frac{52}{3}', R(52, 3))],
  r"$\cos x=0$ عند $x=-\frac{\pi}{2}\ ,\ \frac{\pi}{2}\ ,\ \frac{3\pi}{2}$ ، وبالتعويض $u=5+4\sin x$ ، $du=4\cos x\,dx$: $\displaystyle\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}f(x)\,dx=\frac14\int_1^9u^{\frac12}\,du=\frac16(27-1)=\frac{13}{3}$" "\n"
  r"وبين $\frac{\pi}{2}$ و $\frac{3\pi}{2}$ قيمة التكامل $-\dfrac{13}{3}$ ، فالمساحة: $\dfrac{13}{3}+\dfrac{13}{3}=\dfrac{26}{3}$",
  truth=lambda vals: only(vals, lambda v_: abs(split_area44(lambda q_: mpmath.cos(q_)*mpmath.sqrt(5+4*mpmath.sin(q_)), x, [-mpmath.pi/2, mpmath.pi/2, 3*mpmath.pi/2])-float(v_)) < 1e-9),
  figure=figure('f44q37', twice_fig44, 4.4, 3.0), tag='مساحة منطقتين بالتعويض'),
# [gap ES-5.2-b] GAP ministry: u = 1 + cot x under a root and the leftover cot x written u - 1; essay 2023 Q2a1. Site before: the same back-substitution in x only (u5e1q5), or no leftover (n3q7). Options = cot x written
# u + 1 x the minus of du lost
Q('f44q38', U5[2], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\csc^{2}x\cot x\sqrt{1+\cot x}', csc(x)**2*cot(x)*sqrt(1+cot(x)))),
  [A(r'-\frac{2}{5}(1+\cot x)^{\frac{5}{2}}+\frac{2}{3}(1+\cot x)^{\frac{3}{2}}+C', -R(2, 5)*(1+cot(x))**R(5, 2)+R(2, 3)*(1+cot(x))**R(3, 2)), A(r'-\frac{2}{5}(1+\cot x)^{\frac{5}{2}}-\frac{2}{3}(1+\cot x)^{\frac{3}{2}}+C', -R(2, 5)*(1+cot(x))**R(5, 2)-R(2, 3)*(1+cot(x))**R(3, 2)),
   A(r'\frac{2}{5}(1+\cot x)^{\frac{5}{2}}-\frac{2}{3}(1+\cot x)^{\frac{3}{2}}+C', R(2, 5)*(1+cot(x))**R(5, 2)-R(2, 3)*(1+cot(x))**R(3, 2)), A(r'\frac{2}{5}(1+\cot x)^{\frac{5}{2}}+\frac{2}{3}(1+\cot x)^{\frac{3}{2}}+C', R(2, 5)*(1+cot(x))**R(5, 2)+R(2, 3)*(1+cot(x))**R(3, 2))],
  r"$u=1+\cot x$ ، $du=-\csc^2x\,dx$ ، $\cot x=u-1$: $-\displaystyle\int(u-1)u^{\frac12}\,du=-\int\left(u^{\frac32}-u^{\frac12}\right)du$" "\n"
  r"$-\frac25u^{\frac52}+\frac23u^{\frac32}+C=-\frac25(1+\cot x)^{\frac52}+\frac23(1+\cot x)^{\frac32}+C$",
  truth=csc(x)**2*cot(x)*sqrt(1+cot(x)), tag='التكامل بالتعويض: عامل مثلثي متبقٍّ'),
# [gap o28] GAP ministry: the unknown is the upper LIMIT of a trigonometric substitution: the result is an equation in tan a, then the angle in its interval; essay 2021 Q1b2. Site before: the unknown limit in polynomials or ln
# (f36q26 type). Options = the lower limit forgotten, the root taken as 1, the special values confused
Q('f44q39', U5[2], 'hard',
  F(r"إذا كان: $\displaystyle\int_{0}^{a}«0»\,dx=\ln 2$ ، حيث: $0<a<\dfrac{\pi}{2}$ ، فإنّ قيمة $a$ هي:", (r'\frac{\sec^{2}x}{\sqrt{3}+\tan x}', sec(x)**2/(sqrt(3)+tan(x)))),
  [O(r'\frac{\pi}{3}', P/3), O(r'\frac{\pi}{12}', P/12), O(r'\frac{\pi}{4}', P/4), O(r'\frac{\pi}{6}', P/6)],
  r"$\Big[\ln|\sqrt3+\tan x|\Big]_0^a=\ln\dfrac{\sqrt3+\tan a}{\sqrt3}=\ln2$" "\n"
  r"$\sqrt3+\tan a=2\sqrt3 \Rightarrow \tan a=\sqrt3 \Rightarrow a=\dfrac{\pi}{3}$",
  truth=lambda: atan(solve((sqrt(3)+t)/sqrt(3)-2, t)[0]), tag='التكامل بالتعويض: إيجاد حد مجهول هو زاوية'),
# [gap m3609-2a1] GAP ministry: the bracket is first turned into ONE power by the double angle (1 + cos 2x = 2 cos^2 x), its 3 also on the 2; m3609 Q2a1. Site before: u = 1 + cos 2x (f12q32), or a single power (f9q32 type).
# Options = the minus of (cos x)' x the 2 not raised to the power
Q('f44q40', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'(1+\cos 2x)^{3}\sin x', sin(x)*(1+cos(2*x))**3)),
  [A(r'-\frac{8}{7}\cos^{7}x+C', -8*cos(x)**7/7), A(r'\frac{8}{7}\cos^{7}x+C', 8*cos(x)**7/7), A(r'-\frac{2}{7}\cos^{7}x+C', -2*cos(x)**7/7), A(r'\frac{2}{7}\cos^{7}x+C', 2*cos(x)**7/7)],
  r"$1+\cos2x=2\cos^2x \Rightarrow (1+\cos2x)^3=8\cos^6x$" "\n"
  r"$\displaystyle\int8\cos^6x\sin x\,dx$ ، $u=\cos x$ ، $du=-\sin x\,dx$: $-8\displaystyle\int u^6\,du=-\frac87\cos^7x+C$",
  truth=sin(x)*(1+cos(2*x))**3, tag='التكامل بالتعويض بعد ضعف الزاوية'),
# [gap m3609-2a2] GAP ministry: the numerator 1 + ln x is the derivative of x ln x in the denominator; m3609 Q2a2. Site before: derivatives of polynomials, exponentials or ln x alone. Options = the lower limit taken as zero x
# e ln e taken as 1
Q('f44q41', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{1}^{e}«0»\,dx$ هي:", (r'\frac{1+\ln x}{3+x\ln x}', (1+log(x))/(3+x*log(x)))),
  [O(r'\ln\left(\frac{e+3}{3}\right)', log((E+3)/3)), O(r'\ln(e+3)', log(E+3)), O(r'\ln\left(\frac{4}{3}\right)', log(R(4, 3))), O(r'\ln 4', log(4))],
  r"$(3+x\ln x)'=\ln x+x\cdot\dfrac1x=1+\ln x$ ، وهو البسط، فالتكامل $\Big[\ln|3+x\ln x|\Big]_1^e$" "\n"
  r"$\ln(3+e)-\ln3=\ln\left(\dfrac{e+3}{3}\right)$",
  truth=lambda: (lambda g_: log(g_.subs(x, E))-log(g_.subs(x, 1)))(3+x*log(x)), tag='التكامل المحدود: بسط هو مشتقة المقام'),
# ---------------- lesson 3
# [gap u5-l3-e] GAP book: a trigonometric substitution that leads to a REPEATED factor, so the answer mixes a logarithm with csc x; S2 p. 57 ex 30, 40. Site before: a substitution with different factors (f34q28, f39q33), or a repeated
# factor without a substitution (f4q33). Options = the signs of the logarithms x the sign of the integral of u^-2
Q('f44q42', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ ، حيث: $0<x<\pi$ ، هو:", (r'\frac{\cos x}{(1+\sin x)\sin^{2}x}', cos(x)/(sin(x)**2*(1+sin(x))))),
  [A(r'\ln\left(\frac{1+\sin x}{\sin x}\right)-\csc x+C', log((1+sin(x))/sin(x))-csc(x)), A(r'\ln\left(\frac{\sin x}{1+\sin x}\right)-\csc x+C', log(sin(x)/(1+sin(x)))-csc(x)),
   A(r'\ln\left(\frac{1+\sin x}{\sin x}\right)+\csc x+C', log((1+sin(x))/sin(x))+csc(x)), A(r'\ln\left(\frac{\sin x}{1+\sin x}\right)+\csc x+C', log(sin(x)/(1+sin(x)))+csc(x))],
  r"$u=\sin x$: $\displaystyle\int\frac{du}{u^2(1+u)}$ ، و $\dfrac{1}{u^2(1+u)}=-\dfrac1u+\dfrac{1}{u^2}+\dfrac{1}{1+u}$" "\n"
  r"$-\ln u-\dfrac1u+\ln(1+u)+C=\ln\left(\dfrac{1+\sin x}{\sin x}\right)-\csc x+C$",
  truth=cos(x)/(sin(x)**2*(1+sin(x))), tag='الكسور الجزئية بعد التعويض: عامل مكرر'),
# ---------------- lesson 4
# [gap m3665-2b] GAP ministry: e^x times a PRODUCT sin x cos x: the double angle first, then the cyclic parts; m3665 Q2b. Site before: e^(ax) sin bx given ready (f17q34). Options = the sign inside the bracket x the 1/2 of the double
# angle lost
Q('f44q43', U5[4], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'10e^{x}\sin x\cos x', 10*exp(x)*sin(x)*cos(x))),
  [A(r'e^{x}(\sin 2x-2\cos 2x)+C', exp(x)*(sin(2*x)-2*cos(2*x))), A(r'e^{x}(\sin 2x+2\cos 2x)+C', exp(x)*(sin(2*x)+2*cos(2*x))), A(r'2e^{x}(\sin 2x-2\cos 2x)+C', 2*exp(x)*(sin(2*x)-2*cos(2*x))), A(r'2e^{x}(\sin 2x+2\cos 2x)+C', 2*exp(x)*(sin(2*x)+2*cos(2*x)))],
  r"$10e^x\sin x\cos x=5e^x\sin2x$ ، وليكن $I=\displaystyle\int e^x\sin2x\,dx=e^x\sin2x-2\int e^x\cos2x\,dx=e^x\sin2x-2e^x\cos2x-4I$" "\n"
  r"$5I=e^x(\sin2x-2\cos2x)$ ، وهو التكامل المطلوب، فالناتج $e^x(\sin2x-2\cos2x)+C$",
  truth=10*exp(x)*sin(x)*cos(x), tag='التكامل بالأجزاء الدوري بعد ضعف الزاوية'),
# [gap m5989-45] GAP ministry: two integrals of f are given and their SUM is the by-parts bracket, so f at the end point follows; m5989 #45. Site before: the bracket gives the integral, never the value of f (f5q34 type). Options = the
# integrals subtracted x the sine of pi/6 forgotten
Q('f44q44', U5[4], 'medium',
  r"إذا كان: $\displaystyle\int_{0}^{\frac{\pi}{6}}f'(x)\sin x\,dx=3$ ، $\displaystyle\int_{0}^{\frac{\pi}{6}}f(x)\cos x\,dx=4$ ، فإنّ قيمة $f\left(\frac{\pi}{6}\right)$ هي:",
  [O('14', 14), O('-2', -2), O('7', 7), O('-1', -1)],
  r"بالأجزاء: $\displaystyle\int_0^{\frac{\pi}{6}}f(x)\cos x\,dx=\Big[f(x)\sin x\Big]_0^{\frac{\pi}{6}}-\int_0^{\frac{\pi}{6}}f'(x)\sin x\,dx$" "\n"
  r"$4=\dfrac12f\left(\dfrac{\pi}{6}\right)-0-3 \Rightarrow f\left(\dfrac{\pi}{6}\right)=14$",
  truth=lambda: solve(f44v*sin(P/6)-3-4, f44v)[0], tag='التكامل بالأجزاء: إيجاد قيمة الاقتران'),
# ---------------- lesson 5
# [gap o7] GAP ministry: the area of two regions is given and the END of the interval is unknown: two triangles of |x - 3|, a quadratic with one accepted root; 2022 (old curriculum) #15. Site before: the area asked, or a constant in the rule
# (f23q36 type). Options = a - 3 given for a x the first triangle ignored
Q('f44q45', U5[5], 'medium',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران: $f(x)=«0»$. إذا كان مجموع مساحتي المنطقتين المُظلَّلتين $\dfrac{25}{2}$ وحدة مربّعة، فإنّ قيمة الثابت $a$ هي:", (r'|x-3|', Abs(x-3))),
  [O('7', 7), O('4', 4), O('8', 8), O('5', 5)],
  r"المثلث الأوّل قاعدته من $0$ إلى $3$ وارتفاعه $f(0)=3$ ، ومساحته $\dfrac92$ ، فمساحة الثاني $\dfrac{25}{2}-\dfrac92=8$" "\n"
  r"المثلث الثاني قاعدته $a-3$ وارتفاعه $f(a)=a-3$: $\dfrac{(a-3)^2}{2}=8 \Rightarrow a-3=4 \Rightarrow a=7$",
  truth=lambda: max(solve(ig(3-x, (x, 0, 3))+expand(ig(x-3, (x, 3, a44c)))-R(25, 2), a44c)), figure=figure('f44q45', vee_fig44, 4.2, 2.9), tag='مساحة منطقتين: إيجاد نهاية الفترة'),
# ---------------- lesson 6
# [gap ES-5.6-c] GAP ministry: four terms grouped with y AND 1/y: a common denominator in the bracket, then y dy/(y^2 + 1); essay 2024 supplementary Q3b. Site before: grouping with y + 1 or y - 1 only (f2q37, f27q37). Options = the 1/2
# of the logarithm lost x e^(A + C) written e^A + C; all four pass through the point
Q('f44q46', U5[6], 'hard',
  r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=xy+\dfrac{x}{y}+y+\dfrac{1}{y}$ ، حيث $y>0$ ، الذي يُحقّق النقطة $(0,\,1)$ هو:",
  [O(r'y^{2}=2e^{x^{2}+2x}-1', y**2-2*exp(x**2+2*x)+1, 'rel'), O(r'y^{2}=2e^{\frac{x^{2}}{2}+x}-1', y**2-2*exp(x**2/2+x)+1, 'rel'), O(r'y^{2}=e^{x^{2}+2x}', y**2-exp(x**2+2*x), 'rel'), O(r'y^{2}=e^{\frac{x^{2}}{2}+x}', y**2-exp(x**2/2+x), 'rel')],
  r"$\dfrac{dy}{dx}=(x+1)\left(y+\dfrac1y\right)=(x+1)\cdot\dfrac{y^2+1}{y} \Rightarrow \dfrac{y}{y^2+1}\,dy=(x+1)\,dx$" "\n"
  r"$\dfrac12\ln(y^2+1)=\dfrac{x^2}{2}+x+C$ ، ومن $(0,\,1)$: $C=\dfrac12\ln2$ ، إذن $y^2+1=2e^{x^2+2x}$",
  truth=lambda: (lambda s_: y**2-s_)(expand(exp(2*ig(x+1, (x, 0, x))+log(2))-1)), tag='المعادلات التفاضلية: تجميع فيه y ومقلوبها'),
# [gap o25] GAP ministry: the equation separates at once, but the x side needs the DOUBLE ANGLE twice: 8 sin^2 x cos^2 x = 1 - cos 4x; essay 2022. Site before: one double angle (f38q37 type). Options = sign of the power reduction x the
# 1/2 of the first double angle not squared
IndexQ('f44q47', U5[6], 'hard',
  r"الحلّ العامّ للمعادلة التفاضلية: $\sec^{2}x\,dy-8\sin^{2}x\,dx=0$ هو:",
  [O(r'y=x-\frac{1}{4}\sin 4x+C', y-x+sin(4*x)/4-Cc, 'rel'), O(r'y=x+\frac{1}{4}\sin 4x+C', y-x-sin(4*x)/4-Cc, 'rel'), O(r'y=2x-\frac{1}{2}\sin 4x+C', y-2*x+sin(4*x)/2-Cc, 'rel'), O(r'y=2x+\frac{1}{2}\sin 4x+C', y-2*x-sin(4*x)/2-Cc, 'rel')],
  r"$dy=8\sin^2x\cos^2x\,dx=2(2\sin x\cos x)^2\,dx=2\sin^22x\,dx$" "\n"
  r"$2\sin^22x=1-\cos4x \Rightarrow y=\displaystyle\int(1-\cos4x)\,dx=x-\dfrac14\sin4x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, 8*sin(x)**2*cos(x)**2)), tag='المعادلات التفاضلية: ضعف الزاوية مرتين'),
]
