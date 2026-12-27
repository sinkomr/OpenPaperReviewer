# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) self-consistent Schrödinger-Poisson device electrostatics; (2) point-charge model of a two-level fluctuator; (3) detailed-balance analysis of telegraph signals to obtain detuning lever arms (from [15]); (4) RF-reflectometry charge sensing, conversion to gate-referred shift (from [15]); (5) a model-based inverse search ("triangulation") with synthetic-data validation. Ad hoc items were written for (3), (5), the dipole magnitude that results, the electrostatic simulation, and sign conventions. None were written for (4), which is a standard conversion described in [15].

Core-card items dropped as plainly not applicable: C-CONTROLS 2 (randomization and blinding: no allocation or data collection takes place in this paper) and C-STATISTICS 4 (scatter of plotted data: the paper plots no measured data points).

### Core cards

| Item | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; data are in [15] |
| P-2 | Is the analysis code available, or described precisely enough to rewrite? | C-AVAILABILITY 2 | simulation, search, consistency test (pp.2 to 3, 7 to 8) |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | region bounds (p.4), dipole (p.4), sensor shift (p.3, p.7), αP (p.3) |
| P-4 | Are uncertainties propagated into derived quantities, including model assumptions? | C-UNCERTAINTY 2 | Appendix B, p.3 consistency test |
| P-5 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | αP, Teff, sensor conversion (p.3) |
| P-6 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | synthetic fluctuators (Figs. 3, 7); no known-position defect |
| P-7 | For each headline interpretation, is each ordinary alternative tested by a measurement or calculation, not only argued? | C-CONTROLS 3 | oxide host, vertical orientation, charge-trap alternative (App. A) |
| P-8 | Is each processing step between data and the plotted or quoted result described? | C-PROCESSING 1 | lever-arm extraction (p.3), spline interpolation (App. C) |
| P-9 | Is unprocessed data shown or available for the headline results? | C-PROCESSING 2 | experimental inputs only in [15] |
| P-10 | Do the features a claim rests on survive reasonable changes to processing parameters? | C-PROCESSING 3 | grid spacing, interpolation, uncertainty choices |
| P-11 | For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | 1 nm x 31 nm x 4 nm localization |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | location, oxide host, dipole |
| P-13 | Does each conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | abstract, Conclusion (p.5) |
| P-14 | Does any value lie beyond established limits or far beyond values reported by others? | C-EVIDENCE 4 | dipole 3 to 4 eÅ versus [18] |
| P-15 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | region bounds, dipole values, electron counts |
| P-16 | Can derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | 2.4 mV versus 200 µV; αP conversion; lever-arm bounds |
| P-17 | Does each figure show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 2 to 8 |
| P-18 | Where figures are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3(b), 3(c), 7 |
| P-19 | Is the number of independent units stated, and what counts as one? | C-STATISTICS 1 | one TLF in one device; number of synthetic tests |
| P-20 | Are conclusions based on effect sizes with uncertainties and not only on thresholds? | C-STATISTICS 2 | overlap-of-intervals criterion (p.3) |
| P-21 | Are analysis choices disclosed or fixed in advance? | C-STATISTICS 3 | search box, grid, orientation set, dipole range, noise threshold |

### User concerns

None (standard review).

### Ad hoc items

| Item | Question | Source | Benchmark | Applies at |
|---|---|---|---|---|
| P-22 | Is the localization region a probabilistic confidence region with a stated joint level, as in other electrostatic triangulation? | ad hoc (inverse localization) | [14] Asaad et al., Nature 579, 205 (2020), C-004 | Results p.4 |
| P-23 | Is the localization checked against an independent measurement of position or a defect of known position? | ad hoc (inverse localization) | [14], C-004 | Conclusion p.5 |
| P-24 | Does the scale of the detuning lever arms carry the model for the TLF's effective temperature, with its uncertainty? | ad hoc (detailed-balance analysis) | [15] Ye et al., Phys. Rev. B 110, 235305 (2024), C-001 | p.3 |
| P-25 | Is the inferred dipole compared with measured dipoles of two-level defects in alumina? | ad hoc (dipole magnitude) | [18] Hung et al., Phys. Rev. Applied 17, 034025 (2022), C-002 | p.2, p.4 |
| P-26 | Are geometry, material parameters, mesh and interpolation errors propagated into the simulated observables over the whole search volume? | ad hoc (electrostatic simulation) | JCGM 100:2008 (GUM), not opened: unverified judgement | App. B, App. C |
| P-27 | Are the signs of the simulated and measured lever arms and sensor shift tied to the same labelling of the TLF states? | ad hoc (detailed balance and orientation) | [15], C-001 (state labelling: for ε < 0 the low-energy state is state 0; the higher-signal state is the excited state) | p.3 |

