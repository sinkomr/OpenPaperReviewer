# Review of "Room-temperature local strain control of moiré excitons in MoS2/WSe2 heterobilayers"

| | |
|---|---|
| Paper | arXiv:2609.02340v1 |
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

The paper reports that indenting MoS2/WSe2 heterobilayers with a blunted AFM tip at room temperature brings out several resonances in the interlayer-exciton emission near 1 eV, assigns them to moiré-confined states, tunes the emission, and explains the spectra with a DFT-based cascade model. The data show a reversible, strain-dependent change of lineshape and a fall of the mean emission energy of about 20 meV from its maximum in one R-type series, and clear power-dependent changes in an H-type series. The activation, assignment and modelling statements are stronger than this. The most important reason is that the model offered in support matches the fitted resonance energies only for the lowest three, after a free offset, and as written is linear in pump power.

**In plain language.** Pressing on a two-atom-thick pair of crystals changes the infrared light it gives off, and the change goes away when the pressure is released. The paper says the pressing reveals distinct trapped energy states, but some of that structure is already visible before pressing. Its computer model matches the general shape of one spectrum and roughly the positions of the lowest peaks, not the higher ones or how they change with laser power.

## 2. What the paper establishes

- Interlayer emission near 1 eV in this material pair, consistent with earlier work (A-03).
- Under tip indentation the lineshape changes and recovers on release in an R-type series (F-01), and the mean energy first rises by about 4 meV and then falls by about 20 meV (F-02). The loading–unloading series is a useful check against damage.
- Six Gaussians describe the maximum-strain spectra (B-06), and the dominant fitted component narrows from about 38 to 27 meV (G-02).
- Higher-energy weight and the main maximum rise with power (D-01); X3 has the largest fitted 1/S (D-05).
- The fitted multiplet is comparable to that reported at 5 K (C-02). The moiré period (A-02) and the calculated tensile rate as plotted (F-04) check out, as does the unstrained linewidth (B-01).

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Activation by strain is stronger than the spectra show (B-02, B-03, C-05, H-02)

The unstrained trace of Fig. 1c already has a shoulder near 1.02 eV, against the statement of no sub-structure (B-02). Indentation increases the contrast of structure; only two maxima are resolved in the H-type series and one in the Fig. 4 R-type series. Moiré interlayer-exciton peaks at room temperature without strain are reported in a source the paper cites [C-003]. An unstrained spectrum with second derivatives, a control without moiré under the same indentation, and several samples would settle it.

#### I-2: The assignment to quantized moiré levels is not discriminated (C-01, D-06, D-09)

Six components are chosen by the fit without uncertainties or alternative counts. Saturation is seen for X1–X4 only. It is compatible with localized states but can also arise from annihilation, heating or fit cross-talk, and by the criterion of a cited study the linearly growing X5 and X6 are not shown to be localized [C-003]. No dynamics are measured. Time-resolved PL, twist-angle or large-twist controls and a heating control would decide.

#### I-3: The model accounts for less than is claimed (E-02, E-03, E-04, E-05)

With a free offset the three lowest calculated levels fall within about 10 meV of X1–X3. Calculated spacings of the six lowest levels are about 20, 28, 10, 9 and 19 meV against 33, 26, 30, 39 and 34 meV fitted (both read from plots), and no assignment covers X4–X6. Eq. 3 is linear in the pump, so as written it gives no saturation or shift; the paper argues these in words from finite occupancy. The bottleneck depends on a cut-off not given in the main text. The model does give an envelope with a dominant intermediate peak for R-type. A parameter table, non-linear occupancy terms and a level assignment are needed.

#### I-4: The linewidth mechanism is not supported (G-01, G-03, G-04)

In the paper's own Fig. 4e fits (component curves read from the PDF), widths at 0.54 % are 33, 26, 27, 38, 38 and 40 meV against 33, 38, 38, 38, 38 and 42 meV unstrained: only X2 and X3 narrow appreciably. Their narrowing does go with a clearer low-energy shoulder. The X3 width is 37.8 meV at 0 % and 37.7 meV at 0.28 %, while the calculated K–Q separation grows from about 18 meV towards 60 meV. The analysis covers one R-type series, not the H-type series that shows the clearest change.

#### I-5: The account of tuning with strain rests on an untested mechanics picture (F-03, F-06)

