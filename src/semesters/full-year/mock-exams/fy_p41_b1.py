"""Full-year mock paper 41, items 26-37 (unit 5); imported by mock_fy.py. Papers 41 and 42 ask only ideas that no item of the site asked
before them. The comment above each item starts with its [code]: GAP book = the 2008 student book (S2, with the page), GAP ministry = a past
ministry paper (2017-2026, essays included; m + number = a scanned 2017-2020 paper). Numbers and functions are never those of the source."""
from s2_helpers import *
from u5_helpers import ode_gen_ok
from fy_helpers import *

F41Q27 = x**2*log(x)                               # f41q27: the integral of M(x) - 2x
F41Q29 = -R(21, 32)*(x - 1)*(5 - x)                # f41q29: below the axis on [1, 5], area 7
a41_ = Symbol('a', positive=True)                  # f41q36


def twice41(F_):
    """f(x) when M is an antiderivative of f and the integral of (M(x) - 2x) is F_ (f41q27)"""
    return diff(diff(F_, x) + 2*x, x)


def fig_under41(fig, ax):
    bare_area([(F41Q29, '#1f5fbf')], [(Integer(0), F41Q29, 1, 5)], (-0.7, 6.3), (-3.6, 2.6), labels=[(4.45, 1.55, '$f(x)$', '#1f5fbf')])(fig, ax)
    ax.text(1.28, 0.18, '$1$', ha='center', fontsize=11); ax.text(4.72, 0.18, '$5$', ha='center', fontsize=11)
    ax.text(3, -1.45, '$7$', ha='center', fontsize=12)


B41_1 = [
# ---------------- unit 5
# [gap o10] GAP ministry: a sum (difference) of cubes in e^x divided by its quadratic factor (2022 #13: (e^(3x) - 8)/(...)); here a SUM of cubes and a
# definite integral. Site before: no cube identity with e^x. Options = sign of the linear factor x the lower limit e^0 = 1 ignored
Q('f41q26', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\ln 2}«0»\,dx$ هي:", (r'\frac{e^{3x}+27}{e^{2x}-3e^{x}+9}', (exp(3*x)+27)/(exp(2*x)-3*exp(x)+9))),
  [O(r'1+3\ln 2', 1+3*log(2)), O(r'1-3\ln 2', 1-3*log(2)), O(r'2+3\ln 2', 2+3*log(2)), O(r'2-3\ln 2', 2-3*log(2))],
  r"مجموع مكعبين: $e^{3x}+27=(e^x+3)(e^{2x}-3e^x+9)$ ، فالمقدار يساوي $e^x+3$" "\n"
  r"$\Big[e^x+3x\Big]_0^{\ln2}=(2+3\ln2)-(1+0)=1+3\ln2$",
  truth=lambda: ig(expand((exp(x)+3)), (x, 0, log(2))) if same((exp(x)+3)*(exp(2*x)-3*exp(x)+9), exp(3*x)+27) else None, tag='تكامل كسر فيه مجموع مكعبين'),
# [gap o2] GAP ministry: M is an antiderivative of f and an integral that contains M is given, so the equation is differentiated TWICE; 2021 #1,
# 2021s #2, 2022 #1, 2023o #1, m1434 Q1a, m5989 #34. Site before: f from its own integral, one derivative only (f1q30, f30q26, f32q28).
# Options = f(1) or M(1) x sign of the 2x moved to the other side
Q('f41q27', U5[1], 'hard',
  F(r"إذا كان $M(x)$ اقترانًا أصليًّا للاقتران المتصل $f(x)$ ، وكان: $\displaystyle\int\big(M(x)-2x\big)\,dx=«0»+C\ ,\ x>0$ ، فإنّ $f(1)$ تساوي:", (r'x^{2}\ln x', F41Q27)),
  [O('5', 5), O('3', 3), O('1', 1), O('-1', -1)],
  r"باشتقاق الطرفين: $M(x)-2x=2x\ln x+x \Rightarrow M(x)=2x\ln x+3x$" "\n"
  r"$f(x)=M'(x)=2\ln x+2+3=2\ln x+5$ ، إذن $f(1)=5$",
  truth=lambda: twice41(F41Q27).subs(x, 1), tag='الاقتران الأصلي داخل تكامل: اشتقاق مرتين'),
