# Review of "Latent Heat and Raman Spectrum Change on Phase Transition of Water Including Calcium Chloride"

| | |
|---|---|
| Paper | arXiv:2610.15821, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper records Raman O-H stretching spectra of liquid-nitrogen-frozen deionized water and of a sample made from saturated CaCl2 solution at five temperatures from -10 to 10 C, and reads latent heat from the band areas. The spectra and printed areas support that the frozen-water band changes from ice-like to liquid-like between 0 and 5 C and that both single series are most intense at 0 C. The latent-heat conclusions are not established. The main reason is that band area is treated as entropy without derivation or calibration; in the paper's own data this makes entropy fall on melting, and the resulting "enthalpy" is in arbitrary scale labelled as about 100,000 kJ/mol. In addition, the CaCl2 spectra are liquid-like at -10 and -5 C and ice-like only at 0 C, which a brine cannot do at equilibrium.

**In plain language.** The study shines a laser on ice and salt water while warming them and measures the light scattered back. It shows that pure ice and water give differently shaped signals. It does not show that the signal measures the heat needed to melt ice, or how salt changes that heat. The salt-water results also contain a reading that should not be possible and needs to be repeated.

## 2. What the paper establishes

- The recorded intensity is largest at 0 C in each series (B-03).
- In the frozen-water series the asymmetric-to-symmetric area ratio about doubles between 0 and 5 C (B-06), consistent with the published marker.
- The CaCl2 ratio plotted in Fig. 7d follows from the printed areas, including its dip at 0 C (B-07).
- A cited study does report intensity changes across freezing and thawing (E-04).
- Every integrated spectrum is shown with its window and area, so ratios and slopes can be recomputed; they agree.

## 3. Main problems

### 3.1 Critical

#### I-1: Band area is not entropy, enthalpy or latent heat (C-05, C-04, D-04, D-05, E-03, D-06, D-03, D-01, D-02)

Eqs. (7)-(8) set entropy linear in the symmetric-band area with no derivation or measured heat flow. In Fig. 5 that area rises six-fold inside solid ice and falls seven-fold from 0 to 5 C, so either sign of the constant makes entropy decrease somewhere on heating, against Cp > 0 and against the paper's statement that melting increases entropy (p. 4). The reported "entropy drops" (p. 9) are falls in intensity. Fig. 8 is the slopes of straight lines through five points; there is no divergence and no resolved broadening. Fig. 9 does not follow from Eq. (9): its values match an integral of intensity minus a constant (reviewer's inference). Its axis reaches 2.0e5 kJ/mol, about 3e4 times the latent heat of ice (6.01 kJ/mol [C-009]). Peak positions, named in the abstract, are not reported. So there is no latent heat to compare between samples and no quantitative probe. The paper calls Raman an indirect probe, says the results "suggest" a lower latent heat and that calorimetry could give more precise quantification (p. 9); the abstract and p. 8 still state the results outright, and the problem is one of sign and scale, not of precision. Resolution: calorimetry (DSC) on the same samples, and either a calibrated proxy or removal of the thermodynamic quantities.

#### I-2: The CaCl2 sample is not shown to be ice (A-02)

Figs. 4b and 6 show liquid-like bands at -10, -5, 5 and 10 C and an ice-like band at 0 C, on heating. The CaCl2-water eutectic is at -50 C [C-008], and salt lowers the melting point, so ice at 0 C in equilibrium with a concentrated solution is not expected. Frost, a different probed spot, a temperature error or a file mix-up could explain the 0 C spectrum; none is excluded. Sharp features near 2885-2985 cm^-1 are not water bands and are not discussed. Resolution: repeat at a stated concentration with photographs, a blank, and cooling and heating runs.

#### I-3: Intensity is not tied to latent heat (E-01, E-02, C-03, C-02)

The frozen-water area changes 6.3-fold between -10 and 0 C, with no phase change. No internal standard, repeat or control excludes focus, surface, frost or acquisition changes. The thermal-population factor in Eq. (1) changes by under 1 part in 10^6 over this range, and the Clausius-Clapeyron relation contains no vibrational variable.

### 3.2 Major

#### I-4: One series per sample (B-02)

No repeat supports "reproducible"; 5 K steps do not resolve a transition window.

#### I-5: CaCl2 effect on the O-H modes overstated (B-08, B-10)

The frozen-water ratio has no drop to compare with: it rises through 0 C. The CaCl2 asymmetric area rises at 0 C; only its ratio falls. The differences below 0 C are mostly liquid against ice.

## 4. Minor and cosmetic points

- Fig. 3 caption says intensity decreases; the 35 min trace is higher over most of the band (B-01).
- Eq. (6) is the inverse of the plotted ratio (B-05).
- CaCl2 asymmetric area peaks at 5 C, not 0 C (B-04).
- No deconvolution is shown; areas include background (A-04).
- Fine grain size (A-01) and thermal stability (A-03) are asserted.
- The four ice frequencies could not be checked (C-01); "previous reports" is unspecified (B-09); novelty not checked (E-05).
- Fig. 8a,c y axes name a frequency but plot areas; equation numbers 6 and 7 are used twice.

