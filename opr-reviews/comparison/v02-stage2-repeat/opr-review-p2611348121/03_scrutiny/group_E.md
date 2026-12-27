# Group E: Synthetic validation and orientation dependence

### E-01: Synthetic fluctuators show the method is robust

**Claim (verbatim).** "To assess the robustness of the localization methodology, we generated several synthetic fluctuators spanning different locations, orientations, and electric dipole moment magnitudes." (Results, p.4)

**Internal evidence.** Fig. 3(a) shows five synthetic fluctuators (two vertical, three horizontal); Fig. 3(b), (c) give one at two assumed error levels (50 µV and 1 µeV/mV; 20 µV and 0.1 µeV/mV) and Fig. 7 the other four at the tighter level. The synthetic observables come "from the simulated data", so the same model is on both sides and geometry, material, Teff and monopole errors are absent by construction. A yellow cross marks the true position in Fig. 7, where it lies inside or at the edge of the recovered set; the position of the Fig. 3 fluctuator is not given. The number of fluctuators tried in all, and any failures, are not reported. The assumed errors are not the experimental ones (real lever-arm half-widths of 0.05 to 0.7 µeV/mV lie between the two tested values; the real sensor tolerance is unstated).

**Literature.** [14] (C-004) validates a position estimate against independent data; [3] (C-003) says positions depend on modelling assumptions. Neither is matched here.

**Alternatives.** A procedure can recover synthetic truths under identical models and still be biased under model error; this test cannot tell.

**Standard practice.** A validation reports coverage over many realisations and includes a test with a mismatched model (P-6, P-19, P-23). Both are absent.

**Strongest reading.** In five same-model, random-error cases, the procedure returns a set that contains or abuts the true configuration; its size depends strongly on orientation and error level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 7, Appendix D; C-004
- **Would settle it:** many synthetic fluctuators, with experimental error levels and data generated from a perturbed model, reporting coverage and region size.
- **Summary:** Five same-model, random-error cases; no coverage, mismatched-model or experimental-error test.

### E-02: Large volume at the higher error level

**Check.** Fig. 3(b) shows the recovered set spanning the full vertical range of the search box and a large lateral region, and the text gives z = 5 to 79 nm, x = −179 to −65 nm, y = 178 to 265 nm, with dipoles 3 to 10 eÅ. The figure agrees. It also shows what the method yields at an error level of the order of the real lever-arm bounds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), p.4
- **Summary:** Fig. 3(b) and the text agree on a large recovered volume.

### E-03: Tight errors leave only vertical TLFs

**Check.** Fig. 3(c) shows a narrow vertical column coloured as the 6 eÅ (brown) fluctuator, consistent with the text (z = 16 to 38 nm; x = −160 to −158 nm; y = 195 to 200 nm, 5 eÅ for one configuration). The tighter bounds are 20 µV and 0.1 µeV/mV, stricter than most of the real bounds, as noted in E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), p.4
- **Summary:** Fig. 3(c) agrees with the text for the tight-error case.

### E-04: Vertical fluctuators are localized better

**Claim (verbatim).** "This method is generally more effective at more precisely localizing vertically oriented fluctuators."

**Internal evidence.** Of the five synthetic cases, the two vertical ones give compact sets (Fig. 3(c): 22 nm in z; Fig. 7(b): tens of nm) and the three horizontal ones give large volumes (Fig. 7(a), (c), (d), "all electric dipole moments tested are represented"). The mechanism offered, "larger gate-TLF detuning lever arms", is attributed to Fig. 6(b), which plots only one lever arm (P) versus depth for one unnamed dipole and orientation, and does not compare orientations; no table of lever arms for the synthetic fluctuators is given. Physically, gate screening makes a vertical dipole in the oxide couple more strongly to the gates, as [3] (C-003) also assumes.

**Literature.** [3] assumes a vertical dipole from gate screening, consistent with the direction of the claim.

**Alternatives.** The difference could come from the two vertical cases happening to be near strongly coupled gates.

**Standard practice.** A "generally" claim needs more than five cases or a systematic scan (P-19).

**Strongest reading.** In the five cases shown, vertical TLFs were localized to smaller sets than horizontal ones, with a plausible physical reason.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Fig. 7, Fig. 6(b), Appendix D; C-003
- **Would settle it:** a table of simulated lever arms and region sizes for synthetic fluctuators of each orientation over many positions.
- **Summary:** Holds for five cases with a plausible mechanism, with a mis-cited figure and no systematic scan.

### E-05: A vertical fluctuator is much more likely to be measured

**Claim (verbatim).** "This indicates that it is much more likely that a vertically oriented fluctuator is measured because they result in a stronger shift to the chemical potential of the sensing dot compared to horizontally oriented fluctuators of the same electric dipole moment."

**Internal evidence.** Fig. 4(d) counts configurations with a sensor shift under a 20 µV "noise threshold" (its source is not given): about 1.1, 4.7 and 5.7 × 10^6 for z, x, y (readings ±0.2 × 10^6). The grid holds about 191 × 141 × 69 × 10 ≈ 18.6 × 10^6 configurations per orientation, so about 94% of vertical configurations pass the threshold against about 75% and 69% for x and y: a detectability ratio near 1.3, not "much more likely". With equal prior weight on the three orientations a detected TLF would be vertical about 39% of the time against 33% a priori. The preceding sentence says "most" of the vertical configurations under the threshold have 1 eÅ; in Fig. 4(d) the 1 eÅ segment is about 40% of the z bar, a plurality. The mechanism (a larger shift per unit dipole for a vertical dipole between gate and sensor) is as expected.

**Literature.** None needed.

**Alternatives.** A different prior on orientation or position changes the ratio.

**Standard practice.** A detectability statement states its denominator (P-16, P-21).

**Strongest reading.** Vertical dipoles shift the sensor more than horizontal ones of the same size, so a smaller fraction of vertical configurations falls below a 20 µV threshold (about 6% against 25 to 31%).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p.4
- **Would settle it:** the detectable fraction for each orientation, with the source of the threshold.
- **Summary:** The direction is right, but "much more likely" overstates a detectability ratio near 1.3 on these counts.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (D-01)
- Registry changes made in this phase: none