# [gap o3] GAP ministry: two antiderivatives of ONE function differ by a constant, found from a definite integral of their difference; 2022 #2, 2022s #2,
# m3665 Q3b3, m4248 Q3b3, m5989 #33. Site before: no item with two antiderivatives. Options = M - H for H - M x the integral 12 taken as the constant
Q('f41q28', U5[1], 'medium',
  r"إذا كان $M(x)$ و $H(x)$ اقترانين أصليين للاقتران المتصل $f(x)$ ، وكان: $\displaystyle\int_{1}^{5}\big(M(x)-H(x)\big)\,dx=12$ ، فإنّ قيمة: $\displaystyle\int_{0}^{4}\big(x+H(x)-M(x)\big)\,dx$ هي:",
  [O('-4', -4), O('20', 20), O('-40', -40), O('56', 56)],
  r"الفرق بين اقترانين أصليين للاقتران نفسه ثابت: $M(x)-H(x)=k$ ، و $\displaystyle\int_1^5k\,dx=4k=12 \Rightarrow k=3$" "\n"
  r"$\displaystyle\int_0^4(x-3)\,dx=\Big[\frac{x^2}{2}-3x\Big]_0^4=8-12=-4$",
  truth=lambda: (lambda k_: ig(x-k_, (x, 0, 4)))(solve(ig(a41_, (x, 1, 5))-12, a41_)[0]), tag='الفرق بين اقترانين أصليين ثابت'),
# [gap o6] GAP ministry: the figure gives the AREA of a region below the axis, so the integral of f is its negative; then the integral of 3 - 2f;
# 2021s #16, 2022s #3, 2023o #8, m3609 Q3b3. Site before: areas asked from formulas. Options = area taken as the integral x the factor 2 lost
Q('f41q29', U5[1], 'medium',
  r"يُبيّن الشكل الآتي منحنى الاقتران $f(x)$. إذا كانت مساحة المنطقة المُظلَّلة المحصورة بين منحنى الاقتران والمحور $x$ تساوي $7$ وحدات مربّعة، فإنّ قيمة: $\displaystyle\int_{1}^{5}\big(3-2f(x)\big)\,dx$ هي:",
  [O('26', 26), O('-2', -2), O('19', 19), O('5', 5)],
  r"المنطقة تحت المحور $x$ ، إذن $\displaystyle\int_1^5f(x)\,dx=-7$" "\n"
  r"$\displaystyle\int_1^5\big(3-2f(x)\big)dx=3(5-1)-2(-7)=12+14=26$",
  truth=lambda: ig(3-2*F41Q29, (x, 1, 5)), figure=figure('f41q29', fig_under41, 3.8, 3.0), tag='التكامل المحدود من مساحة تحت المحور'),
# [gap o13] GAP ministry: a vertical throw from an unknown height: integrate the velocity, fix the constant with the height at t = 2, then the greatest height
# where v = 0; 2022 essay. Site before: no vertical throw in unit 5. Options = constant forgotten, 55 taken as the start, start height given
Q('f41q30', U5[1], 'medium',
  r"قُذِف جسم رأسيًّا إلى الأعلى من سطح بناية، فكانت سرعته المتجهة بعد $t$ ثانية: $v(t)=30-10t$ بالمتر لكل ثانية. إذا كان ارتفاع الجسم عن سطح الأرض بعد ثانيتين من قذفه $55\ \text{m}$ ، فإنّ أقصى ارتفاع يصل إليه الجسم عن سطح الأرض هو:",
  [O('60', 60, units='m'), O('45', 45, units='m'), O('100', 100, units='m'), O('15', 15, units='m')],
  r"$s(t)=\displaystyle\int(30-10t)\,dt=30t-5t^2+C$ ، و $s(2)=60-20+C=55 \Rightarrow C=15$" "\n"
  r"أقصى ارتفاع عندما $v(t)=0 \Rightarrow t=3$: $s(3)=90-45+15=60\ \text{m}$",
  truth=lambda: (lambda s_: (s_ + 55 - s_.subs(t, 2)).subs(t, solve(diff(s_, t), t)[0]))(ig(30-10*t, t)), tag='الحركة: أقصى ارتفاع لجسم مقذوف'),