## Part B: Reference triage

Reference records were looked up with `scripts/verify_citations.py` (Crossref and arXiv). The paper's reference list gives authors, journal, volume, page and year but no titles and no DOIs, so DOIs were found by a Crossref search on those fields and then checked by the script (first author and year agree for every one; titles could not be compared because the paper gives none). Result: 34 of 36 references have an identified record; [27] (Cheng and Guo, IEEE QCE 2024) and [35] (JCGM 100:2008) were not looked up (not checked). [22] resolves to arXiv:2311.00084 (NoMoPy: Noise Modeling in Python). Notices found on records: [9] has an Author Correction (doi:10.1038/s41467-023-37548-z); [31] has a correction (doi:10.1038/s41598-020-61788-4); [33] has a correction notice (RMP 95, 025003; the notice itself was not opened). None of these three is leaned on by a claim.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [15] Ye et al., PRB 110, 235305 (2024) | Source of all six experimental inputs, the device, and the TLF's gate dependence | pp.2, 3 (several), Appendix A | matches (doi:10.1103/physrevb.110.235305; preprint arXiv:2401.14541) | none found | high |
| [18] Hung et al., PRApplied 17, 034025 (2022) | Basis for the dipole range searched | p.2 | matches | none found | high (the dipole claim leans on it, and the inferred value is compared with it in Phase 3) |
| [3] Rojas-Arias et al., PRL 136, 027001 (2026) | Prior localization attempt; states dependence on assumptions | p.1 | matches | none found | medium |
| [16] Kępa et al., APL 123, 034005 (2023) | Basis of the point-charge model; prior chemical-potential-shift simulation | pp.2, 3 | matches | none found | medium (also bears on the charge-trap exclusion) |
| [17] Sarabi et al., PRL 116, 167002 (2016) | Basis of the point-charge model | p.2 | matches | none found | medium |
| [14] Asaad et al., Nature 579, 205 (2020) | Prior electrostatic triangulation | p.1 | matches | none found | medium (also the benchmark for P-22, P-23) |
| [8] Ye et al., PRApplied 23, 044063 (2025) | Source for flank-of-peak sensing; active stabilization | pp.1, 3 | matches | none found | low |
| [2] Connors et al., PRB 100, 165305 (2019) | Thin-dielectric link; sensing method | pp.1, 3 | matches | none found | low |

Background, low priority, all matching their records with no notice unless stated: [1], [4], [5], [6], [7], [10], [11], [12] (doi:10.1109/iedm.2003.1269168; the record carries no year), [13], [9] (Author Correction exists, see above). Also [19] to [36]: records matching (first author and year agree), but see the next list: these are never cited. [27] not checked.

Incomplete or placeholder citations, and orphan references:

- References [19] to [36] (18 of 36) appear in the list but are not cited anywhere in the text. Candidates for where they were meant: [34] Stopa (self-consistent simulation), [35] and [36] (GUM and Kacker, uncertainty combination), [32] Dutta and Horn (1/f noise), [19], [20], [26], [31] (defects in superconducting devices). The text as submitted does not say.
- Cross-references: Appendix D and the Fig. 7 caption cite Fig. 6(a) and Fig. 6(b) where Fig. 3(a) appears to be meant.

Relevant work the paper does not cite: none that I can name with a specific source and a reason. (Ref. [15] is cited, and its supplementary pages, which bear on P-24, are part of the preprint arXiv:2401.14541v2 read in Phase 4.)

## Reading list for Phase 4 (after Phase 2)

[15], [18] (high); [3], [14], [16], [17] (medium, each the main outside support for a claim or a benchmark). [8] and [2] not read.
