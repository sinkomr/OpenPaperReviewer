# Review of "Synthesis and stability of high-Tc LaH10±δ films at high pressures"

| | |
|---|---|
| Paper | arXiv:2608.18865, v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports LaH10±δ made by laser-heating evaporated La films with ammonia borane in two diamond anvil cells (168 and 176 GPa), with a resistive transition at up to 247 K and both the fcc lattice and Tc persisting for about a year. All seven headline claims stand. No Critical or Major problem was found. The weaker points are secondary: the volume drift is explained with one of two pressure readings that disagree, the absence of dehydrogenation is not bounded quantitatively, the Hc2(0) range depends on a formula the paper does not write, two statements about transition widths go beyond or against the paper's own figure, and a few causal explanations have no test.

**In plain language.** The team made a known high-temperature superconductor in a new way, as a thin film between two diamonds, and it behaved as expected. It stayed superconducting for most of a year or more. That weighs against a report that this material loses its hydrogen within weeks, at least when spare hydrogen is around. The data cannot say whether a small amount of hydrogen came or went.

## 2. What the paper establishes

- **Synthesis and structure (A-01, A-02, B-01, B-03, F-03):** an fcc La sublattice with a decahydride-like volume in two film samples; micrometre-scale maps show which phases connect which contacts.
- **Superconductivity (C-01, C-02, C-05, C-06, D-01, D-02):** drops of up to more than 10⁴ to a noise floor of about 70 µΩ, zero resistance in several contact pairs, and a consistent downward shift in field. Thermal hysteresis was measured with two probes, the noise floor was compared with copper (C-07, C-08), and La films were measured before heating.
- **Stability (E-01, E-02):** diffraction to day 243 (DAC 1) and about day 103 (DAC 2), and unchanged Tc to days 301 and 385.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- **A-03** (Partially Supported): Volumes agree with some bulk data but the literature spans several Å³ and the values sit above the plotted DFT curve.
- **B-02** (Partially Supported): The cited preprint reports the I4/mmm phase only up to 155 GPa.
- **B-04** (Partially Supported): Presence of H2 does not show absence of loss.
- **C-04** (Partially Supported): Plausible but tentative; the argument given is indirect and higher steps in other contacts are not discussed.
- **C-09** (Partially Supported): Order of magnitude is consistent but the mechanism was not tested, and 12.5 nV is mislabelled.
- **D-05** (Partially Supported): The range holds only for an unstated parabolic 'GL' form; another common form gives about 230 T.
- **D-07** (Partially Supported): Arithmetic is right; the range inherits the unstated model choice.
- **D-08** (Unsupported): No evidence for purity or mean free path, and criteria and pressures differ.
- **D-09** (Unsupported): The sentence speaks of broadening above 14 T, the highest field measured; DAC 2 is flat at 14 T.
- **D-10** (Contradicted): DAC 1 widths dip between the second and third field.
- **E-04** (Partially Supported): The other gauge in the cited figure implies a 14 GPa drop that is not discussed.
- **E-05** (Partially Supported): Large loss is excluded; the data do not bound small losses.
- **E-06** (Unsupported): No test of annealing, and the paper's own caption offers another cause.
- **E-07** (Unsupported): A falling resistance of unknown cause cannot rule out partial decomposition.
- **F-02** (Unsupported): No counts support the rate.
- Reference [27] lists Gorelli first; arXiv lists Dalladay-Simpson first.
- References [16] and [36] are two versions of one work.
- The Tc criterion is not given for Table I or the Fig. 2 inset, and the sweep direction is not given for Fig. S8(a).

## 6. References

The sources the argument leans on say what they are cited for, with three qualifications: [17] does not (in its preprint) report the I4/mmm phase together with the others near DAC 1's pressure (B-02); [27] concerns a phase it labels h-LaH10, at lower pressure, and supports the low-temperature assignment only indirectly (C-04), while [23], already in the reference list, predicts a Tc of 67–87 K for I4/mmm LaH4 [C-010] and would support it directly; and neither version of [16] attributes its resistance changes to annealing (E-06). Most sources were read as preprints.

