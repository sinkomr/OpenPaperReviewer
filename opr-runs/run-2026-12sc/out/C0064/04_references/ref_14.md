# Reference [14]: Bland, Bahrami et al., Nature 647, 343 (2025)

**Why it is on the reading list.** High priority in Phase 1; a Critical finding (C-01) and a Contradicted verdict (E-04) use it.

## 1. Record

Record check: matches (arXiv:2503.14798)
Notices on the source: none seen on the arXiv record

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2503.14798 (preprint version, not the journal version).

## 3. What the source reports

- System: Ta on high-resistivity Si 2D transmons, 45 qubits (plus 12 with drive lines), mostly 2.4–5 GHz.
- Method: T1, Hahn echo, CPMG, randomized benchmarking.
- Conditions: junctions deposited in HV or UHV chambers.
- Main results: mean Q_avg 9.7×10^6; best qubit Q_avg 1.5×10^7; average T2E = (1.2±0.4) T1 with UHV junctions; single-qubit error (6.4±0.3)×10^-5.
- Limitations stated: readout-resonator photons are a significant remaining noise source.

Supporting quotation: "Across all measured qubits, the mean value of 𝑄 avg is 9.74×106" (main text)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2 | baseline Q of Ta-on-Si without surface processing | B-02 |
| p. 1, p. 4 | millisecond coherence and high gate fidelity of Ta-on-Si | E-04, C-01 |
| pp. 2, 15, 16 | native surface loss tangent 11.3×10^-4 | A-06, A-07 |

## 5. Alignment

- Same material system and, for the 175 MHz qubits, the same design (p. 21 of the paper under review).
- Same quantity for Q and T2E. No Ramsey times are tabulated, so it gives no Ramsey baseline.
- Experiment. It reports a lower gate error than Ref. [34]. Its UHV-junction echo data are mixed as a baseline: median pure echo dephasing (reviewer, Tables 1 and 2) is 5×10^2 s^-1 without drive lines and 3.9×10^3 s^-1 with drive lines, against 2.6×10^3 s^-1 for the five 175 MHz qubits here.

## 6. Citation verdict

Supports: it reports what the paper cites it for. Its gate error, not mentioned by the paper, bears on E-04. Its echo data give no clear baseline for C-01 either way.

## 7. Consequence

C-01 Unsupported (Critical); E-04 Contradicted (Minor); B-02 Supported.

Citation id in the citations table: C-001
