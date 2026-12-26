# Phase 3: Group C, Resonator quality factors

### C-01: Mean Qi rises with deposition temperature

**Claim (verbatim).** "the mean Qi increases from 4 × 10^4 at room temperature to 4.2 × 10^5 at 300 ◦ C" (§2.3, Fig. 8)

**Internal evidence.** Fig. 8 medians are 3.8e4 and 4.0e5, consistent with the quoted means. The spread within a chip is far smaller than the factor of ten between chips. One chip per temperature, so the number is for these chips.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist items P-12.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** Box plots of eight resonators per chip agree

### C-02: Single-photon Qi of 2.3e6

**Claim (verbatim).** "reaches a single-photon internal quality factor of 2.3 × 10^6" (§2.4, Fig. 9(b); abstract)

**Internal evidence.** Fig. 8 shows 2.3e6 as a single outlier point; the other Stropic resonators end at 1.1e6 and the median is 1.0e6. Fig. 9(b) gives 2.1e6 at about one photon and 2.3e6 near ten. The inset labelled a representative fit dips only to about −2.8 dB. For a notch resonator the minimum is near Qc/(Qc+Qi), so that depth means Qi/Qc ≈ 0.4 and, with Qc ≤ 5e5, Qi ≤ 2e5. The inset is therefore either not of this resonator or Qc is far outside the stated range.

**Literature.** With Qc far below Qi the extraction loses accuracy [C-004]. Single-photon Qi up to 4.4e6 has been reported for aluminium on isotropically etched silicon [C-007], so the value is plausible.

**Alternatives.** Fit uncertainty, Fano asymmetry or a lucky resonator.

**Standard practice.** Shown fit of the quoted resonator and its Qc (P-13).

**Strongest reading.** One resonator reached about 2e6; the typical Stropic resonator reached about 1e6.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 8, 9(b), §4; C-004; C-007
- **Would settle it:** Raw S21 and fit for that resonator, with Qc, and a repeat cooldown.
- **Summary:** It is one outlier resonator; the same chip's median is about 1.0e6

### C-03: Improvement from 6e4 to 2.3e6

**Claim (verbatim).** "we demonstrate a 40-fold improvement in the internal quality factor of aluminum resonators, from 6 × 10^4 in untreated devices to 2.3 × 10^6 with both techniques applied." (§1; abstract)

**Internal evidence.** 6e4 matches the top whisker of the RT unetched box (6.1e4), not its median (3.8e4) or quoted mean (4e4). 2.3e6 is the single Stropic outlier. Median to median is 1.0e6/3.8e4 ≈ 26; best to best is 38.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Selection of extreme resonators.

**Standard practice.** Compare the same statistic at both ends (P-12).

**Strongest reading.** The typical Qi rose by about 25 times between the RT unetched chip and the 300 °C Stropic chip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8; §2.3
- **Would settle it:** Median or mean Qi ratio with chip-to-chip spread.
- **Summary:** Both end points are the best single resonators; typical improvement is about 25-fold

### C-04: Two orders of magnitude

**Claim (verbatim).** "demonstrating two-orders-of-magnitude improvement in quality factor" (Abstract)

**Internal evidence.** 2.3e6/6e4 = 38 (1.6 decades). Median to median is 26. Not marked headline separately: the headline content, the size of the improvement, is judged in C-03.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist items P-10.

**Strongest reading.** About 1.4 to 1.6 orders of magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: abstract (6e4 to 2.3e6); Fig. 8
- **Would settle it:** Replace with the computed factor.
- **Summary:** 2.3e6/6e4 = 38, not 100

### C-05: Forty times over the unetched baseline

**Claim (verbatim).** "an overall improvement of a factor of 40 times over the unetched baseline through the two fabrication techniques introduced in this work." (§2.3)

**Internal evidence.** The preceding sentence names the unetched 300 °C baseline: 2.3e6/4.2e5 = 5.5. Taking the RT unetched mean, 2.3e6/4e4 = 57; only the best RT resonator gives 38.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist items P-10.

**Strongest reading.** About 5 times over the 300 °C unetched mean for the best resonator, about 2.4 times for typical resonators.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.3; Fig. 8
- **Would settle it:** State which baseline and which statistic.
- **Summary:** The baseline just named (300 °C unetched) gives 5.5; the RT mean gives 57

### C-06: Stropic doubles Rtropic

**Claim (verbatim).** "Stropic roughly doubles the Qi of Rtropic" (§2.3, Fig. 8)

**Internal evidence.** Fig. 8: medians 1.0e6 and 6.8e5, ratio 1.47; whiskers 4.9e5–1.11e6 and 3.4e5–1.11e6 overlap almost completely. Only the single maxima (2.3e6/1.1e6) give two.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist items P-12.

**Strongest reading.** Typical Stropic Qi is about 1.5 times that of Rtropic on one chip each.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Would settle it:** Per-resonator values of both chips, compared frequency by frequency.
- **Summary:** Medians differ by about 1.5 and the ranges overlap

### C-07: Gain from smoothing alone

**Claim (verbatim).** "through surface smoothing alone." (§2.3)

**Internal evidence.** Rests on B-05. One chip per recipe; chip-to-chip variation unmeasured.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Chip-to-chip variation, residues, depth, undercut.

**Standard practice.** P-7.

**Strongest reading.** The 5 mTorr chip performed somewhat better than the 60 mTorr chip.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-05
- **Basis:** paper: §2.2–2.3; Fig. 7
- **Would settle it:** Matched-depth, matched-profile chips with measured sidewall roughness, more than one per condition.
- **Summary:** Single-variable premise not shown

### C-08: Etch-depth control

**Claim (verbatim).** "To rule out etch depth as the source of the improvement, we additionally measured an Stropic device etched to 3 µm rather than 4.2 µm and found consistent performance (see Supplementary Note S3)." (§2.3)

**Internal evidence.** No number or figure for the 3 µm device appears in the main text.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist items P-5, P-7.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2.3
- **Would settle it:** Supplementary Note S3 with the data.
- **Summary:** The data are in a note that is not in the arXiv record

### C-09: Improvement not from etch depth

**Claim (verbatim).** "these comparisons indicate that the Qi improvement arises from larger grains and the edge profile and silicon smoothness introduced here, rather than from etch depth." (§2.3)

**Internal evidence.** Depth is 0.27, 1.85, 3.88, 4.25 µm and median Qi 4.0e5, 6.2e5, 6.8e5, 1.0e6: the same order. Deeper trenches also lower interface participation, which is not simulated.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Participation reduction with depth; sonication applied to some chips and not others (§4).

**Standard practice.** P-16.

**Strongest reading.** Etched chips perform better than the unetched chip.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-08
- **Basis:** paper: Figs. 7, 8
- **Would settle it:** Equal-depth etches of different profile and smoothness, with participation simulations.
- **Summary:** Across the four etches Qi and depth rise together

### C-10: Single-photon regime

**Check.** Stated attenuations add to 116 dB (3×20 + 43 + 13). Fig. 9(b) reaches about one photon. No in-situ photon calibration is described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Attenuation budget and power sweep are consistent

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 3 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: see the Depends on lines of the registry
- Registry changes made in this phase: none
