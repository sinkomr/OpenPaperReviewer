# Reference [4]: Xie et al. 2024, OC-PSB

**Why it is on the reading list.** High priority in Phase 1; basis of the transmitter.

## 1. Record

Record check: matches (title and authors; found by search)
Notices on the source: none found

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2502.00231
Version read: arXiv:2502.00231v1, published version not opened

## 3. What the source reports

- System, material or population: OC-PSB synthesizer on ZCU111, transmit only
- Method: Simulation and spectrum-analyzer measurement
- Conditions or regime: 256 MHz bandwidth, one sample per clock
- Main results: 2048 channels, one tone each; 92.36 dB SNR at 1 MHz; < 20 us adjustment listed
- Limitations its authors state: One tone per channel; neighbouring-channel tones must be one channel spacing apart

Supporting quotation: "two tones from adjacent channels must be at least one channel spacing apart to ensure that no tones land in the transition bandwidth" (Sec. 4.3)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. 3.1 | OC-PSB design and runtime control | A-03, A-05 |
| Table 2 caption | earlier performance | A-06 |

## 5. Alignment

Same design; bandwidth four times smaller and receive path absent.

## 6. Citation verdict

Supports: the synthesizer design and 2048-channel prototype.

## 7. Consequence

A-05 Partially Supported on the spacing condition.

Citation id in the citations table: C-002
