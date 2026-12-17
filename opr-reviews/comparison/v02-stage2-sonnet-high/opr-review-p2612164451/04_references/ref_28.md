# Reference [28] = [37]: Zhang et al., Design and realization of Ohmic and Schottky interfaces for oxide electronics, Small Science 2 (2021)

**Why it is on the reading list.** High priority in Phase 1: sole support for "STA on STO generates a high-mobility 2DEG" (F-01); basis of the three-carrier method (E-07); source of the µSTO and nSTO numbers; source of the resistivity and RRR comparison (B-03). Listed twice in the paper as [28] and [37].

## 1. Record

Record check: matches (Crossref, doi:10.1002/smsc.202100087; first author, year, title agree).
Notices on the source: none found.

## 2. Access

Level reached: full text, of the arXiv preprint (arXiv:2110.12032v1), which may differ in detail from the published version. Read at: https://arxiv.org/pdf/2110.12032.

## 3. What the source reports

- System, material or population: PLD SrTaO3 and SrVO3 films on SrTiO3, LSAT and GdScO3; one SrTaO3/SrTiO3 film of 7.6 nm used for the Hall fits.
- Method: DFT band alignment; resistivity, MR and Hall effect; three-carrier Hall model with 6 parameters reduced to 3 by fixing the SrTaO3 and SrTiO3 mobilities.
- Conditions or regime: 2-300 K, to 9 T.
- Main results: SrTaO3/SrTiO3 shows nominal 2 K resistivity ≈ 8×10^-9 Ω cm and RRR ≈ 10,000, which the authors explain as parallel conduction through SrTaO3, an interfacial 2DEG and the SrTiO3 substrate ("effective resistivities on the order of 10^-8-10^-9 Ω cm at 2 K"); SrTaO3 on insulating GdScO3 has ρ ≈ 10^-4 Ω cm, nearly temperature independent; MR rises to 1000% at 1-2 T and reaches "nearly 40,000%" at 9 T; Hall fit gives nSTO ≈ 10^16 cm^-3, 2DEG ≈ 10^13 cm^-2 (1.5×10^13 at 2 K), mobility ≈ 3700 cm² V^-1 s^-1 (2 K); the hole-like band "is chosen to be the 2DEG"; SrTaO3 mobility taken as of order 1 cm² V^-1 s^-1.
- Limitations its authors state: "the multicarrier analysis only gives a semi-qualitative understanding of the different transport channels, and the estimated error in the stated numbers is likely large"; two parameter sets gave "equally good" fits so "it is likely not meaningful to scrutinize the physical origins of the relative changes".

Supporting quotation: "the multicarrier analysis only gives a semi-qualitative understanding of the different transport channels, and the estimated error in the stated numbers is likely large" (Supporting Information, Hall analysis).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Intro, p. 2 | STA on STO generates a high-mobility 2DEG by charge transfer | F-01 |
| p. 5 (2 K resistivity "matches the same order of magnitude previously reported for STA thin films [37]") | previously reported 2 K resistivity of the same order | B-03 |
| p. 5, p. 6 | parallel channels; ohmic junction | B-04 |
| p. 9-10 | three-carrier model; µSTO ≈ 1000 and nSTO literature values | E-06, E-07, E-09 |
| p. 10 | mobility "consistent with previous reports" | E-11, E-14 |

## 5. Alignment

- Same system, material or population? Yes (SrTaO3/SrTiO3 by PLD), though a 7.6 nm film and Nb-doped substrates for I-V.
- Same regime? Yes for the Hall analysis; the source treats it as semi-quantitative.
- Same quantity? The source's fitted 2DEG density is ≈ 10^13 cm^-2 and mobility ≈ 3300-3700; the paper reports ≈ 3×10^13-10^14 cm^-2 and ≈ 3000.
- Experiment or theory, and does the paper treat it as the right one? Experiment plus DFT; the source's 2DEG is inferred from transport and DFT, not measured directly.
- Does the source report the opposite, or a null result? It reports that the low-temperature resistivity is not a film property but the net of three parallel channels, which the paper's Fermi-liquid analysis (B-05, B-06) does not carry through; it reports MR up to ≈ 4×10^4 % at 9 T, 30 times the paper's 1200%; and it cautions that the fitted numbers are semi-qualitative.

## 6. Citation verdict

Supports in part. It supports the existence of an STA/STO conducting interface channel and the three-carrier approach, but not the paper's use of the fitted mobility as an exact quantity, nor treating the film resistivity as intrinsic.

## 7. Consequence

Lowers or conditions E-07, E-11, E-12, B-05, B-06, C-03; supports B-04 and F-01. Changes made in the Phase 3 files, in those blocks.

Citation id in the citations table: C-001
