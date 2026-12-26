# Group B: Linear optics and 1PA photocurrent

Passages re-read: Sec. II.B, II.D (p. 2), Sec. III.A–B (pp. 2–4), Table I (p. 4), Fig. 1 (p. 3, panels cropped at 300 and 600 dpi), App. 2 and Figs. A2–A4 (pp. 7, 10).

### B-01: I–V features from trap charging

**Claim (verbatim).** "This non-instantaneous rise to full injection current levels and the observed current oscillation obtained between -4 V and 4 V are consistent with long time constant deep level trap state charging and discharging." (Sec. III.A, p. 3)

**Internal evidence.** Fig. 1b (right) shows one I–V sweep. Between about −1 and 4.5 V the current saw-tooths between ≈0 and ≈100 pA, and there is a dip near −7 V. Sweep rate, direction and repeat sweeps are not given.

**Literature.** Ref. [2] attributes light-induced telegraph noise in CuScP2S6 to sparse photo-activated traps [C-002]. That is consistent in kind but concerns a different device and regime.

**Alternatives.** Oscillation of this shape and amplitude at the 100 pA scale can also come from source-meter range changes, displacement current from the sweep, or contact instability. Nothing in the paper separates these from trap kinetics. No transient, sweep-rate or temperature dependence is shown.

**Standard practice.** Trap kinetics are normally shown with current transients or sweep-rate dependence (P-8, P-23).

**Strongest reading.** The lateral device's I–V is non-ideal, hysteretic and noisy at the 100 pA level. Trap charging is one possible cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b right, p. 3
- **Would settle it:** current transients at fixed bias, or I–V at several sweep rates.
- **Summary:** Non-ideal, oscillating I–V is shown; attribution to trap kinetics is untested against instrumental causes.

### B-02: n-type Schottky contacts from electrode-dependent photocurrent

**Check.** The comparison of focusing at the positive versus the negative electrode is described but not shown, so its size is unknown (P-10). The reasoning (larger photocurrent at the reverse-biased contact of an n-type semiconductor) is standard. The data that would carry it are missing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, p. 3
- **Would settle it:** the photocurrent at both electrodes under the same bias and illumination, or a photocurrent line scan.
- **Summary:** The electrode comparison behind the n-type inference is described but not shown.

### B-03: Band gap of 2.35 eV

**Claim (verbatim).** "Spectrally-resolved 1PA and 2PA photoresponsivity paired with photoluminescence and differential reflectance measurements reveal a band gap of 2.35 eV" (Abstract)

**Internal evidence.** DB1 appears in all three spectra at 2.34 (PL), 2.38 (ΔR/R) and 2.33 eV (PR) (Table I). The spread is 0.05 eV; no fit uncertainties are given (P-3). In ΔR/R, DB1 is a clear minimum (Fig. 1a middle), not only a fitted component. The 1PA PR inset rises from ≈2.1–2.2 eV (Fig. 1a bottom), and the text gives a 1PA PR cut-off "at an E ph of ≈ 2.2 eV" (p. 4). So the photocurrent onset lies ≈0.1–0.15 eV below the quoted 2.35 eV, which is ordinary for an Urbach or excitonic tail. The 2PA data do not independently fix the gap (see C-02).

**Literature.** Ref. [1]'s abstract gives a DFT bulk gap of 2.23 eV [C-001]. Ref. [2] cites "a ~2.2-2.3 eV insulating bandgap" [C-002]. Both are within ≈0.1 eV of the value here.

**Alternatives.** A Gaussian centre is not an absorption edge; with an excitonic contribution the fundamental gap could lie somewhat above the optical feature. Neither changes the value at the ±0.1 eV level.

**Standard practice.** Absorption or transmission with a Tauc or Elliott analysis is the usual route. It is missing, but the three-spectrum agreement plus the PR onset is adequate for a value quoted to ≈0.1 eV (P-13).

**Strongest reading.** The lowest strong interband transition is at 2.33–2.38 eV, with photocurrent onset at ≈2.2 eV. "A band gap of 2.35 eV" holds as an optical gap to about ±0.1 eV.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, p. 4; Fig. 1a; C-001; C-002
- **Summary:** One transition at 2.33–2.38 eV appears in three spectra, with photocurrent onset at ≈2.2 eV; it agrees with DFT and prior reports.

### B-04: The gap is direct

**Check.** "Direct" rests on the presence of a PL component at DB1 (p. 4; App. 2, p. 7: "Transitions that displayed PL emission … are characterized as likely to be direct"). That argument is examined in B-10. Both the paper's appendix and Ref. [1]'s band structure (Fig. A2, arrow DB1 at the D point) are offered, but the paper calls its assignments "preliminary" (p. 7). No absorption-edge analysis distinguishes direct from indirect.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-10
- **Basis:** paper: Sec. I, p. 1; App. 2, p. 7
- **Would settle it:** the absorption-edge shape (α² vs α^1/2 against photon energy) on a thin flake, or the DFT gap character.
- **Summary:** "Direct" rests on the PL-presence argument, which does not discriminate, and the paper itself calls it preliminary.

### B-05: Four transitions at comparable energies in PL, ΔR/R and PR

