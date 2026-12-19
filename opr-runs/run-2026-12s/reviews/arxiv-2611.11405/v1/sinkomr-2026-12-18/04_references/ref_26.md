# Reference [26]: Yoneda et al., A quantum-dot spin qubit with coherence limited by charge noise and fidelity higher than 99.9%, Nat. Nanotechnol. 13, 102 (2018)

**Why it is on the reading list.** High priority in Phase 1: benchmark cited for "competitive with early single-qubit demonstrations on laboratory-grown 28Si [7,26]" (D-06); the comparison on which E-01 and D-04 lean.

## 1. Record

Record check: matches (Crossref: Yoneda and 12 more; 2018/2017; Nature Nanotechnology 13; doi:10.1038/s41565-017-0014-x). The arXiv version is arXiv:1708.01454.
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv:1708.01454 PDF, read in this run). Read at: https://arxiv.org/pdf/1708.01454

## 3. What the source reports

- System, material or population: Si/SiGe quantum dot, isotopically purified silane for the strained well (residual 29Si ≈ 800 ppm), on-chip micromagnet.
- Method: EDSR, Ramsey, CPMG, randomized benchmarking, noise spectroscopy.
- Main results: T2* = 20.4 µs; free-evolution dephasing caused by charge noise with 1/f spectrum; Clifford fidelity 99.861 ± 0.005 %, average single gate fidelity 99.926 ± 0.002 %, decay parameter pC = 0.99721 ± 0.00009. It states that T2* ~ 2 µs for natural Si/SiGe dots "is limited by the fluctuating nuclear-spin field due to 5% 29Si".
- Limitations its authors state: coherence limited by charge noise.

Supporting quotation: "isotopically-enriched phase coherence time (20 microseconds)" (arXiv abstract); "the average single gate fidelity of 99.926±0.002%" (Results, p. 4 of the PDF; the extraction renders the ± sign and µ unreliably)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "These figures are competitive with early single-qubit demonstrations on laboratory-grown 28 Si [7,26]" (p. 7) | comparable coherence and fidelity | D-06 |
| "…the standard randomized benchmarking [24,25]" (method) | none | none |

## 5. Alignment

- Same system? Different (Si/SiGe, micromagnet) from Si-MOS.
- Same quantity? T2* and fidelity, yes.
- Does the source report the opposite? It reports 33 times longer T2* at 800 ppm 29Si and a fidelity of 99.926 %, with quoted uncertainties; the present T2* is much shorter. It also attributes its T2* to charge noise, the alternative to a nuclear-spin cause (D-04).

## 6. Citation verdict

Supports in part: fidelity comparable, coherence times not.

## 7. Consequence

D-06 Partially Supported (Minor); D-04 and E-01 rely on the charge-noise statement (Major, in the Phase 3 files).

Citation id in the citations table: C-003
