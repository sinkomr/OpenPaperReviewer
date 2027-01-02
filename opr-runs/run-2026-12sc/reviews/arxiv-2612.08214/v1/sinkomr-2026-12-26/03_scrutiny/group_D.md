### D-01: Pulse decay time of 1.78 ns

**Claim (verbatim).** "Its 1/e decay time, the reset time, is τ = 1.78 ns with a statistical error of 0.005 ns."

**Internal evidence.** Fig. 3 shows the mean of 999 pulses and the fit. The paper gives a window-dependent range of 1.74–1.90 ns and states the definition (1/e decay of the fitted exponential). The mean pulse has bumps near 2.6, 4.4 and 7 ns and drops abruptly near 4.7 ns, consistent with reflections in the readout; these sit inside the fit window.

**Literature.** The same definition is used for waveguide detectors [C-004].

**Alternatives.** Readout response and reflections shape the pulse; the window test bounds part of this. The quoted 0.005 ns is statistical only, and the paper says so.

**Standard practice.** Window test done (P-6); a combined value such as 1.78 (+0.12/−0.04) ns would be better than three figures (P-2).

**Strongest reading.** The amplified pulse decays with a time constant of about 1.8 ns (1.74–1.90 ns).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: p. 4; C-004
- **Summary:** Fit shown with its window dependence.

### D-02: Reset time as recovery of the detector

**Claim (verbatim).** "Because the nanowire is short, its kinetic inductance is low, and the device resets in 1.78 ns"

**Internal evidence.** Only the pulse decay is measured; no inter-arrival or two-pulse measurement of efficiency recovery is shown.

**Literature.** Kerman et al. measured recovery directly and found it takes longer than one time constant: 8.5 ns to 90% of the initial efficiency for one device [C-006].

**Alternatives.** Derivation, assuming I(t) = Ib(1 − e^(−t/τ)) and τ = 1.78 ns: at t = τ the current is 0.63 Ib. From Ib = 11.0 µA it returns to the plateau onset (9.31 µA) after τ ln[11.0/(11.0 − 9.31)] = 3.3 ns, and more slowly at lower bias.

**Standard practice.** Measure recovery of detection efficiency (P-14).

**Strongest reading.** The 1/e decay is 1.78 ns. Full efficiency is expected back only after roughly 3 ns or more.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; C-006
- **Would settle it:** An inter-arrival-time histogram or two-pulse measurement at 11.0 µA.
- **Summary:** 1/e decay is not the time in which the detector recovers.

### D-03: Pulse-to-pulse spread and selection bias

**Check.** The synthetic-pulse test is described with numbers (0.14 ns spread reproduced; selection shifts τ by under 0.01 ns) and is a sound design; the distributions are in Fig. S7, not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Summary:** The described test addresses noise and selection.

### D-04: Decay time against bias

**Check.** The data are in supplementary Fig. S6(c), not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Supplementary Fig. S6(c).
- **Summary:** Only in the missing supplement.

### D-05: Total series inductance

