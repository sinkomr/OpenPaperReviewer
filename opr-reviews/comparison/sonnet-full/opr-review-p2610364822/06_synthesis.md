# Review of "Nano-Nb Superconducting 3D Josephson Junctions Arrays in Cu-Normal Matrix: Superconducting Phase Coherence and Quantum Fluctuations Properties"

| | |
|---|---|
| Paper | arXiv:2610.36482, version v2 (2 Nov 2026), public |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-14: no correction, expression of concern, retraction, journal reference or ancillary file) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da, unmodified) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial. Sixteen outside sources were opened or looked up; thirteen were read at abstract level and are confirmed for the statements the review attaches to them; three (C-012, C-013, C-014) were reached only as bibliographic records and stay unverified, and the Onnes reference [1] could not be reached. No source that a Critical severity or a Contradicted verdict rests on is unverified: those verdicts rest on locations and numbers in the paper.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies two Cu-Nb samples (nominally 10 and 20 wt% Nb) and reports a two-step superconducting transition in magnetization and ac susceptibility, characteristic fields read from magnetization loops, resistance with an onset at 8.2 K, and a critical current whose field dependence is said to show a central maximum, a long tail and small oscillations of period 24 Oe. The oscillations are attributed to quantum interference between coupled grains, and the whole is described by an effective-medium model of a three-dimensional Josephson array. The magnetization and ac data do show a two-step shielding response that moves with field, which is a recognisable behaviour of a granular superconductor (B-01, B-03). The central result, however, rests on a critical-current figure that is not in the manuscript (it is cited as "Ref. [XX]"), and on a model whose parameters, as printed, do not reproduce the stated 24 Oe period (97 Oe on the natural reading of the fit constant), so the interference interpretation, the phase-randomisation mechanism and the title's "quantum fluctuations" are not established. The microstructure data are absent or mutually inconsistent, and the grains are micrometric, not nanometric.

**In plain language.** The authors made a copper alloy with niobium grains and measured how it loses superconductivity as it warms up and in a magnetic field. The two-stage behaviour they see is typical of grains that are weakly linked. They then claim that the current the sample can carry rises and falls with the magnetic field in a way that shows quantum interference between grains. The graph that is supposed to show this is missing from the paper, and the numbers they use to explain it do not agree with each other. Nothing in the paper measures quantum fluctuations, despite the title.

## 2. What the paper establishes

- A two-step shielding transition in M(T) and in chi'(T), with the lower step moving to lower temperature as a dc field of 1-150 Oe is applied (B-01, B-03). This is a field-dependent second step; its assignment to Josephson coupling is consistent with the data and with the granular-superconductor literature (abstract of C-001) but was not tested by ac-amplitude or frequency dependence (B-04, Partially Supported).
- A resistance onset at 8.2 K in all fields and at 0, 45 and 90 degrees, with no change of the onset with orientation (B-02, C-03 in the narrow form).
- Loop features in M(H) at about 0.4 kOe and about 15 kOe at 2 K that the authors identify with the grain Hc1 and Hc2 (B-05 in approximate form).
- Raw V(I) curves are given for many fields at 2 K and 4 K (Figs. 16-18), which allows part of the analysis to be examined, and show an Ic of order 0.1 A at the 0.1 µV criterion.
- Several derived numbers are arithmetically right: the Hall-sensor mean (0.21 Oe), the flux-quantum area from 24 Oe (8.6 × 10^-9 cm²), the diameter 1.047 µm computed from it, the penetration depth at 2 K from the stated λ0, kappa = 2.858, and the order of Eq. 5.
- The two-sample granular picture is consistent with a Josephson-coupled grain system (B-08, E-04 in its narrow form).

## 3. Main problems

### 3.1 Critical

**The central result is not in the paper (C-05, C-06, E-02; blocks E-01, E-03).** The figure of Ic(H) with the central maximum, tail, 24 Oe oscillations and the model fit is "Shown in Ref. [XX]" (captions on pp. 30 and 32) and is not in the PDF; 11 placeholders of this kind remain. The raw V(I) curves do not settle the question: for Cu20wt%Nb at 4 K, Fig. 17 shows the same threshold near 40 mA for fields of 1.9-20 Oe, and Fig. 18 shows thresholds near 100-170 mA. The 0.1 µV criterion is at the level of the visible baseline scatter in Fig. 18. The 24 Oe period is read from a model curve whose exponent was changed from 1/2 to 2 so that the oscillations appear in greater amplitude (Eq. 55). Resolving this needs the Ic(H) data with error bars, repeated sweeps, and the V(I) curves from which they were taken.

