# Checklist and reference triage

## A. Checklist
Core cards used: all seven. Benchmarks for core items are the ones on the cards. Item C-CONTROLS 2 (blinding) is kept as a note only; C-CONSISTENCY 4 and C-EVIDENCE 4 found nothing to apply to beyond the items below.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | end matter |
| P-2 | Do derived quantities (shifts, Δn, fold change) carry uncertainties and a stated calibration? | C-UNCERTAINTY | Sec. Results, Fig. S1c |
| P-3 | Is there a control that lacks only the NHC (same anneal, same handling)? | C-CONTROLS | Experimental, Fig. 5 |
| P-4 | Is every ordinary alternative to NHC charge transfer tested? | C-CONTROLS | Results |
| P-5 | Are fitting and histogram procedures described and raw spectra shown? | C-PROCESSING | Experimental, Figs. 3-5 |
| P-6 | Does each conclusion match a result of the same scope? | C-EVIDENCE | abstract, conclusions |
| P-7 | Is there a second, independent kind of measurement? | C-EVIDENCE | whole paper |
| P-8 | Are values, samples and figure references consistent? | C-CONSISTENCY | whole paper |
| P-9 | How many independent flakes stand behind each layer number? | C-STATISTICS | Figs. 2-4 |
| P-10 | Was the sample annealed but undosed measured (vacuum desorption of adsorbates changes A1g)? | ad hoc Raman doping [C-001] | Experimental |
| P-11 | Is the laser power/objective matched, or a power series shown? | ad hoc Raman doping [C-001] | Experimental |
| P-12 | Are the A1g shift and linewidth changes mutually consistent with electron doping? | ad hoc Raman doping [C-002] | Results, SI maps |
| P-13 | Are defect-mode spectra (LA(M)) and E2g linewidth shown? | ad hoc Raman disorder [C-003] | Results |
| P-14 | Is the adsorbate shown to be on the MoS2 surface itself? | ad hoc surface chemistry (unverified judgement) | SI XPS |

Technique with ad hoc items: Raman spectroscopy as a doping and disorder probe; molecular vapour deposition (P-14).

## B. Reference triage
Records of the 83 DOI-bearing entries were looked up with verify_citations.py (two of the paper's 85 entries were merged with a neighbour by page breaks in the text extraction, so their records were compared through that neighbour). Lookups for [15] and [61] returned HTTP 429 (not checked). No mismatch attributable to the paper was found. Notices: errata on [28], correction on [78], correction on [82]; no claim turns on them.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [64] Miller 2015 | calibration, atmosphere/water gating, 1/N scaling, comparison | Intro, Results | matches | high |
| [77] Chakraborty 2012 | A1g sensitivity to doping | Results | matches | high |
| [66] Mignuzzi 2015 | calibration, electron-phonon statement, LA(M) | Intro, Results | matches | high |
| [27] Jones 2022 | NHC doping, binding | Intro | matches | medium |
| [28] Crudden 2014 | NHC doping (in a list), gold SAMs | Intro | matches; errata | medium |
| [63] Tran 2025 | masked NHC doping | Intro | matches | medium |
| [26] Gao 2025 | NHC on TMDs | Intro | matches | medium |
| [68]-[70] | layer-number Raman values | Results, Figs. 3-5 | matches | low |

All other references: background, low priority ([1]-[14], [16]-[25], [29]-[62], [65], [67], [71]-[76], [78]-[85]).

Incomplete or wrong citations in the text: the Fig. S1c caption cites "[65]" (the modulation-doping paper of Dingle et al.) for solid-electrolyte gating; the sentence on electron-phonon coupling cites [66] (an ion-bombardment disorder study). SI reference list has two entries, both complete. Relevant uncited work: none named.
