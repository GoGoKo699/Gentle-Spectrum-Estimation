# Estimating a spectrum while returning a quantum sample

A detector receives two qubits with eigenvalues 0.7 and 0.3 per qubit. Its task is to report whether the pair is symmetric, with a 10% chance of reversing the answer. It can couple a noisy pointer directly to the two sectors, or read the sector exactly and then flip a coin. The two procedures agree on every reported probability. Even the returned two-qubit states agree. Their entanglement fidelities are **0.86728** and **0.66820**.

The difference becomes a design question when the spectrum is unknown. How should the detector trade accuracy for the survival of correlations with an untouched reference?

## Experiment

Write $`m=d+1\ge 2`$ for the number of levels. The source supplies $`N`$ copies of the same state

```math
\rho=U\,\mathrm{diag}(p)\,U^\dagger .
```

Both the basis and the ordered spectrum are unknown. The entries sum to one. Fix $`\delta\gt0`$ with $`\delta m(m+1)/2\lt1`$ and require $`p_m\ge\delta`$ and $`p_i-p_{i+1}\ge\delta`$ for each adjacent pair. These conditions give a compact set with interior in the trace-one plane. Hold the dimension and the gap fixed as the number of copies grows.

Any collective quantum instrument may return the original registers and an ordered probability vector $`q`$. It can use auxiliary systems, randomness, feedback and recovery. The reference purifying the entire input stays out of reach. There is no postselection. Classical postprocessing counts as part of the instrument.

Write $`\sigma=\rho^{\otimes N}`$, let $`\Psi`$ be any unit vector purifying it and let $`\mathcal E`$ be the returned channel after the record is ignored. The two worst cases are taken separately over all allowed states.

```math
\begin{aligned}
R_N &=\sup_{p,U}N\,\mathbb E\sum_{i=1}^m
          (q_i-p_i)^2/p_i ,\\
F_N &=\inf_{p,U}\langle\Psi|
  (\mathcal E\otimes\mathrm{id})(|\Psi\rangle\langle\Psi|)
  |\Psi\rangle .
\end{aligned}
```

The fidelity is the probability of passing a test against the original purification. It is a squared overlap. The loss is Pearson quadratic error in units of the sampling variance. Counting in a known eigenbasis has mean scaled loss $`d`$ before sorting, since the individual variances contribute $`1-p_i`$.

## The sharp tradeoff

For fixed $`b\ge0`$, maximize the limiting worst-case fidelity over sequences with $`\limsup R_N\le d+b`$. The result bounds even the upper limit of fidelity, and one sequence achieves a limit. Here and below an optimal sequence satisfies the risk constraint and $`F_N\to F_d(b)`$. No sequence can have limiting upper risk below $`d`$.

Let $`T`$ convolve with the centered Gaussian of covariance $`2I_d`$ on real Euclidean space. Let $`w_s`$ multiply by $`(s+|z|^2)^{-1/2}`$ and write $`k_s`$ for the operator norm of $`w_s T w_s`$ on square-integrable functions.

**Theorem.** The optimal fidelity is

```math
F_d(b)=\inf_{s\gt0}(b+s)k_s .
```

| Independent parameters | Behavior at the statistical limit |
| --- | --- |
| $`d=1,2`$ | Infinite initial slope. The curve bends immediately. |
| $`d=3,4`$ | Finite initial slope. The curve still bends immediately. |
| $`d\ge5`$ | An exactly linear interval starts at zero. The rest is strictly concave. |

At six or more levels, let $`u_0`$ be the positive unit top eigenfunction of $`w_0 T w_0`$. Then

```math
 b_c=\|w_0 u_0\|_2^{-2},\qquad
 F_d(b)=k_0 b\quad (0\le b\le b_c).
```

Use the same gentle detector with probability $`b/b_c`$ throughout this interval and a sharp detector otherwise. Every run yields an estimate. The straight line has a stronger meaning. Under the [local averaging convention](converse.md), every optimal sequence has the same limiting excess noise, including mass $`1-b/b_c`$ at zero. This describes the reports at sampling resolution. Many physical implementations can produce them.

## Proof route

1. [Coherent readout](readout.md) reduces the exact finite problem to overlaps of classical conditional laws.
2. [Sampling fluctuations](statistics.md) identifies the normal coordinates and the role of gaps.
3. [Arbitrary instruments](converse.md) extracts one noise law by local averaging, including singular reports.
4. [The optimal noise law](frontier.md) proves the formula, uniqueness and the two dimension thresholds.
5. [Attainment and limits](attainment.md) constructs universal detectors and shows why pointwise uniqueness fails.
6. [A six-level experiment](benchmark.md) separates a coherent pointer from classical randomization over Gaussian pointers.

[Project overview](../README.md) · [Literature and attribution](../references/RELATED_WORK.md)

## Sequential return

For qubits with a larger eigenvalue between 0.6 and 0.8, [returning the first half immediately](return.md) gives the same frontier with growing coherent memory. A fixed number of levels leaves a strict gap at every fixed positive excess budget.
