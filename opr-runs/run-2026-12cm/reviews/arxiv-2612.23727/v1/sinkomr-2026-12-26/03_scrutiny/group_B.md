# Phase 3: Group B, Descriptor, data and design

### B-01: The predicted quantity is stacking sensitive

**Claim (verbatim).** "we develop a convolutional neural network (CNN) approach to estimate stacking-sensitive Raman 2D-band skewness from short-acquisition, low-S/N spectra" (Abstract)

**Internal evidence.** A CNN is built and tested against the Eq. 1 statistic (Figs. 2–4). That the statistic tracks stacking is carried by the colour-bar labels "ABC-like" and "ABA-like" (Fig. 3) and by mean spectra of low- and high-skewness groups that differ slightly (Fig. 5b). No independent stacking determination, threshold or classification error is given in the main text. The displayed values vary continuously on colour scales that start at zero (representative bare flake: 5th to 95th percentile 0.043–0.098; stack flake: 0.035–0.071, decoded from the maps).

**Literature.** ABA and ABC 2D line shapes differ at 532 nm [C-001], so an asymmetry statistic is physically reasonable. The cited skewness precedent uses another definition [C-007].

**Alternatives.** Spread in Eq. 1 can also come from strain, doping, edges, baseline or PDMS subtraction, and noise around the 70% threshold. The bare flake's clustered low and high patches favour a real domain contrast; nothing excludes the other sources for the stacks.

**Standard practice.** Validation of a new stacking descriptor against an independent method or reference spectra of known domains (P-15).

**Strongest reading.** The CNN estimates a line-shape statistic that is plausibly stacking dependent; its use to classify stacking is not yet demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 1, Figs. 3, 5b; C-007
- **Would settle it:** Infrared near-field imaging, or full line-shape assignment, of the same flakes, with an ROC curve for Eq. 1.
- **Summary:** the CNN estimates the Eq. 1 statistic; its power to separate ABA from ABC is not shown

### B-02: Sample-wise LOSO with training-only statistics

**Check.** Holding out whole flakes, taking thresholds, PDMS background and standardization from training samples only (p. 7) follows the leakage guidance [C-010]. Code is not available, so this rests on the description.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** held-out flakes and training-only statistics guard against pixel leakage

### B-03: Measured validation uses separate samples

**Check.** Page 5 states an independent sample set; p. 8 applies the deployment models without further training. The phrase on p. 7, "excluding the experimental-validation samples", reads as if they were part of the development data; a sentence saying they never were would remove the doubt. Mask thresholds come from the other 10 validation samples' references, which does not touch the evaluated flake.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** an independent sample set is stated

### B-04: Choice of high-S/N reference conditions

**Check.** The selection rests on Figure S2a,b, not supplied. The repeatability MAE of 0.0074 (p. 13) indicates the reference itself is noisy at about that level.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Figure S2.
- **Summary:** the supporting figure is in the missing supplement

### B-05: Choice of smoothing window

**Check.** The window (61 points, against 11 for the reference) applies to the Direct baseline and the CNN input. From the channel bands in Fig. 5b the spacing is roughly 0.5 cm-1, so the window would span roughly 30 cm-1 of a 50–75 cm-1 band (an estimate, not a stated value). The Direct errors, and so the percentage gains, may depend on it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Direct-calculation MAE as a function of window length.
- **Summary:** a 61-point window for the baseline and inputs cannot be checked

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: splits or merges, or none: none
