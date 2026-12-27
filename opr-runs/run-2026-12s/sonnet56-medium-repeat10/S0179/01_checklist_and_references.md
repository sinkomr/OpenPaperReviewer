# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: XRD, VSM, pulsed switching, harmonic Hall, DFT/Wannier SHC, phenomenological strain fit. Ad hoc items written for XRD/strain, harmonic Hall, gradient mechanism and calculation.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole |
| P-2 | Is analysis described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Eq. 1-4, Fig. 2f |
| P-3 | Do headline quantities carry uncertainties, propagated? | C-UNCERTAINTY | χDL, ξDL, ts, tr, c |
| P-4 | Are instruments and geometry calibration described? | C-UNCERTAINTY | J, V2ω |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | bulk SOT, mechanism |
| P-6 | Is each ordinary alternative tested by measurement? | C-CONTROLS | sign reversal |
| P-7 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do independent lines of evidence support headlines? | C-EVIDENCE | polarity, mechanism |
| P-9 | Do values agree across text, figures and equations? | C-CONSISTENCY | ξDL, SR, c, KU |
| P-10 | Is the number of independent films/devices stated? | C-STATISTICS | all transport |
| P-11 | Are fit parameters fewer than data, with scatter in keeping? | C-STATISTICS | Eq. 4, Fig. 3c |
| P-12 | Is the in-plane lattice constant measured before strain is claimed? | ad hoc; benchmark C-002 (in-plane value there is inferred, with stated assumption) | p.4 |
| P-13 | Are planar Hall corrections applied to harmonic Hall fields? | ad hoc; benchmark C-001 | Eq. 1 |
| P-14 | Is the net gradient torque computed from the two boundaries or an integral over the film? | ad hoc; benchmark C-002 | Eq. 3-5 |
| P-15 | Are SHC convergence, disorder treatment and lattice constraint stated? | ad hoc; unverified judgement | Fig. 4 |

Core-card items dropped: randomization and blinding (C-CONTROLS 2) do not usefully apply to thickness-series materials measurements; image duplication is covered by looking at the figures (no repeated panel seen).

## Part B: Reference triage

Records checked with scripts/verify_citations.py after a Crossref title lookup.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [38] | sole support: t2g/eg position favours large SHC in Heuslers | p.9 | matches | none | high |
| [26] | support: Co2MnGa Weyl, large SHE | p.2 | Crossref top hit was the erratum PRL 122, 059901 (2019) of the cited article | erratum | medium |
| [27], [28] | same as [26] | p.2 | matches | none | medium |
| [37] | basis of harmonic analysis | Eq. 1 | matches | none | high |
| [23] | Co2MnGa self-induced SOT | p.2 | matches | none | high (prior strain-gradient mechanism) |
| [33] | 1/t behaviour of HM/Heusler; also PMA of tetragonal alloys | p.2, p.6 | matches | none | medium |
| [31] | PMA of MnCoGa | p.2 | matches | none | medium |
| [32] | MnCoGa PMA, lattice expansion | p.2, p.3 | matches | none | medium |
| [29], [30] | strain sensitivity of Co2MnGa | p.2 | matches | none | medium |
| [22] | large SHE in Co2MnGa | p.2 | matches | none | medium |
| [7] | gradient bulk SOT | p.1-2 | matches | none | medium |
| [11] | single-layer bulk SOT | p.2 | matches | none | medium |

Background, low priority (records match): [1]-[6], [8]-[10], [12]-[21], [25], [34], [35]. [24] matches; a publisher correction exists (doi:10.1002/advs.202504185) and no claim leans on it. [36] is a code repository, not checked.

Incomplete citations: none. Uncited work a reader would expect: none named beyond what is cited; [23] is cited but its thickness-dependent strain mechanism is not discussed.
