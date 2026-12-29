# Review of "Hybridized electronic states in TMD heterobilayers revealed by van der Waals tunneling spectroscopy"

| | |
|---|---|
| Paper | arXiv:2612.22808v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material was not available.

## 1. Summary

The paper places TMD bilayers on a graphene electrode outside an hBN tunnel barrier and reads band-structure features from dI/dV, comparing them with DFT. It does show bias features that depend on the TMD stack, persist to room temperature and appear in five bilayer systems, and electroluminescence from the WS2/MoS2 junction. The band-state assignments are weaker than stated. The most important reason: the "prominent" resonance at +1.22 V in WS2/MoS2 is not a peak in the paper's own Figs. 2a and 3, only a faint shoulder. Also, the calculated Γ density of states has no maximum where the largest negative-bias peak is assigned to Γ, and exciton-assisted tunneling, known in this geometry, is not excluded.

**In plain language.** The authors built a sandwich that lets electrons tunnel next to two atom-thin semiconductor layers and saw bumps in the electrical response. The bumps are real, and some match computer predictions. Which electronic states cause them is less certain than the paper says, and another known effect could produce some of them.

## 2. What the paper establishes

- Multiple dI/dV features in TMD bilayers on graphene, without a separate gate (B-01, A-02), with strongly nonlinear tunneling I-V (A-04).
- The large WS2/MoS2 features persist to 300 K (C-01), and a sharp feature drifts with temperature (C-06).
- Positive-bias features at room temperature in four further systems (D-01), with stated positions in the MoSe2-based ones (D-02).
- A QC/KC order at the negative-bias onset compatible with DFT, offered as tentative (B-05); layer-mixed Γ states in DFT (B-08).
- Electroluminescence from the same junction, localized in it, with WS2 and MoS2 exciton lines (E-01, E-03, E-05, E-08, F-03).
- Done well: raw I-V curves are shown, DFT settings are listed, several assignments are labelled tentative, and a monolayer-against-bilayer control was attempted.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The +1.22 V resonance is a faint shoulder (B-02, B-03)

In Fig. 2a the conductance rises monotonically from 0.8 to 1.92 V (0.88, 0.93, 1.31, 2.15 ×10⁻⁶ S at 1.20, 1.32, 1.60, 1.92 V, read from the figure raster, ±0.05). The only structure near 1.22 V is a reduced slope between about 1.2 and 1.35 V, a few per cent of the 1.93 V peak height. Fig. 3 shows the same. The text calls it the "first pronounced resonance" and one of "two prominent" ones. The Γ assignment therefore rests on one clear peak, one weak inflection, and a 0.71 V separation that matches the DFT 0.68 eV. A second-derivative analysis, a second device and monolayer references would settle it.

#### I-2: Assignments on the negative side and the overall match (B-06, B-07)

The calculated conduction-band Γ density of states has no maximum at 2.26 eV (Fig. 2c), where the strongest negative-bias peak is assigned to ΓC. Calculated Q peaks (about 1.9-2.0 eV) and an M peak (about 1.72 eV) are much stronger, and no density of states is computed at M/2. An M peak near 2.2 eV is also close. Measured from KC, the −2.26 V peak sits 0.72 V higher; the ΓC point is 1.10 eV higher. Converting bias to energy (graphene quantum capacitance, about 10 % compression [C-001]) widens the gap. A simulated tunneling spectrum, or a twist or thickness dependence, would test the labels.

#### I-3: Exciton-assisted tunneling is not excluded (B-10, A-03)

The paper states that its features do not coincide with exciton energies. This holds for the lower positive-bias features (+1.22 to +1.33 V), which lie below the A excitons. It is not shown for the upper ones. The paper's WS2/MoS2 electroluminescence gives excitons at 1.88 and 2.00 eV, and the main positive peak is at 1.93 V, with a width of roughly 0.5 V. Its MoSe2-only junction peaks at 1.89 V, near the upper MoSe2-based bilayer peaks (1.92-1.98 V), and the cited study of the same geometry reports a 1.9 V exciton-assisted resonance in monolayer MoSe2 [C-001]. So "low field on the TMD" does not by itself make the features intrinsic band structure. Monolayer references and the temperature and dielectric dependence of the peaks compared with photoluminescence would decide.

#### I-4: Temperature persistence does not show the states are intrinsic (C-02)

Defect levels in the barrier or at interfaces can survive heating, and the paper's own possibly defect-related sharp feature persists to 190 K. The abstract of the cited STM paper does not address this [C-003]; its full text was not read.

#### I-5: Γ assignment in the other bilayers is compatible, not identified (D-03)

The 0.66 V separations (about 0.59 eV after the graphene correction) are near the DFT 0.63 eV and published bilayer splittings of 0.72 ± 0.1 eV [C-002]. That makes the assignment plausible. One separation cannot exclude an exciton-assisted upper peak, and the supporting Γ-resolved DOS is in the missing supplement.

