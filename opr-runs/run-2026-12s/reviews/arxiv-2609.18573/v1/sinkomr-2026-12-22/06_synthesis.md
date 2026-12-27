# Review of "Thermally Desorbable InN Capping Layers for Nitride Surface Science"

| | |
|---|---|
| Paper | arXiv:2609.18573 v1 (16 Sep 2026) |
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

The paper proposes a sacrificial InN cap, removed by heating in vacuum, to carry AlGaN films through air to surface-sensitive measurements. The cap can be grown and largely removed: three systems show In falling to between zero and a few atomic per cent, and in one XPS run oxygen is near 1 at.% when the AlGaN first appears. The stronger statements go further than the data. The surface is not shown to be fully recovered or undamaged (residual oxygen, carbon and In are reported), the uncapped control for ARPES is described but not shown, the dispersion is faint and carried by a drawn guide, and only AlGaN was tried. The single most important reason is the lack of matched controls: capped against uncapped, and air-exposed against not, under identical treatment.

**In plain language.** The authors coat a semiconductor film with a throwaway layer, carry it through air and boil the layer off. The layer does come off and seems to keep much of the dirt away. The paper does not yet show how clean the film underneath is compared with no coating or no air at all.

## 2. What the paper establishes

- InN grows on AlGaN as an oriented crystalline layer (A-01), with no In detected in the AlGaN below by EDS (A-10).
- The cap can be removed by heating (B-01, B-07, D-08). RGA, RHEED and XPS together show nitrogen release and then loss of In (B-03, B-10). This two-technique picture is done well.
- Bare decapped AlGaN picks up oxygen in air (B-08) and from the vacuum during heating (B-12), the latter tested with a sputter-cleaned film.
- RHEED streaks persist through capping and removal in vacuum (E-01).
- The InN decomposition temperature quoted from the literature agrees with its source (C-01).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Recovery and lack of damage are not shown (B-02, D-09)

Table 1 reports 11.3 at.% O, 3.9 at.% C and 0.4 at.% In after decapping, Table S1 reports an unexplained low N/(Al+Ga) of 0.16 on an MBE-decapped film, and the APS surface kept up to 5 % In, so "fully recovered" is contradicted by the paper's own numbers. "Without damaging" rests on RHEED of a film never exposed to air (Fig. 7) and SEM of different films (Fig. S4). As-capped GaAs has shown little RHEED change with up to 11–12 % As left [C-006]. Same-film AFM and XPS before capping and after decapping would resolve it.

#### I-2: Protection and containment rest on incomplete controls (B-16, B-09, F-01, F-03, D-07)

Figure 6 supports that most oxygen leaves with the cap, but carbon is still about 8 at.% when the AlGaN first appears, no dataset is tied to an exposure time, and the uncapped ARPES attempt is not shown. The general "III-N and related materials" wording (F-03) exceeds the AlGaN tests. A matched capped/uncapped, exposed/unexposed set would resolve it.

#### I-3: What the ARPES shows (D-01, D-03, D-04, C-05)

Flat bands near 4.7 and 9 eV dominate Fig. 8b,c; momentum-dependent weight is faint and the parabola is a drawn curve. The attribution of weak signal to alloy disorder has no control. The cited source for sub-monolayer sensitivity describes soft X-rays as probing more deeply [C-002]; with an assumed escape depth of 1–2 nm, a 0.25 nm adlayer removes only about 12–22 % of the substrate signal (my calculation). Peak analysis, a binary-nitride control and contrast against oxygen coverage would resolve it.

#### I-4: Cap coverage and minimum thickness (A-09, A-12)

A 0.74 µm lamella cannot show coverage of a 10 × 10 mm film (A-09, Major); XPS shows no Al or Ga through one air-exposed cap over its analysis area, which supports coverage there only. No thickness series supports ">20 nm" (A-12, Minor, since it is offered as a suggestion and the conclusions do not rest on it). Area-resolved Al and Ga signals on as-grown caps and a thickness series would resolve it.

#### I-5: Generality beyond AlGaN (F-02)

