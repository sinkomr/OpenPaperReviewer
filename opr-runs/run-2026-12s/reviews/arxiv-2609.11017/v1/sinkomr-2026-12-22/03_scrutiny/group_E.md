# Scrutiny, group E: Model and mechanism

### E-01: Magnetization input

**Claim (verbatim).** "The value of Ms used in the simulation is consistent with the values reported for samples in which the magnetization lies into the plane [22, 23]." (p. 4)

**Internal evidence.** Only MS(280 K) = 600 kA/m is given. MS at 190 K, Ku, Ks and the transport coefficients are not.

**Literature.** Ref. [22] states that for all compositions from 12 to 34% the magnetization lies perpendicular to the plane, so it reports no in-plane sample; its Fig. 2 (axis labelled vol %) gives about 250 kA/m at 16% and 560 kA/m at 12% Tb [C-002]. The abstract of [23] (8–12 at.% Tb, more Co-rich than the estimated 15 at.% here) reports an in-plane to out-of-plane reorientation, so some of its films are in-plane; it gives no magnetization values and the full text was not accessible [C-010]. The growth study [C-001] (Figs. 4, 6b) gives about 200 ± 20 kA/m near room temperature and about 100 ± 20 kA/m at 190 K for its 0.91 nm film, which it finds perpendicular.

**Alternatives.** The film here may differ from the earlier 0.91 nm film (different substrate oxide, and it behaves as easy-plane at 280 K). Then its magnetization has not been measured.

**Standard practice.** Model inputs that set the anisotropy balance should be measured on the film (P-16).

**Strongest reading.** 600 kA/m is an assumed input of a size that other Co-rich Tb-Co films can have.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-010; C-001
- **Would settle it:** Magnetometry of this film at 190 and 280 K, then a refit; quote the values taken from [23].
- **Summary:** [22] reports only perpendicular films and [23]'s values were not accessible; the film's own magnetization is unmeasured and the cited sister film has about 200 kA/m.

### E-02: Model reproduces the full angular response

**Claim (verbatim).** "A simplified macrospin model reproduces the full angular response across the transition" (Abstract)

**Internal evidence.** θH = ±90° and φH = 0°/180° are nominally the same field, ±x. ρxy (µΩcm, ±0.02–0.03):

| | polar, ±90° | in-plane ±x | in-plane ±y | dashed model, polar ±90° |
|---|---|---|---|---|
| 280 K | +0.03, −0.03 | +0.09, −0.09 | +0.01, −0.03 | ±0.09 |
| 190 K | +0.16, −0.13 | +0.55, −0.55 | +0.2, −0.2 | ±0.5 |

ρxx at θH = ±90° is 155.93 (280 K) and 155.73 (190 K), against 156.15 and 155.96 along ±x and 155.94 and 155.69 along ±y. So the polar data differ from the in-plane data and from the model's ρxy at ±x at both temperatures, and lie closer to the in-plane values for ±y. The model's ρxy at ±90° sits at the ±x values, its ρxx there at the ±y value. One parameter set in the stated geometry cannot give both. Also, Fig. 2a,b show ρxx residuals of a few 0.01 µΩcm, only 190 and 280 K are modelled, and no goodness of fit is given.

**Literature.** No outside source is needed beyond those in the basis line.

