# Phase 3: Group C: Heralding experiment

### C-01: all-click mode

**Check.** Fig. 3b and released data: 80.8 kcps pass at 0 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Summary:** At 0 ps delay the full count rate passes; this serves as the control for heralding.

### C-02: multi-photon ratio

**Claim (verbatim).** "operating the circuit to selectively pass only single-photon events reduces the multi-photon to single-photon ratio by up to 34%" (Sec. III, Fig. 4b)

**Internal evidence.** Released rates [C-001], highest power: P(≥2)/P(1) = 0.451 with all clicks and 0.298 with the filter, a reduction of 34.0 %. The other powers give 31, 27, 25, 24 and 25 %, so "up to" is correct.

**Literature.** Consistent in kind with [C-003], [C-005].

**Alternatives.** Filtering could look beneficial if it merely lowered the source brightness; the unheralded mean photon number is matched between the two runs (0.432 and 0.432).

**Standard practice.** Uses raw two-detector outcomes, no POVM correction.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b; C-001
- **Summary:** 34.0 % is reproduced from the released distributions at the highest pump power.

### C-03: heralding probability unchanged

**Claim (verbatim).** "while having an almost identical single-photon heralding probability." (Sec. III, Fig. 4b)

**Internal evidence.** Fig. 4b: P(1) given a herald is 0.394 against 0.395. Released rates at the same power [C-001]: heralds fall from 204.1 to 149.2 kcps (−27 %), so heralds with one detected signal photon fall from 80.6 to 58.8 kcps. The gain in purity comes from moving weight from n ≥ 2 to n = 0: P(0) rises from 0.427 to 0.489 while P(1) does not rise. At lower powers the rate loss is smaller (20, 10, 4, 2, 2 %). The paper gives no herald rates. At equal g(2) (read between pump settings of the all-click runs), filtering gains only 3 % in herald rate at the highest power and 7 % at the next, rising to about 26 to 28 % at low power.

**Literature.** [C-005] reports g(2) improvements at fixed pump power and states the trade against heralding rate.

**Alternatives.** The sentence opens "For the heralded photon-number statistics" and points to Fig. 4b, so "single-photon heralding probability" is P(1 | herald). The probability per pulse of a herald falls, but the paper does not claim otherwise.

**Standard practice.** P-10.

**Strongest reading.** The claim as written: P(1 | herald) is unchanged. The lower herald rate is a missing caveat.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-001
- **Summary:** The single-photon probability per herald is unchanged as stated; the unreported 27 % fall in herald rate at this power is noted as a caveat.

### C-04: g(2) reduction

**Claim (verbatim).** "heralding on single photons reduces g (2) by a factor of (24 ± 5) % for the same optical power pumping the PDC process." (Sec. III, Fig. 4c)

**Internal evidence.** Recomputed with the released distributions and the released POVM code [C-001]: reduction = 12.6, 16.1, 20.2, 22.2, 22.3, 24.1 % from the highest to the lowest power (mean detected photon number 0.43 to 0.012). The quoted 24 % is the last value; Fig. 4b shows the first setting. The ± 4.9 % is reproduced by the released error function, which keeps only the n = 4 term (`hold2=hold**2` overwrites instead of adding) and takes 1/sqrt(rate + 1), with rates in counts per second, as the relative error. Poisson resampling, with integration times of about 300 s read from the granularity of the released rates (about 100 s for one run; not stated), gives about ± 1.1 % at the lowest power and less elsewhere.

**Literature.** Simulation with an ideal two-photon-resolving herald gives 22 % at the lowest power.

**Alternatives.** Accidentals or dark counts at low power could alter the value; the gate removes most dark counts.

**Standard practice.** P-2, P-10.

**Strongest reading.** g(2) falls by 13 to 24 % depending on pump power, largest at the lowest. The authors could answer that "Likewise" carries over the "up to" of the previous sentence and that Fig. 4c shows every power; but the 34 % is at the highest power and the 24 % at the lowest, and no text says so.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c; C-001
- **Would settle it:** Quote the reduction against mean photon number with errors propagated from raw counts over all terms.
- **Summary:** 24 % holds only at the lowest pump power; it is 12.6 % at the highest, and the ± 5 comes from a faulty error propagation.

### C-05: loss limits improvement

**Claim (verbatim).** "The observed improvement is not primarily limited by the photon-number resolution of the detector but instead by the losses prior to detection of about 64%." (Sec. III)

**Internal evidence.** Released simulation [C-001] uses an ideal herald detector with idler efficiency 0.368 (63 % loss) and gives reductions of 22 % at the lowest and 12 % at the highest power, close to the measured 24 and 13 %.

**Literature.** [C-003] finds the improvement ratio set mainly by heralding efficiency.

**Alternatives.** Residual 1/2 confusion would reduce the gain; it is small (B-03).

**Standard practice.** Adequate.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. B; C-001
- **Summary:** A simulation with perfect one/two discrimination and the measured efficiency gives a similar reduction.

### C-06: literature comparison

**Claim (verbatim).** "Our improvement in g (2) is favorably comparable to that reported for other systems utilizing intrinsic photon-number resolution with postprocessing at (13.0 ± 0.4) % [34], 20 % [35] and the improvement shown with multi-pixel detectors at (26.9 ± 0.1) % [20]." (Sec. III)

