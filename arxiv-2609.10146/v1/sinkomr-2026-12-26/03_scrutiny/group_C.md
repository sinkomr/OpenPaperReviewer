# Group C

### C-01: Mapped resonators

**Check.** Matches the deposited mapping (1012 before trimming). Table I's mapped counts and Fig. 5 are consistent; the text's 1008 after trimming sits against 1020 non-empty entries in the deposited after-trimming list, which includes the untrimmed or displaced ones.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Counts agree with Table I.

### C-02: Yield before and after trimming

**Claim (verbatim).** "an increase in yield from 76 % to 94 %" (Abstract; Fig. 4e; Table I)

**Internal evidence.** 782 and 962 of 1024 (76.4 % and 93.9 %), recomputed here from the deposited frequencies with λmin = 4/Ql at Ql = 5 × 104, counting every resonator of a close pair as lost and excluding those above 8.2 GHz.

**Literature.** Criterion of this kind is standard [C-001, C-002].

**Alternatives.** The result depends weakly on the criterion: with the measured mean Ql of 4.4 × 104 the counts are 761 and 960 (74.3 % and 93.8 %).

**Standard practice.** Same denominator and criterion before and after (P-12). No uncertainty quoted (P-2); it is a count on one array.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4e, Table I
- **Summary:** Reproduced from the deposited data with the same criterion before and after.

### C-03: Body text says 95 %

**Check.** Fig. 4e, Table I, the abstract and the conclusions give 94 % (962/1024 = 93.9 %). 95 % is what 962 gives over 1012.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4e, Table I
- **Would settle it:** Change 95 % to 94 %.
- **Summary:** The paper's own figure and table give 94 %.

### C-04: Scatter reduction by more than 30

**Claim (verbatim).** "show a reduction in frequency scatter from 1.1 × 10−2 to 3.5 × 10−4" (Abstract; Sec. III A; Fig. 5)

**Internal evidence.** Fig. 5 annotates 1.1e-2 (quadratic trend removed) and 3.5e-4 (no removal); recomputed 1.11e-2 and 3.54e-4, ratio 31. The after-trimming value is a standard deviation about a mean of −8.4e-4 (recomputed; Fig. 5d,e), an offset the text does not mention; a common offset does not cause collisions.

**Literature.** No outside value needed.

**Alternatives.** A favourable choice of detrending would matter for the before value: none is applied after, and without it before is 1.6e-2, a larger ratio.

**Standard practice.** Quote the offset and an uncertainty (P-2); neither changes the factor.

**Strongest reading.** As written, for scatter about the mean.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Both numbers reproduced from the deposited data.

### C-05: Yield gain caused by lower scatter

**Check.** The yield is a collision count on the same resonators; only their frequencies changed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the definition of the yield used.

### C-06: Spatial patterns corrected

**Check.** Fig. 5f shows no radial or edge structure; its range is about 2.5e-3 against 50e-3 for Fig. 5c, with row striping from the frequency layout.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 5c and 5f.

### C-07: Striping from finger-pair transitions

**Check.** Fig. 5d shows sawtooth steps that begin at the dashed transition lines below 6 GHz, and the inset of Fig. 3c shows steps in the simulation. The row layout maps frequency onto position.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Steps coincide with the transitions in Fig. 5d.

### C-08: Lower limit of the trimming scatter

**Claim (verbatim).** "we then find the lower limit as σlim ≈ std(λtrim M )/√2 = 4.9 × 10−5" (Sec. III A, p.7)

**Internal evidence.** The text gives σlim ≈ std(λtrim)/√2 = 4.9 × 10−5. From the deposited frequencies, std(λ)/√2 of the lower band is 1.8 × 10−4 (spacings below 2e-3); a robust width from the interquartile range is 7.9 × 10−5 (lower band) and 1.05 × 10−4 (upper). The deposited script yield.py does not take a standard deviation: it sets std = FWHM of the kernel density estimate / Q / 2.355 / √2, the width of the central peak only.

**Literature.** No outside value needed.

**The authors' reading.** The text and the Fig. 4 caption say the width comes from a kernel density estimate and call the result a lower limit, so a core width is partly disclosed; the written std(λ) is not what was computed.

**Alternatives.** A Gaussian core with broad tails (Fig. 4d shows spacings from 0 to 85 linewidths) explains the difference. The tails are part of the same trimming and include collided pairs.

