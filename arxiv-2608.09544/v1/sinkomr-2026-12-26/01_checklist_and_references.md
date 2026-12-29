# Phase 1: Checklist and reference triage

## Part A: Checklist
No user concerns. Techniques with ad hoc items: TES calorimeter pulse/noise analysis and energy calibration. The thermal-design comparison is covered by the core cards.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | §4 |
| P-3 | Does each quantity carry an uncertainty with its origin? | C-UNCERTAINTY 1, 2 | Table 1, p. 9 |
| P-4 | Is the energy calibration described? | C-UNCERTAINTY 3 | p. 9 |
| P-5 | Is there a control comparison with one variable changed? | C-CONTROLS 1 | §4.1, §4.2 |
| P-6 | Were analyses fixed or blinded? | C-CONTROLS 2 | §4 (of limited weight for hardware comparisons) |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | §4 |
| P-8 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | Table 1 |
| P-9 | Do results survive processing choices? | C-PROCESSING 3 | Figs. 5, 6 |
| P-10 | Is evidence proportionate and independent? | C-EVIDENCE 1, 2 | §4 |
| P-11 | Does each conclusion match a result? | C-EVIDENCE 3 | §5 |
| P-12 | Any value beyond established limits or best values? | C-EVIDENCE 4 | Table 1 |
| P-13 | Same samples and values everywhere? | C-CONSISTENCY 1 | whole paper |
| P-14 | Do derived numbers recompute? | C-CONSISTENCY 2 | Table 1 |
| P-15 | Do figures show what the text says, with correct units? | C-CONSISTENCY 3 | Figs. 3, 5, 6 |
| P-16 | Are separately presented measurements separate data? | C-CONSISTENCY 4 | Figs. 3, 5 |
| P-17 | Number of devices and unit of replication stated? | C-STATISTICS 1 | §4 |
| P-18 | Effect sizes with uncertainties; choices disclosed; scatter plausible? | C-STATISTICS 2-4 | §4 |
| P-19 | Do resolution ratios agree with what the published templates and noise spectra imply under optimal filtering? | ad hoc; benchmark: the procedure and analysis of [9] (C-001); the optimal-filter expression itself is unverified textbook judgement | Fig. 5, Table 1 |
| P-20 | Is the baseline resolution defined (σ) and its determination described? | ad hoc; benchmark [9] (C-001) | p. 9 |
| P-21 | Is the stability of noise over the run and the choice of reconstruction (optimal filter or truncated fit) addressed? | ad hoc; benchmark [9] (C-001) | p. 9 |
| P-22 | Are operating point and transition temperature given for each detector? | ad hoc; unverified judgement | §4 |

No core card was dropped.

## Part B: Reference triage

| Ref | Role | Cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] | method for baseline resolution; design basis | §1, §2, §4 | matches | none seen | high |
| [31] | sole support for 89±2 eV; support for earlier island and bonding results | §4.1 | not checked (thesis, no DOI) | unknown | high |
| [12] | earlier island result | §3.2, §4.1 | matches | none seen | high |
| [35] (=[29]=[25]) | sole support for Cu/Au electron-phonon coupling statement; Al coupling | §3.2, §4.2 | matches | none seen | high |
| [6] | comparison value | §1, §4.1 | matches | none seen | medium |
| [34] | comparison value | §4.1 | matches | none seen | medium |
| [15] | support for quasiparticle diffusion timescale | §4.2 | matches | none seen | medium |

Background, low priority: [1]-[5], [7], [8], [10], [11], [13], [14], [16]-[24], [26]-[28], [30], [32], [36]-[38]. Records with a DOI or arXiv identifier were looked up with verify_citations.py; all matched except [33], whose DOI 10.34726/hss.2023.106550 returned no registry record (it redirects to the TU Wien repository, which this session could not open). [16], [19], [21], [24], [25], [27], [28], [30]-[32], [35], [36], [38] were not checked as separate records ([25] and [35] repeat [29]).

Incomplete or odd citations: [16] shows "???" for the publisher location; [2] has a doubled comma; [25], [29], [35] are the same paper listed three times; [28] is titled "Matter and Methods at Low Temperatures vol. 2".

Relevant uncited work: none named.
