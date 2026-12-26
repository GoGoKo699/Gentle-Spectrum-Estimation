# Why the diagram has ordinary sampling fluctuations

[Model](model.md) · [Finite reduction](readout.md) · [Converse](converse.md)

The detector does not know which basis to count in. For a fixed number of separated levels, the fluctuations of the rows of a Schur diagram nevertheless have the same leading law as ordinary counts in the true basis. Here we need both a distributional approximation and control of the tails.

## A signed multinomial formula

Put $`c_i=m-i`$, $`C=\sum_i c_i`$, $`M=N+C`$ and $`h_i=\lambda_i+c_i`$. The shifted rows are strictly decreasing. Write $`\Delta(x)=\prod_{i\lt j}(x_i-x_j)`$. The dimension formula for the symmetric group and the alternant formula for Schur polynomials give the [diagram probability](../references/RELATED_WORK.md)

```math
 P_p(\lambda)=
 \frac{N!\,\Delta(h)}{\prod_i h_i!}
 \frac{\det[p_i^{h_j}]}{\Delta(p)}.
```

Take $`H`$ multinomial with $`M`$ trials and probabilities $`p`$. For any function of the diagram,

```math
 \mathbb E_p f(\lambda)=
 \mathbb E\big[W(H) f(H^\downarrow-c)\big],
 \qquad
 W(H)=\frac{N!\,\Delta(H)}{M!\,\Delta(p)}.
```

Here the arrow sorts decreasingly. Define the integrand as zero at ties. To see the identity, group all permutations of each strictly decreasing tuple. The sign change of the Vandermonde produces the determinant expansion. Every strictly decreasing nonnegative integer tuple of sum $`M`$ gives a partition after subtracting $`c`$. The weight can be negative before sorting.

The denominator $`\Delta(p)`$ is uniformly positive. The ratio $`N!M^C/M!`$ is $`1+O(1/N)`$, and the polynomial $`\Delta`$ is Lipschitz on the simplex. Thus $`|W|`$ is uniformly bounded and $`\mathbb E|W-1|=O(N^{-1/2})`$. The chance that the counts are out of order or tied is exponentially small by the fixed gap and coordinate concentration. Testing the identity against bounded functions gives total variation error $`O(N^{-1/2})`$ between the diagram and $`H-c`$ on the common integer lattice. Testing with moment functions instead shows uniform bounds on all fixed moments of $`(\lambda-Np)/\sqrt N`$. Indeed the bounded weight transfers the usual multinomial moment bounds, and the exceptional sorting event contributes at most a polynomial times an exponential.

## Coordinates for the statistical limit

Use a prime for the first $`d`$ entries and let

```math
 V(p)=\mathrm{diag}(p')-p'p'^{\mathsf T}.
```

This covariance is uniformly positive definite on the parameter set. Its inverse is the diagonal matrix of reciprocal first entries plus the all-ones matrix divided by the last entry. Consequently for any zero-sum increment $`e`$,

```math
 |V(p)^{-1/2}e'|^2=\sum_i e_i^2/p_i .
```

Choose an interior point $`p_0`$, put $`B=V(p_0)^{1/2}`$ and write $`p'=p_0'+B\theta/\sqrt N`$. Allow $`\theta`$ in a cube of radius $`L_N`$ with $`L_N\to\infty`$ and $`L_N/\sqrt N\to0`$. The entire cube is admissible eventually. Add independent uniform jitter $`J`$ on the half-open unit cube centered at zero to the first row counts, then form

```math
 X=B^{-1}(\lambda'+J-Np_0')/\sqrt N .
```

The law of $`X-\theta`$ converges in total variation to the standard normal **uniformly** on that cube. The same holds for counts of $`N`$ independent letters in the eigenbasis. Indeed, [Ouimet, Lemma 3.1](https://arxiv.org/pdf/2001.08512) gives the jittered multinomial approximation with error uniform on compact interior sets. Equivalently, Stirling's formula on each fixed ball of standardized counts gives uniform relative local error tending to zero there, and bounded second moments control the complement as the ball grows. For the diagram, apply the signed formula first. The extra mean shift $`(Cp'-c')/\sqrt N`$ vanishes, $`M/N\to1`$, and the whitened covariance tends uniformly to the identity. Normal densities converge in total variation under those changes.

Jitter permits the use of continuous densities and can be removed by rounding in count coordinates. It is an analysis device. The unjittered diagram still has the uniform weak normal limit in coordinates centered and whitened at the true spectrum. The moment bounds above give convergence of its second moments. Its maximum atom tends uniformly to zero by the multinomial approximation or the continuous normal limit.

## Where separation matters

For a maximally mixed qubit the diagram rows are $`N/2\pm j`$ with $`j`$ the total spin. The scaled risk of reporting the row fractions is $`4\mathbb E j^2/N`$. In units with $`\hbar=1`$, the squared total spin has expectation $`3N/4`$ because each spin contributes $`3/4`$ and cross terms vanish. Thus

```math
 \frac{4\mathbb E j^2}{N}
 =3-\frac{4\mathbb E j}{N}\longrightarrow 3 .
```

The last term vanishes by Cauchy–Schwarz. An unqualified extension of the separated-spectrum risk, which would give one, fails even for this single estimator. This check leaves the minimax problem at collisions open.
