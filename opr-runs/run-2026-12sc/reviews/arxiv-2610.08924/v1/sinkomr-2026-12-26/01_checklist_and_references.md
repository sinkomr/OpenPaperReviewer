# Phase 1: Checklist and reference triage

## Part A: Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do Iexc, Rn, T, Δ, Bc carry uncertainties, propagated? | C-UNCERTAINTY | Figs. 2, 5, Table S1 |
| P-3 | Are instruments and series resistances calibrated and accounted for? | C-UNCERTAINTY | Methods |
| P-4 | Is there a comparison without the claimed effect (no wet etch; normal state)? | C-CONTROLS | Figs. 1, 2, 3 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | transparency, supercurrent steps, field anisotropy |
| P-6 | Are fits, guides and thresholds described and robust? | C-PROCESSING | Figs. 2e, f, 4, 5 |
| P-7 | Is there more than one independent line of evidence for headlines? | C-EVIDENCE | transparency, ballisticity |
| P-8 | Are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusions |
| P-9 | Do values agree across text, figures, table and SM, and recompute? | C-CONSISTENCY | whole paper |
| P-10 | Do separately labelled panels show different data? | C-CONSISTENCY | Figs. 4, S9, S8 |
| P-11 | Number of devices, yield, exclusion rules | C-STATISTICS | Table S1, Fig. 2 |
| P-12 | Are representative devices typical of the set? | C-STATISTICS | QPC, spectra |
| P-13 | Josephson junctions: is transparency from excess current checked against its model sensitivity and a second method? (benchmark: Averin & Bardas 1995; OTBK as in Mortensen et al. 1999) | ad hoc | Fig. 2 |
| P-14 | QPC with superconductor: are GS and GN taken at the same gate voltage and compared with the Beenakker relation over the range? (benchmark: Beenakker 1992) | ad hoc | Fig. 3 |
| P-15 | SQPC: are supercurrent steps compared with eΔ/ħ and with premature switching? (benchmark: Furusaki et al. 1992, unverified, not opened) | ad hoc | Fig. 4 |

Techniques: transport in Josephson junctions, QPC conductance spectroscopy, SQPC switching current, STEM/EDS, magnetotunnelling. Ad hoc items were written for the first three. No core item was dropped; the randomization/blinding item of C-CONTROLS does not apply to device physics and is not used.

## Part B: Reference triage

Record check: `verify_citations.py` on the 70 main-list references with a DOI or arXiv link in the PDF (2026-12-26): 61 match, 9 flagged "year" mismatch (refs. 8, 14, 17, 30, 32, 33, 35, 43, 51), which come from the reference strings having been truncated before the year; titles and authors agree. No notices reported. Ref. 1 (book chapter, no identifier): not checked. SM references not run.

| Ref | Role | Where | Priority |
|---|---|---|---|
| 33 (Valentini 2024) | comparison: highest IcRn in Al/Ge | p. 2 | high |
| 53 (Xiang 2006), 54 (Ridderbos 2018) | comparison | p. 2 | high |
| 57 (Beenakker 1992) | theoretical basis, Eq. 1 | p. 4 | high |
| 39 (Hendrickx 2019) | SQPC precedent, contact method | pp. 1, 6 | medium |
| 46 (Averin–Bardas), 47–49 (OTBK, Mortensen) | method | pp. 3, 9 | medium |
| 44 (Stehouwer 2023), 45 (Baraissov 2019) | wafer and wet etch | pp. 2, 3 | medium |
| 51 (Kjaergaard 2016), 62–67 | comparison for SQPC suppression | p. 6 | medium |
| 2, 52 | ξ0, length regimes | p. 2 | medium |

All other references (3–32, 34–38, 40–43, 50, 55, 56, 58–61, 68–71) are background or single supports of passing statements: low.

Incomplete or placeholder citations: none seen. Uncited relevant work: none named.
