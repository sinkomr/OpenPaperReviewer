# Verification log

Done in a fresh context: no (this run had no sub-agent tool; the whole method ran in one agent, so Phase 7 was done by the same agent that wrote phases 0-6 and may share its blind spots)
Web access: yes

## 1. Sources

Only sources whose result is error or could not open are listed; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Zafar et al., PRResearch 8, L032024 (2026), paper's [38] | abstract (Crossref) | opened to abstract only; publisher page returned a browser check | none | kept as confirmed at abstract level; used only for what the abstract says (no evidence for lowering of the average symmetry; local distortions matter); no verdict rests on it |
| C-009 | Vale et al., JPCM 31, 185803 (2019), paper's [32] | metadata | could not open | none | status unverified; B-05 notes only the benchmark values the paper cites it for; no verdict rests on it |
| C-010 | Cipelletti et al., PRL 84, 2275 (2000), paper's [59] | metadata | could not open | none | status unverified; E-05 does not depend on it |
| C-011 | Boseggia et al., JPCM 25, 422202 (2013), not cited by the paper | metadata | could not open | none | status unverified; mentioned only as expected related work |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008 (7 sources, full text); C-007 (abstract). Each supporting quotation in `citations.json` was compared with the text file of the source read in this run (two-column text; the quotations are verbatim once the column interleaving is removed). Record checks of the paper's own reference list: 60 identifiers, 58 match, [62] and [63] do not (reported in 06_synthesis.md section 6 as problems in the paper, not in the review).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01, 3.2.1 | T3D 225 vs 227 K at +/-0.03 K is about 47 sigma | 47.1 | (227 - 225) / sqrt(0.03^2 + 0.03^2) | yes |
| C-06, 3.2.2 | rotation 2 beta = 0.372 +/- 0.044 is about 7 sigma from 0.69 | 7.2 | (0.69 - 0.372) / 0.044 | yes |
| C-06 | rotation 2 beta within 1 sigma of 2 beta1 = 0.50 +/- 0.12 | 1.0 | (0.50 - 0.372) / sqrt(0.12^2 + 0.044^2) | yes |
| C-07, 3.2.3 | c-axis beta 0.258 +/- 0.11 is +/-43 percent | 42.6 percent; 2 beta = 0.516 +/- 0.22 | 0.11 / 0.258 | yes |
| C-07 | c-axis 2 beta vs 2 beta1 | 0.06 sigma | (0.516 - 0.50) / sqrt(0.22^2 + 0.12^2) | yes |
| A-05 | powder and crystal TN agree within about 1.8 sigma | 1.76 (using 244 +/- 0.8 vs 240.38 +/- 1.9); the Phase 3 file uses 3.6 K / 2.0 K = 1.8 | (244 - 240.38) / sqrt(0.8^2 + 1.9^2) | yes (rounding) |
| B-03, B-04 | beta1 = 0.25 +/- 0.06 is 1.6 sigma from 3D XY (0.345) and 0.3 sigma from 2D XY (0.231) | 1.58 and 0.32 | (0.345 - 0.25) / 0.06; (0.25 - 0.231) / 0.06 | yes |
| D-01, 3.2.4 | 86-90 percent of g2(1) - 1 sits in the plateau | 90.1 percent (200 K), 85.6 percent (210 K) | (1.0847 - 1)/0.094; (1.0728 - 1)/0.085 | yes (85.6 rounds to 86) |
| D-06 | slow (1 2 0) times 0.9-3 x 10^3 s vs (3 2 -4) 217-658 s: ratio 1.4 to 14 | 1.37 to 13.8 | 900/658; 3000/217 | yes |
| A-03 | Pk1-Pk2 separation 0.08 deg is about 0.0036 A^-1 at Q = 2.56 A^-1 | 0.00357 (small-angle); 0.00348 with the cos(theta) factor, theta = 13.0 deg | 2.56 x 0.08 x pi/180 | yes |
| 05 Topic 1 | reduced temperature at 100 K about 0.59 | 0.59 | (244 - 100) / 244 | yes (earlier text 0.58 corrected) |
| D-08, 3.2.5 | z nu = 0.66-0.79 depending on T3D | not recomputed in this phase; reviewer's rough fit in D-08 on four points | from tau = 217, 361, 400, 658 s at 200, 210, 215, 220 K | cannot be rechecked beyond the scrutiny file; marked "rough" in the text |
| C-04 | rotation 10.6-10.8 deg from SM Table I coordinates | not recomputed in this phase | derived under an assumed Ir site; Low confidence | marked as not used as a basis |

## 3. Quotations

