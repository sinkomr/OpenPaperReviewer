# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole method, including this phase, was run by one agent, as SKILL.md allows. The checks below were done by re-opening each source and recomputing each number rather than from memory, but they are not independent of the reasoning that produced the review.
Web access: yes
Resumed run: no (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Chapman and Hutchinson, PRL 18, 822 (1967) [10] | metadata | could not open | none | kept as unverified; A-04 rests on C-001 (full text), which gives the same value |
| C-003 | Lee and Ramdas, SSC 51, 861 (1984) [37] | metadata | could not open | none | kept as unverified; no verdict rests on its content; C-03's Critical basis is the paper's own data plus C-005 and C-007 |

Valid: C-001, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-014, C-015, C-016, C-017, C-018, C-019 (17 sources). `scripts/verify_citations.py citations.json` reports all 19 records matching their identifiers, with no correction or retraction notice. Each supporting quotation in `citations.json` was compared with the opened text (arXiv full text, publisher page or OpenAlex abstract) and is verbatim apart from flattened sub- and superscripts. C-004 is confirmed only for the statement the review attaches to it (Mn-induced changes across the valence band); the D-05 block says that the specific shift and the values plotted from [38] could not be checked.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 strain | −0.168, −0.482, −0.083, −0.545, −0.722 % | same | (c − arelax)/arelax from Table I | yes |
| A-02 misfit | 0.182, 0.531, 0.088, 0.599, 0.796 % | 0.182, 0.531, 0.088, 0.600, 0.796 | (5.6530 − arelax)/5.6530 | yes |
| A-02 Vegard | 5.6432, 5.6229 Å | 5.6432, 5.6229 | 5.6533 − y(5.6533 − 5.4505) | yes |
| B-10 Mn density | 1.55×10²¹ cm⁻³ | 1.550×10²¹ | 0.07 × 4/(5.653 Å)³ = 0.07 × 2.214×10²² | yes |
| D-04 Γ–X | 1.11 Å⁻¹ | 1.112 | 2π/5.65 Å | yes |
| B-09 E0 spread | 0.034 eV | 0.034 | 1.500 − 1.466 | yes |
| B-06, C-03 offset from GaAs E1 | 0.06–0.12 eV | 0.063, 0.121 | 2.951 − 2.888; 2.951 − 2.830 | yes |
| B-07 annealed Gamma drop | 0.19 eV | 0.189 | 0.531 − 0.342 | yes |
| B-08 interpolated Ga(As,P) E0 at y = 0.11 | ~1.50 eV | 1.504 | 1.458 + 0.6 × (1.534 − 1.458) | yes |
| D-05 shift at y = 0.11 / 0.26 | 0.42 / 0.44 eV | 0.42 / 0.44 | line slope (7.5 − 7.2)/0.15 = 2 eV; 7.2 + 2y − measured | yes (plot readings by eye) |
| D-03 shift of 7-eV feature | ~0.28 eV | 0.28 | 7.28 − 7.0 | yes (plot readings by eye) |
| A-03 TC on annealing | 60→110, 30→70, 27→70 K | same | Table II | yes |

## 3. Quotations

All 36 claim texts in `02_claims_registry.md` and `claims.json` were compared with the paper's text (pdftotext output checked against the page images). All are verbatim. A-02 is the Table I caption, in which the strain symbol (ε⊥) is lost in the extracted text; the quotation stops at "out-of-plane strain". Quotations from the paper inside the scrutiny blocks (for example "because this shift vanishes as we approach 0 eV", "HARPES alone does not conclusively show") were checked and are verbatim and correctly located.

## 4. Consistency

Verdict, severity and confidence were compared between every scrutiny block, the synthesis Appendix A and `claims.json` (`claims.json` was generated from the scrutiny blocks and the synthesis table compared with it by script): no differences. Severity changes made during Phase 3 (C-01 and F-01 from Major to Critical, under the rubric rule that a headline claim with no narrower surviving form is Critical; C-02 was at first kept Major) were made before the synthesis was written and are reflected everywhere. C-02 was then changed from Major to Critical in this phase (correction 5), on the merits of the rubric rule; see below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-03 (Critical) | The SE model in the supplement treats the substrate explicitly, and a Lorentz term is needed beyond the film and substrate E1; the Mn-free y = 0.15 reference shows no such peak. | yes, B-06, C-03, Topic 1: the supplement is unavailable, and at y = 0.15 film and substrate E1 are closer than at y = 0.31, so the reference does not test the case. The verdict is Unsupported, not Contradicted, for this reason. | none |
| C-01 (Critical) | The Mn-free references lack the 2–2.8 eV enhancement, so it is Mn-related. | yes, B-04: the as-grown Mn films are not above the references at 2.5 eV; the difference is with the annealed state. | none |
| E-02, E-03, F-01 (Critical) | SE and HARPES together with known acceptor energies [10, 11] and theory [39] form a consistent picture. | yes, E-01, E-03: consistency is not a measurement of hybridization, and [39] places GaP:Mn in the DBH configuration. | none |
| B-04, B-06 (Major) | "Broad" and "sharp" describe the visible spectra, not fitted widths. | yes: the narrower visual statement is what the Partially Supported verdicts credit. | none |
| B-07 (Major) | Low-y widths have large uncertainties, so nothing contradicts narrowing. | yes: that is why the verdict is Unsupported, not Contradicted. | none |
| D-02, D-03, E-01 (Major) | The paper itself acknowledges that the edge shift is not determined. | yes: the abstract states the shifts without that qualification; the verdict credits the deep-feature shifts. | none |
| D-07 (Major) | The photoemission films were grown on p-type conducting substrates (Sec. II), which removes charging and limits band bending. | partly: the doping of the references and of the substrate, and any photovoltage check at 25 K, are not stated; this is now named in the D-07 basis. | none (confidence kept Medium) |
| C-02, C-04, E-04 (Major) | These are worded as interpretations ("consistent with", "needed to explain"). | yes: C-04 says "demonstrate"; C-02 and E-04 are judged as stated, with the testable version named. | none |
| B-12 (Major) | The fits are in the supplement. | yes: verdict is Cannot Evaluate. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Phase 1 record-check paragraph gave the wrong count of entries run through the script (it omitted [39], whose identifier needed a second query) | Paragraph rewritten with the two runs and 38 matches | 01_checklist_and_references.md | none | no |
| 2 | The Phase 2 note gave 15 headline claims; the registry marks 12 | Corrected to 12 | 02_claims_registry.md | none | no |
| 3 | C-05 described [36] as not discussing DOS near EF, from its abstract only | Reworded to say what its abstract covers and that the full text was not read | 03_scrutiny/group_C.md | C-05 | no |
| 4 | Reference-file quotation of [39] had "(d5 +hole)" and a wrong section | Corrected to "(d5 + hole)", Sec. IV | 04_references/ref_39.md | none | no |
| 5 | C-02 (a headline claim, Unsupported) had been given Major on the reasoning that the observational half of its abstract sentence survives. The validator flagged it. On reflection the reasoning was wrong on the merits: that half is a separate registered claim (B-05, Supported), not a narrower form of C-02, and C-02 itself has no surviving narrower form, so the rubric's rule makes it Critical. The verdict (Unsupported) is unchanged. Its Critical basis is in the paper (Table II, Sec. IV.A p. 7). | Severity Major → Critical; synthesis section 3.1 gains a C-02 finding and 3.2 drops it | 03_scrutiny/group_C.md, 06_synthesis.md, claims.json | C-02 | severity only |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found to be in error). The two unverified sources (C-002, C-003) are marked as such wherever they appear.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 ([10], the ~0.11 eV acceptor energy in GaAs; the same value is confirmed through C-001, so no statement rests on C-002 alone); C-003 ([37], the paper's analogy with II-VI Mn²⁺ internal transitions; the review states only what the source's title shows, and no verdict rests on its content).
