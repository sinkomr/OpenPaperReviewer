# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run in this phase; sources checked in the copies downloaded in this run)

## 1. Sources

All sixteen records matched (`verify_citations.py`). All sixteen recorded quotations were found mechanically in the downloaded copy read. No source was found nonexistent or misattributed. The errors below are in how the review described a source.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Rusydi et al. 2006 (preprint) | full_text | error | other: a model assumption (no c-polarized rung orbital) presented as a finding | wording patched in B-04, B-10, B-11, F-05, F-11, synthesis |
| C-009 | Padma et al. 2025 (preprint of Ref. [34]) | full_text | error | other: review omitted that the Fig. 3(c) energies look roughly symmetric about 0.15, and how the energy calibrations differ | F-08 redone |
| C-015 | Peets et al. 2009 | full_text | error | other: review left out that the source supports the paper's statement on the Zhang-Rice model | F-02 redone |

Valid: C-001, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012, C-013, C-014, C-016 (13 sources). C-001 gained a caveat: its leg assignment assumes only σ orbitals contribute to E∥c.

Published versions were not opened where the citations table says so.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05 | 0.66 of peak above baseline at 528.4 eV | 0.66 | (0.0879 − 0.0662)/(0.0991 − 0.0662), pixels of a 600 dpi render | yes |
| B-05 | half height near 528.25 eV | 528.33 eV | half level 0.0827; curve is 0.0811 at 528.30 and 0.0833 at 528.34 | no, corrected |
| B-05 (added) | 0.45 at 528.3 eV | 0.45 | (0.0811 − 0.0662)/0.0329 | yes |
| D-07 | l² = 0.48, n² = 0.52; 2.74 Å | same | 1.91²/(1.91² + 1.97²) = 0.485; √(1.91² + 1.97²) = 2.744 | yes |
| F-08 (added) | 528.45 eV is 0.56 eV above the source's chain peak | 0.56 | 528.45 − 527.89 | yes |
| C-02 | ratios 0.44, 0.75, 0.8, 0.93 at 130 K | 0.44, 0.75, 0.81, 0.93 | 0.0045/0.0103; 0.0041/0.0055; 0.0017/0.0021; 0.0054/0.0058 (amplitudes as listed in Phase 0, not re-read) | yes |
| B-09 | 104° and 52°; factor 0.58 | 103.8°, 51.8°; 0.585 | θ = asin(23.46 × 0.524/4π) = 77.8°; tilt 26.0°; (cos 14° cos 38°)² | yes |
| B-14 | θ ≈ 34°, incidence 7.5° or 60° | 33.6°; 7.6°, 59.6° | asin(13.27 × 0.524/4π) ∓ 26.0° | yes |
| A-02 | about 290 c_L along c, 70 b along b | 289, 71 | ξ = 2/ΔQ with 0.0011 × 1.598 and 0.0045 × 0.4706 Å⁻¹ | yes (widths not re-read) |
| A-03, A-06 | L_c = 0.1002; misfit at L_L = 0.43 | same | 0.1435 × 2.744/3.932; 3.932/2.744 − 1 | yes |

## 3. Quotations

