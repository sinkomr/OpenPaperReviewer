# Phase 1: Checklist and reference triage

Techniques: ARPES (synchrotron and laser, including circular dichroism), STM/STS/QPI, DFT slab/surface calculations, topological-invariant argument. Ad hoc items are written for ARPES, QPI and the topological argument.

## Part A: Checklist

Core cards:

- P-1 (C-AVAILABILITY 1) Are the main data in a repository? — data/code statements.
- P-2 (C-AVAILABILITY 2) Is the analysis described well enough to repeat? — methods.
- P-3 (C-UNCERTAINTY 1) Do headline quantities carry uncertainties and say how obtained? — 40, 30, 100, 5 meV; vF; 76 meV.
- P-4 (C-UNCERTAINTY 2) Are uncertainties carried into derived quantities? — vF, gaps.
- P-5 (C-UNCERTAINTY 3) Is calibration (EF, momentum, STM bias) described? — methods.
- P-6 (C-CONTROLS 1) Is there a comparison where the effect should be absent? — S vs In termination.
- P-7 (C-CONTROLS 3) Is each ordinary alternative tested by measurement? — FB origin, TSFB origin, node arc. (C-CONTROLS 2, blinding, dropped: not applicable to spectroscopy of this kind.)
- P-8 (C-PROCESSING 1) Is every processing step described? — second derivatives, FD division, QPI, gap extraction.
- P-9 (C-PROCESSING 2) Is unprocessed data shown for headline features?
- P-10 (C-PROCESSING 3) Do features survive processing choices?
- P-11 (C-EVIDENCE 1) Is evidence for tier-3 claims strong enough?
- P-12 (C-EVIDENCE 2) Is there a second independent measurement?
- P-13 (C-EVIDENCE 3) Do abstract and conclusion match the results?
- P-14 (C-EVIDENCE 4) Do values exceed established limits or benchmarks? — vF, bandwidth.
- P-15 (C-CONSISTENCY 1) Same values everywhere?
- P-16 (C-CONSISTENCY 2) Do derived numbers recompute?
- P-17 (C-CONSISTENCY 3) Do figures show what the text says?
- P-18 (C-CONSISTENCY 4) Are panels presented as one measurement really one measurement?
- P-19 (C-STATISTICS 1) Number of samples/cleaves?
- P-20 (C-STATISTICS 2, 3, 4) Effect sizes, disclosed choices, plausible scatter?

Ad hoc:

- P-21 (ARPES) Is a surface/2D assignment backed by photon-energy dependence, and are bulk bands that are kz-flat excluded? Benchmark: Damascelli, Hussain, Shen, Rev. Mod. Phys. 75, 473 (2003).
- P-22 (ARPES) Is circular dichroism checked at more than one photon energy before reading it as initial-state texture? Benchmark: Scholz et al., Phys. Rev. Lett. 110, 216801 (2013).
- P-23 (QPI) Is QPI (momentum transfer q) compared with a joint density of states or autocorrelation, not directly with a Fermi surface in k? Benchmark: Wang and Lee, Phys. Rev. B 67, 020511 (2003).
- P-24 (Topology) Do the stated invariants guarantee surface states on the measured face? Benchmark: Fu, Kane, Mele, Phys. Rev. Lett. 98, 106803 (2007).
- P-25 (Topology/symmetry) Is a claimed degeneracy allowed by the surface little group? Benchmark: unverified judgement (textbook group theory).

## Part B: Reference triage

Record check by identifier lookup (scripts/verify_citations.py, this run). All DOIs found by me for the listed entries resolved to records matching the reference text; no correction or retraction was reported. Reference 54 is an arXiv preprint (matches). Reference 58 (book) not checked. Where a title could not be compared automatically (29, 30, 56, 57) author and year agree.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 12 Zhang 2022 | theoretical basis (WTI invariants); prior ARPES | pp. 4, 7, 9, 13, 15 | matches | high |
| 26 Fang 2023 | prior ARPES; record mobility | pp. 4, 13 | matches | high |
| 35 Siegel, 36 Xia, 37 Hao | velocity benchmarks | p. 9 | matches | high (35, 36), medium (37) |
| 40–42 Wu, Takane, Hosen | "previously reported only in" | p. 9 | matches | medium |
| 38, 39 Wang, Park | CD interpretation | p. 9 | matches | medium |
| 11 Kang (CoSn), 19 Yang (CsTi3Bi5), 34 Kang (FeSn) | flat-band comparison | pp. 7, 11 | matches | medium |
| 31 Huang, 33 Ekahana | Co3Sn2S2 surface states/flat band | p. 5 | matches | medium (priority claim) |
| 27, 28, 29 | transport, correlations | pp. 4, 13 | matches | low |
| 43, 44 | STM method | p. 10 | matches | low |

Background, low priority (records match; 58 not checked): 1–10, 13–18, 20–25, 30, 32, 45–57, 59–71.

Incomplete or placeholder citations: none found.

Relevant work not cited: Weihrich, Anusca, Zabel, Z. Anorg. Allg. Chem. 631, 1527 (2005), structure determination of Ni3In2S2 (bears on "newly discovered"); Dai et al., Phys. Rev. Lett. 126, 196407 (2021), Dirac node arcs in M2Te2X (bears on "reported only in"); Scholz et al. (2013), photon-energy-dependent sign of CD.
