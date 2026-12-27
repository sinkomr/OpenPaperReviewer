# Verification log

Done in a fresh context: no. This session's tool offered no facility for spawning sub-agents, so, as SKILL.md allows, the whole method, Phase 7 included, was run by one agent. To make up for this, the checks below were done mechanically where possible (scripts that compare claim texts with the paper, recompute numbers and compare verdicts across files), not from memory.
Web access: yes
Run: fresh (the output folder did not exist at the start; not a resumed run). Sub-agents used: 0.

## 1. Sources

`scripts/verify_citations.py citations.json`: 8 matches, 1 mismatch.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Peyral and Rosenblatt, J. Phys. Colloq. 39, C6-583 (1978) | abstract | valid (record mismatch is in the registry: first author spelt "Feyral" in Crossref/OpenAlex; title, venue, year and pages agree with the paper's reference) | — | kept as confirmed; noted in citations.json |
| C-007 | Tsuei and Newkirk, J. Mater. Sci. 8, 1307 (1973) | metadata | could not open | — | kept as unverified; used only as context for F-05, no verdict rests on it |
| C-008 | Kulkarni et al., Int. J. Hydrogen Energy 37, 19092 (2012) | metadata | could not open beyond record | — | kept as unverified; used only for the citation-form point that the paper's Ref. [18] is a fuel-cell paper (the record title suffices) |
| C-009 | Gömöry, Supercond. Sci. Technol. 10, 523 (1997) | none | could not open (record matches) | — | kept as unverified; P-31 is marked as unverified judgement and no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources; C-005 full text, the others abstract). Each was re-read against the statement attached to it. C-001 supports "critical current peak at H=0" in 3D Josephson-contact assemblies. C-003 supports orientation-independent Ic. C-004 supports "peculiar quantum interference properties". C-006 supports percolating Nb chains and little proximity contribution above 10–12 wt% Nb. C-005 supports ⟨D⟩ = 2.2 µm, the 1–4 µm histogram, "Dm < 2.2 μm" and ρ = 1.785 grains/µm². C-002 supports Ic(T) and λ(T) measured across the coherence transition.

