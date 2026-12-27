# Review of "Anomalous Quantum Griffiths Singularity in Nanocrystalline Nb2.5Sn Thin Films"

| | |
|---|---|
| Paper | arXiv:2612.16357, v1 (10 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-19; no ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

**Limits stated first.** The paper's supplementary information (Figs. S1 to S3: SEM of the 11 to 13 nm films and the scaling collapses) was not supplied and could not be found. Of the six outside sources that carry the review, four were read in full (refs. [28], [32], [45], [46]; for [28] both the preprint and the published text, for the others the arXiv preprints); ref. [29] was read at abstract level only (publisher abstract); ref. [17] was reached only through a publisher summary that does not bear on the statement it is cited for, and statements that rest on it are marked unverified. The citation verification line above is therefore `partial`.

## 1. Summary

The paper reports magnetoresistance isotherms of sputtered Nb2.5Sn films of 11 to 13 nm. In perpendicular field (13 and 11 nm) and parallel field (12 nm) the crossing points of neighbouring isotherms do not meet at one point, and the field at which they cross rises with falling temperature and then falls again below about 1 to 2 K. A finite-size-scaling analysis gives an effective exponent zν that grows toward a fitted field, which the authors read as a divergent exponent and a quantum Griffiths singularity (QGS). They attribute the non-monotonic boundary to superconducting fluctuations from a reduced superfluid stiffness, say it is not spin-orbit driven, and present Nb2.5Sn as a new QGS platform. What holds: the sheet-resistance data, the spread of crossing points and the non-monotonic crossing locus are shown, in three films. What does not hold as written: the divergence of zν rests on one data point per panel, a two-parameter fit with a fixed exponent product and scaling collapses that are not available; the mechanism, including "fluctuations rather than spin-orbit coupling", is asserted without a measurement on these films; and the 11 nm film's "transition" and the thickness-tuning claim lack a controlled basis. The single most important reason is that the divergence and the mechanism are what make the result a QGS and a new platform, and neither is tested.

**In plain language.** The authors cool thin metal films and watch how their electrical resistance changes in a magnetic field. They see a pattern similar to one reported in lead films and call it a rare kind of quantum transition. The pattern is visible in their data. But the evidence that it is the rare transition, and the explanation they give for why it appears, rest on a handful of points and on measurements made on other films.

## 2. What the paper establishes

- Sheet resistance of 9 to 15 nm films rises with falling thickness, and films below 13 nm show a negative temperature coefficient above a few kelvin (A-04, A-05); the 11 and 12 nm films show a small re-entrant rise in R(T) (A-06, partly).
- The isotherm crossing points in field are spread over a wide window, not a single point, for the 13 nm film in perpendicular field, and are absent in parallel field for that film (B-01, B-04).
- The locus of crossing fields is non-monotonic in temperature in the 13, 12 and 11 nm films, strongly so in the two thinner films (B-02). That observation, with the caveat that the locus is not shown to be a phase boundary, stands.
- The values Js(0) ≈ 8 K (23 nm) and ≈ 32 K (55 nm) quoted from the authors' earlier work match that paper (E-04), and the 2D activated-scaling exponents ν ≈ 1.2, ψ ≈ 0.5 are supported by the cited 2D numerical study (F-07, in part).
- The earlier-literature statements are consistent with the Pb paper: standard QGS systems have a monotonic boundary (F-03; primary sources not opened), the Pb anomaly peaks and then falls (F-04), and the Pb paper attributes its anomaly to fluctuations with strong spin-orbit interaction (F-01, in part; the paper's wording puts SOI first).
- Methods done well: the raw isotherms are plotted next to the extracted crossing points; the scaling procedure follows the published Pb procedure; the deposition conditions are given.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The divergence of the critical exponent is not demonstrated (C-02, C-05; C-01)

The statement "a divergent critical exponent near the quantum critical point" rests on Eq. (3) fitted with νψ fixed at 0.6 and two free parameters (C and the critical field). In Fig. 3b (13 nm) the largest measured zν is about 2.1 at 2.18 T while the curve diverges at 2.46 T, outside the data. In Fig. 3c (the same film) a second divergence is fitted at 1.70 T from three points (zν ≈ 8.8, 2.7, 2.1), in the opposite direction in field; the text mentions only the first. In Fig. 4d (12 nm) one point (zν ≈ 10.6 at 1.35 T) lies near the fitted 1.25 T, and the other six lie between 0.7 and 2.4; in Fig. 4h (11 nm) the largest zν is 2.4 at 2.2 mT, 0.4 mT above the fitted field. No uncertainty is given on any zν, no alternative non-divergent form is fitted, and the collapses from which zν is extracted are in Figs. S2 and S3, which were not supplied (C-01, Cannot Evaluate, Minor: the paper provides them; the gap is in access). The Pb work that supplied the method (C-001) quotes zν with an uncertainty (3.42 ± 0.25 for one group). What the data show is that zν grows with approach to fields of 1.7 to 2.46 T (13 nm), 1.25 T (12 nm) and 1.8 mT (11 nm). Resolution: zν with uncertainties at finer field spacing near the singular field, a comparison fit, one critical field per film, and the collapses.

#### I-2: The mechanism is asserted, not tested (E-01, E-02; B-03, E-03)

The abstract attributes the anomaly to fluctuations "manifested by a large decrease in the superfluid stiffness". No stiffness is shown for the 11 to 13 nm films; the 8 K value is a 23 nm film from the earlier paper (C-002, E-04), whose Tc (about 7.5 K) is far above that of the films studied (zero resistance below about 3 K). No fluctuation-conductivity fit is made, although the Pb paper shows how, and finds that fluctuation conductivity theory (with the strong-SOI Cooperon in the published text) reproduces the non-monotonic locus (C-001). The rare-region reading of the spread of crossing points (B-03, Minor: hedged, and tested by the scaling analysis rated in I-1) is likewise not separated from that explanation. The conclusion that the anomaly is driven "by enhanced superconducting fluctuations rather than spin-orbit coupling" has no test behind it: there is no weak-antilocalization or Hc2(T) analysis, Hall data mentioned in Methods are not shown, and the spin-orbit strength is described as "expected to be moderate" with no source (E-03, Minor on its own because the paper hedges it; the unhedged conclusion is E-02). A single feature, the 12 K maximum assigned to local pairing onset, does not move in 9 T (Fig. 2c). Resolution: Js(T) and Hc2(T) of these films, a fluctuation-conductivity fit of the R(B,T) family, and a WHH or weak-antilocalization analysis.

#### I-3: "A new platform" and "an anomalous manifestation of quantum criticality" outrun the evidence (F-06)

What stands is a non-monotonic isotherm-crossing locus in three films (B-02), an effective zν that grows toward fitted fields (C-02) and re-entrant R(T) in the thinner films (A-06). That the locus is a quantum-critical boundary, that zν diverges at one critical field, that the 11 nm film undergoes a transition, and that the mechanism is the one stated are each unestablished (I-1, I-2, I-5). The same phenomenology (spread of crossings, boundary that bends down, growing zν with the activated law and νψ = 0.6) is reported for ultrathin Pb films, where the published paper ties it to superconducting fluctuations with strong SOI and reproduces the locus with fluctuation conductivity (C-001): a locus of this shape does not by itself show quantum criticality. The paper's description of that precedent as an attribution to strong SOI (F-01) is a looser reading of it, not an error that undoes the contrast the paper draws; its contrast ("SOI moderate in Nb2.5Sn") is untested (E-02, E-03). Whether the LAO/KTO source attributes its anomaly to strong SOI could not be checked (F-02, Cannot Evaluate; its abstract names quantum fluctuations and conductivity corrections). Resolution: rest the novelty on the material and on measured evidence for the critical behaviour and its mechanism.

#### I-4: A thickness above the coherence length is asserted and conflicts with the paper's own field scale (A-03)

The abstract framing ("relatively thick films", "> coherence length ~ 4 nm") is given without a derivation of ξ. With ξ = (Φ0/2πBc2)^(1/2), ξ = 4 nm corresponds to 20.6 T, whereas the 13 nm film is insulating on cooling above about 3 T, its resistive downturn on cooling is gone at about 2 T and above (Fig. 2c), and its crossing locus ends at 2.23 T; a scale of 2.5 to 3 T gives ξ ≈ 10.5 to 11.6 nm and 2 T gives 12.8 nm, comparable to the 11 to 13 nm thickness (calculation; the crossing field is not strictly Bc2, so this is an inconsistency check). The earlier paper (C-002, Fig. 4) gives a perpendicular Hc2 that already corresponds to ξ ≈ 5.5 nm for a 22 nm Nb2.5Sn film, and no numerical ξ in its text. The analysis uses 2D exponents while describing the films as thick, and later as "an effective 2D regime". Resolution: Bc2(T) of these films, the criterion, and ξ(0) with uncertainty.

#### I-5: The 11 nm transition and the thickness-tuning claim lack a controlled basis (D-03, D-04)

The 11 nm film's resistance never falls below about 21 kΩ (3.3 R_Q) at 0.4 K and decreases by 18 % from its 3 K maximum; the "SIT" is a change of sign of dR/dT at 1.4 to 14 mT, a field scale that magnet remanence could reach (speculation; no field calibration is given). The tuning claim compares Bc* of 2.46 T or 1.70 T (13 nm, perpendicular), 1.25 T (12 nm, parallel) and 1.8 mT (11 nm, perpendicular): two orientations, one film per thickness as far as stated, thickness by profilometer without uncertainty, and the same nominal film plotted with peak Rsq differing by up to 60 % between figures (Q-1). No trend with thickness or disorder is shown. Resolution: a same-orientation thickness series with replicates, thickness by reflectivity, and the low-temperature resistive state of the 11 nm film.

## 4. Minor and cosmetic points

- A-02: the grain size "∼ 30 − 50 nm" for the 11 to 13 nm films has no image behind it in the main text (SEM only for 9 nm; Fig. S1 unavailable); the earlier paper gives 36 to 9 nm by XRD (Cannot Evaluate).
- A-06, A-07: re-entrance is plotted for 11 and 12 nm, not for 13 nm (shoulder only); the 9 nm film is described as monotonic but Fig. 1a shows a maximum near 12 K and a minimum near 8 to 9 K (about 3 kΩ dip).
- B-03: "rare-region effects dominate" is an interpretive remark made from the spread of crossings alone (Unsupported, hedged by "suggests"); the test the paper then offers is the scaling analysis (see I-1).
- C-01: the scaling collapses are only in Figs. S2 and S3, so the central evidence of the scaling analysis is absent from the main text and was not available to this review (Cannot Evaluate).
- E-03: "SOI in Nb2.5Sn is expected to be moderate" has no source or measurement (hedged in the Discussion, dropped in the Summary; the consequence is rated under E-02).
- F-01, F-02: the paper writes that the Pb anomaly was "attributed to the strong spin–orbit interaction"; the cited paper attributes it to superconducting fluctuations acting with strong SOI (it reports that SOI alone, through WHH, does not reproduce the boundary), so the sentence should say so (Partially Supported). Whether the LAO/KTO paper attributes its anomaly to strong SOI could not be checked: only its abstract was read, and it names quantum fluctuations and conductivity corrections.
- B-05: the Summary says "SMT", while Fig. 2c shows insulating behaviour at high field.
- C-03, C-04: Bc* = 2.46 T (text) is labelled Bc** in Fig. 3b, and a second value, 1.70 T, is shown in Fig. 3c; the text's direction of divergence matches Fig. 3c and not Fig. 3b; Eq. (3) is undefined for B < Bc**.
- C-06: Bc* = 1.8 mT is a fit parameter below the lowest measured point and close to plausible remanent-field values.
- D-01, D-02: no field data for 14 and 15 nm films; the parallel-field transition is shown for one film (12 nm).
- E-05, E-06: the granular-charging picture is plausible but untested; Js comparable to the gap is hedged and untested.
- F-04, F-05, F-07: the word "only" in "reported only in two other systems" was not checked (the LAO/KTO abstract confirms the anomalous boundary in perpendicular field); the earlier paper gives about 11 nm for the insulating crossover (13 nm is its temperature-coefficient threshold); ref. [45] concerns quasi-1D wires and supports ψ but not ν = 1.2 for 2D (ref. [46] supports the 2D values).
- Cosmetic and presentation: the Fig. 4 caption ends at panel (g), and describes "(d)" as the scaling for both films while panel (h) is cited in the text; "Larkin et al." has no reference entry; the competing-interests statement is template text; the "InOx and TiN" citation (refs. 3, 14, 15) names no TiN source in the titles; "Hall measurements" are described and not shown.

## 5. Concerns raised at intake

None (standard review). The intake question was not asked because the run was automated.

## 6. References

Read in full: [28] Liu et al. (Pb; preprint v1 and the published text): supports the shape of the boundary and the scaling method; attributes the anomaly to superconducting fluctuations, with strong SOI in the published text and SOI alone (WHH) rejected, so the paper's "attributed to strong SOI" is only partly what it says (C-001, corrected in Phase 7: the preprint alone had been read first). Preprint versions:  [32] Poojary et al. (earlier work): supports the Js numbers, the composition and the insulating crossover near 11 nm; gives no ξ value in the text read and no Js for the films studied (C-002). [46] Kovács and Iglói: supports ν ≈ 1.24, ψ ≈ 0.48, νψ ≈ 0.6 in 2D (C-004). [45] Del Maestro et al.: quasi-1D wires; supports the activated-scaling form, not the 2D values (C-003). Not read beyond a summary: [29] Wang et al. (LAO/KTO) (C-005), abstract only: it confirms the anomalous boundary in perpendicular field and does not mention SOI; [17] Xing et al. (Ga films) (C-006), publisher summary only, unverified. The other 39 references were checked for bibliographic match only (all matched) and were not opened.

## 7. Methods

Sound: the deposition conditions are given; raw isotherms are shown with the crossings; the scaling procedure follows the published one; Js(0) is correctly quoted from the earlier paper. Gaps: no thickness uncertainty, no XRD, EDX or SEM of the measured films in the main text; no measurement current, heating test, thermometer or field calibration, or field-alignment statement; crossing points have no uncertainties; scaling fits have two free parameters, fixed exponents and 3 to 9 points; the same nominal film differs by 10 to 60 % in Rsq between figures; data on request only. A resistivity estimate, ρ = Rsq·t ≈ 1×10^-2 to 2×10^-2 Ω·cm (calculation), fits a weakly connected granular network. See `05_methods.md`.

## 8. What would settle the open questions

Smallest set that would resolve the Major findings: (1) Js(T) and Hc2⊥,∥(T) on the 11, 12 and 13 nm films, giving ξ and the stiffness (I-2, I-4); (2) zν with uncertainties and the scaling collapses at finer field spacing near each fitted field, one critical field per film, with a non-divergent comparison fit (I-1); (3) a fluctuation-conductivity (Aslamazov-Larkin plus density-of-states) fit of the R(B,T) family and a WHH or weak-antilocalization analysis (I-2). Further: (4) the low-temperature resistive state of the 11 nm film, measurement-current and heating tests, thermometer and field calibration, and the remanent field (I-5); (5) a same-orientation thickness series with replicates and thickness by reflectivity (I-5); (6) the supplementary information and the raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: films 11 to 13 nm thick, "> coherence length ~ 4 nm" | established in part |
| B-02: the critical field changes non-monotonically with temperature | established |
| C-02: a divergent critical exponent, indicating a QGS | established in part |
| E-01: attributed to fluctuations through a large decrease of superfluid stiffness | established in part |
| F-03: standard QGS has Bc rising to low T | established (primary sources not opened) |
| F-06: a new platform for QGS; an anomalous manifestation of quantum criticality | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition is the same across thicknesses | 1 | Supported | none | Medium |
| A-02 | Grain size 30 to 50 nm in the 11 to 13 nm films | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | The films are thicker than the coherence length | 2 | Partially Supported | Major | Medium |
| A-04 | Negative temperature coefficient of resistance in all films | 1 | Supported | none | High |
| A-05 | Rsq rises and Tc falls with decreasing thickness | 1 | Supported | none | Medium |
| A-06 | Re-entrant behaviour for the thinner films (< 14 nm) | 1 | Partially Supported | Minor | Medium |
| A-07 | No re-entrance in the 9 nm film; Rsq increases monotonically | 1 | Contradicted | Minor | Medium |
| B-01 | Multiple crossing points, not a single crossing | 2 | Supported | none | High |
| B-02 | The critical field changes non-monotonically with temperature | 2 | Supported | none | Medium |
| B-03 | Multiple crossings reflect coexisting regions and rare-region physics | 2 | Unsupported | Minor | Medium |
| B-04 | No crossing in parallel field for the 13 nm film | 1 | Supported | none | High |
| B-05 | The transition is called an SMT in the Summary | 1 | Contradicted | Minor | Medium |
| C-01 | Scaling collapse confirms finite-size scaling | 2 | Cannot Evaluate | Minor | Medium |
| C-02 | Divergent critical exponent, indicating a quantum Griffiths singularity | 2 | Partially Supported | Major | Medium |
| C-03 | Bc* = 2.46 T from the activated scaling fit | 2 | Partially Supported | Minor | Medium |
| C-04 | The divergence is on the superconducting side | 2 | Partially Supported | Minor | Medium |
| C-05 | Divergence at Bc* ≈ 1.25 T for the 12 nm film | 2 | Partially Supported | Major | Medium |
| C-06 | Bc* = 1.8 mT for the 11 nm film | 2 | Partially Supported | Minor | Medium |
| D-01 | No field-driven transition above 13 nm; insulating below 10 nm at zero field | 1 | Partially Supported | Minor | Medium |
| D-02 | SIT in parallel field for the more disordered film | 2 | Partially Supported | Minor | Medium |
| D-03 | The 11 nm film exhibits a field-induced SIT | 2 | Unsupported | Major | Medium |
| D-04 | The anomalous QGS can be tuned by disorder and thickness | 2 | Unsupported | Major | Medium |
| E-01 | Fluctuations, shown by a large decrease in superfluid stiffness, drive the anomalous boundary | 2 | Partially Supported | Major | Medium |
| E-02 | Fluctuations rather than spin-orbit coupling | 2 | Unsupported | Major | Medium |
| E-03 | SOI in Nb2.5Sn is moderate | 2 | Unsupported | Minor | Medium |
| E-04 | Js decreases with thickness; Js(0) ≈ 8 K at 23 nm | 1 | Supported | none | High |
| E-05 | Phase coherence and charging explain the re-entrant R(T) | 2 | Partially Supported | Minor | Medium |
| E-06 | Js may become comparable to the gap in thinner films | 2 | Unsupported | Minor | Medium |
| F-01 | The Pb anomaly was attributed to strong spin-orbit interaction | 1 | Partially Supported | Minor | Medium |
| F-02 | The LAO/KTO anomaly was attributed to strong spin-orbit interaction | 1 | Cannot Evaluate | Minor | Low |
| F-03 | Conventional QGS has Bc rising to low temperature | 1 | Supported | none | Medium |
| F-04 | Two earlier systems show a peak and decrease of Bc | 1 | Partially Supported | Minor | Medium |
| F-05 | The earlier paper found an insulating crossover for Sn-rich films below 13 nm | 1 | Partially Supported | Minor | Medium |
| F-06 | A new platform for QGS and an anomalous manifestation of quantum criticality | 2 | Partially Supported | Major | Medium |
| F-07 | ν = 1.2 and ψ = 0.5 are the 2D infinite-randomness values | 1 | Partially Supported | Minor | High |
| F-08 | QPTs in thin films reveal how disorder and fluctuations shape ground states | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Anomalous quantum Griffiths singularity in ultrathin crystalline lead films, Nat. Commun. 10, 3633 (2019) (ref. 28; arXiv:1809.09353v1 and the published text read) | full_text | corrected (the review's first reading of the preprint alone was wrong about the SOI attribution) |
| C-002 | Poojary et al., Tuning of superconducting properties with disorder in NbxSn nanocrystalline thin films, J. Alloys Compd. 1058, 186937 (2026) (ref. 32; preprint arXiv:2603.00954v1 read) | full_text | confirmed |
| C-003 | Del Maestro et al., Infinite randomness fixed point of the superconductor-metal quantum phase transition, Phys. Rev. Lett. 101, 035701 (2008) (ref. 45; preprint read) | full_text | confirmed |
| C-004 | Kovács and Iglói, Renormalization group study of the two-dimensional random transverse-field Ising model, Phys. Rev. B 82, 054437 (2010) (ref. 46; preprint read) | full_text | confirmed |
| C-005 | Wang et al., Effectively tuning the quantum Griffiths phase by controllable quantum fluctuations, Sci. Adv. 10 (2024) (ref. 29; publisher abstract read) | abstract | confirmed (for F-04 only; F-02 not checked) |
| C-006 | Xing et al., Quantum Griffiths singularity of superconductor-metal transition in Ga thin films, Science 350, 542 (2015) (ref. 17; publisher summary read, silent on the statement) | abstract | unverified |

The 39 other references of the paper were looked up by identifier and matched the text of the list (checklist step, Phase 1); they carry no citation id because no statement of this review rests on their content.

## Appendix C: Limits of this review

- The supplementary information (Figs. S1 to S3) was not supplied; claims resting on it are Cannot Evaluate (A-02, C-01).
- Ref. [29] was read at abstract level only and ref. [17] through a publisher summary; F-02 is Cannot Evaluate, and F-03 rests partly on a secondary statement in [28].
- Refs. [32], [45], [46] were read as arXiv preprints, not as the journal versions; ref. [28] was read in both versions, and the two differ on the role of SOI (F-01).
- No literature search for other reports of an anomalous boundary or for work citing this paper was made (the paper is newly posted).
- Values read from plots carry the reading uncertainties given in `00_extraction.md`; no raw data were available.
- The remanent-field and A15 resistivity remarks are the reviewer's recollection and are marked as speculation or unverified where used.
