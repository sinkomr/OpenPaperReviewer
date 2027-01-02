# Review of "Interface Engineering Enhances Thermal Cycling Stability of Triple-Cation Perovskite Solar Cells under Low-Earth-Orbit Conditions"

| | |
|---|---|
| Paper | arXiv:2612.05596v1 |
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

The paper compares triple-cation p-i-n cells whose 2PACz hole contact is unwashed, ethanol-washed or DMF-washed, and tracks them in situ through -150 to +150 °C in vacuum under light. In the in-situ traces the washed devices hold more of their initial efficiency than the control during one cycle. There is one trace per treatment, with no device number or spread. The mechanisms are not established. The lattice-strain explanation is contradicted by the paper's own diffraction patterns, whose peak shifts are the same at every angle, including a substrate peak. The "AM0" efficiencies imply normalisation to about 85 mW/cm², not the 137 mW/cm² of AM0. Several statements about medians, rankings, EQE, leakage and transient times disagree with the figures and tables beside them.

**In plain language.** The authors rinsed one very thin layer inside a solar cell and tested how the cells cope with extreme hot and cold in conditions meant to resemble space. The rinsed cells shown did somewhat better, but only one result for each is shown, with no spread. The paper's explanations for why are not shown, and the "space sunlight" efficiencies imply a weaker light than sunlight in space.

## 2. What the paper establishes

- Washing changes the surface: contact angle rises (A-01) and the photoemission onset of the bare SAM shifts from about 5.9 to 5.6 eV (A-03).
- The perovskite shows the same phase on all three layers, with coinciding surface onsets (B-01, B-04) and unchanged PL peak position after cycling (E-03).
- Median PCE and FF of the batches are somewhat higher with washed layers, under both light sources (C-01).
- The plotted in-situ traces show the control falling to about half its initial PCE near +150 °C while the ethanol and DMF devices stay higher (D-01), and the 48 h recovery values are reported consistently with Fig. 4d (D-10).
- Measuring J-V in situ during cycling under light and vacuum, with both scan directions, is a sound and informative design.

## 3. Main problems

### 3.1 Critical

#### I-1: The strain mechanism is not supported by the diffraction data (B-02, E-02, E-05, F-06)

ET minus control is about -0.14° before cycling and -0.16 to -0.25° after, for every reflection between 13.8° and 50° and for the substrate peak near 30° (read from the embedded figures, ±0.05°). Strain gives Δ(2θ) = -2 tanθ · e, which would roughly quadruple the shift across this range. The before-to-after shifts the paper compares are rigid too. A rigid shift is what a sample-height or zero offset gives. Independently, the sign argument is reversed: relaxing in-plane compression reduces the out-of-plane spacing, raising 2θ; and films on ITO/glass are reported to be in in-plane tension [C-002, C-006]. The grain-area correspondence (E-05) rests on the same shifts. A referenced or sin²ψ measurement would settle it.

![Peak-position difference against angle](figures/xrd_shift_vs_angle.png)

*What to look at: the measured differences are flat, not rising with angle as the dashed strain curves do. Redrawn by this review from peak positions measured in Figs. 2a and 5a of Verma and Jagadamma, arXiv:2612.05596v1.*

#### I-2: Energetic alignment is not linked to cycling stability (F-05)

The level shifts (Fig. 1e) are measured on bare SAM films, once. With perovskite on top the onsets coincide (Fig. 2c), VOC does not change before cycling, and no experiment connects the levels to the loss during cycling. A series that varies alignment alone, over many devices, would be needed.

### 3.2 Major

#### I-3: The "AM0" light level and the conclusions drawn from it (F-01, C-05, C-06)

JSC·VOC·FF/PCE from Table 2 gives Pin = 84.7-85.1 mW/cm²; Table 1 gives 99.9. AM0 is 1367 W/m² [C-004]. The tabulated efficiencies are higher than under AM1.5G, but they are not shown to be AM0 efficiencies (C-05). The claim that washed layers give the better combination under both sources holds for median PCE, not for hysteresis, and the control has the highest champion "AM0" PCE and FF in Table 2 (C-06). The source spectrum and measured power are needed.