Additionally opened in Phase 7: arXiv:2610.36482v1, the superseded version of the paper (full text), to answer the defence for E-01 (see section 5). It is the paper's own earlier version, not an outside source, and is not in citations.json.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-03 | covered fraction ≈ 6.8 | 6.79 | 1.785 µm⁻² × π × (1.1 µm)² | yes |
| A-03 | Nb volume fraction ≈ 0.21 | 0.207 | (0.2/8.57)/(0.2/8.57 + 0.8/8.96) | yes |
| A-03 | expected ≈ 0.05 grains/µm² | 0.054 | 0.207/(π × 1.1²) | yes |
| C-04 | resolution ≈ 5 × 10⁻¹⁰ Ω cm | 5.0 × 10⁻¹⁰ | 10⁻⁷ Ω × 0.002 cm² / 0.4 cm | yes |
| C-04 | Eq. 20 gives 5 × 10⁻²³ Ω | 5.0 × 10⁻²³ | 10⁻²⁴ × 0.20 / (0.01 × 0.40) | yes |
| C-05 | ρ_n ≈ 7.8 × 10⁻⁷ Ω cm, ≈370 × ρ_Cu | 7.8 × 10⁻⁷; 368 | 1.56 × 10⁻⁴ × 0.002 / 0.4; ÷ 2.12 × 10⁻⁹ | yes |
| C-05 | Maxwell exact 0.57 vs 0.4 | 0.571 | (1 − 0.2)/(1 + 0.4) | yes |
| C-06 | Ic for 406 A/cm² ≈ 0.81 A; Cu10 0.37 A; 156 mA → 78 A/cm² | 0.812; 0.366; 78 | 406 × 0.002; 152.5 × 0.0024; 0.156/0.002 | yes |
| C-07 | dissipation ≈ 2 µW | 1.7 µW | 0.17 A × 10 µV | yes |
| Topic 3 | self-field ≈ 0.5 Oe | 0.53 Oe | I/(2w) = 0.17/(2 × 0.002 m) = 42.5 A/m | yes |
| D-01 | Eq. 5 gives ≈ 2 eV | 2.0 eV | 10²² × (1 meV/5 eV) × (10⁻⁵ cm)³ × 1 meV | yes |
| D-02 | ξ0·Tc ≈ 1.38 µm K; 168 nm at 8.2 K | 1.378; 168 | ħ × 10⁸ cm/s / (π × 1.764 kB) | yes |
| D-03 | 1430 − 1220 = 210 Å | 210 | subtraction | yes |
| D-04 | ξ = 129 / 148 / 170 Å; ξJ = 1118 / 1285 / 1478 Å | same | √(Φ0/(2πH) × f), f = 0.756, 1, 1/0.756 | yes |
| D-05 | λ0 (cgs) ≈ 532 Å; λ(2 K) = 535.95 Å | 531.8; 535.9 | √(mc²/4πne²); 535/√(1 − (2/8.2)⁴) | yes |
| D-05, B-05 | Hc2/Hc1: GL 15.6 for κ = 2.86; measured 37.5 | 15.56; 37.50 | 2κ²/ln κ; 15000/400.03 | yes |
| D-06 | kB × 7.31 K = 1.0093 × 10⁻²² J | 1.0093 × 10⁻²² | product | yes |
| E-02 | period 23 Oe (ζ = 0.27); 97 Oe for ζ = 0.065 | 23.3; 96.7 | 2π/(2.7 × 1.5/15); 2π/0.065 | yes |
| E-08 | ⟨a⟩ = 8.6 × 10⁻⁹ cm²; R = 0.524 µm; d = 1.047 µm | 8.616 × 10⁻⁹; 0.5237; 1.0474 | Φ0/24; √(a/π); 2R | yes |
| Synthesis App. A | totals 4/6/18/10/3 of 41 | same | count of claims.json | yes |

## 3. Quotations

All 41 claim texts were compared mechanically with the extracted text of the paper, ignoring whitespace and quotation marks. 26 matched exactly. The other 15 contain equations, sub- or superscripts or symbols that the extraction splits across lines (A-02, A-03, B-03, B-04, C-01, C-02, C-06, C-07, D-03, D-05, D-06, E-06 and others). Each of these was checked by eye against the rendered page and follows it. Two were corrected: B-07 began "the system" where the paper has "there is clearly a system", and D-03 had "21 Å greater" where the paper prints "21 Ågreater". Both were fixed in the registry, the Group B and D files and claims.json. The quotations attached to every scrutiny block were also checked by script: each contains the registry text.

## 4. Consistency

