# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: scanned Josephson tunnelling microscopy (ad hoc items P-20 to P-24) and Wannier-projected Josephson calculations (P-25, P-26). Core-card items dropped: C-CONTROLS 2 kept in reduced form; C-CONSISTENCY 4 kept; none dropped outright. C-STATISTICS 2 (effect sizes against thresholds) does not apply: no significance test is used.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and in what form? | C-AVAILABILITY | Data availability |
| P-2 | Is code or enough analysis and model detail given? | C-AVAILABILITY | Methods |
| P-3 | Do quantities carry uncertainties? | C-UNCERTAINTY | Figs. 1–2 |
| P-4 | Are uncertainties and model assumptions carried into conclusions? | C-UNCERTAINTY | Fig. 3 |
| P-5 | Is calibration (lengths, conductance, registry) described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | Fig. 2g–i |
| P-7 | Were steps taken against expectation-driven selection? | C-CONTROLS | Fig. selection |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS | Headline interpretation |
| P-9 | Are processing steps described? | C-PROCESSING | Maps |
| P-10 | Are unprocessed data shown or available? | C-PROCESSING | Maps |
| P-11 | Do features survive processing choices? | C-PROCESSING | Nodal lines |
| P-12 | Is evidence proportionate for tier-3 claims? | C-EVIDENCE | H3, H5 |
| P-13 | Is there more than one independent line of evidence? | C-EVIDENCE | H5 |
| P-14 | Are conclusions no stronger than results? | C-EVIDENCE | Abstract, conclusion |
| P-15 | Does any value exceed established limits? | C-EVIDENCE | Figs. 1, 2 |
| P-16 | Are samples and values consistent throughout? | C-CONSISTENCY | Whole paper |
| P-17 | Can derived numbers be recomputed; do figures show what the text says? | C-CONSISTENCY | Figs. 1–3 |
| P-18 | Are numbers of samples, tips and fields stated? | C-STATISTICS | Methods |
| P-19 | Are choices of representative data disclosed, and does scatter fit the method? | C-STATISTICS | Figs. 2, 3 |
| P-20 | Is the zero-bias feature shown to be Josephson pair tunnelling by its junction-resistance scaling and line shape in the phase-diffusive regime? (benchmark: Naaman et al. 2001, ref. 13) | ad hoc | Fig. 1 |
| P-21 | Is the spatial pattern in g0 separated from variation of the normal-state transparency and tip height, for example by g0·RN² or IC·RN normalization at each pixel? (benchmark: Randeria et al. 2016, ref. 19; unverified judgement unless that source is opened) | ad hoc | Fig. 2 |
| P-22 | Is the pattern reproduced with more than one tip, junction resistance and field of view? (unverified judgement) | ad hoc | Fig. 2 |
| P-23 | Is the tip's apex symmetry checked, for example on a reference surface with comparable lattice? (unverified judgement) | ad hoc | Fig. 2g–i |
| P-24 | Is the lattice registry of the conductance map established independently? (benchmark: Ding et al., ref. 41) | ad hoc | Fig. 2a–d |
| P-25 | Are competing pairing states calculated with the same model and shown? (benchmark: Choubey and Hirschfeld, ref. 15) | ad hoc | Fig. 3, SI |
| P-26 | Is the calculated observable the measured one (|IJ|² for g0), including finite tip extent? (benchmark: Choubey and Hirschfeld, ref. 15; Naaman et al.) | ad hoc | Fig. 3 |

## Part B: Reference triage

Records checked with `verify_citations.py` on 2026-12-26.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 27 Fan et al. 2015 | source of gap values; background for "unresolved" | Intro, results | matches | none found | high |
| 41 Ding et al. 2026 | basis of the lattice registry | results | matches | none found | high |
| 15 Choubey and Hirschfeld 2024 | theoretical basis of the calculation | Intro, Methods | matches (title carries markup) | none found | high |
| 40 Agterberg et al. 2017 | theoretical basis (nodeless d-wave; model) | Intro, Methods | matches | none found | high |
| 30 Zhang et al. 2016 | background; gap structure | Intro | matches | none found | high (bears on H5) |
| 31 Du et al. 2018 | background | Intro | matches | none found | medium |
| 42 Ternes et al. 2006 | support for Andreev assignment | results | matches | none found | medium |
| 13 Naaman et al. 2001 | background; Josephson signature | results | matches | none found | medium |
| 43 Ivanchenko and Zil'berman 1969 | theory of phase diffusion | results | not checked (no identifier) | — | medium |
| 44 Cuevas et al. 1996 | theory of Andreev order | results | matches | none found | low |
| 21 Sharma et al. 2025 | background | Intro | DOI found by search: 10.1038/s41563-025-02290-y | none found | low |

Background, low priority: refs 1–12, 14, 16–20, 22–26, 28, 29, 32–39, 45–53. Of these, 2, 14, 16, 19, 37 and 50 were checked and match; the rest have no identifier in the paper and were not checked.

**Incomplete or placeholder citations.** None found. Ref. 29 and several others lack identifiers, which is normal for the format.

**Relevant work not cited.**

- Zhang, Ge, Weinert and Li, Commun. Phys. 3, 75 (2020), doi:10.1038/s42005-020-0351-1: nonmagnetic-impurity bound states as evidence for sign change in the same material. A reader would expect it because it is the main phase-sensitive counterpoint to ref. 27.
- Ge et al., arXiv:1903.07670 (2019): edge-scattering evidence for d-wave pairing in the same material.
