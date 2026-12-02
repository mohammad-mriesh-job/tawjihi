"""Teaching explanations of the full-year mock papers: one file per paper half (explain_fy_p<k>_a.py, explain_fy_p<k>_b.py)."""
import os
from importlib import import_module

EXPLAIN = {}
for n_ in [int(q_) for q_ in os.environ.get('FY_PAPERS', '').split(',') if q_] or range(1, 11):
    for part_ in 'ab':
        ex_ = import_module(f'explain_fy_p{n_}_{part_}').EXPLAIN
        assert not set(ex_) & set(EXPLAIN), sorted(set(ex_) & set(EXPLAIN))
        EXPLAIN.update(ex_)
