"""Compare Gaussian-pair integrals with independent radial quadrature."""

from math import exp, fsum, isclose, pi, sqrt

TERMS = ((4, 1 / 16), (5, 3 / 8), (3, 3 / 2))
D = 5
SPHERE_AREA = 8 * pi**2 / 3
TOL = 1e-10


def check(actual, expected):
    if not isclose(actual, expected, rel_tol=0, abs_tol=TOL):
        raise AssertionError((actual, expected))


def pair_integrals():
    norm = moment = fidelity = 0.0
    for a, v in TERMS:
        for b, w in TERMS:
            product = a * b * (2 * sqrt(v * w) / (v + w))**(D / 2)
            norm += product
            moment += product * 2 * D * v * w / (v + w)
            fidelity += a * b * (2 * sqrt(v * w) / (1 + v + w))**(D / 2)
    return norm, moment, fidelity


def integrate(f, steps):
    """Composite Simpson rule on [0, 16]."""
    h = 16 / steps
    return h / 3 * (f(0) + f(16) + fsum(
        (4 if i % 2 else 2) * f(i * h) for i in range(1, steps)))


def quadrature(steps):
    def radial_mass(r):
        amp = fsum(a * (2 * pi * v)**(-D / 4) * exp(-r*r / (4*v))
                   for a, v in TERMS)
        return SPHERE_AREA * r**4 * amp**2

    def smoothed_mass(k):
        # Unitary Fourier transform of the amplitude, before convolution.
        amp = fsum(a * (2 * v / pi)**(D / 4) * exp(-v*k*k)
                   for a, v in TERMS)
        return SPHERE_AREA * k**4 * exp(-k*k) * amp**2

    return (integrate(radial_mass, steps),
            integrate(lambda r: r*r * radial_mass(r), steps),
            integrate(smoothed_mass, steps))


def gaussian_benchmark():
    # The optimal nonzero branch has total variance 15/4.
    t = D * (D - 2) / 4
    v = t / D
    slope = (2 * v / (1 + 2 * v))**(D / 2) / t
    # Two independent standard observations differ by a N(0, 2) variable.
    overlap = integrate(lambda x: exp(-x*x / (8*v)) * exp(-x*x / 4) / sqrt(pi),
                        4096)
    check(overlap**D / t, slope)
    return slope


def run():
    exact = pair_integrals()
    for steps in (2048, 4096):
        for obtained, target in zip(quadrature(steps), exact, strict=True):
            check(obtained, target)
    norm, moment, fidelity = exact
    use = norm / moment
    achieved = use * fidelity / norm
    benchmark = gaussian_benchmark()
    if not (0 < use <= 1 and achieved > 1.10 * benchmark):
        raise AssertionError((use, achieved, benchmark))
    return {key: round(value, 9) for key, value in {
        "squared_norm": norm,
        "pointer_added_risk": moment / norm,
        "pointer_fidelity": fidelity / norm,
        "pointer_probability": use,
        "fidelity_at_unit_added_risk": achieved,
        "gaussian_time_sharing_at_unit_added_risk": benchmark,
        "relative_gain": achieved / benchmark - 1,
    }.items()}
