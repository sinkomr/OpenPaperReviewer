# Group D: STEM, EELS and EDS

Passages re-read: pp. 9–10, 13; Figs. 5A–I (5C, 5D, 5G cropped and enlarged), S6, S7.

Values read from Fig. 5D and 5G (±0.02) are listed in `00_extraction.md`. Summary statistics recomputed from those readings: pristine ferroelectric (PF) mean 2.78, SD 0.09 (n = 9); scanned ferroelectric (F) mean 2.39, SD 0.27 (n = 9), or 2.30, SD 0.09 without R2; pristine leaky (PL) mean 2.42, SD 0.27 (n = 6); scanned leaky (L) mean 2.56, SD 0.28 (n = 6).

### D-01: ~2 nm dark interfacial layer correlates with the height rise

**Check.** Fig. 5B and S6 show a dark, wavy layer of about 2 nm at the top of LSMO under the YHO band in the scanned area. In S6 the stack thickens from 33.65 to 36.45 nm (Δ = 2.80 nm), matching the final Δh of 2.8–2.9 nm in Fig. 4B within its 0.3 nm error bar. Whether the lamella was cut from the same area as Fig. 4A, and how the scanned area was found in the FIB, is not stated (Q-21), and only one lamella is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The STEM thickening (2.80 nm) and dark interfacial layer match the AFM height rise (2.8–2.9 nm).

### D-02: Blisters indicate electrochemical reactions and gas evolution

**Claim (verbatim).** "The HAADF-STEM image (Figure 5C) reveals localized interfacial dark contrast together with blister formation within the YHO layer, indicating electrochemical reactions and gas evolution at these interfaces." (p. 10)

**Internal evidence.** Fig. 5C shows dome-shaped features, up to ≈10–15 nm high, above the bright YHO band, with mid-grey contrast, and dark lens-shaped regions beneath the band at the top of LSMO. In the S7 composite map the domes appear in the Hf colour, with weak Mn and Sr signals (S7B–D). A gas-filled void in HAADF would be dark unless it is much thinner than the lamella. The domes are not dark, and EDS shows material in them, so the images show deformation and material redistribution. They do not show a gas cavity. The dark lenses under the YHO band could be voids or low-density material; no EELS thickness (t/λ) or O-K data are given for them. No oxygen release was measured.

**Literature.** Not needed for the observation.

**Alternatives.** Dielectric breakdown with local heating and melting/extrusion (the paper itself invokes Joule heating for the Mn/Sr signals, D-03); volume expansion from reduction of LSMO (oxygen vacancies expand LSMO [C-001]); FIB damage at a non-planar surface. None is excluded.

**Standard practice.** P-8, P-13: gas evolution is normally shown by a void signature (t/λ maps, low-loss EELS) or by direct gas detection.

**Strongest reading.** The tip-scanned leaky area shows localized dome-shaped deformation of the YHO layer and dark interfacial lenses, with Mn and Sr detected in the domes, consistent with an electrically driven local reaction or breakdown at the interface.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5C, Fig. S7; C-001
- **Would settle it:** EELS thickness (t/λ) and O-K maps across the domes and lenses to test for voids
- **Summary:** The cross-section shows localized interfacial deformation, but the domes are not void-like in HAADF and contain material, so gas evolution is inferred, not shown.

### D-03: Mn and Sr in the blister from Joule heating

**Check.** Fig. S7 shows weak Mn and Sr signals in the domes. Nothing is offered for "an effect of Joule heating": no temperature estimate, no comparison with field-driven transport. In a lamella tens of nm thick across a non-planar interface, projection overlap can also put LSMO signal under a dome. The claim cannot be tested as stated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S7, p. 10
- **Would settle it:** EDS line profiles with lamella thickness, plus an estimate of local power dissipation and temperature
- **Summary:** Mn and Sr are detected in the domes, but the attribution to Joule heating is asserted without evidence.

### D-04: L3/L2 from 3.45 ± 0.22 to 2.91 ± 0.07

**Claim (verbatim).** "L3/L2 white line intensity ratio, estimated using a procedure described previously37, reduces from 3.45 ± 0.22 to 2.91±0.07, from pristine (PF samples) to woken up regions (F samples)" (p. 10)

