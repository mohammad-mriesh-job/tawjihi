"""The sheet of each unit (one page): the lessons of the 2008 book in short lines, each lesson with its cards. To be read first, then
covered and recalled. Formulas printed through eqi / dvi / integi are parsed and checked; ok() checks the rest on numbers."""
from sympy import Rational as R, binomial, cos, diff, exp, log, pi, sin, sqrt, symbols
from qb import same
import map_more_s2   # noqa: F401  (every card exists before check_sheets)
from map_helpers import check_sheets, dvi, eqi, integi, lesson, ok, sheet

x = symbols('x')
S_ = ' ، '

# ============================================================== unit 1
sheet(1, 'أول سؤال: هل المطلوب **باقٍ أو عامل** (عوّضي الصفر)، أم **تجزئة كسر** (قارني الدرجتين ثم حلّلي المقام)؟',
  lesson('u1-l1', [
    ('علاقة القسمة', r'$P(x)=D(x)\,q(x)+r(x)$ ، ودرجة الباقي أقل من درجة المقسوم عليه، ودرجة الناتج فرق الدرجتين.'),
    (r'الباقي على $(x-c)$ وعلى $(ax-b)$', r'$P(c)$ ، و $P\left(\frac{b}{a}\right)$. على $(x+2)$ نعوّض $-2$.'),
    (r'$(ax-b)$ عامل', r'$P\left(\frac{b}{a}\right)=0$ ، وهذه معادلة تعطي الثابت المجهول.'),
    (r'المقسوم عليه تربيعي', r'الباقي $ax+b$ ، وصفرا المقسوم عليه يعطيان معادلتين.'),
    ('الأصفار النسبية المحتملة', r'$\frac{p}{q}$ : $p$ من عوامل الحدّ الثابت، و $q$ من عوامل المعامل الرئيس. إذا كان الحدّ الثابت صفرًا فأخرجي $x$ أولًا.'),
    ('معادلة وأحد جذورها معلوم', 'الحدود كلها في طرف واحد، ثم قسمة على عامل الجذر، ثم حلّ التربيعي بالتحليل أو بالقانون العام.'),
    ('من الرسم', r'يقطع المحور $x$ : عامل بسيط. يمسّه: عامل مربّع. والمعامل من نقطة مثل $f(0)$.'),
    ('التحليل', eqi('a^{2}-b^{2}=(a-b)(a+b)') + S_ + eqi('a^{3}-b^{3}=(a-b)(a^{2}+ab+b^{2})') + S_ + eqi('a^{3}+b^{3}=(a+b)(a^{2}-ab+b^{2})')),
   ], 'l1-remainder l1-factor l1-rational-zeros l1-division l1-factoring l1-quadratic i1-known-root i1-two-remainders i1-unknowns i1-graph '
      'i1-high-power i1-volume'),
  lesson('u1-l2', [
    ('قبل التجزئة', 'درجة البسط أكبر من درجة المقام أو تساويها: قسمة أولًا. ثم حلّلي المقام تحليلًا كاملًا.'),
    ('عوامل خطية مختلفة', r'$\frac{A}{ax+b}+\frac{B}{cx+d}$'),
    ('عامل خطي مكرّر', r'$\frac{A}{x-a}+\frac{B}{(x-a)^{2}}$ ، وكذلك لكل قوة حتى الأعلى.'),
    ('عامل تربيعي لا يُحلَّل', r'بسطه خطي: $\frac{Bx+C}{x^{2}+c}$'),
    ('إيجاد الثوابت', 'اضربي في المقام كله، ثم عوّضي أصفار العوامل، وما بقي فمن مقارنة المعاملات أو من تعويض عدد آخر.'),
    ('تأكّدي', 'عدد الثوابت يساوي درجة المقام.'),
   ], 'l1-pf-linear l1-pf-repeated l1-pf-quadratic l1-pf-improper l1-pf-mixed i1-one-constant'))

