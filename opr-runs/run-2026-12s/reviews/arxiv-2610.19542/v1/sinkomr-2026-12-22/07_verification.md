# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found misattributed, unsupported or nonexistent. C-004 (Raja et al.) was record-only before this phase; its arXiv version was opened and supports the statement, so it is now confirmed.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Lian et al., ref. [17] | metadata | could not open (not attempted beyond the record) | — | keep unverified; E-03 rests on C-005 |
| C-009 to C-023 | background records and correction notices | metadata | not opened | — | keep unverified; no verdict rests on them |
| C-024 | Tateiwa and Haga (2009) | metadata | not opened | — | keep unverified; P-10 stays marked as unverified judgement |

Valid: C-001 to C-007 (7 sources). The quotations of C-001, C-002, C-003, C-005 and C-006 were matched against the downloaded texts; C-004 was read; C-007's abstract was re-fetched from OpenAlex. Record lookups agree for all 24 entries (C-004, C-014 and C-021 by identifier lookup after a rate limit; C-011's title compared by hand). The DOI first tried for ref. [38] had no record and was replaced by 10.1021/acs.nanolett.3c01756 from a Crossref title search before being entered as final.

References the paper lists but the review only names as unchecked ([3]-[16], [18]-[23] and others in Phase 1) have no entry: the review attributes nothing to them.

## 2. Numbers

The draft's code was read against SM Sect. 5 (p. 15) and rerun. Kinetic term, exchange term with e^(∓2iφ), potential with Ψ_j = (−1)^j Ψ on six reciprocal vectors, a = 7.7 nm, J = 40 meV·nm, M = m0, 61 plane waves and the lattice Chern method are correct. The Zeeman term h_z τ_z matches the convention of C-001.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Topic 2 forward check | −58.7, 2.4, 21.3; −141.1, −48.2, −7.3 meV | same | run1.py | yes |
| C-06, representative Chern numbers | 1 at 0.0, 0.5; 0 from 0.6 up | same | run1.py, run3.py | yes |
| C-06, boundary at V = 29 meV | 25.5°; 20.6° (J = 33.6); 42.0° (h_z = 0.5) | same | run2.py | yes |
| C-06, fraction of region with \|C\| = 1 | 0.92, 0.34, 0 | same | run4.py | yes |
| C-06, "transition moves above 2.3 GPa" (h_z = 0.5) | above 2.3 GPa | \|C\| = 1 at 2.3, 0 at 3.0 GPa | new script | yes |
| C-07 boundary | h_z = 1.5: 33.3, 19.0, 12.0, 5.9°; 0.75: 43.7, 28.5, 19.2, 10.2° | same; Fig. S10a at 400/300 dpi reads about 34, 19, 12, 6° | run3.py | yes |
| C-07 field | 3 meV ≈ 13 T | 13.0 T | 3/(4 × 0.05788) | yes |
| C-04 V*, Ψ* | Fig. S9h values | same (400 dpi crop) | reading | yes |
| C-02, C-04 30% regions | V 18-48, Ψ 15.5-36°; V 28-79, Ψ 18.5-60° | same (Fig. S9g shows V 18-46, Ψ 16-36°) | run2.py | yes |
| C-02 tolerance | no solution at 10% for 0.0, 2.3, 3.0, 3.6 GPa | same | run2.py | yes |
| C-02 X_I shift | −62 against −65 meV; −59 against −84 | −82.4 + 20 = −62; about −59 | control blueshift read | yes |
| C-05 peak-to-peak | 299 to 487 meV | 298.7, 487 | 6√3 V sin(Ψ + 60°) | yes |
| D-02, D-04 ΔE | 33, 23, 9, 3.5 meV; X_I 8.5-12 | same (Fig. 3f, 350 dpi) | reading | yes |
| D-04 r estimate | 0.6 nm; X_I 1.2 nm | 0.56; 1.17 nm | model of SM 8, r(X_III) = 5 nm at 0 GPa | yes |
| D-02 X_II to X_III distance | 36-44 meV | about 34-44 meV (Fig. S6b) | reading | reworded to "about 35-45" |
| B-03 ratios | 0.70, 1.50, 0.92 | 0.70, 1.53, 0.92 | 2.3/3.3, 2.9/1.9, 2.4/2.6 | yes |
| A-02 period | about 8 nm | 8.2 nm | 0.328/0.04 | yes |

