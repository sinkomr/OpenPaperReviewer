# Review of "Nonlinear Photocurrent Spectroscopy and Polarization-Tunable Shift Current in the Layered Semiconductor CuScP2S6"

| | |
|---|---|
| Paper | arXiv:2609.16577, version v1 (15 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial: 11 of 17 outside sources confirmed; six remain unverified (C-008, C-009, C-011, C-013, C-016, C-017); none of them carries a Critical finding or a Contradicted verdict; see Appendix B |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports optical spectroscopy (PL, ΔR/R, Raman) and photocurrent spectroscopy on CuScP2S6 flakes. It claims a 2.35 eV band gap, higher interband transitions, sharp sub-gap "excitonic" two-photon (2PA) photocurrent peaks with an 85 meV phonon progression, and a zero-bias photocurrent in a graphite/CuScP2S6/graphite device whose sign depends on photon energy and on polarization, which it reads as a polarization-tunable shift current.

What holds: the ≈2.35 eV optical gap, the strong interband structure at 3.3–3.8 eV, the above-gap photoconductivity, and the existence of a light-induced zero-bias current whose sign reverses near 3.4 eV and between 0° and 90° polarization.

What does not hold: the excitonic 2PA peaks. The three strong ones sit within 0.01 eV of the three deep minima of the laser power spectrum used to normalize the data (Fig. A5). The photocurrent implied by the paper's own numbers shows no peak there and scales as P^0.6 or less across the dips. A genuine 2PA (P²) response normalized by P would dip at those energies, not peak. The 85 meV "phonon" spacing is also inconsistent with the paper's own Table II (171 meV in total energy) and Raman spectrum.

The shift-current reading is consistent with the data but not separated from the device's back-to-back Schottky junctions and from linear dichroism. The crystal's non-centrosymmetry is not shown in the paper, and one cited source reports the centrosymmetric C2/c. The single most important reason is I-1: the sub-gap spectral features follow the normalization, not the sample.

**In plain language.** The authors shone light of many colours on thin flakes of a layered crystal and measured the electric current produced. The basic optical properties they report look sound. The sharp peaks they attribute to bound electron–hole pairs appear exactly where their laser was weakest, which is the signature of a division-by-small-numbers artefact. The current that flows without any applied voltage does change direction with colour and with the light's polarization, but the experiments do not yet show whether it comes from the crystal itself or from its electrical contacts.

## 2. What the paper establishes

- **Optical gap and interband structure.** B-03, B-06, B-12. A transition at 2.33–2.38 eV appears in PL, ΔR/R and photoresponsivity, with photocurrent onset at ≈2.2 eV, in agreement with the 2.23 eV DFT gap of Ref. [1] [C-001]. Strong structure at 3.35–3.73 eV is visible directly in ΔR/R and PR.
- **Sub-gap emission.** B-07, B-09. Strong PL bands at 1.32 and 2.01 eV, read with a hedge as defect or self-trapped-exciton emission, as in Ref. [2] [C-002].
- **Above-gap photoconductivity.** B-15. A smooth 1PA photoresponsivity spectrum under 3 V bias, normalized with a carefully calibrated source (every wavelength step fitted; power measured at the sample through the same reflective objective; Fig. A4).
- **Zero-bias photocurrent and its sign reversals.** D-03, D-04, D-05, D-14. One vertical device gives a light-induced zero-bias current of ≈0.2–8 pA. Its sign reverses near 3.4 eV (Fig. 3a) and between θ = 0° and 90° at 405 nm, confirmed independently by the angle scan (Fig. 3b) and by the power series (Fig. 3d). The θ = 0° current becomes sublinear at lower power than θ = 90°.
- **Calibrations and arithmetic.** D-01 (polarization extinction 9000:1 recomputes), C-06 (slope 85.0 ± 1.5 meV recomputes from Table II).
- **Polarization-sensitive response.** F-03. A polarization-sensitive zero-bias response in the UV–visible, as a candidate for detection.

## 3. Main problems

### 3.1 Critical

#### I-1: The sharp sub-gap "excitonic" 2PA peaks track minima of the laser power used for normalization (C-04, C-05, C-07, C-08, C-09, C-10)

The 2PA PR spectrum (Fig. 2a) is the measured photocurrent divided by a separately measured Ti:sapphire power spectrum (Fig. A5). Tracing both curves gives the following.

- Peak 1 at 1.154 eV vs a power minimum at 1.156 eV (0.45 mW).
- Peak 2 at 1.224 eV vs a minimum at 1.227 eV (0.86 mW).
- Peak 3 at 1.313 eV vs a minimum at 1.322 eV (2.2 mW).
- Peaks 4 and 5 lie at smaller dips or steps at 1.405 eV and between 1.480 and 1.511 eV.
- Peak 1 lies about three 2 nm steps from the 1080 nm end of the scan, at the laser's tuning edge.
- The photocurrent implied by the paper's own numbers (PR × P) is 0.7–1.3 pA at peaks 1 and 2 and 1.4–2.4 pA at peak 3, against 1.7–2.3 pA at the neighbouring power maxima, so the current has no peak there (C-04 table).
- For any process with I ∝ Pⁿ and n ≥ 1, PR = I/P cannot rise where P falls; for 2PA it must dip.
- Across the dips the local exponent of I against P is ≈0.2–0.4 (range −0.04 to 0.56).

So the features are what a power-independent background (≈1 pA, against a dark current oscillating by ≈100 pA at the 3 V operating point, Fig. 1b) or a strongly sublinear signal produces when divided by a dipping power.

Independently, under the paper's own 2PA picture the replica spacing in total transition energy is twice the 85 meV photon-energy slope: 171 meV, i.e. 1378 cm⁻¹ (Table II's own total-energy column, 2.30–2.98 eV). The Raman spectrum (Fig. A1) shows no mode above ≈620 cm⁻¹ (C-05, C-07). The exciton binding energy (≈50 meV) rests on peak 1 being an exciton (C-08; Minor, since the paper hedges it and its conclusions do not use it).

