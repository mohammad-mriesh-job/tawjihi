"""Recall map: the slips the ministry builds its wrong options from (the 'switches' of ANALYSIS.md section 2, both semesters).
Front = the situation, back = what to check before shading."""
from sympy import I, Matrix, Rational as R, arg, cos, diff, exp, integrate, log, pi, sin, sqrt, symbols, tan
from qb import same
from map_helpers import mistake, ok, refs

x, u = symbols('x u')

mistake('m0-diameter', 'السؤال أعطى طول القُطر، والقانون فيه نصف القُطر',
        'ضعي دائرة حول كلمة «قطر» أو «نصف قطر» في السؤال، واكتبي قيمة $r$ قبل التعويض.',
        ok(same(pi*2**2*10, 40*pi)), ex=r'أسطوانة قُطر قاعدتها $4$ : مساحة القاعدة $\pi(2)^{2}=4\pi$ ، لا $16\pi$.', ref=refs('m18'))
mistake('m0-units', 'وحدات السؤال تختلف عن وحدات البدائل',
        'وحّدي الوحدات **قبل** الحل: $1\\ \\text{m}^{3}=1000\\ \\text{L}$ ، و $1\\ \\text{km}=1000\\ \\text{m}$ ، و $1\\ \\text{L}=1000\\ \\text{cm}^{3}$.',
        ok(R(50, 1000) == R(1, 20)), ex=r'$50\ \text{L/min}=0.05\ \text{m}^{3}\text{/min}$.', ref=refs('m18', 'y2025'))
mistake('m0-decreasing', 'كمية تتناقص مع الزمن: معدّل تغيّر أو معدلات مرتبطة',
        'معدّلها سالب عند التعويض. وفي الجواب اقرئي السؤال: «معدّل التغيّر» بإشارته، و«معدّل التناقص» موجب.',
        ok(diff(100 - 3*x, x) == -3), ex=r'سُلّم يهبط رأسه بمعدّل $3$ : $\frac{dy}{dt}=-3$.', ref=refs('m12'))
mistake('m0-half-quadrant', r'اختيار إشارة $\sin\frac{\theta}{2}$ أو $\cos\frac{\theta}{2}$ أو $\tan\frac{\theta}{2}$',
        r'اقسمي حدود الفترة على 2 أولًا. الإشارة من ربع $\frac{\theta}{2}$ لا من ربع $\theta$.',
        ok(tan(7*pi/8) < 0, cos(7*pi/4) > 0), ex=r'$\frac{3\pi}{2}<\theta<2\pi$ : $\frac{\theta}{2}$ بين $\frac{3\pi}{4}$ و $\pi$ ، فالظل سالب.', ref=refs('m4'))
mistake('m0-chain-factor', r'اشتقاق أو تكامل اقتران داخله $kx$',
        r'الاشتقاق **يضرب** في $k$ ، والتكامل **يقسم** على $k$. تحقّقي من التكامل باشتقاق الناتج.',
        ok(same(diff(sin(3*x), x), 3*cos(3*x)), same(diff(sin(3*x)/3, x), cos(3*x))),
        ex=r'$\frac{d}{dx}\sin 3x=3\cos 3x$ ، و $\int\cos 3x\,dx=\frac{1}{3}\sin 3x+C$.', ref=refs('m26', 'm27'))
mistake('m0-ln-a', r'أسّ أو لوغاريتم أساسه عدد غير $e$',
        r'مشتقة $a^{x}$ : ضرب في $\ln a$. تكامل $a^{x}$ : قسمة على $\ln a$. مشتقة $\log_{a}x$ : قسمة على $\ln a$.',
        ok(same(diff(3**x, x), 3**x*log(3)), same(diff(3**x/log(3), x), 3**x), same(diff(log(x)/log(3), x), 1/(x*log(3)))),
        ex=r'$\int 3^{x}\,dx=\frac{3^{x}}{\ln 3}+C$.', ref=refs('m13', 'm27'))
