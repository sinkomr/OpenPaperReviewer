# Verification log

Done in a fresh context: no. The tool in this run offered no foreground sub-agent, so the whole method, Phase 7 included, ran in a single agent, as SKILL.md allows. The checks below were done by re-opening the sources and recomputing, not from memory of earlier phases. This was not a resumed run.
Web access: yes

## 1. Sources

No source had a result of error. Two sources were deliberately checked only as bibliographic records:

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Lin et al., ACS Energy Lett. 9, 298 (2024) | metadata | could not open | none | kept as unverified; used only for its subject (title), no verdict rests on it |
| C-009 | Liu et al., Phys. Rev. B 112, 155301 (2025) | metadata | could not open | none | kept as unverified; used only for its subject (title), no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). `scripts/verify_citations.py citations.json` reported 9 matches, no mismatches, and no correction or retraction notices. For each of the seven, I re-read the quotation in `citations.json` against the text fetched in this run (OpenAlex abstracts for C-001 to C-006; the arXiv full text for C-007). Each supports the specific statement the review attaches to it. C-002 and C-003 are used only for what their abstracts say, and for the absence of a B value there. The review draws no negative conclusion about the paper from them; E-05 is Cannot Evaluate.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | pump area 4.66e-3 cm² | 4.655e-3 | π/4 × 0.0767² / cos 7° | yes (paper: 4.7e-3) |
| C-02 | probe area 3.23e-5 cm² | 3.227e-5 | π/4 × 0.0063² / cos 15° | yes (paper: 3.2e-5) |
| C-02 | lateral uniformity 0.995 | 0.9953 | exp(−4 ln2 (31.5/767)²) | yes |
| C-03 | τc ≈ 12 ps | 12.1 ps | 1/(1e5 + 1.3e-9·7e18 + 1.5e-27·(7e18)²) | yes |
| C-05 | 3/2 N kB ≈ 145 J m⁻³ K⁻¹; ratio ≈ 280 | 145.0; 275.9 | 1.5 × 7e24 × 1.381e-23; 4e4/145 | yes |
| C-05 | excess energy 0.666 eV; ~5000 K | 0.6658 eV; 5153 K | 1239.84/520 − 1.7185; (2/3) × 0.666/8.617e-5 | yes |
| C-04 | τep = 0.28 ps | 0.278 ps | 4e4/1.44e17 | yes |
| C-08 | τpl = 10 ps; Cl = 1.87e6 | 10 ps; 1.87e6 | 1.87e5/1.87e16; 2200 × 850 | yes |
| C-06 | D = 18, 7.0, 2.5 nm²/ps | 18.0, 6.99, 2.54 | µ × kBT/e (0.02542 V) × 100 nm²ps⁻¹/(cm²s⁻¹), µ = 7.1, 2.75, 1 | yes |
| C-01 | µe = 7.33 cm² V⁻¹ s⁻¹ | 7.33 | eτD/m* with τD = 0.5 fs, m* = 0.12 m0 | yes |
| E-03 | N* = 8.7e17; range 4e17-1.8e18 | 8.67e17; 4e17; 1.8e18 | B/C; 0.8e-9/2e-27; 1.8e-9/1e-27 | yes |
| E-06 | ratio 65 | 65.2 | 1.5e-27/2.3e-29 | yes |
| E-02 | absorbed fraction 0.59 (233 nm), 0.56 (355 nm) | 0.587; 0.555 | ⟨N0⟩·d/(Φ/Es) with Φ/Es = 1.309e14 cm⁻² at 50 µJ/cm² | yes |
| D-05 | Fermi exponent −12.6; factor ≥ 0.999997 | −12.59; 0.9999966 | (2.48 − 2.8)/0.02542 | yes |
| E-08 | CN² = 1.5e11 to 1.5e13 s⁻¹; ~7 ps to ~70 fs | 1.5e11, 1.5e13; 6.7 ps, 67 fs | 1.5e-27 × (1e19)², (1e20)² | yes |
| A-05 | fringe period ≈ 62 nm | 62.2 nm | 520/(2√17.5) | yes |
| C-07 | LD ≈ 15 nm early, ≈ 69 nm late | 14.7; 68.9 | √(18 × 12); √(2.5 × 1900) | yes |
| F-03 | √(2Dt) ≈ 20 nm | 20.5 nm | √(2 × 7 × 30) | yes |
| F-03, F-04 | contrast ~7 → ~1.6; factors 4.4, 2.4 | read from Fig. 6(c) at 250 dpi | 7/1.0; 1.6/1.0; 7/1.6; 3.3/1.35 | yes, within reading uncertainty |
| D-02, D-03 | CS ≈ −0.3 (0.1 ps), ≈ 0 (5 ps), ≈ −0.18 (30 ps), ≈ −0.37 (100 ps) | read from Fig. 6(a) | −0.4(1 − (ΔTp − ΔTl)/3.25 K) | yes, within reading uncertainty |
| D-09 | 355 nm ΔR/R overshoot ~30-40% | 12/9, 11/8, 7.1/5.2 = 1.33, 1.38, 1.37 | read from SM Fig. S6 at 160 dpi | yes |

