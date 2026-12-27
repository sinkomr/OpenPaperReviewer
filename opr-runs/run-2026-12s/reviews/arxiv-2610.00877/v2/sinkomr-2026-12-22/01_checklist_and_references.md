# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards all apply.

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | Fig. 4(e,f), Ku |
| P-3 | One sample list and one value per quantity? | C-CONSISTENCY | 170/172 K; onset temperatures |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 12 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY | Fig. 2 |
| P-6 | Do separately presented panels show different data? | C-CONSISTENCY | all images, Fig. 1(f) |
| P-7 | Control where the effect should be absent? | C-CONTROLS | LTEM, AC χ, ρ |
| P-8 | Protection against expectation in choosing images and sizing textures? | C-CONTROLS | Figs. 3, 4 |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS | DMI origin, kinks |
| P-10 | Is evidence in proportion to the claim? | C-EVIDENCE | E-07 |
| P-11 | Independent lines of evidence per headline? | C-EVIDENCE | headlines |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-13 | Values beyond established limits? | C-EVIDENCE | M, Ku |
| P-14 | Every processing step described? | C-PROCESSING | images, ARPES |
| P-15 | Raw data alongside processed for headline results? | C-PROCESSING | LTEM, ARPES |
| P-16 | Do features survive processing choices? | C-PROCESSING | ρ kink, LTEM filtering |
| P-17 | Number of independent samples and textures stated? | C-STATISTICS | all |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS | hysteresis, size trend |
| P-19 | Analysis choices disclosed? | C-STATISTICS | image and feature selection |
| P-20 | Scatter consistent with stated uncertainty? | C-STATISTICS | Fig. 4(e,f) |
| P-21 | Uncertainty on each quantity, with its origin? | C-UNCERTAINTY | T_C, Ku, d_sk |
| P-22 | Uncertainties propagated to derived quantities? | C-UNCERTAINTY | Ku, x |
| P-23 | Calibration of field, temperature, length? | C-UNCERTAINTY | LTEM, STM |
| P-24 | LTEM: are tilt angles stated, and is chirality claimed only from contrast that depends on it? | ad hoc [C-002] | Fig. 3 |
| P-25 | LTEM: is Néel character shown for the bubbles themselves by a tilt series? | ad hoc [C-002] | Figs. 3(c), 4 |
| P-26 | Structure: was a non-centrosymmetric or doubled superstructure tested before local-only inversion breaking is assumed? | ad hoc [C-001] | A-01, E-07 |
| P-27 | Micromagnetics: are stray-field and DMI textures separated by a measurement or an energy model with the correct stationary condition? | ad hoc [C-009] | E-01, E-02 |
| P-28 | Anisotropy: is Ku extracted from a stated fit or area method within the measured field range? | ad hoc (unverified judgement) | B-10 to B-12 |
| P-29 | AC susceptibility: are frequency and DC-field dependence used before assigning a texture? | ad hoc (unverified judgement) | C-05 to C-07 |

Ad hoc items were written for LTEM, structure refinement, micromagnetic interpretation, magnetometry and AC susceptibility.

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 38 references with DOIs: 37 matched on first pass. Ref. [21] was first looked up under a mistyped DOI; with the correct DOI (10.1038/s41467-022-31319-y) it matches the reference. Ref. [25] is a report without a DOI: not checked. No correction or retraction was reported by the script.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| [21] | theoretical basis (local DMI); precedent | pp. 3, 12 | matches | high |
| [31] | support for in-plane spin fluctuation; closest prior sample | p. 9 | matches | high |
| [32] | mechanism of in-plane spin fluctuation | p. 9 | matches | high |
| [30] | support for domain effect in ZFC/FC | p. 8 | matches | medium |
| [33] | basis of LTEM tilt method | p. 10 | matches | high |
| [7] | ARPES comparison | p. 7 | matches | medium |
| [20] | local DMI | p. 3 | matches | medium |
| [17] | local DMI | p. 3 | matches | medium |
| [38] | local inversion breaking | p. 14 | matches | low |

Background, low priority (record matches unless noted; [25] not checked): [1]–[6], [8]–[16], [18], [19], [22]–[24], [26]–[29], [34]–[37], [39].

**Incomplete citations:** none found.

**Relevant work not cited:** none that a verdict depends on. A micromagnetic treatment of stray-field versus DMI skyrmions (Büttner, Lemesh and Beach, Sci. Rep. 8, 4464 (2018) [C-009]) bears directly on the energy argument.
