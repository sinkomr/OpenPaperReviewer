# Group B: Long-lived TLS detection and statistics

### B-01: Long-lived TLSs exposed

**Check.** Figs. 3b–e show narrow frequency features in ΔP1, after subtracting a no-pump reference, that rise and decay; Fig. 4 shows recovery of excitation after delays far beyond the qubit T1 (≈100 µs). A long-lived resonant system is the natural reading; two-level character is not separately tested (see methods).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Long-lived narrow resonances are shown directly.

### B-02: Lifetime range

**Check.** Fig. 4e gives about 1–52 ms⁻¹, i.e. about 20 µs to 1 ms; the lowest point is near 0.95 ms⁻¹ with a large error bar.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Range matches the fitted rates.

### B-03: Rise is back-flow

**Check.** Fig. 3d rises from near zero to a maximum near 6 µs and decays, and the no-pump reference is subtracted; this is the exchange dynamics of Eqs. S6–S9.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Expected back-flow from the pumped resonance.

### B-04: Uniform in frequency

**Check.** Bin counts 14, 16, 12, 10, 13, 13 over 3–4.5 GHz (read from Fig. 3f) have mean 13 and are flat within Poisson scatter (χ² ≈ 1.5 for 5 degrees of freedom).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Counts are consistent with uniform.

### B-05: High-frequency deficit

**Claim (verbatim).** "We interpret this reduction as a consequence of increased qubit decay rate in that spectral region." (p. 4)

**Internal evidence.** Counts fall from about 13 per bin to 8, 7, 3 above 4.75 GHz. The qubit baseline rate in Fig. 4e rises only from about 8–10 to 11–15 ms⁻¹ there.

**Literature.** No outside source.

**Alternatives.** Readout or π-pulse quality, a different coupling g(f), drive noise (which rises above 4.6 GHz, Fig. S3a) or incomplete coverage of the last bin would each lower counts.

**Standard practice.** Simulate detection efficiency at the measured T1,q(f). In my re-run of the Fig. S5 protocol, lowering T1,q from 100 to 67 µs lowers P1,max by about 5–30 % for rates of 1–30 ms⁻¹, which seems too little to lower counts fourfold.

**Strongest reading.** The deficit is observed; its cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, Fig. 4e, Fig. S5
- **Would settle it:** Detection efficiency against frequency from simulation or injected test cases.
- **Summary:** The proposed cause is too weak on the paper's own numbers and is not tested.

### B-06: Density 44/GHz

**Claim (verbatim).** "The measured density of the long-lived TLSs is 44 counts/GHz." (p. 4)

**Internal evidence.** Bin heights read from Fig. 3f sum to 109 over 2.5 GHz, 43.6 per GHz, which reproduces 44. The count rests on a threshold of mean + 1σ (Fig. 3e); no variation of the threshold, false-positive rate or uncertainty is given.

**Literature.** No outside source.

**Alternatives.** Noise excursions, two peaks from one defect, or drift during the scan change the count.

**Standard practice.** Count against threshold and a count on the no-pump reference (P-5, P-7).

**Strongest reading.** About 109 resonances pass this threshold in 2.5 GHz, a detection-dependent density.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e,f
- **Would settle it:** Run the same peak finder on reference data and at 2σ and 3σ.
- **Summary:** Arithmetic is right; threshold dependence and uncertainty are missing.

### B-07: Surface density

**Claim (verbatim).** "a surface density of 0.2 GHz−1µm−2, in line with the previous report on fluxonium qubits [22]." (p. 4)

**Internal evidence.** The stated dielectric has area 2000 µm × 50 nm = 100 µm². 44 GHz⁻¹ over it is 0.44 GHz⁻¹µm⁻². The quoted 0.2 equals D0·h·2 nm (1.5×10⁴⁴ × 6.63×10⁻²⁵ J/GHz × 2×10⁻⁹ m = 0.20 µm⁻²GHz⁻¹), a density per unit Δ and λ, not a count of TLSs. The step from 44 counts to D0 (the T1 range of integration) is not given.

**Literature.** Ref. [22], read as its preprint, reports 0.4 GHz⁻¹µm⁻² as an area density of TLSs in a fluxonium junction chain [C-005].

**Alternatives.** Not applicable.

**Standard practice.** State the formula linking counts to D0 (P-8).

**Strongest reading.** The count density, 0.44 GHz⁻¹µm⁻², agrees with the fluxonium value; the 0.2 figure is a different quantity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-005
- **Would settle it:** Give the integration limits and compare like quantities.
- **Summary:** 0.2 is half the count density and half the cited value; the conversion is missing.

### B-08: Distribution and density match STM

**Claim (verbatim).** "Their frequency distribution and density are consistent with the standard tunneling model (STM)." (p. 1)

**Internal evidence.** Flatness holds from 3 to about 4.75 GHz (Fig. 3f) and fails above it, where the paper's explanation is not supported (B-05). The STM leaves D0 free, and D0 is obtained here from the counts; the "expected counts" line at 11 per 250 MHz is the measured average, so that line is no test. The outside comparison is with Ref. [22]: the count density, 0.44 GHz⁻¹µm⁻², agrees with its 0.4, although the paper quotes 0.2 (B-07). The integration leading to D0 is not given.

**Literature.** The STM leaves D0 as a material constant [C-010]. The paper compares it with [22] (B-07).

**Alternatives.** Any set of defects spread evenly in frequency would look the same.

**Standard practice.** Compare the T1 histogram with 1/T1 weighted by detection efficiency (P-13).

**Strongest reading.** The counts are roughly uniform from 3 to 4.75 GHz, as the STM expects, and the count density is comparable to one other report.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, p. 4
- **Would settle it:** A forward model with a stated D0 integration and coupling distribution, compared with the frequency histogram over the whole band.
- **Summary:** Uniform only up to about 4.75 GHz; the density agrees with one report, not with an independent STM prediction.

### B-09: 9 % of band

**Claim (verbatim).** "On average, each long-lived TLS occupies a bandwidth of ∼2 MHz. As a result, about 9% of the qubit-frequency band is affected by these defects." (p. 4)

**Internal evidence.** 44 GHz⁻¹ × 2 MHz = 8.8 %. The count is threshold dependent (B-06) and the 2 MHz width is illustrated by three peaks only (Fig. 3e). No effect on a gate is measured, so "affected" means detectable by this pump–probe.

**Literature.** No outside source.

**Alternatives.** Threshold and power broadening change the figure.

**Standard practice.** Width histogram and threshold test (P-5).

**Strongest reading.** Of order 10 % of the band shows detectable long-lived resonances at this threshold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f
- **Would settle it:** Width distribution of all counted peaks and threshold variation.
- **Summary:** Arithmetic holds; inputs are threshold dependent.

### B-10: Linewidth

**Claim (verbatim).** "Fig. 3(e) shows that each long-lived TLS has a linewidth of more than 1 MHz." (p. 4)

**Internal evidence.** Three peaks in one 45 MHz window are shown, each two or three 1 MHz points above threshold. "Each" is not shown for the other peaks.

**Literature.** No outside source.

**Alternatives.** Width includes the qubit's own linewidth and drift.

**Standard practice.** A width distribution.

**Strongest reading.** The displayed examples are about 1–2 MHz wide.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Would settle it:** Histogram of fitted widths.
- **Summary:** Shown for three examples only.

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-04, B-06
- Registry changes made in this phase: none
