# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards all apply; none dropped. Techniques: magnetometry/anisotropy, specific heat, thermopower, magnetoresistance, Hall/anomalous Hall. Ad hoc items were written for magnetometry, specific heat, MR and Hall; their benchmarks are textbook relations or sources verified in Phase 7, otherwise marked unverified judgement.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and the supplement available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Figs. 1, 4, 5 |
| P-3 | Are uncertainties stated and propagated? | C-UNCERTAINTY 1, 2 | Figs. 1e, 4, 5 |
| P-4 | Are calibrations and geometry factors described? | C-UNCERTAINTY 3 | II |
| P-5 | Are controls or nulls shown? | C-CONTROLS 1, 2 | MR, Hall |
| P-6 | Are ordinary alternatives tested? | C-CONTROLS 3 | interpretation |
| P-7 | Is the raw data shown and is the result robust to fit choices? | C-PROCESSING 2, 3 | Hall fits, Cp fit, MRx |
| P-8 | Does evidence match claim strength, with independent lines? | C-EVIDENCE 1, 2 | headline |
| P-9 | Do conclusions match results? | C-EVIDENCE 3 | Abstract, V |
| P-10 | Are any values beyond known limits? | C-EVIDENCE 4 | γ, Cmag |
| P-11 | Same samples and values everywhere; prior reports? | C-CONSISTENCY 1 | all |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | n, x, Ksh |
| P-13 | Do figures show what the text says, and agree with one another? | C-CONSISTENCY 3, 4 | Figs. 3–5 |
| P-14 | Sample count and scatter | C-STATISTICS 1–4 | all |
| P-15 | Is low-field M(T) compared with the demagnetization limit? | ad hoc (demagnetizing factors, ref. [41]; unverified judgement) | Fig. 1b |
| P-16 | Is the lattice/electronic specific-heat separation physical (Dulong–Petit, positive Cmag, low-T γ)? | ad hoc (textbook; unverified judgement) | Fig. 1d |
| P-17 | Does R0 extraction account for M(H) and MR in the anomalous term? | ad hoc (Pal et al. 2024, which fits M(H) explicitly) | Fig. 5 |
| P-18 | Is the AHC compared at fixed magnetization state and normalised by M when T is varied? | ad hoc (ρA = RsM; ref. [19], Pal et al.) | Fig. 5d–f |
| P-19 | Is ordinary ferromagnetic AMR excluded before invoking domain mechanisms? | ad hoc (unverified judgement) | Figs. 3, 4 |

## Part B: Reference triage

Record checks used verify_citations.py on the DOIs found or inferred for the reference list.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [19] | same-group earlier AHE study; source of AHC/Hall claims and methods | I, II, III E, IV | matches | none | high |
| [29] | earlier F4GT SRT transport; cited for agreement | I, III A, III E | not checked by script (DOI 10.1038/s41699-024-00463-y confirmed via Crossref) | none seen | high |
| [56] | independent NV evidence for SRT | IV | matches | none | high |
| [8] | F4GT properties, SRT | I | matches | none | medium |
| [15] | F4GT spin polarization and anisotropy | I | matches | none | medium |
| [39] | support for large-γ interpretation | III A | matches | none | medium |
| [42] | Fe3GeTe2 anisotropy value | III A | matches | none | medium |
| [28] | flat-band theory | I, IV | matches | none | medium |
| [30] | half-metal/TMR prediction | I | matches | none | low |
| [31] | DMFT | I | matches | none | low |
| [52] | basis of domain model Eqs. 10–12 | III D | mismatch with first DOI tried; 10.1063/1.4904919 is the record for JAP 117, 034301 | none | medium |
| [9] | family background | I | matches | correction on record (doi:10.1103/physrevb.107.224422 lists one) | low |

Background, low priority (records matched unless named): [1–7, 10–14, 16–18, 20–28, 30, 31, 33, 35–38, 40, 41, 44–51, 53–55]. Not found by the script or not checked: [20], [21], [32] (10.1103/PhysRevB.113.045114 had no registry record), [34] (supplement note), [43].

- Incomplete citations: [34] reads "See the supplemental material..." and the material is not attached.
- Uncited relevant work: none named beyond works already cited.
