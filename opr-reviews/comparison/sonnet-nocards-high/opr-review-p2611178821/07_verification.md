# Verification log

Done in a fresh context: no (the run had no sub-agent tool, so phases 0 to 7 were done by one agent in one context, which was compacted once; the checker therefore remembers why sentences were written, and the checks below were made mechanically wherever possible)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Fisher, Weichman, Grinstein, Fisher, Phys. Rev. B 40, 546 (1989), paper's [34] | metadata | could not open | paywalled; record matches Crossref only | marked unverified; used only to say that [34] is the dirty-boson reference; no verdict rests on it (C-03) |
| C-010 | Lee, Wang, Kivelson, Phys. Rev. Lett. 70, 4130 (1993), paper's [69] | metadata | could not open | abstract withheld by publisher | marked unverified; used only to note the 7/3 exponent is attributed to it; the 7/3 value itself was confirmed in C-003 (C-07) |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). No source was found misattributed, unsupported or nonexistent. Each stored quotation in `citations.json` was compared with the fetched text (normalizing whitespace and Unicode forms); one (C-004) was not verbatim at first, and it was corrected (see section 6).

Also noted: the reference-record check of the paper's own list (69 DOI references and [64]) matched in all but two entries ([71], [72]) which differed only in apostrophe spelling of "Feigel'man". The records of the paper's references [7] and [50] carry correction notices; these references are background citations on which no claim here rests and the notices were not opened.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, C-05, synthesis | Rc/RQ = 0.617 (0.62) | 0.6167 | 3980 / 6453.2 | yes |
| RQ | h/4e^2 = 6453.2 Ohm | 6453.2 | 25812.807 / 4 | yes |
| B-06, D-07, D-08 | 6.8 kOhm is 5% above h/4e^2 (1.05 RQ) | 1.0537 | 6.8 / 6.4532 | yes |
| C-01 | crossing 4.05 kOhm | 0.628 RQ | 4.05 / 6.4532 | yes (consistent with 0.62 within reading error) |
| E-01/E-02 heating | 0.16 nW at 200 nA, 4 kOhm | 1.6e-10 W | (2e-7)^2 x 4e3 | yes |
| C-06 | window 3.7 in T gives factor 1.8 in T^(1/2.3) | 1.76 | 3.67^0.435 | yes |
| C-06 | 1/(z nu) = 0.43 | 0.4348 | 1 / 2.3 | yes |
| C-13/C-14 | tilt of 4.3 deg gives Bperp of 0.345 T if B-parallel is 4.6 T | 4.30 deg | arcsin(0.345/4.6) | yes (conditional on the in-plane critical field being about 4.6 T, which the paper does not give) |
| C-02 | Bc 0.345 T is about 10% below 0.38 T | 9.2% | (0.38 - 0.345) / 0.38 | yes |
| A-07 | Ic 85 nA in text versus 55 to 57 nA peaks | 35% lower | (85 - 56) / 85 | yes |

## 3. Quotations

Every claim text in `claims.json` (53 claims) was compared with the extracted paper text by a script that normalizes whitespace, hyphenation and ligatures (`work/.../gen/build.py`). Two were adjusted after the first pass (A-02, ending trimmed at a page-number break; D-06, a missing "T = " restored) and one (F-02) could not be matched in the plain extraction because the extractor interleaves equation text, so it was checked by eye against the layout-mode extraction of page 8, where the sentence is contiguous. Locations (section, page, figure) were spot-checked for the headline claims against the paper text and figures. The citation quotations in `citations.json` (C-001 to C-008) were checked against fetched text; C-009 and C-010 have no quotation. All quotations are within 40 words and claim quotations within 60 words.

## 4. Consistency

