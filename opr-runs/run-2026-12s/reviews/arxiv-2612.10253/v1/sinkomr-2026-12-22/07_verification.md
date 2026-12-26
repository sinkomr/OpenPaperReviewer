# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has the result error or could not open.

Valid: C-001 to C-012 (12 sources). Records of all twelve matched the lookup by identifier (Crossref or arXiv; the two "title not found" notes on C-003 and C-010 are markup in the Crossref title, compared by hand). Quotations and the statements attached to them were compared with the source text or abstract for C-001, C-002, C-004, C-005, C-006 (downloaded text) and C-003, C-010, C-011, C-012 (abstract from OpenAlex); C-007 to C-009 against the opening of each preprint. One wording about C-010 went further than its abstract and was corrected (section 6).

C-013 and C-014 (paper's refs. [30], [31]) were added with status removed: the draft named them from their records only, and no finding rests on them. Other references of the paper appear in `01_checklist_and_references.md` only as record lookups in the triage of its reference list; the review takes no statement from them, so they have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-03 | 8.9e-5, 7.8e-5; factors 11, 39 | 8.86e-5, 7.75e-5; 11.3, 38.7 | 0.0567/640; 0.031/400 | yes |
| E-03 | 1.8e-4, 1.2e-4 (largest) | 1.75e-4, 1.18e-4 | 0.112/640; 0.047/400 | yes |
| E-03 | σdia corresponds to t = 10 nm | 640 and 400 µΩ·cm give 40.3, 64.5 e²/h at 10 nm | t/ρ in units of e²/h | yes |
| E-04 | 0.081, 0.39; 0.0072, 0.010 e²/h | 0.0806, 0.387; 0.0071, 0.0100 | 2 × ratio × σdia | yes |
| E-04 | Eq. (11) sign wrong | ρ ≈ 1/(σdia + σoff), so Δρ ≈ −ρD² Δσoff; Eq. (10) halves it, sign negative | TeX source checked | yes |
| C-03 | R² 0.93 / 0.98 (1/t); 0.98 / 0.96 (strain) | 0.925 / 0.982; 0.981 / 0.959 | values re-read from Fig. 3 at 400 dpi | yes |
| A-02 | MgO(002) at 43.3°, 42.91° expected | 43.32°; 42.91° | pixel measurement of Fig. 4b; 2 asin(1.5406/4.212) | yes |
| A-02 | film peak 66.35° (5 nm), c ≈ 2.815 Å | 66.55°, c ≈ 2.808 Å | pixel measurement; other four peaks agree with the draft | no, corrected |
| A-02, I-7 | shifted strains 1.3–1.6 % (5 nm), 0.1–0.5 % (10–40 nm) | 1.5–1.9 %; 0.1–0.6 % | c from peaks minus 0.4°, bulk a 2.867–2.877 Å | no, corrected |
| D-01 | Eq. (5) gives mz only to first power | confirmed | (m·ε) J·x = mz ε; D1 term has Jx εx = 0 | yes |
| B-02, B-03 | cubic amplitudes 0, 0.047, −0.037, −0.084; residual 0.057 | same; residuals 0.056–0.059 | Eqs. (2)–(3) with the fitted ρ1–ρ3 | yes |
| C-02 | 26.8 nm value about 10 % of 6 nm | 10 % | 0.0048/0.047 | yes |

## 3. Quotations

All 23 claim texts were matched against `paper.txt`: 16 exact, 7 not found by the match (A-01, B-05, C-04, D-01, E-03, E-04, E-05). The seven were compared by hand with the PDF text or TeX source and are verbatim apart from symbol rendering; locations agree.

## 4. Consistency

`claims.json` was built from the registry and blocks with `build_claims.py --write`; no differences remain between blocks, synthesis table and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-03 | ρε/ρD uses another thickness or convention | yes, in E-03 (all thicknesses, percent, other ρD) | none | — |
| E-04 | Fig. S8 may cover a range that includes the corrected values | partly; the stated agreement is with 0.1 and 0.4, which the paper's numbers do not give | none | — |
| E-01 | "strain-generated" means via strain gradient or interface | yes, in E-01 | none | — |
| E-02 | derivation is in Note S7 | yes (Cannot Evaluate) | none | — |
| E-05 | sign follows from σoff whatever the convention in Eq. (11) | yes; either sign for these alloys is still not shown | none | — |
| C-03 | two alloys track strain; thick Fe50Co50 loses the signal | yes: a 1/t term does both | none | — |
| F-01, F-02 | strain origin is new even if the angular form is not | yes: the strain origin is not separated from thickness | none | — |
| A-02 | a constant peak offset leaves the trend intact | yes; Fe85Mn15 would then be nearly relaxed at 10–40 nm while ρε stays at about half its maximum | kept Major | — |
| B-03 | the residual visibly has ρ(β) = ρ(γ) and no in-plane part | no: the draft did not dispute the statement, only its value as evidence | verdict lowered to Supported (finding removed) | p. 3 and Fig. 2b–g: residual equal in all four out-of-plane panels, none in plane. The claim as written describes it; the non-independence is kept as a caveat, and what it discriminates is judged in B-07 and D-02 |
| B-05 | the sentence concerns the Fe85Mn15 film only | yes: the exclusion is then not made for Fe50Co50 | none | — |
| B-06 | p. 3 reports the field series (Note S2) | yes; the data are not available | none | — |
| B-07 | the paper uses the two-vector form [25] and calls Δρ1 ≈ 0 unexplored | no | answered in the block; unwarranted blocked-by B-06 removed | — |
| C-04 | the sign is explained on p. 5 by σoff | no | severity lowered Major to Minor | p. 5 ("The sign of ρε is determined by the corresponding change in σoff") and the summary, p. 5: neither uses opposite strain states, so dropping the clause leaves the conclusions as written |
| D-01 | coefficients are implicitly functions of m·ε; Note S6 expands them | partly; one sentence of the draft overstated the objection | sentence corrected; confidence High to Medium; severity kept Major (derivation not shown) | — |
| D-02 | the fit agrees with all four panels | yes: ρ9 is fitted to the residual | none | — |
| D-03 | Appendix B says ε does not act in plane, so the Hall data are a consistency check | partly | severity lowered Major to Minor | Appendix B (p. 8) states that ε does not modify in-plane transport; the longitudinal case rests on Fig. 2d–g (p. 4), so no abstract or summary conclusion changes |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | 5 nm XRD peak misread; derived c and shifted strains off | 66.55°, 2.808 Å, 1.5–1.9 %, 0.1–0.6 % | 00, group_A, 06 | A-02 | no |
| 2 | C-010 described as showing no experimental constant | states what its abstract gives | group_A | A-02 | no |
| 3 | B-03 marked Partially Supported though the statement holds | Supported, caveat kept | group_B, 06 | B-03 | yes |
| 4 | B-07 listed as blocked by B-06 though it fails on its own | blocked-by removed; reply answered | group_B | B-07 | no |
| 5 | C-04 rated Major | Minor; moved to minor points | group_C, 06 | C-04 | severity |
| 6 | D-01 said an expanded D0 term would not come from the m–ε coupling | corrected; confidence Medium | group_D, 06 | D-01 | confidence |
| 7 | D-03 rated Major | Minor; moved to minor points | group_D, 06 | D-03 | severity |
| 8 | F-01 grouped a bilayer theory with single-layer reports | separated | group_F | F-01 | no |
| 9 | Verification line "partial" on the ground that not every reference of the paper was checked | the rubric concerns sources the review relies on: all | 06, run.json, citations.json | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003 and C-007 to C-012 and C-014 were read as abstracts only.
