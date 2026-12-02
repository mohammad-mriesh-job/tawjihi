"""Full-year mock paper 10, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap10 = Symbol('a', positive=True)
al10 = Symbol('alpha')
DEG10 = {'circ': 1}
vt30_10 = [(0, 0), (1, 4), (3, 4), (4, 0), (6, -2)]          # item 30: above the axis on [0, 4], below it on [4, 6]
# item 39: parallelogram PQRS (P top left, Q bottom left, R bottom right, S top right), PS = 8b, PQ = 6a, Y on QR with
# QY = 3YR, Z on SR produced with SR = 3RZ (P, Y, Z collinear, as in the ministry's figure)
pg39_10 = plane_pts((0.5, 2.6), (-0.1, -0.35), (0.55, 0.0),
                    {'P': 0, 'Q': 6*va, 'R': 6*va + 8*vb, 'S': 8*vb, 'Y': 6*va + 6*vb, 'Z': 8*va + 8*vb})
# item 41: quadrilateral PQRS (not drawn with letters), a = PQ, b = QR, c = SR, d = PS: two paths from P to R
q41_10 = {'P': (0, 0), 'Q': (5, -1), 'R': (6, 3), 'S': (2, 4)}
a41_10, b41_10, c41_10, d41_10 = (Matrix(q41_10['Q']) - Matrix(q41_10['P']), Matrix(q41_10['R']) - Matrix(q41_10['Q']),
                                  Matrix(q41_10['R']) - Matrix(q41_10['S']), Matrix(q41_10['S']) - Matrix(q41_10['P']))
M42_10 = (3, 5, 4)                                            # item 42: the labelled vertex (the top front corner)
ZS10 = (R(5, 10), R(6, 10), R(12, 10), R(13, 10), R(14, 10))  # the one table of items 49-50


def cuboid_fig10(dx_, dy_, dz_, name, pt):
    """2023 #14 as the ministry draws it, here a cuboid: shaded, in the first octant with its hidden back vertex at the
    origin (not labelled), x toward the lower left, y toward the lower right, z up (the three edges on the axes dashed);
    the three edge lengths written on three visible edges, and only the vertex pt labelled"""
    from matplotlib.patches import Polygon

    def proj(p_):
        x_, y_, z_ = p_
        return np.array([-0.7*x_ + y_, -0.5*x_ - 0.25*y_ + z_], dtype=float)

    def draw(fig, ax):
        ax.axis('off'); ax.set_aspect('equal')
        s = max(dx_, dy_, dz_)
        vtx = {'O': (0, 0, 0), 'E': (dx_, 0, 0), 'F': (dx_, dy_, 0), 'G': (0, dy_, 0),
               'D': (0, 0, dz_), 'A': (dx_, 0, dz_), 'B': (dx_, dy_, dz_), 'C': (0, dy_, dz_)}
        for face, col in (('DABC', '#e4e4e4'), ('EFBA', '#c8c8c8'), ('GFBC', '#d6d6d6')):
            ax.add_patch(Polygon([proj(vtx[q_]) for q_ in face], closed=True, facecolor=col, edgecolor='none', alpha=0.9, zorder=1))
        for e in ('EF', 'FG', 'EA', 'FB', 'GC', 'DA', 'AB', 'BC', 'CD'):
            p1, p2 = proj(vtx[e[0]]), proj(vtx[e[1]])
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='#444', lw=1.4, zorder=3)
        for e in ('OE', 'OG', 'OD'):
            p1, p2 = proj(vtx[e[0]]), proj(vtx[e[1]])
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='#444', lw=1.2, ls='--', zorder=2)
        seen = [proj(v_) for v_ in vtx.values()]
        for v_, lab in (('E', 'x'), ('G', 'y'), ('D', 'z')):
            p1 = proj(vtx[v_]); u_ = p1/np.linalg.norm(p1); p2 = p1 + 0.4*s*u_
            ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color='#1f5fbf', lw=1.2, zorder=3)
            ax.annotate('', xy=p2, xytext=p2 - 0.1*s*u_, arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.2))
            ax.text(*(p2 + 0.1*s*u_), f'${lab}$', color='#1f5fbf', fontsize=13, ha='center', va='center')
            seen.append(p2 + 0.1*s*u_)
        # the edge lengths: dy on EF (front bottom, parallel to y), dx on FG (parallel to x), dz on GC (vertical)
        for (p_, q_), val, off in ((('E', 'F'), dy_, (-0.35, -0.45)), (('F', 'G'), dx_, (0.4, -0.4)), (('G', 'C'), dz_, (0.4, 0.0))):
            lab = (proj(vtx[p_]) + proj(vtx[q_]))/2 + np.array(off)
            ax.text(*lab, f'${val}$', fontsize=13, ha='center', va='center', zorder=4)
            seen.append(lab)
        q_ = proj(pt)
        ax.plot(*q_, 'o', color='#222', ms=3.5, zorder=4)
        lab = q_ + np.array([0.3, 0.35])
        ax.text(*lab, f'${name}$', fontsize=13, ha='center', va='center', zorder=4)
        seen.append(lab)
        xs, ys = [p_[0] for p_ in seen], [p_[1] for p_ in seen]
        pad = 0.08*s
        ax.set_xlim(min(xs) - pad, max(xs) + pad); ax.set_ylim(min(ys) - pad, max(ys) + pad)
    return draw


B10 = [
# ---------------- unit 5
# [t5] 2023 #3: the integral of cot(-x) = ln|csc x| + C (the factor -1 of the inner, the answer written through csc); here
# cot(-kx) with k = 2 (u5e17q1 took tan(-x)): cot(-2x) = -cot 2x -> (1/2) ln|csc 2x| + C; options = the model's grid: sign
# (the -1 of the inner ignored) x the argument csc 2x or the product csc 2x cot 2x (the model's filler)
Q('f10q26', U5[1], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\cot(-2x)', cot(-2*x))),
  [A(r'\frac{1}{2}\ln|\csc 2x|+C', log(csc(2*x))/2), A(r'-\frac{1}{2}\ln|\csc 2x|+C', -log(csc(2*x))/2),
   A(r'\frac{1}{2}\ln|\csc 2x\cot 2x|+C', log(csc(2*x)*cot(2*x))/2), A(r'-\frac{1}{2}\ln|\csc 2x\cot 2x|+C', -log(csc(2*x)*cot(2*x))/2)],
  r"$\cot(-2x)=-\cot2x$ ، و $\displaystyle\int-\cot2x\,dx=-\frac12\ln|\sin2x|+C=\frac12\ln\left|\frac{1}{\sin2x}\right|+C=\frac12\ln|\csc2x|+C$",
  truth=cot(-2*x), tag='تكامل الاقترانات المثلثية'),
# [i4] 2023s #3: tan^2 2x - sec^2 2x collapses to -1; here cot^2(x/3) - csc^2(x/3) (the cot/csc pair with a fractional
# argument: u5e16q1 is tan^2(x/2) - sec^2(x/2), n7q3 cot^2 4x - csc^2 4x); options as the model: -x, x (identity with the
# wrong sign), x + 6cot(x/3) (cot^2 = 1 - csc^2, the csc^2 terms add), -6cot(x/3) - x (the minus before csc^2 ignored)
Q('f10q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\cot^{2}\frac{x}{3}-\csc^{2}\frac{x}{3}', cot(x/3)**2 - csc(x/3)**2)),
  [A(r'-x+C', -x), A(r'x+C', x), A(r'x+6\cot\frac{x}{3}+C', x + 6*cot(x/3)), A(r'-6\cot\frac{x}{3}-x+C', -6*cot(x/3) - x)],
  r"من $1+\cot^2\theta=\csc^2\theta$: $\cot^2\dfrac x3-\csc^2\dfrac x3=-1$ ، إذن $\displaystyle\int(-1)\,dx=-x+C$",
  truth=cot(x/3)**2 - csc(x/3)**2, tag='تكامل باستعمال متطابقات فيثاغورس'),
# [b3] 2024s #5: integral of |linear| across its zero, split at the zero; here |2x - 4| on [1, 5] (a coefficient 2, so the
# zero x = 2 is found by dividing); options = list: the right value, the absolute value dropped (8), the split at x = 4
# (the zero of 2x - 4 taken without dividing by 2: 2), one triangle only (9)
Q('f10q28', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{1}^{5}«0»\,dx$ هي:", (r'\left|2x-4\right|', Abs(2*x - 4))),
  [O('10', 10), O('8', 8), O('2', 2), O('9', 9)],
  r"$2x-4=0$ عند $x=2$: $\displaystyle\int_1^2(4-2x)\,dx+\int_2^5(2x-4)\,dx=\big[4x-x^2\big]_1^2+\big[x^2-4x\big]_2^5=1+9=10$",
  truth=num(Integral(Abs(2*x - 4), (x, 1, 5))), tag='التكامل المحدود: القيمة المطلقة'),
# [m2] 2023 #6: v = -3t/(t^2 + 2) on [0, 4] -> -(3/2) ln 9; second use, a rational velocity: here -10t/(t^2 + 9) on [0, 6]
# (u = t^2 + 9, the ratio 45/9 = 5) -> -5 ln 5; options = the model's grid: sign (the distance is the positive twin, or the
# limits subtracted the wrong way) x ln 5 or ln 25 (the 1/2 of du = 2t dt forgotten: -10 ln 5 = -5 ln 25)
Q('f10q29', U5[1], 'medium',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته المتجهة بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ سرعته المتجهة بالمتر لكل ثانية. إزاحة الجُسيم بالأمتار في الفترة $[0,\,6]$ تساوي:", (r'\frac{-10t}{t^{2}+9}', -10*t/(t**2 + 9))),
  [O(r'-5\ln 5', -5*log(5)), O(r'5\ln 5', 5*log(5)), O(r'-5\ln 25', -5*log(25)), O(r'5\ln 25', 5*log(25))],
  r"$u=t^2+9 \Rightarrow du=2t\,dt$: $\displaystyle\int_0^6\frac{-10t}{t^2+9}\,dt=-5\big[\ln(t^2+9)\big]_0^6=-5(\ln45-\ln9)=-5\ln5$",
  truth=ig(-10*t/(t**2 + 9), (t, 0, 6)), tag='الحركة: الإزاحة من السرعة'),
# [v2] 2024s #12: v-t graph, the start given -> the total distance; first use, a new shape: v rises from 0 to a plateau at 4,
# falls through the axis at t = 4 and keeps falling to -2 (no stretch below the axis as u5e12q5, not starting below it as
# n8q14 and f3q30); start x = 1; options = distance (14), displacement (10), final position (11), the area above the axis (12)
Q('f10q30', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة – الزمن لجسم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,6]$. إذا بدأ الجسم الحركة من $x=1$ عندما $t=0$ ، فإنّ المسافة التي قطعها الجسم في الفترة الزمنية المُعطاة هي:",
  [O('14', 14, units='m'), O('10', 10, units='m'), O('11', 11, units='m'), O('12', 12, units='m')],
  r"فوق محور $t$: شبه منحرف على $[0,4]$ مساحته $\frac{4+2}{2}\times4=12$ ، وتحته مثلث على $[4,6]$ مساحته $\frac12\times2\times2=2$" "\n"
  r"المسافة: $12+2=14\ \text{m}$ (الموقع الابتدائي لا يدخل في المسافة)",
  truth=pw_integral(vt30_10, 0, 6, absolute=True), figure=figure('f10q30', vt5(vt30_10, 6, -2, 4), 4.0, 3.0),
  tag='الحركة من منحنى السرعة–الزمن'),
# [r5] 2025 #9: tan x sec^3 x on [0, pi/4]; here tan x sec^5 x on [0, pi/3] (u = sec x, sec(pi/3) = 2; u5e17q6 took sec^4
# on [0, pi/4], n10q7 sec^3 on [0, pi/3]) -> (2^5 - 1)/5 = 31/5; options = the model's grid: the power of sec(pi/3) = 2
# computed (32) or left as 2 x the lower-limit term sec^5 0 = 1 subtracted or added
Q('f10q31', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{3}}«0»\,dx$ هي:", (r'\tan x\sec^{5}x', tan(x)*sec(x)**5)),
  [O(r'\frac{31}{5}', R(31, 5)), O(r'\frac{33}{5}', R(33, 5)), O(r'\frac{1}{5}', R(1, 5)), O(r'\frac{3}{5}', R(3, 5))],
  r"$\tan x\sec^5x=\sec^4x\,(\sec x\tan x)$ ، و $u=\sec x \Rightarrow du=\sec x\tan x\,dx$ ، والحدود: $u$ من $1$ إلى $2$" "\n"
  r"$\displaystyle\int_1^2u^4\,du=\left[\frac{u^5}{5}\right]_1^2=\frac{32-1}{5}=\frac{31}{5}$",
  truth=num(Integral(tan(x)*sec(x)**5, (x, 0, pi/3))), tag='التكامل المحدود بالتعويض'),
# [d3] 2025 #6: sqrt(x^2 - x^4) on [-1, 0] (|x| = -x), then u = 1 - x^2; here sqrt(36x^2 - x^4) on [-6, 0] -> 216/3 = 72
# (a = 1, 2, 3, 4 are the model and the published siblings); options = the model's grid: sign (|x| taken as x) x the 1/2
# of du = -2x dx kept or lost
Q('f10q32', U5[2], 'hard',
  F(r"قيمة: $\displaystyle\int_{-6}^{0}«0»\,dx$ هي:", (r'\sqrt{36x^{2}-x^{4}}', sqrt(36*x**2 - x**4))),
  [O('72', 72), O('-72', -72), O('144', 144), O('-144', -144)],
  r"على $[-6,0]$: $\sqrt{36x^2-x^4}=|x|\sqrt{36-x^2}=-x\sqrt{36-x^2}$ ، و $u=36-x^2 \Rightarrow du=-2x\,dx$ ، والحدود: $u$ من $0$ إلى $36$" "\n"
  r"$\displaystyle\frac12\int_0^{36}u^{\frac12}\,du=\frac12\cdot\frac23\big[u^{\frac32}\big]_0^{36}=\frac13(216)=72$",
  truth=num(Integral(sqrt(36*x**2 - x**4), (x, -6, 0))), tag='التكامل المحدود بالتعويض'),
# [f1] 2026 #33: (x^2 + 3)/(x^3 + x) = 3/x - 2x/(x^2 + 1); first use, the x^3 + bx form: (8x^2 + 14)/(x^3 + 7x) =
# 2/x + 6x/(x^2 + 7) (A = 2, B = 6 a multiple of 2x; the second term positive here, negative in the model, n6q10, n8q10,
# u5e18q8) -> 2 ln|x| + 3 ln(x^2 + 7); options = the model's grid: which ln carries which coefficient x sign of the second term
Q('f10q33', U5[3], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{8x^{2}+14}{x^{3}+7x}', (8*x**2 + 14)/(x**3 + 7*x))),
  [A(r'2\ln|x|+3\ln(x^{2}+7)+C', 2*log(x) + 3*log(x**2 + 7)), A(r'2\ln|x|-3\ln(x^{2}+7)+C', 2*log(x) - 3*log(x**2 + 7)),
   A(r'3\ln|x|+2\ln(x^{2}+7)+C', 3*log(x) + 2*log(x**2 + 7)), A(r'3\ln|x|-2\ln(x^{2}+7)+C', 3*log(x) - 2*log(x**2 + 7))],
  r"$x^3+7x=x(x^2+7)$ ، و $\dfrac{8x^2+14}{x(x^2+7)}=\dfrac{A}{x}+\dfrac{Bx+D}{x^2+7}$: عند $x=0$: $14=7A \Rightarrow A=2$ ، ومعامل $x^2$: $8=A+B \Rightarrow B=6$ ، ومعامل $x$: $D=0$" "\n"
  r"$\displaystyle\int\left(\frac2x+\frac{6x}{x^2+7}\right)dx=2\ln|x|+3\ln(x^2+7)+C$",
  truth=(8*x**2 + 14)/(x**3 + 7*x), tag='التكامل بالكسور الجزئية: عامل تربيعي'),
# [h9] E (expected; 2025s essay Q2a-2: x sec^2 x tan x by parts), template 2023s #10 (x csc^2 x by parts): here
# x csc^2 x cot x (u5e19q9 took the essay's x sec^2 x tan x): u = x, dv = csc^2 x cot x dx, v = -1/2 csc^2 x by a simple
# substitution (w = csc x), then the integral of csc^2 x; options = sign of the second term x the 1/2 kept on one term only
Q('f10q34', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x\csc^{2}x\cot x', x*csc(x)**2*cot(x))),
  [A(r'-\frac{x}{2}\csc^{2}x-\frac{1}{2}\cot x+C', -x*csc(x)**2/2 - cot(x)/2), A(r'-\frac{x}{2}\csc^{2}x+\frac{1}{2}\cot x+C', -x*csc(x)**2/2 + cot(x)/2),
   A(r'-\frac{x}{2}\csc^{2}x-\cot x+C', -x*csc(x)**2/2 - cot(x)), A(r'-\frac{x}{2}\csc^{2}x+\cot x+C', -x*csc(x)**2/2 + cot(x))],
  r"بالأجزاء: $u=x$ ، $dv=\csc^2x\cot x\,dx \Rightarrow v=-\dfrac12\csc^2x$ (بالتعويض $w=\csc x$)" "\n"
  r"$\displaystyle\int x\csc^2x\cot x\,dx=-\frac x2\csc^2x+\frac12\int\csc^2x\,dx=-\frac x2\csc^2x-\frac12\cot x+C$",
  truth=x*csc(x)**2*cot(x), tag='التكامل بالأجزاء'),
# [a1] 2026r #6: the shaded area under k/x from 1 to a (figure) equals m -> a; second use (the figure): here 9/x and 27
# (2/x and 8 is u5e11q10, 3/x and 12 n6q14, 4/x the model 2026 #35); options = powers of e: the right one, the
# coefficient as the exponent (e^9), ln 1 taken as 1 (e^4), the area as the exponent (e^27)
Q('f10q35', U5[5], 'easy',
  F(r"يُبيّن التمثيل البياني الآتي مُنحنى الاقتران: $f(x)=«0»\ ,\ x\neq 0$ . إذا كانت مساحة المنطقة المُظلَّلة هي $27$ وحدة مربعة، فإنّ قيمة الثابت $a$ هي:", (r'\frac{9}{x}', 9/x)),
  [O(r'e^{3}', E**3), O(r'e^{9}', E**9), O(r'e^{4}', E**4), O(r'e^{27}', E**27)],
  r"$\displaystyle\int_1^a\frac9x\,dx=9\big[\ln x\big]_1^a=9\ln a-9\ln1=9\ln a$ ، و $9\ln a=27 \Rightarrow \ln a=3 \Rightarrow a=e^3$",
  truth=lambda: solve(ig(9/x, (x, 1, ap10)) - 27, ap10)[0],
  figure=figure('f10q35', kx_fig(9/x, 1, 4.6, (-0.5, 6.4), (-1.2, 10.6), {0: '$0$', 1: '$1$', 4.6: '$a$'}, (2.1, 5.2, r'$f(x)=\frac{9}{x}$')), 3.8, 2.8),
  tag='المساحة: إيجاد ثابت'),
# [a10] E (expected; essay 2025 Q3a: 2 + sin x and y = 2 on [0, pi], washers), template 2026 #36: here 1 + 2 sin x and
# y = 1 over [0, pi] (the hump; limits from sin x = 0, not printed; u5e16q11 took 1 + cos x on [-pi/2, pi/2]); options as
# a9: (f - g)^2 instead of f^2 - g^2 (2pi^2), pi forgotten (8 + 2pi), the inner disc not subtracted (8pi + 3pi^2)
Q('f10q36', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنيي الاقترانين: $f(x)=«0»$ و $g(x)=«1»$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'1+2\sin x', 1 + 2*sin(x)), (r'1', Integer(1))),
  [O(r'8\pi+2\pi^{2}', 8*pi + 2*pi**2), O(r'2\pi^{2}', 2*pi**2), O(r'8+2\pi', 8 + 2*pi), O(r'8\pi+3\pi^{2}', 8*pi + 3*pi**2)],
  r"$1+2\sin x=1 \Rightarrow \sin x=0$ ، فالمنطقة على $[0,\pi]$ ، و $V=\pi\displaystyle\int_0^{\pi}\left((1+2\sin x)^2-1^2\right)dx=\pi\int_0^{\pi}(4\sin x+4\sin^2x)\,dx$" "\n"
  r"$V=\pi\big(8+2\pi\big)=8\pi+2\pi^2$",
  truth=pi*ig((1 + 2*sin(x))**2 - 1, (x, 0, pi)),
  figure=figure('f10q36', bare_area([(1 + 2*sin(x), '#1f5fbf'), (Integer(1) + 0*x, '#d04a1a')], [(1 + 2*sin(x), Integer(1) + 0*x, 0, pi)],
                                    (-1.9, 4.9), (-1.4, 3.6), [(1.15, 3.12, r'$f(x)$', '#1f5fbf'), (4.0, 1.12, r'$g(x)$', '#d04a1a')]), 3.8, 2.6),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [e1] 2026 #37: dy/dx = 1/(sin^2 x cos^2 y), separable, power reduction on the y side; first use: csc x cot x/cos^2 y
# (another pair than the model, u5e5q12, n6q16, u5e13q12, u5e16q12 and f5q37: the x side integrates to -csc x); options =
# the model's grid: 1/4 vs 1/2 on sin 2y (the 1/2 of the integral of cos 2y forgotten) x sign of the x side
IndexQ('f10q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ هو:", (r'\frac{\csc x\cot x}{\cos^{2}y}', csc(x)*cot(x)/cos(y)**2)),
  [O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=-\csc x+C', y/2 + sin(2*y)/4 + csc(x) - Cc, 'rel'), O(r'\frac{1}{2}y+\frac{1}{4}\sin 2y=\csc x+C', y/2 + sin(2*y)/4 - csc(x) - Cc, 'rel'),
   O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=-\csc x+C', y/2 + sin(2*y)/2 + csc(x) - Cc, 'rel'), O(r'\frac{1}{2}y+\frac{1}{2}\sin 2y=\csc x+C', y/2 + sin(2*y)/2 - csc(x) - Cc, 'rel')],
  r"$\cos^2y\,dy=\csc x\cot x\,dx$ ، و $\cos^2y=\dfrac{1+\cos2y}{2}$ ، إذن $\dfrac12y+\dfrac14\sin2y=-\csc x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, csc(x)*cot(x)/cos(y)**2)), tag='المعادلات التفاضلية: الحل العام'),
# ---------------- unit 6
# [v2c] 2025 #18: v = <4, a, 6>, u = <-6, 9, b>, u || v -> a; first use, components in brackets with a negative ratio:
# u = <3, a, -6>, v = <-4, 12, 8>, u = -3/4 v -> a = -9; options = the ratio or its reciprocal (a = 12 x (-4/3) = -16) x sign
Q('f10q38', U6[1], 'easy',
  r"إذا كان المتجه $\vec{\mathbf{u}}=\langle 3,\,a,\,-6\rangle$ يوازي المتجه $\vec{\mathbf{v}}=\langle -4,\,12,\,8\rangle$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('-9', -9), O('9', 9), O('-16', -16), O('16', 16)],
  r"$\vec{\mathbf{u}}=k\vec{\mathbf{v}}$: من المركبة الأولى $3=-4k \Rightarrow k=-\dfrac34$ (ومن الثالثة: $-6=8k$ ✔)" "\n" r"$a=12k=12\times\left(-\dfrac34\right)=-9$",
  truth=lambda: solve(list(V(3, a, -6).cross(V(-4, 12, 8))), a)[a], tag='توازي المتجهات وإيجاد ثابت'),
# [v3b] 2026r #18: parallelogram, Y on a side in a given ratio, Z on a produced side, k from the given YZ; here PQRS with
# PS = 8b, PQ = 6a, QY = 3YR, SR = k RZ, YZ = 2a + 2b -> k = 3 (n9q18: EY = 4YF, k = 4; u6e4q6: DE = 2EC, k = 2); options =
# k, 1/k (the relation read the other way), 4 (PS's coefficient 8 used for SR: 8/k = 2), 2 (the coefficient of a in YZ)
Q('f10q39', U6[1], 'hard',
  r"في الشكل الآتي $PQRS$ متوازي أضلاع. إذا كان: $\overrightarrow{PS}=8\vec{\mathbf{b}}$ ، و $\overrightarrow{PQ}=6\vec{\mathbf{a}}$ ، وكان: $\overrightarrow{SR}=k\,\overrightarrow{RZ}$ ، وكانت النقطة $Y$ تقع على $\overline{QR}$ حيث: $QY=3YR$ ، و $\overrightarrow{YZ}=2\vec{\mathbf{a}}+2\vec{\mathbf{b}}$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('3', 3), O(r'\frac{1}{3}', R(1, 3)), O('4', 4), O('2', 2)],
  r"$\overrightarrow{YR}=\frac14\overrightarrow{QR}=\frac14(8\vec{\mathbf{b}})=2\vec{\mathbf{b}}$ ، إذن $\overrightarrow{RZ}=\overrightarrow{YZ}-\overrightarrow{YR}=2\vec{\mathbf{a}}$" "\n"
  r"$\overrightarrow{SR}=\overrightarrow{PQ}=6\vec{\mathbf{a}}=3(2\vec{\mathbf{a}})=3\,\overrightarrow{RZ}$ ، إذن $k=3$",
  truth=lambda: solve_k((6*va + 8*vb + 6*va/k) - (6*va + R(3, 4)*8*vb), 2*va + 2*vb),
  figure=figure('f10q39', poly_fig(pg39_10, [('Q', 'R'), ('S', 'R'), ('R', 'Z')],
                                    [('P', 'S', r'$8\vec{\mathbf{b}}$', (-0.2, 0.18)), ('P', 'Q', r'$6\vec{\mathbf{a}}$', (-0.78, 0.0))],
                                    {'P': (-0.22, 0.12), 'S': (0.1, 0.1), 'Q': (-0.3, -0.3), 'R': (0.14, 0.04), 'Y': (-0.12, -0.42), 'Z': (0.12, -0.28)},
                                    thick=[('P', 'Z')]), 3.8, 2.6),
  tag='المتجهات في الأشكال الهندسية والنسبة'),
# [v4a] 2026r #15: a linear combination of two vectors; second use: three vectors, one multiplied by 1/2 (2u - v + w/2);
# options = component sign variants as the model, each from a real slip: all reversed (v - 2u - w/2, subtracted the other
# way), the first or the third component reversed (-(-5) and -(-3) taken as -5 and -3: the other terms of that component
# cancel, so the slip flips its sign)
Q('f10q40', U6[1], 'easy',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 1,\,3,\,-2\rangle$ ، $\vec{\mathbf{v}}=\langle -5,\,2,\,-3\rangle$ ، $\vec{\mathbf{w}}=\langle -4,\,-6,\,8\rangle$ ، فإنّ $2\vec{\mathbf{u}}-\vec{\mathbf{v}}+\frac{1}{2}\vec{\mathbf{w}}$ تساوي:",
  [vec_opt(5, 1, 3), vec_opt(-5, -1, -3), vec_opt(-5, 1, 3), vec_opt(5, 1, -3)],
  r"$2\vec{\mathbf{u}}=\langle 2,\,6,\,-4\rangle$ ، $-\vec{\mathbf{v}}=\langle 5,\,-2,\,3\rangle$ ، $\frac12\vec{\mathbf{w}}=\langle -2,\,-3,\,4\rangle$" "\n"
  r"المجموع: $\langle 2+5-2,\ 6-2-3,\ -4+3+4\rangle=\langle 5,\,1,\,3\rangle$",
  truth=T3(2*V(1, 3, -2) - V(-5, 2, -3) + V(-4, -6, 8)/2), tag='العمليات على المتجهات'),
# [v13] 2023s #16: arrows around a figure -> which geometric relation is right; here four arrows around a quadrilateral
# (two paths between the same two corners: a then b, d then c; n6q21 took three arrows in a closed loop); options = the
# right relation a + b = c + d and three with one sign flipped (b, c or d; values: lhs - rhs from the drawing's coordinates)
IndexQ('f10q41', U6[1], 'medium',
  r"معتمدًا على الشكل الآتي الذي يُمثّل كلًّا من المتجهات $\vec{\mathbf{a}},\ \vec{\mathbf{b}},\ \vec{\mathbf{c}},\ \vec{\mathbf{d}}$ ، أيّ من الآتية يُمثّل علاقة صحيحة بين المتجهات؟",
  [T(r"$\vec{\mathbf{a}}+\vec{\mathbf{b}}=\vec{\mathbf{c}}+\vec{\mathbf{d}}$", T3(a41_10 + b41_10 - c41_10 - d41_10)),
   T(r"$\vec{\mathbf{a}}-\vec{\mathbf{b}}=\vec{\mathbf{c}}+\vec{\mathbf{d}}$", T3(a41_10 - b41_10 - c41_10 - d41_10)),
   T(r"$\vec{\mathbf{a}}+\vec{\mathbf{b}}=\vec{\mathbf{d}}-\vec{\mathbf{c}}$", T3(a41_10 + b41_10 - d41_10 + c41_10)),
   T(r"$\vec{\mathbf{a}}+\vec{\mathbf{b}}=\vec{\mathbf{c}}-\vec{\mathbf{d}}$", T3(a41_10 + b41_10 - c41_10 + d41_10))],
  r"السهمان $\vec{\mathbf{a}}$ ثم $\vec{\mathbf{b}}$ (رأس الأول عند ذيل الثاني) يبدآن من ذيل $\vec{\mathbf{a}}$ وينتهيان عند رأس $\vec{\mathbf{b}}$ ، والسهمان $\vec{\mathbf{d}}$ ثم $\vec{\mathbf{c}}$ يبدآن من النقطة نفسها وينتهيان عند النقطة نفسها" "\n"
  r"إذن $\vec{\mathbf{a}}+\vec{\mathbf{b}}=\vec{\mathbf{d}}+\vec{\mathbf{c}}=\vec{\mathbf{c}}+\vec{\mathbf{d}}$",
  truth=lambda vals: only(vals, lambda r_: all(c_ == 0 for c_ in r_)),
  figure=figure('f10q41', loop_fig(q41_10, [('P', 'Q', r'$\vec{\mathbf{a}}$', (0, -0.45)), ('Q', 'R', r'$\vec{\mathbf{b}}$', (0.45, 0)),
                                            ('S', 'R', r'$\vec{\mathbf{c}}$', (0, 0.42)), ('P', 'S', r'$\vec{\mathbf{d}}$', (-0.45, 0))]), 3.4, 2.4),
  tag='المتجهات: الجمع الهندسي من الشكل'),
# [v14b] 2023 #14: the coordinates of one labelled vertex read from the ministry's drawing (a cube of side 6, the vertex above
# the x-axis end; n10q19 the vertex above the y-axis end); here a cuboid with its edge lengths 3, 5, 4 written on the edges
# and the top front vertex asked (all three coordinates non-zero); options = other vertices of the solid (the one above
# the x-axis end, the one above the y-axis end, the one below it)
Q('f10q42', U6[1], 'easy',
  r"اعتمادًا على الشكل الآتي الذي يُمثّل متوازي مستطيلات أحد رؤوسه نقطة الأصل، وأطوال أحرفه بالوحدات مكتوبة عليه، فإنّ إحداثيات الرأس $M$ هي:",
  [pt_opt(3, 5, 4), pt_opt(3, 0, 4), pt_opt(0, 5, 4), pt_opt(3, 5, 0)],
  r"$M$ هو الرأس الأمامي العلوي: يبعد $3$ في اتجاه المحور $x$ (طول الأحرف الموازية له)، و $5$ في اتجاه المحور $y$ ، و $4$ إلى الأعلى، إذن $M(3,\,5,\,4)$",
  truth=Tuple(*M42_10), figure=figure('f10q42', cuboid_fig10(3, 5, 4, 'M', M42_10), 3.4, 3.2), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [L8] E (expected; essays: the point of intersection of two lines), template 2024 #19 (one coordinate equation gives the
# parameter at once): l2 has a zero z-component, so z = -2 on it and 2 - 2t = -2 gives t = 2 at once; options = 2x2 grid:
# t = 2 or the sign slip t = -2 x substituted into l1 (right) or into l2 (the parameter used in the wrong line)
Q('f10q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 1,\,1,\,2\rangle+t\langle 1,\,3,\,-2\rangle$ معادلة متجهة للمستقيم $l_1$ ، وكانت: $\vec{\mathbf{r}}=\langle 5,\,6,\,-2\rangle+s\langle 2,\,-1,\,0\rangle$ معادلة متجهة للمستقيم $l_2$ ، وكان المستقيمان متقاطعين، فإنّ إحداثيات نقطة تقاطعهما هي:",
  [pt_opt(3, 7, -2), pt_opt(9, 4, -2), pt_opt(-1, -5, 6), pt_opt(1, 8, -2)],
  r"المركبة الثالثة في $l_2$ ثابتة: $z=-2$ ، ومن $l_1$: $2-2t=-2 \Rightarrow t=2$" "\n"
  r"النقطة: $(1+2,\ 1+3(2),\ 2-2(2))=(3,\,7,\,-2)$ ، وهي على $l_2$ عند $s=-1$: $(5-2,\ 6+1,\ -2)$ ✔",
  truth=lambda: (lambda s_: T3(V(1, 1, 2) + s_[t]*V(1, 3, -2)))(solve(list(V(1, 1, 2) + t*V(1, 3, -2) - V(5, 6, -2) - s*V(2, -1, 0)), [t, s], dict=True)[0]),
  tag='نقطة تقاطع مستقيمين'),
# [D1b] 2026r #19: perpendicular vectors with the parameter in several components -> a quadratic; here <alpha, -2, 4> and
# <alpha, 2alpha, -3> -> alpha^2 - 4alpha - 12 = 0 -> -2, 6; options = the right factor pair of 12 or the other pair
# (3, 4) x which root is negative
Q('f10q44', U6[3], 'medium',
  r"إذا كان: $\vec{\mathbf{v}}=\langle \alpha,\,-2,\,4\rangle$ ، $\vec{\mathbf{w}}=\langle \alpha,\,2\alpha,\,-3\rangle$ ، وكان المتجهان $\vec{\mathbf{v}}$ و $\vec{\mathbf{w}}$ متعامدين، فإنّ القيمتين المُمكنتين للثابت $\alpha$ هما:",
  [pair_opt(r'-2,\ 6', -2, 6), pair_opt(r'2,\ -6', 2, -6), pair_opt(r'-3,\ 4', -3, 4), pair_opt(r'3,\ -4', 3, -4)],
  r"$\vec{\mathbf{v}}\cdot\vec{\mathbf{w}}=\alpha^2-4\alpha-12=0 \Rightarrow (\alpha-6)(\alpha+2)=0 \Rightarrow \alpha=-2$ أو $\alpha=6$",
  truth=lambda: FiniteSet(*solve(V(al10, -2, 4).dot(V(al10, 2*al10, -3)), al10)), tag='التعامد وإيجاد ثوابت'),
# [D8] E (expected; the book: the angle between two vectors given by components), template 2025 #20 (the angle from the dot
# product and the magnitudes, options in degrees); first use, an acute special angle: <2, -1, 2> and <0, -1, 1>, dot 3,
# magnitudes 3 and sqrt 2, cos = 1/sqrt 2 -> 45 degrees (the 30/60/120/150 set is f6q45's, in radians f5q45's; at 45 the
# sin/cos swap gives 45 again); options = 2x2 grid: the sign of the cosine (45 vs 135) x |v| = sqrt 2 or its square root
# forgotten (|v| = 2: cos = 1/2, 60 vs 120)
Q('f10q45', U6[3], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 2,\,-1,\,2\rangle$ ، $\vec{\mathbf{v}}=\langle 0,\,-1,\,1\rangle$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ هو:",
  [O(r'45^{\circ}', 45, sym=DEG10), O(r'135^{\circ}', 135, sym=DEG10), O(r'60^{\circ}', 60, sym=DEG10), O(r'120^{\circ}', 120, sym=DEG10)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=0+1+2=3$ ، $|\vec{\mathbf{u}}|=\sqrt{4+1+4}=3$ ، $|\vec{\mathbf{v}}|=\sqrt{0+1+1}=\sqrt2$" "\n"
  r"$\cos\theta=\dfrac{3}{3\sqrt2}=\dfrac{1}{\sqrt2} \Rightarrow \theta=45^{\circ}$",
  truth=lambda: acos(V(2, -1, 2).dot(V(0, -1, 1))/(V(2, -1, 2).norm()*V(0, -1, 1).norm()))*180/pi, tag='الزاوية بين متجهين'),
# ---------------- unit 7
# [G4] 2026 #46: a ratio of two geometric probabilities -> E(X); third use: the ratio given the other way round
# (P(X = 6)/P(X = 4) = (1 - p)^2 = 9/25) and p asked. The model's list 1/p, p, 1 - p, 1/(1 - p) would put two values above 1
# among the options for a probability, so the options are the 2x2 grid of the two real slips: the square root taken or
# forgotten (1 - p = 9/25) x p or 1 - p reported
Q('f10q46', U7[1], 'medium',
  r"إذا كان: $X\sim Geo(p)$ ، وكان: $\dfrac{P(X=6)}{P(X=4)}=\dfrac{9}{25}$ ، فإنّ قيمة $p$ هي:",
  [O(r'\frac{2}{5}', R(2, 5)), O(r'\frac{3}{5}', R(3, 5)), O(r'\frac{16}{25}', R(16, 25)), O(r'\frac{9}{25}', R(9, 25))],
  r"$\dfrac{P(X=6)}{P(X=4)}=\dfrac{(1-p)^5p}{(1-p)^3p}=(1-p)^2=\dfrac{9}{25} \Rightarrow 1-p=\dfrac35 \Rightarrow p=\dfrac25$",
  truth=lambda: [s_ for s_ in solve(geo(p, 6)/geo(p, 4) - R(9, 25), p) if 0 < s_ < 1][0], tag='التوزيع الهندسي: نسبة احتمالين والتوقع'),
# [B1] 2026 #47: quality control, 7 chips, 10 % defective, rejected when 2 or more are defective (0.1497); third use:
# rejected if one or more, in a new context (a site engineer returns a shipment of tiles: a sample of 6, 5 % broken);
# options = P(X >= 1), P(X = 0), P(X = 1), P(X >= 2)
Q('f10q47', U7[1], 'medium',
  r"يفحص مهندس في أحد مواقع البناء عيّنة عشوائية مكوّنة من $6$ بلاطات من كلّ شحنة بلاط تصل إلى الموقع، ويُعيد الشحنة إذا وُجدت في العيّنة بلاطة مكسورة واحدة على الأقل. إذا كانت نسبة البلاط المكسور في الشحنات $5\%$ ، فإنّ احتمال إعادة الشحنة هو تقريبًا:",
  [D('0.2649'), D('0.7351'), D('0.2321'), D('0.0328')],
  r"$X\sim B(6,\,0.05)$: $P(X\ge1)=1-P(X=0)=1-(0.95)^6\approx1-0.7351=0.2649$",
  truth=r4(1 - binom(6, R(5, 100), 0)), tag='توزيع ذي الحدين: احتمال «على الأقل»'),
# [N2] 2023 #24 / 2024 #23: the empirical rule with the curve figure and the note; second use: a percentage in words on one
# side of the mean. The directive's literal example (less than the mean by more than one sigma, 16 %) is n10q28, so here
# the other reading of the same wording: less than the mean by no more than two sigma (mu - 2 sigma < X < mu = 47.5 %);
# options = neighbouring band sums: 95 % (both sides of the mean), 2.5 % (by more than two sigma), 13.5 % (one band only)
Q('f10q48', U7[2], 'easy',
  r"تتوزّع أطوال نبتات عبّاد الشمس في إحدى المزارع توزيعًا طبيعيًّا. النسبة المئوية للنبتات التي تقلّ أطوالها عن الوسط الحسابي بما لا يزيد على انحرافين معياريين هي:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [O(r'47.5\%', R(95, 2)), O(r'95\%', 95), O(r'2.5\%', R(5, 2)), O(r'13.5\%', R(27, 2))],
  r"تقلّ عن الوسط بما لا يزيد على انحرافين معياريين: $\mu-2\sigma<X<\mu$ ، ونسبتها من الشكل: $13.5\%+34\%=47.5\%$",
  truth=100*emp(-2, 0), figure=figure('f10q48', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N1] 2024 #25: P(-a < Z < b) with the table; fourth use (the 2024 #25 form): P(-0.6 < Z < 1.4), with the table shared by
# items 49-50; options = the model's grid: the sign of -0.6 kept or ignored (0.9192 - 0.7257) x the value or its complement
Q('f10q49', U7[2], 'medium',
  r"إذا كان $Z$ متغيّرًا عشوائيًّا طبيعيًّا معياريًّا، فإنّ $P(-0.6<Z<1.4)$ يساوي:",
  [D('0.6449'), D('0.1935'), D('0.3551'), D('0.8065')],
  r"$P(-0.6<Z<1.4)=P(Z<1.4)-P(Z<-0.6)=0.9192-(1-0.7257)=0.9192-0.2743=0.6449$",
  truth=lambda: Ph(R(14, 10)) - Ph(-R(6, 10)),
  lead=ztable_note([49, 50], *ZS10), group=2, tag='التوزيع الطبيعي: حساب احتمال'),
# [N5] 2026r #25 / 2023 #25: x from a given probability with the table; second use, an upper-tail probability:
# N(52, 16), P(X > x) = 0.0968 -> P(Z < z) = 0.9032, z = 1.3 -> x = 57.2 (f9q50 took P(X < x) for N(65, 25)); options =
# mu + z sigma, the z itself, z sigma (mu forgotten), mu + z sigma^2 (the variance used)
Q('f10q50', U7[2], 'medium',
  r"إذا كان: $X\sim N(52,\,16)$ ، فإنّ قيمة $x$ التي تُحقّق الاحتمال $P(X>x)=0.0968$ هي:",
  [D('57.2'), D('1.3'), D('5.2'), D('72.8')],
  r"$P(X<x)=1-0.0968=0.9032$ ، ومن الجدول $z=1.3$ ، و $\sigma=\sqrt{16}=4$ ، إذن $x=\mu+z\sigma=52+1.3(4)=57.2$",
  truth=lambda: 52 + 4*zclosest(1 - R(968, 10000), ZS10), tag='التوزيع الطبيعي: إيجاد قيمة من احتمال'),
]