No other material was capped, and removal on the XPS stage needed 750 °C, so higher stability than InN is not a sufficient condition. One further material would test it.

## 4. Minor and cosmetic points

- A-02: "without the formation of metallic In droplets" conflicts with Fig. S1a.
- A-07: droplets "<0.5 μm" conflicts with features of 2–5 µm in Figs. 3c and S1.
- B-13: six XPS cycles are about 30 min at the stated ramp, not 2 min.
- D-10: "4.7 eV below the valence band maxima" appears to mean binding energy. A-08: the AFM scan is about 10 µm square, not 10 µm².
- D-02: the Brillouin zone said to be drawn in red is absent from Fig. 8a.
- A-03: fringe spacing implies about 20 nm; STEM shows about 35 nm; growth time is not given.
- A-04, A-05, A-06, B-06, B-15, D-05, D-06: asserted without shown data.
- A-12: the >20 nm threshold has no thickness series behind it (see I-4).
- A-11, B-04, B-05, B-11, B-14, C-02, C-03, C-04, E-02, F-04: wording to be narrowed as in the claim blocks.
- Outside the claim list: "N2- signal" should read N2+; the Fig. 6 middle axis says "%" for a ratio; reference 22 is dated 2026 but was published in 1995 [C-006]; InN growth temperature and thickness are not stated; decapping temperatures differ by 150–200 °C between systems without comment.

## 6. References

Reference 25 supports the In-cap precedent but not the soft X-ray sensitivity statement [C-002]. Reference 26 gives 435 °C for the onset of decomposition, which sits inside the window the paper calls free of competition [C-001]. References 30 and 31 support early oxidation of InN but not that only amorphous, weakly bonded phases form; reference 30 finds In2O3 after months [C-003], [C-004]. Reference 43 computes random-alloy bands; the paper shows no comparison [C-005]. Capping and materials references 21, 23, 27–29 and 32–38 were checked for records only.

## 7. Methods

