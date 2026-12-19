# Review of "Thermalization-Controlled Superconducting Diode-Like Transport in Disordered Molybdenum and NbN Thin Films"

| | |
|---|---|
| Paper | arXiv:2610.39523, v1 (29 Oct 2026) |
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

The paper reports that a sputtered 128 nm Mo film (Tc ≈ 5.8 K) and a 100 nm NbN film show hysteretic, "diode-like" current-voltage curves in a closed-cycle refrigerator (CCR). The same films look much more symmetric in a 14 T helium-vapour cryostat. The authors attribute the "asymmetry" to Joule heating and poor thermalization rather than to an intrinsic superconducting diode effect (SDE). The observations hold: strong hysteresis in the CCR (B-01), and much smaller hysteresis in the 14 T system (C-01). The general claim that self-heating produces such hysteresis agrees with established work (E-03; [C-006]). The central problem is what is being compared. The paper's parameter η (Eq. 1) contrasts the switching current with the return current of a single sweep. It is a measure of hysteresis, not of the polarity nonreciprocity that defines the SDE (C-03; [C-004]). Read in the standard way, every CCR data set is polarity-symmetric within the 1 mA step (B-03, B-05, D-02), so there was no diode-like asymmetry for thermalization to suppress. Second, the comparison of the two cryostats is confounded. In the 14 T system the Mo switching current is about three times lower and the resistive-branch resistance about a third of the CCR value, and the NbN comparison uses a different temperature and a single sweep. That improved thermalization caused the change is therefore not shown (C-02, D-03).

**In plain language.** The films stay superconducting to a higher current when the current is ramped up than when it is ramped back down, as heated superconducting films usually do. The paper calls this a "diode-like" effect. But a diode would conduct differently for positive and negative current, and these films do not. The authors show the hysteresis is smaller in a second cryostat and credit that cryostat's better cooling. The second set of measurements also differs in other ways that could explain the change.

## 2. What the paper establishes

- **The Mo film superconducts near 5.8 K**, far above bulk Mo, with zero four-probe resistance below about 5 K (A-01). The SEM thickness of ≈ 128 nm (A-07) and granular, continuous morphology (A-06) are shown.
- **Strong, reproducible-looking switching/retrapping hysteresis in the CCR** for Mo at 4–4.5 K (switching ≈ 12.5–17 mA, return ≈ 2–3 mA) and NbN at 10 K (B-01; Fig. 4(c)). The hysteresis narrows as a magnetic field lowers the switching current (B-04, Fig. 1(c)).
- **Much reduced hysteresis for the same Mo film in the 14 T system** (C-01). The η values the paper quotes (0.71 → 0.16; NbN CCR 0.84) are reproducible from the plots as values of its hysteresis parameter (C-04, C-05).
- **Heating lowers the return current.** This is the standard self-heating account [C-005, C-006], and the data are consistent with it (E-03). E-01 and E-04 stand in this narrower form.
- **The methodological caution in the abstract is sound** (F-03): thermal switching and hysteresis must be separated from intrinsic nonreciprocity. The paper's own data illustrate why.
- Good design elements: the same physical films were measured in both cryostats. The paper states the simulation's limitations openly (§3.2.5), and the p. 8 argument that P = I²R cannot itself be polarity-dependent is correct.

## 3. Main problems

### 3.1 Critical

**The improved-thermalization explanation of the difference between the cryostats is not shown (C-02; also E-05, E-09).** The title and abstract rest on the 14 T system giving the film better thermalization, but no measurement shows it. There is no sample thermometry, no sweep-rate or pulse dependence, and no bath-temperature series (Topics 2–3). The data contain changes that would reduce hysteresis by themselves. In Fig. 4(b) the Mo switching current is ≈ 4.5 mA, against ≈ 12.5 mA in the CCR at the same nominal 4.5 K. Better cooling should raise, not lower, a heating-limited switching current. The resistive branch is ≈ 2.8 Ω, against the ≈ 7.5 Ω normal-state resistance seen in the CCR and in R(T). The dissipation at switching is therefore ≈ 20 times smaller (≈ 0.06 vs ≈ 1.2 mW), and the hotspot picture predicts smaller hysteresis on that ground alone [C-006]. A higher true sample temperature, a change in the film between runs, different contacts or a remanent magnet field are all left open. *Would resolve it:* I-V in both systems at several bath temperatures and sweep rates, compared at equal switching current, with R(T) re-measured on the same contacts in the 14 T system.

