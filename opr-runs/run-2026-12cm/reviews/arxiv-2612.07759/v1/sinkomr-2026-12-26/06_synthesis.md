# Review of "Effect of Eu(III) complex incorporation on the terahertz dielectric response of PMMA films"

| | |
|---|---|
| Paper | arXiv:2612.07759v1 |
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

The paper reports THz-TDS (0.5–5 THz) of one drop-cast PMMA film at each of 0, 1 and 10 wt% of a Eu(III) complex. The measurements are real differences: the doped films lose several times more per unit optical path below 1 THz, and the reported spectra are largely self-consistent. The interpretation is weaker than stated. The lower refractive index (1.53 → 1.34 → 1.28) and the weaker 3 THz band are both referred to micrometer thicknesses of non-uniform films whose optical paths differ by 3.6 times although each was cast with 0.300 g of solid. Divided by (n−1), which cancels the thickness, the 3 THz absorption is higher, not lower, in the doped films. With one film per composition and no density or solvent data, a change in the PMMA matrix caused by the complex is not isolated.

**In plain language.** The authors shone very high-frequency radio-like waves through thin plastic films with and without a light-emitting additive. The films with the additive do behave differently, especially at the low-frequency end. But some of the reported differences depend on how thick each film was, and that was uncertain in ways the error bars do not cover. Only one film of each kind was made, so the cause is not settled.

## 2. What the paper establishes

- The pristine film's n ≈ 1.53 and α ≈ 13 cm−1 at 1 THz (B-01).
- Both doped films have much higher low-frequency loss than the pristine film; the excess survives normalisation that removes thickness (C-01 in part).
- tan δ curves of the three films are similar from 2 to 4.5 THz (C-03); the α < 10 cm−1 range is as stated (C-04).
- The 3 THz band belongs to the PMMA matrix, since it is in the undoped film (D-05).
- The loss tangent at 0.5 THz rises from about 0.05 to 0.10–0.12 (1 wt%) and 0.16 (10 wt%) (C-02; Table 2 and Fig. 4(b) differ for 1 wt%).
- Over 0.5–2.5 THz the effective exponent falls from 1.33 to 0.79 at 1 wt% (D-01), though the size of the fall depends on the window.
- No single power law fits the 10 wt% data (D-02); β is insensitive to a thickness error (D-03).
- Methods done well: thickness variation was measured and reported with error bands; the reference is taken through the same aperture under N2 purge; a same-route undoped film serves as a control; formulae and table are stated, so most numbers could be recomputed. The refit reproduces β = 1.32 and 0.79, and the plotted transmittance follows from n, κ and d to about 0.003 at 1–4 THz.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Film thickness, film-to-film variation and the lower index (A-01, B-02, B-03)

Every n, κ, α and ε scales with the micrometer thickness. The optical path (n−1)d is 125, 70 and 35 µm for films cast with equal solid mass (Table 1, Fig. 3c; at handbook density 0.300 g over 25 cm² would be about 101 µm thick). So the material in the beam differs strongly between films, for reasons not reported. The δd = 20 µm band describes the spread of thickness readings, not a possible bias at the beam spot. If the thicknesses are right, the index values imply roughly 30–45% voids relative to the pristine film (Lorentz–Lorenz estimate), which a 1 wt% additive would need independent evidence to produce. The index values hold for these three films as measured; "incorporating the complex lowers n" is not isolated from casting variability, porosity, solvent or thickness bias. Resolution: replicate films, mass and area, measured density, an optical thickness cross-check.

#### I-2: The weaker 3 THz band depends on the normalisation (C-06)

α maxima of 61, 54, 48 cm−1 are per geometric thickness, and for 1 wt% the difference is within the Table 2 errors. κ/(n−1) at 3 THz is 0.101, 0.139, 0.132: per unit optical path the doped films absorb more. A dilution of 1 wt% film by voids would predict about 41 cm−1, less than the 54 observed. The band does stand out less in the doped spectra, but that contrast includes the added low-frequency absorption. So a weakening of the matrix vibrational response is not shown.

![kappa and kappa/(n-1) for the three films](figures/kappa_per_phase.png)

*What to look at: the order of the curves near 3 THz reverses when thickness is cancelled. Redrawn by this review from the vector curves of Fig. 3(c),(d) of de Araújo et al., arXiv:2612.07759v1; the right panel is a derived quantity not in the paper.*

#### I-3: "Modifies the PMMA matrix" (D-06, E-01)

