"""Full-year mock paper 44, items 3-24 (unit 3); imported by mock_fy.py. Papers 43 and 44 ask only what no question of the site asked before:
the ideas left open by papers 41 and 42, and combinations of two taught skills ([N..], NEW FORM).
The comment above each item starts with its [code]: GAP book = the 2008 student book (S1, with the page), GAP ministry = a past ministry paper
(2017-2026, essays included; m + number = a scanned 2017-2020 paper). Numbers and functions are never those of the source."""
import math
import numpy as np
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
F44_3 = 2*sqrt(x)                                    # item 4
Nn44 = symbols('N', positive=True)                   # item 7
a44_ = symbols('a', real=True)                       # item 8
n44_ = symbols('n', positive=True)                   # item 12


def corner44(f_, x0):
    """the quadrilateral of the tangent (through its y-intercept), the normal (through its x-intercept) and the two positive axes (item 4)"""
    y0, m_ = f_.subs(x, x0), Dx(f_).subs(x, x0)
    return [(0, 0), (x0 + m_*y0, 0), (x0, y0), (0, y0 - m_*x0)]


def shoelace44(pts):
    return Abs(sum(a_[0]*b_[1] - b_[0]*a_[1] for a_, b_ in zip(pts, pts[1:] + pts[:1])))/2


def corner_fig44(fig, ax):
    axes_style(ax, (-1.6, 4.3), (-0.8, 4.4), ticks=False)
    from matplotlib.patches import Polygon
    pts = [(float(a_), float(b_)) for a_, b_ in corner44(F44_3, 1)]
    ax.add_patch(Polygon(pts, closed=True, fc='#9cc3ef', ec='none', alpha=0.85))
    xs = np.linspace(0, 4.0, 300); ax.plot(xs, 2*np.sqrt(xs), color='#1f5fbf', lw=1.9)
    ax.plot([-1.4, 3.1], [-0.4, 4.1], color='#d04a1a', lw=1.5); ax.plot([-0.7, 3.6], [3.7, -0.6], color='#2e7d32', lw=1.5)
    ax.plot(1, 2, 'o', color='#222222', ms=5, zorder=6)
    ax.text(3.35, 3.2, '$f(x)$', color='#1f5fbf', fontsize=12); ax.text(-0.12, -0.12, '$0$', ha='right', va='top', fontsize=11)


def normal44(xt, yt, t0):
    """the normal of a parametric curve at a general t0, written L - R = 0 (item 8)"""
    m_ = (diff(yt, t)/diff(xt, t)).subs(t, t0)
    return expand(m_*(y - yt.subs(t, t0)) + (x - xt.subs(t, t0)))


def tent44(c_):
    """triangle of the y-axis and the tangents to x = y^2 - c y at its two points on the y-axis (item 17)"""
    lines = [y0 + x/(2*y0 - c_) for y0 in (0, c_)]
    xi = solve(lines[0] - lines[1], x)[0]
    return Abs(c_*xi)/2


def iso_fig44(fig, ax):
    """item 22: O, C on y = 2x^2 and B on the x-axis with OC = BC"""
    axes_style(ax, (-0.35, 2.35), (-0.45, 2.6), ticks=False)
    from matplotlib.patches import Polygon, Arc
    cx, cy = 0.95, 2*0.95**2
    ax.add_patch(Polygon([(0, 0), (cx, cy), (2*cx, 0)], closed=True, fc='#9cc3ef', ec='#333333', lw=1.4, alpha=0.85))
    xs = np.linspace(-0.25, 1.12, 200); ax.plot(xs, 2*xs**2, color='#1f5fbf', lw=1.9)
    ax.add_patch(Arc((0, 0), 0.62, 0.62*2.95/2.7, theta1=0, theta2=math.degrees(math.atan2(cy*2.7, cx*2.95)), color='#333333', lw=1.1))
    ax.text(0.33, 0.14, r'$\theta$', fontsize=13); ax.text(cx + 0.07, cy + 0.02, '$C$', fontsize=12); ax.text(2*cx, -0.27, '$B$', fontsize=12, ha='center'); ax.text(-0.13, -0.27, '$O$', fontsize=12)
    ax.text(0.42, 2.3, r'$y=2x^2$', color='#1f5fbf', fontsize=11)


def trap_fig44(fig, ax):
    """item 23: DE parallel to BC moves down; the remaining quadrilateral DBCE shaded"""
    from matplotlib.patches import Polygon
    ax.set_aspect('equal'); ax.axis('off')
    A_, B_, C_, D_, E_ = (0, 12), (-5, 0), (5, 0), (-2.1, 6.96), (2.1, 6.96)
    ax.add_patch(Polygon([D_, B_, C_, E_], closed=True, fc='#9cc3ef', ec='none', alpha=0.85))
    ax.add_patch(Polygon([A_, B_, C_], closed=True, fc='none', ec='#1f5fbf', lw=1.8)); ax.plot([D_[0], E_[0]], [D_[1], E_[1]], color='#d04a1a', lw=1.8)
    for p_, nm, dx, dy in ((A_, 'A', 0, 0.35), (B_, 'B', -0.7, -0.5), (C_, 'C', 0.35, -0.5), (D_, 'D', -1.0, 0.0), (E_, 'E', 0.4, 0.0)):
        ax.text(p_[0] + dx, p_[1] + dy, f'${nm}$', fontsize=12, ha='center' if nm == 'A' else 'left')
    ax.annotate('', xy=(0, 5.2), xytext=(0, 6.9), arrowprops=dict(arrowstyle='-|>', color='#d04a1a', lw=1.5))
    ax.text(0, -1.15, '$10$', fontsize=11, ha='center')
    ax.set_xlim(-6.6, 6.6); ax.set_ylim(-1.7, 13.4)


