# Learning route · Two observation times and the stability of quantum generators

## From the source to the problem

Michael A. Nielsen and Isaac L. Chuang, [*Quantum Computation and Quantum Information*](https://assets.cambridge.org/97811070/02173/toc/9781107002173_toc.pdf), 10th anniversary edition.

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

**M28 · Where does saturation occur?** Compare the small-angle law with the full norm cap. [Two nearly invisible rotation axes](../science/axes.md)

**M29 · Can a larger system avoid the example?** Embed the qubit in a common direct sum. [Two nearly invisible rotation axes](../science/axes.md)

**M30 · What has been estimated?** Distinguish compatible diameter from tomography or efficient inference. [Two nearly invisible rotation axes](../science/axes.md)

[Overview](../README.md) · [Research sources](../references/RELATED_WORK.md) · [Finite checks](../verification/check.py)
