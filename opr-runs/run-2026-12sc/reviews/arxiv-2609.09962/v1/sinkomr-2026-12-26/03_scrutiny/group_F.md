# Group F: System-level claims and significance

### F-01: Co-realization in one cryostat

**Claim (verbatim).** "Here a compact unified quantum electrical platform is reported that enables the co-realization of quantum voltage and resistance within a single cryostat operating near 4 K" (Abstract)

**Internal evidence.** Schematic, cross-section and photograph (640 mm × 750 mm cryostat) and a comparison result for each standard.

**Literature.** A single-cryostat system with a QAHR instead of a graphene QHR exists [C-001]; the paper cites it.

**Alternatives.** None.

**Standard practice.** P-8.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. M1, M2; Tables 1, 2
- **Summary:** Hardware is shown and both standards are reported in operation in it.

### F-02: No degradation

**Claim (verbatim).** "The absence of measurable performance degradation during concurrent operation verifies effective suppression of multi-physics cross-coupling." (System-level validation, p. 5)

**Internal evidence.** Page 5 also reports that the PJVS bias margin falls from about 2.4 to about 1.4 mA compared with standalone operation, attributed to the modified thermal boundary. No standalone voltage or resistance comparison is shown for reference.

**Authors' reply.** 'Performance' means quantization accuracy and stability; the margin loss comes from the integrated thermal design, not from concurrent operation of the Hall device, is disclosed, and leaves enough margin (p. 5). Tables 1 and 2 show agreement within uncertainty. The reply holds for accuracy, not for operating margin.

**Literature.** None needed.

**Standard practice.** Paired standalone and integrated runs (P-5, P-16); a missing control is noted, not decisive.

**Strongest reading.** No degradation of accuracy is detected at the comparison uncertainties; the PJVS margin is smaller than standalone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Tables 1, 2
- **Would settle it:** Voltage, margin and resistance results with the other subsystem off and on.
- **Summary:** Holds for accuracy, not for operating margin, which the same page reports falling from 2.4 to 1.4 mA.

### F-03: Negligible cross-coupling

**Claim (verbatim).** "with negligible cross‑coupling" (Abstract)

**Internal evidence.** The phrase closes the sentence on 6 T and below 50 nT coexisting. For it: a field change of about 5 nT on energizing (p. 6), a voltage agreement under stated full integration (C-05), and a Hall resistance agreement measured with microwaves on (p. 6, D-03).

**Authors' reply to the objections.** The margin loss (p. 5) is put down to thermal regulation, not to the Hall subsystem's heat load, and the remaining margin is sufficient; its cause is not established (B-07). Microwave coupling into the Hall resistance is bounded by the comparison made with microwaves on. Missing off/on pairs are optional controls given these end-to-end tests.

**Literature.** Microwave leakage shifted results in a related system [C-001], which is why the bound from p. 6 matters.

**Alternatives.** Effects below about 2.6×10⁻⁹ (V) and 1.4×10⁻⁸ (R) cannot be seen.

**Strongest reading.** As written, for effects on the field environment and on accuracy at the stated uncertainties. It does not extend to PJVS operating margin.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 5-6; Tables 1, 2
- **Summary:** No coupling is detected in the field or in accuracy at the stated levels; the PJVS margin cost is judged under F-02.

### F-04: Synchronous volt, ohm, ampere

**Claim (verbatim).** "These results demonstrate that three basic electrical units can be synchronously realized with superior metrological consistency on a single integrated platform" (Abstract; title; Conclusion)

**Internal evidence.** The paper states simultaneous operation of the two standards, with magnet and microwaves on (pp. 4, 5), and the current loop uses array and Hall bar together (pp. 7, 11). The evaluations, however, use separate circuits: array against a reference PJVS, Hall bar in a CCC bridge against 100 Ω, and array (about 0.645 V) across the Hall bar. No timeline or concurrent data are shown. 'Superior' has no comparator, and no consistency number links the three (E-03).

**Authors' reply.** 'Synchronously' means both standards run together and the current follows from them at once. That is stated and physically reasonable. It does not show the validated uncertainties holding in one simultaneous realization, or any consistency among the three.

**Literature.** Ref. [100] reports a unified V-Ω-A system with a QAHR at higher uncertainty [C-001].

**Standard practice.** A timeline of one cooldown showing what ran together (P-8).

**Strongest reading.** One cryostat runs both standards together and can generate a current from them; voltage, resistance and current results were each obtained with it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4-7, 10-11
- **Would settle it:** A current closure result and a record of which evaluations ran under which concurrent conditions.
- **Summary:** Concurrent operation is stated, but no consistency among the three is quantified and the evaluations used separate circuits.

### F-05: Route to integration

**Check.** The claim is of a route, not of a fielded instrument; a single-cryocooler prototype with both standards supports that much.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. M1
- **Summary:** A compact working prototype supports a route, stated as such.

### F-06: Practical, scalable, transportable

**Check.** No transport, repeated cooldown, unattended operation or larger array is reported. The photograph shows a cryostat with two instrument cabinets.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. M1; p. 8
- **Would settle it:** Results after transport and re-cooldown.
- **Summary:** Co-location is shown; scalability and transportability are not tested.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
