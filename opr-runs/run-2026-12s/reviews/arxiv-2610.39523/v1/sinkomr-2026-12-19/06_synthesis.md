# Review of "Thermalization-Controlled Superconducting Diode-Like Transport in Disordered Molybdenum and NbN Thin Films"

| | |
|---|---|
| Paper | arXiv:2610.39523, version v1 (submitted 29 Oct 2026) |
| Notices on the paper | none found (the arXiv abstract page of v1 lists no correction, withdrawal or retraction, and no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review); the intake question was not asked because the run was automated |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50, unmodified) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high for phases 0 to 6; the Phase 7 agent (same model) reported a setting of 10 |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the current-voltage (I-V) curves of one 128 nm sputtered Mo film (Tc ≈ 5.8 K) and one 100 nm NbN film in a closed-cycle refrigerator (CCR) and in a 14 T cryostat, finds wide hysteretic loops in the CCR and a narrower loop for Mo in the 14 T system, and concludes that the "diode-like" response seen in the CCR is an electrothermal (self-heating) artefact of poor thermalization and not a superconducting diode effect. What holds: the CCR loops are large and hysteretic (switching near 12 mA, return near 2 mA), the Mo loop is narrower in the 14 T system (return-to-switching ratio about 0.7 against 0.17), and a hot-spot origin of such hysteresis is standard physics and fits these numbers. What does not hold is the premise that there was a diode-like, nonreciprocal response to explain: read from the paper's own figures, the switching currents of the two polarities are equal within ±0.6 mA (+12.1 and −12.0 mA, Fig. 4a), and the parameter η of Eq. 1 compares the switching current with the return current of one sweep, so it measures the width of the hysteresis loop (B-03, C-05). The thermal explanation is plausible but not tested, because the two cryostats are not shown to differ only in thermalization (the switching current is three times lower in the 14 T system), and the NbN reference is uncharacterized and was measured at a different temperature, over a five times smaller current range and in one sweep direction.

**In plain language.** The authors show that the current at which a superconducting film switches to a resistive state is different from the current at which it returns to superconductivity, and that this gap is much larger in one cryostat than in another. They call part of this a fake "diode effect". But a diode effect would mean that the film switches at different currents for the two directions of current, and their own graphs show that it does not. What they have shown is ordinary heating-related hysteresis, whose cause they did not directly test.

## 2. What the paper establishes

- **Hysteresis in the CCR.** The Mo I-V loop at 4.5 K (and at 4 K up to 0.5 T) is strongly hysteretic, with a switching current near 12 mA and a return near 2 mA, and the NbN loop at 10 K is similar (B-02, B-04, C-06). The switching current falls monotonically with field (B-06).
- **A narrower loop in the 14 T system for Mo.** The reported η values reproduce from the figures (C-03, C-04) as hysteresis indices: about 0.72 and 0.17; the 14 T value carries an uncertainty near ±0.14.
- **The mechanism as a description.** The hot-spot picture of switching and retrapping (D-02) and the algebra that P = I²R does not depend on the polarity (D-03) are standard and correctly stated. The paper itself states the caution that a polarity-dependent I-V curve does not by itself establish a diode effect, and that the switching current is not an intrinsic critical current when heating is present (Secs. 3.1, 3.2.4). The recommendation to separate thermal switching and hysteresis from intrinsic nonreciprocity (F-03) is sound and in line with practice in the diode literature.
- **Sample basics.** Tc ≈ 5.8 K from R(T) (A-01) and a thickness of about 128 nm (A-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The "current-direction asymmetry" is the width of a point-symmetric hysteresis loop (B-03, C-05, C-07, F-01)

The central observation is that the CCR traces show a "pronounced diode-like, nonreciprocal transport response" (p. 4; Abstract). Read from the paper's figures at 300 dpi (±0.4 mA), Fig. 4a gives switching currents of +12.1 mA (forward sweep, positive polarity) and −12.0 mA (backward sweep, negative polarity), and return currents of −2.0 and +2.1 mA. The polarity parameter (I_c+ − |I_c−|)/(I_c+ + |I_c−|) is then 0.004 ± 0.023. Fig. 4c (NbN) gives +11.6 and −12.1 mA, and Fig. 1c gives +17.0 and −17.0 mA (0 T) and +12.0 and −12.0 mA (0.5 T). The loops are symmetric under I → −I with the sweep reversed. The authors could reply that by "asymmetry" they mean the separation of the forward (I+) and backward (I−) branches, which Eq. 1 (one sweep) and p. 8 ("separation of the positive and negative branches") support; but that quantity is the hysteresis, and the sentence under review says the switching currents "differ between the two current polarities" and calls the response "nonreciprocal", which the figures do not show. The paper concedes on p. 8 that the response is not direct evidence of a polarity difference, yet the Abstract, the Fig. 1 caption and the Conclusion keep the wording "asymmetry" and "nonreciprocal". The traces labelled I+ and I− are the forward and backward sweep legs (figure legends), and the difference between them is hysteresis. η in Eq. 1 (p. 8) is built from the switching current of one leg and the return current of the same leg, so η = (I_sw − I_r)/(I_sw + I_r) and takes the values 0.72 and 0.17 for a loop with no polarity difference. A diode effect is defined as I_c+ ≠ |I_c−| (the paper's own Introduction; C-002) and is tested by comparing the two polarities, both for the switching and for the return currents (C-001). The paper's own physical argument, that P = I²R is even in I (D-03), predicts a symmetric response, which is what the data show. The consequence is that the claim that heating generates "apparent diode-like transport" (F-01) is not shown: what is shown is a thermally sensitive hysteresis. The narrower form that stands is that the width of the I-V hysteresis depends on the cryostat. What would resolve it: the raw sweeps with I_c+, |I_c−|, I_r+ and |I_r−| and uncertainties, sweeps from zero in each polarity and in both orders, and, in a field, a field-reversal test.

