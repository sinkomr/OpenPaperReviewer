# Group C: Photoluminescence

### C-01: Linear red-shift at −63 meV/GPa

**Claim (verbatim).** See registry entry C-01.

**Internal evidence.** FE wavelengths digitized from Fig. 2b (18 points, ±2 nm), converted to energy. A straight line gives −62 meV/GPa, but its residuals are systematic: +14 to +22 meV below 0.2 GPa, −32 meV at 3.55 GPa, +29 meV at 6.45 GPa. Slopes of line fits: −93 meV/GPa (0–1.3 GPa), −47 (2–6.5), −39 (4–6.5). A quadratic, E ≈ 2.355 − 0.092 P + 0.0050 P² eV, lowers the rms residual from 19 to 8 meV (P-23). The plotted error bars, whose meaning is not stated, are larger than these residuals; the point-to-point scatter is much smaller.

**Literature.** Liu et al. report a faster shift at low pressure [C-001], as these points do.

**Alternatives.** A two-Gaussian fit bias at high pressure, where the bands overlap above about 6 GPa, cannot produce the curvature already present below 4 GPa.

**Standard practice.** A linearity claim would show the line with residuals. Fig. 2b shows no fit.

**Strongest reading.** The FE red-shifts monotonically by about 0.39 eV from 0 to 6.5 GPa, fast at first and about half as fast above 3.5 GPa; −62 meV/GPa is only the average.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** The tabulated peak energies with fit uncertainties.
- **Summary:** The plotted points are clearly curved; −63 meV/GPa is an average, not a linear coefficient.

### C-02: STE nearly pressure-independent

**Check.** Fig. 2b: STE centres lie between about 610 and 675 nm (1.84–2.03 eV) with no trend, while the FE moves 0.39 eV. The axis is compressed and the bars are large (±50 to ±180 nm), so shifts of order 0.1 eV are not excluded; the paper notes the large width. Above 6 GPa the two bands overlap.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No trend is resolved in the fitted STE centres, within a coarse bound of order 0.1 eV.

### C-03: Two emission bands

**Check.** Fig. 3 shows a narrow band near 526 nm (2.36 eV) and a broad one near 665 nm (1.86 eV) at ambient pressure.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both bands are plainly visible in Fig. 3.

### C-04: No abrupt drop in intensity

**Claim (verbatim).** See registry entry C-04.

**Internal evidence.** The sentence concerns the point where the peaks disappear, above about 8 GPa. No plot or table of PL intensity against pressure exists. The paper says it did not put the decrease on a quantitative scale because of collection efficiency after manual repositioning. The colour scale of Fig. 2a has no numbers or stated normalization; the FE ridge keeps a similar colour to about 6.8 GPa and is visibly weaker above, which looks more like a step than a continuous decline.

**Literature.** Liu et al. quantified a drop beginning at 3.5–4 GPa with power-dependent measurements [C-001].

**Alternatives.** Alignment changes between pressure points could create or hide a step.

**Standard practice.** Integrated intensity at fixed power and alignment, or lifetime (P-27).

**Strongest reading.** The emission becomes too weak to fit above about 8 GPa.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, Fig. 2a
- **Would settle it:** Integrated intensity normalized to the excitation line or power-dependent counts at each pressure.
- **Summary:** No intensity data show the absence of a step; the paper itself says the intensity was not quantified.

### C-05: Strong FE quenching between 6 and 7 GPa

**Claim (verbatim).** See registry entry C-05.

**Internal evidence.** The only support is the colour map of Fig. 2a (no scale). Sec. III.B says the total intensity decreases continuously, with no abrupt discontinuity, and was not quantified; Sec. IV says it already decreases below 6 GPa. So the paper has no measured quantity showing that quenching is specific to 6–7 GPa (P-27).

**Literature.** Liu et al. place the onset of quenching at 3.5 GPa and full quenching near 6.2 GPa [C-001].

**Alternatives.** Loss of collection after repositioning; rising non-radiative recombination that starts well below 6 GPa; reabsorption of the unfiltered excitation changes.

**Standard practice.** Intensity against pressure with stated collection conditions.

**Strongest reading.** In Fig. 2a the FE ridge fades sharply above about 6.8 GPa, and Sec. III.B reports very low intensity at 7.3 GPa. This is a visible weakening, but on an unnumbered colour scale with uncontrolled collection efficiency.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, Sec. IV, Fig. 2a
- **Would settle it:** Calibrated integrated intensity or PL lifetime against pressure.
- **Summary:** Fig. 2a shows the free-exciton ridge fading above 6.8 GPa, but no calibrated intensity establishes the size or location of the quenching.

