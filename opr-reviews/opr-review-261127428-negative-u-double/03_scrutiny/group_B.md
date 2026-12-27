# Group B: Quantum-dot formation and double-dot identification

### B-01: Coulomb blockade from diamonds

**Check.** Fig. 2d shows closing diamond-shaped low-conductance regions with bias up to ±0.3 mV; Fig. S3 shows similar diamonds along ten other cuts. Eadd ≈ 350 µeV ≫ kBT at 20 mK (≈ 1.7 µeV). Coulomb blockade through a QD is the standard reading (P-24).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Two families of peaks imply two dots

**Claim (verbatim).** "The Coulomb peaks in Fig. 2c can be grouped into two families according to their slopes (red and yellow arrows), indicating that transport is dominated by two separate QDs, QD1 and QD2, with different electrostatic coupling to the two top-gates." (p. 5)

**Internal evidence.** Fig. 2c shows steep and shallow resonance families; Fig. 3a and Fig. S5a show where they meet, with avoided crossings rather than simple superposition. S5 gives distinct lever-arm ratios (α11/α12 ≈ 0.27 vs α21/α22 ≈ 0.05), and both sets of lines are reproduced by a two-dot fit (white dashed lines, Fig. 3a).

**Literature.** Standard DQD identification [C-004]: two line families with different gate ratios that interact where they cross.

**Alternatives.** Two orbitals of one dot would give lines of the same slope; parallel lines of a single dot shifted by charge traps would not anticross systematically. Neither fits Fig. 3a. A third dot or charge trap is suggested by the discrete jumps near the crossing (S5); the paper acknowledges these.

**Standard practice.** Charge sensing is not available; transport-only identification is common for disorder-defined dots (P-24).

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Dots formed by potential fluctuations

**Claim (verbatim).** "we attribute the formation of the QDs observed here to potential fluctuations that break the gate-induced one-dimensional confinement into separate local minima near pinch-off." (p. 5)

**Internal evidence.** No gate defines two dots, and Fig. 2b states the dot positions are "schematic and not experimentally determined", so the dots must come from the potential landscape. No measurement locates them or ties them to fluctuations of the confining potential specifically.

**Literature.** The cited analogues (Refs. 21, 32, 33) report disorder dots in gated devices [C-002 notes multiple dots could form in its LAO/STO junction]. The paper's own Ref. 25 reports negative-U centres of 20-80 nm that form intrinsically in such membranes without engineered confinement [C-003].

**Alternatives.** (i) Intrinsic negative-U centres of the kind reported in Ref. 25 [C-003], which would exist without gate confinement; (ii) dots at the contact or gate edges; (iii) the fluctuation mechanism proposed. Nothing in the paper distinguishes (i) from (iii).

**Standard practice.** Thermal cycling or a set of devices with varied constriction width would test whether the dots are gate-induced or intrinsic (P-33).

**Strongest reading.** The dots are not lithographically defined and arise from the local potential landscape; which mechanism produces it is not determined.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b caption; C-003
- **Would settle it:** Devices with different constriction widths, or repeated cooldowns, showing whether dot positions and parameters change with gate geometry or persist as intrinsic centres.

### B-04: Avoided crossings forming a honeycomb

**Claim (verbatim).** "The Coulomb resonances exhibit clear avoided crossings arising from interdot coupling, giving rise to the honeycomb pattern" (p. 5; abstract: "characteristic honeycomb charge stability diagram")

**Internal evidence.** Fig. 3a (B∥ = 0) shows two lines that bend away from each other near VG1 ≈ 0.5 V, VG2 ≈ −0.85 V, separating (0,0), (2,0), (0,2), (2,2) regions; Fig. 3d (3 T) shows a fuller hexagonal cell pattern including (1,1), (0,1), (1,2), (2,1). Fig. 3g follows the change with field. At zero field only one anticrossing is shown in the zoom, which is the minimal honeycomb unit for a 2e-step DQD.

**Literature.** Matches the standard description of DQD stability diagrams [C-004].

**Alternatives.** Crossing lines from two independent dots would not bend; the bending is visible beyond the discrete jumps.

**Standard practice.** Stability diagrams at several fields are given (P-24). Satisfied.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: Serially coupled DQD

**Claim (verbatim).** "the honeycomb pattern characteristic of the charge-stability diagram of a serially coupled DQD." (p. 5)

**Internal evidence.** In Fig. 3a and 3d, conductance is seen along the full length of each charge-transition line, over several volts of VG1 away from the anticrossing, not only near triple points. The QmeQ model (S9) writes the lead coupling as Ht = Σ tαkiσ c†αkσ diσ over all leads α and dots i, which allows each dot to couple to each lead; the coupling actually used is not stated.

