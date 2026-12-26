# Group F: Novelty, comparison and significance

### F-01: No prior symmetric junction combined rectification in both channels

**Claim (verbatim).** "No single, geometrically symmetric junction has yet integrated rectification across both transport channels to achieve vanishing resistance under forward bias alongside strongly suppressed conduction under reverse bias." (Abstract)

**Internal evidence.** A statement about prior literature; the paper supports it by citing Cooper-pair diodes [2, 3, 6–23] and QP diodes [4, 5].

**Literature.** Of the sources opened: [C-001] rectifies only the supercurrent (InAs and Nb/Au/Nb junctions under biharmonic drive); [C-002] is a QP-only diode built on a deliberately asymmetric Cu/EuS/Al stack; [C-003] shows supercurrent non-reciprocity traced to YSR quasiparticle currents in an atomic junction containing a magnetic atom, without suppressed reverse QP conduction; [C-004] is theory for the supercurrent only; [C-006] (uncited) demonstrates biharmonic rectification of fluxon motion in a uniform Josephson junction, again a Cooper-pair (phase) effect. None combines the two channels in one symmetric junction. A literature search was not exhaustive, so the negative cannot be proved, but nothing found contradicts it.

**Alternatives.** Not applicable.

**Standard practice.** Novelty statements should cite the closest prior work; [C-006] is close for the mechanism and is not cited.

**Strongest reading.** As written, within the literature checked. Note that this paper itself shows the two properties in separate operating points rather than together (D-05).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-02: Dual-function diode in a conventional Al/AlOx/Al junction

**Claim (verbatim).** "Here, we demonstrate a dynamically reconfigurable dual-function superconducting diode based on a conventional Al/AlOx /Al tunnel junction." (Abstract)

**Internal evidence.** On Device 1, the same junction under the same two tones shows a supercurrent diode at Vac ≈ 0.03–0.13 Δ/e (Fig. 3, C-01, C-03) and an ideal QP diode at Vac ≈ 2.1 Δ/e (Fig. 2, Supp. Fig. 9, B-02, B-07), with polarity set in situ by θ (B-03, C-04). The undriven junction is symmetric (Fig. 1f). Reconfiguration is by drive amplitude and phase, which is "dynamic" in the sense of in-situ control. The supercurrent diode is shown on one device only (P-31).

**Literature.** Consistent with the theoretical expectation [C-004] for the supercurrent channel and with Tien-Gordon physics for the QP channel.

**Alternatives.** None that would produce both θ-reversible effects in the undriven-symmetric junction; instrumental artefacts are excluded by the phase reversal (B-03, C-04).

**Standard practice.** Replication of the supercurrent diode on a second device would be good to have (P-31, P-32); optional.

**Strongest reading.** As written, for one device (supercurrent and QP) and a second device (QP).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-03: Field-free, without structural asymmetry

**Claim (verbatim).** "In summary, we have demonstrated a field-free, dynamically reconfigurable dual superconducting diode within a single SIS tunnel junction … without requiring external magnetic fields or structural asymmetries" (Conclusions)

**Internal evidence.** The supercurrent diode is measured at B = 0 (Fig. 3) and the QP diode at B = 0 in Supp. Fig. 9, with the same behaviour as at the Fraunhofer minimum. The main QP figure (Fig. 2) is at B = 17 mT, used to remove the supercurrent, not to create the diode. "B = 0" is the magnet setting; the Fraunhofer maximum at nominal 0 mT (Ext. Fig. 5b) indicates any remanent field is small compared with the 17 mT period (P-37). The undriven I–V is symmetric (Fig. 1f), so no structural asymmetry drives the effect, and the polarity follows θ. A reader of the title may assume the headline QP data are field-free; they are at 17 mT, with the zero-field version in the SI.

**Literature.** Field-free supercurrent diodes exist ([11], [12], [17], not opened) but rely on material or geometric asymmetry, as the paper says.

**Alternatives.** A remanent field cannot produce a θ-reversible polarity.

**Standard practice.** State the remanent field at nominal zero (P-37); optional here.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-04: Efficiencies exceeding Schottky and contemporary superconducting diodes

**Claim (verbatim).** "Varying the microwave drive amplitude induces a transition from a supercurrent diode to an ideal quasiparticle diode, achieving rectification efficiencies exceeding those of conventional Schottky diodes and contemporary superconducting diodes" (Abstract)

