# Verification log

Done in a fresh context: no (this tool session had no sub-agent tool, so the whole method, including this phase, ran in one agent; SKILL.md allows this). The check was made by re-opening every source and re-reading the paper passages rather than from memory, but a reader should weigh it as a self-check.
Web access: yes

Run notes: not a resumed run (the output folder did not exist at start). No sub-agents were used in any phase. The request said the run was automated, so no question was asked at intake and the post-Phase-2 summary was not sent mid-run.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Veyssié et al. 1965 [21] | metadata | could not open | | kept as unverified; F-07 is Cannot Evaluate; no negative verdict rests on it |
| C-005 | Smith & Luo 1967 [37] | metadata | could not open | | kept as unverified; F-03 judged on C-001 instead |
| C-009 | Young & Ziegler 1952 [42] | metadata | could not open | | kept as unverified; F-07 Cannot Evaluate |
| C-010 | Chen et al. 2021 [44] | metadata | could not open | | kept as unverified; C-05 Cannot Evaluate; C-02/C-04 verdicts rest on the paper's own figures |
| C-012 | Ziegler et al. 1953 [22] | metadata | could not open | | kept as unverified; F-03 judged on C-001 |
| C-013 | Sears 1992 (neutron scattering lengths) | none | could not open (host blocked) | | kept as unverified; the reasoning it supports is marked as recalled, and only supports positive findings (B-01) or is one of several bases (B-02, B-05) |

Valid: C-001, C-002, C-003, C-006, C-007, C-008, C-011 (7 sources). Each was re-opened in this phase and its quotation in `citations.json` compared with the source text; all 13 records were re-checked with `scripts/verify_citations.py` (13 matches; C-009's title was compared by hand and agrees).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | 11.7% | 0.1167 | 98 / 840 | yes |
| E-02, G-01 | ΘD ≈ 237 K | 237.5 K (235 K for 1.94 atoms) | (12π⁴·2·R / 5β)^(1/3), β = 0.29e-3 J mol⁻¹ K⁻⁴ | yes |
| D-05 | Vm ≈ 22.4 cm³ mol⁻¹ | 22.40 | a³/4 · NA, a = 5.299 Å | yes |
| D-05 | µ0Hc(0) ≈ 0.06 T | 577–601 G | 2.435 · √(γV) · Tc, γV = 1.72e3 erg cm⁻³ K⁻², Tc = 5.71–5.95 K | yes |
| D-05 | Hc2/Hc ≈ 20 | 19.8 | 1.15 / 0.058 | yes |
| E-01 | normal-state line 6.2 / 11.1 / 12.6 / 14.3 at T² = 8 / 25 / 30 / 36 | 6.18 / 11.11 / 12.56 / 14.30 | 3.86 + 0.29 T² | yes |
| E-01 | γeTc ≈ 23; γe·2.8 ≈ 11; excess ≈ 10 mJ mol⁻¹ K⁻¹ | 22.8; 10.8; 10.9 | 3.86 × 5.9; 3.86 × 2.8; 3.5 × (5.9 − 2.8) | yes |
| E-01, E-03 | ΔC/γeTc ≈ 0.4–0.9 | 0.36–0.88 | (1.4 to 3.4) / 3.86 | yes |
| E-01 | La fraction ~10–20 mol% | 9–23% | (1.4 to 3.4) / (1.5 × 10), recalled γLa ≈ 10 | yes (order of magnitude; recalled input) |
| E-05 | N ≈ 0.13 for 4πχ = −1.15 | 0.130 | 1 − 1/1.15 | yes |
| C-03 | x ≈ 0.037 | 0.0370 | 1/27 | yes |
| D-04 | WHH ≈ 1.6 T | 1.58 | 0.69 × 5.71 × 0.4 | yes |
| D-01 | RRR ≈ 2.3 | 2.35 | 270 / 115 | yes |
| F-05 | LaO lattice ~3% smaller | 2.9% | (5.299 − 5.1451) / 5.299 | yes |
| B-06, Fig. 1 | La–La 3.747 Å | 3.747 | 5.299 / √2 | yes |

Values read from figures (Fig. 4b, 4c, 5) were re-read at 250 dpi in this phase.

## 3. Quotations

All 40 claim texts in `02_claims_registry.md` and all "Claim (verbatim)" quotations in `03_scrutiny/` were compared with the extracted text of the paper by script (whitespace and punctuation normalised, ellipses treated as gaps). Four were flagged by the script (B-02, B-06, E-08 and the B-02 block); each was checked by hand: they are verbatim but split across a page or column break in the extracted text (paper.txt lines 282/337, 301, 394/500). Locations were re-checked against the page images. No quotation was found to be non-verbatim.

## 4. Consistency

Verdict, severity and confidence were compared for every claim across the scrutiny blocks, Appendix A of the synthesis and `claims.json` (generated from a single table, then compared by eye). No differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-02 | "We compare with FCC La, which [36] shows to be type-I; C-001 concerns mixed-phase or impure La." | yes, in F-01/F-02 and ref_36.md: [36]'s abstract does not say type-I and its field is thermodynamic Hc; C-001's sample (Tc 5.85 K, between α and β) is type-II with Hc2 0.8 T, and inclusions in a nitride would if anything be dirtier | none; confidence kept at Medium because no Hc2 of phase-pure FCC La was read |
| E-01 | "We acknowledge the small jump and attribute it to degradation." | yes: the entropy-balance problem is independent of the jump size and is not addressed by degradation unless a non-superconducting fraction is accepted, which itself narrows "bulk" | none |
| E-05 | "4πχ ≈ −1 means full volume fraction." | yes: demagnetisation [C-011] and the shielding-vs-Meissner distinction; credited as near-complete shielding | none |
| B-03, B-05 | "Neutron diffraction is highly sensitive to FCC La because LaN's odd reflections nearly vanish." | yes: credited in B-01, B-05 and Section 2 of the synthesis; the gap is the missing detection limit and the different specimen | none |
| B-02 | "The occupancy is refined with a standard uncertainty of 0.002." | yes: the uncertainty is a fit statistic; correlations, fixed La occupancy and lack of chemical analysis remain | none |
| C-02, C-04 | "Convergence was tested in cutoff, k-mesh and supercell; [44] also finds instability." | yes: credited in Topic 6; smearing, same-cell control and [44] (unread) remain | none |
| G-03 | "Three independent probes agree." | yes: credited in D-03 and G-03; verdict reflects that only the bulk quantification and La exclusion are open | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | F-02 was flagged as a headline claim in the registry, although it is a Discussion argument; as headline, its Contradicted verdict would have required Critical severity under the rubric | Headline flag set to no on the merits (the title, abstract and conclusions do not state the Hc2 argument; G-03 is the headline that relies on it); coverage table updated | 02_claims_registry.md, 03_scrutiny/group_F.md | F-02 | no (verdict Contradicted and severity Major unchanged) |
| 2 | D-05 listed F-02 under "Depends on", although its type-II evidence (Hc2 vs Hc from γ) does not use the La comparison | Dependency removed | 02_claims_registry.md, 03_scrutiny/group_G.md (noted) | D-05 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found to be in error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-004 [21], C-009 [42]: F-07 (Cannot Evaluate); the "first bulk" comparison in G-03 relies on the paper's description of them.
- C-005 [37], C-012 [22]: the paper's Tc = 4.8 K for hexagonal La (F-03 judged instead on C-001).
- C-010 [44]: C-05 (Cannot Evaluate); mentioned as context in C-02, C-04.
- C-013 (Sears 1992): the recalled La and N scattering lengths used in reasoning for B-01, B-02, B-05 and checklist item P-42.
