# Group C: Brightness and PLQY of the MoSe2/PEA IX (Fig. 2a–c, 2f)

All PLQY values in this group come from the procedure in Supplementary Note 2, which was not supplied; the main text gives no formula, no absorptance, no collection efficiency and no uncertainty. The cross-check below uses only what the printed figures contain.

**Cross-check of the PLQY ratio (Fig. 2a against Fig. 2c, same device, 4.47 µW).** I read the vector paths of the printed spectra in Fig. 2a (energy scale fixed from the IX peak at 1.44 eV and the X⁰ peak at 1.647 eV, ±3%) and integrated: IX band (to the minimum at ≈ 1.59 eV) over the monolayer-MoSe2 X⁰ + X⁻ lines gives R = 10.8 ± 1.5. From Fig. 2c at 4.47 µW the PLQYs are ≈ 23% (IX) and ≈ 0.63% (X_A), a ratio of ≈ 36 (28–47, reading uncertainty ±15% on each point). The PLQY ratio is therefore f = 36/10.8 ≈ 3.3 (2.5–4.6) times the raw integrated-PL ratio: the paper's absorption, collection and (if included) emission-pattern corrections favour the monolayer region by that factor. Sensitivity (calculation, linear in both inputs: PLQY_IX = PLQY_XA × R × f):

| f | 1 | 1.8 | 3.3 | 6 | 10 |
|---|---|---|---|---|---|
| PLQY_IX at PLQY_XA = 0.63%, R = 10.8 | 6.8% | 12% | 22% | 41% | 68% |

The 35–38% headline values need f ≈ 5 at these inputs; the result scales with PLQY_XA (0.3–1.2% moves every entry by a factor 0.5–1.9).

### C-01: IX FWHM ≈ 150 meV against ≈ 20 meV for the intralayer lines

**Check.** From the vector data of Fig. 2a the IX FWHM is 144 ± 10 meV (energy scale ±3%), matching "approximately 150 meV"; the X⁰ and X⁻ lines are ≈ 20 meV wide in the plot. In Fig. 2d (another device at 12.5 µW) the same band measures ≈ 121 ± 8 meV and Fig. 3e gives ≈ 139 ± 4 meV at 80 K for the device of Fig. 2d; the spread between devices and conditions is ≈ 20 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figure values match the text; device-to-device spread of ~20 meV.

### C-02: The PLQY of monolayer MoSe2 is below 1%, consistent with the previous reports

**Check.** Figs. 2c and 2f show ≈ 0.5–0.7% and a mean of 0.6%, which is below 1%. The cited support does not match in system or kind at record level: [21] is "Near-unity photoluminescence quantum yield in MoS2" (a different material) and [22] is "Long radiative lifetimes of excitons in monolayer transition-metal dichalcogenides MX2" (by its title a study of radiative lifetimes, not a PLQY measurement; I did not open it). I could not open either (C-010, C-011), so "consistent with the previous reports" is unverified. The number itself is plausible for as-exfoliated monolayers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Figs. 2c, 2f
- **Summary:** The value is as stated and plausible; the two supports cited are a MoS2 measurement and a lifetime calculation, unopened.

### C-03: IX PLQY of ~38% at low excitation power

**Claim (verbatim).** "the PLQY of IX emission is much higher, reaching ~38% at low excitation power" (p. 4; Fig. 2c)

**Internal evidence.** Fig. 2c, one device: IX 37.6 ± 4% at ≈ 0.6 µW, ≈ 33% at 1 µW, decreasing to ≈ 8% at ≈ 140 µW. The monolayer X_A is ≈ 0.7%. The raw integrated PL in Fig. 2a (R = 10.8, above) is 3.3 times smaller than the PLQY ratio, so the absolute value depends on a region-dependent correction that is only in Note 2. Radiative-rate sanity check (calculation): PLQY/τ gives τ_rad between 43 ns/0.38 ≈ 110 ns (if 43 ns is the effective lifetime) and 4.2 ns/0.38 ≈ 11 ns (if the fast component dominates), which is not contradictory with TRPL, and is shorter than the ~µs of dark or direct IX in good MoSe2/WSe2 samples [C-004], so no inconsistency with Fig. 1e.

