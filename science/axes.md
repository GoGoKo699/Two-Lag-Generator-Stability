# Two nearly invisible rotation axes

Take a Fibonacci number q maximal with 2πq ≤ B. For B large this gives q > B/(4π), and |sin(πqφ)| ≤ π/q by the same convergent identity. Let u,v be unit three-vectors and σ the Pauli vector. Compare the commutator generators of

    H = πq u·σ,      K = πq v·σ.

Both have zero dissipation. The diamond norm of a Hermitian commutator equals the spectral diameter. Subtract the spectral midpoint before using the trace-norm product inequality to see the upper bound. On the matrix unit between extremal eigenvectors equality holds. Thus both generator norms are 2πq and their difference has norm 2πq |u−v|.

At time one both unitaries are (−1)^q I. At time φ their difference has operator norm |sin(πqφ)| |u−v| by the Pauli exponential. The diamond distance of the conjugation channels is at most twice this, by expanding the difference once on each side of the input. Choose |u−v|=min(1, εq/π), feasible by a continuous rotation. Distances at the observation times are at most 2ε, but the generator distance is Ω(min(B,B²ε)). To embed the example into any larger dimension, append identical zero Hamiltonians on the extra levels. The unit-time maps remain identical to each other and the other bounds persist.

The axis change is essential to this witness. A discrete choice between aliased frequencies alone would not yield a continuum of separations as ε shrinks at fixed B. Together with [balanced interpolation](proof.md) this gives the sharp diameter for the specified pair of times. Different irrational ratios can have different approximation properties.

---

[Balanced interpolation at a short time](proof.md) · [Learning route](../learning/README.md) · [References](../references/RELATED_WORK.md)
