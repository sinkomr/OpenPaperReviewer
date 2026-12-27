# Review of "Nano-Nb Superconducting 3D Josephson Junctions Arrays in Cu-Normal Matrix: Superconducting Phase Coherence and Quantum Fluctuations Properties"

| | |
|---|---|
| Paper | arXiv:2610.36482, version v2 |
| Notices on the paper | none found (the arXiv abstract page and the API record were opened; no correction, withdrawal or retraction notice; no ancillary files) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (a modified copy: no technique or claim checklist cards, only the seven core cards; see prompt.md) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: max |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper prepares Cu-Nb alloys (3 to 20 wt% Nb) in which Nb grains of about a micrometre sit in a Cu matrix, and argues from dc magnetization, ac susceptibility and transport on two strips (Cu10wt%Nb and Cu20wt%Nb) that they are three-dimensional arrays of Josephson junctions. Its headline claims are a double superconducting transition that depends on field and current, characteristic fields, a critical current Ic(H) with a central maximum and small oscillations of period about 24 Oe attributed to quantum interference between coupled grains, loss of coherence at higher fields, a description by an effective-medium theory, and, in the title, "quantum fluctuation properties". What holds: two field-dependent steps are visible in the magnetization and the ac susceptibility (B-01), and in the I-V families that are shown Ic is largest at zero field and falls with field (E-01, in a narrower form). What does not: the figure said to show the oscillations, and the fit to it, are not in the PDF (the captions read "Shown in Ref. [XX]"), and the I-V families that are shown cannot test them (E-02); nothing separates quantum interference from other causes (E-03) or tests the loss-of-coherence mechanism (E-04); transport shows one resistive step, not a double transition that depends on current (D-01); and quantum fluctuations are not investigated (F-02). The single most important reason is the first: the headline oscillation result cannot be checked from the paper, and the comparison of its period with the SEM grain spacing would match almost any loop area. Many derived numbers also do not recompute from the inputs printed beside them.

**In plain language.** The authors made copper containing small niobium grains and say the grains are linked like a three-dimensional network of weak electrical contacts. The magnetic measurements do show two temperature steps in the superconducting signal, which fits that picture but does not prove it. The paper also reports small regular wiggles in the current the sample can carry as a magnetic field is changed, and ties them to quantum interference; the figure with those wiggles is missing from the version reviewed, so the claim cannot be checked, and the parts that can be checked do not establish it. Several numbers in the paper disagree with each other or with their own inputs.

## 2. What the paper establishes

- **Two field-dependent magnetic transitions (B-01).** Figs. 1-2 show a step at an upper temperature and a second step at a lower TCJ for four dc fields, both falling with field (TCJ about 7.0 K at 15 Oe and 6.5 K at 150 Oe); the ac data of a second sample (Figs. 3-6) show the same two features at 1 to 5 Oe. Two techniques on two samples agree on the existence of two steps.
- **Narrower forms of several headline statements stand.** An upper magnetic transition with onset between about 7.3 and 8.2 K, depending on criterion and technique (B-02); a field-sensitive lower transition consistent with weak coupling between Nb-rich regions (B-03, as a plausible reading, not a demonstration); features near 100, 200 and 400 Oe in M(H) at 2 K and a loop that closes in the region of 15 kOe (B-04, B-05, B-06, without a stated criterion); Ic largest at zero field and falling steeply with field in the I-V families shown (E-01); no angular dependence of R within about 10 percent (D-02); a magnet residual field of about 0.2 Oe measured with a Hall sensor and subtracted (D-07); signatures of weakly coupled grains in a normal matrix (F-04, F-01).
- **Arithmetic that recomputes.** The products k_B x T of Eqs. 32-35 (C-06), kappa from the printed lengths, and the flux-area step Phi0/(24 Oe), which gives a circle of diameter about 1.05 μm (E-08, apart from an exponent in Eq. 61).
- **Background statements that match their sources, at abstract level.** Double transitions with a field-sensitive lower step in cuprate crystals [34, 35] (G-05); periodic wire networks and their susceptibility [19-21] (G-06); the pseudo-phase model of [23] (G-07); the synthesis route reported in [16] (G-08).
- **Methods that show what they did.** The Ic criterion is stated (10^-7 V) and raw I-V families are shown for many fields (Figs. 16-18); the noise of the R(T) zoom is left visible (Fig. 14b); the magnet offset is measured twice; the angular series covers three orientations; the inputs of most derived quantities are printed, so they can be recomputed; the text says that more than 50 samples were made and only two are shown.

