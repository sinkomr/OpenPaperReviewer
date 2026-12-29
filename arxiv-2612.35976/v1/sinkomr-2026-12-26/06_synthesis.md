# Review of "Monolithic Photonic Integration of BaTiO3-on-Insulator by Hybrid Molecular-Beam Epitaxy"

| | |
|---|---|
| Paper | arXiv:2612.35976v1 |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows 200 nm BaTiO3 by hybrid MBE on SrTiO3/SiO2/Si, etches rings and a Mach-Zehnder modulator into it, and images the etched waveguide. The integration itself, high-Q resonances, electro-optic switching and a barium-poor defect line at a rib corner are shown. The electro-optic figures of merit are not secured. The paper's bias sweep (Fig. 4c) never reaches the response implied by Vπ = 3.79 V (Fig. 4b); the two differ by a factor of about 1.8, and reff = 132 pm/V inherits that. The loss bound of < 0.35 dB/cm depends on an unstated group index and on the best-gap rings only.

**In plain language.** The team made working light circuits in a new kind of thin crystal film. The circuits lose little light. How strongly a voltage steers the light is less certain, because two of the paper's own measurements disagree. A microscope study also found a flaw near one edge of a waveguide where barium is missing.

## 2. What the paper establishes

- Working monolithic devices in hMBE-grown BaTiO3 on insulator, with no transfer step (F-01); no earlier such device was found (A-06).
- Ring resonators with intrinsic Q up to about 1.3 million, matching the best values opened (D-02, D-03); resonance splitting (D-01).
- Ferroelectric switching of the electro-optic response near ±8.5 V, with an asymmetric loop (E-04, E-05).
- A film with ordered lattice and dislocations (B-06), and sidewall lattice order to about 1 nm at the imaged wall (C-02).
- A defect line with antiphase boundaries and reduced barium from substrate to rib vertex (C-03, C-04), not seen in the LSAT images (C-08). Combining STEM and EELS on the fabricated device is a strength: surface imaging did not show this.
- Background and method statements that hold: A-01, A-04, A-05, E-01, F-02, F-04.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Vπ, VπL and reff are not secured (E-02, E-03)

**Observation.** Fig. 4b gives Vπ = 3.79 V at −7 V bias, so 1/Vπ = 0.264 V^-1. Fig. 4c, "extracting Vπ as a function of DC bias" on the integrated MZM, has a largest magnitude of about 0.148 V^-1 (read at 320 dpi, ±0.004) at any bias. That is Vπ ≥ 6.8 V and VπL ≥ 2.6 V cm against the stated 1.44 V cm (0.38 cm arm). The text does not address this.

![Figure 4b and 4c](figures/fig4bc.png)

*Compare the 3.79 V span in (b) with the largest |1/Vπ| in (c), which corresponds to about 6.8 V. From Fig. 4 of Zhang et al., arXiv:2612.35976v1; cropped to panels b and c.*

**Possible explanations (hypotheses).** (i) The ramp axis is the source setting and the capacitive load doubles it, giving Vπ near 7.6 V. (ii) A factor-of-two convention in the 0.4 V peak-to-peak analysis, in which case 3.79 V could be right. (iii) The 6 V ramp spans −10 to −4 V, across the −8.6 V switching point, so domain motion adds to the large-signal response, which can exceed the response to a 0.4 V probe. (iv) Different device or frequency. The paper's information does not select among them.

**Consequence.** What stands is modulation with VπL no worse than about 3 V cm. reff scales as 1/Vπ: about 74 pm/V for Fig. 4c with the overlap (0.41) implied by the paper's numbers. The overlap, index and formula are not stated.

**Resolution.** Probe the electrode voltage during the ramp; measure both ways on one device at one frequency and bias.

#### I-2: The loss bound is tighter than the data shown support (D-05)

