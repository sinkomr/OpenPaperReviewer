# Phase 3: Group A, Background and methods

### A-01: Little studied as an optical material

**Check.** The paper cites optical studies by reactive evaporation and pulsed laser deposition [24]–[26] and ion-beam-assisted work [27]. The statement is relative and modest. No search of the whole literature was made.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The paper lists the prior optical work it knows of; no contrary body of work was found in this run.

### A-02: Literature gap and index

**Claim (verbatim).** "It combines a wide optical band gap of approximately 5.3 to 5.8 eV with a relatively high refractive index of n ≈ 2.0 in the near-UV" (§1, p. 2)

**Internal evidence.** The paper's own Cody–Lorentz gaps are 4.86–5.21 eV and E04 is 5.16–5.51 eV (Table 2), all below the quoted 5.3–5.8 eV except part of the E04 range. n at 257 nm is 1.97–2.31, consistent with n ≈ 2.0 in order of magnitude.

**Literature.** [24]–[26] have no open copy and no abstract on OpenAlex [C-001, C-002, C-003].

**Alternatives.** Different gap definitions (Tauc, Cody–Lorentz, E04) differ by several tenths of an eV; this would reconcile the numbers but the paper does not say so.

**Standard practice.** A careful paper states how its gap compares with the literature value it quotes (P-7).

**Strongest reading.** Literature reports wide gaps for Gd2O3; this run could not check the range.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 2; C-001; C-002; C-003
- **Would settle it:** The text of [24]–[26], and a statement of which gap definition each used, compared with the Cody–Lorentz Eg of Table 2.
- **Summary:** The quoted 5.3–5.8 eV sits above every gap the paper measures (4.86–5.21 eV), and the difference is not discussed.

### A-03: Tooling-factor effect on mass

**Claim (verbatim).** "the tooling factor was adjusted between deposition groups (110 for S1–S3, 116 for S4–S6, and 113 for the remaining runs), which changes the deposited mass by up to about 3% between the groups." (§2.1, p. 3)

**Internal evidence.** At the same crystal reading the deposited mass scales as 1/tooling: 116/110 = 1.055, 116/113 = 1.027, 113/110 = 1.027. The statement holds against the 113 group only.

**Literature.** No source needed.

**Alternatives.** None.

**Standard practice.** Arithmetic check (P-8).

**Strongest reading.** Groups differ by up to about 5.5 % in deposited mass.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: §2.1, Table 1
- **Would settle it:** Correct the figure to about 5.5 % between S1–S3 and S4–S6.
- **Summary:** Tooling 110 and 116 differ by 5.5 %, not at most 3 %; ellipsometric thickness is used, so nothing depends on it.

### A-04: Fit range does not matter

**Claim (verbatim).** "Fitting the full range with an incoherent backside correction changed the band gap by only ≈ 0.003 eV … so the choice of range does not affect the results." (§2.3, p. 4)

**Internal evidence.** Stated numbers: ΔEg ≈ 0.003 eV, amplitude ≈ 1.6 %. No sample is named and no figure shows the comparison.

**Literature.** None needed.

**Alternatives.** The test may have been done on one film only.

**Standard practice.** State the sample(s) tested (P-5).

**Strongest reading.** For the case tested, the range changes Eg negligibly.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §2.3
- **Would settle it:** The two fits, with n, k and Eg side by side, in the supplement.
- **Summary:** The test is described but its fits are not shown, and it covers Eg and one amplitude only.

### A-05: Eg systematic of ±0.05 eV

**Claim (verbatim).** "The systematic uncertainty of Eg associated with the choice of fixed parameters is estimated at ±0.05 eV." (§2.3, p. 4)

**Internal evidence.** Ep was varied 0.5–1.1 eV (MSE change < 10 %), but the resulting change in Eg is not given; E0, pole energy and ε∞ variations are not reported. A tail constraint changed Eg by < 0.05 eV.

**Literature.** None.

**Alternatives.** Fixed E0 = 7.2 eV lies outside the fitted range (≤ 6.5 eV) and can shift Eg.

**Standard practice.** P-2, P-11.

**Strongest reading.** Eg is model-dependent at the 0.05 eV level or more.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §2.3
- **Would settle it:** A table of Eg under each changed fixed parameter (ε∞, pole energy, E0, Ep) for a porous and a dense film.
- **Summary:** The estimate is asserted; only the Ep variation is partly described.

### A-06: Transmittance check of n and k

**Claim (verbatim).** "The spectra were additionally used as an independent check on the optical constants obtained from ellipsometry by comparing the measured transmittance with that calculated from the ellipsometric n and k." (§2.3, p. 4)

**Internal evidence.** The methods announce the comparison; neither results, figures nor conclusion report it. This matters because k below Eg from ellipsometry is said to be unusable and the MSE is 10–23.

**Literature.** Combining ellipsometry with intensity data is the remedy the paper itself cites [40], [41] [C-020, C-026; neither opened].

**Alternatives.** None.

**Standard practice.** P-11: a joint SE + T fit would also give k at 257 nm.

**Strongest reading.** A check is described; its result is not available.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.3; no figure or number reports the result
- **Would settle it:** Measured and calculated T for a porous and a dense film, with residuals.
- **Summary:** The paper says n and k were checked against transmittance but never reports the outcome.

### A-07: Quantification referenced to the powder

**Claim (verbatim).** "the quantification was referenced to the Gd2O3 evaporation material, measured as a powder under identical conditions at two positions." (§2.2, p. 3)

**Internal evidence.** §3.1 gives the powder as O/Gd = 2.0–2.3 with 38–53 at.% C. A surface of this kind is not a Gd2O3 standard; which components or ratios were used to calibrate is not said.

**Literature.** Fitting and quantification practice requires stated references and constraints [C-004].

**Alternatives.** Library factors may have been kept for C and only Gd/O corrected using a fitted lattice component; the paper does not say.

**Standard practice.** P-3, P-10.

**Strongest reading.** A powder measurement was used in some way to anchor quantification.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.2, §3.1
- **Would settle it:** The correction factors and the powder spectra and fits.
- **Summary:** The reference powder is itself heavily carbonated, and how it corrected the sensitivity factors is not stated.

### A-08: Two stripes per film

**Check.** Two stripes per film, parallel and perpendicular to the flat, with Stoney's equation and biaxial modulus 180.5 GPa for Si(100), is standard. Their agreement is a repeatability within one deposition, not run-to-run reproducibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The procedure is clear; the per-film uncertainties it defines are not printed (see E-03).

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 5 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
