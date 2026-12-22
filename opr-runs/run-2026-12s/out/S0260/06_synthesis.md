# Review of "Dynamical many-body control of high harmonic generation in a Mott insulator"

| | |
|---|---|
| Paper | arXiv:2610.12136v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Every outside source relied on was opened, but several only as abstracts (Appendix B).

## 1. Summary
The paper reports high-harmonic generation (HHG) from La2CuO4 up to order 23, a ceiling near 4 eV, and a pump-probe study in which a 3.1 eV pump raises low-energy harmonics and suppresses high-energy ones. It then says that above a critical dose the many-body bands reorganize, their curvature changes, and this suppresses intraband currents. The HHG observations and the sign of the pump response hold. The mechanism does not yet: band curvature is not measured, the reflectivity splitting is a weak feature, the paper's own mid-infrared control is sublinear at the same dose, a simple relaxation model misses the data only modestly, and the supporting 1D cluster changes character at about 4.6 times the experimental doping (our estimate, against a surface value). The single most important reason is that saturation of the harmonic yield has ordinary candidate causes that have not been excluded.

**In plain language.** Shining intense infrared light on this insulator produces many higher colours, and a second laser flash can strengthen some and weaken others. That is well shown. The explanation that the flash reshapes the material's electronic bands is possible but not yet demonstrated. Simpler effects could produce the same curves.

