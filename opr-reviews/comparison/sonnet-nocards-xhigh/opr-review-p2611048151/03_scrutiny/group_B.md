# Group B: Josephson origin of the zero-bias conductance (Fig. 1)


### B-01: Zero-bias enhancement grows with junction conductance

**Check.** Fig. 1(c) and the inset show a zero-bias peak that is absent at 10 nA and large at 150 nA, rising monotonically with set-point current. Plain observation at a single position; the position and its site type are not stated (see B-02).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Linear dependence of g0 on 1/R_J squared

**Claim (verbatim).** "the measured zero-bias conductance exhibits an approximately linear dependence on the inverse square of the junction resistance; the solid line is a linear fit constrained through the origin." (p. 3; Fig. 1(d))

**Internal evidence.** I read the 17 open circles of Fig. 1(d) from the figure (approximate). The line through the origin has slope 1.55 (y-axis units per µS squared). A log-log fit of the 14 points with 1/R_J² above 1 µS² gives an exponent of 1.03 for g0 against 1/R_J², i.e. g0 ∝ (1/R_J)^2.06, over a factor 225 in g0. Residuals reach 2.5 on values up to 38 (rms 1.1). The free fit has an intercept of +0.9, so the origin constraint costs little. The x axis agrees with the stated range: 30 mV with 150 nA and 10 nA give 1/R_J² = 25 and 0.11 µS². The y axis is labelled µS, which cannot be right: the values (up to about 38) would exceed 1/R_J itself (5 µS at 0.2 MΩ) by a factor of 8, and the Fig. 1(c) inset and Fig. 2 colour bar are in nS. In nS the line at 85 nA (1/R_J² = 8.03 µS²) gives 12.5, equal to the Fig. 2(b) colour-bar maximum of 12.51 nS. This also suggests that the white cross lies at or near the strongest O site, where the response is largest; the paper does not say.

**Literature.** [31] reports the same kind of dependence for a Pb tip on Pb [C-002].

**Alternatives.** Not applicable to a measured relation; the quantity depends on position (see B-06).

**Standard practice.** Uncertainties on g0, the lock-in conditions and the number of repeats are not given (P-3, P-18); a log-log plot or exponent would carry the claim more directly than a fit through the origin (P-4). The unit label is a labelling error (P-14, P-16) that affects no conclusion.

**Strongest reading.** At one position, g0 grows as the square of the set-point conductance over 0.2 to 3 MΩ, with scatter of the order of 10 percent of the largest value; the y-axis unit should read nS.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); Fig. 2(b) colour bar; C-002

### B-03: Quadratic dependence consistent with phase-diffusive Josephson tunneling

**Claim (verbatim).** "We observe a zero-bias conductance enhancement whose approximately quadratic dependence on junction conductance is consistent with phase-diffusive Josephson tunneling." (Abstract; p. 2-3; Fig. 1(c,d))

**Internal evidence.** The claim is hedged ("consistent with") and the evidence is Fig. 1(d), see B-02: g0 ∝ (1/R_J)^2.06 over a factor 15 in conductance. The regime is not quantified in the paper. My estimate with the Ambegaokar-Baratoff form for the tip gap (1.4 meV, symmetric junction, an upper bound for a d-wave sample) is E_J = 22.6 µeV at 0.2 MΩ and 1.5 µeV at 3 MΩ, i.e. E_J/k_BT = 0.16 to 0.01 at 1.6 K (k_BT = 138 µeV). E_J is well below the thermal energy at every set-point, which is the phase-diffusive condition, and Fig. 1(c) shows no sign of a supercurrent branch.

**Literature.** [31] gives the Ivanchenko-Zil'berman form I = (Ic²Z/2) V/(V² + Vp²), whose zero-bias slope is proportional to Ic², and an E_J formula [C-002]. [43] could not be reached (C-034). [33] saw a thermal-fluctuation-dominated Josephson peak on Bi2212 with a Pb tip, at small finite voltage [C-009].