# [gap o9] GAP ministry: |x| inside a quotient on an interval of negative x: remove the absolute value by the sign, then the f'/f form; 2022 #11,
# 2022s #13. Site before: |x| only in polynomials and distances. Options = sign of x x the half of the f'/f form
Q('f41q31', U5[2], 'medium',
  r"قيمة: $\displaystyle\int_{-2}^{0}\frac{|x|}{x^{2}+2}\,dx$ هي:",
  [O(r'\frac{1}{2}\ln 3', log(3)/2), O(r'-\frac{1}{2}\ln 3', -log(3)/2), O(r'\ln 3', log(3)), O(r'-\ln 3', -log(3))],
  r"في الفترة $[-2,\,0]$: $|x|=-x$ ، فالتكامل $\displaystyle-\frac12\int_{-2}^{0}\frac{2x}{x^2+2}\,dx=-\frac12\Big[\ln(x^2+2)\Big]_{-2}^{0}$" "\n"
  r"$-\frac12(\ln2-\ln6)=\frac12\ln3$",
  truth=lambda: ig(-x/(x**2+2), (x, -2, 0)), tag='تكامل بالتعويض مع القيمة المطلقة'),
# [gap u5-l2-a] GAP book: u = 1 + sin x leaves a second sin x that must be written u - 1; S2 p. 104 unit test 23, p. 44 ex 46; also a 2023 essay.
# Site before: sin 2x items with nothing left over. Options = u + 1 for u - 1 x the 2 of sin 2x forgotten
Q('f41q32', U5[2], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{2}}«0»\,dx$ هي:", (r'\frac{\sin 2x}{1+\sin x}', sin(2*x)/(1+sin(x)))),
  [O(r'2-2\ln 2', 2-2*log(2)), O(r'2+2\ln 2', 2+2*log(2)), O(r'1-\ln 2', 1-log(2)), O(r'1+\ln 2', 1+log(2))],
  r"$u=1+\sin x$ ، $du=\cos x\,dx$ ، و $\sin2x=2\sin x\cos x$ ، و $\sin x=u-1$ ، والحدود من $1$ إلى $2$" "\n"
  r"$\displaystyle\int_1^2\frac{2(u-1)}{u}\,du=\Big[2u-2\ln u\Big]_1^2=2-2\ln2$",
  truth=lambda: (lambda u_: ig(2*(u_-1)/u_, (u_, 1, 2)))(Symbol('u_', positive=True)), tag='تكامل بالتعويض مع الاقترانات المثلثية'),
# [gap ES-5.3-a] GAP ministry: 1 + tan^2 used in the DENOMINATOR to make a difference of squares, u = tan x, then partial fractions; essay 2024s(supp.) Q2a1,
# m1434 Q3a2, m4248 Q1a2. Site before: denominators with sec^2 that collapse to 1. Options = the two logarithms exchanged x 1/2 for 1/4
Q('f41q33', U5[3], 'hard',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{\sec^{2}x}{5-\sec^{2}x}', sec(x)**2/(5-sec(x)**2))),
  [A(r'\frac{1}{4}\ln\left|\frac{2+\tan x}{2-\tan x}\right|+C', log((2+tan(x))/(2-tan(x)))/4), A(r'\frac{1}{4}\ln\left|\frac{2-\tan x}{2+\tan x}\right|+C', log((2-tan(x))/(2+tan(x)))/4),
   A(r'\frac{1}{2}\ln\left|\frac{2+\tan x}{2-\tan x}\right|+C', log((2+tan(x))/(2-tan(x)))/2), A(r'\frac{1}{2}\ln\left|\frac{2-\tan x}{2+\tan x}\right|+C', log((2-tan(x))/(2+tan(x)))/2)],
  r"$5-\sec^2x=5-(1+\tan^2x)=4-\tan^2x$ ، وبالتعويض $u=\tan x$: $\displaystyle\int\frac{du}{4-u^2}$" "\n"
  r"$\dfrac{1}{(2-u)(2+u)}=\dfrac14\left(\dfrac{1}{2-u}+\dfrac{1}{2+u}\right)$ ، والناتج $\dfrac14\ln\left|\dfrac{2+\tan x}{2-\tan x}\right|+C$",
  truth=sec(x)**2/(5-sec(x)**2), tag='كسور جزئية بعد متطابقة مثلثية'),
