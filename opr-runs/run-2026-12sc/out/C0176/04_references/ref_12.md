# Reference [12]: Essinger-Hileman et al., Spaceflight KID readout electronics for PRIMA (2026)

**Why it is on the reading list.** High priority in Phase 1; main basis for the Major verdict on B-09.

## 1. Record

Record check: matches (cited year 2026 is the journal's; the preprint is 2025). Notices on the source: none found.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2512.04816
Version read: arXiv:2512.04816v2, published version not opened.
Open copies searched for: the arXiv copy was found directly.

## 3. What the source reports

- System: the same Phase A prototype readout.
- Method: requirement flow-down; loopback comb and noise measurements.
- Regime: warm loopback, FIRESS band, 100 tones.
- Main results: white noise about -105 dBc/Hz and 1/f about -95 dBc/Hz at 1 Hz after three-mode removal; expected about 10 dB higher at 1008 tones.
- Requirements stated: digital system noise without the bias-power-variation term below -95 dBc/Hz; 1008 detectors per chain plus blind tones; 1/f sub-dominant above 5 Hz after common-mode removal.
- Limitations its authors state: detector tests are future work; deglitching firmware in progress.

Supporting quotation: "we set a requirement on digital system noise in the absence of the ∆Pbias term of < −95 dBc/Hz" (Sec. II)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. 1 | architecture and preliminary performance previously reported | A-07 |

The paper does not cite it for the requirement it invokes in Sec. 4.

## 5. Alignment

Same system, same quantity (loopback phase-noise density). Tone count differs (100 there, 410 here, 1008 required). No null or opposite result.

## 6. Citation verdict

Supports: it reports the earlier architecture and preliminary performance.

## 7. Consequence

Basis for B-09 (compliance needs a tone-count extrapolation) and support for B-10, B-07, A-04.

Citation id in the citations table: C-001