Appendix A of `06_synthesis.md` and the headline table were generated from `claims.json`, and the scrutiny blocks in `03_scrutiny/` were generated from the same data, so verdict, severity, confidence and tier are identical in all three by construction. The verdict, severity and confidence lines in each scrutiny block were also compared with `claims.json` by a script run at the end of Phase 7 (53 of 53 blocks), and the Appendix A rows were compared with it too; no differences were found. Prose in `06_synthesis.md` sections 3, 4 and 9 was read against the table.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-04 (Critical) | The paper says T* is the onset of a deviation from metallic behaviour, found at the same temperature at several fillings and at 1 T, and uses the cuprate pseudogap analogy; the wording is "suggests", not proof. | yes: the scale is a few-percent resistance minimum with 1 K error bars, no pairing-sensitive probe is shown, and the density-wave reading the paper itself gives is not excluded (B-01) | none; the claim text says "we observe distinct temperature scales for the pairing", which is stronger than the hedged wording elsewhere |
| C-05 (Critical) | The crossing is reproduced on other contacts, in-plane and with doping (Supplement Notes 3, 4, 7), and the text says Rc is not strictly universal; a bosonic SIT predicts Rc of order RQ and the data give 0.62 RQ. | yes: the supplement could not be read and is reported as such (C-09, C-10, C-13); but the main-text value equals the normal-state resistance, and the reproductions listed share the same device family and filling, so they cannot separate the two; [C-003] states the same coincidence in the weak-disorder limit | none; the verdict is on the abstract's unqualified "universal"; the review records that the supplement might change this and says what would settle it |
| G-01 (Critical) | "Establish" summarizes four lines of evidence, not one; and phase fluctuations are the natural reading of a T* well above Tc. | yes: two of the four are Unsupported and the other two Partially Supported; no direct stiffness or phase probe | none |
| C-04 (Major) | A temperature-independent crossing with scaling and Rc of order RQ is the standard bosonic signature. | yes (Topic 6): the same features occur for fermionic localization with a weakly disordered normal state, and [C-001] reads similar data as Anderson localization | none |
| D-08 (Major) | 6.8 kOhm is within 5% of RQ and stable over 0.3 to 0.06 K at 1 T. | yes: the value is a local maximum in the filling dependence, so closeness to RQ at one filling is not quantization | none |
| E-02 (Major) | The 200 nA dissipation is only 0.16 nW and the resistance is flat in T from 60 mK to 5 K. | yes (Topic 7): a temperature-independent resistance equal to the normal-state value is what breakdown of superconductivity also gives; electron temperature is not measured | none |
| C-08, C-14, D-02, D-04, D-05, D-10, E-03, F-01, F-03, F-06, G-02, G-04, B-01, B-05 (Major) | Each is stated as a model-consistent interpretation, with caveats written in the paper. | yes, in each claim block, with the alternative reading and what would settle it | none |
| A-07 (Contradicted, Minor) | The 85 nA may be the critical current at a different temperature or field than the peaks plotted. | partly: the text gives no such condition, and the peak positions in three figures agree at 55 to 57 nA; the claim is rated Minor because nothing depends on it | none |

No finding was lowered in this pass: each reply was already addressed in the claim block or methods topic.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | High-temperature feature at nu = 2.5 described as a peak | re-described as a shoulder or weak maximum | `02_claims_registry.md`, `03_scrutiny/group_A.md`, `group_B.md`, `claims.json` | A-01, B-01 | no (the verdicts were assigned after the re-reading) |
| 2 | In-plane zero-bias peak values misread | corrected to 4.4 kOhm at 6 T and 5.5 kOhm at 7 T | `03_scrutiny/group_C.md` | C-12 | no |
| 3 | Fig. 1f values misread | corrected to 8 to 9 kOhm for the 2 T and 4 T curves at nu of 3.6 to 3.8 | `00_extraction.md`, `03_scrutiny` | A-01 context | no |
| 4 | Phase 1 note on the number of record-check entries and correction notices | corrected (69 DOI references; [7] and [50] notices) | `01_checklist_and_references.md` | none | no |
| 5 | Field ranges in ref_64 and the magic-angle wording were stated too firmly | softened ("1.5 to 1.6 degrees") | `04_references/ref_64.md`, `00_extraction.md` | G-03, A-04 | no |
| 6 | Claim blocks over 350 words (A-02, B-01) | trimmed | `03_scrutiny/group_A.md`, `group_B.md` | A-02, B-01 | no |
| 7 | Claim text A-02 and D-06 not verbatim | trimmed at the page break (A-02); "T = " restored (D-06) | `claims.json`, `03_scrutiny` | A-02, D-06 | no |
| 8 | Methods Topic 9 wording on Fig. 4b versus Fig. 3a too strong | softened | `05_methods.md` | A-07 | no |
| 9 | Synthesis draft stated that the paper gives a heating estimate at 200 nA; it does not (the estimate is this review's own) | reworded in the synthesis (Topic 1 and "practices done well") | `06_synthesis.md` | E-02 | no |
| 10 | Stored quotation for C-004 was a paraphrase joining two phrases of the abstract | replaced by the verbatim fragment "We construct a theory of quantum fluctuatons in a regular array of small superconductive islands of size d connected via low-resistance tunnel contacts" (the source's spelling) | `citations.json` | F-02 (source still confirmed) | no |
| 11 | Tilt of about 4.3 degrees stated as if it were a fact | made conditional on an in-plane critical field of about 4.6 T, as in C-13 | `06_synthesis.md` | C-14 | no |

No verdict, severity or confidence was changed to satisfy the validator. The validator was run at the end of Phase 6 and reported only the missing `07_verification.md` and the generic warning that `method.modified` is true, for which `prompt.md` records the modified instructions.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (there is none) and no remaining statement that the paper itself gives a heating estimate.

One deviation from the work rules: a temporary file was written once to `/tmp/reg_tmp.md` (outside the work folder). It contained only text generated in this run and was deleted at once. Nothing was read from outside the allowed folders.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Fisher et al., the paper's [34]) supports only the statement that [34] is the dirty-boson reference for an Rc of order RQ (C-03, Supported, where the verdict rests on the paper's own numbers); C-010 (Lee, Wang, Kivelson, the paper's [69]) supports only the attribution of the 7/3 exponent (C-07, C-08), and the value 7/3 itself was confirmed in C-003. No Critical or Contradicted verdict rests on either. The correction notices on the paper's references [7] and [50] were not opened.
