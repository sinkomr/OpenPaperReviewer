# Review of "Two channels of magnetic renormalization in the terahertz lattice response of FePS3"

| | |
|---|---|
| Paper | arXiv:2611.20102, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports THz transmission of a FePS3 crystal from 1.6 to 300 K and to 7 T. It finds two absorption bands, frequency anomalies at TN, linewidth and strength changes it ties to short-range spin correlations, and a feature near 3.2 T that it reads as critical slowing down. The bands, the sign change of the lower-pair splitting near TN, the stiffening of one component and softening of the other, the abrupt frequency changes below TN and the concentration of the field response in one mode and orientation are shown. The interpretations are not shown as strongly as stated. The most important reason is that the temperature series and the field series disagree at the same nominal condition (1.6 K, 0 T, θ = 0°) by more than the field effect under discussion, and the paper does not address it.

**In plain language.** The authors shine very low-frequency light through a magnetic crystal and watch how two absorption features move with temperature and magnetic field. The main movements are visible. But two sets of measurements that should agree do not, so the precise numbers, and the more ambitious explanations built on them, need checking.

## 2. What the paper establishes

- Two absorption bands below 2.5 THz that persist above TN and differ between the two orientations (A-02, A-03); no earlier report below 1.2 THz was found in a limited search (A-04).
- Stiffening of one in-plane component of the lower resonance and softening of the other in the ordered phase, within the paper's background model (B-03).
- A step in the θ = 90° frequencies between 111 and 121 K (B-01), a sign change of the splitting near TN (B-02), and abrupt frequency changes confined below TN (B-04).
- Within the field series, mode 2 at θ = 0° shifts and changes shape while mode 1 and θ = 90° change little (C-01), with a change of slope near 3.2 T (C-02).
- The derived charge-to-stiffness ratio follows from its inputs within the model (C-08); the lower pair is consistent with an interlayer shear resonance (D-01); the thinner-sample comparison holds as modelled (D-06).

Methods done well: simultaneous fits of σ1 and σ2; tables of model parameters, fitted ranges and bound hits; a square-lattice robustness check; a free-temperature-scale test that the paper reports although it cuts against its own model; comparison of the field model with alternatives; internal field controls.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The two measurement series disagree and the processing is not specified (A-05, B-10; B-08 minor)

At 1.6 K, 0 T, θ = 0°, Fig. 3 and Supp. Table 1 (and the transmittance minimum of Fig. 1b) give ν2 = 2.09 THz and γ2 near 0.27 THz; Supp. Table 3 gives 1.978 and 0.167 THz. The 111 GHz difference exceeds the 102 GHz shift from 0 to 7 T. Mode 1, fitted with one oscillator in both series, also differs (γ1 0.386 against 0.335 THz). Relative weights in Fig. 3g and Fig. 4e disagree at 100-140 K, so the crossing at TN depends on which is used. The field spectra carry ripples spaced about 0.2 THz, close to the echo fringe period c/2nd = 0.19 THz of the slab; the low-temperature spectra of the temperature series do not. No time window or echo treatment is given. The cause is not known. Raw waveforms processed one way, and the measurement history, would resolve it.

#### I-2: The attribution to short-range correlations is weaker than the abstract states (B-05, B-06, E-01)

The paper's own tests show that A1 and A2 prefer a temperature scale 20-30% above TN, A1' is only weakly preferred over the long-range form, and A1 fails the selection threshold with square-lattice functions. The γ1 fit misses the data below TN and its background is unconstrained. The model is a nearest-neighbour Ising model that the paper says does not describe the zigzag order, and p. 5 says it describes the strengths at θ = 0° only approximately; the abstract drops these qualifications. What is shown is that linewidths and strengths change over a broad range extending above TN. A non-magnetic reference or measured spin correlations would test the attribution.

#### I-3: The cusp and the critical-slowing-down reading (C-03, C-04, C-05)

