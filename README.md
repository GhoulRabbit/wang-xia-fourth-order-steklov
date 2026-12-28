# Counterexamples to the Wang–Xia fourth-order Steklov conjecture in every dimension

Zirun Nie · Qiuzhen College, Tsinghua University · Version 2.0, 28 December 2026

[Paper](https://ghoulrabbit.github.io/wang-xia-fourth-order-steklov/paper.pdf) · [Repository PDF](paper.pdf) · [Source](paper.tex) · [Paper page](https://ghoulrabbit.github.io/wang-xia-fourth-order-steklov/) · [Version 2.0](https://github.com/GhoulRabbit/wang-xia-fourth-order-steklov/tree/v2.0) · [Version 1.0](https://github.com/GhoulRabbit/wang-xia-fourth-order-steklov/tree/v1.0)

Under nonnegative Ricci curvature and a positive lower bound on boundary principal curvatures, the optimal fourth-order Steklov coefficient exceeds n/(n−1) by Θ(n⁻²). In dimension two we prove 2.0001 ≤ C₂ < 2.002058.

## The Wang–Xia conjecture

For nonnegative Ricci curvature and boundary principal curvatures at least κ > 0, must the first positive biharmonic Steklov eigenvalue satisfy ξ₁ ≥ (n+2)κλ₁(∂M)/(n−1)?

For rotationally symmetric warped balls, Xiong proved the conjectured bound for n = 2 and n ≥ 4, and Lv, Xiong and Zou proved it for n = 3. Z. He gave a five-dimensional counterexample with positive Ricci curvature on D² × S³. Version 1.0 gave real analytic strictly convex counterexamples in every dimension n ≥ 2, both in Euclidean space and in arbitrarily small balls of every round sphere.

## The sharp order of the gap

Let Cₙ be the infimum of ξ₁/(κλ₁(∂M)) under these hypotheses. Here ξ₁ is the first positive biharmonic Steklov eigenvalue with zero normal derivative and λ₁(∂M) is the first positive boundary Laplace eigenvalue. Write Cₙᴱ for the infimum over real analytic strictly convex Euclidean domains with positive principal curvatures.

Xia and Wang proved that the quotient strictly exceeds n/(n−1) on each manifold. Could a sequence of degenerating manifolds approach that value? Version 2.0 gives a uniform gap. For some absolute c > 0 and every n ≥ 2, Theorem 1.1 gives Cₙ ≥ n/(n−1) + c/n². The Euclidean examples give Cₙ ≤ Cₙᴱ ≤ n/(n−1) + 1/(16n²) + O(n⁻³) as n tends to infinity. This determines the order of both gaps. The leading constant and the exact infima in fixed dimension remain open.

For surfaces, Proposition 9.1 and the Euclidean construction give 2.0001 ≤ C₂ ≤ C₂ᴱ < 2.002058. A comparison along inward normals and a boundary integral for a holomorphic quadratic differential give the lower bound.

The Neumann gradient trace inequality has sharp coefficient n/(n−1) in every dimension. To prove the Steklov gap we use the divergence of the trace-free Hessian to compare the boundary and interior energies. Corollary 8.2 gives a Gaussian limit for the rescaled boundary trace of first eigenfunctions under the boundary gradient energy measure when n tends to infinity and the quotient differs from n/(n−1) by o(1).

For fixed dimension, Theorem 10.1 identifies the limiting profiles of Euclidean near-extremizers of the trace inequality after John normalization, transverse rescaling and passage to a subsequence. Theorem 11.1 gives a uniform gap for the reduced interval problem under the stated conditions on the section weights.

## Wang–Xia 四阶 Steklov 猜想在每一维的反例

当 Ricci 曲率非负且边界各主曲率均不小于 κ > 0 时，记 ξ₁/(κλ₁(∂M)) 的下确界为 Cₙ。Wang–Xia 猜想 (3.52) 提出的系数为 (n+2)/(n−1)。Z. He 先给出了正 Ricci 曲率的五维反例。首版在每个 n ≥ 2 的欧氏空间和正截曲率标准球面的任意小球内都给出了实解析严格凸反例。Xia–Wang 早已证明每个流形上的商严格大于 n/(n−1)。第二版证明即使沿任意退化序列取下确界，仍有 Cₙ−n/(n−1) ≥ c/n²，其中 c 是绝对正常数。结合欧氏上界，两类最佳系数的差距都恰为 Θ(n⁻²)。二维有 2.0001 ≤ C₂ ≤ C₂ᴱ < 2.002058。作为证明起点的 Neumann 梯度迹不等式的最佳系数则恰为 n/(n−1)。

## Original problem and related results

- [Qiaoling Wang and Changyu Xia, conjecture (3.52), p. 13](https://arxiv.org/pdf/1802.05502v5#page=13)
- [Xia and Wang, Theorem 1.3](https://arxiv.org/pdf/1006.1154#page=4)
- [Xiong, Theorem 5](https://arxiv.org/pdf/1902.00656#page=6)
- [Lv, Xiong and Zou, Theorem 18](https://arxiv.org/pdf/2512.22885#page=9)
- [Lv, Xiong and Zou, Conjecture 21](https://arxiv.org/pdf/2512.22885#page=10)
- [Z. He, five-dimensional example, Theorem 1](https://worldresearchstate.com/research/papers/WRS-P003464/v/1/paper.pdf#page=2)
- [Sakurai, normal coordinates and the cut locus, §3](https://arxiv.org/abs/1404.3845v5)
- [Section weights for collapsing balls](https://ghoulrabbit.github.io/sharp-steklov-collapsing-balls/paper.pdf)

## Verification

Compile [paper.tex](paper.tex) with XeLaTeX until the references stabilize. Use Times New Roman and TeX Gyre Termes Math.

The paper proves the theorems analytically. The script uses rational arithmetic and integer square roots to check the numerical inequalities and four iterations in the surface argument. Its final coefficient is 20001/10000. This version has no Lean formalization.

Run [surface-check.py](surface-check.py) with Python 3.9 or later and assertions enabled.

    python surface-check.py

## Citation

Zirun Nie. Counterexamples to the Wang–Xia fourth-order Steklov conjecture in every dimension. Preprint, version 2.0, 28 December 2026. https://github.com/GhoulRabbit/wang-xia-fourth-order-steklov/tree/v2.0

First posted 28 December 2026 at 03:10:53 UTC. [First public commit](https://github.com/GhoulRabbit/wang-xia-fourth-order-steklov/tree/d5d3ed68874d0192e7687707270cc65c722ffce2)

[Citation file](CITATION.cff) · [File checksums](SHA256SUMS)
