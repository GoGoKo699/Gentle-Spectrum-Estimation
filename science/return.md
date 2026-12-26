# Returning the first half immediately

Write $`N=2n`$, $`p\in[0.6,0.8]`$, $`q=1-p`$. Each block contains $`n`$ copies of the same unknown qubit state with larger eigenvalue $`p`$ and common unknown eigenbasis. Process either block collectively. Return the first before receiving the second, with no later access to it. The only link is an arbitrary classical record and a register with at most $`D`$ levels on each branch. No shared entanglement is available. Return the second block too.

Take the infimum of the joint purification pass probability after forgetting the records and, separately, the supremum of $`N\,\mathbb E(\hat p-p)^2/(pq)`$. For a fixed excess budget $`b\gt 0`$ let $`C_D(b)`$ denote the supremal limiting fidelity under worst risk at most $`1+b+o(1)`$. The upper bounds below apply even to the upper limit. Let $`C_\infty`$ be the collective optimum with unrestricted access.

**Result.** Every fixed finite $`D`$ satisfies $`C_D(b)\lt C_\infty(b)`$. A memory allowance $`D_N`$ permits convergence to $`C_\infty(b)`$ exactly when $`D_N\to\infty`$. At $`b=1/32`$ a classical record gives fidelity at most $`0.145762`$ asymptotically. Ten levels suffice for more than $`\pi/16`$. A Gaussian pointer gives $`1/\sqrt{17}`$ with unrestricted coherent storage. A different pointer attains the collective optimum.

The [finite-memory theorem](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/return.md) gives a variational formula at each $`D`$. Here $`D`$ counts memory levels. The [collective model](model.md) has $`d=1`$ free eigenvalue.

## First test with a classical record

Fix a basis for the converse. Round the reported estimate on a mesh $`o(N^{-1/2})`$ after clipping to the parameter interval. This increases risk by at most $`o(1)`$ and preserves the unconditioned channel. Refine to a full classical transcript $`t`$, including random choices and individual Kraus labels in both rounds. The [finite reduction](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/return.md) also justifies this for continuous records. For $`D=1`$ the branch operator is a product. Consequently the two latent counts $`K_i`$ of the more probable letter, initially independent binomials, are independent given $`t,p`$. Conditioning only on the reported number would fail. For example, learning the sum of the counts exactly would make their conditional fluctuations opposite.

Use $`S_i=(K_i-np)/\sqrt{npq}`$, and let $`v_i`$ and $`\mu_i`$ be its conditional variance and mean. The likelihood factors across the two counts even for an adaptive second operation. In each block the magnitude of a branch trace is bounded by the average, over input words, of the square root of the branch probability, by Cauchy–Schwarz. Average inside each type by concavity of the square root. Dividing the squared bound by the branch probability gives the squared affinity $`H_i^2`$ of the prior and conditional count laws. Thus the joint fidelity is at most $`\mathbb E_t H_1^2 H_2^2`$.

For $`v=v_i\gt 0`$, apply Cauchy–Schwarz to the affinity with weight $`v+(S_i-\mu_i)^2`$. Its conditional expectation is $`2v`$, so

```math
H_i^2 \le 2\mathbb E_{\mathrm{prior}}\frac{v}{v+(S_i-\mu_i)^2}
 \le g(v)+O(n^{-1/2}),\qquad
g(v)=2\mathbb E_{Z\sim N(0,1)}\frac{v}{v+Z^2}.
```

The bound is uniform even for tiny variances. Every superlevel set of the fraction is an interval. Apply the uniform binomial Berry–Esseen estimate and center each interval at zero to maximize Gaussian mass. At zero variance use the largest binomial atom and $`g(0)=0`$.

The full-data score is $`\sqrt{n/(pq)}(S_1+S_2)`$. The transcript score is its conditional mean, since the instrument is parameter independent. Conditional independence and total variance give its Fisher information $`pqI_t(p)=N-n\mathbb E_t(v_1+v_2)`$. Take a smooth prior $`w`$ supported in the interior with $`C=\int pq(w')^2/w\lt \infty`$ and zero boundary values. Integration by parts gives $`\mathbb E[(\hat p-p)\partial_p\log(wP_p(t))]=1`$. Weighted Cauchy–Schwarz yields

```math
\mathbb E[pqI_t]+C\ge N/(1+b+o(1)),\qquad
\mathbb E[(v_1+v_2)/2]\le b/(1+b)+o(1).
```

The worst fidelity cannot exceed the prior average fidelity. Using the Gaussian peak gives $`g(v)\le\sqrt{2\pi v}`$. The arithmetic-geometric mean inequality then gives $`C_1(b)\le 2\pi b/(1+b)`$, hence $`2\pi/33\lt \pi/16`$ at the specified budget. The errors vanish since $`H_i^2\le1`$ and $`g\le2`$.

