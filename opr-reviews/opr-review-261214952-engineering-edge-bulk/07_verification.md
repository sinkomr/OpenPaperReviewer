# Verification log

Done in a fresh context: no. The tool provided no way to start a sub-agent in this session, so the whole method, including this phase, was run in one agent, as SKILL.md allows. The checks below were done by re-opening sources and recomputing with scripts, not from memory of the earlier phases. The run was not resumed; it started from an empty output folder.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | [50] Albertin and Pereyra, Microelectron. Eng. 77, 144 (2005) | metadata | could not open | none | kept as unverified; A-02 does not depend on it (C-005 supports the HfO₂ value) |

Valid: C-001, C-002, C-003, C-004 (full text, quotations re-matched by script against the downloaded texts), C-005, C-006, C-007, C-008, C-009, C-010, C-011 (abstracts, quotations taken from the OpenAlex abstract records) (11 sources). `scripts/verify_citations.py` on `citations.json`: 12 matches, no notices. Ref. [60] (book) is mentioned in the review only as the paper's source of the 13.8 coefficient and is not relied on; the equivalent coefficient β ≃ 14 is from C-003.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04, B-03, Topic 7 | λ ≈ 5.0 µm (SiO₂/Si₃N₄), 7.4 µm (HfO₂) from Gedges | 5.03, 7.36 µm | λ = (h/e²)·Gedges·L/2 = 25 813 Ω × 13 µS × 15 µm; × 19 µS | yes |
| B-05 | 100 %, 77 % | 2.00, 1.77 | 5.2/2.6; 7.8/4.4 | yes |
| B-05 | ±16 %, ±42 % | 0.159, 0.416 | ratio × √[(σ₁/x₁)² + (σ₂/x₂)²] | yes (corrected from ±43 %, see §6) |
| B-05 | ≈73 %, ≈56–70 % vs least-trained up-sweep | 1.73; 1.56–1.70 | 5.2/3.0; 7.8/5.0 to 7.8/4.6 | yes |
| A-07 | ρb ≈ 6.4 R; R ≈ 0.77 MΩ at 4.2 K; 1.5–3 kΩ at 80–110 K | 6.41; 0.765 MΩ; 1.56–3.12 kΩ | 2π/ln(800/300); 4.9 MΩ/6.41; (10–20 kΩ)/6.41 | yes |
| E-07 | g(0) ≈ 1.0 × 10¹² cm⁻² eV⁻¹ | 1.007 × 10¹² | 0.1 × 17.4/(e²d), Gaussian e² = (4.803 × 10⁻¹⁰)², d = 1.2 × 10⁻⁵ cm, × 1.602 × 10⁻¹² erg/eV | yes |
| E-07 | ξ ≈ 310, 350, 405 nm | 309.5, 349.8, 404.9 nm | ξ = [13.8/(g kB TM)]^(1/2) for TM = 166, 130, 97 K | yes |
| E-07 | R ≈ 270 nm (10 K), 470 nm (2 K) | 274, 469 nm | ⅓ × 350 nm × (130/T)^(1/3) | yes |
| E-02 | ≈250 h/e² at 3 K for −1 V | 253 h/e² | 5.6 × exp[(166/3)^(1/3)] | yes |
| F-01 | 0.2 µS ↔ 5 MΩ/□; 5.9 MΩ/□ ↔ 0.17 µS; 3.3 ↔ 0.30 µS | 5.0; 0.169; 0.303 | 1/σ | yes |
| F-04 | bulk ≈30 kΩ vs edge ≈75 kΩ | 30.0, 74.5 kΩ | 20 kΩ/□ × 30/20; (h/e²) × 30 µm/(2 × 5.2 µm) | yes (edge value assumes ℓ = 30 µm; order of magnitude is what the argument uses) |
| F-04 | ≈250-fold fall 4.2→80 K | 245 | 4.9/0.02 MΩ/□ | yes |
| E-04 | ħv ≈ 0.4–0.5 eV·nm, v ≈ 6–8 × 10⁵ m/s | 0.40–0.50; 6.1–7.6 × 10⁵ | ħv = Δ × (20–25 nm), Δ = 20 meV | yes |
| D-01 | training gain over Vg,min = 0 V up-sweep ≈4.4×, 2.2×, 1.4× | 4.4, 2.2, 1.4 | 4.0/0.9; 2.7/1.25; 2.2/1.55 (values read from Fig. 3) | yes |

