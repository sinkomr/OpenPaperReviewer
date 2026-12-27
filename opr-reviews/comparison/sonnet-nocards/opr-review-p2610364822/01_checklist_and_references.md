# Phase 1: Checklist and reference triage

## Part A: Checklist

Cards selected: all seven core cards (`checklists/core/availability.md`, `uncertainty.md`, `controls.md`, `processing.md`, `evidence.md`, `consistency.md`, `statistics.md`). No technique cards installed (ablation). No user concerns (standard review).

Techniques used in the paper, all with no card: arc and RF levitation melting of Cu-Nb alloys and annealing; scanning electron microscopy (backscatter); SQUID dc magnetisation (M(T) ZFC/FC, M(H) loops); ac susceptibility; ac and dc magnetotransport with a voltage-criterion critical current; Hall-sensor field calibration; interpretation as a Josephson junction array (effective-medium model of Rosenblatt et al.); extraction of GL and BCS length scales.

Citations C-001 to C-009 are listed in `citations.json`.

### Items from core cards

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Is the data behind the main results available and located? | C-AVAILABILITY 1 | whole paper; "Data and code" |
| P-2 | Is the analysis described well enough to redo it (fits, field-calibration, Ic extraction)? | C-AVAILABILITY 2 | Eq. 45-62, Ic extraction |
| P-3 | Does each reported quantity carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Hc1J etc., Tc, TcJ, Ic, Jc, xi, kappa, period 24 Oe |
| P-4 | Are uncertainties carried into derived quantities (xi, lambda, kappa, a, E_J)? | C-UNCERTAINTY 2 | Eq. 6-18, 31-37, 56-62 |
| P-5 | Is calibration (magnetometer, ac susceptometer, Hall sensor, thermometry, voltage criterion) described? | C-UNCERTAINTY 3 | Sec. II.III |
| P-6 | Is there a control in which the effect should be absent (pure Nb, pure Cu, non-granular sample, sample with shell removed)? | C-CONTROLS 1 | oscillation, double transition |
| P-7 | Randomisation/blinding/pre-fixed analysis? | C-CONTROLS 2 | Ic(H) selection and fit |
| P-8 | Is each ordinary alternative for the headline interpretations tested by a measurement? | C-CONTROLS 3 | double transition, oscillation, phase randomisation |
| P-9 | Is every processing step between raw data and plotted result described? | C-PROCESSING 1 | M(H) background, ac data, I-V baselines |
| P-10 | Is unprocessed data shown or available alongside processed data? | C-PROCESSING 2 | Ic(H) |
| P-11 | Do the features survive reasonable changes in processing (criterion voltage, background)? | C-PROCESSING 3 | Ic criterion 1e-7 V; Hc1J etc. |
| P-12 | Is the evidence for each tier-3 claim strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | oscillations, interference, phase randomisation |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-14 | Is each conclusion stated no more strongly than a result in the body? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-15 | Does any value lie beyond established limits and is that discussed? | C-EVIDENCE 4 | rho = 1e-24 ohm cm; Hc2 = 15 kOe; kappa = 2.86 |
| P-16 | Does each quantity have one value everywhere? | C-CONSISTENCY 1 | grain size, Tc, TcJ, Ic, sample labels |
| P-17 | Can the quoted numbers be recomputed? | C-CONSISTENCY 2 | Eq. 3, 5, 8, 10, 12-14, 17-20, 25-26, 32-37, 56-62 |
| P-18 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 1-18; missing "Ref. [XX]" figure |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 9 vs Fig. 12-13; Fig. 17 vs 18 |
| P-20 | Sample size, unit of replication, and basis | C-STATISTICS 1 | two samples; one cooldown each |
| P-21 | Effect sizes with uncertainties rather than thresholds | C-STATISTICS 2 | oscillation amplitude, fit quality |
| P-22 | Analysis choices (which data to show, exclusions, comparisons) disclosed | C-STATISTICS 3 | choice of exponent 1/2 vs 2; choice of H1 = 15 Oe; which sample to show |
| P-23 | Is scatter consistent with the measurement? | C-STATISTICS 4 | I-V noise vs criterion; M(H) point density |

Dropped: none (all cards apply to an empirical paper). P-7 applies mainly as "analysis fixed before the data were seen"; blinding is not meaningful for a materials measurement.

### Ad hoc items (techniques with no card, headline-relevant)

| Item | Question | Source | Benchmark |
|---|---|---|---|
| P-24 | Cu-Nb alloys with about 10-20 wt% Nb are known to superconduct through percolating Nb chains. Is it established that the weak links are Josephson junctions across Cu, and not Nb-Nb contacts or a Nb shell? | ad hoc | C-002 (Roberge and Fihey, abstract opened) |
| P-25 | Are Tc, Hc1, Hc2, kappa and xi of the grains compared with high-purity Nb, and are deviations explained? | ad hoc | C-001 (Finnemore et al., abstract opened) |
| P-26 | For an interference period claimed to be Phi_0 divided by an area, is the area independently measured, is the expected rational-field/commensurability structure of arrays considered, and is the period tested for stability against temperature and sample? | ad hoc | C-006 (Itzler et al., abstract opened; partly judgement: the abstract concerns wire networks) |

## Part B: Reference triage

