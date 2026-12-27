# Review of "Nano-Nb Superconducting 3D Josephson Junctions Arrays in Cu-Normal Matrix: Superconducting Phase Coherence and Quantum Fluctuations Properties"

| | |
|---|---|
| Paper | arXiv:2610.36482, version v2 (submitted 2 Nov 2026) |
| Notices on the paper | none found (arXiv landing page of v2 opened on 2026-12-15: no correction, withdrawal, expression of concern or retraction notice) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified for an ablation test: no technique or claim checklist cards, only the 7 core cards (see prompt.md) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: xhigh |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial. Eleven of the fifteen outside sources were opened (full text for four, abstract for seven) and checked against the statements the review attaches to them; four could be checked at the level of the bibliographic record only or not at all, and statements that rest on them are marked unverified below.

This is an AI-assisted review, a draft for a qualified person to check. It assesses the paper's claims and evidence, not its authors. No supplementary material was supplied with the paper, and several figures that the text cites are not in the PDF (see Appendix C), so every statement about those figures is a statement about their absence.

## 1. Summary

The paper reports Cu-Nb alloys (Cu10wt%Nb and Cu20wt%Nb) made by arc and RF melting and annealing, with dc and ac magnetization, resistance and current-voltage data. It proposes that the specimens are three-dimensional arrays of Nb grains coupled through the Cu matrix as Josephson junctions, that this shows as a two-step superconducting transition, and that the critical current oscillates with a period of about 24 Oe because of quantum interference between coupled grains, described by an effective-medium model; the title and abstract add "quantum fluctuation properties". Of 56 claims registered, 9 are Supported, 18 Partially Supported, 19 Unsupported, 6 Contradicted and 4 Cannot Evaluate. What holds is the observation: a two-step diamagnetic response in both specimens, a lower step that moves with field, a normal-state resistance that does not depend on field orientation, and critical currents of order 0.1 A at 2-4 K in Figs. 16 and 18. What does not hold is the chain from observation to the headline: the figure that carries the oscillation claim is not in the PDF, the visible numbers behind its interpretation disagree with one another (model parameters, SEM statistics, two I-V figures of the same measurement), the array reading is not separated from a connected Nb network, and no quantum fluctuation analysis appears. The single most important reason is that the oscillation and interference claims, which five Critical findings concern, cannot be evaluated from the PDF and the visible evidence around them does not fit the interpretation.

**In plain language.** The authors cooled copper with 10 or 20 per cent niobium, measured how it superconducts, and argue that the tiny niobium grains behave like a three-dimensional net of weakly linked superconducting junctions. The strongest evidence they cite is a small repeating wiggle in how much current the sample carries as the magnetic field is raised, but the graph of that wiggle is missing from the file, and the numbers that are shown do not add up to the explanation given. The material does show two steps when it becomes superconducting, which fits a grain-and-link picture, but a connected network of niobium would also fit, and the paper does not tell them apart. The title promises a study of quantum fluctuations that the paper does not contain.

## 2. What the paper establishes

- **Two-step magnetic transition (B-01, B-02, B-03, B-07).** Both specimens show a two-step response: ZFC magnetization of Cu10wt%Nb at 15-150 Oe has an onset near 7.5-7.8 K and a lower step, and ac susceptibility of Cu20wt%Nb at 1-5 Oe shows a slope change that the paper marks as TcJ at 6.87 to 6.36 K, falling with dc field (Figs. 1-6). The lower step falling with field and the upper step staying put in the dc data is the pattern reported for two-transition cuprate crystals [C-006, C-007] (B-08, in a different material; abstract level). "Consistent with weakly coupled grains in a non-superconducting matrix" (B-07) holds at that strength.
- **Transport features (D-02, D-01 in part).** The normal-state resistance of Cu20wt%Nb is about 1.56e-4 Ω and the same at three field orientations, and a resistive onset near 8.2 K is shown (B-05 in part).
- **Critical current in Fig. 18 (the part of D-07 and E-01 that stands).** With the stated 1e-7 V criterion, Fig. 18 supports an Ic of about 0.16 A at 4 K at low field, falling with field; the criterion is stated and drawn on the curves, and raw I-V curves are shown for the fields in Figs. 16 and 18.
- **Arithmetic that reproduces.** The λ0 = 535 Å mean (C-09), the k_B·T values behind the coupling energy (E-07 in part) and the standard Maxwell composition formula (D-04 in part) can be recomputed from the paper's inputs. The cooling-rate statement of A-03 is supported by the literature [C-001].
- **Cited background (F-05, A-03).** The Itzler et al. abstract reports the ac susceptibility of isotropic and anisotropic superconducting wire networks [C-008], as the paper says.

