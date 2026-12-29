# Phase 3: Group B, Control and coherence

### B-01: coherent Rabi control

**Check.** Fringe spacing in Fig. 2C shrinks in inverse proportion to amplitude, within reading accuracy (about 9 MHz at 0.3 V, about 15 MHz at 0.5 V).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2C
- **Summary:** The fringes in Fig. 2C follow hyperbolae whose spacing scales as expected with amplitude.

### B-02: value of the Rabi frequency

**Claim (verbatim).** "we obtain the largest oscillation amplitude and the minimum Rabi frequency Ωrabi /2𝜋 = 1.46 MHz" (p. 8, Fig. 2B)

**Internal evidence.** Fig. 2B at 0.3 V shows nine maxima within 1 µs. I rendered the panel at 600 dpi, took rows at 2.001, 2.003 and 2.005 GHz, removed the slow background and Fourier transformed: 9.15–9.30 MHz (maxima spaced about 0.11 µs). The quoted 1.46 MHz would give one period per 0.68 µs. The ratio 9.2/1.46 = 6.3 equals 2π within reading accuracy. Fig. 2C agrees with about 9 MHz at 0.3 V.

**Literature.** None needed.

**Alternatives.** Plotting a signal magnitude instead of population could double an apparent frequency, not multiply it by six.

**Standard practice.** Quoted values should follow from the plotted data (P-8).

**Strongest reading.** Ωrabi/2π ≈ 9.2 MHz at Arabi = 0.3 V (π pulse about 54 ns).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2B
- **Would settle it:** The fitted Rabi frequency of the Fig. 2B resonance trace.
- **Summary:** Fig. 2B shows about 9.2 MHz at resonance, about 2π times the quoted value.

### B-03: representative T1

**Claim (verbatim).** "The representative relaxation time shows 𝑇1 = 78 ± 3 µs." (Conclusion; p. 8, Fig. 3A)

**Internal evidence.** The fit in Fig. 3A is consistent with the points. In Fig. 3D the mean is 55 µs and only 4 of 53 entries lie above about 73 µs; 78 µs is 1.4 standard deviations above the mean.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** The rule for choosing the trace shown should be stated, as it is for Fig. 3B and 3C, which are labelled as maxima (P-9).

**Strongest reading.** A single T1 measurement of 78 ± 3 µs, well above the typical value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3A, 3D
- **Would settle it:** Call it a best or upper-range trace, or show a median one.
- **Summary:** The 78 µs trace is a real measurement but lies in the top tenth of the distribution, so it is not representative.

### B-04: best Ramsey and echo traces

**Check.** The fit follows the data, the histogram's top bin contains it, and the caption states that it is the maximum (as for T2E = 28 ± 1 µs in Fig. 3C).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3B, 3E
- **Summary:** The value matches the plotted decay and is labelled in the caption as the maximum of the distribution.

### B-05: T1 statistics over 10 h

**Claim (verbatim).** "Across 50 consecutive measurements acquired over a 10-hour period, the distribution of fitted 𝑇1 values has an average of 𝑇1,avg = 55 µs" (p. 8, Fig. 3D)

**Internal evidence.** Bar heights read from Fig. 3D are 6, 4, 18, 12, 9, 2, 1, 1: 53 entries. The mean from bin centres is 55 µs.

**Literature.** None.

**Alternatives.** Some entries may be from extra runs.

**Standard practice.** Counts should match the text and any excluded or added fits be stated (P-7).

**Strongest reading.** T1 averaged about 55 µs (spread 16 µs) over that window.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3D
- **Would settle it:** The number of traces and any selection rule.
- **Summary:** The mean is as stated, but the histogram holds 53 entries, not 50.

### B-06: Ramsey and echo statistics

**Claim (verbatim).** "Interleaved Ramsey and Hahn-echo measurements across 50 repetitions over the same 10-hour period yield distributions of fitted coherence times with average values 𝑇2R,avg = 1.9 µs and 𝑇2E,avg = 21 µs" (p. 8, Fig. 3E–F)

**Internal evidence.** Bar heights: Fig. 3E 1, 8, 16, 8, 6, 6, 2, 2, 1 (50); Fig. 3F 2, 6, 7, 12, 10, 4, 3 (44). Means from bin centres are about 2.0 and 21.6 µs.

**Literature.** None.

