# Phase 3: Group C: Mechanism of beam-induced change

### C-01: Beam heating is negligible

**Check.** Eq. 1 with the stated inputs gives 0.305 K (recomputed). For uniform heating of a disk in a foil, ΔT = P(1 + 2 ln(b/r0))/(4πκt) gives about 0.16 K, so Eq. 1 is about twice too large, which does not matter. A conductivity 100 times lower still gives only about 16 K. The κ value is the one tabulated in [23] [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The rise is below 1 K even with a generous formula.

### C-02: Ti atoms are not knocked on

**Check.** Eq. 3 gives 10.9 eV (recomputed). The 73 eV threshold could not be checked against [32] [C-012]; the conclusion holds for any threshold above 10.9 eV. Surface and interface atoms may bind more weakly.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The maximum transfer of 10.9 eV is far below any plausible bulk threshold.

### C-03: O knock-on too rare to matter

**Claim (verbatim).** "although elastic displacement of O atoms is possible during 200 keV electrons irradiation, its actual occurrence probability is extremely low, making it unlikely to be the dominant mechanism" (§2.1, p. 11)

**Internal evidence.** σ = 6.90×10⁻⁷ a0² = 1.93×10⁻²⁷ m²; a McKinley–Feshbach estimate (Ed = 18 eV, 200 keV) gives 1.9×10⁻²⁷ m². Displacements per O atom = σ × fluence: Fig. 1 (8.6×10⁴ e/Å²) 0.017; Fig. 3 (4.7×10⁵) 0.090; Fig. 4 (2.1×10⁶) 0.41. The share of elastic events (3.4×10⁻³ %) does not give this. But change is already seen at 2 s in Fig. 4 (0.0016), and hillock growth slows after about 100 s (0.08) (p. 8).

**Literature.** The 18 eV threshold is the paper's, from [32], which was not read [C-012].

**Alternatives.** Knock-on could contribute to the late part of the change.

**Standard practice.** Compare displacements per atom at the dose used (P-25); a voltage series would test it.

**Strongest reading.** Bulk knock-on is unlikely to drive the early, fast change; it is not extremely rare per atom at the longest exposures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 8, 11; Figs. 1, 3, 4
- **Would settle it:** The same dose series at 80 kV.
- **Summary:** The elastic-scattering ratio omits dose (up to 0.4 displacements per O atom), though the early onset argues against knock-on dominating.

### C-04: Ionization is the likelier mechanism

**Claim (verbatim).** "Electron-beam-induced recrystallization of ion tracks is more likely related to inelastic ionization and electronic excitation." (§2.1, p. 11)

**Internal evidence.** No measurement varies ionization independently of dose. Heating is excluded (C-01) and knock-on is unlikely to drive the early change (C-03).

**Literature.** Not tested here.

**Alternatives.** Knock-on at large dose; surface mobility in hillocks.

**Standard practice.** A voltage series changes the ratio of ionization to knock-on.

**Strongest reading.** A plausible hypothesis for the early change, reached by exclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 10–11
- **Would settle it:** Voltage series at matched dose.
- **Summary:** Reasonable for the early change by exclusion; untested, and not shown for long exposures.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
