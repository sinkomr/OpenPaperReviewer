# Verification log

Done in a fresh context: no. The tool session that ran this review had no sub-agent tool, so all phases, including this one, were run by one agent in one context, as SKILL.md allows. The checks below were done by re-opening every source and the paper rather than from memory, but the checker is not independent of the reasoning that produced the review.
Web access: yes

Run history: not a resumed run (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Kupriyanov and Lukichev, Sov. J. LTP 6, 210 (1980) | metadata | could not open | none | kept as unverified; no verdict rests on it |
| C-011 | Cornelissen et al., Nat. Phys. 11, 1022 (2015) | full text (arXiv) | error | unsupported | proposed as benchmark for P-32, does not address cross-device correction; dropped, P-32 kept as unverified judgement |
| C-007 | Clem and Kogan, PRB 86, 174521 (2012) | full text | valid after correction of the review's quotation | other (quotation misread from the PDF text layer) | quotation and four statements corrected, see Section 6 #1; status corrected (error type other), since the source as now quoted supports the statements |

Valid: C-001 (abstract only; used only for the regime restriction the abstract states), C-002, C-003, C-004, C-006, C-008, C-009, C-010 (8 sources); C-007 valid after correction. Each was re-opened in this phase and its quotation compared with the source text: C-002 (arXiv:2004.09467 v1, temperature-dependence paragraph), C-003 (Sec. III after Eq. (14)), C-004 (abstract; introduction on λL), C-006 (abstract; replaced in Phase 7 by the exact abstract sentence, Section 6 #2), C-007 (p. 9, after Eq. (60), checked against the rendered page), C-008 (abstract), C-009 (Sec. on the model, gs(T)), C-010 (introduction). C-001: the OpenAlex abstract reads "iess than" (an OCR slip in the record); the review quotes it as "less than".

All 41 paper references were checked by `scripts/verify_citations.py` in Phase 1 (40 matches; the one flagged mismatch, [31], is an umlaut encoding artefact).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | difference 0.00052, combined σ 0.00051 | 0.00052; 0.000512 | 0.00191 − 0.00139; sqrt(0.000392² + 0.000330²) | yes |
| A-10 | 4.0 × 10¹⁰ A/m² | 4.0 × 10¹⁰ | 1.2e-3 A / (3e-6 m × 10e-9 m) | yes |
| A-10 | 5.0 × 10⁹ A/m² per mA | 5.0 × 10⁹ | 1e-3 / (10e-6 × 20e-9) | yes |
| A-10 | 7.5 × 10⁹; 3.33 × 10¹⁰; 4.49 × 10¹⁰ A/m² | same | 1.5e-3/2e-13; 1e-3/3e-14; 1.347e-3/3e-14 | yes |
| C-07 | ratios 200 and ≈670 | 200; 667 | 30/0.15; 30/0.045 (fields read from Fig. 7) | yes |
| C-08 | ≈1670; ≈3750 | 1667; 3750 | 30/0.018; 30/0.008 | yes |
| D-02 | factor 1.123; 1.347 mA | 1.1229; 1.3475 | sqrt(40.584/32.186) = sqrt(1.2609); × 1.2 | yes |
| D-02 | I² scaling 1.26 of control: ≈123 nV (2 K), ≈92 nV (3 K) | 122.9; 92.0 | 97.5 × 1.2609; 73 × 1.2609 | yes |
| D-01 | B ≈ 156 nV (2 K), ≈124 nV (3 K) | 156; 124.5 | B = A(0) + ΔA/(M−1): 125 + 17/0.55; 97 + 11/0.4 (values read from Figs. 3, 4(b)) | yes (approximate readings) |
| D-01 | 10% change in B changes M − 1 about twofold | B − A(0) ≈ 31 nV; ±15.6 nV → 15-47 nV → M − 1 × 2.0 or × 0.67 | (B ± 0.1B) − A(0) | yes |
| D-03 | Δ/Δ0 = 0.66 at Is/Ic = 0.75 | 0.661 | sqrt(1 − 0.75²) | yes |
| D-03 | GL: j/jd = 0.74 at f² = 0.9; Δ/Δ0 ≈ 0.95 at j/jd = 0.75 | 0.739; 0.947 | (3√3/2) f² sqrt(1 − f²) with f² = 0.9; root of the same at 0.75 (upper branch) | yes |
| D-03 | 1 − Δ/Δ0: 0.34 against 0.05, about sixfold | 0.339; 0.053; 6.4 | 1 − 0.661; 1 − 0.947 | yes |
| D-04 | Ic(0) ≈ 2.33 mA; rises 1.34, 0.99, 0.77, 0.72 K | same | Ic(0) = 2.22/[1 − (2/6.5)²]^0.504; T = 6.5 sqrt(1 − (Ic/Ic(0))^(1/0.504)) for Ic = 2.0, 1.84, 1.58, 1.1 mA | yes |
| Group D note, D-07, D-09 | M at largest currents for δμ = 0.1-100 µeV (e.g. 1.53 at 2 K, 1 µeV) | same | numerical integration of Eq. (3) (reviewer's script, two branches, substitution ε = Δ cosh u) | yes (rerun) |
| D-08 | GL-based M(1.5 mA) ≈ 1.09 (2 K), 1.06 (3 K) | 1.087; 1.063 | Eq. (3) with Δ from the GL relation above, Ic with ac on | yes |
| D-12, B-04 | J(0)/J_N = 1.98, 2.69, 3.31, 3.37 | same | Eq. (3) numerator at Is = 0, δμ = 1 µeV, divided by δμ | yes |
| E-01, synthesis | strip "much wider than its Pearl length" | Λ = 2λ²/d ≈ 1-2.3 µm for λ = 100-150 nm, d = 20 nm, against W = 10 µm | λ is a typical thin-Nb value assumed by the reviewer, not taken from a source opened in this run | estimate only; marked as such in Appendix C of the synthesis |

## 3. Quotations

All 41 claim texts in `02_claims_registry.md` and `claims.json` were compared programmatically with the paper's text layer (normalized for whitespace, hyphenation and symbols): 36 matched exactly. A-06 matched once a figure caption that interrupts the sentence in the text layer was accounted for. D-01, D-02, D-03 and D-06 contain equations that the text layer breaks up; they were compared by eye with the rendered pages 4-5 and 7 and are verbatim apart from the typesetting of symbols (JsQ for the superscripted quantity, √(…) for the radical). Locations were checked against the rendered pages. Quotations of the paper inside the scrutiny blocks were checked the same way for the passages they cite.

## 4. Consistency

A script compared verdict, severity, confidence and blocked-by for every claim between the scrutiny blocks, the synthesis Appendix A table and `claims.json`: no differences. Group summary counts were rechecked; the Group D summary was corrected in Phase 3 (from 5 to 4 Supported and from 1 to 2 Contradicted) before Phase 7. Totals: 24 Supported, 7 Partially Supported, 8 Unsupported, 2 Contradicted, 0 Cannot Evaluate.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-03 | Eq. (2) is offered only as an estimate ("may be estimated"), taken from [29]; it is a reasonable phenomenological interpolation with the measured Ic as scale. | yes, in D-03 (Alternatives) and Topic 4: as an estimate it still sets the quantitative agreement, and with the standard GL relation the suppression is about six times smaller; the paper's own β = 0.504 indicates Ic is not the depairing current. Because [29] could only be read as an abstract, confidence is Medium. | none |
| D-08 | Eq. (3) reproduces the data at four temperatures with no adjustable parameter; δμ hardly matters. | yes, in D-07 (Supported) and D-08: the agreement is real but depends on Eq. (2) and on B; with a standard gap relation the prediction falls about sixfold short for the B used. | none |
| D-02 | App. D explains the correction; the local spin Seebeck amplitude is a standard calibration of the injector. | yes, in D-02: it calibrates the injector only; App. D itself names detector-side properties that vary; B is not reported. | none |
| D-01 | The assumptions are stated openly, and the control shows that only the Nb channel changes with Is. | yes, in D-01: accepted for within-device changes (hence Partially Supported), not for the cross-device normalization. | none |
| B-02 | The angle dependence, the even-in-current extraction, the absence in the control and the agreement with [20,21] identify the quasiparticle ISHE. | yes, in B-02: these establish magnon spin current into the Nb; the ISHE identification needs the tests used in [20], and the temperature trend is opposite to [20]. | none |
| E-01 | The control, the 2-5 K temperature dependence and the model together point to gap suppression; no alternative is proposed that fits all three. | yes, in E-01: the first two are consistent with any superconducting-state, interfacial, even-in-current effect; the third is the decisive one and is undermined by D-03 and D-02. The verdict already credits the narrower statement. | none |
| E-03 | The decrease of the magnon signal is itself the signature of the quasiparticle channel, hence "direct". | yes, in E-03: the quasiparticle signal's dependence on Is is not measured; the link is through the model. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The Clem and Kogan quotation was taken from the PDF text layer as "f0 (2/3 ≤ f0 ≤ 1)"; the rendered page reads "f0 (√(2/3) ≤ f0 ≤ 1)", with f the reduced order parameter (not its square). Four sentences said the order parameter stays above "2/3". The numerical conclusions (Δ ≥ 0.82 Δ0 at the depairing current; 0.95 Δ0 at 75% of it) were already computed with the correct GL relation. | Quotation and sentences changed to √(2/3) ≈ 0.82 | 03_scrutiny/group_D.md, 01_checklist_and_references.md, 05_methods.md, 06_synthesis.md, citations.json | D-03 | no |
| 2 | ref_34 and C-006 quoted a paraphrase ("We show that…") as the abstract | Replaced with the exact abstract sentence | 04_references/ref_34.md, citations.json | D-09 | no |
| 3 | P-32's proposed benchmark (C-011) does not address cross-device correction | Benchmark dropped (status removed), P-32 marked unverified judgement | 01_checklist_and_references.md, citations.json | D-01, D-02 (no reliance) | no |
| 4 | Group D summary miscounted verdicts | Recounted (4 Supported, 2 Contradicted) | 03_scrutiny/group_D.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of C-011 other than its record of removal (Phase 1 text and `citations.json`), and no remaining "2/3" quotation without the square root.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (Kupriyanov and Lukichev [22]) is mentioned only as a reference of the paper that could not be read (ref_22.md, synthesis Sections 6 and C); no verdict or statement of the review rests on its content. C-001 (Bardeen [29]) is confirmed at abstract level only, for the regime restriction its abstract states.
