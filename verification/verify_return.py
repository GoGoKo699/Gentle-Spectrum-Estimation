"""Directly propagate two sample qubits and two untouched reference qubits."""

from math import comb, fsum, isclose, sqrt

P = 0.7
TOL = 2e-14


def check(actual, expected):
    if not isclose(actual, expected, rel_tol=0, abs_tol=TOL):
        raise AssertionError((actual, expected))


def overlap(left, right):
    return fsum(x * y for x, y in zip(left, right, strict=True))


def run_instrument(split_sectors):
    # A pure state is a real matrix with sample rows and reference columns.
    weights = (P**2, P * (1 - P), P * (1 - P), (1 - P)**2)
    psi = [[sqrt(w) if i == j else 0.0 for j in range(4)]
           for i, w in enumerate(weights)]
    swap = (0, 2, 1, 3)
    outcomes = []
    fidelity = 0.0
    sample = [[0.0] * 4 for _ in range(4)]
    for symmetric, antisymmetric in ((0.9, 0.1), (0.1, 0.9)):
        a, b = sqrt(symmetric), sqrt(antisymmetric)
        branches = [(a, 0.0), (0.0, b)] if split_sectors else [(a, b)]
        probability = 0.0
        for u, v in branches:
            # (u P_sym + v P_anti) acting only on the sample.
            out = [[((u + v) * psi[i][j] + (u - v) * psi[swap[i]][j]) / 2
                    for j in range(4)] for i in range(4)]
            probability += fsum(overlap(row, row) for row in out)
            fidelity += fsum(overlap(psi[i], out[i]) for i in range(4))**2
            for i in range(4):
                for j in range(4):
                    sample[i][j] += overlap(out[i], out[j])
        outcomes.append(probability)

    for i, w in enumerate(weights):
        for j in range(4):
            check(sample[i][j], w if i == j else 0.0)
    check(sum(outcomes), 1.0)
    return outcomes, fidelity


def degenerate_risk(n):
    """Maximally mixed qubits. Work with twice the spin to keep integer sums."""
    total = moment = square = 0
    for r in range(n // 2 + 1):
        k = n - 2 * r
        multiplicity = comb(n, r) - (comb(n, r - 1) if r else 0)
        weight = (k + 1) * multiplicity
        total += weight
        moment += weight * k * (k + 2)
        square += weight * k * k
    if total != 2**n or moment != 3 * n * total:
        raise AssertionError((n, total, moment))
    return square / (n * total)


def run():
    record, coherent = run_instrument(False)
    other, projected = run_instrument(True)
    for x, y in zip(record, other, strict=True):
        check(x, y)
    check(record[0], 0.732)
    check(coherent, 0.86728)
    check(projected, 0.6682)
    risks = {str(n): round(degenerate_risk(n), 9) for n in (2, 10, 100, 1000)}
    return {"record": [round(x, 9) for x in record],
            "coherent_fidelity": round(coherent, 9),
            "project_first_fidelity": round(projected, 9),
            "raw_scaled_risk_at_degeneracy": risks}
