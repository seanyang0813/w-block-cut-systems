"""Independent replay of free-word, abelian-lattice and integer cocore gates.

Standard library only. No producer, old cellular routines, Smith solver,
matrix inverse, Hurwitz search or geometric-realization claim is imported.
"""
from __future__ import annotations

from copy import deepcopy
from itertools import product
import json
from pathlib import Path


IDENTITY = ((1,), (2,), (3,), (4,))
R = (1, -2, 3, -4, -1, 2, -3, 4)
SOURCE = ((1,), (1, -2, 1, -4, 3, -2, 1),
          (1, -2, 3, -2, 1, -4), (1, -2, 3, -1, 2, -3))
NAMES = ('B0', 'B1', 'B2', 'c')
GROUP = tuple(product(range(3), repeat=2))
RHO = ((0, 0), (1, 0), (0, 1), (1, 1))
POSITIVE = (
    ((1, -2, 1), (1,), (3,), (4,)),
    ((1,), (2, -3, 2), (2,), (4,)),
    ((1,), (2,), (3, -4, 3), (3,)),
    ((1,), (2,), (3,), (3, -2, 1, 4)),
    ((1, -4, 3, -2, 1), (2, -4, 3, -2, 1), (3, -4, 3, -2, 1), (3, -2, 1)))
NEGATIVE = (
    ((2,), (2, -1, 2), (3,), (4,)),
    ((1,), (3,), (3, -2, 3), (4,)),
    ((1,), (2,), (4,), (4, -3, 4)),
    ((1,), (2,), (3,), (-1, 2, -3, 4)),
    ((2, -3, 4), (2, -1, 2, -3, 4), (3, -1, 2, -3, 4), (4, -1, 2, -3, 4)))
B0 = (1, 2, 3, 4, 5, -4, -3, -2, -1)
B1 = (1, 1, 2, 3, 4, -3, -2, -1, -1)
B2 = (2, 1, 1, 2, 3, -2, -1, -1, -2)
F = (B0+B1+B2+(2, 1)*6)*2


def require(condition, message):
    if not condition:
        raise ValueError(message)


def word_list(value, maximum=4):
    return isinstance(value, list) and all(type(t) is int and 1 <= abs(t) <= maximum for t in value)


def word_state(value):
    return isinstance(value, dict) and all(word_list(w) for w in value.values())


def reduce_word(word):
    out = []
    for letter in word:
        require(type(letter) is int and letter != 0, 'noninteger or zero word letter')
        if out and out[-1] == -letter:
            out.pop()
        else:
            out.append(letter)
    return tuple(out)


def inverse(word):
    return tuple(-letter for letter in reversed(word))


def substitute(word, images):
    require(all(1 <= abs(t) <= len(images) for t in word), 'word generator out of range')
    return reduce_word(t for letter in word for t in
                       (images[letter-1] if letter > 0 else inverse(images[-letter-1])))


def compose(left, right):
    return tuple(substitute(word, left) for word in right)


def action(word):
    result = IDENTITY
    for t in word:
        require(type(t) is int and 1 <= abs(t) <= 5, 'invalid chain letter')
        result = compose(result, (POSITIVE if t > 0 else NEGATIVE)[abs(t)-1])
    return result


def conjugate(prefix, word):
    return reduce_word(tuple(prefix)+tuple(word)+inverse(prefix))


def plus(g, h):
    return ((g[0]+h[0]) % 3, (g[1]+h[1]) % 3)


def boundary(words):
    matrix = [[0]*(9*len(words)) for _ in range(36)]
    for face, word in enumerate(words):
        for lift, start in enumerate(GROUP):
            vertex = start
            for letter in word:
                step = RHO[abs(letter)-1]
                if letter < 0:
                    vertex = plus(vertex, (-step[0], -step[1]))
                matrix[9*(abs(letter)-1)+GROUP.index(vertex)][9*face+lift] += 1 if letter > 0 else -1
                if letter > 0:
                    vertex = plus(vertex, step)
            require(vertex == start, 'source relation survives the native quotient')
    return matrix


def determinant(matrix):
    """Fraction-free integer elimination; no modular or numerical rank test."""
    a = [row[:] for row in matrix]
    sign, previous = 1, 1
    for k in range(len(a)-1):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        current = a[k][k]
        for i in range(k+1, len(a)):
            for j in range(k+1, len(a)):
                numerator = current*a[i][j]-a[i][k]*a[k][j]
                require(numerator % previous == 0, 'nonexact Bareiss division')
                a[i][j] = numerator//previous
            a[i][k] = 0
        previous = current
    return sign*a[-1][-1]


