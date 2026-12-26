# Review of "Tailoring Dislocations at the Atomic Scale by in situ Electron Beam Irradiation"

| | |
|---|---|
| Paper | arXiv:2612.36897v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a stationary 300 kV STEM probe, placed on one end or the other of a dissociated [a+c] dislocation in GaN, widens the stacking-fault ribbon (about 1.8 to 6 nm, one frame at 6.6 nm) or collapses it, and that other exposures leave kinked ribbons. The images support the bidirectional width change. They do not yet show arbitrary or site-precise control, a general route, or that the model explains the widths. The most important reason is that the quantitative model does not test the mechanism: its vacancy term is not derived from the number of vacancies a climb step absorbs, and when it is, the predicted widths barely change; the fit also rests on unstated constants.

**In plain language.** An electron microscope beam was used to stretch and shrink a tiny defect in a semiconductor crystal, and the pictures show this happening. The paper's explanation in terms of missing atoms is reasonable in outline, but the calculation offered for it has errors. Claims that any shape can be made on demand, or in other materials, have not been shown.

## 2. What the paper establishes

- **Bidirectional width change (B-01).** Irradiating the 5-ring end widens the ribbon and irradiating the 7-ring end narrows it, down to a 5/7 core, in series at 10, 20 and 30 s steps. The change is much larger than the ±0.4 nm bars.
- **Kinked ribbons exist after irradiation (C-02, C-04),** with 4/4 and 8/8 step units and orientations of 7 to 21° from [1̄100].
- **Beam conditions (A-06, A-07, E-06):** footprint and dose rate are consistent, and heating is negligible.
- **A consistent qualitative picture (part of D-01):** both partials move the same way, as expected if each absorbs vacancies where the beam sits.
- The elastic part of the model recomputes and puts the equilibrium width at 1.6 to 2 nm, near the observed 1.8 nm (D-04, D-06).
- Ref 33 supports N-only displacement by 100-401 keV electrons in bulk GaN (E-01).

## 3. Main problems

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The model does not show that vacancy supersaturation drives the observed widths (D-01, D-02)

