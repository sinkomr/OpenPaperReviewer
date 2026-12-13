# Review of "Transport regimes in tunnel ferromagnetic Josephson junctions"

| | |
|---|---|
| Paper | arXiv:2610.20268, version v1 (14 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports temperature-dependent I–V measurements on three SIsFS Josephson junctions with a 3-nm Py layer: Al with a 30-nm interlayer (A), and Nb with 30-nm (B) and 10-nm (C) interlayers. It classifies them as tunnel-like, crossover and suppressed-s weak-link regimes, and fits the two Nb devices with a self-consistent Usadel model.

The measurements establish three qualitatively different behaviours:
- Sample A is indistinguishable from its SIS reference.
- Sample B's IcRN is 31 % lower than its reference, with a smooth tail to about 7.5 K.
- Sample C's IcRN is 20–30 times lower.

The model reproduces both Nb curves. What does not hold as written is the step from these three devices to the specific mechanisms and regime labels, and to the design guidelines. The main reason is that the model fits use sample-specific effective Py and interface parameters (heff 1.0 against 6.8 for identical Py) with no uncertainties. The other reasons:
- each regime rests on one device;
- the magnetic state of Py and Ic(H) are not reported;
- the interlayer Tc that defines the "crossover" is a literature value this review could not confirm;
- the hysteresis evidence for Sample C follows from its very small Ic.

**In plain language.** The authors made three tiny superconducting devices that each contain a thin magnetic layer and measured how much current they carry without resistance as they are warmed. The aluminium device behaves as if the magnet were not there. The thick niobium device loses about a third of its current, and the thin niobium device loses nearly all of it. The measurements are clear. The explanations rest on a theory with many adjustable knobs, fitted to one device each, so they are plausible but not yet proven. The suggested uses in memory, amplifiers and quantum circuits were not tested.

## 2. What the paper establishes

- **Sample A matches its reference.** The Al SIsFS junction cannot be distinguished from its same-wafer SIS reference in IcRN, 2Δ/e, Ir/Ic and jc (B-01, B-02; Table I, Fig. 1). This is a clean same-wafer comparison.
- **Sample B is reduced but keeps a tail.** Its IcRN of 1.1 mV at 10 mK is 31 % below the Nb reference value of 1.6 mV, and it persists smoothly up to about 7.5 K (C-01, E-04; Fig. S1).
- **Sample C is strongly suppressed.** IcRN is 20–30× lower than in B and in the reference (D-01). The supercurrent disappears above about 4.5 K while the gap voltage persists to 7.7 K with a BCS-like form (D-02, D-03). Vswitch stays below Vgap (D-04), and Ir/Ic reaches 1 near 4 K (D-05).
- **The thickness argument holds.** The interlayer ratio ds/ξs is of order one for the 10-nm layer. That is below the theoretical critical thickness (π/2)ξs ≈ 17 nm of [46], so Sample C's suppressed-s assignment holds on thickness grounds as well as from the fit (D-07, E-05; ref_46).
- **The model is standard and its curves fit.** It follows published SIsFS theory (A-04, A-05; C-001, C-002). Its curves fit both Nb data sets closely, with RMSE ≈ 1.4 % (B) and ≈ 6 % (C) of the low-T value (E-03, E-04).
- **Model limits are stated.** The paper itself says the fitted parameters are correlated effective quantities and that the π-branch result is a model prediction needing a phase-sensitive test (E-06). It gives the supplementary profiles and parameter tables needed to follow the model.
- **The data are internally consistent.** Table I is self-consistent (jc × RNA = IcRN in every row), and raw I–V curves are shown for every device.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M1. The model fits demonstrate consistency, not a test (E-01, E-02, F-02; Topic 4).**
- *What is wrong.* The two Nb devices share Tc, Tc,s, γ and ξs, but each has its own dF/ξD,F, heff, γB and ζI (Table S1). heff is 1.0 for B and 6.8 for C, for nominally identical 3-nm Py layers, and both lie far from the bare estimate hbare ≈ 92 (Suppl. V). Sample C's fit has six to eight data points.
- *What is not reported.* Parameter uncertainties, correlations, the fitting procedure, and the sensitivity to the fixed Tc,s.
- *Consequence.* "Accounts for Nb devices with different thickness" therefore means that the two curves can be reproduced when Py and interface parameters are allowed to differ. The fits do not show that the thickness difference alone produces them. Sample A is placed in the framework by argument only.
- *What would resolve it.* A refit with the Py/interface parameters shared (only ds varying), or parameter confidence regions.

**M2. The attribution of IcRN reductions to proximity pair breaking is not separated from other causes (C-02, D-01; Topics 1, 2).**
- *What is wrong.* Sample B is compared with one Nb reference that differs in barrier (RNA 3.6 against 1.0 kΩ µm²) and in area (100 against 13 µm²). No device spread is given.
- *What is missing.* No Ic(H) pattern or Py magnetic history is reported, so a flux-induced reduction of the zero-field Ic is not excluded. The rough estimate in C-02, which uses a recalled Py magnetization, puts the Py flux at up to about 15 Φ0 for full magnetization of Sample B. The "20–50" range also mixes a jc ratio of about 9 (C against B) with IcRN ratios of 22–32.
- *Consequence.* Sample C's large suppression very probably survives these effects. Sample B's 31 % is less secure.
- *What would resolve it.* Ic(H) on every device, with a matched reference.

**M3. The Sample B "crossover at T*" rests on an interlayer Tc that this review could not confirm (C-03, C-04; ref_62).**
- *What is wrong.* T* = Tc,s = 6 K is taken from [62]. Only that source's abstract could be read, and the abstract concerns vortex-lattice instability in Nb/Py bilayers and gives no Tc for an isolated 30-nm film.
- *What the data show.* Sample B's data have no feature at 6 K. The claim that correlations from SR "sustain the tail above T*" is a property of the fitted model with this input. A higher intrinsic interlayer Tc would explain the tail without the SR mechanism, and the paper does not test it.
- *What would resolve it.* A measured Tc for 30-nm and 10-nm Nb films grown in the same system, and a refit with Tc,s free.

**M4. The hysteresis and switching-voltage evidence for Sample C is not independent of its small Ic (D-06, C-05; Topic 2).**
- *What the numbers show.* Recomputed from Table I and Fig. 3(b), Sample C's Josephson energy EJ/kB is about 0.5 K at 3 K and 0.17 K at 4 K, against about 730 K for Sample B at base temperature. Any tunnel junction with EJ ≲ kBT loses resolvable hysteresis and switches to a low voltage.
- *A tension with the paper's own model.* The model treats Sample C with perturbative tunnel coupling (Eq. (8)), and [46] places the weak point of the SInFS mode at the tunnel barrier. "Departure from the tunnel-dominated regime" and "complex weak-link" are therefore labels the evidence does not discriminate (F-01).
- *What would resolve it.* Comparison at matched EJ/kBT, or RCSJ/phase-diffusion modelling.

**M5. The regime classification and the design guidelines go beyond three single devices (F-01, F-05, F-06, B-05).**
- *Regimes.* Each regime is represented by one device, and the Nb thickness dependence by two thicknesses. The three behaviours are established, but the labels "temperature-driven crossover" and "complex weak-link" are model interpretations (M3, M4).
- *Design guidelines.* No memory switching, amplifier or qubit measurement is reported. Sample B's high IcRN (≈ 1.1 mV, about 530 GHz) and Sample A's unchanged tunnel characteristics are prerequisites for these uses, not demonstrations of them.
- *Sample A's explanation.* It rests mainly on an untested Al/Py interface oxide (B-04). The thickness-enhanced gap is only about 10 % (B-03; C-004).

## 4. Minor and cosmetic points

- A-02: the Nb reference's interlayer thickness and wafer are not stated, and its RNA differs from Sample B's.
- B-06: IcRN in the Al devices is about 22 % of the Ambegaokar–Baratoff value πΔ/2e, in the reference as well. The paper speaks of an "AB dependence" without giving this ratio.
- C-05: the Vswitch deviation in Sample B is not independent of its reduced Ic.
- C-06: an "exponential decay" of IcRN for Sample B is claimed in the introduction but no exponential fit or log plot is shown.
- E-07: Fig. 3(b) shows six Sample-C points and Fig. S7 eight. ETh^eff changes by 41 % when the 10-mK point is included.
- E-05: the model's tunnel-side density of states is not compared with Sample C's measured Vgap of 1.94 mV, which implies a spectral gap of about 0.6 meV on the s side.
- F-04: the "decisive role" of interface transparency is inferred from fitted γB, not measured.
- F-07: a design boundary at ds ∼ 3ξs cannot be located from two thicknesses, and the theoretical critical thickness is about 1.6ξs.
- F-08: no Al interlayer thinner than 30 nm was measured.
- F-09: a dependence of the required thickness on the exchange field is asserted. Only Py was studied.
- F-10: "temperature stability" restates F-05.
- Reference list: [59] has garbled author names ("L. Marchegiani, G.and Amico"). [53] reads "EP EP4769240A1". [34] and [55] lack article numbers.
- Fig. 2(c): the Nb reference's 2Δ/e stays near 1.7 mV at 7.5–8 K while its IcRN is about zero at 8 K. This is not commented on.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

- [46] Bakurskiy et al. 2013 (C-001, full text): **supports** the series SIs + sFS picture, the critical thickness dsc = (π/2)ξS(T), the SIS-level IcRN maximum and the mode classification. It also places the weak point of the SInFS mode at the tunnel barrier, which bears on the "weak-link" label for Sample C.
- [45] Bakurskiy et al. 2013 (C-002, full text): **supports** the SIsFS-as-series picture with SIS-like IcRN.
- [59] Marchegiani, Amico, Catelani 2022 (C-004, full text): **supports** the thin-Al gap relation as quoted.
- [62] Caputo et al. 2017 (C-003, abstract only): **could not access** well enough to confirm the 6-K Tc of an isolated 30-nm Nb film.
- [57] Ivry et al. 2014 (C-005, full text) and [58] Townsend et al. 1972 (C-006, abstract) support Tc enhancement in thin Al films.
- [60], [61] (C-007, C-008) and [50] (C-009): bibliographic records only, unverified.
- All 23 references with identifiers matched their records (`verify_citations.py`), with no notices.

## 7. Methods

- **Device set and references (Topic 1).** The Al pair is a sound same-wafer control. The Nb reference is not matched to Sample B, and there is one device per configuration.
- **Junction characterization (Topic 2).** Ic and Ir criteria, an Ic(H) pattern and the Py magnetic state are missing.
- **Thermometry and noise (Topic 3).** Not enough detail to tell.
- **Model fitting (Topic 4).** The fits are good and their non-uniqueness is acknowledged, but there are no uncertainties, correlations or sensitivity tests.
- **Consistency (Topic 5).** Table I is self-consistent. Small inconsistencies in the Sample C data set and in the stated ratios.
- **Films and interfaces (Topic 6).** Thicknesses are nominal and interfaces uncharacterized.
- **Availability (Topic 7).** Data on request only; no code.

## 8. What would settle the open questions

1. Ic(H) Fraunhofer patterns at base temperature for all devices and references, with the Py magnetic state specified (M2, and part of M4).
2. Refits of B and C with shared Py/interface parameters, and with Tc,s free, reporting parameter confidence regions (M1, M3).
3. A measured Tc of 30-nm and 10-nm Nb films grown in the same system (M3).
4. Comparison of Ir/Ic and Vswitch at matched EJ/kBT, or RCSJ modelling with the measured R and C (M4).
5. Several devices per configuration and at least one intermediate Nb interlayer thickness (M5, F-07).
6. Characterization of the Al/Py interface, or an in situ-Py control device (B-04, B-05).

There are no Critical findings, so no minimal set is marked.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Sample A indistinguishable from SIsS reference | established |
| B-02: Py does not measurably modify transport in Sample A | established |
| B-05: Sample A result explained by thickness-enhanced gap and weak Al/Py coupling | established in part |
| C-01: Sample B IcRN 1.1 mV, ~30 % below 1.6 mV | established |
| C-02: Py causes the Sample B reduction | established in part |
| C-04: SR correlations sustain the tail above T* | established in part |
| D-01: Sample C suppressed by factors 20–50 | established in part |
| E-01: unified Usadel description connects the regimes | established in part |
| E-02: self-consistent calculation accounts for both Nb devices | established in part |
| E-05: calculation places Sample C in a strongly suppressed-s state | established |
| E-08: reduced long-junction model captures the same limit | established |
| F-01: three distinct transport regimes identified | established in part |
| F-02: IcRN(T) is a direct signature of the regimes | established in part |
| F-05: Nb with thick interlayers suits fast memory and amplifiers | established in part |
| F-06: Al junctions are natural candidates for coherent circuits | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Three sets of SIsFS junctions fabricated | 1 | Supported | none | High |
| A-02 | References on the same wafer | 1 | Partially Supported | Minor | Medium |
| A-03 | Measurement set-up | 1 | Supported | none | High |
| A-04 | Series SIs + sFS picture for ds ≫ dsc | 1 | Supported | none | High |
| A-05 | IcRN can reach SIS maximum | 1 | Supported | none | High |
| B-01 | Sample A indistinguishable from reference | 2 | Supported | none | Medium |
| B-02 | Py does not measurably modify transport | 2 | Supported | none | Medium |
| B-03 | Thin-Al gap enhancement | 1 | Supported | none | High |
| B-04 | Native AlOx at Al/Py interface | 2 | Unsupported | Minor | Medium |
| B-05 | Explanation of the Sample A result | 2 | Partially Supported | Major | Medium |
| B-06 | AB dependence in Sample A | 1 | Partially Supported | Minor | High |
| C-01 | IcRN 1.1 mV, 30 % below reference | 1 | Supported | none | High |
| C-02 | Py causes the Sample B reduction | 2 | Partially Supported | Major | Medium |
| C-03 | T* ≃ 6 K for a 30-nm Nb film | 1 | Cannot Evaluate | Major | Low |
| C-04 | SR correlations sustain the tail above T* | 2 | Partially Supported | Major | Medium |
| C-05 | Vswitch deviation as independent signature | 2 | Partially Supported | Minor | Medium |
| C-06 | Exponential decay of IcRN | 2 | Unsupported | Minor | High |
| D-01 | Suppression by factors 20–50 | 1 | Partially Supported | Major | High |
| D-02 | No Ic above 4.5 K | 1 | Supported | none | High |
| D-03 | Gap voltage BCS fit 1.94 mV, 7.70 K | 1 | Supported | none | High |
| D-04 | Vswitch below 2Δ/e | 1 | Supported | none | High |
| D-05 | Ir/Ic rises earlier in Sample C | 1 | Supported | none | High |
| D-06 | Vswitch and Ir/Ic as independent support | 2 | Unsupported | Major | Medium |
| D-07 | ds/ξs ∼ 1 in Sample C | 2 | Supported | none | Medium |
| E-01 | Unified Usadel description | 2 | Partially Supported | Major | Medium |
| E-02 | Self-consistent calc accounts for Nb devices | 2 | Partially Supported | Major | Medium |
| E-03 | Common footing for Nb devices | 2 | Supported | none | High |
| E-04 | Sample B fit reproduces scale and tail | 2 | Supported | none | High |
| E-05 | Sample C in strongly suppressed-s state | 2 | Supported | none | Medium |
| E-06 | π branch as model prediction | 2 | Supported | none | High |
| E-07 | Reduced model, ETh^eff ≃ 70 µeV | 1 | Supported | none | High |
| E-08 | Reduced model captures the same limit | 2 | Supported | none | Medium |
| F-01 | Three distinct transport regimes | 2 | Partially Supported | Major | Medium |
| F-02 | IcRN(T) as a direct signature | 2 | Partially Supported | Major | Medium |
| F-03 | Regimes previously predicted or accessed separately | 2 | Supported | none | Medium |
| F-04 | Decisive role of material, thickness, transparency | 2 | Partially Supported | Minor | Medium |
| F-05 | Nb suits fast memory and amplifiers | 2 | Partially Supported | Major | High |
| F-06 | Al suits coherent quantum circuits | 2 | Partially Supported | Major | High |
| F-07 | ds ∼ 3ξs design boundary | 2 | Partially Supported | Minor | High |
| F-08 | Al interlayer can be thinned without penalty | 2 | Unsupported | Minor | High |
| F-09 | Stronger ferromagnet needs thicker interlayer | 1 | Unsupported | Minor | Medium |
| F-10 | Practical guidance for Nb memory | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Bakurskiy et al., PRB 88, 144519 (2013) [46] | full_text | confirmed |
| C-002 | Bakurskiy et al., APL 102, 192603 (2013) [45] | full_text | confirmed |
| C-003 | Caputo et al., PRB 96, 174519 (2017) [62] | abstract | unverified |
| C-004 | Marchegiani, Amico, Catelani, PRX Quantum 3, 040338 (2022) [59] | full_text | confirmed |
| C-005 | Ivry et al., PRB 90, 214515 (2014) [57] | full_text | confirmed |
| C-006 | Townsend, Gregory, Taylor, PRB 5, 54 (1972) [58] | abstract | confirmed |
| C-007 | Hao, Moodera, Meservey, PRB 42, 8235 (1990) [60] | metadata | unverified |
| C-008 | Miao et al., Nat. Commun. 5, 3682 (2014) [61] | metadata | unverified |
| C-009 | Ambegaokar and Baratoff, PRL 10, 486 (1963) [50] | metadata | unverified |

## Appendix C: Limits of this review

- [62] could be read only as an abstract: the publisher PDF was behind a challenge page and the repository host was not reachable. The 6-K interlayer scale therefore remains unconfirmed (C-03).
- [60], [61] and [50] were checked only as bibliographic records. [39], [56], [33], [51] and other background references were not opened.
- The raw data and the fitting code are not available, so no fit was reproduced. Values read from figures are approximate.
- Estimates of the Py magnetic flux, and the remark on the coherence length of Al films, rely on recalled material constants that were not verified in this run. They are used only as orders of magnitude to motivate requests for data, not as the basis of a verdict.
- The whole review, including Phase 7, was done by a single agent; no sub-agent tool was available.
