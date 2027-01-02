# Phase 1: Checklist and reference triage

## Part A: Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described well enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, carried into derived values, with calibration described? | C-UNCERTAINTY | Figs. 2–4 |
| P-3 | Is there a control or comparison, and are ordinary alternatives (disorder, analysis choice) tested by measurement? | C-CONTROLS | Secs. III–IV |
| P-4 | Are processing steps (KK, fits, plasmon model, contour tracing, curvature) described and robust? | C-PROCESSING | Figs. 2–4 |
| P-5 | Is the evidence proportionate to each claim, and do conclusions match results? | C-EVIDENCE | abstract, Sec. V |
| P-6 | Do values agree across text, figures and appendices, and do derived numbers recompute? | C-CONSISTENCY | whole paper |
| P-7 | How many samples/cleaves, and does scatter fit the noise? | C-STATISTICS | Figs. 2–4 |
| P-8 | Optics: are Drude and low-energy Lorentzian parameters constrained (data range, DC value) and reported? | ad hoc; benchmark: Dressel and Grüner, Electrodynamics of Solids (2002), doi:10.1017/CBO9780511606168 (not opened: unverified judgement) | Fig. 2 |
| P-9 | HAXPES: is the f0 weight robust to the plasmon-loss and background model? | ad hoc; benchmark: Sundermann et al. 2016, doi:10.1016/j.elspec.2016.02.002 | Fig. 3 |
| P-10 | ARPES: is kz resolution considered, are Fermi contours extracted by a stated procedure with uncertainty, and do kF values agree with the dispersion? | ad hoc; benchmark: Damascelli et al., Rev. Mod. Phys. 75, 473 (2003), doi:10.1103/RevModPhys.75.473 | Fig. 4 |
| P-11 | Planckian: is the scattering rate compared with kBT/ħ, not only T-linearity? | ad hoc; benchmarks: Bruin et al. 2013, doi:10.1126/science.1227612; Hartnoll and Mackenzie 2022, doi:10.1103/RevModPhys.94.041002 | abstract, Sec. IV B |

Techniques with ad hoc items: optical conductivity, HAXPES, resonant ARPES, transport interpretation. No core card dropped.

## Part B: Reference triage

Records were checked with scripts/verify_citations.py for all references with a DOI (1–47 and 49–52, 54–56; [48] and [53] are books, not checked). All match; the one flagged mismatch, [13], is a parsing effect of the name suffix "III". No correction or retraction notice was reported.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [13] Romero 2026 | motivation and comparison | Secs. I, IV B | matches | medium |
| [14]–[16] | sole support for persisting Planckian metallicity | abstract-level claim, Secs. I, IV B | matches | high |
| [17] Otaka 2016 | superconductivity disappears at x = 0.25 | Secs. I, IV A | matches | high |
| [18] Koizumi 2026 | carrier density, Planckian, Hall comparison | Secs. I, III C | matches | high |
| [20] Chen 2017 | FS change with hybridization is small | Sec. III C | matches | high |
| [35] Lee 2024 | Sn/Cd comparison | Secs. I, III A | matches | medium |
| [36] Shi 2025 | Drude width | Sec. III A | matches | medium |
| [40] Kimura 2016 | basis for reading the mid-IR shift | Sec. III A | matches | high |
| [42] Sundermann 2016 | comparison value | Sec. III B | matches | high |
| [45] Tokiwa 2013 | places CeCoIn5 at QCP | Fig. 5 | matches | medium |

Background, low priority (records match): [1]–[12], [19], [21]–[34], [37]–[39], [41], [43], [44], [46], [47], [49]–[52], [54]–[56]; [48], [53] not checked.

Incomplete citations: none found.

Relevant work not cited: Gofryk et al., Phys. Rev. Lett. 109, 186402 (2012), doi:10.1103/PhysRevLett.109.186402 — electron doping of CeCoIn5 (Pt, Sn) raises the coherence temperature, changes hybridization and suppresses Tc through both electronic tuning and pair breaking; a reader would expect it because it addresses the same question.
