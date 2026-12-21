# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review), so there are no `user` items.

Techniques that matter to the headline claims:

- T1, transient XUV reflection–absorption spectroscopy (HHG probe, grazing incidence);
- T2, DFT band structure and BSE (OCEAN) excited-state state-filling modelling of core-level spectra;
- T3, singular value decomposition of transient spectra;
- T4, coherent-phonon analysis (oscillation fit, FFT, phase).

Ad hoc items were written for all four.

### Core-card items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2–4 available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis code (SVD, fits, modified OCEAN) available, or described well enough to reimplement? | C-AVAILABILITY 2 | Supp. Notes 3–4 |
| P-3 | Does each reported quantity (τ values, ~0.4 eV shift, 270 fs, 4.1×10²¹ cm⁻³, Eh/Ee cutoffs) carry an uncertainty with its origin stated? | C-UNCERTAINTY 1 | Figs. 2d, 3d, 4a; p. 4 |
| P-4 | Are uncertainties carried into derived quantities (carrier density, cutoff differences of 0.6 eV)? | C-UNCERTAINTY 2 | p. 4, p. 9 |
| P-5 | Is the energy axis calibrated, and is the XUV spectral resolution stated? | C-UNCERTAINTY 3 | Figs. 2–3, S3 |
| P-6 | Is there a measurement in which the claimed effect should be absent (e.g., below-gap pump, low fluence, different spectral region for oscillations)? | C-CONTROLS 1 | Figs. 2–4 |
| P-7 | Were steps taken against expectation (e.g., cutoffs chosen by a stated criterion rather than by eye)? | C-CONTROLS 2 | Figs. 2b, 3b |
| P-8 | Are ordinary alternatives to each headline interpretation tested by measurement (population decay vs thermalization; electron vs hole origin of the Se crossing; BGR vs hole origin of the oscillation)? | C-CONTROLS 3 | pp. 6–11 |
| P-9 | Is each processing step (averaging windows, background before FFT, SVD weighting, normalization of lineouts) described with parameters? | C-PROCESSING 1 | Figs. 2–4, S2 |
| P-10 | Are unprocessed spectra shown or available beside the processed ones? | C-PROCESSING 2 | Figs. 2a, 3a |
| P-11 | Do the features survive changes to processing (averaging window, fit range, number of SVD components)? | C-PROCESSING 3 | Figs. 2d, 3d, 4 |
| P-12 | For the tier-3 claim (photodynamics "dominated by charge transfer between metallic sites"), is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | abstract |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Does each abstract and conclusion statement correspond to a specific result, no more strongly stated? | C-EVIDENCE 3 | abstract; pp. 11 |
| P-15 | Does any value lie beyond an established limit (e.g., excitation density relative to cluster density) without comment? | C-EVIDENCE 4 | p. 4 |
| P-16 | Are the same values used everywhere (cutoffs, periods, frequencies, assignments)? | C-CONSISTENCY 1 | Figs. 2b caption vs text; Fig. 4a vs text |
| P-17 | Can derived numbers be recomputed (period ↔ frequency, carrier density, cutoff differences)? | C-CONSISTENCY 2 | pp. 4, 9, 10 |
| P-18 | Does each figure show what the text says it shows? | C-CONSISTENCY 3 | Figs. 1c, 3d, 4a |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2a/S2c, 2b, 3b |
| P-20 | Is the number of independent samples (crystals, runs) stated? | C-STATISTICS 1 | Supp. Note 1 |
| P-21 | Are analysis choices (which delays shown, which windows averaged, which cutoffs) disclosed and justified? | C-STATISTICS 3 | Figs. 2b, 3b, 4a |
| P-22 | Is the scatter in kinetic traces consistent with the quoted uncertainties and with the noise level? | C-STATISTICS 4 | Figs. 2d, 3d, 4a |

Dropped: C-STATISTICS 2 (effect sizes against significance thresholds). The paper uses no significance tests, so the item does not apply.

### Ad hoc items

