# Verification log

Done in a fresh context: no. This session had no tool for starting sub-agents, so the whole method, Phase 7 included, ran in a single agent (SKILL.md allows this). The checks below were therefore made by the agent that wrote the review. Where possible they were scripted rather than done from memory: quotation matching against the paper text, consistency of the tables, and re-running the citation checker on `citations.json`.
Web access: yes

Run notes: this was not a resumed run; the output folder did not exist at the start. No sub-agents were used. Sources on APS, AIP and Wiley were not reachable (HTTP 403 from the publishers), and the cryocooler manufacturer's host was not reachable; abstracts were read through OpenAlex and full texts through arXiv where available.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | SHI Cryogenics, RDK-101D product page | none | could not open | — | kept as unverified; E-06 and E-07 rest only on the paper giving no source, and the synthesis says the specification could not be opened |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009 (9 sources). Each was opened in this run at the level recorded in `citations.json`, and its quotation was copied from the text read. `scripts/verify_citations.py` on `citations.json` confirms the records (see section 7). The statements attached to them were re-read against the quotations:

- C-001, C-002: heating-induced hysteresis and abrupt transitions (abstract level; general statements only).
- C-003: SDE as a nonreciprocal critical current (abstract).
- C-004: definition of the SDE (Ic+ ≠ Ic−) and of η in Eq. (7) (full text). The arXiv title differs from the published title, as noted.
- C-005: return currents attributed to self-heating and kept separate from Ic; SDE in plain films (full text).
- C-006: hotspots as the dominant cause of I-V hysteresis (abstract).
- C-007: the abstract concerns MoO₂ SERS substrates. The review claims only that the abstract does not establish MoO₃ band assignments, and calls the full-text question "Could not access" in ref_31.
- C-008: Energy2D as an educational tool (abstract).
- C-009: "MoO2 is metallic at low T" (full text).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Group C preamble, 06 §3.1 | dissipation at switching, Mo CCR ≈ 1.2 mW | 1.17 mW | (12.5 mA)² × 7.5 Ω | yes |
| Group C preamble, 06 §3.1 | Mo 14 T ≈ 0.06 mW | 0.057 mW | (4.5 mA)² × 2.8 Ω | yes |
| Group C preamble | ratio ≈ 20 | 20.6 | 1.17/0.057 | yes |
| Group E (E-01) | NbN CCR ≈ 9 mW | 9.1 mW | (12 mA)² × 63 Ω | yes |
| C-04 | η(CCR) ≈ 0.72 | 0.724 | (12.5 − 2)/(12.5 + 2) | yes |
| C-04 | η(14 T) ≈ 0.13 | 0.125 | (4.5 − 3.5)/8 | yes |
| D-04 | η(NbN CCR) ≈ 0.85 | 0.846 | (12 − 1)/13 | yes |
| C-05 | 77.5%, 4.44 | 0.7746, 4.4375 | (0.71 − 0.16)/0.71; 0.71/0.16 | yes |
| B-02 | standard η ≈ 0 to −0.02 | −0.0196 | (12.5 − 13)/(12.5 + 13) | yes |
| C-02 | resistive slope 14 T ≈ 2.8 Ω | 2.75 Ω | 0.055 V / 0.020 A | yes |
| C-02 | resistive slope CCR ≈ 7.5 Ω | 7.5 Ω | 0.15 V / 0.020 A (Fig. 1(b)); matches R(T) ≈ 7.5 Ω | yes |
| D-03 | NbN 14 T ≈ 15 Ω at 4 mA | 15 Ω | 0.06 V / 0.004 A | yes |
| C-04 | 14 T η range "about 0 to 0.3" | 0.0–0.29 | (4.5±0.5 − 3.5±0.5)/(8±1), extremes 0/8 and 2/7 | yes, after correction 4 (first written as "about 0.05 to 0.3") |

All currents were read from figures rendered at 250 dpi, with a reading precision of about ±0.5 mA.

## 3. Quotations

