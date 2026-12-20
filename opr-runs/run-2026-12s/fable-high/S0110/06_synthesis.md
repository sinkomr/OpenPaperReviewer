# Review of "Thermalization-Controlled Superconducting Diode-Like Transport in Disordered Molybdenum and NbN Thin Films"

| | |
|---|---|
| Paper | arXiv:2610.39523, v1 (29 Oct 2026) |
| Notices on the paper | none found (arXiv listing checked 2026-12-20: one version, no withdrawal, no ancillary files) |
| Review | standard; 2026-12-20 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a sputtered film described as Mo (Tc ≈ 5.8 K) shows "pronounced current-direction asymmetry and hysteresis" in its I-V curves in a closed-cycle refrigerator, that the asymmetry is much reduced in a second, vapour-cooled cryostat, that an NbN film behaves alike, and concludes that the "diode-like" response is an electrothermal artefact and not an intrinsic superconducting diode effect. The final conclusion holds, and on firmer ground than the paper uses: the plotted data show that the film switches to the resistive state at the same current for both polarities (between 12 and 14 mA at 4.5 K; 17 mA at 4 K) and returns at the same current for both (2 to 4 mA), so there is no current-direction asymmetry at all, only hysteresis between switching and return currents, which is the ordinary signature of self-heating. The paper's asymmetry parameter η pairs a switching current with a return current and therefore measures that hysteresis. What does not hold is the experimental route to the conclusion: the two-cryostat comparison changes the film's switching current threefold and its resistance by a factor of 2.7 while the return current stays the same, the NbN control compares 10 K and ±20 mA with 12 K and ±4 mA, and the thermal simulation is a room-temperature illustration. The single most important point is that the phenomenon being explained is hysteresis that is symmetric in current polarity, not a diode-like asymmetry.

**In plain language.** A superconducting diode would carry more loss-free current in one direction than the other. The films here carry the same loss-free current in both directions; what differs is the current at which they become resistive on the way up and the current at which they recover on the way down, because a film that has become resistive heats itself. The paper is right that this heating effect should not be mistaken for a diode, but it describes the effect as a difference between current directions, which its own figures do not show. Its test of the heating explanation, moving the sample to a better-cooled cryostat, changed too many other things to count as proof.

## 2. What the paper establishes

- **The film superconducts below about 5.8 K (B-01).** Resistance is zero up to 5.29 K and 7.25 Ω at 5.78 K; the transition is narrower than 0.5 K. The thickness of 128 nm is consistently reported (B-02), and the surface is uniformly granular (B-07).
- **Large hysteresis in the conduction-cooled cryostat, in two different materials (C-01 in its narrower form, D-06, E-03).** Mo at 4.5 K switches at 12 to 14 mA and returns at 2 to 4 mA; NbN at 10 K switches at 11 to 12.5 mA and returns near 1 mA. Seeing the same pattern in an unrelated film is useful evidence that it is generic. In the 14 T system at 12 K the NbN film shows a smooth curve with no hysteresis up to 4 mA (D-04 in its narrower form).
- **The switching current falls with magnetic field (C-06):** 17, 15, 14, 14, 13, 12 mA from 0 to 0.5 T at 4 K, identically for both polarities.
- **The background statements are sound (A-01, A-03):** the diode effect is a difference between critical currents for opposite directions, and self-heating is known to cause abrupt transitions and hysteresis.
- **The methodological caution is justified (F-01).** The data show concretely how a figure of merit built from a switching current and a return current reaches 0.71 or 0.84 in films that are perfectly symmetric in current direction.
- **Methods that serve the reader well.** The raw I-V curves are shown in full for both sweep directions, not reduced to extracted numbers, and Figs. 1 and 3 are vector graphics from which every plotted point can be recovered; the definition of η is stated explicitly and its quoted values reproduce (0.71, 0.16, 0.84); and Sec. 3.2.5 states the limits of the simulation openly. The key sentence of the paper, that P = I²R cannot distinguish current polarities, is correct.

## 3. Main problems

### 3.1 Critical

No finding is Critical. No headline claim fails in every form: each survives in a narrower one.

### 3.2 Major

#### I-1: The "current-direction asymmetry" is switching-return hysteresis, identical for both polarities (C-01, C-02, C-03, C-05, E-02, F-02)

