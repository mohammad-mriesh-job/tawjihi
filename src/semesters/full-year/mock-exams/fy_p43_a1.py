"""Full-year mock paper 43, items 1-2 (unit 2) and 22-24 (unit 4); imported by mock_fy.py. Papers 43 and 44 ask only what no question of the site asked before:
the ideas left open by papers 41 and 42, and combinations of two taught skills ([N..], NEW FORM). No unit 1:
nothing was left there (3722 items searched). The comment above each item starts with its
[code]: GAP book = the 2008 student book (S1, with the page). Numbers and functions are never those of the source."""
import math
import numpy as np
from sympy import symbols
from s1_helpers import *
from fy_helpers import *

# ------------------------------------------------------------------ helpers of this part (paper 43, part a1)
Aa43, Bb43, Cc43 = symbols('A B C', real=True)       # item 1: the three angles


def trig_cubic43():
    """item 2: the angles in [0, 2 pi) of every root of the cubic in u = sin x"""
    u_, out = symbols('u_', real=True), set()
    for r_ in solve(2*u_**3 + 3*u_**2 - 1, u_):
        out |= set(solveset(Eq(sin(x), r_), x, Interval.Ropen(0, 2*pi)))
    return FiniteSet(*out)


A43_1 = [
# ---------------- unit 2
# [gap B9] GAP book: split each fraction sin(A - B)/(cos A cos B) into tan A - tan B, then the sum telescopes; S1 p. 48 ex 33. Site before: one such
# fraction alone (u2e7q3, f17q4). Options = the order of the difference x the sign inside the second fraction
Q('f43q1', U2[1], 'medium',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\frac{\sin(A-B)}{\cos A\cos B}+\frac{\sin(B-C)}{\cos B\cos C}', sin(Aa43-Bb43)/(cos(Aa43)*cos(Bb43))+sin(Bb43-Cc43)/(cos(Bb43)*cos(Cc43)),
     {'A': Aa43, 'B': Bb43, 'C': Cc43})),
  [O(r'\tan A-\tan C', tan(Aa43)-tan(Cc43), sym={'A': Aa43, 'C': Cc43}), O(r'\tan C-\tan A', tan(Cc43)-tan(Aa43), sym={'A': Aa43, 'C': Cc43}),
   O(r'\tan A+\tan C', tan(Aa43)+tan(Cc43), sym={'A': Aa43, 'C': Cc43}), O(r'-\tan A-\tan C', -tan(Aa43)-tan(Cc43), sym={'A': Aa43, 'C': Cc43})],
  r"$\dfrac{\sin(A-B)}{\cos A\cos B}=\dfrac{\sin A\cos B-\cos A\sin B}{\cos A\cos B}=\tan A-\tan B$" "\n"
  r"وبالمثل يساوي الكسر الثاني $\tan B-\tan C$ ، والمجموع: $\tan A-\tan B+\tan B-\tan C=\tan A-\tan C$",
  truth=lambda: expand_trig(sin(Aa43-Bb43))/(cos(Aa43)*cos(Bb43))+expand_trig(sin(Bb43-Cc43))/(cos(Bb43)*cos(Cc43)), tag='المتطابقات: كسور يختصر بعضها بعضًا'),
# [gap N1] NEW FORM: a CUBIC equation in sin x with no common factor and no grouping: one root by trial (the factor theorem of unit 1), then the angles of each root; skills S1
# pp. 8-22 (factor theorem) and 61-73 (trigonometric equations). Site before: quadratics in one ratio, or a common factor (f21q7 type); no cubic in a ratio. Options = the sign
# of the root 1/2 x the sign of the root -1
Q('f43q2', U2[3], 'hard',
  F(r"حلول المعادلة: $«0»=0$ في الفترة $[0,\,2\pi)$ هي:", (r'2\sin^{3}x+3\sin^{2}x-1', 2*sin(x)**3+3*sin(x)**2-1)),
  [O(st(r'\frac{\pi}{6}', r'\frac{5\pi}{6}', r'\frac{3\pi}{2}'), S_(P/6, 5*P/6, 3*P/2), 'set'), O(st(r'\frac{\pi}{6}', r'\frac{\pi}{2}', r'\frac{5\pi}{6}'), S_(P/6, P/2, 5*P/6), 'set'),
   O(st(r'\frac{7\pi}{6}', r'\frac{3\pi}{2}', r'\frac{11\pi}{6}'), S_(7*P/6, 3*P/2, 11*P/6), 'set'), O(st(r'\frac{\pi}{2}', r'\frac{7\pi}{6}', r'\frac{11\pi}{6}'), S_(P/2, 7*P/6, 11*P/6), 'set')],
  r"نضع $u=\sin x$: $2u^3+3u^2-1=0$ ، والعدد $-1$ صفر للمقدار، فيكون $(u+1)(2u^2+u-1)=(u+1)^2(2u-1)=0$" "\n"
  r"$\sin x=-1 \Rightarrow x=\frac{3\pi}{2}$ ، أو $\sin x=\frac12 \Rightarrow x=\frac{\pi}{6},\ \frac{5\pi}{6}$",
  truth=lambda: trig_cubic43(), tag='معادلة مثلثية تكعيبية'),