**Alternatives.** Other processes of second order in the tunneling amplitude would also scale as the square of the conductance, so the scaling does not by itself separate coherent pair tunneling from them. Thermal quasiparticles from a gapped tip scale linearly: at 1.6 K a BCS tip gives at most 0.9 nS at 85 nA (3.2e-4 of the junction conductance), small beside 12 nS. Subgap states in a real tip would add a term linear in conductance. Nothing is shown to exclude either, but neither scales as observed.

**Standard practice.** [31] and [32] add a current-voltage curve with the Josephson line shape, [31] adds microwave response, and [32] shows a double-kink in I-V [C-004]. None of these, nor temperature or tip-gap dependence, appears here (P-21). For a hedged "consistent with" claim they are desirable, not required.

**Strongest reading.** The zero-bias peak height at one position scales as the square of the junction conductance over 0.2 to 3 MΩ with E_J below k_BT throughout, as expected for phase-diffusive Josephson tunneling; this is not shown to be unique to it.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); C-002; C-004

### B-04: Phase fluctuations in STM junctions

**Check.** [31] states that for junction resistances of 100 MΩ E_J/k_B is about 0.5 mK and that thermal fluctuations then randomize the phase, giving a peak at small finite voltage [C-002]. [43] could not be reached, so the statement rests on [31].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Ivanchenko-Zil'berman scaling of g0

**Check.** Eq. (2) of [31] is I(V) = (Ic²Z/2) V/(V² + Vp²) with Vp = (2e/ħ) Z k_B T_n, so dI/dV at zero bias is Ic²Z/(2Vp²), proportional to Ic² for fixed Z and T_n [C-002]. With the Ambegaokar-Baratoff relation Ic ∝ 1/R_N at a fixed position this gives 1/R_J². The proviso (fixed environment and geometry) is stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: Cooper-pair tunneling origin of the zero-bias enhancement

**Claim (verbatim).** "…provides further support for the Cooper-pair tunneling origin of the zero-bias enhancement." (p. 3 (also the sentence "Having established the Josephson tunneling response in Pb-doped Bi2212"))

**Internal evidence.** Beyond the scaling of B-02, three facts favour a pair-tunneling origin. The tip gap of 1.4 meV is ten times k_BT, so ordinary thermal quasiparticle conduction is suppressed (at most 0.9 nS at 85 nA, against 12.5 nS at the strongest site). The peak is a zero-bias feature that appears at the highest conductances. And the spatial pattern is the opposite of the calculated local density of states (Fig. 4a), which a quasiparticle process would follow. All this evidence is for the strongest O-type site. The scaling test was done at one position (probably an O site, see B-02); the paper does not show it at a Cu or diagonal site, where g0 is 2 to 3 nS.

**Literature.** [31] identified the peak by its current-voltage line shape, its dependence on junction resistance and its response to microwaves [C-002]; [32] uses an I-V double-kink [C-004]. [33] used a Pb tip on overdoped Bi2212 and saw a Josephson peak at small finite voltage [C-009].

**Alternatives.** Tip subgap states and other second-order processes (see B-03). The first is a background that is linear in conductance; the paper does not report how g0 scales at a low-signal site, which would show it.

**Standard practice.** Normal practice is one independent diagnostic besides the conductance scaling (I-V line shape, temperature or field dependence, microwave response). The claim is worded as support, not proof, and the spatial pattern adds a second kind of evidence, so the gap is a note.

**Strongest reading.** At the strongest O-type site the zero-bias peak is a Josephson response; at Cu and diagonal sites its share of the 2 to 3 nS signal is not shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); Fig. 4(a); C-002; C-004

## Group B summary

Group B supports the hedged wording of the headline H1. Open items: no current-voltage or temperature check, the position of the spectroscopy series is unspecified, no uncertainties, and the y-axis unit in Fig. 1(d) is wrong.

- Verdicts: 6 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06
- Registry changes made in this phase: none
