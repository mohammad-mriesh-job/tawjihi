"""Recall map: the laws of units 1-4 (2008 student book, semester 1; the page is in the comment)."""
from sympy import (Abs, I, Matrix, Poly, Rational as R, acos, apart, arg, atan, conjugate, cos, cot, csc, diff, div, exp, expand,
                   factor, im, log, pi, re as Re, sec, simplify, sin, solve, sqrt, symbols, tan)
from qb import same
from map_helpers import dv, eq, law, ok

x, y, t, z = symbols('x y t z')

# ============================================================== unit 1
P_ = 2*x**3 - 4*x**2 - 2*x + 1
law('l1-remainder', 1, r'نظرية الباقي: ما باقي قسمة $P(x)$ على $(x-c)$؟ وعلى $(ax-b)$؟',  # p. 12
    r'$$P(c)\qquad,\qquad P\left(\frac{b}{a}\right)$$',
    ok(div(P_, 2*x - 1, x)[1] == P_.subs(x, R(1, 2)), div(P_, x + 2, x)[1] == P_.subs(x, -2)),
    note=r'نعوّض صفر المقسوم عليه: عند القسمة على $(x+2)$ نعوّض $-2$.')
law('l1-factor', 1, r'نظرية العوامل: متى يكون $(ax-b)$ عاملًا من عوامل $P(x)$؟',  # p. 13
    r'$$P\left(\frac{b}{a}\right)=0$$',
    ok((2*x**3 + x**2 - 13*x + 6).subs(x, R(1, 2)) == 0, div(2*x**3 + x**2 - 13*x + 6, 2*x - 1, x)[1] == 0),
    note=r'وبالعكس: إذا كان $(ax-b)$ عاملًا فالباقي صفر، وهذا يعطينا معادلة لإيجاد الثابت المجهول.')
law('l1-rational-zeros', 1, r'نظرية الأصفار النسبية: ما الأصفار النسبية المحتملة لكثير حدود معاملاته صحيحة؟',  # p. 15
    r'كلّها في صورة $\frac{p}{q}$ : العدد $p$ من عوامل الحدّ الثابت، والعدد $q$ من عوامل المعامل الرئيس.',
    ok(set(solve(2*x**3 + x**2 - 13*x + 6, x)) == {2, -3, R(1, 2)}),
    note=r'هي أصفار **محتملة** تحتاج إلى اختبار. وعدم وجود صفر نسبي لا يعني عدم وجود أصفار.')
law('l1-division', 1, r'العلاقة بين المقسوم $P(x)$ والمقسوم عليه $D(x)$ والناتج $q(x)$ والباقي $r(x)$',  # p. 9-11
    r'$$P(x)=D(x)\cdot q(x)+r(x)$$درجة الباقي أقل من درجة المقسوم عليه.',
    ok(expand((x**2 - 1)*div(P_, x**2 - 1, x)[0] + div(P_, x**2 - 1, x)[1] - P_) == 0),
    note=r'عند القسمة على مقدار تربيعي يكون الباقي في صورة $ax+b$.')
law('l1-pf-linear', 1, r'صورة التجزئة، عوامل خطية مختلفة: $\frac{P(x)}{(ax+b)(cx+d)}$',  # p. 24
    r'$$\frac{A}{ax+b}+\frac{B}{cx+d}$$',
    ok(same(apart((x + 14)/((x - 4)*(x + 2)), x), 3/(x - 4) - 2/(x + 2))))
law('l1-pf-repeated', 1, r'صورة التجزئة، عامل خطي مكرّر: $\frac{P(x)}{(ax+b)(cx+d)^{2}}$',  # p. 26
    r'$$\frac{A}{ax+b}+\frac{B}{cx+d}+\frac{C}{(cx+d)^{2}}$$',
    ok(same(apart(1/((x - 1)*(x + 1)**2), x), R(1, 4)/(x - 1) - R(1, 4)/(x + 1) - R(1, 2)/(x + 1)**2)),
    note=r'العامل المكرّر يُكتب بكل قواه: القوة الأولى ثم الثانية.')
