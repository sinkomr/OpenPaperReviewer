# Group A: Preparation, loading and lifetime

### A-01: Earlier lifetime

**Check.** The cited work (read as its arXiv version) says the two clusters can still be distinguished up to 2.0 ms of evolution [C-001], consistent with the lower end of the quoted range and with the intro's "2 ms".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The earlier paper distinguishes the two clusters up to 2.0 ms.

### A-02: Sample parameters

**Check.** Ordinary values for a 6Li2 mBEC. No uncertainty, fit or image is shown, so they are accepted as stated; 160 nK also depends on the TOF mapping discussed under A-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II
- **Summary:** Routine characterisation, quoted without uncertainties or fit.

### A-03: Transverse motion suppressed

**Check.** The clusters in Fig. 2 separate horizontally (the lattice axis) with no visible tilt, whereas the earlier geometry gave a bifurcation at about 30 degrees to the lattice [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-001
- **Summary:** Fig. 2 shows the split along the lattice axis only, unlike the tilted split reported earlier.

### A-04: Two-frequency loading of the minima

**Claim (verbatim).** "a multifrequency shaking sequence counterdiabatically loads the shaken molecules in the double-well minima, removing excess potential energy from the trap" (Sec. I, p. 3; Abstract)

**Internal evidence.** The sequence is two frequencies in turn (60 kHz for 0.2 ms, ramp to 54 kHz in 0.2 ms). Fig. 1 is a calculated schematic. The only momentum evidence is p0 in Fig. 6: 0.214±0.012 hbar kL at 203 Hz, which agrees with the 54 kHz minimum read from Fig. 1(c) (about 0.205; this review's Floquet calculation gives 0.20), but 0.336±0.022 at 102 Hz, far from it. The single-stage case (0.386±0.012) is at t_shk = 0.6 ms, not 5 ms, so it is not a like-for-like control. No trap-energy or oscillation data are shown.

**Literature.** Counterdiabatic driving in the usual sense adds auxiliary interaction terms so that the system follows the adiabatic path [C-006]. A frequency step timed to catch the clusters near a new minimum is a shortcut or catching protocol, not that.

**Alternatives.** The smaller final momentum at 203 Hz could come from longer evolution, collisional damping between the clusters (seen in the earlier work [C-001]) or trap damping, with or without the frequency step.

**Standard practice.** A single-stage and two-stage comparison at equal t_shk and trap (P-6).

**Strongest reading.** A two-frequency sequence is used; at 203 Hz the clusters end with a momentum consistent with the 54 kHz minima.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. II, Fig. 6(e),(f); C-006
- **Would settle it:** p(t) and in-situ cloud size for single-stage and two-stage sequences at identical t_shk and trap settings.
- **Summary:** A 60-to-54 kHz step is shown; arrival at the minimum fits only the 203 Hz data and no energy or control data are given.

### A-05: Oscillation and loss suppressed

**Claim (verbatim).** "The oscillation around the double-well minima is suppressed and this leads to less atoms loss." (Sec. II, p. 5)

**Internal evidence.** No figure shows p(t), atom number against time, or a comparison with and without the 54 kHz step.

**Literature.** The earlier work reports damped oscillation and loss after the clusters collide [C-001]; it does not test this sequence.

**Alternatives.** Lower loss could follow from the much lower density of the new trap (A-08).

**Standard practice.** Number and momentum against time, with and without the step. (Checklist P-6, P-16.)

**Strongest reading.** The design intent is clear and plausible from the calculated bands.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II; no oscillation or number data
- **Would settle it:** Molecule number and cluster momentum vs t_shk for both sequences in one trap.
- **Summary:** No oscillation trace or molecule-number comparison is shown.

### A-06: Survival to 12 ms

**Claim (verbatim).** "The bifurcated clusters therefore survive to tshk = 12 ms in a shaken optical lattice." (Sec. II, p. 5)

**Internal evidence.** The longest time in any figure is 10 ms.

**Literature.** Nothing outside bears on it.

**Alternatives.** Not applicable: no data.

**Standard practice.** Show the 12 ms image.

**Strongest reading.** Survival to 10 ms (A-07).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** The 12 ms image and profile.
- **Summary:** No data at 12 ms are shown.

### A-07: Split visible to 10 ms

**Claim (verbatim).** "we realize a soft landing of the bifurcated clusters, extending cluster lifetime to beyond 10 ms" (Sec. I, p. 2; Abstract; Conclusion)

**Internal evidence.** Fig. 2(b) at 10 ms and Fig. 7(b) 650 G at 10 ms show two resolved central clusters; this review's profiles give central-dip depths of 0.45 and 0.48 of the peak height. The 102 Hz images are much weaker at 10 ms. No lifetime is defined or fitted, and no time beyond 10 ms is shown (A-06).

**Literature.** The baseline of 2.0 ms matches the earlier paper [C-001].

**Alternatives.** A split that re-forms rather than survives would look the same in separate shots; the time series (1–10 ms) shows no disappearance in between.

**Standard practice.** A quantitative lifetime (contrast vs time) with repeats would be better; the qualitative gain is large enough to be seen without it. (Checklist P-15, P-16.)

**Strongest reading.** The split is visible up to 10 ms; "beyond 10 ms" rests on the 10 ms point itself.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Fig. 7(b) 650 G
- **Summary:** The central split is visible at 10 ms, about five times the earlier 2 ms.

### A-08: What made the lifetime possible

**Claim (verbatim).** "Two changes made this possible: a perpendicular trap that confines the dynamics to the lattice axis, and a two-stage shaking sequence" (Conclusion, p. 11; Abstract)

**Internal evidence.** No measurement removes one change at a time.

**Literature.** The earlier experiment used trap frequencies of 810 Hz in y and (210, 500) Hz in x–z, V_L = 2.8 ER and about 12000 molecules [C-001]. This paper uses (204, 47, 203) Hz and 1.9 ER with 22000 molecules.

**Alternatives.** From those numbers the geometric-mean trap frequency fell from about 439 Hz to 125 Hz. Lower density alone reduces collisional loss and heating, and a shallower lattice may also matter; nothing excludes either.

**Standard practice.** Ablation of the two named changes, or at least a statement of all changes. (Checklist P-6, P-8, P-9.)

**Strongest reading.** The new configuration as a whole keeps the split to 10 ms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II; C-001
- **Would settle it:** Lifetime with single-stage shaking in the new trap, and with two-stage shaking in a tight trap.
- **Summary:** Trap strength and lattice depth also changed from the earlier work, and neither named change was tested alone.

### A-09: Release into free space

**Claim (verbatim).** "the atoms are released into free space and projected to plane wave states, whose different momenta can be observed by TOF imaging" (Sec. II, p. 5)

**Internal evidence.** Free flight of a 6Li2 molecule gives hbar kL t/m = 31.2 um/ms × 7 ms = 218 um per hbar kL. The paper's bars give 172 um (ratio 0.79). Fig. 6 slopes at up to 3 ms agree with free flight to about 4%. Both fit a harmonic term of roughly 27 Hz along z during TOF (sin wt / wt = 0.79 at 7 ms, 0.96 at 3 ms). This is the reviewer's inference, not stated in the paper.

**Literature.** None needed.

**Alternatives.** A shorter actual flight time or a different magnification would also change the bar; either should be stated.

**Standard practice.** State the momentum calibration and any potential during flight (P-24).

**Strongest reading.** TOF position is a usable, linear momentum coordinate with an empirical scale.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Fig. 8 scale bars; Fig. 6
- **Would settle it:** State how 172 um per hbar kL was obtained.
- **Summary:** The 7 ms scale bars are 0.79 of free flight, which implies an unstated force during TOF.

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
