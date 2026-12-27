# Group E: Interpretation

### E-01: Superconductivity limited to local or partial regions (abstract)

**Claim (verbatim).** "This difference between magnetic and transport behaviour suggests that the superconducting state may be limited to local or partial regions within the sample." (Abstract, p. 1)

**Internal evidence.** A diamagnetic transition in a small fraction of the specimen (D-01, ≤ about 0.1% at 5 K) together with no resistive drop (C-02) does mean that whatever superconducts occupies isolated or partial regions and does not form a connected path. As written in the abstract ("suggests… may be limited to local or partial regions within the sample") the statement is hedged and follows from the data. It says nothing about whether the regions are the alloy itself or another phase; that is E-02.

**Literature.** Not needed.

**Alternatives.** Both an intrinsic local superconductivity and a minority superconducting phase are "local or partial regions within the sample"; the claim is true under either.

**Standard practice.** A shielding fraction would have made "partial" quantitative (P-18); the claim's wording does not require it.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Intrinsic superconductivity

**Claim (verbatim).** "The strong negative MZFC signal confirms the presence of intrinsic superconductivity, whereas the finite residual resistivity demonstrates that the superconducting domains do not connect macroscopically." (Sec. 3, p. 9)

**Internal evidence.** The only evidence offered for "intrinsic" is the ZFC signal of Fig. 3. That signal is not strong: it corresponds to ≤ about 0.1% of full shielding (D-08). A signal of this size can come from any superconducting inclusion, surface film or contaminant of that volume. The paper offers no test that would tie the superconductivity to the fcc alloy rather than to such a phase: no specific heat (P-19), no measurement on a second, independently prepared sample (P-41, P-42), no control alloy without one of the constituents (P-5), no local probe, and no comparison with known superconductors that might be present (P-22). XRD cannot detect a phase at this level (B-02), and its one unassigned feature is not explained; the EDX maps cannot exclude small inclusions (B-04). The conclusion goes further than this sentence by placing the domains "within the Cu-rich matrix". Measurements stop at 5 K, so the full transition and its saturated shielding are not seen.

**Literature.** (1) The fcc high-entropy superconductors cited by the paper itself have low Tc: Strong and Cava report that their fcc alloys "have a maximum Tc=1.6 K" [C-005]. A Tc of ≈6.8 K in a Cu-rich fcc alloy would be far above that, which puts the claim in the exceptional tier and raises the evidence it needs (P-7). (2) The transition's field dependence lies close to the critical-field curve of elemental Pb (Tc0 = 7.186 K, Hc0 = 803.7 G [C-002]): predicted ≈6.7 K at 0.01 T and ≈5.7 K at 0.03 T, none above 5 K at 0.05 T and 0.10 T, against observed ≈6.3–6.9 K, ≈5.9 K, and no transition above 5 K at 0.05 and 0.10 T (D-03). Pb at 5 K has Hc ≈ 0.041 T (803.7 G × (1 − (5/7.186)²)), and the 5 K virgin curve turns positive at ≈0.035 T (D-06). Pb is not in the nominal mixture and this review does not claim it is present; the point is that the observed transition is quantitatively of the kind an ordinary elemental-type superconducting inclusion would give, so the data do not single out an intrinsic origin. See `04_references/ref_11.md` for the fcc HEA comparison.

**Alternatives.**
1. A superconducting minority phase formed from the constituents during melting and quenching, for example a phase enriched in one of the minor elements at grain boundaries (the paper itself reports compositional variations there, B-05). Not excluded: no phase search below XRD sensitivity.
2. Contamination introduced in preparation or handling (crucible reaction, cutting, polishing, mounting). Not excluded: no control or second sample. The stated 99.99% purity of the starting elements limits their total impurity content to ≤0.01 wt%; the bound on the superconducting volume (≤ about 0.1%, and smaller if the screening is by shells) does not rule this out.
3. A signal from the sample holder or mounting material. Not excluded: no empty-holder measurement or background treatment is described (P-24).
4. Intrinsic local superconductivity of compositional fluctuations in the alloy, as proposed. Possible, but not tested.

**Standard practice.** For a claim of superconductivity in a new material, the card for superconductivity claims asks for a shielding fraction close to full where bulk superconductivity is claimed, a thermodynamic signature, and an explicit comparison with known superconductors that could be present (P-18, P-19, P-22). For a filamentary or minority-phase claim, it asks in particular that the superconducting phase be identified (P-22). None of these is done.