# ============================================================== unit 2
sheet(2, 'أول سؤال: **تبسيط** (حوّلي إلى الجيب وجيب التمام)، أم **قيمة** (الربع أولًا ثم المتطابقة)، أم **معادلة** (وحّدي الزاوية ثم النسبة)؟',
  lesson('u2-l1', [
    ('النسبية والمقلوب', eqi(r'\tan\theta=\frac{\sin\theta}{\cos\theta}') + S_ + eqi(r'\cot\theta=\frac{\cos\theta}{\sin\theta}') + S_ + eqi(r'\sec\theta=\frac{1}{\cos\theta}') + S_ + eqi(r'\csc\theta=\frac{1}{\sin\theta}')),
    ('فيثاغورس', eqi(r'\sin^{2}\theta+\cos^{2}\theta=1') + S_ + eqi(r'1+\tan^{2}\theta=\sec^{2}\theta') + S_ + eqi(r'1+\cot^{2}\theta=\csc^{2}\theta')),
    ('المتتامتان والسالبة', eqi(r'\sin(\frac{\pi}{2}-\theta)=\cos\theta') + S_ + eqi(r'\sin(-\theta)=-\sin\theta') + S_ + eqi(r'\cos(-\theta)=\cos\theta') + S_ + eqi(r'\tan(-\theta)=-\tan\theta')),
    ('الموجب في كل ربع', r'الأول: الكل. الثاني: $\sin$. الثالث: $\tan$. الرابع: $\cos$. ومقلوب كل نسبة معها.'),
    ('المجموع والفرق', r'$\sin(a\pm b)=\sin a\cos b\pm\cos a\sin b$ ، $\cos(a\pm b)=\cos a\cos b\mp\sin a\sin b$'),
    ('ظل المجموع', eqi(r'\tan(a+b)=\frac{\tan a+\tan b}{1-\tan a\tan b}') + ' ، ومنها ' + eqi(r'\tan(\frac{\pi}{4}+x)=\frac{1+\tan x}{1-\tan x}')),
    ('قيمة دقيقة', r'$75^{\circ}=45^{\circ}+30^{\circ}$ ، $15^{\circ}=45^{\circ}-30^{\circ}$ ، $105^{\circ}=60^{\circ}+45^{\circ}$ ، ثم قانون المجموع.'),
    ('أبسط صورة', r'كل شيء إلى $\sin$ و $\cos$ ، ثم توحيد المقامات، ثم فيثاغورس أو عامل مشترك. ومقام مثل $1-\sin x$ : اضربي في المرافق.'),
    ('الراديان والقطاع', r'$180^{\circ}=\pi$ ، طول القوس $s=r\theta$ ، ومساحة القطاع $\frac{1}{2}r^{2}\theta$ ، والزاوية بالراديان.' + ok(same(R(1, 2)*2*pi, pi))),
   ], 'l2-reciprocal l2-pythagoras l2-cofunction l2-negative l2-quadrants l2-sum l2-tan-sum l2-special l2-reference l2-point i2-simplify '
      'i2-conjugate i2-exact i2-two-angles'),
  lesson('u2-l2', [
    ('ضعف الزاوية', eqi(r'\sin 2\theta=2\sin\theta\cos\theta') + S_ + eqi(r'\cos 2\theta=\cos^{2}\theta-\sin^{2}\theta=2\cos^{2}\theta-1=1-2\sin^{2}\theta') + S_ + eqi(r'\tan 2\theta=\frac{2\tan\theta}{1-\tan^{2}\theta}')),
    ('تقليص القوة', eqi(r'\sin^{2}\theta=\frac{1-\cos 2\theta}{2}') + S_ + eqi(r'\cos^{2}\theta=\frac{1+\cos 2\theta}{2}')),
    ('نصف الزاوية', r'$\sin\frac{\theta}{2}=\pm\sqrt{\frac{1-\cos\theta}{2}}$ ، $\cos\frac{\theta}{2}=\pm\sqrt{\frac{1+\cos\theta}{2}}$ ، والإشارة من ربع $\frac{\theta}{2}$.'),
    ('ضرب إلى مجموع', eqi(r'\sin a\cos b=\frac{1}{2}(\sin(a-b)+\sin(a+b))') + S_ + eqi(r'\cos a\cos b=\frac{1}{2}(\cos(a-b)+\cos(a+b))') + S_ + eqi(r'\sin a\sin b=\frac{1}{2}(\cos(a-b)-\cos(a+b))')),
    ('مجموع إلى ضرب', eqi(r'\sin a+\sin b=2\sin(\frac{a+b}{2})\cos(\frac{a-b}{2})') + S_ + eqi(r'\cos a+\cos b=2\cos(\frac{a+b}{2})\cos(\frac{a-b}{2})') + S_ + eqi(r'\cos a-\cos b=-2\sin(\frac{a+b}{2})\sin(\frac{a-b}{2})')),
    (r'$\sin x\pm\cos x=k$', r'ربّعي: $1\pm\sin 2x=k^{2}$.' + ok(same((sin(x) + cos(x))**2, 1 + sin(2*x)))),
    ('نسبة وربع معلومان', r'أوجدي $\sin\theta$ و $\cos\theta$ بإشارة الربع، ثم عوّضي.'),
   ], 'l2-double l2-power l2-half l2-product l2-to-product i2-quadrant i2-square i2-sum-product i2-backwards'),
  lesson('u2-l3', [
    ('الحل الآخر في الدورة', r'$\sin$ : $\pi-\alpha$. $\cos$ : $2\pi-\alpha$. $\tan$ : لا يوجد آخر، والدورة $\pi$.'),
    ('الحل العام', r'أضيفي $2k\pi$ للجيب وجيب التمام، و $k\pi$ للظل.'),
    (r'الزاوية $kx$', r'وسّعي الفترة $k$ مرة، واكتبي كل قيم $kx$ ، ثم اقسمي في آخر خطوة.'),
    ('نسبتان أو زاويتان', r'زاوية واحدة، ثم نسبة واحدة، ثم تحليل. ارفضي كل قيمة للجيب أو جيب التمام خارج $[-1,1]$.'),
    ('عامل مشترك', 'أخرجيه ولا تقسمي عليه.'),
    ('مقلوب نسبة', r'$\sec x=k$ تعني $\cos x=\frac{1}{k}$ ، و $\csc x=k$ تعني $\sin x=\frac{1}{k}$.'),
    ('بعد التربيع', 'تحقّقي من كل حلّ في المعادلة الأصلية.'),
    ('قيمة ليست لزاوية خاصة', r'$\sin^{-1}$ أو $\cos^{-1}$ أو $\tan^{-1}$ ، ثم الحل الآخر كالمعتاد.'),
   ], 'l2-equations i2-mixed i2-multiple i2-common i2-squared-equation i2-general'))

