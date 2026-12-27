# Phase 5: Methods deep-dive

## Topic 1: Sample design and replication

**What the paper does.** One 10×10 mm² chip per plasma dose (0, 20, 40, 60 s), all cut from one wafer and deposited with the same 188-cycle recipe (Sec. II.A). Each chip gives one 500 nm wire for transport. A separate 0/60 s duplicate pair on a different substrate (HF-Si, no Al2O3) serves for XPS. A third untreated film (Hall bar) supplies D.

**What standard practice requires.** Comparisons between treatments need replicates, or an estimate of chip-to-chip and wire-to-wire scatter, so that a treatment effect can be compared with the scatter (P-6, P-12, P-43, P-44). Ideally untreated and treated regions come from one chip, measured in one cooldown.

**Assessment.** Gap. Every dose comparison is n = 1. The paper repeatedly uses "sample-to-sample scatter" as a yardstick (Sec. IV.B, IV.C) but never measures it. The only independent estimate, from the Hall bar (Tc 0.6 K below A_0s), suggests scatter comparable to the effects interpreted. The design is sound in characterizing the same films across XRD, ellipsometry and transport. It is weak for attributing the 0.36 K Tc differences, the 5–21% Jsw differences, or the ≥0.5 K endpoint shift to dose.

**Claims affected.** A-06, C-02, D-02, E-02, E-05, E-06, E-08.

**What would close it.** At least two untreated and two treated wires per dose, ideally on one chip with masked plasma exposure, measured together.

## Topic 2: Thermometry and the two temperature scales

**What the paper does.** R(T) at 300 nA on the wires (setup not stated). Isw(T) on a dipstick in liquid helium with a heater screwed to the sample board and a Lakeshore 336 controller. Thermometer location and calibration are not stated (Sec. II.B.2). "The measurement setup determines Tc with an accuracy of approximately 0.01 K."

**What standard practice requires.** A calibrated thermometer in good thermal contact with the sample, stated location and calibration, and agreement between probes of the same transition (P-17, P-18; CL-SUPERCONDUCTIVITY item 4).

**Assessment.** Gap. The data themselves show the two scales disagree. A_0s has a zero-resistance state at 13.0 K in the I-V sweeps but is near its normal resistance at 12.6 K in R(T) (Table I). Tcfit − Tc ranges over 0.6–1.6 K. This inconsistency is larger than the effect on which the near-Tc headline rests. The 0.01 K "accuracy" applies, at most, to the reproducibility of the R(T) midpoint, not to agreement between setups.

**Claims affected.** E-01, E-02, E-05, E-06, D-03.

**What would close it.** Both measurements on one stage with one calibrated thermometer, and R(T) recorded on the dipstick at the bias of the I-V sweeps.

## Topic 3: Thickness normalization

**What the paper does.** Current densities use the total XRR thickness (oxide included), as the paper states (Sec. III.B.2). The thickness behind ρdc is not stated. The optical model treats the whole XRR thickness as one homogeneous NbN layer (Sec. IV.B, [23]).

**What standard practice requires.** State the conducting thickness and report sheet resistance when the thickness changes with treatment (P-21, P-30, P-38).

**Assessment.** Gap. The film grows by 1.5 nm of what the paper calls dielectric oxide. Normalizing to the total thickness inflates resistivity rises and deflates current densities by the same ~13%. If ρdc uses the total thickness, the sheet resistance rises by only ~6.5%, all within 20 s, and the "21% resistivity rise" mostly reflects normalization. The ratio ρdc/ρopt and RRR are insensitive to this, so the paper's internal consistency checks do not catch it.

**Claims affected.** C-01, C-06, D-01, D-02, E-04.

**What would close it.** Report the sheet resistances and the thickness used, and give a two-layer XRR fit separating NbN from oxide.

## Topic 4: XPS acquisition and analysis

**What the paper does.** Monochromated Al Kα. Spectra as received and after a single 15 min Ar+ sputter (~5 nm, calibration unstated). Background-subtracted, normalized with handbook sensitivity factors and to the Nb 3d maximum. Assignment by reference lines, with no fitting or quantification (Sec. II.B.1, III.A.2). The samples are a duplicate pair on a different substrate.

**What standard practice requires.** Constrained peak fitting with fixed doublet ratios, quantification with a stated detection limit, depth calibration, survey spectra, and stated sample history (P-23–P-29) [card T-PHOTOELECTRON-SPECTROSCOPY].

**Assessment.** Partly sound, partly gap. The surface conversion to Nb2O5 is large enough to read without fitting (B-01). Normalizing every panel to the Nb 3d maximum allows direct comparison, and the sputter artefacts are acknowledged. But the bulk-identity and interior-phase claims (B-02, B-03, B-06, B-08) need quantification and more than one depth. The duplicate pair's thickness and air-exposure history are not reported, and no survey spectra are shown.

**Claims affected.** B-02, B-03, B-04, B-05, B-06, B-08.

**What would close it.** A quantitative depth profile with fits, on the transport chips or with thickness-matched duplicates.

## Topic 5: Switching-current acquisition and fitting

**What the paper does.** 10 nA-step sweeps, two per temperature, maximum retained, points below 1 µA excluded (Sec. III.B.2). Tcfit from a 4–5-point linear fit of Isw^(2/3), fixed. One-parameter KL fit (R² reported). Jdep from ρopt, β0 = 2.0 and D = 0.53 cm²/s.

