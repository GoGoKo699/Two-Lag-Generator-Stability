# Balanced interpolation at a short time

Write F₀=0, F₁=1 for the Fibonacci sequence with F_{j+1}=F_j+F_{j−1}. For q=F_j, p=F_{j+1},

    τ = qφ−p = (−1)^(j+1) φ^(−j).

The identity follows by recurrence. Since q=(φ^j−(−φ)^(−j))/√5, the product q|τ| stays between positive constants and is at most one. Choose the first q ≥ 8B. Then q ≤ 16B, p ≤ 2q, |τ|=Θ(1/B) and |τ|B ≤ 1/8.

## A word that stays near the origin

Build a list of q copies of φ and p copies of −1. Starting at zero take a positive step whenever the running sum is nonpositive and a negative one otherwise. If a sign runs out, use the remaining steps. While both are available each prefix lies in [−1,φ]. The final monotone part ends at τ inside that interval. Every suffix, being τ minus a prefix, has absolute value below 3.

For one exact generator L, multiply the exponentials for this list to obtain exp(τL). Prefix products and suffix products each reduce to one exponential of their partial time. In the difference of the words for L and K, telescope by replacing one factor at a time. Every term has a prefix of L, a one-step difference and a suffix of K. The two generators need not commute with each other. The prefix and suffix have norms at most e³, while the difference is bounded by 2e²ε from the inverse estimate or 2ε directly. Hence

    ‖exp(τL)−exp(τK)‖⋄ ≤ 2e⁸(p+q)ε.

Grouping all inverses together could instead create a suffix extending time of order B into the past. Multiplying noisy observations directly would not justify the exact prefix identities.

## A unique local logarithm

Set X=exp(τL)−I and Y=exp(τK)−I. Their norms are bounded by r=exp(1/8)−1 below one. The absolutely convergent series for log(I+X) equals τL. For instance, along exp(sτL), 0 ≤ s ≤ 1, termwise differentiation is valid and all factors commute with τL, yielding constant derivative τL and value zero at s=0. Similarly for K.

Telescoping each power in the two logarithm series gives

    |τ| ‖L−K‖⋄ ≤ Σ_{j≥1} r^(j−1) ‖X−Y‖⋄ = ‖X−Y‖⋄/(1−r).

Dividing by |τ| and using p+q=O(B) proves O(B²ε). The triangle bound 2B completes the upper estimate.

---

[Local comparison on a chain](window.md) · [Measuring generator ambiguity](model.md) · [Two nearly invisible rotation axes](axes.md) · [References](../references/RELATED_WORK.md)
