# Review of "Observation of Superconductivity in a Cu-Rich High-Entropy Alloy"

| | |
|---|---|
| Paper | arXiv:2611.02469, v1 |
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

The paper reports superconductivity below 6.81 K in a Cu-based alloy with Zn, Sn, Ag and Au, with a metallic resistivity that never reaches zero. The measurements do show a small diamagnetic transition below about 7 K that a field of a few tens of millitesla removes. They do not show that it belongs to the alloy. The step is about 0.1 % of full shielding, no impurity is excluded, and its temperature and field scale resemble those of elemental lead (a hypothesis, not a demonstrated cause). The stated composition also sums to 114 %, the material does not meet the usual high-entropy criteria, and several statements about Figs. 1 and 4 disagree with the figures.

**In plain language.** The sample shows a very weak sign of superconductivity. It is so weak that a tiny amount of another superconducting metal could cause it. The paper does not rule that out. So it has not shown that this copper alloy is a superconductor.

## 2. What the paper establishes

- The majority phase is face-centred cubic (A-03).
- Some superconducting material was present in the magnetization measurement below about 7 K; the transition is suppressed by small fields and seen in M(T) and M(H) (B-01).
- The bulk resistivity is metallic with no zero-resistance state down to the lowest plotted temperature, and whatever superconducts occupies a minor, non-percolating part (B-08, C-01).
- Several fields, both ZFC and FC protocols and an isothermal loop were measured, and the resistivity was measured with four probes (B-01, B-08).
- Background statements on pressure robustness, the transition-metal basis of known HEA superconductors and copper's lack of superconductivity stand (D-03, D-04, D-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The superconductivity is not shown to belong to the alloy (C-02, C-04, D-06, D-07)

The claim of intrinsic superconductivity rests on a diamagnetic step of 5.3e-4 to 9.7e-4 emu/g at 0.01 T. Full shielding would be about 0.90 emu/g (assumed density 8.8 g/cm³), so the step is 0.06 to 0.11 % by volume, less after a demagnetisation correction. There is no control, second specimen, specific heat or impurity analysis. Trace Pb and Sn precipitates at 0.04 % by weight give clear diamagnetic steps [C-002]. Elemental Pb has Tc = 7.19 K and Bc(0) = 79.85 mT [C-001], which predicts onsets near 6.7 K at 10 mT and 5.7 K at 30 mT, none above 5 K at 50 mT, and a critical field of 41 mT at 5 K. The data show onsets of 6.4 to 6.9 K at 10 mT, about 5.9 K at 30 mT, none at 50 mT, and diamagnetism ending near 40 mT. The hypothesis does not explain the part of the M(H) loop that stays open above 41 mT, which needs another, possibly magnetic, source. Sn-Pb solder also superconducts near 7 K, but its resistive Tc hardly shifts up to 0.1 T [C-010], so it fits less well than Pb. This identification is a hypothesis; the finding is that it is not excluded. The claims that alloying induces the effect, that this is a first observation and that it indicates a new class depend on the same point. Resolution: chemical analysis for Pb and Sn, repetition on new specimens with an empty-holder run, specific heat, and local mapping of the superconducting phase.

### 3.2 Major

#### I-2: "Single phase" goes beyond the diffraction data (A-05)

Fig. 1 marks an extra feature near 17° that is never discussed, and no detection limit is given. A predominantly fcc specimen is established.

#### I-3: Tc and the field dependence are not shown as stated (B-02, B-03, B-04)

The quoted 6.81 K is one reading of one run. The two 0.01 T data sets (Figs. 3 and 4) differ: onset maxima at 6.9 and 6.5 K, and M at 5 K of -3.7e-4 and -7.1e-4 emu/g. Tc falls from 0.01 to 0.03 T and no transition is seen above 5 K at 0.05 T. The raw signal at 5 K falls with field, but the step measured above the background does not shrink from 0.01 to 0.03 T, and neither trend confirms Type-II behaviour. The ZFC and FC curves do differ at all four fields, but at 0.05 and 0.10 T there is no Tc and the gap opens well above 7 K, so it cannot be flux pinning in a mixed state.

#### I-4: Type-II behaviour and Hc1 are not established (B-05, B-06)

The M(H) loop sits on a saturating positive background and stays open above 40 mT, where M(T) shows no transition, so part of it has another source. It does not establish a Type-II superconductor with strong pinning. The departure from linearity near 18 mT is in the data; its reading as Hc1 of the alloy is not.

#### I-5: No support for the proposed mechanism (C-03)

Micrometre-scale SEM and EDS cannot show the nanoscale fluctuations or strain fields that are invoked.

## 4. Minor and cosmetic points

- The weight percentages total 114 (A-01). Read as parts by mass they give about 74.8 at.% Cu, 18.2 Zn, 2.0 Sn, 4.4 Ag and 0.6 Au. A measured composition is needed; no conclusion depends on the exact figures.
- The title says high-entropy alloy (A-02). The nominal mixing entropy is near 0.8R with three elements below 5 at.%; usual preliminary criteria ask for 5 to 35 at.% each and at least 1.5R [C-003], and definitions vary. "Multielement alloy", as in the abstract, is accurate.
- At the stated λ = 0.4957 Å the Fig. 1 peaks give a = 2.62 Å; a = 3.6955 Å needs λ = 0.700 Å (A-04).
- Substitution of all four solutes is plausible only in part (A-06), and uniformity is shown only roughly (A-07).
- By the stated maximum-slope criterion Fig. 3 gives about 6.57 K, not 6.81 K (B-10).
- The resistivity data plotted start at about 3.9 K, not 2 K (B-09).
- The Fig. 5 caption attributes the loop to magnetic ordering, the text to superconductivity (B-07).
- The discovery alloy of [1] is Ta34Nb33Hf8Zr14Ti11, not equiatomic (D-01); several of [6-22] report structures other than bcc or fcc (D-02).
- Reference [35] is cited and missing from the list; captions of Figs. 3 to 6 are missing values or a symbol.

