# Review of "Magneto-optical diffraction as a reciprocal-space probe of skyrmion-lattice ordering"

| | |
|---|---|
| Paper | arXiv:2612.30530, v1 (with Supplementary Information) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes reading the order of a skyrmion lattice from the angular structure of its visible-light diffraction ring. Diffraction from skyrmion lattices is shown, one selected state has a clear sixfold modulation, and lithographic dot arrays show sixfold spots that sharpen with order. The quantitative claims go further than the evidence. The main reason is that ring harmonics measure the net orientation of everything in the 1 mm spot, while the order parameter they are calibrated to is a local, per-skyrmion average; for a film of many randomly oriented grains the harmonics shrink with grain number and scatter, whatever the local order. Consistent with this, the diffraction maps agree only moderately (C6+C12, r about 0.5) or weakly (F6, r about 0.25) with the Kerr map in this review's readout of the figures, and the correlation coefficients the text places in the supplement are not there.

**In plain language.** Tiny magnetic whirls in a thin film can pack like marbles, more or less neatly. The authors shine a laser on them and judge the neatness from the ring of scattered light. That works when most of the whirls line up the same way. The paper has not shown that it measures neatness reliably when they form many differently turned patches.

## 2. What the paper establishes

- The film behaves as a perpendicular-anisotropy film with temperature-dependent loops, and the protocol produces imaged lattices with varying order (A-01, B-04).
- A diffraction ring of magnetic origin is reported to vanish at saturation, and its radius gives the period by standard diffraction physics (B-01, B-05).
- One state at -30 µT and 43 °C has a clear sixfold modulation (B-06).
- Visible-light diffraction from a micrometre-scale skyrmion lattice is demonstrated, and this review found no earlier report of it (E-01).
- Masking the beam-stop sector instead of interpolating across it is a sound processing choice, and lithographic references of controlled order are a sensible calibration idea (Topics 1 and 3).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Ring harmonics measure net orientation, not local order (C-01, C-02, B-09)

The order parameter ⟨|ψ6|⟩ averages a modulus, one skyrmion at a time (S2). The harmonic C_n is the modulus of a sum over the whole spot. For N_g grains with random orientations every harmonic falls to a random residual of rms about 1/√N_g of one grain's: for assumed grain diameters of 20, 50 and 200 µm in a 1 mm spot, 0.02, 0.05 and 0.2. This is a kinematic, incoherent-sum estimate; grain sizes are not given, and at fixed grain number the residual still grows with local order, with large scatter. Sixfold multiples shrink too. F6, a power ratio, survives a common reduction only while the residual stands above noise and illumination terms, so the statement that it reports hexagonal order when the lattice is split into several orientations holds for a few grains and is not shown for many (C-02). Cooled liquids can form randomly oriented crystallites with no global orientational order [C-002].

It also limits the topology claim (B-09): the measurement detects sixfold angular modulation, which the paper's own lithographic (topologically trivial) dot arrays produce and which a disordered or many-grain skyrmion state would show only weakly. In the maps, F6 is 0.17 ± 0.04 in the Kerr-identified stripe region and 0.20 ± 0.05 in the lattice region, and C6+C12 0.10 ± 0.03 and 0.14 ± 0.03 (spread over map points): the means differ but single states overlap. What would resolve it: grain statistics over the spot, or references with equal local order and different grain sizes.

#### I-2: Agreement with Kerr microscopy is moderate to weak, and the stated statistics are missing (D-05, D-06, D-07)

Page 11 says the correlation coefficients and absolute agreement are in the Supplementary Information. They are not (D-05). Reading the colour values of Figs. 2 and 4 on about 620 points gives a correlation with the Kerr map of 0.25 for F6 and 0.48 for C6+C12; a field shift within ±5 µT raises the best values to 0.32 and 0.56. Averaged profiles agree better for C6+C12 (0.63 in field, 0.75 in temperature). The calibrated estimates from F6 and C6+C12 have RMS differences of 0.06 and 0.11 from the Kerr values, whose own standard deviation is 0.05, so they do not replace segmentation point by point (D-06). What would resolve it: the coefficients, repeat maps and same-area measurements.

![Kerr order map and diffraction F6 map](figures/fig2_kerr_vs_F6.png)

