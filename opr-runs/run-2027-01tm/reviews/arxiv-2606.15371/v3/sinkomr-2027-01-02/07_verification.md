# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none could not be opened. Quotations in `citations.json` were matched mechanically against the downloaded arXiv texts (10 of 10 found). The statements attached to C-001 to C-004, which carry the Contradicted verdicts, were re-read in those texts. The record lookup gave 9 matches and 1 mismatch (C-006: preprint year 2023 against journal year 2024). Crossref gave the journal record (Opt. Express 32, 15946, 2024, doi:10.1364/OE.516736), and the identifier was updated; the lookup then gave 10 matches.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-010 (10 sources).

SM ref [8] (Dohms et al.) is named in the limits of the review as not opened. No statement of the review rests on it, so it has no entry in the citations table.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, Fig. 3b readings | 0.47, 0.44, 0.41, 0.35, 0.05, 0.045 | 0.469, 0.438, 0.406, 0.348, 0.052, 0.045 | crop at 400 dpi | yes |
| C-05, Fig. S4 transport | 0.43, 0.35, 0.25, 0.145, 0.095, 0.057 | 0.43, 0.35, 0.25, 0.145, 0.095, 0.057; Fig. S4(b) at zero field about 0.42, 0.35, 0.25, 0.15 | sigma_xx(0)/ratio, e.g. 0.865/5.95 = 0.145; direct reading of panel (b) at 1200 dpi | yes |
| C-05 ratios | 1.1, 1.25, 1.6, 2.4 | 1.09, 1.25, 1.62, 2.40 | 0.469/0.43, 0.438/0.35, 0.406/0.25, 0.348/0.145 | yes |
| C-01, Eq. 2 factors | 2.806, 3.527; 0.483, 0.474 | 2.806, 3.527; 0.483, 0.474 | 1 + 3.5 cos(theta)/cos(phi1), times eps0 c theta_F | yes |
| D-01, D-03, D-07 | 1.235 urad, -5.5 nrad, -0.54 urad, 12.3 urad | same | transfer-matrix code rerun; boundary conditions and s, p sign conventions checked by hand | yes |
| D-02, 3e-4 e^2/h | equals 10 nm signal | 3.0e-4 | 1.235 urad / 4.14 mrad per unit net conductance | yes, for a term rising linearly with f |
| D-02, D-04 Drude test | values at 1 THz: 3.8, 19.9 urad | slopes 3.8, 8.9 urad/THz (net 0.01); 1.49, 2.0 (net 0.001) | fit over 0.2-2 THz; the paper's observable is the slope | no: replaced by slopes |
| SM constant imaginary offset | paper: -8.3 urad | 8.28 urad (opposite sign convention), slope unchanged to 0.03% | same code; independent check of it | yes |
| D-05 | 0.164 and 1.64 urad | same | xi/eta = 0.01 | yes |
| B-03 | 0.24%, 6.4% | 0.24%, 6.4% | Eq. 12 over random and corner angles | yes |
| E-01 | 0.997, 0.971, 0.251 | same | same code with sigma_L | yes |

## 3. Quotations

All 28 claim texts were matched by script: 22 exact, 1 as words only (D-05), 5 not found (A-01, B-02, C-01, D-02, E-04). The five were checked by hand against the extracted text; they differ only by line-break hyphenation or symbols. Two locations of outside-source use were wrong (supplement page numbers in `ref_S6.md`, `ref_S7.md` and the triage) and were corrected.

## 4. Consistency

`claims.json` was rebuilt from the scrutiny blocks after the changes. No other difference in verdict, severity or confidence was found between blocks, synthesis table and `claims.json`. Phase 0 lists the prior-work statements (A-02, A-03) among headline claims while the registry marks them not headline; the blocks give the reason, and the registry is followed. For both, a narrower statement holds, so neither would be Critical under the headline rule.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | The THz spot covers mm, the Hall bar about 100 um, and the photograph shows inhomogeneity (SM p.7) | partly | answered with evidence: direct Fig. S4(b) readings and 1 T values added; severity stays Major, since no values are compared and no explanation is tested | — |
| D-02 | SM p.11: constant offsets leave the slope unchanged; a frequency-dependent term is already acknowledged. p.2: below the gap no interband response. Fig. S9: net dc Hall below 1e-3 e^2/h | no | answered with evidence: caveat acknowledged, slope recomputed, S9 level tested (21-62% bias). Major stays: abstract and conclusion state the result without the caveat | — |
| D-04 | Same as D-02; Eq. 57 is meant for static asymmetry | no | answered with evidence; Major stays, since the p.4 statement carries no condition | — |
| E-03 | The claim is hedged ("with further improvements"); the supplement asks for other errors to be controlled and plans delay calibration (SM p.14) | no | block corrected on delay calibration; Major stays, since the condition on a dispersive residual is not among the improvements named | — |
| A-02 | p.1-2 narrows it: no method probes the 4D QHE coefficient; earlier proposals give Hall conductivity only | partly | answered with evidence: [C-001] treats unequal surfaces in thick films; Major stays | — |
| A-04 | The finite-thickness, thin-film slope is new | yes | none | — |
| A-03 | p.2 states the difference that matters: earlier studies extracted the Hall conductivity | no | severity lowered, Major to Minor (verdict unchanged) | p.2, "the physical quantity theoretically proposed or experimentally extracted in those previous studies is the Hall conductivity". Rewording the abstract sentence to this leaves every result standing; priority is judged under A-02 and A-04 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review did not report that the supplement tests constant imaginary offsets and names a frequency-dependent Hall residual | added to blocks, methods and synthesis | group_D, group_E, 05, 06 | D-02, D-04, E-03 | no |
| 2 | Drude test compared values at 1 THz, not the slope the paper uses; the 100 fs figure overstated the effect | slopes reported; appendix code replaced and rerun | group_D, 05, 06 | D-02, D-04 | no |
| 3 | A-03 rated Major | Minor | group_A, 06, claims.json | A-03 | no (severity only) |
| 4 | Channel delay treated as unaddressed; a 70 fs delay does not match the low end of the band | both stated | group_C, group_E, 06 | C-07, E-03 | no |
| 5 | Supplement page numbers; C-006 identifier | corrected | 04, 01, citations.json | none | no |
| 6 | Verification line said partial although every source used is confirmed | all | 06, run.json | none | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Sources were read as arXiv versions, and only the relevant passages.
