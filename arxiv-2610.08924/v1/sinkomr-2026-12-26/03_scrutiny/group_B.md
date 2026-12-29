# Phase 3: Group B, Josephson junctions

### B-01: Mean free path exceeds all lengths

**Claim (verbatim).** "At full accumulation, the elastic mean free path of the two-dimensional hole gas, ℓ ≈ 13 µm, exceeds all junction lengths studied" (p. 2)

**Internal evidence.** ℓ = ħ·kF·μ/e with n = 2e11 cm⁻² (kF = 1.12e8 m⁻¹) and μ = 1.8e6 cm²/Vs gives 13.3 µm, so the number follows from the wafer values. Table S1 lists QT2 TL SNS 16, L = 16.1 µm, as measured and working, with Rn only (no Isw or Iexc). The same sentence's 'nearly two decades in L' matches the 0.08–5.35 µm set with data. The mobility is a wafer value, not measured after device processing.

**Literature.** The cited growth paper reports higher mobility on similar wafers [C-009]; it does not give ℓ for these devices.

**Alternatives.** None needed.

**Standard practice.** State the device-level mobility or say ℓ is a wafer estimate. (P-9)

**Strongest reading.** The wafer estimate ℓ ≈ 13 µm exceeds every length plotted in Fig. 2 (up to 5.35 µm), not every junction studied.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; paper: Methods
- **Would settle it:** Mobility of a processed Hall bar, and either dropping the 16 µm device from 'studied' or rewording.
- **Summary:** ℓ exceeds every junction with supercurrent data (up to 5.35 µm), not the 16.1 µm junction Table S1 lists as working; ℓ is a wafer estimate.

### B-02: Josephson energy range

**Claim (verbatim).** "The Josephson energy spans EJ/kB ≈ 2−11 K and remains well above the measurement temperature of 10 mK" (p. 2)

**Internal evidence.** EJ = ħ·Isw/2e. Table S1: Isw = 7 nA (3.94 µm) gives 0.17 K; 60 nA (1.9 µm) 1.4 K; 77 nA (5.35 µm) 1.8 K; 750 nA (0.14 µm) 18 K; 470 nA gives 11 K. All three small values belong to devices plotted in Fig. 2d. The second half (well above 10 mK) holds.

**Literature.** None needed.

**Alternatives.** The text might use a different set; none is stated that yields 2–11 K.

**Standard practice.** Recompute (P-9). (P-9)

**Strongest reading.** EJ/kB spans about 0.17–18 K over the plotted set and stays above 10 mK.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1
- **Would settle it:** The device list behind the quoted range.
- **Summary:** Table S1 currents give about 0.17–18 K, not 2–11 K; all remain above 10 mK.

### B-03: Short-junction plateau

**Claim (verbatim).** "For the shortest junctions, IswRn approaches an L-independent plateau, consistent with a crossover to the short-junction regime characterized by ξ0 = ℏvF/π∆ ≈ 200 nm" (p. 2, Fig. 2d)

**Internal evidence.** ξ0 recomputes to 195 nm from the quoted density and m* = 0.075 me. The four junctions below 0.2 µm give 230, 140, 170 and 190 µV: a factor 1.6 scatter with no visible flat trend; they do lie well below the 1/L line.

**Literature.** Standard theory expects saturation for L ≪ ξ0.

**Alternatives.** Flattening from premature switching at large EJ or from contact-induced accumulation (SM) would look similar.

**Standard practice.** More short devices or error bars. (P-9, P-11)

**Strongest reading.** IswRn of the shortest devices falls below the 1/L extrapolation and scatters between 140 and 230 µV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; paper: Table S1
- **Would settle it:** Several more junctions below 150 nm with device-to-device spread.
- **Summary:** Saturation below the 1/L line is visible, but four scattered points do not establish a plateau.

### B-04: Maximum IswRn

**Check.** 470 nA × 500 Ω = 235 µV; π·186 µV = 584 µV; ratio 0.40. Table S1 has a larger 320 µV for a split-gate device flagged as defective, which Fig. 2d omits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** Recomputes; the one larger value belongs to a device flagged defective.

### B-05: Comparable to best Al/Ge values

**Claim (verbatim).** "and is comparable to the highest values reported for Al/Ge junctions [33, 53, 54]" (p. 2)

**Internal evidence.** The paper gives no numbers for the cited values.

**Literature.** Ridderbos et al. report IcRn = 217 µV and Xiang et al. about 200 µV in Ge/Si nanowires [C-003, C-002]. Valentini et al. (arXiv v2 of ref. 33) report IswRN from below 100 to above 400 µeV in planar Ge; their Fig. 1g reaches about 480 µV in one junction [C-001].

**Alternatives.** Ref. 33's high values come from one fluctuating junction and a different QW depth; published version not opened.

**Standard practice.** Quote the numbers compared. (P-8)

**Strongest reading.** 230 µV matches typical and nanowire values; a cited planar Ge work reports up to about twice that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003
- **Would settle it:** A table of IcRn, Δ and geometry for the cited works.
- **Summary:** Matches the nanowire values, but cited ref. 33 (preprint) shows products up to about twice 230 µV.

