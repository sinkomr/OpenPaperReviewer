# Review of "Observation of a Mott quantum spin Hall insulator in twisted WSe2"

| | |
|---|---|
| Paper | arXiv:2605.17335v4 |
| Notices on the paper | none found on the arXiv abstract page (2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

Citation verification: all

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a perpendicular field turns the half-filled second moiré band (ν = −3) of a 2.29° twisted WSe2 device into a Mott insulator carrying one pair of helical edge states. The data show a clear field-induced resistance maximum at ν = −3 with a Hall sign change and some nonlocal signal. They do not show that it is a quantum spin Hall state with one helical pair. The main reason: the argument rests on Rxx at ν = −3 matching the ν = −2 value, but that value moves with electric field, magnetic field and temperature, and the nonlocal resistance at ν = −3, which one helical pair should make equal to that at ν = −2, is only about 15–20 % of it at 3 T (digitised from colour maps). The in-plane-field test, at 9 T with the one 9 T magnet described, must have been at essentially zero perpendicular field, where the paper says ν = −3 is metallic. Several statements in the text disagree with the paper's own figures.

**In plain language.** The authors see a new resistive state appear in a twisted two-layer semiconductor when a magnet is switched on. They say it conducts only along its edges in a special spin-protected way. Their own measurements hint at some edge conduction but do not show that special kind. Some numbers written in the text do not match the plots.

## 2. What the paper establishes

- A resistance maximum at ν = −3, absent at zero field, that grows above about 2 T, with a zero crossing of the Hall resistance (B-01, D-02), and a nonlocal signal that sets in at about 2.5 T (C-07). It falls on heating, and the peak is gone near 10–13 K (E-01, E-03); the Hall response at ν = −2.89 changes sign near 10.5 K (E-05).
- At zero field: a trivial insulator at ν = −1 (A-04) and an edge-dominated state at ν = −2 consistent with the published QSH state (A-05, F-05, F-06), with the expected spin Chern numbers in the band model (A-02).
- An in-plane-field suppression of conductance near ν ≈ −2.9 under unstated conditions (C-04).

Done well: gate-resolved maps in ν and E, two nonlocal geometries, field sweeps to 9 T, and a second device; the local resistances in Figs. 2c, 2d, 3b and 4b agree with each other.

## 3. Main problems

### 3.1 Critical

#### I-1: The quantum spin Hall identification at ν = −3 is not established (B-07)

The case is: equal Rxx to ν = −2, small Rxy, nonlocal signal, in-plane magnetoconductance. Each is weak here (issues I-2 to I-4). The authors' best reply is that a smaller gap lets the bulk reduce the nonlocal signal, as ref. 22 reports for its own states [C-001]; but then equal local resistance no longer identifies the number of edge channels. Alternatives, chiefly a partly gapped or inhomogeneous bulk alongside some edge conduction, are not excluded. Resolution: configuration-dependent local and nonlocal resistances that match Landauer–Büttiker values, in-plane-field suppression at fixed B⊥ inside the state, and an independent bulk gap.

### 3.2 Major

#### I-2: The plateau described as identical, quantised and insensitive is a value at a point (B-03, B-04, B-05, B-06, D-04)

Fig. 2d: Rxx/R0 at ν = −3 runs from 0.36 at −0.2 V/nm through 0.92 at 0 and 1.06 at +0.09 to 0.40 at +0.18, while the text says it plateaus near 1.0 over −0.2 to 0.2 V/nm. Fig. 3c: the ratio to ν = −2 goes 0.93, 1.17, 1.02 between 3 and 7.5 T. Fig. 4b: 0.93 below 3 K, 0.44 at 15 K. No quantised value is computed. For the contacts as drawn, one helical pair gives h/2e² = 12.9 kΩ (calculation, Methods Topic 1), against 8.9–9.7 kΩ measured. The narrower statement that holds: near E = 0, 3–7.5 T and below about 4 K, Rxx at ν = −3 is within about 20 % of that at ν = −2. The device's actual contact layout is not shown, which affects the 12.9 kΩ but not the E, B and T dependence.

![Fig. 2d: normalised resistance against electric field](figures/fig2d.png)

*The red curve (ν = −3) is a peak, not a plateau, across −0.2 to 0.2 V/nm. From Fig. 2d of Jin et al., arXiv:2605.17335v4; cropped.*

#### I-3: The nonlocal data show much weaker edge-like transport at ν = −3 than at ν = −2 (C-02, C-06)

Digitised from ED Fig. 6 at 3 T: Rnl at ν = −3 is about 1.35 and 0.95 kΩ against 9.0 and 4.7 kΩ at ν = −2. ED Fig. 9 gives ratios of about 0.1–0.4 between 2.5 and 8.7 T. The drawn geometry would give 17.2 and 8.6 kΩ for one ideal pair at either filling. Nonlocal values below ideal also occur in ref. 22 [C-001], so the shortfall alone does not exclude edges; the difference from ν = −2 in the same contacts is what is unexplained, and the caption attributes it to a smaller gap without a test (C-03). "Robust" or "dominant" helical edge transport is not shown; some nonlocal conduction is. Colour-map readings carry roughly ±15 %, far less than the difference. Line cuts and dimensions would settle it.

#### I-4: The in-plane magnetoconductance does not test the field-stabilised state (C-05)

ED Fig. 7 plots (G9T − G0T)/G0T with no perpendicular field mentioned, and the Methods list a single 9 T magnet, which cannot supply 9 T in plane and also hold a perpendicular field. At B⊥ ≈ 0 the paper says ν = −3 is metallic. A measurement at fixed B⊥ inside the state (for example tilted, B∥ up to about 8.5 T) is needed.

#### I-5: Zero-field double QSH state at ν = −4 is not shown (A-06, A-07)

At B = 0, Rxx at ν = −4 is about 1.5 kΩ (Fig. 3b), against 6.45 kΩ for two pairs in the drawn geometry, and Rnl/Rxx is about 0.1–0.17 (Fig. 1f, digitised), not "on the order of unity". The paper itself says the phases at −3 and −4 emerge above 2 T.

#### I-6: The twist-angle range and the second device (B-08, B-09)

Only 2.29° and 2.89° are shown. At 2.89°, the ED Fig. 5 colour map gives Rxx(−3)/Rxx(−2) of about 0.7–0.8 from 4 to 8 T with both still rising, and about 4.5 against 6.4 kΩ at 5 T, not "nearly identical" at about 6 kΩ.

#### I-7: Gap, Mott character and mechanism are not demonstrated (E-06, E-08, F-01, F-03)

T* is a Hall sign-change temperature at one filling, not a measured gap; its field independence does not show an interaction origin. A half-filled band with spin Chern number 1 that polarises in spin/valley would be a Chern insulator, as reported at ν = −3 in tWSe2 near 1.23° [C-005] and, in field, in tMoTe2 [C-004]; the small Hall response therefore requires a specific order, which is not identified and may not keep spin conservation. Resolution: compressibility or activation gap against B, E and T, and an interacting calculation.

## 4. Minor and cosmetic points

- A-01: twist-angle determination not shown. A-03: Hamiltonian printed with the wrong kinetic sign (cosmetic; also the sign of V differs from its source).
- A-08: a ratio "below 1 %" cannot be read from a scale that stops at 3 %. A-09: ED Fig. 3 scale labelled % ending at 1.
- B-02: ν = −4 peak is about 4.1 kΩ, not 4.5. C-01, C-03: nonlocal signal size and the untested explanation.
- F-02: no calculation supports the cyclotron mechanism, which the paper offers as a qualitative picture.
- D-07: the Hall density itself diverges and changes sign at ν ≈ −3.03 rather than sweeping linearly; its asymptote and the sense of the sign change do support the contrast with −3.5.
- D-01: ν = −2 rises about 20 % by 7.5 T. D-03: "below 10 %", "95 % and 50 %" do not match Fig. 3c. D-05: sign reversal alone does not show a gap. D-06: "clear dips" for five Landau levels are not visible.
- E-02: Rxx at 15 K is 44 % of R0, not about 10 %. E-04: Fig. 5a and Fig. 2c have opposite Hall signs. E-07: T* points without curves or uncertainties.
- F-04: ref. 21 already reports an interaction-driven helical state at half filling of a second moiré band [C-002].
- Fig. 4 caption: symmetrised Rxx written with a minus sign. The PDF title says "phase", the listing "insulator".

## 5. Concerns raised at intake

None (standard review).

## 6. References

Refs 22, 21 and 17 support their use [C-001, C-002, C-006]; ref. 22's preprint gives about 4 meV, not 6 meV, for the ν = 2 gap (the published version was not opened, so this is not counted as an error). Ref. 24, cited for the correlated-Mott reading, reports a Chern state at ν = −3 and does not support it [C-004]. Refs 20 and 16 support their use in part [C-005, C-007]. A benchmark not cited: Büttiker analysis of helical-edge transport [C-003]. Other references were checked for their records only.

## 7. Methods

Contact geometry and expected quantisation are not analysed; the nonlocal ratio is shown at zero field but not at 3 T; the in-plane test lacks its B⊥; symmetrisation is standard but sign conventions conflict; no bulk gap probe; one main device, no uncertainties, no data statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) local and nonlocal resistances at ν = −3 in several contact configurations against Büttiker values, with a device image; (2) conductance against in-plane field at fixed B⊥ ≥ 3 T; (3) a bulk gap at ν = −3 from compressibility or activation. Then: line cuts of ED Figs. 5, 6, 8; Rxy(T) at several fields; a second 2.29° device; an interacting calculation identifying the order.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: ν = −3 is a QSH state with one helical pair in a Mott gap | not established |
| F-01: field-stabilised Mott insulating state at half filling | established in part |
| B-05: plateau identical to ν = −2 | established in part |
| B-06: nearly quantised resistance | established in part |
| B-04: insensitive to electric field | established in part |
| D-04: insensitive to out-of-plane field | established in part |
| E-03: insensitive to temperature below 5 K | established |
| C-02: robust helical edge transport from nonlocal and in-plane data | established in part |
| E-05: characteristic temperature about 10 K | established |
| E-06: Mott-gap collapse at about 10 K, about 1 meV | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | twist angle | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | spin Chern numbers | 1 | Supported |  | High |
| A-03 | continuum Hamiltonian | 1 | Partially Supported | Cosmetic | High |
| A-04 | ν = −1 insulator | 1 | Supported |  | High |
| A-05 | QSH at ν = −2 | 2 | Supported |  | Medium |
| A-06 | nonlocal ratio at −2 and −4 | 1 | Contradicted | Major | Medium |
| A-07 | double QSH at B = 0 | 2 | Unsupported | Major | Medium |
| A-08 | trivial insulator ratio | 1 | Cannot Evaluate | Minor | Medium |
| A-09 | second nonlocal geometry | 1 | Partially Supported | Minor | Medium |
| B-01 | feature at ν = −3 | 2 | Supported |  | High |
| B-02 | quoted resistances | 1 | Partially Supported | Minor | High |
| B-03 | flat in E at ν = −3 | 2 | Contradicted | Major | High |
| B-04 | insensitive to E | 2 | Partially Supported | Major | High |
| B-05 | identical plateau | 2 | Partially Supported | Major | High |
| B-06 | nearly quantised | 2 | Partially Supported | Major | Medium |
| B-07 | QSH identification at ν = −3 | 3 | Unsupported | Critical | Medium |
| B-08 | twist-angle range | 2 | Partially Supported | Major | Medium |
| B-09 | 2.89° equality | 2 | Contradicted | Major | Medium |
| C-01 | nonlocal signal at ν = −3 | 2 | Partially Supported | Minor | Medium |
| C-02 | robust edge transport | 2 | Partially Supported | Major | Medium |
| C-03 | reduced Rnl explanation | 2 | Unsupported | Minor | Medium |
| C-04 | in-plane magnetoconductance | 2 | Supported |  | Medium |
| C-05 | protection by spin conservation | 3 | Unsupported | Major | Medium |
| C-06 | dominant edge conduction, bulk gap | 3 | Unsupported | Major | Medium |
| C-07 | onset of Rnl | 2 | Supported |  | Medium |
| D-01 | ν = −2 field independence | 1 | Partially Supported | Minor | High |
| D-02 | field onset | 2 | Supported |  | High |
| D-03 | normalised values | 1 | Contradicted | Minor | High |
| D-04 | insensitive to B | 2 | Partially Supported | Major | High |
| D-05 | Hall sign reversal and gap | 2 | Partially Supported | Minor | Medium |
| D-06 | Landau levels | 1 | Unsupported | Minor | Medium |
| D-07 | Hall density through −3 | 2 | Partially Supported | Minor | Medium |
| E-01 | survival to 10 K | 1 | Supported |  | Medium |
| E-02 | value at 15 K | 1 | Contradicted | Minor | High |
| E-03 | temperature below 5 K | 2 | Supported |  | Medium |
| E-04 | Hall signs at 3 T | 1 | Contradicted | Minor | High |
| E-05 | characteristic temperature | 1 | Supported |  | High |
| E-06 | gap collapse, 1 meV | 2 | Partially Supported | Major | Medium |
| E-07 | T* independent of B | 2 | Partially Supported | Minor | Medium |
| E-08 | interaction-driven gap | 2 | Unsupported | Major | Medium |
| F-01 | Mott insulating state | 3 | Partially Supported | Major | Medium |
| F-02 | cyclotron mechanism | 3 | Unsupported | Minor | Medium |
| F-03 | same edges survive | 3 | Unsupported | Major | Medium |
| F-04 | open question and novelty | 2 | Partially Supported | Minor | Medium |
| F-05 | prior QSH observations | 1 | Supported |  | High |
| F-06 | spin-conservation protection | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kang et al., Double quantum spin Hall phase in moiré WSe2, Nano Lett. 24, 14901 (2024) | full_text | confirmed |
| C-002 | Kang et al., Evidence of the fractional quantum spin Hall effect in moiré MoTe2, Nature 628 (2024) | full_text | confirmed |
| C-003 | Roth et al., Nonlocal transport in the quantum spin Hall state, Science 325, 294 (2009) | full_text | confirmed |
| C-004 | Xu et al., Interplay between topology and correlations in the second moiré band of twisted bilayer MoTe2, Nature Physics (2025) | full_text | confirmed |
| C-005 | Foutty et al., Mapping twist-tuned multiband topology in bilayer WSe2, Science 384, 343 (2024) | full_text | confirmed |
| C-006 | Devakul et al., Magic in twisted transition metal dichalcogenide bilayers, Nature Communications 12 (2021) | full_text | confirmed |
| C-007 | Wu et al., Topological insulators in twisted transition metal dichalcogenide homobilayers, Phys. Rev. Lett. 122, 086402 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv versions, not the published versions.
- Values "digitised" from colour maps carry about ±15 %; no raw data are available. The readings behind the Critical and Major findings were repeated in Phase 7.
- The device's optical image, dimensions and contact layout are not in the paper; Büttiker values assume the schematic insets.
- The conditions of ED Fig. 7 are not stated.
- Core-card benchmark sources are not cited in this review and were not opened.
