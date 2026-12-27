# Reference [28] (= [37]): Zhang et al., Design and realization of ohmic and Schottky interfaces for oxide electronics, Small Sci. 2, 2100087 (2021)

**Why it is on the reading list.** High priority in Phase 1: basis of the three-carrier method, the claimed interfacial 2DEG and the RRR and resistivity benchmarks; B-07, D-06, D-07, D-11 and D-12 lean on it. Refs. [28] and [37] are one paper listed twice.

## 1. Record

Record check: matches. Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv 2110.12032 accepted-manuscript version). Read at: https://arxiv.org/pdf/2110.12032.

## 3. What the source reports

- System: SrTaO3 and SrVO3 films on STO, with controls on insulating LSAT and GdScO3; PLD at 650 C, 4e-6 Torr.
- Method: DFT band alignment; van der Pauw transport, MR, Hall; three-carrier Hall modelling (in the supplement); the total conductance is written as the sum of channels, G_total = G_STO + G_2DEG + G_STA.
- Results: SrTaO3 on STO has RRR ~10^4 and rho(2 K) ~ 8e-9 ohm cm; the same film on GdScO3 has RRR similar to SrVO3 and rho ~ 1e-4 ohm cm, "which indicates that the single-slab-interpretation is not valid"; the effective resistivities of the parallel channels are "10-8 -10-9 ohm cm at 2 K"; MR reaches 1000% at 1-2 T and nearly 40,000% at 9 T; Rxy is non-linear; the hole-like band "is chosen to be the 2DEG"; a hole-like response could also come from "portions of the Fermi surface with negative curvature"; fit n_STO ~ 1e16 cm^-3, n_2DEG ~ 1e13 cm^-2, "mobilities ... several thousand".
- Stated limits: "To fully explain this behavior requires more complex transport models."

Supporting quotation: "growing identical SrTaO3 films on highly insulating GdScO3 reveals a RRR similar to that of SrVO3. This indicates that the single-slab-interpretation is not valid." (Sec. 2)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "depositing STA on STO generates a high-mobility 2DEG ... via interfacial charge transfer [28]" (p. 2) | charge transfer creates the 2DEG | D-12 |
| "...ohmic junction at the STO/STA heterointerface [37]" (p. 5) | parallel channels | B-07 |
| RRR and rho(2 K) "match the same order of magnitude previously reported [37]" (p. 5) | benchmark | B-05 |
| three-carrier model [28, 60, 61], mu_STO = 1000 [28, 62], n_STO [28, 63, 64] (pp. 9-10) | method and parameter values | D-06, D-07, D-09 |

## 5. Alignment

- Same system? Yes: STA on STO. Growth differs (650 C and 4e-6 Torr in [28], 750 C and 3e-5 Torr here).
- Same quantity? Yes for rho, RRR, n_STO and the model.
- Experiment and theory: transport experiment with DFT support. The source treats the hole-like 2DEG assignment as a choice supported by plausibility, which this paper states as a finding.
- The source reports the opposite for any "film-only" reading of RRR and rho(2 K), and uses an insulating-substrate control to show it; this paper has no such control.

## 6. Citation verdict

Supports in part: the existence of parallel substrate and interface conduction and the three-carrier framework are supported; "generates a high-mobility 2DEG" is an inference in the source (DFT plus transport), not a spectroscopic observation; and the source shows that RRR and rho(2 K) of STA/STO are not properties of the film alone.

## 7. Consequence

D-12 Partially Supported; B-03 and B-10 are Unsupported on the source's own statement that a single-slab reading is not valid; B-07 receives support for the existence of parallel channels; D-07's "hole-like" assignment is a model choice in the source as well.

Citation id in the citations table: C-003
