# Reference [18]: Sinclair et al. 2024, detector-noise-limited RFSoC readout

**Why it is on the reading list.** High priority in Phase 1; basis of the on/off method in E-04.

## 1. Record

Record check: matches (title and authors; found by search, the reference list gives no identifier)
Notices on the source: none found

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2406.14892
Version read: arXiv:2406.14892v1, published version not opened

## 3. What the source reports

- System, material or population: RFSoC readout with a 280 GHz Al witness chip (5 detectors) and a 1200 GHz array (384 detectors)
- Method: On and off resonance timestreams; I and Q noise PSDs summed in quadrature, and frequency and dissipation quadratures
- Conditions or regime: 2.9 K and 13.2 K blackbody loads; dark for 1200 GHz
- Main results: On/off differences above 3 dB in some detectors and loadings, below 3 dB in others; Qr 6.2 x 10^3 to 1.3 x 10^4 at 510-900 MHz
- Limitations its authors state: Readout-limited cases exist

Supporting quotation: "The third column is the quadrature sum of the individual noise power spectral densities of the I and Q timestreams." (Sec. 3.1)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. 5.2 | method and 3 dB criterion | E-04 |
| Sec. 5.2 | Gen1 found detector-noise-limited performance | E-05 |
| Sec. 5.2, 5.3 | linewidths of order 10 kHz | E-06 |

## 5. Alignment

Same quantity: no. The source compares noise power of I and Q; the paper compares phase angle noise relative to the carrier. The 3 dB rule does not transfer. Linewidths implied by Table 1 are about 40-145 kHz (f0/Qr, derived here).

## 6. Citation verdict

Supports in part: the on/off approach and 3 dB rule for summed I/Q power, not for phase about the origin, and not the 10 kHz linewidth.

## 7. Consequence

E-04 and E-05 rest partly on this difference; E-06 Partially Supported.

Citation id in the citations table: C-001