| Item | Question | Technique | Benchmark source | Where it applies |
|---|---|---|---|---|
| P-23 | Are the instrument response and time zero stated and determined independently (e.g., in a reference gas or a known sample)? | T1 | Adelman et al. 2025 [C-006], who obtain "the zero-delay and the instrument response of 6.4(5) fs" from a parallel neon measurement; Molesky et al. 2021 [C-012] state an IRF of ~50 fs | Figs. 2d, 3d, 4a |
| P-24 | Is the carrier density derived from stated absorption and reflectance values, and is the regime (Auger, density dependence) discussed or tested by fluence dependence? | T1 | Molesky et al. 2021 [C-012] (density "estimated … using tabulated reflectance and absorption coefficient values"; Auger excluded by its timescale at that density); Adelman et al. 2025 [C-006] | p. 4, p. 16 |
| P-25 | When the measurement is a reflectivity, is the computed spectrum converted to reflectivity (Fresnel, at the experimental angle) before comparison? | T1/T2 | Klein et al. 2023 [C-007] (OCEAN absorption converted to a reflectivity spectrum for comparison with a measured reflectivity, SI) | Figs. 2b, 3b, S3 |
| P-26 | Is the XUV probe depth compared with the pump absorption depth, and are surface effects considered? | T1 | unverified judgement (no benchmark source opened) | Supp. Note 2 |
| P-27 | Is a single carrier distribution used consistently for all edges probed at the same delay, as a state-filling model implies? | T2 | unverified judgement (matter of model logic; no benchmark source opened) | Figs. 2b, 3b, S4, S5 |
| P-28 | Is agreement between computed and measured spectra quantified (residuals, a goodness-of-fit metric, parameter scan), and are the free parameters stated? | T2 | unverified judgement (no benchmark source opened) | Figs. 2b, 3b |
| P-29 | Are SVD components assigned to physical processes only after a rotation or target/global model, rather than taken as physical spectra? | T3 | Adelman et al. 2025 [C-006] (SVD used, then a fitted kinetic model, Eq. 1) | Supp. Note 3 |
| P-30 | Is the coherent-phonon phase extracted by a fit with uncertainty, referenced to an independently known time zero, before a DECP or ISRS assignment is made? | T4 | Zeiger et al. 1992 [C-005] (DECP gives cos(ω0t) "where t=0 is the time of arrival of the pump pulse peak"); Adelman et al. 2025 [C-006] (phase −0.05(2)π) | Fig. 4a, p. 10 |
| P-31 | Is the FFT given with frequency resolution, background subtraction and noise floor, and is the assigned frequency compared with computed or measured phonon frequencies? | T4 | Shih & Berkelbach 2024 [C-003] (DFT phonon bands; twisting modes are the three lowest optical modes) | Fig. 4b, p. 10 |

## Part B: Reference triage

