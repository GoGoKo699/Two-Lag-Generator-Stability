# A local witness at two fixed times

Two chains can differ at every bond. If one coefficient differs by the maximum amount Δ, a Pauli transfer entry near that coefficient changes by at least cΔ at time 1 or φ. Both the radius and c are independent of chain length and precision. The proof needs a bound on the discarded part of a **difference** of evolutions. A fixed absolute truncation error would swamp arbitrarily small Δ.

## Statement

Use an open chain with a known list of distinct nonidentity terms, each a one-site Pauli or a product of two nonidentity Paulis on adjacent sites. Write H and G for two static Hamiltonians on this list, with respective coefficients h and g in [−1,1]. Put $`\Delta=\max_a |h_a-g_a|`$. There is no scalar term. Use the operator norm unless marked 2, where we use the normalized Hilbert–Schmidt norm from

```math
\langle A,B\rangle=2^{-n}\mathrm{Tr}(A^\dagger B),\qquad
\alpha_H(t)B=e^{itH}Be^{-itH}.
```

For a term a choose a site i on its support. Write $`B_r(j)`$ for the radius-r interval about j clipped at the chain ends. Set R = 210 and N = 2R+1. Let $`f_i`$ be the largest absolute difference between H and G predictions of

```math
F_{t,j,Q,P}(H)=\langle P,\alpha_H(t)Q_j\rangle
```

over t in {1,φ}, j in $`B_R(i)`$, single-site Q in {X,Y,Z} and Pauli strings P supported in $`B_R(j)`$. These are entries of the **full** dynamics. Bonds crossing the window boundary stay in the dynamics.

With τ = $`-\varphi^{-24}`$, m = 121393 and K as below, we prove

```math
|h_a-g_a|\le \Delta/16+K f_i,\qquad
K=\frac{3mN\,2^N}{4|\tau|}.
```

In particular a maximally different term has $`f_i`$ ≥ 15Δ/(16K). The whole witness lies within radius 420 of i. These conservative constants certify existence. They give no practical estimate of the smallest window.

