# Group B: Critical field and intrinsic origin

### B-01: Field suppression

**Check.** Fig. 1c shows the transition at 15.3 GPa moving monotonically to lower temperature up to 6 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Summary:** Fig. 1c shows a systematic shift with field.

### B-02: Upper critical field

**Claim (verbatim).** "The estimated upper critical field μ0Hc2(0) is 8.9 T at 15.3 GPa" (p. 3, Fig. 1d)

**Internal evidence.** Fig. 1d: data from 0 T at 3.2 K to 4.2 T at 1.9 K (t = 0.59). Check: (1 - t^2)/(1 + t^2) = 0.48 at t = 0.59, times 8.9 T = 4.3 T, matching. The initial slope is about 4.2 T / 1.3 K = 3.2 T/K.

**Literature.** Refs. 45, 46 are cited for the formula and were checked only as records.

**Alternatives.** The orbital-limit estimate of Werthamer-Helfand-Hohenberg (recalled, not checked in this run), Hc2(0) = 0.69 Tc |dHc2/dT|, gives 0.69 x 3.2 K x 3.2 T/K = 7.1 T.

**Standard practice.** A second extrapolation model and an uncertainty are expected (P-10).

**Strongest reading.** The data indicate Hc2(0) of roughly 7-9 T, depending on the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** Measurements below 1.8 K and a fit comparison.
- **Summary:** The value depends on the empirical fit form; data stop at 4.2 T.

### B-03: Pauli limit

**Check.** 1.84 x 3.3 K = 6.1 T, but Fig. 1d has Tc = 3.2 K at this pressure, giving 5.9 T. The highest measured field is 4.2 T, so the excess rests on extrapolation (both 8.9 T and a 7.1 T orbital estimate exceed 5.9 T). The Tc criterion, which moves both numbers, is unstated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d
- **Would settle it:** Field data below 1.8 K.
- **Summary:** Holds only for the extrapolated value; no measured point exceeds the limit.

### B-04: Coherence length

**Check.** xi = sqrt(2.07e-15 Wb / (2 pi x 8.9 T)) = sqrt(3.70e-17 m^2) = 6.08 nm. It inherits the model dependence noted in B-02 (about 6.8 nm for 7.1 T).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3
- **Summary:** The arithmetic is correct for the fitted Hc2.

### B-05: Second pressure Hc2

**Check.** The data are in Figure S4, not supplied. The two numbers are mutually consistent (8.7 T gives 6.15 nm).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** Figure S4.
- **Summary:** The fit is only in Figure S4.

### B-06: Origin of high Hc2

**Claim (verbatim).** "This observation of high μ0Hc2(0) in Mg3Sb2 could be attributed to the pair-breaking effect.47,48" (p. 4)

**Internal evidence.** Asserted in one sentence. Pair breaking lowers Hc2; a high value would need pair breaking to be weakened, which the sentence does not say or explain.

**Literature.** Ref. 47 (abstract) explains anisotropy of Hc2 through a paramagnetic pair-breaking mechanism specific to a noncentrosymmetric superconductor [C-005]. Ref. 48 (abstract) attributes its high in-plane Hc2 to local inversion symmetry breaking and layered structure [C-006]. The assigned C2/m phase has inversion symmetry, and no anisotropic or oriented measurement is reported.

**Alternatives.** Short mean free path (disorder raises the orbital Hc2), strong coupling, multiband effects, or strained minority phase. None addressed.

**Standard practice.** Name the mechanism and estimate its size.

**Strongest reading.** The fitted Hc2 is near or above the weak-coupling Pauli value; its cause is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-006
- **Would settle it:** Hc2 measured to low temperature with an estimate of the mean free path.
- **Summary:** No testable mechanism; the cited mechanisms rest on broken inversion symmetry.

### B-07: Sb transition temperature

**Check.** No reference is given. Wang et al. [C-004], quoting an earlier measurement, give Tc = 3.7 K on entering Sb-II at 8.5 GPa, which agrees within the precision that matters here. The missing citation should be added.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** An opened source gives 3.7 K at the 8.5 GPa transition.

### B-08: Sb critical field

**Check.** No reference is given. My searches found no openly readable source with an Hc2 for pressurized Sb.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Would settle it:** A citation for the value.
- **Summary:** No reference is given and no readable source was found.

### B-09: Intrinsic superconductivity

**Claim (verbatim).** "All the above results demonstrate that the pressure-induced superconductivity in Mg3Sb2 is an intrinsic property of this material." (p. 4-5)

**Internal evidence.** The visible argument is that Hc2 is much larger than that of bulk Sb, and that two runs agree. S5 and S6, cited at the end of the sentence, were not available and may hold phase analysis.

**Literature.** Sb-II superconducts from about 8.5 GPa with Tc 3.7 K [C-004], where transitions start here (8.7 GPa).

**Alternatives.** Strained, fine-grained or filamentary Sb or another Mg-Sb product, whose Hc2 need not equal that of bulk Sb (judgement); oxide or contact effects. The rising Tc(P) from 8.7 to 12.6 GPa counts against simple bulk Sb.

**Standard practice.** Composition and phase analysis of the measured crystals, decompression, and a bulk probe (P-3, P-9).

**Strongest reading.** An Hc2 of several tesla argues against ordinary bulk Sb; it does not establish that Mg3Sb2 is the superconducting phase.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-004
- **Would settle it:** Figures S5-S6, then EDS/XRD of the measured crystals and a bulk probe.
- **Summary:** The shown arguments do not exclude a secondary phase; S5-S6 are unavailable.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: B-09
- Registry changes made in this phase: none
