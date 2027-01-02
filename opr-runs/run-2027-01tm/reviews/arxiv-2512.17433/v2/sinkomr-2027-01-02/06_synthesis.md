# Review of "Emergence of a hidden-order phase well below the charge density wave transition in a topological Weyl semimetal (TaSe4)2I"

| | |
|---|---|
| Paper | arXiv:2512.17433v2 (journal header: Phys. Rev. B 113, 045114) |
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

The paper reports a hidden-order phase transition near 100 K in (TaSe4)2I, inside the charge-density-wave (CDW) state, from resistance noise, resistivity, Seebeck coefficient, diffraction and density-functional calculations. The data show a real-looking anomaly in the transport noise near 97-100 K, seen in two crystals, and a peak in the resistance derivative at the same temperature. They do not show a phase transition or a new order. The thermopower turns over below about 95 K, but the feature at 100 K itself is only a small dip in an undocumented derivative; the low-symmetry C2 structure is put into the calculation by hand and represents the CDW distortion, no refinement shows it at any temperature, and several cited sources do not say what they are cited for. The single most important reason: nothing beyond transport noise and resistance distinguishes a transition at 100 K from a crossover or slow dynamics within the CDW phase.

**In plain language.** The material's electrical resistance becomes unusually noisy around 100 K, and this happens in two samples. The authors read this as a new state of matter. The other evidence offered for that reading is weak or does not bear on it, so the noise could have a more ordinary cause, including small temperature drifts that were not ruled out.

## 2. What the paper establishes

- A resistance-derivative peak near 99 K in the crystal measured (B-01).
- Low-frequency fluctuations larger near 100 K (C-01) and a thermopower that turns over and drops steeply below about 95 K in sample I (E-05, narrower form).
- Power-law noise spectra (C-02) whose exponent rises to about 1.4 near 100 K (C-03).
- Excess kurtosis peaking near 97 K (D-03) with non-Gaussian tails (D-01).
- The three noise features recur in a second crystal (C-05).
- The CDW transition near 260 K and the room-temperature I422 structure (A-01, A-03); linear thermo-emf response (E-01); overlapping I422 and I4 bands (F-05).
- The Seebeck setup calibration against nickel and platinum and the second-spectrum analysis with error bars are shown.

Together: a reproducible low-temperature anomaly in charge dynamics, worth following up.

## 3. Main problems

### 3.1 Critical

#### I-1: A phase transition is not demonstrated (G-01, G-06)

The evidence is transport and a thermopower turnover (I-7); the diffraction and calculations do not add to it (I-3, I-8). There is no thermodynamic signature, no diffraction signature and no order parameter. Published THz work finds a massive phason appearing below about 80 K from freeze-out of screening quasiparticles, with no further transition [C-003, C-004]; that, slow domain dynamics and temperature-drift noise are not excluded. Specific heat or thermal expansion and diffraction across 70-130 K would decide it.

#### I-2: No Fermi-surface reconstruction is shown (E-06)

No Hall or spectroscopic data address a Fermi surface, and the crystal is already gapped by the CDW at 100 K. The thermopower turnover on which the inference rests has ordinary explanations (two-carrier conduction, phonon drag).

#### I-3: The C2 structure and its gap are imposed, not found (F-02, F-03, G-07)

The text states that the Ta displacement is put in "to depict the crystal structure change due to the CDW transition". Table S1 lists "NA" for C2, F222 and I222 at every temperature, and the only refinement below 100 K is I4 with the same R1 as at 175 K. The computed 0.1 eV gap therefore belongs to a model of the CDW state, as the caption of Fig. 5 itself says ("low temperature (C2) CDW phase"). The published structural work places Ta tetramerization and monoclinic symmetry in the CDW phase [C-001, C-002].

### 3.2 Major

#### I-4: The size of the variance enhancement is inconsistent between panels (C-04)

Integrating the Fig. 2(b) spectra from 1 mHz to 1 Hz gives about 9.9e-9 at 100 K and 3.0e-9 at 115 K, a ratio of 3 to 4; Fig. 2(d) plots 2.3e-8 and 1.0e-9, a ratio near 20. Sample II shows about 9 and integrates consistently.

#### I-5: Temperature noise is not ruled out (C-06)

With the resistance slope of Fig. 1(d), ±2 mK corresponds to up to 5e-8 in (δR/R)² at 100 K, above the measured 2.3e-8 (an upper limit, since only the in-band part counts). The squared resistance slope is 6 to 16 times larger at 100 K than at 115 and 85 K, so a steady drift would itself peak there. The large steps in the 100 K trace of Fig. 2(a) argue against drift alone, but the trace amplitudes do not match the plotted variances, and no temperature spectrum was measured.

