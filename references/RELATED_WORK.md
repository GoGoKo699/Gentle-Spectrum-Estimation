# What a noisy spectrum estimate preserves

[Main result](../README.md) · [Model and conventions](../science/model.md) · [BibTeX](references.bib)

Two detectors can give exactly the same estimate and leave exactly the same state on the sample. A reference entangled with that sample can still distinguish them. This distinction limits what one can infer from the usual optimality of a measurement for a statistical task.

## Reading the spectrum and returning the sample

**The label.** [Keyl and Werner](https://arxiv.org/pdf/quant-ph/0102027) [KeylWerner2001] estimate the ordered spectrum by the relative row lengths of a Young diagram. [O’Donnell and Wright](https://arxiv.org/pdf/1501.05028) [ODonnellWright2015] give the block structure in Fact 2.21, the reduction to weak Schur sampling for invariant tests in Lemma 2.22, and the label probabilities in Proposition 2.23. Their Theorem 2.13 gives the determinant formula for the Schur polynomial.

**The return score.** [Schumacher](https://arxiv.org/pdf/quant-ph/9604023) [Schumacher1996] evaluates a channel on a purification while leaving the reference untouched. In [Watrous](https://cs.uwaterloo.ca/~watrous/TQI/) [Watrous2018], Definition 3.30 and Proposition 3.31 give the channel fidelity and its formula in Kraus operators. We **square** the quantity in his Eq. (3.199). Proposition 3.32 explains why the choice of purification does not matter. Chapter 7 supplies the symmetry background.

**Why both facts are needed.** A detector can read the exact diagram and then corrupt its classical record. The first step already erases coherence between different diagrams in the purification. Instead, the detector can use the diagram coherently to prepare a pointer whose amplitudes are square roots of the desired conditional probabilities. Only that pointer is read. The finite-sample argument bounds the fidelity of any instrument by averaging over the unknown basis and retaining the overlap of pointer amplitudes. The bound is attained for each spectrum with the same basis-independent instrument. This is a worst-case reduction. It need not improve a given detector at every individual basis.

## How finely can a measurement resolve fluctuations?

The closest physical precedent is [Poulin](https://arxiv.org/pdf/quant-ph/0403212) [Poulin2005], Sections III.B–D. Equations (19) and (24) already express the effect of smearing a type measurement through overlaps of square roots of conditional probabilities. Equation (26) and the discussion following it identify the inverse square root of the sample size as a relevant resolution for frequencies. Section III.D uses purification for mixed inputs. The present optimization asks which overlap is largest at a specified mean squared error, allowing general collective instruments and an unknown eigenbasis.

Three useful comparisons distinguish the accuracy and disturbance criteria.

- [Bennett, Harrow and Lloyd](https://arxiv.org/pdf/quant-ph/0403078) [BHL2006], Proposition 1, use random bin boundaries for gentle tomography. Their vanishing-disturbance guarantee allows bins wider than the central fluctuations. At the fluctuation scale the limiting disturbance can remain finite.
- [Kwon, Park, Tan and Jeong](https://arxiv.org/pdf/1608.01122) [KwonEtAl2017], page 6, evaluate a Gaussian measurement on a product of spin superpositions by approximating the binomial distribution with a normal distribution. This yields the scalar Gaussian benchmark after the noise variance is expressed in units of the count variance. Our comparison allows a classical lottery over Gaussian widths and covariance matrices. Combining amplitudes before the readout retains cross terms that a lottery discards.
- [Aaronson and Rothblum](https://arxiv.org/pdf/1904.08747) [AaronsonRothblum2019], Definition 1 and Corollary 6, bound conditional trace distance for a Laplace-noised count on product states. [Butucea, Johannes and Stein](https://arxiv.org/abs/2602.04550) [ButuceaEtAl2026] study state certification under local gentleness constraints. Here the score concerns the full purification after averaging over reports. It offers no branchwise guarantee.

## From Schur statistics to a Gaussian detector

[Kahn and Guță](https://arxiv.org/pdf/0804.3876) [KahnGuta2009], Theorem 4.3 and Section 7.5, identify the classical Gaussian component associated with the eigenvalues in local quantum statistics. [Ouimet](https://arxiv.org/pdf/2001.08512) [Ouimet2021], Lemma 3.1, bounds the total variation error in approximating multinomial counts with a multivariate normal after adding uniform noise within each lattice cell.

The order of the argument matters. First reduce the quantum return score to the classical overlap expression. Then use the normal approximation on that expression. Statistical equivalence alone gives no guarantee that a physical conversion between experiments preserves an external purification. Total variation alone also leaves the unbounded squared loss uncontrolled. The converse localizes the loss, and the construction controls its tails.

[Pelecanos, Spilecki, Tang and Wright](https://arxiv.org/abs/2607.27117) [PelecanosEtAl2026] improve the copy complexity of constant total variation error for spectra in growing dimension. Here the number of levels is fixed, adjacent gaps and the smallest eigenvalue have fixed positive lower bounds, and the loss is a weighted quadratic error. The present result makes no claim about optimal sample complexity as the dimension grows.

## Why the transition occurs at six levels

[Werner](https://arxiv.org/pdf/1601.03843) [Werner2016], Eqs. (26)–(27), describes how a weighted ground-state problem gives supporting lines for uncertainty tradeoffs. [Gesztesy and Nichols](https://arxiv.org/pdf/2106.07143) [GesztesyNichols2020], Theorem 3.3, review the distinction between a zero-energy resonance and an eigenstate in short-range Schrödinger problems. The dimension-five threshold has a spectral precedent.

Here the critical pointer amplitude grows as the inverse square of the radius near zero noise. In four independent coordinates its squared norm diverges logarithmically. In five it is integrable. A normalized six-level spectrum has exactly five independent coordinates. The operational result is that the optimal fidelity has an initial straight segment precisely from six levels onward. A detector attains that segment by choosing between a sharp diagram readout and a single critical noisy readout. This conclusion requires both the converse for general instruments and a measurement that meets the accuracy constraint.

## Other measurement tasks

- [Mišta](https://arxiv.org/pdf/quant-ph/0510191) [Mista2006] gives a non-Gaussian improvement for coherent-state teleportation with transmission and estimation fidelities. The advantage of non-Gaussian apparatus design already occurs in that setting. The spectrum problem fixes a statistical risk and optimizes the fidelity of the returned purification.
- [Seveso and Paris](https://arxiv.org/abs/1803.00972) [SevesoParis2018] study qubit thermometry using Fisher information. For positive square-root measurements commuting with the state, their average squared conditional fidelity in Eqs. (9)–(10) agrees with the entanglement fidelity here. Their precision criterion and measurement family differ.
- [Hashagen and Wolf](https://arxiv.org/pdf/1802.09893) [HashagenWolf2019] optimize approximation to a specified measurement under a disturbance constraint. A spectrum estimate has a target parameter but no prescribed ideal output distribution to imitate.

For further model comparisons, [Schur sampling memory](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/361c1c1ffe32421538b000da76c01364b7491850/science/model.md) charges the quantum storage between batches and approximates diagram statistics for arbitrary inputs. [Quantum tomography disturbance](https://github.com/GoGoKo699/Quantum-Tomography-Disturbance/blob/b6c55f3825d89e6b838c9dfd148f2e82d1ec666f/science/model.md) supplies the spectrum and sums single-copy disturbance while learning a direction. [Bath-preserving thermometry](https://github.com/GoGoKo699/Bath-Preserving-Thermometry/blob/a845fe2dd04abd00a2035f980a10de267c829f52/science/model.md) restricts the physical contacts and tests return of the bath itself. Exact return of the sample alone would allow sharp readout in the present model.

The comparison covers the cited results as of 26 December 2026. Section and equation numbers refer to the linked texts. It distinguishes the assumptions and conclusions of those sources without claiming an exhaustive priority search.

## Sequential return and coherent storage

[Bisio et al.](https://arxiv.org/pdf/1112.3853), Proposition 3, describe quantum memory with classical assistance by decompositions with a rank bound. The [sampling converse](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/361c1c1ffe32421538b000da76c01364b7491850/science/converse.md) refines each early outcome before bounding the dimension. Its list test concerns classical labels. Our [two-block instrument](../science/return.md) needs the overlap within each outcome. The [finite-memory argument](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/return.md) controls that overlap through products of functions of the two counts. Statistical access to the counts does not by itself preserve a purification.
