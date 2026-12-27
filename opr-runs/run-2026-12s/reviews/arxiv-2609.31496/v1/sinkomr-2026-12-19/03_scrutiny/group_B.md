# Group B: Oxidation kinetics (Fig. 1, Fig. 5)

### B-01: Exposure axis

**Claim (verbatim).** "Oxygen exposures are quoted in Langmuir units (1 L = 10⁻⁶ torr·s)." (Sec. 2.2, p. 3; exposure axes of Figs. 1, 3, 5)

**Internal evidence.** The definition is standard. The test is whether the oxygen found in the film at the lowest exposures can have arrived in the stated dose. Calculation (units in each step; assumptions flagged):

1. Hertz–Knudsen flux for O2 at 300 K and 10⁻⁶ torr: F = P / √(2π m k T) with P = 1.333 × 10⁻⁴ Pa, m = 32 × 1.661 × 10⁻²⁷ kg, kT = 4.14 × 10⁻²¹ J. This gives F = 3.58 × 10¹⁸ m⁻² s⁻¹ = 3.6 × 10¹⁴ molecules cm⁻² s⁻¹. One Langmuir therefore delivers 3.6 × 10¹⁴ O2 = 7.2 × 10¹⁴ O atoms cm⁻² at most (sticking coefficient 1). 0.1 L delivers at most 7.2 × 10¹³ O atoms cm⁻², about 0.065 of the 1.1 × 10¹⁵ atoms cm⁻² of an hcp Zr(0001) layer (a = 3.232 Å; recalled value).
2. Oxygen in the film at the first point of the 1e-8 torr series (0.1 L), from Fig. 5: Z1 8.4 Å, Z2 11.3 Å (Z2 minus its 3.3 Å 0 L offset: 8.0 Å). The Zr density of ZrO2 is 2.78 × 10²² cm⁻³ (ρ = 5.68 g cm⁻³, M = 123.2; recalled values), so 8.4 Å holds 2.3 × 10¹⁵ Zr cm⁻². At O/Zr ≈ 0.9 for the measured mix of states (O/Zr between 0.7 and 1.0, assigned from the Table 2 speciation at saturation), that is 2.1 × 10¹⁵ O cm⁻² for Z1 and 2.0 × 10¹⁵ for Z2 (increment). Ratio to the delivered dose: ≈ 29 (Z1) and 28 (Z2 increment); 39 for Z2 as plotted.
3. The same check from the O at.% route, independent of thickness: at 0.1 L, Fig. 1 gives Z1 O ≈ 24.5 at.%, so O/Zr = 0.32 in a depth λ = 18 Å containing 4.3 × 10²² cm⁻³ × 1.8 × 10⁻⁷ cm = 7.7 × 10¹⁵ Zr cm⁻²; O ≈ 2.5 × 10¹⁵ cm⁻², ≈ 35 times the dose.
4. At 1 L, 1e-7 torr: Z1 8.1 Å, Z2 14.0 Å need 2.0 and 3.5 × 10¹⁵ O cm⁻² (O/Zr ≈ 0.9) against 7.2 × 10¹⁴ delivered: factors 2.8 and 4.9. At 10 L, 1e-6 torr: Z1 11 Å, Z2 16.5 Å need 2.7 and 4.1 × 10¹⁵ O (O/Zr ≈ 0.9) against 7.2 × 10¹⁵ delivered: factors 0.4 and 0.6, so possible with a sticking coefficient above about 0.6 for Z2. At 10 L, 1e-8 torr: factors 0.4 and 0.5, possible.

So the end points are compatible with the dose; the first points at 1e-8 and 1e-7 torr are not (a factor of 3–40). Sticking coefficient cannot exceed 1. Sensitivity: the ratio at 0.1 L scales linearly with the assumed Zr density and O/Zr; even with O/Zr = 0.3 and the atom density 30% lower the ratio stays above 7.

**Literature.** [6] (record matches; not opened beyond metadata; its title concerns the first 0.5 monolayer on Zr(0001)) is the paper's own reference for the first stage. [3] (C-004, abstract) puts chemisorption below 2 L and oxide nucleation between 2 and 60 L.

**Alternatives.** (a) The pressure gauge reads low at the sample by a factor of tens (a doser pointed at the sample, or an uncorrected gauge); (b) background gas adsorbed during acquisition (0.3–0.9 L per cycle, A-03) contributes much more than the 0.1 L step; (c) the oxygen was present before the step (A-02); (d) the thickness and O at.% overstate the film (A-05). Nothing in the paper separates these.

