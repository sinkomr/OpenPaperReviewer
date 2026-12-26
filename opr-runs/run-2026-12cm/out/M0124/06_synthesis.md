# Review of "Cryogenic subthreshold spectroscopy of defect states in monolayer MoS2 transistors"

| | |
|---|---|
| Paper | arXiv:2612.29599, v1 |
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

The paper measures monolayer MoS2 back-gated transistors from 300 to 7 K and proposes converting the subthreshold swing into an energy-resolved defect spectrum with the help of a band-tail model. The measurements of swing saturation and of reproducible structure at 7 K hold. The quantitative spectroscopy does not yet: the headline trapped density of 6×10^12 cm-2 disagrees with the gate charge balance of the paper's own sweep, which gives about 0.9-1.1×10^13 cm-2 for the stated 1.2 nm gate stack. Either the density or the gate capacitance is off; only the order of magnitude is established. The assignment of the structure to defects is not separated from other causes, and the manuscript lacks its Methods section and supplement.

**In plain language.** The authors cool very thin transistors to near absolute zero and see repeatable bumps in how they switch on. They read these bumps as fingerprints of flaws in the material. The bumps are real in the data shown, but the number of flaws quoted does not add up against the voltages and insulator thickness given for the same measurement, and other explanations for the bumps were not tested.

## 2. What the paper establishes

- Working monolayer MoS2 transistors on two HfO2 local-gate stacks, with TLM separation of contact and channel resistance (A-01, A-02, B-01).
- Mobility depends more strongly on density and temperature in the 1.2 nm set than in the 2.4 nm set measured (B-02, B-05).
- Subthreshold swing saturates well above the thermal value, shown with statistics over more than five devices per stack (C-02); the thermal trap formula then gives a spurious 1/T trap density (C-04).
- At 7 K the swing of the device shown has structure that repeats over 20 sweeps and is absent at 300 K (C-05, E-05). This repeat test is a clear strength.
- Within the model: band tails extend the accessible range, cooling narrows the thermal window, localized states can produce the observed kind of structure, and the extraction formula follows from the charge balance (D-01, D-02, D-04, D-05, E-01).
- The paper states that atomic origins cannot be assigned from these data (E-07).

## 3. Main problems

No finding is Critical: each headline claim survives in a narrower form.

### 3.1 Major

#### I-1: The integrated defect density does not satisfy the paper's own charge balance (E-03)

The model's gate equation, V_G - V_FB = ψ + q(n_s + n_T)/C_ox (Fig. 4a), integrates exactly to

∫D_T^eff dE = (C_ox/q)(ΔV_G - Δψ) - Δn_s,

with C_ox/q = 1.80×10^13 cm-2 V-1 for EOT 1.2 nm. At 7 K, between the first and last matched peaks, Fig. 5b gives ΔV_G = 0.65 V and Fig. 5d an energy span of 0.144 eV: 9.2×10^12 cm-2, against 5.9×10^12 under the plotted curve. Over the whole window it is up to 1.07×10^13, against (6.5 ± 0.5)×10^12 (the label says 6×10^12). The channel density is small. At 300 K the comparison is 6-9×10^12 against 3.6×10^12.

The numbers would roughly agree for an EOT near 2 nm, or if the reference swing and the energy map used different parameters. The paper does not allow these to be told apart, and the EOT itself is not measured (I-5). So the finding is that the quoted density and the stated gate stack cannot both hold, not that a particular one is wrong. It assumes a current proportional to n_s and a fixed V_FB, as in the paper's model. The density stands as an order of magnitude (about 10^13).

**Would resolve it:** C_ox measured on this stack, E_F(I_d) and SS_ref(I_d), and the recomputed integral.

#### I-2: The energy mapping is not calibrated or checked (E-02)

V_FB, tail width, mobility and the calibration procedure are not given. At 300 K, Fermi statistics require at least 59.5 meV of Fermi-level movement per decade of current when current is proportional to mobile carriers. Five decades (1e-12 to 1e-7 A, Fig. 5c) need at least 298 meV; the 300 K spectrum spans 232 meV. p. 10 says model quantities are evaluated at each experimental current, but the lowest points may have been trimmed: from 1e-11 A the need is 238 meV, only marginally above the span. This is an indication, not proof. Relative energies within the model may still be useful; absolute positions below E_C are not established.

#### I-3: Attribution of the features to defect states is not tested (C-07)

Reproducibility excludes random noise, not fixed causes. Percolative or resonant transport through a disordered channel and contact injection can also give repeatable structure at 7 K. The wide channel (5 µm) makes single resonances or Coulomb blockade less likely but does not exclude these. The extraction turns any such structure into "defect density" by construction. A V_ds, length, four-probe or field study, or an independent D(E) method, would separate them.

#### I-4: The method is proposed but not validated (F-02)

No device with a known or changed defect density and no independent measurement (C-V, DLTS as in Zhao et al. [C-003], or C-V spectra as in Fang et al. [C-013]) is compared. Fig. 4f shows the model can fit a measurement, which is not a validation. Together with I-1 and I-2, "establish" should read "propose and illustrate".

