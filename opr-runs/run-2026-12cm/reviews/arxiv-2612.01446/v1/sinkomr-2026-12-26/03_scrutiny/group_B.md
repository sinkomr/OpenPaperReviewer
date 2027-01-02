# Group B: thermal conductivity values

### B-01: graphite test value 2800 ± 700

**Claim (verbatim).** "With this methodology, we obtained the best fit value for 𝑘2𝐷 = 2800 ± 700W. m−1 K −1." (p.4)

**Internal evidence.** Two temperatures (about 250 and 220 K) determine two free parameters (kSi, k2D), so there is no residual to test the model. The thickness is given (97 nm, Fig. S2-5) and the geometry is drawn to scale (Fig. 2-3c), and the stated power fixes the heat input, so two temperatures do determine two unknowns, with nothing left over to check the model. The zero-bias graphite map (S6-16b) shows about 40 K of structure, more than the 30 K difference used. S2-4c plots more graphite readings, scattered about the two used.

**Literature.** None needed.

**Alternatives.** An offset of a few kelvin in either reading changes k substantially.

**Standard practice.** More readings than free parameters and an uncertainty budget (P-2, P-13).

**Strongest reading.** A COMSOL fit to two points returns about 2800, if both readings are free of offsets.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; S6-16b; S8-21
- **Would settle it:** a zero-bias-corrected fit with more points than parameters.
- **Summary:** Two points for two free parameters, with zero-bias offsets larger than the difference used.

### B-02: agreement confirms the method

**Check.** Fig. 2d shows suspended graphene and graphite values from about 600 to 4900 W/m/K. A value of 2800 ± 700 near the column mean (about 2400) does not discriminate a correct method from one wrong by a factor of two (P-7). A validation needs a sample of known conductance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** a measurement on a reference structure of independently known thermal conductance.
- **Summary:** Agreement with a spread of roughly eightfold cannot validate the method.

### B-03: six points suffice

