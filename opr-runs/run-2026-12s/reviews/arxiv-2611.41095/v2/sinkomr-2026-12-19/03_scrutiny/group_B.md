# Group B: Room-temperature photophysics

### B-01: ZPL position over "over 70 GQDs"

**Claim (verbatim).** "A statistical study on over 70 GQDs reveals a ZPL line centered at 666 ± 3.7 nm." (p. 3)

**Internal evidence.** No histogram, table or supplementary figure carries this statistic. The "±" is not defined (standard deviation or standard error; the value 3.7 nm is of the size of a standard deviation, ≈10 meV at 666 nm, by my conversion). "Over 70" differs from the 67 spots of Fig. S4 and the 18 lifetimes; the selection of emitters is not stated. The single example in Fig. 2a (663 nm) lies within one such spread of the mean.

**Literature.** None needed.

**Alternatives.** Not applicable; the claim is a number.

**Standard practice.** A reported distribution is shown, with n, the sample and what "±" is (P-3, P-9, P-19).

**Strongest reading.** One example emitter has its ZPL at 663 nm; the claimed distribution of 666 ± 3.7 nm is asserted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 (no figure for the statistic); Fig. 2a
- **Would settle it:** the histogram of ZPL wavelengths with n, the definition of ± and the sample of origin.
- **Summary:** the 666 ± 3.7 nm statistic has no data shown and an undefined ±.

### B-02: ZPL comparable to PS

**Claim (verbatim).** "The mean value of the ZPL wavelength is comparable to the one obtained in a polystyrene matrix (664 nm)." (p. 3)

**Internal evidence.** The NP value is B-01's, itself unsupported by data. The PS value (664 nm) has no data, no number of emitters, no spread and no citation at that sentence; the 12 K PS spectrum in Fig. S7 is a single normalized curve. Taking both numbers as given, the 2 nm difference is half the quoted ±3.7 nm.

**Literature.** [2]–[4] concern GQDs in PS, but no 664 nm value for C114tBu10 was found in the main text of [2] (C-002, opened), whose single-molecule data in PS are for C96-tBu8. [3] (C-003) was not opened; the abstract of [4] (C-004, read in Phase 7) gives no ZPL value.

**Alternatives.** Not applicable.

**Standard practice.** A comparison of two distributions gives both with n and spread (P-6, P-19).

**Strongest reading.** If both numbers are right, the NP mean ZPL is within 2 nm (≈5 meV) of the PS value, inside the quoted spread.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** B-01
- **Basis:** paper: p. 3; Fig. S7
- **Would settle it:** the PS ZPL distribution (n, spread, sample) measured on the same set-up.
- **Summary:** the two means are close if taken as stated, but the PS value is shown without data.

### B-03: The NP environment "barely modifies" the optical transitions

**Claim (verbatim).** "This indicates that the C78 nanoparticle environment barely modifies the GQD optical transitions." (p. 3)

**Internal evidence.** The inference is from the ZPL wavelength alone (B-02). The same paper then argues that the radiative lifetime in the NP is longer than in PS and in solution (C-06, p. 4) and that the intensities of the high-frequency vibronic replicas differ: in Fig. S7 top the 1260 and 1590 cm⁻¹ replicas are 2.5–3 times stronger relative to the ZPL in the NP spectrum than in PS (my reading, ±0.5×). A transition's energy is one property; its oscillator strength and vibronic coupling are others.

**Literature.** None needed.

**Alternatives.** A ZPL wavelength is a weak probe of a modified local dielectric environment: it depends on polarizability and the whole local cavity; no calibration of the ZPL's sensitivity to n is shown (the solution ZPL, at n = 1.404, is not given).

**Standard practice.** The statement should be limited to what was compared (P-7, P-13).

**Strongest reading.** The ZPL energy at room temperature is close to the PS value (B-02). It is not shown that other properties of the transition are unchanged, and the paper's own lifetime and S7 data suggest some are not.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** B-02
- **Basis:** paper: p. 3; p. 4 (lifetime); Fig. S7 top
- **Would settle it:** the solution ZPL position and the high-frequency replica intensities for several emitters in NP and PS.
- **Summary:** it holds for the ZPL energy only; lifetime and replica intensities differ.

### B-04: Photostability

**Check.** Fig. S5 counts: about 13 spots bleach before 300 s and 22 are in the ">300" bin, 22/35 = 63%, so "over 60%" holds. The quoted mean bleaching time (172.6 s) includes the censored bin, so it is a lower bound; the claim itself only needs the fraction above 300 s. The statement is for ambient conditions at 0.78 kW·cm⁻²; the 12 K experiments use 13 kW·cm⁻² and report no stability statistics. No PS comparison is given, so "can remain stable" is a statement about these NPs only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 22 of about 35 spots exceed 300 s, as stated.

### B-05: Lifetime statistics

**Claim (verbatim).** "Statistics for 18 single GQDs yield an average lifetime of 3.2 ns with a standard deviation of 0.6 ns (see Figure S4)." (p. 4)

**Internal evidence.** Fig. S4 right has 17 entries (1 + 6 + 8 + 1 + 1), not 18. From the bin centres I get a mean of 3.16 ns and a standard deviation of 0.59 ns, which agree with 3.2 and 0.6. Two of the 17 lie at 4.0–5.0 ns, well above the rest. The bins are 0.5 ns wide, so the median "3.16 ns" quoted on p. 5 cannot be read from this histogram; the median bin is 3.0–3.5 ns. The decay fits behind each number are not shown (B-06).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Counts should agree between text and figure, and per-emitter values with their fit uncertainties should be available (P-3, P-15, P-24).

**Strongest reading.** The room-temperature lifetimes of 17 or 18 emitters average 3.2 ns with a spread of 0.6 ns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. S4 right
- **Would settle it:** a table of per-emitter lifetimes with fit uncertainties.
- **Summary:** mean and spread reproduce, but the figure shows 17 emitters, the text 18.

### B-06: A typical decay of 3.1 ns

**Check.** I digitized the plotted fit curve in Fig. 2b (300 dpi crop; log axis calibrated on the 10 and 100 ticks). It is not a straight line on the log axis. It is reproduced to within 2×10⁻⁴ in ln-counts by A·exp(−t/τ) + C with τ = 3.08 ns and C ≈ 10 counts, which agrees with "τ ∼ 3.1 ns". A straight-line fit through the same plotted curve over 1.5–11.8 ns gives ≈3.8 ns, so the value depends on a constant background that neither the text nor the caption mentions. The fit starts at about 1.5 ns, and nothing is said of the instrument response. For Fig. 3b the same procedure gives τ = 2.79 ns with C ≈ 66 counts (printed 2.8 ns). The quoted values are consistent with the figures; the background treatment is undisclosed and moves the result by up to ≈25%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the plotted fit reproduces 3.1 ns when a constant offset of about 10 counts is included.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-05
- Registry changes made in this phase: none
