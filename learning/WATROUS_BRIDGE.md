# From channel fidelity to a gentle spectrum detector

[Milestones](MILESTONES.md) · [Scientific account](../science/model.md) · [Worked comparison](../science/benchmark.md)

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. Two short passages in the [author’s manuscript](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) give the starting tools. The book supplies channel fidelity and collective symmetry. The passages below explain where statistics and operator analysis enter beyond those tools.

## The return test

**For M01–M04, M10–M14.** Start with Definition 3.30 and Propositions 3.31–3.32, especially equation (3.199), printed page 160. Use the normalized input $`\sigma`$ in place of the book’s positive operator and take the map to be the full returned channel. This project squares Watrous’s mapping fidelity.

To see the convention, diagonalize the sample state. Pair each eigenvector with an orthonormal reference label and use the square root of its eigenvalue as the amplitude. Applying one Kraus operator to the sample and contracting against the initial vector gives its trace against the sample state. Different Kraus labels are summed as probabilities. The resulting test has success probability

```math
 F_{\mathrm e}=\sum_j|\mathrm{Tr}(\sigma K_j)|^2 .
```

An identity channel passes with certainty. A sharp measurement of a fair classical bit entangled with its reference passes half the time even though it returns the same local density matrix. The two possible reference labels distinguish the two amplitudes that used to add coherently. The [two-copy calculation](../science/readout.md) replaces fair weights by 0.79 and 0.21.

Imagine allowing the two sectors to write unit pointer vectors with inner product $`u`$, with real nonnegative entries. If their probabilities are $`p`$ and $`1-p`$, expansion gives

```math
 F_{\mathrm e}=p^2+(1-p)^2+2p(1-p)u .
```

A pointer that differs less between sectors restores more of the cross term. For prescribed probabilities of each report, phases aligned at each report maximize that overlap. The [finite reduction](../science/readout.md) establishes the corresponding statement even for arbitrary instruments with several hidden outcomes and an unknown basis.

## Symmetry and the unknown basis

**For M05–M09, M15–M18.** Read Chapter 7, Sections 7.1 and 7.2. Theorem 7.15 describes the relation between the collective unitary action and permutations. The second section explains the invariant measure used for basis averaging. The explicit block and diagram formulas are identified in [related work](../references/RELATED_WORK.md).

For two particles, a swap commutes with applying the same unitary to each particle. Its symmetric and antisymmetric subspaces therefore have physical meaning before the basis is known. With more particles, irreducible sectors replace these two possibilities. The diagram specifies the sector. Its row fractions estimate the eigenvalues.

There are two symmetries to keep separate. Identically prepared copies are permutation invariant, so within a diagram the multiplicity factor is maximally mixed. Averaging over the unknown common unitary then makes the other factor maximally mixed as well. Averaging the basis independently on every copy would erase the spectral information one is trying to learn.

What if one actually measured the diagram, wrote a noisy answer and threw away the diagram? A trace over that label still has the effect of an exact measurement. Instead a reversible change of coordinates can expose the diagram as a control register. Prepare the overlapping pointers, reverse the change of coordinates and read the pointer. This distinction is the basis of the [implementation](../science/attainment.md).

## From row lengths to an error budget

**For M07–M09 and M15–M19.** With two levels only the first population is free. The two errors are equal and opposite. Their weighted sum of squares is the first squared error divided by $`p(1-p)`$. Multiplying by the sample size makes the ordinary count estimator cost one. Extra independent noise of variance $`b`$ in these standardized units raises the cost to $`1+b`$.

For more levels, the last error is minus the sum of the others. Its square supplies the cross terms in the inverse covariance. The [signed identity](../science/statistics.md) explains why the same normalization works for an unknown basis with gaps. It also explains why a qubit with equal eigenvalues deserves a separate check.

A scaled count is discrete. A continuous Gaussian gives zero probability to every lattice point, however fine the spacing. Adding a small independent offset turns each point into a cell and still permits the cell label to be recovered. This is why a proof about arbitrary response kernels uses jitter before invoking a normal approximation.

## Why the noise can include a sharp answer

**For M18–M26.** In sampling units, enlarge a local interval while keeping it small in physical units. Translating the interval by one typical fluctuation affects only a vanishing fraction of its length. The [converse](../science/converse.md) uses this fact in each coordinate to make the averaged excess noise independent of the sampling fluctuation.

The coherence score compares two records at the same underlying spectrum. Their sampling errors are independent. The difference has twice the covariance. A sharp component of the excess noise sits at one point. After two independent continuous translations, the points almost surely disagree. This component uses probability and can improve accuracy but carries no limiting overlap.

The [optimization](../science/frontier.md) balances the smooth amplitude’s overlap against its second moment. It leads to an operator with a weight on each side of a Gaussian convolution. Near the critical point one weight behaves like the reciprocal of radius. The full amplitude behaves like the reciprocal of radius squared. The volume of a thin shell is proportional to its radius to the power $`d-1`$ times thickness. Consequently the two local norm tests involve different powers,

```math
 \int_0^1 r^{d-3}\,dr,\qquad
 \int_0^1 r^{d-5}\,dr .
```

The first governs the initial slope. The second governs whether a particular gentle pointer can be normalized at the endpoint. In four independent coordinates the second integral still diverges logarithmically. In five it is finite. The extra level beyond these five coordinates comes from the trace constraint.

## Bringing the pieces together

**For M27–M30.** At six levels the critical pointer has a fixed positive error cost. To spend only half that cost, choose the pointer on half the runs and give a sharp report on the others. This is a physical implementation of the straight segment. The limiting law alone does not identify the circuit.

Next compare this randomization with the [three-width example](../science/benchmark.md). There, three Gaussian amplitudes are added inside one gentle branch. Their cross terms contribute to both normalization and survival. A classical choice of a width loses these terms. The [independent integrations](../verification/README.md) check the numerical difference. The analytical bound comes from the operator argument, which covers instruments beyond these examples.