The paper states that "the switching currents differ between the two current polarities" (C-02) and that the polarity asymmetry persists and evolves with magnetic field (C-05). The plotted points say otherwise. Fig. 1(b) (4.5 K, 2 mA steps): on the forward sweep the last zero-voltage point is +12 mA and the first resistive point +14 mA; on the backward sweep they are −12 mA and −14 mA. The return to zero voltage lies between 4 and 2 mA on both sides. The backward curve is the forward curve rotated by 180° about the origin, to within 1.5 mV. Fig. 1(c) (4 K, 1 mA steps): the last zero-voltage current is 17, 15, 14, 14, 13, 12 mA at 0 to 0.5 T for positive current and the same six values for negative current. The standard diode efficiency, from the two switching currents [C-001, C-002], is therefore zero within the step size (below 0.08 at 4.5 K, below 0.03 at 4 K). The curves labelled "I+ (forward)" and "I- (backward)" are the two sweep directions, and the difference between them is the hysteresis.

Eq. 1 defines Ic+ as the switching current on the positive side and Ic− as the return current on the negative side of one sweep (C-03). That is a hysteresis parameter, (I_switch − I_return)/(I_switch + I_return); it is non-zero for any hysteretic conductor, however symmetric. The quoted 0.71 is (12 − 2)/(12 + 2).

Consequences: the headline observation (C-01) stands as "pronounced hysteresis", not as a current-direction asymmetry; the abstract's explanation of the asymmetry by "thermal relaxation, sweep history, and thermal boundary conditions" (E-02) reduces to sweep history alone, with no polarity-dependent remainder to explain; and the title's statement (F-02) becomes: self-heating produces hysteresis, which looks diode-like only if a switching current of one sign is compared with a return current of the other. None of this weakens the paper's thermal conclusion. It removes the puzzle the paper sets out to solve.

What would resolve it: a table of the four currents (switching and return, each polarity) for every condition, the standard efficiency from like pairs, and the hysteresis parameter reported under its own name.

#### I-2: The two-cryostat comparison and the NbN control change several things at once (D-01, D-02, D-03, D-04, D-07, E-05)

The reduced hysteresis in the 14 T system (Fig. 4b) is real, but it is offered as showing that "improved sample thermalization" removes the effect, and the figure does not isolate thermalization.

- *Mo film.* Between Fig. 4(a) and 4(b), at the same nominal 4.5 K, the switching current falls from 12 to 14 mA to 4.0 ± 0.4 mA, the resistance of the resistive branch from 7.4 Ω to 2.7 Ω, and the return current stays where it was (2 to 4 mA against 3.0 ± 0.4 mA). The hysteresis closed because the switching current dropped. A film that is not yet resistive dissipates nothing, so better cooling cannot lower its switching current; a film nearer its transition, a different current path or contact geometry, or a changed film can. A straight extrapolation of the paper's own switching currents (17 to 18 mA at 4.0 K, 12 to 14 mA at 4.5 K) would put a 4 mA film at about 5.2 K or above, at the foot of its transition (zero resistance up to 5.29 K), where hysteresis is small or absent in any cryostat (it is a low-temperature feature [C-004], present when the switching current exceeds the current that sustains a hotspot [C-009]); this is an illustration under the assumption of unchanged geometry, which the resistance mismatch itself puts in doubt. The claim that the electrical configuration was the same (D-02) is not documented, and the 2.7-fold resistance difference argues against it. The quantity that senses heat removal, the return current (in the hotspot picture [C-004], the current required to maintain the self-heated region, which rises with the thermal coupling to the substrate [C-009]), gives no sign of better cooling (E-05). No sample thermometry, helium pressure or R(T) in the second system is reported.
- *NbN film.* The CCR curve is at 10 K over ±20 mA in both sweep directions; the 14 T curve is at 12 K over ±4 mA in one direction (Fig. 4c, d and caption). In the CCR the hysteresis follows an abrupt jump near 12 mA; the second measurement is 2 K warmer, stops at a third of that current, shows a gradual onset of resistance near 2 to 3 mA with no jump, and dissipates at most 0.23 mW against 10 to 26 mW. Its single sweep is antisymmetric, so there is indeed no hysteresis at 12 K up to 4 mA, and "η = 0" is what Eq. 1 gives there (D-05, a Minor point); but nothing shows that the cryostat, and not the higher temperature and the far smaller dissipation, removed the hysteresis seen at 10 K (D-04). The methods statement that NbN was measured "under identical electrical conditions" (D-07) is contradicted by the figure: the current range differs fivefold and one sweep direction is shown against two.

