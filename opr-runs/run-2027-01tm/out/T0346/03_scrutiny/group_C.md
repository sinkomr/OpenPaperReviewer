# Phase 3: Group C, Amplitude, scaling and coherence length

### C-01: giant amplitude of 20 e2/h

**Claim (verbatim).** "giant-amplitude UCF are observed for short-length conductors, in the super-coherent regime (Lφ ≫ L), with an amplitude δGrms ≈ 20 e2 /h that largely exceeds the conductance quantum limit" (p. 4; abstract p. 2)

**Internal evidence.** Fig. 2d inset at 1 K (±30%): about 10 e²/h for B 0.3 µm and 1.5 e²/h for A 0.2 µm. Digitized traces over 8–15 T give an rms of about 9 e²/h for Fig. S1d (excursions −28 to +30) and 1.4 for Fig. S1a. At negative field the values are larger: Fig. 3c shows the raw G of B 5-6 from −15 to −10 T, with an rms about its mean of about 19 e²/h, or 14–18 after removing a linear to cubic background. So ≈ 20 is approached in one segment at one field polarity. The mean G also differs between polarities (about 306 against roughly 260, Figs 3c, 1d), which the paper does not discuss. 'Lφ ≫ L' is stronger than the paper's numbers: 500 nm against 200–300 nm is a factor 1.7–2.5.

**Literature.** The non-local (voltage-probe) papers cited [29, 30] were not opened (metadata only) [C-005, C-006].

**Alternatives.** Calculation: if the segment is measured with separate voltage probes (inferred from the Hall-bar layout; the paper states neither the probe configuration nor the conversion) and L < Lφ, the voltage fluctuation comes from a region of size about Lφ, not L. With δR ≈ (e²/h) Rφ², Rφ the resistance of a length Lφ, δR/R² = (Lφ/L)² e²/h, about 3–6 e²/h here, with no enhanced transmission through the segment. Unit prefactor and one coherent volume are assumed. The estimate predicts the larger value for the shorter segment (A), while B is far larger, so it shows that a converted value can exceed e²/h, not that it accounts for the measured numbers. Hall admixture in the 500 nm wide bar could also contribute.

**Standard practice.** Report δR (length-independent below Lφ) and state that δR/R² is a converted quantity (P-13).

**Strongest reading.** The converted fluctuation in device B's 0.3 µm segment has an rms of about 9–10 e²/h at positive high field and about 14–19 e²/h at negative; in device A's 0.2 µm segment, about 1.5 e²/h.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d inset, Fig. 1d–f, Fig. 3c, Fig. S1a,d
- **Would settle it:** Tabulate δR and δGrms for every segment with the field window, and show where 20 e²/h comes from.
- **Summary:** ≈ 20 e²/h is approached only in device B's 0.3 µm segment at negative field (Fig. 3c); positive field gives about 9–10 and device A 1.5, and these are converted values, not a conductance of the segment.

### C-02: non-local origin of the giant amplitude

**Claim (verbatim).** "The giant amplitude of UCF found for short-length conductors is a direct consequence of non-local contributions to quantum interference" (p. 8; abstract p. 2)

**Internal evidence.** Fig. 4 shows reproducible non-local resistance fluctuations in device A, about 200 nm and 2 µm from the current path. Device B, which carries the 10 e²/h value, has no non-local data. Non-local R in Fig. 4c swings by about ±100 Ω, while a 1.5 e²/h converted value on R ≈ 92 Ω (A 5-6, G ≈ 280 e²/h) corresponds to δR ≈ 1.5 × 25.8 kΩ / 280² ≈ 0.5 Ω. The two numbers differ by about two orders of magnitude and the paper does not discuss it; current levels and probe geometry differ, so this is a question, not a finding of error.

**Literature.** The mechanism is the classic length-independent voltage fluctuation of refs 29 and 30, not opened here [C-005, C-006].

**Alternatives.** Voltage-probe conversion (derivation under C-01), which is the same physics but means the value is not a conductance of the segment; current redistribution or Hall mixing in the wide device B.

**Standard practice.** Length dependence of δR below Lφ (P-13).