## 3. Main problems

### 3.1 Critical

**3.1.1 The oscillation result is not in the paper (E-02; E-05 and E-09 depend on it).** The abstract and conclusions claim small oscillations of period ΔH of about 24 Oe in Ic(H). The figure is a caption with no image ("Shown in Ref. [XX]", PDF p. 32); no reference [XX] exists, and the same placeholder stands for 11 items (pp. 13 and 29-32). The I-V families that are shown cannot test the claim: Fig. 16 (2 K) steps the field by 5 Oe, about a fifth of the period, and its curves are ordered monotonically at the plotted resolution; Fig. 18 covers 0 to 16 Oe, less than one period; Figs. 17 and 18 disagree for the same sample and temperature (D-05). Amplitude, number of periods, field history and noise are not given (the I-V noise near the criterion is about 20 percent). Verdict: Cannot Evaluate. It would be resolved by the missing Ic(H) data with error bars, field step and sweep direction, and a repeat.

**3.1.2 Attribution to quantum interference (E-03).** Support consists of the missing oscillation, a fit with H1 = 15 Oe taken from an M(H) curve that is not shown (the Hc1J of the same sample at 2 K is 99.93 Oe), R/lambda assumed, and the exponent 1/2 replaced by 2, after which the oscillations appear "in greater amplitude" (E-05, E-06), and a flux-area comparison (E-08, E-09). No test separates interference from one dominant weak-link loop, magnet steps or hysteresis, noise, or vortex entry in grains. In periodic wire networks the period is fixed by the lithographic cell area (C-015, C-016); for a random three-dimensional assembly the cited model is said to reproduce "the critical current peak at H=0" (C-013), and the abstracts do not mention periodic oscillations. The formula as printed (Eqs. 45 and 53-55) is zero at H = 0. It would be resolved by Ic(H) at 1 to 2 Oe steps on two samples of different grain spacing and at several temperatures, with a period that scales with the spacing and not with the magnet step.

**3.1.3 Loss of coherence at higher fields (E-04).** The evidence is the fall of Ic and the end of the oscillations near Hc2J of about 199 Oe, itself read from M(H) (B-04). No quantity sensitive to phase coherence (noise, current-voltage shape, ac loss, Shapiro response) is measured, and the fall of Ic is used as its own evidence. Any weak-link array shows a decay of Ic with field through averaging over junction orientations and vortex entry. It would be resolved by a coherence-sensitive measurement above Hc1J compared with the ordinary Fraunhofer-type decay.

**3.1.4 Transport does not show a double transition that depends on current (D-01).** The abstract says magnetization and transport reveal it. Figs. 14-15 show one resistive step per curve, the text says these curves were not taken to visualise the double transition, no R(T) at more than one current is shown, and Figs. 16-18 are fixed-temperature I-V sweeps at 2 K and 4 K, below both transitions. The magnetic double transition stands (B-01). It would be resolved by R(T) between 4 and 9 K at several fields and currents, with onset and zero-resistance temperatures marked.

**3.1.5 "Quantum fluctuation properties" are not investigated (F-02).** The paper has no estimate of the charging energy, no E_J/E_C comparison, no analysis of resistance saturation or phase slips as T goes to zero. E_J = k_B T (C-06) is a thermal-energy statement. Sec. III itself contrasts these samples with granular films, whose much smaller grains carry charging effects, and says that the present grains are much larger than lambda; the grains are about 1 μm or larger (A-02); where phase fluctuations are measured in Nb nanostructures the dimensions are 36 to 89 nm (C-026, abstract). Quantum interference is a coherent effect, not a statement about quantum fluctuations. It would be resolved by a measured fluctuation signature with the E_J/E_C estimate, or by removing the term from the title and abstract.

### 3.2 Major

**3.2.1 Tc(0) = 8.2 K and the assignment of the two transitions (B-02, B-03).** In Fig. 14b the 8.2 K marker sits on a drop of 0.1 to 0.3 percent at noise level, while the resistance falls through zero between about 7.6 and 7.0 K and the magnetic upper transitions are 7.31 to 7.64 K at 1 to 5 Oe; no criterion or uncertainty is stated, and the Conclusion calls the same 8.2 K "Tc-inter" (intergranular) where the abstract calls it intragranular. The upper step moves by 0.33 K between 1 and 5 Oe, about 200 times what the paper's own Hc2 would give. The Josephson-through-Cu assignment of the lower step rests on analogy with cuprate crystals (C-006, C-007); a Nb-rich surface layer (the "cocoon effect" of the paper), two grain populations, proximity effects and shape effects are not excluded by any measurement. It would be settled by common onset, midpoint and zero criteria on R, M and chi' of one sample, and by samples of different grain spacing with EDS/EDX maps.

