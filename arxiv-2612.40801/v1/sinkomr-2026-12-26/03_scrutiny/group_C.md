# Group C: momentum-folding model

### C-01: model links landscape to dispersion

**Claim (verbatim).** "A momentum-folding model links the measured resonance landscape to the underlying photonic dispersion" (Abstract)

**Internal evidence.** Fig. 3d and 3e share the fan-like cluster near 0° and some flat branches. The paper shows them side by side: no overlay, assignment table or residuals. Reviewer's overlay of panel d on panel e (same axes): between 22° and 38° three strong measured lines at a/λ ≈ 0.650, 0.644 and 0.638 (±0.003) face one TE and one TM calculated branch (about 0.647, 0.656), and the measured line near 0.682 has none. Many calculated branches have no measured partner. The model is computed at k_inc = 0, which the text states, although NA = 0.40 spans |k_inc| up to about 0.26 in units of 2π/a.

**Literature.** The correspondence relation is from ref. 9 [C-001, abstract only]; momentum-folding by moiré vectors has been seen experimentally [C-002].

**Alternatives.** With many calculated branches, some coincide with data by chance; the trend (branches fanning from 0°) carries the information.

**Standard practice.** Data overlaid on the model with a branch assignment (P-11).

**Strongest reading.** The twist dependence of the main dispersive cluster and some weakly dispersive branches agree qualitatively with momentum folding.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; C-001
- **Would settle it:** Pupil-averaged branches overlaid on the data, with assignments and a stated tolerance.
- **Summary:** Qualitative agreement for the main cluster; several strong measured lines have no matching calculated branch.

### C-02: Fig. 3d reproduces principal features

**Claim (verbatim).** "The calculated resonance map (Fig. 3d) reproduces several principal features of the experimental twist angle landscape (Fig. 3e), including the X-shaped cluster of resonances" (p. 11)

**Internal evidence.** The X cluster and weakly dispersive branches near 0.605 and 0.65 are recognisable. Other flat lines do not match one to one (C-01). The same paragraph names two features the first shell misses.

**Literature.** As C-01.

**Alternatives.** As C-01.

**Standard practice.** Overlay with stated tolerance (P-11).

**Strongest reading.** By eye, the model reproduces the fan-like trend from 0° and some flat branches.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e, p. 11
- **Would settle it:** An overlay with positions compared branch by branch.
- **Summary:** The fan from 0° and some flat branches agree by eye; other lines are not matched.

### C-03: radial approximation

**Claim (verbatim).** "This approximation retains the experimentally relevant radial evolution of the sampled momentum while neglecting residual azimuthal anisotropy." (SI S13.5)

**Internal evidence.** Asserted. Reviewer's check with an empty-lattice guided-mode model of the paper's equivalent slab (no gaps): sampling the Γ–M–K–Γ path at the same |k|, as S13.5 describes, moves branches by up to about 0.02 in a/λ from the exact-vector values and removes some (second shell, 15°: exact 0.551, 0.559, 0.563, 0.604, 0.609, 0.615; radial 0.571, 0.583, within 0.55–0.62). Overlaid on the paper's Figs. 3d and 4b, the exact-vector curves follow the published ones to within about 0.003; the radial curves do not. Fig. 3b also draws the trajectory inside the irreducible zone, off the path. The published maps therefore appear to use the exact vectors, and the SI text does not describe them.

**Literature.** Ref. 9's relation is used with the vector momentum (Eq. S1) [C-001].

**Alternatives.** The authors' implementation may differ from the reviewer's reading of the text; the code was not available.

**Standard practice.** Describe the calculation that made the figures (P-10).

**Strongest reading.** The plotted maps agree with Eq. S1; the approximation as written would not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI S13.5, Figs. 3b, 3d, 4b
- **Would settle it:** The code, or a corrected S13.5.
- **Summary:** The described approximation would distort branches, but Figs. 3d and 4b match exact-vector sampling, so the SI description needs correcting.

### C-04: tunable momentum coupler

**Claim (verbatim).** "showing that the moiré superlattice acts as a continuously tunable momentum coupler." (Abstract)

**Internal evidence.** Branches that move continuously with θ and recur every 60° (Figs. 2d, S12) are what a moiré wavevector of length (4/√3) sin(θ/2) in 2π/a produces.

**Literature.** Established theory [C-001] and discrete-angle experiment [C-002].

**Alternatives.** No ordinary mechanism gives lattice-symmetric, twist-dependent dispersion.

**Standard practice.** Adequate for an effect already established at discrete angles.

**Strongest reading.** As written, independent of the accuracy of the particular calculation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2d, S12; C-001; C-002
- **Summary:** Continuous twist-dependent branches match an established mechanism.

### C-05: full-wave cross-check

**Claim (verbatim).** "The quantity reported in this cross-check is the polarization-averaged total reflectance … used to compare resonance positions and the overall momentum-dependent structure" (SI S13.8)

**Internal evidence.** Fig. S19 is not set against the data or the folding model anywhere. At NA 0.4 its strongest feature near 30° turns at a/λ ≈ 0.62, and no counterpart of the measured 0.555–0.59 arcs stands out. The basis keeps |m|,|n| ≤ 1 (9 vectors per layer); in the paper's labelling four of the six second-shell index pairs, such as (2,−1), involve a component of 2 and, if applied to single-layer vectors, are outside it. No convergence test is given.

**Literature.** None needed.

**Alternatives.** Differences from data may come from truncation or the cross-polarized detection.

**Standard practice.** Convergence with basis size and an explicit comparison (P-10).

**Strongest reading.** It shows that finite NA adds structure.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI S13.8, Fig. S19
- **Would settle it:** A converged calculation overlaid on the data.
- **Summary:** No comparison or convergence test is shown.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
