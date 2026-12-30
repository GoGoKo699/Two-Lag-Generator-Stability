# Two observation times and the stability of quantum generators

How closely can two autonomous dynamics agree at times 1 and φ = (1+√5)/2 while having different generators? For full channel data with diamond error ε and generator norm at most B, the worst-case diameter of compatible generators is

    Θ(min{B, B²ε}).

The constants are independent of Hilbert-space dimension for B sufficiently large and dissipative part bounded by one. The lower bound already uses Hamiltonian motion on one qubit.

| Error scale | What can the data determine? |
|---|---|
| ε = 0 | The generator is unique. |
| ε much smaller than 1/B | The largest ambiguity scales as B²ε. |
| ε of order 1/B or larger | Ambiguity can be comparable to the entire norm budget. |

The proof interleaves positive and negative mathematical time steps so every partial time stays bounded. Only the two forward observations are supplied. The full-channel bound compares exact candidates. It assumes that the channel data have already been obtained.

## A local alternative for a static chain

Can two widely separated stop times identify all local interactions when the global norm grows with the chain? **Yes.** For distinct one-site and nearest-neighbor Pauli terms with coefficients in [−1,1], a [fixed window](science/window.md) detects a constant fraction of the largest coefficient mismatch at one of the two times. The witness uses a single output qubit. A bound on the difference of two propagation tails keeps the window fixed as the required accuracy increases.

The sister project [Two-Snapshot Hamiltonian Learning](https://github.com/GoGoKo699/Two-Snapshot-Hamiltonian-Learning) supplies the local coefficient test and converts the comparison into a [product-shot protocol](https://github.com/GoGoKo699/Two-Snapshot-Hamiltonian-Learning/blob/main/science/golden_chain.md). It uses O(ε⁻² log(n/δ)) fresh registers for simultaneous error ε and failure probability at most δ at the two calibrated times. The inputs and readouts are trusted. Only the proof uses signed times. The constants are large and this sampling result assumes closed, static dynamics.

## Read the argument

1. [Measuring generator ambiguity](science/model.md)
2. [Balanced interpolation at a short time](science/proof.md)
3. [Two nearly invisible rotation axes](science/axes.md)
4. [A local witness for the largest mismatch on a static chain](science/window.md)

[Learning route and 30 milestones](learning/README.md) · [Sources and scope](references/RELATED_WORK.md) · [Reading guide](llms.txt)

## Reproduce the checks

Run [the original test program](verification/check.py) from the repository root with Python 3.10 or later and the standard library.

~~~sh
python3 -B verification/check.py
python3 -B verification/check_window.py
~~~

The [window test](verification/check_window.py) certifies the bounds on the local comparison by rational arithmetic. The original test checks word counts, prefix excursions, the short residual and the explicit qubit pair at several budgets. It does not numerically optimize over Lindblad generators.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
