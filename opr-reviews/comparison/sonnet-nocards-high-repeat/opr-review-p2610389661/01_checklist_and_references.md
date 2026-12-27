# Phase 1: Checklist and reference triage

No technique cards installed (ablation). Techniques used in the paper, all counting as techniques with no card: single-crystal XRD in a DAC; powder neutron diffraction in a Paris-Edinburgh cell; Fe Kbeta XES with IAD analysis in a DAC; four-probe resistivity in a DAC. Mode: standard, no user concerns. Core cards used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md. Sub-agents were not used (see 07_verification.md).

## Part A: Checklist

### Core items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data for the main results available and where? | C-AVAILABILITY 1 | Data availability; neutron DOIs, CIFs; "upon request" for XES and transport |
| P-2 | Is the analysis described well enough to repeat (code or procedure)? | C-AVAILABILITY 2 | XES IAD, neutron magnetic refinement, FL fits |
| P-3 | Does every headline quantity carry an uncertainty and a stated origin? | C-UNCERTAINTY 1 | mu_ord, S/S0, Tc onsets, pressures, A |
| P-4 | Are uncertainties carried into derived quantities (pressure, S/S0, overlap ranges)? | C-UNCERTAINTY 2 | SC window 6.5 +/- 1 to 9.0 +/- 0.8; "80%" |
| P-5 | Is calibration of each quantitative measurement described (pressure gauges, XES reference, intensity scale)? | C-UNCERTAINTY 3 | Ruby, Au, Pb EOS; FeS2 reference; neutron scale factors |
| P-6 | Is there a control measurement where the effect should be absent? | C-CONTROLS 1 | XES reference compounds; neutron paramagnetic state; resistivity at T above Tc |
| P-7 | Were steps taken against expectation (blind analysis, fixed analysis)? | C-CONTROLS 2 | XES/neutron analysis |
| P-8 | Is every ordinary alternative to the headline interpretation tested by measurement? | C-CONTROLS 3 | orbital-selective claim; coexistence claim |
| P-9 | Is each processing step between raw and plotted data described? | C-PROCESSING 1 | XES normalization and IAD; neutron rescaling to common wavelength and background subtraction; XRD reconstruction |
| P-10 | Are unprocessed data shown or available for the headline results? | C-PROCESSING 2 | raw XES, raw neutron patterns |
| P-11 | Do the claimed features survive reasonable processing choices? | C-PROCESSING 3 | IAD window 7050-7060 eV; single magnetic peak fit range |
| P-12 | Is the strength of evidence in proportion to the size of the claim (tier 3)? | C-EVIDENCE 1 | coexistence; orbital selectivity |
| P-13 | Do independent kinds of measurement support each headline claim? | C-EVIDENCE 2 | all |
| P-14 | Does each conclusion in abstract and discussion trace to a result stated no more strongly? | C-EVIDENCE 3 | abstract, Discussion |
| P-15 | Does any value lie beyond established limits or far from others' best values? | C-EVIDENCE 4 | SC at 7.5-8.2 GPa vs 10-11 GPa in literature; moment 1.3-1.5 muB |
| P-16 | Does each quantity keep the same value in all sections? | C-CONSISTENCY 1 | 1.4 muB vs 1.3 muB; pressures; Tc |
| P-17 | Can derived numbers be recomputed from the reported ones? | C-CONSISTENCY 2 | Table S1 volumes; midpoints; A values; S/S0 values |
| P-18 | Do figures show what the text says, with readable axes? | C-CONSISTENCY 3 | Figs. 2-4 |
| P-19 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Fig. 2 versus Fig. S2; Fig. 4a versus 4b |
| P-20 | Is the number of independent samples per result stated (unit of replication)? | C-STATISTICS 1 | one crystal? one run per pressure? |
| P-21 | Are effect sizes with uncertainties used rather than thresholds? | C-STATISTICS 2 | Tc onsets, moment changes |
| P-22 | Were analysis choices disclosed (pressure points chosen, fit ranges, which curves shown)? | C-STATISTICS 3 | pressure mesh; FL fit range 2-40 K; Tc criterion |
| P-23 | Does the scatter fit the stated measurement? | C-STATISTICS 4 | S/S0 points; neutron patterns |

None of the core items was dropped; P-7 and P-11 are marginal for a physics paper but are answered in Phase 5.

### Ad hoc items (techniques with no card), field standard practice

| Item | Question | Source | Where |
|---|---|---|---|
| P-24 | Is resistive evidence for superconductivity of the standard kind (zero resistance, field and current dependence of the transition, or diamagnetic shielding with volume fraction)? | ad hoc; benchmark C-001 (Takahashi 2015) | Fig. 4b, D-claims |
| P-25 | Are pressures from different experiments (cells, media, gauges) cross-calibrated before pressure windows are compared? | ad hoc; benchmarks C-009 (Klotz 2009), C-010 (Strässle 2014), and the paper's own Tables S1/S2 | Methods; coexistence claim |
| P-26 | Is the XES-derived spin quantity calibrated against references of the same coordination and covalency, and is its sensitivity to covalency/metallization separated from spin? | ad hoc; benchmarks C-007 (Lafuerza 2020), C-008 (Vankó 2006) | Fig. 3a, XES claims |
| P-27 | Does evidence of coexistence of SC and magnetic order come from the same sample/volume or give the ordered and superconducting volume fractions? | ad hoc; benchmark C-003 (Zheng 2018, uSR volume fraction) | coexistence claim |
| P-28 | Is the ordered moment determined from enough magnetic reflections and with a stated nuclear scale, and is a hydrostatic medium used up to the highest pressures? | ad hoc; benchmarks C-002 (Chi 2016), C-003 (Zheng 2018) | Fig. 2, Table S2 |