**Standard practice.** State the gauge, its correction and position, and check the dose by a coverage calibration (P-5, P-15, P-28).

**Strongest reading.** The exposures of 10 L and above are consistent with the oxygen found. The values at and below 1 L (1e-7) and 0.1 L (1e-8), as labelled, cannot be reconciled with the quoted dose, so any conclusion that uses the exposure axis at the low end (first-stage kinetics, "earliest stage") rests on an exposure scale that has not been checked.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5 (0.1 L point at 1e-8 torr), Fig. 1 (0.1 L point), Sec. 2.2 (p. 3); reviewer calculation shown above
- **Would settle it:** the gauge type, location and correction, and a dose calibration, for example the coverage after a small dose of CO or O2 at a known sticking coefficient.
- **Summary:** The oxygen in the film at 0.1 L (1e-8) and 1 L (1e-7) exceeds the dose by 3–40 times.

### B-02: Three-stage uptake with saturation

**Claim (verbatim).** "the atomic percentage of oxygen at the surface increased with exposure in three well-defined stages: a fast initial uptake, a slower second stage, and a final saturation stage in which no further change was observed within the exposure range studied" (Sec. 3.1, p. 4)

**Internal evidence.** Fig. 1 shows monotonic uptake and plateaus for O at.% of Z1 and Z2 at 1e-8 and, less clearly, at 1e-7 torr. At 1e-6 torr the first stage is not resolved (the paper says so, p. 4) and the series has six points from 10 to 100 L. The 1e-8 torr series has 9 points, of which one lies before the knee. Saturation: Z2 at 1e-7 torr still rises from ≈ 55 to ≈ 61 at.% between 10 and 30 L; the thickness of both samples is still rising at 1e-7 and 1e-6 torr (Z2 at 1e-6: ≈ 16.5 Å at 10 L, ≈ 19.5 Å at 70–100 L; Fig. 5), so "no further change" fits O at.% for 1e-8 only. The figures have no error bars, but the 2–3% noise (Sec. 2.3) is small against the stage steps.

**Literature.** [3] (C-004, abstract) reports a three-stage sequence with limiting thickness 1.5–2 nm on polycrystalline Zr.

**Alternatives.** A single logarithmic rise (B-03) would also look like fast, slower and flat stages on a log axis with a few points.

**Standard practice.** For a stage assignment, three or more points per stage and a stated criterion.

**Strongest reading.** Monotonic uptake with a slowing rate in all series; a clear plateau at 1e-8 torr for O at.%; at 1e-7 and 1e-6 torr only two stages are resolved and the uptake is still rising at the last point.

- **Headline:** no. The three-stage description is descriptive, tier-1 and consistent with [3]; no other claim depends on it, and the paper's conclusions rest on the orientation comparison. This is why the Phase 0 headline entry H2 is not carried as headline.
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. 5, Sec. 3.1 (p. 4, "too fast to be resolved")
- **Would settle it:** a denser exposure series from 0.01 L at 1e-6 torr, with a criterion for stage boundaries.
- **Summary:** Three stages are seen at 1e-8 torr; at 1e-7 and 1e-6 torr fewer stages are resolved and the uptake is still rising.

### B-03: "Consistent with a logarithmic-type law"

**Claim (verbatim).** "This behavior is consistent with a logarithmic-type oxidation law, as expected for metal oxidation at low O2 pressure and room temperature [1,13]." (Sec. 3.1, p. 4)

**Internal evidence.** No fit to a logarithmic (or inverse-logarithmic) law is shown, and Fig. 1 and Fig. 5 use a log axis with a "0" tick, so the eye cannot judge linearity in ln t. Fig. 5 shows thickness steps between neighbouring points of about 1 Å in both directions (Z1, 1e-8: 8.4 → 6.9 → 7.6 Å), so a fit would need the uncertainty to be stated. The claim is hedged ("consistent with"), and any sub-linear rise is consistent with a logarithmic law.

**Literature.** [1] (record matches; not opened) and [13] (record matches; a review of high-temperature corrosion; not opened) are cited for the expectation. Neither was opened in this run.

**Alternatives.** Island nucleation and lateral growth, Cabrera–Mott kinetics and Elovich-type kinetics also give sub-linear, saturating curves.

**Standard practice.** A fit of d against ln(exposure) with a goodness-of-fit and a statement of the exposure range (P-11).

