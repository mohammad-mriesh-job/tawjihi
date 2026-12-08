"""Full-year mock paper 38, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and names
its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet); BOOK gap = an idea of the 2008 student book that papers 1-30 do not ask
(BOOK_GAPS.md), written with a ministry template and no harder than the ministry items of its lesson."""
import math
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
S38Q9 = 2*t**3 - 9*t**2 + 12*t + 4             # f38q9: s(t) - s(0) = t(2t^2 - 9t + 12), the quadratic has no real root
F38Q12 = [(0, 4), (2, 2), (6, 4), (8, 0)]       # f38q12: graph of f; x = 4 on the rising piece of slope 1/2, f(4) = 3
XT38 = t**3 - 3*t**2                            # f38q14: x(t); dx/dt = 3t(t - 2) = 0 at t = 2
YT38 = 6*t - t**2                               # f38q14: y(t); dy/dt = 6 - 2t = 0 at t = 3 (horizontal tangent, the decoy)
C38Q17 = y**2 - 16*x                            # f38q17: the relation (= 0); dy/dx = 8/y


def returns38(s_):
    """f38q9: the instants t > 0 at which the particle is back at s(0), as a sorted tuple (empty: it never returns)."""
    return tuple(sorted(r_ for r_ in solve(s_ - s_.subs(t, 0), t) if r_.is_real and r_ > 0))


def vtan_param38(xt, yt):
    """f38q14: the point (x, y) where the parametric curve has a VERTICAL tangent: dx/dt = 0 with dy/dt != 0, t > 0."""
    ts = [r_ for r_ in solve(diff(xt, t), t) if r_.is_real and r_ > 0 and diff(yt, t).subs(t, r_) != 0]
    assert len(ts) == 1, ts
    return Tuple(xt.subs(t, ts[0]), yt.subs(t, ts[0]))


def perp_point38(rel, line_slope):
    """f38q17: the single point of rel = 0 where the tangent is perpendicular to a line of slope line_slope."""
    m_ = -1/line_slope
    pts = solve([rel, numer(together(idiff(rel, y, x) - m_))], [x, y], dict=True)
    pts = [Tuple(p_[x], p_[y]) for p_ in pts if p_[x].is_real and p_[y].is_real]
    assert len(pts) == 1, pts
    return pts[0]


def fig_balloon38():
    """f38q18: a balloon rising vertically above the point P of a straight horizontal road and a bicycle riding away from P along the road
    (arrows); the height y, the distance x and the distance D between them (dashed); generic lengths (the numbers are in the stem only)."""
    def draw(fig, ax):
        from matplotlib.patches import Circle, Rectangle
        ax.set_aspect('equal'); ax.axis('off')
        yb, xc = 4.6, 5.6
        ax.plot([-1.4, 8.6], [0, 0], color='#333333', lw=1.6, zorder=2)
        ax.plot([0, 0], [0, yb], color='#d04a1a', lw=1.0, ls=(0, (5, 4)), zorder=1)
        ax.plot([0.35, 0.35, 0], [0, 0.35, 0.35], color='#333333', lw=0.9, zorder=2)
        ax.add_patch(Rectangle((-0.3, yb), 0.6, 0.45, color='#8a5a2b', zorder=4))
        ax.plot([-0.3, -0.78], [yb + 0.45, yb + 1.25], color='#8a5a2b', lw=0.9, zorder=3)
        ax.plot([0.3, 0.78], [yb + 0.45, yb + 1.25], color='#8a5a2b', lw=0.9, zorder=3)
        ax.add_patch(Circle((0, yb + 1.95), 0.95, color='#d04a1a', zorder=4))
        ax.annotate('', (1.45, yb + 2.3), (1.45, yb + 0.9), arrowprops=dict(arrowstyle='-|>', color='#d04a1a', lw=1.5))
        rw, fw, bb, st, hd = (xc - 0.55, 0.32), (xc + 0.55, 0.32), (xc - 0.05, 0.32), (xc - 0.25, 0.88), (xc + 0.35, 0.88)
        for c_ in (rw, fw):
            ax.add_patch(Circle(c_, 0.3, fill=False, color='#1f5fbf', lw=1.4, zorder=4))
        for p_, q_ in ((rw, bb), (bb, st), (st, rw), (bb, hd), (hd, fw), (st, hd)):
            ax.plot([p_[0], q_[0]], [p_[1], q_[1]], color='#1f5fbf', lw=1.3, zorder=4)
        ax.plot([st[0] - 0.15, st[0] + 0.15], [st[1] + 0.06, st[1] + 0.06], color='#1f5fbf', lw=2.0, zorder=4)
        ax.plot([hd[0], hd[0] + 0.12], [hd[1], hd[1] + 0.22], color='#1f5fbf', lw=1.3, zorder=4)
        ax.annotate('', (xc + 2.3, 1.45), (xc + 1.0, 1.45), arrowprops=dict(arrowstyle='-|>', color='#1f5fbf', lw=1.5))
        ax.plot([0, xc], [yb, 0], color='#333333', lw=1.3, ls='--', zorder=3)
        ax.text(-0.75, -0.65, r'$P$', fontsize=12)
        ax.annotate('', (0, -1.0), (xc, -1.0), arrowprops=dict(arrowstyle='<->', color='#333333', lw=0.9))
        ax.text(xc/2 - 0.1, -1.65, r'$x$', fontsize=12)
        ax.annotate('', (-1.0, 0), (-1.0, yb), arrowprops=dict(arrowstyle='<->', color='#333333', lw=0.9))
        ax.text(-1.65, yb/2 - 0.1, r'$y$', fontsize=12)
        ax.text(xc/2 + 0.3, yb/2 + 0.3, r'$D$', fontsize=12)
        ax.set_xlim(-2.1, 8.4); ax.set_ylim(-2.0, yb + 3.1)
    return draw


