# Phase 3: Group F, Thickness and higher generations

### F-01: Thickness trend

**Claim (verbatim).** "Increasing the graphene thickness generally extends the low-dispersion momentum range and reduces the characteristic energy excursion, reflecting the role of the extended interlayer kinetic network." (Abstract)

**Internal evidence.** Fig. 4b, c and Fig. S1 show q_turn rising and E_turn falling with N, with the stated local non-monotonicity. The densities and potentials of the N = 4–16 states, and the rule selecting them, are not given, so they were not recomputed.

**Literature.** None needed.

**Alternatives.** Each N has its own potential, so the trend mixes thickness and doping; Fig. 4d addresses one contribution and the paper says it is not unique.

**Standard practice.** List the selected states (P-2).

**Strongest reading.** A trend among the authors' selected states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. S1, Note 4
- **Summary:** Figures show the trend; the densities of the states are not given.

### F-02: Remote boundary

**Check.** Fig. 4d falls from about 22 meV at N = 4 to below 1 meV. The text says this identifies a contributor, not the unique cause. Not recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Note 4
- **Summary:** The sensitivity falls steadily with N, and the paper limits what it infers.

### F-03: Second-generation flat band

**Claim (verbatim).** "The extended self-consistent doping sequence in Supplementary Fig. S2 illustrates a second-generation low-dispersion state (Gen2) associated with a deeper dimer sector, at a transferred density of approximately 1.40 × 1014 cm−2 ." (Summary and discussion, p. 6)

**Internal evidence.** Note 1 integrates charge to 0.18 Å^-1. In Fig. S2 at 12.83 and above, the surface-layer branch is still below E_F at |q| = 0.2 Å^-1, so occupied states lie outside the integration disc. Recomputed with the paper's cutoff, n = 14.0 gives U1 = -1.885 eV and a Gen2 branch 1.8 meV wide over q_y < 0.05, reproducing the paper (outermost Fermi crossing 0.30 Å^-1). With cutoffs 0.24, 0.30, 0.35 and 0.45 the same density gives U1 = -1.24 to -1.23 eV, and at 0.35 the branch is 24 meV wide and 46 meV above E_F. Up to n = 24 the converged model does not reach U1 = -1.88 eV; the narrowest width found is about 12 meV near 18. A second, independently written implementation (Phase 7) gives the same U1 (-1.884 and -1.235 eV), a width of 22 meV at 14 and 12 meV, 19 meV above E_F, at 18.

**Literature.** None needed.

**Alternatives.** A k·p model loses accuracy far from K, but that does not justify leaving occupied states out of the charge sum.

**Standard practice.** Cutoff convergence is basic (P-27).

**Strongest reading.** The fixed-potential model can cancel Gen2 curvature (F-04). The self-consistent Gen2 state at 1.40×10^14 cm^-2 is not established. A weaker narrowing of the Gen2 branch (about 12 meV near 1.8×10^14 cm^-2) survives in the converged model. The 4.73 state is unaffected (cutoff changes it by about 0.005 eV).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Note 1 (cutoff 0.18 Å^-1), Fig. S2 (bands occupied beyond 0.2 Å^-1)
- **Would settle it:** Repeat the self-consistency with a cutoff that encloses every Fermi crossing and show convergence.
- **Summary:** The state depends on a momentum cutoff that does not contain the occupied states.

### F-04: Higher generations in the ideal model

**Check.** A numerical check of the γ0–γ1 model with N = 17 finds zero quadratic curvature for the second and third dimer branches at V = 1.103 and 2.206 eV, as Eq. S20 gives. The text limits this to local curvature in the ideal model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Note 5
- **Summary:** Numerical check gives zero curvature at 1.103 and 2.206 eV.

## Group F summary

- Verdicts: 3 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
