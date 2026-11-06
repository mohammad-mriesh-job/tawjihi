"""Teaching explanations for unit 2, exam 6 (merged into explain_u2.EXPLAIN).
wrong: {original option index: reason}; option 0 is the correct one as written in u2_exams_4_7.py."""
from explain_common import E
from explain_u2_common import *

EXPLAIN = {
'u2e6q1': E(
    idea=r"نفكّ $\cos\left(x-\frac{\pi}{6}\right)$ بمتطابقة جيب تمام الفرق، فيُحذف حدّا $\cos x$ ويبقى حدّ $\sin x$.",
    steps=[
        "## أولًا: متطابقة جيب تمام الفرق",
        r"$\cos(A-B)=\cos A\cos B+\sin A\sin B$",
        r"مع $A=x$ و $B=\frac{\pi}{6}$: $\cos\left(x-\frac{\pi}{6}\right)=\cos x\cos\frac{\pi}{6}+\sin x\sin\frac{\pi}{6}$",
        "## ثانيًا: قيم الزاوية الخاصة",
        r"$\cos\frac{\pi}{6}=\frac{\sqrt3}{2}$ و $\sin\frac{\pi}{6}=\frac12$ ، إذن: $\cos\left(x-\frac{\pi}{6}\right)=\frac{\sqrt3}{2}\cos x+\frac12\sin x$",
        "## ثالثًا: الطرح",
        r"$\frac{\sqrt3}{2}\cos x+\frac12\sin x-\frac{\sqrt3}{2}\cos x=\frac12\sin x$",
    ],
    quick=r"عوّضي $x=\frac{\pi}{2}$: المقدار يساوي $\cos\frac{\pi}{3}-0=\frac12$ ، ولا يعطي هذه القيمة إلا $\frac12\sin x$.",
    wrong={
        1: r"بُدّلت قيمتا الزاوية الخاصة: معامل $\sin x$ هو $\sin\frac{\pi}{6}=\frac12$ لا $\cos\frac{\pi}{6}=\frac{\sqrt3}{2}$.",
        2: r"الذي يُحذف هو حدّا $\cos x$ ، فيبقى $\sin x$ لا $\cos x$.",
        3: r"هذا هو الحدّ $\frac{\sqrt3}{2}\cos x$ نفسه، وقد حُذف بالطرح؛ الباقي حدّ $\sin x$.",
    },
),
'u2e6q2': E(
    idea=r"نكتب $\csc x=\dfrac{1}{\sin x}$ ونوحّد مقام المقام، فيظهر $1+\sin x$ في البسط والمقام ويُختصر.",
    steps=[
        "## أولًا: تحويل المقام",
        r"$1+\csc x=1+\dfrac{1}{\sin x}=\dfrac{\sin x}{\sin x}+\dfrac{1}{\sin x}=\dfrac{\sin x+1}{\sin x}$",
        "## ثانيًا: قسمة كسرين",
        r"القسمة على كسر تعني الضرب في مقلوبه: $(1+\sin x)\cdot\dfrac{\sin x}{\sin x+1}$",
        "## ثالثًا: الاختصار",
        r"نختصر $1+\sin x$ مع $\sin x+1$ فيبقى $\sin x$",
    ],
    quick=r"عوّضي $x=\frac{\pi}{6}$: $\dfrac{1+\frac12}{1+2}=\dfrac{3/2}{3}=\dfrac12$ ، و $\sin\frac{\pi}{6}=\frac12$ ✔.",
    wrong={
        1: r"الكسر مقلوب: $\dfrac{1+\csc x}{1+\sin x}=\csc x$ ؛ لكن $1+\csc x$ هنا في المقام.",
        2: r"خلط بين $\csc$ و $\sec$: المقدار $\dfrac{1+\cos x}{1+\sec x}$ هو الذي يساوي $\cos x$.",
        3: r"خلط بين $\csc$ و $\sec$ مع قلب الكسر (خطآن)؛ عند $x=\frac{\pi}{6}$ المقدار $\frac12$ لا $\frac{2}{\sqrt3}$.",
    },
),
'u2e6q3': E(
    idea=r"المقدار على صورة مفكوك $\cos(A+B)$ ؛ نختصره إلى نسبة زاوية واحدة بدل حساب كل نسبة وحدها.",
    steps=[
        "## أولًا: تعرُّف الصورة",
        r"$\cos(A+B)=\cos A\cos B-\sin A\sin B$",
        r"المقدار المعطى هو الطرف الأيسر نفسه مع $A=52.5^\circ$ و $B=7.5^\circ$",
        "## ثانيًا: الاختصار",
        r"$\cos(52.5^\circ+7.5^\circ)=\cos60^\circ=\frac12$",
    ],
    wrong={
        1: r"الإشارة خاطئة: $60^\circ$ في الربع الأول، فجيب تمامها موجب.",
        2: r"طُرحت الزاويتان: $\cos45^\circ=\frac{\sqrt2}{2}$ ؛ لكن الطرح بين الحدّين في $\cos$ يعني جمع الزاويتين.",
        3: r"طُرحت الزاويتان وأُخذت الإشارة سالبة (خطآن).",
    },
    tip=r"في $\cos(A\pm B)$ الإشارة بين الحدّين عكس الإشارة بين الزاويتين، وفي $\sin(A\pm B)$ مثلها.",
),
'u2e6q4': E(
    idea=r"$\csc\theta$ مقلوب $\sin\theta$ : نجد $\sin\theta$ من متطابقة فيثاغورس وإشارته من الربع، ثم نقلب.",
    steps=[
        "## أولًا: إيجاد sin",
        r"$\sin^2\theta=1-\cos^2\theta=1-\frac{400}{841}=\frac{441}{841}$ ، إذن $\sin\theta=\pm\frac{21}{29}$",
        "## ثانيًا: الإشارة",
        r"$\frac{3\pi}{2}<\theta<2\pi$ : الربع الرابع، و $\sin$ فيه سالب، إذن $\sin\theta=-\frac{21}{29}$",
        "## ثالثًا: المقلوب",
        r"$\csc\theta=\dfrac{1}{\sin\theta}=-\frac{29}{21}$",
    ],
    wrong={
        1: r"الإشارة خاطئة: في الربع الرابع $\sin$ سالب، فـ $\csc$ سالب أيضًا.",
        2: r"هذا $\sin\theta$ ؛ المطلوب مقلوبه $\csc\theta$.",
        3: r"هذا $\sin\theta$ بإشارة موجبة: لم يُقلب، والإشارة خاطئة (خطآن).",
    },
),
'u2e6q5': E(
    idea=r"نحدّد ربع $\frac{\theta}{2}$ لنعرف الإشارة، ثم نستعمل قانون $\cos\frac{\theta}{2}$ الذي فيه $1+\cos\theta$.",
    steps=[
        "## أولًا: ربع نصف الزاوية",
        r"$\pi<\theta<\frac{3\pi}{2}$ ، نقسم على $2$: $\frac{\pi}{2}<\frac{\theta}{2}<\frac{3\pi}{4}$ ، أي الربع الثاني",
        r"في الربع الثاني $\cos$ سالب، فنأخذ الإشارة السالبة",
        "## ثانيًا: القانون",
        r"$\cos\dfrac{\theta}{2}=\pm\sqrt{\dfrac{1+\cos\theta}{2}}$",
        "## ثالثًا: التعويض",
        r"$1+\cos\theta=1-\frac18=\frac78$ ، و $\dfrac{7/8}{2}=\dfrac{7}{16}$",
        r"$\cos\dfrac{\theta}{2}=-\sqrt{\dfrac{7}{16}}=-\dfrac{\sqrt7}{4}$",
    ],
    wrong={
        1: r"الإشارة خاطئة: $\frac{\theta}{2}$ في الربع الثاني، حيث جيب التمام سالب.",
        2: r"استُعمل قانون الجيب: $\sqrt{\dfrac{1-\cos\theta}{2}}=\sqrt{\dfrac{9}{16}}=\dfrac34$ ؛ وقانون $\cos\frac{\theta}{2}$ فيه $1+\cos\theta$.",
        3: r"هذه قيمة $\sin\frac{\theta}{2}$ ؛ المطلوب $\cos\frac{\theta}{2}$.",
    },
    tip=r"تذكّري: داخل جذر $\cos\frac{\theta}{2}$ نجد $1+\cos\theta$ ، وداخل جذر $\sin\frac{\theta}{2}$ نجد $1-\cos\theta$.",
),
'u2e6q6': E(
    idea=r"قانون ظل ضعف الزاوية مباشرة: $\tan2\theta=\dfrac{2\tan\theta}{1-\tan^2\theta}$.",
    steps=[
        "## أولًا: القانون",
        r"$\tan2\theta=\dfrac{2\tan\theta}{1-\tan^2\theta}$",
        "## ثانيًا: التعويض",
        r"البسط: $2(4)=8$ ، والمقام: $1-4^2=1-16=-15$",
        r"$\tan2\theta=\dfrac{8}{-15}=-\dfrac{8}{15}$",
    ],
    wrong={
        1: r"الإشارة خاطئة: المقام $1-16$ سالب.",
        2: r"المقام $1+\tan^2\theta$ خطأ: $\dfrac{2\tan\theta}{1+\tan^2\theta}$ هو $\sin2\theta$ لا $\tan2\theta$.",
        3: r"المقام $1+\tan^2\theta$ مع إشارة سالبة (خطآن).",
    },
    tip=r"$\dfrac{2t}{1-t^2}$ هو $\tan2\theta$ ، و $\dfrac{2t}{1+t^2}$ هو $\sin2\theta$ ، حيث $t=\tan\theta$.",
),
'u2e6q7': E(
    idea=r"حاصل ضرب $\cos$ في $\sin$ يتحوّل إلى فرق جيبين، فتظهر زاويتان خاصتان: $150^\circ$ و $45^\circ$.",
    steps=[
        "## أولًا: القانون",
        r"$\cos A\sin B=\dfrac12\left[\sin(A+B)-\sin(A-B)\right]$",
        "## ثانيًا: الزاويتان",
        r"$A+B=97.5^\circ+52.5^\circ=150^\circ$ ، و $A-B=97.5^\circ-52.5^\circ=45^\circ$",
        r"$\sin150^\circ=\frac12$ ، و $\sin45^\circ=\frac{\sqrt2}{2}$",
        "## ثالثًا: التعويض",
        r"$\dfrac12\left[\frac12-\frac{\sqrt2}{2}\right]=\dfrac12\cdot\dfrac{1-\sqrt2}{2}=\dfrac{1-\sqrt2}{4}$",
    ],
    quick=r"الناتج سالب؛ لأنّ $\cos97.5^\circ<0$ (الربع الثاني) و $\sin52.5^\circ>0$. وهذا يُسقط البديلين الموجبين.",
    wrong={
        1: r"جُمع الجيبان؛ لكن قانون $\cos A\sin B$ فيه طرح: $\sin(A+B)-\sin(A-B)$.",
        2: r"نُسي العامل $\frac12$ في القانون.",
        3: r"جُمع الجيبان ونُسي العامل $\frac12$ (خطآن).",
    },
),
'u2e6q8': E(
    idea=r"$\csc4x$ مقلوب $\sin4x$ ، و $\sin4x=2\sin2x\cos2x$.",
    steps=[
        "## أولًا: المقلوب",
        r"$\csc4x=\dfrac{1}{\sin4x}$",
        "## ثانيًا: ضعف الزاوية",
        r"$\sin4x=\sin(2\cdot2x)=2\sin2x\cos2x$",
        "## ثالثًا: فصل الكسر",
        r"$\dfrac{1}{2\sin2x\cos2x}=\dfrac12\cdot\dfrac{1}{\sin2x}\cdot\dfrac{1}{\cos2x}=\dfrac12\csc2x\sec2x$",
    ],
    wrong={
        1: r"العدد $2$ في المقام ينقلب أيضًا إلى $\frac12$ ؛ لا يبقى $2$.",
        2: r"قُلب العدد $2$ ولم تُقلب النسبتان: مقلوب $\sin2x$ هو $\csc2x$.",
        3: r"هذا $\sin4x$ نفسه لا مقلوبه.",
    },
),
'u2e6q9': E(
    idea=r"البسط $1+\tan^2x=\sec^2x$ ؛ ثم نحوّل الكسر إلى $\sin$ و $\cos$ فيبقى $\csc^2x$.",
    steps=[
        "## أولًا: تبسيط الطرف الأيسر",
        r"$\dfrac{1+\tan^2x}{\tan^2x}=\dfrac{\sec^2x}{\tan^2x}=\dfrac{1}{\cos^2x}\cdot\dfrac{\cos^2x}{\sin^2x}=\dfrac{1}{\sin^2x}$",
        "## ثانيًا: المعادلة الناتجة",
        r"$\dfrac{1}{\sin^2x}=\dfrac43$ ، إذن $\sin^2x=\frac34$ ، و $\sin x=\pm\frac{\sqrt3}{2}$ (نُبقي الإشارتين)",
        "## ثالثًا: الزوايا",
        r"$\sin x=\frac{\sqrt3}{2}$: $x=\frac{\pi}{3}$ أو $x=\frac{2\pi}{3}$",
        r"$\sin x=-\frac{\sqrt3}{2}$: $x=\frac{4\pi}{3}$ أو $x=\frac{5\pi}{3}$",
    ],
    wrong={
        1: r"نُسيت الإشارة السالبة عند أخذ الجذر: $\sin x=\pm\frac{\sqrt3}{2}$ ، فضاع حلّان.",
        2: r"هذه حلول $\sec^2x=\frac43$: الكسر يساوي $\csc^2x$ لا $\sec^2x$ (البسط وحده $\sec^2x$).",
        3: r"هذان حلّا $\sec x=\frac{2}{\sqrt3}$: خلط بين $\csc$ و $\sec$ ونسيان الإشارة السالبة (خطآن).",
    },
    tip=r"عند أخذ الجذر لمعادلة مثل $\sin^2x=k$ لا تنسَي الإشارتين.",
),
'u2e6q10': E(
    idea=r"نوحّد المقامين: $(1-\sin x)(1+\sin x)=1-\sin^2x=\cos^2x$ ، فتصبح المعادلة في $\cos^2x$.",
    steps=[
        "## أولًا: توحيد المقامين",
        r"$\dfrac{(1+\sin x)+(1-\sin x)}{(1-\sin x)(1+\sin x)}=\dfrac{2}{1-\sin^2x}$",
        r"$1-\sin^2x=\cos^2x$ ، فالطرف الأيسر $\dfrac{2}{\cos^2x}$",
        "## ثانيًا: المعادلة الناتجة",
        r"$\dfrac{2}{\cos^2x}=4$ ، إذن $\cos^2x=\frac12$ ، و $\cos x=\pm\frac{\sqrt2}{2}$",
        "## ثالثًا: الزوايا",
        r"$\cos x=\frac{\sqrt2}{2}$: $x=\frac{\pi}{4}$ أو $x=\frac{7\pi}{4}$",
        r"$\cos x=-\frac{\sqrt2}{2}$: $x=\frac{3\pi}{4}$ أو $x=\frac{5\pi}{4}$",
    ],
    wrong={
        1: r"نُسيت الإشارة السالبة عند أخذ الجذر، فضاع حلّان.",
        2: r"نُسي العدد $2$ في البسط: $\dfrac{1}{\cos^2x}=4$ تعطي $\cos x=\pm\frac12$ ؛ لكن مجموع البسطين $(1+\sin x)+(1-\sin x)=2$.",
        3: r"نسيان العدد $2$ ونسيان الإشارة السالبة معًا.",
    },
),
'u2e6q11': E(
    idea=r"كل نقطة تقاطع للمنحنى والمستقيم تعطي حلًّا؛ نعدّ نقاط التقاطع داخل الفترة $[0,2\pi)$ فقط.",
    steps=[
        "## أولًا: قراءة الشكل",
        r"حلول $\sin x=-\frac12$ هي الإحداثيات $x$ لنقاط تقاطع $y=\sin x$ مع $y=-\frac12$",
        r"في الشكل ثلاث نقاط تقاطع: واحدة يسار المحور $y$ ، واثنتان بين $\pi$ و $2\pi$",
        "## ثانيًا: الفترة",
        r"النقطة التي يسار المحور $y$ عندها $x<0$ ، فهي خارج الفترة $[0,2\pi)$",
        r"يبقى حلّان، وهذا عدد حلول المعادلة في الفترة",
        "## ثالثًا: تحقّق جبري",
        r"$\sin$ سالب في الربعين الثالث والرابع، وزاوية الإسناد $\frac{\pi}{6}$: $x=\frac{7\pi}{6}$ أو $x=\frac{11\pi}{6}$",
    ],
    wrong={
        1: r"المستقيم يقطع الجزء السالب من المنحنى (بين $\pi$ و $2\pi$) مرتين لا مرة واحدة.",
        2: r"عُدّت نقطة التقاطع التي يسار المحور $y$ ، وهي خارج الفترة.",
        3: r"لا توجد في الشكل أربع نقاط تقاطع؛ كل دورة كاملة للجيب تعطي حلّين فقط.",
    },
),
'u2e6q12': E(
    idea=r"نضاعف الفترة لتصبح فترة $2x$ ، ونحلّ $\tan2x=-1$ في الربعين الثاني والرابع، ثم نقسم على $2$.",
    steps=[
        "## أولًا: فترة 2x",
        r"$0\le x<\pi$ ، نضرب في $2$: $0\le2x<2\pi$",
        "## ثانيًا: الحلّ",
        r"زاوية الإسناد $\frac{\pi}{4}$ ، و $\tan$ سالب في الربعين الثاني والرابع",
        r"$2x=\pi-\frac{\pi}{4}=\frac{3\pi}{4}$ أو $2x=2\pi-\frac{\pi}{4}=\frac{7\pi}{4}$",
        "## ثالثًا: القسمة على 2",
        r"$x=\frac{3\pi}{8}$ أو $x=\frac{7\pi}{8}$",
    ],
    wrong={
        1: r"هذه قيم $2x$ ، ولم تُقسم على $2$ (و $\frac{7\pi}{4}$ خارج الفترة أصلًا).",
        2: r"هذه حلول $\tan2x=+1$: خطأ في الإشارة.",
        3: r"قيم $2x$ للمعادلة $\tan2x=+1$: خطأ الإشارة وعدم القسمة على $2$ معًا.",
    },
),
}