#### I-4: The temperature coefficient is a two-point value from one trace (D-06, D-07, F-02)

All six coefficients equal (P at the 150 °C point - P at RT)/P(RT)/130 K. The ethanol trace first falls to 0.64 and returns, and -0.062 %/°C is its reverse scan only (forward -0.135). This supports "less loss at the 150 °C point in one trace", not a temperature coefficient, and the comparison with literature coefficients [C-005] is between unlike quantities.

![In-situ normalised PCE traces](figures/fig4abc_insitu.png)

*What to look at: the single-point dip in (b) and the 150 °C points from which the coefficients follow. From Fig. 4a-c of Verma and Jagadamma, arXiv:2612.05596v1; cropped and enlarged.*

#### I-5: Retention and recovery differences are unreplicated, with inconsistent values (D-02, F-03, F-04)

The quoted "Post" values differ from the in-situ end points by up to 17 points, with the ethanol forward/reverse order reversed. The 48 h advantage over the control is 3-7 points. Replicates with spread and a definition of the Post measurement would settle it.

#### I-6: Interface attribution and leakage (D-05, E-06, F-07)

Unchanged EQE, apart from a 6 % loss in the control (D-04), does not separate buried interface from bulk or top contact. Ethanol leakage rises roughly 70-100 fold from Pre to recovery (Fig. 6b) although it is described as minimal; it is much lower than the others only immediately after cycling. The control's post-cycling dark curve implies a shunt near 50 Ω cm², which is hard to reconcile with its 85-92 % FF retention.

#### I-7: Median JSC and PL interpretation (C-02, B-03)

Fig. 3c shows the control with the highest median JSC under AM1.5G, opposite to the text. Lower steady-state PL is read as faster extraction and less recombination; it can equally be added interfacial non-radiative loss [C-003].

#### I-8: Monolayer structure (A-02)

A smoother, denser (p. 4: well-oriented) monolayer is inferred from a contact angle and level shifts; roughness, coverage and orientation were not measured.

#### I-9: Ten-cycle result (F-08)

The ~65 % figure appears only in Fig. S6, not supplied, and only ethanol devices were cycled, so it cannot show an effect of washing.

## 4. Minor and cosmetic points

- A-04: "HOMO decreases progressively" does not match the values.
- B-05, C-03, C-04: grain-area and champion-device statements need uncertainties; the champion gain is 8-11 %, and ethanol Rsh is below control.
- D-04: the control's integrated JSC falls about 6 % in Fig. 4h although the spectra are described as showing minimal variation.
- E-08: the 9.4 µs time constant cannot describe the plotted decay (a 9.4 µs exponential would take the signal from 0.83 at 6 µs to 0.54 at 10 µs, not 0.05); the later, broader control recovery curve itself is real.
- D-03, D-08: VOC matters for the ethanol reverse scan; the cooling "coefficient" is a recovery in time.
- E-10: a 10 % single-film PL difference is assigned to defects.
- F-11: the data DOI did not resolve on 2026-12-26.
- Cannot Evaluate items resting on missing supplementary material: D-09, E-01, E-04, E-07, E-09.
- F-09: priority ("first study") cannot be established from what was read.
- The text gives the PL order as control > ET > DMF; Fig. 2b shows control > DMF > ethanol. The control AM0 Rsh range in the text does not match Table 2.
- References: [10] has a DOI that resolves to a different work [C-015]; [15], [21], [22] give only a publisher home page; [28] and [35] do not identify a source; [5] and [6] do not address thermal expansion (F-10).

## 6. References

[36], [29], [17], [19], [20] support their use (some from abstracts only). [26] supports in part (Me-4PACz, not 2PACz). [5] (full text) and [6] (abstract) do not address the thermal-expansion sentence. [10] and [4] could not be read.

## 7. Methods

The in-situ measurement and two-direction scans are sound. There is no experimental section, no device number for cycling, no isothermal light-soak control, no irradiance calibration for "AM0", no strain reference for XRD and no stated fit models. See `05_methods.md`.

## 8. What would settle the open questions

The first two would resolve the Critical findings.

