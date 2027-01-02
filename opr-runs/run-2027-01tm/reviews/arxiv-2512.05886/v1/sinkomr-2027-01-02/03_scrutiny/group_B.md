# Group B: measurements, kz assignment and bulk comparison

### B-01: crystal growth

**Check.** A standard flux recipe is given. No composition or XRD check is reported; no claim turns on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** routine method, adequately described.

### B-02: resolution better than 10 meV

**Check.** No Fermi-edge width or analyzer setting is shown, and all features are hundreds of meV broad, so nothing in the data tests this.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** a Fermi-edge fit on a reference at the settings used.
- **Summary:** stated without a measurement or settings.

### B-03: 75 eV = Γ, 85 eV = A, 95 eV = Γ

**Claim (verbatim).** "Spectra were acquired with 75 eV photons, corresponding to a bulk Γ point. (b) Same dispersions acquired with 85 eV photons, corresponding to the A point." (Fig. 2 caption)

**Internal evidence.** No inner potential or c is given. With k_perp = 0.5123 sqrt(E_kin + V0) 1/Å [C-004], E_kin = hν − 4.5 eV (assumed work function), normal emission, V0 = 10–20 eV and c = 7.8–8.32 Å (the upper value is a relaxed DFT value [C-006]; the range is an assumption), the step 75→85 eV is 0.33–0.37 of 2π/c and 75→95 eV is 0.64–0.71. The claimed assignment needs 0.5 and 1.0. If 75 eV is Γ, 95 eV lies about 0.3–0.36 of a period short of the next Γ. The figures agree with this estimate: the curves overlaid on the "A" panel (tops −0.25, −0.92, −1.10, −1.79 eV) differ from the paper's own A-point values in Fig. 1(c) after the same 0.22 eV shift seen in the Γ panels (−0.49, −0.79, −1.48, −1.58 eV), and match Fig. 1(d) at about 0.6–0.65 of Γ–A (within about 0.07 eV).

**Literature.** Takane et al. [C-001], with V0 = 15 eV, assign 70 eV to k_z = 0 and 90 eV to A. Here 95 eV is called Γ, 5 eV from their A. Their half period per 20 eV is not reproduced by the free-electron estimate above (0.72 for c = 8.32 Å), so it is weak corroboration; under either, 95 eV is not Γ.

**Alternatives.** A different V0 moves all three energies together and barely changes the differences. A different c would need to be about 12 Å to make 75→95 eV one period.

**Standard practice.** A fine hν scan with the periodicity fitted (P-14). Data at 5 eV steps exist (Figs. S1–S2) but no kz map is shown.

**Strongest reading.** At most one of the three panels can be at the stated high-symmetry plane. The curves on the 85 eV panel appear to be computed at an intermediate k_z (about 0.65 of Γ–A), close to the estimate if 75 eV is Γ, so that overlay may be right with only its label wrong. The 95 eV panel carries the Γ curves.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(c),(d), Fig. 2; C-001; C-004
- **Would settle it:** a normal-emission intensity map against kz from the existing scan, with V0 and c stated.
- **Summary:** the three photon energies cannot be Γ, A, Γ, and the "A" curves are not the A-point bands.

### B-04: one full kz period

**Check.** By the numbers under B-03, 75→95 eV covers 0.64–0.71 of a period (V0 10–20 eV, c 7.8–8.32 Å), so the sentence is wrong for the Fig. 2 panels. The 75–115 eV series in Figs. S1–S2 covers about 1.3 periods by the same estimate, so the paper's use of it (features persist over the whole k_z range) does not depend on this sentence. The argument about the red arrows also survives: the Γ bands are the lowest-binding-energy envelope, so weight above them is not explained by another k_z.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-03
- **Basis:** paper: Fig. 2, Figs. S1–S2; C-004
- **Would settle it:** the fitted kz map.
- **Summary:** 20 eV near 85 eV is about two thirds of a period; the wider series still covers one.

### B-05: Γ–M and Γ–M′ bulk bands

