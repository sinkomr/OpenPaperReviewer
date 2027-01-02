# Group E: Annealed magnetotransport and magnetics

### E-01: No reproducible MR after annealing

**Claim (verbatim).** "After in situ annealing, the resistance of both device types increases substantially, and no reproducible MR response is resolved" (Abstract; p. 7; Fig. 4c)

**Internal evidence.** Fig. 4c shows the transferred device at 3 K: no reproducible peak. No annealed R(H) of the evaporated device is in the paper or SI, though the text asserts the same result for it. The current used after annealing is not given.

**Literature.** Not applicable.

**Alternatives.** Noise can hide a signal (E-02).

**Standard practice.** P-13: show both, with noise level.

**Strongest reading.** For the transferred device, no MR is resolved above the noise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, SI S1–S10
- **Would settle it:** Show R(H) of the annealed evaporated device with current, sweeps and noise.
- **Summary:** Shown for the transferred device only; the annealed evaporated device's MR data appear nowhere.

### E-02: MR features rendered absent

**Claim (verbatim).** "Annealing enhances the structural order and effective vertical conductivity of the material but increases the resistance of both completed OSVs and renders their MR features absent." (Summary, p. 8)

**Internal evidence.** Expected signal for an unchanged ratio: 0.14 % × 1040 kΩ ≈ 1.5 kΩ. Scatter in Fig. 4c: points span 1.038–1.046 MΩ, rms ≈ 1.2 ± 0.3 kΩ (estimated from the plot), about 0.12 %. As-cast scatter is a few Ω on 25.9 kΩ, about 0.015 %. The noise rose about eightfold in relative terms, to a signal-to-noise near 1. The annealed scatter is correlated over hundreds of oersted (bumps of about 2 kΩ in the down sweep), so averaging neighbouring points would not remove it. No averaging or upper limit is given. The ordering and conductivity parts are judged in A-03 and B-03.

**Literature.** Not applicable.

**Alternatives.** An unchanged or somewhat reduced MR ratio hidden by noise.

**Standard practice.** A null needs a stated detection limit.

**Strongest reading.** No MR larger than roughly 0.2–0.35 % (two to three times the rms) is seen in the annealed transferred device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Table 1
- **Would settle it:** Average many sweeps (or use AC lock-in) until the noise is well below 0.14 % and quote an upper limit.
- **Summary:** The annealed noise is about as large as the MR expected if the fraction were unchanged, so loss is not shown.

### E-03: Same device before and after

**Check.** Methods (p. 9) state it. The current after annealing is not given as a number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Methods say the same individual device was remeasured.

### E-04: Not loss of ferromagnetic switching

**Claim (verbatim).** "It also cannot be explained simply by the loss of ferromagnetic switching." (p. 8; SI S3, S5)

**Internal evidence.** Fig. S5 shows hysteresis in annealed EH/Co/Au (Hc 170 → 119 Oe at 3 K). Fig. S4, the NiFe electrode, is as-cast only. No graphene is in the S5 stack as described.

**Literature.** Not applicable.

**Alternatives.** NiFe oxidation or interdiffusion during a 208 °C anneal could change or remove its switching or its surface spin polarization.

**Standard practice.** P-5: both electrodes need the check.

**Strongest reading.** The Co/Au film on EH keeps ferromagnetic hysteresis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S4, S5
- **Would settle it:** Magnetometry of NiFe (under EH) after the same anneal, or AMR of the junction electrodes.
- **Summary:** Only the Co/Au side was checked after annealing, on a separate sample; NiFe was not.

### E-05: Transfer keeps Co/Au hysteresis

**Check.** Fig. S3e shows the loop at 300 K after transfer onto Si/SiO2; the moment is about 20 % lower, not discussed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loop retained after transfer.

### E-06: Annealing lowers coercivity of the stack

**Check.** Fig. S5d: lower Hc after annealing, largest difference at low temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S5b–d show it.

### E-07: Consistent with changes in spin injection or detection

**Claim (verbatim).** "The absence of reproducible MR therefore coincides with the large increase in electrical resistance and is consistent with annealing-induced changes in spin injection, transport, or detection" (p. 8)

**Internal evidence.** The coincidence with the resistance rise is real. The second half needs a detected loss of spin signal, which E-02 shows is missing.

**Literature.** Not applicable.

**Alternatives.** Higher noise at 1 MΩ and low current.

**Standard practice.** A detection limit is needed.

**Strongest reading.** MR was not resolved in the high-resistance state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Fig. 4c
- **Would settle it:** As for E-02.
- **Summary:** The non-detection is compatible with noise alone, so it does not indicate a change in spin processes.

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