**Internal evidence.** Fig. 5D, the only data for these samples, gives pristine values 2.63–2.92 (mean 2.78, SD 0.09) and scanned values 2.22–3.08 (mean 2.39, SD 0.27; 2.30, SD 0.09 without R2). Neither quoted mean appears in the figure: 3.45 lies above every plotted point, 2.91 above all scanned points but R2, and the spreads do not match (0.22 vs 0.09, 0.07 vs 0.27). The direction of change agrees; the values and their spreads do not. The meaning of "±" is not stated.

**Literature.** Varela et al. describe calibrating L2,3 features against Mn valence on reference samples [C-002]. No reference spectra or valence conversion are given here, so neither set of numbers can be placed on a valence scale.

**Alternatives.** The text values could come from a different analysis window or fit (P-11), or from a different data set from the one plotted. The paper does not say which.

**Standard practice.** P-3, P-16, P-22, P-26: one set of values throughout, the meaning of the uncertainty, and the calibration.

**Strongest reading.** In the ferroelectric sample, Mn L3/L2 is lower after scanning in 8 of 9 plotted regions (mean 2.78 → 2.30 excluding R2).

**Severity (Phase 7).** Lowered from Major to Minor: with the Fig. 5D values the decrease still holds (8 of 9 scanned regions below every pristine one; means 2.78 → 2.39), so the conclusion "indicating oxidation" (D-05) stands as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10 vs Fig. 5D
- **Would settle it:** the L3/L2 values per region with their uncertainty definition, stating whether text or figure is correct
- **Summary:** The quoted 3.45 ± 0.22 → 2.91 ± 0.07 does not match Fig. 5D (≈2.78 ± 0.09 → 2.39 ± 0.27); only the direction agrees.

### D-05: The decrease means oxidation of LSMO

**Check.** In the standard white-line calibration a lower Mn L3/L2 ratio corresponds to a higher Mn valence; Varela et al. calibrate such features linearly against valence [C-002] (abstract only, so the sign is taken from the convention, not from the source). The decrease in 8 of 9 regions of Fig. 5D is therefore consistent with oxidation, as the claim says ("consistent with"). Electron-beam reduction would raise the ratio and would affect pristine and scanned regions alike.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A lower L3/L2 after scanning is consistent with Mn oxidation, which is all the claim asserts.

### D-06: Uniform L3/L2 means homogeneous oxidation

**Claim (verbatim).** "measurements performed over multiple regions reveal a relatively uniform Mn L₃/L₂ white-line intensity ratio in both pristine and electrically scanned ferroelectric samples (Figure 5D), indicating homogeneous oxidation across the scanned area." (p. 10)

**Internal evidence.** Pristine ferroelectric regions are uniform (SD 0.09, error bars ≈0.05). Among the scanned regions, R2 reads 3.08 ± 0.10, higher than every pristine region, i.e. more reduced, while the other eight read 2.22–2.47. With R2 the scanned SD is 0.27, the same as the pristine leaky set (0.27) that the paper calls inhomogeneous (D-08). By the paper's own yardstick, the scanned ferroelectric set is no more uniform than the leaky one unless R2 is set aside, and the paper gives no reason to set it aside. Region size, spacing and location relative to the scanned area are not stated (P-7, P-20).

**Literature.** Not needed.

**Alternatives.** R2 may sample a region outside the scanned area, a thicker part of the lamella, or a real local reduction. Nothing in the paper says which.

**Standard practice.** P-7, P-22: the rule for choosing regions and how outliers are treated.

**Strongest reading.** Pristine ferroelectric LSMO is uniform across nine regions; after scanning, eight of nine regions are uniformly more oxidized and one is more reduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** D-04
- **Basis:** paper: Fig. 5D (R2), Fig. 5G
- **Would settle it:** a Mn L3/L2 map over the whole scanned area, with R2's position and thickness stated
- **Summary:** Pristine regions are uniform, but one scanned region (R2) is an outlier that makes the scanned spread equal to that of the "inhomogeneous" leaky set.

### D-07: Narrow c distribution as a consequence of homogeneous oxidation