Items P-25 to P-28 rest on sources opened in this run (C-001, C-002, C-003, C-007 and C-008 at abstract level, C-009 and C-010 at abstract level); none is an unverified judgement, though C-007 to C-010 were read at abstract level only.

## Part B: Reference triage

Record check was run with `scripts/verify_citations.py` on all references with DOIs (results in 07_verification.md and `citations.json`) and by hand. Notices: Ying 2017 (ref. 10) has a Publisher's Note, PRB 96, 159903 (an erratum-type notice; contents not accessible); Yamauchi 2015 (ref. 11) has an Erratum, PRL 116, 159901 (contents not accessible). No retraction or expression of concern found on any record.

### Reading list candidates

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 9 Takahashi 2015 | Source of the superconductivity background; stated source of "Tc ≈ 24 K" and of the insulator-metal transition | Intro p. 2; Results pp. 2-3; Methods p. 7 | matches | none | high |
| 24 Chi 2016 | Sole outside support for the "anomaly at 1 GPa" that the structural claim is said to explain; "previous studies were limited to low pressure" | pp. 2, 6 | matches | none | high |
| 22 Zheng 2022 (BaFe2Se3) | Comparison compound; source of "2.8 muB" and "RIXS and neutron"; supports Tc-itinerant-fraction correlation | pp. 2, 6 | matches | none | high |
| 28 Vankó 2006 | Basis of the XES method: Kbeta' satellite scales with local spin moment | p. 3 | matches | none | high |
| 29 Lafuerza 2020 | Basis of XES interpretation; covalency sensitivity | pp. 3, 6 | matches | none | medium |
| 27 Rueff 2001 | IAD method source | Methods | matches | none | medium |
| 11 Yamauchi 2015 | Source for superconductivity at 24 K (cited as [9]) | p. 2 | matches | Erratum PRL 116, 159901 | medium |
| 16 Caron et al. | Sole source cited for ambient TN and moment | p. 2 | mismatch: DOI 10.1103/PhysRevB.85.180405 is "Orbital-selective magnetism in the spin-ladder iron selenides Ba1-xKxFe2Se3" (Caron, Neilson, Miller, Arpino, Cava, McQueen), not "Magnetic order in the iron-based spin-ladder compound BaFe2S3" | none | medium |
| 18 "Nambu" PRB 92, 054520 | Theory/support for orbital-selective Mott picture | p. 2 (with 17-20) | not found: DOI 10.1103/PhysRevB.92.054520 returned no record at Crossref or doi.org | none | medium (record cannot be found) |
| 20 Craco and Leoni 2018 | Theoretical basis: "Multiorbital Hubbard and DMRG calculations show ... stripe magnetism coexists with partially itinerant carriers" | p. 2 | matches | none | medium |
| 32 Craco and Leoni 2020 | Theoretical basis for the itinerant-orbitals claim (BaFe2Se3) | p. 5 | matches | none | medium |
| 44 Klotz 2009 | Hydrostaticity of Daphne 7373 | Methods p. 6 | matches | none | medium |
| 40 Strässle 2014 | Pb pressure marker EOS | Methods p. 6 | matches | none | medium |
| 37 Amigó 2021 | Synthesis with Fe excess; (not cited for sample dependence) | Methods p. 6 | matches | none | low (opened for the "same batch" claim) |
| 10 Ying 2017 | Prior XES on BaFe2Se3 (novelty context); "non-hydrostaticity can suppress SC fraction" | Methods p. 6 | matches | Publisher's Note PRB 96, 159903 | medium |
| 26 Rueff 1999 | XES method precedent | p. 3 | matches | none | low |
| 21 Ootsuki 2015 | "supporting spectroscopic evidence" for OSMP | p. 2 | matches | none | low |

### Background (low priority, one line)

Refs 1-8, 12-15, 17, 19, 23, 25, 30, 31, 33-36, 38, 39, 41-43 are background, method-software or instrument references; records matched wherever checked (refs 1-7, 12-15, 17, 19, 23, 30, 31, 33, 34, 38, 39, 41-43). Not checked (no identifier given and not found by a guessed DOI): refs 8, 25, 35, 36. Ref. 23 (the authors' own Frontiers of Physics paper) matches by DOI but the Crossref record lists no authors. Ref. 33 (Li 2012, phase separation in K-doped FeSe) is cited to dismiss phase separation in BaFe2S3 without evidence from BaFe2S3 itself (see F-03).

### Incomplete or placeholder citations in the text

- The XES "Further experimental details ... in the Supplementary Information" (p. 3) points to nothing: the SI has no XES section.
- Refs 6, 10, 12, 15 and others have lower-case chemical formulae and "Fe-ladder" in titles; refs 15 and 12 list authors as "J. e. a." and "I., F. A." (malformed author fields). Cosmetic.
- Ref 11 title "bafe 2 s 3" and ref 10 "fe-ladder compound bafe2 se3" in lower case. Cosmetic.

### Relevant uncited work

- Zheng et al., PRB 98, 180402 (2018) (opened, C-003) is cited only in the SI as a source for the stripe model, but its main result (no abrupt change of TN or moment at ~1 GPa, gradual enhancement to 2.6 GPa, in contrast to Chi 2016) bears directly on the main text's use of Chi's "anomaly at 1 GPa" (claims A-04, A-05). A reader would expect the discrepancy to be discussed.
- Zheng et al., PRB 98, 180402 also used muSR to give a paramagnetic volume fraction, a method that addresses the coexistence question the paper raises (P-27).

## Reading list for Phase 4 (fixed here, completed in Phase 2)

Refs 9, 24, 22, 28 (high); plus 29, 11, 16, 18, 20, 32, 44, 40 (medium; those with records or claim leans); ref. 37 and ref. 10 opened for specific claims.