The cited indentation study finds tension and compression acting together, tension about four times larger [C-004]; no evidence is given that compression acts first and then saturates. The combined curve has a switching point at 0.3 % and a slope near 10 meV per 0.1 % above it, while the data fall at about 19 and then 2 meV per 0.1 %. A contact simulation for this geometry is needed.

#### I-6: The telecom tuning is a 23 nm shift of a broad band in one series (F-05)

The mean wavelength goes from about 1274 to 1297 nm, starting inside the O band. The H-type series does not shift and the Fig. 1e R-type spectrum peaks near 1247 nm. O-band moiré emission at room temperature without strain tuning is already reported [C-011].

## 4. Minor and cosmetic points

- Twist angles, reproducibility and R-type power data are only in the supplement (A-01, B-05, D-08).
- Drift control is asserted without data (A-04). Reversibility is shown for R-type only (B-04).
- "All peaks saturate", the monotonic trend of saturation onset and the shared saturation power hold only in part (D-02, D-03, D-04).
- The thermal explanation and the Boltzmann argument need temperature data and degeneracies (C-03, C-04).
- The same-level repulsion offered for the blueshift is an interpretation without a density estimate (D-07).
- The ∼450 meV potential depth is two to three times values in the paper's own sources [C-001, C-002] (E-01).
- Application statements are outlook (F-07). Room-temperature pressure tuning of moiré excitons is reported in a cited source [C-007] (H-01).
- R-type maximum-strain X3 differs between Fig. 1e (about 0.994 eV) and Fig. 4e (about 0.948 eV) (C-01); the Fig. 1 caption attributes both (d) and (e) to panel (c), which is H-type.
- Ref. 37 is cited for a momentum-direct exciton near 1 eV; its own results are momentum-indirect excitons near 1.6 eV [C-006] (A-03).

## 6. References

Refs. 15, 20, 36 and 46 support their use. Ref. 35 supports tensile strain under indentation but its modelling bears against the sequential picture. Refs. 37 and 39 support in part. Refs. 36 and 39 were read as abstracts only. Ref. 31 carries a published correction to a grant number only [C-016].

## 7. Methods

