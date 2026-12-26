# Verification log

Done in a fresh context: yes
Web access: yes

Order of work: `verify_citations.py` on `citations.json` (14 matches, 1 without identifier; the two "title not found" notes for C-001 and C-007 are MathML in the record titles, checked by hand and fine), then `build_claims.py --paper … --write` (29 of 34 claim texts matched exactly, 5 not matched: see section 3), then reading, then repair, then the same scripts again and `validate_review.py` last.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Straquadine, Ikeda & Fisher, PRX 12, 021046 (ref. 46) | metadata in Phase 4 | error (Phase 4 said no arXiv version exists) | other | An arXiv version exists (arXiv:2005.10461v2, same title, authors and DOI) and was read in full text in Phase 7. Its abstract supports D-05. Phase 4's access statement corrected in `04_references/ref_46.md`; D-05 confidence raised Low to High; status confirmed. |
| C-010 | Fiebig et al., JOSA B 22, 96 (2005) | metadata (no abstract in Crossref) | could not open | — | Stays unverified; it is only a benchmark for an ad hoc checklist item (SHG practice). |
| C-015 | Johnson, Contact Mechanics (1985) | none | could not open | — | Stays unverified; the Hertz formulas were recomputed (section 2). |
| C-019 to C-022 | paper's refs. 39, 17, 43, 48 | metadata | could not open | — | Added in Phase 7 because the review names them as relied on or "not opened"; unverified. C-019 (ref. 39) is not used for any finding (the structure was taken from ref. 38). |

Sources the review had not entered in the table and which Phase 7 added after opening them: C-016 (ref. 44, SHG on a polar metal, full text; supports A-05), C-017 (ref. 27, abstract; supports D-07 and E-02), C-018 (ref. 45, full text; supports the 90° polar twin topology in A-07). Sources upgraded after reading: C-006 (the saved page is the full article), C-011 to C-014 (abstracts read via Crossref).

Valid (record, quotation and use checked): C-001 (quotation "electrical resistivity becomes as low as approximately 0.02 Ω cm during the cooling process" found verbatim in the arXiv text of ref. 38; carrier density "~1019 cm-3 at 300 K", "persists even at 650 K", "polar lattice displacement along the a axis" also found; lattice parameters a = 4.5861 Å, b = 13.9979 Å read, Table 1 of ref. 38), C-002 (quotation in r25), C-003, C-004, C-005 (Crossref abstract), C-006, C-008, C-009, C-011 to C-014, C-016 to C-018. In all 16 of the 22 sources are confirmed (C-001 to C-009, C-011 to C-014, C-016 to C-018, with C-007 listed above) and 6 remain unverified (C-010, C-015, C-019 to C-022).