The abstract's inference (D-03), that suppression under improved thermalization together with NbN indicates an electrothermal origin, therefore survives only because the hysteresis itself is of the kind self-heating is known to produce [C-002, C-003, C-004], not because these comparisons demonstrate it.

What would resolve it: R(T) and I-V for the Mo film in both cryostats with the same contacts, at matched reduced temperature, showing equal normal resistance and switching current and a higher return current where cooling is better; the NbN film at 10 K and ±20 mA in the 14 T system; or a single-cryostat test with and without exchange gas.

#### I-3: The thermal mechanism is argued, not measured, and the simulation does not model the experiment (E-01, E-06)

Self-heating as the cause of the hysteresis is the established reading and fits the data (E-01 in its narrower form). The paper adds "finite thermal relaxation" as an ingredient, which is a statement about time, and varies no time parameter: no sweep-rate or dwell-time series, no pulsed measurement, and the dwell per step is not given. Steady-state self-heating produces hysteresis without it. No dissipated power, temperature rise or thermal conductance is estimated, although the figures give the powers directly (Mo: 1.4 mW after switching, about 0.12 mW at the return point).

The conclusion says the Energy2D simulations "reproduce the distinct equilibration dynamics of the two cooling configurations" (E-06). By the paper's own account they use room-temperature constants, no heat source and no helium flow; Fig. 6 runs from 0 °C to 50 °C over minutes, whereas with the paper's own constants the stack's diffusion times are about 3 ms through the silicon and 0.5 s through the tape; and no equilibration dynamics were measured for the simulation to reproduce (E-07). The simulation illustrates that an added convective path speeds heat exchange and nothing more specific.

What would resolve it: return current against bath temperature in each cryostat, DC against pulsed I-V, sample geometry and contact resistances, and a steady-state heat-balance estimate at 4 K in place of the simulation.

## 4. Minor and cosmetic points

- **B-03, B-04, B-05 (phase identity of the film).** The GI-XRD wavelength is not stated, so the indexing cannot be checked. The text says the prominent peaks are Mo; the figure labels them MoO₂ and MoO₃ (B-05, Contradicted, Minor). The "Mo (110)" label sits on a falling tail with no maximum, and the labelled Mo positions do not satisfy the bcc ratio. The five clear peaks (17.80°, 20.47°, 29.07°, 34.21°, 35.80°) have sin²θ ratios 3 : 3.96 : 7.89 : 10.84 : 11.84, the sequence of a single cubic phase. Room-temperature DC-sputtered cubic Mo nitride films have Tc of 4 to 8 K and resistance ratios below 1 [C-005], as this film does (Tc 5.8 K, ratio 0.91), and at the stated base pressure the residual-gas arrival rate is comparable to the Mo arrival rate. Whether the film is such a phase is a hypothesis; a stated wavelength and a composition measurement would settle it. The attribution of the high Tc to disorder and strain in elemental Mo is therefore not established. The title's "Disordered Molybdenum" depends on this, but no conclusion about transport does.
- **B-06.** One weak, broad Raman hump near 800 to 820 cm⁻¹ does not identify MoO₃ (crystalline α-MoO₃ also has a line at 996 cm⁻¹ [C-007]); the cited source [31] is a paper on MoO₂ nanosheets whose abstract mentions no such assignment.
- **B-08, B-09, B-10.** Structural inhomogeneity and weak links are not shown: the SEM is described as "uniform" and then as "patchy", diffraction and Raman have no spatial resolution, Fig. 2(a) is a drawing, and the Fig. 2 caption asserts a "role of intrinsic weak links" that the conclusion sets aside. The NbN film is not characterised at all.
- **C-04.** With 2 mA current steps, η for the CCR is known only as 0.50 to 0.75; "77.5%" is over-precise. No uncertainty is given on any quantity in the paper.
- **C-07.** The methods give one sweep protocol (+20 to −20 mA, 1 mA steps); Fig. 1(b) has 2 mA steps, Fig. 1(c) runs 0 → +25 → −25 → 0 mA, Fig. 4(d) covers ±4 mA in one direction. Dwell time is not stated.
- **D-05.** The two NbN values of η reproduce (0.84 from Fig. 4c; zero from the antisymmetric single sweep of Fig. 4d), but they belong to 10 K and 12 K and to different current ranges, so "the diode-like response vanishes entirely in NbN" says more than they carry. What the comparison means is judged under D-04.
- **D-06, F-03, F-04.** NbN supports a generic origin but its freedom from weak links is assumed; "establish thermalization as a critical experimental parameter" outruns one Mo and one NbN film in a confounded comparison; the exclusion of an intrinsic diode mechanism is right, but the decisive reason is the polarity symmetry of the switching current, not the cryostat comparison.
- **E-04.** No source is given for the CCR's "1-1.5 W at 4.2 K". A search summary of the manufacturer's page for a cold head of that model number indicated about 0.16 to 0.2 W; the page could not be opened, so this is unverified. The paper's argument does not depend on the number.
- **E-07.** "The faster thermalization observed experimentally" refers to a measurement the paper does not report.
- **A-02 (cosmetic).** The 2007 Josephson-diode proposal is cited as [15]; it is entry [27]. "[15, 27]" on p. 2 appears exchanged in the same way. Other citation groups look ill-matched to their sentences by title ([13] for the fluctuation regime, [6] for magneto-chiral anisotropy in superconductors); these were not checked beyond titles.
- **Cosmetic.** On p. 8 the "intrinsic" and the "experimentally observed" switching current densities are given the same symbol, Jsw, and no current density is ever computed (the film width is not given). References [2] and [7] lack a year. The cold head is attributed to Oxford Instruments in the methods.

