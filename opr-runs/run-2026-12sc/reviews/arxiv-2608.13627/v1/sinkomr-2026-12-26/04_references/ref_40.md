# Reference [40]: Smitham et al., arXiv:2503.10750

**Why it is on the reading list.** High priority in Phase 1; outside support for findings on E-01 and E-02.

## 1. Record

Record check: matches. Notices on the source: none found.

## 2. Access

Level reached: full text (main text). Read at: https://arxiv.org/abs/2503.10750
Version read: arXiv:2503.10750v1.

## 3. What the source reports

- System: on-chip 4th-order lumped high-pass ladder as a Purcell filter, four CPW resonators at 7.05-7.82 GHz, one tunable transmon.
- Method: admittance design, S21 circle fits, T1 against frequency.
- Regime: sub-resonant; qubit and resonators below the filter's first mode.
- Main results: external linewidths 7.65-10.65 MHz over the band; measured T1 agrees with electromagnetic simulation where externally limited.
- Limitations stated: the design works only with qubits below the readout band; impedance mismatch causes linewidth deviations.

Supporting quotation: "We adapt the standard multi-pole high-pass filter with alternating series capacitance and shunt inductance segments" (Sec. I)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 1 | the high-pass filter in a diplexer scheme | E-01 |

## 5. Alignment

Same system. The source is not a diplexer: it is a high-pass Purcell filter. It operates the ladder below its cutoff, not in a passband, so it is not the same operating principle as the paper's HPF.

## 6. Citation verdict

Supports in part: it supports the existence of a high-pass filter design, but not the sentence that places it inside a diplexer scheme.

## 7. Consequence

No verdict change beyond E-01 and E-02 as given.

Citation id in the citations table: C-002