## 3. Quotations

All 42 claim texts in `claims.json` were compared programmatically with the pdftotext output, after normalizing whitespace and symbols. 40 matched exactly. Two (A-05 and B-03) matched only after accounting for a page-number insertion (A-05, across pages 4-5) and a column break (B-03, p. 5) in the extracted text. Both were checked against the rendered pages and are verbatim. The locations were spot-checked against the rendered pages for all headline claims. The quotations from sources in `citations.json` were compared with the fetched texts.

## 4. Consistency

`claims.json` and the synthesis Appendix A were generated from one table, and each verdict, severity, confidence and blocked-by list was compared with the Phase 3 blocks. No differences. After the corrections in section 6, the group summaries add up to 16 Supported, 18 Partially Supported, 6 Unsupported, 1 Contradicted, 1 Cannot Evaluate (42). These match claims.json and synthesis Appendix A.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-01 | The fluence series was measured; only representative data sets are shown. | yes: p. 6 ties the ranges to "both films", and SM III B says a global fit was beyond scope | none |
| E-02 | Fixed B and C reproduce two films, ~4× apart in density, over three decades of time, which constrains both terms. | yes: credited in the strongest reading; that is why the verdict is Partially Supported, not Unsupported | none |
| E-04 | The two films straddle N*, so both orders are needed. | yes: no B-only or C-only fit is shown (E-02, E-04) | none |
| E-07 / E-08 | Including localization and both orders is physically better motivated than earlier analyses. | yes: plausibility is noted; what is missing is the demonstration (constant-CS refit; the earlier regimes) | none |
| D-03 | The text reports per-delay fits in which CS settled at −0.4 after ~5 ps; the SM form is a smooth stand-in. | partly: SM III A says the form was used for "all results shown", and no such fits appear | confidence kept at Medium; verdict kept |
| D-06 | ± 1 reflects the range over which the late-time spectra fit; the SM window was chosen to match. | yes: not documented as an uncertainty evaluation; degeneracy with ΔTp remains | none |
| D-09 | Misfits are modest and all qualitative features are captured. | yes: stated in the strongest reading | none |
| C-05 | Te is by design an effective energy variable defined through Ce. | yes: that is the narrower form accepted | none |
| E-08 | "Addresses" does not mean "resolves"; the paper contributes a new estimate in a model that includes both orders. | yes, after re-examination: the weak reading holds | verdict changed from Unsupported to Partially Supported (correction 4) |
| C-06 | "Observe" refers to the model. | yes: the narrower statement is then true by construction and is not what the sentence asserts; Unsupported kept | none |
| F-01 / F-02 / F-03 / F-06 | The model reproduces depth-integrated data for two thicknesses with one parameter set, which constrains the depth physics. | yes: credited in each strongest reading | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Synthesis Appendix B first listed C-002 and C-003 as unverified, although their abstracts confirm the statements the review attaches to them | set to confirmed, with a note on the limited use | 06_synthesis.md, citations.json | E-05 | no |
| 2 | Two paper references ([63], [47]) were described from their titles without a citation id | added C-008 and C-009 as unverified (metadata) and referenced them in group C | 03_scrutiny/group_C.md, 06_synthesis.md, citations.json | C-01, C-05 | no |
| 3 | The headline flag on F-07 (introduction sentence) duplicated F-01's "transferable" | F-07 set to non-headline; severity Minor kept on its merits (a narrower form holds and no headline depends on it) | 02_claims_registry.md, claims.json | F-07 | no |
| 4 | E-08 had been judged against the stronger reading "resolves". The paper's verb is "addresses", and its weak reading (contributing a new model-based estimate of order and rate near 1e18 cm-3) is established in part. This was found while re-examining the claim after validate_review.py flagged that an Unsupported headline must be Critical. The verdict was changed because, on the merits, a narrower form stands; it was not changed to satisfy the script. | verdict Unsupported → Partially Supported; severity Major kept (a narrower form of a headline claim stands) | 03_scrutiny/group_E.md, 06_synthesis.md, claims.json | E-08 | yes |
| 5 | D-03 (CS ≈ −0.4 after ~5 ps) was flagged as headline because it appears in the Conclusions. Phase 2 defines headline claims as those the title and abstract depend on. The abstract mentions only "progressive carrier localization in time", which is F-02, and never the CS value or its timing. Re-examined when validate_review.py flagged that a Contradicted headline must be Critical. | headline flag cleared; verdict Contradicted and severity Major kept. If D-03 fails, the conclusion about the localization parameter changes, but the title and abstract survive. | 02_claims_registry.md, 03_scrutiny/group_D.md (note), 00_extraction.md (note), 06_synthesis.md, claims.json | D-03 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (C-05: that ref. [63] concerns lead-halide perovskites, from its title); C-009 (C-01: that Gep comes from a study of polycrystalline Si, from its title). Neither carries a negative verdict on its own. Also recorded as limits: six sources were read as abstracts only, and E-05 is Cannot Evaluate because Esser's B value and fit window are not visible in the abstracts.