The paper has 47 entries. Record checks were made with `scripts/verify_citations.py` and Crossref or OpenAlex lookups on 2026-12-14. Records of books, old Leiden/Russian-journal communications and the Rosenblatt proceedings could not be looked up (not checked). Citation ids below refer to `citations.json`.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [23] Rosenblatt et al., AIP Conf. Proc. 58, 33 (1980) and papers (a)-(f) | theoretical basis: source of Eq. 38, 42-46 and of the Ic(H) formula; basis of headline claims D-02, D-04 | Sec. I, III, V | not checked (no DOI; not reachable) | not checked | high |
| [24] Roberge and Fihey, J. Appl. Phys. 48, 1327 (1977) | one of several supports for microstructure vs cooling rate; also the main outside evidence on how Cu-Nb alloys superconduct | Sec. II.I | matches (C-002) | none found | high (alternative explanation for D-01) |
| [1] Kamerlingh Onnes (1911, 1922) | sole support for "Tc,Nb bulk = 9.25 +/- 2.02 K"; source of key number; also cited for the discovery of superconductivity | Sec. II.I, III | not found as a source for this number; the Leiden communications concern Hg | not checked | high |
| [16] de Almeida, Aguiar, Passos, "cocoon effect", J. Electr. Electron. Eng. 3(2) (2024), DOI 10.33140/JEEE | source of SEM images and grain statistics (d_m, D_m, density) | Sec. II.I, III, V | mismatch: DOI is incomplete; a record with the same title, authors and year exists as an SSRN preprint (doi:10.2139/ssrn.4797006, C-008); full text not opened | none found | high |
| [18] Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) | one of several supports (intrinsic Josephson effect in layered perovskites); also named as the source of SEM figure captions ("Shown in Ref. [18]") | Sec. I, II.I | matches as cited; title (fuel-cell anode) does not suggest the cited topic; abstract not available (C-003) | none found | medium (cited for a statement outside its apparent subject) |
| [36] Deutscher and de Gennes, in Superconductivity (Parks), 1969 | theoretical basis for xi, v_F, "two peaks - two falls", normal-metal effects | many | not checked (book chapter) | not checked | medium |
| [44] Lawrence and Doniach (1971) | basis of Hamiltonian Eq. 27 | Sec. III | not checked | not checked | medium |
| [47] Bean and Livingston, PRL 12, 14 (1964) | cited for "Bean Model" of critical state | Sec. III | record matches as cited (title: Surface Barrier in Type-II Superconductors); the critical-state model is in Bean, PRL 8, 250 (1962), so the citation does not match its use | none found | low (cosmetic) |
| [34] Wen et al. PRL 82, 410 (1999); [35] de Lima et al. EPL 51, 174 (2000) | support for double transition in HTSC | Sec. II.II | [34] not found by search on the incomplete record; [35] not checked | not checked | low |
| [14] Fihey et al., J. Mater. Sci. 11, 2307 (1976) | cooling-rate dependence of microstructure; solubility | Sec. II.I | matches (C-007, metadata only) | none found | medium |
| [25], [26] Li et al. (1998); Tsuei et al. (1973); [13] Prokoshkin (1965); [15] Chakrabarti and Laughlin (1992) | phase diagram, solubility, source of quantities | Sec. II.I | not checked | not checked | low |
| [38] Lynton (1969); [39] Blatter et al., RMP 66, 1125 (1994) | lambda_0 values in Table 2 | Sec. II.II | [39] matches (Vortices in high-temperature superconductors); [38] not checked | none found | low |
| [41] Maxwell (1873); [43] Kittel; [42] web page (Larrimore) | Maxwell mixture formula, Debye law, rho_Cu | Sec. II.III | not checked; [42] is a bare web address | not checked | low |
| [21] Itzler et al., PRB 49, 6815 (1994) | background and benchmark (C-006) | Sec. I | matches | none found | low |
| [3] Flokstra et al.; [4] Chen et al.; [5] Gedik; [6] Barba-Ortega et al.; [7] Drees et al.; [11] Miyata et al.; [17] Bednorz and Muller | background | Sec. I | all match except [7] (lookup failed, rate limited) | none found | low |
| [9] Palau (conference); [10] Nanowerk news; [12] newsletter | support for "great potential for technological applications" | Sec. I | not checked; [10] and [12] are not peer-reviewed publications | not checked | low |
| [2], [19], [20], [22], [27]-[33], [37], [40], [45], [46] | background and textbook sources | Sec. I-III | not checked; [22] is listed but never cited in the text; [45], [46] exist as indexed records (Chen and Goldfarb 1989; Araujo-Moreira et al. 1996) | not checked | low |

### Incomplete or placeholder citations in the text

- "Ref. [XX]" (about nine times) in place of figures (Ic(H) oscillation diagram, Cu20wt%Nb phase diagram, M(H) inset), plus "Figure 26", "graph 25", "graph 15", "the graphic of the 5 and 6".
- "Shown in Ref. [18]" for SEM images, although [16] is the SEM paper and [18] is a fuel-cell paper.
- "(see ??)" where a reference should be given for rho of a superconductor ("information on these values ??in the references [36] [40]").
- [42] is a bare institutional web address; [9] is "Cryoconference, Madrid"; [10] and [12] are news items.
- [22] is never cited; the Supplementary section is a private note.

### Relevant work not cited (named sources only)

- Bean, Magnetization of hard superconductors, Phys. Rev. Lett. 8, 250 (1962): the actual source of the critical-state model that the text attributes to [47]. Record seen on Crossref (C-009, metadata only; not opened).
- Finnemore, Stromberg and Swenson, Phys. Rev. 149, 231 (1966) (C-001): high-purity Nb values (Tc 9.25 K, kappa about 1) against which the paper's Tc, kappa and xi should be set.
