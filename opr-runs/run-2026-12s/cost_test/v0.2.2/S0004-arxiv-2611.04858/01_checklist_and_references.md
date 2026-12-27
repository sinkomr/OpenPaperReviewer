# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: four-point electrical resistance (in situ), dilatometry (in situ), heat-flux DSC (in situ), BSE-SEM and dark-field/bright-field TEM of water-quenched specimens. Ad hoc items were written for all four (resistance, DSC, dilatometry, TEM/SEM), plus one cross-cutting item on sample comparability. No user concerns (standard review, no `user` items). No core-card item was dropped: C-PROCESSING applies (R/R_min normalization, DSC and dilatometric baselines), C-UNCERTAINTY applies (temperatures, onset values, R/R_min).

### Core cards

| Id | Question (short form) | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data behind the main results available, with an identifier? | C-AVAILABILITY 1 | Data availability, p. 18 |
| P-2 | Is the analysis described well enough to repeat (baselines, normalization, peak identification)? | C-AVAILABILITY 2 | Sec. 2, 3.1–3.3 |
| P-3 | Does each headline quantity (transformation temperatures, onsets, minima) carry an uncertainty and a stated method? | C-UNCERTAINTY 1 | Sec. 3.1–3.3, 4.1 |
| P-4 | Are uncertainties carried into derived quantities (intervals, "narrower", onset differences)? | C-UNCERTAINTY 2 | Sec. 3.1–3.3, 4.2 |
| P-5 | Is the calibration (temperature, heat flow, length, resistance) of each instrument described? | C-UNCERTAINTY 3 | Sec. 2.2–2.4 |
| P-6 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | Sec. 3 |
| P-7 | Protection against expectation (blinding, fixed analysis, selection of images)? | C-CONTROLS 2 | Sec. 3.4–3.5 |
| P-8 | Is every ordinary alternative to each headline interpretation tested by measurement, not only argued? | C-CONTROLS 3 | Sec. 3.1, 4.1, 4.2 |
| P-9 | Is every step from raw to plotted data described (normalization, smoothing, baselines, offsets)? | C-PROCESSING 1 | Fig. 1–3 |
| P-10 | Is unprocessed data shown or available for the key results? | C-PROCESSING 2 | Fig. 1–3, data statement |
| P-11 | Do the features survive reasonable changes in processing choices? | C-PROCESSING 3 | Sec. 3.1–3.3 |
| P-12 | For tier-3 claims, evidence proportional (none are tier 3; check the strongest-worded claims, "excellent agreement") | C-EVIDENCE 1 | Abstract, Sec. 4.3 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | Sec. 4 |
| P-14 | Does each conclusion in the abstract and Section 5 correspond to a result, no more strongly worded? | C-EVIDENCE 3 | Abstract, Sec. 5 |
| P-15 | Any value beyond an established limit or far from published values (heat flow, expansion coefficient, transformation temperatures)? | C-EVIDENCE 4 | Fig. 2, 3 |
| P-16 | Same samples and values throughout (text, figure, caption, conclusion)? | C-CONSISTENCY 1 | Whole paper |
| P-17 | Can quoted and derived numbers be recomputed? | C-CONSISTENCY 2 | Sec. 3, 4 |
| P-18 | Do the figures show what the text says (axes, units, scale bars)? | C-CONSISTENCY 3 | Fig. 1–10 |
| P-19 | Separate panels or curves show separate data? | C-CONSISTENCY 4 | Fig. 1–10 |
| P-20 | Number of independent samples stated for each result, unit of replication named? | C-STATISTICS 1 | Sec. 2, 3 |
| P-21 | Conclusions based on effect sizes with uncertainties, not threshold or visual impression? | C-STATISTICS 2 | Sec. 3, 4.2 |
| P-22 | Analysis choices disclosed (how images and conditions were chosen, how baselines were drawn)? | C-STATISTICS 3 | Sec. 3 |
| P-23 | Scatter consistent with the stated measurement (smoothness of the curves against instrument noise)? | C-STATISTICS 4 | Fig. 1–3 |

### Ad hoc items (technique-specific; each names its benchmark; every benchmark is recorded as unverified judgement unless Phase 7 opens it)

