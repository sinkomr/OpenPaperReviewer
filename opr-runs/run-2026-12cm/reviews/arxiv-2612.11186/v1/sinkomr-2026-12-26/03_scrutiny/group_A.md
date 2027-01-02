# Phase 3: Group A, Samples and compositions

### A-01: Preparation

**Check.** Sec. 2.1 gives temperatures, times, ampoule pressure, quench and anneal. Nothing elsewhere disagrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Routine preparation, fully described.

### A-02: Amorphous samples

**Check.** The Cu Kα patterns are not shown, but the ND and XRD structure factors (Figs. 5, 6) show only broad oscillations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No Bragg peaks in the plotted structure factors; lab XRD patterns not shown.

### A-03: Which quaternary composition

**Claim (verbatim).** "The quaternary glass Ge21Bi6Sb10S63 has a Tg of 286 °C" (Sec. 4.1, p. 13)

**Internal evidence.** Text, abstract context, Tables 1, 3, 4, Figs. 2d, 3, 4, 11, 12 use Ge21Bi6Sb10S63. Figs. 5, 6, 8 and 9 label the same data Ge20Bi5Sb10S65; Fig. 9's own caption says Ge21Bi6Sb10S63. The two differ in stoichiometry: with Ge = 4, Bi = Sb = 3, S = 2, Ge21Bi6Sb10S63 is S-poor by 3 at.% and Ge20Bi5Sb10S65 is S-rich by 2.5 at.%. Table 1 density and number density (3.57, 0.03573) agree with Ge21Bi6Sb10S63 (computed 0.03573) and not with the figure label (0.03707). The Fig. 2d X-ray weights and the Table 4 balance (S-Sb = 10 x 2.9/63 = 0.46) also use Sb = 10.

Fig. 1, neutron weights of the quaternary, does not: it prints GeSb 0.05 and SbS 0.06, while b = 8.185, 8.532, 5.57, 2.847 fm (standard values, recalled) give 0.091 and 0.095 for Ge21Bi6Sb10S63. The same formula with Ge21, Bi6, Sb5, S63 (sum 95, normalized) gives GeGe 0.160, GeBi 0.095, GeSb 0.052, GeS 0.333, BiS 0.099, SbS 0.054, SS 0.174, matching the printed 0.16, 0.09, 0.05, 0.33, 0.10, 0.06, 0.17 within 0.006. For the three ternaries the same calculation reproduces Fig. 1.

**Literature.** No outside result is needed for this check.

**Alternatives.** A label error in four figures and a plotting input error in Fig. 1 would explain it without affecting the fits; the paper does not let a reader confirm that.

**Standard practice.** Checklist P-2, P-3

**Strongest reading.** The numerical tables and Fig. 2 are consistent with Ge21Bi6Sb10S63; the labels and Fig. 1 are not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1, 5, 6, 8, 9; Table 1
- **Would settle it:** State the EDX-measured composition of the quaternary sample and confirm which composition entered the weights, the number density and the RMC runs.
- **Summary:** The quaternary glass is named with two compositions, and its Fig. 1 weights fit a third Sb content.

### A-04: Densities in Table 1

**Claim (verbatim).** "The investigated compositions and their densities are listed in Table 1." (Sec. 2.1, p. 5 (Table 1))

**Internal evidence.** n = rho N_A / M. Ge22Bi6S72: M = 0.22x72.63 + 0.06x208.98 + 0.72x32.06 = 51.60 g/mol; 3.04 x 6.022e23 / 51.60 = 3.548e22 cm^-3 = 0.03548 Å^-3, against 0.03698 printed (+4.2 %; 0.03698 would need 3.17 g/cm^3, far outside the stated ±0.02). The other three rows agree to 0.02 %. If the RMC run used 0.03698 with the wrong density, its coordination numbers (proportional to n) are high by about 4 %, about 0.15 for Ge, inside the Table 4 ranges.

**Literature.** No outside result is needed for this check.

**Alternatives.** None relevant beyond what is said above.

**Standard practice.** Checklist P-3

**Strongest reading.** For Ge22Bi6S72 the number density does not follow from the mass density (4 % gap).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1
- **Would settle it:** Correct Table 1 and state which number density the Ge22Bi6S72 RMC runs used.
- **Summary:** For Ge22Bi6S72 the number density does not follow from the mass density (4 % gap).

### A-05: EDX compositions

**Claim (verbatim).** "The analyses were realized using the L emission lines for Ge and Sb elements, M line for bismuth, and K line for sulfur with a measurement uncertainty of ±1 at.%." (Sec. 2.1, pp. 5-6)

**Internal evidence.** The EDX results are not given anywhere; Table 1 lists round compositions.

**Literature.** No outside result is needed for this check.

**Alternatives.** None relevant beyond what is said above.

**Standard practice.** Checklist P-2

**Strongest reading.** No measured EDX composition is reported.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2.1, Table 1
- **Would settle it:** A table of measured against nominal compositions.
- **Summary:** No measured EDX composition is reported.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Registry changes made in this phase: none
