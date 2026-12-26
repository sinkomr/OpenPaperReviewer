# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Checks: the record lookup matched all identifiers (C-004 and C-005 were flagged only because the reference text lacked a year, now added). The quotations for C-001 to C-006 were matched mechanically against copies of the sources downloaded earlier in this run and re-opened here; C-007 against the Crossref abstract; C-008 against its abstract (OpenAlex) and its open-access PDF, which was read in this phase. The publisher page of the reviewed paper was not retried.

The paper's own references [15], [16], [22] and [31] appear in the Phase 1 triage with a record check only; the review rests no statement on them, so they have no citations-table entry and were not re-looked-up.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, synthesis §4 | 15.8 GPa at the 10.2 GPa volume, B0′ = 4 | 15.5 GPa | third-order Birch–Murnaghan, V0 161.9, B0 92.9, V/Z re-read as 142.3 Å³ | yes, within reading error; synthesis now says "about 16" |
| C-04 block | 4.6 GPa at 3.9 GPa; 40.7 GPa at 25.2 GPa (Pnma) | 4.6; 39.4 | same, V/Z 154.8 and 110.6 | yes |
| C-04 | B0′ ≈ −1.2 and 1.2 | −1.0 and 1.3 (rms 0.12, 0.27 GPa) | B0′ alone fitted | yes |
| C-04 block | refit at B0′ = 4: 167, 47; 156, 37 | 167.1, 48.0; 155.7, 38.0 | grid search on V0, B0 | yes |
| Topic 2 table, I-3 | Tc at 90/50/10/1 % | reproduced from the vector curves | extraction script rerun; 13 pressures | no for the 32.8 GPa row (columns shifted by one); corrected |
| Topic 2 | 1 % minus zero: 0.1 to 0.7 K | 0.19 to 0.66 K | e.g. 2.54 − 2.35; 2.96 − 2.30 | no; now 0.2 to 0.7 |
| B-05, I-3 | widths 1 to 2 K | 0.74 to 1.91 K | 90 % minus 10 % per pressure | no; now 0.7 to 1.9 |
| B-05, I-3 | dip 0.32 K (50 %), 0.2 K (10 %), 0.8 K (onset) | 0.32, 0.21, 0.77 | 5.85 − 5.53; 5.37 − 5.16; 6.67 − 5.90 | yes |
| B-04 | midpoint amplitude "half" of onset | 0.78 against 1.32 K (59 %) | 6.31 − 5.53; 7.22 − 5.90 | no; now "about 60 %" |
| I-2 | onsets 0.4 to 0.6 K below Bi, 4.5 to 7.5 GPa | 0.35 to 0.6 K | Bi values re-read from Li et al. Fig. 6 (7.0 to 6.5 K) | yes, as "about" |
| B-10 | Pauli estimate 8.1 T | 8.1 T | 1.84 × 4.39 | yes |
| C-03 | 10 % volume step | 10.1 % | (142.2 − 127.9)/142.2 | yes |
| §7, Topic 5 | Hall data at 16 pressures | 14 | Fig. 4 legends and Fig. 4d points | no; corrected |
| §4 | normal-state ρ about ten times [21] | about 10 | 126 against 12.3 mΩ cm ([21] Fig. 2) | yes |

Figure images looked at again: Figs. 1, 2, 4, 6 and 7, Li et al. Fig. 6, [21] Fig. 2. The slope of the extracted 8.9, 10.4 and 12.3 GPa curves was computed to test the two-step statement.

## 3. Quotations

All 29 claim texts were matched against the text extraction: 13 exactly, 9 as words only (numbers or symbols differ by extraction), 7 not found (C-02, C-04, C-05, C-06, D-03, D-06, E-02). The seven were compared by eye with the extracted text and are verbatim up to symbol, spacing and page-break artefacts. The phrases "possibly associated" (p. 7), "demonstrates" (abstract) and "closely responsible" (Conclusion) are verbatim.

## 4. Consistency

`claims.json` was built from the registry and blocks; `build_claims.py` reports no problems. After the change to B-01, its block, the synthesis table and `claims.json` agree, and the Group B count line was updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | The text says only "possibly associated"; zero-resistance Tc rises across the range where the carrier type changes | no | answered with evidence; Critical kept, because the abstract and conclusion drop the hedge and no narrower relation is shown | — |
| B-01 (Major) | The main transition, with Hc2 of 9.2 and 7.9 T, moves with pressure whatever the upper steps are | partly | verdict raised to Supported, severity removed (was Major) | Fig. 1a,b (main transition at all 13 pressures) and Fig. 1c-f (field dependence and Hc2 far above Bi-III's about 4 T). The claim says only that the crystal's superconducting feature is modulated; the Bi question bears on the onset values, kept under B-02 and B-04 |
| B-02 (Major) | The number is the plotted onset, stated as an onset | yes | none: a headline value from a partial upper step with no criterion must be narrowed | — |
| B-04 (Major) | The midpoint also rises and peaks at 10.4 GPa, where the transition is a single step | no | answered with evidence; severity kept, since zero resistance does not rise and 7.22 K is an undefined onset | — |
| B-05 (Major) | Two maxima remain at 50 % and 10 % | yes | none: the dips are 0.2 to 0.3 K against widths of 0.7 to 1.9 K, one run shown | — |
| C-02 (Major) | The sentence is hedged ("could be fitted", "apparently") and Fig. 2b shows a good fit | partly | answered in the block: the abstract and Fig. 7 state Pnma without the hedge | — |
| E-02 (Major) | The offset lies within the difference between cells and temperatures | yes | none: the offset is not quantified in the paper | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The 10.4 GPa transition was said to fall in two steps, with its 7.22 K onset from the upper step | Only 4.5 and 8.9 GPa show a separate step; 10.4 GPa is one broad transition | 00, group_B, 06 | B-01, B-04 | no |
| 2 | B-01 lowered for attribution that does not affect the claim as written | Supported, no severity; issue I-2 retitled and limited to B-02 and B-04 | group_B, ref_bi, 05, 06, claims.json | B-01 | yes |
| 3 | "Tc does not respond" at the Hall sign change, although zero-resistance Tc rises 2.30 to 2.98 K there | "No feature in Tc is resolved", with the values | group_E, 06 | E-01 | no |
| 4 | "No density of states at EF" although Fig. 5 plots PDOS | PDOS is plotted but not compared with Tc | group_E, 05, 06 | E-01 | no |
| 5 | Paper's hedge on the Lifshitz link not reported | Added, with the unhedged abstract and conclusion | group_E, 06 | E-01 | no |
| 6 | Bi comparison at 10.4 GPa gave only the 8 K branch | Both branches (about 6.5 and 8.2 K) given | group_B, 06 | B-04 | no |
| 7 | 32.8 GPa row of the Tc table shifted by one column | 3.13, 2.61, 2.21, 1.93 | 05 | B-05 | no |
| 8 | Numbers: widths, 1 %-to-zero range, midpoint amplitude, Hall pressure count | See section 2 | group_B, 05, 06 | B-04, B-05 | no |
| 9 | New peaks described as starting after the 10.4 GPa maximum, although the onset of the transition is only bracketed by 10.2 and 10.9 GPa | Bracket stated | group_E, 06 | E-02 | no |
| 10 | "No spectrum at 10 GPa" for a claim worded "after 10 GPa" | Nothing between 0 and 20 GPa is shown | group_C, 06 | C-06 | no |
| 11 | C-008 recorded as abstract only although an open copy exists | Full text read; also noted that Fig. 2b shows the fit with its difference curve | citations.json, 06, group_C | C-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of C-001, C-003 to C-006 were not opened; preprints were read.
