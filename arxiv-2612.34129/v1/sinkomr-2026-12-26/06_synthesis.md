# Review of "Large Anomalous Hall Response Driven by Antisite Disorder in FeCoNiCrAl High-Entropy Alloys"

| | |
|---|---|
| Paper | arXiv:2612.34129v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, resistivity, Hall and diffraction measurements on an annealed FeCoNiCrAl alloy and concludes that a large anomalous Hall response is dominated by skew scattering from antisite disorder. The measurements show a soft ferromagnet near 350 K, a resistivity minimum near 60 K, negative magnetoresistance and a clear anomalous Hall signal. The mechanism is not established: all the scaling comes from a temperature sweep on one specimen, and the Hall conductivity is not proportional to the longitudinal conductivity (normalizing by magnetization brings it closer, which does not identify skew scattering). The headline Hall numbers are also unsafe: the abstract's 920 S/cm matches neither value in the body (820 and 972), the higher value depends on an unstated choice in a resistivity "correction", and the annealed resistivity is about six times below published values for this alloy family.

**In plain language.** The authors measured how this five-metal alloy conducts electricity in a magnetic field. It does show a sizeable sideways voltage. The data do not show why, and the size quoted for the effect needs checking.

## 2. What the paper establishes

- A soft ferromagnet with ordering near 350 K (B-01).
- Metallic behaviour above about 60 K, a field-independent upturn below it that is close to linear in T^1/2 (C-04, C-05), and a three-term fit that reproduces the curves (C-07, C-03).
- Negative magnetoresistance of about 7 % at 5 K and 90 kOe (C-09).
- An anomalous Hall signal that saturates with magnetization (D-01). With the reported resistivity the measured data give about 820 S/cm and a Hall angle of 2.4 % at 5 K, falling to about 1.9 % at 300 K (D-06, D-11), subject to C-02.
- rho_AH shows no simple power law against rho_xx (E-01).
- A weak neutron superlattice line indicating some B2 order (F-02), and a lattice parameter consistent between XRD and neutrons (A-03).
- Hall resistivity is antisymmetrized over four field branches, a sound procedure.

## 3. Main problems

### 3.1 Critical

#### I-1: Skew scattering from antisite disorder is not shown (E-04, E-02, E-03, E-05, F-06, F-01)

- One specimen, temperature as the only variable. Measured rho_xx changes by 9 % (19 % after correction) while Msp falls by 26 %. No residual-resistivity or disorder variation exists to separate skew from side-jump and intrinsic terms.
- Fig. 4f is linear but has a large negative intercept (sigma_AH = 0.063 sigma_xx - 1370 S/cm from points read off the plot). It also mixes in M(T): sigma_AH/Msp goes roughly as sigma_xx^1.5, closer to proportional but still offset.
- In the authors' favour: a reviewer re-fit in the Tian-Ye-Jin form (sigma_AH/Msp = c sigma_xx^2 + b) puts about 60-75 % of the 5 K value in the c term. This is model-dependent, extrapolates far beyond the data, and with one residual resistivity cannot tell skew scattering from other effects of static disorder. The paper does not make this analysis.
- Fig. 4e (R_AHE against rho) spans 19 % in rho with an intercept of about half the value; it cannot distinguish rho from rho^2.
- At sigma_xx of 3e4 S/cm the established picture is a plateau regarded as intrinsic [C-001, C-009]. The paper says so and claims an exception; an exception needs disorder-dependent data. The MnGe analogue is a spin-chirality mechanism at far larger magnitude [C-008].
- A T^1/2 upturn does not identify antisite defects (F-01, Major). The neutron data do indicate site disorder through partial B2 order, so disorder is present; any random alloy is chemically disordered [C-005].

**What would resolve it.** Several specimens with different anneals or thicknesses; fit rho_AH/M = a rho_xx0 + b rho_xx^2 with measured resistivities.

### 3.2 Major

#### I-2: The Hall conductivity values depend on an unstated resistivity correction (C-08, D-07, D-08)

