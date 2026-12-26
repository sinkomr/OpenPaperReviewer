# Scrutiny, group A: Framework and method

### A-01: Definition of γ and its approximation

**Claim (verbatim).** "well approximated by the ratio of the transmon frequency ωq and magnitude of anharmonicity α" (Sec. II, p. 2, Eq. 3)

**Internal evidence.** Diagonalizing Eq. 1 in the charge basis (EC = 1, ng = 0.25, 121 charge states) gives ωq/α = 9.2, 14.5, 23.6, 32.6, 95.7 for sqrt(8EJ/EC) = 13, 18, 27, 36, 99. The relative error is 29% at 13 (ng-dependent there: ωq/α runs from 8.5 to 10.2), 13% at 27 and 3% at 99. Sec. III gives the experimental γ from measured frequency and anharmonicity (Fig. 1 device: 4343.0/33.4 = 130.0, one of the Fig. 4d labels), while the 63 simulated devices are spaced in γ between 11 and 132, where Eqs. 2 and 3 define γ as sqrt(8EJ/EC). The paper states no conversion.

**Literature.** No outside source is needed; this is the paper's own Hamiltonian.

**Alternatives.** The experimental γ may have been converted through fitted EJ and EC before plotting. Nothing in the text says so, and the parameter table (Supplement IX) is not available.

**Standard practice.** A scaling test needs one definition of the abscissa for data and model (P-10).

**Strongest reading.** ωq/α approximates γ to a few percent for γ above about 50. The plotted point nearest γ = 130 sits at 129.9 (vector coordinates of Fig. 4a); if it is the Fig. 1 device (ωq/α = 130.0), the experimental γ is ωq/α unconverted. Converting such points to sqrt(8EJ/EC) moves them (about 12.7→16.3, 36→39.7, 208→211) and changes the refitted experimental exponent from 0.585 to 0.63, still close to the simulated 0.61, and lowers the experiment relative to simulation at low γ. The scaling conclusion survives, so this calls for a stated definition and a correction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 3, Sec. III, Fig. 4a-b
- **Would settle it:** A table of measured ωq, α, fitted EJ, EC and the γ plotted for each of the 14 devices, with Fig. 4 refitted using one definition.
- **Summary:** ωq/α differs from sqrt(8EJ/EC) by about 3–4 units; at low γ this is large, and no conversion is stated

### A-02: Same γ gives identical dynamics

**Check.** Eq. 2 contains only γ, ng, ξd and Ωd, so the statement follows for a single isolated mode at equal ng. The cited Supplement Sec. I is not needed for this step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** follows from Eq. 2 at fixed offset charge

### A-03: Classical map is independent of γ

**Check.** Rederived: with ñ = 8n/γ, Eq. 2 becomes Eq. 7 and Hamilton's equations are Eq. 8; γ enters only the Bohr–Sommerfeld area 16π(N+1/2)/γ. Cohen et al. use the same construction [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** rescaling checked

### A-04: Neglect of ωq versus ωp

**Claim (verbatim).** "we neglect this difference and approximate Ωd as ωd /ωq when calculating η used in simulations" (Sec. II, p. 3)

**Internal evidence.** At γ = 13, ωq/ωp = 0.915 from diagonalization. For ωd/ωq = 0.35, Ωd = 0.320, and the factor Ωd/(1−Ωd²) in Eq. 5 is 0.357 against 0.399 with the approximation, a difference of about 11%. At γ = 208 it is below 1%.

**Literature.** No outside source involved.

**Alternatives.** The error may cancel if η in both experiment and simulation refers to the same physical drive; the text does not show that it does.

**Standard practice.** A γ-dependent approximation in the plotted variable should be propagated into the fitted exponent (P-2).

**Strongest reading.** The approximation is good at high γ and is an error of order 10% at the low end, comparable with a shift of up to about 0.04 in an exponent fitted over a factor of 16 in γ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 5
- **Would settle it:** Refit with exact ωp for each device and simulation.
- **Summary:** 8% frequency error at γ = 13, about 10% in η through Eq. 5