A38_2 = [
# ---------------- unit 3
# [bg3.1-5] BOOK gap (not in papers 1-30): the particle NEVER returns to its starting position: s(t) = s(0) gives t(2t^2 - 9t + 12) = 0 and the
# quadratic has no real root (discriminant 81 - 96 < 0), so t = 0 is the only solution (every return item of papers 1-30 has a positive root, f12q9:
# 16t - t^3 + 10 -> t = 4); book S1 p. 91 ex 17 (t^3 - 4t^2 + 5t: «متى يعود الجسم إلى موقعه الابتدائي؟»); template 2024 #3 (the particle's return:
# solve s(t) = s(0), t > 0) with the «أيُّ الآتية صحيحة؟» stem; options = statements: never (the answer) vs the instants of rest t = 1, 2
# (v = 6(t - 1)(t - 2) = 0 taken for the return), t = 9/2 (the term 12 dropped: 2t^2 - 9t = 0), t = 3/2 (a(t) = 12t - 18 = 0 solved)
Q('f38q9', U3[1], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»\ ,\ t\ge0$ موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. أيُّ الآتية صحيحة؟",
    (r'2t^{3}-9t^{2}+12t+4', S38Q9)),
  [T(r"لا يعود الجسم إلى موقعه الابتدائي أبدًا", ()),
   T(r"يعود الجسم إلى موقعه الابتدائي عندما $t=1$ وعندما $t=2$", (1, 2)),
   T(r"يعود الجسم إلى موقعه الابتدائي عندما $t=\frac{9}{2}$", (R(9, 2),)),
   T(r"يعود الجسم إلى موقعه الابتدائي عندما $t=\frac{3}{2}$", (R(3, 2),))],
  r"الموقع الابتدائي $s(0)=4$ ؛ $s(t)=4 \Rightarrow 2t^3-9t^2+12t=0 \Rightarrow t\left(2t^2-9t+12\right)=0$" "\n"
  r"مميّز $2t^2-9t+12$ هو $81-96=-15<0$ ، فلا جذور حقيقية، والحلّ الوحيد $t=0$: لا يعود الجسم إلى موقعه الابتدائي أبدًا",
  truth=lambda: returns38(S38Q9), tag='الحركة: العودة إلى الموقع الابتدائي'),
