"""Full-year mock paper 16, items 26-50 (units 5-7); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
from s2_helpers import *
from u5_helpers import vt_graph as vt5, region as region5, ode_ok_rel, ode_gen_ok
from u6_helpers import iso_box, pair_opt, poly_fig, plane_pts, sign_panels, solve_k, ijk, ijk_opt
from u7_helpers import emp_fig, emp, ztable, zclosest, spinner_fig, tails_fig, tails_emp_fig
from fy_helpers import *
import numpy as np

ap16 = Symbol('a', positive=True)                                  # item 35
kp16 = Symbol('k', positive=True)                                  # item 30
uu16 = Symbol('u', nonnegative=True)                               # item 32: u = x + 4
DEG16 = {'circ': 1}                                                # item 45: options in degrees
vt16 = [(0, 2), (1, 2), (3, -2), (5, -2), (7, 2)]                  # item 29: forward, backward for 2 s, forward again
K41_16 = (4, 5, 0)                                                 # item 41: the labelled vertex (the bottom front corner)
ZS16 = (R(1, 2), R(61, 100), R(3, 4), 1, R(11, 10), R(3, 2))       # the one table of items 49-50


def tri_fig16(fig, ax):
    """item 40: triangle OKL, the vectors a = OK and b = OL drawn with their heads at K and L (as the ministry draws
    2024 #14), M the midpoint of KL and the asked segment OM dashed"""
    ax.axis('off'); ax.set_aspect('equal')
    O_, K_, L_ = np.array([0.0, 0.0]), np.array([4.6, 0.0]), np.array([3.0, 2.7])
    M_ = (K_ + L_)/2
    ax.plot([K_[0], L_[0]], [K_[1], L_[1]], color='#1f5fbf', lw=1.6)
    for end in (K_, L_):
        ax.annotate('', xy=end, xytext=O_, arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.8, mutation_scale=16,
                                                           shrinkA=0, shrinkB=0))
    ax.plot([O_[0], M_[0]], [O_[1], M_[1]], color='#d04a1a', lw=1.4, ls='--')
    ax.text(2.15, -0.55, r'$\vec{\mathbf{a}}$', fontsize=15, color='#1f5fbf')
    ax.text(1.0, 1.55, r'$\vec{\mathbf{b}}$', fontsize=15, color='#1f5fbf')
    for nm, p_, off in (('O', O_, (-0.38, -0.12)), ('K', K_, (0.14, -0.12)), ('L', L_, (-0.1, 0.18)), ('M', M_, (0.16, -0.02))):
        ax.plot(*p_, 'o', color='#222', ms=3.5)
        ax.text(p_[0] + off[0], p_[1] + off[1], f'${nm}$', fontsize=14)
    ax.set_xlim(-0.6, 5.2); ax.set_ylim(-0.8, 3.1)


def cuboid_fig16(dx_, dy_, dz_, name, pt, off=(0.0, -0.5)):
    """2023 #14 as the ministry draws it, here a cuboid: shaded, in the first octant with its hidden back vertex at the
    origin (not labelled), x toward the lower left, y toward the lower right, z up (the three edges on the axes dashed);
    the three edge lengths written on three visible edges, and only the vertex pt labelled (off = the label's offset)"""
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
        for (p_, q_), val, o_ in ((('E', 'F'), dy_, (-0.35, -0.45)), (('F', 'G'), dx_, (0.4, -0.4)), (('G', 'C'), dz_, (0.4, 0.0))):
            lab = (proj(vtx[p_]) + proj(vtx[q_]))/2 + np.array(o_)
            ax.text(*lab, f'${val}$', fontsize=13, ha='center', va='center', zorder=4)
            seen.append(lab)
        q_ = proj(pt)
        ax.plot(*q_, 'o', color='#222', ms=3.5, zorder=4)
        lab = q_ + np.array(off)
        ax.text(*lab, f'${name}$', fontsize=13, ha='center', va='center', zorder=4)
        seen.append(lab)
        xs, ys = [p_[0] for p_ in seen], [p_[1] for p_ in seen]
        pad = 0.08*s
        ax.set_xlim(min(xs) - pad, max(xs) + pad); ax.set_ylim(min(ys) - pad, max(ys) + pad)
    return draw


B16 = [
# ---------------- unit 5
# [t4] 2024 #1: integral of 3^(-x) + sin(-x); here 10^(-x) - sin(-x) (a base and a sign no sibling has: 6^(-x) + sin(-x),
# 2^(-x) + cos(-x), 5^(-x) - cos(-x)); options = the model's grid: the inner -1 used or forgotten in both terms x ln a in
# the denominator or missing
Q('f16q26', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'10^{-x}-\sin(-x)', 10**(-x) - sin(-x))),
  [A(r'-\frac{10^{-x}}{\ln 10}-\cos x+C', -10**(-x)/log(10) - cos(x)), A(r'\frac{10^{-x}}{\ln 10}+\cos x+C', 10**(-x)/log(10) + cos(x)),
   A(r'-10^{-x}-\cos x+C', -10**(-x) - cos(x)), A(r'10^{-x}+\cos x+C', 10**(-x) + cos(x))],
  r"$\displaystyle\int10^{-x}dx=\frac{10^{-x}}{-\ln10}$ ، و $\displaystyle\int-\sin(-x)\,dx=\int\sin x\,dx=-\cos x$" "\n"
  r"الناتج: $-\dfrac{10^{-x}}{\ln10}-\cos x+C$",
  truth=10**(-x) - sin(-x), tag='تكامل الاقتران الأسي'),