law('l1-pf-quadratic', 1, r'صورة التجزئة، عامل تربيعي لا يُحلَّل: $\frac{P(x)}{(ax+b)(x^{2}+c)}$ ، حيث $c>0$',  # p. 29
    r'$$\frac{A}{ax+b}+\frac{Bx+C}{x^{2}+c}$$',
    ok(same(apart((x**2 - 3*x + 16)/((x + 1)*(x**2 + 9)), x), 2/(x + 1) + (-x - 2)/(x**2 + 9))),
    note=r'بسط العامل التربيعي خطي $Bx+C$ وليس ثابتًا. والعامل التربيعي لا يُحلَّل إذا كان مميّزه سالبًا.')
law('l1-pf-improper', 1, r'متى نقسم قبل التجزئة؟ وما صورة الكسر بعد القسمة؟',  # p. 31
    r'إذا كانت درجة البسط أكبر من درجة المقام أو تساويها:$$\frac{P(x)}{Q(x)}=q(x)+\frac{r(x)}{Q(x)}$$ثم نجزّئ الكسر الأخير.',
    ok(same(apart((x**2 + 1)/(x**2 - 1), x), 1 + 1/(x - 1) - 1/(x + 1))))

# ============================================================== unit 2
law('l2-reciprocal', 2, r'متطابقات المقلوب والنسبية: $\csc\theta\ ,\ \sec\theta\ ,\ \tan\theta\ ,\ \cot\theta$ بدلالة الجيب وجيب التمام',  # p. 39
    eq(r'\csc\theta=\frac{1}{\sin\theta}') + eq(r'\sec\theta=\frac{1}{\cos\theta}')
    + eq(r'\tan\theta=\frac{\sin\theta}{\cos\theta}') + eq(r'\cot\theta=\frac{\cos\theta}{\sin\theta}'))
law('l2-pythagoras', 2, 'متطابقات فيثاغورس الثلاث',  # p. 39
    eq(r'\sin^{2}\theta+\cos^{2}\theta=1') + eq(r'1+\tan^{2}\theta=\sec^{2}\theta') + eq(r'1+\cot^{2}\theta=\csc^{2}\theta'))
law('l2-cofunction', 2, r'الزاويتان المتتامتان: $\sin\ ,\ \tan\ ,\ \sec$ للزاوية $\left(\frac{\pi}{2}-\theta\right)$',  # p. 39
    eq(r'\sin(\frac{\pi}{2}-\theta)=\cos\theta') + eq(r'\tan(\frac{\pi}{2}-\theta)=\cot\theta')
    + eq(r'\sec(\frac{\pi}{2}-\theta)=\csc\theta'),
    note='وبالعكس أيضًا: كل نسبة تتحوّل إلى النسبة المتمّمة لها.')
law('l2-negative', 2, r'الزاوية السالبة: $\sin(-\theta)\ ,\ \cos(-\theta)\ ,\ \tan(-\theta)$',  # p. 39
    eq(r'\sin(-\theta)=-\sin\theta') + eq(r'\cos(-\theta)=\cos\theta') + eq(r'\tan(-\theta)=-\tan\theta'),
    note=r'جيب التمام والقاطع وحدهما لا يتأثران بالإشارة.')
law('l2-quadrants', 2, 'إشارات النسب المثلثية في الأرباع الأربعة: ما الموجب في كل ربع؟',  # p. 39
    'الأول: كل النسب.\nالثاني: $\\sin$ و $\\csc$ .\nالثالث: $\\tan$ و $\\cot$ .\nالرابع: $\\cos$ و $\\sec$ .',
    ok(sin(2*pi/3) > 0, cos(2*pi/3) < 0, tan(4*pi/3) > 0, sin(4*pi/3) < 0, cos(5*pi/3) > 0, tan(5*pi/3) < 0))
