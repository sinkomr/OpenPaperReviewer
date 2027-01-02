# Verification log

Done in a fresh context: yes
Web access: yes (verify_citations.py record lookups; source texts read from the copies fetched in earlier phases of this run)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Chainani et al. 2025 [25] | none | could not open | none | stays unverified; G-03 stays Cannot Evaluate; E-08 confidence lowered |
| C-012 | Ślebarski and Deniszczyk 2022 [36] | metadata | could not open | none | stays unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-011 (10 sources). Their recorded quotations were matched mechanically in the source texts. C-001, C-003, C-006, C-007 and C-011 were also searched for the statements behind Major and Contradicted findings.

Record lookup: 11 matches, 1 entry without identifier (C-010). Titles flagged "not found in the reference text" are MathML markup in the Crossref title; they agree by eye. The lookup reports a correction notice on C-012; no verdict uses that source.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07 | A2−A1: Ag 0.20, 0.22; Cu 0.17, 0.12 eV | 0.203, 0.217; 0.169, 0.117 | Table IV positions | yes |
| E-08 | A3 fraction 11→12 % (Ag), 12.0→11.7 % (Cu); A3−A1 1.0 eV | 11.0→12.2; 12.0→11.7; 1.04 | 0.114/1.039, 0.123/1.008, 0.105/0.875, 0.100/0.858 | yes |
| F-07, F-06 | widths, 300→30 K | as stated; Cu Sb 3d A1 changes by +0.008 only | Tables III-VI | yes, wording of A1 corrected |
| F-02 | M +0.016, +0.009; shake-up −0.034, −0.035 | same | 0.758−0.742, 0.766−0.757, 0.085−0.119, 0.065−0.100 | yes |
| E-02 | B1-B3 1.09, 0.89 eV; DFT 0.46, 0.33; B3 share 5-9 % | 1.094, 0.892; Fig. 7(a) read again; 5-10 % | 0.059/1.177, 0.095/0.985 | share corrected |
| B-07 | 62-87 meV at 9 T; 12-23 T | 62, 87 meV; 11.9, 23.4 T | v_F(2eħB)^1/2; B = Δ²/(2eħv_F²), Δ = 100 meV | yes |
| B-05 | Δρ(250 K, B∥c) about 0.54 against 0.22 plotted | 0.54 | 0.0145 × 37.5 µΩ cm; Fig. 3(b′), 3(f) viewed | yes |
| B-08 | Ag/Cu ratio 11 → about 3 | 10.9 → 2.8 | 5.8/0.53; 1.5/0.53 at B/ρ0 = 2.4 | yes |
| A-01 | Sb2-Cu 2.63 Å | Table I prints 2.62 | rounding of relaxed or experimental input | within 0.01 Å |

Figure readings behind C-03 were checked again on Fig. 4(c)-(f) and did not hold as written (see section 6).

## 3. Quotations

All 44 claim texts were matched against the paper's text: 41 exactly. A-05, B-08 and G-01 were not matched because of line-break hyphenation ("Fermiliquid", "CDWreconstructed", "phononmediated"); each was compared by hand and is verbatim.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The changes below were carried into Appendix A. No other mismatch was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-08 | Opposite signs in the two compounds; HAXPES trend agrees; claim says "suggests" | partly | reply added; verdict and Critical kept; confidence High → Medium because the HAXPES report is unread | — |
| A-05 | The Abstract claims only "deviation"; Sec. IV A leaves the origin to further theory | yes | none | — |
| B-05 | Δρ is larger below the transitions, as Fig. 3(f) shows | yes | none | — |
| B-07 | Wang and Petrovic support a quantum limit through very small pockets | no | reply added and answered with the source: one of two proposals, LaAgSb2 only, no scale evaluated here; kept | — |
| B-08 | Larger MR and extra rise below T_CDW in the CDW compound | yes (Kohler-matched comparison) | none | — |
| C-03 | SOC "matches better"; Fig. 4(d) shows it | no: the review said 4(c) and 4(d) look alike, which is wrong | finding narrowed to LaCuSb2; verdict and Major kept (headline rule: SOC not shown for Cu) | — |
| C-04 | A large U is needed in both compounds | yes | none | — |
| D-01 | Only a "slight" decrement is claimed | yes | none | — |
| E-02 | Fig. 7(a) also predicts three lines | yes | none | — |
| E-03 | Sb 3d areas give about 1:1 in both compounds | partly | answered in the block | — |
| F-01 | 1:1 follows from site occupancy | yes | none | — |
| F-02 | M grows more in Ag; reading is hedged | partly | reply added; severity Major → Minor | Sec. IV C, p. 9-10 ("could be due to"); the reading is absent from the Abstract and Sec. V, so every conclusion stands without it |
| F-06 | Statement concerns the most intense peak | no | reply added; Partially Supported and Major kept, since the Abstract and Sec. V drop that limit | — |
| F-07 | Same; the text says the width "remains almost the same" | yes | none | — |

B-07, B-08, B-05 and C-04 were re-rated and kept Major: each is a stated conclusion of its section that must be withdrawn or weakened.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Figs. 4(c) and 4(d) were said to look alike, so no need for SOC for LaAgSb2 | 4(d) shows two d groups (A4, A5) and 4(c) one; SOC finding now limited to LaCuSb2 | group_C, 05_methods, 06_synthesis | C-03 | no |
| 2 | F-02 rated Major | Minor; I-4 now covers F-01 only, F-02 moved to minor points | group_F, 06_synthesis | F-02 | severity only |
| 3 | E-08 confidence High although part of the authors' support is unread | Medium | group_E, 06_synthesis | E-08 | no |
| 4 | B-07 omitted the small-pocket support in Wang and Petrovic | added | group_B, 06_synthesis, ref_29 | B-07 | no |
| 5 | Cu Sb 3d A1 width (+0.008 eV) called broadening; F-06 did not answer the "most intense peak" scope | reworded | group_F, 06_synthesis | F-06 | no |
| 6 | B3 share 5-9 %; garbled sentence in D-01; La 3d changes said to occur "equally"; "no finding rests" on [25]; DFT splitting not identified as Sb 4d | corrected | group_E, group_D, 06_synthesis | E-02, D-01, F-02, G-03 | no |
| 7 | Reading notes missing for statements attached to C-001, C-003, C-006 | notes added | citations.json | A-01, B-07 | no |

Final sweep: no source is marked as an error, so none remains in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 [25] (G-03, Cannot Evaluate; the HAXPES comparison mentioned under E-08); C-012 [36] (the LaAl2 final-state assignment mentioned under F-01; the verdict does not rest on it). Statements from recollection (C-04 self-interaction; F-04 Cu and Cu2O binding energies) stay marked unverified in their blocks and in the limits.