# [b5] 2023s #4: definite integral of a piecewise function across its break; here the cube of a linear piece first,
# (1 - 2x)^3 for x < 0, and 6x - 3x^2 for x >= 0, on [-1, 2] (the break at 0; published: squares and (5 - 2x)^3, breaks
# at 1 and 2); options = list: the right total, the first piece only (10), the second piece only (4), the chain-factor
# sign slip in the cube piece (divided by +2: -10 + 4 = -6)
Q('f16q27', U5[1], 'medium',
  r"إذا كان: $f(x)=\begin{cases}(1-2x)^{3}, & x<0\\ 6x-3x^{2}, & x\ge0\end{cases}$ ، فإنّ قيمة $\displaystyle\int_{-1}^{2}f(x)\,dx$ تساوي:",
  [O('14', 14), O('10', 10), O('4', 4), O('-6', -6)],
  r"$\displaystyle\int_{-1}^{0}(1-2x)^3dx=\left[-\frac{(1-2x)^4}{8}\right]_{-1}^{0}=-\frac18+\frac{81}{8}=10$" "\n"
  r"$\displaystyle\int_0^2(6x-3x^2)\,dx=\Big[3x^2-x^3\Big]_0^2=12-8=4$ ، والمجموع $10+4=14$",
  truth=ig((1 - 2*x)**3, (x, -1, 0)) + ig(6*x - 3*x**2, (x, 0, 2)), tag='التكامل المحدود: اقتران متعدد القاعدة'),
# [c3] 2023s #5: f'(x) = e^x + e^(-x) through (0, -1) -> f; here e^x + 4e^(-x) through (0, 1) (published: 4e^x - 3e^(-x),
# e^x - e^(-x), 2e^x + 3e^(-x)); options = sign of the e^(-x) term (-4e^(-x) right, +4e^(-x) when the division by the
# inner -1 is forgotten) x sign of the constant (each row's own working gives +4 or -4)
Q('f16q28', U5[1], 'easy',
  F(r"إذا كان: $f'(x)=«0»$ يُمثّل ميل المماس لمنحنى الاقتران $f$ ، وكان منحنى الاقتران يمرّ بالنقطة $(0,\,1)$ ، فإنّ قاعدة الاقتران $f$ هي:", (r'e^{x}+4e^{-x}', exp(x) + 4*exp(-x))),
  [O(r'f(x)=e^{x}-4e^{-x}+4', exp(x) - 4*exp(-x) + 4, 'eq'), O(r'f(x)=e^{x}-4e^{-x}-4', exp(x) - 4*exp(-x) - 4, 'eq'),
   O(r'f(x)=e^{x}+4e^{-x}-4', exp(x) + 4*exp(-x) - 4, 'eq'), O(r'f(x)=e^{x}+4e^{-x}+4', exp(x) + 4*exp(-x) + 4, 'eq')],
  r"$f(x)=\displaystyle\int\left(e^x+4e^{-x}\right)dx=e^x-4e^{-x}+C$" "\n"
  r"$f(0)=1-4+C=1 \Rightarrow C=4$ ، إذن $f(x)=e^x-4e^{-x}+4$",
  truth=(lambda F_: F_ + 1 - F_.subs(x, 0))(ig(exp(x) + 4*exp(-x), x)), tag='إيجاد الاقتران بمعلومية مشتقته ونقطة'),
# [v1] 2023 #12: v-t graph and the start -> the final position; use 2 of this set, a new shape: forward at 2 m/s, a
# straight fall through the axis at t = 2 to -2 m/s, backward at 2 m/s for 2 s, then a straight rise through the axis at
# t = 6 back to 2 m/s (areas +2 +1 -1 -4 -1 +1: displacement -2, distance 10), start x = 6; options = displacement or
# distance x start added or not (4, -2, 16, 10)
Q('f16q29', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى السرعة المتجهة – الزمن لجُسيم يتحرّك على المحور $x$ في الفترة الزمنية $[0,\,7]$. إذا بدأ الجُسيم حركته من $x=6$ عندما $t=0$ ، فإنّ الموقع النهائي للجُسيم هو:",
  [O('4', 4, units='m'), O('-2', -2, units='m'), O('16', 16, units='m'), O('10', 10, units='m')],
  r"الإزاحة: $(2+1+1)-(1+4+1)=-2\ \text{m}$ (المساحة فوق المحور ناقص المساحة تحته)، والموقع النهائي: $6+(-2)=4\ \text{m}$",
  truth=6 + pw_integral(vt16, 0, 7), figure=figure('f16q29', vt5(vt16, 7, -2, 2), 4.0, 3.0), tag='الحركة من منحنى السرعة–الزمن'),
