# Review of "Geometric Superconducting Diode Effect in an NbN Nanoring"

| | |
|---|---|
| Paper | arXiv:2607.20794v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a superconducting diode effect in a curved 10 nm NbN wire. The effect itself is well shown: the two critical currents differ by up to about 90 µA (efficiency about 28 % at 2 K), the sign reverses with field, the retrapping current stays at 20 µA, and the device rectifies. What is weaker is the explanation and the generalisation. One control, a different shape measured at a single field, cannot show that the designed curvature, rather than uneven wire edges or lead geometry, causes the effect. The printed temperature law does not match the data or the curve drawn over them (a minor, correctable error), and the link between ΔIc and superfluid density is loose. The device is also an open arc rather than a closed ring, and the SEM scale bar disagrees with the stated dimensions.

**In plain language.** A tiny bent superconducting wire lets more current flow one way than the other when a magnet is applied, and that is convincingly measured. The paper has not yet proved that the bend is the reason. Some of its curve-matching does not add up as written.

## 2. What the paper establishes

- A field-controlled diode effect in one single-layer NbN device, with polarity set by the field sign (B-04, F-01), antisymmetric in field and absent at zero field (B-01, B-05).
- A maximum efficiency of about 28 % at 2 K (B-06).
- At low field the two critical currents shift in opposite directions while their mean stays nearly constant (B-09), consistent with an edge-screening model (E-02).
- Reciprocal, field-independent retrapping currents, consistent with heating (B-10, E-01).
- Half-wave rectification under square and sine drive (C-01, C-02).
- η_max(T) follows the normalised BCS gap curve closely for this device (D-05).
- Field sweeps, zero-field check, both current polarities and a temperature–field map are done well.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The attribution to designed geometry is not isolated (E-04, F-03)

The control (Fig. 1(d)) is a short constriction with a larger critical current and different leads, shown by one I–V trace at 400 G. Zero-field symmetry is required by time reversal and does not test the source of inversion breaking. Films with no designed asymmetry show about 20 % efficiency [C-001], and straight NbN micro-bridges about 30 %, with three of seven identically made ones showing none [C-008]. A single-material (NbTiN) constricted-nanowire diode, above 24 % at 2 K, was already reported [C-009, preprint], and no dependence on radius or width is shown, so no design rule follows. The data do show that this arc device has a large effect. Mirrored arcs and straight wires of equal width, each swept in field on several devices, would settle it.

#### I-2: The superfluid-density association is loose (D-06)

ΔIc_max falls to 0.48, 0.29 and 0.09 of its 2 K value at 6, 7 and 8 K; the ns curve gives about 0.62, 0.41 and 0.15. The data are nearer ns than the gap, but well below it. Because ΔIc = η × (|Ic+| + |Ic−|), its trend follows from those of η and Ic without any separate superfluid-density mechanism. Plotting ΔIc_max against η_max·Ic with error bars would test this.

## 4. Minor and cosmetic points

