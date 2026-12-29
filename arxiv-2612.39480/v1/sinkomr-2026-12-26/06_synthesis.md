# Review of "Neutron Fluence-Dependent Photoluminescence Response of Nitrogen-Vacancy Centers in Diamond"

| | |
|---|---|
| Paper | arXiv:2612.39480v1 |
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

The paper irradiates nitrogen-rich diamond plates with reactor neutrons at two positions, anneals them, and reports how their luminescence, spin resonance and Raman response change with fluence. At the higher-fluence position (AIF, 1e15–1e17 n cm-2) the count rate rises nearly in proportion to fluence, and NV- is identified convincingly by EPR. The lower-fluence series (Rabbit, 1e9–1e15) is not shown to measure neutron damage: by the paper's own damage table and AIF calibration, the excess signal at 1e9 is about 9,000 times what the AIF data, scaled by damage dose, predict. That removes the 0.315 exponent as a fluence response and narrows the dosimetry outlook to high fluences. The EPR concentrations are uncertain to about a factor of three, and one quoted consistency figure does not follow from Table 2.

**In plain language.** The authors ask whether the glow of irradiated diamond can tell how many neutrons hit it. At high neutron doses the glow does grow with dose. At low doses the glow is far brighter than the damage could explain, so something else is producing it. The idea remains promising but is not yet shown to work at low doses.

## 2. What the paper establishes

- The damage calculation: 1.78 times more displacements per neutron at the AIF than at the Rabbit, with a self-consistent table (A-04), and 1.92 times more recoil energy (A-06). Threshold energies follow from kinematics (A-02).
- NV-type emission in annealed AIF plates, mainly NV- (B-01, B-02); the colour change (B-11).
- The AIF count rate rises about 130-fold over a 100-fold fluence range (B-05), and the matched pair at 1e15 differs by 2.06 (B-07).
- NV- identified by EPR, with line positions matching the 2.87 GHz splitting and a clean-plate null (D-01, D-03). Angle-resolved EPR and the clean control are well done.
- The growing AIF luminescence is mainly NV- emission, in line with the rise seen by EPR (D-08), though the two do not scale identically.
- ODMR contrast falls about one point across the AIF series (C-05); 13C side features (C-08); the Raman peak-to-area ratio falls, with the paper's own caveat that this is not specifically crystal damage (C-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The low-fluence signal cannot come from neutron-made NV centres (B-06)

The paper fits IPL ∝ Φ^0.315 to the Rabbit plates and presents it as a fluence response. Table 1 gives 4.30e-8 ppm of displacements at 1e9 n cm-2. Scaling from the AIF point at 1e15 (3.4e6 CPS for 0.0766 ppm) predicts about 2 CPS; Fig. 8a shows about 1.7e4 CPS above the 4.7e3 baseline. The ratio of observed to predicted is about 9,000 at 1e9, 340 at 1e11, 16 at 1e13 and 0.9 at 1e15. A better NV yield at low dose could account for a factor of a few at most, since EPR already implies that a sizable fraction of displacements become NV- at 1e16. Native NV differences between plates (not measured, §2.1), annealing, surface emission or a correction error are candidates; the paper's data do not select among them. The controls' small spread (±260 CPS) and the ordered rise of the points argue against random plate scatter, not against a systematic effect. Rabbit spectra and before/after maps of the same plates would settle it.

![Rabbit counts compared with the dose-scaled expectation](figures/rabbit_vs_dose.png)

*What to look at: the gap between points and dashed line grows toward low fluence. Redrawn by the review from values read off Fig. 8a of Shoen et al., arXiv:2612.39480v1 (about ±5%), and Table 1; baseline subtracted. The dotted line marks the size of the baseline, for scale.*

### 3.2 Major

#### I-2: The influence of neutron energy rests on one unreplicated pair (B-08)

