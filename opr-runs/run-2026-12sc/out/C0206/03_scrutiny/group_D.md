# Phase 3: Group D, Superconducting quantum point contacts

### D-01: SQPC normal-state plateaus

**Check.** Both traces show several steps, at about 1.0, 1.9, 2.8 and 3.7 G0 without series subtraction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Steps are clear in both devices.

### D-02: Supercurrent step heights

**Claim (verbatim).** "shows particularly pronounced switching-current plateaus with a characteristic step height of approximately 2.5 nA" (p. 6, Fig. 4a)

**Internal evidence.** Read from Fig. 4a, Isw on successive G plateaus is about 2.2, 6, 9–10 and 13 nA: the first step is about 2.2 nA, later ones 3–4 nA. The 150 nm device (quoted 1.3 nA) likewise has a first level near 1.2 nA and later steps of 2–3 nA. The later levels carry overshoot peaks rather than flat plateaus.

**Literature.** None needed.

**Alternatives.** The authors may define the step from the first mode only; this is not said.

**Standard practice.** State which steps and how measured. (P-9)

**Strongest reading.** The first mode carries about 2.2–2.5 nA (80 nm) and about 1.2–1.3 nA (150 nm); later increments are larger.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, b
- **Would settle it:** Isw increment per mode tabulated for both devices.
- **Summary:** 2.5 nA is the first step; later steps in Fig. 4a are about 3–4 nA.

### D-03: Steps track mode openings

**Check.** In Fig. 4a the Isw rises coincide with the G rises to within about 0.02 V, the normal-state trace being measured at 50 mT. The match is clear for the first two modes and looser above.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Rises in Isw and G coincide within about 0.02 V.

### D-04: Quantized supercurrent shows contact quality

**Claim (verbatim).** "In superconducting quantum point contacts, the high contact quality is further manifested by quantized supercurrent." (Abstract)

**Internal evidence.** Step-like Isw following the normal-state modes is seen (D-03). Steps are non-flat, about 3–6% of eΔ/ħ ≈ 45 nA, and unequal; the paper attributes the suppression to finite length and premature switching, so their size does not measure the contact. Fig. 4b's features match Fig. S9c, 'after bulb illumination' in a second cooldown; before illumination (S9a, b) the low-mode region is dominated by sharp Isw peaks. The main text and Fig. 4 caption do not say this.

**Literature.** Hendrickx et al. reported supercurrent discretization in Al-contacted planar Ge with T = 0.6–0.7 [C-005], so step-like Isw does not by itself indicate near-unity contacts.

**Alternatives.** Resonances or charging in the constriction produce Isw peaks (S9a); the choice of cooldown affects how step-like the trace looks.

**Standard practice.** Disclose the illumination history and show the unilluminated trace beside it (P-12). (P-5, P-8, P-12, P-15)

**Strongest reading.** In the 80 nm device, and in the 150 nm device after illumination, Isw increases in steps that follow the normal-state mode openings; this is not quantization in a universal unit and does not measure interface quality.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: Fig. S9; C-005
- **Would settle it:** Both devices' traces for every cooldown with illumination history stated, and an independent Ic estimate.
- **Summary:** Step-like Isw tracks modes, but is uneven, small, partly shown after illumination, and seen before with lower transparency.

### D-05: Plateaus within a few percent

**Check.** First and second plateaus are within 1–5%; the third and fourth read about 2.75–2.8 and 3.7 G0 in Fig. 4a (±0.05), 7–8% low.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Plateau values listed.
- **Summary:** True for the first two plateaus; higher ones are 7–8% low.

### D-06: Interface excluded as cause

**Claim (verbatim).** "The interface can be excluded here: the excess current at full accumulation gives an OTBK transparency close to unity (see Table S1)" (p. 6)

**Internal evidence.** The Fig. 4 devices have T = 0.91 and 0.94, among the lower values of the short junctions, measured at full accumulation and not in the depleted, few-mode regime; the SM argues the density near contacts differs. A 6–9% barrier cannot explain a 20-fold step suppression, so the interface is not the main cause.

**Literature.** None needed.

**Alternatives.** Interface or contact-region effects that differ at low density.

**Standard practice.** An estimate of the factor each cause contributes. (P-5)

**Strongest reading.** At full accumulation the interface is good enough that it cannot be the main cause of the suppression.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1
- **Would settle it:** Transparency per mode from the superconducting plateaus of the same SQPCs.
- **Summary:** Not the dominant cause, but T = 0.91–0.94 at another gate state does not exclude any contribution.

### D-07: Length and premature switching

**Check.** EJ for 2.5 nA is kB × 60 mK, of order the 70 mK base, so switching below Ic is expected; L/ξ0 ≥ 1.6. The claim is worded as a partial, possible explanation. Ref. 67 was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Summary:** The scale estimates recompute and the wording is appropriately limited.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