- A-01: SEM scale bar gives ≈ 400 nm inner diameter and ≈ 100 nm width, against 600 nm and 118 nm stated.
- A-02: The device is an open Ω-shaped arc, not a closed ring.
- A-05: Ref. [39]'s abstract gives 10⁷ A/m² for tunnel junctions, not granular films or arrays.
- A-07: α = 0.1043 in Eq. (1) is unexplained; α = 2/π gives 2.66 kG, above the measured range; a stability field does not show entry.
- A-09, E-06: The edge-barrier and mixed-mechanism explanations are untested.
- B-03: ΔIc at +760 G is −93 µA by the paper's definition (cosmetic).
- B-07: Efficiency peaks nearer 0.9–1.0 kG than 760 G, by a point or two; the Fig. 2(a) markers sit near 660 G.
- C-03, C-04: The supplement (2–7 K rectification, three devices, 100 cycles) was not available.
- D-02: Eq. (3) and the legend of Fig. 4(b) give (1 − T/Tc)^(3/2), which is 0.58 and 0.25 of its 2 K value at 4 and 6 K, against 0.82 and 0.43 measured. The drawn curve matches 1 − (T/Tc)^(3/2), which describes the data but is not the depairing law named in the text. The Abstract and Conclusion do not use it.
- D-03: Ic+/Ic− is constant at 0.61 from 2 to 5 K but 0.96 at 8 K.
- E-05: The depairing argument rests on the fit of D-02, which is not to a depairing law.
- F-04: One material cannot guide material selection.
- Also: Fig. 1(d) is cited for polarity reversal where 1(c) is meant; Ref. [6] has article number 027001, not 094002; two equations are numbered (3); Rn is 1.3 kΩ in the text and ≈ 1.5 kΩ in Figs. 1 and 4; Vdc ≈ 0 above the larger Ic under sine drive is not explained; typos "gate-difined", "Thdevice", "nonreciprocitiy".

## 5. Concerns raised at intake

None: standard review.

## 6. References

Refs. [6], [10] and [46] support their use. Refs. [42] and [44] support it in part (different material or topology). Ref. [39] does not support its use on the evidence of its abstract. Refs. [38], [41], [43] and [45] could not be judged: only abstracts or the record were reached. Not cited but relevant: Suri et al., arXiv:2209.05754 [C-008].

## 7. Methods

Sound: field and polarity symmetry checks, dense field sweeps, temperature–field mapping, separation of switching and retrapping currents. Gaps: no sweep protocol or switching statistics; no uncertainties; a single mismatched control; dimensions inconsistent with the micrograph; a temperature-law curve not matching its stated function; unexplained constant in Eq. (1); no supplement or data.

## 8. What would settle the open questions