law('l2-sum', 2, r'المجموع والفرق: $\sin(a\pm b)$ و $\cos(a\pm b)$',  # p. 45
    r'$$\sin(a\pm b)=\sin a\cos b\pm\cos a\sin b$$$$\cos(a\pm b)=\cos a\cos b\mp\sin a\sin b$$',
    ok(same(sin(x + y), sin(x)*cos(y) + cos(x)*sin(y)), same(cos(x + y), cos(x)*cos(y) - sin(x)*sin(y))),
    ok(same(sin(x - y), sin(x)*cos(y) - cos(x)*sin(y)), same(cos(x - y), cos(x)*cos(y) + sin(x)*sin(y))),
    note='في الجيب الإشارة نفسها، وفي جيب التمام الإشارة المعاكسة.')
law('l2-tan-sum', 2, r'ظل المجموع والفرق: $\tan(a\pm b)$',  # p. 45
    eq(r'\tan(a+b)=\frac{\tan a+\tan b}{1-\tan a\tan b}') + eq(r'\tan(a-b)=\frac{\tan a-\tan b}{1+\tan a\tan b}'))
law('l2-double', 2, r'ضعف الزاوية: $\sin 2\theta$ ، و $\cos 2\theta$ بصيغها الثلاث، و $\tan 2\theta$',  # p. 50
    eq(r'\sin 2\theta=2\sin\theta\cos\theta') + eq(r'\cos 2\theta=\cos^{2}\theta-\sin^{2}\theta')
    + eq(r'\cos 2\theta=2\cos^{2}\theta-1=1-2\sin^{2}\theta') + eq(r'\tan 2\theta=\frac{2\tan\theta}{1-\tan^{2}\theta}'))
law('l2-power', 2, r'تقليص القوة: $\sin^{2}\theta\ ,\ \cos^{2}\theta\ ,\ \tan^{2}\theta$ بدلالة $\cos 2\theta$',  # p. 52
    eq(r'\sin^{2}\theta=\frac{1-\cos 2\theta}{2}') + eq(r'\cos^{2}\theta=\frac{1+\cos 2\theta}{2}')
    + eq(r'\tan^{2}\theta=\frac{1-\cos 2\theta}{1+\cos 2\theta}'))
law('l2-half', 2, r'نصف الزاوية: $\sin\frac{\theta}{2}\ ,\ \cos\frac{\theta}{2}\ ,\ \tan\frac{\theta}{2}$',  # p. 53
    r'$$\sin\frac{\theta}{2}=\pm\sqrt{\frac{1-\cos\theta}{2}}$$$$\cos\frac{\theta}{2}=\pm\sqrt{\frac{1+\cos\theta}{2}}$$'
    r'$$\tan\frac{\theta}{2}=\pm\sqrt{\frac{1-\cos\theta}{1+\cos\theta}}$$',
    ok(same(sin(x/2)**2, (1 - cos(x))/2), same(cos(x/2)**2, (1 + cos(x))/2), same(tan(x/2)**2, (1 - cos(x))/(1 + cos(x)))),
    note=r'الإشارة يحدّدها ربع الزاوية $\frac{\theta}{2}$ ، لا ربع $\theta$.')
law('l2-product', 2, r'الضرب إلى مجموع: $\sin\alpha\sin\beta\ ,\ \sin\alpha\cos\beta\ ,\ \cos\alpha\cos\beta$',  # p. 56
    eq(r'\sin\alpha\sin\beta=\frac{1}{2}(\cos(\alpha-\beta)-\cos(\alpha+\beta))')
    + eq(r'\sin\alpha\cos\beta=\frac{1}{2}(\sin(\alpha-\beta)+\sin(\alpha+\beta))')
    + eq(r'\cos\alpha\cos\beta=\frac{1}{2}(\cos(\alpha-\beta)+\cos(\alpha+\beta))'))