**Literature.** No IX PLQY benchmark was opened; none is cited.

**Alternatives.** Overstated absorbed power or understated collection loss for the heterostructure region (the 65 nm PEA under the monolayer changes the 633 nm absorption and the emission pattern relative to SiO2); overestimated charge-transfer yield is not at issue (the PLQY is per absorbed photon).

**Standard practice.** Absolute PLQY on a 2D stack normally states absorptance, collection geometry and their uncertainty, calibrates against a reference emitter and gives an error bar (P-3, P-4, P-5, P-24).

**Strongest reading.** In one device the IX band integrates to ≈ 11 times the intralayer emission of the neighbouring monolayer at identical excitation and collection geometry; an absolute 38% needs the unseen correction.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Fig. 2a, 2c; method in Supplementary Note 2, not supplied
- **Would settle it:** Supplementary Note 2 (absorptance on SiO2 and on PEA/SiO2 at 633 nm, collection efficiency at 700–900 nm, uncertainty), plus a reference emitter measured in the same set-up.
- **Summary:** The number cannot be checked without Note 2; a raw 11× brightness over the monolayer is visible, with a ×3.3 correction on top.

### C-04: The IX PLQY decreases faster with power than the intralayer PLQY

**Check.** Fig. 2c: IX falls ≈ 4.7 times (38% to ≈ 8%) over ≈ 2.4 decades of power; X_A falls ≈ 1.4 times (0.7% to ≈ 0.5%).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Direct reading of Fig. 2c.

### C-05: The faster fall is exciton–exciton annihilation, owing to long lifetimes

**Claim (verbatim).** "making them more susceptible to high-density accumulation that induces nonradiative processes such as exciton–exciton annihilation in a 2D confined system" (p. 4)

**Check.** Plausible but untested. The explanation needs a density-dependent lifetime or a PL against power exponent with its annihilation coefficient; neither is shown. Other causes reduce PLQY with power equally: saturation of charge transfer or of a finite trap-state population (which would also fit a state-filling picture, see B-06), sample heating, and the doping changes. Annihilation also needs mobile excitons; the paper's own mechanism (E-01) says the IXs are localized in a lattice well, and does not reconcile the two.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Fig. 2c
- **Would settle it:** TRPL at several powers (a lifetime that shortens with power) and the integrated PL against power with its fit exponent.
- **Summary:** An untested explanation, in some tension with the localization picture.

### C-06: Average IX PLQY of 35.2%

**Claim (verbatim).** "the average PLQY of IX emission in MoSe2/PEA heterostructures reaches 35.2%" (Abstract; pp. 3, 5; Fig. 2f)

**Internal evidence.** Fig. 2f: 34 devices at ≈ 1 µW, box range ≈ 10–70%, mean 35.2%; 13 above 40% (text), maximum 65.3%. Consistency: Fig. 2c gives ≈ 33% at 1 µW for one device and the mean is 35.2%, which agrees; the text and Fig. 2f agree on 35.2%. No standard deviation or interval is given for the mean; the unit of replication (device) is stated. The method for absolute PLQY is in Note 2, not supplied. The cross-check above shows the number rests on a ×3.3 (2.5–4.6) region-dependent correction and on the monolayer's own PLQY of ≈ 0.6%.

**Literature.** No benchmark is cited for IX PLQY. A value of 35% from a nominally momentum-indirect, spatially indirect IX is far above what the paper's own TMD/TMD devices give (≈ 0.5%).

**Alternatives.** Over-estimation through the correction factor, a monolayer reference with low QY (the PLQY of an as-exfoliated monolayer is itself sensitive to substrate and dielectric environment, so a ratio to it depends on that), or emission originating from PEA-side states excited by absorption in the PEA (excluded at 633 nm to the extent PEA is transparent there).

**Standard practice.** An absolute PLQY on a 2D stack with the method and its uncertainty in the main text or an accessible supplement, plus a calibration standard (P-3 to P-5, P-24). Tier 3 needs this to be tight.