### A-05: Linearity of drive electronics

**Claim (verbatim).** "ensure linearity of the room temperature signal generation electronics extends beyond the power needed to reach the threshold at every frequency" (Sec. III, pp. 5–6)

**Internal evidence.** The calibration is taken at low amplitude with the quartic Stark formula and extended linearly to threshold. No linearity trace or calibration curve is shown.

**Literature.** Dai et al. describe a Stark-shift calibration of the same kind [C-004].

**Alternatives.** Compression in an amplifier or mixer at high power would lower or raise inferred thresholds, more at the large η of high-γ devices, where experiment falls below simulation.

**Standard practice.** A measured output-power-versus-setting curve over the range used is the normal record (P-8).

**Strongest reading.** The calibration method is standard; its linearity to threshold is asserted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** Output power against digital amplitude at each drive frequency up to the threshold settings.
- **Summary:** no calibration or linearity data in the material available

### A-06: Ramp time effect taken from earlier work

**Claim (verbatim).** "In previous work [40], the ramp time of the pulse was shown to have no significant effect on the measured amplitude threshold" (Sec. III, p. 5)

**Internal evidence.** Not testable from this paper.

**Literature.** The preprint [C-001] states that slower ramp times lead to ionization at lower drive amplitudes. In its Fig. 4 the measured curves at equal duration (0.1 µs: 5 and 20 ns; 2 µs: 20 and 500 ns) nearly coincide, while the simulated 2 µs curves differ by about 1 GHz in εd/2π (about 12%) between 20 and 500 ns.

**Alternatives.** The source's sentence may compare pulses that differ in both ramp and duration.

**Standard practice.** One device at one drive frequency (P-9).

**Strongest reading.** For ramps of 5–20 ns at 100 ns duration, or 20–500 ns at 2 µs, the measured threshold of that device changes little. The general statement is wider than the source.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** State the ramp range and device for which the statement holds, or show ramp dependence on these devices.
- **Summary:** the source's data show little ramp effect at fixed duration, but its text and simulations report a lower threshold for slower ramps

### A-07: Duration effect bounded at 10%

**Claim (verbatim).** "We estimate durations in this range to result in differences of no more than 10%." (Sec. III, p. 5)

**Internal evidence.** Durations of 0.1–1 µs were used across devices; which device had which is left to Supplement VIII.

**Literature.** Read from Fig. 4 of [C-001] (half-population points, ±0.2 GHz): about 9.5–9.7 GHz at 0.1 µs and 8.0–8.2 GHz at 2 µs, a 15–18% difference. Interpolating linearly in log duration, which is an assumption, gives about 11–14% between 0.1 and 1 µs.

**Alternatives.** A weaker duration dependence on other devices or frequencies is possible.

**Standard practice.** Using one duration for all devices, or correcting for it, would remove the question (P-9).

**Strongest reading.** The duration effect over 0.1–1 µs is probably of order 10–15%. If duration correlates with γ, a 10% effect can move the experimental exponent by about 0.03.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 5
- **Would settle it:** Thresholds against duration on at least one low-γ and one high-γ device, and the duration used for each.
- **Summary:** no basis shown; the cited work's data suggest a somewhat larger difference

### A-08: Hybridization starts high in the well

**Check.** Consistent with Fig. 2a and with the account in [C-001], which finds a level with |ω(i,i+1) − ωd| of order the drive that hybridizes at small amplitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** matches the earlier study of this mechanism

### A-09: Heuristics extract the threshold

**Check.** Fig. 2a shows the BC and MBC lines near the branch collision, and the authors state the thresholds were not optimized. The full cross-check is not shown; sensitivity of ηmax to 0.6 and 1 would be a useful addition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** plausible from Fig. 2a; thresholds are stated to be empirical

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
