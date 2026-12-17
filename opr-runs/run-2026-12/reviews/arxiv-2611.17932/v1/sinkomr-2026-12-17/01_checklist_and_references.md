# Phase 1: Checklist and reference triage

Intake: standard review (stated in the request); there are no user concerns, so no items are tagged `user`.

## Part A: Checklist

The paper is an experimental study. Techniques it uses: reflection high-energy electron diffraction (RHEED); scanning tunnelling microscopy (STM) with rms roughness and autocorrelation periodicity; vibrating-sample magnetometry; magneto-optical Kerr microscopy of domain-wall (DW) velocity under combined out-of-plane (OOP) and in-plane (IP) fields; creep and depinning law fits; DMI estimate from the velocity minimum versus IP field; a Larkin-length estimate. Ad hoc items below cover the four that the headline rests on: creep-regime velocity measurement, STM roughness and periodicity, the creep/depinning analysis and Larkin length, and the DMI estimate. RHEED and VSM carry no headline and have no ad hoc items.

### Core cards (all seven applied; no core item dropped, P-7 is largely not applicable to a materials study and is kept to record that)

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 4-6 and S1-S2 available, with an identifier, or is a reason given? | C-AVAILABILITY.1 | p. 19 (no statement) |
| P-2 | Is the analysis described precisely enough to repeat (Sq and periodicity extraction, velocity extraction, fits)? | C-AVAILABILITY.2 | pp. 5, 9, 13, 23 |
| P-3 | Does each headline quantity (A, Asat, Sq, R, Hd, HDMI, Lc) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY.1 | Figs. 4, 6; Table 1; SI |
| P-4 | Are uncertainties carried into derived quantities (Asat, the slope ratio 3.7, Lc, HK)? | C-UNCERTAINTY.2 | pp. 14, 16, 18 |
| P-5 | Is calibration described (coil field, pulse shape, IP alignment, thickness monitor, STM piezo, VSM)? | C-UNCERTAINTY.3 | pp. 4-5 |
| P-6 | Is there a control comparison in which the effect should be absent or small, and is it shown? | C-CONTROLS.1 | Cu(2) as a reference; Pd-series |
| P-7 | Were steps taken against expectation shaping the data (ordering, blinding, choice of examples)? | C-CONTROLS.2 | Figs. 3, 6a |
| P-8 | For the headline interpretation (periodicity causes the enhancement), is every ordinary alternative tested by a measurement? | C-CONTROLS.3 | pp. 16-18 |
| P-9 | Is each processing step (symmetry averaging, microcoil correction, autocorrelation periodicity, fits) described to be repeatable? | C-PROCESSING.1 | pp. 5, 9, 13, 23 |
| P-10 | Are unprocessed data shown or available for the headline (raw velocity points, domain images per pulse, STM raw images)? | C-PROCESSING.2 | Figs. 3, 6 |
| P-11 | Does the periodicity and Asat result survive reasonable changes in processing (scan size, averaging over three surfaces, Hx window above 90 mT)? | C-PROCESSING.3 | pp. 9, 14 |
| P-12 | Is the evidence for the tier-3 claims (50,000 ratio; attribution to periodicity) stronger than for routine claims? | C-EVIDENCE.1 | Fig. 6; pp. 16-19 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE.2 | pp. 14-18 |
| P-14 | Does each conclusion in the abstract and Sec. 4 correspond to a result in the body, with the same strength? | C-EVIDENCE.3 | Abstract; p. 19 |
| P-15 | Does any quoted value lie beyond established limits or far beyond other reports (A of 5e4; velocity spread of five decades; Ms above bulk Co)? | C-EVIDENCE.4 | Fig. 6; Table 1 |
| P-16 | Does each quantity keep one value across text, tables, figures and SI? | C-CONSISTENCY.1 | Table 1, Figs. 4-6, SI |
| P-17 | Can derived numbers be recomputed (Keff, Δ, HK, Lc, ratios 2.06 and 2.65, slope ratio 3.7)? | C-CONSISTENCY.2 | pp. 9-11, 16, 18 |
| P-18 | Do figures show what the text says, with labelled axes and units? | C-CONSISTENCY.3 | Figs. 3-6, S1, S2 |
| P-19 | Where panels present separate measurements, do they show different data? | C-CONSISTENCY.4 | Fig. 6b-d; Fig. 4; Pd(3) versus Cu(2) |
| P-20 | Is the number of independent samples per thickness and the unit of replication stated? | C-STATISTICS.1 | Figs. 4-6 |
| P-21 | Are conclusions based on effect sizes with uncertainties (A, slopes) and not on trends of three or four points? | C-STATISTICS.2 | pp. 14, 16 |
| P-22 | Are analysis choices disclosed (choice of Hz per sample, Hx > 90 mT window, which images are shown, Pd-series averaging)? | C-STATISTICS.3 | pp. 9, 13, 14 |
| P-23 | Is the scatter of the data what the measurement should give (A(Hx) plateau, Fig. 6c; S1 and S2 fits)? | C-STATISTICS.4 | Figs. 6c, S1, S2 |