[Two-Snapshot Hamiltonian Learning](https://github.com/GoGoKo699/Two-Snapshot-Hamiltonian-Learning/tree/51d81d11e6b2ab4201369543d9d68c6c430d45ea/science) supplies the local probe and product-shot interface. This page proves the deterministic comparison. The [statistical argument](https://github.com/GoGoKo699/Two-Snapshot-Hamiltonian-Learning/blob/main/science/golden_chain.md) converts it to simultaneous recovery. The [diamond-norm theorem](proof.md) alone would pay for an extensive generator and assume global channel data.

## A short response without a short experiment

Choose a one-site Pauli B at i anticommuting with the term $`P_a`$. The signed Pauli $`A=\mathrm{i}P_a B`$ (here i denotes the imaginary unit) selects exactly that coefficient in the linear response. Indeed $`\mathrm{i}[P_a,B]=2A`$ and multiplication by B preserves Pauli orthogonality. This is the [local response test](https://github.com/GoGoKo699/Two-Snapshot-Hamiltonian-Learning/blob/51d81d11e6b2ab4201369543d9d68c6c430d45ea/science/reconstruction.md).

Write D(t) = $`\alpha_H(t)-\alpha_G(t)`$. At commutator order k there are at most $`21^k k!`$ nonzero paths from B. Each step adds at most one site, and at most 3+2·9 terms touch any site. A commutator contributes at most a factor two and telescoping the k scalar factors costs at most kΔ. Thus for x = 42|τ|,

```math
2|\tau|\,|h_a-g_a|
\le \|D(\tau)B\|_2 + E\Delta,\qquad
E=\sum_{k\ge2} k x^k=\frac{x^2(2-x)}{(1-x)^2}.
```

Use the [balanced word](proof.md) with 46368 steps φ and 75025 steps −1. In **application order**, take φ if the current sum is nonpositive, −1 otherwise, exhausting any remainder. Every prefix sum s lies in [−1,φ] and the final sum is τ.

Telescope with G on the already applied prefix and H on the remaining steps. The latter are isometries. A positive letter contributes at most the norm of $`D(\varphi)\alpha_G(s)B`$. At a negative letter use

```math
D(-1)=-\alpha_H(-1)D(1)\alpha_G(-1).
```

Its contribution is the norm of $`D(1)\alpha_G(s-1)B`$. Here s−1 is the **post-step** sum. Every term now has a forward difference applied to an observable evolved for absolute time at most T = 5/3. Only exact model maps enter this identity. No data are inverted or composed.

## How truncation preserves the mismatch factor

Fix a center j and a single-site Pauli there. Restrict H to terms wholly in $`B_r(j)`$, calling the restriction $`H_r`$. Let $`X_r(t)`$ be the evolved Pauli under $`H_r`$ and put $`Y_r=X_r-X_{r-1}`$ with $`X_{-1}`$ = 0. Use superscripts H and G for the two models. For every |t| ≤ T,

```math
\begin{aligned}
\|Y_r^H(t)\| &\le b_r=60^r/r!,\\
\|Y_r^H(t)-Y_r^G(t)\| &\le a_r\Delta,\qquad
a_r=(81r+40)b_r .
\end{aligned}
```

To see this, let $`C_r`$ be i times the commutator with the bonds crossing from $`B_{r-1}`$ to the added sites. Duhamel's formula for r ≥ 1 gives

```math
Y_r^H(t)=\int_0^t
  \alpha_{H_r}(t-u) C_r^H Y_{r-1}^H(u)\,du .
```

New exterior terms commute with $`X_{r-1}`$, except for those crossing bonds. The bonds commute with $`X_{r-2}`$, which explains the difference inside the integral. There are at most two crossing edges, so the bounds on $`C_r`$ and its difference are 36 and 36Δ in induced operator norm.

Iterate over the ordered simplex of volume |t|ʳ/r!. There are r crossings and r+1 isometric propagators with absolute durations summing to |t|, also for negative t. Hence the first bound. In the difference of products a changed crossing costs an extra Δ relative to the bound 36. A changed propagator of duration v costs at most 24(2r+1)|v|Δ by Duhamel, since at most 12(2r+1) strings occur in its interval. The sum gives r+40(2r+1) = 81r+40, including r = 0. This estimate also works for a center at an endpoint.

Let $`U_L`$ be the sum of $`a_r`$ over r greater than L. In particular use

```math
U=U_R=\sum_{r>R}a_r,\qquad
V=\sum_{r>R}(2r+1)b_r,\qquad L_*=40N+U .
```

The tail outside the restricted difference at R has operator norm at most UΔ. Applying Duhamel directly on the radius-R interval bounds every single-site difference by $`L_*\Delta`$. More generally, if the candidates agree on all terms wholly inside $`B_L(j)`$, the single-site difference costs at most $`U_L\Delta`$.

## From one-site outputs to an evolved probe

At either forward time write $`d_j`$ for the maximum of $`\|D(t)Q_j\|_2`$ over the three axes. For j within R of i, project this difference orthogonally onto the strings in $`B_R(j)`$. Its projection has norm at most $`2^N f_i`$ by counting at most $`4^N`$ coordinates. Its orthogonal complement has norm at most UΔ, since the restricted difference lies in the projection and the normalized 2-norm is bounded by the operator norm. Consequently

```math
d_j\le 2^N f_i+U\Delta \quad(j\in B_R(i)),\qquad
d_j\le L_*\Delta \quad(\text{all }j).
```

For an arbitrary observable X on S we claim

```math
\|D(t)X\|_2\le \tfrac32\|X\|\sum_{j\in S} d_j .
```

Indeed let W = exp(−itH)exp(itG). Multiplying on the left and right by unitaries gives ‖D(t)X‖₂ = ‖[W,X]‖₂. Average W over conjugations by the four Pauli choices at each site of S. Only Pauli components equal to identity throughout S survive, so the result commutes with X. The single-site average changes W by at most $`3d_j/4`$ in normalized 2-norm. These averages commute and contract that norm, so their total change costs at most the sum. Taking the commutator costs at most twice the operator norm of X, proving the claim. This averaging is a proof device.

Apply the claim to the radius-R restriction of $`\alpha_G(s)B`$, of operator norm one, and separately to its remaining shells. For every word contribution with the appropriate pre- or post-step sum s this gives

```math
\|D(t)\alpha_G(s)B\|_2
\le \tfrac32\left[N2^N f_i+(NU+L_*V)\Delta\right].
```

Adding the m contributions and the short-response error proves the statement, since

```math
\frac{E+(3m/2)(NU+L_*V)}{2|\tau|}\lt \frac1{16}.
```

For either weighted tail the successive ratio from index 211 onward is at most 60/211. Bounding by the first term times the geometric factor gives U below $`2\times10^{-21}`$ and V below $`5\times10^{-23}`$. The [rational check](../verification/check_window.py) brackets τ and verifies the last inequality. The essential point is that every discarded contribution carries Δ before the final division.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Sources](../references/RELATED_WORK.md)
