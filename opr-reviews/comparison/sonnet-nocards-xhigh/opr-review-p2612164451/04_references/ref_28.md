# Reference [28] = [37] Zhang et al., Design and realization of ohmic and Schottky interfaces for oxide electronics, Small Science 2, 2100087 (2021)

**Why it is on the reading list.** High priority in Phase 1; the main outside support for D-01, D-07, D-08 (the three-channel method), B-03 to B-05 (RRR and nominal resistivity) and D-12

## 1. Record

Record check: matches (the same paper is listed twice, as [28] and [37])
Notices on the source: none found (Crossref record; arXiv 2110.12032 opened)

## 2. Access

Level reached: Full text. Read at: https://arxiv.org/abs/2110.12032 (PDF, preprint of the published paper).

## 3. What the source reports

- System, material or population: SrTaO3 and SrVO3 films by PLD on SrTiO3, LSAT and GdScO3 (KrF, 650 C, 4e-6 Torr, 5 Hz).
- Method: rho(T), MR, Hall effect and three-channel (2DEG, STO, film) analysis; band-alignment calculations.
- Conditions or regime: STA/STO: RRR about 1e4, nominal 2 K resistivity about 8e-9 ohm cm, MR nearly 40 000 % at 9 T; three-channel fit only below 30 K for a 7.6 nm film; the hole-like band is assigned to the 2DEG.
- Main results: STA on STO has a nominal resistivity four orders of magnitude lower than SrVO3 at 2 K and a very large RRR; identical STA on insulating GdScO3 has an RRR similar to SrVO3, 'the single-slab-interpretation is not valid'. The three-channel fit gives a 2DEG of about 1.5e13 cm-2 with mobility about 3700 cm2/Vs and n_STO about 1e16 cm-3.
- Limitations its authors state: 'The multicarrier analysis only gives a semi-qualitative understanding ... the estimated error in the stated numbers is likely large'; changes of parameters 'should only be interpreted as order-of-magnitude estimations'.

Supporting quotation: "It is tempting to conclude that the SrTaO3 heterostructure is of much higher quality than the SrVO3. However, growing identical SrTaO3 films on highly insulating GdScO3 reveals a RRR similar to that of SrVO3." (Sec. 2 (Results), before the Hall analysis)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Introduction, p. 2: 'depositing STA on STO generates a high-mobility two-dimensional electron gas ... via interfacial charge transfer [28]' | a high-mobility 2DEG forms by charge transfer | D-01 |
| Sec. III.B, p. 4-5: values 'comparable to values previously reported for high-quality STA thin films [37]'; nominal 2 K resistivity of about 1e-8 ohm cm 'matches the same order of magnitude previously reported ... [37]' | [37] reports high-quality films and the same nominal resistivity | B-04, B-05 |
| Sec. III.B, p. 4: RRR 'serves as a metric for crystalline defect concentration' (no citation attached to this sentence) | RRR is a defect metric; the same reading is applied to the paper's own films | B-03 |
| Sec. III.B, p. 9-10: 'a three-carrier model [28, 60, 61]'; mu_STO about 1000 cm2/Vs cited to [28, 62]; n_STO range cited to [28, 63, 64] | the method and the fixed values are established | D-06, D-07, D-09 |
| Sec. III.B, p. 8: n about 2e21 cm-3 'consistent with previously reported values for STA/STO' and with n_theory [28, 29] | consistent with previous reports | D-03 |

## 5. Alignment

- Same system, material or population? Same system: yes (STA on STO), though grown at 650 C, 4e-6 Torr, 5 Hz rather than 750 C, 3e-5 Torr, 3 Hz.
- Same regime (temperature, scale, geometry, dose, population)? Same regime: partly. [28] fits Hall data only below 30 K for a 7.6 nm film; the paper fits 2-20 K for 11.4 and 32.5 nm.
- Same quantity? Same quantity: the 'nominal' resistivity and RRR, yes, but [28] states that RRR cannot be read as film quality.
- Experiment or theory, and does the paper treat it as the right one? Experiment; the paper treats it as support for the method and values, but [28] calls the numbers semi-qualitative. [28] fixes n_STA at 1.7e22 cm-3 and mu_STA at about 1 cm2/Vs from its own measurements on insulating GdScO3; the paper instead fixes them at the values found at 300 K for its own film on STO.
- Does the source report the opposite, or a null result? The source does not report a null result; it warns against the paper's reading of RRR and against treating the Hall decomposition as quantitative.

## 6. Citation verdict

Supports in part. It supports the existence of a parallel interface channel and gives the same numbers, but it contradicts the paper's reading of RRR as a defect metric and does not endorse a quantitative extraction of mobility.

## 7. Consequence

D-01, B-03 and D-07 rest on this file (verdicts Partially Supported, Unsupported and Contradicted respectively); B-04 and B-05 are Partially Supported because of it.

Citation id in the citations table: C-001
