# Group D: Raman and EDS

### D-01: Dimer-mode loss temperatures

**Check.** Fig. 4 (zoomed): NPL S–S band present at 220 °C, absent at 240 °C; CuS NS band strong to 200 °C, weaker and shifted at 240 °C, a weak bump at 280 °C, absent at 320 °C; CuSe Se–Se band present at 280 °C, absent at 320 °C — as stated. Each spectrum is a separate air-heated aliquot (p. 15); laser power and spectral calibration are not given (P-32, P-33), which matters for the 476→471 cm⁻¹ shift but not for presence/absence. The mode assignments follow ref [43], whose content was not reached [C-001, metadata only]; the assigned positions match those commonly reported for covellite and klockmannite.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Dimer mode lost over the same range as the parent phase "in every sample"

**Claim (verbatim).** "In every sample, the dimer mode is lost over the same temperature range in which the parent hexagonal phase is lost." (p. 8)

**Internal evidence.** For the CuS NSs, the Raman loss (absent at 320 °C) matches the in situ XRD (covellite gone at 320 °C, Fig. S4b). For CuSe, Raman last shows Se–Se at 280 °C, whereas in situ XRD has klockmannite at ~1% by 280 °C (Fig. S4c) — agreement within the 40 °C step. For the NPLs the paper itself reports a mismatch: "The NPLs lose the dimer mode at 240 °C, about 60 °C before covellite disappears in the in situ XRD" (p. 11). So the statement does not hold "in every sample" against the in situ XRD; against the air-heated ex situ XRD it can only be checked for one CuS sample (F-02).

**Alternatives.** Different atmospheres (air, 3 min, vs N2 with holds) and heating protocols could shift both the Raman and the structural loss, so co-occurrence across techniques is only approximate.

**Strongest reading.** For both NS samples the dimer mode disappears over the same 40 °C window in which the parent phase disappears; for the NPLs, the dimer mode disappears ~60 °C before the parent in the in situ XRD.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8; p. 11; Fig. 4; Fig. S4
- **Would settle it:** in situ Raman under the same atmosphere and heating as the XRD.

### D-03: All three techniques show the same size effect

**Check.** NPL vs NS: TEM 215 vs 255 °C (one crystal each, B-02/B-03), XRD earlier for NPLs on any criterion (C-01), Raman last seen 220 vs 280 °C (D-01), UV–Vis LSPR largely lost at 200 °C for NPLs but retained for NSs (E-04). The ordering is the same in every technique; the magnitudes (38–60 °C) differ as stated. The TEM contribution is from single crystals whose onsets "vary from crystal to crystal" (F-03), so it adds little weight on its own. The direction of the difference is consistently shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Dimer modes disappear irreversibly

**Claim (verbatim).** "Raman spectroscopy confirms that the S–S and Se–Se dimer modes disappear irreversibly." (Abstract, p. 1)

**Internal evidence.** Every spectrum is measured at room temperature after heating and cooling (p. 15). In all three samples the dimer band is absent in the spectra taken after the highest treatment temperatures (240 °C NPL; 320 °C NS and CuSe; Fig. 4), so the dimers did not re-form on cooling. The in situ XRD shows the cubic product persisting to 400 °C; the ex situ XRD (Fig. S5) shows the transformed product after cooling.

**Literature.** Bulk irreversibility is attributed to ref [45], not reached in this run [C-002, metadata]. The claim does not depend on it, because the cooled spectra show it directly.

**Alternatives.** The ex situ product was heated in air; oxidation could also remove the dimer band (by forming sulfates/oxides). The absence of re-formation on cooling holds either way; what is irreversible may differ between air and N2 (F-02).

**Standard practice.** A cooled-sample spectrum is the normal test of irreversibility; done.

**Strongest reading.** After heating past the transformation and cooling to room temperature, no S–S or Se–Se stretch is detected; the loss is irreversible on the time scale of the measurement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; Experimental p. 15

### D-05: A dimer "can only break" if one atom leaves as a neutral atom

**Claim (verbatim).** "Without a reducing agent, a dimer can only break if one of its two atoms leaves the crystal as a neutral atom and the partner keeps both bonding electrons." (p. 8)

**Internal evidence.** The argument is charge counting: (E2)2− → 2 E2− needs two electrons. The Discussion presents the same mechanism more cautiously: "One simple way to balance the charge is that the leaving atoms come from the dimers" (p. 10), which contradicts "can only". The crystals carry an oleylamine ligand shell (C and N dominate the EDS, Fig. S6), which is a potential reducing agent on heating; the paper says "without a reducing agent" without testing for one.

**Alternatives.** (i) Residual ligands reducing the dimers and removing sulfur as H2S or organosulfur species; (ii) electrons from oxygen-free charge redistribution with sulfur leaving from non-dimer sites; (iii) in air, oxidation pathways. None is tested.

**Strongest reading.** If no external reductant is present and Cu is retained, then chalcogen must leave, and loss of one atom of each dimer as E0 is one charge-balanced way for this to happen.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8; p. 10; Fig. S6
- **Would settle it:** analysis of evolved gas (mass spectrometry) during heating, or heating of ligand-stripped crystals.

### D-06: EDS Cu:S 0.83 → 1.56 confirms the composition change

**Claim (verbatim).** "EDS in the TEM confirms the resulting change in composition. The Cu:S ratio rises from 0.83 before heating to 1.56 after the transformation (Figure S6)." (p. 8)

**Internal evidence.** Recomputed from Fig. S6: 5.99/7.19 = 0.833; 9.50/6.08 = 1.563 — as stated. But relative to the Si signal from the SiN membrane, S barely changes (S/Si 7.19/35.35 = 0.203 → 6.08/32.04 = 0.190, −7%) while Cu rises (Cu/Si 0.169 → 0.297, +75%). If the same region were measured and Cu were retained as the mechanism assumes, S/Si should fall by ~45% and Cu/Si stay roughly constant. The paper does not say whether the same region, the same sample type (NPL or NS) or the same acquisition was used, gives no quantification method, standard or uncertainty, and no dose (P-22, P-25). The Cu K line could also contain stray signal from the holder; this is not addressed.

**Alternatives.** Different region or thickness; Cu migration/agglomeration into the analysed area; beam-induced sulfur loss during acquisition; spurious Cu signal. Each could produce the ratio change.

**Standard practice.** Same-area spectra before and after, k-factor/standards-based quantification with uncertainty, and a dose check (T-ANALYTICAL-EM 3, 4, 8).

**Strongest reading.** A Cu:S ratio higher after heating was measured once on a CuS specimen; whether this reflects sulfur loss from the same crystal is not shown, and the internal Si reference suggests the change is mostly in the Cu signal.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6; p. 8
- **Would settle it:** same-area, dose-controlled EDS (or ensemble ICP/TGA mass loss) before and after heating for each sample.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-05, D-06
- Registry changes made in this phase: none