All 48 claim texts in `claims.json` were compared with the extracted text of the paper (and of the supplement) after removing whitespace, hyphens and case. 43 match as one contiguous string. Five do not, for layout reasons, and each was checked in pieces and found in the paper: A-04 and B-08 (a column or line interruption, and a barred-4 character), D-03 (the paper's text extraction flattens the superscripts "10^3" and "10^1" to "103" and "101"; the claim text uses the caret), E-02 (a column break) and E-11 (a column break between "equi-" and "librium"). Locations were confirmed against the section and figure labels. No claim text was altered.

## 4. Consistency

The verdict, severity and confidence of every claim were compared between the Phase 3 files, the synthesis appendix and `claims.json` (the last two are generated from the first through a script, then read). One difference was found and resolved: E-09 had severity Major in the Phase 3 file and the validator required Critical (see section 6). All three now state Critical. The checklist counts in the synthesis (28 depart, 2 comply, 1 not applicable, 1 not enough detail) were recounted from the table of 05_methods.md; the earlier draft text said 26 and was corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-07, E-08 | The Conclusions say the evidence is "suggestive"; the same sample batch is used throughout, and the transition temperatures agree between crystal and powder | yes, in 3.1.1: powder is static and ground, XPCS is magnetic only; agreement of TN does not show causation | none |
| E-09 | The sentence is hedged ("suggest", "possible") | yes, noted in E-09 and 3.1.1; severity follows the rubric's headline rule, and no narrower form of the mechanism is tested | severity set to Critical (see section 6) |
| A-03, B-02, B-03, B-07 | Two-component fits are standard, the intensity subtraction is a common baseline treatment, and the exponents agree with the 2D XY h4 prediction | yes, in 3.2.1: the subtraction removes the point near TN that constrains it, the benchmark in [C-001] was obtained from a TN scan, and the exponent uncertainty overlaps 3D XY | none |
| C-04, C-06, C-08, C-09 | High-energy powder diffraction gives reliable lattice parameters and the rotation follows the expected trend | partly: 3.2.2 separates the lattice parameters (sound) from the oxygen-dependent rotation (no error bars, neutron value differs, Rwp about 15 percent) | none |
| C-05, C-07 | A linear high-temperature baseline is standard and used in [37] | yes, 3.2.3 notes that the baseline is not shown to be insensitive | none |
| D-01, D-02, D-05, D-10 | Raw g2 curves are shown in the supplement and the fits are good | answered: the raw curves are the source of the baseline/contrast numbers used in the finding | none |
| D-03, D-08 | The authors call the assignment "highly suggestive rather than definitive" | yes, quoted in 3.2.5 and in D-03 | none |
| E-01 to E-04, E-06 | The theory is a framework, not a proof | yes, 3.2.6; E-02 claims "a rigorous theoretical foundation" in the paper's wording | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-01 first stated that the g2 plateau was reached only at 220 K; all four (3 2 -4) decays reach a plateau within the window | rewritten with the SM Fig. 9 values (plateaus 1.0847, 1.0728, 1.0039, 1.0021) | 03_scrutiny/group_D.md | D-01 | no |
| 2 | E-03 and E-06 stated what [47] shows and that compressed relaxation requires coupling, which had not been checked | statements removed; E-03 and E-06 now rest on the paper and [C-004], [C-005] | 03_scrutiny/group_E.md | E-03, E-06 | no |
| 3 | 01_checklist: stray text ("Sec. IV.C.2? no: Sec. V.1") and a filler bullet | removed | 01_checklist_and_references.md | none | no |
| 4 | 05_methods draft listed an edge energy of 11.215 keV that is not in the paper | replaced by the values in SM Figs. 2-3 (11.218 and 11.229 keV) and the SM's own explanation | 05_methods.md | none | no |
| 5 | 05_methods draft referred to "Topic 5 of the checklist" and gave a reduced temperature of 0.58 | changed to "claim C-05" and 0.59 | 05_methods.md | none | no |
| 6 | Synthesis draft said 26 checklist items depart | recounted: 28 | 06_synthesis.md | none | no |
| 7 | E-09 was recorded as Major although it is a headline claim registered as Unsupported; the rubric rule gives Critical unless a narrower form of the claim stands | on re-reading, the abstract presents the mechanism as the paper's conclusion and no narrower form is tested by the data, so Critical; the alternative of removing the headline flag was considered and rejected because the abstract states the mechanism. The change was prompted by the validator's check and was made because the rule applies on the merits, not because of the validator | 03_scrutiny/group_E.md, claims.json, 06_synthesis.md | E-09 (severity Major to Critical; verdict unchanged) | severity only |
| 8 | Boseggia et al. was mentioned without a citation id | tagged C-011 and added to citations.json | 01_checklist_and_references.md, citations.json | none | no |
| 9 | "Neel" without accent in ref_50 | corrected to "Néel" | 04_references/ref_50.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error). The statements removed in corrections 1 and 2 were searched for and are gone.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (paper's [32], benchmark exponents for 3D classes; B-05 and B-08 note the cited values only), C-010 (paper's [59], gamma about 1.5 as empirical; E-05 uses [C-004] and [C-005] instead), C-011 (not cited; related work only). C-007 was read at abstract level only. No Critical or Contradicted verdict rests on an unverified source: E-07 and E-08 rest on locations in the paper and on C-006 (full text); E-09 on the paper and C-007 (abstract).

Limits of this verification: single agent, same context as the earlier phases; figure-derived numbers were re-read from the figures only as far as stated in the Phase 3 files; no raw data were available.
