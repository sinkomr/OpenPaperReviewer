# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, was run by one agent, as SKILL.md allows. The checks below were done by re-opening each source and re-reading the paper's text, not from memory of phases 1–6. A reader should still weigh this as a self-check, not an independent one.
Web access: yes
Run resumed: no. The output folder did not exist at the start; this is a first run.

## 1. Sources

No source was found in error, and none was left unopened. All 11 outside sources the review relies on (C-001 to C-011) were opened in full in this run (arXiv versions). Each quotation in `citations.json` was matched word for word against the downloaded text. Every DOI was re-checked with `scripts/verify_citations.py citations.json`, which returned 11 of 11 `matches` and reported no correction or retraction.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| — | — | — | — | — | — |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

Notes:
- All sources were read as arXiv preprints. Five preprint titles differ from the published titles (C-002, C-003, C-004, C-005, C-008). For C-008, the preprint (arXiv:1002.3364) is linked to doi:10.1126/science.1190482 by Semantic Scholar. Its title, "Evidence for an electron nematic phase transition…", differs from the Science title, and the published version was not opened.
- The paper's own reference list (47 entries with DOIs) was checked for records only in Phase 1: 47 `matches`, no notices. References [5], [8] and [11] have no identifier and were not checked. These records are not cited as evidence.
- One judgement in B-08 (that 180°-rotated radial configurations may be reciprocal) has no source opened. It is labelled "unverified judgement" there, and the B-08 verdict does not rest on it: the verdict rests on values read from Fig. 2e.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 | 5b ≈ 17.5 Å | 17.2–17.5 Å | b ≈ 3.44 Å (from [C-003]: stripe spacing 8.6 Å ≈ 2.5b) to 3.5 Å; × 5 | yes |
| B-07 | R90/R0 ≈ 225 at 2 K | 225 | 36 kΩ / 0.16 kΩ (read from Fig. 2e) | yes |
| B-08 | 0°/180° ×5; 135°/315° ×120; 200 K ×2 | 5.3; 122; 2.1 | 0.85/0.16; 5.5/0.045; 1.4/0.68 | yes |
| B-02 | 200 K anisotropy within ~2% | ~1% | 0.93 vs 0.92 kΩ (Fig. 2a) | yes |
| C-02 | residual ≈ 4% of RN | 3.9% | 0.04 kΩ / 1.03 kΩ (Fig. 3f) | yes |
| D-02 | 2Δ/kBTc ≈ 5.3 | 5.30 | 2 × 1.6 meV / (0.08617 meV K⁻¹ × 7 K) | yes |
| C-05, E-05, E-06 | ρs,xx/ρs,yy ≈ 5.7 for ηs = 0.7 | 5.67 | (1 + 0.7)/(1 − 0.7) | yes |
| F-06 | normal-state ratio ≈ 40 at 10 K | 41.5 | 27 kΩ / 0.65 kΩ (Fig. 2d) | yes |
| B-01 | b-axis rises from ~0.65 to ~3.1 kΩ | — | read from Fig. 2a | yes (read) |
| 06_synthesis Appendix A | 18 / 20 / 3 / 0 / 8 = 49 | 49 | sum of `claims.json` verdict counts | yes |

All values read from figures are estimates (log scales, ~10–20%). The verdicts do not depend on their precise values.

## 3. Quotations

All 49 claim texts in `claims.json` were compared with the PDF text (pdftotext, non-layout), in four-word chunks. Every chunk matched except at column or page breaks, which were checked by eye and are verbatim. One claim (E-05) had a displayed fraction rewritten in linear form. It was replaced by an ellipsis ("ηs = …,"), so the quotation no longer paraphrases the formula. Quotations inside scrutiny blocks ("predicts phase-coherent 2D superconductivity in the undoped state", "do not support a clean symmetric Luttinger-liquid regime", "leaving much of the remaining electron Fermi surface intact", "is invisible due to its low contrast", "using polarization-resolved Raman measurements (Fig. 1b)") were checked against the PDF and are verbatim and correctly located.

## 4. Consistency

