# Verification log

Done in a fresh context: no. This session had no tool for starting sub-agents, so, as SKILL.md allows, the whole method (phases 0 to 7) was run by one agent. To limit the effect, every check below was made against the saved source texts and the paper by script or by re-reading, not from memory of why a sentence was written.
Web access: yes

The run was not resumed: the output folder did not exist when the run started.

## 1. Sources

Every source in `citations.json` (C-001 to C-012) was opened in this run, and each supporting quotation was matched against the saved text of the source (by script for C-001 to C-004, C-006, C-007, C-009, C-010; by reading the abstract record for C-005, C-008, C-011, C-012). Records (authors, title, venue, year, identifier) were checked with `scripts/verify_citations.py` and Crossref.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Pourret et al., Nat. Phys. 2, 683 (2006) | abstract | error in the review's use | unsupported | patched: the review had attributed to it that the Nernst signal is "largest in the vortex-liquid and fluctuation regimes"; the abstract supports only a Nernst signal from fluctuating pairs near and above Tc. Statements in group_B.md (B-04, B-10), group_D.md (D-06), 05_methods.md (Topic 3) and 06_synthesis.md (3.2.1) rewritten to say only that. The source itself is correctly cited and stays confirmed. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012 (12 sources). Notes: C-002, C-007, C-009 and C-010 were read as arXiv versions of the published papers; C-002's preprint title differs from the published title (recorded in its note). C-001's quotation renders the source's inline formula "γB".

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04 | Ixx ≈ 70 μA rms | 68 μA | √2 × 1.3×10⁻³ / (9 T × 3 T⁻¹A⁻¹) = 1.84×10⁻³/27 | yes |
| B-04, B-02 | R2ω/Rω ≈ 1.3×10⁻³ | 1.3×10⁻³ | 0.13 Ω / 100 Ω (Fig. 2c, 2b at 9 T, 5 K) | yes |
| D-06 | I0 ≈ 115 μA | 115 μA | (36×10⁻⁶ V / (3 × 9 × 100))^½ = (1.33×10⁻⁸)^½ A | yes |
| E-05 | 0.3 mW = −5.2 dBm; −20 dBm = 10 μW | −5.23 dBm; 10 μW | 10 log10(0.3 mW/1 mW); 10^(−20/10) mW | yes |
| E-07 | 0.3 mW less 15–20 dB = 3.0–9.5 μW | 9.49 μW, 3.00 μW | 0.3 mW / 10^1.5; 0.3 mW / 10^2 | yes |
| E-07 | about 1–10 μW strongest reading | 1.0–9.5 μW | 0.1 mW / 100; 0.3 mW / 31.6 | yes |
| E-08 | slopes 0.028, 0.022, 0.005, 0.0015 V/W | 0.0275, 0.0222, 0.0047, 0.0015 | 22 μV/0.8 mW; 20/0.9; 9/1.9; 3/2 (read from Fig. 5d) | yes |
| E-01 | 34.6 GHz peak ≈ 0.65 μV; band −0.25 to +0.3 μV | 0.65; −0.25 to 0.30 | 13/20; −5/20 to 6/20 (Fig. 5a ×20 scale) | yes |
| E-01 | per-power response 10²–10³ weaker above 14 GHz | ratio ≈ 600 | (90 μV/10 mW) / (1.5 μV/100 mW) | yes |
| B-10 | 9 sin 80° = 8.86 T, 98.5% | 8.863 T, 98.5% | sin 80° = 0.9848 | yes |
| D-09 | ideal matched-load 0.39 and 0.27 of Pmax; 2.3 and 1.6 pW | 0.395, 0.274; 2.29, 1.59 pW | 4·0.4·0.05/0.45²; 4·0.4·5/5.4²; ×5.8 pW | yes |
| D-10 | efficiency ≈ 6×10⁻⁹ if input 0 dBm | 5.8×10⁻⁹ | 5.8 pW / 1 mW | yes |
| D-08 | film resistance at 4 K, 9 T ≈ 75 Ω | 70–80 Ω | read from Fig. 2b (9 T curve at 4 K) and Fig. 2d (between 3.5 K and 4.5 K curves at 9 T) | yes |

Values read from figures are approximate; each was read at 220–300 dpi.

## 3. Quotations

