# Phase 3: Group D, Temporal stability

### D-01: SiO2 gives better temporal stability

**Claim (verbatim).** "These population differences give rise to better temporal stability of transmons that incorporate SiO2 -based junctions." (Abstract)

**Internal evidence.** The causal step joins TLS data from five flux qubits to Q statistics of twelve other qubits against 51 from [8]. The paper does not say that any qubit has both. The capacitor cleaning here (KOH, HF, 250 C anneal) is not that of the comparator, and junction liftoff differs.

**Literature.** The preprint of [8] uses BOE and Remover PG liftoff, without the KOH or anneal steps, and most of its 45 tabulated qubits (29) have HV-deposited junctions [C-001]; the present SiO2 junctions are all UHV. The same preprint reports no significant difference between HV and UHV devices in the span of T2E fluctuations, which weakens this confound without removing it for low-Q T1 excursions.

**Alternatives.** (1) Junction vacuum, capacitor processing and air exposure: not excluded. (2) ED Fig. 12 shows 14 reduced-AlOx qubits with almost the same pooled CDF as SiO2, so the narrow tail does not require SiO2. That set has about 1.5 times more weight than SiO2 between Q of 4e6 and 1e7 (SI p.26) and is described as not air-stable.

**Standard practice.** Contemporaneous Al2O3 controls with identical processing and exposure (P-4).

**Strongest reading.** The twelve SiO2-junction qubits show fewer low-Q excursions than the 51-qubit historical Al2O3 set.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; paper: ED Fig. 12; C-001
- **Would settle it:** Interleaved SiO2 and Al2O3 chips with identical capacitor processing and exposure time, at least 24 h of T1 each.
- **Summary:** Narrower Q distributions are seen, but the comparator is a historical set with mostly HV junctions, and AlOx qubits with limited air exposure nearly match SiO2 in the low-Q tail.

### D-02: Tight T1 clustering of Q1

**Check.** Most points lie between 2 and 3 ms. It is the best qubit, stated as representative (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Fig. 4a shows it.

### D-03: Narrower normalised spread

**Check.** Supported as a description of the two data sets; no uncertainty is given, and [8] preprint quotes 36 % for its 45 qubits [C-001]. Attribution to SiO2 is D-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI p.26; C-001
- **Summary:** Mean IQR/mean of 23 % against 32 % for the two sets.

### D-04: Floor in low-Q tail

**Check.** Read from a 300 dpi crop. Pooling weights qubits by number of traces.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Fig. 4b agrees: blue CDF near 0.025 at 3e6, purple ends at 3e6.

### D-05: Al2O3 causes the low-Q tail

**Claim (verbatim).** "The long tail distribution of low quality factors is also suppressed, indicating that the Al2 O3 is indeed responsible for the low Q (< 3 × 106 ) excursions." (SI p.26)

**Internal evidence.** Oxide on the leads differs by an estimated 3 vs 2 nm; the two sets are taken from different works ([8] and [11]), and what else matched is not stated. SiO2 qubits, with the barrier also changed, give nearly the same tail.

**Literature.** [11] is a manuscript in preparation and could not be read.

**Alternatives.** Junction vacuum, processing and packaging history, sample size (14 vs 51).

**Standard practice.** Age one device set and remeasure (P-5).

**Strongest reading.** Sets with less air-grown oxide on the leads show fewer low-Q excursions than the historical set.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 12
- **Would settle it:** The same qubits measured before and after air exposure.
- **Summary:** The reduced-oxide set differs from the historical set in more than oxide thickness, and its data source is unpublished.

### D-06: Tails may limit logical error rates

**Claim (verbatim).** "Such tails may be responsible for the dominant errors that affect logical error rates in large scale processors, including correlated errors that limit stability [6]." (p.3; also p.1)

**Internal evidence.** No data in the paper concern logical errors.

**Literature.** [6] names TLS coupling among potential sources, then identifies residual |3> population as the dominant time-correlated error [C-008].

**Alternatives.** TLS can cause correlated errors in principle; [6] does not show it.

**Standard practice.** Cite a study that traces logical errors to T1 excursions.

**Strongest reading.** TLS coupling is a candidate source of correlated errors.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008
- **Would settle it:** A source that links T1 tails to logical error.
- **Summary:** The cited experiment finds leakage to the third excited state, not T1 tails, as its dominant time-correlated error.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
