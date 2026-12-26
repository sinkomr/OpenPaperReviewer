# Review of "Coulomb Blockade in a One-Dimensional Array of Strong Josephson Junctions"

| | |
|---|---|
| Paper | arXiv:2611.02798v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures one array of 825 Al junctions and finds a low-bias Coulomb blockade with thermally activated sub-threshold current. That observation stands. The energy scale (threshold about 0.1 mV) is below a charge-2e clean-array theory, and the paper attributes the difference to strong charge fluctuations and to charge-e solitons from lead quasiparticles. The theory algebra reproduces, and the charge-e estimate is closer to the data, but "quantitative agreement" is not established: parameter-free values are 30–40 % above the paper's measured values, the activation energies change with the fitting choice, the device capacitances are weakly known, and the comparison omits the disorder that the paper's own estimate says should dominate. One device cannot show an exponential dependence on EJ/EC.

**In plain language.** The experiment shows that a long chain of tiny superconducting junctions blocks current at very small voltages. The blocking is weaker than the simplest estimates predict. The paper offers an explanation that is plausible in size but not yet pinned down. More devices and better-characterised numbers would be needed.

## 2. What the paper establishes

- A blockade with no resolvable supercurrent, lifted by temperature, with a switching threshold of roughly 60–90 µV (B-01, B-03, B-05).
- The device is far on the insulating side by the EJ/Eg criterion, and this conclusion survives large errors in Cg (A-01, A-02, A-06).
- The sine-Gordon results for charge 2e and the variant with a charge-e jump follow as written (C-01 to C-04).
- A long disordered array should not have a lower average threshold than a clean one in the paper's model (D-01).
- The charge-e scenario misses the sub-threshold current by about a factor of 1000, which the paper states (E-04).
- The supplementary figure shows every Arrhenius data set used, including the poor ones.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Agreement with the charge-e theory is not established (E-03, E-01, A-03, A-05)