### B-06: 1/L over a decade

**Claim (verbatim).** "At larger L, IswRn decreases approximately as ∝ L−1 over more than one decade in junction length, consistent with the long ballistic limit [2, 52]." (p. 2, Fig. 2d)

**Internal evidence.** From Table S1, L·IswRn (mV·µm×10⁻³) is 40, 53, 44, 45, 54, 44, 34, 49 for L = 0.34–2.22 µm: 1/L within about ±25%, over 0.8 decades. It is 24–27 at 0.14 µm, 9 at 3.94 µm and 27 at 5.35 µm.

**Literature.** 1/L is the standard long ballistic scaling.

**Alternatives.** Including 5.35 µm gives 1.2 decades only if its 45% deficit and the 3.94 µm outlier are accepted as 'approximately'.

**Standard practice.** A fitted exponent with uncertainty. (P-9)

**Strongest reading.** 1/L within scatter from 0.34 to 2.22 µm, about 0.8 decades.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1; paper: Fig. 2d
- **Would settle it:** A power-law fit with stated range and exponent.
- **Summary:** 1/L holds from 0.34 to 2.22 µm (0.8 decades); outside that the points fall below it.

### B-07: Thermal length 8 µm

**Claim (verbatim).** "as L approaches the thermal coherence length ξT = ℏvF/(2πkBT) ≈ 8 µm, finite-temperature effects lead to a crossover from 1/L to exponential length dependence" (p. 2)

**Internal evidence.** vF = ħ·√(2πn)/m* = 1.73e5 m/s. At T = 10 mK: ħvF/(2πkBT) = 1.82e-29 J·m / 8.68e-25 J = 21 µm. 8 µm requires T ≈ 26 mK, which is not stated; electron temperature is not reported.

**Literature.** Formula is standard.

**Alternatives.** An assumed electron temperature near 26 mK.

**Standard practice.** State the temperature used. (P-9)

**Strongest reading.** ξT is about 21 µm at the fridge temperature, 8 µm only if holes are at about 26 mK; either way all plotted junctions are shorter.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2 formula; paper: Methods (10 mK)
- **Would settle it:** The electron temperature used.
- **Summary:** The formula with the paper's values gives about 21 µm at 10 mK, not 8 µm.

### B-08: MAR line-shape fit

**Claim (verbatim).** "A fit of dV/dI(V) to the short-junction MAR theory (see Methods), shown in Fig. 2e, yields an effective interface transparency T = 0.95 and ∆ = 186 µeV." (p. 3, Fig. 2e)

**Internal evidence.** The curve misses the data by tens of ohms in the subgap structure and has sharp features the data lack. The single-transparency fit of Fig. S2a gives T = 0.89, Δ = 191 µeV. No uncertainty or fit window is given.

**Literature.** Averin–Bardas is a short-junction, coherent theory [C-006]; L/ξ0 = 0.4 here.

**Alternatives.** Finite length, heating, or a distribution of channel transparencies changes T.

**Standard practice.** Uncertainty and model dependence (P-2, P-13). (P-2, P-6, P-13)

**Strongest reading.** Δ ≈ 186–191 µeV; T roughly 0.9–0.95 depending on the model, with an imperfect line-shape fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; paper: Fig. S2
- **Would settle it:** Fit residuals and T range over models and fit windows.
- **Summary:** Δ is robust; T moves 0.89–0.95 with model choice and the curve visibly misfits.

### B-09: Gap from MAR positions

**Check.** Fig. 2f shows clear extrema near 378 and 189 µV on both branches; 2Δ/en gives Δ ≈ 189 µeV, close to 186.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2f
- **Summary:** Extrema at 2Δ/e and Δ/e are clear and agree with the fit.

### B-10: No length dependence of IexcRn

**Claim (verbatim).** "The IexcRn values show no systematic dependence on L" (p. 3, Fig. 2g)

**Internal evidence.** The QT2 TR series in Table S1 falls monotonically: L = 0.59, 0.89, 1.9, 3.94 µm give Iexc·Rn = 432, 364, 261, 128 µV (T = 96, 92, 83, 63%). These are the low points in Fig. 2g. The QT4 devices from 0.08 to 5.35 µm (370–500 µV) show no trend.

**Literature.** None needed.

**Alternatives.** A chip-specific cause (QT2 processing or wafer piece) or heating/inelastic loss with length; the paper discusses neither.

**Standard practice.** Report per chip and explain or flag the outliers (P-11). (P-9, P-11)

**Strongest reading.** On the QT4 chip IexcRn shows no trend with L; on QT2 it falls by a factor 3.4 between 0.59 and 3.94 µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S1; paper: Fig. 2g
- **Would settle it:** A second length series on one chip from another run, or a measured cause for the QT2 fall.
- **Summary:** One chip's series falls monotonically from 432 to 128 µV with length, undiscussed.

### B-11: T from excess current