## 7. Methods

XRD mapping and transport are sound and unusually well cross-checked. Gaps: only the diamond-edge gauge is used to interpret volumes although Au reflections and the H2 vibron are available; Hc2 models and Tc criteria are incompletely stated; no uncertainties on Tc or Hc2 slopes; transport data have no repository identifier yet.

## 8. What would settle the open questions

There are no Critical findings. In order of value:

1. Pressure from the Au equation of state at every diffraction date, then a bound on δ against time (E-04, E-05).
2. The GL and WHH formulae, fit ranges and criteria, with the (1 − t²)/(1 + t²) result alongside (D-05, D-07).
3. Correction of the two width statements (D-09, D-10).
4. A lead-swap test of the in-field offset (C-09), and resistance drift followed against pressure (E-06, E-07).
5. Vibron intensity referenced to the diamond line at each date (B-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: films were made in two cells | established |
| A-02: fcc lanthanum sublattice | established |
| C-02: superconductivity at 247 K | established |
| D-01: suppression in field | established |
| E-01: stability of the structure | established |
| E-02: stability of Tc | established |
| F-03: films as a practical route | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | films were made in two cells | 2 | Supported | none | High |
| A-02 | fcc lanthanum sublattice | 2 | Supported | none | High |
| A-03 | agreement of volumes with bulk studies | 2 | Partially Supported | Minor | High |
| A-04 | hydrogen content not fixed | 1 | Supported | none | High |
| A-05 | c-BN peak | 1 | Supported | none | Medium |
| B-01 | phase mixture in DAC 1 | 2 | Supported | none | High |
| B-02 | coexistence compared with Laniel | 1 | Partially Supported | Minor | Medium |
| B-03 | DAC 2 transformed by two cycles | 2 | Supported | none | High |
| B-04 | hydrogen retention | 2 | Partially Supported | Minor | Medium |
| B-05 | thermal gradient explanation | 2 | Supported | none | Medium |
| C-01 | onset temperatures | 2 | Supported | none | High |
| C-02 | superconductivity at 247 K | 2 | Supported | none | High |
| C-03 | residual resistance in DAC 1 | 2 | Supported | none | Medium |
| C-04 | lower transition near 70 K | 2 | Partially Supported | Minor | Medium |
| C-05 | DAC 2 drop and width | 2 | Supported | none | High |
| C-06 | zero resistance in all DAC 2 configurations | 1 | Supported | none | High |
| C-07 | noise floor | 1 | Supported | none | Medium |
| C-08 | copper benchmark | 1 | Supported | none | High |
| C-09 | 125 µΩ offset | 2 | Partially Supported | Minor | Medium |
| C-10 | agreement of Tc with literature and theory | 1 | Supported | none | Medium |
| D-01 | suppression in field | 1 | Supported | none | High |
| D-02 | 15 K at 14 T | 1 | Supported | none | High |
| D-03 | zero-field step | 1 | Supported | none | Medium |
| D-04 | slopes near Tc | 2 | Supported | none | High |
| D-05 | Hc2(0) extrapolation | 2 | Partially Supported | Minor | High |
| D-06 | orbital limiting | 2 | Supported | none | Medium |
| D-07 | coherence length | 2 | Partially Supported | Minor | High |
| D-08 | cause of differences between studies | 2 | Unsupported | Minor | High |
| D-09 | broadening above 14 T | 1 | Unsupported | Minor | High |
| D-10 | monotonic broadening, DAC 1 | 1 | Contradicted | Minor | High |
| D-11 | monotonic broadening, DAC 2 | 1 | Supported | none | High |
| E-01 | stability of the structure | 2 | Supported | none | High |
| E-02 | stability of Tc | 2 | Supported | none | High |
| E-03 | phase extents unchanged | 2 | Supported | none | Medium |
| E-04 | volume drift from pressure | 2 | Partially Supported | Minor | Medium |
| E-05 | no dehydrogenation | 2 | Partially Supported | Minor | Medium |
| E-06 | resistance drift attributed to annealing | 2 | Unsupported | Minor | High |
| E-07 | resistance rules out LaH3 | 2 | Unsupported | Minor | High |
| E-08 | thermodynamic stability | 2 | Supported | none | Medium |
| E-09 | spontaneous formation | 2 | Supported | none | High |
| E-10 | NMR study had no XRD | 1 | Supported | none | Medium |
| F-01 | first film synthesis | 2 | Supported | none | Low |
| F-02 | contact success rate | 1 | Unsupported | Minor | High |
| F-03 | films as a practical route | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Drozdov et al., doi:10.1038/s41586-019-1201-8 | full_text | confirmed |
| C-002 | Drozdov et al., doi:10.1038/s41586-019-1201-8 | full_text | confirmed |
| C-003 | Drozdov et al., doi:10.1038/s41586-019-1201-8 | full_text | confirmed |
| C-004 | Sun et al., doi:10.1038/s41467-021-26706-w | full_text | confirmed |
| C-005 | Laniel et al., doi:10.1038/s41467-022-34755-y | full_text | confirmed |
| C-006 | Laniel et al., doi:10.1038/s41467-022-34755-y | full_text | confirmed |
| C-007 | Laniel et al., doi:10.1038/s41467-022-34755-y | full_text | confirmed |
| C-008 | Talantsev, doi:10.1103/PhysRevB.110.186501 | full_text | confirmed |
| C-009 | Dalladay-Simpson et al., arXiv:2511.10784 | full_text | confirmed |
| C-010 | Kruglov et al., doi:10.1103/PhysRevB.101.024508 | full_text | confirmed |
| C-011 | Errea et al., doi:10.1038/s41586-020-1955-z | full_text | confirmed |
| C-012 | Errea et al., doi:10.1038/s41586-020-1955-z | full_text | confirmed |
| C-013 | Minkov et al., arXiv:2507.08009 | full_text | confirmed |
| C-014 | Zhou et al., doi:10.1038/s41467-025-56033-3 | full_text | confirmed |
| C-015 | Minkov et al., arXiv:2507.08009 | full_text | confirmed |
| C-016 | Minkov et al., doi:10.1038/s41467-026-76475-7 | full_text | confirmed |
| C-017 | Drozdov et al., doi:10.1038/s41586-019-1201-8 | full_text | confirmed |
| C-018 | Drozdov et al., doi:10.1038/s41586-019-1201-8 | full_text | confirmed |
| C-019 | Minkov et al., arXiv:2507.08009 | full_text | confirmed |
| C-020 | Zhou et al., doi:10.1038/s41467-025-56033-3 | full_text | confirmed |
| C-021 | Minkov et al., arXiv:2507.08009 | full_text | confirmed |
| C-022 | Talantsev, doi:10.1063/5.0091446 | full_text | confirmed |
| C-023 | Somayazulu et al., doi:10.1103/PhysRevLett.122.027001 | full_text | confirmed |
| C-024 | Datchi et al., doi:10.1103/PhysRevB.75.214104 | full_text | confirmed |
| C-025 | Cross et al., doi:10.1103/PhysRevB.109.L020503 | full_text | confirmed |

## Appendix C: Limits of this review

- Most cited works were read as arXiv preprints; published versions were not opened, except [16].
- Laniel et al.'s supplementary tables were not read.
- The background references were checked for their records only, some not at all ([12], [19], [28], [38], [41]); their content was not read. The copper resistivity used to recompute C-08 (about 1.3×10⁻⁸ Ω m at 235 K) is a recalled textbook value; the paper's source [28] was not opened.
- The SIM921 noise and SR560 rejection specifications were not checked.
- Values read from figures carry reading errors of about a pixel; raw data and the data DOIs were not accessed.
- The priority claim (F-01) rests on a limited search.
- Citation verification is all: every source in Appendix B was opened. It does not extend to the recalled value and instrument specifications noted above.

