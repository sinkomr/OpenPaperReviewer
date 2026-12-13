# Verification log

Done in a fresh context: no. This run had no tool for spawning sub-agents, so the whole method, including this phase, was run by one agent (SKILL.md allows this). The checks below were made against the paper and the opened sources, not from memory of the earlier reasoning, but a fresh-context check was not possible.
Web access: yes

The run was not resumed: the output folder did not exist at the start.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Weiler 1981 [17]; Winkler 2003 [18] (books) | none | could not open | none | kept as unverified; C-01 rests on the paper's own inconsistency (p. 4 vs SI D) and on C-001 |
| C-007 | Hofer et al., PRB 113, 045303 (2026) [26] | metadata | could not open | none | kept as unverified; B-03 rests on Fig. 2(a), Fig. 3(a) |

Valid: C-001, C-002, C-003, C-004, C-005, C-008 (6 sources). Each was opened in this run (full text from arXiv for C-001, C-003, C-004, C-005, C-008; abstract via OpenAlex for C-002), and each quotation in `citations.json` was copied from the opened text. `scripts/verify_citations.py` on `citations.json`: 7 matches, 1 without identifier (C-006); no corrections or retractions reported.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | Atg/Abg ≈ 38 | 38.2 | (7.6 − 1.0)/(0.185 − 0.012) | yes |
| A-04 | initial ratio 35.5 | 35.5 | (7.4 − 1.25)/0.173 | yes |
| A-05 | nP = 1.06, nQ = 2.92 | 1.06, 2.92 | 1.86 × 0.57; 1.86 × 1.57 | yes |
| A-05, D-03 | eB/h = 0.181 × 10¹¹ cm⁻² at 0.75 T | 0.1813 | 1.602e-19 × 0.75 / 6.626e-34 = 1.813e14 m⁻² | yes |
| A-05 | ν at P ≈ 6.6 from Rxy ≈ 3.9 kΩ | 6.6 | 25.81 kΩ / 3.9 kΩ; n = 6.6 × 0.181 = 1.2 | yes (plot reading) |
| A-02 | µB ≈ 45 | 45 | 60 m²/Vs × 0.75 T | yes |
| B-07 | Rxy ≈ 1.75 kΩ is ν ≈ 14.7 | 14.7 | 25.81/1.75 | yes |
| B-09 | 2α = 0.76 meV; inter-pair gaps ≈ 2.5 meV | 0.76; 2.5–2.6 | 2 × 0.38; 7.0 − 4.5, 10.4 − 7.8 (read from Fig. 4a) | yes (plot reading) |
| C-07 | Ej ± αj = 7.00, 7.76 meV | 7.00, 7.76 | 7.38 ∓ 0.38 | yes |
| C-08 | ΔV× = 1.09 meV | 1.09 | 0.38/0.35 | yes |
| D-03 | 12 eB/h = 2.18; ½ eB/h = 0.091 | 2.176; 0.0907 | 12 × 0.1813; 0.5 × 0.1813 | yes |
| D-04 | α = 0.96 meV | 0.96 | 0.10/0.104 | yes |
| D-05 | α̃/s = 0.21 | 0.213 | 0.10/0.47 | yes |
| D-05 | uncertainty 13 % vs α̃ 20 % | 13 %; 20 % | 0.03/0.23; 0.02/0.10 | yes |
| D-06 | Atg = 5.38, Abg = 0.141 (10¹¹ cm⁻²/V); ΔVtg = 43 mV; ΔVbg = 1.63 V | same | 0.93/0.173; 0.93/6.6; 0.23/5.38; 0.23/0.141 | yes |
| F-05 | d/ℓB ≈ 2.4 | 2.4 | ℓB = 25.7 nm/√0.75 = 29.6 nm; 70/29.6 | yes |
| Topic 1 | 0.4–1 meV ≈ 5–12 K | 4.6–11.6 K | E/kB with kB = 0.0862 meV/K | yes |

## 3. Quotations