The narrowing toward 3 T is visible, but the minimum width is that of the sum of two components used only up to 4.75 T. An estimate from the tabulated A2 and width puts the intensity transmission at the line centre near 3.25 T between about 1e-8 (one Lorentzian) and 6e-6 (an assumed two-component split), before background absorption, against a plotted floor of 1e-5. It ignores echoes and assumes n = 2.65. It does not show the narrowing is an artefact: Supp. Fig. 2 shows a smooth sharp line at 3 and 4 T. The width needs the raw transmission to be checked. Supp. Note 3 gives a linear onset from relaxational dynamics only with couplings the minimal Landau form does not fix (below B* another channel is needed), and the flattening is empirical. No independent sign of the order parameter is offered, as the paper partly acknowledges. A repeat sweep on a thinner piece, with the noise floor shown, would decide the first point; an independent anomaly near 3.2 T the second.

## 4. Minor and cosmetic points

- The θ = 90° points at 1.6 K (ν1' about 0.72, ν2' about 2.27 THz) lie below the model and outside the fit ranges, with only the general 'well determined' rule of Methods as reason; the 1.6 K field map (Fig. 4b) agrees with the 20 K values (B-03).
- The reversal of the weight anisotropy falls at 118 K in Fig. 3g but nearer 100 K in Fig. 4e (B-08).
- Data availability statement is broader than what is supplied (A-06).
- Transfer of strength between modes is inferred from a constant sum (B-07); the two-contribution explanation is untested for the weights (B-09).
- The Raman comparison uses different temperature ranges (B-11).
- p and B* carry statistical errors only (C-06, C-07); alternatives to the cusp exclude only three forms (C-09); the tie of B* to the ordered phase is weak (C-10).
- The shear-constant bounds are conditional (D-04); a fault-activated breathing mode near mode 2 is not discussed (D-03); paramagnetic contributions under mode 2 are not excluded (D-02).
- The field-shift comparison with [34] and the DFT reanalysis could not be checked (C-12, D-05).
- Methods calls the σ2 background linear; Fig. 2 draws it curved.
- Reference [49] has a 2026 erratum [C-005] that the list does not mention.

## 6. References

Sources [36], [37], [49], [50], [44] support their use as far as read (preprint versions for [36], [44], [50]). [29] and [67] support in part. [34] could not be judged. See `04_references/`.

## 7. Methods

Retrieval window and dynamic range are not documented; the two series are not reconciled; model selection is well disclosed but runs on structured residuals with excluded points; axes are unindexed and only one crystal is used; data are not deposited.

## 8. What would settle the open questions

The smallest set addressing all three Major issues is items 1-4.