All 48 claim texts in `claims.json` were compared with the paper's text by script (normalized for whitespace, sub- and superscripts, and page numbers that the text extraction inserts at page breaks). All are verbatim; the three that span a page break (A-05, B-10, F-03) were confirmed after removing the page-number lines. Locations were checked against the PDF pages. D-04 quotes the Fig. 4c caption without its panel letter.

## 4. Consistency

A script compared verdict, severity, confidence and blocked-by between every scrutiny block and `claims.json`: no differences. The synthesis Appendix A was generated from `claims.json`. The headline table in Section 9 of the synthesis was checked by hand against the verdicts (Supported → established; Partially Supported → established in part; Unsupported → not established).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-04 | An odd-in-field second-harmonic resistance is the accepted signature of nonreciprocal transport and is used as such in [16] and [40]. | yes, in B-04: [40] itself adds the current dependence of R2ω, which is missing here, and no thermal control is shown | none |
| C-06, C-07 | The two segments of γ(T) and the fitted forms agree with theory for 2D noncentrosymmetric superconductors [14]. | yes, in C-06/C-07: [14] supports the low-temperature form but expects two features from vortex physics alone, and does not contain the paraconductivity form fitted | none |
| D-06 | VDC follows R2ω in field and temperature exactly as the phenomenological equation predicts, which a generic artefact would not do. | yes, in D-06 and Topic 3: a heat-driven Nernst voltage in this geometry has the same symmetry and could share the dependence; no quantitative or thermal test is shown | none |
| E-01 | Fig. 5b shows clean, repeatable switching at 34.6 GHz. | yes: the verdict credits a response at selected frequencies up to 34.6 GHz; the partial verdict is about continuity and the unshown field-odd signature | none |
| E-03 | Supplementary Note 5 shows the emitter limits the band. | yes: the verdict is Cannot Evaluate for that reason | none |
| E-06, E-07 | Deviation from linear scaling is where the device stops responding proportionally; the attenuation was measured with a VNA. | yes, in E-05/E-06: the deviation is upward, as an offset produces, and no noise is given; Fig. S8 is missing and measures emitter-to-emitter transmission | none |
| F-02 | The DC response at 14.8–34.6 GHz is the same rectification as at 2 GHz. | yes: the field-odd test is not shown at those frequencies, and the mechanism is open (D-06) | none |
| F-03 | Broadband, μW-level operation and power delivery are each shown. | yes: one film, no NEP, no efficiency | none |

No Major verdict rests on an unverified source or on a source used beyond what it says, after the C-012 correction.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-012 was cited for the Nernst signal being largest in the vortex-liquid and fluctuation regimes; its abstract supports only a fluctuation Nernst signal near and above Tc | statements narrowed to what the abstract says; "peaks in the same regime" softened to "could peak" | 03_scrutiny/group_B.md, 03_scrutiny/group_D.md, 05_methods.md, 06_synthesis.md | B-04, B-10, D-06 | no: the alternative remains untested by the paper whatever its exact size, which is what the verdicts rest on |
| 2 | "Blocked by: none" line in C-02 against the template | line removed | 03_scrutiny/group_C.md | C-02 | no |
| 3 | run.json had citation_verification "partial" from Phase 0 | set to "all" from the citations table | run.json | none | no |
| 5 | F-04 listed E-07 under blocked-by; with E-07 now Partially Supported, F-04's partial verdict rests on its own missing evidence (Table S1, no NEP) | blocked-by removed; wording updated; F-03 wording updated | 03_scrutiny/group_F.md, claims.json | F-04, F-03 | no |
| 4 | E-07, a headline claim, was Unsupported (Major) with blocked-by E-06, while its own strongest reading stated a narrower form that stands (a response at source powers down to about 0.1 mW, which with the stated attenuation would be 1–10 μW). The validator flagged the Unsupported/Major pairing; the change is made on the merits, because the block's own strongest reading is a narrower form of the claim and the claim does not fail only through E-06 | verdict changed to Partially Supported, severity stays Major, blocked-by removed; strongest reading rewritten | 03_scrutiny/group_E.md, claims.json, 06_synthesis.md | E-07 | yes: Unsupported to Partially Supported |

Final sweep: after corrections, a search of every phase file for the former wording ("vortex-liquid and fluctuation regimes", "vortex and fluctuation regimes") found no remaining use attributed to C-012.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Four sources were read at abstract level only (C-005, C-008, C-011, C-012); the statements that cite them use only what their abstracts state.
