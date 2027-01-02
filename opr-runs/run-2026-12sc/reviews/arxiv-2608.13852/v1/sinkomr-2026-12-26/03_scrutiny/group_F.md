### F-01: Largest rise in the nearest channels

**Claim (verbatim).** "The largest increase occurs in the two nearest channels ... The increase tapers with distance." (Sec. 5.3, p.12; Fig. 9)

**Internal evidence.** Fig. 9 middle panel, Ch5 energized: the DC points at about 142 dB (the -74.2 dBc line) belong to Ch3 and Ch7, two bins away. Ch4 and Ch6, the nearest, are at about 128 dB, at or just below the 129 dB zero-tone reference. Ch1, 2, 8, 9 are near 134 dB, so the rise does not fall steadily either. Each value is one DC point, and the spectra were PCA-filtered, which can remove signal correlated across channels.

**Literature.** For equal offsets the FFT-bin response predicts the largest leakage at one bin, falling as 1/p (B-01) [C-004].

**Alternatives.** The legend order may not be the bin order, or the offsets differ from the description; the paper states neither.

**Standard practice.** P-7, P-11: state offsets, average many records, show unfiltered data.

**Effect on conclusions.** The -74.2 dBc value is the largest over all channels and Sec. 6 and the abstract state nothing about the spatial pattern, so the error needs correcting but no conclusion changes.

**Strongest reading.** Energizing Ch5 raises some other channels to at most about -74 dBc.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 9, middle panel
- **Would settle it:** A table of channel number, frequency, bin offset and DC power without PCA.
- **Summary:** The figure puts the maximum two channels away, with nearest channels at the reference.

### F-02: One grid step captures the reduction

**Claim (verbatim).** "a single grid step separation in bin-center frequency offsets between tones captures the available crosstalk reduction" (Sec. 5.3, p.12)

**Internal evidence.** Fig. 9c: the worst rise falls to 6.3 dB, with Ch4 about 12 dB below the reference and Ch2 about 6 dB above, a scatter as large as the effect. Data for 2, 3, 5 and 10 steps are not shown.

**Literature.** By Eq. 1 any non-zero whole number of steps gives an exact null, so identical results for 1 to 10 steps are expected from theory.

**Alternatives.** The remaining rise may be noise or analog leakage.

**Standard practice.** P-5, P-11.

**Strongest reading.** Offsetting by one step lowered the largest DC value in this test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9c, Eq. 1
- **Would settle it:** Averaged DC power against offset separation.
- **Summary:** Single-sample values with large scatter; other separations not shown.

### F-03: Identical offsets improbable

**Claim (verbatim).** "We expect the probability of detector resonances having identical bin-center offsets to be low but nonnegligible." (Sec. 5.3, p.12)

**Internal evidence.** Sec. 3.3 gives 1024 possible offsets. Derivation: with 1024 tones placed at random, the chance that a given tone shares its offset with another is 1 - (1023/1024)^1023 = 63 %; with 1060 tones about 64 %, and about 550 pairs are expected. Close pairs are rarer: with 1060 tones over 2048 bins, a partner within one bin for about 0.1 % of tones and within ten bins about 1 % (0.2 % and 2 % if every bin holds a tone). Per pair the probability is 1/1024.

**Literature.** None needed.

**Alternatives.** A schedule designed to avoid repeats would change this; none is described, and above 1024 tones it cannot.

**Standard practice.** P-11.

**Effect on conclusions.** Read per pair or per near neighbour, "low but nonnegligible" holds. Read for the array, it does not. Sec. 5.3 draws no conclusion from it ("without assessing whether it limits science performance").

**Strongest reading.** Identical offsets are rare for a given pair of neighbours; across the array they are certain to occur.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, Fig. 2
- **Would settle it:** Histogram of offsets and of predicted leakage for the Fig. 2 schedule.
- **Summary:** Low for a given close pair, but most tones share an offset with some other tone.

### F-04: Software fix by one-step separation

**Claim (verbatim).** "a low-cost, software-only mitigation is to enforce a minimum separation of one frequency grid step (488.28 Hz) between the tones’ frequency offsets" (Sec. 5.3, p.12)

**Internal evidence.** Only 1024 distinct offsets exist. Giving every tone its own is impossible for more than 1024 tones (pigeonhole), and the system is specified for 2048; the Fig. 2 schedule has 1060. At exactly 1024, filling every offset once can require moving tones by far more than one step.

**Literature.** None needed.

**Alternatives.** A weaker rule, distinct offsets only among near neighbours in bin number, is feasible and would remove the strongest leakage, though distant equal-offset partners remain (estimated -46 to -52 dBc summed, excluding 10 bins each side, offsets 0.5 and 0.25). Sec. 1 targets at most 1024 resonators per network, for which distinct offsets exist in number, at the price of moves larger than one step.

**Standard practice.** P-11.

**Effect on conclusions.** The remedy is conditional ("If it proves consequential") and is not carried into Sec. 6.

**Strongest reading.** For pairs or small groups of tones a one-step shift nulls their mutual leakage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, Sec. 5.3, Table 1
- **Would settle it:** An assignment algorithm restricted to near neighbours, with its residual leakage and tone displacements.
- **Summary:** Works for small groups; all offsets cannot be distinct above 1024 tones.

### F-05: Crosstalk level of -74.2 dBc

**Claim (verbatim).** "the power reaches −74.2 dBc, 13.3 dB above the zero power reference" (Sec. 5.3, p.12; Fig. 9)

**Internal evidence.** (216.5 - 142.3 = 74.2 dB and 142.3 - 129 = 13.3 dB recompute.) It is one DC point per channel, after PCA filtering, with offsets "identical" but their value unstated. The predicted digital leakage for equal offsets is |d/(p+d)| and vanishes at d = 0: one grid step (d = 1/1024) gives -60 dBc at one bin, d = 0.25 gives -9.5 dBc. The measured level therefore cannot be read as a bound.

The nearest channels sit at the zero-tone level (Fig. 9b), which under Sec. 3.3 requires zero offset there, where digital aliasing does not occur, or removal by PCA.

**Literature.** FFT-bin leakage follows a sinc response [C-004].

**Alternatives.** A small d would explain the low value (hypothesis); so could removal of correlated signal by PCA.

**Standard practice.** P-2, P-11: state d, measure at d near 0.5 and average.

**Strongest reading.** In the configuration measured, the largest DC value was 74 dB below the carrier.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3, Fig. 9
- **Would settle it:** Repeat with all nine tones at d = 0.25 and 0.5, without PCA.
- **Summary:** The figure holds for one unstated offset and is far from the predicted worst case.

## Group F summary

- Verdicts: 0 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
