# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: steady-state thermal conductivity (PPMS), field-history switching, SEM-EDX, SQUID magnetometry, composite (effective-medium) reasoning. Ad hoc items are written for thermal conductivity, effective-medium reasoning and magnetometry. All seven core cards apply.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis simple enough to repeat from the text? | C-AVAILABILITY | Eqs. 1–3 |
| P-3 | Are samples and values the same everywhere? | C-CONSISTENCY | abstract, intro, §2, §3 |
| P-4 | Do the derived ratios recompute from the plotted κ? | C-CONSISTENCY | Figs. 4, 5, 6d |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY | Figs. 4–6 |
| P-6 | Are separate panels separate data? | C-CONSISTENCY | Figs. 3, 4, 6 |
| P-7 | Is there a control where the effect should be absent (plain Pb; non-magnetic particles)? | C-CONTROLS | Fig. 4a, mechanism |
| P-8 | Are ordinary alternatives tested (matrix variation, pinning by any inclusion, non-magnetic defects)? | C-CONTROLS | §2.2–2.4 |
| P-9 | Selection or blinding stated? | C-CONTROLS | Methods |
| P-10 | Is the evidence proportionate to the size of each claim? | C-EVIDENCE | headline claims |
| P-11 | Is there a second, independent line of evidence? | C-EVIDENCE | mechanism |
| P-12 | Do conclusions match results? | C-EVIDENCE | abstract, §3 |
| P-13 | Does any value exceed an established bound? | C-EVIDENCE | κ above Hc; 4πM after field cooling |
| P-14 | Processing steps described? | C-PROCESSING | Figs. 5, 6 |
| P-15 | Raw data shown? | C-PROCESSING | Fig. 4 (raw κ points shown) |
| P-16 | Number of independent specimens per composition? | C-STATISTICS | Methods, Fig. 5 |
| P-17 | Effect sizes with uncertainties? | C-STATISTICS, C-UNCERTAINTY | 719%, ratios |
| P-18 | Scatter consistent with the measurement? | C-STATISTICS | Fig. 5 |
| P-19 | Are uncertainties propagated into the ratios? | C-UNCERTAINTY | Eqs. 2, 3 |
| P-20 | Is calibration (κ geometry, Fe fraction, demagnetizing geometry) described? | C-UNCERTAINTY | Methods |
| P-21 | Field direction relative to heat flow and specimen for κ and M? | ad hoc; benchmark: Yoshida et al. 2023, J. Appl. Phys. 134, 065102 (arXiv:2305.08332), which states field and specimen geometry for Pb | Methods |
| P-22 | Temperature step, contact geometry, settling and time stability for a history-dependent κ? | ad hoc (unverified judgement) | Methods |
| P-23 | Do the normal-state κ values respect effective-medium limits for isolated inclusions, κ_eff/κ_m ≤ (1+2f)/(1−f) for spheres? | ad hoc; benchmark: Kiradjiev et al., arXiv:1812.11696, Eq. (13) | §2.2 |
| P-24 | Does the magnetization protocol prepare the same flux state as the κ protocol? | ad hoc (unverified judgement) | §2.4 |
| P-25 | Is the measured moment consistent with the Fe saturation moment and the cooling field? | ad hoc (unverified judgement) | Fig. 6b,c |

## Part B: Reference triage

Record check: `scripts/verify_citations.py` on 33 references with a DOI or arXiv id looked up by title on Crossref: 31 matches; [33] and [38] flagged only because the preprint entries print no year. No retraction or correction notice was reported. Refs [2], [5], [22], [23], [27] had no DOI from the lookup (rate limit). [26]: the DOI found carries page 169174, the paper prints 169164.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [16] Arima 2024, Commun. Mater. | comparison data (Pb-Sn), previous record | §1, Figs. 5, 6 | matches | high |
| [34] Yoshida 2023, JAP | volatile MTSR of pure Pb; κ of Pb | §1, §2.1–2.3 | matches | high |
| [35] Kemp 1959; [36] Arajs 1965 | κ of pure Fe, basis of mechanism | §2.1, §2.2 | matches | high |
| [15] Arima 2024, JPSJ | 3N-Pb κ; priority claim | §1, §2.2 | matches | medium |
| [14] Yoshida 2024, Physica C | priority claim | §1 | matches | medium |
| [38] Arima 2025, preprint | origin of Pb-Sn remanence | §2.4 | matches (no year) | medium |
| [27] Di Giorgio 2016 | vortex-cluster mechanism | §2.4 | not checked by script | medium |
| [23] Qin 2002; [24] Snezhko 2005 | theory of magnetic pinning | §1 | [24] matches; [23] not checked | medium |
| [2] Shu 2017 | ADR use of superconducting switches | §1 | not checked by script | low |

Background, low priority: [1], [3]–[13], [17]–[22], [25], [26], [28]–[33], [37]. [26] page number differs from the DOI record.

Incomplete citations: none seen.

Relevant work not cited: none established. A web search found no larger nonvolatile ratio than 300% before this preprint; the review [17], which the paper cites, gives 300% (Sn10–Pb90, 2.5 K) as the highest.
