# Verification log

Done in a fresh context: yes
Web access: yes (the Optica publisher page was blocked)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Laleyan et al., Opt. Express 26, 23031 (2018) | abstract | could not open | — | kept, marked unverified; B-02 does not rest on it |
| C-007 | Moret et al., Appl. Phys. Lett. 119, 262102 (2021) | abstract | error | unsupported | E-01 sentence rewritten to what the abstract says |
| C-008 | Serrano et al., Phys. Rev. Lett. 98, 095503 (2007) | abstract | could not open (the abstract does not name the modes) | — | kept, marked unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-006 (5 sources). Records of C-001 to C-007 matched with `verify_citations.py`; the lookup for C-008 returned HTTP 429, and Europe PMC showed the same title, volume and article number.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-01, (211) from C-004 lattice constants | about 45.3° | 45.26° | d = (5/5.088² + 1/4.212²)^-½ = 2.002 Å; 2θ = 2 asin(1.5406/4.004) | yes |
| E-01, fitted maxima, Fig. 7 (read again) | 45.1–45.3° | 45.1–45.3° | pixel positions against the axis ticks, five panels | yes |
| D-03, ratios from Fig. 6(g) (read again) | 0.009→0.029; 0.030→0.024; 0.019 | same | 550/6.0×10⁴, 8400/2.93×10⁵; 1400/4.6×10⁴, 6400/2.64×10⁵; 4450/2.38×10⁵ | yes |
| D-02, shifts | 7900, 5000, 4400; 2.33, 2.18, 2.38×10⁵ | 7850, 5000, 4350; same | differences of the values above | yes |
| B-04, C-05, C-06, digitized statistics | r 0.90, R² 0.81, partial 0.82, ratio r 0.79, r 0.82 against total | 0.899, 0.809, 0.815, 0.790, 0.817 | digitization script rerun | yes |
| D-05 | 13.8, 21.4, 16.9 at% | 13.8, 21.4, 16.9 | (w/10.81)/(w/10.81 + (100−w)/55.85) | yes |
| B-05 | about 15 % | 15.7 %, 13.7 % | 0.47/3, 0.41/3 | yes |
| F-02 | about twentyfold | 18 | A12 and B2, neighbours at 1350 °C: 21620/1184 | yes |

Noted while rerunning the digitization: the labels for E1 and E5 give identical A750−835 values (and coincide in Fig. 5) although their total-band values differ. Leaving one point out of 44 does not bear on any finding, and the review was not changed for it.

## 3. Quotations

All 28 claim texts were matched mechanically. 19 were exact and 1 (D-06) matched as words only; the other eight (B-02, B-03, B-04, C-03, C-05, C-07, D-04, E-01) were checked by eye against the text and are verbatim apart from hyphenation, subscripts and page or figure breaks. Quotations from C-001 to C-004 and C-006 were found in the sources. The location "Sec. III H; Abstract" of E-04 refers to the Sec. III H wording; the abstract states the same in other words.

## 4. Consistency

No difference in verdict, severity or confidence between blocks, synthesis table and `claims.json` after the corrections; `claims.json` was rebuilt from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Major) | All five patterns show the maximum, one without an iron peak; a zero shift moves the expected rBN position toward it | no | answered with evidence in E-01: the same shift moves the boride position, and a missing iron peak does not exclude a boride. Stays Major: the headline survives only as "consistent with rBN" | — |
| E-04 (Major) | A line at half the pump wavelength is SHG; the text already allows other symmetry-broken BN and makes no quantitative use | partly | answered in E-04. Stays Major: attribution to BN stacking, which the paper uses as support, has no control | — |
| D-03 (Major) | A threefold change at 8 wt% exceeds the spatial scatter; the claim allows composition dependence | partly | answered in D-03. Stays Major: one run per condition, weak 60 min signal, no error bar on the ratio | — |
| D-04 (was Major) | The optimum never moves down with temperature (2.5, 3, 4.3, 4.3 wt%); at 4.3 wt% the response differs about ninefold between temperatures | no | verdict lowered: Partially Supported / Major to Supported / none | Figs. 3a and 4: the shift is what these specimens show, and the conclusion about fixed B follows from the temperature dependence at fixed B with or without the shift. Missing repeats are carried by F-02 and noted as a caveat |
| F-02 (Major) | Five adjacent high conditions, nine locations each; Sec. II C says locations are not replicates | partly | answered in F-02. Stays Major: the stated limitation is not carried into the abstract's "processing window" | — |

Severity change: D-04, Major to none, for the reason in the table. A headline claim cannot be Partially Supported and Minor, and the claim as written is what the data show.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-007 was cited for "rBN and hBN differ in diffraction", which its abstract does not say | sentence rewritten; status corrected | group_E, citations.json, synthesis | E-01 | no |
| 2 | Specimen (e) was called the best case for rBN because it lacks an iron peak; a boride-rich source with a boride line at 45° is not excluded by that | statement removed and explained | group_E, synthesis | E-01 | no |
| 3 | (Co,Fe)2B positions, detected in a film, were worded as if for a reference powder of the isostructural boride | reworded; citation note updated | group_E, synthesis, citations.json | E-01 | no |
| 4 | Fig. 7(b) arrows sit about 0.3° below the stated positions; not noted | added, as it bears on the zero shift | group_E | E-01 | no |
| 5 | "A single rBN tensor would not give" the patterns, without the flat-domain, normal-incidence condition | condition added | group_E, synthesis | E-04 | no |
| 6 | 8.8 wt% change called "within" an uncertainty that the ratio does not have | reworded | group_D, synthesis | D-03 | no |
| 7 | D-04 rated as if the missing replicates undid its conclusion | verdict lowered to Supported; issue I-4 now F-02 only | group_D, synthesis, claims.json | D-04 | yes |
| 8 | Defence replies for E-01, E-04, D-03, D-04, F-02 were not in the blocks | added | group_D, group_E, group_F | these | — |

Final sweep: after corrections, a search of every phase file found no remaining use of C-007 for the unsupported statement in the scrutiny, methods or synthesis. The Phase 1 triage table still lists ref. 1's role in the paper as "rBN and hBN differ in diffraction and optics"; that records why the paper cites it, not a finding of this review.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the weak, narrow hBN feature near 800 cm−1, B-02 and synthesis section 6); C-008 (the hBN mode assignment the paper takes from ref. 16, synthesis section 6). No Critical or Major finding and no Contradicted verdict rests on either.
