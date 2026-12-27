# Reference [24]: Trupiano, De Simoni, Giazotto, A Zero-Bias Superconducting Voltage Amplifier Based on the Bipolar Thermoelectric Effect, arXiv:2603.23400v1 (2026)

**Why it is on the reading list.** High priority in Phase 1: theoretical basis of Eq. 1, source of the gap ratio 0.5 and of the RC cutoff; main outside support for A-03, B-02, D-05.

## 1. Record

Record check: matches (arXiv API and `verify_citations.py`).
Notices on the source: none found.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/pdf/2603.23400v1 (and the arXiv abstract record).

## 3. What the source reports

- System, material or population: simulated asymmetric Al / Al–Cu SIS junction (Δ2 = 0.20 meV, Δ1 = 0.10 meV) in series with a load resistor.
- Method: numerical simulation of the tunnelling current with a hot electrode at TH ≃ 1 K, bath 20 mK; circuit equation with a junction capacitance.
- Conditions or regime: zero applied bias; 1 µm² junction, RT = 100 Ω, CT = 50 fF; RL = 1800 Ω.
- Main results: gain ≈ 20 dB, 1 dB compression at 2 µV input, THD below −50 dB, input-referred noise ≈ 1 nV/√Hz, thermal load "of the order of nanowatts" (~1 nW in the text), −3 dB cutoff ≈ 180 MHz. Gain formula GV = |rd|/(|rd| − RL).
- Limitations its authors state: the simulation assumes both electrodes in local thermal equilibrium at TH and TB.

Supporting quotation: "The frequency response is broadband from near DC, with a −3 dB cutoff around 180 MHz, set by the RC time constant of the junction." (abstract)
Further: "For a junction area of 1 µm2 , we assume a tunnel resistance RT = 100 Ω and capacitance CT = 50 fF." (Sec. II)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 3, Eq. 1; App. A4–A6 | the gain formula and the NDR operating principle | B-02 |
| p. 3 | ratio 0.5 assumed in the proposal | A-03 |
| p. 5 | RC-limited cutoff of order 100 MHz for representative circuit parameters | D-05 |
| p. 2 | the zero-bias proposal | D-02, D-07 |

## 5. Alignment

- Same system? Same junction type (Al / Al–Cu); the experiment has a nonzero bias and lower gain.
- Same regime? [24] simulates TH ≈ 1 K; the experiment's hot-electrode temperature is not measured (my estimate ≈ 0.4 K, A-06). The junction area is 1 µm² in [24] and ≈ 50 µm² in the experiment.
- Same quantity? Gain defined the same way.
- Experiment or theory? Theory (simulation); the paper treats it as the theoretical proposal.
- Opposite or null? No.

## 6. Citation verdict

Supports in part: the gain formula, the 0.5 ratio and a cutoff of order 100 MHz are as cited, but the cutoff is for a 1 µm² junction and does not carry over to the 50 µm² devices.

## 7. Consequence

D-05 judged Partially Supported (Minor); A-03 and B-02 Supported. No verdict changed by this file.

Citation id in the citations table: C-001
