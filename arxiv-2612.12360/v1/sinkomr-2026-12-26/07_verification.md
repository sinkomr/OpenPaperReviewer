# Verification log

Done in a fresh context: yes
Web access: yes

Web access was limited: most publisher and repository hosts are refused by the session network; arXiv copies and api.openalex.org were used.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Vasudevan et al., arXiv:1701.01128 | full_text | error | other (recorded quotation not verbatim) | quotation replaced with the source wording; status corrected; E-03, E-04 stand |
| C-008 | Toledano and Guennou, arXiv:1601.05687 | full_text | error | other (only the conventional criterion reported; the source also proposes a looser definition with a latent loop) | A-01, H-02, checklist and synthesis rewritten; status corrected |
| C-014 | Nelson et al., doi:10.1021/nl1041808 | abstract | could not open | — | stays unverified; no verdict rests on it (C-02 is arithmetic) |

Valid: C-001, C-002, C-003, C-004, C-005, C-007, C-009, C-010, C-011, C-012, C-013, C-015, C-016, C-017 (14 sources).

Method: the record lookup (`verify_citations.py`) matched 16 of 17 records; C-016 differed only in the form of the first author's name ("Li-Mo Wang"), now given in full. Quotations were matched against the arXiv texts and the OpenAlex abstracts. Sources read as abstract only stay at that level. A search of the phase files found no outside source without an entry in the citations table; the paper's reference list was checked for records in Phase 1 and was not repeated here.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, C-03, I-3 | 65.4 and 54.7 µC/cm2 | 65.4; 54.7 | 87·sqrt(0.0362/0.064); 87·sqrt(0.0253/0.064) | yes |
| C-02 | 95.5; 112.5; 121.5 | same | 2.5·38.2; 2.5·sqrt(30.0²+2·23.7²); 2.5·sqrt(2·30.0²+23.7²) | yes |
| C-04, I-3 | 63.3; 56.9 | 63.3; 56.9 | sqrt(2·27.86²+49.58²); sqrt(27.86²+49.58²) | yes |
| G-02, G-03, I-4 | 65 J/cm3 per MV/cm; 33-65; 458 J/cm3 | same | 0.654 C/m²·10⁸ V/m; ½ε0εr(7·10⁸)² for εr 15, 30; 0.654·7·10⁸ | yes |
| G-03, I-4 | switching at about 0.7 Em | 0.72-0.73 | Fig. 5a: 2.15/3, 3.6/5, 5.1/7 | yes |
| G-05 | 41.2; 1.13 | same | (299.8−135)/4; 41.2/36.5 | yes |
| G-05 block | Sm-BFBT "gives 43 J cm⁻² MV⁻¹", set against a slope | U/Em = 43 is not a slope | 152/3.5 against 299.8/7 | no; reworded |
| D-02, I-6 | crossover near 7-13 unit cells (3-5 nm); block summary 10-20 | not established | R3c is still below Pnma at 10 cells, so a crossover at 7 is impossible; slab points alone, fitted to a − b/N, give a ≈ 0 | no; removed |
| Fig. 3k readings | −0.14, −0.11, −0.07, −0.05; +0.17 eV/f.u. | agree within ±0.02 | read from the embedded image; paper states 172.3 meV | yes |
| D-04 | 3.5-4.9% | 3.5-4.9% | Fig. S7a: 62.15/60.02 to 62.55/59.65 | yes |
| D-05, I-8 | −1.1% | −1.14% | (3.905−3.95)/3.95 | yes |
| E-04, I-7 | 14-35 MV/cm, "at or above 19.7" | 14-35; lower end is below 19.7 | 7 V / 5 nm, 7 V / 2 nm | range yes; wording fixed |
| B-03 | scale off by 3-7%; per-point scatter "larger than the step" | 3.4-7.2%; step visible in Fig. 2g points | 4.09/3.954, 4.238/3.954 | first yes; second no, reworded |
| B-07, I-5 | about 20 and 29 pm; 26.7 and 25.0 nm | same | Fig. 3d; Fig. S5 caption | yes |
| B-02 | 6.7° | 6.7° | atan(48/410) | yes |

## 3. Quotations