DFT settings are stated well enough to repeat, and the loading–unloading series is sound practice. Gaps: fit constraints and uncertainties; strain calibration; excitation density and heating; a collection spot larger than the tip apex; model parameters; non-moiré control; number of samples; data and code availability.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Unstrained and strained spectra on several samples of both stackings with a large-twist control (I-1, I-2).
2. A model with stated parameters and non-linear occupancy, compared level by level and with the power series (I-3).
3. Component widths, constraints and uncertainties against strain, and temperature dependence at fixed strain (I-4).
4. A contact-mechanics simulation and the supplement (I-5).
5. Tuning curves with linewidths on several devices (I-6).
6. Time-resolved PL of the components (I-2).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: resolved resonances emerge under strain | established in part |
| C-01: resonances are moiré-confined states | established in part |
| C-05: room-temperature activation and control | established in part |
| D-09: power dependence elucidates dynamics | established in part |
| E-04: model captures all features | established in part |
| F-05: tuning to the second telecom window | established in part |
| H-02: tool for on-demand manipulation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | twist angles and stacking | 1 | Cannot Evaluate | Minor | High |
| A-02 | moiré period | 1 | Supported | — | High |
| A-03 | momentum-direct interlayer exciton near 1 eV | 1 | Supported | — | Medium |
| A-04 | negligible drift | 1 | Unsupported | Minor | High |
| B-01 | unstrained linewidth | 1 | Supported | — | Medium |
| B-02 | no sub-structure before strain | 2 | Contradicted | Major | Medium |
| B-03 | resonances emerge under strain | 2 | Partially Supported | Major | High |
| B-04 | reversibility | 1 | Partially Supported | Minor | High |
| B-05 | reproducibility | 2 | Cannot Evaluate | Minor | High |
| B-06 | six-Gaussian fits | 1 | Supported | — | High |
| C-01 | resonances as moiré-confined states | 2 | Partially Supported | Major | Medium |
| C-02 | resemblance to 4 K data | 1 | Supported | — | High |
| C-03 | thermal explanation of the larger number of peaks | 2 | Unsupported | Minor | Medium |
| C-04 | deviation from a Boltzmann distribution | 2 | Partially Supported | Minor | Medium |
| C-05 | room-temperature activation and control | 2 | Partially Supported | Major | Medium |
| D-01 | higher-energy weight and blueshift | 1 | Supported | — | High |
| D-02 | all peaks saturate | 1 | Partially Supported | Minor | High |
| D-03 | saturation onset rises with energy | 1 | Partially Supported | Minor | High |
| D-04 | one saturation power for amplitude and shift | 2 | Partially Supported | Minor | High |
| D-05 | X3 has the largest 1/S | 1 | Supported | — | Medium |
| D-06 | saturation as support for quantization | 2 | Partially Supported | Major | Medium |
| D-07 | blueshift from same-level repulsion | 2 | Unsupported | Minor | Medium |
| D-08 | R-type power dependence | 1 | Cannot Evaluate | Minor | High |
| D-09 | population dynamics elucidated | 2 | Partially Supported | Major | Medium |
| E-01 | calculated potential depth | 2 | Partially Supported | Minor | Medium |
| E-02 | model describes the measured energies | 2 | Partially Supported | Major | Medium |
| E-03 | phonon bottleneck at E3 | 2 | Cannot Evaluate | Major | High |
| E-04 | model captures all features | 2 | Partially Supported | Major | High |
| E-05 | model accounts for power dependence | 2 | Unsupported | Major | High |
| F-01 | reversible evolution | 1 | Supported | — | High |
| F-02 | non-monotonic first moment | 1 | Supported | — | High |
| F-03 | initial blueshift from compression | 2 | Unsupported | Major | Medium |
| F-04 | calculated tensile rate | 2 | Supported | — | Medium |
| F-05 | tuning to the second telecom window | 2 | Partially Supported | Major | High |
| F-06 | combined model against experiment | 2 | Partially Supported | Major | Medium |
| F-07 | application candidates | 2 | Partially Supported | Minor | Medium |
| G-01 | all resonances narrow | 2 | Contradicted | Major | High |
| G-02 | X3 narrows from 38 to 27 meV | 1 | Supported | — | Medium |
| G-03 | narrowing makes the resonances visible | 2 | Partially Supported | Major | Medium |
| G-04 | intervalley-scattering mechanism | 2 | Unsupported | Major | Medium |
| H-01 | room-temperature active control remains elusive | 2 | Partially Supported | Minor | Medium |
| H-02 | tool for on-demand manipulation | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang (doi:10.1126/sciadv.1601459) | abstract | confirmed |
| C-002 | Tan (doi:10.1103/PhysRevLett.129.247401) | full_text | confirmed |
| C-003 | Lin (doi:10.1038/s41467-024-53083-x) | full_text | confirmed |
| C-004 | Benimetskiy (doi:10.1063/1.5117259) | full_text | confirmed |
| C-005 | Karni (doi:10.1103/PhysRevLett.123.247402) | abstract | confirmed |
| C-006 | Khestanova (doi:10.1021/acsphotonics.2c01930) | full_text | confirmed |
| C-007 | Li (doi:10.1007/s12274-022-4579-9) | abstract | confirmed |
| C-008 | Waters (doi:10.1021/acsnano.0c03414) | full_text | confirmed |
| C-009 | Aslan (doi:10.1103/PhysRevB.98.115308) | abstract | confirmed |
| C-010 | Zhao (doi:10.1021/acs.nanolett.1c03611) | abstract | confirmed |
| C-011 | Huang (doi:10.1126/sciadv.aef5518) | full_text | confirmed |
| C-012 | Sun (doi:10.1038/s41586-022-05193-z) | abstract | confirmed |
| C-013 | Ge (doi:10.1021/acsnano.3c04943) | abstract | confirmed |
| C-014 | Fu (doi:10.1021/acs.jpcc.8b01453) | abstract | confirmed |
| C-015 | Koo (doi:10.1038/s41377-023-01087-5) | abstract | confirmed |
| C-016 | Bai, correction (doi:10.1038/s41563-020-0773-x) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material (Sections I–X) was available; the run was automated so it could not be requested.
- No raw data or code. Component widths were reconstructed from the vector figure; positions and level energies were read from plots.
- Several sources were read as abstracts only (see Appendix B). References not listed there were checked for their record only, and two lookups returned a rate-limit error.
- Lattice constants and the general remarks on degeneracy and oscillator strength are recalled, not checked against a source opened here.
