# A pointer that leaves no extra record

[Experiment and theorem](model.md) · [Sampling law](statistics.md)

## The two-copy test

Let $`P_+`$ and $`P_-`$ project onto the symmetric and antisymmetric subspaces. The antisymmetric probability for two qubits is the product of their two eigenvalues. For the [opening example](model.md), the sector weights are 0.79 and 0.21. Compare two implementations.

* A sharp readout followed by a noisy bit leaves an exact sector label in the apparatus. The return fidelity is the sum of the squared weights, 0.66820.
* A coherent readout uses one Kraus operator per answer. For the first answer take $`\sqrt{0.9}P_++\sqrt{0.1}P_-`$ and interchange the coefficients for the second. The two pointer vectors have overlap 0.6. The cross term restores $`2(0.79)(0.21)(0.6)=0.19908`$ of the fidelity.

Both report the first answer with probability 0.732. In either case, ignoring the answer restores the input density matrix on the sample because it is already block diagonal. Its purification still has cross terms between the two sectors. [Direct propagation](../verification/verify_return.py) tests these statements without using the block formula below.

## Finite reduction for an unknown basis

In Schur–Weyl coordinates the tensor power space is the direct sum of $`V_\lambda\otimes M_\lambda`$ over partitions of $`N`$ into at most $`m`$ parts. The first factor carries the irreducible unitary action, the second the permutation action. Denote the block projection by $`P_\lambda`$. Permutation symmetry gives

```math
\sigma=\sum_\lambda P_p(\lambda)\,\tau_{\lambda,U},
\qquad
P_p(\lambda)=\mathrm{Tr}(P_\lambda\sigma).
```

The normalized state (with dependence on the spectrum suppressed) in each block factors with a maximally mixed multiplicity space. Haar averaging over the eigenbasis therefore gives $`P_\lambda/\mathrm{Tr}(P_\lambda)`$ by irreducibility. The weights depend on the eigenvalues alone. See [Schur sampling and channel fidelity](../references/RELATED_WORK.md) for the ingredients.

**Reduction.** Given any detector, there is a single classical probability kernel from diagrams to reports whose coherent implementation has at most the same worst risk and at least the same worst fidelity. This holds at each sample size, even with a continuous report.

To prove it, take Kraus densities $`K_j(q)`$ for the instrument, including all hidden outcomes in the index. In finite dimension, use the trace of the positive Choi matrix measure as dominating measure $`\nu`$ and take columns of the positive square root of its matrix density. Zero columns cause no problem. Set

```math
 E(q)=\sum_jK_j(q)^\dagger K_j(q),\qquad
 a_\lambda(q)=\frac{\mathrm{Tr}(P_\lambda E(q))}
                        {\mathrm{Tr}(P_\lambda)}.
```

Each density integrates to one for its diagram. Its mixture with the weights above is exactly the Haar average of the report distribution. This preserves basis-averaged risk for each spectrum.

For a fixed report, regard $`(\mathrm{Tr}(\tau_{\lambda,U}K_j(q)))_j`$ as a vector in the Hilbert space with squared norm given by summing over the Kraus index and averaging over the basis. Cauchy–Schwarz in the state gives

```math
 |\mathrm{Tr}(\tau K)|^2\le\mathrm{Tr}(\tau K^\dagger K).
```

The squared vector norm is thus bounded by $`a_\lambda(q)`$. The Kraus trace formula for entanglement fidelity sums squared traces against the input. Apply the triangle inequality to the weighted sum of these vectors, then integrate. The Haar-averaged fidelity is at most

```math
 \int \left(\sum_\lambda P_p(\lambda)
                 \sqrt{a_\lambda(q)}\right)^2 d\nu(q).
```

One Kraus density $`L(q)=\sum_\lambda\sqrt{a_\lambda(q)}P_\lambda`$ attains the bound for **every** basis. Orthogonality of projections gives completeness, and averaging the return leaves the sample unchanged. At each spectrum the minimum over bases cannot exceed the original average fidelity, and the maximum risk cannot fall below the average risk. This proves the simultaneous worst-case comparison.

## What the apparatus must do

Compute the diagram in a coherent register. Condition a pointer preparation on this register, with amplitudes equal to the square roots above. Undo the diagram computation, including all scratch information, then measure the pointer. For finitely many reports the pointer needs one orthogonal level per possible report. Padding permits a fixed register. The [construction](attainment.md) explains how to use a finite grid.

For probability measures $`P,Q`$ write $`A(P,Q)=\int\sqrt{dP\,dQ}`$ for their affinity, computed with any common dominating measure. The last display is the expected affinity between report laws of **two independent diagrams** drawn at the same spectrum. If the apparatus also retains the sharp label, distinct sectors are orthogonal in its environment. Even perfectly chosen subsequent classical noise then gives fidelity at most $`\sum_\lambda P_p(\lambda)^2`$. This is the operational distinction between a noisy measurement and a noisy transcript.
