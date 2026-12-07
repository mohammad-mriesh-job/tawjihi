"""Full-year mock paper 24, items 9-18 (unit 3); imported by mock_fy.py. The comment above each item starts with its [code] and
names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1 (s = supplementary);
E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no harder than the ministry items
of its lesson; NEW = an idea no item of papers 1-20 uses, also with a ministry template."""
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this part
S24_9 = 4 - (t - 1)**2*(t - 7)**2/16              # f24q9: s(t) on [0, 8]; maxima (1, 4) and (7, 4), minimum (4, -17/16), s = 0 at t = 3 and t = 5


def fig_st24():
    """graph of s(t) on a grid (2024s #15 style, f24q9): a smooth M-shaped curve on [0, 8] with two maxima, at t = 1 and t = 7,
    and a minimum between them at t = 4; it crosses the t-axis at t = 3 and t = 5."""
    s_num = lambdify(t, S24_9, 'numpy')

    def draw(fig, ax):
        axes_style(ax, (-0.5, 8.7), (-1.7, 5.1), xlabel='t', ylabel='s(t)', grid=True)
        ax.set_xticks(range(1, 9)); ax.set_yticks([-1, 1, 2, 3, 4]); ax.tick_params(labelsize=8)
        ts = np.linspace(0, 8, 400)
        ax.plot(ts, s_num(ts), color='#1f5fbf', lw=2)
    return draw


def tangent_origin24(f_):
    """f24q10: the x-coordinates a of the points where the tangent to y = f(x) passes through the origin, i.e. 0 - f(a) = f'(a)(0 - a)."""
    return [r_ for r_ in solve(f_ - x*diff(f_, x), x) if r_.is_positive]


def fig_trough24():
    """water trough (f24q18): a prism of length 4 m whose cross-section is an isosceles triangle (vertex down), top width 1.2 m and
    depth 0.6 m, drawn in an oblique view; the dimensions on the far end, the water depth h on the near end (drawn at a generic level)."""
    def draw(fig, ax):
        ax.set_aspect('equal'); ax.axis('off')
        W2, D = 1.2, 1.2                                  # half of the top width and the depth in drawing units (1.2 m : 0.6 m = 2 : 1)
        Lv = np.array([3.0, 1.1])                         # the length direction (oblique)
        A, B, C = np.array([-W2, D]), np.array([W2, D]), np.array([0.0, 0.0])
        A2, B2, C2 = A + Lv, B + Lv, C + Lv
        hw = 0.6*D                                        # drawn water depth
        wa, wb = np.array([-hw*W2/D, hw]), np.array([hw*W2/D, hw])
        poly = lambda *ps: ([p_[0] for p_ in ps], [p_[1] for p_ in ps])
        ax.fill(*poly(wa, wb, wb + Lv, C2, C), color='#c9dff7', lw=0, zorder=1)
        ax.fill(*poly(wa, wb, wb + Lv, wa + Lv), color='#9cc3ef', lw=0, zorder=1)
        ax.fill(*poly(wa, wb, C), color='#6fa3e0', lw=0, zorder=2)
        k_ = dict(color='#333333', lw=1.6, zorder=3)
        for p_, q_ in ((A, B), (B, C), (C, A), (A2, B2), (B2, C2), (C2, A2), (A, A2), (B, B2), (C, C2)):
            ax.plot([p_[0], q_[0]], [p_[1], q_[1]], **k_)
        ax.plot(*poly(wa, wb, wb + Lv, wa + Lv, wa), color='#1f5fbf', lw=1.0, zorder=3)
        arr = dict(arrowstyle='<->', color='#333333', lw=1)
        ax.annotate('', tuple(A2 + [0, 0.3]), tuple(B2 + [0, 0.3]), arrowprops=arr)
        ax.text(A2[0] + W2, A2[1] + 0.42, r'$1.2\ \mathrm{m}$', fontsize=10, ha='center')
        ax.plot([C2[0], B2[0] + 0.45], [C2[1], C2[1]], color='#888888', lw=0.8, ls=':')
        ax.annotate('', (B2[0] + 0.35, C2[1]), (B2[0] + 0.35, B2[1]), arrowprops=arr)
        ax.text(B2[0] + 0.5, C2[1] + D/2 - 0.1, r'$0.6\ \mathrm{m}$', fontsize=10)
        ax.annotate('', (0.2, -0.45), (0.2 + Lv[0], -0.45 + Lv[1]), arrowprops=arr)
        ax.text(1.95, -0.3, r'$4\ \mathrm{m}$', fontsize=10)
        ax.plot([C[0], A[0] - 0.4], [0, 0], color='#888888', lw=0.8, ls=':')
        ax.plot([wa[0], A[0] - 0.4], [hw, hw], color='#888888', lw=0.8, ls=':')
        ax.annotate('', (A[0] - 0.3, 0), (A[0] - 0.3, hw), arrowprops=dict(arrowstyle='<->', color='#d04a1a', lw=1))
        ax.text(A[0] - 0.45, hw/2 - 0.1, r'$h$', fontsize=12, color='#d04a1a', ha='right')
        ax.set_xlim(A[0] - 0.95, B2[0] + 1.45); ax.set_ylim(-0.6, B2[1] + 0.7)
    return draw


