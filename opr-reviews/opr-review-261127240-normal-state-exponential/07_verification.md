# Verification log

Done in a fresh context: no. The tool this run executed in exposed no sub-agent facility to this agent, so the whole method (phases 0-7) ran in one agent, as SKILL.md allows; the verification below was done by the same agent that wrote the review. This is a fresh (not resumed) run: the output folder did not exist at the start.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Benhabib et al., Publisher Correction, Nat. Phys. (2020) | metadata | could not open beyond title page | none | kept as unverified; used only to report a notice on a background reference |
| C-013 | Maeno et al., PRL 81, 3765 (1998) | metadata | could not open (publisher page not reachable) | none | kept as unverified; F-05 does not rest on it (basis is the paper and C-001) |
| C-014 | Hayano et al., PRB 20, 850 (1979) | metadata | not opened | none | kept as unverified; E-02 rests on the paper's Fig. 6(b) and an explicit calculation |
| C-015 | Yaouanc and Dalmas de Réotier (2011) | none | not opened (book) | none | kept as unverified; no verdict rests on it |
| C-016 | Bobowski et al., Condens. Matter 4, 6 (2019) | metadata | not opened | none | kept as unverified; A-03 is Cannot Evaluate on the paper's own missing SI |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012 (11 sources). Each was re-opened from the downloaded copy and its quotation in `citations.json` was compared with the source text: all match (C-008's "Hc2kc" is the text-layer rendering of Hc2∥c; C-012's quote keeps the arXiv abstract's LaTeX). Records: C-001 matches the v1 record as cited by the paper; C-004, C-005, C-008 were read in arXiv versions whose titles match the published titles (C-004's arXiv title adds ", and magnetic order").

`verify_citations.py` on `citations.json`: 14 matches, 1 no identifier (C-015, a book), 1 mismatch: C-002 on year, because the arXiv API returns the v1 record (2025, v1 title) for arXiv:2512.24585 while C-002 is the v2 posted on 10 Dec 2026 with a new title; the v2 PDF was opened at https://arxiv.org/pdf/2512.24585 and its title page reads "arXiv:2512.24585v2 [cond-mat.supr-con] 10 Dec 2026", so the entry is correct. Titles flagged as "not found" for C-008, C-010, C-012 and C-013 differ only by MathML markup in the Crossref record and were compared by hand.

Record check of the paper's own reference list (Phase 1): `verify_citations.py` on 59 identifiers, 58 matches; the one "mismatch" ([17]) arose from the review's ASCII spelling "Romer" in its input file and is not an error in the paper.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 gaps | 0.37, 0.44, 0.26 K; 4-7 × fit error | 0.37, 0.44, 0.26; 6.2, 7.3, 4.3 | Tc − TΛZF from Table I; divided by 0.06 K | yes |
| C-02 combined uncertainty | ≈0.09 K | 0.092 K | √(0.06² + 0.07²) | yes |
| C-03 ratios | ≈1.4, 1.4, 1.5 | 1.42, 1.41, 1.52 | (0.044−0.017)/(0.033−0.0145); (0.062−0.031)/(0.041−0.019); (0.053−0.012)/(0.039−0.012), values read from Fig. 3 | yes |
| A-04 margins | 6, 8, 13.5 mT | 6.0, 8.3, 13.5 | 80 − 74.0, 80 − 71.7, 80 − 66.5 | yes |
| B-07 star positions | (1.35, 1.04), (1.40, 1.17), (1.48, 1.08), (1.51, 1.17) K | same | 300-dpi render; x: 1.0 K at px 513, 1.5 K at px 877; y: 1.5 K at px 147, 1.0 K at px 513; star centres (768, 484), (806, 389), (863, 455), (884, 389) | yes |
| E-02 field width | ≈0.04 mT; decoupling at 10-25 × | 0.042 mT; 12-24 × | 0.036 µs^-1 / 0.8516 µs^-1 mT^-1; 0.5/0.042 and 1/0.042 | yes |
| F-04 concentration | ≈950 ppm | 954 ppm | a = 0.75 × 0.04 = 0.03 µs^-1; ΔB = 0.0352 mT; n = ΔB / (3.80 × 10^-7 × 9.274 × 10^-24) = 1.0 × 10^25 m^-3; Ru density 2/(3.87² × 12.74 Å³) = 1.05 × 10^28 m^-3 | yes (order of magnitude; prefactor recalled, see synthesis Appendix C) |
| G-03 slopes | −0.29(5) vs −0.24(2) K/GPa | as in C-003 | quoted from the source | yes |

## 3. Quotations

All 43 claim texts in `claims.json` were compared programmatically, in four-word chunks, with a reflowed text layer of the PDF (`pdftotext` without layout, end-of-line hyphenation removed). 39 matched in full; the four flagged chunks (A-03, C-03, D-02, F-01) were inspected by hand and break only at page or column boundaries ("performed / at 10 mT", "However, / the ratio", "uncer- / tainty", "stops / approximately"); the quotations are verbatim. Hc2∥c is written with its superscript restored, as noted at the head of the registry. Locations were checked against the PDF pages.

## 4. Consistency

The verdict, severity, confidence and tier of every claim in the synthesis table were compared programmatically with `claims.json` (which is generated from the registry and the scrutiny blocks): no differences. Group summaries add up to 22 Supported, 10 Partially Supported, 3 Unsupported, 8 Cannot Evaluate, matching Appendix A.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| G-01 (M1) | The claim says only "cannot, by itself"; one class of crystals in which the same ZF signature has a normal-state counterpart is enough to show the signature is not unique. | yes, in G-01: the counterexample is accepted for crystals with TΛ < Tc; but the signature the TRSB case relies on is onset at Tc that tracks Tc, and no counterexample to that signature is shown. The narrower form stands, hence Partially Supported, Major. | none |
| C-06, C-08 (M2) | Matching onsets within 0.07 K in three samples cannot be coincidence; and since TΛ rises with field above 80 mT, TΛ(0) ≤ TΛ(80 mT), consistent with the ZF value. | yes, in C-06: the three-sample match is credited as strong circumstantial evidence; the extrapolation rests on two fields and the channel's 2-K plateau itself grows with field, so identity is inferred, not measured. | none |
| F-08 (M3) | "Most natural" is a ranking, and Sec. IV.B lists the alternatives openly. | yes, in F-08: the ranking is not backed by a discriminating measurement, and E-03 shows that one of its supports (static low-temperature fields) is not established. Severity Major kept because it is a stated conclusion of Sec. V. | none |
| E-03 | The LF data at 50 mK and 1 K are "compatible" with static fields, as Sec. III.D says. | yes, in E-03: the sentence judged cites the 2 K data for a statement about the developed state, and the low-T LF data are non-monotonic and inconsistent with ZF at the lowest field. | none |
| C-05 | The TF 80 mT data do decrease slowly above TΛ in all samples. | yes, in C-05 (corrected during writing to say the drift is visible in all three samples, comparable to scatter). | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-06 block described the 65 mT curve of sample A as departing from the 80 mT curve; Fig. 4(a) shows it is the 60 mT curve, while 65 mT stays close | reworded with the values read from Fig. 4(a) | 03_scrutiny/group_A.md | A-06 | no |
| 2 | B-03 literature sentence attributed n values to the wrong citation ids | rewritten to cite C-001's Fig. 2 caption (n = 3.9(27) free; n = 4 fixed) | 03_scrutiny/group_B.md | B-03 | no |
| 3 | C-05 said the slight decrease of ΛTF above TΛ was visible only in sample B | corrected: a slight drift is visible in all three, comparable to scatter | 03_scrutiny/group_C.md | C-05 | no |
| 4 | E-03 "would settle it" proposed an LF scan in a field above Hc2, which would itself decouple the fields | replaced by a ZF/low-LF scan on a crystal with Tc suppressed below TΛ without a field | 03_scrutiny/group_E.md | E-03 | no |
| 5 | G-04 said Refs. [24]-[26] were not opened; their abstracts were then read | literature paragraph rewritten with C-010 to C-012; C-012 added to basis | 03_scrutiny/group_G.md | G-04 | no |
| 6 | Synthesis described Ref. [30] by its authorship overlap, which is about people, not content | phrase removed | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error). No tier, verdict or severity was changed to satisfy the validator.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (notice on background Ref. [21], reported in Phase 1 only); C-013 (Ref. [52], mentioned as an alternative under F-05, which is Cannot Evaluate on the paper's missing Fig. S3); C-014 and C-015 (Refs. [36], [37], named in E-02, whose verdict rests on Fig. 6(b) and an explicit calculation); C-016 (Ref. [31], named in A-03, Cannot Evaluate on the missing SI). No Contradicted verdict or Critical severity exists, and no Major finding rests on an unverified source.
