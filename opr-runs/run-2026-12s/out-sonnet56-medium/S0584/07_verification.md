# Verification log

Done in a fresh context: yes (a separate agent with the phase files, the paper and the downloaded sources, without the reasoning that produced them; same model and effort)
Web access: yes (some publisher hosts refused by the network policy)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Zhang et al., Sci. Adv. 2016 | full_text (preprint) | error | other: quotation had the published abstract's "(001)" wording but was attributed to the preprint read, which writes "(100)" | patched: preprint wording and URL; status corrected; A-05 unchanged |
| C-010 | Shull and Wilkinson, 1953 | abstract | error | other: quotation not verbatim (degree signs dropped) | patched; status corrected |

Valid: C-001, C-003 to C-009, C-011 to C-015, C-018 to C-027 (23 sources). C-021 to C-027 were added in this phase: works named in Phase 1, Phase 3 or the ref_3 note without an entry; all have abstracts opened here.

Record lookup: all 25 records match. It was run with a generic client name.

URLs: for C-006, C-009 to C-015 and C-018 to C-020 the recorded doi.org links lead to publisher pages that refused access in this run. Each quotation was matched instead against the abstract in an index record (OpenAlex or Semantic Scholar), and that URL is now recorded. C-004 now gives the arXiv URL where it was read. C-012's quotation now contains the coefficient that B-09 uses.

Reference-list statements (Phase 1): the mismatches for [3], [4], [29], [30], [31], [33] and [45] agree with Crossref records. [31]'s published text was not reached (publisher host refused), so B-06 still rests on the preprint.

arXiv:2311.11401 (full text, Figs. 3 and 4 viewed): no oscillation at 2 mA pulsed, oscillation at 20 mA, in IrMn3 (20 nm)/Py and /Pt, attributed to NMSHE and MSHE, called new; one author in common with this paper. It supports the statements in E-04 and E-07.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-01, I-1 | period about 4.3 kOe | 4.3 kOe | ripple spacing in Fig. 6(a), 56 px at 4x scale, 13 px/kOe | yes (by eye) |
| C-03 | 0.14 Ω on an 8 Ω axis | about 0.15 Ω; 374-382 Ω | 2% of axis | yes |
| D-03, C-03 | 0.6 Ω/K; 0.12 K | 0.60; 0.12 K | (571.7-437.4)/225; 0.07/0.6 | yes |
| E-05, I-1 | 6e4 A/cm2; 3e2; 3e6; w 0.2 µm | 6.3e4; 3.1e2; 2.8e6; 0.22 µm | 1e-4/(w × 16 nm); 2e-4/(1.2 µm × 6 nm) | yes |
| B-05 | HC about 168 Oe | 167.5 | (-229-106)/2 | yes |
| B-07 | plotted curve 1.25 at 50 K, 3 at 100 K | curve reads about 0.78 at 50 K, about 1.1 at 67 K | green pixels of Fig. 2(d); fits 2x+x² with TN about 150 K | **no**: corrected |
| B-07 | stated law 0.75 at 50 K | 0.75; 1.0 at 100 K | 2x-x², TN = 100 K | yes |
| B-08 | E = 2.87e-15 erg; 1.28e-2 | 2.9e-15; 1.29e-2 | -100 ln 0.81 = 21 K; × 1.38e-16; / 2.25e-13 | rounding corrected |
| B-09 | 0.82, 0.89, 6% | 0.817, 0.887, 5.9% | 0.62 T^0.06; 7.6e-6 × 390^1.5 | yes |
| C-04, I-5 | 6.6 Ω, 0.004 Ω, ratio 1690 | same | Fig. 3(d,f); 6.59/0.0039 | yes |
| C-05 | 0.09 Ω, over 20 times 0.004 | 0.089; 22 | 319.477-319.388 | yes |
| C-10 | -2.0, -0.7 predicted; -2.2, -0.6 read | same | -0.05 Ω/kOe × 40, 15; Fig. 4(f) peaks | yes |

## 3. Quotations

All 39 claim texts were matched against paper_raw.txt: 38 exact. A-01 is not matched because "X-ray" breaks across a line; it was checked by hand and is verbatim (Sec. II, p. 3). The E-04 quotations of Sec. II were checked by hand.

## 4. Consistency