### Ad hoc items

Technique: DW velocity in the creep regime by MOKE with IP field (headline claim: ratio 50,000).

| Item | Question | Source | Where |
|---|---|---|---|
| P-24 | For velocities below 1e-5 m/s, are displacement, number of pulses, resolution and uncertainty stated, and is the OOP field, including the OOP component from IP misalignment, known well enough given exponential field sensitivity of creep? | ad hoc; benchmark Lemerle et al. 1998 (velocity measured down to the creep regime, ln v scaling with H^-1/4) [C-006]; Jeudy et al. 2018 [C-001] | pp. 5, 13, 15 |
| P-25 | Is the asymmetry compared between samples and between series at a common reduced drive (Hz/Hd) and in the same regime, given that asymmetry depends on regime? | ad hoc; benchmark Davydenko et al. 2025 [C-005] (asymmetry strongest in creep, vanishes toward flow); Jeudy et al. 2018 [C-001] | pp. 13, 15, 18 |
| P-26 | Is the creep law (ln v against Hz^-1/4, with exponent) shown over the field range actually used for Fig. 6, for both walls? | ad hoc; benchmark Lemerle et al. 1998 [C-006] | p. 18, Fig. S1 |

Technique: STM roughness and lateral periodicity (headline claims: comparable rms roughness, larger periodicity).

| Item | Question | Source | Where |
|---|---|---|---|
| P-27 | Are rms roughness and the autocorrelation length quoted with scan size, number of images, detrending and tip effects, given that Sq depends on scan size and that a 500 nm image holds only a few 90 nm islands? | ad hoc; standard practice, no source cited (the review dropped the source C-011 in Phase 7: its abstract does not address scan-size dependence): unverified judgement | pp. 8-10 |
| P-28 | Is the roughness at the buried Co interfaces that pin the wall measured (after the Pd cap), or only the free surfaces during growth? | ad hoc; benchmark: Davydenko et al. 2017 [C-008] (separate bottom and top interface contributions), abstract only: unverified judgement | pp. 4, 8-10 |

Technique: creep and depinning analysis, Larkin length (supports the mechanism claims).

| Item | Question | Source | Where |
|---|---|---|---|
| P-29 | Are the correlation length ξ and Larkin length Lc obtained as in the cited method (from fitted kBTd and Hd), or is ξ assigned from morphology, and are the fit parameters and uncertainties reported? | ad hoc; benchmark Jeudy et al. 2018 [C-001]; Géhanne et al. 2020 [C-002] | pp. 17-18, 23-24 |

Technique: DMI estimate from the velocity minimum versus IP field.

| Item | Question | Source | Where |
|---|---|---|---|
| P-30 | Is the DMI field taken where the method is reliable, with an uncertainty, and is its possible contribution to the asymmetry bounded before it is neglected? | ad hoc; benchmark Vaňatka et al. 2015 [C-012] and Kim et al. 2019 [C-013], abstracts only: unverified judgement | pp. 13, 25 |

