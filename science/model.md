# Measuring generator ambiguity

Take any fixed finite dimension at least two. An admissible time-independent Lindblad generator has a decomposition

    L(X) = −i[H,X] + D(X),      ‖D‖⋄ ≤ 1,       ‖L‖⋄ ≤ B,

where H is Hermitian and D is a Lindblad dissipator. It is enough for one such decomposition to exist. The diamond norm is the supremum induced trace norm allowing an arbitrary inert reference. Thus composition is submultiplicative and unitary conjugation is an isometry. No factor 1/2 is included.

Given two channel matrices Y₁,Yφ, compatibility means ‖exp(sL)−Y_s‖⋄ ≤ ε for both s=1,φ. Define uncertainty as the supremum of ‖L−K‖⋄ over pairs compatible with some common data. The bound applies to any pair actually fitting the data. Conversely exact channels that are within 2ε at both times are compatible with their midpoints, themselves valid quantum channels. A choice of any consistent generator makes error at most the diameter. No estimator can do better than half the diameter uniformly by the triangle inequality.

## Controlling the inverse

For exact evolution the exponential exists and is invertible as a linear map. Put A(X)=−i[H,X]. The derivative of exp(−sA)exp(sL) equals the interaction-picture generator exp(−sA)D exp(sA) times this product. Its norm as a generator is at most one at every real s. Integration in either direction and the exponential series bound give

    ‖exp(sL)‖⋄ ≤ exp(|s|).

This uses the small dissipative part, even for a very large Hamiltonian. The inverse map is purely mathematical. Amplifying a decayed off-diagonal entry would generally violate positivity. For candidate maps U=exp(L), V=exp(K), the exact identity U⁻¹−V⁻¹=U⁻¹(V−U)V⁻¹ implies ‖U⁻¹−V⁻¹‖⋄ ≤ 2e²ε.

---

[Overview](../README.md) · [Balanced interpolation at a short time](proof.md) · [References](../references/RELATED_WORK.md)
