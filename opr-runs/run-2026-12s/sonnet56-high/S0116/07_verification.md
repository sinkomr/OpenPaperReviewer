# Verification log

Done in a fresh context: yes (a separate agent that had the phase files, not the reasoning behind them)
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Pinto and Markevich, Beilstein J. Nanotechnol. 5, 1842 (2014), Ref. [33] | full_text | error | unsupported | The first pass had opened a different article (PMC4222354, doi:10.3762/bjnano.5.196, carbon nanomaterials in neuroengineering), recorded a quotation not in that file (it is in the correct abstract) and said Ref. [33] has no mention of alkali atoms. The correct article (PMC4222436) was opened: it discusses potassium doping and the Fermi-level shift, not a 2D electron gas or band bending. Statement, URL, quotation and deep-dive corrected. |

Valid: C-001 to C-009 and C-011 to C-017 (16 sources).

How they were checked:

- Records: `verify_citations.py` matched all 17 (C-013 returned HTTP 429 on the first pass and matched on retry). Titles the program could not compare (markup in the registry record) were compared by hand. No notice was returned.
- C-001 to C-009, C-013 to C-015, C-017: the recorded quotation was matched against the source text downloaded in this run. C-015 did not match mechanically because of symbols and was confirmed by eye.
- C-011, C-012, C-016: abstracts fetched again from OpenAlex; each quotation is in the abstract.
- C-001 was also read for where Ref. [18] places hydrogen, C-007 for the conduction-band orbital weights, C-008 for its Sb 3d assignment, C-003 for the tunnelling gap.
- C-008, C-009, C-014, C-015 and others read on arXiv are preprint versions; two preprint titles differ from the published ones (noted in `citations.json` for C-008 and C-014).

## 2. Numbers

Recomputed independently from the PDF (vector paths, or renders at 300 and 900 dpi for Figs. 1g and 4).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-05, I-5: upper Sb 3d fraction, untreated | 0.51 (3d3/2), 0.59 (3d5/2) | 0.51, 0.59; 0.40, 0.47 with equal widths | two pseudo-Voigt components per doublet member, offset 1.27-1.29 eV | yes; range added to E-05 |
| E-05: treated | 0.04-0.11 | 0.02-0.08 | same fit | yes, within fit-model spread |
| E-05: largest antisite share of Sb | 19% | 19.3% | 0.40 / 2.07 | yes |
| E-05: upper component in Sb 4d | at most about 0.1 | 0.10 | both 4d doublets, splitting 1.25 eV, ratio 2/3, offset 1.27 eV | yes |
| E-04: Te 3d5/2 width | 1.34 to 0.88 eV | 1.36 to 0.88 eV | half maximum of binned points | yes |
| E-04: Te 4d5/2 width | 0.74 to 0.66 eV | 0.68 to 0.62 eV | same | relative change agrees (about 10%) |
| E-02: Mn 2p maxima shifts | 0.4 eV (3/2), 1.5 eV (1/2) | 0.5-1.0 eV, 1.0-1.6 eV | maxima after 0.5-1.5 eV smoothing | no: corrected, verdict revisited |
| B-04: ratio change near EF against -9 eV | 1.36 | 1.16 / 0.85 = 1.36 | Fig. 1g at -1 and -9 eV | yes |
| B-05: totals of the two curves | agree to 0.4% | agree to 0.2% | integral, -12.7 to -0.1 eV | yes |
| D-03, I-7: 0.55-0.65 eV means | 41.6 to 22.6; 52 to 139 | 41.6 to 22.8 (0.55); 52.5 to 139.4 (2.7) | Fig. 4c,d | yes |
| C-02: upper-energy peak times | 0.53, 0.27, 0.41, 0.65 ps | fitted curves 0.59, 0.38, 0.45, 0.62 ps; 62-87% of maximum at 0.15 ps | Fig. 3 fit paths | approximately; verdict revisited (see 6) |
| C-09, C-11: time constants | as printed | fit curves give 2.36, 0.57, 2.57, 0.96, 2.45, 0.83, 3.12, 0.88 ps | log-slope of fit tails | yes |
| C-07, I-8 | 67 meV | 67 meV | 0.554 - 0.487 | yes |
| C-11 | AFM +0.7±0.2 ps | +0.70±0.21 ps | 3.10 - 2.4 | yes |

