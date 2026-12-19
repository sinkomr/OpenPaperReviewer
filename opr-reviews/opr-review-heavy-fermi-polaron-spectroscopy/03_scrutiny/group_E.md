# Group E: Temperature dependence at unitarity

Passages re-read: Sec. V (pp. 5–6), Fig. 6, App. E (pp. 9–10), Figs. 11, 12; Refs. [5], [6], [47], [40].

Values read from figures: Fig. 11 upper panel, T rises from ≈0.3 to ≈0.7 µK while T_F falls from ≈1.5 to ≈0.33 µK; lower panel n_Cs/n_Li ≈ 0.11–0.15 at T/T_F=0.19, ≈0.04–0.10 at 0.34–0.89, ≈0.10–0.17 at 1.35–2.16. Fig. 12b: measured −E0/E_F ≈ 0.48, 0.77, 0.88, 0.90, 0.99, 1.01, 1.02, ≈1.1 for T/T_F = 0.19 … 2.16; FDA ≈ 0.56–0.58 at 0.19–0.34, falling to ≈0.33 at 0.9, ≈0.23 at 1.35 and ≈0.15 at 2.16. Fig. 6 (absolute units): measured maxima at roughly −15, −17, −13, −12, −12, −12, −10, −8 kHz (2π kHz units of −ω), FDA maxima moving from ≈−16 to ≈−1 kHz.

### E-01: Li density reduced tenfold

**Check.** The stated densities give E_F/h = 32.2 kHz (1.54 µK) and 6.9 kHz (0.33 µK) (recomputed with E_F = ħ²(6π²n)^(2/3)/2m), matching T_F in Fig. 11 at the two ends. The method (Cs thermometry, trap model) is from Ref. [40] (C-006).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Li/Cs density ratio approximately constant

**Claim (verbatim).** "the density ratio between Li and Cs remains approximately constant throughout this process, thereby justifying the impurity treatment, as shown in the lower panel of Fig. 11." (App. E, p. 9)

**Internal evidence.** Fig. 11 shows n_Cs/n_Li varying between ≈0.04 and ≈0.17 (a factor of about 4), non-monotonically, with large error bars at high T. It stays at or below ≈0.17, which supports the impurity treatment, but "approximately constant" overstates it.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-3, P-5.

**Strongest reading.** n_Cs/n_Li stays ≤ ≈0.17 throughout, so the impurity treatment remains plausible; the ratio is not constant.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11 lower panel
- **Would settle it:** An estimate of impurity–impurity (mediated or direct Cs–Cs) effects at n_Cs/n_Li ≈ 0.17.

### E-03: Theory captures shape and size; peak positions differ

**Check.** Fig. 6 and Fig. 12a show the overall width and amplitude of the ejection spectra roughly following the FDA curves, with the measured maxima displaced from the theory, increasingly so at higher T/T_F. The authors note the amplitude mismatch at the peak (E-11). As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: Peak positions of theory and experiment approach ω = 0 with T

**Check.** In absolute units (Fig. 6) the measured maximum moves from ≈−15 to ≈−8 kHz and the FDA maximum from ≈−16 to ≈−1 kHz as T/T_F goes from 0.19 to 2.16; both approach zero, the theory much faster. In E_F units (Fig. 12b) the measured peak moves away from zero; the claim is about absolute frequencies, as Fig. 6 is plotted.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-05: Sizable measured shift where FDA predicts nearly none

**Claim (verbatim).** "However, while the FDA predicts an essentially vanishing shift for T/TF ≳ 1, the experimentally determined spectra exhibit a sizable shift for all measurements." (Sec. V, p. 6)

**Internal evidence.** Fig. 12b shows a large difference: at T/T_F = 1.35 and 2.16, measured −E0/E_F ≈ 1.0–1.1 against FDA ≈ 0.23–0.15. In absolute units this is ≈8–10 kHz vs ≈1–2 kHz. "Essentially vanishing" fits Fig. 6 (absolute) better than Fig. 12b (E_F units, FDA ≈ 0.15–0.3). The observation rests on the position of the frequency zero (bare Cs transition) for each dataset, on equilibration, and on the drive treatment; none is documented for Sec. V: the paper does not say how ω0 was referenced for these runs, what waiting time was used at the lower densities, or whether the desaturation function was recalibrated for the Sec. V pulses (Ω0 = 2π×3.3 kHz, τ = 428 µs), and it acknowledges that the amplitude treatment fails there (E-11).

**Literature.** A temperature-dependent mismatch of ejection peaks is also seen in equal-mass gases [5] (C-001), where existing T-matrix theory reproduces the shift up to T/T_F ≈ 0.75 but not the jump [47] (C-002). That shows such discrepancies can be physical; it does not test this one.

**Alternatives.** (i) An offset of the frequency reference: the Cs transition shifts by 0.24 kHz/mG near 888 G (Ref. [40], C-006), so a field difference of ~20–30 mG between the reference and the data would shift the zero by 5–7 kHz, which is 0.7–1 E_F at the lowest densities. (ii) Incomplete equilibration at ten times lower Li density, where τ_F is ~4.5 times longer (B-02). (iii) Saturation effects on the peak shape at the stronger relative drive used at high T. (iv) Impurity–impurity effects at n_Cs/n_Li ≈ 0.17 (E-02). The paper names molaron population and three-body correlations as possible physical causes and says the observations "remain only partially understood".