A sharper bound uses concavity of $`g^2`$. Indeed $`g(v)=2v\int_0^\infty e^{-vt}(1+2t)^{-1/2}\,dt`$. The convolution of the last factor on the positive half-line with itself is $`J(t)=\arcsin(t/(1+t))`$, by integrating the inverse square root of $`(1+t)^2-(2s-t)^2`$ over $`0\le s\le t`$. Now $`J'(t)=1/((1+t)\sqrt{1+2t})`$ decreases from one to zero. Two integrations by parts give

```math
g(v)^2=4\int_0^\infty(1-e^{-vt})(-J''(t))\,dt.
```

This is increasing and concave. Apply $`2g(v_1)g(v_2)\le g(v_1)^2+g(v_2)^2`$ and Jensen. The result is $`C_1(b)\le g(b/(1+b))^2`$. At $`b=1/32`$ this is $`(2\pi/33)e^{1/33}\mathrm{erfc}(1/\sqrt{66})^2\simeq0.145761831`$. It is an upper bound, with no assertion of saturation.

## Causal pointer

On each block coherently compute its first Schur row $`k_i`$. Use the variance-stabilizing coordinate $`h(r)=2\arcsin\sqrt r`$ on a neighborhood of the allowed interval, smoothly continued with bounded derivatives outside. Define

```math
X_i=\frac{\sqrt N}{2}h(k_i/n),\quad \Theta=\sqrt N h(p).
```

By the [separated qubit diagram estimates](statistics.md) and $`h'(p)=1/\sqrt{pq}`$, the centered variables $`X_i-\Theta/2`$ converge uniformly to independent $`N(0,1/2)`$ variables with convergence of all fixed moments. Translate a single pointer by $`X_1`$, undo the entire Schur computation and return block one. Translate the same pointer by $`X_2`$, undo the second computation and return block two. Measuring position $`Y`$ gives conditional amplitude $`\psi(Y-X_1-X_2)`$. At no time is either label copied to a classical register. Only the pointer crosses the cut. Its reduced state can depend on the first block, but the entire second operation acts on that pointer and the newly arrived block. Averaging over its outcomes therefore cannot change the already returned marginal.

Use $`h^{-1}(Y/\sqrt N)`$ after clipping its argument to the image of a slightly larger interior interval. Uniform Taylor expansion and tail truncation give asymptotic risk $`1+\int t^2|\psi(t)|^2dt`$ for a normalized centered pointer of finite variance. Indeed the normalized squared error is bounded by a constant times $`(Y-\Theta)^2`$, a uniformly integrable family. The return score is the squared norm of the mean pointer amplitude. Equivalently, average its overlap for two independent pairs of labels. Their score sums differ asymptotically by $`N(0,2)`$, so the limiting fidelity is $`\langle\psi,T\psi\rangle`$ with $`T`$ convolution by that density. For the positive square root of $`N(0,b)`$ the overlap at displacement $`t`$ is $`e^{-t^2/(8b)}`$. The result is $`\sqrt{2b}/\sqrt{1+2b}`$, giving $`1/\sqrt{17}`$.

For two eigenvalues, the gap and minimum-eigenvalue promises in the [collective model](model.md) at $`\delta=1/5`$ give precisely this interval. The [collective formula](frontier.md) for one free eigenvalue is $`C_\infty(b)=(s+b)k_s`$ at its unique positive contact parameter, with $`k_s=\|w_s T w_s\|`$ and $`w_s(z)=(s+z^2)^{-1/2}`$. The positive unit top eigenvector $`u_s`$ gives $`\psi=w_s u_s/\|w_s u_s\|`$ of second moment $`b`$. This pointer attains the collective value causally. A Gaussian cannot solve $`T\psi=k_s(s+z^2)\psi`$ since its convolution ratio grows exponentially in $`z^2`$. The numerical value near $`0.271751`$ at this budget is an estimate. The spectral formula is exact. The [finite-level construction](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/pointer.md) removes the ideal continuous register.

## Why the memory must grow

For each full outcome, including hidden Kraus indices, contraction over a memory of dimension $`D`$ gives at most $`D`$ products of one function of each count. Fidelity squares the coherent sum within each such outcome. The [paired argument](https://github.com/GoGoKo699/Schur-Sampling-Memory/blob/main/science/return.md) preserves that factorization through the normal approximation. At the collective optimum the amplitude would have to depend on the sum alone, in the shape of the optimal pointer. Any number of distinct translates of this nonzero square-integrable shape are linearly independent. The isolated top eigenvalue therefore forces a strict loss for each fixed rank. Simply proving uniqueness of the limiting report distribution would not control the hidden Kraus amplitudes.

[Checks and numerical method](../verification/README.md) · [Collective theorem](model.md) · [References](../references/RELATED_WORK.md)