Every claim's verdict, severity and confidence were checked across its scrutiny block, Appendix A of the synthesis and `claims.json` (`claims.json` is generated from the scrutiny blocks). After the corrections in §6 no difference remains. The headline-claim table in §9 of the synthesis matches the verdicts: established = Supported; established in part = Partially Supported.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| A-07 | Two independent techniques (Raman, STM) show the CDW; Fig. S5 has the bilayer control. | yes, in A-07: both techniques are credited; Partially Supported only for the missing S5 and the sample link | none |
| A-08 | Polarized Raman is the standard way to find b in 1T′ [41]; it may have been done on the devices (Methods). | yes: the method is credited; the PDF names Sample M1 for Fig. 1b | none |
| B-02, B-11 | The b-axis rise sets in near TCDW, is absent in the bilayer (S6), is reproduced in two devices and is gate-tunable. | yes, in B-02/B-11: timing and reproduction credited; CDW not measured on devices; S6 missing | none |
| B-04 | S6 shows the bilayer control. | not answerable: S6 missing | none (Cannot Evaluate) |
| C-02 | The claim says "pronounced increase beyond 3" and "saturates"; α saturating at ~3.4 is not a pronounced increase. | no — the first verdict treated α > 3 as contradicting the wording | verdict raised: Partially Supported, Major → Supported (caveat moved to C-04 and to the minor points) |
| C-04, C-05 | An insulating transverse direction, no zero resistance and a tunneling gap together mean pairing without transverse coherence, i.e. quasi-1D. | yes, in C-05: the same pattern is interpreted otherwise in [C-005]; the paper's own model gives ≤5.7 anisotropy and 2D coherence | none |
| C-09, D-04 | Hole doping gives zero resistance in both directions with an unchanged onset: coherence is restored, not pairing. | yes: credited as the strongest reading; "quasi-1D" and "stripe-imposed" blocked by C-05 / not measured | none |
| F-01, F-04, F-09 | The abstract says "show evidence", not "prove". | partly: F-09 ("establish", p. 2) is stronger; F-01/F-04 rest on C-05 | none |
| F-02 | Tunneling and transport are meant jointly: tunneling shows the pairing, transport the direction. | no — the first block treated tunneling as claimed to show confinement | reasoning revised in F-02; verdict kept (Partially Supported, Major) because "confined to the stripe direction" still needs the stripe axis on the devices (B-02) |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 judged against an inference (α > 3 means BKT) rather than its wording | Re-judged Supported, severity none; caveat moved to C-04 and to minor points | 03_scrutiny/group_C.md, 06_synthesis.md (§2, §3, §4, §9, App. A), 05_methods.md (P-5 row, effect note), claims.json | C-02, C-04 | yes: Partially Supported/Major → Supported |
| 2 | F-02 reasoning did not consider the joint reading of "transport and tunneling" | Internal evidence and "would settle" revised | 03_scrutiny/group_F.md, 06_synthesis.md (M4), claims.json summary | F-02 | no |
| 3 | E-05 claim text rendered a displayed fraction in linear form | Formula replaced by an ellipsis | 02_claims_registry.md, claims.json | E-05 | no |
| 4 | Phase 1 named the Benfatto source as C-012 | Renumbered C-010 to match the citations table | 01_checklist_and_references.md | — | no |
| 5 | Synthesis header gave citation verification as partial before Phase 7 | Set to all (11 of 11 sources opened and confirmed) | 06_synthesis.md, run.json | — | no |
| 6 | F-06 normal-state ratio first written as ≈50 | Recomputed from Fig. 2d as ≈40 | 03_scrutiny/group_F.md | F-06 | no |

Final sweep: no source was marked as an error, so none remained in use. A search of all phase files for "C-012" found no remaining use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. The only unsourced judgement (B-08, reciprocity of radial configurations) is labelled as unverified judgement, and no verdict rests on it.

Sub-agents used: 0 (no sub-agent tool in this session). Model for every phase: Claude Opus 5.5 (claude-opus-5-5), effort medium (CLAUDE_EFFORT=medium).
