# Group E: Structure and phase assignment

### E-01: Hexagonal TeH4 observed

**Claim (verbatim).** "In-situ high-pressure X-ray diffraction experiments reveal the presence of a hexagonal TeH4 phase" (Conclusion)

**Internal evidence.** With a = 2.9876, c = 2.6448 Å and λ = 0.6199 Å the reflections fall at 13.46° (001), 13.76° (100), 19.29° (101) and 23.95° (110), matching four peaks. But:
1. The peak at 24.0° is labelled (002). (002) falls at 27.1°, outside the plot; 24.0° is (110).
2. Three strong peaks, at about 12.5°, 18.0° and 24.8° (d = 2.85, 1.98, 1.44 Å), are neither indexed nor attributed.
3. Te dominates the scattering. For a random powder of Te on a P6/mmm site, I(100)/I(001) ≈ (6 × 70.2)/(2 × 73.3) ≈ 3 (multiplicity × Lorentz-polarization; nearly equal form factor). Read peak heights give (100)/(001) ≈ 0.2. Strong preferred orientation could do this; none is discussed.
No refinement profile, residuals or 2D image is shown. The Results call the experiment "preliminary", but the Conclusion ("reveal the presence") drops that caveat.

**Literature.** The calculated P6/mmm cell at 200 GPa is a = 2.944, c = 2.686 Å [C-001, Table S2].

**Alternatives.** Another hexagonal-metric phase or mixture including the unlabelled peaks; a different Te-H stoichiometry with a similar Te sublattice (XRD is nearly blind to H). Not excluded.

**Standard practice.** Index or attribute every strong peak, show a Le Bail or Rietveld fit (P-15).

**Strongest reading.** Four reflections are consistent with a hexagonal Te sublattice of the size predicted for TeH4, in a pattern that also contains unexplained strong peaks.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5a; C-001
- **Would settle it:** A full-pattern refinement, with the 2D image, that accounts for all peaks and intensities.
- **Summary:** Peak positions allow the phase; unindexed peaks, a mislabel and intensity mismatch leave it unconfirmed.

### E-02: Lattice constants

**Claim (verbatim).** "the hexagonal TeH4 phase, with refined lattice constants a = 2.9876 Å and c = 2.6488 Å" (Results)

**Internal evidence.** Fig. 5a gives c = 2.6448 Å. No uncertainties, no refinement shown, four decimals quoted.

**Alternatives.** A typo in one of the two values.

**Standard practice.** One value with uncertainty (P-2, P-11).

**Strongest reading.** a ≈ 2.99 Å, c ≈ 2.64-2.65 Å.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results text; Fig. 5a
- **Would settle it:** The refinement output.
- **Summary:** Text and figure give different c; no uncertainty.

### E-03: Agreement with theory

**Claim (verbatim).** "that are in good agreement with theoretical predictions 38." (Results)

**Internal evidence.** Uses E-02.

**Literature.** Ref. [38] gives a = 2.944, c = 2.686 Å at 200 GPa [C-001]. Measured values differ by +1.5 % in a and -1.5 % in c; the volume, 20.44 against 20.16 Å³, is 1.4 % larger although the pressure is 9 GPa higher.

**Alternatives.** Pressure-scale differences and usual DFT error.

**Standard practice.** State the predicted values being compared (P-3).

**Strongest reading.** Agreement at the percent level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Percent-level agreement with ref. 38.

### E-04: Cages and H2 units from XRD

**Claim (verbatim).** "TeH4 with characterized face shared TeH12 cage forming quasi molecular H2 units based on synchrotron x-ray diffraction experiments." (Abstract)

**Internal evidence.** The body says "Based on structural predictions" for Fig. 5b; the Abstract does not carry this over. XRD here determines no H position, and the Te-only fit is itself incomplete (E-01).

**Literature.** The TeH12 cages and H2 units (H-H about 0.85 Å) are results of the structure search of ref. [38] [C-001].

**Alternatives.** Any H arrangement, or content, giving the same Te lattice.

**Standard practice.** Say which features are measured and which are taken from calculation (P-8).

**Strongest reading.** The predicted structure, which has these units, is compatible with some of the measured reflections.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; Results (Fig. 5b); C-001
- **Would settle it:** Not XRD: a probe sensitive to H (for example Raman or infrared H2 modes compared with calculation).
- **Summary:** Cages and H2 units come from theory, not from the diffraction data.

### E-05: Superconducting phase assigned to TeH4

**Claim (verbatim).** "The superconducting phase is assigned to TeH4" (Abstract)

**Internal evidence.** The Results say "likely" and call the XRD "preliminary", and the Conclusion says "likely responsible"; the Abstract says "is assigned" without these caveats. XRD is on Cell #3 at 209 GPa, which has no transport data; transport is on Cells #1 (263 GPa) and #2 (229 GPa). The other support is that the predicted Tc is comparable.

**Literature.** Ref. [38] has P6/mmm TeH4 stable from 162 GPa and transforming to R-3m at 234 GPa, where calculated Tc is 76 K at 270 GPa [C-001, Fig. 2 text and Table S4]. So at 263 GPa, where Tc = 91 K was seen, the calculation gives a different structure from the one assigned. The manuscript does not mention the transition. Calculated boundaries carry uncertainty and laser-heated products can be metastable, so this does not exclude P6/mmm.

**Alternatives.** R-3m TeH4; Te2H5 (58 K calculated at 200 GPa); an unpredicted hydride; the phase behind the unindexed peaks.

**Standard practice.** XRD and transport on the same sample and pressure (P-16).

**Strongest reading.** P6/mmm TeH4 is a plausible candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1, 5; C-001
- **Would settle it:** XRD of a transport cell at its own pressure.
- **Summary:** A candidate assignment: different cell and pressure, and theory predicts another structure at 263 GPa.

### E-06: What ref. 38 predicted

**Claim (verbatim).** "Three metallic stoichiometries of TeH4, Te2H5, and TeH were predicted to be stable up to 250 GPa, with estimated Tc of ~99 K, ~58 K and 19 K at 200 GPa, respectively." (Results)

**Literature.** The stoichiometries (H4Te, H5Te2, HTe) and the three Tc values match [C-001]. The source finds a fourth species, HTe3, only above 260 GPa, so three stoichiometries up to 250 GPa agrees with it. The lower stability bounds (140-165 GPa) are not repeated, and the 234 GPa change of TeH4 from P6/mmm to R-3m, which keeps the stoichiometry, is not mentioned; it bears on E-05.

**Internal evidence.** Citation only.

**Alternatives.** "Up to 250 GPa" read as "from ambient pressure" would be wrong, but the sentence does not require that reading.

**Standard practice.** P-2.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** Stoichiometries and Tc values match the source; the structural change at 234 GPa bears on E-05.

### E-07: Ionic bonding

**Check.** Ref. [38] reports ionic H-Te bonding and attributes the difference from S and Se hydrides to atomic core size and electronegativity [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the cited calculation.

## Group E summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