claims.json was rebuilt from the registry and blocks; 0 problems. The synthesis table was updated for E-08. No other difference was seen.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 (Critical) | 10 K (Fig. 3) and 300 K (Fig. 6) use the same 0.1 mA, so temperature dependence is shown | no; the block said temperature and current were confounded | block and I-2 corrected; verdict and severity kept: two points, Py null too coarse, no NMSHE/MSHE separation | — |
| E-03 (Critical) | Py and Pt behave differently, as expected for two mechanisms | yes | none | — |
| E-04 (Critical) | Sec. II ties onset to current (none at 0.05 mA in Fig. 4) | yes: different device, coarse axes, and the paper says a study is required | none | — |
| E-05 (Critical) | antiferromagnetic critical currents can be lower (Sec. II, p. 8) | yes: the cited source is NiO/Pd neutron work, and no dynamics are measured | none | — |
| E-07 (Critical) | the preprint is the group's own unreviewed pulsed-current precursor; DC observation is new | partly | answered in the block; kept: priority is claimed for the phenomenon, and no narrower priority claim is shown | — |
| E-08 (was Critical) | the modulation recurs in three field directions, in Py and irregularly in Pt | no; the text said "only one condition shows the effect, once" | verdict lowered to Partially Supported, severity to Major | Fig. 6(a-c) and Sec. II p. 13: the Py period recurs across [001], [011], [010] at 300 K, 0.1 mA, so a narrower reproducibility statement survives; the spin Hall attribution is judged under E-01 |
| E-02 (Major) | Py and Pt traces clearly differ | yes | none | — |
| A-03 (Major) | growth at 570 °C is above the 700 K ordering temperature | yes, in the block | none | — |
| B-06 (Major) | cited to [31] | yes | none | — |
| B-07 (Major) | the fit is only meant near 100 K | yes | numbers corrected; verdict and severity kept | — |
| B-09 (Major) | the Bloch curve follows the points above 100 K | yes | none | — |
| B-10 (Major) | the steep low-temperature rise is real | yes | none | — |
| C-03 (Major) | "maximum current" is the Fig. 3(b) inset, up to about 0.15 mA | no | answered in the block: a V-I check, not an oscillation measurement | — |
| C-05 (Major) | the angular term in Fig. 3(f) shows anisotropy | yes: it is over 20 times smaller than the Fig. 3(e) change | none | — |
| C-07 (Major) | no oscillation is seen at 10 K | yes | none | — |
| C-09 (Major) | worded as "suggesting" | yes: no current series | none | — |
| C-10 (Major) | offsets grow at 300 K | yes: equal to the linear slope | none | — |
| D-06 (Major) | it is a definition: DC bias, no AC drive | yes: the variation is not shown to be self-excited | none | — |
| E-06 (Major) | exchange bias shows uncompensated surface spins | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-07 evaluated the drawn curve with TN = 100 K; it is drawn as if TN were about 150 K | numbers and wording | group_B, 05, 06 (I-9) | B-07 | no |
| 2 | E-08 understated the evidence ("once", "no second device") | rewritten; Partially Supported, Major, Medium; Blocked-by removed | group_E, 06, claims.json | E-08 | yes |
| 3 | E-01 and I-2 said temperature was wholly confounded with current | same-current comparison stated | group_E, 05, 06 | E-01 | no |
| 4 | C-03 inferred a different device from resistance at different temperatures | removed; Fig. 3(b) reply added | group_C | C-03 | no |
| 5 | C-006 was credited with temperature growth not in its abstract | marked as recollection; "explains" softened | group_C, 05 | C-10 | no |
| 6 | E-05 said DC resistance cannot show precession | "does not by itself show" | group_E | E-05 | no |
| 7 | E-07 lacked an answer to the obvious reply | added | group_E | E-07 | no |
| 8 | B-08 rounding | 2.9e-15 erg, 1.29e-2 | group_B | B-08 | no |
| 9 | I-3 joined E-07 and E-08 as Critical; "smallest set" omitted items needed for E-01, E-03, E-07 | I-3 split (a new I-4 added, later issues renumbered); items 1-5 and 7 | 06 | E-07, E-08 | (see 2) |
| 10 | C-002 and C-010 quotations; unopened URLs | see section 1 | citations.json, 04_references | A-05 | no |
| 11 | Sources named without entries | C-021 to C-027 added | citations.json, 01, group_A, group_C, ref_3, 06 | A-02, C-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Limits: the published version of [31] was not reached (B-06 is judged on the preprint); reference-list records described as matching or not found rest on Crossref searches only; statements marked as recollection (B-01, B-06, C-06, C-10) are not verified.
