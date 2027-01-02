# Review of "Niobium Titanium Nitride as a High Tensile Stress Material for Nanomechanics"

| | |
|---|---|
| Paper | arXiv:2608.07127v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports NbTiN nanostrings, their tensile stress, Young's modulus, thermal expansion and intrinsic quality factor from 293 to about 13 K. The strings are clearly under tension that rises on cooling by about 0.25 GPa, the Young's modulus (181 GPa) is well supported, and the figure data are openly archived. The main problem is the stress value: 0.56 GPa at room temperature and 0.81 GPa at 13 K come from a straight-line fit with a free intercept that the stated model does not contain. Both numbers exceed the stress of every individual length in the paper's own supplement. The thermal expansion coefficient is affected to a smaller degree. The intrinsic quality factor holds as a lower estimate, although the quality-factor data do not follow the expected length dependence at room temperature.

**In plain language.** The authors made tiny stretched strings from a superconducting metal compound and measured how they vibrate. That the strings are stretched, more so when cold, and how stiff the material is, look right. The headline numbers for how strongly they are stretched are higher than what any single string length shows. The figure for how much energy the material itself loses is a reasonable lower estimate.

## 2. What the paper establishes

- Film and devices: a 142 nm film with plausible density, patterned into suspended strings that survive from 293 to 13 K (A-01).
- The high-stress regime holds, so bending stiffness is negligible for the fundamental mode (B-03).
- Stress rises on cooling, mostly above 140 K, consistent with differential thermal contraction, and is larger in shorter strings (B-05, B-06, B-08).
- Young's modulus: 188 ± 18 GPa at 293 K and no resolvable temperature dependence, average 181 GPa (C-01, C-02). The mode-pair method cancels the stress, and the values recompute from the archive.
- The silicon substrate's expansion is a small correction (C-06).
- Quality factors that follow the expected length dependence within their spreads at most temperatures, not at 293 K (D-03), and an intrinsic value up to 0.86×10³ read as a lower estimate (D-05).
- Measured quality factors, linewidth trend, the 140 K maximum of the fitted intrinsic Q for five of six lengths, the effect of using length-resolved stress and the lower-bound argument (D-01, D-02, D-06, D-07, D-08).
- Comparisons with other materials and the outlook of a promising platform (E-01, E-03, E-04, E-07, E-08); processed data are public (E-10). The α comparison with Nb and Ti-Nb is of the right order, with unverified reference values (C-04).

## 3. Main problems

No finding is Critical: the central statements survive in narrower forms.

### 3.2 Major

#### I-1: The quoted stress is larger than the stress of any string length (B-01, B-02, B-04)

Eq. (2) in the high-stress limit is f1 = (1/2l)·√(σ/ρ), a line through the origin. The archived fit of Fig. 2b has a free intercept of −0.423 MHz, which the paper does not mention. Recomputed from the same points:

