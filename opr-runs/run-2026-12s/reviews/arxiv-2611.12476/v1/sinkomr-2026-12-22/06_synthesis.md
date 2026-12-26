# Review of "Scalable operating currents in amorphous W–N/FePt superconducting rectifiers"

| | |
|---|---|
| Paper | arXiv:2611.12476v1 (a v2 is listed on arXiv and was not reviewed) |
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

The paper reports zero-field superconducting diode behaviour in sputtered W–N/FePt microbridges with 18, 24 and 28 nm of W–N. The central observations hold: the rectification depends on the remanent magnetisation direction in all three devices, reverses on reversal (shown for 28 nm), reaches 75–80% with a 2 μV onset criterion, and the current window widens from about 0.3 to 1.55 mA with thickness. The main problem is that the conclusion says the temperature behaviour is seen in all three bilayers, while data are shown only for 28 nm. Readers should also note that the efficiency depends on the definition: for the 28 nm device at 3 K it is about 46% at a 100 μV criterion and about 26% using switching currents.

**In plain language.** The authors made superconducting strips covered by a magnet that pass much more current in one direction than the other, with no field applied. The measurements show this convincingly. How large the effect looks depends on how one decides that resistance has set in. One general statement about temperature is shown for only one of the three strips.

## 2. What the paper establishes

- A zero-field diode effect controlled by the remanent magnetisation (C-01, C-02, C-03, F-04), with a smooth angular dependence reproduced in three devices.
- 75–80% efficiency for onset currents at 2 μV (C-04), ratios of 7–9 between the two onset currents (C-06), and a window of 0.30, 0.85 and 1.55 mA (D-01).
- For 28 nm: nearly constant onset efficiency from 3 to 3.85 K (E-02) and a switching efficiency near 25% at 3 K, which the paper itself reports (E-01, E-03).
- Film thickness, magnetisation, Tc and depairing estimates that agree with the figures and recompute (A-02, A-03, A-06, A-07, A-08, A-10, A-11, B-03).
- A stray-field vortex mechanism stated as consistent with the data (F-01); a reviewer sign check agrees with the observed polarity.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Temperature behaviour attributed to all three bilayers (E-04)

The conclusion says the temperature behaviour "is observed across the three W–N/FePt bilayers". Fig. 7 and Section 3.4 give temperature data for W–N(28)/FePt only, and there is no supplement. Either show Ic(T) and η(T) for the 18 and 24 nm devices or limit the statement to 28 nm.

## 4. Minor and cosmetic points

- C-07: the text gives switching "around 1.8 mA" at θ = 0°; Fig. 6g shows about 1.52 and 1.62 mA. The qualitative point, switching well above the 0.5 mA onset, stands.
- D-02: cross section and Tc suppression, put into the paper's own depairing formula, give about a 2–3.5-fold increase from 18 to 28 nm against about 5-fold observed. This is a reviewer estimate assuming a uniform film; another thickness-dependent factor is likely.
- B-01: the single layer shows about 3% switching asymmetry in field (one field sign, no uncertainty). It is far too small to explain the bilayer effect.
- B-02, B-04: the 18 and 24 nm single-layer curves and the second-bridge data are not shown.
- A-01, A-12: no structural or AFM data are shown; the cited work was read only as an abstract.
- A-05: the 40 nm stripe threshold could not be checked; it appears to come from a different Álvarez study than [18], of which only the abstract was read.
- Methods: the 2 μV criterion lies below the plotted floor of Fig. 6a,d,g; the preparation temperature and error-bar definition are missing; the sign of Eq. (1) does not match the plotted positive η; the MFM colour bar reads 1.5° at both ends.

## 6. References

[8], [14], [15] and [26] support the uses checked. [18] and [20] could not be read beyond their abstracts, which do not settle the statements they are cited for (the 40 nm threshold; amorphous, smooth W–N). The other references checked by record match their identifiers.

## 7. Methods

Strengths: rotating and reversing the remanent state is a strong internal control; a single-layer control was measured; both a dissipation-onset and a switching efficiency are reported; the depairing estimate follows the standard dirty-limit form. Gaps: criterion dependence not shown, one field sign on the control, preparation protocol incomplete, no replicate data, no structural data, data only on request.

## 8. What would settle the open questions

