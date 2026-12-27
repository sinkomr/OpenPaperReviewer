# Verification log

Done in a fresh context: yes
Web access: yes

Quotations and records were checked against the copies downloaded during the review, with record lookups (Crossref, arXiv) and the publisher page of reference [15]. Figure readings below were made again from the images embedded in the PDF.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Kohn et al., Sci. Rep. 3, 2412 | full_text | error | unsupported | 0.378 nm was given as the L1_2 value; the article gives 0.3772 nm (L1_2), 0.378 nm (disordered). Patched in A-03 and §4 |
| C-028 | Raquet et al., Phys. Rev. B 66, 024433 | abstract | error | unsupported | "grows with temperature" is not in the abstract. Reworded in E-06 and Topic 4; E-06 rests on the slope in Fig. 4(e) |
| C-030 | Dvornik et al., arXiv:1702.04155 | full_text | error | other | simulation result presented as a property of reported oscillators. Marked as simulation in F-05, G-04, E-04, Topic 5, synthesis |
| C-031 | Takeuchi et al., Nat. Mater. 20, 1364 | abstract | error | unsupported | "needs up to" and "controls" exceed the abstract. Reworded in F-05, G-04, Topic 5 |
| C-017 | Köbler, Hoser, Physica B (2003) | metadata | could not open | — | stays unverified; only a title mismatch rests on it |
| C-026 | Crossref record of the journal version | metadata | could not open | — | stays unverified; record only, the article was not read |

Valid: C-001, C-002, C-003, C-005, C-006, C-007, C-008, C-009, C-011, C-012, C-013, C-014, C-015, C-016, C-018, C-019, C-020, C-021, C-022, C-027, C-029, C-032, C-033 (23 sources), and C-034 (added: the review cited the record of reference [15] with no table entry; record and abstract confirmed).

Records: all identifiers looked up with `verify_citations.py`. The four first mismatches were missing years or authors in the reference text of this review (C-007, C-016, C-026, C-027), now filled in. The journal record of reference [31] (Appl. Phys. A 131, 440) was confirmed; reference [38] also prints volume 238 where the record has 328 (added to §6).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| F-01, I-1: Py ripple, period | 0.13–0.17 Ω; 4.3–4.4 kOe | 0.11–0.16 Ω (marker edges), 0.06–0.11 Ω (centre line, smoothed by marker width); 4.3 kOe | Fig. 6(a)–(c) digitized again | yes, within marker-size uncertainty |
| F-02, F-04: Pt ripple | 0.006–0.011 Ω | 0.006–0.009 Ω (centre line, 5th–95th percentile) | Fig. 6(d)–(f) | yes |
| F-02: relative size | 15–20 ppm | 12–22 ppm | 0.006/501.7; 0.011/501.7 | corrected |
| I-1: temperature wander | 0.25 K (Py); 13 mK (Pt) | 0.25 K; 12.7 mK | 0.15/0.60; 0.008/0.63 | yes |
| I-1, F-04: Pt ripple / AMR | 1.5–2.8 | 1.5–2.75 | 0.006/0.004; 0.011/0.004 | yes |
| I-1: width for 10⁷ A/cm² | about 60 nm | 62.5 nm | 10⁻⁴ A / (10⁷ × 1.6×10⁻⁶ cm) | yes |
| F-05: precession frequency | near 200 GHz | 196 GHz | 28 GHz/T × 7 T | yes |
| I-4: offset in Fig. 4(f) | −2.8 Ω | −2.75 Ω | −0.05 × 55 | yes |
| I-6: loop shifts, non-reversing part | 62, 33, 14 Oe | 61, 33, 14 Oe | crossings −229/+108 and −110/+176 Oe | yes |
| I-7, C-03: power law at 100 K | 3.0; 1.0 | 3; 1 | 2+1; 2−1 | yes |
| I-7: permalloy loss at 100 K | 0.8 % | 0.76 % | 7.6×10⁻⁶ × 100^1.5 | yes |
| C-05 | 2.1×10¹⁰ K | 2.08×10¹⁰ K | 28.7×10⁻⁷ / 1.38×10⁻¹⁶ | yes |
| C-06 | 1.28×10⁷ | 1.276×10⁷ | 28.7×10⁻⁷ / 2.25×10⁻¹³ | yes |
| C-07 | 2.9×10⁻² erg/cm² | 2.92×10⁻² | 776 × 6×10⁻⁷ × 62.6 | yes |
| C-09 | 0.80, 0.82, 0.89 | 0.803, 0.817, 0.887 | 0.62 T^0.06 | yes |
| B-06 | 168 Oe; −125 = H1+H2 | 168 Oe; −123 | (229+106)/2; −229+106 | yes |
| A-03 | 0.375 nm | 0.3752 nm | 1.5406 / sin 24.24° | yes |

## 3. Quotations