# ============================================================== unit 3
sheet(3, 'أول سؤال: **ما نوع القاعدة؟** ضرب، قسمة، سلسلة، ضمني، وسيطي. بسّطي قبل الاشتقاق كلما أمكن. وفي المعدلات المرتبطة: اكتبي العلاقة أولًا.',
  lesson('u3-l1', [
    ('القواعد', dvi('x^{n}', 'n x^{n-1}') + S_ + dvi('e^{x}', 'e^{x}') + S_ + dvi('a^{x}', r'a^{x}\ln a') + S_ + dvi(r'\ln x', r'\frac{1}{x}') + S_ + dvi(r'\log_{a}x', r'\frac{1}{x\ln a}') + S_ + dvi(r'\sin x', r'\cos x') + S_ + dvi(r'\cos x', r'-\sin x')),
    ('تبسيط أولًا', r'الجذر أسّ: $\sqrt[3]{x^{2}}=x^{\frac{2}{3}}$. واللوغاريتم: $\ln\frac{xy}{z}=\ln x+\ln y-\ln z$ ، و $\ln x^{p}=p\ln x$.'),
    ('المماس', r'$y-f(a)=f^{\prime}(a)(x-a)$. يوازي مستقيمًا: الميلان متساويان. أفقي: $f^{\prime}(a)=0$.'),
    ('العمودي على المماس', r'ميله $-\frac{1}{f^{\prime}(a)}$ ، وإذا كان المماس أفقيًّا فمعادلة العمودي $x=a$.'),
    ('الحركة', r'$v=s^{\prime}$ ، $a=v^{\prime}$. السكون $v=0$. القياسية $|v|$. العودة إلى البداية $s(t)=s(0)$. الأرض $s=0$ ، والسرعة عندها سالبة.'),
    ('الاتجاه', r'موجب حيث $v>0$ ، وسالب حيث $v<0$. يتغيّر الاتجاه إذا تغيّرت إشارة $v$.'),
   ], 'l3-exp-log l3-log-laws l3-tangent l3-motion l3-power l3-log-basics i3-log i3-parallel i3-outside i3-horizontal i3-rest i3-constant '
      'i3-return i3-ground i3-intercept'),
  lesson('u3-l2', [
    ('ضرب وقسمة', r'$(fg)^{\prime}=fg^{\prime}+gf^{\prime}$ ، $\left(\frac{f}{g}\right)^{\prime}=\frac{gf^{\prime}-fg^{\prime}}{g^{2}}$ ، $\left(\frac{1}{f}\right)^{\prime}=\frac{-f^{\prime}}{f^{2}}$'),
    ('بقية النسب', dvi(r'\tan x', r'\sec^{2}x') + S_ + dvi(r'\cot x', r'-\csc^{2}x') + S_ + dvi(r'\sec x', r'\sec x\tan x') + S_ + dvi(r'\csc x', r'-\csc x\cot x')),
    ('العليا', r'مشتقات $\sin x$ دورة من أربع. والمشتقة ذات الرتبة $n$ للاقتران $e^{kx}$ هي $k^{n}e^{kx}$.'),
    ('من الرسم', 'القاعدة بالرموز أولًا، ثم القيمة من ارتفاع المنحنى والمشتقة من ميل القطعة.'),
    ('مسألة من الحياة', 'المعدّل هو المشتقة عند اللحظة: إشارته، ثم وحدته (وحدة الكمية لكل وحدة زمن).'),
   ], 'l3-trig l3-product l3-higher i3-graphs i3-combination i3-context'),
  lesson('u3-l3', [
    ('قاعدة السلسلة', r'$(f(g(x)))^{\prime}=f^{\prime}(g(x))\cdot g^{\prime}(x)$'),
    (r'كل قاعدة مع $u$ بدل $x$', r'$(e^{u})^{\prime}=u^{\prime}e^{u}$ ، $(a^{u})^{\prime}=u^{\prime}a^{u}\ln a$ ، $(\ln u)^{\prime}=\frac{u^{\prime}}{u}$ ، $(\log_{a}u)^{\prime}=\frac{u^{\prime}}{u\ln a}$ ، $(\sin u)^{\prime}=u^{\prime}\cos u$ ، $(\sqrt{u})^{\prime}=\frac{u^{\prime}}{2\sqrt{u}}$'
     + ok(same(diff(5**(x**2), x), 2*x*5**(x**2)*log(5)), same(diff(log(x**2 + 1)/log(3), x), 2*x/((x**2 + 1)*log(3))), same(diff(sqrt(x**2 + 1), x), 2*x/(2*sqrt(x**2 + 1))))),
    (r'قوة مثل $\cos^{3}5x$', r'ثلاث طبقات: $3\cos^{2}5x\cdot(-\sin 5x)\cdot 5$.' + ok(same(diff(cos(5*x)**3, x), 3*cos(5*x)**2*(-sin(5*x))*5))),
    ('الوسيطية', r'$\frac{dy}{dx}=\frac{dy/dt}{dx/dt}$ ، والثانية: مشتقة $\frac{dy}{dx}$ بالنسبة إلى $t$ ثم القسمة على $\frac{dx}{dt}$ مرة أخرى.'),
    ('نقطة أو مماس خاص', r'أوجدي $t$ أولًا. أفقي: $\frac{dy}{dt}=0$. رأسي: $\frac{dx}{dt}=0$.'),
   ], 'l3-chain l3-parametric i3-composite i3-parametric-point'),
  lesson('u3-l4', [
    ('الاشتقاق الضمني', r'مشتقة $y^{n}$ : $ny^{n-1}\frac{dy}{dx}$. ومشتقة $xy$ : $x\frac{dy}{dx}+y$. اجمعي حدود $\frac{dy}{dx}$ في طرف.'),
    ('الميل عند نقطة', 'الإحداثي الناقص من العلاقة الأصلية، ثم التعويض بعد الاشتقاق مباشرة.'),
    ('المشتقة الثانية', r'اشتقّي $\frac{dy}{dx}$ وعوّضيها، ثم استعملي العلاقة الأصلية للاختصار.'),
    (r'الأساس والأسّ متغيّران', r'$\ln$ للطرفين: من $y=x^{x}$ ينتج $\frac{dy}{dx}=x^{x}(\ln x+1)$.' + ok(same(diff(x**x, x), x**x*(log(x) + 1)))),
   ], 'l3-implicit i3-second-implicit i3-implicit-point i3-power-tower'),
  lesson('u3-l5', [
    ('الخطوات', r'رسم، ثم المعلوم والمطلوب، ثم العلاقة، ثم الاشتقاق بالنسبة إلى $t$ ، ثم التعويض، ثم الوحدة.'),
    ('الدائرة', r'$\frac{dA}{dt}=2\pi r\frac{dr}{dt}$ ، $\frac{dC}{dt}=2\pi\frac{dr}{dt}$'),
    ('الكرة', r'$\frac{dV}{dt}=4\pi r^{2}\frac{dr}{dt}$ ، $\frac{dS}{dt}=8\pi r\frac{dr}{dt}$' + ok(same(diff(R(4, 3)*pi*x**3, x), 4*pi*x**2), same(diff(4*pi*x**2, x), 8*pi*x))),
    ('المكعب', r'$\frac{dV}{dt}=3x^{2}\frac{dx}{dt}$ ، $\frac{dS}{dt}=12x\frac{dx}{dt}$' + ok(same(diff(6*x**2, x), 12*x))),
    ('خزّان أسطواني', r'$r$ ثابت: $\frac{dV}{dt}=\pi r^{2}\frac{dh}{dt}$'),
    ('مخروط', r'$r$ بدلالة $h$ من التشابه أو من النسبة، ثم الاشتقاق.'),
    ('مثلث قائم (سُلّم، طريقان)', r'$x\frac{dx}{dt}+y\frac{dy}{dt}=z\frac{dz}{dt}$'),
    ('زاوية ارتفاع', r'$\tan\theta=\frac{h}{d}$ : $\sec^{2}\theta\,\frac{d\theta}{dt}=\frac{1}{d}\frac{dh}{dt}$ حيث $d$ ثابت.'),
    ('مثلث ضلعاه ثابتان', r'$\frac{dA}{dt}=\frac{1}{2}ab\cos\theta\frac{d\theta}{dt}$ ، والضلع الثالث من $c^{2}=a^{2}+b^{2}-2ab\cos\theta$.'),
    ('ظلّ أو مصباح', 'تشابه مثلثين يعطي العلاقة بين الطولين.'),
    ('دوران', r'كل دورة $2\pi$ راديان: $n$ دورة في الدقيقة تعني $\frac{d\theta}{dt}=2\pi n$.'),
   ], 'l3-related l3-solids l3-triangle l3-surface i3-cone i3-angle i3-pythagoras i3-cylinder i3-bridge i3-elapsed i3-on-curve i3-triangle-angle'))