Two statements about sources that were not supported by what was opened and were softened: "[6] and [15] … detected by piezoresponse" and "nN–µN tips of tens of nm radius" (B-04, D-04, D-06 blocks, `ref_6.md`): the abstract of [6] and the abstract of [47] give neither readout nor tip size; PFM readout and µN tip force were confirmed for [15] only (full text); the rest is marked recall.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07 / I-1: Hertz peak pressure, R = 1 µm, 10 µN | 0.6–2.7 GPa (a ≈ 40–90 nm) | 0.58 (E* = 10 GPa) – 2.68 GPa (100 GPa); a = 91 / 42 nm | a = (3PR/4E*)^(1/3); p0 = (6PE*²/π³R²)^(1/3) | yes |
| same, 100 µN | 1–6 GPa | 1.25 – 5.78 GPa | same | yes |
| same, stress at r = 3.5 µm for 10 µN–1 mN | 0.4–40 MPa | 3P/(2πr²) = 0.39 – 39 MPa | p0(a/r)² = 3P/(2πr²), independent of E* | yes (order-of-magnitude scaling; the surface normal stress of a point load is zero outside the contact, so it is an indicator, as the review says) |
| same: ratio to 0.2 GPa | 5–500 times smaller | 200/39 = 5; 200/0.39 = 510 | | yes |
| same: factor 10 in load | p(3.5 µm) × 10, p0 × 2.2 | 10^(1/3) = 2.15 | | yes |
| D-01, Table 1 arithmetic | +1.9 meV (+12 %), −1.1 meV (−7 %) | −14.5 − (−16.4) = +1.9; 1.9/16.4 = 11.6 %; −17.5 − (−16.4) = −1.1; 6.7 % | Table 1 values −0.0145, −0.0175, −0.0164 eV/f.u. checked on p. 15; ±2.0 kbar = ±0.2 GPa | yes |
| D-02 variant splitting | ≈ 3.0 meV/f.u.; 0.12 k_BT | 17.5 − 14.5 = 3.0; 3.0/25.85 = 0.116 | | yes |
| D-03 linear extrapolation | ΔH → 0 at ≈ 1.7 GPa | 16.4/1.9 × 0.2 = 1.73 GPa | | yes |
| B-06 Rayleigh limits | 0.37 µm (NA 0.9) to 0.67 µm (NA 0.5) | 0.61 × 0.55/0.9 = 0.373; /0.5 = 0.671 | | yes |
| D-04 dielectric relaxation time | 2×10⁻¹⁴–2×10⁻¹² s | τ = ε0 ε_r ρ: ρ = 0.05 Ω cm, ε_r = 10 gives 4.4×10⁻¹⁴ s; ρ = 0.2 Ω cm, ε_r = 100 gives 1.8×10⁻¹² s | | no (lower end 4×10⁻¹⁴ s for the stated ρ range; corrected in the D-04 block; no verdict depends on it) |
| A-01 / Fig. 1b, ρ(300 K) | 0.05–0.2 Ω cm; 5–20 times 10 mΩ cm | Read from `fig1b2-09.png` on the log axis (0.1 at y = 358 px, 0.2 at 257, 0.04 at 497, 0.02 at 603): at 300 K the upper branch is ≈ 0.19, the middle ≈ 0.12, the lowest ≈ 0.04–0.05 Ω cm; the lowest value on the plot, at 440–490 K, ≈ 0.02 Ω cm; no curve reaches 0.01 | pixel-to-decade scale ≈ 350 px per decade | yes (lowest branch 0.04–0.05; the review's 0.05 is at the edge of the ±10 % reading uncertainty) |
| B-06 / Fig. 4c φ values | line I: baseline 85° (left), 97° (right), minimum 30° at 2.4 µm; II ≈ 73°; III ≈ 91°; width at half depth 0.4–0.5 µm | Read from `pg-12.png`: I baseline 85°/98°, minimum 30°; II minimum 73°; III minimum 91°; half-depth crossings 35–40 px at 85.6 px/µm = 0.41–0.47 µm | | yes |
| A-09 (new) | a vs b/3 | [38]: a = 4.5861 Å, b = 13.9979 Å; b/3 = 4.666 Å; a/(b/3) = 0.983 | | the review's earlier reading of "3a < b" as a conflict was wrong (see section 6) |

## 3. Quotations

Compared with the paper text: all 34 claim texts (script: 29 exact, 5 not matched) and every double-quoted passage in all review files, tested against both the paper and the text of ref. 38 after removing hyphen line breaks and spacing.

The five claim texts the script could not match are line-break hyphen artefacts of the PDF text, checked by hand and verbatim in the paper: A-07 ("CDW-\ninduced"), A-09 ("pseudo-\ntetragonal"), B-01 ("wedge-\nshaped"), B-04 ("write/erase-\nlike"), D-07 ("strain-gradient-\ninduced"). Locations of the quotations behind the Major findings were checked by page: "strongly suggests" (p. 4), "upper bound" (p. 4), "not simply a topographic artifact" (p. 4), "do not uniquely isolate" (p. 6), "force-controlled" (p. 6), "structural damage" (p. 6).

Not verbatim, corrected: group A, A-07 block, the quotation "in the insulating limit this axis would host a spontaneous polarisation" (the paper has a semicolon after "limit"); `05_methods.md`, "tripled along b" (the paper has "tripled along the b axis"). The B-03 block quotes the opening of "near the previously written wedge-shaped domain" (truncated, kept). The remaining unmatched quotations are the review's own phrases or the reference quotations, which were matched against the reference texts (r25, r26, r6, r15, r38) separately: the recorded quotations of C-001 to C-006 and C-008 are verbatim up to subscripts and hyphen breaks.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks after the corrections (34 claims). Differences found between blocks, synthesis and the first `claims.json`: none before the corrections; after the corrections the synthesis tables (Appendix A, B) were updated for A-09 (Unsupported/Minor to Supported/none), B-07 (Major to Minor), D-05 (confidence Low to High) and the citation rows.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 / I-2 (write/erase) | The abstract says "write/erase-like"; the body claims only that stimulation "can induce, suppress, or redistribute" contrast; the second indentation removed a line, which is what "erase-like" means. | Partly: the review gave the narrower form but not the reply. | answered with evidence; Major kept | p. 4, "can induce, suppress, or redistribute CDW-induced polar-domain contrast" is the narrower form the review says stands; the abstract and the conclusions ("we demonstrate mechanically induced reconfiguration") state the stronger form without it, so the headline has to be narrowed. Reply added to the B-04 block. |
| B-04 / I-1 (reconfiguration of polar domains) | The wedges lie along the twin-wall direction (p. 5, 45° from a and b; Figs. 1c, 6a); the main text reports the SHG contrast reversal in the wedge (p. 4) and the SEM check (p. 4). The review wrongly says the main text has no SHG in the wedge. | No (the review said "no SHG … in the main text"; the text does describe the result). | answered with evidence; wording corrected; Major kept | SHG and SEM data are in Supp. Figs. S8 and S6 (not supplied); a rotated or damaged region could also change SHG contrast; the abstract's "reconfigures these domains" is stated as fact. |
| B-07 (inference "strongly suggests") | The sentence is hedged; the 55–65° change is large; the lines are at 45°, the twin direction; photoelastic birefringence cannot rotate the axis of a strongly anisotropic crystal by 60° at the review's own far-field stresses (0.4–40 MPa); the paper concedes it cannot isolate the mechanism. | No: the review listed photoelastic birefringence as an alternative with no estimate, and asserted that damage lines "would give narrow lines at 45°" without a source. | severity lowered (Major to Minor) | p. 4 ("strongly suggests"), p. 5 (lines at 45° to a and b), p. 6 ("do not uniquely isolate either contribution"; "will be required"); Fig. 4c, Table 1. The conclusion survives as written once the caveat (no independent probe of the polar axis in the main text) is stated; the stronger claims are carried by B-04 and E-01. |
| E-01 ("establish … domain engineering") | The discussion itself says only that stimulation "can modify CDW-induced polar-domain contrast" and that force-controlled experiments are needed (p. 6); the abstract's "establish" is a summary. | Yes (the E-01 block already says the hedge is not carried to the abstract and conclusions). | none | p. 6 and p. 7 (conclusions: "we demonstrate mechanically induced reconfiguration"; "extend … to a relatively conducting CDW semiconductor"): the limitation is stated in the body but the abstract and conclusions go on to ignore it, so the rubric's "at most Minor" exception does not apply. Major kept. |
| Hertz estimate (used in I-1) | The paper gives no load; the estimate depends on an assumed load and modulus, and the SEM shows no cracks in the wedges (not in the contact zone). | Yes: stated as my calculation with assumptions and "a hypothesis, not a finding". | none | Appendix C and I-1 item 1; B-07 block ("sensitivity"). |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Phase 4 said no arXiv version of ref. 46 exists; D-05 rested on the title alone | arXiv:2005.10461 found and read; C-007 confirmed (full text); D-05 confidence Low to High; ref_46 file corrected | `citations.json`, `04_references/ref_46.md`, `03_scrutiny/group_D.md`, `06_synthesis.md` | D-05, D-04 | confidence only |
| 2 | A-09: "3a < b" and "tripled along the b axis" were read as a conflict with "a and b sufficiently close"; with the cell tripled along b, 3a < b means a is slightly shorter than b/3, and ref. 38 gives a = 4.5861 Å and b = 13.9979 Å (b/3 1.7 % above a) | Block rewritten; verdict Unsupported (Minor) to Supported (none); counts, methods and synthesis updated; C-001 used for A-09 | `03_scrutiny/group_A.md`, `05_methods.md`, `06_synthesis.md`, `citations.json` | A-09 | yes |
| 3 | B-07: photoelastic alternative offered without an estimate; the assertion that damage lines would run at 45° had no source; the 45° alignment with the twin walls (p. 5) was not weighed; the SHG result in the wedge, described on p. 4, was said to be absent from the main text | Alternatives rewritten; defence added; severity Major to Minor; I-1 re-headed and an answer paragraph added; B-07 listed in the Minor section | `03_scrutiny/group_B.md`, `06_synthesis.md` | B-07 (also text of B-04, E-01) | severity only |
| 4 | "Piezoresponse readout" and "nN–µN tips of tens of nm" attributed to refs. 6 and 47 whose abstracts say neither | Wording tied to what was opened; [15] full text confirms PFM and µN tip force; recall marked | `03_scrutiny/group_B.md`, `03_scrutiny/group_D.md`, `04_references/ref_6.md`, `04_references/ref_15.md` | B-04, D-04, D-06 | no |
| 5 | D-04 dielectric relaxation time lower bound 2×10⁻¹⁴ s | 4×10⁻¹⁴ s for ρ = 0.05 Ω cm, ε_r = 10, with the arithmetic | `03_scrutiny/group_D.md` | D-04 | no |
| 6 | Two quotations not verbatim | Corrected (section 3) | `03_scrutiny/group_A.md`, `05_methods.md` | — | no |
| 7 | Sources the review relies on or names without table entries (refs. 27, 44, 45, 39, 17, 43, 48); several benchmarks only at record level | Entries added (C-016 to C-022); C-011 to C-014 abstracts read and set confirmed; C-006 set to full_text | `citations.json`, `06_synthesis.md`, `03_scrutiny/group_A.md`, `group_D.md`, `group_E.md` | A-05, A-07, D-07, E-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (the "no arXiv version" statement for ref. 46 survives only as the recorded Phase 4 error in `ref_46.md` and in this log; "conflicts with the paper's own cell convention" no longer appears).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Fiebig review; the SHG tensor-analysis expectation in the checklist, P-21/P-22, A-06), C-015 (Johnson; the Hertz formulas, recomputed here from the standard expressions), C-019 to C-022 (refs. 39, 17, 43, 48; the structural background of A-07/A-08 is taken from ref. 38 instead, and D-06 rests on three opened sources of four). No Critical severity and no Contradicted verdict exists, so none rests on an unverified source. Severity changed: B-07 Major to Minor. Verdict changed: A-09 Unsupported to Supported. Confidence changed: D-05 Low to High.
