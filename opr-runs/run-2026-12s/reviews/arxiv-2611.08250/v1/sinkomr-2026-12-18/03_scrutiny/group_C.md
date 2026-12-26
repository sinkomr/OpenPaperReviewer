# Group C: Thermal and mass-balance model and its fit

### C-01: The model predicts a varying zone size

**Claim (verbatim).** "In contrast to the classical Scheil–Pfann description, which assumes a constant molten-zone volume, the present model predicts significant variation in molten-zone size throughout the process" (Sec. 3.2, p. 6)

**Check.** A statement about the model's output: Fig. 3 shows zone lengths ≈ 14 mm at 0.7 ks, ≈ 9 mm at mid-run and a long zone at the end; Fig. 6 gives h_w ≈ 15.2, 8.4, 19.8 mm at z_s = 7.4, 28.5, 46.2 mm (read, ±0.3 mm). As a statement of what the model gives, it is correct. Whether the real zone varies like this is judged in E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 3 and 6 show the model's zone height varying between ≈ 8 and ≈ 20 mm.

### C-02: The model reproduces the dominant features

**Claim (verbatim).** "the coupled mass-balance calculation reproduces the dominant features of the measured composition profiles" (Abstract; Sec. 3.3)

**Internal evidence.** Fig. 4 and Fig. 10: the model follows the rise in Mn and fall in Ga to z ≈ 30 mm, the reversal near z ≈ 30 to 46 mm, the kink at ≈ 46 mm, the rise to ≈ 58 mm and the terminal jump. Residuals (read): up to +0.7 at.% in Mn near z = 39 to 40 mm (data above the model) and −0.6 near z = 45 mm; Ga within ≈ 0.4. No residual statistic is given. Order of magnitude: residuals of ≈ 0.5 at.% against a profile range of 11 at.% in Mn is a match of ≈ 5 %.

**Literature.** Not applicable.

**Alternatives.** The match is a calibration, not a prediction. App. A.7 (p. 16) describes manual adjustment of the power, the bar length l_bar, the start position z_init, the seed top z_seedTopEnd and the master composition (Mn, Ga) to five features of this one profile (arrows 1 to 5 in Fig. 10); the seed profile is a linear fit to the same XRF scan, and K*_Mn, K*_Ga come from the tail of it. About ten adjustable numbers for five features plus a smooth curve. A good match is therefore expected. The paper says this in App. A.7 ("inverse identification").

**Standard practice.** A fit of this kind should give the residual and the parameter uncertainty, and say which parameters are degenerate (P-3, P-21, P-28). None given.

**Strongest reading.** With about ten parameters tuned to the profile, the model matches its main features to ≈ 0.5 at.%. That is what "reproduces" says; it is not a test of the model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 10; App. A.7
- **Summary:** Figs. 4 and 10 show the fitted model following the profile to ≈ 0.5 at.%; the match is a calibration, which E-02 and F-01 take into account.

### C-03: How the initial composition was set

**Claim (verbatim).** "The initial solid composition was prescribed from the experimentally measured longitudinal composition profiles of the seed crystal and polycrystalline feed rod." (Sec. 3.3, p. 6)

**Internal evidence.** App. A.2 (p. 13) says the initial profile "was re-constructed from X-ray fluorescence measurements of the grown Ni–Mn–Ga crystal" and the seed approximated by a linear gradient; for the feed, Table 2 lists one constant composition (Mn 0.290, Ga 0.21) and App. A.7 (p. 16) says the master composition was "adjusted ... to fit the experimental data". The feed rod has no measured profile in the paper (cf. A-07); nominal is Mn 28.5, Ga 21.5 (Sec. 2.1). So the feed part of the claim is contradicted by the appendix; the seed part holds only for the as-grown seed stump of this crystal.

**Strongest reading.** The seed profile was taken from the XRF scan of the grown crystal; the feed composition is a fitted constant.

