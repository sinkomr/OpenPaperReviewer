# Review of "Soft point-contact spectroscopy of the superconducting gap in WBe2"

| | |
|---|---|
| Paper | arXiv:2612.18907v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports soft point-contact spectra of arc-melted WBe2 and concludes that the superconducting gap is about 0.14 meV and behaves as weak-coupling BCS. A symmetric low-bias structure that disappears on warming is shown, a first look at this compound by junction spectroscopy. The weak-coupling description of the temperature dependence does not hold: with the stated Δ0 = 0.14 meV and the quoted Tc (0.86 to 1.07 K) the extracted gap falls much faster than BCS, and the plotted line closes at 0.60 K. The gap ratio of 3.0 to 3.8 allows weak coupling but does not test it, because the junction's own Tc is not determined. The spectra also have deep dips that the model does not fit, and the fit reproduces the plotted curve only with a scale factor the paper does not state.

**In plain language.** The authors touched a silver contact to a new superconductor and measured how current flows through it, to find the energy needed to break the electron pairs. There is a real signal that goes away when the sample is warmed. But the signal is distorted by effects the analysis does not handle, and the comparison with textbook theory takes the transition temperature from a different kind of measurement than the gap.

## 2. What the paper establishes

- A junction on WBe2 shows symmetric conductance peaks at ±0.15 mV and dips at ±0.34 mV at 0.33 K, which weaken and vanish on warming (B-05, B-06, C-01, D-06).
- The raw spectra and a flat spectrum above the onset temperature are shown, which makes the result checkable.
- Background statements on WBe2 and related diborides are largely supported by the cited works (A-01 to A-05), and no earlier WBe2 gap measurement was found (A-06).
- The soft-contact method is correctly described (B-03), the zero-resistance value is correctly quoted (B-02), and the paper states that anisotropy and multiband effects are not excluded (C-07).

## 3. Main problems

### 3.1 Critical

#### I-1: Δ(T) is not consistent with weak-coupling BCS as claimed (D-03, E-02)

*Established from the paper:* the solid line in Fig. 3b runs from 0.140 meV to zero at 0.60 K. The text calls the extracted Δ(T) broadly consistent with the weak-coupling dependence at lower temperatures, and takes Tc = 0.86 to 1.07 K.

*Calculation:* 2 × 0.14 meV / (0.08617 meV/K × 0.60 K) = 5.4, so the plotted line is not a weak-coupling curve. A weak-coupling curve with Δ0 = 0.14 meV and Tc = 0.86 K gives about 0.130 meV at 0.49 K, where the paper extracts 0.074 ± 0.007 meV.

*What could be said in reply:* the caption calls the line a guide, and the junction Tc may be lower than the bulk value. A weak-coupling curve with Tc ≈ 0.71 K comes closer, but it needs Δ0 ≈ 0.11 meV instead of 0.14 ± 0.01, and still fits the points poorly (χ² ≈ 21 for eight points). The finding relies on the extracted Δ values and bars as plotted, which are themselves weakly documented (I-5); if they are not reliable, the claim is unsupported rather than contradicted.

*Resolution:* spectra through 0.6 to 1.1 K that locate the junction Tc, and a fit of Δ(T) with Δ0 and Tc stated.

![Extracted gap against raw feature positions and BCS curves](figures/positions_vs_gap.png)

*What to look at: the extracted gap (black) falls far below the BCS curves for the quoted Tc values, while raw peak and dip positions stay nearly fixed. Redrawn by the reviewer from values read off Figs. 3a and 3b of J. M. Wilegoda Mudalige et al., arXiv:2612.18907v1; BCS curves added (tanh approximation).*

### 3.2 Major

#### I-2: The gap ratio allows weak coupling but does not test it (E-01)

The ratio 3.0 to 3.8 uses the bulk resistive Tc. The junction's signal is small but present at 0.64 K (Fig. 1, Fig. 3a) and gone at 0.97 K, with no spectra between, so its Tc is not determined. Tc anywhere in that interval gives 5.1 to 3.4 (calculation). A bulk specific-heat midpoint of 0.72 K [C-001] would give 4.5. Resolution: as for I-1.

#### I-3: The spectra show dips and the contact regime is not established (C-02, C-03, C-04)