All 47 claim texts in `claims.json` were compared with the paper's extracted text by matching consecutive four-word sequences after removing mathematical symbols; all matched (B-04 spans a page break, which accounts for the one non-match). Locations were checked against the PDF pages. Quotations from the paper used inside the scrutiny blocks and synthesis ("The magnetic field induces a Zeeman-like splitting", "not equal to proper spin or to total angular momentum", "the symmetry is not protected by intrinsic properties", "We have included non-axial and bulk inversion asymmetric contributions", "cannot be directly compared", "are strongly device dependent") were checked against pages 2, 6, 4, SI D, 8 and 8 respectively.

## 4. Consistency

Verdict, severity and confidence for every claim were compared between the scrutiny blocks, the synthesis Appendix A and `claims.json` (which is generated from the scrutiny files). No differences. Two Blocked-by entries (F-03 by D-07, F-04 by F-02) were removed during Phase 3 because those claims are only partially supported for reasons of their own, not only because of the claim they depend on.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| F-02, F-04 "symmetry induced" | Without the symmetry the splitting is mixed away (Fig. 3d), so in practice the splitting appears only because of the symmetry; "symmetry induced" is shorthand for that. | yes, F-02 strongest reading states exactly this as what is established | none |
| F-02, F-04 "spin" | Ref. [19] argues isoparity is the meaning of "spin" in the quantum spin Hall effect, so calling it spin is consistent with that usage. | yes, the review records it as pseudospin and the paper's own p. 6 wording; severity rests on the mechanism, not the word | none |
| D-08 fit | The model's form follows from symmetry with no freedom, and one s fits all transitions, which is non-trivial. | yes, D-02 and D-08 credit the single-s fit; the concern is the absent quantitative k·p comparison and field test | none |
| D-03 / D-08 calibration circularity | The calibration uses all transitions, so a deviation of the ν = 12 pair from uniform spacing would still show up. | yes, D-03 states that the comparison does show uniform spacing (complete splitting) | none |
| D-07 isoparity from experiment | Eq. (8) was validated against k·p in Fig. 4(b), so applying it to the fitted parameters is justified. | yes, D-07 notes the validation; the point is that it is model inference, not measurement | none |
| D-09 energy scale | The k·p crossover (1.1 meV) and the experimental estimate (1.0 meV) agree, which supports "∼ 1 meV". | yes, D-09 explains these are a potential difference and a constant-DOS conversion the paper itself rejects | none |
| F-03 eigenstates | Any split level of a mirror-symmetric Hamiltonian must be even or odd, so the claim follows once B-07 is accepted. | yes, F-03 says so; the remaining gap is that the device does not resolve it directly. Severity kept Major on the merits because the abstract presents it as a result of the experiment | none |
| Scope (one device) | High-quality single devices are standard in this field; the symmetry of the map is internal replication. | yes, F-05 is Supported for this device; the one-device point is used only for the tier-3 mechanism claims | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Registry header said 44 claims | Corrected to 47 | 02_claims_registry.md | none | no |
| 2 | Group F summary counted 2 Supported | Corrected to 3 | 03_scrutiny/group_F.md | none | no |
| 3 | Blocked-by on F-03, F-04 | Removed (see Section 4) | 03_scrutiny/group_F.md | F-03, F-04 | no |
| 4 | Synthesis lacked Section 5 | Added "not applicable" | 06_synthesis.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-006 ([17], [18]): the paper's figure "BIA ∼ 1 meV" (C-01). The C-01 verdict does not rest on it.
- C-007 ([26]): the regime classification cited in B-03. The B-03 verdict rests on the paper's figures.

## 8. Validator

The first validator run reported that F-01 and F-06, marked headline in the registry, were Partially Supported with severities Cosmetic and Minor. Their severities were not changed. On the merits, neither is a claim the title or the abstract's conclusions depend on: F-01 is the background expectation (whose qualified form, "at equal density", holds and is what the argument uses), and F-06 is a framing comparison with 2D systems. Their headline flag was therefore set to no in `02_claims_registry.md` and `claims.json`; they were removed from the headline table in `06_synthesis.md` and F-06 from the headline list in `00_extraction.md`. Verdicts, severities and confidences are unchanged.