**Possible reply of the authors (Phase 7).** The feed composition is the measured one, tuned within its uncertainty (29.0 against 28.5 at.% nominal). Answer: no feed profile or feed measurement appears anywhere in the paper; App. A.7 step (iv) says the master composition was "adjusted" so that the calculated composition fits the experimental data, and Fig. 9 draws it as a constant. A constant fitted to the output is not a measured longitudinal profile, so the verdict rests on these locations in the paper. The seed half of the claim holds in a loose form, which would make Partially Supported the alternative; Contradicted is kept because the sentence names "profiles of the seed crystal and polycrystalline feed rod" and the second is contradicted by the paper's own appendix. The consequence is Minor: the fit is declared in App. A.7.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. A.2, p. 13; App. A.7, p. 16; Table 2; Fig. 9
- **Would settle it:** the measured feed-rod profile, or a statement that the feed composition is a fitted constant.
- **Summary:** the appendix says the feed composition is an adjusted constant, not a measured profile.

### C-04: K* constrained from the tail

**Claim (verbatim).** "The effective partition coefficients were constrained experimentally from the sharp composition change observed near the end of the re-solidified bar, using the mean compositions measured immediately before and after this transition" (Sec. 3.3, p. 7)

**Internal evidence.** Fig. 4 arrows (read): Mn 30.25 / 33.79 = 0.895; Ga 20.48 / 19.17 = 1.068; stated 0.900 and 1.065 (agreement within the reading, ±0.01). Two caveats. First, the measured Mn does not form a plateau after the jump: the last XRF points climb from ≈ 31 to ≈ 34 at.% (z ≈ 58 to 62 mm) and the scan stops ≈ 4 mm before the end of the 66 mm bar; the "after" value of 33.8 is the model's level, close to the last point only. If the true melt value at lamp-off were 34.3, K_Mn = 0.88. Second, the method equates the quenched residue with the melt at the interface at lamp-off, which assumes a mixed melt and no further partitioning in the quench (the paper says as much on p. 7 and in App. A.7). No uncertainty on K* is given (P-3).