**3.2.2 Hc1J = 99.93 Oe and Hc2J = 199.25 Oe (B-04).** The values are arrows on smooth features of an M(H) loop whose data are spaced by about 50 to 100 Oe, quoted to 0.01 Oe, with no criterion, demagnetisation correction or field orientation; the caption of Fig. 12 names Cu10wt%Nb while the panel names Cu20wt%Nb; Cu10wt%Nb at 3 K gives 3.61 and 43.9 Oe (Fig. 11). What stands is features near 100 and 200 Oe at 2 K.

**3.2.3 Critical current (E-01, D-05).** The central maximum stands in the I-V families shown (Ic about 0.17 A at 0 Oe in Fig. 16; about 157 falling to 90 mA in Fig. 18), but the Ic(H) curve with its "long tail" is not shown. Fig. 17 reaches the 10^-7 V criterion at about 35 to 45 mA with no field dependence while Fig. 18 gives about 157 mA at 0 Oe for the same sample and temperature; the axis of Fig. 18 is labelled mA and runs to 0.25; the criterion is a bare voltage with no tap spacing (C-018, abstract). The Jc of 406 A/cm^2 quoted for Cu20wt%Nb at 2 K is about five times what Fig. 16 and Table 1 give (about 85 A/cm^2), and no I-V curve is shown behind the 152.5 A/cm^2 quoted for Cu10wt%Nb (D-06).

**3.2.4 The fit and the flux-area comparison (E-05, E-09; E-06, E-07).** The figure with the fit is absent. The text calls the agreement "without any change or mathematical adjustment" while replacing the exponent, borrowing H1 and assuming R/lambda (E-06). The 24 Oe period follows only from H1 = 15 Oe; the printed zeta gives 97 Oe and the sample's own Hc1J gives 155 Oe (E-07). The text reads the period from the model line ("dashed line for the exponent 2"), while the abstract presents it as the period of measured oscillations. The "excellent agreement" of 1.0475 μm with the SEM spacing of 1.20 μm is a 12.7 percent difference with no uncertainty; other cell geometries give periods from about 5 to 37 Oe from the same SEM numbers, so a coincidence of one area is not specific (E-09).

**3.2.5 The effective-medium description and the three-dimensional array (F-01).** What is shown is consistent with weakly coupled superconducting grains in Cu. The quantitative description rests on E-05, E-06 and E-09. The model of [23] concerns point contacts in compacted powder in epoxy (C-012, C-013); it is applied to Nb precipitates in a metallic Cu matrix without a check of that regime, and an inhomogeneous Nb-rich network with a few weak links would give a two-step transition and a peaked Ic(H) as well.

**3.2.6 The H-T phase diagram (B-07).** Fig. 7 is said to be obtained "from the M × T measurements" of Figs. 1-2 but reaches only about 6 K at low field, and its lower line (Fig. 8) lies at 4.6 to 5.6 K for fields up to about 12 Oe, 1.4 to 2.4 K below the TCJ of Figs. 1-2 (7.01 K at 15 Oe). Curves at other fields are not shown, but the slope of TCJ between 15 and 150 Oe (about 0.004 K/Oe) and the ac data of the other sample (6.4 to 6.9 K at 1 to 5 Oe) both put TCJ well above 4.6 to 5.6 K.

**3.2.7 Grain size (A-03).** The mean diameter is given as above 2.2 μm (Sec. II.I), about 1.0475 μm (Sec. IV) and "smaller than 1 μ m" (captions); the authors' earlier report has "Dm < 2.2 μm" and a histogram mean of 2.2 μm (C-019). With 1.785 grains per μm^2 the areal coverage is 1.54 at 1.0475 μm and 6.8 at 2.2 μm, which cannot exceed 1 (A-04). The word "nano" (A-02) and the flux-area comparison depend on this value.

## 4. Minor and cosmetic points