# [6f2] 2025s #5: slope of the normal to b^(linear) at the point where the exponent is 0; here a FRACTIONAL base with a decreasing exponent,
# (1/5)^(4 - 2x) at x = 2: ln(1/5) = -ln 5 and the chain factor -2 multiply to a POSITIVE tangent slope 2 ln 5 (published: 7^(3 - x),
# 3^(1 - 2x); f17q10: 2^(3x - 6), whole bases only); options = tangent vs normal slope x sign (ln(1/5) taken as +ln 5), as the model
Q('f38q10', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ ميل العمودي على المماس لمنحنى الاقتران $f(x)$ عندما $x=2$ هو:", (r'\left(\frac{1}{5}\right)^{4-2x}', R(1, 5)**(4-2*x))),
  [O(r'-\frac{1}{2\ln 5}', -1/(2*log(5))), O(r'\frac{1}{2\ln 5}', 1/(2*log(5))), O(r'2\ln 5', 2*log(5)), O(r'-2\ln 5', -2*log(5))],
  r"$f'(x)=\left(\frac15\right)^{4-2x}\cdot\ln\frac15\cdot(-2)$ ، و $f'(2)=\left(\frac15\right)^{0}\cdot(-\ln5)(-2)=2\ln5$ (ميل المماس)" "\n"
  r"ميل العمودي $=-\dfrac{1}{2\ln5}$",
  truth=-1/Dx(R(1, 5)**(4-2*x)).subs(x, 2), tag='مشتقة الاقتران الأسي'),
# [7h] 2026 #11: f'' + k f' for a sum of two exponentials, one term cancels; earlier uses: f2q11 (e^(4x) + e^(-2x), f'' - 4f'), f4q11 (e^(3x) + e^(-2x),
# f'' + 2f'), f5q11 (e^(2x) + e^(-4x), f'' - 16f), f19q11 (e^(3x) + 2e^(-x), f'' - 3f'), f29q12 (the exponent unknown); here a DIFFERENCE whose
# cancelling term carries a coefficient, e^(4x) - 2e^(-x), and the combination f'' + f' (k = 1; published pairs (2, -2), (3, -3), (1, -3), (2, -1));
# the -2e^(-x) terms cancel and 20e^(4x) survives; options = sign x surviving exponential, as the model
Q('f38q11', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f''(x)+f'(x)$ هي:", (r'e^{4x}-2e^{-x}', exp(4*x)-2*exp(-x))),
  [O(r'20e^{4x}', 20*exp(4*x)), O(r'-20e^{4x}', -20*exp(4*x)), O(r'20e^{-x}', 20*exp(-x)), O(r'-20e^{-x}', -20*exp(-x))],
  r"$f'(x)=4e^{4x}+2e^{-x}$ ، $f''(x)=16e^{4x}-2e^{-x}$" "\n"
  r"$f''(x)+f'(x)=16e^{4x}-2e^{-x}+4e^{4x}+2e^{-x}=20e^{4x}$",
  truth=diff(exp(4*x)-2*exp(-x), x, 2)+diff(exp(4*x)-2*exp(-x), x), tag='المشتقات العليا وتراكيبها'),
# [7c4] 2024 #4: g = -1/f with f(4), f'(4) read from ONE piecewise-linear graph; here x = 4 lies on a piece with a FRACTIONAL slope 1/2 (two squares
# across for one up, from (2, 2) to (6, 4)), f(4) = 3 (published: f(3) = 2, f(1) = 3, f(2) = 2; f6q12: slope 3, f12q12: f(4) = -3 slope 1, f29q11:
# f(3) = 5 slope -2, all whole slopes); options = sign ((-1/f)' = +f'/f^2: the minus of -1/f kept) x f^2 vs f in the denominator
Q('f38q12', U3[2], 'medium',
  r"يُمثّل الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كان: $g(x)=\dfrac{-1}{f(x)}$ ، فإنّ $g'(4)$ هي:",
  [O(r'\frac{1}{18}', R(1, 18)), O(r'-\frac{1}{18}', -R(1, 18)), O(r'\frac{1}{6}', R(1, 6)), O(r'-\frac{1}{6}', -R(1, 6))],
  r"$g(x)=-\left(f(x)\right)^{-1} \Rightarrow g'(x)=\dfrac{f'(x)}{(f(x))^2}$" "\n"
  r"من الشكل: $f(4)=3$ ، و $f'(4)=\dfrac{4-2}{6-2}=\dfrac12$ (ميل القطعة من $(2,2)$ إلى $(6,4)$) ، إذن $g'(4)=\dfrac{1/2}{3^2}=\dfrac{1}{18}$",
  truth=lambda: (lambda fv, fs: fs(4)/fv(4)**2)(*pw(F38Q12)),
  figure=figure('f38q12', fig_one(F38Q12, (0, 8), (0, 5), (6.5, 3.3)), 3.6, 3.0), tag='المشتقة من التمثيل البياني'),
