# Review of "Intertwined magnetoresistance and Hall multifunctionality in a non-coplanar magnetic Weyl semimetal DyB4"

| | |
|---|---|
| Paper | arXiv:2607.28283v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that DyB4 shows four magnetotransport responses at once: extremely large magnetoresistance (XMR), chiral-anomaly-like negative magnetoresistance, a large anomalous Hall conductivity and a topological Hall effect. The XMR and the field-driven magnetic states are well shown. The mechanisms and the quantitative Hall results are not. The most decisive reason is that the carrier densities and mobilities quoted at 2 K, which underlie the XMR explanation, give a zero-field resistivity about 13–30 times too large and a 14 T magnetoresistance of about 2 % instead of 17000 % (I-1). The topological Hall signal, a remainder after two subtractions, is not separated from artefacts of that procedure (I-2), and the Hall background drawn does not follow from the printed fit (I-5).

**In plain language.** The material's electrical resistance really does rise enormously in a magnetic field. The explanations offered for this and for three other effects are not yet backed by the numbers. Some could be ordinary magnetic scattering or artefacts of how one signal was subtracted from another.

## 2. What the paper establishes

- M(H), susceptibility and neutron intensities show a field sequence with a magnetization plateau and a polarized state, with antiferromagnetic order surviving in-plane fields (A-01, A-02, A-05).
- A very large, non-saturating transverse magnetoresistance at low temperature, shown as ρ(T) and MR(H) for two field directions (C-01, C-02). This is the firmest transport result.
- A negative longitudinal magnetoresistance above TN, and a fall from a maximum below it (C-04, narrowed).
- Electron-dominated Hall response (D-01).
- An anomalous Hall step accompanying the magnetization (E-02, narrowed).
- A Hall residual in the intermediate-field window (E-06, narrowed).
- Low-temperature 14 T points of the anomalous Hall conductivity that follow a power law near 1 (E-03, narrowed).
- DFT finds steep bands and Weyl crossings for moments polarized along c (B-01 narrowed, B-03, F-01).
- GdB4 is correctly cited as a related case (C-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The fitted carriers cannot describe the sample (D-02, D-04, D-05)

Using the 2 K values on p. 9 (electrons 5.86×10²¹ cm⁻³ at 328 cm²/Vs; holes 6.16×10¹⁸ cm⁻³ at 6075 cm²/Vs) in the standard two-carrier Drude tensor (calculation):

| Quantity | From the fit | From the paper's data |
|---|---|---|
| ρ(0 T) | 3.2×10⁻⁶ Ω cm | 1.1×10⁻⁷ (from MR and Fig. 4a) to 2.5×10⁻⁷ (Fig. 4c) |
| MR at 14 T | 2 % | 17258 % |
| ρxy at 14 T | −1.48 µΩ cm | −2.9 measured; −2.4 drawn as ordinary part (Fig. 6a) |
| ρxy at 4 T | −0.40 µΩ cm | about −0.41 |

The fit matches the low-field Hall slope it was made on, and little else. Even the measured ρxx at 1 T (about 9.5×10⁻⁷ Ω cm, Fig. 4a) is below the fit's zero-field value. The quoted hole pocket carries 1.9 % of the fitted conductivity and under 0.2 % of the measured one, so restricting it cannot raise the resistivity 170-fold. The proposed XMR mechanism is contradicted by these numbers, and the argument against compensation loses its basis. The measured ρ0 implies dominant mobilities near 10⁴ cm²/Vs. A misprint in the quoted values (Table S7 was not available) would change this. **To resolve:** a joint fit of ρxx(B) and ρxy(B).

#### I-2: The topological Hall signal may come from the subtraction (E-06, E-07)

The residual ρxy − ρOHE − Rs·M peaks exactly where the Hall step lags the scaled magnetization step by a few tenths of a tesla (Fig. 6a). Magnetization and Hall data come from specimens of different or unstated shape, with no demagnetization correction described. With µ0Ms ≈ 1.65 T, a demagnetizing-factor difference of 0.2–0.4 moves the two transitions by about 0.1–0.2 and 0.25–0.5 T (estimate; shapes partly assumed), enough to make much of such peaks. A smaller residual of about 0.1 µΩ cm persists in the plateau, where a field offset does not act; it could be chirality or a phase-dependent Rs [C-002], and Rs itself rests on the background of I-5. **To resolve:** M and ρxy on the same polished crystal.

#### I-3: The scaling does not show skew scattering (E-03, E-04)

In Fig. 6d only the low-temperature 14 T points follow the α = 0.94 line; others drop from about 10³ to 40 Ω⁻¹cm⁻¹ at almost constant σxx. At 14 T, σxx changes only twofold and is set mostly by orbital magnetoresistance. At 2 K between 7 and 14 T, ρA is constant while ρxx rises 2.8-fold, giving σA ∝ σxx^2.0 (calculation from Figs. 4a, 6b). The review the paper cites places skew-scattering dominance above about 10⁶ Ω⁻¹cm⁻¹, a decade above these data [C-004]. The "cooperative" origin is therefore not shown: DFT says an intrinsic term should exist, not how much of the measured value it is, and nothing isolates skew scattering. **To resolve:** scaling across crystals of different residual resistivity in one magnetic state.

#### I-4: Negative magnetoresistance is not shown to be a chiral anomaly (C-05, C-08)

Below TN the longitudinal MR stays positive; the "negative" part is a fall from a peak, sharp near the transition fields and then flat (Fig. 4d,g). Negative MR only for H∥I, in two current directions, keeps the anomaly possible, which is what "chiral-anomaly-like" can carry, but does not establish the attribution the paper draws (§4, §7). For H∥c∥I the computed Weyl points apply, but the 5 K curve is flat, not falling, above about 7 T (Fig. 4g). For H∥b the paper's own §2–§3 imply the antiferromagnetic state survives to 14 T and has no Weyl points when unperturbed, and no calculation is shown for in-plane magnetization. Negative MR also appears at 25 K, above TN, where the zero-field resistivity data point to strong spin-disorder scattering (Fig. 4c). No B² analysis is shown. Current jetting is said to be excluded in supplementary figures that were not available (C-06). **To resolve:** angle-resolved longitudinal ρ(B) in the polarized state, compared with spin-disorder scaling, and Weyl calculations per field direction.

### 3.2 Major

#### I-5: The anomalous Hall background is not secured (E-01, E-02, E-05)

The ordinary Hall part is described by a multi-carrier model at low field plus a constant anomalous term in the saturated state (p. 10), across two metamagnetic transitions; the high-field parameters are not stated. The drawn background reaches about −2.4 µΩ cm at 14 T, while the quoted 2 K parameters give −1.48; the gap exceeds the 0.5 µΩ cm anomalous term. The 14 T conductivities do follow arithmetically from the plotted ρA and ρxx (1.46×10³ against 1478 quoted), so the open point is ρA itself. The saturated state may have its own fit (Fig. S20, not available). An anomalous signal exists; the sizes up to 1.6–2×10⁴ Ω⁻¹cm⁻¹ and the ranking against other materials are not established. No uncertainties are given. **To resolve:** the decomposition repeated with different backgrounds, including one fitted in the saturated state, with the spread.

#### I-6: The intermediate non-coplanar ferromagnetic phase (A-03)

A linear fall of neutron intensity between about 5.5 and 6.5 T is also what two coexisting phases give, and demagnetization in the thinned plate (if c is its normal; not stated) could widen a sharp step by about 0.7 T. The refinements may settle it; they were not available.

#### I-7: Weyl points "near the Fermi level" (B-01)

The Fermi level was moved by an unstated electron-count adjustment, and only moments along c are shown.

#### I-8: Weak coupling and the fourfold combination (F-02, F-03)

The resistivity falls about 30-fold from 25 K to 2 K with a sharp drop at TN, so the 4f moments strongly affect transport above TN, even if the bands are d–p. Of the four responses, XMR stands; negative-going MR and an anomalous Hall signal are seen; the chiral-anomaly and chirality attributions are not established.

## 4. Minor and cosmetic points

- A-04: non-coplanarity in the plateau rests on unavailable refinements. A-06: chirality values are only in Table S2.
- B-02, B-04: proximity of Weyl points depends on the shift; the largest AHC peaks (+0.7, +0.9 eV) are far from the marked Weyl energies.
- B-05: conduction d states of Dy are 5d, not 4d (the 4d shell is filled core). Reference [55] is by its title about 5d materials. This recurs in §1, §3, §7 and §8.
- C-04: below TN the "negative" magnetoresistance is a fall from a positive peak, as the Fig. 4f caption discloses; the wording should say so.
- C-03: positive sign alone does not show an orbital origin. C-06: jetting test not available.
- D-03: the Lifshitz-transition suggestion rests on the fit of I-1.
- E-08, E-09: both follow from the subtraction of I-2.
- Fig. 2 caption swaps panels (d) and (e). "Figure 2b" on p. 9 is cited for a Fermi-surface trend (it is a phase diagram). The neutron wavelength appears as "~1 Å" and 1.486 Å. Fig. 6e labels "In6" where the text has In0.6.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Six sources were read: GdB4 [C-001] and the DyB4 structure work [C-006] support their uses; the jetting test [C-003] and the XMR review [C-005] are used appropriately; the AHE review [C-004] supports the decomposition form but places DyB4 outside the skew-scattering regime (as the paper's Fig. 6 caption also does); the THE review [C-002] supports the caution about fragile textures and also warns against the AHE ∝ M subtraction. Five of the six were read as preprints. Reference [55] was checked by record and title only [C-007]. The other references of the paper were record-checked at most in part and not read.

## 7. Methods

Sound: correlated magnetometry and neutron field scans with isotopic boron; transverse magnetoresistance shown as raw temperature and field data; DFT settings stated; a spine/edge contact test reported. Gaps: no demagnetization or sample-shape information, Hall fit not checked against ρxx, background sensitivity not explored, unstated Fermi-level shift, few uncertainties, data on request only, supplement absent.

## 8. What would settle the open questions

Smallest set for the Critical findings (1–4):

1. Joint σxx/σxy fit over 0–14 T (I-1; also I-5).
2. M(H), ρxx and ρxy on one polished crystal with demagnetization correction (I-2; also I-5).
3. AHE scaling across crystals of different residual resistivity (I-3).
4. Angle-resolved longitudinal MR with spine/edge data, and Weyl calculations for in-plane magnetization (I-4).

For the Major findings:

5. Neutron refinements testing phase coexistence (I-6); the Fermi-level shift and quantum oscillations (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: Sequence of magnetic states | established |
| B-01: Steep bands and Weyl points | established in part |
| C-01: XMR magnitude | established |
| C-05: Chiral-anomaly origin | not established |
| D-05: Hole-pocket mechanism of XMR | contradicted |
| E-02: Size of the AHC | established in part |
| E-04: Cooperative origin of the AHC | not established |
| E-07: Chirality-driven THE | not established |
| F-01: Magnetic Weyl semimetal candidate | established |
| F-02: Weakly coupled carriers and moments | established in part |
| F-03: Fourfold combination | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Field sequence for H∥c | 1 | Supported |  | High |
| A-02 | In-plane field and TN | 1 | Supported |  | Medium |
| A-03 | NCFM phase from neutrons | 2 | Unsupported | Major | Medium |
| A-04 | Non-coplanar plateau | 2 | Partially Supported | Minor | Medium |
| A-05 | Sequence of magnetic states | 2 | Supported |  | Medium |
| A-06 | Chirality of NCP and NCFM | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | Steep bands and Weyl points | 2 | Partially Supported | Major | High |
| B-02 | CFM Weyl points close to EF | 2 | Partially Supported | Minor | High |
| B-03 | Computed intrinsic AHC | 2 | Supported |  | Medium |
| B-04 | AHC peaks at Weyl energies | 1 | Partially Supported | Minor | Medium |
| B-05 | Orbital character of conduction bands | 1 | Partially Supported | Minor | Medium |
| C-01 | XMR magnitude | 2 | Supported |  | High |
| C-02 | XMR criterion | 1 | Supported |  | High |
| C-03 | Orbital origin of positive MR | 1 | Partially Supported | Minor | Medium |
| C-04 | Where negative MR appears | 2 | Partially Supported | Minor | High |
| C-05 | Chiral-anomaly origin | 3 | Unsupported | Critical | Medium |
| C-06 | Current jetting excluded | 2 | Cannot Evaluate | Minor | High |
| C-07 | GdB4 precedent | 1 | Supported |  | High |
| C-08 | Coexistence is intrinsic | 2 | Partially Supported | Major | Medium |
| D-01 | Electron-dominated Hall | 1 | Supported |  | High |
| D-02 | 2 K carrier parameters | 2 | Contradicted | Critical | High |
| D-03 | Lifshitz transition | 2 | Unsupported | Minor | Medium |
| D-04 | Not compensated | 3 | Unsupported | Major | High |
| D-05 | Hole-pocket mechanism of XMR | 3 | Contradicted | Critical | High |
| E-01 | Hall decomposition | 2 | Unsupported | Major | Medium |
| E-02 | Size of the AHC | 3 | Partially Supported | Major | Medium |
| E-03 | Skew-scattering scaling | 3 | Partially Supported | Major | Medium |
| E-04 | Cooperative origin of the AHC | 3 | Unsupported | Critical | Medium |
| E-05 | AHC among the largest | 3 | Partially Supported | Major | Medium |
| E-06 | Residual Hall peak of 0.3 µΩ cm | 2 | Partially Supported | Major | High |
| E-07 | Chirality-driven THE | 2 | Unsupported | Critical | Medium |
| E-08 | THE opposes AHE | 2 | Unsupported | Minor | Medium |
| E-09 | Weak coupling limits THE | 2 | Unsupported | Minor | Medium |
| F-01 | Magnetic Weyl semimetal candidate | 2 | Supported |  | Medium |
| F-02 | Weakly coupled carriers and moments | 2 | Partially Supported | Major | Medium |
| F-03 | Fourfold combination | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shon et al., Mater. Today Phys. 11, 100168 (2019), arXiv:1911.02754v1 | full_text | confirmed |
| C-002 | Kimbell et al., Commun. Mater. 3, 19 (2022) | full_text | confirmed |
| C-003 | Liang et al., Phys. Rev. X 8, 031002 (2018), arXiv:1802.01544v2 | full_text | confirmed |
| C-004 | Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010), arXiv:0904.4154v1 | full_text | confirmed |
| C-005 | Niu and Zhu, J. Phys.: Condens. Matter 34, 113001 (2022), arXiv:2110.10454v1 | full_text | confirmed |
| C-006 | Sim et al., Phys. Rev. B 94, 195128 (2016), arXiv:1610.08215v1 | full_text | confirmed |
| C-007 | Gu, Nan and Tan, Nat. Mater. (2026), 10.1038/s41563-026-02554-1 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Notes 1–7, Figures S1–S22 and Tables S1–S8 were not available (not in the arXiv listing or ancillary files). Table S7 could alter I-1 if it differs from the text.
- Verification is marked partial: reference [55] (C-007) was checked by record and title only, the Dy electron configuration (B-05) is used as established knowledge without an opened source, and the checklist items marked unverified judgement have no benchmark.
- Values read from plots carry the stated reading uncertainty. Sample shapes in the demagnetization estimates are partly assumed.
- No raw data were available. Priority of the fourfold combination was not searched exhaustively.