## 3. Quotations

All 38 claim texts in the registry were compared by script with the paper's extracted text (whitespace and hyphenation normalised; ellipses split into segments). All match. E-01's first segment spans the in-line equation, whose fragments the text extraction places between "is" and "well"; in the rendered PDF the sentence reads as quoted. The verbatim quotations in the scrutiny blocks are the registry texts. Quotations from C-001 to C-004 were matched against the downloaded full texts; abstract quotations were copied from the abstract records.

## 4. Consistency

Verdict, severity and confidence were compared by script between the scrutiny blocks (source of `claims.json`) and Appendix A of the synthesis: no differences. Tiers in Appendix A match the registry.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-06 | The HfO₂ device is longer in all three states, each by 2–3 times the fit uncertainty, and both devices come from one wafer. | yes, in B-06: the fit uncertainty does not include device-to-device spread, which Ref. [19] found to be ≈5× on one wafer (C-001) | none |
| B-05 | The text states the baseline explicitly ("Relative to these down-sweep values"). | yes, in B-05: the abstract does not; the HfO₂ value carries ±42 % | none |
| C-01 | The sentence says only "suggests". | yes, in C-01: the claim is graded Partially Supported, not Unsupported, for that reason; severity Major because it carries the dielectric half of the headline | none |
| D-02 | The reference state is defined in the caption, and Fig. 3 shows training gains at every temperature. | yes, in D-01 (Supported) and D-02: the gain over the least-trained up-sweep is ≈1.4× at 60 K and is not shown at 80 K; the series was not reset | none |
| F-01 | The paper says the comparison "does not isolate the influence of gap size"; if the wafer-A values are lower bounds, the direction holds. | yes, in F-01: the direction is accepted as a bound; the size and the S4 inference are what is not established | none |
| F-03 | Training improves both edge and bulk; the dielectric improves edges; "complementary" is accurate. | yes, in F-03: "simultaneously" is not shown in any device, and Table S1 shows no bulk benefit from HfO₂ | none |
| F-04 | "Promising route" is an outlook, not a claim of 77 K operation. | yes, in F-04: graded Partially Supported (the direction of improvement stands), not Unsupported | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | HfO₂ gain uncertainty stated as ±43 % | ±42 % (0.416) | 03_scrutiny/group_B.md, 06_synthesis.md, claims.json | B-05 | no |
| 2 | (Phase 3) Q-5 read Fig. 2(b) at low resolution as ≈6.2–6.7 µm near −5 V | re-read at 250 dpi: ≈7.3 µm, consistent with Gedges; Q-5 marked resolved | 00_extraction.md | B-03 | no |
| 3 | (Phase 3) an edge-only estimate of R03,12 was first used as evidence of a discrepancy for HfO₂ | the estimate depends on the unstated contact width; reworded as inconclusive | 00_extraction.md, 03_scrutiny/group_A.md | A-05, A-06 | no |
| 4 | (Phase 3) E-03 bundled the ES and Mott estimates | split into E-03 (ES, Cannot Evaluate) and E-07 (Mott, Supported) | 02_claims_registry.md, 03_scrutiny/group_E.md | E-03, E-07 | n/a (split) |

No verdict, tier or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error; C-012 is unverified and is used only in A-02, where it is not decisive).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-012 (Ref. [50], SiO₂/Si₃N₄ permittivity 5–6), cited in A-02; the verdict there does not depend on it.