**Strongest reading.** K*_Mn ≈ 0.90 ± 0.02 and K*_Ga ≈ 1.065 ± 0.01 (this review's reading), as effective values for the end of the run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 9; App. A.2
- **Would settle it:** XRF to the very end of the bar and the uncertainty of the plateaus.
- **Summary:** the ratios reproduce 0.90 and 1.065 within the reading, but the Mn "after" value is not a plateau and no uncertainty is given.

### C-05: K* close to the Bridgman values

**Check.** Against the paper's own quotation of [29] (0.89, 1.06): 0.900 / 0.89 = 1.011; 1.065 / 1.06 = 1.005, so the two sets are within ≈ 1 %. [29] itself was not opened (B-02), so agreement with the source rests on the paper's quotation. Note that K*_Ni is not a free value: Ni is the balance, which implies K_Ni ≈ 1.047 at the tail (47.04 melt, 49.27 solid) against 1.04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** the numbers agree with the values the paper quotes from [29]; [29] was not read.

### C-06: Use of K* at similar growth rates

**Claim (verbatim).** "The similarity of the fitted effective partition coefficients suggests that the macroscopic segregation behaviour remains comparable within this slow-growth regime and supports their use for simulations at similar growth rates." (Sec. 3.3, p. 7)

**Internal evidence.** The comparison is with "2 mm h−1 in the previous BS study [39]", but [39] is a rapid floating-zone paper by its record, and the Bridgman study with the K values is [29]. The K* here are not fitted but read from the tail (C-04). The model's own v_s covers ≈ 4 to 10 mm/h in this one run (Fig. 6), so K* are already applied over a factor 2.5. The paper states that K* are phenomenological (p. 7, p. 9).

**Strongest reading.** Two sets of K, from a 2 mm/h and a 5 mm/h growth, agree to 1 %. Whether they hold at other rates is not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, p. 7; Fig. 6; Refs. [29], [39] as cited
- **Would settle it:** the same K* measured in a second growth at another translation rate.
- **Summary:** the similarity is shown, the extension to other rates is not, and the cited study is mislabelled.

### C-07: The model reproduces the molten-zone evolution

**Claim (verbatim).** "Coupled finite element method and mass-balance modelling reproduces the molten-zone evolution and composition segregation." (Highlights)

**Internal evidence.** The composition segregation is matched (C-02). No measured zone evolution is shown: Sec. 2.2 gives ≈ 10 mm as the visual zone height at melt-in, against h_w ≈ 15.2 mm at the start of re-solidification in Fig. 6 (h_w is the equivalent height of volume; the visual height is a different measure, so this is not a clean contradiction); Sec. 3.1 says zone size "cannot be reliably monitored". The EBSD (D group) checks one aspect of the interface shape. "Reproduces the zone evolution" implies a match to measured zone evolution that the paper does not have.

**Alternatives.** The zone evolution is an output of a calibrated model; its agreement with the profile is a condition of the calibration.

**Strongest reading.** The model calculates a zone evolution that is consistent with the composition profile it was tuned to; this narrower statement is established (Sec. 3.3: the profile "arise[s] from the evolving molten-zone volume and geometry calculated by the thermal model"), the reproduction of a measured zone evolution is not. Phase 7 changed the verdict from Unsupported to Partially Supported for this reason (the composition half of the claim holds); severity stays Major because the Highlights read as a validation of the zone history.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Highlights; Sec. 3.1, p. 5; Sec. 2.2, p. 2; Fig. 6
- **Would settle it:** a measured zone height against time (video through the sapphire), compared with h_w.
- **Summary:** the composition profile is matched (a calibration), but no measured zone evolution is compared with the model.

### C-08: A model that reproduces the experimental configuration

**Claim (verbatim).** "using an axisymmetric geometry reproducing the experimental configuration" (Sec. 3.2, p. 5)

**Internal evidence.** Only the Ni–Mn–Ga rod is modelled (7 mm diameter, 66 mm length). The sapphire tube, which conducts, absorbs thermal radiation and encloses the zone, is not in the geometry; radiation goes to a 300 K ambient (Eq. 7). The feed rod was cast at 6 mm (Sec. 2.1) into a 7 mm tube: if its diameter was 6 mm, melting it into the tube shortens it by (6/7)² = 0.735 (a volume deficit of 26.5 %), i.e. an 80 mm feed gives ≈ 58.8 mm of 7 mm rod. That matches the length of the re-solidified part (66 − 7.4 = 58.6 mm) if the feed was the full 80 mm of the mould (the feed length and its final diameter are not stated, so this is a consistency, not a finding) and is far from "slightly" undersized; the model's rigid 7 mm rod of fixed length l_bar (fitted) does not follow this. The paper says the mismatch near position 3 may arise from this (App. A.7). The absorbed power (65 W against lamps at 42 % of 1000 W each) is a fit parameter.

**Strongest reading.** The model reproduces the dimensions of the final rod, not the tube, the feed geometry or the radiation environment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1; Sec. 2.2; Sec. 3.2; App. A.1; App. A.7; Table 2
- **Would settle it:** a sensitivity run with the tube and the 6 mm feed, or the absorbed power measured with a calorimeter.
- **Summary:** the tube and the feed-to-tube gap are not modelled, and the effect on h_w and v_s is not shown.

### C-09: Thermophysical data from Brillo et al.

**Claim (verbatim).** "Thermophysical properties of the Ni–Mn–Ga alloy were taken from Brillo et al. [30]." (Sec. 3.2, p. 5)

**Internal evidence.** The record of [30] matches. The paper itself could not be opened (C-003), so none of the numbers could be matched. Eq. (5), as printed on p. 11, is discontinuous at 1028.15 K: 25·exp(−70/T) = 23.4 W m⁻¹ K⁻¹ from below, 12.29 − 4.0×10⁻³ × 1028.15 = 8.18 from above (recomputed), a factor 2.9, and Fig. 8 shows a step in dT/dz near z ≈ 10 to 11 mm (≈ 7 to ≈ 11.5 K/mm), attributed to the B2–L2₁ transformation. Whether this is a misprint or in the model is not clear from the paper. In the liquid, k = 2.1 + 8.8×10⁻³ T = 14.5 W m⁻¹ K⁻¹ at 1405 K, a jump from 6.7 at 1405 K from below.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Eq. (5), p. 11; Fig. 8; C-003
- **Would settle it:** Table or fits of k(T), Cp(T), ρ, L, T_m in [30], and a statement whether Eq. (5) is as implemented.
- **Summary:** [30] was not opened, and Eq. (5) as printed is discontinuous at 1028 K.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-01
- Registry changes made in this phase: none