A24_2 = [
# ---------------- unit 3
# [6j2] 2024s #15: graph of s(t) on a grid, smooth -> instants of rest (published: the turning points 2 and 6 on [0, 8]; f15q10: a cosine wave with a
# maximum at 1 and a minimum at 5 on [0, 7]); here an M-shaped curve with THREE turning points, the maxima at t = 1 and t = 7 and the minimum at
# t = 4 between them, crossing the t-axis at 3 and 5; options = list of readings (where s = 0, i.e. at the origin, not at rest; the two tops alone;
# the ends of the interval)
Q('f24q9', U3[1], 'easy',
  r"يُبيّن الشكل الآتي منحنى الاقتران $s(t)$ الذي يُمثّل موقع جُسيم يتحرّك في مسار مستقيم في الفترة $[0,\,8]$ ، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني. ما قيم $t$ التي يكون عندها الجُسيم في حالة سكون لحظي؟",
  [O(r'1,\ 4,\ 7', S_(1, 4, 7), 'set'), O(r'3,\ 5', S_(3, 5), 'set'), O(r'1,\ 7', S_(1, 7), 'set'), O(r'0,\ 8', S_(0, 8), 'set')],
  r"السكون اللحظي يعني $v=s'(t)=0$ ، أي أنّ المماس لمنحنى $s(t)$ أفقي" "\n"
  r"المماس أفقي عند القمّتين $(1,\,4)$ و $(7,\,4)$ وعند القاع بينهما عند $t=4$ ، إذن: $t=1,\ 4,\ 7$",
  truth=lambda: solveset(diff(S24_9, t), t, Interval(0, 8)),
  figure=figure('f24q9', fig_st24(), 3.8, 3.2), tag='الحركة: اتجاه الحركة والسكون'),
# [n24-10] NEW (not in papers 1-20): the tangent to y = ln(3x) that passes through the origin, the x of the point of tangency (0 - f(a) = f'(a)(0 - a) gives
# ln(3a) = 1); source: 2008 book u3-l1 (tangent and normal; the unit bank asks the tangent to e^x through the origin, the idea only); template 2026 #17
# (a tangent line and a point on it, «إذا مرّ المماس …»); options = (ln 3x)' = 1/x vs 3/x (the chain factor 3 kept without cancelling: ln(3a) = 3)
# x 3a = e^c solved as a = e^c/3 vs a = 3e^c
Q('f24q10', U3[1], 'medium',
  F(r"إذا مرّ المماس لمنحنى الاقتران: $f(x)=«0»$ عند النقطة $\big(a,\,f(a)\big)$ بنقطة الأصل، فإنّ قيمة $a$ هي:", (r'\ln(3x)', log(3*x))),
  [O(r'\frac{e}{3}', E/3), O(r'3e', 3*E), O(r'\frac{e^{3}}{3}', E**3/3), O(r'3e^{3}', 3*E**3)],
  r"$f'(x)=\dfrac{3}{3x}=\dfrac1x$ ، فمعادلة المماس عند $\big(a,\,\ln(3a)\big)$: $y-\ln(3a)=\dfrac1a(x-a)$" "\n"
  r"يمرّ بالنقطة $(0,\,0)$: $-\ln(3a)=-1 \Rightarrow \ln(3a)=1 \Rightarrow 3a=e \Rightarrow a=\dfrac{e}{3}$",
  truth=lambda: tangent_origin24(log(3*x))[0], tag='مماس يمرّ بنقطة الأصل'),
# [7b1] 2023 #5: f'''(x) when f'(x) is a rational expression to split first; new form: a SQUARED binomial over x, (x - 2)^2/x, expanded before splitting
# (x - 4 + 4/x; published: 3(x^3 - 2)/x^3, (x^2 - 4)/x^2; f10q12: (x^3 + 6)/x^2; f17q12: (x^2 + 6)/(2x)); options = sign x one derivative too many
# (f^(4) = -24/x^4), as the model
Q('f24q11', U3[2], 'medium',
  F(r"إذا كان: $f'(x)=«0»$ ، $x\ne0$ ، فإنّ $f'''(x)$ هي:", (r'\frac{(x-2)^{2}}{x}', (x-2)**2/x)),
  [O(r'\frac{8}{x^{3}}', 8/x**3), O(r'-\frac{8}{x^{3}}', -8/x**3), O(r'-\frac{24}{x^{4}}', -24/x**4), O(r'\frac{24}{x^{4}}', 24/x**4)],
  r"$f'(x)=\dfrac{x^2-4x+4}{x}=x-4+4x^{-1}$ ، $f''(x)=1-4x^{-2}$" "\n" r"$f'''(x)=8x^{-3}=\dfrac{8}{x^{3}}$",
  truth=diff((x-2)**2/x, x, 2), tag='المشتقات العليا'),
# [n24-12] NEW (not in papers 1-10; another form in f20q12): a derivative of a high order from the period of the pattern, f^(2026) of cos x - e^(-x) (the derivatives of cos x repeat
# every 4, those of e^(-x) alternate their sign); source: 2008 book u3-l2 (higher derivatives; a semester-1 mock asked sin x + cos x, order 2027);
# template 2026 #11 (higher derivatives of a sum of an exponential and another term, one expression asked); options = 2026 = 4(506) + 2 gives -cos x vs read as
# a full cycle (cos x) x the sign of e^(-x) after an even number of derivatives kept (-e^(-x)) or flipped
Q('f24q12', U3[2], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f^{(2026)}(x)$ هي:", (r'\cos x-e^{-x}', cos(x)-exp(-x))),
  [O(r'-\cos x-e^{-x}', -cos(x)-exp(-x)), O(r'\cos x-e^{-x}', cos(x)-exp(-x)), O(r'-\cos x+e^{-x}', -cos(x)+exp(-x)), O(r'\cos x+e^{-x}', cos(x)+exp(-x))],
  r"مشتقات $\cos x$ تتكرّر كل $4$: $-\sin x,\ -\cos x,\ \sin x,\ \cos x$ ، و $2026=4(506)+2$ ، فالمشتقة رقم $2026$ هي الثانية: $-\cos x$" "\n"
  r"كل اشتقاق لـ $e^{-x}$ يضربه في $-1$ ، والعدد $2026$ زوجي، فتبقى $-e^{-x}$ كما هي: $f^{(2026)}(x)=-\cos x-e^{-x}$",
  truth=diff(cos(x)-exp(-x), x, 2026), tag='المشتقات العليا: النمط الدوري'),
# [8m] 2026r #11: k a^(1/(t+1)) with a fractional base in a new context, the people of a town who have heard a piece of news, 1296 (1/81)^(1/(t+1)) after t hours,
# at t = 3 (the FOURTH root 1/3; published: bacteria, bees 1/16 with t + 2, fish 1/8; f5q15: gazelles 540 (1/27)^(1/(t+1)) at t = 2), the unit in the stem;
# options = sign x magnitude (the square of (t + 1) missing: 108 ln 81), as the model
Q('f24q13', U3[3], 'hard',
  F(r"إذا كان الاقتران: $N(t)=«0»\ ,\ t\ge 0$ يُمثّل عدد سكّان بلدة الذين سمعوا بخبرٍ ما بعد $t$ ساعة من إذاعته، فإنّ معدّل تغيّر عدد الذين سمعوا بالخبر بعد $3$ ساعات (بالشخص لكل ساعة) هو:",
    (r'1296\left(\frac{1}{81}\right)^{\frac{1}{t+1}}', 1296*R(1, 81)**(1/(t+1)))),
  [O(r'27\ln 81', 27*log(81)), O(r'-27\ln 81', -27*log(81)), O(r'108\ln 81', 108*log(81)), O(r'-108\ln 81', -108*log(81))],
  r"$N'(t)=1296\left(\frac{1}{81}\right)^{\frac{1}{t+1}}\cdot\ln\frac{1}{81}\cdot\dfrac{-1}{(t+1)^2}=N(t)\cdot\dfrac{\ln 81}{(t+1)^2}$" "\n"
  r"$N(3)=1296\left(\frac{1}{81}\right)^{\frac14}=1296\cdot\frac13=432$ ، إذن $N'(3)=432\cdot\dfrac{\ln 81}{16}=27\ln 81$",
  truth=diff(1296*R(1, 81)**(1/(t+1)), t).subs(t, 3), tag='معدل التغير في سياق حياتي'),
# [8f2] 2024s #11 (log_4 of a quadratic at a point, 7/(10 ln 4)): log_5(12 + x - x^2) at x = 3, a DOWNWARD quadratic with u(3) = 6 and u'(3) = -5, so a
# negative answer and a domain -3 < x < 4 (published: log_3(x^2 + 4x), log_5(x^2 + 1), log_2(x^2 + 4); f10q13: log_7(x^2 - 3x); f19q14: log_6(x^2 - 5),
# all increasing at the point); options = not divided by u(3) / ln 5 missing / ln 5 in the numerator, as the model
Q('f24q14', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»\ ,\ -3<x<4$ ، فإنّ $f'(3)$ هي:", (r'\log_{5}(12+x-x^{2})', log(12+x-x**2, 5))),
  [O(r'-\frac{5}{6\ln 5}', -5/(6*log(5))), O(r'-\frac{5}{\ln 5}', -5/log(5)), O(r'-\frac{5}{6}', -R(5, 6)), O(r'-\frac{5\ln 5}{6}', -5*log(5)/6)],
  r"$f'(x)=\dfrac{1-2x}{(12+x-x^2)\ln 5}$" "\n" r"$f'(3)=\dfrac{1-6}{(12+3-9)\ln5}=\dfrac{-5}{6\ln5}$",
  truth=diff(log(12+x-x**2, 5), x).subs(x, 3), tag='مشتقة اللوغاريتم لأساس غير e'),
# [l3c] E (expected; WB u3-l3 #18), template 2026 #17: ellipse x = a cos t, y = b sin t with numbers, the tangent at t = pi/4; here x = 6 cos t, y = 2 sin t
# and the X-intercept is asked (published: x = 3 cos t, y = 4 sin t and x = 2 sin t, y = 5 cos t, both the y-intercept); options = values from the tangent
# line (the y-intercept 2 sqrt2, the x of the point 3 sqrt2, 0 = the slope's sign lost)
Q('f24q15', U3[3], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى المعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، $0\le t\le2\pi$ عندما $t=\frac{\pi}{4}$ ، فإنّ المقطع $x$ للمستقيم $l$ هو:",
    (r'6\cos t', 6*cos(t)), (r'2\sin t', 2*sin(t))),
  [O(r'6\sqrt{2}', 6*sqrt(2)), O(r'2\sqrt{2}', 2*sqrt(2)), O(r'3\sqrt{2}', 3*sqrt(2)), O('0', 0)],
  r"عند $t=\frac{\pi}{4}$: النقطة $\left(3\sqrt2,\ \sqrt2\right)$ ، والميل $\dfrac{dy}{dx}=\dfrac{2\cos t}{-6\sin t}=-\dfrac13$" "\n"
  r"$l$: $y-\sqrt2=-\dfrac13\left(x-3\sqrt2\right)$ ، وعند $y=0$: $x-3\sqrt2=3\sqrt2 \Rightarrow x=6\sqrt2$",
  truth=lambda: (lambda xt, yt: (xt - yt*diff(xt, t)/diff(yt, t)).subs(t, pi/4))(6*cos(t), 2*sin(t)), tag='مماس منحنى وسيطي'),
