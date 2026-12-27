# Phase 3: Group D, Tier 3 and sputter rates

### D-01: Material sputter rates

**Claim (verbatim).** "gives 0.36 ± 0.08 nm per cycle for TaOx/Ta, 0.66 ± 0.06 nm per cycle for Pt and 0.90 ± 0.06 nm per cycle for the SiO2 substrate" (VIII-B, p.27)

**Internal evidence.** 40 region heights are fitted with four rates and four offsets; model lines in Fig. 6e follow the points with 6.5 nm RMS. Uncertainties are described. The text also states that local rates differ (bottom Pt 0.58; SiO2 0.8–1.2) and that one interval is anomalous.

**Literature.** None needed for the measurement.

**Alternatives.** The rates depend on the SIMS half-rise interfaces that assign materials to cycle ranges; the sensitivity to that is not shown.

**Standard practice.** P-2 met for statistical and jackknife terms; interface-assignment uncertainty is not propagated.

**Strongest reading.** Pooled effective rates with the stated scatter; regional rates differ by more than the quoted errors, as the text says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e,f
- **Summary:** Fit and caveats are shown.

### D-02: Anomalous slow interval in all regions

**Claim (verbatim).** "Its largest misfit lies between cycles 110 and 135, when all regions sputter two to five times more slowly than before and after, whatever material they are in" (VIII-B, p.28)

**Internal evidence.** Rates from Fig. 6e (nm per cycle; cycles 90–110, 110–135, 135–157): device 0.55, 0.32, 0.32; TE 0.35, 0.16, 0.68; BE 0.65, 0.12, 1.0; field 0.80, 0.36, 0.95. All regions are slow at 110–135. The factor depends on the window taken for "before and after": the device does not speed up until after cycle 157 (ratio about 2 against its averages over 0–110 and 135–239, 1 against 135–157), and the lines exceed 5 against some windows.

**Literature.** None needed.

**Alternatives.** A height offset in the cycle-135 datum could contribute (hypothesis). The paper says the cause was not established.

**Standard practice.** P-15: an unexplained common-mode step calls for a check of the stage datum.

**Strongest reading.** All regions are slower at cycles 110–135 than over the profile as a whole, by factors of about 2 to 7; the device stays slow to cycle 157.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e, S6
- **Would settle it:** State the intervals compared; check the cycle-135 datum.
- **Summary:** All regions slow, but the factor of two to five depends on the comparison window; the device stays slow to cycle 157.

### D-03: Steps change during the profile

**Check.** From Fig. 6e the device-TE step goes from 51 to 93 nm and device-field from 103 to 144 nm; device-BE spans about 35–91 nm. The order of the stated change is right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e
- **Summary:** Fig. 6e shows changes of this size.

### D-04: Tier 3 satisfies the model interface test

**Check.** Recomputed from Fig. 6e at the Fig. S3b interface scans: TaOx-Pt 22 vs 22.5 nm, Pt-Ti -3 vs -4 nm, Ti-substrate -6 vs -16 nm (BE line vs device). These agree with the text within reading error. The test concerns interface heights, not layer thicknesses (see D-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e, S3b, Table 2
- **Summary:** Reproduced within reading error.

### D-05: Leave-one-out surface prediction

**Claim (verbatim).** "Leave-one-out prediction of intermediate AFM surfaces gave RMS errors of 2.1–3.3 nm in the device and electrode-line interiors." (VIII-B, p.29; XI)

**Internal evidence.** Table 2 gives 2.1, 3.0 and 3.3 nm; Fig. S5(i-l) is nearly white. The leave-one-out construction is described and excludes the left-out stage. The values are region-median statistics, which VIII-B states.

**Literature.** None needed.

**Alternatives.** Leave-one-out is blind to errors common to all stages (datum, AFM z scale, registration reference); the paper says the metric tests interpolation only.

**Standard practice.** Data and code were not opened, so the numbers are not rerun.

**Strongest reading.** As written: interpolation of region-median surface height in interiors.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2, Fig. S5
- **Summary:** Table and figure agree; scope is stated.

### D-06: Tier 3 reproduces the device structure

**Claim (verbatim).** "Multi-stage AFM correction follows these changes and reproduces the structure of the device" (Abstract; VIII-B; IX)

**Internal evidence.** Interface continuity into the device and the substrate level hold (D-04, E-02). The device column gives 57/29/26/12 nm against 60/30/40/10, which the paper reports; line thicknesses are not reported. From Fig. 6e heights at the Fig. S3b interface scans (±4 nm), the TE-line TaOx/Ta (scans 85–115) is about 12 nm against 30 nominal. It is visible as a thin band in Fig. 7m beside the model panel 7i. The same procedure returns 57, 28, 26 and 13 nm for the device. Moving the lower TE interface to scan 135 adds only about 3 nm, and the trench is at most a few nm up to cycle 110. BE-line bottom Pt is about 25 nm, matching the disclosed device discrepancy. BE-line Ti (about 3 nm) falls where the trench matters, so it is not relied on.

**Literature.** Multi-stage AFM correction is established [C-011].

**Alternatives.** A thinner film on the TE line than in the device (both blanket film under top Pt, so unexpected), interface placement on the broad substrate rise, or a datum error in the slow interval; none is tested.

**Standard practice.** P-18: check layer thicknesses in every region.

**Strongest reading.** The authors can say that Section IX means by structure the continuity of the BE stack and a level substrate, and that VIII-B and XI state that accurate surfaces do not guarantee thicknesses. That narrower statement holds. The Abstract wording is unqualified, and the TE-line TaOx/Ta discrepancy is not disclosed.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: VIII-B; IX; Fig. 6e; Fig. S3b; Fig. 7i,m
- **Would settle it:** A Tier 3 thickness table for all four regions, and a FIB-TEM cross-section across the device and both lines.
- **Summary:** Layer order and continuity hold, but the TE-line TaOx/Ta comes out about 12 nm against 30 nm, unreported.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
