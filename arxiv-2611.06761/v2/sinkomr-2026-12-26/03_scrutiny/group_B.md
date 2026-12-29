# Group B: Gain, pump and compression

### B-01: Operating band and gain in the abstract

**Claim (verbatim).** "We present a kinetic inductance traveling-wave parametric amplifier (KI-TWPA) operating over 300-700 MHz, with gain exceeding 30 dB" (Abstract)

**Internal evidence.** Fig. 1. Composite read from the vector figure (1 MHz bins): median 22 dB at 280–300 MHz, 23–24 dB at 300–340, 27–28 dB at 340–380. It is at or above 30 dB continuously over about 385–468 MHz and 629–733 MHz and intermittently between and just outside these. So gain does not exceed 30 dB over the lower part of the stated 300–700 MHz band. The paper's own conclusion words it as "peak gain in excess of 30 dB above 380 MHz".

**Literature.** The predecessor on the same wafer reached about 20–22 dB [C-001], so the peak gain reported here is a clear advance.

**Alternatives.** The sentence may mean peak gain somewhere in the band; read that way it holds. A ±1 dB gain uncertainty (B-13) does not move 22 dB to 30 dB.

**Standard practice.** P-10, P-12, P-14: the abstract should carry the same scope as the conclusion.

**Strongest reading.** The device gives gain above 20 dB over roughly 280–800 MHz by retuning the pump, with peak gain above 30 dB for pumps whose peaks lie between about 420 and 690 MHz.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1; Sec. VI
- **Would settle it:** State "peak gain above 30 dB above 380 MHz" in the abstract, or show gain ≥ 30 dB at 300–380 MHz.
- **Summary:** Gain above 30 dB holds above about 380 MHz, not across 300–700 MHz; it is about 22–28 dB at 300–380 MHz.

### B-02: Gain above 30 dB at all frequencies above 380 MHz

**Claim (verbatim).** "The device shows appreciable gain over the 200–800 MHz band, with gain exceeding 30 dB at frequencies above 380 MHz." (Sec. III B, p. 3)

**Internal evidence.** Fig. 1 composite: 69 % of points in 380–800 MHz exceed 30 dB; dips to 27–29 dB occur between 470 and 610 MHz; the median is 24.8 dB at 780–800 MHz and the gain falls to a few dB above 870 MHz.

**Literature.** No external source bears on this.

**Alternatives.** None needed; the figure decides it.

**Standard practice.** P-14.

**Strongest reading.** Gain is above about 27 dB from 380 to 760 MHz and typically above 30 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Would settle it:** Give the frequency interval and the minimum gain in it.
- **Summary:** Holds roughly over 380–760 MHz with dips below 30 dB, not at all frequencies above 380 MHz.

### B-03: Pump power of 300–500 nW

**Check.** Stated in text and Fig. 1 caption; 300 and 500 nW are −35.2 and −33.0 dBm. The predecessor independently reports about 0.3 µW for this design [C-001]. How the power at the device was calibrated is not stated, so treat it as good to perhaps a few dB; the "few hundred nanowatts" statement does not depend on that precision.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the predecessor.

### B-04: Pump heating of the mixing chamber

**Check.** An instrument reading stated without data; 0.5 µW is small against the cooling power of the mixing chamber.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plausible routine observation, not shown.

### B-05: 3 dB bandwidth above 10 %

**Check.** From the Fig. 1 curves smoothed over 5 MHz: fractional 3 dB widths of 9.6–31 % across pumps; two pumps (1.275, 1.4 GHz) give 9.6–9.9 %, within the choice of smoothing.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds to within the reading method.

### B-06: Ripple spacing and phase velocity