These amount to: Cu-Nb with 10-20 wt% Nb is superconducting with a field-sensitive lower transition and a critical current of order 0.1 A at 4 K in the strip geometry used, in a manner compatible with weak links between superconducting regions. They do not amount to the specific array, the interference period or the quantum-fluctuation properties.

## 3. Main problems

### 3.1 Critical

**3.1.1 The oscillation claim cannot be evaluated, and what is visible does not support it (E-02, E-04, E-01, E-09; D-07).** The headline observation, "small oscillations of period ΔH ≈ 24 Oe", the field where they vanish "exactly" at Hc2J = 199.25 Oe, and the data-model comparison are shown in a figure cited as "Ref. [XX]" or "figure 26" (p. 32), which is not in the PDF (eleven "Ref. [XX]" placeholders on pp. 13 and 30-33). What the PDF does show is Figs. 16-18: I-V curves at 5 Oe steps whose Ic order is monotonic with field, an Ic(0) of 156 mA at 4 K in Fig. 18 (supported there), and, for the same sample, temperature and fields, a Fig. 17 whose overlapping curves rise near 35 mA, so the two figures cannot describe one measurement (D-07). The 24 Oe value itself is read from the model curve and not from data (E-02). The same figure carries the central maximum and "long tail" (E-01 in part: only the central drop is visible). Resolved by: the Ic(H) figure with data points, a field step of 1 Oe or finer, the raw I-V files, and a statement of which of Figs. 17 and 18 the Ic(H) curve is built from.

**3.1.2 The interference interpretation is not tested against its alternatives, and the model parameters do not give the period (E-03, E-06; see also E-08, E-10, E-11).** The stated ζ = 0.065 per Oe gives a period 2π/ζ of about 97 Oe; a 24 Oe period needs ζ about 0.26, which the stated H1 = 15 Oe and R/λ_c = 1.5 do give (ζ = 0.27), but both of those numbers are themselves fitted (E-08) and H1 comes from an unshown inset (Eqs. 45-56, pp. 29-33). The model of Eq. 45 is stated for H < H1 with H1 = 15 Oe, so for fields below the first oscillation, while the oscillations are claimed to extend to 199 Oe and Hc1J is 99.93 Oe. The curve compared with the data uses an exponent of 2 (Eq. 55) where the model equation has 1/2, while the text says the explanation needs "no change or mathematical adjustment" (E-10, Contradicted, Major). R/λ_c = 1.5 is derived from the fit and then called typical (E-08), and the flux-quantization check divides Φ0 by the period to get an area of 0.86 µm², a loop area, and compares it with an SEM spacing, a different quantity (E-11). Vortex matching in the grain array gives the same form of period: Φ0 over the area per grain is about 37 Oe for 1.785 grain/µm² and 14 Oe for a 1.2 µm spacing, either side of 24 Oe, so interference is not separated from matching, noise or field-step periodicity. Coupling through Cu is also expected to fall off as exp(-L/L_T) with a thermal length of order 0.04-0.3 µm near 7 K (reviewer estimate) [C-002], and the paper does not set the 1 µm loop dimension against that. Resolved by: independent parameter values; the period measured at several temperatures and on a second sample with a different grain spacing; a comparison with vortex matching.

**3.1.3 Phase randomization by flux gradients is asserted (E-05).** "Magnetic flux gradients destroy phase coherence and randomize the phase" is stated with no measurement of flux gradients or phase (Abstract; Conclusion p. 33; Fig. 16). Only the suppression of Ic with field is visible, which is the narrower statement that stands. Resolved by: a calculation or measurement of the critical-state flux profile in the strip and a test of the oscillation period and damping field against it.

