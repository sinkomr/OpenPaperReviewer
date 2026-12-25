# Phase 3: Group F: Polarized neutrons

### F-01: even-l FR tests ferroic multipoles

**Check.** Cr sites at z = 0, 1/2 give phase exp(iπl) = 1 for even l, so antiparallel spherical moments cancel and the m = 3 term survives. An applied 0.5 T also induces a small uniform moment at even l; a rough estimate (Zeeman 29 µeV per µB against exchange of tens of meV) gives order 10⁻³ µB, far below the anisotropic signal. This estimate is the reviewer's assumption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Summary:** Symmetry argument holds; field-induced moment estimated to be negligible.

### F-02: FR deviates from 1

**Check.** Fig. 5a inset: values from about 0.66 ± 0.1 to 1.29, the lowest more than 3σ from 1. Number of reflections and chi-square are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** Visible deviations exceed error bars.

### F-03: C43 agrees with theory

**Claim (verbatim).** "The magnitude of Q43 is refined to be 0.21(6), in good agreement with 0.25 from the theoretical SD decomposed into multipoles in the same manner" (p. 8; Methods p. 25)

**Internal evidence.** |0.21 − 0.25| = 0.04 = 0.7σ. The experimental C43 is a refinement coefficient with a Slater radial function (Z = 6.5); the theoretical value is a fit at fixed r = 0.37 Å with its sign reversed for the opposite domain. The theoretical C00 is not given, so the common normalisation cannot be checked.

**Literature.** Not applicable.

**Alternatives.** With σ = 0.06 the data are compatible with theory values from about 0.1 to 0.33.

**Standard practice.** Comparisons normalise by the monopole or compare refined coefficients of simulated structure factors (P-6).

**Strongest reading.** The measured and calculated C43 have compatible size within a 30 % uncertainty, subject to the normalisation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 7, 25
- **Would settle it:** Simulate flipping ratios from the DFT spin density and refine them with the same model.
- **Summary:** Numerically within 1σ, but equivalence of the two normalisations is not shown.

### F-04: ferroic magnetic multipoles

**Claim (verbatim).** "Its coexistence with antiferroic magnetic dipoles induces ferroic magnetic multipoles, as probed by polarized neutron diffraction." (Abstract; Fig. 5)

**Internal evidence.** R_FR falls from 3.48 % to 2.13 % when C20, C40 and C43 are added; even-l points move onto the unit line (Fig. 5b); C43 = 0.21(6), 3.5σ. A single-reflection check of the domain sign is consistent. Unpolarized data give the collinear structure (SI).

**Literature.** A near-simultaneous MnF2 study reports the analogous rank-5 multipole [C-004].

**Alternatives.** Extinction and multiple scattering are corrected with parameters from D9 (p. 23); induced moment is small (F-01); nuclear errors would not by symmetry give flipping asymmetry without magnetic amplitude.

**Standard practice.** Report N, chi-square, and the fit with C43 alone (P-7).

**Strongest reading.** Even-l flipping ratios require an anisotropic ferroic spin-density component consistent with Q43.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, p. 25; C-004
- **Summary:** Even-l deviations plus improved refinement support a ferroic anisotropic component at 3.5σ.

### F-05: complete domain imbalance

**Claim (verbatim).** "the single crystal exhibited a naturally complete altermagnetic domain imbalance" (Methods p. 24)

**Internal evidence.** To leading order the flipping ratio fixes the product of the domain contrast (2f−1) and the ordered moment. The paper's example (FR(011) = 2.43 against 2.38 for f = 1) assumes its refined magnitude. C00 = 2.02(4); if C00 is the moment in µB (an assumption; units are not stated), it is well below the 3.2(4) µB/Cr refined by polarized neutrons at 25 K [C-005]. A 300 K moment of 2.4–3.3 µB would give contrast 0.6–0.84, f ≈ 0.81–0.92. No independent moment from D9 is quoted in v1's main text, and no refined f with uncertainty.

**Literature.** Singh et al. give 3.2(4) µB at 25 K, TN = 733 K [C-005].

**Alternatives.** Partial imbalance with a larger moment.

**Standard practice.** Fix the moment from unpolarized data, or refine f jointly and report the correlation; field cooling to set domains (P-10) [C-004].

**Strongest reading.** One domain predominates; how completely is not established in the material seen.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 24; C-005
- **Would settle it:** The D9 ordered moment with its uncertainty and a joint refinement of f.
- **Summary:** Flipping ratios fix domain contrast times moment; the independent moment needed is not given.

### F-06: Ising model favours one domain

**Check.** The two time-reversal domains are degenerate without a conjugate field. Domain walls cost energy, but nothing shown makes a second-order transition produce one domain in a 183 mg crystal; no bias field or cooling history is described.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 24
- **Would settle it:** Repeat after thermal cycling above TN with and without field.
- **Summary:** Degenerate domains do not by themselves select a single-domain state.

### F-07: easy-plane six-state Potts, first order

**Claim (verbatim).** "This model exhibits a first-order phase transition at TN , leading to phase coexistence, as directly imaged in MnTe [48]." (Methods p. 25)

**Internal evidence.** Asserted. Three in-plane axes times two antiphase states have a hexagonal (clock-type) symmetry, not the permutation symmetry of a six-state Potts model.

**Literature.** For the 3D XY model with q-fold clock anisotropy, the anisotropy is dangerously irrelevant for q ≥ 4, so the transition is continuous XY [C-006]. The cited imaging study reports controllable domains and vortices; its abstract does not report a first-order transition [C-007].

**Alternatives.** Coexisting domains arise at continuous transitions too (nucleation of degenerate states). Magnetoelastic coupling could make a particular compound's transition first order; the paper argues from the Potts symmetry, not from this.

**Standard practice.** Not applicable.

**Strongest reading.** MnTe has several degenerate domain states, which can coexist.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007
- **Would settle it:** Remove the Potts/first-order statement or support it with thermodynamic data.
- **Summary:** Hexagonal easy-plane anisotropy is a six-fold clock term, whose minimal 3D model has a continuous transition, not six-state Potts first order.

## Group F summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-04
- Registry changes made in this phase: none
