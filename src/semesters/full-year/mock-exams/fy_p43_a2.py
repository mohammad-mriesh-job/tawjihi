"""Full-year mock paper 43, items 3-21 (unit 3); imported by mock_fy.py. Papers 43 and 44 ask only what no question of the site asked before:
the ideas left open by papers 41 and 42, and combinations of two taught skills ([N..], NEW FORM).
The comment above each item starts with its [code]: GAP book = the 2008 student book (S1, with the page), GAP ministry = a past ministry paper
(2017-2026, essays included; m + number = a scanned 2017-2020 paper). Numbers and functions are never those of the source."""
import math
import numpy as np
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
Y43 = symbols('Y_', positive=True)
v43_, a43_, b43_ = symbols('v_ a_ b_', positive=True)


def harmonic43(fig, ax):
    """item 3: s = 4 cos t on one period with the four points A, B, C, D (no numbers)"""
    axes_style(ax, (-0.35, 7.0), (-5.3, 5.6), xlabel='t', ylabel='s(t)', ticks=False)
    ts = np.linspace(0, 2*np.pi, 300)
    ax.plot(ts, 4*np.cos(ts), color='#1f5fbf', lw=2)
    for k_, (nm, dx, dy) in enumerate((('A', 0.16, 0.35), ('B', 0.16, 0.35), ('C', -0.08, -1.05), ('D', -0.4, 0.4))):
        t_ = k_*np.pi/2
        ax.plot(t_, 4*np.cos(t_), 'o', color='#d04a1a', ms=5.5, zorder=5)
        ax.text(t_ + dx, 4*np.cos(t_) + dy, f'${nm}$', fontsize=13, color='#d04a1a')


def height_eq43():
    """item 5: the initial speed of the second body from the equality of the two greatest heights"""
    s1, s2 = 25 + 20*t - 5*t**2, v43_*t - 5*t**2
    top = lambda s_: simplify(s_.subs(t, solve(diff(s_, t), t)[0]))
    return [r_ for r_ in solve(top(s1) - top(s2), v43_) if r_ > 0][0]


def dxdy43():
    """item 8: x as a function of y, differentiated"""
    return diff(solve(Y43*(x - 2) - (x + 4), x)[0], Y43)


def slope_half43():
    """item 11: ln(ax + b) through (0, 3) with slope 2 there; the point of slope 1/2"""
    bb = solve(log(b43_) - 3, b43_)[0]
    aa = solve(a43_/bb - 2, a43_)[0]
    x0 = solve(aa/(aa*x + bb) - R(1, 2), x)[0]
    return Tuple(x0, simplify(expand_log(log(aa*x0 + bb), force=True)))


def leg_angle43(a0, va, b0, vb):
    """rate of the angle at C (tan C = AB/BC) at the instant when the legs are equal (item 18)"""
    A_, B_ = a0 + va*t, b0 + vb*t
    t0 = solve(A_ - B_, t)[0]
    return simplify(diff(atan(A_/B_), t).subs(t, t0))


k43c = symbols('k', real=True)                          # item 6: the constant of the second curve


def two_curves43(f_, x0, g_):
    """item 6: k such that the tangent of f at x0 is also a tangent of g + k"""
    m_ = diff(f_, x).subs(x, x0); x1 = [r_ for r_ in solve(diff(g_, x) - m_, x) if r_ > 0]
    assert len(x1) == 1 and x1[0] != x0
    return f_.subs(x, x0) + m_*(x1[0] - x0) - g_.subs(x, x1[0])


def again43(f_, x0):
    """item 7: the other common point of the curve and its tangent at x0"""
    line = f_.subs(x, x0) + diff(f_, x).subs(x, x0)*(x - x0)
    x1 = [r_ for r_ in solve(f_ - line, x) if r_ != x0]
    assert len(x1) == 1
    return Tuple(x1[0], f_.subs(x, x1[0]))


