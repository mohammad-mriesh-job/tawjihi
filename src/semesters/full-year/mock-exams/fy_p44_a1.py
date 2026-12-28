"""Full-year mock paper 44, items 1-2 (unit 2) and 25 (unit 4); imported by mock_fy.py. Papers 43 and 44 ask only what no question of the site asked before:
the ideas left open by papers 41 and 42, and combinations of two taught skills ([N..], NEW FORM).
The comment above each item starts with its [code]: GAP book = the 2008 student book (S1, with the
page). Numbers and functions are never those of the source."""
from s1_helpers import *
from fy_helpers import *


def largest_m44(re_):
    """the largest 2pq over the positive integers with p^2 - q^2 = re_ (item 25)"""
    return Integer(max(2*p_*q_ for p_ in range(1, 60) for q_ in range(1, 60) if p_**2 - q_**2 == re_))


A44_1 = [
# ---------------- unit 2
# [gap N13] NEW FORM: the PRODUCT (1 + tan A)(1 + tan B) with only A + B known: the identity gives tan A + tan B + tan A tan B as one block; skills S1 pp. 38-49 (sum
# identities). Site before: tan(A + B) from the two values, or tan A from tan B (u2e7q2, f16q4). Options = the first 1 of the expansion forgotten, both tangents taken as 1,
# sum and product both taken as 1
Q('f44q1', U2[1], 'medium',
  r"إذا كان: $A+B=\dfrac{\pi}{4}$ ، فإنّ قيمة المقدار: $(1+\tan A)(1+\tan B)$ هي:",
  [O('2', 2), O('1', 1), O('4', 4), O('3', 3)],
  r"$\tan(A+B)=\dfrac{\tan A+\tan B}{1-\tan A\tan B}=1 \Rightarrow \tan A+\tan B+\tan A\tan B=1$" "\n"
  r"$(1+\tan A)(1+\tan B)=1+(\tan A+\tan B+\tan A\tan B)=1+1=2$",
  truth=lambda: simplify((1+tan(x))*(1+(1-tan(x))/(1+tan(x)))), tag='ظل المجموع: قيمة مقدار دون معرفة الزاويتين'),
# [gap B11] GAP book: open sin 2x inside a sum so that a common factor leaves sin^2 x + cos^2 x; S1 p. 60 ex 26. Site before: sin 2x in products only to find cos 3x or sin 3x (u2e3q7, f34q5).
# Options = the 2 lost x the wrong common factor
Q('f44q2', U2[2], 'easy',
  F(r"أبسط صورة للمقدار: $«0»$ هي:", (r'\cos x\sin 2x+2\sin^{3}x', cos(x)*sin(2*x)+2*sin(x)**3)),
  [O(r'2\sin x', 2*sin(x)), O(r'\sin x', sin(x)), O(r'2\cos x', 2*cos(x)), O(r'\cos x', cos(x))],
  r"$\cos x\sin2x=\cos x(2\sin x\cos x)=2\sin x\cos^2x$" "\n"
  r"$2\sin x\cos^2x+2\sin^3x=2\sin x(\cos^2x+\sin^2x)=2\sin x$",
  truth=lambda: cos(x)*sin(2*x)+2*sin(x)**3, tag='ضعف الزاوية: عامل مشترك ثم متطابقة فيثاغورس'),
# ---------------- unit 4
# [gap B26] GAP book: two positive INTEGERS with p^2 - q^2 given: the real part is factored as (p - q)(p + q), and the possible values of 2pq are compared; S1 p. 179 ex 48-50. Site before: p and q
# real, found from two equations. Options = the other pair (5, 2) x the 2 of 2pq lost
Q('f44q25', U4[2], 'hard',
  r"إذا كان: $(p+iq)^{2}=21+im$ ، حيث $i=\sqrt{-1}$ ، و $p$ و $q$ عددان صحيحان موجبان، فإنّ أكبر قيمة ممكنة للعدد الحقيقي $m$ هي:",
  [O('220', 220), O('20', 20), O('110', 110), O('10', 10)],
  r"$(p+iq)^2=(p^2-q^2)+2pq\,i \Rightarrow (p-q)(p+q)=21\ ,\ m=2pq$" "\n"
  r"$21=1\times21$: $p=11\ ,\ q=10 \Rightarrow m=220$ ، و $21=3\times7$: $p=5\ ,\ q=2 \Rightarrow m=20$ ، والأكبر $220$",
  truth=lambda: largest_m44(21), tag='تساوي عددين مركبين: أعداد صحيحة'),
]