The body says it "cannot conclusively determine the exact origins of peaks 1-5" (p. 5). The abstract ("sub-band gap multiphoton excitonic transitions") and the conclusions ("sharp excitonic 2PA PR peaks separated by 85 meV indicative of phonon-mediated transitions") state the excitonic, phonon-mediated origin without that caveat.

To resolve it: a constant-power NIR photocurrent scan, or the raw current shown beside the power, and the intensity exponent at and off the putative peaks.

### 3.2 Major

#### I-2: The order of the sub-gap photocurrent is not established (C-02, F-02)

No intensity dependence of the 680–1080 nm photocurrent is shown. That dependence is the standard test of a 2PA assignment [C-007]. The material has strong sub-gap states (PL at 1.32 and 2.01 eV; a ΔR/R edge at 1.15 eV that the paper itself suggests may be 1PA, p. 5). The 1PA spectrum used to argue a 2.2 eV cut-off is plotted in µA/W and cannot exclude sub-gap 1PA at the nA/W level of the NIR signal (C-03). The paper's own numbers scale as P^0.6 or less across the spectrum (C-02).

An order-of-magnitude estimate (≈0.6–6 pA for plausible β and spot size; assumptions in C-02) shows the size is compatible with 2PA, but the scaling is not. The ultrafast NIR detection proposed in the conclusions also has no time-resolved measurement behind it, and the NIR current is a biased photoconductive current in a device with slow trap dynamics. A 2PA correlator would be fast whatever its electrical response, but that use still needs the 2PA order (F-02) [C-014, C-015].

To resolve it: log–log photocurrent against average power at several NIR wavelengths.

#### I-3: The bulk shift-current origin is not separated from back-to-back Schottky junctions and dichroism (D-06, E-01, E-02, E-03, E-05, F-04)