def two_tanks43(fig, ax):
    """item 20: a cone with its vertex down above a cylinder; r and h of the water in the cone, H in the cylinder, the diameter 6 m"""
    from matplotlib.patches import Ellipse
    ax.set_aspect('equal'); ax.axis('off')
    R_, H_, e_, z0 = 1.9, 3.8, 0.5, 4.3
    lv = 0.6*H_; rw = R_*lv/H_
    ax.plot([-R_, 0, R_], [z0+H_, z0, z0+H_], color='#333333', lw=1.6)
    ax.add_patch(Ellipse((0, z0+H_), 2*R_, e_, fill=False, color='#333333', lw=1.4))
    ax.fill([-rw, 0, rw], [z0+lv, z0, z0+lv], color='#9cc3ef', alpha=0.85, lw=0)
    ax.add_patch(Ellipse((0, z0+lv), 2*rw, e_*rw/R_, color='#7fb0e6', ec='#1f5fbf', lw=0.8))
    ax.plot([0, 0], [z0, z0+lv], color='#555555', lw=0.9, ls='--')
    ax.plot([0, rw], [z0+lv, z0+lv], color='#d04a1a', lw=1.4)
    ax.text(rw/2 - 0.08, z0+lv + 0.14, '$r$', fontsize=12, color='#d04a1a')
    ax.annotate('', (-R_ - 0.3, z0), (-R_ - 0.3, z0+lv), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
    ax.plot([-R_ - 0.4, -rw], [z0+lv, z0+lv], color='#999999', lw=0.7, ls=':'); ax.plot([-R_ - 0.4, 0], [z0, z0], color='#999999', lw=0.7, ls=':')
    ax.text(-R_ - 0.42, z0+lv/2 - 0.12, '$h$', fontsize=12, color='#1f5fbf', ha='right')
    for k_ in range(3):
        ax.plot(0, z0 - 0.35 - 0.45*k_, 'o', color='#1f5fbf', ms=3.4)
    Rc, Hc, lw_ = 1.6, 2.6, 1.15
    ax.fill([-Rc, Rc, Rc, -Rc], [0, 0, lw_, lw_], color='#9cc3ef', alpha=0.85, lw=0)
    ax.add_patch(Ellipse((0, 0), 2*Rc, e_, color='#9cc3ef', ec='#333333', lw=1.2))
    ax.add_patch(Ellipse((0, lw_), 2*Rc, e_, color='#7fb0e6', ec='#1f5fbf', lw=0.8))
    ax.plot([-Rc, -Rc], [0, Hc], color='#333333', lw=1.6); ax.plot([Rc, Rc], [0, Hc], color='#333333', lw=1.6)
    ax.add_patch(Ellipse((0, Hc), 2*Rc, e_, fill=False, color='#333333', lw=1.4))
    ax.annotate('', (-Rc, -0.55), (Rc, -0.55), arrowprops=dict(arrowstyle='<->', color='#d04a1a', lw=1))
    ax.text(0, -1.1, r'$6\ \mathrm{m}$', fontsize=11, color='#d04a1a', ha='center')
    ax.annotate('', (Rc + 0.3, 0), (Rc + 0.3, lw_), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
    ax.text(Rc + 0.45, lw_/2 - 0.14, '$H$', fontsize=12, color='#1f5fbf')
    ax.set_xlim(-R_ - 0.95, R_ + 0.65); ax.set_ylim(-1.25, z0+H_ + 0.35)


A43_2 = [
# ---------------- lesson 1
# [gap b3.1-2] GAP book: read a harmonic motion from the GRAPH of s(t): zero acceleration where the curve crosses the axis, the direction from the slope; S1 p. 89
# example 6, p. 91 ex 22. Site before: graphs only for rest and direction (u3e5q3, f37q9); a = 0 only by formula (f36q9). Options = the direction x v = 0 for a = 0
IndexQ('f43q3', U3[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران: $s(t)=4\cos t$ ، الذي يُمثّل موقع جسم مُعلَّق بزنبرك يتحرّك إلى الأعلى وإلى الأسفل. النقطة التي يكون عندها تسارع الجسم صفرًا وهو يتحرّك في الاتجاه السالب هي:",
  [T('$B$', P/2), T('$D$', 3*P/2), T('$A$', Integer(0)), T('$C$', P)],
  r"$v(t)=-4\sin t$ ، $a(t)=-4\cos t$: التسارع صفر عندما $s=0$ ، أي عند تقاطع المنحنى مع المحور $t$ ، وهما $B$ و $D$" "\n"
  r"المنحنى هابط عند $B$ فالسرعة سالبة ($v=-4$)، وصاعد عند $D$ ، فالنقطة هي $B$",
  truth=lambda vals: only(vals, lambda q_: diff(4*cos(t), t, 2).subs(t, q_) == 0 and diff(4*cos(t), t).subs(t, q_) < 0),
  figure=figure('f43q3', harmonic43, 4.4, 2.9), tag='الحركة التوافقية من منحنى الموقع'),
# [gap p14] GAP ministry: a falling body: the height above the ground is the start height MINUS the distance fallen, then the speed there; 2022 #21. Site before:
# s(t) is always the position itself. Options = the height 45 taken as the distance fallen x (5t^2)' written 5t
Q('f43q4', U3[1], 'medium',
  r"سقط جسم من ارتفاع $125\ \text{m}$ عن سطح الأرض، فقطع مسافة: $s(t)=5t^{2}$ بالأمتار بعد $t$ ثانية من سقوطه. سرعة الجسم القياسية عندما يكون على ارتفاع $45\ \text{m}$ عن سطح الأرض هي:",
  [O('40', 40, units='m/s'), O('30', 30, units='m/s'), O('20', 20, units='m/s'), O('15', 15, units='m/s')],
  r"المسافة المقطوعة: $125-45=80\ \text{m}$ ، إذن $5t^2=80 \Rightarrow t=4\ \text{s}$" "\n"
  r"$v(t)=10t \Rightarrow v(4)=40\ \text{m/s}$",
  truth=lambda: diff(5*t**2, t).subs(t, max(solve(125-5*t**2-45, t))), tag='الحركة: سقوط جسم من ارتفاع'),
# [gap m1413-4a] GAP ministry: two bodies thrown up, one from a tower and one from the ground, with EQUAL greatest heights; the unknown initial speed; m1413 Q4a.
# Site before: the greatest height never in unit 3 (only by integration, f41q30). Options = the tower forgotten x the -5t^2 forgotten in the second height
Q('f43q5', U3[1], 'hard',
  r"قُذِف جسم رأسيًّا إلى الأعلى من سطح برج، فكان ارتفاعه عن سطح الأرض بالأمتار: $s_1(t)=25+20t-5t^{2}$ ، وقُذِف جسم آخر رأسيًّا إلى الأعلى من سطح الأرض، فكان ارتفاعه: $s_2(t)=v_0t-5t^{2}$. إذا كان أقصى ارتفاع عن سطح الأرض هو نفسه للجسمين، فإنّ قيمة $v_0$ بوحدة $\text{m/s}$ هي:",
  [O('30', 30), O('20', 20), O(r'15\sqrt{2}', 15*sqrt(2)), O(r'10\sqrt{2}', 10*sqrt(2))],
  r"أقصى ارتفاع للأول: $20-10t=0 \Rightarrow t=2$ ، و $s_1(2)=25+40-20=45\ \text{m}$" "\n"
  r"للثاني: $v_0-10t=0 \Rightarrow t=\dfrac{v_0}{10}$ ، و $s_2=\dfrac{v_0^2}{10}-\dfrac{v_0^2}{20}=\dfrac{v_0^2}{20}=45 \Rightarrow v_0^2=900 \Rightarrow v_0=30$",
  truth=height_eq43, tag='الحركة: أقصى ارتفاع لجسمين مقذوفين'),
# [gap N2] NEW FORM: ONE LINE tangent to TWO curves at two different points: the equation of the first tangent, then the point of the second curve with the same slope, then the constant;
# skills S1 pp. 78-92 (derivatives, tangent). Site before: a given line and one curve (f21q10, f13q13), never the tangent of one curve on another. Options = the sign of ln x the
# constant of the first tangent (+1 for -1)
Q('f43q6', U3[1], 'hard',
  F(r"إذا كان مماس منحنى الاقتران: $f(x)=«0»$ عند $x=1$ مماسًّا أيضًا لمنحنى الاقتران: $g(x)=«1»$ عند نقطة أخرى، فإنّ قيمة الثابت $k$ هي:", (r'x^{2}', x**2), (r'\ln x+k', log(x)+k43c, {'k': k43c})),
  [O(r'\ln 2', log(2)), O(r'-\ln 2', -log(2)), O(r'2+\ln 2', 2+log(2)), O(r'2-\ln 2', 2-log(2))],
  r"المماس الأول: $f(1)=1$ ، $f'(1)=2$ ، فمعادلته $y=2x-1$" "\n"
  r"ميل $g$ يساوي $2$: $\dfrac1x=2 \Rightarrow x=\dfrac12$ ، ونقطة التماس على المستقيم: $y=2\left(\dfrac12\right)-1=0$ ، إذن $\ln\dfrac12+k=0 \Rightarrow k=\ln2$",
  truth=lambda: two_curves43(x**2, 1, log(x)), tag='مماس مشترك لمنحنيين'),
# [gap N3] NEW FORM: the tangent at one point CUTS the curve again: the equation of the tangent, then a cubic whose double root is already known; skills S1 pp. 8-22 (factor
# theorem) and 78-92 (tangent). Site before: the tangent itself, its intercepts or its triangle, never the second meeting point. Options = the sign of the root x the ordinate
# from a line of slope 1 instead of -1
Q('f43q7', U3[1], 'hard',
  F(r"مماس منحنى الاقتران: $f(x)=«0»$ عند $x=1$ يقطع المنحنى مرة أخرى عند النقطة:", (r'x^{3}-4x+1', x**3-4*x+1)),
  [O(r'(-2,\ 1)', Tuple(-2, 1), 'tuple'), O(r'(2,\ 1)', Tuple(2, 1), 'tuple'), O(r'(-2,\ -5)', Tuple(-2, -5), 'tuple'), O(r'(2,\ -1)', Tuple(2, -1), 'tuple')],
  r"$f(1)=-2$ ، $f'(x)=3x^2-4 \Rightarrow f'(1)=-1$ ، فالمماس: $y=-x-1$" "\n"
  r"$x^3-4x+1=-x-1 \Rightarrow x^3-3x+2=0 \Rightarrow (x-1)^2(x+2)=0$ ، فالنقطة الأخرى $x=-2\ ,\ y=1$",
  truth=lambda: again43(x**3-4*x+1, 1), tag='تقاطع المماس مع المنحنى مرة أخرى'),
# ---------------- lesson 2
# [gap b3.2-1] GAP book: write x as a function of y, then find dx/dy as an expression in y; S1 p. 105 ex 36-38. Site before: dx/dy never asked (f18q16, f21q17 go the
# other way). Options = the order in the quotient rule, x only renamed y in dy/dx, its reciprocal
Q('f43q8', U3[2], 'medium',
  F(r"إذا كان: $y=«0»$ ، حيث $x\ne2$ ، فإنّ $\dfrac{dx}{dy}$ بدلالة $y$ هي:", (r'\frac{x+4}{x-2}', (x+4)/(x-2))),
  [O(r'-\frac{6}{(y-1)^{2}}', -6/(y-1)**2), O(r'\frac{6}{(y-1)^{2}}', 6/(y-1)**2), O(r'-\frac{6}{(y-2)^{2}}', -6/(y-2)**2), O(r'-\frac{(y-2)^{2}}{6}', -(y-2)**2/6)],
  r"$y(x-2)=x+4 \Rightarrow x(y-1)=2y+4 \Rightarrow x=\dfrac{2y+4}{y-1}$" "\n"
  r"$\dfrac{dx}{dy}=\dfrac{2(y-1)-(2y+4)}{(y-1)^2}=-\dfrac{6}{(y-1)^2}$",
  truth=lambda: dxdy43().subs(Y43, y), tag='مشتقة x بالنسبة إلى y'),
# [gap m1448-3a] GAP ministry: SIMPLIFY the product of the two functions (a common factor cancels) before differentiating; m1448 Q3a. Site before: the product rule on
# the two factors as they are. Options = the product of the two derivatives, one term of the product rule lost, its sign
Q('f43q9', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، $h(x)=«1»$ ، حيث $x>0$ ، فإنّ $(f\cdot h)'(x)$ هي:", (r'\frac{e^{x}}{x^{2}+5x}', exp(x)/(x**2+5*x)), (r'x^{4}+5x^{3}', x**4+5*x**3)),
  [O(r'(x^{2}+2x)e^{x}', (x**2+2*x)*exp(x)), O(r'2xe^{x}', 2*x*exp(x)), O(r'x^{2}e^{x}', x**2*exp(x)), O(r'(x^{2}-2x)e^{x}', (x**2-2*x)*exp(x))],
  r"$x^4+5x^3=x^2(x^2+5x)$ ، إذن $(f\cdot h)(x)=\dfrac{e^x}{x^2+5x}\cdot x^2(x^2+5x)=x^2e^x$" "\n"
  r"$(f\cdot h)'(x)=2x\,e^x+x^2e^x=(x^2+2x)e^x$",
  truth=lambda: Dx(exp(x)/(x**2+5*x)*(x**4+5*x**3)), tag='تبسيط حاصل الضرب قبل اشتقاقه'),
# [gap m4231-4c3] GAP ministry: the quotient rule BACKWARDS: the numerator h is unknown, f and f' of the quotient are given; m4231 Q4c3, m4233 Q3b2. Site before: f and g
# given, h' of the quotient asked. Options = sign of the second term, one term only, the quotient of the derivatives
Q('f43q10', U3[2], 'medium',
  r"إذا كان: $f(x)=\dfrac{h(x)}{x^{2}+1}$ ، وكان: $f(2)=3\ ,\ f'(2)=-1$ ، فإنّ $h'(2)$ تساوي:",
  [O('7', 7), O('-17', -17), O('-5', -5), O('-4', -4)],
  r"$h(x)=(x^2+1)f(x) \Rightarrow h'(x)=2x\,f(x)+(x^2+1)f'(x)$" "\n"
  r"$h'(2)=4\times3+5\times(-1)=7$",
  truth=lambda: Dx((x**2+1)*(3-(x-2))).subs(x, 2), tag='مشتقة القسمة: إيجاد مشتقة البسط'),
# ---------------- lesson 3
# [gap b3.3-4] GAP book: two constants from one point (value and slope), then a SECOND question on the function found: the point where the slope has another value; S1
# p. 122 ex 43-44. Site before: one constant asked (f21q10), or a point of given slope of a known function (f26q13). Options = ln b dropped x the factor 2 of f'
Q('f43q11', U3[3], 'hard',
  r"إذا كان: $f(x)=\ln(ax+b)$ ، حيث $a$ و $b$ ثابتان موجبان، وكان ميل المماس لمنحنى الاقتران $f$ عند النقطة $(0,\,3)$ يساوي $2$ ، فإنّ النقطة التي يكون عندها ميل المماس لمنحناه $\frac12$ هي:",
  [O(r'\left(\frac{3}{2},\ 3+\ln 4\right)', Tuple(R(3, 2), 3+log(4)), 'tuple'), O(r'\left(\frac{3}{2},\ \ln 4\right)', Tuple(R(3, 2), log(4)), 'tuple'),
   O(r'\left(\frac{1}{2},\ 3+\ln 2\right)', Tuple(R(1, 2), 3+log(2)), 'tuple'), O(r'\left(\frac{1}{2},\ \ln 2\right)', Tuple(R(1, 2), log(2)), 'tuple')],
  r"$f(0)=\ln b=3 \Rightarrow b=e^3$ ، و $f'(x)=\dfrac{a}{ax+b}$ ، $f'(0)=\dfrac ab=2 \Rightarrow a=2e^3$ ، إذن $f(x)=\ln\big(e^3(2x+1)\big)=3+\ln(2x+1)$" "\n"
  r"$\dfrac{2}{2x+1}=\dfrac12 \Rightarrow x=\dfrac32$ ، و $f\left(\frac32\right)=3+\ln4$",
  truth=slope_half43, tag='قاعدة السلسلة: إيجاد ثابتين ثم نقطة'),
# [gap p16] GAP ministry: the position when the velocity has a given value, s being a ROOT: an equation with the root in it; 2023 (old curriculum) #24. Site before: v = 0 or
# v at a given time. Options = the half of the root's derivative lost x s^2 given in place of s
Q('f43q12', U3[3], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»\ ,\ t\ge0$ موقع جُسيم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. موقع الجُسيم عندما تكون سرعته المتجهة $2\ \text{m/s}$ هو:", (r'\sqrt{5t^{2}+20}', sqrt(5*t**2+20))),
  [O('10', 10, units='m'), O('5', 5, units='m'), O('100', 100, units='m'), O('25', 25, units='m')],
  r"$v(t)=\dfrac{10t}{2\sqrt{5t^2+20}}=\dfrac{5t}{\sqrt{5t^2+20}}=2 \Rightarrow 25t^2=4(5t^2+20) \Rightarrow t^2=16 \Rightarrow t=4$" "\n"
  r"$s(4)=\sqrt{80+20}=10\ \text{m}$",
  truth=lambda: sqrt(5*t**2+20).subs(t, max(solve(25*t**2-4*(5*t**2+20), t))), tag='الحركة: الموقع بمعلومية السرعة'),
# ---------------- lesson 4
# [gap b3.4-5] GAP book: y'' in terms of y ALONE, where the original relation replaces a combination of x and y by its constant; S1 p. 133 ex 28. Site before: a number at a point
# (f30q17), or no x in y' (f22q17). Options = the sign of the constant, y constant in the quotient, (3y)^2 written 3y^2
Q('f43q13', U3[4], 'hard',
  r"إذا كان: $x^{2}-3y^{2}=6$ ، حيث $y\ne0$ ، فإنّ $\dfrac{d^{2}y}{dx^{2}}$ بدلالة $y$ هي:",
  [O(r'-\frac{2}{3y^{3}}', -2/(3*y**3)), O(r'\frac{2}{3y^{3}}', 2/(3*y**3)), O(r'\frac{1}{3y}', 1/(3*y)), O(r'-\frac{2}{y^{3}}', -2/y**3)],
  r"$2x-6yy'=0 \Rightarrow y'=\dfrac{x}{3y}$ ، و $y''=\dfrac{3y-3xy'}{9y^2}=\dfrac{3y-\frac{x^2}{y}}{9y^2}=\dfrac{3y^2-x^2}{9y^3}$" "\n"
  r"من العلاقة: $3y^2-x^2=-6$ ، إذن $y''=-\dfrac{6}{9y^3}=-\dfrac{2}{3y^3}$",
  truth=lambda: simplify(idiff(x**2-3*y**2-6, y, x, 2).subs(x, sqrt(6+3*y**2))), tag='المشتقة الثانية بدلالة y باستعمال العلاقة'),
# [gap m3664-3b] GAP ministry: y^2 is a FRACTION in x; after differentiating, the relation is used again and y' comes out as a single term in x and y; m3664 Q3b. Site before: y'
# at a point. Options = the order in the quotient rule x the 2 of (y^2)' lost
IndexQ('f43q14', U3[4], 'hard',
  F(r"إذا كان: $y^{2}=«0»$ ، حيث: $0<x<3\ ,\ y>0$ ، فإنّ $\dfrac{dy}{dx}$ بدلالة $x$ و $y$ هي:", (r'\frac{x}{3-x}', x/(3-x))),
  [O(r'\frac{3y^{3}}{2x^{2}}', 3*y**3/(2*x**2)), O(r'-\frac{3y^{3}}{2x^{2}}', -3*y**3/(2*x**2)), O(r'\frac{3y^{3}}{x^{2}}', 3*y**3/x**2), O(r'-\frac{3y^{3}}{x^{2}}', -3*y**3/x**2)],
  r"$2yy'=\dfrac{(3-x)+x}{(3-x)^2}=\dfrac{3}{(3-x)^2}$ ، ومن العلاقة: $\dfrac{1}{3-x}=\dfrac{y^2}{x} \Rightarrow \dfrac{1}{(3-x)^2}=\dfrac{y^4}{x^2}$" "\n"
  r"$2yy'=\dfrac{3y^4}{x^2} \Rightarrow y'=\dfrac{3y^3}{2x^2}$",
  truth=lambda vals: only(vals, lambda e_: all(same(Dx(sqrt(x/(3-x))).subs(x, q_), e_.subs(y, sqrt(x/(3-x))).subs(x, q_)) for q_ in (R(1, 2), 2))), tag='الاشتقاق الضمني: التعويض من العلاقة الأصلية'),
# ---------------- lesson 5
# [gap b3.5-2] GAP book: one side of a rectangle grows while the other shrinks: which quantities increase and which decrease; the signs are computed one by one and do not agree; S1 p. 145
# ex 1-4. Site before: no statement asked in related rates. Options = the sign of the area's rate x the sign of the diagonal's rate
IndexQ('f43q15', U3[5], 'medium',
  r"في لحظة ما كان طول مستطيل $12\ \text{cm}$ ويتناقص بمعدّل $2\ \text{cm/s}$ ، وكان عرضه $5\ \text{cm}$ ويزداد بمعدّل $3\ \text{cm/s}$. أيُّ الآتية صحيحة في تلك اللحظة؟",
  [T('مساحة المستطيل تزداد، وطول قُطره يتناقص', (1, -1)), T('مساحة المستطيل تزداد، وطول قُطره يزداد', (1, 1)),
   T('مساحة المستطيل تتناقص، وطول قُطره يتناقص', (-1, -1)), T('مساحة المستطيل تتناقص، وطول قُطره يزداد', (-1, 1))],
  r"$A=xy \Rightarrow \dfrac{dA}{dt}=x\dfrac{dy}{dt}+y\dfrac{dx}{dt}=12\times3+5\times(-2)=26>0$ ، فالمساحة تزداد" "\n"
  r"$D^2=x^2+y^2 \Rightarrow \dfrac{dD}{dt}=\dfrac{12\times(-2)+5\times3}{13}=-\dfrac{9}{13}<0$ ، فالقُطر يتناقص",
  truth=lambda vals: only(vals, lambda s_: s_ == (sign(diff((12-2*t)*(5+3*t), t).subs(t, 0)), sign(diff(sqrt((12-2*t)**2+(5+3*t)**2), t).subs(t, 0)))), tag='معدلات مرتبطة: ما يزداد وما يتناقص'),
# [gap b3.5-6] GAP book: a point on a circular track with the DISTANCE given (the book: a runner; here a small train), not the angle: the cosine law gives the angle, and the two directions give two answers; S1 p. 147
# ex 23. Site before: the angle and the direction given (f39q18). Options = one direction only x the cosine used for the sine
IndexQ('f43q16', U3[5], 'hard',
  r"يدور قطار صغير في مدينة ألعاب بسرعة ثابتة مقدارها $3.5\ \text{m/s}$ على سكّة دائرية نصف قطرها $25\ \text{m}$ ، وتقف أمّ على بُعد $40\ \text{m}$ من مركز السكّة. جميع القيم الممكنة لمعدّل تغيّر المسافة بينها وبين القطار لحظة تكون هذه المسافة $35\ \text{m}$ هي:",
  [T(r'$\pm2\sqrt{3}\ \text{m/s}$', S_(2*sqrt(3), -2*sqrt(3))), T(r'$2\sqrt{3}\ \text{m/s}$ فقط', S_(2*sqrt(3))), T(r'$\pm2\ \text{m/s}$', S_(Integer(2), Integer(-2))), T(r'$2\ \text{m/s}$ فقط', S_(Integer(2)))],
  r"$D^2=25^2+40^2-2(25)(40)\cos\theta$ ، وعندما $D=35$: $1225=2225-2000\cos\theta \Rightarrow \cos\theta=\dfrac12\ ,\ \sin\theta=\dfrac{\sqrt3}{2}$" "\n"
  r"$2D\dfrac{dD}{dt}=2000\sin\theta\dfrac{d\theta}{dt}$ ، و $\dfrac{d\theta}{dt}=\pm\dfrac{7}{50}$ ، إذن $\dfrac{dD}{dt}=\pm2\sqrt3\ \text{m/s}$",
  truth=lambda vals: only(vals, lambda s_: s_ == FiniteSet(*[(diff(sqrt(2225-2000*cos(t)), t)*w_).subs(t, P/3) for w_ in (R(7, 50), -R(7, 50))])), tag='معدلات مرتبطة: مسار دائري وقانون جيوب التمام'),
# [gap ES-3.5-b] GAP ministry: a sliding arm whose dx/dt is NOT given: the position x(t) is a sine, so the time (or its cosine) comes first; essay 2025s Q3c. Site before: dx/dt given
# (f7q18, u3e9q12). Options = sign x y/x in place of x/y
Q('f43q17', U3[5], 'hard',
  r"ذراع معدنية $AB$ طولها $2\ \text{m}$ ، ينزلق طرفها $A$ على المحور $x$ ، وطرفها $B$ على المحور $y$ الموجب. إذا كان موقع $A$ يُعطى بالاقتران: $x(t)=\sqrt{2}\sin\dfrac{\pi t}{6}$ ، حيث $t$ الزمن بالثواني، فإنّ معدّل تغيّر الإحداثي $y$ للطرف $B$ عندما يبلغ $A$ الموقع $x=1$ أوّل مرّة هو:",
  [O(r'-\frac{\sqrt{3}\pi}{18}', -sqrt(3)*P/18, units='m/s'), O(r'\frac{\sqrt{3}\pi}{18}', sqrt(3)*P/18, units='m/s'), O(r'-\frac{\sqrt{3}\pi}{6}', -sqrt(3)*P/6, units='m/s'), O(r'\frac{\sqrt{3}\pi}{6}', sqrt(3)*P/6, units='m/s')],
  r"$\sin\dfrac{\pi t}{6}=\dfrac{1}{\sqrt2} \Rightarrow \dfrac{\pi t}{6}=\dfrac{\pi}{4}$ أوّل مرّة، و $\dfrac{dx}{dt}=\sqrt2\cdot\dfrac{\pi}{6}\cos\dfrac{\pi}{4}=\dfrac{\pi}{6}$" "\n"
  r"$x^2+y^2=4 \Rightarrow y=\sqrt3$ ، و $\dfrac{dy}{dt}=-\dfrac xy\cdot\dfrac{dx}{dt}=-\dfrac{1}{\sqrt3}\cdot\dfrac{\pi}{6}=-\dfrac{\sqrt3\pi}{18}\ \text{m/s}$",
  truth=lambda: diff(sqrt(4-2*sin(P*t/6)**2), t).subs(t, R(3, 2)), tag='معدلات مرتبطة: ذراع منزلقة موقعها اقتران جيب'),
# [gap m4615-5a] GAP ministry: the ANGLE of a right triangle whose two legs both move; the instant comes from the equality of the legs; m4615 Q5a, m4492 Q5a. Site before: one moving side (f17q17,
# f40q17), or the ring (f42q18). Options = the sign inside the quotient rule x sec^2 forgotten
Q('f43q18', U3[5], 'hard',
  r"$ABC$ مثلث قائم الزاوية في $B$ ، فيه $AB=4\ \text{cm}$ ويزداد بمعدّل ثابت $2\ \text{cm/s}$ ، و $BC=10\ \text{cm}$ ويتناقص بمعدّل ثابت $1\ \text{cm/s}$. إذا كانت $\theta$ قياس الزاوية $C$ ، فإنّ معدّل تغيّر $\theta$ لحظة يصبح المثلث متطابق الضلعين هو:",
  [O(r'\frac{3}{16}', R(3, 16), units='rad/s'), O(r'\frac{1}{16}', R(1, 16), units='rad/s'), O(r'\frac{3}{8}', R(3, 8), units='rad/s'), O(r'\frac{1}{8}', R(1, 8), units='rad/s')],
  r"$4+2t=10-t \Rightarrow t=2$ ، فيكون $AB=BC=8$ ، و $\tan\theta=\dfrac{AB}{BC}=1 \Rightarrow \sec^2\theta=2$" "\n"
  r"$\sec^2\theta\cdot\dfrac{d\theta}{dt}=\dfrac{2\times8-8\times(-1)}{8^2}=\dfrac38 \Rightarrow \dfrac{d\theta}{dt}=\dfrac{3}{16}\ \text{rad/s}$",
  truth=lambda: leg_angle43(4, 2, 10, -1), tag='معدلات مرتبطة: زاوية مثلث يتغير ضلعاه'),
# [gap m5989-31] GAP ministry: the POINT of a curve where the two coordinates change at the same rate: dy/dt = dx/dt means dy/dx = 1; m5989 #31. Site before: the rate at a given point
# (f6q18, f15q18). Options = opposite rates, dy/dt = 0, the coordinates exchanged
Q('f43q19', U3[5], 'medium',
  F(r"تتحرّك نقطة على منحنى العلاقة: $y=«0»$. موقع النقطة لحظة يكون معدّل تغيّر إحداثيها $y$ مساويًا لمعدّل تغيّر إحداثيها $x$ بالنسبة إلى الزمن، علمًا بأنّ كلًّا منهما لا يساوي صفرًا، هو:", (r'x^{2}-5x+7', x**2-5*x+7)),
  [O(r'(3,\ 1)', Tuple(3, 1), 'tuple'), O(r'(2,\ 1)', Tuple(2, 1), 'tuple'), O(r'\left(\frac{5}{2},\ \frac{3}{4}\right)', Tuple(R(5, 2), R(3, 4)), 'tuple'), O(r'(1,\ 3)', Tuple(1, 3), 'tuple')],
  r"$\dfrac{dy}{dt}=(2x-5)\dfrac{dx}{dt}$ ، و $\dfrac{dy}{dt}=\dfrac{dx}{dt}\ne0 \Rightarrow 2x-5=1 \Rightarrow x=3$" "\n"
  r"$y=9-15+7=1$ ، فالموقع $(3,\,1)$",
  truth=lambda: (lambda x0: Tuple(x0, (x**2-5*x+7).subs(x, x0)))(solve(2*x-5-1, x)[0]), tag='معدلات مرتبطة: تساوي معدلي الإحداثيين'),
# [gap N4] NEW FORM: water runs from a cone INTO a cylinder: the rate lost by one volume is the rate gained by the other; skills S1 pp. 135-147 (related rates). Site before:
# one container at a time (f26q18, f37q17, u3e4q11). Options = the radius of the water in the cone taken constant x the diameter of the cylinder read as its radius
Q('f43q20', U3[5], 'hard',
  r"يُبيّن الشكل الآتي خزّانًا على شكل مخروط دائري قائم رأسه إلى الأسفل، يتسرّب منه الماء إلى خزّان أسطواني طول قُطر قاعدته $6\ \text{m}$. نصف قطر سطح الماء في المخروط يساوي نصف عمق الماء فيه دائمًا، وحجم المخروط: $V=\frac{1}{3}\pi r^{2}h$. إذا كان مستوى الماء في المخروط ينخفض بمعدّل $0.9\ \text{m/min}$ عندما كان عمق الماء فيه $4\ \text{m}$ ، فإنّ معدّل ارتفاع مستوى الماء في الأسطوانة في تلك اللحظة هو:",
  [O(r'\frac{2}{5}', R(2, 5), units='m/min'), O(r'\frac{2}{15}', R(2, 15), units='m/min'), O(r'\frac{1}{10}', R(1, 10), units='m/min'), O(r'\frac{1}{30}', R(1, 30), units='m/min')],
  r"في المخروط $r=\dfrac h2$ ، إذن $V=\dfrac{\pi}{12}h^3 \Rightarrow \dfrac{dV}{dt}=\dfrac{\pi}{4}h^2\dfrac{dh}{dt}=\dfrac{\pi}{4}(16)(-0.9)=-3.6\pi$" "\n"
  r"ما يخرج من المخروط يدخل الأسطوانة: $\pi(3)^2\dfrac{dH}{dt}=3.6\pi \Rightarrow \dfrac{dH}{dt}=0.4=\dfrac25\ \text{m/min}$",
  truth=lambda: diff(P*(X/2)**2*X/3, X).subs(X, 4)*R(9, 10)/(P*3**2), figure=figure('f43q20', two_tanks43, 2.9, 4.4), tag='معدلات مرتبطة: من مخروط إلى أسطوانة'),
# [gap N5] NEW FORM: a point moves on a curve and the ANGLE OF THE TANGENT is asked: tan(angle) = f'(x) is differentiated with respect to time; skills S1 pp. 78-92 (tangent)
# and 135-147 (related rates). Site before: the rate of y or of the distance from the origin (f6q18, f35q18). Options = sec^2 forgotten, multiplied instead of divided, the
# tangent of the angle taken as f(x)
Q('f43q21', U3[5], 'hard',
  r"تتحرّك نقطة على منحنى الاقتران: $f(x)=x^{2}$ بحيث يزداد إحداثيها $x$ بمعدّل $5$ وحدات لكل ثانية. إذا كانت $\theta$ الزاوية الحادّة التي يصنعها مماس المنحنى عند موقع النقطة مع الاتجاه الموجب للمحور $x$ ، فإنّ معدّل تغيّر $\theta$ عندما $x=1$ هو:",
  [O('2', 2, units='rad/s'), O('10', 10, units='rad/s'), O('50', 50, units='rad/s'), O('5', 5, units='rad/s')],
  r"ميل المماس $\tan\theta=f'(x)=2x \Rightarrow \sec^2\theta\,\dfrac{d\theta}{dt}=2\dfrac{dx}{dt}=10$" "\n"
  r"عند $x=1$: $\tan\theta=2 \Rightarrow \sec^2\theta=1+4=5$ ، إذن $\dfrac{d\theta}{dt}=\dfrac{10}{5}=2\ \text{rad/s}$",
  truth=lambda: (diff(atan(Dx(x**2)), x)*5).subs(x, 1), tag='معدلات مرتبطة: زاوية ميل المماس'),
]