**The interference interpretation uses two incompatible models and does not reproduce its own period (E-01, D-06, D-07).** Eq. 45 produces oscillations from sin(γs)/γs with γs set by the sample size over a Josephson penetration depth (R/λc); Eqs. 57-62 read the same period as one flux quantum through a grain-scale area. Eq. 48 as printed does not define a constant; read as the constant in sin(ζH) of Eq. 54, ζ = 0.065 gives a period 2π/ζ = 97 Oe, not 24 Oe, and ζ = 0.065 itself follows from none of the stated H_1 values (15 Oe gives 0.27, 99.93 Oe gives 0.041; it needs about 62 Oe). The ratio R/λ = 1.5 is assumed and then called typical. The flux-quantum area (0.86 µm²) is set equal to a contact diameter and compared with the grain spacing, which is a different quantity, and the SEM numbers it is compared with are inconsistent (A-07). The cited model [23] (C-003, C-005, abstracts) predicts a central peak and a decay controlled by the penetration depth of the whole sample, and its experiment reproduced the peak.

**The mechanism of phase randomisation is asserted (E-03).** No phase is measured. The disappearance of the oscillations near Hc2J is in the missing figure, and vortex entry into the grains above about 400 Oe, criterion limits and heating are not excluded.

**"Quantum fluctuations" (title) are not investigated (E-05).** No quantity sensitive to quantum phase fluctuations is measured or analysed (no charging energy, no low-temperature resistance saturation, no field-tuned transition). The only energy estimate sets E_J = k_B TcJ (D-05), a thermal definition; the paper itself notes that its grains are far larger than λ.

### 3.2 Major

- **Microstructure (A-02, A-06, A-07, A-03).** The SEM images and statistics are not in the PDF ("Shown in Ref. [18]", a fuel-cell paper). The quoted values (<1 µm; 1.05 µm; D_m > 2.2 µm at 1.785 grains/µm²) are mutually incompatible (1.785 grains/µm² is 0.56 µm² per grain), and none is nanometric. Reproducibility is asserted for over 50 samples with two shown, and the anneal is 1-2 h in one place and 48 h in another.
- **TcJ assignment and characteristic fields (B-04, B-06).** TcJ has no stated criterion; no ac-amplitude or frequency dependence is shown; Hc1J and Hc2J have no criterion or uncertainty and differ between samples by factors of 28 and 4.5 (99.93 and 199.25 Oe at 2 K against 3.61 and 43.9 Oe at 3 K); the sample of Fig. 12 is ambiguous.
- **Transport double transition (C-02).** The text says the R(T) measurements were not taken to show the double transition, and no current dependence of R(T) is shown.
- **Field accuracy (C-01).** The Hall sensor and its calibration are not described; the residual-field readings (0.19 and 0.23 Oe) are the only calibration output.
- **No adjustment (E-07).** The claim of explaining the results "without any change or mathematical adjustment" is contradicted by the change of exponent and the assumed parameters.
- **Overall description (E-04).** The effective-medium description is shown only through the missing fit, so only the narrow granular weak-link picture stands.

## 4. Minor and cosmetic points

- J_c = 406 A/cm² implies 0.81 A for the stated strip, above the 0.18 A plotted; Ic(0) = 156 mA gives 78 A/cm² (C-04).
- Resistivity "≈ 10^-24 Ω cm" is a quoted literature value, not a measurement; Eq. 20 is off by a factor of 10 and uses length and width interchangeably; the Maxwell formula is reduced to (1 - 3f) instead of (1 - f)/(1 + 2f) (C-07, C-08).
- Coherence-length estimates: the BCS estimate recomputes to 1700 Å (not 1220 Å); the GL estimate gives ξ(2 K) = 187.5 Å, smaller than ξ(0); "21 Å" should be 210 Å; the λ0 is the mean of an estimate and a table value; "very small differences" from Nb is not shown (D-01 to D-04).
- Dissolved Cu as the cause of Tc = 8.2 K versus 9.25 K has no composition measurement behind it (B-07); the bulk value is attributed to [1] with an implausible ±2.02 K (F-02).
- Defects "have no impact whatsoever" on superconductivity (B-09) is not supported and conflicts with the weak-link picture.
- "Unprecedented" (E-06) has no literature comparison; the reentrant effect "typical in 2D networks" (E-08) has no source.
- The cooling-rate estimate (A-05) has no derivation and inconsistent units; the cooling-rate trend (A-08) is not shown; the cocoon effect (A-04) is not shown.
- The abstract states fields up to 90 kOe for transport; Figs. 14-15 reach 1 T.
- Citation and presentation errors: [18] and [47] are cited for statements their records do not match (F-01, ref_18, ref_47); [22] is never cited; 11 "[XX]" placeholders and wrong figure and equation numbers; a Portuguese note to a co-author in the "Supplementary material" section; Fig. 9's field axis in kOe up to 300; Fig. 12 caption and label name different samples; garbled equations (Eqs. 13, 14, 27, 38, 43, 44).
- The text contains no instruction addressed to a reviewer or an AI system. The note in Portuguese is addressed to a co-author and was not acted on.