Sound: multiple imaging methods, argon-ion lamella preparation, two independent views of desorption, a sputter-and-reheat test of chamber oxygen, ARPES at two temperatures. Gaps: no sample table; no matched controls; temperature scales not reconciled; no blank RGA ramp; XPS quantification undescribed (In/N about 2.2 for the InN cap); ARPES processing undescribed; no data statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Capped and uncapped films, each with and without a stated air exposure, decapped and measured identically by XPS and ARPES (I-1, I-2, I-3). This is the smallest decisive set.
2. Same-film AFM and XPS before capping and after decapping (I-1).
3. Extracted ARPES peak positions with calculated bands and unmarked data (I-3).
4. Cap thickness series and area-resolved coverage (I-4).
5. One non-AlGaN material (I-5).
6. A sample table, blank RGA ramp and common temperature calibration.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: cap removed by heating | established |
| B-02: no damage to the AlGaN | established in part |
| B-16: air contamination stays in the cap | established in part |
| D-01: ARPES shows recovery | established in part |
| D-03: inverted parabola resolved | established in part |
| F-01: coverage fully protects | established in part |
| F-03: reversible protective cap demonstrated | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Oriented wurtzite InN | 1 | Supported | — | High |
| A-02 | No metallic In droplets | 1 | Contradicted | Minor | High |
| A-03 | Crystal quality and growth rate from fringes | 1 | Partially Supported | Minor | Medium |
| A-04 | Early relaxation | 1 | Unsupported | Minor | High |
| A-05 | InN independent of the AlGaN below | 2 | Unsupported | Minor | High |
| A-06 | All low-temperature films crystalline | 1 | Unsupported | Minor | High |
| A-07 | Size of surface droplets | 1 | Contradicted | Minor | High |
| A-08 | AFM roughness | 1 | Partially Supported | Cosmetic | High |
| A-09 | Coverage over the full area | 2 | Partially Supported | Major | High |
| A-10 | No intermixing | 1 | Supported | — | Medium |
| A-11 | Pits do not reach the AlGaN | 1 | Partially Supported | Minor | Medium |
| A-12 | 20 nm is enough | 2 | Unsupported | Minor | High |
| B-01 | Cap removed by heating | 2 | Supported | — | High |
| B-02 | No damage to the AlGaN | 2 | Partially Supported | Major | High |
| B-03 | Decomposition seen at 550 °C | 1 | Supported | — | Medium |
| B-04 | RHEED minimum after full decomposition | 1 | Partially Supported | Minor | Medium |
| B-05 | In desorption window | 1 | Partially Supported | Minor | High |
| B-06 | Late N2 signal is outgassing | 1 | Unsupported | Minor | High |
| B-07 | In below noise after MBE decap | 1 | Supported | — | Medium |
| B-08 | Air exposure contaminates bare AlGaN | 1 | Supported | — | Medium |
| B-09 | Days in air do not matter | 2 | Unsupported | Major | High |
| B-10 | XPS sequence of removal | 1 | Supported | — | High |
| B-11 | C and O minima | 1 | Partially Supported | Minor | High |
| B-12 | Oxygen uptake is from the chamber | 2 | Supported | — | Medium |
| B-13 | Six XPS cycles in two minutes | 1 | Contradicted | Minor | High |
| B-14 | External oxygen source | 2 | Partially Supported | Minor | Medium |
| B-15 | Oxygen follows partial pressure (APS) | 2 | Unsupported | Minor | High |
| B-16 | Air contamination stays in the cap | 2 | Partially Supported | Major | Medium |
| C-01 | Thermal stability ordering | 1 | Supported | — | Low |
| C-02 | InN forms only amorphous oxynitride | 2 | Partially Supported | Minor | High |
| C-03 | In caps would reintroduce oxygen | 2 | Unsupported | Minor | High |
| C-04 | InN growth window | 1 | Partially Supported | Minor | Medium |
| C-05 | Soft X-ray ARPES sees sub-monolayers | 2 | Partially Supported | Major | Medium |
| D-01 | ARPES shows the surface recovered | 2 | Partially Supported | Major | Medium |
| D-02 | Isoenergy map and Brillouin zone | 2 | Unsupported | Minor | High |
| D-03 | Inverted parabola at Γ | 2 | Partially Supported | Major | Medium |
| D-04 | Weak signal from alloy disorder | 2 | Unsupported | Major | High |
| D-05 | Agreement with DFT | 2 | Unsupported | Minor | Medium |
| D-06 | Bands need minimal oxygen | 2 | Unsupported | Minor | High |
| D-07 | Uncapped films show no bands | 2 | Unsupported | Major | High |
| D-08 | Indium below 5% at APS | 1 | Supported | — | Medium |
| D-09 | Surface fully recovered | 2 | Contradicted | Major | High |
| D-10 | Energy of the isoenergy map | 1 | Contradicted | Cosmetic | Medium |
| E-01 | RHEED structure unchanged | 1 | Supported | — | Medium |
| E-02 | Capping may smooth the surface | 2 | Unsupported | Minor | High |
| F-01 | Cap fully protects | 2 | Partially Supported | Major | Medium |
| F-02 | Generalizes to other materials | 2 | Unsupported | Major | High |
| F-03 | Reversible protective cap demonstrated | 2 | Partially Supported | Major | High |
| F-04 | Enables otherwise unachievable studies | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gallinat et al. 2007 | abstract | confirmed |
| C-002 | Hajlaoui et al. 2021 | full_text | confirmed |
| C-003 | Sarantopoulou et al. 2011 | full_text | confirmed |
| C-004 | Foley and Lyngdal 1987 | abstract | confirmed |
| C-005 | Kyrtsos et al. 2019 | abstract | confirmed |
| C-006 | Karpov et al. 1995 | abstract | confirmed |
| C-007 | Greczynski and Hultman 2020 | abstract | confirmed |

## Appendix C: Limits of this review

No raw data were available; all plot readings come from the published images, with the stated reading uncertainties. The background subtraction used to look at Fig. 8 was applied to the published image and is not a data analysis. Electron escape depth and XPS cross sections used in estimates are recalled, not verified. The GaN and AlN decomposition temperatures in C-01 were not checked against references 27–29. Most background references were checked for records only and not read.