Added in this phase: every compression pressure (0.5-3.6 GPa) admits any single V from 28 to 48 meV, or any single Ψ from 19.5° to 35.5°, within the 30% regions; J = 48 puts the transition between 1.2 and 1.8 GPa.

Figure readings checked on rendered crops: Figs. S9 (p. 28), S10 (p. 29), 3 (p. 7), S5 (p. 24), S6 (p. 25) and Naik Fig. 3a. Fig. 3a shows peak III blueshifting under electron doping, as the draft says.

## 3. Quotations

All 41 claim texts were matched by build_claims.py: 38 exact, F-02 as words only (it contains no numbers), E-01 and E-04 not found because of math symbols; both were checked by hand on p. 7 and are verbatim. The quoted phrases "degrades hydrostaticity to some extent" (SM 2) and "highly simplified" (SM 8) are in the paper.

## 4. Consistency

No difference between scrutiny blocks, the synthesis table and claims.json after repair. claims.json was built from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | Two parameters follow the trends and the X_I shift; the text calls for DFT | partly | answered with evidence (constant-V or constant-Ψ solutions); Major kept | — |
| C-04 | Both centres rise monotonically on compression (Fig. 2e, S9h) | partly; synthesis said V* is not monotonic without that qualification | wording corrected; answered with evidence; Major kept | — |
| C-06 | Only "suggests"; DFT called for (p. 4); a boundary lies between 0.0 and 3.0 GPa in every variant | no | answered; confidence High → Medium; Major kept, as the caveat does not cover J or h_z and the conclusion (p. 8) drops it. A judgement experts might weigh differently | — |
| F-03 | The sentence follows "through a continuum model" | yes | none | — |
| D-02 | X_III is continuous at neutrality (Fig. S6b,d) and traced at 0.5 GPa (Fig. S5a) | no | answered with evidence; Major kept, since the doped branch is not fixed by neutrality and C-002 reads it differently | — |
| D-03 | The model is stated to be highly simplified (SM 8) | no | answered: D-04 goes on to rest on it; Major kept | — |
| D-04 | "likely"; X_I unchanged, so d and C are roughly fixed | yes, block D-04 (equal d and C) | none | — |
| E-04 | "can be attributed" is a proposed explanation; no headline or conclusion uses it | no | severity lowered Major → Minor | Abstract (p. 1) and conclusion (p. 8) state the enhancement and pressure control without the mechanism, so every conclusion stands once it is worded as a possibility |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | E-04 rated Major although no conclusion rests on it | Minor; main problem I-4 moved to the minor list | group_E, synthesis, claims.json | E-04 | severity only |
| 2 | The 16% reduction of J (estimated for 3.6 GPa) was applied to 0.5 GPa as if the paper estimated it there; "disappears" overstated | reworded; J = 48 and transition ranges added; reply added; confidence Medium | group_C, synthesis | C-06 | confidence only |
| 3 | "V* does not rise monotonically" omitted that it does on compression | qualified; constant-V/Ψ evidence added | group_C, synthesis, Topic 2 | C-02, C-04, C-05 | no |
| 4 | D-02 did not answer the continuity of X_III at neutrality | answered | group_D, synthesis | D-02 | no |
| 5 | D-03 did not mention the paper's own caveat | added | group_D | D-03 | no |
| 6 | Raja et al. unread | opened; C-004 confirmed | ref_43, group_D, synthesis, citations | D-03 | no |
| 7 | Sources named in phases 1-6 without citation entries | C-008 to C-024 added | citations, synthesis App. B, C | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (Lian, named beside C-005 for E-03; no verdict rests on it), C-009 to C-023 (background records and notices in Phase 1; record confirmed only), C-024 (benchmark for checklist item P-10, marked as unverified judgement).
