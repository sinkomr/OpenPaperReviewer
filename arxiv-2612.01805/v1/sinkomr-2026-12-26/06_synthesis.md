# Review of "Thickness-dependent remnant polarization Pr (−Pr) of LiNbO3 thin films"

| | |
|---|---|
| Paper | arXiv:2612.01805v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports PUND-derived remnant polarization of Z-cut congruent and MgO-doped LiNbO3 films thinned by polishing to nominal thicknesses of 8 to 70 nm on conductive Si, with PFM, retention and endurance data, and a depolarization-field model. The reported polarization falls steadily with thickness in all four series, and 12 nm films hold their values for 15 days. Several stronger statements do not follow from the paper's own numbers: the model predicts no polarization at 8 nm, where the films are reported to switch, yet this is called agreement; MgO:LN loses about half of one polarity on cycling, yet the abstract says both films have good endurance; and one 8 nm value is 1.3 µC/cm2, not about 10. The most important gap is that no film thickness is shown to have been measured.

**In plain language.** The authors made very thin slices of a crystal that can store an electric orientation, and measured how much it keeps as the slices get thinner. It does keep less when thinner. But the thickness itself is not verified, the raw electrical signals are not shown, and one of the two materials wears down noticeably with repeated use.

## 2. What the paper establishes

- The reported polarization magnitudes decrease monotonically from 70 to 8 nm for both compositions and both polarities (B-01), with 70 nm values near the bulk scale (B-02, B-03).
- As-prepared 12 nm films are reported at 30 µC/cm2 or more (B-05; low confidence, no uncertainties).
- 12 nm films retain their values over 15 days (D-03).
- PFM writing gives visible domain contrast at 20, 12 and 8 nm, with phase differences as quoted (D-01).
- MgO:LN endurance is worse than CLN's, as the data show (D-06).
- Using a PUND sequence rather than a plain loop measurement is a sound choice, and Table I is consistent with Eq. 2.

## 3. Main problems

No finding is rated Critical.

### 3.2 Major

#### I-1: Film thickness is not measured (A-01)

Thickness is the independent variable, and the films are said to be polished from 5 µm to 3-70 nm (p. 1-2). No measurement, uncertainty, uniformity or cross-section is given, nor anything about the bonded LN/Si interface. A bonding process can leave a nanometre-scale amorphous layer [C-010, abstract only; a different process may differ]. As a calculation, a hypothetical 2 nm layer with relative permittivity 3.9 would add about 29 nm to the model's critical thickness. Cross-section TEM under the measured electrodes would resolve it.

#### I-2: The electrical raw data are not shown (A-03)

No current transient, pulse amplitude, width or delay is given, and the factor from switched charge to Pr is not stated. The two polarities differ at every thickness, which the paper does not explain. All headline values come from this subtraction. Raw P, U, N, D currents would resolve it.

#### I-3: The 8 nm end point and the critical thickness (B-06, C-01, C-02)

At 8 nm three magnitudes are 8-12 µC/cm2 and MgO:LN −Pr is 1.3 µC/cm2 (p. 2), against "about 10" in the abstract. No data below 8 nm are shown; the text reports large leakage and no detectable switching current. That supports "not measurable below 8 nm", not loss of ferroelectricity, and since switching is reported at 8 nm the critical thickness is at most about 8 nm, not located there. Leakage-separated data on 3-8 nm films would resolve it.

#### I-4: The model comparison is weaker than stated (C-03, C-05, C-07)

Table I gives zero polarization at 8 nm for both Si-backed films; the measurements there are 8.8/7.9 and 11.5/1.3 µC/cm2, so the statement that critical thicknesses "agree well" (p. 1; "reasonably well" on p. 2) is contradicted as written. Elsewhere CLN +Pr at 12 nm is 43% above the model and MgO:LN −Pr at 20 nm is 23% below it. Values of α, β, di and εi are not given. A single-domain static equilibrium is also not shown to equal a pulsed measurement: relaxation [C-004] and domain formation [C-006] are known in ultrathin ferroelectrics. Stated parameters and uncertainties on both sides would resolve it.

#### I-5: Endurance (D-04, D-05)