**Alternatives.** Six echo fits may have failed or been excluded, or lie outside the axis; the caption gives 28 µs as the maximum, so they are not above it.

**Standard practice.** Exclusion rules should be stated (P-5).

**Strongest reading.** Averages of about 1.9 and 21 µs over the runs plotted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3E, 3F
- **Would settle it:** The exclusion rule for echo fits and the averages with all 50.
- **Summary:** The means agree with the histograms, but the echo histogram holds 44 entries, six short of 50.

### B-07: headline coherence averages

**Claim (verbatim).** "Temporal characterization using circuit quantum electrodynamics (cQED) techniques yields an average energy-relaxation time 𝑻1,avg = 55 µs, Hahn-echo coherence time 𝑻2E,avg = 21 µs, and Ramsey coherence time 𝑻2R,avg = 1.9 µs." (Abstract)

**Internal evidence.** The numbers match Fig. 3D–F. Fig. 3G shows five cooldowns: (T1, T2R, T2E) in µs ≈ (52, 1.0, 35), (37, 0.17, 1.2), (10, 1.2, 2.5), (31, 1.7, 13), (52, 1.9, 21). The quoted set matches the fifth cooldown (exactly for T2R and T2E; its T1 point reads 52 ± 12 µs against 55 ± 16 µs). Neither the abstract nor the text says which cooldown the histograms come from. Fig. 3G is described as fluctuation between cooldowns, but the abstract and conclusion give the one set without that condition.

**Literature.** Cooldown-to-cooldown and time-dependent fluctuation is established [C-010, C-014], which is why the range belongs with the average.

**Alternatives.** The low values could come from a different setup, warm-up history or degradation; the paper does not say what differed.

**Standard practice.** Report all cooldowns, or name the one quoted and give the range (P-10).

**Strongest reading.** In the best or near-best cooldown the device averaged T1 55 µs, T2E 21 µs, T2R 1.9 µs; across cooldowns T1 ran from about 10 to 52 µs and T2E from about 1 to 35 µs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3G
- **Would settle it:** A table of all five cooldowns with trace counts and any change of setup.
- **Summary:** These are averages of one 10-hour window; other cooldowns of the same device gave T1 down to 10 µs and T2E down to 1.2 µs.

### B-08: pure dephasing times

**Check.** 1/Tφ = 1/T2 − 1/(2T1) gives 1.93 and 26.0 µs; first-order propagation of the standard deviations gives 0.72 and 4.9 µs. The text notes the relation is not strictly valid for 1/f noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 8; reviewer recomputation
- **Summary:** The values and spreads follow from the averages.

### B-09: longest T1 in fifth cooldown

**Claim (verbatim).** "with the longest 𝑇1 observed in the fifth cooldown" (p. 10, Fig. 3G)

**Internal evidence.** On an enlargement of the panel the two markers are at the same pixel row; the first cooldown has the larger error bar.

**Literature.** None.

**Alternatives.** The underlying means may differ by less than the plot resolves.

**Standard practice.** State the numbers.

**Strongest reading.** The fifth cooldown T1 is equal to the first within what the plot shows.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3G
- **Would settle it:** The tabulated means.
- **Summary:** The first and fifth cooldown T1 points sit at the same height, about 52 µs.

### B-10: cooldown variability as in conventional qubits

**Claim (verbatim).** "The relaxation and dephasing times fluctuate from cooldown to cooldown, as is also observed with conventionally fabricated superconducting qubits" (p. 10)

**Internal evidence.** Fig. 3G spans about 5× in T1, 11× in T2R and 30× in T2E.

**Literature.** Burnett et al. compare T1 fluctuations across cooldowns [C-010]; Schlör et al. show two cooldowns with drastically different pure dephasing times [C-014]. I did not find a change as large as 30-fold in the passages read, but the sentence does not claim equal size.

**Alternatives.** TLS reconfiguration accounts for T1 changes [C-013]; it does not by itself explain the echo-time swing.

**Standard practice.** The causes of the low cooldowns would be worth stating (P-10).

**Strongest reading.** Coherence varies between cooldowns here as it does in other qubits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-010; C-014; paper: Fig. 3G
- **Summary:** Fig. 3G shows the variation and cited work reports cooldown-dependent coherence in Al qubits; the size here is large, which B-07 takes up.

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05, B-06, B-07
- Registry changes made in this phase: none
