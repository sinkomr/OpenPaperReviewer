# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Yata et al. 1991 | abstract | error | other (entry lacked authors, volume, page; the record lookup reported a first-author mismatch) | reference completed in place; content supports A-07 |

Valid: C-001–C-006, C-008–C-015 (14 sources). Record lookup: identifiers match for all; the C-014 title was compared by hand (MathML in the record). C-015 is new in Phase 7.

Reopened for the Major and Contradicted findings: C-002 (anisotropy, constants), C-007, C-008, C-009, C-010 (abstracts), C-015 (full text). The [25] statement about bulk-like Tc on PLD films is the paper's own and is still not visible in the abstract of [25].

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | film ≈ 37 nm | 37.3 nm | 2 × 32 nm × (42.3 Å³ per Pd in PdTe / 72.5 Å³ in PdTe2) | yes |
| C-02, I-1 | B∥ab ≈ 0.7 T at d = 36.5 nm, T/Tc = 0.5 | 0.67 T (Tc 4.4 K), 0.61 T (3.75 K or 40 nm) | own solution of Eq. 1 (corrected form) with Eq. 2 | yes; wording now 37–40 nm, 0.6–0.7 T |
| C-02 | 2.0 T measured | 2.00 T at T/Tc = 0.49 | pixel centroids, Fig. 1c | yes |
| C-02 | ξ ≈ 33 nm | 33.1 nm | [2.068×10⁻¹⁵ / (2π × 0.30)]^½ | yes |
| C-02 | d = 12.5 nm robust (refits ≈ 13 nm) | 12.9–13.6 nm | own refits, η = 0.1–1 | yes |
| C-02 | effect of the B∥c criterion (new) | d = 15.2 nm; ξ ≈ 29 nm | B∥c read at 50 % points of Fig. S3a, Tc 3.75 K | added |
| C-02 | device Tc ≈ 3.7 K | ≈ 3.73 K | zero-field midpoint, Fig. S3 | yes |
| C-01 | ≈ 9 at T = 0; ≈ 14 at T/Tc 0.53 | 9.2; 14 | 2.75/0.30; 1.93/0.137 | yes |
| C-01 | B∥c follows near-zero criterion within 0.03 | within ≈ 0.04; R/Rn ≈ 30 % to 1 % | Fig. S3a at the Fig. 1c temperatures | corrected |
| C-03 | 0.627 = √(λ12λ21)/λ11; λ0 imaginary as printed | 0.627; radicand −0.32 | 0.291/0.464; 0.0219 − 0.339 | yes |
| C-03 | rms 6 %/4 % (4.4 K), 20 %/8 % (3.75 K) | 5–8 %/4–9 %; 19–21 %/7–8 % | two readings of Fig. 1c | B∥c yes; B∥ab does not discriminate; corrected |
| C-04 | single band 5 %/7 %, largest 15 %; two bands 3–4 % | 3–5 %/7–11 %, 13–24 %; 4–5 %/4–7 % | own refits | reading-dependent; widened |
| C-05 | 3–11 %; η = 1 gives 5 %, 8 % | 1–12 %; 3–5 %, 7–11 %; free η 0.17–0.23 | own refits | corrected |
| D-15 | 4.6 %, 2.6 % (sines); ≈ 11 %, 7 % (tangents) | 4.7 %, 2.6 %; 11.1 %, 7.0 % | sin50/sin47, sin52/sin54, tan ratios | yes |
| E-02 | factor 1.44; σxx(0) ≈ 0.50 S | 1.44; 0.496 S | (30/25)²; Σneμ × 40 nm | yes |
| D-09 | Te/Pd supplied 1 + r/2 | 1 + r/2 | (2N + rN)/2N | yes |
| D-07 | step 4.40 → 2.84 K | as stated | Fig. 3b | yes |
| A-01 | mismatch 0.7 % | 0.49 % | (0.828 − 0.824)/0.824 | no; corrected |
| B-03 | bulk RRR ≈ 43 | 43.1 | 61.7/1.43 | yes |

## 3. Quotations

All 44 claim texts compared mechanically with the plain-text extraction: 41 exact, 2 as words only (C-05, D-09), 1 not found (E-02). The three were checked by hand against the text and are verbatim apart from lost symbols. No Critical or Major claim is among them.

## 4. Consistency

`claims.json` rebuilt from the registry and blocks. No verdict, severity or confidence differed between blocks, synthesis table and `claims.json`. Synthesis section order follows the outline (section 5 omitted in a standard review); C-02 and F-05, the only Major claims, each appear in one issue heading; none is Critical.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | d is stated as the *effective* superconducting thickness (SI p. 17); a factor-10 anisotropy and (1 − T/Tc)^½ show quasi-2D behaviour, whatever the film thickness. | yes, in part: the block grants a thin superconducting layer | answered with evidence; verdict and severity kept. The headline sentence attributes the behaviour to confinement in the film, and no passage compares d with 40 nm or mentions the device Tc. | — |
| C-02 | The 12.5 nm comes from a B∥c criterion closer to zero resistance; one criterion would change it. | no | answered with evidence: d ≈ 15 nm, still well below 37–40 nm | — |
| F-05 | "First high-quality" means first MBE-grown films of this quality; earlier ones were PLD-annealed, CVD or flakes. | yes, in Alternatives | none: the sentence has no such qualifier, the introduction reports earlier bulk-like films, and C-015 shows superconducting films at 4.45 K. Major kept: the opening conclusion must be narrowed; the paper's text states the prior work but its conclusion ignores it. | — |

No severity changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Lattice mismatch given as a "quoted" 0.7 % | about 0.5 % | group_A | A-01 | no |
| 2 | B∥c criterion described as near zero resistance within 0.03; trace count not noted | resistance 30–1 % of normal, within 0.04; eleven traces noted | group_C, synthesis | C-01 | no |
| 3 | d = 36.5 nm used without basis beside "≈ 37" and "40 nm" | 37–40 nm, 0.6–0.7 T | group_C, synthesis | C-02 | no |
| 4 | Effect of the B∥c criterion on d and ξ not stated | d ≈ 15 nm, ξ ≈ 29 nm added | group_C, methods, synthesis | C-02 | no |
| 5 | Fit residuals given more precisely than the figure reading allows; B∥ab said to favour Tc 4.4 K | ranges; only B∥c discriminates | group_C, synthesis | C-03, C-04, C-05 | no |
| 6 | Earlier superconducting PdTe films (2025) missed | added C-015 | group_F, synthesis, triage, 04_references, citations | F-05 | no (basis strengthened) |
| 7 | C-007 reference lacked authors | completed | citations, synthesis | A-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (C-007 was completed, not withdrawn).

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Several were read only as abstracts or preprints (synthesis, Appendix B and C).