*Compare the two lobes of panel (a) with the patchy panel (b). Fig. 2 of Zázvorka and Veis, arXiv:2612.30530v1; rendered from the PDF page and cropped to the figure.*

#### I-3: The calibration is not documented and its low end is at the noise floor (D-02, D-04, D-08, D-09)

Only two fitted equations are given. There are no calibration points, fit quality or uncertainties (D-02). From the paper's numbers, the random F6 baseline of 0.18 maps to an order of 0.52, and the lowest reference (0.54) corresponds to C6+C12 = 0.075, below the typical value (0.097) read in the stripe region (D-09). The references are etched Pt/Co/Ta dots, whose signal level and noise differ from magnetic domains; the claim that this does not matter is untested (D-04). The F6 estimate has the right mean for this sample but barely follows its variation (D-08). What would resolve it: the calibration plot with repeats, floor and matched signal level.

#### I-4: Twelvefold and multigrain reading (C-05, C-06)

No twelvefold ring or grain map is shown (C-06). The text infers from the C6 and C6+C12 maps that the positive-field side has the more pronounced twelvefold component and is the more multigrain one. In the difference of Figs. 4b and 4a, C12 is larger on the positive side only at the few highest points (0.107 against 0.084 at the single highest, nearly equal over the highest ten), and its mean over the lobe is smaller there (0.056) than at negative field (0.065) (C-05). What would resolve it: a C12 map with its floor and Kerr grain orientations.

#### I-5: Amplitude normalization (C-03)

Fig. 3a gives C6 about 0.54 and C12 about 0.14 at -30 µT, 43 °C; Figs. 4a and 4b read about 0.10 and 0.07 there, so no single rescaling connects them. No rescaling is stated, and ratio normalization does not remove noise bias, so the claim of direct comparability across conditions and samples is not established (C-03).

#### I-6: Lensless and single-frame operation as demonstrated (A-04, E-02)

A far-field ring needs no objective in principle. The paper does not state wavelength, distance or whether a lens was used. Assuming a 3.45 µm pixel and 450-700 nm light, and taking the paper's 200 px for a 12 µm period, a bare sensor would sit 1-2 cm away, where the 1 mm spot is as wide as the 0.7 mm ring radius, so a lens or another pixel scale is likely (inference, sensitive to the pixel assumption) (A-04). The analysis also needs a saturated background frame and a series-based mask, and the per-frame order estimate is not validated (E-02).

## 4. Minor and cosmetic points

- The paper gives "about 45 °C" as the upper temperature; maps reach 50 °C (A-03).
- The state at -30 µT, 43 °C reads F6 about 0.17 in Fig. 2b, not a high-F6 point (B-07).
- Fig. 3b has C1, C9 and C10 of 0.45-0.58, so "only a twofold modulation" and "featureless" do not describe it (B-08).
- The calibration of 200 px to 12 µm has no data or uncertainty (B-02).
- References shown span 0.54-0.90, not 0.97 (D-01).
- The lattice is liquid-like; an emerging hexatic is not shown (B-03).
- C6 map maxima: one highest spot at negative field, but positive values are as high on average (C-04).
- High F6 also occurs outside the range named (C-08).
- Attribution of the polarity preference to history is untested (C-07); persistence of one lattice across temperature is not shown (C-09).
- No correlation data support choosing C6+C12 as the best metric (D-03).
- Cooling-condensation citations show thermal generation by other protocols (A-02).
- Better performance on ordered multigrain lattices is extrapolated (D-10); monitoring and screening uses are not demonstrated (E-03).
- Cosmetic: the beam-stop shadow is on the left of Fig. 1b, not the right (B-10). The first calibration equation is labelled C6 but uses C6+C12.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

[9], [14] and [31] support their use, [9] in part for the hexatic wording. [30] supports lensless magneto-optical recording by phase retrieval, not the skyrmion uses. [20] is Kerr spectroscopy and does not show Kerr-microscopy imaging of lattices; [9], cited with it, does. [32]-[34] support thermally assisted nucleation in part. [23], [24] support state-dependent diffracted signals in part (abstracts). [35] could not be judged: only its abstract, on a stripe-energy model, was read. [11] has a publisher correction on record (doi:10.1038/s41565-020-00774-3).

