# Reference [19]: J. Tiedau et al., Optics Express 28, 5528 (2020)

**Why it is on the reading list.** Phase 1 priority, or main outside support for B-01, B-06, C-08, E-01, E-02, E-03.

## 1. Record
Record check: matches
Notices on the source: none found

## 2. Access
Level reached: full text. Read at: https://arxiv.org/abs/1911.04880.
Version read: Read as arXiv:1911.04880v1; published version not opened.
Open copies searched for: OpenAlex and arXiv through `open_copies.py find`.

## 3. What the source reports
- System, material or population: Series-connected four-pixel SNSPD array
- Method: Time-over-threshold from rising and falling edges on a time tagger; Gaussian fits
- Conditions or regime: 100 kHz pulsed illumination, 25 trigger thresholds
- Main results: Pixel number and arrival time are both preserved; click probabilities agree with oscilloscope analysis; single-shot error analysed.
- Limitations its authors state: Threshold must be chosen; overlap at low thresholds.

Supporting quotation (within the rubric's limit): "This is achieved by measuring both the rising- and falling edge of the electrical pulse arising from a series connection" (Introduction)

## 4. How the paper uses it
| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Cited on p. 2 for mapping amplitude to time above threshold | as described | B-01, B-06, C-08, E-01, E-02, E-03 |

## 5. Alignment
- Same system, material or population? See System above; SNSPDs, not necessarily the same architecture.
- Same regime? Comparable cryogenic pulsed or timing measurements, not identical.
- Same quantity? Yes for timing and click or photon number, with the definitions noted.
- Experiment or theory: experiment (with modelling).
- Does the source report the opposite, or a null result? No opposite result found.

## 6. Citation verdict
Supports: The source supports the cited use and also shows the paper's central technique was already demonstrated.

## 7. Consequence
B-06 Contradicted; B-01, E-02, E-03 noted.

Citation id in the citations table: C-001