Dips of 2.2 % flank peaks of 3.4 %. The single-gap BTK curve does not follow them, and the text does not name them. Dips of this kind are attributed to the critical current in a contact that is not ballistic [C-002] and are read as a sign of non-ideal conduction [C-003]; they can bias a gap read from a BTK fit [C-002; C-004]. No contact resistance is given; the axis unit mΩ^-1 would imply 50 µΩ, which is very unlikely, so the unit should be checked. An Andreev contribution is plausible but not separated from these effects. Resolution: contacts of several stated resistances, or a fit that includes the critical-current term.

#### I-4: The gap value depends on an unreported scale factor and on the fit choices (C-05, C-06, D-05)

*Calculation:* at 0.33 K with Δ = 0.14 meV, Z = 0.52, Γ = 0.055 meV, Dynes-broadened BTK gives G/G_N of 1.125 at zero bias and 1.205 at the peaks. The plotted curve has 1.018 and 1.032. Scaling the excess by about 0.16 reproduces it. Such a factor is normal for soft contacts but must be stated. With that scaling the stated values reproduce the plotted curve closely. Reviewer refits of data digitized from Fig. 2b give Δ between about 0.15 and 0.2 meV depending on the fit window, with Γ → 0 and weight 0.03 to 0.05; these fits are poor where the dips enter, so treat the range as a sensitivity, not an error bar. Above base temperature Z, Γ and the weight are not given.

![Stated BTK parameters against the data](figures/btk_stated_parameters.png)

*What to look at: the red curve uses the paper's stated parameters with no scale factor. Data digitized from Fig. 2b of J. M. Wilegoda Mudalige et al., arXiv:2612.18907v1; curves computed by the reviewer.*

#### I-5: The temperature course of the gap is not demonstrated (D-02)

The signal amplitude falls, but raw peaks and dips stay at nearly the same bias up to 0.60 K. Thermal smearing can produce that for peaks, so this does not disprove a closing gap. However, with the stated Z and Γ, the plotted gaps at 0.55 K (0.051 meV) and 0.60 K (0.012 meV) give one maximum at zero bias, not the two maxima in the data and drawn fits. Other values of Z or Γ could give two, but none are reported (D-05).

#### I-6: The second junction cannot be checked (C-08)

Supplementary Fig. S1 is not available.

#### I-7: The claimed characterization and reference value are stronger than the data (E-03, E-04)

One shown junction gives a rough energy scale of order 0.1 to 0.2 meV. That is a preliminary observation, not a gap value and temperature dependence fit to serve as a reference.

## 4. Minor and cosmetic points

- B-01: onset quoted as 1.07 K; the arXiv version of [6] gives 1.05 K.
- B-04: spectra reach only 1.11 K, not "well above" the transition.
- D-01: broadening is asserted; the signal is weak by 0.6 K, well below the quoted Tc.
- D-04: Δ(T) is not monotonic between 0.60 and 0.64 K.
- The d2G/dV2 axis values in Fig. 2a are inconsistent with G(V) by orders of magnitude (reviewer estimate); the derivative is not used in the text.
- Fig. 3b has a point at 0.43 K with no spectrum in Fig. 3a; Δ error bars are a uniform 10 %.
- Ref. [13] is cited where the BTK model is named; its subject is series resistance [C-005]. The sentence "analyzed using the … (BTK) [13]" lacks a noun. "near 1 K ." has a stray space.

## 6. References

[6] supports the transport, thermodynamic and field statements, apart from the 1.07 K onset. [10] supports the method and warns that dips mark non-ideal conduction. [14] and [15] support that junction-specific effects exist, and also show that they can bias the gap. The other abstracts read support their background uses. Book references were not checked.

## 7. Methods

Sound: raw spectra shown; a null above the onset temperature; a documented parent material [C-001]. Gaps: no contact resistance or acquisition details; incomplete fit model; no junction Tc; one junction shown; no data statement.

## 8. What would settle the open questions

The smallest set for the Critical finding is items 1 and 2.

