# Building the detector and testing uniqueness

[The optimal law](frontier.md) · [Six-level benchmark](benchmark.md) · [Model](model.md)

## One design for all allowed spectra

Use a sharp Schur readout with the atom probability in the [optimal law](frontier.md). On that branch report the row fractions $`r=\lambda/N`$. Otherwise use the following pointer, with $`W`$ distributed according to the normalized density part of that law. At zero budget only the sharp branch is needed. The branch is chosen independently of the sample.

The pointer distribution conditional on the diagram is the law of

```math
 q'=r'+V(r)^{1/2}W/\sqrt N,\qquad
 q_m=1-\sum_{i=1}^d q_i .
```

The prime and covariance are defined in [sampling fluctuations](statistics.md). Use the actual row fractions in the covariance. The true spectrum is unavailable. On diagrams with last row fraction or adjacent gap below half the promised minimum, simply specify the sharp report. For an invalid proposed vector use $`r`$ instead. The detector uses the [positive square-root implementation](readout.md) of this conditional probability kernel, with no extra record of the diagram. The equations specify the law from which amplitudes are prepared. Generating an exact classical row count first would forfeit the claimed fidelity.

### Error budget

The raw row error, scaled by the square root of the sample size, has uniformly bounded fourth moment. The pointer is centered by rotational symmetry and has finite second moment. Except on the rare fallback diagrams, the noise contributes asymptotically its own second moment in the true Pearson metric, since

```math
 V(p)^{-1/2} V(r)^{1/2}\longrightarrow I
```

in probability uniformly over the allowed spectra. The matrices here are uniformly bounded, and the uncorrected cross term is zero by conditional centering. On a regular diagram an invalid report requires a noise norm at least a constant times $`\sqrt N`$, by the half-gap and the fixed dimension. The discarded second moment vanishes. Cauchy–Schwarz controls the corresponding cross term. Exceptional diagrams have exponentially small probability. Including the sharp branch gives $`R_N=d+b+o(1)`$.

### Return fidelity

On the continuous branch let $`h`$ be the normalized nonnegative pointer amplitude. In coordinates centered and whitened at the true spectrum, its conditional amplitude is the translate of a dilation of $`h`$. The translation is the whitened row fluctuation, and the dilation matrix tends to the identity as above. A dilation by $`D`$ acts as

```math
 h(x)\longmapsto |\det D|^{-1/2} h(D^{-1}x).
```

These maps and translations are strongly continuous on square-integrable functions. This follows first for continuous compactly supported functions, then by density and preservation of norm. Thus the conclusion includes the unbounded critical amplitude. Replacing the negligible invalid tail by a valid report changes the conditional law by vanishing total variation, which changes its square-root vector by vanishing norm under a common dominating measure. The same conclusion in expectation holds for exceptional diagrams since affinity is bounded by one.

For two independent diagrams, their shifts converge jointly to independent standard normals. The conditional amplitude inner product is bounded and continuous in those shifts and the nonsingular dilations. It therefore tends in expectation to $`\langle h,Th\rangle`$. These limits are uniform by the [uniform sampling estimates](statistics.md), or by applying the argument to every sequence of allowed spectra. Sharp readout contributes at most the largest diagram probability, tending to zero. Entanglement fidelity is linear in the channel for a fixed input, so the branch average is precisely the value in the [theorem](model.md) in the limit.

## Resources and finite reports

One measurement uses all $`N`$ specimens and one collective interaction with a pointer, with no access to a purification. A finite implementation at the level of arbitrary unitaries can round reports to the nearest ordered simplex grid of mesh $`1/N`$. Rounding coordinates to multiples of the mesh while distributing the remainder to the largest fractional parts, then sorting, gives coordinate error at most the mesh. Hence the change in scaled risk vanishes by Cauchy–Schwarz. Binning increases affinity by Cauchy–Schwarz and the converse still applies.

A diagram register and the pointer each need at most $`(N+1)^d`$ labels, since the last component is determined. For each rounded kernel prepare the vector of square-root bin probabilities by a controlled unitary, undo the diagram extraction and measure the pointer. One may also implement the isometry directly by summing the sector projections tensored with their respective pointer vectors. This counts label space, not a bound on the workspace of a specific gate synthesis. For fixed dimension the number of entries in a direct table is at most $`(N+1)^{2d}`$. The model permits designing coefficients offline and includes arbitrary collective control. Preparing the amplitudes and executing the transform would require additional engineering. There is no assumed data oracle or efficiency claim. Uniform norm error $`o(1/N)`$ on the implemented isometry suffices, since the scaled loss is bounded by a constant times $`N`$ and outcome total variation is at most a constant times the norm error.

## Why an optimal report need not be unique pointwise

The [averaged residual statement](converse.md) cannot in general be replaced by a pointwise one. Here is a counterexample for $`d\ge3`$ at zero excess budget. Start from the sharp detector. Around one fixed interior spectrum use the local report coordinates $`Y`$ of the converse and postprocess the estimate by

```math
 Y^*=Y-\alpha f(Y),\qquad
 f(y)=\frac{y}{1+|y|^2},\quad
 0\lt\alpha\lt 2(d-2).
```

Convert back, retaining the original estimate if needed for validity. In fact the new estimate lies on the segment between the original report and the chosen center when we also take $`\alpha\le1`$. Make this choice. Postprocessing leaves the returned channel unchanged.

For a convergent sequence of bounded local parameters with limit $`\theta`$, the limiting report is obtained from $`Y=\theta+G`$ with $`G`$ standard normal. The risk change tends to

```math
 \alpha^2\mathbb E|f(Y)|^2
 -2\alpha\mathbb E\,\mathrm{div}\, f(Y)
```

by Gaussian integration by parts and the moment bounds. Since $`|f(y)|^2\le 1/(1+|y|^2)`$ and $`\mathrm{div}\,f(y)\ge(d-2)/(1+|y|^2)`$, this is strictly negative. Along sequences diverging in local coordinates, the adjustment tends to zero in mean square by tightness of the centered fluctuations and boundedness of the adjustment. The true and frozen metrics are uniformly comparable. Every sequence admits one of these subsequences, proving the uniform asymptotic risk bound.

At the center the sharp detector has zero residual relative to the diagram. The adjusted detector has nonzero limiting residual $`-\alpha f(G)`$. Both attain the zero-budget frontier. This example is specifically at the endpoint. It shows why the general uniqueness claim keeps its averaging convention.
