# Review of "A Disconnected Superconducting Regime at the Parent Limit of Infinite-Layer Nickelates"

| | |
|---|---|
| Paper | arXiv:2607.16684v1 |
| Notices on the paper | none found (arXiv listing [C-001], 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero resistance and a diamagnetic signal in uncapped PrNiO2 and (La,Pr)NiO2 films, rapid loss of superconductivity on a few per cent of Sr or Ca, ARPES showing a carrier density near the self-doped parent value, and a large upper-critical-field anisotropy; it concludes that this is a superconducting regime disconnected from the dome near 20 % doping. Zero resistance in uncapped films, the survival of superconductivity over a 3 uc spacer and the anisotropy contrast with Pr0.8Sr0.2NiO2 are well supported. The disconnection and the intrinsic origin are only partly established. The most important reason: the films that define the gap and the films that define the parent state have no measured composition or oxygen content, and no single optimized series spans the range from x = 0 to the dome. The PDF also lacks the Methods section it refers to, and the supplement is not supplied.

**In plain language.** The authors show that a nickel oxide film can superconduct with no chemical doping and no protective top layer. That part is convincing. The larger statement, that this is a separate kind of superconductivity cut off from the usual doped one, needs a more complete set of samples and measurements of what the films are made of.

## 2. What the paper establishes

- Zero resistance in uncapped, unsubstituted PrNiO2, suppressed by field (B-01, B-04), and in La-substituted films (C-01).
- The SrTiO3 interface is not required (B-06, B-08).
- Sr and Ca at a few per cent remove zero resistance; the 3 % Ca film is a good control because it conducts as well as the parent film (C-03, C-04, C-05).
- Fermi surface like NdNiO2, p = 0.09 ± 0.025, negative R_H, and Ca adds holes (D-01, D-02, D-03, D-06, D-07, D-09).
- Hc2 above the Pauli value in-plane and anisotropy several times that of Pr0.8Sr0.2NiO2 at equal T/Tc (F-01, F-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The non-superconducting gap and its edge are not established at matched quality (E-06, E-04, C-07, G-02, G-04)

Own films without zero resistance stop at Ca 0.10, shown only in an unavailable supplement; the points at 0.12 and above, and the zeros at x = 0 to 0.12 used to draw the dome side, come from other groups' Sr films. In ref. [4] the x = 0 film is itself non-superconducting and several times more resistive than the films here [C-006], which the paper's own "Improved quality" arrow acknowledges. The "3 %" is a nominal cation fraction: holes were measured only at 0 and 5 % Ca (difference 0.05 ± 0.035). The conclusions on distinct physics inherit this. A single optimized series at x = 0 to 0.16, several films each, with measured composition, would settle it.

#### I-2: Composition, apical oxygen and hydrogen are not measured (A-01, B-09, D-05, C-06)

"Stoichiometric" rests on transport optimization; no composition or structural measurement is shown and the Methods are absent. Incomplete reduction or hydrogen at the per-cent level is not excluded: ARPES bounds doping only to a few per cent, and Sr films keep negative R_H up to x = 0.18 [C-006], so the Hall sign does not discriminate. Apical-oxygen doping has been raised as an alternative for parent-film superconductivity [C-004].

#### I-3: ARPES linewidths cannot exclude disorder (D-08, D-10)

The comparable alpha widths and the low resistivity of the Ca film (Figs. 2f, 3e) argue against gross added disorder, not against the amount that could matter. Review estimate (nonmagnetic pair breaking in a d-wave state, assumed): a scattering rate hbar/tau = 1.76 kB Tc, about 1.5 meV for a clean-limit Tc of 10 K, destroys superconductivity and, at about 2 eV A velocity, adds 0.0008 1/A to the MDC width, against an error of ±0.01 1/A. The test is about ten times too coarse. The beta-band features are also visibly less sharp in the Ca film, so the statement of negligible broadening holds for the alpha band only as far as is shown.

![Fermi-level momentum cuts of the two films, side by side](figures/fig3gh.png)

*Compare the beta-band peaks near the A points: resolved in PrNiO2 (g), broad in the Ca film (h). The Ca data are noisier and the paper fits no beta widths, so this is a visual comparison. From Fig. 3 of Li et al., arXiv:2607.16684v1; CC BY 4.0; cropped to panels g and h.*

#### I-4: The diamagnetism measurement is under-described (B-02)

A plotted frequency falls on cooling (Fig. 1f). For a bare LC oscillator screening raises the frequency, so the reading depends on an unstated mixing reference and sign convention. No background or field run is shown. The onset near the resistive onset is in its favour.

## 4. Minor and cosmetic points
- A-02 (Minor): The plotted Pr-excess film shows no resistance drop down to below 3 K, only a levelling.
- A-05 (Minor): The eight-film data are only in the missing supplement; the main figures show several films.
- A-06 (Minor): Fig. 1e reaches 90 % of its normal resistance at 12.7 K, above the stated highest value of 11 K.
- B-03 (Minor): The shift starts near 11 K, and about 45 % of the 12-to-4 K change has occurred above 7 K.
- B-05 (Cosmetic): Panel c is labelled perpendicular to ab; the caption words say in the plane.
- B-07 (Minor): Zero resistance survives, but the spacer film's Tc is below every uncapped curve in the main figures.
- C-02 (Minor): Only La was tried, at two compositions with one curve each.
- D-04 (Minor): Films near 20 % doping are said to show positive R_H throughout; all four cited sources report negative R_H over part or all of the range [C-006, C-008, C-005, C-009]. The contrast with the parent films is one of degree and low-temperature sign.
- D-12 (Minor): Only two broad cuts of the Ca film are shown, without a Fermi-surface map.
- E-01 (Minor): Plotted points differ from the text or are undocumented, and the colour map is not explained.
- E-02 (Minor): Ref. [12] measured La0.8Ca0.2NiO2 and LaNiO2, not Pr0.8Ca0.2NiO2.
- E-03 (Minor): p was measured for PrNiO2 only; for (La,Pr) films it is assumed.
- E-05 (Minor): Ref. [4] places the dome edge at x = 0.12, where a resistive onset is already present.
- F-02 (Minor): The line is drawn at 13.2 T, not 14.18 T.
- F-03 (Minor): Pauli pair-breaking lowers Hc2, and the cited work does not attribute the upturn to it.
- F-04 (Minor): The ratio runs from 12 at T/Tc = 0.6 to tens only very close to Tc, so 68 depends on the point chosen.
- F-06 (Minor): 6.23 nm exceeds the cited values, but one cited work gives 4.59 nm, and the fit range and uncertainty are absent.
- F-07 (Minor): The formula is orbital-only while the in-plane field is far above the Pauli value, so the thickness is model-dependent.
- G-01 (Cosmetic): Ref. [10] ascribes the self-doping to Nd 5d electrons, not interstitial s states.
- G-03 (Minor): Ref. [35] reports no distinct electron-doped superconducting regime and favours an extended hole-doped dome.
- Not tied to a claim: the dashed rho_Q = 0.859 mOhm cm corresponds to h/e^2 per sheet; say so, since h/4e^2 is the usual pair quantum.

## 6. References

Read in arXiv versions. [13] and [14] support the novelty statement. [4], [7], [8], [9] do not support the statement that dome films have positive R_H throughout. [25] does not support the Pauli explanation of the Hc2 upturn. [35] does not support a distinct electron-doped superconducting regime. [12] measured La, not Pr, films. [10] ascribes self-doping to Nd 5d states, not interstitial s. [16], [29], [31] were not opened.

## 7. Methods

Transport with field dependence and in-situ ARPES suit the questions. Gaps: no Methods section; composition and oxygen content; TDO sign, background and field data; ARPES fit and error description; per-film replication; Hc2 fit details; no data statement.

## 8. What would settle the open questions

1. One optimized doping series (Sr or Ca) from x = 0 to 0.16 with several films per point, measured composition, below 2 K.
2. Oxygen and hydrogen measurement on the superconducting films.
3. Methods and Supplementary Information.
4. TDO sign convention, background and field runs.
5. Fitted beta-band widths and a residual scattering rate.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: zero resistance in uncapped PrNiO2 | established |
| B-02: diamagnetic response | established in part |
| B-08: substrate interface ruled out | established |
| B-09: intrinsic to pristine nickelates | established in part |
| C-04: rapid suppression by divalent substitution | established |
| C-07: confined within 3 % hole doping | established in part |
| E-06: disconnected from the dome | established in part |
| F-05: much stronger anisotropy | established |
| G-04: distinct superconducting physics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Films are stoichiometric | 2 | Cannot Evaluate | Major | Medium |
| A-02 | Both off-stoichiometric films drop partially | 1 | Contradicted | Minor | High |
| A-03 | when the Pr/Ni ratio is tuned to stoichiometry, | 1 | Supported | none | High |
| A-04 | The normal-state resistivity of stoichiometric PrNiO2 films are | 1 | Supported | none | High |
| A-05 | Eight films reach zero resistance | 2 | Cannot Evaluate | Minor | High |
| A-06 | Highest onset 11 K, Tc0 7 K | 1 | Contradicted | Minor | High |
| B-01 | Zero resistance in uncapped PrNiO2 | 2 | Supported | none | High |
| B-02 | Diamagnetic response | 2 | Partially Supported | Major | Medium |
| B-03 | Shift develops below Tc0 | 1 | Partially Supported | Minor | High |
| B-04 | The zero-resistance state is progressively suppressed by magnetic | 1 | Supported | none | High |
| B-05 | Caption field orientations | 1 | Contradicted | Cosmetic | High |
| B-06 | The absence of SrTiO3 capping further rules out | 1 | Supported | none | High |
| B-07 | Spacer film Tc within spread | 2 | Partially Supported | Minor | Medium |
| B-08 | Substrate interface ruled out | 2 | Supported | none | Medium |
| B-09 | Intrinsic to pristine infinite-layer nickelates | 3 | Partially Supported | Major | Medium |
| B-10 | zero resistance has not been established in uncapped | 2 | Supported | none | Medium |
| C-01 | both La1/3 Pr2/3 NiO2 and La2/3 Pr1/3 NiO2 | 2 | Supported | none | High |
| C-02 | Trivalent substitution in general | 2 | Partially Supported | Minor | High |
| C-03 | the x = 0.01 film still reaches a | 1 | Supported | none | High |
| C-04 | Dilute divalent substitution suppresses superconductivity | 2 | Supported | none | Medium |
| C-05 | and 0.05 exhibit no signatures of superconductivity and | 1 | Supported | none | High |
| C-06 | Ca suppression not from stoichiometry or disorder | 2 | Partially Supported | Major | Medium |
| C-07 | Confined within 3 % additional hole doping | 3 | Partially Supported | Major | Medium |
| D-01 | This Fermi surface topology closely resembles that of | 1 | Supported | none | Medium |
| D-02 | quantitative analysis gives a comparable hole concentration of | 2 | Supported | none | Medium |
| D-03 | PrNiO2 exhibits a negative Hall coefficient over the | 1 | Supported | none | High |
| D-04 | Dome films have positive R_H at all temperatures | 1 | Contradicted | Minor | High |
| D-05 | Unintended hole doping excluded | 3 | Partially Supported | Major | Medium |
| D-06 | This change corresponds to an enlarged α hole | 2 | Supported | none | Medium |
| D-07 | PrNiO2 and Pr0.95 Ca0.05 NiO2 exhibit comparable MDC | 1 | Supported | none | Medium |
| D-08 | Comparable linewidth excludes disorder | 2 | Partially Supported | Major | Medium |
| D-09 | The observation of multiple Fermi crossings associated with | 2 | Supported | none | Medium |
| D-10 | Negligible broadening on Ca substitution | 2 | Partially Supported | Major | Medium |
| D-11 | recent studies on (Sm,Eu,Ca)NiO2 films have shown that | 1 | Supported | none | Medium |
| D-12 | No stripe order | 2 | Partially Supported | Minor | Medium |
| E-01 | Fig. 4a summarizes the results | 1 | Partially Supported | Minor | High |
| E-02 | Source of the hole axis | 1 | Contradicted | Minor | High |
| E-03 | (La,Pr) films at p = 0.09 | 2 | Partially Supported | Minor | High |
| E-04 | 5 % and 10 % Ca films are not superconducting | 2 | Cannot Evaluate | Major | High |
| E-05 | Re-emergence near 15 % | 1 | Partially Supported | Minor | High |
| E-06 | Disconnected superconducting regime | 3 | Partially Supported | Major | Medium |
| F-01 | Hc2 of PrNiO2 reaches 35 T already at | 2 | Supported | none | High |
| F-02 | Pauli line value | 1 | Contradicted | Minor | High |
| F-03 | Upturn from Pauli pair-breaking | 2 | Unsupported | Minor | Medium |
| F-04 | Anisotropy 68 | 2 | Partially Supported | Minor | Medium |
| F-05 | Much stronger anisotropy than the doped dome | 2 | Supported | none | Medium |
| F-06 | Coherence length and comparison | 2 | Partially Supported | Minor | Medium |
| F-07 | Superconducting thickness 3.56 nm | 2 | Partially Supported | Minor | Medium |
| G-01 | Self-doping from interstitial s | 1 | Partially Supported | Cosmetic | High |
| G-02 | Not the low-doping edge of one dome | 3 | Partially Supported | Major | Medium |
| G-03 | Calculations support an electron-doped regime | 2 | Contradicted | Minor | High |
| G-04 | Distinct superconducting physics | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., A disconnected superconducting regime at the parent limit of infinite-layer nickelates (the paper under review; listing) | abstract | confirmed |
| C-003 | Sahib et al., Superconductivity in PrNiO2 infinite-layer nickelates (preprint of ref. [13]) | full_text | confirmed |
| C-004 | Parzyck et al., Superconductivity in the parent infinite-layer nickelate NdNiO2 (preprint of ref. [14]) | full_text | confirmed |
| C-005 | Li et al., Superconducting dome in Nd1-xSrxNiO2 infinite layer films (ref. [9]) | full_text | confirmed |
| C-006 | Osada et al., Phase diagram of infinite layer praseodymium nickelate Pr1-xSrxNiO2 thin films (ref. [4]) | full_text | confirmed |
| C-007 | Ding et al., Cuprate-like electronic structures in infinite-layer nickelates with substantial hole dopings (ref. [12]) | full_text | confirmed |
| C-008 | Zeng et al., Superconductivity in infinite-layer nickelate La1-xCaxNiO2 thin films (ref. [7]) | full_text | confirmed |
| C-009 | Osada et al., Nickelate superconductivity without rare-earth magnetism: (La,Sr)NiO2 (ref. [8]) | full_text | confirmed |
| C-010 | Wang et al., Rare-earth control of the superconducting upper critical field in infinite-layer nickelates (ref. [22]) | full_text | confirmed |
| C-011 | Li et al., Observation of electride-like s states coexisting with correlated d electrons in NdNiO2 (ref. [11]) | full_text | confirmed |
| C-012 | Zhang et al., Thermoelectricity evidence for quantum criticality in clean infinite-layer nickelate films (ref. [23]) | full_text | confirmed |
| C-013 | Wei et al., Large upper critical fields and dimensionality crossover of superconductivity in La0.8Sr0.2NiO2 (ref. [25]) | full_text | confirmed |
| C-014 | Yang et al., Enhanced superconductivity and mixed-dimensional behaviour in infinite-layer samarium nickelate thin films (ref. [3]) | full_text | confirmed |
| C-015 | Sun et al., Evidence for quasi-two-dimensional superconductivity in infinite-layer nickelates (ref. [26]) | full_text | confirmed |
| C-016 | Zhang, Yang and Zhang, Self-doped Mott insulator for parent compounds of nickelate superconductors (ref. [10]) | full_text | confirmed |
| C-017 | Day-Roberts et al., Electron vs. hole doping in infinite-layer nickelates (ref. [35]) | full_text | confirmed |
| C-018 | Wang, Zhang, Yang and Zhang, Distinct pairing symmetries of superconductivity in infinite-layer nickelates (ref. [34]) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S9, Supplementary Table 1 and the Methods were not available.
- All outside sources were read as arXiv versions; published versions were not opened.
- Plot values were read from the PDF's vector paths or rendered panels of a preprint; they are not the authors' data.
- The search for earlier reports and for relevant uncited work was limited.
- The disorder estimate in I-3 assumes d-wave pairing and nonmagnetic scattering.
- Data and code were not available.
