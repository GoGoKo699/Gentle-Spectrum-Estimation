# A six-level detector with three pointer widths

[Main theorem](model.md) · [Detector construction](attainment.md) · [Reproduce the calculation](../verification/README.md)

Take five independent eigenvalue coordinates and allow one extra unit of scaled risk. The statistical floor is five, so both designs have limiting risk six. We compare two explicit classes in the whitened coordinates. The comparison does not require locating the endpoint of the linear interval.

## The best classical choice of Gaussian instruments

Take the square root of a centered Gaussian density as pointer amplitude. For covariance eigenvalues $`v_i\gt0`$, the excess risk and limiting fidelity are

```math
 t=\sum_i v_i,\qquad
 G=\prod_i\left(\frac{2v_i}{1+2v_i}\right)^{1/2}.
```

Indeed, the overlap at a one-dimensional displacement $`x`$ is $`\exp(-x^2/(8v_i))`$. The difference of two sampling errors has variance two. A mean shift costs second moment without improving overlap, and degeneracy gives zero overlap for almost every displacement. Concavity of $`\log(2v/(1+2v))`$ gives the isotropic upper bound at fixed trace.

Allow an independent classical draw of the entire Gaussian instrument, including arbitrary anisotropy, and permit a sharp branch. Both cost and score average over the draw. Thus at unit budget the maximum is bounded by the best fidelity per unit cost,

```math
 \sup_{t\gt0}\frac{1}{t}
       \left(\frac{2t}{5+2t}\right)^{5/2}
 =\frac{4}{15}\left(\frac35\right)^{5/2}
 =0.07436128024\ldots .
```

Logarithmic differentiation gives the maximizer $`t=15/4`$. Use it with probability $`4/15`$ and choose the sharp instrument otherwise. This saturates the bound. The benchmark refers to independent randomization of the limiting additive instruments. It places no bound on every device made with Gaussian hardware.

## Adding amplitudes before measuring

Let $`g_v`$ be the positive square root of the centered normal density with covariance $`vI_5`$. Form the unnormalized pointer

```math
 H=4g_{1/16}+5g_{3/8}+3g_{3/2}.
```

Define $`A=\|H\|_2^2`$, $`B=\int|z|^2 H(z)^2\,dz`$ and $`C=\langle H,TH\rangle`$. For the coefficient vector above, these are quadratic forms in three matrices. Completing squares in the product of two amplitudes and in the Gaussian convolution gives the entries at widths $`v,w`$,

```math
 \begin{aligned}
 A_{vw}&=\left(\frac{2\sqrt{vw}}{v+w}\right)^{5/2},\\
 B_{vw}&=\frac{10vw}{v+w}A_{vw},\\
 C_{vw}&=\left(\frac{2\sqrt{vw}}{1+v+w}\right)^{5/2}.
 \end{aligned}
```

In the second line the normalized product has coordinate variance $`2vw/(v+w)`$. In the third, convolving the amplitude adds two to its variance as a Gaussian function, whose original variance is twice its density variance. The resulting values are

| Quantity | Value |
| --- | ---: |
| Squared norm | 85.870812803 |
| Unnormalized second moment | 181.059049811 |
| Unnormalized overlap | 14.862401536 |

Choose the normalized amplitude $`H/\sqrt A`$ with probability $`A/B`$ and sharp readout otherwise. The first branch alone costs $`B/A`$. Thus the average cost is one, and the limiting fidelity is

```math
 C/B=0.08208593578\ldots .
```

This is a **10.39% relative increase** over the optimized Gaussian randomization, or about 0.00772 in absolute fidelity. The strict inequality also follows by bounding each fourth root in the three entries between adjacent multiples of $`10^{-6}`$ by fourth powers. The resulting ratio exceeds 0.08208 while the Gaussian value is below 0.07437.

The cross terms are essential. A device that first chooses one width classically and forgets that choice implements a mixture of channels. A single pointer with the stated amplitude preserves the overlaps between components. Its **density** can itself be expanded as a positive mixture of Gaussian densities. The claim separates implementations, and does not exclude a design that coherently loads such a density. This witness gives a lower bound on the unrestricted optimum. The [spectral formula](frontier.md) specifies that optimum.
