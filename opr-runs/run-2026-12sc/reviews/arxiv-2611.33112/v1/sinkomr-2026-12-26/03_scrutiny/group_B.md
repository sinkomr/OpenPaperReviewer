# Group B: Base-temperature resonator loss

### B-01: Loss comparable to the state of the art

**Claim (verbatim).** "We obtain two-level-system (TLS)-limited quality factors comparable to the state of the art for Ta-on-sapphire CPW resonators with similar geometries."

**Internal evidence.** Most 20 µm-gap resonators give QTLS,0 ≈ 1-3×10⁶ by power sweep (Fig. 3b, vector reading) and 0.8-2×10⁶ by temperature sweep (Fig. S9). Some are not TLS-limited at all (D6 H2, D7 H3, D10 H1; Sec. S7). No table or plot sets these against published values at matched geometry (P-25).

**Literature.** Sec. 5 compares with [18], [27] and [29]. Crowley et al. ([29]) report 5-15×10⁶ (at one photon, largest devices) [C-001], well above this paper. Dhundhwal et al. ([18]) use lumped-element, not CPW, resonators [C-010]. [27] was not compared number by number [C-011]. Alegria et al. report 1.3±0.3×10⁶ at a 3 µm gap [C-007], above most of this paper's 4 µm-gap values. Marcaud et al. find Nb-seeded and high-temperature films on Si alike [C-004].

**Alternatives.** Process (etch, packaging, resist residue) rather than film may set the loss; the comparison to other labs cannot separate them.

**Standard practice.** A matched-geometry comparison with loss tangents under one participation definition is normal (P-25, P-27).

**Strongest reading.** The resonators are TLS-dominated in most cases with QTLS,0 of order 10⁶, within the spread of published α-Ta CPW work; parity with the best results is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, S5-S7, S13; C-001; C-004; C-007; C-010
- **Would settle it:** A table of QTLS,0 against gap, with a common participation definition, for this work and the cited resonator studies.
- **Summary:** Typical values near 2×10⁶ sit in the literature range; no matched comparison is made and the best values are not robust.

### B-02: Above 3×10⁶ for the widest resonators

**Claim (verbatim).** "For the optimized room-temperature-grown, Ti-seeded α-Ta(110) film, QTLS,0 > 3.0 × 106 for the widest resonators."

**Internal evidence.** The widest resonators are H1-H3 (Table S3). Fig. 3b D5 values (vector): H1 1.7, H2 4.3, H3 3.5 ×10⁶; H1 has a large error bar (about 0.45-3.0×10⁶). The temperature-sweep fits give 1.75, 1.55, 1.95×10⁶ (Fig. S13, Method 2) and the 3He fits 1.95 and 2.2×10⁶ (H1, H3).

**Literature.** Not applicable.

**Alternatives.** H1 is poorly constrained (error bar reaching 3.0×10⁶; Fig. 3 caption says such fits are), so the power sweep alone is weak against the claim; the other two methods are not. The high H2 and H3 values may come from correlated fit parameters: Fig. S6 caption says the four parameters are correlated and nc is often unresolved.

**Standard practice.** A headline number needs all named resonators and the method spread (P-3, P-21).

**Strongest reading.** Two of the three widest D5 resonators exceed 3×10⁶ in the base-temperature power fit; all three give 1.5-2.2×10⁶ in the other fits.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Fig. S6a; Fig. S13
- **Would settle it:** State all H1-H3 values with uncertainties for each method.
- **Summary:** H1, one of the three widest resonators on D5, gives 1.7×10⁶.

### B-03: Optimized cleaning gives the best performance

**Claim (verbatim).** "This procedure gave the best low-temperature microwave performance for Ti-seeded α-Ta(110) films"

**Internal evidence.** D5 has the lowest fitted tan δeff (1.64×10⁻³, Fig. S7k) and the two highest QTLS,0 (Fig. 3b). Per resonator, 1/(pMS·QTLS,0) is 3.4, 1.4, 1.7, 3.1, 4.1, 2.9, 3.1×10⁻³ (H1-H7): median 3.1 against 2.1 for D4 (30 min BOE), though by geometric mean D5 (2.6) is slightly below D4 (2.9). The ranking so depends on the statistic. D5 is also the only Ti device from the AJA system (WA13), with different wiring (A2) (Table S2).

**Literature.** Crowley et al. separate treatments using many devices per treatment [C-001].

**Alternatives.** Deposition system, wafer, wiring or chip-to-chip spread could give the difference; one chip per treatment cannot exclude them (P-26).

**Standard practice.** Treatment ranking needs films from one wafer and more than one chip (P-7, P-26).

**Strongest reading.** Cleaning by BOE improves on the untreated control D1 (same AC450 family); which treatment is best is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3b, S7f, S9, S13; Table S2
- **Would settle it:** Control, BOE and piranha+BOE chips cut from one wafer, at least two chips each, measured in one setup.
- **Summary:** The ranking depends on two resonators of one chip, which is also the only AJA-grown Ti device; no conclusion rests on it.

### B-04: Ti-seeded films comparable to high-temperature films

**Claim (verbatim).** "Across the measured films and cleaning conditions, the Ti-seeded α-Ta(110) films show low-power TLS-limited performance comparable to that of the high-temperature-grown α-Ta(111) reference film."

