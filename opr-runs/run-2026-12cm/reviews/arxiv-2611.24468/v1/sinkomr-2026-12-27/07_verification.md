# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Dil, Electron. Struct. 1, 023001 (2019) | full_text (arXiv v1) | error | unsupported | patched in synthesis I-1 and D-05: the ± normal result is for a topological surface state, not spin polarization in general |
| C-008 | Riley et al., Nat. Phys. 10, 835 (2014) | full_text (arXiv v1) | error | unsupported | dropped from C-04 (the source reports σz suppressed along Γ̄–M̄); kept for Γ̄–K̄ uses |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-009 (7 sources).

All 9 records matched in the DOI lookup (`verify_citations.py`). For C-001, C-002, C-005, C-008 and C-009 the statements used for Major and Critical findings were re-read in the downloaded text; C-004's quotation was matched in the downloaded XML; C-007's abstract was re-read through OpenAlex; C-003's quotation was matched in its text. The text of the publisher correction to Di Sante et al. was not retrieved; no new attempt was made in this phase.

## 2. Numbers

Spectra were re-digitized from the embedded Fig. 4c image and maps from the embedded Fig. 4b image with a separate script. Heights are in pixels above each curve pair's level above EF.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-4, D-02: Fig. 4c at -1.2 eV | +7 %, -6.5 % | +6.7 %, -6.8 % | (190-166)/356; (150-172)/322 | yes |
| I-4, D-02: Fig. 4b, Γ̄ column | +53 %, -65 % | +52 %, -67 % | colour against the ±70 % bar | yes |
| I-4, D-02: ratio | eight or more (8-10) | 7.6 and 10 | 53/7; 65/6.5 | wording corrected to "about 8 to 10" |
| I-4, D-02: Sherman needed | 0.11-0.13 | 0.10-0.13 | 6.5/65; 7/53 | corrected |
| I-4, D-02: 4c with S = 0.5 | about 14 % | 13-14 % | 6.5/0.5; 7/0.5 | corrected |
| I-4, D-02: background needed (added) | 85-90 % of counts | 87 %, 90 % | subtract b so that 24/(356-2b) = 0.52 gives b = 155 of 178; 22/(322-2b) = 0.67 gives b = 145 of 161 | new |
| I-2, E-02: helicity-even part at -1.2 eV | 0 ± 2 % | 0.0 % (+0.5 % at -1.15 eV) | (6.7-6.8)/2; (6.6-5.5)/2 | yes |
| I-3, C-04: M̄ from a = 6.878 Å | 0.527 Å⁻¹ | 0.527 Å⁻¹ | 2π/(√3 × 6.878); source gives a = 6.878(6) Å | yes |
| B-01: K̄ and zone excess | 0.609 Å⁻¹; 10-14 % | 0.609; 10-14 % | 4π/(3a); 0.60/0.527 = 1.14, 0.67/0.609 = 1.10, 0.69/0.609 = 1.13 | yes |
| I-3, C-04: momentum gap | about 0.07 Å⁻¹ | 0.073 Å⁻¹ | 0.60-0.527 | yes |
| B-04: kz range | 4.1-5.2 Å⁻¹, about two periods | 4.1-5.2; 2.2 periods | 0.512·√(hν-4.5+14); ÷ 2π/12.506 | yes |

C-03's Γ̄ asymmetry (+5 to +7 %) and the sign of the excess at M̄ were checked by eye and rough pixel reading on Fig. 3d,e and are consistent. The Brillouin-zone hexagon was re-read on Fig. 2a,b (vertical edges ±0.60 Å⁻¹, K̄ 0.67-0.69 Å⁻¹).

## 3. Quotations

All 27 claim texts were matched by script: 24 exact, 1 as words only, 2 not found. The three were checked by hand and are verbatim: C-01 and E-01 are broken by line-end hyphenation, C-05 by a page number. Locations of the headline and Major claims agree with the text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. No verdict, severity or confidence differed from the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-05 | The wording is only "consistent with", the paper says it is not a direct determination (p. 12), and it follows Di Sante et al. in a mirror-plane geometry | yes, in I-1 | none; Critical kept, because the abstract and title go on to claim topological signatures and no spin Berry curvature is calculated | — |
| D-06, E-03 | "Suggestive" is hedged and Berry curvature is calculated in the same energy range | yes, in I-1 | none | — |
| E-02 | Spin-polarized states and a dichroic signal are both seen in one ferromagnet | yes, in I-2 | none | — |
| C-03, C-05 | Mirror symmetry forbids σz at Γ̄ without magnetism, and a second TRIM shows a large signal | yes, in I-3 (alignment, no reversal, no errors) | none | — |
| C-04 | The light is in a Γ̄–M̄ mirror plane (p. 9), so along a cut in that plane σz is forbidden at any momentum without magnetism | no | answered in C-04 and I-3; Major kept, because p. 9 does not say the cut lies in that plane and the controls are missing | — |
| C-07 | Opposite behaviour near K̄ and M̄ matches the prediction | yes, in I-3 | none | — |
| D-02 | The text claims a reversal, not a size; Fig. 4c shows it; Fig. 4b may be Sherman-corrected or background-subtracted | partly | answered in D-02 and I-4; Major kept: it is a headline claim that stands only in a narrower form, since "pronounced" rests on a scale the paper does not account for | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Dil's surface-state result was stated as general | restated with its system and conditions | 06_synthesis, group_D, citations | D-05 | no |
| 2 | Riley et al. cited for nonmagnetic σz at a point on Γ̄–M̄ | removed from C-04 | group_C, citations | C-04 | no |
| 3 | The mirror-plane reply on the M̄ momentum was not addressed | added | group_C, 06_synthesis | C-04, C-05 | no |
| 4 | Ratio, Sherman range and S = 0.5 figure slightly off | 8 to 10; 0.10-0.13; 13-14 % | 06_synthesis, group_D | D-02 | no |
| 5 | Background subtraction not considered; text states no size | added | 06_synthesis, group_D | D-02 | no |
| 6 | Fig. 3c description omitted that the k = 0 column agrees with the EDC | added | group_C | C-03 | no |
| 7 | "No band identified" overlooked the text's naming of the states | "no calculated band" | 06_synthesis, group_D | D-05, D-06 | no |
| 8 | Verification line said partial; list of preprint-read sources incomplete | set to all; list completed | 06_synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-006 or C-008 for the statement marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-007 was read as an abstract, and the correction to ref. [16] was not retrieved; see Appendix C of the synthesis.
