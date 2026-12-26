# Group B: film and resonator properties

### B-01: base-temperature resonator parameters

**Check.** 1/(1/10700 + 1/31700) = 8000, matching Q. Table I rounds Qi = 31700 to 31 (cosmetic). No uncertainties on the Q values and no readout power given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The quality factors are mutually consistent; their uncertainties and readout power are not given.

### B-02: kinetic inductance fraction 36%

**Claim (verbatim).** See registry (Abstract).

**Internal evidence.** α = 1 - (715.185/891.8)² = 0.3569. Error from f0 alone: 2 (1-α) δf0/f0 = 2 × 0.643 × 6.8/891.8 = 0.0098, matching 0.0096. With Lk fitted, the simulated Qc agrees with the measurement.

**Literature.** Comparing f with a zero-Lk simulation is a standard estimate. The cited Calder17 work derived α from the temperature dependence after measuring Tc [C-001].

**Alternatives.** A simulation error in f0 (substrate permittivity, geometry, film stack) would shift α; to bring α down to 0.13 would need f0 = 715/sqrt(0.87) = 767 MHz, 14% below simulation, which is large for a layout simulation. The quoted systematic covers only ±1% in size.

**Standard practice.** A second determination (P-16) is absent. A free-α fit to the Fig. 2 points prefers α ≈ 0.13 (B-07), a mild tension that may equally reflect the single-gap fit form.

**Strongest reading.** α ≈ 0.36 from the frequency shift against simulation, with an uncertainty that omits model error.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 6, Table II
- **Summary:** Recomputes from the measured and simulated frequencies; rests on one method, with only geometric tolerance in the error.

### B-03: sheet kinetic inductance 4.33 pH/sq

**Check.** Same single determination as B-02. Relative error expected from α: δα/(α(1-α)) = 0.0096/0.2295 = 4.2%, about the quoted 3.5%. Mattis-Bardeen, L = ħR/(πΔ), with Δ0 = 95.3 µeV implies R ≈ 2.0 Ω/sq (ρ ≈ 10 µΩ cm for 50 nm), which the paper does not measure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the simulation match; an unreported sheet resistance near 2 Ω/sq would test it.

### B-04: order of magnitude above typical Al sheet inductance

**Claim (verbatim).** See registry (p. 4).

**Internal evidence.** 4.33/0.5 = 8.7.