Verdict, severity, tier and confidence were compared by script across the scrutiny blocks (the source of claims.json) and synthesis Appendix A: no differences. Headline flags in claims.json come from the registry. The headline table in synthesis section 9 lists the 12 claims flagged as headline.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-01 | "The Ic(H) figure exists: it is Fig. 26 of our v1." | partly; answered now | Verified: v1 (p. 37) has the diagram, Ic/Ic0 at 4 K in about 5 Oe steps. The tail excursions are about the size of the point-to-point scatter, with no error bars or repeat sweeps, and Ic drops abruptly between 50 and 55 Oe. Note added to E-01 and to synthesis Appendix C. Verdict kept: v2 is the version reviewed, and the v1 figure would not by itself settle the claim. |
| E-02 | "The period was read from the data; the model curve only guides the eye." | yes | The text says the period is estimated "from this curve (dashed line for the exponent 2)". In v1 the 24 Oe dotted lines are drawn on the model curve. Kept. |
| E-05, E-09 | "Exponent 2 is used only to display the oscillations more clearly; the fit is Eq. 45." | yes | The paper uses the exponent-2 curve for the agreement ("excellent agreement") and the period. Kept. |
| E-04, E-07 | "The Rosenblatt model predicts these oscillations; the agreement supports interference." | yes | The model's oscillation scale is set by R/λc (sample size), while Eqs. 57–62 treat it as a single-junction flux quantum. Model agreement with adjustable exponent is not discriminating. Kept. |
| B-02, F-01 | "Two-step shielding in a Cu matrix is the standard signature of Josephson-coupled grains." | yes | The review accepts weak intergranular coupling (Partially Supported). The mechanism through Cu is not distinguished from percolating Nb chains [C-006]. Kept. |
| B-01 | "The double transition is in magnetization; transport confirms Tc." | yes | That is the narrower reading given. The abstract says transport reveals it and that it depends on current. Kept. |
| B-05 | "The fields are marked on the figures; precision reflects instrument resolution." | yes | No criteria are given; sample attribution conflicts (Fig. 12 caption). Kept. |
| C-07 | "Figs. 17 and 18 may be different runs." | yes | The review notes that nothing says so; the inconsistency stands as presented. Kept at Partially Supported. |
| A-03, E-08 | "ρ is per a different area unit; d_m is centre to centre." | yes | The definitions are not given. With any definition, ⟨D⟩ = 2.2 µm (source histogram) and "> 2.2 µm" in the paper contradict "nanometric" and the 1.0475 µm grain size. Kept. |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-07 quote began "the system" | "there is clearly a system …" | 02_claims_registry.md, 03_scrutiny/group_B.md, claims.json | B-07 | no |
| 2 | D-03 quote spacing "21 Å greater" | "21 Ågreater" as printed | 02_claims_registry.md, 03_scrutiny/group_D.md, claims.json | D-03 | no |
| 3 | C-005 cited with year 2024 only | arXiv 2023 and SSRN 2024 given | citations.json, 06_synthesis.md | — | no |
| 4 | Synthesis said the missing diagrams were not on arXiv; v1 has them | Reworded: absent from v2, present in v1; note on what v1 shows | 06_synthesis.md, 03_scrutiny/group_E.md | E-01 | no |
| 5 | Blocked-by entries on claims that fail on their own grounds (B-08, C-05, D-03 to D-06) (Phase 3) | Removed | 03_scrutiny/group_B.md, group_C.md, group_D.md | those claims | no |
| 6 | Headline flags of A-01, E-08, F-03, F-05 (Phase 2, before verdicts) | Set to not headline, since the title and abstract do not depend on them; reasoning in the registry preamble | 02_claims_registry.md | A-01, E-08, F-03, F-05 | no (decided before verdicts) |

On item 6: the headline flags were set at the end of Phase 2, before any verdict was given. They were not changed to satisfy the validator. The validator's headline-severity rule was read at that point, and the flags were set on the stated merits. F-03 ("nanometric") is a descriptor in the title and abstract, but no conclusion depends on the grains being nanometric rather than micrometric. With the flag set to not headline its severity is Minor; if a reader treats it as a headline claim, the rubric would make it Critical.

Final sweep: no source was marked as an error, so no search for an erroneous source was needed. A search of every phase file for C-007, C-008 and C-009 found them only as context, citation-form or checklist-benchmark uses, never as the basis of a verdict.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-007 (Tsuei and Newkirk 1973): the context remark in F-05 and ref_26.md that superconductivity in Cu–Nb was studied before.
- C-008 (Kulkarni et al. 2012): the citation-form point that the paper's Ref. [18] is unrelated to its sample images.
- C-009 (Gömöry 1997): checklist item P-31 (marked as unverified judgement).
- The Ginzburg–Landau ratio Hc2/Hc1 ≈ 2κ²/ln κ used as a consistency flag in B-05 and D-05 is recalled theory, not from an opened source; no verdict rests on it.