## 6. References

[3] supports its use. [2], [4] and [11] support in part (abstracts only for [2], [4], [11]); [11] is a Raman study of confined water that mentions DSC, not a calorimetry source. [7], [9] and [12] could not be judged from what was reachable.

## 7. Methods

Sound: spectra and areas are displayed and recomputable; temperature was controlled. Gaps: intensity comparability, CaCl2 preparation and phase, background treatment, thermodynamic processing, replication and sampling, and no data or code statement.

## 8. What would settle the open questions

The first two would resolve the Critical findings.

1. DSC on both samples, with the latent heats compared with 6.01 kJ/mol for pure ice.
2. A repeated CaCl2 series at stated concentration, cooling and heating, with photographs and a blank.
3. Three or more independent series with an internal intensity standard and sub-kelvin steps near the transition.
4. Fitted peak positions and deconvolved components against temperature.
5. Release of spectra and the analysis script.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: reproducible metrics capture the transition | established in part |
| B-03: intensity enhanced at 0 C | established |
| B-10: CaCl2 modifies O-H modes during melting | established in part |
| C-04: framework links thermodynamics to spectra | not established |
| C-05: entropy from intensity derivative | contradicted |
| D-04: pure ice has higher latent heat than CaCl2 ice | not established |
| D-05: CaCl2 modifies the latent-heat signature | not established |
| E-01: intensity senses latent-heat reorganization | not established |
| E-03: Raman is a quantitative thermodynamic probe | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | LN ice preparation | 1 | Unsupported | Minor | High |
| A-02 | the CaCl2 sample as ice | 2 | Contradicted | Critical | High |
| A-03 | equilibration | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | deconvolution and integration | 1 | Partially Supported | Minor | High |
| B-01 | Fig. 3 intensity trend | 1 | Contradicted | Minor | High |
| B-02 | reproducible metrics capturing the transition | 2 | Partially Supported | Major | High |
| B-03 | intensity maximum at 0 C | 2 | Supported | — | High |
| B-04 | both bands peak near 0 C | 1 | Contradicted | Minor | High |
| B-05 | definition of S_D | 1 | Contradicted | Minor | High |
| B-06 | LN change in S_D | 1 | Supported | — | High |
| B-07 | CaCl2 drop in S_D at 0 C | 1 | Supported | — | High |
| B-08 | a "larger drop" than in pure water | 2 | Contradicted | Major | High |
| B-09 | difference from previous reports | 2 | Unsupported | Minor | Medium |
| B-10 | CaCl2 modifies the O-H modes during melting | 2 | Partially Supported | Major | High |
| C-01 | ice mode frequencies | 1 | Cannot Evaluate | Minor | Low |
| C-02 | Clausius-Clapeyron as a microscopic link | 2 | Unsupported | Major | High |
| C-03 | latent heat amplifies the intensity | 3 | Unsupported | Major | High |
| C-04 | framework linking frequency shifts and thermodynamics to the spectra | 3 | Unsupported | Critical | High |
| C-05 | entropy from Raman intensity | 3 | Contradicted | Critical | High |
| D-01 | divergence in dS/dT | 2 | Contradicted | Major | High |
| D-02 | CaCl2 entropy fluctuations | 2 | Unsupported | Major | High |
| D-03 | enthalpy curves of Fig. 9 | 2 | Contradicted | Major | High |
| D-04 | latent heat of pure ice exceeds that of CaCl2 ice | 2 | Unsupported | Critical | High |
| D-05 | CaCl2 modifies the latent-heat signature | 2 | Unsupported | Critical | High |
| D-06 | entropy drops at the transition | 3 | Contradicted | Major | High |
| E-01 | intensity reflects latent-heat reorganization | 3 | Unsupported | Critical | High |
| E-02 | latent heat manifests as shifts, intensity and area | 2 | Partially Supported | Major | High |
| E-03 | quantitative probe | 3 | Unsupported | Critical | High |
| E-04 | intensity change near melting, cited | 1 | Supported | — | High |
| E-05 | no quantitative framework existed | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Đuričković et al. 2011 | abstract | confirmed |
| C-002 | Pamula et al. 2025 | full_text | confirmed |
| C-003 | Smith et al., Science 2004 | abstract | confirmed |
| C-004 | Smith et al., PNAS 2005 | abstract | unverified |
| C-005 | Sun and Zheng 2009 | abstract | unverified |
| C-006 | Erko et al. 2011 | abstract | confirmed |
| C-007 | Kumano et al. 2007 | metadata | unverified |
| C-008 | Wang and Steiger 2025 | full_text | confirmed |
| C-009 | Bokor and Tantos 2024 | full_text | confirmed |

## Appendix C: Limits of this review

Raw spectra and code are not available. Full texts of [2], [4], [7], [9], [11], [12] were not reached because of network restrictions. The latent-heat value rests on a secondary quotation in [C-009]. The assignment of the 2885-2985 cm^-1 features to C-H is a judgement. No search was made for prior frameworks (E-05).
