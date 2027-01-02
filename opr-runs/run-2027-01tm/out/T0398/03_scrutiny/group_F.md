# Phase 3, Group F: Interpretation and topology

### F-01: Reduced Udd is not due to hybridization

**Claim (verbatim).** "The weaker T eg in CoTe2 compared to CoO rules out T eg as a cause of Udd reduction." (conclusions; the abstract says the same in other words)

**Internal evidence.** Only the fitted Teg values are compared.

**Literature.** No source was read for this; ref 12 of the paper was not opened.

**Alternatives.** Screening grows with ligand–metal charge mixing, which depends on T relative to Δ and on ligand bandwidth: the fit moves 1.14 electrons to Co in CoTe2 against 0.21 in CoO (Tables IV, V). Screening by metallic Te states at EF is another route.

**Standard practice.** A calculation of the screened U (for example constrained RPA) with and without Co–Te mixing would test this (P-8).

**Strongest reading.** CoTe2 has a smaller bare Co–ligand hopping than CoO, so a larger hopping integral is not why Udd is lower.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Tables IV, V
- **Would settle it:** A first-principles screened-U calculation resolving the screening channels.
- **Summary:** A smaller hopping integral does not exclude screening by covalency, which the fit makes far larger in CoTe2.

### F-02: Reduction due to anion polarizability

**Claim (verbatim).** "The microscopic origin of the reduction of Udd is the polarizability of the anions, which is larger for Te than oxygen anions since the polarizability is roughly proportional to the anion size64 ." (§III.F)

**Internal evidence.** asserted, citing ref 64 (not read)

**Literature.** Ref 64 (the same work as ref 10) was not read.

**Alternatives.** Metallic screening from states at EF; covalent screening; analysis differences (C-05).

**Standard practice.** Estimate or compute the contributions (P-8).

**Strongest reading.** Anion polarizability plausibly contributes to a lower Udd in tellurides.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §III.F
- **Would settle it:** Screened-U calculation, or U across an oxide–telluride series including insulators.
- **Summary:** Asserted; metallic screening, absent in insulating CoO, is not considered.

### F-03: Udd > |Δ| and p→p lowest excitations

**Claim (verbatim).** "it results in an appropriate value of Udd >|∆e f f |. This condition allows Te p-band states to exhibit an effective negative-∆ with E F positioned within the Te-p band states" (§III.G; Fig. 12c)

**Internal evidence.** Udd = 3.0 (±0.5 in Fig. 7b) against |Δ| = 2.0 (no range) or |Δeff| ≈ 2.25 (the paper gives no Δeff value; this is Δ − ΔC). Fig. 12 is schematic.

**Literature.** Ref 21 finds mainly Te 5p character at the near-EF crossings [C-001].

**Alternatives.** |Δ| ≥ Udd within the parameter uncertainty; a metal from broad overlapping bands regardless of the inequality.

**Standard practice.** Propagate uncertainties into the inequality (P-15).

**Strongest reading.** CoTe2 is a metal with Te p states at EF, and the fitted values are consistent with a p-type metal picture.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b, Table IV; C-001
- **Would settle it:** Joint uncertainty on Udd and Δeff.
- **Summary:** Te p states at EF rest on ARPES; the inequality has a margin of about 1 eV on values without uncertainties.

### F-04: Topological metal only because Udd > |Δ|

**Claim (verbatim).** "Yet, only because Udd>|Δ|, CoTe2 becomes a topological metal with p→p type lowest energy excitations." (abstract; conclusions)

**Internal evidence.** Argued only with the schematic Fig. 12. The cluster model has one Co ion and no momentum, so it has no bands to invert.

**Literature.** Ref 21 (preprint) mentions GGA calculations with and without Hubbard U in its methods but reports no effect of U on the inversion; it explains the type-II Dirac crossing and the inversions through Te 5p bonding/antibonding splitting, trigonal crystal field, spin-orbit coupling and dispersion along Γ–A [C-001]; it gives no role to Udd or Δ.

**Alternatives.** The inversion exists for any Udd and Δ that leave the Te p bands near EF.

**Standard practice.** Band calculations that vary the correlation or the d-level position and follow the inversion (P-11, P-21).

**Strongest reading.** CoTe2 is a topological metal (ref 21) and has the fitted parameters; no causal link between them is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 12, §III.G; C-001
- **Would settle it:** DFT+U or DFT+DMFT for CoTe2 showing the inversion disappear when Udd falls below |Δ|.
- **Summary:** No calculation or measurement connects the inequality to the band topology, which the cited work derives from Te p hopping, crystal field and spin-orbit coupling.

### F-05: Too small or too large Udd would change the class

**Claim (verbatim).** "If Udd was too small, CoTe2 would have become a d-band Mott-Hubbard system in the ZSA picture, as shown schematically in Fig. 12(a). In contrast, if Udd was too large, CoTe2 would likely become a positive-∆ material like CoO" (§III.G)

**Internal evidence.** The Fig. 12 caption defines a Mott-Hubbard insulator by Udd < Δ, with a Mott-Hubbard metal on further reduction of Udd; Udd < Δ cannot hold with Δ = −2 eV unless Δ also changes. In Fig. 9, at fixed Δ = −2 eV, the Udd = 2–6 eV curves all stay in region A (dn 7.95–8.26). The paper gives no relation by which Udd would move Δ. It words the statement as a schematic counterfactual (“would likely”, §III.G).

**Literature.** ZSA definitions as stated in the paper §I.

**Alternatives.** A physical change that moves Udd and Δ together could give either outcome; it is not modelled.

**Standard practice.** Not applicable.

**Strongest reading.** With Δ fixed at −2 eV, changing Udd changes dn modestly and does not change the sign of Δ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §III.G, Fig. 9, Fig. 12 and caption
- **Would settle it:** State which parameter is meant to change, and show it.
- **Summary:** A hypothetical with no stated link between Udd and Δ: at the fitted Δ, Fig. 9 keeps CoTe2 negative-Δ up to Udd = 6 eV. The conclusions do not use it.

### F-06: The nexus is required for topological behaviour

**Claim (verbatim).** "The study reveals the nexus between negative-∆ and reduced Udd required for setting up the electronic structure framework for achieving topological behavior via band inversion" (abstract)

**Internal evidence.** Same evidence as F-04.

**Literature.** Ref 21’s account of the inversion does not involve Udd or Δ [C-001].

**Alternatives.** Band inversion from Te p physics alone.

**Standard practice.** A necessity claim needs a counter-case (P-7, P-11).

**Strongest reading.** In CoTe2, negative-Δ-like parameters and reported Te p band inversion coexist.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-04
- **Basis:** paper: §III.G, conclusions; C-001
- **Would settle it:** As for F-04.
- **Summary:** Necessity is not tested: no case is shown where the condition fails and the inversion is lost.

## Group F summary

- Verdicts: 0 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
