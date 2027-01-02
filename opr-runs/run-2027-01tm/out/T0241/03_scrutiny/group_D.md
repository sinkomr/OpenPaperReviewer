# Group D: Simulation

### D-01: Simulations reproduce observations

**Claim (verbatim).** "we reproduce the observations using numerical simulations." (Abstract)

**Internal evidence.** Fig. 4d-f shows suppression of peaks and displacement of resonances that move with field, as in Fig. 4a-c. The code on Zenodo generates these arrays. The splitting and finite conductance in the transition region are not reproduced, as the paper says. Slope inputs come from the same data and offsets are tuned.

**Literature.** Sequential-tunnelling trap models as in [23] [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Parameter sources are tabulated (P-19).

**Strongest reading.** Qualitative reproduction of shifts and suppression.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, SI S5; C-006
- **Summary:** The main features are reproduced qualitatively with partly fitted parameters.

### D-02: Accurate reproduction

**Claim (verbatim).** "The simulated conductance of our SET-trap model accurately reproduces the resonance shifts observed in the measurements." (Sec. II C)

**Internal evidence.** Zero-bias peaks from the raw data and the stored simulation agree well at 5.0 T (minimum near 44-53 mV in both). At 5.4 T they do not: data peaks stay large to 54 mV (0.87 µS) and fall at 58-66 mV, while the simulation has fallen to 0.26 µS at 53 mV and is weakest at 55-61 mV, an offset of about one period (5 mV). αt comes from the data's slope, and the energy offset and background charge are tuned.

**Literature.** None needed.

**Alternatives.** The offset could come from the slope value or the tuned offsets.

**Standard practice.** A residual or overlay and a stated uncertainty (P-19).

**Strongest reading.** Qualitative agreement, with an offset of about 5 mV at 5.4 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c, 4f; C-006
- **Would settle it:** Overlay of measured and simulated peak positions against B.
- **Summary:** Agreement is qualitative; the suppression region is offset at 5.4 T.

### D-03: Model confirmed

**Check.** The simulation uses slope inputs from the data and tuned offsets and does not reproduce the splitting, which the paper attributes to untested processes. It shows that a trap model can produce such distortions; it does not confirm it against alternatives.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II C; C-006
- **Would settle it:** A prediction tested with parameters fixed beforehand.
- **Summary:** The model is consistent with the data, not confirmed by it.

### D-04: EC in Table S1

**Claim (verbatim).** "0.34 meV Extracted from measured Coulomb diamond height at ∼ 5 T." (Table S1, row EC)

**Internal evidence.** S2 defines EC = e²/2CΣ with CΣ = Cs+Cd+Cg. The table's capacitances give 472 aF and EC = 0.17 meV; 0.34 meV is e²/CΣ, the addition energy. The simulation notebook does not use 0.34 meV: it computes C = 472 + 0.5×100.4 = 522 aF, so EC = e²/2C = 0.153 meV. Fig. 3b's parabola amplitude (about 0.04 meV = EC/4) agrees with the code.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Table and code should agree (P-12).

**Strongest reading.** The measured e²/CΣ is about 0.3 meV; the simulation used EC = 0.15 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S5, Table S1, Fig. 3b; C-006
- **Would settle it:** Correct the table.
- **Summary:** The tabulated EC is twice what the listed capacitances and the code give.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
