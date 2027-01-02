# Review of "Tunable high-Chern-number Chern insulators in rhombohedral tetralayer graphene/hBN moiré superlattices"

| | |
|---|---|
| Paper | arXiv:2604.26643v1 |
| Notices on the paper | none found (arXiv abstract page, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports hole-side magnetotransport in five rhombohedral tetralayer graphene/hBN moiré devices (and one pentalayer control), with a C = -4 quantum anomalous Hall state at ν = -1 and further anomalous Hall states near ν = -2.5 to -2.6 with Chern numbers +3, ±2 and ±1. The C = -4 state is solid in three devices; zero-field, near-quantized C = +3 (one device) and C = ±2 (one device) loops are real results. The fractional-filling states are not shown to be what they are called. No measurement shows broken translation symmetry, and their field dispersion gives slopes three times those of the quoted Chern numbers, which the paper reports but does not resolve. No line cut or loop shows C = +1 quantized. The moiré-wavelength dependence and the layer-number comparison are weaker than stated: there is one device per wavelength, two devices were not scanned far enough in D, and the pentalayer control was measured at 1.7 K while a later preprint reports such states in a pentalayer.

**In plain language.** Stacked graphene on boron nitride shows Hall resistance locked near special values without an applied magnetic field, which signals unusual "topological" electron states. Several of these readings are convincing in individual samples. What causes the states at in-between electron densities, how they depend on the stacking pattern's size, and whether they are special to four-layer graphene are not established.

## 2. What the paper establishes

- A C = -4 quantum anomalous Hall state at ν = -1 with h/4e² loops and near-zero ρxx in three devices with two alignment labels, following the Středa line in one (C-01, C-03, C-05). It had been reported before (Choi et al.).
- At zero field: a C = +3 anomalous Hall state in Device 3, within a few percent of h/3e², with ρxx about 2 kΩ (D-07; D-03 in its narrower form), and C = ±2 states in Device 5 (D-04, D-08).
- Several |C| ≥ 2 anomalous Hall states in one material system (F-01, A-01), present for both alignment labels (B-01).
- A clear report that the fractional-filling features do not follow the Středa relation expected from their Hall values (E-01, E-02), with candidate explanations offered as possibilities (E-03). Reporting this conflict openly in the text is useful to readers.
- The single-particle and Hartree-Fock results as outputs of the stated model (B-05 to B-08), and the device parameters (A-03).
- Temperature-dependent raw hysteresis loops are shown for the main quantized states, which lets a reader judge quantization directly.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: "Symmetry-broken Chern insulators" at fractional filling are not identified (D-02)

The states are near-quantized anomalous Hall states at non-integer ν. No measurement shows an enlarged unit cell or a commensurate filling, and ν carries no uncertainty. A gapped insulator with ρxy = h/Ce² obeys n = C eB/h + const with the same C; the ρxx minima move about three times faster (C ≈ 6-9 against 2 and 3; calculation: dν/dB = 0.044 C per tesla for Device 1, observed about 0.3-0.4 per tesla). The drawn guide lines therefore do not follow the features. A commensurate charge-density wave (the paper's reading), an incommensurate electronic crystal, and a partly gapped metal with a large anomalous Hall angle are not separated. Choi et al. describe a metallic anomalous Hall state near ν ≈ -2.5 in the same material (at 200 mK), and a later preprint (arXiv:2611.14067) reports incommensurate hole-side Chern states near ν = -2.5 in a pentalayer. **Would resolve it:** compressibility or capacitance showing a gap whose density moves with B, or transport and noise tests of pinned against sliding charge order.

#### I-2: C = ±1 is not established as stated (D-05)

C = -1 reaches |ρxy| ≈ h/e² only for |B| ≳ 0.25 T; near zero field it is below about 0.3 h/e² with ρxx ≈ 0.38 h/e² (Fig. S9g,h). C = +1 peaks at about 0.72-0.8 h/e² with ρxx about 0.3-0.5 h/e² in the line cuts at 0.05 T (Fig. S9c,d). The colour maps (Fig. 4b,d,f) reach about 0.9 h/e² at 0.075-0.15 T, which suggests a state developing under field, but no line cut or loop shows it at h/e² with small ρxx. The abstract's "C = +3, ±2, ±1" should read: C = +3, ±2, a field-assisted -1, and a positive signal not yet shown to be quantized. **Would resolve it:** line cuts or loops showing C = +1 at h/e² with small ρxx.

#### I-3: C = +3 is shown in one device, with finite ρxx (D-03)

The text says both Devices 1 and 3 have quantized h/3e² with nearly vanishing ρxx. Device 3 has line cuts and loops, with ρxx ≈ 2 kΩ at zero field (ρxx/ρxy ≈ 0.23), falling with field. Device 1 is shown only as colour maps. The C = +3 claim itself stands for Device 3. **Would resolve it:** Device 1 line cuts, and zero-field ρxx against temperature to base.

#### I-4: The moiré-wavelength dependence is not isolated (C-07, C-08, F-02)

Devices 4 and 5 were scanned only to about -0.25 to -0.28 V/nm. In Device 3 the ν = -1 signal runs from about -0.22 to -0.39 V/nm, and it sits at larger |D| than in Devices 1 and 2, so "fully suppressed" is not shown. Device 4's scan does overlap the top of Device 3's window, which makes a hidden state there less likely but does not exclude it. With one device per wavelength, and fractional states absent at 13.00 nm but richest at 12.15 nm, device-to-device variation is not excluded. "Tunability via moiré wavelength" compares different devices. In favour of the paper: the near-quantized part of the ν = -1 region does shrink from 14.41 to 14.13 to 13.18 nm (section 4, C-06). **Would resolve it:** scans of Devices 4 and 5 to about -0.45 V/nm, and replicate devices near 13 nm.

![Hall maps of Devices 1, 2 and 3 side by side](figures/fig2_nu-1_extent.png)

*Compare the blue region at ν = -1, reading D on each panel's own axis: at 13.18 nm it reaches far beyond -0.28 V/nm, while its strongly coloured (near h/4e²) part is the smallest. From Fig. 2b, f, h of Zheng et al., arXiv:2604.26643v1; cropped, placed side by side and relabelled, for comment.*

#### I-5: The pentalayer comparison does not show a layer-number effect (F-03)

The one pentalayer device was measured at 1.7 K; the tetralayers at 15 mK. The tetralayer fractional states have fitted gaps of 0.7-0.9 K and their Hall signal is much weakened by 1.5 K, so the same states would be faint at best at 1.7 K. (The stronger C = -4 state would still be visible, so the null at ν = -1 says something about that one device.) A later preprint (arXiv:2611.14067, November 2026, after this paper) reports hole-doped C = ±2 and -1 states near ν = -2.5 in an aligned pentalayer at 12 mK, with quantization of a weak state lost above about 150 mK. **Would resolve it:** the pentalayer device measured at 15 mK over the same ν, D and B.

## 4. Minor and cosmetic points

- C-06: the outline of the ν = -1 signal does not narrow with decreasing λ (it is widest in D at 13.18 nm); what shrinks is the near-quantized part, on a rough reading of the colour maps. The paper should state the criterion.
- C-02: ρxx ≈ 3.9 kΩ at 1.5 K (Fig. S7a) and the loops show ρxy below h/4e² there; "quantization up to ≈1.5 K" overstates it.
- D-09: activation fits cover a factor of 2-3 in ρxx, stop near 0.3 K and state no convention.
- E-04, E-05, F-06: the sign change is a density-sweep history effect, not demonstrated switching by electric field; no Device 3 downward sweep is shown although the Fig. S8 caption concludes Devices 1-3; non-volatility is not tested here (Choi et al. show it near ν ≈ -2.5).
- E-06: the "two distinct C = ±1 phases" presumes a C = +1 state (I-2).
- D-06: C = 2 in Devices 1 and 2 rests on colour maps (peak about 11-12 kΩ in Fig. S6b against 12.9 kΩ); the stated onset above 0.2 T conflicts with C = 2 labels at 0.03 T in Fig. S8.
- D-01: Device 4's signal (ν = -2.28, -2.36) lies outside the stated -2.4 to -2.8.
- B-04: Fig. S1e,f shows an undiscussed Hall feature at ν ≈ -1, D > 0 in Device 3.
- A-02: the alignment label is assigned from transport, which the paper should say.
- F-04: "optimized" platform is not shown. F-05: the fractional states are not dissipationless as measured.
- B-09 (cosmetic): Refs. [49-51] concern other moiré systems.
- Cosmetic, outside the claim list: Fig. 1b,c colour bars read kΩ where Ω appears meant; the Fig. S2 caption says RPG/hBN for what are evidently tetralayer calculations; Refs. [3] and [27] are the same work; Table I gives Device 4 as 13.00 nm while the text calls Devices 4 and 5 "shorter than 13 nm".

## 6. References

Choi et al. [20] supports the C = -4 state and density-driven switching; it also already reports an anomalous Hall effect near ν ≈ -2.5, which the paper cites only for switching. No quantized fractional-filling Chern state in this material was found there or in the searches made here, so "newly discovered" is not disputed for the quantized states. Li et al. [22] supports the device parameters and the electron-side FCIs; its alignment labels are transport-based. Park et al. [52] supports the valley Chern number. Wang et al. [46] and Jung et al. [49] support in part (different systems or scope), as do Bocarsly et al. [50] and Koshino et al. [51] for the relaxation statement. Arxiv versions were read for [20], [46], [49]-[52].

## 7. Methods

- Chern numbers: quantized line cuts exist for C = -4, +3, ±2, -1; other assignments rest on colour maps. No resistance carries an uncertainty, and the Hall-bar W/L is not given.
- Filling: no uncertainty on ν or λ; the Středa guide lines are correct for the stated C but miss the features.
- Symmetrizing history-dependent states between ±B needs a statement of how sweep history was matched; the raw loops are unaffected.
- One device per wavelength; the pentalayer control is not temperature-matched; Devices 4 and 5 have a narrower D window.
- No data or code statement. The moiré potential for ξ = 1 and the parameter-adjustment criterion are not given.
- Sound practice: dilution-temperature base with filtered lines, up and down sweeps, temperature series of loops.

## 8. What would settle the open questions

Smallest set for the main (Major) issues: items 1-3.

1. Devices 4 and 5 scanned to about -0.45 V/nm (I-4).
2. Pentalayer at 15 mK (I-5).
3. Compressibility (or noise and depinning) measurements on a C = 3 or C = 2 state, with the gap position tracked in B (I-1).
4. Line cuts with values for C = +1, and C = 2 and 3 in Devices 1 and 2 (I-2, I-3).
5. Replicate devices near 13 nm (I-4).
6. Uncertainties on λ, ν and resistances, and data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: systematic study across twist angles and alignments | established |
| F-01: multiple high-Chern-number states | established |
| C-01: C = -4 at ν = -1 (previously reported) | established |
| D-03: C = +3 at fractional filling | established in part |
| D-04: C = ±2 | established |
| D-05: C = ±1 | established in part |
| D-02: symmetry-broken Chern insulators at fractional filling | established in part |
| C-08: sensitive moiré-wavelength dependence | established in part |
| F-02: tunability by wavelength, D and B | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | systematic study | 1 | Supported |  | High |
| A-02 | alignment labels | 1 | Partially Supported | Minor | High |
| A-03 | twist angles | 1 | Supported |  | High |
| B-01 | similar maps for both orientations | 1 | Supported |  | High |
| B-02 | ν = -4 and -2 states | 1 | Supported |  | High |
| B-03 | ν = -4 resistivity by orientation | 1 | Supported |  | Medium |
| B-04 | states only in the moiré-distant region | 2 | Partially Supported | Minor | Medium |
| B-05 | single-particle gaps | 1 | Supported |  | Medium |
| B-06 | valley Chern number 4 | 1 | Supported |  | High |
| B-07 | DOS as a trigger | 1 | Supported |  | Medium |
| B-08 | Hartree-Fock insulators | 1 | Supported |  | Medium |
| B-09 | relaxation explains the orientation effect | 1 | Partially Supported | Cosmetic | High |
| C-01 | C = -4 QAH state | 1 | Supported |  | High |
| C-02 | quantized up to about 1.5 K | 1 | Contradicted | Minor | Medium |
| C-03 | Středa slope of the ν = -1 state | 1 | Supported |  | High |
| C-04 | valley counting argument | 1 | Supported |  | Medium |
| C-05 | three devices, both labels | 1 | Supported |  | High |
| C-06 | region narrows with decreasing λ | 2 | Partially Supported | Minor | Medium |
| C-07 | absent below 13 nm | 2 | Partially Supported | Major | Medium |
| C-08 | wavelength dependence | 2 | Partially Supported | Major | Medium |
| D-01 | AH range ν ≈ -2.4 to -2.8 in all five | 1 | Partially Supported | Minor | High |
| D-02 | symmetry-broken Chern insulators | 3 | Partially Supported | Major | Medium |
| D-03 | C = +3 | 3 | Partially Supported | Major | High |
| D-04 | C = ±2 in Device 5 | 3 | Supported |  | Medium |
| D-05 | C = ±1 in Device 5 | 3 | Partially Supported | Major | Medium |
| D-06 | C = 2 in Devices 1 and 2 | 3 | Partially Supported | Minor | Medium |
| D-07 | base-temperature values | 2 | Supported |  | High |
| D-08 | zero-field C = 2 | 2 | Supported |  | High |
| D-09 | activation gaps | 2 | Partially Supported | Minor | High |
| D-10 | Device 4 | 1 | Supported |  | High |
| D-11 | FCIs in Device 4 | 1 | Supported |  | High |
| E-01 | suppression above about 0.5 T | 2 | Supported |  | Medium |
| E-02 | deviation from Středa | 3 | Supported |  | High |
| E-03 | electronic crystal as explanation | 2 | Supported |  | Medium |
| E-04 | electric-field switching | 2 | Partially Supported | Minor | High |
| E-05 | same in Devices 1-3 | 2 | Partially Supported | Minor | High |
| E-06 | time-reversal relations | 2 | Partially Supported | Minor | Medium |
| F-01 | multiple high-Chern states | 2 | Supported |  | High |
| F-02 | exceptional tunability | 2 | Partially Supported | Major | Medium |
| F-03 | absent in thicker multilayers | 2 | Contradicted | Major | Medium |
| F-04 | ideal platform | 2 | Unsupported | Minor | Medium |
| F-05 | dissipationless edge channels | 2 | Partially Supported | Minor | High |
| F-06 | memory mechanism | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Choi et al., Nature 639, 342 (2025); read as arXiv:2408.12584v2 | full_text | confirmed |
| C-002 | Li et al., arXiv:2505.01767v2 | full_text | confirmed |
| C-003 | Wang, Wang, Vafek, PRB 110, L201107; read as arXiv:2405.14811v2 | full_text | confirmed |
| C-004 | Jung et al., PRB 89, 205414; read as arXiv:1312.7723v1 | full_text | confirmed |
| C-005 | Park et al., PRB 108, 155406; read as arXiv:2304.12874v1 | full_text | confirmed |
| C-006 | Bocarsly et al., Science 383, 42; read as arXiv:2310.20338v1 | full_text | confirmed |
| C-007 | Koshino et al., PRX 8, 031087; read as arXiv:1805.06819v3 | full_text | confirmed |
| C-008 | Li et al., arXiv:2611.14067v2 | full_text | confirmed |
| C-009 | Li et al., arXiv:2512.21612 (v1 title) | abstract | removed |

The checklist cards' own benchmark sources were not opened in this run and no finding rests on them.

## Appendix C: Limits of this review

- No raw data; values read from figures carry the stated reading uncertainties. The colour-map estimates of ρxy (Figs. 2b,f,h, 4, S6b) are rough.
- Every outside source the review relies on was opened (sources above). The paper's other references were checked as bibliographic records only, and no finding rests on them; [26] and [40] did not resolve under the identifiers tried.
- The published versions of [20], [46], [49]-[52] were not opened.
- Later work was searched briefly, not systematically. arXiv:2611.14067 is a preprint.
- A web search during Phase 4 returned a search-engine summary that included one sentence from a third-party automated commentary on this paper. That page was not opened, the domain was excluded afterwards, and no finding here is taken from it; the figure-based questions had been written down before the search.
- Ref. [22] was read for device and alignment information, not checked exhaustively.
