# Group A: Samples, zero-field spectra and the well-dot system

### A-01: Dot areal density

**Check.** Sections I (p. 1) and II.A give 2.6×10^7 cm^-2, as does Ref. [1] [C-008]. The p. 2 value is 14 orders of magnitude smaller. It is a misprint.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. I, p. 1; paper: Sec. II.A, p. 2; C-008
- **Would settle it:** A corrected exponent.
- **Summary:** The paper's own methods give 2.6×10^7 cm^-2; the exponent sign and value are misprinted.

### A-02: QW emission maxima

**Check.** Positions taken from the plotted coordinates of Fig. 1a are 929.8, 945.1 and 934.0 meV (±0.3). The ordering and the argument about composition and thickness are unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Would settle it:** A check of the Sample C peak position.
- **Summary:** A and B agree with Fig. 1a; Sample C plots at 934.0 meV, not 936 meV.

### A-03: QD bands and intensity ratio

**Check.** Read from the log-scale spectra of Fig. 1a, the ratios are about 90 (A), 40 (B) and 37 (C).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Summary:** Fig. 1a gives ratios of about 90, 40 and 37.

### A-04: QW linewidths

**Check.** Full widths at half maximum from the plotted points are 8.4, 8.5 and 8.5 meV. Sample C differs by 0.3 meV, within what a different width definition could give.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1a
- **Summary:** The plotted data give 8.4, 8.5 and 8.5 meV; the small difference for C affects nothing.

### A-05: Literature linewidth in GaSb wells

**Check.** The abstract of Ref. [22] [C-005] describes reflectance, photoreflectance and photoluminescence of 40-117 Å Al0.4Ga0.6Sb/GaSb wells but states no linewidth. No open copy was found.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005
- **Would settle it:** The full text of Ref. [22].
- **Summary:** Only the abstract of the cited work was readable; it does not give the linewidth.

### A-06: GaAs well linewidth benchmark

**Check.** Ref. [43] is titled 'Spectroscopy of high-energy excitonic states in ultra-thick GaAs quantum wells with a perfect crystal structure' [C-009]. The title suggests it may not concern 12 nm wells. Authors should confirm the reference.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** The full text of Ref. [43], or a different source for 12 nm wells.
- **Summary:** The cited title concerns ultra-thick wells; the source could not be read, so the 12 nm figure needs checking.

### A-07: Delayed QD response

**Check.** In Fig. 1b the QW traces peak near 4.1 ns and the QD traces near 4.7 ns. The excitation time is taken from the QW rise, which is instrument limited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Fig. 1b shows the QD peak about 0.6 ns after the QW peak, in all three samples.

### A-08: Slow-transfer regime

**Claim (verbatim).** "places them in the slow-transfer regime recently distinguished from structures exhibiting ultrafast QW-QD coupling [15]" (Sec. III.A)

**Internal evidence.** Fig. 1b shows a QD rise slower than the QW decay. No QD rise time or transfer time is fitted.

**Literature.** Ref. [2] fits a QW-to-QD time of 4.35 ns in one dot [C-001]. Ref. [15] reports about 90 ps for shallow nanoholes and says earlier work saw transfer much slower than radiative recombination [C-002]; it does not define a regime by that name.

**Alternatives.** A delayed QD peak can also come from the dot's own radiative lifetime combined with feeding from states other than the sampled QW.

**Standard practice.** A rise-and-decay fit with the instrument response (P-10).

**Strongest reading.** The QD response is delayed, qualitatively like the slower-capture dots of earlier work.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Extraction of a QW-to-QD transfer time for these samples.
- **Summary:** The cited work contrasts slow and ultrafast (about 90 ps) capture, but this paper determines no transfer time to place its samples.

### A-09: Transfer time of about 400 ps

**Claim (verbatim).** "carriers undergo substantial hopping through the non-equilibrium landscape of disorder-localized energy states before being transferred to the QDs in around 400 ps" (Sec. III.A, p. 4)

**Internal evidence.** No analysis isolates transfer to the dots. The only nearby number is τloss = 0.39 ± 0.01 ns (Table II). The model defines γloss as all removal, "radiative recombination and QW-QD transfer" (p. 5), and p. 2 says transfer competes with other loss channels at this low dot density. A total loss time of 0.39 ns bounds the transfer time from below (1/τ_transfer ≤ 1/0.39 ns); it does not give it.

