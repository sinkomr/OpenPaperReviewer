# Group D: Projections and significance

### D-01: 1064 nm projection

**Claim (verbatim).** "We project that the U-bench filter can reduce the black-body background down to 10−8 Hz" (Abstract; Sec. V)

**Internal evidence.** Eq. (1) with an ideal passband gives 1.1×10⁻⁸ Hz at 0.5 nm and 4.4×10⁻⁸ Hz at the installed filter's 2 nm, both in the 10⁻⁸ range. Sensitivity: OD6 leakage times the unfiltered rate adds 2×10⁻¹⁰ Hz for a 349 nm TES window but 8×10⁻⁸ Hz for the literal 822 nm window (assuming blocking of exactly 10⁻⁶ across it). No cold spectrum or TES count is measured (P-12, P-13).

**Literature.** Measured TES rates behind fiber without a filter are 10⁻⁴ to 10⁻³ counts/s [C-005], consistent with a large reduction being available.

**Alternatives.** Leakage, stray light into the cold fiber, passband drift.

**Standard practice.** A measured background with filter and TES in series would test it; the paper presents a projection and says integration is future work.

**Strongest reading.** The calculated in-band black-body component behind an ideal filter of the installed width is of order 10⁻⁸ Hz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (1), Fig. 1, Sec. V
- **Summary:** As a calculated projection of the in-band black-body component it holds.

### D-02: 1550 nm projection

**Claim (verbatim).** "and 10−3 Hz ranges for 1064 nm and 1550 nm wavelengths, respectively." (Abstract)

**Internal evidence.** The installed filter is centred at 1065 nm with OD6 blocking and FWHM < 2 nm, and the fiber is HI1060; the bench as built does not pass 1550 nm (P-2). Sec. II states the assumed linewidth, 0.5 nm, which gives 3.3×10⁻³ Hz. At 2 nm Eq. (1) gives 1.3×10⁻² Hz of incident photons, or about 5×10⁻³ Hz after a 38 % filter transmission.

**Literature.** [21] reached a system dark-count rate of 10⁻⁴ Hz at 1550 nm with a 100 GHz (≈0.8 nm) cold filter and a nanowire detector [C-001], so such rates are attainable with suitable filters.

**Alternatives.** Not applicable to a calculation.

**Standard practice.** A projection should name the hardware it assumes.

**Strongest reading.** A bench of this design refitted with a narrow (0.5 nm) 1550 nm filter, fiber and aligned optics would have a calculated in-band rate of a few 10⁻³ Hz. The lens working range (1050–1550 nm, Sec. III) allows for this, but the abstract speaks of "the U-bench filter".

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II, III, Fig. 1; C-001
- **Would settle it:** Specify, install and measure a 1550 nm filter at 40 K.
- **Summary:** The number holds for a narrow 1550 nm filter that the described bench does not contain.

### D-03: NEP projection

**Claim (verbatim).** "We project that the noise-equivalent power for 1550 nm wavelength could be reduced down to 10−20 W Hz−1/2 range if intrinsic background sources can be sufficiently mitigated." (Abstract; Sec. V)

**Internal evidence.** Eq. (2) recomputed at 1550 nm: with η = 0.38 and 3.3×10⁻³ Hz, NEP = 2.7×10⁻²⁰ W Hz^-1/2; with 1.3×10⁻² Hz (2 nm) 5.5×10⁻²⁰; 10⁻²⁰ exactly at 10⁻³ Hz needs η = 0.57, and Sec. II itself says η ≳ 50 % is needed. These values use the incident rate as the dark-count rate, as the paper does; all lie within the 10⁻²⁰ decade. They assume a 1550 nm filter as in D-02, 38 % measured at 1064 nm carrying over to 1550 nm, and unit detector efficiency (P-3, P-14).

**Literature.** Measured NEP values with cold filters in [22] are 2×10⁻¹⁹ [C-004].

**Alternatives.** Lower cold transmission at 1550 nm with a narrower filter; intrinsic counts (the claim states this condition).

**Standard practice.** State the assumed filter, η and rate together.

**Strongest reading.** For a bench refitted for 1550 nm, with unchanged transmission and intrinsic counts mitigated, a NEP of a few 10⁻²⁰ W Hz^-1/2 is calculated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Eq. (2), Fig. 2; C-004
- **Would settle it:** A measured transmission of a narrow 1550 nm filter at 40 K and an end-to-end dark-count rate.
- **Summary:** It rests on an untested 1550 nm configuration and on transferring the 1064 nm transmission.

