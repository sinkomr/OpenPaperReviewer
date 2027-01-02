# Review of "Pulsed thermal annealing enables switching of chiral antiferromagnetic order with a sub-millitesla field in Mn3Sn"

| | |
|---|---|
| Paper | arXiv:2605.23205v1 |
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

The paper heats a bulk Mn3Sn crystal past its Néel temperature with an external heater and cools it in a small field, reading the antiferromagnetic (octupole) state through the anomalous Hall effect. The central observation is sound in form: pulses above TN followed by cooling in a sub-millitesla set field leave a state whose sign follows the field, far below the 18 mT needed to start reversal isothermally at 250 K. The quantitative and general statements go further than the data. The field at the sample was neither nulled nor measured, each condition is a single run, the "no hysteresis" statement has no two branches behind it, and the below-TN control loses its Hall signal during heating without explanation. No finding removes the central observation. The clearest problem is the conclusion that spin-torque switching in films cannot happen without heating through TN: no film or torque is measured, and a study the paper cites reports a non-thermal regime.

**In plain language.** A magnetic material whose atomic magnets nearly cancel was heated until its order disappeared and then cooled in a very weak field. The weak field did choose the final orientation. How weak the field really was, and how repeatable the result is, are not pinned down. The claim that electrical memory devices can only work this way is not supported.

## 2. What the paper establishes

