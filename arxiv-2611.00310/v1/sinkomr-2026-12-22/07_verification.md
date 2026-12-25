# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Sobota, He and Shen, Rev. Mod. Phys. 93, 025006 (2021) | full_text (preprint) | error: the preprint's title was given as the published one | misattributed | title replaced; status corrected |

Valid: C-001 to C-011, C-013 to C-018 (17 sources). C-007 gained its year, which the reference lacked. C-018 (CuV2S4, abstract) was added in this phase. Records of the DOI and arXiv identifiers were looked up; quotations of full-text sources were matched mechanically against the downloaded text, those of C-002 and C-010 against the OpenAlex abstract, and that of C-011 against the arXiv abstract.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-5 | Γ-K = 0.780 1/Å; 77% and 38% | 0.790 1/Å; 76% per side | 4π/(3 × 5.300 Å), the paper's own a (the review had used 5.37 Å and called it the paper's); 0.6/0.790 | no: corrected. The paper's 75% recomputes per side, so "38%" and "half the cut" were dropped |
| C-03 | clear peak 0.57-0.82 1/Å | about 0.55-0.80 | Fig. 3c at 600 dpi | yes, within reading error |
| E-02 | gap lines shift 26 ± 7 meV | 22-25 meV | Fig. 4a, d at 600 dpi: -0.226/-0.319 and -0.251/-0.341 eV | yes |
| E-02 | gap minimum shift 35 ± 15 meV | about 40 meV | Fig. 4e: -0.28 to -0.24 eV | yes |
| E-01, E-04 | E_F peak fades; remaining maximum near -0.03 eV; -0.5 eV intensity lowest at 21 K | same | Fig. 4e at 600 dpi | yes |
| C-08 | band +0.07 to +0.20 eV, about 7 times 18 meV | +0.075 to +0.20 eV; 130/18 = 7.2 | Fig. 3a | yes |
| D-03 | 882 S/cm per Chern unit | 882 (c = 13.17 Å); 895 with the paper's c = 12.984 Å | (e²/h)/(c/3) | yes; the conclusion is unchanged |
| E-01, E-05 | 3.5 kT = 6, 46, 74 meV | 6.3, 46.1, 73.9 | 3.5 × 0.08617 meV/K × T | yes |

## 3. Quotations

All 38 claim texts were matched against the paper's text: 34 exact. A-02, A-05, D-01 and E-05 were checked by hand; they are broken by hyphenation, a column or page break, or a figure caption, and are verbatim.

## 4. Consistency

claims.json was rebuilt from the registry and the blocks: 0 problems. The synthesis table was updated for A-02, C-02 and E-02.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 (Contradicted, Major) | The sentence means the bulk kagome band; ref. [27]'s feature is a rare surface state. No result depends on priority | partly | verdict kept (the sentence says neither bulk nor topological); severity Major to Minor | Abstract and p. 6 conclusion claim "topological" flat-band results, none resting on this intro sentence; after rewording it every conclusion stands. The headline priority claim is rated separately (A-03) |
| A-03 (Major) | No source shows a flat band at E_F with a measured invariant, so the sentence is literally true | no | answered with evidence: flat bands at E_F reported at the same level of topological evidence [C-001, C-018]; kept | — |
| C-01 | The band persists with reduced weight (p. 3) | yes | none | — |
| C-02 (Major) | Fig. 3c shows the peak barely moving | partly | severity to Minor | Fig. 3b,c (raw EDCs) show flatness in the window; a fit and uncertainty are missing, and extent is carried by C-01 and C-03 |
| C-03 | 0.6 1/Å is per side, so 75% is right | no | text and arithmetic corrected; verdict and severity kept, since the EDCs resolve about 0.25 1/Å | — |
| C-06, C-07, D-05 | The evidence is in Figs. S2, S3, S7 | yes (Cannot Evaluate) | none | — |
| C-08 | Correlations renormalise the band (Fig. S7) | partly | answered in the block; kept | — |
| D-03 | Ref. [24] computes these values | yes | none | — |
| D-04 (Critical) | Gapped kagome crossings and a Weyl semimetal host make the band topological (Fig. 1d) | yes | kept; "Blocked by D-03" removed, as D-04 fails on its own | — |
| E-01 (Critical) | A rigid shift of the gap carries the band above E_F, and earlier work sees shifts | yes | kept | — |
| E-02 | 100 meV refers to the flat band, and literature shifts are that large | partly | answered; confidence High to Medium; severity kept | — |
| E-03 | Fig. S4 may show the crossing | yes | none | — |
| E-04 | The leading edge moves up at high T; Fig. S4 | partly | answered (thermal width); kept at Medium | — |
| E-05 | The maps differ visibly | yes | none | — |
| E-07 (Critical) | Spectra and M(T) both change in this range | yes | kept | — |
| F-03 (Critical) | p. 6 states that causality is open | yes; the claim still asserts evidence for the mechanism | kept | — |
| B-03 | Fig. 2f shows a dip on Sn only | yes | kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Lattice constant 5.37 Å attributed to the paper; 75% treated as wrong | a = 5.300 Å; 76% per side; "38%", "half the cut" removed | group_C, 06, 05 (P-14), claims.json | C-03 | no |
| 2 | A-02 severity | Major to Minor; reply stated | group_A, 06, claims.json | A-02 | severity |
| 3 | C-02 severity | Major to Minor; moved from I-5 to Section 4 | group_C, 06, claims.json | C-02 | severity |
| 4 | E-02 confidence, reply missing | High to Medium; reply added | group_E, 06, claims.json | E-02 | confidence |
| 5 | D-04 marked blocked by D-03 | removed | group_D, claims.json | D-04 | no |
| 6 | Counter-case and replies missing | C-018 added; replies added to C-08, E-04; cut 2 position (ky) given | group_A, group_C, group_E, 01, 06, citations.json, claims.json | A-01, A-03, C-08, E-01, E-04 | no |
| 7 | C-012 title; C-007 year | corrected | citations.json, 06 | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the only error was a title, now replaced).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-002, C-010, C-011, C-017 and C-018 were read as abstracts only.

Final counts: 38 claims; 5 Supported, 11 Partially Supported, 11 Unsupported, 4 Contradicted, 7 Cannot Evaluate; 4 Critical, 13 Major, 16 Minor.