## 7. Methods

Sound: masked harmonic projection, reference lattices as a concept, disclosure of the preparation difference from [9]. Gaps: no noise floor or repeats; no calibration data; optical geometry incomplete; data on request and no code; separate preparations for the two instruments.

## 8. What would settle the open questions

1. Scatter plot of diffraction metrics against Kerr ⟨|ψ6|⟩ on the same area and preparation, with repeats and coefficients.
2. References with equal local order and different grain sizes or orientations.
3. Calibration points, residuals and the isotropic noise floor, at signal levels matched to the magnetic sample.
4. A C12 map with floor, and grain-orientation maps at both polarities.
5. Wavelength, distance, lens use, and one lensless frame.

Items 1 to 3 would resolve most of the Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: lensless collection | established in part |
| B-05: period from ring radius | established |
| C-01: angular order from harmonics | established in part |
| B-09: distinguishes lattice from non-topological state | established in part |
| C-06: separates sixfold and twelvefold of multigrain lattice | established in part |
| D-02: calibration across the order range | established in part |
| D-07: validation against Kerr microscopy | established in part |
| E-02: single-frame order readout | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | perpendicular anisotropy and no remanence | 1 | Supported | none | High |
| A-02 | topological charge condenses on cooling | 1 | Partially Supported | Minor | Medium |
| A-03 | accessible temperature range | 1 | Contradicted | Minor | High |
| A-04 | collection by a bare sensor | 2 | Partially Supported | Major | Medium |
| B-01 | ring vanishes at saturation | 1 | Supported | none | Medium |
| B-02 | pixel-to-length calibration | 1 | Unsupported | Minor | Medium |
| B-03 | lattice state is a liquid with emerging hexatic order | 2 | Partially Supported | Minor | High |
| B-04 | lattices with different degrees of order | 1 | Supported | none | High |
| B-05 | periodicity from ring radius | 1 | Supported | none | Medium |
| B-06 | sixfold signature in the ordered state | 2 | Supported | none | High |
| B-07 | compared state is from the high-F6 region | 1 | Contradicted | Minor | Medium |
| B-08 | zero-field state shows only twofold modulation | 1 | Contradicted | Minor | High |
| B-09 | separates lattice from non-topological domain state | 2 | Partially Supported | Major | High |
| B-10 | position of the beam-stop shadow | 1 | Contradicted | Cosmetic | High |
| C-01 | angular order from harmonic content | 2 | Partially Supported | Major | High |
| C-02 | F6 is insensitive to grain splitting | 2 | Partially Supported | Major | Medium |
| C-03 | coefficients comparable across conditions and samples | 1 | Partially Supported | Major | Medium |
| C-04 | maxima at one and at both polarities | 1 | Partially Supported | Minor | Medium |
| C-05 | twelvefold favoured at positive polarity | 2 | Unsupported | Major | Medium |
| C-06 | separation of sixfold and twelvefold symmetry | 2 | Partially Supported | Major | Medium |
| C-07 | polarity preference from magnetic history | 2 | Unsupported | Minor | High |
| C-08 | location of high F6 | 1 | Partially Supported | Minor | High |
| C-09 | prepared lattice persists across temperatures | 1 | Unsupported | Minor | Medium |
| D-01 | span of the reference lattices | 1 | Partially Supported | Minor | High |
| D-02 | calibration across the order range | 2 | Partially Supported | Major | High |
| D-03 | best metric is C6+C12 | 2 | Unsupported | Minor | High |
| D-04 | reference material does not matter | 2 | Unsupported | Major | High |
| D-05 | coefficients reported in the supplement | 1 | Contradicted | Major | High |
| D-06 | diffraction can replace segmentation | 2 | Unsupported | Major | High |
| D-07 | validation against Kerr microscopy | 2 | Partially Supported | Major | Medium |
| D-08 | F6 gives absolute order | 2 | Unsupported | Major | High |
| D-09 | sensitivity floor | 2 | Partially Supported | Major | Medium |
| D-10 | performance on better ordered lattices | 2 | Unsupported | Minor | High |
| E-01 | visible-light version of reciprocal-space lattice readout | 2 | Supported | none | Medium |
| E-02 | single-frame estimate without segmentation | 2 | Partially Supported | Major | High |
| E-03 | suitability for monitoring and screening | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zázvorka et al., Skyrmion Lattice Phases in Thin Film Multilayer, Adv. Funct. Mater. 30 (2020) (doi:10.1002/adfm.202004037) | full_text | confirmed |
| C-002 | Garanin, Chudnovsky, Polyhexatic and polycrystalline states of skyrmion lattices, Phys. Rev. B 107 (2023) (doi:10.1103/PhysRevB.107.014419) | full_text | confirmed |
| C-003 | Zhang et al., Resonant elastic x-ray scattering from the skyrmion lattice in Cu2OSeO3, Phys. Rev. B 93 (2016) (doi:10.1103/PhysRevB.93.214420) | full_text | confirmed |
| C-004 | Neu, Pedrini, Soldatov, Reichelt, Schäfer, Lensless magneto-optical imaging, Sci. Rep. 15 (2025) (doi:10.1038/s41598-025-10005-1) | full_text | confirmed |
| C-005 | Kato, Okamura, Hirschberger, Tokura, Takahashi, Topological magneto-optical effect from skyrmion lattice, Nat Commun 14 (2023) (doi:10.1038/s41467-023-41203-y) | full_text | confirmed |
| C-006 | Böttcher et al., B-T phase diagram of Pd/Fe/Ir(111) computed with parallel tempering Monte Carlo, New J. Phys. 20 (2018) (doi:10.1088/1367-2630/aae282) | full_text | confirmed |
| C-007 | Lemesh et al., Current-Induced Skyrmion Generation through Morphological Thermal Transitions in Chiral Ferromagnetic Heterostructures, Adv. Mater. 30 (2018) (doi:10.1002/adma.201805461) | abstract | confirmed |
| C-008 | Je et al., Creation of Magnetic Skyrmion Bubble Lattices by Ultrafast Laser in Ultrathin Films, Nano Lett 18 (2018) (doi:10.1021/acs.nanolett.8b03653) | full_text | confirmed |
| C-009 | Lemesh, Büttner, Beach, Accurate model of the stripe domain phase of perpendicularly magnetized multilayers, Phys. Rev. B 95 (2017) (doi:10.1103/PhysRevB.95.174423) | abstract | unverified |
| C-010 | Grimsditch, Vavassori, The diffracted magneto-optic Kerr effect: what does it tell you?, J. Phys.: Condens. Matter 16 (2004) (doi:10.1088/0953-8984/16/9/R01) | abstract | confirmed |
| C-011 | Schmitte, Westerholt, Zabel, Magneto-optical Kerr effect in the diffracted light of Fe gratings, J. Appl. Phys. 92 (2002) (doi:10.1063/1.1506190) | abstract | confirmed |
| C-012 | Huang et al., Melting of a skyrmion lattice to a skyrmion liquid via a hexatic phase, Nat. Nanotechnol. 15 (2020) (doi:10.1038/s41565-020-0716-3) | full_text | confirmed |
| C-013 | Dolgikh et al., Magneto-optical diffraction of visible light as a probe of nanoscale displacement of domain walls at femtosecond timescales, Rev. Sci. Instrum. 94 (2023) (doi:10.1063/5.0152670) | abstract | confirmed |
| C-014 | Huang et al., Publisher Correction: Melting of a skyrmion lattice to a skyrmion liquid via a hexatic phase, Nat. Nanotechnol. (2020) (doi:10.1038/s41565-020-00774-3) | metadata | unverified |

## Appendix C: Limits of this review

- Map values, correlations and C12 come from this review's colour readout of published contour plots (05_methods.md), not from data. They carry readout and interpolation error.
- No raw data or code were available.
- [33], [35], [23], [24], [29] were read as abstracts only; OSTI and DSpace@MIT copies were refused by the network proxy.
- [9], [14], [31], [32], [34] were read as arXiv versions; [11] as a preprint abstract and introduction under a different title.
- Unverified: [35] (abstract only, not judged) and the publisher correction to [11] (record only); no finding rests on either.
- References [1]-[8], [10], [12], [13], [15]-[19], [21], [22], [25]-[28] were checked as records only.
- The novelty search was two web searches.
