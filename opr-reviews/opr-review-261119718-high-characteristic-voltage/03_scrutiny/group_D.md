# Group D: Josephson tests: field modulation, excess current and microwave response

Re-read before this group: Sec. II-C, Sec. III-C and III-D (p. 5), Figs. 4b, 5 and 6 (200 dpi).

### D-01: R(T), IV, IC(B) and Shapiro steps show Josephson behaviour (headline)

**Check.** Four independent signatures are shown: zero resistance below ~52 K (Fig. 3b), zero-voltage state and switching (Fig. 4a), IC(B) with a central maximum and several side lobes for both polarities (Fig. 5), and the RF-induced suppression of IC with steps at multiples of hf/2e (Fig. 6). Modulation of IC with field by a factor of about eight from the central peak to the first minima is the standard dc test; Shapiro steps the ac test. Independent lines of evidence are present (P-11).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Excess current below 5 percent of the critical current (headline)

**Claim (verbatim).** "with an excess current below 5 percent of the critical current." (Abstract)

**Internal evidence.** Two estimates are given. (1) IV extrapolation: Iexc = 5 µA "at all temperatures" (C-02), so Iexc/IC = 0.027 at 1.6 K, but 5/135 = 0.037 at 20 K, 5/64 = 0.078 at 35 K and 5/17 ≈ 0.3 at 50 K, using Fig. 4(b). (2) Field modulation at 35 K: the floor at the minima is 10 µA; relative to the 90 µA critical current at the central maximum this bounds Iexc/IC ≤ 0.11; the paper reaches "about 5 percent" by dividing by the 180 µA peak-to-peak span of both polarities (D-06). The abstract does not say at which temperature the 5% applies (P-3).

**Literature.** Excess-current-free He-FIB junctions at Vc ≲ 1 mV are reported [C-002], so a small excess current is plausible; this does not set the value here.

**Alternatives.** The 10 µA floor may be measurement floor, as the paper says, or a non-modulating current; either way it bounds, not measures, Iexc.

**Standard practice.** Iexc from a fit with stated uncertainty and temperature dependence, normalized to IC at the same temperature (P-18, P-21).

**Strongest reading.** Excess current is below 5% of IC at low temperature (≈ 3% at 1.6 K, ≈ 4% at 20 K); at 35 K the paper's own numbers give about 8% (IV) and a bound of about 11% (Fig. 5), and the ratio grows towards the junction transition.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Fig. 5; Sec. III-C
- **Would settle it:** Iexc fitted at each temperature with uncertainties, reported as Iexc/IC(T).

### D-03: Offset attributed to background field, not junction asymmetry

**Check.** In Fig. 5 the positive- and negative-bias patterns are both centred at about −0.3 mT. A self-field or asymmetric-injection shift would move the two polarities in opposite directions, so the common shift points to a background field, as stated. The remanent field was not measured (P-34), and −0.3 mT is several times the Earth's field, so most of it would be the magnet's remanence; the attribution covers both.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: 90 µA in Fig. 5 vs 65 µA in Fig. 4(b)

**Check.** Fig. 5 peaks at about 88–90 µA (positive) and −85 µA (negative); Fig. 4(b) gives about 64 µA at 35 K. 90/64 ≈ 1.4, as stated. The paper states the two were measured in separate runs.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: ICR values in Fig. 4(c) are, if anything, conservative

**Claim (verbatim).** "The values of IC R in Fig. 4(c) are therefore, if anything, conservative." (Sec. III-C, p. 5)

**Internal evidence.** The argument is that the shielded IVs were taken in a residual field that puts them off the IC(B) maximum. From Fig. 5, IC falls from 90 to ~65 µA at about 0.15 mT from the centre; the residual field inside a mu-metal shield would have to be of that size, about three times the Earth's field, which is the field the shield exists to remove. The unshielded run itself needed −0.3 mT applied to reach the maximum. Fig. 6 gives a further check: at 20 K, unshielded, the zero-RF IV has IC ≈ 140 µA, against ≈ 135 µA shielded in Fig. 4(b), so at 20 K there is no 40% shielded deficit (whether a compensating field was applied in Fig. 6 is not stated; Q-8).