The theory gives Ṽth = 113 µV and E(0) = 60 µeV without free parameters; the measured values are 87 µV and about 43 µeV (noise-weighted refits narrow or remove this gap). Fig. 4 floats the threshold at 90–110 µV instead. EC comes from thermometry whose data are not shown; Cg from an isolated-island formula. Neither has an uncertainty; an assumed EC error of ±20 % or factor of 2 in Cg moves Ṽth anywhere from about 60 to 200 µV. The paper's disorder estimate (382 µV) is set aside, with the conjecture that the measurement samples its low tail, 3.8 standard deviations down. On the mechanism, the paper's own geometric baseline (177 µV) is only 11 % above the quantum charge-2e value (158 µV); measured against a charge-2e electrostatic baseline (about 354 µV, this review's scaling) fluctuations account for a factor of 2.2 (1.4 if C simply replaces C⋆ in Eq. (9)). What holds: the charge-e estimate is closer than the charge-2e one. To resolve: an uncertainty budget with measured capacitances, and leads with quasiparticle traps as a control.

#### I-2: Activation energies and the 87 µV threshold depend on the analysis (B-04, B-07; also B-06, Minor)

The fits are to I on a linear scale. The points were extracted here from the vector figures; linear fits reproduce Fig. 3(c) exactly. Fitting ln I instead (points above 1 pA) gives 46, 33, 33, 31, 21, 13, 17 µeV at 10–70 µV against 41, 30, 26, 24, 19, 12, 8 µeV, and with a 0.2 pA cut 50, 41, 43, 36, 36, 25, 17 µeV. The straight-line threshold becomes 96 µV or 102–111 µV instead of 86 µV. Linear-scale fitting is right for purely additive noise; intermediate noise weightings give 43–49 µeV at 10 µV and 86–94 µV, and a free offset or a narrower temperature window gives 71–78 µV. A charge-e curve fitted to the paper's own values gives 102 µV. The finding that E falls with V survives. The comparison in I-1 can move either way with these choices. To resolve: ln I fits with stated window, uncertainties and offset.

#### I-3: An exponential dependence on EJ/EC is not observed (E-02)

One array gives one value of EJ/EC (about 3). The data are compatible in size with an exponentially suppressed threshold; they cannot show the dependence. Arrays or SQUID chains with tunable EJ/EC would. Chains with varied bandwidth have been studied with disorder pinning (Cedergren et al., C-002).

## 4. Minor and cosmetic points

- B-06: the 10 µV activation energy (42 µeV) needs an uncertainty; refits give mostly 40–50 µeV.
- C-06: the measured E(0)/eVth is about 0.5 from the paper's own numbers, not 0.6.
- D-05: the stated formula puts the dilute-quasiparticle limit near 160 mK, not 200 mK.
- C-05: the activation-energy ratio is about 4.8, not at most 4.
- D-02: the 382 µV and 78 µeV prefactors rest on unpublished simulations.
- D-03: the "distribution tail" explanation is a conjecture without evidence.
- E-06: the suppression at large EJ/EC is already stated in the paper's ref. [9] (C-001), which also lists long arrays at EJ/EC = 3 showing blockade.
- Fig. 4 and the text around Eq. (16) write Vth where Ṽth is meant.
- The legend of Fig. 4 gives the thresholds in mV (90, 100, 110) where µV is meant.
- The text layer of page 7 of the PDF carries a hidden fit report (B = 0.348 ± 0.050 K, the 20 µV fit).
- Fits stop at 143 mK although data to about 195 mK are shown; no reason is given.
- Ref. [23]: the title omits "Nb/AlOx/Nb" and ends with a stray "Available".

## 6. References

[9] (C-001), [30] (C-004) and [18] (C-005) support their use. [26] (C-003) supports the length scaling, not the quoted prefactors. [7] (C-002), [8] (C-006) and [31] (C-007) support their use in part. All were read as arXiv copies. [23] (C-008) was checked from its record and abstract, for its title only. No verdict rests on [14], [20], [21], [22] or [24–25], which were not opened, or on [23] beyond its title.

## 7. Methods

Transport data show the blockade convincingly and the supplement exposes all fits. Activation analysis (linear-scale fits, no uncertainties) and capacitance determination are the weak points. The theory is reproducible by hand; its comparison with experiment omits disorder. No data or code statement.

## 8. What would settle the open questions

1. ln I Arrhenius fits with uncertainties, from tabulated data (smallest step, existing data).
2. Thermometry trace, area-based C and an electrostatic calculation of Cg.
3. Several arrays differing in EJ/EC and length.
4. A control with quasiparticle traps or a parity-sensitive measurement.
5. Switching histograms over long times.
6. Publication of the disorder simulations.

There are no Critical findings; items 1 and 2 address most of the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: blockade, no critical current | established |
| B-03: threshold 60–90 µV | established |
| B-07: threshold 87 µV | established in part |
| E-01: reduced scale due to charge fluctuations | established in part |
| E-02: exponential suppression in EJ/EC | established in part |
| E-03: quantitative agreement with charge-e theory | established in part |
| E-04: sub-threshold current underestimated | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Array and normal resistance | 1 | Supported | none | High |
| A-02 | Josephson energy | 1 | Supported | none | High |
| A-03 | Charging energy from thermometry | 2 | Cannot Evaluate | Major | Medium |
| A-04 | Phase-slip amplitude | 1 | Supported | none | Medium |
| A-05 | Stray capacitance | 2 | Partially Supported | Major | Medium |
| A-06 | Deep insulating regime | 1 | Supported | none | High |
| B-01 | Coulomb blockade, no critical current | 1 | Supported | none | High |
| B-02 | Current oscillations | 1 | Supported | none | Medium |
| B-03 | Threshold range | 1 | Supported | none | High |
| B-04 | Arrhenius law | 2 | Partially Supported | Major | Medium |
| B-05 | Activation energy falls with bias | 1 | Supported | none | High |
| B-06 | Activation energy value | 2 | Partially Supported | Minor | Medium |
| B-07 | Extrapolated threshold | 2 | Partially Supported | Major | Medium |
| C-01 | Quantum capacitance replaces C | 1 | Supported | none | High |
| C-02 | Clean threshold for charge 2e | 1 | Supported | none | High |
| C-03 | Charge-2e activation energy | 1 | Supported | none | High |
| C-04 | Threshold with a charge-e jump | 2 | Supported | none | Medium |
| C-05 | Charge-2e overestimate factors | 1 | Partially Supported | Minor | High |
| C-06 | Measured ratio E(0)/eVth | 1 | Contradicted | Minor | Medium |
| D-01 | Disorder cannot lower a long-array threshold | 2 | Supported | none | Medium |
| D-02 | Simulated average threshold and width | 2 | Cannot Evaluate | Minor | Medium |
| D-03 | Measurement picks the low tail | 2 | Unsupported | Minor | Medium |
| D-04 | Quasiparticles in the leads | 1 | Supported | none | Medium |
| D-05 | Dilute condition up to 200 mK | 1 | Contradicted | Minor | High |
| E-01 | Reduced scale due to charge fluctuations | 2 | Partially Supported | Major | Medium |
| E-02 | Exponential suppression | 2 | Partially Supported | Major | High |
| E-03 | Quantitative agreement with charge-e solitons | 2 | Partially Supported | Major | Medium |
| E-04 | Sub-threshold current underestimated | 1 | Supported | none | High |
| E-05 | Blockade carried by solitons | 1 | Supported | none | Medium |
| E-06 | Culprit of earlier failures | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Haviland, Andersson, Ågren, J. Low Temp. Phys. 118, 733 (2000) | full_text | confirmed |
| C-002 | Cedergren et al., Phys. Rev. Lett. 119, 167701 (2017) | full_text | confirmed |
| C-003 | Vogt, Cole, Shnirman, New J. Phys. 18, 053026 (2016) | full_text | confirmed |
| C-004 | Cole et al., Phys. Rev. B 91, 184505 (2015) | full_text | confirmed |
| C-005 | Houzet, Yamamoto, Glazman, Phys. Rev. B 109, 155431 (2024) | full_text | confirmed |
| C-006 | Vogt et al., Phys. Rev. B 92, 045435 (2015) | full_text | confirmed |
| C-007 | Saira et al., Phys. Rev. B 85, 012504 (2012) | full_text | confirmed |
| C-008 | Dolata et al., J. Appl. Phys. 97, 054501 (2005) | abstract | confirmed |

## Appendix C: Limits of this review

Sources read as arXiv versions, or for [23] as record and abstract. Raw data are not available: the refits use marker positions from the figures (checked in Phase 7 by a second extraction), with plotted currents near zero limited by drawing precision and noise. The simulations of ref. [27] are unavailable. Koch et al. and the Cooper-pair-box value of λ were not rechecked beyond the large-EJ/EC formula. The benchmarks for the Arrhenius and Cg checklist items are judgement. No person has checked this review.
