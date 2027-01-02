# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-021 | D. Chen et al., Phys. Rev. B 105, L201109 | abstract (Phase 4; not reopened) | could not open (full text) | — | kept as unverified; A-03 comparison marked unverified |
| C-022 | T. Neupert et al., Nat. Phys. 18, 137 | metadata | could not open (not opened) | — | kept as unverified; background reference only |

Valid: C-001 to C-020 (20 sources). All 22 records were looked up by identifier and match. The recorded quotations for the 11 sources read as arXiv versions were matched against the downloaded text. Opened again in this phase: the abstracts of C-005, C-006 and C-008; C-011 (PMC HTML, including Table 1); passages of C-001, C-002, C-004, C-009, C-012 and C-014. Not reopened, resting on the Phase 4 quotation: C-015, C-017 to C-020.

Two statements attached to valid sources were imprecise and were corrected (section 6, rows 3 and 4). The record check of the paper's full 42-entry reference list was not repeated; only its Phase 1 output was looked at.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07, I-1: rise of Tc(90 %) from 12.3 to 31.5 GPa | 1.30 K | 1.30 K (Fig. 4); 1.36 K (traces) | 2.28 − 0.98; own vector extraction of Fig. 3(a) 2.33 − 0.97 | yes |
| C-07, I-1: same at 10 % | 0.31 K | 0.32 K | 1.21 − 0.89, own extraction | yes |
| C-02: Tc at 47.7 GPa, 90/50/10 % | 4.37/3.88/3.38 K | 4.41/3.93/3.43 K | own extraction, temperature axis fitted to the Fig. 4 values | yes, within 0.05 K |
| C-07: Tc rises at each point 12.3–47.7 GPa | monotonic | 0.98, 1.42, 1.70, 2.28, 3.84, 4.46 | Fig. 4 image | yes |
| B-02: Tc at 0.33 GPa and size of dip | 5.06 K; 0.23 K, not 0.39 K | same | Fig. 2(a,b) image; 5.29 − 5.06; 5.29 − 4.90 | yes |
| Topic 1: steps in Tc | 0.57, 0.65, 0.13 K | same | 2.87 − 2.30; 2.30 − 1.65; 1.65 − 1.52 | yes |
| A-03: resistivity ratio | 4.07–4.15 | 4.07, 4.12, 4.16 | 191.2/47.0; 191.2/46.4; 191.2/46 (curve values not re-extracted) | yes |
| C-05: WHH orbital values | 0.22 T, 4.6 T | 0.222, 4.58 T | 0.693 × 0.32; 0.693 × 6.61 (factor still recalled) | yes |
| C-06: Pauli limits and ratios | 3.02, 8.04, 8.21 T; 0.82; 0.8 | same | 1.84 × 1.64, 4.37, 4.46; 6.61/8.04; 1.414 × 4.6/8.04 | yes |
| A-02: shielding estimate | about −0.8 | −0.82 | 4π × 6.33 × (−0.31)/30 | yes |
| D-06: composition conversion | x ≈ 0.13 | 0.133 | 0.4/3 | yes |

## 3. Quotations

All 28 registry texts were matched mechanically against the raw text of the paper: 12 exact, 12 as words only, 4 not found (A-02, A-05, B-01, D-04). The four were checked by hand and differ only in the extraction of superscripts and line-break hyphens. The quoted phrases in the synthesis were checked against the text. The C-08 text included the sentence on two domes, which is judged under C-07; it was trimmed to the comparison.

## 4. Consistency

The synthesis appendix table was compared by script with `claims.json` (tier, verdict, severity, confidence): no differences. `claims.json` was compared with the blocks and then rebuilt from them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-07 (Major) | The parent shows a minimum near 10–15 GPa and a second dome that turns over only at 45–54 GPa; the same minimum and rise in this compound are the same phenomenon. | yes, in I-1: the turnover is plausible but unmeasured here | none; on the rubric's tests a headline claim that holds only in a narrower form is Major | — |
| D-01 (Major) | Sec. III: all three parents show the double dome, and this work extends it to a doped, CDW-free variant; Sec. I also cites double domes in Sn- and Ti-doped CsV3Sb5 (doping-axis phase diagrams). | yes, in I-2: the parents have long-range CDW and do not show the property "without CDW"; one composition here, with no second maximum | none; narrower form stands, so Major | — |
| B-02 (Contradicted, Minor) | 4.9 K is a rounding or a different criterion. | yes: neither criterion in Fig. 2(b) gives 4.90 K at 0.33 GPa (5.06 and 4.65 K) | none | — |

No finding is Critical. No verdict or severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-07 block said the SC-II shading lies above both the 31.5 and 40.5 GPa points; the 40.5 GPa point is above the shading | reworded | group_C.md | C-07 | no |
| 2 | D-01 block said the Ti-doped study covered a narrower pressure range, which had not been checked | reworded; synthesis I-2 aligned | group_D.md, 06_synthesis.md | D-01 | no |
| 3 | C-012: K substitution was described as changing carrier count and as part of the fluctuation evidence; the source uses it as an isovalent control showing no added fluctuations | corrected; [41] marked as not opened | group_D.md, ref_42.md, 06_synthesis.md | D-05 | no |
| 4 | C-011 was said to report "Ta occupancy 0.14" from refinement; no separate occupancy is listed | reworded; A-02 density now taken from its Table 1 instead of recalled lattice constants | group_A.md, ref_31.md, citations.json | A-01, A-02 | no |
| 5 | C-014 quotation (compression up to 5 GPa) did not show the 20 GPa range attributed to it | quotation replaced | citations.json | D-07 | no |
| 6 | C-08 claim text bundled the two-dome statement judged under C-07 | trimmed to the comparison | 02_claims_registry.md, claims.json | C-08 | no |
| 7 | A-03's comparison rests on an unverified source and the synthesis did not say so | marked unverified | 06_synthesis.md | A-03 | no |

Final sweep: no source is marked as an error, so none remains in use in that state.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-021 (the comparison of this crystal's resistivity ratio with that of a cleaner parent crystal, A-03); C-022 (background reference and its correction notice only). The WHH factor 0.693 (C-05, C-06) is recalled. No Major finding rests on an unverified source.