| Id | Technique | Question | Benchmark | Applies at |
|---|---|---|---|---|
| P-24 | Resistance | Is the non-transformational (phonon / Matthiessen) contribution to R(T) defined, so a deviation can be attributed to a microstructural process, and is the temperature scale of the resistance rig tied to the others? | Hájek, Veselý, Cieslar, Mater. Sci. Eng. A 462, 339 (2006), doi:10.1016/j.msea.2006.01.175 (C-008; judgement on what a baseline needs: unverified) | Sec. 3.1, 4.1 |
| P-25 | Resistance | Is R/R_min, normalized to a different, alloy-specific minimum, a valid way to compare the size of features between alloys? | same; judgement | Fig. 1, Sec. 3.1 |
| P-26 | DSC | Are heat-flow units, baseline subtraction and temperature/heat-flow calibration stated, so that peak signs and magnitudes can be compared between alloys (peak area, not height)? | Boettinger, Kattner, Moon, Perepezko, in Methods for Phase Diagram Determination (2007), doi:10.1016/b978-008044629-5/50005-7 (C-009); ASTM E967 (temperature calibration of DSC), doi:10.1520/e0967-08 (C-010) | Fig. 2, Sec. 3.2 |
| P-27 | DSC | Is the assignment of overlapping exotherms (broad and sharp) supported by deconvolution or by a second heating rate (e.g. kinetics from shifts with rate), not by eye? | Boettinger et al., as above; judgement | Sec. 3.2, 4.1 |
| P-28 | Dilatometry | Is the baseline for a "microstructurally stable material" derived independently of the transformed state (e.g. from a reference run or from the cooling curve), and is the length scale calibrated? | ASTM E228 (push-rod dilatometer), doi:10.1520/e0228-22 (C-011; record only) | Fig. 3, Sec. 3.3 |
| P-29 | Dilatometry | Are onset and second-stage temperatures derived from the derivative (or equivalent) with a stated criterion? | judgement; no benchmark source | Sec. 3.3 |
| P-30 | TEM / SEM | Are ω (and α) sizes, number densities and fractions quantified from counted particles over several fields, with foil thickness, diffraction vector and ω variant stated, before saying one alloy has "lower density"? | Ballor et al., Int. Mater. Rev. 68, 26 (2023), doi:10.1080/09506608.2022.2036401 (C-012; for ω imaging practice; unverified judgement) | Sec. 3.4–3.5, Fig. 4–10 |
| P-31 | TEM | In water-quenched specimens, how is ω formed during the quench distinguished from retained ω_iso? | same; judgement | Fig. 7–10 |
| P-32 | Cross-cutting | Are the three alloys comparable except for Mo: composition (measured), impurity content (O), prior processing (cast vs forged), solution-treatment, grain size? | Li et al., Acta Mater. 106, 353 (2016), doi:10.1016/j.actamat.2015.12.046 (C-013; ω kinetics depend on composition and local chemistry; unverified judgement) | Sec. 2.1, Fig. 4 |

## Part B: Reference triage

Record checks come from Crossref DOI lookups (`verify_citations.py`, run once on the 36 references for which I found a DOI by bibliographic search, since the paper gives no DOIs): 35 matches, 1 mismatch. In Phase 1 all sources were reached at metadata level only: Springer, MDPI and Elsevier hosts are not reachable from this environment, so no cited work could be opened. (Phase 7 later read the abstracts of several of them, and the arXiv versions of [34] and [39] in full; `citations.json` and `07_verification.md` give the access level and status of each source.)