## 5. Concerns raised at intake

None (standard review; the question was not asked because the request stated a standard review).

## 6. References

Deep-dives are in `04_references/`. [23] (Rosenblatt et al.): the record matches; the abstract supports the model class (coherent penetration depth, critical current in a random 3D granular sample, central peak) and not a grain-scale oscillation, and the system differs (epoxy-compacted powder) (Supports in part). [34] (Wen et al.): two transitions with a Josephson-coupling origin, in a cuprate crystal (Supports in part). [21] (Itzler et al.): supports the description given (Supports). [47] (Bean and Livingston): the abstract is on the surface barrier, not the critical-state model (Does not support). [18]: record matches; by title a fuel-cell paper, cited for a statement on intrinsic Josephson granularity and for micrographs (Could not access; by its title it does not contain either). [16]: a preprint record was found; contents not reached (Could not access). [1]: not found (Could not access). Not read: [35], [36], [38], [40]-[44] and the other books and proceedings.

## 7. Methods

The magnetization and ac-susceptibility data show a recognisable two-step response and the raw V(I) curves are shown for many fields; these parts can be examined. The gaps are: no composition measurement of the strips; unshown or inconsistent microstructure; no definition or uncertainty for the transition temperatures and characteristic fields; no ac-amplitude test of the intergranular step; a field calibration that is not documented; a critical-current criterion near the noise floor; a model fit shown only in an absent figure with inconsistent parameters; two samples and no replication; and no data availability statement. Derived numbers contain several arithmetic or unit errors (listed in 05_methods.md, Topic 7).

## 8. What would settle the open questions

Smallest set that would resolve the Critical findings, most decisive first:

1. The Ic(H) figure with data points, error bars, the V(I) curves it was extracted from, repeat sweeps on at least two samples, with steps well below 24 Oe (C-05, C-06, E-02).
2. A fit of the stated model with every fixed and fitted parameter listed, including H_1, R and λ, and a demonstration that it yields a 24 Oe period; or a single consistent model (E-01, D-06, D-07).
3. The period's dependence on a controlled parameter (sample size, orientation, grain spacing) to separate interference from artefacts (E-01).
4. Ic(H) beyond 200 Oe with a lower criterion, to test the loss-of-coherence statement (E-03).
5. A measurement or analysis involving quantum fluctuations, or removal of the term from the title (E-05).

