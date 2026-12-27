# Group A: Sample, excitation and controls

### A-01: Sample

**Check.** The wafer is described by type, orientation, resistivity and thickness (p. 1). The resistivity is a specification, not a measurement by the authors; the dark trace in Fig. 1a (no THG without pump) is a consistent check. Wafer finish, surface treatment, which face is pumped and the doping type are not given, which matters for the surface and trapped-carrier question (D-07) but not for the description's accuracy. Standard for this kind of work (P-5, P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard wafer description; resistivity is a stated specification, consistent with the dark null.

### A-02: No THG without pump

**Check.** Fig. 1a (bottom trace) shows no third-harmonic oscillation above the noise without pump; Fig. 3a (0.2 uJ/cm2) shows the threshold at which signal appears. This shows that the dark free-carrier density is below the sensitivity of the THG measurement, which is what "high purity" is used for here (doped Si radiates THG when THz-driven, without optical pump [24-26]; the abstracts of those papers, read in Phase 7, report THG from THz-pumped Si:B, C-010 to C-012). No numerical sensitivity bound (a density) is given (P-6).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Flat no-pump trace in Fig. 1a; it shows a low dark carrier density, not a chemical purity.

### A-03: 1.55 eV cannot excite the direct gap

**Check.** 2 x 1.55 eV = 3.1 eV, below 3.43 eV, so neither one-photon nor two-photon absorption reaches the direct gap; the indirect gap (about 1.12 eV) is excited by phonon-assisted absorption, as the paper says. Arithmetic checked (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 3.1 eV is below 3.43 eV; the claim is an energy count.

### A-04: Third order is the lowest nonzero order

**Check.** For a bulk centrosymmetric crystal under a uniform field, even-order responses vanish; third order is then lowest. This is standard. (It does not apply to the plasma component's linear dependence on the drive, which B-06 treats separately.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard inversion-symmetry argument for bulk Si.

### A-05: No excitonic SHG

**Check.** No SHG trace, spectrum or detection limit is shown or described (which filter, which noise). The statement is a null result asserted without evidence (P-6, P-9).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** an SHG trace and spectrum under the same pump and drive conditions, with its noise level compared with the THG signal.
- **Summary:** An asserted null with no data or detection limit; probably true for bulk Si but not shown.

### A-06: SHG null excludes symmetry-breaking effects

**Check.** The inference needs A-05, which has no data. Further, symmetry-breaking effects (surface, field-induced) would first show up as SHG; surface or interface contributions to the third-harmonic signal itself are third order and are allowed in a centrosymmetric bulk, so an SHG null does not exclude them. "Excludes substantial nonlinear effects" is stronger than "consistent with the centrosymmetric structure". The surface question matters for the trapped-carrier explanation in D-07.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-05
- **Would settle it:** SHG data (A-05), and THG from a differently prepared surface (for example one face etched or passivated).
- **Summary:** The exclusion rests on an unreported null and does not reach surface contributions to THG.

### A-07: Non-parabolic bands are crucial for the emission

**Check.** Ref. [18] is a whole handbook volume (no chapter or page), not opened; no calculation is shown for Si. That Si bands are non-parabolic and that this gives a nonlinear current is a general point, but how crucial it is for the emission here is not shown. [18] could not be reached, so the claim as cited cannot be judged from an opened source (P-7).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** the specific data or calculation in [18] (or a calculation of the third-order current for Si bands) that the sentence rests on.
- **Summary:** The citation is a handbook volume that was not reachable; no calculation is shown.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02 (B-01), A-05 (A-06), A-07 (D-06)
- Registry changes made in this phase: none
