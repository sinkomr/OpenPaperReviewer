# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error. Could not open:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Valdivia et al., PRB 91, 224424 | metadata | could not open | | kept as unverified; no finding rests on it |
| C-007 | Journal version, PRB 109, 045142 | metadata | could not open | | added to the table; used only for the notices line |

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records of C-001 to C-007 match by DOI (verify_citations.py). The recorded quotations were matched against the arXiv full texts saved by the earlier phases, and the statements on lattice parameters, Cu valence, disorder, stripe blocks and Fe1.1−zCuzTe lattice constants were checked in those texts. The benchmark sources of the core checklist cards are not used by the review.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-2 | intensities 39, 31, 20, 6 and 2.8, 5.5, 3.7, 2.2 | same | read from Fig. 14a,b at 300 dpi | yes |
| D-01, I-2 | ratios 0.07, 0.18, 0.19, 0.36 (about fivefold) | 0.072, 0.177, 0.185, 0.367 (5.1×) | 2.8/39, 5.5/31, 3.7/20, 2.2/6 | yes |
| C-02, I-3 | about 3% larger in-plane d | 2.8% | 2/1.945 = 1.028 | yes |
| D-02 | 12–18 Å and 3–9 Å against 43–86 Å and 19–42 Å | same | Fig. 14c,d | yes |
| B-02 | 84 Å against 170 Å | 84 Å, 169 Å | a = 3.82 Å, κ = 0.0051: a/(2√2πκ), a/(√2πκ) | yes |
| B-02 | 18 Å | 17.9 Å | κ = 0.024 | yes |
| E-01 | √2a × 3√2a, two cells of area 3a² | 6a² | (1,−1) and (3,3) translations for q = (1/3,1/3) | yes |

The printed formula a/(√2πκ) was confirmed on an enlarged crop of p. 4.

## 3. Quotations

All 34 claim texts were matched against paper.txt. The extraction had lost fractions and radicals in several quotations (for example "( 31 , 13 )" for (1/3, 1/3), "&" for ≳, and a missing √ in B-02); these were restored in the registry and blocks. 25 match exactly; B-01, C-01, C-04, C-07, D-01, D-04 and E-01 match as words only because of those symbols and were checked by hand; B-04 and B-05 are split by page layout in the text file and were checked by hand. All are verbatim.

## 4. Consistency

No difference between blocks, synthesis table and claims.json after the changes below (claims.json is built from the blocks). The synthesis header's "pending" citation line was filled in.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-02 (Major) | The claim is only that positions "suggest" Fe-Cu order; the superstructure appears with Cu, not with interstitial content; the paper calls its structures candidates | no | verdict Partially Supported → Supported; severity Major → none | Abstract ("suggest"); Table I (x = 0.55 and x = 0.25 both y = 0.20, only the former has the superstructure); Sec. III.F ("candidate"). The review's own strongest reading, Fe-Cu order as a plausible origin, is what the abstract says. The lack of an intensity test stays in I-1 |
| C-08 (Major) | Each spot is elongated along its own wave vector in every zone; a single fourfold domain would give both types one shape | no; the review offered radial broadening, which Fig. 10a,e rules out, and called the elongation radial | verdict Unsupported → Partially Supported; severity Major → Minor | Sec. III.D and Fig. 10a,e. Independent correlations of two modulations are still not excluded, hence not Supported. Minor because neither the abstract nor the Sec. IV summary uses twofold symmetry, so the headline claims and conclusions stand |
| E-06 | Both candidates for FCT II contain ladders (Sec. III.F) | no; the review set "not uniquely identified" against the ladder statement and left this sentence out | answered with evidence: the five-structure set is not tested against intensities or other orderings. Severity kept | — |
| D-01 | Both signals absent at x = 0.25, present from 0.42; intensities need not be proportional | partly | answered in the block and I-2; kept Major (headline claim that survives as co-occurrence) | — |
| C-05 | Sec. III.C says "suggest"; the phase appears and grows at high x | yes: the abstract states the Cu content without the hedge, and no composition is measured | none | — |
| D-04 | The Fig. 12 model reproduces the positions and temperature-dependent selection | yes: positions on the FCT III lattice are not checked and other samples were not examined | none | — |
| E-05 | SS4 and SS2 lie on the hull and match the periodicities; wording is "suggest" | yes: candidates were chosen for the periodicity, with no spins, interstitials or disorder | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Garbled fractions and symbols in claim quotations | restored from the PDF | 02, 03_scrutiny | B-01, B-02, C-01, C-02, C-04, C-05, C-07, C-11, D-01, D-04, E-01 and others quoted with these symbols | no |
| 2 | E-02 rated below what its hedged wording needs | block, synthesis I-1, tables | 03 group_E, 05, 06 | E-02 | yes |
| 3 | C-08 block: elongation described as radial; alternative ruled out by Fig. 10 | block rewritten; I-4 moved to the minor list | 03 group_C, 06 | C-08 | yes |
| 4 | E-06 and I-1 omitted that both FCT II candidates contain ladders | added | 03 group_E, 06 | E-06 | no |
| 5 | "Differences of about 1 meV" among five structures was loose | replaced by the SS3 offset of about 1.5 meV stated in Sec. III.F | 06 | E-05 | no |
| 6 | Journal version missing from the sources | added as C-007 | 06, citations.json | — | no |
| 7 | Reply to D-01 not recorded | added | 03 group_D, 06 | D-01 | no |
| 8 | Citation status and citation line not filled in; "All 61 DOIs" sentence unclear | filled and reworded | 06, run.json | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (comparison of Growth C resistivity with earlier work, A-03, judged from the replotted curves); C-007 (that a journal version exists and carries no notice in its Crossref record).
