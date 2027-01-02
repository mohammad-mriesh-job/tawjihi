"""Original ministry papers as timed exams: the ministry's own items, printed exactly in its order (nothing shuffled).
Papers: 2 July 2026 (ministry_2026.py, the ministry's wording) and 2 January 2027 (ministry_2027_01.py, the same items with our
own short wording). A new session is appended after the existing ones."""
import json
import os
from qb import build_mock
import ministry_2026 as m26
import ministry_2027_01 as m27j

# the results analysis groups the patterns as the full-year mock papers do: pattern -> skill, read from their data file
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'mock-exams', 'fy.ts'), encoding='utf-8') as f_:
    body = f_.read()
fy = json.loads(body[body.index('MockSet = ') + 10:body.rindex(';\n\nexport default')])
SKILL = {q_['pattern']: q_['tag'] for paper in fy['exams'] for q_ in paper['questions']}
assert not set(m27j.NEW_PATTERNS) & set(SKILL) and set(m27j.NEW_PATTERNS.values()) <= set(SKILL.values())
SKILL.update(m27j.NEW_PATTERNS)
for q_ in m26.ITEMS + m27j.ITEMS:
    q_.pattern, q_.tag = q_.tag, SKILL[q_.tag]

papers = [dict(id='ministry-2026', model=1, title='ورقة الوزارة 2026', minutes=180, itemsPerPage=m26.ITEMS_PER_PAGE,
               official=dict(session='امتحان شهادة الدراسة الثانوية العامة لعام 2026', date='الخميس 2/7/2026'), questions=m26.ITEMS),
          # marks: the ministry's mark of the subject, which the result is also given in; reworded: our wording, not the ministry's
          dict(id='ministry-2027-01', model=1, title='ورقة الوزارة التكميلية — كانون الثاني 2027', minutes=180,
               itemsPerPage=m27j.ITEMS_PER_PAGE, marks=175,
               official=dict(session='امتحان شهادة الدراسة الثانوية العامة التكميلي', date='السبت 2/1/2027', reworded=True),
               questions=m27j.ITEMS)]

if __name__ == '__main__':
    meta = dict(id='ministry', title='أوراق الوزارة الأصلية', subtitle='الوحدات 1–7 · 50 فقرة · 3 ساعات')
    build_mock(meta, papers, 'ministry', as_printed=True)
