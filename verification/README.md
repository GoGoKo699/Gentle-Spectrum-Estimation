# Reproduce the checks

From the repository root, run this command with Python 3.11 or later. It uses only the standard library.

```sh
python3 verification/run_all.py
```

The [runner](run_all.py) executes both calculations, compares their results with the saved values rounded to nine decimal places and prints one `PASS` line. Any failed test exits with a nonzero status. The numerical comparisons below use unrounded quantities.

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

These checks test examples, normalization and constants. The quadrature is a numerical cross-check. The minimax upper bound, the Gaussian optimization and the dimension threshold require the analytical arguments linked from the [project overview](../README.md).