**Check.** Derivation: L = τR_L = 1.78×10⁻⁹ s × 50 Ω = 89 nH (87–95 nH over the window range). The paper states it conditionally on an inductance-limited reset, the standard relation [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4; C-006
- **Summary:** Arithmetic and conditional relation are correct.

### D-06: Estimated kinetic inductance

**Check.** Recomputed: Δ = 1.76 k_B × 8.8 K = 2.14×10⁻²² J; ħ × 3.63×10⁵ Ω / (πΔ) = 57 nH. The formula is the low-temperature Mattis–Bardeen result [C-007]; the finite-temperature factor tanh(Δ/2k_BT) ≈ 0.97 changes it by 3%. It is the inductance of all film that contributes to Rn, not necessarily the 20 µm wire (see D-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-007
- **Summary:** Recomputed; valid as an estimate for the whole resistive path.

### D-07: Bias independence supports kinetic-inductance limit

**Claim (verbatim).** "The bias independence of τ supports a reset limited by kinetic inductance."

**Internal evidence.** The bias scan is in Fig. S6(c), not supplied; the text reports 1.77–1.80 ns.

**Literature.** Inductance-limited recovery is established for NbN nanowires [C-006].

**Alternatives.** A decay set partly by the amplifier chain or reflections would also be independent of bias, so this observation does not separate the two.

**Standard practice.** A length series or a second readout (P-5, P-7).

**Strongest reading.** Bias independence is consistent with an L/R-limited decay and argues against a bias-dependent (thermal) cause; it does not exclude a readout contribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Decay time against nanowire length, or with a different amplifier chain.
- **Summary:** Consistent with, but does not discriminate, the stated limit.

### D-08: Sheet resistance of 1.8 kΩ per square

**Claim (verbatim).** "Its inductance per square is nonetheless high for NbTiN, as expected from its sheet resistance of about 1.8 kΩ per square (Rn/200)."

**Internal evidence.** The value is Rn/200, assigning the whole two-terminal normal resistance to the 20 µm wire. Fig. 1a shows leads that are much wider than the wire near it, so in the imaged region they add few squares. The whole current path is not shown, and no film or lead measurement is given. Any series resistance outside the wire lowers the true value, so Rn/200 is an upper value for a 100 nm wide, 200-square wire.

**Literature.** A sputtered 8 nm NbTiN film on SiN from the cited platform paper measured 231 Ω per square [C-008], about 260 Ω when scaled to 7 nm. Films differ widely: thick disordered NbTiN reaches about 570–920 µΩ·cm (the source's table and text differ) [C-014], and a 20 µm NbTiN wire on Ta2O5 with a 0.87 ns decay implies up to about 43 nH, or 0.2 nH per square [C-003]. The 1.3×10³ µΩ·cm implied here is high but not excluded.

**Alternatives.** Leads of the same film in series, or a wire narrower than stated, would change the value. A 260 Ω film would need more than a thousand further squares in series to give 363 kΩ, which the imaged leads do not suggest.

**Standard practice.** A four-probe measurement on a test structure, or the number of squares in the full current path (P-15).

**Strongest reading.** The sheet resistance is at most about 1.8 kΩ per square, and close to that if the leads add little resistance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; paper: Fig. 1a; C-008; C-003
- **Would settle it:** Layout with lead squares, or a film sheet-resistance measurement.
- **Summary:** Rn/200 is an upper value that assumes the leads add no resistance.

### D-09: Short nanowire gives the 1.78 ns reset

**Claim (verbatim).** "The low inductance of the short nanowire gives a reset time of 1.78 ns"

**Internal evidence.** L = 89 nH from τ, against at most 57 nH from Rn. So at least a third of the inductance is not accounted for even if all of Rn is the wire, and the split between wire, leads and readout is unmeasured. The paper says the remainder may come from leads and readout.

**Literature.** τ = L/R_L is established [C-006]; inductance scales with length [C-007].

**Alternatives.** Leads of the same film, a series inductance in the readout, or the readout response could set much of τ. A film like that of [C-008] would leave the wire only about 8 nH, but Fig. 1a and the 0.87 ns of a 20 µm NbTiN wire elsewhere [C-003] make so low a value unlikely (D-08); the wire may well be the largest term, which is not the same as the only one.

**Standard practice.** Length series on the same film, or a measured inductance (P-7, P-15).

**Strongest reading.** The device has a short active wire and a pulse decay of 1.78 ns, consistent with a total series inductance of about 89 nH. How much of that the wire length determines is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-006; C-008; C-003
- **Would settle it:** Decay time for two or more wire lengths with identical leads and readout.
- **Summary:** The inductance budget does not tie τ to the short wire.

### D-10: One-fifth of the Ref. 7 decay time

**Check.** The abstract of Ref. 7 reports 9.8 ns decay times for a waveguide device working from 532 to 1640 nm [C-001]; 1.78/9.8 = 0.18. The 150 µm length, the 1550 nm test wavelength and the content of the Publisher's Note [C-002] could not be checked. Devices, films and readouts differ, so this compares values and isolates no cause.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 4
- **Summary:** Ratio of the two quoted values is correct.

### D-11: Comparison with a 45 µm detector

**Check.** The preprint of the cited work reports 1.7 ns for 45 µm NbTiN waveguide detectors at 1550 nm, defined as the exponential decay constant of the averaged pulse [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** Value, length and definition match.

### D-12: Comparison with the Ta2O5 device

**Check.** The full text of Ref. 32 reports an 869 ± 11 ps decay time for a detector of length 10 µm, whose U-shaped NbTiN nanowire is about twice that long, 90 nm wide, on a Ta2O5 waveguide, at 1550 nm [C-003]. The paper's 0.87 ns and 20 µm are correct. The lower sheet resistance is offered only as a possibility ("may reflect"), and no sheet resistance for that film was found in the passages read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4; C-003
- **Summary:** Value and wire length match Ref. 32; the explanation is hedged.

### D-13: Why the decay time is one-fifth for a wire 15 times shorter

**Claim (verbatim).** "Two contributions explain why our reset time is only about one-fifth of that of Ref. 7, although its nanowire, also 100 nm wide, is about 15 times longer"

**Internal evidence.** Neither the series inductance of leads and readout nor the inductance per square of either film is measured.

**Literature.** The abstract of Ref. 7 that was read [C-001] gives its 9.8 ns decay time but not its length or film.

**Alternatives.** Different readout bandwidth, amplifier input, lead design or decay-time definition could also account for the difference.

**Standard practice.** Inductance of both films and layouts (P-15).

**Strongest reading.** A 15-fold shorter wire with a 5.5-fold shorter decay shows that wire length is not the only term; which other terms matter is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** Measured inductance per square and lead inductance.
- **Summary:** Both contributions are plausible but stated as the explanation without measurement.

## Group D summary

- Verdicts: 7 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-05, D-06, D-08
- Registry changes made in this phase: none