The weakening (I-2) and the index drop (I-1) are two of the three observations offered. The third, excess low-frequency loss, is solid but could come from the complex's own absorption, residual solvent or water, or aggregates, with an unchanged matrix. That 1 wt% of complex gives so large an excess argues against simple addition, but does not exclude solvent, aggregates or casting differences. D-06 is Unsupported; the hedged abstract version E-01 stands only as "the doped films differ in more than geometry". Resolution: spectrum of the neat complex, effective-medium comparison, density, FTIR or DSC.

#### I-4: Absorption below 1.5 THz (C-01)

The 10 wt% film absorbs less than the pristine film from 1.10 to 1.70 THz (13.7 against 17.2 cm−1 at 1.25 THz, Fig. 4a), so the increase "below about 1.5 THz" holds for both films only below about 1 THz. Per unit optical path (κ/(n−1)) it would hold throughout, but the paper states it for α and κ. Resolution: narrow the range for 10 wt%, or justify another normalisation.

## 4. Minor and cosmetic points

- At 0.5 THz, Fig. 4(b) gives tan δ = 0.10 for 1 wt% while Table 2 and the abstract give 0.12; Fig. 3(d) gives κ = 0.069 against 0.081 in the table. Regenerate table and figures from one data set.
- Refitting the plotted nα reproduces 1.33 → 0.79, but the pristine exponent is 0.95 for 0.5–1.5 THz and 1.81 for 1.5–2.5 THz, against 0.73–0.83 for 1 wt% in every window tried. The paper calls β effective for its range (p.11); state the range with the numbers, and the spread rather than ±0.01.
- tan δ uncertainties are overstated by about 2.5–3 times because n and κ errors are correlated; repeatability is absent (A-03).
- Neglected echoes may bias κ by up to about 0.01–0.02 at 0.5 THz if not windowed out; window not stated (A-02).
- No noise floor or dynamic range (A-04).
- α above 3.5 THz is not "essentially unchanged" for 10 wt% at 3.8 and 5 THz (C-05).
- D-04: literature exponents could not be checked.
- Cosmetic: 10 wt% transmittance reaches 0.53, not "above 0.55" (B-06); the pristine/1 wt% crossing is at 1.9 THz, not 1.5 (B-07); 1 wt% dispersion is 0.052 (B-05).

## 6. References

[11], [13], [18] support their use (C-001, C-002, C-003). [36] supports it in part, since the window used is not stated (C-010); [19] and [27] in part, from abstracts only (C-004, C-005). [14] and [15] (abstracts only) and [16] and [17] (not reached) could not be assessed (C-006 to C-009). All reference records match except a year difference for [37].

## 7. Methods

Sound: N2-purged transmission with same-aperture reference, averaging, correct single-pass formulae, reported thickness scatter, same-route control film. Gaps: one film per composition; no density, solvent or structural data; no independent thickness check; thickness-only uncertainty; window not stated; table and figures disagree at 0.5 THz; no data availability statement.

## 8. What would settle the open questions

