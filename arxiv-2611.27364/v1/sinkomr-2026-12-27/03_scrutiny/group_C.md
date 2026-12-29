# Phase 3: Group C, Dose-limited scaling

### C-01: intensity at fixed dose

**Check.** Eq. 25 has units J/kg and Eq. 26 follows from Eqs. 24–25. The model takes tolerance to depend on accumulated dose only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 24–26
- **Summary:** Units and algebra check out.

### C-02: fewer brighter frames win at fixed dose

**Claim (verbatim).** "for a fixed maximum dose, acquiring fewer frames at higher per-pulse intensity yields a higher SNR than distributing the dose over a larger number of low-intensity frames." (Abstract; Sec. 2.6; Sec. 4)

**Internal evidence.** k ∝ 1/(Nfr−1) and SNR ∝ k √(Nfr−1) at fixed Nrep give SNR ∝ (Nfr−1)^-1/2. Fig. 3b matches (580 recomputed at Nfr = 2 on the top line). Table 1: overall SNR 100 pulses / 350 pulses = 1.53, equal to (0.46√99)/(0.16√349) = 1.53.

**Literature.** Consistent with shot-noise scaling.

**Alternatives.** If tolerable dose falls with fewer, stronger pulses (rate or peak effects), the gain shrinks. The paper's own three-pulse threshold lies about 4 times below constant dose ((Nfr−1)k = 8.6 against 32–35), yet k√(Nfr−1) still rises: 1.9, 3.2, 6.1 for 350, 100, 3.

**Standard practice.** The statement is about one lag and a fixed number of trains. It does not cover the rolling scheme's division of trains among ten patterns (see D-13).

**Strongest reading.** As written, within the stated dose-limited model at fixed train number.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 21, 26; paper: Table 1
- **Summary:** SNR scales as (Nfr−1)^-1/2 at fixed dose and train number; 100 versus 350 pulses agrees.

### C-03: independent of sample

**Check.** Holds for any dΣ/dΩ and Dmax if the limit is accumulated dose alone. Samples limited by dose rate or single-pulse heating are not covered, as Sec. 3.2 acknowledges [C-008]. The claim also needs k within source and detector limits and a fixed number of trains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2; C-008
- **Would settle it:** A corrected or narrowed statement with the missing quantities.
- **Summary:** True where tolerance is set by dose alone; the paper later reports rate sensitivity.

### C-04: normal-pattern thresholds follow scaling

**Check.** (Nfr−1)k = 35 and 32 agree. The thresholds are read on attenuator steps of ≈1.8 in k, so the implied exponent, ≈0.9, is uncertain by about ±0.5; both points come from the same 350-pulse trains (first and last 100), and the last-100 point is plotted at 350. "Consistent with" is what two such points show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Fig. 3a
- **Would settle it:** A corrected or narrowed statement with the missing quantities.
- **Summary:** Consistent, but threshold steps of 1.8 cannot distinguish the exponent well.

### C-05: rolling point is less steep

**Check.** 8.6 against 32–35 for (Nfr−1)k; even the highest rolling point (k = 8.5) gives 17. The departure is larger than "somewhat" suggests (implied exponent ≈0.73). Attribution to dose rate is offered as a possibility and is untested; [C-008] reports dose-rate effects.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The point lies about four times below the constant-dose extrapolation.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02
- Registry changes made in this phase: none