#### I-5: The gate stack capacitance is stated, not shown (A-03)

EOT of 1.2 nm sets the scale of D_T, yet no C-V measurement or method is given and the Methods section is missing.

#### I-6: Gate screening is not shown to cause the mobility difference (B-03)

The two stacks give similar mobility at low density and differ by about 1.5 (300 K) to 2.7 (8 K) times at 1.2×10^13 cm-2, the highest density both reach. Screening by a gate 5 or 10 nm away should matter most at low density (2k_F t = 2.5 or 5 at 2×10^12 cm-2; 6 or 12 at 1.2×10^13). Film-to-film differences in impurity density or roughness are not excluded. This is an order-of-magnitude argument, not a transport calculation.

## 4. Minor and cosmetic points

- D-03: a band tail is sufficient to produce the saturation floor [C-001, C-002], as the conclusion's model-based wording says, but the fitted width is not given or measured independently, and the floor differs between stacks (about 42 and 66 mV/dec).
- C-01: "continuously improves" to 35 mV/dec is one device; 1.2 nm means are flat at 40-43 mV/dec below 70 K.
- C-03: "temperature dependence closer to the thermal limit" is marginal (slopes 0.30 and 0.14 against 0.198 mV/dec/K).
- B-04: γ is "0.43 to 0.86" in text and Fig. 2f but 0.24 to 0.83 in Fig. 2g.
- C-06: device-to-device variation rests on an unavailable supplementary figure.
- E-04: peak densities reach about 1.8×10^14, not "approach 10^14".
- E-06: candidate levels need a band offset to be placed in the window; refs 45 and 46 are one paper.
- F-01: related energy-resolved and cryogenic localized-state methods are not cited.
- F-03: ref. 30 is one noise study and cannot support "predominantly".
- Not claims: the Fig. 3d device (about 240 mV/dec at 300 K) lies far from the Fig. 3b mean for 2.4 nm (155 ± 12) without comment; the 300 K swing of the Fig. 5 device (110-130 mV/dec) is above the 1.2 nm mean (83 ± 10).
- Wording: "Defect critically limit" (abstract), "interface-tarp", "fin structure", "nd transport" (Fig. 4 caption); ref. 17 incomplete, ref. 32 garbled.

## 6. References

Twelve cited works were read: seven in full text (refs 15, 16, 17, 33, 37, 38, 41; some as preprints) and five by abstract (refs 30, 42-45). Refs 15, 16, 17, 37 and 38 support the band-tail statements, though ref. 17 reports tail widths near 100 meV and ref. 38 temperature-dependent tails. Ref. 33 supports carrier screening but not gate-distance screening. Ref. 41 places a sulfur-vacancy level at 0.23 eV, just outside the 7 K window. Refs 43-45 support the existence of HfO2 levels, not their alignment with MoS2. Ref. 42, by its abstract, assigns species from electrical data plus simulation, so it is a weak support for the sentence it follows; its full text could not be read.

## 7. Methods

Sound: repeated sweeps, multi-device SS statistics, TLM separation of contacts, a correct extraction formula. Gaps: no Methods section, supplement or data; no calibration record; no hysteresis or sweep-rate data; no control for the features; unstated band-tail width; no uncertainties on headline values.

## 8. What would settle the open questions

