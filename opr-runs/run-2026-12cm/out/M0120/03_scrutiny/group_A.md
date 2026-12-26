# Group A: model, implementation and reconstruction

### A-01: circuit realization

**Internal evidence.** Fig. 2 gives connectivity and modules; measured spectra follow theory at six parameter points (Figs. 3b–d, 4b–d). The connectivity in Fig. 2(b) is consistent with Eq. (1) on the entries checked. The board in Fig. 2(d) carries the module count of 3 unit cells (6, 6, 6, 3), so L = 15 and 21 would need several boards; the text does not say this.

**Literature.** Topolectrical circuits for such lattices are an established platform; the cited list [73]–[78] was not opened.

**Alternatives.** Emulation of the data without a circuit is not testable from what is shown.

**Standard practice.** Component values, tolerances and grounding are deferred to the missing supplement (P-3).

**Strongest reading.** A circuit realization whose dynamics reproduce the model at the sampled points.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3, 4
- **Summary:** Connectivity and measured spectra match the model; board assembly and parameters are not documented.

### A-02: phases at t3 = 0

**Check.** Recomputed the windings of q± at γ/t2 = 0.5: W = (w+ − w−)/2 = 1, 1/2, 0 at t1/t2 = 1/3, 2/3, 2, with exceptional lines t1 = t2 ± γ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 3(a)
- **Summary:** Winding numbers follow from Eq. (1).

### A-03: four phases of the extended model

**Check.** Recomputed W = 1/2, 3/2, 2 at t3/t2 = 0.5, 1, 1.5; the boundaries t3 = 2/3 ± γ and t3 = 1/3 + γ follow from zeros of q± on the unit circle.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 4(a)
- **Summary:** Phase boundaries and windings follow from Eq. (1).

### A-04: uniform loss

**Check.** Adding −iκI commutes with H, so eigenvectors are unchanged and every eigenvalue shifts by −iκ. This presumes the loss is uniform, which is not measured in the main text.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Exact for a uniform loss.

### A-05: reconstruction from two excitations

**Internal evidence.** With translation invariance, two columns of U fix all others, and Eq. (4) has the right sign: (i/T) Log U + iκI = H for U = exp[−i(H − iκI)T].

**Alternatives.** Component spread breaks the symmetry; the reconstruction imposes it, so it cannot reveal such breaking (P-12). The principal logarithm needs |Re E| T < π (P-11). From my computed max |Re E|/t2 of about 3.0 this requires t2 below about 2.2 × 10³ s⁻¹, or C0 above about 0.9 µF with R2 = 500 Ω. C0 is not given, so this cannot be checked; the agreement of the spectra argues it was met.

**Standard practice.** Raw traces and κ are in the missing supplement.

**Strongest reading.** The translation-averaged H(k) follows from the two excitations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, Eq. (4)
- **Summary:** Valid under the stated symmetry assumption, which is not tested.

### A-06: supplement

**Check.** No supplement or ancillary file is available, so the procedure and voltage data cannot be read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3
- **Would settle it:** posting the Supplemental Material with raw voltage traces.
- **Summary:** The referenced supplement is not available.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
