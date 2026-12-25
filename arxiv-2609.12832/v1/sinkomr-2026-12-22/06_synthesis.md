# Review of "Superfluorescence in CdS/CdSe/CdS Spherical Quantum Wells Modulated by Excitation Geometry"

| | |
|---|---|
| Paper | arXiv:2609.12832, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports room-temperature superfluorescence (SF) in films of CdS/CdSe/CdS spherical quantum wells pumped at 400 nm, a change from amplified spontaneous emission (ASE) to SF when the excitation stripe is shortened, and a stripe SF threshold about 1/30 of the spot threshold. The streak-camera data do show short emission pulses that advance, narrow and grow steeply with fluence, followed by delayed secondary peaks. They do not show that these are SF. The delayed peaks stay at nearly the same separation as the fluence changes severalfold, so their identification as Burnham–Chiao ringing is not established; the fitted width follows about F^-0.38, not the 1/N the text states; no coherence, directionality or dephasing measurement separates SF from ASE; and no spot threshold is measured, so the factor of 30 is not established.

**In plain language.** The authors shine very short laser pulses on a film of tiny layered particles and see brief, intense flashes of light. They say the particles are emitting in step with one another, a quantum effect called superfluorescence. The data shown could also come from a more ordinary process, in which light is amplified as it passes through the film. Further measurements would be needed to tell these apart.

## 2. What the paper establishes

- Under strong pumping the films emit short pulses, distinct from the low-fluence emission (B-01), that narrow (B-03, C-03), advance (B-06, C-07) and are followed by delayed maxima (B-08, D-06).
- The labelled 1/e decay times (B-07) and, on the 3.0 mm stripe, a steep rise at a constant peak time consistent with ASE (D-02, D-04) are shown.
- Background statements on InGaAs/GaAs conditions (A-08), Kobiyama's findings (A-10), Auger suppression in quantum shells (A-04) and the length dependence of ASE (D-10) are supported.
- The data are shown as two-dimensional streak images as well as integrated traces, which lets a reader see the second emission band and check timing.

## 3. Main problems

### 3.1 Critical

#### I-1: The delayed peaks are not shown to be Burnham–Chiao ringing (B-09)

The second maximum follows the main pulse by about 124 and 129 ps at the two spot fluences (6-fold apart) and by 140 ps at both stripe fluences (3-fold apart), while the pulse width changes by nearly a factor of two (digitized Figs. 1d, 3h; about ±3 ps). A collective ringing period should shorten as more emitters are excited. Kobiyama et al., which the paper cites, report SF-like ringing from ASE at room temperature (with long stripes; none with small spots). The authors could reply that the peaks appear only under strong pumping, but ASE with carrier refilling does too. A simple reflection replica is unlikely, since the second peak differs from the main one in width and relative height. A delay that shortens with fluence as a model of collective ringing predicts would overturn this finding.

#### I-2: Room-temperature SF is not established (E-01)

The signatures used (delay, shortening, superlinear peak, delayed peaks) are shared with ASE, several do not fit ideal SF (I-4), time zero and instrument response are not given (I-6), and no coherence, directionality or dephasing measurement was made. The claim may be true; it has not been shown. A coherence or emission-pattern measurement on the burst would settle it.

#### I-3: The change from ASE to SF, the 1/30 threshold and the mechanism built on it (D-08, D-11, D-12)

Only two stripe lengths are shown, at fluence ranges that do not overlap. A higher onset on a shorter stripe is what ASE does, and the 2.1 mm emission is similar in brightness to the 3.0 mm case. The clearer delayed peak at 2.1 mm comes at 2- to 17-fold higher fluence, so it cannot be assigned to length alone. No threshold is defined or measured for either geometry. The stripe onset lies between 151 and 168 µJ cm⁻², while the spot data already treated as SF begin at 3.5×10³ µJ cm⁻², so these numbers bound the reduction at no more than about 23-fold and give no ratio. (A ratio near 30 follows from 5.3×10³, the lowest Fig. 2c point, over 168; that is not a measured threshold.) The proposed subthreshold-field mechanism therefore rests on an unestablished ratio and regime change; its one citation reports seeding with an external laser. Threshold curves for several lengths and for the spot, with beam areas, would settle it.

### 3.2 Major

#### I-4: The scaling analysis does not support SF as stated (C-04, C-05, C-06, C-08)

Fig. 2b gives τ_R ∝ F^-0.38, contradicting "near 1/N". Fig. 2c gives a peak exponent near 2, but the Fig. 1d trace at 7.06×10³ is 2.7 times the Fig. 2c value there, and the two Fig. 1d peaks imply an exponent of 1.4. The delay curve misses many points, and the delay differs between Figs. 1d and 2d (about 9 against 16 ps). The time origin of the buildup time is not stated, so its scaling cannot be tested; taken at face value it (4–12 ps) is shorter than the burst time (12–15 ps) at high fluence, unlike ideal SF. Raw traces at all fluences on one time and intensity scale would settle it.

#### I-5: Output on the short stripe is not nearly linear (D-07)

