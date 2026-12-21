# Review of "Thermalization-Controlled Superconducting Diode-Like Transport in Disordered Molybdenum and NbN Thin Films"

| | |
|---|---|
| Paper | arXiv:2610.39523, version v1 (29 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high (phases 0–6); Phase 7 verification by a separate agent, same model, reasoning effort shown by the tool as 15 |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a sputtered 128 nm Mo film (Tc ≈ 5.8 K) shows a "diode-like" current-direction asymmetry and hysteresis in a closed-cycle refrigerator (CCR), and a nearly symmetric response in a 14 T system. A 100 nm NbN film behaves similarly. The paper attributes the difference to electrothermal effects and better thermalization. What holds: the CCR I–V curves are strongly hysteretic (switching ≈ 12 mA, retrapping ≈ 2 mA), and that hysteresis is almost absent in the 14 T system. What does not hold is the central observation of a current-direction asymmetry. In every I–V loop the paper shows, the critical currents for the two polarities are equal (Mo: +12.1 and −12.2 mA; NbN: ≈ ±12 mA; Mo at 0–0.5 T: equal at every field). The asymmetry comes from Eq. 1, which compares the switching current of one sweep with the retrapping current of the same sweep, and so measures hysteresis, not polarity. The attribution of the cryostat difference to thermalization is also not shown. At the same nominal 4.5 K, the 14 T switching current is about three times lower, which better cooling cannot produce.

**In plain language.** A superconducting "diode" lets a larger supercurrent pass one way than the other. The paper says its films looked like diodes in one refrigerator and not in another, and blames heating. But the paper's own curves show the films carry the same maximum supercurrent in both directions. What differs is that a film, once driven normal, needs the current lowered much further before it becomes superconducting again (hysteresis), and the paper's formula counts that as a direction effect. The hysteresis does change between the two refrigerators, but the paper does not show that better cooling, rather than some other difference between the runs, is the reason.

## 2. What the paper establishes

- **The Mo film and its superconductivity.** The film is 128 nm thick (A-01), granular (A-07) and contains crystalline Mo oxides (A-04), and it becomes superconducting between ≈ 5.3 and 5.8 K (A-02), far above bulk Mo. Its negative dR/dT and RRR < 1 (Fig. 1a) show a strongly disordered film. The critical current falls from ≈ 17 to ≈ 12.5 mA between 0 and 0.5 T (B-05).
- **Large hysteresis in the CCR.** For Mo at 4.5 K the film switches to the full normal state at ≈ 12 mA and returns at ≈ 2 mA (B-01). A loop of the same kind appears in NbN at 10 K. With ≈ 1 mW dissipated after switching and ≈ 30 µW at retrapping, this is the familiar self-heating hysteresis (D-03, D-10; C-003, C-002).
- **The numbers follow from the paper's definitions.** η = 0.71 → 0.16 for Mo, the 77.5% reduction, and η = 0.84 in the CCR for NbN all follow from Eq. 1 and the plotted curves within the 1 mA step (C-05, C-06; C-09 for the CCR value).
- **The hysteresis depends strongly on the measurement environment.** In the 14 T system the Mo forward and backward traces almost coincide (C-02, C-03, observational part), and the NbN forward trace at 12 K is continuous (C-08).
- **The caution in the abstract is right.** Thermal switching and hysteresis must be distinguished from intrinsic nonreciprocity when identifying SDEs (F-02). The paper's own Eq. 1, which turns a reciprocal hysteresis loop into a large η, illustrates the point.
- **Methods done well.** Both sweep directions are plotted for every CCR loop, which is what lets a reader check reciprocity directly. The instruments and four-probe arrangement are standard. The paper states its own structural limits ("the GIXRD results alone do not establish the presence of Josephson weak links", p. 6) and the qualitative nature of its simulation (p. 10).

## 3. Main problems

### 3.1 Critical

#### I-1: The reported current-direction asymmetry is switching-versus-retrapping hysteresis; the I–V loops are reciprocal (B-02, B-03, C-04, F-05, B-04, C-07, D-04, D-05, F-03)

**What is wrong.** The paper defines the SDE as Ic+ ≠ Ic− (p. 2). Its own data show Ic+ = |Ic−| wherever both are plotted:

- Mo, CCR, 4.5 K (Fig. 1b, Fig. 4a): forward sweep switches at +12.1 mA, backward sweep at −12.2 mA (pixel-measured; ± 1 mA step). The standard diode efficiency is (12.1 − 12.2)/24.3 = 0.00 ± 0.06.
- Mo, CCR, 4 K, 0–0.5 T (Fig. 1c): positive and negative switching currents mirror each other at every field, falling from ≈ ±17 to ≈ ±12.5 mA. Only positive fields were used, so the field-odd test was not made (B-04).
- NbN, CCR, 10 K (Fig. 4c): switching at ≈ +12 and ≈ −12 mA (C-07).

Each loop is unchanged under (I, V) → (−I, −V). The asymmetry the paper reports comes from Eq. 1 (p. 8). There IC+ is "the switching current corresponding to the transition from the superconducting state to the normal state during a negative to positive current sweep" and IC− "the switching current corresponding to the transition from the normal state to the superconducting state". In whichever sweep it is read (≈ −2 mA forward, ≈ +2 mA backward), a normal-to-superconducting transition is the retrapping current. Eq. 1 is therefore (Isw − Ir)/(Isw + Ir), a hysteresis width. It reproduces the paper's 0.71 (Mo) and 0.84 (NbN) from Isw ≈ 12 mA and Ir ≈ 2 or 1 mA (C-04). The cited review defines the efficiency from the two critical currents and treats return currents as a separate quantity [C-001, Eq. 7]. Thin-film SDE work reads nonreciprocity from Ic± and sets aside the retrapping current, "often attributed to self-heating" [C-002].

**Consequences.** No current-direction asymmetry is established anywhere in the paper: B-02 (abstract), B-03 and F-05 (conclusion) are Contradicted. "Diode-like" in the title and in D-05 has no basis in reciprocal loops. D-04 is right that sweep history drives the quantity, because the quantity is hysteresis. F-03 holds only in the narrower form "electrothermal hysteresis, quantified with Eq. 1, mimics a diode figure of merit".

**What would resolve it.** Report Ic+ and |Ic−| separately, each measured from the superconducting state (separate sweeps from zero, or both switching events of a loop), with repeated sweeps, finer current steps near the transitions, and B → −B where field dependence is claimed. If, as the plotted loops indicate, Ic+ = |Ic−|, the paper's framing changes from "thermalization-controlled diode-like transport" to "thermalization-dependent hysteresis that a switching/retrapping figure of merit misreads as a diode".

### 3.2 Major

#### I-2: Improved thermalization in the 14 T system is inferred, not shown, and the 14 T data differ in ways better cooling cannot produce (C-02, C-03, D-01, D-07, F-01)

**What is wrong.** No thermal quantity is measured in either cryostat. The case for better thermal coupling rests on the cryostat design (Fig. 5, a schematic) and on a room-temperature simulation (I-4). The transport data point to other differences. At the same nominal 4.5 K, the Mo switching current is ≈ 12 mA in the CCR and ≈ 3.5–5 mA in the 14 T system (Fig. 4a vs 4b). The film is at zero resistance before switching, so better cooling cannot lower that current. On the CCR's own Isw(T), ≈ −10 mA/K between 4 and 4.5 K, the 14 T value corresponds to ≈ 5.1–5.6 K (C-03; linear extrapolation, assuming an unchanged sample). The resistive branch also changes, from ≈ 7.2 Ω (≈ Rn) to ≈ 2.8 Ω, staying there up to 20 mA; a partly resistive state held by better cooling could explain that branch, but not the lower switching current. And the dissipation at retrapping, Ir²R, is ≈ 30 µW in both systems within the reading (Group D estimates). In the self-heating picture this means similar heat escape, not better coupling. The collapse of the hysteresis follows mainly from the lower switching current: after switching, the 14 T film dissipates ≈ 50–70 µW against ≈ 1 mW in the CCR.

**What stands.** The CCR hysteresis is very probably electrothermal (D-01, D-03), and the hysteresis is strongly environment-dependent (C-02).

**What would resolve it.** R(T) and Isw(T) of the same mount in both systems, to put them on one temperature scale. Better still, a cooling change within one cryostat (exchange-gas pressure, sweep rate, pulsed bias) at fixed switching current, or a thermometer on the chip.

#### I-3: The NbN reference comparison changes temperature, current range and dissipation, and the NbN film is not characterised (C-08, C-09, C-10, C-11, D-09)

**What is wrong.** NbN is compared at 10 K over ±20 mA in the CCR (Fig. 4c) against 12 K over ±4 mA in the 14 T system (Fig. 4d). The maximum dissipation differs by ≈ 100× (≈ 26 mW vs ≈ 0.24 mW, from the plotted endpoints), and only the forward sweep is shown for the 14 T run. Methods nevertheless state "identical electrical conditions" (p. 4; C-10, Contradicted). The NbN Tc, deposition and structure are not reported, so the effect of the 2 K temperature change cannot be judged, and the claimed absence of weak links in NbN is asserted (A-09). One film is shown; the abstract says "films".

**What stands.** One NbN film shows, like Mo, a large reciprocal hysteresis in the CCR and a continuous forward I–V in the 14 T system at a higher temperature.

**What would resolve it.** NbN loops in both systems at the same temperature and current range, in both directions; NbN R(T), Tc and structural data; more than one film.

#### I-4: The thermal simulation cannot reproduce the experiment's dynamics (E-03)

**What is wrong.** The Energy2D model uses room-temperature properties over 0–50 °C (p. 9, Fig. 6), with an imposed gradient instead of the measured Joule power and an unstated convective coefficient. The Si heat capacity at 4 K is ≈ 2 × 10⁻⁵ of the value used (Debye estimate, Group E), so its 30 s–4 min time scales do not describe the experiment. Adding a convective sink necessarily speeds equilibration. Nothing measured exists for the model to "reproduce", and nominal cooling capacity is not in the model, so it cannot weigh pathway against capacity. The paper calls the model qualitative in §3.2.5, but the conclusion drops that qualification.

**What would resolve it.** A cryogenic model with the measured dissipation, checked against a measured thermal relaxation of the mounted chip.

## 4. Minor and cosmetic points

- A-03: the attribution of the Tc enhancement to disorder, microstructure and strain is not measured; impurity incorporation is not excluded.
- A-05: by Fig. 3a's own labels the two strongest XRD peaks are MoO₂, not Mo as the text says; the X-ray wavelength is not stated.
- A-06: the MoO₃ Raman assignment rests on one weak broad band; the sole cited source [31] is, by its title and abstract, about MoO₂.
- A-08, B-06, B-07: the intergranular-oxide weak-link picture has no spatially resolved evidence (the paper says so for XRD); B-06 and B-07 also rest on the absent asymmetry.
- A-09: NbN's freedom from weak links is asserted without characterisation.
- A-10: the sweep is described as +20 → −20 mA, but the figures show closed loops, Fig. 1c extends to ±25 mA and Fig. 4d to ±4 mA; dwell time and sweep rate, central to a "thermal relaxation" argument, are not stated.
- D-02: "modifying the switching condition" by heating is not shown; no resistance appears before switching, and the switching current is higher in the less well cooled CCR.
- D-06: the cryostats' nominal cooling capacities are unsourced (the reviewer's unverified recollection is of a lower rating for the CCR cold head; flagged for an expert).
- D-08: "not an SDE mechanism" holds, more strongly than stated; "not solely weak-link" depends on I-2.
- E-02: no experimental thermalization time exists for the simulation to be "consistent with".
- F-04: thermalization was not shown to affect the Ic+ versus |Ic−| comparison that identifies an SDE, only retrapping-based measures.
- B-08 (cosmetic): Fig. 2b's caption describes two branches and a polarity asymmetry, but only the forward branch is plotted.
- Cosmetic: the intrinsic and measured switching current densities are both written "Jsw" (p. 8, p. 11); "JC" is used where no current density can be computed (no geometry given); "it always yields a lower switching current" (p. 8) uses "switching" for the return current.
- Cosmetic, references: the 2007 Josephson-diode proposal by J. Hu et al. is cited as [15], a 2025 paper by G. Hu et al.; it is [27]. The fluctuation-regime nonreciprocity is cited to [13] (Ando et al.); [2] appears to be the intended source. [2] and [7] lack years. The Py/Nb observation is dated 2009, but [16] is a 2010 record.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given (the run was not interactive).

