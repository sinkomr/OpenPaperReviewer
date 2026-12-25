# Phase 3: Group E, Domain mechanism and models

### E-01: Stress steps indicate domains

**Claim (verbatim).** "This interpretation is supported by the discrete, step-like features that were observed in our strontium titanate stress measurements which resemble sizeable domains suddenly reorienting" (p. 11, Fig. S1)

**Internal evidence.** Fig. S1 shows one trace with features of about 1–3 MPa near contact. No statistics over runs, no size estimate, no correlation with susceptibility jumps. Fig. 3 and S1 Ti traces are smoother but from a different pillar and load range.

**Literature.** Domain reorientation under [001] stress is established [C-007]; that does not identify these steps.

**Alternatives.** Stick-slip of a tilted contact, asperity crushing on the FIB-cut top, or capacitance noise.

**Standard practice.** Imaging or diffraction of domains, or repeatable steps tied to a strain measure (P-12). Checklist: P-9, P-12, P-18.

**Strongest reading.** The STO stress trace is irregular near contact and the Ti trace is not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; p. 11
- **Would settle it:** Polarized-light or SQUID imaging of domains, or repeated ramps showing reproducible steps.
- **Summary:** One zoomed trace with small irregular steps does not identify domain motion.

### E-02: Origin is a 90° reorientation

**Claim (verbatim).** "We propose that the reentrant superconductivity in the compressed SrTiO3 micropillar originates from of a 90-degree structural domain reorientation." (p. 11; Abstract; summary)

**Internal evidence.** Nothing measures the domain state. The pillar's crystal direction is not stated, so it is unknown whether any tetragonal axis lies along it. Ramps at eight temperatures show the same sequence, which requires the domains to return fully on each unloading; this is neither shown nor discussed. The paper words it as a proposal, and as such it is a reasonable candidate.

**Literature.** Under [001] compression only [100] and [010] domains remain at 2 K [C-007], so reorientation is expected if the axis is ⟨100⟩ and starts along c. The micropillar study cited is on BaTiO3 [C-014].

**Alternatives.** Heating, contact geometry, or bulk-type non-monotonic strain response [C-001].

**Standard practice.** Independent domain determination (P-12, P-23). Checklist: P-9, P-11, P-12, P-23.

**Strongest reading.** A 90° reorientation is a possible contributor if the pillar axis is a cube axis; the data do not show that it happens or causes the signal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 11; Fig. S1; C-007
- **Would settle it:** State the pillar orientation and image the domains, or compare pillars cut along [100] and [111].
- **Summary:** Only a candidate explanation is supported; no domain measurement or pillar orientation.

### E-03: Initial single domain

**Claim (verbatim).** "Under a 90-degree domain reorientation, the pillar would have an initial zero-stress state that is dominated by a single domain that has the tetragonal c-axis parallel to the pillar axis" (p. 11; p. 13 (monodomain if small))

**Internal evidence.** The text states what the hypothesis requires and Fig. 4b draws it. No orientation or domain measurement is given.

**Literature.** [C-002] says long bars are shaped to favour c along the long side, citing [65], so shape could favour it in a suitably oriented bar. The original [65] was not opened [C-008]; a size criterion alone is not established here.

**Alternatives.** Multidomain or a perpendicular c-axis at zero load.

**Standard practice.** Orientation and domain characterization (P-23). Checklist: P-23.

**Strongest reading.** Elongated shape may favour c along the axis for suitable orientation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-002
- **Would settle it:** Domain imaging of the unloaded pillar.
- **Summary:** The assumed starting domain state is not established for this pillar.

### E-04: Stress aligns c perpendicular

**Check.** [C-007] confirms that only [100] and [010] domains occur under [001] stress at 2 K. The stress magnitude is not in the abstract.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The opened abstract confirms perpendicular alignment under [001] stress.

### E-05: Sign of strain after reorientation

**Check.** For c perpendicular to a compressed axis, ε_c = +ν σ/E ≈ 0.24×100 MPa/100 GPa = 2.4×10⁻⁴ at the maximum load. This is the only elastic c-strain; rotating a domain does not itself strain its c-axis. Fig. 4b's 'elongation' is this Poisson term.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A transverse c-axis is stretched by the Poisson effect.

### E-06: Models predict c-compression lowers Tc

**Claim (verbatim).** "these models predict that c-axis compressive strain will stiffen the ferroelectric TO phonon mode, tune the material away from the ferroelectric QCP, and reduce the superconducting coupling constant [4,11]" (p. 11)

**Internal evidence.** Both are cited for the statement.

**Literature.** [C-003] predicts Tc changes linearly with strain and can fall under uniaxial compression depending on coupling constants. The arXiv text of [4] [C-004] treats doping and isotope substitution and no strain.

**Alternatives.** Not applicable.

**Standard practice.** Cite the strain work only. Checklist: P-24.

**Strongest reading.** One soft-mode strain model supports it for some couplings.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; C-004
- **Would settle it:** Drop [4] here or cite the passage meant.
- **Summary:** Reference [11] treats strain; reference [4] does not.

### E-07: Support for soft-mode models

**Claim (verbatim).** "Overall, the susceptibility behavior strongly supports quantum critical ferroelectric models of superconductivity in SrTiO3 when considering domain mechanics." (p. 11; summary)

**Internal evidence.** The support is a sign match: down while c is compressed, up once c is taken to be stretched. Both assignments assume E-02 and E-03. No strain-resolved Tc and no quantitative comparison is made.

**Literature.** Soft-mode estimates give about 24 mK at 5 MPa (see C-02) against the 130 mK claimed; [C-001] reads a non-monotonic compressive Tc in bulk crystals in the same framework without reorientation.

**Alternatives.** Any mechanism that removes then restores signal gives the same sign pattern.

**Standard practice.** Quantitative Tc against measured strain, compared with a model (P-24). Checklist: P-11, P-14, P-24.

**Strongest reading.** If the domain hypothesis holds, the signs are compatible with soft-mode models.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 11; C-001; C-003
- **Would settle it:** Tc against directly measured strain in a pillar of known orientation and domain state.
- **Summary:** Only a conditional sign match; domains unobserved and suppression size unmatched.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
