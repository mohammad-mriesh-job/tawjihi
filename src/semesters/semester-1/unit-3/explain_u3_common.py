"""Shared wording for the unit-3 explanations (explain_u3.py and explain_u3_e*.py).
Steps starting with '## ' are stage headings; every other step is numbered in the review."""

DER = r"قواعد مشتقات الاقترانات الخاصة: $(e^x)'=e^x$ ، $(\ln x)'=\dfrac1x$ ، $(a^x)'=a^x\ln a$ ، $(\sin x)'=\cos x$ ، $(\cos x)'=-\sin x$ ، $(\tan x)'=\sec^2x$ ، $(\sec x)'=\sec x\tan x$"
PROD = r"قاعدة مشتقة الضرب: $(uv)'=u'v+uv'$ (مشتقة الأول × الثاني + الأول × مشتقة الثاني)"
QUOT = r"قاعدة مشتقة القسمة: $\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}$ (مشتقة البسط × المقام − البسط × مشتقة المقام، على مربع المقام)"
CHAIN = r"قاعدة السلسلة: مشتقة الاقتران المركّب = مشتقة الخارجي (والداخل كما هو) × مشتقة الداخلي"
IMPL = r"في الاشتقاق الضمني نشتق كل حدّ بالنسبة إلى $x$ ، و $y$ اقتران في $x$ ، فمشتقة أيّ حدّ فيه $y$ تُضرب في $\dfrac{dy}{dx}$ (قاعدة السلسلة)"
PARAM = r"مشتقة المعادلات الوسيطية: $\dfrac{dy}{dx}=\dfrac{dy/dt}{dx/dt}$"
RATES = r"خطوات المعدّلات المرتبطة: (1) نكتب علاقة بين الكميات، (2) نشتق الطرفين بالنسبة إلى الزمن $t$ ، (3) نعوّض القيم في اللحظة المطلوبة."
MOTION = r"في الحركة: السرعة $v(t)=s'(t)$ ، والتسارع $a(t)=v'(t)=s''(t)$ ، والسكون اللحظي يعني $v(t)=0$"
LINE = r"معادلة المستقيم بمعلومية ميل ونقطة: $y-y_1=m(x-x_1)$"
LOGA = r"مشتقة اللوغاريتم لأساس $a$: $\dfrac{d}{dx}\log_a u=\dfrac{u'}{u\ln a}$"
SEGMENT = r"المشتقة على قطعة مستقيمة تساوي ميلها: $m=\dfrac{y_2-y_1}{x_2-x_1}$ (فرق الصادات ÷ فرق السينات)"
