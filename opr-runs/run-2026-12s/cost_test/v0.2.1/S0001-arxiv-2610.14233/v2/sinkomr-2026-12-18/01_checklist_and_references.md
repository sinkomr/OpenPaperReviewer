# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards are in `references/checklists/INDEX.md`; the number after a card id is the item's number on that card. There are no user concerns (standard review, run not interactive).

Techniques the paper uses: PLD growth and annealing; XRD; Raman; SEM-EDS; XPS; Hall effect and zero-field resistivity; low-field magnetoconductance fitted with the HLN model (WAL); high-field magnetoresistance and Kohler scaling; log-T resistivity fit (granular metal). Ad hoc items were written for: composition and phase identification (XRD, Raman, EDS together), Hall analysis, HLN analysis, dephasing-length analysis, Kohler analysis and the resistivity minimum. No ad hoc items for PLD growth or XPS alone (covered by the core cards).

### Core items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; no statement given (p. 14) |
| P-2 | Is the analysis code available, or the analysis described in enough detail to repeat (HLN fits, n_T collapse, L_e)? | C-AVAILABILITY 2 | Eq. 1-4, pp. 8-14 |
| P-3 | Does each headline quantity (L_phi, 2alpha, L_so, p, n_T, n_H, mu, rho) carry an uncertainty, and is its origin stated? | C-UNCERTAINTY 1 | Figs. 3-4, Table I, p. 6 |
| P-4 | Are uncertainties carried into derived quantities (n_3D from nominal thickness, L_e, B_tr, L_so = f(beta - beta_c))? | C-UNCERTAINTY 2 | pp. 6, 10 |
| P-5 | Is calibration described (thermometry, field, current, thickness, EDS standards, XPS energy scale)? | C-UNCERTAINTY 3 | Methods, pp. 3-4 |
| P-6 | Is there a control in which the claimed effect should be absent (buffer-only film, as-deposited film, a film without annealing)? | C-CONTROLS 1 | WAL, Fig. 3 |
| P-7 | For each headline interpretation (WAL from surface states; dephasing mechanism; Sn vacancies; granular transport), is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | pp. 7-11 |
| P-8 | Does the work show the processing steps between raw and plotted data (R_s from geometry, HLN fit method and range, beta handling, collapse procedure)? | C-PROCESSING 1 | pp. 8-13 |
| P-9 | Is raw or unprocessed data shown next to processed data for the headline results? | C-PROCESSING 2 | Figs. 3, 5 |
| P-10 | Do the features that claims rest on survive reasonable changes in fit range, free parameters and collapse window? | C-PROCESSING 3 | Figs. 3-5 |
| P-11 | Is the strength of the evidence in proportion to the claim (all claims here are tier 1-2; none exceptional)? | C-EVIDENCE 1 | whole paper |
| P-12 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | H1, H2, H3 |
| P-13 | Does each conclusion in the abstract and conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; pp. 14-15 |
| P-14 | Does any value lie beyond established limits or far beyond others' values (2alpha up to 8; L_phi; mobility)? | C-EVIDENCE 4 | p. 10 |
| P-15 | Are the same samples, compositions and values given everywhere (text, captions, figures, listing, conclusion), and do the named samples all carry data? | C-CONSISTENCY 1 | whole paper |
| P-16 | Can derived numbers be recomputed from the values given (L_e, B_tr, rho from n and mu, Delta-G amplitude from alpha and L_phi)? | C-CONSISTENCY 2 | pp. 6, 10 |
| P-17 | Do figures show what the text says, with labelled axes and units? | C-CONSISTENCY 3 | Figs. 1-5 |
| P-18 | Are panels shown as separate measurements really different data? | C-CONSISTENCY 4 | Figs. 3-5 |
| P-19 | Is the number of independent samples stated for each result, with what counts as one? | C-STATISTICS 1 | whole paper |
| P-20 | Are conclusions based on effect sizes with uncertainties (L_phi, 2alpha differences among films), not on visual comparison? | C-STATISTICS 2 | H4, H7 |
| P-21 | Are analysis choices (which curves shown, fit ranges, collapse window, reference temperature 250 K) disclosed? | C-STATISTICS 3 | pp. 9-13 |
| P-22 | Is scatter in the data consistent with the measurement (noise floor of MR at low field, fit residuals)? | C-STATISTICS 4 | Figs. 3, 5 |

