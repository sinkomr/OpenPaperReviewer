# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: pulsed electromigration transport, differential optical microscopy, KPFM, scanning laser microscopy (SLM), finite-element modelling, nanoprobe XRD. Ad hoc items are written for transport/relaxation, SLM and modelling.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available with an identifier? | C-AVAILABILITY | Data statement |
| P-2 | Do reported quantities carry uncertainties, propagated and calibrated? | C-UNCERTAINTY | Sec. 3.2, 3.4 |
| P-3 | Are there controls in which the effect should be absent (no-current relaxation, pristine maps)? | C-CONTROLS | Figs. 2, 4, 5 |
| P-4 | Are ordinary alternatives tested by measurement (thermomigration, local ordering, surface effects)? | C-CONTROLS | Sec. 3.2–3.5 |
| P-5 | Is processing described and robust (image subtraction, offsets, Tc criterion)? | C-PROCESSING | Figs. 3, 5, S3 |
| P-6 | Is the evidence in proportion, with independent methods agreeing? | C-EVIDENCE | headline claims |
| P-7 | Do conclusions match results? | C-EVIDENCE | Abstract, Sec. 4 |
| P-8 | Do values agree across text, figures, captions and supplement? | C-CONSISTENCY | all |
| P-9 | Are the number of devices and repeats stated per result? | C-STATISTICS | all |
| P-10 | Is the delay between stress and resistance reading stated and controlled? (benchmark: Lloyd and Koch 1988, resistance decay after stress, doi:10.1063/1.99517) | ad hoc | Fig. 2, S1 |
| P-11 | Is an activation energy compared with measured oxygen diffusion and ordering energies? (benchmark: Rothman et al. 1989, doi:10.1103/PhysRevB.40.8852) | ad hoc | Sec. 3.2 |
| P-12 | Is a Tc-to-doping-to-oxygen conversion valid for YBCO, including the 1/8 anomaly and chain order? (benchmark: Liang et al. 2006, doi:10.1103/PhysRevB.73.180505) | ad hoc | Sec. 3.4 |
| P-13 | Are model parameters taken as a consistent set and is the model able to test the alternative it dismisses? (benchmark: Rothman et al. 1989) | ad hoc | Sec. 2.6, 3.5 |

No core card was dropped.

## B. Reference triage

Record checks: `verify_citations.py` on all entries with a DOI or arXiv id. All match except: [38] first author (the record lists an institution first), [30] and [40] (year field: the text extraction of the entry is broken across pages; authors and title agree). No correction or retraction notice was reported by the script. [39] (book) and a few entries without identifiers were not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [43] Rothman 1989 | benchmark for Ea | Sec. 3.2 | matches | high |
| [44] Veal 1990 | benchmark for Ea | Sec. 3.2 | matches | high |
| [17] Rothman 1991 | source of D0 | Sec. 2.6; intro | matches | high |
| [47] Liang 2006 | p to oxygen content | Sec. 3.4, Fig. 5 | matches | high |
| [46] Presland 1991 | Tc to p | Sec. 3.4 | matches | high |
| [18] Trabaldo 2022 | work function; EM | Sec. 3.3.2 | matches | medium |
| [40] Collienne 2022 | FEM framework | Sec. 2.6 | matches (year field) | medium |
| [41] Semba 2001 | resistivity law | Sec. 2.6 | matches | medium |
| [31], [32] | optical contrast | Sec. 2.3 | matches | medium |
| [50] Quaglio-Gomes 2026 | XRD method | Sec. 3.5, S3 | matches | medium |
| [49] Jorgensen 1990 | c-axis vs oxygen | S3 | matches | medium |
| [21], [22] | Nb multiterminal precedent | Sec. 1, 3.2 | matches | medium |
| [51], [52] | resistance drop by disorder | Sec. 3.5 | matches | medium |
| [29], [48] | SLM convolution, stretched exponent | Sec. 3.2, 3.4 | matches | medium |

Background, low priority (records match unless named above): [1]–[16], [19], [20], [23]–[28], [30], [33]–[39], [42], [45], [53].

Incomplete citations: none found. Related work a reader would expect: Tu, Yeh, Park and Tsuei, Phys. Rev. B 39, 304 (1989), doi:10.1103/PhysRevB.39.304, reports oxygen in-diffusion activation energies from 0.5 eV (δ = 0.38) to 1.3 eV (δ = 0), which bears directly on Sec. 3.2.
