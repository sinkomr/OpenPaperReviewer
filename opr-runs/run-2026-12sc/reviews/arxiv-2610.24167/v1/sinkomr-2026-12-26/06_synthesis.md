# Review of "Probing wetting and solidification dynamics of neon thin films with a high-Tc superconducting circuit"

| | |
|---|---|
| Paper | arXiv:2610.24167v1 |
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

The paper uses a YBCO coplanar stripline resonator in a hermetic cell to follow neon films above and below the triple point. The real-time traces, the voltage tuning, the thinning on freezing and the weak link between liquid and solid thickness are shown. Several headline statements need narrowing: uniformity is not measured and the data shown do not exhibit saturation at 20 nm, the liquid thickness range has a gap, the one-order solid spread applies to the bulk of 1-10 µm films only, the two-fold rise in quality factor holds for one mode against a thinnest-film baseline that another figure puts much higher, and dielectric loss is excluded only for unchanged material losses. No headline claim fails outright, so no finding is rated Critical. The single most important reason for the Major findings is that the abstract and conclusion state more broadly what the figures show for a narrower range or case.

**In plain language.** The authors use a tiny superconducting circuit to sense how thick a layer of liquid or frozen neon is. The sensing works and shows lively behaviour. Some of the statements drawn from it are broader than the plots allow. The unexplained improvement of the circuit with neon needs a clean comparison with the bare circuit.

## 2. What the paper establishes

