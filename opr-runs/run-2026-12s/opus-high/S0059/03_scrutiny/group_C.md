# Group C: Quantitative analysis

Recomputations in this group use only the paper's inputs (SI-3): ρCu,bulk = 1.68 × 10⁻⁸ Ωm, ρPt,bulk = 1.06 × 10⁻⁷ Ωm, ℓCu = 39 nm, ℓPt = 10 nm, tPt = 2 nm. Calculations are this review's; script logic: ρ(d) = ρ0(1 + 3ℓ/8d), Rs = ρ/t, f_Cu = Rs,Pt/(Rs,Cu + Rs,Pt), and the full Fuchs–Sondheimer expression for p = 0, ρ0/ρ = 1 − (3/2κ)∫₁^∞(t⁻³ − t⁻⁵)(1 − e^(−κt))dt, κ = d/ℓ (standard form, taken from recollection, not from an opened source).

| tCu (nm) | Rs,Cu linear (Ω) | f_Cu linear | Rs,total linear (Ω) | f_Cu full FS |
|---|---|---|---|---|
| 1 | 262 | 0.37 | 96 | 0.44 |
| 2 | 70 | 0.69 | 48 | 0.72 |
| 3 | 32.9 | 0.82 | 27.1 | 0.84 |
| 4 | 19.6 | 0.89 | 17.3 | 0.89 |
| 5 | 13.2 | 0.92 | 12.1 | 0.92 |
| 6 | 9.6 | 0.94 | 9.05 | 0.94 |
| 25 | 1.07 | 0.993 | 1.06 | 0.993 |

Rs,Pt = 152 Ω (linear), 164 Ω (full FS), 117.5 Ω (measured ρPt,Exp).

### C-01: Sheet resistances and current fractions

**Claim (verbatim).** "We find that for a 3 nm thick Cu layer, the sheet resistance is 33 Ω/square, resulting in roughly 82% of the total current flowing through Cu. Increasing the Cu thickness to 6 nm reduces its sheet resistance to 10 Ω/square, increasing the current fraction flowing in Cu to about 94%." (p. 9)

**Internal evidence.** The arithmetic reproduces: ρCu(3 nm) = 1.68 × 10⁻⁸ × (1 + 117/24) = 9.87 × 10⁻⁸ Ωm → 32.9 Ω; ρCu(6 nm) = 5.78 × 10⁻⁸ Ωm → 9.6 Ω; ρPt(2 nm) = 3.05 × 10⁻⁷ Ωm → 152 Ω; f = 152/(152 + 32.9) = 0.82 and 152/161.6 = 0.94. The numbers are model outputs, not measurements of these trilayers, and carry no uncertainty (P-3, P-4). Sensitivity: the measured CoO/Cu(3) bilayer resistivity (50.4 × 10⁻⁸ Ωm, 5× the model) would give Rs,Cu = 168 Ω and f = 0.41–0.48 (with measured or model Pt); the paper attributes the excess to oxidation of the uncapped calibration layer, which is plausible but not shown. Using bulk values at 200 K instead of room temperature changes little, because the FS increment ∝ ρ0ℓ is temperature-independent (estimate f(3 nm) ≈ 0.81; the 200 K bulk resistivities used for this are recalled, not verified). The measured R̄xx of the trilayers, which would test the split directly, is not reported, although Fig. 3 is normalised by it.

**Literature.** Inputs ℓCu (Gall [C-004]) and the FS model (Sondheimer [C-003]) were not opened in this run (records only).

**Alternatives.** Cu/Pt intermixing (≈ 2 nm overlap in Fig. S2(b)) and grain-boundary scattering would raise both resistivities; the direction of the net effect on f is not determinable from the paper.

**Standard practice.** Compare with the measured trilayer sheet resistance (P-22).

**Strongest reading.** Within the simplified FS model with the stated inputs, f_Cu ≈ 82 % (3 nm) and ≈ 94 % (6 nm); not checked against the samples themselves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI-3, pp. 18–19
- **Would settle it:** the measured R̄xx of each trilayer compared with the parallel-resistor prediction.
- **Summary:** Arithmetic reproduces; values are untested model estimates, and the measured Cu(3) resistivity would give f ≈ 0.4–0.5.

### C-02: The fractions are lower estimates

**Claim (verbatim).** "These values likely represent lower estimates, since the Cu and Pt layers differ in thickness by a factor of three, and the simplified linear form of the Fuchs-Sondheimer equation tends to underestimate the resistance increase in Pt more strongly than in Cu." (SI-3, p. 19)