Dropped: C-CONTROLS 2 (randomization and blinding: does not apply to a materials-physics sample series); C-STATISTICS 3 is kept in the narrowed form P-21.

### Ad hoc items

| Item | Question | Technique | Benchmark | Applies to |
|---|---|---|---|---|
| P-23 | Do XRD (peak widths, rocking curve, in-plane alignment), Raman and EDS together establish the phase and the composition of each film, excluding elemental Te and the Bi2Te3 buffer as the source of the Te excess? | XRD, Raman, EDS | Raman positions of SnTe and Te from the sources opened in Phase 4 [41], [38]; XRD practice: M. Birkholz, Thin Film Analysis by X-ray Scattering (Wiley, 2006), C-025, recalled and unverified (only its record was checked in Phase 7), so a judgement | pp. 4-5, Fig. 1 |
| P-24 | Is the thickness of each film measured, and is n_3D, mu and rho from it? | Hall, resistivity | none beyond logic; unverified judgement | pp. 3, 6 |
| P-25 | Is a single-band Hall analysis justified for p-type SnTe, and is a temperature-dependent n_H interpreted correctly? | Hall | C. Zhang et al., PRB 98, 054503 (2018), [48], C-027 (not opened; record only) | pp. 6, 12 |
| P-26 | Does the HLN fit use the prefactor and units of Eq. (1), reproduce the plotted curves from the reported alpha and L_phi, stay within B << B_tr, and report parameter uncertainties? | HLN | [10]; [19] | Eq. 1-2, Figs. 3-4 |
| P-27 | Are bulk and buffer contributions to the low-field magnetoconductance separated from a surface-state contribution (field-angle dependence, thickness series, gating, buffer-only film)? | HLN | [19], [17], [57], [58] | pp. 8-10 |
| P-28 | Is the dimensionality assumed (2D, L_phi > thickness) valid over the temperature range used for the L_phi(T) power law, and are the exponents for e-e and e-ph dephasing stated for the right dimension? | dephasing | [64] | Fig. 3d, p. 10 |
| P-29 | Is L_so well determined (constrained beta, L_so >> L_e as the diffusive theory requires), and is the strong-SOC condition (L_so << L_phi) tested with L_so and L_e from independent inputs? | HLN | [10] | p. 10, Fig. 4b |
| P-30 | Does the extended Kohler analysis have leverage (range of rho_0 and MR), an objective collapse criterion and a null test (is the collapse automatic for power-law MR of similar exponent)? | Kohler | [69] | pp. 11-14, Fig. 5, Table I |
| P-31 | Is the -ln T + T^p form for the 125 K minimum distinguished from other forms by a model comparison with stated fit quality? | resistivity | [53] | pp. 7-8, Fig. 2c, Note S1 |

## Part B: Reference triage

Record check: all but the ones named below were looked up through Crossref (DOI found from the reference text, then compared by `verify_citations.py`: first author, year, title). Results: all 67 reference-list entries other than the supplement [42] and the NIST database [45] were found and match; [5] and [33] carry a published correction (a corrigendum, doi:10.1038/ncomms2844, C-028, and doi:10.1038/ncomms12505, C-029; both landing pages opened in Phase 7) with no bearing on this paper's use. [42] is the paper's own supplement (not available); [45] was not checked.