All 46 claim texts were matched against the paper's text by `build_claims.py`: 37 exact, 7 as words only, 2 not found (C-02, E-07). The two unmatched and the Critical or Major ones among the word-only matches (B-07, C-03, C-05) were checked by hand against the layout text; all are verbatim apart from line breaks and hyphenation. The word-only matches C-01, C-04, F-02 and G-04 were not all checked symbol by symbol (their numbers agree with the text where used in section 2). Figure captions for S3, S5, S9 and S10 were read against the statements that rest on them.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The blocks of D-02 summarised a crossover (10-20 cells) that differed from the synthesis (7-13 cells); both statements are removed. No other verdict, severity or confidence differed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-12 (Critical) | Fig. S6 simulation of R3c matches the FFT; uniform diagonal offsets (Fig. 3i) and ABF; R3c-"like" is a hedge | yes, B-12 and I-2 | none. The observation that region 2 differs from region 1 is kept (B-01); it is not a weaker phase assignment | — |
| C-05 (Critical) | "Experimental" means derived from measured spacings and displacements; corrected ABF sum 63.3 agrees | no | answered with evidence in C-05 and I-3 | — |
| G-03 (Critical) | p. 12 and Fig. 5 state ideal efficiency and insulation; "preliminary" | partly | answered in I-4: the switching field, which sets the value, is not justified by those caveats | — |
| G-05 (Critical) | Slope is computed from the three curves against a fitted relaxor line | yes | comparison with Sm-BFBT reworded | — |
| H-02 (Critical) | Double loop is unreachable (Ec > Eb, p. 4); a size-induced polar phase shows the AFE-FE relation; a latent loop is allowed by some definitions | partly | answered with evidence in H-02 and I-1 | — |
| H-03 (Critical) | "Can be regarded as", from near-identical structures | yes | none | — |
| A-01 (Major) | "Tends to be" is a hedge; p. 4 says antiferroelectricity is not demonstrated | yes | confidence High → Medium (definition is debated); severity kept because the conclusion ignores the caveat | — |
| B-03 (Major) | Both ratios come from one image, so a scale error cancels in the change | no | verdict Unsupported → Partially Supported | Fig. 2g: bp steps up and cp does not across one image; the relative change stands, the absolute ratios do not |
| B-06 (Major) | Fig. S3: the uniform part of a lamella lacks Phase 2 | yes | none | — |
| B-07 (Major) | All five column pairs in Fig. 3d show the asymmetry; SHG agrees | yes | none | — |
| B-08 (Major) | EELS thickness given; SHG and earlier work support a polar state | yes | none | — |
| B-09 (Major) | Pnma is centrosymmetric, so signal above the surroundings implies broken inversion | yes (surface, damage, no reference) | none | — |
| B-11 (Major) | Offsets are uniform and large (38 pm); Fig. S3 shows a second boundary | partly | B-11 wording fixed to mention Fig. S3, which has no displacement map | — |
| C-03 (Major) | The relation is used only as an estimate | yes | "blocked by B-03" removed: it fails on its own, because the relation does not apply | — |
| D-03 (Major) | DFT is offered "qualitatively" and matches the thin films | partly | kept; I-6 and D-03 rewritten, noting the films lie within or near the computed range | — |
| D-05 (Major) | Anisotropic lattice parameters allow a small mismatch (0.04%) | yes: the cubic-average mismatch is compressive and R3c is larger still | none | — |
| E-04 (Major) | Retention, thickness dependence, non-responding LaAlO3, KPFM and resonance tracking (p. 17) | partly | answered in E-04 and I-7 | — |
| E-06 (Major) | Monotonic fall of Ec is evident | yes | none; a "law" still needs a fit and uncertainty | — |
| E-07 (Major) | Columns are visible in Fig. S10 and overlays guide the eye | yes | none | — |
| F-01 (Major) | Modified and pure LaScO3 behave differently (Fig. S13) | yes (that is not structural evidence) | none | — |
| F-03 (Major) | LaScO3 is isostructural | yes | none | — |
| G-02 (Major) | Stated as a supposition and preliminary | yes: the abstract's 299.8 drops the supposition about the switching field | none | — |
| G-06 (Major) | "Nearly all" allows the nitride exception | yes | none | — |
| H-01 (Major) | The Conclusion says "may undergo"; films and lamella agree | yes | none | — |

D-02 was re-rated in this pass (it was Partially Supported, Major). The claim, that R3c becomes more stable at nanometre thickness, is what Fig. 3k shows for 4-10 cells (Sec. 2.1, p. 10); the thickness comparison belongs to D-03. Verdict now Supported, no severity; unstated terminations are noted.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Crossover estimates (7-13 and 10-20 cells) contradicted the data or could not be derived | removed; I-6 and D-03 state that no crossover is established | group_D, 06 | D-02, D-03 | D-02: Partially Supported/Major → Supported/none |
| 2 | Source's looser AFE definition omitted | stated, and why it does not rescue the claim | group_A, group_H, 01, 06, citations | A-01, H-02 | A-01 confidence High → Medium |
| 3 | B-03 called the step smaller than the scatter and rejected the relative change | relative change accepted | group_B, 06 | B-03 | Unsupported → Partially Supported (Major kept), confidence High → Medium |
| 4 | C-03 listed as blocked by B-03 | block removed | group_C | C-03 | no |
| 5 | C-05 did not answer the "derived from measurements" reply | answered | group_C, 06 | C-05 | no |
| 6 | G-05 compared a ratio U/Em with a slope | reworded; ref. 7 point added | group_G | G-05 | no |
| 7 | E-04 said 14-35 MV/cm is at or above 19.7 | reworded; authors' controls credited | group_E, 06 | E-04 | no |
| 8 | B-11 said no second region or lamella is shown | Fig. S3 mentioned | group_B | B-11 | no |
| 9 | C-006 quotation not verbatim; C-016 author name incomplete | fixed | citations, 06 | E-03, E-04, G-01 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 (the attribution of the 2.5 coefficient to BiFeO3 work, C-02); no verdict or severity rests on it. Several confirmed sources were read as abstracts only (see `citations.json`); the ~5 nm critical thickness in A-02 and B-08 rests on an abstract.