# ============================================================== unit 4
sheet(4, 'أول خطوة دائمًا: **ارسمي النقطة أو المركز** في المستوى المركّب، فالربع يحسم إشارة السعة، والمركز يحسم شكل المعادلة.',
  lesson('u4-l1', [
    (r'قوى $i$', r'$i^{2}=-1$ ، $i^{3}=-i$ ، $i^{4}=1$ ، والباقي من القسمة على 4. و $\sqrt{-a}=i\sqrt{a}$ قبل أي ضرب.'),
    ('المقياس والمرافق', r'$|z|=\sqrt{a^{2}+b^{2}}$ ، $\bar{z}=a-ib$ ، $z\bar{z}=|z|^{2}$'),
    ('السعة في كل ربع', r'الأول $\alpha$ ، الثاني $\pi-\alpha$ ، الثالث $-(\pi-\alpha)$ ، الرابع $-\alpha$ ، حيث $\tan\alpha=\left|\frac{b}{a}\right|$.'),
    ('على المحاور', r'موجب حقيقي $0$ ، سالب حقيقي $\pi$ ، $i$ سعته $\frac{\pi}{2}$ ، $-i$ سعته $-\frac{\pi}{2}$.'),
    ('الصورة المثلثية', r'$z=r(\cos\theta+i\sin\theta)$ حيث $r>0$. إشارة سالبة بين الحدّين: غيّري إشارة الزاوية.'),
    ('تساوي عددين', 'الحقيقي يساوي الحقيقي، والتخيّلي يساوي التخيّلي.'),
    ('الزاوية بين عددين', r'فرق السعتين، وإذا زاد على $\pi$ فاطرحيه من $2\pi$.'),
   ], 'l4-powers l4-modulus l4-argument l4-polar l4-equality i4-constant-arg i4-angle-between i4-minus-form i4-modulus-constant i4-swap'),
  lesson('u4-l2', [
    ('القسمة', 'ضرب البسط والمقام في مرافق المقام.'),
    ('ضرب وقسمة بالصورة المثلثية', r'ضرب: $r_1r_2$ والسعة $\theta_1+\theta_2$. قسمة: $\frac{r_1}{r_2}$ والسعة $\theta_1-\theta_2$. أعيدي الزاوية إلى $(-\pi,\pi]$.'),
    ('المقياس', r'$|zw|=|z||w|$ ، $\left|\frac{z}{w}\right|=\frac{|z|}{|w|}$ ، $|z^{n}|=|z|^{n}$'),
    (r'الجذر التربيعي للعدد $a+ib$', r'$x^{2}-y^{2}=a$ ، $2xy=b$ ، $x^{2}+y^{2}=|a+ib|$ ، والجذران متعاكسان.'),
    (r'$z$ و $\bar{z}$ معًا', r'$z=x+iy$ ثم مساواة الجزأين.'),
    ('ناتج حقيقي أو تخيّلي', 'بعد الضرب في المرافق: التخيّلي صفر، أو الحقيقي صفر.'),
    ('معاملات حقيقية وجذر مركّب', r'المرافق جذر أيضًا، والمعادلة: مربع $x$ ناقص المجموع في $x$ زائد حاصل الضرب يساوي صفرًا. ومعادلة من الدرجة $n$ لها $n$ جذرًا مع التكرار.'),
   ], 'l4-polar-product l4-properties l4-division l4-sqrt l4-conjugate-roots i4-real i4-conjugate i4-real-coefficients i4-denominator i4-power '
      'i4-root-constant i4-sum-squares'),
  lesson('u4-l3', [
    (r'$|z-z_0|=r$', r'دائرة مركزها $z_0$. أصغر من $r$ : داخلها. أكبر: خارجها.'),
    (r'$|z-z_1|=|z-z_2|$', r'المنصّف العمودي. وفي المتباينة: جهة النقطة الأقرب.'),
    (r'$\text{Arg}(z-z_0)=\theta$', r'شعاع يبدأ من $z_0$ ولا يشملها.'),
    ('الإشارة داخل المقياس', r'$|z+2-3i|$ تعني المركز $(-2,3)$.'),
    ('الخط', r'متّصل مع $\le$ و $\ge$ ، ومتقطّع مع $<$ و $>$. افحصي كل حدّ وحده.'),
    ('بين دائرتين أو قطاع', r'$r_1\le|z-z_0|\le r_2$ ، و $\theta_1\le\text{Arg}(z-z_0)\le\theta_2$ ، ثم جرّبي نقطة.'),
    ('أكبر وأصغر مقياس على دائرة', r'بُعد المركز عن الأصل $\pm r$.'),
    ('أكبر وأصغر سعة على دائرة', r'سعة المركز $\pm\sin^{-1}\frac{r}{d}$ ، حيث $d$ بُعد المركز عن الأصل.'),
   ], 'l4-circle l4-bisector l4-ray i4-region i4-extreme i4-intersection i4-bisector-line i4-annulus'))