## 5. Concerns raised at intake

Not applicable: this is a standard review with no concerns given.

## 6. References

- **[3] Nadeem et al. (read in full as arXiv:2301.13564, taken to be its preprint) [C-001]:** supports the paper's definition of the diode effect; its efficiency uses the critical currents for the two directions and treats return currents separately, which is not what the paper's Eq. 1 does.
- **[27] Hu, Wu, Dai (abstract read) [C-010]:** supports the sentence about the 2007 proposal, which the paper cites as [15]. Supports in part: right source, wrong number.
- **[31] Wu et al. (abstract read) [C-011]:** could not access the full text; the abstract concerns MoO₂ nanosheets as SERS substrates and does not mention MoO₃ or an 821 cm⁻¹ band.
- **[32] Gurevich and Mints [C-012] and [33] Viña et al. [C-013]:** could not access (publisher pages refused; no abstracts in the records). Their records match. The statement they are cited for is supported by other sources opened in this run [C-002, C-003, C-004].
- All 15 reference records looked up match the entries as cited. The remaining background references were not checked.

## 7. Methods

- **I-V sweeps and the definition of asymmetry (Topic 1):** raw data complete and clean; the analysis pairs unlike currents (I-1).
- **Two-cryostat comparison (Topic 2):** not controlled; resistance, switching current and possibly sample temperature differ between systems (I-2).
- **NbN control (Topic 3):** valuable as a second material in the CCR; not comparable between cryostats and not characterised.
- **Heat balance and time domain (Topic 4):** no power, temperature or time-dependence measurements; geometry and contacts unstated (I-3).
- **Structural characterisation (Topic 5):** wavelength missing; indexing inconsistent; a cubic impurity phase is not excluded.
- **Simulation (Topic 6):** limitations stated in the text, then dropped in the conclusion.
- **Replication and uncertainty (Topic 7):** one film of each material, single sweeps, no uncertainties.
- **Availability (Topic 8):** no data statement; no supplementary material.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Major findings.

