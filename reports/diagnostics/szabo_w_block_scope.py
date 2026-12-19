"""Elementary type-cone obstruction, NOT a check of source vanishing cycles."""
from __future__ import annotations

import json


def main():
    blocks = ((4, 3), (6, 2), (16, 2), (18, 1))
    weights = [3*n-4*s for n, s in blocks]
    assert weights == [0, 10, 40, 50] and min(weights) == 0
    source_types = {3: (4, 3), 4: (6, 7), 5: (12, 19)}
    rows = []
    for degree, (n, s) in source_types.items():
        assert (n+2*s) % 10 == 0
        assert (3*n+s) % 5 == 0
        rows.append({'degree': degree, 'source_type': [n, s], '3n_minus_4s': 3*n-4*s,
                     'excluded_from_positive_W_block_products': 3*n-4*s < 0})
    assert [row['excluded_from_positive_W_block_products'] for row in rows] == [False, True, True]
    print(json.dumps({'schema': 'szabo-positive-w-block-cone-check/v1',
                      'source': 'arXiv:2609.34042v1, Theorem B', 'W_block_weights': weights,
                      'results': rows, 'source_curves_or_sections_verified': False,
                      'scope': 'elementary consequence of declared source types; no Hurwitz search'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
