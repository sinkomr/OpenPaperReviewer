# Review of "Origin of the superconductor-insulator transition in disordered two-dimensional films"

| | |
|---|---|
| Paper | arXiv:2608.07101, v2 |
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

The paper measures resistance and superfluid stiffness Js on the same NbN devices, about 3 nm thick, as disorder is increased towards the superconductor-insulator transition (SIT). The core observations hold: the stiffness turns down at the Berezinskii-Kosterlitz-Thouless (BKT) line in films up to 15.5 kΩ; near the SIT it falls much faster than the pairing temperature Tc0; and from 12 kΩ on it lies a factor 1.2 to 2.2 below the dirty-limit mean-field estimate. What is weaker is the step from there to an "origin". The attribution to quantum phase fluctuations is an inference with untested alternatives, the onset of the departure cannot be located because no stiffness data exist between 5.2 and 12 kΩ, and the second-order character of the transition and a gap minimum are not shown. No finding is Critical. Citation verification is partial: one uncited work named in the abstract was confirmed only as a record, and most of the paper's background references were not opened.

**In plain language.** The authors made very thin superconducting films with more and more disorder and measured how rigid the superconducting state is. That rigidity collapses just before the films turn into insulators, faster than the standard "electrons pair less strongly" picture predicts. This fits the idea that quantum jitter of the superconducting phase destroys it, but the experiment does not rule out every other explanation.

## 2. What the paper establishes