**Strongest reading.** Uptake is sub-linear in exposure and saturating, which a logarithmic law describes; the data do not test the law.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.1 (p. 4); Fig. 1, Fig. 5 (no fit shown)
- **Would settle it:** a fit of the thickness or O at.% against ln(exposure) with residuals for each series.
- **Summary:** The statement is hedged but no law is fitted; any saturating curve would qualify.

### B-04: Saturation O concentrations

**Claim (verbatim).** "approximately 42% at. O for Z1 versus 54% at. O for Z2 at 1×10⁻⁸ torr; 50% versus 61% at 1×10⁻⁷ torr; and 57% versus 65% at 1×10⁻⁶ torr" (Sec. 3.1, p. 4)

**Internal evidence.** The last points of Fig. 1, read from the 400 dpi crop, are Z1 ≈ 42.5, 50, 57 and Z2 ≈ 54, 61, 65.5 at.% (± 1). The text values agree with the figure. The differences are 11.5, 11 and 8.5 percentage points, against the stated 2–3%. Three caveats: (i) the final exposures differ between series (10, 30, 100 L), and at 1e-7 torr Z2 is still rising, so "saturation" is an end value (B-02); (ii) the absolute values exceed what the Zr 3d speciation allows by 20–50% (A-05); (iii) the Z2 start is not 0 (A-02), so the end-value difference includes a 5 at.% offset in two of three series (Z2 0 L O ≈ 6.5–7 at.% against Z1 ≈ 0–2).

**Literature.** Not applicable.

**Alternatives.** The ordering Z2 > Z1 survives a constant multiplicative error in sensitivity factors, which would scale both specimens alike; it would not survive an orientation-dependent surface species (OH or water uptake) in the O 1s signal.

**Standard practice.** As in A-05.

**Strongest reading.** At the last exposure of each series the O 1s/Zr 3d intensity ratio is higher for Z2 than for Z1 by about 8–11 percentage points. The absolute percentages are not reliable to the quoted level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 (last points), Sec. 3.1 (p. 4)
- **Would settle it:** the O 1s spectra for both specimens at the last exposure of each series.
- **Summary:** The quoted values match Fig. 1; the ordering is clear, the absolute values and "saturation" are not.

### B-05: Z2 takes up oxygen faster and to a greater extent

**Claim (verbatim).** "the near-prismatic sample (Z2) incorporated oxygen faster and to a greater extent than the basal sample (Z1) in every case" (Abstract, p. 1)

**Internal evidence.** The "greater extent" half is clearly visible. In Fig. 1, Z2 O at.% exceeds Z1 at every exposure step after 0 L in all three panels, by about 6–15 points; Table 2 gives a lower metallic fraction for Z2 at saturation (52.0 against 63.7, 43.8 against 59.6, 39.4 against 55.0). These are 4–5 times the quoted 2–3% for the end values. Table 3 and Fig. 5 give a larger computed thickness for Z2 by 4.0, 6.0 and 6.2 Å at saturation. Three points narrow it. (1) The Z2 start is not clean at 1e-8 and 1e-7 torr (A-02): the thickness gain from 0 L to saturation is 10.1 Å (Z1) against 10.8 Å (Z2) at 1e-8 torr, within the ±2 Å of Table 3, and 11.4 against 15.1 Å at 1e-7 torr; only at 1e-6 torr, where both start at 0 in Figs. 3 and 5, is the full 13.1 against 19.3 Å gain a clean comparison. (2) The ±2 Å of Table 3 is unexplained (statistical or systematic); if it is independent for each specimen, the 4.0, 6.0 and 6.2 Å differences are 1.4, 2.1 and 2.2 standard deviations (computed: difference ÷ 2√2 Å). Systematic factors common to both specimens would cancel in the difference. (3) "Faster" is not extracted: no rate is computed, the first point of each series is at 0.1, 1 or 10 L, and the exposure scale at the low end is in doubt (B-01).

**Literature.** [12] (C-001, abstract) found that Zr(10-10) "oxidizes more readily" than Zr(0001) at 300–450 K, which agrees in direction. The paper does not state that agreement. [11] (C-003) reports orientation dependence of oxidation rate.

**Alternatives.** A specimen-specific surface state (A-04), a different start oxygen content (A-02), a different residual-gas exposure (A-03).

**Standard practice.** A replicate crystal of each orientation, a clean 0 L state and a stated uncertainty on the difference (P-6, P-21).