Record checks were made in this run by `verify_citations.py` on DOIs found through Crossref bibliographic search. All 41 main-text references and four Supplementary references were looked up; 44 records match. Ref. 11 failed to resolve in the script, but Crossref search returned a matching record (year 2025 online against 2026 as cited). Ref. 19 carries a Crossref "correction" update record.

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| 5 | Zhong et al., Nano Lett. 18, 1483 (2018) | source of a number (measured gap compared with DFT; SI ref. 6 for the carrier density) | p. 3–4; SI p. 16 | matches (doi:10.1021/acs.nanolett.7b05278) | none found | high |
| 18 | Lee et al., Adv. Mater. 31, 1903209 (2019) | sole support for the mode assignment (twisting, 1.69–5.25 THz) and one of three for DECP vs ISRS | p. 10 | matches (doi:10.1002/adma.201903209) | none found | high |
| 37 | Zeiger et al., PRB 45, 768 (1992) | theoretical basis of the cosine-phase DECP criterion | p. 10 | matches | none found | high |
| 39 | Adelman et al., PRB 111, 184315 (2025) | sole support for "DECP is hole-mediated" | p. 10 | matches | none found | high |
| 33 | Klein et al., JPCC 127, 1077 (2023) | basis of the excited-state BSE method | p. 6; SI p. 18 | matches | none found | high |
| 24 | Shih & Berkelbach, JCP 160, 204705 (2024) | one of several supports for the band structure (VBM Γ, CBM T) | p. 4; p. 3 | matches | none found | medium |
| 38 | Stevens et al., PRB 65, 144304 (2002) | one of three supports for DECP vs ISRS | p. 10 | matches | none found | medium |
| 34 | Molesky et al., JPCC 125, 9319 (2021) | support for the state-filling interpretation | p. 6, p. 8 | matches | none found | medium |
| 35 | Rossi et al., Commun. Mater. 6, 191 (2025) | sole support for the BGR mechanism | p. 7 | matches | none found | medium |
| 36 | Clancy et al., PRB 86, 195131 (2012) | source of a number (Se 3d spin–orbit spacing ~1 eV) | p. 8 | matches | none found | medium |
| 27 | Zong et al., Nat. Rev. Mater. 8, 224 (2023) | support for the claim that XUV separates electron and hole dynamics | p. 4 | matches | none found | medium |
| 30, 31, 32 | OCEAN papers (Gilmore 2015; Vinson 2022; Vinson 2011) | basis of a method | p. 6 | match | none found | medium |
| 6 | Kim et al., APL 116, 201109 (2020) | background (optical studies of Re6Se8Cl2); relevant to the Auger alternative | p. 2 | matches | none found | medium |
| 17 | Tulyagankhodjaev et al., Science 382, 438 (2023) | sole support for background claims (quasi-ballistic exciton transport, "exceeding Si") and for significance | pp. 2–3 | matches | none found | medium |
| 9 | Telford et al., Nano Lett. 20, 1718 (2020) | background (superconductivity) | pp. 2, 11 | matches | none found | low |
| 16 | Li et al., PR Applied 18, 064067 (2022) | sole support for "have demonstrated significant thermoelectric performance" | p. 2 | matches | none found | low |
| 22, 23 | Liu et al., ACS Nano (2022); Du et al., ACS AMI (2022) | supports for "intrinsically strong electron–phonon interactions in superatomic crystals" | p. 2 | match | none found | low |
| 26 | Xiong et al., Adv. Sci. 12, e06807 (2025) | one of three supports for "enhanced thermal transport properties" | p. 3 | matches | none found | low |
| SI 3, SI 4, SI 5 | Liu et al. JPCL 2023; Kim et al. Sci. Adv. 2024; Mendes et al. JACS 2025 | basis of the instrument | SI p. 16 | match | none found | medium |
| SI 7 | Géneaux et al., Opt. Express 29, 951 (2021) | basis of the edge-pixel referencing | SI p. 17 | matches | none found | low |

Background, low priority, records checked: refs. 1–4, 7, 8, 10–15, 19–21, 25, 28, 29, 40, 41, SI 1, SI 8–14 (SI 8–14 duplicate main refs. 28–33 or PBE; SI 2 has no DOI and was not checked).

- Ref. 11 (Xie et al.): the record matched by search gives an online year of 2025, cited as 2026; the volume and article number agree.
- Ref. 13 (Ong et al.): online in 2016, cited as 2017; the volume and pages agree.
- Ref. 4 (Li et al.): online in 2025, cited as 2026; the volume and article number agree.
- Ref. 19 (Xing et al., PRX 2022): carries a Crossref "correction" record dated 2023-09-13. It supports only a background sentence, so nothing here leans on it.

### Incomplete or placeholder citations

- Refs. 40 (Li et al., JCP 2020) and 41 (Mozafari & Stafström, JCP 2013) are in the list but never cited in the text.
- The source of the BSE dielectric constant (21.8 at 293 K, SI p. 18) is not cited.
- The carrier density cites Zhong et al. (SI ref. 6) without the absorption coefficient used.

### Relevant work not cited

- No specific uncited source is needed. The paper cites Shih & Berkelbach [24], who give in-plane effective masses (m*e = 1.26 m0, m*h = 0.61 m0). Those masses bear directly on the flat-CB claim, but the paper does not use them (see B-claims).

## Reading list for Phase 4 (fixed at the end of Phase 2)

See `02_claims_registry.md`.
