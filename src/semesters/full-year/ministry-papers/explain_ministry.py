"""Teaching explanations of the original ministry papers. The files of each paper key every wrong option by its printed
letter; here the letters become the option indexes the framework uses (0 = the correct option, then the others in order)."""
import ministry_2026
import ministry_2027_01
from explain_ministry_2026_a import EXPLAIN_A
from explain_ministry_2026_b import EXPLAIN_B
from explain_ministry_2027_01 import EXPLAIN_J

EXPLAIN = {}
for prefix, key, items in (('m26q', ministry_2026.KEY, {**EXPLAIN_A, **EXPLAIN_B}), ('m27jq', ministry_2027_01.KEY, EXPLAIN_J)):
    for n_, e_ in items.items():
        others = [c_ for c_ in 'abcd' if c_ != key[n_ - 1]]
        assert sorted(e_['wrong']) == others, f'{prefix}{n_}: explain the options {others}, got {sorted(e_["wrong"])}'
        EXPLAIN[f'{prefix}{n_}'] = dict(e_, wrong={others.index(c_) + 1: r_ for c_, r_ in e_['wrong'].items()})