Fig. 3c lowers rho by about 2.5 uOhm cm at 5 K and leaves 300 K unchanged. Eq. 1 reproduces this roughly only if the gamma T^1/2 correction is set to zero at 300 K, a choice the paper does not state and the data do not fix. Taken as written (zero at T = 0), Eq. 1 gives a residual value of 29.8 rather than 26.8, and sigma_AH would be about 790 rather than 972 S/cm. The paper's cited work uses the same pinning at 300 K and leaves rho_xy uncorrected [C-004], but theory finds no interaction correction to the anomalous Hall conductivity itself [C-002] (a weak Cooper-channel term has been predicted [C-015]). The abstract's 920 S/cm appears nowhere else; its 2.6 % angle is the corrected value. Measured data give 820 S/cm and 2.4 %.

![Resistivity correction](figures/eei_correction.png)

*Black: the paper's Eq. 1 with its fitted 0 kOe parameters (rho0 set to match 300 K). Red: the fitted gamma T^1/2 term removed, correction zero at T = 0. Green dashed: correction set to zero at 300 K. Blue points: "EEI corrected" values read from Fig. 3c of Manglam et al., arXiv:2612.34129v1. Plot drawn by the reviewer.*

#### I-3: The annealed resistivity is far below published values (C-02)

29.3 uOhm cm at 5 K, against about 180 in the same paper before annealing and about 160-190 for x = 1 in published AlxCrFeCoNi measurements as reproduced by Kudrnovsky et al. (read off their Fig. 3; calculated values 110-130) [C-005]. The paper's support for a similar value elsewhere includes alloys without Al or Cr [C-016]. Every conductivity and the placement in the scaling diagram depend on it. If the true value were 170 uOhm cm, sigma_AH would be about 25 S/cm for an error in probe spacing or width, or about 140 S/cm for an error in thickness (which also scales the Hall resistivity). The anneal could change the microstructure, so this is not proof of error, but it needs an independent geometry check.

**What would resolve it.** Probe spacing and cross-section with uncertainty; a second bar or van der Pauw, before and after annealing.

#### I-4: The attribution of the low-temperature upturn and the magnetoresistance (C-06, C-10)

The fitted coefficient, gamma/rho0^2 = 230 S cm^-1 K^-1/2, is about 50-150 times a reviewer estimate of the interaction correction (assumed diffusivity 0.3-3 cm^2/s; textbook prefactor recalled, not opened), and the upturn is much larger than in Co2FeSi films of similar resistivity [C-004]. The upturn may still be a quantum correction, but that is not shown. Magnetoresistance at 5 K cannot mainly come from removing thermal spin disorder, since magnons are frozen out and the magnetization is saturated by about 10 kOe.

#### I-5: The single-phase claim (A-01)

The abstract states a single-phase BCC structure, but the paper's neutron refinement gives 77 % BCC, 19 % B2 and 4 % FCC.

#### I-6: Significance claims (D-10, G-02)

"Giant" is not established: 820 S/cm is large among the HEAs shown, but it is the ordinary scale of iron films [C-001, C-009] and depends on I-3. "Promising" for spintronics holds as a prospect only: no device figure of merit is measured and the size of the effect is unconfirmed.

## 4. Minor and cosmetic points