**Calculation (reviewer's estimate).** α(dB/cm) = 4.343 × 2π n_g/(Qi λ). At Qi = 10^6 and λ = 1.55 µm, α < 0.35 needs n_g < 1.99. An effective-index estimate for this geometry gives n_g = 2.0 to 2.3, so α = 0.35 to 0.40 dB/cm. The inputs are the three 1 µm-gap rings (Qi = 1.06, 1.06 and 1.29 × 10^6), which the body text states (p. 5) and the Abstract does not; at their own Qi the same n_g gives 0.27 to 0.38 dB/cm, at most about 0.03 above the bound. The median device (Qi = 0.76 × 10^6) gives 0.46 to 0.53 dB/cm. The excess over 0.35 is small and depends on the estimate of n_g. The finding is Major because a headline statement needs narrowing, not because the difference is large.

**Consequence.** "About 0.3 to 0.4 dB/cm for the three best-gap rings, about 0.5 dB/cm typical" is what is supported.

**Resolution.** Report the free spectral range (FSR = c/(n_g π D), D = 200 µm) and the loss distribution.

## 4. Minor and cosmetic points

- A-03: free-space thin-film values do not exceed bulk by an order of magnitude; the cited results give about 1.5 to 3 times the room-temperature bulk value (2516 and 2850 pm/V, and a fitted 4649 pm/V, at cryogenic temperature against about 1600 pm/V).
- E-06: 8.5 V across 6 µm is about 14 kV/cm (V/g), not 7 kV/m; a unit slip for kV/cm is likely.
- A-05, F-03: the stated Ba flux allows at most about 82 nm/h; the films do not demonstrate > 100 nm/h, and no growth rate is given.
- B-01, B-02, B-03: lattice parameter (3.989 or 3.994 Å at 50 °C/min), the cooling trend and the cracking condition disagree between text and supplement.
- B-04, B-05: 167 pm is 2.3 times smoother than the 385 pm template, not "comparable"; "smoothest on silicon" has no comparison values.
- B-07, B-08: SIMS has no detection limit; the hydrogen named in the Fig. S7b caption is not plotted there.
- C-01: the anneal's effect on optical loss rests on an electrical I–V figure.
- C-05, C-06: O and Ti changes are not visible in the printed maps; the outer-corner trend rests on a sketch. The Fig. 2e caption swaps the O and Ti colours (cosmetic).
- C-07, C-09, E-07: proposed causes are untested; the LSAT film was grown 100 °C hotter.
- F-05: the dependence on microstructure is shown in ref. 37, not by this paper's measurements.
- D-04: the gap dependence of Qi is weak within the device scatter; coupling does not go as 1/gap.
- A-02: the TFLN value could not be checked against its source.
- Refs. 13 and 36 appear to be one paper.
- Not compared in the paper: ref. 10 reports 0.32 dB/cm and VπL = 0.54 V cm at a 3.6 µm gap (about 0.9 V cm if scaled to 6 µm at fixed overlap, a rough scaling).

## 5. Concerns raised at intake

Not applicable.

## 6. References

Refs. 10, 23, 34 and 19 support their use. Ref. 18 supports hMBE growth at about 75 nm/h, not the roughness superlative. Ref. 5 compares with earlier thin films, not bulk, and ref. 6 with BaTiO3 on Si and strain-relaxed films. Ref. 37 (abstract) supports the microstructure statement. Ref. 33's values could not be read. The full texts of refs. 1, 7 and 29 were not reached.

## 7. Methods

Growth and structural characterization of one film, an 18-ring sweep and STEM-EELS of the fabricated rib are sound. Gaps: drive-voltage calibration and reff inputs; group index and fit model; no uncertainties; one film per cooling rate; SIMS without detection limits; raw data on request only.

## 8. What would settle the open questions

1. Electrode voltage measured during the Fig. 4b ramp, and both Vπ methods on one device (resolves I-1).
2. FSR, n_g and loss for all 18 rings (resolves I-2).
3. Γ, n, permittivities and formula for reff.
4. A sample table with growth time, cooling rate and lattice parameter.
5. STEM-EELS before and after etching and wet steps, quantified.
6. Qi before and after anneal; quantified SIMS including hydrogen.

The smallest set for the Major findings is items 1 to 3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: monolithic integration of hMBE BaTiO3 | established |
| D-02: Qi up to 1.31 million | established |
| D-03: comparable to the best reported | established |
| D-05: loss < 0.35 dB/cm | established in part |
| E-02: VπL = 1.44 V cm | established in part |
| E-03: reff = 132 pm/V | established in part |
| C-02: sidewall order to about 1 nm | established |
| C-03: defect region with antiphase boundaries | established |
| C-04: barium depletion | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Size of r42 | 1 | Supported | none | High |
| A-02 | Thin-film LiNbO3 VπL | 1 | Cannot Evaluate | Minor | Low |
| A-03 | Free-space EO values against bulk | 2 | Contradicted | Minor | Medium |
| A-04 | EO values of etched devices | 1 | Supported | none | Medium |
| A-05 | hMBE growth rate | 1 | Supported | none | Medium |
| A-06 | Priority claim | 2 | Supported | none | Medium |
| B-01 | Out-of-plane lattice parameter | 1 | Partially Supported | Minor | High |
| B-02 | Cooling rate and orientation | 2 | Partially Supported | Minor | High |
| B-03 | Cracking condition | 1 | Partially Supported | Minor | High |
| B-04 | Roughness against template | 1 | Partially Supported | Minor | High |
| B-05 | Smoothest reported | 2 | Unsupported | Minor | Medium |
| B-06 | Crystallinity and defects | 1 | Supported | none | High |
| B-07 | Carbon | 1 | Partially Supported | Minor | Medium |
| B-08 | Impurities after fabrication | 2 | Unsupported | Minor | High |
| C-01 | Anneal and optical loss | 2 | Unsupported | Minor | High |
| C-02 | Sidewall disorder | 1 | Supported | none | Medium |
| C-03 | Defect region with antiphase boundaries | 2 | Supported | none | Medium |
| C-04 | Barium depletion | 2 | Supported | none | Medium |
| C-05 | Oxygen and titanium in the region | 2 | Unsupported | Minor | Medium |
| C-06 | Outer corners | 2 | Unsupported | Minor | Medium |
| C-07 | Proposed origin | 2 | Unsupported | Minor | Medium |
| C-08 | No defective region on LSAT | 2 | Supported | none | Medium |
| C-09 | Thermal expansion as cause | 2 | Unsupported | Minor | High |
| D-01 | Resonance splitting | 1 | Supported | none | Medium |
| D-02 | Intrinsic Q up to 1.31 million | 2 | Supported | none | Medium |
| D-03 | Comparable to the best reported | 2 | Supported | none | High |
| D-04 | Median Qi and gap dependence | 2 | Partially Supported | Minor | High |
| D-05 | Propagation loss bound | 2 | Partially Supported | Major | Medium |
| E-01 | 7 % reduction for two domain variants | 1 | Supported | none | High |
| E-02 | Vπ and VπL | 2 | Partially Supported | Major | Medium |
| E-03 | Effective EO coefficient | 2 | Partially Supported | Major | Medium |
| E-04 | Switching voltage | 2 | Supported | none | High |
| E-05 | Loop asymmetry | 1 | Supported | none | High |
| E-06 | Switching field | 1 | Contradicted | Minor | High |
| E-07 | Cause of asymmetry | 2 | Unsupported | Minor | Medium |
| F-01 | Monolithic integration | 2 | Supported | none | High |
| F-02 | Thicker films | 1 | Supported | none | Medium |
| F-03 | Scalable platform | 2 | Partially Supported | Minor | Medium |
| F-04 | Characterization path | 1 | Supported | none | Medium |
| F-05 | EO response and microstructure | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chelladurai et al. (doi:10.1038/s41563-025-02158-1) | full_text | confirmed |
| C-002 | Wang et al. (doi:10.1038/s41586-018-0551-y) | abstract | unverified |
| C-003 | Suceava et al. (doi:10.1002/adma.202507564) | full_text | confirmed |
| C-004 | Ross et al. (doi:10.1002/adma.75543) | full_text | confirmed |
| C-005 | Posadas et al. (doi:10.1021/acsami.1c14048) | abstract | confirmed |
| C-006 | Kim et al. (doi:10.1364/OL.601610) | full_text | confirmed |
| C-007 | Berman et al. (arXiv:2607.03690) | full_text | confirmed |
| C-008 | Zulu et al. (doi:10.1103/vsr2-wd6w) | full_text | confirmed |
| C-009 | Tian et al. (arXiv:2604.23259) | full_text | confirmed |
| C-010 | Meng et al. (doi:10.1038/s41586-026-11000-w) | abstract | confirmed |
| C-011 | Raju et al. (doi:10.1002/lpor.202402086) | abstract | unverified |
| C-012 | Reynaud et al. (doi:10.1038/s43246-025-00908-x) | abstract | confirmed |
| C-013 | Eltes et al. (doi:10.1109/JLT.2019.2893500) | full_text | confirmed |
| C-014 | Dong et al. (doi:10.1021/acsphotonics.3c01144) | abstract | confirmed |
| C-015 | Li et al. (doi:10.1063/5.0111188) | abstract | confirmed |
| C-016 | Wilkinson et al. (doi:10.1038/sdata.2016.18) | metadata | unverified |
| C-017 | Hu et al. (doi:10.1038/s42254-025-00825-5) | full_text | unverified |
| C-018 | Kormondy et al. (doi:10.1088/1361-6528/aa53c2) | abstract | confirmed |

## Appendix C: Limits of this review

- Full text not reached for refs. 1, 7, 29 and 33 (publisher pages returned errors or refused; figshare and researchsquare blocked by network policy). Ref. 37 was read as an abstract only.
- Unverified, and marked so in Appendix B: C-002 and C-017 (A-02), C-011 (ref. 33, in D-03), C-016 (data-practice standard).
- Refs. 5, 6, 10, 19 and 34 read as arXiv preprints.
- Plot values were read by eye from the PDF.
- The group-index estimate is an effective-index approximation with assumed BaTiO3 index 2.20 to 2.35, not a mode solve.
- Raw data were not available.
- The novelty search (A-06) was a title search.
