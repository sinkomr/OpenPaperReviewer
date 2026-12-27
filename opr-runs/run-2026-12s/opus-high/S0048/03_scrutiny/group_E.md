# Group E: Mechanism, XAS and supporting literature

Passages re-read: pp. 2, 14–16; Fig. S8 and Sec. 8.0 (p. 22). References read: [29] (C-001), [30] abstract (C-002), [31] (C-003), [59] (C-004), [25] (C-011), Mugiraneza & Hallas (C-012), [60] (C-015).

### E-01: b-lattice minimum near ~130 K [29]

**Check.** [29] reports that b decreases anomalously on warming and reaches "a minimum at 140 K", and ascribes this to magnetostriction and the thermal population of other magnetic configurations [C-001]. The paper's "~130 K" is 10 K off, and its p. 2 wording "local structural rearrangement" is not the source's.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** quoting the source's 140 K minimum and its stated (magnetostrictive) origin.
- **Summary:** The source reports the b anomaly with a minimum at 140 K, from magnetostriction, not a local rearrangement at ~130 K.

### E-02: Absorption-edge slope change at 120–140 K [30]

**Check.** Only the abstract of [30] was available; it does not mention gap values or a slope change [C-002].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-002
- **Would settle it:** the full text of [30], at its band-gap versus temperature figure.
- **Summary:** The cited source could not be read beyond an abstract that does not address the point.

### E-03: Fluorescence dominates above 130 K [31]

