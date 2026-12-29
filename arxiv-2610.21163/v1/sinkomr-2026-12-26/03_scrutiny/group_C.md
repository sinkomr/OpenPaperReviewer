# Phase 3: Group C, Phonons, stability and coupling

### C-01: Dynamical stability of the strained films

**Claim (verbatim).** "the calculated phonon dispersion relations of all the considered RuO2 films have no imaginary frequencies, i.e., the epitaxial films are dynamically stable" (Abstract; Sec. V.B; VII)

**Internal evidence.** Figs. 4, 5 and S3 plot energies from 0 upward. Along the plotted path no branch is seen to leave the frame and the lowest mode at R stays well above zero, but a negative branch could not be drawn and only a high-symmetry path is shown. Phonons use a 4x4x6 q grid. Electronic occupations use 0.05 Ry (0.68 eV) Gaussian broadening, 0.06 Ry for the 3 nm film, with flat bands 0.2-0.65 eV below EF. No convergence test is reported.

**Literature.** Ruf et al. [C-001] and Wadehra et al. [C-003] find imaginary modes in strained RuO2 with 20 meV Methfessel-Paxton smearing, about 34 times narrower, but on a coarser 2x2x3 DFPT q grid with Wannier interpolation; Uchida et al. find negative frequencies in a superconducting (110) film [C-002].

**Alternatives.** The absence of imaginary modes may come from the broad smearing, which damps sharp Fermi-surface features in the phonons. The authors' 4x4x6 grid is denser than the earlier ones, so interpolation from coarse grids in that work is another possible source of the difference. Differences of structure or functional are less likely: Ruf and Wadehra also used PBEsol with relaxed out-of-plane spacing. Nothing in the paper separates these.

**Standard practice.** Full-zone minimum frequency against smearing and q grid (P-11, P-12). Needed by the claim.

**Strongest reading.** With the stated settings the authors obtain real frequencies along the plotted paths; physical stability is not shown to be independent of those settings.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Figs. 5 and S3; C-001; C-003
- **Would settle it:** Recompute the minimum phonon frequency over a dense q grid for smearing from 0.68 eV down to about 20 meV.
- **Summary:** Stability is reported along one path, with very broad smearing and no convergence test.

### C-02: Earlier calculations found imaginary modes

**Check.** All three cited works report imaginary or negative phonon frequencies in strained RuO2 [C-001; C-002; C-003]. The check is limited to the three cited works; no exhaustive search for other calculations was made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** All three cited calculations report imaginary modes.

### C-03: Structural optimization as the cure for imaginary modes

**Claim (verbatim).** "such structural optimization calculations are needed to avoid the occurrence of the phonon modes with an imaginary frequency in the strained RuO2 films [18,19,23] and hence to calculate the superconducting properties properly." (Sec. IV, p. 6)

**Internal evidence.** No calculation is shown with an unoptimized structure that has imaginary modes which optimization removes.

**Literature.** Ruf et al. relaxed the out-of-plane constant and internal coordinates of commensurately strained (110) RuO2 and still found some imaginary zone-boundary modes [C-001]. Wadehra et al. relaxed a (100) cell along [100] and found part of the spectrum imaginary [C-003]. So optimization is not sufficient; these cases do not test whether it is necessary.

**Alternatives.** The difference from earlier work may lie in the smearing (0.68 eV against 20 meV), q sampling or pseudopotentials.

**Standard practice.** A one-variable comparison with the earlier setups (P-11).

**Strongest reading.** Relaxing c′ and internal positions is part of the authors' procedure; it is not shown to be what removes the instabilities. The sentence says "needed", not "enough", and no conclusion in Sec. VII rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-001; C-003
- **Would settle it:** Run the authors' relaxed structure with 20 meV smearing and dense grids, with and without relaxation.
- **Summary:** Necessity is asserted without a test; earlier relaxed structures still gave imaginary modes.

### C-04: Softening, coupling and calculated Tc