#### I-6: The method claim is broader than what is validated (F-01)

The same junction geometry appears in the cited work [C-001], van der Waals tunnel junction spectroscopy is established [C-008], and tunneling has probed few-layer TMD bands before [C-005]. Applying it to bilayers is a reasonable extension; extracting intrinsic band structure still needs a benchmark on known materials, a stated energy conversion and exclusion of inelastic channels.

## 4. Minor and cosmetic points

- The barrier contrast with earlier work is wrong as worded (E-02): the paper says electroluminescence typically needed hBN of about 2 nm [25], but that study's main MoSe2 device emits with about 3.3 nm [C-001]. Its thicker devices did not emit and one WSe2 device used a thinner barrier, so the statement needs rewording. The observed emission (E-01) is unaffected.
- Twist below 1° rests on visual edge alignment; 0° and 60° are not distinguished (A-01).
- Refs. [23, 24] do not concern STM (A-06); STS has resolved TMD critical points (F-02).
- The Au density-of-states explanation of the asymmetry is untested (A-05).
- No separate KV feature; its marker is at 1.36-1.39 V, not 1.32 V (B-04). The QC2 explanation is unfitted (B-11).
- Fig. 3 guides move QC by about 100 mV against the 36 mV in the text; the curve maxima seem to move less than the guide (C-04). Broadening and Γ robustness are not quantified (C-03, C-05).
- "No drastic twist change" is untested (D-05); the mismatched-bilayer Γ labels are tentative (D-04).
- EL intensity does not simply follow current (E-04); the 840 nm assignment is untested (E-06); the MoS2 band shifts below 2.0 V and the Fig. 5d inset is offset by about 0.1 V from the main map (E-07). Fig. 5 temperature is not stated.
- Fig. 1b caption swaps the curve colours. Fig. 4 panels read WSe2/WS2 and WSe2/MoS2 while the text reads WS2/WSe2 and MoS2/WSe2.
- Negative-bias EL is described once with two bands and once with three. The sentence citing Figure S12 (p. 3) is broken.
- Ref. [37] is printed with "ws2"; its title says WSe2. Ref. [9] has a correction notice on record.
- MoSe2/WSe2 conductance differs by about a thousandfold between Fig. 1b and Fig. 4e without explanation.

## 6. References

[25] is inconsistent with the barrier statement as worded and supplies the main alternative. [23] and [24] do not support the STM sentence. [37] supports in part. [28] and [29] could be read only as abstracts, so what they are cited for was not checked. All 40 bibliographic records resolve.

## 7. Methods

Sound: listed DFT settings, shown I-V curves, temperature series, EL imaging. Gaps: no bias-to-energy conversion; no peak criterion, smoothing details or uncertainties; no TMD-free reference shown; DFT stacking not stated; one spectrum per system with no device count; supplement and data not available.

## 8. What would settle the open questions

