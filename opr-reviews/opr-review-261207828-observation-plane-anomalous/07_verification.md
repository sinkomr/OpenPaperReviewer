# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent. To make up for that in part, every source was re-opened from its saved text in this phase, quotations were checked with a script against the PDF text, and every number was recomputed.
Web access: yes
Resumed run: no (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | hcp Co lattice parameters, Cu K-alpha wavelength (recalled) | none | could not open (no source opened) | none | kept as unverified; used only for consistency checks in D-01 and D-02, whose verdicts do not rest on it |
| C-011 | Jonson and Mahan, PRB 21, 4223 (1980) | metadata | could not open (APS browser check) | none | kept as unverified; the Wiedemann-Franz step in Topic 4 is labelled an assumption; D-05 rests on the missing control, with C-001 and C-007 for the estimates |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). For each, the record was confirmed (Crossref, arXiv API or `verify_citations.py`), the supporting quotation was found verbatim in the opened text (page located by script), and the statement the review attaches to it was re-read against the source:
- C-001: Co [001] 0.96 and [110] 0.28 at 300 K (supplementary Table I); rho_c 10.32 and rho_ab 5.55 microohm cm; Eq. 4 relation; calculated Co Q about half of the experimental 1.8-2.19. All as used.
- C-002: three-fold in-plane ANE in (111) SrRuO3 with C3 along [111]; one-fold components hard to separate from extrinsic ANE; grad T_z one-fold term peaks at phi = 0. As used.
- C-003: easy axis [1-10]O, hard [001]O saturating near 2000 Oe, negligible out-of-plane M, monoclinic P21/m with C2 along [001] and one mirror normal to it. As used. The canting inference (M_y M_z invariant under C2x and m_x) is the reviewer's own reasoning and is presented as such.
- C-004: C2x and vertical-mirror conditions; twins cancel; 3D out-of-plane transport contamination. As used.
- C-005: toroidal dipole allowed only with at most one rotation axis or one mirror; octupole permits cubic in-plane AHE. As used.
- C-006: in-plane AHE in Fe(103) and Ni(111) attributed to the octupole. As used.
- C-007: K_u1 4.1 x 10^5 and K_u2 1.4 x 10^5 J/m^3 at 300 K for monocrystalline Co. As used.
- C-008: tiny cross-plane gradients give large M-odd transverse voltages in LSMO films; PNE observed. As used.
- C-009 (abstract): in-plane Nernst effect used as a Berry-curvature probe in a nonmagnetic Weyl semimetal. As used.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | about 4.6 nV/K from Fig. 2b | 4.6 | (5.0 + 4.2)/2 | yes |
| B-04, B-06 | E_y/grad T_x about 6.7 nV/K | 6.7 | 103 nV/mm / 15.3 K/mm | yes |
| B-06 | Delta T about 37 K implied by Fig. S2 | 37 | 0.26 microvolt / 7 nV/K | yes (order of magnitude; reads from figures) |
| B-10 | grad T_z term about 1.5 nV/K for a 12 deg shift | 1.5 | 7 nV/K x tan 12 deg = 1.49 | yes |
| B-11 | harmonic ratio about 2.1 | 2.1 | 0.55/0.26 | yes |
| C-04 | 3 deg canting x 0.1 microvolt/K gives about 5 nV/K | 5.2 | 0.1 x sin 3 deg | yes |
| D-02 | (01-12) at 43.1 deg from [0001] | 43.1 | atan[(2/sqrt3)(1.623)/2] = atan(0.937) | yes |
| D-02 | 2theta about 62.5 deg | 62.5 | d = [4/(3 x 2.507^2) + 4/4.07^2]^-1/2 = 1.4845 A; 2 asin(1.5406/2.969) | yes |
| D-01 | (0002) at 2theta about 44.5 deg | 44.5 | d = 2.035 A; 2 asin(1.5406/4.07) | yes |
| D-07 | ratio about 15 | 15.3 | 0.26/0.017 | yes |
| D-08 | Eq. S6 estimate 0.050 microvolt/K | 0.0503 | 0.68e-11 x sin62 cos62 (0.4141) x 17857 G | yes |
| D-08 | predicted S1 conventional 0.171 | 0.171 | 0.96e-11 x 17857 | yes |
| D-08 | predicted S2 conventional 0.077 | 0.077 | (0.96 x 0.2204 + 0.28 x 0.7796)e-11 x 17857 | yes |
| D-08 | measured S1 intercept about 0.51 | 0.51 | 0.41 + 2 x 0.051 (slope from 0.41 at 2 T to 0.05 at 9 T) | yes (figure read) |
| D-08 | ratio discrepancy about ten | 10 | (0.050/0.077 = 0.65) / (0.017/0.26 = 0.065) | yes |
| D-12 | about 0.008 microvolt per degree; about 11 deg needed | 0.0078; 11.7 | (0.099 - 0.068)/4; 0.091/0.0078 | yes |
| D-06 | Fig. S4b intercepts +0.021, -0.019 | as stated | line through 2 T (-0.002) and 6 T (-0.048): slope -0.0115, intercept +0.021; flipped +0.008 and +0.062: slope 0.0135, intercept -0.019 | yes |
| Topic 4(a) | tilt 4.5/3.6/3.0 deg at 3 T; 1.7/1.5/1.4 at 9 T; intercept 0.014-0.021 | same | numerical energy minimisation, script in the run's scratch area, 3-9 T linear fit | yes |
| Topic 4(b) | grad T_z/grad T_x about 0.21 | 0.213 | kappa_c/kappa_ab = 5.55/10.32 = 0.538; kappa_xz = -0.462 x 0.4145 = -0.191; kappa_zz = 1 - 0.462 x 0.2204 = 0.898 | yes |
| Topic 4(b) | contribution 0.05-0.1 microvolt/K | 0.046-0.11 | 0.213 x (0.22 to 0.51) | yes |
| D-04 | low-field excess about 0.009 microvolt/K | 0.009 | 0.022 - (0.021 - 0.0115 x 0.7) | yes |

