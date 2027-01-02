# Review of "Complex Faraday rotation as a probe of both the four-dimensional and two-dimensional quantum Hall effects"

| | |
|---|---|
| Paper | arXiv:2606.15371v3 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes reading the topological magnetoelectric effect (TME) of an axion insulator from the frequency slope of the imaginary part of the THz Faraday rotation, and measures sub-milliradian real rotations on a Cr-doped (Bi,Sb)2Te3 film. The electrodynamics for ideal surfaces is sound: an independent transfer-matrix calculation reproduces the predicted 1.23 microradians at 1 THz for 10 nm. The measurement on the film, however, is converted to a charge accumulation that disagrees with the paper's own transport by up to a factor of 2.4. The proposed extraction is also not protected against a frequency-dependent residual Hall response, which can produce the same signature; the supplement names this but does not quantify or correct it. Statements that no optical probe had been proposed and that earlier optics used only the real part conflict with earlier papers.

**In plain language.** The authors suggest a new light-based way to detect an unusual electrical effect in a special material, but have not yet detected it. The basic calculation is right for a perfect sample. Real imperfections could mimic the signal by much more than its size. Their test measurement on a related film does not fully match their own electrical measurements.

## 2. What the paper establishes

- A magnetization-odd THz Faraday rotation of about 2-2.5 mrad at 2 K, measured with sub-mrad precision at 45 and 60 degrees (B-02, B-04), falling with temperature (C-04).
- The conversion of rotation to surface charge per field for a thin sheet follows from boundary conditions (B-01); the two angles agree (C-01, C-02).
- For ideal lossless sheets, an imaginary rotation linear in frequency of order microradians (D-01), growing with thickness (D-07), weakly affected by longitudinal conductivity (D-06, E-01, E-02).
- The response sits within the dimensional-reduction picture of the 4D quantum Hall effect (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The optical charge accumulation disagrees with the paper's own transport (C-05)

Eq. 4 says eta/Bz equals sigma_xy to within about 0.3%. Reading Fig. S4 gives a transport sigma_xy of about 0.43, 0.35, 0.25 and 0.145 e^2/h at 2.1, 3, 5 and 8 K; Fig. 3b gives 0.47, 0.44, 0.41 and 0.35. At 10 K the order reverses (0.05 optical, 0.095 transport). The supplement mentions inhomogeneity and the different probed areas but compares no values. Magnetization history does not explain it: even the 1 T transport values at 5 and 8 K (0.28, 0.23) lie below the optical ones. Heating, a thermometry offset, a real dc-to-THz difference or a calibration error are not excluded. Transport on the optically measured area at the same temperatures would decide it.

![Optical eta/Bz and transport sigma_xy against temperature](figures/optics_vs_transport.png)

*What to look at: the gap between 3 and 8 K. Redrawn from Figs. 3b and S4 of Shen et al., arXiv:2606.15371v3; values read from the plots by the reviewer; transport bars are an assumed 8% reading uncertainty.*

#### I-2: The TME extraction is not protected against residual Hall response (D-02, D-04, E-03)

The slope of Im(theta_F) reflects the surface Hall conductance only for ideal, balanced, lossless surfaces of known thickness. The supplement (SM p.11) shows that a constant imaginary offset shifts the signal but not the slope, and says that a frequency-dependent residual "can also contribute". The abstract, p.4 and the conclusion state the result without that condition, and no size or correction is given. By this review's calculation (code in the methods appendix), a Drude-like residual with net 0.01 e^2/h gives a corrected slope of 3.8 (10 fs scattering time) or 8.9 microradians per THz (100 fs), against a true 1.24. The authors could reply that gapped surfaces probed below the gap have no such term, and that Fig. S9 shows dc net Hall conductance below 1e-3 e^2/h in a gated (Cr,V)-doped film; at that level the slope is still biased by 21-62%. A redo of Fig. S6 with dispersive conductances, and an error budget that includes them, would decide how balanced a sample must be. The sizes rest on an assumed Drude form.

#### I-3: Statements about novelty (A-02, A-04)

Maciejko et al. proposed an optical experiment to measure the quantized TME, using thick films [C-001]. Okada et al. and Wu et al. measured complex Faraday rotation, real and imaginary parts, on topological-insulator films [C-002, C-003]. The finite-thickness imaginary-part analysis for the antiparallel state appears to be new (one search, not exhaustive). The statements need to be narrowed to that.

## 4. Minor and cosmetic points

- A-03: earlier optics did not rely only on the real part; imaginary parts were measured and used [C-002, C-003, C-004]. The narrower statement on p.2, that they extracted the Hall conductivity, carries the paper's point.
- A-05: Mogi et al. did report and discuss ellipticities [C-004].
- C-06: detection at elevated temperature cannot test a 0.2% effect of sigma_L.
- C-07: Im(Ey/Ex) in Fig. S5 rises to about 0.36 +/- 0.25 mrad at 315 GHz; not discussed. A channel delay of tens of fs or a dispersive Hall term could contribute; delay calibration is planned only for the future experiment.
- C-08: the film is not in a quantized state at 2.1 K; thickness and composition are not given.
- D-03: "Re below 10 nrad" holds at 10 nm; at the proposed 100 nm it is about 0.5 microradians.
- D-05: at xi/eta = 0.01 the asymmetry term is 1/7.5 of the signal, and 1.6 microradians at 100 nm.
- E-04: the 2 microradian target is an extrapolation, stated conditionally.
- B-03 (cosmetic): the 5 degree misalignment error is 6.4%, not below 6%.
- C-03 (cosmetic): the ratio 2.43 is theta_FK/theta_F, written inverted.
- Fig. S9 (a (Cr,V)-doped film) is not referred to anywhere; Fig. 4b labels its axis "i theta_F".

## 6. References

Supporting as used: Qi-Hughes-Zhang, Tagay, Li (2025, 2026), Zhuo. Ji supports the material system only. Against the paper's statements: Okada, Wu (complex spectra), Mogi (discusses the imaginary part). Uncited and relevant: Maciejko et al. 2010. Sources were read as arXiv versions. Background references were checked only for their records.

## 7. Methods

Polarimetry algebra and misalignment analysis are sound. Repeat counts, substrate null, windowing, thickness, composition, data and code are not given. The model's ideal numbers reproduce; its error analysis covers static Hall and longitudinal offsets and longitudinal loss, not a dispersive Hall residual.

## 8. What would settle the open questions

1. Transport (van der Pauw or Corbino) on the optically measured film area at the same temperatures (I-1).
2. Simulation of residual dispersive Hall response, then measured Re and Im at microradian precision across the field sweep on an axion-insulator sample (I-2).
3. Repeated imaginary-part scans with reference traces and a bare substrate.
4. Film thickness, composition, repeat counts, raw waveforms.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: first unified complex-rotation probe | established in part |
| B-01: Eq. 2 needs no constitutive relation | established |
| B-02: sub-mrad precision | established |
| C-05: charge accumulation measured on the film | established in part |
| D-01: linear imaginary rotation, microradians | established |
| D-02: slope reflects the 4D-QHE coefficient | established in part |
| E-01: optics robust to sigma_L | established |
| E-03: viable pathway to verification | established in part |

The abstract's statements on prior work (A-02, A-03) are contradicted; they are positioning statements and are not counted as headline results.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TME as realization of 4D QHE | 1 | Supported | none | Medium |
| A-02 | No prior optical proposal | 2 | Contradicted | Major | High |
| A-03 | Previous optics used only the real part | 2 | Contradicted | Minor | High |
| A-04 | First proposal of complex rotation for 4D and 2D QHE | 2 | Partially Supported | Major | Medium |
| A-05 | Mogi et al. did not discuss the imaginary part | 1 | Contradicted | Minor | High |
| B-01 | Eq. 2 needs no constitutive relation | 1 | Supported | none | High |
| B-02 | Sub-milliradian precision | 1 | Supported | none | Medium |
| B-03 | Polarizer misalignment error bounds | 1 | Partially Supported | Cosmetic | High |
| B-04 | Antisymmetrization removes non-sample rotation | 1 | Supported | none | Medium |
| C-01 | No angular dependence of eta/Bz | 1 | Supported | none | High |
| C-02 | Angle ratio agrees with model | 1 | Supported | none | High |
| C-03 | Faraday to Faraday-Kerr ratio | 1 | Partially Supported | Cosmetic | High |
| C-04 | Temperature dependence | 1 | Supported | none | High |
| C-05 | Charge accumulation per field measured | 2 | Partially Supported | Major | Medium |
| C-06 | Elevated temperature shows immunity to sigma_L | 2 | Unsupported | Minor | High |
| C-07 | Imaginary part close to zero | 1 | Partially Supported | Minor | Medium |
| C-08 | Film bridges 2D and 4D QHE | 2 | Partially Supported | Minor | Medium |
| D-01 | Imaginary rotation linear in f, microradians | 2 | Supported | none | High |
| D-02 | Slope reflects the 4D QHE coefficient | 2 | Partially Supported | Major | High |
| D-03 | Real part below 10 nrad | 2 | Partially Supported | Minor | High |
| D-04 | Asymmetry can be corrected | 2 | Partially Supported | Major | High |
| D-05 | Asymmetry error bounds | 1 | Contradicted | Minor | High |
| D-06 | Drude longitudinal correction small | 1 | Supported | none | Medium |
| D-07 | Thickness scaling | 1 | Supported | none | High |
| E-01 | Optics robust to sigma_L | 2 | Supported | none | High |
| E-02 | More robust than compensated transport | 2 | Supported | none | Medium |
| E-03 | Viable pathway to verification | 2 | Partially Supported | Major | Medium |
| E-04 | Route to few-microradian sensitivity | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Maciejko, Qi, Drew and Zhang, Topological quantization in units of the fine structure constant, Phys. Rev. Lett. 105, 166803 (2010) | full_text | confirmed |
| C-002 | Okada et al., Terahertz spectroscopy on Faraday and Kerr rotations in a quantum anomalous Hall state, Nat. Commun. 7, 12245 (2016) | full_text | confirmed |
| C-003 | Wu et al., Quantized Faraday and Kerr rotation and axion electrodynamics of a 3D topological insulator, Science 354, 1124 (2016) | full_text | confirmed |
| C-004 | Mogi et al., Experimental signature of the parity anomaly in a semi-magnetic topological insulator, Nat. Phys. 18, 390 (2022) | full_text | confirmed |
| C-005 | Qi, Hughes and Zhang, Topological field theory of time-reversal invariant insulators, Phys. Rev. B 78, 195424 (2008) | full_text | confirmed |
| C-006 | Tagay, Romero and Armitage, High-precision measurements of terahertz polarization states with a fiber coupled time-domain THz spectrometer, Opt. Express 32, 15946 (2024) | full_text | confirmed |
| C-007 | Li et al., Topological surface charge detection via active capacitive compensation: A pathway to the 4D quantum Hall effect, arXiv:2603.05025 (2026) | full_text | confirmed |
| C-008 | Li et al., Observation of Quantized Charge Accumulation in a Quantum Anomalous Hall System, arXiv:2509.08701 (2025) | full_text | confirmed |
| C-009 | Zhuo et al., Axion insulator state in hundred-nanometer-thick magnetic topological insulator sandwich heterostructures, Nat. Commun. 14, 7596 (2023) | full_text | confirmed |
| C-010 | Ji et al., Thickness-driven quantum anomalous Hall phase transition in magnetic topological insulator thin films, ACS Nano 16, 1134 (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv versions, and only the relevant passages. SM refs [7, 8] were not looked up at the publisher; SM [8] was not opened, so the Dohms figures the paper quotes are unchecked; no verdict or statement of this review rests on them.
- Plot values were read by eye from 300-600 dpi renderings.
- The transfer-matrix results are this review's calculation; the Drude form of a residual Hall term is an assumption.
- The compensated-transport curve was checked only to order of magnitude.
- Novelty was searched once; earlier work may have been missed.
- No raw data were available.
