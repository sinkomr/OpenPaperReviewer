# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, the paper and the downloaded sources, not the reasoning that produced them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Shao et al. 2022 | full_text | error | other (the review's reading of it) | statement about the 29 V result dropped; source kept, status corrected |
| C-005 | Kato and Tanaka 2005 | abstract | could not open (no conductivity values in abstract) | — | marked unverified |
| C-008 | Čiplys and Rimeika 1998 | abstract | could not open (no value in abstract) | — | marked unverified |
| C-011 | Weinreich et al. 1959 | abstract | could not open (relation not in abstract) | — | marked unverified; C-08 block says so |
| C-013 | Wixforth et al. 1989 | abstract | could not open (equations not in abstract) | — | marked unverified; A-01 rests on C-001 |

Valid: C-001, C-003, C-004, C-006, C-007, C-009, C-010, C-012 (8 sources). Quotations for C-001 to C-004 were matched in the downloaded full texts; abstracts were re-read from OpenAlex. Some are confirmed only for part of what the paper cites them for (see each note in `citations.json`).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03, Fig. 4C phase difference | 1.2 π (paper's value, accepted by the review) | +0.82 π mod 2π | pixel positions of both traces on a 600 dpi render, circular mean over 301-314 MHz | no, corrected |
| E-03, Fig. 5D 41 % over 0-1 mm | -23 to -24.3 dB at 1.0 mm | -23.0 to -23.9 dB | 600 dpi crop | corrected |
| E-03, null positions | 2.1 mm and 0.65 mm | 2.07 and 0.63 mm | same crop | yes |
| E-03 / Fig. S4 | 0.93e-3 and 1.22e-3 π/µm | same | 300 dpi render | yes |
| F-03 | 1 dB and 16 dB | about 0.3 π and 0.7 π | Δφ = 2 arccos(10^(ΔS/20)), ideal two arms | decibel comparison overstated; corrected |
| E-04 | 19, 22, 36 ns | 19.4, 21.7, 35.6 ns | L(1/v_c - 1/v_a), values re-read | yes |
| A-04 | 4 to 25 times below band | about 25 times at each thickness | 8e-9/3.3e-10 = 24; 5e-8/2e-9 = 25 | corrected |
| C-05 | 1.8 dB | 1.8 dB | -21.2 against -23.0 dB, Fig. 2C | yes |
| C-03 | 0.56 π, 1.91 rad | same | 1.77 rad/π; 2π·305e6·150e-6/3979·0.0265 | yes |
| C-06 | 0.003 dB | 0.0032 dB | -10 log10(1 - 0.027²) | yes |
| D-04 | 0.05 dB (summary said 0.1) | 0.047 dB | 1.34e-4 dB/µm × 0.44 × 790 µm | summary corrected |

## 3. Quotations

All 37 claim texts were matched against `paper_raw.txt` with `build_claims.py`: 35 exact. A-02 (symbol layout) and B-06 (word split across pages 5 and 6) were checked by hand against the layout text and are verbatim. Other quotations within the blocks were not all checked.

## 4. Consistency

`claims.json` was built from the registry and blocks; `build_claims.py` reports no problems. The synthesis Appendix B had listed C-005, C-008, C-011 and C-013 as confirmed although their reference files record them as not accessible for the statement used; now unverified.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | The phase is wrapped and read as 1.2 π, the group delay of 1.7 ns (Fig. 4 caption) matches it, and the 52 % interferometer gives a similar rate; the 41 % interferometer had a badly switched first row. | partly | answered with evidence; verdict changed from Partially Supported to Contradicted; severity kept Major | — |

Reasons. The wrapped phase of Fig. 4C gives +0.82 π or -1.18 π; only the second is near 1.2 π, and it has the sign opposite to Fig. 2C, Eq. (2) and Fig. S4. The measured phase difference is too flat for the 1.7 ns to select a branch. A swapped legend would rescue the value, so confidence stays Medium. Severity re-rated: the value is the main quantitative result of the guided-wave modulator and must be changed by about a third, and the 41 % interferometer data remain unexplained; pure phase modulation and interferometer programming survive, so it is Major, not Critical and not a mere caveat.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Fig. 4C offset was taken from the caption, not read from the traces | 0.82 π with the expected sign; block, synthesis text and methods rewritten | 03/group_E, 05, 06, 00 | E-03 | yes: Partially Supported to Contradicted |
| 2 | A-04 judged Contradicted although the crystalline half holds and the claim concerns the source of the values; ratio "4 to 25" mixed film thicknesses | Partially Supported; about 25 times | 03/group_A, 06 | A-04 | yes: Contradicted to Partially Supported |
| 3 | F-03 compared decibels near a transmission maximum | restated as phase; Fig. S6 overlap noted | 03/group_F | F-03 | no |
| 4 | E-04 lacked the direct check from Fig. 4C; E-05 did not consider the plotted conductivities | added | 03/group_E | E-04, E-05 | no |
| 5 | "≥ 50 V" criticised using a push-pull figure that is not comparable | point removed; ref. 23 now "Supports" | 04/ref_23, 06 | none | no |
| 6 | Four sources marked confirmed that were not verified | unverified | 06, citations.json, 03/group_C | C-08 | no |
| 7 | D-04 summary value | 0.05 dB | 03/group_D | D-04 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (GST conductivity, B-05, which rests on the magnitude match in the paper's data), C-008 (coupling value, A-02, supported through C-001), C-011 (current relation, C-08 context only), C-013 (Eqs. 1-2, checked against C-001 instead). No Contradicted verdict or Critical severity rests on an unverified source.