### D-04: Intrinsic floor

**Claim (verbatim).** "At this level, intrinsic background sources start to limit the dark count rate corresponding to 1064 nm triggers to ∼ 10−6 Hz range [7]." (Sec. V, p.4)

**Internal evidence.** Cited number.

**Literature.** The arXiv version of [7] reports classifier background rates of about (2–7)×10⁻⁶ Hz with uncertainties near 100 %, and an upper limit of 8.5×10⁻⁶ Hz [C-007].

**Alternatives.** None.

**Standard practice.** Order-of-magnitude use of a cited rate is adequate here.

**Strongest reading.** Intrinsic rates of a few 10⁻⁶ Hz have been reported.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007
- **Summary:** The cited table gives rates of this order.

### D-05: Potential for rare-event searches

**Claim (verbatim).** "applying the U-bench filter in series with a transition edge sensor shows great potential in increasing the sensitivity of dedicated rare-event searches." (Abstract; Sec. V)

**Internal evidence.** No TES test is made. Estimate (calculation): in a background-limited search the figure of merit scales as η/√b; going from 1.6×10⁻⁴ Hz [C-005] to a floor of 10⁻⁶ Hz at 38 % transmission gives 0.38·√160 ≈ 5.

**Literature.** [10] shows that spectral fitting can reach 3×10⁻⁵ Hz sensitivity despite mHz backgrounds [C-006], so the gain depends on the analysis.

**Alternatives.** With energy-fit analyses or short exposures the lost signal could offset part of the gain.

**Standard practice.** A sensitivity calculation or measurement with and without the filter.

**Strongest reading.** A net gain of a few is plausible for background-limited counting.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II, V; C-005
- **Summary:** Hedged as potential, and a simple estimate bears it out.

### D-06: Improvement over earlier work

**Claim (verbatim).** "we consider the achieved 4.2 dB loss to be rather small for the 260 K change in temperature, particularly considering the improvement achieved compared with previous work (Fig. 2(a))." (Sec. IV, p.4)

**Internal evidence.** The comparison is made on Fig. 2, which plots whole-system efficiency of earlier detectors against dark-count rate, and nothing for this bench. This bench has 4.2 dB with a 2.65 dB or smaller cold penalty (P-11).

**Literature.** Filter loss at 3 K, including cryostat coupling, was 2.7 dB in [19] [C-002] and 3.9 dB for the 20 nm bulk-filter bench of [21] [C-001], both below 4.2 dB. With a 100 GHz filter added, that bench of [21] lost 4.5 dB, slightly more than here [C-001]. The on-chip filter of [22] kept 52–56 % system efficiency [C-004].

**Alternatives.** The authors could reply that this filter (< 2 nm) is far narrower than 20 nm, and that against the 100 GHz stack the loss is no worse. That supports comparability; 4.2 against 4.5 dB, with no uncertainty and at different wavelength and temperature, does not show a clear improvement.

**Standard practice.** Compare insertion loss warm and cold with the same reference (P-11).

**Strongest reading.** At 40 K this bench loses about as much as an earlier cold fiber bench of similar or narrower passband did at 3 K, and more than wider-band cold filters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-004; paper: Sec. IV, Fig. 2
- **Would settle it:** A table of insertion loss, width and wavelength for this and the earlier cold filters.
- **Summary:** Fig. 2 compares unlike quantities; on filter loss, earlier cold filters were both lower and slightly higher than 4.2 dB.

### D-07: High transmission

**Claim (verbatim).** "High-Transmission Cryogenic Fiber-Optic U-Bench Filter" (Title)

**Internal evidence.** The only support is the 38 % of B-07 and the comparison of D-06.

**Literature.** See D-06: 2.7 dB [C-002] and 3.9 dB [C-001] for wider earlier cold filters, 4.5 dB for a 100 GHz stack [C-001].

**Alternatives.** 'High' could mean relative to having no signal after a passive cooldown.

**Standard practice.** A relative adjective needs a like-for-like benchmark (P-11).

**Strongest reading.** Transmission of about 38 % through a < 2 nm filter at 40 K after realignment, comparable to earlier cold fiber benches.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Title, Sec. IV; C-001; C-002
- **Would settle it:** The same table as for D-06.
- **Summary:** The transmission is useful and comparable to earlier cold filter losses, not clearly high.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