1. Ic(T) and η(T) for the 18 and 24 nm bilayers (settles I-1; there are no Critical findings).
2. η against voltage criterion for all three devices, with deposited I–V data.
3. Data from the second bridge of each sample.
4. Single-layer η at both field signs; a spacer bilayer.
5. Ic/Idep using measured bilayer parameters.
6. Diffraction and AFM on the W–N films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-04: high-efficiency field-free diode, all sputtered | established |
| A-11: FePt with remanent stripes | established |
| A-08: bilayer Tc 4.1–4.3 K | established |
| C-01: nonreciprocity set by remanence | established |
| C-02: maximal perpendicular, suppressed parallel | established |
| C-03: reverses with magnetisation | established |
| F-01: consistent with stray-field vortex entry | established |
| D-01: window 0.3 to 1.55 mA | established |
| C-04: 75–80% efficiency | established |
| E-02: constant η with temperature, 28 nm | established |
| E-03: switching efficiency about 25% | established |
| E-04: same temperature behaviour in all three | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | W–N is amorphous | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Layer thicknesses by STEM | 1 | Supported | none | High |
| A-03 | FePt M(H) | 1 | Supported | none | High |
| A-04 | Stripe domains aligned with the preparation field | 1 | Supported | none | High |
| A-05 | FePt stripe threshold of 40 nm | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Single-layer Tc | 1 | Supported | none | High |
| A-07 | Upper critical field | 1 | Supported | none | Medium |
| A-08 | Bilayer Tc | 1 | Supported | none | High |
| A-09 | Proximity suppression | 2 | Supported | none | Medium |
| A-10 | Depairing currents | 1 | Supported | none | High |
| A-11 | FePt layer with remanent stripes | 1 | Supported | none | High |
| A-12 | Earlier W–N properties | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | No rectification in single layers | 2 | Partially Supported | Minor | Medium |
| B-02 | 18 and 24 nm single layers | 1 | Unsupported | Minor | High |
| B-03 | Self-field critical current | 1 | Supported | none | High |
| B-04 | Replicate bridges | 2 | Unsupported | Minor | High |
| C-01 | Zero-field nonreciprocity set by the magnetisation | 2 | Supported | none | High |
| C-02 | Angle dependence | 2 | Supported | none | High |
| C-03 | Polarity reversal | 2 | Supported | none | Medium |
| C-04 | 75–80% efficiency | 2 | Supported | none | High |
| C-05 | Onset currents at 0° | 2 | Supported | none | Medium |
| C-06 | Order-of-magnitude ratio | 2 | Supported | none | High |
| C-07 | Switching current at 0° | 1 | Contradicted | Minor | High |
| D-01 | Window widens with thickness | 2 | Supported | none | High |
| D-02 | Stated cause of the scaling | 2 | Partially Supported | Minor | Medium |
| D-03 | High branch comparable to single layers | 2 | Supported | none | High |
| E-01 | Windows at 3 K | 1 | Supported | none | High |
| E-02 | η nearly constant with temperature (28 nm) | 2 | Supported | none | High |
| E-03 | Switching efficiency | 2 | Supported | none | High |
| E-04 | Temperature behaviour in all three bilayers | 2 | Partially Supported | Major | High |
| E-05 | Origin of the switching | 2 | Supported | none | Medium |
| F-01 | Stray-field vortex mechanism | 2 | Supported | none | Medium |
| F-02 | Stray-field values from earlier work | 2 | Supported | none | High |
| F-03 | NbN and Mo2N comparison | 2 | Supported | none | Medium |
| F-04 | Headline summary | 2 | Supported | none | High |
| F-05 | Output voltage by length | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cruz et al., arXiv:2610.16972 | full_text | confirmed |
| C-002 | Zapata et al., arXiv:2610.30556 | full_text | confirmed |
| C-003 | Álvarez et al., J. Phys. D 2015 | abstract | confirmed |
| C-004 | Blatter et al., SUST 2024 | abstract | confirmed |
| C-005 | Álvarez et al., J. Appl. Phys. 2016 | abstract | confirmed |
| C-006 | Hofer et al., Mater. Adv. 2023 | abstract | confirmed |
| C-007 | Hofer and Haberkorn, preprint of Thin Solid Films 2019 | full_text | confirmed |
| C-008 | Clem and Kogan, PRB 2012 | full_text | confirmed |
| C-009 | Porrati et al., Small Methods 2025 | full_text | confirmed |
| C-010 | Hou et al., PRL 2023 (preprint) | full_text | confirmed |
| C-011 | Nadeem et al., review (preprint) | full_text | confirmed |

## Appendix C: Limits of this review

- v1 only; v2 was not opened, so some points may already be changed there.
- Full texts of [18], [19], [20] and the 2016 FePt study were not read; hosts for [18] and [20] were blocked. Long sources were read in the passages relevant to the claim.
- [23], [24], [25], [27] and several background references were not opened for content.
- No raw data; values read from plots carry the stated reading uncertainties.
