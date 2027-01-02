# Phase 3: Group C, cubic nonlinearity and three-wave mixing

### C-01: three-wave mixing gain

**Claim (verbatim).** "Furthermore, we experimentally demonstrate three-wave mixing in a semiconductor-superconductor hybrid device, establishing nonzero cubic nonlinearity." (Abstract)

**Internal evidence.** A tone at 13.518 GHz, twice the resonator frequency, produces reflected signal well above the off-resonance level: in Fig. 1f the ON peak is about 17 dB above the flat baseline. Fig. S5a shows gain only near δp = 0.

**Alternatives.** Two-level-system saturation or heating can at most remove loss and bring |S11| up to the incident level; they cannot put it 17 dB above. Four-wave mixing with a pump at 2ωr is off resonance. Both are excluded.

**Literature.** A cubic term gives degenerate gain for a pump at twice the signal frequency [C-001].

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1f, Fig. S5a; C-001
- **Summary:** Gain above the incident level with a pump at 2ωr.

### C-02: on-off gain above 20 dB

**Check.** On-off difference read from Fig. 1f is 24.5 ± 1 dB. Note for readers: the pump-off trace dips about 7 dB below the off-resonance level, so the gain relative to the incident signal is about 17 dB. The paper calls its number on-off gain throughout, so the claim is correct as worded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** On-off gain as stated; gain over incident level is about 7 dB lower.

### C-03: two peaks of g3

**Claim (verbatim).** "In contrast, |g3 | exhibits two peaks symmetric about φ = π, whose amplitude and position depend on the junction transparency." (p.5, Fig. 2e)

For Datasets I and II the two peaks are in the data. For III there are no points between about 0.6π and 1.4π, so its peaks exist only in the model curves; the paper says in the next sentence that no gain is seen there.

**Strongest reading.** Two symmetric peaks in I and II that grow with transparency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2e
- **Would settle it:** Gain data through the peak region for Dataset III.
- **Summary:** Peaks are measured for I and II, not III.

### C-04: why gain vanishes near π

**Claim (verbatim).** "No gain is observed around φ1 = π, over a phase range that increases from Dataset I to III … We attribute this behavior to the combination of an increasing Kerr nonlinearity and a reduced internal quality factor." (p.5)

The absence of data is visible. Both proposed causes are plausible, but Qi against flux is not reported and no calculation shows the gain threshold. At π, g3 itself vanishes by symmetry, which also contributes.

**Strongest reading.** Gain is absent where K is large and the response is broadened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** Qi and linewidth against φ1 for each dataset, with the pump strength needed for gain.
- **Summary:** Qi(φ) and a threshold estimate are not shown.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