### 3.2 Major

**The "current-direction asymmetry" is hysteresis, not nonreciprocity (B-02, B-03, C-03, C-06, D-02, D-04, F-02).** Eq. 1 uses IC+ (superconducting → normal) and IC− (normal → superconducting) from one sweep (p. 8). The standard diode efficiency compares the critical currents in the two directions [C-004], and return currents are treated separately as heating-limited [C-005]. Taken over both sweeps, the switching currents in Fig. 1(b)/4(a) are ≈ +12.5 and ≈ −12.5 to −13 mA, in Fig. 1(c) ≈ ±17 mA at 0 T to ≈ ±13 mA at 0.5 T, and in Fig. 4(c) ≈ ±12 mA. All are symmetric within the 1 mA step, as are the return currents. Hence the claim that "the switching currents differ between the two current polarities" is contradicted by the paper's own figures (B-03; also B-05 for the field series). The paper's conclusion that heating can produce "apparent diode-like" transport is thus true only in the sense that a hysteresis loop can be mislabelled as one (F-02). The data show no heating-induced Ic+ ≠ abs(Ic−). *Would resolve it:* Ic+ and abs(Ic−) from repeated zero-start sweeps in each condition and at ±B.

**The NbN comparison is not like-for-like (D-03, D-04, D-05).** The CCR data are at 10 K over ±20 mA with both sweeps; the 14 T data are at 12 K over ±4 mA with only the forward sweep plotted. "No appreciable hysteresis" cannot be read from a single sweep. η = 0 cannot be computed from a curve with no switching. The NbN Tc and characterisation are not given (D-01). *Would resolve it:* NbN in both systems at the same temperature and current range, both sweeps.

**The electrothermal account is established only in its generic form (E-01, E-04, F-01, F-04).** That the hysteresis is self-heating hysteresis is plausible and consistent with established work [C-006, C-005]. The specific roles of "finite thermal relaxation" and of each cryostat's thermal boundary conditions are not tested: sweep timing is never given and no rate dependence is shown (Topic 5).

## 4. Minor and cosmetic points

- A-04: the text says the prominent XRD peaks are Mo, but Fig. 3(a) marks the two strongest with the MoO₂ symbol. The X-ray wavelength and reference patterns are not given (A-03).
- A-05: the MoO₃ Raman assignment rests on one weak, broad feature on a steep background. The single cited source concerns MoO₂ SERS substrates (ref_31).
- A-08: the weak-link picture is unsupported, as the paper concedes. MoO₂ is metallic [C-009], so a MoO₂-rich matrix would not be "insulating" as Fig. 2(a) labels it.
- A-02: Tc enhancement attributed to disorder and strain without measurement; which phase superconducts is open.
- B-06: hysteresis does not by itself indicate weak links [C-006].
- E-06, E-07: the cryocooler capacities (1–1.5 W and 0.2–0.5 W at 4.2 K) are unsourced; the RDK-101D is named as an Oxford Instruments model. A web search suggested a much lower figure for this cold head, but that source could not be opened (C-010, unverified).
- E-10: the simulation uses room-temperature constants, no Joule source and minute time scales. It does not "reproduce" anything measured.
- Fig. 1(b) and Fig. 4(a) appear to be the same data, and Fig. 2(b) replots one branch; this is not stated. Fig. 1(c) spans ±25 mA although §2 gives a ±20 mA sweep.
- "Critical current JC" and "Jsw" are current densities, but no sample geometry is given (B-04).
- Citation problems: "In 2007, Hu et al. … [15]" should be [27]; "observed in 2009 … [16]" is a 2010 paper; [6] (optical magneto-chiral dichroism) is cited for superconducting magneto-chiral anisotropy; [4, 5] are cited for p-n junctions; [13] is cited for fluctuation-regime nonreciprocity; [2] and [7] lack years; the [20] page range is garbled.
- Relevant uncited work: Skocpol, Beasley & Tinkham 1974 on hotspot hysteresis [C-006]; Hou et al. 2023 on diode effects in plain films and the separation of Ic from heating-limited return currents [C-005].
- No text addressed to reviewers or AI systems was found in the paper.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [32] Gurevich & Mints and [33] Viña et al. (abstracts) support the paper's use of them for heating-driven abrupt transitions and hysteresis; [33] concerns YBCO microbridges (supports in part).
- [13] Ando et al. (abstract) and [3] Nadeem et al. (full text, arXiv version) define the SDE as a difference in critical currents for opposite directions, the standard the paper's Eq. 1 does not follow.
- [31] Wu et al.: could not access the full text; the abstract concerns MoO₂ SERS substrates, not MoO₃ Raman bands.
- [34] Xie: correctly identifies Energy2D, an educational tool.
- Uncited Skocpol et al. (abstract) and Hou et al. (full text) support this review's reading of the hysteresis.
- Records: 35 of 37 references match as cited; [2] and [7] omit the year. [23] and [25] carry corrections that do not bear on any claim assessed.

