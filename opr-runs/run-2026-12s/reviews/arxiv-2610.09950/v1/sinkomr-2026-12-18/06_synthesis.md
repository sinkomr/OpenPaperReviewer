# Review of "Programmable Asymmetric Spin-Orbit Torque Switching for Spin Logic"

| | |
|---|---|
| Paper | arXiv:2610.09950, version v1 |
| Notices on the paper | none found on the arXiv listing; the journal version (Phys. Rev. Applied 26, 044015) has no update relation in Crossref; the published version was not opened |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports, for one Fe(5 nm)/Mn2CoAl(3 nm)/Pt(3 nm) stack on GaAs, field-free pulsed-current switching of the Hall resistance in which the critical currents for the two current polarities differ, and in which the switching polarity and the bias direction depend on which of four in-plane directions the Fe layer was preset along. It attributes the asymmetry to an effective in-plane field Hy set by the Fe layer, supports this with a mirror-symmetry argument, a field-compensation measurement and a macrospin model, and uses the four configurations to obtain AND, OR, NAND, NOR, TRUE and FALSE outputs (and NOT from NAND) on one Hall bar. The observations hold: the loops and pulse trains show the four switching types, the sign pattern follows the stated rule, and the truth tables follow from the switching types. The symmetry argument is correct, and an external y-field of 10 to 15 Oe removes the offset. What does not hold as written is the role of the simulation and the larger claims. The macrospin model uses 500 Oe against the paper's own estimate of about 10 Oe, and current densities of 10^8 A/cm² against 4×10^6 A/cm² measured; the claims to have clarified the origin of asymmetric switching in general and to have shown a pathway toward efficient computing-in-memory are not supported by data. The single most important reason is that the quantitative link between the measured effective field and the observed asymmetry rests on experiment alone, while the model offered for it is not tied to the measured parameters.

**In plain language.** The authors built a thin magnetic stack in which a current pulse flips a tiny magnet, and in which flipping it up needs a different current than flipping it down. They can change that difference by pointing a second, nearby magnet in four directions, and they use this to make a single device behave as several different logic gates. The experiments appear sound, and the picture of a small sideways magnetic field from the second magnet fits the data. A computer model they show to back this up uses a field and a current that are far larger than what they measured. Their statements that the device points to energy-efficient computing are not backed by any numbers, and the pulses they use are large (about 20 to 40 microjoules each).

## 2. What the paper establishes

- **The switching behaviour (B-01, B-02, B-04, B-05, B-06).** On one Hall bar at zero applied field, current pulses of 30 to 40 mA change Rxy by 10 to 20 mΩ with thresholds that differ for the two polarities. Four Fe presets along the ⟨100⟩ axes give four loop types whose polarity and bias follow the rule stated on p. 7, in loops (Fig. 2e) and in repeated pulse trains (Fig. 2f, S7). The pattern is a four-way sign table, which an accidental domain state would not produce.
- **The symmetry argument (C-02).** An axial field Hy in the film plane reverses under the yz mirror while Hx does not, which is the stated condition for polarity-dependent thresholds; it is derived correctly.
- **An effective y-field controls the offset (C-01, C-03, C-06 in their narrowed form).** The loop offset follows the sign of the y-component of Fe, and an external field of 10 to 15 Oe along y cancels it (Fig. S6; centre +12 mA at 0 Oe, −5 mA at +15 Oe).
- **Heating is not the source of polarity asymmetry (C-05).** The resistance rises by 12% at 40 mA, symmetrically in the current (Fig. S5), and a symmetric rise cannot produce polarity-dependent thresholds.
- **The logic tables (E-01, E-03, E-05, F-03, F-06).** The 32 entries of Fig. 5(a) follow from the four switching types and the stated amplitudes; the four gates AND, OR, NAND and NOR, and the constants TRUE and FALSE, are measured twice each on one device with a reset and a summed-current input, and the paper states these conditions. The same architecture has been shown with an applied field in [39] (full text read), so the new element is the field-free operation after a preset.
- **Methods done well.** The pulse-train test of the polarity asymmetry (a repeated sequence of defined pulses, not only loop sweeps), the 5 s delay before readout (which keeps thermal voltages out of the reading), the use of both symmetric and asymmetric pulse pairs, and the direct field-compensation test of S6.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The macrospin model is not tied to the measured parameters, and "clarifying the origin" generalizes beyond the evidence (C-01, D-01, F-05; D-02 is Minor, see Section 4)

