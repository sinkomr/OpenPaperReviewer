# Group C: Temperature dependence

### C-01: X Arrhenius activation and literature

**Claim (verbatim).** "the quenching activation energy EQ provides an estimate of the exciton binding energy of (60 ± 10) meV, in agreement with the literature [33, 34]." (Sec. II, p. 4, Eq. 1)

**Internal evidence.** Fig. 3b supports an activation energy of roughly the stated size. On p. 7 the paper's own calculation gives 140 meV and calls it in agreement with [34].

**Literature.** Cervantes-Villanueva et al. [C-001]: 140 meV calculated, 180 meV quoted from experiment. Huang et al. [C-002] studies a MoSe2/CrSBr heterostructure. Gosetti et al. [C-006] quotes a calculated 140 meV.

**Alternatives.** A quenching activation energy can reflect escape to a dark or defect channel and need not equal the binding energy.

**Standard practice.** P-12.

**Severity.** Minor after the defence pass: the paper's own p. 7 gives 140 meV for the bright exciton, and no assignment or statement in the abstract or Sec. III uses 60 meV. Removing the binding-energy reading and the agreement statement corrects it.

**Strongest reading.** The X oscillator strength falls with an activation energy near 60 meV; this is not the reported binding energy of BiI3.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; C-006; paper: p. 7
- **Would settle it:** State which binding energy is supported, or present 60 meV as a quenching activation energy only.
- **Summary:** The cited BiI3 work gives 140 meV (calculated) and quotes 180 meV (measured); the other citation is about MoSe2/CrSBr.

### C-02: A binding energy

**Claim (verbatim).** "The estimated binding energy of A exciton is (120 ± 10) meV, larger than the binding energy of the X exciton." (Sec. II, p. 5)

**Internal evidence.** Read from Fig. 3a: A = 1.06, 0.85, 0.73 at 80, 85, 90 K; the dashed curve is nearly flat near 0.68 there. From 100 to 150 K the curve follows the points, and an Arrhenius slope through it gives about 118 meV. The 80-90 K fall alone corresponds to about 23 meV, so one activation energy does not describe the whole set. The text notes a change of slope near 100 K (p. 5).

**Literature.** None cited.

**Alternatives.** Two quenching channels; transfer from A to the B' state as temperature rises.

**Standard practice.** P-11, P-12.

**Strongest reading.** Above about 100 K, A is quenched with an apparent activation energy of about 120 meV, larger than that found for X. No conclusion elsewhere in the paper rests on the value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** A fit covering all A points (two activation energies, or lower temperatures to fix I0), with parameters and covariance.
- **Summary:** Above 100 K the fit gives a quenching energy near 120 meV; it misses the 80-95 K points, and this activation energy is not shown to be a binding energy.

### C-03: B binding energy

**Claim (verbatim).** "B has a binding energy of (200 ± 10) meV" (Sec. II, p. 5)

**Internal evidence.** Flat to about 120 K then falling; 140-150 K points give roughly 180 meV. The 80 K point lies above the fit.

**Literature.** None.

**Alternatives.** The activation energy may measure a nonradiative channel.

**Standard practice.** P-12.

**Strongest reading.** B quenches above about 130 K with an apparent activation energy of order 0.2 eV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Fit over a wider temperature range with stated parameters.
- **Summary:** The high-temperature fall fits an activation energy of this size, but calling it a binding energy is not shown.

### C-04: C activation upper limit

**Claim (verbatim).** "for C we can only evaluate an upper limit of (50 ± 10) meV." (Sec. II, p. 5)

**Internal evidence.** For Eq. 1, ln[I(T1)/I(T2)] <= (EQ/kB)(1/T1 - 1/T2). With I = 3.57, 2.14, 0.73 at 80, 85, 100 K (read ±0.1) this gives EQ >= 60 ± 8 meV (80-85 K) and >= 55 ± 5 meV (80-100 K). The stated limit, 50 ± 10, is at best marginally compatible and points the wrong way. Above 110 K the C points also lie above the fitted curve.

**Literature.** None.

**Alternatives.** Two activation processes. From 100 to 150 K the slope is lower (about 45 meV), but a slope of Eq. 1 still bounds E_Q from below.

**Standard practice.** P-9, P-11.

