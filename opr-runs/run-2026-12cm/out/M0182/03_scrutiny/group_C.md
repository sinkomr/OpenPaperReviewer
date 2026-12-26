# Group C: Point-source (laser) experiments

### C-01: Only the probe outside the spot

**Claim (verbatim).** "Outside the laser spot, the sample is illuminated only by the iSCAT probe, so degradation is confined to the vicinity of the spot" (Results, p. 8)

**Internal evidence.** Fig. S7 (left): measured pump/peak is about 0.07 at 0.34 µm, 0.04 at 0.4–0.6 µm and 0.01 at 1.4 µm, far above the 250 nm Gaussian (0.006 at 0.34 µm). Estimate for 6.3 µW: integrating the digitised profile to 3 µm gives an effective area of about 0.35 µm², so the peak is about 18 µW/µm² ≈ 1.8 kW/cm², and 4 % of it is about 70 W/cm². The 'slow stage, which proceeds outside the directly illuminated region' (p. 10) is therefore still under 405 nm light.

**Literature.** None.

**Alternatives.** The far tail below one camera count may be a background-subtraction artefact; the points out to 1.4 µm are above that line.

**Standard practice.** Quote the irradiance where the measurement is made (P-13).

**Authors' reply.** The mean slow speed does not rise over a 14-fold power range (p. 10, Fig. S1), although the halo scales with power, and the SI (p. 23) says the pump has larger tails than a Gaussian. So the conclusion that the laser does not drive the slow front does not rest on darkness; the sentence needs correcting.

**Strongest reading.** The pump is strongest in the spot, with a weak but non-negligible halo over the whole region where the front moves.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. S7; paper: p. 8
- **Would settle it:** Pump-blocked and pump-profile data showing the irradiance at the front position for each power.
- **Summary:** The measured pump has broad tails: several percent of peak where the slow front moves.

### C-02: Spot width 250 nm

**Claim (verbatim).** "with a spot width of FWHM = 250 nm measured directly from raw, unfiltered images" (Results, p. 8)

**Internal evidence.** In Fig. S7 the measured points are 0.61 at 0.155 µm and 0.36 at 0.215 µm, so half maximum is near r = 0.18 µm and FWHM ≈ 0.36 ± 0.03 µm, wider also than the 320 nm Gaussian drawn there. The dose formula on p. 13 uses σ from 250 nm, although the doses also use the measured profile.

**Literature.** None.

**Alternatives.** 250 nm may refer to a different image or a core-only fit.

**Standard practice.** Report the measured profile used (P-13).

**Strongest reading.** The core of the spot is a few hundred nanometres wide.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S7
- **Would settle it:** The raw pump image and the fit that gave 250 nm.
- **Summary:** The paper's measured pump profile reaches half maximum near 0.36 µm full width.

### C-03: Interior degradation is slow

**Check.** Fig. 3e radii are at most about 0.9–1 µm at 150 s, against about 8 µm in Fig. 2a. The statement is about the main flake; Fig. S4 reaches about 2.4 µm in one direction at another power.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e
- **Summary:** Radii stay near 1 µm or less over 150 s for this flake.

### C-04: Anisotropy differs between flakes

**Claim (verbatim).** "These preferred directions are not reproducible across datasets but differ from flake to flake, indicating that they originate from the local structure of each crystal" (Results, p. 8-9)

**Internal evidence.** Fig. 3e is elongated toward about 0° and 315°; the two panels of Fig. S4 show sharp lobes near 105° and 300°. A fixed optical asymmetry would repeat.

**Literature.** [40] shows that nanoscale impurity clusters seed degradation in 3D perovskite films [C-007]; it is offered as an analogy.

**Alternatives.** Thickness steps, cracks and edges near the spot, all of which are also local structure. Choice of origin (the first-frame centroid is off centre in Fig. 3a) can add apparent anisotropy.

**Standard practice.** Optional: pre-degradation images of each flake.

**Strongest reading.** The preferred directions belong to the individual flake, not to the setup. Which structural feature causes them is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; paper: SI Fig. S4
- **Summary:** Three flakes show different preferred directions under the same optics.

### C-05: Two-step model beats Deal-Grove everywhere

**Claim (verbatim).** "The two-step model describes the data better than the DG model for all directions and datasets measured" (Results, p. 9)

**Internal evidence.** Fig. S5, left: from about 90° to 260° the Deal-Grove (shared) residual is equal to or below the two-step (shared) one in several directions (e.g. about 83 vs 101 nm at 180°). Right: at 300–320° it is lower (about 170 vs 230 nm at 310°). The independent two-step fits are lower, but they are not compared with independent Deal-Grove fits there. For the main dataset (Figs. S2, S6) the two-step model is preferred.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Compare models with equal freedom (P-7).