Further, for the Major findings: SEM images and a composition map of the measured strips; the ac-amplitude and frequency dependence of the second step with stated criteria; the Hall-sensor characterisation and magnet history; R(T) at several currents (A-02, A-06, A-07, B-04, B-06, C-01, C-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: lower TcJ from Josephson coupling | established in part |
| B-06: Hc1J = 99.93 Oe, Hc2J = 199.25 Oe | established in part |
| C-05: Ic(H) has a central maximum and a long tail | not established (figure absent) |
| C-06: small oscillations of period 24 Oe | not established (figure absent) |
| E-01: oscillations are quantum interference between coupled grains | not established |
| E-03: flux gradients destroy phase coherence at higher fields | not established |
| E-04: effective-medium theory describes the data, supporting a 3D Josephson array | established in part |
| E-05: the work investigates quantum fluctuation properties | not established |

No recommendation in a journal's terms is given; none was asked for.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Compositions studied | 1 | Partially Supported | Minor | High |
| A-02 | Nanometric Nb precipitates | 2 | Unsupported | Major | Medium |
| A-03 | Reproducible preparation route | 2 | Unsupported | Major | High |
| A-04 | Cocoon effect (Nb migration to the surface) | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Cooling rate of about 2800 K/s | 1 | Unsupported | Minor | High |
| A-06 | Regular spacing of the Nb grains | 2 | Cannot Evaluate | Major | High |
| A-07 | Quoted grain size, spacing and density | 1 | Contradicted | Major | High |
| A-08 | Faster cooling gives a better grain distribution | 1 | Unsupported | Minor | Medium |
| A-09 | Anneal time and temperature | 1 | Contradicted | Minor | High |
| B-01 | Two transitions that move down with field in M(T) | 1 | Supported | none | Medium |
| B-02 | Tc(0) = 8.2 K as the grain transition | 1 | Supported | none | Medium |
| B-03 | Real susceptibility less diamagnetic with dc field | 1 | Supported | none | Medium |
| B-04 | Lower transition TcJ from Josephson coupling through Cu | 2 | Partially Supported | Major | Medium |
| B-05 | Characteristic fields of the grains: Hc1 = 400.03 Oe, Hc2 = 15 kOe | 1 | Partially Supported | Minor | Medium |
| B-06 | Intergranular fields Hc1J = 99.93 Oe and Hc2J = 199.25 Oe | 2 | Partially Supported | Major | Medium |
| B-07 | Tc reduced from 9.25 K to 8.2 K by dissolved Cu | 1 | Unsupported | Minor | Medium |
| B-08 | Response of bulk Nb plus weakly coupled grains | 1 | Partially Supported | Minor | Medium |
| B-09 | Defects and grain boundaries have no impact on superconductivity | 1 | Unsupported | Minor | High |
| C-01 | Hall-sensor calibration of the applied field | 1 | Partially Supported | Major | Medium |
| C-02 | Double transition in transport, dependent on current | 2 | Unsupported | Major | Medium |
| C-03 | No granular anisotropy in transport | 1 | Partially Supported | Minor | Medium |
| C-04 | Critical current densities of 406 and 152.5 A/cm² | 1 | Contradicted | Minor | Medium |
| C-05 | Central maximum and long tail of Ic(H) | 2 | Cannot Evaluate | Critical | High |
| C-06 | Small oscillations of period 24 Oe | 2 | Cannot Evaluate | Critical | High |
| C-07 | Resistivity of about 1e-24 Ohm cm | 1 | Unsupported | Minor | High |
| C-08 | Cubic temperature dependence explains the Maxwell mismatch | 1 | Unsupported | Minor | High |
| D-01 | BCS coherence length xi of about 1220 A | 1 | Partially Supported | Minor | Medium |
| D-02 | GL coherence lengths xi(2 K) = 187.5 A and xi_J = 1248 A | 1 | Partially Supported | Minor | Medium |
| D-03 | Penetration depth lambda0 = 535 A | 1 | Unsupported | Minor | Medium |
| D-04 | Small differences from pure Nb in lambda, xi and kappa | 1 | Unsupported | Minor | Medium |
| D-05 | Josephson coupling energy from k_B T_cJ | 1 | Unsupported | Minor | High |
| D-06 | R/lambda about 1.5 is typical for granular superconductors | 2 | Unsupported | Major | High |
| D-07 | Junction diameter 1.05 um agrees with the SEM spacing | 2 | Unsupported | Major | Medium |
| E-01 | Oscillations are quantum interference between coupled grains | 2 | Unsupported | Critical | High |
| E-02 | The fit follows the data | 2 | Cannot Evaluate | Critical | High |
| E-03 | Flux gradients destroy phase coherence at high field | 2 | Unsupported | Critical | High |
| E-04 | Effective-medium description supports a 3D Josephson array | 2 | Partially Supported | Major | Medium |
| E-05 | Investigation of quantum fluctuation properties | 2 | Unsupported | Critical | High |
| E-06 | Oscillations are unprecedented | 2 | Unsupported | Minor | Medium |
| E-07 | Explained without any change or adjustment | 2 | Contradicted | Major | High |
| E-08 | Reentrant effect typical of 2D Josephson networks | 1 | Unsupported | Minor | Medium |
| F-01 | Intrinsic Josephson effect cited to a fuel-cell paper | 1 | Unsupported | Cosmetic | Medium |
| F-02 | Bulk Tc of Nb as (9.25 +- 2.02) K from ref. [1] | 1 | Partially Supported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. H. Wen et al., Josephson-Coupling Origin for the Upward Curvature of the Pseudo-Upper-Critical Field in Bi2Sr2-xLaxCuO6+d Crystals, Phys. Rev. Lett. 82, 410 (1999) | abstract | confirmed |
| C-002 | M. A. Itzler, G. M. Danner, R. Bojko, P. M. Chaikin, ac-susceptibility measurements on isotropic and anisotropic superconducting networks, Phys. Rev. B 49, 6815 (1994) | abstract | confirmed |
| C-003 | J. Rosenblatt, P. Peyral, A. Raboutou, Phase ordering and structural disorder in bulk granular superconductors, AIP Conf. Proc. 58, 33 (1980) | abstract | confirmed |
| C-004 | A. Raboutou, J. Rosenblatt, P. Peyral, Coherence and Disorder in Arrays of Point Contacts, Phys. Rev. Lett. 45, 1035 (1980) | abstract | confirmed |
| C-005 | A. Raboutou, P. Peyral, J. Rosenblatt, Critical currents and penetration depth of a randomly oriented three-dimensional assembly of point contacts, AIP Conf. Proc. 58, 272 (1980) | abstract | confirmed |
| C-006 | J. Rosenblatt, Coherent and paracoherent states in Josephson-coupled granular superconductors, Rev. Phys. Appl. 9, 217 (1974) | abstract | confirmed |
| C-007 | F. M. Araujo-Moreira, W. A. Ortiz, O. F. de Lima, Exponential critical state model applied to ac susceptibility data for the superconductor YBa2Cu3O7-d, J. Appl. Phys. 80, 3390 (1996) | abstract | confirmed |
| C-008 | D.-X. Chen, R. B. Goldfarb, Kim model for magnetization of type-II superconductors, J. Appl. Phys. 66, 2489 (1989) | abstract | confirmed |
| C-009 | Prozorov, Zarea, Sauls, Niobium in the clean limit: An intrinsic type-I superconductor, Phys. Rev. B 106, L180505 (2022) | abstract | confirmed |
| C-010 | McFadden, Angle, Lechner, Kelley, Reece et al., Niobium's intrinsic coherence length and penetration depth revisited using low-energy muon spin spectroscopy and secondary-ion mass spectrometry, Phys. Rev. B 113 (2026) | abstract | confirmed |
| C-011 | C. P. Bean, J. D. Livingston, Surface Barrier in Type-II Superconductors, Phys. Rev. Lett. 12, 14 (1964) | abstract | confirmed |
| C-012 | A. Kulkarni et al., Mixed ionic electronic conducting perovskite anode for direct carbon fuel cells, Int. J. Hydrogen Energy 37, 19092 (2012) | metadata | unverified |
| C-013 | C. P. Bean, Magnetization of Hard Superconductors, Phys. Rev. Lett. 8, 250 (1962) | metadata | unverified |
| C-014 | R. L. de Almeida, J. A. Aguiar, C. A. C. Passos, Investigating the Cocoon Effect in Niobium-Copper Alloy: Metallic Nano-Precipitate Distribution and Niobium Migration, SSRN preprint (2024) | metadata | unverified |
| C-015 | Y. Drees et al., Hour-glass magnetic excitations induced by nanoscopic phase separation in cobalt oxides, Nat. Commun. 5, 5731 (2014) | abstract | confirmed |
| C-016 | M. G. Flokstra et al., Observation of Anomalous Meissner Screening in Cu/Nb and Cu/Nb/Co Thin Films, Phys. Rev. Lett. 120, 247001 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material was supplied, and the paper's own supplementary items (magnet calibration, grain statistics, EDS/EDX) are not in the PDF. The figures cited as "Ref. [XX]" (Ic(H) with oscillations and fit; the H-T phase diagram of Cu20wt%Nb) and the SEM images are not in the PDF, so claims resting on them are Cannot Evaluate.
- Sources reached only as abstracts (C-001 to C-011, C-015, C-016) or as bibliographic records (C-012, C-013, C-014); none was read in full. References [1], [16], [35], [36], [38], [40]-[44] and the cited books were not reached. [23] was read at abstract level only; Eq. 45's exact form was not compared with the original.
- Statements about the Cu melting point, the behaviour of PPMS magnet remanent fields and the typical size of an experimental upper bound on superconducting resistivity are recalled, not verified, and no verdict rests on them. The densities of Nb and Cu were not used.
- The review ran in a single agent: no sub-agents were available, so Phase 7 was not done in a fresh context.
- Figures were viewed at 80 dpi; small features in the dense V(I) plots may have been missed. Page numbers in the extraction are approximate.
- This is an AI-assisted draft for a qualified person to check.