**Claim (verbatim).** "the calculated dispersions along Γ—K directions, as well as the Γ—M and the symmetry-inequivalent Γ–M′ directions (due to the intrinsic C3 symmetry of BaMg2 Bi2 ) are shown in red and green" (p.4)

**Internal evidence.** Red and green differ by up to several tenths of an eV in Fig. 2(b), and visibly in (a) and (c).

**Literature.** None needed. M′ is −M up to a reciprocal vector and C3 rotation. Time reversal gives E(k_par, kz) = E(−k_par, −kz); at kz = 0, and at kz = π/c (where −π/c and π/c are the same point), this gives E(M direction) = E(M′ direction) exactly. The two can differ only at other kz.

**Alternatives.** The curves were computed at a kz other than 0 or π/c (consistent with B-03 for panel (b)), or the "Γ" panels carry curves at another kz than the one drawn along Γ–K. Either contradicts the labels.

**Standard practice.** State kz for each overlay (P-14).

**Strongest reading.** Γ–M and Γ–M′ differ at general kz, so the 85 eV curves are legitimate if computed at an intermediate kz (B-03). The Γ-labelled panels are not. The red-arrow weight lies beyond both curves there, and the Fig. 4 comparison uses the projected continuum, so no conclusion rests on the difference.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2, Fig. 1(b); symmetry argument above
- **Would settle it:** the calculation inputs (k-path coordinates) for each overlay.
- **Summary:** time reversal forbids any M/M′ difference at Γ or A, yet the panels so labelled show one.

### B-06: calculations follow the data

**Check.** The broad dispersions are similar. The overlaid curves are, however, the Fig. 1 bands moved up by 0.22 eV (Γ tops −1.34, −2.12, −2.27 in Fig. 1 against −1.12, −1.90, −2.05 in Fig. 2, each ±0.04), and no shift is stated. The same shift appears to separate Fig. 4 from Fig. S4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1, 2
- **Would settle it:** stating the shift and how it was chosen.
- **Summary:** qualitative agreement after an unstated 0.22 eV shift.

### B-07: extra bands not in DFT or earlier work

**Claim (verbatim).** "the major and striking difference is that several bands at each kz value are neither captured by DFT nor reported in earlier experiments." (p.3)

**Internal evidence.** Intensity away from the overlaid curves is plainly there (blue arrows, e.g. sharp maxima at about −0.85 and −1.75 eV at 95 eV, LV). No EDC or MDC analysis is shown. The paper itself then assigns the blue features to kz broadening. The 95 eV maxima lie near the bulk band tops at about 0.6 of Γ–A (about −0.96 and −1.83 eV after the shift), the kz estimated under B-03. At 75 eV the red-arrow weight along Γ–M sits at the edge of the k_z-projected continuum. Along Γ–K it does so in LH down to about −0.4 eV, but in LV a branch lies 0.06–0.12 1/Å outside the continuum from −0.3 to −0.6 eV (D-01).

**Literature.** Takane et al. [C-001] report inner and outer hole bands at 70 eV, the outer one crossing E_F, and assign them to the bulk.

**Alternatives.** Wrong kz for the overlay; kz broadening; a velocity or energy mismatch of the outer bulk band; for the Γ–K branch, a surface state. None is excluded.

**Standard practice.** Peak positions fitted and compared with bands at the correct kz (P-8).

**Strongest reading.** Some measured intensity is not on the overlaid curves, and one Γ–K branch is also outside the projected bulk bands.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Figs. 2, 4; C-001
- **Would settle it:** EDC/MDC peak positions against bulk bands at the fitted kz.
- **Summary:** extra weight is shown, including one Γ–K branch; separate new bands are not demonstrated generally.

### B-08: persistence excludes matrix elements

**Check.** Persistence across hν and polarization (Figs. S1–S2) shows the intensity is not one matrix-element accident. Intensities change strongly with both, and persistence does not distinguish new states from broadened or misassigned bulk bands.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S1–S2
- **Would settle it:** peak positions against hν.
- **Summary:** real spectral weight, but not thereby an additional intrinsic state.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-07
- Registry changes made in this phase: none