def integer_square(matrix, size):
    require(isinstance(matrix, list) and len(matrix) == size and
            all(isinstance(row, list) and len(row) == size and
                all(type(v) is int for v in row) for row in matrix), 'malformed integer matrix')
    return matrix


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def replay(witness):
    require(witness.get('schema') == 'matsumoto-section-exterior-algebra/v1', 'unknown schema')
    source = witness.get('source_relators')
    require(isinstance(source, list) and all(word_list(w) for w in source) and
            source == [list(w) for w in SOURCE], 'source relators changed')
    require(word_list(witness.get('surface_relator')) and witness['surface_relator'] == list(R), 'surface boundary changed')
    state = {name: list(word) for name, word in zip(NAMES, SOURCE)}
    current_R, eliminated = R, []
    require(len(witness['eliminations']) == 2, 'wrong number of Tietze eliminations')
    for step in witness['eliminations']:
        require(step['operation'] == 'eliminate-generator/v1', 'unregistered Tietze operation')
        require(word_state(step['input']) and step['input'] == state, 'Tietze expected state mismatch')
        g, image, label = step['generator'], step['image'], step['relator']
        require(type(g) is int and 1 <= g <= 4 and g not in eliminated, 'invalid elimination generator')
        require(label in state and all(type(t) is int and 1 <= abs(t) <= 4 and
                                      abs(t) not in eliminated+[g] for t in image), 'invalid elimination image')
        relation = (g,)+inverse(image)
        require(conjugate(step['conjugator'], relation) == tuple(state[label]), 'eliminating relation not justified')
        images = tuple(tuple(image) if i == g else (i,) for i in range(1, 5))
        state = {key: list(substitute(word, images)) for key, word in state.items() if key != label}
        current_R = substitute(current_R, images)
        require(word_state(step['output']) and step['output'] == state, 'Tietze output mismatch')
        eliminated.append(g)
    C = (-2, 4, 2, -4)
    require(eliminated == [1, 3] and state == {'B2': list(C), 'c': list(C)}, 'not the claimed torus presentation')
    factors = witness['boundary_conjugate_commutator_factors']
    reduced_R = reduce_word(t for prefix in factors for t in conjugate(prefix, C))
    require(current_R == tuple(witness['boundary_after_elimination']) == reduced_R, 'boundary not in the proved normal closure')
    for positive, negative in zip(POSITIVE, NEGATIVE):
        require(compose(positive, negative) == compose(negative, positive) == IDENTITY, 'chain inverse failed')
        require(substitute(R, positive) == substitute(R, negative) == R, 'chain fails to fix actual boundary')
    require(action(F) == tuple(conjugate(R, generator) for generator in IDENTITY), 'one-block boundary exponent is not one')
    require(len(witness['pieces']) == 2, 'wrong actual-pair size')
    results = []
    for expected, piece in zip((0, -3), witness['pieces']):
        parameter = piece['parameter']
        require(type(parameter) is int and parameter == expected, 'wrong actual parameter')
        theta, q, alpha = (3, 4, -2, -3, -3, -3, -3), (1, 2, 3, 4, 5)*2, (1, 1, 2, 3)
        h = alpha + inverse(B0)*(-parameter) + theta + q
        require(word_list(piece['conjugator'], 5) and piece['conjugator'] == list(h), 'actual conjugator changed')
        require(substitute(R, action(h)) == R, 'actual conjugator changes boundary word')
        words = tuple(substitute(w, action(h)) for w in SOURCE)*2+SOURCE*2+(R,)
        weights = ((0, 0), (1, 0), (2, 1), (0, 1))
        extra = [[sum((1 if t > 0 else -1)*weights[abs(t)-1][j] for t in word)
                  for word in words[:4]] for j in range(2)]
        claimed_extra = piece['additional_abelian_relations']
        require(isinstance(claimed_extra, list) and all(isinstance(row, list) and
                all(type(v) is int for v in row) for row in claimed_extra) and
                extra == claimed_extra, 'wrong abelian quotient matrix')
        require(all(v % 3 == 0 for row in extra for v in row), 'extra relations not in three times lattice')
        require(any(abs(extra[0][i]*extra[1][j]-extra[0][j]*extra[1][i]) == 9
                    for i in range(4) for j in range(i+1, 4)), 'extra relations do not fill three times lattice')
        matrix = boundary(words)
        rows, cols = piece['unit_minor_rows'], piece['unit_minor_columns']
        require(len(rows) == len(set(rows)) == len(cols) == len(set(cols)) == 28 and
                all(type(i) is int and 0 <= i < 36 for i in rows) and
                all(type(j) is int and 0 <= j < 144 for j in cols), 'invalid thimble unit-minor coordinates')
        require(abs(determinant([[matrix[i][j] for j in cols] for i in rows])) == 1, 'minor is not an integer unit')
        sparse = piece['cocore_projection_lift']
        require(all(isinstance(pair, list) and len(pair) == 2 and
                    type(pair[0]) is int and 0 <= pair[0] < 153 and
                    type(pair[1]) is int and pair[1] != 0 for pair in sparse) and
                len({pair[0] for pair in sparse}) == len(sparse), 'malformed sparse cycle')
        vector = [0]*153
        for i, coefficient in sparse:
            vector[i] = coefficient
        require(vector[144:] == [1]+[0]*8, 'not a lift of the native unit cap face')
        for g in GROUP:
            translate = [0]*153
            for i, coefficient in enumerate(vector):
                translate[9*(i//9)+GROUP.index(plus(GROUP[i % 9], g))] = coefficient
            require(all(sum(v*a for v, a in zip(translate, row)) == 0 for row in matrix), 'translated cocore lift is not a cycle')
            require(translate[144:] == [int(label == g) for label in GROUP], 'wrong translated disk label')
        results.append({'parameter': parameter, 'section_exterior_group': 'C3 x C3',
                        'integer_thimble_boundary_rank': 28,
                        'covered_pi2_rank': 116, 'cocore_projection_regular_orbit_checked': 9})
    peripheral = witness['peripheral_abelian_presentation']
    require(type(peripheral['bindings']) is int and peripheral['bindings'] == 9 and
            type(peripheral['boundary_twist_exponent']) is int and
            peripheral['boundary_twist_exponent'] == 2, 'wrong open-book boundary source')
    matrix = integer_square(peripheral['relation_matrix'], 10)
    expected = [[2*int(i == j) if i < 9 and j < 9 else
                 int(i != j) for j in range(10)] for i in range(10)]
    require(matrix == expected, 'wrong actual peripheral relation matrix')
    left = integer_square(peripheral['left_unimodular'], 10)
    right = integer_square(peripheral['right_unimodular'], 10)
    diagonal = peripheral['diagonal']
    require(len(diagonal) == 10 and all(type(v) is int for v in diagonal) and
            [abs(v) for v in diagonal] == [1, 1]+[2]*7+[18], 'wrong peripheral invariant factors')
    require(abs(determinant(left)) == abs(determinant(right)) == 1 and
            multiply(multiply(left, matrix), right) ==
            [[diagonal[i] if i == j else 0 for j in range(10)] for i in range(10)],
            'peripheral integer diagonalization failed')
    return {'Tietze_quotient': 'Z^2', 'boundary_normal_closure_checked': True,
            'one_block_free_action': 'Inn(R)', 'pieces': results,
            'covered_exterior_boundary_H1': 'Z^20 + (Z/2)^7 + Z/18',
            'covered_exterior_boundary_H1_is_torsion_free': False,
            'geometric_handle_or_disk_equivalence_mechanically_proved': False}


def main():
    path = Path(__file__).with_name('matsumoto_section_exterior_witness.json')
    witness = json.loads(path.read_text())
    result = replay(witness)
    bad_cases = []
    bad = deepcopy(witness); bad['schema'] = 'unknown'; bad_cases.append(bad)
    bad = deepcopy(witness); bad['eliminations'][0]['operation'] = 'unregistered'; bad_cases.append(bad)
    bad = deepcopy(witness); bad['eliminations'][1]['input']['B1'][0] = 2; bad_cases.append(bad)
    bad = deepcopy(witness); bad['eliminations'][1]['image'] = [4, 2]; bad_cases.append(bad)
    bad = deepcopy(witness); bad['boundary_conjugate_commutator_factors'] = [[]]; bad_cases.append(bad)
    bad = deepcopy(witness); bad['source_relators'][0] = [2]; bad_cases.append(bad)
    bad = deepcopy(witness); bad['source_relators'][0] = [True]; bad_cases.append(bad)
    bad = deepcopy(witness); bad['eliminations'][0]['input']['B0'] = [True]; bad_cases.append(bad)
    bad = deepcopy(witness); bad['pieces'][0]['parameter'] = False; bad_cases.append(bad)
    bad = deepcopy(witness); bad['pieces'][1]['conjugator'][0] = -1; bad_cases.append(bad)
    bad = deepcopy(witness); bad['pieces'][0]['additional_abelian_relations'][0][0] += 1; bad_cases.append(bad)
    bad = deepcopy(witness); bad['pieces'][0]['unit_minor_columns'][0] = 144; bad_cases.append(bad)
    bad = deepcopy(witness); bad['pieces'][0]['cocore_projection_lift'][-1][1] *= -1; bad_cases.append(bad)
    bad = deepcopy(witness); bad['peripheral_abelian_presentation']['relation_matrix'][0][9] = 2; bad_cases.append(bad)
    bad = deepcopy(witness); bad['peripheral_abelian_presentation']['diagonal'][-1] = 9; bad_cases.append(bad)
    bad = deepcopy(witness); bad['peripheral_abelian_presentation']['left_unimodular'][0][0] += 1; bad_cases.append(bad)
    for bad in bad_cases:
        try:
            replay(bad)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid exterior witness accepted')
    alternative = deepcopy(witness)
    alternative['eliminations'][0]['conjugator'] = [1]
    replay(alternative)
    alternative = deepcopy(witness)
    lift = dict(alternative['pieces'][0]['cocore_projection_lift'])
    for i, value in ((0, 1), (36, -1)):
        lift[i] = lift.get(i, 0)+value
    alternative['pieces'][0]['cocore_projection_lift'] = [[i, value] for i, value in sorted(lift.items()) if value]
    replay(alternative)
    print(json.dumps({'schema': 'matsumoto-section-exterior-replay/v1', 'result': result,
                      'negative_controls_passed': len(bad_cases),
                      'valid_alternative_elimination_and_cycle_accepted': True,
                      'imports_producer_or_existing_cellular_pipeline': False}, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
