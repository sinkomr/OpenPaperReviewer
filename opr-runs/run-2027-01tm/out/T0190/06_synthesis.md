# Review of "Second harmonic generation and third harmonic generation in topological insulator-based van der Waals metamaterials"

| | |
|---|---|
| Paper | arXiv:2604.27864, v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports second (SHG) and third (THG) harmonic generation from Bi2Se3-based films in split-ring resonator arrays pumped by a 3.2 THz quantum cascade laser. A third-harmonic line near 9.66 THz from a transferred Bi2Se3 film in a single-split ring is reasonably shown: two devices, absent with crossed polarization. The second harmonic and third harmonic from the two heterostructures are not established, and neither is the assignment of odd and even orders to bulk and surface states. The most important reason is Fig. 5: the marked features are at or barely above the noise, one "SHG" feature is not at twice the pump frequency, and no control or polarization test was shown for them.

**In plain language.** The authors shine intense far-infrared light on very thin films and look for light at two and three times the frequency. The tripled light is seen fairly convincingly in one type of device. The doubled light, and the explanation of which part of the material makes which, are not yet demonstrated.

## 2. What the paper establishes

- **THG from the Bi2Se3 single-split-ring devices (C-01)**: peaks near 9.65-9.68 THz in two separately fabricated devices, about twice the largest noise excursion, not seen with crossed polarization.
- The resonator arrays have a polarization-dependent resonance (B-02), and the heterostructure single-split-ring spectra show no harmonics (F-03).
- The quoted third-harmonic efficiency is comparable with the authors' earlier graphene result (C-07), and the reported SHG-above-THG ordering does differ from earlier work (F-09).
- The device concept, the fabrication recipes, the growth recipe and the simulation parameters are described in useful detail; H1 and H2 were characterized by Raman, AFM and magnetotransport.

## 3. Main problems

### 3.1 Critical

#### I-1: Even- and odd-order output from the heterostructures is not demonstrated (F-01, F-02, F-04, F-05, F-06, F-08)

In Fig. 5 the H1 "SHG" feature (6.42 THz) is at twice the pump frequency but only about 1.5 times the largest other spike (about twice the nearby noise). The H2 "SHG" feature is at 6.58 THz, while twice the measured 3.22 THz pump is 6.44 THz and the trace's own "THG" mark would imply 6.50 THz; the spectral resolution is about 0.03 THz. The H2 "THG" feature is smaller than several noise excursions; the H1 one stands out among its neighbours but not in the whole trace. There is one trace per device, no bare-resonator control and no polarization test. The power-law support does not help: the fitted quadratic coefficient is 0.10 ± 0.36, the quoted ratio A/B = 1.25 ± 0.37 should be about 1.3 ± 4.6 and has units, and the signal is broadband and spans only 1.8-2.5 W (SI S11). The abstract's 6.4 THz output and the "very similar origin" of the third harmonics rest on these. Repeated spectra with controls and a line-resolved power series would settle it.

![Fig. 5 with the expected harmonic positions and the noise level marked](figures/fig5_overlay.png)

*Blue arrows: 2 × 3.22 and 3 × 3.22 THz. Dashed line: roughly the largest unlabelled excursion in each DSRR trace. Note H2's "SHG" to the right of the arrow. From Fig. 5 of Di Gaspare et al., arXiv:2604.27864v1; top schematics cropped, arrows and dashed lines added; reproduced for comment.*

#### I-2: Bulk and surface origins are assigned without a measurement that separates them (G-01, G-02, G-03, G-05, E-04, E-05)

No thickness series, trivial-film control, gating or azimuthal test is reported. The SI calls the H1 carriers probably trivial, yet H1 gives the larger SHG and THG efficiencies; H1 and H2 have the same SHG/THG ratio (1.30, 1.32), so no extra "bulk" share shows in H1. The H1/H2 topology assignment itself rests on Landau-fan intercepts (0 ± 0.3 and 0.6 ± 0.2) about 1.7 standard deviations apart. Section 2.3 models THG as purely surface-driven while the conclusion ties it to bulk-dominated response. No like-for-like film tests whether the buffer improves the surface state. Earlier work used an In-doped trivial film and thickness dependence for this attribution [C-001].

### 3.2 Major

#### I-3: The simulations do not support the stated field enhancement or agree with each other (B-04, B-05, B-07)