The paper's schematic (Fig. 1c) and conclusions (p. 7) describe back-to-back Schottky contacts. In such a stack the zero-bias current is the difference of two opposing junction photocurrents plus any bulk term. The balance shifts with absorption depth, and the photon-energy sign change at 3.41 eV coincides with the IB1 absorption onset (3.35–3.40 eV) (D-06). The polarization dependence (Fig. 3b) and the polarization-dependent crossover in Fig. 3d (D-14, D-15) can arise from linear dichroism acting on that same balance. The 180° period is generic to any field-quadratic response (D-09).

The comparison works the paper cites used spatial photocurrent maps and opposite-symmetry structures to exclude Schottky and photothermoelectric currents [C-005, C-006]. No such control is reported here, and only one vertical device is shown. The theory framing also splits the shift vector into terms that Ref. [5] states are each gauge dependent (D-07, D-10, E-04 [C-003]; Minor). What stands is a polarization-tunable zero-bias photocurrent; its BPVE/shift-current origin is open.

To resolve it: scanning photocurrent maps at energies on both sides of 3.41 eV; an inverted-stack device, which would reverse a bulk out-of-plane current but not the junction order; polarization-resolved absorption at 405 nm.

#### I-4: Crystal symmetry is cited, not shown, and a cited source reports a centrosymmetric structure (A-04, F-01)

The Cc space group rests on a conference abstract [3] and a dissertation [4], neither reachable in this run [C-008, C-009]. No XRD or SHG data appear in the paper. Ref. [2], cited for this compound's Raman and PL, states "CVT grown CSPS crystallizes in a monoclinic C2/c structure" [C-002], which is centrosymmetric. The paper's growth method is itself stated two ways (flux in Sec. II.A, CVT in Sec. III.A; A-03). The abstract's "establishing it as an optoelectronically-active non-centrosymmetric semiconductor" cannot follow from 1PA and 2PA photocurrents, since 2PA is allowed in centrosymmetric crystals (A-05).

To resolve it: SHG polarimetry or a structure refinement on the device crystals.

#### I-5: The linear-to-square-root power law is not demonstrated as stated (D-12)

Fig. 3d is on linear axes over about one decade, and the fit function is not given. Traced local exponents fall from ≈0.8 (θ = 0°) or ≈1.1 (θ = 90°) at low power to ≈0.6 at 100–160 W/cm². That is sublinear, but neither a clean linear regime at θ = 0° nor an exponent of ½ is shown. The exponents are consistent with a crossover function that reaches ½ only asymptotically (with a crossover near 35 W/cm² at θ = 0°), but one decade on linear axes does not single that form out from other saturating laws, and the fit is not given. Ref. [5] gives the shift current itself as proportional to intensity [C-003]. The cited works call a P^1/2 regime "consistent with" shift current but use other measurements to establish the mechanism [C-005, C-006]. The closest analogue, Ref. [40], uses the power dependence together with ferroelectric switching of the current [C-010] (D-13).

To resolve it: log–log data over two or more decades with fitted exponents and crossover powers.

## 4. Minor and cosmetic points

