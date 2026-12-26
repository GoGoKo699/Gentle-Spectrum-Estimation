"""Check the classical ceiling and the two translations of a Gaussian pointer."""

from math import erfc, exp, expm1, fsum, isclose, pi, sqrt


def check(actual, expected):
    if not isclose(actual, expected, rel_tol=0, abs_tol=1e-10):
        raise AssertionError((actual, expected))


def classical_bound():
    """Compare the erfc formula for g² with its concavity integral."""
    def integral(v):
        # Substitute u = (1 + 2t)^(-1/2) in the integral involving -J''(t).
        def density(u):
            a = u*u
            return -8*a * (3 + a) / (1 + a)**2 * expm1(-v * (1/a - 1) / 2)

        steps = 2048
        # Both endpoint values vanish in this Simpson sum.
        return fsum((4 if i % 2 else 2) * density(i / steps)
                    for i in range(1, steps)) / (3 * steps)

    v = 1 / 33
    for x in (v / 2, v, 2*v):
        check(integral(x), 2*pi*x * exp(x) * erfc(sqrt(x / 2))**2)
    bound = integral(v)
    if not bound < 2*pi / 33 < pi / 16 < 1 / sqrt(17):
        raise AssertionError(bound)
    return bound


def gaussian(variance, step):
    radius = round(6 / step)
    weights = [exp(-(i * step)**2 / (2 * variance))
               for i in range(-radius, radius + 1)]
    norm = fsum(weights)
    return [w / norm for w in weights]


def translate(values, shifts):
    """Average all translations on the full output grid without wraparound."""
    output = [0.0] * (len(values) + len(shifts) - 1)
    for j, p in enumerate(shifts):
        for r, a in enumerate(values):
            output[j + r] += p * a
    return output


def pointer(step):
    shifts = gaussian(1 / 2, step)
    noise = gaussian(1 / 32, step)
    # Coherent shifts compose by addition. A position measurement at the
    # cut instead produces an intermediate classical position distribution.
    reports = translate(noise, translate(shifts, shifts))
    measured = translate(translate(noise, shifts), shifts)
    for p, q in zip(reports, measured, strict=True):
        check(p, q)
    check(fsum(reports), 1)
    center = len(reports) // 2
    risk = fsum(p * ((y - center) * step)**2 for y, p in enumerate(reports))

    # Average the amplitudes over both labels before squaring.
    first = translate([sqrt(p) for p in noise], shifts)
    final = translate(first, shifts)
    coherent = fsum(a*a for a in final)
    # Retaining the intermediate position r in the environment makes
    # contributions to y from distinct r orthogonal.
    dephased = fsum(translate([a*a for a in first], [p*p for p in shifts]))
    check(risk, 33 / 32)
    check(coherent, 1 / sqrt(17))
    check(dephased / step, 1 / (3 * sqrt(2*pi)))
    return risk, coherent, dephased


def run():
    bound = classical_bound()
    coarse = pointer(0.04)
    risk, coherent, dephased = pointer(0.02)
    check(coarse[2], 2 * dephased)
    if not dephased < bound < coherent:
        raise AssertionError((dephased, bound, coherent))
    return {"classical_fidelity_ceiling": round(bound, 9),
            "gaussian_risk": round(risk, 9),
            "gaussian_fidelity": round(coherent, 9),
            "dephased_fidelity_step_0.04": round(coarse[2], 9),
            "dephased_fidelity_step_0.02": round(dephased, 9)}