## 6. References

[2], [23] and [31] support their use. [1], [9], [19] and [32] support it in part: [1] is not equiatomic, [9] and [19] report CsCl and NaCl types, and the abstract of [32] does not mention Cu-O planes. All were read at abstract level. Records of the list match, except that [11] is given as a preprint and a journal version exists [C-012] (bibliographic record only; text not opened, so unverified).

## 7. Methods

Preparation and composition are incompletely reported. Diffraction indexing is sound, with a wavelength inconsistency and no fit indices. The EDS maps are qualitative. Magnetometry covers useful fields and protocols but lacks mass, background treatment, controls and an impurity check. Resistivity is adequate for showing no percolation. No uncertainties or data availability statement are given.

## 8. What would settle the open questions

Smallest set for the Critical issue: items 1 and 2.

1. Pb and Sn content of the measured piece by ICP-MS.
2. A newly prepared second ingot and an empty-holder run, measured with Pb-free handling, M(T) down to 2 K at 0 to 100 mT, with shielding fraction.
3. Specific heat and local superconducting-phase mapping.
4. Measured composition; weighed masses.
5. Calibrated wavelength, refinement output, indexing of the marked feature.
6. Raw data files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: fcc Cu-type structure | established |
| A-05: single phase | established in part |
| B-01: diamagnetic transition below 7 K | established |
| B-02: Tc = 6.81 K | established in part |
| B-08: metallic, no zero resistance | established |
| C-01: superconductivity limited to local regions | established |
| C-02: intrinsic superconductivity | not established |
| C-04: alloying induces superconductivity | not established |
| D-06: first observation | not established |
| D-07: may represent a new class | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | nominal composition | 1 | Contradicted | Minor | High |
| A-02 | high-entropy alloy | 1 | Contradicted | Minor | High |
| A-03 | fcc structure | 1 | Supported | none | High |
| A-04 | lattice parameter | 1 | Contradicted | Minor | High |
| A-05 | single phase | 2 | Partially Supported | Major | High |
| A-06 | substitution | 1 | Partially Supported | Minor | Medium |
| A-07 | uniform elements | 1 | Partially Supported | Minor | Medium |
| B-01 | diamagnetic transition | 2 | Supported | none | Medium |
| B-02 | Tc value | 2 | Partially Supported | Major | High |
| B-10 | Tc criterion | 1 | Contradicted | Minor | High |
| B-03 | field suppression | 2 | Partially Supported | Major | Medium |
| B-04 | ZFC-FC bifurcation | 2 | Contradicted | Major | High |
| B-05 | Type-II from M(H) | 2 | Unsupported | Major | Medium |
| B-06 | lower critical field | 2 | Partially Supported | Major | Medium |
| B-07 | magnetic ordering caption | 2 | Unsupported | Minor | Medium |
| B-08 | metallic, no zero resistance | 1 | Supported | none | High |
| B-09 | down to 2 K | 1 | Partially Supported | Minor | High |
| C-01 | limited regions | 2 | Supported | none | Medium |
| C-02 | intrinsic superconductivity | 3 | Unsupported | Critical | High |
| C-03 | origin in inhomogeneity | 3 | Unsupported | Major | High |
| C-04 | alloying induces superconductivity | 3 | Unsupported | Critical | High |
| D-01 | first HEA superconductor | 1 | Partially Supported | Minor | High |
| D-02 | bcc or fcc stabilisation | 1 | Partially Supported | Minor | Medium |
| D-03 | pressure robustness | 1 | Supported | none | Medium |
| D-04 | early transition metals | 1 | Supported | none | Medium |
| D-05 | Cu not superconducting | 1 | Supported | none | Medium |
| D-06 | first observation | 3 | Unsupported | Critical | High |
| D-07 | new class | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Khasanov et al., Pb superconductivity | full text | confirmed |
| C-002 | Mazur et al., Pb/Sn precipitates | full text | corrected |
| C-003 | Shang et al., HEA review | full text | confirmed |
| C-004 | Koželj et al. [1] | abstract | confirmed |
| C-005 | Guo et al. [31] | abstract | confirmed |
| C-006 | Wu et al. [23] | abstract | confirmed |
| C-007 | Sun and Cava [2] | abstract | confirmed |
| C-008 | Stolze et al. [9] | abstract | confirmed |
| C-009 | Kasem et al. [19] | abstract | confirmed |
| C-010 | Hickman et al., solders | full text | corrected |
| C-011 | Chu et al. [32] | abstract | confirmed |
| C-012 | Strong and Cava, journal version of [11] | metadata | unverified |

## Appendix C: Limits of this review

The paper's cited works that were opened were read as abstracts only; most background references were checked as records only. No raw data were available. Values from figures were read from the PDF's vector coordinates. The density used for the shielding estimate is assumed. The novelty search was brief. The Pb comparison is a hypothesis that only measurement on the specimen can test. The journal version of [11] was confirmed only as a bibliographic record. No person has checked this review.