**Internal evidence.** Against the full p = 0 FS expression (table above), the linear form underestimates ρPt(2 nm) by 8 % and ρCu(6 nm) by 6 %, and overestimates ρCu(3 nm) by 3 %. The resulting full-FS fractions are 0.84 (3 nm) and 0.94 (6 nm) — higher than the quoted values, as claimed, but by ≤ 1.5 percentage points. The stated reason ("differ in thickness by a factor of three") is not the relevant variable; the error depends on d/ℓ (0.08–0.15 for Cu, 0.20 for Pt), and the earlier statement in SI-3 that the linear form "for ultrathin films with thicknesses smaller than the electron mean free path, tends to underestimate the resistance increase" is not true for Cu ≤ 3 nm. The direction claimed holds within the model; it says nothing about deviations of the real films from FS (C-01).

**Literature.** Sondheimer [C-003] not opened; the FS expression is used from recollection, so this check is a calculation of moderate confidence.

**Alternatives.** Not applicable.

**Standard practice.** Use the full expression or measured resistances.

**Strongest reading.** Relative to the full FS model with p = 0, the quoted fractions are slightly low (≤ 1.5 pp).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: SI-3, pp. 18–19; C-003
- **Would settle it:** the measured trilayer sheet resistances.
- **Summary:** Holds within full FS by ≤1.5 pp, but the stated reason is not the controlling variable and real-film deviations are not covered.

### C-03: Reliance on calculated resistivities is a good approximation

**Claim (verbatim).** "Because of this effect we rely on the theoretically calculated resistivities when determining the current distribution in the CoO/Cu/Pt structures, which appear to be a good approximation." (SI-3, p. 19)

**Internal evidence.** Two of three calibration values agree with the model within ≈ 16–22 % (Cu(6): 4.9 vs 5.8; Pt(2): 23.5 vs 30.5 × 10⁻⁸ Ωm); Cu(3) disagrees by 5×. The "good approximation" is therefore shown for 6 nm Cu and 2 nm Pt, and assumed for 1–5 nm Cu, where the thickness argument (C-04) is decided. The trilayer R̄xx values that would test it are not reported. The measurement temperature of the calibration bilayers is not stated.

**Literature.** Not needed.

**Alternatives.** The Cu(3) excess may be partly discontinuity or interface scattering, which would also be present in the capped trilayer.

**Standard practice.** Measure the sheet resistance of each trilayer (P-22).

**Strongest reading.** The model is close for Cu(6) and Pt(2) bilayers; untested for thinner Cu.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI-3, pp. 18–19
- **Would settle it:** measured R̄xx of the 1–5 nm trilayers.
- **Summary:** Model agrees within ~20 % only for Cu(6) and Pt(2); for thinner Cu it is assumed, and trilayer R̄xx is not reported.

### C-04: Thickness trend agrees with growing current fraction in Cu

**Claim (verbatim).** "This trend is in agreement with the hypothesis that the overall MR signal strengthens due to enhanced coupling of OAM to the orbital moments in CoO as a relatively larger fraction of the current is flowing through the Cu layer." (p. 8)

**Internal evidence.** For parallel conduction with L/w = 1, the normalised transverse signal is a current-weighted sum, ΔRxy/R̄xx = Σ f_i (Δρ/ρ)_i (follows from Δσxy = Σ Δσxy,i and R̄xx = 1/σtot; calculation). With the paper's own fractions and per-layer ratios fixed by the end points (Pt-like +0.1 × 10⁻³ at 0 nm; Cu-like −7.1 × 10⁻³/0.94 = −7.6 × 10⁻³ from 6 nm), the sinusoid would cross zero at f_Cu ≈ 1.3 % (well below 1 nm) and be −2.7, −5.2, −6.2, −6.7 × 10⁻³ at 1, 2, 3, 4 nm. Fig. 3 shows +0.1, +0.05, ≈ 0, −0.3 × 10⁻³. The hysteresis, predicted at 1.0, 1.8, 2.2, 2.4 × 10⁻³ (1–4 nm), is observed at 0.35, 0.45, 0.9, 1.0 × 10⁻³. Between 4 and 6 nm, f_Cu rises from 0.89 to 0.94 (×1.06) while the sinusoid grows ×24 and the hysteresis ×2.5. The qualitative direction (both grow with tCu) agrees; the quantitative dependence does not follow the current fraction, which the paper offers as the explanation. The comparison is not sensitive to the FS details: the full-FS or 200 K fractions differ by ≤ 0.07.