## Part B: Reference triage

Record check: all 30 references with a DOI (29 main plus S2) were run through `scripts/verify_citations.py` with the shared cache. Result: 29 matches, 1 flagged mismatch. The mismatch (ref. 10) is a first-author name form ("Mihai Miron" in the record, "Miron" in the paper), not a different work. For ref. 24 the record title carries MathML and was compared by hand: it matches. No correction, expression of concern or retraction notice was reported or seen for any of them (Crossref had no update notices; OpenAlex flags none retracted for the four checked there). References [S1], [S3], [S4] in the SI are the same works as [29], [25], [26].

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [19] Davydenko 2024, ACS Appl. Electron. Mater. | Source of the whole Pd-series comparison data (Sq, R, Hc, Ha, Asat); basis of the claim that the Cu-series exceeds it | pp. 2-3, 6, 9, 10, 12, 15 | matches | none found | high |
| [20] Davydenko 2025, Phys. Rev. B | Supports that asymmetry is a creep-regime effect that vanishes toward flow; basis of the interpretation | pp. 3, 13, 17 | matches | none found | high |
| [29] Jeudy 2018, Phys. Rev. B | Basis of the creep/depinning fit for Hd and of Eq. (2) | pp. 18, 23 | matches | none found | high |
| [27] Géhanne 2020, Phys. Rev. Research | Theoretical support that the pinning correlation length is set by the DW width | pp. 17-18 | matches | none found | high |
| [28] Lemerle 1998, Phys. Rev. Lett. | Basis of the creep exponent 1/4 | p. 18 | matches | none found | medium |
| [22] Ivanov 2011, J. Appl. Phys. | Source of the Cu growth description and of the statement that the Cu lattice parameter is bulk-like at 2 nm, hence that Pd and Co relaxation does not depend on Cu thickness | pp. 6-7 | matches | none found | medium |
| [23] Skaugen 2019, Phys. Rev. B | Source of Eq. (1) for HK | p. 11 | matches | none found | medium |
| [24] Davydenko 2017, Phys. Rev. B | Source of the exchange constant A = 25 pJ/m used in Δ, HK, σ | p. 11 | matches (title by hand) | none found | medium |
| [25] Vaňatka 2015; [26] Kim 2019 | Basis of the DMI-from-minimum method and Eq. (S3) | pp. 13, 25 | match | none found | medium |
| [21] Pashenko 2025 | Method for microcoil pulse correction (not the creep data) | p. 5 | matches | none found | low |

Background, low priority, record matches, no notices: [1]-[6] (applications), [7], [8] (DMI), [9], [10] (spin-orbit torque), [11]-[13] (asymmetric expansion and DMI), [14]-[18] (chiral damping). One of these, [17], is cited for "Evidence for chiral damping in Cu/CoFeB/W was obtained by Brillouin light scattering" and its record title is "Chiral damping of magnons"; its content was not opened. [S2] (Díaz Pardo 2017) matches and is background for the fit exponents.

Incomplete or placeholder citations: none found. Every in-text number has an entry. The SI has its own list [S1]-[S4].

Relevant work not cited, where a specific source can be named:
- Lavrijsen et al., Phys. Rev. B 91, 104414 (2015), doi:10.1103/PhysRevB.91.104414 [C-009]: asymmetric bubble expansion under IP field in nominally symmetric Pt/Co/Pt films that changes strongly with growth conditions of one interface and that existing creep theory based on DW energy did not explain. A reader would expect it because the present system is also nominally symmetric Pd/Co/Pd and the asymmetry is tuned by growth morphology. Abstract only.
- Pellegren, Lau, Sokalski, Phys. Rev. Lett. 119, 027203 (2017), doi:10.1103/PhysRevLett.119.027203 [C-010]: the stiffness of Dzyaloshinskii DWs is anisotropic and depends on the length scale of deformation, which changes creep mobility. A reader would expect it as a competing, length-scale-dependent mechanism for chirality-dependent creep. Abstract only.

## Reading list for Phase 4 (high priority): [19], [20], [29], [27]