- A-01: reproducibility and "very good" properties asserted; two samples characterised, no spread.
- A-02: "nanometric" grains; every size quoted is about 1 μm or more.
- A-04: grain density 1.785 per μm^2 is incompatible with the quoted sizes; implied spacing 0.75 μm, not 1.2 μm.
- A-05: anneal one to two hours (Sec. II.I) or 48 hours (Sec. IV); target 1083 or 1100 C.
- A-06: Nb minus Cu density printed as +0.56 g/cm^3; the sources opened give -0.39 (C-004, C-005).
- A-07: Table 1 masses and dimensions imply densities of 22.5 and 26.3 g/cm^3.
- A-08: cooling rate of 2800 K/s given without the derivation; units of the inputs do not match.
- B-05, B-06: Hc1 and Hc2 undefined; Hc1 is 4.6 times below and Hc2 3.6 times above the high-purity Nb values (C-001).
- B-08: chi' does not decrease monotonically with dc field as plotted; no units or normalisation.
- C-01: "no impact whatsoever" of defects contradicts the paper's own explanations of Tc, TCJ and kappa.
- C-02, C-03: xi(8.2 K) is 1694 Å from the printed inputs, not 1220 Å; xi(2 K) is 148 or 129 Å, not 187.5 Å; "21 Å" for a printed difference of 210 Å.
- C-04: kappa = 2.86 against 0.70 to 1.48 for high-purity Nb (C-001); "very small differences" not supported.
- C-05, G-02: a 1.05 K depression attributed to dissolved Cu without a composition measurement; "(9.25 +- 2.02) K" has an uncertainty twice the effect, not found in any source opened.
- C-06: E_J = k_B T is an assumption, and the temperatures used are not the TCJ of the M × T curves.
- D-02: no angular dependence, with different field sets and protocols at the three angles.
- D-03: values close to 10^-24 Ohm cm were reported; the measurement resolves about 10^-9 Ohm cm; Eq. 20 is off by a factor of ten on its inputs.
- D-04: the Maxwell and Debye paragraph does not bear on the superconducting-state bound; the normal-state resistivity implied by the measured resistance is about 900 times the value the paper's own Maxwell expression gives.
- D-06: Jc of 406 A/cm^2 against about 85 A/cm^2 from Fig. 16 and Table 1; no I-V curve behind 152.5 A/cm^2.
- D-07: Hall-sensor calibration reported only as an offset; sensitivity and linearity not shown.
- D-08: "fields up to 90 kOe"; the transport data shown reach 1 T.
- E-06, E-07: see 3.2.4.
- E-08 (cosmetic): Eq. 61 prints the mean radius with a wrong power of ten (5.24 μm for 0.524 μm).
- F-03: "unprecedented" has no comparison with prior work; periodic Ic(H) structure is documented in wire networks (C-015, C-016).
- F-04: "bulk Nb" response is not compared quantitatively with Nb; the matrix is called non-superconducting while Sec. III invokes proximity.
- G-01 (cosmetic): [18] is a fuel-cell anode paper by its printed title (C-011, metadata only).
- G-03, G-04 (cosmetic): the Bean model is cited to a surface-barrier paper [47] (C-009; the source is C-010); the exponential critical-state model is cited to [34], whose abstract does not describe it (C-006; [46] does, C-008).
- G-09 (cosmetic): six captions name Ref. [18] as the source of images that Sec. II.I places in Ref. [16]; none appears in the PDF.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Read with the paper's use in view (files in `04_references/`):

- **Support their use:** [35] de Lima et al. (C-007); [46] Araujo-Moreira et al. (C-008); [19] Buisson et al. (C-015), [20] Abilio et al. (C-016) and [21] Itzler et al. (C-017), all at abstract level and all for periodic wire networks, which are not a precedent for a random three-dimensional sample.
- **Support their use in part:** [34] Wen et al. (C-006) supports the double-transition statement in cuprates but not the exponential critical-state model it is also cited for; [23] Rosenblatt et al. (C-012, C-013, C-014) is the model the paper describes, for a compacted powder in epoxy, with a central peak at H = 0 and no periodic oscillations in the abstracts; [16] de Almeida et al. (C-019, full text) reports the synthesis and the SEM statistics but with mutually inconsistent grain sizes, and its DOI in the paper is journal-level only.
- **Do not support their use:** [47] Bean and Livingston (C-009) is a surface-barrier paper, not the source of the critical-state model (C-010).
- **Could not be read:** [18] (metadata only; the printed title is a fuel-cell anode paper; C-011, unverified) and [1] (a 1911 and 1922 laboratory communication). The books and the review [36], [38], [39], [40] to [43] and the journal version of [16] were not opened.