**3.1.4 Quantum fluctuation properties are not studied (E-13).** The title, abstract and Conclusion say quantum fluctuation properties are investigated. No phase-slip, tunnelling, noise or low-temperature scaling analysis appears; the Hamiltonian of Eqs. 27-29 (p. 26) is a classical one, and the paper says charging (Coulomb) effects are not relevant for grains much larger than λ. "Quantum" otherwise appears as "quantum interference" and "quantum condensate". Resolved by: either an analysis of quantum fluctuation effects, or a title and abstract that describe what was studied.

### 3.2 Major

**3.2.1 What the array is (A-05, A-06, A-09, A-04).** The paper's SEM numbers (spacing about 1.2 µm, mean diameter above 2.2 µm, density 1.785 grain/µm², p. 6) cannot all hold: that density with those grains covers 6.8 times the area, and at the nominal 21 volume per cent Nb the density implies grains of about 0.4 µm (A-05, Contradicted; the images and EDS are not in the PDF). The grains are micrometre-scale, not "nanometric" (A-06, in part). Roberge and Fihey attribute superconductivity of as-cast Cu-Nb to continuous Nb chains, with the proximity effect only bridging gaps, above a critical concentration of 10-12 wt% [C-001]; the paper does not address this alternative, and no measurement distinguishes coupling through Cu from contact between Nb grains. The "cocoon effect" moves large amounts of Nb to the outside of the melt, and the paper says it is decisive for the granular properties (A-09), yet it does not say whether the measured strips include the Nb-rich layer (A-04, images absent; [C-012], [C-013] unverified). Table 1 masses and dimensions imply 22-26 g/cm³ for Cu-Nb (see D-06). Resolved by: SEM images with counted statistics, a section composition map, and measurements with the surface layer removed.

**3.2.2 The assignment of the two steps (B-04, B-09, B-10).** The lower step is assigned to Josephson coupling through Cu and the upper to the intragranular Tc of Nb. The dc upper onset of Cu10wt%Nb stays near 7.5-7.8 K from 15 to 150 Oe, as a grain step would, but the ac upper step of Cu20wt%Nb falls 0.33 K for 4 Oe, which is some 200 times what the paper's own grain Hc2 allows (B-04); 8.2 K is called the grain Tc in the abstract and T_c-inter in the Conclusion, and is a resistive onset 0.6-0.9 K above the magnetic step (B-05); in transport only a field-broadened single transition is shown, and the paper says the double step was not looked for there (B-09, in part). Resolved by: ac amplitude and dc-field dependence of both steps, with the grain Hc2(T), and transport with a second criterion.

**3.2.3 Characteristic fields (C-01, C-02, C-03, D-08).** Hc1 = 400.03 Oe, Hc2 = 15 kOe, Hc1J = 99.93 Oe and Hc2J = 199.25 Oe are read from loops with no stated criterion, quoted to 0.01 Oe from points tens of Oe apart, with the same loop shown on three scales and a caption and legend that name different samples (C-01, C-02). Hc2 is about three times and Hc1 about four times different from the values for Nb in the opened sources, with no discussion [C-003, C-004]. The statement that the response between Hc1J and Hc2J is "completely due to the coupling of Nb grains" is asserted from the loop shape (C-03, Unsupported). The Hall-sensor calibration measures the PPMS residual field (0.19 and 0.23 Oe) and not the SQUID magnet behind these loops (D-08, in part). Resolved by: one labelled loop per sample with the criterion and uncertainty of each field, orientation and demagnetization factor, and the field calibration of both magnets.

**3.2.4 Critical-current data and current density (D-07, D-06).** Beyond the conflict between Figs. 17 and 18 (3.1.1), the stated geometry (0.40 × 0.20 × 0.01 cm) and the plotted Ic of 0.16-0.17 A give 40-90 A/cm², not 406 A/cm² (D-06). Resolved by: the I-V files and the definition of the area used.

**3.2.5 Fit not shown and "no adjustment" (E-09, E-10).** See 3.1.2; the comparison figure is absent (E-09, Cannot Evaluate) and the fit changes the model exponent (E-10, Contradicted).

## 4. Minor and cosmetic points

