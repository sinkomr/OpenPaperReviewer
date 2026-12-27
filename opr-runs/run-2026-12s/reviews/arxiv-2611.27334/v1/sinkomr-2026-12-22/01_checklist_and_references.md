# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: single-crystal XRD (cited, not shown), single-crystal neutron diffraction, XAS/EXAFS, magnetometry, specific heat, CEF fitting. Ad hoc items written for EXAFS, CEF fitting, disorder and neutron refinement.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do fitted and derived quantities carry uncertainties, carried through? | C-UNCERTAINTY | Tables II-V |
| P-3 | Are alternatives to each headline interpretation tested by measurement? | C-CONTROLS | Sec. IV.B |
| P-4 | Are processing steps (χ0, phonon subtraction, EXAFS window) described and robust? | C-PROCESSING | Figs. 3, 4 |
| P-5 | Does each conclusion match a result, and are there two independent lines for it? | C-EVIDENCE | abstract, Sec. V |
| P-6 | Do values beyond limits (moment above the doublet's maximum) get accounted for? | C-EVIDENCE | Table V, Fig. 1a |
| P-7 | Are values the same everywhere and recomputable? | C-CONSISTENCY | throughout |
| P-8 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 3, 4 |
| P-9 | Is the number of samples and replicates stated, with data shown? | C-STATISTICS | CEF fit, Sample 2 |
| P-10 | Is the number of EXAFS fit parameters below the number of independent points, and are claimed distance differences above the resolution π/(2Δk)? | ad hoc (EXAFS); unverified judgement, no benchmark source opened | Sec. III.C |
| P-11 | Does the CEF solution reproduce independent observables not fitted (saturation moment, ordering temperature, excitation energies)? | ad hoc (CEF); benchmark: inelastic neutron scattering CEF study [50] (C-005) | Sec. IV.A |
| P-12 | Where ligand sites are mixed, is the distribution of CEF parameters considered? | ad hoc (disorder); benchmark C-008 | Secs. III.C, IV |
| P-13 | Is the structural and magnetic refinement compared across models with goodness of fit shown? | ad hoc (neutron); unverified judgement | Sec. III.B |

Dropped: the image-duplication question (Separate measurements) has no repeated panels to test beyond P-8; randomization and blinding (C-CONTROLS 2) do not apply.

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [46] | structure, samples, AHC value | p.1-2, 8 | matches | none found | high |
| [20] | NdAlSi order and structure | p.1-6, 10-12 | matches | none found | high |
| [15] | frustrated exchange, DMI, FM vs helix | p.1, 12 | matches | none found | high |
| [50] | NdAlSi CEF parameters, the comparison | p.7, 9-12 | matches | none found | high |
| [36] | disorder and D2d in RGa-Si | p.2, 7, 10 | matches | none found | high |
| [37] | CEF method; "only qualitative" statement | p.7, 9 | matches | none found | medium |
| [38] | same | p.7 | matches | none found | medium |
| [32] | NdAlSi magnetization | p.1-2 | matches | none found | medium |
| [47] | NdGaSi AHC, magnetization | p.2 | matches | none found | medium |
| [88] | Eq. 5 | p.9 | matches | none found | medium |
| [33] | fan alternative for NdAlSi | p.1 | matches | none found | low |
| [62] | Al/Si scattering factors | p.3 | matches | correction (doi:10.1063/1.555554) | low |

Background, low priority, not checked (no DOI or arXiv identifier printed in the list): [1]-[14], [16]-[19], [21]-[31], [34], [35], [39]-[45], [48], [49], [51]-[61], [63]-[87], [89]-[91]. [58] is the paper's own SI.

Incomplete citations: [58] "Supplementary Information file" is not attached. [15] is listed without its article number.

Relevant work not cited: inelastic neutron scattering on YbMgGaO4, where non-magnetic site mixing broadens CEF levels and distributes ground-state g factors (C-008). A reader would expect it because it addresses the effect this paper calls little explored.