The only matched comparison is one plotted point per site at 1e15. The differing exponents add nothing: with a fixed spectrum, Eq. 2 makes DPA proportional to fluence, so in that model spectrum shifts a log-log line without changing its slope. That an energy-dependent calibration is needed is still expected from the displacement calculation; the measurements add one unreplicated pair in the same direction.

#### I-3: NV- concentrations and the P1 consistency statement (D-04, D-05)

The P1-normalized value divided by the direct value equals the reference's P1 integral over the sample's. Table 2 gives 2.8, 3.6 and 3.7 (2.9, 3.6, 3.6 from unrounded intensities), so the sample P1 integrals differ by about 25%, not the 0.72% quoted. The two methods also differ threefold, against the P1 method's assumption of comparable P1 in samples and reference, and the reference is "approximately 2 ppm", 3 × 3 mm, with no thickness or mass given. The values establish an order of magnitude; the two are not a bracket. Publishing the integrals, masses and formula would settle it.

#### I-4: "Approximately linear" NV- is not yet confirmed (D-06)

Three EPR points from 1e16 to 1e17 rise 5.9 times (direct) or 7.4 times (P1-normalized), exponents 0.77 and 0.87, with no uncertainties; the quoted R² values come from a straight line with a free intercept, which fits but has one degree of freedom. PL rises about 10.5 times over the same interval. Proportionality and quantitative agreement with PL are not shown.

#### I-5: The dosimetry outlook is narrower than stated (E-02)

The evidence supports a possible post-exposure readout above about 1e15 n cm-2 for one spectrum, after an 800 °C anneal. Irradiation at operating temperature, gamma response, plate-to-plate reproducibility and repeat calibration were not tested.

## 4. Minor and cosmetic points

- A-03: E_F = 4.8 eV is not the cited source's estimate for nitrogen-doped diamond (E_V + 4.0 eV, where NV- is 4.82 eV).
- A-07: mean "PKA" energies average over sub-threshold (mostly meV-scale) recoils.
- B-03: filter attenuations are missing; rates up to 4.4e8 CPS with <0.17% dead time imply factors of at least about 6e3.
- B-09: the slope difference is not evidence for energy-dependent calibration; the recommendation itself stands on the damage calculation (Table 1).
- B-10: a 16% mismatch without uncertainties does not show non-scaling.
- C-02: no data at a resolution that can test Raman shifts.
- C-06: residual magnetic field is untested; local electric fields are the established usual cause [C-009].
- C-07: the contrast mechanism is untested; NV–NV dipolar effects are weak against the P1 bath.
- D-02: NV- 14N hyperfine coupling is about 0.1 mT, not 2 mT [C-007].
- D-07: the "lowest concentration" remark is not supported [C-008].
- Cosmetic: the Table 2 direct value at 1e17 recomputes to 0.80, not 0.79; "Fast" symbols in Fig. 8a are not defined (their positions match the above-cadmium fluence); Fig. 3d's caption mentions Rabbit but lists only AIF records; template placeholders remain; reference [3] omits co-authors without "et al."; the P1 line-intensity ratios quoted in §3.5 (2:3:2) differ from the equal weights expected for a spin-1 nucleus, possibly a linewidth effect in derivative spectra (not evaluated as a claim).

## 6. References

The opened sources mostly support their use. Deák et al. support the formation energies only at the paper's chosen Fermi level. Wang et al. (abstract; natural type Ia stones) and Konobeyev et al. (abstract) support their use in part, as do Jensen et al. and Olivares-Postigo et al. for the contrast mechanism. Delgado and Vilá could not be read. The spectrum memorandum [37] is internal. Doherty et al. contradict the 2 mT hyperfine value. Background references were not opened.

## 7. Methods

PL dose response: depth and position protocol sound; controls, replicates and filter factors missing. Samples: no plate-specific baseline. EPR: identification sound, quantitation inconsistent and without uncertainties. Calculations: arithmetic sound, spectrum uncertainty absent. ODMR and Raman: settings and a key caveat stated, no uncertainties. Data: on request only.