### References that arguments lean on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [15] Zháňal et al., Materials 12, 3570 (2019) | Basis for the claim that near R_min the microstructure is predominantly β (ω nearly dissolved, α not yet formed); neutron diffraction on Ti-15Mo; "under identical heating conditions" | Sec. 3.1 (p. 5), Intro p. 2–3 | matches | none found | high |
| [16] Zháňal et al., J. Mater. Sci. 53, 837 (2018) | Basis for interpreting all resistance features; "thoroughly described in [16]"; ω_ath re-forms on quench (Sec. 3.5) | Sec. 3.1, 3.5, 4.1 | matches | **correction published 2025-11-04** (Crossref: type "correction", DOI 10.1007/s10853-025-11753-1); content of the notice could not be read (publisher not reachable) | high (carries a correction and claims lean on it) |
| [32] Bartha et al., J. Alloys Compd. 867, 159027 (2021) | Source of the numbers "stabilization and growth of ω_iso begins approximately between 250 and 300 °C"; cited as in-situ high-energy X-ray diffraction "performed under identical heating conditions", although the title says ultra-fine grained Ti15Mo (Phase 7: the abstract shows that the non-deformed, solution-treated alloy is also studied) | Sec. 3.1 | matches | none found | high (key number; same-material check) |
| [35] Šmilauerová et al., Acta Mater. 61, 6635 (2013) and [36] Hansen et al., JOM 3, 881 (1951) | Sole support for "partitioning of molybdenum between β and ω phases results in a reduction of the lattice parameters of both phases" (basis of the dilatometric interpretation) | Sec. 3.3 | both match; [36] is a Ti–Mo/Ti–Cb phase-diagram paper, the cited statement concerns ω partitioning and lattice parameters | none found | high for the pair (theoretical basis of Fig. 3 interpretation); [36] fit with the statement is doubtful |
| [17] Zháňal et al., J. Appl. Cryst. 52, 1061 (2019); [33] Prima et al., J. Mater. Sci. Lett. 19, 2219 (2000); [23] Zháňal et al., Acta Phys. Pol. A 128, 779 (2015); [37] Nejezchlebová et al., Acta Mater. 110, 185 (2016) | Support for the initial resistance decrease being ω_ath dissolution, and for its reversibility. Sec. 3.1 cites "[23, 33]", Sec. 4.1 cites "[17, 33]" for the same statement; Sec. 4.1 adds "[23, 37]" for reversibility | Sec. 3.1, 4.1 | all match | none found | medium (supports H8, tier 1) |
| [34] Veverková et al., J. Mater. Sci. 61, 577 (2026) | Precedent for two superimposed DSC exotherms; also cited (with [16], [12]) for ω coarsening and fewer particles; the record is a β-Zr15Nb study | Sec. 3.2, 3.1, 4.1 | matches by author, year, venue and pages; paper's title omits "revealed by in situ methods" (record title) | none found | medium (supports H7) |
| [8] Devaraj et al. (2012); [11] Li et al. (2016) | Compositional partitioning accompanies ω formation; structural and chemical redistribution need not be simultaneous; used to rationalize two stages | Sec. 4.1 | match | none found | medium |
| [39] Gornostyrev and Katsnelson, PCCP 17, 27249 (2015) | Only support for the proposed semicoherent-interface relaxation as the origin of the resistance decrease | Sec. 4.1 | matches (paper's title truncated: "…embedded nanoparticles in,"; record: "…in metallic alloys") | none found | medium (supports a speculative step) |
| [28] Hájek, Veselý, Cieslar (2006) | Basis of the meander geometry and precision of resistance measurements | Sec. 2.2 | mismatch: year (reference text 2006; record 2007, vol. 462) | none found | medium (method) |
| [31] Boettinger et al. (2007); [29] Hunkel (2018); [30] Wagner (2018) | Method background for DSC and dilatometry | Sec. 2.3–2.4 | [31] matches; [29], [30] book chapters not looked up | none found | low |
| [2] Kolli and Devaraj; [9] Ballor et al.; [11] | "ω evolution, ω dissolution and subsequent α precipitation agrees well with previous studies" | Sec. 4.1 | match | none found | medium (supports H1 as established background) |
| [6], [40], [41] | Mo as strong β stabilizer | Sec. 4.2 | match | none found | low |
| [18] Sun et al.; [19] Xu et al. | Cited (with [14]–[17]) for "The transformation sequence involving ω formation, ω dissolution and α precipitation has been investigated in several Ti-Mo alloys using electrical resistance measurements, diffraction techniques and electron microscopy"; [19] is titled as a mechanical/corrosion/biocompatibility study of metal-injection-moulded Ti-12Mo | Intro p. 2 | match | none found | medium for [19] (fit with the statement doubtful; supports the novelty framing, H12) |

### Background references (low priority)

[1], [3], [4], [5], [7], [10], [12], [13], [14], [20]–[22], [24]–[27], [37], [38]: records match where a DOI was found (35 matches in all, including those listed above), no notices found. [1] (book), [14] (Trans. AIME 1968; not found in Crossref, pre-DOI), [26] (book), [29], [30] (book chapters) were not looked up (not checked). [14] could not be found in Crossref.

### Incomplete or placeholder citations and other reference problems in the text

- [36]: "JOM, vol. 3, p. 881–888, 881–888." has no year and a duplicated page range (record: 1951).
- [39]: title truncated ("…embedded nanoparticles in," the record ends "in metallic alloys").
- [34]: title as cited omits "revealed by in situ methods" (record), and year 2026 is the issue year (online 2025).
- [28]: year 2006 in the reference text; the volume is 2007.
- Typos in venue names: "Enginnering" in [3], "Mateialia" in [8].
- Sec. 3.4 refers to "Experimental methods section (Section 2.2)" for processing, which is in Sec. 2.1.
- [17, 33] versus [23, 33] for the same statement (resistance decrease = ω_ath dissolution): inconsistent but both resolve.
- [16]: a correction (4 Nov 2025) is registered against this article; the paper does not mention it.

### Relevant uncited work

None named with confidence. For the standard practices behind P-26 and P-28, ASTM E967 (doi:10.1520/e0967-08) and ASTM E228 (doi:10.1520/e0228-22) are the usual calibration references; they are benchmarks, not literature the paper should have cited.
