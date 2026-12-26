# Verification log

Done in a fresh context: no. This tool session had no sub-agent facility, so the whole method (phases 0-7) ran in a single agent and Phase 7 was done by the agent that wrote the review. The method allows this, but it means the checks below were made by a checker that remembers the reasoning. Where a check could be done mechanically (verbatim quotations, identifier matches, verdict consistency) it was done by script.
Web access: yes

## 1. Sources

`scripts/verify_citations.py` was run on `citations.json` (9 sources): 9 matches (first author, year and title agree with the identifier record; no notices on any record). Every source was opened as recorded in the table (six full text, three abstract), and the supporting quotation was checked against the fetched text (the two-column Sacepe text was re-extracted without layout mode to test the quotations).

Sources with a result other than valid:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| (none in citations.json) | | | | | |
| paper ref [66] | Lee and Ramakrishnan 1985 (the paper's citation for WL suppression) | abstract | could not open full text | n/a | recorded in `04_references/ref_66.md` as Could not access; C-007 is used only for interaction effects being a standard ingredient, which the abstract states |
| paper ref [34] | Fisher et al. 1989 | metadata | could not open | n/a | not used as a basis for any verdict (`ref_34.md`) |

Valid: C-001 to C-009 (9 sources). Abstract-only sources C-005, C-006 and C-007 are used only for what their abstracts state; no Contradicted or Critical verdict rests on an abstract alone (the Hall tension drawn from C-006 is recorded only in C-09, a Minor Unsupported claim).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, B-07, C-03 | RQ = h/4e² = 6453 Ohm | 6453.2 Ohm | h = 6.62607e-34 J s; 4e² = 4 x (1.602177e-19)² = 1.02678e-37; ratio 6453.2 | yes |
| C-02, C-03 | 3980 Ohm = 0.617 RQ | 0.6168 | 3980 / 6453.2 | yes (paper's 0.62 correct) |
| B-06, B-07, C-17, C-18 | 6.8 kOhm = 1.05 RQ | 1.054 | 6800 / 6453.2 | yes |
| B-07 | the two 'quantum' values differ by 1.7 | 1.71 | 6800 / 3980 | yes |
| C-18, C-07, C-17 | in-plane insulator peak ~5.5 kOhm = 0.85 RQ | 0.852 | 5500 / 6453.2 (5.5 kOhm read from Fig. 3b at 7 T) | yes (value read from figure, approximate) |
| A-03 | Tc 1.2 K vs TBKT 1.05 K: about 12% | 12.5% | (1.2 - 1.05) / 1.2 | yes |
| C-01 | Bc 0.345 T vs figure marker ~0.375 T: about 8% | 8.0% | (0.375 - 0.345) / 0.375 | yes (marker read from Fig. 2b, approximate) |
| C-04, C-05 | FTS window 0.3-1.1 K is a factor of 3.7 | 3.67 | 1.1 / 0.3 | yes |
| D-01, D-09 | Ic ~ 85 nA vs peak ~55 nA; 200 nA is 3-4 times the peak | 1.5; 3.6 | 85/55; 200/55 | yes (peak read from Fig. 3a at 220 dpi) |
| E-06, D-07 | Pauli estimate ~2.2 T for Tc = 1.2 K; 4.6 T is about twice | 2.23 T; 2.06 | 1.86 T/K x 1.2 K; 4.6 / 2.23 (coefficient is a recalled textbook value, marked as such) | yes |
| C-08 | Hall resistance of order 0.6 kOhm at 1 T for n ~ 1e12 cm^-2 | 624 Ohm | B/(n e) = 1 T / (1e16 m^-2 x 1.602e-19 C) | yes (order-of-magnitude estimate, marked as my own) |
| C-17 | Fig. 3e: 1.7 x Rc = 6.8 kOhm, consistent with Fig. 3a | 6.77 kOhm | 1.7 x 3.98 | yes |

## 3. Quotations

All 53 claim texts were compared with `paper.txt` by script after normalising hyphens, spacing, math-italic glyphs and the Greek nu: all match, with these editorial points: (i) the PDF text separates math symbols from their subscripts (for example "Rc", "RQ", "zνB"), which are written here as plain letters; (ii) E-02 uses ellipses to skip the superscript "coh" and the formula symbols that the PDF extraction displaces from the sentence; (iii) C-13 and B-03 were corrected during this phase to include "T =" and "T*" omitted from the first draft. The review's quotations from the paper in the scrutiny files (Sec. I and II.B hedges, the puddle sentence, the Zeeman sentence and others) were checked by script. Quotations from outside sources were checked against the fetched text (steiner, mahapatra, sacepe, efetov, feigel'man) and all match. Figure locations were checked against the rendered page images (pp. 15-18); text locations are given by section and page from the extracted text and were not re-checked against page images.

## 4. Consistency

`claims.json`, the scrutiny blocks, the registry and the synthesis Appendix A were all generated from the same data file, so verdict, severity and confidence agree by construction. A script comparing every row of Appendix A (tier, verdict, severity, confidence) and every scrutiny block (verdict, severity, confidence) with `claims.json` found no differences for all 53 claims. C-01 was changed from Supported to Partially Supported (Minor) during Phase 3 after zooming into Fig. 2b (the crossing marker was at ~0.375 T, not the quoted 0.345 T); the registry, scrutiny, `claims.json` and synthesis all show the final verdict.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-03 (pairing at 6 K unsupported; Critical) | The text says 'suggests a scenario'; the 6 K scale is also where the dynamic regime and log dependence end, so the pairing scale is corroborated by several features. | yes: those features are all resistive and end where field-dependence ends (Topic 2, 4; B-03 internal); Sacepe says preformed pairs are hard to identify by transport | none; but wording of the abstract ('we observe distinct temperature scales for the pairing') is stronger than the body's 'suggests', so Critical stays for the abstract claim |
| B-04 (Critical, blocked by B-03) | Two scales do show the fragile degree of freedom is the phase. | yes: two scales also arise from a BKT-limited Fermi liquid; no stiffness shown | none |
| C-03 (universal Rc; Critical) | The abstract says 'universal' in the sense of equal across field direction and doping; the body hedges. Rc is the same in two transitions and two field directions (SM). | yes: the SM data are not supplied; equal Rc with different exponents argues against universality class (C-16); Rc equals the normal-state resistance (Fig. 2a); other materials differ [C-001, C-003] | none |
| E-07 (pair survival unsupported; Critical) | Four independent features (ln T, ZBA, Hall, convergence) together give the bosonic picture; no single one needs to be decisive. | yes: each is non-specific with a named alternative and a source [C-004, C-008, C-006]; independence is weak because they share the same device and the same normal-state resistance | none |
| F-01 (Critical, blocked by B-03, E-07) | 'Establish' means within the framework the paper builds, consistent with the data. | yes: compatibility is not establishment; related device assigns a different mechanism [C-002] | none |
| C-05 (zv; Major) | The collapse is good, and zv matches published InOx (2.3) and the theory 7/3. | yes: no uncertainty reported; Steiner reports error and fixed-exponent comparison; spread 0.6-2.4 [C-003] | none |
| C-06, C-07, C-12, D-03 (Major) | The cited models include phase fluctuations and Coulomb effects; the authors do not say they are unique to pairs. | yes: the same models are normal-electron theories; the paper uses them as support for pairs | none |
| C-18, B-07 (Major) | The abstract says 'nearly quantized', hedged; 5% from RQ is close. | yes: coincidence at one filling with the resistance maximum; in-plane 0.85 RQ; Rc differs | none |
| D-09, D-10 (Major) | 200 nA is far above Ic yet dV/dI is flat in T up to 6 K, which heating would not give. | partly: a flat-in-T plateau up to ~6 K can also arise if the bias power sets the electron temperature above the bath temperature; the review makes no heating estimate and says one is needed | verdicts kept; D-10 already Partially Supported |
| E-01, E-02, E-04 (Major) | The Supplement contains the fits; the main text claims only qualitative agreement. | yes: E-03 is Supported; E-02 is Cannot Evaluate; E-04 ('powerful evidence') is what is not earned | none |
| E-06, D-07 (Major) | Pauli limit is violated in this material, so Zeeman is not pair breaking. | yes: Mahapatra says the same, with a spin-triplet speculation; this argues against Zeeman depairing, not for a phase mechanism | none |
| B-02, F-02 (Major) | B-02 says only 'can be attributed'; F-02's 'clean' is judged by absence of an insulating Mott gap and a robust zero-resistance state. | yes: both rated Partially Supported, narrower form stated | none |
| D-01 (Contradicted, Cosmetic) | Ic may be defined by a different criterion (onset of nonlinearity) in the Supplement. | yes: the review states this possibility; confidence Medium | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | First Crossref hit for ref [32] (Chen et al., Nature 636, 342) was a different, 2018 PRB paper | Identified the correct DOI (10.1038/s41586-024-08227-w) via OpenAlex and re-ran the check | 01_checklist_and_references.md | none | no |
| 2 | C-01 initially judged Supported; Fig. 2b zoom shows marker at ~0.375 T vs quoted 0.345 T | Re-judged Partially Supported (Minor) and recorded the figure/text discrepancy | registry, scrutiny, claims.json, synthesis | C-01 | yes (Supported to Partially Supported), on the merits |
| 3 | B-03 quotation of the Fig. 1b caption omitted "T*" | Quotation corrected | 03_scrutiny/group_B.md | B-03 | no |
| 4 | C-13 claim text omitted "T =" | Text corrected to verbatim | registry, scrutiny, claims.json | C-13 | no |
| 5 | E-02 text reproduced a formula with displaced superscripts | Rewritten with ellipses | registry, scrutiny, claims.json | E-02 | no |
| 6 | E-02 and E-01 cited [72] as 'ref_72' rather than as C-009 | Replaced by citation id C-009 | scrutiny, citations.json | E-01, E-02 | no |
| 7 | Sacepe statement in C-07 attributed 'bosonic' character to the quotation about preformed pairs | Restricted to preformed Cooper pairs as the source says | scrutiny group C | C-07 | no |
| 8 | Section locator of two quotations in ref_71 and ref_40 was approximate | Replaced by the section headings found in the sources | 04_references | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error; no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the nine sources the review relies on. Paper references [34] (not opened) and [66] (abstract only) are recorded as not assessed; no statement in the review rests on them.
