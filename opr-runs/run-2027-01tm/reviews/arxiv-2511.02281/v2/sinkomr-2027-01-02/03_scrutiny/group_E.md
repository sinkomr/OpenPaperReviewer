# Phase 3: Group E, Magnetic field and topology

### E-01: Peak resistance rises with field

**Check.** Fig. 4c: sample A peak from about 145 kΩ at 0 T to 3.6 MΩ at 0.8 T (about 25×; 10.5× at 0.6 T). Fig. 4d: sample B from 80 to 229 kΩ (2.9×). Excitation current and input impedance are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c,d
- **Summary:** Both samples show a monotonic rise with field.

### E-02: Agreement with earlier magnetotransport

**Claim (verbatim).** "agreeing with magneto transport result in previous studies" (p. 9)

**Internal evidence.** The sentence it ends says that the Rxx peak rises with B⊥ and that this agrees with Refs. [15, 19]. Figs. 4c,d show the rise. No agreement in size is claimed in this sentence.

**Literature.** On strained-layer Hall bars Rxx rises with field in both: 41 % at B⊥ = 1 T [C-002]; about 1.6× at 0.25 T at 0.5 nA and 300 mK, and up to about 6× in an in-plane field at 0.1 nA [C-003, Fig. 4b,c]. Sample A here rises about 25× at 0.8 T, sample B 2.9×.

**Alternatives.** Bulk localization can add to the rise here; that bears on attribution to edges (E-03), not on the agreement claimed.

**Standard practice.** A comparison of size would need matching device length, current and temperature (P-12); none is made.

**Strongest reading.** As written: the direction of the field dependence agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 9, Fig. 4c,d; C-002; C-003
- **Summary:** Earlier strained-layer studies also find a resistance rise in field; the sizes differ and are not compared.

### E-03: Giant edge magnetoresistance

**Claim (verbatim).** "the edge states in these systems exhibit giant magnetoresistance when subjected to a modest perpendicular magnetic field" (Abstract)

**Internal evidence.** The Hall-bar peak rises strongly (E-01). Attribution to edges requires the bulk to carry a negligible current, which the Vback = 0 V Corbino data do not show (C-03, D-03). No Corbino data in a magnetic field are shown for these samples.

**Literature.** [C-002] and [C-003] find bulk localization under B⊥ in strained wells. Their edge magnetoresistance is mostly smaller (41 % at 1 T in [C-002]; 1.6× at 0.25 T in [C-003]) but reaches about 6× in an in-plane field at low current, and depends strongly on current [C-003].

**Alternatives.** (1) Field-induced localization of the residual bulk, which alone would raise Rxx; (2) heating or current dependence changing with field; (3) lock-in loading at megaohm resistance. None is tested.

**Authors' possible reply.** In [C-002] and [C-003] a perpendicular field localizes the bulk, so the large resistance at 0.8 T should be the edge's. Parallel bulk conduction only lowers a resistance, so the edge resistance at 0.8 T is indeed at least 3.6 MΩ; but at 0 T it is only known to be at least 145 kΩ, so the edge's own increase could be far less than 25×.

**Standard practice.** Corbino against B⊥, a current series and a non-local or length test are needed (P-14, P-17).

**Strongest reading.** The Hall-bar resistance at charge neutrality shows large positive magnetoresistance in both samples, about 25× in sample A.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3c, 4c,d; C-002; C-003
- **Would settle it:** Corbino and Hall-bar data at matching temperature and gates in B⊥ from 0 to 0.8 T.
- **Summary:** The large magnetoresistance is shown for Rxx, not for edge states.

### E-04: QSHI protected by time reversal

**Claim (verbatim).** "Transport measurements further reveal that the QSHI phase in InAs/In0.5Ga0.5Sb QWs is robust and protected by time-reversal symmetry" (Abstract; repeated in Sec. V)