**Strongest reading.** MoSe2/PEA stacks show an IX band roughly an order of magnitude brighter than the monolayer MoSe2 emission under identical excitation and collection, in a device-to-device-reproducible way (all 34 devices at ≳ 10% on the paper's scale). The absolute 35.2% cannot be checked.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: Fig. 2a/2c/2f, p. 5; Supplementary Note 2 not supplied
- **Would settle it:** Supplementary Note 2 with absorptance and collection values and their uncertainties for the heterostructure and monolayer regions, and a reference emitter; and the device table behind Fig. 2f with a standard deviation.
- **Summary:** The headline number depends wholly on an unsupplied procedure; the raw ordering (IX ≫ monolayer) is visible.

### C-07: Over 50 times the monolayer PLQY

**Claim (verbatim).** "over 50 times higher than that of the corresponding constituent TMD monolayer" (Abstract; p. 3; Fig. 2f)

**Check.** Arithmetic: 35.2/0.6 = 58.7, which is over 50 (the ratio of means; a mean of per-device ratios may differ). Both numbers come from the same unsupplied method, and the raw integrated-PL ratio in Fig. 2a is 10.8 (see the cross-check), so "over 50" relies on f ≈ 3–5 and on the monolayer PLQY. The monolayer count behind 0.6% is not stated (Q-11).

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Blocked by:** C-06
- **Basis:** paper: Fig. 2f, Fig. 2a; Note 2 not supplied
- **Would settle it:** Supplementary Note 2 and the number of monolayer samples.
- **Summary:** Arithmetic is right; the ratio is a product of an unsupplied correction and a monolayer reference.

### C-08: 13 of 34 devices above 40%, maximum 65.3%

**Claim (verbatim).** "among the 34 MoSe2/PEA heterostructures measured, 13 devices exhibit PLQYs exceeding 40%, with the highest value reaching 65.3%" (p. 5; abstract: "exceeding 60%")

**Check.** The abstract's "exceeding 60%" matches 65.3%. Fig. 2f shows a whisker up to ≈ 70% and points near 60–70%, consistent with the text. The device with 65.3% is shown only in Fig. S11 (not supplied). The count 13 cannot be read off the violin/points of Fig. 2f. A PLQY of 65% means ≥ 65% of absorbed photons end as IX photons: the intralayer MoSe2 line is still visible in the heterostructure spectra (≈ 7–10% of the IX height in Fig. 2a; larger in Fig. 2d), so a charge-transfer yield near unity is needed. This is an upper tail of the distribution of an unsupplied procedure.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Blocked by:** C-06
- **Basis:** paper: Fig. 2f; Fig. S11 not supplied
- **Would settle it:** Fig. S11 and the per-device table of PLQY values.
- **Summary:** Internally consistent text and figure; the best device and the method are in the supplement.

### C-09: The bright IX emission is robust and reproducible

**Check.** Fig. 2f: all 34 devices lie at ≳ 10% (box and whiskers ≈ 10–70%), well above the monolayer and the WSe2/MoSe2 devices, so brightness is reproducible in the sense of always bright. The supporting argument, a narrower spread than the monolayer "on the logarithmic scale", is not a good measure: a quantity bounded by 100% has a smaller spread in log than one that sits near the floor, and the linear spread of the IX PLQY (about a factor 6 end to end) is large. The conclusion still holds as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f
- **Summary:** All 34 devices are bright; the log-spread argument is weak but not needed.

### C-10: Clean interface and robust coupling explain the high PLQY

**Claim (verbatim).** "Such a high PLQY likely arises from the combined effects of a clean heterointerface and robust interfacial coupling." (p. 5)

**Check.** A hedged conjecture with no evidence: no interface characterization (AFM, TEM, PL of annealed or contaminated stacks) is shown, and a clean heterointerface is at odds with unencapsulated dry transfer with PDMS in ambient conditions as the methods describe. The measurement that would test it (PLQY against interface treatment) is absent.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** PLQY of devices fabricated with deliberately varied interfaces (annealed, contaminated), correlated with interface imaging.
- **Summary:** A hedged conjecture offered without a test.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 4 Cannot Evaluate (C-03, C-06, C-07, C-08)
- Claims that other groups depend on: C-06 (D, F, G), C-04
- Registry changes made in this phase: none