In Fig. 4d, MgO:LN −Pr falls from 33.0 to 16.7 µC/cm2 while +Pr barely moves; the text says so (D-06), but the abstract says both films retain good endurance. Retention after cycling is not reported. For CLN the cycling wave is ±5 V, about the plotted +5.0 V switching voltage of the 12 nm film, so full switching during cycling is not shown; the post-cycling −Pr also reads about −28.7 in Fig. 4b against −27.9 in the text. Cycling well above the switching voltage, at a stated frequency, would resolve it.

#### I-6: Substrate predictions (E-05, E-06)

The gains from Nb:STO, Au and SrRuO3 are outputs of Eq. 2 with unreported screening parameters, untested experimentally, from a model that misses the 8 nm data on the one tested stack. Interface bonding can matter as much as bulk screening length [C-011, perovskites]. They should be presented as model estimates with parameters.

## 4. Minor and cosmetic points

- The loops of Fig. 2a,b are smooth, flat-topped curves with no data points, and how they were built from pulse data is not said; the polarization values themselves are also given in the text and Fig. 2c,d (A-04).
- PFM phase differences below 180° do not measure polarization and no amplitude is shown [C-007, C-008]; the thickness trend rests on the PUND data (D-02).
- Higher crystal quality and smoothness than earlier films is asserted without data (A-02).
- Switching "E" values are voltages, read from the plotted loops only (B-04).
- BaTiO3 and BiFeO3 citations support the method only in part; the 3.2 nm detail could not be checked (C-04, C-06).
- Novelty of a thickness series could not be established (E-02); one literature value could not be checked (E-04).
- "Potential for ultrathin devices" needs the endurance caveat (E-07).
- Eq. 1 as written needs a factor 1/2 on the depolarization energy to give Eq. 2.
- Fig. 3 panels are labelled a, b, c, e, f, g. Ref. 35 has article number 114103 in Crossref, printed as 114101.

## 6. References

The 43 nm values [13] and the Pechini value [23] match the abstracts. Refs. 31-33 support the use of continuum depolarization ideas only in part: they also show stripe domains or relaxation that the paper's model omits. The 3.2 nm detail of ref. 17 and refs. 16, 24, 25 could not be checked.

## 7. Methods

Sound: PUND sequence choice, retention protocol over its range, internal consistency of Table I with Eq. 2. Gaps: thickness and interface characterization; raw PUND data and uncertainties; loop construction; PFM analysis; cycling amplitude and frequency; model parameters and Si screening; no deposited data.

## 8. What would settle the open questions

