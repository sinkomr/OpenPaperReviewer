# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 13 of 13 records match. For C-001 and C-008 the script did not match the title string (formula markup); both compared by hand and agree. C-002 carries an Author Correction (recorded in Phase 1, author name only).

Quotations: for C-001 to C-004, C-006, C-007, C-009, C-011 and C-012 the recorded quotation was found in the saved copy of the source. C-005, on which a Critical finding partly rests, had been read as an abstract only; in this phase the OSTI submitted manuscript was found and its relevant passages read. It supports the use made of it; access raised to full_text. C-008 and C-010 remain abstract only and support only the limited statements attached to them.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Galluzzi et al. 2019 | metadata | could not open (not read) | none | stays unverified; D-05 holds for any coherence length of a few nanometres |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-08, I-2 | ratio about 170 (Fig. 1(k)) | 174 | 0.63 S × 276 Ω | yes |
| C-08, I-2 | ratio about 22 (Fig. 1(j)) | 22.3 | 0.21 S × 106 Ω | yes |
| C-08 | 1.6 Ω against 138 Ω | 1.59 Ω; 138 Ω | 1/0.63 S; 276/2 | yes |
| I-1 | slopes about 0.9 and 1.4 Ω | 0.87, 1.43 Ω | 1/1.15 S; 1/0.70 S | yes |
| C-03, I-5 | 2.6 to 9.5 nm | about 2.7 to 10 nm | dotted lines of Fig. 3(g) on the log axis (10^-2.56 and 10^-1.99 µm) | yes within reading; text updated |
| E-07, E-08 | θK triples between 5 and 2 K | 3.1 | 2.55 / 0.83 (Fig. 5(g)) | yes |
| F-04 | 1.6e4 and 2.8e4 times e²/h | 1.63e4, 2.84e4 | 0.63 and 1.1 S over 3.874e-5 S | yes |
| B-06 | factor 2.6 | 2.60 | 276/106 | yes |
| B-01 | ratios about 1.7 and 2.0 | 1.70, 1.97 | 6.8/4.0; 11.4/5.8 | yes |
| E-09 | currents about 0.17 to 0.6 mA | 0.17 to 0.63 mA | 0.15 mV × 1.1 S; 1.0 mV × 0.63 S | yes |
| E-09 | TKerr scale comparable to 0.8 mV | 0.86 meV | kB × 10 K | yes |

Figure values behind Critical and Major findings were looked at again on Figs. 1, 3, 4 and 5 and agree.

## 3. Quotations

All 47 claim texts were matched by script against the paper's text. Not matched or matched only as words: A-02, B-03, C-01, E-01, E-03, E-06, E-09, F-02, F-03, F-05. The misses come from dehyphenation at line breaks, superscript asterisks and split formulae. C-01, E-06 and F-02 were compared by hand with the abstract and the Sec. III page and are verbatim; so were the others. E-09 held a stray asterisk before TKerr, which belongs to a neighbouring line of the extraction; removed.

## 4. Consistency