# [gap ES-5.4-a] GAP ministry: parts with dv = dx/(2x + 1)^2, because the derivative of x e^(2x) contains the same bracket and cancels it; essay 2024s
# Q3a, 2023 supplementary (old), m3609 Q1a2. Site before: no quotient with a squared bracket by parts. Options = F(0) added x the 1/2 of v lost
Q('f41q34', U5[4], 'hard',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'\frac{xe^{2x}}{(2x+1)^{2}}', x*exp(2*x)/(2*x+1)**2)),
  [O(r'\frac{e^{2}}{12}-\frac{1}{4}', E**2/12-R(1, 4)), O(r'\frac{e^{2}}{12}+\frac{1}{4}', E**2/12+R(1, 4)),
   O(r'\frac{e^{2}}{6}-\frac{1}{2}', E**2/6-R(1, 2)), O(r'\frac{e^{2}}{6}+\frac{1}{2}', E**2/6+R(1, 2))],
  r"$u=xe^{2x}$ ، $dv=(2x+1)^{-2}dx$: $du=e^{2x}(1+2x)\,dx$ ، $v=-\dfrac{1}{2(2x+1)}$" "\n"
  r"$\displaystyle\Big[-\frac{xe^{2x}}{2(2x+1)}\Big]_0^1+\frac12\int_0^1e^{2x}dx=-\frac{e^2}{6}+\frac{e^2-1}{4}=\frac{e^2}{12}-\frac14$",
  truth=lambda: (lambda F_: F_.subs(x, 1)-F_.subs(x, 0) if same(diff(F_, x), x*exp(2*x)/(2*x+1)**2) else None)(-x*exp(2*x)/(2*(2*x+1))+exp(2*x)/4),
  tag='تكامل بالأجزاء: اختيار مقلوب مربع المقام'),
# [gap o12] GAP ministry: a region bounded by THREE curves, so the upper boundary changes and two integrals are needed; essays 2022, 2022s, 2023o,
# 2023 supplementary (old), m1434, m4245, m4244, m4248. Site before: two curves, or two curves with the x-axis. Options = the lower line x/2 left out of one integral or
# of both, or only the second part counted
Q('f41q35', U5[5], 'hard',
  r"يُبيّن الشكل الآتي المنطقة المُظلَّلة المحصورة في الربع الأول بين المستقيمين: $y=2x\ ,\ y=\frac{x}{2}$ ومنحنى الاقتران: $y=\frac{2}{x}$. مساحة هذه المنطقة بالوحدات المربّعة هي:",
  [O(r'2\ln 2', 2*log(2)), O(r'2\ln 2+\frac{3}{4}', 2*log(2)+R(3, 4)), O(r'2\ln 2-\frac{3}{4}', 2*log(2)-R(3, 4)), O(r'2\ln 2+1', 2*log(2)+1)],
  r"$2x=\frac2x \Rightarrow x=1$ ، و $\frac x2=\frac2x \Rightarrow x=2$" "\n"
  r"$\displaystyle A=\int_0^1\left(2x-\frac x2\right)dx+\int_1^2\left(\frac2x-\frac x2\right)dx=\frac34+2\ln2-\frac34=2\ln2$",
  truth=lambda: ig(2*x-x/2, (x, 0, 1))+ig(2/x-x/2, (x, 1, 2)),
  figure=figure('f41q35', bare_area([(2*x, '#1f5fbf'), (x/2, '#2e8b57'), (Piecewise((2/x, x > 0.2), (100, True)), '#d04a1a')], [(2*x, x/2, 0, 1.004), (2/x, x/2, 1, 2)],
    (-0.5, 3.9), (-0.5, 3.6), labels=[(1.9, 3.15, '$y=2x$', '#1f5fbf'), (3.0, 1.85, '$y=\\frac{x}{2}$', '#2e8b57'), (3.0, 0.9, '$y=\\frac{2}{x}$', '#d04a1a')]), 3.8, 3.2),
  tag='مساحة منطقة يحدّها ثلاثة منحنيات'),