## 7. Methods

1. What the I-V comparison measures: gap. η measures hysteresis width; the data are polarity-symmetric.
2. Comparison of the cryostats: gap. Ic and R differ between set-ups; NbN temperature and range differ. Measuring the same films in both systems is a sound design.
3. Thermometry: gap. No sample-temperature evidence in either system.
4. Characterisation: gap, of limited consequence. XRD indexing unverifiable, Raman thin, NbN uncharacterised. Tc and thickness adequate.
5. Geometry, contacts and timing: gap. No dimensions, no dwell time, 1 mA steps.
6. Simulation: gap. Qualitative only, as the paper says.
7. Replication and data: gap. One film of each material, single sweeps, no uncertainties, no data statement.

## 8. What would settle the open questions

1. **(Resolves the Critical finding.)** In both cryostats: I-V of the Mo film at several bath temperatures and at sweep rates spanning at least a decade, compared at equal switching current, with R(T) re-measured on the same contacts in the 14 T system. Better: a thermometer on the substrate.
2. **(Resolves the Critical finding, with 1.)** NbN in both systems at the same temperature and current range, both sweep directions.
3. Ic+ and abs(Ic−) from repeated zero-start sweeps (switching-current distributions) in each condition and at ±B. This decides whether any polarity asymmetry exists at all.
4. Pulsed I-V, to separate the intrinsic switching current from heating effects.
5. Sample geometry, contact layout, sweep timing and the order and interval of the measurements.
6. XRD wavelength and indexing; NbN characterisation; TEM/EDS of the Mo film.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Mo film Tc ≈ 5.8 K, above bulk | established |
| B-01: pronounced hysteresis in the CCR | established |
| B-02: pronounced current-direction asymmetry in the CCR | established in part (sweep-direction hysteresis; no polarity asymmetry) |
| C-01: substantially more symmetric response in the 14 T system | established |
| C-02: the 14 T system gives improved thermalization | not established |
| D-05: similar behaviour in NbN reference films | established in part (CCR hysteresis only) |
| E-01: environment dependence due to Joule heating and finite thermal relaxation | established in part (hysteresis is plausibly electrothermal; cause of the difference between cryostats not isolated) |
| E-04: asymmetry due to sweep history and thermal effects, not polarity-dependent heating | established in part |
| F-01: suppression under improved thermalization, with NbN, indicates electrothermal influence | established in part |
| F-02: electrothermal effects can generate apparent diode-like transport | established in part (as mislabelled hysteresis only) |
| F-03: need to distinguish thermal switching and hysteresis from intrinsic nonreciprocity | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc ≈ 5.8 K, above bulk | 1 | Supported | none | High |
| A-02 | Tc enhancement from disorder, strain | 2 | Partially Supported | Minor | Medium |
| A-03 | XRD: Mo plus Mo oxides | 1 | Partially Supported | Minor | Medium |
| A-04 | Prominent XRD peaks are Mo | 1 | Contradicted | Minor | Medium |
| A-05 | Raman 821 cm⁻¹ is MoO₃ | 1 | Unsupported | Minor | Medium |
| A-06 | Granular SEM morphology | 1 | Supported | none | Medium |
| A-07 | Thickness ≈ 128 nm | 1 | Supported | none | Medium |
| A-08 | Oxide-separated regions, weak links | 2 | Unsupported | Minor | Medium |
| B-01 | Pronounced hysteresis in CCR | 1 | Supported | none | High |
| B-02 | Pronounced current-direction asymmetry | 2 | Partially Supported | Major | High |
| B-03 | Switching currents differ between polarities | 2 | Contradicted | Major | High |
| B-04 | Jc decreases with field | 1 | Supported | none | High |
| B-05 | Field-dependent nonreciprocal response | 2 | Contradicted | Minor | High |
| B-06 | Indicates weak or inhomogeneous regions | 2 | Unsupported | Minor | Medium |
| C-01 | More symmetric in 14 T system | 2 | Supported | none | High |
| C-02 | 14 T system gives more efficient cooling | 2 | Unsupported | Critical | Medium |
| C-03 | η quantifies the diode-like shift | 1 | Contradicted | Major | Medium |
| C-04 | Mo η 0.71 → 0.16 | 1 | Supported | none | Medium |
| C-05 | 77.5%, 4.4-fold reduction | 1 | Supported | none | High |
| C-06 | Hysteresis persists, asymmetry suppressed | 2 | Partially Supported | Minor | High |
| D-01 | NbN forms no oxide weak links | 2 | Unsupported | Minor | Medium |
| D-02 | NbN CCR hysteretic and nonreciprocal | 2 | Partially Supported | Major | High |
| D-03 | NbN 14 T symmetric, no hysteresis | 2 | Unsupported | Major | High |
| D-04 | NbN η 0.84 → 0 | 1 | Partially Supported | Major | High |
| D-05 | Similar behaviour in NbN films | 2 | Partially Supported | Major | High |
| E-01 | Attributed to Joule heating and thermal relaxation | 2 | Partially Supported | Major | Medium |
| E-02 | Heating modifies the switching condition | 2 | Partially Supported | Minor | Medium |
| E-03 | Residual heating lowers the return current | 1 | Supported | none | Medium |
| E-04 | Sweep history, not polarity-dependent heating | 2 | Partially Supported | Major | Medium |
| E-05 | Thermalization suppresses temperature excursion | 2 | Unsupported | Major | Medium |
| E-06 | RDK-101D 1–1.5 W at 4.2 K | 1 | Unsupported | Minor | Low |
| E-07 | 14 T system 0.2–0.5 W at 4.2 K | 1 | Unsupported | Minor | Low |
| E-08 | Simulation: convection speeds equilibration | 1 | Supported | none | High |
| E-09 | Consistent with thermalization observed experimentally | 2 | Unsupported | Minor | High |
| E-10 | Simulations reproduce the two configurations | 2 | Unsupported | Minor | High |
| F-01 | Indicates strong electrothermal influence | 2 | Partially Supported | Major | Medium |
| F-02 | Electrothermal effects generate apparent diode-like transport | 2 | Partially Supported | Major | High |
| F-03 | Need to distinguish thermal switching from nonreciprocity | 1 | Supported | none | Medium |
| F-04 | Establish thermalization as a critical parameter | 2 | Partially Supported | Minor | Medium |

