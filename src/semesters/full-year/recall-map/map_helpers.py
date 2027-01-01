"""Helpers of the recall map: a card is a prompt (front) and what the student must recall (back).

eq / dv / integ print a formula after checking the printed LaTeX itself (parsed by qb.parse_tex); ok() checks what
cannot be parsed (vectors, loci, probabilities, worked examples) on concrete numbers. card() refuses a card with no
check unless it is marked concept=True (a rule in words)."""
import json
import os
import re
from functools import lru_cache
from sympy import Symbol, diff, log
from qb import parse_tex, same

STATS = {'checks': 0, 'concept': 0}
_since = [0]


def _p(tex):
    r"""parse_tex reads x\ln a as \ln a alone, so the product is made explicit first (the printed text keeps no dot)"""
    e_ = parse_tex(re.sub(r'(?<=[a-z0-9}])\\ln', r'\\cdot\\ln', tex))
    # an unevaluated log(x, a) is differentiated as if it had no base
    return e_.replace(lambda n_: n_.func is log and len(n_.args) == 2, lambda n_: log(n_.args[0])/log(n_.args[1]))


def _hit():
    STATS['checks'] += 1
    _since[0] += 1


@lru_cache(maxsize=None)  # the unit sheets repeat formulas of the cards: each one is verified once
def eq(tex):
    """a chain of equal expressions: every side is parsed and compared with the first one"""
    sides = [_p(s_) for s_ in tex.split('=')]
    assert len(sides) > 1 and all(same(sides[0], s_) for s_ in sides[1:]), tex
    _hit()
    return f'$${tex}$$'


@lru_cache(maxsize=None)
def dv(f_, df_, var='x'):
    assert same(diff(_p(f_), Symbol(var)), _p(df_)), (f_, df_)
    _hit()
    return rf'$$\frac{{d}}{{d{var}}}\left({f_}\right)={df_}$$'


@lru_cache(maxsize=None)
def integ(f_, big, var='x'):
    assert same(diff(_p(big), Symbol(var)), _p(f_)), (f_, big)
    _hit()
    return rf'$$\int {f_}\,d{var}={big}+C$$'


def eqi(tex):
    """eq, printed inside a line (the unit sheets)"""
    eq(tex)
    return f'${_tall(tex)}$'


def dvi(f_, df_):
    """a derivative printed inside a line: (f)' = df"""
    dv(f_, df_)
    return rf'$({f_})^{{\prime}}={_tall(df_)}$'


def integi(f_, big):
    """an antiderivative printed inside a line; + C is said once at the top of the lesson"""
    integ(f_, big)
    return rf'$\int {f_}\,dx={_tall(big)}$'


def ok(*conds):
    for c_ in conds:
        assert bool(c_), 'recall map: a check failed'
        _hit()
    return ''


def _tall(tex):
    r"""( … ) around a fraction becomes \left( … \right)"""
    stack, pairs = [], []
    for i_, ch in enumerate(tex):
        if ch == '(':
            stack.append(i_)
        elif ch == ')' and stack:
            j_ = stack.pop()
            if r'\frac' in tex[j_:i_] and not tex[:j_].endswith(r'\left'):
                pairs += [(j_, r'\!\left(' if re.search(r'(sin|cos|tan|sec)$', tex[:j_]) else r'\left('), (i_, r'\right)')]
    for i_, new in sorted(pairs, reverse=True):
        tex = tex[:i_] + new + tex[i_ + 1:]
    return tex


def _rows(m_):
    """a wide display row with several entries becomes one row per entry, so it fits a phone"""
    parts = m_[1].split(r'\ ,\quad ')
    wide = len(re.sub(r'\\[A-Za-z]+', 'x', m_[1])) > 28
    return ''.join(f'$${_tall(p_.strip())}$$' for p_ in (parts if wide else [m_[1]]))


def _set(t_):
    r"""Arabic typesetting: a list inside one formula becomes one formula per entry (a narrow column can break it between
    entries only), and a final dot after a formula is dropped (the browser may put it alone on a new line)"""
    t_ = re.sub(r'\$\$([^$]+)\$\$', _rows, t_)
    t_ = re.sub(r'(?<!\$)\$([^$]+)\$(?!\$)', lambda m_: ' ، '.join(f'${p_.strip()}$' for p_ in m_[1].split(r'\ ,\ ')), t_)
    return re.sub(r'\$ ?\.(?=\n|$)', '$', t_)


CARDS = {'laws': [], 'ideas': [], 'mistakes': []}
NEW = [False]  # set by the files of the second edition (2027-01-01): their cards carry new=True, so she can open them alone