law('l2-to-product', 2, r'المجموع أو الفرق إلى ضرب: $\sin\alpha\pm\sin\beta\ ,\ \cos\alpha\pm\cos\beta$',  # p. 56
    eq(r'\sin\alpha+\sin\beta=2\sin(\frac{\alpha+\beta}{2})\cos(\frac{\alpha-\beta}{2})')
    + eq(r'\sin\alpha-\sin\beta=2\cos(\frac{\alpha+\beta}{2})\sin(\frac{\alpha-\beta}{2})')
    + eq(r'\cos\alpha+\cos\beta=2\cos(\frac{\alpha+\beta}{2})\cos(\frac{\alpha-\beta}{2})')
    + eq(r'\cos\alpha-\cos\beta=-2\sin(\frac{\alpha+\beta}{2})\sin(\frac{\alpha-\beta}{2})'))
_a = R(37, 100)
law('l2-equations', 2, r'إذا كان $\alpha$ أحد حلول المعادلة، فما الحل الآخر في الدورة نفسها؟ وما الدورة؟ لكل من $\sin\ ,\ \cos\ ,\ \tan$',  # p. 61-64
    'الجيب: $\\pi-\\alpha$ ، والدورة $2\\pi$ .\nجيب التمام: $2\\pi-\\alpha$ ، والدورة $2\\pi$ .\nالظل: لا حلّ آخر في الدورة، والدورة $\\pi$ .',
    ok(same(sin(pi - _a), sin(_a)), same(cos(2*pi - _a), cos(_a)), same(tan(pi + _a), tan(_a))),
    note=r'إذا خرج الناتج من الفترة أضفنا الدورة أو طرحناها: من $\frac{7\pi}{6}$ ينتج $-\frac{\pi}{6}$ ، أي $\frac{11\pi}{6}$. وإذا كانت الزاوية $kx$ قسمنا الدورة أيضًا على $k$.')

# ============================================================== unit 3
law('l3-exp-log', 3, r'مشتقات: $e^{x}\ ,\ a^{x}\ ,\ \ln x\ ,\ \log_{a}x$',  # p. 79, 81, 114, 116
    dv('e^{x}', 'e^{x}') + dv('a^{x}', r'a^{x}\ln a') + dv(r'\ln x', r'\frac{1}{x}') + dv(r'\log_{a} x', r'\frac{1}{x\ln a}'),
    ok(same(diff(5**(x**2), x), 5**(x**2)*log(5)*2*x), same(diff(log(x**2 + 1)/log(3), x), 2*x/((x**2 + 1)*log(3)))),
    note=r'إذا كان مكان $x$ اقتران $g(x)$ نضرب الناتج في $g^{\prime}(x)$.')
law('l3-trig', 3, 'مشتقات الاقترانات المثلثية الستة',  # p. 83, 101
    dv(r'\sin x', r'\cos x') + dv(r'\cos x', r'-\sin x') + dv(r'\tan x', r'\sec^{2}x') + dv(r'\cot x', r'-\csc^{2}x')
    + dv(r'\sec x', r'\sec x\tan x') + dv(r'\csc x', r'-\csc x\cot x'),
    note='كل نسبة يبدأ اسمها بالحرف c مشتقتها سالبة.')
_f, _g = x**2 + 1, sin(x) + 3
law('l3-product', 3, r'مشتقة الضرب $f\cdot g$ ، والقسمة $\frac{f}{g}$ ، والمقلوب $\frac{1}{f}$',  # p. 94, 96, 99
    r'$$(fg)^{\prime}=f\,g^{\prime}+g\,f^{\prime}$$$$\left(\frac{f}{g}\right)^{\prime}=\frac{g\,f^{\prime}-f\,g^{\prime}}{g^{2}}$$'
    r'$$\left(\frac{1}{f}\right)^{\prime}=\frac{-f^{\prime}}{f^{2}}$$',
    ok(same(diff(_f*_g, x), _f*diff(_g, x) + _g*diff(_f, x)), same(diff(_f/_g, x), (_g*diff(_f, x) - _f*diff(_g, x))/_g**2),
       same(diff(1/_f, x), -diff(_f, x)/_f**2)))