**Check.** [31]: phosphorescence dominates below ≈ 100 K and is "negligible above 150 K", with fluorescence taking over [C-003]. "Above 130 K" falls inside that crossover. The paper cites the crossover but does not use it to interpret its own PL (D-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** The cited study places the fluorescence–phosphorescence crossover between ≈ 100 and 150 K, consistent with the paper's summary.

### E-04: FM intrachain correlations persist far above TN [59]

**Check.** [59] (mPDF): chain neighbours "remain ferromagnetically correlated to 100 K", and the correlation length shrinks steadily, reaching zero by ≈ 200 K [C-004]. The citation is accurate. The source reports a gradual decay and no onset near 120 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-004
- **Summary:** The cited mPDF study shows FM intrachain correlations to at least 100 K, as stated.

### E-05: In-plane FM exchange stronger than interlayer AFM exchange

**Check.** Inelastic neutron scattering gives J1 = −2.96, J2 = −2.09, J3 = −0.51 meV (FM, in-plane) against Jc = +0.16 meV (AFM, interlayer) [C-011]; [59] describes dominant quasi-1D Cr–Cr chains [C-004]. Strong in-plane exchange naturally leaves short-range correlations above TN.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-011; C-004
- **Summary:** Measured exchange constants show in-plane FM exchange an order of magnitude stronger than the interlayer AFM exchange.

### E-06: XAS line shape changes at low temperature (~T*)

**Claim (verbatim).** "Subtle but observable modification in the spectral line shape and broadening at low temperature (~T*)" (p. 15; Fig. S8)

**Internal evidence.** Fig. S8 overlays two Cr L-edge spectra, "RT" and "LT". The LT spectrum carries slightly more weight near 588, 592 and 600 eV. The LT sample temperature was not measured ("it was expected that the temperature reached at the sample would be ~ 100 K", p. 22). Normalisation, noise level and repeat scans are not given (P-3, P-5). Two temperatures cannot locate a change at T*.

**Strongest reading.** The RT and LT spectra differ slightly in line shape; whether the difference exceeds noise and normalisation error, and how it depends on temperature, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; p. 22
- **Would settle it:** spectra at several measured temperatures across 80–160 K with stated normalisation and repeat-scan scatter.
- **Summary:** Two spectra at RT and an unmeasured "~100 K" differ slightly; nothing ties the difference to T*.

### E-07: XAS confirms local CrS₆ distortion

**Claim (verbatim).** "This modification at the Cr L-edge with temperature confirms local structural distortion in the CrS6 octahedra in CrPS4." (p. 22; p. 15)

**Internal evidence.** The paper itself lists five effects that shape the L-edge (core-hole potential, charge transfer, crystal field, exchange, multipoles, p. 15) and fits none of them. No multiplet calculation is shown, although CTM4XAS [61] is cited. A change between 300 K and ≈ 100 K is expected from thermal effects alone (vibrational broadening, thermal population). TEY is surface-sensitive.

**Literature.** [60] shows Cr L-edge spectra of CrPS₄ are sensitive to metal–ligand covalency and magnetic phase [C-015]; it does not address a change near 120 K.

**Alternatives.** Ordinary thermal broadening and changes in surface condition between the two runs: not excluded.

**Strongest reading.** The XAS is consistent with some temperature change of the Cr environment between RT and ≈ 100 K; it does not show a distortion of the CrS₆ octahedra.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Fig. S8; pp. 15, 22; C-015
- **Would settle it:** a crystal-field multiplet fit of spectra at several temperatures giving the distortion parameter with uncertainties.
- **Summary:** Two spectra and no line-shape modelling cannot confirm a CrS₆ distortion; thermal effects are not excluded.

### E-08: A3 coupling largest because breathing modulates Cr–S bonds and in-plane exchange

**Check.** [29] calculates that this line (its X1) shifts by ≈ 9 cm⁻¹ when in-plane spin order is lost, so it is especially sensitive to in-plane exchange [C-001]. It describes the motion as in-plane, opposite-phase Cr oscillation along b, not the breathing of Table S1. The paper gives no calculation of its own.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Table S1
- **Would settle it:** a calculated ∂J/∂u for each mode's eigenvector.
- **Summary:** Independent DFT supports the mode's strong sensitivity to in-plane exchange, but describes its motion differently.

### E-09: Short-range correlations persist above TN and the CrS₆ distortion is strongly coupled to them

**Claim (verbatim).** "These observations unequivocally suggest that short-range magnetic correlations persist well above TN in CrPS4 and the distortion in CrS6 octahedra is strongly coupled to these correlations." (p. 15)

**Internal evidence.** The first half is supported by the Curie–Weiss departure (A-04), the Raman anomalies above TN (B-03) and outside work [C-004, C-011]. The second half rests on the CrS₆ selectivity, which the paper's Fig. S5 contradicts (B-04), and on a distortion not measured (B-07). "Unequivocally" is not earned: lattice expansion and spin-phonon effects are not separated (B-08).

**Strongest reading.** Short-range magnetic correlations persist above TN, and some phonons respond to them below ≈ 100 K; coupling of a specifically CrS₆ distortion is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-04, B-07
- **Basis:** paper: Fig. S5; Fig. 1(f); C-004; C-011
- **Would settle it:** a structural measurement of the CrS₆ geometry versus temperature, together with the mode table asked for under B-04.
- **Summary:** Short-range correlations above TN are established; their coupling to a CrS₆ distortion is not.

### E-10: Spin-phonon coupling above TN from correlation-induced distortion, which enhances electron–phonon interaction

**Claim (verbatim).** "The results indicate that spin–phonon coupling above TN in CrPS₄ originates from local lattice distortions induced by short-range magnetic correlations, which in turn enhance the electron–phonon interaction." (Abstract; Conclusion)

**Internal evidence.** The causal chain has three links. (1) Short-range correlations exist above TN: supported (E-04, E-05, A-04). (2) They induce a local lattice distortion that produces the phonon anomalies: an isostructural, magnetostrictive change of the average lattice is supported by [29] [C-001], but the local and CrS₆-specific character is not shown (B-04, B-07), and spin-phonon and lattice contributions are not separated (B-08). (3) The distortion enhances the electron–phonon interaction: not shown, because the PL change has a documented alternative (D-04) [C-003]. The anomalies also fall at different temperatures: Raman ≈ 90–100 K, χ ≈ 110–130 K, R ≈ 115–150 K, S 140–170 K.

**Alternatives.** Magnetostriction of the average lattice without a local distortion [C-001]; the emitting-state crossover for PL [C-003].

**Strongest reading.** Short-range magnetic correlations above TN accompany phonon anomalies below ≈ 100 K and an isostructural lattice change; a link to the electron–phonon interaction is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-07, B-08, D-04
- **Basis:** paper: Figs. 2, 5, S5, S6; C-001; C-003; C-004
- **Would settle it:** a structural measurement of the local Cr environment and a PL study separating the 2E and 4T2 channels, across 80–180 K.
- **Summary:** The magnetic-correlation and lattice links are partly supported; the electron–phonon link is not.

### E-11: A short-range-correlation-driven coupled spin-phonon-electronic state is identified

**Claim (verbatim).** "A short-range spin correlation-driven, strongly intercoupled spin-phonon-electronic state far above TN (~38K) is identified in the low-dimensional van der Waals antiferromagnet CrPS4." (Abstract; Conclusion)

**Internal evidence.** "Identified" implies one state with a common onset. The probes disagree on where things happen: Raman onset ≈ 90–100 K (B-03), Curie–Weiss departure gradual from ≈ 110–130 K (A-04), resistance plateau ≈ 115–150 K (C-02), photocurrent maximum 150–200 K (C-03), S step 140–170 K (D-03), In₂Se₃ width line at ≈ 110 K (F-05). The electronic part has untested ordinary explanations (C-02, C-03, D-04). "Driven" is a causal claim with no test, such as a magnetic-field dependence above TN.

**Literature.** Short-range correlations above TN are independently established [C-004, C-011].

**Strongest reading.** In CrPS₄ short-range magnetic correlations persist above TN, and several phonons respond to them below ≈ 100 K. Transport and PL also change somewhere between ≈ 100 and 170 K, for reasons not shown to be linked.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-08, C-02, C-03, D-04
- **Basis:** paper: Figs. 1(f), 2, 4, 5, S6; C-004
- **Would settle it:** a magnetic-field dependence of the Raman, transport and PL anomalies above TN, measured on one sample with fine temperature steps.
- **Summary:** Spin–lattice effects of short-range correlations are supported; a single "intercoupled" state driven by them is not.

### E-12: Structural modifications and short-range order manifest in magnetisation, transport and optics

**Claim (verbatim).** "These structural modifications and the sustained short-range magnetic order below T* macroscopically manifest in the material's magnetization, electrical transport, and optoelectronic profiles." (p. 16)

**Check.** Anomalies are seen in χ, R and PL, but at different temperatures (E-11). The magnetisation departure is generic (A-05), and the transport and PL changes have untested alternatives (C-02, C-03, D-04). No common cause is tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-05, C-02, D-04
- **Basis:** paper: Figs. 1(f), 4, 5
- **Would settle it:** showing that all three anomalies shift together under one control parameter (field, pressure or strain).
- **Summary:** χ, R and PL each change between ≈ 100 and 170 K, but a common structural or magnetic cause is not shown.

## Group E summary

- Verdicts: 3 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-09, E-11
- Registry changes made in this phase: none
