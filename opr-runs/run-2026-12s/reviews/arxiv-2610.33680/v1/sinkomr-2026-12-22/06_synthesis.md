# Review of "Effect of niobium doping on the local structure and oxidation state of Co atoms in SrTiO3"

| | |
|---|---|
| Paper | arXiv:2610.33680v1 |
| Notices on the paper | none found on the arXiv listing; the journal publisher's page was not opened |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses Co K-edge XANES and EXAFS, powder diffraction and LDA+U calculations to study what Nb co-doping does to Co in SrTiO3. The main experimental result holds: with 6% Nb the Co edge moves to lower energy and the nearest Co–O distance grows from 1.919 ± 0.015 to 2.026 ± 0.028 Å, on a perovskite Ti site, matching a calculated high-spin Co2+ model. Several further statements go past the evidence. The abstract's claim that control of the Co magnetic moment through the lattice parameter is demonstrated has no strain calculation and no magnetic measurement behind it (G-04). The paper's Table II does not show the stated contraction of outer Co shells (D-05, F-01). The value "+2" and the decisive role of Coulomb fields are supported only in narrower forms. Suppression of oxygen-vacancy formation is supported, though indirectly (E-04).

**In plain language.** Adding niobium to cobalt-containing strontium titanate changes the cobalt's electric charge downward and pushes its neighbouring oxygen atoms outward, and the measurements show this. The paper also says this opens a way to tune cobalt's magnetism by squeezing or stretching the crystal, but it did not measure magnetism or calculate any squeezing or stretching.

## 2. What the paper establishes

- The Co-only samples' absorption edges do not change between 1100 and 1500 °C and sit close to the trivalent reference (B-01).
- Nb co-doping shifts the edge down, more after the 1500 °C anneal (B-02).
- The Co–O first-shell distance increases by about 0.11 Å, about three times the combined fit error (D-04).
- The dominant Co fraction in the 1500 °C Nb-doped sample is on the Ti site with no large off-centre displacement (D-03); a minority A-site fraction and small displacements are not bounded.
- 1100 °C Nb-doped samples contain secondary phases (A-02), and the lattice parameter comparison with the earlier Co-only value reproduces (A-03).
- Within the computed models, moments and distances are as tabulated, and the nearest-vacancy complex is favoured by 529 meV (C-01, C-03, C-04, G-01). Few free vacancies follow from this binding and the nominal charge balance (E-03).
- An earlier study of films with Nb co-doping found no ferromagnetism, as cited (G-06).
- Niobium suppresses oxygen-vacancy formation, inferred from charge balance, the first-shell length and vacancy binding; oxygen content was not measured (E-04).

Methods done well: two valence reference compounds with octahedral Co, two anneal temperatures, and a broad set of compensation models compared with the fitted distances.

## 3. Main problems

### 3.1 Critical

#### I-1: Magnetic control by lattice parameter is not demonstrated (G-04, G-02)

No calculation varies the lattice parameter and no magnetic quantity is measured. The spin differences in Table I come from different valences, vacancy positions and compensators. The supporting premise, that vacancies shrink and Nb expands the SrTiO3 lattice "according to our calculations", comes with one calculated number (+0.012 Å for a Co plus 2Nb cell) and no vacancy data; a hybrid-functional study the paper itself cites reports expansion with oxygen deficiency in Co-rich SrTiO3 (abstract) [C-005]. The conclusions section uses the weaker words "can potentially lead to"; that makes control plausible but demonstrates nothing. Resolve with spin-state total energies against imposed lattice parameter, tabulated cell volumes, and magnetometry.

### 3.2 Major

#### I-2: The valence "+2" is not quantified by the XANES data (B-04)

In Fig. 2b the Nb-doped edge at half height (7719.5 eV, ±0.3) lies about midway (0.56) between CoNb2O6 (7717.6) and LaCoO3 (7721.0), which by linear interpolation would be about +2.4 to +2.6. The foot of the edge lies nearer the divalent side, and the first-shell length gives 0.96 of the way to the calculated Co2+ value (about ±0.25). The reduction is established; a mean valence of exactly +2 is not. A calibrated edge analysis with an uncertainty would settle it.

#### I-3: The outer shells are not shown to contract (D-05, F-01)