# ---------------- unit 4
# [gap B28] GAP book: decide which number lies in the region of TWO conditions at once (the test-point step); S1 pp. 186-187, p. 193 test 18, 27. Site before:
# a number on one curve (u4e2q12, f36q25), or from the shaded figure to the inequalities. Options = one condition fails, the other fails, both fail
IndexQ('f43q22', U4[3], 'medium',
  r"أيُّ الأعداد المركّبة الآتية يقع في المنطقة التي يُحدّدها نظام المتباينات: $|z-1|\le3\ ,\ |z|>|z-4|$ ؟",
  [O('3+2i', 3+2*I), O('1+2i', 1+2*I), O('4+i', 4+I), O('-1+3i', -1+3*I)],
  r"$|z|>|z-4|$ تعني أنّ $z$ أقرب إلى $4$ منه إلى $0$ ، أي $\text{Re}(z)>2$ ، فيبقى $3+2i$ و $4+i$" "\n"
  r"$|3+2i-1|=\sqrt8<3$ محقّقة، و $|4+i-1|=\sqrt{10}>3$ غير محقّقة، فالعدد هو $3+2i$",
  truth=lambda vals: only(vals, lambda z_: bool(Abs(z_-1) <= 3) and bool(Abs(z_) > Abs(z_-4))), tag='المحل الهندسي: عدد يحقق نظام متباينات', lead=NOTE_I(22, 24)),
# [gap N6] NEW FORM: the AREA of the region of a system: a disk and an angle with the same centre make a circular sector; skills S1 pp. 180-191 (regions). Site before: the
# region from its figure or its inequalities, never its area. Options = the half of the sector's area lost x the radius not squared
Q('f43q23', U4[3], 'medium',
  r"مساحة المنطقة التي يُحدّدها في المستوى المركّب نظام المتباينات: $|z-2-i|\le3\ ,\ -\dfrac{\pi}{6}\le\text{Arg}(z-2-i)\le\dfrac{\pi}{2}$ بالوحدات المربّعة هي:",
  [O(r'3\pi', 3*P), O(r'6\pi', 6*P), O(r'\pi', P), O(r'2\pi', 2*P)],
  r"القرص مركزه $(2,\,1)$ ونصف قطره $3$ ، والشعاعان يبدآن من المركز نفسه، فالمنطقة قطاع دائري زاويته $\dfrac{\pi}{2}+\dfrac{\pi}{6}=\dfrac{2\pi}{3}$" "\n"
  r"المساحة: $\dfrac12r^2\theta=\dfrac12(9)\left(\dfrac{2\pi}{3}\right)=3\pi$",
  truth=lambda: integrate(integrate(X, (X, 0, 3)), (t, -P/6, P/2)), tag='المحل الهندسي: مساحة منطقة'),
# [gap N7] NEW FORM: TWO numbers move on two circles: the least |z - w| lies on the line of the centres; skills S1 pp. 180-191 (circles). Site before: the greatest or least
# |z| on one circle (u4e9q12). Options = the two radii added or subtracted on the wrong side
Q('f43q24', U4[3], 'hard',
  r"إذا كان $z$ و $w$ عددين مركّبين يحقّقان: $|z-1-2i|=2\ ,\ |w-9-8i|=3$ ، فإنّ أصغر قيمة ممكنة للمقدار $|z-w|$ هي:",
  [O('5', 5), O('15', 15), O('9', 9), O('11', 11)],
  r"$z$ على دائرة مركزها $(1,\,2)$ ونصف قطرها $2$ ، و $w$ على دائرة مركزها $(9,\,8)$ ونصف قطرها $3$ ، والبُعد بين المركزين $\sqrt{8^2+6^2}=10$" "\n"
  r"أقصر مسافة بين نقطتين على الدائرتين تقع على خطّ المركزين: $10-2-3=5$",
  truth=lambda: Abs((1+2*I)-(9+8*I))-2-3, tag='المحل الهندسي: أقصر مسافة بين دائرتين'),
]