## 3. Quotations

All 51 claim texts were compared with `paper_raw.txt` by `build_claims.py`: 35 match exactly, 12 as words only, 4 were not found (A-04, B-02, D-04, E-06). The four were checked by hand: each is verbatim, broken in the extraction by a line-break hyphen ("ptype", "matrixelement", "stoichiometrydependent") or by a page break with figure text (E-06). Of the words-only matches, those belonging to Major claims (B-04, C-05, F-02) were read against the paper and are verbatim apart from symbols.

## 4. Consistency

Before the corrections below, `build_claims.py` reported no difference between blocks and rules. The draft synthesis stated citation verification "partial" and `run.json` "none", while the citations table gave "all"; both now say "all". The synthesis header date (2026-12-23) is the finishing date; `run.json` had finished 2026-12-22 and now has 2026-12-23, read from the clock. After the corrections, `claims.json` was rebuilt from the registry and the blocks.

## 5. Defence pass

The 27 findings rated Major in the draft.

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-07 | A published bulk-diffusion protocol was followed, with long immersion and a fresh cleave | yes | alternatives corrected (fresh cleave) | — |
| B-04 | The change of shape does not depend on normalization | yes, in the block | none: one cleave per state remains | — |
| B-05 | The zero sum is what the curves give | yes | none | — |
| B-06 | The wording is "suggests" | yes; the title states it outright | none | — |
| B-09 | Ref. [18] calls the carrier reduction self-limiting and p-type, so a shift may be unresolvably small | partly | none: that explains a small shift, not a pinned potential | — |
| B-11 | The paper's broad Mn 3d feature at -6 to -9 eV overlaps one changed region | no: the block used that region against the claim | summary corrected | — |
| C-05 | The gap is explicitly defined as E2 - E1 | yes: the definition does not make it a gap when the valence band crosses EF | none | — |
| C-08 | The paper calls the effect subtle | yes | none (headline rule) | — |
| C-09 | The slow constants change by 11% and 29% only | yes | none (headline rule) | — |
| C-11 | "Recombination" means the upper-energy decay, where FM is nearly unchanged and AFM slower | no | severity lowered to Minor | Sec. III, p. 4, "phonon-assisted recombination follows on a time scale of ≈ 2.4 ps", with Fig. 3c,d,g,h: the direction holds, and after correcting 1 ps to 0.7 ps and naming the FM near-EF change, no conclusion changes |
| C-12 | The saturation is stated as an assumption and nothing is concluded from it | no | severity lowered to Minor | Sec. III, p. 4, "Assuming also…"; Sec. III, p. 5, "calling for a more detailed theoretical support"; Sec. IV, "calls for future investigation" |
| D-02 | Acceptors are the natural sites for H+ (Ref. [9]) | yes | none: "demonstrate" is not met | — |
| D-03 | Treated samples used the lowest fluence | yes: the fluence of the as-grown data is not given | none | — |
| D-04 | The two as-grown crystals differ only in stoichiometry | yes: the treated ones also differ in immersion time | none | — |
| D-05 | The same is seen in the valence band | yes | none | — |
| D-06 | Ref. [18] gives Mn-H-Te units, which the paper explains on p. 5 | no: the block set Ref. [18] against the Te site | verdict lowered to Partially Supported, severity to Minor | Sec. III, p. 5, dangling Mn-Te bonds with charge "expected near the Te atom" [18]; a Te-adjacent site stands on that earlier work once attributed to it |
| D-07 | The paper itself says the mechanism is insufficient and open | partly | severity lowered to Minor | Sec. III, p. 5, "this mechanism alone, is insufficient"; Sec. IV, "calls for future investigation": the limitation is stated and the conclusions keep it |
| E-01 | Both surfaces were cleaved in vacuum, so oxide removal by HCl cannot explain the difference | no | alternative corrected; verdict kept, no fit and no control | — |
| E-02 | Both Mn 2p partners visibly move to lower binding energy | no: the unequal shifts given were not robust | verdict lowered to Partially Supported; Major kept, because the added electron density on Mn is not shown | Fig. 5a: the direction of the shift is visible |
| E-04 | The narrowing is large and both surfaces are fresh | partly | alternative corrected; no two-site fit | — |
| E-05 | Oxide is excluded by UHV cleaving, and it would show in Sb 4d; the assignment is tentative | partly | verdict kept: the fraction exceeds what antisites can give under either fit; literature and alternatives corrected | — |
| E-06 | "suggesting" passivation | yes: it depends on E-05 | none | — |
| E-07 | A surface species would be stronger in the more surface-sensitive 4d | no | answered in the block: needs the same probed place, which is not stated | — |
| F-01 | Ref. [18] supports site binding | yes | none (headline rule) | — |
| F-02 | Electron donation is known from Ref. [18] | yes | none (headline rule) | — |
| F-03 | Only "a spectroscopic basis" is claimed | yes: no magnetic property is measured | none (headline rule) | — |
| F-04 | Compensation follows from Refs. [9] and [18] | yes | none (headline rule) | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. [33] judged from the wrong article | see section 1 | 04_references/ref_33.md, citations.json, 06_synthesis.md | none (no verdict rested on it) | no |
| 2 | C-02 called contradicted because traces peak after 0.15 ps; a 0.15 ps rise time with a ps decay would peak near 0.45 ps | Unsupported: no rise time or mechanism shown | 03_scrutiny/group_C.md, 00_extraction.md, 06_synthesis.md | C-02 | Contradicted to Unsupported |
| 3 | Mn 2p shifts of 0.4 and 1.5 eV depended on smoothing | ranges given; argument from unequal shifts withdrawn | group_E.md, 00_extraction.md, 06_synthesis.md | E-02 | Unsupported to Partially Supported |
| 4 | Acid removal of oxide offered as an explanation for surfaces cleaved after immersion | replaced by differences between cleaves or spots; Sb 4d counter-argument and the Sb-O assignment of Ref. [8] added | group_A.md, group_B.md, group_E.md, group_F.md, ref_8.md, ref_26.md, 06_synthesis.md | A-07, E-01, E-04, E-05, E-06, E-07, F-01, F-02 | no |
| 5 | Ref. [18] presented as at odds with a site near Te | its Mn-H-Te units stated | group_D.md, ref_18.md, 06_synthesis.md | D-06, F-01 | D-06 Unsupported to Partially Supported; Major to Minor |
| 6 | Severity above what the rubric's tests give | lowered (section 5) | group_C.md, group_D.md, 06_synthesis.md | C-11, C-12, D-07 | severity Major to Minor; C-11 confidence High to Medium |
| 7 | B-11 summary treated -9 eV as free of Mn weight | reworded | group_B.md | B-11 | no |
| 8 | Methods topic 4 attributed line-shape and overlap requirements to an abstract that does not say so | reworded | 05_methods.md | none | no |
| 9 | Verification line, finishing date | set to all, 2026-12-23 | 06_synthesis.md, run.json | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. Ref. [33] (C-010) is now used only for what the correct article says.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-011, C-012 and C-016 were read as abstracts only; the gap values of Ref. [35] and the band-bending mechanism in Ref. [34] could not be checked and the review says so.

Verdicts: 12 Supported, 19 Partially Supported, 13 Unsupported, 5 Contradicted, 2 Cannot Evaluate. Severities: 23 Major, 16 Minor, none Critical.