**Internal evidence.** The evidence is a conductance minimum (Fig. 3c), finite peak resistance (Fig. 4b) and its rise with B⊥ (Fig. 4c,d). There is no quantized plateau, length dependence, non-local signal, in-plane field or experimental proof of band inversion; inversion comes only from the calculation. At Vback = 0 V and 300 mK the bulk conductance is comparable to the Hall-bar conductance (C-03, D-03).

At Vback = +8 to +10 V, where the bulk is more resistive, the Hall bar still reads about 0.8-1.2 MΩ (Fig. 4b); the Corbino axis there cannot resolve conductances of about 1 µS (Fig. 3c), and no field data are given at those settings.

**Literature.** Edge conduction occurs in the trivial regime of InAs/GaSb [C-006] (Ref. [9]), so an edge-like resistance does not by itself identify a topological phase. Helical-edge-consistent plateaus have also persisted in large fields [C-001], so field response is not a simple test. The cited strained-layer studies combine insulating bulk, quantized or short-device plateaus and in-plane and perpendicular fields [C-002] [C-003].

**Alternatives.** (1) Residual bulk conduction with field-induced localization; (2) trivial edge channels; (3) a trivial or weakly inverted gap. None is excluded by a measurement.

**Standard practice.** A time-reversal-protected QSHI claim normally needs inverted bands shown, bulk shunted, and edge transport near h/2e² or scaling with length (P-8, P-10, P-11, P-14, P-17).

**Strongest reading.** The samples show a gap-like resistance peak that a perpendicular field raises strongly; the data are compatible with a QSHI but do not show one.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: pp. 7-10, Figs. 3, 4; C-002; C-006
- **Would settle it:** Short-device and length-series Hall and non-local measurements with bulk conductance negligible, plus in-plane-field evidence of inversion.
- **Summary:** Neither edge-dominated transport nor inversion is demonstrated.

### E-05: Agreement with BHZ Z2 prediction

**Claim (verbatim).** "This behavior is in agreement with the Z2 topological property predicted by the Bernevig-Hughes-Zhang (BHZ) model, confirming the preservation of topologically protected edge transport" (Abstract)

**Internal evidence.** No BHZ calculation, and no predicted size or form of the field dependence, is given.

**Literature.** The Z2 classification says protection is lost when time reversal is broken; it does not predict a size of magnetoresistance. [C-001] reports plateaus surviving in field in InAs/GaSb, and [C-002] a 41 % rise, so outcomes differ widely.

**Alternatives.** Bulk localization in B⊥ produces positive magnetoresistance in a trivial or topological insulator alike.

**Standard practice.** A confirmation needs a prediction that the alternatives do not share (P-8, P-11).

**Strongest reading.** A positive magnetoresistance is not in conflict with a helical edge.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract, p. 9; C-001; C-002
- **Would settle it:** A quantitative edge-magnetoresistance prediction tested on edge transport isolated from the bulk.
- **Summary:** Compatibility in sign is not confirmation of topological protection.

### E-06: Possible edge gap opening

**Claim (verbatim).** "magnetoresistance for perpendicular magnetic fields shows significant enhancement, potentially indicating gap opening under broken TRS" (p. 3)

**Internal evidence.** Rests on E-03; the wording is hedged.

**Literature.** [C-003] discusses gap opening and disorder localization as possible causes.

**Alternatives.** Bulk localization explains the same rise without an edge gap.

**Standard practice.** A gap is shown by activated temperature or bias dependence (P-17).

**Strongest reading.** Gap opening is one hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 4c; C-003
- **Would settle it:** Temperature dependence of the edge resistance in field with the bulk shunted.
- **Summary:** Offered as a possibility; no test of it is made.

### E-07: Avenues and applications

**Check.** An outlook statement that depends on E-04 and names no testable application.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V
- **Would settle it:** Name the measurement or device the system enables once E-04 is established.
- **Summary:** Too general to test until the topological phase is shown.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03, E-04
- Registry changes made in this phase: none
