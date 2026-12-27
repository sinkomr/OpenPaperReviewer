# Verification log

Done in a fresh context: no. This run had no tool for starting sub-agents, so the whole method, Phase 7 included, was run by one agent, as SKILL.md allows. To make up for the missing fresh context, the quotation and consistency checks below were done by script against the paper text and the source texts, not from memory. The run was not resumed: it started from an empty output folder.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | Caroli et al., Phys. Lett. 9, 307 (1964) | metadata | could not open | none | kept as unverified; D-11 rests on C-005, and C-012 is cited only as the original CdGM paper |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011 (11 sources).

How each source was checked:

- **Records.** `scripts/verify_citations.py` was run on `citations.json`: 12 of 12 records match. It was also run in Phase 1 on all 61 paper references: 61 match.
- **Notices.** One notice was found: the author correction on C-001, doi:10.1038/s41567-020-0870-4. It was opened and concerns the acknowledgements only.
- **Full-text quotations.** Each quotation in `citations.json` was compared, by script, with the downloaded text of its source (C-001, C-002, C-003, C-004, C-005, C-007, C-008, C-009). All were found. C-004 matched once a page-number artefact in the extracted text was ignored.
- **Abstract quotations.** C-006, C-010 and C-011 are quoted from the OpenAlex copies of the publisher abstracts.
- **Statements the review attaches to each source.** These were re-read against the source text:
  - C-002: the 1QL vortex was called trivial, and the zero-bias peak splits away from the centre.
  - C-004: gap ~4.4 meV, and asymmetric vortex bound states.
  - C-009: half-odd ratios 1:2.7:4.2, and no peak exactly at zero bias.
  - C-001: seven MZM vortices and three trivial vortices.
  - C-007: 80% at 1 T and 40% at 3 T.
  - C-003: √3a3×8a3, Δ1 ≈ 1.96 meV, Δ2 ≈ 3.32 meV.
  - C-005: no mention of Majorana modes.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-02 | ħvF ≈ 10 eV·Å, vF ≈ 1.5×10⁶ m/s | 10 eV·Å; 1.52×10⁶ m/s | 300 meV / 0.03 Å⁻¹ = 10 eV·Å; 10 eV·Å / 6.582×10⁻¹⁶ eV·s = 1.52×10¹⁵ Å/s | yes |
| D-02 | m* ≈ 0.011 me | 0.0114 me | m*/me = (ħ²/me)·kF²/(2EF) = 7.62 eV·Å² × 9×10⁻⁴ Å⁻² / 0.6 eV | yes |
| D-03 | Δ²/EF = 0.028 meV (2.92), 0.011 meV (1.85) | 0.0284, 0.0114 | 2.92²/300; 1.85²/300 | yes |
| D-03 | 3.5 kBT at 0.4 K = 0.12 meV | 0.121 meV | 3.5 × 0.08617 meV/K × 0.4 K | yes |
| D-04 | ZBCP height / ±10 mV conductance ≈ 1.4–1.7 | 1.41–1.69 | 1.13/0.80; 1.13/0.67 (values read from Fig. 2I) | yes |
| D-05 | spacings 0.79–1.17 meV | 0.79, 0.93, 1.17, 1.17 | L1; |L-1|; 1.96 − 0.79; 2.1 − 0.93 | yes |
| D-07 | L2/L1 = 2.48 ± 0.60 | 2.481 ± 0.602 | 1.96/0.79; relative error √((0.22/1.96)² + (0.17/0.79)²) = 0.243 | yes |
| D-07 | |L-2/L-1| = 2.26 ± 0.37 | 2.258 ± 0.368 | 2.1/0.93; √((0.13/2.1)² + (0.14/0.93)²) = 0.163 | yes |
| D-07 | weighted mean 2.32 ± 0.32; 1.0σ from 2, 2.0σ from 5/3 | 2.32 ± 0.315; 1.02σ; 2.07σ | weights 1/0.602² = 2.76, 1/0.368² = 7.38; (2.481×2.76 + 2.258×7.38)/10.14 = 2.319; 1/√10.14 = 0.314 | yes |
| D-07 | L-2 ≈ −2.4 meV gives ratio ≈ 2.6 | 2.58 | 2.4/0.93 | yes |
| D-07 | Δ²/EF with Fig. 3H values = 0.97 meV | 0.968 meV | 4.4²/20 | yes |
| D-09 | decay lengths differ by 6% | 6.0% | (11.32 − 10.68)/10.68 | yes |
| F-02 | flux quanta in 68×68 nm² at 1.0/1.5/2.0 T = 2.2/3.4/4.5 | 2.24/3.35/4.47 | 4624 nm² × B / 2068 T·nm² | yes |
| A-03 | 7a0 = 3.07 nm; implied a0 = 0.414 nm | 3.066; 0.414 | 7 × 0.438; 2.9/7 | yes |
| B-03 | inner-gap modulation ≈ ±0.15 meV | about ±0.15 | half of the 1.55–1.85 meV range read from Fig. 1I | yes |