**Literature.** Published values for this dot family differ widely: 4.35 ns (Ref. [2], one dot) [C-001] and about 90 ps (Ref. [15], shallow holes) [C-002].

**Alternatives.** The 0.39 ns can be mostly QW radiative and non-radiative loss; QW emission exceeds QD emission 35-90 times (Fig. 1a), though that ratio alone does not fix the branching.

**Standard practice.** A null or comparison that separates capture by dots from other loss (P-3): a reference well without nanoholes, or a rate fit to the QD rise.

**Strongest reading.** QW excitons are removed from the modelled states in about 0.4 ns, by all channels together.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. III.C, p. 5; paper: Table II; paper: Sec. I, p. 2; C-001; C-002
- **Would settle it:** A QD rise-time fit, or QW decay compared between areas with and without dots.
- **Summary:** The 400 ps equals the total QW loss time, which the paper defines to include radiative and non-radiative loss; no QD transfer time is measured.

### A-10: Comparison with the QD lifetime

**Claim (verbatim).** "This time is smaller but comparable to the measured QD radiative lifetime" (Sec. III.A, p. 4)

**Internal evidence.** The sentence goes on to give the lifetime as about 1 ns (the symbol before the 1 is lost in the PDF). The introduction gives "radiative lifetimes of 431 ± 10 ps [2]". The sentence that follows cites Ref. [15].

**Literature.** Ref. [2] reports T1 = 431 ± 10 ps for one dot, and 930 ps from a plain exponential fit [C-001]. Ref. [15], cited in the same passage, reports a bright-exciton decay rate of 1.04 ns^-1 (about 0.96 ns) with a 98 % radiative share for its dot [C-002]. So "about 1 ns" has a published basis, and 0.4 ns is comparable to either value.

**Alternatives.** The lifetime meant may be that of Ref. [15] or of Ref. [2].

**Standard practice.** Name the source of a quoted lifetime (P-6).

**Strongest reading.** 0.39 ns is shorter than, and of the order of, published dot lifetimes. As a statement about the transfer time it needs the 400 ps to be one (A-09).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-09
- **Basis:** paper: Table II; C-001; C-002
- **Would settle it:** A measured transfer time, and the source of the lifetime.
- **Summary:** The lifetime has a published basis, but "this time is smaller" compares a transfer time that has not been measured (A-09).

### A-11: Secondary capture and multiphoton emission

**Claim (verbatim).** "leads to secondary carrier capture and multiphoton emission when exciting non-resonantly the QDs" (Sec. III.A, p. 4)

**Internal evidence.** No photon-correlation data here.

**Literature.** Ref. [15] attributes a weak bunching feature under above-band excitation to carrier capture from the barrier layer, with g(2)(0) = 0.18 against 0.029 quasi-resonantly [C-002].

**Alternatives.** Capture from the barrier or from traps, independent of the QW kinetics studied here.

**Strongest reading.** Non-resonant excitation of such dots can produce multiphoton events through later capture.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** A g(2) measurement on these samples, or wording limited to what Ref. [15] shows.
- **Summary:** Ref. [15] shows multiphoton emission from non-resonant capture, but from the barrier and on other dots, not tied to a 400 ps QW time.

### A-12: 96 % direct relaxation

**Claim (verbatim).** "direct relaxation paths through this level structure hierachy accounts for 96% of the observed QW+QD luminescence at low temperatures" (Sec. III.A, p. 4)

**Internal evidence.** No derivation is given. Using Table II, γdir/(γdir + γind) = (1/0.22)/(1/0.22 + 1/5.5) = 4.545/4.727 = 0.962. This matches 96 %, which suggests (an inference) that the number is the share of barrier-reservoir carriers that enter the modelled QW directly. That ratio contains no QD emission.

**Literature.** None cited.

**Alternatives.** A time-integrated spectral share of the prompt component could give a different number.

**Standard practice.** State the integral and its uncertainty (P-2).

**Strongest reading.** In the QW model, about 96 % of the feeding goes through the direct channel rather than the delayed one.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II; paper: Sec. III.C
- **Would settle it:** A stated calculation of the fraction, including QD emission.
- **Summary:** No analysis of QW+QD luminescence is given; 96 % equals the model's QW feeding ratio γdir/(γdir+γind).

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-07
- Registry changes made in this phase: none
