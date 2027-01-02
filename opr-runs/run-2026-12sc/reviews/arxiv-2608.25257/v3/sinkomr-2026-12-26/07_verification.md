# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

`verify_citations.py`: 20 of 20 records match (C-016: first author and year agree; the reference text gives a shortened title). Quotations of the 15 sources with a downloaded text were matched mechanically against it, all found. The abstracts of C-004, C-008, C-010, C-011 and C-015 were re-opened from their OpenAlex records and support the statements attached to them. No source was found in error.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017, C-018, C-019, C-020 (20 sources).

Not in the citations table: background references of the paper that the review names only as checked records (Refs. 1, 2, 5-9, 16, 17, 20, 25-28). No finding rests on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| 05 Topic 4, I-1: M∥B = ħIc/e | 1-3 µeV for 0.25-0.8 nA | 1.03-3.29 µeV | ħ × 1 nA / e = 4.11 µeV | yes |
| 05 Topic 4 table: zero-bias slope, γ | 0.52, 0.89, 0.11, ... | same | independent solution of the Fokker-Planck equation in Fourier space | yes |
| 05 Topic 4 table: largest slope, i ≤ 2.5 | 0.99-1.34 | 1.01-1.38 (seven entries differ by 0.02-0.04) | same solution | corrected; "about 1.3" holds for Ic ≤ 0.8 nA |
| I-1, E-02: MR bound at 700 mK, 1 mT | ≤ 1.4 % | 1.44 % (Ic = 2.5 nA); 2.5 % (3.3 nA); 5.6 % (5 nA) | γ = 4.11 Ic / 60.3; 1 - slope | yes; dependence on slope and on Rdw/R0 added |
| B-06, I-2: threshold at B∥ = 0 | +0.20/-0.15, +0.29/-0.20 nA | +0.21/-0.15, +0.29/-0.21 nA | column maxima of 300 dpi crops of Fig. 2c, 2e, calibrated on tick marks | yes |
| B-06: threshold at 0.1 mT | 0.31-0.47 nA | 0.34-0.56 nA | same | corrected |
| B-06, I-2: residual fraction | 40-60 % | about 40-65 % | 0.15/0.39 to 0.29/0.44 | corrected |
| B-06, C-06: average slopes 0-0.1 mT | 1.6-2.7 nA/mT | about 1.5-3.3 nA/mT | differences of the above | corrected |
| C-02: threshold expected at -0.5 mT | about 1.3 nA | 1.25 nA | 2.5 × 0.5; ED Fig. 4 branches reach about 1.2 nA at 0.5 mT | yes |
| C-02: width ratio in Fig. 2a | 6 against about 1.8; 0.9-5.4 mT | 9.6/1.6 = 6; 0.9/0.5 = 1.8; √2 × 1.6/2.5 = 0.91, √2 × 9.6/2.5 = 5.43 | | yes |
| B-08 | kBT 0.86, 2.2, 60 µeV; eV 5.6 µeV | 0.862, 2.15, 60.3; 5.6 | kB T; 1.4 nA × 4 kΩ | yes |
| C-06 | N∥ 173, 2.4 nA/mT | 173, 2.44 | aM = 10.93 nm; 3/103.4 × 50 aM²; N eµB/ħ | yes |

## 3. Quotations

All 31 claim texts were run through `build_claims.py`: 22 exact, 4 matched as words only (B-01, B-04, B-07, D-03), 5 not found (B-06, C-05, D-05, E-03, E-04). The five were compared by hand with the paper's text and are verbatim; they fail the match because of figure text at a page break, an elision, hyphenation or "kB T" spacing.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The only change of verdict (B-02) was made in both its block and the synthesis table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The domain flip changes the domain pattern, so Fig. 1's Hall data do not describe the Fig. 3d state; the paper's picture needs only one valley-polarized domain | partly, in Alternatives | verdict lowered (Contradicted to Partially Supported), severity lowered (Major to Minor) | p. 5-6: the half-metal fills ν = 2 to 4 and "Only one of the two domains need be valley-polarized". Rxy was not measured in the Fig. 3d state, so a counterexample is not established; the mechanism and the Abstract require broken isospin degeneracy, not a Hall signal at that gate setting, and nothing depends on B-02 |
| B-06 | The claim has a floor of 10 neV, p. 5 admits a residual in Fig. 2 and offers an origin, and a residual B∥y offset could produce one | no | answered with evidence; kept Major | — (the floor, about 0.09 mT, lies where the threshold is still about twice its zero value; Fig. 2d puts the minimum at the plane's centre; p. 4 still states proportionality) |
| C-02 | -0.5 mT could be flat because Ic is beyond 2 nA; several walls and residual anisotropy explain the rest | partly | answered with evidence (ED Fig. 4 window); kept Major. The Eq. 13 step objection was dropped as wrong | — |
| C-03 | The paper says only "consistent with" and itself proposes the Shapiro test | partly | none; kept Major, since the departures from the model are not stated by the paper | — |
| C-04 | "We argue"; the classical collective coordinate may give way to inelastic tunnelling for short walls (p. 6) | yes for the first; tunnelling added under E-02 | none; kept Major, as the alternative model is not worked out | — |
| E-02 | A steeper dIc/dB∥ or a temperature-dependent Rdw would raise the MR bound at 700 mK | no | answered with evidence (slope needed stated); kept Major | — |
| E-03 | The probe is offered as a result of the whole study | yes | p. 6 "Once confirmed" added; kept Major | — |

The thermal objection (I-1) was also tested against an in-plane anisotropy K⊥ (Eq. 5): a sin² term gives a barrier no larger per unit threshold current, so it does not rescue a sharp threshold.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Said Fig. 2b peaks fall back to background with no Rdw step; the B∥ = 0 trace is about 1 kΩ above the -0.5 mT trace | Objection removed; step noted; peaks at B∥ = 0 (where Eq. 11 gives no threshold) used instead | 03 group C, 05, 06 | C-02, C-07 | no |
| 2 | B-02 judged Contradicted on a state without Hall data | Partially Supported, Minor; main problem I-4 moved to minor points | 03 group B, 06 | B-02 | yes |
| 3 | Threshold values, fraction and slopes read from Fig. 2c, 2e | Updated as in section 2 | 00, 03 groups B and C, 06 | B-06, C-06 | no |
| 4 | Thermal table maxima slightly low; MR bound stated without its limits | Values updated; slope and Rdw conditions added | 03 group E, 05, 06 | E-02 | no |
| 5 | Sources section listed Ref. 20 (not opened) among those that support their use | Removed; Ref. 12 added | 06 | references | no |
| 6 | Refs. 6 and 8 reported as not checked | Records found; Author Correction on Ref. 6 noted | 01, 06 | references | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those in the citations table. Abstract only: C-004, C-008, C-010, C-011, C-015.
