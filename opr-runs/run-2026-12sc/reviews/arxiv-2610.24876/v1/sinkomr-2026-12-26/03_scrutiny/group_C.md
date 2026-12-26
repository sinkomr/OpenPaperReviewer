# Phase 3: Group C, Nine-cell flow and frost

### C-01: Traversal in about 40 ms

**Check.** Fig. 4c reads 36 ms at L_A = 0.2 and the printed fit gives 36.7 ms; Fig. 4a marks the front at about 1.32 m at 30 ms, just short of the exit (1.34 m), and past it at 40 ms. 'Approximately 40 ms' is high by about 10 percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4a-c
- **Would settle it:** State the extracted value.
- **Summary:** The figure gives about 36 ms.

### C-02: Repeated jet, impingement, separation sequence

**Check.** Fig. 3b shows a central jet through the irises and weak or reversed flux toward the equators. Separation and impingement points need the velocity vectors of Fig. S1, which was not supplied.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Jet and recirculating regions visible.

### C-03: Deposition concentrated on the downstream wall

**Check.** At 5 ms each filled cell in Fig. 3c rises toward its downstream iris, to about twice its upstream value or more.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Shown in Fig. 3c.

### C-04: Frost reaches about 20 micrometres by 40 ms

**Claim (verbatim).** "By 40 ms, the frost layer in the first several upstream cells has become substantially more uniform, reaching a characteristic thickness of about 20 µm in the first three cells." (p. 4)

**Internal evidence.** Fig. 3c shows 21.3, 21.5 and 20.0 µm in cells 1-3, so the reading is right. The review integrated the 40 ms curve over the TESLA mid-cell wall (a = 12, b = 19, Rc = 42 mm; 0.83 m² for nine cells): the frost volume is 11.0 cm³ (5.3 cm³ at 20 ms). Inflow read from Fig. 4a is at most 0.177 kg/s, so at most 7.1 g by 40 ms (3.5 g by 20 ms). The frost can hold no more than that only if its density is at most about 0.65 g/cm³, before counting gas still in the cavity. The density used is not stated. Bulk solid nitrogen is near 1.0 g/cm³ (reviewer recollection, unverified); at that value the frost would be about 11 g.

**Literature.** Earlier work of the group takes solid-nitrogen properties from handbooks but the opened copies give no number [C-002, C-006].

**Alternatives.** The model removes gas (S_m = −ṁ_c/δ_grid) and grows frost (∂δ/∂t = ṁ_c/ρ_SN) with the same flux (p. 2), so deposited mass matches the sink unless there is numerical error, and ρ_SN only converts it to thickness. A porous-frost density of 0.65 g/cm³ or less would remove the discrepancy; a much larger beam-tube bore than 70 mm is excluded because Fig. 4a gives the inflow directly.

**Standard practice.** P-19: no mass balance is reported.

**Strongest reading.** The thickness is as plotted; the density behind it, and a mass check, are missing.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 4a
- **Would settle it:** The value of ρ_SN and a table of inflow, gas inventory and deposited mass against time.
- **Summary:** Consistent with mass supply only if frost density is below 0.65 g/cm3, which is not stated.

### C-05: Why integrated mass flow dips at irises

**Claim (verbatim).** "although ρg ux becomes large near an iris because the flow converges there, the integrated mass flow ṁ exhibits a local minimum because of the strongly reduced cross-sectional area." (p. 5)

**Internal evidence.** ṁ is the flux integrated over the whole cross-section. By Eq. (1), ∂(∫ρ dA)/∂t + ∂ṁ/∂x = −(wall sink). A small area does not by itself lower ṁ: in steady flow ṁ is the same through an iris and a cell, less what condenses between. A local minimum needs the gas inventory just around the iris to be changing, or a numerical or integration error. Fig. 4a shows dips and recoveries of roughly 0.01 kg/s still present at 40 ms.

**Literature.** Textbook conservation of mass.

**Alternatives.** Unsteady storage, oscillating shocks, or interpolation error on the unstructured mesh. Nothing in the paper separates them.

**Standard practice.** P-19 not addressed.

**Strongest reading.** Minima are present in the plotted profiles; the stated reason is wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 4a
- **Would settle it:** Time-averaged ṁ(x) with the wall sink, to show whether the minima are storage or numerical error.
- **Summary:** Cross-sectional area does not reduce an integrated mass flow; Eq. (1) forbids that explanation.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
