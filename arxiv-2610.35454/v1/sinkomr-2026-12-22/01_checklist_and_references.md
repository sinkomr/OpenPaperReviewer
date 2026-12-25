# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: PLD film growth, HRTEM, XPS, PEC (J-V, poling, Mott-Schottky), KPFM, UV-vis. Ad hoc items written for HRTEM, XPS, PEC and KPFM.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available, and is the analysis described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, and is calibration described? | C-UNCERTAINTY | J-V, SPV, d-spacing, N_d |
| P-3 | Is there a control in which the effect should be absent (poled bare TiO2; non-polar shell)? | C-CONTROLS | Figs. 3, 4 |
| P-4 | Are ordinary alternatives to ferroelectricity tested by measurement? | C-CONTROLS | discussion |
| P-5 | Are processing steps (Tauc, XPS fit, M-S fit) described? | C-PROCESSING | Figs. 1e, 2b, 3a |
| P-6 | Is the evidence in proportion to each tier-3 claim, with independent lines? | C-EVIDENCE | abstract, conclusion |
| P-7 | Does any value exceed an established limit? | C-EVIDENCE | 1.9 mA cm⁻² |
| P-8 | Are samples and values the same everywhere; do figures show what the text says? | C-CONSISTENCY | whole paper |
| P-9 | Is the number of independent samples stated, with scatter? | C-STATISTICS | J-V, KPFM |
| P-10 | Is the d-spacing compared with a stated cubic reference and an uncertainty, with an internal calibration? Benchmark: cubic SrTiO3 a = 3.905 Å [C-004] | ad hoc (HRTEM) | Fig. 1g |
| P-11 | Is the O 1s 531-532 eV component treated with the known ambiguity between hydroxyls and vacancies? Benchmark: Idriss 2021 [C-006] | ad hoc (XPS) | Fig. 1e |
| P-12 | Is the photocurrent compared with the AM 1.5G limit for the band gap, or checked by IPCE integration? Benchmark: reviewer integration of the ASTM G173 reference spectrum | ad hoc (PEC) | Fig. 3c |
| P-13 | Is ferroelectricity shown by a polarization measurement (PFM hysteresis, P-E loop), as polarization imaging did for strained SrTiO3 films (Haeni et al.)? Benchmark: [C-005] | ad hoc (ferroelectrics) | Sect. 1 |
| P-14 | Does KPFM compare poled states of the same sample, with a stated sign convention and illumination? Unverified judgement: no benchmark source opened | ad hoc (KPFM) | Fig. 4 |

No core card was dropped.

## Part B: Reference triage

Records of the 31 references were checked with `scripts/verify_citations.py` (refs 1-29 and 31 from the DOIs printed; ref 30 from the DOI of its Nature Reviews Methods Primers record). All 31 matched on first author and year. Titles are not printed in the reference list, so they could not be compared. No retraction or expression of concern was returned; ref 4 carries an erratum.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 15 Wu 2017 | benchmark; basis of the whole concept; numbers | pp. 4-5, 12-13 | matches | none | high |
| 27 Haeni 2004 | theoretical basis of strain ferroelectricity | p. 11 | matches | none | high |
| 28 Assavachin 2025 | basis for vacancy-dipole alternative | p. 12 | matches | none | high |
| 17 Yu 2021 | vacancy-polarization synergy | pp. 4, 12 | matches | none | medium |
| 24 Feng 2008 | cited as the authors' previous growth method | p. 6 | matches | none | medium |
| 25 Vasquez 1992 | XPS reference energies | p. 6 | matches | none | medium |
| 23 Ho 2023 | novelty statement | p. 5 | matches | none | medium |
| 12, 14, 26 | band gaps, growth method | pp. 6-7 | match | none | medium |
| 31 Xie 2017 | prior macroscopic poling work | p. 12 | matches | none | low |

Background, low priority: 1-11, 13, 16, 18-22, 29, 30.

- **Incomplete citations:** entry [9] contains the volume and pages of [10] ("114, 9890-9918"); entry [26] gives no article number.
- **Uncited relevant work:** a hydrothermal TiO2/SrTiO3 core-shell nanowire photoanode study (Rare Metals, doi:10.1007/s12598-019-01221-6, 0.78 against 0.38 mA cm⁻² at 1.23 V) is a second point of comparison a reader would expect [C-011]. Pertsev et al. (Phys. Rev. B 61, R825) on the strain phase diagram of SrTiO3 films bears directly on the strain argument [C-007].