**Alternatives.** The polar sweep was taken in or near the y–z plane, not x–z as stated (would account for ρxx and roughly for ρxy, but then Fig. 2's model ρxy is not for that plane); an angle-zero offset (ρxy, not ρxx); hysteresis or drift. The paper addresses none.

**Standard practice.** Data taken at the same field, temperature and direction should agree (P-6).

**Strongest reading.** With separately plotted curves, the model describes the overall shapes of the sweeps, and the in-plane data well.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a-d, 3a-d
- **Would settle it:** State the rotation planes and angle calibration, overlay the shared field points, and refit all sweeps at once with one parameter set.
- **Summary:** Two temperatures only; where the two geometries nominally share a field they disagree at both temperatures, and the polar ρxy misses the model there.

### E-03: Origin of the in-plane AHE

**Claim (verbatim).** "the observed AHE contribution during in-plane field rotation originates from the tilt of the uniaxial anisotropy axis" (p. 4; abstract; p. 5)

**Internal evidence.** Calculation from the paper's own polar sweeps: near θH = 90° ρxy changes by about 0.022 µΩcm per degree at 280 K and 0.095 µΩcm per degree at 190 K. The in-plane first harmonics (0.089 and 0.57 µΩcm) thus correspond to an out-of-plane field angle of about 4° and 6° (uncertainty about 2°), compatible with one misalignment at both temperatures. The model agreement does not test alignment, since θK and φK were chosen to fit. In favour of a tilt: the ratio of first harmonics (6.4) is nearer the model's (about 7) than the slope ratio (about 4) that misalignment alone would give, a weak discrimination. The polar sweeps are no independent check: at ±90° they carry only about a third of the in-plane ±x signal at both temperatures (E-02). If they were in x–z as stated, the two runs differ by roughly 3–4° in effective field elevation.

**Literature.** Studies of in-plane Hall signals treat a small field misalignment as a standard source of a one-fold, field-odd term [C-005]; tilt studies quote the angle uncertainty explicitly [C-008].

**Alternatives.** Tilted rotation plane or sample mount (not excluded; same cos(φH - φ0) form, with φ0 arbitrary); thermoelectric terms (not tested); tilt (consistent with fit). A combination is also possible, so θK = 5° is not separated from alignment.

**Standard practice.** Field-strength dependence (at high field a tilt-induced mz falls while a misalignment-induced mz saturates), remounting the sample, or alignment on the ordinary or anomalous Hall signal (P-15).

**Strongest reading.** The in-plane data are consistent with a tilted-axis macrospin; a tilt may account for part or all of the signal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 2d, 3c, 3d; C-005; C-008
- **Would settle it:** First harmonic versus field magnitude from about 0.6 T to the highest field available, plus a remount at 180° and a stated alignment bound.
- **Summary:** Field misalignment of a few degrees would give a signal of this size; no measurement excludes it.

### E-04: Fitted angles

**Claim (verbatim).** "The best results were obtained for a deviation of the anisotropy axis η̂ from ẑ into the ẑ-x̂ plane of θK = 5◦ at both temperatures, consistent with previous reports [10, 11]." (p. 4)

**Internal evidence.** The text puts the tilt in the z-x plane and also gives a projection at φK = 10° from x, which cannot both hold exactly. Sensitivity (this review, small-angle equilibrium, field along x): deflection = Bk sin(2θK) cos φK / [2 (B + Bk,eff)], with Bk = 2Ku/MS and Bk,eff = μ0MS - Bk. With Bk,eff ≈ +0.3 T at 280 K (from the loop saturation field, ±0.1 T), MS = 600 kA/m gives Bk ≈ 0.45 T and 2.4° at θK = 5°; MS = 200 kA/m gives μ0MS = 0.25 T, below Bk,eff, implying Ku near or below zero within the uncertainty, so little or no tilt signal. The fit therefore rests on MS.

**Literature.** Earlier values: 4° on thinner-Tb films [C-001], 5° in a related junction study [C-004].

**Alternatives.** None that changes the verdict.

**Standard practice.** See P-13, P-2.

**Strongest reading.** A tilt of a few degrees is plausible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-001; C-004
- **Would settle it:** Quote fit method, uncertainties and all parameters.
- **Summary:** 5° is near earlier values, but has no uncertainty or procedure and depends on the assumed MS.

### E-05: Easy plane at 280 K, easy axis at 190 K

**Check.** The sign of the effective anisotropy follows from the loops; the individual constants are not reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The sign of the effective anisotropy follows from the loops; the individual constants are not reported.

### E-06: Deflection and signal ratio

**Claim (verbatim).** "Consequently, the AHE signal increases by nearly a factor of five." (p. 5)

**Internal evidence.** 0.57/0.089 = 6.4; 0.3/0.05 = 6; sin 17°/sin 3° = 5.6. The text quotes 3° at 280 K while the dotted curve reaches about 2.4°.

**Literature.** No outside source is needed beyond those in the basis line.

**Alternatives.** None that changes the verdict.

**Standard practice.** See P-4.

**Strongest reading.** The signal is about six times larger at 190 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3d
- **Would settle it:** Quote the fitted amplitudes.
- **Summary:** First harmonics differ by about 6.4; the quoted mz values by 6.

### E-07: Larger signal at φK = 45°

**Claim (verbatim).** "increasing the φK , for example to 45◦ through device design and lithographic patterning, is expected to significantly improve the transverse resistivity signal" (p. 5)

**Internal evidence.** ρxy(φ) = A cos(φ - φK) + P sin 2φ with A, P from Fig. 3c (0.089, 0.115 µΩcm): maximum 0.190 (φK=10°) and 0.204 (45°); peak-to-peak 0.36 and 0.33. At 190 K (0.57, 0.14): 0.66 and 0.71; 1.24 and 1.14. A one-fold and a two-fold term cannot be "in phase" at all angles. Assumes A and P do not depend on φK, as for an isotropic AMR; the simulations referred to are not shown.

**Literature.** No outside source is needed beyond those in the basis line.

**Alternatives.** None that changes the verdict.

**Standard practice.** See P-4.

**Strongest reading.** One of the two signed extrema grows slightly.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3d, 3f
- **Would settle it:** Show the simulation.
- **Summary:** Superposing the measured harmonics gives only about +7% in peak value and a smaller peak-to-peak.

### E-08: Other ways to raise Mz

**Claim (verbatim).** "A similar enhancement could be achieved by reducing the external magnetic field or increasing the Tb layer thickness, both of which favor a larger Mz ." (p. 5)

**Internal evidence.** At lower field domains may form, and thicker Tb moves the film toward compensation.

**Literature.** No outside source is needed beyond those in the basis line.

**Alternatives.** None that changes the verdict.

**Standard practice.** Nothing further required.

**Strongest reading.** A lower field raises mz within the macrospin model.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Field and thickness series.
- **Summary:** Neither field nor thickness was varied or simulated.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
