# Group A: premise and model

### A-01: transverse spins and determinism

**Check.** Standard symmetry result; the mirror argument under C-08 gives it for a uniform current with no in-plane field. Qualifications (very short precessional pulses) do not give polarity-selected switching.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from mirror symmetry.

### A-02: what the cited gradient experiments are

**Claim (verbatim).** "Some early experiments suggested partial switching of PMA normal metal/ferromagnet (NM/FM) heterostructures by a current flow (Fig. 1(c)) in the presence of a longitudinal gradient in the width [14], the NM thickness, the insertion layer thickness [15], or the NM composition [16]" (Introduction, p. 1)

**Internal evidence.** Asserted by citation.

**Literature.** The abstract of [14] (C-001) describes a wedged bottom Pt electrode, that is a Pt thickness gradient, not a width gradient. [15] (C-002) and [16] (C-003) use W thickness and Cu-Pt composition wedges, matching the gradients they are cited for. All three call the switching deterministic; [14] gives nearly 90% of domains, so the paper’s word “partial” is not contradicted. The verdict rests on the width attribution alone.

**Alternatives.** “Wedged” is read here as a thickness wedge, the usual meaning; the full text of [14] might show a width taper or a width-graded device; the abstract describes only the wedge and the full text was not open.

**Standard practice.** Prior work should be described by the structure and result it reports (P-9).

**Strongest reading.** Earlier experiments reported field-free switching with longitudinal thickness or composition gradients.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001 (abstract); C-002; C-003
- **Would settle it:** The full text of [14].
- **Summary:** [14] is described in its abstract as a Pt thickness wedge, not a width gradient.

### A-03: no earlier modelling

**Check.** Negative existence statement. Two web searches in this run found no earlier micromagnetic study of a longitudinal current-density gradient; full texts of [14]-[16] were not open, so whether they contain modelling is unknown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 1
- **Would settle it:** A literature search including the full texts of [14]-[16].
- **Summary:** Novelty cannot be established from the material opened.

### A-04: can the charge-current gradient be isolated

**Claim (verbatim).** "Even the role of the charge current gradient is not experimentally verifiable since a longitudinal composition or thickness gradient may vary the current density as well as many other critical thickness/composition-sensitive parameters" (Introduction, p. 1)

**Internal evidence.** Argument only. It holds for thickness and composition wedges, which change material parameters with position.

**Literature.** No outside source needed.

**Alternatives.** A width gradient changes the current density without changing the film parameters; the paper itself uses one (Fig. 5) as its test.

**Standard practice.** Confound arguments should cover all the geometries discussed (P-4).

**Strongest reading.** For thickness and composition gradients the current-density gradient cannot be varied alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 1 and Fig. 5(a)
- **Would settle it:** Restrict the sentence to thickness and composition wedges.
- **Summary:** A width gradient isolates the current gradient, as the paper’s own device does.

### A-05: damping-like efficiency 0.2

**Check.** Ordinary value for a strong spin Hall metal; [24] was not opened. Used as a fixed input.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Routine parameter.

### A-06: how the transverse field is modelled

**Claim (verbatim).** "we simulate a NM/FM bilayer by taking into account the damping-like torque associated with the spin current and the effective transverse field from the current-induced Oersted field and the fieldlike torque." (Micromagnetic model, p. 1; Fig. 1(d))

**Internal evidence.** Fig. 4 uses Hy,0 = 10 mT and ∇H = 0.1 mT/nm for every Jc,0 and ∇J, including Jc,0 = 0 and ∇J = 0 columns. The Oersted field and field-like torque are proportional to the local current, so Hy(x) should follow Jc(x), including its sign. With Jc,0 = 4e11 and ∇J = 2e19 the current runs from -6e11 to +14e11 A/m2 across the disc while Hy stays between +5 and +15 mT. Order of magnitude of the Oersted part, assuming a 5 nm metal layer: µ0 J t/2 = 1.3 mT at 4e11 A/m2 and µ0 ∇J t/2 = 0.063 mT/nm at 2e19 A/m3, so the chosen sizes are plausible at one operating point.

**Literature.** No outside source needed.

**Alternatives.** The fixed values may be meant as representative upper values; the paper does not say so.

**Standard practice.** State the field-like efficiency and layer thickness and scale the field with the current (P-13).

**Strongest reading.** The simulations include a damping-like torque and a prescribed, current-independent transverse field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4 caption, pp. 1, 4
- **Would settle it:** Rerun with Hy(x) = k Jc(x).
- **Summary:** The transverse field is prescribed independently of the current.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