**Strongest reading.** The two-step model is better in most directions and clearly better for the main dataset.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S5
- **Would settle it:** A table of residuals for both models under the same sharing rule for every direction and dataset.
- **Summary:** Fig. S5 shows the shared Deal-Grove fit with equal or lower residual in many directions.

### C-06: Residuals and BIC

**Claim (verbatim).** "Specifically, the double-linear model fits the data with an rms deviation of 22 nm, against 126 nm for DG, thus ∆ BIC = +955 in favour of the double-linear model" (Results, p. 9)

**Internal evidence.** Deal-Grove is clearly worse in Figs. 3c and S2. But the black curve misses the data by tens of nm between 5 and 25 s (about 45 nm at 7 s in Fig. 3c; larger at 30°, 240° and 270° in Fig. S2), with long runs of one sign; BIC assumes independent errors, so +955 overstates the odds. The other datasets have residuals of 40–460 nm (Fig. S5). The 12 ΔBIC labels in Fig. S2 sum to about 310, which over 36 directions is compatible with 955. Fig. S2 also labels shared v_f = 77 nm/s and t_c = 5.7 s, against 7.2 s in Fig. 3c and a median v_f of 47 nm/s in Fig. 3d: at least two different fits of this dataset are shown without saying so. Fig. S6, apparently the same dataset, gives Deal-Grove ΔBIC of about 25–260 per direction (sum about 3000), which also differs from Fig. S2.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Residual diagnostics before information criteria (P-7).

**Strongest reading.** For the main dataset the two-step form fits much better than the Deal-Grove fit as implemented.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: SI Fig. S2; paper: SI Fig. S5
- **Would settle it:** Residual plots per direction, the number of points and parameters in the BIC, and which of the fits (shared or independent) gives 22 nm.
- **Summary:** Numbers apply to one dataset, and the visible structured residuals weaken the BIC.

### C-07: Slow, linear, anisotropic stage

**Claim (verbatim).** "followed by a slow (∼1–3 nm/s), linear and anisotropic expansion of the degraded region" (Abstract, p. 1)

**Internal evidence.** Fig. 3b traces are nearly straight after about 50 s; Fig. S1 means are 1.05, 2.3 and 2.6 nm/s; Fig. 3d spans 0.35–1.9 nm/s. Several directions in Fig. S2 still curve (0°, 330°), so 'linear' is approximate, and single directions range from below 0.1 to about 12 nm/s (Fig. S1 bars).

**Literature.** None.

**Alternatives.** A slowly decaying fast process would look nearly linear over 150 s.

**Standard practice.** Longer records would test linearity.

**Strongest reading.** After the first tens of seconds the front creeps outward at a few nm/s, at rates that depend on direction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d; paper: SI Fig. S1
- **Summary:** Late-time fronts are close to linear with mean speeds of 1–3 nm/s.

### C-08: Fast stage depends on laser power

**Claim (verbatim).** "a fast, power-dependent initial stage near the laser spot" (Abstract, p. 1)

**Internal evidence.** The median v_f rises from about 22 to 47 to 125 nm/s for 1.29, 6.3 and 18 µW (Fig. 3c inset), a factor of about 6 for a 14-fold power range. Each power is a different flake (p. 22), and Fig. 3b,c,e and S4 show large flake-to-flake differences. Fig. S3 shows that at fixed power v_f falls from about 210 to 14 nm/s as the threshold goes from 0.08 to 0.22, a factor of 15, so the absolute speed is a property of the analysis as much as of the front. The first points are at about 3.5 s, so v_f is an extrapolated initial slope of an exponential approach.

**Literature.** None.

**Alternatives.** Flake-to-flake differences; threshold crossing of a contrast that deepens with dose rather than a moving boundary; local heating.

**Standard practice.** Replicates and threshold robustness (P-1, P-5).

**Authors' reply.** One threshold for all powers would leave the ordering intact, and Fig. 4b also rises with power (about 24, 77, 195 nm/s). Flake and power remain confounded.

**Strongest reading.** In three flakes, one per power, the early apparent expansion was faster at higher power.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c inset; paper: Fig. 4b; paper: SI Fig. S3
- **Would settle it:** Several powers on several flakes (or several spots per flake) with the trend shown for more than one threshold.
- **Summary:** One flake per power, and the fitted speed depends as strongly on the detection threshold as on power.

### C-09: Fast speed range

**Claim (verbatim).** "whereas the fast velocity varies by less than a factor of 2 (47.2–74.7 nm s−1 ), as expected for a component driven directly by the laser" (Results, p. 10)

**Internal evidence.** Fig. 3d (log axis, ±3 %): v_f(φ) has a minimum of about 34 nm/s near 140° and a maximum of about 112 nm/s near 330°; its legend gives a median of 47 nm/s, which the text quotes as the minimum. The contrast with the slow component (factor of about 5) is much weaker than stated.