1. **Four-current table.** For every temperature, field and cryostat: switching and return current for each polarity, from sweeps that start at zero in each direction; the standard efficiency from like pairs. (I-1; needs no new equipment, and for Fig. 1 no new data.)
2. **A controlled thermalization test.** Same contacts, R(T) through the transition recorded in both cryostats, I-V at matched reduced temperature; or one cryostat with exchange gas in and out. The prediction to test: equal switching current and normal resistance, higher return current with better cooling. NbN at one temperature and one current range in both systems. (I-2)
3. **Time-domain and heat-balance measurements.** Pulsed against DC I-V, sweep-rate dependence, return current against bath temperature, sample geometry and contact resistance. (I-3)
4. **Phase identity.** X-ray wavelength and an indexing table; composition by XPS or EDS. (B-03, B-04)
5. **Sources** for the cooling capacities and for the Raman assignment. (E-04, B-06)

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Tc ≈ 5.8 K | established |
| C-01: pronounced current-direction asymmetry and hysteresis in the CCR | established in part (hysteresis, yes; asymmetry between current directions, no) |
| D-01: more symmetric response in the 14 T system with improved thermalization | established in part (smaller hysteresis, yes; improved thermalization as the cause, not shown) |
| D-03: suppression under improved thermalization, with NbN, indicates an electrothermal origin | established in part (electrothermal origin of the hysteresis is the established reading; the comparisons offered are confounded) |
| E-01: the dependence is due to Joule heating and finite thermal relaxation | established in part (Joule heating, yes; thermal relaxation time and the environment dependence, not tested) |
| E-02: the asymmetry reflects thermal relaxation, sweep history and boundary conditions, not polarity-dependent heating | established in part (it is sweep history alone) |
| F-01: thermal switching and hysteresis must be distinguished from intrinsic nonreciprocity | established |
| F-02: electrothermal effects can generate apparent diode-like transport | established in part (they generate hysteresis; the diode-like appearance comes from pairing unlike currents) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Diode effects are direction-dependent critical currents | 1 | Supported | none | High |
| A-02 | Hu et al. 2007 proposal, cited as [15] | 1 | Partially Supported | Cosmetic | Medium |
| A-03 | Electrothermal feedback gives abrupt transitions and hysteresis | 1 | Supported | none | Medium |
| B-01 | Tc ≈ 5.8 K | 1 | Supported | none | High |
| B-02 | Thickness about 128 nm | 1 | Supported | none | Medium |
| B-03 | Higher Tc reflects disorder, microstructure, strain | 2 | Partially Supported | Minor | Medium |
| B-04 | XRD shows crystalline Mo with Mo oxides | 2 | Partially Supported | Minor | Medium |
| B-05 | Prominent XRD peaks are Mo | 1 | Contradicted | Minor | High |
| B-06 | 821 cm⁻¹ hump is MoO₃ | 1 | Partially Supported | Minor | Medium |
| B-07 | Uniform granular morphology | 1 | Supported | none | High |
| B-08 | Consistent evidence of inhomogeneity | 2 | Unsupported | Minor | Medium |
| B-09 | Role of intrinsic weak links | 2 | Unsupported | Minor | High |
| B-10 | NbN free of oxide weak links | 1 | Unsupported | Minor | Medium |
| C-01 | Current-direction asymmetry and hysteresis in CCR | 2 | Partially Supported | Major | High |
| C-02 | Switching currents differ between polarities | 2 | Contradicted | Major | High |
| C-03 | η of Eq. 1 quantifies the diode-like shift | 2 | Partially Supported | Major | High |
| C-04 | η: 0.71 → 0.16 for Mo | 1 | Partially Supported | Minor | High |
| C-05 | Polarity asymmetry persists and evolves with field | 2 | Contradicted | Major | High |
| C-06 | Critical current falls with field | 1 | Supported | none | High |
| C-07 | Sweep +20 to −20 mA in 1 mA steps | 1 | Partially Supported | Minor | High |
| D-01 | More symmetric in 14 T system with improved thermalization | 2 | Partially Supported | Major | Medium |
| D-02 | Same electrical configuration in both systems | 1 | Unsupported | Major | Medium |
| D-03 | Suppression plus NbN indicates electrothermal origin | 2 | Partially Supported | Major | Medium |
| D-04 | NbN in 14 T system: no hysteresis or asymmetry | 2 | Partially Supported | Major | High |
| D-05 | η for NbN: 0.84 → zero | 1 | Partially Supported | Minor | High |
| D-06 | NbN shows the same without weak links | 2 | Partially Supported | Minor | High |
| D-07 | NbN measured under identical electrical conditions | 1 | Contradicted | Major | High |
| E-01 | Due to Joule heating and finite thermal relaxation | 2 | Partially Supported | Major | Medium |
| E-02 | Asymmetry from relaxation, sweep history, boundary conditions | 2 | Partially Supported | Major | Medium |
| E-03 | Return transition always at lower current | 1 | Supported | none | High |
| E-04 | CCR capacity 1-1.5 W at 4.2 K | 1 | Unsupported | Minor | Low |
| E-05 | 14 T system couples the sample better | 2 | Unsupported | Major | Medium |
| E-06 | Simulations reproduce the equilibration dynamics | 2 | Unsupported | Major | High |
| E-07 | Consistent with faster thermalization observed | 1 | Partially Supported | Minor | High |
| F-01 | Need to distinguish thermal hysteresis from intrinsic nonreciprocity | 1 | Supported | none | High |
| F-02 | Electrothermal effects can generate apparent diode-like transport | 2 | Partially Supported | Major | Medium |
| F-03 | Thermalization established as a critical parameter | 2 | Partially Supported | Minor | Medium |
| F-04 | Not solely an intrinsic weak-link or diode mechanism | 2 | Partially Supported | Minor | High |