## 7. Methods

Eight topics (`05_methods.md`). Sample preparation is described step by step but the anneal time, grain statistics and Table 1 are inconsistent and nothing is replicated (Topic 1). The magnetic measurements show a real two-step structure, but transition temperatures and characteristic fields have no criteria, uncertainties or demagnetisation corrections (Topic 2). In transport the voltage criterion is stated and raw I-V sets are shown, but Figs. 17 and 18 disagree, the key Ic(H) figure is absent and no R(T) at several currents is shown (Topic 3). The Hall-sensor offset is measured and subtracted; sensitivity and linearity are not shown (Topic 4). The model comparison has parameters taken from data that are not shown, an exponent changed to enlarge the oscillations and a flux-area step that fits many geometries (Topic 5). Derived quantities that recompute are the minority; transition temperatures disagree between techniques (Topic 6). No uncertainties and no replicates are given (Topic 7). Figures, data and supplementary material on which the headline claims rest are missing (Topic 8). Phase 5 changed no verdict.

## 8. What would settle the open questions

Most decisive first. Items 1 to 4 are the smallest set that would resolve the Critical findings.

1. Ic(H) at 1 to 2 Oe steps, both sweep directions, at several temperatures, on at least two samples of different grain spacing, with the plotted formula, fitted and fixed parameters and uncertainties, and a repeat run (E-02, E-03, E-05, E-07, E-09).
2. R(T) between 4 and 9 K at fields from 0 to 200 Oe and at several currents, with onset and zero-resistance temperatures marked (D-01, B-02).
3. A coherence-sensitive measurement above Hc1J (noise, I-V shape, ac loss) compared with the Fraunhofer-type decay (E-04).
4. A measured signature of quantum fluctuations with an E_J/E_C estimate, or removal of the term from the title and abstract (F-02).
5. Ic(T) and I-V near TCJ, and EDS/EDX maps of Cu in the grains and Nb in the matrix, on samples of different grain spacing (B-03, F-01, C-05).
6. SEM images with the counted grains, one definition of the mean and its distribution; one anneal time; corrected Table 1 (A-02 to A-07).
7. Criteria and uncertainties for every Tc and Hc, raw M(H) at fine steps with demagnetisation correction, and chi' on common normalised axes (B-02, B-04 to B-08).
8. One table of Ic and Jc with sample, temperature, field and geometry, and the I-V data behind each (D-05, D-06).
9. Hall-sensor calibration data and a data-availability statement (D-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: double transition in the magnetization | established |
| B-02: Tc(H), Tc(0) = 8.2 K | established in part |
| B-03: upper transition intragranular, lower from Josephson coupling through Cu | established in part |
| B-04: Hc1J = 99.93 Oe and Hc2J = 199.25 Oe | established in part |
| D-01: transport reveals the double transition, depending on field and current | not established |
| E-01: central maximum and long tail of Ic(H) | established in part |
| E-02: small oscillations of period about 24 Oe | not established (cannot be evaluated: the figure is absent) |
| E-03: oscillations attributed to quantum interference | not established |
| E-04: flux gradients destroy phase coherence at higher fields | not established |
| F-01: effective-medium description and a three-dimensional Josephson array | established in part |
| F-02: investigation of quantum fluctuation properties | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Preparation route "completely reproducible" | 2 | Unsupported | Minor | Medium |
| A-02 | "Nanometric" Nb grains | 1 | Contradicted | Minor | Medium |
| A-03 | Mean grain diameter | 1 | Contradicted | Major | High |
| A-04 | Grain density and spacing | 1 | Contradicted | Minor | Medium |
| A-05 | Anneal duration | 1 | Contradicted | Minor | High |
| A-06 | Density difference between Nb and Cu | 1 | Contradicted | Minor | Medium |
| A-07 | Sample dimensions of Table 1 | 1 | Contradicted | Minor | Medium |
| A-08 | Cooling rate of 2800 K/s | 1 | Unsupported | Minor | High |
| B-01 | Double transition in magnetization (headline) | 2 | Supported | none | Medium |
| B-02 | Tc(H) with Tc(0) = 8.2 K (headline) | 2 | Partially Supported | Major | Medium |
| B-03 | Assignment of the two transitions (headline) | 2 | Partially Supported | Major | Medium |
| B-04 | Hc1J = 99.93 Oe and Hc2J = 199.25 Oe (headline) | 2 | Partially Supported | Major | Medium |
| B-05 | Hc1 = 400.03 Oe | 2 | Partially Supported | Minor | Medium |
| B-06 | Hc2 = 15 kOe | 2 | Partially Supported | Minor | Medium |
| B-07 | H-T phase diagram "from the M × T measurements" | 2 | Contradicted | Major | Medium |
| B-08 | chi' falls in magnitude with dc field | 1 | Partially Supported | Minor | Medium |
| C-01 | Imperfections "have no impact whatsoever" | 2 | Contradicted | Minor | Medium |
| C-02 | Coherence length of 1220 Å and 1430 Å | 1 | Contradicted | Minor | Medium |
| C-03 | xi(2 K) = 187.5 Å and xi_J = 1248 Å | 1 | Contradicted | Minor | Medium |
| C-04 | lambda, xi, kappa "very small differences" from pure Nb | 2 | Contradicted | Minor | Medium |
| C-05 | 1.05 K Tc depression from dissolved Cu | 2 | Unsupported | Minor | Medium |
| C-06 | Coupling energy E_J = k_B T_CJ | 1 | Partially Supported | Minor | Medium |
| D-01 | Transport shows a double transition that depends on field and current (headline) | 2 | Unsupported | Critical | High |
| D-02 | No granular anisotropy in transport | 1 | Partially Supported | Minor | Medium |
| D-03 | Resistivity of about 10^-24 Ohm cm "found" | 3 | Unsupported | Minor | High |
| D-04 | Maxwell estimate and the Debye explanation | 1 | Unsupported | Minor | Medium |
| D-05 | Critical current estimated from Figs. 17 and 18 | 2 | Contradicted | Major | Medium |
| D-06 | Jc = 406 A/cm2 and 152.5 A/cm2 | 1 | Contradicted | Minor | Medium |
| D-07 | Hall-sensor calibration of the applied field | 1 | Partially Supported | Minor | Medium |
| D-08 | Transport measured "at fields up to 90 kOe" | 1 | Partially Supported | Minor | Medium |
| E-01 | Central maximum and long tail of Ic(H) (headline) | 2 | Partially Supported | Major | Medium |
| E-02 | Small oscillations of period 24 Oe (headline) | 3 | Cannot Evaluate | Critical | Medium |
| E-03 | Oscillations attributed to quantum interference (headline) | 3 | Unsupported | Critical | Medium |
| E-04 | Flux gradients destroy phase coherence at higher fields (headline) | 2 | Unsupported | Critical | Medium |
| E-05 | Fit "satisfactorily follows" the data | 2 | Cannot Evaluate | Major | Medium |
| E-06 | Agreement "without any change or mathematical adjustment" | 2 | Contradicted | Minor | High |
| E-07 | Period of about 24 Oe from the model | 2 | Partially Supported | Minor | Medium |
| E-08 | Flux-area arithmetic | 1 | Partially Supported | Cosmetic | High |
| E-09 | "Excellent agreement" with the SEM spacing | 2 | Unsupported | Major | Medium |
| F-01 | Effective-medium description and a three-dimensional Josephson array (headline) | 3 | Partially Supported | Major | Medium |
| F-02 | "Quantum fluctuation properties" investigated (headline) | 2 | Unsupported | Critical | Medium |
| F-03 | Oscillations are "unprecedented" | 2 | Unsupported | Minor | Medium |
| F-04 | Response combines bulk Nb and weakly coupled grains | 2 | Partially Supported | Minor | Medium |
| G-01 | Intrinsic Josephson effect in layered perovskites [18] | 1 | Unsupported | Cosmetic | Medium |
| G-02 | Tc of bulk Nb = (9.25 +- 2.02) K [1] | 1 | Partially Supported | Minor | Medium |
| G-03 | Bean model [47] | 1 | Unsupported | Cosmetic | Medium |
| G-04 | Exponential critical-state model [34] | 1 | Unsupported | Cosmetic | Medium |
| G-05 | Double transitions explained by Josephson coupling [34, 35] | 1 | Supported | none | Medium |
| G-06 | Wire-network studies [19-21] | 1 | Supported | none | Medium |
| G-07 | Pseudo-phase model proposed by [23] | 2 | Supported | none | Medium |
| G-08 | Synthesis and structure reported in [16] | 1 | Supported | none | Medium |
| G-09 | Image source "Shown in Ref. [18]" | 1 | Contradicted | Cosmetic | High |

## Appendix B: Sources

Citation verification: partial. Of the 27 sources recorded, 26 were opened (24 at abstract level, 2 in full text): 24 were confirmed as first recorded and 2 were corrected in Phase 7 (C-015 and C-018, one author name in each reference entry; the sources support the statements they are cited for). C-011 (reference [18]) was reached as metadata only and is unverified.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. E. Alekseevskiy, V. I. Nizhankovskiy, K.-H. Bertel, Superconducting properties of ultrapure niobium, arXiv:2506.01330 (2025) | full_text | confirmed |
| C-002 | D. K. Finnemore, T. F. Stromberg, C. A. Swenson, Superconducting properties of high-purity niobium, Phys. Rev. 149, 231 (1966) (doi:10.1103/PhysRev.149.231) | abstract | confirmed |
| C-003 | R. Prozorov, M. Zarea, J. A. Sauls, Niobium in clean limit: an intrinsic type-I superconductor, arXiv:2207.11829 (2022) | abstract | confirmed |
| C-004 | D. Borges et al., Microstructural and Mechanical Characterization of the Niobium Cold Deformed-Swage, Materials Science Forum 805, 362 (2014) (doi:10.4028/www.scientific.net/msf.805.362) | abstract | confirmed |
| C-005 | M. Olivares, F. DeBlois, E. B. Podgorsak, J. P. Seuntjens, Electron fluence correction factors for various materials in clinical electron beams, Medical Physics 28(8), 1727 (2001) (doi:10.1118/1.1388536) | abstract | confirmed |
| C-006 | H. H. Wen et al., Josephson-Coupling Origin for the Upward Curvature of the Pseudo-Upper-Critical Field in Bi2Sr2-xLaxCuO6+delta Crystals, Phys. Rev. Lett. 82, 410 (1999) (doi:10.1103/PhysRevLett.82.410) | abstract | confirmed |
| C-007 | O. F. de Lima et al., Josephson coupling between superconducting clusters in Bi2Sr2CaCu2O8+delta crystals, Europhys. Lett. 51, 174 (2000) (doi:10.1209/epl/i2000-00528-3) | abstract | confirmed |
| C-008 | F. M. Araujo-Moreira, W. A. Ortiz, O. F. de Lima, Exponential critical state model applied to ac susceptibility data for the superconductor YBa2Cu3O7-delta, J. Appl. Phys. 80, 3390 (1996) (doi:10.1063/1.363204) | abstract | confirmed |
| C-009 | C. P. Bean, J. D. Livingston, Surface Barrier in Type-II Superconductors, Phys. Rev. Lett. 12, 14 (1964) (doi:10.1103/physrevlett.12.14) | abstract | confirmed |
| C-010 | C. P. Bean, Magnetization of High-Field Superconductors, Rev. Mod. Phys. 36, 31 (1964) (doi:10.1103/RevModPhys.36.31) | abstract | confirmed |
| C-011 | A. Kulkarni, F. T. Ciacchi, S. Giddey, C. Munnings et al., Mixed ionic electronic conducting perovskite anode for direct carbon fuel cells, Int. J. Hydrogen Energy 37, 19092 (2012) (doi:10.1016/j.ijhydene.2012.09.141) | metadata | unverified |
| C-012 | J. Rosenblatt, P. Peyral, A. Raboutou, Phase ordering and structural disorder in bulk granular superconductors, AIP Conf. Proc. 58, 33 (1980) (doi:10.1063/1.32127) | abstract | confirmed |
| C-013 | A. Raboutou, P. Peyral, J. Rosenblatt, Critical currents and penetration depth of a randomly oriented three-dimensional assembly of point contacts, AIP Conf. Proc. 58, 272 (1980) (doi:10.1063/1.32153) | abstract | confirmed |
| C-014 | J. Rosenblatt, Coherent and paracoherent states in Josephson-coupled granular superconductors, Rev. Phys. Appl. 9, 217 (1974) (doi:10.1051/rphysap:0197400901021700) | abstract | confirmed |
| C-015 | O. Buisson, M. Giroud, B. Pannetier, Critical Current of Superconducting Wire Networks: Experimental Study, Europhys. Lett. 12, 727 (1990) (doi:10.1209/0295-5075/12/8/010) | abstract | corrected |
| C-016 | C. C. Abilio et al., Magnetic Field Induced Localization in a Two-Dimensional Superconducting Wire Network, Phys. Rev. Lett. 83, 5102 (1999) (doi:10.1103/PhysRevLett.83.5102) | abstract | confirmed |
| C-017 | M. A. Itzler, G. M. Danner, R. Bojko, P. M. Chaikin, ac-susceptibility measurements on isotropic and anisotropic superconducting networks, Phys. Rev. B 49, 6815 (1994) (doi:10.1103/PhysRevB.49.6815) | abstract | confirmed |
| C-018 | E. F. Talantsev, N. M. Strickland, S. C. Wimbush, W. P. Crump, The onset of dissipation in high-temperature superconductors: Self-field experiments, AIP Advances 7, 125230 (2017) (doi:10.1063/1.4997261) | abstract | corrected |
| C-019 | R. L. de Almeida, J. A. Aguiar, C. A. C. Passos, Investigating the "Cocoon Effect" in niobium-copper alloy: metallic nano-precipitate distribution and niobium migration, arXiv:2309.06385 | full_text | confirmed |
| C-020 | M. D. Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Scientific Data 3, 160018 (2016) (doi:10.1038/sdata.2016.18) | abstract | confirmed |
| C-021 | M. R. Munafo et al., A manifesto for reproducible science, Nature Human Behaviour 1, 0021 (2017) (doi:10.1038/s41562-016-0021) | abstract | confirmed |
| C-022 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 (doi:10.59161/JCGM100-2008E) | abstract | confirmed |
| C-023 | J. P. A. Ioannidis, Why most published research findings are false, PLoS Medicine 2(8), e124 (2005) (doi:10.1371/journal.pmed.0020124) | abstract | confirmed |
| C-024 | M. B. Nuijten et al., The prevalence of statistical reporting errors in psychology (1985-2013), Behavior Research Methods 48, 1205 (2016) (doi:10.3758/s13428-015-0664-2) | abstract | confirmed |
| C-025 | E. M. Bik et al., The prevalence of inappropriate image duplication in biomedical research publications, mBio 7(3), e00809-16 (2016) (doi:10.1128/mBio.00809-16) | abstract | confirmed |
| C-026 | T.-H. Chen, H.-H. Kung, C.-R. Wang, C.-T. Hsieh, W.-L. Lee, Evidence for enhanced phase fluctuations in nanostructured niobium thin films, Phys. Rev. B 96, 020506(R) (2017) (doi:10.1103/PhysRevB.96.020506) | abstract | confirmed |
| C-027 | D.-X. Chen, R. B. Goldfarb, Kim model for magnetization of type-II superconductors, J. Appl. Phys. 66, 2489 (1989) (doi:10.1063/1.344261) | abstract | confirmed |

## Appendix C: Limits of this review

- **Missing from the paper as supplied.** The Ic(H) oscillation figure and its fit, the Cu20wt%Nb H-T diagram and an M(H) inset (all "Ref. [XX]"), the SEM images and statistics, the EDS and EDX data, the Hall-sensor calibration data and the "statistical analysis of the sample". No supplementary material was supplied; the section so named holds a short note in Portuguese. E-02 and E-05 are therefore Cannot Evaluate, and E-03, E-04 and E-09 are judged on what is shown.
- **Sources.** Of the outside sources, only C-001 and C-019 were read in full; the others were read at abstract level, so a "Supports" verdict means that the abstract matches the use. Reference [18] was reached as metadata only (unverified); [1] was not reached; the books and the review [36], [38], [39], [40] to [43], the journal version of [16] and several background references ([2], [9], [10], [12], [13], [15], [22], [28], [29], [33], [37], [44]) were not opened or checked; one record check (item d of [23]) was blocked by a rate limit.
- **Figures.** Values read from plots (for example 0.17 A, 157 and 90 mA, the chi' plateaus, the 1.4 to 2.4 K offset of Fig. 7) were read by eye from page renders and are approximate; no digitised data were available.
- **Method.** A modified copy of the method was used: there were no technique or claim checklist cards, so the checks specific to SQUID magnetometry, ac susceptibility and critical-current measurement rest on the core cards, on ten ad hoc items (P-24 to P-33), and, for P-25 and P-33, on unverified judgement of standard practice.
- **Run.** A single agent ran all phases and the verification pass. The run was interrupted by a context summary and by a usage-limit pause, and resumed from the saved output and work files (see `07_verification.md`); no sub-agents and no fresh-context check were used. No person checked the review. It is an AI-assisted draft for a qualified person to check, and the confidence labels mark where judgement could differ.