**Literature.** Ref. 35 lists 0.5 pH/sq for a 40 nm Al film [C-005]. It is one film, not a typical value: sheet inductance rises as films thin. McCarrick et al. measured 4 Ω/sq and Tc = 1.46 K for 20 nm Al [C-002], which by L = ħR/(πΔ) with Δ = 1.76 kB Tc = 221 µeV gives 3.8 pH/sq (review's calculation). A Ti-Al bilayer has about 1 pH/sq [C-003].

At comparable thickness (40 nm Al against the 50 nm bilayer) the comparison does hold; it fails as a statement about Al films in general.

**Alternatives.** The high value may come largely from a thinner sputtered film and lower gap rather than from tungsten specifically.

**Standard practice.** Compare with an Al film of the same thickness and process (P-6).

**Strongest reading.** 4.33 pH/sq is about nine times a 40 nm Al film; thin Al films reach comparable values.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-005
- **Would settle it:** Lk of a 35 nm and a 50 nm sputtered Al film from the same chamber.
- **Summary:** The 0.5 pH/sq benchmark is one 40 nm Al film; 20 nm Al reaches about 4 pH/sq.

### B-05: α about ten times typical Al values

**Claim (verbatim).** See registry (Conclusions).

**Internal evidence.** The only comparison shown is Calder17: 0.357/0.0254 = 14.

**Literature.** Calder17 is a 60 nm wide-strip film with α = 2.54 ± 0.09 ± 0.26 % [C-001]. McCarrick et al. designed 20 nm, 2 µm Al traces for αk ≈ 0.4; from the measured 4 Ω/sq and Tc they calculate Lk near 100 nH (59 nH geometric) and state αk ≈ 0.66 [C-002]. Those films are thinner than the 50 nm bilayer, and these detectors are not phonon-mediated.

**Alternatives.** α depends on film thickness and geometry (strip width, gap), so it is not a material constant.

**Standard practice.** Name the comparison device instead of "typical aluminum values".

**Strongest reading.** 36% is about 14 times that of the 60 nm Al Calder17 device; it is not high for thin-film Al KIDs in general.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-001; C-002
- **Would settle it:** α of an Al-only resonator with the same layout and 50 nm thickness.
- **Summary:** True against the 60 nm Calder17 device; thin-film Al KIDs reach α of 0.4 or more.

### B-06: Al-like Tc combined with tungsten's kinetic inductance

**Claim (verbatim).** See registry (Abstract).

**Internal evidence.** The inferred gap (95 µeV, or lower) is about half that of Al (179 µeV for Calder17 [C-001]), and thin Al films have Tc at or above the bulk value (1.4-1.46 K for 18-20 nm) [C-002] [C-003], so a proximity suppression by the W layer is well indicated. Nothing isolates a "tungsten contribution" to Lk: no Al-only or W-only film, no sheet resistance, no phase identification. "Relatively high critical temperature of aluminum" sits beside a measured-by-inference Tc about half of aluminium's.

**Literature.** In a thin bilayer the two layers act as one superconductor with an effective pairing and conductance [C-003]; Al alone at 20 nm already gives several pH/sq [C-002].

**Alternatives.** Lk raised by (i) lower gap, a factor of about 1.9 relative to thick Al; (ii) higher resistivity of a thin sputtered Al film; (iii) interface intermixing. Only (i) is evidenced.

**Standard practice.** Control films (P-6), R□ and Tc by transport.

**Strongest reading.** The bilayer has a gap well below Al's and Lk ≈ 4 pH/sq; how much of Lk is due to W, beyond its lowering of the gap, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3-4; C-002; C-003
- **Would settle it:** sheet resistance and Tc of the bilayer and of a 35 nm Al-only film made the same way.
- **Summary:** Gap suppression is indicated; a tungsten contribution to kinetic inductance is not isolated by any control.

### B-07: gap of about 95 µeV

**Claim (verbatim).** See registry.

**Internal evidence.** Fit of Fig. 2 with α fixed to the simulation value: 95.3 ± 1.1 µeV. The review digitised the 12 points above 30 mK and refitted a single-gap Mattis-Bardeen shift (y errors plus 3 mK in T). α fixed at 0.357: Δ0 = 94.8 µeV, χ² = 7.2, which reproduces the paper. Moving α by its ±0.0096 changes Δ0 by only ±0.5 µeV. With α free: α = 0.13 (0.09-0.19), Δ0 = 77 (71-83) µeV, χ² = 0.6 (ranges are Δχ² = 1). The fixed-α residuals are one-signed at 150-190 mK and reverse at 250 mK. The drawn curve of Fig. 2 is up to 9% steeper (at 250 mK) than the review's expression at the paper's α and Δ0; a numerical Mattis-Bardeen integral agrees with the review's expression. Rescaled to the drawn curve, the fixed fit gives 95.8 µeV and the free fit α = 0.11, Δ0 = 74 µeV.

**Literature.** For Calder17, α and Δ0 were "highly correlated" in this fit and Tc was measured separately to break the correlation [C-001]. Fixing α from the measured frequency is a recognised way out: McCarrick et al. did so, and then needed Δ = 1.93 kB Tc [C-002].

**Alternatives.** The shape mismatch may come from a gap structure not described by single-gap BCS (the paper notes BCS "might be limited" for multilayers), two-level systems, heating, or an α error. Nothing separates them.

**Standard practice.** Independent Tc (P-15); free-α fit shown; model uncertainty added (P-4).

**Strongest reading.** If α = 0.357 and single-gap BCS holds, Δ0 = 95 µeV with 1.1 µeV fit error. The total uncertainty is larger, possibly by about 20 µeV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001; C-002
- **Would settle it:** a four-wire or resonance-based measurement of Tc on the same film, or a fit of frequency and Qi together.
- **Summary:** Value is conditional on fixed α and single-gap BCS; a free-α refit of the plotted points gives about 77 µeV.

### B-08: critical temperature about 630 mK

**Claim (verbatim).** See registry (Abstract).

**Internal evidence.** 2 × 95.3 µeV / (3.5 × 86.17 µeV/K) = 0.632 K. Tc is not measured; it is this conversion. With Δ0 = 77 µeV (B-07 free fit) it would be 0.51 K, near the 0.5 K design value. The paper notes BCS may be limited for bilayers, but the abstract and conclusions give 630 mK without that caveat.

**Literature.** The BCS ratio need not hold for proximity bilayers; multilayer theory is in ref. 36, not applied.

**Alternatives.** As B-07.

**Standard practice.** Direct Tc measurement (P-15), as done for the comparison device [C-001].

**Strongest reading.** An effective BCS-equivalent Tc of about 0.63 K under the stated fit assumptions; well below aluminium's in either fit.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07
- **Basis:** paper: p. 4, Fig. 2; C-001
- **Would settle it:** a direct Tc measurement.
- **Summary:** Tc is inferred, not measured, through a model-dependent gap; reduced Tc is indicated but 630 mK is not pinned down.

## Group B summary
- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-07
- Registry changes made in this phase: none