**Literature.** For a series DQD in the linear regime, "a conductance resonance is found when electrons can tunnel through both dots. This condition is met whenever three charge states become degenerate" [C-004]. Conductance along entire lines is the signature of each dot being coupled to both leads (parallel or mixed coupling), or of strong cotunneling.

**Alternatives.** Strong interdot coupling can spread conductance near the anticrossing, but not volts away from it; cotunneling through the other dot could give weak line conductance; the paper does not discuss either.

**Standard practice.** The coupling configuration is normally stated, and the model's lead couplings given (P-24, P-25).

**Strongest reading.** The dots are coupled to each other (avoided crossing); whether they are coupled in series, in parallel or both is not shown, and the full-line conductance points away from purely serial coupling.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 3d, S9 Ht; C-004
- **Would settle it:** State the dot-lead couplings used in the QmeQ model and show that a purely serial configuration reproduces conductance along the full transition lines, or describe the device as parallel/mixed coupled.

### B-06: An oxide DQD in the U < 0 regime

**Claim (verbatim).** "In a dual-gated constriction in the interfacial electron system, we observe an oxide-based double quantum dot (DQD) in the regime of attractive on-site interactions (U < 0)." (Abstract)

**Internal evidence.** The DQD part rests on B-01, B-02, B-04: Coulomb diamonds, two line families with distinct lever arms, and avoided crossings with field-dependent honeycomb structure (Figs. 2-3). The U < 0 part rests on C-01-C-03: resonances that are unsplit at low field and split linearly above an extrapolated BP > 0, doubling of diamonds above BP, and charge labels in steps of two at B∥ = 0 that become single steps at 3 T (Figs. 3a, 3d, 3g).

**Literature.** Negative-U single dots in LAO/STO show the same field signature [C-001, C-002], and Ref. 25 reports negative-U centres in these membranes [C-003].

**Alternatives.** A positive-U dot with small U would split from B = 0 with a negative extrapolated intercept; the averaged intercept here is positive (C-04 discusses its scatter). A pairing gap at B = 0 in bias spectroscopy, as used in [C-002], is not reported, so the sign rests on the field dependence. Gate-induced superconducting proximity is excluded by B⊥ = 200 mT (C-08).

**Standard practice.** One device, one gate configuration family (P-17, P-33); the observation is device-level and the claim is worded as an observation in a device.

**Strongest reading.** As written, for the one device measured, with the sign of U resting on the averaged field dependence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: QD1 tuned approximately equally by both gates

**Claim (verbatim).** "their relative magnitudes show that QD1 is tuned approximately equally by both gates, while QD2 is mainly controlled by VG2 ." (p. 5)

**Internal evidence.** With αij the coupling of QD i to gate j (S5 and main text), QD1 has α11 = (2.6 ± 0.1)·10⁻⁴ and α12 = (9.6 ± 0.5)·10⁻⁴ eV/V: gate 2 couples 3.7 ± 0.2 times more strongly than gate 1. The branch fit (S5) gives α11 = 2.5·10⁻⁴, α12 = 7.5·10⁻⁴, a ratio of 3.0. The corresponding line slope dVG2/dVG1 = −α11/α12 ≈ −0.27 to −0.33 matches the steep dashed line in Fig. 3a (VG2 changes by ≈ 0.9 V over ≈ 2.6 V of VG1), which looks steep only because the axes have different ranges. Equal coupling would give a slope of −1. The QD2 part (α22/α21 ≈ 19) is correct.

**Literature.** Not applicable.

**Alternatives.** An index convention reversed relative to the definitions would make the statement about QD1 refer to a dot with ratio 0.27 either way; neither reading gives approximately equal coupling.

**Standard practice.** P-3, P-5: text should match the tabulated values.

**Strongest reading.** Both dots couple more strongly to gate 2; QD1 has a sizeable gate-1 coupling (about a quarter of its gate-2 coupling), QD2 almost none.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: S5 lever arms; Fig. 3a; Fig. S5b,c
- **Would settle it:** Correct the statement, or explain the convention under which α11 ≈ α12.

### B-08: Dot geometry inferred from lever arms

**Claim (verbatim).** "suggests a geometry in which QD1 is positioned approximately symmetrically between the two gates while QD2 is situated closer to gate 2." (p. 5)

**Check.** The QD1 part rests on B-07, which the lever arms contradict; QD1 is also closer to gate 2 by the same reasoning. The QD2 part follows. Lever arms also depend on screening and dot size, so position is only suggested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-07
- **Basis:** paper: S5 lever arms
- **Would settle it:** Electrostatic simulation of the gate geometry using the measured lever-arm ratios.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-04, B-06
- Registry changes made in this phase: none