**Claim (verbatim).** "Four optical transitions are identified as occurring at comparable energies in all three measurements." (Sec. III.B, p. 4)

**Internal evidence.** Table I: DB1 2.33–2.38, DB2 2.53–2.59, DB3 2.80–2.88, DB4 3.02–3.13 eV. DB1 is a visible ΔR/R minimum. In PL, DB1–DB4 are weak shoulders on the tail of SG4 (Fig. 1a inset), resolved only by multi-Gaussian decomposition. In PR they are fitted components under a rising background, and the PR fit was "parametrized based on the electronic transitions observed in the PL and ∆R/R spectra" (p. 3), so PR agreement is partly by construction (B-14). No peak uncertainties are given (P-3, P-11). In the PL inset a narrow spike at 3.08 ± 0.02 eV (width ≈0.03 eV) sits on the DB4 component.

**Literature.** Ref. [14], cited for the ΔR/R method, demonstrates it on MoS2 flakes of "1 to 7 layers" [C-012]. Here the flake is ≈200 nm thick, on a substrate (Si, per App. 1) whose oxide is not stated.

**Alternatives.** (i) Thin-film interference. Calculation: for a flake of index n and thickness d, the reflectance fringe period is ΔE = hc/(2nd). With d = 200 nm and n = 2.0–3.0 (assumed; no index is given), ΔE = 1.0–1.6 eV, so broad interference structure is unavoidable across 1–4 eV and can shift or create ΔR/R extrema. No transfer-matrix model is used (P-29). (ii) The PL spike at 3.08 eV matches 400 nm (3.10 eV), the second harmonic that the harmonic unit makes on the way to the 266 nm third harmonic. The 280 nm long-pass filter transmits it. Suppression of residual 400 nm is not described (P-30). This is a hypothesis for DB4 in PL only: it depends on the filter stack, and a laser-off or sample-off spectrum would test it.

**Standard practice.** P-11, P-22, P-29, P-30: fit uncertainties, robustness to the number of components, interference modelling for thick flakes, and checks for laser leakage.

**Strongest reading.** DB1 is seen in all three spectra. IB1 and IB2 are seen in ΔR/R and PR (B-06). DB2–DB4 are features that a multi-peak decomposition places at similar energies in each spectrum; their independent detection in all three is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, p. 4; Fig. 1a inset, p. 3; Sec. III.A, p. 3; C-012
- **Would settle it:** fits with uncertainties and fewer components, plus a transfer-matrix model of the ΔR/R on the stated substrate.
- **Summary:** DB1 is clear in all three; DB2–DB4 come from seeded multi-peak fits without uncertainties or interference correction.

### B-06: Several higher-energy interband transitions

**Check.** ΔR/R has its strongest structure at 3.35 and 3.71 eV (IB1, IB2), and the 1PA PR rises steeply through 3.4–3.7 eV to ≈3.5 µA/W at 4.0 eV (Fig. 1a). Both are directly visible, not only fitted. With DB1 and the weaker DB2–DB4 (B-05), "several higher energy interband transitions" is shown, though their exact energies carry the caveats of B-05.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a middle and bottom, p. 3; Table I, p. 4
- **Summary:** Strong structure at 3.3–3.8 eV is seen directly in both ΔR/R and photoresponsivity.

### B-07: Sub-gap PL peaks at 1.32 and 2.01 eV

**Check.** The two peaks dominate the 150 K PL (Fig. 1a top) and are listed in Table I. The spectrometer's spectral-response correction is not stated (P-30), which could shift the 1.32 eV peak a little near the Si-CCD cut-off. Their existence is plain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a top, p. 3; Table I, p. 4
- **Summary:** Two dominant sub-gap PL bands are clearly visible in the spectrum shown.

### B-08: ΔR/R peaks at 1.03 and 1.3 eV

**Check.** Table I gives ΔR/R peaks for SG1 and SG4 at 1.30 and 2.03 eV; the text gives "1.03 eV and 1.3 eV". The text values disagree with the table and with Fig. 1a middle, where SG1 and SG4 sit near 1.3 and 2.0 eV. A transcription error (P-16).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III.B, p. 4; Table I, p. 4
- **Summary:** The text values 1.03/1.3 eV disagree with Table I's 1.30/2.03 eV for the same peaks.

### B-09: Sub-gap emission from trap states or self-trapped excitons

**Check.** Emission at 0.3–1.0 eV below the 2.35 eV transition, strong in PL and weak in ΔR/R, is ordinarily defect- or self-trapped-exciton-related, and the claim is hedged ("likely"). Ref. [2] reads its ≈1.95 eV PL band in CuScP2S6 the same way, as "defect-related sub-bandgap states" [C-002]. The paper does not separate defect from self-trapped-exciton emission (power or temperature dependence), but it claims only one of the two.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, p. 4; Fig. 1a; C-002
- **Summary:** Deep sub-gap PL bands read, with a hedge, as trap or self-trapped-exciton emission, as in Ref. [2].

### B-10: PL presence implies direct transitions

**Claim (verbatim).** "The fact that these transitions show optical recombination as measured via PL suggests that they are direct band to band transitions" (Sec. III.B, p. 4)

