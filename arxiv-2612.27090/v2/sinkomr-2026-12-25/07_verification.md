# Verification log

Done in a fresh context: yes (separate agent with the phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

citations.json did not exist before this phase; it was built from a search of phases 1 to 6. verify_citations.py: all records match. The first run reported a year mismatch on C-013 because the entry carried no year; the year was added.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | arXiv:2501.14584, preprint of Ref. 4 | abstract (version 1) | error | other: the note said "the preprint" has different numbers; only version 1 does, version 3 matches | note in ref_4.md reworded |
| C-014 | Author Correction to Ref. 2, doi:10.1038/s41586-026-10335-8 | metadata (publisher page returned HTTP 503) | could not open | — | kept, marked unverified |

Valid: C-001 to C-012 (12 sources). C-001 and C-012 abstracts were fetched again through Europe PMC. Quotations for the other sources were compared with the full texts downloaded by the earlier phases into the work folder (not downloaded again).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | 4.45 and 4.84 | 4.45, 4.84 | 23 and 25 / (0.086173 × 60) | yes |
| C-04, I-1 | 3.7–4.0 at 73 K | 3.66, 3.97 | 23 and 25 / (0.086173 × 73) | yes |
| C-02, I-1 | χ² 2.1, 0.5, 1.7 for 60, 73, 92 K | 2.3, 0.2, 1.2 | weighted fit of Δ0·tanh(1.74√(Tc/T−1)) to (20 K, 25.4±0.5), (30, 24.5±0.7), (40, 23±2), (50, 21.6±3.5) | ordering and conclusion yes; values depend on reading, synthesis now gives ranges |
| B-02 | ΔT about 9 K and 30 K | 8.9, 29.7 | 0.7 mW / (π κ 2.5 µm), κ = 10 and 3 W/(m K), both assumed | yes |
| D-07 | 2.6, 5.3, −6.2 meV | 2.6 (α), 5.3 (γ), −6.2 (β) | ED Table 3 amplitudes: −1.8+4.4, −6.5+11.8, −1.8−4.4 | yes |
| D-02 | calculated A1g/B1g about 0.9; data 0.75–0.80 | 0.90; 0.73 from Fig. 4a maxima | 0.66/0.73; 0.68/0.93 | yes, within reading error |

Figures looked at again: Fig. 1f (no fitted peak at 60–80 K, weak at 50 K) and ED Fig. 6c.

## 3. Quotations

build_claims.py matched 29 of 30 claim texts exactly. D-02 was not found because the sentence runs across a page break with figure text in between; the two parts (p. 3 and p. 5) read as quoted. Quotations inside Major findings are claim texts covered by this match.

## 4. Consistency

No claim differed between scrutiny block, synthesis table and claims.json before the changes below. claims.json was built from the registry and blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-06 | The claim also says connectivity is not needed and intensity grows with volume fraction, which the review accepts (A-05) | in the block's strongest reading, but not in the verdict | verdict Unsupported → Partially Supported (rubric: a claim that holds in a narrower form); severity stays Major | p. 2 and Abstract: the response sums all superconducting regions irrespective of connectivity; the phase-coherence part stays unshown |
| B-02, I-1 | Nominal temperature is below the diamagnetic onset; 92 K would need more than 30 K of heating | partly (C-02) | answered with evidence in I-1; unchanged | — |
| B-03 | Raman averages over the probed volume, and other spots and crystals agree | yes (supplementary comparison is at low temperature only and not supplied) | none | — |
| B-04 | Local magnetometry (Ref. 5) has imaged heterogeneity, and the sentence is hedged "within our sensitivity" | yes; imaged heterogeneity does not exclude incoherent pairs | none. Unsupported against Partially Supported is a judgement experts might weigh differently | — |
| B-05 | Already worded as a suggestion | yes | none; kept Major with B-03, on which it rests | — |
| B-06 | The pair-breaking assignment is strong | yes | none | — |
| C-02 | The gap points are compatible with closing at 60 K | yes | none | — |
| C-04 | The sentence is conditional ("Referenced to this temperature") and modest coupling survives 60–73 K | yes | none; the Abstract states the ratio for the diamagnetic-onset volume, which rests on B-02 | — |
| D-06 | The equal-gap s state has A1g above B1g in ED Fig. 6c, unlike the data, and a steep edge | no | answered with evidence in the D-06 block and I-3 (screening not computed, curves scaled per channel, no fit); unchanged | — |
| D-07 | Follows algebraically from a dominant β gap, and the claim says "This distribution requires" | yes | none; blocked by D-06 | — |
| D-08 | The claim rests on lineshape and film results together, and the Methods state what lineshape and polarization cannot decide | partly | severity Major → Minor | Methods p. 16–17: "polarization dependence alone does not clearly discriminate", d states "cannot be discarded ... on the basis of the lineshape", film results named as the distinguishing evidence; p. 6 limits the claim to the states considered, so the conclusion stands with a caveat about the missing fits |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-06 verdict did not follow the one-claim rubric for a partly holding claim | Partially Supported; summary and strongest reading reworded | group_A.md, 06_synthesis.md, claims.json | A-06 | yes |
| 2 | D-08 severity higher than a stated limitation warrants | Minor; moved from issue I-3 to section 4 | group_D.md, 06_synthesis.md, claims.json | D-08 | severity only |
| 3 | The equal-gap s state was said to give the same polarization pattern without noting its A1g slightly above B1g; this also contradicts a Methods p. 16 sentence | Wording corrected; minor point added | group_D.md, 06_synthesis.md | D-06 | no |
| 4 | I-3 said d states are set aside using films under a D-06/D-07 finding | Sentence removed from I-3; covered under D-08 in section 4 | 06_synthesis.md | D-08 | no |
| 5 | Preprint of Ref. 4 misdescribed | Reworded | ref_4.md | none | no |
| 6 | "cuprate pair-breaking peaks fade" was broader than the sources (B1g, underdoped) | Narrowed | 06_synthesis.md | A-06, B-04 | no |
| 7 | Source list, access notes, malformed URLs, χ² precision, citation-verification line | Updated; Ref. 14, C-013, C-014 added | 06_synthesis.md, run.json, citations.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-013 is corrected).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014, the publisher correction to Ref. 2 (synthesis section 6 and the checklist's reference table). No verdict or severity rests on it.