All 60 claim texts were matched against the paper's text by `build_claims.py`: 52 exact, 4 as words only (B-06, D-07, E-06, F-03), 4 not found (A-02, B-07, C-01, F-08). The eight were compared by hand with the layout text and are the paper's wording; the mismatches come from page breaks, hyphenation and symbols. No correction needed.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The script reported no problems. The synthesis table was compared with it by program after the corrections. Three "Blocked by" lines named a dependency although the claim fails for its own reasons (B-06, D-08, E-04); they were removed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The difference curve isolates a c-polarized feature away from both prepeaks, and only rung p_c lies outside the σ network | yes, I-1: polarization selects a direction, not a site | none | — |
| A-05 | E∥a shows chain resonance and E∥c a ladder shoulder | yes: ladder part rests on the fit | none | — |
| B-05 | The resonance is still well below the XAS maximum; at the figure's 528.3 eV guide line the absorption is under half | no | severity lowered to Minor; verdict kept | p. 8, Fig. 2a (guide line and difference maximum at 528.3 eV): the displacement, which B-06 and F-10 use, stands |
| B-06 | The displacement itself is evidence | yes: other causes of a shift | blocked-by removed | — |
| B-07 | A minority state can hide under the chain peak | partly | answered: Ref. [37] allows it but expects it to be small; conflict with p. 9 remains | — |
| B-10 | Three sites, two already assigned | yes; wording on C-002 fixed | none | — |
| B-11 | Ref. [37] assumed σ orbitals, so its leg holes could be rung p_c | no | answered in block and I-2: the paper itself adopts the leg assignment (p. 7) and fits a 529.5 eV component | — |
| B-15 | The SI holds the detailed analysis | yes: the claim is about what Fig. 2a shows | none | — |
| C-02 | Different temperature dependence implies different origin | yes: partly granted | none | — |
| D-01, D-10 | The SI holds the phonon model | yes: no control or calculation in any case is stated | none | — |
| D-02 | Stated only as an expectation, with a geometric argument | yes; the conclusions then rely on it | none | — |
| D-03 | Red lines mark the diagonal bands; vertical bands are clear | yes | none | — |
| D-05 | The satellite geometry includes O(2) pairs | no | answered in block | — |
| D-06, D-11 | Vectors match; simulation reproduces the stripes | yes | none | — |
| D-07 | A σ hole belongs to a Cu–O hybrid and acts on that bond | yes: overlap along the diagonal is equal by geometry | none | — |
| D-08 | Local orbital character is more robust than long-range order (p. 13) | yes | blocked-by removed; severity kept | — |
| E-04 | The sentence is conditional | no | answered in block; blocked-by removed | — |
| E-05 | The published version of Ref. [12] may report the splitting | yes: figure shows no resolved pair; published version not opened | none | — |
| E-06, E-07, E-09 | The model is called a heuristic illustration (p. 14) | yes: the conclusions count it as a third line of evidence | none | — |
| E-08 (was Major) | The supercell model and fit are in the SI | no | verdict changed to Cannot Evaluate, severity Minor | p. 15, "see SI for the supercell model and fit": the magnetic conclusion is judged by E-07 and E-09 and does not turn on this claim |
| E-10 | The orbital picture is conditional and the model heuristic | yes: the abstract states it without the condition | none | — |
| F-05, F-06, F-13 | Three independent probes agree | yes: none tests the orbital | none | — |
| F-08 | The source's mode energies are centred nearer 0.14 than 0.2, and the paper says "close to" and discloses the different attribution | no | verdict lowered to Partially Supported; severity kept Major | p. 16: hedged wording and disclosure of the source's attribution; the corroboration still has to be withdrawn or weakened |
| F-10 | A three-band model has no π orbital, so no such resonance | yes: the profile was not calculated | none | — |
| F-11 | Predominance of rung holes leaves no σ singlet | yes: B-11 | none | — |

F-02 (Minor) was also lowered, to Partially Supported: p. 4 goes on to say the point sparked "considerable debate", and Ref. [17] supports the conflict.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "A cited source reaches the opposite conclusion" ignored the co-cited Ref. [17], which supports the paper | F-02 rewritten | group_F, ref_10, ref_17, synthesis, citations | F-02 | Contradicted → Partially Supported |
| 2 | F-08 judged without the source's plotted energies; calibration point undeveloped | F-08 and I-7 rewritten | group_F, ref_34, synthesis, citations | F-08 | Contradicted → Partially Supported (High → Medium) |
| 3 | B-05 rated Major although no conclusion depends on "below half" | Minor; moved to section 4 | group_B, synthesis | B-05, B-06 | severity only |
| 4 | Half-height energy wrong (528.25 eV) | 528.33 eV; value at 528.3 eV added | group_B, synthesis | B-05 | no |
| 5 | E-08 evidence is in the missing SI | Cannot Evaluate, Minor, Low | group_E, methods, synthesis | E-08 | Unsupported → Cannot Evaluate |
| 6 | Published XAS analyses cited against rung p_c without saying they assume σ orbitals | caveat added; reply answered | group_B, group_F, methods, ref_37, synthesis, citations | B-04, B-10, B-11, F-05, F-11 | no |
| 7 | Blocked-by overstated | removed | group_B, group_D, group_E | B-06, D-08, E-04 | no |
| 8 | Replies open to the authors not addressed | added | group_B, group_D, group_E | B-07, B-11, D-05, E-04 | no |
| 9 | Group E and F verdict counts, methods close-out | updated | group_E, group_F, methods | — | — |

Final sweep: after corrections, a search of the phase files found no remaining statement of the old F-02 or F-08 findings.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review relies on. Paper references [1], [14]–[16], [36], [40], [41] and [47] were not read; no finding rests on their content, and F-03 and F-09 are Cannot Evaluate for that reason. Published versions of the sources read as preprints, including Refs. [12] and [34], were not opened.
