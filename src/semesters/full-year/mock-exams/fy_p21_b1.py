"""Full-year mock paper 21, items 26-37 (unit 5); imported by mock_fy.py. The comment above each item starts with its
[code] and names its model: 2026 = the 2008-generation paper (items 26-50); 2026r = repeaters paper 2; 2023-2025 = paper 2
(s = supplementary); E = expected (a 2008-book skill the ministry has not asked yet), written with a ministry template and no
harder than the ministry items of its lesson; NEW = an idea no item of papers 1-20 uses."""
from s2_helpers import *
from fy_helpers import *

ap21b = Symbol('a', positive=True)
sp21b = Symbol('s', positive=True)

B21_1 = [
# ---------------- unit 5
# [g1] 2026r #4: 6/(2x + 2) on [0, 1] -> 3 ln 2 (the lower limit gives ln 2, not ln 1 = 0); published: 6/(2x + 5),
# 10/(5x + 3), 8/(2x - 1), 12/(3x + 3), all with a POSITIVE coefficient of x; here a negative chain factor, 6/(9 - 3x) on
# [0, 2] (the lower limit gives ln 9, the upper ln 3, and the value comes out positive only through the -1/3) -> 2 ln 3;
# options = 2x2 grid: the sign of the chain factor -3 kept or lost x divided by it (2) or multiplied by it (18)
Q('f21q26', U5[1], 'easy',
  F(r"قيمة: $\displaystyle\int_{0}^{2}«0»\,dx$ هي:", (r'\frac{6}{9-3x}', 6/(9 - 3*x))),
  [O(r'2\ln 3', 2*log(3)), O(r'-2\ln 3', -2*log(3)), O(r'18\ln 3', 18*log(3)), O(r'-18\ln 3', -18*log(3))],
  r"معامل $x$ في المقام $-3$: $\displaystyle\int\frac{6}{9-3x}\,dx=\frac{6}{-3}\ln|9-3x|=-2\ln|9-3x|+C$" "\n"
  r"$\displaystyle\int_0^2\frac{6}{9-3x}\,dx=\Big[-2\ln|9-3x|\Big]_0^2=-2\ln3+2\ln9=-2\ln3+4\ln3=2\ln3$",
  truth=num(Integral(6/(9 - 3*x), (x, 0, 2))), tag='التكامل المحدود: ناتج لوغاريتمي'),
# [t2] 2023 #2: the integral of 1/sin^2(3x) + pi; published: cos^2(x/2) - pi, cos^2 5x + pi, sin^2 2x + e, cos^2 4x - e,
# sin^2(x/4) + pi, sin^2(x/3), all with the constant e or pi and a unit fraction or an integer inside; here a non-unit
# fraction inside, 1/cos^2(3x/2) (dividing by 3/2 multiplies by 2/3; cot(2x/3) of f13q26 is another pattern), and the
# constant e^2; options = the grid of 2023 #2: tan vs -cot (the two basic integrals confused) x the constant integrated
# to e^2 x or left as e^2
Q('f21q27', U5[1], 'easy',
  F(r"ناتج: $\displaystyle\int\left(«0»\right)dx$ هو:", (r'\frac{1}{\cos^{2}\frac{3x}{2}}+e^{2}', 1/cos(3*x/2)**2 + E**2)),
  [A(r'\frac{2}{3}\tan\frac{3x}{2}+e^{2}x+C', R(2, 3)*tan(3*x/2) + E**2*x), A(r'\frac{2}{3}\tan\frac{3x}{2}+e^{2}+C', R(2, 3)*tan(3*x/2) + E**2),
   A(r'-\frac{2}{3}\cot\frac{3x}{2}+e^{2}x+C', -R(2, 3)*cot(3*x/2) + E**2*x), A(r'-\frac{2}{3}\cot\frac{3x}{2}+e^{2}+C', -R(2, 3)*cot(3*x/2) + E**2)],
  r"$\displaystyle\int\frac{1}{\cos^2\frac{3x}{2}}\,dx=\int\sec^2\frac{3x}{2}\,dx=\frac{\tan\frac{3x}{2}}{\frac32}=\frac23\tan\frac{3x}{2}$ ، و $e^2$ عدد ثابت: $\displaystyle\int e^2\,dx=e^2x$" "\n"
  r"الناتج: $\dfrac23\tan\dfrac{3x}{2}+e^2x+C$",
  truth=1/cos(3*x/2)**2 + E**2, tag='تكامل الاقترانات المثلثية'),
# [x6] 2025 #5: (e/2)^(2 - x) on [0, 2], ln(e/2) = 1 - ln 2; published: (e/2)^(2 - x), (e/3)^(1 - x), (5/e)^(2 - x),
# (6/e)^x; here the one combination still unused, the base e/k with the plain exponent x (no inner -1): (e/4)^x on
# [0, 1], ln(e/4) = 1 - ln 4 (a negative number, so the value is a quotient of two negatives); options = the model's grid:
# the sign (ln(e/4) taken as ln 4 - 1) x the lower-limit value (e/4)^0 = 1 subtracted or added
Q('f21q28', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{1}«0»\,dx$ هي:", (r'\left(\frac{e}{4}\right)^{x}', (E/4)**x)),
  [O(r'\frac{e-4}{4-4\ln 4}', (E - 4)/(4 - 4*log(4))), O(r'\frac{e-4}{4\ln 4-4}', (E - 4)/(4*log(4) - 4)),
   O(r'\frac{e+4}{4-4\ln 4}', (E + 4)/(4 - 4*log(4))), O(r'\frac{e+4}{4\ln 4-4}', (E + 4)/(4*log(4) - 4))],
  r"$\ln\dfrac e4=\ln e-\ln4=1-\ln4$ ، و $\displaystyle\int_0^1\left(\frac e4\right)^xdx=\left[\frac{(e/4)^x}{1-\ln4}\right]_0^1=\frac{\frac e4-1}{1-\ln4}$" "\n"
  r"وبضرب البسط والمقام في $4$: $\dfrac{e-4}{4-4\ln4}$",
  truth=ig((E/4)**x, (x, 0, 1)), tag='التكامل المحدود للاقتران الأسي'),
# [n21-29] NEW (not in papers 1-10; another form in f14q30): product-to-sum before integrating (sin A cos B = (1/2)(sin(A + B) + sin(A - B)));
# source: old-curriculum candidates (semester-2 ANALYSIS section 10, sources 3: product-to-sum) and the 2008 book u2-l2
# (product to sum); template 2026 #28 (an identity first, then a definite integral over a quarter or half period: the
# integral of sin^2 x on [0, pi]); here sin 3x cos x on [0, pi/2] -> (1/2)(sin 4x + sin 2x) -> 1/2; options = 2x2 grid:
# the 1/2 of the identity kept or lost x sin(A - B) right (sin 2x) or with the angles reversed (sin(x - 3x) = -sin 2x)
Q('f21q29', U5[1], 'medium',
  F(r"قيمة: $\displaystyle\int_{0}^{\frac{\pi}{2}}«0»\,dx$ هي:", (r'\sin 3x\cos x', sin(3*x)*cos(x))),
  [O(r'\frac{1}{2}', R(1, 2)), O('1', 1), O(r'-\frac{1}{2}', -R(1, 2)), O('-1', -1)],
  r"$\sin3x\cos x=\dfrac12\big(\sin(3x+x)+\sin(3x-x)\big)=\dfrac12(\sin4x+\sin2x)$" "\n"
  r"$\displaystyle\frac12\int_0^{\frac\pi2}(\sin4x+\sin2x)\,dx=\frac12\left[-\frac{\cos4x}{4}-\frac{\cos2x}{2}\right]_0^{\frac\pi2}=\frac12\left(\left(-\frac14+\frac12\right)-\left(-\frac14-\frac12\right)\right)=\frac12$",
  truth=num(Integral(sin(3*x)*cos(x), (x, 0, pi/2))), tag='تكامل باستعمال تحويل الضرب إلى مجموع'),
# [m4] 2024s #7 / 2025s #7: the position at time T from v(t) and the start position; published: v = 10 - (t/2 - 3)^2 from
# s(0) = 3 (f1q29), 2 sin(2t/3) from the origin (f15q29), the model's v = 20 - (2t - 6)^2 and sin(t/2), all polynomial or
# trig; here an exponential velocity, v = e^(t/2) from s(0) = 5 m, after 2 ln 3 s (e^(ln 3) = 3); options = 2x2 grid: the
# chain factor 1/2 divided (2e^(t/2)) or multiplied (e^(t/2)/2) x the constant from s(0) = 5 (C = 5 - F(0)) or the start
# simply added (C = 5, F(0) forgotten)
Q('f21q30', U5[1], 'easy',
  F(r"يتحرّك جُسيم في مسار مستقيم، وتُعطى سرعته بالاقتران: $v(t)=«0»$ ، حيث $t$ الزمن بالثواني، و $v$ سرعته بالمتر لكلّ ثانية. إذا كان الموقع الابتدائي للجُسيم $s(0)=5$ m ، فإنّ موقعه بعد $2\ln 3$ ثانية من بدء الحركة هو:",
    (r'e^{\frac{t}{2}}', exp(t/2))),
  [O('9', 9, units='m'), O('11', 11, units='m'), O('6', 6, units='m'), O(r'\frac{13}{2}', R(13, 2), units='m')],
  r"$s(t)=\displaystyle\int e^{\frac t2}\,dt=2e^{\frac t2}+C$ ، و $s(0)=2+C=5 \Rightarrow C=3$" "\n"
  r"$s(2\ln3)=2e^{\ln3}+3=2\times3+3=9\ \text{m}$",
  truth=5 + ig(exp(t/2), (t, 0, 2*log(3))), tag='الحركة: الموقع بمعلومية الموقع الابتدائي'),
# [q4] 2024s #4: ((x + 1)^4 - 21)/(x^2 + 2x + 1)^2 = 1 - 21(x + 1)^(-4); published: (x + 3)^4 - 12, (x + 4)^4 + 9, (x - 2)
# with 6, always a fourth power over the squared quadratic (a constant 1 plus one power); here another family: a cube over
# the perfect square itself, ((x - 3)^3 + 5)/(x^2 - 6x + 9) = (x - 3) + 5(x - 3)^(-2); options = 2x2 grid: the sign of the
# power-rule result (dividing by -1 kept or lost) x the power raised (-2 + 1 = -1) or lowered (-2 - 1 = -3, divided by 3)
Q('f21q31', U5[2], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx$ هو:", (r'\frac{(x-3)^{3}+5}{x^{2}-6x+9}', ((x - 3)**3 + 5)/(x**2 - 6*x + 9))),
  [A(r'\frac{(x-3)^{2}}{2}-\frac{5}{x-3}+C', (x - 3)**2/2 - 5/(x - 3)), A(r'\frac{(x-3)^{2}}{2}+\frac{5}{x-3}+C', (x - 3)**2/2 + 5/(x - 3)),
   A(r'\frac{(x-3)^{2}}{2}-\frac{5}{3(x-3)^{3}}+C', (x - 3)**2/2 - 5/(3*(x - 3)**3)), A(r'\frac{(x-3)^{2}}{2}+\frac{5}{3(x-3)^{3}}+C', (x - 3)**2/2 + 5/(3*(x - 3)**3))],
  r"$x^2-6x+9=(x-3)^2$ ، إذن المقدار $=\dfrac{(x-3)^3}{(x-3)^2}+\dfrac{5}{(x-3)^2}=(x-3)+5(x-3)^{-2}$" "\n"
  r"$\displaystyle\int\left((x-3)+5(x-3)^{-2}\right)dx=\frac{(x-3)^2}{2}+\frac{5(x-3)^{-1}}{-1}+C=\frac{(x-3)^2}{2}-\frac{5}{x-3}+C$",
  truth=((x - 3)**3 + 5)/(x**2 - 6*x + 9), tag='التكامل بالتعويض بعد التبسيط'),
# [k1] 2025 #8: price from P'(x) = -6x/sqrt(8 + x^2) (x in hundreds) and one value; published contexts: a price, a cost,
# the assembly time of a piece (f9q32), a flight ticket price (f17q32); here a new context, the number of subscribers of a
# website (in thousands) against the money spent on advertising (in thousands of JD): N'(x) = 4x/sqrt(x^2 + 9), 26 thousand
# at 4000 JD (x = 4); options = 2x2 grid: the coefficient 4 vs 1 (u^(-1/2) integrated as (1/2)u^(1/2)) x the constant found
# from the condition or the given value 26 taken as the constant
Q('f21q32', U5[2], 'medium',
  F(r"يُمثّل الاقتران $N(x)$ عدد المشتركين في موقع إلكتروني بالآلاف، حيث $x$ المبلغ الذي يُنفَق على الإعلان عن الموقع بآلاف الدنانير. إذا كان: $N'(x)=«0»$ هو معدّل التغيّر في عدد المشتركين، وكان عدد المشتركين $26$ ألف مشترك عندما يكون المبلغ المُنفَق على الإعلان $4000$ JD ، فإنّ قاعدة الاقتران $N(x)$ هي:",
    (r'\frac{4x}{\sqrt{x^{2}+9}}', 4*x/sqrt(x**2 + 9))),
  [O(r'N(x)=4\sqrt{x^{2}+9}+6', 4*sqrt(x**2 + 9) + 6, 'eq'), O(r'N(x)=4\sqrt{x^{2}+9}+26', 4*sqrt(x**2 + 9) + 26, 'eq'),
   O(r'N(x)=\sqrt{x^{2}+9}+21', sqrt(x**2 + 9) + 21, 'eq'), O(r'N(x)=\sqrt{x^{2}+9}+26', sqrt(x**2 + 9) + 26, 'eq')],
  r"$u=x^2+9 \Rightarrow du=2x\,dx$: $\displaystyle\int\frac{4x}{\sqrt{x^2+9}}dx=2\int u^{-\frac12}du=4u^{\frac12}=4\sqrt{x^2+9}+C$" "\n"
  r"$4000$ JD تعني $x=4$: $N(4)=4\sqrt{25}+C=20+C=26 \Rightarrow C=6$",
  truth=lambda: (lambda F_: F_ - F_.subs(x, 4) + 26)(integrate(4*x/sqrt(x**2 + 9), x)),
  tag='إيجاد الاقتران من معدّل تغيّره في سياق حياتي'),
# [f4] 2025s #5 / 2025 #2 / 2026r #3: an improper fraction, one-step division (quotient + a constant over the linear divisor), the coefficient
# a matched as in 2025s #5; published and used: the antiderivative ((x^3 - 4x + 1)/(x + 2), (x^2 - 4x + 5)/(x - 4), (2x^3 - 6x^2 - 7)/(x - 3),
# (x^3 - 2x^2 - 3x + 4)/(x + 1), (2x^2 - 10x + 3)/(x - 5), (4x + 5)/(2x + 1)) or the coefficient a of ax^2 ((x^2 + 3x + 9)/(x + 3),
# (7x^2 + 14x - 3)/(x + 2)); here the coefficient of a CUBE term: (5x^3 - 5x^2 + 2)/(x - 1) = 5x^2 + 2/(x - 1) (one step, a cubic as in
# 2026r #3) -> a = 5/3; options = f3q33's grid: the quotient's 5 divided by the new power 3, multiplied by it (15), not integrated (5), or lost (1/3)
Q('f21q33', U5[3], 'medium',
  F(r"إذا كان: $\displaystyle\int «0»\,dx=ax^{3}+2\ln|x-1|+C$ ، فإنّ قيمة الثابت $a$ هي:",
    (r'\frac{5x^{3}-5x^{2}+2}{x-1}', (5*x**3 - 5*x**2 + 2)/(x - 1))),
  [O(r'\frac{5}{3}', R(5, 3)), O('15', 15), O('5', 5), O(r'\frac{1}{3}', R(1, 3))],
  r"$5x^3-5x^2+2=5x^2(x-1)+2$ ، إذن $\dfrac{5x^3-5x^2+2}{x-1}=5x^2+\dfrac{2}{x-1}$" "\n"
  r"$\displaystyle\int\left(5x^2+\frac{2}{x-1}\right)dx=\frac{5}{3}x^3+2\ln|x-1|+C$ ، إذن $a=\dfrac{5}{3}$",
  truth=lambda: integrate(apart((5*x**3 - 5*x**2 + 2)/(x - 1), x), x).coeff(x, 3), tag='التكامل بالكسور الجزئية: كسر غير فعلي'),
# [h3] 2024 #10 / 2023s #9: ln of a power or a root, k ln x first, then the integral of ln x by parts; here the ln of a RECIPROCAL root,
# ln(1/sqrt(x)) = -(1/2) ln x, indefinite (published and used: ln x^2, ln x^3, ln x^4, ln sqrt(x^5), ln cbrt(x^2) definite; ln sqrt(x^3), ln cbrt(x)
# indefinite; all of them positive powers, and no ministry item has ln sqrt(x)); options = 2x2 grid: the power -1/2 brought down or its sign
# lost (ln(1/sqrt x) taken as (1/2) ln x) x the sign of the second term of x ln x - x
Q('f21q34', U5[4], 'medium',
  F(r"ناتج: $\displaystyle\int «0»\,dx\ ,\ x>0$ هو:", (r'\ln\frac{1}{\sqrt{x}}', log(1/sqrt(x)))),
  [A(r'-\frac{1}{2}x\ln x+\frac{1}{2}x+C', -x*log(x)/2 + x/2), A(r'\frac{1}{2}x\ln x-\frac{1}{2}x+C', x*log(x)/2 - x/2),
   A(r'-\frac{1}{2}x\ln x-\frac{1}{2}x+C', -x*log(x)/2 - x/2), A(r'\frac{1}{2}x\ln x+\frac{1}{2}x+C', x*log(x)/2 + x/2)],
  r"$\ln\dfrac{1}{\sqrt{x}}=\ln x^{-\frac12}=-\dfrac12\ln x$" "\n"
  r"بالأجزاء: $\displaystyle\int\ln x\,dx=x\ln x-x+C$ ، إذن $\displaystyle\int-\frac12\ln x\,dx=-\frac12x\ln x+\frac12x+C$",
  truth=log(1/sqrt(x)), tag='التكامل بالأجزاء'),
# [a5] 2026r #8: area under x e^(x^2) between x = 0 and x = 2 (substitution, the 1/2); published: x e^(x^2), x e^(2x^2),
# x e^(x^2 - 1), x/(x^2 + 2), x sqrt(x^2 + 9) on [0, 4]; here the root in the DENOMINATOR, x/sqrt(x^2 + 36) between x = 0
# and x = 8 (u from 36 to 100: sqrt 100 - sqrt 36 = 4); options = the model's grid: the 1/2 of du = 2x dx kept or lost
# (4 or 8) x the lower value sqrt 36 = 6 subtracted or added (16, 32)
Q('f21q35', U5[5], 'easy',
  F(r"مساحة المنطقة المحصورة بين مُنحنى الاقتران: $y=«0»$ والمحور $x$ والمستقيمين: $x=0\ ,\ x=8$ هي:", (r'\frac{x}{\sqrt{x^{2}+36}}', x/sqrt(x**2 + 36))),
  [O('4', 4), O('8', 8), O('16', 16), O('32', 32)],
  r"$u=x^2+36 \Rightarrow du=2x\,dx$ ، والحدود: $x=0\to u=36$ ، $x=8\to u=100$" "\n"
  r"$\displaystyle\int_0^8\frac{x}{\sqrt{x^2+36}}\,dx=\frac12\int_{36}^{100}u^{-\frac12}\,du=\frac12\cdot2\Big[\sqrt u\Big]_{36}^{100}=10-6=4$",
  truth=ig(x/sqrt(x**2 + 36), (x, 0, 8)), tag='المساحة بين منحنى والمحور x'),
# [n21-36] NEW (not in papers 1-10; another form in f18q35): an unknown limit from an area under an exponential curve (papers 1-20 ask it only for
# k/x and k/(x + c)); source: old-curriculum candidates (semester-2 ANALYSIS section 10, sources 3: an unknown limit from an
# area); template 2026 #35 (the area under 4/x from 1 to a equals 12 -> a = e^3): here the area under e^(2x) from 0 to a
# equals 4 -> (e^(2a) - 1)/2 = 4 -> a = ln 3; options = 2x2 grid: the chain factor 2 divided or multiplied (2(e^(2a) - 1) = 4:
# (1/2) ln 3) x the lower value e^0 = 1 subtracted or forgotten (e^(2a) = 8: (3/2) ln 2; both: (1/2) ln 2)
Q('f21q36', U5[5], 'medium',
  F(r"إذا كانت مساحة المنطقة المحصورة بين منحنى الاقتران: $f(x)=«0»$ والمحور $x$ والمستقيمين: $x=0\ ,\ x=a$ تساوي $4$ وحدات مربعة، فإنّ قيمة الثابت $a$ ، حيث $a>0$ هي:", (r'e^{2x}', exp(2*x))),
  [O(r'\ln 3', log(3)), O(r'\frac{1}{2}\ln 3', log(3)/2), O(r'\frac{3}{2}\ln 2', R(3, 2)*log(2)), O(r'\frac{1}{2}\ln 2', log(2)/2)],
  r"$\displaystyle\int_0^ae^{2x}\,dx=\left[\frac{e^{2x}}{2}\right]_0^a=\frac{e^{2a}}{2}-\frac{e^0}{2}=\frac{e^{2a}-1}{2}$" "\n"
  r"$\dfrac{e^{2a}-1}{2}=4 \Rightarrow e^{2a}=9 \Rightarrow 2a=\ln9=2\ln3 \Rightarrow a=\ln3$",
  truth=lambda: solve(ig(exp(2*x), (x, 0, ap21b)) - 4, ap21b)[0], tag='المساحة: إيجاد ثابت'),
# [n21-37] NEW (not in papers 1-10; another form in f15q37): a separable differential equation in a motion context, the velocity given through the
# position, ds/dt = 2 sqrt(s) with s(0) = 9 -> s(2); source: old-curriculum candidates (semester-2 ANALYSIS section 10,
# sources 3: a separable equation with v = sqrt s); template 2026r #12 (separable, through a point: dy/dx = y + 2xy through
# (1, 1)); s^(-1/2) ds = 2 dt -> 2 sqrt(s) = 2t + 6 -> s = (t + 3)^2; options = 2x2 grid: the integral of s^(-1/2) right
# (2 sqrt s) or with the exponent multiplied ((1/2) sqrt s: sqrt s = 4t + 3) x the position squared at the end or sqrt(s)
# given as the position (5, 11)
Q('f21q37', U5[6], 'medium',
  r"يتحرّك جُسيم في مسار مستقيم بحيث تُحقّق سرعته المعادلة التفاضلية: $\dfrac{ds}{dt}=2\sqrt{s}$ ، حيث $s$ موقع الجُسيم بالأمتار بعد $t$ ثانية. إذا بدأ الجُسيم حركته من الموقع $s(0)=9$ m ، فإنّ موقعه عند $t=2$ هو:",
  [O('25', 25, units='m'), O('5', 5, units='m'), O('121', 121, units='m'), O('11', 11, units='m')],
  r"بفصل المتغيّرات: $s^{-\frac12}\,ds=2\,dt \Rightarrow 2\sqrt s=2t+C$ ، و $s(0)=9$: $2\times3=C \Rightarrow C=6$" "\n"
  r"$\sqrt s=t+3 \Rightarrow s=(t+3)^2$ ، و $s(2)=5^2=25\ \text{m}$",
  truth=lambda: (lambda L_, R_: solve(L_ - (R_.subs(t, 2) + L_.subs(sp21b, 9) - R_.subs(t, 0)), sp21b)[0])(
      integrate(sp21b**R(-1, 2), sp21b), integrate(2 + 0*t, t)),
  tag='المعادلات التفاضلية: تطبيق على الحركة'),
]
