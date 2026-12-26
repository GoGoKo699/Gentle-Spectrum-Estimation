# Why an arbitrary detector faces one noise law

[Model](model.md) · [Local coordinates](statistics.md) · [Optimal law](frontier.md)

A detector can adapt to where the spectrum lies and can use atoms, a fine lattice or continuous reports. The argument below makes no covariance or smoothness assumption. It also identifies what becomes unique near optimality.

## What is averaged

Use the [shrinking neighborhoods](statistics.md) of any interior point, with $`\theta`$ uniform on $`D_N=[-L_N,L_N]^d`$. The radius diverges in sampling units and vanishes in probability units. Define the whitened report $`Y=\sqrt N B^{-1}(q'-p_0')`$. We study the law of the **excess noise** $`Z=Y-X`$ over the local parameter, sampling fluctuations and detector. Either of two experiments supplies the latent label for $`X`$.

* Average the basis with Haar measure and use the conditional report kernel on Schur diagrams from the [finite reduction](readout.md).
* Fix any one eigenbasis throughout the cube, even one chosen separately for each sample size. Use the ordinary type, the vector of counts of the eigenbasis letters. Conditional on a type, all strings of that type are equally likely, independently of the spectrum. Let the kernel be the report law on their uniform mixture. The same vector triangle inequality and state Cauchy–Schwarz as in the finite reduction bound fidelity by the expected affinity of the two conditional laws, now without a Haar average.

These are joint probability models for analyzing the record. Actually measuring the latent label could disturb the purification. The estimator marginal in each case is exact. Removing jitter from the residual changes its norm by at most a constant times $`N^{-1/2}`$.

**Claim.** For any sequence obeying the risk bound, every subsequential weak limit $`\mu`$ of these averaged residual laws satisfies

```math
 \int |z|^2\,d\mu(z)\le b,\qquad
 \limsup F_N\le \langle a,Ta\rangle ,
 \quad a=\sqrt{d\mu_{\mathrm{ac}}/dz}.
```

Here the upper limit is taken on the same subsequence. The subscript denotes the absolutely continuous part. The laws are tight, and the [optimizer](frontier.md) is unique. Therefore for a sequence whose fidelity converges to the frontier, every such average converges to that one law. An optimal upper limit alone is insufficient. Alternating a sharp detector and an optimal detector at a positive budget can give two different subsequential limits. The statement concerns averages over the indicated neighborhoods.

## Flattening the local experiment

Let $`K_x`$ be the conditional law of $`Y`$ at jittered observation $`X=x`$. It is constant on each transformed count cell. Extend it by arbitrary probability laws on invalid cells. Write $`\tau_u`$ for translation by $`u`$ and $`L_x=\tau_{-x}K_x`$ for the residual kernel.

By the uniform total variation approximation, we may replace the observation by $`X=\theta+v`$ with $`v`$ standard normal for any bounded test. This includes the affinity functional, which is an expectation of a bounded function of two observations at the same parameter. It also includes tests of the joint law of the sampling error and residual. For risk we will first truncate. This distinction prevents a rare, very large report from invalidating the transfer.

In the Gaussian experiment the conditional law of the residual given the fluctuation $`v`$, averaged over centers, is

```math
 \mu_N^v=\frac{1}{|D_N|}\int_{D_N} L_{\theta+v}\,d\theta .
```

Its total variation distance from $`\mu_N^0`$ is bounded by the relative volume of the symmetric difference of the cube and its translate by $`v`$. For each fixed shift this vanishes, hence also on average by dominated convergence. With $`g`$ the standard normal law, the true joint law of $`(X-\theta,Z)`$ is therefore within vanishing total variation of $`g\otimes\mu_N^0`$.

The true sampling errors have bounded second moments. The true report errors $`Y-\theta`$ have mean square at most $`d+b+o(1)`$ because the frozen Pearson metric differs by a factor tending uniformly to one. Tightness of their difference follows. Extract any weakly convergent subsequence of residual laws. Along it the joint limit is $`g\otimes\mu`$. Apply bounded truncations to the squared norm of the sum of the two errors and increase the truncation to infinity. Independence and zero Gaussian mean give

```math
 d+\int |z|^2d\mu(z)\le d+b .
```

The same argument rules out a strictly smaller leading risk than $`d`$.

## Bounding affinity under a random shift

Let $`v,w`$ be independent standard normal vectors. At each center we compare two reports. Shifting both by the negative center preserves their affinity. Joint concavity of affinity, obtained by Cauchy–Schwarz under mixing, bounds the center average from above by the affinity of the two averaged laws. Thus

```math
 F_N\le
 \mathbb E_{v,w} A(\tau_v\mu_N^v,\tau_w\mu_N^w)+o(1).
```

For each pair of fixed shifts the two laws converge weakly along our subsequence. Affinity is upper semicontinuous under joint weak convergence. One proof uses

```math
 A(P,Q)=\inf_f \tfrac12\left(\int f\,dP+
                                   \int f^{-1}\,dQ\right)
```

over bounded continuous positive functions bounded away from zero. The scalar arithmetic–geometric mean inequality gives one direction. For the other, take the square root of the density ratio of $`Q`$ to $`P`$ relative to their sum, truncating between reciprocal bounds and using the endpoint at a zero density. The scalar minima decrease to the desired value. Bounded measurable truncations can be approximated in the integral against the sum by continuous functions clipped to the same bounds. Each expression in the infimum is weakly continuous.

Bounded reverse Fatou now gives an upper limit of $`\mathbb E A(\tau_v\mu,\tau_w\mu)`$. The singular part lives on a Lebesgue-null set. Almost every relative translation of this set has zero mass under the original measure, by Fubini and the density of the shift difference. Thus only the absolutely continuous parts overlap. Their affinity is the integral of $`a(y-v)a(y-w)`$. Averaging gives $`\langle a,Ta\rangle`$ because the shift difference has covariance $`2I_d`$.

## Consequence for optimal records

The [maximizing law](frontier.md) exhausts the budget, including at zero. For an optimal sequence the lower bound on the second moment of the sum is then an equality in the limit. Weak convergence with convergent second moments gives uniform integrability of squared report errors. The sampling errors already have this property. Consequently the averaged excess noise converges in second moment as well as weakly.

This conclusion permits a point mass at zero even when every finite detector has a smooth report. It also permits rounded reports converging to a continuous law. Neither total variation convergence nor uniqueness at a single spectrum follows. A [localized adjustment](attainment.md) illustrates the latter limitation.
