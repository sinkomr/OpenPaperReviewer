# Checklist and reference triage

## Part A: Checklist

Techniques: (1) Kerr-cat spectroscopy and lifetime measurement (ad hoc items written); (2) Ramsey phase-flip measurement (ad hoc); (3) click-record / repeated-readout analysis (ad hoc); (4) two-mode Hamiltonian fitting (core cards cover it).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available in a repository? | C-AVAILABILITY | p.11 |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | Methods |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY | Figs. 2–5 |
| P-4 | Are uncertainties carried into n̄, slopes and limits? | C-UNCERTAINTY | Fig. 4 |
| P-5 | Is the n̄ calibration described and checked? | C-UNCERTAINTY | S3 |
| P-6 | Is there a comparison where the cooling is absent? | C-CONTROLS | Figs. 3a, 4a |
| P-7 | Are alternatives (detuning, barrier height) tested by measurement? | C-CONTROLS | Figs. 3–4 |
| P-8 | Are processing steps (fits, thresholds, exclusions) stated? | C-PROCESSING | Methods, S3, S4 |
| P-9 | Are raw data shown for headline results? | C-PROCESSING | Figs. 3b, S5 |
| P-10 | Is the evidence for tier-3 claims strong enough? | C-EVIDENCE | 450 s, scaling |
| P-11 | Is there more than one line of evidence for headline claims? | C-EVIDENCE | all |
| P-12 | Do conclusions match results in scope? | C-EVIDENCE | p.6 |
| P-13 | Are values beyond established limits accounted for? | C-EVIDENCE | Fig. 4b |
| P-14 | Are values consistent across text, figures, SI? | C-CONSISTENCY | all |
| P-15 | Can derived numbers be recomputed? | C-CONSISTENCY | ratios, fits |
| P-16 | Are sample sizes and replication stated? | C-STATISTICS | lifetime traces, devices |
| P-17 | Are exclusion rules and selection of operating points disclosed? | C-STATISTICS | Fig. 4, S3 |
| P-18 | Does the scatter fit the quoted uncertainties? | C-STATISTICS | Fig. 4 |
| P-19 | Is TX compared at matched n̄ and Δ, with device parameters (K, T1) fixed or reported per point? | ad hoc: unverified reviewer judgement | Fig. 4a |
| P-20 | Is TZ compared with κ1-limited rate using T1 measured at each point? | ad hoc: unverified reviewer judgement | Fig. 4b |
| P-21 | Is the lifetime limit from repeated readout separated from the idle rate by an interval sweep? | ad hoc: Berdou et al., arXiv:2204.09128 (C-004), for counting flips in records | Fig. 5d |

No core card was dropped. C-CONTROLS item 2 (blinding) is noted as not used; it does not bear on any verdict.

## Part B: Reference triage

Record check: all 44 references were run through `scripts/verify_citations.py`; all 44 match. One notice: [14] (Réglade et al.) carries an Author Correction (doi:10.1038/s41586-024-07565-z); it is background here.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] Adinolfi | Source of previous best TX (3.6 ms) and T1 55.7 µs; method of T1 readout | p.1–6 | matches | none found | high |
| [34] Benhayoune-Khadraoui | Support for breakdown by multiphoton resonances | p.1, 6 | matches | none found | high |
| [7] Frattini 2024 | Prior Kerr-cat lifetimes and excited states | p.1 | matches | none found | high |
| [33] Qing | Detuned-Kerr-cat protection | p.1 | matches | none found | medium |
| [17] Berdou | 100 s dissipative benchmark; click-record method | p.1, 4 | matches | none found | medium |
| [21] Grimm | Readout, gate method | p.1–8 | matches | none found | medium |
| [16] Marquet | Autoparametric resonance | p.3 | matches | none found | medium |
| [25] Hajr | ms-scale TX; detuning gate | p.1, 9 | matches | none found | medium |
| [36] Rousseau, [5] Mirrahimi | Loss limit TZ formula | p.5 | matches | none found | low |

Background, low priority (records match): [1]–[4], [6], [8], [10]–[15] ([14] has a correction), [18]–[20], [22]–[24], [26]–[32], [35], [37]–[44].

Incomplete or placeholder citations: none found. [9] is cited with a 2025 date; its arXiv v2 (19 Nov 2026) postdates this preprint.

Relevant work not cited: none that I can name and have verified.