## 3. Quotations

All 48 claim texts in `02_claims_registry.md` were compared with the PDF text by script, in six-word segments against a whitespace-insensitive copy of `pdftotext` output. Every segment matched apart from those in A-03, A-05, B-09, C-03 and C-04. In those five, pdftotext displaces the vector symbol M (and one subscript) to another line, and the wording was confirmed by eye on the rendered pages. Typographic rendering (vector arrows dropped, subscripts flattened) is declared at the head of the registry. Quotations from sources in `citations.json` and the reference files were located by script in the opened texts; page numbers were corrected in the reference files (Phase 7 correction 1).

## 4. Consistency

`claims.json` was generated by script from the registry and the scrutiny blocks, and the synthesis Appendix A from `claims.json`, so verdict, severity and confidence agree in all three by construction. Group summary counts were checked against the blocks: A 6/2/0, B 11/3/1, C 1/3/0, D 7/6/2, E 2/4/0 (Supported/Partially/Unsupported), total 27/18/3.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-05 (M-1) | "The symmetry pattern (S1 null, H along y null, crystal flip, first harmonic) is exactly that of Q_zx, and the magnitude is of the order expected from Q anisotropy." | yes: the two alternatives share every one of these signatures (Topic 4), and the anisotropy ratio disagrees with theory by about ten (D-08) | none; verdict kept Unsupported at Medium confidence, since the estimates are order-of-magnitude and their signs are undetermined |
| D-05 (M-1) | "Above 3 T the magnetization is saturated (inset of Fig. 4f), so canting is negligible." | yes: saturation of the magnitude along the field does not fix its direction; at 3-9 T the anisotropy torque gives a 1.4-4.5 deg tilt (Topic 4a), and M/Ms insets cannot resolve that | none |
| D-05 (M-1) | "Any grad T_z would be removed by the flip control." | yes: only a laboratory-fixed grad T_z keeps its sign; an internal one from the tilted kappa tensor flips with the crystal (D-13) | none |
| D-12 | "The tilt test changes the out-of-plane field by +/-2 deg and the intercept barely moves." | yes: it bounds field misalignment, which the review credits; anisotropy-driven M_z does not depend on field tilt | none |
| C-04 (M-2) | "The film's out-of-plane direction is a hard axis with strong shape anisotropy; any canting is tiny." | partly: the review cannot bound the canting either way, because neither the canting nor the film's conventional ANE is reported; the verdict is Partially Supported (not Unsupported) for this reason | none |
| E-01 | "LCMO alone suffices for observation of IPANE." | yes: E-01 is Partially Supported, not Unsupported, and the synthesis says the result is more convincing for LCMO | none |
| E-02, E-03 | "The abstract makes a symmetry statement, not a performance claim." | yes: the strongest readings credit the symmetry statement and the existence of the geometry; the gap is the word "establish" and device relevance | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Page locations of supporting quotations in reference files were approximate | replaced with arXiv PDF page numbers found by script | 04_references/ref_18.md, ref_40.md, ref_48.md, ref_49.md, ref_S5.md | none | no |
| 2 | E-03 compared magnitudes with device papers that were not opened | sentence replaced by a comparison within the paper (D-07) and a note that device values were not checked | 03_scrutiny/group_E.md | E-03 | no |
| 3 | E-02 listed E-01 under blocked-by, though its gap is its own wording | blocked-by removed | 03_scrutiny/group_E.md | E-02 | no |
| 4 | C-006 quotation was the source's title, not a supporting sentence | replaced with a sentence from the abstract | citations.json | E-06 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error); C-010 and C-011 appear only where they are marked unverified.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-010: the peak-position and plane-angle consistency checks in D-01 and D-02. Neither verdict rests on them.
- C-011: the Wiedemann-Franz step in the internal-gradient estimate of 05_methods Topic 4(b), quoted in D-05 and in the synthesis (M-1) as an assumption.

No tier, verdict or severity was changed in this phase. Validator results are recorded at the end of this file.

## Validator

- `python3 plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-reviews/opr-review-261207828-observation-plane-anomalous`: "OK: review folder is valid (0 warning(s))".
- With `--posting`: one error, "00_extraction: must not be posted: it reproduces the paper's abstract". This is expected: `00_extraction.md` would have to be left out of a posted copy. It was not changed here.
- Scrutiny block lengths were checked by script against the rubric limits (350 words, 600 for headline claims); the longest are D-05 (342) and C-01 (330).