**Internal evidence.** The transition with amplitude is shown (Figs. 2, 3). For the comparison, the only evidence is Fig. 2d: ηQP against tanh[eV/(2nkBT)] with n = 3.1 fitted to this junction and T = 80 mK (B-06). No semiconductor Schottky diode is measured, and no literature efficiencies are tabulated or plotted. For superconducting diodes no comparison is given at all. Efficiency defined by Eqs. 2 and 5 is bounded by 1, so "exceeding" can only mean reaching ≈1 where others do not, or reaching it at lower voltage.

**Literature.** [C-002] reports a QP tunnel diode with rectification "up to ∼40%", which ηQP ≈ 1 clearly exceeds. But [C-001] reports a biharmonic supercurrent diode with "a diode efficiency reaching the ideal 100% over a broad frequency range", and [C-004] predicts unity efficiency for tunnel junctions; the supercurrent channel here (ηS ≈ 1, C-03) equals rather than exceeds them. [C-007] states that at sub-kelvin temperatures "semiconductors cease to work", so the Schottky comparison is with a hypothetical thermionic diode at 80 mK, not with a device that operates there.

**Alternatives.** Not applicable.

**Standard practice.** A tier-3 benchmark claim needs a quantitative comparison with measured devices or published values under stated conditions (P-10, P-13, P-33). Not provided.

**Strongest reading.** The QP channel reaches ηQP ≈ 1, above the ~40% of the cited spin-filter QP diode, and in the ~10–110 µV window it rises faster with bias than an ideal thermionic diode law at 80 mK would. The supercurrent channel matches, but does not exceed, the ideal efficiency already reported for biharmonic Josephson diodes.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Abstract; C-001; C-002; C-007
- **Would settle it:** a table or plot of ηQP and ηS against published superconducting-diode efficiencies and measured cryogenic semiconductor-diode characteristics at the same temperature and voltage scale.

### F-05: Independent control of the two channels

**Claim (verbatim).** "we exploit multi-tone photon-assisted tunneling to independently control dissipationless (Cooper-pair) and dissipative (quasiparticle) transport channels within the same device." (Abstract)

**Internal evidence.** The two channels are selected by drive amplitude (supercurrent at 0.03–0.13 Δ/e, QP at ~2 Δ/e), and both polarities are set by the same phase θ, with opposite signs locked to each other (C-05). At the QP drive and B = 0, Cooper-pair features coexist (Supp. Fig. 9). No operating point is shown in which one channel's rectification is changed while the other's is held fixed.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Drive amplitude selects which channel rectifies, and θ sets both polarities together.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3; Supp. Fig. 9; p. 6 (opposite polarity)
- **Would settle it:** a demonstration of setting the polarity or efficiency of one channel without changing the other.

### F-06: Compatibility with transmon/RSFQ architectures; eliminates flux-induced dephasing

**Claim (verbatim).** "this platform offers immediate compatibility with transmon qubit architectures, RSFQ digital logic, and dilution refrigerator environments. Its field-free operation eliminates flux-induced dephasing in qubit circuits" (Conclusions)

**Internal evidence.** No qubit, RSFQ circuit or integrated device is measured. The drive is broadcast by an open-ended coaxial cable near the sample at 1.4 and 2.8 GHz, near typical qubit and readout frequencies; the QP regime needs a junction-level amplitude ≈ 2Δ/e, with generator powers of order 0.05–0.23 W (SI Sec. 3) before attenuation. Heat load, crosstalk and quasiparticle generation in nearby circuits are not assessed (P-27). The statement is a prospect, not a result.

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Compatibility claims need a demonstration with the target circuit or at least the relevant heat-load and crosstalk figures.

**Strongest reading.** The device uses standard Al/AlOx/Al fabrication and needs no static field, which are preconditions for such integration.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Conclusions; Methods (open-ended coax drive); SI Sec. 3
- **Would settle it:** operation of the diode next to a transmon with T1/T2 measured with the biharmonic drive on and off, and the dissipated drive power stated.

### F-07: Semiconductor diodes degrade at sub-kelvin temperatures

**Check.** Established background; the cited review [C-007] states that at "very low (sub-Kelvin) temperatures … semiconductors cease to work due to their large energy gap". The citation [1] is attached to the following sentence of the abstract, but supports this one.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-08: AC rectification under current and voltage bias

**Check.** Voltage-bias QP rectification (Fig. 4a, Ext. Figs. 7, 8d; D-01) and current-bias supercurrent rectification (Fig. 4b; D-03) and latching rectification (Fig. 4c; D-04) are all shown with θ-reversible polarity.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group F summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