The text says the second and third shell distances decrease (Table II). Table II gives 3.371 → 3.386 Å (+0.015 ± 0.037) and 3.886 → 3.876 Å (−0.010 ± 0.054). Against ideal SrTiO3 (3.382 Å) the measured second shell is also unchanged, while the calculation predicts −0.067 Å. The third shell (−0.029 ± 0.052 Å against ideal) agrees with the calculated −0.022 Å but is also consistent with no change. The contraction is a calculated result that the experiment does not resolve.

#### I-4: The decisive role of Nb Coulomb fields is not isolated (F-06, F-03)

The asymmetry in Fig. 4 is attributed to Nb fields without a calculation lacking them, although the Co2+ site and unequal neighbours could also produce it. The first-shell expansion also follows spin state at fixed charge (1.989 against 2.030 Å for the two 2Nb states), and ionic size is not separated. Table I does show that the second shell depends on the compensator (3.352 Å with F, 3.254 Å with Nb, both isolated Co3+), so an electrostatic contribution is plausible. Control calculations varying compensator and position would settle it.

## 4. Minor and cosmetic points

- A-01: weak unindexed maxima in the pattern called single-phase.
- B-03: non-equilibrium at 1100 °C follows from XRD, not from the XANES difference.
- C-02: "high spin only with two Nb" holds within the computed set; other LDA+U work reports high-spin Co–vacancy complexes [C-004].
- D-01, D-02: the cited earlier study found single-component fits insufficient and 18% A-site Co in SrTi0.97Co0.03O3 annealed at 1100 °C [C-001]; neither is mentioned.
- D-06: the 2Nb high-spin model is the best computed one, with a 2σ second-shell misfit.
- E-01: vacancy disappearance inferred from distance only.
- E-02: equilibration time could not be checked in the cited work.
- E-04: suppression of vacancy formation rests on inference; oxygen content is not measured.
- E-05: no energies support the formation-energy comparison.
- E-06: conductivity and fuel-cell implications are not tested.
- F-02: calculated and measured lattice increases use different baselines.
- F-04, F-05: statements on ferroelectricity and covalency lack a supporting calculation.
- G-03: the named level crossing is not shown.
- G-05: the necessity of Co2+ for ferromagnetism is stated without a reference.
- Cosmetic (not a claim): 2.025 Å in the text, 2.026 Å in Table II.

## 6. References

[19] supports the earlier fits only in part (C-001). [18] supports the Co-only lattice parameter (C-002). [26] could not be checked beyond its abstract (C-003). [6], [7], [8] and [29] were read at abstract level; [29] computes LaCoO3 Co3+ spin states against volume strain (C-006, C-007). [27] treats oxygen polarizability (C-009). Other references of the paper were not opened; some record lookups for them failed.

## 7. Methods

Sound: reference compounds, anneal comparison, breadth of structural models, lattice scaling of distances. Gaps: EXAFS fit settings and goodness of fit are not reported; valence is read by eye; Sr excess is unquantified; weak XRD maxima are unexplained; U sensitivity, near-neighbour Nb cells and control calculations are absent; no data deposit. The technique-specific checks rest on this review's judgement, not on a cited standard.

## 8. What would settle the open questions

