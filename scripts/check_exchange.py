"""Exact finite checks of the exchange, phase, and register formulas."""
from fractions import Fraction
from itertools import product


def multiply(left, right):
    return [[sum(a * b for a, b in zip(row, column))
             for column in zip(*right)] for row in left]


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def check_exchange():
    # Ordered generators F1, F2, F3, Q, P. The commutator divided by i.
    form = [
        [0, 1, 0, 0, 0],
        [-1, 0, -1, 0, 0],
        [0, 1, 0, 0, 0],
        [0, 0, 0, 0, 1],
        [0, 0, 0, -1, 0],
    ]
    identity = [[int(i == j) for j in range(5)] for i in range(5)]
    forward, reverse = identity, identity
    for field, pointer, sign in [(0, 4, -1), (1, 3, 1), (2, 4, -1)]:
        # V=exp(i sign F R). V* Z V = Z + sign([FR,Z]/i).
        matrix, inverse = [], []
        for index, row in enumerate(identity):
            change = [sign * (form[pointer][index] * identity[field][k] +
                              form[field][index] * identity[pointer][k])
                      for k in range(5)]
            matrix.append([a + b for a, b in zip(row, change)])
            inverse.append([a - b for a, b in zip(row, change)])
        assert multiply(matrix, inverse) == identity
        assert multiply(multiply(matrix, form), transpose(matrix)) == form
        forward = multiply(matrix, forward)
        reverse = multiply(reverse, inverse)
    assert multiply(forward, reverse) == identity
    assert forward[3:] == [identity[2], identity[1]]
    assert reverse[3:] == [[-a for a in identity[i]] for i in (0, 1)]
    print("CCR exchange and inverse verified over the integers")


def check_phase():
    # Discrete ordered times with antisymmetric kernel. The local quadratic
    # term tests independence of a contact contribution on this support.
    data = list(product((-1, 0, 1), repeat=3))

    def kernel(i, j):
        return (i - j) * (1 + (i + j) ** 2)

    def twice_phase(vector):
        return (7 * sum(x * x for x in vector) + 13 * vector[1] -
                sum(vector[i] * vector[j] * kernel(i, j)
                    for i in range(3) for j in range(i)))

    cases = 0
    for future, middle, past in product(data, repeat=3):
        if any(future[i] * past[j] for i in range(3) for j in range(i, 3)):
            continue
        cross = sum(future[i] * past[j] * kernel(i, j)
                    for i in range(3) for j in range(3))
        total = [a + b + c for a, b, c in zip(future, middle, past)]
        late = [a + b for a, b in zip(future, middle)]
        early = [b + c for b, c in zip(middle, past)]
        assert (twice_phase(total) - twice_phase(late) + twice_phase(middle)
                - twice_phase(early)) == -cross
        cases += 1
    print(f"Mixed phase sign verified on {cases} ordered triples")


def check_register():
    # A 2-dimensional input, 3-dimensional readout, and a 2-state environment.
    # The two real columns below give an isometry and nonzero coherence.
    isometry = [[Fraction(a, 5), Fraction(b, 5)] for a, b in
                [(3, 0), (0, 0), (0, 4), (4, 0), (0, 0), (0, 3)]]
    gram = multiply(isometry, transpose(isometry))
    unitary = [[0, 0] + row for row in transpose(isometry)]
    unitary += [row + [int(i == j) - gram[i][j] for j in range(6)]
                for i, row in enumerate(isometry)]
    assert multiply(unitary, unitary) == [
        [int(i == j) for j in range(8)] for i in range(8)]
    for a, b in product(range(3), repeat=2):
        matrix = [[int(i // 2 == a and j // 2 == b and i % 2 == j % 2)
                   for j in range(6)] for i in range(6)]
        target = multiply(transpose(isometry), multiply(matrix, isometry))
        readout = [[0] * 8 for _ in range(2)] + [[0, 0] + row for row in matrix]
        actual = multiply(unitary, multiply(readout, unitary))
        assert [row[:2] for row in actual[:2]] == target
        if (a, b) == (0, 1):
            assert target[0][1] == Fraction(12, 25)
    print("Unequal input/output dimensions and 9 matrix units verified exactly")


if __name__ == "__main__":
    check_exchange()
    check_phase()
    check_register()