Two simulations of the film-loaded ring (Figs. 1a, 1h) differ grossly; Fig. 1h does not match the measured spectra closely. SI Fig. S3 shows the film removing the enhancement peak (about 19 to about 9), against "slightly affected". The double-ring gap amplification peaks near 13 (SI S5c) and the maps reach 40-60, not 100 (100 would be the intensity ratio for a field ratio of ten). A single consistent, converged parameter set is needed.

#### I-4: Conversion efficiency and χ3 are not traceable (C-03, F-11)

No calibration chain, filter curve or uncertainty budget links the spectra to (1.3 ± 0.3) × 10⁻⁵. The χ3 values use E0 = 8.7 × 10⁴ V/m, which matches the 2.5 W source output on a 0.4 mm spot, while figures and SI use 0.7 mm; at fixed efficiency χ3 would then be about three times larger. Table 2 does not recompute for two of three samples (F-10). An effective value of order 10⁻⁹ to 10⁻⁸ m²/V² for sample A is the most that follows.

#### I-5: Prior work is misstated (A-01, A-02)

The abstract says no experimental results exist on distinguishing TI harmonic generation, and the introduction says SHG is not allowed in the Bi2Se3 sample because Dirac and bulk carriers interact. THz SHG from Bi2Se3 surface states has been reported, in a paper cited here [C-001], and surface-state harmonics in BiSbTeSe2 [C-004].

#### I-6: The frequency range claimed is wider than shown (G-06)

One pump line and one established harmonic do not show generation across 5-12 THz.

## 4. Minor and cosmetic points

- A-03: Reference 39 says the reverse: twin domains suppress SHG as their populations approach equality; unequal populations are what permit it.
- A-04: The symmetry requirement is sound, but reference 39 is an experiment reporting SHG, not a theoretical prediction.
- A-05: The next sentence of the paper says the surface state of this sample is strongly affected by trivial surface carriers and bulk conductivity; a null SHG result cannot show isolation.
- B-01: The Raman modes survive processing, but no pre-processing spectrum or linewidth comparison is shown, and transport or surface quality is not tested.
- B-03: A weaker, blue-shifted feature is visible, but the marked shift is about 0.1 THz and the dip depth falls by much more than 22% by eye; no definition is given.
- B-06: The plotted gap-average amplification is at most about 10 and about 7 at 3.25 THz; only local colour-map values exceed ten. A field ratio is also compared with an absorption.
- B-08: No H1 transmission data are shown.
- B-09: The colour scale is 0 to 15 on sapphire against 0 to about 45 on SiO2.
- C-02: The plotted peaks are at 9.65 to 9.68 THz, matching 3 × 3.22 THz, not 9.75 THz.
- C-04: Fig. 2c noise excursions are about half the peak height, about 0.7 × 10^-5 on the quoted scale, so the margin is about a factor of two.
- C-05: The third-harmonic band is shown; no spectrum at the second harmonic is shown for this sample.
- C-06: The spectrum around 6.4 THz for sample A is not shown.
- D-01: The preprint of reference 58 gives picosecond-scale population dynamics but no 3.5 ps cooling time was found; reference 40 computes about 0.3 ps for surface carriers.
- D-02: The analytical third-harmonic efficiency (3.3 × 10⁻⁵) is mostly a background and equals 2.5 × 10⁻⁵ at zero pump field; the numerical model does not share this.
- D-03: The numerical curve agrees in order of magnitude; with an uncalibrated experimental value and uncertain inputs this does not establish improved accuracy.
- D-04: The Fig. 3 caption, its power axis and the SI use a 0.7 mm spot.
- D-05: EF is 290 meV against kBTe of about 36 meV, so the stated regime is reversed; Eq. S8 itself has the degenerate (EF much larger than kBTe) form.
- E-01: No resistance-temperature data are shown.
- E-02: No non-linearity is visible at the plotted scale and no residual or multi-carrier fit is given.
- E-03: The density follows only for a two-fold degenerate band; for the spin-nondegenerate surface state assigned to H2 it is half, 1.1e12 cm⁻².
- F-07: The cubic fit for sample A (fixed exponent, 1.8-2.5 W, a step the fit misses) does not fix the order; the third harmonic there rests on frequency and polarization.
- F-10: With the stated inputs only H2 reproduces; H1 gives 8.2e-9 instead of 9.2e-9 and sample A 5.7e-9 instead of 3.3e-9 m²/V².
- F-12: The cited measurement (reference 19) is 1e-14 (m/V)² for a mid-infrared coupled quantum well at 10.7 µm, not 7e-16 for a THz QCL; 1e-9/7e-16 is also about six orders.
- G-04: No measurement ties the signal to a phonon; the sentence is a hedged suggestion resting on an unestablished SHG excess.
- Not judged (missing data): B-08, C-06, D-01, E-01, E-02.
- The plotted sapphire k is about 100 times the value implied by the plotted absorption (methods topic 4).
- Figure and section numbers repeat in the SI (two Fig. S5, two S8); the SI section cited for the Ta filter (S10) shows something else. Fig. 5 panels are labelled a, b but captioned c, d.
- Reference 5 is dated 2023 (record: 2018); reference 39 is listed again as 42.
- The author list differs between the PDF, the SI title block and the arXiv listing.

