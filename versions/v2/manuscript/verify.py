#!/usr/bin/env python3
"""Exact finite checks for corner-occupied strips of widths one through seven."""

from argparse import ArgumentParser
from itertools import combinations
from pathlib import Path

COEFFICIENTS = {
    1: (1, 1),
    2: (1, 2),
    3: (2, 3, -2),
    4: (2, 7, -2, -3),
    5: (2, 16, 1, -27, 1, 4),
    6: (3, 30, -17, -138, 85, 116, -42, -32),
    7: (6, 50, -171, -514, 1800, 845, -5430, 704, 6175, -1762, -2810,
        870, 392, -120),
}
ROW_COUNTS = (2, 3, 5, 8, 13, 21, 34)
NUMERATORS = {
    1: (1, 0),
    2: (1, 0),
    3: (2, -1, 0),
    4: (3, -1, -2, 0),
    5: (5, 1, -14, 1, 2, 0),
    6: (8, -3, -64, 41, 63, -24, -18, 0),
}
MODULUS = 1_000_000_007


def require(condition, message):
    if not condition:
        raise ValueError(message)


def columns(width, count):
    masks = [row for row in range(1 << width) if not row & (row << 1)]
    require(len(masks) == ROW_COUNTS[width - 1], f'Row count at width {width}')
    adjacent = [[index for index, other in enumerate(masks)
                 if not other & (row | (row << 1) | (row >> 1))] for row in masks]
    vectors = [[1] * len(masks)]
    for _ in range(count - 1):
        previous = vectors[-1]
        vectors.append([sum(previous[index] for index in neighbors)
                        for neighbors in adjacent])
    counts = [sum(value for row, value in zip(masks, vector) if row & 1)
              for vector in vectors]
    return masks, vectors, counts


def determinant_mod(matrix):
    values = [[entry % MODULUS for entry in row] for row in matrix]
    result = 1
    for index in range(len(values)):
        pivot = next((row for row in range(index, len(values)) if values[row][index]), None)
        if pivot is None:
            return 0
        if pivot != index:
            values[index], values[pivot] = values[pivot], values[index]
            result = -result
        entry = values[index][index]
        result = result * entry % MODULUS
        inverse = pow(entry, -1, MODULUS)
        for row in range(index + 1, len(values)):
            factor = values[row][index] * inverse % MODULUS
            for col in range(index, len(values)):
                values[row][col] = (values[row][col] - factor * values[index][col]) % MODULUS
    return result % MODULUS


def brute_count(height):
    if height == 0:
        return 0
    cells = [divmod(index, 4) for index in range(4 * height)]
    attacks = [((1 << first) | (1 << second))
               for (first, left), (second, right) in combinations(enumerate(cells), 2)
               if max(abs(left[0] - right[0]), abs(left[1] - right[1])) == 1]
    return sum(not any(board & edge == edge for edge in attacks)
               for board in range(1, 1 << len(cells), 2))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--oeis-bfile', type=Path, help='optional A228502 table of 210 values')
    args = parser.parse_args()
    for width, coeffs in COEFFICIENTS.items():
        degree = len(coeffs)
        masks, vectors, counts = columns(width, max(degree + 1, 2 * degree - 1))
        differences = [vectors[degree][index] - sum(
            value * vectors[degree - step][index]
            for step, value in enumerate(coeffs, 1)) for index in range(len(masks))]
        require(not any(differences), f'Continuation certificate at width {width}')
        hankel = [counts[index:index + degree] for index in range(degree)]
        residue = determinant_mod(hankel)
        require(residue and coeffs[-1], f'Minimality certificate at width {width}')
        print(f'w={width}: {len(masks)} zero residuals; d={degree}; '
              f'det(H) mod {MODULUS} = {residue}')
        if width in NUMERATORS:
            initial = [0, *counts[:degree]]
            numerator = tuple(initial[index] - sum(
                coefficient * initial[index - step]
                for step, coefficient in enumerate(coeffs[:index], 1))
                for index in range(1, degree + 1))
            require(numerator == NUMERATORS[width], f'Numerator at width {width}')
            print(f'w={width}: coefficients of x^1 through x^{degree} in D_w F_w = {numerator}')

    masks, vectors, counts = columns(4, 210 if args.oeis_bfile else 5)
    expected = [[1, 8, 21, 93, 314], [1, 3, 13, 45, 172],
                [1, 2, 11, 34, 138], [1, 1, 8, 21, 93]]
    types = (0, 1, 2, 2, 3, 1, 3, 3)
    for index, row_type in enumerate(types):
        require([vector[index] for vector in vectors[:5]] == expected[row_type],
                f'Four-state reduction, row {masks[index]}')
    initial = [brute_count(height) for height in range(5)]
    require(initial == [0, 3, 5, 29, 87] == [0, *counts[:4]], 'Initial board counts')
    divisor = (1, -2, -7, 2, 3)
    low = [sum(divisor[step] * initial[index - step] for step in range(index + 1))
           for index in range(5)]
    require(low == [0, 3, -1, -2, 0], 'Initial coefficients of denominator times series')
    print(f'Width 4, literal boards n=0..4: {initial}; product coefficients: {low}')
    if args.oeis_bfile:
        entries = [tuple(map(int, line.split())) for line in args.oeis_bfile.read_text().splitlines()
                   if line.strip() and not line.lstrip().startswith('#')]
        require(entries == list(enumerate(counts, 1)), 'Published A228502 b-file values')
        print('Width 4: all 210 values agree with the A228502 b-file.')


if __name__ == '__main__':
    main()