### Reading list (high priority; read in Phase 4)

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980) | theoretical basis of Eq. (1); validity conditions (B << B_tr; spin-orbit regime) | pp. 2, 8, 10 | matches | none found | high |
| [19] Assaf et al., Appl. Phys. Lett. 105, 102108 (2014) | benchmark: HLN analysis of MBE SnTe films; value source for n, mu; basis of WAL attribution | pp. 6, 8 | matches | none found | high |
| [18] Akiyama et al., Nano Res. 9, 490 (2016) | benchmark: multivalley (111) SnTe WAL; alpha per channel | pp. 8, 9 | matches | none found | high |
| [22] Li et al., Crystals 12, 773 (2022) | benchmark: sputtered polycrystalline SnTe films; n, mu, 2alpha, dephasing exponent | pp. 6, 10 | matches | none found | high |
| [65] Akiyama et al., J. Phys. Conf. Ser. 568, 052001 (2014) | source of 2alpha benchmarks and "maximum 8" | p. 10 | matches | none found | high |
| [69] Xu et al., Phys. Rev. X 11, 041029 (2021) | basis of the extended Kohler method (Eq. 4) and of n_T | pp. 12-13 | matches | none found | high |
| [38] Sugai et al., Solid State Commun. 23, 127 (1977) | basis of Raman assignment (vacancy-activated modes) | p. 5 | matches | none found | high |
| [39] Ahmed et al., Adv. Opt. Mater. 9, 2001821 (2021) | Raman reference positions (vertical lines, Fig. 1c) | p. 5 | matches | none found | high |
| [41] Su et al., Nanotechnology 34, 505206 (2023) | A1 LO assignment of 119 cm-1 | p. 5 | matches | none found | high |
| [64] Lin and Bird, J. Phys.: Condens. Matter 14, R501 (2002) | basis of e-e and e-ph dephasing exponents | p. 10 | matches | none found | high |
| [57] Liu et al., npj Quantum Mater. 9, 57 (2024) | cited for 3D bulk WAL in SnTe films (alternative to surface states) | p. 8 | matches | none found | high |
| [17] Taskin et al., Phys. Rev. B 89, 121302 (2014) | same buffer system (SnTe on Bi2Te3): comparison and parallel conduction | p. 3 | matches | none found | high |

### Medium priority (not read unless a verdict turns on them)

The references named in this and the next list are entries of the paper's own reference list, checked by record only (Part B, record check); none of them was opened, and no verdict of this review rests on one of them unless it has a citation id in `citations.json`.

[8] Garate and Glazman (cited for WL in conventional conductors; support for the sentence at p. 2); [9] Liu et al. (WAL and Berry phase, p. 2); [58] Shen et al. (3D WAL in SnTe nanoplates, p. 8); [61] Suzuura and Ando (alpha = 0.5 per channel, p. 8); [62] Altshuler et al. and [63] Chiu and Lin (dephasing); [48] Zhang et al. (single-carrier model, p. 6); [47] Wei et al. (Sn-vacancy p-type doping, p. 6); [51]-[53] Beloborodov et al., Efetov and Tschersich (granular metals, p. 8); [55] Reiss et al.; [46] Shalvoy et al. and [43], [44] (XPS positions, p. 5); [49] Ishikawa et al. (carrier density and mobility benchmarks).

### Background, low priority (record matches, no notices unless stated)

[1]-[7], [11]-[16], [20], [21], [23]-[37], [40], [50], [54], [56], [59], [60], [66]-[68]. Notices: [5] and [33] each have a corrigendum on the record (not relevant to their use). [45] (NIST XPS database) not checked; [42] is the unavailable supplement.

### Incomplete or placeholder citations

- [42]: "See Supplemental Material at [URL will be inserted by the publisher]": the supplementary material is not reachable.
- The Introduction says "we identified three relevant reports on the use of PLD for SnTe-based thin films" ([30]-[32]) and that the influence of annealing on low-temperature transport is "largely unexplored"; whether other PLD or annealed-SnTe transport work exists was not searched in this phase.

### Relevant work not cited

None named with certainty in this phase.