# [o3] E (old curriculum: 2021s #8: the integral from 0 to k of x(2 - x) = 0 -> k = 3, the zero 2 of the integrand a trap;
# 2022s #6, 2021 #14), template 2025 #4: the directive's second form, two equal integrals: the integral from 0 to k of x^2
# = the integral from 0 to k of 6x -> k^3/3 = 3k^2, k = 9 (published: 3x^2 - 8x = 0 and x^2 - 5x = 0); options = the right
# k, the meeting point 6 of the two integrands (x^2 = 6x), 6x integrated as 6x^2 (k = 18), x^2 integrated as x^3 (k = 3)
Q('f16q30', U5[1], 'medium',
  F(r"إذا كان: $\displaystyle\int_{0}^{k}«0»\,dx=\int_{0}^{k}«1»\,dx$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:", (r'x^{2}', x**2), (r'6x', 6*x)),
  [O('9', 9), O('6', 6), O('18', 18), O('3', 3)],
  r"$\displaystyle\int_0^kx^2\,dx=\frac{k^3}{3}$ ، و $\displaystyle\int_0^k6x\,dx=3k^2$" "\n"
  r"$\dfrac{k^3}{3}=3k^2 \Rightarrow k^2(k-9)=0 \Rightarrow k=9$ (لأن $k>0$)",
  truth=lambda: solve(Eq(ig(x**2, (x, 0, kp16)), ig(6*x, (x, 0, kp16))), kp16)[0], tag='التكامل المحدود: إيجاد ثابت'),
# [r1] 2026 #32: sin^2 3x/cos^4 3x = tan^2 3x sec^2 3x; here sin^3(x/3)/cos^5(x/3) = tan^3(x/3) sec^2(x/3) (u = tan(x/3);
# published (power, k) = (4, 3), (2, 1/2), (2, 4), (3, 2) and the cot form (2, 2)); options = the model's grid: coefficient
# 3/4 (divided by the chain factor 1/3 and the power 4) or 1/12 (multiplied by the chain factor) x tan vs sec
Q('f16q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sin^{3}\frac{x}{3}}{\cos^{5}\frac{x}{3}}', sin(x/3)**3/cos(x/3)**5)),
  [A(r'\frac{3}{4}\tan^{4}\frac{x}{3}+C', R(3, 4)*tan(x/3)**4), A(r'\frac{1}{12}\tan^{4}\frac{x}{3}+C', tan(x/3)**4/12),
   A(r'\frac{3}{4}\sec^{4}\frac{x}{3}+C', R(3, 4)*sec(x/3)**4), A(r'\frac{1}{12}\sec^{4}\frac{x}{3}+C', sec(x/3)**4/12)],
  r"$\dfrac{\sin^3\frac x3}{\cos^5\frac x3}=\tan^3\dfrac x3\sec^2\dfrac x3$ ، و $u=\tan\dfrac x3 \Rightarrow du=\dfrac13\sec^2\dfrac x3\,dx$: $\displaystyle3\int u^3du=\frac{3u^4}{4}=\frac34\tan^4\frac x3+C$",
  truth=sin(x/3)**3/cos(x/3)**5, tag='التكامل بالتعويض: قوى الاقترانات المثلثية'),
# [d1] 2026r #9: definite integral of x times a cube root of (x + c)^2 with the leftover x written in u; here (x + 4)^2 on
# [-4, -3], u = x + 4, x = u - 4 (published: (x + 3)^2, (x - 2)^2 and the square roots of x - 3, x + 2); options = sign x
# (x = u - 4 vs u + 4)
Q('f16q32', U5[2], 'medium',
  F(r"قيمة: $\displaystyle\int_{-4}^{-3}«0»\,dx$ هي:", (r'x\sqrt[3]{(x+4)^{2}}', x*((x + 4)**2)**R(1, 3))),
  [O(r'-\frac{81}{40}', -R(81, 40)), O(r'\frac{81}{40}', R(81, 40)), O(r'\frac{111}{40}', R(111, 40)), O(r'-\frac{111}{40}', -R(111, 40))],
  r"$u=x+4 \Rightarrow du=dx$ ، و $x=u-4$ ، والحدود: $x=-4\to u=0$ ، $x=-3\to u=1$" "\n"
  r"$\displaystyle\int_0^1(u-4)u^{\frac23}du=\left[\frac38u^{\frac83}-\frac{12}{5}u^{\frac53}\right]_0^1=\frac38-\frac{12}{5}=-\frac{81}{40}$",
  truth=ig((uu16 - 4)*uu16**R(2, 3), (uu16, 0, 1)), tag='التكامل المحدود بالتعويض'),
# [f3] 2025 #10: 1/(x^2 (x - 1)), a repeated linear factor; use 2: x (x - c)^2, here (x + 8)/(x (x + 2)^2) = 2/x - 2/(x + 2)
# - 3/(x + 2)^2 (published: 4/(x (x - 2)^2), (5x + 3)/(x (x + 1)^2)); options = which log carries the minus x sign of the
# 3/(x + 2) term
Q('f16q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{x+8}{x(x+2)^{2}}', (x + 8)/(x*(x + 2)**2))),
  [A(r'2\ln\left|x\right|-2\ln\left|x+2\right|+\frac{3}{x+2}+C', 2*log(x) - 2*log(x + 2) + 3/(x + 2)),
   A(r'2\ln\left|x\right|-2\ln\left|x+2\right|-\frac{3}{x+2}+C', 2*log(x) - 2*log(x + 2) - 3/(x + 2)),
   A(r'2\ln\left|x+2\right|-2\ln\left|x\right|+\frac{3}{x+2}+C', 2*log(x + 2) - 2*log(x) + 3/(x + 2)),
   A(r'2\ln\left|x+2\right|-2\ln\left|x\right|-\frac{3}{x+2}+C', 2*log(x + 2) - 2*log(x) - 3/(x + 2))],
  r"$\dfrac{x+8}{x(x+2)^2}=\dfrac Ax+\dfrac{B}{x+2}+\dfrac{D}{(x+2)^2} \Rightarrow x+8=A(x+2)^2+Bx(x+2)+Dx$" "\n"
  r"عند $x=0$: $8=4A \Rightarrow A=2$ ، وعند $x=-2$: $6=-2D \Rightarrow D=-3$ ، ومعامل $x^2$: $0=A+B \Rightarrow B=-2$" "\n"
  r"$\displaystyle\int\left(\frac2x-\frac{2}{x+2}-\frac{3}{(x+2)^2}\right)dx=2\ln|x|-2\ln|x+2|+\frac{3}{x+2}+C$",
  truth=(x + 8)/(x*(x + 2)**2), tag='التكامل بالكسور الجزئية: عامل مكرر'),