- The BCC/B2 split and the five-element occupancies are not determined by one weak superlattice reflection: all main peaks coincide, and the site contrast is a single number [C-010] (F-03, F-04). 40 % Al on one site is the largest Al order possible at 20 at.% Al.
- Msp at 5 K is 73 emu/g in the text, about 70 in the inset (B-03); rho_AH is 0.72/0.58 in the text, 0.70/0.60 in Fig. 3f (D-02); the "monotonic" decrease is not (D-03).
- sigma_xx at 300 K is given as 5e4 S/cm; 1/rho gives 3.1e4 (E-06).
- R0 in the Fig. 3f inset is about 40 times the slope seen in Fig. 3e; "positive slope of R0" should be the sign, and the hole-carrier reading is unsupported (D-04).
- R_AHE values are about 4 pi larger than the stated relation gives (D-05).
- The KF fit does not select a mechanism (C-11); coercivity and the MR comparison cannot be checked (B-02, C-12).
- Refined equal occupancy in BCC/FCC is a model constraint (F-05).
- Supplementary figures S1-S4 are not available (A-02, A-04, C-01).
- References: [6] (a Heusler-alloy paper by its title) and [10] (spin Hall effect in AlCrMoW) do not serve as AHC comparisons for HEAs (D-09); the CoCrFeNiGa statement cited to [6] appears to belong to [8]. The DOI of [43] resolves to a different paper (other first author and year); [12] differs in year. [5] (Heusler mechanical properties), [37] (used for the KF model; [39] is the KF paper) and [54] (FullProfAPP, cited for FullProf) look misassigned from their titles; these were not opened.
- Text says "positive slope", p. 6 cites "Figures S3a and 3a", and the R0 inset is cited as Figure 3e. Fig. 2a caption says 5-300 K for data to 400 K. Fig. 4e legend says "Raw" for corrected rho.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[52] supports the B2/BCC picture (full text). [49] supports the regime diagram and places this sample in the intrinsic plateau. [46] reports a different, spin-chirality skew mechanism. [16] (abstract) and [35] support vanishing interaction corrections to the anomalous Hall resistivity. [10] does not support the AHC comparison. [4], cited for a similar resistivity, reports alloys without Al or Cr [C-016]. [6], [8] (for its relations), [26] and [51] (for the (100) position) could not be read adequately. Record check: 53 of 55 match.

## 7. Methods

Preparation is documented; magnetometry is adequate for TC and softness; Hall antisymmetrization is sound. Gaps: two incompatible phase models, under-determined refinement, no geometry uncertainty or replication on transport, an unstated reference temperature in the resistivity correction, single-specimen temperature scaling, no uncertainties, no deposited data.

## 8. What would settle the open questions

Smallest set for the Critical finding: items 1 and 2.