### 3.2 Major

#### I-2: The two cryostats are not shown to differ only in thermalization (C-01, C-02, D-01, D-04)

The thermal interpretation rests on the comparison of Fig. 4a and 4b. Between them the switching current drops from 12.1 to about 4.0 to 4.2 mA and the resistive slope from 7.5 to 2.8 Ω at the same nominal 4.5 K, and the Tc and the sample temperature in the 14 T system are never shown. If I_c ∝ (1 − T/Tc)^n with n = 1 to 2, a threefold lower switching current corresponds to an effective sample temperature of 5.0 to 5.4 K against the nominal 4.5 K (calculation, Tc = 5.8 K; a hypothesis). Better cooling of a given film would not lower its switching current. The "improved thermalization" is shown by a schematic (Fig. 5), by nominal cooling capacities that favour the CCR, and by a simulation that does not model either (I-4). No sweep-rate or bath-temperature dependence, power balance or change of the thermal link in one cryostat is given. The estimated dissipation at switching is about 1 mW (12.1 mA squared times 7.5 Ω), enough to heat a poorly linked film, which makes the thermal reading plausible: the hot-spot picture also predicts the narrower loop with a better link (C-005). Alternatives not excluded: a different sample temperature or contacts, different electronics, intrinsic weak-link hysteresis. A narrower statement stands: the hysteresis of the Mo loop is much narrower in the 14 T system, which is consistent with a thermal origin. What would resolve it: R(T) and I-V of the same film at the same thermometer temperature in both systems, with the sweep rate, bath temperature and thermal link varied.

#### I-3: The NbN reference is uncharacterized and is not compared like for like (C-08, C-09, C-10, D-07)

The NbN film has no growth details, Tc, R(T), thickness method or structure (Sec. 3.2.4). Its absence of oxide weak links is asserted ("highly stable against oxidation under the present conditions"). The CCR trace (10 K, ±20 mA, both sweep legs) shows a hysteretic loop. The 14 T trace (Fig. 4d) is at 12 K, over ±4 mA, for the forward leg only, and is a smooth curve with no switching; η has no switching or return current to use (calling it zero is a convention for a trace without hysteresis, not a measurement), and hysteresis cannot be judged from one sweep direction. The 10 K and 12 K temperatures are stated in the captions, but the conclusions treat the two traces as one comparison. Sec. 2 states the two sets of measurements were made "under identical electrical conditions". What stands: a second material shows hysteretic loops in the CCR. What would resolve it: NbN Tc, R(T) and structure, and both legs over the same range at the same T/Tc in both systems.

#### I-4: The thermal simulation does not model the experiment (D-05)

The Energy2D calculation uses room-temperature material constants, an imposed 0 to 50 °C gradient and no Joule source, and it does not model helium vapour (Sec. 3.2.5, p. 9). The two cases it compares are not the two cryostats, and its time scale (minutes) cannot come from the layer constants listed, since the through-thickness relaxation of the layers is milliseconds to about 0.5 s at room temperature (calculation from the p. 9 constants); it is set by a model geometry and boundary conditions that the paper does not state. The paper calls it "qualitative" but concludes that the simulations "reproduce the distinct equilibration dynamics" and link the response to thermalization (p. 11). The statement that survives: adding a convective path speeds equilibration in a toy model. What would resolve it: a model with 4 K constants, the measured power and the interface conductances, compared with a measured time.