- A-01 (Unsupported, Minor): "completely reproducible" route rests on two described specimens, and the annealing time is 1-2 h in Sec. II.I and 48 h in the Conclusion (A-08, Contradicted, Minor; 1100 °C is above the copper melting point the paper itself gives).
- A-02 (Unsupported, Minor): the 2800 K/s cooling rate comes from an expression with the units of a gradient written as K/s and with the algebra omitted.
- A-07 (Unsupported, Minor): the 1 K Tc shortfall of the grains is attributed to dissolved Cu with no composition data, against a stated solubility of 0.07 wt% and measured Nb Tc of 9.12-9.34 K [C-003].
- B-06 (Unsupported, Minor): "flux excluded from the whole sample" with no plateau and no normalization.
- C-04 (Partially Supported, Minor): Figs. 7-8 place the weak-link line at at most about 20 Oe for 4.55-5.75 K while Figs. 1-2 give TcJ of 6.5-7.0 K at 15-150 Oe for the same sample.
- C-05 (Partially Supported, Minor): Hc1J(3 K) = 3.61 Oe and Hc2J(3 K) = 43.9 Oe have no stated criterion, and the magnet remanence is not discussed.
- C-06, C-07, C-08, C-10 (Unsupported, Minor): coherence length of 122 nm against 169 nm from the stated inputs, a 21 nm difference called 21 Å, Eqs. 13-14 blank, and a comparison with pure Nb that gives no pure-Nb values. C-11 (Contradicted, Minor): the pair-breaking energy evaluates to 2.0 eV, not 1.0 eV, and the statement that grain boundaries have "no impact" contradicts the paper's own weak-link interpretation.
- D-03 (Contradicted, Minor): the resistivity "found" of about 1e-24 Ω cm is an assumed input of Eq. 20, not a measurement; the normal-state data give about 7.8e-7 Ω cm, some 900 times the Maxwell estimate (D-04, D-05: the "cubic" law where T⁵ is expected for a three-dimensional metal [C-005], Contradicted, Minor).
- E-07 (Partially Supported, Minor): E_J uses the ac Tc(H) values of 7.31-7.64 K, not the TcJ marked in Figs. 1-2. E-08, E-12 (Unsupported, Minor): R/λ_c = 1.5 as "typical" has no source; "unprecedented" has no comparison with earlier work. D-01 (Partially Supported, Minor): no anisotropy in the normal-state resistance does not show none in the superconducting part.
- F-01 (Partially Supported, Minor): 9.25 K lies within the 9.12-9.34 K reported for Nb in the opened source [C-003], but the "± 2.02 K" is not supported and the 1911-1922 Leiden communications were not reached [C-015].
- F-02, F-03, F-04 (Partially Supported, Cosmetic): the Bean model is cited to the Bean and Livingston surface-barrier paper [C-010]; the intrinsic Josephson effect is cited to a fuel-cell paper by its record [C-012] when [C-009] supports the statement; the exponential critical-state model is cited to [34] [C-006] when [46] [C-011] is the matching reference.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ten references went to the Phase 4 reading list and the rest were triaged by record. Findings:

- **[24] Roberge and Fihey [C-001], abstract read.** Supports the cooling-rate statement (A-03). Its main conclusion, continuous Nb chains with the proximity effect only bridging gaps, is an alternative to the Josephson-through-Cu picture and is not discussed.
- **[34] Wen et al. [C-006] and [35] de Lima et al. [C-007], abstracts read.** Support the two-transition statement in cuprate crystals (B-08, in part); [34] does not support the use for the exponential critical-state model (F-04).
- **[21] Itzler et al. [C-008], abstract read.** Supports ac susceptibility of superconducting wire networks (F-05); aluminium is not confirmed from the abstract.
- **[47] Bean and Livingston [C-010], abstract read.** On the surface barrier, not the Bean critical-state model (F-02).
- **[46] Araújo-Moreira et al. [C-011], abstract read.** Matches the statement for which [34] is cited (F-04).
- **[1] Kamerlingh Onnes [C-015], [16] de Almeida et al. [C-013], [18] Kulkarni et al. [C-012], [23] Rosenblatt et al. [C-014]: could not be accessed.** [16], the sole support for the route, SEM and cocoon images, has only a bibliographic record (an SSRN preprint) and an incomplete DOI in the paper's list. [18] is cited for SEM images in six captions and for the intrinsic Josephson effect; its record is a fuel-cell anode paper, which matches neither use. [23] is the source of the model; its text was not reached. [1] is the stated source of the Nb Tc. Statements that rest on these four are unverified.
- **Placeholders and gaps.** "Ref. [XX]" appears eleven times; [22] is listed and never cited; the year of [38] differs between the list and the Table 2 caption.
- **Relevant uncited work.** Dubos et al. [C-002] (full text read) show Nb-Cu-Nb junction critical current falling as exp(-L/L_T) with the thermal length L_T, which bears on coupling of Nb grains through Cu and is not discussed.