**Internal evidence.** The values being compared are maxima: 24 % is this work at its lowest power; at the power of Fig. 4b it is 12.6 %.

**Literature.** [35] (preprint v1 and v2) reports g(2) from 0.430 ± 0.009 to 0.312 ± 0.008, (0.118/0.430) = 27 %, at μ = 0.327; no 20 % figure was found, and the published abstract gives the same 0.118 ± 0.012 [C-004]. The record carries a correction that was not read. [20] reports 26.9 ± 0.1 % [C-005]; [34] 13 ± 0.4 % at 29.6 % heralding efficiency [C-003]. [35] also does its number resolution in real time, not by postprocessing.

**Alternatives.** The 20 % could come from the published full text or the correction, which were not opened.

**Standard practice.** P-11: compare at stated μ and efficiency.

**Strongest reading.** The reduction is of the same order as other reports; it exceeds [34] and is below [20] and [35]. The paper's own numbers already put 26.9 % above 24 %, so "comparable" survives; "favorably" does not survive a 27 % for [35].

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-004; C-005; C-003
- **Would settle it:** The published text and correction of [35], and reductions compared at matched heralding efficiency and mean photon number.
- **Summary:** The source cited for 20 % reports 0.430 to 0.312, a 27 % reduction, so the present 24 % is below two of the three comparison values.

### C-07: state-of-the-art selection

**Claim (verbatim).** "This demonstrates the capability of the real-time readout system to achieve state-of-the-art photon-number selection" (Sec. III)

**Internal evidence.** g(2) reduction depends mainly on heralding loss and source brightness (C-05), not on the readout. The paper gives no confusion probabilities. Fig. 3c does show well separated one- and two-photon peaks (minimum about 1 %, C-08), which suggests good selection but is not compared with other readouts. Its own Fig. 3c shows broader two-photon peaks than the TDC reference (B-02).

**Literature.** [C-003] reports P(1|2) = 4.47 % and P(2|1) = 0.2 % for oscilloscope-based analysis, the kind of figure needed here.

**Alternatives.** Similar g(2) reductions can arise from different efficiencies.

**Standard practice.** P-8, P-11.

**Strongest reading.** The real-time circuit selects single photons well enough to give a g(2) reduction comparable to that of offline methods.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 3c; C-004; C-005
- **Would settle it:** Confusion probabilities P(1|2) and P(2|1) measured and compared with those of other readouts.
- **Summary:** The g(2) comparison does not measure selection fidelity across systems, and the values do not place this work at the top.

### C-08: ideal herald POVM

**Check.** Minimum between peaks about 1 % of peak height [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-001
- **Summary:** The measured overlap between the one- and two-photon peaks is about 1 %.

### C-09: POVM correction

**Claim (verbatim).** "we also correct the photon-number distribution P(n) by the POVM matrix of the detector." (Appendix B)

**Internal evidence.** The released code [C-001] builds a matrix from 20 photon numbers to 5 outcomes and applies its Moore-Penrose inverse, keeping the first five entries. At the highest power this turns P(4) = 0.0041 into 0.0129 and g(2) (all clicks) from 0.829 raw to 0.925; a non-negative maximum-likelihood unfolding truncated at 4 photons gives 0.917. The identity-herald simulation gives 0.883. The reduction there is 12.4 % raw, 12.6 % pseudo-inverse, 14.7 % maximum likelihood. At the three lowest powers the choice has no visible effect.

**Alternatives.** None needed.

**Standard practice.** P-4: describe the inversion.

**Strongest reading.** A correction is applied; absolute g(2) at high power depends on its form at the 5 to 10 % level.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. B; C-001
- **Would settle it:** A constrained maximum-likelihood unfolding with stated truncation, shown beside raw values.
- **Summary:** The correction is applied as a pseudo-inverse of a 5 × 20 matrix, which is not unique and shifts g(2) at high power.

### C-10: source model

**Check.** 1 + 1/K with K = 3 is 1.33. The unheralded distributions behind the observed 1.3 were not re-derived.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: App. B
- **Summary:** Three equal thermal modes give g(2) = 1 + 1/3 = 1.33.

### C-11: dark counts harmless

**Check.** Released scan: 95 cps at 1900 ps against tens of kcps in the window [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 6a; C-001
- **Summary:** Counts fall to about 0.1 to 0.3 kcps outside the signal window.

### C-12: caption mean photon number

**Claim (verbatim).** "The data shown here is for the highest pump power setting with a mean detected photon number of 0.45." (Fig. 4 caption)

**Internal evidence.** `mean_photon_numbers.npy` gives 0.4321 and 0.4316 for the two highest-power runs [C-001].

**Alternatives.** 0.45 may be a rounded or POVM-corrected value; the deposit holds no unheralded distribution from which to compute a corrected mean. The rightmost points of Fig. 4c sit near 0.43.

**Standard practice.** State the definition.

**Strongest reading.** About 0.43.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 4
- **Would settle it:** Correct the caption or state how 0.45 was obtained.
- **Summary:** The released mean for that setting is 0.432.

## Group C summary

- Verdicts: 7 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
