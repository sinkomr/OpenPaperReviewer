# Phase 3: Group E, Simulations

### E-01: Assumed characteristic frequency

**Claim (verbatim).** "which are selected to match the experimental measurements in Figs. 2 and 3 with a single assumed 𝑓J ~ 12 GHz." (Sec. 2.2, p. 10)

**Internal evidence.** Above switching, Fig. 1b gives V/I of about 27 ohm and a slope of roughly 45-65 ohm. f_J = 2 e I_c R/h then gives about 12 GHz only at the low end (I_c 1 µA, 25 ohm) and about 55 GHz at the high end (1.75 µA, 65 ohm). The simulated curves depend on the current normalisation: in my runs at Omega = 0.8 a normalisation of 1 µA reproduces Fig. 4f, while 1.7 µA gives a deeper first reversal (-15 %) and a later return to positive (drive about 1.95 against 1.85, in normalised units). The paper states that f_J is assumed, so this is limited to Minor on its own; its effect is counted in E-02.

**Literature.** Not applicable.

**Alternatives.** The effective shunt at gigahertz frequencies can differ from the dc resistance.

**Standard practice.** State I_c, R and f_J, and show the sensitivity of the result (P-15).

**Strongest reading.** 12 GHz is a working choice that makes the three Omega values.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; paper: Fig. 1b
- **Would settle it:** Simulations over a range of f_J against the data.
- **Summary:** f_J is assumed; neither I_c nor R_n behind it is given, and measured resistances suggest a higher value.

### E-02: RSJ simulations capture the response

**Claim (verbatim).** "these experimentally observed frequency-dependent power response characteristics of the diode efficiency can be qualitatively captured by simulations based on the resistively shunted junction model using the device current-phase relations extracted from the experiments." (Abstract; Sec. 2.2, p. 10; Fig. 4)

**Internal evidence.** Captured: monotonic rise to unity (4b); a dip at intermediate drive (4d); a first sign change (4f). Not captured: (i) at 9.2 GHz the data reverse once, reach about -39 % at 13 dBm and stay negative to 20 dBm, while Fig. 4f reverses to only about -5 %, returns positive near 12 dBm and reaches +44 % near 14 dBm, so between about 12 and 18 dBm the sign is opposite; (ii) the 7 GHz simulation peaks at 90-100 % near 19 dBm against at most about 35 % measured. I reproduced the features of 4d and 4f with zero phases and a 1 µA normalisation. P0 is a free offset and f_J is assumed. The parameters printed in Table 1 cannot be what was simulated (D-03).

**Literature.** RSJ theory predicts reversal and oscillation [C-002].

**Alternatives.** Heating and nonequilibrium (named by the authors, untested); a different f_J; inductance. The paper (p. 10) admits deviations, mostly near the first node; the sign mismatch spans a wider range, and the text still calls the reversal well captured.

**Standard practice.** Overlay simulation and data on one axis, with inputs stated (P-15).

**Strongest reading.** An RSJ interferometer can produce the three kinds of response, including a first reversal; it does not reproduce the measured 9.2 GHz curve beyond that first reversal.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3f against Fig. 4f; paper: Fig. 3c against Fig. 4d; paper: Table 1
- **Would settle it:** An overlay of simulated and measured eta(P) after refitting the CPR and scanning f_J.
- **Summary:** The stages are reproduced, but at 9.2 GHz the simulation returns to positive efficiency where the data stay strongly negative, and the printed CPR does not reproduce the statics.

### E-03: Simulated maps

**Check.** The maps show the shrinking zeroth step, integer and half-integer steps and nodes near the measured positions after the free offset P0. The simulated dV/dI scale differs from the measured one, so only geometry is compared.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4
- **Summary:** Step structure, half-integer steps and node positions correspond after a power offset.

### E-04: Simulated high-frequency trend

**Check.** Fig. S13 crosses at about 10, 18, 22 and 28 dBm for Omega = 1, 3, 5, 10, consistent with drive scaling with frequency [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S13; C-002
- **Summary:** Visible in the simulations and expected as the drive needed scales with frequency.

### E-05: RSJ captures the dominant mechanism

**Claim (verbatim).** "the simulations successfully reproduce the main experimental trends, indicating that the RSJ framework captures the dominant mechanism underlying the microwave tuning of the SDE in our device." (Sec. 2.2, p. 10)

**Internal evidence.** Same comparison as E-02. The adiabatic regime and the occurrence of reversal are explained; the post-reversal behaviour is not. The paper notes heating and nonequilibrium as untested.

**Literature.** [C-002] predicts these from RSJ; [C-010] reports microwave diode behaviour elsewhere that its authors found inconsistent with RSJ.

**Alternatives.** Heating or nonequilibrium effects at high power.

**Standard practice.** A test that separates them, such as duty-cycled drive or temperature dependence (P-5).

**Strongest reading.** RSJ dynamics accounts for the adiabatic enhancement and can produce reversal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** The overlay named under E-02.
- **Summary:** RSJ phase dynamics is the natural explanation of the first two regimes; the high-drive behaviour is not matched.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
