# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline claims: SdH/quantum Hall magnetotransport with Lifshitz–Kosevich mass analysis; far-infrared magneto-spectroscopy (cyclotron resonance); eight-band k·p. Ad hoc items were written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | p. 9 |
| P-2 | Does each value carry an uncertainty, propagated into averages? | C-UNCERTAINTY | Table 1, Figs. 5, 6 |
| P-3 | Is there a comparison structure (bilayer or non-flat control) in which the flattening should be absent? | C-CONTROLS | whole paper |
| P-4 | Is each processing step described, and does the result survive other choices? | C-PROCESSING | pp. 14, 16 |
| P-5 | Is the evidence in proportion to each headline claim? | C-EVIDENCE | abstract, summary |
| P-6 | Are samples, values and figures consistent across the paper? | C-CONSISTENCY | throughout |
| P-7 | Number of samples and devices; analysis choices disclosed; scatter against quoted errors? | C-STATISTICS | Table 1 |
| P-8 | Do SdH Fourier frequencies agree with the filling-factor periodicity and density, and stay fixed with temperature? | ad hoc; benchmark C-003 | Figs. S3, S5 |
| P-9 | Is the calculated mass compared with experiment the one SdH and cyclotron resonance measure (ħ²k/(dE/dk) for an isotropic band)? | ad hoc; unverified judgement (textbook kinetic theory) | Eq. 2 |
| P-10 | Is the reference mass like-for-like (confined InAs at similar density)? | ad hoc; benchmark C-004, C-003 | pp. 5, 9 |
| P-11 | Is the LK fit determined by the data (is TD identifiable)? | ad hoc; unverified judgement (form of Eq. 3) | Eq. 3 |
| P-12 | Is the IR normalization stated consistently and compatible with the plotted values? | ad hoc; benchmark C-001 | Fig. 6A |
| P-13 | Are k·p inputs (parameters, charge transfer, offsets) stated, and fitted ones declared? | ad hoc; benchmark C-001 | pp. 3, 5 |

Dropped: human/animal-study parts of C-CONTROLS (randomization, blinding) do not apply.

## Part B: Reference triage

Record checks by DOI (scripts/verify_citations.py); the paper's list gives no DOIs, so identifiers were supplied for the lookup. No notices were reported.

| Ref | Role and where | Record check | Priority |
|---|---|---|---|
| [34] Jiang 2017 | basis of the k·p method, design rule and parameters (pp. 3, 5, 7, 8) | matches | high |
| [40] Knobel 2002 | basis of the Fig. 4 model (p. 5) | matches | medium (read) |
| [39] Nakwaski 1995 | source of the InAs mass 0.023 (pp. 5, 9) | not checked (no record under the identifier tried) | medium |
| [3] Kopnin 2011 | intro: Coulombic, high-temperature superconductivity | matches | medium |
| [2] Norman 2011 | same sentence | matches | medium |
| [6] Pan 2025 | flat bands in lithographic semiconductor superlattices | not checked by DOI; found as arXiv:2506.06627 | low |
| [33] Vurgaftman 2001 | material parameters | matches | medium |

Background, low priority: [1], [4], [5], [15], [22], [23], [24], [25], [38] (records match; [23] title truncated by math markup); [7]–[14], [16]–[21], [26]–[32], [35]–[37], [41] not checked (no identifier in the list).

**Incomplete citations:** [40] lacks an article number. No "[ref]" placeholders.

**Relevant work not cited:** electron masses of 0.04–0.055 m0 in ordinary InAs/GaSb bilayers (Xiao, Liu, Samarth, arXiv:1812.05238, C-003) and 0.04 m0 (Qu et al., arXiv:1502.05714, C-005), and 0.04 m0 in a near-surface InAs well (Yuan et al., arXiv:1911.02738, C-004). A reader would expect such values as the benchmark for "flatter than bilayers" and "heavier than InAs".
