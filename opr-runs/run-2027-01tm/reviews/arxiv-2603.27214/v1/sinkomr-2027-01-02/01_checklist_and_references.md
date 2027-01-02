# Checklist and reference triage

## Part A: Checklist

Core cards all apply. Techniques with ad hoc items: STM/STS of magnet-superconductor hybrids; vortex imaging; exchange estimate. (MBE growth is covered by C-CONSISTENCY and C-EVIDENCE.)

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the main data and analysis details available? | C-AVAILABILITY | data statement |
| P-2 | Do quantities carry uncertainties, with their origin? | C-UNCERTAINTY | ξ, shifts, gap, Hc2, J |
| P-3 | Is calibration/energy resolution stated? | C-UNCERTAINTY | Methods |
| P-4 | Is each headline effect compared with a control where it should be absent or different? | C-CONTROLS | Figs. 2-4 |
| P-5 | Are alternatives tested by measurement? | C-CONTROLS | Figs. 2-4, IV |
| P-6 | Are processing steps (background, normalisation, fits) described? | C-PROCESSING | Figs. 2, 3 |
| P-7 | Is evidence proportionate, and conclusions no stronger than results? | C-EVIDENCE | abstract, IV |
| P-8 | Do values agree between figures and text? | C-CONSISTENCY | Figs. 2g, 3f |
| P-9 | Can derived numbers be recomputed? | C-CONSISTENCY | moiré, spacing, J |
| P-10 | Are numbers of independent samples and selection rules stated? | C-STATISTICS | all figures |
| P-11 | Is the magnetic state of the monolayer measured? | ad hoc; benchmark: ref. 46 confirmed ferromagnetism of its film by a separate measurement [C-001] | title, abstract |
| P-12 | Are in-gap edge states tested for spatial extent and for tunneling-transmissivity (or field) response before assignment? | ad hoc; benchmark: ref. 47 [C-002] | Fig. 4 |
| P-13 | Are field-dependent spectra taken at stated positions relative to vortices? | ad hoc; unverified judgement | Fig. 2e-g |
| P-14 | Is the exchange estimate for the moment-to-conduction-electron coupling, with a computed or measured prefactor? | ad hoc; benchmark: ref. 50 computes Cr-Nb exchange by DFT [C-005] | IV |
| P-15 | Is the topological criterion used the one the cited models give? | ad hoc; benchmark: ref. 30 [C-008] | IV |

## Part B: Reference triage

Record lookup (verify_citations.py) on the 60 references with DOIs (all but 26, taken from the Crossref reference list of the published version): all 60 records match author and year; no retraction or correction notice reported. Ref. 26 (JAERI report) not checked. Ref. 33 prints page "14451" while its DOI is 10.1103/PhysRevB.107.144513.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 28 | sole support: CrBr2 helimagnetism; one source of J0 | I, IV | matches | none found | high |
| 46 | shift, DFT; system in generalisation | III.A, IV | matches | none found | high |
| 47 | YSR analogy; CrBr3 comparison | III.A, III.D, IV | matches | none found | high |
| 48 | MnTe comparison | III.A, IV | matches | none found | high |
| 50 | CrCl3 comparison | III.A, IV | matches | none found | high |
| 53 | MnSe comparison | IV | matches | none found | high |
| 58 | basis of exchange law | IV | matches | none found | high |
| 30-34 | theoretical basis of J > Δ | III.D, IV | matches (33: page) | none found | high (30), medium (31-34) |
| 27, 59, 60, 61 | source of J0 | IV | matches | none found | medium |
| 45 | shift and DFT | III.A | matches | none found | medium |
| 49 | tunneling-barrier example | III.A | matches | none found | high (same material class on same substrate) |

Background, low priority (records match): 1-25 (except where listed), 29, 35-44, 51, 52, 54-57. Ref. 26 not checked.

- Incomplete or placeholder citations: none.
- Relevant work not cited: none identified that was opened in this run. The relevant content of cited ref. 49 (in-gap edge states in CrI2/NbSe2) is not discussed.