## 6. References

- [3] Nadeem, Fuhrer & Wang (C-001, full text of the arXiv preprint): supports the paper's definition of the SDE (C-01); does not support Eq. 1, since it defines the diode efficiency from the two critical currents and treats return currents separately.
- [32] Gurevich & Mints (C-004): record confirmed only; could not be read. No verdict rests on it.
- [31] Wu et al. (C-005): abstract read (Phase 7); it concerns MoO₂ nanosheets as Raman (SERS) substrates; full text not read, so whether it reports MoO₃ modes is unchecked.
- [34] Xie (C-006): abstract read; an educational heat-transfer simulation tool, with no cryogenic validation cited.
- [13] Ando et al. (C-007): record confirmed only.
- Sources brought in by the review, both read in full: Hou et al., PRL 131, 027001 (2023) (C-002), which supports the standard separation of Ic± from heating-dominated Ir±; and Courtois et al., PRL 101, 067002 (2008) (C-003), which supports in part (different system and regime) the electrothermal origin of retrapping hysteresis.
- Record checks on all 37 references: all exist as cited. [2] and [7] lack years; [23] and [25] carry published corrections, and no claim of the paper leans on them.

## 7. Methods

- I–V protocol and η (Topic 1): instruments and four-probe set-up are standard, and plotting both sweep directions is good practice. Eq. 1 measures hysteresis, not polarity asymmetry (I-1); sweep timing is not stated.
- Cross-cryostat comparison (Topic 2): no common temperature scale or sample-state check; the switching current and resistive branch both change by ≈ 3× (I-2).
- NbN reference (Topic 3): unmatched conditions; film not characterised (I-3).
- Structure (Topic 4): sound for thickness, morphology and the presence of oxides; insufficient for the location of the oxide; the paper states this limit itself.
- Simulation (Topic 5): room-temperature, source-free model (I-4).
- Replication and uncertainty (Topic 6): one film each, single sweeps, no uncertainties; the main effects are many current steps wide and do not depend on the missing precision.
- Availability (Topic 7): no data statement; all values in this review were read from the plots.

