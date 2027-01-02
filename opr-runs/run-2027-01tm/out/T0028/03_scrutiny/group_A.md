# Group A: Static lattice constant and phase boundary

### A-01: linear temperature dependence

**Check.** Fig. 2e shows measured points at 100-300 K for five compositions lying close to straight lines. Below 100 K the curves are model values, so the reduced slope rests mainly on the model and on the PbSe data of ref. 24.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measured points from 100 to 300 K are close to linear.

### A-02: empirical a(x, T)

**Check.** Eq. 1 was re-evaluated with the printed constants: it gives a(0.33, 120 K) = 6.0585 Å, the value quoted in the SI, and follows the plotted points to within about 0.1 pm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. 1 reproduces the quoted value and the plotted data.

### A-03: lattice constant at Tc

**Claim (verbatim).** "for all measured and estimated curves, the lattice constant at Tc falls within a narrow interval δa = 0.68 pm … centered on a critical value ac = 6.073 Å." (p. 4)

**Internal evidence.** Recomputed from Eq. 1 at the Tc arrows of Fig. 2e (x, Tc in K: 0.19, 60; 0.23, 125; 0.27, 170; 0.30, 230; 0.33, 250; 0.37, 275; arrows read to about ±5 K): a = 6.0696, 6.0717, 6.0724, 6.0763, 6.0753, 6.0737 Å. Mean 6.0732 Å, full spread 0.67 pm. This agrees with the paper. Two compositions (0.23, 0.30) have no XRD data, and the x = 0.19 point is a model extrapolation below 100 K.

**Literature.** Tc values come from ARPES work [C-001]; no uncertainties are carried over.

**Alternatives.** Any variable that changes smoothly with x and T would also give an approximate collapse; see A-04.

**Standard practice.** No uncertainty on ac from x, Tc or the XRD fits (P-14). At da/dT ≈ 1.3 pm per 100 K the 0.67 pm spread equals about 50 K, and it grows with x rather than scattering.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, Eq. 1
- **Summary:** Recomputation gives 6.073 Å mean and 0.67 pm spread.

### A-04: lattice constant as the control parameter

**Claim (verbatim).** "Static XRD measurements establish the lattice constant as the key control parameter for the topological transition" (abstract)

**Internal evidence.** XRD measures a(x, T). It does not measure the transition; the link is the collapse of A-03, an empirical correlation with a systematic 0.67 pm spread. x also changes spin-orbit coupling, which the paper itself notes (p. 4), and T changes the phonon population. The authors could say that "key" does not mean "sole"; p. 5 goes further, saying the phase diagram "can be parameterized in terms of a alone".

**Literature.** Ref. 26, on which the Tc and ∆k data rest, states that lattice dilatation accounts for only about half of the temperature variation of the gap in the lead salts, the rest coming from electron-phonon interactions [C-001].

**Alternatives.** A boundary set jointly by a, spin-orbit strength and phonons, which all vary monotonically with x or T, would give a similar collapse. Nothing measured separates them (no pressure or strain control at fixed x and T).

**Standard practice.** Causal control is usually shown by varying the proposed parameter alone (P-8).

**Strongest reading.** For x = 0.19 to 0.37, the reported transition temperatures occur at a = 6.073 Å within about ±0.35 pm, so a is a convenient empirical coordinate for the boundary.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, p. 4; C-001
- **Would settle it:** the gap at fixed x and T under applied strain or pressure, with a measured by XRD.
- **Summary:** An empirical collapse in a is shown; sole causal control is not.

### A-05: crystal-field splitting

**Claim (verbatim).** "with crystal-field splitting providing the driving mechanism for band inversion in this material system." (p. 4)

**Internal evidence.** Asserted. No calculation or measurement varies or isolates a crystal-field term; p. 8 infers it from the lattice-constant correlation.

**Literature.** No source is cited.

**Alternatives.** Spin-orbit coupling and cation s - anion p hybridization, both changing with x, are not excluded.

**Standard practice.** A decomposition of the band-edge shifts in a model calculation (P-9).

**Strongest reading.** The correlation with a is compatible with a crystal-field contribution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 4, 8
- **Would settle it:** a calculation that turns individual terms on and off and tracks the gap.
- **Summary:** Mechanism asserted without any test.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