# [7a] 2023 #2 (f'(x) of (x - a) cos x, the answer written cos x + (a - x) sin x): another trig function, the COTANGENT, (x - 5) cot x, whose
# derivative -csc^2 x carries the minus as (cos x)' = -sin x does, so the answer is written cot x + (5 - x) csc^2 x (published: (x - 3) cos x,
# e^x(cos x - sin x); f3q12: (2 - x) cos x, f13q12: (2x - 5) cos x, f21q11: (4 - x) sin x); options = (cot x)' taken as +csc^2 x x (cot x)'
# confused with (tan x)' = sec^2 x
Q('f38q13', U3[2], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(x)$ هي:", (r'(x-5)\cot x', (x-5)*cot(x))),
  [O(r'\cot x+(5-x)\csc^{2}x', cot(x)+(5-x)*csc(x)**2), O(r'\cot x+(x-5)\csc^{2}x', cot(x)+(x-5)*csc(x)**2),
   O(r'\cot x+(5-x)\sec^{2}x', cot(x)+(5-x)*sec(x)**2), O(r'\cot x+(x-5)\sec^{2}x', cot(x)+(x-5)*sec(x)**2)],
  r"$f'(x)=(1)\cot x+(x-5)\left(-\csc^2x\right)=\cot x+(5-x)\csc^2x$",
  truth=Dx((x-5)*cot(x)), tag='مشتقة الضرب'),
# [bg3.3-4] BOOK gap (not in papers 1-30): the point of a VERTICAL tangent of a parametric curve, dx/dt = 0 with dy/dt != 0 (papers 1-30 ask only
# the horizontal tangent, f22q14: x = t^2 - 4t, y = t^3 - 3t; f11q13: x = t + e^(-t), y = t^2 - 6t; the vertical one only as their decoy); book S1
# p. 122 ex. 51 (x = sin 2t, y = sin 3t: the point B of a vertical tangent); template 2026 #15 (the parametric stem) with the question of f22q14:
# x = t^3 - 3t^2, y = 6t - t^2, t > 0 -> dx/dt = 3t(t - 2) = 0 at t = 2 -> (-4, 8); options = dx/dt = 0 vs dy/dt = 0 (the horizontal tangent at
# t = 3: (0, 9)) x the point written (x, y) vs (t, y) ((2, 8), (3, 9))
Q('f38q14', U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، حيث: $t>0$ ، فإنّ النقطة التي يكون عندها للمنحنى مماس رأسي هي:",
    (r't^{3}-3t^{2}', XT38), (r'6t-t^{2}', YT38)),
  [O(r'(-4,\ 8)', Tuple(-4, 8), 'tuple'), O(r'(0,\ 9)', Tuple(0, 9), 'tuple'), O(r'(2,\ 8)', Tuple(2, 8), 'tuple'), O(r'(3,\ 9)', Tuple(3, 9), 'tuple')],
  r"$\dfrac{dy}{dx}=\dfrac{6-2t}{3t^2-6t}$ ، والمماس رأسي عندما $3t^2-6t=0$ (والبسط لا يساوي صفرًا) $\Rightarrow 3t(t-2)=0 \Rightarrow t=2$ لأنّ $t>0$" "\n"
  r"$x=8-12=-4$ ، $y=12-4=8$ ، فالنقطة $(-4,\,8)$",
  truth=lambda: vtan_param38(XT38, YT38), tag='مماس رأسي لمنحنى وسيطي'),
