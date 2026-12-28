"""Full-year mock paper 41, items 38-50 (units 6-7); imported by mock_fy.py. Papers 41 and 42 ask only ideas that no item of the site asked
before them. The comment above each item starts with its [code]: GAP book = the 2008 student book (S2, with the page), GAP ministry = a past
ministry paper (2017-2026, essays included), NEW FORM = a new combination of known steps, with no single source."""
from s2_helpers import *
from u6_helpers import ijk_opt, plane_pts, poly_fig
from u7_helpers import zclosest
from fy_helpers import *

k41_, w41_, v41_ = symbols('k_ w_ v_')
DEG41 = {'circ': 1}
PG38_41 = plane_pts((0.0, 0.0), (0.62, 0.0), (0.11, 0.27), {'A': 0, 'B': 6*va, 'C': 6*va+10*vb, 'D': 10*vb, 'N': 6*va+4*vb, 'M': 3*va+10*vb})
P42_41, D42_41, Q42_41, E42_41 = V(2, 1, 3), V(1, 2, 1), V(1, 3, 10), V(2, 2, -2)       # item 42: the two drones
A45_41, B45_41, C45_41, E45_41 = V(1, 0, 2), V(5, 4, 4), V(9, 2, 0), V(7, -3, 5)        # item 45: the pyramid
ZS41 = (1, R(128, 100), R(129, 100), R(3, 2), 2)                                        # items 48-49: the shared table


def fly41(p1, d1, p2, d2):
    """(relation of the two paths, True if the two bodies are at the common point at the same time) (f41q42)"""
    rel = classify(p1, d1, p2, d2)
    if rel != 'intersect':
        return rel, False
    a_, b_ = symbols('a_ b_')
    s_ = solve(list(V(*p1) + a_*V(*d1) - V(*p2) - b_*V(*d2)), [a_, b_], dict=True)[0]
    return rel, s_[a_] == s_[b_]


def rel_perp41(p1, d1, p2, d2):
    """(relation, directions perpendicular?) (f41q43)"""
    return classify(p1, d1, p2, d2), V(*d1).dot(V(*d2)) == 0


def pyramid41():
    """volume of the pyramid of f41q45, after checking that ABCD is a square and ME is perpendicular to it"""
    AB_, BC_, M_ = B45_41-A45_41, C45_41-B45_41, (A45_41+C45_41)/2
    ME_ = E45_41 - M_
    assert AB_.dot(BC_) == 0 and AB_.norm() == BC_.norm() and ME_.dot(AB_) == 0 and ME_.dot(BC_) == 0
    return AB_.norm()**2*ME_.norm()/3


def binom_pair41(e_, v_):
    """can (E, Var) belong to a binomial variable: 0 < p < 1 and n a whole number (f41q47)"""
    p_ = 1 - R(v_)/R(e_)
    return 0 < p_ < 1 and (R(e_)/p_).is_integer