# [gap ES-5.5-a] GAP ministry: the constant a inside one of the two curves is also the upper limit; the VOLUME is given and a is asked; essay 2024s Q3b.
# Site before: an unknown only in the vertical line x = k (f13q36, f24q36, f33q36). Options = (ax - x^2)^2 for the washer x stopped at a^5
Q('f41q36', U5[5], 'hard',
  r"إذا كان حجم المُجسَّم الناتج من دوران المنطقة المحصورة بين منحنيي الاقترانين: $f(x)=ax\ ,\ g(x)=x^{2}$ ، حيث $a>0$ ، حول المحور $x$ يساوي $\frac{64\pi}{15}$ وحدة مكعبة، فإنّ قيمة الثابت $a$ هي:",
  [O('2', 2), O(r'2\sqrt[5]{4}', 2*4**R(1, 5)), O('32', 32), O('128', 128)],
  r"$ax=x^2 \Rightarrow x=0\ ,\ x=a$ ، و $V=\pi\displaystyle\int_0^a\left(a^2x^2-x^4\right)dx=\pi\left(\frac{a^5}{3}-\frac{a^5}{5}\right)=\frac{2\pi a^5}{15}$" "\n"
  r"$\dfrac{2\pi a^5}{15}=\dfrac{64\pi}{15} \Rightarrow a^5=32 \Rightarrow a=2$",
  truth=lambda: [s_ for s_ in solve(ig(a41_**2*x**2-x**4, (x, 0, a41_))-R(64, 15), a41_) if s_.is_positive][0], tag='الحجوم الدورانية: ثابت في قاعدة الاقتران'),
# [gap o24] GAP ministry: a differential form with dy on BOTH sides: collect the dy terms, then an identity separates the variables; 2023o essay, m3609 Q1b3,
# m3665 Q2a3, m5989 #50. Site before: dy/dx always given. Options = sign of the power reduction, 1/csc^2 read as csc^2 (then -cot or cot)
IndexQ('f41q37', U5[6], 'hard',
  r"الحلّ العامّ للمعادلة التفاضلية: $dy-dx=y\,dx-\cot^{2}x\,dy$ هو:",
  [O(r'\ln\left|y+1\right|=\frac{x}{2}-\frac{1}{4}\sin 2x+C', log(y+1)-x/2+sin(2*x)/4-Cc, 'rel'),
   O(r'\ln\left|y+1\right|=\frac{x}{2}+\frac{1}{4}\sin 2x+C', log(y+1)-x/2-sin(2*x)/4-Cc, 'rel'),
   O(r'\ln\left|y+1\right|=-\cot x+C', log(y+1)+cot(x)-Cc, 'rel'), O(r'\ln\left|y+1\right|=\cot x+C', log(y+1)-cot(x)-Cc, 'rel')],
  r"$(1+\cot^2x)\,dy=(y+1)\,dx \Rightarrow \csc^2x\,dy=(y+1)\,dx \Rightarrow \dfrac{dy}{y+1}=\sin^2x\,dx$" "\n"
  r"$\ln|y+1|=\displaystyle\int\frac{1-\cos2x}{2}\,dx=\frac x2-\frac14\sin2x+C$",
  truth=lambda vals: only(vals, lambda F_: ode_gen_ok(F_, (y+1)/(1+cot(x)**2))), tag='المعادلات التفاضلية: جمع حدود التفاضل نفسه'),
]