1. Deposit waveforms; reprocess both series with one window; overlay the 1.6 K, 0 T spectra (I-1).
2. Test the correlation attribution with a reference system or measured correlations (I-2).
3. Show transmission against noise floor at 3.25 T; repeat the sweep on a thinner piece (I-3).
4. Look for an independent anomaly near 3.2 T on the same crystal (I-3).
5. Repeat the 1.6 K θ = 90° point and state why it was not used.
6. Index the axes and measure a second crystal.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: two bands persist above TN | established |
| B-02: splitting reverses at TN | established |
| B-03: order stiffens one component, softens the other | established |
| B-04: frequency shifts confined to ordered phase | established |
| B-05: linewidths follow short-range correlations | established in part |
| B-06: most strengths follow short-range correlations | established in part |
| C-01: field acts mainly on mode 2 at θ = 0° | established |
| C-02: softening accelerates near 3.2 T | established |
| C-03: cusp-like linewidth minimum | established in part |
| C-04: critical slowing down of a field-induced order parameter | established in part |
| D-01: consistent with interlayer shear | established |
| E-01: coupling persists above TN via short-range correlations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Coverage of the measurement | 1 | Supported | none | High |
| A-02 | Two absorption bands persist above TN | 2 | Supported | none | High |
| A-03 | Lower band anisotropic at 300 K | 1 | Supported | none | High |
| A-04 | No earlier data below 1.2 THz | 1 | Supported | none | Medium |
| A-05 | Conductivity retrieval | 2 | Partially Supported | Major | Medium |
| A-06 | Data availability | 1 | Unsupported | Minor | High |
| B-01 | Anomalies between 111 and 121 K | 2 | Supported | none | Medium |
| B-02 | Splitting changes sign at TN | 2 | Supported | none | Medium |
| B-03 | Order stiffens one component, softens the other | 2 | Supported | none | Medium |
| B-04 | Frequency shifts confined to ordered phase | 2 | Supported | none | Medium |
| B-05 | Linewidths follow short-range correlations | 2 | Partially Supported | Major | Medium |
| B-06 | Oscillator strengths follow short-range correlations | 2 | Partially Supported | Major | Medium |
| B-07 | Strength transfer at 90° | 2 | Partially Supported | Minor | Medium |
| B-08 | Weight anisotropy reverses at TN | 2 | Partially Supported | Minor | Medium |
| B-09 | Two opposing contributions explain both reversals | 2 | Partially Supported | Minor | Medium |
| B-10 | Zero-field ν2 at θ = 0° | 1 | Partially Supported | Major | High |
| B-11 | ν2′ shift compared with Raman phonons | 2 | Partially Supported | Minor | Medium |
| C-01 | Field acts mainly on mode 2 at θ = 0° | 2 | Supported | none | High |
| C-02 | Softening accelerates near 3.2 T | 2 | Supported | none | Medium |
| C-03 | Cusp-like linewidth minimum | 3 | Partially Supported | Major | Medium |
| C-04 | Critical slowing down of a field-induced order parameter | 3 | Partially Supported | Major | Medium |
| C-05 | Landau model describes ν2, γ2, A2 jointly | 2 | Partially Supported | Major | Medium |
| C-06 | Exponent p | 2 | Partially Supported | Minor | Medium |
| C-07 | Value of B* | 2 | Partially Supported | Minor | Medium |
| C-08 | Charge versus force-constant sensitivity | 2 | Supported | none | Medium |
| C-09 | Alternatives to the cusp | 2 | Partially Supported | Minor | Medium |
| C-10 | Field scale tied to ordered phase | 2 | Unsupported | Minor | Medium |
| C-11 | No magnetization transition to 5 T | 1 | Supported | none | High |
| C-12 | Shift compared with reported field shifts | 2 | Cannot Evaluate | Minor | Low |
| D-01 | Lower pair as interlayer shear | 2 | Supported | none | Medium |
| D-02 | Resonances are not magnetic | 2 | Partially Supported | Minor | Medium |
| D-03 | Higher modes are distinct lattice vibrations | 2 | Partially Supported | Minor | Medium |
| D-04 | Lower bounds on shear force constant | 2 | Partially Supported | Minor | Medium |
| D-05 | DFT candidate for ν2 | 2 | Cannot Evaluate | Minor | Low |
| D-06 | Thickness does not explain absence in thinner samples | 2 | Supported | none | Medium |
| E-01 | Spin-shear coupling persists above TN | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhou et al., doi:10.1038/s41467-022-34376-5 | full_text | confirmed |
| C-002 | Zhou et al., arXiv:2601.16942 | full_text | confirmed |
| C-003 | Zong et al., doi:10.1038/s41586-023-06279-y | full_text | confirmed |
| C-004 | Wildes et al., doi:10.1103/PhysRevB.101.024415 | full_text | confirmed |
| C-005 | Erratum: High field magnetization of FePS3, doi:10.1103/ktqg-8ydq | metadata | unverified |
| C-006 | Panda et al., doi:10.1103/fwb8-fwjb | full_text | confirmed |
| C-007 | Mertens et al., arXiv:2111.01464 | full_text | unverified |
| C-008 | McCreary et al., arXiv:1908.00608 | full_text | confirmed |
| C-009 | Marulanda et al., arXiv:2507.00729 | full_text | confirmed |
| C-010 | Jepsen and Fischer, doi:10.1364/OL.30.000029 | metadata | unverified |

## Appendix C: Limits of this review

- Raw data and waveforms were not available. Values read from plots carry the stated reading uncertainty.
- The dynamic-range estimate is the reviewer's own calculation with stated assumptions.
- The journal versions of several references were not read; [16] and [62], [63] were not reached or not read; [C-005], [C-007] and [C-010] are unverified.
- Records of background references were not checked.
- The DFT reanalysis and the thin-slab spectrum fit were not repeated.