- A clear isothermal Hall loop of the expected size (A-01) and a field threshold that falls from 18 mT at 250 K to about 1 mT at 420 K, with nothing left above the ordering temperature (B-02).
- A heating scheme that keeps current out of the sample and so separates heat from spin torque (A-02). This is a sound design choice.
- Annealing above TN lets fields far below the isothermal threshold orient the order (E-01), with near-full states at 0.3-0.6 mT set field for both signs, as single runs (part of C-03, C-04).
- A 409 K pulse at +0.2 mT leaves the net state positive, unlike a 438 K pulse (D-01).
- The thin-film heating formula and its 5 K example are correct (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The device conclusion goes against cited work (E-03)

The conclusion says switching in thin-film devices cannot happen without enough heating to remove the barrier. The paper measures a bulk crystal with an external heater and a magnetic field. Reference 26 (Ogawa et al.; abstract read) reports both a heat-assisted regime and "a non-thermal process that does not require the transient melting of antiferromagnetic order" [C-002]. Heat-assisted switching in other films [C-003], [C-004] supports only the narrower statement that heating through TN is one route. The Discussion (p. 4) states that narrower form conditionally ("If the temperature rise reaches TN"); the Conclusion drops the condition. Resolution: limit the statement to that regime and discuss reference 26.

### 3.2 Major

#### I-2: The 0.1 mT figure rests on an unmeasured field and single runs (C-03, C-04)

At nominal ±0.1 mT the state is 0.71 for one sign and -0.88 for the other, one point each (Fig. 2c). The field is a superconducting-magnet set value. Such magnets keep a remanent field directed opposite to the last strong field [C-005, shown for an MPMS]; with the Fig. 2a,b preparation at ∓200 mT this would add to the cooling field by an unknown amount. Fig. 2c crosses zero within about 0.02 mT of nominal zero, which argues against a large constant offset but not a history-dependent one. No repeated cycle supports "reproducible", and "full" corresponds to 0.91-0.95 at 0.3-0.6 mT. The paper establishes orientation by a sub-millitesla set field; it does not establish the value 0.1 mT at the sample or its reliability. Resolution: measured or nulled field, both histories, repeated cycles.

#### I-3: The below-TN control does not isolate crossing TN (D-02, D-03)

In Fig. 3b the Hall signal falls from 0.74 to about zero (+0.05, then -0.03) while the thermocouple reads 409 K, then returns to about 0.4. The paper's Fig. 1c shows hysteresis at 410 K, and published crystal data [C-006] suggest a signal of very roughly 0.2-0.4 should remain if the order stayed aligned (an estimate from another crystal). The final value is also what one would get if about 23% of the sample had exceeded TN and reversed: 0.74(1 - 2 × 0.23) ≈ 0.4. Only two temperatures were tried, so the threshold is somewhere between 409 and 438 K. Resolution: a peak-temperature series in 2-3 K steps, with the plateau signal explained.

#### I-4: The bulk field result is carried over to spin torque (E-02)

No torque is applied. Film studies support a heat-plus-torque route but find that it depends on an interfacial spin current and on the current fall time [C-003], which a uniform static field does not test. Resolution: state it as an expectation and cite those studies.

#### I-5: Earlier field requirements are not explained by insufficient heating (E-04)

In heat-assisted film experiments, heating past the ordering temperature without a field leaves a demagnetized state [C-003], and switching is described as needing a symmetry-breaking field collinear with the current [C-004]. The field's role there is set by symmetry. Resolution: name the experiments meant and separate the two roles.

#### I-6: The thermal model is an unvalidated upper bound (F-04)

Both formulas assume no heat leaves the active volume. For the nanopillar case the thermal diffusion length in 1 ns is about 50 nm (kappa from [C-006]), ten times the 5 nm heated depth, and all contact heat is assigned to the magnetic layer. The stated numbers also do not all follow (F-02, F-03). A calibrated Mn3Sn device model with substrate heat flow exists [C-007]. Resolution: state the validity condition τ ≪ δ²/D or solve the heat flow.

## 4. Minor and cosmetic points

- C-06: Fig. 2c has one value per field, so the stated absence of hysteresis cannot be checked; plot the ascending and descending branches. Both polarities are set against an oppositely prepared state (Fig. 2a,b), so no headline claim depends on this.
- A-03: one thermocouple does not show equilibrium or accuracy.
- B-01: 18 mT is the onset of reversal; zero crossing is near 37-40 mT and saturation near 200 mT.
- B-03: a falling threshold field is not a measurement of the energy barrier.
- C-01: the vanishing plateau signal also occurs below TN, so it does not by itself show paramagnetism.
- C-02 (cosmetic): positive cooling field gives the "-1" (octupole along -x) state; the sign statement and labels disagree.
- C-05: "∼70%" at 0.1 mT is one polarity; the other is 88%.
- C-07: no comparison of histories at one field is shown (follows C-06); the state depends on field magnitude as well as sign below 0.3 mT.
- C-08: one zero-field run; "random multidomain" is not imaged.
- E-05: earlier studies do treat heating [C-003], [C-004], [C-007].
- F-02: by the paper's formula, TN is reached in 25-35 ns at 1e7 A/cm², not more than 100 ns.
- F-03: the stated inputs give about 1700 K, not 1000 K.
- F-05: no energy comparison supports lower power.
- The data statement refers to supplementary materials that this version does not have.

## 6. References

References 12, 18, 26, 27 and 28 support the uses made of them [C-006, C-001, C-002, C-008, C-004]; 26 and 27 were read as abstracts. Reference 26 reports a result at odds with the paper's conclusion (I-1). Pal et al. [C-003] and Yoo et al. [C-007] are directly relevant and not cited.

## 7. Methods

Sound: external heating with the sample isolated from heater current; a clean AHE loop; the adiabatic assumption is stated. Gaps: no residual-field handling; no thermometry calibration or temperature series; Hall readout during heating not validated; initial states differ between Figs. 2 and 3 (0.91 against 0.74-0.78) without comment; no repeats, error bars or sample count; no deposited data.

## 8. What would settle the open questions

1. (Critical) Restrict the device conclusion, or measure pulse-length and current dependence in a film device that separates heating from torque.
2. Field measured or nulled at the sample; ±0.1 mT repeated many times after both preparation signs.
3. Peak-temperature series across TN at fixed field, with zero-field controls and raw plateau traces.
4. Both branches of Fig. 2c.
5. Corrected thermal numbers with a validity condition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: threshold field falls and vanishes at TN | established |
| C-03: switching with fields as small as 0.1 mT | established in part |
| C-04: full and reproducible switching | established in part |
| D-03: crossing TN is essential | established in part |
| E-01: thermal softening is a key step | established |
| E-02: a weak SOT-like field can set the state | established in part |
| E-03: no switching in films without heating | contradicted |
| F-04: model gives design guidance | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal quality | 1 | Supported | none | Medium |
| A-02 | Independent thermal control | 1 | Supported | none | High |
| A-03 | Thermal equilibrium | 1 | Partially Supported | Minor | Medium |
| B-01 | Threshold at 250 K | 1 | Partially Supported | Minor | High |
| B-02 | B0 falls and vanishes at TN | 1 | Supported | none | Medium |
| B-03 | Barrier interpretation | 2 | Partially Supported | Minor | Medium |
| C-01 | Suppression on the plateau | 1 | Partially Supported | Minor | Medium |
| C-02 | Sign matches the field | 1 | Contradicted | Cosmetic | High |
| C-03 | Switching at 0.1 mT | 2 | Partially Supported | Major | Medium |
| C-04 | Full and reproducible | 2 | Partially Supported | Major | High |
| C-05 | Ratios at 0.3 and 0.1 mT | 2 | Partially Supported | Minor | High |
| C-06 | No hysteresis | 2 | Unsupported | Minor | High |
| C-07 | No memory effect | 2 | Unsupported | Minor | High |
| C-08 | Zero-field state | 1 | Partially Supported | Minor | Medium |
| D-01 | Below-TN pulse does not reverse | 1 | Supported | none | High |
| D-02 | Partial thermal activation below TN | 2 | Partially Supported | Major | Medium |
| D-03 | Crossing TN is essential | 2 | Partially Supported | Major | Medium |
| E-01 | Thermal softening is a key step | 2 | Supported | none | Medium |
| E-02 | SOT-like field can set the state | 2 | Partially Supported | Major | High |
| E-03 | No switching without heating | 3 | Contradicted | Critical | Medium |
| E-04 | Reconciles earlier SOT results | 2 | Contradicted | Major | Medium |
| E-05 | Thermal softening under-discussed | 1 | Partially Supported | Minor | Medium |
| F-01 | Thin-film estimate | 1 | Supported | none | High |
| F-02 | Conditions to reach TN | 1 | Contradicted | Minor | High |
| F-03 | Nanopillar estimate | 1 | Contradicted | Minor | High |
| F-04 | Model as design guidance | 2 | Partially Supported | Major | High |
| F-05 | Lower power with SOT | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li, X. et al., Chiral domain walls of Mn3Sn and their memory, Nature Communications 10, 3021 (2019) | full_text | confirmed |
| C-002 | Ogawa, K. et al., Ultrafast time-resolved observation of non-thermal current-induced switching in an antiferromagnetic Weyl semimetal, Nature Materials 25, 434 (2026) | abstract | confirmed |
| C-003 | Pal, B. et al., Setting of the magnetic structure of chiral kagome antiferromagnets by a seeded spin-orbit torque, Science Advances 8, eabo5930 (2022) | full_text | confirmed |
| C-004 | Krishnaswamy, G. K. et al., Time-dependent multistate switching of topological antiferromagnetic order in Mn3Sn, Physical Review Applied 18, 024064 (2022) | full_text | confirmed |
| C-005 | Sawicki, M., Stefanowicz, W. and Ney, A., Sensitive SQUID magnetometry for studying nanomagnetism, Semiconductor Science and Technology 26, 064006 (2011) | full_text | confirmed |
| C-006 | Li, X. et al., Anomalous Nernst and Righi-Leduc effects in Mn3Sn: Berry curvature and entropy flow, Physical Review Letters 119, 056601 (2017) | full_text | confirmed |
| C-007 | Yoo, M.-W., Lorenz, V. O., Hoffmann, A. and Cahill, D. G., Thermal contribution to current-driven antiferromagnetic-order switching, arXiv:2405.11678 (2024) | full_text | confirmed |
| C-008 | Zhou, Z. et al., Field-free full switching of chiral antiferromagnetic order, Nature 651, 341 (2026) | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data or supplementary material; values read from figures carry the stated reading uncertainties.
- References 26 and 27 were read as abstracts only.
- The remanence source [C-005] concerns an MPMS magnet. Quantum Design's PPMS application notes could not be opened (host blocked by the network policy), so the size of the remanence in this instrument is not estimated.
- The expected plateau signal at 409 K is an estimate from a different crystal.
- References without identifiers (1, 2, 3, 5, 6, 14, 23, 24, 25) were not checked.