1. Monolayer, bilayer and TMD-free junctions on one hBN flake, per material pair. (Smallest set for I-1, I-3, I-5, together with item 2.)
2. d²I/dV² and fitted peaks with uncertainties from raw data of several devices.
3. A transport simulation with momentum matching and graphene electrostatics against the whole WS2/MoS2 spectrum.
4. Temperature and dielectric dependence of peak positions compared with exciton photoluminescence.
5. Post the supplement, raw data and device table.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Multiple dI/dV features | established |
| B-02: First pronounced resonance at +1.22 V | established in part |
| B-03: Prominent resonances are hybridized Gamma states | established in part |
| B-07: Sequence and spacing support assignments | established in part |
| C-01: Persistence to room temperature | established |
| D-01: Features in all four further systems | established |
| D-03: DFT splitting supports Gamma assignment | established in part |
| E-01: Electroluminescence from the same junction | established |
| F-01: New method for intrinsic band structure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Twist angle below 1 degree | 1 | Unsupported | Minor | High |
| A-02 | Probed without gate or applied field | 1 | Supported | none | Medium |
| A-03 | Spectra reflect intrinsic structure | 2 | Partially Supported | Major | Medium |
| A-04 | I-V shape consistent with tunneling | 1 | Supported | none | High |
| A-05 | Origin of bias asymmetry | 2 | Partially Supported | Minor | Medium |
| A-06 | STM fields alter states | 2 | Unsupported | Minor | Medium |
| B-01 | Multiple dI/dV features | 1 | Supported | none | High |
| B-02 | First pronounced resonance at +1.22 V | 2 | Partially Supported | Major | High |
| B-03 | Prominent resonances are hybridized Gamma states | 2 | Partially Supported | Major | Medium |
| B-04 | Weak KV and MV features | 2 | Unsupported | Minor | High |
| B-05 | QC and KC at the negative-bias onset | 2 | Supported | none | Medium |
| B-06 | Assignment of −1.98 and −2.26 V | 2 | Unsupported | Major | Medium |
| B-07 | Sequence and spacing support assignments | 2 | Partially Supported | Major | Medium |
| B-08 | DFT hybridization at Gamma, not K | 1 | Supported | none | High |
| B-09 | Agreement with published STS | 2 | Cannot Evaluate | Minor | Low |
| B-10 | Features do not coincide with excitons | 2 | Partially Supported | Major | Medium |
| B-11 | QC2 explains small spacing | 2 | Unsupported | Minor | Medium |
| C-01 | Persistence to room temperature | 1 | Supported | none | High |
| C-02 | Temperature persistence implies intrinsic states | 2 | Unsupported | Major | Medium |
| C-03 | Origin of broadening | 1 | Partially Supported | Minor | Medium |
| C-04 | Different thermal shifts of Gamma-C and QC | 2 | Unsupported | Minor | Medium |
| C-05 | Gamma states survive better | 2 | Unsupported | Minor | Medium |
| C-06 | Moving weak resonance | 1 | Supported | none | Medium |
| D-01 | Features in all four further systems | 1 | Supported | none | High |
| D-02 | MoSe2 and MoSe2/WSe2 positions | 1 | Supported | none | High |
| D-03 | DFT splitting supports Gamma assignment | 2 | Partially Supported | Major | Medium |
| D-04 | Tentative assignment in mismatched bilayers | 2 | Unsupported | Minor | High |
| D-05 | No drastic twist dependence expected | 2 | Unsupported | Minor | Medium |
| D-06 | Heterobilayer features absent in monolayer reference | 2 | Cannot Evaluate | Minor | High |
| E-01 | Electroluminescence from the same junction | 1 | Supported | none | High |
| E-02 | Thicker barrier than earlier studies | 2 | Contradicted | Minor | Medium |
| E-03 | Emission localized in the junction | 1 | Supported | none | Medium |
| E-04 | EL follows the current | 1 | Partially Supported | Minor | Medium |
| E-05 | Emitters are WS2 and MoS2 excitons | 1 | Supported | none | Medium |
| E-06 | Interlayer exciton emission and broadening | 2 | Unsupported | Minor | Medium |
| E-07 | Spectral positions unchanged with bias | 1 | Partially Supported | Minor | High |
| E-08 | Energy-transfer mechanism | 2 | Supported | none | Medium |
| F-01 | New method for intrinsic band structure | 2 | Partially Supported | Major | Medium |
| F-02 | STM band structure is hard | 1 | Partially Supported | Minor | Medium |
| F-03 | Two signatures in one device | 1 | Supported | none | High |
| F-04 | Band structure determines properties | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Wang et al., Exciton-assisted electron tunnelling in van der Waals heterostructures, Nature Materials 22, 1094 (2023) | full_text | confirmed |
| C-002 | C. Zhang et al., Probing critical point energies of transition metal dichalcogenides: surprising indirect gap of single layer WSe2, Nano Letters 15, 6494 (2015); read as arXiv:1412.8487v2 | full_text | corrected |
| C-003 | H. M. Hill et al., Band alignment in MoS2/WS2 transition metal dichalcogenide heterostructures probed by STM and STS, Nano Letters 16, 4831 (2016) | abstract | confirmed |
| C-004 | B. Pielić et al., Electronic structure of quasi-freestanding WS2/MoS2 heterostructures, ACS Appl. Mater. Interfaces 13, 50552 (2021) | abstract | confirmed |
| C-005 | K. Kinoshita et al., Polarity-dependent twist-controlled resonant tunneling device based on few-layer WSe2, Phys. Rev. Research 5, 043292 (2023) | abstract | confirmed |
| C-006 | D. K. Efetov and P. Kim, Controlling electron-phonon interactions in graphene at ultrahigh carrier densities, Phys. Rev. Lett. 105, 256805 (2010) | abstract | confirmed |
| C-007 | Y. Zhang et al., Direct observation of a widely tunable bandgap in bilayer graphene, Nature 459, 820 (2009) | abstract | confirmed |
| C-008 | T. Dvir et al., Spectroscopy of bulk and few-layer superconducting NbSe2 with van der Waals tunnel junctions, Nature Communications 9, 598 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplement (Figs. S1-S3, S12, S13, S15, S17, S18; Tables S2, S4; processing details) was not available; no published version or ancillary files were found.
- All cited sources were opened, several only as abstracts: [28] and [29] read as abstracts only; [37] and [23], [24], C-008 as abstracts. The other background references were checked for their records only.
- Curve values and marker positions were read from figure rasters; no numerical data were available.
- The quantum-capacitance correction is an estimate with assumed ε = 3.76 and d = 3.5 nm and no residual doping.