## 6. References

- [39] Stensberg: supports prior SHG/THG in Bi2Se3 and SHG below THG; it says the reverse of the paper's twin-domain sentence and is experimental, not a prediction.
- [40] Tielrooij: supports THG and surface-to-bulk cooling; not the SHG-suppression mechanism.
- [27] Di Gaspare: supports the efficiency comparison; includes a bare-resonator control the present paper lacks. Its "~22%" and "0.20 THz" loading values for graphene are identical to those given here for Bi2Se3 (B-03).
- [19] Sirtori: does not support the 7 × 10⁻¹⁶ QCL value.
- [43] Niesler: concerns metal split rings, not topological insulators.
- [44] Bai: surface-state even harmonics in BiSbTeSe2 (abstract only).
- [58] Sobota: 3.5 ps not found in the preprint.
- SI [15] Chudpooti: includes sapphire only up to 6.5 THz (abstract).

## 7. Methods

Sound in part: two devices and a polarization null for sample A; growth and characterization described. Gaps: no film-free control or detection criterion for harmonics; uncalibrated efficiency chain; broadband narrow-range power dependence; inconsistent simulations; data only on request.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-3):

1. Repeated, averaged spectra for H1 and H2 DSRRs with stated rms noise, crossed polarization, and bare DSRRs on the same substrate.
2. Power dependence of the 6.44 and 9.66 THz lines with free exponents over as wide a range as possible.
3. An In-doped (trivial) film and a Bi2Se3 thickness series in the same resonator and geometry.

