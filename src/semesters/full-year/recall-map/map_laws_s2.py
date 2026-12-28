"""Recall map: the laws of units 5-7 (2008 student book, semester 2; the page is in the comment)."""
from sympy import Abs, Matrix, Rational as R, acos, binomial, cos, cot, diff, exp, integrate, log, oo, pi, sin, sqrt, summation, symbols, tan
from qb import same
from map_helpers import integ, law, ok

x, t, u = symbols('x t u')
n_, m_ = symbols('n m', integer=True, positive=True)

# ============================================================== unit 5
law('l5-power', 5, r'تكاملات: $\int x^{n}\,dx\ ,\ \int\frac{1}{x}\,dx\ ,\ \int\frac{1}{ax+b}\,dx\ ,\ \int\frac{f^{\prime}(x)}{f(x)}\,dx$',  # p. 9, 14
    integ('x^{n}', r'\frac{x^{n+1}}{n+1}') + integ(r'\frac{1}{x}', r'\ln|x|') + integ(r'\frac{1}{ax+b}', r'\frac{1}{a}\ln|ax+b|')
    + r'$$\int\frac{f^{\prime}(x)}{f(x)}\,dx=\ln|f(x)|+C$$',
    ok(same(diff(log(x**2 + 5), x), 2*x/(x**2 + 5))),
    note=r'القانون الأول شرطه $n\neq -1$.')
law('l5-exp', 5, r'تكاملات أسّية: $\int e^{ax+b}\,dx$ ، و $\int k^{ax+b}\,dx$',  # p. 9
    integ('e^{ax+b}', r'\frac{1}{a}e^{ax+b}') + integ('k^{ax+b}', r'\frac{k^{ax+b}}{a\ln k}'),
    note=r'في التكامل نقسم على $a$ وعلى $\ln k$ ، وفي الاشتقاق نضرب فيهما.')
law('l5-trig', 5, r'الاقترانات المثلثية الستة التي نعرف تكاملها مباشرة: $\sin x\ ,\ \cos x\ ,\ \sec^{2}x\ ,\ \csc^{2}x\ ,\ \sec x\tan x\ ,\ \csc x\cot x$',  # p. 10-11
    integ(r'\sin x', r'-\cos x') + integ(r'\cos x', r'\sin x') + integ(r'\sec^{2}x', r'\tan x') + integ(r'\csc^{2}x', r'-\cot x')
    + integ(r'\sec x\tan x', r'\sec x') + integ(r'\csc x\cot x', r'-\csc x'),
    note=r'إذا كانت الزاوية $ax+b$ نقسم الناتج على $a$.')
law('l5-tan', 5, r'تكامل كل من $\tan x\ ,\ \cot x\ ,\ \sec x$',  # p. 15-16
    integ(r'\tan x', r'-\ln|\cos x|') + integ(r'\cot x', r'\ln|\sin x|')
    + integ(r'\sec x', r'\ln|\sec x+\tan x|'),
    note=r'كلها من نوع: البسط مشتقة المقام أو سالبها. ولتكامل $\sec x$ نضرب في $\frac{\sec x+\tan x}{\sec x+\tan x}$.')
law('l5-squares', 5, r'ماذا نكتب بدل كل مربّع قبل التكامل: $\sin^{2}x\ ,\ \cos^{2}x\ ,\ \tan^{2}x\ ,\ \cot^{2}x$ ؟',  # p. 12-13
    r'$$\sin^{2}x=\frac{1-\cos 2x}{2}\ ,\quad \cos^{2}x=\frac{1+\cos 2x}{2}$$$$\tan^{2}x=\sec^{2}x-1\ ,\quad \cot^{2}x=\csc^{2}x-1$$',
    ok(same(sin(x)**2, (1 - cos(2*x))/2), same(cos(x)**2, (1 + cos(2*x))/2), same(tan(x)**2, 1/cos(x)**2 - 1), same(cot(x)**2, 1/sin(x)**2 - 1)))
