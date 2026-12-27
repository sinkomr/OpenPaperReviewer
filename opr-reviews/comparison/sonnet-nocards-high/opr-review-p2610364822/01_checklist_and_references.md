# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources: all seven core cards (availability, uncertainty, controls, processing, evidence, consistency, statistics; paths `references/checklists/core/*.md`). **No technique cards installed (ablation).** Concerns from intake: none (standard review).

Techniques used in the paper, all with no card: dc SQUID magnetometry (M(T), M(H)); ac susceptibility on a PPMS; magneto-transport R(T,H,angle); current-voltage curves and critical-current extraction with a voltage criterion; Hall-sensor field calibration; SEM/EDX microstructure; arc and RF melting, rapid cooling and annealing; modelling with a Josephson-array Hamiltonian and the effective-medium (pseudo-phase) model of Rosenblatt et al. [23].

Dropped as not applicable: Controls card item 2 (randomization and blinding; a materials measurement with no allocation or observer judgement); Statistics card item 2 (effect sizes against thresholds; the paper runs no significance tests).

### Items from core cards

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; Ic(H), I-V, M(T), M(H), SEM |
| P-2 | Is the analysis described well enough to repeat (Ic criterion, Tc and TcJ definitions, Hc1J etc., fits of Ic(H))? | C-AVAILABILITY 2 | Secs. II.II, II.III, III |
| P-3 | Does each reported quantity (Tc, TcJ, Hc1, Hc2, Hc1J, Hc2J, Jc, period 24 Oe, xi, kappa) carry an uncertainty and its origin? | C-UNCERTAINTY 1 | Abstract; Secs. II.II, II.III, III |
| P-4 | Are uncertainties propagated into derived quantities (xi, kappa, E_J, lambda_j, mean contact diameter)? | C-UNCERTAINTY 2 | Eqs. 6-18, 32-37, 52, 59-62 |
| P-5 | Is the calibration of each instrument described (Hall sensor, magnet residual field, SQUID and ac-susceptibility normalization, voltage and current measurement)? | C-UNCERTAINTY 3 | Sec. II.III (Hall sensor, 0.21 Oe), Figs. 1-6 |
| P-6 | Is there a control comparison in which the effect should be absent (for example the oscillation absent in a sample or temperature where there is no weak-link network; a pure-Cu or pure-Nb reference)? | C-CONTROLS 1 | Ic(H) oscillations; double transition |
| P-7 | For each headline interpretation, is each ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | oscillations as quantum interference; TcJ as Josephson coupling; Tc suppression by dissolved Cu |
| P-8 | Is each step between raw data and plotted or quoted result described (normalization, onset criteria, reading of characteristic fields, Ic extraction, fit)? | C-PROCESSING 1 | Figs. 1-18; Eqs. 45-56 |
| P-9 | For the headline result, is the unprocessed data shown or available next to the processed version? | C-PROCESSING 2 | Ic(H) is not in the PDF; I-V in Figs. 16-18 |
| P-10 | Do the features the claims rest on (24 Oe oscillation, TcJ kinks, field values) survive reasonable changes to the criterion and the fit? | C-PROCESSING 3 | Eq. 55 (exponent 2 instead of 1/2); 1e-7 V criterion |
| P-11 | For each tier-3 claim, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | oscillations; "unprecedented"; 3D Josephson array |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | double transition; oscillations; 3D array |
| P-13 | Does each conclusion in the abstract and final sections match a specific result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; Secs. IV, V |
| P-14 | Does any quoted or plotted value lie beyond an established limit or far beyond others' best values (for example Nb Hc2, Hc1, kappa, Jc)? | C-EVIDENCE 4 | Hc2 = 15 kOe, Hc1 = 400 Oe, kappa = 2.86 |
| P-15 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | TcJ (text vs Figs. 1-6); grain size; sample name in Fig. 12; annealing time |
| P-16 | Can derived numbers be recomputed from the inputs given? | C-CONSISTENCY 2 | Eqs. 5, 8, 10, 13, 14, 17, 18, 20, 26, 32-37, 48, 52, 59-62; Table 1 |
| P-17 | Does each figure show what the text says, with axes, units, scales? | C-CONSISTENCY 3 | Fig. 9 axis; Figs. 7-8; Figs. 16-18; missing Ic(H) figure |
| P-18 | Where figures are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 3-6, 14-15, 16-18; Figs. 12-13 |
| P-19 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | two samples out of more than 50 |
| P-20 | Are analysis choices (which curves are shown, fit parameters, criteria, exclusions) fixed in advance or disclosed? | C-STATISTICS 3 | Ic(H) fit; H1 = 15 Oe; exponent; shown I-V curves |
| P-21 | Is scatter consistent with the stated measurement (noise against the 1e-7 V criterion; smoothness of plotted data)? | C-STATISTICS 4 | Figs. 14b, 17, 18 |

