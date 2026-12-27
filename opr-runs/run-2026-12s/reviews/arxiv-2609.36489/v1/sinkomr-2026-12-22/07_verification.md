# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had the result error or could not open.

Valid: C-001, C-002, C-003, C-004, C-005 (5 sources). Records: all five match on the registry lookup (C-004's reference title differs only in capitalisation and hyphenation; compared by hand). Abstracts of [14], [15], [16], [7] and [33] were re-fetched; [33] is read as its arXiv preprint.

Notes. C-001 is open as an abstract only. "Wedged bottom Pt electrode" is read as a thickness wedge; no full text was reachable to exclude a plan-view taper, so A-02 stays at Medium confidence. C-004 is confirmed only as a study of the same heterostructure; its abstract does not settle what the paper cites it for. Other references of the paper were only record-checked in Phase 1 (some only located by DOI); no verdict relies on them.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-06, B-08 | stripes about 0.24-0.4 ns; reversal for 0.4-5 ns at 1.14-1.21e12 | yes, from an enlarged Fig. 3(c) | about 20 image px per ns, so 5-8 px is 0.25-0.4 ns; continuous band from about 0.45 to 5 ns at about 1.12-1.21e12 | yes |
| B-08, B-05 | window from about 2.3 ns at Hy = 10 mT | yes, from Fig. 3(d) | lower edge of the band is 2.3-2.8 ns depending on Jc | yes (within "about") |
| C-04 | current -6e11 to +14e11; -16e11 to +24e11; 30%, 40% | yes | 2e19 x 50 nm = 1.0e12; 4e11 -/+ 1e12; negative for x < -20 nm (30 of 100 nm); 4e19: -/+ 2e12, x < -10 nm (40%) | yes |
| C-04 | half the (∇J, Jc,0) plane; 50-100 per µm; limit 20 per µm | yes | reversal where Jc,0 < ∇J x 50 nm, the lower triangle of 4e19 x 2e12; 2e19/4e11 = 50 per µm, 4e19/4e11 = 100; 1/50 nm = 20 per µm | yes |
| D-02 | 0.5, 0.14, average 0.25 per µm | yes | w = 2 + x; 1/w = 0.50 and 0.143; ln(3.5)/5 = 0.251 | yes |
| D-03 | J ratio between 1 and about 3.5 | yes | 7 µm / 2 µm = 3.5 (an estimate, stated as such) | yes |
| Methods, Topic 1 | 4e4 J/m3; 73 mT; Dc 1.1 mJ/m2 | yes | 8.0e5 - 7.6e5 = 4e4; 2K/Ms = 73 mT; 4√(2e-11 x 4e4)/π = 1.14e-3 | yes |
| B-04 | 60 mT at 1e12 A/m2 | yes | 1.055e-34 x 0.2 x 1e12 / (2 x 1.602e-19 x 1.1e6 x 1e-9) = 0.060 T | yes |
| D-07 | 1-2e-6 per µm | yes | dx/ds = 1/1e5 µm = 1e-5 per µm, x 0.1-0.2 | yes |

The mirror argument behind C-08, C-09, E-01 to E-03 was rechecked: reflection through xz keeps jx, any x-profile, Hy and interfacial DMI, and reverses mz.

## 3. Quotations

All 33 claim texts were compared with the paper's text: 29 match exactly. A-03, C-02, C-05 and E-03 were not matched by program (interleaved equation fragments, a hyphenated line break, page breaks) and were read by hand: all verbatim. None belongs to a Critical or Major finding. One quotation in the synthesis (on C-07) was a paraphrase in quotation marks and was corrected. Page locations of the claims were checked by page-wise text extraction.

## 4. Consistency

No claim differed between block, synthesis table and `claims.json`, which is built from the registry and blocks. C-08 was rated Supported while its sentence contains "picosecond-scale", which B-06 and B-08 reject; the block and synthesis now say the width wording is judged there.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-06 | "picosecond-scale" means sub-nanosecond | yes (multi-ns band) | none | — |
| B-07 | the claim is joint: the wide-in-width band is narrow in Jc and vanishes with Hy, so the write is still sensitive | partly | severity Major to Minor | p. 2 with Fig. 3(c),(d): the sentence names density, width and field together; the technological conclusion (E-02) does not depend on pulse width alone |
| B-08 | narrow features of tens of ps exist at region edges | yes | none | — |
| C-04 | the paper says the local current density is large at small Jc,0; no conclusion uses this result | partly | severity Major to Minor | p. 3, "despite the small Jc,0, the large ∇J still yields very large current density"; abstract and conclusion (pp. 1, 5) do not use the small-Jc,0 result |
| D-03 | arm current switches, channel current and 2 µm leads do not; [33] establishes the mechanism | yes, in the block and I-2 | none. Partially Supported kept rather than Unsupported: the observed contrast between the two geometries stands without the z-spin attribution (a judgement; Medium confidence) | — |
| D-04 | polarity-dependent reversal and return is the usual demonstration | yes (one cycle, residual streak) | none | — |
| D-05 | cites [33]-[36], where such asymmetry generates z spins | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-07 rated above what it does to any conclusion | severity Major to Minor; moved to minor points; defence added | group_B, synthesis | B-07 | severity only |
| 2 | C-04 rated above what it does to any conclusion | severity Major to Minor; moved to minor points; main problems renumbered | group_C, synthesis | C-04 | severity only |
| 3 | [14]-[16] said to report deterministic "rather than" partial switching; [14] gives about 90% of domains, which is partial | contrast removed; A-02 rests on the width attribution alone; [15], [16] alignment verdicts to Supports | group_A, synthesis, ref_15, ref_16 | A-02 | no |
| 4 | C-08 verdict silent on its width wording | scope stated | group_C, synthesis | C-08 | no |
| 5 | ref_33 said D-03 and D-05 remain Unsupported; D-03 is Partially Supported | corrected | ref_33 | D-03 | no |
| 6 | Mirror argument pointed to C-09 instead of C-08 | corrected | 01_checklist_and_references | — | no |
| 7 | Paraphrase in quotation marks (C-07) | quoted verbatim | synthesis | C-07 | no |
| 8 | Citation verification "partial" although every source relied on was opened | "all" | synthesis, run.json | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those relied on. [3], [24], [37], [38] were not opened and nothing rests on them.