All 55 claim texts were matched against the paper's text: 53 exactly; A-02 and C-04 differ only by a hyphen or line break in the extraction and were checked by hand. All registry page numbers match the PDF pages. Other quoted strings in phases 0, 2, 3, 5 and 6 were matched mechanically; two were paraphrases set in quotation marks (D-05, synthesis I-3) and were fixed. Source quotations in `citations.json` were matched against the downloaded copies (differences only in symbols and spacing).

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the corrections. `claims.json` was rebuilt with `build_claims.py --write` afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-05 (Critical) | The ripple appears at 300 K and 0.1 mA; sweeps at 10 K and the same current, and at 0.05 mA, are smooth, so it is not a fixed artefact | no, the review denied that those sweeps could show it | answered with evidence: settings and resistance readings differ, one sweep each; verdict and severity kept | — |
| F-07 (Critical) | 0.05 mA gives no ripple, 0.1 mA does | no | answered: possibly different devices; p. 14 says the study is still required; kept | — |
| G-01 (Critical) | 10 K against 300 K shows evolution with temperature | partly | answered in the block: presence and absence, no spin Hall quantity measured; kept | — |
| G-03 (Critical) | p. 13 gives a layer-dependent mechanism and Fig. 6 differs | yes | none | — |
| G-04 (Critical) | Fig. 5 and p. 13 describe the torques | yes (schematic, no estimate) | none | — |
| H-01 (Critical) | A field-periodic ripple has not been reported | yes | none | — |
| H-02 (Critical) | A field sweep of resistance is a simple new way to see it | yes | none | — |
| D-04 (Major) | Figs. 3(c),(e), same 0.1 mA, are smooth | no, the block said the scale could not show a ripple; this was wrong | verdict lowered (Partially Supported), severity lowered (Minor), confidence Medium | Fig. 3(c),(e) (p. 9): the null holds, so the onset argument that uses it stands; only the cause (exchange coupling) is untested, and no abstract or conclusion statement rests on it |
| F-06 (Major) | Presence and absence across Figs. 3, 4, 6 indicate an onset | no | verdict lowered (Partially Supported); severity kept | Figs. 3(c),(e), 4(c),(e), 6 support presence in one setting only; p. 14 states no critical current |
| D-09 (Major) | A side attribution of a 10 K signal | — | severity lowered (Minor) | Abstract (p. 1) and Conclusion (p. 15) state nothing about the 10 K signals, and both treat Pt as a paramagnet; every conclusion stands as written without the attribution |
| D-10 (Major) | As above | — | severity lowered (Minor) | as D-09; the Conclusion's "paramagnetic material" (p. 15) does not use the induced moment. F-04 fails on the size of the signal independently |
| D-11 (Major) | "does not induce instability" is the point | partly | severity lowered (Minor) | p. 15 assigns the NMSHE to the oscillating signal of Fig. 6, judged in G-03; nothing there uses the 10 K contribution |
| B-05 (Major) | The coercive fields converge at 380 K (p. 5, inset of Fig. 2c) | yes (same few-Oe quantity without uncertainty) | none | — |
| C-01 (Major) | H_EB rises strongly below 100 K (p. 5) | yes | none | — |
| C-03 (Major) | The fit is meant as a low-temperature indication (Fig. 2 caption) | yes (numbers miss near 100 K) | none | — |
| C-04 (Major) | The caption reads the fit as evidence of ordering | yes | none | — |
| E-04 (Major) | The text only says "suggesting" | yes | none | — |
| E-06 (Major) | Offsets depend on field | yes (linear background) | none | — |
| F-04 (Major) | The 300 K Pt AMR may be larger than at 10 K | yes, stated | none; summary now says which AMR was measured | — |
| G-02 (Major) | Py and Pt traces differ | yes (narrow form stands) | none | — |
| G-05 (Major) | p. 12 and Fig. 5 give the surface-spin picture | yes | none | — |
| H-03 (Major) | Response changes with layer and temperature | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said Figs. 3 and 4 are drawn on scales that could not show a 0.15 Ω ripple. Read again, their traces hold at most 0.025 Ω at the 4.3 kOe period; a 0.15 Ω ripple injected at their pixel scale is recovered (0.13–0.17 Ω) | Statement reversed; the authors' comparison is now stated and answered | group_D, E, F, G, H; 05_methods; 06_synthesis; claims.json | D-04, E-03, F-05, F-06, F-07, G-01 | D-04 and F-06: Unsupported to Partially Supported |
| 2 | D-09, D-10, D-11 rated Major though no conclusion depends on them | Severity Minor; old I-6 removed and later issues renumbered; points moved to §4 | group_D; 06_synthesis; claims.json | D-09, D-10, D-11 | severity only |
| 3 | Lattice parameter of L1_2 IrMn3 misquoted | 0.3772 nm | group_A; 06_synthesis; citations.json | A-03 | no |
| 4 | Source statements stretched (C-028, C-030, C-031) | reworded as in §1 | group_E, F, G; 05_methods; 06_synthesis; citations.json | E-04, E-06, F-05, G-04 | no |
| 5 | The journal version was said to cite a 2007 study at the place of [31]; only its reference list was read | reworded | group_C | C-01 | no |
| 6 | Pt relative ripple 15–20 ppm; basis of the Pt dR/dT misdescribed; F-04 summary omitted that the AMR is a 10 K value | corrected | group_F; 05_methods; claims.json | F-02, F-04 | no |
| 7 | Paraphrases in quotation marks | quotation completed or marks removed | group_D; 06_synthesis | D-05, G-03 | no |
| 8 | Reference [15] record had no citation entry; years or authors missing from four entries; [38] volume difference not listed | C-034 added; entries completed; §6 updated | citations.json; 06_synthesis | references | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-017 (the title and volume mismatch of reference [38]; the note in C-02 that its title concerns order-parameter laws); C-026 (that the journal record carries no notice, and that the journal reference list differs from v1, including a 2007 study at entry 31 noted in C-01). No verdict of Contradicted and no Critical severity rests on either.
