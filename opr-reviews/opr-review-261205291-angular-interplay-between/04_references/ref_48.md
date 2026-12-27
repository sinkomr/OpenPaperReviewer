# Reference [48]: A. Paghi et al., Supercurrent time division multiplexing with solid-state integrated hybrid superconducting electronics, Nat. Commun. 16, 8442 (2025)

**Why it is on the reading list.** Source of the numbers in F-03 and the comparison in F-04 (medium priority; short to check).

## 1. Record

Record check: matches (doi:10.1038/s41467-025-62931-3).
Notices on the source: none found.

## 2. Access

Level reached: full text. Read at: https://www.nature.com/articles/s41467-025-62931-3

## 3. What the source reports

- System: InAs-on-insulator Josephson field-effect transistors with Al electrodes, assembled into demultiplexers.
- Method: d.c. and r.f. characterisation at 50 mK.
- Main results: a one-input, eight-output demultiplexer with a non-dissipative input range of ±2 μA, operating to 100 MHz signal and 100 kHz switching frequency, ON/OFF ratio 17.5 dB.
- Limitations stated: spread of JoFET switching currents (coefficient of variation 26.2 %).

Supporting quotation (within the rubric's limit): "three signal splitting levels are obtained involving 14 JoFETs (JoFET 0 to JoFET 13), one input line (I 0), eight output lines (O 0 to O 7), and six control lines" (Results, Fig. 4 discussion)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 9: "requires 3 splitting stages, 14 Josephson field-effect transistors and 6 gate-control lines [48]" | hardware count of an existing demultiplexer | F-03 |
| p. 10: "potentially replacing much of the switching network with one device [46–48]" | existing demultiplexers use switch networks | F-04 |

## 5. Alignment

- Same quantity? Yes for the counts.
- Regime: the source routes non-dissipative supercurrents of ±2 μA at 50 mK; the proposal here produces a dissipative rectified voltage of ~5 mV at 0.65–0.85 mA and 2 K. The paper does not discuss this difference.
- Opposite or null result? No.

## 6. Citation verdict

Supports: the counts (3 levels, 14 JoFETs, 6 control lines, 8 outputs) are as stated, and 2^(3+1) − 2 = 14.

## 7. Consequence

F-03 Supported. The regime difference is used in the F-04 block.

Citation id in the citations table: C-006