**Check.** S16 compares 2, 4, 6 and 11 points on HS1 with the interface conductivity held fixed. The best-fit k shifts by about 100 W/m/K between 4, 6 and 11 points, within the quoted uncertainty; the misfit grows with N. This supports insensitivity of the fit for this one device, model and fixed interface, not sufficiency in general (P-2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S16
- **Would settle it:** the same comparison with the interface free and on a second device.
- **Summary:** Holds for HS1 with a fixed interface parameter.

### B-04: interface value fixed independently

**Check.** S11 chooses 1.4 W/m/K from the same temperature data, by how circular the solution region looks. It is not an independent determination. S11-24 also shows the best k moving from about 1550 to about 1850 (±100, read) between interface values 1 and 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S11-24; S16
- **Would settle it:** an independent interface measurement, or marginalising k over it.
- **Summary:** The value comes from the same data by a visual criterion.

### B-05: HS1 conductivity 1650 +550/-350

**Claim (verbatim).** "we determined the in-plane thermal conductivity of the heterostructure for sample HS1 was 𝑘2𝐷 = 1650 ± 550/350 W · m−1 K −1." (p.5)

**Internal evidence.** The sample spans only 219-235 K and ΔT2D = 12 K is a model output; WSe2 error bars reach ±12 K and zero-bias offsets are larger still (A-03). The heat balance fails with the stated inputs. Q = k·t·W·(temperature gradient). The model line of Fig. 3c falls by about 8 K over the 9.6 µm suspended span (ΔT2D = 12 K includes the supported ends). W is about 31-35 µm (Figs. 1b and 2-3a, read), so Q = 1650 × 126 nm × W × 8 K / 9.6 µm ≈ 5.4-6.0 mW (about 9 mW with 12 K over 9 µm), against a stated power P = 4.6 mW, which S2 and S7 use as the microheater's electrical input. For identical cantilevers, Q/P cannot exceed θc/(θh+θc), θ the integrated Si conductivity above bath: 0.44-0.48, so Q ≤ 2.2 mW and k ≲ 700. The lower limit 1300 still needs over 4 mW. Separately, p.3 quotes 26 mW at 6 V, the bias at which HS1 was run (S6-16c).

**Literature.** Monoisotopic 10B bulk hBN measures 585 ± 80 at 300 K, and first-principles values for it are about 600 at 300 K and roughly 900 near 225 K (Fig. 3a of [C-001]; the paper's own reference curve in S7-20 is similar). 1650 is about twice the intrinsic calculation at the measurement temperature. Suspended few-layer hBN gave about 360 [C-004].

**Alternatives.** Heat-flow overestimate, Raman offsets and interface assumption each could produce it; none is excluded.

**Standard practice.** Independent heat-flow determination and a stated error budget (P-2, P-13, P-15).

**Strongest reading.** A COMSOL fit with fixed interface and out-of-plane values returns about 1650; Fig. 3b shows that the model reproduces the maps. An energy-conserving model with a 4.6 mW input could not pass this much heat through the flake, so its inputs must differ from those stated, and without the files this cannot be checked. It is not yet a measured conductivity.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p.3, p.5, Figs. 1b, 2-3a, 3c, S2, S7; C-001
- **Would settle it:** the measured heat current through HS1 (power split between substrate and flake, with and without the flake), with W, L and the COMSOL input files.
- **Summary:** Stated power cannot carry the implied heat flow, and thermometry errors exceed the signal.

### B-06: exceeds 1650 at room temperature

**Claim (verbatim).** "The thermal conductivities exceed 1650 W·.m-1·K-1 at room temperature" (Abstract)

**Internal evidence.** The only 1650 value is HS1, whose flake lies at 219-235 K (Fig. 3c); S12 says it was measured "at around -50 °C". HS2 is reported as 1180 ± 150, below 1650, so "thermal conductivities exceed" holds for no sample. 1650 is a central value with lower limit 1300. Rescaling by a 1/T to 1/T^1.3 law gives about 1100-1300 at 300 K.

**Literature.** In-plane hBN conductivity falls roughly as 1/T above about 200-300 K [C-005], [C-001].

**Alternatives.** S12 (p.38) replies that the effect of measuring cold "should be negligible", and the main text finds α near 0. The paper's own temperature-dependent model (S9-22a) gives about 2100 at 190 K against 1300 at 300 K, and HS2, whose profile spans 300 K, gives 1180 either way.

**Standard practice.** Quote k with its measurement temperature (P-9).

**Strongest reading.** One fit gives a central value of 1650 near 225 K.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3c; S12 p.38; p.6; S9-22a
- **Would settle it:** a determination with the flake at 300 K.
- **Summary:** The value was obtained near 225 K, and the other sample gives 1180.

### B-07: significantly higher than previous reports

**Claim (verbatim).** "significantly higher than in previous reports" (Abstract)

**Internal evidence.** The comparison (p.6) uses 630, 585, 751 ± 340 and 1009 ± 313. Taken at face value, the lower limit 1300 clears every value except the upper end of 1009 ± 313 (1322), by a margin of only 22; HS2's 1180 ± 150 overlaps it. The comparison therefore fails mainly because 1650 itself is not established (B-05) and was not measured at 300 K.

**Literature.** 1009 ± 313 is a suspended 11B monolayer value [C-002]; 751 ± 340 is natural monolayer [C-003]; 585 ± 80 is bulk 10B [C-001].

**Alternatives.** The excess may be a measurement bias (B-05).

**Standard practice.** Compare at matched temperature with overlapping uncertainties stated (P-15).

**Strongest reading.** The fitted central value is numerically above the cited ones.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: p.5, p.6; Fig. 3d; C-001; C-002; C-003
- **Would settle it:** a validated k at 300 K with uncertainty, compared at the same temperature.
- **Summary:** It rests on a value that is not established and was measured near 225 K.

### B-08: HS2 conductivity 1180 ± 150

**Claim (verbatim).** "we fitted our data with 𝑘2𝐷 = 1180 ± 150W. m−1 K −1 (corresponding to α=0)." (p.6)

**Internal evidence.** With t = 22 nm, W ≈ 10 µm (Fig. 2-3b, ±2 µm), L = 9 µm and ΔT = 216 K, Q = 1180 × 22 nm × 10 µm × 216 K / 9 µm = 6.2 mW, equal to the whole stated P = 6.2 mW, while the cold Si is only about 23 K above the 157 K bath against 243 K for the hot Si. Identical cantilevers allow at most Q ≈ 0.9 mW (k ≲ 170). So the stated power, the temperatures and k cannot all be right (using the 8 µm length of p.6 raises Q). S9-22a gives about 1900-2200 at 190 K, about twice the 10B first-principles value [C-001]. ±150 is the extent of the accepted region, not an error budget.

**Literature.** See [C-001].

**Alternatives.** The model inputs may differ from those stated; the cantilevers may differ strongly; offsets (A-03).

**Standard practice.** Closed heat balance (P-10, P-13).

**Strongest reading.** A fit returns 1180 under the model's assumptions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6, S2-3, S2-4, S9-22
- **Would settle it:** the heat current through HS2 measured independently of the fit.
- **Summary:** The implied heat flow equals the whole stated input power.

### B-09: Si conductivity agrees with literature

**Check.** Fitted kSi(200 K) of about 215-270 rescaled by the reference curve gives roughly 120-155 at 300 K, as stated. It is a fitted parameter, so agreement is a mild consistency check, not independent validation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fitted Si values are near the handbook range.

### B-10: α does not affect k

**Check.** S9-22 shows about 1000-1300 (300 K) with k(T) and about 1150-1230 without. The ranges overlap, so within the fit's resolution the statement holds, although the range with k(T) is wider.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two fits overlap.

### B-11: best fit with out-of-plane 5

**Check.** S10-23 shows no solution at 2 and solutions at 5, 10 and 20, with residuals at 20 no worse (more low-residual points). The data give a lower bound between 2 and 5, not a best value; the S10 text itself says k is unaffected above 5.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S10-23
- **Would settle it:** minimum residual versus out-of-plane k.
- **Summary:** Only a lower bound is shown.

### B-12: factor 3 over supported value is expected

**Claim (verbatim).** "there is a ratio of 3 between this value and the value obtained with the suspended flakes measured with the microheater configuration, which is reasonably expected according to the literature." (S12)

**Internal evidence.** The supported flake (91 nm, 470 W/m/K) is some hundreds of layers thick. The same note extracts a suspended/supported ratio of 1.7 for hBN; the larger ratios in its table are for one- and two-layer materials. 1650/470 = 3.5, 1180/470 = 2.5.

**Literature.** Bulk hBN measured by thermoreflectance is 420-585 [C-005], [C-001], close to 470.

**Alternatives.** Substrate scattering should matter little for a 126 nm film (my judgement); a bias in the microheater analysis is the simpler reading.

**Standard practice.** Compare like thickness and method (P-7, P-15).

**Strongest reading.** The supported value agrees with bulk literature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S12, S13; C-001; C-005
- **Would settle it:** the same suspended flake measured by a second method.
- **Summary:** The ratio expected from thin-layer data does not apply to a thick flake.

### B-13: thicker hBN conducts more

**Check.** Two devices at different temperatures, geometries and fit models cannot establish a thickness trend. The paper says further investigation is required.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S12 p.38
- **Would settle it:** several thicknesses measured with one validated method.
- **Summary:** Two confounded samples; the paper notes the trend is unconfirmed.

### B-14: due to suspended geometry and isotopic purity

**Claim (verbatim).** "This exceptional thermal performance is directly related to the large suspended sample geometry and isotopic purity, which reduces phonon scattering." (p.8)

**Internal evidence.** No size series and no natural-isotope suspended control. Only the supported thermoreflectance compares isotopes (470 against about 250 for natural hBN, S13), with flakes of different thickness (91 against 30-40 nm) and no suspended geometry.

**Literature.** Isotope purification raises bulk hBN k at 300 K by about 43 % (10B) [C-001], far less than the factor needed. The paper's "twofold" citation of isotopic graphene [47] is relative to a 50:50 mixture; against natural abundance it is 36 % [C-008].

**Alternatives.** Measurement bias (B-05).

**Standard practice.** A control varying one factor (P-5).

**Strongest reading.** Isotopic purity raises hBN conductivity moderately.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S12, S13; C-001; C-008
- **Would settle it:** natural and 10B suspended devices of matched size.
- **Summary:** No control isolates geometry or isotope.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 8 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
