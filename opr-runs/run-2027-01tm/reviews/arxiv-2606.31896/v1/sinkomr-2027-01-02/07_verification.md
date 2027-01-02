# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records of the seven sources in use were looked up by identifier (verify_citations.py: 7 matches on first author and year; titles added to the references and compared by hand). The quotations for C-001 to C-004 and C-006, C-007 were found in the copies read in Phase 4; the C-005 abstract was fetched again from Crossref.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Aqeel et al. 2021 [22] | full_text (preprint) | valid as a source; the review drew too much from it | none in the source statement | B-02 re-judged (correction 1); entry stays confirmed |

Valid: C-001 to C-007 (7 sources). C-008 (Aharoni 1998, prism formula) was named in A-02 without an entry and had not been opened: added with status removed and the name dropped.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02, section 4 | Nz 0.54, Nx 0.23 | 0.539, 0.231 | Aharoni prism formula, 1.2 x 1.2 x 0.5 mm; Nz + 2Nx = 1.000; same code gives 0.17, 0.12, 0.71 and 0.28, 0.44 for the two crystals of C-002, as that paper states | yes |
| C-03, I-4 | 150, 180, 230, 210 MHz at 32, 38, 56, 64 mT | 150, 195, 233, 205 MHz | marker centres located in the 600 dpi figure image, 1200 px/GHz; 17 fields 32-64 mT: 145 to 250 MHz, mean about 180 | within 20 MHz, but the stated range 150-230 was too narrow and 238 is not the largest value |
| C-03 | not used before | 220, 280, 240, 140 MHz; 180 MHz | fit labels: 2.48-2.26, 2.48-2.20, 2.47-2.23, 2.32-2.18 (Fig. S10); 2.28-2.10 (Fig. 3b) | added |
| C-04, I-2 | upper branch within about 50 MHz of uncycled line | 0 to about 65 MHz | green and small orange marker centres in Fig. 3(c) | no; now "about 70 MHz" |
| C-04, I-2 | volume fraction 1e-5 to 1e-4 | 1e-5 to 1e-4 | 10 nm / 1 mm, 10 nm / 0.5 mm, 10 nm / 0.1 mm | yes (the 10 nm and CPW reach are the review's assumptions) |
| C-06 | 34 mT; slope 6-8 GHz/T | 34.0 mT; 5.9 and 7.8 GHz/T | 0.238 / 7; end points of the two cycled branches | yes |
| C-07 | 5 percent; about 3 nm | 5.4 percent; 3.2 nm | 0.5 x 0.238 / 2.2; 0.054 x 60 nm | yes |
| C-07 | intercept near 1.8 GHz, 6-7 percent | about 1.9 GHz, 6.3 percent | 2.178 - 5.9 x 0.050; 0.5 x 0.238 / 1.88 | corrected to 1.9 and about 6 |
| 05 topic 4 | 2θ 96.4 degrees | 96.36 degrees | λ = 12398.4/932 Å = 1.330 nm; 2 asin(λ / 2a), a = 0.8925 nm | yes |
| E-01, I-6 | REXS 30-155 mT, to 20 K; susceptibility 70-135 mT, to 30 K | same | read from Fig. S9 | yes |

Scan labels (methods topic 3), checked against Fig. 2: about 2 mT per scan puts scans 51 and 181 near 38 mT, cycled and uncycled respectively, so the Fig. 3 caption is swapped. Fig. S10 scans 60-66 and 190-196 would lie near 10-22 mT, not the stated 50-62 mT. Both inconsistencies stand; the remark on the Fig. 3(b) legend was reworded, since the legend agrees with the text.

## 3. Quotations

All 33 claim texts were compared with the paper. build_claims.py matched 28 exactly and one ignoring numbers and symbols (C-09); A-01, A-02, D-02, F-05 and C-09 were checked by hand and are verbatim across line, page or symbol breaks. Two were verbatim but cut in a way that changed their meaning: A-02 omitted the words "⟨001⟩-type axes", and C-04 omitted "A natural interpretation is that". Both extended.

## 4. Consistency

No difference between blocks, synthesis table and claims.json was found before the corrections. claims.json was rebuilt from the registry and the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Contradicted, Critical) | "This excitation" is one specific branch; ref. [22] reports tilted-conical resonances but not this one | no | verdict lowered to Partially Supported, severity to Major | Fig. S1(a,b) and Sec. III p. 6: the branch falls from about 4.2 to 3.9 GHz above the other modes; nothing like it is in ref. [22] Figs. 2, 3, 5 (by eye). The citation-based statement survives; general absence does not |
| B-03 | "suggests" is hedged; a well-defined branch is seen | yes | none; blocked-by removed, since it fails for lack of any interface control, not only through B-02 | — |
| C-03 | Results say "up to"; Fig. 3(b,c) show the data | yes in part | evidence extended with Fig. S10; kept Major (headline, narrower form stands) | — |
| C-04 | offered as a "natural interpretation", abstract says "consistent with" | no | answered: hedge now quoted and discussed; S3, S4 and the abstract build on the assignment; kept Critical | — |
| C-05 | two frequencies imply two environments (Sec. III p. 7) | yes: one phase in a non-uniform field, or hybridization, gives the same | none | — |
| C-09 | splitting over a broad field range | yes: any internal cause would also persist | none | — |
| D-05 | "appears to be"; Fig. 4(d) trend | yes: no bare rate | none | — |
| D-07 | S3: field along ⟨001⟩, no tilt step | partly | answered: S3 statement now cited; alignment accuracy still not given; kept Partially Supported, Major | — |
| E-01 | same sample and field geometry for both probes (S3) | yes: histories and probes differ | none | — |
| F-01 | branch not in ref. [22], easier population, domain pattern | partly | answered: these compare different crystals; kept Critical | — |
| F-02 | mechanism called plausible; abstract says "consistent with" | no | answered: hedge acknowledged; title and conclusions assert it; kept Critical | — |
| F-03 | "promising route" is modest | yes: no extension of any stability range by the film is shown | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 judged Contradicted on a source that reports tilted-conical resonances but not this branch | Partially Supported, Major; citation verdict "Supports in part"; finding I-3 moved to Major and rewritten | group_B, ref_22, 06_synthesis, claims.json | B-02, B-03 | yes |
| 2 | A-02 claim quoted without "⟨001⟩-type axes"; as written it is crystallographic only | Supported; demagnetization kept as a note | registry, group_A, 06_synthesis, claims.json | A-02 | yes |
| 3 | C-04 quoted without its hedge | quote extended; hedge discussed | registry, group_C, claims.json | C-04 | no |
| 4 | C-03 range 150-230 MHz and "238 is the largest value" | 140-280 MHz, typically 180 | group_C, 06_synthesis, claims.json | C-03 (C-06, C-07 notes) | no |
| 5 | "within about 50 MHz" | "within about 70 MHz" | group_C, 06_synthesis | C-04 | no |
| 6 | intercept 1.8 GHz, 6-7 percent | 1.9 GHz, about 6 percent | group_C, 06_synthesis | C-07 | no |
| 7 | "field alignment is not stated" (S3 states H ∥ ⟨001⟩) | accuracy not stated | group_D, 06_synthesis | D-07 | no |
| 8 | F-02 said the abstract states the mechanism outright | abstract is hedged | group_F | F-02 | no |
| 9 | F-04 "host is low damping" had no opened source | C-001 added to the basis | group_F, claims.json, citations.json | F-04 | no |
| 10 | Fig. 3(b) legend remark read as a further inconsistency | reworded | 05_methods | none | no |
| 11 | Aharoni named without a citation entry | name dropped; C-008 added as removed | group_A, citations.json | A-02 | no |
| 12 | Verification line "partial" although every source relied on is confirmed | "all" | run.json, 06_synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.

Sources still unverified: none among those the review relies on. Limits: C-001, C-002, C-004, C-006 and C-007 were read as preprints, not the published versions; C-005 as an abstract only (it supports F-05 and one remark in F-02). The comparison of spectra behind B-02 was made by eye. Values from figures carry about ±20 MHz.
