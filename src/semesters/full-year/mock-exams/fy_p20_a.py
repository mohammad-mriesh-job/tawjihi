"""Full-year mock paper 20, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import cmath
import math
import numpy as np
from sympy import S, Interval, cancel, solveset, symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F20Q1 = x**4 + p*x**3 + 3*x**2 - 12*x + 1        # f20q1: f(x), the unknown p in the x^3 term
SA20, SB20, SC20 = symbols('A B C')              # f20q3: the constants of the decomposition
F20Q15 = [(0, 1), (4, 7), (6, 3)]                # f20q15: graph of f; slope 3/2 on [0, 4] (through x = 2), -2 on [4, 6]
G20Q15 = [(0, 0), (4, 4), (6, 0)]                # f20q15: graph of g; g(5) = 2 on the falling piece of slope -2
Z20_19 = 2 + 5*I                                 # f20q19: the number shown in the figure
V20_25 = 2j                                      # f20q25: vertex of the wedge (the disc is centred at O, its circle dashed)
R20_25 = both(disk(0j, 3, strict=True), sector(V20_25, -2*math.pi/3, -math.pi/6))
PR20_25 = [('arc', 0j, 3, True, (0.0, 2*math.pi)), ('seg', V20_25, V20_25 + 5.6*cmath.exp(-2j*math.pi/3), False),
           ('seg', V20_25, V20_25 + 5.6*cmath.exp(-1j*math.pi/6), False), ('open', V20_25)]


def no_flat20(f_):
    """f20q9: True when f'(x) = 0 has no solution in [0, 2 pi], i.e. the curve has no horizontal tangent (f' is periodic)."""
    return solveset(diff(f_, x), x, Interval(0, 2*pi)) is S.EmptySet


def fig_wheel20():
    """Ferris wheel (f20q7; WB u2-l3 #13-14): centre O, boarding point S on the ground, rider A after turning through theta,
    height h above the ground; the rider is drawn at a generic angle (75 deg), not at the answer."""
    def draw(fig, ax):
        from matplotlib.patches import Arc
        ax.set_aspect('equal'); ax.axis('off')
        r_, th_ = 2.0, math.radians(75)
        ts_ = np.linspace(0, 2*np.pi, 240)
        ax.plot(r_*np.cos(ts_), r_ + r_*np.sin(ts_), color='#333333', lw=1.6)
        px_, py_ = r_*math.sin(th_), r_ - r_*math.cos(th_)
        ax.plot([0, 0], [r_, 0], color='#333333', lw=1.2)
        ax.plot([0, px_], [r_, py_], color='#333333', lw=1.2)
        ax.plot([-2.7, 3.3], [0, 0], color='#555555', lw=1, ls='--')
        for pt_ in ((0, r_), (0, 0), (px_, py_)):
            ax.plot(*pt_, 'o', color='#1f5fbf', ms=4, zorder=5)
        ax.add_patch(Arc((0, r_), 1.0, 1.0, theta1=270, theta2=345, color='#d04a1a', lw=1.2))
        ax.text(0.16, r_ - 0.85, r'$\theta$', fontsize=11, color='#d04a1a')
        ax.annotate('', (px_ + 0.55, 0), (px_ + 0.55, py_), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.plot([px_, px_ + 0.65], [py_, py_], color='#555555', lw=0.8, ls=':')
        ax.text(px_ + 0.68, py_/2 - 0.08, r'$h$', fontsize=12, color='#1f5fbf')
        ax.text(-0.34, r_ + 0.08, r'$O$', fontsize=11)
        ax.text(-0.08, -0.38, r'$S$', fontsize=11)
        ax.text(px_ - 0.42, py_ + 0.12, r'$A$', fontsize=11)
        ax.set_xlim(-2.8, 3.5); ax.set_ylim(-0.55, 2*r_ + 0.2)
    return draw


def fig_sin_tan20():
    """y = 2 sin x and y = tan x on a window just wider than [0, 2 pi] (f20q8; WB u2-l3 #15 style): the curves meet at 0, pi/3,
    pi, 5 pi/3 and again at 2 pi, the end of the interval, which [0, 2 pi) leaves out."""
    def draw(fig, ax):
        axes_style(ax, (-0.7, 7.3), (-2.7, 2.7), grid=True)
        xs_ = np.linspace(-0.7, 7.1, 700)
        ax.plot(xs_, 2*np.sin(xs_), color='#1f5fbf', lw=2)
        for lo_, hi_ in ((-0.7, np.pi/2), (np.pi/2, 3*np.pi/2), (3*np.pi/2, 7.1)):
            ts_ = np.linspace(lo_ + 1e-3, hi_ - 1e-3, 600)
            ys_ = np.tan(ts_)
            m_ = np.abs(ys_) <= 2.55
            ax.plot(ts_[m_], ys_[m_], color='#d04a1a', lw=2)
        for a_ in (np.pi/2, 3*np.pi/2):
            ax.plot([a_, a_], [-2.7, 2.7], color='#999999', lw=0.8, ls='--')
        ax.set_yticks([-2, -1, 1, 2]); ax.tick_params(labelsize=9)
        ax.set_xticks([j_*np.pi/2 for j_ in (1, 2, 3, 4)])
        ax.set_xticklabels([r'$\frac{\pi}{2}$', r'$\pi$', r'$\frac{3\pi}{2}$', r'$2\pi$'], fontsize=15)
        ax.text(2.05, 2.15, r'$y=2\sin x$', color='#1f5fbf', fontsize=11)
        ax.text(2.35, -2.45, r'$y=\tan x$', color='#d04a1a', fontsize=11)
    return draw


def fig_silo20():
    """cylindrical grain silo (2026 #18 style, f20q18): the height on the right, the base diameter below, wheat up to a level h."""
    def draw(fig, ax):
        from matplotlib.patches import Ellipse
        ax.set_aspect('equal'); ax.axis('off')
        W, H, e_ = 3.0, 6.0, 0.7
        wl = 0.45*H
        ax.plot([-W/2, -W/2], [0, H], color='#333333', lw=1.6); ax.plot([W/2, W/2], [0, H], color='#333333', lw=1.6)
        ax.add_patch(Ellipse((0, H), W, e_, fill=False, color='#333333', lw=1.4))
        ax.fill_between([-W/2, W/2], [0, 0], [wl, wl], color='#ecd58a', alpha=0.9, lw=0)
        ax.add_patch(Ellipse((0, wl), W, e_, color='#d9bd62'))
        ax.add_patch(Ellipse((0, 0), W, e_, color='#ecd58a', ec='#333333', lw=1.4))
        ax.annotate('', (W/2 + 0.45, 0), (W/2 + 0.45, H), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(W/2 + 0.6, H/2 - 0.12, r'$12\ \mathrm{m}$', fontsize=10)
        ax.annotate('', (-W/2, -0.8), (W/2, -0.8), arrowprops=dict(arrowstyle='<->', color='#333333', lw=1))
        ax.text(0, -1.4, r'$6\ \mathrm{m}$', fontsize=10, ha='center')
        ax.annotate('', (-W/2 - 0.45, 0), (-W/2 - 0.45, wl), arrowprops=dict(arrowstyle='<->', color='#1f5fbf', lw=1))
        ax.text(-W/2 - 0.6, wl/2 - 0.12, r'$h$', fontsize=12, color='#1f5fbf', ha='right')
        ax.set_xlim(-W/2 - 1.3, W/2 + 1.9); ax.set_ylim(-1.65, H + 0.6)
    return draw


def fig_vec20(p_, nm, off, lim):
    """one complex number drawn as a vector from the origin on a numbered grid (2024s #19 style, f20q19)."""
    def draw(fig, ax):
        complex_axes(ax, lim)
        ax.annotate('', (p_.real, p_.imag), (0, 0),
                    arrowprops=dict(arrowstyle='-|>', color=LINE, lw=1.8, shrinkA=0, shrinkB=0, mutation_scale=12))
        ax.text(p_.real + off[0], p_.imag + off[1], f'${nm}$', fontsize=13, color=LINE)
    return draw


A20 = [
# ---------------- unit 1
# [c3] 2026 #3: quartic with the unknown p in the x^3 term (the model and the published uses have px or px^2), equal remainders on (x + 2) and (x - 2)
# (published divisors: (x - 1, x + 3), (x - 2, x + 3), (x - 2, x + 1), (x - 1, x + 2), (x - 3, x + 2)); options = sign x magnitude, as the model
# (16p = 48 right; 8p = 48 when only one of the two p terms is collected: 6)
Q('f20q1', U1[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، وكان باقي قسمة $f(x)$ على $(x+2)$ مساويًا لباقي قسمته على $(x-2)$ ، فإنّ قيمة الثابت $p$ هي:", (r'x^{4}+px^{3}+3x^{2}-12x+1', F20Q1)),
  [O('3', 3), O('-3', -3), O('6', 6), O('-6', -6)],
  r"$f(-2)=16-8p+12+24+1=53-8p$ ، $f(2)=16+8p+12-24+1=5+8p$" "\n"
  r"$53-8p=5+8p \Rightarrow 48=16p \Rightarrow p=3$",
  truth=lambda: solve(rem(F20Q1, -2)-rem(F20Q1, 2), p)[0], tag='نظرية الباقي وإيجاد ثابت'),
# [e5] E (expected: the other dimension of a rectangle by division), template 2026 #12 (context, units in the stem and the options): A(x) = 2x^3 - 7x + 2
# for a rectangular billboard with one side (x + 2) m, the x^2 term missing (the zero placeholder; published u1e6q7: 2x^3 + 3x^2 - 8x + 3 with x + 3);
# options = sign grid, each a real slip: the zero taken +2 (division by x - 2, remainder 4 ignored), the factor taken as (x - 2) when comparing
# coefficients (b = 4, c = -1), the constant term 2 divided by the zero -2 instead of by 2 (c = -1)
Q('f20q2', U1[1], 'medium',
  F(r"يُمثِّل الاقتران: $A(x)=«0»$ مساحة لوحة إعلانية مستطيلة الشكل بالمتر المربع. إذا كان أحد بُعدَي اللوحة $(x+2)\ \text{m}$ ، فإنّ البُعد الآخر هو:", (r'2x^{3}-7x+2', 2*x**3-7*x+2)),
  [O('(2x^{2}-4x+1)', 2*x**2-4*x+1, units='m'), O('(2x^{2}+4x+1)', 2*x**2+4*x+1, units='m'),
   O('(2x^{2}+4x-1)', 2*x**2+4*x-1, units='m'), O('(2x^{2}-4x-1)', 2*x**2-4*x-1, units='m')],
  r"البُعد الآخر $=A(x)\div(x+2)$ ؛ بالقسمة التركيبية على الصفر $-2$ مع وضع $0$ مكان الحدّ $x^2$ المفقود: $2,\ 0,\ -7,\ 2$" "\n"
  r"السطر الأخير: $2,\ -4,\ 1$ والباقي $0$ ، فالبُعد الآخر $(2x^2-4x+1)\ \text{m}$",
  truth=cancel((2*x**3-7*x+2)/(x+2)), tag='تطبيق حياتي على نظرية العوامل'),
# [p11] E (expected; WB u1-l2 #12), template 2026 #2: given the form A/(x + 1) + (Bx + C)/(x^2 + 1) -> C (published u1e4q10: B with (x - 2)(x^2 + 3));
# options = the sign slip when moving A (C = 1 + A) x A not divided by 2 (A = 4 instead of 2)
Q('f20q3', U1[2], 'medium',
  F(r"إذا كان: $«0»=\dfrac{A}{x+1}+\dfrac{Bx+C}{x^{2}+1}$ ، فإنّ قيمة الثابت $C$ هي:", (r'\frac{3x^{2}+1}{(x+1)(x^{2}+1)}', (3*x**2+1)/((x+1)*(x**2+1)))),
  [O('-1', -1), O('3', 3), O('-3', -3), O('5', 5)],
  r"$3x^2+1=A(x^2+1)+(Bx+C)(x+1)$ ، وعند $x=-1$: $4=2A \Rightarrow A=2$" "\n"
  r"الحدّ الثابت: $1=A+C \Rightarrow C=1-2=-1$",
  truth=lambda: solve(Poly(3*x**2+1-SA20*(x**2+1)-(SB20*x+SC20)*(x+1), x).all_coeffs(), [SA20, SB20, SC20])[SC20],
  tag='إيجاد ثوابت في التجزئة'),
# ---------------- unit 2
# [i2] 2026 #6 (cos x + sin x tan x = sec x): which is equivalent (use 1 of the second set: the answer csc x), (csc^2 x - cot^2 x)/(cos x tan x): Pythagorean
# identity (csc^2 x - cot^2 x = 1), quotient identity (cos x tan x = sin x), one reciprocal function (published starts: cos x/(1 - sin^2 x), sec^2 x/tan x - tan x,
# (csc x - sin x)/cos^2 x, sin x + cos x cot x, tan x + cot x, (1 + tan^2 x)/tan^2 x; paper 14: (1 + cot^2 x) sin x cos x); options = the reciprocal named
# wrongly (sec x), the reciprocal not taken (sin x), the identity with its sign reversed (csc^2 x - cot^2 x = -1 gives -csc x)
Q('f20q4', U2[1], 'easy',
  F(r"أيُّ الآتية مكافئ للمقدار: $«0»$ ؟", (r'\frac{\csc^{2}x-\cot^{2}x}{\cos x\tan x}', (csc(x)**2-cot(x)**2)/(cos(x)*tan(x)))),
  [O(r'\csc x', csc(x)), O(r'\sec x', sec(x)), O(r'\sin x', sin(x)), O(r'-\csc x', -csc(x))],
  r"$\csc^2x-\cot^2x=1$ (من $1+\cot^2x=\csc^2x$) ، و $\cos x\tan x=\cos x\cdot\dfrac{\sin x}{\cos x}=\sin x$" "\n"
  r"إذن المقدار يساوي $\dfrac{1}{\sin x}=\csc x$",
  truth=(csc(x)**2-cot(x)**2)/(cos(x)*tan(x)), tag='المتطابقات الأساسية'),
# [i7] E (expected; WB u2-l1 #11-12), template 2026 #5: exact value of sin(13 pi/12) = sin(5 pi/6 + pi/4) by the sum formula, an angle in the 3rd quadrant
# in radians (published: cos 165 deg, sin 345 deg, tan(11 pi/12), tan(7 pi/12), cos 285 deg; the book: sin 105 deg, tan(19 pi/12));
# options = sign of cos(5 pi/6) x sign of sin(5 pi/6) (the standard surd set)
Q('f20q5', U2[1], 'easy',
  F(r"القيمة الدقيقة لـ $«0»$ هي:", (r'\sin\frac{13\pi}{12}', sin(13*pi/12))),
  [O(r'\frac{\sqrt{2}-\sqrt{6}}{4}', (sqrt(2)-sqrt(6))/4), O(r'\frac{\sqrt{6}+\sqrt{2}}{4}', (sqrt(6)+sqrt(2))/4),
   O(r'-\frac{\sqrt{6}+\sqrt{2}}{4}', -(sqrt(6)+sqrt(2))/4), O(r'\frac{\sqrt{6}-\sqrt{2}}{4}', (sqrt(6)-sqrt(2))/4)],
  r"$\sin\dfrac{13\pi}{12}=\sin\left(\dfrac{5\pi}{6}+\dfrac{\pi}{4}\right)=\sin\dfrac{5\pi}{6}\cos\dfrac{\pi}{4}+\cos\dfrac{5\pi}{6}\sin\dfrac{\pi}{4}$" "\n"
  r"$\dfrac12\cdot\dfrac{\sqrt2}{2}+\left(-\dfrac{\sqrt3}{2}\right)\cdot\dfrac{\sqrt2}{2}=\dfrac{\sqrt2-\sqrt6}{4}$",
  truth=sin(13*pi/12), tag='قيم دقيقة بمتطابقات المجموع والفرق'),
# [d3] E (expected), template 2026 #4: use 1 of the second set, cos 2theta from tan theta = -2/3 in the 2nd quadrant, a surd hypotenuse sqrt13 (published:
# sin theta = 5/13, tan theta = -1/4, sin theta = -8/17, cos theta = -2/3; paper 12: sin theta = -1/3); options = sign (sin^2 - cos^2 written) x
# cos 2theta vs sin 2theta, as the published uses
Q('f20q6', U2[2], 'medium',
  r"إذا كان: $\tan\theta=-\frac{2}{3}$ ، $\frac{\pi}{2}<\theta<\pi$ ، فإنّ قيمة $\cos2\theta$ هي:",
  [O(r'\frac{5}{13}', R(5, 13)), O(r'-\frac{5}{13}', -R(5, 13)), O(r'-\frac{12}{13}', -R(12, 13)), O(r'\frac{12}{13}', R(12, 13))],
  r"الوتر $\sqrt{2^2+3^2}=\sqrt{13}$ ، وفي الربع الثاني: $\sin\theta=\dfrac{2}{\sqrt{13}}$ ، $\cos\theta=-\dfrac{3}{\sqrt{13}}$" "\n"
  r"$\cos2\theta=\cos^2\theta-\sin^2\theta=\dfrac{9}{13}-\dfrac{4}{13}=\dfrac{5}{13}$",
  truth=cos(2*(pi-atan(R(2, 3)))), tag='ضعف الزاوية بمعلومية نسبة'),
# [e15] E (expected; WB u2-l3 #13-14), template 2026 #18 (figure, units in the options): Ferris wheel h = 18 - 18 cos theta, one turn in 30 min, first time
# at 9 m, below the centre so cos theta = +1/2 (published u2e7q11: 40 - 40 cos theta, 24 min, 60 m above the centre); options = cos theta = 1/2 vs -1/2 x
# first vs second angle (5 pi/3 -> 25 min, 2 pi/3 -> 10 min, 4 pi/3 -> 20 min)
Q('f20q7', U2[3], 'medium',
  r"يُبيّن الشكل الآتي دولابًا دوّارًا في مدينة ألعاب، يدور بسرعة ثابتة ويُكمل دورة واحدة في $30$ دقيقة. إذا أمكن التعبير عن ارتفاع الراكب $A$ عن الأرض بالأمتار بالعلاقة: $h=18-18\cos\theta$ ، حيث $\theta$ زاوية الدوران بالراديان، فإنّ الزمن اللازم ليصل الراكب إلى ارتفاع $9\ \text{m}$ أوّل مرة هو:",
  [O('5', 5, units='min'), O('25', 25, units='min'), O('10', 10, units='min'), O('20', 20, units='min')],
  r"$18-18\cos\theta=9 \Rightarrow \cos\theta=\frac12$ ، وأصغر زاوية موجبة $\theta=\frac{\pi}{3}$" "\n"
  r"الزمن: $\dfrac{\pi/3}{2\pi}\times30=\dfrac16\times30=5\ \text{min}$",
  truth=lambda: min(sols(18-18*cos(x)-9, 0, 2*pi))/(2*pi)*30, figure=figure('f20q7', fig_wheel20(), 3.2, 3.0),
  tag='تطبيق حياتي على المعادلات المثلثية'),
# [e16] E (expected; WB u2-l3 #15), template 2026 #14 (figure): the curves y = 2 sin x and y = tan x (published: cos x and tan x; sin x and the line y = -1/2),
# the window ends just after 2 pi so the meeting point at x = 2 pi, outside [0, 2 pi), is visible; options = small integers (5 = x = 2 pi counted;
# 3 = x = 0 left out as well; 2 = only the two points off the x-axis)
Q('f20q8', U2[3], 'easy',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $y=2\sin x$ و $y=\tan x$ . عدد حلول المعادلة: $2\sin x=\tan x$ في الفترة $[0,\,2\pi)$ هو:",
  [O('4', 4), O('5', 5), O('3', 3), O('2', 2)],
  r"الحلول هي الإحداثيات $x$ لنقاط تقاطع المنحنيين في الفترة $[0,\,2\pi)$: $x=0,\ \frac{\pi}{3},\ \pi,\ \frac{5\pi}{3}$ ، فعددها $4$" "\n"
  r"أمّا نقطة التقاطع عند $x=2\pi$ فليست في الفترة؛ لأنّ طرفها الأيمن مفتوح.",
  truth=lambda: len(sols(sin(x)*(2*cos(x)-1), 0, 2*pi)), figure=figure('f20q8', fig_sin_tan20(), 4.2, 2.8),
  tag='عدد الحلول من التمثيل البياني'),
# ---------------- unit 3
# [aE1] E (expected; WB u3-l1 #5: 3x + sin x + 2), template «أيُّ الآتية»: which curve has no horizontal tangent, 2x - sin x (f' = 2 - cos x >= 1; published u3e14q3:
# a x + b cos x + c only); options = the coefficients swapped (x - 2 sin x), a cosine term that makes f' touch 0 (x + cos x: f' = 1 - sin x), x - tan x
# (f' = 1 - sec^2 x = -tan^2 x, zero at x = 0, taken as never 0)
IndexQ('f20q9', U3[1], 'medium',
  r"أيُّ الاقترانات الآتية ليس لمنحناه مماس أفقي؟",
  [O(r'f(x)=2x-\sin x', 2*x-sin(x), 'eq'), O(r'f(x)=x-2\sin x', x-2*sin(x), 'eq'), O(r'f(x)=x+\cos x', x+cos(x), 'eq'), O(r'f(x)=x-\tan x', x-tan(x), 'eq')],
  r"المماس أفقي حيث $f'(x)=0$" "\n" r"$f(x)=2x-\sin x \Rightarrow f'(x)=2-\cos x$ ، وبما أنّ $\cos x\le1$ فإنّ $f'(x)\ge1$ ، فلا تساوي صفرًا أبدًا",
  truth=lambda vals: only(vals, no_flat20), tag='تطبيق هندسي على مشتقات الاقترانات المثلثية'),
# [6a8] 2026r #5 (tan x - (2 + csc x) at pi/4): f'(a) of a trig function minus a bracket (constant + another trig function), here sec x - (2 + tan x) at pi/3
# (published: cot x - (1 + csc x), sec x - (4 + cot x), tan x - (3 + cot x), 2 tan x - 4 cos x; none is a multiple of sec x - tan x); options = list as the model
# (sign slip on the bracket term, the sec part alone, the bracket part alone)
Q('f20q10', U3[1], 'easy',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'\left(\frac{\pi}{3}\right)$ هي:", (r'\sec x-(2+\tan x)', sec(x)-(2+tan(x)))),
  [O(r'2\sqrt{3}-4', 2*sqrt(3)-4), O(r'2\sqrt{3}+4', 2*sqrt(3)+4), O(r'2\sqrt{3}', 2*sqrt(3)), O('-4', -4)],
  r"$f'(x)=\sec x\tan x-\sec^2x$" "\n" r"$\sec\frac{\pi}{3}=2$ ، $\tan\frac{\pi}{3}=\sqrt3$ ، إذن $f'\left(\frac{\pi}{3}\right)=2\sqrt3-4$",
  truth=Dx(sec(x)-(2+tan(x))).subs(x, pi/3), tag='مشتقات الاقترانات المثلثية'),
# [7e1] 2026 #12: use 2, a quantity a - k/(t + c) in a new context, the area of an oil slick 8 - 24/(t + 3) km^2 at t = 1 h (published: a ball's speed, a patient's
# temperature, the ice on a lake, a baby's mass 9 - 12/(t + 2); paper 11: a rain puddle 72/(t + 4)^2); units in the stem and the options;
# options = sign (the derivative of -k/(t + c) is positive) x the denominator not squared (24/4 = 6)
Q('f20q11', U3[2], 'medium',
  F(r"إذا أمكن التعبير عن مساحة بقعة زيت تسرّبت على سطح البحر بالاقتران: $A(t)=«0»$ ، حيث $t$ الزمن بالساعات، و $A$ المساحة بالكيلومترات المربعة، فإنّ معدّل تغيّر مساحة البقعة عندما $t=1$ هو:",
    (r'8-\frac{24}{t+3}', 8-24/(t+3))),
  [O(r'\frac{3}{2}', R(3, 2), units='km^2/h'), O(r'-\frac{3}{2}', -R(3, 2), units='km^2/h'), O('6', 6, units='km^2/h'), O('-6', -6, units='km^2/h')],
  r"$A(t)=8-24(t+3)^{-1} \Rightarrow A'(t)=24(t+3)^{-2}=\dfrac{24}{(t+3)^2}$" "\n" r"$A'(1)=\dfrac{24}{16}=\dfrac32\ \text{km}^2\text{/h}$",
  truth=diff(8-24/(t+3), t).subs(t, 1), tag='معدل التغير في سياق حياتي'),
# [l2c] E (expected; WB u3-l2 #13: x^2/(x^2 + 1)), template 2023 #7: the points of a horizontal tangent of x^2/(x + 2), a linear denominator (published:
# (x^2 - 4)/(x^2 + 2), x/(x^2 + 9)); options = points (the sign of the negative denominator lost in f(-4), y taken from f' = 0, x(x + 4) = 0 read as x = 4)
Q('f20q12', U3[2], 'medium',
  F(r"النقطتان اللتان يكون عندهما لمنحنى الاقتران: $f(x)=«0»$ مماس أفقي هما:", (r'\frac{x^{2}}{x+2}', x**2/(x+2))),
  [O(r'(0,\ 0),\ (-4,\ -8)', S_(Tuple(0, 0), Tuple(-4, -8)), 'tset'),
   O(r'(0,\ 0),\ (-4,\ 8)', S_(Tuple(0, 0), Tuple(-4, 8)), 'tset'),
   O(r'(0,\ 0),\ (-4,\ 0)', S_(Tuple(0, 0), Tuple(-4, 0)), 'tset'),
   O(r'(0,\ 0),\ (4,\ \frac{8}{3})', S_(Tuple(0, 0), Tuple(4, R(8, 3))), 'tset')],
  r"$f'(x)=\dfrac{2x(x+2)-x^2(1)}{(x+2)^2}=\dfrac{x^2+4x}{(x+2)^2}=\dfrac{x(x+4)}{(x+2)^2}$" "\n"
  r"$f'(x)=0 \Rightarrow x=0$ أو $x=-4$ ، و $f(0)=0$ ، $f(-4)=\dfrac{16}{-2}=-8$",
  truth=lambda: FiniteSet(*[Tuple(r_, (x**2/(x+2)).subs(x, r_)) for r_ in solve(Dx(x**2/(x+2)), x)]), tag='نقاط المماس الأفقي'),
# [8f1] 2026 #13: log base a of (c + ln x), use 2 asked at x = e with a new constant c = 9 and base 7 (published (a, c): (5, 1), (2, 3), (3, 2) model,
# (2, 4) at e^2, (2, 5), (5, 6) at 1; paper 11: (2, 7) at e^2; any base with the same c is the same item up to a scale); options = e vs 1/e x the factor
# (c + 1) = 10 vs c = 9 (ln e forgotten), written as products as f5q13
Q('f20q13', U3[3], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ $f'(e)$ هي:", (r'\log_{7}(9+\ln x)', log(9+log(x), 7))),
  [O(r'\frac{1}{10e\ln 7}', 1/(10*E*log(7))), O(r'\frac{1}{9e\ln 7}', 1/(9*E*log(7))), O(r'\frac{e}{10\ln 7}', E/(10*log(7))), O(r'\frac{e}{9\ln 7}', E/(9*log(7)))],
  r"$f'(x)=\dfrac{1}{(9+\ln x)\ln7}\cdot\dfrac1x$ ، و $\ln e=1$" "\n" r"$f'(e)=\dfrac{1}{(9+1)\ln7}\cdot\dfrac1e=\dfrac{1}{10e\ln7}$",
  truth=diff(log(9+log(x), 7), x).subs(x, E), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8d1] 2026 #15: use 2, x = a csc t, y = b cot t + c at pi/6: x = 5 csc t, y = 3 cot t - 1 (b/a = 3/5 is new; published: 2 csc t, cot t + 3 at pi/6;
# 3 csc t, cot t - 2 at pi/3; 4 csc t, 2 cot t + 1 at pi/4; paper 14: 2 sec t, 3 tan t at pi/3); options = dy/dx vs dx/dy x (csc t)' taken as -csc^2 t
Q('f20q14', U3[3], 'medium',
  F(r"إذا أُعطي منحنى بالمعادلتين الوسيطيتين: $x=«0»$ ، $y=«1»$ ، حيث: $0<t<\pi$ ، فإنّ $\dfrac{dy}{dx}$ عندما $t=\frac{\pi}{6}$ هو:",
    (r'5\csc t', 5*csc(t)), (r'3\cot t-1', 3*cot(t)-1)),
  [O(r'\frac{2\sqrt{3}}{5}', 2*sqrt(3)/5), O(r'\frac{5\sqrt{3}}{6}', 5*sqrt(3)/6), O(r'\frac{3}{5}', R(3, 5)), O(r'\frac{5}{3}', R(5, 3))],
  r"$\dfrac{dx}{dt}=-5\csc t\cot t$ ، $\dfrac{dy}{dt}=-3\csc^2t$" "\n"
  r"عند $t=\frac{\pi}{6}$: $\csc t=2$ ، $\cot t=\sqrt3$ ، إذن $\dfrac{dy}{dx}=\dfrac{-12}{-10\sqrt3}=\dfrac{6}{5\sqrt3}=\dfrac{2\sqrt3}{5}$",
  truth=(diff(3*cot(t)-1, t)/diff(5*csc(t), t)).subs(t, pi/6), tag='مشتقة المعادلات الوسيطية'),
# [8k2] E (expected: chain rule from two graphs), template 2026 #14: h = f(g(x)) from two piecewise-linear graphs, h'(5) with g(5) = 2 on the falling piece
# of g and f'(2) on the rising piece of f (published: h'(1) with g(1) = 4, g'(1) = 2; h'(3) with g(3) = 5); options = f' evaluated at g(a) vs at a x sign
Q('f20q15', U3[3], 'medium',
  r"يُبيّن الشكل الآتي منحنيي الاقترانين $f(x)$ و $g(x)$. إذا كان: $h(x)=f\big(g(x)\big)$ ، فإنّ $h'(5)$ هي:",
  [O('-3', -3), O('3', 3), O('4', 4), O('-4', -4)],
  r"من الشكل: $g(5)=2$ ، $g'(5)=-2$ (ميل القطعة من $(4,4)$ إلى $(6,0)$) ، و $f'(2)=\frac32$ (ميل القطعة من $(0,1)$ إلى $(4,7)$)" "\n"
  r"$h'(5)=f'\big(g(5)\big)\cdot g'(5)=f'(2)\cdot g'(5)=\frac32\times(-2)=-3$",
  truth=lambda: (lambda fv, fs, gv, gs: fs(gv(5))*gs(5))(*pw(F20Q15), *pw(G20Q15)),
  figure=figure('f20q15', draw_two(F20Q15, G20Q15, 6, 7, (0.85, 4.45), (2.45, 1.05)), 3.6, 3.6), tag='المشتقة من التمثيل البياني'),
# [9a3] 2024 #9 (y^2 = ln(xy)): another right side, y^2 = ln(x y^3) at (e, 1), log rules first (ln x + 3 ln y), a negative answer (published: y^3 and y^4 = ln(xy),
# y^2 = ln(x/y)); options = 3y'/y collected with the wrong sign (1/(5e)), 3 ln y differentiated without dy/dx (3/y = 3), the 3 of y^3 forgotten (1/e)
Q('f20q16', U3[4], 'medium',
  F(r"إذا كانت: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $(e,\,1)$ هي:", (r'y^{2}', y**2), (r'\ln\left(xy^{3}\right)', log(x*y**3))),
  [O(r'-\frac{1}{e}', -1/E), O(r'\frac{1}{5e}', 1/(5*E)), O(r'\frac{1+3e}{2e}', (1+3*E)/(2*E)), O(r'\frac{1}{e}', 1/E)],
  r"$\ln\left(xy^3\right)=\ln x+3\ln y$ ، فباشتقاق الطرفين: $2y\dfrac{dy}{dx}=\dfrac1x+\dfrac3y\dfrac{dy}{dx}$" "\n"
  r"عند $(e,\,1)$: $2y'=\dfrac1e+3y' \Rightarrow -y'=\dfrac1e \Rightarrow y'=-\dfrac1e$",
  truth=imp(y**2-log(x*y**3), (E, 1)), tag='الاشتقاق الضمني عند نقطة'),
# [l4d] E (expected; WB u3-l4 #8: x e^y + y ln x = 2 at (1, ln 2)), template 2026 #16: slope of the tangent to e^y ln x + xy = 2 at (1, 2), where x = 1 kills
# the ln x term as in the book (published: y e^x - x ln y = 3 at (0, 3), x e^y + y ln x = e at (1, 1)); options = list (sign; the term e^y/x of the first
# product rule dropped; the term y of the product rule of xy dropped)
Q('f20q17', U3[4], 'medium',
  F(r"ميل المماس لمنحنى العلاقة: $«0»=2$ عند النقطة $(1,\,2)$ هو:", (r'e^{y}\ln x+xy', exp(y)*log(x)+x*y)),
  [O(r'-e^{2}-2', -E**2-2), O(r'e^{2}+2', E**2+2), O('-2', -2), O(r'-e^{2}', -E**2)],
  r"$e^y\dfrac{dy}{dx}\ln x+\dfrac{e^y}{x}+y+x\dfrac{dy}{dx}=0$" "\n"
  r"عند $(1,\,2)$: $0+e^2+2+\dfrac{dy}{dx}=0 \Rightarrow \dfrac{dy}{dx}=-e^2-2$",
  truth=imp(exp(y)*log(x)+x*y-2, (1, 2)), tag='مماس منحنى علاقة ضمنية'),
# [10h] 2026 #18: use 2, a vessel filled in m^3/h with the answer in m/h: a cylindrical grain silo (figure with height 12 m and diameter 6 m) filled with wheat
# at 18 m^3/h (published contexts: pool, milk vessel, tanks, a well, an oil barrel; paper 17: a water heater in L/min); no unit conversion, so the options are
# the base-area mistakes: the diameter 6 used as the radius, the height used instead of r^2 (the model's), the circumference 2 pi r used instead of pi r^2
Q('f20q18', U3[5], 'medium',
  r"يُبيّن الشكل الآتي صومعة أسطوانية الشكل لتخزين القمح، ارتفاعها $12\ \text{m}$ ، وطول قُطر قاعدتها $6\ \text{m}$. مُلئت الصومعة بالقمح بمعدّل $18\ \text{m}^3\text{/h}$ ، فإنّ معدّل تغيّر ارتفاع القمح في الصومعة عند أيّ لحظة هو:",
  [O(r'\frac{2}{\pi}', 2/pi, units='m/h'), O(r'\frac{1}{2\pi}', 1/(2*pi), units='m/h'), O(r'\frac{3}{2\pi}', 3/(2*pi), units='m/h'), O(r'\frac{3}{\pi}', 3/pi, units='m/h')],
  r"$r=\dfrac62=3\ \text{m}$ ، $V=\pi r^2h=9\pi h \Rightarrow \dfrac{dV}{dt}=9\pi\dfrac{dh}{dt}$" "\n"
  r"$18=9\pi\dfrac{dh}{dt} \Rightarrow \dfrac{dh}{dt}=\dfrac{2}{\pi}\ \text{m/h}$",
  truth=R(18, 1)/(pi*R(6, 2)**2),
  figure=figure('f20q18', fig_silo20(), 2.6, 3.4), tag='معدلات مرتبطة: أسطوانة'),
# ---------------- unit 4
# [11d] 2024s #19: a vector in the Argand plane -> conj z, here in the 1st quadrant (published: the 4th, 3rd and 2nd quadrants); options = coordinates read
# correctly vs swapped (the point read as 5 + 2i) x the right sign changed vs the wrong one (the real part's sign changed instead)
Q('f20q19', U4[1], 'easy',
  r"معتمدًا المستوى المركّب الآتي الذي يُبيّن العدد المركّب $z$ ، فإنّ مرافق $z$ هو:",
  [O(r'\bar{z}=2-5i', 2-5*I, 'eq'), O(r'\bar{z}=-2+5i', -2+5*I, 'eq'), O(r'\bar{z}=5-2i', 5-2*I, 'eq'), O(r'\bar{z}=-5+2i', -5+2*I, 'eq')],
  r"من الشكل: $z=2+5i$" "\n" r"المرافق يغيّر إشارة الجزء التخيلي فقط: $\bar z=2-5i$",
  truth=conjugate(Z20_19), figure=figure('f20q19', fig_vec20(complex(2, 5), 'z', (0.25, 0.05), 6), 3.0, 3.0),
  tag='المرافق من التمثيل البياني', lead=NOTE_I(19, 25)),
# [11l] 2025s #20: |z| = 12 and Arg(conj z) = pi/3 -> z in the 4th quadrant (published: -2 pi/3 -> 2nd quadrant, -pi/6 -> 1st, 5 pi/6 -> 3rd; |z| = 6 and 8
# would repeat the option sets of m10q23 and u4e6q1); options = z vs conj z x the values of cos and sin of the angle swapped
Q('f20q20', U4[1], 'medium',
  r"إذا كان $z$ عددًا مركّبًا، وكان: $|z|=12$ ، $\text{Arg}(\bar{z})=\frac{\pi}{3}$ ، فإنّ الصورة القياسية للعدد المركّب $z$ هي:",
  [O(r'6-6\sqrt{3}i', 6-6*sqrt(3)*I), O(r'6+6\sqrt{3}i', 6+6*sqrt(3)*I), O(r'6\sqrt{3}-6i', 6*sqrt(3)-6*I), O(r'6\sqrt{3}+6i', 6*sqrt(3)+6*I)],
  r"$\text{Arg}(z)=-\text{Arg}(\bar z)=-\frac{\pi}{3}$" "\n"
  r"$z=12\left(\cos\left(-\frac{\pi}{3}\right)+i\sin\left(-\frac{\pi}{3}\right)\right)=12\left(\frac12-\frac{\sqrt3}{2}i\right)=6-6\sqrt3i$",
  truth=expand(12*(cos(-pi/3)+I*sin(-pi/3))), tag='من الصورة المثلثية إلى الصورة القياسية'),
# [12F] 2026 #20 (z + iw + k) / 2026 #21: first item of the shared stem, z + conj(w) - 2i (form 8 of the second set); options = list of the real slips on the
# imaginary part (w not conjugated: 1 + 2i; the sign of -2i: 1 + 8i; the conjugate taken of z instead of w: 1 - 8i)
Q('f20q21', U4[2], 'easy',
  r"ناتج $z+\bar{w}-2i$ هو:",
  [O('1+4i', 1+4*I), O('1+2i', 1+2*I), O('1+8i', 1+8*I), O('1-8i', 1-8*I)],
  r"$\bar w=3+i$" "\n" r"$z+\bar w-2i=(-2+5i)+(3+i)-2i=1+4i$",
  truth=expand(-2+5*I+conjugate(3-I)-2*I), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=-2+5i$ ، $w=3-i$", 21, 22)),
# [12F] 2025s #19 ((a + bi)/(ki)): second item of the shared stem, (z - w)/i (form 8); options = sign of the real part x sign of the imaginary part
# (the denominator i^2 = -1 taken as 1; i^2 = +1 in the numerator; both), as the model
Q('f20q22', U4[2], 'medium',
  r"ناتج $\dfrac{z-w}{i}$ بالصورة القياسية هو:",
  [O('6+5i', 6+5*I), O('-6-5i', -6-5*I), O('-6+5i', -6+5*I), O('6-5i', 6-5*I)],
  r"$z-w=(-2+5i)-(3-i)=-5+6i$" "\n" r"$\dfrac{-5+6i}{i}\cdot\dfrac{i}{i}=\dfrac{-5i+6i^2}{i^2}=\dfrac{-6-5i}{-1}=6+5i$",
  truth=expand((-2+5*I-(3-I))/I), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [l2g] E (expected; WB u4-l2 #14-16), template 2023 #23: both square roots of -21 - 20i, a negative real part and a negative imaginary part (published:
# -24 + 10i, z^2 = 16 - 30i, -5 + 12i-type sets of u4e2q6); options = same vs opposite signs x which part is the larger
Q('f20q23', U4[2], 'medium',
  r"الجذران التربيعيان للعدد المركّب $-21-20i$ هما:",
  [O(r'\pm(2-5i)', S_(2-5*I, -2+5*I), 'set'), O(r'\pm(2+5i)', S_(2+5*I, -2-5*I), 'set'), O(r'\pm(5-2i)', S_(5-2*I, -5+2*I), 'set'), O(r'\pm(5+2i)', S_(5+2*I, -5-2*I), 'set')],
  r"نفرض $(a+bi)^2=-21-20i$: $a^2-b^2=-21$ ، $2ab=-20 \Rightarrow ab=-10$ ، ومن المقياس: $a^2+b^2=\sqrt{441+400}=29$" "\n" r"$2a^2=8 \Rightarrow |a|=2$ ، $|b|=5$ ، والإشارتان مختلفتان لأنّ $ab<0$ ، إذن $\pm(2-5i)$",
  truth=lambda: croots(z**2+21+20*I), tag='الجذور التربيعية للعدد المركب'),
# [12a1] 2023 #21: (a^2 + b^2)/(a + bi) = -2 - 5i -> a x b, a right side in the 3rd quadrant (the quotient is the conjugate a - bi; published right sides: 5 - 2i,
# 4 + 2i, -3 + 5i); options = product vs sum x sign of b (the quotient read as a + bi)
Q('f20q24', U4[2], 'medium',
  r"إذا كان: $\dfrac{a^{2}+b^{2}}{a+bi}=-2-5i$ ، حيث $a$ و $b$ عددان حقيقيان لا يساوي أيٌّ منهما الصفر، فإنّ قيمة $a\times b$ هي:",
  [O('-10', -10), O('10', 10), O('3', 3), O('-7', -7)],
  r"$\dfrac{a^2+b^2}{a+bi}\cdot\dfrac{a-bi}{a-bi}=\dfrac{(a^2+b^2)(a-bi)}{a^2+b^2}=a-bi$" "\n"
  r"$a-bi=-2-5i \Rightarrow a=-2$ ، $b=5$ ، و $a\times b=-10$",
  truth=lambda: [s_[X]*s_[Y] for s_ in solve([re(expand((-2-5*I)*(X+Y*I)-(X**2+Y**2))), im(expand((-2-5*I)*(X+Y*I)-(X**2+Y**2)))], [X, Y], dict=True)
                 if s_[X] != 0][0], tag='تساوي عددين مركبين'),
# [13f] 2026 #25: use 2, a disc centred at the origin with its circle dashed (|z| < 3) cut by a wedge from the imaginary point 2i, both rays solid
# (-2 pi/3 and -pi/6, no vertical ray so no ray lies on an axis; published vertices: -2, -i, i, 1, 1 - i, -1 + i; paper 13: O); options = vertex sign x
# which boundary is strict (the circle or the rays)
IndexQ('f20q25', U4[3], 'hard',
  r"نظام المتباينات (بدلالة $z$) الذي يُمثِّل المحل الهندسي المُمثَّل بالمنطقة المُظلَّلة في الشكل الآتي هو:",
  [T(r'$|z|<3$ ، $-\frac{2\pi}{3}\le\text{Arg}(z-2i)\le-\frac{\pi}{6}$', R20_25),
   T(r'$|z|\le3$ ، $-\frac{2\pi}{3}<\text{Arg}(z-2i)<-\frac{\pi}{6}$', both(disk(0j, 3), sector(V20_25, -2*math.pi/3, -math.pi/6, lo_open=True, hi_open=True))),
   T(r'$|z|<3$ ، $-\frac{2\pi}{3}\le\text{Arg}(z+2i)\le-\frac{\pi}{6}$', both(disk(0j, 3, strict=True), sector(-V20_25, -2*math.pi/3, -math.pi/6))),
   T(r'$|z|\le3$ ، $-\frac{2\pi}{3}<\text{Arg}(z+2i)<-\frac{\pi}{6}$', both(disk(0j, 3), sector(-V20_25, -2*math.pi/3, -math.pi/6, lo_open=True, hi_open=True)))],
  r"الدائرة متقطّعة، مركزها الأصل ونصف قطرها $3$: $|z|<3$" "\n"
  r"الشعاعان يبدآن من $(0,2)$ أي العدد $2i$: $\text{Arg}(z-2i)$ ، وكلاهما متصل: $-\frac{2\pi}{3}\le\text{Arg}(z-2i)\le-\frac{\pi}{6}$",
  truth=region_truth(R20_25, PR20_25, 5), figure=figure('f20q25', fig_region2(R20_25, PR20_25, 5), 3.4, 3.4), tag='منطقة في المستوى المركب من الشكل'),
]