mistake('m0-trig-signs', r'إشارات مشتقات وتكاملات $\sin\ ,\ \cos$ وأخواتهما',
        r'مشتقات $\cos$ و $\cot$ و $\csc$ تبدأ بإشارة سالبة. وفي التكامل: $\int\sin x\,dx=-\cos x+C$ ، و $\int\csc^{2}x\,dx=-\cot x+C$ ، و $\int\csc x\cot x\,dx=-\csc x+C$.',
        ok(same(diff(-cos(x), x), sin(x)), same(diff(-cos(x)/sin(x), x), 1/sin(x)**2)), ref=refs('m9'))
mistake('m0-lower-limit', 'تعويض الحدّ السفلي في التكامل المحدود',
        r'لا تفترضي أنه صفر: $e^{0}=1$ و $\cos 0=1$ ، أما $\ln 1=0$ و $\sin 0=0$. واكتبي قوسين حول الحدّ السفلي كله.',
        ok(integrate(exp(x), (x, 0, 1)) == exp(1) - 1), ex=r'$\int_{0}^{1}e^{x}\,dx=e-1$ ، لا $e$.', ref=refs('m36'))
mistake('m0-new-limits', 'تكامل محدود بالتعويض',
        r'غيّري الحدّين مع تغيير المتغيّر، كل حدّ في مكانه، حتى لو صار السفلي أكبر. والسالب من $du$ يُستعمل مرة واحدة: إمّا يبقى أمام التكامل، وإمّا نبدّل به الحدّين.',
        ok(integrate(x*exp(x**2), (x, 0, 2)).equals(integrate(exp(u), (u, 0, 4))/2)),
        ex=r'$\int_{0}^{2}x\,e^{x^{2}}\,dx=\frac{1}{2}\int_{0}^{4}e^{u}\,du$.', ref=refs('y2024', 'y2025', 'f43q33'))
mistake('m0-distance', 'المسافة الكلية والإزاحة',
        r'المسافة: جزّئي عند أصفار $v$ واجمعي القيم المطلقة. الإزاحة: تكامل واحد بإشارته. والموقع: الإزاحة زائد الموقع الابتدائي.',
        ok(integrate(4*sin(x), (x, 0, 2*pi)) == 0, 2*integrate(4*sin(x), (x, 0, pi)) == 16),
        ex=r'$v=4\sin t$ في $[0,2\pi]$ : الإزاحة $0$ ، والمسافة $16$.', ref=refs('m30'))
mistake('m0-squares', 'حجم الدوران لمنطقة بين منحنيين',
        r'ربّعي كل اقتران وحده: $f^{2}-g^{2}$ ، لا $(f-g)^{2}$. ولا تنسي $\pi$.',
        ok(3**2 - 1**2 == 8, (3 - 1)**2 == 4))
mistake('m0-constant', 'ثابت التكامل في المعادلة التفاضلية',
        r'أضيفي $C$ لحظة التكامل، قبل عزل $y$ ، وعوّضي النقطة قبل أي تبسيط.',
        ok(same(diff(5*exp(x**3), x), 3*x**2*5*exp(x**3))),
        ex=r'$\ln|y|=x^{3}+C$ و $y(0)=5$ : $C=\ln 5$ ، فإنّ $y=5e^{x^{3}}$.', ref=refs('y2024', 'y2025'))
mistake('m0-normal', 'ميل المماس وميل العمودي',
        r'اقرئي المطلوب مرتين. ميل العمودي $-\frac{1}{m}$ : مقلوب **و**سالب معًا.',
        ok(R(2, 3)*R(-3, 2) == -1), ex=r'ميل المماس $\frac{2}{3}$ ، فميل العمودي $-\frac{3}{2}$.', ref=refs('y2025'))
mistake('m0-interval', 'حلول المعادلة المثلثية في فترة معطاة',
        'أوجدي الحلول كلها أولًا، ثم احذفي ما يقع خارج الفترة، وانتبهي: الفترة $(a,b)$ لا تشمل طرفيها، والفترة $[a,b]$ تشملهما.',
        ok(sin(5*pi/6) == R(1, 2), sin(pi/6) == R(1, 2)),
        ex=r'$\sin x=\frac{1}{2}$ في $\left(\frac{\pi}{2},\pi\right)$ : الحل الوحيد $\frac{5\pi}{6}$.', ref=refs('m7', 'm8'))
