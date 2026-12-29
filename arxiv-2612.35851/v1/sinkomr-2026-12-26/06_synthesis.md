# Review of "Electrically Tunable Correlated Spin Gaps in Rhombohedral Graphene"

| | |
|---|---|
| Paper | arXiv:2612.35851v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses synchrotron FTIR photocurrent spectroscopy on two dual-gated rhombohedral pentalayer graphene devices. It reports a 21 meV optical gap at charge neutrality and zero displacement field D, its suppression on warming, and its splitting under D, and from these assigns a layer-antiferromagnetic (LAF) insulator. The instrument gain, the 21 meV resonance, the contrast in temperature dependence with the large-D band insulator, and the two oppositely moving absorption edges under D are well supported, and the splitting with the insulating transport is the signature LAF predicts. Three points are narrower than written: the identification is by elimination and calculation in pentalayer devices only, with spin order not measured; the temperature data show a feature broadening and filling in more than a gap energy shrinking; and a weaker feature near 16 meV at D = 0 is left out. No finding is Critical.

**In plain language.** The authors shine very bright infrared light on an atom-thin stack of graphene and see which colours produce a current. They find that the material has a small energy gap caused by electrons acting together, and that an electric field splits it in two. That fits one particular magnetic arrangement of the electrons, but the experiment does not measure magnetism directly.

## 2. What the paper establishes

- **The measurement gain** (A-01, A-02): 35–40× lower noise than the Globar configuration on the same setup, in two tests, which implies about 10³ less averaging time.
- **The processing is largely robust** (A-04): the features survive three different reference spectra and are visible in raw data.
- **Two insulating regimes** (B-01) and a **21 meV resonance** at D ≈ 0 in both devices (B-03), with a broader edge than in the band insulator at the same energy (B-04).
- **An interaction-driven gap** (C-04): at matched peak energy the D = 0 spectrum loses its peak by 15 K while the large-D one is unchanged at 20 K (C-01).
- **Splitting under D** (D-02): two edges move in opposite directions, for both field signs and in both devices (D-05); the upper one reaches energies above the low-field band-insulator peak (D-04). This departs from the single-particle picture (D-07), and the large-D behaviour matches a band insulator (D-01, D-06). No earlier optical report was found (D-08).
- **The LAF signature** (E-02, E-03): a uniformly layer-polarized state would give one gap, and topological candidates are disfavoured by the high resistance (E-01), in line with earlier transport work [C-001] [C-002].
- The calculations give a LAF ground state with a first-order transition (F-01, F-02), and the two-band model matches the ten-band bands (F-04). G-01, G-03, G-05, H-01 and H-02 stand.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The LAF identification is favoured for pentalayer, not shown for RMG (E-04)

Absorption detected as photocurrent does not resolve spin or valley. The splitting requires flavours with opposite layer masses, which the LAF shares with the quantum spin Hall and anomalous Hall states [C-003]; transport separates these. A uniform layer-polarized insulator is excluded by its single gap and by the resistance falling on both sides of D = 0. Domains of both layer polarities would also give one rising and one falling branch; their survival under D is not likely but was not tested. The calculated energy ordering is a calculation, not a test of it. With earlier work, LAF is the most economical assignment for these pentalayer devices. The conclusion's wording "in RMG" goes beyond them. Field dependence of the branches, or D-sweep hysteresis and position dependence, would decide.

#### I-2: The temperature data show a feature filling in, not a measured gap shrinking (C-02, C-03)

In Device 1 (Fig. 2g) the maximum does not move between 5 and 10 K and is gone at 15 K. The foot of the edge moves down step by step from 5 to 21 K, but the upper part near 19–20 meV hardly moves, which broadening or filling-in gives as well as a shrinking gap. In Device 2 (ED Fig. 3b) one spectrum, at 15 K, is shifted by about 1 meV. No gap energy is extracted. A related point (C-05, Minor): the edge washes out by about 20 K, well below the roughly 30–40 K to which transport on a pentalayer device stayed insulating [C-001] and below a calculated Tc of about 50 K [C-010]. Beam heating is one possible reason and is not addressed.

#### I-3: A second feature at D = 0 is left out (D-03)