**Standard practice.** P-9, P-22, P-25, P-35, P-39: a frequency shift claimed against theory needs the reference frequency and field stability documented for each dataset, and equilibration shown.

**Strongest reading.** Relative to the stated bare-transition reference, the measured ejection maxima at T/T_F ≳ 1 sit ≈8–10 kHz from zero while the FDA predicts ≈1–2 kHz; that this is a property of the polaron gas rather than of calibration, equilibration or drive treatment is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6, Fig. 12b, Sec. V; C-006
- **Would settle it:** For each Sec. V dataset, a bare-transition reference taken interleaved with the data (Li removed or in the non-interacting state) and a waiting-time series at the lowest density.

### E-06: "it remains constant for higher temperatures"

**Claim (verbatim).** "Instead of a reduction of the peak position, it remains constant for higher temperatures." (App. E, p. 9)

**Internal evidence.** Fig. 12b: the measured −E0/E_F rises from ≈0.48 at T/T_F=0.19 to ≈0.9 at 0.47–0.61, ≈1.0 at 0.73–1.35 and ≈1.1 at 2.16. It is roughly constant only above T/T_F ≈ 0.6; over the full range it roughly doubles. The main text (E-04) describes the same data in absolute units as approaching zero; the two descriptions use different units without saying so in the same place.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-3, P-5.

**Strongest reading.** In E_F units the measured peak position increases from about 0.5 to about 1.0 E_F up to T/T_F ≈ 0.6 and is roughly constant beyond.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12b
- **Would settle it:** A sentence matching the figure, with the measured peak positions and uncertainties tabulated.

### E-07: Injection at high T: broad unshifted peak, in agreement with predictions

**Check.** Fig. 12a (left) shows the two-branch structure disappearing and a broad peak centred near ħω = 0 at high T/T_F, with the predictions doing the same; the predicted flat tops (from the saturation treatment) differ in shape from the data, as the paper notes.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-08: FDA and Chevy essentially identical for T/T_F ≳ 0.2

**Check.** Fig. 12b shows the FDA (solid) and Chevy (dashed) curves indistinguishable at the line width over 0.2 ≤ T/T_F ≤ 2.2, at unitarity. As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-09: Equal-mass shift described by Chevy-type theory up to 0.75, jump not captured by any model

**Claim (verbatim).** "The polaron shift is well described by Chevy-type calculations up to T/TF ≈ 0.75, where it suddenly jumps to zero — a feature that is not captured by any existing theoretical model [25, 47]." (Sec. V, p. 6)

**Internal evidence.** Citation claim.

**Literature.** [5] (C-001) reports the jump near T/T_F ≈ 0.75 and says that beyond it the maximum stays near ω≈0 "as expected theoretically". [47] (C-002) states that its T-matrix results "perfectly reproduce the observed peak position … up to T/TF ≃ 0.75" and deviate above, and predicts "a sharp transition near unitarity" qualitatively. [25] (C-010, abstract) analyses the MIT ejection data with the non-self-consistent T-matrix and finds reasonable agreement for lifetimes while polarons are well defined. So: the first half is supported; "not captured by any existing theoretical model" is stronger than [47], which captures a sharp transition qualitatively but not quantitatively.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Chevy-type (T-matrix) theories reproduce the equal-mass ejection shift up to T/T_F ≈ 0.75; the jump there is not reproduced quantitatively by existing theories, though at least one predicts a sharp transition near unitarity.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002
- **Would settle it:** Rewording to "not reproduced quantitatively", citing [47]'s qualitative prediction.

### E-10: Molaron thermally populated at M/m=22; in equal mass only near the jump

**Claim (verbatim).** "Owing to the small splitting at our mass ratio, we expect that the molaron acquires a significant thermal population already at our lowest investigated degree of degeneracy. In the equal-mass case, by contrast, a significant molaron population is expected only at temperatures around the observed jump, cf. Ref. [6]." (Sec. V, p. 6)

**Internal evidence.** The first sentence follows from the T=0 mass-gap splitting below 0.05 E_F (D-08). The second sentence concerns the equal-mass gas at unitarity.

**Literature.** [6] (C-003) studies an equal-mass gas at T ≈ 0.2 T_F across interactions and finds polaron and molecule coexisting near the transition (which lies on the repulsive side of unitarity); it does not discuss T/T_F ≈ 0.75 at unitarity. The second sentence is therefore an inference by the authors, consistent with but not stated in [6].

**Alternatives.** Not applicable.

**Standard practice.** P-9.

**Strongest reading.** At M/m=22 the T=0 splitting implies substantial molaron population at T/T_F=0.19; the equal-mass comparison is plausible but not shown by [6].

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 10b; C-003
- **Would settle it:** An estimate of the equal-mass molaron fraction at unitarity versus T/T_F from a cited calculation.

### E-11: Amplitude mismatch shows limits of the Sec. III treatment

**Check.** Figs. 6 and 12a show the predicted peak amplitudes (after the inverse desaturation) differing from the data at higher T/T_F, and the injection predictions developing flat tops. The paper attributes this to the drive treatment; given that the line shapes otherwise follow the theory, this is the most direct reading of the figures.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 6 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