# [8m] 2026r #11: k a^(1/(t+1)) with a fractional base in a new context, the downloads of a new educational app (in thousands) after t weeks,
# 250 (1/32)^(1/(t+1)) at t = 4 (the FIFTH root 1/2; published: bacteria, bees 1/16 with t + 2, fish 1/8; f5q15: gazelles 540 (1/27)^(1/(t+1)) at
# t = 2, f24q13: news 1296 (1/81)^(1/(t+1)) at t = 3), the unit in the stem; options = sign x magnitude (the square of (t + 1) missing: 25 ln 32),
# as the model
Q('f38q15', U3[3], 'hard',
  F(r"إذا كان الاقتران: $N(t)=«0»\ ,\ t\ge 0$ يُمثّل عدد مرّات تنزيل تطبيق تعليمي جديد (بالألف) بعد $t$ أسبوع من إطلاقه، فإنّ معدّل تغيّر عدد مرّات التنزيل بعد $4$ أسابيع (بالألف تنزيل لكل أسبوع) هو:",
    (r'250\left(\frac{1}{32}\right)^{\frac{1}{t+1}}', 250*R(1, 32)**(1/(t+1)))),
  [O(r'5\ln 32', 5*log(32)), O(r'-5\ln 32', -5*log(32)), O(r'25\ln 32', 25*log(32)), O(r'-25\ln 32', -25*log(32))],
  r"$N'(t)=250\left(\frac{1}{32}\right)^{\frac{1}{t+1}}\cdot\ln\frac{1}{32}\cdot\dfrac{-1}{(t+1)^2}=N(t)\cdot\dfrac{\ln 32}{(t+1)^2}$" "\n"
  r"$N(4)=250\left(\frac{1}{32}\right)^{\frac15}=250\cdot\frac12=125$ ، إذن $N'(4)=125\cdot\dfrac{\ln 32}{25}=5\ln 32$",
  truth=diff(250*R(1, 32)**(1/(t+1)), t).subs(t, 4), tag='معدل التغير في سياق حياتي'),
# [8i] 2025 #10 (k^(cot x), f'(5 pi/4) = 2 ln(1/27) -> k = 3): another exponent, the TANGENT of a double angle, k^(tan 2x) at pi/8, where
# tan(pi/4) = 1 keeps the factor k^1 = k as the model's cot(5 pi/4) = 1 does, and (tan 2x)' = 2 sec^2(2x) = 4 there (published: k^(cot x) at pi/4
# twice, k^(tan x) at pi/4; f16q14: k^(cos 2x) at pi/4 (factor k^0 = 1), f23q13: k^(2 cos x) at pi/3); 4k ln k = 4 ln 4 -> k ln k = 2 ln 2 -> k = 2;
# options = k, the factor k forgotten (4 ln k = 4 ln 4: 4), forgotten with the chain factor 2 lost too (2 ln k = 4 ln 4: 16), its reciprocal
IndexQ('f38q16', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ k>0$ ، وكان: $f'\left(\frac{\pi}{8}\right)=4\ln 4$ ، فإنّ قيمة الثابت $k$ هي:", (r'k^{\tan 2x}', k**tan(2*x))),
  [O('2', 2), O('4', 4), O('16', 16), O(r'\frac{1}{2}', R(1, 2))],
  r"$f'(x)=k^{\tan 2x}\ln k\cdot2\sec^2 2x$ ، و $\tan\frac{\pi}{4}=1$ ، $\sec^2\frac{\pi}{4}=2$ ، إذن $f'\left(\frac{\pi}{8}\right)=k\ln k\cdot2\cdot2=4k\ln k$" "\n"
  r"$4k\ln k=4\ln4 \Rightarrow k\ln k=\ln4=2\ln2 \Rightarrow k=2$",
  truth=lambda vals: only(vals, lambda v_: sympify(v_).is_positive and simplify(Dx(v_**tan(2*x)).subs(x, pi/8)-4*log(4)) == 0),
  tag='إيجاد ثابت بمعلومية قيمة المشتقة'),