The D = 0 spectra have a shoulder near 15–16 meV, about a third of the maximum in Device 1 (Fig. 2e, 2g) and about a fifth in Device 2 (Fig. 3b; a second-derivative minimum in ED Fig. 7). The extraction discards minima below 50% of the maximum, and the text describes a single absorption peak. The shoulder could be a second transition, an already split lower branch from a built-in field or domain, or something local. Tracking it against D and temperature would tell which; this bears directly on the picture of one degenerate gap that splits.

## 4. Minor and cosmetic points

- A-03: the diffraction-limited spot is calculated, not measured.
- A-05: Supplementary Table 1 was not supplied.
- B-02: no four-terminal data for Device 2 are shown.
- B-05: the broader edge is not shown to come from interaction-broadened bands. One pair of spectra is compared, part of the extra width is the shoulder of I-3, and disorder and band-structure lineshape are not excluded; D inhomogeneity alone is not enough (estimate in the B-05 block). Interaction broadening reported in another graphene system [C-011] does not establish it here.
- C-05: agreement with the cited temperature dependence is qualitative only.
- F-03: the Hartree–Fock map reproduces the split-then-single pattern, but uses an effective dielectric constant of 27 that is neither justified nor varied, does not convert D to Δ (as the paper states), and has no counterpart of the 16 meV shoulder. The 19 meV against 21 meV agreement is therefore not a test.
- F-05: the printed Kubo formula has an extra ħ⁻² given v = ħ⁻¹∂H.
- G-02: no thermal activation gap for a pentalayer D = 0 state was found in the cited sources as read; ref. 53's 2–3 meV is for a film of about nine to ten layers [C-004].
- G-04: the STM device in ref. 55 is on hBN, not encapsulated [C-008]; the 19 meV is in the published abstract (the preprint v1 gives 17 meV).
- H-03: the outlook on LAF–MF and LAF–QAH transitions was not evaluated.
- Fig. 3d omits the 0.402 V/nm point shown in Fig. 3a. Ref. 24 (trilayer) is cited for a statement about N > 3 hBN-encapsulated devices [C-007]. ED Fig. 8 panel letters do not match the caption. Ref. 56 appears uncited. No data or code availability statement. No energy carries an uncertainty.

## 6. References

Eleven references were read in full as arXiv preprints, and the published abstract of ref. 55 was also read. Refs. 12, 25, 30, 46, 51, 52 and 54 support their use. Ref. 26 supports the insulator and the exclusion argument, but no D = 0 activation gap was found in it. Refs. 24, 53 and 55 support their use only in part. The publisher page of ref. 55 refused access. Other references were checked at most for their bibliographic record; one (ref. 32) is dated 2026 in the list and 2025 on arXiv, where it was first posted [C-012].

## 7. Methods

Sound: the noise comparison, the normalization with its reference test and raw spectra, the transport evidence for insulation, and agreement between two devices. Gaps: photocurrent conditions (bias, power, resolution, averaging) are not stated; sample heating under the beam is not addressed; the 50% threshold is not tested and energies have no uncertainties; the Hartree–Fock parameters are not justified or varied; data and code availability are not stated.

## 8. What would settle the open questions

1. Dependence of both branches on magnetic field, compared with LAF, QSH and LPI-domain expectations (I-1).
2. D-sweep hysteresis and position or contact-pair dependence (I-1).
3. Re-extraction without the 50% threshold, following the 16 meV shoulder against D and T, with uncertainties (I-3).
4. In-situ thermometry with the beam on, finer temperature steps and a fitted gap and linewidth (I-2).
5. Gap and absorbance map against ε, with a D-to-Δ conversion (F-03).