**Standard practice.** State the estimator (P-5). The KDE width excludes exactly the events that cause collisions.

**Strongest reading.** The central peak of the lower-band spacing distribution has a Gaussian-equivalent scatter of about 5 × 10−5 per resonator. It is not the standard deviation of λtrim, and not an established floor of the method.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III A, Fig. 4d; C-007
- **Would settle it:** Report std(λtrim), or state that a peak FWHM is used and show how much of the array it describes; repeat trimming or cooldowns to measure the floor.
- **Summary:** 4.9e-5 is reproduced as a peak width; the standard deviation the formula names is about 1.8e-4.

### C-09: Nearly 4000 pixels per octave

**Claim (verbatim).** "This value would enable multiplexing factors of nearly 4000 per octave if λmin = 8.0 × 10−5" (Sec. III A, p.7)

**Internal evidence.** Fig. 1 at σ = 4.9 × 10−5. Recomputed for 95 % yield, λmin = 8e-5, one octave: with Eq. (1) as printed N ≈ 3950; with 2σ (A-01) N ≈ 3200; with σ = 8 × 10−5 (robust width, C-08) N ≈ 2300; with σ = 1.8 × 10−4 N ≈ 1300.

**Literature.** No array of that density is reported by the paper.

**Alternatives.** Gaussian independent errors are assumed; the measured spacing distribution has heavier tails.

**Standard practice.** A projection should use a scatter estimate that includes the tails (P-7, P-11).

**Strongest reading.** Arrays of a few thousand pixels per octave would be possible if only the core scatter remained; 4000 is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-01, C-08
- **Basis:** paper: Fig. 1, Sec. III A
- **Would settle it:** Recompute with the corrected formula and the full measured distribution.
- **Summary:** Rests on the mis-scaled Eq. (1) and a peak-only width.

### C-10: Loaded Q unchanged

**Check.** The deposited values give Ql = (4.37 ± 1.83) × 104 before and (4.41 ± 1.63) × 104 after, as stated. They cover 601 and 823 of the resonators, a subset the paper does not mention (the deposited notebook masks collided, nonlinear and poorly fitted ones). On pixels present in both, the median ratio is 0.99.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Population means and spreads agree; the fitted subset should be stated.

### C-11: Noise unchanged by trimming

**Claim (verbatim).** "We also compare the average power spectral density of the noise from two random sets of 10 detectors from before and after trimming, each spanning the whole frequency range, and find no significant difference." (Sec. III A, p.7; Concl.)

**Internal evidence.** One sentence in Sec. III A; no figure, spectrum, chip, power or temperature. The deposited noise.py reads a folder "device D"; its file headers name chip LT402chip1, while device A is LT402chip6. Recomputed here from the 24 deposited 50 kHz time streams (10 before, 14 after): mean per-detector noise level changes by −1.0 to −1.5 dB with a standard error of 1.6–1.8 dB between 10 Hz and 10 kHz, so no significant difference on that chip. Phase 7 repeated this on the deposited 1 MHz streams, the sampling the paper states: −1.4 to +0.2 dB, standard error 1.3–1.8 dB, between 100 Hz and 400 kHz. The deposit's README lists device D as noise data before and after trimming. Its file list has no noise data for device A and no design, mapping or trim file for chip LT402chip1, so whether that chip was trimmed as device A was cannot be checked. The after set is 14 spectra (15 detectors listed), not 10.

**Literature.** The deposit is the authors' own [C-007]. Trimmed arrays with unchanged noise have been reported for other designs [C-001, C-002].

**Alternatives.** A change smaller than about 3 dB would not be resolved. Different detectors and read powers enter the two sets. A second chip can differ in processing from device A; the file header reads "nibbled" for the after set.

**Standard practice.** Spectra shown, same array as the headline result, matched conditions (P-10, P-13).

**Strongest reading.** On a different chip (LT402chip1), two small detector sets show no noise difference within about 3 dB. The paper does not show this for device A, nor say the chip is different.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III A (assertion, no figure); C-007
- **Would settle it:** Show before and after spectra, name the chip and detectors, or measure device A.
- **Summary:** The noise data come from another chip than the trimmed array, are not shown, and resolve only changes of a few dB.

## Group C summary

- Verdicts: 7 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04, C-08
- Registry changes made in this phase: none
