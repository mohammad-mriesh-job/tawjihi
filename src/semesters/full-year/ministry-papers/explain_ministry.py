"""Teaching explanations of the original ministry papers. The files of each paper key every wrong option by its printed
letter; here the letters become the option indexes the framework uses (0 = the correct option, then the others in order)."""
from explain_ministry_2026_a import EXPLAIN_A
from explain_ministry_2026_b import EXPLAIN_B
from ministry_2026 import KEY

EXPLAIN = {}
for n_, e_ in {**EXPLAIN_A, **EXPLAIN_B}.items():
    others = [c_ for c_ in 'abcd' if c_ != KEY[n_ - 1]]
    assert sorted(e_['wrong']) == others, f'item {n_}: explain the options {others}, got {sorted(e_["wrong"])}'
    EXPLAIN[f'm26q{n_}'] = dict(e_, wrong={others.index(c_) + 1: r_ for c_, r_ in e_['wrong'].items()})
