# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so, as SKILL.md allows, the whole method (phases 0–7, including this verification) was run by one agent. To make up for this in part, every source was re-opened or re-queried in this phase, and the quotations were checked by script against the paper text rather than from memory. The run was not resumed: the output folder did not exist at the start.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Büttiker, PRB 33, 3020 (1986) | metadata | could not open | none | keep as unverified; used only as the benchmark of ad hoc checklist item P-25; no verdict rests on it |
| C-011 | Xing, Sun, Wang, PRB 77, 115346 (2008) | metadata | could not open | none | keep as unverified; used only as the benchmark of P-25; no verdict rests on it |
| C-012 | Crossref record of the published version of the reviewed paper | metadata | could not open (record only, by nature) | none | keep as unverified; supports only "no notice found" |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (abstract; it supports only the narrow statement attached to it), C-007, C-008, C-009 (9 sources). All 12 records were re-checked with `scripts/verify_citations.py citations.json`: 12 matches, no notices. Each supporting quotation was compared with the opened text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-07 | α0 = 0, β0 = −0.5, γ0 = −1 | same | tA1/2 − tA2 = −0.5 + 0.5; tA1/2 = −0.5; 2tA2 = −1 | yes |
| A-07 | α ≈ 0.056 from Fig. 1(e) | 0.056 | (0.088 − 0.070)/2 / 0.4² = 0.009/0.16 | yes |
| App. A check | decay factor 0.15, w0 = 0.3, εA = 1 | same | 2.3 − 4·0.5 = 0.3; 0.3/2 = 0.15; −2(−1) + 2(−0.5) = 1 | yes |
| A-03, B-05 | side gap ≈ 0.21 | 0.21 | 2 × min|E| = 2 × 0.105 (reviewer's (010)-slab run) | yes |
| B-02 | first three layers 0.973 | 0.973 | 0.832 + 0.104 + 0.037 | yes |
| D-04, Topic 3 | Weff = 99; 20 % change in Weff moves σxy by ≈ 15 % | 99; 16 % | 80 + 2·10 − 1 = 99. With σxx = 0.8, σxy = 1: ρxx = 0.8/1.64 = 0.488, ρxy = 0.610; rescale ρxx by 80/99 → 0.394; σxy = 0.610/(0.394² + 0.610²) = 0.610/0.527 = 1.157 | yes (≈ 15–16 %) |
| D-08, Topic 5 | Lz = 20 ≈ 2.7ξ | 2.74 | 20/7.3 | yes |
| C-07 | hinge ≈ 4ξ from bottom in Fig. 2 | 4.1 | 30/7.3 | yes |
| D-13 | Γφ/2 up to 0.5 ≫ EF − EQBT | 0.5 vs 0.025, 0.065 | 1/2; 0.01 − (−0.015); 0.05 − (−0.015) | yes |
| Synthesis | verdict counts 42 / 2 / 1 | 42 / 2 / 1 | counted from claims.json | yes |

The reviewer's own model calculations (Topic 1) were run twice on grids of 31 × 31 and 61 × 61 and agreed to four decimals.

## 3. Quotations

All 45 claim texts in `claims.json` were compared by script with the pdftotext output of the paper, after normalizing whitespace and symbols and splitting at ellipses. 44 matched exactly. B-01 differs only by text-extraction artefacts of the summation sign and superscript ("P l C(l)" and "e2 /h" in the extracted text); it was checked against the rendered page 4 and is verbatim. Locations were checked against the page images. Quotations from sources in `04_references/` and `citations.json` were checked against the opened texts; the citation markers inside the C-008 quotation were replaced by an ellipsis.

## 4. Consistency

Verdicts, severities and confidences were compared across the group files, the synthesis Appendix A and `claims.json` (generated from a single table, then compared with the group files by eye): no differences. The registry has 45 entries, the same as the scrutiny files and claims.json. All 14 headline claims in the registry appear in the synthesis Section 9.

## 5. Defence pass

There are no Critical or Major findings. The three Minor findings were tested anyway.

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-12 (σxx not shown for robustness runs) | σxx was computed and is finite; it was omitted for space. | yes: the verdict concerns what is shown, and the review notes the statement is plausible from Fig. 4(c) | none |
| D-13 (σxx origin at low E) | The bottom QBT is gapless and metallic by construction, so σxx must come from it; Fig. 5(d) with bottom-only probes still quantizes σxy. | yes: the review agrees an intrinsic metallic sector exists (D-07 Supported) and limits the finding to the size of σxx at E ≤ 0.05; Fig. 5(d) concerns σxy, not σxx | none |
| E-06 (SnTe route) | The sentence says "suggest", and the paper lists the caveats itself (helical hinge modes; projection of the exchange term). | yes: the strongest reading credits the hedge; the finding is only that the combination is not modelled | none |
| A-02 note (Fig. 1(b) colours) | Panel (b) may use a colour bar signed the other way. | yes: recorded only as a labelling inconsistency affecting no conclusion | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-08 gave the tested thickness as "about 2.6ξ"; 20/7.3 = 2.74 | changed to "about 2.7ξ (Lz = 20)" | 03_scrutiny/group_D.md | D-08 | no |
| 2 | C-008 quotation contained citation superscripts run into the text | replaced them by an ellipsis | citations.json | E-04, E-06 | no |

Final sweep: no source was marked as an error, so none needed to be removed from the phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 and C-011, the benchmarks of ad hoc checklist item P-25 (the standard use of Büttiker dephasing probes); C-012, the published record, for "no notice found". No verdict rests on any of them.
