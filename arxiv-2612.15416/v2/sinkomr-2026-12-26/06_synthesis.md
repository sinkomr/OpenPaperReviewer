# Review of "Advanced analysis of beam-offset frequency-domain thermoreflectance with a line-shaped heater: A contactless tool for studying directional thermal transport"

| | |
|---|---|
| Paper | arXiv:2612.15416v2 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6; effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper extends line-heater beam-offset FDTR with a finite-length multilayer model, a line-length rule, a crossover criterion for gold on glass, and a nanoparticle transducer. The core method holds up: point and line heaters agree on a Si membrane, the two-layer model is correct, and large-offset fitting with free constants is insensitive to beam widths. The most important problem is that the explanation of the low-frequency deviations is not shown quantitatively (C-02): the stated 400 µm line predicts a few per cent on the SiNx membrane, where about 20 % is seen, and also falls short on Si. The nanoparticle layer also adds about 10 % heat capacity that the SiNx analysis ignores (D-02), and the amplitude threshold of four penetration depths already carries about 8 % bias (C-01).

**In plain language.** The authors heat a sample with a thin line of laser light and watch how the warmth spreads sideways. The measurement and most of the mathematics work. The odd results at slow heating are put down to the line being too short, but a line of the stated length would cause smaller effects than those seen: either the line acts shorter than stated or heat leaks away as well. The gold dots used to make a clear film measurable also store some heat that was not counted.

## 2. What the paper establishes

- A correct finite-line multilayer model (A-02) and a fit strategy that removes beam-width dependence (A-03).
- Si membrane: point and line heaters agree within 3.4 % (B-01), with separate amplitude and phase values as a useful diagnostic (B-02), and a diffusivity consistent with earlier work (B-03).
- For the Si membrane, a finite line gives the direction and onset of the low-frequency collapse (part of C-02).
- The low-frequency splits on both membranes set in at a similar penetration depth (C-03).
- Gold on glass: the two conductivities are separable when heat capacities and thickness are fixed (E-01); the crossover formula scales correctly (E-02).
- The gold film does not change the finite-length transition (C-05, recomputed by this review).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The stated line length does not reproduce the low-frequency deviations (C-02)

At 63 Hz on SiNx, μ = 60 µm and l/μ = 6.6. A finite line of 400 µm, computed by this review, shifts D_A by +3 % and D_φ by +5 %; Fig. 3c shows about -20 % and +21 % (readings ±0.005 mm²/s). On Si at 1.6 kHz it predicts D_A ≈ 64 mm²/s against about 52 read from Fig. 2f. The paper shows no calculation for either membrane. A shorter effective line (about 200 µm for SiNx, 260 µm for Si) would bring the model much closer on both, as the authors' explanation requires. Alternatively heat loss adds on SiNx: one rate Γ ≈ 78 s⁻¹ follows the SiNx points at 63-251 Hz more closely still, but implies a high loss coefficient (about 9 W m⁻² K⁻¹) that was not measured. The data do not decide. A measured line profile, two line lengths or a pressure series would.

![D_A and D_phi on SiNx: measured, heat-loss model, two finite-length models](figures/sinx_loss_vs_length.png)

*What to look at. Points are read from Fig. 3c of Freund et al., arXiv:2612.15416v2; the figure is redrawn by the reviewer with model curves added. Solid: long line with loss. Dashed: the stated 400 µm line without loss. Dotted: a hypothetical 200 µm line without loss.*

#### I-2: "Four penetration depths" does not give an undistorted amplitude (C-01)

The ten-depth phase rule is confirmed (D_φ within 0.2 % at l/μ = 10). At l/μ = 4 the reviewer finds D_A 8 % low and D_φ 19 % high (400 µm line, offsets 15-100 µm). State the rule with a tolerance, and use about 5 for amplitude at the 3 % level, or 10 for both.

#### I-3: The nanoparticle transducer stores heat (D-02)

Lateral conduction through disconnected islands is plausibly negligible, but heat capacity is not: nominal 5 nm Au against 50 nm SiNx gives a ratio of about 0.10, so the reported D is about 9 % below that of the bare membrane. A thickness series, or a correction with the deposited mass, would fix it.

## 4. Minor and cosmetic points

- Quoted errors on k (±0.01, ±1) are fit statistics; k_glass and k_Au scale 1:1 with the assumed glass heat capacity, and a 1 % offset-scale error gives 2-3 % (E-03, E-07).
- Separation of k_glass does not need data on both sides of the crossover: above 800 Hz alone separates them nearly as well (E-08).
- D = 0.71 mm²/s is about 30 % below the value derived from Ref. [40] (D-04).
- The quoted 28 % Fuchs-Sondheimer reduction differs from the measured 17 % (B-05).
- In-plane specificity and anisotropic extension are not demonstrated on glass or an anisotropic sample (E-09, F-01).
- Resistivity and plasmon-enhancement evidence is not available (D-01, D-03).
- Sec. 5 has "≳ 4 μ" where "≲ 4 μ" is meant (C-09). The glass is described as 45 nm Au; Sec. 3.2 says 40 nm Au on 5 nm Ti.

## 6. References

[25] supports its uses. [40] supports the SiNx comparison only in part. [38] could not be read beyond the abstract. [34] and [30] (Table 1 criteria) and the handbooks [37], [41] were not verified.

## 7. Methods

Sound: amplitude and phase reported separately, product method, two heater geometries on one sample, vacuum, a pump-leak phase reference, balanced detection. Gaps: no line-profile measurement, no model overlay or heat-loss test at low frequency, no uncertainty budget, no offset-calibration uncertainty, no repeats, fit windows left to the SI, data on request only.