# [h5] 2023s #10: x csc^2 x by parts (the second integral is the integral of cot); here x csc^2(x/2) (u = x, v = -2 cot(x/2);
# published: x csc^2 x, 3x csc^2 x, x csc^2 2x, x sec^2 x, 4x sec^2 2x); options = the grid of n7q13: sign of v (both terms
# flip) x ln|sin| vs ln|cos|
Q('f16q34', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'x\csc^{2}\frac{x}{2}', x*csc(x/2)**2)),
  [A(r'-2x\cot\frac{x}{2}+4\ln\left|\sin\frac{x}{2}\right|+C', -2*x*cot(x/2) + 4*log(sin(x/2))),
   A(r'2x\cot\frac{x}{2}-4\ln\left|\sin\frac{x}{2}\right|+C', 2*x*cot(x/2) - 4*log(sin(x/2))),
   A(r'-2x\cot\frac{x}{2}+4\ln\left|\cos\frac{x}{2}\right|+C', -2*x*cot(x/2) + 4*log(cos(x/2))),
   A(r'2x\cot\frac{x}{2}-4\ln\left|\cos\frac{x}{2}\right|+C', 2*x*cot(x/2) - 4*log(cos(x/2)))],
  r"بالأجزاء: $u=x \Rightarrow du=dx$ ، $dv=\csc^2\frac x2\,dx \Rightarrow v=-2\cot\frac x2$" "\n"
  r"$\displaystyle\int x\csc^2\frac x2\,dx=-2x\cot\frac x2+2\int\cot\frac x2\,dx=-2x\cot\frac x2+4\ln\left|\sin\frac x2\right|+C$",
  truth=x*csc(x/2)**2, tag='التكامل بالأجزاء'),