**Check.** v/(2L) = 0.006 × 3.00×10⁸ m/s / (2 × 0.45 m) = 2.0 MHz, as stated; the predecessor gives v ≈ 0.0064c [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent.

### B-07: Composite ripple of ±1.5 dB

**Check.** Deviation of the plotted composite from a 4 MHz running mean near the peaks has a median of 0.5 dB and a 95th percentile of 2.2 dB; 1 MHz binning damps a 2 MHz ripple, and raw single-pump traces show 95th percentiles of 2–3 dB (about 5 dB at 1.35 and 1.4 GHz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** "Largely within ±1.5 dB" holds for the binned composite.

### B-08: Comparison with prior TWPAs through Table V of Howe et al.

**Claim (verbatim).** "For prior TWPAs, operating at several GHz, the gain is lower and the ripple higher; see Table V of [18] for a summary." (Sec. III B, p. 4)

**Internal evidence.** No comparison is shown in the paper.

**Literature.** The arXiv version of Howe et al. [C-003] has Tables I–IV and no Table V. The publisher record shows the article was corrected on 2026-06-01; neither the published article nor the correction could be opened.

**Alternatives.** Table V may have been added in the published version.

**Standard practice.** P-13 does not apply.

**Strongest reading.** Gain above 30 dB is high compared with the KI-TWPA sources read here (about 20 dB in [C-001]).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003
- **Would settle it:** Check Table V in Phys. Rev. Applied 25, 044027 and its correction.
- **Summary:** The cited Table V is not in the accessible preprint.

### B-09: Compression point

**Claim (verbatim).** "The compression point was between −56 dBm and −49 dBm, comparable to that reported in Faramarzi et al. [41]." (Sec. III B, p. 4)

**Internal evidence.** Text only: a range of output P1dB "over a variety of pump conditions", with no curve and no gain or frequency attached to the values. At 30 dB gain the range corresponds to roughly −85 to −78 dBm at the input.

**Literature.** Faramarzi et al. [C-001] report input P1dB = −71.1 dBm at about 21.5 dB, which is about −51 dBm at the output, inside the stated range.

**Alternatives.** Pump depletion sets the value; no alternative changes it materially.

**Standard practice.** P-3, P-9: a compression curve with gain and frequency would normally be shown; optional for the conclusions drawn.

**Strongest reading.** Output P1dB of order −50 dBm, consistent with the predecessor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agrees with the predecessor, though no data are shown.

### B-10: Short-term gain drift

**Check.** Stated for hourly repeats over at least four hours at several pumps; no traces shown and the number of conditions is not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A routine stability figure, asserted.

### B-11: Larger shifts between cooldowns

**Check.** Text gives 0.13 and 0.15 dB within a cooldown and 0.6 and 0.8 dB between two cooldowns three months apart.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Internally consistent.

### B-12: Gain reproducible across cryogenic systems

**Claim (verbatim).** "The gain is reproducible across cryogenic systems." (Sec. III C, p. 5)

**Internal evidence.** One test, on a different device from the same wafer, in a dilution refrigerator and a sorption refrigerator at 270 mK: gain above 30 dB in both, band-averaged difference 2 dB or lower. No data shown. The sentence that precedes it (0.3 dB up to 300 mK) is a temperature test, not a change of system.

**Literature.** None.

**Alternatives.** Matching "comparable peak gain" by adjusting the pump removes part of any difference between systems; a 2 dB difference is larger than the within-system drifts.

**Standard practice.** P-9, P-15: one device pair, one comparison.

**Strongest reading.** A second device reached above 30 dB in two cryostats with band-averaged gain within 2 dB after matching peak gain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III C
- **Would settle it:** Show the two traces for the device of this paper at identical generator settings in both cryostats.
- **Summary:** One unshown comparison on another device, agreeing to 2 dB after matching peak gain.

### B-13: 1 dB uncertainty on true gain

**Claim (verbatim).** "We thus assign an uncertainty of 1 dB to our measurements of true gain." (Sec. V A, p. 10)

**Internal evidence.** The estimate is the pumped-gain shift between cooldowns (0.6 and 0.8 dB, band-averaged), rounded up. True gain also depends on the through-line reference from a separate cooldown with a barrel in place of the packaged device.

**Literature.** Howe et al. [C-003] use the same kind of through reference; it was not checked how they assign its uncertainty.

**Alternatives.** The pumped-gain shift mixes pump-power drift with transmission drift; the through-line difference (connectors, mismatch ripple) is not sampled by it.

**Standard practice.** P-3, P-20: a repeated through-line measurement or a switched reference would test it. Band means also understate pointwise deviations where ripple is ±2 dB.

**Strongest reading.** About 1 dB is a reasonable band-average estimate; pointwise it can be larger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Secs. III B, III C, V A
- **Would settle it:** Repeat the through-line measurement across cooldowns, or use a cold switch.
- **Summary:** Estimate samples cooldown drift of pumped gain only, not the through-line substitution or pointwise ripple.

## Group B summary

- Verdicts: 8 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-10, B-11
- Registry changes made in this phase: none