- A-01: EDS stoichiometry asserted without values.
- A-02: phase purity claimed from Raman; XRD not shown.
- A-03: growth method stated as flux (Sec. II.A) and CVT (Sec. III.A).
- A-05: strong 2PA "explained" by broken inversion symmetry; 2PA is third order and needs no symmetry breaking (reasoning; the textbook source [C-013] was not opened).
- A-06: out-of-plane inversion breaking cited, not shown; no lateral zero-bias null (Cannot Evaluate).
- B-01, B-02: trap-charging and n-type inferences untested or not shown.
- B-04, B-10, B-11: direct/indirect assignments from presence or absence of PL do not discriminate; IB1/IB2 are the strongest ΔR/R features yet labelled indirect; the paper calls these assignments preliminary.
- B-05, B-14: DB2–DB4 rest on seeded multi-peak fits without uncertainties or ΔR/R interference modelling (fringe period ≈1.0–1.6 eV expected for 200 nm); a narrow 3.08 eV PL spike under DB4 is consistent with residual 400 nm from the harmonic unit (hypothesis).
- B-08 (Cosmetic): ΔR/R "1.03 eV and 1.3 eV" in the text vs 1.30 and 2.03 eV in Table I.
- B-13: photocurrent "out to at least 5.0 eV" is not shown; data end at 4.0 eV (biased) and ≈4.6 eV (zero bias).
- C-08: the ≈50 meV binding energy follows arithmetically only if peak 1 is an exciton; the paper hedges it and the conclusions do not use it.
- C-01, C-03, C-11: the sub-gap PR at 1.15 eV is the least secure point; the µA/W 1PA scale cannot set a cut-off at nA/W; the rise above 1.6 eV is real but its 2PA assignment is unshown.
- D-02: I–V asymmetry attributed to contact area without test; the text cites a non-existent "Figure 1d".
- D-07, D-10, E-04: shift-vector decomposition into a direction term and a magnitude term, each gauge dependent per Ref. [5].
- D-08: of the sources for wavelength-dependent sign changes, the one opened [C-004] shows sign changes against a structural parameter, not clearly photon energy.
- D-09, D-11, D-13, D-15: the 180° period, the "enhanced R", the recombination mechanism and the crossover attribution all have untested alternatives (dichroism; generic sublinearity).
- F-05: "quantum-geometric optoelectronics" framing rests on I-3.
- Fig. A4: the caption labels panels b and c the other way round from the figure.
- Table I caption: "Ref.[[1]]"; App. 2 calls the direct transitions "DE1 - DE4" while Table I uses DB1–DB4; p. 5 refers to "DB5", which does not exist.
- The PR values under the lamp (Fig. 3a), the angle scan (Fig. 3b) and the power series (Fig. 3d) cannot be reconciled without spot sizes and powers (Q-17 in the extraction).

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

- [1] Oliveira et al. (abstract only): confirms the 2.23 eV DFT bulk gap; band-structure figure and monolayer value not seen. Supports in part [C-001].
- [2] Ghosh et al. (full text): supports the ≈1.95 eV defect PL and trap picture; reports the structure as centrosymmetric C2/c, at odds with the paper's Cc. Supports in part [C-002].
- [3], [4] (CLEO abstract, dissertation): could not access; they are the paper's only support for Cc [C-008, C-009].
- [5] Tan et al. (full text): the R expression is as cited, but the source states each term is gauge dependent, against the paper's interpretation of the terms separately. Supports in part [C-003].
- [11] Sipe & Shkrebtii: record only; the quoted definition is unverified [C-011].
- [14] Frisenda et al. (full text): supports the ΔR/R set-up, demonstrated on 1–7 layer flakes. Supports in part [C-012].
- [34] Cook et al. (full text): model sign changes against a structural parameter. Supports in part [C-004].
- [38] Liang et al., [41] Zhou et al. (full text): report linear-to-square-root transitions as cited. They establish BPVE by mapping and symmetry controls that this paper lacks. Supports [C-005, C-006].
- [40] Zhang et al. (abstract): confirms the shift-current origin by power dependence, together with ferroelectric switching of the current in the same graphite-contacted out-of-plane geometry. Supports [C-010].
- [9] Sotome et al. and [10] He et al. (abstracts): subpicosecond and femtosecond shift-current dynamics in other materials, as F-02 says [C-014, C-015].
- [35], [36] (Koch et al., Young & Rappe): record only [C-016, C-017].
- Review-introduced: Wang et al., arXiv:2310.17991 (full text), the intensity-exponent test for 2PA photocurrent [C-007].
- Records of all 40 references with DOIs match; no notices found.

## 7. Methods

- Wavelength and power calibration of the lamp is careful and sound (Topic 2). The 2PA normalization is not (Topic 2, I-1).
- The order of the NIR photocurrent is untested (Topic 3).
- No control separates bulk from contact photocurrent (Topic 4).
- The polarization chain is well characterized (9000:1), but dichroism and crystal axes are not measured (Topic 5).
- Multi-peak fits carry no uncertainties, ΔR/R lacks an interference model, and PL laser leakage is not addressed (Topic 6).
- pA-level signals sit on a ≈100 pA fluctuating dark current with no stated detection scheme, and there is one device of each type (Topic 7).
- Data are available on request only (Topic 8).

