# Learning route · Two observation times and the stability of quantum generators

## From the source to the problem

For the connection with [Two-Snapshot Hamiltonian Learning](https://github.com/GoGoKo699/Two-Snapshot-Hamiltonian-Learning), use Ángel Rivas and Susana F. Huelga, [*Open Quantum Systems. An Introduction*](https://arxiv.org/pdf/1104.5242v2), manuscript v2 (2012). Sections 2.1–2.2 give induced norms and exponentials. Apply §3 to move a state evolution onto a measured observable. Section 4.4 separates a linear inverse from a physical reverse process. Section 5.2 explains the generator decomposition used in the full-channel problem.

**Try a boundary bond.** Start from a Pauli X on site one and let H = h Z ⊗ X. The derivative of the observable is −2h Y ⊗ X at zero. Restricting H to site one gives derivative zero. The first added shell must therefore include this crossing, with a change proportional to the coefficient difference. [Follow the successive restrictions](../science/window.md#how-truncation-preserves-the-mismatch-factor) and then see why every negative step is handled inside an exact model.

**Further reading on channel distance.** Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition.

Use §§8.4.1–8.4.2 to distinguish a master equation from a reconstructed channel. Section 9.2.1 gives trace distance on states. In this problem an inert reference is allowed and we use the full norm without the half factor. For a Pauli Hamiltonian with energy gap 2π the first observation erases a whole rotation. Tracking the second observation and a nearby axis reveals why the inverse problem still has a cost.

## Thirty milestones

The channel metric and inverse bound set up the two complementary uses of Fibonacci times. The first 10 build the background. The remaining 20 develop the argument. Read each step after the one above it. The links give the derivations and any additional dependencies.

### Background and preliminaries

**M01 · What is stationary here?** Keep one generator at both observation times. [Measuring generator ambiguity](../science/model.md)

**M02 · What is measured?** Assume full channels in fixed coordinates. [Measuring generator ambiguity](../science/model.md)

**M03 · Which errors count?** Amplify the trace norm by an inert reference. [Measuring generator ambiguity](../science/model.md)

**M04 · How do errors compose?** Use the induced norm to bound products. [Measuring generator ambiguity](../science/model.md)

**M05 · What is compatible?** Place both predictions in the same observation balls. [Measuring generator ambiguity](../science/model.md)

**M06 · How do two candidates force uncertainty?** Use midpoint data and a triangle inequality. [Measuring generator ambiguity](../science/model.md)

**M07 · Why bound dissipation separately?** Distinguish reversible motion from contraction. [Measuring generator ambiguity](../science/model.md)

**M08 · Is the inverse physical?** Separate an invertible matrix from a positive channel. [Measuring generator ambiguity](../science/model.md)

**M09 · How does the interaction picture help?** Remove large Hamiltonian rotations by isometries. [Measuring generator ambiguity](../science/model.md)

**M10 · How stable is one inverse step?** Bound two exact inverse maps on either side of the error. [Measuring generator ambiguity](../science/model.md)

### Narrative and innovation

**M11 · How do irrational lags combine?** Take an integer signed combination. [Balanced interpolation at a short time](../science/proof.md)

**M12 · Which integers work?** Verify the Fibonacci residual by recurrence. [Balanced interpolation at a short time](../science/proof.md)

**M13 · What short time is needed?** Compare the time scale to the generator norm. [Balanced interpolation at a short time](../science/proof.md)

**M14 · How long is the interpolation word?** Count positive and negative steps. [Balanced interpolation at a short time](../science/proof.md)

**M15 · Why interleave the signs?** Prevent a long excursion into reverse time. [Balanced interpolation at a short time](../science/proof.md)

**M16 · How are suffixes bounded?** Subtract each prefix from the final time. [Balanced interpolation at a short time](../science/proof.md)

**M17 · What cancels in a product?** Use commutation within each candidate. [Balanced interpolation at a short time](../science/proof.md)

**M18 · Which factors survive telescoping?** Isolate a single observation difference. [Balanced interpolation at a short time](../science/proof.md)

**M19 · Can noisy matrices be multiplied directly?** Identify where exact evolution was essential. [Balanced interpolation at a short time](../science/proof.md)

**M20 · Which logarithm is unambiguous?** Stay in a uniform series neighborhood of identity. [Balanced interpolation at a short time](../science/proof.md)

**M21 · What does the inverse time cost?** Relate logarithmic sensitivity to B²ε. [Balanced interpolation at a short time](../science/proof.md)

**M22 · What witnesses sharpness?** Choose a separate convergent below the norm budget. [Two nearly invisible rotation axes](../science/axes.md)

**M23 · Why is the first sample uninformative?** Reduce each unitary to a common scalar. [Two nearly invisible rotation axes](../science/axes.md)

**M24 · How does the second sample respond?** Isolate the small sine coefficient. [Two nearly invisible rotation axes](../science/axes.md)

**M25 · Why vary the axes?** Produce arbitrarily small continuous changes. [Two nearly invisible rotation axes](../science/axes.md)

**M26 · How large is a commutator?** Test an extremal matrix unit and center the spectrum. [Two nearly invisible rotation axes](../science/axes.md)

**M27 · What axis gap is allowed?** Match the channel error budget at both observations. [Two nearly invisible rotation axes](../science/axes.md)

**M28 · Where does saturation occur?** Compare the small-angle law with the full norm cap. Embed the qubit by a common direct sum and check why the example survives. [Two nearly invisible rotation axes](../science/axes.md)

**M29 · Which local errors survive interpolation?** Reuse M15–M19 in application order. Identify the post-step sum and expand across the two boundary bonds. Explain why telescoping the shells retains the mismatch factor. [Local proof](../science/window.md)

**M30 · What has been estimated?** Use M29 and Pauli averaging to extract one measurable entry. Contrast the local coefficient guarantee with the full-channel diameter from M21 and M28. Explain why only the static chain result here leads to a shot count. [Window to observable](../science/window.md#from-one-site-outputs-to-an-evolved-probe)

[Overview](../README.md) · [Research sources](../references/RELATED_WORK.md) · [Finite checks](../verification/check.py)