The plotted 2.1 mm traces integrate to an exponent of about 1.5 between 168 and 505 µJ cm⁻², with about a 7-fold jump from 151 to 168. The statement is used to argue against ASE. The underlying output data would settle it.

#### I-6: Buildup delay is not isolated (B-05, D-05)

Without a pump time reference, a pulse peaking after its onset cannot be told from coherence buildup, and the time base differs between data sets by 40–50 ps. A pump reference in each sweep would settle it.

#### I-7: Spot fluences cannot be checked (B-02)

The stated 7–42 mJ cm⁻² would mean thousands of absorbed photons per particle for a published cross-section of a related shell, and no beam size or pulse energy is given. This bears on every spot result and on the threshold ratio.

#### I-8: Conditions for SF are asserted without numbers (A-07)

No dipole moment, density or dephasing time is given, so Eq. (1) is never evaluated. A T2 measurement would settle it.

#### I-9: Gain length argument (D-09)

The data show that intense emission starts at higher fluence on the shorter stripe, not that ASE is no longer sustained.

#### I-10: Implications (E-02)

The stated understanding and route to control depend on E-01 and D-12.

## 4. Minor and cosmetic points

- No sample characterization or synthesis detail (A-01).
- Large oscillator strength not shown, and a cited work argues localization limits it (A-02).
- The atomistic calculations are attributed to works that contain none; Refs. 29 and 31 are duplicates (A-03).
- Auger suppression is not measured in this sample (A-05).
- Eq. (1) omits the inhomogeneous case and is a planar-well result (A-06).
- Ref. 12 studies KCl, not semiconductor quantum wells (A-09).
- "Nearly three orders" depends on unstated normalization (B-04).
- The sech² fit is approximate and its time origin unstated (C-01); integrated intensity is not plotted and conflicts with the fitted height times width (C-02).
- Spectral narrowing is not quantified and a second band at 630–645 nm is not discussed (D-01); the 40 µJ cm⁻² threshold is not shown (D-03).
- The caption of Fig. 2 names the buildup time "I_peak"; Ref. 12's author list is garbled; Ref. 15 lacks its article number.

## 6. References

Refs. 10, 32 and 33 support their use. Ref. 13 supports what it is cited for and also reports the ASE ringing that bears on the paper's main claim. Ref. 23 supports Eq. (1) in part. Ref. 12 does not support the quantum-well sentence; Refs. 30 and 31 do not support the statement on atomistic calculations. Ref. 37 could not be judged from its abstract. Refs. 30–33, 37 and 12 were read as abstracts only.

## 7. Methods

The data are presented as streak images and traces, and the fit form is stated. Gaps: no time zero or instrument response; no beam sizes or fluence calibration; fits without windows, uncertainties or a selection rule; integration over two emission bands; no test that discriminates SF from ASE; no characterization, repeats or data availability.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 to 3.