## 2. What the paper establishes
- Odd harmonics up to order 23 from La2CuO4, with yields departing from perturbative scaling (B-01, B-02).
- Highest emitted energies at or below about 4 eV across drive energies, with the cutoff order rising then flat with field (B-03, B-04, B-05). The fine wavelength scans near 4 eV are a good test.
- Under photodoping, below-gap harmonics grow (up to about four-fold at 25 MV/cm, more at weaker drive) and above-gap ones fall, more strongly at higher order (C-01, C-03, C-04). The intraband/interband reading is well supported by sign, field and order dependence (C-02), and the above-gap decay follows a dephasing model (C-07).
- Below-gap yields saturate or turn over near 1-2 mJ/cm2 (E-02); the pumped CT reflectance bleaches and redshifts (D-01).
- A short excursion length does not explain the cutoff within the semiclassical model (B-08).
- The stated field, dose conversion and sample characterization check out (A-01 to A-03); the simulated spectra and spectral functions behave as described (F-01, F-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The band-curvature mechanism and HHG as its probe are not shown (G-01, G-02)
Curvature is not measured. The link runs from saturating yields, to a reflectivity change, to a 1D cluster. Sublinear carrier response (Fig. S14B) and density-dependent momentum relaxation (Fig. S15A) are candidate causes that remain open (issue I-3). The claim that HHG is established as a probe of reconstruction depends on this link. It may be true; it has not been shown. Settle it with a measured absorbed density, a global relaxation fit, and a direct probe of the pumped band structure.

### 3.2 Major

#### I-2: The CT splitting, its threshold and the many-body reorganization (D-02, D-03, D-07, E-05)
Above 1.26 mJ/cm2 the spectra are nearly linear with a small step near 2.1 eV; the other "peak" near 1.7 eV sits at the window edge. Only single-peak chi2 is shown (Fig. S13B). R(E0) does leave the low-fluence line, but gradually (Fig. S13C), so neither an abrupt departure nor screening as its cause is shown. A coincidence of crossovers does not show that reorganization controls HHG. The narrower statement is that the CT line shape changes at high dose.

#### I-3: Saturation and dephasing are not excluded (E-03, E-04)
The mid-IR control reaches only about half of its low-fluence extrapolation at 4.16 mJ/cm2 (Fig. S14B, pixel reading). The relaxation model reproduces the below-gap curves to roughly 10 percent above F* (Fig. S15A). The mid-IR signal still roughly doubles between F* and 4.16 mJ/cm2 while the yields are flat or falling, so absorption saturation cannot be the whole cause; neither result supports calling these causes minor. A fit using measured absorbed density would decide.

#### I-4: The simulations do not yet connect to the experiment (F-03, F-06, F-07)
The threshold coincides with the injected energy flattening, about 1.9 pump photons on 12 sites (estimated from Fig. 4C), or 0.16 per site against 0.033 per Cu at F*. Pumped observables are not size-tested. Model gains of 50-150 compare with 1.7-4 measured, with no dose mapping. Transfer to 2D is argued, not computed.

#### I-5: The 4 eV scale is not tied to the Hubbard bands by the cited sources (B-06, B-07)
The opened sources give a gap of about 2-2.2 eV and narrow bands, or give no number. The model's 4.2-4.4 eV follows from its chosen U and hopping. The cutoff is a robust observation; its identification as the Zhang-Rice to upper-band maximum is a hypothesis.

#### I-6: That many-body interactions enable the tunability is not tested (G-03)
The tunability is large. Enhancement below and suppression above an absorption edge from photocarriers also occurs in a monolayer semiconductor [C-012].

## 4. Minor and cosmetic points
- B-09: absence of a second plateau does not measure the oxygen-band contribution.
- C-05: the "highest amplification" priority statement is not supported; a 50-fold third-harmonic enhancement is reported [C-017], in a different regime.
- C-06: an intrinsic enhancement of order 10 is plausible, but "more than" 10 is not secured; the depth correction multiplies the whole ratio and alternatives give about 9-13.
- D-04: heating and screening are excluded by argument only. D-06: whether the cited works show a doping-induced splitting could not be evaluated from their abstracts. D-08: F* is above, not clearly "well above", the metallicity threshold.
- E-01: response is linear only below about 0.5 mJ/cm2. E-06: several above-gap orders have decayed before F*.
- F-02: the intraband half of the channel assignment is inferred. F-05: size convergence covers unpumped quantities only.
- App. B does not describe the ellipsometry; the pump-blocking filter is described as a shortpass at 414 nm; HH11 of 0.161 eV (1.77 eV) is labelled above-gap.

## 6. References
[26] and [27] do not give the 4 eV value where read; [25], [12] and [38] could not be judged from abstracts. [9] (a different, 1D material) supports the recombination picture in part. [39], relevant passages read, reports dressed quasiparticles at densities well below F*. [23] and [24] support recombination-based HHG but predict cutoffs linear in field. [40] shows metallicity at densities close to F*. [43] supports the statement that F* is below the structural threshold.

## 7. Methods
Sound: wavelength scans at the cutoff, pump-probe geometry and delay, field-dependence data, semiclassical and Bloch-equation side calculations. Gaps: no absorbed-dose measurement or pumped-state optics; incomplete reflectivity model comparison; no error bars or replication statement; data only on request; cluster results not size-tested under pumping.

## 8. What would settle the open questions
The smallest set for the Critical issue is items 1 and 2.
1. Absorbed energy versus fluence, and a global carrier-plus-relaxation fit with uncertainties.
2. A direct probe of the pumped band structure or broadband optical constants across F*, with two-resonance fits.
3. Size-converged cluster results expressed per doublon, with a 2D check.
4. A spectroscopic or material-variation test of the 4 eV scale.

## 9. Assessment of the headline claims
| Headline claim | Assessment |
|---|---|
| B-01: HHG to 23rd order | established |
| B-03: cutoff near 4 eV | established |
| B-05: cutoff stops growing with field | established |
| B-06: scale set by Hubbard bands | established in part |
| C-02: intraband and interband assignment | established |
| D-07: many-body reorganization | established in part |
| G-01: curvature renormalization suppresses intraband current | not established |
| G-02: HHG as probe of reconstruction | not established |
| G-03: tunability enabled by many-body interactions | established in part |

## Appendix A: Verdict for every claim
| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Parent antiferromagnet | 1 | Supported |  | Medium |
| A-02 | Peak field and intensity | 1 | Supported |  | High |
| A-03 | Fluence to photodoping | 1 | Supported |  | High |
| B-01 | HHG to 23rd order | 2 | Supported |  | Medium |
| B-02 | Odd orders only | 1 | Supported |  | High |
| B-03 | 4 eV cutoff across drive energies | 2 | Supported |  | Medium |
| B-04 | Linear cutoff at lower field | 1 | Supported |  | Medium |
| B-05 | Cutoff saturates with field | 2 | Supported |  | Medium |
| B-06 | Hubbard-band energy scale | 2 | Partially Supported | Major | Medium |
| B-07 | Cited 4 eV scale | 2 | Unsupported | Major | Medium |
| B-08 | Excursion-length origin excluded | 2 | Supported |  | Medium |
| B-09 | Minimal role of oxygen bands | 2 | Partially Supported | Minor | Low |
| C-01 | Divergent pump response | 2 | Supported |  | High |
| C-02 | Intraband and interband assignment | 2 | Supported |  | Medium |
| C-03 | Order dependence of suppression | 1 | Supported |  | Medium |
| C-04 | Four-fold enhancement | 1 | Supported |  | High |
| C-05 | Highest amplification | 2 | Unsupported | Minor | Medium |
| C-06 | Intrinsic enhancement estimate | 2 | Partially Supported | Minor | Medium |
| C-07 | Above-gap dephasing model | 1 | Supported |  | Medium |
| D-01 | Equilibrium peak and weak-pump response | 1 | Supported |  | High |
| D-02 | Splitting of CT resonance | 3 | Partially Supported | Major | Medium |
| D-03 | Fit statistics and reflectivity deviation | 2 | Partially Supported | Major | Medium |
| D-04 | Heating and screening excluded | 2 | Partially Supported | Minor | Low |
| D-05 | Below structural threshold | 1 | Supported |  | Medium |
| D-06 | Splitting on chemical doping | 2 | Cannot Evaluate | Minor | Low |
| D-07 | Reorganization of many-body manifolds | 3 | Partially Supported | Major | Medium |
| D-08 | Above metallicity densities | 2 | Partially Supported | Minor | Medium |
| E-01 | Linear response at low fluence | 1 | Partially Supported | Minor | Medium |
| E-02 | Saturation near F* | 2 | Supported |  | Medium |
| E-03 | Absorption saturation minor | 2 | Partially Supported | Major | Medium |
| E-04 | Dephasing cannot explain saturation | 2 | Unsupported | Major | Medium |
| E-05 | Reflectivity-HHG correspondence as control | 3 | Unsupported | Major | Medium |
| E-06 | Above-gap insensitive to renormalization | 2 | Partially Supported | Minor | Medium |
| F-01 | Model reproduces pump effect | 1 | Supported |  | Medium |
| F-02 | Channel confirmation by spectrogram and carriers | 1 | Partially Supported | Minor | Medium |
| F-03 | Threshold in the model | 2 | Partially Supported | Major | Medium |
| F-04 | Parabolic upper band | 2 | Supported |  | Medium |
| F-05 | Finite-size convergence | 2 | Partially Supported | Minor | High |
| F-06 | Trend agreement with experiment | 2 | Partially Supported | Major | Medium |
| F-07 | 1D to 2D transfer | 3 | Unsupported | Major | Medium |
| G-01 | Curvature renormalization suppresses intraband current | 3 | Unsupported | Critical | Medium |
| G-02 | HHG established as probe | 3 | Unsupported | Critical | Medium |
| G-03 | Tunable many-body response | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources
| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Ye et al., Visualizing the atomic-scale electronic structure of the Ca2CuO2Cl2 Mott insulator, Nature Communications 4, 1365 (2013) | full_text | confirmed |
| C-002 | A. Damascelli, Z. Hussain, Z.-X. Shen, Angle-resolved photoemission studies of the cuprate superconductors, Reviews of Modern Physics 75, 473 (2003) | full_text | corrected |
| C-003 | C. T. Chen et al., Electronic states in La2-xSrxCuO4+delta probed by soft-x-ray absorption, Physical Review Letters 66, 104 (1991) | abstract | confirmed |
| C-004 | Y. Murakami, M. Eckstein, P. Werner, High-harmonic generation in Mott insulators, Physical Review Letters 121, 057405 (2018) | abstract | confirmed |
| C-005 | Y. Murakami, S. Takayoshi, A. Koga, P. Werner, High-harmonic generation in one-dimensional Mott insulators, Physical Review B 103, 035110 (2021) | abstract | confirmed |
| C-006 | A. Mondal et al., High-harmonic spectroscopy of low-energy electron-scattering dynamics in liquids, Nature Physics 19, 1813 (2023) | abstract | confirmed |
| C-007 | R. Ikeda et al., High-harmonic generation during ultrafast melting of a Mott insulating state, arXiv:2508.00296 (2025) | abstract | confirmed |
| C-008 | N. Gedik et al., Nonequilibrium phase transitions in cuprates observed by ultrafast electron crystallography, Science 316, 425 (2007) | abstract | confirmed |
| C-009 | J. P. Falck et al., Charge-transfer spectrum and its temperature dependence in La2CuO4, Physical Review Letters 69, 1109 (1992) | abstract | confirmed |
| C-010 | S. Uchida et al., Optical spectra of La2-xSrxCuO4, Physical Review B 43, 7942 (1991) | abstract | confirmed |
| C-011 | G. Kim et al., Optical conductivity and superconductivity in highly overdoped La2-xCaxCuO4 thin films, PNAS 118, e2106170118 (2021) | abstract | confirmed |
| C-012 | K. Nagai et al., Effect of incoherent electron-hole pairs on high harmonic generation in an atomically thin semiconductor, Physical Review Research 5, 043130 (2023) | abstract | corrected |
| C-013 | E. Baldini et al., Electron-phonon-driven three-dimensional metallicity in an insulating cuprate, PNAS 117, 6409 (2020) | full_text | confirmed |
| C-014 | H. Okamoto et al., Photoinduced transition from Mott insulator to metal in the undoped cuprates Nd2CuO4 and La2CuO4, Physical Review B 83, 125102 (2011) | abstract | confirmed |
| C-015 | F. Novelli et al., Witnessing the formation and relaxation of dressed quasi-particles in a strongly correlated electron system, Nature Communications 5, 5112 (2014) | full_text | confirmed |
| C-017 | S. Saha et al., Third harmonic enhancement harnessing photoexcitation unveils new nonlinearities in zinc oxide, arXiv:2405.04891 (2024) | abstract | confirmed |
| C-018 | Y. Wang, J. Gao et al., All-optical control of high-order harmonic generation in correlated systems, Photonics Research 12, 2831 (2024) | abstract | confirmed |
| C-019 | P. Suthar et al., Momentum-dependent intraband high harmonic generation in a photodoped indirect semiconductor, Communications Physics 7, 104 (2024) | abstract | confirmed |

## Appendix C: Limits of this review
No raw data or code. Values read from figures carry the reading errors given. Several sources were read as abstracts; paper reference [36] was not opened and the full texts of [12], [25] and [38] were not read; PNAS was blocked by the network, so Baldini was read from arXiv. Background references were not checked.