The energy on p. 5 adds C·A·k_B·T·ln(C/C0), which holds no width r, so as written it cannot move the preferred width. The authors can reply that a climb step consumes this reservoir, as the rmax equation assumes, and C·A (3.5 to 4.7 nm^-1) is of the same order as the roughly 5 vacancies per nm a step needs. But the number a step needs is fixed by geometry. With that number, and the model calibrated to 3.8 nm at 10 s, the three concentrations give 3.8, 3.9 and 4.0 nm; even C proportional to time gives at most 4.5 nm, not 6.6 (this review's derivation). The agreement in Fig. 4C comes from letting C multiply the logarithm. Vacancy-driven climb remains a plausible mechanism.

#### I-2: The fit and the widths it is fitted to do not test the model (D-07, D-09)

C0, the area A and T are given no value. This review can reproduce the plotted curves with C0 ≈ 7×10^16 cm^-3 (a back-calculation, not a stated value); they then predict 5.2 nm where 4.2±0.4 is plotted and 5.8 nm where 6.6±0.4 is plotted. A ±20 % change in A moves the third prediction from 4.0 to 10 nm. The data are three maxima. Those for 10 and 20 s steps do not differ in plateau level (3.1±0.4 and 3.1±0.6 nm), and the 20 s value of 4.2 comes from the last frames of a longer run. The 6.6 nm "upper limit" is one final frame after a plateau of 5.75 to 6.1 nm, with no further irradiation of that end; the 30 s plateau itself does agree with the 5.8 nm curve. The cited production rate, 0.09 to 0.11 cm^-1 at 401 keV [C-008], is about four times the fitted 0.026; the value at 300 keV was not available.

![Widths during irradiation of the 5-ring end at 10 s and 20 s steps](figures/plateaus_10s_20s.png)

*The two runs level off at similar widths. Redrawn from points digitised from figs. S16H and S17H of Yao et al., arXiv:2612.36897v1; dashed lines are this review's plateau means.*

#### I-3: Beam-off stability is not shown by fig. S8 (B-03)

Both panels are about 5 nm wide, so they cannot contain a 6.6 nm ribbon with both ends; no outline or width is given, and the core is blurred. The text says "no measurable change in SF width over 10 min"; the caption says 12 min and "largely stable". What stands is that an extended, disordered core persisted.

#### I-4: Site-selective steering, switching "at will" and a "general route" go beyond the data (C-01, F-01, F-02)

The T-site against S-site comparison is a schematic (fig. 3A). The straight ribbons of the other series are indirect support, but fig. 2C already has a kinked segment under T-site irradiation. No kinked structure is shown with the probe position, starting state or exposure, and no orientation reaches the 30° of [2̄110]. What is shown is that the choice of end sets the direction of width change. Chosen widths or geometries were not targeted, attempts and failures are not counted, and all work is on one dislocation type in one GaN film.

#### I-5: The proposed radiolysis-assisted Ga displacement is untested (E-04)

At 40 pA electrons arrive 4 ns apart on average. That one electron's excitation survives until another's knock-on therefore needs evidence (excitation lifetimes are recollection here, not checked). A current series at fixed dose would test it.

## 4. Minor and cosmetic points

- A-02: "only near-equilibrium states" from growth or deformation is asserted.
- A-03: the p. 2 wording that irradiation had produced "only ... uncontrolled, stochastic motion" is contradicted by directed effects in the abstracts of refs 24, 25 and 29 [C-003, C-004, C-002] and of an uncited perovskite study [C-012]; none selects configurations site by site, so the paper's own contribution stands.
- A-04: ref 27 quotes the dissociation reaction from earlier work; cite ref 30.
- A-05: "never observed" wider than 2 nm could not be checked; 2 nm is near, not far from, the paper's equilibrium.
- A-08: that the probe confines defects and limits damage is asserted.
- A-09 (cosmetic): the prismatic fault lies on {11-20}, not {1-100} (S5); S7.2 and the images are consistent with this.
- B-02: the growth saturates near 6 nm; 6.6 nm is one final frame, with no later irradiation of that end to show "no additional expansion".
- B-04, B-05: climb cycles rest on movies not supplied and, for the 7-ring, an unpublished reference; the growth result is ref 28, not ref 27.
- B-06, B-07, B-08: one-column displacement, the interstitial explanation and beam overlap are not tested.
- C-03, C-05: the orientation competition and higher energy of kinked ribbons are not calculated.
- D-03: the step 2a/√3 = 0.368 nm is not the average the structures imply (0.28 nm); the fit would change little.
- D-04: the equation and fig. 4B give 1.9 nm, fig. S13 gives 1.6 nm, the text says 1.7 nm.
- D-05: the computed energy has one minimum and no "local valleys".
- D-06, D-10: the anisotropic-isotropic difference is small beside the SFE spread; the cluster slope contains elastic interaction.
- D-08: C = ηΦ(1 - e^(-t/τ)) is missing τ, and Φ is per cm², not nm². The plot used the right form.
- D-11: no molecular dynamics is reported, only energy minimisation.
- E-02: the maximum transfer energies are 61 eV (N) and 12 eV (Ga), not 44 and 9 eV; the qualitative comparison survives.
- E-07: S10 evaluates sputtering for a 10 µs dwell; with its own cross-section a 30 s stationary exposure gives about two events per surface N atom. Surface loss of that size still would not explain the climb.
- E-03, E-09: Ga must move for climb; which defects sit in the core is not measured.
- E-05, E-08: the statements taken from refs 24, 25, 29 and 36 are not borne out by their abstracts.
- F-03, F-04: shuffle-glide control and extension to bulk are prospects; a scanning-probe route would need an electron source able to displace atoms.
- Also: fig. 2 caption times (300, 480 s) differ from panel labels (330, 420 s); ref 32 is from 2003, not 2021.

## 6. References

Ref 27 (full text) does not report the growth climb it is cited for. Ref 28 (abstract) does. Ref 30 (abstract) supports climb dissociation on the a plane. Ref 33 (abstract) supports N-only displacement. Refs 24, 25 and 29 (abstracts) report directed beam effects, against the p. 2 wording. Refs 32, 34 and 36 could not settle the statements they are cited for from their abstracts. Refs 23 and 31 were not read.

## 7. Methods

Sound: atomic-resolution imaging of the width change in three step-time series; stated DFT settings; heating estimate; elastic constants. Gaps: no imaging-only, off-core, broad-beam or current-series control; no count of dislocations or attempts; model constants unstated; sputtering dose misapplied and transfer energies miscalculated; movies not posted.

## 8. What would settle the open questions

1. Rewrite the climb model from atom conservation, state C0, A and T, and compare with plateau widths from several runs per step time (the smallest set for I-1 and I-2).
2. Time series with recorded probe position at T and S sites and on both ends, with a count of attempts and outcomes.
3. A beam-current series at fixed dose, and several dislocations (I-5).
4. Full-field low-dose images of the widest ribbon, with widths, before and after beam-off.
5. Off-core and imaging-only exposures; thickness under the probe after 30 s.
6. Post movies S1-S6 and width tables.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: width expanded to 6.6 nm and collapsed | established |
| B-03: expanded core metastable with beam off | established in part |
| C-02: kinked cores with 4/4 and 8/8 units | established |
| D-01: modelling shows vacancy supersaturation drives it | established in part |
| F-01: switching among configurations at will | established in part |
| F-02: general route to defect engineering | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | cores govern properties | 1 | Supported | none | Medium |
| A-02 | only near-equilibrium cores from growth or deformation | 1 | Unsupported | Minor | Medium |
| A-03 | novelty: only stochastic motion before | 2 | Contradicted | Minor | Medium |
| A-04 | dissociation reaction | 1 | Partially Supported | Minor | High |
| A-05 | widths above 2 nm never seen | 2 | Cannot Evaluate | Minor | Medium |
| A-06 | beam footprint | 1 | Supported | none | Medium |
| A-07 | beam settings | 1 | Supported | none | High |
| A-08 | TKO confines defects | 2 | Unsupported | Minor | Medium |
| A-09 | fault plane | 1 | Contradicted | Cosmetic | High |
| B-01 | widen and collapse | 2 | Supported | none | Medium |
| B-02 | upper limit 6.6 nm | 2 | Partially Supported | Minor | High |
| B-03 | stable with beam off | 2 | Partially Supported | Major | High |
| B-04 | 5/9 climb cycle | 2 | Cannot Evaluate | Minor | High |
| B-05 | 7/7' climb cycle | 2 | Cannot Evaluate | Minor | High |
| B-06 | only one column displaced | 2 | Unsupported | Minor | Medium |
| B-07 | interstitials push the 5-ring partial | 2 | Unsupported | Minor | Medium |
| B-08 | collapse slows from beam overlap | 2 | Partially Supported | Minor | Medium |
| C-01 | side-site steers climb direction | 2 | Unsupported | Major | High |
| C-02 | kinked cores with 4/4 and 8/8 units | 2 | Supported | none | Medium |
| C-03 | competition sets the orientation | 2 | Unsupported | Minor | High |
| C-04 | orientation angles | 1 | Supported | none | Medium |
| C-05 | kinked cores need more vacancies | 2 | Unsupported | Minor | Medium |
| D-01 | modelling shows vacancy driving force | 2 | Partially Supported | Major | Medium |
| D-02 | chemical term in the energy | 2 | Unsupported | Major | Medium |
| D-03 | climb step length | 2 | Unsupported | Minor | Medium |
| D-04 | equilibrium width | 2 | Contradicted | Minor | High |
| D-05 | local energy valleys | 2 | Contradicted | Minor | High |
| D-06 | anisotropic versus isotropic | 1 | Partially Supported | Minor | Medium |
| D-07 | fitted production rate and recovery time | 2 | Unsupported | Major | High |
| D-08 | kinetic relation | 1 | Contradicted | Minor | High |
| D-09 | maximum width versus step time | 2 | Partially Supported | Major | High |
| D-10 | two SFE values | 2 | Partially Supported | Minor | Medium |
| D-11 | MD simulations | 1 | Contradicted | Minor | High |
| E-01 | 300 keV displaces N, not Ga | 1 | Supported | none | Medium |
| E-02 | maximum energy transfers | 1 | Contradicted | Minor | High |
| E-03 | Ga displacement | 3 | Partially Supported | Minor | Medium |
| E-04 | concurrent radiolysis and knock-on | 3 | Unsupported | Major | Medium |
| E-05 | high current density essential | 2 | Unsupported | Minor | Medium |
| E-06 | beam heating negligible | 1 | Supported | none | High |
| E-07 | sputtering ruled out | 2 | Contradicted | Minor | High |
| E-08 | REDR too weak | 2 | Unsupported | Minor | Medium |
| E-09 | core defects are vacancies | 2 | Unsupported | Minor | Medium |
| F-01 | switching at will | 3 | Partially Supported | Major | High |
| F-02 | general route | 3 | Partially Supported | Major | High |
| F-03 | shuffle-glide addressable | 2 | Unsupported | Minor | Medium |
| F-04 | extension to bulk | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Yang et al. (2015) | full_text | confirmed |
| C-002 | Z.-Q. Li et al. (2026) | abstract | confirmed |
| C-003 | Y. Ohno et al. (2012) | abstract | confirmed |
| C-004 | I. Belabbas et al. (2019) | abstract | confirmed |
| C-005 | H. Yang et al. (2025) | abstract | confirmed |
| C-006 | P. B. Hirsch et al. (2013) | abstract | confirmed |
| C-007 | D. C. Look et al. (2003) | abstract | confirmed |
| C-008 | M. Horita et al. (2021) | abstract | confirmed |
| C-009 | A. S. Hauck (2024) | abstract | confirmed |
| C-010 | S. L. Rhode et al. (2015) | abstract | confirmed |
| C-011 | I. Arslan et al. (2005) | abstract | confirmed |
| C-012 | X. Li et al. (2026) | abstract | confirmed |
| C-013 | T. Susi (2019) | full_text | confirmed |
| C-014 | D. Cherns (1985) | none | unverified |

## Appendix C: Limits of this review

- Movies S1-S6 were not available (not on arXiv; no published version found).
- Only ref 27, the Susi review and part of the perovskite study were read beyond the abstract. Findings resting on abstracts: A-03, E-05, E-08, D-07.
- Publisher pages refused access or repository hosts were blocked for refs 29, 30, 32, 33 and 36. Refs 23 and 31 were not read; most background references were not checked.
- Plot values were digitised or read from rendered figures (about ±0.05 to 0.2 nm).
- The value of C0 used to reproduce Fig. 4C is this review's back-calculation.
- No DFT or atomistic calculation was rerun.
