# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: SQUID-read current-biased superconducting film under pulsed light (ad hoc items written), photon-counting statistics (ad hoc items written).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code and supplement available? | C-AVAILABILITY | whole paper |
| P-2 | Are calibrations (Rs, L, SQUID gain, µin, η) and uncertainties given? | C-UNCERTAINTY | pp. 2–8 |
| P-3 | Are nulls shown (light off, dark counts, a non-vortex comparison)? | C-CONTROLS | Secs. II, III |
| P-4 | Are filtering, pulse-height extraction, averaging and decomposition described? | C-PROCESSING | Figs. 3–6, 8 |
| P-5 | Is the evidence as strong as the claim (vortex, first, direct)? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree among text, captions and figures? | C-CONSISTENCY | whole paper |
| P-7 | Are sample sizes, estimators and tests stated? | C-STATISTICS | Figs. 4, 7, 8 |
| P-8 | Do the largest signals respect the bias-current limit, shunt current ≤ Ib (circuit of Fig. 2a)? | ad hoc (benchmark: current conservation in the paper's own circuit) | Figs. 4, 6, 8 |
| P-9 | Does quantization of ∫v dt identify the carrier of the 2π winding? | ad hoc (benchmark: Josephson relation, paper Eq. 1) | Sec. III A |
| P-10 | Does the g(2) of the raw count match what several quanta per photon from Poisson light requires, g2 = 1 + (<m²> − <m>)/(λ<m>²)? | ad hoc (benchmark: compound-Poisson moments, derived in 05_methods.md) | Figs. 7, 8 |
| P-11 | Is photon-number assignment quantified (overlap, misassignment, range)? | ad hoc (unverified judgement) | Fig. 8 |

No core card was dropped. No user concerns (standard review).

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [8] Zotova & Vodolazov, PRB 85, 024509 (2012) | theoretical basis of VAP nucleation; w/ξ dependence | p. 1 | matches; no notice reported | high |
| [17] Dobrovolskiy et al., Nat. Commun. 11, 3291 (2020) | source of the vortex velocity (800 ps) | p. 4 | matches; no notice reported | high |
| [10] Renema et al., PRB 87, 174526 (2013) | hotspot and vortex refinements | p. 1 | matches; no notice reported | medium |
| [15] Hattori et al., SuST 35, 095002 (2022) | comparison of device performance | p. 2 | matches; no notice reported | medium |
| [12] Engel et al., SuST 28, 114003 (2015) | vortex-based descriptions (one of several) | p. 1 | matches; no notice reported | medium |
| [13] Semenov et al., Physica C 468, 627 (2008) | vortex-based descriptions (one of several) | p. 1 | not checked (no identifier printed; the DOI tried belonged to another article) | medium |

Background, low priority: [1]–[7], [16] (no identifiers printed; not checked), [9], [11], [14] (match).

Identifiers are not printed in the paper; those used for the record check were supplied by the reviewer and confirmed by title, author and year.

Incomplete citations: reference [1] is printed without a book title or editor beyond "Cryogenic particle detection". No placeholders.

Relevant work not cited: Bulaevskii, Graf and Kogan, PRB 85, 014505 (2012) [C-006], a theory of vortex-assisted photon counts, bears directly on the mechanism discussed.
