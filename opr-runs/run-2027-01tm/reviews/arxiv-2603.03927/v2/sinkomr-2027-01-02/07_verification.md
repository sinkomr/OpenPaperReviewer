# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-001 | Zhou et al., PRL 130, 086201 (2023) | abstract (arXiv text; results passages on width also read) | error | unsupported | patched in place: effect persists at about 72 nm but is not exactly quantized; A-02 re-judged |

Valid: C-002 to C-011 (10 sources). Records of C-001 to C-010 were looked up with `verify_citations.py` (C-004 differed only because the reference gave no year; added). C-011 (ref. 10) was added here because a cosmetic point rests on its title; its record and abstract were read. C-003 was re-fetched from the publisher page and the quotation found. C-006: the 4.8 eV value was read from the label in Fig. 2b; the recorded quotation was replaced by that figure's caption. C-005: quotation replaced by one giving both values.

Critical or Major findings rest on the paper itself and on C-001 and C-003. References the paper cites and the review does not rely on (record-checked in Phase 1) have no entry.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01; synthesis §2 | Table I: all 45 configurations correct | 45 configurations, 90 values, 0 mismatches | six-terminal single-channel Landauer-Büttiker solve, both field signs | yes |
| E-04; synthesis §4 | dashed lines at about 0.98 (3e) and 0.95 (3f) h/e² | 0.979 and 0.955 | 600 dpi render, value = (zero row − line row)/(pixels per h/e²): (4616.5−4453)/167; (5573−5413)/167.5 | yes |
| F-04 | ξ = 0.098 nm (4 eV), 0.089 nm (4.8 eV) | 0.0976, 0.0891 nm | ħ/√(2 m Φ) | yes |
| D-03; methods topic 3 | 0.987 h/e² is about 340 Ω low; range 0.4-2%, about 100-520 Ω | 336 Ω; 103-516 Ω | (1 − r) × 25812.8 Ω | yes |
| E-01, E-03, I-2 | "at least 2%", "about 2% below" for both s3 plateaus | 1.4% (before), 2.0% (after) | 1 − 0.986; 1 − 0.980 | no: corrected |
| E-05 | s3-A slit about 0.1 µm against 10 nm tabulated | about 0.1 µm | dark line about 15 px against a 77 px, 500 nm bar in Fig. S3d | yes |

## 3. Quotations

All 31 claim texts were matched against `pdftotext` output with `build_claims.py --paper`: 28 exact, 2 as words only (E-05, F-04), 1 not found (D-05). D-05 was checked by hand (p. 7; broken by a line-end hyphen) and is verbatim. F-04 was checked by hand (pp. 9-10). E-05 is a row of a table set as an image; checked on a render of p. 25. Claim texts of the four Major findings (E-03, F-03, G-01, G-02) were matched.

## 4. Consistency

No claim differed between its scrutiny block, the synthesis table and `claims.json` on arrival. After the A-02 change all three were updated and `claims.json` rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03 (I-1) | All cuts used one recipe, shown to go through on s3-B and a test flake (Figs. S6-S8, methods p. 18); the s2 slits are visible optically | yes, in I-1 | none; Major stands: transport cannot tell a severed from an unsevered chiral ring, and no depth data exist for s2 or s4 | — |
| E-03 (I-2) | Same device keeps its plateau with a through-cut on one chiral path; s2 and s4 multi-terminal data agree; the dip near 4.5 T is outside the Chern regime and unchanged by cutting | partly | answered with evidence in the E-03 block and I-2 (dip no longer counted against the comparison); Major stands: "strong evidence" rests on one two-terminal pair with a changed gate voltage and no Rxx | — |
| G-01 (I-1) | Three slit devices, several configurations, one through-cut verified; p. 10 states the scenarios it cannot separate | yes, in I-1 and F-05 | none; Major stands: the p. 10 limitation concerns bulk coexistence, not severing or the mildness of the slit geometry | — |
| G-02 (I-3) | "Chern insulators" means quantum anomalous Hall insulators (p. 1), so photonic work is no precedent; the cuts are about 10 µm long and hundreds of nm wide | no | answered with evidence: the photonic precedent no longer counts against "first"; Major stands on "extreme" (passage width not given, no approach to failure) and on an unsurveyed priority claim | — (verdict and severity unchanged) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-001 described as showing that QAH quantization survives at about 72 nm; it reports Ryx about 0.95 h/e², Rxx about 0.19 h/e² | "effect persists, no longer exactly quantized" | 01, 03 A/D/G, 04 (Zhou), 06, citations.json | A-02, D-01, G-01, G-02 | A-02 only (row 2) |
| 2 | A-02 judged Partially Supported, partly on row 1; the other related work (narrowed bars, photonics) is not the comprehensive test the sentence says is lacking | Supported, no severity; missing citations kept as a note | 03 A, 06, 05 note, claims.json | A-02 | yes: Partially Supported (Minor) to Supported |
| 3 | G-02 and I-3 treated the photonic result as overlooked prior work against a claim the paper words for QAH insulators (p. 1) | reframed as related work | 03 G, 06 | G-02 | no |
| 4 | s3 plateaus both said to be 2% low | 1.4% and 2.0% | 03 E, 06 | E-01, E-03 | no |
| 5 | Sub-h/e² dip listed against the before/after comparison without saying it is outside the quantized range and unchanged by cutting | stated | 03 E, 05, 06 | E-03 | no |
| 6 | Synthesis reference section named only refs. 35 and 22 as read in arXiv versions (29 was too) and did not list ref. 10 as opened | wording fixed | 06 | — | no |
| 7 | Ref. 10 title point had no citation entry | C-011 added | citations.json, 03 A, 06 | A-03 | no |
| 8 | Quotations for C-005 and C-006 did not show the value used | replaced (section 1) | citations.json | E-02, F-04 | no |
| 9 | Citation verification line said partial; every source the review relies on is confirmed or corrected | all | 06, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. C-001 remains in use only for the corrected statement.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources in `citations.json`. Limits: C-001, C-002, C-004 and C-007 to C-011 were read at abstract level, C-003 as far as the publisher page shows, several as arXiv versions; the published version of the reviewed paper was not opened.
