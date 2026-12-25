# Review of "Disentangling Spin and Orbital Contributions in the Search for Altermagnetic Terahertz Conversion in RuO2"

| | |
|---|---|
| Paper | arXiv:2611.09098v1 |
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

The paper measures terahertz emission from RuO2(101) wedges under Fe, Ni and permalloy films, with and without Cu spacers. It reports that Fe injects spin and Ni and permalloy inject orbital angular momentum, that no inverse altermagnetic spin-splitting effect (IASSE) is seen, and that orbital-to-charge conversion is nearly isotropic. The polarity contrast between Fe and the Ni-based stacks, the thickness trends and the strong effect of a Cu spacer on anisotropy are clearly shown. The mechanistic conclusions hold only in narrower forms. The main reason is that no measurement calibrates or separates the spin and orbital channels. In addition, the Néel-domain state needed to interpret an IASSE null is not addressed, and several angular-data panels and numbers do not agree with one another (Fig. 3a against 3c-d, Fig. 4b against 4e, and the Ni correction implied by Figs. 3 and 4).

**In plain language.** The authors shine laser pulses on thin magnetic films on ruthenium oxide and record the terahertz radiation that comes out. The sign of the signal does depend on which magnet is used. That this is because one magnet sends "spin" and the others "orbital" motion is a reasonable idea but not yet proven, and the test for a new kind of magnetism in the oxide is inconclusive.

## 2. What the paper establishes

- Fe stacks and Ni or permalloy stacks emit with opposite polarity across the wedge, also with 2 nm Cu (B-01), with distinct thickness dependences (C-01).
- Separating M-odd from M-even emission is standard and sound (A-04); the wedge gives about 0.13 nm sampling (A-02).
- With the paper's corrections, RuO2(4)|Fe(3) shows no angular anisotropy within a few percent (D-05); Cu spacers produce a large two-fold anisotropy in Fe stacks (D-07, D-09).
- The low-thickness Fe peak is much more sensitive to Cu than the high-thickness one (C-06).
- Assigning anisotropy to altermagnetism requires controlling FM, spacer and interface (E-11).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Spin and orbital channels are proposed but not separated (B-04, B-05, B-06, E-10)

The assignment rests on polarity and thickness shape. No converter of known signs calibrates the Fe, Ni and Py injectors, and no stack is decomposed; the paper says relative spin and orbital currents from Ni cannot be independently quantified (p. 14). Experiments give RuO2 next to Py a Pt-like positive spin Hall angle [C-002, C-003], on which the Ni and Py polarity could be spin conversion, while another THz study finds a negative sign next to CoFeB [C-004]. What stands: an orbital channel is a plausible explanation of the Ni and Py polarity. Resolution: the same FM films on reference converters.

#### I-2: The thickness analysis does not fix the mechanism or the lengths (C-04, C-09)

The Cu spacer test leaves a Cu/RuO2 interface. The signal rise that sets λL = 0.21-0.41 nm lies below d_Xtal, where the paper says the film is not yet well ordered, the lengths have no uncertainties, and they are shorter than or comparable to the rutile cell. Resolution: parameters with uncertainties, fits above d_Xtal, a second spacer.

#### I-3: The IASSE null is not diagnostic and the exclusion argument is model dependent (E-01, E-02, E-03)

RuO2|Fe is flat, but the films' domain state is not controlled or characterized, although the effect is reported to be observable only with aligned Néel vectors [C-006]. RuO2|Cu|Fe shows the IASSE angular form. The paper rejects IASSE because E_101 rather than E_010 grows, but in its own Eqs. (3) and (4) both IASSE and anisotropic ISHE put the anisotropic term on E_010 alone, so a rise of E_101 is a change of the isotropic part either way. A negative IASSE term (the sign reported in [C-006]) on that part gives the same pattern, although it would have to grow while the spin current decays. What stands: nothing uniquely attributable to IASSE was detected, and the anisotropy depends strongly on the spacer.

#### I-4: The angular corrections are not mutually consistent (D-08)

E_y/E_x from Fig. 3 to the corrected Fig. 4 rises by about 4% for both Fe stacks and falls by about 3% for Ni, although the two named corrections should act in the same direction for all three. Fig. 4c has E_par amplitude 19 where half the E_perp modulation is 14 to 15. The mismatch is as large as the anisotropies at issue: with the Ni-direction factor, RuO2|Fe would not be flat. These are readings from the plots (factor uncertainty about ±2%). Resolution: correction factors and raw waveforms for each stack.

#### I-5: The comparison of spin and orbital anisotropy is weaker than stated (E-05, E-06, E-07, E-09)

