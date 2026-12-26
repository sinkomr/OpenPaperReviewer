# Reference [39]: Ding et al., arXiv:2407.21332

**Why it is on the reading list.** High priority in Phase 1; main outside support for the finding on E-01 and E-06.

## 1. Record

Record check: matches. Notices on the source: none found.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2407.21332
Version read: arXiv:2407.21332v2 (the cited identifier is the preprint).

## 3. What the source reports

- System: two on-chip diplexers, each a lumped low-pass and high-pass filter, joined by a readout (high-pass) line and a reset (low-pass) line; transmons.
- Method: interdigitated capacitors and spiral inductors; S21; reset calibration.
- Regime: high-pass cutoff 6.50 GHz; resonators about 7.2-7.4 GHz; qubits about 4.8 GHz; diplexer 3.7 x 0.8 mm2.
- Main results: reset in 100 ns with 2.7% residual using a standing-wave mode between the low-pass filters; T1 30-40 us at maximum frequency.
- Limitations stated: residual-error budget not yet analysed.

Supporting quotation: "we leverage a standing-wave mode below the maximum qubit frequency for a rapid reset" (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 1 | a diplexer combining high-pass and low-pass, bulky | E-01 |
| p. 2 | the term "dissipation mode" | D-01 |
| p. 6 | reset channel; broader linewidth speeds reset | D-05, E-06 |

## 5. Alignment

Same system and regime. Experimental. The source's high-pass branch already gives "a flat passband for convenient allocation of readout resonators above the qubit frequencies", which is the property the paper's HPF is introduced for.

## 6. Citation verdict

Supports: it is a diplexer as described and reports a standing-wave reset mode. The paper does not mention how close its high-pass branch is to the new HPF.

## 7. Consequence

E-01 narrowed to Partially Supported (already so in Phase 3).

Citation id in the citations table: C-001
