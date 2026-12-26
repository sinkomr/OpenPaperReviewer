# Review of "Emergent correlated vortex states from intrinsic structural modulation in BSCCO single crystals"

| | |
|---|---|
| Paper | arXiv:2612.31993v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports small features in the magnetisation loops of an as-grown BSCCO crystal, labels each with a ratio of the structural-modulation wavelength to the vortex spacing, and attributes them to vortex matching with the modulation. The crystal does have a coherent modulation of about 2.8 nm, and its loops do show features that recur across temperature and field sign, which an annealed crystal lacks. The attribution is not established. The most important reason: the ratio r is a ratio of lengths that can be assigned to any field, and it is compared with the model's filling fraction, a ratio of densities that goes as r². The stated annealed-sample period of 14 Å also disagrees with that sample's own diffraction pattern, and the sample dimensions, moments and critical currents do not agree with one another.

**In plain language.** The authors saw small bumps in how one crystal magnetises and say they come from tiny vortices locking onto a ripple in the crystal. The ripple is real and so are the bumps. But the numbers offered to link them do not link them, and no prediction or control shows the ripple causes the bumps.

## 2. What the paper establishes

- A-03: a coherent modulation of about 2.8 nm in the as-grown crystal (HRTEM and diffraction agree).
- A-05: weaker, patchier diffraction satellites in the annealed crystal.
- B-01: features in M(H) of the as-grown crystal near 0.25, 0.95, 1.55 and 3 T, on both polarities and at several temperatures; none seen in the annealed one.
- B-08, in part: the features reach down to the label 1/36, not the 1/82 claimed.
- D-02: a square array of point pins gives primary, fractional and interstitial configurations.
- B-05, B-10, C-06: the Jc ordering reverses with temperature as plotted; no discrete residual peak in the annealed crystal; the strong residual of the as-grown one is confined to low temperature.
- D-05: the model does not explain features at very low filling. Its step positions are reproducible (D-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The matching attribution is not established (C-02, E-01)

The evidence is one as-grown crystal against one annealed crystal that differs in size, Tc, doping, phase content and signal. No instrument, field direction or sweep protocol is given, and instrumental steps, flux jumps and longer-period defects are not tested (C-02). The matching work opened for this review concerns lithographic arrays with fields set by Φ0/a² [C-001, C-002]. The proposed materials-based route (E-01) depends on this. Resolution: angle-dependent measurements on several crystals against a predicted field.

#### I-2: A length ratio is compared with a density ratio (D-03, C-01, D-04)

r = λsm/a0 is compared with model fillings f = Nv/Nl (1/81 against "1/82"). Since f = H/Hφ goes as r², the peak called 1/82 has f ≈ 1/6400 for a cell of λsm², and the one called 1/10 has f ≈ 1/80. No computed anomaly is near these. The labelling rule gives every field a ratio and predicts none (C-01), and the p′a spacings are chosen afterwards (D-04).

#### I-3: The annealed crystal's 14 Å period disagrees with its diffraction (A-04)

A 14 Å period needs satellites 0.71 nm⁻¹ from the Bragg spots. In Fig. 1d they are about 0.38 nm⁻¹ away (≈ 26 Å), much as in the as-grown crystal (≈ 0.42 nm⁻¹). The HRTEM image does contain a 1.4 nm component, which may be a harmonic. Confidence is medium: these are readings from the published raster.

![Diffraction patterns of the as-grown (b) and annealed (d) crystals](figures/fig1bd_saed.png)

*Compare the spacing of the three-spot groups beside (±1,0,0) in the two panels. From Fig. 1b,d of Karan et al., arXiv:2612.31993v1; cropped.*

#### I-4: The proposed extra collective physics has no established basis (D-06)

It rests on a gap between features not shown to be matching states and a model compared in different units.

### 3.2 Major

#### I-5: The hierarchy is not shown down to 1/82 (B-08)

Loop features are shown down to the label 1/36 (about 0.23 T), and weakly to 1/52. n = 82 comes from a0 = 246.87 nm, for which a0/λsm = 85.8. That entry is barely above a residual whose baseline misfits the data, at one temperature on one crystal. The quoted ±2 is smaller than the roughly ±6 that the wavelength uncertainty implies.

#### I-6: Sample dimensions, moments and Jc are mutually inconsistent (A-07)

The stated sizes and masses imply densities of about 90 g/cm³ (as-grown) and 2.8 g/cm³ (annealed), against roughly 6.5 expected. Jc in SI-4(d) is several to more than ten times the Bean estimate from Fig. 2a and the stated widths. The 10 K loop axis reads ×10⁷ A/m.

#### I-7: The diffuse "multiscale response" and pinned state of the annealed crystal look like noise (C-04, C-07)

Residual structure persists above the irreversibility field, where the loop is reversible.

#### I-8: The detrended weak peaks are not tested against baseline or noise (B-07)

#### I-9: The two-crystal comparison cannot isolate the modulation (C-03, C-05)

## 4. Minor and cosmetic points

- The "Bi-2223" crystals are mostly Bi-2212 by the paper's own ratios (1:3 and 1:6.4), and the transition is near 90 K, while Bi-2223 crystals reach 111 K after oxygen annealing [C-007]; "BSCCO" is the accurate name (A-01).
- Jc is computed from the same loops, so its peaks do not corroborate them independently (B-02).
- The model is a square array of point pins, while the measured modulation is one-dimensional; it shows generic configurations, not the crystal's (D-02, supported as written).
- XPS arithmetic does not give 3:1; measured Ca/Cu exceeds that of either phase (A-02).
- Fig. 4a p = 3 and p = 4 curves are shifted by +30 and +60 without saying so; negative points are hidden by the log axis (D-01).
- Fig. 4 caption (e) says p = 2; the squares drawn are p = 3.
- Intergrowth strain is proposed without measurement (A-06).
- No δl/δTc exponents (B-03); "3-5 times" is about 2 at 22.5 K (B-04).
- Hirr used in the Fp insets disagrees with SI-4(b) (B-06).
- Only some peaks persist with temperature (B-09).
- Table II gives (1/3, 3) for 1/81; that pair gives 1/27. p′ = 5 spacing is 27 Å, printed 29 Å.
- Tc of the annealed crystal is 77.4 K in text and 74.4 K in the SI-3 caption.
- Fig. 3b, 3d insets are labelled 15 K.
- Ref. [10] is PNAS, not Science; ref. [55] author name is wrong; [54] repeats [29]; [44] is attached to the SAED technique.
- SI-1(b) labels the annealed crystal's 60° peak as Bi-2223 while saying only Bi-2212 is present.

## 6. References

Field [41] and Harada [40] support matching at rational fillings in lithographic arrays. Reichhardt [59] supports the simulation approach, not the low-filling regime. Andersen [9] and Slezak [10] support gap modulation with a period of about 26 Å. Koblischka [56] supports the scaling framework in part. O'Mahony [45] and Wördenweber [55] could not be judged from abstracts and remain unverified for what the paper cites them for; no verdict rests on them. Fisher [44] is misplaced at p. 3. References [46] and [47] were not checked.

## 7. Methods

Structural characterisation of the as-grown crystal is sound and the loop features are shown in raw data. Gaps: one crystal per condition; magnetometer and protocol unstated; inconsistent volumes; baseline and noise untested; matching fields not defined by pin density; model geometry unlike the sample; no data statement.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. Predict matching fields f = H/Hφ for a stated pinning cell and compare blind with data.
2. Rotate the field and repeat loops on several crystals, with a second sweep protocol and a reference sample.
3. Index SAED profiles and HRTEM transforms for the annealed crystal; correct the period.
4. Give dimensions, volume, Bean formula; recompute Jc and Fp.
5. Measure noise above Tc and above Hirr; test other baselines.
6. Measure one crystal before and after annealing.
7. Simulate a one-dimensional modulation and release code and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: X modulation period | established |
| A-04: Y modulation period of 14 Å | contradicted |
| A-05: Lower coherence in Y | established |
| B-01: Steps in M(H) of X, none in Y | established |
| B-08: Down to 1/82 | established in part |
| C-02: Modulation generates the matching states | not established |
| C-04: Diffuse multiscale response in Y | established in part |
| D-02: Configurations | established |
| D-03: Correspondence with experiment | contradicted |
| D-05: Model does not explain the lowest states | established |
| D-06: Additional collective physics | not established |
| E-01: Materials-based route | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals called Bi-2223 | 1 | Contradicted | Minor | High |
| A-02 | Phase ratios | 1 | Partially Supported | Minor | High |
| A-03 | X modulation period | 1 | Supported | none | High |
| A-04 | Y modulation period of 14 Å | 2 | Contradicted | Critical | Medium |
| A-05 | Lower coherence in Y | 1 | Supported | none | Medium |
| A-06 | Intergrowths add strain | 2 | Unsupported | Minor | Medium |
| A-07 | Sample size and mass | 1 | Contradicted | Major | High |
| B-01 | Steps in M(H) of X, none in Y | 2 | Supported | none | Medium |
| B-02 | Jc peaks as corroboration | 2 | Partially Supported | Minor | High |
| B-03 | δl pinning | 1 | Partially Supported | Minor | Medium |
| B-04 | Fp ratio of 3-5 | 1 | Partially Supported | Minor | Medium |
| B-05 | Jc crossover | 1 | Supported | none | Medium |
| B-06 | Fp peaks at 20 K | 2 | Partially Supported | Minor | Medium |
| B-07 | Detrended peaks 1/8 to 1/52 | 2 | Partially Supported | Major | Medium |
| B-08 | Down to 1/82 | 3 | Partially Supported | Major | Medium |
| B-09 | Persistence with temperature | 2 | Partially Supported | Minor | Medium |
| B-10 | No discrete peaks in Y | 1 | Supported | none | Medium |
| C-01 | Labelling rule r = 1/n | 2 | Unsupported | Major | High |
| C-02 | Modulation generates the matching states | 3 | Unsupported | Critical | High |
| C-03 | Crossover as evidence of correlated pinning | 2 | Unsupported | Major | Medium |
| C-04 | Diffuse multiscale response in Y | 2 | Partially Supported | Major | High |
| C-05 | Annealing suppresses the anomalies through coherence loss | 2 | Unsupported | Major | Medium |
| C-06 | Pockets below 25 K | 1 | Supported | none | Medium |
| C-07 | Y configuration stable against thermal fluctuations | 2 | Contradicted | Major | High |
| D-01 | Steps in δε | 1 | Partially Supported | Minor | High |
| D-02 | Configurations | 1 | Supported | none | Medium |
| D-03 | Correspondence with experiment | 3 | Contradicted | Critical | High |
| D-04 | p′a spacings | 2 | Unsupported | Minor | High |
| D-05 | Model does not explain the lowest states | 1 | Supported | none | Medium |
| D-06 | Additional collective physics | 3 | Unsupported | Critical | High |
| E-01 | Materials-based route | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Field et al., PRL 88, 067003 (2002) | full_text | confirmed |
| C-002 | Reichhardt, Olson, Nori, PRB 57, 7937 (1998) | full_text | confirmed |
| C-003 | Andersen, Hirschfeld, Slezak, PRB 76, 020507 (2007) | full_text | confirmed |
| C-004 | Poccia et al., Phys. Rev. Materials 4, 114007 (2020) | full_text | confirmed |
| C-005 | Bean, Rev. Mod. Phys. 36, 31 (1964) | abstract | confirmed |
| C-006 | Koblischka, Muralidhar, Int. J. Mod. Phys. B 30, 1630017 (2016) | full_text | confirmed |
| C-007 | Giannini et al., IEEE Trans. Appl. Supercond. 15, 3102 (2005) | abstract | confirmed |
| C-008 | Harada et al., Science 274, 1167 (1996) | abstract | confirmed |
| C-009 | O'Mahony et al., PNAS 119, e2207449119 (2022) | abstract | unverified |
| C-010 | Fisher, Fisher, PRB 25, 3192 (1982) | abstract | confirmed |
| C-011 | Wördenweber, Rep. Prog. Phys. 62, 187 (1999) | abstract | unverified |
| C-012 | Slezak et al., PNAS 105, 3203 (2008) | abstract | confirmed |

## Appendix C: Limits of this review

- Values from figures were read from raster images; diffraction spacings carry about ±10 %.
- The Monte Carlo rerun used one seed and a short schedule.
- PNAS and some publisher pages were blocked by the network; O'Mahony, Slezak, Harada, Bean, Fisher, Wördenweber and Giannini were read as abstracts only.
- References [46], [47] were not confirmed; checklist benchmark sources were not opened.
- A search for earlier work on matching with the intrinsic BSCCO modulation was brief; novelty was not judged.
- No raw data were available.