# [l4b] E (expected; WB u3-l4 #2: xy = sin(x + y)), template 2026 #16: the tangent family, xy^2 = tan(x + y) at (0, pi), where sec^2(pi) = 1 and the y^2 of
# the product rule survives (published: xy = sin(x + 2y) at (pi, 0); f8q17: xy = sin(y - x) at (0, pi); f12q17: xy = cos(x + y) at (0, pi/2));
# options = list (the 1 moved without its sign, (tan)' taken as -sec^2, the y^2 term of the product rule dropped)
Q('f24q16', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(0,\,\pi)$ هي:", (r'xy^{2}', x*y**2), (r'\tan(x+y)', tan(x+y))),
  [O(r'\pi^{2}-1', pi**2-1), O(r'\pi^{2}+1', pi**2+1), O(r'-\pi^{2}-1', -pi**2-1), O('-1', -1)],
  r"$y^2+2xy\dfrac{dy}{dx}=\sec^2(x+y)\left(1+\dfrac{dy}{dx}\right)$" "\n"
  r"عند $(0,\,\pi)$: $\sec^2\pi=1$ ، إذن $\pi^2+0=1+\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=\pi^2-1$",
  truth=imp(x*y**2-tan(x+y), (0, pi)), tag='الاشتقاق الضمني عند نقطة'),
