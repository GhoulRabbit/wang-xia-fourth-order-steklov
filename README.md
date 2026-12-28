# Counterexamples to the Wang–Xia fourth-order Steklov conjecture in every dimension

Zirun Nie · Qiuzhen College, Tsinghua University · Version 1.0, 28 December 2026

[Paper](https://ghoulrabbit.github.io/wang-xia-fourth-order-steklov/paper.pdf) · [Repository PDF](paper.pdf) · [Source](paper.tex) · [Paper page](https://ghoulrabbit.github.io/wang-xia-fourth-order-steklov/) · [Version 1.0](https://github.com/GhoulRabbit/wang-xia-fourth-order-steklov/tree/v1.0)

In every dimension n ≥ 2, real analytic strictly convex domains violate the Wang–Xia bound in Euclidean space and in arbitrarily small balls of every round sphere. The sharp Neumann trace coefficient is n/(n−1).

## The Wang–Xia conjecture

For nonnegative Ricci curvature and boundary principal curvatures at least κ > 0, must the first positive biharmonic Steklov eigenvalue satisfy ξ₁ ≥ (n+2)κλ₁(∂M)/(n−1)?

Here λ₁(∂M) is the first positive boundary Laplace eigenvalue. For rotationally symmetric warped balls, Xiong proved the conjecture for n = 2 and n ≥ 4, and Lv, Xiong and Zou proved it for n = 3. Z. He gave a counterexample with positive Ricci curvature on D² × S³. The examples here are Euclidean and cover all dimensions n ≥ 2.

## Steklov bounds and the sharp Neumann trace coefficient

Write Cₙ for the infimum of ξ₁/(κλ₁(∂M)) under the stated curvature assumptions, and Cₙᴱ for the infimum over real analytic strictly convex Euclidean domains. Xia and Wang proved the lower bound n/(n−1). Theorem 1.1 gives an explicit rational upper bound in every dimension, strictly below (n+2)/(n−1). A quintic trial function improves the asymptotic estimate to n/(n−1) ≤ Cₙ ≤ Cₙᴱ ≤ n/(n−1) + 1/(16n²) + O(n⁻³). In the plane, Proposition 5.2 gives 2 ≤ C₂ ≤ C₂ᴱ ≤ (11079 − 9√1378081)/(26π²) < 2.003. The exact Steklov infima in fixed dimension remain open.

Theorem 1.2 gives a sharp constant for a different quotient. For functions with zero normal derivative, the integral of (ΔU)² over the domain is at least nκ/(n−1) times the boundary integral of the squared tangential gradient. Thin convex lenses attain this factor in the limit. A quadratic correction across the sections enforces the Neumann condition, and a separate boundary spectral gap estimate controls the Steklov quotient.

Theorem 6.1 transfers the upper bounds and sharp trace coefficient to every open ball of a round sphere of sectional curvature K > 0. As the ball radius r tends to zero, the infimum over real analytic strictly convex domains in that ball approaches Cₙᴱ with relative error Oₙ(Kr²). Corollary 6.2 gives the upper bounds and sharp trace coefficient on smooth domains with strictly positive principal curvatures and compact closure in any nonempty open set of nonnegative Ricci curvature.

## Wang–Xia 四阶 Steklov 猜想在每一维的反例

当 Ricci 曲率非负、边界主曲率均至少为 κ > 0 时，四阶 Steklov 第一正特征值是否总满足 ξ₁ ≥ (n+2)κλ₁(∂M)/(n−1)？Z. He 已在五维正 Ricci 曲率流形上给出反例。本文在每一维 n ≥ 2 都构造了边界实解析的欧氏严格凸域反例，给出各维显式有理上界，并将最佳系数与已知下界 n/(n−1) 之差控制在 1/(16n²) + O(n⁻³) 以内。以边界切向梯度平方积分为分母时，Neumann 迹不等式的最佳系数在每一维都恰为 n/(n−1)。平面情形的最佳 Steklov 系数介于 2 与 2.003 之间。在任意固定正截曲率 K 的标准球面上，每个开球内都有实解析严格凸域反例。当球半径 r 趋于零，局部最佳系数以 Oₙ(Kr²) 的相对误差趋于欧氏最佳系数。任意 Ricci 曲率非负的非空开集内也有闭包紧含于该开集、边界主曲率处处为正的光滑反例。

## Original problem and earlier results

- [Qiaoling Wang and Changyu Xia, conjecture (3.52), p. 13](https://arxiv.org/pdf/1802.05502v5#page=13)
- [Xia and Wang, Theorem 1.3](https://arxiv.org/pdf/1006.1154#page=4)
- [Xiong, Theorem 5](https://arxiv.org/pdf/1902.00656#page=6)
- [Lv, Xiong and Zou, Theorem 18](https://arxiv.org/pdf/2512.22885#page=9)
- [Lv, Xiong and Zou, Conjecture 21](https://arxiv.org/pdf/2512.22885#page=10)
- [Z. He, five-dimensional example, Theorem 1](https://worldresearchstate.com/research/papers/WRS-P003464/v/1/paper.pdf#page=2)

## Verification

Run XeLaTeX on [paper.tex](paper.tex) until references stabilize. The fonts are Times New Roman and TeX Gyre Termes Math. The proofs are given in the paper. This version has no Lean formalization.

## Citation

Zirun Nie. Counterexamples to the Wang–Xia fourth-order Steklov conjecture in every dimension. Preprint, version 1.0, 28 December 2026. https://github.com/GhoulRabbit/wang-xia-fourth-order-steklov/tree/v1.0

[Citation file](CITATION.cff) · [File checksums](SHA256SUMS)