#### I-5: No genuine diode effect is examined (F-02)

The conclusion that the data "establish thermalization as a critical experimental parameter for identifying genuine superconducting diode effects" requires a case where a real diode effect is measured under the two conditions. None is. The data show that the hysteresis of two films depends on the cryostat, which supports care that diode measurements already take (C-001; F-03). What would resolve it: the same comparison on a sample with an established I_c+ ≠ |I_c−|.

## 4. Minor and cosmetic points

- A-02: the Tc enhancement is attributed to disorder, microstructure and strain without a measurement of any of them; impurity oxygen is shown to be present by the paper's own XRD.
- A-04, A-05: the XRD wavelength and incidence angle are not stated and no reference patterns are given; Fig. 3a labels the strongest peak (≈ 18°) as MoO₂, while the text says "The prominent diffraction peaks are attributed to crystalline Mo" (Contradicted, Minor).
- A-06: one weak Raman hump near 821 cm⁻¹ on a steep background, cited to [31], whose abstract concerns MoO₂ nanosheets as SERS substrates; the 995–1000 cm⁻¹ MoO₃ band (C-003) is not seen. The text says Raman "confirms" MoO₃.
- A-07, E-01, E-02: the oxide is not located between grains; the weak-link picture of Fig. 2 is a drawing, and the caption of Fig. 2 states a role for weak links that the Conclusion leaves open. Sec. 3.2.3 calls the SEM structure "uniform granular" and then "patchy".
- E-03 (re-rated Minor in Phase 7): the Conclusion's inference that the response is "not solely" intrinsic is hedged and stands once the caveat of I-2 is added.
- B-05: the caption of Fig. 1c claims a field-dependent nonreciprocal response; the polarity parameter is 0.00 ± 0.02 at 0 T and at 0.5 T, and no field reversal was made.
- D-06: the stated cooling capacity of the RDK-101D (1–1.5 W) could not be checked (Cannot Evaluate).
- F-04: the 2007 Hu et al. proposal is cited as [15]; the matching entry is [27].
- Fig. 1b, 2b and 4a appear to show the same trace, not stated as replotted; the caption of Fig. 2b mentions two branches and shows one.
- The film geometry is not given, yet "J_C" and "J_sw" are used for what the figures plot as current; the same symbol "Jsw" is used for the intrinsic and the observed value (p. 8, p. 11); the text says the heat-removal pathways are "described in the experimental section", where they are not.
- Other introductory citations look misplaced from their titles ([4, 5] for the p-n diode, [11] for chiral conductors); records for [23] and [25] carry correction notices on which no claim rests.
- No uncertainty is given on Tc, the switching currents, η or the thickness, and the step of 1 mA is about a quarter of the 14 T switching current. No data or code statement is made.

## 5. Concerns raised at intake

Not applicable: this was a standard review with no concerns given.

## 6. References

- [31] (Raman assignment): abstract only; the source concerns MoO₂ nanosheets for SERS; Could not access (the abstract does not settle whether the full text gives MoO₃ bands). The assignment is supported by C-003 (full text) for one band.
- [32], [33] (basis of the electrothermal argument): records match; neither was opened (Could not access). The review's confidence in the hot-spot picture rests on C-005 (abstract).
- [34] (Energy2D): abstract opened in Phase 7 (C-008); it presents the Energy2D teaching tool. [35]–[37] (constants): records match; not opened.
- The other 31 references are background in the Introduction. All 37 records exist and match; two ([23], [25]) carry corrections; [2] and [7] print no year; [15] and [27] are interchanged in one sentence.

## 7. Methods

Sound: the I-V loops are clear, shown over the same range for Mo in both cryostats, and the field dependence of the switching current behaves as expected. The thickness is measured by cross-section. Gaps (Topics 1 to 7 of `05_methods.md`): the definition of nonreciprocity (Topic 1), the thermometry and comparability of the cryostats (Topic 2), the lack of a power balance or any sweep-rate or bath-temperature dependence (Topic 3), the NbN reference (Topic 4), the simulation (Topic 5), phase identification (Topic 6), and the absence of uncertainties, geometry, data and replicates (Topic 7).

## 8. What would settle the open questions