# ============================================================== unit 5
sheet(5, 'لكل تكامل أربعة أسئلة بالترتيب: **تبسيط؟** ثم **داخل ومشتقته؟** (تعويض) ثم **كسر يتحلّل مقامه؟** (كسور جزئية) ثم **ضرب نوعين أو لوغاريتم؟** (أجزاء). وكل تكامل غير محدود ينتهي بالثابت $C$.',
  lesson('u5-l1', [
    ('قوى ولوغاريتم', integi('x^{n}', r'\frac{x^{n+1}}{n+1}') + S_ + integi(r'\frac{1}{x}', r'\ln|x|') + S_ + r'$\int\frac{f^{\prime}}{f}\,dx=\ln|f|$'),
    ('أسّي', integi('e^{ax+b}', r'\frac{1}{a}e^{ax+b}') + S_ + integi('k^{ax+b}', r'\frac{k^{ax+b}}{a\ln k}')),
    ('مثلثي', integi(r'\sin x', r'-\cos x') + S_ + integi(r'\cos x', r'\sin x') + S_ + integi(r'\sec^{2}x', r'\tan x') + S_ + integi(r'\csc^{2}x', r'-\cot x') + S_ + integi(r'\sec x\tan x', r'\sec x') + S_ + integi(r'\csc x\cot x', r'-\csc x')),
    ('لوغاريتمية', integi(r'\tan x', r'-\ln|\cos x|') + S_ + integi(r'\cot x', r'\ln|\sin x|') + S_ + integi(r'\sec x', r'\ln|\sec x+\tan x|') + S_ + integi(r'\csc x', r'-\ln|\csc x+\cot x|')),
    ('المربعات', r'$\sin^{2}$ و $\cos^{2}$ : تقليص القوة. ' + eqi(r'\tan^{2}x=\sec^{2}x-1') + S_ + eqi(r'\cot^{2}x=\csc^{2}x-1')),
    ('ضرب جيب في جيب تمام', eqi(r'\sin kx\cos kx=\frac{1}{2}\sin 2kx') + ' ، وزاويتان مختلفتان: ضرب إلى مجموع.'),
    ('المحدود', r'$\int_{a}^{b}=-\int_{b}^{a}$ ، $\int_{a}^{b}=\int_{a}^{c}+\int_{c}^{b}$ ، $\int_{a}^{b}k\,dx=k(b-a)$ ، وبالاقتران الأصلي $F(b)-F(a)$.'),
    ('قيمة مطلقة أو متشعّب', 'جزّئي عند الصفر أو عند نقطة التشعّب.'),
    ('مشتقة ونقطة', r'كاملي ثم أوجدي $C$ من النقطة.'),
    ('الحركة', r'الإزاحة $\int v\,dt$ ، المسافة $\int|v|\,dt$ ، الموقع = الابتدائي + الإزاحة. ومن منحنى السرعة: مساحات.'),
   ], 'l5-power l5-exp l5-trig l5-tan l5-squares l5-definite l5-motion l5-linear-power l5-linearity i5-log i5-first-simplify i5-absolute '
      'i5-vt-graph i5-initial i5-method i5-sin-cos i5-trig-denominator i5-figure-areas i5-antiderivative i5-rate'),
  lesson('u5-l2', [
    ('متى نستعمله', 'اقتران داخلي، ومشتقته (أو مضاعفها) موجودة خارجه.'),
    ('في المحدود', r'غيّري الحدّين إلى قيم $u$ ولا تعودي إلى $x$.'),
    (r'بقي $x$', r'من فرضية $u$ نفسها: $u=x+1$ تعطي $x=u-1$.'),
    ('قوة فردية للجيب أو جيب التمام', r'افصلي عاملًا واحدًا، والباقي بفيثاغورس، و $u$ النسبة الأخرى.'),
    (r'$\sec$ و $\tan$', r'$\sec$ زوجية: $u=\tan x$. $\tan$ فردية ومعها $\sec$ : $u=\sec x$. $\tan^{n}x$ وحدها: $\tan^{2}x=\sec^{2}x-1$.'),
    (r'داخل الاقتران $\sqrt{x}$', r'$u=\sqrt{x}$ ، فإنّ $dx=2u\,du$.'),
    ('مشتقات مخفية', r'$\sin 2x$ مشتقة $\sin^{2}x$ ، و $-\frac{1}{x^{2}}$ مشتقة $\frac{1}{x}$ ، و $\frac{1}{x}$ مشتقة $\ln x$.' + ok(same(diff(sin(x)**2, x), sin(2*x)))),
   ], 'l5-substitution i5-odd-power i5-sec-tan i5-leftover i5-root-inside i5-given'),
  lesson('u5-l3', [
    ('الترتيب', 'قارني الدرجتين (قسمة؟)، ثم حلّلي المقام، ثم جزّئي، ثم كاملي كل حدّ.'),
    ('عامل خطي', integi(r'\frac{A}{ax+b}', r'\frac{A}{a}\ln|ax+b|')),
    ('عامل مكرّر', integi(r'\frac{A}{(ax+b)^{2}}', r'-\frac{A}{a}\cdot\frac{1}{ax+b}') + ' ، ليس لوغاريتمًا.'),
    ('عامل تربيعي', integi(r'\frac{x}{x^{2}+c}', r'\frac{1}{2}\ln|x^{2}+c|')),
    (r'فيه $e^{x}$ أو $\sqrt{x}$ أو نسبة ومشتقتها', 'تعويض أولًا ليصبح كسرًا جبريًّا، ثم تجزئة.'),
   ], 'l5-fractions i5-fraction i5-exp-fraction'),
  lesson('u5-l4', [
    ('القاعدة', r'$\int u\,dv=uv-\int v\,du$ ، وفي المحدود نعوّض الحدّين في $uv$ أيضًا.'),
    (r'اختيار $u$', 'اللوغاريتم، ثم كثير الحدود، ثم الأسّي أو المثلثي.'),
    (r'$\ln x$', integi(r'\ln x', r'x\ln x-x') + S_ + integi(r'\frac{\ln x}{x}', r'\frac{1}{2}(\ln x)^{2}') + ' بالتعويض.'),
    (r'$x^{2}e^{x}$ وما يشبهه', 'أجزاء مرتين أو طريقة الجدول، والإشارات بالتناوب.'),
    (r'$e^{x}\cos x$ وما يشبهه', 'أجزاء مرتين، ثم انقلي التكامل الأصلي واقسمي على 2.' + ok(same(diff(exp(x)*(sin(x) + cos(x))/2, x), exp(x)*cos(x)))),
    (r'$x\,f^{\prime}(x)$', r'$x\,f(x)-\int f(x)\,dx$ ثم القيم المعطاة.'),
   ], 'l5-parts i5-ln i5-twice i5-cyclic i5-parts-values'),
  lesson('u5-l5', [
    ('المساحة', r'$\int_{a}^{b}(f-g)\,dx$ : العلوي ناقص السفلي. تحت المحور $x$ : سالب التكامل.'),
    ('الحدود غير معطاة', 'ساوي الاقترانين. وإذا تقاطعا داخل الفترة فجزّئي.'),
    ('الحجم', r'$\pi\int_{a}^{b}f^{2}\,dx$ ، وبين منحنيين $\pi\int_{a}^{b}(f^{2}-g^{2})\,dx$.'),
    ('ثابت في الحدّ أو المساحة', r'احسبي بدلالة الثابت ثم حلّي: $\ln a=c$ تعني $a=e^{c}$.'),
   ], 'l5-area l5-volume l5-axis-area i5-region i5-unknown-limit i5-volume-root'),
  lesson('u5-l6', [
    ('الخطوات', r'كل $y$ مع $dy$ ، وكل $x$ مع $dx$ ، ثم تكامل الطرفين، ثم $C$ فورًا، ثم النقطة، ثم عزل $y$.'),
    ('طرف أيمن مجموع', r'عامل مشترك أولًا: $xy+x=x(y+1)$ ، و $e^{x+y}=e^{x}e^{y}$.'),
    (r'$\ln|y|=g(x)+C$', r'$y=Ae^{g(x)}$ ، لا $e^{g(x)}+C$.'),
    ('نماذج', r'$\frac{dy}{dt}=ky$ : $y=y_0e^{kt}$. و $\frac{dy}{dt}=ky(M-y)$ : كسور جزئية.'),
    ('زمن الوصول إلى قيمة', r'الثابت، ثم $k$ ، ثم $\ln$ للطرفين.'),
   ], 'l5-separable l5-models i5-separate i5-ode-forms i5-time i5-logistic'))