The claim that "combined experiments and macrospin simulations reveal" the Hy origin (C-01) and that the results "clarify the physical origin of asymmetric magnetization switching" (F-05) rest on three legs: symmetry, the S6 compensation test and Figs. 3 and 4. The first two stand (Section 2). The third does not carry weight.

- **Inputs.** The model uses Heff = (±500, ±500, 0) Oe "to simulate the effective field from the Fe layer" (p. 8-9, D-01), while the paper's own estimate is Hy ≈ 10 Oe (p. 8; S6, C-06): a factor of 50. The model's current densities are 1.2 to 3.5×10^8 A/cm² (Fig. 4), against 3.1 to 4.1×10^6 A/cm² measured: a factor of 35 to 85 (D-02).
- **Sensitivity.** From S6 the loop centre moves by about 1.1 mA per Oe, about 4% of the mean threshold per Oe; the model at 500 Oe and λ = 0.3 gives a centre shift of 33% of the mean for 500 Oe, 0.065% per Oe. The real device is about 60 times more sensitive to a y-field than the macrospin, consistent with the factor of 50 in field. (This compares the model's average slope over 0 to 500 Oe, assuming the offset is linear in Hy, with the measured slope; the model was not run at 10 Oe, and the ratio is about 40 at λ = 0 and over 300 at λ = 0.4.) A macrospin with Hk = 4 kOe has a threshold that depends roughly linearly on an in-plane field applied along the current (Lee et al., C-006; the abstract does not treat a transverse field), so by analogy 10 Oe would give a very small effect; the measured sensitivity then points to a reversal that is not coherent, which is an inference and not shown. This fits the gradual transitions (10 to 20 mA) and the small switched fraction (about 1.2% of the saturated AHE).
- **λ.** The modelled asymmetry depends strongly on the field-like to damping-like ratio, and falls to 0.05 at λ = 0.5 and is zero within the reading error from λ = 0.7 (Fig. 4f, C-01); λ is not measured for this stack.
- **A further mismatch.** At 400 Oe along the current the measured switching disappears (Fig. S4a,c), while the model at Hx = 500 Oe switches fully (Fig. 4e).
- **Generality and source.** The paper's evidence is for one stack. The microscopic source of the field is not identified (C-04), and the one named alternative, a DMI-type field, is dismissed in one sentence with no test (C-08), while [39] reports closely similar behaviour with a DMI-based origin.

What stands: in this stack the asymmetry behaves as an effective y-field of order 10 Oe set by the Fe magnetization. What would resolve it: a simulation (or a domain-wall model) at the measured field with measured Hk, Ms and λ, and a measurement that separates candidate coupling mechanisms (Section 8).

#### I-2: Conclusions about efficient computing-in-memory outrun the evidence (F-07)

The Conclusions say the results "establish that spintronic devices enable reconfigurable logic at the device level, offering a viable pathway toward efficient spin-based CIM". The paper reports no energy, speed, endurance, error rate or scaling. From its own numbers (Fig. S5), a 50 μs pulse at 30 to 40 mA through 473 to 496 Ω dissipates about 20 to 40 μJ (F-07, calculation shown there). Each evaluation needs a reset pulse. The two inputs reach the device as one summed pulse, readout is 5 s after the pulse, the output is a resistance that cannot drive another gate, and the Fe preset needs a 500 Oe external field (acknowledged on p. 15). The Discussion (p. 14-15) words the same idea more carefully ("could enable", "highlighting the potential of this structure for CIM"), so the overstatement is in the Conclusions sentence, which drops those hedges. The demonstration is of one device, with the logic architecture already shown in [39]. What would resolve it: energy per operation, an endurance run with error counts, a second device, and one gate driving another.

## 4. Minor and cosmetic points

- D-02: the macrospin model reproduces the sign pattern and bias direction of the four loop types, which is the scope the paper gives the claim on p. 10, and at λ = 0.3 its relative asymmetry (0.33) is near the measured one (about 0.3); the current scale (35 to 85 times) and the field (50 times) are not the measured ones, which is the substance of I-1.
- A-02: the whole-stack loops (Fig. 1b,c) are dominated by Fe and do not give the MCA anisotropy field or Ms; the remanent M/Ms of about 0.12 shows weak PMA at zero field.
- A-03: the uncertainties on HKU and HK4 are 3.97% and 4.00% of the values; the basis is not stated. SI Eq. (4) (sin² and sin⁴) is not the usual cubic form that goes with Eq. (3). The text says the raw PHE signal has fourfold symmetry; Fig. 1(d) upper shows a 180° period (the fourfold term is in the derived HK(φH)).
- A-04: the fit parameters of S3 (φku = 2.16°) and the polar plot do not rank [100] above [010].
- A-05, F-02: references [43], [37] and [38] could not be read in this run; the title of [43] names magnetoelastic interactions where the text says surface reconstruction.
- B-03: the loops show small-threshold transitions near 15 to 25 mA, not "about ±30 mA", and p. 12 says ±30 mA is above the small threshold. No Hall-bar width or thickness is given; the implied cross-section is 0.97 μm².
- B-07: "reliability and reproducibility" rests on 4 to 6 cycles per condition on one device.
- B-08, B-09: the Fe planar Hall signal (±28 mΩ) is of the same order as the switching signal (16 mΩ peak to peak) and the statement that pulses do not change Fe has no data. The switched fraction is not stated.
- C-04: "the coupling field" is named, not measured; other Fe-state-dependent mechanisms (spin currents with a z polarization, which the paper lists as a route on p. 3, or dipolar fields) are not excluded.
- C-06: the offset does not "disappear at +10 Oe" in Fig. S6; the loop at +10 Oe is still asymmetric (centre +6 mA) and the zero crossing is near +12 to +14 Oe; the loop height collapses at negative fields. No uncertainty.
- C-07: Fig. S4 shows the switching vanishing altogether at ±400 Oe along x, not only its asymmetry.
- E-02: NOT is read from two rows of the NAND table, not measured; the Discussion lists four gates and the Conclusions seven.
- E-04: the text swaps OR and NOR for Types II and IV; Fig. 6 labels II and III the other way round from Fig. 5 and p. 7.
- E-06, F-04: reconfiguration needs a 500 Oe preset field; [39], the nearest precedent, is not named in the contrast.
- F-01: the reduction in current density against [42] is 9.7 times (against the larger threshold) to 12.9 times (the smaller), not "more than one order" for both, and [42] gives its best value.
- The text refers to "Fig. S2c" and "Fig. 3(d)" in S3; the figures are S3(c) and S3(d). Reference [10] has no title.

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run was automated.

## 6. References

- [39] Liu et al., Nat. Commun. 15, 2978 (2024): full text of the relevant sections read. It supports the cited statement and shows the same logic architecture (summed inputs, reset, gate chosen by an in-plane field) in W/FeCoB with a DMI-based origin and 1.5 mA inputs (C-001).
- [42] Qin et al., Appl. Phys. Lett. 124, 202406 (2024): abstract only (C-002). It gives a critical current density as low as 4×10^7 A/cm² for Pt/MCA; the comparison in F-01 therefore holds at 9.7 to 12.9 times; supports in part.
- [37], [38], [43], [40], [41], [44], [30]: records match; sources not read (C-003, C-004, C-005, C-009, C-011, C-012, C-010). No negative statement rests on them.
- Works not cited that a reader would expect: Garello et al. (C-007), Avci et al. (C-008), Lee et al. (C-006), all read at abstract level. Lee et al. is used only for the scaling of the threshold with an in-plane field along the current (its abstract does not treat a transverse field), as a supporting analogy.

## 7. Methods

Growth and RHEED are adequate for the stated claim; there is no ex-situ structural data. The anisotropy analysis of Fe is standard but the MCA layer is not characterized separately. Pulse trains and loops are well designed; the signal is small and its decomposition into AHE and planar Hall terms is not shown. The current density has no stated geometry. The simulation is not at the measured scale. The logic demonstration follows from the switching types but is shown twice per gate on one device, with labels that are inconsistent between Figs. 5 and 6. There is no data or code statement. All 29 checklist items are answered in `05_methods.md`.

## 8. What would settle the open questions

1. A macrospin or domain-wall simulation run at the measured Hy, with measured Hk, Ms and λ (harmonic-Hall measurement). This is the smallest set that resolves I-1 with item 3.
2. The switched fraction of the AHE and an AHE/PHE separation (field sweep after pulses; Rxy with the Fe preset along the current direction).
3. A spacer or Fe-free control and a measurement of the Fe–MCA coupling and of the DMI field, to identify the source of the field.
4. For the logic: repeated runs with error counts, a measured NOT, corrected labels, one gate driving another, energy per operation. This resolves I-2.
5. A second device, with threshold statistics and a stated Hall-bar geometry.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: field-free SOT-induced asymmetric switching with different critical currents for opposite polarities | established |
| B-04: polarity and bias direction tuned by the IMA-layer magnetization | established |
| C-01: the asymmetry originates from the transverse effective field Hy (symmetry plus macrospin) | established in part |
| E-01: a reconfigurable spin logic operation within a single Hall-bar device | established |
| F-05: clarifies the physical origin of asymmetric magnetization switching | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystalline quality from RHEED | 1 | Supported |  | Medium |
| A-02 | Layer anisotropies | 1 | Partially Supported | Minor | Medium |
| A-03 | Anisotropy fields of Fe | 1 | Supported |  | Medium |
| A-04 | Easy-axis ordering | 1 | Unsupported | Minor | Low |
| A-05 | Origin of the uniaxial anisotropy | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Field-free asymmetric SOT switching | 2 | Supported |  | Medium |
| B-02 | Deterministic switching for four Fe states | 2 | Supported |  | Medium |
| B-03 | Threshold values and current densities | 1 | Partially Supported | Minor | Medium |
| B-04 | Tuning polarity and bias with the Fe state | 2 | Supported |  | Medium |
| B-05 | Loop shifts with a small applied field | 1 | Supported |  | Medium |
| B-06 | Pulse-train switching on Type I | 1 | Supported |  | Medium |
| B-07 | Reliability and reproducibility | 1 | Partially Supported | Minor | Medium |
| B-08 | Rxy as the MCA magnetization | 1 | Partially Supported | Minor | Medium |
| B-09 | No change of the Fe layer by pulses | 1 | Unsupported | Minor | Medium |
| C-01 | The asymmetry originates from Hy | 2 | Partially Supported | Major | Medium |
| C-02 | Symmetry argument | 1 | Supported |  | High |
| C-03 | Hx sets polarity, Hy sets bias | 2 | Supported |  | Medium |
| C-04 | Field-free switching from the Fe/MCA coupling field | 2 | Partially Supported | Minor | Medium |
| C-05 | Joule heating | 2 | Supported |  | Medium |
| C-06 | Hy of about 10 Oe | 2 | Partially Supported | Minor | Medium |
| C-07 | Large fields along x | 1 | Unsupported | Minor | Medium |
| C-08 | DMI-type mechanisms | 2 | Unsupported | Minor | Medium |
| D-01 | The 500 Oe input as the Fe effective field | 1 | Contradicted | Major | Medium |
| D-02 | The model reproduces the observed asymmetry | 2 | Partially Supported | Minor | Medium |
| D-03 | Hy and not HFL generates the bias in the model | 2 | Supported |  | Medium |
| D-04 | FL torque and the two thresholds | 1 | Supported |  | High |
| E-01 | Reconfigurable logic in a single Hall bar | 2 | Supported |  | Medium |
| E-02 | Seven operations | 1 | Partially Supported | Minor | Medium |
| E-03 | Operating window of scheme 1 | 1 | Supported |  | Medium |
| E-04 | Gate labels for Types II to IV in scheme 2 | 1 | Contradicted | Minor | High |
| E-05 | Origin of the gate set | 2 | Supported |  | Medium |
| E-06 | Reconfiguration by the Fe preset as the key advantage | 2 | Partially Supported | Minor | Medium |
| F-01 | Critical current density against the GaAs/MCA/Pt structure | 2 | Partially Supported | Minor | Medium |
| F-02 | Earlier work on IMA-layer-induced asymmetric switching | 1 | Cannot Evaluate | Minor | Low |
| F-03 | Logic from asymmetric switching | 1 | Supported |  | Medium |
| F-04 | Contrast with earlier field-free schemes | 2 | Partially Supported | Minor | Medium |
| F-05 | Clarifying the physical origin | 2 | Partially Supported | Major | Medium |
| F-06 | An approach for reconfigurable spin logic | 2 | Supported |  | Medium |
| F-07 | Pathway toward efficient spin-based CIM | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu, Liu, Xing, Zhu, Nat. Commun. 15, 2978 (2024) [39] | full_text | confirmed |
| C-002 | Qin et al., Appl. Phys. Lett. 124, 202406 (2024) [42] | abstract | confirmed |
| C-003 | Fan et al., Phys. Rev. Applied 11, 034018 (2019) [38] | metadata | unverified |
| C-004 | Han, Cheng, Wei, Zhao, Phys. Rev. B 111, 214408 (2025) [37] | metadata | unverified |
| C-005 | Bayreuther et al., Phys. Rev. B 86, 054418 (2012) [43] | metadata | unverified |
| C-006 | Lee, Lee, Min, Lee, Appl. Phys. Lett. 102, 112410 (2013) | abstract | corrected |
| C-007 | Garello et al., Nat. Nanotechnol. 8, 587 (2013) | abstract | confirmed |
| C-008 | Avci et al., Phys. Rev. B 90, 224427 (2014) | abstract | confirmed |
| C-009 | Huang et al., Adv. Funct. Mater. 34, 2308219 (2024) [40] | metadata | unverified |
| C-010 | Liu et al., Phys. Rev. Lett. 109, 096602 (2012) [30] | metadata | unverified |
| C-011 | Shu et al., Phys. Rev. Applied 17, 024031 (2022) [44] | metadata | unverified |
| C-012 | Yu et al., Chin. Phys. Lett. 36, 067502 (2019) [41] | metadata | unverified |

## Appendix C: Limits of this review

- Sources [37], [38], [40], [41], [43], [44] and [30] were checked at record level only; their text was not read (paywalls or no abstract in the registry). F-02 and A-05 are Cannot Evaluate for that reason.
- [42] was read at abstract level only; whether its conditions match those here is unknown.
- The published journal version was not opened; this review is of arXiv v1.
- Values from the figures are read from 300 to 500 dpi crops with the stated reading uncertainty; the raw data are not available.
- No data or code were available to rerun the analysis or simulation. The macrospin model was not rerun.
- Recalled background values (the demagnetizing field of Fe, typical switching energies) are marked as recalled and carry no verdict.
