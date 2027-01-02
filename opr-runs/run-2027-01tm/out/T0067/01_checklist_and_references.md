# 01 Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; dropped: none of the cards. Item "protection against expectation" is kept only for selection of examples):

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data and analysis choices available or described well enough to repeat? | C-AVAILABILITY | Data statement, Figs. 2–4 |
| P-2 | Do the same samples and values appear consistently in text, captions and figures? | C-CONSISTENCY | Figs. 2–4 |
| P-3 | Do quoted numbers follow from the plotted ones, and do figures show what the text says? | C-CONSISTENCY | Figs. 1–5 |
| P-4 | Is there a control where the effect should be absent, isolating the claimed variable? | C-CONTROLS | Fig. 2K–O, Fig. 3F–J, Fig. 4G–I, Fig. 5E–H |
| P-5 | Are ordinary alternatives to each headline interpretation tested? | C-CONTROLS | Figs. 2–5 |
| P-6 | Is the evidence proportionate to tier-3 claims, and are there independent lines of evidence? | C-EVIDENCE | FQAHE and topology claims |
| P-7 | Do conclusions match specific results in scope and strength? | C-EVIDENCE | Abstract, Discussion |
| P-8 | Is every processing step (peak extraction, fits, map normalization) described and robust? | C-PROCESSING | Figs. 2D/I/N, 3D/E/I/J, 4 |
| P-9 | Is the number of devices and regions behind each result stated, with selection rules? | C-STATISTICS | Fig. 2O and "multiple samples" statements |
| P-10 | Does the scatter fit the stated measurement, and are nulls sensitive enough? | C-STATISTICS | Figs. 2N, 3I |
| P-11 | Do quoted quantities carry uncertainties, with their origin? | C-UNCERTAINTY | Periods, angles, shifts, D |
| P-12 | Are D, filling and twist angle calibrated, and how? | C-UNCERTAINTY | Figs. 1–3 |

Techniques: (1) gate-tunable STM/STS point spectra and line cuts; (2) dI/dV mapping; (3) lattice-relaxation and Hartree-Fock modeling. Ad hoc items:

| Item | Question | Source (benchmark) | Where |
|---|---|---|---|
| P-13 | Is tip-induced gating or band bending considered when site-dependent energies are compared? | ad hoc; Seewald et al., arXiv:2510.09548, which reports that the STM tip acts as a local gate in an RG/hBN measurement | Figs. 2, 3 |
| P-14 | Is the set-point (tip-height normalization) effect addressed for dI/dV maps? | ad hoc; Macdonald et al., arXiv:1606.07402 | Fig. 4 |
| P-15 | Is the hBN alignment orientation (0° or 180°) identified for experiment and model? | ad hoc; Uzan et al., arXiv:2507.20647; Li et al., arXiv:2505.01767 | Figs. 2–5 |
| P-16 | Does a model of the mechanism reproduce the measured size, spatial pattern and period dependence? | ad hoc; unverified judgement (a matter of logic) | Fig. 5 |

## Part B: Reference triage

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 29 (Lu 2024) | FQAHE periods, D range | intro, pp. 5, 6 | matches | none found | high |
| 33 (Lu 2025) | FQAHE in R4G, D range | intro, pp. 5, 6 | matches | none found | high |
| 34 (Xie 2025) | FQAHE in RHG, periods | intro, p. 5 | matches | none found | high |
| 54 (Nashabeh, Ochoa) | theoretical basis for band renormalization | p. 8 | mismatch: identifier printed as "arXiv:12605.16218", which is not a valid arXiv identifier; the work is arXiv:2605.16218 | none found | high |
| 47 (Woods 2014) | relaxation negligible at large angle | p. 8 | matches | none found | high |
| 44 (Jung 2014) | size of moiré potential | p. 5 | matches | none found | high |
| 48 (Jung 2015) | size of moiré potential | pp. 3, 5 | matches | none found | high |
| 53 (Seewald 2025) | size of moiré potential | p. 5 | matches | none found | high |
| 16 (Kerelsky 2021) | pristine R4G spectra; layer-polarized STS | p. 4 | matches | correction (doi:10.1073/pnas.2102335118) | high |
| 12 (Zhang 2025) | pristine R4G/R5G spectra | p. 4 | matches | none found | medium |
| 11 (Liu 2023) | RG correlated phases (background in the paper) | intro | matches | correction (doi:10.1038/s41565-024-01604-6) | medium (brought in by this review for the D = 0 gap) |
| 10, 39–43 | correlated states; theory of FQAHE | intro | 10, 39–43 match | none found | low |
| 1–4, 6 | flat-band background | intro | match | none found | low |

Background, not checked (no identifier in the list): 5, 7–9, 13–15, 17–28, 30–32, 35–38, 45, 46, 49–52. Refs 55–64 are cited only in the supplement, which was not supplied.

Incomplete citations: ref. 54's identifier (above). No "[ref]" placeholders.

Relevant work not cited (each verified in Phase 4 or 7):
- Li et al., arXiv:2505.01767: transport in R4G/R5G on hBN with controlled twist angle and orientation; a reader would expect it for the period dependence of the Chern states.
- Huo et al., arXiv:2510.15309: twist-angle dependence of Chern states in R6G/hBN.
- Uzan et al., arXiv:2507.20647: hBN orientation controls the moiré strength.