**Strongest reading.** Coherent interference extends outside the probed segment, so short-segment fluctuations include contributions from neighbouring regions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 (device A only); derivation under C-01
- **Would settle it:** Measure δR against segment length on one device and show it saturates below Lφ, including device B.
- **Summary:** Non-local fluctuations are seen in device A, but no estimate connects them to the size of the short-segment values, largest in device B where no non-local data are shown.

### C-03: power law in length

**Claim (verbatim).** "the UCF amplitude follows a power-law dependence δGrms ∝ 1/Lα in the self-averaging limit, with a different value αA,B for each sample" (p. 6; Fig. 2d inset)

**Internal evidence.** The self-averaging segments are 1.7 and 3.5 µm (A) and 1.1 and 3.5 µm (B). α is the slope through two points, so the form of the law is not tested, and the collapse of the two segments in δGrms·L^α (Fig. 2d) is automatic. No uncertainty is given for α.

**Literature.** Quasi-1D scaling δG ∝ L^-3/2 was tested with three lengths in GaMnAs [C-002, C-004].

**Alternatives.** Any decreasing function of L fits two points, including an exponential.

**Standard practice.** Several lengths and quoted errors (P-12, P-2).

**Strongest reading.** In each device the converted amplitude falls much faster than 1/L between the two longer segments.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d inset; Fig. 1 caption
- **Would settle it:** Four or more lengths above Lφ on one device.
- **Summary:** Each device has only two lengths in the self-averaging regime, and two points always lie on a power law.

### C-04: alpha near 3 from bulk plus surface

**Check.** The value is read from two-point slopes (C-03); the comparison value 3/2 is what GaMnAs wires show [C-002, C-004]. Two parallel channels with different Lφ give a sum of terms each no steeper than L^-3/2 in the standard semiclassical form, so coexistence does not obviously produce α ≈ 3 (derivation; assumes independent channels and the same form for each). No model is fitted. Unexplored explanations: one long segment sitting near its noise floor, different background or field window, non-identical widths, or an exponential suppression. None is tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 2d inset
- **Would settle it:** A fit of a stated two-channel model to δGrms at four or more lengths.
- **Summary:** No model or measurement links the anomalous exponent to two channels, and it rests on two points.

### C-05: slow decoherence, beta about 0.25

**Claim (verbatim).** "the slow decoherence is rooted into the small β value (β ≈ 0.25), common to both devices" (p. 6; Fig. 2d)

**Internal evidence.** Slopes are −0.26 (A) and −0.20 (B) over 0.05, 1 and 5 K, with no errors. The 1 K points lie above both fitted lines by about 10–25% (read from the log axis). Fig. 2c at face value: δGrms of A 1-4 falls from about 0.016 (50 mK) to 0.008 (1 K) and 0.005 e²/h (4 K), so the weak dependence is visible in the traces. The temperature is 4 K in Fig. 2c and the α inset, 5 K in Figs 2b, 2d and S3.

**Literature.** GaMnAs gave β ≈ 0.75 in the same kind of analysis [C-002, C-004]. A thin-film MnBi2Te4 study found low-temperature saturation of lφ and attributed it to current heating [C-003].

**Alternatives.** Electron temperature above 50 mK (A-02; Fig. S4b bounds the effect on A 1-4 at 60 nA to about 7%, which would move β by only about 0.02); thermal averaging once LT < Lφ (C-10); a crossover in dimensionality.

**Standard practice.** More temperatures and an uncertainty on β (P-2).

**Strongest reading.** The converted fluctuation amplitude of the long segments falls by about a factor of 2.5 to 4 between 50 mK and 5 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 2c, Fig. S4, p. 7
- **Would settle it:** δGrms at six or more temperatures with current checks, analysed with LT included.
- **Summary:** The amplitude does fall weakly with T, but three temperatures, no uncertainty and possible thermal averaging at 5 K leave the dephasing exponent open.

### C-06: W/L scaling gives universal law

**Check.** Fig. S5b plots δGrms L^α/W. Because α differs between devices (2.6 and 3.3), the ordinate has units µm^(α−1), different for A and B, so their overlap depends on the unit of length. Calculation: re-expressing L and W in nm multiplies A by 1000^1.6 and B by 1000^2.3, which separates them by a further factor of about 126. The apparent agreement in µm therefore has no physical meaning.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S5b, Fig. 2d inset
- **Would settle it:** Scale with dimensionless variables (L/Lφ, W/Lφ) and one common exponent.
- **Summary:** Overlap of two quantities with different units depends on the choice of micrometres.