ap44 = symbols('a', real=True)                          # item 5: the constant of the second curve


A44_2 = [
# ---------------- lesson 1
# [gap p15] GAP ministry: a body thrown up from a height: the velocity when it REACHES THE GROUND: the positive root of s = 0, a negative velocity; 2021s #28, 2020 #22, m3642 Q5c3. Site before: the velocity
# on returning to the start (f12q9, f36q10). Options = the sign x the return to the height of the throw taken for the ground
Q('f44q3', U3[1], 'medium',
  r"قُذِف جسم رأسيًّا إلى الأعلى من سطح بناية، فكان ارتفاعه عن سطح الأرض بالأمتار: $s(t)=60+20t-5t^{2}$ ، حيث $t$ الزمن بالثواني. سرعة الجسم المتجهة لحظة وصوله إلى سطح الأرض هي:",
  [O('-40', -40, units='m/s'), O('40', 40, units='m/s'), O('-20', -20, units='m/s'), O('20', 20, units='m/s')],
  r"$60+20t-5t^2=0 \Rightarrow t^2-4t-12=0 \Rightarrow (t-6)(t+2)=0 \Rightarrow t=6\ \text{s}$" "\n"
  r"$v(t)=20-10t \Rightarrow v(6)=-40\ \text{m/s}$",
  truth=lambda: diff(60+20*t-5*t**2, t).subs(t, max(solve(60+20*t-5*t**2, t))), tag='الحركة: السرعة لحظة الوصول إلى الأرض'),
# [gap m3642-3b] GAP ministry: the QUADRILATERAL of the tangent, the normal and the two positive axes; m3642 Q3b. Site before: the triangle with the x-axis (f41q10). Options = the triangle of the normal with
# the axes, the triangle with the x-axis, the triangle with the y-axis
Q('f44q4', U3[1], 'hard',
  F(r"يُبيّن الشكل الآتي منحنى الاقتران: $f(x)=«0»$ ، والمماس والعمودي على المماس لمنحناه عند النقطة $(1,\,2)$. مساحة الشكل الرباعي المُظلَّل المحصور بين المماس والعمودي والمحورين الإحداثيين بالوحدات المربّعة هي:", (r'2\sqrt{x}', F44_3)),
  [O(r'\frac{7}{2}', R(7, 2)), O(r'\frac{9}{2}', R(9, 2)), O('4', 4), O('1', 1)],
  r"$f'(x)=\dfrac{1}{\sqrt x} \Rightarrow f'(1)=1$: المماس $y=x+1$ يقطع المحور $y$ عند $1$ ، والعمودي $y=3-x$ يقطع المحور $x$ عند $3$ والمحور $y$ عند $3$" "\n"
  r"مساحة مثلث العمودي مع المحورين $\frac12\times3\times3=\frac92$ ، ومنها مثلث فوق المماس مساحته $\frac12\times2\times1=1$ ، فالباقي $\frac92-1=\frac72$",
  truth=lambda: shoelace44(corner44(F44_3, 1)), figure=figure('f44q4', corner_fig44, 3.9, 3.4), tag='مساحة شكل رباعي بين المماس والعمودي والمحورين'),
# [gap N14] NEW FORM: the tangents of TWO curves at their common point are perpendicular: the product of the two derivatives is -1; skills S1 pp. 78-92 (tangent, normal). Site
# before: one curve and a given line. Options = the sign of -1 lost x the reciprocal not taken
Q('f44q5', U3[1], 'medium',
  F(r"يتقاطع منحنيا الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، حيث $a$ ثابت، عند النقطة $(0,\,1)$. إذا كان مماسا المنحنيين عند هذه النقطة متعامدين، فإنّ قيمة $a$ هي:", (r'e^{4x}', exp(4*x)), (r'\cos x+ax', cos(x)+ap44*x, {'a': ap44})),
  [O(r'-\frac{1}{4}', -R(1, 4)), O(r'\frac{1}{4}', R(1, 4)), O('-4', -4), O('4', 4)],
  r"$f'(x)=4e^{4x} \Rightarrow f'(0)=4$ ، $g'(x)=-\sin x+a \Rightarrow g'(0)=a$" "\n"
  r"تعامد المماسين: $4\times a=-1 \Rightarrow a=-\dfrac14$",
  truth=lambda: solve(Dx(exp(4*x)).subs(x, 0)*Dx(cos(x)+ap44*x).subs(x, 0)+1, ap44)[0], tag='تعامد مماسي منحنيين عند تقاطعهما'),
# ---------------- lesson 2
# [gap p20] GAP ministry: a quotient whose f(2) and f'(2) are both READ from the equation of the tangent; 2020 #20, 2021 #7. Site before: the values given, or read from a graph (f20q11, f28q11). Options = the order
# in the numerator x the denominator not squared
Q('f44q6', U3[2], 'medium',
  r"إذا كان المستقيم $y=3x-2$ مماسًّا لمنحنى الاقتران $f$ عندما $x=2$ ، وكان: $h(x)=\dfrac{x^{2}}{f(x)}$ ، فإنّ $h'(2)$ تساوي:",
  [O(r'\frac{1}{4}', R(1, 4)), O(r'-\frac{1}{4}', -R(1, 4)), O('1', 1), O('-1', -1)],
  r"نقطة التماس على المستقيم: $f(2)=3(2)-2=4$ ، وميل المماس: $f'(2)=3$" "\n"
  r"$h'(2)=\dfrac{2x\,f(x)-x^2f'(x)}{\big(f(x)\big)^2}\bigg|_{x=2}=\dfrac{16-12}{16}=\dfrac14$",
  truth=lambda: Dx(x**2/(3*x-2)).subs(x, 2), tag='مشتقة القسمة: قيم من معادلة المماس'),
# ---------------- lesson 3
# [gap b3.3-3] GAP book: exponential growth where the rate is given and the TIME is asked in terms of the constant N: an equation solved with a logarithm; S1 p. 120 ex 26. Site before: the time given and N
# asked (f2q10, f25q10). Options = the factor 0.25 lost x multiplied by it in place of dividing
Q('f44q7', U3[3], 'medium',
  r"يُمثّل الاقتران: $A(t)=Ne^{0.25t}$ كتلة فطر (بالغرام) بعد $t$ ساعة من بدء نموّه في مختبر. إذا كان معدّل نموّ كتلته بعد $k$ ساعة هو $5\ \text{g/h}$ ، حيث $0<N<20$ ، فإنّ قيمة $k$ بدلالة الثابت $N$ هي:",
  [O(r'4\ln\left(\frac{20}{N}\right)', 4*log(20/Nn44), sym={'N': Nn44}), O(r'4\ln\left(\frac{5}{N}\right)', 4*log(5/Nn44), sym={'N': Nn44}),
   O(r'\frac{1}{4}\ln\left(\frac{20}{N}\right)', log(20/Nn44)/4, sym={'N': Nn44}), O(r'\frac{1}{4}\ln\left(\frac{5}{N}\right)', log(5/Nn44)/4, sym={'N': Nn44})],
  r"$A'(t)=0.25Ne^{0.25t} \Rightarrow 0.25Ne^{0.25k}=5 \Rightarrow e^{0.25k}=\dfrac{20}{N}$" "\n"
  r"$0.25k=\ln\left(\dfrac{20}{N}\right) \Rightarrow k=4\ln\left(\dfrac{20}{N}\right)$",
  truth=lambda: solve(diff(Nn44*exp(t/4), t)-5, t)[0], tag='معدل التغير: إيجاد الزمن بدلالة ثابت'),
# [gap b3.3-5] GAP book: the normal at a GENERAL point of a parametric curve: the letter a stays in the equation; S1 p. 122 ex 46, p. 92 ex 23. Site before: a number for t (f33q14). Options = the minus
# forgotten, the tangent, the reciprocal forgotten
Q('f44q8', U3[3], 'medium',
  r"معادلة العمودي على المماس لمنحنى المعادلتين الوسيطيتين: $x=2t$ ، $y=t^{2}$ عند النقطة $(2a,\ a^{2})$ ، حيث $a\ne0$ ، هي:",
  [O('x+ay=2a+a^{3}', x+a44_*y-2*a44_-a44_**3, 'rel', sym={'a': a44_}), O('x-ay=2a-a^{3}', x-a44_*y-2*a44_+a44_**3, 'rel', sym={'a': a44_}),
   O('y=ax-a^{2}', y-a44_*x+a44_**2, 'rel', sym={'a': a44_}), O('y=-ax+3a^{2}', y+a44_*x-3*a44_**2, 'rel', sym={'a': a44_})],
  r"$\dfrac{dy}{dx}=\dfrac{2t}{2}=t$ ، وعند النقطة $t=a$ ، فميل المماس $a$ وميل العمودي $-\dfrac1a$" "\n"
  r"$y-a^2=-\dfrac1a(x-2a) \Rightarrow ay-a^3=-x+2a \Rightarrow x+ay=2a+a^3$",
  truth=lambda: normal44(2*t, t**2, a44_), tag='العمودي على مماس منحنى وسيطي عند نقطة عامة'),
# [gap b3.3-6] GAP book: f'' of a composite whose inside is NOT linear: the first derivative is a product, so the second needs the product rule and the chain rule; S1 p. 121 ex 29. Site before: cos 2x (f39q14).
# Options = the product rule forgotten, the second factor 2x lost, the sign of (cos u)'
Q('f44q9', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''(x)$ هي:", (r'\sin(x^{2})', sin(x**2))),
  [O(r'2\cos(x^{2})-4x^{2}\sin(x^{2})', 2*cos(x**2)-4*x**2*sin(x**2)), O(r'-4x^{2}\sin(x^{2})', -4*x**2*sin(x**2)),
   O(r'2\cos(x^{2})-2x\sin(x^{2})', 2*cos(x**2)-2*x*sin(x**2)), O(r'2\cos(x^{2})+4x^{2}\sin(x^{2})', 2*cos(x**2)+4*x**2*sin(x**2))],
  r"$f'(x)=2x\cos(x^2)$ ، وهو ضرب اقترانين" "\n"
  r"$f''(x)=2\cos(x^2)+2x\cdot\big(-2x\sin(x^2)\big)=2\cos(x^2)-4x^2\sin(x^2)$",
  truth=lambda: Dx(Dx(sin(x**2))), tag='المشتقة الثانية لاقتران مركب'),
# [gap p8] GAP ministry: only the RULE of f' is given, f itself is unknown; f'(h(x)) h'(x) simplifies by an identity to a number; 2021s #24. Site before: f'(h(x)) by numbers (f32q14). Options = sign of (cot x)' x
# the 9 lost in the denominator
Q('f44q10', U3[3], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، $h(x)=«1»$ ، حيث $0<x<\pi$ ، فإنّ $(f\circ h)'(x)$ تساوي:", (r'\frac{1}{9+x^{2}}', 1/(9+x**2)), (r'3\cot x', 3*cot(x))),
  [O(r'-\frac{1}{3}', -R(1, 3)), O(r'\frac{1}{3}', R(1, 3)), O('-3', -3), O('3', 3)],
  r"$(f\circ h)'(x)=f'\big(h(x)\big)\cdot h'(x)=\dfrac{1}{9+9\cot^2x}\times(-3\csc^2x)$" "\n"
  r"$9+9\cot^2x=9\csc^2x$ ، إذن الناتج $\dfrac{-3\csc^2x}{9\csc^2x}=-\dfrac13$",
  truth=lambda: simplify((1/(9+x**2)).subs(x, 3*cot(x))*Dx(3*cot(x))), tag='قاعدة السلسلة: قاعدة المشتقة فقط معطاة'),
# [gap p24] GAP ministry: a root INSIDE a root: the chain rule twice in one derivative; essay 2022s. Site before: one root of a sum (f33q14 type), never nested. Options = the 3 of the inner root lost x the 1/2 of
# the outer root lost
Q('f44q11', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(1)$ تساوي:", (r'\sqrt{2x+\sqrt{3x+1}}', sqrt(2*x+sqrt(3*x+1)))),
  [O(r'\frac{11}{16}', R(11, 16)), O(r'\frac{9}{16}', R(9, 16)), O(r'\frac{11}{8}', R(11, 8)), O(r'\frac{9}{8}', R(9, 8))],
  r"$f'(x)=\dfrac{2+\dfrac{3}{2\sqrt{3x+1}}}{2\sqrt{2x+\sqrt{3x+1}}}$" "\n"
  r"عند $x=1$: $\sqrt{3x+1}=2$ ، و $f(1)=\sqrt{2+2}=2$ ، إذن $f'(1)=\dfrac{2+\frac34}{4}=\dfrac{11}{16}$",
  truth=lambda: Dx(sqrt(2*x+sqrt(3*x+1))).subs(x, 1), tag='قاعدة السلسلة: جذر داخل جذر'),
# [gap m5989-16] GAP ministry: the derivative of a power n of a trigonometric bracket, written THROUGH y; m5989 #16. Site before: a numerical power, the answer in x only. Options = sign x tan in place of sec
IndexQ('f44q12', U3[3], 'hard',
  r"إذا كان: $y=(\sec x-\tan x)^{n}$ ، حيث $n$ عدد صحيح موجب، و $\cos x\ne0$ ، فإنّ $\dfrac{dy}{dx}$ تساوي:",
  [O(r'-n\,y\sec x', -n44_*y*sec(x), sym={'n': n44_}), O(r'n\,y\sec x', n44_*y*sec(x), sym={'n': n44_}), O(r'-n\,y\tan x', -n44_*y*tan(x), sym={'n': n44_}), O(r'n\,y\tan x', n44_*y*tan(x), sym={'n': n44_})],
  r"$\dfrac{dy}{dx}=n(\sec x-\tan x)^{n-1}(\sec x\tan x-\sec^2x)=-n(\sec x-\tan x)^{n-1}\cdot\sec x(\sec x-\tan x)$" "\n"
  r"$=-n\sec x(\sec x-\tan x)^{n}=-n\,y\sec x$",
  truth=lambda vals: only(vals, lambda e_: all(abs(N((Dx((sec(x)-tan(x))**k_)-e_.subs({n44_: k_, y: (sec(x)-tan(x))**k_})).subs(x, q_))) < 1e-9 for k_ in (2, 3) for q_ in (R(1, 3), 1))), tag='قاعدة السلسلة: المشتقة بدلالة y'),
# ---------------- lesson 4
# [gap b3.4-4] GAP book: dy/dx of a parametric curve written with x and y, not t; S1 p. 134 ex 37-39. Site before: a number or a function of t (f7q15, f25q14). Options = the coefficients 3 and 2 not divided,
# dx/dy, the sign of an ellipse
IndexQ('f44q13', U3[4], 'medium',
  r"إذا كان: $x=3\sec t$ ، $y=2\tan t$ ، حيث: $0<t<\dfrac{\pi}{2}$ ، فإنّ $\dfrac{dy}{dx}$ بدلالة $x$ و $y$ هي:",
  [O(r'\frac{4x}{9y}', 4*x/(9*y)), O(r'\frac{2x}{3y}', 2*x/(3*y)), O(r'\frac{9y}{4x}', 9*y/(4*x)), O(r'-\frac{4x}{9y}', -4*x/(9*y))],
  r"$\dfrac{dy}{dx}=\dfrac{2\sec^2t}{3\sec t\tan t}=\dfrac{2\sec t}{3\tan t}$ ، و $\sec t=\dfrac x3\ ,\ \tan t=\dfrac y2$" "\n"
  r"$\dfrac{dy}{dx}=\dfrac{2\cdot\frac x3}{3\cdot\frac y2}=\dfrac{4x}{9y}$",
  truth=lambda vals: only(vals, lambda e_: simplify(e_.subs({x: 3*sec(t), y: 2*tan(t)})-diff(2*tan(t), t)/diff(3*sec(t), t)) == 0), tag='مشتقة المعادلات الوسيطية بدلالة x و y'),
# [gap b3.4-7] GAP book: a relation in the RATIO x/y only: the ratio stays constant, so dy/dx = y/x with no long differentiation; S1 p. 133 ex 29; the same trick with x - y in m1448 Q5c1. Site before: a constant
# product (f13q16). Options = the answer of a constant product x the ratio inverted
Q('f44q14', U3[4], 'medium',
  r"إذا كان: $\sqrt{\dfrac{x}{y}}+\sqrt{\dfrac{y}{x}}=\dfrac{5}{2}$ ، حيث: $x>0\ ,\ y>0$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(1,\,4)$ تساوي:",
  [O('4', 4), O('-4', -4), O(r'\frac{1}{4}', R(1, 4)), O(r'-\frac{1}{4}', -R(1, 4))],
  r"نضع $u=\sqrt{\dfrac yx}$: $\dfrac1u+u=\dfrac52$ ، فقيمة $u$ ثابتة، أي أنّ $\dfrac yx$ ثابتة على المنحنى قرب النقطة" "\n"
  r"عند $(1,\,4)$: $\dfrac yx=4 \Rightarrow y=4x \Rightarrow \dfrac{dy}{dx}=4$",
  truth=lambda: simplify(idiff(sqrt(y/x)+sqrt(x/y)-R(5, 2), y, x).subs({x: 1, y: 4})), tag='الاشتقاق الضمني: نسبة ثابتة'),
# [gap m3642-3c1] GAP ministry: x and y are not given, only dy/dx AS A FUNCTION OF t and dx/dt; m3642 Q3c1. Site before: both equations given. Options = no division, a product in place of the division, dy/dx divided
# by dx/dt
Q('f44q15', U3[4], 'medium',
  r"أُعطي منحنى بمعادلتين وسيطيتين بدلالة $t$ ، حيث $t>0$ ، وكان: $\dfrac{dy}{dx}=t^{3}+2t$ ، $\dfrac{dx}{dt}=\dfrac{t}{2}$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ عندما $t=1$ تساوي:",
  [O('10', 10), O('5', 5), O(r'\frac{5}{2}', R(5, 2)), O('6', 6)],
  r"$\dfrac{d}{dt}\left(\dfrac{dy}{dx}\right)=3t^2+2$ ، وعند $t=1$ تساوي $5$" "\n"
  r"$\dfrac{d^2y}{dx^2}=\dfrac{\frac{d}{dt}\left(\frac{dy}{dx}\right)}{\frac{dx}{dt}}=\dfrac{5}{\frac12}=10$",
  truth=lambda: (diff(t**3+2*t, t)/(t/2)).subs(t, 1), tag='المشتقة الثانية من dy/dx بدلالة t'),
# [gap p4] GAP ministry: an EXPRESSION with y and y'' that comes out constant: differentiate twice, then use the relation and an identity; 2021 #26, essays 2022, m1413 Q3a. Site before: y'' alone. Options = the sign of
# (y')^2, the term (y')^2 lost, the chain factor 2 lost
IndexQ('f44q16', U3[4], 'hard',
  r"إذا كان: $y^{2}=\sin 2x$ ، حيث: $0<x<\dfrac{\pi}{2}\ ,\ y>0$ ، فإنّ المقدار $y^{3}\left(\dfrac{d^{2}y}{dx^{2}}+y\right)$ يساوي:",
  [O('-1', Integer(-1)), O('1-2y^{4}', 1-2*y**4), O('-y^{4}', -y**4), O('y^{4}-1', y**4-1)],
  r"$2yy'=2\cos2x \Rightarrow yy'=\cos2x$ ، ونشتقّ ثانية: $(y')^2+yy''=-2\sin2x=-2y^2$" "\n"
  r"بالضرب في $y^2$: $y^3y''=-2y^4-(yy')^2=-2y^4-(1-y^4)=-1-y^4$ ، لأنّ $\cos^22x=1-\sin^22x=1-y^4$ ، إذن $y^3(y''+y)=-1$",
  truth=lambda vals: only(vals, lambda e_: all(abs(N((sin(2*x)**R(3, 2)*(diff(sqrt(sin(2*x)), x, 2)+sqrt(sin(2*x)))-e_.subs(y, sqrt(sin(2*x)))).subs(x, q_))) < 1e-9 for q_ in (R(1, 3), 1))), tag='الاشتقاق الضمني: مقدار من المشتقة الثانية يساوي ثابتًا'),
# [gap p18] GAP ministry: the two tangents of a curve at its TWO meeting points with an axis form a triangle with the axis; m1448 Q4a, m3664 Q4b, m4615 Q4a, essays 2021s and 2023. Site before: one tangent with the axes.
# Options = the half x dx/dy taken for the slope
Q('f44q17', U3[4], 'hard',
  r"يقطع منحنى العلاقة: $x=y^{2}-4y$ المحور $y$ في نقطتين. مساحة المثلث المحصور بين المماسين للمنحنى عند هاتين النقطتين والمحور $y$ بالوحدات المربّعة هي:",
  [O('16', 16), O('32', 32), O('1', 1), O('2', 2)],
  r"$x=0 \Rightarrow y=0$ أو $y=4$ ، و $1=(2y-4)y' \Rightarrow y'=\dfrac{1}{2y-4}$ ، فالميلان $-\dfrac14$ و $\dfrac14$" "\n"
  r"المماسان: $y=-\dfrac x4$ و $y=\dfrac x4+4$ يتقاطعان عند $x=-8$ ، والمساحة: $\frac12\times4\times8=16$",
  truth=lambda: tent44(4), tag='مثلث مماسين عند نقطتي تقاطع المنحنى مع محور'),
# ---------------- lesson 5
# [gap b3.5-4] GAP book: a ready FORMULA with several letters: decide which letter is constant, differentiate a root with respect to time, the rate negative; S1 p. 135. Site before: the relation always built from
# geometry. Options = the sign x the 1/2 of the root lost
Q('f44q18', U3[5], 'medium',
  r"تُستعمَل المعادلة: $S=\dfrac{\sqrt{hm}}{60}$ لتقدير مساحة سطح جسم الإنسان بالمتر المربّع، حيث $h$ طوله بالسنتيمتر، و $m$ كتلته بالكيلوغرام. إذا اتّبع رجل طوله $160\ \text{cm}$ حِمية غذائية تجعله يخسر من كتلته $3\ \text{kg}$ شهريًّا، فإنّ معدّل تغيّر مساحة سطح جسمه عندما تصبح كتلته $90\ \text{kg}$ هو:",
  [O(r'-\frac{1}{30}', -R(1, 30), units='m^2/month'), O(r'\frac{1}{30}', R(1, 30), units='m^2/month'), O(r'-\frac{1}{15}', -R(1, 15), units='m^2/month'), O(r'\frac{1}{15}', R(1, 15), units='m^2/month')],
  r"$h=160$ ثابت، و $\dfrac{dm}{dt}=-3$: $\dfrac{dS}{dt}=\dfrac{1}{60}\cdot\dfrac{160}{2\sqrt{160m}}\cdot\dfrac{dm}{dt}$" "\n"
  r"عند $m=90$: $\sqrt{14400}=120$ ، و $\dfrac{dS}{dt}=\dfrac{1}{60}\cdot\dfrac{160}{240}\times(-3)=-\dfrac{1}{30}\ \text{m}^2\text{/month}$",
  truth=lambda: (diff(sqrt(160*x)/60, x)*(-3)).subs(x, 90), tag='معدلات مرتبطة: صيغة جاهزة فيها ثابت'),
# [gap b3.5-5] GAP book: when r grows at a constant rate, the rate of the circumference does not depend on r and the rate of the area is proportional to r; S1 p. 136 example 1, box p. 137. Site before: values at one r
# (f8q18, f22q18). Options = the circumference confused with its rate x the area's rate scaled like r^2
IndexQ('f44q19', U3[5], 'medium',
  r"سقطت قطرة ماء في بركة، فتكوّنت موجة دائرية يزداد طول نصف قطرها بمعدّل ثابت. عندما يتضاعف طول نصف قطر الموجة، فأيُّ الآتية صحيحة؟",
  [T('معدّل تغيّر محيطها لا يتغيّر، ومعدّل تغيّر مساحتها يتضاعف', (1, 2)), T('معدّل تغيّر محيطها يتضاعف، ومعدّل تغيّر مساحتها يتضاعف', (2, 2)),
   T('معدّل تغيّر محيطها لا يتغيّر، ومعدّل تغيّر مساحتها يصبح أربعة أمثاله', (1, 4)), T('معدّل تغيّر محيطها يتضاعف، ومعدّل تغيّر مساحتها يصبح أربعة أمثاله', (2, 4))],
  r"$C=2\pi r \Rightarrow \dfrac{dC}{dt}=2\pi\dfrac{dr}{dt}$ ، ولا تظهر $r$ فيه، فلا يتغيّر" "\n"
  r"$A=\pi r^2 \Rightarrow \dfrac{dA}{dt}=2\pi r\dfrac{dr}{dt}$ ، وهو يتناسب مع $r$ ، فيتضاعف عندما تتضاعف",
  truth=lambda vals: only(vals, lambda q_: q_ == tuple(simplify(diff(f_, x).subs(x, 2*x)/diff(f_, x)) for f_ in (2*pi*x, pi*x**2))), tag='معدلات مرتبطة: كيف يتغير المعدل مع نصف القطر'),
# [gap ES-3.5-a] GAP ministry: sand forms a cone and the rate of its LATERAL AREA is asked: dr/dt is only a middle step and the slant height is needed; essay 2023 Q3c. Site before: cones ask dh/dt or dr/dt
# (f4q18, f40q18). Options = the height used for the slant height x the 2 of (r^2)' lost
Q('f44q20', U3[5], 'hard',
  r"يتساقط رمل بمعدّل $10\ \text{cm}^3\text{/s}$ ، فيُكوّن مخروطًا دائريًّا قائمًا ارتفاعه يساوي دائمًا طول نصف قطر قاعدته. إذا كان حجم المخروط: $V=\frac{1}{3}\pi r^{2}h$ ، ومساحته الجانبية: $A=\pi r\ell$ ، حيث $\ell$ ارتفاعه الجانبي، فإنّ معدّل تغيّر مساحته الجانبية عندما يكون طول نصف قطر قاعدته $5\ \text{cm}$ هو:",
  [O(r'4\sqrt{2}', 4*sqrt(2), units='cm^2/s'), O('4', 4, units='cm^2/s'), O(r'2\sqrt{2}', 2*sqrt(2), units='cm^2/s'), O('2', 2, units='cm^2/s')],
  r"$h=r \Rightarrow V=\dfrac{\pi}{3}r^3 \Rightarrow 10=\pi r^2\dfrac{dr}{dt} \Rightarrow \dfrac{dr}{dt}=\dfrac{10}{25\pi}=\dfrac{2}{5\pi}$" "\n"
  r"$\ell=\sqrt{r^2+h^2}=\sqrt2\,r \Rightarrow A=\sqrt2\,\pi r^2$ ، و $\dfrac{dA}{dt}=2\sqrt2\,\pi r\dfrac{dr}{dt}=2\sqrt2\,\pi\times5\times\dfrac{2}{5\pi}=4\sqrt2\ \text{cm}^2\text{/s}$",
  truth=lambda: (diff(pi*t*sqrt(2*t**2), t)*10/diff(pi*t**3/3, t)).subs(t, 5), tag='معدلات مرتبطة: المساحة الجانبية لمخروط'),
# [gap p9] GAP ministry: the instant is an ELAPSED TIME: the volume is found first from the start volume and the constant rate, then r, then the rate of the surface; essays 2022 and 2023 (old curriculum), m1448 Q4b. Site before:
# the radius given at the instant (f23q18). Options = the sign x the starting radius used
Q('f44q21', U3[5], 'hard',
  r"بالون كروي حجمه $288\pi\ \text{cm}^3$ ، بدأ الهواء يتسرّب منه بمعدّل ثابت مقداره $12\pi\ \text{cm}^3\text{/s}$. إذا كان حجم الكرة: $V=\frac{4}{3}\pi r^{3}$ ، ومساحة سطحها: $A=4\pi r^{2}$ ، فإنّ معدّل تغيّر مساحة سطح البالون بعد $21$ ثانية من بدء التسرّب هو:",
  [O(r'-8\pi', -8*P, units='cm^2/s'), O(r'8\pi', 8*P, units='cm^2/s'), O(r'-4\pi', -4*P, units='cm^2/s'), O(r'4\pi', 4*P, units='cm^2/s')],
  r"$V=288\pi-12\pi\times21=36\pi \Rightarrow \dfrac43r^3=36 \Rightarrow r=3\ \text{cm}$" "\n"
  r"$-12\pi=4\pi r^2\dfrac{dr}{dt} \Rightarrow \dfrac{dr}{dt}=-\dfrac13$ ، و $\dfrac{dA}{dt}=8\pi r\dfrac{dr}{dt}=8\pi\times3\times\left(-\dfrac13\right)=-8\pi\ \text{cm}^2\text{/s}$",
  truth=lambda: simplify(diff(4*pi*(3*(288*pi-12*pi*t)/(4*pi))**R(2, 3), t).subs(t, 21)), tag='معدلات مرتبطة: اللحظة من الزمن المنقضي'),
# [gap m1413-5a] GAP ministry: an isosceles triangle whose vertex moves on a CURVE: the rate of the angle gives dx/dt, then the rate of the area; m1413 Q5a. Site before: fixed equal sides, the angle alone changes
# (m10q22, f19q18). Options = half of the base x sec^2 forgotten
Q('f44q22', U3[5], 'hard',
  r"في الشكل الآتي تتحرّك النقطة $C$ على منحنى الاقتران: $y=2x^{2}$ في الربع الأوّل، وتتحرّك النقطة $B$ على المحور $x$ الموجب، بحيث يبقى $OC=BC$ دائمًا. إذا كانت الزاوية $\theta$ بين $\overline{OC}$ والمحور $x$ تزداد بمعدّل $\frac{1}{3}\ \text{rad/s}$ ، فإنّ معدّل تغيّر مساحة المثلث $OCB$ عندما $\theta=\dfrac{\pi}{3}$ بوحدة مربّعة لكلّ ثانية هو:",
  [O('3', 3), O(r'\frac{3}{2}', R(3, 2)), O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{3}{8}', R(3, 8))],
  r"$\tan\theta=\dfrac{2x^2}{x}=2x$ ، وعند $\theta=\frac{\pi}{3}$: $x=\frac{\sqrt3}{2}$ ، و $\sec^2\theta\dfrac{d\theta}{dt}=2\dfrac{dx}{dt} \Rightarrow \dfrac{dx}{dt}=\dfrac{4\times\frac13}{2}=\dfrac23$" "\n"
  r"قاعدة المثلث $2x$ وارتفاعه $2x^2$: $A=2x^3 \Rightarrow \dfrac{dA}{dt}=6x^2\dfrac{dx}{dt}=6\times\dfrac34\times\dfrac23=3$",
  truth=lambda: (diff(2*(tan(t)/2)**3, t)*R(1, 3)).subs(t, P/3), figure=figure('f44q22', iso_fig44, 3.9, 3.3), tag='معدلات مرتبطة: مثلث رأسه على منحنى'),
# [gap m3642-5b] GAP ministry: a segment parallel to the base moves inside a triangle and the REMAINING quadrilateral is measured: similar triangles, then a difference of areas; m3642 Q5b. Site before: similar triangles
# only for a cone or a trough (f24q18). Options = the rate of the small triangle (sign) x the 2 of (y^2)' lost
Q('f44q23', U3[5], 'hard',
  r"في الشكل الآتي $ABC$ مثلث فيه $AB=AC=13\ \text{cm}$ و $BC=10\ \text{cm}$. تتحرّك القطعة $\overline{DE}$ الموازية للضلع $\overline{BC}$ بحيث يزداد بُعدها العمودي عن الرأس $A$ بمعدّل $2\ \text{cm/s}$. معدّل تغيّر مساحة الشكل الرباعي $DBCE$ عندما تكون $D$ و $E$ منتصفي الضلعين $\overline{AB}$ و $\overline{AC}$ هو:",
  [O('-10', -10, units='cm^2/s'), O('10', 10, units='cm^2/s'), O('-5', -5, units='cm^2/s'), O('5', 5, units='cm^2/s')],
  r"ارتفاع المثلث: $\sqrt{13^2-5^2}=12$ ، وإذا كان بُعد $\overline{DE}$ عن $A$ هو $y$ فمن التشابه: $DE=\dfrac{10}{12}y=\dfrac56y$" "\n"
  r"$S=60-\dfrac12\cdot\dfrac56y\cdot y=60-\dfrac{5}{12}y^2 \Rightarrow \dfrac{dS}{dt}=-\dfrac56y\dfrac{dy}{dt}=-\dfrac56\times6\times2=-10\ \text{cm}^2\text{/s}$",
  truth=lambda: (diff(60-(R(10, 12)*t)*t/2, t)*2).subs(t, sqrt(13**2-5**2)/2), figure=figure('f44q23', trap_fig44, 3.3, 3.6), tag='معدلات مرتبطة: شكل رباعي متبقٍّ من مثلث'),
# [gap N15] NEW FORM: a quantity that STAYS CONSTANT links the two rates: the area of the rectangle does not change, so the rate of the width comes from the product rule;
# skills S1 pp. 93-105 (product rule) and 135-147 (related rates). Site before: both rates given, or one shape with one variable. Options = the width taken as increasing x the
# 2 of the perimeter lost
Q('f44q24', U3[5], 'medium',
  r"يتغيّر بُعدا مستطيل بحيث تبقى مساحته $48\ \text{cm}^2$ دائمًا. إذا كان طوله يزداد بمعدّل $2\ \text{cm/s}$ ، فإنّ معدّل تغيّر محيطه عندما يكون طوله $8\ \text{cm}$ هو:",
  [O('1', 1, units='cm/s'), O('7', 7, units='cm/s'), O(r'\frac{1}{2}', R(1, 2), units='cm/s'), O(r'\frac{7}{2}', R(7, 2), units='cm/s')],
  r"$xy=48 \Rightarrow x\dfrac{dy}{dt}+y\dfrac{dx}{dt}=0$ ، وعند $x=8$: $y=6$ ، إذن $8\dfrac{dy}{dt}+12=0 \Rightarrow \dfrac{dy}{dt}=-\dfrac32$" "\n"
  r"$\dfrac{dP}{dt}=2\left(\dfrac{dx}{dt}+\dfrac{dy}{dt}\right)=2\left(2-\dfrac32\right)=1\ \text{cm/s}$",
  truth=lambda: (diff(2*(x+48/x), x)*2).subs(x, 8), tag='معدلات مرتبطة: مستطيل مساحته ثابتة'),
]