**Strongest reading.** Some minority component of the measured specimen (≤ about 0.1% of its volume at 5 K) superconducts below ≈6.3–6.9 K at 0.01 T with low critical fields; whether it is the alloy, another phase or a contaminant is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-08
- **Basis:** paper: Fig. 3 (magnitude at 5 K), Fig. 4, Fig. 1 (asterisk), Sec. 2 (no controls); C-002; C-005
- **Would settle it:** Reproduction of the transition with comparable shielding in independently melted samples, together with a phase-resolved search (BSE imaging and EDX point analysis, or magnetization of separated fragments) showing that the superconducting fraction tracks the fcc matrix and not a minority phase; specific heat through 7 K.

Severity note: the title's "Observation of Superconductivity in a Cu-Rich… Alloy" depends on the superconductivity belonging to the alloy.

### E-03: Origin in nanoscale fluctuations or strain seen by FESEM/EDX

**Claim (verbatim).** "This behaviour likely originates from nanoscale compositional fluctuations or local strain fields observed in the FESEM/EDX analysis (Fig.2)." (Sec. 3, p. 9)

**Internal evidence.** Fig. 2 shows neither nanoscale compositional fluctuations nor strain fields; SEM-EDX cannot resolve the first and does not measure the second (B-05). The mechanism is therefore attributed to observations that were not made, and it presupposes that the superconductivity is intrinsic (E-02).

**Literature.** Not needed.

**Alternatives.** As in E-02.

**Standard practice.** A mechanism claim needs local composition and strain data correlated with superconducting regions (TEM, atom probe, local magnetic imaging), which the paper lists as future work.

**Strongest reading.** A hypothesis for future testing.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** B-05, E-02
- **Basis:** paper: Fig. 2; Sec. 4, p. 10
- **Would settle it:** TEM-EDX or atom-probe mapping correlated with local magnetic imaging of superconducting regions.

### E-04: Alloying induces localized superconductivity via local electronic structure

**Claim (verbatim).** "The results highlight that alloying Cu with elements such as Zn, Sn, Ag, and Au can induce localized superconducting behaviour by altering the local electronic structure and lattice environment." (Conclusion, p. 10)

**Internal evidence.** No electronic-structure measurement or calculation, no lattice-environment probe and no composition series is reported. The claim depends on the superconductivity being intrinsic (E-02) and on the mechanism of E-03.

**Literature.** None offered.

**Alternatives.** As in E-02.

**Standard practice.** A composition series (varying each solute) showing the superconducting fraction and Tc changing systematically, and local probes.

**Strongest reading.** A hypothesis.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02, E-03
- **Basis:** paper: Sec. 3, p. 9; Sec. 4, p. 10
- **Would settle it:** A composition series with measured shielding fractions and Tc.

### E-05: Hc1 and hysteresis confirm type-II with strong pinning (conclusion)

**Claim (verbatim).** "The estimated lower critical field (Hc1 ≈ 0.018 T) and magnetic hysteresis confirm Type-II superconductivity with strong flux pinning." (Conclusion, pp. 9–10)

**Internal evidence.** A first-penetration field (D-07) exists in type-I and type-II superconductors alike and here is not corrected for demagnetization. The large-field hysteresis is not superconducting (D-06). The ZFC/FC bifurcation at higher fields is a normal-state effect, and at low field the FC expulsion is nearly as large as the ZFC shielding, pointing to weak pinning (D-05). Field suppression of Tc does not discriminate type (D-04).

**Literature.** Pure Pb is type I [C-003] and has a field-suppressed Tc [C-002].

**Alternatives.** A type-I superconducting minority phase.

**Standard practice.** As in D-04.

**Strongest reading.** The superconducting fraction is penetrated by flux at ≈0.015–0.02 T applied field at 5 K and shows a low-field hysteresis; its type and pinning strength are not determined.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04, D-05, D-06
- **Basis:** paper: Figs. 3–5; C-002; C-003
- **Would settle it:** Demagnetization-corrected Hc1(T) and Hc2(T) from background-subtracted virgin curves down to 1.8 K.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02 (F-01, F-02)
- Registry changes made in this phase: none