# [bg3.4-2] BOOK gap (not in papers 1-30): the point where the tangent is PERPENDICULAR to a given line (slope = the negative reciprocal; papers 1-30 ask
# a tangent PARALLEL to a line, f8q10, f21q9, or a given slope, f5q16, f28q16); book S1 p. 133 ex. 27 (y^3 = x^2, tangent perpendicular to
# y + 3x - 5 = 0 -> (8, 4)); template 2025s #7 (the point where the derivative has a given value) with the line of 2024 #6: y^2 = 16x, perpendicular
# to x + 2y - 3 = 0 (slope -1/2) -> slope 2 -> 8/y = 2 -> (1, 4); options = the two halves of m1 m2 = -1: the reciprocal taken or not x the sign
# changed or not ((1, -4): -2; (16, 16): 1/2; (16, -16): -1/2, the parallel tangent)
Q('f38q17', U3[4], 'medium',
  F(r"النقطة الواقعة على منحنى العلاقة: $«0»=16x$ ، التي يكون عندها المماس عموديًّا على المستقيم الذي معادلته: $x+2y-3=0$ هي:", (r'y^{2}', y**2)),
  [O(r'(1,\ 4)', Tuple(1, 4), 'tuple'), O(r'(1,\ -4)', Tuple(1, -4), 'tuple'), O(r'(16,\ 16)', Tuple(16, 16), 'tuple'), O(r'(16,\ -16)', Tuple(16, -16), 'tuple')],
  r"ميل المستقيم $-\dfrac12$ ، فميل المماس العمودي عليه $2$ ؛ و $2y\dfrac{dy}{dx}=16 \Rightarrow \dfrac{dy}{dx}=\dfrac{8}{y}$" "\n"
  r"$\dfrac{8}{y}=2 \Rightarrow y=4$ ، و $16=16x \Rightarrow x=1$ ، فالنقطة $(1,\,4)$",
  truth=lambda: perp_point38(C38Q17, -R(1, 2)), tag='مماس يعامد مستقيمًا معلومًا'),
# [bg3.5-4] BOOK gap (not in papers 1-30): BOTH legs change and the positions come from the ELAPSED TIME, here the book's second form: a balloon
# rising at 3 m/s is 7 m above P when a bicycle riding at 4 m/s passes under it; after 3 s x = 12 m, y = 7 + 9 = 16 m, D = 20 m, so dD/dt =
# (12(4) + 16(3))/20 = 4.8 m/s (the start height keeps the rate from the constant sqrt(4^2 + 3^2) = 5 of two movers leaving one point, the story
# of u3e4q12's two cars, east and north); f30q18 gives both positions at the moment, f12q18/f13q18 update one dimension from the time; book S1
# p. 149 test 41 (65 ft, 1 and 17 ft/s, after 3 s), p. 139 check (two cars); template 2023 #11 (two perpendicular directions, the rate of a
# distance), applied figure as 2025 #12; options = the start height kept or dropped (5) x the rate vs the distance D itself (20; 15 without the height)
Q('f38q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي منطادًا يرتفع رأسيًّا إلى أعلى بسرعة $3\ \text{m/s}$ ، وعندما كان على ارتفاع $7\ \text{m}$ فوق سطح الأرض مرّت تحته مباشرةً عند النقطة $P$ درّاجة هوائية تسير على طريق أفقي مستقيم بسرعة $4\ \text{m/s}$. معدّل تغيّر المسافة $D$ بين المنطاد والدرّاجة بعد $3$ ثوانٍ من مرورها تحته هو:",
  [D('4.8', 'm/s'), O('5', 5, units='m/s'), O('20', 20, units='m/s'), O('15', 15, units='m/s')],
  r"بعد $3$ ثوانٍ: $x=4(3)=12\ \text{m}$ ، $y=7+3(3)=16\ \text{m}$ ، و $D=\sqrt{12^2+16^2}=20\ \text{m}$" "\n"
  r"$2D\dfrac{dD}{dt}=2x\dfrac{dx}{dt}+2y\dfrac{dy}{dt} \Rightarrow 20\dfrac{dD}{dt}=12(4)+16(3)=96 \Rightarrow \dfrac{dD}{dt}=4.8\ \text{m/s}$",
  truth=lambda: diff(sqrt((4*t)**2 + (7 + 3*t)**2), t).subs(t, 3),
  figure=figure('f38q18', fig_balloon38(), 3.3, 3.1), tag='معدلات مرتبطة: نظرية فيثاغورس'),
]