# ============================================================== unit 6
sheet(6, 'أول خطوة: **كل متجه = النهاية ناقص البداية**. توازٍ يعني نسبة واحدة، وتعامد يعني أن الضرب القياسي صفر، ونقطة على مستقيم تعني قيمة واحدة للمتغيّر $t$.',
  lesson('u6-l1', [
    (r'$\overrightarrow{AB}$ ومقداره', r'$B-A$ ، و $|\vec{v}|=\sqrt{v_1^{2}+v_2^{2}+v_3^{2}}$. والمسافة بين نقطتين $|\overrightarrow{AB}|$.'),
    ('المنتصف', r'نصف مجموع الإحداثيات. والطرف الآخر: $B=2M-A$.'),
    ('متجه وحدة', r'$\frac{\vec{v}}{|\vec{v}|}$ ، ومتجه مقداره $k$ في اتجاهه: $\frac{k\,\vec{v}}{|\vec{v}|}$.'),
    (r'بدلالة $\hat{i}\ ,\ \hat{j}\ ,\ \hat{k}$', r'$3\hat{i}-2\hat{k}=\langle 3,0,-2\rangle$.'),
    ('قاعدة المثلث', r'$\overrightarrow{AB}+\overrightarrow{BC}=\overrightarrow{AC}$ ، وعكس السهم يعكس الإشارة.'),
    (r'متوازي أضلاع $ABCD$', r'$\overrightarrow{AB}=\overrightarrow{DC}$ ، ومنها $D=A+C-B$.'),
    ('مقدار معلوم وإحداثي مجهول', 'ربّعي، ثم اختاري إحدى القيمتين بالشرط.'),
   ], 'l6-vector l6-midpoint l6-unit l6-triangle l6-operations i6-parallelogram i6-magnitude i6-box'),
  lesson('u6-l2', [
    ('التوازي والاستقامة', r'$\vec{u}=k\vec{v}$ ، و $\overrightarrow{AB}=k\overrightarrow{AC}$ : النسبة من المعلوم، ثم المجهول.'),
    (r'$AP:PB=m:n$', r'$\overrightarrow{AP}=\frac{m}{m+n}\overrightarrow{AB}$'),
    ('شكل فيه نسب', 'اكتبي المطلوب مسارًا على أضلاع معلومة، وإذا وُجد مجهول فاكتبيه بطريقتين وقارني المعاملات.'),
    ('معادلة المستقيم', r'$\vec{r}=\vec{r}_0+t\vec{v}$ ، ومن نقطتين الاتجاه $\overrightarrow{AB}$.'),
    ('نقطة على مستقيم', r'$t$ من إحداثي معلوم، ثم الباقي.'),
    ('قطع مستوى إحداثي', r'المستوى $xy$ : $z=0$. المستوى $xz$ : $y=0$. المستوى $yz$ : $x=0$.'),
    ('مستقيمان', r'الاتجاهان متوازيان: متوازيان. وإلا فمعادلتان في $t$ و $u$ وتحقّق في الثالثة: متقاطعان أو متخالفان.'),
   ], 'l6-parallel l6-ratio l6-line l6-two-lines i6-figure i6-point-on-line i6-plane i6-collinear i6-two-ways i6-intersect'),
  lesson('u6-l3', [
    ('الضرب القياسي', r'$v_1w_1+v_2w_2+v_3w_3$ ، ويساوي $|\vec{v}||\vec{w}|\cos\theta$. الناتج عدد.'),
    ('الإشارة', 'موجب: حادّة. سالب: منفرجة. صفر: متعامدان.'),
    ('زاوية في مثلث', 'المتجهان يبدآن من الرأس نفسه.'),
    ('زاوية حادّة بين مستقيمين', r'من الاتجاهين، وإذا ظهرت منفرجة فاطرحيها من $180^{\circ}$.'),
    ('مسقط العمود والبعد', r'$F$ بدلالة $t$ ، ثم $\overrightarrow{PF}\cdot\vec{v}=0$ ، ثم $|\overrightarrow{PF}|$.'),
    ('مساحة المثلث', r'$\frac{1}{2}|\overrightarrow{AB}||\overrightarrow{AC}|\sin\theta$ ، ومتوازي الأضلاع ضعفها.'),
    ('مقدار مجموع', r'$|\vec{u}+\vec{v}|^{2}=|\vec{u}|^{2}+2\vec{u}\cdot\vec{v}+|\vec{v}|^{2}$.'),
    ('الشغل', r'$W=\vec{F}\cdot\vec{d}$ ، و $\vec{d}$ متجه الإزاحة بين النقطتين.'),
   ], 'l6-dot l6-angle l6-foot l6-area l6-dot-properties i6-vertex-angle i6-perpendicular i6-nearest i6-dot-sides i6-dot-expand i6-shape'))