### Ad hoc items (technique with no card; at most five per technique)

| # | Question | Source | Benchmark | Where |
|---|---|---|---|---|
| P-22 | Is Ic defined by an electric-field criterion (voltage over a stated tap spacing) and is the criterion large compared with the noise? | ad hoc | C-003 (Talantsev, threshold electric-field criterion) | Figs. 16-18, Jc values |
| P-23 | Is the field-sweep protocol (direction, step, dwell, history before the measurement) stated so that magnet remanence and flux relaxation cannot generate structure on the scale of the 24 Oe period? | ad hoc | unverified judgement (no source opened) | Ic(H) |
| P-24 | Is the self-field of the transport current (up to several hundred mA in a 2 mm strip) and Joule heating in the Cu matrix and contacts small against the field step and the temperature stability needed? | ad hoc | unverified judgement | Figs. 16-18 |
| P-25 | Is the Hall-sensor calibration (sensitivity, offset, linearity, resolution, current used, mounting position relative to the sample) documented so that the field-axis uncertainty can be set against the 24 Oe period? | ad hoc | unverified judgement | Sec. II.III |
| P-26 | Does the two-step transition behave as the weak-link picture requires: the upper transition nearly field independent, the lower strongly field and amplitude dependent? | ad hoc | C-005, C-006 (abstracts of refs. 34, 35) | Figs. 1-6 |
| P-27 | In the Josephson-array model, are the fit parameters fixed independently of the data fitted, and is the plotted function the one defined in the model? | ad hoc | unverified judgement | Eqs. 45-56 |
| P-28 | Are grain diameter, spacing and areal number density mutually consistent with the Nb volume fraction? | ad hoc | geometry (logic) | Sec. II.I; Conclusion |

(P-27 and P-28 are logic items with no outside benchmark.)

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on the 22 references that have a DOI or can be given one (input saved in the work folder), plus Crossref searches for the rest. Result: 21 matches; one lookup (ref. 18) failed on a rate limit and was repeated by hand (record matches). No correction, expression of concern or retraction was seen on any record.

### Priority references

