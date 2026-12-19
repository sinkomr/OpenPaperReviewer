# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so, as SKILL.md allows, the whole method (Phases 0–7) ran in one agent; this verification was done by the same agent that wrote phases 0–6. The run was not resumed: the output folder did not exist at the start.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Zhang et al., Nat. Commun. 11, 5634 (2020) | metadata | could not open (not attempted beyond record) | — | kept as unverified; no verdict rests on it |
| C-008 | Yasuda et al., Nat. Commun. 10, 2734 (2019) | metadata | could not open (not attempted beyond record) | — | kept as unverified; no verdict rests on it |
| C-009 | Hoshino et al., Phys. Rev. B 98, 054510 (2018) | metadata | could not open (not attempted beyond record) | — | kept as unverified; no verdict rests on it |
| C-010 | Itahashi et al., Phys. Rev. Res. 2, 023127 (2020) | metadata | could not open (not attempted beyond record) | — | kept as unverified; no verdict rests on it |
| C-011 | de Souza Silva et al., Nature 440, 651 (2006) | metadata | could not open (not attempted beyond record) | — | kept as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). `scripts/verify_citations.py citations.json` reported all 11 records matching (author, year, title) with no correction or retraction notices. C-002 and C-003 were reached only at abstract level (science.org returned HTTP 403; the repository host was not reachable); their quotations were checked against the OpenAlex abstracts. C-004, C-005 and C-006 were read as arXiv versions; quotations were matched programmatically against the downloaded texts, as was C-001's against the nature.com full text.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-05 bending strain | ~33 % (t = 60 nm), ~10 % (t = 20 nm) | 33.3 %, 11.1 % | t/2R = 60/180; 20/180 | yes |
| E-04 R2ω/I | 180 → 60 Ω/A, ×3 | 180, 60 | 9 mΩ / 50 µA = 180 Ω/A; 15 mΩ / 250 µA = 60 Ω/A | yes, after correction 1 |
| E-04 γ at 50 µA | ≈120 T⁻¹A⁻¹ | 120 | 2 × 0.009 / (1 Ω × 3 T × 5×10⁻⁵ A) | yes |
| E-04 plotted γ ratio | ×0.77 | 0.771 | 15.8/20.5 | yes |
| C-01 ±4 T imbalance | ~25 % | 25 % | 150/120 | yes |
| C-01 Fig. 1g vs Fig. 4c | ~10× | 8–13× | 120/15; 120/9 | yes (approximate) |
| C-04 configuration ratio | 2.5× | 2.6 | 0.18/0.07 | yes |
| C-06 orders of magnitude | ≈1.5 at 1.5–2 T; 1.2–1.5 at 6 T | 1.52; 1.18–1.48 | log10(500/15); log10(15/1), log10(15/0.5) | yes |
| E-03 R2ω ratio | 1.6× for doubled current | 1.59 | 14.3/9 | yes |
| E-07 γs vs γ(12 K) | ~48 vs ~80 | read from Fig. 4(f) | figure read-off | yes |
| C-03 percentages | 18 %, 7–8 %, 38 % | read from Fig. 2(d–f) | figure read-off | yes |

## 3. Quotations

All 39 claim texts were compared with the pdftotext output of the paper after normalising whitespace and punctuation. 29 matched exactly; the other 10 (B-02, C-01, C-02, C-03, C-05, C-09, D-01, D-02, D-03, D-05) contain symbols (R2ω, Rω, T_BKT, ∆R, ×, ∙) that pdftotext garbles; every text segment between those symbols was found verbatim, and the symbols were checked against the rendered pages. All claim texts are within 60 words. Source quotations for C-001, C-004, C-005, C-006 matched their texts; C-002 and C-003 matched the abstracts.

## 4. Consistency

Verdict, severity, confidence and tier were compared programmatically between the Phase 3 blocks (from which `claims.json` is built) and the synthesis Appendix A: no differences after correction 2. Headline flags agree between registry and `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-05 (Critical) | "General route" refers to the symmetry principle that asymmetric curvature breaks inversion, which applies to any layered material. | yes, F-05: the principle is not shown even here (mechanism unestablished) and no second material is tested | none |
| A-05, F-02 (Major) | Any curvature necessarily produces nonuniform strain; plate mechanics makes this unavoidable. | yes, A-05 grants nonuniform deformation; the issue is that R = 90 nm curvature cannot be elastic, so the strain field and its gradient are unknown | none |
| C-07, F-01 (Major) | The flat device was made and measured the same way and shows zero R2ω while dissipative, which excludes contact and instrument artefacts. | yes, C-07 and Topic 1 credit exclusion of instrument distortion; kink-specific contact, geometric and thermal asymmetries are not excluded by a flat device | none |
| C-09 (Major) | Current crossing a curved ridge flows along the local tangent, so in the flanks Bz has components that change the simple selection rule; Supplemental Material treats other orientations. | partly: C-09 notes curved paths as possible but unshown; confidence already Medium | none |
| D-06 (Major) | The paper only says the Bz coupling is "supporting" the strain interpretation, not proving it. | yes, the verdict is Partially Supported, matching that the Bz part is established and the strain part is not | none |
| E-07, E-08 (Major) | The Eq. (2) form is taken from an established analysis [39]; the reviewer could not read it. | yes, E-07 rests on the paper's own fit properties (one free parameter, fit to the tail, γs inconsistency), not on [39] | none |
| F-04 (Major) | Blocked only by F-02. | yes | none |
| F-06 (Major) | "Tune" means the nonreciprocity can be tuned by field, current and temperature, which Figs. 3–4 show. | no, not before this pass | verdict lowered from Unsupported to Partially Supported; confidence High → Medium |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Unit error: R2ω/I stated as 0.18 and 0.06 Ω/A | 180 and 60 Ω/A (ratio unchanged) | 03_scrutiny/group_E.md | E-04 | no |
| 2 | F-06 did not consider tuning by B, I, T | Strongest reading revised | 03_scrutiny/group_F.md, 06_synthesis.md, claims.json | F-06 | yes: Unsupported → Partially Supported (merits, defence pass) |
| 3 | Short-form blocks B-04, B-05 lacked their citation basis in claims.json | Added C-001, C-002 to basis | claims.json | B-04, B-05 | no |

Final sweep: no source was marked as an error, so no use of an erroneous source remains. No tier, verdict or severity was changed to satisfy the validator.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 ([11]) and C-008 ([40]) are noted in D-06 as cited by the paper and not opened; C-009 ([8]) in E-06; C-010 ([41]) and C-011 ([42]) in E-03. No verdict rests on any of them. C-002 and C-003 are confirmed at abstract level only; the Eq. (1) prefactor and Eq. (2) form were not checked against them.