There are no Critical findings; items 1 and 3 would resolve the Major findings that matter most.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: measurement time down by three orders | established |
| B-03: correlated insulator with 21 meV optical gap | established |
| C-03: gap shrinks with temperature | established in part |
| C-04: many-body nature suggested | established |
| D-02: splitting under D | established |
| E-03: splitting as hallmark of LAF | established |
| E-04: zero-D state in RMG is LAF | established in part |
| H-02: powerful tool for dual-gated devices | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | three orders of magnitude faster | 2 | Supported | none | Medium |
| A-02 | 35-fold SNR and 8 meV range | 2 | Supported | none | High |
| A-03 | diffraction-limited spot | 1 | Unsupported | Minor | High |
| A-04 | splitting survives the choice of reference | 2 | Supported | none | High |
| A-05 | second derivative agrees with peak maxima within 1 meV | 1 | Cannot Evaluate | Minor | High |
| B-01 | two insulating regimes | 1 | Supported | none | High |
| B-02 | Rxx and R2t above 100 kΩ in both devices | 1 | Partially Supported | Minor | High |
| B-03 | correlated insulator with a 21 meV optical gap | 2 | Supported | none | Medium |
| B-04 | CI edge broader than BI edge | 1 | Supported | none | High |
| B-05 | broadening attributed to electron–electron interactions | 2 | Unsupported | Minor | Medium |
| C-01 | BI peak fixed in temperature | 1 | Supported | none | High |
| C-02 | CI peak red-shifts and broadens gradually | 2 | Partially Supported | Major | Medium |
| C-03 | 21 meV gap shrinks with temperature | 2 | Partially Supported | Major | Medium |
| C-04 | temperature dependence indicates many-body origin | 2 | Supported | none | Medium |
| C-05 | consistent with expectation for an interaction-induced gap | 2 | Partially Supported | Minor | Medium |
| D-01 | BI peak keeps its shape and blue-shifts | 1 | Supported | none | High |
| D-02 | splitting of the optical gap under D | 3 | Supported | none | High |
| D-03 | a single peak at zero D | 2 | Partially Supported | Major | Medium |
| D-04 | upper feature exceeds the low-field BI peak | 1 | Supported | none | High |
| D-05 | similar trends for both signs of D in both devices | 2 | Supported | none | High |
| D-06 | single peak consistent with a band insulator above 0.2 V/nm | 1 | Supported | none | High |
| D-07 | red shift departs from the single-particle picture | 2 | Supported | none | High |
| D-08 | not reported before | 2 | Supported | none | Low |
| E-01 | topological candidates excluded | 2 | Supported | none | Medium |
| E-02 | LPI gives a single gap under D | 2 | Supported | none | High |
| E-03 | splitting as a hallmark of the layer antiferromagnet | 3 | Supported | none | Medium |
| E-04 | the zero-D state in RMG is a LAF insulator | 3 | Partially Supported | Major | Medium |
| F-01 | LAF ground state with 19.0 meV gap | 2 | Supported | none | Medium |
| F-02 | first-order LAF–LPI transition | 2 | Supported | none | Medium |
| F-03 | calculation reproduces the key experimental findings | 2 | Partially Supported | Minor | Medium |
| F-04 | two-band model matches ten-band | 1 | Supported | none | High |
| F-05 | Kubo–Greenwood expression as printed | 1 | Partially Supported | Minor | High |
| G-01 | CI established for N > 3 in hBN-encapsulated devices | 1 | Supported | none | High |
| G-02 | larger than thermal activation gaps | 2 | Partially Supported | Minor | Medium |
| G-03 | gap increases with layer number in suspended samples | 1 | Supported | none | High |
| G-04 | 19 meV tunnelling gap in hBN-encapsulated tetralayer | 1 | Partially Supported | Minor | Medium |
| G-05 | STM tip-induced field can change the gap | 1 | Supported | none | Medium |
| H-01 | energy scales hard to access | 1 | Supported | none | Medium |
| H-02 | a powerful tool for dual-gated devices | 1 | Supported | none | High |
| H-03 | LAF–MF and LAF–QAH transitions distinctive of RMG | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Han et al. (2024) | full_text | confirmed |
| C-002 | Liu et al. (2024) | full_text | confirmed |
| C-003 | Zhang et al. (2011) | full_text | confirmed |
| C-004 | Shi et al. (2020) | full_text | confirmed |
| C-005 | Myhro et al. (2018) | full_text | confirmed |
| C-006 | Velasco et al. (2012) | full_text | confirmed |
| C-007 | Bao et al. (2011) | full_text | confirmed |
| C-008 | Liu et al. (2025) | full_text | confirmed |
| C-009 | Pamuk et al. (2017) | full_text | confirmed |
| C-010 | Lee et al. (2025) | full_text | confirmed |
| C-011 | Yang et al. (2022) | full_text | confirmed |
| C-012 | Deng et al. (2025), ref. 32 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Table 1 was not available.
- Outside sources were read as arXiv preprints; published full texts were not opened. The APS page for ref. 55 refused access; its published abstract was read from the OpenAlex record. The correction to ref. 25 was not read.
- References not on the reading list were checked for their record at most, and some not at all.
- Device data and code are not available; spectra were judged from the figures, with reading uncertainties of about ±0.5 meV.
- The novelty search (D-08) was two web searches.
- No person has checked this review.