1. **(Resolves I-1.)** Publish C_ox (measured), V_FB, tail width, E_F(I_d), SS_ref(I_d), and show the integrated spectrum equals the gate charge balance.
2. Measure the Fig. 5 device's features against V_ds, length, temperature and magnetic field, or four-probe.
3. Compare CSS with C-V or DLTS on the same stack, including a deliberately damaged control.
4. Show the sensitivity of D_T to tail width and C_ox.
5. Replicate TLM sets per thickness and report γ fit ranges.
6. Supply Methods, Supplementary Information and raw sweeps.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: SS saturates at low temperature | established |
| C-05: reproducible cryogenic features | established |
| D-01: band tails extend the accessible range (model) | established |
| D-04: cooling narrows the thermal window | established |
| E-02: mapping onto an energy-resolved spectrum | established in part |
| C-07: distinct defect features resolved | established in part |
| E-03: N_T ≈ 6×10^12 cm-2 | established in part (order of magnitude) |
| F-02: CSS established as an approach | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Monolayer identification | 1 | Supported | none | Medium |
| A-02 | Room-temperature operation | 1 | Supported | none | High |
| A-03 | EOT of the gate stack | 1 | Cannot Evaluate | Major | Medium |
| B-01 | TLM linearity | 1 | Supported | none | Medium |
| B-02 | Mobility trends in the two device sets | 2 | Supported | none | Medium |
| B-03 | Screening explanation | 2 | Partially Supported | Major | Medium |
| B-04 | Range of the mobility exponent | 1 | Contradicted | Minor | High |
| B-05 | Trend of the exponent | 1 | Supported | none | Medium |
| C-01 | Temperature dependence of SS | 1 | Partially Supported | Minor | High |
| C-02 | SS saturation | 1 | Supported | none | High |
| C-03 | Effect of EOT on SS | 1 | Partially Supported | Minor | Medium |
| C-04 | Apparent trap density | 1 | Supported | none | High |
| C-05 | Reproducible cryogenic features | 2 | Supported | none | High |
| C-06 | Device-to-device variation | 1 | Cannot Evaluate | Minor | Medium |
| C-07 | Features attributed to defects | 2 | Partially Supported | Major | Medium |
| D-01 | Band tails extend the accessible range | 2 | Supported | none | Medium |
| D-02 | Model behaviour of tails and uniform traps | 1 | Supported | none | High |
| D-03 | Cause of the measured saturation | 2 | Partially Supported | Minor | Medium |
| D-04 | Thermal resolution | 1 | Supported | none | High |
| D-05 | Model reproduces the data | 2 | Supported | none | Medium |
| E-01 | Extraction formula | 2 | Supported | none | High |
| E-02 | Mapping onto energy | 2 | Partially Supported | Major | Medium |
| E-03 | Integrated defect density | 2 | Partially Supported | Major | Medium |
| E-04 | Peak densities | 1 | Partially Supported | Cosmetic | High |
| E-05 | 300 K versus 7 K spectra | 2 | Supported | none | High |
| E-06 | Candidate origins | 1 | Partially Supported | Minor | Medium |
| E-07 | Origins not assignable | 1 | Supported | none | High |
| F-01 | Novelty | 2 | Partially Supported | Minor | Medium |
| F-02 | Method established | 2 | Partially Supported | Major | Medium |
| F-03 | Prior cryogenic devices | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Bohuslavskyi et al., Cryogenic Subthreshold Swing Saturation in FD-SOI MOSFETs Described With Band Broadening, IEEE Electron Device Letters 40, 784 (2019) | full_text | confirmed |
| C-002 | A. Beckers, F. Jazaeri, C. Enz, Theoretical Limit of Low Temperature Subthreshold Swing in Field-Effect Transistors, IEEE Electron Device Letters 41, 276 (2020) | full_text | confirmed |
| C-003 | Y. Zhao et al., Electrical spectroscopy of defect states and their hybridization in monolayer MoS2, Nature Communications 14, 44 (2023) | full_text | confirmed |
| C-004 | L. Panarella et al., Experimental-Modeling Framework for Identifying Defects Responsible for Reliability Issues in 2D FETs, ACS Applied Materials & Interfaces 16, 62314 (2024) | abstract | confirmed |
| C-005 | Z. Yu et al., Realization of Room-Temperature Phonon-Limited Carrier Transport in Monolayer MoS2 by Dielectric and Carrier Screening, Advanced Materials 28, 547 (2016) | full_text | confirmed |
| C-006 | B. G. Shin et al., Structural-disorder-driven critical quantum fluctuation and localization in two-dimensional semiconductors, Nature Communications 14, 2283 (2023) | full_text | confirmed |
| C-007 | P. Sarangapani, J. Charles, T. Kubis, Tuning Band Tails in Mono- and Multilayered Transition-Metal Dichalcogenides, Physical Review Applied 17, 024005 (2022) | full_text | confirmed |
| C-008 | M. Kaviani, V. V. Afanas'ev, A. L. Shluger, Interactions of hydrogen with amorphous hafnium oxide, Physical Review B 95, 075117 (2017) | abstract | confirmed |
| C-009 | Z. Han et al., Band Tail States: Speed Bump or End of the Road for Two-Dimensional Semiconductors?, arXiv:2610.10953 (2026) | full_text | confirmed |
| C-010 | A. Beckers, F. Jazaeri, C. Enz, Inflection Phenomenon in Cryogenic MOSFET Behavior, arXiv:2309.13667 (2023) | full_text | confirmed |
| C-011 | M. Kaviani et al., Deep electron and hole polarons and bipolarons in amorphous oxide, Physical Review B 94, 020103 (2016) | abstract | confirmed |
| C-012 | A. Kumar, S. Mondal, K. S. R. Koteswara Rao, Probing the oxygen vacancy associated native defects in high-κ HfO2 using deep level transient spectroscopy, Journal of Applied Physics 135 (2024) | abstract | confirmed |
| C-013 | N. Fang et al., Full energy spectra of interface state densities for n- and p-type MoS2 field-effect transistors, arXiv:2006.10440 (2020) | full_text | confirmed |
| C-014 | S. Nakaharai et al., Low-frequency noise in hBN/MoS2/hBN transistor at cryogenic temperatures toward low-noise cryo-CMOS device applications, Applied Physics Letters 122 (2023) | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material (Figs. S1-S6, Note 1) or Methods section was available; no published version was found.
- No raw data. Values were read from figures; the charge-balance check depends on readings of Fig. 5b and 5d.
- Every source the review cites was opened; refs 30, 42, 43, 44, 45 were read as abstracts only; several repository copies were blocked by the network policy. Refs 15, 16, 33, 38 were read as arXiv versions.
- Background references (1-14, 18-29, 31, 32, 34-36, 39, 40) were not checked.
- The search for prior work was short and does not establish priority either way.
- The HfO2/MoS2 band offset used in E-06 was not verified from an opened source.
