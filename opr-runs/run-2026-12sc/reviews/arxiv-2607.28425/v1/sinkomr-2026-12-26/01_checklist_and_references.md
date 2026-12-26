# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: (i) low-temperature four-terminal dc/ac transport (superconducting signatures); (ii) identification of anomalous-metal resistance saturation; (iii) BKT analysis. Ad hoc items were written for all three.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and any analysis code available in a stated, usable place? | C-AVAILABILITY | p. 10 |
| P-2 | Are values the same in abstract, text, figures, captions and methods, for the same samples? | C-CONSISTENCY 1 | Tc, critical fields, ratios |
| P-3 | Can quoted derived numbers (ξ, kF, ℓmf, BP ratios) be recomputed? | C-CONSISTENCY 2 | pp. 5, 8 |
| P-4 | Do the figures show what the text says (sharp boundary, saturation, factor of four)? | C-CONSISTENCY 3 | Figs. 1-4, ED |
| P-5 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | ED1, ED6 (ED6a,d are stated as reproduced from Fig. 3) |
| P-6 | Is there a control in which saturation should be absent? Is each extrinsic alternative tested by a measurement? | C-CONTROLS 1, 3 | pp. 7-8 |
| P-7 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all |
| P-8 | Are abstract and discussion statements no stronger than the results? | C-EVIDENCE 3 | abstract, pp. 5-7 |
| P-9 | Do quoted values lie beyond established limits (Pauli limit) and is that accounted for? | C-EVIDENCE 4 | p. 7 |
| P-10 | Is each processing step (integration of I-V, ρ = R W/L, field offsets, threshold definitions) described? | C-PROCESSING 1 | Methods |
| P-11 | Do reported quantities carry uncertainties and calibrations (temperature, field, capacitance)? | C-UNCERTAINTY 1-3 | Methods |
| P-12 | How many devices and contact pairs support each result, and how were the shown gate points chosen? | C-STATISTICS 1, 3 | Figs. 1-4, ED |
| P-13 | Is saturation shown to survive filtering of external radiation, or an equivalent electron-temperature test? Is the filtering described? | ad hoc; benchmark Tamir et al., Sci. Adv. 5, eaau3826 (2019) | Methods p. 7 |
| P-14 | Is saturation shown as T-independence over a stated range at each gate point called anomalous metal, with linear-response excitation demonstrated by data? | ad hoc; benchmark Kapitulnik, Kivelson and Spivak, Rev. Mod. Phys. 91, 011002 (2019), Sec. II.G | Figs. 1b, 2e,g,i, 3; p. 7 |
| P-15 | Does the BKT identification show more than α crossing 3 (jump from 1 to 3, R(T) form, noise floor)? | ad hoc; unverified judgement (Halperin and Nelson 1979 could not be opened) | ED6 |

No core card was dropped. Blinding and randomisation (C-CONTROLS 2) and significance testing (C-STATISTICS 2, 4) do not apply to these transport maps.

## Part B: Reference triage

Record checks were run with `verify_citations.py` for the references listed; records match except as noted.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 8 Kapitulnik, Kivelson, Spivak (RMP 2019) | theoretical basis and definition of the anomalous metal | abstract, pp. 1, 5-7 | matches | high |
| 45 Tamir et al. (Sci. Adv. 2019) | the extrinsic-noise alternative that the paper argues against | pp. 1, 8 | matches | high |
| 6 Kumar et al. (arXiv:2507.18598) | fabrication; surface localisation of carriers; half-metal consistency | pp. 3, 7 | matches | medium |
| 20 Kumar et al. (arXiv:2511.16578) | spin-triplet, Pauli violation | pp. 3, 9 | matches | medium |
| 51 Spivak, Oreto, Kivelson (PRB 2008) | suppression of quantum phase fluctuations for R << RQ | p. 6 | matches | medium |
| 52 Benyamini et al. (Nat. Phys. 2019) | vortex picture of dissipation at zero field | p. 7 | matches | medium |
| 47 Aslamazov, Larkin (1968) | size of fluctuation conductivity | p. 6 | record spells the first author "Aslamasov" (transliteration) | low |

Background, low priority; records checked and matching: 2, 5, 7, 9, 21, 22, 23, 46, 49, 50, 55, 56. Not checked (background list without identifiers in the paper): 1, 3, 4, 10-19, 24-44, 48, 53, 54.

Incomplete or placeholder citations: none found. Uncited work: none named.