No differences between blocks, synthesis table and `claims.json` after the changes below (`claims.json` rebuilt from registry and blocks).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 | The four-probe trace stays superconducting past the jump and the slopes are finite, so this is not simply a critical current; AC and DC agree | no | verdict lowered (Contradicted to Unsupported); severity stays Critical | Fig. 3(b): V1 stays near zero to about 0.2 mA while V2, V3 jump at about 0.17 mA. So the paper's data do not prove switching; they also do not exclude a switching element at a contact, so the claim is not shown |
| C-08 | The excess is the new boundary mechanism, with many channels (Discussion, p. 11) | yes (C-08, F-04): a channel count does not lift the factor-2 bound for one contact | none | — |
| D-04 | Source held fixed, drain moved, in two devices; rough edges give a peak | yes (I-3): the drain interface changes too; the edge-drain observation is D-03 (Supported) | none | — |
| E-05 | The window does not smear below 5 K, unlike Andreev spectra | yes (I-1): a switching window is not Fermi-broadened; the flat behaviour is E-04 | claim text trimmed to the decoherence clause; verdict unchanged | — |
| E-07 | The loss coincides with the Kerr onset, unlike the trivial composition | yes (I-4) | none; the coincidence is E-06 (Supported) | — |
| F-01 | Composition, edge and drain dependences together single out an edge mode | yes (I-1, I-3) | none | — |
| F-02 | The criteria are offered as experimental, with microscopic origin left open | yes (I-3): the switching alternative can meet them | none | — |
| B-02 | The supplement holds the control | yes: not in the file | none | — |
| B-05, B-09, F-06 | Several devices and contact marks in Fig. 3(g) | yes (I-7) | none | — |
| B-06 | Plateau and zero-bias-peak contacts have overlapping RN | no | severity lowered (Major to Minor) | Fig. 3(g): the two classes overlap in RN, so correcting the sentence leaves the conclusion that RN does not sort them |
| B-07 | The plateau is shown on several contacts | partly | severity lowered (Major to Minor) | Figs. 1(k), 3(c,f), 4(d): the observation (B-04) stands without the count; selectivity is carried by B-09 |
| C-03 | Ballistic regime holds at 3 to 10 nm too | yes | none: the comparison with thickness used for side injection fails | — |
| C-04, C-05, C-06 | Top-surface leads give no plateau (Fig. 4(c)), so the plateau is not a top-surface effect | partly | none: that does not validate where current enters an edge contact | — |
| D-02 | An ideal superconductor does decouple the drain | yes (D-02) | none | — |
| E-03 | Smearing of a 1 meV feature is expected whatever the scale label | no | severity lowered (Major to Minor) | Sec. V and Fig. 5(e): the argument uses only the smearing, which survives correcting the normalisation |
| E-08 | "Tracks" is meant by temperature regime, with width constant below T*Kerr (Sec. V) | yes: between 5 and 2 K the two do not track | none | — |
| E-09 | Several plateaus have widths near 0.8 mV (Fig. 4(d)) | yes: other spectra differ by several times | none | — |
| F-03 | The exclusions target the alternatives usual in this field | yes (I-1) | none | — |
| F-04 | The channel explanation is worded as a suggestion and modelling is said to be missing | no | severity lowered (Major to Minor) | Discussion p. 11 states that a quantitative description is lacking; no headline claim rests on the suggestion |
| F-05 | The framework is explicitly phenomenological | no | severity lowered (Major to Minor) | Discussion p. 11: quantitative modelling is said to be required |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-01 rated Contradicted although the review itself says the switching cause is not measured | Unsupported; four-probe reply added to block and synthesis | group_C.md, 06_synthesis.md | C-01 | yes |
| 2 | Severity too high on five findings | B-06, B-07, E-03, F-04, F-05 to Minor; issues I-5, I-7, I-8 and Section 4 revised | group_B.md, group_E.md, group_F.md, 06_synthesis.md | those five | no |
| 3 | E-05 claim text also contained the separation clause judged under D-05 | Trimmed to the decoherence clause | 02_claims_registry.md, group_E.md | E-05 | no |
| 4 | Stray asterisk in E-09 claim text | Removed | 02_claims_registry.md, group_E.md | E-09 | no |
| 5 | Contact-size range read as 2.6 to 9.5 nm | 2.7 to 10 nm | group_C.md, 06_synthesis.md | C-03 | no |
| 6 | C-005 recorded as abstract only | Full text read; citation table, ref_18.md and synthesis updated | citations.json, 04_references/ref_18.md, 06_synthesis.md | C-01 | no |
| 7 | An author name in C-05 pointed to a source with no citation entry; "et al. et al." in Appendix B | Reworded to the paper's ref. 42; duplicate removed | group_C.md, 06_synthesis.md | C-05 | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (Galluzzi et al.), cited for a coherence length of about 6 nm in D-05; no verdict depends on the value.