def card(kind, cid, unit, front, back, *checks, note='', ex='', ref='', concept=False):
    """kind: laws | ideas | mistakes; checks are the (already evaluated) results of ok()"""
    assert re.fullmatch(r'[lim][0-7]-[a-z0-9-]+', cid) and cid[0] == kind[0], cid
    assert cid[1] == str(unit) and all(c_['id'] != cid for k_ in CARDS.values() for c_ in k_), cid
    assert _since[0] or concept, f'{cid}: nothing checked'
    if not _since[0]:
        STATS['concept'] += 1
    _since[0] = 0
    for t_ in (front, back, note, ex):
        assert t_.count('$') % 2 == 0, cid
        for m_ in re.findall(r'\$\$([^$]+)\$\$|\$([^$]+)\$', t_):
            f_ = (m_[0] or m_[1]).strip()
            assert not re.search('[\u0600-\u06ff]', f_), (cid, 'Arabic inside a formula', f_)
            assert not re.match(r'=|\\Rightarrow|\\to\b|\\approx', f_), (cid, 'formula starts with a relation', f_)
    front, back, note, ex = map(_set, (front, back, note, ex))
    out = dict(id=cid, unit=unit, front=front, back=back)
    for k_, v_ in (('note', note), ('ex', ex), ('ref', ref)):
        if v_:
            out[k_] = v_
    if NEW[0]:
        out['new'] = True
    CARDS[kind].append(out)


def law(cid, unit, front, back, *checks, **kw):
    card('laws', cid, unit, front, back, *checks, **kw)


def idea(cid, unit, front, back, *checks, **kw):
    card('ideas', cid, unit, front, back, *checks, **kw)


def mistake(cid, front, back, *checks, **kw):
    card('mistakes', cid, 0, front, back, *checks, **kw)


# ---------------------------------------------------------------- the sheet of a unit: every lesson on one page
SHEETS = []


def sheet(unit, key, *lessons):
    """key = the first question to ask in this unit; lessons come from lesson()"""
    assert unit == len(SHEETS) + 1, unit
    SHEETS.append(dict(unit=unit, key=_set(key), lessons=list(lessons)))


def lesson(lid, rows, cards):
    """rows = (label, text) pairs, the lesson in short lines; cards = ids of the cards of this lesson, separated by spaces"""
    out = []
    for label, text in rows:
        for t_ in (label, text):
            assert t_.count('$') % 2 == 0, (lid, label)
            for f_ in re.findall(r'\$([^$]+)\$', t_):
                assert not re.search('[\u0600-\u06ff]', f_), (lid, 'Arabic inside a formula', f_)
                assert not re.match(r'=|\\Rightarrow|\\to\b|\\approx', f_.strip()), (lid, 'formula starts with a relation', f_)
        # two formulas one after the other are kept apart by a dot that is easier to see than a comma
        out.append(dict(label=_set(label), text=re.sub(r'(=[^$]*)\$ ، \$(?=[^$]*=)', r'\1$ • $', _set(text))))
    _since[0] = 0
    return dict(id=lid, rows=out, cards=cards.split())


def check_sheets():
    """every card of units 1-7 belongs to exactly one lesson, and to a lesson of its own unit"""
    listed = [(c_, s_['unit']) for s_ in SHEETS for l_ in s_['lessons'] for c_ in l_['cards']]
    real = {c_['id']: c_['unit'] for k_ in ('laws', 'ideas') for c_ in CARDS[k_]}
    assert len(SHEETS) == 7 and len(listed) == len({c_ for c_, _ in listed}), 'a card is listed twice'
    assert {c_ for c_, _ in listed} == set(real), set(real) ^ {c_ for c_, _ in listed}
    assert all(real[c_] == u_ for c_, u_ in listed)


# ---------------------------------------------------------------- where an idea was asked
_here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(_here, '..', 'mock-exams', 'fy.ts'), encoding='utf-8') as f_:
    _body = f_.read()
_papers = json.loads(_body[_body.index('MockSet = ') + 10:_body.rindex(';\n\nexport default')])['exams']
PRINTED = {q_['id']: (e_['model'], i_) for e_ in _papers for i_, q_ in enumerate(e_['questions'], 1)}


def refs(*codes):
    """'m13' = item 13 of the 2026 ministry paper, 'y2023' = asked in that year's paper, 'f41q8' = an item of our papers
    (printed with the number the student sees, which is not the one in its id)"""
    out = []
    years = [c_[1:] for c_ in codes if c_[0] == 'y']
    items = [c_[1:] for c_ in codes if c_[0] == 'm']
    if items:
        out.append('ورقة 2026، ' + {1: 'الفقرة ', 2: 'الفقرتان '}.get(len(items), 'الفقرات ') + ' و'.join(items))
    if years:
        out.append('وزارة ' + ' و'.join(years))
    for c_ in codes:
        if c_[0] == 'f':
            out.append('النموذج %d، الفقرة %d' % PRINTED[c_])
    assert len(out) == bool(items) + bool(years) + sum(c_[0] == 'f' for c_ in codes)
    return ' · '.join(out)