## 8. What would settle the open questions

1. **Ic+ and |Ic−| reported separately**, each measured from the superconducting state, with repeated sweeps (and B → −B for the field data). This alone settles I-1, the Critical issue; the plotted loops already indicate Ic+ = |Ic−|. *(Smallest set for the Critical findings.)*
2. **A common temperature scale for the two cryostats**: R(T) and Isw(T) of the same mount in both, plus the measurement order and remounting details. This addresses I-2.
3. **A cooling change within one cryostat** (exchange-gas pressure, sweep rate or dwell time, pulsed bias) at fixed switching current, with Ir recorded. This would test the electrothermal attribution directly (I-2).
4. **NbN at matched temperature and current range in both systems**, with both sweep directions, and NbN R(T)/Tc (I-3).
5. **A cryogenic thermal model** with the measured dissipation, validated against a measured chip relaxation time (I-4).
6. **The raw I–V data and sweep timing** (A-10, Topic 7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Tc ≈ 5.8 K | established |
| B-01: pronounced hysteresis in the CCR | established |
| B-02: pronounced current-direction asymmetry in the CCR | contradicted |
| C-03: substantially more symmetric response in the 14 T system with improved thermalization | established in part |
| C-05: Mo η falls from 0.71 to 0.16 | established |
| C-09: NbN η falls from 0.84 to zero | established in part |
| C-11: similar behaviour in NbN reference films | established in part |
| D-01: environment dependence attributed to electrothermal effects | established in part |
| D-04: asymmetry from thermal relaxation, sweep history and boundary conditions, not polarity-dependent heating | established in part |
| F-01: apparent diode-like response strongly influenced by electrothermal effects | established in part |
| F-02: need to distinguish thermal switching and hysteresis from intrinsic nonreciprocity | established |
| F-03: electrothermal effects can generate apparent diode-like transport | established in part |
| F-05: pronounced current-direction asymmetry can emerge from Joule heating and thermalization | contradicted |

Verdict counts over all 47 claims: 13 Supported, 16 Partially Supported, 9 Unsupported, 9 Contradicted, 0 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film thickness 128 nm | 1 | Supported | none | High |
| A-02 | Tc ≈ 5.8 K | 1 | Supported | none | High |
| A-03 | Tc enhancement reflects disorder, microstructure and strain | 2 | Partially Supported | Minor | Medium |
| A-04 | Coexistence of crystalline Mo and Mo oxides | 1 | Supported | none | Medium |
| A-05 | "Prominent" peaks are Mo | 1 | Contradicted | Minor | High |
| A-06 | Raman hump at 821 cm⁻¹ is MoO₃ | 1 | Partially Supported | Minor | Low |
| A-07 | Granular SEM morphology | 1 | Supported | none | Medium |
| A-08 | Mo regions separated by oxide-rich regions | 2 | Unsupported | Minor | High |
| A-09 | NbN does not form oxide weak links | 2 | Unsupported | Minor | Medium |
| A-10 | Sweep protocol | 1 | Partially Supported | Minor | High |
| B-01 | Pronounced hysteresis in the CCR | 1 | Supported | none | High |
| B-02 | Pronounced current-direction asymmetry in the CCR (abstract) | 2 | Contradicted | Critical | High |
| B-03 | Switching currents differ between polarities | 2 | Contradicted | Critical | High |
| B-04 | Asymmetry persists under magnetic field | 2 | Contradicted | Major | High |
| B-05 | Critical current decreases with field | 1 | Supported | none | High |
| B-06 | Hysteresis plus asymmetry indicates weakly coupled regions | 2 | Unsupported | Minor | High |
| B-07 | Weak links underlie the nonreciprocal response (Fig. 2 caption) | 2 | Unsupported | Minor | High |
| B-08 | Fig. 2b shows distinct I+ and I− branches | 1 | Contradicted | Cosmetic | High |
| C-01 | Definition of the SDE | 1 | Supported | none | High |
| C-02 | Mo in the 14 T system: hysteresis persists, asymmetry suppressed | 2 | Partially Supported | Major | High |
| C-03 | More symmetric response in the 14 T system with improved thermalization (abstract) | 2 | Partially Supported | Major | High |
| C-04 | η quantifies the diode-like shift | 2 | Contradicted | Critical | High |
| C-05 | Mo η falls from 0.71 to 0.16 | 2 | Supported | none | Medium |
| C-06 | 77.5% and 4.4-fold reduction | 1 | Supported | none | High |
| C-07 | NbN in the CCR shows pronounced polarity asymmetry | 2 | Contradicted | Major | High |
| C-08 | NbN in the 14 T system at 12 K: no hysteresis or asymmetry | 2 | Partially Supported | Major | High |
| C-09 | NbN η falls from 0.84 to zero | 2 | Partially Supported | Major | High |
| C-10 | NbN measured under identical electrical conditions | 1 | Contradicted | Major | High |
| C-11 | Similar behaviour in NbN reference films (abstract) | 2 | Partially Supported | Major | High |
| D-01 | Environment dependence attributed to electrothermal effects (abstract) | 2 | Partially Supported | Major | Medium |
| D-02 | Joule heating modifies the switching condition (abstract) | 2 | Unsupported | Minor | Medium |
| D-03 | Heating lowers the return current | 1 | Supported | none | Medium |
| D-04 | P = I²R is polarity-independent, so the asymmetry reflects relaxation, history and boundary conditions (abstract) | 2 | Partially Supported | Major | High |
| D-05 | "Thermalization-controlled, diode-like transport" rather than an intrinsic Ic difference | 2 | Partially Supported | Major | High |
| D-06 | CCR cooling capacity 1–1.5 W at 4.2 K | 1 | Unsupported | Minor | Low |
| D-07 | The 14 T configuration gives more effective thermal coupling | 2 | Unsupported | Major | Medium |
| D-08 | Conclusion: not solely a weak-link or SDE mechanism | 2 | Partially Supported | Minor | Medium |
| D-09 | Conclusion: NbN supports the interpretation | 2 | Partially Supported | Major | High |
| D-10 | Measured switching current ≠ intrinsic value under self-heating | 1 | Supported | none | High |
| E-01 | Faster equilibration with convection | 1 | Supported | none | High |
| E-02 | Consistent with faster thermalization observed experimentally | 2 | Unsupported | Minor | High |
| E-03 | The simulations reproduce the two configurations' dynamics (conclusion) | 2 | Unsupported | Major | High |
| F-01 | The apparent diode-like response is strongly influenced by electrothermal effects (abstract) | 2 | Partially Supported | Major | Medium |
| F-02 | Need to distinguish thermal switching and hysteresis from intrinsic nonreciprocity (abstract) | 1 | Supported | none | High |
| F-03 | Electrothermal effects can generate apparent diode-like transport (conclusion) | 2 | Partially Supported | Major | High |
| F-04 | Thermalization is a critical parameter for identifying genuine SDEs | 2 | Partially Supported | Minor | Medium |
| F-05 | Pronounced current-direction asymmetry can emerge from Joule heating and the thermalization pathway (conclusion) | 2 | Contradicted | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Nadeem, M. S. Fuhrer, X. Wang, The superconducting diode effect, Nat. Rev. Phys. 5, 558 (2023), doi:10.1038/s42254-023-00632-w; read as arXiv:2301.13564 | full_text | confirmed |
| C-002 | Y. Hou et al., Ubiquitous Superconducting Diode Effect in Superconductor Thin Films, Phys. Rev. Lett. 131, 027001 (2023), doi:10.1103/PhysRevLett.131.027001; read as arXiv:2205.09276 | full_text | confirmed |
| C-003 | H. Courtois, M. Meschke, J. T. Peltonen, J. P. Pekola, Origin of Hysteresis in a Proximity Josephson Junction, Phys. Rev. Lett. 101, 067002 (2008), doi:10.1103/PhysRevLett.101.067002; read as arXiv:0805.4524 | full_text | confirmed |
| C-004 | A. V. Gurevich, R. G. Mints, Self-heating in normal metals and superconductors, Rev. Mod. Phys. 59, 941 (1987), doi:10.1103/revmodphys.59.941 | metadata | unverified |
| C-005 | H. Wu et al., Ultrathin Molybdenum Dioxide Nanosheets as Uniform and Reusable Surface-Enhanced Raman Spectroscopy Substrates with High Sensitivity, Small 14, 1802276 (2018), doi:10.1002/smll.201802276 | abstract | confirmed |
| C-006 | C. Xie, Interactive Heat Transfer Simulations for Everyone, Phys. Teach. 50, 237 (2012), doi:10.1119/1.3694080 | abstract | confirmed |
| C-007 | F. Ando et al., Observation of superconducting diode effect, Nature 584, 373 (2020), doi:10.1038/s41586-020-2590-4 | metadata | unverified |
| C-008 | W. J. Skocpol, M. R. Beasley, M. Tinkham, self-heating hotspots in thin-film microbridges, J. Appl. Phys. (1974), named from recollection in Phase 1; no record found | none | removed |

Supporting quotations recorded in this run:
- C-001: "a SDE occurs when Ic+ ≠ Ic− while the superconductor becomes a normal metal when I is larger than the critical current Ic+ (along positive direction) or Ic− (along negative direction)" (Fig. 1 caption). URL: https://arxiv.org/abs/2301.13564
- C-002: "a much smaller retrapping current Ir± was recorded while transitioning back from the normal to the SC state … The low Ir is often attributed to self-heating when the film is in the normal state" (p. 4). URL: https://arxiv.org/abs/2205.09276
- C-003: "Our results demonstrate unambiguously that the hysteresis results from an increase of the normal metal electron temperature once the junction switches to the resistive state." (abstract). URL: https://arxiv.org/abs/0805.4524
- C-006: "This paper presents a new educational simulation tool called Energy2D developed to explore this idea." (abstract, via Crossref). URL: https://doi.org/10.1119/1.3694080
- C-005: "ultrathin molybdenum dioxide (MoO2) nanosheets synthesized by chemical vapor deposition demonstrated in large area are used as SERS substrates" (abstract, via Crossref, read in Phase 7). URL: https://api.crossref.org/works/10.1002/smll.201802276
- C-004, C-007: record only; no quotation. URLs: https://doi.org/10.1103/revmodphys.59.941, https://doi.org/10.1038/s41586-020-2590-4
- C-008: dropped in Phase 1 (no record found); it supports no statement in this review.

Citation verification: partial. C-004 ([32]) and C-007 ([13]) remain unverified (records only); no verdict rests on either.

## Appendix C: Limits of this review

- No supplementary material exists, and no data are available; every switching and retrapping current was read from the plotted curves (cropped at 300 dpi; Fig. 1b also measured by pixel position), with the 1 mA current step as the limiting uncertainty.
- References [32] (Gurevich & Mints) and [13] were reached as records only, and [31] as its abstract only; publisher sites refused access from this run. No verdict rests on them.
- The published version of [3] was not opened; its arXiv preprint was read instead.
- The X-ray wavelength is not stated, so the XRD indexing could not be checked.
- The low-temperature heat-capacity estimate (Group E) uses a textbook Debye temperature for Si not checked against a source in this run; it changes the conclusion only if wrong by orders of magnitude.
- The reviewer's recollection about the CCR cold head's rated capacity (D-06) is unverified and carries no verdict.
- The NbN film is described only by its thickness; no judgement about its Tc or structure was possible.
