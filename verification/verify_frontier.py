"""Estimate the one-dimensional collective frontier at added risk 1/32."""

from math import exp, fsum, pi, sqrt, tan
from operator import mul

BUDGET = 1 / 32


def contact(s, nodes):
    # The change x = sqrt(s) tan(theta) cancels the two operator weights
    # against the square roots of the Jacobians. Fold the even eigenvector
    # onto the positive half-grid and add the reflected kernel.
    step = pi / nodes
    grid = [sqrt(s) * tan((i + 0.5) * step) for i in range(nodes // 2)]
    scale = step / sqrt(4 * pi * s)
    matrix = [[scale * (exp(-(x-y)**2 / 4) + exp(-(x+y)**2 / 4))
               for y in grid] for x in grid]
    u = [1 / sqrt(len(grid))] * len(grid)
    for _ in range(50):
        image = [fsum(map(mul, row, u)) for row in matrix]
        k = fsum(map(mul, u, image))
        residual = sqrt(fsum((a - k*b)**2 for a, b in zip(image, u, strict=True)))
        if residual < 1e-13:
            norm = fsum(a*a / (s + x*x) for a, x in zip(u, grid, strict=True))
            return 1 / norm - s, (s + BUDGET) * k
        length = sqrt(fsum(map(mul, image, image)))
        u = [a / length for a in image]
    raise AssertionError(("power iteration", nodes, s, residual))


def solve(nodes):
    """Solve b_s = BUDGET by the secant method."""
    previous, s = 0.02, 0.06
    last = contact(previous, nodes)[0] - BUDGET
    for _ in range(12):
        moment, score = contact(s, nodes)
        error = moment - BUDGET
        if abs(error) < 1e-13:
            return s, score
        previous, s = s, s - error * (s - previous) / (error - last)
        last = error
    raise AssertionError(("contact budget", nodes, s, error))


def run():
    coarse = solve(256)
    fine = solve(512)
    for a, b in zip(coarse, fine, strict=True):
        if abs(a - b) > 1e-9:
            raise AssertionError((coarse, fine))
    s, score = fine
    if not 1 / sqrt(17) < score < 1:
        raise AssertionError(score)
    return {"contact_parameter_estimate": round(s, 9),
            "collective_fidelity_estimate": round(score, 9)}
