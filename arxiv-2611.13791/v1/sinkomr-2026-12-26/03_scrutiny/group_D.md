# Group D: NV magnetometry

### D-01: Hyperfine splitting in ODMR

**Check.** Fig. 4b shows three lines about 2.1 MHz apart, as expected for ¹⁴N.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Three resolved lines with the expected spacing.

### D-02: Contrast proportional to field amplitude

**Claim (verbatim).** See registry.

**Internal evidence.** Fig. 4c (600 ns, one hyperfine line at B ≠ 0, input site) rises roughly linearly to √P ≈ 0.3 and then flattens. Maps d and e were taken with 800 and 400 ns on the overlapped populations at B = 0; the τ for map f is not given. No calibration is shown for those settings. The paper itself calls contrast a "monotonic but nonlinear proxy" in general.

**Alternatives.** Compression at strong sites; a detection threshold at weak sites; site-to-site changes of diamond height.

**Standard practice.** A Rabi frequency measured at each site is self-calibrating [C-009] (P-17); a single-duration contrast is a reasonable faster proxy.

**Strongest reading.** Contrast is a monotonic, roughly linear measure of relative amplitude below the input-site level for the calibrated setting.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d,e; C-009
- **Would settle it:** Contrast against √P at each τ and field setting used.
- **Summary:** Linearity was calibrated for one setting and applied to others.

### D-03: NV maps the local field amplitude

**Claim (verbatim).** See registry.

**Internal evidence.** Correlation of digitized measured and simulated maps: 0.85 (d), 0.66 (e), 0.92 (f); pairs across different drive conditions give −0.09 to 0.30.

**Literature.** NV ensemble imaging of microwave fields is established [C-009].

**Alternatives.** A laser-induced or position artefact would not change with drive condition; the cross-correlations exclude it.

**Standard practice.** On/off-resonance subtraction is a built-in null (P-4). Values are relative; no error bars. Sec. IV writes ΩR = gµB B⊥/ħ; for a linearly polarized drive on one spin-1 transition the rotating-wave value is gµB B⊥/(√2 ħ). This does not affect normalized maps.

**Strongest reading.** Relative maps of the transverse near-field amplitude under the stated drives.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d-i; C-009
- **Summary:** Maps follow the simulated pattern for each drive condition; values are relative.

### D-04: Bulk-mode maps reproduce simulation

**Check.** Correlations 0.85 and 0.66, far above the crossed pairs (0.30, −0.02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d,e,g,h
- **Summary:** Matching pairs correlate much better than crossed pairs.

### D-05: Edge-mode sublattice polarization 0.75

**Claim (verbatim).** See registry.

**Internal evidence.** Digitized Fig. 4f with squared values gives 0.73; Fig. 4i gives 0.73 against the quoted 0.77 (dark colours saturate the scale, so reading uncertainty is a few 0.01). The paper says the value is uncorrected for contrast nonlinearity and distance, with opposite biases, neither sized. It does not say that |ψ| is squared before Eq. 7.

**Alternatives.** A contrast floor, suppressed by squaring; diamond-height variation across the edge.

**Standard practice.** No uncertainty or repeat (P-2).

**Strongest reading.** The driven state is strongly edge-sublattice polarized, near the model value.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f,i
- **Summary:** Reproduced from the plotted map within reading uncertainty.

### D-06: Deviation due to 11 MHz detuning

**Check.** Neither the on-resonance simulation giving ≈0.9 nor the determination of the 11 MHz detuning is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** Simulated polarization against drive frequency.
- **Summary:** The supporting simulation is not shown.

### D-07: 2.5% diamond-induced gradient

**Check.** The height range (250 nm to 1 µm) and interferometry are stated but not shown, nor is the step from height to a linear 2.5% gradient or whether it was fitted. With the gradient, simulated and measured LSM maps correlate at 0.87, 0.67 and 0.71 (Fig. 7), which shows a useful model but does not fix 2.5%. The size matters: 2.5% of 2.77 GHz is 69 MHz, comparable to the coupling.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; paper: App. H, Fig. 7
- **Would settle it:** The interferometry map and the height-to-frequency model or fit.
- **Summary:** Origin of the gradient value is not shown.

### D-08: Edge mode seen by NV but not LSM

**Check.** Fig. 7g places the simulated mode on the right side, away from the left port; Fig. 4f, driven from the right, shows it. That LSM could not see it rests on Fig. 7d, which shows a different, left-weighted pattern.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4f, 7d, 7g
- **Summary:** NV shows the right-localized state that transmission LSM misses.

### D-09: 20 ms dead time allows recovery

**Check.** In Fig. 9 the resonance recovers over about 10 ms after a pulse of about four times the energy used for imaging; the 8 and 16 ms traces still differ by about 1 MHz against a 10 MHz linewidth, and the drive comes at 19.9 ms.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Summary:** Recovery is essentially complete before the drive.

### D-10: Unperturbed measurement

**Check.** The optical perturbation has decayed during the drive, but the diamond itself moves f0 from 3.405 to 2.77 GHz and adds a gradient comparable to J. App. H says so; Sec. V's "unperturbed" should carry that qualification.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V; paper: App. H
- **Would settle it:** Wording: unperturbed by the laser, in the diamond-loaded device.
- **Summary:** Free of optical perturbation, not of the diamond's.

### D-11: T1 consistent with earlier work

**Check.** The fit rests on six points with no quoted uncertainty. The cited work finds low-temperature T1 from milliseconds to minutes, strongly dependent on sample and field, for samples with other NV densities [C-005], so it allows 183 ms but does not test it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 10; C-005
- **Would settle it:** A comparison with a 2–3 ppm, ¹²C-enriched sample at similar field.
- **Summary:** The source spans too wide a range to count as agreement.

### D-12: Quasiparticle recombination within 100 ns

**Check.** The cited work describes NbN and Nb quasiparticle lifetimes as nanosecond-scale, with its own time resolution set by a 70 ns pulse edge [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** The source supports a sub-100 ns lifetime for related films.

## Group D summary

- Verdicts: 7 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
