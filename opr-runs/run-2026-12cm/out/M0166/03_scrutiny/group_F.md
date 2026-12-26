# Phase 3: Group F, Sensitivity analyses

### F-01: Sensitive channels indicate use of asymmetry

**Claim (verbatim).** "This correspondence suggests that the CNN uses spectral information associated with 2D-band asymmetry." (Section 3.4, p. 15)

**Internal evidence.** High-sensitivity channels sit near the 2D maximum (Fig. 5b).

**Literature.** [29] is the saliency method; it does not bear on the interpretation.

**Alternatives.** Any regressor of a peak-shape quantity, including one using width or position, is sensitive near the peak; baseline channels carry little signal after normalization.

**Standard practice.** Perturb asymmetry at fixed width and position in synthetic spectra (P-6).

**Strongest reading.** The network relies mainly on channels near the peak.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** Prediction response to synthetic spectra that vary only asymmetry.
- **Summary:** gradients concentrate where the signal is; no test isolates asymmetry

### F-02: High-sensitivity channels matter more

**Check.** Fig. 5b: about 0.006 ± 0.005 against about 0. Ranking on the other 10 samples avoids selecting and testing on the same flake. The contrast is what peak against baseline channels would give.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5b shows the contrast; channels were ranked on the other flakes

### F-03: Neighbours contribute

**Check.** Fig. 5c: centre 32.7%, neighbours 67.3% in sum; ΔMAE about 0.0018. Replacing neighbours with spectra from elsewhere shows dependence on them, which is what is claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5c agrees; the centre dominates

### F-04: Same behaviour for stacks

**Check.** Only the two numbers are in the main text; spreads and the low-sensitivity control are in Figure S4.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Figure S4.
- **Summary:** Figure S4 was not supplied

### F-05: Predictions depend on selected features and neighbours

**Claim (verbatim).** "Sensitivity and input-replacement analyses further supported the contributions of selected Raman-shift channels within the 2D band and neighboring spectra to estimation accuracy." (Abstract)

**Internal evidence.** F-02 and F-03 give the perturbation results with per-flake consistency.

**Literature.** No outside source is needed.

**Alternatives.** The dependence does not identify what physical feature is used (F-01).

**Standard practice.** Perturbation with a matched control, done.

**Strongest reading.** As written; the stack evidence is partly unseen.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** replacement experiments show both dependences on bare flakes

## Group F summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