Counts: 11 Supported, 13 Partially Supported, 11 Unsupported, 4 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gurevich & Mints, Rev. Mod. Phys. 59, 941 (1987) [32] | abstract | confirmed |
| C-002 | Viña et al., Phys. Rev. B 68, 224506 (2003) [33] | abstract | confirmed |
| C-003 | Ando et al., Nature 584, 373 (2020) [13] | abstract | confirmed |
| C-004 | Nadeem, Fuhrer, Wang, Nat. Rev. Phys. 5, 558 (2023) [3], read as arXiv:2301.13564 | full_text | confirmed |
| C-005 | Hou et al., Phys. Rev. Lett. 131, 027001 (2023), read as arXiv:2205.09276 | full_text | confirmed |
| C-006 | Skocpol, Beasley, Tinkham, J. Appl. Phys. 45, 4054 (1974) | abstract | confirmed |
| C-007 | Wu et al., Small 14, 1802276 (2018) [31] | abstract | confirmed |
| C-008 | Xie, Phys. Teach. 50, 237 (2012) [34] | abstract | confirmed |
| C-009 | Moosburger-Will et al., Phys. Rev. B 79, 115113 (2009), read as arXiv:0812.1911 | full_text | confirmed |
| C-010 | SHI Cryogenics, RDK-101D 4K cryocooler specification (manufacturer web page) | none | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; none was needed for any verdict.
- No raw data were available. All currents were read from the plotted figures, rendered at 250 dpi, with ±0.5 mA reading precision on top of the 1 mA measurement step.
- APS, AIP and Wiley full texts were not reachable from this session. [32], [33], Skocpol 1974 and [31] were read at abstract level, and Ando 2020 [13] at abstract level from the publisher page.
- The cryocooler specification (C-010) could not be opened. E-06 and E-07 rest on the absence of a source in the paper, not on that specification.
- The whole method ran in a single agent: this session had no tool for starting sub-agents, so Phase 7 was not done in a fresh context.
