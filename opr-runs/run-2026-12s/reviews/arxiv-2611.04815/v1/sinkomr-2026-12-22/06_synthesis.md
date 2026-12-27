# Review of "Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi1.2Pb0.8Sr2CaCu2O8+δ"

| | |
|---|---|
| Paper | arXiv:2611.04815v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Josephson tunneling from a Pb tip into Pb-doped Bi2212 and finds that the zero-bias conductance varies inside the unit cell, high on oxygen sites and low on copper sites and diagonals, as predicted for a d-wave sample. The Josephson identification and the sub-cell modulation hold. The main problem is that the calculation said to reproduce the pattern makes all oxygen sites equal, while the measured map has one set of oxygen sites about 1.5 to 2 times brighter than the other. The paper notes only that peak amplitudes vary between its two line paths and does not address this in the comparison with the model. The paper also does not show that the pattern would differ for a gap without a sign change, although a crude calculation made for this review suggests it would for the simplest sign-preserving gaps.

**In plain language.** The authors used a superconducting needle to map how easily electron pairs hop into a high-temperature superconductor, atom by atom. The map clearly shows a repeating pattern, strongest over oxygen atoms. That fits the expected "d-wave" kind of pairing. But one group of oxygen atoms is much brighter than the other, which the paper's model does not explain.

## 2. What the paper establishes

