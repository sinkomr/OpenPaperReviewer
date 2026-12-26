# Reference [12]: Smith et al. 2021, oversampled PFB on RFSoC

**Why it is on the reading list.** High priority: main comparison for A-02.

## 1. Record
Record check: matches. Notices: none found.

## 2. Access
Level reached: abstract (OpenAlex). Full text not reached: IEEE page empty, IEEE PDF 418, no arXiv copy, escholarship blocked.

## 3. What the source reports
4 GHz, 4096-branch, 8-tap, 2/1 oversampled channelizer on a ZCU111; 24% LUT, 9% DSP48, 11% BRAM; 512 MHz; image suppression below -60 dB.

Supporting quotation: "The oversampled polyphase channelizer suppresses spectral image components below -60 dB." (abstract)

## 4. How the paper uses it
| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Abstract, Sec. 4.1, Table 3 | 8-tap bank at equal product rate | A-02 |
| Sec. 8 | characterised on synthetic data | F-04 |

## 5. Alignment
Same device family and channel grid; input is complex (4 GHz) there, real (2 GHz) here. The ±300 kHz requirement, -100 dB floating-point figure and synthetic-data test are not in the abstract.

## 6. Citation verdict
Supports in part: taps, bandwidth, clock and -60 dB are in the abstract; other details could not be checked.

## 7. Consequence
A-02 supported, with a note on resources per bandwidth; F-04 Cannot Evaluate.

Citation id in the citations table: C-001