**Claim (verbatim).** "significantly soften the out-of-plane acoustic phonon mode near the R point in the Brillouin zone, which substantially enhances the electron-phonon coupling (EPC) strength λ and hence the calculated Tc in the RuO2 films" (Abstract; Sec. V.B-C)

**Internal evidence.** Fig. 5 shows the lowest mode at R falling from about 20 meV (bulk) to 10 meV (20 nm) and 15 meV (28 nm), with a new low-energy peak in α²F; λ rises from 0.50 to 0.63-0.95 and ω_log falls (Table V).

**Literature.** Ruf et al. and Uchida et al. independently find [001]-compression softening and enhanced coupling [C-001; C-002]; Ruf's values are larger (λ 0.685 bulk, 1.97 at -4.7% [001] strain).

**Alternatives.** The size of λ depends on unconverged settings; the direction of the trend is shared with independent calculations using different settings.

**Standard practice.** Convergence tests (P-11) are needed for magnitudes, not for the direction.

**Strongest reading.** Within DFT, [001] compression softens zone-boundary modes and raises λ and the calculated Tc.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6; Table V; C-001; C-002
- **Summary:** The direction of the trend is shown and agrees with independent calculations.

### C-05: Softening against strain

**Claim (verbatim).** "this phonon softening is nearly proportional to the compressive strain 𝜖[001]" (Sec. V.B, p. 11)

**Internal evidence.** From Fig. 6, softening divided by strain is 2.8, 3.1, 3.2 and 2.9 meV per % for (110), and 2.5 and 2.8 for (100): proportional within about 15%, bending over above 3.4%.

**Literature.** No outside source needed.

**Alternatives.** None material.

**Standard practice.** A fit with residuals (optional).

**Strongest reading.** Softening grows roughly in proportion to strain over 2.2-4.7%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Ratios in Fig. 6 are constant to about 15%.

### C-06: Near-linear rise with strain

**Claim (verbatim).** "Remarkably, the amount of the phonon softening and the enhanced Tc increase almost linearly with the increasing 𝜖[001]" (Abstract; Sec. VII)

**Internal evidence.** A least-squares line through the four (110) values in Table V gives 1.84 K per %, R² = 0.99, largest residual 0.28 K. The line does not pass through bulk (intercept -2.9 K), and (100) has two points only.

**Literature.** No outside source needed.

**Alternatives.** With other µ* the curvature of Tc(strain) changes, because Eq. (3) is nonlinear in λ.

**Standard practice.** State the range and µ* to which linearity applies.

**Strongest reading.** Softening and calculated Tc rise roughly linearly over the studied (110) strains at µ* = 0.25.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table V; Fig. 6
- **Summary:** Holds approximately over 2.35-4.54% strain at the chosen µ*.

### C-07: Antibonding origin of the softening

**Claim (verbatim).** "This phonon softening can be attributed to the antibonding nature of the Ru 𝑑𝑧 2 -O 𝑝𝑧 states." (Sec. V.B, p. 12)

**Internal evidence.** The argument is that compression raises occupied antibonding states, weakening the Ru-O bond. In Figs. 3 and 6 the flat bands stay below EF, so their occupation does not change; raising an occupied level does not by itself change a bond order. No bonding analysis, charge transfer or force constants are shown.

**Literature.** Uchida et al. link superconductivity to shortening of the Ru-O(2) bond and c-direction soft modes [C-002] without this mechanism.

**Alternatives.** Steric (axial-ratio) effects, as discussed by Ruf et al. [C-001], or Fermi-surface screening changes.

**Standard practice.** COHP or interatomic force constants against strain.

**Strongest reading.** The softening coincides with the band shift; a causal link is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V.B, Figs. 3, 6
- **Would settle it:** Crystal-orbital Hamilton populations and Ru-O force constants for bulk and strained cells.
- **Summary:** A qualitative argument with no bonding analysis; the states stay occupied.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
