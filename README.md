# Gentle spectrum estimation

**How accurately can a detector learn the eigenvalues of a quantum state while returning the sample with its entanglement intact?**

Two detectors can give the same answers and return the same density matrix. An untouched reference can still tell them apart. For [two qubits](science/readout.md), coupling a noisy pointer directly to the symmetric and antisymmetric sectors gives entanglement fidelity **0.86728**. Reading the sectors exactly and blurring the answer afterward gives **0.66820**.

## When the first half must go back

One pointer can interact with two batches of qubits in succession. The detector returns the first batch before the second arrives. [Schur Sampling Memory](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/return.md) shows why **every fixed memory dimension loses fidelity**, even with unlimited classical storage. Any number of coherent levels tending to infinity suffices to attain the collective optimum.

For a larger eigenvalue between 0.6 and 0.8 and scaled error at most $`33/32+o(1)`$, the [two-block analysis](science/return.md) compares the limiting joint purification scores.

| What survives between batches | Fidelity |
| --- | ---: |
| Classical records alone | At most 0.145762 |
| [Ten coherent levels](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/pointer.md) and classical records | Above 0.197283 for the given construction |
| A single coherent Gaussian pointer | $`1/\sqrt{17}\approx0.242536`$ |
| The optimal pointer | Approximately 0.271751 numerically |

The two-block result counts memory levels. The transition below counts levels of each input system.

## A change at six levels

With six or more levels, the best fidelity grows **exactly linearly** over an interval of extra error above the statistical minimum. One can use the same gentle detector throughout that interval, changing only the probability of using it instead of a sharp readout. With fewer levels, the optimal curve bends immediately.

| Levels | Initial slope | Optimal behavior near minimum error |
| --- | --- | --- |
| 2–3 | Infinite | The gentle pointer changes with the budget. |
| 4–5 | Finite | The pointer still changes with the budget. |
| 6 or more | Finite | One fixed gentle pointer and a sharp branch suffice. |

The reason is geometric. An $`m`$-level state has $`d=m-1`$ independent eigenvalues. The critical pointer amplitude grows as inverse radius squared near zero noise. Its squared norm first becomes finite in five independent coordinates.

The [theorem](science/model.md) holds for a fixed number of levels, with the smallest eigenvalue and all neighboring gaps bounded below by a positive constant. The common eigenbasis is unknown. A collective instrument estimates the ordered spectrum of $`N`$ identical copies and returns all copies. We score the worst-case probability of passing a test against the original purification after ignoring the report. The allowed worst-case scaled error satisfies

```math
 N\,\mathbb E\sum_i (q_i-p_i)^2/p_i\le d+b+o(1).
```

Here $`p`$ is the true spectrum, $`q`$ the estimate and $`b`$ the extra error budget as $`N\to\infty`$. The [converse](science/converse.md) also identifies the unique limiting excess noise under local averaging. It does not force a unique physical implementation.

## What a detector can do

Keep the Schur diagram coherent, use it to prepare a pointer, undo the diagram computation and read only the pointer. At six levels and $`b=1`$, an [explicit three-width design](science/benchmark.md) gives limiting fidelity **0.082086**. The best independent classical randomization over additive Gaussian pointer instruments gives **0.074361**. This is a **10.39% relative gain**. The three-width example is a witness. The exact optimum is specified by the [spectral formula](science/frontier.md).

## Read the science

| Question | Where to start |
| --- | --- |
| What is optimized and in what limit? | [Model and theorem](science/model.md) |
| Why can an arbitrary instrument be compared with a coherent pointer? | [Finite reduction](science/readout.md) |
| What makes the unknown basis manageable? | [Diagram fluctuations and a collision example](science/statistics.md) |
| How can a bound cover discrete or adaptive reports? | [Averaging and affinity](science/converse.md) |
| Why are there two dimension thresholds? | [Optimal noise law](science/frontier.md) |
| How is the bound attained without knowing the spectrum? | [Detector, finite reports and scope](science/attainment.md) |
| How strong is the Gaussian comparison? | [Worked six-level example](science/benchmark.md) |

[Related work](references/RELATED_WORK.md) distinguishes the contribution from earlier spectrum estimators, gentle measurements and spectral thresholds. [BibTeX](references/references.bib) collects the sources.

## Learn and reproduce

The [Watrous bridge](learning/WATROUS_BRIDGE.md) connects channel fidelity and permutation symmetry to this measurement problem. The [30 milestones](learning/MILESTONES.md) follow the path from the two-copy test to the optimal detector. The [reading guide](llms.txt) maps individual claims to proofs and checks.

Run the [verification suite](verification/README.md) from the repository root with Python 3.11 or later and the standard library.

```sh
python3 verification/run_all.py
```

The checks propagate a purification, enumerate qubit spin sectors, compare analytic pointer integrals with radial quadrature and test the two-block scores. The asymptotic law rests on the proofs. The model counts input copies and permits arbitrary collective operations. The result does not bound gate complexity, cover shrinking spectral gaps or guarantee high fidelity on every outcome.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