**Strongest reading.** C quenches steeply, with an apparent activation energy of at least about 55 meV near 80-100 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a, Eq. 1
- **Would settle it:** Report the fitted values and covariance for C, or a two-channel fit.
- **Summary:** With Eq. 1 the fall of C from 80 to 100 K requires at least about 55-60 meV: the data set a lower limit, not an upper one.

### C-05: B' fit values

**Claim (verbatim).** "Using Eq. 2, we find EA = (50 ± 10) meV and EQ = (133 ± 10) meV for the B’ exciton." (Sec. II, p. 5, Eq. 2)

**Internal evidence.** The rise from 80 to 100 K matches about 50 meV.

**Literature.** Eq. 2 matches the modified Arrhenius form in [C-002].

**Alternatives.** Growing asymmetry of A (phonon sideband) absorbed by an added Gaussian.

**Standard practice.** P-12.

**Strongest reading.** The fitted B' component rises then falls, with the stated activation energies within that model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-002
- **Would settle it:** The supplementary decomposition with free and fixed parameters and its correlations.
- **Summary:** The curve follows the points, but B' is a weak component from a decomposition whose details are in the missing supplement.

### C-06: energy redshift of all peaks

**Check.** All series shift down monotonically.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Summary:** All series shift down monotonically.

### C-07: X Varshni-type parameters

**Check.** Recomputed: these values give 1.99 eV at 300 K as plotted, and 15.2 meV is 176 K. S lacks an uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d, Eq. 3
- **Summary:** Recomputed: these values give 1.99 eV at 300 K as plotted, and 15.2 meV is 176 K. S lacks an uncertainty.

### C-08: B and B' are one state

**Claim (verbatim).** "B and B’ have the same E(0) and their intensity decrease at high temperatures following the same trend, supporting their assignment to the same exciton transition." (Sec. II, p. 6)

**Internal evidence.** Peak energies of B and B' agree within about 7 meV over 90-150 K (Fig. 3c).

**Literature.** None.

**Alternatives.** A phonon sideband of A near the same energy.

**Standard practice.** P-5.

**Strongest reading.** A component at the B energy is consistent with the Spot 1 data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c
- **Would settle it:** Both fits with EQ shared, and the B' decomposition with its energy left free.
- **Summary:** The energies coincide, but their quenching energies differ (200 and 133 meV) and B' comes from a model-dependent decomposition.

### C-09: stronger coupling supports dark origin

**Claim (verbatim).** "the coupling strength for all PL excitons ranges from 2.42 to 2.85, significantly exceeding that of the reflectance X peak, and supporting the dark, namely phonon-assisted, origin of the exciton peaks observed in the PL spectra." (Sec. II, p. 6)

**Internal evidence.** From Fig. 3c,d, 80 to 150 K: X about 2.052 to 2.031 (21 ± 2 meV), C 1.9015 to 1.881 (20.5 ± 1.5), A 27.5, B'/B about 24-30. X is fitted over 5-300 K with the phonon energy free (15.2 meV); the PL peaks over 80-150 K with it fixed at 14 meV, and none of the PL S values has an uncertainty.

**Literature.** None cited for the inference.

**Alternatives.** The difference in S comes partly from fit range and fixed parameter. The same argument would make C and B dark states, which the paper assigns to defects.

**Standard practice.** P-9.

**Strongest reading.** A and B shift somewhat more with temperature than X in this window.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d
- **Would settle it:** Fit X and the PL peaks over the same range with the same phonon energy, with uncertainties; identify phonon replicas directly.
- **Summary:** Over the same 80-150 K window C shifts as much as X (about 20 meV), and a larger shift would not identify phonon-assisted emission.

### C-10: thermally assisted trapping

**Claim (verbatim).** "This thermally assisted trapping naturally explains the gradual appearance of B in the flat region." (Sec. II, pp. 7-8)

**Internal evidence.** Only the B' rise is offered.

**Literature.** None.

**Alternatives.** Thermal population of a higher or different state; lineshape change of A.

**Standard practice.** P-5.

**Strongest reading.** B' grows with temperature; trapping is one possible explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 7-8
- **Would settle it:** Temperature-dependent time-resolved PL showing transfer from A to B'.
- **Summary:** No diffusion or transfer measurement tests the proposed mechanism.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-08, C-09
- Registry changes made in this phase: none