| Analysis at 293 K | σ (GPa) |
|---|---|
| line with free intercept (paper) | 0.560 |
| line through origin | 0.457 (poor fit: stress depends on length) |
| full model, free offset (reproduces the paper's 0.55) | 0.550 |
| full model, no offset | 0.452 |
| each length, 20 to 90 µm (Fig. S2b) | 0.498 to 0.309 |

At 13 K the text gives 0.81 GPa and the lengths give 0.75 to 0.57 GPa. So 0.56 GPa is not an average over lengths, as stated (B-02). The supplement sets the per-length values aside because single-mode estimates read low and create a step from 50 to 70 µm (B-07). No clear step is visible (0.385 and 0.376 GPa), and on the Fig. S2a data single-mode values are 4 % low at 70 µm and equal at 90 µm, too little to close the gap. A longer true length cannot rescue the value with one common correction: about 1.2 µm would be needed at 20 µm and about 25 to 31 µm at 90 µm.

The rise on cooling, 0.23 to 0.26 GPa for every length, stands. The relative rise is 51 to 85 %, not 45 %, and a length correction cannot change these ratios.

![Per-length stress against the main-text values, and Q(l) at 293 K against Eq. (5)](figures/stress_and_q_by_length.png)

*What to look at. (a) Every dot lies below the dashed line of its colour. (b) At 293 K the measured Q is much flatter than the dilution curve (D-03); most other temperatures fit better. Redrawn by this review from the data of Figs. S2b and 4b and Eq. (5) of Rubenbauer et al., arXiv:2608.07127v2; data from Zenodo doi:10.5281/zenodo.23976821, CC BY 4.0.*

**Resolution.** Report σ(l, T) from each length's frequencies with effective lengths, and quote a value or range from those.

#### I-2: Thermal expansion coefficient inherits the fit choice (C-03)

α = 13.7 ± 3.0 ×10⁻⁶/K at 257 K uses Δσ = 0.158 GPa from the free-intercept fits. The individual lengths give Δσ = 0.104 to 0.135 GPa and α = 9.6 to 12.0 ×10⁻⁶/K with the same Eq. (4) and silicon term. The supported statement is α of about 1×10⁻⁵/K, with statistical and analysis uncertainties of a few ×10⁻⁶/K. The abstract gives no uncertainty.

## 4. Minor and cosmetic points

- A-02: XRR simulation overstates the fringe contrast; the fit errors are optimistic.
- A-03: Ref. 51 gives Ar:N2 = 36.2:3.8 and 150 nm; this paper gives 34:6 and 142 nm for the "same batch". Which is right cannot be told from here; Tc = 16.3 K may not apply.
- A-04: larger grains as the reason for the higher Tc is untested.
- A-05: 13 K is below the quoted Tc of 16.3 K; normal state and string temperature are unverified, and the cited Ref. 67 does not address it.
- B-07: the single-mode explanation of the supplement is shown only as a 0 to 4 % effect on the long strings.
- C-05: agreement with Ref. 54 at low temperature is empty; the error is about 1000 times the value compared.
- D-03: at 293 K, Q rises from 11 500 to 17 700 between 20 and 90 µm where Eq. (5) predicts about fivefold; at most other temperatures the fit is within the spreads. Show the fit curves on Fig. 4b.
- D-04: Q goes down to about 5 700, not 10 000.
- D-09: surface and bulk losses are candidates, not shown to dominate.
- D-10: thinner films raise Q only if Qintr does not fall with thickness; under surface loss it does.
- E-02: the stress ratio to Al is 1.6 to 2.1 with per-length values, not more than 2 throughout.
- E-05: the 130 mT field retention in Ref. 51 was measured at 2.2 K and about 10⁷ photons, not at the single-photon millikelvin point.
- E-06: Refs. 85 and 86 report disorder- and thickness-driven insulation, not a nitrogen-rich phase.
- E-09: compatibility with soft clamping and tapering is not demonstrated.

## 6. References

Refs. 29, 43, 54, 59, 60 and 73 support their use. Ref. 51 supports its use in part (growth parameters differ; field data taken under other conditions). Refs. 67, 85 and 86 do not support the sentences they are attached to. Ref. 69 (silicon expansivity) could not be opened. The 85 references with a DOI or arXiv id match their records apart from the year of Ref. 54; no retraction or correction notice was reported.

## 7. Methods

The mode-pair determination of E is sound, and the open figure data are a clear strength. The stress extraction (undisclosed intercept, different 70 and 90 µm frequencies in Figs. 2b and S2a) is the main gap; the dilution analysis, with its 293 K misfit not shown, is a smaller one. String temperature under the laser is uncontrolled. Numbers of strings per point are not stated.

## 8. What would settle the open questions

1. Stress per length and temperature with measured effective lengths, replacing the free-intercept value (resolves I-1 and I-2; needs only the data in hand plus SEM lengths).
2. Fit curves and residuals on Fig. 4b, with an added-loss model or higher-mode Q (D-03).
3. A laser-power series at 13 K.
4. The growth parameters and Tc of this film.
5. Qintr against thickness and surface treatment.

No finding is Critical, so there is no minimal set for Critical findings; item 1 resolves the largest one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: stress up to 0.81 GPa at 13 K (45 % rise) | established in part |
| C-02: temperature-independent E = 181 GPa | established |
| C-03: α = 14×10⁻⁶/K near room temperature | established in part |
| D-05: intrinsic Q up to 0.86×10³ | established, as a lower estimate |
| E-08: NbTiN is a promising platform | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film recipe and thickness | 1 | Supported | none | Medium |
| A-02 | Density from XRR | 1 | Partially Supported | Minor | Medium |
| A-03 | Same batch as Ref. 51 | 1 | Contradicted | Minor | Medium |
| A-04 | Cause of the higher Tc | 2 | Unsupported | Minor | Medium |
| A-05 | Normal state at all temperatures | 2 | Unsupported | Minor | Medium |
| B-01 | Room-temperature stress 0.56 GPa | 2 | Contradicted | Major | High |
| B-02 | Meaning as an average over lengths | 2 | Contradicted | Major | High |
| B-03 | High-stress regime | 1 | Supported | none | High |
| B-04 | Stress rises to 0.81 GPa | 2 | Partially Supported | Major | High |
| B-05 | Most of the rise above 140 K | 1 | Supported | none | High |
| B-06 | Cause of the stress rise | 1 | Supported | none | Medium |
| B-07 | Single-mode estimates and the step | 2 | Unsupported | Minor | Medium |
| B-08 | Shorter strings, more stress | 1 | Supported | none | High |
| C-01 | Young's modulus at room temperature | 2 | Supported | none | Medium |
| C-02 | Temperature-independent E = 181 GPa | 2 | Supported | none | Medium |
| C-03 | Thermal expansion coefficient | 2 | Partially Supported | Major | Medium |
| C-04 | Typical metal; comparison with Nb, Ti-Nb | 1 | Supported | none | Low |
| C-05 | Low temperature agreement with Ref. 54 | 2 | Partially Supported | Minor | High |
| C-06 | Silicon term is small | 1 | Supported | none | High |
| D-01 | Quality factor of the example mode | 1 | Supported | none | High |
| D-02 | Linewidth falls with length | 1 | Supported | none | Medium |
| D-03 | Q(l) follows dilution | 2 | Partially Supported | Minor | High |
| D-04 | Range of Q | 1 | Contradicted | Minor | High |
| D-05 | Intrinsic Q up to 0.86e3 | 2 | Supported | none | Medium |
| D-06 | Temperature dependence of intrinsic Q | 2 | Supported | none | Medium |
| D-07 | Effect of length-resolved stress | 1 | Supported | none | High |
| D-08 | Intrinsic Q as lower bound | 1 | Supported | none | Medium |
| D-09 | Likely loss mechanisms | 2 | Unsupported | Minor | Medium |
| D-10 | Thinner films raise Q | 2 | Unsupported | Minor | High |
| E-01 | Consistency with Ref. 54 membranes | 1 | Supported | none | Medium |
| E-02 | Stress and modulus against Al | 1 | Partially Supported | Minor | High |
| E-03 | Below insulating resonators | 1 | Supported | none | Medium |
| E-04 | Room for improvement among superconductors | 1 | Supported | none | High |
| E-05 | Microwave resonators from the same film | 2 | Partially Supported | Minor | High |
| E-06 | Insulating nitrogen-rich phase | 2 | Unsupported | Minor | High |
| E-07 | Stress and modulus against nitrides | 1 | Supported | none | Medium |
| E-08 | Promising platform | 1 | Supported | none | Medium |
| E-09 | Compatibility with clamping designs | 2 | Unsupported | Minor | Medium |
| E-10 | Data availability | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Xu et al., High-Resolution Casimir Force Sensing Across a Superconducting Transition, arXiv (2025) | full_text | confirmed |
| C-002 | M. Müller et al., Magnetic field robust high quality factor NbTiN superconducting microwave resonators, Mater. Quantum. Technol. 2, 015002 (2022) | full_text | confirmed |
| C-003 | S. Strohauer et al., Site-Selective Enhancement of Superconducting Nanowire Single-Photon Detectors via Local Helium Ion Irradiation, Adv. Quantum Technol. 6, 2300139 (2023) | full_text | confirmed |
| C-004 | M. Bückle et al., Universal Length Dependence of Tensile Stress in Nanomechanical String Resonators, Phys. Rev. Applied 15, 034063 (2021) | full_text | confirmed |
| C-005 | Y. S. Klaß et al., Determining Young's modulus via the eigenmode spectrum of a nanomechanical string resonator, Appl. Phys. Lett. 121, 083501 (2022) | full_text | confirmed |
| C-006 | L. G. Villanueva and S. Schmid, Evidence of Surface Loss as Ubiquitous Limiting Damping Mechanism in SiN Micro- and Nanomechanical Resonators, Phys. Rev. Lett. 113, 227201 (2014) | full_text | confirmed |
| C-007 | A. Youssefi et al., Compact superconducting vacuum-gap capacitors with low microwave loss and high mechanical coherence for scalable quantum circuits, Phys. Rev. Applied 23, 064071 (2025) | full_text | confirmed |
| C-008 | M. J. Bereyhi et al., Clamp-Tapering Increases the Quality Factor of Stressed Nanobeams, Nano Lett. 19, 2329 (2019) | full_text | confirmed |
| C-009 | A. Ciers et al., Nanomechanical Crystalline AlN Resonators with High Quality Factors for Quantum Optoelectromechanics, Adv. Mater. 36, 2403155 (2024) | full_text | confirmed |
| C-010 | S. K. Manjeshwar et al., High-Q Trampoline Resonators from Strained Crystalline InGaP for Integrated Free-Space Optomechanics, Nano Lett. 23, 5076 (2023) | full_text | confirmed |
| C-011 | Y. Matsuyama et al., High-Q membrane resonators using ultra-high-stress crystalline TiN films, Appl. Phys. Lett. 127, 222202 (2025) | full_text | confirmed |
| C-012 | M. V. Burdastyh et al., Superconductor–Insulator Transition in NbTiN Films, JETP Lett. 106, 749 (2017) | full_text | confirmed |
| C-013 | A. Mironov and V. Vinokur, Light-induced current in Cooper pair insulators in NbTiN films, Sci. Rep. 15, 41074 (2025) | full_text | confirmed |
| C-014 | K. Rubenbauer et al., data archive for Niobium Titanium Nitride as a High Tensile Stress Material for Nanomechanics, Zenodo (2026) | full_text | confirmed |
| C-015 | C. A. Swenson, Recommended Values for the Thermal Expansivity of Silicon from 0 to 1000 K, J. Phys. Chem. Ref. Data 12, 179 (1983) | metadata | unverified |
| C-016 | T. H. K. Barron and G. K. White, Heat Capacity and Thermal Expansion at Low Temperatures, Springer (1999) | metadata | unverified |
| C-017 | R. Gross and A. Marx, Festkörperphysik, 4th ed., De Gruyter (2022) | metadata | unverified |

## Appendix C: Limits of this review

- Not opened: Ref. 69 (the NIST host is blocked here), the books cited for α values and Eq. (5) (Refs. 70-72), and the other background references, whose records only were checked.
- Refs. 29, 43, 54, 59, 60, 67, 73 and the Table I sources 61, 74, 76 were read as arXiv versions; Ref. 85 as a repository copy. Table I entries for Refs. 62, 66 and 75 were only spot-searched and are not relied on.
- Raw spectra and analysis code are not public; recomputations use the archived plotted values. The 0.55 GPa full-model value was reproduced with this review's own fit.
- SEM lengths, undercut and string temperature could not be checked.
- No search for later versions of this paper beyond arXiv v2, and only one web search for uncited work.
