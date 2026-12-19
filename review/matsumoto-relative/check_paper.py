"""Manuscript consistency checks, not verification of its mathematical proof."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def check(source: str) -> dict:
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    if len(labels) != len(set(labels)):
        raise ValueError('duplicate paper label')
    for label in re.findall(r'\\(?:ref|eqref)\{([^}]+)\}', source):
        if label not in labels:
            raise ValueError('unresolved paper reference')
    bib = re.findall(r'\\bibitem\{([^}]+)\}', source)
    if len(bib) != len(set(bib)):
        raise ValueError('duplicate bibliography entry')
    for keys in re.findall(r'\\cite(?:\[[^]]*\])?\{([^}]+)\}', source):
        if any(key.strip() not in bib for key in keys.split(',')):
            raise ValueError('unresolved paper citation')
    paths = re.findall(r'\\path\{([^}]+)\}', source)
    for name in paths:
        if name.startswith('reports/'):
            target = ROOT/name
        elif name.endswith('.py'):
            target = ROOT/'reports/diagnostics'/name
        else:
            target = HERE/name
        if not target.exists():
            raise ValueError('missing paper verification resource')
    required = ('Source and encoded comparison data',
                'All theorems about', 'relative to Input~\\ref{input}',
                'not a lift of a prescribed', 'No bound on $r$',
                'normalized $\\Z_3$-lattice',
                'neither an isomorphism', 'or novelty claim',
                'This particular displayed residue map',
                'No assertion is made about every',
                'not all formally proved in Lean')
    if any(text not in source for text in required):
        raise ValueError('missing mathematical scope boundary')
    return {'labels_checked': len(labels), 'bibliography_entries_checked': len(bib),
            'verification_paths_checked': len(paths), 'scope_boundaries_checked': len(required)}


def main():
    source = (HERE/'PAPER.tex').read_text()
    result = check(source)
    bad = [source+'\\ref{absent}', source+'\\cite{absent}',
           source+'\\label{main}', source+'\\path{absent.py}',
           source.replace('Source and encoded comparison data', 'Undocumented assumptions'),
           source.replace('normalized $\\Z_3$-lattice', 'normalized integral lattice')]
    for candidate in bad:
        try:
            check(candidate)
        except ValueError:
            pass
        else:
            raise AssertionError('false paper consistency control accepted')
    log = ROOT/'output/pdf/PAPER.log'
    if any(text in log.read_text(errors='replace') for text in
           ('Overfull', 'undefined references', 'Undefined control sequence')):
        raise ValueError('unresolved final TeX warning')
    print(json.dumps({'schema': 'matsumoto-paper-consistency/v1', **result,
                      'negative_controls_passed': len(bad),
                      'source_sha256': hashlib.sha256(source.encode()).hexdigest(),
                      'scope': 'references, resources, explicit assumptions and TeX warnings; not a mathematical proof or visual page review'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