**Literature.** For an interface-generated MR, Ding et al. 2022 [C-010] observe a "monotonic decrease" of the MR with Cu* thickness, attributed to "current shunting"; Chen et al. 2013 [C-001] give the standard dilution of SMR-type ratios with normal-metal thickness. Neither form is compared with Fig. 3.

**Alternatives.** Per-layer ratios that themselves depend on tCu (e.g. Cu continuity below ≈ 4 nm, an orbital diffusion length of several nm, or a thickness-dependent ordinary MR of Cu) would change the prediction; but then the current fraction is not what explains the trend.

**Standard practice.** Fit the thickness series with a stated model (P-20).

**Strongest reading.** Both normalised amplitudes grow with tCu up to 6 nm, as the fraction of current in Cu grows; the shape of the growth is not explained by the current fraction.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: SI-3, pp. 18–19; C-010
- **Would settle it:** a fit of Fig. 3 with an explicit model (current split plus orbital/spin diffusion lengths), using measured R̄xx.
- **Summary:** With the paper's own 82–94 % fractions, a current-weighted model predicts near-saturation by 2–3 nm; Fig. 3 shows ≈0 until 4 nm, then a ×24 jump.

### C-05: Saturation at 6 nm shows most current already in Cu

**Claim (verbatim).** "The saturation of the signal amplitudes observed at a Cu thickness of 6 nm, together with the absence of further enhancement at larger Cu interlayer thicknesses, indicates that beyond this point the vast majority of the current already flows through the Cu interlayer." (p. 9)

**Internal evidence.** "Saturation" rests on two points (6 and 25 nm), with no data between; both amplitudes are ≈ 25 % lower at 25 nm than at 6 nm (Fig. 3), and the 6 nm values imply an R̄xx about 2.5–3× below the paper's own resistances (B-08); with R̄xx ≈ 8–9 Ω the 6 nm amplitudes would lie below the 25 nm ones. That most current flows in Cu at 6 nm follows from the resistivities directly (C-01) and does not need the MR data. Conversely, a flat or decreasing ratio is not specific to the current fraction: for an interface-localised source, ΔRxy/R̄xx ∝ R_s,total, which falls from ≈ 9 Ω to ≈ 1.1 Ω between 6 and 25 nm (×0.12; calculation), whereas Fig. 3 drops only ×0.75. The observed near-constancy is easier to reconcile with a bulk-like Cu contribution than with an interface source alone (see D-07). The authors' own Ref. [21] [C-008], however, reports a nearly constant OMR for Cu* thicknesses of 3.7–5.5 nm with a surface-oxide source, so a weak thickness dependence is not by itself evidence against an interface source.

**Literature.** Ding et al. 2022 [C-010]: interface OREMR decreases with Cu thickness by shunting.

**Alternatives.** Bulk Cu MR (ordinary MR or orbital Hall effect in Cu) would give a near thickness-independent ratio once f_Cu → 1.

**Standard practice.** Intermediate thicknesses (8–20 nm) are needed to call a plateau (P-17, P-20).

**Strongest reading.** At 6 nm most of the current is in Cu (from C-01); the normalised MR at 25 nm is ≈ 75 % of that at 6 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-08
- **Basis:** paper: Fig. 3; paper: SI-3; C-010
- **Would settle it:** samples at 8–20 nm Cu with measured R̄xx.
- **Summary:** A "saturation" defined by two points that decrease does not test current distribution; the resistivities alone already give f_Cu ≈ 94 %.

### C-06: Consistent with Cu conductivity and supports the estimates

**Claim (verbatim).** "This behavior is consistent with the higher intrinsic conductivity of Cu compared to Pt and supports the quantitative estimates." (p. 9)

**Internal evidence.** The higher conductivity of Cu is a fact used as input (C-01); the MR data do not independently test the 82 %/94 % estimates, and the quantitative thickness dependence disagrees with a current-weighted model built on them (C-04).

**Literature.** Not needed.

**Alternatives.** As C-05.

**Standard practice.** As C-03.

**Strongest reading.** Cu carries most current at ≥ 6 nm; that the MR data confirm the estimates is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3; paper: SI-3
- **Would settle it:** comparison of the estimates with measured R̄xx.
- **Summary:** The MR data do not independently test the current-fraction estimates; their thickness dependence disagrees with them.

## Group C summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