All 39 claim texts in `claims.json` were compared by script with the pdftotext output of the paper. 34 matched directly. 5 did not, and all 5 were extraction artefacts: η is dropped by pdftotext (C-04, C-05, D-04), and line-break hyphens are lost in "field-dependent" (B-05) and "polarity-dependent" (E-04). These five were checked against the layout-mode text and the rendered pages, and are verbatim. No claim text exceeds 60 words. The paper quotations used inside the scrutiny blocks (e.g. "do not establish", "Room-temperature values…", "No Joule-heating power…") were checked the same way.

## 4. Consistency

A script compared verdict, severity, confidence and tier for every claim between the scrutiny files (from which `claims.json` is generated) and the table in Appendix A of the synthesis: no mismatch after the C-03 change below. The group summaries' counts add up to 11 Supported, 13 Partially Supported, 11 Unsupported, 4 Contradicted, 0 Cannot Evaluate, which matches the synthesis.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-02 (Critical) | A He-vapour VTI is well known to thermalize samples better than a vacuum cold finger with insulating tape; Fig. 5 shows the pathway. | yes, in C-02 and Topic 3: plausible, but not measured, and the data show a three-times lower Ic and a different resistance that reduce hysteresis by themselves. A sample-temperature offset between systems would not rescue the claim: it is itself one of the alternatives. | none |
| B-03 (Major, Contradicted) | I+ and I− denote sweep directions, and p. 8 already attributes the asymmetry to sweep history. | yes, in B-02/B-03: if so, "current polarities" and "nonreciprocal" are mislabels, and the claim as written is about polarities. The narrower reading is credited in B-02 and E-04. | none |
| C-03 (Major, Contradicted) | η is the authors' own parameter, defined explicitly; they never call it the standard diode efficiency. | partly: the paper calls it the measure of the "diode-like shift", and the abstract defines the SDE by direction-dependent critical currents, so the definition conflicts with the paper's own framing and with C-004. The defence has some force as a matter of naming. | confidence lowered from High to Medium; verdict kept |
| D-03, D-04, D-05 (Major) | Fig. 4(d) is "nearly symmetric" by eye and the backward sweep would overlap. | yes, in D-03: the temperature and range differ, and only one sweep is shown. | none |
| E-01, E-04, F-01, F-02 (Major) | Self-heating hysteresis is textbook physics; the paper need not re-prove it. | yes: the review credits the generic mechanism (E-03 Supported, narrower readings stated). What is not shown is the thermalization difference and any polarity effect. | none |
| B-02 (Major) | The abstract says "current-direction asymmetry and hysteresis", which is accurate for sweep directions. | yes, B-02 is Partially Supported for exactly that narrower reading. | none |
| E-05 (Major) | Follows from C-02. | yes; blocked by C-02. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 confidence High did not reflect the naming defence | Confidence set to Medium | 03_scrutiny/group_C.md, 06_synthesis.md, claims.json | C-03 | no |
| 2 | A-08 listed A-04 as blocking, although A-08 fails on its own evidence | Blocked-by removed (during Phase 3) | 03_scrutiny/group_A.md | A-08 | no |
| 4 | C-04 gave the step-limited range of the 14 T η as about 0.05 to 0.3; recomputation gives 0 to 0.29 | Changed to "about 0 to 0.3" | 03_scrutiny/group_C.md | C-04 | no |
| 3 | B-05 was registered for Unsupported but Fig. 1(c) shows both sweeps, polarity-symmetric at every field | Judged Contradicted, Minor (during Phase 3, after re-reading Fig. 1(c) at 250 dpi) | 03_scrutiny/group_B.md | B-05 | judged once, in Phase 3 |

No tier, verdict or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was found to be in error; C-010 is unverified and is used only as described).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (RDK-101D specification), mentioned in E-06 and in the synthesis's minor points only as an unopened lead. No verdict rests on it.

`scripts/verify_citations.py citations.json`: 9 matches (C-001 to C-009); C-010 has no DOI or arXiv identifier (URL only) and was not opened.
