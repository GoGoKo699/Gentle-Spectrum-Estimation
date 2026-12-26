# The optimal noise law and the six-level threshold

[Statistical reduction](converse.md) · [Physical implementation](attainment.md)

The [converse](converse.md) leaves a problem on probability measures in $`d=m-1`$ dimensions. Write a candidate as

```math
 d\mu=a^2\,dz+d\mu_{\mathrm{sing}},\qquad a\ge0 .
```

The score is $`\langle a,Ta\rangle`$ and the budget is $`\int |z|^2d\mu\le b`$. Here $`T`$ convolves with the density

```math
 c(z)=(4\pi)^{-d/2}\exp(-|z|^2/4).
```

A singular component consumes probability but contributes no overlap under an independent continuous shift. If present, placing it at zero costs no second moment. The question is whether the smooth part can use all the probability efficiently.

## Supporting lines

For $`s\gt0`$ set $`w_s(z)=(s+|z|^2)^{-1/2}`$, and use the same symbol for multiplication. Define

```math
 K_s=w_s T w_s,\quad k_s=\|K_s\|,\quad
 K_s u_s=k_s u_s,\quad \|u_s\|_2=1 .
```

The operator is positive semidefinite, since convolution by a unit-covariance Gaussian squares to $`T`$. For positive $`s`$ it is compact. Truncating both weights to a ball gives a square-integrable kernel, and the tail error goes to zero in operator norm by boundedness of the weights and their decay. The spectral theorem gives a top eigenvector. Its sign can be chosen positive, because replacing a sign-changing real candidate by its modulus strictly increases the quadratic form. The integral equation then gives strict positivity almost everywhere. Two orthogonal real top eigenvectors would contradict this fact. Simplicity and rotation symmetry give a radial positive unit vector.

Apply the norm bound to $`a/w_s`$. For every allowed law,

```math
 \langle a,Ta\rangle
 \le k_s\int(s+|z|^2)a^2\,dz
 \le k_s(s+b).
```

Write $`h_s=w_s u_s`$, $`A_s=\|h_s\|_2^2`$ and $`b_s=1/A_s-s`$. The last number is positive since $`\int(s+|z|^2)h_s^2=1`$. The density $`h_s^2/A_s`$ attains both inequalities at $`b=b_s`$. It is the only maximizing law there. The second inequality forces full mass in the density and full use of the budget, and the first fixes its square root by simplicity.

## Which budgets do the lines touch?

Equivalently $`k_s`$ is the best ratio of score to $`s`$ times squared norm plus second moment of an amplitude. Testing at the maximizer for a larger parameter shows that $`k_s`$ strictly decreases. For $`t\gt s`$ the two supporting lines have slopes $`k_s\gt k_t`$. Each is below or equal to the other at its own contact point, so $`b_s\le b_t`$. Equality would force a common positive normalized amplitude satisfying both equations

```math
 Ta=k_s(s+|z|^2)a=k_t(t+|z|^2)a .
```

The two affine functions of squared radius cannot agree almost everywhere. Hence the contact budgets strictly increase. Operator norm continuity and simplicity give continuous positive unit vectors in the square-integrable norm, hence continuous budgets.

As $`s\to\infty`$, one has $`s k_s\to1`$. The upper bound follows from the contraction property of the convolution. For a lower bound use any fixed unit amplitude of finite second moment in the ratio and send $`s`$ to infinity. Broad dilations of a smooth unit function have scores tending to one by translation continuity. Therefore the contact scores also tend to one.

If the contact budgets stayed bounded, a subsequence of their laws would converge weakly. By the upper semicontinuity argument in the [converse](converse.md), the limiting law would have score at least one. This is impossible. In the unitary Fourier convention with phase $`e^{-ik\cdot z}`$,

```math
 \langle a,Ta\rangle=\int e^{-|k|^2}|\widehat a(k)|^2\,dk .
```

The multiplier is strictly below one except on a null set and the squared norm is at most one. Thus $`b_s\to\infty`$.