1. Verify rho_xx (geometry, second specimen), before and after annealing.
2. A disorder series with rho0 varied, scaling rho_AH/M.
3. Recompute Hall quantities from measured rho_xx and rho_xy; state any correction and its reference temperature.
4. Low-temperature (below 2 K) resistivity with comparison of functional forms.
5. TEM or atom probe for phase fractions and site occupancy.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: single-phase BCC | established in part |
| B-01: soft ferromagnet, TC about 350 K | established |
| C-04: metallic with minimum | established |
| C-06: minima from EEI | established in part |
| C-09: MR about -7 % at 5 K | established |
| C-10: MR from spin-disorder suppression | established in part |
| D-08: AHC 920 S/cm, angle 2.6 % | established in part |
| D-10: giant Hall response | established in part |
| E-04: skew scattering dominant | not established |
| F-01: antisite disorder indicated | established in part |
| F-02: partial B2 alongside BCC | established |
| G-02: promising for spintronics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-phase BCC | 1 | Partially Supported | Major | High |
| A-02 | As-prepared alloy is multiphase | 1 | Cannot Evaluate | Minor | Low |
| A-03 | Lattice parameter | 1 | Supported | none | High |
| A-04 | EDS composition | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Soft ferromagnet, TC ~350 K | 1 | Supported | none | High |
| B-02 | Coercivity | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | Spontaneous magnetization values | 1 | Partially Supported | Minor | High |
| C-01 | As-prepared residual resistivity | 1 | Cannot Evaluate | Minor | Low |
| C-02 | Annealed resistivity | 2 | Unsupported | Major | Medium |
| C-03 | Resistivity ratio | 1 | Supported | none | High |
| C-04 | Metallic with minimum | 1 | Supported | none | High |
| C-05 | Upturn goes as T^1/2 and ignores field | 1 | Supported | none | High |
| C-06 | Upturn is an EEI quantum correction | 2 | Partially Supported | Major | Medium |
| C-07 | Eq. 1 describes rho(T) | 1 | Supported | none | High |
| C-08 | EEI-corrected residual resistivity | 2 | Unsupported | Major | Medium |
| C-09 | Negative MR values | 1 | Supported | none | Medium |
| C-10 | MR from suppression of spin disorder | 2 | Partially Supported | Major | Medium |
| C-11 | Khosla-Fischer fit implies spin-dependent scattering | 2 | Unsupported | Minor | High |
| C-12 | MR larger than previous HEA reports | 2 | Cannot Evaluate | Minor | Low |
| D-01 | AHE saturates above 10 kOe | 1 | Supported | none | High |
| D-02 | Anomalous Hall resistivity values | 1 | Partially Supported | Minor | High |
| D-03 | Monotonic decrease | 1 | Contradicted | Cosmetic | High |
| D-04 | Holes are majority carriers | 2 | Unsupported | Minor | Medium |
| D-05 | R_AHE values and temperature dependence | 2 | Partially Supported | Minor | Medium |
| D-06 | AHC from measured resistivity | 2 | Supported | none | Medium |
| D-07 | AHC after EEI correction | 2 | Unsupported | Major | Medium |
| D-08 | Headline AHC 920 S/cm | 2 | Partially Supported | Major | High |
| D-09 | AHC above other HEAs | 2 | Partially Supported | Minor | Medium |
| D-10 | Giant Hall response | 2 | Partially Supported | Major | Medium |
| D-11 | Anomalous Hall angle values | 1 | Supported | none | High |
| E-01 | No rho_AH-rho_xx power law | 1 | Supported | none | High |
| E-02 | R_AHE linear in rho implies skew | 2 | Unsupported | Major | High |
| E-03 | sigma_AH linear in sigma_xx | 2 | Partially Supported | Major | High |
| E-04 | Extrinsic skew scattering dominates | 3 | Unsupported | Critical | Medium |
| E-05 | Intrinsic region, yet skew | 3 | Unsupported | Major | Medium |
| E-06 | Conductivity values | 1 | Contradicted | Minor | High |
| F-01 | Minima indicate antisite disorder | 2 | Partially Supported | Major | Medium |
| F-02 | Neutrons show partial B2 alongside BCC | 2 | Supported | none | Medium |
| F-03 | Phase fractions | 2 | Unsupported | Minor | Medium |
| F-04 | Partial B2 occupancies | 2 | Unsupported | Minor | High |
| F-05 | Antisite disorder absent in BCC and FCC | 1 | Unsupported | Minor | High |
| F-06 | First demonstration | 3 | Unsupported | Major | High |
| G-01 | HEAs as a platform | 1 | Supported | none | Medium |
| G-02 | Promising for spintronics | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nagaosa et al., RMP 82, 1539 (read as arXiv:0904.4154) | full_text | confirmed |
| C-002 | Muttalib and Woelfle, arXiv:0710.5416 | full_text | confirmed |
| C-003 | Hazra et al., PRB 96, 184434 | abstract | confirmed |
| C-004 | Hazra et al., arXiv:1803.05590 | full_text | confirmed |
| C-005 | Kudrnovsky et al., arXiv:1907.09731 | full_text | confirmed |
| C-006 | Roy Chowdhury et al., ACS Nano (2025) | abstract | confirmed |
| C-007 | Santodonato et al., Nat. Commun. 9, 4520 | full_text | confirmed |
| C-008 | Fujishiro et al. (arXiv:2011.11573) | full_text | confirmed |
| C-009 | Miyasato et al. (arXiv:cond-mat/0610324) | full_text | confirmed |
| C-010 | periodictable 2.1.0 neutron tables | full_text | confirmed |
| C-011 | Mahat et al., JMMM 539, 168352 | metadata | unverified |
| C-012 | Kao et al., J. Alloys Compd. 509, 1607 | none | unverified |
| C-013 | Santodonato et al., Nat. Commun. 6, 5964 | abstract | confirmed |
| C-014 | Yadav et al. (arXiv:2510.09835) | full_text | confirmed |
| C-015 | Li and Levchenko, arXiv:1910.09555 | abstract | confirmed |
| C-016 | Kitagawa, JMMM 563, 170024 (read as arXiv:2209.14506) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figures S1-S4 were not supplied (none in arXiv ancillary files).
- Kao et al. [26] was not reached; the literature resistivity values come from a plot in a later theory paper, read by eye.
- [6], [8] full text, [16] full text and [51] full text were not read; other background references were only record-checked.
- The Tian-Ye-Jin re-fit uses values read from figures; the original work on that form was not opened.
- The Altshuler-Aronov magnitude estimate uses a recalled prefactor and an assumed diffusivity.
- Values read from figures carry reading uncertainty; raw data are not available.
- No search for priority claims.