**Literature.** None cited.

**Alternatives.** Run-to-run change of the junction (thermal cycling, ageing between runs; P-33), different temperature calibration between runs, or flux trapped in the electrodes in one cooldown. None is excluded.

**Standard practice.** Measure IC(B) and IV in the same cooldown, or measure the residual field (P-34).

**Strongest reading.** IC at 35 K differed by about 40% between two runs; which run represents the junction is not established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III-C; Fig. 6; Fig. 4b; Fig. 5
- **Would settle it:** IC(B) through the maximum measured inside the shield in the same cooldown as the IVs of Fig. 4.

### D-06: Excess current no larger than about 5 percent of the 180 µA peak-to-peak

**Claim (verbatim).** "Compared with the full peak-to-peak modulation of 180 µA between the positive and negative bias maxima, the excess current is therefore no larger than about 5 percent." (Sec. III-C, p. 5)

**Internal evidence.** 10/180 = 5.6%, so the arithmetic as written is right. But the 180 µA span counts the critical current twice (once per polarity), while the 10 µA floor is a single-polarity quantity. The ratio that bounds Iexc/IC is 10/90 ≈ 11%. The sentence "This agrees with the extrapolation of the high-bias IV branch" holds only loosely: the IV estimate at 35 K is 5/64 ≈ 8% (D-02). The minima in Fig. 5 are 5–15 µA on the positive branch and 10–20 µA on the negative branch, so "10 µA" is a lower reading.

**Literature.** Planar He-FIB junctions need not have Fraunhofer minima reaching zero [C-002]; the paper does not fit the pattern, so attributing the floor to the measurement alone is not shown (P-41).

**Alternatives.** Non-uniform current distribution can leave residual current at the minima, which would make 10 µA an overestimate of Iexc; noise could make it an underestimate.

**Standard practice.** Normalize excess current to IC at the same temperature.

**Strongest reading.** The field-modulation data bound the excess current at 35 K to at most about 11% of IC.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5; Sec. III-C
- **Would settle it:** the bound stated as a fraction of IC at the same temperature.

### D-07: Shapiro steps at multiples of hf/2e = 42.4 µV

**Check.** h/2e = 2.0678 × 10^−15 V s; × 20.5 GHz = 42.39 µV, as stated. Fig. 6 shows the zero-voltage current removed and a staircase in the inset over ±0.2 mV, about ten steps, consistent with ~42 µV spacing.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-08: Integer steps only, consistent with a sinusoidal current–phase relation

**Check.** At the one power shown, no fractional steps are visible in the inset of Fig. 6; the claim only says "consistent with", which is what the evidence supports. The same laboratory reports integer-only steps over full power sweeps in similar junctions [C-003]. A power sweep here would be stronger (P-40, a note).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-09: Step widths oscillate with microwave amplitude

**Claim (verbatim).** "The step widths oscillate with microwave amplitude, and at the amplitude shown the zero voltage step is near a null." (Sec. III-D, p. 5)

**Internal evidence.** Only one amplitude (12 dBm) is shown (Fig. 6). The zero-voltage step is indeed absent at that amplitude. The oscillation with amplitude is asserted.

**Literature.** Bessel-like oscillations are standard and are shown for the same laboratory's junctions [C-003]; that does not show them for this device.

**Alternatives.** None needed; the observation is plausible but not shown.

**Standard practice.** Show step heights against microwave power (P-40).

**Strongest reading.** At 12 dBm the zero-voltage step is suppressed.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; Sec. III-D
- **Would settle it:** a map or plot of step heights versus microwave power.

### D-10: fc exceeds 100 GHz

**Check.** 2e/h = 483.6 GHz/mV. At 20 K, ICR ≈ 645 µV gives fc ≈ 312 GHz; "several hundred microvolts" (≥ 207 µV) gives > 100 GHz. f/fc ≈ 0.07 at 20 K, "much less than one" as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (headline)
- Registry changes made in this phase: none