| Ref. | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] de Almeida, Aguiar, Passos, J. Electr. Electron. Eng. 3(2), 01-10 (2024) | source of all microstructure numbers (d_m, D_m, density), of the SEM images (cited as "Ref. [18]" in the captions), the "cocoon effect", and of the preparation route | Secs. I, II.I, III, IV | matches: title and authors found as SSRN record doi:10.2139/ssrn.4797006 and as arXiv:2309.06385 (opened). The journal DOI could not be looked up. | none found | high |
| [23] Rosenblatt et al., AIP Conf. Proc. 58, 33 (1980); (a)-(f) | theoretical basis of Eqs. 38-46 and of Ic(H) | Secs. I, III, V | (c) Rev. Phys. Appl. 9, 217 (1974) matches (doi:10.1051/rphysap:0197400901021700, Crossref); the AIP proceedings and the other items: not checked (no identifier) | none found | high |
| [1] Kamerlingh Onnes, Leiden Commun. 120b, 124c, 159 (1911, 1922) | source of Tc(Nb, bulk) = (9.25 +- 2.02) K | Sec. II.I; Sec. III | not checked (no identifier); content of the Leiden communications cannot be confirmed here | none found | high (source of a key number) |
| [24] Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977) | solubility, microstructure and the origin of superconductivity in Cu-Nb; basis for sample preparation claims | Secs. II.I, II.II | matches (doi:10.1063/1.323725) | none found | medium (read in Phase 3 because it bears on the percolation alternative) |
| [34] Wen et al., PRL 82, 410 (1999); [35] de Lima et al., Europhys. Lett. 51, 174 (2000) | support for the double transition as Josephson coupling in HTSC | Sec. II.II | match (doi:10.1103/PhysRevLett.82.410; doi:10.1209/epl/i2000-00528-3) | none found | medium |
| [36] Deutscher and de Gennes, in Superconductivity (Parks), 1969 | source of vF, xi(T), proximity-effect statements, "two peaks - two falls" | Secs. II.II, III | not checked (book chapter, no identifier) | none found | medium |
| [47] Bean and Livingston, PRL 12, 14 (1964) | cited as "the Bean Model" | Sec. III | matches (doi:10.1103/PhysRevLett.12.14); the work it is cited for would be Bean, PRL 8, 250 (1962), record found (doi:10.1103/PhysRevLett.8.250) | none found | medium |
| [18] Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) | cited for intrinsic granularity in layered perovskites; the captions say "Shown in Ref. [18]" for the SEM photographs | Sec. I; Sec. II.I captions | matches as a record (doi:10.1016/j.ijhydene.2012.09.141, Crossref); the title is about a fuel-cell anode | none found | medium (use does not match the title) |
| [44] Lawrence and Doniach, Proc. 12th LT Conf. (1971) | basis of the Hamiltonian (Eq. 27) | Sec. III | not checked (no identifier) | none found | low |

### Other references (background, low priority)

[2] Onnes and Tuyn; [3] Flokstra et al.; [4] Chen et al.; [5] Gedik; [6] Barba-Ortega et al.; [7] Drees et al.; [8] Bozat and Gedik; [11] Miyata et al.; [14] Fihey et al.; [17] Bednorz and Mueller; [19] Buisson et al.; [20] Abilio et al.; [21] Itzler et al.; [25] Li et al.; [26] Tsuei et al.; [30] Josephson; [32] BCS; [39] Blatter et al.; [45] Chen and Goldfarb; [46] Araujo-Moreira et al.: records match (3, 4, 5, 6, 8, 11, 14, 17, 19, 20, 21, 25, 26, 30, 32, 39, 45, 46 checked by `verify_citations.py` or Crossref). Not checked (no identifier or not a scholarly record): [2], [7], [9] (conference talk), [10] (news item), [12] (newsletter), [13] (book), [15] (book chapter), [22] (PhD thesis; never cited in the text), [27]-[29], [31], [33], [37], [38], [40], [41], [42] (web page), [43]. Records that do not match: none found; ref. [18] and ref. [47] are cited for something their title does not suggest (see above).

### Incomplete or placeholder citations in the text

- "Ref. [XX]" appears 11 times (phase diagram of Cu20wt%Nb, Ic(H) oscillation figure and its inset, M(H) of Cu10wt%Nb); "figure 26", "figure 19", "graph 25", "graph 15" are mentioned but no such figures exist (the PDF has Figs. 1-18).
- "Shown in Ref. [18]" under the SEM photographs; the opened ref. [16] contains those images.
- Ref. [22] is in the list and not cited. Ref. [1] is cited for a Nb value that the Leiden communications of 1911-1922 would not be expected to hold (recollection, unverified; see Phase 4).

### Relevant work the paper does not cite

- Finnemore, Stromberg and Swenson, "Superconducting Properties of High-Purity Niobium", Phys. Rev. 149, 231 (1966), doi:10.1103/PhysRev.149.231 (record found in Crossref, not opened): standard source for the critical fields and kappa of pure Nb that the paper compares with in Sec. II.II. A reader expects it next to refs. [36], [38]. Unverified beyond the record.
- E. F. Talantsev, "On the fundamental definition of critical current in superconductors", arXiv:1707.07395 (opened): states the electric-field criterion normally used to define Ic; the paper uses a bare 1e-7 V criterion.
- Kubo, arXiv:2410.18365 (opened): gives pure-Nb Bc1(0) = 185 mT, kappa = 0.8, xi0 = 45 nm, Tc = 9.2 K, against which the paper's Hc1, kappa and xi can be set.