# [a1] 2026 #35: the area under 4/x from x = 1 to x = a equals 12 -> a = e^3 (stem only, as the model); use 3: a fractional
# coefficient, 1/(2x) and the area 3 -> ln a = 6 (published coefficients 2-9 and 2/(x + 3)); options = powers of e: the
# coefficient 1/2 inverted (2 ln a = 3: e^(3/2)), ln 1 taken as 1 (e^7), the coefficient forgotten (e^3)
Q('f16q35', U5[5], 'easy',
  F(r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»\ ,\ x>0$ والمحور $x$ والمستقيمين: $x=1\ ,\ x=a$ تساوي $3$ وحدات مربعة، فإنّ قيمة الثابت $a$ ، حيث $a>1$ هي:", (r'\frac{1}{2x}', 1/(2*x))),
  [O(r'e^{6}', E**6), O(r'e^{\frac{3}{2}}', E**R(3, 2)), O(r'e^{7}', E**7), O(r'e^{3}', E**3)],
  r"$\displaystyle\int_1^a\frac{1}{2x}\,dx=\frac12\big[\ln x\big]_1^a=\frac12\ln a-\frac12\ln1=\frac12\ln a$ ، و $\dfrac12\ln a=3 \Rightarrow \ln a=6 \Rightarrow a=e^6$",
  truth=lambda: solve(ig(1/(2*x), (x, 1, ap16)) - 3, ap16)[0], tag='المساحة: إيجاد ثابت'),
# [a9] E (expected; essays 2024s Q3a, 2024 Q3b, 2026r Q3a, 2023 Q3a), template 2026 #36: washers from a figure; use 3: a root
# curve over a horizontal line, closed by a vertical line: sqrt x above y = 1 from their meeting point x = 1 to the line
# x = 4 (published pairs: sqrt x and x, sqrt x and x^2, 2x and x^2, x + 1 and (x - 1)^2, x and x^3, 3 - x^2 and x^2 + 1,
# 5 - x^2 and x + 3, x^2 and y = 1, 9 - x^2 and y = 5, x and 1/x with x = 2, 2x - x^2 and x^2); options = pi times the
# integral of (f - g)^2 (7pi/6), pi forgotten, the subtraction in the wrong order
Q('f16q36', U5[5], 'hard',
  F(r"اعتمادًا على الشكل الآتي الذي يُبيّن منحنى الاقتران: $f(x)=«0»$ والمستقيمين: $y=1\ ,\ x=4$ ، فإنّ حجم المُجسَّم الناتج من دوران المنطقة المُظلَّلة حول المحور $x$ (بالوحدات المكعبة) هو:", (r'\sqrt{x}', sqrt(x))),
  [O(r'\frac{9\pi}{2}', 9*pi/2), O(r'\frac{7\pi}{6}', 7*pi/6), O(r'\frac{9}{2}', R(9, 2)), O(r'-\frac{9\pi}{2}', -9*pi/2)],
  r"التقاطع: $\sqrt x=1 \Rightarrow x=1$ ، والمنطقة من $x=1$ إلى المستقيم $x=4$ ، وفيها $\sqrt x\ge1$" "\n"
  r"$V=\pi\displaystyle\int_1^4\left((\sqrt x)^2-1^2\right)dx=\pi\left[\frac{x^2}{2}-x\right]_1^4=\pi\left(4+\frac12\right)=\frac{9\pi}{2}$",
  truth=(lambda r_: pi*ig(sqrt(x)**2 - 1, (x, r_, 4)))(solve(Eq(sqrt(x), 1), x)[0]),
  figure=figure('f16q36', bare_fill([(sqrt(x), '#1f5fbf'), (1 + 0*x, '#d04a1a')], (sqrt(x), 1 + 0*x, 1, 4), (-0.4, 5.4), (-0.35, 2.75),
                                    [(1.75, 1.55, r'$f(x)$', '#1f5fbf'), (4.55, 0.72, r'$y=1$', '#d04a1a')], vlines=[(4, r'$x=4$', 2.45)]), 3.6, 2.8),
  tag='الحجوم الدورانية: طريقة الحلقات'),
# [e6] 2025 #12: dy/dx = ((linear) trig y)^2/(linear) through a point (a product with a cancelling factor); here
# ((2x - 1) cos y)^2/(2x - 1) = (2x - 1) cos^2 y through (1, pi/4) -> tan y = x^2 - x + 1 (published: ((x - 2) sin y)^2/(x - 2)
# at (4, pi/4), ((x + 2) cos y)^2/(x + 2) at (0, pi/4)); options = the model's grid: tan y vs -cot y (sec^2 integrated by
# the csc^2 rule) x sign of the constant (each row with its own constant: +1, -1)
IndexQ('f16q37', U5[6], 'medium',
  F(r"حلّ المعادلة التفاضلية: $\dfrac{dy}{dx}=«0»$ الذي تُحقّقه النقطة $\left(1,\,\frac{\pi}{4}\right)$ هو:", (r'\frac{\left((2x-1)\cos y\right)^{2}}{2x-1}', ((2*x - 1)*cos(y))**2/(2*x - 1))),
  [O(r'\tan y=x^{2}-x+1', tan(y) - x**2 + x - 1, 'rel'), O(r'\tan y=x^{2}-x-1', tan(y) - x**2 + x + 1, 'rel'),
   O(r'-\cot y=x^{2}-x-1', -cot(y) - x**2 + x + 1, 'rel'), O(r'-\cot y=x^{2}-x+1', -cot(y) - x**2 + x - 1, 'rel')],
  r"$\dfrac{dy}{dx}=(2x-1)\cos^2y \Rightarrow \sec^2y\,dy=(2x-1)\,dx \Rightarrow \tan y=x^2-x+C$" "\n"
  r"عند $\left(1,\frac{\pi}{4}\right)$: $1=1-1+C \Rightarrow C=1$",
  truth=lambda vals: only(vals, lambda F_: ode_ok_rel(F_, ((2*x - 1)*cos(y))**2/(2*x - 1), 1, pi/4)), tag='المعادلات التفاضلية: الحل الخاص'),
# ---------------- unit 6
# [v1b] 2026r #13: one end and the midpoint -> the other end; use 1: S the midpoint of RT and R given (new letters;
# published: M with P, N with A); options = 2S - R, 2R - S (the end and the midpoint exchanged), R - 2S (the overall sign
# slip) and 2S - R with the sign of -3 lost in x (2 - 3 = -1)
Q('f16q38', U6[1], 'easy',
  r"إذا كانت النقطة $S(1,\,-2,\,3)$ منتصف القطعة المستقيمة $\overline{RT}$ ، وكانت $R(-3,\,4,\,5)$ ، فإنّ إحداثيات النقطة $T$ هي:",
  [pt_opt(5, -8, 1), pt_opt(-7, 10, 7), pt_opt(-5, 8, -1), pt_opt(-1, -8, 1)],
  r"$S=\dfrac{R+T}{2} \Rightarrow T=2S-R$" "\n"
  r"$T=\big(2(1)-(-3),\ 2(-2)-4,\ 2(3)-5\big)=(5,\,-8,\,1)$",
  truth=lambda: (lambda q_: T3(q_.subs(solve(list((V(-3, 4, 5) + q_)/2 - V(1, -2, 3)), list(q_), dict=True)[0])))(Matrix(symbols('q1:4'))),
  tag='المتجهات: منتصف قطعة مستقيمة'),
# [v2b] 2024 #20: two parallel vectors with an unknown in each -> a + b; here the unknowns in the third component of u and
# the first of v, u = <-1, 2, a + 3>, v = <b - 1, -6, 6> (v = -3u; published unknown places: (u_x, v_z), (u_y, v_x),
# (u_y, v_z)); options = a + b, the sign of the ratio slipped (k = 3: -1 - 2 = -3), a - b (-9), one unknown only (b = 4)
Q('f16q39', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle -1,\,2,\,a+3\rangle$ ، $\vec{\mathbf{v}}=\langle b-1,\,-6,\,6\rangle$ ، وكان: $\vec{\mathbf{u}}\parallel\vec{\mathbf{v}}$ ، فإنّ قيمة $(a+b)$ هي:",
  [O('-1', -1), O('-3', -3), O('-9', -9), O('4', 4)],
  r"$\vec{\mathbf{v}}=k\vec{\mathbf{u}}$: من المركبة الثانية $-6=2k \Rightarrow k=-3$" "\n"
  r"$b-1=-3(-1)=3 \Rightarrow b=4$ ، و $6=-3(a+3) \Rightarrow a+3=-2 \Rightarrow a=-5$ ، إذن $a+b=-1$",
  truth=lambda: (lambda s_: s_[a] + s_[b])(solve(list(V(-1, 2, a + 3).cross(V(b - 1, -6, 6))), [a, b], dict=True)[0]),
  tag='توازي المتجهات وإيجاد ثابت'),
# [v3e] 2024 #14: triangle OAB with OA = a, OB = b on the sides and D the midpoint of AB -> OD = (1/2)(a + b); here the
# model's median with new letters: triangle OKL, OK = a, OL = b, M the midpoint of KL -> OM (paper 2 took the median from
# another vertex); options = the model's four: (1/2)(a + b), a + b (the half forgotten), (1/2)(b - a) (KM), b - a (KL)
Q('f16q40', U6[1], 'easy',
  r"في الشكل الآتي $OKL$ مثلث فيه: $\overrightarrow{OK}=\vec{\mathbf{a}}$ ، $\overrightarrow{OL}=\vec{\mathbf{b}}$. إذا كانت $M$ نقطة منتصف $\overline{KL}$ ، فإنّ $\overrightarrow{OM}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو:",
  [vopt((va + vb)/2), vopt(va + vb), vopt((vb - va)/2), vopt(vb - va)],
  r"$\overrightarrow{OM}=\overrightarrow{OK}+\overrightarrow{KM}=\vec{\mathbf{a}}+\dfrac12\left(\vec{\mathbf{b}}-\vec{\mathbf{a}}\right)=\dfrac12\vec{\mathbf{a}}+\dfrac12\vec{\mathbf{b}}$ (لأن $M$ منتصف $\overline{KL}$)",
  truth=(va + vb)/2, figure=figure('f16q40', tri_fig16, 3.6, 2.6), tag='المتجهات: الجمع الهندسي من الشكل'),
# [v14b] 2023 #14: the coordinates of one labelled vertex read from the ministry's drawing; here a cuboid with its edge
# lengths 4, 5, 2 written on the edges and the bottom front vertex asked (in the xy plane, z = 0; published: the vertex
# above the x-axis end, the one above the y-axis end, the top front one); options = other vertices of the solid (the
# x-axis end, the y-axis end, the one above it)
Q('f16q41', U6[1], 'easy',
  r"اعتمادًا على الشكل الآتي الذي يُمثّل متوازي مستطيلات أحد رؤوسه نقطة الأصل، وأطوال أحرفه بالوحدات مكتوبة عليه، فإنّ إحداثيات الرأس $K$ هي:",
  [pt_opt(4, 5, 0), pt_opt(4, 0, 0), pt_opt(0, 5, 0), pt_opt(4, 5, 2)],
  r"$K$ هو الرأس الأمامي السفلي: يبعد $4$ في اتجاه المحور $x$ (طول الأحرف الموازية له)، و $5$ في اتجاه المحور $y$ ، ويقع على قاعدة متوازي المستطيلات في المستوى $xy$ ، إذن $K(4,\,5,\,0)$",
  truth=Tuple(*K41_16), figure=figure('f16q41', cuboid_fig16(4, 5, 2, 'K', K41_16), 3.4, 3.0), tag='المتجهات من شكل ثلاثي الأبعاد'),
# [L2] 2024s #19: a point whose coordinates all contain the unknown lies on a line; use 2: (a + 1, 3 - 2a, 2a) on
# <6, -7, 1> + t<-1, 2, 1> (a = 2, t = 3; published: (2a - 1, a + 3, -3a), (1 - a, a, a + 3), (2a, a + 1, -a)); options = a,
# the parameter t (3), t = a - 5 (the sign of t lost in x: a = -4), t taken equal to a in z (a = 1)
Q('f16q42', U6[2], 'medium',
  r"إذا كانت النقطة $(a+1,\,3-2a,\,2a)$ تقع على المستقيم: $\vec{\mathbf{r}}=\langle 6,\,-7,\,1\rangle+t\langle -1,\,2,\,1\rangle$ ، فإنّ قيمة الثابت $a$ هي:",
  [O('2', 2), O('3', 3), O('-4', -4), O('1', 1)],
  r"من المركبة $x$: $a+1=6-t \Rightarrow t=5-a$ ، ومن المركبة $z$: $2a=1+t=6-a \Rightarrow a=2$ (ومنه $t=3$)" "\n"
  r"تحقّق من المركبة $y$: $3-2(2)=-1$ و $-7+2(3)=-1$ ✔",
  truth=lambda: solve(list(V(a + 1, 3 - 2*a, 2*a) - V(6, -7, 1) - t*V(-1, 2, 1)), [a, t], dict=True)[0][a],
  tag='نقطة على مستقيم وإيجاد ثابت'),
# [L3] 2024 #19 / 2025s #17: the point where a line meets a coordinate plane; use 2: the xy plane (z = -3 + t = 0, t = 3;
# published xy: <-1, 5, 4> + t<1, -1, -2>, <-3, 6, -4> + t<3, -2, 2>, <3, -2, 4> + t<1, 2, -2>; paper 11: yz); options =
# the right point, the sign of t slipped (t = -3), the points on the other planes (xz, yz)
Q('f16q43', U6[2], 'medium',
  r"إذا كانت: $\vec{\mathbf{r}}=\langle 4,\,1,\,-3\rangle+t\langle 2,\,-1,\,1\rangle$ معادلة متجهة للمستقيم $l$ ، فإنّ إحداثيات نقطة تقاطع المستقيم $l$ مع المستوى $xy$ هي:",
  [pt_opt(10, -2, 0), pt_opt(-2, 4, 0), pt_opt(6, 0, -2), pt_opt(0, 3, -5)],
  r"على المستوى $xy$ يكون $z=0$: $-3+t=0 \Rightarrow t=3$" "\n" r"النقطة: $(4+2(3),\ 1-3,\ 0)=(10,\,-2,\,0)$",
  truth=lambda: (lambda p_: T3(p_.subs(t, solve(p_[2], t)[0])))(V(4, 1, -3) + t*V(2, -1, 1)), tag='تقاطع مستقيم مع مستوى إحداثي'),
# [D5] 2026 #45: triangle area from two side vectors whose dot product is zero (the right angle not stated); use 1: the
# right angle at A, AB = <2, -2, 1> (length 3) and AC = <4, 8, 8> (length 12; published legs 6 & 9, 7 & 14, 6 & 12, 6 & 15,
# 9 & 18, 9 & 12); options = the model's list: (1/2)|AB||AC|, without the 1/2, the two lengths added (15), |AC| taken as
# the sum of its components (1/2 x 3 x 20 = 30)
Q('f16q44', U6[3], 'medium',
  r"إذا كان $ABC$ مثلثًا فيه: $\overrightarrow{AB}=\langle 2,\,-2,\,1\rangle$ ، و $\overrightarrow{AC}=\langle 4,\,8,\,8\rangle$ ، فإنّ مساحته بالوحدات المربعة تساوي:",
  [O('18', 18), O('36', 36), O('15', 15), O('30', 30)],
  r"$\overrightarrow{AB}\cdot\overrightarrow{AC}=8-16+8=0$ ، فالزاوية $A$ قائمة" "\n"
  r"$|\overrightarrow{AB}|=\sqrt{4+4+1}=3$ ، $|\overrightarrow{AC}|=\sqrt{16+64+64}=12$ ، والمساحة $\frac12\times3\times12=18$",
  truth=V(2, -2, 1).cross(V(4, 8, 8)).norm()/2, tag='مساحة مثلث باستعمال الضرب القياسي'),
# [D8] E (expected; the book: the angle between two vectors given by components), template 2025 #20; use 1: an acute
# special angle, here 30 degrees (published: 45 degrees, pi/3, 2pi/3): u = <1, -2, -1>, v = <2, -2, 0>, u . v = 6,
# |u| = sqrt 6, |v| = 2 sqrt 2, cos = 6/(2 sqrt 12) = sqrt3/2; options in degrees: 30, the obtuse angle of the same reference
# (150: the sign of the cosine slipped), sqrt3/2 read as a sine (60), both (120)
Q('f16q45', U6[3], 'medium',
  r"إذا كان: $\vec{\mathbf{u}}=\langle 1,\,-2,\,-1\rangle$ ، $\vec{\mathbf{v}}=\langle 2,\,-2,\,0\rangle$ ، فإنّ قياس الزاوية بين المتجهين $\vec{\mathbf{u}}$ و $\vec{\mathbf{v}}$ هو:",
  [O(r'30^{\circ}', 30, sym=DEG16), O(r'150^{\circ}', 150, sym=DEG16), O(r'60^{\circ}', 60, sym=DEG16), O(r'120^{\circ}', 120, sym=DEG16)],
  r"$\vec{\mathbf{u}}\cdot\vec{\mathbf{v}}=2+4+0=6$ ، $|\vec{\mathbf{u}}|=\sqrt{1+4+1}=\sqrt6$ ، $|\vec{\mathbf{v}}|=\sqrt{4+4+0}=2\sqrt2$" "\n"
  r"$\cos\theta=\dfrac{6}{\sqrt6\cdot2\sqrt2}=\dfrac{6}{2\sqrt{12}}=\dfrac{6}{4\sqrt3}=\dfrac{\sqrt3}{2} \Rightarrow \theta=30^{\circ}$",
  truth=lambda: acos(V(1, -2, -1).dot(V(2, -2, 0))/(V(1, -2, -1).norm()*V(2, -2, 0).norm()))*180/pi, tag='الزاوية بين متجهين'),
# ---------------- unit 7
# [G1] 2026r #21: repeated trials until the first success in a context; use 3: P(X = 2) with fractions (an archer, p = 3/4;
# f7q46: a generator, 2/5); options = q p, p (X = 1), q^2 p (X = 3), q (p forgotten)
Q('f16q46', U7[1], 'easy',
  r"يرمي رامٍ سهامًا نحو هدف واحدًا تلو الآخر، على أن يتوقّف عند أوّل سهم يُصيب الهدف. إذا كان احتمال أن يُصيب السهم الواحد الهدف هو $\frac{3}{4}$ ، فإنّ احتمال أن يتوقّف الرامي بعد رميه سهمين بالضبط هو:",
  [O(r'\frac{3}{16}', R(3, 16)), O(r'\frac{3}{4}', R(3, 4)), O(r'\frac{3}{64}', R(3, 64)), O(r'\frac{1}{4}', R(1, 4))],
  r"$X\sim Geo\left(\frac34\right)$: يتوقّف بعد سهمين إذا أخطأ الأول وأصاب الثاني: $P(X=2)=\left(\frac14\right)\left(\frac34\right)=\frac{3}{16}$",
  truth=geo(R(3, 4), 2), tag='التوزيع الهندسي: تجربة حتى أول نجاح'),
# [B2] 2023s #22 / 2024 #21: P(X = k) of a binomial variable in a short context; use 1 (fractions): a basketball player
# scores a free throw with probability 2/3, 3 throws, exactly 2 -> 3(2/3)^2(1/3) = 4/9 (paper 3: seeds, paper 8: a
# multiple-choice guess); options = 2x2 grid: the coefficient C(3, 2) kept or forgotten x the exponents right or swapped
Q('f16q47', U7[1], 'easy',
  r"احتمال أن يُصيب لاعب كرة سلّة الرمية الحرّة هو $\frac{2}{3}$. إذا سدّد اللاعب $3$ رميات حرّة، فإنّ احتمال أن يُصيب رميتين منها بالضبط هو:",
  [O(r'\frac{4}{9}', R(4, 9)), O(r'\frac{4}{27}', R(4, 27)), O(r'\frac{2}{9}', R(2, 9)), O(r'\frac{2}{27}', R(2, 27))],
  r"$X\sim B\left(3,\,\frac23\right)$: $P(X=2)=\binom32\left(\frac23\right)^2\left(\frac13\right)^1=3\times\frac49\times\frac13=\frac49$",
  truth=binom(3, R(2, 3), 2), tag='توزيع ذي الحدين: حساب احتمال'),
# [N2] 2023 #24: P between mu - 2 sigma and mu + sigma by the empirical rule (figure and note); use 1 (form 1, the
# directive's own interval; f7q48 took mu - sigma to mu + 2 sigma): ambulance response times N(12, 2^2), between 8 min and 14 min;
# options = neighbouring band sums: the right three bands (0.815), mu +- 2 sigma (0.95), mu +- sigma (0.68), everything
# below mu + sigma (0.84)
Q('f16q48', U7[2], 'easy',
  r"تتوزّع أزمنة وصول سيارات الإسعاف إلى مواقع البلاغات في إحدى المدن توزيعًا طبيعيًّا وسطه الحسابي $12\ \text{min}$ وانحرافه المعياري $2\ \text{min}$. إذا اختير بلاغ عشوائيًّا، فإنّ احتمال أن يتراوح زمن وصول سيارة الإسعاف إليه بين $8\ \text{min}$ و $14\ \text{min}$ هو:" "\n"
  r"ملحوظة: يمكنك الاستفادة من القاعدة التجريبية المبيّنة في الشكل الآتي.",
  [D('0.815'), D('0.95'), D('0.68'), D('0.84')],
  r"$8=12-2(2)=\mu-2\sigma$ ، و $14=12+2=\mu+\sigma$ ، ومن الشكل: $0.135+0.34+0.34=0.815$",
  truth=emp(-2, 1), figure=figure('f16q48', emp_fig, 4.4, 2.4), tag='التوزيع الطبيعي: القاعدة التجريبية'),
# [N1] 2024 #25: P(a < X < b) on both sides of the mean with the table (use 3), shared by items 49-50: X ~ N(25, 4),
# P(23 < X < 28) -> z = -1 and 1.5 (f2q49: N(12, 4), z = -0.5 and 1.5; f13q49: the Z form); options = the 2x2 grid of
# f2q49: z right or with the variance used as sigma (-0.5, 0.75) x the negative z handled by symmetry or its sign ignored
Q('f16q49', U7[2], 'medium',
  r"إذا كان: $X\sim N(25,\,4)$ ، فإنّ $P(23<X<28)$ هو:",
  [D('0.7745'), D('0.0919'), D('0.4649'), D('0.0819')],
  r"$\sigma=2$ ، $z_1=\dfrac{23-25}{2}=-1$ ، $z_2=\dfrac{28-25}{2}=1.5$" "\n"
  r"$P(-1<Z<1.5)=P(Z<1.5)-\big(1-P(Z<1)\big)=0.9332-0.1587=0.7745$",
  truth=lambda: Ph(R(28 - 25)/sqrt(4)) - Ph(R(23 - 25)/sqrt(4)),
  lead=ztable_note([49, 50], *ZS16), group=2, tag='التوزيع الطبيعي: حساب احتمال'),
# [N6] 2026 #49: a symmetric interval with a given probability -> k; use 2, the directive's second form P(mu - k < X < mu + k):
# X ~ N(70, 100), 2P(Z < k/10) - 1 = 0.7286 -> P(Z < k/10) = 0.8643, k/10 = 1.1, k = 11 (paper 2: N(45, 16) and 0.7888;
# paper 12: the Z form with 0.8904); options = sigma z (right), sigma times the neighbouring entry 1 (10), the probability
# looked up directly (closest entry 0.7291: z = 0.61, 6.1), sigma/z (the equation inverted, 9.09)
Q('f16q50', U7[2], 'medium',
  r"إذا كان: $X\sim N(70,\,100)$ ، وكان: $P(70-k<X<70+k)=0.7286$ ، حيث $k>0$ ، فإنّ قيمة الثابت $k$ هي:",
  [O('11', 11), O('10', 10), D('6.1'), D('9.09')],
  r"$\sigma=10$: $P\left(-\frac{k}{10}<Z<\frac{k}{10}\right)=2P\left(Z<\frac{k}{10}\right)-1=0.7286 \Rightarrow P\left(Z<\frac{k}{10}\right)=0.8643$" "\n"
  r"من الجدول $\dfrac{k}{10}=1.1$ ، إذن $k=10\times1.1=11$",
  truth=lambda: sqrt(100)*zclosest((1 + R(7286, 10000))/2, ZS16), tag='التوزيع الطبيعي: فترة متماثلة وإيجاد ثابت'),
]