_F = lambda a_, b_: integrate(x**2 + 1, (x, a_, b_))
law('l5-definite', 5, 'خصائص التكامل المحدود: الحدّان متساويان، عكس الحدّين، تجزئة الفترة',  # p. 9, 16-17, 205
    r'$$\int_{a}^{a}f(x)\,dx=0\ ,\quad \int_{a}^{b}f(x)\,dx=-\int_{b}^{a}f(x)\,dx$$$$\int_{a}^{b}f(x)\,dx=\int_{a}^{c}f(x)\,dx+\int_{c}^{b}f(x)\,dx$$',
    ok(_F(2, 2) == 0, _F(1, 4) == -_F(4, 1), _F(1, 4) == _F(1, 2) + _F(2, 4)),
    note=r'نستعمل التجزئة عند صفر القيمة المطلقة، وعند تغيّر قاعدة الاقتران المتشعّب.')
law('l5-motion', 5, r'من السرعة $v(t)$ في الفترة $[t_1,t_2]$ : الإزاحة، والمسافة الكلية، والموقع النهائي',  # p. 19
    'الإزاحة: $\\int_{t_1}^{t_2}v(t)\\,dt$ .\nالمسافة الكلية: $\\int_{t_1}^{t_2}|v(t)|\\,dt$ .\nالموقع: $s(t_2)=s(t_1)+\\int_{t_1}^{t_2}v(t)\\,dt$ .',
    ok(integrate(sin(t), (t, 0, 2*pi)) == 0, integrate(sin(t), (t, 0, pi)) - integrate(sin(t), (t, pi, 2*pi)) == 4),
    note=r'للمسافة: نجد أصفار $v$ داخل الفترة، ثم نجمع القيم المطلقة للأجزاء.')
law('l5-substitution', 5, r'التعويض $u=g(x)$ في $\int f(g(x))\,g^{\prime}(x)\,dx$ : غير المحدود، والمحدود من $a$ إلى $b$',  # p. 27, 40
    r'$$\int f(g(x))\,g^{\prime}(x)\,dx=\int f(u)\,du$$$$\int_{a}^{b}f(g(x))\,g^{\prime}(x)\,dx=\int_{g(a)}^{g(b)}f(u)\,du$$',
    ok(integrate(2*x*sqrt(x**2 + 1), (x, 0, 1)).equals(integrate(sqrt(u), (u, 1, 2)))),
    note=r'في المحدود نغيّر الحدّين إلى قيم $u$ ، ولا نعود بعدها إلى $x$.')
law('l5-fractions', 5, r'بعد التجزئة: $\int\frac{A}{ax+b}\,dx$ ، و $\int\frac{A}{(ax+b)^{2}}\,dx$',  # p. 46-49
    integ(r'\frac{A}{ax+b}', r'\frac{A}{a}\ln|ax+b|') + integ(r'\frac{A}{(ax+b)^{2}}', r'-\frac{A}{a}\cdot\frac{1}{ax+b}'),
    note=r'الحدّ الذي مقامه $(ax+b)^{2}$ لا يعطي لوغاريتمًا، بل قوة سالبة. أما الحدّ $\frac{A}{ax+b}$ فيعطي لوغاريتمًا، حتى لو كان العامل مكرّرًا.')
law('l5-parts', 5, r'قاعدة التكامل بالأجزاء: $\int u\,dv$ ، وكيف نختار $u$ ؟',  # p. 59
    r'$$\int u\,dv=uv-\int v\,du$$نختار $u$ بالترتيب: اللوغاريتم أولًا، ثم كثير الحدود، ثم الأسّي أو المثلثي.',
    ok(same(diff(x*sin(x) + cos(x), x), x*cos(x)), same(diff(x**2/2*log(x) - x**2/4, x), x*log(x))),
    note=r'الهدف أن تكون $du$ أبسط من $u$ ، وأن نستطيع إيجاد تكامل $dv$.')
