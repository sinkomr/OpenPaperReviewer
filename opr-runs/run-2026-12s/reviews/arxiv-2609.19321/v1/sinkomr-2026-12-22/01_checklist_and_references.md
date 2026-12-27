# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Dropped: C-CONTROLS item 2 (blinding and randomization; not apt for growth and device demonstrations) and C-STATISTICS item 2 (no significance tests).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis behind LK, TCDW and Jc available or described well enough to redo? | C-AVAILABILITY | Methods, data statement |
| P-2 | Do headline values carry uncertainties, propagated into derived ones? | C-UNCERTAINTY | Tc, TCDW, LK, lattice constants, Jc |
| P-3 | Is the calibration of quantitative scales described? | C-UNCERTAINTY | SAED camera length, microwave power |
| P-4 | Is there a control in which each claimed effect should be absent? | C-CONTROLS | air stability, Δfr, no growth on 2D surface |
| P-5 | Are ordinary alternatives to headline interpretations tested? | C-CONTROLS, C-EVIDENCE | growth mechanism, graphene shifts, LK |
| P-6 | Are processing steps stated and results robust to them? | C-PROCESSING | IA extraction, mean-field curve, STEM filtering |
| P-7 | Is evidence in proportion to novelty and quality claims? | C-EVIDENCE | novelty, "surpassing exfoliated", wafer scale, qubits |
| P-8 | Do abstract and conclusions match the results in scope? | C-EVIDENCE | abstract, conclusion |
| P-9 | Are quoted values beyond or well short of established ones, and is this said? | C-EVIDENCE | Tc, RRR, TCDW, LK |
| P-10 | Do samples and values agree everywhere, and do derived numbers recompute? | C-CONSISTENCY | all |
| P-11 | Do figures show what the text says, and are repeated panels really separate data? | C-CONSISTENCY | all figures |
| P-12 | How many devices, samples and runs stand behind each result? | C-STATISTICS | transport, microwave, CDW |
| P-13 | Is the scatter in keeping with the stated measurement? | C-STATISTICS | Fig. 2e, ED Fig. 10c, Fig. 4h |
| P-14 | Do graphene Raman shifts, decomposed into strain and doping, support the strain statement? | ad hoc (Raman); benchmark Lee et al. 2012, Mohiuddin et al. 2009 | Fig. 2f |
| P-15 | Is IA(T) referenced above TCDW, and is TCDW's uncertainty stated? | ad hoc (Raman CDW); benchmark Xi et al. 2015 | Fig. 2e, ED Fig. 10c |
| P-16 | Are RRR, Tc and transition width reported and compared with other monolayer NbSe2? | ad hoc (transport); benchmark Wang et al. 2017 | Fig. 3 |
| P-17 | Is LK consistent with Rs/Tc (Mattis-Bardeen) and with other NbSe2 values? | ad hoc (microwave); benchmark Annunziata et al. 2010, Zaman et al. | Fig. 4 |
| P-18 | Are resonator frequency, length, impedance and number of squares given for the LK extraction, with a control resonator? | ad hoc (microwave); benchmark Zaman et al. | Fig. 4 |

Techniques listed: CVD growth, TEM/STEM/SAED, Raman, XPS, AFM, DFT, DC transport, microwave resonator. Ad hoc items were written for Raman, DC transport and microwave measurements.

## Part B: Reference triage

Records were checked against Crossref (bibliographic query or DOI lookup). No correction or retraction was flagged on any record returned.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 3 Xi 2015 | benchmark for CDW; method for IA | intro, CDW, Methods | matches | high |
| 16 Wang 2017 | prior CVD monolayer NbSe2; Tc agreement | intro, p. 11, ED Fig. 5 | matches | high |
| 34 Zaman | basis of LK extraction | p. 13 | matches (now Nat. Commun. 17, 9007, 2026) | high |
| 30 Bagwell | sole support for inverse proximity softening | p. 11 | matches | high |
| 27 Lee 2012 | support for tensile strain | p. 9 | matches | high |
| 28 Wang Y 2020 | strain statement; cited for D0 | p. 9, p. 18 | matches | medium |
| 14 Ugeda 2016 | Tc agreement | p. 11 | matches | medium |
| 6 Wang JIJ 2022 | qubit footprint | intro | matches | medium |
| 21 Cho 2018 | CDW disorder sensitivity | intro, p. 9 | matches | medium |
| 26 Moon 2025 | hypotaxy precedent | p. 7 | DOI tried (10.1038/s41586-024-08492-y) not found; record not confirmed | medium |
| 29 Zheng 2025 | basis of EDL transfer | p. 11, Methods | matches | medium |
| 19 Fu 2024 | grain size 8.2 nm | intro | not checked | low |

Background, low priority: 1, 2, 4, 5, 7-13, 15, 17, 18, 20, 22-25, 31-33, 35-54. Mismatches among them: ref 20 title printed as "electron systems." (record: "Charge density waves in strongly correlated electron systems"); ref 23 pages printed "200–300" (record: volume 299-300). Refs 9, 19, 38, 44, 45, 48, 49, 51, 52 were not all confirmed (rate limiting).

Incomplete citations: ref 20 (title). Citation numbering in Methods (p. 18) points to items that do not concern D0 or ν (refs 27, 28).

Relevant work not cited: C. Bian et al., "Atomically-precise synthesis and simultaneous integration of 2D transition metal dichalcogenides enabled by nano-confinement", arXiv:2512.15518 (17 Dec 2025), also Nature Materials (2026), doi:10.1038/s41563-026-02495-9. It reports NbSe2 monolayers grown by CVD underneath graphene and hBN on SiO2.
