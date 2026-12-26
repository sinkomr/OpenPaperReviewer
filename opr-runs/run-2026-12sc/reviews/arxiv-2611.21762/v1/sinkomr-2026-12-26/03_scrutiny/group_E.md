# Phase 3: Group E, Comparisons and implications

### E-01: Resilience to multi-Mrad alphas

**Claim (verbatim).** "These results indicate radiation resilience of thin-film NbN SNSPDs under a multi-Mrad alpha-particle exposure" (Abstract; Sec. IV)

**Internal evidence.** Two devices show no large change (C-01, D-06, D-07). The dose rests on an unmeasured fluence that the normalization likely doubles (A-02), so 'multi-Mrad' is at most about 4 Mrad from that correction alone and less with source losses. Irradiation was at room temperature; the bias state is not stated, and the time to remeasurement is not given.

**Literature.** NbN is radiation-tolerant under neutrons [C-003].

**Alternatives.** Delivered dose far below estimate would give the same null.

**Standard practice.** Measured flux and more devices (P-24, P-20).

**Strongest reading.** Two NbN SNSPDs survived a room-temperature alpha exposure of estimated dose up to a few Mrad with no large change.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. II-B, III
- **Would settle it:** Measured flux, then a repeat with more devices.
- **Summary:** Survival is shown; the dose delivered is not established.

### E-02: Use in radiation environments

**Claim (verbatim).** "and support their use in photon-counting systems for radiation environments." (Abstract; Sec. IV)

**Internal evidence.** The test covers one particle type and energy, warm exposure, two devices, and no efficiency or in-exposure (transient) measurement. Sec. IV names other particles and energies as future work.

**Literature.** None.

**Alternatives.** Cold exposure without annealing, single-event counts from particles, or protons could behave differently.

**Standard practice.** Cold, biased irradiation and particle species relevant to orbit (P-27).

**Strongest reading.** The result is a first encouraging test of cumulative alpha exposure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Secs. I, II-B, IV
- **Would settle it:** Cryogenic, biased irradiation with in-situ counting, and proton exposure.
- **Summary:** Supports further testing, not yet use in radiation environments.

### E-03: Silicon equivalent dose

**Claim (verbatim).** "the corresponding silicon reference calculation gives a dose on the order of tens of Mrad(Si)" (Sec. III-D, p. 5)

**Internal evidence.** Bethe stopping for 4.5 MeV alphas in Si is about 600-670 MeV cm^2/g, giving 1.27e12 x S x 1.602e-13 = 12 to 14 Mrad(Si). That is of order 10 Mrad, not 'tens', and no value is given. It also scales with A-02.

**Literature.** [42] not opened [C-006].

**Alternatives.** None.

**Standard practice.** State the number.

**Strongest reading.** Roughly 10 Mrad(Si) at the quoted fluence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III-D
- **Would settle it:** Quote the SRIM Si dose.
- **Summary:** About 12-14 Mrad(Si) by estimate, not tens.

### E-04: He+ equivalent dose

**Claim (verbatim).** "those fluences are estimated to correspond to NbN ionizing doses of several hundred megarad, substantially exceeding the dose reached in the present study." (Sec. III-D, p. 5)

**Internal evidence.** No fluence or stopping value is given.

**Literature.** The abstract of [28] reports doses of 1e15 to 2.6e17 ions/cm^2 [C-004]. A Lindhard-Scharff estimate for 30 keV He in NbN (about 3.3e-14 eV cm^2 per formula unit) gives about 3e-8 Gy per ion/cm^2, i.e. about 3e3 Mrad at 1e15 and 8e5 Mrad at 2.6e17. [29] was not reached and may use lower fluences.

**Alternatives.** The sentence may refer to lower fluences in [29].

**Standard practice.** State fluences and doses.

**Strongest reading.** The He+ doses exceed this study's dose by a large factor; the quoted magnitude cannot be checked.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III-D; C-004
- **Would settle it:** List the fluences meant and the SRIM stopping used.
- **Summary:** No inputs given; the estimate for [28] fluences is far above several hundred Mrad.

### E-05: The abstract of [28] reports count-rate improvement.

**Check.** The abstract of [28] reports that He-ion irradiation increased count rate and improved efficiency in NbN and MgB2 detectors [C-004]. It does not state the 30 keV energy; [29] was not reached.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** The abstract of [28] reports count-rate improvement.

### E-06: Neutron effect on Tc

**Claim (verbatim).** "neutron irradiation to a fluence of 10^23 m^-2, corresponding to an estimated displacement probability of 0.009 displacements per atom, reduced the film critical temperature by only 5-7%" (Sec. I, p. 2)

**Check.** The abstract of [34] gives the fluence 1e23 m^-2 and says Tc changed "only slightly" [C-003]. The figures 5-7 % and 0.009 dpa need the full text, which was not reached.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** The full text of [34].
- **Summary:** Abstract confirms the fluence and a slight Tc change; 5-7 % and 0.009 dpa could not be checked.

### E-07: Neutron effect on Jc

**Claim (verbatim).** "while leaving the critical-current density unchanged [34]." (Sec. I, p. 2)

**Internal evidence.** Background statement.

**Literature.** The abstract of [34] says critical current densities degrade by up to 30 % between 6 and 14 T and are virtually unchanged only at high field [C-003].

**Alternatives.** The authors may mean high field, or low field, which is what matters for a nanowire detector and which the abstract does not report; the sentence states no field range.

**Standard practice.** Quote the field dependence.

**Strongest reading.** Jc was essentially unchanged at high field only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** State that Jc fell by up to 30 % at 6-14 T.
- **Summary:** The cited abstract reports Jc degradation up to 30 %.

### E-08: The cited study shows exactly this for avalanche photodiodes.

**Check.** The preprint of [11] reports large DCR increases in proton-irradiated APDs, mitigated by cooling and annealing [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited study shows exactly this for avalanche photodiodes.

### E-09: Abstract reports near-unity alpha and beta efficiency and gamma blindness.

**Check.** The abstract of [32] reports near-unity alpha and beta detection efficiency and blindness to gamma rays [C-002]; the film material is not in the abstract.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Abstract reports near-unity alpha and beta efficiency and gamma blindness.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