# [9a1] 2026 #16 (4^x ln y = x/y - 1 at y = 1): a^x ln y = a ROOT on the right, 2^x ln y = sqrt x - y; y = 1 gives sqrt x = 1, x = 1 at once (published right
# sides: x/y - 1, xy - 1, x - y^2, x/y - y + 1; papers 4, 6, 14, 19: y - x, x/y - 2, y/x - 1, the sum form xy + 1); options = unit fractions as the model
# (the -y' of the right side dropped: 1/4; (sqrt x)' = 1/sqrt x without the 2: 1/3; y' moved without its sign: 1/2)
Q('f24q17', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عندما $y=1$ هو:", (r'2^{x}\ln y', 2**x*log(y)), (r'\sqrt{x}-y', sqrt(x)-y)),
  [O(r'\frac{1}{6}', R(1, 6)), O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{3}', R(1, 3)), O(r'\frac{1}{2}', R(1, 2))],
  r"عندما $y=1$: $2^x\cdot0=\sqrt x-1 \Rightarrow x=1$" "\n"
  r"$2^x\ln2\ln y+\dfrac{2^x}{y}\dfrac{dy}{dx}=\dfrac{1}{2\sqrt x}-\dfrac{dy}{dx}$ ، عند $(1,\,1)$: $2\dfrac{dy}{dx}=\dfrac12-\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=\dfrac16$",
  truth=lambda: imp(2**x*log(y)-sqrt(x)+y, (solve(sqrt(x)-1, x)[0], 1)), tag='الاشتقاق الضمني عند نقطة'),
# [n24-18] NEW (not in papers 1-20): a water trough (a prism) whose cross-section is an isosceles triangle: the width of the water is tied to its depth by
# similar triangles (w = 2h, V = 4h^2); source: 2008 book u3-l5 (related rates in vessels whose cross-section changes with the depth; the ministry asked a
# cone with r = 2h in 2023 written Q3c); template 2026 #18 (a vessel filled in L/min, figure, answer in m/min); options = L/min converted to m^3/min or not
# x the 1/2 of the triangle's area kept or lost, as the model's conversion x area grid
Q('f24q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي حوضًا لسقاية المواشي طوله $4\ \text{m}$ ، ومقطعه العرضي مثلث متطابق الضلعين، طول ضلعه العلوي $1.2\ \text{m}$ وارتفاعه $0.6\ \text{m}$. إذا صُبّ الماء في الحوض بمعدّل $160\ \text{L/min}$ ، فإنّ معدّل تغيّر ارتفاع الماء في الحوض عندما يكون ارتفاعه $0.4\ \text{m}$ هو:",
  [O(r'\frac{1}{20}', R(1, 20), units='m/min'), O('50', 50, units='m/min'), O(r'\frac{1}{40}', R(1, 40), units='m/min'), O('25', 25, units='m/min')],
  r"من تشابه المثلثين: عرض سطح الماء $w=\dfrac{1.2}{0.6}h=2h$ ، فحجم الماء $V=\frac12(2h)(h)(4)=4h^2$" "\n"
  r"$\dfrac{dV}{dt}=160\ \text{L/min}=0.16\ \text{m}^3\text{/min}$ ، $0.16=8h\dfrac{dh}{dt}=8(0.4)\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=\dfrac{1}{20}\ \text{m/min}$",
  truth=lambda: (R(160, 1000)/diff(R(1, 2)*(R(6, 5)/R(3, 5))*s*s*4, s)).subs(s, R(2, 5)),
  figure=figure('f24q18', fig_trough24(), 4.2, 2.3), tag='معدلات مرتبطة: حوض مقطعه مثلث'),
]