law('l5-area', 5, r'المساحة المحصورة بين منحنيي $f$ و $g$ من $x=a$ إلى $x=b$ ، حيث $f(x)\ge g(x)$',  # p. 73
    r'$$A=\int_{a}^{b}(f(x)-g(x))\,dx$$',
    ok(integrate(x - x**2, (x, 0, 1)) == R(1, 6)),
    note=r'العلوي ناقص السفلي. وإذا تقاطع المنحنيان داخل الفترة نجزّئ التكامل عند نقطة التقاطع.')
law('l5-volume', 5, r'حجم المجسّم الناتج من الدوران حول المحور $x$ : منحنى واحد، ثم منطقة بين منحنيين',  # p. 80, 82
    r'$$V=\pi\int_{a}^{b}(f(x))^{2}\,dx$$$$V=\pi\int_{a}^{b}\left((f(x))^{2}-(g(x))^{2}\right)dx$$',
    ok(integrate(pi*(x**2 - x**6), (x, 0, 1)) == 4*pi/21, integrate(pi*(4 - x**2), (x, -2, 2)) == 32*pi/3),
    note=r'$f$ هو الأبعد عن المحور $x$ ، والمنحنيان في الجهة نفسها منه. ونربّع كل اقتران وحده: لا نربّع الفرق.')
law('l5-separable', 5, r'خطوات حل المعادلة التفاضلية القابلة للفصل $\frac{dy}{dx}=f(x)\,g(y)$',  # p. 91-95
    r'$$\int\frac{1}{g(y)}\,dy=\int f(x)\,dx$$نضيف $C$ مرة واحدة بعد التكامل مباشرة، ثم نعوّض النقطة المعلومة، ثم نكتب $y$.',
    ok(same(diff(3*exp(x**2), x), 2*x*3*exp(x**2))),
    note=r'من $\ln|y|=x^{2}+C$ ينتج $y=Ae^{x^{2}}$ ، لا $y=e^{x^{2}}+C$.')

# ============================================================== unit 6
A_, B_ = Matrix([-3, 6, 1]), Matrix([4, 5, -2])
law('l6-vector', 6, r'إحداثيات المتجه $\overrightarrow{AB}$ من نقطتين، ومقداره',  # p. 112
    r'$$\overrightarrow{AB}=\langle x_2-x_1,\ y_2-y_1,\ z_2-z_1\rangle$$$$|\vec{v}|=\sqrt{v_1^{2}+v_2^{2}+v_3^{2}}$$',
    ok((B_ - A_).norm() == sqrt(59)),
    note=r'نقطة النهاية ناقص نقطة البداية: $\overrightarrow{AB}=\overrightarrow{OB}-\overrightarrow{OA}$.')
law('l6-midpoint', 6, r'إحداثيات نقطة المنتصف $M$ للقطعة $\overline{AB}$ ، وكيف نجد الطرف $B$ إذا عُلم $M$ و $A$ ؟',  # p. 110
    r'$$M\left(\frac{x_1+x_2}{2},\ \frac{y_1+y_2}{2},\ \frac{z_1+z_2}{2}\right)$$الطرف: $\overrightarrow{OB}=2\overrightarrow{OM}-\overrightarrow{OA}$.',
    ok(2*((A_ + B_)/2) - A_ == B_))
law('l6-unit', 6, r'متجه الوحدة في اتجاه $\vec{v}$ ، ومتجه مقداره $k$ في اتجاه $\vec{v}$',  # p. 118-119
    r'$$\frac{\vec{v}}{|\vec{v}|}\qquad,\qquad k\,\frac{\vec{v}}{|\vec{v}|}$$',
    ok((Matrix([1, -2, 2])*6/3).norm() == 6),
    note='إذا كان المطلوب عكس الاتجاه نضرب في سالب.')
law('l6-parallel', 6, r'شرط توازي متجهين، وشرط وقوع $A\ ,\ B\ ,\ C$ على استقامة واحدة',  # p. 124-128
    r'$$\vec{u}=k\,\vec{v}\ ,\quad k\neq 0$$الاستقامة: $\overrightarrow{AB}=k\,\overrightarrow{AC}$.',
    ok(Matrix([2, -4, 6]) == -2*Matrix([-1, 2, -3])),
    note='نسب الإحداثيات المتناظرة متساوية، ومنها نجد الثابت المجهول.')