**Literature.** None.

**Alternatives.** The text may come from a different fit. Figs. 4b, S2 and S3 give about 77 nm/s at 6.3 µW at the stated 12 % level; S3 gives about 47 nm/s near 15 %, so Fig. 3 may use another level.

**Standard practice.** Numbers regenerated with the figures (P-2).

**Strongest reading.** The fast speed varies less between directions than the slow speed (3.3 against about 5).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** The corrected range from the fit that is plotted.
- **Summary:** Fig. 3d shows the fast speed running from about 34 to 112 nm/s, a factor of 3.3.

### C-10: Crossover at a common dose of 1 µJ/µm²

**Claim (verbatim).** "the crossover occurs at a radius where the accumulated dose reaches approximately 1 µJ µm−2 in all datasets, indicating that it is driven directly by excitation within the laser spot" (Results, p. 10)

**Internal evidence.** Fig. S7 (right, measured pump, ±20 %): about 2.3, 8.5 and 7 µJ/µm² at 1.29, 6.3 and 18 µW, a spread of nearly 4 and none near 1. Recalculated from the digitised profile with t_c = 25, 7.2, 5.8 s: 3.7, 8.7, 7.3 µJ/µm². The radius used is v_f·t_c, which inherits the threshold dependence of v_f (C-08). The final radius at 1.29 µW (0.59 µm) is larger than at 6.3 µW (0.34 µm).

**Literature.** None.

**Alternatives.** A dose within a factor of a few by coincidence of three flakes.

**Standard practice.** Show the constancy with error bars (P-8).

**Authors' reply.** "Approximately" means order of magnitude, far tighter than the Gaussian estimate (SI p. 23). A spread of nearly 4 over a 14-fold power range still does not show a common dose.

**Strongest reading.** The crossover doses agree to within about a factor of 4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Fig. S7; paper: p. 13
- **Would settle it:** The dose values and their uncertainties per dataset, and whether the crossover radius moves with threshold.
- **Summary:** The SI figure gives about 2, 8 and 7 µJ/µm², not 1 in all datasets.

### C-11: Slow speed independent of power

**Claim (verbatim).** "The slow stage, which proceeds outside the directly illuminated region, does not depend on the power: the mean vs stays at 1–2.6 nm s−1 between 1.3 and 18µW" (Results, p. 10)

**Internal evidence.** Means of 2.3, 1.05 and 2.6 nm/s show no monotonic trend and lie far below a proportional law (Fig. S1). Differences of 2.5× between flakes set the smallest effect that could be seen. 'Outside the directly illuminated region' conflicts with the pump tails (C-01).

**Literature.** None.

**Alternatives.** A weak power dependence hidden by flake-to-flake scatter.

**Standard practice.** Replication (P-1).

**Strongest reading.** The slow speed does not rise in proportion to power.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. S1; paper: SI Fig. S7
- **Would settle it:** Power steps on one flake, or several flakes per power.
- **Summary:** No trend across three flakes, but power is confounded with flake and the region is not dark.

### C-12: Slow speed varies with direction

**Check.** Fig. 3d runs from about 0.35 to 1.9 nm/s, a factor of about 5, matching the text within reading error at the low end.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Fig. 3d agrees within reading error.

### C-13: Slow speed insensitive to threshold

**Check.** Fig. S3 shows a flat mean v_s (1.2–1.4 nm/s) from 0.08 to 0.22, with larger changes in some directions at the extremes, as stated. The same figure shows the fast speed changing 15-fold, which the sentence does not mention (C-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI Fig. S3
- **Summary:** The mean slow speed is flat across thresholds.

### C-14: Gaussian dose estimate for two lower powers

**Claim (verbatim).** "As a first approximation, the Gaussian profile does a good job at estimating the crossover (final) radius for the two lower powers, but fails at the highest power" (SI, p. 23)

**Internal evidence.** Fig. S7 (right): Gaussian doses are about 5×10⁻⁵, 4 and 8×10⁻⁸ µJ/µm² for 1.29, 6.3 and 18 µW, against 2–9 with the measured pump. The 0.59 µm final radius at 1.29 µW lies well outside the 250 nm Gaussian (left panel). The Gaussian works only at 6.3 µW. Radius check (σ = 106 nm, threshold 4 µJ/µm², t_c = 25, 7.2, 5.8 s): predicted 0.33, 0.34, 0.36 µm against 0.59, 0.34, 0.73 µm.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Internal consistency (P-2).

**Strongest reading.** The Gaussian approximation is adequate only for the 6.3 µW dataset.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. S7
- **Would settle it:** Predicted against observed radius for each power.
- **Summary:** At 1.29 µW the Gaussian dose is four to five orders below the measured-pump value.

## Group C summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 6 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-07, C-08
- Registry changes made in this phase: none