Counts: 8 Supported, 19 Partially Supported, 7 Unsupported, 4 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nadeem, Fuhrer, Wang, arXiv:2301.13564 (preprint of the paper's [3]) | full_text | confirmed |
| C-002 | Hou et al., Phys. Rev. Lett. 131, 027001 (2023), read as arXiv:2205.09276 | full_text | confirmed |
| C-003 | Courtois et al., Phys. Rev. Lett. 101, 067002 (2008), arXiv:0805.4524 | full_text | confirmed |
| C-004 | Skocpol, Beasley, Tinkham, J. Appl. Phys. 45, 4054 (1974) | abstract | confirmed |
| C-005 | Haberkorn et al., arXiv:1708.05219; Mater. Lett. 215, 15 (2018) | full_text | confirmed |
| C-006 | Singh et al., arXiv:2506.04750 | full_text | confirmed |
| C-007 | Zheng et al., arXiv:1809.03432 | full_text | confirmed |
| C-008 | Chen et al., arXiv:2007.04814 | full_text | confirmed |
| C-009 | Dane et al., arXiv:2104.04652 | full_text | confirmed |
| C-010 | Hu, Wu, Dai, Phys. Rev. Lett. 99, 067004 (2007), arXiv:cond-mat/0703428 (the paper's [27]) | abstract | confirmed |
| C-011 | Wu et al., Small 14, 1802276 (2018) (the paper's [31]) | abstract | confirmed |
| C-012 | Gurevich and Mints, Rev. Mod. Phys. 59, 941 (1987) (the paper's [32]) | metadata | unverified |
| C-013 | Viña et al., Phys. Rev. B 68, 224506 (2003) (the paper's [33]) | metadata | unverified |
| C-014 | SHI Cryogenics, RDK-101D product page | none | unverified |
| C-015 | Xie, Phys. Teach. 50, 237 (2012) (the paper's [34]) | metadata | unverified |

## Appendix C: Limits of this review

- **Sources not read.** The paper's references [32] and [33] (publisher pages refused access), the full text of [31], the journal version of [3], and the manufacturer's page for the cold head could not be opened. No verdict of Contradicted and no Major finding rests on an unverified source; the statement about the cold head's capacity is flagged as unverified where it appears.
- **Values read from a raster.** Fig. 4 is a 300-dpi image; currents read from it carry about ±0.3 to ±0.4 mA and resistances about ±3%. The findings that rest on it (a threefold change in switching current, a 2.7-fold change in resistance, a fivefold difference in NbN sweep range) are far larger than this. Figs. 1 and 3 were read from vector coordinates.
- **Hypotheses, marked as such.** The suggestion that the film is a cubic nitride-like phase, and the estimate that the film was nearer Tc in the 14 T system, are inferences under stated assumptions, not findings.
- **Recalled, not checked.** The bulk Tc of Mo, the statement that thermal properties at 4 K differ from room-temperature values by orders of magnitude, and the remark in the block for F-01 that 0.71 and 0.84 exceed most reported diode efficiencies were not checked against sources opened in this run.
- **Matters of reading.** The verdicts on E-02 and F-02 depend on how much the words "thermal relaxation" and "apparent" are taken to assert; their confidence is Medium for that reason.
- **Not examined.** The introduction's survey of diode mechanisms was not reviewed claim by claim; only its citation numbering was sampled. The background references without identifiers were not looked up.
- **No data.** The paper provides no data files; no reanalysis beyond reading the figures was possible.