## 8. What would settle the open questions

1. The measured line profile, and SiNx at two pressures or two line lengths (I-1).
2. SiNx with two or three gold thicknesses (I-3).
3. A fine l/μ scan with a stated tolerance (I-2).
4. An uncertainty budget for the glass fit.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: line heater confines heat flow; sensitive to in-plane | established |
| A-02: finite-length multilayer model | established |
| A-03: insensitive to beam widths | established |
| E-01: simultaneous k of film and substrate | established |
| E-02: crossover criterion | established |
| B-01: point and line agree within 5 % | established |
| B-02: amplitude/phase internal validation | established |
| C-01: minimum length 10 μ and 4 μ | established in part |
| C-02: design rule explains both membranes | established in part |
| D-02: sample-dominated, single-material analysis | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Line heater and large offsets | 1 | Supported | none | High |
| A-02 | Multilayer finite-length model | 2 | Supported | none | High |
| A-03 | Insensitivity to beam widths | 2 | Supported | none | High |
| A-04 | Product method | 1 | Supported | none | High |
| A-05 | Phase slope across dimensionalities | 1 | Supported | none | High |
| B-01 | Point and line agreement | 1 | Supported | none | High |
| B-02 | Amplitude-phase validation | 1 | Supported | none | High |
| B-03 | Si membrane diffusivity | 1 | Supported | none | High |
| B-04 | Si heat losses negligible | 1 | Supported | none | High |
| B-05 | Surface scattering size | 1 | Partially Supported | Minor | Medium |
| B-06 | Single-frequency determination | 1 | Supported | none | High |
| B-07 | Sample edges ruled out | 1 | Supported | none | High |
| C-01 | Minimum line length | 2 | Partially Supported | Major | Medium |
| C-02 | Design rule explains both membranes | 2 | Partially Supported | Major | Medium |
| C-03 | Same penetration depth on both membranes | 2 | Supported | none | Medium |
| C-04 | Only length ratios matter | 1 | Supported | none | High |
| C-05 | Gold film does not change the transition | 2 | Supported | none | High |
| C-06 | Lower frequency bound | 1 | Supported | none | High |
| C-07 | Novelty of line-length analysis | 2 | Supported | none | Medium |
| C-08 | Slower amplitude decay | 1 | Supported | none | High |
| C-09 | Conclusion inequality | 1 | Contradicted | Cosmetic | High |
| D-01 | Non-percolating coating | 2 | Cannot Evaluate | Minor | Medium |
| D-02 | Sample-dominated transport | 2 | Partially Supported | Major | High |
| D-03 | Plasmonic enhancement | 2 | Cannot Evaluate | Minor | Medium |
| D-04 | SiNx value matches literature | 1 | Partially Supported | Minor | High |
| D-05 | Optical penetration irrelevant | 1 | Supported | none | High |
| E-01 | Simultaneous determination | 2 | Supported | none | High |
| E-02 | Crossover criterion | 2 | Supported | none | High |
| E-03 | Fitted conductivities and errors | 1 | Partially Supported | Minor | High |
| E-04 | Glass against literature | 1 | Supported | none | Medium |
| E-05 | Gold film below bulk | 1 | Supported | none | Medium |
| E-06 | Fit reproduces data | 1 | Supported | none | Medium |
| E-07 | Which parameters are correlated | 2 | Partially Supported | Minor | High |
| E-08 | Separating feature at the crossover | 2 | Partially Supported | Minor | Medium |
| E-09 | In-plane conductivity of an insulator | 2 | Partially Supported | Minor | High |
| F-01 | No precise beam widths, extends to anisotropy | 2 | Partially Supported | Minor | Medium |
| F-02 | Relevance to other line-heater methods | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Xu et al., doi:10.1016/j.ijheatmasstransfer.2023.124376 | full_text | confirmed |
| C-002 | H. Ftouni et al., doi:10.1103/PhysRevB.92.125439 | full_text | confirmed |
| C-003 | E. Chávez-Ángel et al., doi:10.1063/1.4861796 | abstract | confirmed |
| C-004 | L. A. Pérez et al., doi:10.1063/5.0066166 | full_text | confirmed |
| C-006 | A. Mendioroz et al., doi:10.1063/1.3176467 | abstract | confirmed |
| C-010 | J. P. Feser, doi:10.1063/1.4897622 | abstract | confirmed |
| C-007 | A. Jacquot et al., doi:10.1063/1.1459611 | abstract | unverified |
| C-008 | T. Ishizaki, doi:10.1016/j.infrared.2019.04.023 | metadata | unverified |
| C-009 | Y. S. Touloukian (Ed.), Thermophysical properties of matter (1979), the paper's [37] | none | unverified |
| C-011 | F. Cardarelli, Materials Handbook (2000), the paper's [41] | none | unverified |

## Appendix C: Limits of this review

- The Supplementary Information (Figs. S1-S5, Secs. S2-S5) was not available.
- Raw data were not available; SiNx and Si values were read from the figures by eye at 400 dpi.
- The effective-length values in I-1 come from a coarse scan against values read by eye; they are not a fit of raw data.
- The reviewer's calculations are independent implementations (line-source integrals; a film-on-substrate Green's function), with beam widths neglected in the membrane calculation; they are not the authors' code.
- [38] read only as abstract; [34], [30], [37], [41] not read; [25], [22], [40] read as arXiv preprints.
- Most background references were not checked.
