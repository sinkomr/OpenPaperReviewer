# Checklist and reference triage

## Part A: Checklist

Techniques: single-crystal XRD, powder neutron diffraction, Fe Kβ XES with IAD analysis, DAC resistivity. Ad hoc items were written for XES, resistive identification of superconductivity, cross-probe pressure comparison, neutron magnetic refinement and coexistence.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind main results available? | C-AVAILABILITY | data statement |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | IAD, refinements |
| P-3 | Does each quantity carry an uncertainty? | C-UNCERTAINTY | moments, Tc, S/S0 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | pressure window, A |
| P-5 | Are calibrations described? | C-UNCERTAINTY | pressure gauges, XES reference |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | SC, XES |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | SC, decoupling |
| P-8 | Is every processing step described? | C-PROCESSING | Figs. 2, 3 |
| P-9 | Are unprocessed data shown? | C-PROCESSING | neutron, XES |
| P-10 | Do features survive other processing choices? | C-PROCESSING | IAD window, fits |
| P-11 | Is evidence in proportion to tier-3 claims? | C-EVIDENCE | F-01, F-02, D-04 |
| P-12 | Are there independent lines of evidence? | C-EVIDENCE | headline claims |
| P-13 | Do conclusions match results? | C-EVIDENCE | abstract, discussion |
| P-14 | Do values exceed established limits? | C-EVIDENCE | moments |
| P-15 | Same samples and values everywhere? | C-CONSISTENCY | whole paper |
| P-16 | Can quoted numbers be recomputed? | C-CONSISTENCY | S/S0, volumes, fits |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3, 4, S3 |
| P-18 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2, S2 |
| P-19 | Are sample numbers and replication stated? | C-STATISTICS | transport |
| P-20 | Are effect sizes given with uncertainties? | C-STATISTICS | moments, S/S0 |
| P-21 | Are analysis choices disclosed? | C-STATISTICS | refinements, IAD |
| P-22 | Does the scatter fit the stated uncertainties? | C-STATISTICS | Fig. 3b |
| P-23 | Is S/S0 from IAD robust to covalency and consistent with the ordered moment as a lower bound on the local moment? | ad hoc (XES; Vankó 2006, C-017; Lafuerza 2020, C-016) | Fig. 3 |
| P-24 | Is superconductivity identified by zero resistance, field suppression or diamagnetism? | ad hoc (transport; Takahashi 2015, C-002) | Fig. 4 |
| P-25 | Are probes compared on a common pressure scale and medium? | ad hoc (pressure; Klotz 2009, C-012) | all |
| P-26 | How many magnetic reflections, what agreement, what upper limit? | ad hoc (neutron), unverified judgement | Figs. 2, S2 |
| P-27 | Is the magnetic or superconducting volume fraction measured? | ad hoc (coexistence; Materne 2019, C-001) | coexistence |

Dropped: the blinding and randomization item of C-CONTROLS (not applicable to these measurements).

## Part B: Reference triage

Records of all 44 references were looked up with `verify_citations.py` (rate-limited and wrong-identifier lookups repeated). All match except: ref. 16 (the DOI for Phys. Rev. B 85, 180405 returns "Orbital-selective magnetism in the spin-ladder iron selenides Ba1-xKxFe2Se3", not the title given) and ref. 18 (no DOI registered for Phys. Rev. B 92, 054520; no work with that title found). No correction or retraction was flagged by the lookup.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 9 Takahashi 2015 | sole support for transition and Tc | Introduction, Results | matches | none found | high |
| 11 Yamauchi 2015 | SC, hydrostaticity | Introduction, Methods | matches | none found | high |
| 16 Caron 2012 | source of ambient moment and TN | Introduction, Methods | mismatch (title) | none found | high |
| 18 Nambu 2015 | theory of orbital-selective Mott phase | Introduction | not found | none found | high |
| 20 Craco 2018 | DMRG and stripe coexistence statement | Introduction | matches | none found | high |
| 22 Zheng 2022 | BaFe2Se3 comparison | Introduction, Discussion | matches | none found | high |
| 24 Chi 2016 | TN anomaly at 1 GPa | Results, Discussion | matches | none found | high |
| 23 Oubaid 2026 | structure, composition | Results, Methods | matches (registry lists no authors) | none found | medium |
| 17, 19, 21 | orbital-selective background | Introduction | match | none found | medium |
| 28, 29 | XES spin sensitivity and covalency | Results, Discussion | match | none found | medium |
| 30, 31 | organic analogy | Results | match | none found | medium |
| 32 Craco 2020 | theory for BaFe2Se3 | Discussion | matches | none found | medium |
| 44 Klotz 2009 | Daphne 7373 solidification | Methods | matches | none found | medium |

Background, low priority: 1-8, 10, 12-15, 25-27, 33-43. None with a record problem.

Incomplete citations in the text: none.

Relevant work not cited in the main text:
- Materne et al., Phys. Rev. B 99, 020505 (2019): magnetic order of BaFe2S3 by Mössbauer spectroscopy to 9.9 GPa. Directly bears on the persistence and coexistence claims.
- Zheng et al., Phys. Rev. B 98, 180402 (2018): neutron and µSR to 2.6 GPa, no jump in the ordered moment. It is listed in the Supplementary Information (its ref. 6) but not discussed in the main text.
- Aoyama and Ohgushi, arXiv:2607.07326 (2026): DAC magnetotransport with superconductivity at 9.6-12.3 GPa.
