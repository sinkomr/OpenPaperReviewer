# Review of "Growth Phase Map of α- and β-Tantalum as a Function of Growth Temperature and Oxygen Partial Pressure"

| | |
|---|---|
| Paper | arXiv:2610.35768, v1 (submitted 26 Oct 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper sputters 24 Ta films on c-plane sapphire at four temperatures and six O₂ partial pressures, and maps phase and out-of-plane orientation from XRD texture coefficients. Three qualitative results hold up. Without added O₂ the films are α-Ta(110) (D-01). A very small O₂ leak switches them to predominantly α-Ta(111) at 300–700 °C (H-04, and D-02 in part). The highest O₂ dose gives β-only growth at 300 °C and none at 900 °C (D-05). The quantitative layer is less secure. The coefficients the paper plots in Fig. 4 do not reproduce several numbers in the text. These are the 98–99% α(111) weight at 300 °C, the 65% at 900 °C, and the 700 °C β weight of 0.07 that feeds the 1.07 eV selection energy (D-02, D-03, D-06, C-02). Fig. 4 would put the 700 °C β weight near 0.6 and the energy near 0.3 eV. The ±0.16 eV also omits substrate-temperature calibration, which was taken from the heater (E-01). The link to oxygen diffusion therefore is not established (G-05, G-08). The most important single reason: the headline numbers cannot be checked against the paper's own plotted data, and in several places they conflict with it, while no table of intensities or coefficients is given.

**In plain language.** The authors grew thin tantalum films, used in quantum circuits, while leaking in tiny amounts of oxygen. Even a whisper of oxygen changed the crystal orientation the films adopted, and a lot of oxygen produced a different crystal phase at low temperature. Those qualitative findings look solid. Several of the precise percentages, and an energy value used to argue for an oxygen-diffusion mechanism, disagree with the paper's own figures, so the mechanism remains a hypothesis.

## 2. What the paper establishes

- **The orientation switch by trace O₂.** Films grown without added O₂ are α-Ta(110)-dominant at all four temperatures (D-01). With the O₂ leak at 2.5 × 10⁻⁹ Torr they are α-Ta(111)-dominant at 300, 500 and 700 °C, about 99% of the texture weight at 500 and 700 °C (D-02, strongest reading). The switch also appears at the next dose at 300 and 500 °C. Seen in independent films at several temperatures, this is a large, internally consistent effect of the controlled variable (H-04). It is a useful result for groups growing Ta on sapphire.
- **β-Ta at high O₂ and low temperature.** At 2.23 × 10⁻⁴ Torr O₂ the 300 °C film is β-only, β-rich at 500 °C, and β-free at 900 °C (B-03, B-04, D-05). The β-dominant onset lies between flux ratios 0.087 and 19 (G-07). Oxygen addition controls β formation in this system (B-07).
- **Sound arithmetic and careful framing.** The flux ratios (A-04), dose estimates (G-03), elastic-anisotropy and lattice-match numbers (G-01, G-02) and diffusion lengths (G-06) all recompute correctly. The paper frames the flux ratio as an incident supply, not a composition. It states that ternary weights are pole-density contributions, not volume fractions (C-04). It notes that rocking curves would be needed for mosaic effects, and that film oxygen was not measured. The texture-coefficient formalism with a common α/β reference and thin-film absorption correction is clearly described (C-01, C-03).
- **Phase identification and d-spacings.** All reflections are correctly assigned, and d-spacings match bulk α- and β-Ta within the stated precision (B-01, B-05). Fig. 2 shows raw scans for every film.
- **Smaller results.** The microstrain trend in no-O₂ films (F-07), the size contrast in the 300 °C, 0.087 film (F-03), the AFM size comparison (F-08) and columnar-growth consistency (F-11) are supported as stated.

## 3. Main problems

### 3.1 Critical

**K1. The 1.07 ± 0.16 eV selection energy (E-01) and its comparison with oxygen diffusion (G-05) do not stand.** These two headline claims are quantitative, and no narrower form of either is established. The qualitative decrease of β with temperature is a separate claim (D-05), which stands. Details are under M2 below, which was the original Major classification; it was reclassified in Phase 7 because the narrower statement first offered was a different claim, not a weaker form of these. Basis: III.E p. 11, Fig. 8, Fig. 4(b,c) top bars, Fig. 2(c), II.A p. 5. What would resolve it: items 1 and 2 of Section 8.

### 3.2 Major

**M1. Fig. 4 does not reproduce the weights quoted in the text (C-02, D-02, D-03, D-04, D-06).** Fig. 4 is said to plot the Eq. (1) coefficients for all 24 films. Read with the paper's definitions of the family coefficients, it gives the following (Group D, Topic 3):
- 300 °C, 2.5 × 10⁻⁹ Torr: α(111) weight ≈ 0.72 with β ≈ 0.24, against the quoted 98–99% and "trace" β (D-02, D-04).
- 900 °C, same dose: ≈ 0.47, against 65% (D-03).
- 700 °C, highest dose: β weight ≈ 0.59, against 0.07 (D-06). The raw scan, Fig. 2(c), shows β(002) and α(110) of similar height, consistent with Fig. 4.
- Cα220/Cα110 ranges from about 0.2 to 1.6, against the 1.03 ± 0.25 that sets the ±25% uncertainty (C-02).

At 500–900 °C, the text's α(111)/α(110) ratios are about twice the Fig. 4 values, which suggests an unstated convention. The 700 °C β discrepancy (×20) is not explained by any constant factor. Fig. 6 and Fig. 5(c) agree with the text in some places and with Fig. 4 in others. To resolve this, tabulate the integrated areas, I₀, G and Cᵢ for every film, and give the exact formulae behind each quoted ratio.

**M2. (Detail for K1; G-08 Major.) The 1.07 ± 0.16 eV selection energy is not established (E-01), so its agreement with oxygen diffusion is not evidence for a mechanism (G-05 Critical, G-08 Major).** The value comes from two films, and one of its inputs conflicts with Fig. 4 (M1). The uncertainty covers only the assigned coefficient scatter, which C-02 finds understated. It excludes substrate-temperature error: the thermocouple is on the heater and the substrate is transparent sapphire (A-07, Topic 2), and an offset that grows with temperature changes the slope. The 1.10 eV comparison value is confirmed from the abstract of [47] [C-001], for bulk Ta at 300–700 K. Even a correct two-point energy close to 1.1 eV would not single out oxygen diffusion among other activated processes, as the Discussion itself says. The Conclusions nevertheless say the agreement "supports" the kinetic interpretation (G-08). What would resolve it: more temperatures in the mixed regime at ratio 19, with a calibrated surface temperature, and a deposition-rate series, which the diffusion-length picture predicts should matter.

**M3. The "processing windows" are not yet shown to be reproducible or transferable (H-03).** Each condition is one film, and no growth was repeated (Topic 5). The window is expressed as a pre-Ar O₂ reading. The O₂ supply during sputtering was not measured (A-02, A-05). The Ar impurity check was made 3200× below working pressure and cannot exclude an Ar-borne supply comparable to the trace dose (A-03). The Conclusions' "reproducible Ta films" is untested. What would resolve it: repeat growths at the trace and no-added-O₂ settings, and RGA spectra with Ar flowing and the heater on.

**M4. The orientation-dependent size and microstrain headline rests on one film, with a misreported strain (F-05, F-02).** The contrast between α(110) (D = 116 nm) and α(111) (D ≈ 20 nm) in the 300 °C, 0.087 film is real as measured (F-03). Elsewhere the paper finds no systematic dependence. The quoted α(111) microstrain of 93 × 10⁻³ would need a (222) Gaussian breadth of about 29° in 2θ, which the visible peak in Fig. 2(a) does not have, and it exceeds the elastic range of a metal (F-02). The oxygen-retention interpretation is untested (F-06).

## 4. Minor and cosmetic points

- B-02: α(222) is present in some no-added-O₂ films (Fig. 5(b), III.D, III.E), contrary to III.A.
- D-07: β "dominates" at 500 °C only as a pole-density weight. A multiplicity correction (12 for α{110}, 2 for β{001}) would make β a minority by volume at equal mosaic.
- D-08, D-09: the 300 °C/0.019 reversal and the 900 °C 65–78% weights conflict with Fig. 4; the reversals are single films.
- E-03: the trace-dose ratio is constant at 500–700 °C, but Fig. 4 puts 300 °C lower.
- A-02: the 2.23 × 10⁻⁴ Torr value is above the stated RGA operating limit, and its gauge is not named. A-05: the no-added-O₂ ratio is not a bound during sputtering.
- G-04: the nucleation interpretation is plausible but untested (pre-dose versus deposition-only dosing would test it). G-09: the grain-boundary-mobility explanation at 900 °C is untested, as the paper notes.
- F-09, F-10: the AFM angle histograms do not show three α(110) directions 60° apart, and the β-Ta histogram has a strong single peak, contrary to "without resolved peaks". Both peak near the same angle, which suggests a scan artefact. F-12: by the paper's own axis means, β-Ta grains are the more elongated (1.64 vs 1.36). F-06: the oxygen-retention hypothesis is untested.
- H-01: the novelty statement is contradicted. The paper's own [12] reports a temperature-driven (111)→(110) switch on c-plane sapphire [C-002], and Gnanarajan et al. (2010, not cited) report a base-pressure-driven switch [C-006]. H-02: prior reports link cleaner conditions to (111) [C-003], [C-006], the opposite direction to this paper's O₂ result, and the paper does not discuss this.
- Presentation: every figure reference in Sec. III is "Error! Reference source not found.". The Discussion's figure numbers are off by one. The top (O₂ pressure) axis of Figs. 5–7 is reversed relative to the bottom axis. Fig. 6 lacks its promised tile labels. Fig. 9 panel letters do not match the caption. Fig. 1 gives β-Ta a = 1.00211 nm against 1.0211 nm in the text. "c ≤ 0.9" cannot describe trace β. The author name "Cawen" appears in the contributions.
- Citations: Eq. (2) is cited to "[8,14,17–19]" and the microstrain units to "[9,18,19]" (qubit papers). The single-line uncertainty is cited to "[20]". The intro cites "[1]" for the 1150 °C films (should be [12]). IV.A cites "[36]" for 500 °C (110) films (the intro uses [5]). [29] and [11] concern a-plane sapphire but are cited for c-plane growth. [34] = [68] and [5] = [78] are duplicates. Many entries are bare URLs with session tokens and no authors or year.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [47] de Almeida et al. (2005): supports in part. The 1.10 eV for O diffusion in Ta is confirmed from the abstract, for bulk Ta at 300–700 K. D₀ could not be checked, because the full text host was unreachable [C-001].
- [12] Majer et al. (2024), full text: supports the three in-plane (110) variants and the 1150 °C (110) films. It also reports a (111) film at 900 °C, which contradicts the paper's novelty statement [C-002].
- [6] Alegria et al. (2025), full text: supports the (111) films and the epitaxial relationship. It links (111) to reduced background pressure, which the paper does not discuss [C-003].
- [33] Knepper et al. (2006), abstract: supports the statement that oxygen inhibits the β→α transformation [C-004].
- [68] Colin et al. (2017): could not access beyond metadata [C-005]. No verdict rests on it.
- Phase 1 record checks: 32 references matched on title. Nine of these entries lack authors or year. One record ([43]) carries an erratum.

## 7. Methods

- **Oxygen dosing** (Topic 1): the series is monotonic and the kinetic arithmetic is correct. There is no O₂ reading during sputtering, and the Ar check is far below working pressure.
- **Substrate temperature** (Topic 2): heater thermocouple only, which matters for the Arrhenius slope.
- **Texture coefficients** (Topic 3): clearly defined, with appropriate caveats. Fig. 4 conflicts with the text; there is no multiplicity or mosaic correction, and no in-plane XRD.
- **Line-profile analysis** (Topic 4): instrumental broadening is removed and the uncertainties are stated. Only the single-line method is used although two orders exist, and some values approach or exceed physical limits.
- **Replication** (Topic 5): one film per condition, partly mitigated by consistency across temperatures.
- **AFM** (Topic 6): one field per film, no tip radius, no scan-rotation check.
- **Presentation** (Topic 7): many labelling and cross-reference errors.
- **Data** (Topic 8): "on request" only.

## 8. What would settle the open questions

The smallest set that would resolve the Critical finding K1 is items 1 and 2. Items 1–3 together would resolve the Major findings as well.

1. **(Critical and Major set)** A table of integrated areas, I₀, absorption factors and Cᵢ for all 24 films, with the exact formula for each quoted ratio and weight. This settles M1, and with it the inputs to E-01.
2. **(Critical and Major set)** A calibration of substrate-surface temperature against the heater reading, plus films at three or more additional temperatures between 450 and 800 °C at the highest dose. This settles E-01 and so G-05 and G-08.
3. **(Major set)** Repeat growths of the trace-dose and no-added-O₂ films at one temperature, with RGA spectra (m/z 18, 28, 32) recorded with Ar flowing and the heater on (H-03, A-03, A-05).
4. Multi-order (Williamson–Hall) size/strain analysis of α(110)/(220), and the fitted breadths for the 300 °C, 0.087 film (F-02, F-05).
5. An XRD φ scan or pole figure for in-plane variants, and AFM at two scan angles (F-09, F-10).
6. Film oxygen profiles (SIMS or atom-probe) for the trace-dose and highest-dose films (F-06, G-04, G-08).
7. Pre-deposition-only and deposition-only O₂ dosing at 500 °C (G-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: α(110) dominant without added O₂ at all temperatures | established |
| D-02: 98–99% α(111) at 2.5 × 10⁻⁹ Torr from 300 to 700 °C | established in part |
| D-03: α(111) weight decreases to 65% at 900 °C | established in part |
| D-04: substantial β only at the highest dose | established in part |
| D-05: β dominant at 300 °C and absent at 900 °C (highest dose) | established |
| E-01: selection energy 1.07 ± 0.16 eV | not established |
| G-05: comparable to O diffusion, consistent with oxygen transport | not established |
| F-05: oxygen produced orientation-dependent size and microstrain changes | established in part |
| H-03: oxygen-controlled processing windows established | established in part |
| H-04: oxygen supply is a sensitive control parameter | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 100 nm films at 1.49 nm/s | 1 | Supported | none | High |
| A-02 | O₂ pressures set and read by RGA | 1 | Partially Supported | Minor | Medium |
| A-03 | Ar adds no measurable O₂/H₂O | 2 | Partially Supported | Minor | Medium |
| A-04 | Flux ratios ≤4.8 × 10⁻⁶ to 19.3 | 1 | Supported | none | High |
| A-05 | No-O₂ ratio is an upper bound | 2 | Unsupported | Minor | Medium |
| A-06 | Only temperature and O₂ varied | 1 | Supported | none | High |
| A-07 | Temperature from heater thermocouple | 1 | Supported | none | High |
| A-08 | Films remain crystalline Ta | 1 | Supported | none | High |
| B-01 | Five reflections assigned | 1 | Supported | none | High |
| B-02 | Only (110)/(220) without O₂ | 1 | Contradicted | Minor | Medium |
| B-03 | β-only at 300 °C, highest dose | 1 | Supported | none | High |
| B-04 | No β at 900 °C | 1 | Supported | none | High |
| B-05 | d-spacings agree, no trend | 1 | Supported | none | High |
| B-06 | No film near random | 1 | Supported | none | High |
| B-07 | O₂ controls β, not necessary cause | 2 | Supported | none | Medium |
| C-01 | Absorption-corrected common-scale coefficients | 2 | Supported | none | High |
| C-02 | Cα220/Cα110 = 1.03 ± 0.25 → ±25% | 2 | Contradicted | Major | Medium |
| C-03 | Ratios independent of N | 1 | Supported | none | High |
| C-04 | Weights are pole densities | 1 | Supported | none | High |
| D-01 | α(110) dominant without O₂ | 1 | Supported | none | High |
| D-02 | 98–99% α(111) at trace dose, 300–700 °C | 2 | Partially Supported | Major | Medium |
| D-03 | 65% α(111) at 900 °C | 2 | Partially Supported | Major | Medium |
| D-04 | Substantial β only at highest dose | 2 | Partially Supported | Major | Medium |
| D-05 | β dominant 300 °C, absent 900 °C | 2 | Supported | none | High |
| D-06 | β weights 0.66 (500 °C), 0.07 (700 °C) | 2 | Contradicted | Major | Medium |
| D-07 | β dominates at 500 °C | 2 | Partially Supported | Minor | Medium |
| D-08 | Nonmonotonic reversals | 2 | Partially Supported | Minor | Medium |
| D-09 | 900 °C: 4 of 6 α(110); 65–78% α(111) | 2 | Partially Supported | Minor | Medium |
| E-01 | ΔE = 1.07 ± 0.16 eV | 2 | Unsupported | Critical | Medium |
| E-02 | Bounds consistent with fit | 1 | Supported | none | High |
| E-03 | Trace-dose ratio 130–200, no Arrhenius | 2 | Partially Supported | Minor | Medium |
| E-04 | Trace dose raises ratio 10²–10⁴ | 2 | Supported | none | Medium |
| F-01 | Assigned size/strain uncertainties | 1 | Supported | none | High |
| F-02 | ε = 93 × 10⁻³ for α(111) | 2 | Contradicted | Minor | Medium |
| F-03 | D 116 nm vs 20 nm at 300 °C, 0.087 | 2 | Supported | none | Medium |
| F-04 | D–ε change opposes Voigt covariance | 1 | Supported | none | Medium |
| F-05 | Orientation-dependent size/strain changes | 2 | Partially Supported | Major | Medium |
| F-06 | Oxygen retained in α(111) grains | 2 | Unsupported | Minor | Medium |
| F-07 | No-O₂ microstrain lowest at 300 °C | 1 | Supported | none | Medium |
| F-08 | α(110) grains larger, more uniform | 1 | Supported | none | Medium |
| F-09 | Three α(110) directions 60° apart | 2 | Unsupported | Minor | Medium |
| F-10 | β-Ta axes without resolved peaks | 1 | Contradicted | Minor | Medium |
| F-11 | Columnar morphology | 1 | Supported | none | Medium |
| F-12 | α(110) grains more elongated | 1 | Contradicted | Minor | High |
| G-01 | Elastic constants and moduli | 1 | Supported | none | High |
| G-02 | (111) net within 1.7% of sapphire | 1 | Supported | none | High |
| G-03 | Oxygen dose arithmetic | 1 | Supported | none | High |
| G-04 | Trace O acts at nucleation | 2 | Partially Supported | Minor | Medium |
| G-05 | ΔE comparable to O diffusion | 2 | Unsupported | Critical | Medium |
| G-06 | Diffusion lengths 5 nm – 1.6 µm | 1 | Supported | none | Medium |
| G-07 | β onset between 0.087 and 19 | 1 | Supported | none | High |
| G-08 | Agreement supports kinetic interpretation | 2 | Unsupported | Major | Medium |
| G-09 | Nucleation selection; GB mobility at 900 °C | 2 | Unsupported | Minor | Medium |
| H-01 | No prior variable switches (110)/(111) | 2 | Contradicted | Minor | High |
| H-02 | Residual O₂ may explain literature variation | 2 | Partially Supported | Minor | Medium |
| H-03 | Processing windows established | 2 | Partially Supported | Major | Medium |
| H-04 | Oxygen supply a sensitive control parameter | 2 | Supported | none | Medium |

Counts: 30 Supported, 13 Partially Supported, 7 Unsupported, 7 Contradicted, 0 Cannot Evaluate (57 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | de Almeida et al., Mater. Res. 8, 239 (2005) [paper ref 47] | abstract | confirmed |
| C-002 | Majer et al., APL Mater. 12, 091108 (2024) [paper ref 12] | full_text (arXiv version) | confirmed |
| C-003 | Alegria et al., J. Appl. Phys. 137, 044402 (2025) [paper ref 6] | full_text (arXiv version) | confirmed |
| C-004 | Knepper, Stevens, Baker, J. Appl. Phys. 100, 123508 (2006) [paper ref 33] | abstract | confirmed |
| C-005 | Colin et al., Acta Mater. 126, 481 (2017) [paper refs 34, 68] | metadata | unverified |
| C-006 | Gnanarajan, Lam, Bendavid, J. Vac. Sci. Technol. A 28, 175 (2010) (not cited by the paper) | abstract | confirmed |
| C-007 | α-Ta(111) thickness study, AVS Quantum Sci. 8, 036802 (2026) [paper ref 10] | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists, and the data are "available upon request". All coefficient values were read from rendered figures (Fig. 4 at 250 dpi, ±2 units on a 0–153 scale). Every finding in M1 carries that reading uncertainty, which is why those verdicts have Medium confidence.
- [47] was read at abstract level only; its full text host (scielo.br) was unreachable from this session. D₀ is unverified.
- [33] abstract only; [68] metadata only. [10] abstract only.
- [12] and [6] were read in their arXiv versions, not the published versions.
- The other references cited by the paper were checked only for their bibliographic records. The texture-coefficient and line-profile methods references were not opened.
- No sub-agents were available in this session. All phases, including Phase 7 verification, were run by one agent, which had seen the reasoning behind the review.