law('l3-chain', 3, r'قاعدة السلسلة: مشتقة $f(g(x))$ ، ومشتقة $(g(x))^{n}$',  # p. 107
    r'$$f^{\prime}(g(x))\cdot g^{\prime}(x)$$$$n\,(g(x))^{n-1}\cdot g^{\prime}(x)$$',
    ok(same(diff(sin(_f), x), cos(_f)*2*x), same(diff(_g**5, x), 5*_g**4*cos(x))),
    note='نشتق من الخارج إلى الداخل، ولكل طبقة عامل في الناتج.')
law('l3-log-laws', 3, r'قوانين اللوغاريتمات: $\log_{b}(xy)\ ,\ \log_{b}\frac{x}{y}\ ,\ \log_{b}x^{p}$',  # p. 81
    r'$$\log_{b}(xy)=\log_{b}x+\log_{b}y$$$$\log_{b}\frac{x}{y}=\log_{b}x-\log_{b}y$$$$\log_{b}x^{p}=p\log_{b}x$$',
    ok(same(log(R(7, 3)*R(5, 2)), log(R(7, 3)) + log(R(5, 2))), same(log(R(7, 3)/5), log(R(7, 3)) - log(5)), same(log(R(7, 3)**4), 4*log(R(7, 3)))),
    note=r'ولا يوجد قانون لمجموع داخل اللوغاريتم: $\ln(x+y)\neq\ln x+\ln y$.')
law('l3-tangent', 3, r'معادلة المماس لمنحنى $f$ عند $x=a$ ، وميل العمودي على المماس',  # p. 84-85
    r'$$y-f(a)=f^{\prime}(a)\,(x-a)$$ميل العمودي: $-\frac{1}{f^{\prime}(a)}$ ، حيث $f^{\prime}(a)\neq 0$.',
    ok(R(2, 3)*(-1/R(2, 3)) == -1),
    note=r'إذا كان المماس أفقيًّا فالعمودي مستقيم رأسي معادلته $x=a$.')
law('l3-motion', 3, r'الحركة في مسار مستقيم: السرعة والتسارع من الموقع $s(t)$ ، والسرعة القياسية، وشرط السكون',  # p. 86
    r'$$v(t)=s^{\prime}(t)\ ,\quad a(t)=v^{\prime}(t)=s^{\prime\prime}(t)$$السرعة القياسية: $|v(t)|$ ، والسكون عندما $v(t)=0$.',
    ok(diff(6*t**2 - t**3, t).subs(t, 2) == 12, diff(6*t**2 - t**3, t, 2).subs(t, 2) == 0),
    note=r'إذا كانت $v>0$ فالحركة في الاتجاه الموجب، وإذا كانت $v<0$ ففي الاتجاه السالب.')
_X, _Y = t**3 + 3*t**2, t**4 - 8*t**2
law('l3-parametric', 3, r'المعادلات الوسيطية: $\frac{dy}{dx}$ و $\frac{d^{2}y}{dx^{2}}$ إذا كان $x=h(t)\ ,\ y=g(t)$',  # p. 118, 131
    r'$$\frac{dy}{dx}=\frac{dy/dt}{dx/dt}$$$$\frac{d^{2}y}{dx^{2}}=\frac{\frac{d}{dt}\left(\frac{dy}{dx}\right)}{dx/dt}$$',
    ok(same(diff(_Y, t)/diff(_X, t), R(4, 3)*(t - 2)), same(diff(sin(t), t)/diff(cos(t), t), -cot(t)),
       same(diff(-cot(t), t)/diff(cos(t), t), -1/sin(t)**3)),
    note=r'في المشتقة الثانية نقسم على $\frac{dx}{dt}$ مرة أخرى، ولا نقسم $y^{\prime\prime}(t)$ على $x^{\prime\prime}(t)$.')
