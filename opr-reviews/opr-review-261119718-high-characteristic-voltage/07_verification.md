# Verification log

Done in a fresh context: no. This session had no tool for starting sub-agents, so, as SKILL.md allows, one agent ran the whole method (phases 0 to 7). To limit the effect, the checks below were made against the saved source texts, the paper's extracted text and re-rendered figures, using scripts where possible, not from memory of why a sentence was written.
Web access: yes

Interruption and resumption: the orchestrator reported that the run was paused by a usage limit after Phases 0, 1 and 2 and the five Phase 4 reference files had been written, before any Phase 3 file existed. On resumption the folder was checked. Every phase file present was complete: the last Phase 4 file, ref_13.md, ends with its citation-id line. The run continued with Phase 3, then Phases 5 to 7. No phase was redone.

## 1. Sources

All seven sources in `citations.json` were opened in this run. Supporting quotations were matched against the saved texts: by script for C-001 and C-004; by reading for C-003 (the quote spans a column break in the two-column text, so the script cannot match it), for C-002 (arXiv API abstract) and for the OpenAlex abstract records of C-005 to C-007. Records were checked with `scripts/verify_citations.py` (24 of the paper's references, all `matches`) and Crossref/OpenAlex. No source carries a correction or retraction notice.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | White et al., PRB 37, 3755 (1988) | abstract | could not open full text | none | stays unverified. Only E-01 rests on it, and E-01 is Cannot Evaluate. No Contradicted verdict or Critical severity rests on it. |
| C-006 | Cybart et al., IEEE TAS 24 (2014) | abstract | could not open full text | none | as for C-005 |

Valid: C-001, C-002, C-003, C-004, C-007 (5 sources).

One wording fix was made during verification: the note on C-001 first quoted the beam size as "500-pm-diameter" from the preprint. The preprint reads "500 pm diameter"; the hyphenated form is from the published abstract. The note now gives both. A-02 in group_A.md quotes the published-abstract wording, which was seen at nature.com in this run.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04 | ICR ≈ 930 µV | 930 µV | 186 µA × 5.0 Ω | yes |
| C-02 | Iexc/IC ≈ 0.03 at 1.6 K | 0.027 | 5/186 | yes |
| C-02, D-02 | Iexc/IC at 20, 35, 50 K | 0.037, 0.078, 0.29 | 5/135, 5/64, 5/17 | yes |
| D-06 | 10/180 and 10/90 | 0.056, 0.111 | division | yes |
| D-04 | 90/64 | 1.41 | division | yes |
| C-06 | zero of linear IC(T) | ≈ 54 K | slope (135 − 17)/30 = 3.93 µA/K; 20 + 135/3.93 = 54.3 K | yes |
| C-07 | ICR(25 K)/ICR(1.6 K) | 0.54 | 500/930; T/T* = 25/53 = 0.47 | yes |
| C-08 | γ at 35 K, 50 K | 87, 16 | γ = (ħ/e)IC/(kB T); ħ/e = 6.582 × 10^−16 V s; 6.582e-16 × 64e-6 / (1.381e-23 × 35) = 87.2; 6.582e-16 × 17e-6 / (1.381e-23 × 50) = 16.2 | yes |
| E-08 | γ for IC = 0.1 µA at 4 K | 1.2 | 6.582e-16 × 1e-7 / (1.381e-23 × 4) = 1.19 | yes |
| D-07 | hf/2e at 20.5 GHz | 42.39 µV | 2.0678e-15 V s × 20.5e9 Hz | yes |
| D-10 | fc at 645 µV | 312 GHz | 483.6 GHz/mV × 0.645 mV; f/fc = 20.5/312 = 0.066 | yes |
| E-02 | squares; transition R | 2.5e-4; 2.5 Ω (7.5 Ω for 3 nm) | 1 nm/4 µm; × 10 kΩ; 3 nm/4 µm × 10 kΩ | yes |
| C-04, Topic 2 | RSJ window example | Rfit 4.90 Ω, intercept 90.7 µA | linear least squares of I = √((V/4.3 Ω)² + (186 µA)²) on 200 points, V = 1–2 mV (script) | yes |
| B-02 | ρ(300)/ρ(100) | ≈ 2.6 | 310/120 (read from Fig. 2) | yes |
| C-03 | heating at high bias | ≈ 1 µW | 0.5 mA × 2.5 mV = 1.25 µW | yes (order of magnitude) |
| D-05 | residual field to drop IC 90 → 65 µA | ≈ 0.15 mT | read from the slope of the central lobe in Fig. 5 | yes, as a plot reading |
| F-03 | beam-current uncertainty | ±17% | 0.05/0.30 | yes |
| B-06 | dR/dT peak and FWHM in Fig. 3b | ≈ 61 K; ≈ 9 K | read from 300 dpi crop: peak 0.36 Ω/K at 61 K; half maximum at ≈ 57 and ≈ 66 K | yes, as a plot reading |

Values read from figures are by eye from 200–300 dpi renderings. Each was read twice, and no conclusion depends on a reading finer than about 5%.

## 3. Quotations

All 39 claim texts were compared by script with the paper's text (pdftotext, whitespace and line-break hyphens normalized). 37 matched directly. The other two were checked by hand. B-03 is split in the extracted text by the Fig. 3 caption. D-01 has "current-voltage" broken across a line, which extraction renders as "currentvoltage". Both are verbatim. The abstract's stray opening quotation mark before "higher" (a typesetting artefact) is left out of C-05. All claim quotes are within 60 words, and all source quotes within 40 words.

## 4. Consistency

A script compared verdict, severity and confidence for each claim across the scrutiny blocks, the synthesis Appendix A table and `claims.json`. There were no differences across all 39 claims. Synthesis counts: 19 Supported, 11 Partially Supported, 6 Unsupported, 2 Contradicted, 1 Cannot Evaluate. The group summaries total 19/11/6/2/1. Group C's summary first had a miscount and was corrected before this check.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-05 | "The 200–400 µV range is our laboratory's experience over many devices; one excellent device demonstrates what the process can reach." | yes, in C-05 and Topic 5: the claim is judged as written ("higher than typical"), and the narrow form (this device exceeds the stated range and the published earlier junction [C-003]) is credited | none |
| D-02 | "The abstract's 5 percent refers to low temperature, where ICR is quoted." | yes, in D-02: the narrower form at low temperature is what the verdict credits. The abstract does not state the temperature, and the 35 K modulation bound the paper uses is normalized to twice IC | none |
| E-03 | "A temperature-independent few-ohm barrier is by our earlier work at the transition." | yes: E-03 credits that, using [C-004] and [C-003], and is Partially Supported only because the exact side and the 10 kΩ input are not shown | none |
| E-04, E-05 | "We present the mechanism as an attribution, and the two-regime IC(T) and the R rise are exactly what it predicts." | yes: E-05 credits consistency, and is Partially Supported, not Unsupported. E-04 is about the hopping identification itself, for which no measurement is given, and Fig. 3(b) shows the metallic sign | none |
| E-06 | "The IV curves cross, so the R increase is real, not a fit artefact." | yes: E-06 says the rise is real (curve crossing), and the review's RSJ example is stated not to apply as such. The verdict concerns attributing the rise to hopping, which is not isolated | none |
| F-02 | "The 200–400 µV range describes earlier junctions at low temperature; earlier junctions at 40–50 K were lower still." | partly: the paper's own sentence gives the range "between 1.6 K and 50 K", and F-02 states the alternative reading and that no earlier 40–50 K values are shown under it. Confidence was set to Medium for this ambiguity | none |
| F-03 | "We explicitly say the contributions are not separated." | yes: F-03 credits this. The gap is the number of devices, not the separation of steps | none |
| F-04 | "'Elevated temperature' means above 4 K, relative to Nb technology." | partly: the reading is possible, and F-04's narrower form already credits operation up to ~20–30 K. The introduction's liquid-nitrogen framing makes the broader reading natural | none |

No Critical findings, and no verdict was lowered. No tier, verdict or severity was changed to satisfy the validator.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Group C summary miscounted Supported (5 instead of 6) | count fixed | 03_scrutiny/group_C.md | none | no |
| 2 | 01 checklist said ad hoc items were P-34 to P-38 | fixed to P-37 to P-41 | 01_checklist_and_references.md | none | no |
| 3 | C-001 note attributed the hyphenated "500-pm-diameter" to the preprint | note gives both wordings | citations.json | A-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. No source was found to be in error; C-005 and C-006 are unverified, not erroneous.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (White et al. 1988) and C-006 (Cybart et al. 2014). Only E-01 rests on them: whether the metal–insulator transition "occurs near 10 kΩ per square", which is Cannot Evaluate. E-02 and E-03 use that number as the paper's input, and their verdicts say so.
