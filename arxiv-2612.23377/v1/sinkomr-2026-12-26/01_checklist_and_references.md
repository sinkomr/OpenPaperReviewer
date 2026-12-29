# Checklist and reference triage

## Part A: Checklist

Techniques: (i) collinear frequency-tagged 2D coherent spectroscopy; (ii) lineshape analysis of 2D slices; (iii) perturbative many-body modelling; (iv) Cu2O Rydberg absorption spectroscopy. Ad hoc items are written for (i)–(iv). No core card was dropped.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or reproducibly described? | C-AVAILABILITY | whole paper |
| P-2 | Do headline quantities carry uncertainties, with their origin and calibration? | C-UNCERTAINTY | energies, widths, T2 |
| P-3 | Is there a control in which the effect should be absent? | C-CONTROLS | cross-peaks |
| P-4 | Are ordinary alternatives tested by measurement? | C-CONTROLS | coherent origin, strain, inelastic scattering |
| P-5 | Is each processing step described, and are features robust to it? | C-PROCESSING | Figs. 2, 4 |
| P-6 | Is the evidence in proportion to each claim, and are conclusions no stronger than results? | C-EVIDENCE | abstract, summary |
| P-7 | Do values agree across text, captions, figures; do derived numbers recompute? | C-CONSISTENCY | all |
| P-8 | Is replication stated (samples, spots, scans)? | C-STATISTICS | all data |
| P-9 | Is the signal shown to be third order (power dependence) and free of excitation-induced changes? | ad hoc, 2DCS; benchmark Smallwood and Cundiff [33], unverified judgement | Figs. 2, 4 |
| P-10 | Is the waiting time long compared with the pulses, or is pulse overlap addressed; is T scanned to identify coherent coupling by beating? | ad hoc, 2DCS; benchmark Hao et al. [7] (T dependence used to separate coherent from incoherent coupling) | Fig. 2 |
| P-11 | Are linewidths extracted with lineshapes valid for the actual ratio of inhomogeneous to homogeneous width? | ad hoc, lineshape; benchmark Siemens et al. [45] | Fig. 4 |
| P-12 | Is the low-density condition of the model met, using the model's own length scales and the blockade volume? | ad hoc, modelling / Cu2O; benchmark Kazimierczuk et al. [8] | Eqs. 1–4 |
| P-13 | Are line energies and widths compared quantitatively with established Cu2O P-exciton values? | ad hoc, Cu2O; benchmark Kazimierczuk et al. [8] | Figs. 2, 4 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 44 references with identifiers assigned in this run (the list prints none). [10] and [35] are books and were not checked; [38] is the Supplemental Material. All matched except: [44], which prints no year (record: Borca et al., Chem. Phys. Lett. 416, 311, 2005). No retraction or correction notice was reported on any matched record.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [38] | density, pulse length, model details (not supplied) | pp. 2, 3 | not checked | cannot be read |
| [45] Siemens | basis of the linewidth method | p. 4 | matches | high |
| [41] Wheaton | theoretical framework for Eq. (1) | p. 3 | matches | high |
| [22] Heckötter | C6 scaling | p. 3 | matches | high |
| [8] Kazimierczuk | gap energy, n⁻³ widths, oscillator strengths | pp. 2–4 | matches | high |
| [39] Heckötter review | literature line energies | p. 2 | matches | medium (no open copy found) |
| [7] Hao | phonon-assisted asymmetry | p. 4 | matches | medium |
| [29] Chakrabarti, [30] Farenbruch | S–D coherences | p. 1 | matches | medium |
| [31] Zhou | P-exciton coherence times | p. 1 | matches | medium |
| [32] Grünwald | prior time-integrated couplings | p. 1 | matches | medium |
| [44] Borca | stripes attributed to continuum | p. 4 | year missing | medium |
| [42] Naka | exciton mass | p. 3 | matches | medium |

Background, low priority: [1]–[6], [9]–[21] (except those above), [23]–[28], [33]–[37], [40], [43].

Incomplete citations: [44] has no year.

Relevant uncited work: Zielińska-Raczyńska and Ziemkiewicz, arXiv:2502.17045 (theory of pulsed-excitation quantum beats including P excitons).
