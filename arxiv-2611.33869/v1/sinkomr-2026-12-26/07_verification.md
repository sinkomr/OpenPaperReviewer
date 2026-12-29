# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Liu et al., Nat. Phys. 10, 294 (2014) | metadata | could not open | none | kept as unverified; A-02 rests on C-003; Phase 4 logged the search for an open copy |

Valid: C-001, C-002, C-003, C-004, C-006, C-007, C-008, C-009 (8 sources). The record lookup matched all nine records. Quotations for C-001, C-002, C-004, C-007 and C-008 were matched in the downloaded preprints; the abstracts for C-003, C-006 and C-009 were re-read from OpenAlex. Ref. [11] has no retrievable copy and no table entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, D-04 | volumes consistent; 4-min ab +0.94%, a +0.51%, b +0.25%; 8-min ab +0.43%; others +0.05 to +0.08% | same | triclinic volume from Table I; ratio to pristine | yes |
| D-02 | +0.045, +0.081, +0.064% | same | ac volume / 1786.01 − 1 | yes |
| D-06 | 5.243 to 5.251° | 5.2429 to 5.2509° | d001 = V/(ab sin γ), Cu Kα1 | yes |
| D-04, I-1 | film-stress strain 10^-5 to 4 x 10^-4 | 7 x 10^-6 to 3.7 x 10^-4 | σ hf/(M hs): 0.1 GPa x 0.11/(15 GPa x 100); 1 GPa x 0.11/(15 GPa x 20) | yes (order of magnitude) |
| I-1 | about 1 μm crystal removes the discrepancy | 1.5 μm | 1 GPa x 0.11 μm/(15 GPa x 5 x 10^-3) | yes |
| I-1, D-04 | uncertainties about eight times pristine | 8 (a) | 16/2 in the last digit | yes |
| B-03 | 2tA = 3.8 x 10^3 cm^-1 | 3759 | 0.466 eV x 8065.5 | yes |
| B-05 | δ = 0.29 μm | 0.29 μm | sqrt(2/(μ0 σ ω)), σ = 10^5 S/m, 1000 cm^-1 | yes |
| B-06 (formerly Contradicted) | 1163 on a rising flank, 3526 on a falling flank | 5-min: 2.32 at 1163, 2.43 near 1280-1300. 2-min: 3.66 near 3408, 3.53 at 3521, 3.93 near 3890 (x 10^3) | curves re-extracted from the PDF vector paths | values yes; verdict revised, see 6 |
| B-02 (formerly Contradicted) | broad maximum labelled E ⊥ ab | same | Fig. 1(a) rendered at 400 dpi | yes; verdict revised, see 6 |

## 3. Quotations

All 35 claim texts were matched against the paper's text: 33 exact, D-02 and D-03 as words only (the superscript in Å3), both checked by hand. The quoted passages in the A-01 and C-03 blocks (stoichiometry, magnetization) are verbatim.

## 4. Consistency

No claim differed in verdict, severity or confidence between its scrutiny block and the synthesis table before the changes below. `claims.json` was built from the registry and the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Stoichiometry and mechanism are stated as open; the title names the intended structure | partly | answered with evidence in I-2: title and abstract go past the Sec. 3.2 caveat; Major stands | — |
| C-01 | Composition is shown for the same deposition series in [11]; a boundary is visible in Fig. 2(b) | yes (C-01, I-2): [11] unavailable, contrast alone does not give composition; embedded images re-inspected | none | — |
| C-03 | The claim only reports incorporation shown in [11] | yes: the sole composition evidence behind a headline claim is outside the paper and unavailable | none | — |
| D-04 | Differences far exceed the quoted uncertainties, and ab crystals at both 4 and 8 min are larger than any ac crystal | partly | answered with evidence in I-1: different doses are not replicates and no uncoated scatter is given; Major stands | — |
| F-01 | FIB shows a deposit, the response depends on face and time, and Sec. 3.4 leaves only the mechanism open | yes (F-01, I-1): no control or same-crystal comparison | none | — |
| F-02 | Table I, Fig. 4 and Fig. 5 agree | yes: Figs. 4 and 5 are computed from Table I | none | — |
| F-03 | The intermediate regime was identified earlier [11] | yes: [11] unavailable; three times, one crystal each | none | — |

No severity changed. There are no Critical findings.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 was Contradicted, but E ∥ ab does have a broad feature (a minimum) at 3000-5000 cm^-1; only the broad maximum is in the other curve | narrower statement given; confidence High to Medium | 03_scrutiny/group_B.md, 05_methods.md, 06_synthesis.md, claims.json | B-02 | Contradicted to Partially Supported |
| 2 | B-06 was Contradicted, but the paper says "near" and "apparent" and both values lie in or close to broad noisy tops | narrower statement given; confidence High to Medium | 03_scrutiny/group_B.md, 06_synthesis.md, claims.json | B-06 | Contradicted to Partially Supported |
| 3 | The summary stated the film-stress comparison without its assumption | added "for the assumed crystal thickness" | 06_synthesis.md | D-04 | no |
| 4 | Replies to D-04 and A-01 were not answered in I-1 and I-2 | one sentence added to each | 06_synthesis.md | D-04, A-01 | no |
| 5 | C-008 preprint version not noted; C-003 quotation did not show the NbSe2 substrate | note and quotation updated | citations.json, 06_synthesis.md (Appendix C) | A-02 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Ref. [7]): only the statement that its title concerns strain tuning and that its text was not read (A-02). No verdict of Contradicted and no Major finding rests on it.