1. Spin-state energies against imposed lattice parameter, then magnetometry (smallest set for I-1).
2. EXAFS fit table with coordination numbers, k range, R factors and two-site fits.
3. Calibrated, quantitative XANES valence analysis.
4. Differences in shell distances with uncertainties against a stated baseline.
5. Oxygen-content measurement of both compositions.
6. Control calculations without Nb and with varied Nb–Co separation.
7. Full-pattern XRD refinement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Nb lowers Co valence to +2 | established in part |
| D-04: first-shell Co–O increases, matching calculation | established |
| D-03: Co on Ti sites, on-center | established |
| E-04: vacancy formation suppressed | established (indirectly) |
| F-06: Nb Coulomb fields decisive | established in part |
| G-04: moment control by lattice parameter demonstrated | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity at 1500 °C | 1 | Partially Supported | Minor | Medium |
| A-02 | Secondary phases at 1100 °C | 1 | Supported | none | Medium |
| A-03 | Lattice parameter | 1 | Supported | none | Medium |
| B-01 | Co-only edges | 1 | Supported | none | High |
| B-02 | Edge shift with Nb | 1 | Supported | none | High |
| B-03 | Equilibrium at 1100 °C | 2 | Partially Supported | Minor | High |
| B-04 | Reduction to +2 | 2 | Partially Supported | Major | Medium |
| C-01 | Isolated Co3+ is low spin | 2 | Supported | none | Medium |
| C-02 | High spin only with two Nb | 2 | Partially Supported | Minor | Medium |
| C-03 | Vacancy binding | 2 | Supported | none | Medium |
| C-04 | Calculated and fitted Co–O | 1 | Supported | none | High |
| D-01 | Fits of the Co-only samples | 1 | Partially Supported | Minor | High |
| D-02 | Choice of Nb-free reference | 1 | Partially Supported | Minor | Medium |
| D-03 | Ti site, on-center | 2 | Supported | none | Medium |
| D-04 | First-shell expansion | 2 | Supported | none | High |
| D-05 | Outer shells with Nb | 1 | Unsupported | Major | High |
| D-06 | Only model that fits | 2 | Partially Supported | Minor | Medium |
| E-01 | Nearest vacancies disappear | 2 | Partially Supported | Minor | Medium |
| E-02 | Equilibration time | 2 | Cannot Evaluate | Minor | Low |
| E-03 | Free vacancies are few | 2 | Supported | none | Medium |
| E-04 | Vacancy formation suppressed | 2 | Supported | none | Medium |
| E-05 | Energy comparison | 2 | Unsupported | Minor | High |
| E-06 | Conductivity implication | 2 | Partially Supported | Minor | Medium |
| F-01 | Contraction in experiment | 2 | Unsupported | Major | High |
| F-02 | Lattice-parameter baselines | 1 | Partially Supported | Minor | High |
| F-03 | Asymmetry from Nb fields | 2 | Unsupported | Major | Medium |
| F-04 | Implication for ferroelectricity | 3 | Unsupported | Minor | High |
| F-05 | Covalent contribution | 2 | Unsupported | Minor | Medium |
| F-06 | Coulomb interaction decisive | 2 | Partially Supported | Major | Medium |
| G-01 | Computed moments | 2 | Supported | none | High |
| G-02 | Lattice parameter trends | 2 | Unsupported | Major | Medium |
| G-03 | Crystal-field explanation | 2 | Partially Supported | Minor | Medium |
| G-04 | Control of moment by lattice parameter | 3 | Unsupported | Critical | High |
| G-05 | Co2+ needed for ferromagnetism | 2 | Partially Supported | Minor | Medium |
| G-06 | Nb co-doped films | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sluchinskaya and Lebedev, J. Alloys Compd. 820, 153243 (2020) | full_text | confirmed |
| C-002 | Sluchinskaya and Lebedev, Phys. Solid State 61, 390 (2019) | abstract | confirmed |
| C-003 | Yoshiyama et al., J. Phys. Chem. C 126, 4415 (2022) | abstract | confirmed |
| C-004 | Mitra et al., Phys. Rev. B 90, 125130 (2014) | abstract | confirmed |
| C-005 | Florez et al., Appl. Phys. Lett. 100, 252904 (2012) | abstract | confirmed |
| C-006 | Rotter et al., Sci. Rep. 4, 7003 (2014) | abstract | confirmed |
| C-007 | Zhang et al., Appl. Phys. Lett. 89, 012501 (2006) | abstract | confirmed |
| C-008 | Ravel and Newville, J. Synchrotron Rad. 12, 537 (2005) | abstract | removed |
| C-009 | Bilz et al., Phys. Rev. B 35, 4840 (1987) | abstract | confirmed |
| C-010 | Cococcioni and de Gironcoli, Phys. Rev. B 71, 035105 (2005) | abstract | removed |

## Appendix C: Limits of this review

The full text of [26] was not reached, and [6]–[8], [18], [27], [29] were read only in part or as abstracts. The Russian journal version was not compared with the translation. No raw spectra, fit files or structures are available. Values read from Fig. 2 carry about ±0.3 eV. A search for bulk SrTiO3 vacancy-expansion measurements did not yield an opened source; one publisher page refused the fetch and one tutorial host was blocked by the network policy. Two software and method papers first named as benchmarks (C-008, C-010) were dropped: their abstracts state no standard of the kind the checks apply.