**What standard practice requires.** Switching-current distributions (or at least the spread of repeated sweeps), fit residuals and parameter uncertainties, alternative models, and propagation of input uncertainties into η (P-13, P-15, P-16, P-39–P-42) [C-002].

**Assessment.** Partly sound: the exclusion rule and the max-of-two rule are disclosed, and the depairing calculation is correct for its inputs [C-001, C-004]. Gap: no uncertainties anywhere, no residuals, and the "1.2 standard deviations" figure is quoted without its uncertainty. The choice of ρopt over ρdc changes η by a factor 2.5 without a test, and departs from the practice of [36] [C-002].

**Claims affected.** D-03, D-07, D-08, E-07.

**What would close it.** Report the Isw spread, fit residuals and parameter uncertainties, and η computed with both resistivities.

## Topic 6: Reliance on an unpublished companion study

**What the paper does.** XRR thicknesses, ρopt, the Drude N and µ, the 4.9 eV absorption band, the equality of the films before treatment, and the interpretation of N and µ all come from Ref. [23], "unpublished" (Secs. II.B.1, III.A.1, III.B.1, IV.A, IV.B).

**What standard practice requires.** Data that a conclusion depends on should be shown or available (P-1, P-30, P-38).

**Assessment.** Gap. Several headline numbers (thickness saturation, the 25% optical rise, Jdep through ρopt) cannot be checked.

**Claims affected.** A-05, A-06, C-01, C-04, D-06, D-07.

**What would close it.** Include the XRR and ellipsometry data and fits, or post [23].

## Topic 7: Data availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data behind the figures in a repository [card C-AVAILABILITY].

**Assessment.** Gap (common in the field). Numerical values are tabulated in Tables I and II, which allowed recomputation.

**Claims affected.** none directly.

**What would close it.** A data deposit for Figs. 1–4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 5; D-03 |
| P-3 | Same values throughout | complies | D-01, C-01 (abstract and text agree) |
| P-4 | Derived numbers recompute | complies | C-01, C-03, D-01, D-05, D-06, D-07; exception C-05 |
| P-5 | Figures show what text says | complies | A-02, B-01, E-01 |
| P-6 | Control comparison | departs | Topic 1; E-02 |
| P-7 | Alternatives tested | departs | E-02, E-03 |
| P-8 | Conclusions match results | departs | E-02, E-06, F-01 |
| P-9 | Independent lines of evidence | departs | B-08; E-02 (Isw only) |
| P-10 | Processing steps described | complies | Fig. 1 and 2 captions; Sec. III.B.2 |
| P-11 | Robustness to processing choices | departs | D-07 (ρopt vs ρdc); D-03 |
| P-12 | Sample size stated | departs | Topic 1 |
| P-13 | Effects with uncertainties | departs | C-02, D-02, E-02 |
| P-14 | Scatter fits measurement | departs | C-02; Topic 2 |
| P-15 | Analysis choices disclosed | complies | D-01 |
| P-16 | Uncertainty propagation | departs | D-06, D-07 |
| P-17 | Thermometer calibration | not enough detail to tell | Topic 2 |
| P-18 | Agreement between probes | departs | E-01; Topic 2 |
| P-19 | Zero resistance shown | not enough detail to tell | C-02 (R(T) not shown) |
| P-20 | Ic and Bc2 criteria | complies | D-05; Sec. II.B.2 |
| P-21 | Resistance to resistivity conversion | not enough detail to tell | C-01; Topic 3 |
| P-22 | Excitation and heating | not enough detail to tell | Isw sweeps hysteretic; self-heating not discussed |
| P-23 | XPS energy referencing | complies | B-01 |
| P-24 | Peak fitting | departs | B-03; Topic 4 |
| P-25 | Chemical-state assignment | complies | B-01 (database lines); B-04 weak |
| P-26 | Quantification | departs | B-02 |
| P-27 | Information depth and sputter artefacts | departs | B-02, B-08 |
| P-28 | Sample history before XPS | not enough detail to tell | B-05 |
| P-29 | Sputter recipe and depth | not enough detail to tell | B-02 |
| P-30 | Thickness determination | not enough detail to tell | A-05, A-06 |
| P-31 | Composition on the film | departs | Topic 4 |
| P-32 | Signal from film not substrate | complies | XPS pair grown without Al2O3 for this reason |
| P-33 | Peaks assigned to reference | complies | A-02 (positions); intensities not compared (A-03) |
| P-34 | Undetected phases | not enough detail to tell | A-02 |
| P-35 | Preferred orientation | departs | A-03 |
| P-36 | Instrumental broadening | not enough detail to tell | A-04 |
| P-37 | More than one XRD geometry | departs | A-03 |
| P-38 | Ellipsometry model and fit | not enough detail to tell | Topic 6 |
| P-39 | Model choice and fixed parameters | departs | D-03 |
| P-40 | Residuals | departs | D-03 |
| P-41 | Fitted uncertainties | departs | D-03 |
| P-42 | Model comparison | departs | D-03 |
| P-43 | Number of samples | departs | Topic 1 |
| P-44 | Independent preparations | departs | all doses from one deposition, one chip each |
| P-45 | Sources of variation | departs | D-02 (B_20s outlier unexplained); etch times |
| P-46 | Ageing and sample history | not enough detail to tell | F-01, B-05 |
| P-47 | Like-for-like comparison | not enough detail to tell | D-08 |
| P-48 | Plasma power and sample temperature | not enough detail to tell | A-01 |

## Effect on verdicts

No verdict changed.