- A YBCO resonator stays usable to 26 K and tracks liquid and solid neon in real time (A-05, B-01, B-05, C-01, G-01). Two modes are followed, and simulated and measured full-fill shifts agree closely in three of four cases.
- Liquid films show slow growth, dip-and-recover transients, long-lived oscillations and full filling (C-04, C-05, C-07).
- A DC bias changes the neon loading of the resonator quadratically, an effect that fades for thick films (D-01, D-03).
- Freezing almost always thins the film, typically by ten to fifty times, with a weak rising trend between liquid and solid thickness (E-01, E-02, E-03).
- Solid-film quality factors rise with inferred thickness, and the CeO2 layer alone cannot explain it (F-01, F-04).
- The hedged conclusion that this cell is not ideal for precise solid films stands (G-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The liquid-film description goes beyond the trace (C-02, C-03, C-08)

The abstract says wetting is uniform and saturates near 20 nm. The three regime-I doses in the Fig. 2a inset give steps of about 0.4, 0.55 and 0.5 MHz: no levelling off. The next data shown start about 30 MHz lower (about 0.6 µm on Fig. 2b). One resonator mode gives a spatial average, so it cannot show uniformity over the chip. No liquid data between about 20 nm and 0.5 µm appear in any figure, against the statement that the entire range was explored. What stands: gradual, monotonic loading to an effective 20 to 30 nm. Resolution: show the omitted doses, or say the range is jumped.

![Fig. 2a, regime I and its inset](figures/fig2a_regime1.png)

*The three steps in the inset are of similar size. From Fig. 2a of Dizdar et al., arXiv:2610.24167v1; CC BY 4.0; cropped.*

#### I-2: Spread of solid thickness (E-05)

The abstract and conclusion give "approximately an order of magnitude" across liquid levels. Section IV restricts that figure to 1-10 µm liquid films and says thicker ones span nearly the full range. In Fig. 3b most points from 1 to 10 µm lie within 1 to 1.5 decades by eye, with isolated outliers (0.001 and 1.3 µm near 1 µm); at 10 µm and above the scatter is much wider. No spread measure, trial count or censoring rule is given, and liquid films below 0.8 µm, including regime I, have no freezing data. A preprint of the comparison work reports two to nearly three orders [C-001]. The conclusion that thickness is poorly controlled stands or becomes stronger.

#### I-3: Size of the quality-factor rise (F-03)

Along the solid-film points the differential Q rises 1.9 times but the common Q only 1.4 times. Fig. 5 gives the differential loaded Q as about 0.68×10^3 at 23.5 to 26 K, against 0.46×10^3 for the thinnest film in Fig. 4. If Fig. 5 is the bare cell under the same conditions, the gain over bare is about 1.3 and the first neon lowers Q; the paper does not say what cooldown Fig. 5 is from. Resolution: bare-cell Q from the Fig. 4 cooldown.

#### I-4: Dielectric loss is excluded only under fixed loss tangents (F-05)

Fig. 6b shows no lossy region losing more than about 10 % of its share of field, so redistribution among materials of unchanged loss cannot give a factor near two; this goes further than the CeO2 line drawn in Fig. 4. It does not exclude neon changing a surface loss, which the paper itself raises through [21], nor test what sets the absolute Q. The paper's appeal to conductor loss in YBCO [18, 19] makes a dielectric limit less likely but is not a measurement on this device. Narrow the statement to "dielectric filling with unchanged material losses does not explain the rise".

## 4. Minor and cosmetic points

- B-03, B-04, E-04: the calibration needs caveats. The paper's Fig. 2b points give a slope of about 60 to 80 % of the full shift per µm between 0.05 and 0.5 µm and 17 % per µm from 1 to 2.5 µm, so df/dt does not peak at 1 µm; what peaks there is t·df/dt, and the abstract's "window near 1 µm" stands (B-05). Likewise "most precise" for 1-10 µm holds against thicker films, but 5-10 µm is poorly resolved. Baseline handling and uncertainty are not stated; Fig. 3a suggests the bare-frequency temperature slope was removed.
- F-02: liquid points (above about 0.8 µm) follow the solid-film plateau and do not themselves show the rise.
- A-01: the helium reference does not establish a ripplon limit near 100 MHz.
- B-02: the hybrid measurement said to show undercoupling is not presented.
- C-06: the evaporation mechanism for the oscillations has no thermal data behind it.
- D-02: one sweep is shown for "no hysteresis"; "free of pinning" holds only to its resolution.
- E-06: liquid thicknesses of 10 to 100 µm cannot be told apart.
- E-07: cooling-rate similarity is judged by eye, without counts.
- E-08: the spread agrees with [11]; a rate-independence test was not found there, and drive power is not stated.
- G-03: the citation does not compare thickness control between growth methods.
- G-04: the thermal-link explanation is untested.
- The title page is dated 20 October, the arXiv submission 16 October.

![Fig. 2b](figures/fig2b.png)

*On the logarithmic axis the steepest point is the maximum of t·df/dt, not of df/dt. From Fig. 2b of Dizdar et al., arXiv:2610.24167v1; CC BY 4.0; cropped.*

## 5. Concerns raised at intake

None (standard review).

## 6. References

[5], [7], [9], [10], [17], [19], [20] and [21] support their use. [4] and [6] support narrower statements (G-03, A-01). [11] agrees on stochastic freezing; its spread is comparable with the scatter of Fig. 3b and wider than the one order quoted (read as preprint). [8] and [18] were read as abstracts only, which do not settle the specific statements. [13] (permittivities) and [16] (oscillation threshold) could not be checked. All records matched; [19] has an Author Correction for a name spelling only.

## 7. Methods

- Thickness gauging: sound as a relative measure; baseline handling, geometry and uncertainty are not stated.
- Liquid dynamics: clear real-time traces; no temperature, pressure or dose amount.
- Electrostatic tuning: thickness dependence argues for a film effect; no bare sweep or magnitude estimate. A surface-tension estimate with a recalled neon value gives a few nm, against tens of nm implied by 0.8 MHz; this is a flag to check, not a finding.
- Freezing statistics: all trials plotted; counts, spread measure, censoring and drive power missing.
- Loss analysis: two modes and a participation test; no fit method, coupling Q or bare reference in Fig. 4.
- No data or code statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Bare-cell loaded and internal Q from the Fig. 4 cooldown, with fit traces (I-3).
2. f0(T), gap widths, frequency noise and δt/t against t (I-2, minor points).
3. The uncut filling run with temperature, pressure and gas amount (I-1).
4. Per-trial data, counts, drive power and binned spreads (I-2).
5. Temperature or power dependence of Q with and without neon, and after removing neon (I-4).
6. Bare-cell voltage sweep and both sweep directions.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: sensing window near 1 µm | established |
| C-02: uniform wetting | established in part |
| C-03: saturation near 20 nm | established in part |
| C-04: drainage of thicker films | established |
| C-05: spontaneous oscillations | established |
| D-01: electrostatic tuning | established |
| E-05: order-of-magnitude solid spread | established in part |
| F-03: two-fold rise in Q | established in part |
| F-05: dielectric loss ruled out | established in part |
| G-01: hermetic packaging enables the studies | established |
| G-02: may not suit controlled solid films | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Helium linewidths and ripplons | 1 | Partially Supported | Minor | Medium |
| A-02 | Coherence on solid neon | 1 | Supported | none | High |
| A-03 | Triple-point wetting | 1 | Supported | none | Medium |
| A-04 | How qubit films have been grown | 2 | Supported | none | Medium |
| A-05 | High-Tc resonators see the liquid | 1 | Supported | none | High |
| B-01 | YBCO stays superconducting | 1 | Supported | none | High |
| B-02 | Mode identity and coupling regime | 1 | Cannot Evaluate | Minor | High |
| B-03 | Frequency to thickness mapping | 2 | Partially Supported | Minor | High |
| B-04 | df/dt maximum at 1 µm | 1 | Contradicted | Minor | High |
| B-05 | Sensing window near 1 µm | 1 | Supported | none | High |
| B-06 | 2D simulation suffices | 1 | Supported | none | Medium |
| C-01 | Four regimes | 1 | Supported | none | High |
| C-02 | Uniform wetting | 2 | Partially Supported | Major | High |
| C-03 | Saturation at 20 nm | 2 | Partially Supported | Major | High |
| C-04 | Drainage of thick films | 2 | Supported | none | Medium |
| C-05 | Spontaneous oscillations | 2 | Supported | none | Medium |
| C-06 | Evaporative mechanism | 2 | Unsupported | Minor | Low |
| C-07 | Full fill in regime IV | 1 | Supported | none | High |
| C-08 | Whole thickness range explored | 2 | Unsupported | Major | High |
| D-01 | In-situ electrostatic tuning | 2 | Supported | none | Medium |
| D-02 | No hysteresis | 2 | Partially Supported | Minor | Medium |
| D-03 | Nonuniform liquid | 1 | Supported | none | Medium |
| E-01 | Thinning on freezing | 1 | Supported | none | High |
| E-02 | Thinning factor | 2 | Supported | none | Medium |
| E-03 | Weak correlation | 1 | Supported | none | High |
| E-04 | Most precise range | 1 | Partially Supported | Minor | High |
| E-05 | Order-of-magnitude solid spread | 2 | Partially Supported | Major | Medium |
| E-06 | Thick liquid films | 2 | Partially Supported | Minor | High |
| E-07 | Cooling rate | 2 | Partially Supported | Minor | Medium |
| E-08 | Agreement with earlier work | 2 | Partially Supported | Minor | Medium |
| F-01 | Q rises with solid film thickness | 2 | Supported | none | Medium |
| F-02 | Same rise for liquid films | 2 | Unsupported | Minor | High |
| F-03 | Two-fold increase | 2 | Partially Supported | Major | High |
| F-04 | CeO2-only model rejected | 2 | Supported | none | High |
| F-05 | Dielectric loss ruled out | 2 | Partially Supported | Major | Medium |
| F-06 | Conductor-limited YBCO | 1 | Supported | none | Medium |
| F-07 | Films that lower loss | 1 | Supported | none | High |
| G-01 | Hermetic packaging suits such studies | 1 | Supported | none | High |
| G-02 | Not ideal for controlled solid films | 1 | Supported | none | Medium |
| G-03 | Quench condensation controls thickness better | 2 | Partially Supported | Minor | Medium |
| G-04 | Thermal links as cause | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Duthaluru et al., Real-time monitoring of growth of neon film for electron-on-neon qubits, Phys. Rev. Applied 25, 044065 (2026) | full text | confirmed |
| C-002 | C. R. H. McRae et al., Materials loss measurements using superconducting microwave resonators, Rev. Sci. Instrum. 91, 091101 (2020) | full text | confirmed |
| C-003 | C. Wang et al., Surface participation and dielectric loss in superconducting qubits, Appl. Phys. Lett. 107, 162601 (2015) | full text | confirmed |
| C-004 | G. Koolstra et al., Strong coupling of a microwave photon to an electron on helium, Nature Physics 22, 1293 (2026) | full text | confirmed |
| C-005 | X. Zhou et al., Electron charge qubit with 0.1 millisecond coherence time, Nature Physics 20, 116 (2024) | full text | confirmed |
| C-006 | A. N. Kanagin et al., Impurities in cryogenic solids: a new platform for hybrid quantum systems (2025) | full text | confirmed |
| C-007 | A. D. Migone et al., Triple-point wetting of neon films, Phys. Rev. B 34, 6322 (1986) | abstract | confirmed |
| C-008 | X. Zhou et al., Single electrons on solid neon as a solid-state qubit platform, Nature 605, 46 (2022) | full text | confirmed |
| C-009 | X. Li et al., Solid neon as a noise-resilient host for electron qubits above 100 mK, Nature Electronics 9, 621 (2026) | full text | confirmed |
| C-010 | K. Zheng, X. Song, K. W. Murch, Surface-Morphology-Assisted Trapping of Strongly Coupled Electron-on-Neon Charge States, Phys. Rev. Lett. 135, 080601 (2025) | full text | confirmed |
| C-011 | G. Yang et al., Coupling an Ensemble of Electrons on Superfluid Helium to a Superconducting Circuit, Phys. Rev. X 6, 011031 (2016) | full text | confirmed |
| C-012 | Z. Velluire-Pellat et al., Hybrid quantum systems with high-Tc superconducting resonators, Sci. Rep. 13, 14366 (2023) | full text | confirmed |
| C-013 | F. Gao et al., Microwave surface impedance at 10 GHz and quasiparticle scattering in YBa2Cu3O7 films, Appl. Phys. Lett. 63, 2274 (1993) | abstract | confirmed |
| C-014 | F. Valenti et al., Hydrogen crystals reduce dissipation in superconducting resonators, Phys. Rev. B 109, 054503 (2024) | full text | confirmed |
| C-015 | K. Matkovic et al., Characterizing Neon Thin Film Growth with an NbTiN Superconducting Resonator Array (2025) | full text | confirmed |
| C-016 | T. T. T. Nguyen et al., Spontaneously oscillating menisci: Maximizing evaporative heat transfer by inducing condensation, Int. J. Therm. Sci. 128, 137 (2018) | metadata | unverified |
| C-017 | M. W. Cole and M. H. Cohen, Image-Potential-Induced Surface Bands in Insulators, Phys. Rev. Lett. 23, 1238 (1969) | abstract | unverified |

## Appendix C: Limits of this review

- No raw data; values were read from rendered figures.
- [8], [13], [18] abstract only; [16] bibliographic record only; [12] (thesis: cell, manifold, stripline formulas) not opened.
- Most sources were read as arXiv preprints; published versions were not opened.
- The neon surface tension used in the Topic 3 estimate is recalled and unverified; no verdict rests on it.
- The simulations were not reproduced, since the gap widths are not given.
