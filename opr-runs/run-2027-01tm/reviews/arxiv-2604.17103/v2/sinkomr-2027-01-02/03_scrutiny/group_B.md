# Group B: Zero-field resistivity

### B-01: Room-temperature resistivity agrees with literature

**Check.** Fig. 2a gives about 220 µΩ·cm at 300 K. The cited source opened here [C-009] gives 258 µΩ·cm for a bulk crystal, slightly above the 200–240 range quoted; [22] and [25] could not be opened. "Proving high quality" is more than the agreement shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 220 µΩ·cm is a usual room-temperature value for FeSi.

### B-02: Gap agrees with "polycrystalline films [23]"

**Claim (verbatim).** "The transport gap Δρ ≈ 36.4 meV … agrees reasonably with 35.5±0.1 meV obtained previously for polycrystalline ε-FeSi films [23]" (p. 3)

**Internal evidence.** The same reference [23] is the source of dataset 2 in Fig. 3, described in the caption and on p. 20 as ε-FeSi single crystals of thickness 0.12 mm. Both descriptions cannot be right.

**Literature.** [23] could not be opened [C-012]. A gap of 35 meV for FeSi is reported in [C-007], a different work.

**Alternatives.** A wrong reference number.

**Standard practice.** P-13.

**Strongest reading.** A gap near 36 meV is comparable with published low values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3 against Fig. 3 caption (p. 17) and p. 20
- **Would settle it:** The correct reference for the polycrystalline-film gap.
- **Summary:** The paper elsewhere uses [23] as single-crystal data, not polycrystalline films.

### B-03: Four orders below a single crystal at 1.7 K

**Check.** Fig. 2a: film 8.6 mΩ·cm, ratio to the crystal curve about 1×10⁻⁴.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The figure shows the ratio directly.

### B-04: Low-temperature fit

**Check.** Recomputed from the quoted parameters: 1/ρ = 209.6 − 101.7·T^(−0.168) (S/cm) gives 8.58 mΩ·cm at 1.7 K and 6.9 mΩ·cm at 15 K, matching Fig. 2a. The localisation mechanism borrowed from [27], [28] is not tested and is not part of this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted parameters reproduce the plotted data below 15 K.

### B-05: Two-channel model over the full range

**Claim (verbatim).** "The combination of these contributions as two independent conducting channels … describes consistently the ρxx(T) dependence in the full range of temperatures" (pp. 3–4)

**Internal evidence.** In Fig. 2a the fit curve follows the data up to about 150 K, then falls below it, reaching about 170 µΩ·cm at 300 K against 220 measured (read from the panel, about ±10%). The text acknowledges deviations above 50 K and says a 3% larger gap would remove them; that refit is not shown.

**Literature.** None needed.

**Alternatives.** A third contribution or a temperature-dependent mobility at high T.

**Standard practice.** Show the final fit (P-2).

**Strongest reading.** Two parallel channels describe ρ(T) up to about 150 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, p. 4
- **Would settle it:** The refitted curve with residuals.
- **Summary:** The plotted fit is about 20% low at 300 K.

### B-06: Maximum of CI marks equal channels at 43 K

**Claim (verbatim).** "This non-monotonic parameter attains maximum under balanced low-T and high-T conductivities that became equal at 43 K" (p. 4)

**Internal evidence.** As defined, CI = (a+b)/√(a²+b²) for channel conductivities a and b. It equals √2 = 1.41 when they are equal and cannot be below 1. The plotted curve (Fig. 2b) peaks near 1.26 and falls below 1 above about 180 K. So the curve is not the function of the two fitted channels; presumably the measured ρ was used in the numerator (an assumption). CI = 1.26 needs a ratio of about 1 to 3.1.

**Literature.** None needed.

**Alternatives.** A different definition of CI from the one printed.

**Standard practice.** P-14.

**Strongest reading.** A crossover between the two regimes lies near 40–60 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4 definition against Fig. 2b
- **Would settle it:** The two fitted channel conductivities plotted against T.
- **Summary:** Equal channels would give CI = 1.41; the plot peaks at 1.26.

### B-07: Crystallites control transport above 100 K

**Claim (verbatim).** "high-T electron transport above 100 K is controlled by conductivity of ε-FeSi crystallites rather than by currents through grain boundaries" (p. 4)

**Internal evidence.** The film/crystal ratio is about 0.5 near 100 K and approaches 1 only near 300 K (Fig. 2a).

**Literature.** None needed.

**Alternatives.** Parallel conduction through surfaces, interfaces or grain boundaries still contributing at 100–200 K.

**Standard practice.** Thickness or grain-size series (P-6).

**Strongest reading.** Near room temperature the film resistivity is close to the crystal value, as expected for grain-interior conduction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Resistivity against thickness or grain size at 100–300 K.
- **Summary:** Holds near 300 K; at 100 K the film and crystal differ by about a factor of two.

### B-08: Surface conductivity "established earlier … [26]"

**Claim (verbatim).** "This saturation of the resistivity could be related to surface conductivity established earlier for epitaxial ε-FeSi thin films [26]" (p. 3)

**Internal evidence.** Citation only.

**Literature.** The arXiv version of [26] [C-006] reports epitaxial Fe(1−x)Co(x)Si films and an FeSi film with ρ(1.4 K) = 3700 µΩ·cm; no surface conduction was found in it. Surface conduction in epitaxial FeSi films is shown by [7] [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-13.

**Strongest reading.** Surface conduction in epitaxial FeSi films is established, by [7] rather than [26].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-006, C-001
- **Would settle it:** Citing [7], or the passage of the published [26] that reports surface conduction.
- **Summary:** The statement holds, but the cited work does not appear to show it.

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