1. sin²ψ or internally referenced XRD before and after cycling (I-1).
2. Many devices with varied alignment, cycled together (I-2).
3. Several devices per treatment in one cycling run, plus a room-temperature light-soak control in vacuum (I-4, I-5, I-9).
4. Source spectrum and Pin at the sample (I-3).
5. Methods section, supplementary file, resolving data record.
6. TRPL or PLQY, raw TPC transients, dark J-V on identified devices (I-6, I-7; E-08).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: Testing under AM0-equivalent illumination | established in part |
| F-02: Temperature coefficient cut to -0.06 %/°C | established in part |
| F-03: Interface engineering improves in-situ resilience | established in part |
| F-04: Better recovery of about 85 % | established in part |
| F-05: Energetic alignment is a reason | not established |
| F-06: Strain relaxation is a reason | contradicted |
| F-07: Leakage suppressed by intact interface | established in part |
| F-08: About 65 % after ten accelerated cycles | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Contact angles rise with washing | 1 | Supported | none | High |
| A-02 | ET treatment gives a smoother, denser monolayer | 2 | Unsupported | Major | Medium |
| A-03 | SAM emission onsets | 1 | Supported | none | Medium |
| A-04 | Solvent treatment tunes dipole and HOMO | 2 | Partially Supported | Minor | Medium |
| B-01 | Cubic perovskite on all three layers | 1 | Supported | none | High |
| B-02 | Peak shift as relief of compressive strain | 2 | Contradicted | Major | High |
| B-03 | PL quenching means better extraction and less recombination | 2 | Unsupported | Major | Medium |
| B-04 | Perovskite surface onset converges | 1 | Supported | none | High |
| B-05 | Grain area rises 3-7 % | 1 | Partially Supported | Minor | Medium |
| C-01 | Median PCE and FF rise with washing | 1 | Supported | none | Medium |
| C-02 | Median JSC rises with washing | 1 | Contradicted | Major | High |
| C-03 | Champion PCE 10-12 % higher | 1 | Partially Supported | Minor | High |
| C-04 | Shunt and series resistance trends | 2 | Partially Supported | Minor | Medium |
| C-05 | Higher PCE under AM0 | 2 | Unsupported | Major | Medium |
| C-06 | Washed layers better under both spectra | 2 | Partially Supported | Major | High |
| D-01 | In-situ behaviour of the three devices | 2 | Supported | none | High |
| D-02 | Retention straight after cycling | 2 | Partially Supported | Major | Medium |
| D-03 | Losses governed by fill factor | 1 | Partially Supported | Minor | Medium |
| D-04 | EQE and integrated JSC unchanged | 1 | Partially Supported | Minor | High |
| D-05 | Differences arise at the buried interface | 2 | Unsupported | Major | Medium |
| D-06 | Heating coefficients | 2 | Partially Supported | Major | High |
| D-07 | Small coefficient confirms robust interface | 2 | Unsupported | Major | High |
| D-08 | Cooling-stage coefficients | 1 | Partially Supported | Minor | Medium |
| D-09 | Series resistance changes | 1 | Cannot Evaluate | Minor | High |
| D-10 | 48 h recovery values | 2 | Supported | none | Medium |
| E-01 | Absorption unchanged | 1 | Cannot Evaluate | Minor | High |
| E-02 | Post-cycling lattice expansion, largest for ET | 2 | Contradicted | Major | High |
| E-03 | PL position and onsets similar after cycling | 1 | Supported | none | Medium |
| E-04 | Work function falls after cycling | 1 | Cannot Evaluate | Minor | High |
| E-05 | Domain shrinkage matches strain relaxation | 2 | Unsupported | Major | High |
| E-06 | ET leakage barely changes | 2 | Contradicted | Major | High |
| E-07 | Ideality factor changes | 1 | Cannot Evaluate | Minor | High |
| E-08 | Time constants from single-exponential TPC fits | 2 | Contradicted | Minor | High |
| E-09 | Light-intensity VOC | 1 | Cannot Evaluate | Minor | High |
| E-10 | Lower control PL due to defects | 2 | Unsupported | Minor | Medium |
| F-01 | Testing under AM0-equivalent illumination | 2 | Partially Supported | Major | High |
| F-02 | Temperature coefficient cut to -0.06 %/°C | 2 | Partially Supported | Major | High |
| F-03 | Interface engineering improves in-situ resilience | 2 | Partially Supported | Major | Medium |
| F-04 | Better recovery of about 85 % | 2 | Partially Supported | Major | Medium |
| F-05 | Energetic alignment is a reason | 2 | Unsupported | Critical | Medium |
| F-06 | Strain relaxation is a reason | 2 | Contradicted | Critical | High |
| F-07 | Leakage suppressed by intact interface | 2 | Partially Supported | Major | Medium |
| F-08 | About 65 % after ten accelerated cycles | 2 | Cannot Evaluate | Major | High |
| F-09 | First study of this kind | 2 | Cannot Evaluate | Minor | Low |
| F-10 | Thermal-expansion effects as cited | 1 | Supported | none | Medium |
| F-11 | Data are accessible | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Domanski, E. A. Alharbi, A. Hagfeldt, M. Grätzel, W. Tress, Systematic investigation of the impact of operation conditions on the degradation behaviour of perovskite solar cells, Nature Energy (2018) | metadata | unverified |
| C-002 | J. Zhao, Y. Deng, H. Wei et al., Strained hybrid perovskite thin films and their impact on the intrinsic stability of perovskite solar cells, Science Advances (2017) | full_text | confirmed |
| C-003 | M. Stolterfoht, P. Caprioglio, C. M. Wolff et al., The perovskite/transport layer interfaces dominate non-radiative recombination in efficient perovskite solar cells, arXiv (2018) | full_text | confirmed |
| C-004 | S. Özen, E. Beier, F. Peña-Camargo et al., Performance Constraints of All-Perovskite Tandem Solar Cells in Low-Intensity, Low-Temperature Environments, Advanced Materials (2025) | full_text | confirmed |
| C-005 | T. Moot et al., Temperature Coefficients of Perovskite Photovoltaics for Energy Yield Calculations, ACS Energy Letters (2021) | full_text | confirmed |
| C-006 | C. Zhu, X. Niu, Y. Fu et al., Strain engineering in perovskite solar cells and its impacts on carrier dynamics, Nature Communications (2019) | full_text | confirmed |
| C-007 | D. Yun et al., Interfacial stability of organic-based hole transport layers in perovskite photovoltaics for space-like thermal environments, Communications Engineering (2026) | full_text | confirmed |
| C-008 | X. Lu et al., Reliable In Situ Probing of Perovskite Solar Cells Under Space-Relevant Vacuum-Thermal Cycling, Solar RRL (2026) | abstract | confirmed |
| C-009 | C. Yilmaz et al., Perovskite solar cells with enhanced thermal fatigue resistance under extreme temperature cycling, Nature Communications (2026) | abstract | confirmed |
| C-010 | Y. C. Zhao et al., Quantification of light-enhanced ionic transport in lead iodide perovskite thin films and its solar cell applications, Light: Science & Applications (2016) | full_text | confirmed |
| C-011 | C. Eames et al., Ionic transport in hybrid lead iodide perovskite solar cells, Nature Communications (2015) | abstract | confirmed |
| C-012 | R. Grzibovskis et al., Energy-Level Interpretation of Carbazole Derivatives in Self-Assembling Monolayer, Molecules (2024) | full_text | confirmed |
| C-013 | J. B. Landgraf et al., Understanding Postdeposition Treatments of Hole-Transporting Self-Assembling Molecules for Perovskite/Silicon Tandem Solar Cells, Advanced Functional Materials (2025) | abstract | confirmed |
| C-014 | M. V. Khenkin et al., Consensus statement for stability assessment and reporting for perovskite photovoltaics based on ISOS procedures, Nature Energy (2020) | abstract | corrected |
| C-015 | G. Lv et al., Perovskite solar cells for space applications, Sustainable Energy & Fuels (2026) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary material was not supplied and no published version was found.
- Peak positions and plotted values were read from raster figures embedded in the PDF; no raw data.
- [4] and [10] were not read; [6], [17], [20], [26] and the ISOS statement were read as abstracts.
- The AM0 irradiance is taken from a recent article that states it, not from the ASTM E490 standard itself, which was not reachable.
- Novelty was checked with one web search only.