### C-06: FE recovers after cycles to 6 GPa

**Check.** Fig. 3: the FE bands of all cycles to 6.0 GPa overlie the initial one. STE widths cannot be judged from the normalized plot; the FE statement holds. Each series used a fresh sample according to Sec. II, while Fig. 3 shows one initial trace for all and calls the cycles successive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** The FE peak position and width are recovered in Fig. 3.

### C-07: Irreversible change on decompression

**Claim (verbatim).** See registry entry C-07.

**Internal evidence.** One run, to 7.3 GPa. The text says the recovered spectrum was taken at a residual pressure of about 1 GPa; Fig. 3's legend calls it "0 GPa". Its FE peak is at about 558 nm against 526 nm initially, a shift of 135 meV. Fig. 2b puts the FE at about 546 nm (86 meV shift) at 1 GPa and reaches 558 nm near 1.4 GPa. So most, and within the accuracy of "∼1 GPa" possibly all, of the shift is what the remaining pressure predicts. Elastic recovery at 0 GPa was never observed (P-26). The STE weakening is treated in C-08.

**Literature.** Liu et al. reported irreversibility above 3.5 GPa [C-001].

**Alternatives.** Residual pressure held by the gasket; damage from non-hydrostatic stress (A-02); sample-to-sample or spot-to-spot variation; photo-exposure.

**Standard practice.** Open the cell and measure at true ambient pressure, or compare with a compression spectrum at the measured residual pressure; repeat the run (P-20, P-26).

**Strongest reading.** After one cycle to 7.3 GPa, the spectrum at about 1 GPa differs from the pristine ambient one in FE position, as expected at 1 GPa, and in a weaker STE band.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III.B, Fig. 3, Fig. 2b
- **Would settle it:** The same sample measured with the cell opened, after cycles to 6 and 7.3 GPa, repeated.
- **Summary:** The spectrum offered as irreversible was taken under about 1 GPa, which by itself shifts the peak by most or all of the amount seen.

### C-08: The STE is what fails to recover

**Claim (verbatim).** See registry entry C-08.

**Internal evidence.** Fig. 3, STE/FE peak height: initial 0.51; after cycles to 1.0–6.0 GPa, 0.13–0.31; after 7.3 GPa, about 0.08. Every cycle, including the 1.0 GPa one, fails to restore the initial STE ratio, and the post-7.3 GPa value, 0.08, is below the lowest of the others (0.13) but within reach of their spread. That the STE does not recover is what Fig. 3 shows; it does so after every cycle, so it does not mark a threshold between 6 and 7.3 GPa.

**Literature.** Liu et al. did not treat the STE [C-001].

**Alternatives.** Spot or sample dependence of defect emission, photo-exposure, alignment; at 1 GPa the ratio itself may differ.

**Standard practice.** Repeated ambient measurements without compression, to fix the scatter of the ratio (P-6).

**Strongest reading.** The STE channel is the one that fails to recover, but after every cycle from 1.0 GPa up, so it cannot separate the reversible from the irreversible range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** The scatter of STE/FE over several pristine spots and samples.
- **Summary:** The STE does fail to recover, but after every cycle, so it does not mark an onset between 6 and 7.3 GPa.

### C-09: Irreversibility threshold between 6 and 7.3 GPa

**Claim (verbatim).** See registry entry C-09.

**Internal evidence.** Rests on C-07 and C-08. The lower bound holds for the FE position; the upper bound is one run confounded by residual pressure.

**Literature.** Liu et al. give 3.5 GPa, judged on fluorescence colour and intensity [C-001].

**Alternatives.** As C-07. Intensity, which Liu et al. also used, was not quantified here (C-04).

**Standard practice.** Same-pressure comparison and replication.

**Strongest reading.** The FE energy and width recover after cycles up to 6 GPa.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: Fig. 3
- **Would settle it:** A decompressed spectrum at true ambient pressure after 7.3 GPa and above.
- **Summary:** Only the lower end of the bracket is established, and only for the FE position.

### C-10: Possible FE–STE crossing

**Check.** Fig. 2b: the centres approach within about 20 nm at 6.45 GPa. The paper states both the extrapolation and that it may be an artefact. The linear trend it extrapolates is not linear (C-01), which would move a crossing higher.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A stated, hedged possibility.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-05, C-07
- Registry changes made in this phase: none
