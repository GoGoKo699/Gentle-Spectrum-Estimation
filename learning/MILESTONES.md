# Thirty milestones for gentle spectrum estimation

The first twelve milestones build a shared language for the quantum return test and the statistical experiment. The remaining eighteen follow the two reductions, the dimension thresholds and their consequences for a detector. This allocation leaves room to understand why an apparently classical report has a quantum cost.

Each heading states a question. The paragraph below it is the understanding target. The connection names earlier milestones and explains the role of the step. The links lead to the proof and the relevant foundation in the [Watrous bridge](WATROUS_BRIDGE.md). The statistical and spectral arguments themselves are developed in the project.

[Overview](../README.md) · [Scientific theorem](../science/model.md)

## Phase I · Background and preliminaries

### M01 · What survives a local return test?

Explain how a sample can remain identical after a measurement while the off-diagonal terms of a joint purification disappear.

**Connection** — Start with one mixed qubit and one reference. Trace out the reference to see which entries become invisible.

[Project argument](../science/readout.md) · [Watrous 3.30](WATROUS_BRIDGE.md#the-return-test)

### M02 · Why do we test one purification?

Relate a projection onto the initial pure state to the squared overlap convention. Moving between purifications by a reference isometry leaves the probability invariant.

**Connection** — M01. Turn a qualitative difference into a channel score.

[Project argument](../science/model.md) · [Watrous 3.30–3.32](WATROUS_BRIDGE.md#the-return-test)

### M03 · What does the detector leave behind?

Distinguish the visible report, a hidden record and the channel obtained by forgetting both. Identify which amplitudes must be summed before squaring.

**Connection** — M02. The Kraus trace expression decides when a hidden label costs coherence.

[Project argument](../science/readout.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M04 · How can two implementations disagree?

Compute both fidelities for the symmetric and antisymmetric sectors of two copies. Recover the cross term from the overlap of two pointer vectors.

**Connection** — M03. One pair of qubits makes the effect of the hidden record measurable.

[Project argument](../science/readout.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M05 · Why does a label survive an unknown basis?

Separate permutations of systems from a common basis transformation. Trace the two actions to separate factors of each diagram block.

**Connection** — M04. Generalize the two-copy projectors without assuming the basis is known.

[Project argument](../science/readout.md) · [Watrous 7.1](WATROUS_BRIDGE.md#symmetry-and-the-unknown-basis)

### M06 · What does averaging the basis buy?

Show why the normalized state in one block averages to the normalized projection. Identify the maximally mixed multiplicity factor before using irreducibility.

**Connection** — M05. This average converts a quantum family into the block probabilities needed in a minimax comparison.

[Project argument](../science/readout.md) · [Watrous 7.2](WATROUS_BRIDGE.md#symmetry-and-the-unknown-basis)

### M07 · How many independent errors are there?

Recover the last coordinate from the trace and verify the inverse covariance on the remaining coordinates. Explain the cost of a small error on a rare outcome.

**Connection** — M05. Fix the geometry before comparing detectors.

[Project argument](../science/statistics.md) · [Watrous 7.1](WATROUS_BRIDGE.md#symmetry-and-the-unknown-basis)

### M08 · What sets the precision floor?

Sum the scaled variances of direct counts. Explain why the reference experiment has one unit of error per independent coordinate.

**Connection** — M07. A known-basis sampling benchmark sets the units of the problem.

[Project argument](../science/model.md) · [Watrous 7.1](WATROUS_BRIDGE.md#symmetry-and-the-unknown-basis)

### M09 · Why introduce continuous jitter?

Use a uniform offset to turn a count histogram into a density while keeping the original count recoverable. Contrast total variation on a lattice with weak convergence.

**Connection** — M08. An invertible cell description permits comparison of even irregular detector kernels.

[Project argument](../science/statistics.md) · [Watrous 7.1](WATROUS_BRIDGE.md#symmetry-and-the-unknown-basis)

### M10 · What do two report laws have in common?

Interpret affinity as an inner product of square roots. Explain its concavity under common mixing and its invariance under common translation.

**Connection** — M03–M04. This is the classical quantity that survives the quantum reduction.

[Project argument](../science/converse.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M11 · Why does a variance of two appear?

Compare two independent observations of one signal. Their difference eliminates the unknown center and doubles each coordinate variance.

**Connection** — M09–M10. The overlap score becomes a Gaussian convolution rather than a pointwise likelihood.

[Project argument](../science/frontier.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M12 · Which operations can a proof replace?

Explain the distinction between changing a statistical experiment for analysis and physically measuring a hidden label. State the role of the unknown basis, risk and reference together.

**Connection** — M06–M11. This distinguishes statistics that suffice for estimation from an instrument that also preserves a purification.

[Project argument](../science/model.md) · [Watrous 3.31 and 7.2](WATROUS_BRIDGE.md#the-return-test)

## Phase II · Narrative and innovation

### M13 · How do all instruments enter the bound?

Use state Cauchy–Schwarz inside each block and the vector triangle inequality across blocks. Recover the averaged report kernel without assuming a diagonal detector.

**Connection** — M12. The resulting upper bound includes hidden Kraus outcomes and coherent recovery.

[Project argument](../science/readout.md) · [Watrous 3.31 and 7.2](WATROUS_BRIDGE.md#the-return-test)

### M14 · Can one detector saturate the finite bound?

Build one positive square-root operator per report and check completeness. Recover the same report law averaged over bases and explain the worst-case comparison.

**Connection** — M13. This is the mechanism that makes affinity operational.

[Project argument](../science/readout.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M15 · Why are the diagram statistics close to counts?

Group permutations of shifted multinomial counts into a determinant. Track the alternating sign and justify concentration of the weight at one.

**Connection** — M05, M09, M14. The signed identity links the unknown-basis detector to ordinary counts.

[Project argument](../science/statistics.md) · [Watrous 7.1](WATROUS_BRIDGE.md#symmetry-and-the-unknown-basis)

### M16 · What is the cost of allowing collisions?

Use total spin to derive the risk three of the raw qubit diagram at the maximally mixed state. Locate the failed gap estimate.

**Connection** — M15. A boundary example delimits the normal approximation.

[Project argument](../science/statistics.md) · [Watrous 7.1](WATROUS_BRIDGE.md#symmetry-and-the-unknown-basis)

### M17 · What can depend on the local parameter?

Write the scaled observation and residual in a frozen coordinate system. Explain why the kernel depends on the observed cell but stays fixed as the true spectrum moves.

**Connection** — M07, M12, M15. This step permits arbitrary adaptive designs.

[Project argument](../science/converse.md) · [Watrous 7.2](WATROUS_BRIDGE.md#symmetry-and-the-unknown-basis)

### M18 · Why average over an expanding cube?

Bound the change of a uniform average by the translated boundary volume. Show how the local cube can grow in sampling units while shrinking in physical units.

**Connection** — M17. Translation invariance emerges for the averaged law without a covariance premise.

[Project argument](../science/converse.md) · [Watrous 7.2](WATROUS_BRIDGE.md#symmetry-and-the-unknown-basis)

### M19 · Where does the extra error go?

Use tightness and bounded truncations to get the joint independent limit. Show that the noise second moment can use only the excess over the sampling floor.

**Connection** — M08, M18. This protects the bound from rare outliers.

[Project argument](../science/converse.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M20 · Can atoms help preserve coherence?

Use the variational formula for affinity and Fubini under a random shift. Explain why singular mass carries probability but no overlap score.

**Connection** — M10–M11, M19. This opens the optimization to sharp branches and lattice reports.

[Project argument](../science/converse.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M21 · Where do the supporting lines come from?

Insert the inverse square-root weight into the convolution quadratic form. Identify equality as a top-eigenvector condition and account for unused probability.

**Connection** — M20. An operator norm bounds every candidate detector at once.

[Project argument](../science/frontier.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M22 · Why is the optimal density radial?

Reconstruct compactness by truncation and simplicity from strict positivity. Use rotations and the positive sign choice to fix the eigenvector.

**Connection** — M21. Symmetry is a consequence of the optimum in the noise problem.

[Project argument](../science/frontier.md) · [Watrous 7.2](WATROUS_BRIDGE.md#symmetry-and-the-unknown-basis)

### M23 · Do the contact points cover large budgets?

Compare slopes at two parameters. Exclude a shared maximizer and use broad trial amplitudes to show that contact scores approach one only at unbounded cost.

**Connection** — M21–M22. This turns the bound into a parametrization of all high budgets.

[Project argument](../science/frontier.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M24 · When is the initial slope finite?

Test the limiting weight on a ball and separate the mixed and exterior pieces of the kernel. Find the first dimension in which the weight is locally square integrable.

**Connection** — M22. A finite operator norm is only the first threshold.

[Project argument](../science/frontier.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M25 · When can the critical pointer be normalized?

Use the integral equation twice, first for continuity of the numerator and then for the inverse-square singularity. Account for radial volume at dimension four.

**Connection** — M24. Normalizing the amplitude sets the second threshold at five independent parameters.

[Project argument](../science/frontier.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M26 · Why is there a straight segment?

Calculate the critical density’s moment and the probability of the sharp branch. Use equality in the norm bound to fix the singular part uniquely.

**Connection** — M20, M23–M25. The two integrability tests now predict a change in detector design.

[Project argument](../science/frontier.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M27 · How can an unknown spectrum set the pointer scale?

Replace the unknown covariance by one computed coherently from the rows. Control invalid reports, exceptional diagrams and continuity under changes of scale.

**Connection** — M14–M16, M26. The detector realizes the limiting law uniformly over the promised set.

[Project argument](../science/attainment.md) · [Watrous 7.1](WATROUS_BRIDGE.md#symmetry-and-the-unknown-basis)

### M28 · What is unique about an optimal detector?

Distinguish the averaged residual law from a physical implementation. Explain why shrinking the reported estimate near one point can change that law pointwise.

**Connection** — M18–M20, M27. Identify exactly what an optimality theorem can force.

[Project argument](../science/attainment.md) · [Watrous 3.32](WATROUS_BRIDGE.md#the-return-test)

### M29 · How strong is the Gaussian comparison?

Optimize covariance at fixed trace and then allow a classical lottery over costs. Evaluate the three-width amplitude including its cross terms at the same total risk.

**Connection** — M11, M26–M27. Separate a verified performance improvement from a claim of absolute optimality for the witness.

[Project argument](../science/benchmark.md) · [Watrous 3.31](WATROUS_BRIDGE.md#the-return-test)

### M30 · What changes when a sixth level is available?

Connect an untouched reference, a coherent readout and the two radial integrals. State the exact guarantee, relevant resource, order of limits and one excluded regime.

**Connection** — M12–M29. Reconstruct the entire argument and distinguish a theorem on optimal performance from a hardware prescription.

[Project argument](../science/model.md) · [Watrous 3.31 and 7.1–7.2](WATROUS_BRIDGE.md#the-return-test)