Without spacer, the Ni stack is anisotropic and the Fe stack is not; "weaker under orbital injection" holds against Cu-spaced Fe stacks. Attributing the Ni anisotropy to the minority spin current assumes the sign of the orbital anisotropy from theory, and the Ni anisotropy does not follow the Cu dependence of the measured spin anisotropy. The calculated 39% spin anisotropy is absent in RuO2|Fe. What stands: if the Ni signal is mainly orbital and nothing cancels, the orbital anisotropy is probably modest, of order 20% or less.

## 4. Minor and cosmetic points

- D-12: η for RuO2(4)|Cu(2)|Fe(3) is 0.22 from Fig. 4b and about 0.44 from Fig. 4e; the Fe stack is more anisotropic than Ni on either value.
- D-01: Fig. 3a is labelled RuO2(4)|Fe(3) but its amplitudes (43, 63) match the Cu(2)|Fe data of Fig. 3d (43, 64), not Fig. 3c (92, 88).
- D-03: E_y is about 50% larger than E_x in Cu(2)|Fe, not 32%.
- C-05: the Cu-induced ΔA1 reduction reads about 55% (Py) and 22% (Ni), not 30-40%.
- C-02: RuO2|Fe shows a negative E_EAC lobe below d_Xtal. C-03: d_Xtal depends on the overlayer.
- C-08: intermixing is proposed without interface data. C-10: the Py fit deviates at large dR. D-10: η is not saturated at 2 nm.
- B-03: the sign comparison with Pt is not supported by [20].
- A-01, B-02, C-07, D-06, D-11, E-08: evidence only in the missing supplement.
- Reference [5] prints the first author's given name and surname interchanged.

## 6. References

[30], [31] and [37] support their use. [10] supports its use as background, and its alignment condition is not discussed. [12], [19] and [26] support in part (abstract only, or a different material system). [20] supports the statement about OHE and SHE but not the comparison with Pt. [10], [12] and [19] were read as abstracts.

## 7. Methods

Sound: wedge thickness scanning, odd/even separation, E_par/E_perp resolution, three injectors with spacer series. Gaps: sample and domain characterization, spin/orbital calibration, unreported correction factors, fit uncertainties, sample counts and data availability.

## 8. What would settle the open questions

1. Correction factors, raw waveforms and reconciled panels for all stacks (I-4).
2. Fe, Ni and Py films on converters with known spin and orbital Hall signs (I-1).
3. Films with characterized or field-aligned Néel domains (I-3).
4. Fit parameters with uncertainties, structural data against dR, a second spacer (I-2).
5. Hysteresis loops along x and y against Cu thickness (I-3, I-4).

