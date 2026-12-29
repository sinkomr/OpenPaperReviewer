# Phase 3: Group E

### E-01: 7 % reduction for two domain variants

**Check.** With the clamped values used in ref. 34 (r33 = 30, r13 = 6, r51 = 560 pm/V) the two-variant value at 45° is 409 pm/V and the single-domain maximum 439 pm/V: 6.9 % lower [C-001]. This assumes full poling; ref. 34 treats a partly poled state as the realistic one after bias removal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The number recomputes for a fully poled film.

### E-02: Vπ and VπL

**Claim (verbatim).** "Vπ = 3.79 V [Fig. 4(b)], corresponding to Vπ L = 1.44 Vcm" (p. 6)

**Internal evidence.** Fig. 4b runs from a minimum near 1.2 V to a maximum near 5.0 V of "ramp voltage": 3.8 V, and 3.79 V × 0.38 cm = 1.44 V cm. Fig. 4c plots 1/Vπ for the MZM against DC bias. Its largest magnitude anywhere is about 0.148 ± 0.004 V^-1 (Vπ ≥ 6.8 V, VπL ≥ 2.6 V cm). At the −7 V bias used for Fig. 4b one branch reads about 0.147 V^-1 and the other about −0.03 (interpolated between the −10 and −5 V points). The 3.79 V value would be 0.264 V^-1, 1.8 times any point in Fig. 4c. The text does not mention the difference.

**Literature.** Monolithic BaTiO3 MZMs report VπL = 0.54 V cm at a 3.6 µm gap [C-006]; this does not test the number here.

**Alternatives.** (1) The axis of Fig. 4b is the source setting, and a capacitive electrode load doubles the voltage: Vπ would be near 7.6 V. (2) The 0.4 V peak-to-peak probe in Fig. 4c was converted with a factor of two. (3) The 6 V ramp about −7 V spans −10 to −4 V, crossing the −8.6 V switching point, so domain switching may add to the large-signal response; a ferroelectric's response to a 0.4 V probe can also be smaller than to a multi-volt swing. (4) Different device or modulation frequency. Nothing in the paper excludes any of these.

**Standard practice.** Voltage measured at the electrodes and agreement between large- and small-signal Vπ (P-9, P-19).

**Strongest reading.** The MZM modulates, with VπL no larger than about 2.9 V cm (2.6 from Fig. 4c, 2.9 if the Fig. 4b axis is doubled). The value 1.44 V cm itself is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b against Fig. 4c
- **Would settle it:** Measure the electrode voltage with a high-impedance probe during the Fig. 4b ramp and repeat Vπ with the Fig. 4c method on the same device, bias and frequency.
- **Summary:** The paper's own bias sweep never reaches the response that Vπ = 3.79 V implies.

### E-03: Effective EO coefficient

**Claim (verbatim).** "From this result, we extract an effective EO coefficient reff = 132 pm V−1" (p. 6)

**Internal evidence.** reff follows from E-02 and a mode simulation (Fig. 4a inset). The overlap factor, index, permittivities and formula are not given. With reff = λg/(n^3 Γ VπL), g = 6 µm, n = 2.28 and VπL = 1.44 V cm, the value implies Γ = 0.41, which is plausible. With VπL = 2.6 V cm from Fig. 4c the same Γ gives about 74 pm/V.

**Literature.** Eltes et al. state the formula with Γ, n and gap [C-013]. Kim et al. and Berman et al. report 162 and 154 pm/V [C-006, C-007].

**Alternatives.** The alternatives of E-02 carry over in full, since reff scales as 1/Vπ.

**Standard practice.** Γ, n, gap and formula stated, with uncertainty (P-18, P-15).

**Strongest reading.** reff is at least about 65 pm/V and of order 10^2 pm/V, if the overlap is as implied; 132 pm/V itself is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 4b, 4c, inset of 4a
- **Would settle it:** A reconciled Vπ and the stated Γ and index.
- **Summary:** The input Vπ is not established and the extraction inputs are not given.

### E-04: Switching voltage

**Check.** Fig. 4c crosses zero at −8.6 and +8.5 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from the loop.

### E-05: Loop asymmetry

**Check.** Comparing like branches in Fig. 4c, the response is larger at negative bias (about 0.10 to 0.15 V^-1) than at positive bias (about 0.06 to 0.13 V^-1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in the loop.

### E-06: Switching field

**Check.** 8.5 V across a 6 µm gap is 1.4 MV/m (14 kV/cm) if the field is taken as V/g. The stated 7 kV/m is about 200 times smaller. A unit slip is the likely cause: 7 kV/cm would be plausible as a simulated field at the rib (half of V/g), but the paper does not say so.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6 (8.5 V, 6 µm gap on p. 5)
- **Would settle it:** Correct the value and state how the field at the waveguide was obtained.
- **Summary:** The unit or value of the field is wrong.

### E-07: Cause of asymmetry

**Check.** No sweep after poling with the opposite sign is shown. A built-in field, electrode asymmetry or trapped charge would give the same shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** Repeat the loop after poling at +150 V.
- **Summary:** The proposed cause was not tested.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-04, E-05
- Registry changes made in this phase: E-04 split into E-04 and E-06; E-05 into E-05 and E-07