law('l6-triangle', 6, r'قاعدة المثلث للمتجهات، وشرط أن يكون $ABCD$ متوازي أضلاع',  # p. 113
    r'$$\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$$$$\overrightarrow{AB}=\overrightarrow{DC}$$',
    ok((B_ - A_) + (Matrix([1, 1, 1]) - B_) == Matrix([1, 1, 1]) - A_),
    note=r'نغيّر الإشارة إذا سرنا عكس السهم: $\overrightarrow{BA}=-\overrightarrow{AB}$.')
law('l6-ratio', 6, r'نقطة $P$ على $\overline{AB}$ بحيث $AP:PB=m:n$ : ما $\overrightarrow{AP}$ ؟ وما $\overrightarrow{OP}$ ؟',  # p. 113-114, 126
    r'$$\overrightarrow{AP}=\frac{m}{m+n}\,\overrightarrow{AB}$$$$\overrightarrow{OP}=\overrightarrow{OA}+\frac{m}{m+n}\,\overrightarrow{AB}$$',
    ok((R(3, 4)*(B_ - A_)).norm() == 3*(R(1, 4)*(B_ - A_)).norm()),
    note=r'المقام مجموع الجزأين: إذا كان $AP=3PB$ فإنّ $\overrightarrow{AP}=\frac{3}{4}\overrightarrow{AB}$.')
law('l6-line', 6, r'المعادلة المتجهة للمستقيم: المارّ بنقطة ويوازي متجهًا، ثم المارّ بالنقطتين $A$ و $B$',  # p. 129-130
    r'$$\vec{r}=\vec{r}_0+t\,\vec{v}$$$$\vec{r}=\overrightarrow{OA}+t\,\overrightarrow{AB}$$',
    ok(A_ + 1*(B_ - A_) == B_),
    note=r'النقطة وحدها دون $t$ ، والاتجاه هو المضروب في $t$.')
law('l6-two-lines', 6, 'العلاقة بين مستقيمين في الفضاء: متوازيان، متقاطعان، متخالفان. كيف نميّزها؟',  # p. 132-135
    'الاتجاهان متوازيان: المستقيمان متوازيان (أو منطبقان).\nغير ذلك نجد $t$ و $u$ من معادلتين ونجرّبهما في الثالثة:\n'
    'إذا تحقّقت فهما متقاطعان، وإذا لم تتحقّق فهما متخالفان.', concept=True)
law('l6-dot', 6, r'الضرب القياسي $\vec{v}\cdot\vec{w}$ بالإحداثيات، وبالمقدارين والزاوية بينهما',  # p. 141-143
    r'$$\vec{v}\cdot\vec{w}=v_1w_1+v_2w_2+v_3w_3$$$$\vec{v}\cdot\vec{w}=|\vec{v}|\,|\vec{w}|\cos\theta$$',
    ok(Matrix([5, -2, 1]).dot(Matrix([-3, 1, 4])) == -13, same(cos(pi/3)*2*2, 2)),
    note=r'الناتج عدد وليس متجهًا. و $\vec{v}\cdot\vec{v}=|\vec{v}|^{2}$.')
law('l6-angle', 6, r'قياس الزاوية بين متجهين، ودلالة إشارة $\vec{v}\cdot\vec{w}$',  # p. 143
    r'$$\cos\theta=\frac{\vec{v}\cdot\vec{w}}{|\vec{v}|\,|\vec{w}|}$$موجب: حادّة. سالب: منفرجة. صفر: قائمة (متعامدان).',
    ok(Abs(acos(-13/sqrt(780.0))*180/pi - 117.7) < 0.1),
    note=r'إذا كان المطلوب الزاوية **الحادّة** بين مستقيمين وظهرت منفرجة نطرحها من $180^{\circ}$.')