1. Spectra between 0.6 and 1.1 K, with the junction Tc defined from the junction signal.
2. A Δ(T) fit with Δ0 and Tc stated and used consistently in the gap ratio.
3. Contacts of several resistances, preferably without dips, with resistances stated.
4. The complete BTK model (weight or series resistance), Z and Γ at every temperature, and uncertainties from the fit.
5. Supplementary Fig. S1 and the numerical data.
6. Field dependence at base temperature.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: features consistent with Andreev reflection | established in part |
| C-03: reasonably described by single-gap BTK | established in part |
| C-05: gap about 0.14 meV | established in part |
| D-02: gap suppressed as Tc is approached | established in part |
| D-03: Δ(T) consistent with weak-coupling BCS | contradicted |
| E-01: gap ratio consistent with weak coupling | established in part |
| E-03: direct spectroscopic characterization of the gap | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pressure-induced superconductivity in MoB2 and WB2 | 1 | Supported | none | High |
| A-02 | Theory attribution for the enhancement | 1 | Supported | none | Medium |
| A-03 | Structure of WBe2 | 1 | Supported | none | High |
| A-04 | Ambient-pressure superconductivity near 1 K | 1 | Supported | none | High |
| A-05 | Field suppression | 1 | Supported | none | High |
| A-06 | Gap not previously measured | 1 | Supported | none | Medium |
| B-01 | Resistive transition onset | 1 | Partially Supported | Minor | Medium |
| B-02 | Zero-resistance temperature | 1 | Supported | none | High |
| B-03 | Soft contacts give stable, low-pressure junctions | 1 | Supported | none | High |
| B-04 | Temperature range of the spectra | 1 | Partially Supported | Minor | High |
| B-05 | Zero-bias conductance falls on warming | 1 | Supported | none | High |
| B-06 | Low-bias enhancement is tied to superconductivity | 1 | Supported | none | High |
| C-01 | Symmetric finite-bias features | 1 | Supported | none | High |
| C-02 | Features consistent with Andreev reflection | 1 | Partially Supported | Major | Medium |
| C-03 | Single-gap BTK describes the junction | 2 | Partially Supported | Major | High |
| C-04 | Low-bias structure not captured | 1 | Partially Supported | Minor | High |
| C-05 | Gap of about 0.14 meV | 2 | Partially Supported | Major | Medium |
| C-06 | Fit parameters and uncertainty | 2 | Partially Supported | Major | High |
| C-07 | Anisotropy and multiband not excluded | 1 | Supported | none | High |
| C-08 | Second junction reproduces the scale | 1 | Cannot Evaluate | Major | High |
| D-01 | Features broaden and weaken on warming | 1 | Partially Supported | Minor | Medium |
| D-02 | Gap suppressed as Tc is approached | 1 | Partially Supported | Major | Medium |
| D-03 | Δ(T) follows weak-coupling BCS at low temperature | 2 | Contradicted | Critical | Medium |
| D-04 | Extracted gap decreases continuously | 1 | Partially Supported | Minor | High |
| D-05 | Same single-gap analysis at every temperature | 1 | Partially Supported | Major | Medium |
| D-06 | Gap hard to resolve at higher temperatures | 1 | Supported | none | High |
| E-01 | Gap ratio consistent with weak coupling | 2 | Partially Supported | Major | Medium |
| E-02 | Gap scale and temperature dependence agree with weak coupling | 2 | Unsupported | Major | High |
| E-03 | Direct spectroscopic characterization of the gap | 2 | Partially Supported | Major | Medium |
| E-04 | Quantitative reference for gap and its evolution | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kim et al., WBe2 | full_text | confirmed |
| C-002 | Sheet et al. 2004 | full_text | confirmed |
| C-003 | Daghero and Gonnelli 2010 | full_text | confirmed |
| C-004 | Daghero et al. 2023 | full_text | confirmed |
| C-005 | Chen et al. 2010 | abstract | confirmed |
| C-006 | Blonder et al. 1982 | abstract | corrected |
| C-007 | Lim et al. 2022 | full_text | confirmed |
| C-008 | Pei et al. 2023 | abstract | confirmed |
| C-009 | Quan et al. 2021 | abstract | confirmed |
| C-010 | Zhou et al. 2024 | abstract | confirmed |
| C-012 | Bardeen et al. 1957 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Fig. S1 was not available.
- No numerical data: values were read or digitized from figures, so positions carry about ±0.03 mV and amplitudes about ±0.001 to 0.002.
- The published version of [6] was not opened. [7], [11], [12] and [8] were not read and nothing in this review rests on them.
- The BTK recalculation assumes the standard one-dimensional form with Dynes broadening; another implementation could shift values, though not by the factor of six without an added term.
- The source archive was inspected to look for supplementary material; only the typeset text was reviewed.