**Internal evidence.** The PL components for DB2–DB4 lie 0.2–0.8 eV above the gap. They are weak shoulders resolved by fitting (B-05), and the DB4 component coincides with a narrow 3.08 eV spike.

**Literature.** No source was opened for this point. That photoexcited carriers relax to the band edges within picoseconds, so that above-gap ("hot") PL is weak, is standard semiconductor physics, recorded here as the reviewer's reasoning.

**Alternatives.** Weak above-gap emission, a tail of SG4, or laser leakage (B-05) would give the same shoulders. Whether a higher-lying transition is direct or indirect does not decide whether hot PL appears there.

**Standard practice.** Assignments of direct versus indirect character usually rest on absorption-edge shape or calculated matrix elements. The paper says as much (p. 7: "Transition assignments are intended to be preliminary").

**Strongest reading.** Weak above-gap PL structure is reported. It does not show that the transitions are direct.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: Fig. 1a inset, p. 3; App. 2, p. 7
- **Would settle it:** calculated transition dipole moments (as the paper proposes, p. 7), or PL excitation spectroscopy.
- **Summary:** Above-gap PL shoulders do not diagnose direct transitions; the paper calls the assignment preliminary.

### B-11: Absence of PL implies indirect transitions (IB1, IB2)

**Check.** IB1 and IB2 are the strongest features in both ΔR/R and PR (Fig. 1a). Phonon-assisted indirect absorption is weak and does not normally produce sharp reflectance structure; strong reflectance features mark direct critical points. This is standard optics, recorded as the reviewer's reasoning (no source opened). Absence of hot PL 1.0–1.4 eV above the gap is expected for any transition (B-10). The label "indirect" therefore runs against the paper's own ΔR/R strength. The paper calls the assignment preliminary (p. 7) and does not build its conclusions on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a middle and bottom, p. 3; App. 2, p. 7
- **Would settle it:** the calculated joint density of states and dipole matrix elements near 3.4 and 3.7 eV.
- **Summary:** Strong ΔR/R and PR features are labelled indirect on the absence of PL, which does not discriminate.

### B-12: Wide-gap semiconductor in agreement with DFT [1]

**Check.** The 2.35 eV optical gap (B-03) agrees with the DFT bulk gap of 2.23 eV in [1]'s abstract [C-001] to ≈0.1 eV, and the PR and ΔR/R show the material is semiconducting with interband structure above the gap. Agreement at the level of individual transitions (Figs. A2, A3) is preliminary by the paper's own statement. The conclusion sentence claims only wide-gap agreement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, p. 4; Sec. IV, p. 7; C-001
- **Summary:** A measured optical gap of ≈2.35 eV agrees with the 2.23 eV DFT gap of Ref. [1] within ≈0.1 eV.

### B-13: Photocurrent out to at least 5.0 eV

**Check.** The 1PA PR is plotted to 4.0 eV (Fig. 1a bottom; Fig. 2a top axis), and the zero-bias PR to ≈4.6 eV (Fig. 3a). Although the lamp calibration spans 248–1080 nm (App. 3), no photocurrent at 4.6–5.0 eV is shown (P-18).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a bottom, p. 3; Fig. 3a, p. 6; App. 3, p. 8
- **Would settle it:** the photoresponsivity spectrum from 4.0 to 5.0 eV.
- **Summary:** The data shown end at 4.0 eV (biased) and ≈4.6 eV (zero bias), not 5.0 eV.

### B-14: PR fit seeded by PL/ΔR/R agrees with PL/ΔR/R

**Check.** The PR fit was parametrized "based on the electronic transitions observed in the PL and ∆R/R spectra" (p. 3). A close fit, and close agreement with those starting values, therefore follow largely from the construction. Whether centres were fixed, bounded or free is not stated, and no residuals or uncertainties are shown (P-2, P-7, P-11, P-22). The fit does reproduce the PR curve (Fig. 1a bottom).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.A, p. 3; Fig. 1a bottom, p. 3
- **Would settle it:** an unconstrained PR fit, or a fit with free centres and reported uncertainties.
- **Summary:** The close PR fit holds, but agreement with PL/ΔR/R is partly built in by seeding the fit with those energies.

### B-15: 1PA photocurrent in CuScP2S6

**Check.** Fig. 1a bottom shows a 3 V-biased photoresponsivity rising from ≈2.2 eV to ≈3.5 µA/W at 4.0 eV, normalized by a measured lamp spectrum (Fig. A4). This is the expected above-gap photoconductive response. At ≈80 µW lamp power it is ≈280 pA (calculation: 3.5 µA/W × 80 µW), against dark-current oscillations of ≈100 pA (Fig. 1b). Dark-current handling is not described (P-23), but the spectrum is smooth and consistent with ΔR/R.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a bottom, p. 3; Fig. A4, p. 10
- **Summary:** Above-gap photocurrent spectrum under bias is shown clearly and matches the optical structure.

## Group B summary

- Verdicts: 6 Supported, 3 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (C-08, B-12), B-07 (C-02 alternatives), B-15 (F-01)
- Registry changes made in this phase: none