_PF = Matrix([1 + t, t, 2]) - Matrix([3, 0, 2])  # from P(3, 0, 2) to the line (1, 0, 2) + t(1, 1, 0)
law('l6-foot', 6, r'مسقط العمود $F$ من النقطة $P$ على مستقيم اتجاهه $\vec{v}$ ، والبعد بينهما',  # p. 147-149
    r'نكتب $F$ بدلالة $t$ من معادلة المستقيم، ثم:$$\overrightarrow{PF}\cdot\vec{v}=0$$البعد هو $|\overrightarrow{PF}|$.',
    ok(_PF.subs(t, 1).dot(Matrix([1, 1, 0])) == 0, _PF.subs(t, 1).norm() == sqrt(2), diff(_PF.dot(_PF), t).subs(t, 1) == 0),
    note=r'نضرب في اتجاه المستقيم $\vec{v}$ ، لا في متجه موقع نقطة عليه.')
law('l6-area', 6, r'مساحة المثلث $ABC$ من متجهين',  # p. 145-147
    r'$$\frac{1}{2}\,|\overrightarrow{AB}|\,|\overrightarrow{AC}|\sin\theta$$',
    ok(same(sin(acos(R(3, 5))), R(4, 5))),
    note=r'المتجهان من الرأس نفسه. ومن $\cos\theta$ نجد $\sin\theta=\sqrt{1-\cos^{2}\theta}$.')

# ============================================================== unit 7
_geo = lambda p_, k_: p_*(1 - p_)**(k_ - 1)
_bin = lambda N_, p_, k_: binomial(N_, k_)*p_**k_*(1 - p_)**(N_ - k_)
p0 = R(1, 4)
law('l7-conditions', 7, 'الشروط الثلاثة المشتركة بين التجربة الهندسية وذات الحدّين، والشرط الذي يميّز كلًّا منهما',  # p. 161, 166
    'المشترك: محاولات مستقلة ومتكرّرة، ونجاح أو فشل، واحتمال النجاح ثابت.\nالهندسية: نتوقف عند أول نجاح.\nذات الحدّين: عدد المحاولات محدّد من البداية.',
    concept=True, note='السحب دون إرجاع يُفقد التجربة الاستقلال، فلا تكون أيًّا منهما.')
law('l7-geometric', 7, r'التوزيع الهندسي $X\sim Geo(p)$ : القيم، و $P(X=x)$ ، و $E(X)$',  # p. 162, 165
    r'$$P(X=x)=p(1-p)^{x-1}\ ,\quad x=1,2,3,\ldots$$$$E(X)=\frac{1}{p}$$',
    ok(summation(_geo(p0, n_), (n_, 1, oo)) == 1, summation(n_*_geo(p0, n_), (n_, 1, oo)) == 4))
law('l7-geometric-tail', 7, r'التوزيع الهندسي: $P(X>k)$ ، و $P(X\le k)$',  # p. 163-164
    r'$$P(X>k)=(1-p)^{k}$$$$P(X\le k)=1-(1-p)^{k}$$',
    ok(1 - sum(_geo(p0, k_) for k_ in range(1, 6)) == (1 - p0)**5),
    note=r'أكثر من $k$ محاولة تعني: أول $k$ محاولات كلها فشل. و $P(X\ge k)=(1-p)^{k-1}$.')
law('l7-binomial', 7, r'توزيع ذي الحدّين $X\sim B(n,p)$ : القيم، و $P(X=r)$',  # p. 168
    r'$$P(X=r)=\binom{n}{r}p^{r}(1-p)^{n-r}\ ,\quad r=0,1,\ldots,n$$',
    ok(sum(_bin(6, p0, k_) for k_ in range(7)) == 1),
    note='مجموع الأسّين يساوي عدد المحاولات دائمًا.')