_yx = sqrt(4 - x**2)
law('l3-implicit', 3, r'الاشتقاق الضمني: مشتقة كل من $y^{n}\ ,\ xy\ ,\ e^{y}\ ,\ \ln y$ بالنسبة إلى $x$',  # p. 124
    r'$$n\,y^{n-1}\,\frac{dy}{dx}\qquad,\qquad x\frac{dy}{dx}+y$$$$e^{y}\,\frac{dy}{dx}\qquad,\qquad \frac{1}{y}\,\frac{dy}{dx}$$',
    ok(same(diff(_yx**3, x), 3*_yx**2*diff(_yx, x)), same(diff(x*_yx, x), x*diff(_yx, x) + _yx), same(diff(log(_yx), x), diff(_yx, x)/_yx)),
    note=r'كلما اشتققنا $y$ نفسها ضربنا في $\frac{dy}{dx}$. أما $xy$ فقاعدة الضرب، وفيها حدّ دون $\frac{dy}{dx}$.')
law('l3-related', 3, 'خطوات حل مسألة المعدلات المرتبطة',  # p. 135
    'نرسم ونسمّي المتغيّرات.\nنكتب المعدّل المعلوم والمعدّل المطلوب.\nنكتب معادلة تربط المتغيّرات.\n'
    r'نشتقّ الطرفين بالنسبة إلى $t$ .' '\nنعوّض قيم اللحظة، ثم نكتب الوحدة.',
    concept=True, note=r'التعويض **بعد** الاشتقاق. والكمية المتناقصة معدّلها سالب.')
_r, _h = symbols('r h', positive=True)
law('l3-solids', 3, r'صيغ هندسية: مساحة الدائرة ومحيطها، وحجم الكرة ومساحة سطحها، وحجم الأسطوانة، وحجم المخروط',  # p. 135-145
    r'$$A=\pi r^{2}\ ,\quad C=2\pi r$$$$V=\frac{4}{3}\pi r^{3}\ ,\quad S=4\pi r^{2}$$$$V=\pi r^{2}h\qquad,\qquad V=\frac{1}{3}\pi r^{2}h$$',
    ok(same(diff(pi*_r**2, _r), 2*pi*_r), same(diff(R(4, 3)*pi*_r**3, _r), 4*pi*_r**2)),
    note='تأكّدي من السؤال: هل أعطى نصف القطر أم القطر؟')
law('l3-triangle', 3, 'في مثلث معلوم فيه ضلعان والزاوية بينهما: المساحة، والضلع الثالث (قانون جيوب التمام)',  # p. 135-149
    r'$$A=\frac{1}{2}\,a\,b\sin\theta$$$$c^{2}=a^{2}+b^{2}-2ab\cos\theta$$',
    ok(same(R(1, 2)*3*4*sin(pi/2), 6), same(3**2 + 4**2 - 2*3*4*cos(pi/2), 25), same(2**2 + 2**2 - 2*2*2*cos(pi/3), 4)))

# ============================================================== unit 4
law('l4-powers', 4, r'قوى $i$ : ما قيمة $i^{2}\ ,\ i^{3}\ ,\ i^{4}$ ؟ وكيف نجد $i^{n}$ ؟ وما $\sqrt{-a}$ حيث $a>0$ ؟',  # p. 152-155
    r'$$i^{2}=-1\ ,\quad i^{3}=-i\ ,\quad i^{4}=1$$نقسم $n$ على 4 ونستعمل الباقي. و $\sqrt{-a}=i\sqrt{a}$.',
    ok(I**2 == -1, I**3 == -I, I**4 == 1, I**51 == I**3, sqrt(-5) == I*sqrt(5)),
    note=r'نحوّل كل جذر سالب إلى $i$ قبل الضرب: $\sqrt{-4}\cdot\sqrt{-9}=(2i)(3i)=-6$.')