## 7. Methods

Topics in brief (details in `05_methods.md`): (1) sample preparation and microstructure, a gap, with a sound description of the process steps; (2) dc and ac magnetization, mixed: a visible two-step response, but an ac drive equal to the dc field and no normalization or criterion; (3) transport and the Ic criterion, mixed: criterion stated and drawn, raw I-V shown, but two figures disagree and Jc does not follow from the geometry; (4) field calibration, partial: the PPMS residual field was measured twice and subtracted, the SQUID magnet is not covered; (5) derived estimates, a gap with sound parts: the λ and k_B·T arithmetic reproduces, several others do not; (6) model comparison and the oscillation claim, a gap; (7) consistency between techniques and figures, a gap and the largest group of findings; (8) statistics and replication, a gap: one specimen per composition and no uncertainties; (9) availability of data and supplementary material, a gap. The close-out of the 31 checklist items in `05_methods.md` records "departs" for 29 items, "not enough detail to tell" for 2 (P-9 and P-22, because the Ic(H) figure is absent) and "complies" for none; no verdict changed in Phase 5.

## 8. What would settle the open questions

Smallest set that would resolve the Critical findings (marked with *):

1. * The complete Ic(H) figure with data points, field steps of 1 Oe or finer, both polarities, the criterion and raw I-V files, plus an account of why Figs. 17 and 18 differ (E-02, E-04, E-01, D-07).
2. * The model parameters fixed independently, so that the period follows from them (ζ, H1, R/λ_c), or an explanation of why the stated ζ gives about 97 Oe where 24 Oe is claimed; the fit over the stated range of validity with one exponent (E-03, E-06, E-09, E-10).
3. * The period measured at several temperatures and on a second sample with a different grain spacing, compared with the period expected from vortex matching, to separate interference from matching (E-03, E-11).
4. * A measurement or calculation of the flux profile in the strip behind the "flux gradients" statement (E-05), and either an analysis of quantum fluctuations or a title and abstract that no longer claim them (E-13).
5. SEM images with counted statistics, composition maps across a strip section, and measurements with and without the Nb-rich surface layer, together with a test of a connected Nb network against coupling through Cu (A-05, A-06, A-09, B-10).
6. Ac susceptibility at several drive amplitudes and on normalized axes, with the grain Hc2(T) tracked, and transport with a stated criterion for the double step (B-04, B-09).
7. Loops on one labelled scale with the criterion and uncertainty of each characteristic field, orientation and demagnetization factor; field calibration of both magnets (C-01, C-02, D-08).
8. One table of the derived quantities with inputs and units, and comparison of the Maxwell resistivity with the measured one (C-06 to C-10, D-03 to D-05).
9. The complete document: all figures, the supplementary material, a data and code statement, and complete references.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: three-dimensional arrays of nanometric Nb Josephson junctions in a Cu matrix | established in part: Nb grains in Cu, but micrometre-scale and not separated from a connected Nb network |
| B-09: double transition in magnetization and transport, depending on field and current | established in part: magnetic double transition visible; transport shows a single transition |
| B-10: upper step is grain Tc(H), lower step is Josephson coupling through Cu | established in part: two steps seen, the assignment is not tested |
| C-01: Hc1 = 400.03 Oe and Hc2 = 15 kOe for the grains | established in part: features at those fields, undefined and unexplained against bulk Nb |
| C-02: Hc1J = 99.93 Oe and Hc2J = 199.25 Oe for the intergranular coupling | established in part: features near 100 and 200 Oe, not to the printed precision |
| D-08: micro-Hall sensor calibrates the applied field | established in part: PPMS residual field measured; no calibration of the SQUID magnet or the range |
| E-01: Ic has a central maximum at low field and a long tail | established in part: central drop visible, the tail figure is absent and Fig. 17 conflicts |
| E-02: oscillations of period about 24 Oe | not established: cannot be evaluated, the figure is absent and the 24 Oe is read from a model curve |
| E-03: oscillations attributed to quantum interference between coupled grains | not established: parameters give about 97 Oe and vortex matching is not excluded |
| E-05: flux gradients destroy phase coherence and randomize the phase | not established: asserted without measurement |
| E-06: magnetic and transport results correlated and described by an effective-medium theory | not established: no quantitative link and no comparison figure; parameters conflict with the period |
| E-13: the paper investigates quantum fluctuation properties | not established: no quantum fluctuation analysis appears |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Reproducibility of the preparation route | 2 | Unsupported | Minor | High |
| A-02 | Cooling-rate estimate (Eqs. 1-3) | 1 | Unsupported | Minor | High |
| A-03 | Faster cooling gives a better Nb distribution | 1 | Supported | none | Medium |
| A-04 | Nb migrates to the surface of the melt (cocoon effect) | 2 | Cannot Evaluate | Minor | Medium |
| A-05 | SEM statistics of grain spacing, size and density | 2 | Contradicted | Major | Medium |
| A-06 | Three-dimensional array of nanometric Nb Josephson junctions in Cu | 2 | Partially Supported | Major | Medium |
| A-07 | Cu dissolved in Nb as the cause of the lower Tc | 1 | Unsupported | Minor | Medium |
| A-08 | Annealing time of 48 hours | 1 | Contradicted | Minor | High |
| A-09 | Cocoon effect determines the effective granular properties | 2 | Unsupported | Major | Medium |
| B-01 | Two transitions in M(T) of Cu10wt%Nb | 1 | Supported | none | High |
| B-02 | TcJ falls with applied field | 1 | Supported | none | Medium |
| B-03 | TcJ values from the ac curves | 1 | Supported | none | Medium |
| B-04 | Upper step as the intragranular Tc(H) of Nb with some Cu | 2 | Partially Supported | Major | Medium |
| B-05 | Bulk critical temperature of 8.2 K from transport | 1 | Partially Supported | Minor | Medium |
| B-06 | Flux excluded from the whole sample at low temperature | 1 | Unsupported | Minor | Medium |
| B-07 | Response consistent with grains in a non-superconducting matrix | 1 | Supported | none | Medium |
| B-08 | Two transitions explained by Josephson coupling [34, 35] | 1 | Supported | none | Medium |
| B-09 | Double transition in magnetization and transport, field and current dependent | 2 | Partially Supported | Major | Medium |
| B-10 | Upper step is grain Tc(H), lower step is Josephson coupling through Cu | 2 | Partially Supported | Major | Medium |
| C-01 | Hc1 = 400.03 Oe and Hc2 = 15 kOe for the grains | 2 | Partially Supported | Major | Medium |
| C-02 | Hc1J = 99.93 Oe and Hc2J = 199.25 Oe for the intergranular coupling | 2 | Partially Supported | Major | Medium |
| C-03 | Magnetization between Hc1J and Hc2J is entirely grain coupling | 2 | Unsupported | Major | Medium |
| C-04 | Phase diagram with one system 'inserted within the other' | 1 | Partially Supported | Minor | Medium |
| C-05 | Hc1J(3 K) = 3.61 Oe and Hc2J(3 K) = 43.9 Oe for Cu10wt%Nb | 1 | Partially Supported | Minor | Medium |
| C-06 | Coherence length 1220 Å from ξ times Tc (Eqs. 6-8) | 1 | Unsupported | Minor | High |
| C-07 | Coherence length at TcJ and '21 Å greater than pure Nb' | 1 | Unsupported | Minor | High |
| C-08 | Coherence lengths 187.5 Å and 1248 Å from Hc2 and Hc2J | 1 | Unsupported | Minor | High |
| C-09 | λ0 = 535 Å as the mean of 600 and 470 | 1 | Supported | none | Medium |
| C-10 | Comparison with pure Nb: 'very small differences' in λ, ξ and κ | 1 | Unsupported | Minor | High |
| C-11 | Defects and grain boundaries have no impact on superconductivity | 1 | Contradicted | Minor | High |
| D-01 | No granular anisotropy in the transport of Cu20wt%Nb | 1 | Partially Supported | Minor | Medium |
| D-02 | Normal-state resistance of 1.56e-4 Ω | 1 | Supported | none | Medium |
| D-03 | Resistivity of about 1e-24 Ω cm 'found' | 1 | Contradicted | Minor | High |
| D-04 | Maxwell effective resistivity of 8.48e-10 Ω cm | 1 | Partially Supported | Minor | Medium |
| D-05 | Low-temperature resistivity is cubic (Debye) and not linear (Maxwell) | 1 | Contradicted | Minor | Medium |
| D-06 | Jc of 406 A/cm² (2 K) and 152.5 A/cm² (4 K) | 1 | Unsupported | Minor | High |
| D-07 | Ic(0) = 156 mA at 4 K used to normalize the Ic(H) curve | 1 | Unsupported | Major | Medium |
| D-08 | Micro-Hall sensor calibrates the field actually applied | 1 | Partially Supported | Major | Medium |
| E-01 | Ic(H,T) has a central maximum at low field followed by a long tail | 2 | Partially Supported | Major | Low |
| E-02 | Small Ic oscillations of period about 24 Oe | 2 | Cannot Evaluate | Critical | Medium |
| E-03 | Oscillations are quantum interference between coupled grains | 2 | Unsupported | Critical | Medium |
| E-04 | Oscillations disappear exactly at Hc2J = 199.25 Oe | 2 | Cannot Evaluate | Major | Medium |
| E-05 | Flux gradients destroy phase coherence and randomize the phase | 2 | Unsupported | Critical | Medium |
| E-06 | Magnetic and transport results correlated and described by effective-medium theory; 3D junction array | 2 | Unsupported | Critical | Medium |
| E-07 | Coupling energy E_J = k_B T_cJ (Eqs. 30-37) | 1 | Partially Supported | Minor | High |
| E-08 | R/λ_c = 1.5 as a typical value | 1 | Unsupported | Minor | Medium |
| E-09 | The fit with Eq. 55 follows the measured Ic(H) | 2 | Cannot Evaluate | Major | Medium |
| E-10 | Results explained 'without any change or mathematical adjustment' | 2 | Contradicted | Major | High |
| E-11 | Flux-quantization spacing of 1.0475 µm agrees with SEM spacing 1.20 µm | 2 | Unsupported | Major | Medium |
| E-12 | 'Unprecedented result' | 3 | Unsupported | Minor | Medium |
| E-13 | Quantum fluctuation properties are investigated | 2 | Unsupported | Critical | High |
| F-01 | Tc of bulk Nb = (9.25 ± 2.02) K [1] | 1 | Partially Supported | Minor | Medium |
| F-02 | Bean model assumes a linear field profile [47] | 1 | Partially Supported | Cosmetic | Medium |
| F-03 | Intrinsic Josephson effect in layered perovskites [18] | 1 | Partially Supported | Cosmetic | Medium |
| F-04 | Exponential critical-state model used for sintered samples [34] | 1 | Partially Supported | Cosmetic | Medium |
| F-05 | Itzler et al. [21]: ac susceptibility of superconducting networks | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Roberge and J. L. Fihey, Origin of superconductivity in copper niobium alloys, J. Appl. Phys. 48, 1327 (1977) | abstract | confirmed |
| C-002 | P. Dubos, H. Courtois, B. Pannetier, F. K. Wilhelm, A. D. Zaikin and G. Schoen, The Josephson critical current in a long mesoscopic S-N-S junction, arXiv:cond-mat/0008146 (2000); journal reference Phys. Rev. B 63, 064502 (2001) | full text | corrected (unsupported) |
| C-003 | A. S. Dhavale, P. Dhakal, A. A. Polyanskii and G. Ciovati, Flux pinning characteristics in cylindrical ingot niobium used in superconducting radio frequency cavity fabrication, arXiv:1201.3857 (2012) | full text | corrected (other) |
| C-004 | Z. Yang, X. Lu, Y. He, W. Tan, S. Huang and H. Guo, Magnetic properties and hydrides precipitation observation of nitrogen doping niobium used for accelerator applications, arXiv:1804.07443 (2018) | full text | confirmed |
| C-005 | E. H. Hwang and S. Das Sarma, Linear-in-T resistivity in dilute metals: A Fermi liquid perspective, arXiv:1811.05862 (2018) | full text | confirmed |
| C-006 | H. H. Wen et al., Josephson-coupling origin for the upward curvature of the pseudo-upper-critical field in Bi2Sr2-xLaxCuO6+delta crystals, Phys. Rev. Lett. 82, 410 (1999) | abstract | confirmed |
| C-007 | O. F. de Lima et al., Josephson coupling between superconducting clusters in Bi2Sr2CaCu2O8+delta crystals, Europhys. Lett. 51, 174 (2000) | abstract | confirmed |
| C-008 | M. A. Itzler, G. M. Danner, R. Bojko and P. M. Chaikin, ac-susceptibility measurements on isotropic and anisotropic superconducting networks, Phys. Rev. B 49, 6815 (1994) | abstract | confirmed |
| C-009 | R. Kleiner et al., Intrinsic Josephson effects in Bi2Sr2CaCu2O8 single crystals, Phys. Rev. Lett. 68, 2394 (1992) | abstract | confirmed |
| C-010 | C. P. Bean and J. D. Livingston, Surface barrier in type-II superconductors, Phys. Rev. Lett. 12, 14 (1964) | abstract | confirmed |
| C-011 | F. M. Araujo-Moreira, W. A. Ortiz and O. F. de Lima, Exponential critical state model applied to ac susceptibility data for the superconductor YBa2Cu3O7-delta, J. Appl. Phys. 80, 3390 (1996) | abstract | confirmed |
| C-012 | A. Kulkarni, F. T. Ciacchi, S. Giddey, C. Munnings et al., Mixed ionic electronic conducting perovskite anode for direct carbon fuel cells, Int. J. Hydrogen Energy 37, 19092-19102 (2012) | record only | unverified |
| C-013 | R. L. de Almeida, J. A. Aguiar and C. A. C. Passos, Investigating the Cocoon Effect in niobium-copper alloy: metallic nano-precipitate distribution and niobium migration (SSRN preprint of the paper's Ref. [16], 2024) | record only | unverified |
| C-014 | J. Rosenblatt et al., Phase ordering and structural disorder in bulk granular superconductors, in Inhomogeneous Superconductors-1979, AIP Conf. Proc. 58, 33-41 (1980) | record only | unverified |
| C-015 | H. Kamerlingh Onnes, Communications from the Physical Laboratory of the University of Leiden, Nos. 120b, 124c (1911) and 159 (1922) (the paper's Ref. [1]) | not reached | unverified |

## Appendix C: Limits of this review

- **Missing figures and supplementary material.** No supplementary material was supplied. The Ic(H) oscillation figure ("Ref. [XX]", "figure 26"), the Cu20wt%Nb phase diagram, figures 19, 20, 21 and 25, the SEM images and EDS/EDX data, the Hall-sensor calibration data and the inset that gives H1 are not in the PDF. Eqs. 13, 14 and 44 are blank. Verdicts that depend on them are Cannot Evaluate (E-02, E-04, E-09, A-04) or are stated as resting on the visible part only.
- **Figure readings.** Numbers read from plots (for example Ic of about 0.16-0.17 A, Fig. 17 onset near 35 mA, points spaced by 10-20 Oe) were read from rendered pages and are approximate.
- **References not reached.** [1], [16], [18], [23] could not be read, and several others were read at the abstract level only (Appendix B). The paper's Ref. [36] (Deutscher and de Gennes), [40] and other books were not opened.
- **Reviewer estimates.** The thermal length of about 0.04-0.3 µm near 7 K, the vortex-matching periods and the resistivity ratio are the reviewer's estimates from stated inputs; they are checked in `07_verification.md` and are not data of the paper.
- **Single-agent run.** The review was done by one agent in one context, with no fresh-context verification, because no sub-agent tool was available. Phase 7 was done by the same agent that wrote the earlier phases; a person should look for what the author of a review does not see.
- **Method modification.** This run used the method without its technique and claim checklist cards (ablation), so technique-specific checks come only from the core items and the sources opened in the run.
- **No assessment of persons.** Nothing here concerns the authors; none were searched for.