mistake('m0-center', r'مركز الدائرة أو بداية الشعاع من المعادلة',
        r'اكتبيها دائمًا في صورة $z-(a+ib)$ : الإشارات في المركز عكس الظاهرة.',
        ok(abs(-2 + 3*I + 2 - 3*I) == 0), ex=r'$|z+2-3i|=4$ : المركز $(-2,3)$.', ref=refs('m25'))
mistake('m0-strict', 'خط متّصل وخط متقطّع في المنطقة المظلّلة',
        r'متّصل: $\le$ أو $\ge$. متقطّع: $<$ أو $>$. افحصي كل حدّ وحده، فقد يختلفان في الشكل نفسه.',
        concept=True, ref=refs('m25', 'y2025'))
mistake('m0-argument', r'السعة من $\tan^{-1}\frac{b}{a}$ على الآلة الحاسبة',
        r'الآلة تعطي الربع الأول أو الرابع فقط. ارسمي النقطة: في الربع الثاني أضيفي $\pi$ ، وفي الربع الثالث اطرحي $\pi$.',
        ok(same(arg(-3 - 3*I), -3*pi/4)), ex=r'$z=-3-3i$ : الآلة تعطي $\frac{\pi}{4}$ ، والصواب $-\frac{3\pi}{4}$.', ref=refs('m24'))
mistake('m0-vector-order', r'ترتيب الحرفين في $\overrightarrow{AB}$',
        r'النهاية ناقص البداية: $B-A$. واتجاه متجه الوحدة والنسبة يتبعان الترتيب نفسه.',
        ok(Matrix([4, 1]) - Matrix([1, 3]) == Matrix([3, -2])), ex=r'$A(1,3)\ ,\ B(4,1)$ : $\overrightarrow{AB}=\langle 3,-2\rangle$ ، و $\overrightarrow{BA}=\langle -3,2\rangle$.', ref=refs('m43', 'y2025'))
mistake('m0-line-roles', r'النقطة والاتجاه في معادلة المستقيم',
        r'المضروب في $t$ هو الاتجاه. وإذا غاب أحد الحدود، مثل $\hat{j}$ ، فإحداثيه $0$ في مكانه.',
        concept=True, ex=r'$3\hat{i}-2\hat{k}=\langle 3,0,-2\rangle$.', ref=refs('m38'))
mistake('m0-variance', r'$X\sim N(\mu,\sigma^{2})$ : التباين أم الانحراف المعياري؟',
        r'العدد الثاني تباين، فخذي جذره قبل المعيارية.',
        ok(sqrt(225) == 15), ex=r'$N(105,225)$ : $\sigma=15$ ، فإنّ $P(X<96)=P(Z<-0.6)$.', ref=refs('m48'))
mistake('m0-complement', r'أي احتمال هو $p$ ؟ وهل نحتاج المتمّمة؟',
        r'حدّدي «النجاح» كما في السؤال، ثم اكتبي $p$ و $1-p$. وظلّلي على المنحنى قبل قراءة الجدول: يسار أم يمين؟',
        ok(1 - R(3, 100) == R(97, 100)), ex=r'نسبة التالف $3\%$ والسؤال عن السليم: $p=0.97$.', ref=refs('m46', 'm47'))
mistake('m0-asked', 'وصلتِ إلى قيمة موجودة في البدائل',
        'اقرئي السطر الأخير من السؤال مرة ثانية قبل التظليل: هل المطلوب هذه القيمة نفسها، أم ضعفها، أم مقلوبها، أم ثابت آخر؟',
        concept=True, ex=r'وجدتِ $p$ والمطلوب $E(X)=\frac{1}{p}$ ، أو وجدتِ $a$ والمطلوب $a+b$.')