The values read from figures (Fig. 2I heights, Fig. 3G L-2 markers, Fig. 1I range) are approximate. They come from rendered page images, and the review marks them as such.

## 3. Quotations

All 36 claim texts in `claims.json` were compared by script with the paper's extracted text, ignoring whitespace and hyphenation. All 36 are verbatim.

All locations were then checked against per-page text extraction of the PDF. **Error found:** many page numbers in phases 0–6 were off by one or two pages. They had been estimated from the text file instead of the PDF pages. Every page reference was corrected in all files (Correction 1). Section-to-page assignments in the 00_extraction structure table were also corrected.

## 4. Consistency

A script compared each claim's tier, verdict, severity and confidence across the scrutiny blocks, the synthesis Appendix A and `claims.json`. After `claims.json` was regenerated from the scrutiny files, no difference remained. All 15 headline claims in `claims.json` appear in the synthesis Section 9.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-01 | The ZBCP branch fits FeTe-like parameters (Δ = 4.4 meV as in ref. 56); its isotropy differs from the Bi2Te3 star; refs. 55–56 show FeTe superconducts after Te-rich treatment. | yes, in E-01: the coincidence is noted, but bare FeTe in the same samples shows no coherence peaks and no buried-layer measurement is given | none |
| E-02 | Two families of states with different spectra and symmetry, centred together, is what stacked cores predict (refs. 52–53). | yes, in E-02 and D-10: a single two-gap interfacial superconductor gives the same picture | none |
| F-01 | "All measured vortices" reports what was observed; the data are available on request. | yes, in F-01: no count is given, and the claim cannot be checked from the paper | none |
| F-03 | Fig. 4B–D show one, two and three vortices as field rises. | yes, in F-03: zero-bias maps alone do not show Majorana character; no island-size series | none |
| F-04 | The sentence describes the potential of the platform. | yes, in F-04: Abs-6 says "establish ... enables", and its premises are not established | none |
| D-08 | Non-splitting ZBCP + integer levels + isotropic decay are the signatures accepted in Fe(Te,Se) (refs. 17, 51). | yes, in D-08: accepted there across many vortices with further tests; one vortex here | none |
| D-07 | The text says only "approximately follow". | yes, in D-07: the verdict is Partially Supported, and the 2σ preference is acknowledged | none |
| D-10 | The shorter decay length and the isotropy are evidence of distinct origin. | yes, in D-10 | none |
| D-02 | The fit is in the supplement. | yes: this is why the verdict is Cannot Evaluate | none |
| B-03 | Fig. 1H shows both gaps modulated in the colour plot. | yes, in B-03: the outer gap is not extracted and cannot be read from Fig. 1H | none |
| A-02 | "Stoichiometric" means non-alloyed compounds, in contrast to Fe(Te,Se). | no: Phase 3 had judged it against Fe1.00Te composition | verdict lowered: Unsupported → Partially Supported (non-alloy reading stands; composition not measured) |
| A-01, B-01, E-04 | The evidence is in the Methods and supplement. | yes: Cannot Evaluate | none |
| E-05, E-06, E-07 | The ARPES and the literature make the scenario plausible. | yes: plausibility is recorded in the reasoning; no measurement in these samples | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Page numbers estimated from the text file did not match PDF pages | All page references re-derived from per-page extraction | 00, 01, 02, 03 (all groups), 04 (refs 41, 42, 48, 50, 51, 56), 05, 06, claims.json | all location fields | no |
| 2 | F-04 is a headline claim judged Unsupported but given severity Major; the rubric makes a headline claim that does not stand Critical | Severity set to Critical on the rubric rule (F-04 restates the abstract's platform claim, which does not stand) | group_F.md, 06_synthesis.md, claims.json | F-04 | severity only |
| 3 | A-02 was marked headline in the registry, but it is a descriptor whose failure does not remove any abstract result; its use in the headline platform claim is judged under F-04 | Headline set to no, on merits, with the reason in the registry | 00_extraction.md, 02_claims_registry.md, claims.json | A-02 | no |
| 4 | Defence pass on A-02 | Verdict lowered to Partially Supported (Major) | group_A.md, group_F.md, 06_synthesis.md, claims.json | A-02 | yes |

Corrections 2 and 3 were made when the validator's headline-severity rule was checked against the rubric. Each was decided on the merits stated above, not to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was marked as an error.

## 7. Outcome

Citation verification: partial.

Sources still unverified and the statements that rest on them:

- **C-012 (Caroli et al. 1964).** Mentioned in D-11 as the original CdGM paper cited by the authors for MZM consistency. No verdict rests on it: D-11 rests on C-005.
- **Recalled value (not a citation).** The typical Bi2Te3 Dirac velocity mentioned in D-02 is from recall and is marked as such. D-02 is Cannot Evaluate and does not rest on it.
