# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: stroboscopic imaging with digital image correlation (ad hoc items); FEM dispersion and frequency-domain simulation (ad hoc items); composite fabrication (none).

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do rotation values carry uncertainties, and is α extraction described? | C-UNCERTAINTY | Figs. 2, 4 |
| P-3 | Is there a control in which rotation is absent, and is it absent? | C-CONTROLS | Fig. S4 |
| P-4 | Are ordinary alternatives (linear birefringence, resonance, asymmetry) tested? | C-CONTROLS | Figs. 2, 4 |
| P-5 | Are processing steps from images to α described? | C-PROCESSING | Methods, Fig. S2 |
| P-6 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, conclusion |
| P-7 | Are sample values and quantities consistent across figures? | C-CONSISTENCY | Figs. 3, 4 |
| P-8 | Can derived numbers and equations be recomputed? | C-CONSISTENCY | Eqs. 1–4 |
| P-9 | Is n stated, and does scatter fit the measurement? | C-STATISTICS | Figs. 2e, 4 |
| P-10 | Is rotation shown to be independent of the incident polarization angle (acoustical activity) rather than linear birefringence? Benchmark: Frenzel et al. 2019 [C-001] | ad hoc (imaging) | Fig. 2 |
| P-11 | Is an achiral control built like the chiral sample and measured over the same band? Benchmark: Frenzel et al. 2019, achiral unit cells [C-001] | ad hoc (imaging) | Fig. S4 |
| P-12 | Is the output polarization ellipticity reported? (unverified judgement) | ad hoc (imaging) | Fig. 2 |
| P-13 | Is the simulated geometry that of the samples, and stated completely? (unverified judgement) | ad hoc (FEM) | Figs. 3, 4 |
| P-14 | Do simulation and experiment agree quantitatively at matched parameters? (unverified judgement) | ad hoc (FEM) | Figs. 3, 4 |

No core card dropped.

## Part B: Reference triage

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 5, 6, 7 | theoretical basis (Cosserat / micropolar) | p. 2 | 6, 7 match (DOI); 5 not checked (1909 book, no DOI) | medium |
| 8 Lakes 2001 | source of the composite concept | p. 3 | matches | high |
| 20 Frenzel 2019 | prior experiments; basis of imaging method | pp. 2, 3, 6 | matches | high |
| 22, 23, 24 | prior chiral lattices | p. 2 | 23 matches; 22, 24 not checked | low |
| 25 Zhang 2025 | cited as experimental chiral acoustics | p. 2 | matches | medium |
| 26 Cheung 2026 | cited as experimental chiral acoustics | p. 2 | matches | medium |
| 29 Lee 2024 | challenge of rotating elastic polarization | p. 2 | matches | medium |
| 30 Ncorr | method | p. 6 | matches | low |

Background, low priority: refs 1–4, 9–19, 21, 27, 28. Ref 9 matches; the others were not checked (no identifier given in the list). No notices were reported by the lookup for any record checked.

**Citation form.** Methods (p. 19) attaches "Ncorr software27"; Ncorr is ref. 30, and ref. 27 is a paper on phonon angular momentum.

**Relevant work not cited.** Portigal and Burstein (1968) predicted acoustical activity of transverse waves in crystals [C-004]; Pine (1970) observed it in α-quartz, a continuous solid [C-003]. A reader would expect these beside the statement that architected lattices are required.