Then: calibrated efficiency with raw data, filter curve, spot profile and per-sample χ3 inputs; one consistent converged set of simulations; higher-field or gated SdH with temperature dependence.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: THG from Bi2Se3 SSRR, polarization dependent | established |
| C-03: CE (1.3 ± 0.3) × 10⁻⁵ | established in part |
| F-01: SHG in H1 and H2 | not established |
| F-02: THG in H1 and H2 | not established |
| F-04: up-conversion at 6.4 and 9.7 THz | established in part |
| G-01: bulk and surface origins | not established |
| G-03: quality and surface states give strong response | not established |
| F-11: χ3 of graphene order | established in part |
| B-07: two orders of field enhancement | established in part |
| G-06: pathway for 5-12 THz | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No prior experiments | 2 | Contradicted | Major | High |
| A-02 | SHG not allowed in Bi2Se3 | 2 | Contradicted | Major | High |
| A-03 | Twin-domain picture | 1 | Contradicted | Minor | High |
| A-04 | Predicted requirement | 1 | Partially Supported | Cosmetic | High |
| A-05 | Surface-bulk isolation | 2 | Contradicted | Minor | High |
| A-06 | TI band structure | 1 | Supported |  | Medium |
| A-07 | Graphene odd harmonics | 1 | Supported |  | Medium |
| B-01 | Quality after transfer | 1 | Partially Supported | Minor | Medium |
| B-02 | Polarization sensitivity | 1 | Supported |  | High |
| B-03 | Loaded resonance shift | 1 | Partially Supported | Minor | Medium |
| B-04 | Simulation matches data | 2 | Contradicted | Major | High |
| B-05 | Film barely changes enhancement | 2 | Contradicted | Major | High |
| B-06 | SSRR amplification size | 2 | Contradicted | Minor | Medium |
| B-07 | DSRR enhancement of two orders | 2 | Partially Supported | Major | High |
| B-08 | H1 transmission | 1 | Cannot Evaluate | Minor | High |
| B-09 | SSRR on sapphire | 1 | Contradicted | Minor | Medium |
| C-01 | THG peak and polarization | 2 | Supported |  | Medium |
| C-02 | Third-harmonic frequency | 1 | Partially Supported | Minor | High |
| C-03 | Conversion efficiency | 2 | Partially Supported | Major | Medium |
| C-04 | Noise floor | 1 | Partially Supported | Minor | Medium |
| C-05 | Crossed polarization | 1 | Partially Supported | Minor | High |
| C-06 | SHG null in Bi2Se3 | 1 | Cannot Evaluate | Minor | High |
| C-07 | Comparison with graphene | 1 | Supported |  | High |
| D-01 | Cooling time input | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | Analytical CE | 2 | Contradicted | Minor | High |
| D-03 | Numerical CE agrees | 2 | Partially Supported | Minor | Medium |
| D-04 | Spot size | 1 | Contradicted | Minor | High |
| D-05 | Doping regime | 1 | Contradicted | Minor | High |
| E-01 | R(T) | 1 | Cannot Evaluate | Minor | High |
| E-02 | Hall non-linearity | 1 | Cannot Evaluate | Minor | Medium |
| E-03 | SdH density | 1 | Partially Supported | Minor | High |
| E-04 | Topological assignment | 2 | Unsupported | Major | Medium |
| E-05 | Buffer layer improves surface state | 2 | Unsupported | Major | Medium |
| F-01 | Second harmonic in H1 and H2 | 2 | Unsupported | Critical | Medium |
| F-02 | Third harmonic in H1 and H2 | 2 | Unsupported | Critical | Medium |
| F-03 | No harmonics in H SSRRs | 1 | Supported |  | Medium |
| F-04 | Up-conversion at 6.4 and 9.7 THz | 2 | Partially Supported | Major | Medium |
| F-05 | Quadratic term in power fit | 2 | Unsupported | Major | High |
| F-06 | A/B ratio | 2 | Contradicted | Major | High |
| F-07 | Cubic law for sample A | 2 | Unsupported | Minor | Medium |
| F-08 | Common origin of THG | 2 | Unsupported | Major | Medium |
| F-09 | Contrast with other reports | 1 | Supported |  | Medium |
| F-10 | Table 2 recomputation | 2 | Contradicted | Minor | High |
| F-11 | χ3 comparable to graphene | 3 | Partially Supported | Major | Medium |
| F-12 | Seven orders above QCLs | 1 | Contradicted | Minor | Medium |
| G-01 | Bulk and surface origin | 3 | Unsupported | Critical | High |
| G-02 | Stronger bulk share in H1 | 2 | Unsupported | Major | High |
| G-03 | Quality and surface origin | 3 | Unsupported | Critical | High |
| G-04 | Phonon-assisted SHG | 2 | Unsupported | Minor | Medium |
| G-05 | Bulk-dominated THG | 2 | Unsupported | Major | Medium |
| G-06 | Pathway across 5-12 THz | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Stensberg et al. 2024 | full_text (preprint) | confirmed |
| C-002 | Tielrooij et al. 2022 | full_text (preprint) | confirmed |
| C-003 | Di Gaspare et al. 2024 | full_text | confirmed |
| C-004 | Bai et al. 2021 | abstract | confirmed |
| C-005 | Niesler et al. 2011 | abstract | confirmed |
| C-006 | Sirtori et al. 1992 | abstract | confirmed |
| C-007 | Chudpooti et al. 2021 | abstract | confirmed |
| C-010 | Sobota et al. 2014 | full_text (preprint) | confirmed |
| C-011 | Pogna et al. publisher correction | metadata | unverified |
| C-008 | Hafez et al. 2018 (reference 14) | metadata | unverified |
| C-009 | Pistore et al. 2023 (reference 30) | metadata | unverified |
| C-012 | Wang and Law 2021 (reference 64) | metadata | unverified |
| C-013 | Hasan and Moore 2011 (reference 2) | metadata | unverified |
| C-014 | Qi and Zhang 2011 (reference 28) | metadata | unverified |

## Appendix C: Limits of this review

- References 39, 40 and 58 were read as preprints; 19, 43, 44 and SI 15 as abstracts only; references 14 (χ3 relation and graphene value), 30 (film parameters), 64, 2 and 28 were checked as records only and not read; F-11 and A-06 say so or rest on standard knowledge. Some repository hosts were refused by the network policy.
- Fig. 5 values come from the embedded raster; no raw spectra were available, so noise statistics are estimates.
- Background references were record-checked only where listed in Phase 1.
- No SI transmission curve for the Ta filter and no resistance-temperature data were available.
- Novelty of the QCL-plus-split-ring approach for topological insulators was not searched.