There are no Critical findings; items 1 to 3 would resolve most Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: first disentanglement of spin and orbital conversion | established in part |
| B-04: Fe spin, Ni and Py orbital injection | established in part |
| B-06: substantial orbital contribution | established in part |
| E-01: no evidence for IASSE | established in part |
| E-03: interface-conditioned anisotropic ISHE | established in part |
| E-05: anisotropy weaker under orbital injection | established in part |
| E-06: orbital conversion largely isotropic | established in part |
| E-10: orbital transport and interface-conditioned SHE are key | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Wedge films | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Thickness sampling | 1 | Supported | none | High |
| A-03 | Néel vector geometry | 1 | Supported | none | High |
| A-04 | ±M separation | 1 | Supported | none | High |
| A-05 | Fe and Ni as sources | 1 | Supported | none | Medium |
| A-06 | Predicted OHE and SHE | 1 | Supported | none | High |
| B-01 | Polarity contrast | 1 | Supported | none | High |
| B-02 | Sign against Pt|Fe | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | RuO2 spin Hall sign | 2 | Partially Supported | Minor | Medium |
| B-04 | Fe spin, Ni and Py orbital | 2 | Partially Supported | Major | Medium |
| B-05 | First disentanglement | 2 | Partially Supported | Major | Medium |
| B-06 | Substantial orbital contribution | 2 | Partially Supported | Major | Medium |
| C-01 | Thickness dependences | 1 | Supported | none | High |
| C-02 | E_EAC threshold | 1 | Partially Supported | Minor | High |
| C-03 | d_Xtal as crystallinity | 2 | Unsupported | Minor | Medium |
| C-04 | Bulk IOHE rather than IOREE | 2 | Partially Supported | Major | Medium |
| C-05 | Peak reduction with Cu | 1 | Contradicted | Minor | High |
| C-06 | Fe peak suppression | 1 | Supported | none | Medium |
| C-07 | ISREE model fails | 2 | Cannot Evaluate | Minor | Medium |
| C-08 | Intermixed layer | 2 | Unsupported | Minor | Medium |
| C-09 | Diffusion lengths | 2 | Partially Supported | Major | Medium |
| C-10 | Fit quality | 1 | Partially Supported | Minor | High |
| D-01 | Fig. 3a sample label | 1 | Contradicted | Minor | High |
| D-02 | Fe raw anisotropy | 1 | Supported | none | High |
| D-03 | Cu|Fe raw anisotropy | 1 | Contradicted | Minor | High |
| D-04 | Ni raw anisotropy | 1 | Supported | none | High |
| D-05 | Fe corrected response | 1 | Supported | none | Medium |
| D-06 | Origin of Fe E_x-E_y difference | 1 | Cannot Evaluate | Minor | Medium |
| D-07 | Angular forms in Cu|Fe and Ni | 1 | Supported | none | High |
| D-08 | Correction to magnetization frame | 2 | Partially Supported | Major | Medium |
| D-09 | Small-Cu behaviour | 1 | Supported | none | High |
| D-10 | Saturation of anisotropy | 1 | Partially Supported | Minor | High |
| D-11 | EAC maximum near 2 nm Cu | 1 | Cannot Evaluate | Minor | Medium |
| D-12 | Anisotropy parameter values | 2 | Partially Supported | Minor | High |
| E-01 | No evidence for IASSE | 2 | Partially Supported | Major | Medium |
| E-02 | Polarization argument | 2 | Unsupported | Major | Medium |
| E-03 | Interface-conditioned AISHE | 2 | Partially Supported | Major | Medium |
| E-05 | Weaker anisotropy under orbital injection | 2 | Partially Supported | Major | Medium |
| E-06 | Orbital conversion isotropic | 2 | Partially Supported | Major | Medium |
| E-07 | Anisotropy follows spin channel | 2 | Unsupported | Major | Medium |
| E-08 | Calculated anisotropies | 2 | Cannot Evaluate | Minor | Medium |
| E-09 | Theory and experiment agree | 2 | Partially Supported | Major | Medium |
| E-10 | Results establish key mechanisms | 2 | Partially Supported | Major | Medium |
| E-11 | Need to disentangle | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Zhang et al., Coexistence and tunability of orbital and spin Hall effects in RuO2, arXiv:2507.21480v2 (2025) | full_text | confirmed |
| C-002 | D. Yang et al., Ferromagnetic interface engineering of spin-charge conversion in RuO2, arXiv:2512.21100 (2025) | full_text | confirmed |
| C-003 | Y. Wang et al., Absence of transport altermagnetic spin-splitting effect in RuO2, arXiv:2503.07985 (2025) | full_text | confirmed |
| C-004 | J. Jechumtal et al., Spin- to charge-current conversion in altermagnetic candidate RuO2 probed by terahertz emission spectroscopy, arXiv:2508.11481 (2025) | full_text | confirmed |
| C-005 | D. T. Plouff et al., Revisiting altermagnetism in RuO2: a study of laser-pulse induced charge dynamics by time-domain terahertz spectroscopy, arXiv:2412.11240 (2024) | full_text | confirmed |
| C-006 | C.-T. Liao et al., Separation of Inverse Altermagnetic Spin-Splitting Effect from Inverse Spin Hall Effect in RuO2, Phys. Rev. Lett. 133, 056701 (2024) | abstract | confirmed |
| C-007 | Y. Liu et al., Inverse Altermagnetic Spin Splitting Effect-Induced Terahertz Emission in RuO2, Adv. Opt. Mater. 11, 2300177 (2023) | abstract | confirmed |
| C-008 | Y. Xu et al., Orbitronics: light-induced orbital currents in Ni studied by terahertz emission experiments, Nat. Commun. 15, 2043 (2024) | abstract | confirmed |
| C-009 | T. Guan et al., Evidences of sub-nanometer orbital diffusion lengths in heavy metals using terahertz emission spectroscopy, arXiv:2504.15553 (2025) | full_text | confirmed |
| C-010 | Z. Q. Wang et al., Inverse Spin Hall Effect Dominated Spin-Charge Conversion in (101) and (110)-Oriented RuO2 Films, Phys. Rev. Lett. 133, 046701 (2024) | abstract | confirmed |
| C-011 | C. He et al., Evidence for single variant in altermagnetic RuO2(101) thin films, arXiv:2508.13720 (2025) | full_text | confirmed |
| C-012 | L. Šmejkal, J. Sinova, T. Jungwirth, Emerging research landscape of altermagnetism, Phys. Rev. X 12, 040501 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

The supplementary material (S1-S8) was not available. [10], [12], [19] and Xu et al. were read as abstracts only. [32], [33] and the other background references were checked as records, not read; no finding rests on them. No data or code were available. Plot values were read from rendered figures (about ±2 units in Figs. 3 and 4a-c, ±5 to ±7 in Fig. 2). Priority of the "first" claim cannot be established by search. The order-of-magnitude and fraction estimates in B-04 and E-09 assume equal transmission and simple additive channels.