## Two different thresholds at zero

**Finite slope.** In one and two dimensions, test the operator on the normalized restriction of $`w_s`$ to the unit ball. The Gaussian kernel on that ball times itself is bounded below by a positive constant, giving

```math
 k_s\ge c_* \int_{|z|\le1}\frac{dz}{s+|z|^2}
 \longrightarrow\infty\quad(s\downarrow0).
```

Since $`k_s(s+b_s)\le1`$, the contact budgets approach zero.

For $`d\ge3`$ the limiting weight $`w_0=1/|z|`$ is locally square integrable. To see compactness and norm convergence at zero, split each weight into the unit ball and its exterior. The inside-inside kernel is square integrable because the Gaussian is bounded. For either mixed piece, integrate the squared Gaussian in the exterior variable and use the squared weight in the interior. Dominated convergence applies to all three pieces. On the exterior the weights converge uniformly, and the exterior-exterior operator is compact by truncation as before. Thus $`K_0`$ is compact and $`k_s\to k_0\lt\infty`$. Positivity and simplicity still apply, giving $`u_s\to u_0`$ in norm. The supporting inequality at zero follows by taking the limit, or applying the quadratic form to $`|z|a`$.

**A linear interval.** Set $`h_0=w_0 u_0`$. On the unit ball $`h_s\to h_0`$ in the integrable norm by Cauchy–Schwarz, and outside it convergence holds in the square-integrable norm. Convolution against the bounded, square-integrable Gaussian gives uniform convergence of $`Th_s`$. This convolution is continuous and strictly positive at zero. The eigenvalue equation gives, almost everywhere,

```math
 h_s(z)=\frac{(Th_s)(z)}{k_s(s+|z|^2)} .
```

The equation at zero parameter holds away from the origin by the same kernel decomposition. The limiting amplitude grows like a positive constant times $`|z|^{-2}`$. Its local squared norm is finite exactly when

```math
 \int_0^1 r^{d-5}\,dr\lt\infty .
```

In dimensions three and four, Fatou's lemma gives $`A_s\to\infty`$ and $`b_s\to0`$. In particular the logarithmic divergence at four still rules out a linear interval. For $`d\ge5`$ the equation supplies a uniform square-integrable majorant near zero. Together with exterior convergence this gives

```math
 A_s\to A_0\lt\infty,\qquad
 b_s\to b_c=1/A_0\gt0 .
```

This is where the extra probability mass enters. The critical density $`h_0^2/A_0`$ has second moment $`b_c`$ since $`\||z|h_0\|_2=1`$. For budgets from zero to that value the unique optimal law is

```math
 \mu_b=(1-b/b_c)\delta_0+b\,h_0^2\,dz .
```

It attains $`k_0 b`$. Equality in the zero-parameter bound forces $`|z|a`$ to be a multiple of $`u_0`$ and allows no moment to be spent on singular mass. This proves uniqueness, including the all-sharp endpoint. A pure density cannot attain an interior point of this segment.

## Reading the whole curve

For all remaining positive budgets solve the strictly increasing equation $`b_s=b`$ and take the unique density above. The formula in the [theorem](model.md) follows since the supporting line is attained or approached as the parameter decreases to zero. At budget zero the only law is the unit atom. The infimum is zero there even in low dimensions, since $`sK_s`$ has norm tending to zero. Indeed each scaled weight $`\sqrt{s}w_s`$ is bounded by one and tends to zero in squared integral on any fixed ball. The interior kernel norm vanishes and the exterior weight tends uniformly to zero.

Each positive-parameter supporting line touches at just one budget. Concavity follows from the infimum of lines, and equality on a nontrivial chord in the curved region would give more than one contact. The initial slope is the limit of $`k_s`$ as $`s`$ decreases to zero. When contact budgets tend to zero, the score divided by budget at contact is at least $`k_s`$ and the limiting line bounds it above when finite. When there is a segment, the slope follows directly. The two thresholds correspond to four and six levels respectively. The second changes the form of the optimal measurement.
