# Group C: Scanning thermal microscopy

### C-01: SThM calibration curve

**Claim (verbatim).** "we fit the changes of the thermal probe conductance ∆𝐺𝑝𝑟𝑜𝑏𝑒 as a function of the effective thermal conductivity of the calibration samples 𝑘𝑒𝑓𝑓" (Sec. 2.3, p. 11; Eq. 3; Fig. 3b)

**Internal evidence.** Fig. 3b, enlarged, shows three blue calibration points (about 1.1, 2 and 25 W/m/K) and Eq. 3 has three constants (A, B, C0; the text prints C0 as a second 'A'). No residual can exist. The whole signal range from k = 0 to infinity is 0.071 uW/K on 1.46, about 5%. Text says calibration samples include sapphire. The monolayer points fall between about 0.7 and 2.5 W/m/K, and about half of them lie below the lowest calibration point (about 1.1), where the curve is an extrapolation.

**Literature.** Frausto-Avila et al. calibrate with SiO2 layers of different thickness [C-003].

**Alternatives.** A different functional form, or probe wear between calibration and measurement, would move k_eff and G.

**Standard practice.** More calibration points than parameters, repeated to show drift (P-15, P-16). Calibration details may be in S8.

**Strongest reading.** The curve is well anchored between about 1 and 2 W/m/K; below that it rests on its assumed form. S8 may show more references.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b; Eq. 3
- **Would settle it:** Calibration with at least five references bracketing 0.5-3 W/m/K, with point errors and repeats.
- **Summary:** A three-parameter curve through three calibration points cannot be tested, and several monolayer points lie below the lowest standard.

### C-02: Scan contrast resolves monolayer

**Check.** Fig. 3c shows a sharp contrast that follows the flake outline, and Fig. 3a shows a smaller drop on the monolayer than on sapphire.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 2.3, p. 11
- **Summary:** Scan and contact-logger data both show a substrate-monolayer signal difference.

### C-03: SThM TBC values

**Claim (verbatim).** "The results of the SThM measurements showing comparable values of generally lower magnitude across the monolayers ranging between 1.3-5.5 MW m-2 K-1." (Sec. 3, p. 13; Fig. 5; Conclusions)

**Internal evidence.** Fig. 5: WS2 1.3 (+/-0.4), MoS2 4.6 (+/-0.4), WSe2 2.2 (+/-0.7), MoSe2 5.5 (+/-1.4). Fig. 3f uses a = 366 nm and Gcont = 6.5 MW/m2/K for MoS2. Estimate: with P = 16.9 uW over pi a^2 = 4.2e-13 m2, the drop across Gcont is 6.2 K and across G = 4.6 about 8.8 K, so the contact term is as large as the term being extracted; a simulated 13.8 K is reproduced only with both. G therefore depends strongly on a and Gcont, whose determination is in S10-S12. The label says 13.8 K while the dashed line reads about 13.6 K. The paper states large errors (Sec. 3.2).

**Literature.** Frausto-Avila et al. obtain 4.6 +/- 2 MW/m2/K for MoS2 on SiO2 [C-003].

**Alternatives.** Contact conductance differing between sapphire and monolayer, water meniscus, probe blunting: the paper lists tip and contact changes, none is bounded.

**Standard practice.** Uncertainty in a and Gcont should be carried into G (P-16); the method of the error bars is not stated.

**Strongest reading.** SThM gives model-dependent G of order 1 to 6 MW/m2/K, with material differences less secure than the bars suggest.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 5, Sec. 3.2; C-003
- **Would settle it:** Propagated uncertainty from a, Gcont and calibration; vacuum SThM.
- **Summary:** Values follow from a model with fitted contact radius and contact conductance on an untested calibration; they are model estimates.

### C-04: Small SThM material variation

**Claim (verbatim).** "SThM resulted in intermediate values (1.3-5.5 MW m-2 K-1) with small variation between different materials" (Sec. 4, p. 18)

**Internal evidence.** Fig. 5: max/min is 5.5/1.3 = 4.2 for SThM, 14.5/9.8 = 1.5 for FDTR, 15.2/1.1 = 13.8 for Raman. MoSe2 (5.5 +/- 1.4) and WS2 (1.3 +/- 0.4) are well separated. 'Intermediate' holds for the sulphides (between Raman and FDTR) but not the selenides, where SThM is lowest.

**Literature.** None.

**Alternatives.** The authors may mean variation within their large errors; the error bars in Fig. 5 do not overlap across the extremes.

**Standard practice.** P-8.

**Strongest reading.** SThM varies less than Raman between materials and lies below FDTR for all four.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5; Sec. 3.2, p. 15
- **Would settle it:** Rewrite the conclusion sentence with the ratios.
- **Summary:** The spread is a factor of 4.2 (FDTR: 1.5), smaller only than Raman; SThM is the lowest of the three for the selenides.

### C-05: SThM lower than sulphide Raman

**Claim (verbatim).** "the overall observed TBC values are lower than the results from FDTR or for the sulphides in Raman thermometry." (Sec. 3.2, p. 15)

**Internal evidence.** SThM versus Raman: WS2 1.3 vs 1.1, MoS2 4.6 vs 3.7, WSe2 2.2 vs 15.2, MoSe2 5.5 vs 13.5.

**Literature.** None.

**Alternatives.** 'Sulphides' is probably a slip for 'selenides'.

**Standard practice.** Not applicable.

**Strongest reading.** SThM is below FDTR for all materials and below Raman for the selenides.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; Sec. 3.2, p. 15
- **Would settle it:** Replace 'sulphides' by 'selenides'.
- **Summary:** For both sulphides SThM is higher than Raman (1.3 vs 1.1; 4.6 vs 3.7); it is lower than Raman for the selenides.

### C-06: Mo higher than W attributed to mass

**Claim (verbatim).** "we observe higher magnitudes in MoS2 and MoSe2 over WS2 and WSe2, which could stem from the lower weight of the Mo in comparison to W." (Sec. 3.2, p. 15)

**Internal evidence.** The Mo compounds give 4.6 and 5.5 against 1.3 and 2.2 for W.

**Literature.** The paper itself cites no calculation linking transition-metal mass to TBC here.

**Alternatives.** Calibration scatter (which the paper mentions), sample quality, contact differences. Raman and FDTR do not show the Mo-W ordering.

**Standard practice.** A mechanism claim needs agreement across methods or a controlled test.

**Strongest reading.** The SThM values are higher for the Mo compounds.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Repeat SThM on several flakes per material.
- **Summary:** The ordering is in Fig. 5 but the mass explanation is untested and not seen by the other two techniques.

### C-07: SThM comparable to earlier SThM study

**Check.** Frausto-Avila et al. report 4.6 +/- 2 MW/m2/K [C-003]. Their sample is CVD MoS2 on 300 nm SiO2, not exfoliated monolayers on sapphire, which the paper does not say here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.2, p. 15
- **Summary:** The cited study reports 4.6 +/- 2 MW/m2/K, within the present range, though for CVD MoS2 on SiO2.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