_z, _w = 2 - 3*I, 1 + 4*I
law('l4-modulus', 4, r'إذا كان $z=a+ib$ ، فما $|z|$ ، وما المرافق $\bar{z}$ ، وما ناتج $z\,\bar{z}$ ؟',  # p. 156-158
    r'$$|z|=\sqrt{a^{2}+b^{2}}\ ,\quad \bar{z}=a-ib$$$$z\,\bar{z}=a^{2}+b^{2}=|z|^{2}$$',
    ok(Abs(3 - 4*I) == 5, expand(_z*conjugate(_z)) == 13))
law('l4-argument', 4, r'السعة الرئيسة: مداها، وقيمتها في كل ربع إذا كانت الزاوية المرجعية $\alpha=\tan^{-1}\left|\frac{b}{a}\right|$',  # p. 159-161
    'المدى: $-\\pi<\\text{Arg}(z)\\le\\pi$ .\nالربع الأول: $\\alpha$ .\nالربع الثاني: $\\pi-\\alpha$ .\n'
    'الربع الثالث: $-(\\pi-\\alpha)$ .\nالربع الرابع: $-\\alpha$ .',
    ok(same(arg(-1 + I), pi - pi/4), same(arg(-1 - I), -(pi - pi/4)), same(arg(1 - I), -pi/4)),
    note=r'ارسمي النقطة أولًا، فالربع يُعرف من إشارتي الجزأين. وعلى المحورين: سعة العدد الحقيقي السالب $\pi$ ، وسعة التخيّلي $\frac{\pi}{2}$ إذا كان موجبًا و $-\frac{\pi}{2}$ إذا كان سالبًا.')
law('l4-polar', 4, r'الصورة المثلثية للعدد المركّب الذي مقياسه $r$ وسعته $\theta$',  # p. 163
    r'$$z=r(\cos\theta+i\sin\theta)$$',
    ok(same(4*(cos(pi/6) + I*sin(pi/6)), 2*sqrt(3) + 2*I)),
    note=r'شرطها: $r>0$ ، والإشارة بين الحدّين موجبة، والزاوية نفسها في الحدّين، وهي السعة الرئيسة: $-\pi<\theta\le\pi$.')
law('l4-polar-product', 4, r'ضرب عددين مركّبين بالصورة المثلثية وقسمتهما',  # p. 170-171
    r'$$z_1z_2=r_1r_2(\cos(\theta_1+\theta_2)+i\sin(\theta_1+\theta_2))$$$$\frac{z_1}{z_2}=\frac{r_1}{r_2}(\cos(\theta_1-\theta_2)+i\sin(\theta_1-\theta_2))$$',
    ok(same((cos(pi/5) + I*sin(pi/5))*(cos(pi/7) + I*sin(pi/7)), cos(12*pi/35) + I*sin(12*pi/35)),
       same((cos(pi/5) + I*sin(pi/5))/(cos(pi/7) + I*sin(pi/7)), cos(2*pi/35) + I*sin(2*pi/35))),
    note=r'إذا خرجت الزاوية من مدى السعة الرئيسة أضفنا $2\pi$ أو طرحناها.')
law('l4-properties', 4, r'المقياس والسعة: $|z_1z_2|\ ,\ \left|\frac{z_1}{z_2}\right|\ ,\ |z^{n}|\ ,\ \text{Arg}(\bar{z})$',  # p. 170
    r'$$|z_1z_2|=|z_1|\,|z_2|\ ,\quad \left|\frac{z_1}{z_2}\right|=\frac{|z_1|}{|z_2|}$$$$|z^{n}|=|z|^{n}\ ,\quad \text{Arg}(\bar{z})=-\text{Arg}(z)$$',
    ok(same(Abs(expand(_z*_w)), Abs(_z)*Abs(_w)), same(Abs(simplify(_z/_w)), Abs(_z)/Abs(_w)), same(Abs(expand(_z**3)), Abs(_z)**3),
       same(arg(conjugate(1 + 2*I)), -arg(1 + 2*I))),
    note=r'الاستثناء: إذا كان العدد حقيقيًّا سالبًا فسعته وسعة مرافقه كلتاهما $\pi$.')