1. Several films per composition with mass, area and density (I-1, I-2, I-3).
2. Thickness at the beam spot by profilometry or echo delay (I-1).
3. Neat-complex spectrum and effective-medium comparison; TGA/FTIR for solvent and water (I-3).
4. A stated frequency range, or normalisation, for the absorption increase (I-4).
5. One processing chain for Table 2 and Figs. 3–4 with the window stated; β over several fit windows.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: pristine n and α at 1 THz | established |
| B-02: complex lowers n to 1.34 and 1.28 | established in part |
| B-03: changes well beyond measurement uncertainty | established in part |
| C-01: more absorption below 1.5 THz | established in part |
| C-02: tan δ 0.05 → 0.12, 0.16 | established |
| C-06: 3 THz band weaker | established in part |
| D-01: β 1.33 → 0.79 | established |
| E-01: complex modifies the matrix | established in part |
| E-02: THz losses of these films quantified | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thickness and its uncertainty | 1 | Partially Supported | Major | Medium |
| A-02 | Single-pass extraction | 1 | Partially Supported | Minor | Medium |
| A-03 | Uncertainty propagation | 1 | Partially Supported | Minor | High |
| A-04 | Signal-to-noise over the band | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Pristine film constants | 1 | Supported |  | Medium |
| B-02 | Index of the doped films | 2 | Partially Supported | Major | Medium |
| B-03 | Changes exceed measurement uncertainty | 2 | Partially Supported | Major | Medium |
| B-04 | Pristine α at the low end of literature | 1 | Contradicted | Minor | Medium |
| B-05 | Dispersion of doped films | 1 | Partially Supported | Cosmetic | High |
| B-06 | Raw transmittance, 10 wt% | 1 | Contradicted | Cosmetic | High |
| B-07 | Transmittance order above 1.5 THz | 1 | Partially Supported | Cosmetic | High |
| C-01 | Absorption raised below 1.5 THz | 2 | Partially Supported | Major | High |
| C-02 | Loss tangent at 0.5 THz | 2 | Supported |  | Medium |
| C-03 | Similar losses above 2 THz | 1 | Supported |  | High |
| C-04 | 10 cm−1 criterion | 1 | Supported |  | High |
| C-05 | Losses above 3.5 THz unchanged | 1 | Partially Supported | Minor | High |
| C-06 | Band weakened | 2 | Partially Supported | Major | Medium |
| D-01 | Effective exponent lowered | 2 | Supported |  | Medium |
| D-02 | No single power law at 10 wt% | 1 | Supported |  | High |
| D-03 | β insensitive to thickness | 1 | Supported |  | High |
| D-04 | Literature exponents | 1 | Cannot Evaluate | Minor | Low |
| D-05 | Band is a matrix vibration | 1 | Supported |  | Medium |
| D-06 | Vibrational response of the matrix modified | 2 | Unsupported | Major | Medium |
| E-01 | Matrix modification during film formation | 2 | Partially Supported | Major | Medium |
| E-02 | Losses quantified | 1 | Supported |  | Medium |
| E-03 | Novelty | 1 | Supported |  | Low |
| E-04 | Proposed coordination | 1 | Supported |  | High |
| E-05 | Dopant effects reported for BNNT | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Canisares et al., Multifunctional Luminescent Solar Concentrator Integrating Optical Thermometry Based on PMMA/EuIII-Complex Films for Smart Windows, ACS Applied Materials & Interfaces 18, 39001 (2026) | full_text | confirmed |
| C-002 | W. Zhao et al., The Coordination and Luminescence of the Eu(III) Complexes with the Polymers (PMMA, PVP), Polymers 10, 508 (2018) | full_text | confirmed |
| C-003 | S. N. Taraskin et al., Universal Features of Terahertz Absorption in Disordered Materials, Physical Review Letters 97, 055504 (2006) | full_text | confirmed |
| C-004 | Y. Hashimoto, T. Mori, S. Kojima, Broadband terahertz time-domain spectroscopy and low-frequency Raman scattering of glassy polymers: Boson peak of PMMA, Mol. Cryst. Liq. Cryst. 629, 258 (2016) | abstract | confirmed |
| C-005 | M. Zhai et al., Terahertz time-domain spectroscopy of boron nitride nanotube-reinforced PMMA composites, Polymer Testing 147, 108812 (2025) | abstract | confirmed |
| C-006 | C. H. Brodie et al., Comprehensive study of 3D printing materials over the terahertz regime, Optical Materials Express 12, 3379 (2022) | abstract | unverified |
| C-007 | M. Naftaly, R. E. Miles, Terahertz Time-Domain Spectroscopy for Material Characterization, Proc. IEEE 95, 1658 (2007) | abstract | unverified |
| C-008 | M. Zhai, A. Locquet, D. S. Citrin, Terahertz Dielectric Characterization of Low-Loss Thermoplastics for 6G Applications, Int. J. Wireless Inf. Networks 29, 269 (2022) | none | unverified |
| C-009 | U. Strom et al., Disorder-induced far infrared absorption in amorphous materials, Solid State Communications 15, 1871 (1974) | metadata | unverified |
| C-010 | E. Marulanda et al., Windowing in Terahertz Time-Domain Spectroscopy: Resolving Resonances in Thin-Film Samples, J. Infrared Millim. Terahertz Waves 46, 75 (2025) | full_text | confirmed |
| C-011 | J. Neu, C. A. Schmuttenmaer, Tutorial: An introduction to terahertz time domain spectroscopy (THz-TDS), J. Appl. Phys. 124, 231101 (2018) | metadata | unverified |

## Appendix C: Limits of this review

- [16] and [17] were not reached; [14], [15], [19], [27] were read as abstracts only (publisher refusals or script checks; HAL host blocked in this session; no arXiv copies). [27] is listed as open access, but the publisher refused this run. B-04 rests on the paper's own transcription of [16]. [12] was not opened; no verdict rests on it.
- Curve values were read from the vector paths of Figs. 3 and 4; raw time traces were not available, so echo, windowing and noise effects could not be tested.
- The PMMA density (about 1.19 g/cm³) is a recalled handbook value; film areas are unknown, so the mass argument shows non-uniformity or unequal coverage, not which thickness is wrong.
- The novelty check was one web search.
- No supplementary material exists.
