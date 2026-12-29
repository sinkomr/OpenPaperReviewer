# Scrutiny, group D: Predictor

### D-01: Predictor built and scored held-out

**Claim (verbatim).** "from the measured gap-dependent diffusivities D∥ (h) and D⊥ (h) we build a Fokker–Planck predictor of the future gap and score it on held-out releases." (Abstract; Methods, p. 10)

**Internal evidence.** A 70/30 release split (338/146, 104/45) with a fixed seed; Eq. (3) and numerics are given.

**Literature.** No outside source is needed.

**Alternatives.** Choice between two hydrodynamic forms uses training data only.

**Standard practice.** Splitting by release avoids leakage between frames; one split, no cross-validation.

**Strongest reading.** A predictor was built and scored on held-out releases at 12 and 23 °C.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 10; S5; Table S5
- **Summary:** The split is by release, the field is fitted on training releases only, and scores are on the rest.

### D-02: Width recovered to 800 ms

**Claim (verbatim).** "It recovers the 90 % width of the gap distribution up to 800 ms" (Abstract; Fig. 6a, Table S1)

**Internal evidence.** Data/model (α=1): 141/128 at 10 ms, 366/398 at 100 ms, 686/803 at 400 ms, 1132/1160 at 800 ms: −9 %, +9 %, +17 %, +3 %. No 23 °C widths are reported.

**Literature.** No outside source is needed.

**Alternatives.** Agreement in width mainly tests that the fitted scale reproduces short-time D. Slow tracker wander would also widen the data: at 23 °C the unfiltered gap from file and video has median correlation −0.06.

**Standard practice.** Uncertainties on the widths and a second temperature would be normal (P-2, P-7).

**Strongest reading.** At 12 °C the model reproduces the laboratory-file widths to within about 20 %.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a; p. 4; S6
- **Would settle it:** Widths with bootstrap errors at all temperatures, repeated on retracked video at 23 °C.
- **Summary:** Shown at 12 °C only, with deviations from −9 % to +17 %, on laboratory centroids whose slow component failed to match the images at 23 °C.

### D-03: Size of the overestimate

**Check.** 777/686 = 1.13 (α=0) but 803/686 = 1.17 (α=1); 398/366 = 1.09 at 100 ms. The quoted range mixes the two conventions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4, data 686 nm, model 777 and 803 nm
- **Would settle it:** State the range for each α.
- **Summary:** At 400 ms the α=1 model, used elsewhere for the widths, is high by 17 %; 13 % holds only for α=0.

### D-04: α adds nothing to the forecast

**Check.** Table S3 CRPS at 800 ms: 199, 197, 199 nm. At 23 °C α=1 is lower (190 against 199), which the text calls an indication from 45 test releases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S3; Table S4
- **Summary:** At 12 °C CRPS differs by at most 2 nm between conventions; the 23 °C hint is reported as unresolved.

### D-05: Need for the calibrated field

**Check.** The Brownian baseline uses the calibrated D∥(h0) and has CRPS 201 against 199 nm. Using unscaled water theory would surely change the width (scales 0.45–0.66), but neither that nor a constant-D run is reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; p. 10 baseline definition
- **Would settle it:** Widths and CRPS from a constant D and from the unscaled field.
- **Summary:** No run without the calibrated field is shown; the only baseline already uses D∥(h0) and scores within 2 nm.

### D-06: α moves only the mean

**Check.** α=0 and α=1 widths are 1102 and 1160 nm at 800 ms, 777 and 803 nm at 400 ms. The α-dependent drift varies with h, so it reshapes the density.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. 6a caption
- **Would settle it:** Say the width depends weakly on α.
- **Summary:** α also changes the width, by 5 % at 800 ms, as the paper's own caption says.

### D-07: Small skill at 23 °C

**Check.** (85−83)/85 = 2.4 %, (122−116)/122 = 4.9 %, (162−155)/162 = 4.3 %, (197−190)/197 = 3.6 %. No uncertainty on the skill is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S4
- **Summary:** Rounded table values give 2.4–4.9 %, within rounding of the quoted range; the text calls it an indication only.

### D-08: First passage cannot resolve α

**Check.** −0.48±0.05 against −0.52±0.06 at 12 °C and −0.47±0.10 against −0.48±0.12 at 23 °C; arrival fractions 0.51 observed against 0.56 and 0.67. 'Too short' is one reason; sample number is another.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S2; S3
- **Summary:** The log-likelihoods of the two conventions differ by less than their errors.

### D-09: Synthetic recovery of α

**Check.** −0.541/−0.575 and −0.522/−0.546 favour the true value in both cases, with 360 trajectories each and no repeats. Localisation noise, fusion removal and projection are not simulated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S3
- **Would settle it:** Many seeds with noise, exclusions and 3D motion included.
- **Summary:** One realisation per convention, no error on differences of 0.02–0.03, and no tracker noise: a sign check, not a bias test.

### D-10: Network against scaled field

**Check.** Read from Fig. S4 at 300 dpi (±0.01 µm²/s): 23 °C D∥ at 900 nm, network ≈0.08, scaled form ≈0.15; D⊥ at 200 nm, ≈0.095 against ≈0.13. Shapes also differ: the network D∥ falls beyond 600 nm, which would reverse the sign of D∥' there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4
- **Would settle it:** α and widths recomputed with the network field.
- **Summary:** Inside 80–950 nm the curves differ by up to about a factor of two in D∥ (23 °C, 900 nm) and about 30 % in D⊥.

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