## 8. What would settle the open questions

1. **(Resolves the Critical findings.)** The raw NIR photocurrent beside the laser power, or a constant-power NIR scan, with the intensity exponent measured at and between peaks 1–3 (I-1, I-2).
2. Scanning photocurrent maps of the vertical device on both sides of 3.41 eV, and an inverted-stack device (I-3).
3. SHG polarimetry or XRD refinement on the device crystals, with the in-plane axes identified (I-4).
4. Polarization-resolved absorption or reflectance at 405 nm (I-3, D-11, D-15).
5. Log–log power dependence over two or more decades with fitted exponents (I-5).
6. Fit uncertainties, a transfer-matrix ΔR/R model and a sample-off PL spectrum (B-05).
7. Raw data deposited (Topic 8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-15: 1PA-induced photocurrent | established |
| C-02: 2PA-induced photocurrent | established in part (sub-gap photocurrent; order not shown) |
| F-01: establishes an optoelectronically active non-centrosymmetric semiconductor | established in part (active semiconductor; symmetry not shown) |
| B-03: band gap of 2.35 eV | established |
| B-06: several higher-energy interband transitions | established |
| C-09: sub-band gap multiphoton excitonic transitions | not established |
| C-10: excitonic 2PA peaks separated by 85 meV, phonon-mediated | contradicted |
| D-03: zero-bias photocurrent in vertical devices | established (one device) |
| D-04: polarity controlled by photon energy | established |
| D-05: polarity controlled by in-plane polarization | established |
| D-12: linear-to-square-root power-law transition | established in part (sublinear; exponent ≈0.6 reached) |
| E-01: consistent with a shift-current BPVE | established in part (consistent, not discriminated) |
| E-03: title, polarization-tunable shift current | established in part (polarization-tunable zero-bias photocurrent) |
| E-05: sign change and polarization dependence consistent with shift-vector changes | established in part |
| F-04: multi-functional platform for polarization-sensitive nonlinear optoelectronics | established in part (polarization-sensitive) |
| B-12: wide-gap semiconductor in agreement with DFT | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | all compositions are found to be stoichiometric, within error. | 1 | Unsupported | Minor | Medium |
| A-02 | Raman and PL spectra show features that replicate previous… | 1 | Partially Supported | Minor | Medium |
| A-03 | Mechanical exfoliation is employed to prepare thin chemical vapor… | 1 | Contradicted | Minor | High |
| A-04 | a recently reported inversion symmetry breaking (space group Cc)… | 2 | Cannot Evaluate | Major | Medium |
| A-05 | Strong 2PA PR in CuScP2S6 can be explained by… | 2 | Unsupported | Minor | Medium |
| A-06 | The vertical device geometry is essential for measurement of… | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | This non-instantaneous rise to full injection current levels and… | 1 | Partially Supported | Minor | Medium |
| B-02 | An increased photocurrent is obtained for this configuration compared… | 1 | Unsupported | Minor | Medium |
| B-03 | Spectrally-resolved 1PA and 2PA photoresponsivity paired with photoluminescence and… | 2 | Supported | none | Medium |
| B-04 | reveal CuScP2S6 to possess a direct band gap (Eg… | 2 | Unsupported | Minor | Medium |
| B-05 | Four optical transitions are identified as occurring at comparable… | 2 | Partially Supported | Minor | Medium |
| B-06 | several higher energy interband transitions | 1 | Supported | none | High |
| B-07 | Two strong broad sub-Eg PL emission peaks are observed… | 1 | Supported | none | High |
| B-08 | energies that correspond closely with weak ∆R/R peaks at… | 1 | Contradicted | Cosmetic | High |
| B-09 | indicates that they likely arise from trap state mediated… | 2 | Supported | none | Medium |
| B-10 | The fact that these transitions show optical recombination as… | 2 | Unsupported | Minor | Medium |
| B-11 | The absence of PL from these transitions suggests that… | 2 | Unsupported | Minor | Medium |
| B-12 | The linear optical and optoelectronic properties of CuScP2S6 show… | 1 | Supported | none | Medium |
| B-13 | higher energy optically active electronic transitions that allow for… | 1 | Unsupported | Minor | High |
| B-14 | A Gaussian fit routine, parametrized based on the electronic… | 1 | Partially Supported | Minor | High |
| B-15 | Here we report one-photon absorption (1PA)… induced photocurrents in… | 1 | Supported | none | High |
| C-01 | The 2PA PR spectrum shows measurable PR all the… | 1 | Partially Supported | Minor | Medium |
| C-02 | two-photon absorption (2PA) induced photocurrents in CuScP2S6 | 2 | Partially Supported | Major | Medium |
| C-03 | the collected spectrum is consistent with the observed total… | 1 | Partially Supported | Minor | High |
| C-04 | The narrow linewidth and proximity of these peaks to… | 3 | Contradicted | Critical | High |
| C-05 | the center E ph ’s associated with these peaks… | 3 | Contradicted | Critical | High |
| C-06 | The slope of the fitted linear relationship is 85.4… | 1 | Supported | none | High |
| C-07 | which corresponds to the energy of the involved phonon… | 3 | Contradicted | Major | High |
| C-08 | an exciton with moderate binding energy (Eb ) of… | 2 | Unsupported | Minor | High |
| C-09 | sub-band gap multiphoton excitonic transitions | 3 | Unsupported | Critical | High |
| C-10 | a series of sharp excitonic 2PA PR peaks separated… | 3 | Contradicted | Critical | High |
| C-11 | the 2PA PR spectrum shows a secondary transition edge… | 2 | Unsupported | Minor | Medium |
| D-01 | The polarization extinction ratio (PER) is measured to be… | 1 | Supported | none | High |
| D-02 | IV measurements show the formation of asymmetric Schottky junctions… | 1 | Partially Supported | Minor | Medium |
| D-03 | Vertical graphite/CuScP2S6/graphite devices exhibit zero-bias photocurrent | 2 | Supported | none | Medium |
| D-04 | zero-bias photocurrent with a polarity controlled by both photon… | 2 | Supported | none | Medium |
| D-05 | zero-bias photocurrent with a polarity controlled by… optical polarization… | 2 | Supported | none | High |
| D-06 | The magnitude of the positive PR peak centered at… | 2 | Unsupported | Major | Medium |
| D-07 | The sign change in PR is consistent with a… | 2 | Contradicted | Minor | High |
| D-08 | Such wavelength dependent photocurrent sign changes are reported in… | 1 | Partially Supported | Minor | Low |
| D-09 | The data is tightly fit by a sinusoidal function… | 1 | Partially Supported | Minor | High |
| D-10 | A sign change is observed, consistent with the polarization… | 2 | Contradicted | Minor | High |
| D-11 | increased PR at intervals of 180◦ (2.5 nA/W) as… | 2 | Unsupported | Minor | Medium |
| D-12 | A transition from linear power dependence (I ∝ P)… | 2 | Partially Supported | Major | Medium |
| D-13 | In these cases the shift to I ∝ P1/2… | 2 | Partially Supported | Minor | Medium |
| D-14 | the photocurrent generated under the θ = 0◦ polarization… | 2 | Supported | none | Medium |
| D-15 | This fact can be attributed to the enhanced BPVE… | 2 | Unsupported | Minor | Medium |
| E-01 | This sign-dependence combined with a characteristic power-law transition from… | 3 | Partially Supported | Major | Medium |
| E-02 | Together, the spectral, polarization, and power dependence measurements of… | 3 | Unsupported | Major | Medium |
| E-03 | Polarization-Tunable Shift Current in the Layered Semiconductor CuScP2S6 | 3 | Partially Supported | Major | Medium |
| E-04 | A second term controls the magnitude of the electron… | 2 | Contradicted | Minor | High |
| E-05 | BPVE driven photocurrent measurements show a wavelength dependent sign… | 3 | Partially Supported | Major | Medium |
| F-01 | establishing it as an optoelectronically-active non-centrosymmetric semiconductor | 2 | Partially Supported | Major | Medium |
| F-02 | Taken together, this demonstrates CuScP2S6 to be a candidate… | 2 | Unsupported | Major | Medium |
| F-03 | polarization-sensitive photodetection in the UV-VIS. | 1 | Supported | none | Medium |
| F-04 | These findings establish CuScP2S6 as a multi-functional platform for… | 2 | Partially Supported | Major | Medium |
| F-05 | This work transitions CuScP2S6 from a passive dielectric or… | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [1] Oliveira et al., Small Methods 7, 2201358 (2023) | abstract | confirmed |
| C-002 | [2] Ghosh et al., Nat. Commun. 17, 5297 (2026) | full_text | confirmed |
| C-003 | [5] Tan et al., npj Comput. Mater. 2, 16026 (2016) | full_text | confirmed |
| C-004 | [34] Cook et al., Nat. Commun. 8, 14176 (2017) | full_text | confirmed |
| C-005 | [38] Liang et al., Nat. Commun. 14, 4230 (2023) | full_text | confirmed |
| C-006 | [41] Zhou et al., Nat. Commun. 15, 501 (2024) | full_text | confirmed |
| C-007 | Wang et al., arXiv:2310.17991 (2023) | full_text | confirmed |
| C-008 | [3] Siebenaller et al., CLEO 2024 JTh2A.1 | none | unverified |
| C-009 | [4] Siebenaller, PhD dissertation, OSU (2025) | none | unverified |
| C-010 | [40] Zhang et al., Appl. Phys. Lett. 120, 013103 (2022) | abstract | confirmed |
| C-011 | [11] Sipe & Shkrebtii, Phys. Rev. B 61, 5337 (2000) | metadata | unverified |
| C-012 | [14] Frisenda et al., J. Phys. D 50, 074002 (2017) | full_text | confirmed |
| C-013 | [30] Rumi & Perry, Adv. Opt. Photon. 2, 451 (2010) | metadata | unverified |
| C-014 | [9] Sotome et al., PNAS 116, 1929 (2019) | abstract | confirmed |
| C-015 | [10] He et al., Phys. Rev. Research 6, 013123 (2024) | abstract | confirmed |
| C-016 | [35] Koch et al., Solid State Commun. 17, 847 (1975) | metadata | unverified |
| C-017 | [36] Young & Rappe, Phys. Rev. Lett. 109, 116601 (2012) | metadata | unverified |

## Appendix C: Limits of this review

- Not reachable from this session: Optica (Ref. [3] and Ref. [30] full text), OhioLINK (Ref. [4]), AIP (Ref. [40]; its abstract was read through Crossref), APS (Refs. [10], [11]; the abstract of [10] was read on arXiv), and for Ref. [9] (PNAS) only the abstract was read, through Crossref. Wiley returned a browser challenge for Ref. [1], so only its abstract was read. Refs. [35] and [36] were not opened.
- No raw data: the paper's data are available only on request. All values read off figures come from traced 300–600 dpi renders, with the uncertainties stated in the blocks. The normalization finding (I-1) relies on Fig. A5 being the power spectrum actually used, as the paper states.
- No supplementary files beyond the appendix exist; XRD and SHG data are not in the paper.
- Statements resting on textbook physics without an opened source (2PA as a third-order process; weak hot-carrier PL; weak indirect reflectance structure) are marked as the reviewer's reasoning in their blocks and carry Minor severities only.
- Order-of-magnitude estimates in C-02 and D-06 rest on stated assumptions (spot size, β, refractive index), which the paper does not give.