1. Mirrored arcs and same-width straight wires, several of each, full field sweeps (I-1). No Critical finding exists; this is the most decisive experiment.
2. ΔIc_max against η_max·Ic with uncertainties (I-2).
3. A corrected Eq. (3), residuals, and a depairing-current estimate (D-02, E-05).
4. The supplementary figures and switching distributions.
5. Calibrated dimensions; a TDGL calculation of the measured outline.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: diode effect demonstrated | established |
| E-04: inversion breaking solely from geometry | established in part |
| B-04: pronounced, switchable nonreciprocity | established |
| B-06: maximum efficiency 28.1 % | established |
| B-09: redistribution without loss at low field | established |
| D-05: η_max follows the gap | established |
| D-06: ΔIc_max associated with superfluid density | established in part |
| C-01: square-wave rectification | established |
| C-02: sine-wave rectification | established |
| F-03: minimal platform and design principle | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ring dimensions | 1 | Contradicted | Minor | High |
| A-02 | Device is a nanoring | 1 | Partially Supported | Minor | High |
| A-03 | Transition temperature | 1 | Supported | none | Medium |
| A-04 | Critical current density | 1 | Supported | none | Medium |
| A-05 | Granular reference value | 1 | Unsupported | Minor | Medium |
| A-06 | Hysteresis not granular | 1 | Supported | none | Medium |
| A-07 | Vortex entry field | 1 | Unsupported | Minor | High |
| A-08 | No flux-flow branch | 1 | Supported | none | Medium |
| A-09 | Edge barrier explanation | 1 | Unsupported | Minor | Medium |
| B-01 | Zero-field symmetry | 1 | Supported | none | High |
| B-02 | Values at +760 G | 1 | Supported | none | High |
| B-03 | Sign of ΔIc | 1 | Contradicted | Cosmetic | High |
| B-04 | Polarity reversal | 1 | Supported | none | High |
| B-05 | Antisymmetry and field profile | 1 | Supported | none | High |
| B-06 | Maximum efficiency | 1 | Supported | none | Medium |
| B-07 | 760 G is optimal | 1 | Partially Supported | Minor | Medium |
| B-08 | Symmetric control | 2 | Supported | none | Medium |
| B-09 | Mean Ic flat at low field | 1 | Supported | none | High |
| B-10 | Retrapping current reciprocal | 1 | Supported | none | High |
| C-01 | Square-wave rectification | 1 | Supported | none | High |
| C-02 | Sine-wave rectification | 1 | Supported | none | Medium |
| C-03 | Rectification 2–7 K | 1 | Cannot Evaluate | Minor | High |
| C-04 | Three devices, 100 cycles | 2 | Cannot Evaluate | Minor | High |
| D-01 | Sharp switching at all T | 1 | Supported | none | Medium |
| D-02 | 3/2 law describes Ic(T) | 2 | Contradicted | Minor | High |
| D-03 | Same T evolution for both | 1 | Partially Supported | Minor | High |
| D-04 | Both decrease monotonically | 1 | Supported | none | High |
| D-05 | Efficiency follows the gap | 2 | Supported | none | Medium |
| D-06 | ΔIc tracks superfluid density | 2 | Partially Supported | Major | Medium |
| E-01 | Thermal retrapping | 1 | Supported | none | Medium |
| E-02 | Meissner superposition model | 1 | Supported | none | Medium |
| E-03 | Switching-instability origin | 1 | Supported | none | Medium |
| E-04 | Solely designed geometry | 2 | Partially Supported | Major | Medium |
| E-05 | Depairing mechanism plausible | 2 | Unsupported | Minor | High |
| E-06 | Vortex-ratchet interplay | 2 | Unsupported | Minor | Medium |
| F-01 | SDE demonstrated | 1 | Supported | none | High |
| F-02 | Existing platforms are complex | 1 | Supported | none | Medium |
| F-03 | Minimal platform and design rule | 2 | Partially Supported | Major | Medium |
| F-04 | Material selection guidance | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hou et al., PRL 131, 027001 (read as arXiv:2205.09276) | full_text | confirmed |
| C-002 | Stan et al., PRL 92, 097003 | abstract | confirmed |
| C-003 | Kuit et al., arXiv:0801.2283 | full_text | confirmed |
| C-004 | Lachowski et al., Commun. Mater. 6, 169 | abstract | confirmed |
| C-005 | Engel et al., SUST 28, 114003 | abstract | unverified |
| C-006 | Tinkham et al., PRB 68, 134515 | abstract | corrected |
| C-007 | Jiang et al., PRB 103, 014502 (read as arXiv:2101.01931) | full_text | confirmed |
| C-008 | Suri et al., arXiv:2209.05754 | full_text | confirmed |
| C-009 | Zhang et al., Adv. Quantum Technol. 7, 2300378 (read as arXiv:2306.11935) | full_text | confirmed |
| C-010 | Mandal et al., PRB 102, 060501 (read as arXiv:2003.12398) | full_text | confirmed |
| C-011 | Flötotto et al., Sci. Adv. 4, eaar7214 | abstract | unverified |
| C-012 | Bardeen, Rev. Mod. Phys. 34, 667 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary material (Figs. S1–S4, fabrication details) was not supplied, not on arXiv and not listed on the publisher's page.
- The published version (Supercond. Sci. Technol. 39, 085013) was not read beyond its landing page; findings apply to arXiv v1.
- Refs. [38], [39], [41], [45] were read as abstracts only and [43] not at all; refs. [6], [10], [44], [46] as preprints.
- Records of refs. [3], [5], [13], [20], [22], [23] were not checked; [32] only as a preprint record.
- Refs. [38] (C-005), [45] (C-011) and [43] (C-012) remain unverified; no verdict rests on them.
- The verification pass corrected one source description (C-006, A-09 wording).
- Plot values were read from embedded images, with the stated reading uncertainties; raw data were not available.
- The checklist source works cited by the method's cards were not opened and no finding rests on them.