- A zero-bias peak that grows nearly quadratically with junction conductance and fits phase-diffusive Josephson tunneling (B-01, B-02, B-03). The junction energy is well below the thermal energy.
- A periodic intra-cell modulation, seen consistently in a map, line profiles and separate spectra (C-01, C-07, C-08, C-09).
- Enhancement on oxygen sites, low values on copper sites and along diagonals (C-02, C-03, C-04).
- A symmetry argument and calculation that are correct and agree with the earlier prediction of Choubey and Hirschfeld (D-01, D-02).
- The data are complementary support for unconventional pairing, short of decisive (D-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The calculation does not reproduce the measured difference between the two oxygen sublattices (D-04)

Figure 4b requires the four oxygen sites around a copper to be equal. Digitizing Fig. 2b gives 8.2 ± 2.4 nS on the oxygen sites of one bond direction and 4.45 ± 1.4 nS on the other (mean ± spread of 12 sites each; independent digitizations give ratios of 1.75 to 2.1). The paper's own profiles show the same direction with a smaller ratio, 1.5 (maxima average 7.6 nS on path A, 5.1 nS on path B), as do Figs. 3d and 3g. The paper says that "the detailed peak amplitudes vary between the two paths" (p. 4) but does not identify this as a difference between the two oxygen sublattices, quantify it, or compare it with Fig. 4b. Topography does not differ much between the two sets. Possible causes include the tip, scan distortion, or a real electronic anisotropy: inequivalence of the two oxygen sites has been reported in single-electron tunneling on underdoped Bi2212 [C-009], and a nematic pair-density-wave state with longer period in pair tunneling [C-005]. The paper's data as presented do not decide. What is established is the oxygen-versus-copper contrast. Resolution: report the sublattices separately and repeat with a second tip and scan angle.

#### I-2: The attribution to the d-wave sign change is not tested against other gaps (D-05)

Only a d-wave calculation is shown, with no junction-resistance normalization and no measured background. The paper's symmetry argument (p. 5) shows that a d-wave gap forces zeros on the diagonals, but not that other gaps would give a large signal there. A toy calculation made for this review (Methods, topic 4) finds little or no suppression on copper for sign-preserving gaps (ratio to oxygen 0.85 or more), which favours the authors' reading, but an extended s-wave gap can suppress it for some assumed orbital widths. Resolution: show the paper's own calculation for s and extended-s gaps, and compare with normalized, background-corrected data.

## 4. Minor and cosmetic points

- C-05: the bond-versus-diagonal contrast reflects which sites a path crosses, not a demonstrated directional anisotropy.
- B-02: Fig. 1d's y axis says µS; the values are nS. The line through the origin has systematic residuals (exponent about 1.8); a linear background would account for them.
- C-01: the "2 Å" scale bar implies a lattice constant near 3.15 Å, the distance axes 3.5-4.0 Å, the model 3.83 Å.
- C-01: at 85 nA, Fig. 1d gives about 12-15 nS at one point inside the mapped box, while line maxima in Fig. 2 are 3.6-9.9 nS. State the maps' modulation amplitude and the site of the cross.
- A-04: with a superconducting tip the ±20 mV peaks are at the sum of the two gaps.
- D-02: say that the oxygen-maximum, copper-zero pattern was predicted in ref. [38].
- D-03: state the broadening used for the zero-energy density of states, and the tight-binding parameter row.
- E-01: related atomic-resolution pair-density imaging of Bi2212 [C-005] [C-006], which addresses longer-period modulations, is not cited.

## 6. References

Refs. [31], [34], [38], [44] and [46] support the uses made of them. These and the other sources in Appendix B were opened (some as abstracts or preprints). Refs. [33] and [35] were not opened; most background references were not checked.

## 7. Methods

Sound: the Josephson scaling test, agreement between map, profiles and spectra, and the symmetry analysis. Gaps: no background or junction-resistance treatment; inconsistent length scale; unstated map parameters; one field of view; oxygen sublattices not separated; no alternative gap in the model; no data or code statement.

## 8. What would settle the open questions

1. Oxygen x and y sublattice averages over larger maps, with a second tip and a rotated scan (smallest set for I-1).
2. The paper's Wannier calculation for sign-preserving and extended-s gaps (smallest set for I-2).
3. Normalization by junction resistance and a measured or fitted linear background at O and Cu sites.
4. Calibrated lengths, acquisition parameters, replication across crystals, and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: zero-bias enhancement | established |
| B-02: approximately quadratic | established |
| B-03: consistent with phase-diffusive Josephson | established |
| C-01: intra-cell modulation | established |
| C-02: enhanced near O | established |
| C-03: suppressed near Cu | established |
| C-04: suppressed along diagonals | established |
| D-04: calculation reproduces pattern | established in part |
| D-05: reveals d-wave sign change in tunneling | established in part |
| D-06: complementary evidence for unconventional pairing | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Supermodulation suppressed | 1 | Supported | none | Medium |
| A-02 | Tip verified on Pb | 1 | Supported | none | Medium |
| A-03 | Pb tip gap 1.4 meV | 1 | Supported | none | High |
| A-04 | Superconducting region | 1 | Supported | none | Medium |
| B-01 | Zero-bias enhancement | 1 | Supported | none | High |
| B-02 | Approximately quadratic | 1 | Supported | none | High |
| B-03 | Phase-diffusive Josephson | 1 | Supported | none | High |
| C-01 | Intra-cell modulation | 2 | Supported | none | High |
| C-02 | Enhanced near O | 2 | Supported | none | Medium |
| C-03 | Suppressed near Cu | 2 | Supported | none | Medium |
| C-04 | Suppressed along diagonals | 2 | Supported | none | High |
| C-05 | Directional dependence | 2 | Partially Supported | Minor | High |
| C-06 | Quasiparticle background | 1 | Supported | none | Low |
| C-07 | Peak at O, not Cu | 2 | Supported | none | High |
| C-08 | Line-scan maxima at O | 2 | Supported | none | High |
| C-09 | Repeats across periods | 1 | Supported | none | High |
| D-01 | Antisymmetry of J | 1 | Supported | none | High |
| D-02 | I_c maximum near O | 2 | Supported | none | High |
| D-03 | LDOS largest above Cu | 1 | Supported | none | Medium |
| D-04 | Model reproduces pattern | 2 | Partially Supported | Major | High |
| D-05 | Reveals d-wave manifestation | 2 | Partially Supported | Major | Medium |
| D-06 | Evidence for unconventional pairing | 2 | Supported | none | Medium |
| E-01 | Relatively unexplored | 1 | Supported | none | Medium |
| E-02 | Earlier tips used | 1 | Supported | none | Medium |
| E-03 | Independent study | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Naaman et al. 2001 | full_text | confirmed |
| C-002 | Choubey and Hirschfeld 2024 | full_text | confirmed |
| C-003 | Wei et al. 2026 | full_text | confirmed |
| C-004 | Hamidian et al. 2016 | full_text | confirmed |
| C-005 | Chen et al. 2022 | abstract | corrected |
| C-006 | O'Mahony et al. 2022 | abstract | corrected |
| C-007 | Liang et al. 2026 | full_text | confirmed |
| C-008 | Drozdov et al. 2018 | full_text | confirmed |
| C-009 | Lawler et al. 2010 | abstract | confirmed |

## Appendix C: Limits of this review

- Raw data are not available; map and plot values were digitized from the figures.
- The toy calculation uses an assumed Wannier shape and is not a reproduction of the paper's model.
- Refs. [33], [35], [42] and [45] and most background references were not opened; the record lookup for [35] was rate-limited.
- Sources read as preprints may differ from the published versions.
- Retraction and correction notices on sources were not searched systematically.
