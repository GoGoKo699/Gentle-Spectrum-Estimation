# Reproduce the checks

From the repository root, run this command with Python 3.11 or later. It uses only the standard library.

```sh
python3 verification/run_all.py
```

The [runner](run_all.py) executes four scripts, compares their results with the saved values rounded to nine decimal places and prints one `PASS` line. Any failed test exits with a nonzero status. The numerical comparisons below use unrounded quantities.

## The same classical report can conceal different disturbance

[verify_return.py](verify_return.py) starts with two copies of a qubit with populations 0.7 and 0.3. Two reference qubits purify them. The detector reports the symmetric or antisymmetric label with a 10% chance of swapping the answer.

One instrument adds the two sector amplitudes before squaring. The other first records the sector sharply, then randomizes its report. The script applies each Kraus operator directly to the sample indices of the joint pure state and traces out the references to check the returned sample.

| Quantity | Coherent coupling | Sharp sector first |
| --- | ---: | ---: |
| Probability of reporting symmetric | 0.732 | 0.732 |
| Probability of reporting antisymmetric | 0.268 | 0.268 |
| Entanglement fidelity | 0.86728 | 0.66820 |

Both unconditional sample states agree with the input entry by entry. The script checks the sample, report probabilities and fidelities with absolute tolerance `2e-14`.

The same script tests what happens when the spectral gap vanishes. For maximally mixed qubits, it enumerates the spin sectors for 2, 10, 100 and 1,000 copies with exact integer multiplicities. It checks their total dimension and the identity `4 E[J(J+1)] = 3N`. The raw spectrum estimate has scaled Pearson risk `4 E[J²]/N`, which approaches three. This example concerns the raw estimate at degeneracy and does not determine the optimal risk there.

[Expected return and spin results](expected/verify_return.json)

## Five independent spectral parameters

[verify_pointer.py](verify_pointer.py) takes a weighted sum of three square roots of Gaussian densities. The coefficients are 4, 5 and 3, with respective per-coordinate variances `1/16`, `3/8` and `3/2`. Their amplitudes overlap, so the squared norm includes the cross terms.

The script evaluates the norm, second moment and fidelity by integrating every pair of Gaussian terms. A second calculation squares the full radial amplitude in position space for the norm and moment, then uses its Fourier transform for the fidelity. The squared smoothing multiplier is `exp(-k²)`. Composite Simpson quadrature on radii from 0 to 16 uses 2,048 and 4,096 subintervals. Both resolutions must agree with the pair formulas to absolute tolerance `1e-10`.

At unit added risk, the detector uses this normalized pointer with probability about 0.47427 and the sharp sector readout otherwise. Its limiting fidelity is 0.082086. The benchmark randomly selects Gaussian instruments, with an optimal nonzero branch of total variance `15/4`. A one-dimensional integration over the difference of two standard normal observations checks the Gaussian slope to absolute tolerance `1e-10`. The benchmark gives 0.074361, a relative improvement of about 10.39% for the three-term construction.

[Expected pointer results](expected/verify_pointer.json)

## Returning the first block immediately

[verify_memory.py](verify_memory.py) checks the [classical memory bound and causal Gaussian pointer](../science/return.md) at extra risk $`b=1/32`$. The classical ceiling is $`C_1(b)\le g(1/33)^2\simeq 0.145761831`$. The script compares the complementary error function formula for $`g(v)^2`$ with its integral against $`-J''(t)`$ at $`v=1/66,1/33,2/33`$. Substituting $`u=(1+2t)^{-1/2}`$ puts the integral on the unit interval. Simpson quadrature uses 2,048 subintervals and absolute tolerance `1e-10`.

The pointer check takes two independent Gaussian shifts of variance $`1/2`$ and a Gaussian pointer of position variance $`1/32`$. Each input law is sampled on the interval from −6 to 6 and normalized. The output grid expands after each shift to avoid wraparound. Measuring position at the cut preserves its probabilities. The script compares the report laws entry by entry, once by adding the shifts first and once by propagating the intermediate position distribution.

| Grid spacing | Risk in either experiment | Coherent fidelity | Fidelity after measuring position at the cut |
| ---: | ---: | ---: | ---: |
| 0.04 | 1.03125 | 0.242535625 | 0.005319230 |
| 0.02 | 1.03125 | 0.242535625 | 0.002659615 |

The coherent calculation sums contributions from all intermediate positions before squaring. A measurement leaves a separate record for each position, so the dephased calculation squares the contributions separately. Its fidelity factors into the squared norm of the first mean amplitude and the sum of squared second-shift probabilities. In the fine-grid Gaussian limit the first factor approaches $`1/3`$ and the second divided by the grid spacing approaches $`1/\sqrt{2\pi}`$. The script checks the scaled product, the coherent value $`1/\sqrt{17}`$ and the common risk to absolute tolerance `1e-10`. This negative control tests a particular measurement at the cut. The classical ceiling applies to every classical strategy.

[Expected memory results](expected/verify_memory.json)

## The collective qubit optimum

[verify_frontier.py](verify_frontier.py) estimates $`C_\infty(1/32)`$ using the [one-dimensional spectral formula](../science/frontier.md). The substitution $`x=\sqrt{s}\tan\theta`$ cancels the operator weights against the square roots of the Jacobians. The script discretizes the angle interval from $`-\pi/2`$ to $`\pi/2`$ at 256 and 512 midpoints. Even symmetry reduces each matrix to half the grid.

Power iteration finds the top eigenpair. A secant search adjusts $`s`$ until the contact budget equals $`1/32`$. Both the eigenvector residual norm and the absolute budget error must fall below `1e-13`. The two grids agree within `1e-9` on the contact parameter **0.041700255** and collective fidelity **0.271751055**. Grid agreement is a numerical check. It gives no rigorous error bound for the continuum value.

[Expected frontier results](expected/verify_frontier.json)

These checks test examples, normalization and constants. The minimax bounds, the Gaussian optimization and the dimension threshold require the analytical arguments linked from the [project overview](../README.md).
