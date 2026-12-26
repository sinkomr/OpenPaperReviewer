# Checklist and references

## Part A: Checklist
Techniques: solid-state HHG spectroscopy (items written), pump-probe HHG (items written), transient reflectivity (items written), exact diagonalization (items written), SBE (covered by these). No core-card item was dropped except ARRIVE-style randomization and blinding, which do not apply.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p.7 |
| P-2 | Are uncertainties stated and carried through (yields, F*, enhancement)? | C-UNCERTAINTY | Figs. 1-3, S13 |
| P-3 | Is calibration of fluence, field and spectral response described? | C-UNCERTAINTY | App. C, D |
| P-4 | Is there a control where the effect should be absent, and are alternatives tested by measurement? | C-CONTROLS | Secs. II-IV |
| P-5 | Are processing steps (fits, normalization) described and robust? | C-PROCESSING | S9, S13, S15 |
| P-6 | Is the evidence proportionate for tier-3 claims, with independent lines? | C-EVIDENCE | abstract, Sec. IV |
| P-7 | Do abstract and conclusions match the results? | C-EVIDENCE | abstract, Sec. VI |
| P-8 | Are values and conditions consistent across text, figures and SI? | C-CONSISTENCY | throughout |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | Eq. S8, p.26 |
| P-10 | Is the number of samples and repeats stated, and analysis choices disclosed? | C-STATISTICS | throughout |
| P-11 | Is the cutoff shown not to come from the detection chain or a competing scattering limit? | ad hoc; benchmark C-006 (liquid cutoff set by scattering), otherwise unverified judgement | Figs. 1, S5, S6 |
| P-12 | Are pump-induced changes of carrier density and dephasing separated from other effects (linear optics, state filling)? | ad hoc; benchmark C-012 | Figs. 2, 3, S14, S15 |
| P-13 | Is a spectral splitting established by fits of both models with goodness of fit? | ad hoc; unverified judgement | Figs. 3A, S13 |
| P-14 | Is the finite-size cluster converged for the pumped observables, and mapped to experimental photodoping density? | ad hoc; unverified judgement | Figs. 4, S19 |

## Part B: Reference triage
Records of the high and medium references were checked through Crossref, OpenAlex or arXiv (see citations.json); no retraction or correction was seen on those records.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [9] Ikeda (arXiv:2508.00296) | theory support for assignment and mechanism | p.1-3 | matches identifier; current arXiv title differs from the cited one | high |
| [12] Uchida 1991 | CT peak; splitting on doping | p.1, p.4 | matches | high |
| [13] Falck 1992 | heating shrinks gap | p.4 | matches | medium |
| [21] Mondal 2023 | competing cutoff mechanism | p.2 | matches | medium |
| [23], [24] Murakami 2018, 2021 | theory support, cutoff scaling | p.3 | matches | high |
| [25], [26], [27] Chen, Ye, Damascelli | source of the 4 eV scale | p.2 | matches | high |
| [35], [37] Nagai, Suthar | priority of enhancement | p.3 | matches | medium |
| [36] Xu 2023 | priority of enhancement | p.3 | not checked | medium |
| [38], [39], [40] Okamoto, Novelli, Baldini | metallicity densities | p.4 | matches | high |
| [43] Gedik 2007 | structural threshold | p.4 | matches | medium |
| [44] Kim 2021 | splitting on doping | p.4 | matches | medium |

Background, low priority, not checked: [1]-[8], [10], [11], [14]-[20], [22], [28]-[34], [41], [42], [45]-[87].

Incomplete citations: none seen.

Relevant work not cited: an all-optical HHG control study in VO2 that attributes the pump dependence to dephasing and the insulator-metal transition (C-018) bears on the novelty of light control of HHG in a correlated system. A pump-probe third-harmonic study in ZnO reporting larger enhancement (C-017) bears on the priority claim.
