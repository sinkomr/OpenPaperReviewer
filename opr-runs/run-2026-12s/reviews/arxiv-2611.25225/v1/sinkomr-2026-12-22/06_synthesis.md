# Review of "Single-Crystal Growth, Structure, and Physical Properties of Yb2MoO6"

| | |
|---|---|
| Paper | arXiv:2611.25225v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports colorless Yb2MoO6 crystals, their structure, a Yb:Mo ratio, an optical gap and magnetic susceptibility. The structure and composition stand. The Weiss temperature and the statement of antiferromagnetic correlation need narrowing; the effective moment holds for the stated fit window. Two smaller points: the reason given for preferring a direct-type optical analysis does not hold, and the colorless powder shows a reflection the structural model does not produce. The most important single point: on the paper's own inverse-susceptibility data, θ is about -50 K in the lower half of the fitted range and -80 K in the upper half.

**In plain language.** The authors made small colorless crystals of a ytterbium molybdate and showed what their atomic arrangement is. One of the numbers describing its magnetism depends heavily on which temperature range is analysed. The evidence does not show that neighbouring magnetic atoms are coupled antiferromagnetically. The quoted light-absorption threshold depends on an assumption that the data do not settle.

## 2. What the paper establishes

- Single crystals of monoclinic C2/c Yb2MoO6 were obtained in three syntheses (A-01, A-03), with a balanced, hedged account of the Mo loss (A-04).
- The single-crystal refinement is good (R1 = 0.027) and its derived values recompute (B-01, B-03, B-07).
- The metal ratio is near 2:1 and clearly not the 1:1 of the precursor (D-02).
- The main powder reflections belong to the C2/c cell; the paper openly reports the unidentified yellow material (C-04).
- The compound is a wide-gap insulator (E-06); under a direct-allowed assumption the fit gives 3.28 eV as stated (E-03).
- It is paramagnetic with no ordering seen to 10 K (F-01, F-02), with a small feature near 50 K (F-03). The apparent θ is negative, and the paper itself warns that crystal fields contribute (F-09).
- The moment of ≈4.2 μB holds for the 147-258 K window (F-06) and is below the free-ion value (F-08); the comparison θ for KYb(MoO4)2 matches its source (F-11).
- Novelty and background statements checked at abstract level hold (G-01 to G-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Curie-Weiss parameters are not stable, and θ belongs to one fit window (F-05, F-07)

**Calculation.** Points digitized from Fig. S3 give θ = -65 to -67 K over 147-258 K, matching the paper's -65.7 K. Other windows give (two independent digitizations agree within a few K):

| Window (K) | C (emu K/mol Yb) | θ (K) | μeff (μB) |
|---|---|---|---|
| 100-147 | 1.80 | -28 | 3.79 |
| 147-200 | 2.03 | -51 | 4.03 |
| 147-258 | 2.18 | -67 | 4.17 |
| 200-258 | 2.28 | -80 | 4.27 |
| 147-300 | 2.48 | -103 | 4.45 |

The paper says the parameters are stable "within this temperature range", but the two halves of 147-258 K differ by about 30 K. Table S1 moves the limits by only 3-12 K, so it cannot show this. χ⁻¹ also flattens above about 265 K, which is unexplained, and no χ0 term, holder background or sample mass is given. In other Yb3+ compounds, high-temperature θ reflects crystal-field population [C-003, full text]. The paper calls θ apparent and mentions crystal fields, but the abstract and conclusions give -65.7 K with no window or uncertainty. The effective moment moves much less (4.0-4.3 μB within the range) and its comparison with the free ion holds. What would resolve it: background-subtracted data, a χ0 + Curie-Weiss fit over widely different windows, and a crystal-field analysis. If θ stayed near its quoted value under that, this finding would be wrong.

#### I-2: Antiferromagnetic correlation is stated in the conclusion without support (F-10)

The body says "possible antiferromagnetic interactions" and adds that θ should not be read solely as exchange. The conclusion calls the behavior "antiferromagnetically correlated". The only evidence is the sign of a high-temperature θ. What would resolve it: susceptibility and specific heat below a few kelvin.

## 4. Minor and cosmetic points

- E-05: the reason for setting aside the indirect model does not hold. From Eq. 1, (αhν)^0.5 is proportional to |1-R|/sqrt(R) times sqrt(hν), so it touches zero only where R = 1; the "kink" near 3 eV is that zero. Above it the indirect plot is near linear and extrapolates to 2.99-3.01 eV (five windows), against 3.28 eV for the direct fit. The paper already gives 3.28 eV as assumption-dependent; it should add that the alternative gives about 3.0 eV and show the raw reflectance with a blank.
- C-02: Fig. S1b shows a 29.9° reflection, about 12% of the strongest, in the colorless-crystal pattern, where the model gives almost no intensity; 29.9° is one of the features marked as secondary in the yellow-containing sample. Phase identity is unaffected, but purity is open. A Rietveld fit would decide.
- A-02: size range has no photograph or count.
- B-02, B-06: agreement with neutron data cannot be checked; no reference values are printed.
- B-04: five-coordinate Mo called "trigonal pyramidal". B-05: Fig. 1 caption colors wrong for panels (a, b).
- C-01, C-03: PXRD positions are about 0.11° high and intensities differ; Table 3 lists no calculated values and omits strong peaks.
- D-01: homogeneity shown on two crystals only.
- E-01: 1.5 eV cannot be a Yb3+ f-f line (only one excited multiplet, near 1.24-1.30 eV [C-002, full text]). E-02: reflectance crosses 1. E-04: fit windows not listed; shifts of 0.05 eV move the gap by up to about 0.03 eV.
- F-04: ref. 24 does not attribute its 50 K anomaly to oxygen [C-004, abstract]; ref. 23 was not reached. F-12: Fig. 6a values are about twice the per-Yb values of Fig. S3.

## 6. References

References 10, 13 and 14 support their use (abstracts). Reference 12 supports the structure type and Mo coordination; its cell values were not read. Of references 23-25, offered for the oxygen explanation, 24 argues against it for its own samples, 25 studies pure oxygen, and 23 could not be judged. References 7-9, 11 and 15 support background statements at abstract level. All records checked match; no retraction notice was reported.

## 7. Methods

Sound: stated precursor masses and repeats, single-crystal refinement, EDS with its accuracy limit stated. Gaps: no thermal ramp rates; powder data compared only by eye; optical baseline not treated; magnetometry mass and background not given and one Curie-Weiss window; data and CIF not with the preprint.

## 8. What would settle the open questions

The first item is what resolves the Major findings; items 2 and 3 close the main Minor ones.

1. Background-subtracted χ(T) on a weighed sample, χ0 + Curie-Weiss over several regimes, data below 10 K (I-1, I-2).
2. Raw reflectance and blank, baseline correction, both Tauc forms (E-05).
3. Rietveld fit of the colorless and yellow-containing powders (C-02).
4. CIF, neutron-versus-single-crystal table, relabelled Fig. 6a.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: millimeter-sized single crystals synthesized | established |
| B-01: phase and lattice parameters | established |
| D-02: Yb:Mo close to 2:1 | established |
| E-03: ~3.28 eV under direct-allowed assumption | established |
| F-01: Curie-Weiss-like paramagnetism | established |
| F-02: no ordering down to 10 K | established |
| F-06: μeff ≈ 4.2 μB per Yb | established |
| F-07: θ ≈ -65.7 K | established in part |
| F-09: θ consistent with possible AFM | established |
| F-10: antiferromagnetically correlated | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals synthesized | 1 | Supported |  | Medium |
| A-02 | Crystal size | 1 | Partially Supported | Minor | Medium |
| A-03 | Reproducibility | 1 | Supported |  | Medium |
| A-04 | Mass-balance pathway | 1 | Supported |  | High |
| B-01 | Phase and lattice parameters | 1 | Supported |  | High |
| B-02 | Agreement with neutron data | 1 | Cannot Evaluate | Minor | Low |
| B-03 | Yb and Mo sites and distances | 1 | Supported |  | High |
| B-04 | Mo coordination shape | 1 | Contradicted | Cosmetic | High |
| B-05 | Figure 1 colors | 1 | Contradicted | Cosmetic | High |
| B-06 | Yb-O distances against literature | 1 | Cannot Evaluate | Minor | Low |
| B-07 | Long Mo-O contacts | 1 | Supported |  | Medium |
| C-01 | PXRD matches simulation | 1 | Partially Supported | Minor | High |
| C-02 | Phase purity of colorless crystals | 1 | Partially Supported | Minor | Medium |
| C-03 | Table 3 agreement | 1 | Partially Supported | Minor | High |
| C-04 | Yellow material | 1 | Supported |  | Medium |
| D-01 | Homogeneity | 1 | Partially Supported | Minor | High |
| D-02 | Yb:Mo ratio | 1 | Supported |  | High |
| E-01 | Feature at 1.5 eV | 1 | Contradicted | Minor | High |
| E-02 | Weak sub-gap absorption | 1 | Partially Supported | Minor | Medium |
| E-03 | Optical gap value | 2 | Supported |  | Medium |
| E-04 | Fit-window stability | 1 | Unsupported | Minor | Medium |
| E-05 | Indirect model set aside | 2 | Unsupported | Minor | Medium |
| E-06 | Wide-gap oxide | 1 | Supported |  | High |
| F-01 | Paramagnetic behavior | 1 | Supported |  | High |
| F-02 | No ordering to 10 K | 1 | Supported |  | High |
| F-03 | 50 K feature seen | 1 | Supported |  | High |
| F-04 | Oxygen attribution in literature | 1 | Cannot Evaluate | Minor | Medium |
| F-05 | Fit linearity and stability | 2 | Unsupported | Major | High |
| F-06 | Effective moment | 2 | Supported |  | Medium |
| F-07 | Weiss temperature | 2 | Partially Supported | Major | High |
| F-08 | Moment below free ion | 1 | Supported |  | High |
| F-09 | AFM possibility from negative theta | 2 | Supported |  | Medium |
| F-10 | Antiferromagnetically correlated | 2 | Partially Supported | Major | High |
| F-11 | Comparison with KYb(MoO4)2 | 1 | Supported |  | Medium |
| F-12 | Per-Yb normalization | 1 | Contradicted | Minor | High |
| G-01 | Novelty of crystals | 2 | Supported |  | Low |
| G-02 | Yb2Mo2O7 properties | 1 | Supported |  | Medium |
| G-03 | Earlier powder structure | 1 | Supported |  | Medium |
| G-04 | Oxygen-deficient fluorites | 1 | Supported |  | Medium |
| G-05 | Gd2MoO6 prediction | 1 | Supported |  | Medium |
| G-06 | La2MoO6 optics | 1 | Supported |  | Medium |
| G-07 | Pyrochlore molybdate trends | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. A. Alonso, doi:10.1016/j.jssc.2004.03.046 | abstract | confirmed |
| C-002 | S. Welinski, arXiv:1606.06937 | full_text | confirmed |
| C-003 | S. Guchhait, arXiv:2501.14590 | full_text | confirmed |
| C-004 | A. M. Hirt, doi:10.1029/2006JB004570 | abstract | confirmed |
| C-005 | A. Jeżowski, doi:10.1063/1.2389017 | abstract | confirmed |
| C-006 | P. A. Hyde et al., doi:10.1021/acs.inorgchem.3c01510 | abstract | unverified |
| C-007 | P. Armand, doi:10.1016/j.jpcs.2021.110023 | abstract | confirmed |
| C-008 | A. Aguadero, doi:10.1002/ejic.201100234 | abstract | confirmed |
| C-009 | D. S. Luz et al., doi:10.1021/acsomega.5c11574 | abstract | confirmed |
| C-010 | J. A. Hodges et al., doi:10.1140/epjb/e2003-00154-y | abstract | confirmed |
| C-011 | M. Colmont et al., doi:10.1021/acs.inorgchem.9b03580 | abstract | confirmed |
| C-012 | T. Katsufuji, doi:10.1103/PhysRevLett.84.1998 | abstract | confirmed |
| C-013 | N. Hanasaki et al., doi:10.1103/PhysRevLett.99.086401 | abstract | confirmed |
| C-014 | Crystallography Open Database entry 1533440 (Yb2MoO6), https://www.crystallography.net/cod/1533440.cif | none | unverified |
| C-015 | B. H. Toby, doi:10.1154/1.2179804 | none | unverified |
| C-016 | P. Makuła, doi:10.1021/acs.jpclett.8b02892 | none | unverified |

## Appendix C: Limits of this review

- CIF, checkCIF and the CCDC entry were not seen; atomic coordinates and the simulated pattern were not reproduced.
- Elsevier, Wiley, Springer and ACS full texts were unreachable; most cited sources were read as abstracts.
- The crystallography database holding the neutron cell was blocked by network settings.
- Ref. 16 (dissertation) and refs. 17-18 were not checked. A published journal version was not looked for beyond a title search.
- Plot values were read from images embedded in the PDF; no raw data were available.
- α-MoO3 and Yb2O3 line positions in C-02 use lattice constants from recall, unverified.