law('l4-division', 4, r'قسمة $\frac{a+ib}{c+id}$ بالصورة القياسية',  # p. 169
    r'نضرب البسط والمقام في مرافق المقام $(c-id)$ ، فيصبح المقام $c^{2}+d^{2}$.',
    ok(same((-4 + 3*I)/(1 + I), (-1 + 7*I)/2)),
    note=r'إذا كان المقام تخيّليًّا فقط، مثل $3i$ ، يكفي الضرب في $\frac{i}{i}$.')
_s = solve([x**2 - y**2 - 21, 2*x*y + 20], [x, y])
law('l4-sqrt', 4, r'الجذران التربيعيان للعدد $a+ib$ : ما المعادلتان؟',  # p. 172
    r'نفرض الجذر $x+iy$ :$$x^{2}-y^{2}=a\ ,\quad 2xy=b$$',
    ok(any(expand((p_ + I*q_)**2) == 21 - 20*I and p_ == 5 and q_ == -2 for p_, q_ in _s)),
    note=r'جذران متعاكسان: $\pm(x+iy)$. ومعادلة ثالثة تختصر الحل: $x^{2}+y^{2}=|a+ib|$.')
law('l4-conjugate-roots', 4, r'معادلة تربيعية معاملاتها حقيقية وأحد جذريها $f+ig$ : ما الجذر الآخر؟ وما المعادلة؟',  # p. 174-178
    r'الجذر الآخر هو المرافق $f-ig$ ، والمعادلة:$$x^{2}-2f\,x+(f^{2}+g^{2})=0$$',
    ok(expand((x - (1 - 2*I))*(x - (1 + 2*I))) == x**2 - 2*x + 5),
    note=r'أي: مربع $x$ ناقص مجموع الجذرين في $x$ زائد حاصل ضربهما.')
law('l4-circle', 4, r'المحل الهندسي $|z-(a+ib)|=r$ ، ومعادلته الديكارتية',  # p. 181
    r'دائرة مركزها $(a,b)$ ونصف قطرها $r$ :$$(x-a)^{2}+(y-b)^{2}=r^{2}$$',
    ok(Abs(5 - 8*I - (2 - 8*I)) == 3, Abs(2 - 5*I - (2 - 8*I)) == 3),
    note=r'$\lt$ أو $\le$ : داخل الدائرة. $\gt$ أو $\ge$ : خارجها. والخط متقطّع إذا لم توجد مساواة.')
law('l4-bisector', 4, r'المحل الهندسي $|z-z_1|=|z-z_2|$',  # p. 182
    r'المنصّف العمودي للقطعة المستقيمة الواصلة بين النقطتين $z_1$ و $z_2$.',
    ok(Abs(I*R(-5, 4) - 3) == Abs(I*R(-5, 4) - 2*I)),
    note=r'في المتباينة $|z-z_1|<|z-z_2|$ نظلّل جهة النقطة $z_1$ ، لأنها الأقرب.')
law('l4-ray', 4, r'المحل الهندسي $\text{Arg}(z-(a+ib))=\theta$',  # p. 184
    r'شعاع يبدأ بالنقطة $(a,b)$ ولا يشملها، ويصنع زاوية $\theta$ مع الاتجاه الموجب لمستقيم يوازي المحور الحقيقي.',
    ok(same(arg((3 + 5*I) - (1 + 3*I)), pi/4)),
    note='بدايته دائرة مفرغة. وهو نصف مستقيم وليس مستقيمًا كاملًا.')