**Internal evidence.** Fitted tan δeff: Ti-seeded 1.6-4.3×10⁻³ (D1-D5), high-temperature 1.65-3.3×10⁻³ (D6-D8) (Fig. S7k). Per-resonator medians: 2.1-5.8 and about 1.9-3.4. Fig. 3b plots only D8 of the high-temperature devices and omits D6 and D7, but Figs. S5-S7 show them.

**Literature.** Marcaud et al. likewise find room-temperature seeded and high-temperature films alike in loss, on Si [C-004].

**Alternatives.** Comparable loss could reflect a common process-limited surface, which would not distinguish the films; the claim is only parity.

**Standard practice.** Effect sizes with spread are shown per device (P-18); films differ in system and texture.

**Strongest reading.** At 20 mK the seeded films are not worse than the high-temperature films made here, within a factor of about two.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S7k, S5
- **Summary:** Fitted and per-resonator loss tangents of the two film types overlap.

### B-05: Figure 3b covers eight devices

**Claim (verbatim).** "Figure 3b summarizes the extracted QTLS,0 for the widest resonators H1–H3 (20 µm gap) across eight devices"

**Internal evidence.** Fig. 3b axis and legend list D1, D2, D3, D4, D5, D8, D10. D6 and D7 are absent and the exclusion is not stated at that point.

**Literature.** Not applicable.

**Alternatives.** D9 has no base-temperature power data (Sec. S7), so eight would fit D1-D8 or similar.

**Standard practice.** State exclusions (P-19).

**Strongest reading.** Seven devices are shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** Correct the count or add the missing devices.
- **Summary:** The panel shows seven devices.

### B-06: Extraction methods agree

**Claim (verbatim).** "The extracted QTLS,0 is comparable to that obtained from power-dependent measurements at base temperature, with the latter yielding slightly higher values"

**Internal evidence.** Fig. S13: D5 H2 4.3 against 1.55×10⁶ (factor 2.8), H3 3.5 against 1.95 (1.8), H1 equal. D3 temperature-sweep values are about 1.7 below the power-sweep values while its 3He values are above them. D1 is close.

**Literature.** Crowley et al. find two methods agree on average within 2.6σ, so method spread is a known effect [C-001].

**Alternatives.** Different fit functions (Eq. 1 against Eq. 3) and parameter correlations.

**Standard practice.** Quote method spread as a systematic (P-16).

**Strongest reading.** The methods agree to within a factor of about three, and often much better.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S13, S9, S11
- **Would settle it:** Fit power and temperature data jointly and report the spread.
- **Summary:** Method differences reach factors of 1.8-2.8 for some resonators.

### B-07: Loss tangent 1.64×10⁻³ for the optimized surface

**Claim (verbatim).** "we use tan δeff ≈ 1.64 × 10−3 , obtained from Eq. 13 for the optimally cleaned surface of device D5"

**Internal evidence.** From values and error bars in the drawing of Fig. S7f, a weighted fit with residuals in QTLS,0 (as Sec. S8 describes) gives 1.8×10⁻³ with reduced χ² ≈ 6; relative-error weighting gives 1.62×10⁻³ (χ² ≈ 4), close to the paper's line, whose own residuals give χ² ≈ 7. Without H2 and H3 the fit gives 3.3×10⁻³ (χ² ≈ 0.1); H2 and H3 alone 1.6×10⁻³. Sec. S8 says uncertainties are scaled by χ², which widens the error but leaves the value following H2 and H3.

**Literature.** No outside source needed.

**Alternatives.** H2 and H3 may truly be better (spatial variation); or their QTLS,0 is overestimated by the power fit, as their temperature-sweep values (1.55, 1.95×10⁶) suggest.

**Standard practice.** A fit with χ² this far above one does not determine one parameter (P-20, P-27).

**Strongest reading.** 1.64×10⁻³ is what a weighted fit dominated by H2 and H3 returns; most D5 resonators give about 3×10⁻³.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S7f; Fig. S6a; Table S3
- **Would settle it:** Refit D5 with method-to-method spread in the errors, or remeasure H2 and H3 and a second chip.
- **Summary:** One loss tangent does not describe D5: five of seven resonators give about 3×10⁻³. The value is used only for the qubit estimate.

### B-08: Bulk loss bound

**Claim (verbatim).** "combined over all devices, δ0 is consistent with zero and is bounded by δ0 < 0.8 × 10−7"

**Internal evidence.** Sec. S8 says the offset fit is "not shown"; no confidence level or combination method is given. Device values "take both signs" beyond their uncertainties, which indicates the errors are underestimated.

**Literature.** Crowley et al. fit a bulk tan δ of (1.5±0.2)×10⁻⁷ for their sapphire [C-001], above this bound.

**Alternatives.** A scatter-dominated average would give a bound that is too tight.

**Standard practice.** Show the fit (P-22).

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. S8
- **Would settle it:** Show the offset fits and state the confidence level.
- **Summary:** The fit behind the bound is stated as not shown.

### B-09: Nb-seeded sample broadly comparable

**Check.** D10 tan δeff 2.7×10⁻³ lies inside the Ti-seeded range. The same sentence says one sample does not support a systematic comparison.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One device with tan δeff 2.7×10⁻³, inside the Ti range; the single-sample limit is stated.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-07
- Registry changes made in this phase: none