#### I-6: Non-Gaussianity is read as correlation and as a transition (D-04, D-05)

Sparse switching fluctuators or an external drive also give non-Gaussian noise, and no spatial quantity is measured.

#### I-7: The thermopower evidence is weaker than stated (E-05, E-02, E-07)

S(T) turns over near 92-96 K and drops steeply, so a narrower form of the headline stands. At 100 K itself the only feature is a dip of 2-3 µV/K² in a derivative whose method is not given. At 80 K the raw data (Fig. S4f) give about -225 µV/K while Fig. 4(a) shows about +270 µV/K, and the cited Fig. S5(a) stops near 92 K. Sample II has a maximum near 104 K but no data that show the drop below it.

#### I-8: Diffraction does not show a change at 100 K (F-01, F-06)

Fig. S1 has a single temperature below 145 K, no error bars, and changes smaller than the quoted lattice uncertainties (c does drop by 0.03 Å at 95 K); the I4 refinement is preferred already at 220 K.

#### I-9: Cited literature does not say what is attributed to it (G-02, G-03, G-04)

[55] reports a refinement at 110 K of the CDW state that sets in at 263 K, not a distortion starting below 120 K; [65] places tetramerization within the CDW phase (both read as abstracts). [15] and [64] do give a Higgs-like massive phason, but below about 0.3 T_CDW from screening, with no secondary transition (read as arXiv versions).

#### I-10: The axionic implication has no measurement behind it (G-05)

No collective mode is measured, and the assumed symmetry breaking is not shown.

## 4. Minor and cosmetic points

- A-02, A-04: priority and "little studied" statements are unsupported or too broad.
- B-02, F-07, E-03: 216 meV applies to about 190-240 K; computed gap quoted as 0.1 and ~0.2 eV; 84 meV has no stated fit.
- C-07, D-06: inferences about the order parameter and number fluctuations rest on assumptions.
- D-02: broadening does not follow from non-Gaussianity; the normalization of Fig. 3(a-c) is not stated.
- E-04: the plotted Eq. 5 curve fits, but the printed parameters give thousands of µV/K.
- F-04: no DFT settings.
- α at 85 K reads 1.10, not 1.05; ref. [39] has a placeholder "............"; the Fig. 3(d) colour bar repeats 10³; the text refers to dS/dT in Fig. S5(b), which shows S.

## 6. References

[15], [64]: support a low-temperature massive phason, not a secondary transition. [55]: contradicts the "only below 120 K" statement. [65]: does not support a distinct ground state. [35]: supports the method and the 216 meV value, does not reach 100 K. [37]: noise changes at the CDW transition of nanoribbons only. [52] could not be reached.

## 7. Methods

Noise: long records and two crystals, but no background, current-scaling or temperature-noise controls. Thermopower: calibrated setup, but no uncertainties and inconsistent low-temperature panels. Fits lack ranges; Eq. 5 is not reproducible from the printed values. Diffraction reports only R factors. DFT settings are absent. No data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-3; item 3 also bears on the Major thermopower findings):

1. Specific heat or thermal expansion across 70-130 K.
2. Temperature-dependent single-crystal diffraction with superlattice reflections and refinements (I4, C2, published CDW model) at 80 and 120 K.
3. S(T) with error bars, heating and cooling, fine steps 70-130 K, on two crystals, plus Hall effect.

Then:

4. Noise against current and with a measured temperature spectrum at 97-115 K.
5. Release of the noise time series and recomputation of Fig. 2(d).
6. THz or pump-probe tracking of the phason through 100 K.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: resistivity anomaly near 100 K | established |
| C-03: noise exponent peaks near 100 K | established |
| C-04: variance rises by an order of magnitude | established in part |
| D-03: excess kurtosis peak | established |
| D-04: correlated dynamics | established in part |
| E-05: pronounced Seebeck anomaly | established in part |
| E-06: Fermi surface reconstruction | not established |
| F-02: I422 to C2 distortion via I4 | not established |
| F-03: gap in hidden-order phase | not established |
| G-01: hidden-order phase transition | not established |
| G-06: previously unidentified correlated transition | not established |
| G-07: new gapped, symmetry-broken ground state | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CDW transition temperature | 1 | Supported | none | High |
| A-02 | Only Weyl-semimetal CDW system | 2 | Cannot Evaluate | Minor | Low |
| A-03 | Room-temperature structure | 1 | Supported | none | High |
| A-04 | Low-temperature regime little studied | 1 | Partially Supported | Minor | Medium |
| B-01 | Resistivity anomaly near 100 K | 2 | Supported | none | High |
| B-02 | Activation energy of 216 meV | 1 | Partially Supported | Minor | High |
| C-01 | Fluctuations larger near T* | 1 | Supported | none | Medium |
| C-02 | 1/f^α spectra | 1 | Supported | none | High |
| C-03 | Noise exponent peaks near 100 K | 2 | Supported | none | High |
| C-04 | Variance grows by an order of magnitude | 2 | Partially Supported | Major | Medium |
| C-05 | Reproduced in a second crystal | 2 | Supported | none | High |
| C-06 | Temperature fluctuations ruled out | 1 | Unsupported | Major | Medium |
| C-07 | Order parameter fully gapped, long-range order | 2 | Unsupported | Minor | High |
| D-01 | Non-Gaussian distribution near T* | 2 | Supported | none | Medium |
| D-02 | PDF broadening as a consequence of non-Gaussianity | 1 | Partially Supported | Minor | Medium |
| D-03 | Excess kurtosis peak | 2 | Supported | none | High |
| D-04 | Correlated fluctuations | 2 | Partially Supported | Major | Medium |
| D-05 | Direct signature of a phase transition with spatial correlation | 3 | Unsupported | Major | High |
| D-06 | Number-density fluctuations dominate | 2 | Unsupported | Minor | Medium |
| E-01 | Linear thermo-emf | 1 | Supported | none | High |
| E-02 | Seebeck data down to about 80 K | 1 | Partially Supported | Major | Medium |
| E-03 | Seebeck gap of 84 meV | 1 | Partially Supported | Minor | Medium |
| E-04 | Eq. 5 fits the whole range | 2 | Partially Supported | Minor | Medium |
| E-05 | Pronounced Seebeck anomaly near T* | 2 | Partially Supported | Major | Medium |
| E-06 | Fermi surface reconstruction | 3 | Unsupported | Critical | High |
| E-07 | Similar anomaly in sample II | 2 | Partially Supported | Major | Medium |
| F-01 | Structural anomalies near T* | 2 | Unsupported | Major | Medium |
| F-02 | I422 to C2 distortion via I4 | 3 | Unsupported | Critical | High |
| F-03 | Gap opening in the hidden-order phase | 3 | Unsupported | Critical | High |
| F-04 | Energy of the distorted cell | 1 | Cannot Evaluate | Minor | High |
| F-05 | I422 and I4 bands identical | 1 | Supported | none | Medium |
| F-06 | Se displacements point to a lattice-driven origin | 2 | Unsupported | Major | High |
| F-07 | 216 meV close to 0.1 eV | 1 | Contradicted | Minor | High |
| G-01 | A hidden-order phase transition at about 100 K | 3 | Unsupported | Critical | Medium |
| G-02 | van Smaalen: distortion only below 120 K | 2 | Contradicted | Major | Medium |
| G-03 | Favre-Nicolin corroborates a distinct ground state | 2 | Contradicted | Major | Medium |
| G-04 | Massive phason only below T* | 2 | Partially Supported | Major | High |
| G-05 | Transition stabilizes a massive phason and axionic state | 3 | Unsupported | Major | High |
| G-06 | A previously unidentified correlated phase transition | 3 | Unsupported | Critical | Medium |
| G-07 | New gapped, symmetry-broken ground state | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | van Smaalen et al. 2001 | abstract | confirmed |
| C-002 | Favre-Nicolin et al. 2001 | abstract | confirmed |
| C-003 | Kim et al. 2023 (arXiv version) | full_text | confirmed |
| C-004 | Bae et al. 2025 | full_text | confirmed |
| C-005 | Kalimuddin et al. 2024 (arXiv version) | full_text | confirmed |
| C-006 | Ghosh et al. 2023 (arXiv version) | full_text | confirmed |

## Appendix C: Limits of this review

- [55] and [65] were read only as abstracts; G-02 and G-03 rest on them, and a full text could qualify either. [15], [35], [37] were read as arXiv versions, not the published ones.
- [52] (Fizika A), the TU Dortmund copy of [65] and a Bayreuth repository record of [55] could not be reached from this session.
- The published version of the paper was not compared with v2.
- No raw data or code were available. Values from plots carry the reading uncertainties noted; the integrals under C-04 are estimates from read values.
- The text of the correction notices on [11] and [40] was not read; no finding rests on them.
- No novelty search was made.