**Check.** Table S1: 10 of the 14 plotted junctions have T ≥ 95%, two more are 92%, two are 83% and 63%. 'Most' holds within OTBK. Near T = 1 the model is steep (IexcRn 496 µV at 1, 366 µV at 0.95); no uncertainty on Iexc is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; paper: Table S1
- **Summary:** 10 of 14 junctions are at or above 0.95 within OTBK.

### B-12: RnW independent of L

**Claim (verbatim).** "The product RnW is likewise nearly independent of L" (p. 3, Fig. 2d inset)

**Internal evidence.** The inset runs from about 270 Ω µm at 0.08 µm and 430 at 0.09 µm to 550–750 beyond 0.3 µm. The SM itself says Rn 'progressively deviates from this plateau and decreases' as L is reduced.

**Literature.** None needed.

**Alternatives.** Contact-induced accumulation or extra modes (SM).

**Standard practice.** State the range. (P-9)

**Strongest reading.** RnW is roughly constant for L above about 0.3 µm and drops by up to a factor 2 or more at the shortest lengths.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d inset; paper: SM p. 2
- **Would settle it:** Rn(L) with a series-resistance and contact-resistance decomposition.
- **Summary:** Flat only above about 0.3 µm; the shortest junctions are up to 2.5 times lower, as the SM says.

### B-13: T from RnW

**Check.** Eq. 4 with kF = 1.12e8 m⁻¹ gives RnW = 362 Ω µm at T = 1 and 681 at T = 0.8, matching the lines; most points lie between, two below the T = 1 limit and a few slightly above 0.8. Longer devices sit near 0.8, lower than the excess-current values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d inset; paper: Methods Eq. 4
- **Summary:** The lines recompute and most points lie in the stated range.

### B-14: Near-unity transparency, consistently

**Claim (verbatim).** "Josephson junctions fabricated using this approach consistently exhibit near-unity interface transparency" (Abstract)

**Internal evidence.** Excess current: 12 of 14 plotted junctions give T ≥ 0.92, two on one chip give 0.83 and 0.63. The other two routes give lower values: RnW 0.8–1, MAR 0.95 (0.89 in the 1D model). Yield: 11 of 31 measured non-split-gate junctions did not work and are not part of the statement. The Methods note that velocity mismatch alone would limit T to about 30%, unexplained.

**Literature.** Hendrickx et al. found T = 0.6–0.7 for Al on a shallow Ge QW [C-005], so the values here are high by that comparison.

**Alternatives.** Contact-induced hole accumulation (SM) would change the BTK interpretation and the mode count, though it would itself be part of the contact. Excess current from another source would inflate T; not tested.

**Authors' best reply.** The main text says 'T = 0.95−1 for most junctions'; the low points are long junctions (L ≫ ξ0) of one chip, whose 0.59 µm junction gives 0.96. The abstract drops 'most', and no cause for the fall is given, so the finding stands.

**Standard practice.** Two independent routes exist (P-7), which is good practice; missing are uncertainties and the treatment of the two low devices. (P-2, P-7, P-8, P-11, P-13)

**Strongest reading.** Most working junctions have high effective transparency (about 0.8–1 across methods, about 0.95 or above from excess current); two long junctions on one chip do not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table S1; paper: Fig. 2d inset, 2g; C-005
- **Would settle it:** Uncertainties on Iexc and Rn, the QT2 length series explained, and yield stated.
- **Summary:** High for most junctions, but two measured devices give 0.83 and 0.63 and other methods give 0.8–0.95.

### B-15: Ballistic length scaling

**Claim (verbatim).** "while the length scaling remains characteristic of ballistic transport." (Conclusions)

**Internal evidence.** IswRn follows 1/L over 0.34–2.22 µm, RnW does not grow strongly with L up to 5.35 µm, and RnW is of the order of the ballistic value for this density. QPC plateaus give an independent sign of ballistic motion on short scales. A diffusive junction would give RnW proportional to L.

**Literature.** Hendrickx et al. reported ballistic supercurrent discretization in planar Ge [C-005].

**Alternatives.** Diffusive transport is excluded by the flat RnW; the narrower range of the 1/L law (B-06) does not change this.

**Standard practice.** Two lines of evidence (P-7). (P-7)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d; paper: Fig. 3a
- **Summary:** Flat RnW up to 5.35 µm and near-1/L IswRn exclude diffusive scaling.

### B-16: Gate geometry no difference

**Claim (verbatim).** "No statistical difference between these geometries was observed." (p. 2)

**Internal evidence.** No test, plot or numbers separated by geometry are given. Table S1 carries the gate type, but the working 'th' and 'cl' devices differ in length and width, and the two low devices are all 'th' on one chip.

**Literature.** None needed.

**Alternatives.** Small sample hides a difference.

**Standard practice.** A plot of IswRn and T by gate type (P-11). (P-11)

**Strongest reading.** No difference is visible by eye in the few overlapping lengths; no analysis is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; paper: Table S1
- **Would settle it:** The two groups compared at matched L and W, with spread.
- **Summary:** Asserted with no test or comparison; the groups are not matched in L or chip.

## Group B summary

- Verdicts: 5 Supported, 8 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-14
- Registry changes made in this phase: none
