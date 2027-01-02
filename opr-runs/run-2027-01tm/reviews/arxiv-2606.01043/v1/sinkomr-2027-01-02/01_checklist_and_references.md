# Phase 1: Checklist and reference triage

## A. Checklist

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, and enough analysis detail, available? | C-AVAILABILITY | whole paper |
| P-2 | Do values, conditions and labels agree everywhere? | C-CONSISTENCY | Figs. 4, 5, 7; text |
| P-3 | Can quoted numbers be recomputed, and do figures show what the text says? | C-CONSISTENCY | Figs. 4–7 |
| P-4 | Are separate measurements separate data? | C-CONSISTENCY | Fig. 4b,c vs 7e |
| P-5 | Is there a comparison where the effect should be absent (geometry nulls)? | C-CONTROLS | Fig. 7 |
| P-6 | Are ordinary alternatives tested (bulk bands, artefacts, mixing)? | C-CONTROLS | ARPES, SdH, WAL |
| P-7 | Does evidence match claim size; are there independent lines? | C-EVIDENCE | TI claim |
| P-8 | Do conclusions match results; are any values beyond physical limits? | C-EVIDENCE | abstract, Sec. VIII |
| P-9 | Is every processing step described and robust (background, FFT window, fit range)? | C-PROCESSING | Figs. 5, 6 |
| P-10 | Number of crystals and replication stated? | C-STATISTICS | transport, ARPES |
| P-11 | Uncertainties stated and propagated? | C-UNCERTAINTY | n_h, F, Berry phase, l_φ |
| P-12 | Are surface states separated from bulk states in ARPES (photon-energy dependence, spin)? Benchmark: Ando, J. Phys. Soc. Jpn. 82, 102001 (2013) [C-002] | ad hoc (ARPES) | Fig. 3 |
| P-13 | Is the fan diagram built with a stated convention, fixed frequency and uncertainty? Benchmark: C-002 | ad hoc (SdH) | Fig. 5e |
| P-14 | Is the WAL fit dimensionally consistent, with α and dimensionality justified? Benchmark: C-002 (HLN for 2D) | ad hoc (WAL) | Fig. 6, Eq. 8 |
| P-15 | Are Hall data antisymmetrized, scaling with the normal field component? | ad hoc (magnetotransport); benchmark: Cao et al. [C-001] for tilt behaviour | Fig. 7d–f |
| P-16 | Does the DFT report parity data, structure used and functional sensitivity? Benchmark: Fu and Kane [C-005] | ad hoc (DFT) | Sec. III |

Ad hoc items were written for ARPES, SdH, WAL, magnetotransport and DFT. No core card was dropped.

## B. Reference triage

Record checks used `verify_citations.py` on DOIs found for the listed references (the paper prints none).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [32] Vergniory et al., PRB 92, 045134 | prior prediction of triviality | Introduction | matches | none found by the lookup | high |
| [45] Cao et al., PRL 108, 216803 | support for sin²θ interpretation (same work as [37], source of comparable n) | Secs. IV, VII | matches | none found by the lookup | high |
| [33],[34] Fu, Kane (and Mele) | basis of Z2 method | Sec. III, VI | matches | none found by the lookup | medium ([34] read) |
| [35] Ning et al., Sci. Rep. 3, 1564 | support for upturn explanation | Sec. IV | matches | none found by the lookup | medium |
| [36] Mal et al., Sci. Rep. 9, 7018 | upturn, SdH precedent | Secs. IV, V | not checked | not checked | low |
| [40] Murakawa et al., Science 342, 1490 | index assignment convention | Sec. V | matches | none found by the lookup | medium |
| [44] Hikami, Larkin, Nagaoka | WAL model | Sec. VI | matches | none found by the lookup | medium |

Background, low priority, not checked (no identifier given): [1]–[31], [37]–[39], [41]–[43], [46]–[68].

**Incomplete citations:** none found. **Duplicates:** [17] and [44] are the same article; [37] and [45] are the same article.

**Uncited work a reader would expect:** none named as required. Ando's review (C-002) and Lu and Shen (C-003) are used by this review as benchmarks.