law('l7-binomial-mean', 7, r'توزيع ذي الحدّين: التوقّع، والتباين، والانحراف المعياري',  # p. 171-172
    r'$$E(X)=np\ ,\quad \text{Var}(X)=np(1-p)$$$$\sigma=\sqrt{np(1-p)}$$',
    ok(sum(k_*_bin(6, p0, k_) for k_ in range(7)) == 6*p0, sum(k_**2*_bin(6, p0, k_) for k_ in range(7)) - (6*p0)**2 == 6*p0*(1 - p0)),
    note=r'إذا عُلم التوقّع والتباين: $\frac{\text{Var}(X)}{E(X)}=1-p$.')
law('l7-at-least', 7, r'ذو الحدّين: احتمال نجاح واحد **على الأقل** في $n$ محاولة',  # p. 169
    r'$$P(X\ge 1)=1-(1-p)^{n}$$',
    ok(sum(_bin(6, p0, k_) for k_ in range(1, 7)) == 1 - (1 - p0)**6),
    note='المتمّمة أسرع كلما كان عدد الحالات المستبعدة أقل.')
law('l7-curve', 7, r'خصائص المنحنى الطبيعي، وأثر زيادة $\mu$ وأثر زيادة $\sigma$',  # p. 177
    'متّصل يشبه الجرس، ومتماثل حول الوسط، والوسط = الوسيط = المنوال، والمساحة تحته 1، ويقترب من المحور ولا يمسّه.\n'
    'زيادة $\\mu$ تزيحه إلى اليمين.\nزيادة $\\sigma$ تجعله أوسع انتشارًا.', concept=True)
law('l7-empirical', 7, 'القاعدة التجريبية: النسب الثلاث، ونسبة كل شريحة من الوسط إلى الطرف',  # p. 178
    r'$$\mu\pm\sigma:\ 68\%\ ,\quad \mu\pm2\sigma:\ 95\%\ ,\quad \mu\pm3\sigma:\ 99.7\%$$الشرائح من الوسط إلى الخارج: $34\%$ ثم $13.5\%$ ثم $2.35\%$ ثم $0.15\%$.',
    ok(2*34 == 68, 2*(34 + R(27, 2)) == 95, 2*(34 + R(27, 2) + R(235, 100)) == R(997, 10), 34 + R(27, 2) + R(235, 100) + R(15, 100) == 50),
    note='كل جهة من الوسط مجموعها 50%.')
law('l7-standard', 7, r'إذا كان $X\sim N(\mu,\sigma^{2})$ ، فما القيمة المعيارية $z$ ؟ وكيف نعود منها إلى $x$ ؟',  # p. 188-190
    r'$$z=\frac{x-\mu}{\sigma}\qquad,\qquad x=\mu+z\sigma$$',
    ok(R(96 - 105, 15) == R(-3, 5)),
    note=r'العدد الثاني في $N(\mu,\sigma^{2})$ هو التباين: في $N(105,225)$ يكون $\sigma=15$.')
law('l7-table', 7, r'قواعد الجدول حيث $z>0$ : $P(Z>z)\ ,\ P(Z<-z)\ ,\ P(Z>-z)\ ,\ P(z_1<Z<z_2)$',  # p. 183-184
    r'$$P(Z>z)=1-P(Z<z)$$$$P(Z<-z)=1-P(Z<z)$$$$P(Z>-z)=P(Z<z)$$$$P(z_1<Z<z_2)=P(Z<z_2)-P(Z<z_1)$$',
    ok(Abs((1 - 0.9599) - 0.0401) < 1e-9),
    note=r'الجدول يعطي المساحة **يسار** $z$ الموجبة فقط.')
law('l7-inverse', 7, r'من الاحتمال إلى $z$ : متى تكون $z$ سالبة؟ وماذا نقرأ من الجدول إذا لم نجد القيمة؟',  # p. 190-193
    'إذا كانت المساحة يسار القيمة أقل من 0.5 فإنّ $z$ سالبة، ونقرأ من الجدول متمّمة المساحة.\nإذا لم نجد القيمة نأخذ أقرب قيمة **أقل** منها.',
    concept=True, note=r'مثال الكتاب: عند $0.98$ نقرأ $0.9798$ ، أي $z=2.05$.')
