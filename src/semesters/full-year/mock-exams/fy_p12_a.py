"""Full-year mock paper 12, items 1-25 (units 1-4); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 1-25); 2026r = 2026 repeaters paper 1; 2023-2025 = paper 1
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson."""
import numpy as np
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ figures and helpers of this half
F12Q12 = [(0, -1), (2, -5), (6, -1), (7, 2)]     # f12q12: graph of f; x = 4 lies on the rising piece of slope 1, f(4) = -3
PT12_20 = {'A': 3 - 4*I, 'B': -3 - 4*I, 'C': -1 - 4*I, 'D': -4 + 3*I}    # f12q20: the labelled points (B is the answer)


def fig_pts12(pts, lim):
    """labelled points marked x on a numbered grid (WB u4-l1 #24 style); pts: {name: value} (f12q20)."""
    def draw(fig, ax):
        complex_axes(ax, lim)
        for nm, p_ in pts.items():
            p_ = complex(p_)
            ax.plot(p_.real, p_.imag, 'x', color='#d04a1a', ms=8, mew=1.6, zorder=5)
            ax.text(p_.real + 0.2, p_.imag + 0.22, f'${nm}$', fontsize=12, color='#d04a1a')
    return draw


def circ12(c_, r_):
    """descriptive option: a circle given by its centre and radius; the value is (centre, radius) (f12q25)."""
    c_, r_ = sympify(c_), sympify(r_)
    return T(rf'دائرة مركزها $({latex(re(c_))},\,{latex(im(c_))})$ ونصف قطرها ${latex(r_)}$', (c_, r_))


