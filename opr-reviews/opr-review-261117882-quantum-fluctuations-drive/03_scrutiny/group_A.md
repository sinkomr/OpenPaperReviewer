# Group A: Device and superconducting state

### A-01: Dual-gate control of n and D

**Check.** Fig. 1(c) shows a ν-D map with the superconducting pocket moving with D, which requires independent gates. Sample details, gate-capacitance calibration and twist-angle determination are in SM Note 1, which was not supplied (P-37, P-39); this does not affect the routine claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: Zero resistance between ν = 2 and 3 at 60 mK

**Check.** Fig. 1(a): at 60 mK ρxx is indistinguishable from zero from ν ≈ 1.9 to ≈ 3.3, and a broad maximum near ν = 2.5 appears for T ≳ 2 K. The residual resistance resolution is not stated (P-29), an optional detail here.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Fermi-liquid T² in the underdoped regime

**Check.** Fig. 1(b) shows the ν = 1.62 curve following the dashed ρ = aT² + b line above an arrow near 0.3-0.4 K. The fit range and parameters are not given (P-46), which matters little for a descriptive claim.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Tc agrees with TBKT; long-range phase coherence below Tc

**Claim (verbatim).** "The observed Tc agrees with the Berezinskii–Kosterlitz–Thouless (BKT) transition temperature [52,53] TBKT = 1.05 K in Fig. 1(e), indicating a development of long‑range phase coherence of Cooper pairs in two dimensions below Tc." (p. 3-4)

**Internal evidence.** Fig. 1(e) shows V-I curves from 60 mK to 6.5 K with a log-log inset and a V ~ I³ guide at TBKT ≈ 1.05 K. Tc ≈ 1.2 K (20% criterion, Fig. 1c) is about 15% above TBKT, the usual ordering. The exponent α(T) is not plotted and no Halperin-Nelson fit of R(T) is shown (P-52).

**Literature.** The V ~ I³ criterion follows [52], [53] (records match; not opened, so the criterion is used here as established practice, not as a verified source).

**Alternatives.** Current-induced heating and finite-size effects can mimic a power-law V-I; nothing in the paper excludes them, but the agreement with the resistive Tc makes a large error unlikely.

**Standard practice.** BKT papers usually show α(T) and an R(T) fit (P-52); optional here.

**Strongest reading.** The device shows a 2D superconducting transition with TBKT ≈ 1.05 K consistent with the resistive Tc.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c), 1(e)

### A-05: Optimal at "half-filling" of the flat band

**Claim (verbatim).** "Superconductivity is optimal near half-filling of the moiré flatband" (Abstract)

**Internal evidence.** Fig. 1(d) places the Tc maximum near ν ≈ 2.5. The text calls ν = 2.5 "half filling of the moiré conduction flatband" (p. 4). With four flavours per moiré cell the conduction flat band is half filled at ν = 2 in the usual convention; ν = 2.5 is half filling only of a single flavour between ν = 2 and 3, or of the flat band if part of the density sits in the Dirac cone. The paper does not say which it means or show flat-band filling (P-3, P-39).

**Literature.** [30] (not opened) is cited for symmetry breaking at half filling.

**Alternatives.** Not applicable; this is a labelling question.

**Standard practice.** State the filling convention.

**Strongest reading.** Tc is maximal near ν ≈ 2.5 at D = -0.6 V/nm; whether this is "half filling" depends on an unstated convention.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); p. 4
- **Would settle it:** a statement of the filling convention, or Hall-density resets locating the flat-band filling at ν = 2.5

### A-06: Phase fluctuations matter in 2D superconductors (background)

**Check.** Standard background (Doniach [1], Emery-Kivelson [2]); records match but the sources were not opened in this run, so the support is from the established literature, not a verified citation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (F-04)
- Registry changes made in this phase: none