# ============================================================== unit 7
sheet(7, 'أول سؤال: **عدد المحاولات محدّد؟** ذو حدّين. **حتى أول نجاح؟** هندسي. **وسط وانحراف معياري؟** طبيعي: ارسمي وظلّلي قبل الجدول.',
  lesson('u7-l1', [
    (r'الهندسي $Geo(p)$', r'$P(X=x)=p(1-p)^{x-1}$ حيث $x=1,2,3,\ldots$ ، و $E(X)=\frac{1}{p}$.'),
    (r'أكثر من $k$ محاولة', r'$P(X>k)=(1-p)^{k}$ ، و $P(X\le k)=1-(1-p)^{k}$.' + ok(sum(R(1, 4)*R(3, 4)**(k_ - 1) for k_ in range(1, 4)) == 1 - R(3, 4)**3)),
    (r'ذو الحدّين $B(n,p)$', r'$P(X=r)=\binom{n}{r}p^{r}(1-p)^{n-r}$ حيث $r=0,1,\ldots,n$.'),
    ('التوقّع والتباين', r'$E(X)=np$ ، $\text{Var}(X)=np(1-p)$ ، ونسبتهما $1-p$.'),
    ('مرة واحدة على الأقل', r'$1-(1-p)^{n}$.' + ok(1 - (1 - R(1, 4))**3 == sum(binomial(3, k_)*R(1, 4)**k_*R(3, 4)**(3 - k_) for k_ in (1, 2, 3)))),
    ('على الأقل وعلى الأكثر', r'عدّي الحالات، واحسبي الأقل عددًا، والمتمّمة من $1$.'),
    ('فترة', r'القيم صحيحة: $2<X\le 5$ تعني $3\ ,\ 4\ ,\ 5$.'),
    ('نسبة احتمالين', 'اكتبي القانونين واختصري القوى قبل الحساب.'),
    ('الشروط', r'محاولات مستقلة، ونجاح أو فشل، و $p$ ثابت. السحب دون إرجاع لا يحقّقها.'),
   ], 'l7-conditions l7-geometric l7-geometric-tail l7-binomial l7-binomial-mean l7-at-least i7-which i7-more-than i7-ratio i7-at-least '
      'i7-mean-variance i7-interval i7-before'),
  lesson('u7-l2', [
    ('المنحنى', r'متماثل حول $\mu$ ، والوسط = الوسيط = المنوال، والمساحة 1. زيادة $\mu$ تزيحه يمينًا، وزيادة $\sigma$ توسّعه.'),
    ('القاعدة التجريبية', r'$68\%$ ، $95\%$ ، $99.7\%$. والشرائح من الوسط: $34\%$ ثم $13.5\%$ ثم $2.35\%$ ثم $0.15\%$.'),
    ('المعيارية', r'$z=\frac{x-\mu}{\sigma}$ ، $x=\mu+z\sigma$. وفي $N(\mu,\sigma^{2})$ العدد الثاني تباين.'),
    (r'الجدول حيث $z>0$', r'يعطي $P(Z<z)$. والثلاثة الأخرى: $P(Z>z)=1-P(Z<z)$ ، $P(Z<-z)=1-P(Z<z)$ ، $P(Z>-z)=P(Z<z)$.'),
    (r'$P(-k<Z<k)=c$', r'$P(Z<k)=\frac{1+c}{2}$.'),
    (r'من نسبة إلى $x$', r'مساحة اليسار، ثم $z$ بإشارتها، ثم $x$. القيمة غير الموجودة: الأقرب **الأقل**.'),
    (r'$\mu$ أو $\sigma$ مجهول', r'$z$ من النسبة، ثم عوّضي في القانون. المجهولان معًا: معادلتان واطرحيهما.'),
    ('عدد متوقّع', 'الاحتمال ضرب العدد الكلي.'),
    ('متّصل', r'$P(X=a)=0$ ، فلا فرق بين $<$ و $\le$.'),
   ], 'l7-curve l7-empirical l7-standard l7-table l7-inverse l7-continuous l7-symmetry i7-symmetric i7-unknown i7-empirical i7-expected '
      'i7-x-from-p i7-two-values i7-sigma-mu i7-empirical-sigma'))

check_sheets()
