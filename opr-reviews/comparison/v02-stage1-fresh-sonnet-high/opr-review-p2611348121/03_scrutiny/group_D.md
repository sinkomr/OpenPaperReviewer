# Group D: Validation on synthetic fluctuators

### D-01: Localization of a synthetic vertical fluctuator

**Claim (verbatim).** "In Fig. 3, we demonstrate localization for one of the vertically oriented synthetic fluctuators with an electric dipole moment of 6 eÅ." (Results, p. 4; Fig. 3)

**Internal evidence.** Synthetic observables were generated from the same simulation, with assumed uncertainties of 50 µV and 1 µeV/mV (Fig. 3b) and 20 µV and 0.1 µeV/mV (Fig. 3c). With the larger uncertainty the allowed set runs from z = 5 to 79 nm, x = -179 to -65 nm and y = 178 to 265 nm, with dipoles of 3 to 10 eÅ and 0.04% horizontal configurations. With the smaller uncertainty only vertical configurations remain, with 6 eÅ except one at 5 eÅ, in z = 16 to 38 nm, x = -160 to -158 nm and y = 195 to 200 nm. The text never says that the true location of this synthetic fluctuator lies inside those regions and the caption of Fig. 3 does not mark it (Fig. 7, by contrast, marks the true positions with crosses). The data and the inversion share one simulator, one mesh and one set of material parameters, so no model mismatch is tested (C-012). The tolerance is one size for all observables, where the real intervals differ by a factor of 15 between SS2 and T1 (A-04). The chosen fluctuators are "a few representative" ones; how they were chosen is not stated (P-21).

**Literature.** C-012: "The inverse crime occurs when the same (or very nearly the same) theoretical ingredients are employed to synthesize as well as to invert data in an inverse problem"; only the abstract was opened. C-011 treats model discrepancy.

**Alternatives.** The shrinking of the region may partly reflect the shared model; with an independent forward model the region could be shifted or empty.

**Standard practice.** Validation should include a known source recovered inside the stated region, with the data produced differently from the inversion model, at the noise of the real data (P-6, P-24).

**Strongest reading.** For one vertical 6 eÅ synthetic source, tightening the assumed uncertainty from (50 µV, 1 µeV/mV) to (20 µV, 0.1 µeV/mV) shrinks the allowed set from near the full depth of the device to a column 22 nm tall and 2 nm by 5 nm across, and recovers orientation and magnitude; recovery of its position is not stated in the text.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4 and Fig. 3; paper: Fig. 7 (crosses marked there but not in Fig. 3); C-012
- **Would settle it:** a table of true position, dipole and region for many synthetic sources, generated with a different mesh or parameter set than the inversion
- **Summary:** One same-simulator case; whether the true position lies in the region is not stated for Fig. 3.

### D-02: Vertical fluctuators are localized better

**Check.** Of five synthetic fluctuators shown, two are vertical (Fig. 3, Fig. 7b) and three horizontal (Fig. 7a, c, d). The vertical ones have the narrower allowed volumes, and Appendix D says the volumes "are large" for Fig. 7(a) and (d). The depths and positions also differ between cases (the horizontal sources in 7(a) and (d) lie near the top and bottom of the domain respectively), so orientation is confounded with position. The paper also gives a mechanism (larger lever arms and sensor shifts for vertical dipoles, see D-03), which supports the direction of the effect. "Generally" rests on n = 2 against n = 3.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 7; paper: Appendix D
- **Would settle it:** the same procedure over a grid of positions for each orientation, reporting region volumes
- **Summary:** The direction is plausible and shown in two of five cases; "generally" rests on very few cases confounded with position.

### D-03: Vertical fluctuators are "much more likely" to be measured

**Claim (verbatim).** "This indicates that it is much more likely that a vertically oriented fluctuator is measured because they result in a stronger shift to the chemical potential of the sensing dot compared to horizontally oriented fluctuators of the same electric dipole moment." (p. 4; Fig. 4)

**Internal evidence.** Fig. 4(d) counts configurations with a sensor shift below 20 µV: about 1, 5 and 6 x 10^6 for z, x and y (readings from a small bar chart, each about 0.5 x 10^6). The paper does not give the total number of configurations per orientation; counting the stated grid (191 x 141 positions, about 67 allowed depth planes, 10 dipole values) gives about 1.8 x 10^7 per orientation (see 07_verification). On that count about 5% of vertical and about 28 to 33% of horizontal configurations are undetectable, so detectability is about 95% against 70%, a ratio of about 1.3 to 1.4, not "much more likely"; the denominators are my own count and are not stated in the paper. The test also uses the 20 µV threshold, whereas the observed shift is about 200 µV, and assumes a uniform prior over orientation, position and magnitude. The direction (vertical dipoles shift the sensor more) is supported.

**Literature.** None.

**Alternatives.** The prior over orientations of real defects is unknown.

**Standard practice.** A statement about relative likelihood should compare likelihoods of the observed value under each hypothesis (P-14, P-20).

**Strongest reading.** Vertical dipoles of a given size produce larger sensor shifts, so fewer of them fall below the detection threshold than horizontal ones; the size of the preference is modest on the counts shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: p. 4
- **Would settle it:** the number of configurations per orientation and the likelihood of the observed shift (about 200 µV) under each orientation
- **Summary:** The direction holds, but on the counts in Fig. 4 detectability differs by a ratio of about 1.3 to 1.4, not "much".

### D-04: Applicability across positions, moments and orientations

**Claim (verbatim).** "We further demonstrate the applicability of this approach across a range of fluctuator positions, electric dipole moments, and orientations," (Conclusion)

**Internal evidence.** Five synthetic fluctuators (Fig. 3a, Fig. 7) covering three axes, dipoles of 2 to 9 eÅ and various depths. For the three horizontal ones the allowed volumes are large (Appendix D: "all electric dipole moments tested are represented in the shortlisted TLF configurations for all horizontally oriented fluctuators"; orientation of a few configurations is wrong). Only the vertical cases are narrowly localized. Applicability across the range is therefore shown in the weak sense that the procedure runs and its output is consistent with the truth in the cases displayed, and in the strong sense (usefully tight localization) only for vertical sources. The synthetic sources share the data simulator (D-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; paper: Appendix D
- **Would settle it:** a statement of the fraction of synthetic sources of each orientation whose true position lies inside a region smaller than a stated volume
- **Summary:** Narrow localization is shown only for vertical sources; horizontal cases give large volumes.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