- Resistance and stiffness were measured on the same devices, with drive-power, stray-field and capacitance checks (method description; Topic 1).
- A series of films goes from superconducting to insulating with no plateau in the measured range (A-01, A-02).
- The stiffness follows a BCS-like temperature dependence and turns down near Js = 2T/π, and the resistance follows the Halperin-Nelson form, up to 15.5 kΩ (B-01, B-02). The jump itself is best covered at 12.3 and 13 kΩ.
- Js(0) spans a wide range (B-03), agrees with the dirty-limit estimate between 3 and 5 kΩ, lies below it from 12 kΩ on (C-05), and falls fourfold between 12 and 15.5 kΩ while Tc0 falls only from about 2.0 to 1.15 K (C-07). TBKT follows it below the fluctuation formula (C-06).
- The activation scale E* matches the vortex fit parameter µ and lies below the BCS gap near the SIT (D-03).
- Fluctuation fits give similar Tc0 to the inflection-point rule (A-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The mechanism, its novelty and the "origin" are stated more strongly than shown (E-01, E-02, E-04)

The measured fact is a shortfall of Js(0) below a mean-field formula. Quantum phase fluctuations are one explanation. The paper's own mean-field numerics (dashed line in Fig. 3f) lie above the data near 12-14 kΩ, which counts against static granularity alone, but that curve has a fitted energy scale and a disorder map built from the measured data (E-08), and stops short of 15.5 kΩ. Mesoscopic inhomogeneity along the meanders and failure of the Mattis-Bardeen relation in a pseudogap state are not tested, and no estimate of the fluctuation suppression is given. The same signature and attribution were reported for NbN by Mondal et al. in 2011, in films at least 50 nm thick [C-003], so "so far elusive" and "unambiguous" are not supported. The new element is the measurement in 3 nm, two-dimensional films. "Origin of the SIT in 2D films" rests on one material and thickness, and the paper itself contrasts it with InOx. **Would resolve it:** a parameter-free fluctuation estimate set against an inhomogeneous mean-field calculation on the same energy scale, or a change of screening at fixed disorder; a stated comparison with [36].

#### I-2: No stiffness data where the departure sets in (C-04)

Js(0) points lie at 0.66-5.2 kΩ and 12.0-15.5 kΩ. Regime II (about 5-11 kΩ) has no point inside it, and at the first point beyond the gap the ratio to mean field is about 0.81, no lower than for the two least disordered films (0.74 and 0.83 at 0.66 and 0.8 kΩ). "Follows BCS in regimes I and II" and the position of a "sharp drop" are therefore not established; what is shown is agreement to about 10 % from 3.1 to 5.2 kΩ and a clear shortfall from about 12.3 kΩ. **Would resolve it:** two or three films between 6 and 11 kΩ.

#### I-3: The continuous, second-order character is not shown (E-03)

No stiffness is measured between 15.5 kΩ (Js(0) = 0.19 K) and the insulator near 18 kΩ, so a jump there is not excluded; in InOx the stiffness is suppressed and then jumps [C-006]. The exponent 0.67 offered alongside is compatible with the data only if Rc is near the bottom of the stated range: fitting the five points gives 0.55 to 1.4 for Rc between 16 and 18 kΩ (C-08). **Would resolve it:** films, or a fine tuning series, through Rc.

## 4. Minor and cosmetic points

- D-01, D-02: the gap minimum and its coincidence with a crossover are not resolved. Six gap values from tunnelling work "in preparation" scatter between 10.5 and 21 K (17 and 10.5 K at 5.2 and 5.6 kΩ), with no spectra or uncertainties, and the crossover is unlocated (I-2). No headline conclusion uses the minimum.
- A-07: the quoted FδTLS = 0.191 is about ten times what the fit in Fig. S5 implies (about 0.02); probably a decimal slip for 0.0191.
- C-02: Eq. 6 / S.11, with the stated definitions, does not reproduce the Tc0 curve: the p. 10 γc (+5.312) gives no suppression and the printed tD = (π/2)e²R/h fails above 2.3 kΩ. The S.11 γc with tD ≈ 0.47 e²R/h reproduces it, so these look like misprints.
- C-03: Gi is 0.27 RNe²/h on p. 5 and 1.086 RNe²/h on p. 9; the theory source supports 0.27 [C-005].
- C-09: "Js(0) ≃ Js(TBKT) = πTBKT/2" exceeds the measured Js(0) twofold at 15.5 kΩ. C-10: z ≃ 1 is compatible with the data but follows largely from the BKT relation.
- C-01: the Tc0 fit misses one strongly disordered film by about 1.1 K (1.6 K measured, 2.7 K fitted).
- E-09: the Fig. 3 legends cite [15] (a-NbSi, no stiffness data) and [40] (InOx) for NbN-like points.
- A-06: dc and ac TBKT differ by 10-30 % near the SIT; the ED Fig. 1a temperature axis is a factor of ten low.
- A-08: the stated Tc0 error (about ±17 % in the example) is larger than the symbols.
- A-03: zero resistance is not shown for the 16.5 kΩ film that sets the lower bound on Rc. A-04: Eq. 1 fits are shown only up to 12.3 kΩ.
- B-04: the reduced temperature is given as 0.77-0.83 in different places; "unprecedented" is not supported by a comparison.
- B-05: IV-derived stiffness is 10-15 % low, one film. B-06: µ/Js scatters from 3 to 7 (π²/2 = 4.93, not 4.96); the far smaller values of Yong et al. [C-002] are not discussed.
- D-04, D-05: E* scales roughly with TBKT from 3 kΩ upward (E*/TBKT ≈ 3.1-3.8), which the change of mechanism should explain.
- E-05: Yong et al. had already reported a robust BKT transition near the SIT in ultrathin NbN [C-002]. E-07 depends on I-1.
- E-06: the InOx films are 40 nm thick in the cited work, not 30 nm (Cosmetic) [C-006].
- E-08: the W-RN map gives about 2 kΩ at zero disorder.
- Editorial: a "[cite …]" placeholder remains on p. 9; Haviland, Liu and Goldman are named in the abstract but not listed [C-012, record only]; one versus two sputtered films; Tc00 = 14 K versus 14.3 K; an axis in ED Fig. 4 is labelled in K instead of kΩ.

## 6. References

[19] supports the p. 5 Gi and Eq. 5 but not the p. 9 value. [21] supports the method, in less disordered films. [26] reports the InOx jump as cited, with 40 nm films. [39] supports µ/Js = π²/2. [40] supports T0 ≈ 5.5 Js but cannot be the source of the NbN legend points; [15] does not contain stiffness data. [48] and [36] are cited for narrower things than they show: both bear directly on the novelty statements. [29] and [30] are unavailable.

## 7. Methods

Sound: same-device dc and ac measurement; power, field and capacitance checks; two routes to TBKT. Gaps: no sample table or uncertainties; no data between 5.2 and 12 kΩ; a mean-field baseline that cannot be recomputed from the printed equations as written (though Eq. 4 with measured Tc0 agrees with the data to about 10 % from 3 to 5 kΩ); a scaling overlay without a fitted critical point; an empirical disorder map; no data or code statement. A possible offset of about 5-6 % in Js from the reference temperature of the two-level-system correction is an inference of this review and does not change any finding.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. A quantitative test of the fluctuation mechanism against inhomogeneous mean-field theory (I-1).
2. Stiffness of films at 6-11 kΩ and between 15.5 kΩ and Rc (I-2, I-3).
3. Tunnelling spectra and gap values with uncertainties (D-01, D-02).
4. A sample table with uncertainties, and the exact baseline expression or code.
5. Corrections to FδTLS, Gi, Eq. 6, the πTBKT/2 relation, legend references and the ED Fig. 1a axis.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: BKT type near the SIT | established |
| C-04: agreement in regimes I and II | established in part |
| C-05: deficit beyond 12 kOhm | established |
| C-07: stiffness vanishes, Tc0 finite | established |
| E-01: quantum phase fluctuations | established in part |
| E-02: discrimination and unambiguous evidence | established in part |
| E-04: origin clarified | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | no intermediate metal | 2 | Supported | none | Medium |
| A-02 | Tc falls with RN | 1 | Supported | none | High |
| A-03 | critical resistance bracket | 2 | Partially Supported | Minor | Medium |
| A-04 | Eq. 1 fits to the SIT | 1 | Partially Supported | Minor | Medium |
| A-05 | Tc0 from fluctuation fit | 1 | Supported | none | Medium |
| A-06 | TBKT constrained to a few percent | 1 | Partially Supported | Minor | Medium |
| A-07 | TLS loss product | 1 | Contradicted | Minor | High |
| A-08 | Tc0 error bars | 1 | Contradicted | Minor | Medium |
| B-01 | Js follows Eq. 3 then drops | 2 | Supported | none | Medium |
| B-02 | BKT type near the SIT | 2 | Supported | none | Medium |
| B-03 | range of Js(0) | 1 | Supported | none | High |
| B-04 | phase regime of 80 % | 2 | Partially Supported | Minor | Medium |
| B-05 | stiffness from IV curves | 2 | Partially Supported | Minor | Medium |
| B-06 | vortex-core energy | 2 | Partially Supported | Minor | Medium |
| C-01 | Finkel'stein plus fluctuation fit | 2 | Partially Supported | Minor | Medium |
| C-02 | printed Finkel'stein formula | 1 | Contradicted | Minor | High |
| C-03 | Gi in the Methods | 1 | Contradicted | Minor | High |
| C-04 | agreement in regimes I and II | 2 | Partially Supported | Major | High |
| C-05 | deficit beyond 12 kOhm | 2 | Supported | none | Medium |
| C-06 | TBKT against Eq. 5 | 2 | Supported | none | Medium |
| C-07 | stiffness vanishes, Tc0 finite | 2 | Supported | none | Medium |
| C-08 | exponent 0.67 | 2 | Partially Supported | Minor | High |
| C-09 | relation at the SIT | 1 | Contradicted | Minor | High |
| C-10 | z close to 1 | 2 | Partially Supported | Minor | Medium |
| D-01 | gap minimum | 2 | Unsupported | Minor | Medium |
| D-02 | crossover at the gap minimum | 2 | Unsupported | Minor | High |
| D-03 | E* close to µ below Eg | 2 | Supported | none | Medium |
| D-04 | activation changes character | 2 | Partially Supported | Minor | Medium |
| D-05 | quasiparticles dominate in regime I | 2 | Partially Supported | Minor | Medium |
| E-01 | quantum phase fluctuations | 3 | Partially Supported | Major | Medium |
| E-02 | discrimination and unambiguous evidence | 3 | Partially Supported | Major | Medium |
| E-03 | second-order transition | 3 | Unsupported | Major | Medium |
| E-04 | origin clarified | 3 | Partially Supported | Major | Medium |
| E-05 | open question on BKT | 2 | Partially Supported | Minor | High |
| E-06 | InOx film thickness | 1 | Contradicted | Cosmetic | High |
| E-07 | NbN versus InOx | 3 | Partially Supported | Minor | Medium |
| E-08 | W to RN mapping | 2 | Partially Supported | Minor | High |
| E-09 | legend sources | 1 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Weitzel et al., Sharpness of the Berezinskii-Kosterlitz-Thouless transition in disordered NbN films, Phys. Rev. Lett. 131, 186002 (2023) | full_text | confirmed |
| C-002 | Yong et al., Robustness of the Berezinskii-Kosterlitz-Thouless transition in ultrathin NbN films near the superconductor-insulator transition, Phys. Rev. B 87, 184505 (2013) | full_text | confirmed |
| C-003 | Mondal et al., Phase fluctuations in a strongly disordered s-wave NbN superconductor close to the metal-insulator transition, Phys. Rev. Lett. 106, 047001 (2011) | full_text | confirmed |
| C-004 | Chand et al., Phase diagram of the strongly disordered s-wave superconductor NbN close to the metal-insulator transition, Phys. Rev. B 85, 014508 (2012) | full_text | confirmed |
| C-005 | König et al., Berezinskii-Kosterlitz-Thouless transition in homogeneously disordered superconducting films, Phys. Rev. B 92, 214503 (2015) | full_text | confirmed |
| C-006 | Charpentier et al., First-order quantum breakdown of superconductivity in an amorphous superconductor, Nat. Phys. 21, 104 (2025) | full_text | confirmed |
| C-007 | Khvalyuk et al., Near-power-law temperature dependence of the superfluid stiffness in strongly disordered superconductors, Phys. Rev. B 109, 144501 (2024) | full_text | confirmed |
| C-008 | Benfatto, Castellani, Giamarchi, Berezinskii-Kosterlitz-Thouless transition within the sine-Gordon approach, in 40 Years of BKT Theory, p. 161 (2013) | full_text | confirmed |
| C-009 | Caviglia et al., Electric field control of the LaAlO3/SrTiO3 interface ground state, Nature 456, 624 (2008) | full_text | confirmed |
| C-010 | Mondal et al., Role of the vortex-core energy on the Berezinskii-Kosterlitz-Thouless transition in thin films of NbN, Phys. Rev. Lett. 107, 217003 (2011) | full_text | confirmed |
| C-011 | Sharma et al., Power-law suppression of superfluid stiffness in high-kinetic-inductance NbN films, arXiv:2607.20096 (2026) | full_text | confirmed |
| C-012 | Haviland, Liu, Goldman, Onset of superconductivity in the two-dimensional limit, Phys. Rev. Lett. 62, 2180 (1989) | metadata | unverified |
| C-013 | Marrache-Kikuchi et al., Thickness-tuned superconductor-insulator transitions under magnetic field in a-NbSi, Phys. Rev. B 78, 144520 (2008) | full_text | confirmed |

## Appendix C: Limits of this review

- Numbers read from figures carry about ±5 % (logarithmic axes) and were read from rendered pages; raw data were not available.
- Sources were read as arXiv preprints, not published versions. The E-06 thickness finding rests on a preprint.
- [29], [30] ("in preparation") could not be read; [3], [11], [55] and other older or background references were not opened.
- The numerics were not reproduced.
- C-012 was confirmed only as a bibliographic record.