1. Delay of the second peak against fluence over a wide range, with a pump reference and measured response, compared with ringing and refilling models.
2. A coherence, directionality or delay-fluctuation measurement on the burst.
3. Output and delay against fluence for the spot and several stripe lengths, with beam areas and one onset rule.
4. Time-integrated spectra over a wider window.
5. T2 and dipole-moment measurements.
6. Raw traces and fit code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: room-temperature SF observed | not established |
| C-05: nearly quadratic peak intensity | established in part |
| C-07: delay and pulse width decrease | established |
| B-09: Burnham–Chiao ringing | not established |
| D-08: shorter stripe changes ASE to SF | not established |
| D-11: stripe threshold about 1/30 of spot | not established |
| D-12: propagating field favours coherence | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | synthesis and deposition | 1 | Cannot Evaluate | Minor | High |
| A-02 | extended states and oscillator strength | 2 | Partially Supported | Minor | Medium |
| A-03 | atomistic calculations | 2 | Unsupported | Minor | Medium |
| A-04 | Auger suppression | 1 | Supported | none | Medium |
| A-05 | suppressed loss in this sample | 2 | Partially Supported | Minor | Medium |
| A-06 | cooperative frequency condition | 1 | Partially Supported | Minor | Medium |
| A-07 | conditions for cooperative emission satisfied | 2 | Unsupported | Major | High |
| A-08 | InGaAs/GaAs conditions | 1 | Supported | none | High |
| A-09 | ASE to SF in quantum wells | 1 | Partially Supported | Minor | High |
| A-10 | Kobiyama's finding | 1 | Supported | none | High |
| B-01 | emergence of the pulse | 1 | Supported | none | High |
| B-02 | spot fluences | 2 | Cannot Evaluate | Major | Medium |
| B-03 | pulse narrowing | 1 | Supported | none | High |
| B-04 | three orders of magnitude | 1 | Partially Supported | Minor | Medium |
| B-05 | delay relative to SE | 2 | Partially Supported | Major | Medium |
| B-06 | peak shift | 1 | Supported | none | Medium |
| B-07 | 1/e decay times | 1 | Supported | none | Medium |
| B-08 | delayed maxima | 1 | Supported | none | High |
| B-09 | Burnham–Chiao ringing | 3 | Unsupported | Critical | Medium |
| C-01 | sech² fit | 1 | Partially Supported | Minor | Medium |
| C-02 | linear integrated intensity | 2 | Partially Supported | Minor | Medium |
| C-03 | fitted width decreases | 1 | Supported | none | High |
| C-04 | near 1/N scaling | 2 | Contradicted | Major | High |
| C-05 | nearly quadratic peak intensity | 2 | Partially Supported | Major | Medium |
| C-06 | buildup time and ln N / N | 2 | Partially Supported | Major | Medium |
| C-07 | delay and width decrease | 2 | Supported | none | Medium |
| C-08 | scalings as evidence for SF | 3 | Unsupported | Major | High |
| D-01 | long-stripe growth and narrowing | 1 | Partially Supported | Minor | Medium |
| D-02 | constant delay | 1 | Supported | none | High |
| D-03 | superlinear onset | 1 | Partially Supported | Minor | High |
| D-04 | ASE under the long stripe | 2 | Supported | none | Medium |
| D-05 | delay at L = 2.1 mm | 2 | Partially Supported | Major | Medium |
| D-06 | delayed feature at L = 2.1 mm | 2 | Supported | none | High |
| D-07 | nearly linear output at L = 2.1 mm | 2 | Contradicted | Major | Medium |
| D-08 | ASE to SF on shortening the stripe | 3 | Unsupported | Critical | Medium |
| D-09 | gain path insufficient | 2 | Unsupported | Major | Medium |
| D-10 | ASE depends on length | 1 | Supported | none | High |
| D-11 | threshold ratio of 1/30 | 3 | Unsupported | Critical | High |
| D-12 | propagating field favours coherence | 3 | Unsupported | Critical | High |
| E-01 | room-temperature SF observed | 3 | Unsupported | Critical | High |
| E-02 | implications | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. Kobiyama et al., Transition between cooperative emission regimes in giant perovskite nanocrystals, Nature Materials 25, 1146 (2026); read as the arXiv preprint | full_text | confirmed |
| C-002 | M. S. Malcuit et al., Transition from superfluorescence to amplified spontaneous emission, Phys. Rev. Lett. 59, 1189 (1987) | abstract | confirmed |
| C-003 | K. Cong et al., Dicke Superradiance in Solids (review) | full_text | confirmed |
| C-004 | G. T. Noe et al., Giant superfluorescent bursts from a semiconductor magneto-plasma, Nature Physics 8, 219 (2012) | full_text | confirmed |
| C-005 | Y. D. Jho et al., Cooperative recombination of a quantized high-density electron-hole plasma in semiconductor quantum wells, Phys. Rev. Lett. 96, 237401 (2006) | full_text | confirmed |
| C-006 | J. Cassidy et al., Quantum shells boost the optical gain of lasing media, ACS Nano 16, 3017 (2022) | full_text | confirmed |
| C-007 | G. Nagamine et al., Efficient optical gain in spherical quantum wells enabled by engineering biexciton interactions, ACS Photonics 7, 2252 (2020) | abstract | confirmed |
| C-008 | A. A. Marder et al., CdS/CdSe/CdS spherical quantum wells with near-unity biexciton quantum yield, ACS Materials Lett. 5, 1411 (2023) | abstract | confirmed |
| C-009 | Zhao et al., Green light from red-emitting nanocrystals, ACS Nano 18, 10946 (2024) | abstract | confirmed |
| C-010 | P. Geiregat et al., Localization-limited exciton oscillator strength in colloidal CdSe nanoplatelets, Light Sci. Appl. 10, 112 (2021) | abstract | confirmed |
| C-011 | R. C. Hilborn, Einstein coefficients, cross sections, f values, dipole moments, and all that, Am. J. Phys. 50, 982 (1982) | abstract | confirmed |
| C-012 | Kitano and Maeda, Coherent amplification of continuous laser field via superfluorescence, Phys. Rev. Lett. 132, 073201 (2024) | abstract | confirmed |
| C-013 | N. Kholmicheva et al., Sustained biexciton populations in nanoshell quantum dots, ACS Photonics 6, 1041 (2019) | abstract | confirmed |
| C-014 | D. J. Heinzen et al., Coherent ringing in superfluorescence, Phys. Rev. Lett. 54, 677 (1985) | abstract | confirmed |
| C-015 | B. G. Jeong et al., Colloidal spherical quantum wells with near-unity photoluminescence quantum yield, ACS Nano 10, 9297 (2016) | abstract | confirmed |
| C-017 | N. Aggarwal et al., Room temperature superfluorescence from an electron-hole liquid, Phys. Rev. Lett. 134, 083801 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists for this version and no data are available.
- Values from figures were read or digitized by the reviewer from the embedded images; uncertainties are about ±2–3 ps and ±10 %.
- Several sources were read as abstracts only; Ref. 13 was read as its preprint.
- The paper's background references, including Refs. 2, 3 and 20 (the sech² profile), were not opened; no finding rests on them. Ref. 22 was not record-checked; Ref. 28 was not found at the identifier tried.
- The statements on how ringing period and delay scale in ideal SF rest partly on the reviewer's background knowledge and are flagged in B-09 and C-06.
