# Review of "Observation of superlubric sliding ferroelectricity"

| | |
|---|---|
| Paper | arXiv:2612.13844v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper stacks two aligned MoS2 monolayers with a monolayer hBN spacer between them and reports that the structure is still a sliding ferroelectric. That central result holds: operando dark-field TEM shows field-driven, hysteretic domain switching at room temperature, and two charge-sensing methods give an interlayer potential step about a quarter of that of bilayer MoS2. The wall-width estimate of a tenfold lower stacking barrier and the reversal of polarization on rotating hBN by 180° are also supported, each from one device. The weakest headline is the tenfold lower switching energy as a benefit of superlubricity: the number reproduces, but in device T2 a factor of 3.7 of it is the smaller polarization step (measured on a separate KPFM sample), the coercive voltage falls only 2 to 5 times, and loop shape and pinning differences between regions are not controlled.

**In plain language.** Sliding one atom-thin sheet over another can flip a tiny built-in voltage, which could store a bit. The authors put a mismatched sheet in the middle to make sliding easier, and the flipping still works. The claimed tenfold energy saving is partly because the stored signal itself got weaker. The memory also loses one of its two states after some hours, which the paper reports.

## 2. What the paper establishes

- Switchable, hysteretic polarization across an incommensurate spacer at room temperature (C-01, C-04, F-02).
- AB and BA remain the low-energy stackings, shown by intensity-level counting (A-02); walls are 3.4 times wider and the inferred barrier about ten times lower, given equal wall stiffness (A-03, A-04).
- An interlayer potential step of 26 to 27% of bilayer MoS2 by KPFM and by graphene sensing, with the MM value matching published work (B-01, B-02, B-03). Vacuum-gap separation alone would not give this (B-04).
- In one device, the two hBN orientations give opposite polarization for the same MoS2 stacking (D-02, D-05). The tilt-series control of the DF contrast sign is well designed (D-01).
- Two-state write and read in a transistor at 1.5 K (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The tenfold switching-energy saving is not isolated as an effect of superlubricity (C-06, C-07)

The paper defines ΔU = 2P E_c, so lower polarization does lower ΔU and the ratio stands for the regions measured. P is taken from the KPFM sample K1, not from the switched devices: ΔV_P is 56 against 15 mV (3.7 times). In T2, V_c falls from 0.85 to 0.33 V (2.6 times). In T3 the half-widths read from Fig. 3b are about 8.9 V (MM), 3.8 V (MBM_I) and 1.85 V (MBM_II), ratios of 2.3 and 4.8. Lower polarization is a cost as much as a saving, since it also shrinks the read-out signal. The coercive voltage itself is set by pinning: T1 shows none, the two MBM regions of T3 differ twofold, the T2 loops are asymmetric and unsaturated, the T3 MM loop width is set largely by one jump between +13 and +15 V, and the MM and MBM regions differ strongly in domain size. The paper says the value can vary between devices; its abstract and conclusion still state an order of magnitude. What stands: in the two devices compared, 2P E_c is about ten times lower, with a coercive voltage 2 to 5 times lower. It would be resolved by saturated, repeated loops on several devices with matched domain geometry, reporting V_c and ΔV_P separately, or single-wall depinning fields.

## 4. Minor and cosmetic points

- Switching energies carry no uncertainty, assume equal ΔV_P for the two hBN orientations (the cited theory finds 0.50 and 0.30 pC/m in its strained cell), and use ε_MoS2 and ε_hBN values not confirmed from the sources (C-05). The ratio is insensitive to ε_hBN.
- The upward switch at -0.41 V in Fig. 4e cannot be a field threshold if every step returned to 0 V, as Methods states, because earlier steps had already applied 0 V and kept -P. It looks like time- or history-dependent depinning (E-02).
- The tilt series bounds the MBM spacing to about 6.8 to 10.6 Å; it is consistent with 9.5 Å but does not determine it (D-03).
- The graphite-contact explanation of the T1 asymmetry is untested; unequal domain-area limits also appear in the T3 MM region, which has bottom hBN and a symmetric sweep (C-03).
- Spontaneous loss of the -P state may come from imprint as well as a low barrier; no MM retention control is shown (E-03).
- The low-energy memory outlook inherits the signal and retention limits (E-05).
- The abstract does not say that the transistor data were taken at 1.5 K.
- The hBN orientation (0° or 180°) is unknown for every device, including which of MBM_I and MBM_II is which; the schematics in Figs. 1b and 3c draw a specific one.
- No data or code availability statement; a Zenodo record with the paper's title exists with restricted access.

## 5. Concerns raised at intake

None (standard review; the run was automated and the question was not asked).

## 6. References

The theory sources support their use: the supplement of Huang et al. shows the sign reversal on rotating hBN [C-001], Yang and Wu predict the lower barrier [C-002], and Ferreira et al. give the 0.45 Å decay length for a vacuum gap [C-003]. The MM potential benchmarks agree [C-004 to C-006]. Month-long retention is confirmed for bilayer BN [C-007]; the MoS2 retention figure was not verified [C-009]. The dielectric constants could not be confirmed: ref. 51 does not print ε_hBN [C-010], and ref. 52 was read only as an abstract [C-011]. The MoS2/hBN superlubricity paper was not read [C-012].

## 7. Methods

DF-TEM contrast analysis is sound, with a useful tilt control. The domain-area analysis lacks segmentation rules, sweep protocol and repeated saturated loops. KPFM and graphene sensing agree to about 10% but carry no uncertainties. The MM reference differs from MBM in more than commensurability, and there is no retention control. The barrier and rotation results rest on one device each. Data were not openly available at the time of review.

## 8. What would settle the open questions

1. Saturated, repeated loops on several MM and MBM devices of matched twist and size, or single-wall depinning fields (resolves I-1).
2. A second 0°/180° device with KPFM or graphene sensing on both orientations.
3. MM transistor retention under the same 1.5 K protocol as P2, and repeated upward poling series.
4. Barrier estimate from a second TEM device.
5. A denser tilt series with d fitted; uncertainties on ΔV_P, V_c and ΔU; open data and code.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-02: superlubric sliding ferroelectricity demonstrated | established (as the paper defines the term) |
| C-01: room-temperature switching | established |
| E-01: FeFET memory operation | established (at 1.5 K) |
| B-01: about a quarter of the MM potential | established |
| A-04: barrier about ten times lower | established (one device, equal-stiffness assumption) |
| C-06: switching energy ten times lower | established in part |
| D-02: hBN rotation reverses polarization | established (one device) |
| D-05: different polarization mechanism | established (mechanism not identified) |
| F-03: new design space | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | hBN aligned with MoS2 | 1 | Supported | none | High |
| A-02 | AB/BA remain ground states | 2 | Supported | none | Medium |
| A-03 | Domain walls 3.4x wider | 2 | Supported | none | High |
| A-04 | Barrier about 10x lower | 2 | Supported | none | Medium |
| A-05 | Less twist relaxation | 2 | Supported | none | Medium |
| B-01 | About a quarter of MM potential | 2 | Supported | none | Medium |
| B-02 | MM KPFM matches literature | 1 | Supported | none | High |
| B-03 | Transport agrees with KPFM | 1 | Supported | none | High |
| B-04 | Separation alone predicts <0.1% | 2 | Supported | none | Medium |
| C-01 | Room-temperature switching | 2 | Supported | none | High |
| C-02 | T1 weak pinning | 1 | Supported | none | High |
| C-03 | Graphite pinning explains asymmetry | 2 | Unsupported | Minor | Medium |
| C-04 | Hysteretic switching | 2 | Supported | none | High |
| C-05 | Switching-energy values | 2 | Partially Supported | Minor | High |
| C-06 | Switching energy 10x lower | 2 | Partially Supported | Major | Medium |
| C-07 | Saving due to superlubricity | 2 | Partially Supported | Major | Medium |
| D-01 | Same contrast sign across regions | 2 | Supported | none | High |
| D-02 | hBN rotation reverses P | 3 | Supported | none | Medium |
| D-03 | Tilt series confirms d | 2 | Partially Supported | Minor | High |
| D-04 | Theory predicts reversal | 2 | Supported | none | High |
| D-05 | Different polarization mechanism | 3 | Supported | none | Medium |
| E-01 | FeFET memory operation | 2 | Supported | none | High |
| E-02 | Poling switching points | 2 | Partially Supported | Minor | Medium |
| E-03 | Low barrier causes relaxation | 2 | Partially Supported | Minor | Medium |
| E-04 | Conventional retention | 1 | Supported | none | Medium |
| E-05 | Low-energy memory potential | 2 | Partially Supported | Minor | Medium |
| F-01 | Coexistence was open | 1 | Supported | none | Medium |
| F-02 | Superlubric sliding FE shown | 3 | Supported | none | Medium |
| F-03 | New design space | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Huang, Kang & Bennett, arXiv:2606.17502 (2026) | full_text | confirmed |
| C-002 | Yang & Wu, Appl. Phys. Rev. 12, 021417 (2025) | full_text | confirmed |
| C-003 | Ferreira et al., Sci. Rep. 11, 13422 (2021) | full_text | confirmed |
| C-004 | Wang et al., Nat. Nanotechnol. 17, 367 (2022) | full_text | confirmed |
| C-005 | Deb et al., Nature 612, 465 (2022) | full_text | confirmed |
| C-006 | Liang et al., Phys. Rev. X 12, 041005 (2022) | full_text | confirmed |
| C-007 | Yasuda et al., Science 372, 1458 (2021) | full_text | confirmed |
| C-008 | Bian et al., Science 385, 57 (2024) | abstract | confirmed |
| C-009 | Yang, T. H. et al., Nat. Electron. 7, 29 (2024) | metadata | unverified |
| C-010 | Min et al., arXiv:2609.30491 (2026) | full_text | confirmed |
| C-011 | Laturia et al., npj 2D Mater. Appl. 2, 6 (2018) | abstract | unverified |
| C-012 | Liao et al., Nat. Mater. 21, 47 (2022) | metadata | unverified |
| C-013 | Figueiredo et al., Adv. Mater. e75828 (2026) | full_text | confirmed |
| C-014 | Li et al., Nat. Commun. 9, 1271 (2018) | abstract | confirmed |
| C-015 | Data record for this paper, Zenodo doi:10.5281/zenodo.24695661 (restricted) | metadata | unverified |
| C-016 | Sung et al., Phys. Rev. Mater. 3, 064003 (2019) | metadata | unverified |
| C-017 | Alden et al., Proc. Natl. Acad. Sci. U.S.A. 110, 11256 (2013) | metadata | unverified |

## Appendix C: Limits of this review

- Citations are only partly verified: C-009, C-012, C-015, C-016 and C-017 were not opened; C-011 and C-008 were read as abstracts, and C-011 remains unverified for the value used.
- The publisher pages for C-009 and C-011 returned HTTP 503; repository hosts that may hold C-009 and C-012 were not reachable under the session's network settings.
- Several sources were read as arXiv versions, not the published ones.
- The authors' data record is restricted, so no raw data or analysis code was examined.
- Values from plots were read by eye from 300-400 dpi renders (about ±0.5 V on T3 coercive voltages, ±0.03 on ΔA).
- d_FE values used in the recomputation (1.24 and 1.57 nm) are the reviewer's assumption.
- The remark in D-02 about translation averaging is a perturbative argument by the reviewer, not checked by calculation.
