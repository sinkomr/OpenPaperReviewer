# Review of "Real-Space Visualization of Frustrated Electron Hopping in Tunable Molecular Kagome Lattices"

| | |
|---|---|
| Paper | arXiv:2612.31853, v1 |
| Notices on the paper | none found on the arXiv listing (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds kagome lattices for Cu(111) surface electrons with CO molecules, maps them by STM, and reads the maps as compact localized states (CLSs) of a frustrated-hopping flat band. The lattices, the flat-band peak, its shift with lattice constant, and the site-peaked contrast at 3.5 and 4.4 nm are established. The vacancy analysis needs revision. The most important reason is that the calculated "LDOS" adds the intensities of non-orthogonal CLS combinations; the exact flat-band LDOS of the same nearest-neighbour model is not confined to the neighbours of a vacancy, so the confinement and the next-nearest-neighbour explanation do not follow. The difference maps have no control at a dispersive energy, and their parents' colour scales do not fit the stated subtraction.

**In plain language.** The authors arranged single molecules on copper so that electrons move as if on a kagome pattern, where interference can trap them. The pictures do show the pattern expected for two of the three lattice sizes. The calculation used to explain what happens when one site is removed adds things up the wrong way. A comparison image at another energy is also missing, and one set of colour scales needs correcting.

## 2. What the paper establishes

- Designed CO kagome antilattices with the stated lattice constants (A-01).
- A flat-band-like peak at site positions that moves from about +0.03 to -0.22 V as the lattice grows, consistent with confinement scaling (C-02).
- Higher site and lower bond intensity at -90 mV than at -250 mV, and a site-bond contrast that peaks near the flat-band energy, with standard errors over sites (B-04, B-05).
- The calculated site spots are elongated away from bonds (B-02); six flat states survive a vacancy (D-01); a CO at a site removes its intensity (D-03).
- A tunable single-particle platform (E-05), with framing claims E-01, E-03, E-04.

Plotting contrast against bias with site-to-site errors, and building vacancies at two lattice spacings, are sound parts of the design.

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in some narrower form.

### 3.2 Major

#### I-1: The calculated LDOS is not the flat-band LDOS, and the vacancy conclusions follow from that (B-01, D-02, D-06)

Eq. 3 allows any 0/1 combination of seven hexagon states, and p. 6 sums the intensities of all of them. The 30-site flake has only seven independent flat states, so the combinations are overcomplete and non-orthogonal. A LDOS sums |φ|² over orthonormal eigenstates. The review computed that for the same nearest-neighbour model (05_methods.md, Topic 3):

| Change on removing an inner site | Exact flat band | Paper's recipe |
|---|---|---|
| Nearest neighbours | -24 to -27 % | under 1 % |
| Six of ten sites at 1.73 and 2 NN distances | -18 to -32 % | under 3 % |

So "confined to the nearest bonding and lattice sites" (p. 10) is contradicted (D-02), and weak structure beyond nearest neighbours in Fig. 4i needs no next-nearest-neighbour hopping (D-06, minor). The exact calculation also has no intensity gain anywhere, whereas Fig. 4c and p. 10 show gains next to the vacancy. NNN hopping may still contribute; no calculation with it is shown. The recipe column normalizes each combination; with one common constant the recipe changes no remaining site at all. The loss beyond nearest neighbours persists on larger flakes (19 to 91 hexagons: 10-15 %). Overlap and broadening are not included. Recomputing Figs. 2a and 4b,c from the flat-band projector would resolve it. Bergman et al. [C-001] give the states used, not this summing rule.

#### I-2: Vacancy difference maps have no control (D-05)

Any added CO scatters electrons at every energy. No difference map at a dispersive energy shows that the modulation in Figs. 4f,i belongs to the flat band. Figs. 4f,i do resemble Fig. 4c (central loss, side losses, gains between), but the match is visual, Fig. 4c is not the model LDOS (I-1), and measured maps also contain other states within the linewidth. What stands: a strong local change at and around the added molecule.

#### I-3: The maps do not by themselves show compact localized states (B-07)

A conductance map at the flat-band energy adds the intensities of all seven degenerate states, plus neighbours within a linewidth of about 90 mV, comparable to t. It can show the sublattice pattern of the flat band, not one compact state or its alternating phase. The comparison with theory is by eye, with no dispersive-energy calculation and a uniform-phase reference that is not a competing physical state. Fitting finite-lattice LDOS maps with and without the flat-band states would test the reading.

#### I-4: The 3.1 nm lattice shows little of the stated signature, which limits "robustness" (C-07, C-09)

At 3.1 nm, Csite is about 3 % at the mapped 10 mV and at most 4.5 %, against about 20 % and 14 % at 3.5 and 4.4 nm, and Fig. 3g shows a connected network without distinct elongated site spots. Fig. 3j does show a resonance, rising about 6 points from its off-resonance value (8 to 9 at the other spacings). The dispersive maps are only in the unsupplied Fig. S5. A flat-band peak persisting while t changes is also expected for any nearest-neighbour kagome lattice, so it is a consistency check more than a test of robustness. What stands: peaks and a contrast resonance at all three spacings, and clearly site-localized maps at two.

![Fig. 3g and 3j, 3.1 nm lattice](figures/fig3_3p1nm.png)

*Note the connected network and the few-percent contrast. From Fig. 3g,j of W. Yang et al., arXiv:2612.31853v1; cropped.*

## 4. Minor and cosmetic points

- D-04: Figs. 4f,i are said to be Fig. 4e,h minus Fig. 3g,i, but the parent scales are 0.9-1.5 and 0.7-1.3 while defect-free areas have the same grey level. Taken at face value the difference there is about +0.2, five times the ±0.04 full scale, yet the panels are near white. A mislabelled bar on Figs. 4e,h would explain it; an undescribed offset would too. Please correct or state it (figure below).
- D-06: the NNN-hopping explanation of the weak trace in Fig. 4i is not shown.
- A-02, A-03, B-08, C-01: agreement "at all sites", the small-versus-large comparison and the first-principles check rest on unsupplied figures.
- B-03: the 0.7-1.3 scale clips peaks of about 1.85, so spot shapes are contours of clipped data.
- B-06: Fig. 2e spans 5.2 nm, but the drawn lines are 2.9 ± 0.2 nm by the scale bar.
- C-03, C-04, C-05, C-06: no fit curves or uncertainties; t values look consistent, the NNN values are not constrained by what is shown; widths include lifetime broadening.
- C-08: at 3.1 nm the maps use 10 mV, the marked line is near +26 mV and Csite peaks near +55 mV.
- E-02 (cosmetic): refs. [18] and [21] are not bulk kagome materials.
- Not tied to a claim: the Fig. 3 caption says -200 mV and the labels 200 mV; Fig. 4g is labelled 230 mV; "Fig. 4(a)" on p. 10 should be 4(b); two equations are numbered (3); refs. [37-41] are not cited in the text; no temperature, modulation, setpoint or σ is given.
- Related work a reader would expect: a CO/Cu(111) kagome design was proposed theoretically [C-006], and [25] already edits a CO kagome-type lattice by blocking sites.

![Fig. 3i, Fig. 4h and Fig. 4i side by side](figures/fig3i_4h_4i.png)

*Compare the grey levels away from the defect in the first two panels with their scales, and the near-white background of the third. From Figs. 3i, 4h and 4i of W. Yang et al., arXiv:2612.31853v1; cropped and placed side by side.*

## 6. References

[3] supports the states but not the summing rule. [25] and [19] support their use (read as preprints). [18] and [21] support kagome states but not "bulk" (abstracts). [24] could not be read; nothing in this review rests on it.

## 7. Methods

Sound: Cu normalization, bias-resolved contrast with errors, peak shift with spacing, vacancies at two spacings. Gaps: acquisition parameters absent; LDOS construction (I-1); no fits shown; difference-map processing and control (I-2); no supplement or data statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Recompute the model LDOS from orthonormal states, pristine and with vacancy, with broadening and NNN.
2. Difference maps at a dispersive energy, and a repeat-scan noise floor.
3. Correct or explain the colour scales of Fig. 4; release the map arrays.
4. Calculated against measured maps at flat and dispersive energies for all spacings; post Figs. S1-S9.
5. Fits with uncertainties; acquisition parameters; corrected Fig. 2e axis.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: kagome antilattices built by atom manipulation | established |
| B-04: site-high, bond-low intensity at the flat band | established |
| B-07: maps unveil compact localized states | established in part |
| C-07: CLS features at all three lattice constants | established in part |
| C-09: flat-band states robust to hopping changes | established in part |
| D-05: vacancy maps demonstrate compact localization | established in part |
| E-05: tunable experimental platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | kagome antilattice built | 1 | Supported |  | High |
| A-02 | spectrum matches NN tight binding | 2 | Partially Supported | Minor | Medium |
| A-03 | kagome features at the site | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | CLS calculation as LDOS | 2 | Contradicted | Major | High |
| B-02 | calculated site pattern | 2 | Supported |  | Medium |
| B-03 | elongated spots only at -90 mV | 2 | Partially Supported | Minor | Medium |
| B-04 | lattice-bond contrast at -90 mV | 1 | Supported |  | High |
| B-05 | Csite rises toward flat band | 2 | Supported |  | High |
| B-06 | line-profile positions | 1 | Contradicted | Minor | High |
| B-07 | maps unveil CLSs | 2 | Partially Supported | Major | Medium |
| B-08 | first-principles TB reproduces | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | small lattices share features | 1 | Cannot Evaluate | Minor | Medium |
| C-02 | flat-band energy shifts with constant | 2 | Supported |  | High |
| C-03 | fitted NN hopping | 2 | Partially Supported | Minor | Medium |
| C-04 | fitted NNN hopping | 2 | Unsupported | Minor | Medium |
| C-05 | flat-band FWHMs | 1 | Partially Supported | Minor | Medium |
| C-06 | bandwidth vs hopping | 2 | Partially Supported | Minor | Medium |
| C-07 | CLS features at all constants | 2 | Partially Supported | Major | Medium |
| C-08 | Csite maximum at flat band | 1 | Partially Supported | Minor | High |
| C-09 | robustness to hopping | 2 | Partially Supported | Major | Medium |
| D-01 | surviving CLSs | 1 | Supported |  | High |
| D-02 | modulation confined to NNs | 2 | Contradicted | Major | High |
| D-03 | CO makes vacancy | 1 | Supported |  | Medium |
| D-04 | difference maps construction | 1 | Contradicted | Minor | Medium |
| D-05 | difference maps show compact localization | 2 | Partially Supported | Major | Medium |
| D-06 | trace from NNN hopping | 2 | Unsupported | Minor | High |
| E-01 | origin hard to pinpoint in crystals | 1 | Supported |  | Medium |
| E-02 | bulk kagome localization literature | 1 | Partially Supported | Cosmetic | High |
| E-03 | CLS identification elusive | 2 | Supported |  | Medium |
| E-04 | response to network changes unexplored | 2 | Supported |  | Medium |
| E-05 | tunable platform | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bergman et al. 2008 (arXiv v2) | full_text | confirmed |
| C-002 | Kempkes et al. 2019 (arXiv v1) | full_text | confirmed |
| C-003 | Chen et al. 2023 (arXiv v1) | full_text | confirmed |
| C-004 | Li et al. 2018 | abstract | confirmed |
| C-005 | Yin et al. 2024 | abstract | confirmed |
| C-006 | Li, Qiu and Gao 2016 | abstract | confirmed |

## Appendix C: Limits of this review

- Figs. S1-S9 were not supplied and are not on arXiv; no published version.
- No raw data: grey-level, distance and energy readings come from the rendered PDF.
- [24] not read; [29] not opened; [10-17], [20] and other background references checked at record level at most.
- C-001 to C-003 were read as preprints.
- Records of [4] and [9] could not be confirmed.
- The exact calculation is a nearest-neighbour model on a finite flake, without overlap, NNN terms or broadening.
