# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Dropped items: C-CONTROLS 2 is kept only as disclosure (no randomization is meaningful); C-AVAILABILITY 2 (code) is minor.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data and analysis available or described? | C-AVAILABILITY | whole paper |
| P-2 | Do values and sample lists agree between text, captions and figures? | C-CONSISTENCY 1, 2 | all |
| P-3 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–3 |
| P-4 | Are panels presented as separate measurements different data? | C-CONSISTENCY 4 | Figs. 1–3 |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS 1 | Fig. 3 |
| P-6 | Is every ordinary alternative tested by measurement? | C-CONTROLS 3 | surface attribution |
| P-7 | Is the evidence proportionate for tier-3 claims, with independent methods? | C-EVIDENCE 1, 2 | abstract |
| P-8 | Do conclusions match results? | C-EVIDENCE 3 | abstract, conclusion |
| P-9 | Are processing steps stated and results robust to them? | C-PROCESSING | Fig. 1e, loops |
| P-10 | Is the number of samples, cool-downs and spots stated; is scatter adequate? | C-STATISTICS 1, 4 | all |
| P-11 | Are uncertainties stated and carried through? | C-UNCERTAINTY 1, 2 | Fig. 1e, 2b |
| P-12 | Is the optical setup (geometry, modulation, calibration) described? | C-UNCERTAINTY 3 | CD |
| P-13 | Is domain size compared with spot size, and are domain maps tied to loops by scale and by a reference map? | ad hoc; benchmark C-001, C-011 | Fig. 1d, film null |
| P-14 | Is surface preparation characterised (orientation, damage) before surface and bulk are distinguished? | ad hoc; benchmark C-001 (cleaved, Laue-checked faces) | polishing |
| P-15 | Are exchange-bias claims separated from training, minor-loop and history effects with cooling fields of both signs and repeats? | ad hoc; benchmark C-010 (unverified) | Figs. 1c, 2 |
| P-16 | Are optical and transport Hall responses compared on the same sample? | ad hoc; benchmark C-002 | AHE claims |

Techniques given ad hoc items: MCD magneto-optics and domain imaging, surface preparation, exchange-bias loop analysis, optical–transport comparison.

## Part B: Reference triage

Record check by `verify_citations.py` on all 48 references.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [18] | film growth; film AHE; EB; null MCD precedent | p. 3, 5 | matches | high |
| [19] | AHE activation window, VRH, EB, CVT crystals | p. 1, 5 | year differs (arXiv record 2025, cited 2026) | high |
| [22] | surface-state AHE, two loops, null MCD | p. 5 | matches by script; record title is "Surface-Dominated…", cited "Surface-state-driven…" | high |
| [16] | AHE comparison | p. 1, 3 | matches | medium |
| [38] | training effects | p. 3 | matches | medium |
| [41] | memory-effect model | p. 5 | matches | medium |
| [45], [46], [47] | polishing keeps bulk response | p. 5 | [45], [46] match; [47] lookup failed (HTTP 429), arXiv text opened | high |

Background (low priority): [1]–[15], [17], [20], [21], [23]–[37], [39], [40], [42]–[44], [48]. All that were looked up match; no correction or retraction notice was reported for any reference. [36] title in the record differs from the cited one (later arXiv version).

Placeholder citations: none.

Relevant work: the paper cites [36] and [37] (spontaneous Kerr effect in bulk MnTe) only as "microscopic origin remained unclear" and does not confront their bulk-crystal results with its conclusion. No uncited source is added.
