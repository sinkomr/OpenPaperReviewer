# Phase 3: Group F: First-principles results

### F-01: dynamical stability

**Claim (verbatim).** "predict a dynamically stable body-centered cubic phase" (Abstract; Fig. 9a)

**Internal evidence.** Fig. 9a shows no visible imaginary branches. The q-mesh used for force constants is not stated, the model is one 20-atom ordering, harmonic, 0 K.

**Literature.** No source needed.

**Alternatives.** Coarse q-sampling can hide instabilities between sampled points; other SQS orderings.

**Standard practice.** State q-mesh and size convergence (P-15).

**Strongest reading.** The computed cell is harmonically stable, which is what 'predict' says.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 9a
- **Summary:** The calculation as shown has no imaginary modes.

### F-02: lattice parameter agreement

**Claim (verbatim).** "The optimized equilibrium lattice parameter is also in excellent agreement with the experimentally determined value" (p.12; Abstract)

**Internal evidence.** The computed lattice parameter is given nowhere in the paper.

**Literature.** None.

**Alternatives.** —

**Standard practice.** Give the number (P-9).

**Strongest reading.** No comparison can be checked.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4 and p.12
- **Would settle it:** The relaxed cell volume.
- **Summary:** The computed value is missing.

### F-03: Ti, Ta states at EF

**Check.** Fig. 9b shows finite Ti (≈1.5 /eV) and Ta (≈1.0 /eV) partial DOS at EF. "Substantial" is met, though Nb is about as large as Ta. DOS normalization is not stated (see F-04).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both elements contribute visibly at EF.

### F-04: Ti and Ta dominate

**Claim (verbatim).** "The electronic states near EF are dominated by transition-metal d orbitals, with Ti and Ta contributing the largest spectral weight" (p.14; Fig. 9b)

**Internal evidence.** At EF, read from Fig. 9b: Ti ≈1.5, Ta ≈1.0, Nb ≈0.9, Hf ≈0.75 /eV. Ta and Nb are equal within reading. The partials sum to about 4.2 against a total of 3.7, so the normalization (per atom or per element) is not what a reader would assume.

**Literature.** None.

**Alternatives.** Per-atom rather than per-element normalization.

**Standard practice.** State normalization (P-15).

**Strongest reading.** Ti has the largest partial DOS as plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9b
- **Would settle it:** Partial DOS with stated normalization.
- **Summary:** Ta does not exceed Nb in the figure.

### F-05: multiband pockets

**Claim (verbatim).** "giving rise to several electron and hole pockets and indicating an intrinsically multiband electronic structure." (p.14; Fig. 9c)

**Internal evidence.** Fig. 9c shows many bands crossing EF. A 20-atom supercell folds bands, so their number and apparent pockets reflect the cell, and k is not a good quantum number in the random alloy.

**Literature.** None.

**Alternatives.** Zone folding.

**Standard practice.** Unfolded spectral function (P-15).

**Strongest reading.** Several d orbitals of all four elements contribute at EF.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9c; p.3
- **Would settle it:** Band unfolding or CPA Bloch spectral function.
- **Summary:** Band counting in a supercell does not establish pockets of the alloy.

### F-06: pronounced distortion 0.086 Å

**Claim (verbatim).** "our results quantify a pronounced disorder-induced local lattice distortion (∆d = 0.086 Å)" (Abstract; Eq. 21; Fig. 8)

**Internal evidence.** Fig. 8c,d show a spread of 1NN distances of a few percent. Eq. 21 as printed, (1/N)√Σ with reduced coordinates, is dimensionless and shrinks as 1/√N; the usual definition averages |Δr| per atom, so the formula does not show how 0.086 Å was obtained. In the paper's own Fig. 8b, several refractory alloys sit at 0.16–0.20 Å, about twice this value, so "pronounced" is not supported by the comparison.

**Literature.** [70], [71] not opened.

**Alternatives.** Sensitivity to the SQS ordering.

**Standard practice.** Correct formula; average over several SQS (P-3).

**Strongest reading.** The computed cell has a modest mean displacement of order 0.09 Å.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 21; Fig. 8b
- **Would settle it:** The displacement script or corrected formula, and a measured PDF or EXAFS Debye–Waller width.
- **Summary:** A value is computed, but it is modest among the paper's own comparisons and the formula is wrong.

### F-07: linear δ–Δd

**Claim (verbatim).** "Figure 8 (b) shows a linear dependence of the δ and ∆d." (p.11; Fig. 8b)

**Internal evidence.** In Fig. 8b the points for this alloy and NbTiV (≈0.085 Å, δ ≈ 4.3–4.4) lie well above the straight line (≈2 there), CoCrFeMnNi too; the line has no stated fit or correlation coefficient.

**Literature.** None.

**Alternatives.** Different methods for Δd and δ in the compiled values.

**Standard practice.** State fit and residuals (P-4).

**Strongest reading.** Larger δ tends to go with larger Δd, with large scatter.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8b
- **Summary:** The plotted points do not follow a line.

### F-08: pair distortions

**Check.** Median distances in Fig. 8d over the 2.880 Å reference give Hf–Hf ≈3.5 %, Hf–Ti ≈3.1 %, Hf–Ta ≈2.4 %. Ti–Ti is about 0.6–0.9 %; its wording as a second "maximum" is garbled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Values agree with the box plot.

### F-09: bond lengths in Fig. 8e,f

**Claim (verbatim).** "the shortest and longest first nearest neighbor bond lengths for Nb-Nb and Ta-Ta pairs in SQS supercell is shown in Figure 8 (e-f)." (p.12; Fig. 8e,f)

**Internal evidence.** Fig. 8d whiskers: Nb–Nb 2.738–2.967 Å, Ta–Ta 2.815–2.934 Å, Ta–Ta median 2.880 Å. Fig. 8f gives Ta–Ta shortest 2.795 (below the whisker minimum) and longest 2.854 (below the median). Fig. 8e gives Nb–Nb shortest 2.813, above the 2.738 minimum.

**Literature.** None.

**Alternatives.** The panels may show one atom's neighbourhood; then they are not the shortest and longest in the cell, and 2.795 still falls outside the box plot.

**Standard practice.** Reconcile panels (P-2).

**Strongest reading.** The panels show example bonds.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8d-f
- **Summary:** Fig. 8e,f disagree with Fig. 8d.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-06
- Registry changes made in this phase: none