**Check.** Fig. 5E–F gives c ≈ 3.92 Å with SD 0.03 Å, without saying whether the map is from the pristine or the scanned area. The mean c is the same (≈3.92 Å) in the leaky sample (Fig. 5H–I), although the mean pristine L3/L2 differs by ≈0.36 between the samples (2.78 vs 2.42). If c followed the oxidation state at this precision, the means should differ. That undercuts reading the SD as a measure of oxidation-state spread. Image noise, scan distortion, lamella thickness and nearness to the interface (5H shows larger c in its top rows) are not addressed, and the two histograms use very different bin widths.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** D-06
- **Basis:** paper: Fig. 5E–I, Fig. 5D, 5G
- **Would settle it:** c-maps of pristine and scanned areas of both samples with drift correction and a noise estimate on a reference (STO) region
- **Summary:** Equal mean c in both samples despite different mean L3/L2 means c is not shown to track oxidation state, so its SD is not evidence of homogeneity.

### D-08: L3/L2 variability means inhomogeneous Mn oxidation in leaky LSMO

**Check.** Pristine leaky values (2.13–2.89, SD 0.27, n = 6) spread about three times as widely as pristine ferroelectric ones (SD 0.09, n = 9), and well beyond their own error bars (≈0.03–0.08). A variance-ratio test on the read values gives F = 9.6 (df 5, 8), one-sided p ≈ 0.003. One lamella per sample; region selection unstated. The claim ("suggesting … inhomogeneous") is supported for this lamella. Not discussed: the pristine leaky mean (2.42) is lower, i.e. more oxidized, than the pristine ferroelectric mean (2.78).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The pristine leaky L3/L2 values scatter well beyond their error bars and about three times more than the ferroelectric ones.

### D-09: Wider c spread reflects inhomogeneity

**Check.** SD 0.067 Å vs 0.03 Å (Fig. 5F, 5I). For the reasons given under D-07 (same mean c despite different oxidation, no noise estimate, unclear area, different binning), the larger spread is not shown to come from oxidation-state inhomogeneity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** D-08
- **Basis:** paper: Fig. 5H–I, Fig. 5E–F
- **Would settle it:** the same c-mapping with a noise estimate from the STO substrate in each image
- **Summary:** The larger c spread is not tied to oxidation state by any control or calibration.

### D-10: Leakage and roughening are fundamentally related to inhomogeneous vacancies in LSMO

**Claim (verbatim).** "Therefore, the leakage behavior and roughening transitions are fundamentally related to inhomogeneous oxygen vacancy distribution in LSMO." (p. 10)

**Internal evidence.** The argument compares one ferroelectric film with uniform pristine L3/L2 and one leaky film with scattered pristine L3/L2 (D-08). That is two samples, one lamella each. The moderate film (4/9 ferroelectric) and the optimized film (10/10) have no EELS, so no dose-response relation between spread and yield can be checked. The two films also differ in mean L3/L2 (2.78 vs 2.42), and the baseline processing of each is not stated (A-05). Leakage in the paper's own data appears in capacitors (S2A) and in tip-scanned bare film, while EELS comes from tip-scanned areas only.

**Literature.** LSMO acting as an oxygen reservoir for hafnia is established for HZO capacitors [C-001]; that does not test the inhomogeneity correlation.

**Alternatives.** (i) The mean LSMO oxidation state, not its spread, governs behaviour: the leaky LSMO is on average more oxidized, which fits the paper's own argument that oxygen-rich LSMO cannot accept oxygen. (ii) Differences in the YHO itself (vacancy content, thickness in the 7–10 nm range, minority phase, A-03), which were not measured. (iii) Electrode/process differences between films. Nothing in the paper separates these.

**Standard practice.** P-12, P-20: a causal attribution across samples needs several samples per class, or one sample varied in the proposed variable alone.

**Strongest reading.** In the two films examined, the leaky one also has a more scattered, and on average more oxidized, pristine Mn L3/L2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** D-08, D-09
- **Basis:** paper: Fig. 5D, 5G; Fig. 1G; p. 10
- **Would settle it:** pristine L3/L2 spread and mean measured on several films of each class, including the moderate and optimized films, plotted against capacitor yield
- **Summary:** A two-sample correlation, with a mean offset and other film differences unexamined, cannot establish that inhomogeneity is the cause.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-06, D-08, D-10
- Registry changes made in this phase: none