The smallest set that would resolve the Critical finding (I-1) and the central Major findings (I-2, I-3):
1. The raw sweeps of Mo and NbN in both cryostats with I_c+, |I_c−|, I_r+, |I_r−| and uncertainties, from sweeps in both orders and from zero in each polarity (resolves I-1).
2. R(T) and I-V of the same film, contacts and thermometer position in both cryostats (resolves the comparability in I-2).
3. I_sw and I_r against sweep rate and bath temperature, with the dissipated power, in the CCR, and with the thermal link changed in one cryostat (for example exchange gas) (tests the thermal origin in I-2).
4. NbN characterization (Tc, R(T), structure) and I-V over the same range and both legs in both systems at the same T/Tc (I-3).

Further: a 4 K thermal model with the Joule source (I-4); the same comparison on a film with an established diode effect (I-5); XRD with wavelength and reference patterns, Raman at stated power and cross-sectional TEM (Minor points).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: pronounced hysteresis below Tc | established |
| B-03: switching currents differ between the polarities (diode-like, nonreciprocal) | contradicted |
| C-01: the 14 T trace is nearly symmetric, the asymmetry suppressed | established in part (the hysteresis loop is narrower; both loops are symmetric) |
| C-02: improved thermalization in the 14 T system | established in part (plausible, not measured) |
| D-01: the environment dependence is electrothermal | established in part |
| D-02: switching and return in the hot-spot picture | established |
| D-04: the asymmetry arises from sweep history and boundary conditions | established in part |
| D-07: suppression plus NbN indicates electrothermal influence | established in part |
| F-01: electrothermal effects generate apparent diode-like transport | established in part (hysteresis, not polarity asymmetry) |
| F-03: the need to distinguish thermal switching from intrinsic nonreciprocity | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc ≈ 5.8 K, far above bulk 0.9 K | 1 | Supported | — | Medium |
| A-02 | Tc enhancement reflects disorder, microstructure, strain | 2 | Partially Supported | Minor | Medium |
| A-03 | Film thickness about 128 nm | 1 | Supported | — | High |
| A-04 | XRD shows coexisting Mo and oxide phases | 2 | Partially Supported | Minor | Medium |
| A-05 | Prominent XRD peaks are Mo | 1 | Contradicted | Minor | High |
| A-06 | 821 cm⁻¹ Raman hump is MoO₃ [31] | 1 | Partially Supported | Minor | Medium |
| A-07 | XRD, Raman, SEM give consistent evidence of inhomogeneity | 2 | Partially Supported | Minor | Medium |
| B-01 | Diode effect = direction-dependent critical currents | 1 | Supported | — | High |
| B-02 | Pronounced hysteresis below Tc | 1 | Supported | — | High |
| B-03 | Switching currents differ between polarities (nonreciprocal) | 2 | Contradicted | Critical | High |
| B-04 | Hysteresis persists in field | 1 | Supported | — | High |
| B-05 | Polarity asymmetry evolves with field | 2 | Unsupported | Minor | Medium |
| B-06 | Critical current falls with field | 1 | Supported | — | High |
| C-01 | 14 T trace is nearly symmetric, asymmetry suppressed | 2 | Partially Supported | Major | Medium |
| C-02 | 14 T system thermalizes the sample better | 2 | Partially Supported | Major | Medium |
| C-03 | η falls from 0.71 to 0.16 | 1 | Supported | — | Medium |
| C-04 | 77.5% (4.4-fold) reduction | 1 | Supported | — | High |
| C-05 | η quantifies the diode-like shift | 2 | Partially Supported | Major | High |
| C-06 | NbN is hysteretic in the CCR | 1 | Supported | — | High |
| C-07 | NbN is nonreciprocal in the CCR | 2 | Contradicted | Major | High |
| C-08 | NbN has no oxide weak links | 2 | Unsupported | Major | Medium |
| C-09 | NbN η falls from 0.84 to zero | 2 | Partially Supported | Major | High |
| C-10 | NbN measured under identical electrical conditions | 1 | Contradicted | Major | High |
| D-01 | Environment dependence is electrothermal | 2 | Partially Supported | Major | Medium |
| D-02 | Hot-spot description of switching and return | 1 | Supported | — | Medium |
| D-03 | P = I²R is polarity independent | 1 | Supported | — | High |
| D-04 | Asymmetry from sweep history and boundary conditions | 2 | Partially Supported | Major | Medium |
| D-05 | Simulation reproduces equilibration dynamics | 2 | Unsupported | Major | High |
| D-06 | CCR nominal cooling capacity 1–1.5 W | 1 | Cannot Evaluate | Minor | Low |
| D-07 | Suppression plus NbN shows electrothermal influence | 2 | Partially Supported | Major | Medium |
| E-01 | Oxide barriers form natural Josephson weak links | 2 | Unsupported | Minor | Medium |
| E-02 | Fig. 2: weak links play a role in the nonreciprocal response | 2 | Unsupported | Minor | Medium |
| E-03 | Response not solely intrinsic weak-link or diode mechanism | 2 | Partially Supported | Minor | Medium |
| F-01 | Electrothermal effects generate apparent diode-like transport | 2 | Partially Supported | Major | Medium |
| F-02 | Thermalization is a critical parameter for genuine SDE | 2 | Partially Supported | Major | Medium |
| F-03 | Need to distinguish thermal switching from nonreciprocity | 1 | Supported | — | Medium |
| F-04 | Hu et al. 2007 proposal, cited as [15] | 1 | Partially Supported | Cosmetic | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Wu, Y. Wang, Y. Xu, P. K. Sivakumar, C. Pasco, U. Filippozzi, S. S. P. Parkin, Y.-J. Zeng, T. McQueen, M. N. Ali, Realization of the field-free Josephson diode, arXiv:2103.15809 (2021) | full_text | confirmed |
| C-002 | M. Nadeem, Superconducting Diode Effect: Fundamental Concepts, Material Aspects, and Device Prospects, arXiv:2301.13564 (2023) | full_text | confirmed |
| C-003 | O. de Melo et al., Properties of MoO2 and MoO3 films prepared from the chemically driven isothermal close space vapor transport technique, arXiv:2104.10245 (2021) | full_text | confirmed |
| C-004 | H. Wu et al., Ultrathin Molybdenum Dioxide Nanosheets as Uniform and Reusable Surface-Enhanced Raman Spectroscopy Substrates with High Sensitivity, Small 14, 1802276 (2018) | abstract | confirmed |
| C-005 | W. J. Skocpol, M. R. Beasley, M. Tinkham, Self-heating hotspots in superconducting thin-film microbridges, J. Appl. Phys. 45, 4054 (1974) | abstract | confirmed |
| C-006 | A. V. Gurevich, R. G. Mints, Self-heating in normal metals and superconductors, Rev. Mod. Phys. 59, 941 (1987) | metadata | unverified |
| C-007 | J. Viña, M. T. González, M. Ruibal, S. R. Currás, J. A. Veira, J. Maza, F. Vidal, Self-heating effects on the transition to a highly dissipative state at high current density in superconducting YBa2Cu3O7-δ thin films, Phys. Rev. B 68, 224506 (2003) | metadata | unverified |
| C-008 | C. Xie, Interactive Heat Transfer Simulations for Everyone, The Physics Teacher 50, 237 (2012) | abstract | confirmed |
| C-009 | J. Hu, C. Wu, X. Dai, Proposed Design of a Josephson Diode, Phys. Rev. Lett. 99, 067004 (2007) | metadata | unverified |
| C-010 | G. Hu et al., Tunable zero-field superconducting diode effect in two-dimensional ferromagnetic/superconducting Fe3GeTe2/NbSe2 heterostructure, Nano Research 18 (2025) 94907068 | metadata | unverified |
## Appendix C: Limits of this review

- No supplementary material exists or is referred to. The paper has no data or code statement, so the traces could be read only from the figures (300-dpi raster images, drawn as straight-line segments); every current read from a plot carries about ±0.4 mA, and the conclusion of I-1 depends on such readings (the differences it rests on are the absence of a polarity difference within ±0.6 mA of 24 mA).
- The paper's references [32] and [33] (the cited basis of the electrothermal argument) and [35]–[37] were not opened ([34] only at the abstract level); [31] was read at the abstract level only. The hot-spot picture was checked against the abstract of C-005 and not its full text.
- The manufacturer's datasheet for the CCR cold head could not be opened (D-06 is Cannot Evaluate).
- Statements about typical low-temperature thermal conductivities and about native oxides on NbN and Mo are recollections, not opened sources, and are marked as such where they appear.
- The effective-temperature estimate (I-2) and the heat-balance estimate (Topic 3) assume a power-law dependence of the switching current on temperature and a fully normal film at switching, and are hypotheses.
- Citation verification is partial: C-006, C-007, C-009 and C-010 were confirmed at the level of the bibliographic record only.
- Phase 7 was done in a separate agent context (see `07_verification.md`).