A12 = [
# ---------------- unit 1
# [a1] 2026 #1: cubic written x^3 + ax^2 = bx + c, a NEGATIVE given root (-4, new: published -5, -3, -2), the other two of opposite signs
# (quotient x^2 - 2x - 3; published pairs 2/-3, 2/-4, 4/-3, 3/-5 and their mirrors avoided); options = sign of each root, as the model
Q('f12q1', U1[1], 'easy',
  F(r"إذا كان $x=-4$ حلًّا للمعادلة: $«0»=«1»$ ، فإنّ لها حلَّين آخرين هما:", (r'x^{3}+2x^{2}', x**3+2*x**2), (r'11x+12', 11*x+12)),
  [O(st('3', '-1'), S_(3, -1), 'set'), O(st('-3', '1'), S_(-3, 1), 'set'), O(st('3', '1'), S_(3, 1), 'set'), O(st('-3', '-1'), S_(-3, -1), 'set')],
  r"$x^3+2x^2-11x-12=0$ ، وبالقسمة التركيبية على $(x+4)$: $1,\ 2,\ -11,\ -12 \to 1,\ -2,\ -3,\ 0$" "\n"
  r"$x^2-2x-3=(x-3)(x+1)=0 \Rightarrow x=3,\ x=-1$",
  truth=lambda: other_roots(x**3+2*x**2-11*x-12, -4), tag='حل معادلة كثير حدود بمعلومية أحد جذورها'),
# [c1] E (expected), template 2026 #3: the remainder of a QUINTIC on (x + 1) by substitution (published use: a quartic on (x - 2));
# options = list of single mistakes: x = 1 substituted (zero sign slip), even powers of -1 taken as -1, the constant term forgotten
Q('f12q2', U1[1], 'easy',
  F(r"باقي قسمة الاقتران: $f(x)=«0»$ على $(x+1)$ هو:", (r'x^{5}+2x^{4}-3x^{2}+4x+7', x**5+2*x**4-3*x**2+4*x+7)),
  [O('1', 1), O('11', 11), O('3', 3), O('-6', -6)],
  r"صفر المقسوم عليه $x=-1$ ، والباقي $f(-1)$" "\n"
  r"$f(-1)=-1+2-3-4+7=1$",
  truth=lambda: div(x**5+2*x**4-3*x**2+4*x+7, x+1, x)[1], tag='نظرية الباقي: إيجاد الباقي بالتعويض'),
# [p7] E (expected; WB u1-l2 #1), template 2026 #2: the numerator x^2 - 3x - 10 = (x - 5)(x + 2) cancels (x + 2) first, then two distinct linear factors
# (published use: x^2 + x - 6 over (x - 2)(x + 1)(x - 1)); options = the right factor cancelled or the wrong one (the numerator factored
# with the middle sign slipped, (x + 5)(x - 2), cancels (x - 2)) x the constant found by dividing by a negative number with or without its sign
Q('f12q3', U1[2], 'medium',
  F(r"أيُّ الآتية يُمثِّل تجزئة المقدار النسبي $«0»$ إلى كسور جزئية؟", (r'\frac{x^{2}-3x-10}{(x-2)(x+2)(x-1)}', (x**2-3*x-10)/((x-2)*(x+2)*(x-1)))),
  [O(r'-\frac{3}{x-2}+\frac{4}{x-1}', -3/(x-2)+4/(x-1)), O(r'-\frac{3}{x-2}-\frac{4}{x-1}', -3/(x-2)-4/(x-1)),
   O(r'-\frac{1}{x+2}+\frac{2}{x-1}', -1/(x+2)+2/(x-1)), O(r'\frac{1}{x+2}+\frac{2}{x-1}', 1/(x+2)+2/(x-1))],
  r"$x^2-3x-10=(x-5)(x+2)$ ، فالمقدار بعد الاختصار $\dfrac{x-5}{(x-2)(x-1)}$" "\n"
  r"$x-5=A(x-1)+B(x-2)$: عند $x=2$: $A=-3$ ، وعند $x=1$: $-4=-B \Rightarrow B=4$",
  truth=(x**2-3*x-10)/((x-2)*(x+2)*(x-1)), tag='تجزئة: عوامل خطية مختلفة'),
# ---------------- unit 2
# [i17] E (expected), template 2026 #4: cot theta from csc theta = -17/8 in the 3rd quadrant (1 + cot^2 = csc^2; csc negative but cot positive there;
# published: sec from sin, sec from tan, csc from cos); options = sign x reciprocal (tan theta itself)
Q('f12q4', U2[1], 'easy',
  r"إذا كان: $\csc\theta=-\frac{17}{8}$ ، $\pi<\theta<\frac{3\pi}{2}$ ، فإنّ قيمة $\cot\theta$ هي:",
  [O(r'\frac{15}{8}', R(15, 8)), O(r'-\frac{15}{8}', -R(15, 8)), O(r'\frac{8}{15}', R(8, 15)), O(r'-\frac{8}{15}', -R(8, 15))],
  r"$\cot^2\theta=\csc^2\theta-1=\frac{289}{64}-1=\frac{225}{64} \Rightarrow \cot\theta=\pm\frac{15}{8}$" "\n"
  r"في الربع الثالث الظل وظل التمام موجبان، إذن $\cot\theta=\frac{15}{8}$",
  truth=cot(pi+asin(R(8, 17))), tag='المتطابقات الأساسية'),
# [n28-5] NEW idea (not in papers 1-10; first form f28q5): the value of a triple angle from one ratio, through (2theta + theta); here the
# other function, cos 3theta = cos 2theta cos theta - sin 2theta sin theta = 4cos^3 theta - 3cos theta from cos theta = 2/3 in the 4th quadrant
# (sin theta appears squared, so its negative sign does not matter; f28q5: sin 3theta from sin theta = 1/3; cos theta = 1/4 in this quadrant is
# the given of u2e1q7, so not used); source: as f28q5 (unit bank u2e3q7: cos 3x = 4cos^3 x - 3cos x as an identity; WB u2-l2); template 2026 #4
# (one ratio given -> the ratio of a multiple angle, a fraction answer): options = sign (3cos - 4cos^3, the shape of the sin 3theta formula)
# x power (cos^2 theta for cos^3 theta: 16/9 - 2 = -2/9)
Q('f12q5', U2[2], 'medium',
  r"إذا كان: $\cos\theta=\frac{2}{3}$ ، $\frac{3\pi}{2}<\theta<2\pi$ ، فإنّ قيمة $\cos3\theta$ هي:",
  [O(r'-\frac{22}{27}', -R(22, 27)), O(r'\frac{22}{27}', R(22, 27)), O(r'-\frac{2}{9}', -R(2, 9)), O(r'\frac{2}{9}', R(2, 9))],
  r"$\cos3\theta=\cos(2\theta+\theta)=(2\cos^2\theta-1)\cos\theta-2\sin^2\theta\cos\theta=4\cos^3\theta-3\cos\theta$" "\n"
  r"$\cos3\theta=4\times\frac{8}{27}-3\times\frac23=\frac{32}{27}-\frac{54}{27}=-\frac{22}{27}$",
  truth=cos(3*(2*pi-acos(R(2, 3)))), tag='ثلاثة أمثال الزاوية بمعلومية نسبة'),
# [n22-5] NEW idea (not in papers 1-10; first form f22q5): two quotients of a triple and a single angle collapse: one fraction, the numerator
# by a compound-angle formula, the denominator sin x cos x = (1/2) sin 2x; here the cosine form, cos 3x/sin x + sin 3x/cos x, whose numerator
# cos 3x cos x + sin 3x sin x = cos(3x - x) = cos 2x leaves a function, 2cot 2x (f22q5: sin 3x/sin x - cos 3x/cos x = sin 2x/(sin x cos x) = 2);
# source: as f22q5 (old-curriculum identity exercise sin 3x/sin x, semester-2 ANALYSIS section 10 source 3); template 2026 #5 (simplest form,
# a coefficient times a function): options = coefficient (the 2 of the double angle lost: sin x cos x read as sin 2x) x reciprocal (cot vs tan)
Q('f12q6', U2[2], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{\cos 3x}{\sin x}+\frac{\sin 3x}{\cos x}', cos(3*x)/sin(x)+sin(3*x)/cos(x))),
  [O(r'2\cot 2x', 2*cot(2*x)), O(r'\cot 2x', cot(2*x)), O(r'2\tan 2x', 2*tan(2*x)), O(r'\tan 2x', tan(2*x))],
  r"$\dfrac{\cos3x\cos x+\sin3x\sin x}{\sin x\cos x}=\dfrac{\cos(3x-x)}{\sin x\cos x}=\dfrac{\cos2x}{\frac12\sin2x}$" "\n"
  r"$\dfrac{2\cos2x}{\sin2x}=2\cot2x$",
  truth=cos(3*x)/sin(x)+sin(3*x)/cos(x), tag='التبسيط بمتطابقات ضعف الزاوية'),
# [e1] 2026 #7: quadratic in sin x on [0, pi] (use 2 of 2), (2 sin x + 1)(sin x - 1) = 0: sin x = -1/2 is rejected by the interval (sin x >= 0 on [0, pi]),
# single answer pi/2 (published: [0, 2 pi) with a root beyond 1; f6q7: cos x on [0, pi]); options = sign slip in the factors x sin/cos confusion,
# each computed on [0, pi] (a single answer only for sin x = 1, so the wrong ones come in pairs; the stem is the ministry's plural form)
Q('f12q7', U2[3], 'easy',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $[0,\,\pi]$ هي:", (r'2\sin^{2}x-\sin x-1', 2*sin(x)**2-sin(x)-1)),
  [O(st(r'\frac{\pi}{2}'), S_(P/2), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}'), S_(P/6, 5*P/6), 'set'),
   O(st('0', r'\frac{2\pi}{3}'), S_(0, 2*P/3), 'set'), O(st(r'\frac{\pi}{3}', r'\pi'), S_(P/3, P), 'set')],
  r"$(2\sin x+1)(\sin x-1)=0 \Rightarrow \sin x=-\frac12$ أو $\sin x=1$" "\n"
  r"$\sin x\ge0$ في $[0,\,\pi]$ فنرفض $\sin x=-\frac12$ ، و $\sin x=1 \Rightarrow x=\frac{\pi}{2}$",
  truth=lambda: sols(2*sin(x)**2-sin(x)-1, 0, pi, closed_hi=True), tag='معادلة تربيعية في نسبة مثلثية مع رفض حل'),
# [e10] E (expected; WB u2-l3 #10), template 2026 #8: 2 sin 2x cos 2x = sqrt2 cos 2x written as an equality (the pull to divide by cos 2x), factor instead,
# in (0, pi/2) (published: sin 2x + 2 sin 2x cos 2x = 0 in (0, pi); sqrt3 cos 2x - 2 sin 2x cos 2x = 0 in (0, pi/2)); options = root of cos 2x = 0 kept or
# lost x halved or not, as the published uses
Q('f12q8', U2[3], 'medium',
  F(r"حلول المعادلة: $«0»=«1»$ في الفترة $\left(0,\,\frac{\pi}{2}\right)$ هي:", (r'2\sin 2x\cos 2x', 2*sin(2*x)*cos(2*x)), (r'\sqrt{2}\cos 2x', sqrt(2)*cos(2*x))),
  [O(st(r'\frac{\pi}{8}', r'\frac{\pi}{4}', r'\frac{3\pi}{8}'), S_(P/8, P/4, 3*P/8), 'set'), O(st(r'\frac{\pi}{8}', r'\frac{3\pi}{8}'), S_(P/8, 3*P/8), 'set'),
   O(st(r'\frac{\pi}{4}', r'\frac{\pi}{2}', r'\frac{3\pi}{4}'), S_(P/4, P/2, 3*P/4), 'set'), O(st(r'\frac{\pi}{4}', r'\frac{3\pi}{4}'), S_(P/4, 3*P/4), 'set')],
  r"$2\sin2x\cos2x-\sqrt2\cos2x=0 \Rightarrow \cos2x\,(2\sin2x-\sqrt2)=0$ ، و $2x\in(0,\,\pi)$" "\n"
  r"$\cos2x=0 \Rightarrow 2x=\frac{\pi}{2}$ ؛ $\sin2x=\frac{\sqrt2}{2} \Rightarrow 2x=\frac{\pi}{4},\ \frac{3\pi}{4}$ ؛ إذن $x=\frac{\pi}{8},\ \frac{\pi}{4},\ \frac{3\pi}{8}$",
  truth=lambda: sols(2*sin(2*x)*cos(2*x)-sqrt(2)*cos(2*x), 0, pi/2, closed_lo=False), tag='معادلة بزاوية مضاعفة في فترة'),
# ---------------- unit 3
# [6m] 2024 #3: velocity when the particle returns to its starting position (solve s(t) = s(0), t > 0); the published forms are all a t^2 -+ t^3 + c
# (t^3 - 6t^2 + 5, 3t^2 - t^3 + 7, 5t^2 - t^3 + 36), where t^2 factors out; here the other cubic family, a linear term and no t^2 term,
# s = 16t - t^3 + 10: s(t) = s(0) gives t(16 - t^2) = 0, so t = 4 (t = -4 rejected with t = 0); options = list of the same kind, as u3e15q3
# (the acceleration at that instant: -24; v(0) = 16; the sign lost: 32)
Q('f12q9', U3[1], 'medium',
  F(r"يُمثّل الاقتران: $s(t)=«0»\ ,\ t\ge0$ موقع جسم يتحرّك في مسار مستقيم، حيث $s$ الموقع بالأمتار، و $t$ الزمن بالثواني، فإنّ سرعة الجسم المتجهة في اللحظة التي يعود فيها إلى موقعه الابتدائي هي:",
    (r'16t-t^{3}+10', 16*t-t**3+10)),
  [O('-32', -32, units='m/s'), O('32', 32, units='m/s'), O('16', 16, units='m/s'), O('-24', -24, units='m/s')],
  r"الموقع الابتدائي $s(0)=10$ ؛ $s(t)=10 \Rightarrow 16t-t^3=0 \Rightarrow t(16-t^2)=0 \Rightarrow t=4$ (لأنّ $t>0$)" "\n"
  r"$v(t)=16-3t^2 \Rightarrow v(4)=16-48=-32\ \text{m/s}$",
  truth=lambda: diff(16*t-t**3+10, t).subs(t, [r_ for r_ in solve(16*t-t**3, t) if r_ > 0][0]), tag='الحركة: السرعة والتسارع'),
# [6f1] 2025 #5: slope of the normal to a^(-kx) at x = log_a b, where a^(-kx) = b^(-k); here 7^(-2x) at x = log_7 2, where 7^(-2x) = 2^(-2) = 1/4
# (published: 2^(-4x) at log_2 3 (the model), 3^(-2x) at log_3 5, 2^(-3x) at log_2 3, 3^(1-2x) at 1); options = the model's grid: sign (negative
# reciprocal vs plain reciprocal) x the value of 7^(-2x) there (1/4 vs 4)
Q('f12q10', U3[1], 'medium',
  F(r"إذا كان: $f(x)=«0»$ ، فإنّ ميل العمودي على المماس لمنحنى الاقتران $f(x)$ عندما $x=\log_{7}2$ هو:", (r'7^{-2x}', 7**(-2*x))),
  [O(r'\frac{2}{\ln 7}', 2/log(7)), O(r'-\frac{2}{\ln 7}', -2/log(7)), O(r'\frac{1}{8\ln 7}', 1/(8*log(7))), O(r'-\frac{1}{8\ln 7}', -1/(8*log(7)))],
  r"$f'(x)=-2\ln7\cdot7^{-2x}$ ، و $7^{-2\log_7 2}=2^{-2}=\frac{1}{4}$" "\n"
  r"ميل المماس $-\dfrac{2\ln7}{4}=-\dfrac{\ln7}{2}$ ، وميل العمودي $\dfrac{2}{\ln7}$",
  truth=-1/Dx(7**(-2*x)).subs(x, log(2, 7)), tag='معادلة العمودي على المماس'),
# [l2d] E (expected; WB u3-l2 #11), template 2026 #17 (y-intercept of a tangent): tangent to (2 - sin x)/cos x at (pi, -2), slope -1 (published:
# (1 + 2 sin x)/cos x at (pi, -1)); options = sign of the slope x sign of the point's y
Q('f12q11', U3[2], 'medium',
  F(r"إذا مثّل المستقيم $l$ مماسًّا لمنحنى الاقتران: $f(x)=«0»$ عند النقطة $(\pi,\,-2)$ ، فإنّ المقطع $y$ للمستقيم $l$ هو:", (r'\frac{2-\sin x}{\cos x}', (2-sin(x))/cos(x))),
  [O(r'\pi-2', pi-2), O(r'-\pi-2', -pi-2), O(r'\pi+2', pi+2), O(r'2-\pi', 2-pi)],
  r"$f'(x)=\dfrac{-\cos x\cdot\cos x-(2-\sin x)(-\sin x)}{\cos^2x}=\dfrac{2\sin x-1}{\cos^2x}$ ، و $f'(\pi)=\dfrac{-1}{1}=-1$" "\n"
  r"$l$: $y+2=-(x-\pi)$ ، وعند $x=0$: $y=\pi-2$",
  truth=lambda: (lambda f_: f_.subs(x, pi)-pi*Dx(f_).subs(x, pi))((2-sin(x))/cos(x)), tag='معادلة المماس ومقاطعه'),
# [7c4] 2024 #4: g = -1/f with f(4), f'(4) read from ONE piecewise-linear graph; here f(4) = -3 is NEGATIVE on the rising piece of slope 1
# (published: f(3) = 2, f(1) = 3, f(2) = 2 positive); options = sign ((1/f)' = -f'/f^2: the minus of -1/f lost) x f^2 vs f in the denominator
Q('f12q12', U3[2], 'medium',
  r"يُمثّل الشكل الآتي منحنى الاقتران $f(x)$ ، إذا كان: $g(x)=\dfrac{-1}{f(x)}$ ، فإنّ $g'(4)$ هي:",
  [O(r'\frac{1}{9}', R(1, 9)), O(r'-\frac{1}{9}', -R(1, 9)), O(r'-\frac{1}{3}', -R(1, 3)), O(r'\frac{1}{3}', R(1, 3))],
  r"$g'(x)=\dfrac{f'(x)}{(f(x))^2}$ ، ومن الشكل: $f(4)=-3$ ، و $f'(4)=1$ (ميل القطعة من $(2,-5)$ إلى $(6,-1)$)" "\n"
  r"$g'(4)=\dfrac{1}{(-3)^2}=\frac19$",
  truth=lambda: (lambda fv, fs: fs(4)/fv(4)**2)(*pw(F12Q12)),
  figure=figure('f12q12', fig_one(F12Q12, (0, 7), (-5, 3), (2.5, -2.4)), 3.6, 3.4), tag='المشتقة من التمثيل البياني'),
# [8f6] 2026r #9: dy/dx of log(x^2 - 6x), base 10 unwritten, domain x > 6 given (published: log(3x^2 + 2x), log(x^3 + 3x), log(4x - x^3));
# options = list (ln 10 in the denominator, in the numerator, missing; the fraction upside down)
Q('f12q13', U3[3], 'easy',
  r"إذا كان: $y=\log(x^{2}-6x)\ ,\ x>6$ ، فإنّ $\dfrac{dy}{dx}$ هي:",
  [O(r'\frac{2x-6}{(x^{2}-6x)\ln 10}', (2*x-6)/((x**2-6*x)*log(10))), O(r'\frac{(2x-6)\ln 10}{x^{2}-6x}', (2*x-6)*log(10)/(x**2-6*x)),
   O(r'\frac{2x-6}{x^{2}-6x}', (2*x-6)/(x**2-6*x)), O(r'\frac{x^{2}-6x}{2x-6}', (x**2-6*x)/(2*x-6))],
  r"$\log$ دون أساس مكتوب أساسه $10$: $\dfrac{d}{dx}\log u=\dfrac{u'}{u\ln10}$" "\n"
  r"$u=x^2-6x \Rightarrow u'=2x-6$ ، إذن $\dfrac{dy}{dx}=\dfrac{2x-6}{(x^2-6x)\ln10}$",
  truth=diff(log(x**2-6*x, 10), x), tag='مشتقة اللوغاريتم لأساس غير e'),
# [8h2] 2026r #6: h = (c - k f)^n from f(a), f'(a), here (12 - 5f)^3 at x = 4 with f'(4) negative (the model's (1 - 3f)^3 gives 36; published: (3 - 2f)^4, (5 - 2f)^3, (4 - 3f)^5, all at x = 2);
# options = the inner factor -5 kept or lost x sign, as the model
Q('f12q14', U3[3], 'easy',
  r"إذا كان: $h(x)=\big(12-5f(x)\big)^{3}$ ، وكان: $f(4)=2$ ، $f'(4)=-1$ ، فإنّ $h'(4)$ هي:",
  [O('60', 60), O('-60', -60), O('-12', -12), O('12', 12)],
  r"$h'(x)=3\big(12-5f(x)\big)^2\cdot\big(-5f'(x)\big)$" "\n"
  r"$h'(4)=3(12-10)^2\cdot(-5)(-1)=3(4)(5)=60$",
  truth=diff((12-5*s)**3, s).subs(s, 2)*(-1), tag='قاعدة السلسلة من قيم معطاة'),
# [8a] 2023 #1: f'(x) of e^(root), here e^(cbrt(x^5)) = e^(x^(5/3)) (the model has the cube root of x; published: sqrt(x^3), cbrt(x^2), the fourth root);
# options = coefficient 5/3 vs 3/5 x the root in the numerator vs the denominator (exponent 2/3 written -2/3)
Q('f12q15', U3[3], 'easy',
  F(r"إذا كان: $f(x)=«0»\ ,\ x>0$ ، فإنّ $f'(x)$ هي:", (r'e^{\sqrt[3]{x^{5}}}', exp(x**R(5, 3)))),
  [O(r'\frac{5\sqrt[3]{x^{2}}}{3}e^{\sqrt[3]{x^{5}}}', R(5, 3)*x**R(2, 3)*exp(x**R(5, 3))), O(r'\frac{3\sqrt[3]{x^{2}}}{5}e^{\sqrt[3]{x^{5}}}', R(3, 5)*x**R(2, 3)*exp(x**R(5, 3))),
   O(r'\frac{5}{3\sqrt[3]{x^{2}}}e^{\sqrt[3]{x^{5}}}', R(5, 3)*x**R(-2, 3)*exp(x**R(5, 3))), O(r'\frac{3}{5\sqrt[3]{x^{2}}}e^{\sqrt[3]{x^{5}}}', R(3, 5)*x**R(-2, 3)*exp(x**R(5, 3)))],
  r"$\sqrt[3]{x^5}=x^{\frac53} \Rightarrow \left(x^{\frac53}\right)'=\frac53x^{\frac23}=\frac53\sqrt[3]{x^2}$" "\n"
  r"$f'(x)=e^{\sqrt[3]{x^5}}\cdot\dfrac{5\sqrt[3]{x^2}}{3}$",
  truth=Dx(exp(x**R(5, 3))), tag='مشتقة الاقتران الأسي'),
# [n25-17] NEW idea (not in papers 1-10; first form f25q17): logarithmic differentiation of a QUOTIENT with fixed exponents, the log laws first;
# here an exponential over a power of a linear, y = e^(3x)/(2x + 1)^4: ln y = 3x - 4 ln(2x + 1) (ln e^(3x) = 3x), so d/dx(ln y) = 3 - 8/(2x + 1)
# (f25q17: (2x - 1)^3 / sqrt(x^2 + 3), two powers); source: as f25q17 (the 2008 book's logarithmic differentiation of products and quotients);
# template 2023 #10 (d/dx(ln y) asked): options = the chain factor 2 of (2x + 1) kept or lost x the minus of the quotient's log kept or turned
# into a plus
Q('f12q16', U3[4], 'easy',
  F(r"إذا كان: $y=«0»\ ,\ x>-\frac{1}{2}$ ، فإنّ $\dfrac{d}{dx}(\ln y)$ هي:", (r'\frac{e^{3x}}{(2x+1)^{4}}', exp(3*x)/(2*x+1)**4)),
  [O(r'3-\frac{8}{2x+1}', 3-8/(2*x+1)), O(r'3+\frac{8}{2x+1}', 3+8/(2*x+1)),
   O(r'3-\frac{4}{2x+1}', 3-4/(2*x+1)), O(r'3+\frac{4}{2x+1}', 3+4/(2*x+1))],
  r"$\ln y=\ln e^{3x}-\ln(2x+1)^4=3x-4\ln(2x+1)$" "\n"
  r"$\dfrac{d}{dx}(\ln y)=3-4\cdot\dfrac{2}{2x+1}=3-\dfrac{8}{2x+1}$",
  truth=Dx(log(exp(3*x)/(2*x+1)**4)), tag='الاشتقاق اللوغاريتمي'),
# [l4b] E (expected; WB u3-l4 #2), template 2026 #16: xy = cos(x + y) at (0, pi/2) (published: xy = sin(y - x) at (0, pi), xy = sin(x + 2y) at (pi, 0));
# options = sign of (cos)' (-sin vs +sin) x inner derivative (1 + y') vs y' alone
Q('f12q17', U3[4], 'medium',
  F(r"إذا كان: $«0»=«1»$ ، فإنّ $\dfrac{dy}{dx}$ عند النقطة $\left(0,\,\frac{\pi}{2}\right)$ هي:", (r'xy', x*y), (r'\cos(x+y)', cos(x+y))),
  [O(r'-1-\frac{\pi}{2}', -1-pi/2), O(r'\frac{\pi}{2}-1', pi/2-1), O(r'-\frac{\pi}{2}', -pi/2), O(r'\frac{\pi}{2}', pi/2)],
  r"$y+x\dfrac{dy}{dx}=-\sin(x+y)\left(1+\dfrac{dy}{dx}\right)$" "\n"
  r"عند $\left(0,\frac{\pi}{2}\right)$: $\frac{\pi}{2}=-\sin\frac{\pi}{2}\left(1+\dfrac{dy}{dx}\right)=-1-\dfrac{dy}{dx} \Rightarrow \dfrac{dy}{dx}=-1-\frac{\pi}{2}$",
  truth=imp(x*y-cos(x+y), (0, pi/2)), tag='الاشتقاق الضمني عند نقطة'),
# [10g] 2024 #12: cube whose side grows at a constant rate from a given length, dV/dt after a given time (update the side first); new context: a sponge
# cube swelling in water (published: a heated metal cube, a salt crystal); options = side 10 vs 7 (time added instead of rate x time) x factor dx/dt kept/dropped
Q('f12q18', U3[5], 'easy',
  r"قطعة إسفنج على شكل مكعب طول ضلعها $4\ \text{cm}$ ، وُضعت في الماء فبدأت تنتفخ بحيث يزداد طول ضلعها بمعدّل $2\ \text{cm/min}$ ، وظلّت محافظة على شكلها، فإنّ معدّل تغيّر حجمها بعد $3\ \text{min}$ من وضعها في الماء هو:",
  [O('600', 600, units='cm^3/min'), O('294', 294, units='cm^3/min'), O('300', 300, units='cm^3/min'), O('147', 147, units='cm^3/min')],
  r"طول الضلع بعد $3\ \text{min}$: $x=4+2(3)=10\ \text{cm}$" "\n"
  r"$V=x^3 \Rightarrow \dfrac{dV}{dt}=3x^2\dfrac{dx}{dt}=3(100)(2)=600\ \text{cm}^3\text{/min}$",
  truth=diff(s**3, s).subs(s, 4+2*3)*2, tag='معدلات مرتبطة: مكعب'),
# ---------------- unit 4
# [l1c] E (expected; WB u4-l1 #27-28), template 2026 #19: trig form of a NEGATIVE REAL number, z = -6 (published: the pure imaginary -7i);
# options = axis (real: pi vs 0; imaginary: +-pi/2) x sign
Q('f12q19', U4[1], 'easy',
  r"الصورة المثلثية للعدد المركّب $z=-6$ هي:",
  [O(trig('6', r'\pi'), -6), O(trig('6', '0'), 6), O(trig('6', r'\frac{\pi}{2}'), 6*I), O(trig('6', r'-\frac{\pi}{2}'), -6*I)],
  r"$|z|=6$ ، والنقطة $(-6,0)$ على الجزء السالب من المحور الحقيقي، إذن $\text{Arg}(z)=\pi$" "\n"
  r"$z=6\left(\cos\pi+i\sin\pi\right)$",
  truth=Abs(-6)*(cos(arg(-6))+I*sin(arg(-6))), tag='كتابة العدد بالصورة المثلثية', lead=NOTE_I(19, 25)),
# [l1d] E (expected; WB u4-l1 #24), template 2024s #21 (|z| and an Arg interval) with labelled points on a grid as 2024s #19: which point is the number,
# here |z| = 5 in the 3rd quadrant (published: the 2nd quadrant, other points); options = the points (modulus 5 in the 4th and 2nd quadrants: the sign of
# the interval or of the real part misread; the right quadrant with |x| + |y| = 5, the parts added instead of their squares)
IndexQ('f12q20', U4[1], 'medium',
  r"يُبيّن الشكل الآتي النقاط $A,\ B,\ C,\ D$ في المستوى المركّب. أيُّ النقاط الآتية تُمثِّل العدد المركّب $z$ الذي فيه: $|z|=5$ ، و $-\pi<\text{Arg}(z)<-\frac{\pi}{2}$ ؟",
  [T(r'النقطة $B$', PT12_20['B']), T(r'النقطة $A$', PT12_20['A']), T(r'النقطة $C$', PT12_20['C']), T(r'النقطة $D$', PT12_20['D'])],
  r"السعة بين $-\pi$ و $-\frac{\pi}{2}$ تعني الربع الثالث، وفيه النقطتان $B=-3-4i$ و $C=-1-4i$" "\n"
  r"$|B|=\sqrt{9+16}=5$ ، $|C|=\sqrt{1+16}=\sqrt{17}$ ، إذن النقطة $B$",
  truth=lambda vals: only(vals, lambda v_: Abs(v_) == 5 and -P < arg(v_) < -P/2),
  figure=figure('f12q20', fig_pts12(PT12_20, 5), 3.2, 3.2), tag='تحديد نقطة بمعلومية المقياس والسعة'),
# [12F] 2026 #20-21 (z + iw + k, one operation per item): first item of the shared stem, 3z - w (form 6 of the ten pairs, use 6); options = real part
# (-(-1) taken as -1: 10 vs 8) x imaginary part (the minus not distributed on i: 8 vs 10); the both-slips option is 3z + w
Q('f12q21', U4[2], 'easy',
  r"ناتج $3z-w$ هو:",
  [O('10+8i', 10+8*I), O('8+8i', 8+8*I), O('10+10i', 10+10*I), O('8+10i', 8+10*I)],
  r"$3z=9+9i$ ، و $-w=1-i$" "\n" r"$3z-w=9+9i+1-i=10+8i$",
  truth=expand(3*(3+3*I)-(-1+I)), tag='العمليات على الأعداد المركبة (نص مشترك)', lead=shared(r"إذا كان: $z=3+3i$ ، $w=-1+i$", 21, 22)),
# [12F] 2026 #21 / 2025 #22 (a quotient in standard form): second item of the shared stem, 1/w + z/|w|^2 = (conj(w) + z)/|w|^2 (form 6);
# options = real part x imaginary part of the conjugate used in 1/w: conj(w) = -1 - i, w kept (-1 + i), both signs flipped (1 - i), the real part's sign flipped (1 + i)
Q('f12q22', U4[2], 'medium',
  r"ناتج $\dfrac{1}{w}+\dfrac{z}{|w|^{2}}$ بالصورة القياسية هو:",
  [O('1+i', 1+I), O('1+2i', 1+2*I), O('2+i', 2+I), O('2+2i', 2+2*I)],
  r"$|w|^2=(-1)^2+1^2=2$ ، و $\dfrac1w=\dfrac{\bar w}{|w|^2}=\dfrac{-1-i}{2}$" "\n"
  r"$\dfrac1w+\dfrac{z}{|w|^2}=\dfrac{-1-i+3+3i}{2}=\dfrac{2+2i}{2}=1+i$",
  truth=expand(simplify(1/(-1+I)+(3+3*I)/Abs(-1+I)**2)), tag='العمليات على الأعداد المركبة (نص مشترك)'),
# [12i] 2025s #19: (a + bi)/(ki), division by a pure imaginary number, here (6 + 9i)/(3i) (published: (10 - 4i)/(-2i), (z + w)/(2i), z/w);
# options = sign of the real part x sign of the imaginary part (3i^2 = -3 taken as 3 in the denominator; 9i^2 = +9 in the numerator; both)
Q('f12q23', U4[2], 'easy',
  r"ناتج $\dfrac{6+9i}{3i}$ بالصورة القياسية هو:",
  [O('3-2i', 3-2*I), O('-3+2i', -3+2*I), O('-3-2i', -3-2*I), O('3+2i', 3+2*I)],
  r"$\dfrac{6+9i}{3i}\cdot\dfrac{i}{i}=\dfrac{6i+9i^2}{3i^2}$" "\n" r"$\dfrac{-9+6i}{-3}=3-2i$",
  truth=expand(simplify((6+9*I)/(3*I))), tag='قسمة عدد مركب على عدد تخيلي'),
# [l2f] E (expected; WB u4-l2 #10-13), template 2023 #22: z in standard form (4th quadrant), |w| and Arg(w) given -> Arg(zw) (published: z in the 2nd quadrant,
# Arg(w) negative); options = Arg z (-pi/6 vs the reference angle pi/6) x arguments added vs subtracted
Q('f12q24', U4[2], 'medium',
  r"إذا كان: $z=\sqrt{3}-i$ ، وكان: $|w|=3$ ، $\text{Arg}(w)=\frac{3\pi}{4}$ ، فإنّ $\text{Arg}(zw)$ هي:",
  [O(r'\frac{7\pi}{12}', 7*P/12), O(r'\frac{11\pi}{12}', 11*P/12), O(r'-\frac{11\pi}{12}', -11*P/12), O(r'-\frac{7\pi}{12}', -7*P/12)],
  r"$z$ في الربع الرابع، وزاوية الإسناد $\tan\theta=\frac{1}{\sqrt3} \Rightarrow \theta=\frac{\pi}{6}$ ، فـ $\text{Arg}(z)=-\frac{\pi}{6}$" "\n"
  r"$\text{Arg}(zw)=-\frac{\pi}{6}+\frac{3\pi}{4}=\frac{7\pi}{12}$",
  truth=arg(expand((sqrt(3)-I)*3*(cos(3*P/4)+I*sin(3*P/4)))), tag='الضرب والقسمة بالصورة المثلثية'),
# [l3b] E (expected; WB u4-l3 #1), template 2023 #25 (locus): |z + 5| - 2 = 4 is a circle of radius 6 once the 2 is moved, centre on the REAL axis
# (published: |z + 4i| - 2 = 5); options = centre sign x radius 6 vs the printed 4
IndexQ('f12q25', U4[3], 'easy',
  r"المحل الهندسي للنقاط التي تُمثّل العدد المركّب $z$ الذي يُحقّق المعادلة: $|z+5|-2=4$ هو:",
  [circ12(-5, 6), circ12(5, 6), circ12(-5, 4), circ12(5, 4)],
  r"$|z+5|-2=4 \Rightarrow |z+5|=6$" "\n" r"$|z-(-5)|=6$: دائرة مركزها $(-5,0)$ ونصف قطرها $6$",
  truth=lambda vals: only(vals, lambda v_: all(same(Abs(v_[0]+v_[1]*exp(I*t_)+5)-2, 4) for t_ in (0, 1, 2, P/2))), tag='المحل الهندسي: الدائرة'),
]
