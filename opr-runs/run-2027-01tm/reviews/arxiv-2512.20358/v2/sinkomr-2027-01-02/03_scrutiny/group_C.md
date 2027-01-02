# Group C: Magnetization and Hall effect

### C-01: Saturation above 10 kOe

**Check.** All five curves are flat above about 10 kOe on the plotted scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8a
- **Summary:** All five curves are flat above about 10 kOe on the plotted scale.

### C-02: Moments and Slater-Pauling

**Claim (verbatim).** "The values of magnetic moments measured experimentally and obtained as a result of calculations are consistent with each other and obey the Slater-Pauling rule." (Conclusions (with the Co2MnGa exception stated next))

**Internal evidence.** Table 2: measured/calculated/rule = 4.01/4.05/4, 4.94/5.00/5, 5.00/5.01/5, 4.90/5.10/5. Fig. 8a inset agrees with the Si, Ge, Sn values. No uncertainties are given.

**Literature.** The rule is established for ordered Co2 full-Heusler compounds [C-010]; Umetsu reports 4.07 muB for Co2MnAl [C-002].

**Alternatives.** With the EDS compositions the count would give 4.40 (Al) and 5.48 (Ge) (claim A-03), so agreement with the nominal count is not a test of composition; either the EDS values or the rigid counting is off by up to 0.5 muB.

**Standard practice.** Mass and moment uncertainties (P-4); composition sensitivity (P-2).

**Strongest reading.** As written for nominal compositions. The tension with the reported compositions is a caveat.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2, Fig. 8a
- **Summary:** Apart from Co2MnGa, which the paper excepts, measured and calculated moments agree with the nominal electron count within about 0.2 muB.

### C-03: Ga moment below expectation

**Check.** Fig. 8a shows about 3.3 muB; an ordered single crystal in cited work gives about 3.9 muB at 50 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8a; C-004
- **Summary:** Fig. 8a shows about 3.3 muB; an ordered single crystal in cited work gives about 3.9 muB at 50 K.

### C-04: Rs/R0 ratio

**Claim (verbatim).** "It is evident (Table 3) that the value of the coefficient Rs exceeds the value of R0, as a rule, by two to three orders of magnitude, which is typical for ferromagnetic alloys." (Sec. 3.3, Table 3)

**Internal evidence.** Ratios from Table 3 (Rs in 1e-2, R0 in 1e-4 cm3/C): Al 26.50e-2/6.3e-4 = 420; Si 0.04e-2/1.4e-4 = 2.9; Ga 7.02e-2/61.8e-4 = 11; Ge 0.15e-2/0.7e-4 = 21; Sn 0.63e-2/1.3e-4 = 48.

**Literature.** None needed.

**Alternatives.** A generic statement carried over from other alloy series.

**Standard practice.** Recompute quoted ratios (P-3).

**Strongest reading.** Rs exceeds |R0| in all five alloys, by factors from about 3 to 400.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 3
- **Would settle it:** Reword to the range in Table 3.
- **Summary:** Table 3 gives Rs/R0 = 420, 2.9, 11, 21 and 48; only Co2MnAl reaches two orders of magnitude.

### C-05: Signs of Hall coefficients

**Check.** The high-field slopes of Fig. 8b are positive for Ga and Sn; reading a sign as a single carrier type is a single-band assumption the paper states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b
- **Summary:** The high-field slopes of Fig. 8b are positive for Ga and Sn; reading a sign as a single carrier type is a single-band assumption the paper states.

### C-06: Co2MnGa Hall coefficients

**Claim (verbatim).** "Co2MnGa 31 272.9 - 61.8 7.02 0.10 22.6" (Table 3)

**Internal evidence.** Digitising the blue symbols of Fig. 8b (page rendered at 600 dpi; symbol-band centres at ten fields, 15 to 99 kOe) gives a linear high-field branch: slope 8.7e-8 ohm cm per kOe and zero-field intercept 3.5e-6 ohm cm (estimated reading uncertainty 10% and 15%). A second, pixel-level reading of the embedded figure in verification gives 9.2e-8 and 3.4e-6. With rho_xy = R0 B + Rs 4 pi M the slope is R0 = 8.7e-8/(1e3 x 1e-8) = 87e-4 cm3/C. With 4 pi M = 8.0 kG (3.29 muB/f.u., cell edge 2 x 2.880 A) Rs = 3.5e-6/(1e-8 x 8020) = 4.4e-2 cm3/C. The tabulated pair predicts slope 6.2e-8 per kOe and intercept 5.6e-6, visibly unlike the curve, although the two pairs give similar totals at 100 kOe. The Al and Si rows agree with the plot.

**Literature.** The extraction method is cited to [41] (not opened).

**Alternatives.** A plot or table from a different specimen or run; a different fit window or separation method (not described); a transcription error. The high-field branch is straight from 15 to 100 kOe, so a fit window does not change the slope.

**Standard practice.** State the fit range and formula and show the fit (P-6).

**Strongest reading.** The conclusions use only the hole sign, the Ga maximum of |R0| and an Rs above that of Si, Ge, Sn, all of which hold with the plotted values (Fig. 8b). Co2MnGa is hole-like with a large R0; the numbers R0, Rs, n and mobility need revision. From the plot n would be about 0.7e21 cm-3 in a single-band reading.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8b, Table 3
- **Would settle it:** Release rho_xy(H) data and the fit; recompute Table 3.
- **Summary:** The plotted Hall curve gives R0 about 87e-4 to 92e-4 and Rs about 4.2e-2 to 4.4e-2 cm3/C, not the tabulated 61.8e-4 and 7.02e-2.

### C-07: Co2MnGe Hall coefficients

**Claim (verbatim).** "Co2MnGe 32 23.4 5.22 -0.7 0.15 8.90 3.0" (Table 3)

**Internal evidence.** Green curve of the inset, read at 25 and 97 kOe: 1.24e-7 and 1.02e-7 ohm cm, so R0 = -0.30e-4 (about +/-0.15e-4 from line width) and intercept 1.31e-7, Rs = 1.1e-3. Table 3: -0.7e-4 and 1.5e-3; that slope would drop the curve by 5.1e-8 over this range against 2.2e-8 seen. The same reading gives Si R0 = -1.5e-4 (table -1.4e-4) and Sn +1.0e-4 (table +1.3e-4).

**Literature.** None needed.

**Alternatives.** The inset is small and low resolution; data different from those fitted.

**Standard practice.** Show fits (P-6).

**Strongest reading.** The sign is confirmed; the magnitude, and so n = 8.9e22, is not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b inset
- **Would settle it:** Data and fit for Co2MnGe.
- **Summary:** The inset's high-field slope gives R0 about -0.3e-4 cm3/C, less than half the tabulated -0.7e-4.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-06
- Registry changes made in this phase: none
