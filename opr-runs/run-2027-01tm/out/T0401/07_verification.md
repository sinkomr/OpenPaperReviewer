# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013, C-018, C-019 | Cini 1976, Cini 1977, Sawatzky 1977 | metadata | could not open (Phase 4 search for open copies) | — | keep as unverified; B-04 rests on the opened reviews C-007, C-008 |
| C-014 | Fujimori and Minami 1984 | metadata | could not open (same search) | — | E-08 stays Cannot Evaluate |
| C-015, C-016 | van Veenendaal 1995, Alders 1998 | metadata | could not open (same search) | — | no finding rests on them |
| C-017 | Nappini 2020 | metadata | not opened | — | E-09 stays Cannot Evaluate |
| C-020 to C-029 | refs. 45, 46, 48, 57, 69–74 of the paper | none | not opened | — | entries added: the review named them without listing them; no finding rests on them |

Valid: C-001 to C-012 (12 sources). Record lookup: 19 of 19 entries with identifiers match (C-001, C-003, C-009 and C-010 titles compared by eye against the returned records). The recorded quotation of each of C-001 to C-012 was matched mechanically in the copy read. C-001 was also reopened for the Critical and E-04 statements (Dirac point 55 meV without U, 200 meV with U = 5 eV, screened U = 2.17 eV, "unimportant in the description of bulk electronic structure"), C-004 for the role of Ni 3d states, and C-002, C-003, C-005 were searched for the topology statements.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | satellite minus self-convolution 3.85 ± 0.15 eV | 3.85 eV | Fig. 5 crop: 7.9 − 4.05 | yes |
| C-08, I-5 | NiTe2 d count 9.04 | 9.036 | 8×0.195 + 9×0.574 + 10×0.231 | yes |
| C-10 | NiO d count 8.15 | 8.154 | 8×0.850 + 9×0.146 + 10×0.004 | yes |
| B-05 | 47% reduction | 47.1% | 1 − 3.7/7.0 | yes |
| C-02 | ∆eff about −1.25 eV | −1.25 eV | −2.8 − (−1.55) | yes |
| A-04 | 0.62 and 0.43 eV | 0.62, 0.43 | 870.86 − 870.24; 870.63 − 870.20 | yes |
| A-05 | 0.19, 0.23, 0.04, 0.04 eV | same | Table II, SXPES − HAXPES | yes |
| D-04 (added) | d10L2 lowest at small U | 2∆ + U ≈ −5.6 eV < ∆ = −2.8 < 0 | ionic limit, U → 0 | yes |

Figures 5, 8, 9 and 10 were looked at again; the readings used by B-04, C-02, C-07 and D-04 hold.

## 3. Quotations

All 37 claim texts were matched against the plain-text extraction: 35 exact, E-05 as words only (the formula Te2 2− breaks over lines), C-09 not matched (a hyphen lost at a line break, "chargetransfer"; checked by eye and correct). The short paper quotations in the Critical and Major blocks ("fixed to 3.7 eV", "provides a valid estimate of Udd", "Udd was <<|∆|", "more than one electron") are in the text.

## 4. Consistency

No difference between blocks, synthesis tables and `claims.json` before repair. After repair `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | DFT without added U already contains d-d Coulomb repulsion, so it cannot show that the Dirac semimetal survives with Udd much smaller than \|∆\|; Ni d-p hybridization does matter for the Dirac point | partly | verdict lowered from Contradicted to Unsupported; severity stays Critical; Ni d role added | p. 10 and Fig. 13: the authors' argument concerns a counterfactual that neither the DFT sources nor the paper computes, so outside data are not inconsistent with it. It is still not shown, and no narrower form of the necessity claim is established |
| D-04 | "<<\|∆\|" meant a Mott-Hubbard metal with large positive ∆ (Fig. 13c) | no | answered with evidence | — (Fig. 13c then describes another material, not NiTe2 with smaller U) |
| B-04 | Fig. 5 states ±0.5 eV and calls the value an average; the construction is in common use | yes, mostly | none; Major, since the applicability to a partly filled shell needs evidence the paper lacks | — |
| C-02 | −2.8 eV is a representative best value; only the sign is used | yes | none; Major by the headline rule (a narrower form stands) | — |
| C-05 | Agreement of both spectra with Udd = 3.7 eV is a consistency check | yes | none; p. 10 claims a "valid estimate" on this basis | — |
| D-01 | "Moderately" is relative to NiO | yes | none; Major by the headline rule | — |
| D-02 | A smaller hopping integral cannot by itself lower U more | yes | none; Major by the headline rule | — |
| C-07 | The NiO value is taken from the literature, and nothing depends on Fig. 9 fixing it | no | severity lowered to Minor | p. 7: "using Udd = 7.0 eV (from earlier XAS calculations for NiO; ref.66,67)". NiO's character is judged Supported (C-06) independently of Fig. 9 |
| E-04 | The sentence is motivation; no result depends on priority | no | severity lowered to Minor | Sec. IV, p. 10: the conclusions report the paper's own values and claim no priority, so correcting the introduction (p. 1) leaves them as written. Verdict stays Contradicted |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-03 was Contradicted by calculations that cannot remove d-d repulsion | Unsupported, with the reason stated | group_D.md, 06_synthesis.md, claims.json | D-03 | yes |
| 2 | D-03 said the topology is independent of the Ni on-site term and left out that Ni d hybridization shifts the Dirac point (C-004) | Reworded and added | group_D.md, ref_40.md, 06_synthesis.md | D-03 | no |
| 3 | D-04 did not say that the Fig. 10 curves stop at 3.0 eV | Stated; ionic-limit argument and reply added | group_D.md, 06_synthesis.md | D-04 | no |
| 4 | C-07 rated Major although no conclusion changes | Minor; moved from I-4 to section 4 | group_C.md, 06_synthesis.md, claims.json | C-07 | no |
| 5 | E-04 rated Major although no conclusion changes | Minor; issue I-6 moved to section 4 | group_E.md, 06_synthesis.md, claims.json | E-04 | no |
| 6 | E-05 stated what refs. 45 and 46 say without their having been opened | Now attributed to their titles only | group_E.md | E-05 | no |
| 7 | Sources named in the review had no citation entry | C-020 to C-029 added as unverified | citations.json, 06_synthesis.md | — | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013, C-018, C-019 (originals of the Cini-Sawatzky method; the applicability statement in B-04 rests on C-007 and C-008 instead); C-014 (E-08, Cannot Evaluate); C-015, C-016 (origin of the NiO Udd value, mentioned in B-05 and C-07); C-017 (E-09, Cannot Evaluate); C-020 to C-029 (named only; no finding rests on them).
