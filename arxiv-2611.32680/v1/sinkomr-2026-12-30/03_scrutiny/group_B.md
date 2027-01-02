# Group B: Rung parity and the RMI crossover

### B-01: Rung parity rises with V∥

**Claim (verbatim).** "For this parameter range, we observe an increase of the rung parity from R ≃ 0.5 to R ≃ 0.75" (p. 2-3, Fig. 2(b))

**Internal evidence.** Read from Fig. 2(b) (±0.01): R = 0.47-0.51 for V∥ = 5-10 Er and 0.68-0.79 (mean about 0.74) for V∥ ≥ 20 Er, with statistical errors of about 0.035. The rise is many times the error.

**Literature.** Ref. [20] [C-001] predicts an SF-to-RMI transition with growing rung coupling at half filling.

**Alternatives.** Post-selection on 9-12 atoms fixes the filling, so a filling change does not produce the rise. Imaging fidelity changing with V∥ is unlikely to matter because imaging uses a separate deep lattice.

**Standard practice.** The number of runs per point and the rungs included in R are not stated (P-1). Optional here.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Summary:** Fig. 2(b) shows R rising from about 0.47-0.51 at 5-10 Er to about 0.68-0.79 above 20 Er.

### B-02: Crossover from superfluid towards RMI

**Claim (verbatim).** "indicating a transition from a superfluid regime towards the RMI phase" (p. 3, Fig. 2(b))

**Internal evidence.** The DMRG band reproduces the plateau. At V∥ of about 8-12 Er the data (0.50-0.59) lie below the band (0.55-0.66), so the agreement is quantitative only at large V∥. The text calls the change a crossover, not a sharp transition.

**Literature.** [20] [C-001] supports the phase at finite U. It treats ground states; the finite-temperature band is new to this paper.

**Alternatives.** A classical 'one atom per rung' arrangement would also give high R. Parity imaging does not test rung coherence; the dependence on J⊥ (Fig. 2c) and the theory make the RMI reading the natural one.

**Standard practice.** A coherence measurement across rungs would be an independent line of evidence (P-8); optional for a claim worded 'towards'.

**Strongest reading.** As written: a finite-temperature crossover towards RMI-like rung filling.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); paper: Fig. 2(c); C-001
- **Summary:** The rise in R matches the direction and approximate size of the predicted crossover; the text words it as a finite-temperature crossover.

### B-03: Temperature inferred from the parity

**Claim (verbatim).** "we infer a temperature kB T ≈ 12(2)J∥ , corresponding to the centre of the uncertainty band in Fig. 2(b)" (p. 3)

**Internal evidence.** The band is computed for β = 30/Er and 40/Er (Sec. B I), that is kBT = 13.5 J∥ and 10.1 J∥. '12(2)' is the midpoint and about the half-width of those two chosen values; no fit or goodness measure is shown. Fig. S2(a) fits the density of the 8-atom data at J⊥/J∥ = 27 and returns T/J∥ = 7.9(2). The two differ by 4 J∥, about twice the quoted error, and the text does not mention it. The same parity data are then said to agree with theory because of finite temperature, so Fig. 2(b) does not test that temperature independently.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** The two numbers may differ because the fit uses isolated rungs (J∥ → 0), a different post-selection, or a different day's data. The paper does not say which is right.

**Standard practice.** A temperature should come from a stated fit with its uncertainty, and independent estimates should be compared (P-4, P-10).

**Defence (Phase 7).** Both 7.9 and 12 J∥ lie below the 27 J∥ gap, the only conclusion drawn from T (p. 3), and the text gives 12(2) openly as the band centre. A corrected range leaves every conclusion standing.

**Strongest reading.** Theory curves for kBT of about 10-13.5 J∥ are compatible with the large-V∥ parity; the temperature is of order 10 J∥, with estimates from 7.9 to 12.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b); paper: Fig. S2(a); paper: Sec. B I
- **Would settle it:** A fit of T to Fig. 2(b,c) with uncertainty, and the fitted T of every atom-number set in Fig. S2(b).
- **Summary:** The value is the centre of a chosen band, not a fit; the paper's own density fit at J⊥/J∥ = 27 gives 7.9(2).

### B-04: Parity falls with V⊥, agreeing with theory

**Claim (verbatim).** "We observe a reduction of the rung parity from R ≃ 0.75 to R ≃ 0.5 [Fig. 2(c)], again in agreement with the finite temperature numerical calculations." (p. 3, Fig. 2(c))

**Internal evidence.** Read from Fig. 2(c) (±0.01): R falls from 0.75 at 5 Er to about 0.53 beyond 15 Er. At 8, 11 and 14 Er the points are about 0.71, 0.625 and 0.65, against upper band edges of about 0.645, 0.57 and 0.545, with error bars of 0.02-0.035.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Extra scatter between data sets larger than the statistical bars, or a lower temperature at these depths, could explain the excursions.

**Standard practice.** Agreement should be quantified, for example with a chi-square (P-4). Optional for the conclusion.

**Strongest reading.** R falls from about 0.75 to about 0.5 and follows the numerical trend, with excursions at intermediate V⊥.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** A residual analysis including run-to-run scatter.
- **Summary:** The fall is clear; points at 8, 11 and 14 Er lie about 3, 1.7 and 3 error bars above the band.

### B-05: Why the parity saturates at large V⊥

**Claim (verbatim).** "Here, the interaction energy becomes too large for the system to enter a superfluid phase state at our finite temperatures, while the density remains too low for the formation of a conventional Mott insulator." (p. 3)

**Internal evidence.** Only V⊥ is varied, which changes J⊥ strongly and U weakly (548 to 754 Hz between V⊥ = 5 and 13 Er in Table I). J⊥ falls to 20 Hz at 13 Er, while kBT is about 60 Hz.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Ordinary explanation: once kBT exceeds J⊥ the two sites of a rung are no longer correlated and R tends to its uncorrelated value near 0.5 at quarter-to-half filling. No calculation in the paper separates this from the stated mechanism.

**Standard practice.** A mechanism claim needs a calculation or a scan that varies the stated cause (P-4).

**Strongest reading.** At large V⊥ the parity is near 0.5 and shows neither an RMI nor a unit-filled Mott signature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; paper: Sec. II, III
- **Would settle it:** Finite-temperature numerics with U varied at fixed J⊥ and T.
- **Summary:** No evidence isolates interaction energy; kBT far above J⊥ at large V⊥ already gives uncorrelated rungs.

### B-06: Parity at high atom number

**Check.** Fig. 2(d): R falls monotonically above about 12 atoms to 0.1-0.2 at 26 atoms for all three J⊥/J∥. 'Consistent with' is the right strength.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)
- **Summary:** R falls to about 0.1-0.2 at 26 atoms, as expected towards two atoms per rung.

### B-07: Optimal atom number

**Check.** Fig. 2(d) shows maxima near 11 atoms (R = 0.70, 0.68, 0.54). The selection rule is disclosed. Selecting on the atom number that maximizes R should be remembered when reading the absolute values in Fig. 2(b,c).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(d)
- **Summary:** The maxima of all three curves lie at 9-12 atoms.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
