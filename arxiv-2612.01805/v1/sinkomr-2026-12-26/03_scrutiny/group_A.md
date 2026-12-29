# Group A: Samples and measurement

### A-01: Film thicknesses set by CMP

**Claim (verbatim).** "To obtain thinner LN films, the thickness of the samples was further reduced from 5 µm to 3–70 nm by chemical mechanical polishing (CMP)." (Sec. methods, p. 1-2)

**Internal evidence.** No thickness measurement appears anywhere. The nominal values 8, 12, 20, 50 and 70 nm carry no uncertainty. The range is given as 3-70 nm here and 8-70 nm elsewhere, and no 3 nm data are shown.

**Literature.** Surface-activated bonding of LiNbO3 to Si can leave an amorphous interlayer (5 nm in one Fe-containing process [C-010]); the paper states neither its bonding process nor its interface.

**Alternatives.** Actual thickness may differ from nominal by several nm after removing about 5 µm by polishing; an interlayer would add series thickness. Nothing in the paper excludes either.

**Standard practice.** Thickness measured per film with uncertainty (P-2, P-12). This is needed: a few nm changes heff and Pr(h) materially below 20 nm.

**Strongest reading.** Films were prepared by CMP to nominal thicknesses that are not verified in the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 1-2; C-010
- **Would settle it:** Cross-section TEM (or XRR/ellipsometry calibrated against TEM) under the measured electrodes of each thickness, with the LN/Si interface resolved.
- **Summary:** No thickness measurement, uncertainty or uniformity is reported for any film.

### A-02: Crystal quality and smoothness

**Claim (verbatim).** "Compared with previously reported samples, ours exhibit higher crystalline quality and smoother surfaces" (p. 2)

**Internal evidence.** Asserted only. No structural or surface data.

**Literature.** The cited works describe other growth routes; they cannot measure these films.

**Alternatives.** Single-crystal starting material does not fix the quality after deep polishing.

**Standard practice.** A comparison needs a measured value on both sides.

**Strongest reading.** The starting material is single-crystal LN, unlike the polycrystalline films in some cited work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2
- **Would settle it:** Rocking-curve widths and AFM roughness for the thinned films, set beside the cited values.
- **Summary:** No XRD, AFM, TEM or roughness value is given for these films.

### A-03: PUND removes leakage and non-switching current

**Claim (verbatim).** "To eliminate the influence of leakage currents and other non-switching currents on the Pr measurements, the positive-up-negative-down (PUND) method was employed" (p. 2)

**Internal evidence.** The subtraction logic is stated. Pulse amplitude, width, delay, instrument and the factor converting switched charge to Pr are not. The reset, P, U, N, D order is shown in Fig. 1b. No current trace is shown.

**Literature.** Loops can arise without ferroelectric switching [C-012], which is why the transients matter.

**Alternatives.** Leakage that differs between first and second pulse, or relaxation between pulses, survives subtraction. +Pr and −Pr differ (8.8/7.9, 11.5/1.3 µC/cm2 at 8 nm), which a closed switching cycle of one domain population does not give by itself.

**Standard practice.** P-9: show transients and separate leakage, above all where the text reports large leakage.

**Strongest reading.** PUND was used and removes the reproducible non-switching part; the size of any residue cannot be judged.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. 1b
- **Would settle it:** Raw P, U, N, D current transients per thickness, with amplitude, width, delay and the P−U to Pr conversion.
- **Summary:** PUND cancels currents common to both pulses, but no transients, timing or amplitude are shown to verify it.

### A-04: Hysteresis loops of Fig. 2a,b

**Claim (verbatim).** "Figures 2(a) and 2(b) show the hysteresis loops plotted from the experimental results, together with the corresponding polarization-switching voltages E+ and E−." (p. 2; Fig. 2a,b)

**Internal evidence.** The ten curves have no data points, no noise, exactly flat plateaus with no dielectric slope and the same sigmoidal step. PUND as described yields switched charge per pulse, not a loop against voltage, and no construction is given. Plateau heights equal the Pr values in the text. E+ and E− are not tabulated.

**Literature.** A closed charge-voltage loop alone is not evidence of switching [C-012].

**Alternatives.** The loops may be a schematic drawn from the measured Pr and switching voltages; the paper does not say.

**Standard practice.** P-4: each step from current to loop stated, and raw data shown.

**Strongest reading.** The figures summarise the reported Pr values and approximate switching voltages per thickness.

**Defence.** The Pr and −Pr values are also given in the text (p. 2) and Fig. 2c,d, so no conclusion about polarization rests on the loop shapes; what is needed is a statement of how the loops were drawn.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b; C-012
- **Would settle it:** State how the loops were built, or replace them with measured charge-voltage data.
- **Summary:** Plateaus reproduce the Pr values, but the smooth loop shapes are not measured traces and their construction is not described.

## Group A summary

- Verdicts: 0 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-04
- Registry changes made in this phase: none
