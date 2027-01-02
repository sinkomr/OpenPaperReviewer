# Verification log

Done in a fresh context: yes
Web access: yes. No source was fetched again; the copies downloaded during the review were opened for checking, and DOI records were looked up.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | X. Wang et al., Appl. Surf. Sci. 602, 154247 (2022) | metadata | could not open | — | stays unverified; A-06 stays Cannot Evaluate |
| C-012 | N. Yamada et al., Physica B+C 149, 311 (1988) | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-010, C-013, C-014 (12 sources). All 14 DOI records match (first author and year; titles with markup compared by eye). The quotations for C-002, C-004, C-006, C-009 and C-010 match the downloaded text mechanically; those for C-001 and C-003 are split by the two-column layout and were confirmed by eye. The quotations for the abstract-only sources were not re-fetched. The notices on [19] and [24] come from the Phase 1 record check, were not re-checked, and support no verdict.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-13, I-1: film slope | 37-41 emu/cm3/T | about 37-39 | Fig. S12: (270 − 47)/6 T = 37; 270/7 T = 39 | yes |
| E-13: per formula unit | 0.21-0.24 μB/f.u./T | 0.21-0.24 | 37 × 5.36e-23 / 9.274e-21 = 0.214; 41 gives 0.237 | yes |
| E-13: at 7 T | 1.56 μB/f.u. | 1.56 | 270 × 5.36e-23 / 9.274e-21 | yes |
| E-13: bulk in-plane slope | 0.006-0.008 μB/f.u./T | 0.006; 0.008-0.009 | C-002 Fig. 3: (0.055 − 0.031)/4 T; C-001 Fig. 3b, 0.5 to 1 T | yes |
| E-13: excess over bulk | 25-40 times | 26-40 | 0.21/0.008; 0.24/0.006 | yes, in plane; along c it is about 15-23 (0.011-0.014 bulk), now stated |
| Topic 4, I-1: substrate term | about 7 times the film | 7.2 | 1.7e-6 × 1e4 × (0.5e-3/32e-9) = 266; /37 | yes, on the stated assumptions |
| E-02 | 0.0087 μB/Mn | 0.0087 | 4.5 × (107.2 Å3/6) / 9.274e-21 | yes |
| C-04, I-3: X-ray density | 7.35 g/cm3, 8.2 is 12% above | 7.36, 11.5% | 2 × 237.45 / (6.022e23 × 107.2e-24) | yes |
| D-03 | 53.5 deg | 53.5 | tan θ = (√2/3.78)/(2/7.22) | yes |
| B-05 | ±0.035 Å | ±0.035 | δc/c = 0.5 × δ(2/a²)/(4/c²), a = 3.78 ± 0.01 | yes |
| B-07 | 4.31 Å | 4.31 | c = λ/sin θ at 2θ = 41.87-41.90 deg | yes |

## 3. Quotations

All 46 claim texts were matched against `paper_raw.txt`: 30 exact, 15 as words only, 1 (B-10) not found. B-10 was checked by hand against the layout text and is verbatim. The texts of A-01, A-02, E-02 and E-07, which matched as words only and carry Major findings or a headline, were checked by hand and are verbatim. The other words-only matches (A-03, A-07, A-08, B-06, B-09, C-04, C-07, E-03, E-12, F-01, F-02) were not checked further.

## 4. Consistency

Before the corrections, no difference was reported between the scrutiny blocks and `claims.json`. `claims.json` was rebuilt from the blocks and the synthesis table updated to match.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-08 | The sentence is hedged ("suggesting"), and order also rests on the weak zero-field moment | partly | answered in the block; Critical kept (no narrower form of "truly preserved" is supported); verdict changed, see section 6 | — |
| E-13 | "Consistent" means shape (linear, unsaturated); Sec. IV admits a larger magnetisation than bulk | no | answered with evidence | — |
| E-06 | [28] and [29] may show saturating total magnetisation | partly | confidence lowered to Medium, scope stated; Major kept | — |
| A-01 | Four structural probes and sub-nm roughness show quality | yes (C-05) | none; headline claim with a narrower form standing is Major | — |
| A-02 | The paper offers a working recipe, which it calls optimised | yes | none; headline rule | — |
| A-05 | The route is how the films were obtained | yes; C-004 shows direct growth is possible | none | — |
| C-05 | RMS below 1 nm is better than published films | yes (thickness and method differ) | none | — |
| E-01 | Weak in-plane moment and anisotropy match the expected order | yes | none; headline rule | — |
| E-02 | The value is only compared with bulk in order of magnitude | yes | none; headline claim, so the rubric's headline rule keeps it Major | — |
| E-04 | The moment visibly vanishes near 291 K | yes | none; headline rule | — |
| E-05 | The explanation is an aside ("would be"); no conclusion needs it | no | severity lowered, Major to Minor | Sec. III D ("which would be an expected consequence") and Sec. IV, which reports the lower temperature without the thickness explanation: every conclusion stands without it |
| E-11 | Exchange bias is only further evidence; no conclusion rests on it | no | severity lowered, Major to Minor | Sec. III D ("In order to evidence ... further"); the abstract and Sec. IV rest the order on the weak in-plane signal and do not use exchange bias |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-08 and I-1 tested the contrast with films of "related" antiferromagnets against [7], a Mn3Ge study; with that removed, no data or source is inconsistent with preserved order: it is not shown | E-08 Contradicted to Unsupported; block, synthesis and reference note rewritten; [28], [29] stated as abstract-only | group_E.md, ref_7.md, 06_synthesis.md, citations.json, claims.json | E-08 | yes; severity stays Critical |
| 2 | Bulk ordering temperature given as 365-400 K; C-001 and C-002 give 380 K (360 K is the paper's figure from [26]) | "about 380 K" | group_E.md, ref_26.md, 06_synthesis.md | E-04 | no |
| 3 | Synthesis cited bulk papers C-001 and C-002 for thicker epitaxial films | film statement cites C-004 only | 06_synthesis.md | E-04 | no |
| 4 | The 25-40 times excess holds in plane only; the paper's own "larger" than bulk statement (Sec. IV) was not addressed | both added | group_E.md, 06_synthesis.md | E-13 | no |
| 5 | E-06 confidence High although two of the three cited studies were abstract-only | Medium, with scope | group_E.md, 06_synthesis.md | E-06 | no |
| 6 | Severity above what the rubric's test supports | E-05 and E-11 Major to Minor | group_E.md, 06_synthesis.md, claims.json | E-05, E-11 | no |
| 7 | [23] listed as read in full; only passages were searched | wording | 06_synthesis.md | D-04 | no |

Final sweep: no source was marked as an error. A search of the phase files found no remaining "365-400" and no statement that E-08 is Contradicted outside this log.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 ([12]), the Cannot Evaluate on the prior-work contrast in A-06; C-012 ([26]), the note in E-03 that the paper's bulk value was not checked against its own source (bulk values are taken from C-001 and C-002).