**Strongest reading.** At every pressure and at every exposure step after 0 L, the Z2 specimen shows a higher O 1s/Zr 3d ratio, a lower metallic Zr fraction and a larger computed oxide thickness than the Z1 specimen. At 1e-8 torr the thickness gain from the start state is the same within error. No rate is established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. 3, Fig. 5, Table 2, Table 3, Sec. 3.4 (p. 8); C-001
- **Would settle it:** the same series on a second specimen of each orientation, each started from a verified clean surface, with the rate extracted from time-resolved data.
- **Summary:** Z2 shows more oxygen and a thicker film at every pressure; "faster" is not measured and part of the 1e-8 and 1e-7 gap is a start-state offset.

### B-06: Difference present from the first step

**Claim (verbatim).** "In every case the difference between the two orientations was already present after the first exposure step, showing that the anisotropy in oxygen uptake sets in from the earliest stage of the interaction rather than developing only once a continuous oxide film has formed" (Sec. 3.1, pp. 4–5)

**Internal evidence.** The difference at the first measured step is visible in O at.% (Fig. 1): 24.5 against 40 (1e-8, 0.1 L), 34 against 44 (1e-7, 1 L), ≈ 48 against ≈ 55 (1e-6, 10 L). But (1) the first step is 0.1 L only at 1e-8 torr; at 1e-7 and 1e-6 torr it is 1 and 10 L, which lie beyond the 2 L that [3] (C-004) gives for the chemisorption stage, so these points cannot show the "earliest stage"; (2) part of the first-step difference was there before dosing (A-02: Z2 O 6.5–7 at.% at 0 L in two panels; the Z2 – Z1 difference at 0 L is about 4.5 points at 1e-8 torr and ≈ 7 points at 1e-6 torr, against 15.5 and ≈ 7 points at the first step, so at 1e-6 torr the whole first-step difference equals the 0 L difference); the thickness gain at the first step at 1e-8 torr is 8.4 Å (Z1) against 8.0 Å (Z2 minus 3.3 Å), identical within error, while the O at.% gain differs (22.5 against 33.5 points), so the two measures disagree on whether the first-step uptake differs; (3) the dose of the first step cannot be reconciled with the oxygen found (B-01). "Rather than developing only once a continuous oxide film has formed" is not tested: no coverage-resolved data below 0.1 L are given.

**Literature.** [6] studied 0–0.5 monolayer on Zr(0001) (record only).

**Alternatives.** A start-state offset (A-02); background gas (A-03); an exposure scale in error (B-01).

**Standard practice.** Dose steps below 1 L at the highest pressure, a clean 0 L state for every series.

**Strongest reading.** At the first measured exposure of each series the Z2 specimen already has a higher O 1s/Zr 3d ratio than Z1; for 1e-8 torr and 0.1 L the thickness-based gain is the same for both. The first measured step at 1e-7 and 1e-6 torr is above the chemisorption range, so it cannot show the earliest stage.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1, Fig. 3, Fig. 5, Sec. 3.1 (pp. 4–5), Sec. 3.4 (p. 8); C-004
- **Would settle it:** a clean-surface 0 L spectrum for each series, doses below 0.1 L at 1e-8 torr, and thickness increments with uncertainty.
- **Summary:** A first-step difference exists in O at.%, but part was present before dosing and the thickness gain at 0.1 L is equal.

### B-07: "Reproduced independently"

**Claim (verbatim).** "The same orientation-dependent ordering was reproduced independently at all three O2 pressures studied, spanning two orders of magnitude, providing an internal consistency check." (Sec. 3.1, p. 5)

**Internal evidence.** The three series use the same two specimens (Sec. 2.1; one Z1 and one Z2), the same instrument and presumably the same sputter-and-expose protocol, with the surface re-prepared between series (not stated). They are repeat measurements on the same pair, so they test that the ordering does not depend on the dose rate and the surface re-preparation. A specimen-specific property (surface roughness, tilt, a systematic position difference, an impurity) would reproduce at every pressure. Independence is also limited by shared analysis (Zr 3d and O 1s from one spectrometer, one fit protocol). The three series differ in their exposure ranges (10, 30, 100 L), so they sample different points of the curve and are not exact replicates.

**Literature.** Not applicable.

**Alternatives.** Specimen-specific effects (A-04).

**Standard practice.** Independent specimens, not repeat series on one specimen (P-6, P-20).

**Strongest reading.** The ordering Z2 > Z1 repeats over three dose series on the same two specimens. It was not tested on independent specimens.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1 (pp. 2–3), Sec. 3.1 (p. 5)
- **Would settle it:** a second crystal of each orientation, prepared independently.
- **Summary:** The three series repeat one specimen pair; this checks the dose dependence, not independence of specimens.

## Group B summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05
- Registry changes made in this phase: none
