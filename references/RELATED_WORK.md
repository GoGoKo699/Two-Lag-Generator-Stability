# Sources and scope

## Context

- Z. Yue, J. Thunberg and J. Goncalves, [Inverse problems for matrix exponentials and system aliasing](https://arxiv.org/abs/1605.06973), study ambiguity in identifying generators from discrete samples. This motivates the frequency issue in the present two-time model.
- W. Parvaiz et al., [Identifiability of Autonomous and Controlled Open Quantum Systems](https://arxiv.org/abs/2501.05270), address system-identification conditions. Here complete channel matrices are available in a fixed basis.

The elementary continued fraction estimate is proved directly from the Fibonacci recurrence. The comparison concerns a dimension-independent perturbation bound in diamond norm, with a separate bound on dissipation and an explicit qubit witness. It does not price the channel data.

## Two fixed times with local data

[Two-Snapshot Hamiltonian Learning](https://github.com/GoGoKo699/Two-Snapshot-Hamiltonian-Learning/tree/51d81d11e6b2ab4201369543d9d68c6c430d45ea/science) derives a local linear response, product-Pauli statistics and a short-gap inverse. [Haah, Kothari and Tang](https://arxiv.org/pdf/2108.04842), Appendix A, treat access to short real-time evolution. The [local comparison](../science/window.md) instead obtains a short response for a pair of **exact static candidates** by interpolation at times 1 and φ. It controls the discarded difference in proportion to the coefficient mismatch. The sister account gives the sampling and reconstruction argument. Neither the global diameter nor the earlier short-gap result alone supplies this comparison.

## Educational sources

Ángel Rivas and Susana F. Huelga, [*Open Quantum Systems. An Introduction*](https://arxiv.org/pdf/1104.5242v2), v2 (2012), §§2.1–2.2, 3, 4.4 and 5.2. See the [shared bridge](../learning/README.md).

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition. See the [bridge](../learning/README.md) for the sections and notation.

[Overview](../README.md) · [Measuring generator ambiguity](../science/model.md)
