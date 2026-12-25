# Group B: Polarization

### B-01: Negligible ohmic leakage

**Check.** At the standard ramp rate the U and D plateaus in Fig. 4 are flat to within the noise (about ±0.5 µA on 6.5 µA, read) over a 1.6 kV ramp, so any ohmic component is below that level.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Flat reference plateaus bound the ohmic current well below the capacitive one.

### B-02: Spontaneous polarization

**Claim (verbatim).** "We obtain a spontaneous polarization of (0.72 ± 0.02) C/m2 , consistent with bulk values" (Abstract; p.11; Conclusion)

**Internal evidence.** 0.43 ± 0.01 nC (p.10) divided by 2 × 495 µm × 600 nm = 5.94×10^-10 m^2 gives 0.724 C/m^2. The ±0.02 matches the charge uncertainty alone (±2.3 %). Film thickness and electrode length are nominal values with no stated uncertainty, and full-depth switching is assumed (supported by SHM, see B-04).

**Literature.** Refs. 121 and 122 [C-007, C-008] give bulk values; the second is a cell-adhesion study that quotes about 78 µC/cm^2 as background. The paper's own bulk crystal gave about 0.76 C/m^2.

**Alternatives.** A thickness error or a partly switched depth with compensating extra lateral area would shift the value; the agreement with bulk makes a large error unlikely.

**Standard practice.** P-3: a combined uncertainty should include thickness, length and centring. This is a caveat, not a change of conclusion.

**Strongest reading.** P_S computed with nominal dimensions is 0.72 C/m^2 and agrees with bulk values at the few-percent level.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p.10, p.11; C-007
- **Summary:** The value recomputes and agrees with bulk; the quoted ±0.02 leaves out the area uncertainty.

### B-03: P_S as evidence against Li out-diffusion

**Claim (verbatim).** "This indicates that the ferroelectric order is preserved in the thin film and gives no indication of a reduced polarization, e.g., due to Li out-diffusion." (Sec. V, p.19)

**Internal evidence.** The argument is that P_S equals the bulk value, so there is no sign of a reduced polarization from out-diffusion.

**Literature.** The abstract of ref. 121 [C-007], which the paper cites for P_S, states that spontaneous polarization is insensitive to nonstoichiometric composition.

**Alternatives.** A film with a changed Li content would give essentially the same P_S, so the measurement cannot discriminate.

**Standard practice.** P-6: a test needs a quantity sensitive to stoichiometry (composition analysis, Raman linewidth, coercive or internal field).

**Strongest reading.** The film is ferroelectric with a bulk-like switchable polarization; this says nothing about Li content.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; paper: p.19
- **Would settle it:** Composition or Raman measurement of the film, before and after processing.
- **Summary:** P_S barely depends on stoichiometry, so it cannot test for out-diffusion.

### B-04: SHM shows full-depth inversion in the gap

**Claim (verbatim).** "The central region between the fingers shows the same intensity as before poling and no substructure. This clearly indicates a fully inverted domain that extends through the entire film thickness" (p.14, Fig. 6d)

**Internal evidence.** The central gap in Fig. 6d is featureless and at about the level of Fig. 6a; wall-like signatures appear near both electrodes. The images carry no intensity scale or line profile.

**Literature.** Ref. 67 [C-002] shows that SHM distinguishes partly from fully depth-inverted x-cut films.

**Alternatives.** An unswitched film has the same intensity as a fully inverted one, as the paper itself says (p.10). Inversion is therefore inferred from the walls near the electrodes together with the transferred charge.

**Standard practice.** P-19: a normalised line profile across an inverted/uninverted boundary would be expected.

**Strongest reading.** The images, together with the charge, are consistent with full-depth inversion across the gap in the field of view.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a, d, p.10, p.14; C-002
- **Would settle it:** Normalised intensity profiles, or etching or PFM on a cross-section.
- **Summary:** Unchanged intensity alone cannot show inversion; walls and charge carry the inference.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
