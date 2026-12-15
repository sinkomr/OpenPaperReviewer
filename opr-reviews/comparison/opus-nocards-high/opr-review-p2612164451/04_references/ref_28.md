# Reference [28] (= [37]): J. Zhang et al., Design and realization of Ohmic and Schottky interfaces for oxide electronics, Small Science 2 (2021)

**Why it is on the reading list.** High priority in Phase 1: theoretical basis of the STA/STO 2DEG, source of the three-carrier method and of the fixed mu_STO, comparison for RRR and rho(2 K). Main outside support for E-09.

## 1. Record

Record check: matches (doi:10.1002/smsc.202100087). Listed twice in the paper, as [28] and [37].
Notices on the source: none found.

## 2. Access

Level reached: full text (accepted manuscript with Supporting Information). Read at: https://arxiv.org/abs/2110.12032 (PDF https://arxiv.org/pdf/2110.12032).

## 3. What the source reports

- System: SrTaO3 and SrVO3 films (PLD, 650 C, 4e-6 Torr) on SrTiO3, and on insulating GdScO3 and LSAT as controls; DFT band alignment.
- Method: rho(T), MR, Hall to 9 T and 2 K; three-carrier Drude fit of R_xy.
- Main results: charge transfers from SrTaO3 into SrTiO3 (Ohmic interface). STA/STO shows RRR ~10,000, nominal rho of 1e-8 to 1e-9 Ohm cm at 2 K, MR to ~40,000 %, non-linear Hall. Identical STA on GdScO3 has RRR like SrVO3 and rho ~1e-4 Ohm cm nearly temperature-independent, so "the single-slab-interpretation is not valid". Three-carrier fit: mu_STO "of the order of 1,000 cm2V-1s-1" taken as fixed, mu_STA ~1 cm2/Vs (from the GdScO3 control), hole-like band assigned to the 2DEG "despite no physical hole-like pockets"; n_STO ~1e16 cm^-3, n_2DEG ~1e13 cm^-2, mobilities "several thousand".
- Limitations its authors state: "the multicarrier analysis only gives a semi-qualitative understanding of the different transport channels, and the estimated error in the stated numbers is likely large."

Supporting quotation: "growing identical SrTaO3 films on highly insulating GdScO3 reveals a RRR similar to that of SrVO3. This indicates that the single-slab-interpretation is not valid." (main text, p. 4)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. I p. 2 | STA on STO forms a high-mobility 2DEG by charge transfer | F-01 |
| Sec. III.B p. 4 [37] | RRR ~3897 comparable to "high-quality STA thin films" | B-04 |
| Sec. III.B p. 5 [37] | rho(2 K) ~1e-8 Ohm cm; ohmic junction | B-05, B-07 |
| Sec. III.B p. 8 | n consistent with STA/STO reports | E-03 |
| Sec. III.B pp. 9-10 | three-carrier model; mu_STO ~1000; n_STO range | E-06, E-08, E-09 |

## 5. Alignment

- Same system: yes (STA on STO), at a lower growth pressure (4e-6 vs 3e-5 Torr).
- Same regime: yes, 2-300 K, to 9 T.
- Same quantity: yes for RRR, rho, Hall.
- Experiment and theory: both; the paper uses both correctly for the charge transfer.
- Opposite or null result: on the film-quality reading of RRR, yes: the source's own control shows the high RRR is not a property of the STA film. It also fixed mu_STA from an insulating-substrate control (~1 cm2/Vs), not from room-temperature Hall, and called the multi-carrier numbers semi-qualitative.

## 6. Citation verdict

Supports in part: it supports the charge transfer, the nominal resistivity and the three-carrier framework, but its GdScO3 control contradicts reading RRR ~3900 as evidence of "high-quality STA thin films", and it presents the hole-like 2DEG assignment as semi-qualitative.

## 7. Consequence

B-04 Contradicted; E-03 Unsupported (no measured STA n on STO here); E-05 and E-09 use its "no physical hole-like pockets" caveat. Changes are in the Phase 3 files as written.

Citation id in the citations table: C-002