B41_2 = [
# ---------------- unit 6
# [gap u61-1] GAP book: only a PART of a side is given as a vector with the ratio in which the point cuts the side: rebuild the whole side first;
# S2 p. 113 worked example 4. Site before: whole sides given. Options = BN : NC read as BN : BC x sign of CM
Q('f41q38', U6[1], 'medium',
  r"في الشكل الآتي $ABCD$ متوازي أضلاع، فيه: $\overrightarrow{AB}=6\vec{\mathbf{a}}$ ، والنقطة $N$ تقع على $\overline{BC}$ بحيث $BN:NC=2:3$ ، و $\overrightarrow{BN}=4\vec{\mathbf{b}}$. إذا كانت $M$ نقطة منتصف $\overline{DC}$ ، فإنّ $\overrightarrow{AM}$ بدلالة $\vec{\mathbf{a}}$ و $\vec{\mathbf{b}}$ هو:",
  [vopt(3*va+10*vb), vopt(3*va+6*vb), vopt(9*va+10*vb), vopt(9*va+6*vb)],
  r"$BN$ خُمسا $BC$: $\overrightarrow{BC}=\frac52\overrightarrow{BN}=10\vec{\mathbf{b}}$" "\n"
  r"$\overrightarrow{AM}=\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CM}=6\vec{\mathbf{a}}+10\vec{\mathbf{b}}-3\vec{\mathbf{a}}=3\vec{\mathbf{a}}+10\vec{\mathbf{b}}$",
  truth=lambda: expand(6*va + R(5, 2)*4*vb - 6*va/2),
  figure=figure('f41q38', poly_fig(PG38_41, [('N', 'C'), ('D', 'C'), ('A', 'D')], [('A', 'B', r'$6\vec{\mathbf{a}}$', (-0.1, -0.42)), ('B', 'N', r'$4\vec{\mathbf{b}}$', (0.18, -0.08))],
    {'A': (-0.32, -0.3), 'B': (0.12, -0.3), 'C': (0.12, 0.08), 'D': (-0.36, 0.08), 'N': (0.16, -0.05), 'M': (-0.12, 0.16)}, dashed=[('A', 'M')]), 3.8, 3.0),
  tag='المتجهات في الأشكال: ضلع من جزء معلوم'),
# [gap u61-5] GAP book: which point lies ON a sphere known only by the ends of a diameter: centre, r^2, then the distance of each option; S2 p. 123 ex 42-44.
# Site before: the centre and radius only (f33q40), a point INSIDE a sphere with its centre at the origin (f37q38). Options = the diameter taken as the
# radius, the distance measured from P, from the origin
IndexQ('f41q39', U6[1], 'medium',
  r"النقطتان $P(2,\,-1,\,4)$ و $Q(6,\,3,\,-2)$ طرفا قطرٍ في كرة. أيُّ النقاط الآتية تقع على سطح هذه الكرة؟",
  [pt_opt(8, 1, 2), pt_opt(4, 9, 3), pt_opt(6, -1, 5), pt_opt(4, 0, 1)],
  r"المركز منتصف $\overline{PQ}$: $C(4,\,1,\,1)$ ، و $r^2=|\overrightarrow{CP}|^2=4+4+9=17$" "\n"
  r"بُعد النقطة $(8,\,1,\,2)$ عن المركز: $\sqrt{16+0+1}=\sqrt{17}=r$ ، فهي على سطح الكرة",
  truth=lambda vals: only(vals, lambda v_: (lambda c_, r2: sum((a_-b_)**2 for a_, b_ in zip(v_, c_)) == r2)((V(2, -1, 4)+V(6, 3, -2))/2, (V(6, 3, -2)-V(2, -1, 4)).dot(V(6, 3, -2)-V(2, -1, 4))/4)),
  tag='الكرة: نقطة على سطح كرة عُلم طرفا قطرها'),
# [gap u61-3] GAP book: linked unknowns: the scalar from one component, the unknown of the result from the second, and that value is needed
# inside a GIVEN vector; S2 p. 122 ex 39. Site before: unknowns read independently. Options = w - 1 not multiplied by k x the sign of 2t
Q('f41q40', U6[1], 'medium',
  r"إذا كان: $\vec{\mathbf{s}}=\langle 3,\,w-1,\,-2\rangle\ ,\ \vec{\mathbf{t}}=\langle 2,\,v,\,1\rangle$ ، وكان: $k\vec{\mathbf{s}}-2\vec{\mathbf{t}}=\langle 5,\,-13,\,w\rangle$ ، فإنّ قيمة الثابت $v$ هي:",
  [O('-7', -7), O('2', 2), O('-1', -1), O('4', 4)],
  r"الإحداثي الأول: $3k-4=5 \Rightarrow k=3$ ، والثالث: $-2k-2=w \Rightarrow w=-8$" "\n"
  r"الثاني: $k(w-1)-2v=-13 \Rightarrow -27-2v=-13 \Rightarrow v=-7$",
  truth=lambda: solve(list(k41_*V(3, w41_-1, -2) - 2*V(2, v41_, 1) - V(5, -13, w41_)), [k41_, w41_, v41_], dict=True)[0][v41_], tag='المتجهات: ثوابت مترابطة في معادلة متجهية'),
# [gap u62-1] GAP book: the relation of two lines each given by TWO POINTS; S2 pp. 135-136 worked example 8, p. 157 unit test 19-20.
# Site before: ten relation items, all with the two equations printed. Options = the four relations
Q('f41q41', U6[2], 'medium',
  r"يمرّ خطّ سير طائرة بالنقطتين $A(1,\,2,\,4)$ و $B(3,\,5,\,6)$ ، ويمرّ خطّ سير طائرة ثانية بالنقطتين $C(1,\,4,\,2)$ و $D(2,\,5,\,4)$. إذا كان الخطّان مستقيمين، فإنّ العلاقة بينهما هي أنّهما:",
  rel_opts('skew'),
  r"$\overrightarrow{AB}=\langle 2,\,3,\,2\rangle$ ، $\overrightarrow{CD}=\langle 1,\,1,\,2\rangle$ ، ولا يوازي أحدهما الآخر" "\n"
  r"$1+2t=1+s$ و $4+2t=2+2s$ تعطيان $t=1\ ,\ s=2$ ، لكن $2+3t=5$ و $4+s=6$ ، فلا نقطة مشتركة: المستقيمان متخالفان",
  truth=classify((1, 2, 4), (2, 3, 2), (1, 4, 2), (1, 1, 2)), tag='العلاقة بين مستقيمين من نقطتين لكل منهما'),
# [gap u62-3] GAP book: t is TIME: two paths may cross without a collision, because the bodies pass the common point at different times; S2 p. 133 box
# and p. 136. Site before: one moving body. Options = times ignored, the same t in both equations, directions misjudged
IndexQ('f41q42', U6[2], 'medium',
  r"تتحرّك طائرتان مسيّرتان في مسارين مستقيمين، ويُحدَّد موقعاهما بعد $t$ ثانية من بدء حركتهما معًا بالمعادلتين: $\vec{\mathbf{r}}_1=\langle 2,\,1,\,3\rangle+t\langle 1,\,2,\,1\rangle$ و $\vec{\mathbf{r}}_2=\langle 1,\,3,\,10\rangle+t\langle 2,\,2,\,-2\rangle$. أيُّ الآتية صحيحة؟",
  [T('يتقاطع المساران، ولا تصطدم الطائرتان', ('intersect', False)), T('يتقاطع المساران، وتصطدم الطائرتان', ('intersect', True)),
   T('المساران متخالفان، ولا تصطدم الطائرتان', ('skew', False)), T('المساران متوازيان، ولا تصطدم الطائرتان', ('parallel', False))],
  r"نستعمل زمنين مختلفين: $2+t_1=1+2t_2$ و $1+2t_1=3+2t_2$ تعطيان $t_1=3\ ,\ t_2=2$ ، والإحداثي الثالث: $3+3=6$ و $10-4=6$ ✔" "\n"
  r"المساران يتقاطعان عند $(5,\,7,\,6)$ ، لكن الأولى تمرّ بها عند $t=3$ والثانية عند $t=2$ ، فلا تصطدمان",
  truth=lambda vals: only(vals, lambda v_: tuple(v_) == fly41(P42_41, D42_41, Q42_41, E42_41)), tag='المستقيمات: تقاطع المسارين والتصادم'),
# [gap u62-6] GAP book: relation AND perpendicularity in one question: perpendicular directions do not make the lines meet; S2 p. 154 ex 24-25, p. 144.
# Site before: relation items without perpendicularity. Options = intersect / skew x perpendicular / not
IndexQ('f41q43', U6[2], 'medium',
  r"المستقيمان: $\vec{\mathbf{r}}_1=\langle 1,\,2,\,3\rangle+t\langle 2,\,-1,\,1\rangle$ و $\vec{\mathbf{r}}_2=\langle 1,\,-5,\,2\rangle+s\langle 1,\,3,\,1\rangle$ هما:",
  [T('متقاطعان ومتعامدان', ('intersect', True)), T('متقاطعان وغير متعامدين', ('intersect', False)),
   T('متخالفان واتجاهاهما متعامدان', ('skew', True)), T('متخالفان واتجاهاهما غير متعامدين', ('skew', False))],
  r"$\langle 2,\,-1,\,1\rangle\cdot\langle 1,\,3,\,1\rangle=2-3+1=0$ ، فالاتجاهان متعامدان" "\n"
  r"$1+2t=1+s$ و $3+t=2+s$ تعطيان $t=1\ ,\ s=2$ ، و $2-t=1$ و $-5+3s=1$ ✔ ، فهما متقاطعان عند $(3,\,1,\,4)$",
  truth=lambda vals: only(vals, lambda v_: tuple(v_) == rel_perp41((1, 2, 3), (2, -1, 1), (1, -5, 2), (1, 3, 1))), tag='العلاقة بين مستقيمين مع التعامد'),
# [gap u63-2] GAP book: an angle of a triangle from AB and BC as printed: they do not both start at B, so one must be reversed; S2 p. 156 unit
# test 9. Site before: triangles from three points. Options = not reversed x cos = -1/2 read as 150
Q('f41q44', U6[3], 'medium',
  r"$ABC$ مثلث، فيه: $\overrightarrow{AB}=-\hat{i}+3\hat{j}+2\hat{k}\ ,\ \overrightarrow{BC}=2\hat{i}+\hat{j}+3\hat{k}$. قياس الزاوية $ABC$ هو:",
  [O(r'120^{\circ}', 120, sym=DEG41), O(r'60^{\circ}', 60, sym=DEG41), O(r'150^{\circ}', 150, sym=DEG41), O(r'30^{\circ}', 30, sym=DEG41)],
  r"الزاوية $ABC$ بين $\overrightarrow{BA}=\langle 1,\,-3,\,-2\rangle$ و $\overrightarrow{BC}=\langle 2,\,1,\,3\rangle$" "\n"
  r"$\cos(ABC)=\dfrac{2-3-6}{\sqrt{14}\times\sqrt{14}}=-\dfrac{7}{14}=-\dfrac12$ ، إذن قياسها $120^{\circ}$",
  truth=lambda: ang((1, -3, -2), (2, 1, 3))*180/P, tag='زاوية مثلث من متجهي ضلعين متتاليين'),
# [gap u63-3] GAP book: the volume of a pyramid from the coordinates: base area x height / 3, the height from the apex to the centre of the base; S2
# pp. 150-152 worked example 6 and box. Site before: no pyramid. Options = the third x the slant edge AE taken as the height
Q('f41q45', U6[3], 'hard',
  r"هرم رأسه $E(7,\,-3,\,5)$ ، وقاعدته المربع $ABCD$ ، حيث: $A(1,\,0,\,2)\ ,\ B(5,\,4,\,4)\ ,\ C(9,\,2,\,0)$. إذا كانت $M$ نقطة منتصف $\overline{AC}$ ، وكانت $\overline{ME}$ عمودية على قاعدة الهرم، فإنّ حجم الهرم بالوحدات المكعّبة هو:",
  [O('72', 72), O('216', 216), O(r'36\sqrt{6}', 36*sqrt(6)), O(r'108\sqrt{6}', 108*sqrt(6))],
  r"طول الضلع $AB=\sqrt{16+16+4}=6$ ، فمساحة القاعدة $36$ ؛ و $M(5,\,1,\,1)$ ، والارتفاع $ME=\sqrt{4+16+16}=6$" "\n"
  r"$V=\frac13\times36\times6=72$",
  truth=pyramid41, tag='حجم الهرم من إحداثيات رؤوسه'),
# ---------------- unit 7
# [gap u71-1] GAP book: name the condition that FAILS: independent trials whose probability of success changes; S2 p. 161 box and p. 167. Site before: only
# "which experiment is geometric / binomial". Options = the other conditions of a geometric experiment
IndexQ('f41q46', U7[1], 'easy',
  r"يصوّب لاعب كرة نحو السلّة محاولةً بعد أخرى، ويرجع خطوةً إلى الخلف بعد كلّ محاولة فاشلة، ويتوقّف عند أوّل تسجيل. إذا كانت محاولاته مستقلّة، فإنّ الشرط الذي لا يتحقّق لتكون التجربة احتمالية هندسية هو:",
  [T('ثبات احتمال النجاح في كلّ محاولة', 'p'), T('التوقّف عند أوّل نجاح', 'stop'), T('فرز نتائج كلّ محاولة إلى نجاح أو فشل', 'two'), T('اشتمال التجربة على محاولات متكرّرة', 'repeat')],
  r"المحاولات متكرّرة ومستقلّة، وكل محاولة تسجيل أو عدم تسجيل، ويتوقّف عند أوّل تسجيل: هذه الشروط محقّقة" "\n"
  r"لكنّ اللاعب يبتعد عن السلّة بعد كل محاولة فاشلة، فيتغيّر احتمال التسجيل، والشرط الذي لا يتحقّق هو ثبات احتمال النجاح",
  truth=lambda vals: only(vals, lambda c_: not {'repeat': True, 'two': True, 'stop': True, 'p': False}[c_]), tag='شروط التجربة الاحتمالية الهندسية'),
# [gap u71-2] GAP book: Var(X) = (1 - p) E(X), so the variance of a binomial variable is smaller than its mean; S2 p. 172 box. Site before: pairs that are
# possible, used to find n and p. Options = one impossible pair among three possible ones
IndexQ('f41q47', U7[1], 'medium',
  r"إذا كان $X$ متغيّرًا عشوائيًّا ذا حدّين، فأيُّ الآتية لا يمكن أن تكون قيمتَي توقّعه وتباينه؟",
  [T(r'$E(X)=8\ ,\ Var(X)=10$', (8, 10)), T(r'$E(X)=10\ ,\ Var(X)=6$', (10, 6)), T(r'$E(X)=6\ ,\ Var(X)=2$', (6, 2)), T(r'$E(X)=12\ ,\ Var(X)=3$', (12, 3))],
  r"$\dfrac{Var(X)}{E(X)}=\dfrac{np(1-p)}{np}=1-p$ ، ويجب أن يكون هذا الناتج بين $0$ و $1$" "\n"
  r"$\dfrac{10}{8}>1$ غير ممكن ؛ أمّا $\dfrac{6}{10}\ ,\ \dfrac{2}{6}\ ,\ \dfrac{3}{12}$ فممكنة، وتعطي $n=25\ ,\ 9\ ,\ 16$ على الترتيب",
  truth=lambda vals: only(vals, lambda c_: not binom_pair41(*c_)), tag='توزيع ذي الحدين: العلاقة بين التوقع والتباين'),
# [gap ES-7.2-a] GAP ministry: two stages: a percentage fixes the unknown mean, then a NEW probability read with that mean gives an expected
# number; essay 2025s Q5b, 2026r Q5b. Site before: the item stops at the mean. Options = no complement x z = -1.5 for 1.5
Q('f41q48', U7[2], 'hard',
  r"يدلّ المتغيّر العشوائي الطبيعي: $X\sim N(\mu,\,16)$ على ارتفاع القفز العمودي (بالسنتيمتر) لـ $1000$ رياضي. إذا زاد ارتفاع قفز $6.68\%$ منهم على $46\ \text{cm}$ ، فإنّ العدد المتوقَّع للرياضيين الذين يزيد ارتفاع قفزهم على $44\ \text{cm}$ هو تقريبًا:",
  [O('159', 159), O('841', 841), O('977', 977), O('23', 23)],
  r"$P(X<46)=1-0.0668=0.9332 \Rightarrow \dfrac{46-\mu}{4}=1.5 \Rightarrow \mu=40$" "\n"
  r"$P(X>44)=P(Z>1)=1-0.8413=0.1587$ ، والعدد المتوقَّع $1000\times0.1587\approx159$",
  truth=lambda: (lambda mu_: Integer(round(1000*(1-Ph((44-mu_)/4)))))(46-4*zclosest(1-R(668, 10000), ZS41)),
  lead=ztable_note([48, 49], *ZS41), group=2, tag='التوزيع الطبيعي: وسط مجهول ثم احتمال جديد'),
# [gap u72-1] GAP book: the answer is a WHOLE mark still inside the top 10%, so the value found is rounded UP; S2 p. 199 unit test 33. Site before: the
# decimal value is the answer (f24q49). Options = rounded down x the lower tail
Q('f41q49', U7[2], 'medium',
  r"تتبع علامات المتقدّمين لاختبار التوزيع الطبيعي الذي وسطه الحسابي $68$ وانحرافه المعياري $6$. أقلّ علامة صحيحة يمكن تصنيفها ضمن أعلى $10\%$ من العلامات هي:",
  [O('76', 76), O('75', 75), O('61', 61), O('60', 60)],
  r"$P(X<x)=0.9$ ، وأقرب قيمة أقلّ منها في الجدول $0.8997$ عند $z=1.28$: $x=68+1.28\times6=75.68$" "\n"
  r"العلامة $75$ أقلّ من هذا الحدّ، فأقلّ علامة صحيحة ضمن أعلى $10\%$ هي $76$",
  truth=lambda: ceiling(68+6*zclosest(R(9, 10), ZS41)), tag='التوزيع الطبيعي: أقل علامة صحيحة'),
# [gap C2] NEW FORM: a normal probability used as p of a binomial variable; each half is in the book, the two together are not. Site before: no item asks
# a probability for several chosen objects. Options = no coefficient, (1/2)^3 only, at least three
Q('f41q50', U7[2], 'medium',
  r"تتبع أعمار نوع من البطاريات (بالساعات) التوزيع الطبيعي: $X\sim N(40,\,9)$. إذا اختيرت $4$ بطاريات عشوائيًّا، فإنّ احتمال أن يزيد عمر $3$ منها فقط على $40$ ساعة هو:",
  [O(r'\frac{1}{4}', R(1, 4)), O(r'\frac{1}{16}', R(1, 16)), O(r'\frac{1}{8}', R(1, 8)), O(r'\frac{5}{16}', R(5, 16))],
  r"العدد $40$ هو الوسط الحسابي، إذن $P(X>40)=\frac12$" "\n"
  r"عدد البطاريات $Y\sim B\left(4,\,\frac12\right)$: $P(Y=3)=\binom{4}{3}\left(\frac12\right)^3\left(\frac12\right)^1=\frac{4}{16}=\frac14$",
  truth=lambda: binom(4, 1-Phi4(0), 3), tag='التوزيع الطبيعي مع توزيع ذي الحدين'),
]