## 8. What would settle the open questions

1. **(Resolves I-1.)** PL spectra of the Rabbit plates and of several unirradiated plates annealed alike; better, maps of each plate before irradiation and after.
2. Publish raw count rates, filter factors, EPR NV- and P1 integrals, sample and reference masses.
3. Replicate plates at matched fluences at both sites over 1e15–1e17 (I-2, I-5).
4. EPR with uncertainties at more fluences, calibrated to a standard of known volume (I-3, I-4).
5. Irradiation at operating temperature and a gamma-only control (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: DPA 78% larger | established |
| A-06: PHITS recoil energy 1.92× | established |
| B-04: Rabbit regression | established |
| B-05: AIF power law | established |
| B-06: Rabbit response as fluence dependence | contradicted |
| B-07: 106% higher at AIF | established |
| B-08: Influence of neutron energy | established in part |
| C-01: 1332 cm-1 ratio falls | established |
| C-05: ODMR contrast decrease | established |
| D-05: NV- concentration range | established in part |
| D-06: Linear NV- increase | established in part |
| D-08: PL rise is mostly NV- | established |
| E-02: Basis for passive dosimetry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Irradiation fluences | 1 | Supported | none | Medium |
| A-02 | Threshold energies | 1 | Supported | none | High |
| A-03 | NV- formation energy | 1 | Partially Supported | Minor | Medium |
| A-04 | DPA 78% larger | 2 | Supported | none | Medium |
| A-05 | Thermal DPA negligible | 1 | Supported | none | Medium |
| A-06 | PHITS recoil energy 1.92× | 1 | Supported | none | Medium |
| A-07 | PKA mean energy | 1 | Partially Supported | Minor | High |
| B-01 | Annealed samples show NV | 1 | Supported | none | High |
| B-02 | NV- dominates the emission | 1 | Supported | none | High |
| B-03 | Count-rate corrections | 1 | Cannot Evaluate | Minor | High |
| B-04 | Rabbit regression | 2 | Supported | none | High |
| B-05 | AIF power law | 2 | Supported | none | Medium |
| B-06 | Rabbit response as fluence dependence | 2 | Contradicted | Critical | High |
| B-07 | 106% higher at AIF | 2 | Supported | none | Medium |
| B-08 | Influence of neutron energy | 2 | Partially Supported | Major | Medium |
| B-09 | Slopes imply energy calibration | 2 | Unsupported | Minor | High |
| B-10 | PL not scaling with damage | 2 | Unsupported | Minor | Medium |
| B-11 | Colour change | 1 | Supported | none | High |
| C-01 | 1332 cm-1 ratio falls | 1 | Supported | none | High |
| C-02 | No Raman shift or broadening | 1 | Cannot Evaluate | Minor | High |
| C-03 | H2 contribution possible | 1 | Supported | none | Medium |
| C-04 | 1800 cm-1 band | 1 | Supported | none | High |
| C-05 | ODMR contrast decrease | 1 | Supported | none | Medium |
| C-06 | Splitting from residual field | 1 | Unsupported | Minor | Medium |
| C-07 | Why contrast falls | 2 | Unsupported | Minor | Medium |
| C-08 | 13C side features | 1 | Supported | none | High |
| D-01 | NV- identified by EPR | 1 | Supported | none | High |
| D-02 | NV- hyperfine size | 1 | Contradicted | Minor | High |
| D-03 | Detection floor | 1 | Supported | none | High |
| D-04 | P1 consistency | 1 | Contradicted | Major | High |
| D-05 | NV- concentration range | 2 | Partially Supported | Major | Medium |
| D-06 | Linear NV- increase | 2 | Partially Supported | Major | Medium |
| D-07 | Sensitivity record | 2 | Unsupported | Minor | Medium |
| D-08 | PL rise is mostly NV- | 2 | Supported | none | Medium |
| E-01 | Blind to thermal neutrons | 1 | Supported | none | Medium |
| E-02 | Basis for passive dosimetry | 2 | Partially Supported | Major | Medium |
| E-03 | Under-studied regime | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Koike, Parkin, Mitchell, Displacement threshold energy for type IIa diamond, Appl. Phys. Lett. 60, 1450 (1992) | abstract | confirmed |
| C-002 | Delgado, Vila, Statistical molecular dynamics study of displacement energies in diamond, J. Nucl. Mater. 419, 32 (2011) | metadata | unverified |
| C-003 | Konobeyev, Fischer, Simakov, Atomic displacement cross-sections for neutron irradiation of materials from Be to Bi calculated using the arc-dpa model, Nucl. Eng. Technol. 51, 170 (2019) | abstract | confirmed |
| C-004 | Nöbauer, Buczak, Angerer et al., Creation of ensembles of nitrogen-vacancy centers in diamond by neutron and electron irradiation (2013) | full text | confirmed |
| C-005 | Kollarics et al., Ultrahigh nitrogen-vacancy center concentration in diamond, Carbon 188, 393 (2022) | full text | corrected |
| C-006 | Deák, Aradi, Kaviani, Frauenheim, Gali, Formation of NV centers in diamond: A theoretical study based on calculated transitions and migration of nitrogen and vacancy related defects, Phys. Rev. B 89, 075203 (2014) | full text | confirmed |
| C-007 | Doherty et al., The nitrogen-vacancy colour centre in diamond, Phys. Rep. 528, 1 (2013) | full text | confirmed |
| C-008 | Edmonds, D'Haenens-Johansson, Newton, Fu, Santori, Beausoleil, Twitchen, Markham, Production of oriented nitrogen-vacancy color centers in synthetic diamond, arXiv:1112.5757 (2011) | full text | confirmed |
| C-009 | Mittiga, Hsieh, Zu et al., Imaging the local charge environment of nitrogen-vacancy centers in diamond, Phys. Rev. Lett. 121, 246402 (2018) | full text | confirmed |
| C-010 | Simanovskaia et al., Sidebands in optically detected magnetic resonance signals of nitrogen vacancy centers in diamond, Phys. Rev. B 87, 224106 (2013) | full text | confirmed |
| C-011 | Jensen, Acosta, Jarmola, Budker, Light narrowing of magnetic resonances in ensembles of nitrogen-vacancy centers in diamond, Phys. Rev. B 87, 014115 (2013) | full text | confirmed |
| C-012 | Olivares-Postigo et al., Divergent effects of laser irradiation on ensembles of nitrogen-vacancy centers in bulk and nanodiamonds, Nanoscale Res. Lett. 17, 95 (2022) | full text | confirmed |
| C-013 | Khomich, Khmelnitsky, Khomich, Probing the nanostructure of neutron-irradiated diamond using Raman spectroscopy, Nanomaterials 10, 1166 (2020) | full text | confirmed |
| C-014 | Wang, Shi, Yuan, Han, Bai, Spectroscopic characteristics of treated-color natural diamonds, J. Spectroscopy 2018, 8153941 | abstract | confirmed |
| C-015 | Ishii et al., Ensemble negatively-charged nitrogen-vacancy centers in type-Ib diamond created by high fluence electron beam irradiation, Quantum Beam Science 6, 2 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material exists; no raw data were available.
- The neutron spectra (internal memorandum) could not be obtained, so the cross sections and PHITS results were not reproduced.
- Delgado and Vilá (C-002) was not read. Koike, Konobeyev, Wang and Ishii were read as abstracts; several publisher and repository hosts were blocked by the session's network settings. Deák, Doherty, Kollarics, Jensen, Olivares-Postigo, Simanovskaia, Mittiga were read as arXiv versions; the P1 consistency and low-fluence findings rest on the paper itself, not on these.
- The 14N(n,p) cross section used in A-05 is a recalled textbook value and was not verified.
- Plot values were read from 300 dpi crops.
- One model did all phases; no person has checked the review.