### C-07: coherence length 500 nm at 1 K

**Claim (verbatim).** "we extract a value Lφ ≈ 500 nm at T = 1 K, in good agreement with the crossover between the self-averaging regime and the fully-coherent regime" (pp. 6–7; abstract)

**Internal evidence.** No equation or procedure converts the data into 500 nm. The dashed line in the inset sits near 0.45 µm, where a plateau through one or two short points meets a two-point line. At that crossover δG should be of order e²/h; the plot gives about 1.5 (A) and 10 (B). Calculation with unit-prefactor forms at 1 K: quasi-1D, Lφ = L (δG h/e²)^(2/3): A 1.7 µm → 0.23 µm, A 3.5 µm → 0.14 µm. Quasi-2D, Lφ = δG L^1.5 / W^0.5: B 1.1 µm → 0.8 µm, B 3.5 µm → 0.08 µm. Correlation field (Fig. S3b,e, UM, 1 K), with Bc ≈ Φ0/(W Lφ) and Φ0 = h/2e as the paper defines it: A (80 mT, W = 100 nm) → 0.26 µm; B (125 mT, S = Lφ²) → 0.13 µm. Using h/e, or a prefactor of 0.4–3, changes these by factors of 2 or more.

**Literature.** The standard theory [C-007] was not opened; the prefactors used here are order of magnitude only.

**Alternatives.** Not an alternative explanation but a spread: the value depends on the estimator and on which segment is used.

**Standard practice.** A stated estimator, an uncertainty, and consistency between δGrms and Bc (P-14).

**Strongest reading.** Lφ at 1 K in these flakes is of order a few hundred nm, well above the ~100 nm reported for MnBi2Te4 films [C-003].

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d inset, Fig. S3, p. 7
- **Would settle it:** State the formula used for Lφ and give Lφ with uncertainty from δGrms and from Bc, segment by segment.
- **Summary:** A coherence length of a few hundred nm is plausible, but 500 nm is not derived, has no uncertainty, and other estimates from the same data span about 0.1–0.8 µm.

### C-08: order of magnitude above GaMnAs

**Check.** At 1 K, GaMnAs extrapolates to about 30 nm [C-002], so 500 nm would be about 17 times longer; at the temperatures GaMnAs was measured (10–200 mK) its Lφ is 100–200 nm [C-002, C-004, C-008]. With Lφ between 0.1 and 0.5 µm (C-07) the ratio at 1 K is about 3–17.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-07
- **Basis:** C-002; C-004; C-008
- **Would settle it:** Quote both values at a common measured temperature with uncertainties.
- **Summary:** Holds at 1 K only if the 500 nm value holds, and only against an extrapolated GaMnAs number.

### C-09: transport length about 100 nm

**Check.** Calculation: LT = sqrt(ħD/(kB T)) at 1 K is about 460 nm with D = vF Ltr/2 (Ltr = 100 nm, vF = 5.5×10^5 m/s; the text prints "5.5 ms−1") and 480 nm with the paper's D = 3×10^-2 m²/s, slightly below the printed "≥500 nm". le ≈ 11 nm is described as a lower estimate in the preprint cited [C-009]. The factor ten comes from a Bi2Se3-type study that measured ltr/le ≈ 8 [C-010]; it has not been measured here. With Ltr = 25 nm, the paper's other estimate, LT ≈ 240 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-009; C-010
- **Would settle it:** Measure the surface-state transport length in these flakes (gate or thickness series).
- **Summary:** The arithmetic roughly holds; the ratio of ten is imported from a different material.

### C-10: thermal dephasing negligible

**Check.** The paper's own LT ≈ 500 nm at 1 K equals its Lφ ≈ 500 nm, so LT is not much larger than Lφ even there. Calculation: LT ∝ T^-1/2 gives about 215 nm at 5 K; if Lφ ∝ T^-0.25 to T^-0.5, Lφ(5 K) is 220–330 nm, comparable to or larger than LT. With Ltr = 25 nm, LT is below Lφ at 1 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** Include the thermal-averaging factor when fitting δGrms(T).
- **Summary:** Thermal averaging is marginal, not negligible, on the paper's own numbers.

## Group C summary

- Verdicts: 0 Supported, 7 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-07
- Registry changes made in this phase: none