1. Cross-section TEM of each thickness, including the LN/Si interface (smallest set for I-1 and I-4).
2. Raw PUND transients with timing, several devices per thickness, with scatter (I-2, I-3).
3. Endurance at amplitude well above switching voltage with stated frequency, then retention (I-5).
4. A parameter table for the model and a measured alternative-substrate stack (I-4, I-6).
5. PFM switching spectroscopy with amplitude (D-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Pr falls with decreasing thickness | established |
| B-05: Above 30 µC/cm2 at 12 nm | established (low confidence) |
| B-06: About 10 µC/cm2 at 8 nm | established in part |
| C-01: No switching below 8 nm | established in part |
| C-02: Critical thickness about 8 nm | established in part |
| C-05: Experiment consistent with theory | established in part |
| D-03: Good retention at 12 nm | established |
| D-05: Good retention and endurance, both films | established in part |
| E-05: Other substrates enhance Pr | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film thicknesses set by CMP | 2 | Unsupported | Major | High |
| A-02 | Crystal quality and smoothness | 2 | Unsupported | Minor | High |
| A-03 | PUND removes leakage and non-switching current | 2 | Partially Supported | Major | Medium |
| A-04 | Hysteresis loops of Fig. 2a,b | 2 | Partially Supported | Minor | High |
| B-01 | Pr decreases with thickness | 2 | Supported | none | Medium |
| B-02 | CLN at 70 nm near bulk | 1 | Supported | none | Medium |
| B-03 | MgO:LN −Pr at 70 nm below bulk | 1 | Supported | none | Medium |
| B-04 | Switching voltages fall with thickness | 2 | Partially Supported | Minor | Medium |
| B-05 | Above 30 µC/cm2 at 12 nm | 3 | Supported | none | Low |
| B-06 | About 10 µC/cm2 at 8 nm | 2 | Partially Supported | Major | High |
| C-01 | No switching below 8 nm | 2 | Partially Supported | Major | Medium |
| C-02 | Critical thickness of about 8 nm | 2 | Partially Supported | Major | Medium |
| C-07 | Critical thickness agrees with the model | 2 | Contradicted | Major | Medium |
| C-03 | Model state equals measured Pr | 2 | Unsupported | Major | High |
| C-04 | Model used successfully for BaTiO3 and BiFeO3 | 1 | Partially Supported | Minor | Medium |
| C-05 | Experiment and theory consistent overall | 2 | Partially Supported | Major | High |
| C-06 | BaTiO3 comparison | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | PFM phase differences | 1 | Supported | none | High |
| D-02 | PFM shows ferroelectric degradation | 2 | Unsupported | Minor | High |
| D-03 | Retention over 15 days at 12 nm | 2 | Supported | none | Medium |
| D-04 | CLN endurance at 12 nm | 2 | Partially Supported | Major | Medium |
| D-05 | Both films retain good retention and endurance | 2 | Partially Supported | Major | High |
| D-06 | MgO:LN endurance is inferior | 1 | Supported | none | High |
| E-01 | Thinner than the 43 nm report | 1 | Supported | none | High |
| E-02 | Not yet systematically investigated | 2 | Cannot Evaluate | Minor | Low |
| E-03 | Values for the 43 nm film | 1 | Supported | none | Medium |
| E-04 | Other literature Pr values | 1 | Cannot Evaluate | Minor | Low |
| E-05 | Better substrates enhance Pr below 10 nm | 2 | Partially Supported | Major | Medium |
| E-06 | Nb:STO heff and Pr values | 2 | Cannot Evaluate | Major | High |
| E-07 | Potential for ultrathin devices | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Hurtado and G. Piazza, Characterization of ferroelectric switching in 43 nm Y-36 lithiu | abstract | confirmed |
| C-002 | J. P. Zhao, X. R. Liu, L. S. Qiang, Preparation and characterization of LiNbO3 thin films  | abstract | confirmed |
| C-003 | Y. S. Kim et al., Critical thickness of ultrathin ferroelectric BaTiO3 films, Applied Phys | abstract | corrected |
| C-004 | D. J. Kim et al., Polarization relaxation induced by a depolarization field in ultrathin f | full_text | confirmed |
| C-005 | J. E. Rault et al., Thickness-dependent polarization of strained BiFeO3 films with constan | full_text | confirmed |
| C-006 | A. M. Bratkovsky and A. P. Levanyuk, Abrupt appearance of the domain pattern and fatigue o | full_text | confirmed |
| C-007 | T. Jungk, A. Hoffmann, E. Soergel, Quantitative analysis of ferroelectric domain imaging w | full_text | confirmed |
| C-008 | R. K. Vasudevan et al., Ferroelectric or non-ferroelectric: Why so many materials exhibit  | full_text | confirmed |
| C-009 | D. A. Scrymgeour et al., Phenomenological theory of a single domain wall in uniaxial trigo | full_text | confirmed |
| C-010 | M. M. R. Howlader, T. Suga, M. J. Kim, Room temperature bonding of silicon and lithium nio | abstract | confirmed |
| C-011 | M. Stengel, D. Vanderbilt, N. A. Spaldin, Enhancement of ferroelectricity at metal-oxide i | full_text | confirmed |
| C-012 | J. F. Scott, Ferroelectrics go bananas, Journal of Physics: Condensed Matter 20, 021001 (2 | abstract | confirmed |
| C-013 | X. Bai et al., The electrical properties of single-crystalline Z-cut LiNbO3 thin films fab | metadata | unverified |
| C-014 | V. Ievlev et al., Electrical properties and local domain structure of LiNbO3 thin film gro | metadata | unverified |
| C-015 | Q. Yang et al., Dead layer effect and its elimination in ferroelectric thin film with oxid | metadata | unverified |
| C-016 | S. Fichtner et al., AlScN: A III-V semiconductor based ferroelectric, Journal of Applied P | metadata | unverified |

## Appendix C: Limits of this review

No supplementary material exists for this version and no raw data were available. Values from plots carry about ±1 µC/cm2 (±0.3 in Fig. 4), ±0.2 V and ±10° reading uncertainty. Refs. 16, 24, 25 were not read (publisher unreachable or refusing; no open copy found). Refs. 13, 17, 23 and the bonding and hysteresis-artefact sources were read as abstracts only. Several others were read as arXiv versions. Most background references were checked for their bibliographic record at most. No systematic literature search for novelty was done.
